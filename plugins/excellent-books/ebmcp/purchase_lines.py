"""What a planned purchase order will cost, and the payment terms the person did not give.

Measured: docs/2026-11-16-write-recipes.md section 5. Books puts the prices on the order itself, so nothing here is sent
as a price: the figures are for the person who approves. A figure is shown only where the rule was measured exactly.
"""
from collections import Counter
from decimal import ROUND_HALF_UP, Decimal

from . import money, receipt_warnings
from .preview_texts import message
from .receipt_warnings import _number, _plain

SECONDS = 5
ONE_BY_ONE = 30         # items; for more, the supplier's purchase items come in one read
CARD_FIELDS = "VEPayDeal,VECurncyCode,VERebCode"
_PURCHASE = "Location PurPrice CurncyCode PIFactor MinPOQty DefaultChoice"
_OTHER_SUM = ("reb", "disc", "factor", "vequant", "sum")     # with one of these on a row, quantity x price is not its sum


def supplier(session, header):
    """The supplier's card, marked "unread" when its terms, currency and discount are not known. Payment terms the person did not
    give come from it, as they do in the program."""
    from . import changes

    code = str(header.get("VECode") or "").strip()
    if not code:
        return {}, []
    more = receipt_warnings.extra_fields(session, "CUVc", CARD_FIELDS)
    card = changes._read_card(session, "CUVc", code, "Code,Name" + more)
    if card == {} and not str(header.get("PayDeal") or "").strip():     # else the missing terms would be named as the fault
        raise changes.ChangeError("There is no contact card with the code %s. Find the supplier's code with find_records(register=\"CUVc\"). "
                                  "Nothing was planned." % code)
    if card is None:
        card = {**(more and changes._read_card(session, "CUVc", code) or {}), "unread": "1"}
    if card.get("Code"):
        header["VECode"] = card["Code"]         # in the letters of the card
    terms, given = str(card.get("VEPayDeal") or "").strip(), str(header.get("PayDeal") or "").strip()
    if not given and "unread" in card:
        raise changes.ChangeError("I could not read the card of supplier %s, so I do not know the payment terms. Give PayDeal and plan "
                                  "again: the plan then goes on without the card. Nothing was planned." % code)
    if given or not terms:
        return card, []
    header["PayDeal"] = terms
    return card, [message("purchase_terms", terms=terms)]


def _purchase_items(books, supplier_code, codes):
    """The purchase items of these items, or None when they could not be read."""
    from . import comparisons as cmp

    if len(codes) > ONE_BY_ONE:
        return books.keyed("PIVc", "VECode ItemCode " + _PURCHASE, supplier_code)
    found = []
    for code in codes:
        rows = [] if cmp._ODD_CODE.search(code) else books.keyed("PIVc", "ItemCode VECode " + _PURCHASE, code)
        if rows is None:
            return None
        found += rows
    return found


def _cards(books, codes):
    from . import comparisons as cmp

    rows = cmp._cards(books.reader, "INVc", ["Code", "InPrice", "PriceFactor"], codes, "en")
    return {r["Code"]: r for r in rows} if isinstance(rows, list) else {}


@receipt_warnings._never_stops_the_plan
def show(session, preview, header, lines, card, cards):
    """Puts the expected prices and the total into the preview. Returns the warnings."""
    from . import customer_lines

    code, place = str(header.get("VECode") or "").strip(), str(header.get("Location") or "").strip().casefold()
    items = [line for line in lines if line.get("ArtCode")]
    codes = list(dict.fromkeys(line["ArtCode"] for line in items))
    if not codes or not code or ":" in code:
        return []
    asked = any(not line.get("Price") for line in items)
    rows_total = preview.pop("rows_total", None)        # comes back when quantity x price is what Books saves
    books = customer_lines._Books(session, SECONDS)
    found = _purchase_items(books, code, codes)
    if found is None:
        return [message("purchase_unread" if asked else "purchase_unchecked")]
    if len(codes) > ONE_BY_ONE:
        cards = _cards(books, codes)
    base = (books.kept("base", lambda: books.read("BaseCurBlock", "BaseCur1")) or [{}])[0].get("BaseCur1", "")
    currency = header.get("CurncyCode") or card.get("VECurncyCode") or base

    def rows_for(item, own):
        """The purchase item of the order's warehouse first, then the one for every warehouse."""
        rows = [r for r in found if r.get("ItemCode", "").casefold() == item.casefold()
                and (r.get("VECode", "").casefold() == code.casefold()) == own
                and r.get("Location", "").casefold() in (place, "")]
        return sorted(rows, key=lambda r: not r.get("Location"))

    cost_read = bool(receipt_warnings.extra_fields(session, "INVc", "InPrice"))
    prices, none, later, total, complete, by_unit = {}, [], [], Decimal(0), bool(card), False
    for line in lines:
        item, given = line.get("ArtCode"), line.get("Price")
        if any(word in key.casefold() for key in line for word in _OTHER_SUM):
            complete, by_unit = False, True
            continue
        if not item:                        # a text row, or a cost without an item
            complete &= not given or bool(line.get("Quant"))
            total += _sum(line.get("Quant"), given)
            continue
        own = next(iter(rows_for(item, True)), None)
        stock = cards.get(item)
        if not stock or not (given or own or cost_read):
            complete = False                # an unknown item has its own warning
            continue
        price = given or (own.get("PurPrice") if own else stock.get("InPrice"))
        if not given and not _number(price):
            none.append(item)
            continue
        same = given or (own and own.get("CurncyCode") or base) == currency
        units = _number(own and own.get("PIFactor")) in (0, 1) and _number(stock.get("PriceFactor")) in (0, 1)
        if not same or not units:
            complete, by_unit = False, by_unit or not units
            if not given:
                later.append(item)
            continue
        if not line.get("Quant"):
            complete = False
            continue
        worth = _sum(line["Quant"], price)
        total += worth
        if not given:
            prices[str(line["line"])] = " ".join(filter(None, (
                f"{_plain(_number(line['Quant']))} x {money.pad(price)} = {worth}", currency)))

    warnings = []
    hidden = card.get("VERebCode") or card.get("unread")
    if hidden:                              # a discount matrix changes the price of every row
        prices, later, complete = {}, [], False
        if card.get("unread"):
            warnings.append(message("purchase_unchecked"))
        elif asked:
            warnings.append(message("purchase_discount", matrix=card["VERebCode"]))
    if none:
        warnings.append(message("purchase_price_none", codes=list(dict.fromkeys(none))))
    if later:
        warnings.append(message("purchase_price_later", codes=list(dict.fromkeys(later))))
    elsewhere = [message("purchase_place_item", code=item, place=r["Location"]) for item in codes if not rows_for(item, True)
                 for r in found if r.get("ItemCode", "").casefold() == item.casefold()
                 and r.get("VECode", "").casefold() == code.casefold() and r.get("Location")]
    if elsewhere and asked:
        warnings.append(message("purchase_place", items=elsewhere))
    warnings += _limits(items, codes, rows_for)
    if rows_total and not by_unit and not hidden:
        preview["rows_total"] = rows_total
    if complete and prices:
        preview["expected_total"] = f"{total} {currency}".strip()
    if prices:
        preview["expected_prices"] = prices
        preview["price_note"] = message("purchase_prices")
    return warnings


def _sum(quantity, price):
    return (_number(quantity) * _number(price)).quantize(Decimal("0.01"), ROUND_HALF_UP)


def _limits(items, codes, rows_for):
    """Books saves these rows all the same: an order under the minimum, and goods another supplier usually sends."""
    ordered, few, other = Counter(), [], []
    for line in items:
        ordered[line["ArtCode"]] += _number(line.get("Quant"))
    for item in codes:
        own = rows_for(item, True)
        least = _number(own[0].get("MinPOQty")) if own else 0
        if 0 < ordered[item] < least:
            few.append(message("purchase_minimum_item", code=item, quantity=_plain(ordered[item]), minimum=_plain(least)))
        usual = [r["VECode"] for r in rows_for(item, False) if r.get("DefaultChoice") == "1" and r.get("VECode")]
        if usual and not any(r.get("DefaultChoice") == "1" for r in own):
            other.append(message("purchase_other_item", code=item, supplier=usual[0]))
    return [message(key, items=rows) for key, rows in (("purchase_minimum", few), ("purchase_other", other)) if rows]
