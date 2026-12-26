"""Goods on the way: what is late from suppliers, what arrives soon, and which sales orders wait for it.

Rules: docs/superpowers/specs/2026-12-25-1.0.85-design.md, part B. Free stock is given to the sales orders first, by the
sharing of deliver_today. What they still miss is taken from the purchase orders by the same sharing.
"""
import re
from collections import Counter, defaultdict
from datetime import timedelta
from decimal import Decimal
from functools import partial

from . import deliver_today, order_status, receipts, receipts_to_confirm, reports, stock_answers
from .comparison_texts import decimal_sign, say
from .ledger_check import _value
from .quotations import _days
from .year_check import _read, _show, _valid

# OrdNr is in the header and can be on a row: a filled one on the row counts.
_HEAD = "OSFlag SerNr OKFlag VECode Addr0 TransDate PlanShip PlanShipDate Location OrdNr CurncyCode InclVAT"
_ROWS = "stp ArtCode Quant Shipd1 Shipd2 PlanShipRow OrderType OrdNr VEQuant PriceFactor PIFactor"
_STATES = ("late", "soon", "confirm", "later", "none")
_CODES = ("item", "supplier", "order")
_NAMED = 5
_WAITERS = 3        # so many sales orders in one cell
_READY = 10         # receipts in one call (changes.MAX_RECORDS)

_LATE = r"\b(late|overdue|delayed|behind schedule|missed)\b|\b(not|never|hasn't|haven't|didn't) (yet )?(been )?(arrived?|come|delivered|received)\b"
_TAKE_IN = (r"^(?!.*\b(purchase orders?|ostutellimus\w*) (no\.? ?|nr\.? ?)?\d)(?=.*\b(receiv(e|ing)|take in|(make|create|prepare|enter|do) (the |a |an )?goods receipts?)\b)(?=.*\b(purchase orders?|suppliers?|vendors?|arrived)\b)|"
            r"^(?!.*\b(purchase orders?|ostutellimus\w*) (no\.? ?|nr\.? ?)?\d)(?=.*\b(vastu (võt\w*|võe\w*)|laosissetulek\w*|(lattu|arvele) (võt\w*|võe\w*)|(võt\w*|võe\w*) .*\b(vastu|lattu|arvele))\b)(?=.*\b(ostutellimus\w*|tarnija\w*|saabu\w*|kohal)\b)")
_GO = (rf"^(?=.*\b(purchase orders?|suppliers?|vendors?)\b)(?=.*({_LATE}|\b(arriv(e|es|ing|als?)|coming|expected|on the way|due (this|next|today|tomorrow))\b))|"
       r"\b(goods|items?|parts|stock|deliver(y|ies)|what)\b.*\b(arriv(e|es|ing|als?)|coming in|comes in|on the way|on its way)\b|"
       r"\b(arriving|arrivals?|on the way|incoming)\b.*\b(goods|items?|stock|deliver(y|ies)|this week|next week|today|tomorrow)\b|"
       rf"\b(goods|parts)\b.*({_LATE})|"
       r"\bwho\b.*\bwait(s|ing)?\b.*\b(goods|items?|parts|purchase orders?|deliver(y|ies))\b|"
       r"\borders? (that |which )?(are |is )?wait(s|ing)? for\b.*\b(goods|items?|parts|purchase orders?|suppliers?)\b|"
       r"^(?=.*\b(tarnija\w*|ostutellimus\w*)\b)(?=.*(\b(hilin\w*|hilja\w*|saabu(b|vad|mas|ma)|tulemas|teel)\b|\b(ei ole|pole)\b.*\bsaabunud\b))|"
       r"^(?=.*\b(kaup|kauba|kaubad|kaupa|kaupu|artik\w+|tarned?|mis|mida|millal)\b)(?=.*\b(saabu(b|vad|mas|ma)|tulemas)\b)|"
       r"^(?=.*\bmillal\b)(?=.*\b(tuleb|tulevad|jõua(b|vad)|on kohal)\b)(?=.*\b(kaup|kauba|kaubad|artik\w+|ostutellimus\w*)\b)|"
       r"\b(kaup|kaubad|tarned?)\b.*\b(hilin\w*|hiljaks|teel)\b|\bhilinenud (kaup|kaubad|tarne\w*)\b|"
       r"\bkes\b.*\b(ootab|ootavad)\b.*\b(kaup\w*|kauba\w*|artik\w+|ostutellimus\w*)\b|"
       r"\btellimus\w* (ootab|ootavad)\b.*\b(kaup\w*|kauba\w*|artik\w+)\b|" + _TAKE_IN)
_OTHER = (r"\b(e-?invoices?|invoices?|bills?|pay|paid|payments?|e-?mails?|quotations?|quotes?|buy|bought|purchased?(?! orders?)|outstanding|"
          r"how (do|to|can|should)|unconfirmed|not confirmed|confirm|why|returns?|sold|sell|prices?|value|vat|contracts?|"
          r"invoiced|did (we|i|they)|last (week|month|year)|can (we |i |be )?(deliver|ship|send|go))\b|"
          r"\b(kuidas|miks|osta\w*|kinnita\w*|müü[abdnt]\w*|tasu\w*|makse?\w*|laeku\w*|hind|hinna\w*|väärtus|lepingu\w*|e-kir\w*|"
          r"saa(n|me|b|vad)? (välja|teele|lähetada))\b|\b(saab|saavad|läheb|lähevad)\b[^,?]*\botsa\b|arve|pakkumi|tagasta")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return bool(re.search(_GO, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.way." + key, **values)


def entry(make, rid):
    spec = {key: dict(type="integer" if key == "days" else "string", label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et")))
            for key in ("days", *_CODES)}
    return make(rid, "modPO", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _GO, spec)


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def headings(language, spec):
    text = partial(_text, language)
    return [text("purchase"), text("supplier"), say(language, "cmp.goods.item"), text("left"), text("planned"), text("state"),
            text("who"), text("ordered"), say(language, "cmp.goods.warehouse")]


def check_spec(spec, language, today):
    try:
        today + timedelta(days=_days(spec.get("days", 7)))
    except (ValueError, OverflowError):
        raise reports.SpecError(say(language, "cmp.quote.bad_days", field=_text(language, "spec.days"))) from None
    for key in _CODES:
        if key in spec and not str(spec[key]).strip():
            raise reports.SpecError(say(language, "cmp.goods.bad", field=_text(language, "spec." + key)))
    if "order" in spec and not re.fullmatch(r"[1-9][0-9]*", str(spec["order"]).strip()):
        raise reports.SpecError(say(language, "cmp.order.number"))
    if "order" in spec and ("item" in spec or "supplier" in spec):
        raise reports.SpecError(_text(language, "alone"))


def _planned(head, row):
    """(the day, the text of the person). Both fields are texts: a date, a week number or words. The row comes first."""
    if text := row.get("PlanShipRow", "").strip():
        return order_status._day(text), text
    text, typed = head.get("PlanShip", "").strip(), head.get("PlanShipDate", "")
    # Books writes the text in the company's own date format and keeps the date beside it. A week number has no date.
    day = order_status._day(text) or (typed if _valid(typed) and not text.isdigit() else "")
    return day, text


def _parts(orders, cards, today, until):
    """Each purchase order row as one or two parts: what is on a receipt that waits for confirmation, and what is still to come."""
    parts, plain = [], 0
    for rows in orders:
        for r in rows:
            head, code = rows[0], r.get("ArtCode", "")
            made, received = _value(r, "Shipd1"), _value(r, "Shipd2")
            left = _value(r, "Quant") - received
            if not code or r.get("stp", "1") != "1" or left <= 0:           # over-received: nothing left
                continue
            card = cards.get(code.upper())
            if card and card.get("ItemType", "0") in ("0", "3"):            # plain items and services
                plain += 1
                continue
            day, text = _planned(head, r)
            held = min(left, max(Decimal(0), made - received))
            state = "none" if not day else "late" if day < today.isoformat() else "soon" if day <= until.isoformat() else "later"
            link = r.get("OrdNr", "")
            parts += [dict(n=head["SerNr"], h=head, code=code, left=q, state=s, day=day, text=text, waits=[],
                           order=link if link not in ("0", "-1") else "", drop="drop" in r.get("OrderType", "").casefold())
                      for s, q in (("confirm", held), (state, left - held)) if q > 0]
    return parts, plain


def _give(parts, orders):
    """Share the purchased goods between the sales orders that free stock does not cover. A purchase order row that names its
    sales order goes there first, then the earliest planned date. What an order still misses stays in its goods."""
    need = defaultdict(list)
    for o in orders:
        if o["answer"] != "stopped":
            missing = Counter()
            for r in o["goods"]:
                missing[r["key"][0]] += r["left"] - r["got"]
            for code, q in missing.items():
                if q > 0:
                    need[code].append(dict(o, answer="", goods=[dict(key=(code, ""), left=q, got=Decimal(0))]))

    def share(part, orders, q):
        deliver_today._share(orders, Counter({(part["code"].upper(), ""): q}), Counter())
        for o in orders:
            goods, o["answer"] = o["goods"][0], ""
            if goods["got"]:
                part["waits"].append((o, goods["got"]))
                part["rest"] -= goods["got"]
                goods["left"] -= goods["got"]

    turn = {"confirm": 0, "none": 2}
    parts = sorted(parts, key=lambda p: (turn.get(p["state"], 1), p["day"], int(p["n"])))
    straight = {(o["n"], code): [o, q] for o in orders for code, q in o["direct"].items()}
    for p in parts:
        p["rest"], code = p["left"], p["code"].upper()
        if p["drop"]:
            if (line := straight.get((p["order"], code))) and (q := min(p["left"], line[1])) > 0:
                p["waits"].append((line[0], q))
                line[1] -= q
        elif p["order"]:
            share(p, [o for o in need[code] if o["n"] == p["order"]], p["rest"])
    for p in parts:
        if p["rest"] > 0 and not p["drop"]:         # drop: the goods go straight to the customer of one order
            share(p, [o for o in need[p["code"].upper()] if o["goods"][0]["left"] > 0], p["rest"])
    return {(o["n"], code): o["goods"][0]["left"] for code, orders in need.items() for o in orders if o["goods"][0]["left"] > 0}


def _ready(read, orders, parts, cards, today, supplier):
    """The purchase orders whose goods should all be here by now and that a receipt can take whole: [(number, warehouse)], the
    oldest first. The same tests as receipts.draft makes: one order it refuses would stop the whole call."""
    waiting = defaultdict(list)
    for p in parts:
        waiting[p["n"]].append(p)
    found = []
    for rows in orders:
        head, due = rows[0], waiting.get(rows[0]["SerNr"], ())
        coming = [r for r in rows if r.get("ArtCode") and _value(r, "Quant") > _value(r, "Shipd1")]
        if (due and coming and len(coming) <= receipts.MAX_LINES and (not supplier or head.get("VECode", "").casefold() == supplier)
                and all(p["state"] != "confirm" and p["day"] and p["day"] <= today.isoformat() and not p["drop"] for p in due)
                and head.get("TransDate", "") <= today.isoformat() and head.get("InclVAT", "0") in ("", "0")
                and all((card := cards.get(r["ArtCode"].upper(), {})).get("ItemType") == "1" and card.get("Terminated", "0") in ("", "0")
                        and not receipts._supplier_unit(r.get("Quant", ""), {f: r.get(f, "") for f in ("VEQuant", "PriceFactor", "PIFactor")})
                        for r in coming)):
            found.append((min(p["day"] for p in due), int(head["SerNr"]), head))
    if not found:
        return []
    base = next((r.get("BaseCur1") for r in read("base", "BaseCurBlock", "BaseCur1", known=True) or []), None)
    suppliers = {r.get("Code", ""): r for r in read("suppliers", "CUVc", "Code blockedFlag OnHoldFlag", codes={h.get("VECode", "") for *_, h in found},
                                                    known=True) or []}
    return [(str(n), h.get("Location", "")) for _, n, h in sorted(found, key=lambda f: f[:2])
            if h.get("CurncyCode", "") in ("", base) and (card := suppliers.get(h.get("VECode", ""))) is not None
            and "1" not in (card.get("blockedFlag"), card.get("OnHoldFlag"))]


def calls(ready, main, language):
    """The call for the receipts of these purchase orders: one order has the tool plan_goods_receipt, which also confirms."""
    if not ready:
        return None
    wait = " Make it only when the goods have really arrived: ask the person. "
    if len(ready) == 1:
        (number, place), = ready
        if not (place or main):
            return None
        return dict(why="One plan_goods_receipt call: all that is still to come on this purchase order." + wait
                        + "After the approval the goods are in stock at once.",
                    calls=[dict(purchase_order=number, location=place or main, language=language)])
    numbers = [n for n, place in ready if place or main]        # without a warehouse the whole call would be refused
    if len(numbers) < 2:
        return calls([(n, place) for n, place in ready if place or main], main, language)
    why = ("One plan_record_change call: an unconfirmed goods receipt for each purchase order, with all that is still to come on it." + wait
           + "One approval covers all of them. For fewer receipts leave out records. Only orders planned for today or earlier are in the call. "
             "The goods go into stock when a person confirms each receipt in Excellent Books.")
    if len(numbers) > _READY:
        why += (f" These are the first {_READY} of {len(numbers)}. When they are made, run this answer again for the next: "
                + ", ".join(numbers[_READY:][:50]) + (" …" if len(numbers) > _READY + 50 else "") + ".")
    return dict(why=why, calls=[dict(register="PUVc", records=[dict(from_record="POVc:" + n) for n in numbers[:_READY]], language=language)])


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    title, unread = text("name"), []
    reader.unread = unread

    def read(name, register, fields, period=None, lines="", filters={}, codes=None, known=False):      # {}: no filter of the other answers
        rows = _read(reader, register, fields, {}, language, hr_gate, period, lines=lines, filters=filters, codes=codes,
                     **(dict(optional=True, known_only=True) if known else {}))
        if rows is None and not known:          # known: only the ready call needs it
            label = text(name) if name in ("read_purchase", "read_receipts") else say(
                language, ("cmp.deliver." if name.startswith("read_") else "cmp.confirm.check_") + name)
            unread.extend([label] if label not in unread else [])
        return rows

    def shown(quantity):
        return decimal_sign(language, stock_answers._number(quantity))

    def count(numbers):
        numbers = sorted(set(numbers), key=int)
        return str(len(numbers)) + (f" ({', '.join(numbers)})" if 0 < len(numbers) <= _NAMED else "")

    until, asked = today + timedelta(days=_days(spec.get("days", 7))), str(spec.get("order", "")).strip()
    orders = read("read_purchase", "POVc", _HEAD, "1", _ROWS, {"filter.Closed": "0"})
    if orders is None:
        return title, [], [text("unreadable", names=", ".join(unread))]
    codes = {r.get("ArtCode", "") for rows in orders for r in rows}
    cards = {r.get("Code", "").upper(): r for r in read("items", "INVc", "Code ItemType Terminated", codes=codes) or []}
    confirmed = [rows for rows in orders if rows[0].get("OKFlag") == "1"]
    parts, plain = _parts(confirmed, cards, today, until)
    direct = Counter()
    for p in parts:
        if p["drop"] and p["order"]:
            direct[p["order"], p["code"].upper()] += p["left"]
    sales = deliver_today.shared(read, today, direct) if parts or asked else dict(orders=[])
    if asked and sales is None:
        return title, [], [text("order_unreadable", order=asked, names=", ".join(unread))]
    missing = _give(parts, sales["orders"]) if sales else {}

    def when(p):
        if p["state"] in ("confirm", "none"):
            return p["text"] if p["state"] == "none" and p["text"] else text(p["state"])
        return text("day_late" if p["state"] == "late" else "day", day=_show(p["day"]))

    def chosen(head, code):
        return (not item or code.casefold() == item) and (not supplier or head.get("VECode", "").casefold() == supplier)

    notes, item, supplier = [], *(str(spec.get(k, "")).strip().casefold() for k in ("item", "supplier"))
    if asked:
        order = next((o for o in sales["orders"] if o["n"] == asked), None)
        codes = {r["key"][0] for r in order["goods"] if r["got"] < r["left"]} | {*order["direct"]} if order else set()
        listed = [p for p in parts if p["code"].upper() in codes]
        notes += _one_order(text, language, shown, when, asked, order, listed, missing, sales)
        listed = [p for p in listed if any(o["n"] == asked for o, _ in p["waits"])] or listed
    else:
        listed = [p for p in parts if chosen(p["h"], p["code"])]
        if listed:
            groups = {s: count(p["n"] for p in listed if p["state"] == s) for s in _STATES}
            notes.append(text("sum", until=_show(until.isoformat()), **{s: groups[s] for s in ("late", "soon", "later", "none")}))
        else:
            notes.append(text("nothing"))
        if listed and sales:
            waiting = count(o["n"] for p in listed for o, _ in p["waits"])
            notes.append(text("nobody") if waiting == "0" else text("waiting", n=waiting))

    arrived = []
    if held := list(dict.fromkeys(p["n"] for p in listed if p["state"] == "confirm")):
        receipts, waiting = defaultdict(list), {(p["n"], p["code"].upper()) for p in listed if p["state"] == "confirm"}
        for rows in read("read_receipts", "PUVc", "OKFlag SerNr PONr Invalid TransDate", "0", "ArtCode") or []:
            head = rows[0]
            if head.get("Invalid") != "1" and any((head.get("PONr", ""), r.get("ArtCode", "").upper()) in waiting for r in rows):
                receipts[head["PONr"]].append(head["SerNr"])
                arrived.append((head.get("TransDate", ""), head["SerNr"]))
        notes.append(text("held", items="; ".join(n + (f" ({', '.join(receipts[n][:_NAMED])})" if receipts[n] else "")
                                                   for n in held[:_NAMED]) + (" …" if len(held) > _NAMED else "")))
    if unread:
        notes.append(text("who_unread", names=", ".join(unread)) if listed and sales is None else
                     say(language, "cmp.deliver.unread", names=", ".join(unread)))

    # Late first. Without a date: what a customer waits for, then the newest.
    listed.sort(key=lambda p: (_STATES.index(p["state"]), p["day"] if p["state"] != "none" else "", not p["waits"], -int(p["n"])))
    undated = [p for p in listed if p["state"] == "none"]
    if undated:
        notes.append(text("undated"))
        if words := list(dict.fromkeys(f"{p['n']}: {p['text']}" for p in undated if p["text"])):
            notes.append(text("words", items="; ".join(words[:_NAMED]) + (" …" if len(words) > _NAMED else "")))
        if not spec.keys() & set(_CODES):
            few = [p for p in undated if p["waits"]]
            few += [p for p in undated if not p["waits"]][:_NAMED]
            if len(few) < len(undated):
                listed = [p for p in listed if p["state"] != "none"] + few
                notes.append(text("undated_shown", shown=len({p["n"] for p in few}), n=len({p["n"] for p in undated})))
    if plain and not (asked or item or supplier):
        notes.append(text("plain", n=plain))
    if not asked and (drafts := [rows[0]["SerNr"] for rows in orders if rows[0].get("OKFlag") != "1"
                                 and any(chosen(rows[0], r.get("ArtCode", "")) for r in rows)]):
        notes.append(text("drafts", n=count(drafts)))
    if any(p["waits"] for p in listed):
        notes.append(text("basis"))

    def who(p):
        if sales is None:
            return say(language, "cmp.deliver.unchecked")
        names = [f"{o['n']} ({o['h'].get('Addr0') or o['h'].get('CustCode', '')}): {shown(q)}" for o, q in p["waits"]]
        return "; ".join(names[:_WAITERS]) + (" " + text("more", n=len(names) - _WAITERS) if len(names) > _WAITERS else "")

    main = sales.get("main", "") if sales else ""
    if not (asked or item or unread):           # with one item the table does not show the whole orders
        ready = _ready(read, confirmed, parts, cards, today, supplier)
        stock_place = main
        if not main and not all(place for _, place in ready):       # not read when no sales order is open
            stock_place = next((r.get("MainStock", "") for r in read("settings", "MainStockBlock", "MainStock", known=True) or []), "")
        reader.order_receipts = calls(ready, stock_place, language)
        late = {p["n"] for p in parts if p["day"] and p["day"] <= today.isoformat() and p["state"] != "confirm"} - {n for n, place in ready if place or stock_place}
        if reader.order_receipts and late:          # else the reader adds them to the call, and one of them refuses it
            reader.order_receipts["why"] += (
                " Also due, but not in the call, because this receipt needs a look first or is made in Excellent Books: "
                + ", ".join(sorted(late, key=int)[:_NAMED]) + (" …" if len(late) > _NAMED else "") + ". plan_goods_receipt says why for one order.")
        if arrived and (confirm := receipts_to_confirm.ready(reader, arrived, language, hr_gate, today)):
            if make := reader.order_receipts:       # both are ready: each call has its own words
                confirm = dict(why=f"There are two ready calls. 1. {make['why']} 2. {confirm['why']}", calls=make["calls"] + confirm["calls"])
            reader.order_receipts = confirm
            reader.receipt_orders = set(held)
    return title, [(p["n"], p["h"].get("Addr0") or p["h"].get("VECode", ""), p["code"], float(p["left"]), p["day"] or p["text"],
                    text(p["state"]), who(p), p["h"].get("TransDate", ""), p["h"].get("Location") or main) for p in listed], notes


def _one_order(text, language, shown, when, number, order, listed, missing, sales):
    """When do the goods of this sales order arrive? listed: every open purchase order row for the goods it misses."""
    if not order:
        return [text("order_unknown", order=number)]
    notes = []
    if order["stop"]:
        notes.append(text("order_stopped", order=number, why=say(language, "cmp.confirm." + order["stop"])))
    if order["answer"] == "confirm":
        notes.append(text("order_confirm", order=number, n=", ".join(sales["deliveries"].get(number, [])) or "?"))
    mine = [(p, q) for p in listed for o, q in p["waits"] if o["n"] == number]
    mine.sort(key=lambda pair: (pair[0]["code"], pair[0]["day"] or "9"))
    if mine:
        notes.append(text("order_waits", order=number, items="; ".join(
            text("from", item=p["code"], q=shown(q), n=p["n"], when=when(p)) for p, q in mine)))
        if order["answer"] != "stopped" and not any(n == number for n, _ in missing) and all(p["state"] in ("soon", "later") for p, _ in mine):
            notes.append(text("order_last", day=_show(max(p["day"] for p, _ in mine))))
    ordered = {p["code"].upper() for p in listed}
    for key, wanted in (("order_taken", True), ("order_missing", False)):
        if lack := [f"{code}: {shown(q)}" for (n, code), q in missing.items() if n == number and (code in ordered) == wanted]:
            notes.append(text(key, items=", ".join(lack)))
    if order["answer"] == "full" and not mine:
        notes.append(text("order_full", order=number))
    other = []
    for r in order["goods"]:
        code, warehouse = r["key"]
        have = sum(q for (c, w), q in sales["before"].items() if c == code and w != warehouse)
        if r["got"] < r["left"] and have > 0:
            other.append(f"{code}: {say(language, 'cmp.deliver.elsewhere', q=shown(have))}.")
    notes += dict.fromkeys(other)
    if order["unchecked"]:
        notes.append(say(language, "cmp.deliver.sum_unchecked", n=", ".join(dict.fromkeys(order["unchecked"]))))
    return notes
