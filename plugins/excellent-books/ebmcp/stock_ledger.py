"""Why does the stock value not match the stock account?

Design: docs/superpowers/specs/2026-12-25-1.0.85-design.md, part A. The stock side is the item history, the ledger side is
the stock accounts. Every amount goes to one document or to the opening balance, so the causes add up to the difference.
"""
import re
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from functools import partial

from . import control, dates, erp, records, remote_catalog, reports
from .comparison_texts import amount_text, say
from .ledger_check import _ZERO, _cell, _printed, _value
from .year_check import _read, _show, _valid

_CENT, _ROUNDING = Decimal("0.01"), Decimal("0.05")
_NEAR = timedelta(days=31)      # an entry with another date than its document is looked for at most this far away
_QUIET = 5_000                  # documents and stock lines in one part: twelve times as many still fit in one read
_CARDS = 200                    # item cards to read
_RESERVE = 70 / 120             # of the time: a busy company gets the months that fit in the first 50 of 120 seconds
_FIELDS = ("date", "sStartDate")
# The number of the entry kind -> the document. The first is the usual one.
_KINDS = {"201": "IVVc", "205": "PUVc", "206": "SHVc", "209": "StockMovVc", "213": "SDVc", "219": "ProdVc", "220": "RetVc",
          "221": "WSVc", "228": "IVCashVc", "235": "INTransferVc", "237": "RetPUVc", "240": "StockMovVc",
          "245": "ProdOperationVc", "247": "SRVc"}
_CODES = {register: code for code, register in reversed(_KINDS.items())}
_SETTINGS = {"IVVc": "IV", "PUVc": "PU", "SHVc": "SH", "StockMovVc": "StockMov", "SDVc": "SD", "ProdVc": "Prod",
             "RetVc": "Ret", "RetPUVc": "RetPU", "SRVc": "SR"}
_ONE_ROW = ("opening", "on_invoice", "rounding")

_STOCK = r"(?=.*\b(stock|inventory|warehouses?|ladu|lao|laos|laoseis\w*|laoväärtus\w*|lao(konto|aruan)\w*|varude?|varusid)\b)"
_LEDGER = (r"(?=.*\b(ledger|accounts?|balance sheet|trial balance|accounting|bookkeeping|konto\w*|laokonto\w*|"
           r"pearaamat\w*|bilans\w*|finants\w*|raamatupidami\w*|saldoaruan\w*)\b)")
_DIFFERS = (r"(?=.*\b(match\w*|agree\w*|reconcil\w*|differ\w*|discrepanc\w*|equal\w*|compar\w*|against|versus|vs|tie|"
            r"klapi\w*|klappi\w*|ühti\w*|erine\w*|võrd\w*|vahe|lahkne\w*|kokku)\b)")
_ASKED = (rf"^{_STOCK}{_LEDGER}{_DIFFERS}|"
          r"\b(stock documents?|deliver(y|ies)|goods receipts?|write-offs?)\b.*\b(no|without( an?)?|missing( an?)?|not have an?|lack\w*)"
          r" (ledger |nominal ledger )?(transactions?|entry|entries)\b|"
          r"\b(laodokumen\w*|lähetus\w*|laosissetulek\w*)\b.*\b(puudu\w*|ilma|pole|ei ole)\b.*\b(finants)?kan(ne|net|de|nete|deid|ded)\b")
_OTHER = (r"\b(sales|purchase|customer|supplier|sub)[ -]?ledger|\b(receivables?|payables?|debtors|creditors|bank|orders?|"
          r"stock ?tak\w*|price lists?|vat)\b|reskontro|tellimus|\bpan[gk]|inventuur|hinnakir|käibemaks|"
          r"\b(how (do|to|can)|which account should|kuidas|kust)\b")


def matches(question, keywords):
    text, own = (part.casefold() for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return bool(re.search(_ASKED, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.value." + key, **values)


def entry(make, rid):
    spec = {key: dict(type="date", label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et"))) for key in _FIELDS}
    doc = make(rid, "modIN", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _ASKED, spec)
    doc["verified"]["spec"] = {}
    return doc


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def headings(language, spec):
    return [say(language, "cmp.goods." + k) for k in ("document", "number", "date")] + [
        _text(language, k) for k in ("text", "stock", "account", "difference", "cause", "do")]


def check_spec(spec, language, today):
    day = spec.get("date", today.isoformat())
    if (any(not isinstance(v, str) or not dates.is_iso_day(v) or not _valid(v) for v in spec.values())
            or not spec.get("sStartDate", day) <= day <= today.isoformat()):
        raise reports.SpecError(_text(language, "bad"))


def _makes_no_entry(settings, register, day):
    """The setting makes no entry for this kind of document on this day."""
    name = _SETTINGS.get(register)
    return bool(settings and name) and (settings.get(name + "GenTrans", "0") != "1" or day < settings.get(name + "StartDate", ""))


def compare(lines, entries, openings, accounts, start, day, *, manual=(), balances=None, settings=None, on_invoice=False,
            unread=""):
    """One finding for each document whose two sides differ. balances: what Books shows on each account. unread: nothing
    before this day could be read, so the other side of a document close to it can have an earlier date."""
    inside = lambda d: start <= d <= day
    zero = lambda: [_ZERO, _ZERO]                       # in the period, and in all that was read
    stock, ledger = defaultdict(zero), defaultdict(zero)
    days, posted, texts, items, opened, by_account = {}, {}, {}, defaultdict(dict), "", defaultdict(Decimal)
    for r in lines:
        if r.get("StockAffectf") != "1" or r.get("Invalid") == "1":
            continue
        # A movement through a third warehouse has two or more steps: StockMov1Vc, StockMov2Vc.
        number, when = r.get("TransNr", ""), r.get("TransDate", "")
        key = (re.sub(r"\d", "", r.get("FileName", "")), number) if number not in ("", "0", "-1") else ("", "")
        value = _value(r, "TotCostPrice") * (-1 if _value(r, "Qty") < 0 else 1)
        stock[key][1] += value
        if inside(when):
            stock[key][0] += value
            if key == ("", ""):
                opened = max(opened, when)
        days.setdefault(key, when)
        items[key][r.get("ArtCode", "")] = None
    for group in entries:
        kind, number, when = (group[0].get(k, "") for k in ("IntYc", "Number", "TransDate"))
        key = _KINDS.get(kind, kind), number
        posted[key], texts[key] = when, group[0].get("Comment", "")
        for r in group:
            if r.get("stp", "1") == "1" and r.get("ovst", "0") in ("", "0") and r.get("AccNumber") in accounts:
                value = _value(r, "DebVal") - _value(r, "CredVal")
                ledger[key][1] += value
                if inside(when):
                    ledger[key][0] += value
                    by_account[r["AccNumber"]] += value
    first_entry = min(posted.values(), default="")
    entered = sum(by_account.values(), _ZERO)
    # The totals are rounded once. What the rounding of each document leaves over is in the row "rounding".
    total = sum((v[0] for v in stock.values()), _ZERO).quantize(_CENT)
    cents = {key for sides in (stock, ledger) for key, v in sides.items() if v[0] != v[0].quantize(_CENT)} - {("", "")}
    for sums in (*stock.values(), *ledger.values()):
        sums[:] = [v.quantize(_CENT) for v in sums]
    for group in openings:
        for r in group:
            if r.get("AccNumber") in accounts and group[0].get("SimFlag") != "1" and inside(group[0].get("TransDate", "")):
                by_account[r["AccNumber"]] += _value(r, "DebVal") - _value(r, "CredVal")
    opening = sum(by_account.values(), _ZERO) - entered
    # The account can have a balance that no entry explains: the entries of closed years were deleted, the balance stayed.
    carried = sum((v - by_account[a] for a, v in (balances or {}).items()), _ZERO)
    account = (entered + opening + carried).quantize(_CENT)
    grouped = {cause: [_ZERO, _ZERO, 0] for cause in _ONE_ROW}
    grouped["opening"] = [stock[("", "")][0], (opening + carried).quantize(_CENT), 1]
    left = (total - sum((v[0] for v in stock.values()), _ZERO),
            account - grouped["opening"][1] - sum((v[0] for v in ledger.values()), _ZERO))
    grouped["rounding"] = [*left, 0]
    rounded = cents if any(left) else set()
    near = (date.fromisoformat(unread) + _NEAR).isoformat() if unread else ""
    findings, same = [], 0
    for key in (stock.keys() | ledger.keys()) - {("", "")}:
        (value, value_all), (amount, amount_all) = stock[key], ledger[key]
        if value == amount:
            same += bool(value)
            continue
        register, when = key[0], days.get(key) or posted.get(key, "")
        if key not in posted and carried and when < first_entry or key not in days and when <= opened:
            cause = "opening"       # the other side no longer has documents this old, only their total
        elif register in _CODES:
            if value_all == amount_all:
                cause = "date"
            elif on_invoice and (register == "SHVc" and not amount_all or register == "IVVc" and key not in days):
                cause = "on_invoice"
            elif key not in posted and _makes_no_entry(settings, register, when):
                cause = "setting"
            elif (key not in posted or key not in days) and when < near:
                cause = "unchecked"
            elif key not in posted:
                cause = "no_entry"
            elif key not in days:
                cause = "no_stock"
            elif not amount_all:
                cause = "other_account"
            else:
                cause = "rounding" if abs(value - amount) <= _ROUNDING else "amount"
        elif not register.isdigit():
            cause = "unknown"
        else:
            cause = "manual" if register in manual or int(register) < 200 else "other"
        if cause in grouped:
            grouped[cause] = [grouped[cause][0] + value, grouped[cause][1] + amount, grouped[cause][2] + 1]
            if cause == "rounding":
                rounded.add(key)
            continue
        findings.append(dict(cause=cause, register=register, number=key[1], date=when, stock=value, account=amount,
                             items=list(items[key]), text=texts[key] if cause == "manual" else ""))
    grouped["rounding"][2] = len(rounded)
    findings += [dict(cause=cause, register="", number="", date=opened if cause == "opening" else "", stock=value, account=amount,
                      items=[], text="", count=n) for cause, (value, amount, n) in grouped.items() if value != amount]
    off_sheet = sorted(a for a, v in by_account.items() if v and a not in balances) if balances else []
    return dict(stock=total, account=account, same=same, findings=findings, off_sheet=off_sheet)


def _balances(reader, accounts, day, years, hr_gate):
    return _sheet(reader, accounts, day, years, hr_gate) or None


def _sheet(reader, accounts, day, years, hr_gate):
    """{account: what the balance sheet shows}, or None. An account without a place on it is not there, whatever its balance is."""
    doc = remote_catalog.report("NL/balance-sheet")
    if not doc or hr_gate(doc=doc) or reports.gate(doc, reader.session) or reader.remaining() <= 0:
        return None
    start = next((y["StartDate"] for y in years or [] if y.get("StartDate", "~") <= day <= y.get("EndDate", "")), day[:4] + "-01-01")
    try:
        sheet = reports.run(doc, reader.session, dict(sStartDate=start, sEndDate=day, AccSpec=0), raw=True,
                            timeout=min(60, reader.remaining()))
        if "error" in sheet:
            return None
        rows = [list(r.values()) for r in sheet.get("records", [])]
        found = {str(r[0]).strip(): _cell(r[-1]) for r in rows if len(r) >= 4 and str(r[0]).strip() in accounts}
    except (erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError, InvalidOperation):
        return None
    return found


def _collect(read, first, day, keep):
    """Read both sides up to a month after the day, the newest part first. Returns the first day that both cover, or None,
    and the side that did not fit. A quiet part makes the next part longer: one month, a year, twelve years."""
    covered, last, months, fits = None, day + _NEAR, 1, True
    while last >= first:
        month = min(last, day).year * 12 + min(last, day).month - months
        begin, parts = max(first, date(max(month // 12, 1), month % 12 + 1, 1)), []
        for name in ("entries", "history"):
            parts.append(read(name, f"{begin.isoformat()}:{last.isoformat()}"))
            if parts[-1] is None:
                break
        if parts[-1] is None:
            if months == 1:
                return covered, name
            months, fits = 1, False         # too much for one read: go on by month
            continue
        keep(*parts)
        if fits and sum(map(len, parts)) <= _QUIET:
            months *= 12
        covered, last = begin, begin - timedelta(days=1)
    return covered, ""


def run(reader, spec, language, hr_gate, today):
    text, money = partial(_text, language), partial(amount_text, language)
    day, start, unread = spec.get("date", today.isoformat()), spec.get("sStartDate", ""), []
    reader.unread, reserve = unread, reader.remaining() * _RESERVE

    def named(name):
        return say(language, "cmp.confirm.check_" + name) if name in ("history", "items") else text("read_" + name)

    def read(name, register, fields, period=None, lines="", **options):
        rows = _read(reader, register, fields, {}, language, hr_gate, period, lines=lines, **options)
        if rows is None and name not in unread:
            unread.append(name)
        return rows

    def title():
        return text("title_period", start=_show(start), end=_show(day)) if start else text("title", day=_show(day))

    usage = (read("accounts", "AccBlock", "StockAcc ConsigStockAcc") or [{}])[0]
    accounts = {usage.get("StockAcc")}
    for name, register, field in (("warehouses", "LocationVc", "StockAcc"), ("groups", "ITVc", "InvAcc")):
        accounts.update(r.get(field) for r in read(name, register, "Code " + field) or [])
    accounts -= {None, ""}
    years = read("years", "YearBlock", "IntYc StartDate EndDate")
    # Without one of the three a stock account can be missing, and each document on it would get a false cause.
    if names := ", ".join(map(named, (n for n in unread if n != "years"))):
        return title(), [], [text("unreadable", names=names)]
    if not accounts:
        reader.cut = True
        return title(), [], [text("no_account")]
    costs = (read("costs", "CostAccBlock", "NoNLCostOnShip") or [{}])[0]
    settings = _read(reader, "TRGenBlock", " ".join(f"{s}GenTrans {s}StartDate" for s in _SETTINGS.values()), {}, language, hr_gate,
                     optional=True)
    sources = {"history": ("ItemHistVc", "TransDate FileName TransNr ArtCode Qty TotCostPrice StockAffectf Invalid ConsigStock", ""),
               "entries": ("TRVc", "TransDate IntYc Number Comment", "AccNumber DebVal CredVal stp ovst")}

    def side(name, span):
        if lines and reader.remaining() < reserve:
            return None
        register, fields, rows = sources[name]
        return _read(reader, register, fields, {}, language, hr_gate, span, lines=rows)

    last = date.fromisoformat(day)
    first = date.fromisoformat(start) - _NEAR if start else None
    if not start:
        for register in ("ItemHistVc", "TRVc"):
            oldest = _first_day(reader, register, hr_gate)
            if oldest is None:
                reader.cut = True
                name = "history" if register == "ItemHistVc" else "entries"
                return title(), [], [text("unreadable", names=named(name))]
            if oldest and (first is None or oldest < first):
                first = oldest
        first = min(first or last, last)
    lines, entries = [], []

    def keep(newer_entries, newer_lines):
        lines.extend(newer_lines)
        # A row on another account is not needed, only that the document has an entry.
        entries.extend([r for r in group if r.get("AccNumber") in wanted] or [{k: group[0].get(k, "") for k in ("IntYc", "Number", "TransDate")}]
                       for group in newer_entries if group)

    wanted = accounts | {usage.get("ConsigStockAcc")} - {None, ""}
    covered, failed = _collect(side, first, last, keep)
    if covered is None or covered.isoformat() > day:
        reader.cut = True
        return title(), [], [text("unreadable", names=named(failed)) + " " + text("shorter")]
    if any(r.get("ConsigStock") == "1" and r.get("StockAffectf") == "1" for r in lines):
        accounts = wanted
    cut = covered.isoformat() > (start or first.isoformat())
    if cut:         # only complete months: the older ones are not compared
        start = covered.isoformat()
    openings = read("openings", "FBVc", "TransDate SerNr SimFlag", lines="AccNumber DebVal CredVal", period=f"{start}:{day}") or []
    whole = not start
    balances = _balances(reader, accounts, day, years, hr_gate) if whole else None
    found = compare(lines, entries, openings, accounts, start, day, manual={y.get("IntYc") for y in years or []},
                    balances=balances, settings=(settings or [None])[0], on_invoice=costs.get("NoNLCostOnShip") == "1",
                    unread=covered.isoformat() if covered > first else "")

    # A company can have 275,000 item cards: only the cards of the items with the biggest value are read.
    items = _items(lines, day) if whole else {}
    biggest = sorted((c for c, (_, v) in items.items() if v), key=lambda c: -abs(items[c][1]))[:_CARDS]
    cards = read("items", "INVc", "Code Terminated", codes=set(biggest)) if biggest else []
    difference = found["stock"] - found["account"]
    codes = ", ".join(sorted(accounts))
    notes = [text("sum" if whole else "sum_period", day=_show(day), start=_show(start), stock=money(found["stock"]), codes=codes,
                  account=money(found["account"]), difference=money(difference))]
    if not whole:
        notes.append(text("cut" if cut else "before", day=_show(start)))
    reader.cut = cut or whole and balances is None
    if unread:
        notes.append(text("unread", names=", ".join(map(named, unread))))
    if whole and balances is None:
        notes.append(text("no_sheet"))
    if found["off_sheet"]:
        reader.unsure = text("off_sheet", codes=", ".join(found["off_sheet"]))
        notes.append(reader.unsure)

    groups = defaultdict(list)
    for f in found["findings"]:
        groups[f["cause"]].append(f)
    total = lambda rows: sum((f["stock"] - f["account"] for f in rows), _ZERO)
    order = sorted(groups, key=lambda c: (-abs(total(groups[c])), c))
    rows = []
    for cause in order:
        found_here = sorted(groups[cause], key=lambda f: (-abs(f["stock"] - f["account"]), f["date"], f["number"]))
        label, do = text("cause." + cause), text("do." + cause)
        if cause == "opening":
            notes.append(text("opening", stock=money(found_here[0]["stock"]), account=money(found_here[0]["account"]),
                              difference=money(total(found_here)), do=do))
        else:
            n = found_here[0].get("count") or len(found_here)
            kinds = Counter(f["register"] for f in found_here if f["register"])
            detail = ", ".join(f"{_kind(language, k)} {c}" for k, c in kinds.most_common()) or str(n)
            notes.append(text("group", cause=label, detail=detail, sum=money(total(found_here)), do=do))
        for f in found_here:
            document = _kind(language, f["register"]) if f["register"] else text("documents", n=f["count"]) if cause != "opening" else ""
            what = f["text"] or ", ".join(f["items"][:3]) + (" " + say(language, "cmp.goods.more", n=len(f["items"]) - 3) if len(f["items"]) > 3 else "")
            rows.append((document, f["number"], f["date"], what, _printed(f["stock"]), _printed(f["account"]),
                         _printed(f["stock"] - f["account"]), label, do))
    if not groups:
        notes.append(text("equal"))
    months = defaultdict(Decimal)
    for f in found["findings"]:
        if f["cause"] not in _ONE_ROW and f["date"] <= day:
            months[f["date"][:7]] += f["stock"] - f["account"]
    top = sorted(((m, v) for m, v in months.items() if v), key=lambda x: -abs(x[1]))[:3]
    if len(months) > 1 and top:
        notes.append(text("months", months=", ".join(f"{_show(m)} ({money(v)})" for m, v in top)))
    if found["same"]:
        notes.append(text("same", n=found["same"]))
    closed = {c.get("Code", "").upper() for c in cards or [] if c.get("Terminated") == "1"}
    if note := _stock_list(language, items, closed.intersection(biggest), len(biggest) == _CARDS):
        notes.append(note)
    return title(), rows, [*notes, text("rule")]


def _kind(language, register):
    if register in ("WSVc", "INTransferVc") or register.isdigit():
        code = _CODES.get(register, register)
        if code == "203":
            return say(language, "cmp.late.purchase_invoice")
        return _text(language, "journal") if int(code) < 200 else say(language, "cmp.late.other", code=code)
    return say(language, "cmp.goods." + register) if register in _CODES else _text(language, "stock_document")


def _first_day(reader, register, hr_gate):
    """The oldest date in the register, False when it is empty, None when it cannot be read."""
    if hr_gate(register=register) or records._read_refusal(register, "TransDate", ["TransDate"]):
        return None
    try:
        reply = reader.rest_get("/" + register, sort="TransDate", range="1980-01-01:", fields="TransDate", limit=1, timeout=records.TIMEOUT)
        rows = records.list_records(reply.body, register)
    except (erp.SignInAgain, erp.CompanyAccessError, erp.RestApiNotAllowed, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        return None
    if not rows:
        return False
    day = rows[0].get("TransDate", "")
    return date.fromisoformat(day) if _valid(day) else None


def _items(lines, day):
    """{item: [quantity, value]} on that day."""
    items = defaultdict(lambda: [_ZERO, _ZERO])
    for r in lines:
        if r.get("StockAffectf") == "1" and r.get("Invalid") != "1" and r.get("TransDate", "") <= day:
            total, sign = items[r.get("ArtCode", "").upper()], -1 if _value(r, "Qty") < 0 else 1
            total[0] += _value(r, "Qty")
            total[1] += _value(r, "TotCostPrice") * sign
    return items


def _stock_list(language, items, closed, part):
    """Books' own Stock List leaves closed items out and values an item below zero in its own way."""
    left_out = sum((items[code][1] for code in closed), _ZERO)
    parts = [_text(language, "list_closed", amount=amount_text(language, left_out))] if left_out else []
    if parts and part:
        parts.append(_text(language, "list_part", n=_CARDS))
    if below := sum(q < 0 for q, _ in items.values()):
        parts.append(_text(language, "list_below", n=below))
    return _text(language, "list", parts=" ".join(parts)) if parts else ""
