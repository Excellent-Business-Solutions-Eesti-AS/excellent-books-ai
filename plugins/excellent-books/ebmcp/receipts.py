"""Taking goods into stock — a Goods Receipt (`PUVc`), created already OK'd.

This is the first thing this server writes, and the rules below are not style choices. Each one
is a create that failed on `pkorea:4455` on 2026-09-16, or — worse — one that succeeded while
telling us it had failed. The design is in
`docs/superpowers/specs/2026-09-16-goods-receipt-write-design.md`.

**The reply body is a running commentary, not a verdict.** The ERP applies `set_field.`
parameters in the order they arrive and emits a message for each intermediate invalid state, so
a create can come back carrying `May not be blank`, `This item code is not registered` and
`error code=1058 field='Location'` and still have produced a correct record that moved stock by
exactly the quantity sent. That is measured, not theorised. Nothing in this module reads success
out of a response body; `execute_receipt` finds the correlated receipt and checks its lines.
`ItemStatusVc` before and after is supporting evidence only.

**`POST /<register>/<SerNr>` does not update that record — it creates another one.** Measured:
posting `OKFlag=1` to `/PUVc/544118975` created `544118976`, an empty OK'd receipt that is still
on the demo database. So the receipt is built complete and created OK'd in a single call.

**`PATCH` is the update verb** (Kaupo's suggestion, verified 2026-09-16): `PATCH /INVc/9906` with
`set_field.Name` renamed that record in place — 161 items before and 161 after, the reply's own
`url` still `/api/1/INVc/9906`. An earlier version of this docstring said there was no way to
update, which was wrong; only POST had been tried. Nothing in this module uses PATCH yet, because
a goods receipt is created complete and correcting a posted one is a business decision rather
than a field edit, but it exists and it is how a mistake gets repaired.

**`PONr=0` is mandatory without a purchase order.** Omitted, or sent as `-1` the way `PUVcRecordDuplicate` does
internally, the create is refused with `Erroneous date. Check Order Date.`
(`error code=20855 field='PONr'`). The refusal names a date and the cause is a
purchase-order number, which is the sort of thing that costs an afternoon if it is not written
down.

**Field order is significant**, because the ERP validates after each parameter rather than at
the end. A field a calculation depends on must be sent before the field that triggers the
calculation. That is the same mechanism that makes a `VIVc` create fatal: there the due-date
calculation runs when `InvDate` is applied, and whenever it succeeds the process dies.
"""
from __future__ import annotations

import datetime
import functools
import hashlib
import json
import re
import secrets
import threading
import time
import urllib.parse
import weakref
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Callable, Optional

from . import (approval, approvals, audit, changes, contacts, control, dates, documents, erp, preview_texts, privacy, receipt_warnings,
               unfinished_write, write_outcome, year_check)
from .erp import FORM_CONTENT_TYPE, reply_problems
from .money import total as money_total

# A spreadsheet longer than this is a bulk import, not a conversation. Refused, never truncated:
# a silently shortened goods receipt is a stock discrepancy nobody goes looking for.
MAX_LINES = 200
LOCATION_REQUIRED = "Give the stock location for this receipt. Find the code with find_records on LocationVc."
MAX_BATCH = 50
# What `plan_items` may set on a new item, as (preview key, INVc field, length). The lengths are
# the register definition's (Code M4Code 20, Name M4Str 100, Unittext M4Str 10, Group M4Code 5,
# BarCode M4Code 20, AlternativeCode M4Str 40; checked 2026-11-17). REST stores an over-length string whole (PUVc `Comment`, measured
# 2026-11-17), so the plan refuses one by name instead of letting the window cut it later
# (Task 8 review S4). `vendor_item_code` lands in AlternativeCode and is often a product name.
# One table with the generic path (changes.FIELD_LIMITS, Sol re-check 2026-11-17 MUST 6).
ITEM_FIELD_LIMITS = tuple((key, field, changes.FIELD_LIMITS["invc"][field]) for key, field in (
    ("code", "Code"), ("name", "Name"), ("unit", "Unittext"), ("group", "Group"),
    ("barcode", "BarCode"), ("alternative_code", "AlternativeCode")))
# A blank unit or group is not sent; the approval page says who fills it (Task 8 review L4).
SET_BY_BOOKS = "set by Excellent Books"

# `Comment` and `EXCVEInvoiceNr` are 60 characters in the register dictionary (M4Str 60).
# Measured 2026-11-17 on pkorea:4455 (1370): REST stored 70, 100 and 300 characters whole in
# both, neither cut nor refused (docs/erp-register-access.md). The limit is kept anyway (review
# 2026-11-17 M2): the window shows 60, a receipt saved again in Books may keep only that, and
# the correlation mark must survive it. The mark also goes FIRST in the comment.
TEXT_LIMIT = 60
# The mark that finds the receipt again after the POST when there is no supplier invoice number.
# A Books user sees it in the receipt's Comment, so it is plain: "AI-" and 8 hex characters.
TOKEN_PREFIX = "AI-"
# How far back the plan looks for an earlier receipt with the same supplier invoice number. One
# indexed TransDate read of four header fields: 678 receipts in 0.13 s on the demo.
DUPLICATE_DAYS = 365
DESKTOP_UNVERIFIED_NOTE = ("Excellent Books did not fully confirm this receipt. It may have been "
                           "posted: do not post or plan this delivery again. Check the receipt in "
                           "Excellent Books. Stock is supporting evidence only.")
UNVERIFIED_NOTE = (DESKTOP_UNVERIFIED_NOTE.removesuffix(".") + "; erp_messages are progress "
                   "messages, not a verdict.")
_ISO_DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# Registers this module touches. Named so the privacy gate has something to check against.
REGISTERS = ("PUVc", "INVc", "ItemStatusVc", "POVc", "BaseCurBlock")

# ItemStatusVc carries one row per location PLUS a total row whose Location is this literal.
# Summing every row double-counts; measured 38.00 for the total against P1 1.00 and PL 37.00.
TOTAL_ROW = ";;;"


def _mode() -> str:
    from . import config
    try:
        return config.mode()
    except config.ConfigError:
        return "local"


class PlanError(Exception):
    """A refusal the customer should see. Never repeats the ERP's own wording."""


class PlanReadFailed(PlanError):
    """Books could not be read for the preview: not the caller's mistake, and its text can carry
    Books' own diagnostics (hosted answers it without them)."""


class InvalidBatch(PlanError):
    """The batch itself is wrong: empty, or over the limit (hosted: `invalid_arguments`)."""


def _check_lines(lines) -> None:
    """A goods receipt's batch itself, asked before any read or match (Sol re-check of a90dac7):
    an empty or oversized delivery is the caller's argument mistake, not a missing contact or
    item."""
    if not lines:
        raise InvalidBatch("A goods receipt with no lines would take nothing into stock.")
    if len(lines) > MAX_LINES:
        raise InvalidBatch("%d lines is more than this tool will post in one document (limit %d). "
                           "Split the delivery." % (len(lines), MAX_LINES))


class NoMatch(PlanError):
    """Nothing in the register answers to this. It may be something that should be created."""


def _records(response, register: str, what: str, lines: bool = False) -> list:
    """The records of a read, or PlanError: an HTTP error or an HTTP 200 error body is never an
    empty register, a free code or zero stock (write_outcome.checked_records)."""
    try:
        return write_outcome.checked_records(response, register, lines=lines)
    except write_outcome.ReadFailed as exc:
        raise PlanReadFailed("%s could not be read (%s)." % (what, exc)) from None


class Ambiguous(PlanError):
    """Several records answer to this — so the thing almost certainly already exists.

    Kept separate from NoMatch on purpose: an ambiguous line must never become a NEW item.
    That is how a catalogue grows a second copy of a product it already sells.
    """


def check_register(register: str) -> None:
    """The secret-register gate (privacy.is_blocked), on the write path as well as the read
    paths.

    The standing rule is that a new register-reading tool adds this check and that there is no
    second net. A tool that WRITES has the same obligation and a worse failure mode.
    """
    if privacy.is_blocked(register):
        raise PlanError(privacy.refusal(register)["why"])


def _clean(value) -> str:
    return str(value or "").strip()


def _is_closed(item) -> bool:
    """`Terminated` is what the item card's Closed tick writes.

    A closed item still MATCHES (Kaupo, 2026-09-16: "match them, but say so"). Hiding it would
    make a line naming a genuinely closed product look like a new product and invite a
    duplicate — which is the mess this rule exists because of. So it resolves, and the preview
    says so; the person decides whether receiving stock against a closed item is what they meant.
    """
    return _clean(item.get("Terminated")) == "1"


def resolve_item(items: list, token, *, code_only=False) -> dict:
    """One spreadsheet cell to exactly one item, or a refusal that names the problem.

    Order is Books `Code`, then `BarCode`, then `AlternativeCode` / `EUCodex`, then `Name`
    (Kaupo, 2026-09-16: "when Books item codes are not provided, mostly code lookup does EAN or
    Barcodes, or in rare cases name lookup"). Only one of the three sample items carries a
    barcode at all, so a real spreadsheet resolves on a mixture of these, and the lines that do
    not resolve have to be visible rather than dropped.

    Zero matches and several matches are both refusals. A resolver that guesses turns a typo
    into stock that was never delivered.
    """
    needle = _clean(token)
    if not needle:
        raise PlanError("A line has no item reference at all.")
    folded = needle.casefold()

    fields = (("Code", "code"), ("BarCode", "barcode"),
              ("AlternativeCode", "alternative_code"), ("EUCodex", "eu_code"))
    for field, label in fields[:1] if code_only else fields:
        hits = [it for it in items if _clean(it.get(field)) == needle]
        if code_only and not hits:
            hits = [it for it in items if _clean(it.get(field)).casefold() == folded]
        if len(hits) == 1:
            return {"code": _clean(hits[0].get("Code")), "name": _clean(hits[0].get("Name")),
                    "matched_on": label, "closed": _is_closed(hits[0])}
        if len(hits) > 1:
            raise Ambiguous("%r matches %d items by %s: %s. Give the Books item code."
                            % (needle, len(hits), label,
                               ", ".join(_clean(h.get("Code")) for h in hits)))

    if code_only:
        raise PlanError("This company has more than 20,000 items, so an item is found by its code "
                        f"only. Not found: {needle}. Find the code with find_records on INVc.")
    hits = [it for it in items if _clean(it.get("Code")).casefold() == folded]
    if len(hits) == 1:                          # the code in other letters: Books finds it too
        return {"code": _clean(hits[0].get("Code")), "name": _clean(hits[0].get("Name")),
                "matched_on": "code", "closed": _is_closed(hits[0])}
    if len(hits) > 1:
        raise Ambiguous("%r matches %d items by code: %s. Give the Books item code."
                        % (needle, len(hits), ", ".join(_clean(h.get("Code")) for h in hits)))
    hits = [it for it in items if _clean(it.get("Name")).casefold() == folded]
    if len(hits) == 1:
        return {"code": _clean(hits[0].get("Code")), "name": _clean(hits[0].get("Name")),
                "matched_on": "name", "closed": _is_closed(hits[0])}
    if len(hits) > 1:
        raise Ambiguous("%r matches %d items by name: %s. Give the Books item code."
                        % (needle, len(hits), ", ".join(_clean(h.get("Code")) for h in hits)))
    raise NoMatch("%r matches no item by code, barcode, alternative code or name." % needle)


@dataclass(frozen=True)
class _OrderRow:
    index: int
    item: str
    ordered: Decimal
    received: Decimal
    price: Decimal
    total: Optional[Decimal]
    discount: str
    supplier_unit: bool = False
    waiting: Decimal = Decimal(0)       # of received: on receipts that nobody confirmed

    @property
    def left(self):
        return self.ordered - self.received


@dataclass(frozen=True)
class _PurchaseOrder:
    number: str
    vendor: str
    currency: str
    includes_vat: bool
    rows: tuple[_OrderRow, ...]
    digest: str
    date: str = ""
    place: str = ""


def _order_amount(value, field):
    # Keep balance arithmetic exact in the default Decimal context, even for 200 input lines.
    number = _decimal(value)
    if number is None or number < 0 or number.adjusted() > 15 or number.as_tuple().exponent < -10:
        raise PlanError(f"Cannot verify {field} for this purchase order. Check it in Excellent Books.")
    return number


def _supplier_unit(quantity, extra):
    """The order row is priced or counted in the supplier's own unit: what the price is per is unmeasured."""
    return (any(_decimal(extra[f] or "1") not in (0, 1) for f in ("PriceFactor", "PIFactor"))
            or bool(extra["VEQuant"]) and _decimal(extra["VEQuant"]) != _decimal(quantity))


def _order_fields(element, fields):
    result = {}
    for field in fields:
        nodes = element.findall(field)
        if len(nodes) > 1 or (nodes and len(nodes[0])):
            raise PlanError(f"Could not verify {field} for this purchase order.")
        result[field] = element.findtext(field, "").strip()
    return result


def _read_order(session, number):
    """Keep Books' original row numbers, including gaps left by comments or completed rows."""
    if not isinstance(number, str) or not re.fullmatch("[1-9][0-9]*", number):
        raise PlanError("Give a positive purchase order number.")
    if not documents._link_allowed("POVc"):
        raise PlanError("Cannot read purchase orders in this company.")
    reply = session.rest_get("/POVc/" + number, timeout=TIMEOUT)
    if reply.status == 404:
        raise PlanError(f"Purchase order {number} was not found.")
    root = erp.link_data(reply, session.cfg.company)
    records = root.findall(".//POVc")
    if len(records) != 1 or root.get("register", "POVc") != "POVc":
        raise PlanError(f"Could not find a unique purchase order {number}.")
    record, = records
    header = _order_fields(record, ("SerNr", "OKFlag", "Closed", "Invalid", "VECode", "CurncyCode", "InclVAT"))
    if header["SerNr"] != number:
        raise PlanError(f"Could not verify purchase order {number}.")
    if header["OKFlag"] != "1":
        raise PlanError(f"Purchase order {number} is not confirmed.")
    if header["Closed"] not in ("", "0") or header["Invalid"] not in ("", "0"):
        raise PlanError(f"Purchase order {number} is closed or invalid.")
    if not header["VECode"]:
        raise PlanError(f"Purchase order {number} has no supplier.")
    rows, seen = [], set()
    for element in record.findall("rows/row"):
        key = element.get("rownumber", "")
        if not re.fullmatch("0|[1-9][0-9]*", key) or key in seen:
            raise PlanError(f"Cannot identify the rows of purchase order {number}.")
        seen.add(key)
        row = _order_fields(element, ("ArtCode", "Quant", "Shipd1", "Price", "vRebate", "Sum"))
        extra = _order_fields(element, ("VEQuant", "PriceFactor", "PIFactor"))
        # Books leaves a zero out: no Shipd1 before the first receipt, no Price on a free row.
        row.update({field: "0" for field in ("Quant", "Shipd1", "Price") if element.find(field) is None})
        if element.find("Sum") is None and (rebate := _decimal(row["vRebate"])):
            # A zero total is left out. Any other missing total follows from the discount.
            row["Sum"] = str(_cents((_decimal(row["Quant"]) or 0) * (_decimal(row["Price"]) or 0)
                                    * (100 - rebate) / 100))
        if not row["ArtCode"]:
            if row["Quant"] and _decimal(row["Quant"]) != 0:
                raise PlanError(f"Purchase order {number} has a quantity without an item.")
            continue
        rows.append(_OrderRow(int(key), row["ArtCode"], _order_amount(row["Quant"], "Quant"),
                              _order_amount(row["Shipd1"], "Shipd1"), _order_amount(row["Price"], "Price"),
                              _decimal(row["Sum"]), row["vRebate"],
                              _supplier_unit(row["Quant"], extra),
                              _order_amount(row["Shipd1"], "Shipd1") - (_decimal(element.findtext("Shipd2")) or 0)))
    # Bind the whole source to approval, including rows omitted from a partial delivery.
    fragments = erp._elements(reply.body, "POVc")
    if len(fragments) != 1:
        raise PlanError(f"Cannot verify purchase order {number}.")
    return _PurchaseOrder(number, header["VECode"], header["CurncyCode"],
                          _decimal(header["InclVAT"] or "0") != 0, tuple(rows),
                          changes.fingerprint(header, {}, fragments[0]), _clean(record.findtext("TransDate")),
                          _clean(record.findtext("Location")))


def _check_currency(session, currency):
    if not currency:
        return
    check_register("BaseCurBlock")
    if control.register_refusal("BaseCurBlock"):
        raise PlanError("Cannot verify the company's base currency.")
    reply = session.rest_get("/BaseCurBlock", timeout=TIMEOUT)
    blocks = erp.link_data(reply, session.cfg.company).findall(".//BaseCurBlock")
    if len(blocks) != 1 or _order_fields(blocks[0], ("BaseCur1",))["BaseCur1"] != currency:
        raise PlanError(f"Order currency {currency} is foreign or could not be verified as the base "
                        "currency. Make this receipt in Excellent Books.")


def _nothing_left(session, number):
    if not documents._link_allowed("PUVc"):
        raise PlanError("Cannot read the existing receipts for this order.")
    # The document preview's link limit would omit later partial deliveries.
    span = f"{number}:{number}"
    reply = session.rest_get("/PUVc", sort="PONr", range=span, fields="SerNr,PONr", timeout=TIMEOUT)
    root = erp.link_data(reply, session.cfg.company)
    if (root.get("register", "PUVc") != "PUVc" or root.get("sort", "PONr") != "PONr"
            or root.get("range", span) not in (number, span)):
        raise PlanError("Could not verify the receipts for this purchase order.")
    numbers = []
    for record in root.findall(".//PUVc"):
        fields = _order_fields(record, ("SerNr", "PONr"))
        if (documents._number_key(fields["PONr"]) != number
                or not re.fullmatch("[1-9][0-9]*", fields["SerNr"])):
            raise PlanError("Could not verify the receipts for this purchase order.")
        numbers.append(fields["SerNr"])
    existing = ", ".join(numbers) or "none found"
    raise PlanError(f"Nothing left to receive on purchase order {number}. Existing receipts: {existing}.")


def _main_warehouse(session):
    """Where Books puts goods without a warehouse. "" when it cannot be read: build_body then asks for one."""
    block = year_check._optional(session, "MainStockBlock", "MainStock", known_only=True) or [{}]
    return block[0].get("MainStock", "")


def _off_order(item, number):
    raise PlanError(f"Item {item} is not on purchase order {number}. Use a separate receipt.")


def _cents(amount):
    return amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def _match_order(order, resolved, automatic, may_exceed):
    """Count repeated requests against the same balance. Never trust a caller's row index.

    More than is left is refused unless the company's own setting lets Books accept it (may_exceed()).
    Returns for the preview: the rows with more than is left, and the prices the person gave."""
    taken, over, given = {}, {}, []
    for i, line in enumerate(resolved):
        code, price = line["code"], line["unit_price"]
        if automatic is not None:
            row = automatic[i]
            if row.item.casefold() != code.casefold():          # Books can write the code in other letters than its card
                raise PlanError(f"Could not verify item code {row.item} on the purchase order.")
        else:
            matches = [r for r in order.rows if r.item == code]
            if not matches:
                _off_order(code, order.number)
            if len(matches) > 1:
                # A price names the row, also a finished one: it never moves to another row.
                matches = [r for r in matches if r.price == _decimal(price)] or matches
                matches = [r for r in matches if r.left > 0] or matches[:1]
                if len(matches) != 1:
                    raise Ambiguous(f"Item {code} occurs more than once. Give the unit price that "
                                    "identifies one order row, or receive it in Excellent Books.")
            row, = matches
        if order.includes_vat:
            raise PlanError("The prices on this order include VAT. "
                            "Create the receipt from the order in Excellent Books.")
        if row.supplier_unit:
            raise PlanError(f"Item {code} on purchase order {order.number} has the supplier's own unit or a "
                            "price factor. Receive it in Excellent Books, so that the cost is right.")
        quantity = _order_amount(line["quantity"], "quantity")
        if quantity <= 0:
            raise PlanError("A delivery quantity must be positive.")
        taken[row.index] = taken.get(row.index, Decimal(0)) + quantity
        if taken[row.index] > row.left:
            if not may_exceed():
                raise PlanError(f"Item {code}: ordered {row.ordered:f}, received {row.received:f}, "
                                f"left {max(0, row.left):f}. Requested {taken[row.index]:f}.")
            over[row.index] = (code, row.left, taken[row.index])
        line["order"] = dict(order_row=row.index, ordered=format(row.ordered, "f"),
                             received=format(row.received, "f"), order_price=format(row.price, "f"),
                             left_after=format(max(row.left - taken[row.index], Decimal(0)), "f"))
        discounted = _decimal(row.discount)
        if price is not None:
            net = row.price if row.total is None or not row.ordered else row.total / row.ordered
            given.append((code, _order_amount(price, "unit price"), net.quantize(Decimal("0.0001"))))
        elif row.ordered and row.total is not None and (
                _cents(row.total) != _cents(row.ordered * row.price) or (discounted and not row.total)):
            # Sum covers the whole order row, even when only part of it arrives today.
            unit = row.total / row.ordered
            for places in range(2, 11):
                net = unit.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
                if _cents(row.ordered * net) == _cents(row.total):
                    break
            line["unit_price"] = format(net, "f")
            line["order"]["order_sum"] = format(row.total, "f")
            if discounted:
                line["order"]["order_discount"] = f"{row.discount} %"
        else:
            line["unit_price"] = format(row.price, "f")
    return list(over.values()), given


def build_body(vendor: str, location: str, trans_date: str, lines: list,
               comment: str = "", ok: bool = True,
               supplier_invoice_nr: str = "", *, order: _PurchaseOrder | None = None) -> bytes:
    """The urlencoded body, in the order the ERP needs to read it.

    `quote_via=quote` is not decoration: `urlencode` writes a space as `+` by default and the
    ERP stores that `+` literally — a comment sent as "MCP write probe" came back as
    `MCP+write+probe` and is still on the demo database saying so.

    `stp` is never emitted. The ERP sets it (observed on read-back) and it is not the caller's.
    """
    _check_lines(lines)
    if not _clean(vendor):
        raise PlanError("A goods receipt needs the vendor it came from.")
    if not _clean(location):
        raise PlanError(LOCATION_REQUIRED)

    fields = [("set_field.PONr", order.number if order else "0"),
              ("set_field.TransDate", _clean(trans_date)),
              ("set_field.VECode", _clean(vendor)),
              ("set_field.Location", _clean(location))]
    if order:
        fields.append(("set_field.CurncyCode", order.currency))
    if _clean(comment):
        fields.append(("set_field.Comment", _clean(comment)))
    if _clean(supplier_invoice_nr):
        fields.append(("set_field.EXCVEInvoiceNr", _clean(supplier_invoice_nr)))

    for index, line in enumerate(lines):
        quantity = line.get("quantity")
        numeric = _decimal(quantity)
        if numeric is None:
            raise PlanError("Line %d has a quantity that is not a number: %r"
                            % (index + 1, quantity))
        if numeric <= 0:
            raise PlanError("Line %d has quantity %s. A goods receipt takes goods IN; use a "
                            "return for goods going out." % (index + 1, quantity))
        price = line.get("unit_price")
        has_price = price is not None and str(price).strip() != ""
        unit_price = _decimal(price) if has_price else None
        if has_price and (unit_price is None or unit_price < 0):
            raise PlanError("Line %d has a unit price that is not a price: %r. Give a number, "
                            "0 or more, or leave it out for Excellent Books to set."
                            % (index + 1, price))
        if order:
            fields.append(("set_row_field.%d.OrdRow" % index, str(line["order"]["order_row"])))
        fields.append(("set_row_field.%d.ArtCode" % index, _clean(line.get("code"))))
        # A decimal point on the wire, whatever the spreadsheet used ("1,5" -> "1.5").
        fields.append(("set_row_field.%d.Quant" % index, format(numeric, "f")))
        # The row does not inherit the header location: a row read back after a create that
        # omitted it carried an empty Location.
        fields.append(("set_row_field.%d.Location" % index, _clean(location)))
        if unit_price is not None:
            fields.append(("set_row_field.%d.UPrice" % index, format(unit_price, "f")))
        if _clean(line.get("vendor_item_code")):
            fields.append(("set_row_field.%d.VEItemCode" % index,
                           _clean(line.get("vendor_item_code"))))

    # Last, deliberately: everything the posting depends on is in place by the time it is set.
    if ok:
        fields.append(("set_field.OKFlag", "1"))

    # Every value, not only the comment: the page shows a zero-width space (U+200B) as nothing
    # (Sol re-check of dcd94b9, medium: VEItemCode went out unchecked). Runs at plan; post sends
    # the approved bytes unchanged.
    for name, value in fields:
        if changes.has_control(value):
            raise PlanError(changes.CONTROL_REFUSAL % name.rsplit(".", 1)[-1])
    return urllib.parse.urlencode(fields, quote_via=urllib.parse.quote).encode("ascii")


def _decimal(value) -> Optional[Decimal]:
    """A finite number from a cell, decimal comma or point; None when it is not one."""
    if value is None or isinstance(value, bool):
        return None
    try:
        number = Decimal(str(value).strip().replace(",", "."))
    except InvalidOperation:
        return None
    return number if number.is_finite() else None


def _number(value) -> float:
    text = _clean(value).replace(" ", "").replace(",", ".")
    try:
        return float(text)
    except ValueError:
        return 0.0


def stock_delta(before: dict, after: dict, expected: Optional[dict] = None) -> dict:
    """What actually moved, per item and per location.

    The delta is evidence, including concurrent movements; the correlated receipt decides
    whether this write was verified.
    """
    by_item = {}
    moved = False
    for code in sorted(set(before) | set(after)):
        was, now = before.get(code, {}), after.get(code, {})
        locations = {}
        for location in sorted(set(was) | set(now)):
            if location == TOTAL_ROW:
                continue
            change = _number(now.get(location)) - _number(was.get(location))
            if change:
                locations[location] = change
        total = _number(now.get(TOTAL_ROW)) - _number(was.get(TOTAL_ROW))
        if total or locations:
            moved = True
        by_item[code] = {"total": total, "by_location": locations,
                         "before_total": _number(was.get(TOTAL_ROW)),
                         "after_total": _number(now.get(TOTAL_ROW))}

    result = {"moved": moved, "by_item": by_item, "warning": ""}
    if not moved:
        result["warning"] = ("Stock did NOT change. The document may exist without having "
                             "posted; read it back in Books before sending the goods on.")
    if expected is not None:
        mismatches = {}
        for code, quantity in expected.items():
            measured = by_item.get(code, {}).get("total", 0.0)
            if abs(measured - _number(quantity)) > 1e-6:
                mismatches[code] = {"expected": _number(quantity), "measured": measured}
        result["matches_expected"] = not mismatches
        if mismatches:
            result["mismatches"] = mismatches
            result["warning"] = ("Stock moved by a different amount than this receipt asked "
                                 "for. Check the document in Books before acting on it.")
    return result


# The approval check compares exactly these fields. The preview's warnings read more (receipt_warnings): the card's cost
# price changes with every receipt of the item, so another receipt must not cancel this approval.
ITEM_FIELDS = "Code,Name,BarCode,AlternativeCode,EUCodex,ItemType,Terminated"
# The reference demo answers the trimmed item list in 0.10 s for 121 items / 27 kB. A real
# catalogue is bigger; past this the resolver stops being the cheap thing it is here and the
# caller is told to give Books item codes instead of guessing from a spreadsheet.
SHORT_READS = 10          # a short read takes about 0.1 s, the whole list seconds
MAX_ITEMS = 20000
# Every register read carries one, for the reason the read path already documents: a `sort` on
# a field a register carries but is not indexed on does not fail, it hangs.
TIMEOUT = 60.0


def fetch_items(session, timeout: float = TIMEOUT, fields: str = ITEM_FIELDS) -> list | None:
    """The item list, or None if the extra row shows we need indexed reads.

    **No `range`, deliberately, and this is not a style choice.** Measured 2026-09-16 over three
    repeats of each read on `pkorea:4455`:

        range=0:zzzzzzzz   ->  157, 121, 157 items   NON-DETERMINISTIC
        range=0:\\uffff     ->  157, 157, 157 items   stable, still short
        no range           ->  158, 158, 158 items   correct

    The same call returned a different record count on repeated identical requests, and every
    ranged read dropped items — the codes on this database include non-ASCII (`SÕIDUREM_50`),
    which sorts past `z`. A resolver reading a short list refuses a line for an item that
    exists, which is the one failure this tool must not have, so the whole register is read.
    `sort` without `range` is fine; it is `range` without `sort` that fails.
    """
    check_register("INVc")
    response = session.rest_get("/INVc", timeout=timeout, sort="Code", fields=fields,
                                limit=MAX_ITEMS + 1)
    items = _records(response, "INVc", "The item list")
    return items if len(items) <= MAX_ITEMS else None


def _items_by_code(session, codes, fields=ITEM_FIELDS):
    """At most one read per distinct code in the 200 receipt lines or 50 item proposals."""
    check_register("INVc")
    items, seen = [], set()
    for code in codes:
        folded = code.casefold()
        if not code or folded in seen:
            continue
        seen.add(folded)
        response = session.rest_get("/INVc", timeout=TIMEOUT, sort="Code", fields=fields,
                                    range=f"{code}:{code}")
        items.extend(row for row in _records(response, "INVc", "The item code")
                     if _clean(row.get("Code")).casefold() == folded)
    return items


def _exact(session, register, fields, code) -> list:
    """The one record with exactly this code, or nothing."""
    if not code or ":" in code:
        return []
    check_register(register)
    response = session.rest_get("/" + register, timeout=TIMEOUT, sort="Code", fields=fields, range=f"{code}:{code}")
    if response.status == 422:      # Books cannot use some codes as a range, such as A%10
        return []
    rows = [r for r in _records(response, register, "The code") if _clean(r.get("Code")) == code]
    return rows if len(rows) == 1 else []


def _items_for(session, codes, fields=ITEM_FIELDS) -> list | None:
    """A few exact codes are read one by one. Anything else reads the item list, as before."""
    found, distinct = [], list(dict.fromkeys(codes))
    for code in distinct[:SHORT_READS + 1]:
        rows = _exact(session, "INVc", fields, code) if len(distinct) <= SHORT_READS else []
        if not rows:
            return fetch_items(session, fields=fields)
        found += rows
    return found


def fetch_stock(session, codes, timeout: float = TIMEOUT) -> dict:
    """Current stock per item, per location — the before and after of the delta check."""
    check_register("ItemStatusVc")
    stock = {}
    for code in sorted({_clean(c) for c in codes if _clean(c)}):
        response = session.rest_get("/ItemStatusVc", timeout=timeout, sort="Code",
                                    range="%s:%s" % (code, code))
        # A failed read is not zero stock (review 2026-11-17 S7), nor is an HTTP 200 error
        # body (Sol re-check MUST 3); an item with no rows is.
        rows = _records(response, "ItemStatusVc", "Stock of %s" % code)
        stock[code] = {_clean(r.get("Location")): r.get("Instock") for r in rows}
    return stock


VENDOR_FIELDS = "Code,Name,VATNr,RegNr1,RegNr2,CUType"
# The columns a vendor can be recognised by, in the order they are tried. A registration or VAT
# number is what a vendor's own paperwork carries; the Books code usually is not on it at all.
VENDOR_KEYS = (("Code", "code"), ("VATNr", "vat_number"),
               ("RegNr1", "registration_number"), ("RegNr2", "registration_number"))


def fetch_vendors(session, timeout: float = TIMEOUT, fields: str = VENDOR_FIELDS) -> list:
    """The contact list, trimmed. No `range`, for the reason `fetch_items` documents."""
    check_register("CUVc")
    response = session.rest_get("/CUVc", timeout=timeout, sort="Code", fields=fields)
    return _records(response, "CUVc", "The contact list")


def resolve_vendor(vendors: list, token) -> dict:
    """A vendor's code, VAT number, registration number or name to exactly one contact.

    Same rule as items: zero and several are both refusals. Receiving a delivery against the
    wrong supplier puts the goods on the wrong account and is invisible until somebody
    reconciles the purchase ledger.
    """
    needle = _clean(token)
    if not needle:
        raise PlanError("No vendor was given.")
    squashed = needle.replace(" ", "").casefold()

    for field, label in VENDOR_KEYS:
        hits = [v for v in vendors
                if _clean(v.get(field)) and _clean(v.get(field)).replace(" ", "").casefold() == squashed]
        if field == "Code":
            hits = [v for v in hits if _clean(v.get(field)) == needle] or hits
        if len(hits) == 1:
            return {"code": _clean(hits[0].get("Code")), "name": _clean(hits[0].get("Name")),
                    "matched_on": label, "closed": _is_closed(hits[0])}
        if len(hits) > 1:
            raise Ambiguous("%r matches %d contacts by %s: %s. Give the Books contact code."
                            % (needle, len(hits), label,
                               ", ".join(_clean(h.get("Code")) for h in hits)))

    hits = [v for v in vendors if _clean(v.get("Name")).casefold() == needle.casefold()]
    if len(hits) == 1:
        return {"code": _clean(hits[0].get("Code")), "name": _clean(hits[0].get("Name")),
                "matched_on": "name"}
    if len(hits) > 1:
        raise Ambiguous("%r matches %d contacts by name: %s. Give the Books contact code."
                        % (needle, len(hits), ", ".join(_clean(h.get("Code")) for h in hits)))
    raise NoMatch("%r matches no contact by code, VAT number, registration number or name."
                  % needle)


def propose_item_code(items: list) -> str:
    """A free item code to suggest for something new.

    Suggested, never imposed — Kaupo, 2026-09-16: the AI proposes and the human confirms, so
    this only has to be sensible and genuinely free. It continues the band most of the
    catalogue lives in rather than the single highest code, because one stray 800003 would
    otherwise drag every new item into a range nothing else uses.
    """
    taken = {_clean(i.get("Code")) for i in items}
    numeric = sorted(int(c) for c in taken if c.isdigit())
    band = [n for n in numeric if 1000 <= n <= 9999] or numeric
    candidate = (max(band) + 1) if band else 1000
    while str(candidate) in taken:
        candidate += 1
    return str(candidate)


def propose_items(items: list, unmatched: list) -> list:
    """For each line nobody could match, what creating it would look like.

    The proposal is the thing the person reads and corrects. It is deliberately explicit about
    the fields that decide accounting behaviour — a wrong `group` posts the cost to the wrong
    account, and that is not visible in the stock figures at all.
    """
    proposals, taken = [], {_clean(i.get("Code")) for i in items}
    for entry in unmatched:
        code = propose_item_code([{"Code": c} for c in taken])
        taken.add(code)
        proposals.append({
            "proposed_code": code,
            "name": _clean(entry.get("name")) or _clean(entry.get("item")),
            "barcode": _clean(entry.get("barcode")),
            "unit": _clean(entry.get("unit")) or "TK",
            "group": _clean(entry.get("group")),
            "vendor_item_code": _clean(entry.get("item")),
            "from_line": entry.get("line"),
            "needs_a_decision": "group — it decides which cost account the purchase posts to",
        })
    return proposals


def _books_user(session) -> str:
    """The Books user an item plan is bound to: the plan's `usercode or cfg.user` (review L6),
    the form Task 11's gate compares."""
    return session.usercode or session.cfg.user


NOT_SKIPPED = "The approval could not pass over a refused item, so nothing after it was sent."


def plan_items(session, store: approval.PlanStore, items: list, *, max_writes: int = MAX_BATCH,
               language: str | None = None) -> dict:
    """Preview a bounded batch of stocked item cards without writing anything."""
    check_register("INVc")
    stopped = control.register_refusal("INVc", write=True)   # the signed control file's stop
    if stopped:
        return stopped
    if not items:
        raise InvalidBatch("No items to create.")
    if len(items) > max_writes:
        raise InvalidBatch("%d items is more than this tool will create at once (limit %d)."
                        % (len(items), max_writes))

    rows = fetch_items(session)
    code_only = rows is None
    if code_only:
        rows = _items_by_code(session, (_clean(i.get("code")) or _clean(i.get("proposed_code"))
                                        for i in items))
    existing = {_clean(i.get("Code")) for i in rows}
    if code_only:
        existing = {code.casefold() for code in existing}
    # Review L5: who already carries each barcode / alternative code. A second item with the
    # same value makes the next plan_goods_receipt refuse that line as ambiguous.
    carried = {"BarCode": {}, "AlternativeCode": {}}
    for row in rows:
        for field, owners in carried.items():
            if _clean(row.get(field)):
                owners.setdefault(_clean(row.get(field)), []).append(_clean(row.get("Code")))
    previews, refused, writes, warnings, planned = [], [], [], [], set()
    path = urllib.parse.urlsplit(session.cfg.api_base).path.rstrip("/") + "/INVc"
    for proposal in items:
        values = {"code": _clean(proposal.get("code")) or _clean(proposal.get("proposed_code")),
                  "name": _clean(proposal.get("name")),
                  "unit": _clean(proposal.get("unit")), "group": _clean(proposal.get("group")),
                  "barcode": _clean(proposal.get("barcode")),
                  "alternative_code": (_clean(proposal.get("alternative_code")) or
                                       _clean(proposal.get("vendor_item_code")))}
        code, name = values["code"], values["name"]
        controlled = [key for key, value in values.items() if changes.has_control(value)]
        if controlled:
            refused.append({"code": code, "why": preview_texts.message("item_control", fields=controlled)})
            continue
        too_long = [{"key": key, "field": field, "length": len(values[key]), "limit": limit}
                    for key, field, limit in ITEM_FIELD_LIMITS if len(values[key]) > limit]
        if not code or not name:
            refused.append({"code": code, "why": preview_texts.message("item_missing")})
            continue
        if too_long:
            refused.append({"code": code, "why": preview_texts.message("item_too_long", fields=too_long)})
            continue
        if code in planned:
            refused.append({"code": code, "why": preview_texts.message("item_repeated")})
            continue
        if (code.casefold() if code_only else code) in existing:
            refused.append({"code": code, "why": preview_texts.message("item_exists")})
            continue
        for key, field in (("barcode", "BarCode"), ("alternative_code", "AlternativeCode")):
            owners = carried[field].setdefault(values[key], []) if values[key] else None
            if owners:
                warnings.append({"code": code, "field": key, "value": values[key],
                                 "also_on": list(owners),
                                 "why": preview_texts.message("item_duplicate_code", field=key)})
            if owners is not None:
                owners.append(code)
        preview = dict(values, item_type="stocked")
        fields = [("set_field.Code", code), ("set_field.Name", name), ("set_field.ItemType", "1")]
        for key, field in (("unit", "Unittext"), ("group", "Group"),
                           ("barcode", "BarCode"), ("alternative_code", "AlternativeCode")):
            if values[key]:
                fields.append(("set_field.%s" % field, values[key]))
            elif key in ("unit", "group"):
                preview[key] = SET_BY_BOOKS
        body = urllib.parse.urlencode(fields, quote_via=urllib.parse.quote)
        writes.append(("POST", path, body))
        previews.append(preview)
        planned.add(code)

    out = {"status": "planned" if writes else "refused", "items": previews, "refused": refused,
           "warnings": warnings,
           "note": (approval.ITEMS_NOTE if writes else
                    "Nothing has been written and there is nothing to approve: every item was "
                    "refused (see refused).")}
    if writes:
        envelope = approval.Envelope(
            kind="items", server=session.cfg.origin, company=session.cfg.company,
            books_user=_books_user(session), operation="batch", target="INVc x%d" % len(writes),
            writes=tuple(writes), before="",
            preview=json.dumps(out, sort_keys=True, ensure_ascii=False, separators=(",", ":")),
            needs_ack=False)  # Creating item cards neither posts to the ledger nor moves stock.
        out["plan_id"] = store.issue(envelope, {"items": previews, "refused": refused,
            "code_only": code_only,
            "preview_language": language,
            "system_version": getattr(session, "system_version", None),
            **unfinished_write.plan_identity(session)})
    return preview_texts.tool_preview(out, language)


def execute_items(session, approved: approval.Approved, plan: approval.Plan,
                  still_allowed: Callable[[], bool]) -> dict:
    """Send stored writes in order; the caller owns finishing the plan, even on a stop."""
    if (not isinstance(approved, approval.Approved) or not approved.live()
            or not isinstance(plan, approval.Plan) or plan.plan_id != approved.plan_id
            or plan.envelope != approved.envelope
            or not approved.matches(session.cfg.origin, session.cfg.company, _books_user(session))
            or approved.envelope.kind != "items"):
        return {"error": "refused", "why": "A live approval for this plan and connection is required."}

    check_register("INVc")
    envelope = approved.envelope
    # Identify the records from the same immutable bytes being dispatched, never a caller's
    # proposals or a mutable payload. Refusals belong to the approved preview as well.
    records, barcodes = [], []
    for method, path, body in envelope.writes:
        fields = dict(urllib.parse.parse_qsl(body))
        records.append({"code": fields["set_field.Code"], "name": fields["set_field.Name"]})
        barcodes.append(_clean(fields.get("set_field.BarCode")))
    # Every planned write ends in exactly one bucket, keyed by its place in the envelope; the
    # plan-time refusals come first in `refused` (write_outcome.Outcomes).
    out = write_outcome.Outcomes(ITEM_BUCKETS)
    preview = preview_texts.english(json.loads(envelope.preview))
    for n, entry in enumerate(preview["refused"]):
        out.put(("plan", n), "refused", entry)
    sent, said = [], {}       # sent: indexes whose request went out (reply or not)
    unclear = set()           # indexes answered by an empty 401 (round 4)
    connection_lost = False

    def stop(index, why=None):
        for later in range(index, len(records)):
            out.put(later, write_outcome.NOT_ATTEMPTED,
                    dict(records[later], why=why) if why else records[later])

    for index, (method, path, body) in enumerate(envelope.writes):
        record = records[index]
        try:
            allowed = still_allowed()
        except Exception as exc:
            # Review S3: a permission check that cannot answer is a stop, never a crash that
            # loses the per-item lists of what was already sent.
            stop(index, write_outcome.before_write_why(
                exc, "Whether writing may go on could not be checked, so this was not sent."))
            break
        if not allowed:
            stop(index)
            break
        try:
            # A failed existence check, an HTTP 200 error body included, is never a free code.
            response = session.rest_get("/INVc", timeout=TIMEOUT, sort="Code",
                                        range="%s:%s" % (record["code"], record["code"]))
            taken = any(_clean(row.get("Code")) == record["code"]
                        for row in _records(response, "INVc", "The item code"))
        except Exception as exc:
            # Checking the code cannot dispatch a write. Leave this record retryable too.
            stop(index, write_outcome.before_write_why(
                exc, "The item code could not be checked before writing, so this was not sent."))
            break
        if taken:
            out.put(index, "refused", {"code": record["code"],
                                       "why": "an item with this code already exists"})
            try:
                skipped = contacts._skip(approved, (method, path, body))
            except Exception:
                # Sol re-check SHOULD 1: a raising skip is a stop, never a lost batch.
                skipped = False
            if not skipped:
                stop(index + 1, NOT_SKIPPED)
                break
            continue
        try:
            erp.check_desktop_write_budget()
            reply = session.request(session.cfg.origin + path, body.encode("ascii"),
                                    {"Content-Type": FORM_CONTENT_TYPE}, timeout=TIMEOUT,
                                    method=method, approved=approved)
            if reply is None:
                raise PlanError("No reply to the item create.")
        except erp.WriteConnectionLost as exc:
            # The single liveness read has already run. Earlier writes still awaiting
            # read-back also need checking in Books.
            for earlier in sent:
                out.put(earlier, write_outcome.UNVERIFIED, records[earlier])
            out.put(index, write_outcome.UNVERIFIED,
                    dict(record, **write_outcome.connection_loss(exc)))
            connection_lost = True
            stop(index + 1, exc.suspension_reason)
            break
        except erp.DesktopWriteTimeout as exc:
            out.put(index, write_outcome.UNVERIFIED, dict(record, why=str(exc)))
            stop(index + 1)
            break
        except Exception as exc:
            if write_outcome.send_failure(exc) == write_outcome.NOT_ATTEMPTED:
                # Review S1: stopped BEFORE any HTTP. Nothing was sent, so this is not "may
                # have been created"; the batch stops here.
                stop(index, write_outcome.not_sent_why(exc))
                break
            # The write might have landed. A later read must not invite a retry of this record.
            sent.append(index)
            out.put(index, write_outcome.UNVERIFIED, records[index])
            stop(index + 1)
            break
        said[record["code"]] = reply_problems(getattr(reply, "body", b""))
        if write_outcome.access_unclear(getattr(reply, "status", 200),
                                        getattr(reply, "body", b"")):
            unclear.add(index)
        sent.append(index)
        out.put(index, "created", record)      # until the read-back decides

    if sent and not connection_lost:
        try:
            # The read-back is separate from each pre-write code check.
            with erp.desktop_batch_read_back():
                rows = None if plan.payload.get("code_only") else fetch_items(session)
                if rows is None:
                    rows = _items_by_code(session, (records[i]["code"] for i in sent))
                after = {_clean(item.get("Code")): item for item in rows}
        except Exception:
            # An unread read-back is unverified, and nothing more (review M1).
            for index in sent:
                out.put(index, write_outcome.UNVERIFIED, records[index])
        else:
            for index in out.keys("created"):
                item = records[index]
                verdict, theirs = write_outcome.judge_create(after.get(item["code"]),
                                                             item["code"], item["name"])
                stored_barcode = _clean((after.get(item["code"]) or {}).get("BarCode"))
                if (verdict == write_outcome.CREATED and barcodes[index]
                        and stored_barcode != barcodes[index]):
                    # Sol document-plan review MUST 3: the item is ours, its barcode is not there.
                    out.put(index, "created", dict(item, barcode_warning=(
                        "Excellent Books shows barcode %s for this item, not the planned %s. "
                        "Check the item's barcode in Excellent Books before scanning it."
                        % (stored_barcode or "(none)", barcodes[index]))))
                elif verdict == write_outcome.ABSENT and index in unclear:
                    # Task 22 gate round 4 (Sol MUST): an empty 401 after a sent write is never
                    # "not found after create"; it stays unverified with the access note. A
                    # read-back that shows the item still decides it was created.
                    out.put(index, write_outcome.UNVERIFIED, dict(
                        item, http_status=401, why=write_outcome.ACCESS_UNCLEAR))
                elif verdict == write_outcome.ABSENT:
                    problems = said[item["code"]]
                    out.put(index, "not_found_after_create",
                            dict(item, erp_said=problems,
                                 **write_outcome.refusal_explanations(problems))
                            if problems else item)
                elif verdict == write_outcome.UNVERIFIED:
                    # Review S2: Books answers a POST for a code that exists with HTTP 200
                    # "Already registered" and stores nothing (CUVc, measured 2026-11-17), so
                    # the code alone does not prove the item is ours.
                    out.put(index, write_outcome.UNVERIFIED, dict(item, why=(
                        "The code is now used by another item (%s); this one may not have "
                        "been created. Check it in Excellent Books." % theirs)))
    lists = out.lists()
    outcome = write_outcome.batch_audit_outcome(lists, sent=bool(sent))
    audit.record("create_items", register="INVc", outcome=outcome,
                 reason="not_found_after_create" if lists["not_found_after_create"] else None,
                 created=len(lists["created"]), lines=len(records),
                 **audit.approval_facts(approved))
    return dict(lists, note=(
        "Created items were read back from Excellent Books. not_found_after_create lists items "
        "absent on read-back; " + write_outcome.said_note("erp_said explains what to fill in.")
        + " Unverified items may have been created: check them in Excellent Books before "
        "retrying. not_attempted items were not sent."))


ITEM_BUCKETS = ("created", "refused", "not_found_after_create", "not_attempted",
                write_outcome.UNVERIFIED)



def _exists(session, register: str, key: str, value: str, timeout: float = 20.0) -> bool:
    """Is there a record with this key? Status is checked BEFORE the body, always."""
    value = _clean(value)
    if not value:
        return False
    response = session.rest_get("/%s" % register, timeout=timeout, sort=key,
                                range="%s:%s" % (value, value))
    if response.status != 200:
        return False
    from .erp import list_records
    return any(_clean(r.get(key)) == value for r in list_records(response.body, register))


def _reference_fingerprint(vendors, items, vendor_code, item_codes) -> str:
    """Fingerprint the VENDOR_FIELDS and ITEM_FIELDS of the selected vendor and items, including Closed."""
    codes = set(item_codes)

    def compared(row, fields):
        return {name: row[name] for name in fields.split(",") if name in row}

    selected = ([compared(v, VENDOR_FIELDS) for v in vendors if _clean(v.get("Code")) == vendor_code],
                [compared(i, ITEM_FIELDS) for i in items if _clean(i.get("Code")) in codes])
    canonical = json.dumps([sorted(rows, key=lambda row: json.dumps(row, sort_keys=True))
                            for rows in selected], sort_keys=True, ensure_ascii=False,
                           separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _iso_date(session, given) -> str:
    """The receipt date as YYYY-MM-DD, the form `TransDate` is written and read back in.

    Review 2026-11-17 S6: "17.11.2026" went out as typed, never matched the ISO read-back, and a
    span Books cannot read is substituted at HTTP 200. `TransDate` ends in "Date", so dates.py
    sends it ISO; a date in the ERP's own format is read with the customer's SysFormatBlock.
    """
    text = _clean(given)
    if not text:
        return datetime.date.today().isoformat()
    try:
        value = dates.to_wire("TransDate", text, lambda: dates.erp_format(session))
    except ValueError as exc:
        raise PlanError(str(exc)) from None
    if not isinstance(value, str) or not _ISO_DAY.match(value):
        raise PlanError("TransDate: %s is not a date. Write it as YYYY-MM-DD." % text)
    return value


def _check_text_limits(comment: str, stored_comment: str, supplier_invoice_nr: str) -> None:
    """Refuse at plan time what Books keeps only 60 characters of (TEXT_LIMIT), and a control
    character (Task 22 gate, A NIT-1: the page shows it as a space)."""
    for name, value in (("comment", comment), ("supplier_invoice_nr", supplier_invoice_nr)):
        if changes.has_control(value):
            raise PlanError(changes.CONTROL_REFUSAL % name)
    if len(stored_comment) > TEXT_LIMIT:
        extra = len(stored_comment) - len(comment)
        raise PlanError(
            "The comment is too long: a goods receipt's comment in Excellent Books holds %d "
            "characters%s. Shorten it to %d characters." % (
                TEXT_LIMIT, (", and %d of them are the mark that finds the receipt again after "
                             "posting" % extra) if extra else "", TEXT_LIMIT - extra))
    if len(supplier_invoice_nr) > TEXT_LIMIT:
        raise PlanError("The supplier invoice number is %d characters; a goods receipt in "
                        "Excellent Books holds %d." % (len(supplier_invoice_nr), TEXT_LIMIT))


def _already_received(session, vendor: str, invoice_nr: str, trans_date: str) -> list:
    """Earlier receipts from this vendor with this supplier invoice number, newest window only.

    One indexed read (`sort=TransDate`, open end, DUPLICATE_DAYS back) of four header fields;
    the vendor and the number are compared here, never with `filter.` (it reads every record).
    Raises when Books cannot be read: the caller says the check was not made.
    """
    start = datetime.date.fromisoformat(trans_date) - datetime.timedelta(days=DUPLICATE_DAYS)
    response = session.rest_get("/PUVc", timeout=TIMEOUT, sort="TransDate",
                                range="%s:" % start.isoformat(),
                                fields="SerNr,VECode,TransDate,EXCVEInvoiceNr,Invalid")
    wanted = invoice_nr.casefold()
    return [{"document": _clean(h.get("SerNr")), "date": _clean(h.get("TransDate"))}
            for h, _ in _records(response, "PUVc", "Goods receipts", lines=True)
            if _clean(h.get("VECode")) == vendor and _clean(h.get("Invalid")) != "1"
            and _clean(h.get("EXCVEInvoiceNr")).casefold() == wanted]


def _same_day(session, planned, *, linked=False) -> tuple[list, Optional[str]]:
    """Every receipt on the plan's TransDate, with lines and the server's write sequence."""
    return _receipts_by(session, "TransDate", planned["trans_date"], linked)


def _receipts_by(session, key, value, linked) -> tuple[list, Optional[str]]:
    response = session.rest_get("/PUVc", timeout=TIMEOUT, sort=key, range="%s:%s" % (value, value))
    records = _records(response, "PUVc", "Goods receipts on this date", lines=True)
    if linked:
        # The ordinary receipt parser stores one value per name and one row per index.
        # Do not let a duplicate hide a conflicting order link.
        root = erp.link_data(response, session.cfg.company)
        for element, (header, rows) in zip(root.findall(".//PUVc"), records, strict=True):
            if _order_fields(element, ("PONr",))["PONr"] != header.get("PONr", ""):
                raise PlanError("Could not verify the purchase order number.")
            for row, fields in zip(element.findall("rows/row"), rows.values(), strict=True):
                if _order_fields(row, ("OrdRow",))["OrdRow"] != fields.get("OrdRow", ""):
                    raise PlanError("Could not verify the purchase order row.")
    return records, write_outcome.server_sequence(response.body)


# Weak store references keep correlation lookup subject to the shared store's eviction and
# restart lifetime, without a second unbounded cache of plan IDs or receipt data.
_receipt_stores = weakref.WeakSet()
_receipt_stores_lock = threading.Lock()


def correlation(plan_id: str) -> str:
    """Return the plan-time value; PlanStore issues the ID only after the body is frozen."""
    with _receipt_stores_lock:
        stores = list(_receipt_stores)
    for store in stores:
        planned = store.get(plan_id)
        if isinstance(planned, approval.Plan) and planned.envelope.kind == "goods_receipt":
            return planned.payload["correlation"]
    raise PlanError("Unknown or evicted receipt plan; make a new preview.")


def plan(session, store: approval.PlanStore, vendor: str | None, location: str, lines: list | None,
         trans_date: str = "", comment: str = "", supplier_invoice_nr: str = "", *,
         language: str | None = None, purchase_order: str | None = None) -> dict:
    """Resolve and validate everything, write nothing, and hand back something to confirm."""
    drawn = _prepare(session, vendor, location, lines, trans_date, comment, supplier_invoice_nr,
                     language=language, purchase_order=purchase_order)
    if isinstance(drawn, dict):
        return drawn
    preview, payload, envelope, order = drawn
    preview["plan_id"] = store.issue(envelope, payload)
    with _receipt_stores_lock:
        _receipt_stores.add(store)
    if order:
        for line in preview["lines"]:
            line["quantity"] = line.pop("receiving_now")
    return preview_texts.tool_preview(preview, language)


def _prepare(session, vendor, location, lines, trans_date="", comment="", supplier_invoice_nr="", *,
             language=None, purchase_order=None, ok=True):
    """The preview, payload and envelope of one receipt, and its purchase order. A dict: it cannot be planned yet.
    ok=False: an unconfirmed receipt. Its warehouse is the one of the order, or else the main warehouse.

    Every line must resolve to exactly one item or the WHOLE plan is refused. A spreadsheet
    that is 90% resolvable produces no document at all, on purpose: a goods receipt missing
    the lines nobody could match is a stock discrepancy that surfaces weeks later.
    """
    check_register("PUVc")
    stopped = control.register_refusal("PUVc", write=True)   # the signed control file's stop
    if stopped:
        return stopped
    order = automatic = None
    if purchase_order is not None:
        if ok and (not isinstance(location, str) or not location.strip()):
            raise PlanError(LOCATION_REQUIRED)
        if lines is not None and not lines:
            raise PlanError("Give delivery lines or omit lines to receive the remaining quantities.")
        order = _read_order(session, purchase_order)
        remaining = [row for row in order.rows if row.left > 0]
        if not remaining:
            _nothing_left(session, order.number)
        _check_currency(session, order.currency)
        if not ok:
            location = order.place or _main_warehouse(session)
        if lines is None:
            automatic = remaining
            lines = [dict(item=row.item, quantity=format(row.left, "f")) for row in remaining]
        if vendor is None:
            vendor = order.vendor
    _check_lines(lines)
    trans_date = _iso_date(session, trans_date)
    # The correlation value and the texts as Books will store them, checked before any read.
    comment, supplier_invoice_nr = _clean(comment), _clean(supplier_invoice_nr)
    mark = supplier_invoice_nr or TOKEN_PREFIX + secrets.token_hex(4)
    stored_comment = comment if supplier_invoice_nr else (mark + " " + comment).strip()
    _check_text_limits(comment, stored_comment, supplier_invoice_nr)

    vendor_fields = VENDOR_FIELDS + receipt_warnings.extra_fields(session, "CUVc", receipt_warnings.SUPPLIER_FIELDS)
    item_fields = ITEM_FIELDS + receipt_warnings.extra_fields(session, "INVc", receipt_warnings.CARD_FIELDS)
    known = _exact(session, "CUVc", vendor_fields, _clean(vendor)) or fetch_vendors(session, fields=vendor_fields)
    try:
        vendor_match = resolve_vendor(known, vendor)
    except NoMatch:
        if order:
            raise PlanError(f"The supplier does not match purchase order {order.number}.") from None
        # Not a dead end any more: the supplier may simply be new. Same shape as needs_items —
        # a separate decision from receiving the goods, so nothing is planned until it exists.
        free = contacts.next_free_code({_clean(v.get("Code")) for v in known})
        return {"status": "needs_contact",
                "unmatched_vendor": _clean(vendor),
                "proposed_code": free,
                "confirm": ("Nothing was planned and nothing was written. No contact matches "
                            "%r by code, VAT number, registration number or name. If this is a "
                            "new supplier, take its company name, registration number, VAT "
                            "number and address from the delivery paperwork, show them to the "
                            "person, and call plan_contacts: it only plans the contact. Then call "
                            "apply_approved; the person approves it themselves, and "
                            "only then is it created. Run plan_goods_receipt again once the contact exists."
                            % _clean(vendor))}

    if order and vendor_match["code"] != order.vendor:
        raise PlanError(f"The supplier differs from supplier {order.vendor} on purchase order {order.number}.")
    allowed = {"item", "code", "name", "description", "barcode", "unit", "group",
               "quantity", "unit_price", "vendor_item_code"}
    tokens = []
    for index, line in enumerate(lines):
        if order and not isinstance(line, dict):
            raise PlanError(f"Give an item and quantity on line {index + 1}.")
        line = line or {}
        # Only the purchase order determines links. Ignore line-link suggestions.
        if unknown := sorted(line.keys() - allowed - {"OrdRow", "PONr", "order_row"}):
            raise PlanError(f"Line {index + 1} has keys this tool does not read: {', '.join(unknown)}. "
                            "Use item, quantity, unit_price, vendor_item_code.")
        if line.get("quantity") is None or not str(line["quantity"]).strip():
            raise PlanError(f"Line {index + 1} has no quantity.")
        tokens.append(_clean(line.get("item")) or _clean(line.get("code")))
    items = _items_for(session, tokens, item_fields)
    code_only = items is None
    if code_only:
        items = _items_by_code(session, tokens, item_fields)
    resolved, ambiguous, unmatched = [], [], []
    for index, (line, token) in enumerate(zip(lines, tokens)):
        description = _clean(line.get("name")) or _clean(line.get("description"))
        try:
            match = resolve_item(items, token, code_only=code_only)
        except Ambiguous as failure:
            ambiguous.append("line %d: %s" % (index + 1, failure))
            continue
        except NoMatch:
            if order:
                _off_order(_clean(token), order.number)
            # The vendor's own code matched nothing — but a delivery line almost always carries
            # a DESCRIPTION too, and on this data that description is often the exact item name.
            # Measured 2026-09-16: a line reading `MG-2005 | JVC videomakk 2000` proposed a NEW
            # item, and item 2005 is called exactly "JVC videomakk 2000". Without this fallback
            # the tool creates a second copy of a product the company already sells, which is
            # the failure `Ambiguous` exists to prevent, reached by a path that skipped it.
            try:
                match = resolve_item(items, description) if description else None
            except Ambiguous as failure:
                ambiguous.append("line %d: %s" % (index + 1, failure))
                continue
            except NoMatch:
                match = None
        if match is None:
            unmatched.append({"line": index + 1, "item": _clean(token),
                              "name": _clean(line.get("name")) or _clean(line.get("description")),
                              "barcode": _clean(line.get("barcode")),
                              "unit": _clean(line.get("unit")),
                              "group": _clean(line.get("group")),
                              "quantity": line.get("quantity")})
            continue
        price = line.get("unit_price")
        if price is not None and not str(price).strip():
            price = None
        resolved.append({"code": match["code"], "name": match["name"],
                         "matched_on": match["matched_on"],
                         "closed": bool(match.get("closed")),
                         "quantity": line.get("quantity"),
                         "unit_price": price,
                         "vendor_item_code": line.get("vendor_item_code") or
                                            (_clean(token) if match["matched_on"] != "code" else "")})

    if ambiguous:
        raise Ambiguous("These lines match MORE than one item, so they were not planned and "
                        "must not be created as new items — the product is already in the "
                        "catalogue:\n  " + "\n  ".join(ambiguous))

    if unmatched:
        # Not an error: a first delivery of something new is ordinary. But it is a SEPARATE
        # decision from receiving the goods, so nothing is planned until the items exist.
        return {"status": "needs_items",
                "vendor": vendor_match["code"], "vendor_name": vendor_match["name"],
                "matched_lines": len(resolved),
                "unmatched_lines": [u["line"] for u in unmatched],
                "proposed_items": propose_items(items, unmatched),
                "confirm": ("Nothing was planned and nothing was written. These lines name "
                            "products this company has no item for. Show the proposals to the "
                            "person, let them correct the code, name, unit and especially the "
                            "GROUP (it decides the cost account: if they have not named one, ask "
                            "them rather than guessing), then call plan_items with what they "
                            "settle on: it only "
                            "plans the items. Then call apply_approved; the person approves them "
                            "themselves, and only then are they created. Run plan_goods_receipt again once "
                            "the items exist.")}

    # build_body is the validator for quantities, prices, the line cap and the required header
    # fields; calling it here means `post` cannot meet a problem `plan` did not already show.
    settings = functools.cache(lambda: year_check.stock_settings(session))
    over, given = [], []
    if order:
        over, given = _match_order(order, resolved, automatic,
                                   lambda: (settings() or {}).get("dontAllowOverreceive") == "0")
    body = build_body(vendor=vendor_match["code"], location=location, trans_date=trans_date,
                      lines=resolved, comment=stored_comment, ok=ok,
                      supplier_invoice_nr=supplier_invoice_nr, order=order)

    expected = {}
    for line in resolved:
        if isinstance(line["quantity"], str):
            line["quantity"] = format(_decimal(line["quantity"]), "f")
        expected[line["code"]] = expected.get(line["code"], 0.0) + _number(line["quantity"])

    # First what Books will refuse, then a double delivery, the prices and the future date.
    supplier = next(v for v in known if _clean(v.get("Code")) == vendor_match["code"])
    cards = {_clean(i.get("Code")): i for i in items}
    dated = year_check.plan_warnings(session, "PUVc", trans_date, ok, receipt=settings)
    warnings = receipt_warnings.refusals(session, settings(), supplier, cards, resolved, _clean(location), trans_date, order)
    warnings += [w for w in dated if w["msg"].startswith("year_")]
    warnings += receipt_warnings.over_order(order, over)
    already = None
    if supplier_invoice_nr:
        # Review 2026-11-17 M1: the same supplier invoice received before is a double receipt,
        # or the delivery this plan repeats. A warning, not a refusal: a vendor can reuse a
        # number, and the person decides.
        try:
            already = _already_received(session, vendor_match["code"], supplier_invoice_nr,
                                        trans_date)
        except erp.CompanyAccessError:
            raise
        except Exception:
            warnings.append(preview_texts.message("receipt_lookup_failed", invoice=supplier_invoice_nr))
        if already:
            warnings.append(preview_texts.message("receipt_seen", invoice=supplier_invoice_nr,
                                                 receipts=already))

    if not order and not supplier_invoice_nr:
        warnings += receipt_warnings.same_delivery(session, vendor_match["code"], _clean(location), trans_date, resolved)
    if not order:
        warnings += receipt_warnings.open_orders(session, vendor_match["code"], resolved)
    warnings += receipt_warnings.prices(session, supplier, cards, resolved, order, given,
                                        cost_read="InPrice" in item_fields)
    warnings += receipt_warnings.future(settings(), trans_date, warnings)
    warnings += [w for w in dated if not w["msg"].startswith("year_")]
    if ok:
        warnings += approvals.review(session, "PUVc", None, True, language, header={"VECode": vendor_match["code"]})
    preview = {
        "status": "ready_to_post",
        "vendor": vendor_match["code"],
        "vendor_name": vendor_match["name"],
        "vendor_matched_on": vendor_match["matched_on"],
        "location": _clean(location),
        "date": trans_date,
        "comment": comment,
        # What the receipt's Comment will say in Books, mark included (review 2026-11-17 S8).
        "comment_in_books": stored_comment,
        "supplier_invoice_nr": supplier_invoice_nr,
        "correlation": mark,
        "lines": [{"item": line["code"], "name": line["name"],
                   ("receiving_now" if order else "quantity"): line["quantity"],
                   **line.get("order", {}),
                   "unit_price": line["unit_price"],
                   **({"price_set_by": "Excellent Books"} if line["unit_price"] is None else {}),
                   "vendor_item_code": line["vendor_item_code"],
                   "matched_on": line["matched_on"],
                   **({"closed_in_books": True} if line.get("closed") else {})}
                  for line in resolved],
        "will_change_stock_by": {code: quantity for code, quantity in sorted(expected.items())},
        **({"already_received": already} if already else {}),
        **({"warning": warnings} if warnings else {}),
        "confirm": preview_texts.message("receipt_confirm"),
    }
    if order:
        preview.update(purchase_order=order.number, currency=order.currency)
    if all(line["unit_price"] is not None for line in resolved):
        def line_total(line):
            amount = _decimal(line["quantity"]) * _decimal(line["unit_price"])
            if "order_sum" in line.get("order", {}):
                # A repeating unit price must still show the order amount to the cent.
                return _cents(amount)
            return amount

        total = money_total(line_total(line) for line in resolved)
        preview["total"] = format(total, "f")
    else:
        preview["total_set_by"] = "Excellent Books"
    payload = {"vendor": vendor_match["code"], "location": _clean(location),
               "code_only": code_only,
               "trans_date": trans_date, "comment": comment,
               "supplier_invoice_nr": supplier_invoice_nr, "correlation": mark,
               "preview_language": language,
               # What the preview warned about (Task 22 gate, opus A SHOULD-2).
               "already_received": tuple(a["document"] for a in already or ()),
               "expected": tuple(sorted(expected.items())), "lines": resolved,
               "system_version": getattr(session, "system_version", None),
               **unfinished_write.plan_identity(session)}
    path = urllib.parse.urlsplit(session.cfg.api_base).path.rstrip("/") + "/PUVc"
    envelope = approval.Envelope(
        kind="goods_receipt", server=session.cfg.origin, company=session.cfg.company,
        books_user=session.usercode or session.cfg.user, operation="create", target="PUVc (new)",
        writes=(("POST", path, body.decode("ascii")),),
        before=(_reference_fingerprint(known, items, vendor_match["code"], expected)
                + (":" + order.digest if order else "")),
        preview=json.dumps(preview, sort_keys=True, ensure_ascii=False, separators=(",", ":")),
        needs_ack=ok)
    return preview, payload, envelope, order


# Books saves no receipt with one of these, not even an unconfirmed one (write recipes section 25): it would stop the orders after it.
_NOT_SAVED = ("receipt_supplier", "receipt_closed", "receipt_structured", "receipt_not_stocked", "receipt_before_order")


def draft(session, number, language):
    """One unconfirmed receipt of all that is still to come on a purchase order, not issued yet: one of several in a plan
    (changes.plan_records). Books has no action for this, so the receipt is built as the one of plan_goods_receipt."""
    try:
        drawn = _prepare(session, None, None, None, language=language, purchase_order=number, ok=False)
    except (erp.CompanyAccessError, erp.SignInAgain, erp.RestApiNotAllowed, erp.MyStandardUnavailable, control.Stopped):
        raise
    except (PlanReadFailed, erp.ErpError, OSError) as exc:
        raise changes.ChangeError(f"Purchase order {number} could not be read and checked in Excellent Books.") from exc
    except PlanError as exc:
        raise changes.ChangeError(str(exc)) from exc
    if isinstance(drawn, dict):
        return drawn                            # stopped by the control file
    shown, payload, envelope, order = drawn
    warnings = shown.get("warning", [])
    if stop := next((w for w in warnings if w["msg"] in _NOT_SAVED), None):
        raise changes.ChangeError("%s Leave this order out.%s" % (preview_texts.english_message(stop), " For its goods alone use "
                                  "plan_goods_receipt with lines." if stop["msg"] == "receipt_not_stocked" else ""))
    waiting = [f"{row.item}: {row.waiting.normalize():f}" for row in order.rows if row.waiting > 0]
    warnings = [preview_texts.message("receipts_stock"), *([preview_texts.message("receipt_waiting", codes=waiting)] if waiting else []), *warnings]

    def fields(**values):
        return [{"field": key, "value": value} for key, value in values.items() if value not in ("", None)]

    lines = [{"line": n, "fields": fields(
        ArtCode=line["item"], Spec=line["name"], Quant=line["receiving_now"], UPrice=line["unit_price"],
        **({} if _decimal(line["received"]) == 0 else dict(ordered=line["ordered"], received=line["received"])))}
        for n, line in enumerate(shown["lines"], 1)]
    preview = {"status": "planned", "register": "PUVc", "action": "create",
               "fields": fields(PONr=number, VECode=shown["vendor"], VEName=shown["vendor_name"], Location=shown["location"],
                                TransDate=shown["date"], CurncyCode=order.currency, Comment=shown.get("comment_in_books")),
               "lines": lines, "warnings": warnings, "note": approval.APPLY_NOTE}
    return changes.Draft(preview, dict(payload, register="PUVc", record_id="", from_record="POVc:" + number),
                         envelope.writes, envelope.before, False)


def execute_draft(session, approved, plan) -> dict:
    """Send one of several approved receipts and find it again: exactly one new receipt on its purchase order has its mark."""
    planned, number = plan.payload, plan.payload["from_record"].partition(":")[2]
    (method, path, body), = plan.envelope.writes            # its own slice of the approval
    references, _, digest = plan.envelope.before.partition(":")
    try:
        expected = dict(planned["expected"])
        vendors = _exact(session, "CUVc", VENDOR_FIELDS, planned["vendor"]) or fetch_vendors(session)
        items = None if planned["code_only"] else _items_for(session, expected)
        if items is None:
            items = _items_by_code(session, expected)
        same = _reference_fingerprint(vendors, items, planned["vendor"], expected) == references
        existing, sequence = _receipts_by(session, "PONr", number, True)
        existing = {_clean(h.get("SerNr")) for h, _ in existing}
        same = _read_order(session, number).digest == digest and same       # last: an unconfirmed receipt changes the order at once
    except Exception as exc:
        return {"status": write_outcome.NOT_ATTEMPTED, "note": write_outcome.before_write_why(
            exc, f"Purchase order {number} could not be checked again. Nothing was sent. Plan it again.")}
    if not same:
        return {"status": write_outcome.NOT_ATTEMPTED, "note": f"Purchase order {number}, its supplier or an item changed "
                "after the preview. Nothing was sent. Plan it again."}
    reply = None
    try:
        reply = session.request(session.cfg.origin + path, body.encode("ascii"), {"Content-Type": FORM_CONTENT_TYPE},
                                timeout=TIMEOUT, method=method, approved=approved)
    except Exception as exc:
        if write_outcome.send_failure(exc) == write_outcome.NOT_ATTEMPTED:
            return {"status": write_outcome.NOT_ATTEMPTED, "note": write_outcome.not_sent_why(exc)}
    unsure = {"status": write_outcome.UNVERIFIED, "note": "The new goods receipt could not be verified. Check the receipts of "
              f"purchase order {number} in Excellent Books before planning it again."}
    try:
        records, after = _receipts_by(session, "PONr", number, True)
        new = [(h, rows) for h, rows in records if _clean(h.get("SerNr")) not in existing and _receipt_matches(h, planned)]
        if not new and (reply is not None and reply.status == 200 and not getattr(reply, "resent", False)
                        and sequence is not None and sequence == after and write_outcome.is_refusal_shape(reply.body)):
            said = reply_problems(reply.body)
            return {"status": write_outcome.REFUSED, "proof": write_outcome.WRITE_SEQUENCE_PROOF, "erp_said": said,
                    **write_outcome.refusal_explanations(said), "note": changes.NOTHING_SAVED_NOTE}
        (header, rows), = new
        differs = _receipt_not_saved(header, rows, body)
        if (not re.fullmatch("[1-9][0-9]*", _clean(header.get("SerNr"))) or (header.get("OKFlag") or "0") != "0"
                or any(d["field"] in ("PONr", "OrdRow", "lines") for d in differs)):
            return unsure
    except Exception:
        return unsure
    return {"status": "created", "record_id": header["SerNr"], "confirmed": False,
            **({"not_saved": differs, "note": "The fields in not_saved are not what was approved. Check them in Excellent Books."}
               if differs else {})}


def highest_sernr(session, register: str = "PUVc", timeout: float = TIMEOUT) -> int:
    """The largest serial in a register right now.

    Retained for live probes; receipt execution uses correlation instead of this maximum.
    **The reply cannot tell us the document number.**
    Measured 2026-09-16: when the ERP emits its progress messages the reply contains ONLY those
    messages and no record element at all, so the document number is simply absent on the common
    path — a first attempt to parse `<SerNr>` out of it logged an empty document every time.

    Serials here are not small: the live band is around 544118956+, so nothing may assume a
    number fits a human-sized range.
    """
    from .erp import list_records
    response = session.rest_get("/%s" % register, timeout=timeout, sort="SerNr", fields="SerNr")
    if response.status != 200:
        return 0
    numbers = [int(r.get("SerNr")) for r in list_records(response.body, register)
               if str(r.get("SerNr") or "").isdigit()]
    return max(numbers) if numbers else 0


def _row_count(body: str) -> int:
    return len({part.split(".")[1] for part in (body or "").split("&")
                if part.startswith("set_row_field.")})


def _measure_stock(session, expected):
    """A failed supporting read cannot change a document's verification result."""
    try:
        # An item with no ItemStatusVc rows yet (its first receipt) has zero stock, and
        # fetch_stock gives it {}; only a failed read is "not measured" (review 2026-11-17 S7).
        return fetch_stock(session, expected)
    except Exception:
        return None


def _receipt_matches(header, planned) -> bool:
    if (header.get("VECode") != planned["vendor"]
            or header.get("TransDate") != planned["trans_date"]):
        return False
    if planned["supplier_invoice_nr"]:
        # Preserve the measured PUVc field used by build_body, not VIVc's InvoiceNr.
        return header.get("EXCVEInvoiceNr") == planned["correlation"]
    # The mark is the comment's first word (review 2026-11-17 M2).
    return (header.get("Comment") or "").split()[:1] == [planned["correlation"]]


def _receipt_not_saved(header, lines, body) -> list:
    """Check the saved header and ordered lines against every field actually sent."""
    not_saved, sent_rows = [], set()
    for key, wanted in urllib.parse.parse_qsl(body, keep_blank_values=True):
        number = None
        if key.startswith("set_field."):
            field = key.split(".", 1)[1]
            stored = header.get(field, "")
        else:
            _, index, field = key.split(".", 2)
            number = int(index) + 1
            sent_rows.add(number)
            stored = lines.get(number, {}).get(field, "")
            if field == "UPrice":
                stored = stored or "0"          # Books leaves a zero price out
        same = wanted == stored
        if field == "PONr" and wanted != "0":
            same = documents._number_key(stored) == wanted
        elif not same and field in {"Quant", "UPrice", "OKFlag", "PONr"}:
            try:
                same = float(wanted.replace(",", ".")) == float(str(stored).replace(",", "."))
            except ValueError:
                pass
        if not same:
            difference = {"field": field, "wanted": wanted, "stored": stored}
            if number is not None:
                difference["line"] = number
            not_saved.append(difference)
    if set(lines) != sent_rows:
        not_saved.append({"field": "lines", "wanted": len(sent_rows), "stored": len(lines)})
    return not_saved


def execute_receipt(session, approved: approval.Approved, plan: approval.Plan) -> dict:
    """Dispatch the approved bytes once. The caller finishes the plan with this outcome."""
    started = time.monotonic()

    def refused(why, reason):
        audit.record("post_goods_receipt", register="PUVc", outcome="failed", reason=reason,
                     ms=int((time.monotonic() - started) * 1000),
                     **({} if reason == "not_approved" else audit.approval_facts(approved)))
        return {"error": "refused", "why": why}

    if (not isinstance(approved, approval.Approved) or not approved.live()
            or not isinstance(plan, approval.Plan) or plan.plan_id != approved.plan_id
            or plan.envelope != approved.envelope
            or not approved.matches(session.cfg.origin, session.cfg.company, session.usercode or session.cfg.user)
            or approved.envelope.kind != "goods_receipt"):
        return refused("A live approval for this plan and connection is required.", "not_approved")

    planned, envelope = plan.payload, approved.envelope
    expected = dict(planned["expected"])
    try:
        check_register("PUVc")
        vendors = _exact(session, "CUVc", VENDOR_FIELDS, planned["vendor"]) or fetch_vendors(session)
        items = None if planned.get("code_only") else _items_for(session, expected)
        if items is None:
            items = _items_by_code(session, expected)
        current = _reference_fingerprint(vendors, items, planned["vendor"], expected)
    except Exception as exc:
        return refused(write_outcome.before_write_why(
            exc, "Excellent Books could not be reached to check the vendor and items. "
                 "Nothing was written. Make a new preview."), "reference_read_failed")
    references, _, order_digest = envelope.before.partition(":")
    if current != references:
        return refused("The vendor or an item changed since the preview. Nothing was written. "
                       "Make a new preview so the person sees the current details.", "references_changed")

    # Review 2026-11-17 M1: a receipt that ALREADY answers to this plan's vendor, date and
    # correlation value (the same supplier invoice typed by hand, an earlier run) is not ours.
    # Without this read, a POST that does not land reads the old receipt back as "posted".
    try:
        records, sequence_before = _same_day(session, planned, linked=bool(order_digest))
        existing = {_clean(h.get("SerNr")) for h, _ in records if _receipt_matches(h, planned)}
    except Exception as exc:
        return refused(write_outcome.before_write_why(
            exc, "Excellent Books could not be read to check the receipts already on this "
                 "date. Nothing was written. Make a new preview."), "pre_read_failed")
    # Task 22 gate (opus A SHOULD-2): a receipt for the same supplier invoice that the preview did
    # not show (a second preview of one delivery, both approved) is refused, not taken in twice.
    if planned["supplier_invoice_nr"]:
        unseen = sorted(existing - set(planned.get("already_received") or ()) - {""})
        if unseen:
            # The check reads the receipts of the plan's own date only (round 4, Sol SHOULD).
            return refused("Excellent Books got a goods receipt from this vendor with supplier "
                           "invoice number %s dated %s after this preview: %s. Nothing was "
                           "written. This check looks at receipts with the same date only. "
                           "Check in Excellent Books that it is not the same delivery; to take "
                           "the goods in again anyway, make a new preview." % (
                               planned["supplier_invoice_nr"], planned["trans_date"],
                               ", ".join(unseen)),
                           "received_after_preview")

    before = _measure_stock(session, expected)
    method, path, body = envelope.writes[0]
    if order_digest:
        # Do this last. Even an unconfirmed receipt changes Shipd1 immediately.
        source = json.loads(envelope.preview)
        try:
            _check_currency(session, source["currency"])
            unchanged = _read_order(session, source["purchase_order"]).digest == order_digest
        except Exception:
            unchanged = False
        if not unchanged:
            outcome = refused("The purchase order changed or could not be verified. Nothing was "
                              "written. Make a new preview.", "purchase_order_changed")
            return dict(outcome, status=write_outcome.NOT_ATTEMPTED, posted=False)
    mode = _mode()
    stdio = mode == "plugin"
    unverified_note = DESKTOP_UNVERIFIED_NOTE if stdio else UNVERIFIED_NOTE
    response, reply, reason, loss = None, b"", None, None
    try:
        erp.check_desktop_write_budget()
        response = session.request(session.cfg.origin + path, body.encode("ascii"),
                                   {"Content-Type": FORM_CONTENT_TYPE}, timeout=TIMEOUT,
                                   method=method, approved=approved)
        if response is None:
            reason = "no_reply"
        else:
            reply = response.body or b""
    except erp.WriteConnectionLost as exc:
        if not order_digest:
            audit.record("post_goods_receipt", register="PUVc", outcome="unverified",
                         reason="write_connection_lost", lines=_row_count(body),
                         ms=int((time.monotonic() - started) * 1000),
                         **audit.approval_facts(approved))
            return {"status": write_outcome.UNVERIFIED, "posted": "unverified",
                    "note": exc.suspension_reason,
                    **write_outcome.connection_loss(exc)}
        loss, reason = write_outcome.connection_loss(exc), "write_connection_lost"
    except erp.DesktopWriteTimeout:
        audit.record("post_goods_receipt", register="PUVc", outcome="unverified",
                     reason="no_reply", lines=_row_count(body), **audit.approval_facts(approved))
        return {"status": write_outcome.UNVERIFIED, "posted": "unverified", "note": unverified_note}
    except Exception as exc:
        if write_outcome.send_failure(exc) == write_outcome.NOT_ATTEMPTED:
            audit.record("post_goods_receipt", register="PUVc", outcome="failed",
                         reason="not_attempted", ms=int((time.monotonic() - started) * 1000),
                         **audit.approval_facts(approved))
            return {"status": write_outcome.NOT_ATTEMPTED, "posted": False,
                    "note": write_outcome.not_sent_why(exc)}
        # The request may have landed: every outcome from here is terminal, never False.
        reason = "no_reply"

    # Exactly one NEW match is the document, as Task 6 calls a read-back create "created" (review
    # 2026-11-17 S5): it exists, so it is named, with any field Books did not keep listed. Zero or
    # several new matches, or a failed read, stay "unverified" unless a refusal is proven.
    document, not_saved, ok_saved = "", [], False
    nothing_saved = False
    try:
        records, sequence_after = _same_day(session, planned, linked=bool(order_digest))
        matches = [(h, rows) for h, rows in records
                   if _receipt_matches(h, planned) and _clean(h.get("SerNr")) not in existing]
        if len(matches) == 1:
            header, rows = matches[0]
            document = _clean(header.get("SerNr"))
            not_saved = _receipt_not_saved(header, rows, body)
            ok_saved = _clean(header.get("OKFlag")) == "1"
            if not document:
                reason = reason or "missing_document_number"
        elif (not matches and response is not None and response.status == 200
              and not getattr(response, "resent", False)
              and sequence_before is not None and sequence_before == sequence_after
              and write_outcome.is_refusal_shape(reply)):
            nothing_saved = True
            reason = "refused_nothing_saved"
        else:
            reason = reason or "correlation_not_unique"
    except Exception:
        if order_digest:
            document = ""
        reason = reason or "read_back_failed"
    posted = (ok_saved if document or nothing_saved else "unverified")
    if order_digest and any(d["field"] in ("PONr", "OrdRow", "lines") for d in not_saved):
        posted, reason = "unverified", "purchase_order_link_mismatch"
    if posted is True:
        reason = "fields_changed_by_erp" if not_saved else reason
    elif posted is False and not nothing_saved:
        reason = "not_ok"

    after = _measure_stock(session, expected)
    delta = (stock_delta(before, after, expected=expected)
             if before is not None and after is not None else
             {"verified": False, "moved": None, "by_item": {},
              "warning": "Stock evidence could not be measured; check stock in Excellent Books."})
    audit_outcome = "ok" if posted is True else "failed" if posted is False else "unverified"
    audit.record("post_goods_receipt", register="PUVc",
                 outcome="refused" if nothing_saved else audit_outcome,
                 reason=reason, document=document if re.fullmatch(r"[0-9]+", document) else "",   # a SerNr only (Sol 03ad0bf)
                 lines=_row_count(body),
                 location=planned["location"], stock_moved=bool(delta["moved"]),
                 ms=int((time.monotonic() - started) * 1000),
                 **audit.approval_facts(approved))
    result = {"document": document, "posted": posted, "stock": delta,
              "vendor": planned["vendor"], "location": planned["location"],
              "date": planned["trans_date"],
              "note": ("The correlated receipt and its lines were read back from Excellent Books. "
                       "Stock is supporting evidence only. ERP progress messages can read like "
                       "errors even when the write succeeded.")}
    if order_digest and document and posted != "unverified":
        result.update(PONr=header["PONr"], OrdRow=[rows[n]["OrdRow"] for n in sorted(rows)])
    if loss:
        result.update(loss)
    if mode == "local":
        # Masked whole, then cut: a cut first could leave a key's body without its BEGIN.
        result["erp_messages"] = privacy.mask_key_text(reply.decode("utf-8", "replace"))[0][:400]
    if nothing_saved:
        result.update(status=write_outcome.REFUSED, proof=write_outcome.WRITE_SEQUENCE_PROOF,
                      note=changes.NOTHING_SAVED_NOTE)
    elif posted is False:
        result["note"] = ("Excellent Books created goods receipt %s but did not OK it, so it took "
                          "no stock in. Tell the person to open it in Excellent Books and OK it "
                          "there; do not post or plan this delivery again." % document)
    elif posted is True and not_saved:
        result["note"] = ("Excellent Books created and OK'd goods receipt %s, but the fields in "
                          "not_saved are not what was approved. Tell the person to check and "
                          "correct the receipt in Excellent Books; do not post or plan this "
                          "delivery again." % document)
    elif posted == "unverified":
        result["note"] = unverified_note
    if stdio or posted is not True:
        said = reply_problems(reply, structured=stdio)
        if stdio:
            # A Books diagnostic can echo the session cookie. Keep structured codes and fields.
            said = [problem for problem in said if "field" in problem or "error" in problem]
            if said:
                result["erp_said"] = said
        if posted is not True:
            explanations = write_outcome.refusal_explanations(said)
            write_outcome.add_refusal_facts(explanations, session, "PUVc", {"TransDate": planned["trans_date"]}, said)
            if explanations or nothing_saved:
                result.update(erp_said=said, **explanations)
    if not_saved:
        result["not_saved"] = not_saved
    return result
