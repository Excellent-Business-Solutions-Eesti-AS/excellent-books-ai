"""Simulation bookings still due, grouped by origin, simulation and date."""
import re
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal
from functools import partial

from . import money, records, reports
from .comparison_texts import amount_text, plural, say
from .ledger_check import _value
from .year_check import _active, _read, _show, _valid

_QUERY = (r"\b(accruals?|periodi[sz]ed|periodic entr|prepaid expense|simulations?|periodiseeri|"
          r"perioodilised kand|simulatsioon|tulevaste perioodide kul)|left to book.*spread")
_DUE = (r"not (yet )?(been )?(booked|turned|posted)|should have been (posted|booked)|unposted|unbooked|still need|left to book|due|forget|forgot|made up to|"
        r"kandmata|koostamata|tegemata|on tehtud|lõpuni kantud")
_STAGES = ("Year End Stage 1", "Year End Stage 2")
_ORIGINS = {"VIVc": "purchase", "IVVc": "sales", "": "draft"}


def matches(question, keywords):
    for text in (question, keywords):
        text = (text or "").casefold()
        if re.search(r"set up|how (do|to|can)|depreciation|budget|balance|recurring|kuidas|eelarve|kulum|amortisatsioon", text):
            return False
        if re.search(_QUERY, text) and re.search(_DUE, text):
            return True
    return False


def _text(language, key, **values):
    return say(language, "cmp.accrual." + key, **values)


def entry(make, rid):
    spec = {key: dict(type="date", label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et")))
            for key in ("date", "from")}
    return make(rid, "modNL", *(_text(lang, k) for k in ("title", "question") for lang in ("en", "et")),
                _QUERY, spec)


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def headings(language, spec):
    return [_text(language, k) for k in ("simulation", "origin", "due", "amount", "note")]


def check_spec(spec, language, today):
    if any(not _valid(d) for d in spec.values()) or spec.get("from", "") > min(
            today.isoformat(), spec.get("date", (today - timedelta(days=1)).isoformat())):
        raise reports.SpecError(_text(language, "bad"))


def _bookings(simulations, cutoff):
    bookings = defaultdict(lambda: [Decimal(0), Decimal(0)])
    for lines in simulations:
        for row in lines:
            if not any(k in row for k in ("AccNumber", "RowSimStat", "DebVal", "CredVal")):
                continue  # An empty simulation comes back as its header alone.
            day, number = row.get("TransDate"), row.get("SerNr")
            state = row.get("RowSimStat", "Default")
            if state == "Default":
                state = row.get("SimStat")
            if not number or not _valid(day) or state not in ("Active", "Invalid", "Transferred", *_STAGES):
                return
            if day > cutoff or state in ("Invalid", "Transferred"):
                continue
            reg = row.get("FileName", "")
            origin = reg if reg in _ORIGINS else ""
            invoice = row.get("TransNr", "") if origin else ""
            amounts = bookings[origin, number, day, state, invoice]
            amounts[0] += _value(row, "DebVal")
            amounts[1] += _value(row, "CredVal")
    return bookings


def _invoice(read, reg, number, text, warnings):
    rows = read(reg, "SerNr Invalid InvType", period=f"{number}:{number}") if number.isdecimal() else None
    if rows is None or any(r.get("SerNr") != number for r in rows):
        warnings.add(text("unread", name=text(_ORIGINS[reg])))
        return text("unchecked")
    elif not rows:
        return text("missing")
    elif rows[0].get("Invalid") == "1":
        return text("invalid")
    elif rows[0].get("InvType") == "3":
        return text("credit")
    return ""


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    read = partial(_read, reader, spec=spec, language=language, hr_gate=hr_gate, record_cap=records.READ_CAP)
    cutoff = spec.get("date", (today - timedelta(days=1)).isoformat())
    title = text("as_of", day=_show(cutoff))
    years = read("YearBlock", "StartDate EndDate")
    start = spec.get("from")
    warnings = reader.unread = set()
    if not start:
        current = _active(years or [], today.isoformat())
        prior = [r for r in years or [] if len(current) == 1 and r["EndDate"] < current[0]["StartDate"]]
        if not prior:
            warnings.add(text("years"))
            return title, [], [text("years")]
        start = max(prior, key=lambda r: r["EndDate"])["StartDate"]
    if years is None:
        warnings.add(text("years"))
    sims = read("SMVc", "TransDate SerNr SimStat FileName TransNr", period=f"{start}:{today}",
                lines="TransDate RowSimStat AccNumber DebVal CredVal")
    bookings = _bookings(sims, cutoff) if sims is not None else None
    if bookings is None:
        warnings.add(text("simulations"))
        return title, [], [text("unread", name=text("simulations"))]
    previous = (date.fromisoformat(start) - timedelta(days=1)).isoformat()
    # For the month close check also the rows: only they say if an old simulation is booked.
    older = (read("SMVc", "TransDate SerNr SimStat", period=f":{previous}", lines="TransDate RowSimStat AccNumber DebVal CredVal") if reader.brief
             else read("SMVc", "TransDate", period=f":{previous}"))
    if older is None:
        warnings.add(text("unread", name=text("older")))
    locks = read("DBLockBlock", "TRLock") if bookings else []
    if locks is None:
        warnings.add(text("unread", name=text("locks")))
    lock = max((r.get("TRLock", "") for r in locks or []), default="")
    groups = {reg: [] for reg in _ORIGINS}
    stages, checked = [], {}
    uneven = 0
    for (reg, number, day, state, invoice), (debit, credit) in bookings.items():
        labels = []
        if state in _STAGES:
            labels.append(text("stage", n=state[-1]))
        if debit != credit:
            labels.append(text("difference", amount=amount_text(language, abs(debit - credit))))
            uneven += 1
        if reg:
            if (reg, invoice) not in checked:
                checked[reg, invoice] = _invoice(read, reg, invoice, text, warnings)
            if note := checked[reg, invoice]:
                labels.append(note)
        if day <= lock:
            labels.append(text("locked"))
        if years and not _active(years, day):
            labels.append(text("outside"))
        origin = text(_ORIGINS[reg]) + " " + invoice if reg else ""
        group = stages if state in _STAGES else groups[reg]
        group.append((number, origin, day, debit, ". ".join(labels)))

    purchase, sales, drafts = groups.values()
    reader.start, reader.bookings = start, (purchase + sales, drafts, stages)       # for the month close check

    def total(rows):
        return amount_text(language, money.total(r[3] for r in rows))

    due = purchase + sales
    notes = [plural(language, "cmp.accrual.due_count", len(due), p=len(purchase), s=len(sales),
                    total=total(due), purchase=total(purchase), sales=total(sales), oldest=_show(min(r[2] for r in due)))
             if due else text("none")]
    if drafts:
        notes.append(plural(language, "cmp.accrual.drafts", len(drafts), total=total(drafts),
                            sims=len({r[0] for r in drafts}), oldest=_show(min(r[2] for r in drafts))))
    if uneven:
        notes.append(plural(language, "cmp.accrual.uneven", uneven))
    if stages:
        notes.append(plural(language, "cmp.accrual.stages", len(stages)))
    notes.append(text("range", day=_show(start)) + (" " + plural(language, "cmp.accrual.older_count", len(older))
                                                  if older is not None else ""))
    reader.unsure = notes[-1] if reader.brief and older and _bookings(older, cutoff) != {} else ""
    notes.extend(sorted(warnings))
    notes.append(text("menu"))
    table = [(n, source, _show(day), float(amount), note) for group in (*groups.values(), stages)
             for n, source, day, amount, note in sorted(group, key=lambda r: r[2])]
    return title, table, notes
