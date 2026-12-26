"""Which sales orders are delivered and not invoiced yet, and what the invoice from each order will have.

Design: docs/superpowers/specs/2026-12-25-1.0.89-design.md, part D. Measured on the demo: the invoice has the delivered goods
that are not invoiced. With "Invoice Before Delivery" on an order that is not fully delivered it has all the ordered goods.
An unconfirmed invoice already counts as invoiced on the order, so such orders are found from the unconfirmed invoices.
"""
import re
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from functools import partial

from . import erp, reports, stock_answers
from . import purchase_rises as rises
from .comparison_texts import amount_text, decimal_sign, say
from .ledger_check import _value
from .money_ahead import _open
from .payment_reminders import _spans
from .quotations import _days
from .year_check import _read, _show, _valid, time_limit

ID = "MCP/orders-to-invoice"
OLD = 60                # days: an older order can be a forgotten one, or one that nobody closed
_READY = 10             # invoices in one call (changes.MAX_RECORDS)
_NAMED = 5
_DELIVERY_SECONDS = 45
_PAYERS, _DEBT_SECONDS = 5, 20         # up to 5 payers: their open invoices only, not those of the whole company
_ZERO = Decimal(0)
_HEAD = "CustCode Addr0 OrdDate InvoiceToCode PRCode InvBeforeShip ShipFlag CurncyCode InclVAT Sum1 Sum3 Sum4 BaseSum4 DownPaySent DownPayRedcd"
_ROWS = "ArtCode Quant Shipd2 Invd Price PriceFactor vRebate Sum VATCode"
_CARD = "Code OnHoldFlag blockedFlag GroupInv ExcTelemaEDIFlag ExcEDI3DocFlag"

_NOT_BILLED = (r"(not (yet )?(been )?(invoiced|billed)|no invoice|without (an? )?invoice|un-?invoiced|unbilled|(to|not|never) (be )?invoiced?|forg\w+ to (invoice|bill)|"
               r"ready (to|for) (be )?invoic\w+|can (i|we|be) (now )?invoiced?|still to (be )?invoiced?|"
               r"oota(?:b|vad) (?:veel )?(?:arvet|arveldamist)|arveldamata|arveta|(pole|ei ole|mitte|tegemata|puudu\w*)\b.*\b\w*arve(t|ks|ldatud)?|arve(t|d)? (on )?(veel )?(tegemata|puudu|saatmata|koostamata)|saab arve\w*)")
_ALL_BILLED = r"\bkas kõik\b.*\barveldatud\b|\b(is|are|have) (all|every)\b.*\binvoiced\b"
_MAKE = (r"\b(make|create|prepare|write|do)\b.*\binvoices?\b.*\b(deliver\w*|shipped|open|all)\b.*\borders\b|\binvoice (all |the |our )*(delivered|shipped) (sales )?orders\b|"
         r"\b(tee|teeme|koosta|loo)\b.*\barved?\b.*\b(tarnitud|lähetatud|kõigi\w*)\b|\b(tee|teeme|koosta|loo)\b.*\b(tarnitud|lähetatud)\b.*\barved?\b|\barvelda\b.*\btellimus")
_GOODS = r"\b(orders?|deliver(ed|y|ies)|shipped|shipments?|(müügi)?tellimus\w*|tarnitud|tarni\w*|lähet\w*|välja saat\w*)\b"
_GO = rf"^(?=.*{_GOODS})(?=.*(\b{_NOT_BILLED}\b|{_ALL_BILLED}))|{_MAKE}"
_OTHER = (r"\b(purchas\w*|suppliers?|vendors?|received|receipts?|contracts?|service orders?|projects?|quotations?|quotes?|offers?|e-?invoices?|"
          r"customers? (without|with no|have no|have not|haven't|not)|value of (all |the |our )*open|undelivered|not (yet )?(been )?(delivered|shipped)|before delivery|"
          r"how (do|to|can|should) (i|we|you|to)|why|where|as of|on \d+|(orders?|deliver(y|ies)|invoices?|customer) (no\.? ?|nr\.? ?)?\d+|unconfirmed|not confirmed|journal|payments?|paid|unpaid|"
          r"ostu\w*|tarnija\w*|hankija\w*|leping\w*|teenus\w*tellimus\w*|projekt\w*|pakkumi\w*|e-arve\w*|klien\w*,? kell?el\w* (pole|ei ole)|lähetamata|tarnimata|enne lähetust|"
          r"kuidas|miks|kus|seisuga|(tellimus\w*|lähetus\w*|arve\w*) (nr\.? ?)?\d+|kinnitamata|päevaraamat\w*|tasumata|maksmata|laekum\w*|laosissetulek\w*)\b")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return bool(re.search(_GO, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.toinvoice." + key, **values)


def entry(make, rid):
    spec = {key: dict(type=kind, label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et")))
            for key, kind in (("customer", "string"), ("days", "integer"))}
    doc = make(rid, "modSO", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _GO, spec)
    doc["verified"]["spec"] = {}
    return doc


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def headings(language, spec):
    return [say(language, "cmp.order.order"), say(language, "cmp.column.customer"), say(language, "cmp.column.customer_name"),
            *(_text(language, k) for k in ("first", "waiting", "delivered", "invoice")), say(language, "cmp.lasts.remark")]


def check_spec(spec, language, today):
    try:
        if _days(spec.get("days", 0)) < 0:
            raise ValueError
    except ValueError:
        raise reports.SpecError(_text(language, "bad")) from None
    if "customer" in spec and not str(spec["customer"]).strip():
        raise reports.SpecError(say(language, "cmp.goods.bad", field=say(language, "cmp.column.customer")))


def _on(row, field):
    return row.get(field, "0") not in ("", "0")


def _sum(r, quantity, discount):
    """What the invoice row will have. The sum of the order row counts only for the whole row: a part is counted from the price."""
    if quantity == _value(r, "Quant"):
        return _value(r, "Sum")
    value, percent = quantity * _value(r, "Price") / (_value(r, "PriceFactor") or 1), _value(r, "vRebate")
    if percent and percent <= 100:      # the company chooses what the percent on a row means
        value *= {"1": percent, "2": 100 + percent}.get(discount, 100 - percent) / 100
    return value.quantize(Decimal("0.01"), ROUND_HALF_UP)


def _factor(head, base):
    """From the sums of the rows to money without VAT in the base currency, by the totals of the order. None = no rate."""
    factor = Decimal(1)
    if head.get("InclVAT", "0") not in ("", "0") and _value(head, "Sum1"):
        factor = (_value(head, "Sum4") - _value(head, "Sum3")) / _value(head, "Sum1")     # Sum4: Books takes the VAT off for a customer abroad
    if head.get("CurncyCode", "") not in ("", base):
        if not (_value(head, "Sum4") and _value(head, "BaseSum4")):
            return None
        factor *= _value(head, "BaseSum4") / _value(head, "Sum4")
    return factor


def _mixed(o):
    """Prices with VAT and more than one VAT rate: one factor for the whole order is not right for a part of it."""
    return _on(o["h"], "InclVAT") and _value(o["h"], "Sum3") and len({r.get("VATCode", "") for r in o["items"].values()}) > 1


def _order(rows, drafted):
    """One order with goods delivered and not on a confirmed invoice, or None. drafted: {row: quantity on unconfirmed invoices}."""
    head, items = rows[0], {i: r for i, r in enumerate(rows) if r.get("ArtCode")}
    shipped, invoiced, ordered = ({i: _value(r, f) for i, r in items.items()} for f in ("Shipd2", "Invd", "Quant"))
    open_ = {i for i in items if shipped[i] > invoiced[i] - drafted[i]}
    if not open_:
        return None
    every = _on(head, "InvBeforeShip") and not _on(head, "ShipFlag")
    return dict(n=head["SerNr"], h=head, items=items, open=open_, confirmed={i: invoiced[i] - drafted[i] for i in items},
                wait={i: max(_ZERO, shipped[i] - invoiced[i]) for i in items},
                bill={i: (ordered if every else shipped)[i] - invoiced[i] for i in items},
                left=any(ordered[i] > shipped[i] for i in items), over=[i for i in items if i in open_ and shipped[i] > ordered[i]])


def _first(o, deliveries):
    """The day of the first delivery with goods that no confirmed invoice has, "" when there is none, and the rows without a delivery."""
    sent, first = Counter(), ""
    for rows in sorted(deliveries, key=lambda rows: (rows[0].get("ShipDate", ""), int(rows[0]["SerNr"]))):
        if _on(rows[0], "Invalid") or rows[0].get("CustCode", "").casefold() != o["h"].get("CustCode", "").casefold():
            continue            # an old delivery can carry the number of a newer order
        for r in rows:
            i = _row(r, o["items"])
            if i in o["open"] and _value(r, "Ship") > 0:
                sent[i] += _value(r, "Ship")
                if sent[i] > o["confirmed"][i]:
                    first = first or rows[0].get("ShipDate", "")
    return first, [i for i in o["open"] if not sent[i]]


def _row(r, items):
    """The order row that a row of a delivery or an invoice names, None when the item is another one."""
    i = int(r["OrdRow"]) if r.get("OrdRow", "").isdecimal() else -1
    return i if i in items and r.get("ArtCode", "").casefold() == items[i]["ArtCode"].casefold() else None


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    title, unread = text("name"), []
    reader.unread = unread

    def read(name, register, fields, span=None, lines="", filters={}, codes=None, **more):      # {}: no filter of the other answers
        rows = _read(reader, register, fields, {}, language, hr_gate, span, lines=lines, filters=filters, codes=codes, **more)
        if rows is None:
            unread.append(say(language, name) if name.startswith("cmp.") else text("read_" + name))
        return rows

    def several(name, register, fields, numbers, lines, filters):
        found = []
        for span in _spans(numbers):
            rows = read(name, register, fields, span, lines, filters)
            if rows is None:
                return []
            found += rows
        return found

    def money(value):
        return f"{amount_text(language, value)} {base}".rstrip()

    def listed(numbers):
        return ", ".join(numbers[:_NAMED]) + (" …" if len(numbers) > _NAMED else "")

    def quantities(o, rows, *fields):
        """What the order itself says about these rows."""
        names = [say(language, "cmp.order." + dict(Quant="ordered", Shipd2="delivered", Invd="invoiced")[f]).lower() for f in fields]
        parts = [f"{o['items'][i]['ArtCode']}: " + ", ".join(f"{name} {decimal_sign(language, stock_answers._number(_value(o['items'][i], f)))}"
                                                            for name, f in zip(names, fields)) for i in rows]
        return " (" + "; ".join(parts[:_NAMED]) + ("; …" if len(parts) > _NAMED else "") + ")"

    code, least = str(spec.get("customer", "")).strip(), _days(spec.get("days", 0))
    customer, own = code.casefold(), bool(re.fullmatch(r"[^:,%]+", code))
    # One customer: the orders this customer pays (the payer has no index, so Books filters the open orders), and the customer's own orders.
    lines = read("cmp.deliver.read_orders", "ORVc", "OSFlag SerNr " + _HEAD, "1", _ROWS,
                 {"filter.Closed": "0", **({"filter.InvoiceToCode": code} if own else {})})
    if own and lines is not None:
        paid = {rows[0]["SerNr"] for rows in lines}
        more = read("cmp.deliver.read_orders", "ORVc", "CustCode SerNr OSFlag " + _HEAD.removeprefix("CustCode "), f"{code}:{code}", _ROWS,
                    {"filter.OSFlag": "1", "filter.Closed": "0"})
        if not lines and more == []:            # imported orders can lack the mark
            more = read("cmp.deliver.read_orders", "ORVc", "CustCode SerNr OSFlag " + _HEAD.removeprefix("CustCode "), f"{code}:{code}", _ROWS,
                        {"filter.Closed": "0"}) or []           # finished orders are seldom closed: too many of them are said in a note
        lines = None if more is None else lines + [rows for rows in more if rows[0]["SerNr"] not in paid]
    if lines is None:
        return title, [], [text("unreadable", names=unread[0])]
    base = next((r["BaseCur1"] for r in read("cmp.month.base", "BaseCurBlock", "BaseCur1") or [] if r.get("BaseCur1")), "")
    setting = (read("setting", "OrdSettBlock", "IVBasedOnSH CredIVUpdateOR") or [{}])[0]

    # Orders on unconfirmed invoices: nothing is left to invoice on them, and the customer has no invoice yet.
    drafts, on_draft = defaultdict(list), defaultdict(dict)
    for rows in read("drafts", "IVVc", "OKFlag SerNr OrderNr InvType Invalid", "0", "ArtCode OrdNr OrdRow Quant") or []:
        if not _on(rows[0], "Invalid") and rows[0].get("InvType", "1") in ("1", "2"):
            for r in rows:
                for number in {rows[0].get("OrderNr", "0"), r.get("OrdNr", "0")} - {"", "0", "-1"}:
                    on_draft[number][r["SerNr"]] = None         # also when the item on the invoice was changed
                    if r.get("OrdNr") == number and r.get("ArtCode"):
                        drafts[number].append(r)
    known = {rows[0]["SerNr"] for rows in lines}
    lines = lines + [rows for rows in several("cmp.deliver.read_orders", "ORVc", "SerNr OSFlag " + _HEAD, set(drafts) - known, _ROWS,
                                              {"filter.Closed": "0"}) if rows[0]["SerNr"] in drafts and rows[0]["SerNr"] not in known]
    orders, waiting = [], 0
    for rows in lines:
        head = rows[0]
        if customer and customer not in (head.get("CustCode", "").casefold(), head.get("InvoiceToCode", "").casefold()):
            continue
        items, drafted = {i: r for i, r in enumerate(rows) if r.get("ArtCode")}, Counter()
        for r in drafts.get(head["SerNr"], []):
            if (i := _row(r, items)) is not None:
                drafted[i] += _value(r, "Quant")
        if o := _order(rows, drafted):
            orders.append(o)
        else:
            waiting += any(_value(r, "Quant") > _value(r, "Invd") for r in items.values())

    sent = defaultdict(list)
    with time_limit(reader, _DELIVERY_SECONDS):
        for rows in several("deliveries", "SHVc", "OrderNr SerNr ShipDate CustCode Invalid", [o["n"] for o in orders], "ArtCode OrdRow Ship",
                            {"filter.OKFlag": "1"}):
            sent[rows[0].get("OrderNr", "")].append(rows)
    sent_read = text("read_deliveries") not in unread
    for o in orders:
        o["first"], o["bare"] = _first(o, sent[o["n"]])
        o["payer"] = o["h"].get("InvoiceToCode") or o["h"].get("CustCode", "")
        o["day"] = o["first"] or o["h"].get("OrdDate", "")
        o["days"] = (today - date.fromisoformat(o["day"])).days if _valid(o["day"]) else 0
    orders = [o for o in orders if o["days"] >= least]
    bare = {o["items"][i]["ArtCode"] for o in orders if not o["first"] for i in o["bare"]} if sent_read else set()
    kinds = {r.get("Code", "").upper(): r.get("ItemType", "0") for r in (read("cmp.confirm.check_items", "INVc", "Code ItemType", codes=bare) if bare else None) or []}
    cards = {r.get("Code", "").casefold(): r for r in (read("cmp.wait.CUVc", "CUVc", _CARD, codes={c for o in orders for c in (o["h"].get("CustCode"), o["payer"]) if c},
                                                            optional=True, known_only=True) if orders else None) or []}
    overdue = Counter()
    if orders:
        payers = {o["payer"].casefold() for o in orders}
        few, debts = len(payers) <= _PAYERS and all(re.fullmatch(r"[^:,%]+", p) for p in payers), []
        with time_limit(reader, _DEBT_SECONDS):         # only a remark: it must not take the time of the answer
            for span in [f"{p}:{p}" for p in sorted(payers)] if few else [None]:
                debts += read("cmp.wait.ARVc", "ARVc", ("CustCode InvoiceNr" if few else "InvoiceNr CustCode") + " DueDate BookRVal", span) or []
        debts = [r for r in debts if r.get("CustCode", "").casefold() in payers]
        prepaid = Counter()
        for r in (read("cmp.year.prepayments", "ARPayVc", "CUPNr CustCode BookRVal") if debts else None) or []:
            prepaid[r.get("CustCode", "")] += _value(r, "BookRVal")
        for due, _, value, r in _open(debts, "CustCode", "CustCode", prepaid)[0]:
            if _valid(due) and due < today.isoformat():
                overdue[r["CustCode"].casefold()] += value
    discount = ""
    if any(_value(o["items"][i], "vRebate") and q != _value(o["items"][i], "Quant") for o in orders for key in ("bill", "wait") for i, q in o[key].items() if q):
        discount = (read("setting", "GeneralOptionBlock", "UseDiscount") or [{}])[0].get("UseDiscount", "")

    rates = (read("cmp.rise.read_VATCodeBlock", "VATCodeBlock", rises.VAT_FIELDS) or []) if any(map(_mixed, orders)) else []
    for o in orders:
        head, factor = o["h"], _factor(o["h"], base)
        own = cards.get(head.get("CustCode", "").casefold(), {})
        payer = cards.get(o["payer"].casefold(), own)
        by_row = dict.fromkeys(o["items"], Decimal(1))
        if _mixed(o):
            vat = {i: rises.vat_factor(r.get("VATCode"), today.isoformat(), rates) for i, r in o["items"].items() if o["wait"][i] or o["bill"][i]}
            if None not in vat.values():        # the VAT comes off row by row, the rest of the factor is the rate of the currency
                by_row |= {i: Decimal(v.denominator) / v.numerator for i, v in vat.items()}
                factor = factor and _factor(head | {"InclVAT": "0"}, base)
        gross = {key: sum((_sum(o["items"][i], q, discount) * by_row[i] for i, q in o[key].items() if q), _ZERO) for key in ("wait", "bill")}
        o["wait_sum"], o["bill_sum"] = (round(gross[key] * factor, 2) if factor is not None else None for key in ("wait", "bill"))
        stops, more = [], []
        if head.get("PRCode"):
            stops.append(text("project", code=head["PRCode"]))
        if _on(own, "OnHoldFlag") or _on(payer, "OnHoldFlag"):
            stops.append(text("hold"))
        if _on(own, "blockedFlag") or _on(payer, "blockedFlag"):
            stops.append(text("closed"))
        if _on(payer, "GroupInv"):
            stops.append(text("group"))
        if _on(own, "ExcTelemaEDIFlag") or _on(own, "ExcEDI3DocFlag"):
            stops.append(text("edi"))
        if on_draft[o["n"]]:
            stops.append(text("draft", numbers=listed([*on_draft[o["n"]]])))
        kind = "" if o["first"] or not sent_read else "no_delivery" if any(
            kinds.get(o["items"][i]["ArtCode"].upper()) not in ("0", "3") for i in o["bare"]) else "goods_left" if o["left"] else "services"
        if kind != "goods_left" and any(o["bill"][i] > o["wait"][i] for i in o["items"]):
            stops.append(text("undelivered"))
        if o["over"]:
            stops.append(text("over") + quantities(o, o["over"], "Quant", "Shipd2"))
        if minus := [i for i, q in o["bill"].items() if q < 0]:
            stops.append(text("returned") + quantities(o, minus, "Quant", "Shipd2", "Invd"))
        if kind:
            stops.append(text(kind))
        if factor is None:
            stops.append(text("no_rate", currency=head["CurncyCode"]))
        if o["left"] and not stops:
            more.append(text("part"))
        if (late := overdue[o["payer"].casefold()]) > 0:
            more.append(text("overdue", amount=money(late)))
        if base and factor is not None and head.get("CurncyCode", "") not in ("", base):
            more.append(text("currency", amount=f"{amount_text(language, gross['bill'])} {head['CurncyCode']}"))
        if (paid := _value(head, "DownPaySent") - _value(head, "DownPayRedcd")) > 0:
            more.append(text("prepaid", amount=f"{amount_text(language, paid)} {head.get('CurncyCode') or base}".rstrip()))
        if _valid(head.get("OrdDate")) and (today - date.fromisoformat(head["OrdDate"])).days > OLD:
            more.append(text("old", day=_show(head["OrdDate"])))
        o["ready"], o["remark"] = not stops, "; ".join(stops + more)

    orders.sort(key=lambda o: (not o["ready"], o["day"], int(o["n"])))
    ready = [o for o in orders if o["ready"]]
    # Without these reads a stopped or invoiced order would look like the others.
    whole = not {text("read_drafts"), text("read_deliveries"), text("read_setting"), say(language, "cmp.wait.CUVc")} & set(unread)
    by_delivery = _on(setting, "IVBasedOnSH")
    if whole and not by_delivery and erp.supports_1381(reader.session.system_version):
        reader.order_invoices = calls([o["n"] for o in ready], language)

    names = ", ".join(dict.fromkeys(unread))
    total = lambda some, key: money(sum((o[key] or _ZERO for o in some), _ZERO))
    if not orders:
        notes = [text("unreadable", names=names)] if unread else [text("none")]
    else:
        notes = [text("sum", n=len(orders), amount=total(orders, "wait_sum"))]
        if whole and not by_delivery:
            notes.append(text("ready", n=len(ready), amount=total(ready, "bill_sum")))
            if len(orders) > len(ready):
                notes.append(text("look", n=len(orders) - len(ready)))
        if unread:
            notes.append(say(language, "cmp.deliver.unread", names=names))
    if waiting and not least:
        notes.append(text("undone", n=waiting))
    if orders:
        notes.append(text("by_delivery" if by_delivery else "basis"))
    if text("read_setting") not in unread and not _on(setting, "CredIVUpdateOR"):
        notes.append(text("credited"))
    rows = [(o["n"], o["h"].get("CustCode", ""), o["h"].get("Addr0") or o["h"].get("CustCode", ""), o["first"], o["days"] if o["first"] else "",
             "" if o["wait_sum"] is None else float(o["wait_sum"]), "" if o["bill_sum"] is None else float(o["bill_sum"]), o["remark"]) for o in orders]
    return title, rows, notes


def calls(numbers, language):
    """One plan_record_change call for the invoices of these orders, the longest waiting first."""
    if not numbers:
        return None
    records = [dict(from_record="ORVc:" + n) for n in numbers[:_READY]]
    why = ("One plan_record_change call: " + (
        "an unconfirmed invoice for each order. Make it only when the person wants the invoices. One approval covers all of them. "
        "For fewer invoices leave out records." if len(records) > 1 else
        "an unconfirmed invoice. Make it only when the person wants the invoice.")
        + " Orders with a remark that stops the invoice are not in the call.")
    if len(numbers) > _READY:
        why += (f" These are the first {_READY} of {len(numbers)}. When they are made, run this answer again for the next: "
                + ", ".join(numbers[_READY:][:50]) + (" …" if len(numbers) > _READY + 50 else "") + ".")
    return dict(why=why, calls=[dict(register="IVVc", **({"records": records} if len(records) > 1 else records[0]), language=language)])
