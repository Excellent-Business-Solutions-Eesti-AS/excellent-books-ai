"""Do the ordered quantities that Books keeps for each item and warehouse match the open orders?

Rules: docs/superpowers/specs/2026-12-25-1.0.86-design.md, part B. Books' own purchase reports use the kept quantities; our
stock answers add up the order lines. A right counter is never called wrong: what is not proven is only counted.
"""
import re
from collections import Counter, defaultdict
from decimal import Decimal
from functools import partial

from . import records, reports, stock_answers
from .comparison_texts import decimal_sign, say
from .ledger_check import _value
from .year_check import _read, time_limit

# The quantity that Books keeps, by the kind of order.
_KINDS = {"sales": "OrddOut", "purchase": "POUnOKQty", "confirmed": "POQty"}
_KEPT = "Code Location Variety " + " ".join(_KINDS.values())
_ORDER, _ORDER_ROWS = "SerNr Closed OKFlag Location OrderType", "stp ArtCode Quant Shipd2 VARList OrderType"
_CARD = "Code Name ItemType Recepy"
_SOURCE = {"ORVc": "deliver.read_orders", "POVc": "way.read_purchase"}
# The item history keeps one line for each order row that is still to come.
_HISTORY = {"sales": ("ORVc", "Fut3ORVc"), "purchase": ("POVc", "Fut1POVc"), "confirmed": ("POVc", "Fut1POVc")}
_REASONS = ("plain", "structured", "variety", "drop", "over", "finished", "card", "moving")
_NAMED = 5
_ITEMS = 20         # so many items get a look into their history
_LOOKUPS = 60       # and so many orders are asked for by number
_LOOK_SECONDS = 20

_PLACE = r"(deficiency list|item status|täiendamisvajadus\w*|artikli hetkeseis\w*)"
_DOUBT = (r"(right|wrong|correct|incorrect|trust|true|reliable|accurate|old|why|match|agree|too (much|many|little|few)|but|no orders?|"
          r"õige\w*|vale\w*|usalda\w*|klapi\w*|miks|liiga|vana\w*|aga|pole|ei ole)")
_GO = (rf"^(?=.*\bitem (?:card|screen)\b)(?=.*\b(?:ordered|on order)\b)(?=.*\b{_DOUBT}\b)|"
       rf"^(?=.*\b{_PLACE}\b)(?=.*\b{_DOUBT}\b)|"
       r"^(?=.*\bcounters?\b)(?=.*\b(orders?|ordered|stock|item status)\b)|^(?=.*\bloendur\w*)(?=.*\b(tellimus\w*|tellitud|lao\w*)\b)|"
       r"\b(on order|ordered)\b[^?]*\b(no|without|not on any)\b[^?]*\borders?\b|"
       r"\btellitud\b[^?]*\btellimus\w*\b[^?]*\b(pole|ei ole)\b|\btellitud\b[^?]*\b(pole|ei ole)\b[^?]*\btellimus\w*")
_OTHER = (r"\b(how (do|to|can|should)|confirm(ing)?|invoic\w*|deliver(y|ies)?|arriv\w*|customers?|suppliers?|minimum|status of order)\b|"
          r"\b(kuidas|kinnita(da|n|me|ma)?|lähetus\w*|saabu\w*|klien\w*|tarnija\w*|miinimum\w*)\b|arve(?!sta)")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return bool(re.search(_GO, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.counter." + key, **values)


def entry(make, rid):
    spec = {"item": dict(type="string", label=" / ".join(say(lang, "cmp.way.spec.item") for lang in ("en", "et")))}
    return make(rid, "modIN", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _GO, spec)


def excel_spec(field, value, language):
    return say(language, "cmp.way.spec." + field), value


def headings(language, spec):
    return [say(language, "cmp.goods.item"), say(language, "cmp.column.name"), say(language, "cmp.goods.warehouse"),
            *(_text(language, k) for k in ("kind", "kept", "open", "difference", "missing"))]


def check_spec(spec, language, today):
    if "item" in spec and (not isinstance(spec["item"], str) or not spec["item"].strip()):
        raise reports.SpecError(say(language, "cmp.goods.bad", field=say(language, "cmp.goods.item")))


def _kept(status):
    """{kind: {(item, warehouse): quantity}} as Books keeps it. The row ;;; is the total of the warehouses."""
    kept = {kind: Counter() for kind in _KINDS}
    for r in status:
        if r.get("Location") != ";;;":
            for kind, field in _KINDS.items():
                kept[kind][r.get("Code", "").upper(), r.get("Location", "")] += _value(r, field)
    return kept


def _open(orders, main, cards, doubts, recipes, sales):
    """What is still to come on the open orders, counted as Books counts it. doubts: the items that this does not prove."""
    everything, confirmed = Counter(), Counter()
    for rows in orders:
        for r in rows:
            code, row = r.get("ArtCode", "").upper(), r.get("stp", "1")
            if not code or r.get("Closed") == "1" or row != "1" and not (sales and row == "32"):
                continue
            card, left = cards.get(code, {}), _value(r, "Quant") - _value(r, "Shipd2")
            if r.get("VARList"):
                doubts.setdefault(code, "variety")
            if sales and card.get("ItemType") == "2":
                recipes.add(r.get("Recepy") or card.get("Recepy", ""))
            if (kind := r.get("OrderType", "").casefold()) not in ("", "normal"):
                doubts.setdefault(code, "drop")
                if "drop" in kind:              # the supplier sends the goods to the customer: no stock counter
                    continue
            if left < 0:
                doubts.setdefault(code, "over")
            key = code, r.get("Location") or main
            everything[key] += left if sales else max(left, Decimal(0))
            if r.get("OKFlag") == "1":          # Books does not cut a line below zero here
                confirmed[key] += left
    return {"sales": everything} if sales else {"purchase": everything, "confirmed": confirmed}


def _components(read, recipes, cards):
    """Every item inside these recipes, also inside the recipes of their parts. None: a read failed."""
    found, seen, wanted, cards = set(), set(), recipes - {""}, dict(cards)
    if not wanted:
        return found
    if (lines := read("counter.read_recipes", "RecVc", "Code", lines="Item")) is None:
        return None
    parts = {rows[0].get("Code", ""): {r.get("Item", "").upper() for r in rows} - {""} for rows in lines}
    while wanted:
        seen |= wanted
        new = set().union(*(parts.get(code, set()) for code in wanted))
        found |= new
        if (more := read("confirm.check_items", "INVc", _CARD, codes=new - cards.keys())) is None:
            return None
        cards |= {r.get("Code", "").upper(): r for r in more}
        wanted = {cards[p].get("Recepy", "") for p in new if cards.get(p, {}).get("ItemType") == "2"} - seen - {""}
    return found


def _orders(read, quiet):
    """({register: its open orders, or None when they could not be read}, the registers without their finished orders). A
    finished order still counts when more was delivered than ordered. Finished orders are seldom ticked as closed, so a long
    history is not read: only the orders that wait for goods."""
    from .comparisons import _still_open

    found, thin, whole = {}, set(), {"filter.Closed": "0"}
    for reg, source in _SOURCE.items():
        lines = _ORDER_ROWS + (" Location Recepy" if reg == "ORVc" else "")
        if quiet(reg, "SerNr", filters=whole, record_cap=records.READ_CAP) is not None:
            found[reg] = read(source, reg, _ORDER, None, lines, whole)
        else:
            thin.add(reg)
            found[reg] = _still_open(lambda fields, period, filters: read(source, reg, " ".join(fields), period, lines, filters),
                                     reg, _ORDER.split())
    return found, thin


def _missing(read, table, numbers):
    """({(kind, item, warehouse): {order: quantity}}, how many items were looked at, or None for all of them).
    The orders that still have a line in the item history, but are not in their register any more."""
    from .comparisons import _ODD_CODE

    gone, known = defaultdict(Counter), {}
    codes = list(dict.fromkeys(row[1] for row in table if row[5] > 0))
    for done, code in enumerate(codes):
        if done == _ITEMS:
            return gone, done
        for register, kind in dict.fromkeys(_HISTORY[row[0]] for row in table if row[1] == code and row[5] > 0):
            # A code with a colon or a comma cannot be a range.
            lines = [] if _ODD_CODE.search(code) else read("confirm.check_history", "ItemHistVc", "ArtCode TransNr FileName Location Qty",
                                                           f"{code}:{code}", filters={"filter.FileName": kind})
            for r in lines or []:
                n = r.get("TransNr", "")
                if r.get("ArtCode", "").upper() != code or r.get("FileName") != kind or not n.isdigit() or n in numbers[register]:
                    continue
                if (register, n) not in known:
                    if len(known) == _LOOKUPS:
                        return gone, max(done, 1)
                    # Ask for it by its number: a closed order is not among the open ones, but it is there.
                    known[register, n] = read(_SOURCE[register], register, "SerNr", f"{n}:{n}")
                if known[register, n] == []:
                    for k in _KINDS:
                        if _HISTORY[k][0] == register:
                            gone[k, code, r.get("Location", "")][n] += abs(_value(r, "Qty"))
            if lines is None or None in known.values():
                return gone, None
    return gone, None


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    title, unread, item = text("name"), [], spec.get("item", "").strip()

    def read(name, register, fields, period=None, lines="", filters={}, codes=None):
        rows = _read(reader, register, fields, {}, language, hr_gate, period, lines=lines, filters=filters, codes=codes)
        if rows is None and (label := say(language, "cmp." + name)) not in unread:
            unread.append(label)
        return rows

    def listed(names):
        names = list(names)
        return ", ".join(names[:_NAMED]) + (" " + say(language, "cmp.goods.more", n=len(names) - _NAMED) if len(names) > _NAMED else "")

    def shown(quantity):
        return decimal_sign(language, stock_answers._number(quantity))

    status = read("counter.read_kept", "ItemStatusVc", _KEPT, codes={item} if item else None)
    blocks = read("confirm.check_settings", "MainStockBlock", "MainStock")
    if None in (status, blocks):
        return title, [], [text("unreadable", names=", ".join(unread))]
    kept, main = _kept(status), (blocks or [{}])[0].get("MainStock", "")
    orders, thin = _orders(read, partial(_read, reader, spec={}, language=language, hr_gate=hr_gate))
    ordered = {r.get("ArtCode", "") for reg in orders.values() for rows in reg or [] for r in rows}
    codes, idle = {r.get("Code", "") for r in status}, set()
    if len(codes) > records.READ_CAP:       # a big item register: only the cards of items with a quantity
        idle = codes - ordered - {r.get("Code", "") for r in status if any(_value(r, field) for field in _KINDS.values())}
    cards = read("confirm.check_items", "INVc", _CARD, codes=(codes | ordered) - idle)
    if cards is None or not any(reg is not None for reg in orders.values()):
        return title, [], [text("unreadable", names=", ".join(unread))]
    cards = {r.get("Code", "").upper(): r for r in cards}
    doubts, recipes = {}, set()
    for r in status:
        if r.get("Variety"):
            doubts.setdefault(r.get("Code", "").upper(), "variety")
    open_orders = {}
    for reg, rows in orders.items():
        if rows is not None:
            open_orders |= (counted := _open(rows, main, cards, doubts, recipes, reg == "ORVc"))
            if reg in thin:         # a finished order with too much delivered would make the sum smaller: not proven
                for kind, quantities in counted.items():
                    for key in quantities.keys() | kept[kind].keys():
                        if kept[kind][key] < quantities[key]:
                            doubts.setdefault(key[0], "finished")
    if (parts := _components(read, recipes, cards)) is None:
        open_orders.pop("sales", None)          # any item can be a part of a set that is on order
    if not open_orders:
        return title, [], [text("unreadable", names=", ".join(unread))]

    def reason(code):
        kind = cards[code].get("ItemType", "0") if code in cards else "card"
        return {"1": doubts.get(code), "2": "structured", "card": "card"}.get(kind, "plain")

    compared, unchecked, table = set(), defaultdict(set), []
    for kind, quantities in open_orders.items():
        for key in {*kept[kind], *quantities}:
            code = key[0]
            if item and code.casefold() != item.casefold():
                continue
            if cards.get(code, {}).get("ItemType") == "1":
                compared.add(code)
            if kind == "sales" and code in parts:       # the sets on order are not in this sum
                unchecked["structured"].add(code)
            elif difference := kept[kind][key] - quantities[key]:
                if why := reason(code):
                    unchecked[why].add(code)
                else:
                    table.append((kind, *key, kept[kind][key], quantities[key], difference))
    if item and not compared and not unchecked:
        return title, [], [text("unknown", item=item)]
    if table:           # somebody saved an order between the reads: the counter is not the same any more
        again = read("counter.read_kept", "ItemStatusVc", _KEPT, codes={cards[row[1]]["Code"] for row in table})
        if again is None:
            return title, [], [text("unreadable", names=", ".join(unread))]
        again = _kept(again)
        moved = {row[1] for row in table if again[row[0]][row[1:3]] != row[3]}
        unchecked["moving"] |= moved
        table = [row for row in table if row[1] not in moved]
    table.sort(key=lambda row: (-abs(row[5]), row[1], row[2], [*_KINDS].index(row[0])))
    wrong = dict.fromkeys(row[1] for row in table)
    unsure = {code for codes in unchecked.values() for code in codes} & compared - wrong.keys()

    first = [text("sum", n=len(compared), right=len(compared) - len(wrong) - len(unsure), wrong=len(wrong))]
    if len(open_orders) < len(_KINDS):
        first.insert(0, text("part", kinds=", ".join(text("kind." + kind) for kind in open_orders)))
    if wrong:
        effect, purchased = Counter(), {row[1] for row in table if row[0] == "purchase"}
        for row in table:
            if row[0] != "confirmed" or row[1] not in purchased:
                effect[row[1]] += (1 if row[0] == "sales" else -1) * row[5]
        first.append(text("deficiency"))
        first += [text(key, items=listed(cards[c]["Code"] for c in codes)) for key, codes in (
            ("much", [c for c in effect if effect[c] > 0]), ("little", [c for c in effect if effect[c] < 0])) if codes]
    notes = [" ".join(first)]
    if idle:
        notes.append(text("idle", n=len(idle)))
    with time_limit(reader, _LOOK_SECONDS):         # one item can have millions of lines in its history
        gone, looked = _missing(read, table, {reg: {rows[0]["SerNr"] for rows in found or []} for reg, found in orders.items()})

    def absent(row):
        # The history does not say whether a purchase order was confirmed: name it there only when it fits.
        return ", ".join(f"{n} ({shown(q)})" for n, q in gone.get(row[:3], {}).items()
                         if row[0] != "confirmed" or q <= row[5]) if row[5] > 0 else ""

    same = {row[1:3]: row[5] for row in table if row[0] == "purchase"}
    table = [row for row in table if row[0] != "confirmed" or same.get(row[1:3]) != row[5]]
    if named := list(dict.fromkeys(n for row in table if row[5] > 0 for n in gone.get(row[:3], {}))):
        notes.append(text("gone", orders=listed(named)))
    if looked:
        notes.append(text("looked", n=looked))
    elif looked is None and say(language, "cmp.confirm.check_history") not in unread and any(not absent(row) for row in table):
        notes.append(text("cause"))
    if table:
        notes.append(text("repair"))
    if unread:
        notes.append(text("unread", names=", ".join(unread)))
    if any(unchecked.values()):
        notes.append(text("unchecked", items="; ".join(
            f"{text('why.' + why)}: {len(unchecked[why])} ({listed(sorted(cards.get(c, {}).get('Code', c) or '–' for c in unchecked[why]))})"
            for why in _REASONS if unchecked[why])))
    notes.append(text("basis"))
    return title, [(cards[code]["Code"], cards[code].get("Name", ""), wh, text("kind." + kind), float(have), float(want), float(difference),
                    absent((kind, code, wh, have, want, difference)))
                   for kind, code, wh, have, want, difference in table], notes
