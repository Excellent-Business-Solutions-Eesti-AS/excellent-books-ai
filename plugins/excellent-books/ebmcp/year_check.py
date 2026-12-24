"""Read the company's settings and documents at a fiscal year boundary."""
from datetime import date, timedelta

from . import dates, preview_texts, records, reports
from .comparison_texts import plural, say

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
        target = start if wanted or end == date.max or day - start <= end - day + _DAY else end + _DAY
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
        names = fields.split()
        if reader.remaining() > 0 and not (hr_gate(register=reg) or records._read_refusal(reg, names[0], names)
                                           or cmp._listing(reader.session, reg, names)):
            rows = cmp._read(reader, cmp.YEAR, reg, names, [], spec, language, period=period)
            if isinstance(rows, list):
                rows = [r for r in rows if r]  # An empty block has just its empty header.
                if _readable(reg, rows, names):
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
    count = sum(state in _TODO for state, _ in findings)
    unread = len(notes)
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
    order = {"check": 1, "info": 2, "ok": 3}
    rows = [row for state, row in sorted(findings, key=lambda item: order.get(item[0], 0))]
    answer = reports.postprocess(rows, select, where, sums, group_by, len(rows) if full_table else max_rows)
    if not full_table and "budget_note" in reports.fit_budget(answer):
        notes.append(answer.pop("budget_note"))
    answer.update(id=cmp.YEAR, spec=spec, title=text("title"), header=header, notes=notes, empty=not answer["row_count_total"])
    return reports.table_answer(answer, max_rows, full_table=full_table, language=language)
