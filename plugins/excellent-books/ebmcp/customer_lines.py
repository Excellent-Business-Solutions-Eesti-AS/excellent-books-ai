"""What a write preview says about the customer: closed, on hold, overdue, credit limit, sales note.

The lines inform. A failed or slow read drops its line and never the plan. All reads here share half a
second. They run in the order they matter, so the last one is lost first: the unconfirmed receipts, then
the open orders in the balance, then the dated credit limit.
Rules: docs/research/2026-12-25-debt-cards-head-office-rules.md, sections 1 and 3.
"""
from collections import Counter
from time import monotonic
from weakref import WeakKeyDictionary

from . import money, privacy, records, register_fields, unconfirmed_payments
from .ledger_check import _value
from .preview_texts import message
from .year_check import _show, _valid

SECONDS = 0.5
CHECK_SECONDS = 10        # after a save the answer matters more than the time
KEEP_SECONDS = 300        # the payer's card and the limit setting: a hosted session can live for weeks
NOTE_CHARS = 200
_CARD = "InvoiceToCode blockedFlag OnHoldFlag WarnText1 CreditLimit"
_HOLD = {"orvc": "hold_order", "qtvc": "hold_quotation", "ivvc": "hold_invoice"}
# With one of these fields in a change, the total on the record is not the total after it.
_SAME_TOTAL = {"custcode", "invoicetocode", "okflag", "invdate", "transdate"}
_kept = WeakKeyDictionary()


def card_fields(session):
    """The card fields this Books declares. The plan adds them to the card read it makes anyway."""
    try:
        have = register_fields.names(register_fields.declared(session, "CUVc", fetch=False) or {})
    except Exception:
        return []
    return [f for f in _CARD.split() if f in have]


def applies(register, header, current, approving):
    """A new order, quotation or invoice, another customer on it, or an invoice being approved."""
    before = {k.casefold(): str(v).strip() for k, v in (current or {}).items()}
    named = before | {k.casefold(): str(v).strip() for k, v in header.items()}
    if register.casefold() not in _HOLD or register.casefold() == "ivvc" and named.get("invtype") in ("2", "3"):
        return False
    return (not current or any(named.get(k, "") != before.get(k, "") for k in ("custcode", "invoicetocode"))
            or approving and register.casefold() == "ivvc")


def document_total(record):
    """The total with VAT in base currency, or None."""
    if _value(record, "BaseSum4"):
        return _value(record, "BaseSum4")
    return None if record.get("CurncyCode") or not record.get("Sum4") else _value(record, "Sum4")


class _Books:
    def __init__(self, session, seconds=SECONDS):
        from . import comparisons

        self.cmp, self.session = comparisons, session
        self.reader = comparisons._Reader(session, records._now(), seconds=seconds)
        self.today = comparisons.date.today().isoformat()

    def read(self, reg, fields, span=None, matrix="", filters=None):
        """The rows, or None: no time, not allowed or not declared here, or no usable answer."""
        head, lines = fields.split(), matrix.split()
        try:
            if self.reader.remaining() <= 0 or records._read_refusal(reg, head[0], head + lines):
                return None
            declared = register_fields.declared(self.session, reg, fetch=False)
            if declared and records._not_declared(reg, declared, head + lines):
                return None
            rows = self.cmp._read(self.reader, self.cmp.PAYMENTS, reg, head, lines, {}, "en", period=span,
                                  record_cap=records.READ_CAP, filters=filters)
        except Exception:
            return None
        return rows if isinstance(rows, list) else None

    def keyed(self, reg, fields, code, **kw):
        rows = self.read(reg, fields, f"{code}:{code}", **kw)
        key = fields.split()[0]
        return rows if rows is None else [r for r in rows if r.get(key, "").casefold() == code.casefold()]

    def kept(self, name, read):
        shelf = _kept.setdefault(self.session, {})
        name = (self.session.cfg.origin, self.session.cfg.company, name)
        at, value = shelf.get(name, (0, None))
        if value is None or monotonic() - at > KEEP_SECONDS:
            if (value := read()) is not None:
                shelf[name] = monotonic(), value
        return value


def has_no_card(session, code):
    """True only when Books answered with no record at all. For the check after a save."""
    return _Books(session, CHECK_SECONDS).read("CUVc", "Code Name", f"{code}:{code}") == []


def on_hold(session, codes):
    """The contacts on hold now. A failed read names nobody, and a closed contact stops Books on its own."""
    books = _Books(session, CHECK_SECONDS)
    cards = {code: next(iter(books.keyed("CUVc", "Code OnHoldFlag blockedFlag", code) or []), {}) for code in codes}
    if any(card.get("blockedFlag") == "1" for card in cards.values()):
        return []
    return [code for code, card in cards.items() if card.get("OnHoldFlag") == "1"]


def _amounts(sums):
    return unconfirmed_payments.totals("en", sums)


def _hold(register, who, own, approving, from_order):
    if from_order:
        return message("hold_from_order", contact=who)
    if not own and register == "ivvc":
        return message("hold_payer", contact=who)
    return message("hold_confirm" if approving and register == "ivvc" else _HOLD[register], contact=who)


def _late(bill, today):
    return _valid(bill.get("DueDate")) and bill["DueDate"] < today and _value(bill, "RVal") > 0


def _overdue(books, who, bills):
    late = [r for r in bills if _late(r, books.today)]
    if not late:
        return None
    opened, received, sums, waiting = Counter(), Counter(), Counter(), Counter()
    for r in late:
        sums[r.get("ARCurncyCode", "")] += _value(r, "RVal")
        opened[r.get("InvoiceNr"), r.get("ARCurncyCode", "")] += _value(r, "RVal")
    numbers = {n: currency for n, currency in opened}
    # Books counts such an invoice as unpaid until somebody confirms the receipt.
    for r in unconfirmed_payments.documents(books.read, False) or []:
        if r.get("InvoiceNr") in numbers:
            received[r["InvoiceNr"], r.get("InvCurncy") or numbers[r["InvoiceNr"]]] += _value(r, "InvVal")
    for bill, value in received.items():
        if (value := min(value, opened[bill])) > 0:         # another currency has nothing open
            waiting[bill[1]] += value
    args = dict(customer=who, amount=_amounts(sums), day=_show(min(r["DueDate"] for r in late)))
    key = "debt_overdue"
    if len(numbers) == 1:
        key += "_one"
    else:
        args["count"] = len(numbers)
    if waiting:
        key += "_receipts"
        args["receipts"] = _amounts(waiting)
    return message(key, **args)


def _limit(books, register, payer, card, bills, this_order, total):
    """The lines for the credit limit, made before the receipts are read. An invoice from an order has no
    `register` here: Books does not check the limit for it."""
    def setting():
        return books.kept("limit", lambda: books.read("CreditLimitBlock", "Base IVSave ORSave IVPaste ORPaste ORSaveWarn"))

    early = bool(card.get("CreditLimit"))
    rules = setting() if early else None        # needed below: read it before the facts that can be left out
    dated = books.keyed("CreditLimitVc", "CustCode CreditLimitDate CreditLimit", payer)
    past = [r for r in dated or [] if _valid(r.get("CreditLimitDate")) and r["CreditLimitDate"] <= books.today]
    limit = (max(past, key=lambda r: r["CreditLimitDate"]) if past else card).get("CreditLimit", "")
    if not limit:
        return []                       # an empty limit is no limit; a zero reads 0.00
    if not early:
        rules = setting()
    if rules is None:
        return []                       # the rule decides what the balance is: never assume one
    rule = rules[0] if rules else {}
    if _value({"v": limit}, "v") <= 0 and not any(rule.get(k) == "1" for k in ("IVSave", "ORSave", "IVPaste", "ORPaste")):
        return []                       # new cards get 0.00 on their own: nobody decided it
    overdue_only = rule.get("Base") == "1"
    balance = money.total(_value(r, "BookRVal") for r in bills
                          if not overdue_only or _valid(r.get("DueDate")) and r["DueDate"] < books.today)
    orders = []
    if rule.get("ORSaveWarn") == "1" and rule.get("Base", "0") == "0":
        found = books.keyed("ORVc", "CustCode SerNr Closed InvFlag BaseSum4 Sum4 CurncyCode", payer,
                            filters={"filter.OSFlag": "1"})
        if found is None:
            orders = [message("debt_orders_out")]
        else:
            found = [r for r in found if r.get("Closed") != "1" and r.get("SerNr") != this_order]
            waiting = money.total(document_total(r) or 0 for r in found if r.get("InvFlag", "0") == "0")
            part = sum(r.get("InvFlag", "0") not in ("0", "2") for r in found)
            balance += waiting
            if waiting:
                orders = [message("debt_orders_in", amount=money.pad(str(waiting)))]
            if part:                    # the header does not say how much is left to invoice
                orders.append(message("debt_orders_part", n=part))
    args = dict(customer=payer, limit=money.pad(limit), balance=money.pad(str(balance)))
    key = "debt_limit"
    if overdue_only:
        key = "debt_limit_overdue"      # this rule adds nothing for the new document
    elif total is not None:
        key, args["after"] = "debt_limit_with" if register else "debt_limit_order", money.pad(str(balance + total))
    lines = [message(key, **args), *orders]
    if dated is None:
        lines.append(message("debt_limit_card"))
    side = {"ivvc": "IV", "orvc": "OR"}.get(register, "")
    if rule.get(side + "Save") == "1":
        lines.append(message("debt_limit_refuse"))
    elif rule.get(side + "Paste") == "1":
        lines.append(message("debt_limit_warn"))
    if rule.get("Base") == "2" and "1" in (rule.get(side + "Save"), rule.get(side + "Paste")) and any(
            _late(r, books.today) for r in bills):
        lines.append(message("debt_limit_any"))
    return lines


def lines(session, register, customer, card, *, payer="", record_id="", approving=False, from_order=False,
          total=None, preview=None):
    """`payer` is the Invoice To customer on the document. `card` is the customer's card, None = not read yet.
    With `from_order`, `record_id` and `total` are the order's. `preview` gets the payer's name, as it gets
    the contact's: a preview that names somebody carries the personal-data notice."""
    register, out = register.casefold(), []
    if not customer or ":" in customer or ":" in payer:
        return out
    from . import changes

    try:
        books = _Books(session)             # its half second covers every read below
        if card is None:
            card = next(iter(books.keyed("CUVc", " ".join(["Code", *card_fields(session)]), customer) or []), {})
        if card.get("blockedFlag") == "1":
            out.append(message("debt_closed", customer=customer))
        # An invoice from an order follows the order alone: the card can name a payer the order does not.
        payer = payer or not from_order and card.get("InvoiceToCode") or customer
        own = payer.casefold() == customer.casefold()
        payer_card = card
        if not own:
            fields = card_fields(session)
            found = books.kept(("card", payer), lambda: books.keyed("CUVc", " ".join(["Code", "Name", *fields]), payer))
            payer_card = found[0] if found else {}
            if from_order and found == []:      # no card for the payer: Books invoices the order's customer
                payer, own, payer_card = customer, True, card
        if not own:
            key = "payer_invoice" if from_order else "payer_direct" if register == "ivvc" else "payer_for"
            if found is None:                   # without the card nobody knows whom Books invoices
                key, total = "payer_for", None
            name = changes._preview_name(payer_card)
            if name and preview is not None:
                preview["payer_name"] = name
            out.append(message(key, payer=f"{payer} ({name})" if name else payer, customer=customer))
        for code, held in ((customer, card), *(() if own else ((payer, payer_card),))):
            if held.get("OnHoldFlag") == "1" and card.get("blockedFlag") != "1":
                out.append(_hold(register, code, code == customer, approving, from_order))
        bills = books.keyed("ARVc", "CustCode InvoiceNr DueDate RVal BookRVal ARCurncyCode", payer)
        if bills:
            unused = Counter()
            for r in bills:
                if _value(r, "RVal") < 0:
                    unused[r.get("ARCurncyCode", "")] -= _value(r, "RVal")
        if bills is not None:
            if not own and register == "ivvc" and not from_order:
                total = None                    # this debt stays on the branch, not on the payer
            limit = _limit(books, "" if from_order else register, payer, payer_card, bills,
                           record_id if from_order or register == "orvc" else None, total)
            if late := _overdue(books, payer, bills):
                out.append(late)
            if bills and unused:
                out.append(message("debt_credits", customer=payer, amount=_amounts(unused)))
            out += limit
        note = " ".join((card.get("WarnText1") or "").split())
        if note and not changes.has_control(note):
            note = privacy.mask_private_keys(note)[0]
            out.append(message("debt_note", customer=customer,
                               note=note if len(note) <= NOTE_CHARS else note[:NOTE_CHARS].rstrip() + "…"))
    except Exception:
        pass        # an optional check cannot stop the plan or erase an earlier line
    return out


def _from_order(record, rows):
    numbers = [record.get("OrderNr"), *(r.get("OrdNr") for r in rows.values())]
    return bool(record.get("OrgCust")) or any(n not in (None, "", "0", "-1") for n in numbers)


def plan_lines(session, register, header, current, lines_given, card, *, record_id, approving, current_lines, preview):
    """The lines for a plan of changes.plan. `card` is None when the plan did not read it."""
    named = {k.casefold(): str(v).strip() for source in (current or {}, header) for k, v in source.items()}
    given = {k.casefold() for k in header}
    customer = named.get("custcode", "")
    # A new customer brings its own Invoice To, so the one on the record says nothing about it.
    payer = named.get("invoicetocode", "") if "invoicetocode" in given or "custcode" not in given else ""
    if approving and register.casefold() == "ivvc" and current and _from_order(current, current_lines or {}):
        payer = customer            # Books chose the payer when it made the invoice
    # The rows of a new document are without VAT, so their sum would show a limit as kept when Books does not.
    total = document_total(current) if current and not lines_given and given <= _SAME_TOTAL else None
    return lines(session, register, customer, card, payer=payer, record_id=record_id, approving=approving,
                 total=total, preview=preview)
