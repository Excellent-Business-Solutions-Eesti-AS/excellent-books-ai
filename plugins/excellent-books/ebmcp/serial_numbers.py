"""One serial or batch number: where it is, who bought it, when it came. And the batches that expire soon.

Books writes the number on the item history line, and that line names its document. So the number leads to its documents
through an index (measured 2026-12-25, demo, 1381), and no document register is read whole. The history can be younger
than the number: then the documents are not known, and the answer says so.
"""
import re
from collections import Counter, defaultdict
from datetime import timedelta
from functools import cache, partial
from types import SimpleNamespace

from . import reports, stock_answers
from .comparison_texts import TEXTS, amount_text, decimal_sign, document_name, say
from .ledger_check import _value
from .year_check import _read, _show, _valid

ID, EXPIRING = "MCP/serial-number", "MCP/batches-expiring"
_DOCUMENTS = 40     # one request each, only for the name of the customer or supplier
_NAMED = 5
_DAYS, _MOST_DAYS = 90, 3650
_CUSTOMER, _SUPPLIER = "SerNr CustCode Addr0", "SerNr VECode VEName"
_CONTACT = {"SHVc": _CUSTOMER, "IVVc": _CUSTOMER, "IVCashVc": _CUSTOMER, "RetVc": "SerNr CustCode CustName",
            "PUVc": _SUPPLIER, "RetPUVc": _SUPPLIER}
_SALES = ("SHVc", "IVVc", "IVCashVc", "RetVc")          # a return or a credit note takes the sale off again
_INSIDE = ("StockMovVc", "SRVc")                        # the goods stay in the company
_DRAFTS = {"SHVc": ("ShipDate", "Addr0", "CustCode", "Ship"), "PUVc": ("TransDate", "VEName", "VECode", "Quant")}

_NUMBER = r"(\b(serial|batch)( ?(number|no|nr|code))?\b|\blot (number|no|nr)\b|\bs/n\b|\bseeria\w*|\bpartii\w*)"
_ASKED = (rf"^(?=.*{_NUMBER}).*(\b(where|who|whom|when|which (customer|supplier|delivery|warehouse)|find|look up|trace|sold|bought|buy|came|come|arrived?|"
          r"received|warranty|how (much|many)\b.*\bleft|history of|in stock)\b|"
          r"\b(kus|kes|kuhu|millal|kelle\w*|leia|otsi|mil\w+ (klien\w*|tarnija\w*)|garantii\w*|alles)\b|\b(müüd|müüs|osti|saabu|laos|tuli\b))")
_NOT_ONE = (r"number series|numbriseeria|\b(serial|batch) (number |no )?history\b|seerianumbri ajalugu|\b(serial|batch) numbers\b|\bbatches\b|"
            r"\b(seeria|partii)numbri(d|te|tega|teta|ga|ta)\b(?!.*\d)|\bpartii(d|de|sid)\b(?!.*\d)|"
            r"\b(enter|type|add|change|require\w*|need\w*|missing|without|how (do|to|can|should)|settings?|tracking|confirm\w*|invoice (serial )?numbers?|"
            r"registration|barcodes?|deposit|print\w*|expir\w*|best[- ]before|reports?)\b|"
            r"\b(sisesta\w*|lisa\w*|muuda\w*|kuidas|puudu\w*|nõua\w*|seadis\w*|kinnita\w*|aegu\w*|parim enne|triipkood\w*|vöötkood\w*|"
            r"registrikood\w*|arve(te)? (seeria)?number\w*|aruan\w*)\b")
_EXPIRES = (r"\b(expir(e|es|ed|ing|y)|best[- ]before|use[- ]by|shelf life|out of date|past (its|their) date)\b|"
            r"\b(aegu\w*|parim enne|kõlblikkus\w*|säilivus\w*|realiseerimis\w*)\b")
_GOODS = (r"\b(batch(es)?|lots?|goods|stock|items?|products?|articles?|warehouse|serial|food)\b|\b(partii\w*|kaup|kauba\w*|kaubad|artik\w*|toode|toote\w*|tooted|"
          r"lao\w*|ladu|seeria\w*)\b|best[- ]before|parim enne")
_NOT_GOODS = (r"\b(contracts?|quotations?|quotes?|offers?|price lists?|prices?|certificates?|licen[cs]es?|passwords?|warrant\w*|agreements?|cards?|invoices?|"
              r"accounts?|points|vouchers?|tokens?|orders?|list|report|how (do|to|can|should)|enter|set|settings?|change|add)\b|"
              r"\b(leping\w*|pakkumi\w*|hinnakir\w*|hin[dn]\w*|sertifi\w*|litsents\w*|parool\w*|garantii\w*|arve\w*|kon[td]o\w*|kinkekaar\w*|tellimus\w*|"
              r"nimekiri|aruan\w*|kuidas|sisesta\w*|seadis\w*|muuda\w*|lisa\w*|kaardi\w*)\b")


def _asks(wanted, other, question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return all(re.search(p, text) for p in wanted) and not re.search(other, own)


def _text(language, key, **values):
    return say(language, "cmp.serial." + key, **values)


def _entry(name, fields, asked, example, make, rid):
    spec = {key: dict(type=kind, label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et"))) for key, kind in fields.items()}
    doc = make(rid, "modIN", *(_text(lang, name + k) for k in ("name", "question") for lang in ("en", "et")), asked, spec)
    for key in example:
        spec[key]["required"] = True
    doc["verified"]["spec"] = example
    return doc


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def _check(spec, language, today):
    for key in ("serial", "item", "location"):
        if key in spec and (not isinstance(spec[key], str) or not spec[key].strip(" :" if key == "serial" else None)):
            raise reports.SpecError(_text(language, "bad", field=_text(language, "spec." + key)))
    if "serial" in spec and ":" in spec["serial"].strip().rstrip(":"):
        raise reports.SpecError(_text(language, "one"))
    if not re.fullmatch(r"\d{1,4}", str(spec.get("days", _DAYS)).strip()) or int(spec.get("days", _DAYS)) > _MOST_DAYS:
        raise reports.SpecError(_text(language, "bad_days", most=_MOST_DAYS))


def _check_number(spec, language, today):
    _check({"serial": ""} | spec, language, today)


def _headings(language, spec):
    return [_text(language, "item"), _text(language, "number"), _text(language, "what"), say(language, "cmp.goods.number"),
            say(language, "cmp.goods.date"), say(language, "cmp.goods.warehouse"), say(language, "cmp.twice.quantity"), _text(language, "contact")]


def _headings_expiring(language, spec):
    return [_text(language, "item"), _text(language, "item_name"), _text(language, "number"), say(language, "cmp.goods.warehouse"),
            say(language, "cmp.twice.quantity"), _text(language, "best"), _text(language, "days"), _text(language, "value"),
            _text(language, "state")]


def holds(text, number, quantity=0):
    """Is this number on the row? A row holds "X", "X:" (X and the next ones, as many as the quantity) or a span "A:B"."""
    first, span, last = (text or "").casefold().partition(":")
    number = number.casefold()
    if number in (first, last):
        return True
    start, wanted = (re.fullmatch(r"(.*?)(\d+)", part) for part in (first, number))
    if not span or not start or not wanted or start[1] != wanted[1]:
        return False
    if len(wanted[2]) > len(start[2]) and wanted[2].startswith("0"):     # 98, 99, 100: never 001
        return False
    if last:
        end = re.fullmatch(r"(.*?)(\d+)", last)
        if not end or end[1] != start[1]:
            return False
        end = end[2]
    else:
        end = str(int(start[2]) + max(int(quantity), 1) - 1).zfill(len(start[2]))
    order = lambda digits: (len(digits), digits)            # 0099 is not 99
    return order(start[2]) <= order(wanted[2]) <= order(end)


def _numbers(text, quantity):
    """Every number on the row: "120:129" is ten numbers, "120:" as many as the quantity. A very long span gives its two ends."""
    first, span, last = text.partition(":")
    start, end = (re.fullmatch(r"(.*?)(\d+)", part) for part in (first, last or first))
    if span and start and end and start[1] == end[1]:
        count = int(end[2]) - int(start[2]) + 1 if last else max(int(quantity), 1)
        if 0 < count <= 1000:
            return [start[1] + str(int(start[2]) + i).zfill(len(start[2])) for i in range(count)]
    return [first, last] if last else [first]


def _reads(reader, language, hr_gate):
    unread = []

    def read(name, register, fields, period=None, lines="", filters={}, codes=None):
        rows = _read(reader, register, fields, {}, language, hr_gate, period, lines=lines, filters=filters, codes=codes)
        if rows is None and name not in unread:
            unread.append(name)
        return rows

    return read, unread


def _listed(language, parts, sep=", "):
    return sep.join(parts[:_NAMED]) + (" " + say(language, "cmp.goods.more", n=len(parts) - _NAMED) if len(parts) > _NAMED else "")


def _run_number(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    asked, item = spec["serial"].strip().rstrip(":"), spec.get("item", "").strip().upper()
    title = text("title", number=asked)
    read, unread = _reads(reader, language, hr_gate)
    names = lambda: ", ".join(say(language, "cmp.confirm.check_history") if k == "history" else text("read_" + k) for k in unread)
    shown = lambda q: decimal_sign(language, stock_answers._number(q))
    kind_name = lambda kind: say(language, "cmp.goods." + kind) if "cmp.goods." + kind in TEXTS else kind
    ours = lambda code: not item or (code or "").upper() == item

    @cache
    def drafts():
        found = []
        for register, (day, name, code, quantity) in _DRAFTS.items():
            for rows in read("drafts_" + register, register, f"OKFlag SerNr {day} {name} {code} Location Invalid", "0",
                             f"ArtCode SerialNr {quantity} Location") or []:
                if rows[0].get("Invalid") != "1" and rows[0].get("OKFlag", "0") != "1":
                    found += [(register, r) for r in rows if r.get("SerialNr")]
        return found

    def waiting(register, r, number):
        """The row of an unconfirmed document."""
        day, name, code, quantity = _DRAFTS[register]
        return (r.get("ArtCode", ""), number, text("waiting", kind=kind_name(register)), r.get("SerNr", ""), r.get(day, ""),
                r.get("Location", ""), shown(_value(r, quantity)), r.get(name) or r.get(code, ""))

    def find(number):
        """What Books knows about exactly this number, by item: its stock lines, movements, sale and waiting documents."""
        found = defaultdict(lambda: SimpleNamespace(code="", number="", stock=[], moves=[], known=[], drafts=[]))
        sources = [(kind, key, item_field, read(name, register, f"{key} {item_field} {fields}", f"{number}:{number}:") or [])
                   for kind, name, register, key, item_field, fields in (
                       ("stock", "stock", "SerBalVc", "Serial", "Item", "Location Quant"),
                       ("moves", "history", "ItemHistVc", "SerialNr", "ArtCode", "TransDate FileName TransNr Location Qty StockAffectf Invalid"),
                       ("known", "known", "SVOSerVc", "SerialNr", "ItemCode", "CustCode CustName SoldDate WarrantyUntil"))]
        for kind, key, item_field, rows in sources:
            for r in rows:
                if holds(r.get(key), number):
                    one = found[r.get(item_field, "").upper()]
                    one.code, one.number = one.code or r.get(item_field, ""), one.number or r[key].rstrip(":")
                    getattr(one, kind).append(r)
        for register, r in drafts():         # read last: a large company can have many
            if holds(r["SerialNr"], number, _value(r, _DRAFTS[register][3])):
                one = found[r.get("ArtCode", "").upper()]
                one.code, one.number = one.code or r.get("ArtCode", ""), one.number or number
                one.drafts.append((register, r))
        return found

    found, notes = find(asked), []
    if found and not any(map(ours, found)):
        return title, [], [text("other_item", number=asked, item=item, items=_listed(language, [o.code for o in found.values()]))]
    found = {code: o for code, o in found.items() if ours(code)}
    if not found:
        # A part of a number has no index: the two lists of numbers and the unconfirmed documents, never a whole document register.
        lines = read("stock", "SerBalVc", "Item Serial Location Quant", f"{item}:{item}" if item and ":" not in item else None) or []
        sold = read("known", "SVOSerVc", "SerialNr ItemCode CustCode CustName SoldDate") or []
        part = asked.casefold()
        lines = [r for r in lines if part in r.get("Serial", "").casefold() and ours(r.get("Item"))]
        sold = {(r.get("ItemCode", "").upper(), r["SerialNr"].casefold()): r for r in sold
                if part in r.get("SerialNr", "").casefold() and ours(r.get("ItemCode"))}
        numbers = {(r.get("Item", "").upper(), r["Serial"].casefold()): r["Serial"] for r in lines}
        numbers |= {key: r["SerialNr"] for key, r in sold.items() if key not in numbers}
        written = []
        for register, r in drafts():
            named = [n for n in _numbers(r["SerialNr"], _value(r, _DRAFTS[register][3])) if part in n.casefold()]
            if named and ours(r.get("ArtCode")):
                written.append((register, r, r["SerialNr"].rstrip(":")))        # one row for one line of the document
                for number in named:
                    numbers.setdefault((r.get("ArtCode", "").upper(), number.casefold()), number)
        if not numbers:
            return title, [], [text("unreadable", number=asked, names=names()) if unread else text("not_found", number=asked)]
        if len(numbers) > 1:
            who = lambda r: r.get("CustName") or r.get("CustCode", "") if r else ""
            rows = [(r.get("Item", ""), r["Serial"], text("now"), "", "", r.get("Location", ""), shown(_value(r, "Quant")),
                     who(sold.get((r.get("Item", "").upper(), r["Serial"].casefold())))) for r in lines]
            rows += [(r.get("ItemCode", ""), r["SerialNr"], text("sold"), "", r.get("SoldDate", ""), "", "", who(r))
                     for key, r in sold.items() if key not in {(x.get("Item", "").upper(), x["Serial"].casefold()) for x in lines}]
            rows += [waiting(*one) for one in written]
            notes = [text("several", part=asked, n=len(numbers))]
            return title, rows, notes + ([text("unread", names=names())] if unread else [])
        (code, _), number = next(iter(numbers.items()))
        found = {c: o for c, o in find(number.rstrip(":")).items() if c == code}
        if not found:
            return title, [], [text("unreadable", number=asked, names=names())]

    # One line for each document and warehouse. A revaluation takes the goods out and in again: nothing moved.
    for o in found.values():
        total, day = Counter(), {}
        # A credit note that leaves the stock as it is has a history line too: a plus quantity that does not count. An invalid invoice can have one as well.
        o.credits = dict.fromkeys((r.get("TransNr", ""), r.get("TransDate", "")) for r in o.moves if r.get("FileName") == "IVVc" and _value(r, "Qty") > 0
                                  and r.get("StockAffectf") != "1" and r.get("Invalid") != "1")
        for r in o.moves:
            if r.get("StockAffectf") == "1" and r.get("Invalid") != "1" and not r.get("FileName", "").startswith("Fut"):
                key = r.get("FileName", ""), r.get("TransNr", "").strip("0") and r["TransNr"], r.get("Location", ""), r.get("TransDate", "")
                total[key] += _value(r, "Qty")
        o.moves = sorted(((*key, q) for key, q in total.items() if q), key=lambda m: m[3], reverse=True)

    documents = dict.fromkeys((m[0], m[1]) for o in found.values() for m in o.moves if m[0] in _CONTACT and m[1])
    documents = sorted(documents, key=lambda d: d[0] not in _SALES)         # who bought it comes first
    contacts = {}
    for kind, n in documents[:_DOCUMENTS]:
        _, code, name = _CONTACT[kind].split()
        head = (read("documents", kind, _CONTACT[kind], f"{n}:{n}") or [{}])[0]
        contacts[kind, n] = head.get(code, ""), head.get(name) or head.get(code, "")
    who = lambda kind, n: contacts.get((kind, n), ("", ""))[1]
    for o in found.values():
        o.credits = [(n, day) for n, day in list(o.credits)[:_NAMED]
                     if (read("documents", "IVVc", "SerNr InvType", f"{n}:{n}") or [{}])[0].get("InvType") == "3"]

    def document(kind, n, day, name, q=None):
        parts = [document_name(language, kind, n).rstrip() if "cmp.goods." + kind in TEXTS else f"{kind} {n}".rstrip(), _show(day), name,
                 "" if n else text("no_document"), text("pieces", q=shown(abs(q))) if q is not None and abs(q) != 1 else ""]
        return ", ".join(p for p in parts if p)

    def told(o):
        """The answer about one item: where, from whom, to whom."""
        out = []
        there = [r for r in o.stock if _value(r, "Quant")]
        if "stock" not in unread:
            places = ", ".join(f"{r.get('Location') or '?'} {shown(_value(r, 'Quant'))}" for r in there)
            out.append(text("in_stock" if there else "gone", item=o.code, number=o.number, places=places))
            if any(_value(r, "Quant") < 0 for r in there):
                out.append(text("below"))
        else:
            out.append(text("found", item=o.code, number=o.number))
        came = [m for m in o.moves if m[4] > 0 and m[0] not in (*_INSIDE, *_SALES)]
        if came:
            out.append(text("came", items=_listed(language, [document(k, n, day, who(k, n), q) for k, n, _, day, q in came], "; ")))
        balance, sales, returned, unknown, left = Counter(), [], [], {}, []
        # A customer that is not known is nobody else: such a sale and such a return never cancel each other.
        customer = lambda kind, n, q: contacts.get((kind, n), ("", ""))[0] or (kind, n, q > 0)
        for kind, n, _, day, q in o.moves:
            if kind in _SALES:
                balance[customer(kind, n, q)] -= q
                (sales if q < 0 else returned).append((kind, n, day, q))
                if (kind, n) in contacts and not who(kind, n):
                    unknown[document(kind, n, "", "")] = True
            elif q < 0 and kind not in _INSIDE:
                left.append(document(kind, n, day, who(kind, n), q))
        bought = [document(k, n, day, who(k, n), q) for k, n, day, q in sales if balance[customer(k, n, q)] > 0]
        if bought:
            out.append(text("bought", items=_listed(language, bought, "; ")))
            if returned:
                out.append(text("returned", items=_listed(language, [document(k, n, day, who(k, n), q) for k, n, day, q in returned], "; ")))
        elif sales:
            out.append(text("back"))
        if o.credits:
            out.append(text("credited", numbers=_listed(language, [f"{n} ({_show(day)})" for n, day in o.credits])))
        if unknown:
            out.append(text("no_customer", items=_listed(language, list(unknown))))
        if left:
            out.append(text("left", items=_listed(language, left, "; ")))
        buyer = ""
        for r in o.known[:_NAMED]:
            name = r.get("CustName") or r.get("CustCode")
            buyer = buyer or name
            if name:
                out.append(text("known" if _valid(r.get("SoldDate", "")) else "known_undated", who=name, day=_show(r.get("SoldDate", ""))))
            if _valid(r.get("WarrantyUntil", "")):
                out.append(text("warranty", day=_show(r["WarrantyUntil"])))
            if name and not sales and sum(_value(x, "Quant") for x in there) > 0:
                out.append(text("known_back"))
        if (o.stock or o.moves) and "history" not in unread and not (sales or buyer):
            if any(_value(r, "Quant") > 0 for r in there):
                out.append(text("no_sale"))
            elif not left:
                out.append(text("no_way"))
        for register, r in o.drafts[:_NAMED]:
            day, name, code, _ = _DRAFTS[register]
            out.append(text("draft", document=document(register, r.get("SerNr", ""), r.get(day, ""), r.get(name) or r.get(code, ""))))
        return " ".join(out)

    rows = []
    for o in found.values():
        rows += [(o.code, o.number, text("now"), "", "", r.get("Location", ""), shown(_value(r, "Quant")), "") for r in o.stock]
        rows += [waiting(register, r, o.number) for register, r in o.drafts]
        rows += [(o.code, o.number, kind_name(kind), n, day, wh, shown(q), who(kind, n)) for kind, n, wh, day, q in o.moves]
        rows += [(o.code, o.number, text("sold"), "", r.get("SoldDate", ""), "", "", r.get("CustName") or r.get("CustCode", ""))
                 for r in o.known if r.get("CustName") or r.get("CustCode")]
    notes = [told(o) for o in list(found.values())[:_NAMED]]
    if len(found) > 1:
        notes.append(text("items", n=len(found), items=_listed(language, [o.code for o in found.values()])))
    if len(documents) > _DOCUMENTS:
        notes.append(text("cap", n=_DOCUMENTS, all=len(documents)))
    if unread:
        notes.append(text("unread", names=names()))
    return title, rows, notes


def _run_expiring(reader, spec, language, hr_gate, today):
    from . import comparisons

    text = partial(_text, language)
    end = today + timedelta(days=int(spec.get("days", _DAYS)))
    title = text("expiring.title", day=_show(end.isoformat()))
    item, location = (spec.get(k, "").strip().upper() for k in ("item", "location"))
    read, unread = _reads(reader, language, hr_gate)
    names = lambda: ", ".join(say(language, "cmp.confirm.check_" + k) if k == "items" else text("read_" + k) for k in unread)
    # Without a first date the filter also lets through every number that has no date at all.
    lines = read("stock", "SerBalVc", "Item Serial Location Quant NewBestBefore CostPrice", f"{item}:{item}" if item and ":" not in item else None,
                 filters={"filter.NewBestBefore": f"1900-01-01:{end.isoformat()}"})
    if lines is None:
        return title, [], [text("expiring.unreadable", names=names())]
    lines = [r for r in lines if _valid(r.get("NewBestBefore", "")) and r["NewBestBefore"] <= end.isoformat() and _value(r, "Quant") > 0
             and (not item or r.get("Item", "").upper() == item) and (not location or r.get("Location", "").upper() == location)]
    wanted = {r.get("Item", "") for r in lines} or {item}
    cards = {r.get("Code", "").upper(): r.get("Name", "") for r in read("items", "INVc", "Code Name", codes=wanted) or []}
    if item and not unread and item not in cards:
        return title, [], [text("expiring.unknown", field=_text(language, "item"), code=item)]
    if location and not lines:
        places = read("places", "LocationVc", "Code")
        if places and location not in {r.get("Code", "").upper() for r in places}:
            return title, [], [text("expiring.unknown", field=say(language, "cmp.goods.warehouse"), code=location)]
    lines.sort(key=lambda r: (r["NewBestBefore"], r.get("Item", ""), r.get("Serial", "")))
    rows, value, count, named, unpriced = [], Counter(), Counter(), defaultdict(list), 0
    for r in lines:
        q, day = _value(r, "Quant"), r["NewBestBefore"]
        state = "expired" if day < today.isoformat() else "expiring"
        price = _value(r, "CostPrice")
        worth = round(q * price, 2)             # once: the sentence and the column give the same total
        unpriced += not price
        value[state] += worth
        count[state] += 1
        named[state].append(f"{r.get('Item', '')} {r.get('Serial', '')} ({_show(day)}, "
                            f"{text('pieces', q=decimal_sign(language, stock_answers._number(q)))})")
        rows.append((r.get("Item", ""), cards.get(r.get("Item", "").upper(), ""), r.get("Serial", ""), r.get("Location", ""),
                     int(q) if q == int(q) else float(q), day, (today.fromisoformat(day) - today).days,
                     float(worth) if price else None, text("expiring." + state)))
    notes = []
    currency = comparisons._base_currency(reader) if rows and reader.remaining() > 0 else ""
    for state in ("expired", "expiring"):
        if count[state]:
            notes.append(text("expiring.sum_" + state, n=count[state], day=_show(end.isoformat()),
                              value=f"{amount_text(language, value[state])} {currency}".rstrip(), items=_listed(language, named[state])))
        else:
            notes.append(text("expiring.no_" + state, day=_show(end.isoformat())))
    notes = [" ".join(notes)]
    if unpriced:
        notes.append(text("expiring.unpriced", n=unpriced))
    if unread:
        notes.append(text("unread", names=names()))
    return title, rows, [*notes, text("expiring.basis")]


NUMBER = SimpleNamespace(
    entry=partial(_entry, "", {"serial": "string", "item": "string"}, _ASKED, {"serial": "00123"}),
    matches=partial(_asks, (_ASKED,), _NOT_ONE), headings=_headings, check_spec=_check_number, run=_run_number, excel_spec=excel_spec)
EXPIRES = SimpleNamespace(
    entry=partial(_entry, "expiring.", {"days": "integer", "item": "string", "location": "string"}, _EXPIRES, {}),
    matches=partial(_asks, (_EXPIRES, _GOODS), _NOT_GOODS), headings=_headings_expiring, check_spec=_check, run=_run_expiring, excel_spec=excel_spec)
