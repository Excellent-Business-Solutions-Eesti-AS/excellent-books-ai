"""How long does the stock last at the pace of the last sales, and how much to order?

Design: docs/superpowers/specs/2026-12-25-1.0.86-design.md, part C. Measured on the demo: a delivery changes stock, the
invoice made from it leaves its history line marked "stock not affected". Lines that changed stock count every sale once.
"""
import math
import re
from collections import Counter, defaultdict
from datetime import date, timedelta
from functools import partial

from . import control, deliver_today, erp, goods_way, records, reports, stock_answers
from .comparison_texts import decimal_sign, say
from .ledger_check import _value
from .quotations import _days
from .year_check import _read, _show, _valid, time_limit

_SALES = ("SHVc", "IVVc", "IVCashVc", "RetVc")      # a return and a credit note bring goods back: they reduce the pace
_NUMBERS = dict(days=30, period=90)
_CODES = ("item", "supplier", "warehouse")
_LONGEST = 731
_PART = timedelta(days=30)      # one read of the history covers so many days and the day before them
_RESERVE = 60                   # of 120 seconds, and half of a shorter time: the history of a busy company gets the first half
_ITEM_SECONDS = 20               # one item by its own index
_WEEK = 7                       # a new item: one good first day is not the pace of every day
_FEW = 3                        # days with sales: fewer prove little
_CHECKED = 200                  # items to look at one by one, the soonest first
_FAR = 366                      # for one item: look so far ahead
_FIRST = 50                     # lines to look through for the first movement of an item
_SHOWN = 3
_NAMED = 10
_ORDERS = 10                    # ready purchase orders in one answer (changes.MAX_RECORDS)
_ORDER_ROWS = 300               # rows in them together: the answer has a size limit
_PURCHASE_ITEM = "VEName DefaultChoice Location NormPOQty MinPOQty"
_DEFAULT = {"filter.DefaultChoice": "1"}
_MOVED = {"filter.StockAffectf": "1"}

_RUNS_OUT = (r"\b(run(s|ning)? (soon )?out|(be|go|goes|going) (soon )?out of stock|out[- ]of[- ]stock (soon|next)|stock ?outs?)\b|"
             r"\bhow (long|many (days|weeks|months))\b.*\b(stock|inventory|items?|goods|supply|it|they|we have)\b.*\b(lasts?|cover\w*|enough|left)\b|"
             r"\b(days|weeks|months) of (stock|supply|inventory)\b|\bstock (will )?lasts?\b|\bstock cover(age)?\b|"
             r"\b(how (much|many)|what|which)\b.*\b(re-?order|order (more|again|next|now|in))\b|\bre-?stock\b|"
             r"\b(saab|saavad|saama|saamas|on|läheb|lähevad)\b.*\botsas?\b|\botsa (saab|saavad|saama|saamas|lõp\w*)\b|"
             r"\b(kaup|kauba|kaubad|ladu|laoseis\w*|varu\w*|artik\w+|toode|tooted|mis|mida)\b.*\blõp(eb|evad|pe(b|vad|ma|mas))\b|"
             r"\b(kauaks|mitmeks (päevaks|nädalaks|kuuks))\b.*\b(jätku\w*|piisa\w*|jagu\w*)\b|"
             r"\b(kui palju|mida|mis|millist|milliseid)\b.*\b(juurde|uuesti) (telli|osta)\w*")
_OTHER = (r"\b(sales orders?|customer orders?|open orders|orders? \d+|for (the |our )?orders|minimum|min\.? level|reordering requirements?|deficiency|expir\w*|"
          r"batch(es)?|contracts?|agreements?|licen[cs]es?|quotations?|quotes?|cash|money|bank|budget|numbers?|series|years?|time|"
          r"deliver(y|ies|ed)?|supplier invoices?|invoices?|payments?|why|how (do|to|can)|where|did|today|guarantee|warranty|serial)\b|"
          r"tellimus|miinimum|puudujää|aegu|partii|leping|litsents|pakkumi|\braha|pank|panga|eelarve|numbr|seeria|aasta|\baeg|arve|"
          r"lähet|\b(miks|kuidas|kus|garantii\w*|täna)\b")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    own = re.sub(r"\b(before|until|till|enne|kuni) (the |our )?(next|new|järgmis\w*|uut|uue) \w+|\bostutellimus\w*", "", own)
    return bool(re.search(_RUNS_OUT, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.lasts." + key, **values)


def entry(make, rid):
    spec = {key: dict(type="integer" if key in _NUMBERS else "string", label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et")))
            for key in (*_NUMBERS, *_CODES)}
    return make(rid, "modIN", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _RUNS_OUT, spec)


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def headings(language, spec):
    word = partial(say, language)
    return [word("cmp.goods.item"), word("cmp.column.name"), word("cmp.column.stock"), *(_text(language, k) for k in (
        "promised", "week", "out", "coming", "order")), word("cmp.way.supplier"), _text(language, "remark")]


def check_spec(spec, language, today):
    for key, default in _NUMBERS.items():
        try:
            good = 0 < _days(spec.get(key, default)) <= _LONGEST
        except ValueError:
            good = False
        if not good:
            raise reports.SpecError(_text(language, "bad_days", field=_text(language, "spec." + key), most=_LONGEST))
    for key in _CODES:
        if key in spec and not str(spec[key]).strip():
            raise reports.SpecError(say(language, "cmp.goods.bad", field=_text(language, "spec." + key)))


def runs_out(free, sold, over, arrivals, until):
    """In how many days nothing is left: 0 = nothing is free now, None = not within `until` days. The pace is `sold` in `over`
    days. arrivals: {day from today: quantity}. Goods that come today are there tomorrow, before that day's sales."""
    if free <= 0:
        return 0
    have = free + arrivals.get(0, 0)
    for day in range(1, until + 1):
        have += arrivals.get(day, 0)
        if have * over <= sold * day:
            return day
    return None


def to_order(need, normal, least, multiples, whole=True):
    """The quantity to order, as Books makes a purchase order: at least the normal quantity, in multiples of it only when the
    company chose that, and at least the minimum. An estimate is rounded up to whole pieces, an exact need is not."""
    if need <= 0:
        return 0
    quantity = max(math.ceil(need) if whole else need, normal)
    if multiples and normal > 0:
        quantity = math.ceil(quantity / normal) * normal
    return max(quantity, least)


def _oldest(reader, code, language, hr_gate):
    """The day the item's stock moved first, "" when that cannot be read. Books sorts by item, then by date. An open order has
    a line of its own in the item history, with the order's date: it is no movement."""
    from . import comparisons as cmp

    if cmp._ODD_CODE.search(code):
        return ""
    try:
        rows = _read(reader, "ItemHistVc", "ArtCode TransDate StockAffectf", {}, language, hr_gate, f"{code}:{code}", first=_FIRST)
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        return ""
    return _first_moved(rows or [])


def _first_moved(rows):
    return next((r.get("TransDate", "") for r in rows if r.get("StockAffectf") == "1"), "")


def run(reader, spec, language, hr_gate, today, history=None):
    """history: every line of the item history of the one item, the oldest first, when the caller has read them."""
    text = partial(_text, language)
    ahead, period = (_days(spec.get(k, v)) for k, v in _NUMBERS.items())
    item, supplier, warehouse = (str(spec.get(k, "")).strip() for k in _CODES)
    until, start = today + timedelta(days=ahead), today - timedelta(days=period - 1)
    title, unread = text("name"), []
    reader.unread = unread

    def read(name, register, fields, span=None, lines="", filters={}, codes=None, **more):      # {}: no filter of the other answers
        rows = _read(reader, register, fields, {}, language, hr_gate, span, lines=lines, filters=filters, codes=codes, **more)
        if rows is None:
            prefix = {"read_purchase": "cmp.way."}.get(name, "cmp.deliver." if name.startswith("read_") else "cmp.confirm.check_")
            unread.append(text(name) if name in ("purchase_items", "minimum", "purchase_settings") else say(language, prefix + name))
        return rows

    def shown(quantity):
        return decimal_sign(language, stock_answers._number(quantity))

    def failed():
        return title, [], [text("unreadable", names=", ".join(dict.fromkeys(unread)))]

    choices = {}                # the item's purchase items that Books takes by default
    if supplier:
        found = read("purchase_items", "PIVc", "VECode ItemCode " + _PURCHASE_ITEM, f"{supplier}:{supplier}", filters=_DEFAULT)
        if found is None:
            return failed()
        _choose(choices, found, warehouse)
        if not choices:
            return title, [], [text("no_items", supplier=supplier)]

    reserve = _RESERVE * min(1, reader.remaining() / 120)
    if history is None:
        sold, sale_days, covered = _sold(read, reader, start, today, item, warehouse, reserve)
    else:
        sold, sale_days, covered = Counter(), defaultdict(set), start
        count_sales([r for r in history if start.isoformat() <= r.get("TransDate", "") <= today.isoformat()], sold, sale_days, item, warehouse)
    if covered is None:
        return failed()
    unread.clear()              # an older part of the history that did not fit has its own sentence
    if supplier:
        sold = {code: q for code, q in sold.items() if code in choices}
    sold = {code: q for code, q in sold.items() if q > 0}
    since = dict(start=_show(covered.isoformat()), end=_show(today.isoformat()))
    cut = [text("cut", start=since["start"], n=(today - covered).days + 1)] if covered > start else []
    reader.cut = bool(cut)
    if not sold:
        return title, [], [text("no_sales", **since), *cut]

    status = read("stock", "ItemStatusVc", "Code Location Instock", codes=set(sold))
    settings = read("settings", "MainStockBlock", "MainStock")
    sales = read("read_orders", "ORVc", deliver_today._ORDER, "1", deliver_today._ORDER_ROWS, {"filter.Closed": "0"})
    deliveries = read("read_deliveries", "SHVc", "OKFlag SerNr OrderNr Location Invalid", "0", "ArtCode Ship Location")
    purchases = read("read_purchase", "POVc", goods_way._HEAD, "1", goods_way._ROWS, {"filter.Closed": "0"})
    if None in (status, settings, sales, deliveries, purchases):
        return failed()
    main = (settings or [{}])[0].get("MainStock", "")
    here = lambda place: not warehouse or (place or main).casefold() == warehouse.casefold()
    stock = Counter()
    for r in status:
        if r.get("Location") != ";;;" and here(r.get("Location")):
            stock[r.get("Code", "").upper()] += _value(r, "Instock")

    parts, _ = goods_way._parts([[r for r in rows if r.get("ArtCode", "").upper() in sold] for rows in purchases
                                 if rows[0].get("OKFlag") == "1"], {}, today, until)
    drafts = [rows for rows in purchases if rows[0].get("OKFlag") != "1" and here(rows[0].get("Location"))]
    drafted = defaultdict(list)         # on a purchase order that nobody confirmed yet: not coming, but not to be ordered twice
    for p in goods_way._parts(drafts, {}, today, until)[0]:
        if not p["drop"]:
            drafted[p["code"].upper()].append(p)
    promised, unchecked = _promised(sales, deliveries, parts, here, sold)
    coming = defaultdict(list)
    for p in parts:
        if not p["drop"] and here(p["h"].get("Location")):      # drop: the goods go straight to the customer
            coming[p["code"].upper()].append(p)
    arrivals = {code: Counter() for code in sold}
    for code, listed in coming.items():
        for p in listed:
            if p["state"] in ("confirm", "soon", "later"):      # late or without a date: nobody knows the day
                arrivals[code][0 if p["state"] == "confirm" else (date.fromisoformat(p["day"]) - today).days] += p["left"]

    whole, far = (today - covered).days + 1, max(_FAR, ahead) if item else ahead

    def last_day(code, over):
        return runs_out(stock[code] - promised[code], sold[code], over, arrivals[code], far)

    # The first sale of the period is the first sale of the item only when the item history begins in the period too. Without
    # this check every slow item with one recent sale would look like a fast one.
    over, checks = dict.fromkeys(sold, whole), []
    for code in sold:
        young = max(_WEEK, (today - date.fromisoformat(min(sale_days[code]))).days + 1)
        if young < whole and (day := last_day(code, young)) is not None:
            checks.append((day, code, young))
    checks.sort()
    skipped = max(0, len(checks) - _CHECKED)
    reader.cut |= bool(skipped)
    for _, code, young in checks[:_CHECKED]:
        if reader.remaining() <= reserve / 4:
            skipped += 1
            reader.cut = True
        elif not (oldest := _oldest(reader, code, language, hr_gate) if history is None else _first_moved(history)):
            skipped += 1
            reader.cut = True
        elif oldest >= covered.isoformat():
            over[code] = young

    result = {code: last_day(code, over[code]) for code in sold}
    ending = sorted((c for c in sold if result[c] is not None and result[c] <= ahead), key=lambda c: (result[c], -sold[c] / over[c], c))
    listed = [*sold] if item else ending
    cards = {r.get("Code", "").upper(): r for r in read("items", "INVc", "Code Name MinLevel Terminated", codes=set(listed)) or []} if listed else {}
    suppliers_cut = False
    if listed and not supplier:
        suppliers_cut = _suppliers(read, choices, listed, warehouse, unread)
    least = {}
    if listed and warehouse:            # Books keeps a minimum for the warehouse beside the one on the item card
        least = {r.get("ItemCode", "").upper(): _value(r, "MinLevel") for r in read("minimum", "MinPerLocVc", "ItemCode Location MinLevel") or []
                 if r.get("Location") and here(r["Location"])}
    orders = [choices[c] for c in listed if c in choices]
    multiples = any(_value(r, "NormPOQty") > 1 for r in orders) and any(
        r.get("UseNormOrdMult") == "1" for r in read("purchase_settings", "POSettingBlock", "UseNormOrdMult") or [])

    rows, few, late, ready, homeless = [], 0, False, defaultdict(list), []
    for code in listed:
        card, choice, day = cards.get(code, {}), choices.get(code, {}), result[code]
        counted = sum(p["left"] for p in coming[code] if p["state"] != "later")
        need = round(sold[code] * ahead / over[code] + promised[code] + (least.get(code) or _value(card, "MinLevel")) - stock[code] - counted, 6)
        closed = card.get("Terminated") == "1"
        order = 0 if closed else to_order(need, _value(choice, "NormPOQty"), _value(choice, "MinPOQty"), multiples)
        remarks = []
        if closed:
            remarks.append(text("closed"))
        if len(sale_days[code]) < _FEW:
            few += 1
            remarks.append(text("few_days", n=len(sale_days[code])))
        if over[code] != whole:
            remarks.append(text("new", n=over[code]))
        if waits := sum(p["left"] for p in drafted[code]):
            numbers = [*dict.fromkeys(p["n"] for p in drafted[code])]
            remarks.append(text("drafted", q=shown(waits), orders=", ".join(numbers[:_SHOWN]) + (" …" if len(numbers) > _SHOWN else "")))
        if rest := 0 if closed else to_order(need - waits, _value(choice, "NormPOQty"), _value(choice, "MinPOQty"), multiples):
            if code not in cards:           # it can be closed: the note names the read that failed
                pass
            elif choice.get("VECode"):
                ready[choice["VECode"]].append({"ArtCode": card.get("Code", code), "Quant": int(rest) if rest == int(rest) else float(rest)})
            else:
                homeless.append(card.get("Code", code))
        if order > max(0, math.ceil(need)):
            remarks.append(text("raised", q=shown(max(0, math.ceil(need)))))
        if day is not None and day <= ahead and not order and counted > 0 and not closed:
            remarks.append(text("too_late"))
        late |= any(p["state"] in ("late", "none") for p in coming[code])
        when = text("now") if day == 0 else text("far", n=far) if day is None else (today + timedelta(days=day)).isoformat()
        rows.append((card.get("Code", code), card.get("Name", ""), float(stock[code]), float(promised[code]),
                     float(round(sold[code] * 7 / over[code], 2)), when, _arriving(text, language, coming[code], shown), float(order),
                     choice.get("VEName") or choice.get("VECode", ""), "; ".join(remarks)))

    now = sum(result[c] == 0 for c in ending)
    notes = [text("sum", day=_show(until.isoformat()), n=len(ending), now=now, enough=len(sold) - len(ending)) if ending else
             text("none", day=_show(until.isoformat()), n=len(sold))]
    notes += cut
    if unread:
        notes.append(say(language, "cmp.deliver.unread", names=", ".join(dict.fromkeys(unread))))
    if few:
        notes.append(text("uncertain", n=few))
    if late:
        notes.append(text("undated"))
    if skipped:
        notes.append(text("unchecked", n=skipped))
    if suppliers_cut:
        notes.append(text("suppliers_cut", n=_CHECKED))
    if homeless and not suppliers_cut and text("purchase_items") not in unread:
        notes.append(text("no_supplier", items=", ".join(homeless[:_NAMED]) + (" …" if len(homeless) > _NAMED else "")))
    if unchecked:
        notes.append(text("varieties", orders=", ".join(unchecked[:_SHOWN]) + (" …" if len(unchecked) > _SHOWN else "")))
    shown_codes = set(listed)
    if left_out := [po[0]["SerNr"] for po in drafts if any(r.get("ArtCode", "").upper() in shown_codes for r in po)]:
        notes.append(say(language, "cmp.way.drafts", n=f"{len(left_out)} ({', '.join(left_out[:5])}{' …' if len(left_out) > 5 else ''})"))
    place = next((r["Location"] for r in status if warehouse and r.get("Location", "").casefold() == warehouse.casefold()), warehouse)
    reader.purchase_orders = _calls(ready, place, language)
    return title, rows, [*notes, text("basis", **since), text("formula", n=ahead)]


def _calls(ready, warehouse, language):
    """One plan_record_change call with an order for each supplier, the one with the most items first. The person approves
    them together. A key is the supplier, or the supplier and the warehouse the goods come to. Quantities on unconfirmed purchase orders are taken off already."""
    from .changes import MAX_ROWS

    if not ready:
        return None
    found = sorted(ready.items(), key=lambda pair: (-len(pair[1]), pair[0]))
    found = [(*(key if isinstance(key, tuple) else (key, warehouse)), rows) for key, rows in found]
    orders = [dict(fields={"VECode": code} | ({"Location": place} if place else {}), rows=rows[at:at + MAX_ROWS])
              for code, place, rows in found for at in range(0, len(rows), MAX_ROWS)]
    fit = next((n for n in range(1, _ORDERS) if sum(len(o["rows"]) for o in orders[:n + 1]) > _ORDER_ROWS), _ORDERS)
    first = orders[:fit]
    why = ("One plan_record_change call: " + (
        "a purchase order for each supplier" + (" and warehouse" if len({place for _, place, _ in found}) > 1 else "") + ", unconfirmed. Make it only when the person wants the orders. One approval covers all of them. "
        "For fewer orders leave out records." if len(first) > 1 else
        "a purchase order, unconfirmed. Make it only when the person wants the order.")
        + " Quantities on unconfirmed purchase orders are taken off already.")
    if len(orders) > fit:
        why += f" These are the first {fit} of {len(orders)}. For the others run this answer with supplier: " + ", ".join(
            dict.fromkeys(o["fields"]["VECode"] for o in orders[fit:][:50])) + "."
    return dict(why=why, calls=[dict(register="POVc", **({"records": first} if len(first) > 1 else first[0]), language=language)])


def count_sales(rows, sold, days, item, warehouse=""):
    """Add the lines of the item history that are sales out of stock to sold {item: quantity} and days {item: its days with sales}."""
    for r in rows:
        code, day = r.get("ArtCode", "").upper(), r.get("TransDate", "")
        if (r.get("FileName") in _SALES and r.get("StockAffectf") == "1" and r.get("Invalid") != "1" and r.get("ItemType") == "1"
                and _valid(day) and (not item or code == item.upper())
                and (not warehouse or r.get("Location", "").casefold() == warehouse.casefold())):
            sold[code] -= _value(r, "Qty")
            if _value(r, "Qty") < 0:
                days[code].add(day)


def _sold(read, reader, start, today, item, warehouse, reserve):
    """{item: quantity that left by sales}, {item: its days with sales} and the first day that was read. The newest days come
    first: a busy company gets a shorter period, never a wrong pace."""
    from . import comparisons as cmp

    sold, days, covered, end, spent = Counter(), defaultdict(set), None, today, 0
    fields = "TransDate ArtCode Location FileName Qty StockAffectf Invalid ItemType"

    # One item goes by the item: a company can have 275,000 of them. With more lines than one page holds it goes by date, as for all.
    if item and not cmp._ODD_CODE.search(item):
        with time_limit(reader, _ITEM_SECONDS):             # the reads by date must have their time after it
            rows = read("history", "ItemHistVc", "ArtCode TransDate" + fields.removeprefix("TransDate ArtCode"), f"{item}:{item}",
                        filters={**_MOVED, "filter.TransDate": f"{start.isoformat()}:{today.isoformat()}"})
        if rows is not None:
            count_sales(rows, sold, days, item, warehouse)
            return sold, days, start
    while end >= start:
        begin = max(start, end - _PART)
        left = reader.remaining()
        if covered and left - spent < reserve:         # the next part takes about as long as the last one
            break
        rows = read("history", "ItemHistVc", fields, f"{begin.isoformat()}:{end.isoformat()}", filters=_MOVED)
        if rows is None:
            break
        count_sales(rows, sold, days, item, warehouse)
        covered, end, spent = begin, begin - timedelta(days=1), left - reader.remaining()
    return sold, days, covered


def _promised(orders, deliveries, parts, here, sold):
    """What must still go out, and the orders with varieties, which are not counted. An open order row counts until its goods
    have left. Goods on a delivery that waits for confirmation leave from the warehouse of the delivery, the rest of the row
    from its own. What a supplier sends straight to the customer is taken off."""
    direct, promised, varieties, waiting = Counter(), Counter(), {}, Counter()
    for rows in deliveries:
        for r in rows if rows[0].get("Invalid") != "1" else ():
            waiting[rows[0].get("OrderNr"), r.get("ArtCode", "").upper()] += _value(r, "Ship")
            if here(r.get("Location")):
                promised[r.get("ArtCode", "").upper()] += _value(r, "Ship")
    for p in parts:
        if p["drop"] and p["order"]:
            direct[p["order"], p["code"].upper()] += p["left"]
    for rows in orders:
        for r in rows:
            number, code, left = rows[0]["SerNr"], r.get("ArtCode", "").upper(), _value(r, "Quant") - _value(r, "Shipd2")
            if code not in sold or left <= 0:
                continue
            straight = min(left, direct[number, code])
            direct[number, code] -= straight
            made = min(left - straight, waiting[number, code], max(0, _value(r, "Shipd1") - _value(r, "Shipd2")))
            waiting[number, code] -= made
            if r.get("VARList"):
                varieties[number] = None
            elif here(r.get("Location")):
                promised[code] += left - straight - made
    return promised, [*varieties]


def _choose(choices, found, warehouse):
    """The purchase item of the warehouse comes first, then the one for every warehouse."""
    def rank(row):
        place = row.get("Location", "").casefold()
        return 0 if place and place == warehouse.casefold() else 1 if not place else 2
    for r in sorted(found, key=rank):
        if r.get("DefaultChoice") == "1" and not (warehouse and rank(r) == 2):
            choices.setdefault(r.get("ItemCode", "").upper(), r)


def _supplier_rows(read, listed, unread):
    """The default purchase items and the codes that were looked up. Most companies have few purchase items: one read. In a
    big register the first items get theirs one by one, but not a code that cannot be written in a range."""
    from . import comparisons as cmp

    fields, before = "ItemCode VECode " + _PURCHASE_ITEM, len(unread)
    single = len(listed) == 1 and not cmp._ODD_CODE.search(listed[0])       # one item: straight to its own rows
    found = None if single else read("purchase_items", "PIVc", fields, filters=_DEFAULT, record_cap=records.READ_CAP)
    if found is not None:
        return found, set(listed)
    del unread[before:]             # too many for one read, or it failed: then the next read fails too and is named
    found, checked = [], [code for code in listed[:_CHECKED] if not cmp._ODD_CODE.search(code)]
    for code in checked:
        rows = read("purchase_items", "PIVc", fields, f"{code}:{code}", filters=_DEFAULT)
        if rows is None:
            break
        found += rows
    return found, set(checked)


def _suppliers(read, choices, listed, warehouse, unread):
    """True: only the first rows of the list get their supplier."""
    found, checked = _supplier_rows(read, listed, unread)
    _choose(choices, found, warehouse)
    return len(listed) > _CHECKED and len(checked) < len(listed)


def _arriving(text, language, parts, shown):
    """'6: 03.01.2027; 4: no date', the earliest first. Purchase orders of one day are one quantity."""
    turn = {"confirm": 0, "late": 1, "soon": 2, "later": 2, "none": 3}
    days, cells = Counter(), []
    for p in parts:
        days[turn[p["state"]], "" if p["state"] in ("confirm", "none") else p["day"], p["state"]] += p["left"]
    for (_, day, state), quantity in sorted(days.items()):
        when = _show(day) if day else say(language, "cmp.way." + state)
        cells.append(f"{shown(quantity)}: {when}" + (f" ({say(language, 'cmp.way.late')})" if state == "late" else ""))
    return "; ".join(cells[:_SHOWN]) + (" " + say(language, "cmp.goods.more", n=len(cells) - _SHOWN) if len(cells) > _SHOWN else "")
