"""Sales order stages come from the order rows. Related documents explain and check them."""
import re
from collections import Counter
from datetime import date
from decimal import Decimal

from . import money, records, reports
from .comparison_texts import order_notes, order_overview, say
from .year_check import _valid

_DOCUMENTS = {
    "SHVc": ("OrderNr ShipDate Location", "ArtCode OrdRow Ship"),
    "RetVc": ("OrdNr TransDate SHNr", "ArtCode OrdRow Quant"),
    "IVVc": ("OrderNr InvDate InvType CredInv", "ArtCode OrdNr OrdRow Quant stp"),
}
_TYPES = {"1": "invoice", "2": "cash", "3": "credit", "4": "interest", "5": "prepay"}
_STAGES = ("closed", "empty", "none", "pending", "partial", "full", "unknown")


def source(spec):
    head = "SerNr OSFlag" if "order" in spec else "OSFlag SerNr"
    head += " Closed CustCode Addr0 OrdDate PlanShip PlanShipDate"
    if "order" in spec:
        head += " InvoiceToCode PRCode"
    return "ORVc", head.split(), "ArtCode Spec Quant Shipd1 Shipd2 Invd PlanShipRow PlanShipRowDate".split()


def headings(language, single):
    keys = ("item name ordered on delivered invoiced left" if single else
            "order customer date plan stage invoiced left days")
    return [say(language, "cmp.order." + k) for k in keys.split()]


def check_spec(spec, language):
    if "order" in spec:
        if len(spec) != 1:
            raise reports.SpecError(say(language, "cmp.order.combine"))
        if not re.fullmatch(r"[1-9][0-9]*", str(spec["order"]).strip()):
            raise reports.SpecError(say(language, "cmp.order.number"))
    if "customer" in spec and (not isinstance(spec["customer"], str) or not spec["customer"].strip()):
        raise reports.SpecError(say(language, "cmp.order.code"))
    if str(spec.get("late", False)).strip().lower() not in ("yes", "no", "true", "false", "1", "0", "on", "off"):
        raise reports.SpecError(say(language, "cmp.order.boolean"))


def _day(text):
    if match := re.fullmatch(r"(\d{1,2})\.(\d{1,2})\.(\d{4})", text):
        day, month, year = match.groups()
        text = f"{year}-{month.zfill(2)}-{day.zfill(2)}"
    return text if _valid(text) else ""


def _moved_stage(items):
    moved = [r["goods"] for r in items if r["done"] > 0]
    return "partial" if any(moved) else "unknown" if None in moved else "none"


def _analyse(rows, auto, dated, today):
    h = rows[0]
    items, waiting, plans, texts = [], [], [], []
    for i, r in enumerate(rows):
        code = r.get("ArtCode")
        q, on, done, inv = (Decimal(r.get(f) or 0) for f in ("Quant", "Shipd1", "Shipd2", "Invd"))
        if not code or q <= 0:
            continue
        item = dict(i=i, code=code, name=r.get("Spec", ""), q=q, on=on, done=done, inv=inv,
                    left=max(0, q - done), goods=True if auto is False else None)
        items.append(item)
        if item["left"]:
            waiting.append(item)
            text, typed = r.get("PlanShipRow", ""), r.get("PlanShipRowDate")
            plan = (typed if _valid(typed) else _day(text)) if dated else ""
            day = plan or (dated and not text and h.get("PlanShipDate"))
            if _valid(day):
                plans.append(day)
            elif raw := text or h.get("PlanShip") or r.get("PlanShipRowDate") or h.get("PlanShipDate"):
                texts.append(raw)
    held = money.total(max(0, r["on"] - r["done"]) for r in items)
    ahead = money.total(max(0, r["inv"] - r["done"]) for r in items)
    over = [r["i"] for r in items if max(r["done"], r["inv"]) > r["q"]]
    invoice = None
    if h.get("Closed") == "1" or not items:
        stage, ahead = ("closed" if h.get("Closed") == "1" else "empty"), 0
    else:
        stage = "full" if not waiting else "pending" if held else _moved_stage(items)
        invoice = ("zero" if not any(r["inv"] for r in items) else
                   "all" if all(r["inv"] >= r["q"] for r in items) else "some")
    first = min(plans, default="")
    late = max(0, (today - date.fromisoformat(first)).days) if first and invoice else 0
    return dict(h=h, n=h["SerNr"], items=items, waiting=waiting, held=held, ahead=ahead, over=over,
                stage=stage, invoice=invoice, first=first, texts=list(dict.fromkeys(texts)), late=late)


def _documents(o, rows, read, unread, update):
    h, n = o["h"], o["n"]
    docs, excluded, seen, deferred = [], [], set(), {}
    shipped, delivered, billed = Counter(), Counter(), Counter()
    for r in o["items"]:
        if r["goods"] is False:
            shipped[r["i"]] = delivered[r["i"]] = r["q"]

    def collect(reg, key, value, filters=None):
        fields, lines = _DOCUMENTS[reg]
        head = [key] + [f for f in fields.split() if f != key] + ["SerNr", "CustCode", "OKFlag", "Invalid"]
        for lineset in read(reg, head, lines.split(), value, filters):
            d = lineset[0]
            number = d["SerNr"]
            kind = {"SHVc": "delivery", "RetVc": "return"}.get(reg, _TYPES.get(d.get("InvType"), "other"))
            sale = kind in ("invoice", "cash")
            # A credit's type 3 row holds the invoice number in OrdRow. Only sales have order links.
            goods = [x for x in lineset if x.get("ArtCode") and
                     (x.get("stp", "1") in ("1", "32") if reg == "IVVc" else x.get("OrdRow", "").isdigit())]
            linked = [x for x in goods if x.get("OrdNr") == n] if reg == "IVVc" else goods
            if ((reg, number) in seen or (key == "InvDate" and not (sale and linked))
                    or (key == "CredInv" and kind != "credit")):
                continue
            # A different customer's return belongs to their excluded delivery, not a second order link.
            same = d.get("CustCode") == h.get("CustCode")
            if kind == "return" and not same and any(
                    x["kind"] == "delivery" and x["n"] == d.get("SHNr")
                    and x["h"].get("CustCode") == d.get("CustCode") for x in excluded):
                continue
            links = [(int(x["OrdRow"]) if x.get("OrdRow", "").isdigit() else -1, x) for x in linked]
            amount = "Ship" if reg == "SHVc" else "Quant"
            doc = dict(kind=kind, n=number, ok=d.get("OKFlag") == "1", h=d, day=d.get(fields.split()[1], ""),
                       qty=money.total(Decimal(x.get(amount) or 0) for x in goods),
                       others=sorted({x.get("OrdNr") for x in goods} - {None, "", "0", n}) if sale else [])
            if kind == "credit" and key == "OrderNr" and not same:
                deferred[number] = doc
                continue
            seen.add((reg, number))
            if (d.get("Invalid") == "1" or not h.get("CustCode") or (sale and not links)
                    or (not sale and not same and key != "CredInv")
                    or any(i < 0 or i >= len(rows) or rows[i].get("ArtCode", "").upper() != x["ArtCode"].upper()
                           for i, x in links)):
                excluded.append(doc)
                continue
            docs.append(doc)
            for i, x in links:
                qty = Decimal(x.get(amount) or 0)
                if sale:
                    billed[i] += qty
                elif kind == "delivery":
                    shipped[i] += qty
                    if doc["ok"]:
                        delivered[i] += qty
                elif kind == "return" and doc["ok"]:
                    shipped[i] -= qty
                    delivered[i] -= qty

    for register, (fields, _) in _DOCUMENTS.items():
        collect(register, fields.split()[0], n)
    # A full credit sets the invoiced quantity back to 0, and a collective invoice names the order only in its rows.
    credited = update is not False and not any(r["inv"] for r in o["items"]) and any(r["done"] for r in o["items"])
    if "IVVc" not in unread and (credited and not any(billed.values()) or
                                 any(r["inv"] and billed[r["i"]] < r["inv"] for r in o["items"])):
        if _valid(h.get("OrdDate")) and h.get("CustCode"):
            # The invoice's customer is the payer. The payer can have changed since, so ask for the other one too.
            found = len(docs)
            for customer in dict.fromkeys(filter(None, (h.get("InvoiceToCode"), h["CustCode"]))):
                if len(docs) == found:          # an invalid invoice does not count as found
                    collect("IVVc", "InvDate", h["OrdDate"] + ":", {"filter.CustCode": customer})
        else:
            unread.add("IVVc")
    sales = [d for d in docs if d["kind"] in ("invoice", "cash")]
    for d in sales:
        collect("IVVc", "CredInv", d["n"])
    excluded.extend(d for number, d in deferred.items() if ("IVVc", number) not in seen)
    # Credits lack order row links, so gross invoices cannot verify an adjusted quantity.
    adjusted = update is not False and any(d["kind"] == "credit" for d in docs)
    drift = []
    for r in o["items"]:
        i = r["i"]
        check_delivery = not unread.intersection(("SHVc", "RetVc")) and r["goods"] is not None
        if ((check_delivery and (shipped[i], delivered[i]) != (r["on"], r["done"]))
                or (not adjusted and "IVVc" not in unread and billed[i] != r["inv"])):
            drift.append(i)
    o.update(docs=docs, sales=sales, excluded=excluded, drift=drift, credit_adjusted=adjusted)


def _to_invoice(o, read, unread, setting):
    """Why this order makes no invoice though something is left to invoice, or that a closed one still does."""
    h = o["h"]
    if all(r["inv"] >= r["q"] for r in o["items"]):
        return []
    if h.get("PRCode"):
        return ["project"]
    customer, payer = h.get("CustCode", ""), h.get("InvoiceToCode") or h.get("CustCode", "")
    cards = {code: next(iter(read("CUVc", ["Code", "OnHoldFlag", "GroupInv"], span=code)), {})
             for code in dict.fromkeys((customer, payer)) if code and ":" not in code}
    why = ["onhold"] if any(card.get("OnHoldFlag") == "1" for card in cards.values()) else []
    if cards.get(payer, {}).get("GroupInv") == "1":
        why.append("group")
    if why or o["stage"] != "closed" or "CUVc" in unread or not all(c.get("Code") for c in cards.values()):
        return why
    # Undelivered goods are invoiced only when the setting allows an invoice before the delivery.
    return ["still"] if any(r["done"] > r["inv"] for r in o["items"]) or setting("MainStockBlock", "AllowInvBeforeShip") else []


def _overview(orders, today, dated, only_late, language, update):
    orders.sort(key=lambda o: (-o["late"], _STAGES.index(o["stage"]), o["h"].get("OrdDate", ""), int(o["n"])))
    counts, steps, shown = Counter(), set(), []
    for o in orders:
        stage, inv, day = o["stage"], o["invoice"], o["h"].get("OrdDate", "")
        group = ("done" if inv == "all" else "unbilled") if stage == "full" else stage
        counts[group] += 1
        if o["late"]:
            counts["past"] += 1
        elif dated is not None and o["waiting"] and not o["first"]:
            if o["texts"]:
                counts["text"] += 1
            else:
                counts["undated"] += 1
                counts["old"] += _valid(day) and (today - date.fromisoformat(day)).days > 30
        steps.add(inv if stage == "full" else stage)
        if inv == "zero" and update is not False:
            steps.add("credit_possible")
        if not only_late or o["late"]:
            shown.append(o)
    return order_overview(language, shown, counts, steps, len(orders), only_late and dated is False)


def run(reader, orders, spec, language, hr_gate, today):
    from . import comparisons as cmp

    single, unread = "order" in spec, set()
    header = headings(language, single)

    def read(reg, head, lines=(), span=None, filters=None):
        names = head + list(lines)
        if reader.remaining() > 0 and not (hr_gate(register=reg) or records._read_refusal(reg, head[0], names)
                                           or cmp._listing(reader.session, reg, names)):
            result = cmp._read(reader, cmp.ORDER_STATUS, reg, head, list(lines), spec, language,
                               period=span, filters=filters)
            if isinstance(result, list) and (result or not reg.endswith("Block")):
                return result
        unread.add(reg)
        return []

    def setting(reg, field):
        block = read(reg, [field])
        return block[0].get(field) == "1" if block else None

    auto = setting("MainStockBlock", "DelivPlainItems")
    dated = setting("PlanDeliveryBlock", "FieldType")
    update = setting("OrdSettBlock", "CredIVUpdateOR")
    results = [_analyse(rows, auto, dated, today) for rows in orders]
    if auto:
        # Detail checks each counted row against deliveries. Only moved rows can decide a partial stage.
        needed = [o for o in results if single or o["stage"] == "unknown"]
        codes = {r["code"] for o in needed for r in o["items"] if single or r["done"] > 0}
        types = {}
        for code in sorted(codes) if len(codes) <= 50 else [None]:
            if "INVc" in unread:
                break
            for item in read("INVc", ["Code", "ItemType"], span=code):
                if (kind := item.get("ItemType", "0")) in ("0", "1", "2", "3"):
                    types[item["Code"].upper()] = kind in ("1", "2")
        if any(code.upper() not in types for code in codes):
            unread.add("INVc")
        for o in needed:
            for item in o["items"]:
                item["goods"] = types.get(item["code"].upper())
            if o["stage"] == "unknown":
                o["stage"] = _moved_stage(o["items"])
    if single:
        o = results[0]
        _documents(o, orders[0], read, unread, update)
        o["to_invoice"] = _to_invoice(o, read, unread, setting)
        notes = order_notes(language, o, unread, update)
        table = [[r["code"], r["name"], *(float(r[k]) for k in ("q", "on", "done", "inv", "left"))]
                 for r in o["items"]]
    else:
        table, notes = _overview(results, today, dated, reports._typed(spec.get("late"), "boolean"), language, update)
        notes.extend(say(language, "cmp.order.unread", reg=reg) for reg in sorted(unread))
    return header, [dict(zip(header, row)) for row in table], notes
