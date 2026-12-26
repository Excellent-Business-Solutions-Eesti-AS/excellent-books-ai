"""What can be delivered today: the free stock of each warehouse is shared once, order by order.

Rules: docs/research/2026-12-25-deliver-today-stock-twice-rules.md, part A. Books' own Deliverable List promises
the same stock to every order. The settings choose what is shown, never how the stock is shared.
"""
import re
from collections import Counter, defaultdict
from datetime import timedelta
from decimal import Decimal
from functools import partial

from . import erp, order_status, reports, stock_answers
from .comparison_texts import decimal_sign, say
from .ledger_check import _value
from .year_check import _read, _show

_ORDER = "OSFlag SerNr CustCode Addr0 OrdDate PlanShip PlanShipDate Location Reserved"
_ORDER_ROWS = "ArtCode Quant Shipd1 Shipd2 PlanShipRow PlanShipRowDate Location VARList"
_ANSWERS = ("full", "part", "confirm", "stopped", "unchecked", "none")
_NAMED = 5          # so few order numbers fit into the first sentence
_READY = 10         # deliveries in one plan

_GO = (r"\b(what|which|how many)\b.*\b(can|could|may|ready|possible)\b.*\b(deliver(ed|y)?|ship(ped|ping|ment)?|dispatch(ed|ing)?|"
       r"go out|sen[dt] out|leave today)\b|"
       r"\borders? (that are |which are |are )?ready (to|for) (be )?(ship|deliver|dispatch)|\bdeliverable (sales )?orders\b|"
       r"\b(mida|mis|mitu|millis\w*)\b.*\b(saa|saan|saame|saab|saavad|saaks|saaksime|võin|võime|võib|valmis)\b.*"
       r"\b(lähetada|(välja|ära|teele) (saata|panna|anda|minna)|tarnida|lähetamiseks|väljasaatmiseks)\b|"
       r"\btellimus\w*\b.*\blähetamiseks valmis\b")
_OTHER = (r"\b(cannot|can't|can not|couldn't|not|unable|won't|why|how (do|to|can|much|many of)|where|when|(un-?)?confirm(ed)?|delivery \d+|late|overdue|"
          r"buy|purchase|supplier|vendor|invoices?|quotations?|quotes?|e-?mails?|deliverable list|returns?)\b|"
          r"\b(ei|pole|miks|kuidas|kus|kuhu|millal|palju|kinnita\w*|osta)\b|"
          r"hilin|hilja|ostutellim|tarnija|arve|pakkumi|tagasta")
# One order by its number: "Can order 406 go out today?"
_N = r"(no\.? ?|nr\.? ?|number )?\d+\b"
_ONE = (rf"\bcan\b.*\border {_N}.*\b(be (delivered|shipped|dispatched|sent)|go( out)?|ship|leave)\b|"
        rf"\bcan (i|we|you) (deliver|ship|dispatch|send( out)?) (the )?(sales )?order {_N}|"
        rf"\b(kas|saa[bn]?|saame|võib|võin)\b.*\b(müügi)?tellimus\w* {_N}.*\b(lähetada|(välja|ära|teele) (saata|panna|anda|minna)|tarnida)\b")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    if re.search(_OTHER, own):              # the AI's own keywords may say "shortage"
        return False
    return bool(re.search(_ONE if re.search(rf"\b(orders?|(müügi)?tellimus\w*) {_N}", text) else _GO, text))


def _text(language, key, **values):
    return say(language, "cmp.deliver." + key, **values)


def entry(make, rid):
    spec = {key: dict(type="string", label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et")))
            for key in ("order", "item", "customer")}
    return make(rid, "modSO", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _GO, spec)


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def headings(language, spec):
    return [say(language, "cmp.order." + k) for k in ("order", "customer", "date", "plan")] + [
        _text(language, "answer"), _text(language, "missing"), say(language, "cmp.goods.warehouse")]


def check_spec(spec, language, today):
    for key, value in spec.items():
        if not isinstance(value, str) or not value.strip():
            raise reports.SpecError(say(language, "cmp.goods.bad", field=_text(language, "spec." + key)))


def _on(row, field):
    return row.get(field) == "1"


def _spot(key):
    return key[0] + (f" ({key[1]})" if key[1] else "")


def _order(rows, items, main, stops, dated, today):
    """One open order with the goods it still needs, or None when nothing stocked is left."""
    head, goods, unchecked, left_rows, made_rows = rows[0], [], [], [], []
    for r in rows:
        code, ordered = r.get("ArtCode", "").upper(), _value(r, "Quant")
        kind = items[code].get("ItemType", "0") if code in items else "?"
        if not code or ordered <= 0 or kind in ("0", "3"):          # plain items and services need no stock
            continue
        made, sent = _value(r, "Shipd1"), _value(r, "Shipd2")
        if made > sent:
            made_rows.append(r)
        if (left := ordered - max(made, sent)) <= 0:
            continue
        left_rows.append(r)
        if kind != "1" or r.get("VARList"):
            unchecked.append(code)
        else:
            goods.append(dict(key=(code, r.get("Location") or main), left=left, got=Decimal(0), named=bool(r.get("Location"))))
    if not (left_rows or made_rows):
        return None
    plan = order_status._analyse(left_rows or made_rows, None, dated, today)
    first, day, stop = plan["first"], head.get("OrdDate", ""), stops.get(head.get("CustCode", ""))
    return dict(n=head["SerNr"], h=head, goods=goods, unchecked=unchecked, stop=stop, plan=first or (plan["texts"] or [""])[0],
                codes={r["ArtCode"].casefold() for r in left_rows or made_rows},
                answer="stopped" if stop else "" if left_rows else "confirm", alone=False,
                turn=(not _on(head, "Reserved"), first > today.isoformat(), first or day, day, int(head["SerNr"])))


def _share(orders, free, own):
    """Give each piece away once. `free` is for everybody, `own` is what a reservation keeps for one order."""
    before = free.copy()
    for o in orders:
        if o["answer"]:
            continue
        need = Counter()
        for r in o["goods"]:
            need[r["key"]] += r["left"]
        o["alone"] = not o["unchecked"] and all(q <= before[key] + own[o["n"], *key] for key, q in need.items())
        for r in o["goods"]:
            key = r["key"]
            mine = min(r["left"], own[o["n"], *key])
            rest = min(r["left"] - mine, free[key])
            own[o["n"], *key] -= mine
            free[key] -= rest
            r["got"] = mine + rest
        some = any(r["got"] for r in o["goods"])
        full = not o["unchecked"] and all(r["got"] == r["left"] for r in o["goods"])
        o["answer"] = "full" if full else "part" if some else "unchecked" if o["unchecked"] else "none"


def shared(read, today, direct=None):
    """All open orders, each with the goods it still needs and its part of the free stock. None = a main read failed.
    One sharing for every answer that asks who gets the goods. read(name, register, fields, ...) names what it could not read.
    direct: Counter of {(order, item): quantity} that a supplier sends straight to the customer. It needs no stock."""
    lines = read("read_orders", "ORVc", _ORDER, "1", _ORDER_ROWS, {"filter.Closed": "0"})
    if lines == []:
        return dict(orders=[])
    waiting = read("read_deliveries", "SHVc", "OKFlag SerNr OrderNr Location Invalid", "0", "ArtCode Ship Location")
    wanted = {r.get("ArtCode", "") for rows in lines or [] for r in rows}
    cards = read("items", "INVc", "Code ItemType SerNrf", codes=wanted)
    status = read("stock", "ItemStatusVc", "Code Location Instock", codes=wanted)
    blocks = read("settings", "MainStockBlock", "MainStock Chronology ChronologyPerItem")
    if None in (lines, waiting, cards, status, blocks):
        return None

    rule = (blocks or [{}])[0]
    main, items = rule.get("MainStock", ""), {r.get("Code", "").upper(): r for r in cards}
    stock, deliveries = Counter(), {}
    for r in status:
        if r.get("Location") != ";;;":
            stock[r.get("Code", "").upper(), r.get("Location", "")] += _value(r, "Instock")
    there, packed = stock.copy(), defaultdict(Counter)
    for rows in waiting:
        if _on(rows[0], "Invalid"):
            continue
        deliveries.setdefault(rows[0].get("OrderNr", ""), []).append(rows[0]["SerNr"])
        for r in rows:
            if r.get("ArtCode"):
                stock[r["ArtCode"].upper(), r.get("Location") or main] -= _value(r, "Ship")
                packed[rows[0].get("OrderNr", "")][r["ArtCode"].upper(), r.get("Location") or main] += _value(r, "Ship")
    dated = None
    if any(r.get(f) for rows in lines for r in rows for f in ("PlanShipDate", "PlanShipRow", "PlanShipRowDate")):
        dated = any(_on(r, "FieldType") for r in read("read_plans", "PlanDeliveryBlock", "FieldType") or [])
    # Two filtered reads of all contacts take 0.3 s; one read per customer takes 0.1 s each.
    stops = {r["Code"]: reason for reason, field in (("hold", "OnHoldFlag"), ("closed", "blockedFlag"))
             for r in read("contact", "CUVc", "Code " + field, filters={"filter." + field: "1"}) or [] if r.get("Code")}
    orders = [o for rows in lines if (o := _order(rows, items, main, stops, dated, today))]
    orders.sort(key=lambda o: o["turn"])
    for o in orders:            # goods on the order's own unconfirmed deliveries that are not in stock, or that go out before
        o["short"] = {key: q - max(there[key], 0) for key, q in packed[o["n"]].items()
                      if q > there[key] and items.get(key[0], {}).get("ItemType") == "1"} if o["answer"] == "confirm" else {}
        if not o["short"]:
            there -= Counter({key: q for key, q in packed[o["n"]].items() if q <= there[key]})

    own, numbers = Counter(), {o["n"] for o in orders}
    for r in read("read_reservations", "StockReservVc", "SerNr ArtCode Donef FromLocation FromSerNr Quant QuantDone") or []:
        key, q = (r.get("ArtCode", "").upper(), r.get("FromLocation") or main), _value(r, "Quant") - _value(r, "QuantDone")
        if not _on(r, "Donef") and q > 0:
            if r.get("FromSerNr") in numbers:           # the order that a reservation names may take those goods
                own[r["FromSerNr"], *key] += min(q, max(Decimal(0), stock[key]))
            stock[key] -= q
    free = Counter({key: max(Decimal(0), q) for key, q in stock.items()})
    before = free.copy()
    for o in orders:
        o["direct"] = Counter()
        for r in sorted(o["goods"], key=lambda r: free[r["key"]]) if direct and not o["stop"] else ():     # least stock first
            code = r["key"][0]
            if (q := min(r["left"], direct[o["n"], code] - o["direct"][code])) > 0:
                o["direct"][code] += q
                r["left"] -= q
    _share(orders, free, own)
    return dict(orders=orders, items=items, main=main, rule=rule, before=before, deliveries=deliveries)


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    title, unread = text("name"), []
    reader.unread = unread

    def read(name, register, fields, period=None, lines="", filters={}, codes=None):      # {}: no filter of the other answers
        rows = _read(reader, register, fields, {}, language, hr_gate, period, lines=lines, filters=filters, codes=codes)
        if rows is None:
            unread.append(text(name) if name.startswith("read_") else say(language, "cmp.confirm.check_" + name))
        return rows

    def shown(quantity):
        return decimal_sign(language, stock_answers._number(quantity))

    def count(numbers):
        return str(len(numbers)) + (f" ({', '.join(numbers)})" if 0 < len(numbers) <= _NAMED else "")

    found = shared(read, today)
    if not found:
        return title, [], [text("unreadable", names=", ".join(unread))]
    if not found["orders"]:
        return title, [], [text("no_orders"), *([text("unread", names=", ".join(unread))] if unread else [])]
    orders, items, main, rule, before, deliveries = (found[k] for k in ("orders", "items", "main", "rule", "before", "deliveries"))

    for o in orders:
        if o["short"]:          # the confirmation alone sends nothing
            o["answer"] = "none"
    item, customer, number = (str(spec.get(k, "")).strip().casefold() for k in ("item", "customer", "order"))
    listed = [o for o in orders if (not item or item in o["codes"]) and (not number or o["n"] == number)
              and (not customer or o["h"].get("CustCode", "").casefold() == customer)]
    if not listed:
        return title, [], [text("no_orders"), *([text("unread", names=", ".join(unread))] if unread else [])]
    listed.sort(key=lambda o: _ANSWERS.index(o["answer"]))
    groups = {a: [o["n"] for o in listed if o["answer"] == a] for a in _ANSWERS}
    going = [o for o in listed if o["answer"] in ("full", "part")]

    # "Books refuses today's date": a stock record of the same goods has a later date.
    blocked = {}
    if going and rule.get("Chronology") in ("1", "2"):
        later = read("history", "ItemHistVc", "TransDate ArtCode Location FileName StockAffectf Invalid",
                     (today + timedelta(days=1)).isoformat() + ":") or []
        spots = {r["key"] for o in going for r in o["goods"] if r["got"]}
        for r in later:
            if not _on(r, "StockAffectf") or _on(r, "Invalid") or r.get("FileName", "").startswith("Fut"):
                continue
            for code, wh in spots:
                if ((not _on(rule, "ChronologyPerItem") or r.get("ArtCode", "").upper() == code)
                        and (rule["Chronology"] == "2" or r.get("Location", "") == wh)):
                    blocked[code, wh] = max(r["TransDate"], blocked.get((code, wh), ""))
        for wh in {wh for _, wh in blocked if wh}:
            card = read("location", "LocationVc", "Code IgnoreChronology", f"{wh}:{wh}")
            if card is None or any(_on(r, "IgnoreChronology") for r in card):
                blocked = {key: day for key, day in blocked.items() if key[1] != wh}

    def missing(o):
        if o["stop"]:
            return say(language, "cmp.confirm." + o["stop"])
        if o["answer"] == "confirm":
            return text("wait", n=", ".join(deliveries.get(o["n"], [])) or "?")
        parts, short = [], Counter(o["short"])
        for r in o["goods"]:
            short[r["key"]] += r["left"] - r["got"]
        for (code, wh), q in short.items():
            if q > 0:
                other = sum(have for (c, w), have in before.items() if c == code and w != wh)
                parts.append(f"{code}: {shown(q)}" + (f" ({text('elsewhere', q=shown(other))})" if other >= q else ""))
        if o["short"]:
            parts.append(text("wait", n=", ".join(deliveries.get(o["n"], [])) or "?"))
        parts += [f"{code}: {text('unchecked')}" for code in dict.fromkeys(o["unchecked"])]
        days = [blocked[r["key"]] for r in o["goods"] if r["got"] and r["key"] in blocked]
        return ", ".join(parts + ([text("day", day=_show(max(days)))] if days else []))

    rows = [(o["n"], o["h"].get("Addr0") or o["h"].get("CustCode", ""), o["h"].get("OrdDate", ""), o["plan"], text(o["answer"]),
             missing(o), ", ".join(dict.fromkeys(r["key"][1] for r in o["goods"]))) for o in listed]

    # All of it is in stock after the orders before it took theirs. Another unconfirmed delivery, or a day Books refuses, comes first.
    ready = [o["n"] for o in listed if o["answer"] == "full" and o["n"] not in deliveries and not missing(o)]
    if not unread and erp.supports_1381(reader.session.system_version):
        last = max((i for i, o in enumerate(orders) if o["n"] in ready[:_READY]), default=0)
        reader.order_deliveries = calls(ready, language, [o for o in orders[:last] if o["unchecked"] and not o["stop"]])

    unsure = set(groups["unchecked"])           # the ones that come before an order that gets goods
    going_out = {*groups["full"], *groups["part"]}
    served = max((i for i, o in enumerate(orders) if o["n"] in going_out), default=0)
    first = any(o["n"] in unsure for o in orders[:served])
    notes = [" ".join([text("sum", **{a: count(groups[a]) for a in ("full", "part", "none")}),
                       *(text("sum_" + a, n=count(groups[a])) for a in ("confirm", "stopped", "unchecked") if groups[a]),
                       *([text("same_goods")] if first else [])])]
    if unread:
        notes.append(text("unread", names=", ".join(unread)))
    if blocked:
        notes.append(text("later", items=", ".join(f"{_spot(key)} {_show(day)}" for key, day in list(blocked.items())[:3])))
    if sum(o["alone"] for o in listed) > len(groups["full"]):
        notes.append(text("shared"))
    wanted, who = Counter(), Counter()
    for o in orders:
        if o["answer"] in ("full", "part", "none"):
            for key in {r["key"] for r in o["goods"]}:
                who[key] += 1
                wanted[key] += sum(r["left"] for r in o["goods"] if r["key"] == key)
    seen = {r["key"] for o in listed for r in o["goods"]}
    scarce = [key for key, n in who.most_common() if n > 1 and key in seen and 0 < before[key] < wanted[key]]
    if scarce:
        parts = [text("scarce", item=_spot(key), wanted=shown(wanted[key]), free=shown(before[key]))
                 for key in scarce[:3]]
        notes.append(text("order", items="; ".join(parts)))
    if serial := [o["n"] for o in going if any(items[r["key"][0]].get("SerNrf") in ("1", "2") for r in o["goods"] if r["got"])]:
        notes.append(text("serial", orders=count(serial)))
    if main and (guessed := [o["n"] for o in listed if any(not r["named"] for r in o["goods"])]):
        notes.append(text("main", n=count(guessed), main=main))
    return title, rows, [*notes, text("basis")]


def calls(numbers, language, before=()):
    """One plan_record_change call for the deliveries of these orders, in the order of the table."""
    if not numbers:
        return None
    records = [dict(from_record="ORVc:" + n) for n in numbers[:_READY]]
    why = ("One plan_record_change call: " + (
        "an unconfirmed delivery for each order. Make it only when the person wants the deliveries. One approval covers all of them. "
        "For fewer deliveries leave out records." if len(records) > 1 else
        "an unconfirmed delivery. Make it only when the person wants the delivery.")
        + " Only orders that can go out in full today and have no unconfirmed delivery are in the call. The goods leave the stock when "
          "a person confirms the delivery.")
    if len(numbers) > _READY:
        why += (f" These are the first {_READY} of {len(numbers)}. When they are made, run this answer again for the next: "
                + ", ".join(numbers[_READY:][:50]) + (" …" if len(numbers) > _READY + 50 else "") + ".")
    if before:          # nobody knows what a structured item of these takes
        why += (" Orders before these could not be checked: " + ", ".join(
            f"{o['n']} ({', '.join(dict.fromkeys(o['unchecked'][:3]))})" for o in before[:_READY]) + (" …" if len(before) > _READY else "")
                + ". They may need the same goods: tell the person.")
    return dict(why=why, calls=[dict(register="SHVc", **({"records": records} if len(records) > 1 else records[0]), language=language)])
