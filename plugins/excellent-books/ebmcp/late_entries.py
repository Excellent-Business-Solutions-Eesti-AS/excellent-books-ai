"""Transactions dated in a filed month, or the fiscal year's non-document entries."""
import re
from collections import Counter, defaultdict
from datetime import date, timedelta
from functools import partial

from . import money, records, reports
from .comparison_texts import amount_text, plural, say
from .ledger_check import _value
from .year_check import _read, _show, _valid

_MOST = 50_000       # transactions of one month: only their headers, two seconds for 5,000 on the biggest test database
_DOCUMENTS = {
    "201": ("sales_invoice", "IVVc"), "202": ("customer_receipt", "IPVc"),
    "203": ("purchase_invoice", "VIVc"), "204": ("supplier_payment", "OPVc"),
    "205": ("goods_receipt", "PUVc"), "206": ("delivery", "SHVc"),
    "207": ("expense_claim", "ExpVc"), "213": ("stock_write_off", "SDVc"),
    "220": ("customer_return", "RetVc"), "229": ("pos_balance", ""),
    "237": ("supplier_return", "RetPUVc"),
}
_KINDS = [kind for kind, _ in _DOCUMENTS.values()] + ["non_document"]
_QUERY = (r"\b(after|since)\b.*\b(filed|filing|vat return)|back[- ]?dated.*(month|period)|"
          r"\b(manual|by hand).*(journal|entries)|\b(journal|ledger) entr.*(by hand|not made from)|"
          r"pärast .*(käibedeklaratsioon|kmd)|tagantjärele.*(sisesta|kan[dn])|"
          r"käsitsi.*kan[dn]|kan[dn].*(käsitsi|ei ole .*dokumendist)")


def matches(question, keywords):
    for text in (question, keywords):
        text = (text or "").casefold()
        if re.search(r"who changed|kes muutis|how much vat|palju käibemaksu|vat report|lukus|settings", text):
            return False
        if re.search(_QUERY, text):
            return True
    return False


def _text(language, key, **values):
    return say(language, "cmp.late." + key, **values)


def entry(make, rid):
    spec = {key: dict(type="date" if key == "filed" else "string",
                      label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et")))
            for key in ("month", "filed", "kind", "year")}
    spec["kind"]["label"] += " · " + ", ".join(_KINDS + ["other_N"])
    return make(rid, "modNL", *(_text(lang, k) for k in ("title", "question") for lang in ("en", "et")),
                _QUERY, spec)


def excel_spec(field, value, language):
    return _text(language, "spec." + field), _kind(language, value) if field == "kind" else value


def _kind(language, kind):
    if kind.startswith("other_"):
        return _text(language, "other", code=kind[6:])
    return _text(language, kind)


def headings(language, spec):
    keys = "group kind count debit_total first last"
    if "year" in spec:
        keys = "number date entered text debit"
    elif "kind" in spec:
        keys = "group kind number date entered changed debit"
    return [_text(language, k) for k in keys.split()]


def _period(spec, today):
    first = today.replace(day=1)
    if today.day <= 20:
        first = (first - timedelta(days=1)).replace(day=1)
    month = spec.get("month", (first - timedelta(days=1)).isoformat()[:7])
    start = date.fromisoformat(month + "-01")
    following = (start + timedelta(days=31)).replace(day=1)
    return (start.isoformat(), (following - timedelta(days=1)).isoformat(),
            spec.get("filed", following.replace(day=20).isoformat()))


def check_spec(spec, language, today):
    if "year" in spec:
        if len(spec) != 1 or not re.fullmatch(r"[1-9][0-9]{3}", str(spec["year"])):
            raise reports.SpecError(_text(language, "bad_year"))
        return
    if "kind" in spec and spec["kind"] not in _KINDS and not re.fullmatch(r"other_[0-9]+", str(spec["kind"])):
        raise reports.SpecError(_text(language, "bad_kind", kinds=", ".join(_KINDS + ["other_N"])))
    try:
        if "month" in spec and not re.fullmatch(r"[0-9]{4}-[0-9]{2}", str(spec["month"])):
            raise ValueError
        _, end, filed = _period(spec, today)
    except (ValueError, OverflowError, TypeError):
        raise reports.SpecError(_text(language, "bad_month")) from None
    if not _valid(filed) or not end <= filed <= today.isoformat():
        raise reports.SpecError(_text(language, "bad_filed", end=_show(end)))


def _unconfirmed(read, start, end, language):
    text = partial(_text, language)
    counts, notes = {}, []
    for kind, reg in _DOCUMENTS.values():
        if not reg:
            continue
        dates = {"SHVc": "ShipDate", "IVVc": "TransDate InvDate"}.get(reg, "TransDate")
        fields, span, tick = f"OKFlag SerNr {dates}", "0:0", "OKFlag"
        if reg == "OPVc":
            fields, span, tick = "TransDate SerNr DoneFlag RejectedFlag Invalid", f"{start}:{end}", "DoneFlag"
        elif reg == "IPVc":
            fields += " RejectedFlag Invalid"
        docs = read(reg, fields, period=span)
        days = [day for d in docs or [] if all(d.get(k, "0") == "0" for k in (tick, "RejectedFlag", "Invalid"))
                if (day := d.get("TransDate") or d.get("InvDate") or d.get("ShipDate"))]  # no date: in no month
        if docs is None or not all(map(_valid, days)):
            notes.append(text("unread", name=text(kind)))
            continue
        counts[text(kind)] = sum(start <= day <= end for day in days)
    if any(counts.values()):
        detail = ", ".join(f"{k} ({v})" for k, v in counts.items() if v)
        notes.insert(0, plural(language, "cmp.late.open", sum(counts.values()), detail=detail))
    elif not notes:
        notes.append(text("none_open"))
    return notes


def _audit(rows, language):
    text = partial(_text, language)
    users = {r["Sign"] for r in rows if r.get("Sign")}
    unsigned = sum(not r.get("Sign") for r in rows)
    dates = Counter(r["TransDate"][:7] for r in rows)
    marked = sum(r.get("FileName") == "SMVc" and bool(r.get("TransNr")) for r in rows)
    total = money.total(_value(r, "DSum") for r in rows)
    people = plural(language, "cmp.late.users", len(users)) if users or not unsigned else ""
    if unsigned:
        people = " ".join(filter(None, (people, text("unsigned", n=unsigned))))
    notes = [plural(language, "cmp.late.entries", len(rows), total=amount_text(language, total), users=people)]
    if dates:
        notes.append(", ".join(f"{_show(m)} ({n})" for m, n in sorted(dates.items())))
    if marked:
        notes.append(plural(language, "cmp.late.marked", marked))
    notes.append(text("automatic"))
    return [(r["Number"], _show(r["TransDate"]), _show(r["RegDate"]), r.get("Comment", ""),
             float(_value(r, "DSum"))) for r in rows], notes


def _buckets(rows, filed, codes):
    groups = [defaultdict(list), defaultdict(list)]
    for row in rows:
        code = row["IntYc"]
        kind = "non_document" if code in codes else _DOCUMENTS.get(code, ("other_" + code,))[0]
        if row["RegDate"] > filed:
            groups[0][kind].append(row)
        elif row["LastChangeDate"] > filed:
            groups[1][kind].append(row)
    return groups


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    read = partial(_read, reader, spec=spec, language=language, hr_gate=hr_gate, record_cap=records.READ_CAP)
    years = read("YearBlock", "StartDate EndDate YearCode IntYc")
    title = text("title")
    codes = {y.get("IntYc", "") for y in years or []}
    audit = "year" in spec
    unread = text("transactions", most=f"{records.READ_CAP if audit else _MOST:,}".replace(",", "," if language == "en" else " "))
    if not codes or any(not c.isdecimal() or c in _DOCUMENTS for c in codes):
        reader.cut = True
        return title, [], [text("unread", name=text("years")), unread]
    if audit:
        year = str(spec["year"])
        selected = [y["IntYc"] for y in years if y.get("YearCode") == year]
        if len(selected) != 1:
            return title, [], [text("no_year", year=year)]
        code, title = selected[0], year + " · " + text("non_document")
        rows = read("TRVc", "IntYc Number TransDate RegDate Comment DSum Sign FileName TransNr",
                    period=f"{code}:{code}")
    else:
        start, end, filed = _period(spec, today)
        title = text("month", month=_show(start[:7]), day=_show(filed))
        rows = read("TRVc", "TransDate IntYc Number RegDate LastChangeDate DSum", period=f"{start}:{end}", record_cap=_MOST)
    if rows is None or any(not (r.get("Number") and r.get("IntYc", "").isdecimal() and _valid(r.get("RegDate"))
                                 and _valid(r.get("TransDate")) and (audit or _valid(r.get("LastChangeDate"))))
                           for r in rows):
        reader.cut = True
        return title, [], [unread]
    if audit:
        return title, *_audit(rows, language)

    late, changed = _buckets(rows, filed, codes)
    table, notes = [], []
    for group, items in (("after", late), ("later", changed)):
        totals = {k: money.total(_value(r, "DSum") for r in v) for k, v in items.items()}
        count = sum(map(len, items.values()))
        total = money.total(totals.values())
        if count:
            note = text(group + "_note", n=count, size=len(rows), day=_show(filed), total=amount_text(language, total))
            biggest = max(totals, key=totals.get)
            if group == "after" and totals[biggest] > total / 2:
                note += " " + text("most", kind=_kind(language, biggest), total=amount_text(language, totals[biggest]))
            notes.append(note)
        elif group == "after":
            notes.append(text("none", day=_show(filed), size=len(rows)))
        for kind, entries in sorted(items.items(), key=lambda pair: -totals[pair[0]]):
            label = (text(group), _kind(language, kind))
            if "kind" not in spec:
                days = [r["RegDate"] for r in entries]
                table.append((*label, len(entries), float(totals[kind]), _show(min(days)), _show(max(days))))
            elif spec["kind"] == kind:
                for r in sorted(entries, key=lambda x: x["RegDate"], reverse=True):
                    table.append((*label, r["Number"], _show(r["TransDate"]), _show(r["RegDate"]),
                                  _show(r["LastChangeDate"]), float(_value(r, "DSum"))))
    if "kind" in spec and not table:
        notes.insert(0, text("no_kind", kind=_kind(language, spec["kind"])))
    if not reader.brief:
        notes.extend(_unconfirmed(read, start, end, language))
    notes.extend([text("filing", day=_show(filed)), text("limits")])
    return title, table, notes
