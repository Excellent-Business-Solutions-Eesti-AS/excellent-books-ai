"""Prepare a new expense claim. Never use a partial history to choose a posting."""

from dataclasses import asdict
from datetime import date
from decimal import Decimal

from . import claim_history as history, control, dates, erp, records
from .page_texts import translated
from .preview_texts import message


def person(session, header):
    """Resolve the employee before field discovery. A shared login is never an employee."""
    from .changes import ChangeError

    keys = [k for k in header if k.casefold() == "person"]
    values = {header[k] for k in keys if header[k]}
    if len(values) > 1:
        raise ChangeError("Person has two different values. Give one employee code.")
    given = next(iter(values), "")
    key = keys[0] if keys else "Person"
    for duplicate in keys[1:]:
        del header[duplicate]
    lookup = getattr(session, "signed_in_person", None)
    try:
        signed_in = lookup() if lookup else None
    except erp.MyStandardUnavailable:
        if not given:
            raise
        signed_in = None
    if given:
        header[key] = given
        return "colleague" if signed_in and signed_in.casefold() != given.casefold() else "given"
    if signed_in:
        header[key] = signed_in
        return "signed_in"


def _iso(value, fmt, field="TransDate"):
    if not value:
        return ""
    day = dates.to_wire(field, value, fmt, local=False)
    if not dates.is_iso_day(day):
        raise ValueError(f"{field}: {value!r} is not a date. Write it as YYYY-MM-DD.")
    return day


def _past(reader, day, fmt):
    end = date.fromisoformat(day)
    try:
        start = end.replace(year=end.year - 1)
    except ValueError:  # 29 February
        start = end.replace(year=end.year - 1, day=28)
    low = first = start.isoformat()
    pages = []
    overlap = None
    # REST sorts only upwards. Keep complete dates, resume at the lookahead date
    # and consume the newest page first. A date too large to page is unread.
    while True:
        reply = reader.rest_get("/ExpVc", sort="TransDate", range=f"{low}:{day}", timeout=10,
                                fields="TransDate,SerNr,OKFlag,Person,Name,VECode,VEName,Comment,AccNumber,VATCode",
                                limit=records.READ_CAP + 1)
        page = erp.records_with_lines(reply.body, "ExpVc")
        if overlap and not any(h.get("SerNr") == overlap for h, _ in page):
            raise ValueError("Missing claim at page boundary")
        if len(page) <= records.READ_CAP:
            pages.append(page)
            break
        edge = page[-1][0]
        boundary = _iso(edge.get("TransDate"), fmt)
        if not low < boundary <= day:
            raise ValueError("Incomplete date range")
        pages.append([(h, rows) for h, rows in page if h.get("TransDate") != edge["TransDate"]])
        overlap = edge["SerNr"]
        low = boundary

    for page in reversed(pages):
        for head, rows in reversed(page):
            if head.get("OKFlag") != "1":
                continue
            try:
                when = _iso(head.get("TransDate"), fmt)
            except ValueError:
                continue
            if not first <= when <= day:
                continue
            for row in rows.values():
                yield history.Past(int(head["SerNr"]), when, head.get("Person", ""), head.get("Name", ""),
                                   row.get("VECode", ""), row.get("VEName", ""), row.get("Comment", ""),
                                   row.get("AccNumber", ""), row.get("VATCode", ""))


def _rates(reader, fmt):
    reply = reader.rest_get("/VATCodeBlock", fields="VATCode,IncVatpr,ExVatpr,ValidFrom,ValidUntil", timeout=10)
    if len(erp.list_records(reply.body, "VATCodeBlock")) != 1:
        raise ValueError("Incomplete VAT block")
    for row in erp.list_lines(reply.body, "VATCodeBlock"):
        if not row.get("VATCode"):
            continue
        if row.get("IncVatpr"):
            share = Decimal(row["IncVatpr"])
        else:
            ex = Decimal(row.get("ExVatpr", "0"))
            share = 100 * ex / (100 + ex)
        if not share.is_finite():
            raise ValueError("Invalid VAT rate")
        yield history.Rate(row["VATCode"], share, _iso(row.get("ValidFrom"), fmt), _iso(row.get("ValidUntil"), fmt))


def _read(session, day, need_rates):
    from . import comparisons

    reader = comparisons._Reader(session, records._now(), seconds=10)
    reader.check_company_access = True
    fmt = getattr(session, "_erp_date_format", None)

    def complete(rows):
        try:
            result = list(rows)
            if reader.remaining() > 0:
                return result
        except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain, erp.RestApiNotAllowed):
            raise
        except (OSError, erp.HTTPException, erp.ErpError, ArithmeticError, ValueError, KeyError):
            pass
        return None

    past = complete(_past(reader, day, fmt))
    rates = complete(_rates(reader, fmt)) if need_rates else []
    return past, rates


def _account_names(session):
    """An unread chart leaves the names out of the preview and choices."""
    from . import comparisons

    reader = comparisons._Reader(session, records._now(), seconds=5)
    reader.check_company_access = True
    try:
        reply = reader.rest_get("/AccVc", sort="AccNumber", fields="AccNumber,Comment", timeout=5)
        return {r.get("AccNumber"): r.get("Comment", "") for r in erp.list_records(reply.body, "AccVc")}
    except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain, erp.RestApiNotAllowed):
        raise
    except (OSError, erp.HTTPException, erp.ErpError, ValueError):
        return {}


def _way_list(line):
    return line.get("WayList", "") not in ("", "0")


def _vat_reason(matches, account, rates, day):
    known = [r for r in matches if r.account == account and r.vat.strip()]
    if not known:
        return "no_vat"
    if history._agreed(known, "vat") is None:
        return "mixed_vat"
    if history.vat_code(known, account, rates, day, None, None) is None:
        return "invalid_vat"
    return "amount"


def _sources(groups, names):
    def account(code):
        return f"{code} {names[code]}" if names.get(code) else code

    for (key, claim, earlier, fields), rows in groups.items():
        numbers = [r["line"] for r in rows]
        if key == "given" and len(fields) == 2:
            codes = dict.fromkeys(r["AccNumber"] for r in rows)
            shown = ", ".join(map(account, codes)) if any(map(names.get, codes)) else ""
            yield message("claim.pair_given", lines=numbers, names=f" ({shown})" if shown else "")
            continue
        values = {}
        for field, _ in fields:
            codes = dict.fromkeys(r[field] for r in rows)
            values[field] = ", ".join(map(account, codes) if field == "AccNumber" else codes)
        yield message("claim." + key, lines=numbers, fields=values, claim=claim, earlier=earlier)


def order_fields(row):
    """Books fills in the name from the supplier code, the text and VAT from the account, and the VAT from the sum
    (measured, tools/probes/claim_line_text.py). What the person gave goes after what overwrites it."""
    first, last = ("line", "ExpDate", "VECode", "VEName", "AccNumber"), ("Sum", "VATCode", "VATSum")
    for field in [f for f in first if f in row] + [f for f in row if f not in first + last] + [f for f in last if f in row]:
        row[field] = row.pop(field)


def fill_claim(session, header, lines, language, person_source):
    """Field names have Books' spelling. Keep the sources out of the form."""
    from . import changes

    known = []

    def fmt():
        if not known:
            known.append(changes._fresh_date_format(session))
        return known[0]

    today = not header.get("TransDate")
    try:
        header["TransDate"] = day = _iso(header.get("TransDate"), fmt) or date.today().isoformat()
        for line in lines:
            if line.get("ExpDate"):
                line["ExpDate"] = _iso(line["ExpDate"], fmt, "ExpDate")
    except ValueError as exc:
        raise changes.ChangeError(str(exc)) from None

    need_rates = any(not _way_list(r) or (r.get("VATSum") and r.get("Sum")) for r in lines)
    past, rates = _read(session, day, need_rates)
    employee = header["Person"]
    named = [p for p in past or () if p.person.casefold() == employee.casefold() and p.name]
    if named:
        employee += ", " + max(named, key=lambda p: (p.day, p.claim)).name
    sources = [message("claim." + person_source, field="Person", value=employee)]
    if today:
        sources.append(message("claim.today", day=day))
    warnings, questions, reasons = [], [], []
    groups, by_books = {}, []
    for row in lines:
        number = row["line"]
        when = row.get("ExpDate") or day
        if not row.get("ExpDate"):
            warnings.append(message("claim.no_date", line=number, day=day))
        matches = history.matching(past or [], row.get("VECode", ""), row.get("VEName", ""), row.get("Comment", ""))
        total, vat = changes._amount(row.get("Sum")), changes._amount(row.get("VATSum"))
        reason = "unread" if past is None else "empty"
        missing = []
        origins = {}
        for field in ("AccNumber", "VATCode"):
            if row.get(field):
                origins.setdefault(("given", None), {})[field] = 0
                if field == "VATCode" and total is not None and vat is not None:
                    valid = [r for r in rates or () if r.code == row[field] and history.valid_on(r, when)]
                    if not valid:
                        warnings.append(message("claim.unchecked", line=number))
                    elif all(history.vat_differs(r, total, vat) for r in valid):
                        warnings.append(message("claim.mismatch", line=number))
                continue
            if _way_list(row):
                continue
            if field == "AccNumber":
                found = history.account(matches)
                if not found and history.choices(matches):
                    reason = "mixed"
            else:
                account = row.get("AccNumber", "")
                found = history.vat_code(matches, account, rates or [], when, total, vat) if not missing else None
                if rates is None and past is not None and not missing:
                    reason = "settings_unread"
                elif not found and matches and not missing:
                    reason = _vat_reason(matches, account, rates, when)
            if found:
                row[field] = found.value
                key = "by_amount" if found.claim is None else "found"
                origins.setdefault((key, found.claim), {})[field] = found.earlier
            else:
                missing.append(field)
        if missing:
            same = [r for r in matches if r.account and r.account == row.get("AccNumber")]
            choices = history.choices(same or matches)
            questions.append(dict(line=number, missing=missing, choices=[asdict(c) for c in choices]))
            reasons.append(translated(language, "claim." + reason).format(line=number))
        for (key, claim), fields in origins.items():
            # VAT history already counts only uses of this account and code together.
            earlier = min(fields.values())
            if earlier:
                key = "earlier"
            group = tuple((field, None if key == "given" else row[field]) for field in fields)
            groups.setdefault((key, claim, earlier, group), []).append(row)
        if not row.get("VATSum"):
            row.pop("VATSum", None)
            valid = [r for r in rates or () if r.code == row.get("VATCode") and history.valid_on(r, when)]
            if row.get("VATCode") and (not valid or any(r.percent for r in valid)):
                by_books.append(number)
        order_fields(row)
    if questions:
        choices = [choice for question in questions for choice in question["choices"]]
        names = _account_names(session) if choices else {}
        for choice in choices:
            choice["name"] = names.get(choice["account"], "")
        reasons.append(translated(language, "claim.ask"))
        return {"error": "claim_needs_answers", "why": " ".join(reasons), "lines": questions}
    names = _account_names(session) if any(r.get("AccNumber") for r in lines) else {}
    sources.extend(_sources(groups, names))
    if by_books:
        sources.append(message("claim.books_vat", lines=by_books))
    return {"sources": sources, "warnings": warnings}
