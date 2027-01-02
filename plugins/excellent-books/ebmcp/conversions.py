"""Approved, one-shot Books conversions. Only a read-back can establish what was made."""

import re
from collections import Counter
from datetime import date
from decimal import Decimal
from xml.etree import ElementTree

from . import approval, approvals, audit, changes, control, customer_lines, documents, erp, unfinished_write, write_outcome, year_check
from .preview_texts import message, quotation_nothing, render


_NUMBER = re.compile("[1-9][0-9]*")
_QUOTATION_INVOICE = ("QTVc", "IVVc")
_LINK = {("QTVc", "ORVc"): "QuoteNr", _QUOTATION_INVOICE: "QTNr", ("IVVc", "IVVc"): "CredInv",
         ("ORVc", "SHVc"): "OrderNr", ("ORVc", "IVVc"): "OrderNr"}
_HEADER = ("CustCode", "CustName", "Addr0", "CurncyCode", "Sum4")
_ROW = ("ArtCode", "Spec", "Quant", "UnitCode", "Ship", "Price", "vRebate", "Sum", "VATCode")
_DELIVERY_COMPLETE = "Nothing to deliver on this order."
_NOTHING = ("Books made nothing and gave no reason. Usually everything on the order "
            "is already delivered or invoiced.")
_HOLD = ("Books made no invoice and gave no reason. {contact} is on hold in Excellent Books, and Books "
         "makes no invoice from an order until the hold is taken off.")
_UNCERTAIN = ("The new document could not be verified. Check the linked documents in "
              "Excellent Books before planning another change.")


class _Gone(changes.ChangeError):
    """No such document: deleted, or never there."""


def _document(session, register, number):
    if not documents._link_allowed(register):
        raise changes.ChangeError(f"Cannot read {register} to check the conversion.")
    reply = session.rest_get(f"/{register}/{number}")
    if reply.status == 404:
        raise _Gone(f"No {register} record {number} was found.")
    root = erp.link_data(reply, session.company)
    records = erp.records_with_lines(reply.body, register)
    elements = root.findall(".//" + register)
    if len(records) != 1 or len(elements) != 1 or root.get("register", register) != register:
        raise changes.ChangeError(f"Could not identify {register} {number} in Excellent Books.")
    header, rows = records[0]
    # A repeated header field (or text that looks like one) is not evidence of identity.
    for field in (*_HEADER, "SerNr", "OrderNr", "QuoteNr", "QTNr", "Closed", "Invalid", "Rejected",
                  "RejectedFlag", "OKFlag", "InvType", "CredInv", "InvoiceToCode", "OrgCust"):
        values = elements[0].findall(field)
        if len(values) > 1 or elements[0].findtext(field, "").strip() != header.get(field, ""):
            raise changes.ChangeError(f"Could not verify {field} on {register} {number}.")
    if header.get("SerNr") != number or not header.get("CustCode"):
        raise changes.ChangeError(f"Could not verify the number and customer on {register} {number}.")
    raw, = erp._elements(reply.body, register)
    return header, rows, changes.fingerprint(header, rows, raw)


def _orders(header):
    order = documents._number_key(header.get("OrderNr", ""))
    if order in ("", "0", "-1"):
        return ()
    if not _NUMBER.fullmatch(order):
        raise changes.ChangeError("The quotation's order number could not be checked.")
    return (order,)


def _linked(session, target, number):
    if not documents._link_allowed(target):
        raise changes.ChangeError(f"Cannot check linked documents in {target}.")
    field = documents._LINK_SEARCHES["ORVc"][target]
    rows = documents._indexed_links(session, target, field, number, 30, complete=True)
    if any(not _NUMBER.fullmatch(key) or documents._number_key(parent) != number
           for key, parent in rows):
        raise changes.ChangeError("Books returned an incomplete or unrelated document link.")
    return tuple(sorted(key for key, _ in rows))


def _credits(session, number):
    """Credit notes that name this invoice, drafts included. An invalidated one credits nothing."""
    if not documents._link_allowed("IVVc"):
        raise changes.ChangeError("Cannot check linked credit notes in IVVc.")
    span = f"{number}:{number}"
    reply = session.rest_get("/IVVc", sort="CredInv", range=span, timeout=30,
                             fields="SerNr,InvType,CredInv,Invalid")
    root = erp.link_data(reply, session.company)
    if (root.get("register", "IVVc") != "IVVc" or root.get("sort") != "CredInv"
            or root.get("range") not in (number, span)):
        raise changes.ChangeError(f"Could not check the credit notes for invoice {number}.")
    credits = []
    for row in root:
        key = row.findtext("SerNr", "").strip()
        if (row.tag != "IVVc" or not _NUMBER.fullmatch(key)
                or any(len(row.findall(field)) != 1 for field in ("SerNr", "InvType", "CredInv"))
                or documents._number_key(row.findtext("CredInv")) != number
                or row.findtext("InvType").strip() != "3"):
            raise changes.ChangeError(f"Could not verify a credit note for invoice {number}.")
        if row.findtext("Invalid", "").strip() != "1":
            credits.append(key)
    return tuple(sorted(credits))


def _quotation_links(session, number):
    """QTNr is not indexed. Keep even invalidated numbers for the new-number check."""
    links = {"ORVc": set(), "IVVc": set()}
    for register, key, company in session.record_links("QTVc", number):
        if register in links and company in ("", session.cfg.company):
            if not _NUMBER.fullmatch(key):
                raise changes.ChangeError("Invalid linked document number.")
            links[register].add(key)
    return {reg: tuple(sorted(keys)) for reg, keys in links.items()}


def _made(session, register, field, number, keys):
    """{key: header} of these documents that exist and name this quotation. A person can link any other document by hand."""
    found = {}
    if len(keys) > 20:
        raise changes.ChangeError("Too many linked documents.")
    for key in keys:
        try:
            header = _document(session, register, key)[0]
        except _Gone:
            continue
        if header.get("Invalid", "0") != "1" and documents._number_key(header.get(field, "")) == number:
            found[key] = header
    return found


def _own_invoices(session, number, links, rows):
    """Books writes the invoice on the quotation's rows. Older ones have no link, and a row holds only the last invoice."""
    on_rows = [key for r in rows.values() if _NUMBER.fullmatch(key := documents._number_key(r.get("Invoiced", "")))]
    return _made(session, "IVVc", "QTNr", number, dict.fromkeys([*links["IVVc"], *on_rows]))


def _check_quotation(session, number, orders, rows, language):
    try:
        links = _quotation_links(session, number)
        invoices = _own_invoices(session, number, links, rows)
        orders = [*_made(session, "ORVc", "QuoteNr", number, dict.fromkeys([*orders, *links["ORVc"]]))] if not invoices else ()
    except (control.Stopped, erp.SignInAgain, erp.CompanyAccessError):
        raise
    except (changes.ChangeError, erp.ErpError, OSError) as exc:
        raise changes.ChangeError(render(message("quotation_links", number=number), language)) from exc
    reasons = []
    for key, invoice in invoices.items():
        kind = "quotation_confirmed" if invoice.get("OKFlag") == "1" else "quotation_draft"
        reasons.append(render(message(kind, number=number, invoice=key), language))
    if reasons:  # Never suggest invoicing an order when there is already an invoice.
        raise changes.ChangeError(" ".join(reasons))
    if orders:
        why = render(message("quotation_order", number=number, order=orders[0]), language)
        raise changes.ChangeError(f'{why} from_record="ORVc:{orders[0]}"')
    if any(r.get("InvAfter", "") > date.today().isoformat() for r in rows.values()):      # Books leaves such rows out
        raise changes.ChangeError(render(message("quotation_later", number=number), language))
    return links


def _snapshot(session, source, number, target, language=None):
    header, rows, digest = _document(session, source, number)
    links = {"ORVc": ()} if source == "QTVc" else {}
    if (source, target) == _QUOTATION_INVOICE:
        links = _check_quotation(session, number, _orders(header), rows, language)
    elif source == "QTVc" and (orders := _orders(header)):
        raise changes.ChangeError(f"Quotation {number} already has order {orders[0]}.")
    for field in ("Closed", "Invalid", "Rejected", "RejectedFlag"):
        if header.get(field, "0") != "0":
            if source == "QTVc" and field == "Rejected" and header[field] == "2":
                continue        # accepted by the customer; an order made from it is in OrderNr, checked above
            raise changes.ChangeError(f"{source} {number} cannot be used because {field} is set.")
    if source == "IVVc":
        if documents._number_key(header.get("InvType", "")) == "3":
            raise changes.ChangeError(f"Invoice {number} is itself a credit note.")
        if header.get("OKFlag") != "1":
            raise changes.ChangeError(
                f"Invoice {number} is not confirmed, so it needs no credit note. Change it, or "
                "confirm it first if it must be credited.")
        links[target] = _credits(session, number)
        if links[target]:
            raise changes.ChangeError(
                f"Invoice {number} already has credit notes {', '.join(links[target])}. "
                "If a draft exists, change or approve it. For the part left, plan a credit note "
                f"in IVVc with InvType 3, CredInv {number} and rows with positive quantities and prices.")
    return header, rows, digest, links


def _order_links(session, number, target):
    links = {}
    for reg in documents._LINK_SEARCHES["ORVc"]:
        try:
            links[reg] = _linked(session, reg, number)
        except (changes.ChangeError, erp.ErpError, OSError):
            if reg == target:
                raise
            links[reg] = None               # the other register only informs the preview
    return links


def _fields(values, names):
    return [{"field": key, "value": values[key]} for key in names if key in values]


def _customer_lines(session, source, number, register, header, preview):
    """What the plan says about the customer. A delivery and a credit note add no debt."""
    if (source, register) == _QUOTATION_INVOICE:
        # Books bills the payer on the quotation, never the one on the card, and does not check the credit limit.
        lines = customer_lines.lines(session, register, header["CustCode"], None, payer=header.get("InvoiceToCode", ""),
                                     from_order=True, total=customer_lines.document_total(header), preview=preview)
        return [{**w, "msg": {"hold_from_order": "hold_from_quotation", "debt_limit_order": "debt_limit_with"}.get(w["msg"], w["msg"])}
                for w in lines]
    if (source, register) not in (("ORVc", "IVVc"), ("QTVc", "ORVc")):
        return []
    invoice = register == "IVVc"
    # The header does not say how much of a partly invoiced order is left.
    started = invoice and header.get("InvFlag", "0") != "0"
    return customer_lines.lines(session, register, header["CustCode"], None, payer=header.get("InvoiceToCode", ""),
                                record_id=number if invoice else "", from_order=invoice,
                                total=None if started else customer_lines.document_total(header), preview=preview)


def _part(header, rows):
    """The rows of an order that the invoice will not have whole: (item, on the invoice, ordered). Measured on 1381 (orders 430 to 434 and
    their invoices): the delivered goods not yet invoiced, or all the ordered ones with "Invoice Before Delivery"."""
    every = header.get("InvBeforeShip", "0") == "1" and header.get("ShipFlag", "0") != "1"
    out = []
    for row in rows.values():
        ordered, delivered, invoiced = (Decimal(row.get(k) or 0) for k in ("Quant", "Shipd2", "Invd"))
        left = (ordered if every else delivered) - invoiced
        if row.get("ArtCode") and left != ordered:
            out.append((row["ArtCode"], f"{left.normalize():f}", f"{ordered.normalize():f}"))
    return out


def _number(row, field):
    return Decimal(row.get(field) or 0)


def left_to_deliver(row):
    """An unconfirmed delivery counts too: Books takes its quantity off the row at once."""
    return max(_number(row, "Quant") - _number(row, "Shipd1"), Decimal(0)) if row.get("ArtCode") else Decimal(0)


_RESERVED = "SerNr ArtCode Donef FromLocation IntoLocation FromFileName FromSerNr ToFileName Quant QuantDone"


def _held(reservations, code, place, order):
    """What the stock reservations of other orders keep from this one, also when it is reserved itself (measured 2026-12-26: 467 to 470).
    None = not known. A reservation of stock always names the warehouse it goes to; the others wait for a purchase.
    Books gives the two types as words in its own language: measured in English only."""
    if reservations is None:
        return None
    held, mine = Decimal(0), False
    for r in reservations:
        if (r.get("ArtCode", "").upper() != code or r.get("Donef") == "1" or not r.get("IntoLocation")
                or place not in (";;;", r.get("FromLocation", ""))):
            continue
        if r.get("ToFileName") != "Stock":
            return None
        if r.get("FromSerNr") == order and (source := r.get("FromFileName", "")) != "Internal Order":
            if source not in ("", "Sales Order"):          # Books in another language
                return None
            mine = True
        else:
            held += _number(r, "Quant") - _number(r, "QuantDone")
    return None if mine and held else held          # with one of its own, Books counts only the older ones


def add_quantities(session, drafts):
    """Say in each preview when the delivery will not have the whole order. Measured on 1381, write recipes section 23: what is
    on no delivery yet, but not more than the warehouse has. "?" = the stock could not be read, or a structured item."""
    books = customer_lines._Books(session, customer_lines.CHECK_SECONDS)
    codes = {row["ArtCode"] for draft in drafts for row in draft.source[1].values() if row.get("ArtCode")}

    def read(register, fields, **more):
        try:
            return year_check._read(books.reader, register, fields, {}, "en", optional=True, **more)
        except (control.Stopped, erp.SignInAgain, erp.CompanyAccessError):
            raise
        except Exception:
            return None

    blocks = read("MainStockBlock", "MainStock dontAllowOvership DelivPlainItems UpdateAvailable")
    kinds = {r.get("Code", "").upper(): r.get("ItemType", "0") for r in read("INVc", "Code ItemType", codes=codes) or []}
    status = read("ItemStatusVc", "Code Location Instock InShipment RsrvQty StockRsrvQty", codes=codes)
    stock = {(r.get("Code", "").upper(), r.get("Location", "")): r for r in status or []}
    reserved = read("StockReservVc", _RESERVED) if any(_number(r, "StockRsrvQty") for r in stock.values()) else []
    rule = (blocks or [{}])[0]
    on_create, whole, taken = rule.get("UpdateAvailable") == "1", rule.get("dontAllowOvership") == "2", Counter()
    unknown = set()                         # what an order before it takes from here is not known
    for draft in drafts:
        header, rows = draft.source
        parts, own, unsure = [], Counter(), set()          # Books compares the rows of one delivery by their own warehouse, blank included
        for row in rows.values():
            code, ordered, left = row.get("ArtCode", "").upper(), _number(row, "Quant"), left_to_deliver(row)
            kind, expected = kinds.get(code), left
            if not code or not ordered:
                continue
            if kind in ("0", "3") and rule.get("DelivPlainItems") == "1":
                expected = Decimal(0)       # Books delivers plain and service items by itself: not on this delivery
            elif left and kind == "1" and not whole and blocks is not None and status is not None:
                place = code, row.get("Location") or header.get("Location") or ";;;"        # no warehouse: the sum of all of them
                have = stock.get(place, {})
                held = None if place in unknown else _held(reserved, *place, header["SerNr"]) if reserved or _number(have, "StockRsrvQty") else 0
                expected = None if held is None else min(left, max(Decimal(0), _number(have, "Instock") - held - own[place] - taken[place]
                    - (_number(have, "InShipment") if on_create else 0) - (0 if header.get("Reserved") == "1" else _number(have, "RsrvQty"))))
                own[place] += expected or 0
                if expected is None:
                    unsure.add(place)
            elif left and (kind not in ("0", "1", "3") or blocks is None or status is None and not whole):
                expected = None
            if expected != ordered:
                parts.append(f"{row['ArtCode']}: {'?' if expected is None else f'{expected.normalize():f}'} / {ordered.normalize():f}")
        if on_create:                       # otherwise an unconfirmed delivery leaves the stock to the next one
            for (code, place), quantity in own.items():
                for spot in {";;;", rule.get("MainStock", "") if place == ";;;" else place}:
                    taken[code, spot] += quantity
                    if (code, place) in unsure:
                        unknown.add((code, spot))
        if parts:
            draft.preview["warnings"].insert(1, message("delivery_part", rows="; ".join(parts)))


def plan(session, store, register, from_record, language):
    drawn = draft(session, register, from_record, language)
    if isinstance(drawn, dict):
        return drawn                            # stopped by the control file
    return changes._issue_change(session, store, *drawn[:3], None, drawn.before, approving=False)


def draft(session, register, from_record, language):
    """One checked conversion, not issued yet."""
    source, _, number = from_record.partition(":")
    if (source, register) == ("POVc", "PUVc"):
        raise changes.ChangeError("For one purchase order use plan_goods_receipt with purchase_order. records plans the receipts of 2 to 10 orders.")
    if (source, register) not in erp.CONVERSIONS or not _NUMBER.fullmatch(number):
        raise changes.ChangeError("Give QTVc:<number> for an ORVc order or IVVc invoice, ORVc:<number> for "
                                  "a SHVc delivery or IVVc invoice, or IVVc:<number> for a credit note in IVVc.")
    if session.system_version is None and not session.cookie:
        session.login()
    build = session.system_version
    if not erp.supports_1381(build):
        if source == "IVVc":
            raise changes.ChangeError("Creating a credit note with from_record requires Books 8.5.56.1381 or newer. "
                                      "On older builds, use IVVc without from_record. Use InvType 3. "
                                      "Set CredInv to the invoice number. Use positive quantities and prices on the lines.")
        raise changes.ChangeError("This requires Books 8.5.56.1381 or newer. Make the document "
                                  "in Excellent Books itself.")
    if refused := control.register_refusal(register, write=True):
        return refused
    changes._register(register)
    changes._check_write_crash(session, register)
    if not changes._listing(session, register)[1]:
        raise changes.ChangeError(f"The field listing for {register} is unavailable.")
    try:
        header, rows, digest, links = _snapshot(session, source, number, register, language)
        if source == "ORVc":
            links = _order_links(session, number, register)
    except (control.Stopped, erp.SignInAgain, erp.CompanyAccessError):
        raise
    except (erp.ErpError, OSError) as exc:
        raise changes.ChangeError("Could not check the source and its linked documents in Books.") from exc
    if session.system_version != build:
        raise changes.ChangeError("The Books build changed. Plan the document again.")

    if (source, register) == _QUOTATION_INVOICE:
        warnings = [message("quotation_invoice")]
    else:
        warnings = [message("conversion_credit" if source == "IVVc" else "conversion")]
    if (source, register) == ("QTVc", "ORVc"):      # only a warning: an order can be wanted for the delivery
        try:
            warnings += [message("quotation_invoiced", number=number, invoice=key)
                         for key in _own_invoices(session, number, _quotation_links(session, number), rows)]
        except (control.Stopped, erp.SignInAgain, erp.CompanyAccessError):
            raise
        except (changes.ChangeError, erp.ErpError, OSError):
            pass
    if source in ("ORVc", "QTVc"):
        review = approvals.review(session, source, number, False, language, conversion=True)
        if isinstance(review, dict):
            return review
        warnings += review
    if source == "IVVc":
        warnings += changes.credit_stock_warning(session, number, header.get("TransDate", ""))
    if (source, register) == ("ORVc", "IVVc") and (part := _part(header, rows)):
        warnings.append(message("conversion_part", rows="; ".join(f"{code}: {left} / {ordered}" for code, left, ordered in part))
                        if any(left != "0" for _, left, _ in part) or len(part) < sum("ArtCode" in r for r in rows.values())
                        else message("conversion_empty"))
    if source == "ORVc":
        warnings.append(message("conversion_links", **{
            name: "?" if links[reg] is None else ", ".join(links[reg]) or "–"
            for name, reg in (("deliveries", "SHVc"), ("invoices", "IVVc"))}))
    names = {}
    warnings += _customer_lines(session, source, number, register, header, names)
    fields = [{"field": _LINK[source, register], "value": number}, *_fields(header, _HEADER)]
    if source == "IVVc":
        fields.append({"field": "InvType", "value": "3"})
    preview = {"status": "planned", "register": register, "action": "create",
               "fields": fields,
               "lines": [{"line": n, "fields": _fields(row, _ROW)} for n, row in rows.items()],
               "warnings": warnings, "note": approval.APPLY_NOTE, **names}
    payload = {"register": register, "record_id": "", "from_record": from_record,
               "links": links, "preview_language": language, "system_version": build,
               **unfinished_write.plan_identity(session)}
    path = erp.conversion_url(session.cfg, source, register, number).removeprefix(session.cfg.origin)
    return changes.Draft(preview, payload, (("GET", path, ""),), digest, False, (header, rows))


def _reply(response):
    """The number Books gives, or "" for a measured "nothing made". Anything else proves nothing."""
    if response is None or response.status != 200:
        raise ValueError("No usable conversion reply")
    root = ElementTree.fromstring(response.text)
    entries = list(root)
    # Exactly what Books sends (measured 12-23): <data><res newdata='736' errstr=""></res></data>
    if (root.tag != "data" or [e.tag for e in entries] != ["res"] or len(entries[0])
            or "newdata" not in entries[0].attrib):
        raise ValueError("Missing or ambiguous conversion reply")
    reason = entries[0].get("errstr", "").strip()
    # An unrecognized diagnostic can be an access refusal. It must keep the marker.
    measured = reason in ("", _DELIVERY_COMPLETE)
    if not measured and erp.withholds_books_wording():
        reason = erp.WITHHELD
    return entries[0].get("newdata").strip(), reason, measured


def _links_now(session, source, number, target):
    if (source, target) == _QUOTATION_INVOICE:
        return _quotation_links(session, number)[target]
    if source == "QTVc":
        return _orders(_document(session, source, number)[0])
    if source == "IVVc":
        return _credits(session, number)
    return _linked(session, target, number)


def _right_customer(session, source, target, original, header):
    """An invoice from an order goes to the order's payer and names the order's customer in OrgCust.
    Without a card for the payer Books invoices the order's customer."""
    billed, customer, payer, ordered = (value.casefold() for value in (
        header["CustCode"], original["CustCode"], original.get("InvoiceToCode", ""), header.get("OrgCust", "")))
    if target != "IVVc" or source == "IVVc" or payer in ("", customer):
        return billed == customer
    if billed == customer:
        return customer_lines.has_no_card(session, original["InvoiceToCode"])
    return billed == payer and ordered == customer


def _verify(session, source, number, target, original, before, sequence, response):
    """`created` needs the number in Books' own reply: a new link alone can be another user's document."""
    key, reason, measured = _reply(response)
    quotation = (source, target) == _QUOTATION_INVOICE
    if not key:
        if _links_now(session, source, number, target) != before:
            raise ValueError("The links changed although Books reported no new document")
        # A delivery diagnostic is never evidence about a credit note or quotation invoice.
        measured = not reason if source == "IVVc" or quotation else measured
        proven = measured and changes._unchanged_sequence(session, target, sequence)
        note = reason or _NOTHING
        if source == "IVVc":
            note = "Books made no credit note." if proven else reason or _UNCERTAIN
        if quotation and not reason:
            held = ", ".join(customer_lines.on_hold(session, dict.fromkeys(
                filter(None, (original["CustCode"], original.get("InvoiceToCode")))))) if proven else ""
            return {"status": "refused", "note": quotation_nothing(held, "en") if proven else _UNCERTAIN,
                    **({"quotation_nothing": True} if proven else {}),
                    **({"conversion_hold": held} if held else {}),
                    "proof": write_outcome.WRITE_SEQUENCE_PROOF if proven else write_outcome.MESSAGE_PROOF}
        held = ""
        if (source, target) == ("ORVc", "IVVc") and not reason:
            held = ", ".join(customer_lines.on_hold(session, dict.fromkeys(
                filter(None, (original["CustCode"], original.get("InvoiceToCode"))))))
        return {"status": "refused", "note": _HOLD.format(contact=held) if held else note,
                **({"conversion_hold": held} if held else {}),
                "proof": write_outcome.WRITE_SEQUENCE_PROOF if proven else write_outcome.MESSAGE_PROOF,
                **({"conversion_nothing": True} if proven and source in ("ORVc", "IVVc") else {})}
    if not _NUMBER.fullmatch(key) or key in before:
        raise ValueError("No unique new number")
    header, rows, _ = _document(session, target, key)
    if (documents._number_key(header.get(_LINK[source, target], "")) != number
            or not _right_customer(session, source, target, original, header)
            or (header.get("OKFlag") or "0") != "0"):      # Books leaves a zero field out
        raise ValueError("Could not verify the new unconfirmed document")
    if source == "IVVc" or quotation:
        if (header.get("InvType") != ("1" if quotation else "3") or header.get("Invalid", "0") != "0"
                or quotation and header.get("OrderNr", "0") not in ("", "0")
                or header.get("CurncyCode") != original.get("CurncyCode")
                or documents._decimal(header.get("Sum4", "0")) != documents._decimal(original.get("Sum4", "0"))):
            raise ValueError("Could not verify the whole invoice or credit note")
    return {"status": "created", "record_id": key, "confirmed": False,
            **({"warnings": [reason], "from_record": f"QTVc:{number}"} if quotation and reason else {}),
            "rows": [{"line": n, **{k: row[k] for k in _ROW if k in row}} for n, row in rows.items()],
            "total": header.get("Sum4"), "currency": header.get("CurncyCode"),
            "note": "The new document was read back from Excellent Books. It is not confirmed."}


def _unverified(session, source, number, target, before, response):
    """Name what is new on the source, so the person knows where to look. It proves nothing."""
    result = {"status": "unverified", "note": _UNCERTAIN}
    try:
        found = sorted(set(_links_now(session, source, number, target)).difference(before))
    except Exception:
        try:
            found = [key] if _NUMBER.fullmatch(key := _reply(response)[0]) and key not in before else []    # the number that Books itself returned
        except Exception:
            found = []
    return {**result, "conversion_found": found} if found else result


def _convert(session, approved, plan, target):
    source, number = plan.payload["from_record"].split(":")
    method, path, _ = plan.envelope.writes[0]       # one of several records has its own slice of the approval
    try:
        changes._check_write_crash(session, target)
        sequence = changes._server_sequence(session, target)    # before the last look: nothing slow between that and the request
        if source in ("ORVc", "QTVc"):
            try:
                review = approvals.review(session, source, number, False, plan.payload["preview_language"],
                                          conversion=True, dispatch=True)
            except Exception as exc:
                return {"status": "not_attempted", "note": write_outcome.before_write_why(exc, write_outcome.NOT_SENT)}
            if isinstance(review, dict):
                return {"status": "not_attempted", "note": review["why"], "from_record": plan.payload["from_record"],
                        **{k: review[k] for k in ("approval", "people", "next") if k in review}}
        # The order can change during the link searches. Read it last.
        order_links = _order_links(session, number, target) if source == "ORVc" else {}
        header, _, digest, links = _snapshot(session, source, number, target, plan.payload["preview_language"])
        links.update(order_links)
    except Exception as exc:
        if (source == "IVVc" or (source, target) == _QUOTATION_INVOICE) and isinstance(exc, changes.ChangeError):
            return {"status": "not_attempted", "note": f"{exc} Nothing was sent."}
        return {"status": "not_attempted", "note": "The source or its links could not be verified. "
                "Nothing was sent. Plan the change again."}
    if digest != plan.envelope.before or links[target] != plan.payload["links"][target]:
        return {"status": "not_attempted", "note": "The source or its links changed. "
                "Nothing was sent. Plan the change again."}
    try:
        reply = session.request(session.cfg.origin + path, method=method, approved=approved)
    except erp.NotSent as exc:
        return {"status": "not_attempted", "note": write_outcome.not_sent_why(exc)}
    except (erp.WriteConnectionLost, erp.DesktopWriteTimeout, erp.RedirectRefused, OSError):
        reply = None
    try:
        return _verify(session, source, number, target, header, links[target], sequence, reply)
    except Exception:
        return _unverified(session, source, number, target, links[target], reply)


def execute(session, approved, plan):
    target = plan.payload["register"]
    try:
        result = _convert(session, approved, plan, target)
    except Exception:
        # A failed check after dispatch proves nothing. Keep the marker and audit the uncertainty.
        result = {"status": "unverified", "note": _UNCERTAIN}
    result["register"] = target
    if plan.payload["from_record"].startswith("IVVc:"):
        result["credit_note"] = True
    status = result["status"]
    audit.record("apply_record_change", register=target, lines=len(result.get("rows", ())),
                 outcome={"created": "ok", "not_attempted": "failed"}.get(status, status),
                 document=result.get("record_id") if isinstance(session, erp.HostedSession) else None,
                 **audit.approval_facts(approved))
    return result
