"""Read the company's settings and documents at a fiscal year boundary."""
import re
from collections import defaultdict
from contextlib import contextmanager
from datetime import date, timedelta
from decimal import Decimal

from . import dates, money, preview_texts, records, register_fields, reports
from .comparison_texts import amount_text, plural, say
from .ledger_check import _value
from .preview_texts import message

_GUIDE = "https://www.excellent.ee/kasutajatugi/majandusaasta-lopetamise-toimingud-programmis/"
# CO is the commercial contract. ContractSerBlock belongs to payroll.
_SERIES = ("IV IVCash IP VI OP TR OR QT PO PU SH SD StockMov Ret RetPU StockTake Exp CO "
           "CLIn CLOut Prod SVO WO PR").split()
_DOCUMENTS = {
    "IV": "InvDate SerNr OKFlag", "VI": "TransDate SerNr OKFlag", "IP": "TransDate SerNr OKFlag",
    "OP": "TransDate SerNr DoneFlag", "TR": "TransDate Number", "PU": "TransDate SerNr OKFlag",
    "SH": "ShipDate SerNr OKFlag", "Exp": "TransDate SerNr OKFlag",
}
_DAY = timedelta(days=1)
_TODO = {"missing", "overlaps", "ends", "partly", "blocks"}
_NO_YEAR = ("absent", "current", "none_set")      # no fiscal year holds the date: Books confirms nothing in it


def headings(language):
    return [say(language, "cmp.year." + key) for key in ("what", "state", "detail", "action")]


def _valid(day):
    try:
        return isinstance(day, str) and dates.is_iso_day(day) and date.fromisoformat(day) > date.min
    except ValueError:
        return False


def check_spec(spec, language):
    if "date" in spec and not _valid(spec["date"]):
        raise reports.SpecError(say(language, "cmp.year.bad_date"))


def _readable(reg, rows, names):
    if reg == "YearBlock":
        return all(r.get("StartDate") and r.get("EndDate") and r["StartDate"] <= r["EndDate"]
                   and _valid(r["StartDate"]) and _valid(r["EndDate"]) for r in rows)
    if not reg.endswith("Block"):
        return True
    dates = [k for k in names if k.endswith(("Date", "Lock")) or k in ("ValidFrom", "ValidUntil")]
    dates = [k for k in dates if k != "DisallowFutureDate"]      # a tick
    return all(not r.get(k) or _valid(r[k]) for k in dates for r in rows)


def _show(day):
    return ".".join(reversed(day.split("-")))


def _next_year(day):
    return date(day.year + 1, day.month, min(day.day, 28))


def _boundary(rows, today, wanted):
    """The first day to check, the last day of the year before, that year's end, its name, and what is wrong."""
    years = sorted((date.fromisoformat(r["StartDate"]), date.fromisoformat(r["EndDate"]), r.get("YearCode", ""))
                   for r in rows)
    day = date.fromisoformat(wanted) if wanted else today
    current = [y for y in years if y[0] <= day <= y[1]]
    if current:
        start, end, _ = current[-1]
        # The last day of a year asks about the change after it.
        target = start if wanted and day != end or end == date.max or day - start <= end - day + _DAY else end + _DAY
    else:
        last = max((y[1] for y in years if y[1] < day), default=None)
        if not last:
            return None, None, None, "", "absent" if years else "none_set"
        target = last + _DAY
        if day >= _next_year(target):      # a later year was named: answer for that date, not for the next year
            return day, last, None, "", "absent"
    before = [y for y in years if y[0] < target]
    after = [y for y in years if y[0] >= target]
    if any(y[1] >= target for y in before) or sum(y[0] == target for y in after) > 1:
        return target, target - _DAY, None, "", "overlap"
    if after and (after[0][0] > target or before and before[-1][1] < target - _DAY):
        return target, target - _DAY, None, "", "gap"
    if not after:
        return target, target - _DAY, None, "", "current" if target <= today else "absent"
    start, end, code = after[0]
    return target, target - _DAY, end, f"{code} {_show(start.isoformat())} – {_show(end.isoformat())}".strip(), ""


def _active(rows, day, start="StartDate", end="EndDate"):
    return [r for r in rows if (r.get(start) or "") <= day <= (r.get(end) or "~")]


@contextmanager
def time_limit(reader, seconds):
    """A part that must not take all the time of the answer."""
    deadline = reader.deadline
    reader.deadline = min(deadline, records._now() + seconds)
    try:
        yield
    finally:
        reader.deadline = deadline


def _read(reader, reg, fields, spec, language, hr_gate=None, period=None, *, optional=False, existing=None,
          lines="", record_cap=None, filters=None, first=None, first_timeout=1, known_only=False, codes=None):
    from . import comparisons as cmp

    names = fields.split() + lines.split()
    if (reader.remaining() <= 0 or (hr_gate and hr_gate(register=reg))
            or records._read_refusal(reg, names[0], names)):
        return
    if optional:
        # A plan or refusal must never trigger field discovery or refresh the listing.
        declared = register_fields.declared(reader.session, reg, fetch=False)
        if declared and known_only:
            names = [n for n in names if n in register_fields.names(declared)]
            fields = " ".join(names)
            if not names:
                return
        if declared and records._not_declared(reg, declared, names):
            return
    elif cmp._listing(reader.session, reg, names):
        return
    if reg == "SHVc" and fields == "OKFlag":
        reply = reader.rest_get("/SHVc", sort="OKFlag", range="0:0", fields="OKFlag", limit=1001, timeout=1)
        rows = records.list_records(reply.body, reg)
        # Books omits a zero tick. Keep those empty records in the count.
        if reader.remaining() > 0 and all(r.get("OKFlag", "0") == "0" for r in rows):
            return rows
        return
    if first:       # one page is enough: the caller sees by the count that there is more
        reply = reader.rest_get("/" + reg, sort=names[0], range=period, fields=",".join(names), limit=first, timeout=first_timeout)
        if reader.remaining() <= 0:
            return
        if lines:
            if reply.body.count(b"</row>") > cmp.LINE_LIMIT:
                return
            return list(records.iter_record_lines(reply.body, reg, header_only=set(fields.split())))
        return records.list_records(reply.body, reg)
    if codes is not None:
        rows = cmp._cards(reader, reg, names, codes, language, filters=filters)
        return rows if isinstance(rows, list) else None
    rows = existing if existing is not None else cmp._read(
        reader, cmp.YEAR, reg, fields.split(), lines.split(), spec, language, period=period, record_cap=record_cap,
        filters=filters)
    if isinstance(rows, list):
        if reg.endswith("Block") or not record_cap:
            rows = [r for r in rows if r]  # An empty block has just its empty header.
        if record_cap:
            if len(rows) > record_cap:
                return
            amounts = {"DSum", "DebVal", "CredVal", "FrRate", "ToRate1", "ToRate2", "Rate1", "Rate2", "RVal"}
            values = (line for group in rows for line in group) if lines else rows
            try:
                for row in values:
                    if any(not _value(row, k).is_finite() for k in amounts.intersection(row)):
                        return
                    if reg == "ERVc" and not (row.get("CurncyCode") and _valid(row.get("Date"))):
                        return
            except ArithmeticError:
                return
        if _readable(reg, rows, names):
            return rows


def _optional(session, reg, fields, existing=None, **more):
    """One second for one line: a slow server loses the line, never the plan. At most three per plan, and up to five
    more for a goods receipt."""
    from . import comparisons as cmp

    reader = cmp._Reader(session, records._now(), seconds=1)
    token = records.desktop_read_remaining.set(reader.remaining)
    try:
        return _read(reader, reg, fields, {}, "en", optional=True, existing=existing, **more)
    except Exception:
        return None
    finally:
        records.desktop_read_remaining.reset(token)


def stock_settings(session):
    """The stock settings that a goods receipt preview needs, or None. One read, whatever this Books declares."""
    rows = _optional(session, "MainStockBlock", "BKSHUpdOnPU Chronology ChronologyPerItem NoSerOnPU dontAllowOverreceive",
                     known_only=True)
    return None if rows is None else (rows or [{}])[0]


_LOCKS = {"IVVc": "SLLock", "VIVc": "PLLock", "TRVc": "TRLock"}


def date_warnings(register, day, confirming, calendar, locks):
    """What the fiscal years and the lock dates say about a posting date. A read that failed says nothing."""
    warnings = []
    if calendar and not _active(calendar, day):
        first, last = min(r["StartDate"] for r in calendar), max(r["EndDate"] for r in calendar)
        key, args = "year_gap", {}
        if day < first:
            key, args = "year_before", dict(start=_show(first))
        elif day > last:
            key, args = "year_after", dict(end=_show(last))
        if not confirming and register != "TRVc":
            key += "_draft"
        warnings.append(message(key, day=_show(day), **args))
    for row in locks or []:
        if day <= row.get(_LOCKS[register], ""):
            warnings.append(message("date_locked", day=_show(row[_LOCKS[register]])))
    return warnings


def plan_warnings(session, register, day, confirming, *, receipt=None, years=None):
    """receipt: for a goods receipt, a function that gives its stock settings."""
    if not _valid(day) or not (receipt or register in ("IVVc", "VIVc", "TRVc", "ExpVc", "IPVc", "OPVc")):
        return []
    calendar = _optional(session, "YearBlock", "StartDate EndDate", years)
    locks = _optional(session, "DBLockBlock", _LOCKS[register]) if register in _LOCKS else []
    warnings = date_warnings(register, day, confirming, calendar, locks)
    if receipt:
        warnings += delivery_warnings(session, receipt())
    return warnings


def delivery_warnings(session, settings):
    if (settings or {}).get("BKSHUpdOnPU") != "1":
        return []
    count = len(_optional(session, "SHVc", "OKFlag") or [])
    if count == 1 or count > 1000:
        return [message("receipt_delivery" if count == 1 else "receipt_many")]
    return [message("receipt_deliveries", count=count)] if count else []


def refusal_fact(session, register, fields, fiscal):
    if fiscal:
        if years := _optional(session, "YearBlock", "StartDate EndDate"):
            return message("last_year", day=_show(max(r["EndDate"] for r in years)))
        return
    prefix = register.removesuffix("Vc")
    date_field = _DOCUMENTS.get(prefix, "TransDate").split()[0]
    day = fields.get("TransDate") or fields.get(date_field)
    if prefix in _SERIES and _valid(day):
        rows = _optional(session, prefix + "SerBlock", "TSerStart TSerEnd StartDate EndDate")
        if rows and not _active(rows, day):
            end = max(r.get("EndDate", "") for r in rows)
            ranges = [f"{r['TSerStart']}-{r['TSerEnd']}" for r in rows if r.get("EndDate") == end
                      and r.get("TSerStart", "").isdigit() and r.get("TSerEnd", "").isdigit()]
            if end and ranges:
                return message("series_end", prefix=prefix, day=_show(end), ranges=", ".join(ranges))


def rate_question(question, keywords):
    for text in (question, keywords):
        text = (text or "").casefold()
        if (re.search(r"31[./]12|31 december|year[- ]end|aastalõpu|aasta lõpu", text) and re.search(
                r"\bcan (?:i|we) (?:run|calculate|book)\b.*\brate differences?\b|"
                r"\bkas (?:ma |me )?(?:saan|saame|võin|võime)\b.*\bkursivahe", text)):
            return True             # the check says which rates are still missing
        if re.search(r"gain|loss|convert|market|difference|import|kursivahe|turukurss|teisenda|kasum|kahjum", text):
            return False
        if (re.search(r"31[./]12|31 december|year[- ]end|aastalõpu|aasta lõpu", text)
                and re.search(r"\brates?\b|valuutakurs|kurss", text)
                and re.search(r"entered|missing|available|sisesta|puudu|olemas", text)):
            return True
    return False


_OPEN = (("ARVc", "InvoiceNr ARCurncyCode RVal", "sales"),
         ("APVc", "VECode CurncyCode RVal", "purchases"),
         ("ARPayVc", "CUPNr CurncyCode RVal", "prepayments"),
         ("AccVc", "AccNumber Curncy", "accounts"))
_RATES = "Date CurncyCode FrRate ToRate1 ToRate2"
_FAQ = ("https://www.excellent.ee/kasutajatugi/kuidas-tehakse-vaelisvaluuta-uemberhindamisi-"
        "aasta-lopu-seisu-euroopa-panga-kursi-jaergi/")


def _rates(reader, spec, language, hr_gate, end, today, add, notes, text):
    def read(reg, fields, name, span=None):
        rows = _read(reader, reg, fields, spec, language, hr_gate, span, record_cap=records.READ_CAP)
        if rows is None:
            notes.append(text("rate_unread", name=text(name)))
        return rows

    items = defaultdict(list)
    for reg, fields, name in _OPEN:
        currency = fields.split()[1]
        amounts = defaultdict(list)
        for r in read(reg, fields, name) or []:
            if code := r.get(currency):
                amounts[code].append(_value(r, "RVal"))
        for code, values in amounts.items():
            detail = f"{text(name)} ({len(values)})"
            if name != "accounts":
                detail += " " + amount_text(language, money.total(values)) + " " + code
            items[code].append(detail)
    if not items:
        return
    base = read("BaseCurBlock", "BaseCur1 BaseCur2", "base")
    if not base or not (first := base[0].get("BaseCur1")):
        if base is not None:
            notes.append(text("rate_unread", name=text("base")))
        return
    second = base[0].get("BaseCur2")
    items.pop(first, None)
    items.pop(second, None)
    if not items:
        return
    day, show = end.isoformat(), _show(end.isoformat())
    action = text("rate_action")
    if second:
        pair = read("BaseERVc", "Date Rate1 Rate2", "base_rates", f"{day}:{day}")
        valid = pair and pair[0].get("Date") == day and all(_value(pair[0], k) > 0 for k in ("Rate1", "Rate2"))
        detail = f"{pair[0]['Rate1']} {first} = {pair[0]['Rate2']} {second}" if valid else text("base_rates")
        add(text("rate", day=show, code=f"{first}/{second}"), "rate_ok" if valid else "check",
            detail, text("base_action"))
    entered = []
    window = read("ERVc", _RATES, "rates", f"{end - 31 * _DAY}:{day}")
    for code, parts in sorted(items.items()):
        rates = [r for r in window or [] if r.get("CurncyCode") == code]
        if len(rates) < 2 and window is not None and re.fullmatch(r"[\w.-]+", code):
            older = read("ERVc", "CurncyCode Date FrRate ToRate1 ToRate2", "rates", f"{code}:{code}")
            rates = rates if older is None and rates else older
        state = "check"
        if rates is None or window is None:
            detail = text("rate_unread", name=text("rates"))
        elif not (past := sorted((r for r in rates if r["Date"] <= day and r.get("CurncyCode") == code),
                                 key=lambda r: r["Date"])):
            detail = text("no_rate")
        else:
            last = past[-1]
            age = (end - date.fromisoformat(last["Date"])).days
            pairs = [(_value(r, "FrRate"), _value(r, "ToRate1")) for r in past[-2:]]
            a, b = pairs[-1]
            detail = f"{a} {code} = {b} {first} ({_show(last['Date'])})"
            if age:
                detail += " " + plural(language, "cmp.year.age", age)
            if any(min(pair) <= 0 for pair in pairs):
                detail = text("rate_unread", name=text("rates"))
            elif second and _value(last, "ToRate2") <= 0:
                detail += " " + text("rate_unread", name=text("base_rates"))
            elif len(pairs) == 2 and abs(a * pairs[0][1] - b * pairs[0][0]) > Decimal(".08") * b * pairs[0][0]:
                detail += " " + text("jump")
            elif age > 7:
                detail += " " + text("old")
            else:
                state = "rate_ok" if not age else "missing" if today > end else "not_yet"
        entered.append(bool(rates) and any(r["Date"] == day and r.get("CurncyCode") == code for r in rates))
        add(text("rate", day=show, code=code), state, ". ".join([detail, *parts]), action)
    return entered


def run(reader, spec, language, hr_gate, select, where, sums, group_by, max_rows, full_table):
    from . import comparisons as cmp

    def text(key, **values):
        return say(language, "cmp.year." + key, **values)

    def label(prefix):
        reg = prefix + "Vc"
        name = preview_texts.record_type(reg, {}, language)
        return text(prefix) if name == reg else name

    header, findings, notes = headings(language), [], []

    def add(name, state, detail="", action=""):
        findings.append((state, dict(zip(header, (name, text(state), detail, action)))))

    def read(reg, fields, name, period=None):
        rows = _read(reader, reg, fields, spec, language, hr_gate, period)
        if rows is not None:
            return rows
        notes.append(text("unread", name=name, reg=reg))
        add(name, "check", notes[-1], text("manual"))

    fiscal, years = text("fiscal"), text("menu.years")
    calendar = read("YearBlock", "StartDate EndDate YearCode", fiscal)
    target, before, end, detail, problem = _boundary(calendar or [], cmp.date.today(), spec.get("date"))
    if problem and calendar is not None:
        action = "dates" if problem in ("gap", "overlap") else "add"
        wrong = text(problem, day=_show((target or cmp.date.today()).isoformat()))
        add(fiscal, "overlaps" if problem == "overlap" else "missing",
            f"{wrong} {text('confirm')}" if problem in _NO_YEAR else wrong, text(action, years=years))
    elif target:
        add(fiscal, "ok", detail)

    if target:
        day, old = target.isoformat(), before.isoformat()
        last = (end or _next_year(target) - _DAY).isoformat()
        before_series = len(findings)
        for prefix in _SERIES:
            name = text("menu.series") + " " + label(prefix)
            rows = read(prefix + "SerBlock", "TSerStart TSerEnd StartDate EndDate TSerCom", name)
            if not (prior := _active(rows or [], old)):
                continue
            count = len(_active(rows, day))
            if count >= len(prior):
                add(name, "ok")
                continue
            ended = [r for r in prior if r.get("EndDate") == old]
            ranges = ", ".join(f"{r.get('TSerStart', '')}-{r.get('TSerEnd', '')} {r.get('TSerCom', '')}".strip()
                               for r in ended)
            detail = text("until", day=_show(old), ranges=ranges)
            if count:
                detail = text("continue", new=count, old=len(prior), before=_show(old), day=_show(day)) + " " + detail
            add(name, "partly" if count else "ends", detail, text("extend_many" if len(prior) > 1 else "extend"))
        if len(findings) == before_series:
            add(text("series"), "ok", text("none"))

        vat = text("vat")
        codes = read("VATCodeBlock", "VATCode ValidFrom ValidUntil", vat)
        if codes is not None:
            active = _active(codes, old, "ValidFrom", "ValidUntil")
            continuing = {r.get("VATCode") for r in _active(codes, day, "ValidFrom", "ValidUntil")}
            ended = [r["VATCode"] for r in active if r.get("VATCode") and r["VATCode"] not in continuing]
            if ended:
                add(vat, "check", text("until", day=_show(old), ranges=", ".join(ended)), text("successor"))
            else:
                add(vat, "ok", plural(language, "cmp.year.valid", len(active)))

        lock, fields = text("menu.locking"), "TRLock OtherLock SLLock PLLock"
        locks = read("DBLockBlock", fields, lock)
        if locks is not None:
            latest = max((r.get(k, "") for r in locks for k in fields.split()), default="")
            if latest >= day:
                add(lock, "blocks", text("blocked", day=_show(latest)), text("forward"))
            else:
                add(lock, "ok", text("lock", day=_show(latest)) if latest else text("unlocked"))

        # In a year that has begun, documents are news only when the year is missing.
        for prefix, fields in _DOCUMENTS.items() if problem in _NO_YEAR or target > cmp.date.today() else ():
            name = label(prefix)
            if docs := read(prefix + "Vc", fields, name, f"{day}:{last}"):
                key, number, *flag = fields.split()
                confirmed = sum(r.get(flag[0]) == "1" for r in docs) if flag else len(docs)
                samples = ", ".join(f"{r.get(number, '')} ({_show(r.get(key, ''))})" for r in docs[:5])
                add(name, "info", text("documents", yes=confirmed, no=len(docs) - confirmed, samples=samples),
                    text("wait") if problem in _NO_YEAR else "")

    if calendar is None and reader.remaining() <= 0:
        return cmp._incomplete("YearBlock", 0, None, language, slow=True)
    rate_start = len(findings)
    if target and problem not in ("gap", "overlap") and any(y["EndDate"] == old for y in calendar):
        entered = _rates(reader, spec, language, hr_gate, before, cmp.date.today(), add, notes, text)
    rates = findings[rate_start:]
    count = sum(state in _TODO for state, _ in findings) + sum(state == "check" for state, _ in rates)
    unread = len(notes)
    reader.cut, reader.todo = bool(unread) or not target, count         # for the month close check
    reader.other_year = bool(target) and not problem and target.isoformat() != spec.get("date")       # the fiscal year does not start on the day asked
    if target and count:
        notes.insert(0, plural(language, "cmp.year.todo", count, day=_show(day)))
    elif target:
        notes.insert(0, text("partial" if unread else "ready", day=_show(day), number=unread))
    else:
        notes.insert(0, text("none_set" if problem == "none_set" else "unknown"))
    if problem in _NO_YEAR and calendar is not None or any(state in ("ends", "partly") for state, _ in findings):
        notes.append(text("steps", maintenance=text("menu.maintenance"), years=years))
        if problem in _NO_YEAR:
            notes.append(text("bank"))
    notes.append(text("scope", link=_GUIDE))
    if rates:
        notes.insert(1, text("rate_count", day=_show(old), n=sum(entered), total=len(entered)))
        notes.append(text("rate_note", link=_FAQ))
    order = {"check": 1, "info": 2, "ok": 3}
    rows = [row for state, row in sorted(findings[:rate_start], key=lambda item: order.get(item[0], 0)) + rates]
    answer = reports.postprocess(rows, select, where, sums, group_by, len(rows) if full_table else max_rows)
    if not full_table and "budget_note" in reports.fit_budget(answer):
        notes.append(answer.pop("budget_note"))
    answer.update(id=cmp.YEAR, spec=spec, title=text("title"), header=header, notes=notes, empty=not answer["row_count_total"])
    return reports.table_answer(answer, max_rows, full_table=full_table, language=language)
