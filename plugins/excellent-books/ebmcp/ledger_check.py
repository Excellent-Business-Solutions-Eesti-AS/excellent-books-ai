"""Reconcile the open invoice list and the control accounts on an ISO date."""
import re
from collections import defaultdict
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

from . import dates, erp, privacy, records, remote_catalog, report_html, reports, supplier_prepayments
from .comparison_texts import amount_text, ledger_row, say


_ZERO = Decimal(0)
_TIMING = {"payment_ordered", "prepayment", "different_dates"}
_UNKNOWN = {"before_window", "balance_without_transaction"}
_START = {"201": "IVStartDate", "202": "IPStartDate", "203": "VIStartDate", "204": "OPStartDate"}


def _value(row, field):
    return Decimal(row.get(field) or 0)


def _day(row):
    return row.get("TransDate") or row.get("InvDate", "")


def _base(amount, invoice, currency):
    if not amount or invoice.get("CurncyCode", "") in ("", currency):
        return amount
    to_base, from_rate = _value(invoice, "ToRateB1"), _value(invoice, "FrRate")
    if to_base and from_rate:
        return (amount * to_base / from_rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return None


@dataclass
class _Effect:
    date: str
    amount: Decimal | None
    contacts: tuple
    account: str = ""
    cause: str = ""
    invoice: str = ""
    prepaid: Decimal | None = None     # known only in the base currency


def _number(value):
    return value if value and value not in ("0", "-1") else ""


def _confirmed(row):
    return row.get("OKFlag") == "1" and row.get("Invalid") != "1"


def _invoice(row, sales, currency, lookup):
    contact, account, total = ("CustCode", "ARAcc", "Sum4") if sales else ("VECode", "APAcc", "PayVal")
    credit = row.get("InvType") == "3"
    number = _number(row.get("CredInv")) if credit else ""
    if credit and not number and row.get("stp") == "3":
        number = _number(row.get("OrdRow"))
    original = lookup(number) if number else row
    contacts = (row.get(contact),)
    if not original:
        amount = None if original is None else _ZERO
        return _Effect(_day(row), amount, contacts, row.get(account, ""), "credit_missing_invoice", number)
    cause = "credit_unconfirmed_invoice" if number and not _confirmed(original) else ""
    if number:
        contacts += (original.get(contact),)
    amount = (_value(row, "BaseSum4") if sales and not number and row.get("BaseSum4")
              else _base(_value(row, total), original, currency))
    if credit and amount is not None:
        amount = -amount
    if not sales and amount is not None:
        amount -= row.get("applied_base", _ZERO)
    return _Effect(_day(row), amount, contacts, row.get(account, ""), cause, number)


def _payment(lines, sales, currency, lookup, rewind):
    head = lines[0]
    approved = _confirmed(head) if sales else "1" in (head.get("OrderedFlag"), head.get("DoneFlag"))
    if not approved or "1" in (head.get("Invalid"), head.get("RejectedFlag")):
        return
    ref, value, contact, money = (("InvoiceNr", "InvVal", "CustCode", "InvCurncy") if sales
                                  else ("VISerNr", "PInvVal", "VECode", "PInvCurncy"))
    amount, prepaid, contacts, cause = _ZERO, _ZERO, [], ""
    for row in lines:
        if row.get("ovst", "") not in ("", "0"):
            continue
        number = _number(row.get(ref))
        if not number:
            cause = "prepayment"
            contacts.append(row.get(contact))
            known = prepaid is not None and row.get(value) and row.get(money, "") in ("", currency)
            prepaid = prepaid + _value(row, value) if known else None
            continue
        invoice = lookup(number)
        contacts.append((invoice or {}).get(contact) or row.get(contact))
        paid = _base(_value(row, value), invoice, currency) if invoice else None
        amount = None if amount is None or paid is None else amount - paid
        if rewind is not None and paid is not None:
            rewind[number] += paid
    if contacts:
        if not sales and head.get("DoneFlag") != "1" and amount:
            cause = "payment_ordered"
        return _Effect(_day(head), amount, tuple(contacts), cause=cause, prepaid=prepaid or None)


def explain(side, date, start, accounts, account_total, forward, base_currency, journal_codes, tr_gen,
            *, invoices, payments, transactions, openings, open_list, missing_invoices=(), missing_payments=(),
            checked=None, limited=False):
    """Rewind the open list independently. Only a successful lookup can establish absence."""
    account_total, forward = Decimal(account_total), Decimal(forward)
    sales = side == "customers"
    inv_kind, pay_kind, typ, sign = ("201", "202", "C", 1) if sales else ("203", "204", "S", -1)
    index = {row["SerNr"]: row for row in invoices if row.get("SerNr")}
    paid = {lines[0].get("SerNr"): lines for lines in payments if lines}
    need_invoices, need_payments, need_transactions = set(), set(), set()
    findings = []
    by_invoice = defaultdict(Decimal)
    dated_adjustment = _ZERO

    def lookup(number):
        if number not in index and number not in missing_invoices:
            need_invoices.add(number)
            return None
        return index.get(number, {})

    def add(cause, amount, key=("", ""), day="", contacts=(), *, ledger=_ZERO, probably=False, **detail):
        findings.append(dict(cause=cause, probably=probably, kind=key[0], number=key[1], date=day,
                             contacts=list(dict.fromkeys(filter(None, contacts))), amount=amount,
                             on_account=amount + ledger, in_ledger=ledger, **detail))

    def inside(day):
        return start <= day <= date

    def movement(row):
        return sign * (_value(row, "DebVal") - _value(row, "CredVal"))

    posted, effects, unvalued = {}, {}, False
    rows_total = linked = later_linked = on_account = _ZERO
    for lines in transactions:
        head = lines[0] if lines else {}
        key = kind, number = head.get("IntYc", ""), head.get("Number", "")
        day, manual = _day(head), kind in journal_codes
        amounts, contacts = defaultdict(Decimal), defaultdict(list)
        for row in lines:
            if row.get("ovst", "") not in ("", "0") or row.get("AccNumber") not in accounts:
                continue
            value, who = movement(row), row.get("CompCode")
            if inside(day):
                rows_total += value
            if manual and who and row.get("Typ", typ) == typ and _number(row.get("SerNr")):
                if day > date:
                    later_linked += value
                    by_invoice[row["SerNr"]] -= value
                elif inside(day):
                    linked += value
                continue
            cause = ("journal_no_invoice" if who else "journal_no_contact") if manual else ""
            if cause == "journal_no_invoice" and day and day <= date:
                on_account -= value
            amounts[cause] += value
            contacts[cause].append(who)
        if kind in (inv_kind, pay_kind):
            posted[key] = day, amounts[""]
        elif inside(day):
            for cause, amount in amounts.items():
                if amount:
                    add(cause or "other_document", amount, key, day, contacts[cause], probably=not manual)

    for number, row in index.items():
        key = inv_kind, number
        relevant = _day(row) > date if limited else _day(row) >= start or key in posted
        if relevant and _confirmed(row) and row.get("InvType") != "2":
            effect = effects[key] = _invoice(row, sales, base_currency, lookup)
            if effect.amount is None:
                continue
            if effect.date > date:
                by_invoice[effect.invoice or number] -= effect.amount
            elif inside(effect.date) and effect.invoice and effect.cause != "credit_missing_invoice":
                # A dated report drops unconfirmed targets and uses the credit's own rate.
                own = _ZERO if effect.cause else _base(_value(row, "Sum4" if sales else "PayVal"), row, base_currency)
                if own is not None:
                    dated_adjustment -= own + effect.amount
    for number, lines in paid.items():
        if effect := _payment(lines, sales, base_currency, lookup, by_invoice if _day(lines[0]) > date else None):
            effects[pay_kind, number] = effect
    for key, (day, amount) in posted.items():
        kind, number = key
        if not amount or key in effects:
            continue
        if kind == pay_kind and number not in paid and number not in missing_payments:
            need_payments.add(number)
            continue
        row = lookup(number) if kind == inv_kind else paid.get(number, [{}])[0]
        if inside(day) and row is not None:
            add("no_effect", amount, key, day, (row.get("CustCode" if sales else "VECode"),), probably=True)

    entries = []
    for lines in openings:
        head = lines[0] if lines else {}
        if head.get("SimFlag") != "1" and inside(_day(head)):
            value = sum((movement(row) for row in lines if row.get("AccNumber") in accounts), _ZERO)
            if value:
                entries.append((head.get("SerNr", ""), _day(head), value))
    fb = sum((value for _, _, value in entries), _ZERO)
    opening, netted, in_window = fb, False, linked
    # Rewind the open list independently of what the balance sheet says.
    ledger = sum((_value(row, "BookRVal") for row in open_list), _ZERO) - later_linked
    for key, effect in effects.items():
        day, contacts = effect.date, effect.contacts
        if day > date:
            ledger = None if ledger is None or effect.amount is None else ledger - effect.amount
        elif inside(day):
            in_window = None if in_window is None or effect.amount is None else in_window + effect.amount
        post_date, value = posted.get(key, ("", _ZERO))
        if inside(day) and not post_date:
            # Only a configured start or a verified first posting establishes an opening.
            cutoff = (tr_gen or {}).get(_START[key[0]]) or ""
            if day < cutoff and effect.cause != "payment_ordered":
                opening = None if opening is None or effect.amount is None else opening - effect.amount
                netted |= bool(effect.amount)
                continue
            need_transactions.add(key)
            if checked is not None and key not in checked:
                continue
        if inside(day) and effect.invoice and len(set(filter(None, contacts))) == 2:
            add("credit_other_contact", _ZERO, key, day, contacts, ledger=effect.amount or _ZERO, invoice=effect.invoice)
        if effect.amount is None:
            continue
        change = effect.amount if inside(day) else _ZERO
        amount = (value if inside(post_date) else _ZERO) - change
        if not amount and not (inside(day) and effect.cause == "credit_unconfirmed_invoice"):
            continue
        detail = dict(ledger=change)
        mixed = effect.cause == "prepayment" and effect.prepaid and inside(day) and inside(post_date)
        unposted = effect.cause == "prepayment" and not post_date       # a missing transaction is never normal timing
        if effect.cause and not unposted and not (mixed and amount + effect.prepaid):    # more than the prepayment differs
            cause = effect.cause
            unvalued |= cause == "prepayment" and not effect.prepaid      # nobody knows if more than the prepayment differs
            if effect.invoice:
                detail["invoice"] = effect.invoice
        elif effect.account and effect.account not in accounts and not value:
            cause, detail["other_account"] = "other_account", effect.account
        elif not post_date:
            cause, detail["probably"] = "no_transaction", True
        elif inside(post_date) != inside(day):
            cause, detail["other_date"] = "different_dates", post_date
        else:
            cause = "changed_transaction"
        add(cause, amount, key, day, contacts, **detail)

    movement_total = rows_total + fb
    reversed_sign = not sales and not limited and (
        forward - account_total == movement_total != 0 or
        not movement_total and ledger is not None and account_total == -ledger != 0)
    if reversed_sign:
        account_total, forward = -account_total, -forward
    without = account_total - forward - movement_total
    if without and not limited:
        add("balance_without_transaction", without)

    if not limited and ledger is not None and in_window is not None and not need_invoices and not need_payments:
        before = forward - (ledger - in_window)
        if before and fb and not forward and opening is not None:
            # The books start in this window: older open invoices belong to the opening balance.
            opening, before, netted = opening + before, _ZERO, True
        if before:
            add("before_window", before, day=start, ledger=ledger - in_window)
    if opening:
        number, day, _ = entries[0] if len(entries) == 1 and not netted else ("", "", None)
        add("opening", opening, ("FBVc" if number else "", number), day, ledger=fb - opening, probably=netted)

    by_account = defaultdict(Decimal)
    if len(accounts) > 1 and ledger is not None:
        for row in open_list:
            by_invoice[row.get("InvoiceNr" if sales else "SerNr", "")] += _value(row, "BookRVal")
        for number, amount in by_invoice.items():
            if amount:
                invoice = lookup(number) if number else None
                by_account[(invoice or {}).get("ARAcc" if sales else "APAcc")] += amount
    if limited:
        findings.clear()
    findings.sort(key=lambda r: (r["cause"] in _TIMING, -abs(r["amount"])))
    difference = account_total - ledger if ledger is not None else None
    totals = defaultdict(Decimal)
    for row in findings:
        cause = row["cause"]
        totals["normal_timing" if cause in _TIMING else "cause_unknown" if cause in _UNKNOWN
               else "found_in_documents"] += row["amount"]
    explained = sum(totals.values(), _ZERO)
    return dict(account=account_total, ledger=ledger, difference=difference, explained=explained,
                not_explained=difference - explained if difference is not None else None,
                found_in_documents=totals["found_in_documents"], normal_timing=totals["normal_timing"],
                cause_unknown=totals["cause_unknown"], reversed_sign=reversed_sign,
                by_account=by_account, dated_adjustment=dated_adjustment, on_account=on_account,
                unvalued=unvalued or in_window is None or opening is None, findings=findings, need_invoices=need_invoices, need_payments=need_payments,
                need_transactions=need_transactions, sign_unknown=not sales and account_total != 0 and
                (limited or without != 0 or not movement_total))


def _text(language, key, **values):
    return say(language, "cmp.ledger." + key, **values)


def headings(language):
    return [_text(language, k) for k in ("cause", "normal", "document", "date", "contact", "name",
                                         "on_account", "in_ledger", "difference", "action")]


def excel_spec(field, value, language):
    return _text(language, field), _text(language, value) if field == "side" else value


def check_spec(spec, language, today):
    if spec.get("side", "customers") not in ("customers", "suppliers"):
        raise reports.SpecError(_text(language, "bad_side"))
    code = spec.get("account", "1")
    if not isinstance(code, str) or not re.fullmatch(r"[\w.-]+", code):
        raise reports.SpecError(_text(language, "bad_account"))
    day = spec.get("date", today.isoformat())
    try:
        if not isinstance(day, str) or not dates.is_iso_day(day) or date.fromisoformat(day) > today:
            raise ValueError
    except ValueError:
        raise reports.SpecError(_text(language, "bad_date")) from None


def sources(spec):
    invoice = "TransDate SerNr InvDate OKFlag Invalid InvType CredInv CurncyCode ToRateB1 FrRate "
    payment = "TransDate SerNr Invalid RejectedFlag "
    if spec.get("side", "customers") == "customers":
        yield "ARVc", "InvoiceNr CustCode BookRVal".split(), []
        yield "IVVc", (invoice + "CustCode ARAcc Sum4 BaseSum4").split(), ["stp", "OrdRow"]
        yield "IPVc", (payment + "OKFlag").split(), "InvoiceNr InvVal InvCurncy CustCode ovst".split()
    else:
        yield "APVc", "VECode SerNr BookRVal".split(), []
        yield "VIVc", (invoice + "VECode APAcc PayVal").split(), ["stp", "ovst", "Sum"]
        yield "OPVc", (payment + "OrderedFlag DoneFlag").split(), "VISerNr PInvVal PInvCurncy VECode ovst".split()
    yield "TRVc", "TransDate Number IntYc".split(), "AccNumber DebVal CredVal CompCode Typ SerNr ovst".split()
    yield "FBVc", "TransDate SerNr SimFlag".split(), "AccNumber DebVal CredVal".split()


def _cell(value):
    s = "".join(str(value).split())
    negative = s.startswith("-") or s.startswith("(") and s.endswith(")")
    s = s.strip("()+-")
    if not s:                           # Books prints a zero as a blank cell
        return _ZERO
    if report_html._DATE_LIKE.match(s) or not re.fullmatch(r"[0-9.,]+", s):
        raise InvalidOperation
    if "," in s and "." in s:
        s = s.replace("," if s.rfind(".") > s.rfind(",") else ".", "")
    if s.count(",") + s.count(".") > 1:
        s = s.replace(",", "").replace(".", "")
    return Decimal(s.replace(",", ".")) * (-1 if negative else 1)


def _invoice_header(lines):
    header = next((r for r in lines if r.get("stp") == "3" and _number(r.get("OrdRow"))), lines[0])
    # A purchase prepayment settles part of PayVal on the same posting. Sum is already in base currency.
    applied = sum((_value(r, "Sum") for r in lines if r.get("stp") == "6" and not _value(r, "ovst")), _ZERO)
    return dict(header, applied_base=applied) if applied else header


def _printed(value):
    """Keep cents as text if the JSON number would lose them."""
    if not isinstance(value, Decimal):
        return value
    number = float(value)
    return number if Decimal(str(number)) == value else str(value)


def _lookup(reader, source, key):
    reg, head, lines = source
    suffix = "/".join(key) if isinstance(key, tuple) else key
    if not suffix or not re.fullmatch(r"[0-9]+(?:/[0-9]+)?", suffix):
        return None
    try:
        reply = records._PageReads.rest_get(reader, f"/{reg}/{suffix}", timeout=records.TIMEOUT,
                                            fields=",".join(head + lines))
    except (OSError, erp.HTTPException):
        return None
    if reply.status == 404:
        return []
    if reply.status != 200 or not erp._ROOT_DATA.match(reply.body) or erp.reply_problems(reply.body):
        return None
    rows = list(erp.iter_record_lines(reply.body, reg, header_only=head))
    register = erp.data_attrs(reply.body).get("register")
    if not rows or register and register != reg:
        return [] if not rows and register == reg else None
    row = rows[0][0]
    found = (row.get("IntYc"), row.get("Number")) if reg == "TRVc" else row.get("SerNr")
    if len(rows) == 1 and key == found:
        return privacy.mask_private_keys(rows[0])[0]


def _complete(reader, sources, data, notes, text):
    tried = defaultdict(set)
    data.update(checked=set(), missing_invoices=set(), missing_payments=set())
    while True:
        result = explain(**data)
        again = False
        for name, source in zip(("invoices", "payments", "transactions"), sources):
            missing = result["need_" + name] - tried[name]
            for key in sorted(missing)[:200 - len(tried[name])]:
                tried[name].add(key)
                rows = _lookup(reader, source, key)
                if rows is None:
                    continue
                again = True
                if rows:
                    data[name].append(_invoice_header(rows) if name == "invoices" else rows)
                else:
                    data["checked" if name == "transactions" else "missing_" + name].add(key)
        if not again:
            result["unread"] = bool(result["need_invoices"] or result["need_payments"]
                                    or result["need_transactions"] - data["checked"])
            return result


def _window(read, sources, start, day, count):
    """Keep the longest common suffix. Only split a register that did not fit."""
    from . import comparisons as cmp

    data = {}
    for name, source in sources:
        cap = cmp.LIMIT_WITH_LINES if source[2] else cmp.LIMIT
        too_many = name == "transactions" and count > cap
        rows = None if too_many else read(source, period=start + ":", record_cap=cap)
        if rows is None:
            rows, end, lines_left = [], "", cmp.LINE_LIMIT
            month = date.fromisoformat(day).replace(day=1)
            while month.isoformat() > start:
                chunk = read(source, period=month.isoformat() + ":" + end, record_cap=cap - len(rows) or 1)
                if chunk is None or len(rows) + len(chunk) > cap:
                    break
                if source[2]:
                    lines_left -= sum(map(len, chunk))
                    if lines_left < 0:
                        break
                rows[:0] = chunk
                previous = month - timedelta(days=1)
                end, month = previous.isoformat(), previous.replace(day=1)
            if not end:
                return None, {}
            start = (date.fromisoformat(end) + timedelta(days=1)).isoformat()
            for key, earlier in data.items():
                data[key] = [r for r in earlier if _day(r if key == "invoices" else r[0]) >= start]
        data[name] = rows
    return start, data


def _report_line(optional, sales, day, today, summary, result, notes, text, reader, hr_gate):
    reg, number = ("ARPayVc", "CUPNr") if sales else ("APPayVc", "VEPNr")
    report = text("sales_report" if sales else "purchase_report")
    rows = optional(reg, number + " PayDate BookRVal", default=None)
    summary.update(prepayments=None, on_account=None, report_total=None)
    amounts = defaultdict(Decimal)
    try:
        for row in rows or ():
            if row.get("PayDate", "") <= day:
                amounts[bool(_number(row.get(number)))] += _value(row, "BookRVal")
    except InvalidOperation:
        rows = None
    if rows is None or summary["open_invoices"] is None:
        balances = None if sales or summary["open_invoices"] is None else supplier_prepayments.read(reader, hr_gate, day)
        if balances is None:
            notes.append(text("no_prepayments", report=report))
            return
        amounts = {True: sum(balances.values(), _ZERO)}
        notes.append(text("booked"))
    # A contact journal without an invoice is on account too. Do not count
    # it twice if the open register already supplies unnumbered balances.
    on_account = amounts.get(False, result["on_account"])
    adjustment = result["dated_adjustment"] if day < today else _ZERO
    summary.update(prepayments=amounts[True], on_account=on_account,
                   report_total=summary["open_invoices"] - amounts[True] - on_account + adjustment)
    if day < today:
        notes.append(text("dated"))
    if result["findings"] or amounts[True] or on_account or summary["difference"] or day < today:
        notes.insert(0, text("report", report=report, **summary))


def run(reader, spec, language, hr_gate, select, where, sums, group_by, max_rows, full_table):
    from . import comparisons as cmp
    class _Stop(Exception):
        """Return a refusal unchanged from a required read."""

    def text(key, **values):
        for name, value in values.items():
            if isinstance(value, Decimal):
                values[name] = amount_text(language, value)
        return _text(language, key, **values)

    session, today = reader.session, cmp.date.today().isoformat()
    side, day = spec.get("side", "customers"), spec.get("date", today)
    sales = side == "customers"
    opened, inv, pay, tr, fb = sources(spec)

    def read(source, **options):
        rows = cmp._read(reader, cmp.LEDGER, *source, spec, language, **options)
        if isinstance(rows, dict):
            raise _Stop(rows)
        return [_invoice_header(r) for r in rows] if rows and source == inv else rows

    def optional(reg, fields, default=(), **options):
        names, rows = fields.split(), None
        if not (hr_gate(register=reg) or records._read_refusal(reg, names[0], names) or cmp._listing(session, reg, names)):
            rows = cmp._read(reader, cmp.LEDGER, reg, names, [], spec, language, **options)
        if isinstance(rows, list):
            return rows
        reader.cut |= reg not in ("ARPayVc", "APPayVc")       # those only explain the total of the report
        return default

    def attempt():
        notes = []
        years = optional("YearBlock", "YearCode StartDate EndDate IntYc")
        current = next((y for y in years if y.get("StartDate", "~") <= day <= y.get("EndDate", "")), {})
        start = current.get("StartDate", day[:4] + "-01-01")
        if not current:
            notes.append(text("calendar"))
        journals = {y["IntYc"] for y in years if y.get("IntYc")}
        if not journals and day < today:        # later journals could not be told from other documents
            raise _Stop(dict(error="comparison_incomplete", why=text("no_years")))
        span = start + ":"

        def count():
            # Count headers without paging by date. A single day can exceed the detail limit.
            reply = reader.rest_get("/TRVc", sort="TransDate", range=span, fields="TransDate,Number",
                                    timeout=records.TIMEOUT, limit=cmp.LIMIT)
            return reply.body.count(b"<TRVc")

        def balance(begin):
            if reader.remaining() <= 0:
                raise TimeoutError
            sheet = reports.run(doc, session, dict(sStartDate=begin, sEndDate=day, AccSpec=0),
                                raw=True, timeout=min(60, reader.remaining()))
            if "error" in sheet:
                raise _Stop(sheet)
            return {str(c[0]).strip(): c for r in sheet.get("records", []) if len(c := list(r.values())) >= 4}

        def shown():
            if absent := accounts - printed.keys():
                raise _Stop(dict(error="comparison_incomplete", why=text("absent", codes=", ".join(sorted(absent)))))

        # A year can have 100,000 entries. Inside the month close check they are counted only when the account is on the balance
        # sheet: the parts share their replies there, so the second count is the first one again and cannot show a change.
        initial = None if reader.brief else count()
        printed = balance(start)
        field = "ARAcc" if sales else "APAcc"
        if "account" in spec:
            accounts = {spec["account"]}
            notes.append(text("whole"))
        else:
            category = "ARAcc" if sales else "AccAP"
            accounts = {r.get(field) for r in optional("AccBlock" if sales else "APAccBlock", field)}
            accounts.update(r.get(category) for r in optional("CCatVc", "Code " + category))
            accounts.update(r.get("AccNumber") for r in optional("SLAccBlock", "stp AccNumber")
                            if r.get("stp") == ("1" if sales else "2"))
            accounts.discard(None)
            shown()             # before the long reads
            if not sales:       # only the cards with an account of their own: a company can have 100,000 cards
                own = optional("CUVc", "Code " + category, filters={"filter." + category: "!:~"})
                accounts.update(r[category] for r in own if r.get(category))
        shown()
        base = (optional("BaseCurBlock", "BaseCur1") or [{}])[0].get("BaseCur1", "")
        gen = optional("TRGenBlock", " ".join(k + "GenTrans " + k + "StartDate" for k in ("IV", "IP", "VI", "OP")))
        if initial is None:
            initial = count()
        begin, data = _window(read, (("transactions", tr), ("invoices", inv), ("payments", pay), ("openings", fb)),
                              start, day, initial)
        if begin and begin != start:
            printed = balance(begin)
            notes.append(text("shorter", start=begin))
        data.update(side=side, date=day, start=begin or start, journal_codes=journals, tr_gen=(gen or [{}])[0],
                    base_currency=base, open_list=read(opened))
        if not accounts:
            invoices = data.get("invoices")
            if begin != start:
                invoices = read((inv[0], ["SerNr", "TransDate", "InvType", field], []))
            accounts = {r[field] for r in invoices if r.get(field) and r.get("InvType") != "2" and _day(r) >= start}
            notes.append(text("fallback"))
            if not accounts:
                raise _Stop(dict(error="comparison_incomplete", why=text("no_account")))
        shown()
        codes = sorted(accounts)
        total = lambda i: sum((_cell(printed[a][i]) for a in codes), _ZERO)
        data.update(account_total=total(-1), forward=total(2), accounts=accounts, limited=not begin)
        if not begin:
            notes.append(text("limit"))
            later = (date.fromisoformat(day) + timedelta(days=1)).isoformat() + ":"
            data.update(openings=[], invoices=read(inv, period=later), payments=read(pay, period=later), transactions=[
                            row for code in journals for row in read(tr, period=later, filters={"filter.IntYc": code})])
        # Earlier journals still contribute to amounts paid on account, never to window movements.
        if begin != start and current.get("IntYc"):
            end = (date.fromisoformat(begin) - timedelta(days=1)).isoformat() if begin else day
            earlier = read(tr, period=start + ":" + end, filters={"filter.IntYc": current["IntYc"]},
                           record_cap=cmp.LIMIT_WITH_LINES)
            data["transactions"].extend(earlier or [])
            if earlier is None:
                notes.append(text("earlier"))
        # The first posting can predate even a full fiscal year. Never limit this read to the window.
        for kind, source in zip(("201", "202") if sales else ("203", "204"), ("invoices", "payments")):
            if data["limited"] or not data[source] or data["tr_gen"].get(_START[kind]):
                continue
            reply = reader.rest_get("/TRVc", sort="TransDate", fields="TransDate,IntYc", limit=1,
                                    timeout=records.TIMEOUT, **{"filter.IntYc": kind})
            first = records.list_records(reply.body, "TRVc")
            known = next((_day(t[0]) for t in data["transactions"] if t[0].get("IntYc") == kind), "")
            if not first and not known:
                continue
            try:
                row, = first
                cutoff = date.fromisoformat(row["TransDate"]).isoformat()
                if row.get("IntYc") != kind or known and cutoff > known:
                    raise ValueError
                data["tr_gen"][_START[kind]] = cutoff
            except (KeyError, ValueError):
                raise _Stop(cmp._incomplete("TRVc", 0, None, language)) from None
        result = _complete(reader, (inv, pay, tr), data, notes, text)
        foreign = any(r.get("CurncyCode", "") not in ("", base) for r in data["invoices"])
        reader.cut |= begin != start or result["unread"] or result["ledger"] is None       # for the month close check
        reader.unsure = say(language, "cmp.close.unvalued") if result["unvalued"] else ""
        notes.extend(text(k) for k, show in (("sign", result["sign_unknown"]), ("unknown", result["ledger"] is None),
                                             ("currency", foreign), ("count_limit", initial == cmp.LIMIT)) if show)
        names = {}
        for code in {c for f in result["findings"] for c in f["contacts"]}:
            if re.fullmatch(r"[\w.-]+", code):
                names.update((r["Code"], r.get("Name", "")) for r in optional("CUVc", "Code Name", period=code)
                             if r.get("Code") == code)
        summary = dict(account=", ".join(codes), name=", ".join(printed[a][1] for a in codes),
                       account_total=result["account"], open_invoices=result["ledger"], not_located=(result["not_explained"] or None) if result["unread"] else result["not_explained"],
                       **{k: result[k] for k in ("difference", "found_in_documents", "normal_timing", "cause_unknown")})
        if len(codes) > 1:
            summary["accounts"] = []
            for code in codes:
                amount = _cell(printed[code][-1]) * (-1 if result["reversed_sign"] else 1)
                split = result["by_account"]
                opened_here = split[code] if None not in split and result["ledger"] is not None else None
                difference = amount - opened_here if opened_here is not None else None
                summary["accounts"].append(dict(account=code, name=printed[code][1], account_total=_printed(amount),
                                                open_invoices=_printed(opened_here), difference=_printed(difference)))
                notes.append(text("account_line", code=code, name=printed[code][1], amount=amount,
                                  opened=opened_here if opened_here is not None else "?",
                                  difference=difference if difference is not None else "?"))
        _report_line(optional, sales, day, today, summary, result, notes, text, reader, hr_gate)
        return summary, result["findings"], names, notes, not reader.brief and initial != count(), result["unread"]

    try:
        doc = remote_catalog.report("NL/balance-sheet")
        if not doc:
            return dict(error="unknown_report", why=text("no_report"))
        if refused := hr_gate(doc=doc) or reports.gate(doc, session):
            return refused
        for _ in range(2):
            summary, findings, names, notes, changed, unread = attempt()
            if not changed:
                break
        if changed:
            reader.cut = True
            notes.append(text("changed"))
    except _Stop as exc:
        return exc.args[0]
    except InvalidOperation:
        return dict(error="comparison_incomplete", why=text("invalid"))
    except (OSError, erp.HTTPException) as exc:
        return cmp._incomplete("TRVc", 0, None, language, slow=isinstance(exc, TimeoutError))
    header = headings(language)
    exact = [dict(zip(header, ledger_row(language, f, names, sales))) for f in findings]
    notes.insert(0, text("equal" if summary["difference"] == summary["not_located"] == 0 and not findings else "summary", day=day,
                         **{k: v if v is not None else "?" for k, v in summary.items()}))
    causes = {row["cause"] for row in findings}
    if "balance_without_transaction" in causes:
        notes.append(text("ai"))
    if not causes and summary["difference"] == summary["not_located"] == 0 and (summary["prepayments"] or summary["on_account"]):
        notes.insert(0, text("report_difference"))
    elif summary["not_located"] == 0 and causes:
        if causes <= {"prepayment", "journal_no_invoice"} and summary["account_total"] == summary["report_total"]:
            notes.insert(0, text("only_prepayments"))
        elif causes <= _TIMING:
            notes.insert(0, text("timing"))
    if unread:
        notes.insert(0, text("unread"))
    rows = [{k: _printed(v) for k, v in r.items()} for r in exact]
    matches = cmp._exact(rows, where, code_fields=(header[4],))
    answer = reports.postprocess(rows, select, where, sums, group_by, len(rows) if full_table else max_rows,
                                 prepared_where=matches)
    pair = answer.get("group_fields")
    for amount in set(header[6:9]) & answer["totals"].keys():
        totals = defaultdict(Decimal)
        for row, original in zip(rows, exact):
            if matches(row):
                key = reports.group_key(row, pair) if pair else row.get(group_by)
                totals[key] += original[amount]
        answer["totals"][amount] = _printed(sum(totals.values(), _ZERO))
        for group in answer["groups"]:
            key = (group["key"], group["key2"]) if pair else group["key"]
            group["sums"][amount] = _printed(totals[key])
    if not full_table and "budget_note" in reports.fit_budget(answer):
        notes.append(answer.pop("budget_note"))
    if reader.remaining() <= 0:
        return cmp._incomplete("TRVc", 0, None, language, slow=True)
    answer.update(id=cmp.LEDGER, spec=spec, title=text("title"), header=header, notes=notes,
                  summary={k: _printed(v) for k, v in summary.items()}, empty=not answer["row_count_total"])
    return reports.table_answer(answer, max_rows, full_table=full_table, language=language)
