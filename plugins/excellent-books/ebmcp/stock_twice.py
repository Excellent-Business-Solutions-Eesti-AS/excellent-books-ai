"""Did goods leave stock twice, or not at all?

Rules: docs/research/2026-12-25-deliver-today-stock-twice-rules.md, part B. Only the item history proves a movement:
the tick on an invoice proves nothing, because Books decides for each row and a row made from an order moves nothing.
"""
import re
from calendar import monthrange
from collections import Counter, defaultdict
from datetime import date, timedelta
from functools import partial

from . import dates, reports, stock_answers
from .comparison_texts import decimal_sign, say
from .ledger_check import _value
from .year_check import _read, _show, _valid

_DAYS = 31          # an invoice and a delivery without an order belong together at most this far apart: a guess
_NAMED = 5
_FIELDS = ("sStartDate", "sEndDate")
_INVOICE = "InvDate SerNr CustCode Addr0 OKFlag Invalid InvType CredInv OrderNr PRCode SVONr"
_MOVED = "FileName TransNr Qty StockAffectf Invalid"

_ASKED = (r"\b(leave|left|leaving|out of|reduc\w*|deduct\w*|taken?|took|moved?)\b.*\b(twice|two times|double)\b|"
          r"\b(twice|double)\b.*\b(stock|warehouse|inventory)\b|"
          r"\b(kaks korda|topelt|kahekordselt)\b.*\b(lao\w*|ladu|kaup|kauba\w*)\b|\b(lao\w*|ladu|kaup|kauba\w*)\b.*\b(kaks korda|topelt|kahekordselt)\b|"
          r"\binvoiced (goods|items|products)\b.*\b(not|never|haven't)\b.*\b(left|leave|taken|deliver\w*|moved)\b|"
          r"\binvoices?\b.*\b(not|never|haven't|didn't|without)\b.*\b(left|leave|taken?|took|moved?|mov(e|ing)|reduc\w*)\b.*\b(stock|warehouse|goods)\b|"
          r"\b(goods|stock)\b.*\b(not|never|haven't|didn't)\b.*\b(left|leave|moved?)\b.*\b(invoice\w*|stock)\b|"
          r"\barve\w*\b.*\b(kaup|kauba|kaubad)\b.*\b(ei ole|pole|ei)\b.*\b(välja läinud|laost|lahkunud|läinud|liikunud)\b|"
          r"\b(kaup|kauba|kaubad)\b.*\b(ei ole|pole|ei)\b.*\b(laost)\b.*\b(arve\w*)\b")
_OTHER = (r"\b(sold|sales|sell|unsold|buy|purchase|supplier|barcodes?|vat|paid|pay|payments?|entered twice|goods receipts?|received|"
          r"how (do|to|can|should))\b|\b(kuidas|müü\w*|osta|ostu\w*|tarnija\w*|triip\w*|vöötkood\w*|makst\w*|tasu\w*|laekum\w*|"
          r"laosissetulek\w*|lattu|vastu võe\w*)\b|kreeditarvet teha|\binvoice \d|\barve(t|st|l|le|lt)? \d")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return bool(re.search(_ASKED, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.twice." + key, **values)


def entry(make, rid):
    spec = {key: dict(type="date", label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et"))) for key in _FIELDS}
    doc = make(rid, "modIN", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _ASKED, spec)
    doc["verified"]["spec"] = {}
    return doc


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def headings(language, spec):
    goods, order = partial(say, language), "cmp.order.order"
    return [goods("cmp.goods.IVVc"), goods("cmp.goods.date"), goods("cmp.order.customer"), goods("cmp.goods.item"),
            _text(language, "quantity"), goods(order), goods("cmp.goods.SHVc"), goods("cmp.change.finding"), goods("cmp.change.do")]


def _period(spec, today):
    end = date.fromisoformat(spec["sEndDate"]) if "sEndDate" in spec else today
    if "sStartDate" in spec:
        return date.fromisoformat(spec["sStartDate"]), end
    month = end.year * 12 + end.month - 1 - 3
    year, month = month // 12, month % 12 + 1
    return date(year, month, min(end.day, monthrange(year, month)[1])), end


def check_spec(spec, language, today):
    if any(not isinstance(v, str) or not dates.is_iso_day(v) or not _valid(v) for v in spec.values()):
        raise reports.SpecError(_text(language, "bad"))
    start, end = _period(spec, today)
    if start > end or start > today:
        raise reports.SpecError(_text(language, "bad"))


def _on(row, field):
    return row.get(field) == "1"


def _orders(rows):
    """Every order named on the invoice, in the header or on a row."""
    return sorted({n for n in (rows[0].get("OrderNr"), *(r.get("OrdNr") for r in rows)) if n and n not in ("0", "-1")})


def _elsewhere(head):
    """Goods of a project or a service order leave on another document."""
    return head.get("PRCode") or head.get("SVONr", "") not in ("", "0", "-1")


def _not_left(orders, returned, sales, drafts, credited, stocked):
    """(invoice, item, order, quantity, on an unconfirmed delivery) for goods invoiced from an order but still in stock."""
    gaps = {}
    for rows in orders:
        for i, r in enumerate(rows):
            code = r.get("ArtCode", "").upper()
            # Without the credit setting, "invoiced" also counts credited goods: never more than was ordered.
            gap = min(_value(r, "Invd"), _value(r, "Quant")) - _value(r, "Shipd2") - returned[rows[0]["SerNr"], str(i)]
            if code in stocked and gap > 0:
                gaps[rows[0]["SerNr"], str(i), code] = [gap, _value(r, "Shipd1") > _value(r, "Shipd2")]
    credit = credited.copy()
    # The newest invoice is ahead of the delivery. An unconfirmed one is not judged, but it is ahead first.
    newest = sorted(sales, key=lambda s: (s[0].get("InvDate", ""), int(s[0]["SerNr"])), reverse=True)
    for judged, (head, goods) in [(False, d) for d in drafts] + [(True, s) for s in newest]:
        for r in goods:
            code, gap = r["ArtCode"].upper(), gaps.get((r.get("OrdNr", ""), r.get("OrdRow", ""), r["ArtCode"].upper()))
            back = min(_value(r, "Quant"), credit[head["SerNr"], code])
            credit[head["SerNr"], code] -= back
            q = min(_value(r, "Quant") - back, gap[0]) if gap else 0
            if q > 0:
                gap[0] -= q
                if judged and not _elsewhere(head):
                    yield head, code, r["OrdNr"], q, gap[1]


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    start, end = _period(spec, today)
    title, unread = text("title", start=_show(start.isoformat()), end=_show(end.isoformat())), []

    def read(name, register, fields, period=None, lines="", filters={}, codes=None):
        rows = _read(reader, register, fields, {}, language, hr_gate, period, lines=lines, filters=filters, codes=codes)
        if rows is None and name not in unread:
            unread.append(name)
        return rows

    def movements(kind, key, period):
        """{document: {item: quantity that left stock}}. A line that did not change stock leaves its document empty."""
        fields = " ".join([key, *({"TransDate", "ArtCode"} - {key}), _MOVED])
        out = defaultdict(Counter)
        for r in read("history", "ItemHistVc", fields, period, filters={"filter.FileName": kind}) or []:
            if not _on(r, "Invalid"):
                out[r.get("TransNr", "")][r.get("ArtCode", "").upper()] -= _value(r, "Qty") if _on(r, "StockAffectf") else 0
        return out

    def names():
        return ", ".join(say(language, "cmp.confirm.check_" + k) if k in ("history", "items") else text("read_" + k) for k in unread)

    def listed(parts):
        return ", ".join(parts[:_NAMED]) + (" " + say(language, "cmp.goods.more", n=len(parts) - _NAMED) if len(parts) > _NAMED else "")

    wide, last = (start - timedelta(days=_DAYS)).isoformat(), max(end, today).isoformat()
    # A later credit note takes an invoice of the period off, so invoices are read up to today.
    invoices = read("invoices", "IVVc", _INVOICE, f"{start.isoformat()}:{last}", "stp ArtCode Quant OrdNr OrdRow")
    took = movements("IVVc", "TransDate", f"{wide}:{last}")
    cards = read("items", "INVc", "Code ItemType", codes={r.get("ArtCode", "") for rows in invoices or [] for r in rows})
    if unread:
        return title, [], [text("unreadable", names=names())]

    stocked = {r.get("Code", "").upper() for r in cards if r.get("ItemType") == "1"}
    credited, sales, drafts, orders_on = Counter(), [], [], {}
    for rows in invoices:
        head, confirmed = rows[0], _on(rows[0], "OKFlag")
        goods = [r for r in rows if r.get("stp", "1") in ("1", "32") and r.get("ArtCode", "").upper() in stocked]
        if _on(head, "Invalid"):
            continue
        if head.get("InvType") == "3":
            if confirmed and (n := head.get("CredInv")):
                if back := took.get(head["SerNr"]):         # what came back in is below zero
                    took[n].update(back)
                for r in goods:
                    credited[n, r["ArtCode"].upper()] += abs(_value(r, "Quant"))
        elif head.get("InvType", "1") in ("1", "2"):
            judged = confirmed and head.get("InvDate", "") <= end.isoformat()
            (sales if judged else drafts).append((head, goods))
            orders_on[head["SerNr"]] = _orders(rows)
    moved = [(head, code, q) for head, _ in sales for code, q in took.get(head["SerNr"], {}).items() if q > 0]
    direct = [m for m in moved if not orders_on[m[0]["SerNr"]]]

    returned = Counter()        # by order row, and by delivery and item
    if moved or any(orders_on[head["SerNr"]] for head, _ in sales):
        back = read("returns", "RetVc", "TransDate SerNr OrdNr SHNr OKFlag Invalid", f"{wide}:{last}", "ArtCode Quant OrdRow")
        if back is None:        # goods that came back would look like goods that left twice
            return title, [], [text("unreadable", names=names())]
        for rows in back:
            if _on(rows[0], "OKFlag") and not _on(rows[0], "Invalid"):
                for r in rows:
                    returned[rows[0].get("OrdNr", ""), r.get("OrdRow", "")] += _value(r, "Quant")
                    returned["SHVc", rows[0].get("SHNr", ""), r.get("ArtCode", "").upper()] += _value(r, "Quant")
    sent, until = {}, ""
    if moved:
        until = min(end + timedelta(days=_DAYS), max(end, today)).isoformat()
        sent = movements("SHVc", "TransDate", f"{wide}:{until}")
        deliveries = "SerNr CustCode OKFlag Invalid"
    of_order, by_item = {}, {}

    def out(number, day, code):
        """Quantity of this item that the delivery took and that did not come back."""
        if number not in sent and not wide <= day <= until:
            if code not in by_item:
                by_item[code] = {} if ":" in code else movements("SHVc", "ArtCode", f"{code}:{code}")
            return by_item[code].get(number, Counter())[code] - returned["SHVc", number, code]
        return sent.get(number, Counter())[code] - returned["SHVc", number, code]

    def counts(delivery):
        return _on(delivery, "OKFlag") and not _on(delivery, "Invalid")

    found = []
    for head, code, q in moved:
        both = []
        for n in orders_on[head["SerNr"]]:
            if n not in of_order:
                of_order[n] = read("deliveries", "SHVc", "OrderNr ShipDate " + deliveries, f"{n}:{n}") or []
            both += [d["SerNr"] for d in of_order[n] if counts(d) and out(d["SerNr"], d.get("ShipDate", ""), code) > 0]
        if both:
            found.append(("twice", head, code, q, ", ".join(orders_on[head["SerNr"]]), both))
    if direct:
        free = [d for d in read("deliveries", "SHVc", "ShipDate OrderNr " + deliveries, f"{wide}:{until}") or []
                if counts(d) and d.get("OrderNr", "0") in ("", "0") and _valid(d.get("ShipDate", ""))]
        pairs = sorted((abs((date.fromisoformat(d["ShipDate"]) - date.fromisoformat(head["InvDate"])).days), i, j)
                       for i, (head, code, q) in enumerate(direct) for j, d in enumerate(free)
                       if d.get("CustCode") == head.get("CustCode") and out(d["SerNr"], d["ShipDate"], code) == q)
        used = set()
        for days, i, j in pairs:            # one delivery explains one invoice: the nearest
            key = j, direct[i][1]
            if days <= _DAYS and i not in used and key not in used:
                used.update((i, key))
                found.append(("check", *direct[i], "", [free[j]["SerNr"]]))

    ahead = []
    if any(r.get("OrdRow", "").isdigit() for _, goods in sales for r in goods):
        orders = read("orders", "ORVc", "OSFlag SerNr", "1", "ArtCode Quant Shipd1 Shipd2 Invd") or []
        ahead = list(_not_left(orders, returned, sales, drafts, credited, stocked))
    waiting = defaultdict(list)
    if any(on_delivery for *_, on_delivery in ahead):
        for d in read("deliveries", "SHVc", "OKFlag SerNr OrderNr Invalid", "0") or []:
            if not _on(d, "Invalid"):
                waiting[d.get("OrderNr", "")].append(d["SerNr"])
    for head, code, n, q, on_delivery in ahead:
        found.append(("wait" if on_delivery else "none", head, code, q, n, waiting[n] if on_delivery else []))

    found.sort(key=lambda f: (("twice", "check").index(f[0]) if f[0] in ("twice", "check") else 2, int(f[1]["SerNr"])))
    rows = [(head["SerNr"], head.get("InvDate", ""), head.get("Addr0") or head.get("CustCode", ""), code,
             decimal_sign(language, stock_answers._number(q)), order, ", ".join(numbers), text(kind), text(kind + "_do"))
            for kind, head, code, q, order, numbers in found]

    def pairs_of(kind):
        return listed(list(dict.fromkeys(text("pair", invoice=h["SerNr"], delivery=", ".join(d)) for k, h, _, _, _, d in found if k == kind)))

    first, kinds = [], {f[0] for f in found}
    if "twice" in kinds:
        first.append(text("sum_twice", items=pairs_of("twice")))
    elif {"deliveries", "history", "returns"}.intersection(unread):
        first.append(text("sum_unsure"))
    elif "check" not in kinds:
        first.append(text("sum_none"))
    if "check" in kinds:
        first.append(text("sum_check", items=pairs_of("check")))
    if ahead:
        first.append(text("sum_ahead", items=listed(list(dict.fromkeys(
            f"{h['SerNr']} ({say(language, 'cmp.deliver.wait', n=', '.join(d)) if d else text('no_delivery')})"
            for k, h, _, _, _, d in found if k in ("wait", "none"))))))
    notes = [" ".join(first)]
    if unread:
        notes.append(text("unread", names=names()))
    still, old = 0, []
    for head, goods in sales:
        n = head["SerNr"]
        whole = Counter()
        for r in goods:
            whole[r["ArtCode"].upper()] += _value(r, "Quant")
        if orders_on[n] or _elsewhere(head) or not any(q > credited[n, code] for code, q in whole.items()):
            continue
        if n not in took:
            old.append(head.get("InvDate", ""))
        elif not any(took[n].values()):
            still += 1
    if still:
        notes.append(text("still", n=still))
    if old:
        notes.append(text("old", n=len(old), day=_show(max(old))))
    return title, rows, [*notes, text("rule")]
