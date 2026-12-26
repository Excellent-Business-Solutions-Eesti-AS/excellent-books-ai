"""Is the depreciation of a month booked, and do the fixed assets match the ledger?

Design: docs/superpowers/specs/2026-12-26-1.0.91-design.md, part C. Books keeps no mark on an asset that a month is depreciated:
it calculates again from the start date each time. So its Depreciations Report says what the month should be, and the entries on
the depreciation account say what is booked, whichever way it was booked. Nothing is calculated here a second time.
"""
import re
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal
from functools import partial

from . import accruals, control, erp, records, remote_catalog, reports, stock_ledger, vat_check
from .comparison_texts import amount_text, say
from .ledger_check import _ZERO, _printed, _value
from .year_check import _read, _show

ID = "MCP/fixed-assets-check"
_REPORT = "AT2/depreciations-report"
# Every choice is sent: Books' own default for a window goes out only where its fields are known.
_CHOICES = {"flags[1]": 0, "flags[3]": 0, "flags[4]": 0, "flags[5]": 1, "flags[6]": 0, "flags[7]": 0, "flags[9]": 0, "flags[12]": 0, "ArtMode": 0}
_CENT = Decimal("0.01")         # for each asset: Books rounds each asset, the entry can be rounded once
_DISPOSAL = "227"               # the entries of a sale or a write-off also move the depreciation account
_NAMES = 3
_CARD = ("InventoryNr Description PurchaseDate PurchVal Quantity InitDeprVal1 StartingDate1 Model1 AT2Class AT2Code Activef")
_CLASS = "Code Comment Asset1Acc Depr1Acc Cost1Acc"

_ASSETS = r"\b(fixed|tangible|capital|non-?current) assets?\b|\basset (register|cards?|values?)\b|\bpõhivar(a|ad|ade|asid|u|al|adel)\b|\bpõhivahendi\w*"
_DEPRECIATION = r"\b(un)?depreciat\w+|\bamorti[sz]\w+|\bkulumi?(kanne|kannet|kanded|kandeid|t|d)?\b"
_BOOKED = (r"\b(un)?(booked|posted|entered|recorded)\b|\bpost\b|\bamortisatsioonikan\w+|\b(missing|forg[eo]t\w*|without|no|not|done|made|created|run|complete|up to date|check\w*)\b|"
           r"\b(pearaamatus|raamatupidamises|kantud|kandmata|kanne|kanded|kandeid|tehtud|tegemata|puudu\w*|arvestatud|arvestamata|koostatud|koostamata|unus\w*|ilma|pole|korras|kontroll\w*)\b")
_MATCH = (r"\b(match\w*|agree\w*|reconcil\w*|tally|tallies|differ\w*|equal\w*|same|correct|right|check\w*|against|"
          r"klapi\w*|klapp\w*|ühti\w*|erine\w*|vahe|võrdu\w*|võrdle\w*|sama|korras|õige\w*|kontroll\w*)\b")
_LEDGER = (r"\b((general |nominal )?ledger|accounts?|balance sheet|bookkeeping|accounting|"
           r"pearaamat\w*|finants\w*|konto\w*|bilansi\w*|raamatupidami\w*)\b")
_ASKED = (rf"^(?=.*({_DEPRECIATION}))(?=.*({_BOOKED}))|^(?=.*({_ASSETS}))(?=.*({_MATCH}))(?=.*({_LEDGER}))|"
          r"\b(fixed )?assets? check\b|\bpõhivara(de)? kontroll\b|\bcheck (of |the |our |my )*fixed assets\b|\bkontrolli (meie )?põhivara(sid)?\b")
_OTHER = (r"^(please |palun )?(run|open|show|print|give|make|näita|ava|prindi|tee|koosta)\b(?!.*\b(booked|posted|whether|if|kas)\b).*\b(report|aruan\w+)\b|\b(how (do|to|can|does|did|much|many)|where|set ?up|settings?|plan|planned|forecast|budget|next year|tax|stock|inventory|warehouse|goods|items?|"
          r"invoices?|orders?|rent\w*|insur\w*|sell\w*|sold|dispos\w*|write[- ]?offs?|accruals?|prepaid|profit|costs? (by|per)|vat|"
          r"kuidas|kus|kui palju|kui suur|seadista\w*|seadistus\w*|plaan\w*|eelarve\w*|prognoos\w*|järgmise aasta|maksu\w*|lao\w*|ladu\w*|kau(p|ba|bad)|artikl\w*|"
          r"arve|arved|arvel\w*|tellimus\w*|rend\w*|kindlustus\w*|müü\w*|mahakand\w*|periodiseeri\w*|käibemaks\w*)\b")


def matches(question, keywords):
    text, own = (part.casefold() for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return bool(re.search(_ASKED, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.asset." + key, **values)


def entry(make, rid):
    spec = {"month": dict(type="string", label=" / ".join(say(lang, "cmp.vat.spec.month") for lang in ("en", "et")))}
    doc = make(rid, "modAT2", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _ASKED, spec)
    for language, field in (("en", "answers"), ("et", "answers_et")):
        doc[field].extend(_text(language, "examples").split("\n"))
    doc["verified"]["spec"] = {}
    return doc


excel_spec, check_spec = vat_check.excel_spec, vat_check.check_spec


def headings(language, spec):
    return [_text(language, k) for k in ("what", "code", "asset_name", "account", "by_assets", "in_ledger")] + [say(language, "cmp.value.difference"), say(language, "cmp.value.do")]


def _figures(cells):
    """(value, end, depreciation of the period) of one report row, or None. Books prints three layouts, by country. The end value
    must follow from the other columns, so a layout that is not one of them is not used."""
    n = [Decimal(str(c)) for c in cells[2:] if isinstance(c, (int, float))]
    if len(n) == 5:             # Estonia
        value, before, change, depreciation, end = n
        bought = gone = _ZERO
    elif len(n) == 6:           # the others: with the depreciation before the period
        value, before, _, change, depreciation, end = n
        bought = gone = _ZERO
    elif len(n) == 7:           # Latvia and Lithuania: with what was bought and written off in the period
        value, before, change, bought, depreciation, gone, end = n
        before = before or bought       # Books leaves it empty for an asset bought in the period
    else:
        return None
    return (value + bought + change, end, depreciation) if abs(before + change - depreciation - end) <= _CENT and not gone else None


def _report(reader, start, end, way, hr_gate, left_out):
    """{asset: figures}, or None. left_out: assets whose row does not add up are not used."""
    doc = remote_catalog.report(_REPORT)
    if not doc or hr_gate(doc=doc) or reports.gate(doc, reader.session) or reader.remaining() <= 0:
        return None
    try:
        got = reports.run(doc, reader.session, {**_CHOICES, "sStartDate": start, "sEndDate": end, "Comparison": way}, raw=True,
                          timeout=min(60, reader.remaining()))
    except (erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        return None
    if "error" in got:
        return None
    rows = [list(r.values()) for r in got.get("records", [])]
    found = {str(r[0]).strip(): _figures(r) for r in rows if str(r[0]).strip()}
    return None if any(f is None and asset not in left_out for asset, f in found.items()) else {a: f for a, f in found.items() if f}


class _Asset:
    def __init__(self, card, classes, categories, last):
        self.code, self.name, self.active = card["InventoryNr"], card.get("Description", ""), card.get("Activef", "0") == "0"
        self.model, self.start = card.get("Model1", ""), card.get("StartingDate1", "")
        self.cls = card.get("AT2Class") or categories.get(card.get("AT2Code"), "")
        self.accounts = classes.get(self.cls, {})
        self.quantity = _value(card, "Quantity") or 1
        self.bought = _value(card, "PurchVal") * self.quantity
        self.here = card.get("PurchaseDate", "") <= last
        # Not depreciated yet: the value is the one of the card. The report has it from the start date on.
        self.waits = not self.start or self.start > last
        opening = min(_value(card, "InitDeprVal1") * self.quantity, self.bought)
        self.figures = (self.bought, self.bought - opening, _ZERO) if self.waits else None

    value = property(lambda self: self.figures[0])
    used = property(lambda self: self.figures[0] - self.figures[1])
    month = property(lambda self: self.figures[2])


def _named(language, assets):
    codes = [a.code for a in assets]
    return ", ".join(codes[:_NAMES]) + (" " + say(language, "cmp.goods.more", n=len(codes) - _NAMES) if len(codes) > _NAMES else "")


def run(reader, spec, language, hr_gate, today):
    text, money = partial(_text, language), partial(amount_text, language)
    first, last = (d.isoformat() for d in vat_check._month(spec, today))
    title, unread = f"{text('name')}: {_show(last[:7])}", []
    reader.unread = unread

    def read(name, register, fields, period=None, lines=""):
        rows = _read(reader, register, fields, {}, language, hr_gate, period, lines=lines)
        if rows is None:
            unread.append(text("read_" + name))
        return rows

    cards = read("assets", "AT2UnitVc", _CARD)
    if cards == []:
        reader.no_assets = True
        return title, [], [text("none")]
    setting, categories, models = read("classes", "AC2Block", _CLASS), read("categories", "AT2Vc", "Code AT2Class"), read(
        "models", "DprModVc", "Code DeprMethod DeprPerc LifecycleYears", lines="YearPerc YearCoef")
    disposals, revaluations = read("disposals", "AT2WrofVc", "SerNr TransDate OKFlag Invalid", lines="InventoryNr Qty"), read(
        "revaluations", "AT2DprVc", "SerNr InventoryNr")
    # Without one of these an asset would get a false reason or a false account.
    if unread:
        return title, [], [text("unreadable", names=", ".join(unread))]
    classes, models = {r["Code"]: r for r in setting if r.get("Code")}, {g[0].get("Code"): g for g in models if g}
    assets = [_Asset(c, classes, {r.get("Code"): r.get("AT2Class", "") for r in categories}, last) for c in cards if c.get("InventoryNr")]
    gone, sold = defaultdict(Decimal), set()
    for r_day, r in ((g[0]["TransDate"], row) for g in disposals if g and g[0].get("OKFlag") == "1" and g[0].get("Invalid", "0") == "0" and "" < g[0].get("TransDate", "") <= last
              for row in g if row.get("InventoryNr")):
        gone[r["InventoryNr"]] += _value(r, "Qty") or 1
        if r_day >= first:
            sold.add(r["InventoryNr"])
    sold = {a.accounts.get("Depr1Acc") for a in assets if a.code in sold}         # an entry of the month can have an asset that is gone
    assets = [a for a in assets if a.here and gone.get(a.code, 0) < a.quantity]
    partly = {a.code for a in assets if a.code in gone}

    figures = partial(_report, reader, end=last, hr_gate=hr_gate, left_out=set(gone))
    month = figures(first, way=0)
    if month is None:
        unread.append(say(language, "cmp.asset.read_report"))
        return title, [], [text("unreadable", names=", ".join(unread))]
    entries = read("entries", "TRVc", "TransDate Number IntYc", f"{first}:{last}", vat_check._LEDGER_LINES)
    simulations = read("simulations", "SMVc", "TransDate SerNr SimStat FileName TransNr", f"{first}:{last}",
                       "TransDate RowSimStat AccNumber DebVal CredVal")
    years, chart = read("years", "YearBlock", "StartDate EndDate"), read("accounts", "AccVc", "AccNumber Comment")
    chart = {r.get("AccNumber") for r in chart} if chart is not None else None

    booked = defaultdict(Decimal)

    def count(found, sign=1):
        for r in (row for g in found or [] if g and g[0].get("IntYc") != _DISPOSAL for row in g):
            if r.get("stp", "1") == "1" and r.get("ovst", "0") in ("", "0"):
                booked[r.get("AccNumber")] += sign * (_value(r, "CredVal") - _value(r, "DebVal"))
    count(entries)

    def use(found):
        """The figures of a report run on the assets."""
        for a in assets:
            if not a.waits:
                a.figures = found.get(a.code)

    def on(field):
        """{account: its assets}. An account whose assets are all gone can still have a balance."""
        groups = {c[field]: [] for c in classes.values() if c.get(field)}
        for a in assets:
            if a.accounts.get(field):
                groups[a.accounts[field]].append(a)
        return groups

    def due(account, group):
        """(what Books calculates for the month, it is booked). An inactive asset is depreciated or not: a tick when the entry is made."""
        known = [a for a in group if a.figures]
        sums = [(sum((a.month for a in g), _ZERO), sum(a.month != 0 for a in g)) for g in ([a for a in known if a.active], known)]
        fits = [v for v, n in sums if abs(v - booked[account]) <= _CENT * n and (booked[account] or not v)]
        return (fits or [sums[0][0]])[0], bool(fits)

    use(month)
    by_account = on("Depr1Acc")
    other_way = lambda: any(booked[acc] and not due(acc, group)[1] for acc, group in by_account.items())
    how = ""
    if other_way():             # booked, but another sum: by days, as the model says, or a quarter or a year at once
        year = next((y["StartDate"] for y in years or [] if y["StartDate"] <= first <= y["EndDate"]), "")
        back = (int(first[5:7]) - int(year[5:7] or 1)) % 3          # months since the quarter of the fiscal year began
        quarter = (date.fromisoformat(first) - timedelta(days=28 * back)).replace(day=1).isoformat()
        for name, start, way in (("model", first, 2), ("days", first, 1), ("quarter", quarter, 0), ("year", year, 0)):
            if start and (start != first or way) and (found := figures(start, way=way)) is not None:
                # A quarter or a year at once: what was booked earlier in it counts too, or a month booked twice looks like two months.
                earlier = _read(reader, "TRVc", "TransDate Number IntYc", {}, language, hr_gate, f"{start}:{date.fromisoformat(first) - timedelta(days=1)}",
                                lines=vat_check._LEDGER_LINES) if start < first else []
                use(found)
                count(earlier)
                if not other_way():
                    how = name
                    if earlier is None:
                        unread.append(text("read_entries"))
                    break
                count(earlier, -1)
        else:
            use(month)

    rows, fine, left_out = [], [], defaultdict(list)
    who = lambda field, acc: (", ".join(c for c in classes if classes[c].get(field) == acc),
                              ", ".join(r.get("Comment") or c for c, r in classes.items() if r.get(field) == acc))
    lacks = lambda acc: not acc or chart is not None and acc not in chart

    def row(what, code, name, account="", asset_side=None, ledger=None, do="", ok=False):
        numbers = [_printed(v) if v is not None else "" for v in (asset_side, ledger, None if None in (asset_side, ledger) else asset_side - ledger)]
        (fine if ok else rows).append((text("row." + what), code, name, account, *numbers, do))

    # 1. The depreciation of the month against the entries.
    unbooked, calculated, total, held = {}, _ZERO, _ZERO, False
    for acc, group in sorted(by_account.items()):
        amount, done = due(acc, group)
        without = [a for a in group if a.figures and a.month and lacks(a.accounts.get("Cost1Acc"))]
        if entries is None:
            continue
        calculated, total = calculated + amount, total + booked[acc]
        if lacks(acc) or without:       # the class has a row of its own
            unbooked[acc] = amount - booked[acc]
            continue
        waiting = accruals._bookings([[r for r in g if r.get("AccNumber") == acc] for g in simulations or []], last)
        if waiting is None:
            unread.append(text("read_simulations"))
        waits = ", ".join(sorted({f"{number} ({_show(day)}, {money(credit - debit)})" for (_, number, day, *_), (debit, credit) in (waiting or {}).items()}))
        if (done or booked[acc]) and any(not a.figures for a in group):       # an asset of the account is missing from the report
            left_out["unknown"].append(acc)
            continue
        if done:
            if amount or booked[acc]:
                row("booked", *who("Depr1Acc", acc), acc, amount, booked[acc], text("do.same"), ok=True)
            if waits:
                row("double", *who("Depr1Acc", acc), acc, do=text("do.double", numbers=waits))
            continue
        if booked[acc] > amount and acc in sold:
            left_out["sold"].append(acc)
            continue
        unbooked[acc] = amount - booked[acc]
        due_now = [a for a in group if a.active and a.figures and a.month]
        held |= bool(waits)
        do = text("do.waits", numbers=waits) if waits else text("do.not_booked", maintenance=text("maintenance"), assets=_named(language, due_now)) if (
            not booked[acc]) else text("do.less" if amount > booked[acc] else "do.more")
        row("not_booked" if not booked[acc] else "amount", *who("Depr1Acc", acc), acc, amount, booked[acc], do)

    if entries is not None and (nowhere := sum((a.month for a in assets if a.active and a.figures and not a.accounts.get("Depr1Acc")), _ZERO)):
        calculated, unbooked[""] = calculated + nowhere, nowhere

    # 2. What Books cannot book: the class has no account, or it is not in the chart of accounts.
    for code in sorted({a.cls for a in assets if a.cls}):
        group = [a for a in assets if a.cls == code]
        amount = sum((a.month for a in group if a.active and a.figures), _ZERO)
        wanted = {field: group[0].accounts.get(field, "") for field in (("Depr1Acc", "Cost1Acc") if amount else ())}
        if any(a.figures and a.value for a in group):
            wanted["Asset1Acc"] = group[0].accounts.get("Asset1Acc", "")
        empty, unknown = [text("field." + f) for f, acc in wanted.items() if not acc], sorted({acc for acc in wanted.values() if acc and lacks(acc)})
        if empty or unknown:
            row("no_account", code, classes.get(code, {}).get("Comment", ""), "", amount or None, None, " ".join(
                [*([text("do.empty", fields=", ".join(empty), setting=text("setting"))] if empty else []),
                 *([text("do.unknown", codes=", ".join(unknown))] if unknown else [])]))

    # 3. Asset cards that Books cannot depreciate.
    revalued = {r.get("InventoryNr") for r in revaluations}
    for a in sorted(assets, key=lambda a: a.code):
        model = models.get(a.model)
        if not a.active or model and model[0].get("DeprMethod", "0") == "0":
            continue
        missing = [text("card." + key) for key, bad in (
            ("value", not a.bought and a.code not in revalued), ("class", not a.cls), ("model", not model), ("start", not a.start),
            ("percent", model and a.figures and not a.month and not any(_value(r, k) for r in model for k in ("DeprPerc", "LifecycleYears", "YearPerc", "YearCoef"))))
            if bad]
        if missing:
            row("card", a.code, a.name, do=text("do.card", fields=", ".join(missing)))

    # 4. The value and the depreciation so far against the balance sheet.
    sides = {"value": on("Asset1Acc"), "used": by_account}
    both = sides["value"].keys() & sides["used"].keys()
    wanted = {acc for groups in sides.values() for acc in groups if not lacks(acc)} - both
    sheet = stock_ledger._sheet(reader, wanted, last, years, hr_gate) if wanted else {}
    for side, groups in sides.items():
        for acc, group in sorted(groups.items()) if sheet is not None else ():
            if lacks(acc):
                continue
            reason = ("both" if acc in both else "revalued" if any(a.code in revalued for a in group) else "partly" if any(a.code in partly for a in group)
                      else "unknown" if any(not a.figures for a in group)
                      else "inactive" if side == "used" and unbooked.get(acc) and any(a.month and not a.active for a in group) else "")
            if reason:
                left_out[reason].append(acc)
                continue
            named = who("Asset1Acc" if side == "value" else "Depr1Acc", acc)
            amount, ledger = sum((getattr(a, side) for a in group), _ZERO), sheet.get(acc)
            if side == "used" and ledger is not None:
                ledger = abs(ledger)        # Books shows it with a minus among the assets and without one among the liabilities
            if ledger is None:
                if amount:
                    row(side, *named, acc, amount, None, text("do.not_shown", account=acc))
                continue
            difference, room = amount - ledger, _CENT * len(group)
            explained = side == "used" and unbooked.get(acc) and abs(difference - unbooked[acc]) <= room
            same = abs(difference) <= room
            if not (amount or ledger):
                continue
            row(side, *named, acc, amount, ledger, text("do.same") if same else text("do.explained" if explained else "do." + side), ok=same or explained)

    reader.open_rows, reader.unbooked = len(rows), sum(unbooked.values(), _ZERO)
    notes = [text("sum", month=_show(last[:7]), calculated=money(calculated), booked=money(total))] if entries is not None and calculated + total else []
    if not rows:
        notes.append(text("fine" if not (unread or left_out or sheet is None) else "fine_partly"))
    if how:
        notes.append(text("how." + how))
    if today.isoformat() <= last:
        notes.append(say(language, "cmp.close.open", month=_show(last[:7])))
    if unread:
        notes.append(text("unread", names=", ".join(dict.fromkeys(unread))))
    if sheet is None:
        reader.cut = True
        notes.append(text("no_sheet"))
    aside = [text("left." + reason, codes=", ".join(sorted(set(accounts)))) for reason, accounts in left_out.items()]
    reader.unsure = " ".join(aside)
    notes += aside
    if resting := [a for a in assets if not a.active]:
        notes.append(text("resting", names=_named(language, resting)))
    if held:
        notes.append(say(language, "cmp.accrual.menu"))
    return title, rows + fine, [*notes, text("rule")]
