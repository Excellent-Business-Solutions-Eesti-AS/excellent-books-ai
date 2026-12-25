"""What a planned goods receipt should warn about before the person approves it.

Rules: docs/research/2026-12-25-receipt-warnings-stock-settings-rules.md. Only lines for the preview: nothing here
refuses a plan or changes what is sent. A read that fails drops its line. Zero is printed when a field is asked by name.
"""
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal
from functools import wraps

from . import register_fields
from .confirm_check import later_records
from .preview_texts import message
from .year_check import _optional, _show, _valid

CARD_FIELDS = "SerNrf,InPrice,PriceFactor"
SUPPLIER_FIELDS = "blockedFlag,OnHoldFlag,VECurncyCode"
LATER_CAP = 1000
SAME_DAYS = 7


def _never_stops_the_plan(function):
    """A warning is a help. Whatever goes wrong in it, the person still gets the preview."""
    @wraps(function)
    def call(*args, **kwargs):
        try:
            return function(*args, **kwargs)
        except Exception:
            return []
    return call


def extra_fields(session, register, fields):
    """The card fields for the warnings, joined to the plan's own read. A Books that does not have one loses that line,
    not the plan."""
    try:
        have = register_fields.names(register_fields.declared(session, register, fetch=False) or {})
    except Exception:
        have = ()
    return "".join("," + f for f in fields.split(",") if not have or f in have)


def _number(value):
    return Decimal(str(value or 0).strip().replace(",", "."))


def _plain(value):
    text = format(value, "f")
    return text.rstrip("0").rstrip(".") if "." in text else text


def _codes(rows, cards, test):
    return list(dict.fromkeys(r["code"] for r in rows if test(cards.get(r["code"], {}))))


def _later(session, settings, codes, location, day):
    """The date rule of confirm-check, with one read for all items."""
    if settings.get("Chronology") not in ("1", "2"):
        return []
    records = _optional(session, "ItemHistVc", "TransDate ArtCode Location FileName TransNr StockAffectf Invalid",
                        period=(date.fromisoformat(day) + timedelta(days=1)).isoformat() + ":", first=LATER_CAP + 1)
    if records is None:
        return []

    def location_card(code):
        cards = _optional(session, "LocationVc", "Code IgnoreChronology", period=f"{code}:{code}")
        return None if cards is None else next((c for c in cards if c["Code"].casefold() == code.casefold()), {})

    stops = list(later_records(
        settings, [(code, location) for code in codes], day,
        lambda code: [r for r in records if not code or r.get("ArtCode", "").casefold() == code.casefold()], location_card))
    if not stops:
        return [message("receipt_later_unchecked")] if len(records) > LATER_CAP else []
    last = max((s[2] for s in stops), key=lambda r: r["TransDate"])
    document = {"register": last.get("FileName", ""), "number": last.get("TransNr", "")}
    # Only the items that this document stops: the line says nothing untrue about the others.
    items = [code or r.get("ArtCode", "") for code, _, r in stops
             if (r.get("FileName"), r.get("TransNr")) == (last.get("FileName"), last.get("TransNr"))]
    key = ("receipt_later_future" if last["TransDate"] > date.today().isoformat() else
           "receipt_later_many" if len(records) > LATER_CAP else "receipt_later")
    return [message(key, document=document, day=_show(last["TransDate"]), codes=items, location=last.get("Location", ""))]


@_never_stops_the_plan
def refusals(session, settings, supplier, cards, rows, location, day, order=None):
    """What Books will refuse when the receipt is confirmed. settings is None when it could not be read."""
    found = _later(session, settings or {}, [r["code"] for r in rows], location, day)
    if order and _valid(order.date) and day < order.date:
        found.append(message("receipt_before_order", day=_show(day), number=order.number, order_day=_show(order.date)))

    def kind(card):
        return card.get("ItemType") or "0"

    for key, codes in (
            ("receipt_closed", _codes(rows, cards, lambda c: c.get("Terminated") == "1")),
            ("receipt_structured", _codes(rows, cards, lambda c: kind(c) == "2")),
            ("receipt_not_stocked", _codes(rows, cards, lambda c: kind(c) in ("0", "3")))):
        if codes:
            found.append(message(key, codes=codes))
    if "1" in (supplier.get("blockedFlag"), supplier.get("OnHoldFlag")):
        found.append(message("receipt_supplier", supplier=supplier["Code"]))
    serial = _codes(rows, cards, lambda c: c.get("SerNrf") in ("1", "2"))
    if serial and settings is not None and settings.get("NoSerOnPU") != "1":
        found.append(message("receipt_serial", codes=serial))
    return found


@_never_stops_the_plan
def same_delivery(session, supplier, location, day, rows):
    """An earlier receipt with exactly these rows. One row proves nothing: a weekly delivery looks the same."""
    if len(rows) < 2:
        return []
    wanted = Counter((r["code"], _number(r["quantity"])) for r in rows)
    start = (date.fromisoformat(day) - timedelta(days=SAME_DAYS)).isoformat()
    for receipt in reversed(_optional(session, "PUVc", "TransDate SerNr VECode Location Invalid", lines="ArtCode Quant",
                                      period=f"{start}:{day}", record_cap=1000) or []):
        head = receipt[0]
        if (head.get("VECode") == supplier and head.get("Location") == location and head.get("Invalid") != "1"
                and Counter((r["ArtCode"], _number(r.get("Quant"))) for r in receipt if r.get("ArtCode")) == wanted):
            return [message("receipt_same", number=head["SerNr"], day=_show(head["TransDate"]))]
    return []


@_never_stops_the_plan
def open_orders(session, supplier, rows):
    """A receipt without a purchase order, though this supplier has one open for the same goods. One read, the newest first.
    Left is counted as the receipt itself counts it (Shipd1): goods on an unconfirmed receipt are not received again."""
    codes = {r["code"] for r in rows}
    found = [order[0]["SerNr"] for order in _optional(
        session, "POVc", "VECode SerNr OKFlag Closed Invalid", lines="ArtCode Quant Shipd1", period=f"{supplier}:{supplier}",
        filters={"filter.Closed": "0"}, record_cap=1000) or []
        if order[0].get("VECode") == supplier and order[0].get("OKFlag") == "1" and order[0].get("Closed") != "1"
        and order[0].get("Invalid") != "1"
        and any(r.get("ArtCode") in codes and _number(r.get("Quant")) > _number(r.get("Shipd1")) for r in order)]
    return [message("receipt_open_order", codes=sorted(found, key=int, reverse=True))] if found else []


def over_order(order, over):
    """over: (item, left, now) for each order row that gets more than is left."""
    return [message("receipt_over", number=order.number, items=[
        message("receipt_over_item", code=code, left=_plain(max(left, 0)), now=_plain(now)) for code, left, now in over])
    ] if over else []


@_never_stops_the_plan
def prices(session, supplier, cards, rows, order=None, given=(), *, cost_read=True):
    """given: (item, the person's price, the order's net price) for a receipt from a purchase order.
    cost_read: this Books has a cost price on the card. An empty one is not in the answer, so the card cannot tell."""
    def differ(key, item_key, found, **more):
        return [message(key, items=[message(item_key, code=code, price=_plain(price), cost=_plain(cost))
                                    for code, price, cost in dict.fromkeys(found)], **more)] if found else []

    stocked = [r for r in rows if cards.get(r["code"], {}).get("ItemType") == "1"]
    found = []
    if order:
        found += differ("receipt_price_order", "receipt_price_order_item", [
            (code, price, net) for code, price, net in given if price and abs(price - net) * 10 > net], number=order.number)
    else:
        far = []
        for row in stocked:
            card = cards[row["code"]]
            price, cost = _number(row["unit_price"]), _number(card.get("InPrice"))
            if (row["unit_price"] is not None and price > 0 and cost > 0 and (price > 2 * cost or 2 * price < cost)
                    and _number(card.get("PriceFactor")) in (0, 1)):
                far.append((row["code"], price, cost))
        if far and (currency := supplier.get("VECurncyCode")):      # a foreign price is no slip
            base = _optional(session, "BaseCurBlock", "BaseCur1")
            if not base or base[0].get("BaseCur1") != currency:
                far = []
        found += differ("receipt_price_card", "receipt_price_card_item", far)
        none = [r["code"] for r in stocked
                if cost_read and r["unit_price"] is None and not _number(cards[r["code"]].get("InPrice"))]
        if none:
            found.append(message("receipt_price_none", codes=list(dict.fromkeys(none))))
    zero = [r["code"] for r in stocked if r["unit_price"] is not None and not _number(r["unit_price"])]
    if zero:
        found.append(message("receipt_price_zero", codes=list(dict.fromkeys(zero))))
    return found


def future(settings, day, others):
    """Not when another line already says that Books refuses this date."""
    if day <= date.today().isoformat() or any(
            w["msg"].startswith(("year_", "receipt_later", "receipt_before_order")) and w["msg"] != "receipt_later_unchecked"
            for w in others):
        return []
    dated = settings and settings.get("Chronology") in ("1", "2")
    return [message("receipt_future_order" if dated else "receipt_future", day=_show(day))]
