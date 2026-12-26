"""Why a delivery, goods receipt or stock movement cannot be confirmed, and what to do.

Rules: docs/research/2026-12-25-why-stock-documents-stop-rules.md. Books shows only its first reason. A cause that
only a setting proves says what the setting does, never that Books refused.
"""
import re
from collections import Counter
from datetime import timedelta
from functools import partial

from . import records, reports, stock_answers
from .comparison_texts import decimal_sign, document_name, say
from .ledger_check import _value
from .year_check import _read, _show, _valid

# document: register, date field, contact field, order field, order register, quantity on a row
_DOCS = {"delivery": ("SHVc", "ShipDate", "CustCode", "OrderNr", "ORVc", "Ship"),
         "receipt": ("PUVc", "TransDate", "VECode", "PONr", "POVc", "Quant"),
         "movement": ("StockMovVc", "TransDate", "", "", "", "Quant")}
_SETTINGS = ("Chronology ChronologyPerItem ChronologyOkOnly SetDelDateToCurrent dontAllowOvership dontAllowOverreceive "
             "requireLocation NoSerOnPU DelOrdQty MainStock")
_HISTORY = "ArtCode TransDate Location FileName TransNr StockAffectf Invalid"

_DOCUMENT = r"\b(deliver(y|ies)|goods receipts?|stock movements?|saateleh\w*|lähetus\w*|laosissetulek\w*|laoliikumi\w*)\b"
_CONFIRM = r"\b(confirm|be confirmed|confirming|ok|approve|be approved|kinnita|kinnitada|kinnitu|kinnitatuks)\b"
_ASKS = (r"\b(why|can't|cannot|can not|unable|won't|not let|refuses?|(which|what|earliest) date)\b|"
         r"\b(miks|ei (saa|lase|luba)|(mis|millise) kuupäeva\w*|varaseim)\b")
_MESSAGE = (r"later stock updating records|earliest date you can use on current record|hilisemad kaardid, mis muudavad ladu|"
            r"varasem kuupäev, mida saad sellel kaardil|\benter serial number\b|\bsisesta seerianumber\b|\bmore than in stock\b|"
            r"\brohkem,? kui on laos\b|earlier goods receipts awaiting|laosissetulekuid, mille kuupäev on varasem")
_HOW = r"\bhow (do|to|can|should)\b|\bkuidas\b"
_WHY = r"\b(why|can't|cannot|can not|won't|miks|ei (saa|lase|luba))\b"
_OTHER = (r"un-?confirm|un-?ok|\bnot confirmed\b|kinnitamata|kinnitus\w*|"
          r"\b(which|what) (deliver|goods|stock|orders?|items?)|\bmillised\b|"
          r"\b(confirm|ok|approve) (the |this |my |a |sales |purchase )*(orders?|invoices?|payments?|receipts?|quotations?|expense)|"
          r"\b(müügi|ostu)?(arvet|tellimust|makset|laekumist|tasumist|pakkumist|kannet)\b")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    asked = all(re.search(part, text) for part in (_DOCUMENT, _CONFIRM, _ASKS))
    return bool(asked or re.search(_MESSAGE, text)) and not (
        re.search(_OTHER, own) or re.search(_HOW, own) and not re.search(_WHY, own))       # the AI's own keywords may say "unconfirmed"


def _text(language, key, **values):
    return say(language, "cmp.confirm." + key, **values)


def entry(make, rid):
    spec = {key: dict(type="string", required=True, label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et")))
            for key in ("document", "number")}
    doc = make(rid, "modIN", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _CONFIRM, spec)
    doc["verified"]["spec"] = {"document": "delivery", "number": "176"}
    return doc


def excel_spec(field, value, language):
    shown = say(language, "cmp.goods." + _DOCS[value][0]) if field == "document" else value
    return _text(language, "spec." + field), shown


def headings(language, spec):
    return [_text(language, "cause"), _text(language, "where"), say(language, "cmp.change.do")]


def check_spec(spec, language, today):
    if spec.get("document") not in _DOCS or not re.fullmatch(r"[1-9][0-9]{0,11}", str(spec.get("number", "")).strip()):
        raise reports.SpecError(_text(language, "bad"))


def _on(row, field):
    return row.get(field) == "1"


def later_records(rule, spots, day, history, location, own=None):
    """The date rule of Books, also for a planned goods receipt: (item, location, last later record) for each spot
    that stops the confirmation on this day. history(item) and location(code) read; None = could not be read."""
    if rule.get("Chronology") not in ("1", "2"):
        return
    everywhere, locations = rule["Chronology"] == "2", {}
    for code, wh in dict.fromkeys(spots if _on(rule, "ChronologyPerItem") else [("", wh) for _, wh in spots]):
        late = [r for r in history(code) or [] if r.get("TransDate", "") > day
                and _on(r, "StockAffectf") and not _on(r, "Invalid") and not r.get("FileName", "").startswith("Fut")
                and (r.get("FileName"), r.get("TransNr")) != own
                and (everywhere or r.get("Location", "") == wh)]
        if not late:
            continue
        if wh and wh not in locations:
            locations[wh] = location(wh)
        if wh and (locations[wh] is None or _on(locations[wh], "IgnoreChronology")):
            continue
        yield code, wh, max(late, key=lambda r: r["TransDate"])


def check(reader, spec, language, hr_gate, today) -> dict:
    """What is known to stop this document, without the words around it. "stop": there is nothing to check. "found": (reason, where,
    what to do, only by a setting, key). "over": (order, item, left, on this receipt), also where the settings allow it."""
    text = partial(_text, language)
    kind, number = spec["document"], str(spec["number"]).strip()
    reg, date_field, contact, order_field, order_reg, amount = _DOCS[kind]
    unread, found, dates, exceeded = [], [], [], []
    document = document_name(language, reg, number)

    def fetch(register, fields, period=None, lines="", filters={}):      # {}: a closed order and one location count too
        return _read(reader, register, fields, spec, language, hr_gate, period, lines=lines, record_cap=records.READ_CAP,
                     filters=filters)

    def read(name, register, fields, key, **more):
        """The records with this key, or None: the answer names the missing check."""
        rows = None if ":" in key else fetch(register, fields, f"{key}:{key}", **more)
        if rows is None:
            unread.append(name)
        return rows

    def card(name, register, fields, code):
        rows = read(name, register, "Code " + fields, code)
        if rows is None:
            return None
        found_card = next((r for r in rows if r.get("Code", "").casefold() == code.casefold()), {})
        if not found_card and name != "location":
            unread.append(name)
        return found_card

    def add(key, where, do="", by_setting=False, **values):
        row = text(key, **values), where, text(do or key + "_do", place=where, **values)
        if row not in [f[:3] for f in found]:
            found.append((*row, by_setting, key))

    def shown(quantity):
        return decimal_sign(language, stock_answers._number(quantity))

    fields = f"SerNr OKFlag {date_field} " + (
        "FrLocation ToLocation ThrouLocation SentOKFlag" if kind == "movement" else f"Location {contact} {order_field}")
    matrix = f"ArtCode {amount}" + ("" if kind == "movement" else " Location SerialNr OrdRow") + (
        " PONr ovst UPrice" if kind == "receipt" else "")
    heads = fetch(reg, fields, f"{number}:{number}")
    if heads == [] or heads and heads[0].get("SerNr") != number:
        return dict(stop="missing")
    if heads and _on(heads[0], "OKFlag"):
        return dict(stop="confirmed")
    # The rows are read apart from the header: a row's own location covers the header's.
    docs = heads and fetch(reg, fields, f"{number}:{number}", lines=matrix)
    if not docs:
        return dict(stop="unreadable")
    head, rows = heads[0], docs[0]
    blocks = fetch("MainStockBlock", _SETTINGS)
    if blocks is None:
        unread.append("settings")
    known, rule = blocks is not None, (blocks or [{}])[0]
    in_date_order = rule.get("Chronology") in ("1", "2")
    start = head.get("ThrouLocation" if _on(head, "SentOKFlag") else "FrLocation") or head.get("FrLocation", "")

    def place(row):
        return start if kind == "movement" else row.get("Location") or rule.get("MainStock", "")

    goods = [r for r in rows if r.get("ArtCode")]
    items = {}
    if kind != "movement" or rule.get("dontAllowOvership") == "1":
        for code in dict.fromkeys(r["ArtCode"] for r in goods):
            items[code] = card("items", "INVc", "ItemType Terminated SerNrf", code) or {}

    # In the order of the rules table.
    if code := head.get(contact):
        who = card("contact", "CUVc", "blockedFlag OnHoldFlag", code) or {}
        if _on(who, "blockedFlag"):
            add("closed", code)
        if _on(who, "OnHoldFlag"):
            add("hold_receipt" if kind == "receipt" else "hold", code, "hold_do")
    if kind == "receipt":
        for code in items:
            if _on(items[code], "Terminated"):
                add("item", code)
    over = known and (kind == "receipt" and _on(rule, "dontAllowOverreceive")
                      or kind == "delivery" and not _on(rule, "DelOrdQty"))
    orders = {}
    if kind == "receipt" or over:
        for n in dict.fromkeys(r.get(order_field) or "0" for r in goods):
            if n == "0":
                continue
            order = read("order", order_reg, "SerNr TransDate" if kind == "receipt" else "SerNr", n, lines="ArtCode Quant Shipd2")
            if order == []:
                unread.append("order")
            if order:
                orders[n] = order[0]
                day = order[0][0].get("TransDate")
                if kind == "receipt" and _valid(day) and head.get(date_field, "") < day:
                    add("order_date", text("purchase_order", number=n), "date_do",
                        date=_show(head.get(date_field, "")), day=_show(day))
                    dates.append(day)
    if kind != "movement" and rule.get("Chronology") == "1" and head.get("Location"):
        for r in rows:
            if r["Location"] != head["Location"]:
                add("place", r.get("ArtCode") or document, row=r["Location"], head=head["Location"])
    if kind == "delivery" or kind == "receipt" and known and not _on(rule, "NoSerOnPU"):
        for r in goods:
            if items[r["ArtCode"]].get("SerNrf") in ("1", "2") and _value(r, amount) and not r.get("SerialNr"):
                add("serial", r["ArtCode"])

    dated = kind != "receipt" and _on(rule, "SetDelDateToCurrent")
    if in_date_order:
        day = head.get(date_field) if not dated and _valid(head.get(date_field)) else today.isoformat()
        after = (today.fromisoformat(day) + timedelta(days=1)).isoformat()
        everywhere, histories = rule["Chronology"] == "2", {}
        spots = [(r["ArtCode"], wh) for r in goods for wh in (
            (start, head.get("ToLocation", "")) if kind == "movement" else (place(r),))]

        def history(code):
            if code not in histories:
                if code:            # Books answers a filter with an open end with nothing
                    histories[code] = read("history", "ItemHistVc", _HISTORY, code,
                                           filters={"filter.TransDate": after + ":9999-12-31"})
                else:
                    histories[code] = fetch("ItemHistVc", "TransDate " + _HISTORY.replace("TransDate ", ""), after + ":")
                    if histories[code] is None:
                        unread.append("history")
            return histories[code]

        for code, wh, last in later_records(rule, spots, day, history,
                                            partial(card, "location", "LocationVc", "IgnoreChronology"), (reg, number)):
            where = ", ".join(filter(None, (code, "" if everywhere else wh))) or text("all_items")
            future = last["TransDate"] > today.isoformat()
            add("future" if future else "later", where, "future_do" if future else "date_do", day=_show(last["TransDate"]),
                document=document_name(language, last.get("FileName", ""), last.get("TransNr", "")))
            dates.append(last["TransDate"])
    if kind == "movement" and head.get("ThrouLocation") and not _on(head, "SentOKFlag"):
        add("unsent", head["ThrouLocation"])
    if (kind != "movement" and _on(rule, "requireLocation") and not head.get("Location")
            and any(not r.get("Location") for r in rows)):
        add("location", document, by_setting=True)
    if kind != "receipt" and rule.get("dontAllowOvership") == "1":
        need = Counter()
        for r in goods:
            if items[r["ArtCode"]].get("ItemType") == "1":
                need[r["ArtCode"], place(r)] += _value(r, amount)
        for (code, wh), q in need.items():
            if q > 0 and (status := read("stock", "ItemStatusVc", "Code Location Instock", code)) is not None:
                have = sum(_value(r, "Instock") for r in status if r.get("Location", "") == wh)
                if have < q:
                    add("stock", ", ".join(filter(None, (code, wh))), by_setting=True, have=shown(have), need=shown(q))
    if over or kind == "receipt":
        need = Counter()
        for r in goods:
            if r.get(order_field) in orders and r.get("OrdRow", "").isdigit() and not _on(r, "ovst"):
                need[r[order_field], int(r["OrdRow"]), r["ArtCode"]] += _value(r, amount)
        for (n, i, code), q in need.items():
            row = dict(enumerate(orders[n])).get(i, {})
            if row.get("ArtCode") != code:      # the order was changed: another item stands on that row now
                unread += ["order"] if over else []
                continue
            left = _value(row, "Quant") - _value(row, "Shipd2")
            if q > max(left, 0):
                exceeded.append((n, code, left, q))
            if over and q > max(left, 0):
                order = text("purchase_order" if kind == "receipt" else "sales_order", number=n)
                add("over_" + kind, f"{code}, {order}", "over_do", True, have=shown(left), need=shown(q))
    earlier = in_date_order and not _on(rule, "ChronologyOkOnly")
    if earlier:
        unread.append("earlier")
    return dict(stop="", found=found, unread=list(dict.fromkeys(unread)), dates=dates, dated=dated, earlier=earlier, over=exceeded,
                head=head, goods=goods, items=items)


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    kind, number = spec["document"], str(spec["number"]).strip()
    document = document_name(language, _DOCS[kind][0], number)
    title, seen = text("title", document=document), check(reader, spec, language, hr_gate, today)
    if seen["stop"]:
        return title, [], [text(seen["stop"], document=document)]
    found, unread, dates = seen["found"], seen["unread"], seen["dates"]

    names = ", ".join(text("check_" + k) for k in unread)
    if found:
        notes = [text("setting" if found[0][3] else "stopped", document=document, reason=found[0][0])]
        if len(found) > 1:
            notes[0] += " " + text("more")
    elif names:
        notes = [text("unsure", document=document, names=names)]
    else:
        notes = [text("nothing", document=document, names=text("checked_" + kind))]
    if dates and not unread and {f[4] for f in found} <= {"later", "order_date"}:      # else this date alone may not help
        notes.append(text("earliest", day=_show(max(dates))))
    if seen["dated"]:
        notes.append(text("today"))
    if found and names:
        notes.append(say(language, "cmp.change.unread", names=names))
    if seen["earlier"]:
        notes.append(text("earlier"))
    return title, [f[:3] for f in found], [*notes, text("rights")]
