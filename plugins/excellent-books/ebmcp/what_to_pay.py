"""Which purchase invoices to pay until a day, and the ready call for one payment draft.

Design: docs/superpowers/specs/2026-12-26-1.0.92-design.md, part C. Drafts only: the person orders the payment and makes the
bank file in Books. An invoice that Books would not pay, or that needs a look first, has a remark and is not in the ready call.
A bank account number is never shown: only that there is none.
"""
import re
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal
from functools import partial

from . import changes, money_ahead, records, reports, supplier_prepayments, unconfirmed_payments
from .comparison_texts import amount_text, say
from .ledger_check import _value
from .preview_texts import message, render
from .year_check import _read, _show, _valid, time_limit

ID = "MCP/what-to-pay"
SOON = 7                # days from today, when the person names no day
_READY = 12             # rows of one payment: the preview of so many, with their suppliers, fits in the chat in every language
_OPEN_SECONDS = 60      # for all open invoices; then those of the last year only
_ONE_SECONDS = 20       # for the purchase invoices one by one
_ADVANCE_SECONDS = 2    # all suppliers together, after checking the bills
_ZERO = Decimal(0)
_OPEN = "SerNr VECode VEName InvoiceNr DueDate RVal BookRVal CurncyCode"
_INVOICE = "SerNr Closed HoldSum BankAcc"
_ACCOUNT = ("IBANCode", "BankAccount", "Bank")         # where Books looks when the invoice itself has no account

_BILLS = (r"((purchase|supplier|vendor)s?('?s'?)? (invoices|bills)|bills|invoices (from|of) (our |the )?(suppliers|vendors)|ostuarve\w*|"
          r"(tarnija|hankija)(te|d|tel)? arve\w*)")
_DUE = (r"(due|overdue|past due|(should|must|have to|need to) be paid|(should|must|need|have|ought|want) (i|we|to)\b(?=.*\bpay\b)|to (be )?(pay|paid)|(üle|ületanud) (maksetäht|täht)\w*|"
        r"(maksetäht|täht)\w* (on )?(ületanud|möödas|üle)|(maksetäht|täht)(aeg|ajaks|ajaga|päev)\w*|maksta|maksma|tasuda|tasuma)")
_MUST = (r"(?=.*\b(what|which|whom?|how much)\b)(?=.*\b(have|need|must|should|ought|will|are)\b)(?=.*\bpay(ing)?\b)",
         r"(?=.*\b(mida|mis|keda|kellele|kui palju|millised)\b)(?=.*\b(pea\w*|tuleb|vaja|tarvis)\b)(?=.*\b(maks(ma|ta)|tasu(ma|da))\b)")
_WHEN = r"\b(today|tomorrow|week|month|now|suppliers?|vendors?|until|täna|homme|nädal\w*|kuu\w*|praegu|kohe|tarnija\w*|hankija\w*|kuni)\b"
_DO = (r"^(please |now |palun )*(pay|make|create|prepare|draft|koosta|tee|loo|valmista|maksa|tasu)\b"
       r"(?=.*\b(pay|payments?|maks\w*|tasu\w*)\b)")
_GO = rf"^(?=.*\b{_BILLS}(?!\w))(?=.*\b{_DUE}\b)|{_DO}(?=.*\b{_BILLS}(?!\w))|^(?=.*{_WHEN})({'|'.join(_MUST)})"
# "What to pay, with a payment draft": the draft is what the person wants to have, not what they look for.
_WANTED = r"\b(what|which|whom?|mida|mis|keda|millised)\b.*\b(to pay|maksma|maksta|tasuma|tasuda)\b|\b(due|overdue)\b.*\b(with|and|make|create)\b.*\bpayment draft\b"
_DRAFT = r"(?<!on the )(?<!on a )(?<!on an )(?<!on this )\b(payment drafts?|tasumise mustand\w*|payments due)\b"
_OTHER = (r"\b(how (do|to|can|does)|why|can (i|we) pay|pay(ing)? for|sales|customers?|remind\w*|receipts?|unconfirmed|confirm\w*|approv\w*|drafts?|ordered|orders?|quotations?|contracts?|"
          r"enough|afford|money|cash|salar\w*|wages|payroll|employees?|expenses?|tax(es)?|vat|loans?|interest|rent|reports?|statements?|journal|forecasts?|history|"
          r"last|previous|was|were|did|us|(?<!be )paid|(invoice|bill) (no\.? ?|nr\.? ?)?\d+|"
          r"kuidas|miks|müügi\w*|klien\w*|meeldetulet\w*|laeku\w*|kinnita\w*|mustand\w*|tellitud|tellimus\w*|pakkumis\w*|leping\w*|raha\w*|jätku\w*|"
          r"palk\w*|palga\w*|töötaja\w*|kuluaru\w*|käibemaks\w*|tulumaks\w*|sotsiaalmaks\w*|laen\w*|intress\w*|üür\w*|aruan\w*|aruande\w*|prognoos\w*|"
          r"eelmis\w*|möödunud|oli|olid|makstud|tasutud|ostuarvet? (nr\.? ?)?\d+)\b")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    if re.search(_WANTED, own):
        own = re.sub(_DRAFT, "", own)
    return any(re.search(_GO, part) for part in (own, text, (keywords or "").casefold())) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.topay." + key, **values)


_SPEC = {"until": ("date", "cmp.topay.spec.until"), "from": ("date", "cmp.topay.spec.from"), "supplier": ("string", "cmp.pay.spec.supplier")}


def entry(make, rid):
    spec = {key: dict(type=kind, label=" / ".join(say(lang, name) for lang in ("en", "et"))) for key, (kind, name) in _SPEC.items()}
    doc = make(rid, "modPL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _GO, spec)
    doc["run_hint"] = "Next week: from is its Monday and until its Sunday. Only the overdue invoices: until is yesterday."
    return doc


def excel_spec(field, value, language):
    return say(language, _SPEC[field][1]), value


def headings(language, spec):
    return [*(say(language, "cmp.pay." + k) for k in ("invoice", "supplier", "number", "due")), _text(language, "days"),
            *(say(language, "cmp.pay." + k) for k in ("open", "currency")), say(language, "cmp.lasts.remark")]


def check_spec(spec, language, today):
    if any(not _valid(spec[k]) for k in ("until", "from") if k in spec) or str(spec.get("from", "")) > _until(spec, today):
        raise reports.SpecError(_text(language, "bad"))


def _until(spec, today):
    return spec.get("until") or (today + timedelta(days=SOON)).isoformat()


def _sums(language, rows, base):
    total = Counter()
    for r in rows:
        total[r.get("CurncyCode") or base] += _value(r, "RVal")
    return ", ".join(f"{amount_text(language, v)} {k}".rstrip() for k, v in sorted(total.items(), key=lambda s: -abs(s[1])))


def _open(reader, read, supplier, until):
    """(all open invoices and credit notes, the first due date they cover): a credit note that is due later can be used now too."""
    if supplier:
        return read("APVc", _OPEN.replace("SerNr VECode", "VECode SerNr"), f"{supplier}:{supplier}"), None
    fields = "DueDate " + _OPEN.replace("DueDate ", "")
    with time_limit(reader, _OPEN_SECONDS):
        rows = read("APVc", fields)
    if rows is not None:
        return rows, None
    first = date.fromisoformat(until) - timedelta(days=365)
    return read("APVc", fields, f"{first.isoformat()}:"), first


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    until, first_day, supplier = _until(spec, today), spec.get("from", ""), str(spec.get("supplier", "")).strip()
    period = f"{_show(first_day)} – {_show(until)}" if first_day else text("until", until=_show(until))
    title, unread = f"{text('name')}: {period}", []
    read = partial(_quiet, reader, language, hr_gate)

    def needed(register, *a, **more):
        rows = read(register, *a, **more)
        if rows is None:
            unread.append(say(language, "cmp.wait." + register))
        return rows or []

    base = next((r["BaseCur1"] for r in read("BaseCurBlock", "BaseCur1") or [] if r.get("BaseCur1")), "")
    found, since = _open(reader, read, supplier, until)
    if found is None:
        return title, [], [text("unreadable")]
    if supplier in {r.get("VECode") for r in found}:            # two codes can differ only in letters
        found = [r for r in found if r.get("VECode") == supplier]
    elif supplier and found and any(r.get("Code") == supplier for r in read("CUVc", "Code", codes={supplier}) or []):
        found = []                                              # its own card, and only the other one has open invoices
    bills = [r for r in found if r.get("SerNr") and (first_day or "0") <= r.get("DueDate", "") <= until and _value(r, "RVal") > 0]
    undated = [r for r in found if not r.get("DueDate") and _value(r, "RVal") > 0]

    def advances(codes, reserve=0):
        """Without the history the draft stays, and says that prepayments were not checked."""
        if not codes:
            return {}, True
        if reader.remaining() < max(5 * _ADVANCE_SECONDS, reserve + _ADVANCE_SECONDS):
            return {}, False
        with time_limit(reader, _ADVANCE_SECONDS):
            values = supplier_prepayments.read(reader, hr_gate, today.isoformat(), next(iter(codes)) if len(codes) == 1 else "")
        if values is None:
            return {}, False
        return {c: text("advance", amount=f"{amount_text(language, values[c])} {base}".rstrip())
                for c in codes & values.keys()}, True

    if not bills:
        notes = [text("none", period=period)]
        if supplier and not found and read("CUVc", "Code", codes={supplier}) == []:
            notes = [text("no_supplier", code=supplier)]
        elif supplier:
            unused, complete = advances({supplier})
            notes.extend(unused.values() if complete else [text("limits")])
        return title, [], [*notes, *_missing(text, language, undated, since, base)]
    bills.sort(key=lambda r: (r["DueDate"], int(r["SerNr"]) if r["SerNr"].isdecimal() else 0))

    owners = {r.get("VECode", "") for r in bills}
    credits, payments = defaultdict(list), defaultdict(Counter)
    for r in found:
        if _value(r, "RVal") < 0 and r.get("VECode", "") in owners:
            credits[r.get("VECode", "")].append(r)
    cards = {}
    contacts = read("CUVc", " ".join(("Code OnHoldFlag blockedFlag", *_ACCOUNT)), codes=owners - {""})
    if contacts is None:
        unread.append(say(language, "cmp.wait.CUVc"))
    for r in contacts or []:
        cards[r.get("Code", "")] = r | {"account": any(r.get(k, "").strip() for k in _ACCOUNT)}
    numbers = {r["SerNr"] for r in bills}
    paying = unconfirmed_payments.documents(needed, True)
    for r in paying:
        if r.get("VISerNr") in numbers:
            payments[r["VISerNr"]][r["SerNr"], r.get("OrderedFlag") == "1", r.get("PInvCurncy", "")] += _value(r, "PInvVal")

    def money(value, currency=base):
        return f"{amount_text(language, value)} {currency}".rstrip()

    def card(r):
        return cards.get(changes.own_letters(cards, r.get("VECode", "")), {})

    def before(r):
        """What is known without the purchase invoice itself."""
        code = r.get("VECode", "")
        yield from (say(language, "cmp.confirm." + key) for flag, key in (("blockedFlag", "closed"), ("OnHoldFlag", "hold")) if _value(card(r), flag))
        yield from (render(message("also_ordered" if ordered else "also_draft", invoice=r["SerNr"], document=document,
                                   amount=unconfirmed_payments.amount(language, value, currency)), language)
                    for (document, ordered, currency), value in payments[r["SerNr"]].items())
        if credits[code]:
            some = [f"{c['SerNr']} ({money(_value(c, 'RVal'), c.get('CurncyCode') or base)})" for c in credits[code]]
            yield text("credit", items=", ".join(some[:3]) + (" …" if len(some) > 3 else ""))

    def inside(r, invoice):
        if _value(invoice, "Closed"):           # “On Hold” on the invoice: Books refuses its payment
            yield text("hold")
        if held := _value(invoice, "HoldSum"):
            yield text("held", amount=money(held, r.get("CurncyCode") or base))
        if not invoice.get("BankAcc", "").strip() and contacts is not None and not card(r).get("account"):
            yield text("no_account")

    remarks = {r["SerNr"]: [*before(r)] for r in bills}
    span, checked = sorted(map(int, filter(str.isdecimal, numbers))), None
    whole = read("VIVc", _INVOICE, f"{span[0]}:{span[-1]}", record_cap=records.READ_CAP)
    if whole is not None:
        invoices = {r.get("SerNr"): r for r in whole}
        for r in bills:
            remarks[r["SerNr"]] += inside(r, invoices.get(r["SerNr"], {}))
    codes = {r["VECode"] for r in bills if r.get("VECode") and not remarks[r["SerNr"]]}
    # If the bulk read failed, keep the full time for individual invoice checks.
    unused, complete = advances(codes, reserve=_ONE_SECONDS if whole is None else 0)
    for r in bills:
        if note := unused.get(r.get("VECode")):
            remarks[r["SerNr"]].insert(0, note)
    good = [r for r in bills if r.get("VECode") in codes and not remarks[r["SerNr"]]]
    good.sort(key=lambda r: (r.get("CurncyCode") or base) != base)          # one payment has one currency
    if whole is None:                           # only as many eligible invoices as one payment takes
        checked = 0
        with time_limit(reader, _ONE_SECONDS):
            for r in good:
                if checked - sum(bool(remarks[g["SerNr"]]) for g in good[:checked]) == _READY or unread:
                    break
                one = needed("VIVc", _INVOICE, f"{r['SerNr']}:{r['SerNr']}")
                remarks[r["SerNr"]] += inside(r, one[0] if one else {})
                checked += 1
    good = [r for r in good[:checked] if not remarks[r["SerNr"]]]
    left = sum(not said for said in remarks.values())
    if good and not unread:
        currency = good[0].get("CurncyCode") or base
        reader.payment_draft = calls([r for r in good if (r.get("CurncyCode") or base) == currency][:_READY], left, currency, today, language)
        if not complete:
            reader.payment_draft["why"] += (" Supplier prepayments were not checked. Tell the person before the approval:"
                                            " a supplier may still have an unused prepayment.")
    pending = None if say(language, "cmp.wait.OPVc") in unread else paying      # last: the draft needs the time more
    balance = _balance(reader, text, money, bills, pending, base, language, hr_gate)

    now = today.isoformat()
    rows = [(r["SerNr"], f"{r['VEName']} ({r.get('VECode', '')})" if r.get("VEName") else r.get("VECode", ""), r.get("InvoiceNr", ""), r["DueDate"],
             (today - date.fromisoformat(r["DueDate"])).days if r["DueDate"] < now and _valid(r["DueDate"]) else "",
             float(_value(r, "RVal")), r.get("CurncyCode") or base, "; ".join(said.rstrip(".") for said in remarks[r["SerNr"]])) for r in bills]
    notes = [text("sum", period=period, n=len(bills), amount=_sums(language, bills, base))]
    if late := [r for r in bills if r["DueDate"] < now]:
        notes.append(text("late", n=len(late), amount=_sums(language, late, base)))
    if left < len(bills):
        notes.append(text("look", n=len(bills) - left))
    if unread:
        notes.append(say(language, "cmp.deliver.unread", names=", ".join(dict.fromkeys(unread))))
    elif checked is not None and left > len(good):
        notes.append(text("reach", n=checked))
    if given := [c for r in credits.values() for c in r]:
        notes.append(text("credits", amount=_sums(language, given, base)))
    notes += _missing(text, language, undated, since, base)
    return title, rows, [*notes, *balance, text("books"), text("excluded" if complete else "limits")]


def _quiet(reader, language, hr_gate, register, fields, period=None, lines="", **more):
    return _read(reader, register, fields, {}, language, hr_gate, period, lines=lines, filters={}, **more)


def _missing(text, language, undated, since, base):
    if undated:
        yield text("undated", n=len(undated), amount=_sums(language, undated, base))
    if since:
        yield say(language, "cmp.ahead.old", day=_show(since.isoformat()), names=say(language, "cmp.wait.APVc"))


def _balance(reader, text, money, bills, paying, base, language, hr_gate):
    """The money of today, less the payments that are ordered but still in the balance, less these invoices."""
    bank, why = money_ahead._bank(reader, language, hr_gate)
    if not bank or paying is None:
        return [text("no_balance", why=why).strip()]
    start = Decimal(str(bank["total"])).quantize(Decimal("0.01"))
    sent, other, _ = money_ahead._ordered([paying], base, {})
    ordered = sum((value for _, _, value, _ in sent), _ZERO)
    left = start - ordered - sum((_value(r, "BookRVal") for r in bills), _ZERO)
    notes = [text("money_ordered" if ordered else "money", start=money(start), ordered=money(ordered), left=money(left))]
    if other:
        notes.append(text("sent_other", amounts=", ".join(money(v, c) for c, v in sorted(other.items()))))
    return notes


def calls(bills, left, currency, today, language):
    """One plan_record_change call: one unconfirmed payment with a row for each of these invoices, the most overdue first."""
    why = (f"One plan_record_change call for ONE unconfirmed supplier payment (a draft) with these purchase invoices, the most overdue first, all in {currency}. "
           "Make it only when the person wants to pay them. PayDate is today: use the day that the person names. "
           "Books fills in the company's usual PayMode: send another only if the person names it. For fewer invoices leave out rows. Invoices with a remark are not "
           "in it: add one only if the person asks for it after the remark. The person orders the payment and makes the bank file in Books; this connector cannot.")
    if left > len(bills):
        why += (f" These are {len(bills)} of {left} invoices without a remark. When the payment is saved, run this answer again for the next.")
    return dict(why=why, calls=[dict(register="OPVc", fields={"PayDate": today.isoformat()},
                                     rows=[{"VISerNr": r["SerNr"], "RecVal": r["RVal"]} for r in bills], language=language)])
