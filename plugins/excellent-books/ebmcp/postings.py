"""MCP/postings reads the Nominal Ledger once per account or range, in the caller's Books turn."""
import re
from calendar import monthrange
from datetime import date
from decimal import Decimal, InvalidOperation
from functools import partial

from . import control, dates, erp, records, remote_catalog, reports, vat_check
from .comparison_texts import amount_text, say
from .ledger_check import _cell, _printed

ID = "MCP/postings"
_REPORT = "NL/nominal-ledger"
_LABEL = {"month": "late.spec.month", "amount": "accrual.amount", "date": "late.date", "text": "late.text",
          "debit": "late.debit", "opening": "ledger.FBVc", "change": "column.change"}
_FIELDS = {"account": "accounts", "text": "text", "amount": "amount", "who": "who", "month": "month",
           "from": "start", "until": "end", "sStartDate": "start", "sEndDate": "end"}
_MONTHS = ("january jaanuar", "february veebruar", "march märts", "april aprill", "may mai", "june juuni",
           "july juuli", "august", "september septembr", "october oktoobr", "november novembr", "december detsembr")
_ENTRY = r"\b(postings?|posted|entries|entry|transactions?|kanded|kandeid|kanne|kande|kirjendas|konteeris)\b"
_CODE = r"(?:\d[\w-]*|(?-i:[A-Z][A-Z0-9_-]+))"
_ACCOUNT = rf"\b(?:accounts?(?: statement for)?|konto(?:le|l)?)\s+(?:no\.? )?({_CODE}(?::{_CODE}|(?:,\s*{_CODE})*))"
_TEXT = r'\b(?:text|description|selgituses|tekstis|tekstiga)\s+(?:on |contains |is )?["“„\x27]?(.+?)(?:["”\x27]| in | on account |[?.!]*$)'
_GROUPED = r"\d{1,3}(?:,\d{3})+\.\d+|\d{1,3}(?:\.\d{3})+,\d+"
_AMOUNT = rf"\b(?:amount(?: of)?|summaga|entry of|posting of|transaction of)\s+(-?(?:{_GROUPED}|\d+(?: \d{{3}})*(?:[.,]\d+)?))"
_DAY = r"\d{1,4}(\D)\d{1,2}\1\d{1,4}"
_PERSON = r"\b(who|by whom|posted by|kes|kelle|koostaja)\b"


def matches(question, keywords):
    q = (question or keywords or "").casefold()
    searched = re.search(_TEXT, q)
    around = q[:searched.start(1)] + q[searched.end(1):] if searched else q
    if re.search(r"\b(payroll|salary|payslip|palga|töötasu|(?:purchase|sales) invoices?\b|"
                 r"ostuarve|hankearve|müügiarve|budget|eelarve|object|objekt|project|projekt|tags?\b|"
                 r"without\b|kanneteta\b|no (?:ledger )?(?:transactions?|postings?|entry|entries)\b)", around):
        return False
    if re.search(_ENTRY, q) and re.search(_TEXT, q):
        return True
    if re.search(r"\b(customer|client|supplier|vendor|bank|trial balance|late|accrual|unconfirmed|vat|"
                 r"klien|tarnija|panga|saldoandmik|hilin|viit|kinnitamata|käibemaks)", q):
        return False
    if re.search(r"\b(?:why is account \d+ so high|miks konto \d+ nii suur|what is on account \d+|mis on kontol \d+)\b", q):
        return True
    if re.search(r"\b(account statement|konto .*väljavõte|what makes up .*balance .*account|millest koosneb konto .*saldo)", q):
        return True
    return bool(re.search(_ENTRY, q) and re.search(r"\b(accounts?|konto(?:le|l)?|ledger|amount|summaga|text|selgituses|tekstis|tekstiga)\b|" + _AMOUNT, q))


def example(question, today):
    spec = {}
    if account := re.search(_ACCOUNT, question, re.I):
        spec["account"] = account[1]
    if text := re.search(_TEXT, question, re.I):
        spec["text"] = text[1].strip()
        question = question[:text.start(1)] + question[text.end(1):]
    if amount := re.search(_AMOUNT, question, re.I):
        spec["amount"] = format(_cell(amount[1]), "f")
    if re.search(_PERSON, question, re.I):
        spec["who"] = True
    days = [re.sub(r"(\d\d)\.(\d\d)\.(\d{4})", r"\3-\2-\1", day)
            for day in re.findall(r"\b(?:\d{4}-\d\d-\d\d|\d\d\.\d\d\.\d{4})\b", question)]
    period = re.sub(_ACCOUNT + "|" + _AMOUNT, "", question, flags=re.I).casefold()
    year = re.search(r"\b(?:19|20)\d{2}\b(?![.,]\d)", period)
    if days:
        spec.update({"from": days[0], "until": days[-1]})
    elif re.search(r"\b(last month|eelmise(?:l kuul| kuu))\b", period):
        spec["month"] = vat_check._month({}, today)[0].isoformat()[:7]
    elif re.search(r"\b(this month|sel kuul|selle kuu)\b", period):
        spec["month"] = today.isoformat()[:7]
    elif month := re.search(r"\b\d{4}-\d\d\b", period):
        spec["month"] = month[0]
    else:
        for i, words in enumerate(_MONTHS, 1):
            if any(re.search(rf"\b{word}(?:is|s)?\b", period) for word in words.split()):
                spec["month"] = f"{year[0] if year else today.year}-{i:02d}"
                break
        else:
            if year:
                spec.update({"from": year[0] + "-01-01", "until": year[0] + "-12-31"})
    if not spec.keys() & {"account", "text", "amount"}:
        spec["account"] = "4010"
    return spec


def _text(language, key, **values):
    return say(language, "cmp." + _LABEL.get(key, "post." + key), **values)


def entry(make, rid):
    spec = {k: dict(type="boolean" if k == "who" else "date" if v in ("start", "end") else "string",
                    label=" / ".join(_text(lang, v) for lang in ("en", "et"))) for k, v in _FIELDS.items()}
    doc = make(rid, "modNL", *(_text(lang, k) for k in ("title", "question") for lang in ("en", "et")), _ENTRY, spec)
    doc["verified"]["spec"] = {"account": "4010"}
    doc["run_hint"] = ("Give account, text or amount. Use 4000:4999 or up to 10 accounts. Text matches part of a posting. "
                       "Amount matches either side exactly. Default period is year to date. Set who=true only to see who posted. "
                       "If the dates shown span more than 5,000 transactions, ask for a shorter period.")
    return doc


def excel_spec(field, value, language):
    return _text(language, _FIELDS[field]), value


def with_person(spec, language, where, group_by, select):
    """A question that filters or groups by the person needs the column, also without who=true."""
    person = {_text(language, "who"), _text("en", "who")}
    asked = [*(where or {}), *(select or []), *(group_by if isinstance(group_by, (list, tuple)) else str(group_by or "").split(","))]
    return {**spec, "who": True} if person.intersection(name.strip() for name in asked) else spec


def who(spec):
    return reports._typed(spec.get("who"), "boolean")


def _accounts(spec):
    given = spec.get("account", "")
    values = given if isinstance(given, list) else str(given or "").split(",")
    return list(dict.fromkeys(str(v).strip() for v in values if str(v).strip()))


def _options(spec, today):
    accounts = _accounts(spec)
    text = str(spec.get("text") or "").strip()
    raw = "".join(str(spec.get("amount", "")).split())
    if raw and not re.fullmatch(rf"[+-]?(?:\d+(?:[.,]\d*)?|[.,]\d+|{_GROUPED})", raw):
        raise ValueError
    amount = _cell(raw) if raw else None
    if len(accounts) > 10 or any("," in a or (":" in a and len(accounts) > 1) for a in accounts):
        raise ValueError
    if not accounts and not text and amount is None:
        raise ValueError
    if "month" in spec:
        if spec.keys() & {"from", "until", "sStartDate", "sEndDate"}:
            raise ValueError
        start, end = vat_check._month(spec, today)
    else:
        start = date.fromisoformat(spec.get("from", spec.get("sStartDate", f"{today.year}-01-01")))
        end = date.fromisoformat(spec.get("until", spec.get("sEndDate", today.isoformat())))
    if end < start or not accounts and (end.year, end.month, end.day) >= (start.year + 1, start.month, start.day):
        raise ValueError
    return accounts, text, amount, start, end


def check_spec(spec, language, today):
    try:
        _options(spec, today)
    except (ValueError, TypeError, ArithmeticError):
        raise reports.SpecError(_text(language, "bad")) from None


def _balance(spec):
    accounts = _accounts(spec)
    return len(accounts) == 1 and ":" not in accounts[0] and not spec.get("text") and spec.get("amount") in (None, "")


def headings(language, spec, *, filtered=False):
    columns = ["account", "name", "transaction", "date", "text", "debit", "credit"]
    if not filtered and _balance(spec):
        columns.append("balance")
    if who(spec):
        columns.append("who")
    return [_text(language, k) for k in columns]


def _blocks(rows):
    """The account heading is one cell, the opening four, a posting seven and the closing six.
    The report prints a block even for accounts with no matching text. A title alone has two columns.
    Archived transactions and opening balances are rows of their own (ARCHIVE:648, FB:1). Books leaves the
    archived ones out of its transaction count and prints their credit with a minus.
    On some accounts credit is plus in the printed balances: the first posting tells which. Opening and
    closing leave here as debit less credit. The closing is the last running balance, because Books
    prints 0 there when the period has archived sums only.
    """
    if len(rows) >= 4 and all(len(r) == 2 for r in rows) and any(
            re.search(_DAY + r"\s*:\s*\d", r["c2"]) for r in rows):
        return []
    blocks, lines = [], None
    for row in rows:
        cells = list(row.values())
        if len(cells) == 1:
            if lines is not None:
                raise ValueError
            _, code, *name = cells[0].split(" ", 2)
            lines, opening, carried = [], Decimal(0), 0
        elif lines is not None:
            if len(cells) == 4:
                opening = _cell(cells[2])
            elif len(cells) == 7 and re.fullmatch(_DAY, cells[1]):
                number, day, text, debit, credit, balance = cells[:6]
                credit = _cell(credit) if credit else None
                if ":" in number:
                    carried += 1
                    credit = credit and abs(credit)
                lines.append((number, day, text, _cell(debit) if debit else None, credit, _cell(balance)))
            elif len(cells) == 6:
                if not len(lines) - carried <= int(cells[2]) <= len(lines):
                    raise ValueError
                before, sign = opening, 1
                for *_, dr, cr, balance in lines:
                    if balance != before:
                        sign = 1 if balance - before == (dr or 0) - (cr or 0) else -1
                        break
                closing = lines[-1][5] if lines else _cell(cells[4])
                if _cell(cells[4]) != closing and len(lines) > carried:
                    raise ValueError
                blocks.append((code, "".join(name), sign * opening, lines, sign * closing))
                lines = None
    if lines is not None or not blocks:
        raise ValueError
    return blocks


def _read(reader, hr_gate, reg, key, span, fields, limit, *, parse=erp.list_records, **params):
    if hr_gate(register=reg) or records._read_refusal(reg, key, fields.split(",")):
        return None
    try:
        reply = reader.rest_get("/" + reg, sort=key, range=span, fields=fields, limit=limit, timeout=15, **params)
        return parse(reply.body, reg)
    except (erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.ErpError, erp.HTTPException):
        return None


def _totals(reader, hr_gate, text, start, end, amount):
    exact = format(amount, ".2f" if amount.as_tuple().exponent >= -2 else "f")
    rows = _read(reader, hr_gate, "TRVc", "TransDate", f"{start}:{end}", "TransDate,IntYc,Number,DSum", 101,
                 **{"filter.DSum": exact})
    notes = []
    if rows is None or len(rows) > 100:
        notes.append(text("unread"))
    numbers = [f"{r['IntYc']}/{r['Number']} ({r['TransDate']})" for r in (rows or [])[:100]
               if r.get("DSum") and _cell(r["DSum"]) == amount and r.get("IntYc") and r.get("Number") and r.get("TransDate")]
    if numbers:
        notes.append(text("totals") + " – " + ", ".join(numbers))
    elif not notes:
        notes.append(text("none_total") if not rows else text("unread"))
    return notes


def signs(reader, rows, header, notes, language, hr_gate, where, limit, full_table, required):
    """Report prefixes depend on the answer language. Match the number and posting details."""
    match = reports._prepare_where(where)
    shown = [r for r in rows if match(r)][:limit]
    if not full_table:
        shown = reports.fit_budget({"rows": shown})["rows"]
    if not shown:
        return
    try:
        days = [dates.to_wire("TransDate", r[header[3]], lambda: dates.erp_format(reader.session),
                              date_only=True) for r in shown]
    except ValueError:
        notes.append(_text(language, "signs"))
        if required:
            return {"id": ID, "error": "report_error", "why": notes[-1]}
        return
    transactions = _read(reader, hr_gate, "TRVc", "TransDate", f"{min(days)}:{max(days)}",
                         "IntYc,Number,TransDate,Sign,AccNumber,DebVal,CredVal", 5001,
                         parse=erp.records_with_lines)
    if transactions is None or len(transactions) > 5000:
        if required:
            if transactions is not None:
                why = say(language, "cmp.late.transactions", most=5000) + " " + _text(language, "shorter")
                return {"id": ID, "error": "report_error", "why": why}
            status = getattr(reader, "last_status", None)
            source = f"TRVc (HTTP {status})" if status and status != 200 else "TRVc"
            why = _text(language, "signs") + " " + say(language, "cmp.asset.unread", names=source)
            return {"id": ID, "error": "access_denied" if status == 403 else "report_error", "why": why}
        notes.append(_text(language, "shorter"))
        return

    found = {}
    for head, lines in transactions:
        for line in lines.values():
            key = (head.get("Number"), head.get("TransDate"), line.get("AccNumber"),
                   _cell(line.get("DebVal", "")), _cell(line.get("CredVal", "")))
            found.setdefault(key, set()).add(head.get("Sign", ""))
    for row, day in zip(shown, days):
        key = (row[header[2]].rsplit(".", 1)[-1], day, row[header[0]], _cell(row[header[5]]), _cell(row[header[6]]))
        codes = found.get(key, ())
        if len(codes) == 1:
            row[header[-1]] = next(iter(codes))
    if any(not row[header[-1]] for row in shown):
        notes.append(_text(language, "signs"))


def run(reader, spec, language, hr_gate, today, *, filtered=False, full_table=False):
    accounts, query, amount, start, end = _options(spec, today)
    text = partial(_text, language)
    title = f"{text('title')} {start} – {end}"
    doc = remote_catalog.report(_REPORT)
    balance_column = not filtered and _balance(spec)
    show_user = who(spec)

    def unavailable(reason, detail=None):
        last = min(end, start.replace(day=monthrange(start.year, start.month)[1]))
        call = f'find_records("TRVc", "TransDate", "{start}:{last}")'
        why = {"fields_unverified": "fields", "fields_unavailable": "fields", "access_denied": "denied",
               "not_runnable": "denied", "unknown_layout": "layout"}.get(reason, "failed")
        note = text("blocked", why=text(why), reason=reason, call=call)
        if full_table or reason == "access_denied":
            return {"id": ID, "error": reason, "why": detail or note, "notes": [note]}
        return title, [], [note]

    def side(value):
        """A balance without a sign: Books prints credit as plus on some accounts and as minus on others."""
        shown = amount_text(language, abs(value))
        return f"{shown} ({text('debit' if value > 0 else 'credit')})" if value else shown

    values, notes, counts = [], [], []
    for account in accounts or [""]:
        given = {"sStartDate": start.isoformat(), "sEndDate": end.isoformat()}
        if account:
            given["f4"] = account
        if query:
            given["Stext"] = query
        got = hr_gate(doc=doc) if doc else {"error": "not_runnable"}
        if reader.remaining() <= 0:
            return unavailable("too_slow")
        if not got:
            got = reports.run(doc, reader.session, given, raw=True, language="no" if language == "nb" else language,
                              timeout=min(60, reader.remaining()))
        if "error" in got:
            return unavailable(got["error"], got.get("why"))
        if not got["records"]:
            if full_table:
                return {"id": ID, "error": "report_error", "why": " ".join(got["notes"]), "notes": got["notes"]}
            return title, [], got["notes"]
        try:
            blocks = _blocks(got["records"])
        except (ValueError, InvalidOperation):
            return unavailable("unknown_layout")
        if not blocks and account and ":" not in account:
            notes.append(text("none", code=account) if not query else text("empty"))
            if _read(reader, hr_gate, "AccVc", "AccNumber", account, "AccNumber", 1) == []:
                notes.append(text("missing", code=account))
        for code, name, opening, lines, closing in blocks:
            debit = credit = Decimal(0)
            before = len(values)
            for number, day, description, dr, cr, balance in lines:
                if amount is not None and amount not in (dr, cr):
                    continue
                debit += dr or 0
                credit += cr or 0
                row = [code, name, number, day, description, _printed(dr or 0), _printed(cr or 0)]
                if balance_column:
                    row.append(_printed(balance))
                if show_user:
                    row.append("")
                values.append(row)
            if not filtered and len(values) > before:
                figures = {"debit": debit, "credit": credit, "change": debit - credit}
                if not query and amount is None:
                    figures = {"opening": opening, **figures, "closing": closing}
                counts.append(len(values) - before)
                notes.append(f"{code} · {text('title')} {len(values) - before} · " +
                             " · ".join(f"{text(k)} {amount_text(language, v) if k in ('debit', 'credit') else side(v)}"
                                        for k, v in figures.items()))
    if query and not accounts and len(notes) > 20:
        ranked = sorted(zip(counts, notes), key=lambda pair: pair[0], reverse=True)
        notes = [note for _, note in ranked[:20]] + [text("more", n=len(ranked) - 20)]
    if not values:
        if not notes:
            notes.append(text("empty"))
        if amount is not None and not filtered:
            notes.extend(_totals(reader, hr_gate, text, start, end, amount))
    return title, values, notes
