"""Waiting contract periods, with the invoice dates calculated from the original start."""
import re
from bisect import bisect_right
from calendar import monthrange
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal
from functools import partial

from . import card_gaps, control, erp, privacy, records, reports
from .comparison_texts import amount_text, plural, say
from .ledger_check import _value
from .year_check import _show, _valid

ID = "MCP/contracts-due"
_CONTRACT = re.compile(r"\b(contracts?\b|leping\w*\b)")
# The person's own word for a contract. The AI gives the rest in English.
_ABROAD = re.compile(r"\b(sopimu\w*|līgum\w*|sutar(?:t|č)\w*|avtal\w*)\b")
_BILLING = re.compile(r"^(?:contracts? due|due contracts?)[?.!\s]*$|\bare due[?.!\s]*$|"
                      r"\b(due\b.*\b(invoic|bill)|(?:invoice|billing) due\b|never (?:been )?(invoic|bill)|"
                      r"(?:not(?: yet)?|yet to be) (?:invoiced|billed)|uninvoiced|invoicing\b.*\bskip|skip\b.*\binvoic|"
                      r"to (?:invoice|bill)\b|(?:should|need|must)\b.*\b(invoic|bill)|haven['’]t been (?:invoiced|billed)\b|"
                      r"arveldamata|arveldada\b|arve\w* (?:on tegemata|koostamata)|jät\w* .*vahele|"
                      r"(?:pole|ei ole) .*arve\w* (?:tehtud|koostatud))")
_NOT_FOR = re.compile(
    r"\b(employ\w*|purchas\w*|supplier|vendor|unpaid|paid|overdue invoices?|"
    r"ostu\w*|tööleping\w*|tasumata|maksmata|laekumata)\b|"
    r"\b(?:contract|leping\w*)\s+(?:(?:no\.?|nr\.?|number)\s*)?#?\s*\d+\b|"
    r"\b(?:contract list|lepingute nimekiri)\b|"
    r"\b(how (?:do|to|can)|where (?:do|can)|kuidas|kus saab)\b.*\b(run|create|make|invoice|koosta\w*|käivita\w*)\b|"
    r"\b(make|create|draft|enter|add|koosta|tee|sisesta|lisa)\b.*" + _CONTRACT.pattern)
_HEAD = ("SerNr CustCode Addr0 OKFlag startDate endDate CancelDate lastInvDate "
         "perLength perType invDtype invDays Sum4 Sum3 CurncyCode")
_ROW_PERIOD = ("perLength", "startDate", "endDate")
_HEADINGS = ("contract", "customer", "state", "periods", "first", "last", "net_period",
             "net_waiting", "currency", "invoiced", "reason")


def matches(question, keywords):
    question, keywords = (text.casefold() for text in (question or "", keywords or ""))
    if _NOT_FOR.search(question):
        return False
    if question and not (_CONTRACT.search(question) or _ABROAD.search(question)):
        return False
    return any(_CONTRACT.search(text) and _BILLING.search(text) and not _NOT_FOR.search(text)
               for text in (question, keywords))


def _text(language, key, **values):
    return say(language, "cmp.contract." + key, **values)


def entry(make, rid):
    spec = {key: dict(type=kind, label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et")))
            for key, kind in (("date", "date"), ("customer", "string"))}
    doc = make(rid, "modCO", *(_text(lang, key) for key in ("title", "question") for lang in ("en", "et")),
               _BILLING.pattern, spec)
    for language, field in (("en", "answers"), ("et", "answers_et")):
        doc[field].extend(_text(language, "examples").split("\n"))
    return doc


def headings(language, spec):
    return [_text(language, key) for key in _HEADINGS]


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def check_spec(spec, language):
    if "date" in spec and not _valid(spec["date"]):
        raise reports.SpecError(_text(language, "bad_date"))
    if "customer" in spec and (not isinstance(spec["customer"], str) or not spec["customer"].strip()):
        raise reports.SpecError(_text(language, "bad_customer"))


def check_sums(sums, language):
    if sums and any(_text(language, key) in sums for key in ("net_period", "net_waiting")):
        raise reports.SpecError(_text(language, "no_sum"))


def _read(reader, hr_gate, register, fields, *, sort="", span=""):
    from .comparisons import _listing

    names = fields.split()
    if (reader.remaining() <= 0 or hr_gate(register=register) or records._read_refusal(register, sort, names)
            or _listing(reader.session, register, names)):
        return None
    params = {"sort": sort, "limit": records.READ_CAP} if sort else {}
    if span:
        params["range"] = span
    try:
        reply = reader.rest_get("/" + register, fields=",".join(names), timeout=records.TIMEOUT, **params)
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        return None
    if reader.remaining() > 0:
        if register == "COVc":
            return erp.records_with_lines(reply.body, register)
        return records.list_records(reply.body, register)


def _day(raw):
    if raw and not _valid(raw):
        raise ValueError("Invalid contract date")
    return date.fromisoformat(raw) if raw else None


def _waiting(head, start, length, cutoff):
    end, cancel, last = (_day(head.get(field)) for field in ("endDate", "CancelDate", "lastInvDate"))
    per_type, invoice_type = (head.get(field) or "0" for field in ("perType", "invDtype"))
    days = int(head.get("invDays") or 0)
    if per_type not in ("0", "1") or invoice_type not in ("0", "1") or days < 0:
        raise ValueError("Invalid billing interval")
    offset = days if invoice_type == "1" else -days
    stop = min(end or date.max, cancel or date.max, cutoff if end else date.max)
    if stop < start:
        return 0, None, None

    if per_type == "1":
        possible = (stop - start).days // length + 1

        def period_start(n):
            return start.toordinal() + n * length
    else:
        start_month = start.year * 12 + start.month - 1
        possible = (stop.year * 12 + stop.month - 1 - start_month) // length + 1

        def period_start(n):
            year, month = divmod(start_month + n * length, 12)
            month += 1
            return date(year, month, min(start.day, monthrange(year, month)[1])).toordinal()

    # Find the two bounds in the same start-anchored sequence, even for long daily contracts.
    first = bisect_right(range(possible), (last.toordinal() if last else 0) - offset, key=period_start)
    past = bisect_right(range(possible), min(stop.toordinal(), cutoff.toordinal() - offset), key=period_start)
    if first >= past:
        return 0, None, None
    return (past - first, date.fromordinal(period_start(first) + offset),
            date.fromordinal(period_start(past - 1) + offset))


def _skip(head):
    if (head.get("OKFlag") or "0") == "0":
        return "unconfirmed"
    if not head.get("startDate"):
        return "no_start"
    if (head.get("perLength") or "0") == "0":
        return "zero_period"


def _classify(head, lines, customers, calendar_months, cutoff):
    if reason := _skip(head):
        return "skipped", reason
    customer = customers.get(head.get("CustCode"))
    if customer is None:
        return "check", "customer_unchecked"
    if customer.get("OnHoldFlag") == "1":
        return "skipped", "on_hold"
    if customer.get("blockedFlag") == "1":
        return "skipped", "blocked"
    gross = _value(head, "Sum4")
    if not gross:
        return "nothing", "zero_value"
    if any(line.get(field) not in (None, "", "0") for line in lines.values() for field in _ROW_PERIOD):
        return "check", "row_period"
    if calendar_months is None:
        return "check", "settings_unchecked"
    if calendar_months:
        return "check", "calendar_month"

    length = int(head["perLength"])
    net = gross - _value(head, "Sum3")
    if length <= 0 or head.get("OKFlag") != "1" or not net.is_finite():
        raise ValueError("Invalid contract values")
    count, first, last = _waiting(head, _day(head["startDate"]), length, cutoff)
    if not count:
        return "current", ""
    return "due", "", count, first, last, net


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    title = text("title")
    warnings = reader.unread = {}

    def read(register, fields, *, sort="", span=""):
        rows = _read(reader, hr_gate, register, fields, sort=sort, span=span)
        if rows is None or (not sort and len(rows) != 1):
            warnings[register] = text("unread", register=register)
        elif sort and len(rows) >= records.READ_CAP:
            warnings[register] = text("contract_cap")
        else:
            return rows

    code = spec.get("customer", "").strip()
    span = f"{code}:{code}" if code and not card_gaps._ODD_RANGE_VALUE.search(code) else ""
    # Books uses the same keys for the header and for overrides in its rows.
    contracts = read("COVc", _HEAD, sort="CustCode" if span else "SerNr", span=span)
    if contracts is None:
        return title, [], list(warnings.values())
    contracts = [(head, lines) for head, lines in contracts if not code or head.get("CustCode") == code]
    if not contracts:
        return title, [], [text("no_contracts_customer", code=code) if code else text("no_contracts")]
    if any(not head.get("SerNr") for head, _ in contracts):
        warnings["COVc"] = text("unread", register="COVc")
        return title, [], list(warnings.values())

    codes = {head["CustCode"] for head, _ in contracts if head.get("CustCode") and not _skip(head)}
    customers = {}
    calendar_months = None
    if codes:
        try:
            read_cards = card_gaps._Reads(reader, hr_gate).read
            contacts = card_gaps._cards(read_cards, "CUVc", "Code OnHoldFlag blockedFlag", codes)
            customers = {row["Code"]: row for row in contacts
                         if all((row.get(field) or "0") in ("0", "1") for field in ("OnHoldFlag", "blockedFlag"))}
            if codes.difference(customers):
                warnings["CUVc"] = text("customer_missing")
        except card_gaps._Unread as exc:
            if isinstance(exc.__cause__, erp.RestApiNotAllowed):
                raise exc.__cause__
            warnings["CUVc"] = text("unread", register="CUVc")
        settings = read("ContractSetBlock", "EXCCalcType")
        if settings is not None:
            setting = settings[0].get("EXCCalcType") or "0"
            if setting in ("0", "1"):
                calendar_months = setting == "1"
            else:
                warnings["ContractSetBlock"] = text("unread", register="ContractSetBlock")

    cutoff = _day(spec.get("date")) or today
    due, other, skipped = [], defaultdict(list), Counter()
    current = never = 0
    for head, lines in contracts:
        try:
            state, reason, *waiting = _classify(head, lines, customers, calendar_months, cutoff)
        except (ValueError, ArithmeticError):
            state, reason, waiting = "check", "bad_data", []
        if state == "current":
            current += 1
            continue
        name = privacy.mask_private_keys(head.get("Addr0") or head.get("CustCode", ""))[0]
        last_invoice = head.get("lastInvDate", "")
        row = (head["SerNr"], name, text(state), None, "", "", None, None, head.get("CurncyCode", "") if state == "due" else "",
               _show(last_invoice) if _valid(last_invoice) else "", text(reason) if reason else "")
        if state == "due":
            count, first, last, net = waiting
            due.append((first, last, count, net, row))
            never += not last_invoice and not any(line.get("lastInvDate") for line in lines.values())
        else:
            other[state].append(row)
            if state == "skipped":
                skipped[reason] += 1

    base = ""
    if any(not row[8] for _, _, _, _, row in due):
        currency = read("BaseCurBlock", "BaseCur1")
        base = currency[0].get("BaseCur1", "") if currency else ""
        if not base:
            warnings["BaseCurBlock"] = text("unread", register="BaseCurBlock")
    totals = defaultdict(Decimal)
    table = []
    for first, last, count, net, row in sorted(due, key=lambda item: (item[0], item[-1][0])):
        currency = row[8] or base or text("base_currency")
        total = count * net
        totals[currency] += total
        table.append((*row[:3], count, _show(first.isoformat()), _show(last.isoformat()), float(net), float(total),
                      currency, *row[9:]))
    notes = _notes(text, language, due, other, skipped, totals, current, never, cutoff, warnings)
    table.extend(row for state in ("skipped", "nothing", "check") for row in other[state])
    return title, table, notes


def _notes(text, language, due, other, skipped, totals, current, never, cutoff, warnings):
    if due:
        amounts = ", ".join(f"{amount_text(language, amount)} {currency}" for currency, amount in sorted(totals.items()))
        periods = plural(language, "cmp.contract.period_count", sum(item[2] for item in due))
        notes = [plural(language, "cmp.contract.due_count", len(due), periods=periods, amounts=amounts)]
    else:
        notes = [text("none_checked" if other["check"] else "none_due")]
    if skipped:
        notes.append(text("skip_count", n=sum(skipped.values()),
                          reasons=", ".join(f"{text(reason)} ({n})" for reason, n in skipped.most_common())))
    if other["nothing"]:
        notes.append(text("nothing_count", n=len(other["nothing"])))
    if current:
        notes.append(plural(language, "cmp.contract.current", current))
    if due:
        if never:
            notes.append(text("never", n=never))
        notes.append(text("old_gaps"))
    if other["check"]:
        notes.append(text("preview", n=len(other["check"])))
    notes.extend(warnings.values())
    notes.append(text("menu", day=_show(cutoff.isoformat())))
    return notes
