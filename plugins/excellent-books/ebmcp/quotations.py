"""Follow-up and outcomes from one register of sales quotations."""
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal
from functools import cache, partial

from . import control, dates, erp, money, privacy, records, reports
from .comparison_texts import amount_text, decimal_sign, say
from .ledger_check import _value
from .year_check import _read, _show, _valid, time_limit

FOLLOW = "MCP/quotations-to-follow-up"
RESULTS = "MCP/quotation-results"
_REG = "QTVc"
_HEADER = "SerNr QTDate CustCode Addr0 SalesMan ValidUntilDate OrderNr Rejected Closed Sum4 Sum3 BaseSum4 CurncyCode"
_LINES = "Quant Invd Invoiced"
_DECISION_FIELDS = "SerNr QTDate RejectDate CustCode Addr0 SalesMan OrderNr Sum4 Sum3 CurncyCode Rejected"
_ACCEPT = r"accept(?:ed)?|say yes|said yes|heakskiidu|aktsepteeri\w*|vastu (?:võet|võt)\w*|(?:võet|võt)\w* vastu"
_REJECT = r"reject(?:ed)?|declin(?:e|ed)|say no|said no|tagasi ?lük\w*|lük\w* tagasi|ütles ära"
_DECISION = {"accepted": rf"\b(?:{_ACCEPT})\b", "rejected": rf"\b(?:{_REJECT})\b"}
_NOT = r"(?:\b(?:not|never|ei|pole|polnud)|n['’]t)\b(?: \w+){0,4} "
_NEGATED = (rf"{_NOT}(?:{_ACCEPT}|{_REJECT})\b|"
            r"\b(?:unaccepted|aktsepteerimata|vastu võtmata)\b")
_QUOTE = r"\b(quotations?|quotes?|(?:müügi|hinna)?pakkum\w*)\b"
_FOLLOW = (r"\b(open|outstanding|chase|follow[ -]?up|expir\w*|valid[ -]until|overdue|"
           r"avatud|aegu\w*|kehti\w*|järeltegev\w*|järelkõne\w*|järelkontroll\w*|üle küsi\w*)\b")
_WON = r"\b(won(?!['’]t)|wins?|võit(?:s|nud)\w*)\b"
_CONVERSION = r"(?:bec[ao]me|becom\w*|turn\w* into|end(?:s|ed)? up as|convert\w* (?:to|into))"
_NO_ORDER = _NOT + _CONVERSION + r" (?:an? )?(?:confirmed )?(?:sales )?orders?\b"
_RESULTS = (r"\b(win rates?|conversion rates?|võidumäär\w*|edukuse määr\w*)\b|"
            + _CONVERSION + r".*\borders?\b|"
            r"\b(?:have|got) (?:an? )?(?:sales )?orders?\b|"
            r"\b(tellimuse[dk]s?|tellimusteks)\b.*\b(sai[dm]?|saab|saanud|muutus\w*)\b|"
            r"\b(sai[dm]?|saab|saanud|muutus\w*|jõudis\w*|jõuab|läks)\b.*\btellimus\w*|" + _WON)
_RATE = r"\b(win rates?|võidumäär\w*|edukuse määr\w*)\b"
_NOT_FOR = (r"^\s*(?:how (?:to\b|(?:do|can)\b(?!\s+our\b))|kuidas\b(?!\s+meie\b)|kus saab\b)|"
            r"\b(purchas\w*|supplier|vendor|ostu\w*|tarnija\w*)\b|"
            r"\b(?:unconfirmed|open|outstanding) (?:sales )?orders?\b|"
            r"\borders?\b.*\b(?:remain|are|is) (?:unconfirmed|open|outstanding)\b|"
            r"\b(?:avatud|kinnitamata) (?:müügi)?tellimus\w*\b|"
            r"\b(?:quotation|quote|(?:müügi|hinna)?pakkumi\w*)\s+(?:(?:no\.?|nr\.?|number)\s*)?#?\s*\d+\b|"
            r"\b(make|create|enter|draft|prepare|add|koosta\w*|tee|sisesta\w*|lisa)\b[^?]*" + _QUOTE)
_ORDERS = r"\b(orders?|(?:müügi)?tellimus\w*)\b"
_GROUPS = ("none", "month", "salesperson", "customer")
_STATES = ("ordered", "accepted", "rejected", "closed", "undecided")
_REASONS = ("contact", "expires", "expired", "old")
_DEFAULT_DAYS = {"days": 7, "old": 30}
_DATE_FIELDS = {"date": "QTDate", "until": "ValidUntilDate", "contact_field": "MakeContactDate"}
_QUOTATION_LIMIT = 30_000


def without_order(text):
    return re.search(_NO_ORDER, text.casefold())


def decision(question, keywords=""):
    """Keep win rates and orders on the original quotation period."""
    if re.search(r"\b(?:salesperson|salesman|shipments?|returns?)\b", f"{question} {keywords}", re.I):
        return None
    for text in (question, keywords):
        text = (text or "").casefold()
        if re.search(_NOT_FOR, text) or re.search(_FOLLOW, text) or re.search(_NEGATED, text):
            return None
        if re.search(_RESULTS, re.sub(_NO_ORDER, "", text)):
            return None
        if not re.search(_QUOTE, text):
            if re.search(_ORDERS, text):
                return None
            continue
        found = [key for key, pattern in _DECISION.items() if re.search(pattern, text)]
        if found:
            return found[0] if len(found) == 1 else None


def _route(text):
    text = re.sub(r"\b(?:(?:can|could|may|might) (?:we |i )?(?:still )?|still )win\b", "", text)     # not decided yet
    quote = re.search(_QUOTE, text)
    if re.search(_RATE, text) or (quote and re.search(_RESULTS, text)):
        return RESULTS
    if quote and (re.search(_FOLLOW, text) or re.search(_NEGATED, text)):
        return FOLLOW


def matches(rid, question, keywords):
    question, keywords = (text.casefold() for text in (question or "", keywords or ""))
    if re.search(_NOT_FOR, question) or (re.search(_ORDERS, question) and not re.search(_QUOTE, question)):
        return False
    if route := _route(question):
        return rid == route
    if decision(question, keywords):
        return rid == RESULTS
    if re.search(_NOT_FOR, keywords):
        return False
    if re.search(_WON, question) and re.search(_QUOTE, keywords):
        return rid == RESULTS
    return rid == _route(keywords)


def _text(language, key, **values):
    return say(language, "cmp.quote." + key, **values)


def entry(make, rid):
    follow = rid == FOLLOW
    key = "follow" if follow else "results"
    fields = {"days": "integer", "old": "integer", "salesperson": "string", "customer": "string"} if follow else {
        "from": "date", "to": "date", "by": "string", "decision": "string"}
    spec = {name: dict(type=kind, label=" / ".join(_text(lang, "spec." + name) for lang in ("en", "et")))
            for name, kind in fields.items()}
    doc = make(rid, "modQT", *(_text(lang, name + "." + key) for name in ("title", "question")
                              for lang in ("en", "et")), _FOLLOW if follow else _RESULTS, spec)
    for language, field in (("en", "answers"), ("et", "answers_et")):
        doc[field].extend(_text(language, "examples." + key).split("\n"))
        if not follow:
            doc[field].extend(_text(language, "list_" + choice) for choice in _DECISION)
    if not follow:
        doc["run_hint"] = _text("en", "hint")
    return doc


def headings(rid, language, spec=None):
    if rid == FOLLOW:
        keys = ("quotation", "date", "customer", "salesperson", "until", "net", "currency", "reason")
    elif spec and spec.get("decision"):
        keys = ("quotation", "quotation_date", "decision_date", "customer_code", "customer", "salesperson",
                "order", "net", "currency")
    else:
        keys = ("group", "quotations", "ordered", "share", "accepted", "rejected", "closed", "undecided",
                "quoted_value", "ordered_value")
    return [_text(language, key) for key in keys]


def excel_spec(field, value, language):
    if field == "decision":
        value = _text(language, "marked" if value == "accepted" else "declined")
    return _text(language, "spec." + field), _text(language, value) if field == "by" else value


def _period(spec, day):
    end = spec.get("to", day.isoformat())
    return spec.get("from", f"{end[:4]}-01-01" if _valid(end) else ""), end


def _days(value):
    value = str(value)
    if not value.isascii() or not value.isdecimal():
        raise ValueError
    return int(value)


def check_spec(rid, spec, language, day):
    if rid == FOLLOW:
        for field in _DEFAULT_DAYS:
            try:
                _days(spec.get(field, _DEFAULT_DAYS[field]))
            except ValueError:
                raise reports.SpecError(_text(language, "bad_days", field=field)) from None
        for field in ("customer", "salesperson"):
            if field in spec and (not isinstance(spec[field], str) or not spec[field].strip()):
                raise reports.SpecError(_text(language, "bad_code", field=field))
    else:
        if "decision" in spec and (spec["decision"] not in ("accepted", "rejected") or spec.get("by", "none") != "none"):
            raise reports.SpecError(_text(language, "bad_decision"))
        if spec.get("by", "none") not in _GROUPS:
            raise reports.SpecError(_text(language, "bad_by"))
        start, end = _period(spec, day)
        if not (_valid(start) and _valid(end) and start <= end):
            raise reports.SpecError(_text(language, "bad_period"))


class _TooManyQuotations(Exception):
    pass


def _read_quotations(reader, sort, span, hr_gate, follow):
    from .comparisons import _listing

    decisions = sort in ("SerNr", "RejectDate")
    header = _DECISION_FIELDS.split() if decisions else (_HEADER + (" MakeContactDate" if follow else "")).split()
    fields = header if decisions else header + _LINES.split()
    if (reader.remaining() <= 0 or hr_gate(register=_REG) or records._read_refusal(_REG, sort, fields)
            or _listing(reader.session, _REG, fields)):
        return None
    def read(key, bounds, room, **filters):
        params = dict(sort=key, fields=",".join(fields), limit=records.READ_CAP, **filters)
        if bounds:
            params["range"] = bounds
        reply = reader.rest_get("/" + _REG, timeout=records.TIMEOUT, **params)
        page = records._read_on(reader, _REG, params, reply, key, bounds, records.READ_CAP - 1, None,
                                not decisions, set(header), max_records=room)
        rows = page["records"]
        if page["why"] in ("time", "timeout"):
            raise TimeoutError
        if len(rows) > room or page["why"] == "limit":
            raise _TooManyQuotations
        if not page["why"]:
            return rows
        if page["why"] != "key":
            raise OSError("Incomplete quotation read")
        if key == "Rejected":
            return read("SerNr", "", room, **{"filter.Rejected": 0})

        # A date can fill a whole page. Retain the completed dates and page that day by serial.
        stopped = page["stopped_at"]
        if key not in ("QTDate", "RejectDate") or not _valid(stopped):
            raise OSError("Incomplete quotation read")
        rows = rows[:page["kept"]]
        dense = read("SerNr", "", room - len(rows), **{"filter." + key: stopped})
        if any((group if decisions else group[0]).get(key) != stopped for group in dense):
            raise OSError("Incomplete quotation read")
        rows.extend(dense)
        end = bounds.split(":")[1]
        if stopped < end:
            following = date.fromisoformat(stopped) + timedelta(days=1)
            rows.extend(read(key, f"{following}:{end}", room - len(rows)))
        return rows

    try:
        rows = read(sort, span, _QUOTATION_LIMIT)
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError) as exc:
        if sort == "SerNr" and isinstance(getattr(exc, "reason", exc), TimeoutError):
            raise TimeoutError from exc
        return None
    if reader.remaining() > 0:
        return privacy.mask_private_keys(rows)[0]
    if sort == "SerNr":
        raise TimeoutError


def _set(value):
    return value not in (None, "", "0")


def _invoicing(lines):
    billed = []
    for line in lines:
        quantity, invoiced = (_value(line, key) for key in ("Quant", "Invd"))
        linked = _set(line.get("Invoiced"))
        if quantity or invoiced or linked:
            covered = (abs(invoiced) >= abs(quantity)) if quantity else bool(invoiced or linked)
            billed.append((bool(invoiced or linked), covered))
    return bool(billed) and all(covered for _, covered in billed), any(linked for linked, _ in billed)


def _state(head, rows):
    if _set(head.get("OrderNr")):
        return "ordered", False
    decision = head.get("Rejected", "0")
    if decision in ("1", "2"):
        return ("rejected" if decision == "1" else "accepted"), False
    if decision != "0":
        raise ValueError("Unrecognized quotation decision")
    if head.get("Closed") == "1":
        return "closed", False
    invoiced, any_invoice = _invoicing(rows)
    return ("accepted", False) if invoiced else ("undecided", any_invoice)


@dataclass(frozen=True)
class _Quotation:
    header: dict
    state: str
    partial: bool
    net: Decimal
    base: Decimal | None

    def in_base(self, currency):
        if self.base is not None:
            return self.base
        if not self.header.get("CurncyCode") or self.header["CurncyCode"] == currency:
            return self.net


def _quotations(rows, spec, follow):
    selected = []
    for lines in rows:
        head = lines[0]
        if follow:
            if "customer" in spec and head.get("CustCode") != spec["customer"].strip():
                continue
            if "salesperson" in spec and spec["salesperson"].strip() not in head.get("SalesMan", "").split(","):
                continue
        state, partial_invoice = _state(head, lines)
        if follow and state != "undecided":
            continue
        gross = _value(head, "Sum4")
        net = gross - _value(head, "Sum3")
        base = _value(head, "BaseSum4")
        if not (head.get("SerNr") and net.is_finite() and base.is_finite()):
            raise ValueError("Incomplete quotation")
        converted = (net * base / gross if gross else net) if base or not net else None
        selected.append(_Quotation(head, state, partial_invoice, net, converted))
    return selected


def _read_date(value, date_format):
    if not value:
        return None
    try:
        iso = dates.to_wire("Date", value, date_format, date_only=True)
    except ValueError:
        return None
    return date.fromisoformat(iso) if _valid(iso) else None


def _reason(contact, expiry, quoted, day, days, old):
    if contact is not None and contact <= day:
        return "contact"
    if expiry is not None:
        remaining = (expiry - day).days
        if remaining < 0:
            return "expired"
        if remaining <= days:
            return "expires"
    elif quoted is not None and (day - quoted).days > old:
        return "old"


def _follow_up(quotes, spec, day, text, amount, base, read_date):
    days, old = (_days(spec.get(key, default)) for key, default in _DEFAULT_DAYS.items())
    listed = defaultdict(list)
    currency = base or text("base_currency")
    salespeople, unreadable = Counter(), Counter()
    for quote in quotes:
        head = quote.header
        person = head.get("SalesMan", "")
        salespeople[person] += 1
        parsed = {key: read_date(head.get(field)) for key, field in _DATE_FIELDS.items()}
        unreadable.update(key for key, field in _DATE_FIELDS.items() if not parsed[key] and head.get(field))
        quoted, expiry, contact = parsed.values()
        if reason := _reason(contact, expiry, quoted, day, days, old):
            listed[reason].append((quote.in_base(base), (head["SerNr"], _show(quoted.isoformat()) if quoted else "",
                                               head.get("Addr0") or head.get("CustCode", ""),
                                               person or text("no_salesperson"), _show(expiry.isoformat()) if expiry else "",
                                               float(quote.net), head.get("CurncyCode") or currency,
                                               text(reason, days=old if reason == "old" else days))))
    table = [row for reason in _REASONS for _, row in sorted(
        listed[reason], key=lambda item: (item[0] is None, -(item[0] or 0), item[1][0]))]
    known = [value for q in quotes if (value := q.in_base(base)) is not None]
    if quotes and not known:
        notes = [text("open_count", n=len(quotes), listed=len(table))]
    else:
        notes = [text("open_summary", n=len(quotes), total=amount(money.total(known)), currency=currency, listed=len(table))]
    notes.extend(text("reason_count", reason=text(key, days=old if key == "old" else days), n=len(listed[key]))
                 for key in _REASONS if listed[key])
    if salespeople:
        people = salespeople.most_common(5)
        if "" in salespeople and all(person for person, _ in people):
            people[-1] = "", salespeople[""]
        detail = ", ".join(f"{person or text('no_salesperson')} ({n})" for person, n in people)
        notes.append(text("salespeople", detail=detail))
    if table and (n := sum(q.net <= 0 for q in quotes)):
        notes.append(text("zero_value", n=n))
    if n := sum(q.partial for q in quotes):
        notes.append(text("partial", n=n))
    notes.extend(text("bad_date", field=text(field), n=n) for field, n in unreadable.items())
    return table, notes


def _cents(values):
    return float(round(money.total(value for value in values if value is not None), 2))


def _share(count, total):
    return round(100 * count / total, 1) if total else 0.0


def _group_key(quote, by, text):
    if by == "month":
        return quote.header["QTDate"][:7]
    if by == "salesperson":
        return quote.header.get("SalesMan") or text("no_salesperson")
    if by == "customer":
        return quote.header.get("CustCode") or text("no_customer")
    return text("all")


def _results(quotes, spec, day, text, base, read_date, language):
    start, end = _period(spec, day)
    if not quotes:
        return [], [text("none_in_period", start=_show(start), end=_show(end))]
    by = spec.get("by", "none")
    grouped = defaultdict(list)
    for quote in quotes:
        grouped[_group_key(quote, by, text)].append(quote)
    table = []
    for key, group in sorted(grouped.items()):
        counts = Counter(q.state for q in group)
        if by == "customer" and (name := group[-1].header.get("Addr0")):
            key = f"{key} {name}"
        ordered = [q.in_base(base) for q in group if q.state == "ordered"]
        table.append((_show(key) if by == "month" else key, len(group), counts["ordered"],
                      _share(counts["ordered"], len(group)), *(counts[state] for state in _STATES[1:]),
                      _cents(q.in_base(base) for q in group), _cents(ordered)))
    counts = Counter(q.state for q in quotes)
    def share(count, total):
        return decimal_sign(language, f"{_share(count, total):.1f}")

    notes = [text("results_summary", n=len(quotes), ordered=counts["ordered"], share=share(counts["ordered"], len(quotes)),
                  start=_show(start), end=_show(end))]
    undecided = [q for q in quotes if q.state == "undecided"]
    expiries = [(q.header.get("ValidUntilDate"), read_date(q.header.get("ValidUntilDate"))) for q in undecided]
    notes.append(text("states", **{key: counts[key] for key in _STATES[1:]},
                      past=sum(expiry is not None and expiry < day for _, expiry in expiries)))
    notes.append(text("base", currency=base) if base else text("base_unknown"))
    if counts["rejected"] >= 10:
        won = counts["ordered"] + counts["accepted"]
        notes.append(text("win_rate", share=share(won, won + counts["rejected"])))
    else:
        notes.append(text("too_few_rejected"))
    if undecided and (day - date.fromisoformat(end)).days <= 30:
        notes.append(text("recent", n=len(undecided)))
    if n := sum(bool(raw) and expiry is None for raw, expiry in expiries):
        notes.append(text("bad_date", field=text("until"), n=n))
    if n := sum(q.partial for q in undecided):
        notes.append(text("partial", n=n))
    return table, notes


def _decisions(rows, choice, bounds, text, base, read_date, period_only, language):
    """Only an explicit decision dates an outcome. Orders can exist without one."""
    start, end = map(date.fromisoformat, bounds)
    wanted = "2" if choice == "accepted" else "1"
    table, undated, unmarked, invalid = [], [], [], []
    for row in rows:
        number = row.get("SerNr")
        mark = row.get("Rejected", "0")
        if not number or mark not in ("0", "1", "2"):
            raise ValueError("Incomplete quotation")
        day = read_date(row.get("RejectDate"))
        if period_only and (not day or not start <= day <= end):
            raise ValueError("Decision outside the requested period")
        order = row.get("OrderNr") if _set(row.get("OrderNr")) else ""
        if not period_only and order and (not day or mark != "2"):
            (unmarked if day else undated).append(f"{number} → {order}")
        if not day and mark in ("1", "2"):
            invalid.append(number)
        if mark != wanted or not day or not start <= day <= end:
            continue
        quoted = read_date(row.get("QTDate"))
        net = _value(row, "Sum4") - _value(row, "Sum3")
        if not net.is_finite():
            raise ValueError("Invalid quotation value")
        values = (number, _show(quoted.isoformat()) if quoted else "", _show(day.isoformat()),
                  row.get("CustCode", ""), row.get("Addr0", ""), row.get("SalesMan", ""), order,
                  float(net), row.get("CurncyCode") or base or text("base_currency"))
        table.append((-day.toordinal(), int(number), values))
    notes = []

    def examples(values):
        shown = values[:20]
        if len(values) > len(shown):
            shown.append(say(language, "cmp.way.more", n=len(values) - len(shown)))
        return ", ".join(shown)

    for key, pairs in (("undated_orders", undated), ("unmarked_orders", unmarked)):
        if pairs:
            notes.append(text(key, n=len(pairs), pairs=examples(pairs)))
    if invalid:
        notes.append(text("invalid_dates", n=len(invalid), numbers=examples(invalid)))
    return [values for _, _, values in sorted(table)], notes


def run(reader, rid, spec, language, hr_gate, day):
    if "decision" in spec:
        with time_limit(reader, 20):
            return _answer(reader, rid, spec, language, hr_gate, day)
    return _answer(reader, rid, spec, language, hr_gate, day)


def _answer(reader, rid, spec, language, hr_gate, day):
    text = partial(_text, language)
    follow = rid == FOLLOW
    title = text("title.follow" if follow else "title.results")
    bounds = _period(spec, day)
    warnings = reader.unread = []
    sort, span = ("Rejected", "0:0") if follow else ("QTDate", ":".join(bounds))
    choice = spec.get("decision")
    if choice:
        title = text("list_" + choice)
        sort, span = "SerNr", ""
    try:
        if choice:
            # Leave a quarter of the available time for the indexed decision read.
            try:
                with time_limit(reader, reader.remaining() * 0.75):
                    rows = _read_quotations(reader, sort, span, hr_gate, follow)
            except (_TooManyQuotations, TimeoutError):
                sort = "RejectDate"
                rows = _read_quotations(reader, sort, ":".join(bounds), hr_gate, False)
                warnings.append(text("period_only"))
        else:
            rows = _read_quotations(reader, sort, span, hr_gate, follow)
    except _TooManyQuotations:
        note = text("cap", register=_REG)
        if not follow:
            note += " " + text("narrow_results")
        warnings.append(note)
        return title, [], warnings
    if rows is None:
        warnings.append(text("unread", register=_REG))
        return title, [], warnings
    try:
        if sort == "QTDate":
            quoted_dates = (group[0].get("QTDate") for group in rows)
            if any(not _valid(quoted) or not bounds[0] <= quoted <= bounds[1] for quoted in quoted_dates):
                raise ValueError("Quotation outside the requested period")
        quotes = rows if choice else _quotations(rows, spec, follow)
    except (ValueError, ArithmeticError):
        warnings.append(text("unread", register=_REG))
        return title, [], warnings

    read_setting = partial(_read, reader, spec=spec, language=language, hr_gate=hr_gate)
    base = ""
    settings_notes = []
    if quotes:
        currency = read_setting("BaseCurBlock", "BaseCur1")
        if not currency:
            if follow and all(q.header.get("CurncyCode") for q in quotes):
                settings_notes.append(text("unread", register="BaseCurBlock"))
            else:
                warnings.append(text("unread", register="BaseCurBlock"))
        else:
            base = currency[0].get("BaseCur1", "")

    @cache
    def date_format():
        settings = read_setting("SysFormatBlock", "dateOrder dateSep")
        order = settings[0].get("dateOrder", "0") if settings else ""
        separator = settings[0].get("dateSep", "") if settings else ""
        if order in ("0", "1", "2") and len(separator) == 1:
            return {"order": int(order), "sep": separator}
        warnings.append(text("unread", register="SysFormatBlock"))
        return None

    read_date = partial(_read_date, date_format=date_format)
    if choice:
        try:
            table, notes = _decisions(rows, choice, bounds, text, base, read_date, sort == "RejectDate", language)
        except (ValueError, ArithmeticError):
            warnings.append(text("unread", register=_REG))
            return title, [], warnings
        return title, table, notes + warnings
    if follow:
        table, notes = _follow_up(quotes, spec, day, text, partial(amount_text, language), base, read_date)
        notes.extend(settings_notes)
    else:
        table, notes = _results(quotes, spec, day, text, base, read_date, language)
    if n := sum(q.in_base(base) is None for q in quotes):
        notes.append(text("missing_base", n=n))
    return title, table, notes + warnings
