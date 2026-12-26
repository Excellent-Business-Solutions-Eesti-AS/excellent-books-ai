"""Everything about one item: one short row for each fact, with the question that opens more of it.

Design: docs/superpowers/specs/2026-12-26-1.0.92-design.md, part D. No calculation of its own: the stock is that of the item stock
answer, the pace that of stock lasts, the arrivals those of goods on the way, the prices those of the purchase price rises and
the gaps those of the card check. Books has no index of the orders by item: the open orders are read by their mark, as there.
"""
import re
from collections import Counter, defaultdict
from datetime import timedelta
from decimal import ROUND_HALF_UP, Decimal
from functools import partial

from . import card_gaps, control, deliver_today, erp, goods_way, records, reports, stock_answers, stock_lasts
from . import purchase_rises as rises
from .comparison_texts import decimal_sign, say
from .ledger_check import _value
from .year_check import _read, _show, _valid

ID = "MCP/item-overview"
SECONDS = 60            # for the whole answer
_PERIODS = (30, 365)    # days
_INVOICED = ("IVVc", "IVCashVc")
_TRIES = 3              # goods receipts to look at for a price: the last one can be free of charge
_NAMED = 5
_FOUND = 10             # items named when a name fits more than one
_CARD = ("Code Name ItemType Terminated Group Unittext UPrice1 PriceFactor VATCode EKNCode Weight NetWeight InPrice WeighedAvPrice BarCode")

# The parts read the same records: one read with the fields of all of them.
_SHARED = {key: [*dict.fromkeys(fields.split())] for key, fields in {
    ("INVc", "Code"): f"{_CARD} {stock_answers.CARD} MinLevel",
    ("ItemStatusVc", "Code"): stock_answers.STATUS,
    ("MainStockBlock", ""): stock_answers.SETTINGS,
    ("ORVc", "OSFlag"): " ".join((deliver_today._ORDER, stock_answers.OPEN["ORVc"][0], deliver_today._ORDER_ROWS, stock_answers.OPEN["ORVc"][1])),
    ("SHVc", "OKFlag"): "OKFlag SerNr ShipDate Location Invalid OrderNr ArtCode Ship OrdRow",
    ("POVc", "OSFlag"): " ".join((goods_way._HEAD, stock_answers.OPEN["POVc"][0], goods_way._ROWS, stock_answers.OPEN["POVc"][1]))}.items()}

_ONE = r"(item|product|article|artik(kel|li|lit|list|lil|lile|liga)|too(de|te|det|tega|test|tel)|kau(p|ba|bast|baga|bal))"
# "Everything" is plain, whatever is named after it.
_ALL = (rf"\b(everything|all( there is)?|all details|full (picture|story|details))\b( \w+){{0,3}} (about|on|for|of) (\w+ )?{_ONE}\b(?! (cards?|groups?))|"
        rf"\bwhat (do|can) (we|you|i) (know|tell me|say) about (\w+ )?{_ONE}\b(?! (cards?|groups?))|"
        rf"\bk(õik|õike|õigest)\b( \w+){{0,3}} {_ONE}\b( \S+)? (kohta|osas)\b|\bk(õik|õike|õigest)\b,? (mis|mida)\b.*\b{_ONE}\b|"
        rf"\bk(õik|õike) (ühe |selle )?{_ONE}\b.*\b(kohta|ühes)\b|\bk(õigest|õik|õike) (artiklist|tootest|kaubast)\b|"
        rf"\bmida (me |sa |te )?(tea(me|d|te)|oskad)\b.*\b{_ONE}\b|\bmida\b.*\b{_ONE}\b.*\btea(me|d|te|n)\b")
_STATE = (rf"\bhow(['’]s| is| are things with| does)\b( \w+)? {_ONE}\b.*\b(doing|going|performing?|do)\b|\bhow are things with (the |our )?{_ONE}\b|"
          rf"\b(overview|summary|snapshot|profile|full view) (of|for|about|on) (the |this |our |one |an? )*{_ONE}\b(?! (cards?|groups?))|\b{_ONE} (\S+ )?(overview|summary|snapshot|profile)\b|"
          rf"\b(status|state|situation) (of|with) (the |this |our )?{_ONE} \S+|\bwhat(['’]s| is) (up|going on|happening) with (the |this |our )?{_ONE}\b|"
          rf"\btell me (more )?about (the |this |our )?{_ONE}\b(?! (cards?|groups?))|"
          rf"\bmis (seis|seisus|olukord|lugu)\b.*\b{_ONE}\b|\b(ülevaa(de|det|te)|kokkuvõt(e|te|et))\b.*\b{_ONE}\b|\b{_ONE}\b( \S+)? (ülevaa(de|det|te)|kokkuvõt(e|et|te))\b|"
          rf"\bkuidas\b.*\b{_ONE}\b.*\bläheb\b|\bkuidas läheb\b.*\b{_ONE}\b|\bmis\b.*\b{_ONE}\b.*\b(toimub|teoksil)\b|\b(räägi|jutusta)\b.*\b{_ONE}\b")
# The person named one subject: another ready answer has all of it. Two or more of them are an overview again.
_TOPICS = (r"\b(free|in stock|on hand|stock( level)?|available|warehouses?|vaba|laos|laosei\w*|ladu\w*|saadaval)\b",
           r"\b(price[sd]?|cost(s|ing)?|hin(d|na|nad|da|naga)|maksab|\w*hin(d|na|nad))\b",
           r"\b(margins?|profit\w*|kasum\w*|kate|müügikate)\b",
           r"\b(sold|sales?|sell(ing|s)?|turnover|müü\w+|müük|käive)\b",
           r"\b(arriv\w*|coming|on the way|suppliers?|purchase\w*|bought|saabu\w*|tulemas|tarnija\w*|ostu\w*)\b",
           r"\b(orders?|ordered|deliver\w*|tellimus\w*|tellitud|lähet\w*)\b",
           r"\b(last|lasts|run(s|ning)? out|jätku\w*|otsa)\b")
_OTHER = (r"\b(how (do|to|can|should) (i|we|you|one)?\b(?! (know|say|tell))|why|when|where|items|products|articles|cards?|groups?|bar ?codes?|serials?|batch\w*|movements?|history|"
          r"customers?|invoices?|deficiency|item status report|report|change|set|create|add|delete|close|"
          r"miks|millal|kus|kuhu|artik(lid|lite|leid)|too(ted|dete|teid)|kaubad|kaupade|kaar(t|di|did|dil)|klass\w*|vöötkood\w*|seeria\w*|partii\w*|liikumis\w*|ajalugu|"
          r"klien\w*|aruan\w*|muuda|muuta|lisa|lisada|loo|luua|kustuta\w*|sulge\w*)\b|arve(?!st)|\bcan (i|we) (deliver|ship)\b|\b(saan|saame|saab)\b.*\b(välja saata|lähetada)\b")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    if re.search(_OTHER, own):
        return False
    named = sum(bool(re.search(topic, own)) for topic in _TOPICS)
    # The AI's own "item overview" does not turn a question for the price into another question.
    return bool(re.search(_ALL, own) or re.search(_STATE, own) and named != 1
                or not named and re.search(rf"\b{_ONE}\b", own) and re.search(f"{_ALL}|{_STATE}", text))


def _text(language, key, **values):
    return say(language, "cmp.item." + key, **values)


def entry(make, rid):
    spec = {"item": dict(type="string", required=True, label=" / ".join(_text(lang, "spec") for lang in ("en", "et")))}
    doc = make(rid, "modIN", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), f"{_ALL}|{_STATE}", spec)
    for language, field in (("en", "answers"), ("et", "answers_et")):
        doc[field].extend(_text(language, "examples").split("\n"))
    doc["verified"]["spec"] = {"item": "A"}
    return doc


def excel_spec(field, value, language):
    return _text(language, "spec"), value


def headings(language, spec):
    return [say(language, "cmp.today.what"), _text(language, "figure"), _text(language, "details"), say(language, "cmp.today.ask")]


def check_spec(spec, language, today):
    if not isinstance(spec.get("item"), str) or not spec["item"].strip():
        raise reports.SpecError(say(language, "cmp.goods.bad", field=_text(language, "spec")))


class _Item:
    """What the parts share: the replies already read, the words, and what could not be read."""

    def __init__(self, reader, language, hr_gate, today):
        self.outer, self.language, self.hr_gate, self.today = reader, language, hr_gate, today
        self.text, self.word, self.kept = partial(_text, language), partial(say, language), {}
        self.end, self.unread, self.sentences, self.notes = records._now() + min(SECONDS, reader.remaining()), [], [], []
        self.reader = self.part()

    def part(self):
        from . import comparisons as cmp

        mine = cmp._Reader(self.outer.session, records._now(), seconds=self.end - records._now())
        mine.kept, mine.shared, mine.brief = self.kept, _SHARED, True
        return mine

    def read(self, name, register, fields, span=None, lines="", filters={}, codes=None, **more):        # {}: no filter of the other answers
        rows = _read(self.reader, register, fields, {}, self.language, self.hr_gate, span, lines=lines, filters=filters, codes=codes, **more)
        if rows is None:
            self.unread.append(self.word(name))
        return rows

    def shown(self, quantity):
        return decimal_sign(self.language, stock_answers._number(Decimal(str(quantity))))


def _find(it, typed):
    """(the item card, None) or (None, the sentence that says why there is none)."""
    from . import comparisons as cmp

    names = "Code Name"
    cards = it.read("cmp.confirm.check_items", "INVc", _CARD, codes={typed})
    if cards is None:
        return None, it.text("unreadable", names=", ".join(it.unread))
    if card := next((c for c in cards if c.get("Code") == typed), cards[0] if len(cards) == 1 else None):
        return card, None
    if not cards and ":" not in typed:
        for span in (f"{typed}:{typed}", f"{typed}:{typed}\u00ff"):         # the whole name, then the start of it
            page = _read(it.reader, "INVc", "Name Code", {}, it.language, it.hr_gate, span, filters={}, record_cap=records.READ_CAP)
            if page is None:
                return None, it.text("unreadable", names=it.word("cmp.confirm.check_items"))
            if cards := [c for c in page if c.get("Name", "").casefold().startswith(typed.casefold())]:
                break
    if len(cards) == 1:
        return _find(it, cards[0]["Code"])
    if cards:
        return None, it.text("several", item=typed, items="; ".join(f"{c.get('Code', '')} {c.get('Name', '')}" for c in cards[:_FOUND])
                             + (" …" if len(cards) > _FOUND else ""))
    return None, it.word("cmp.goods.unknown")


def _history(it, code):
    """(the lines of the item, True when only the last months fit). The item stock answer has read the same lines."""
    from . import comparisons as cmp

    names = stock_answers.HISTORY.split()
    try:
        if not (it.hr_gate(register="ItemHistVc") or records._read_refusal("ItemHistVc", names[0], names)
                or cmp._listing(it.reader.session, "ItemHistVc", names)):
            rows, short = stock_answers._filtered(it.reader, "ItemHistVc", names, code, it.today)
            if it.reader.remaining() > 0:
                return [r for r in rows if r.get("Invalid") != "1" and _valid(r.get("TransDate", ""))], short
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        pass
    it.unread.append(it.word("cmp.confirm.check_history"))
    return None, False


def _stock(it, card, add):
    """The rows of the item stock answer, and the orders behind them."""
    from . import comparisons as cmp

    code, word, shown = card["Code"], it.word, it.shown
    part = it.part()
    answer = stock_answers.run(part, cmp.ITEM_STOCK, {"item": code}, it.language, it.hr_gate, None, None, None, None, 1, True)
    if "error" in answer:
        it.unread.append(word("cmp.goods.stock"))
        return
    it.sentences += part.unread.values()
    _, stock, held, reserved, free, sales, purchases = stock_answers.headings(True, it.language, False)
    places = [tuple(r.values()) for r in answer["rows"]]
    if not places:
        add(free, "", [] if part.unread else [word("cmp.goods.none", code=code)], "free")
        return
    whole = places.pop() if len(places) > 1 else places[0]
    if (varieties := word("cmp.goods.varieties")) in answer["notes"]:       # the only answer with an empty free quantity
        it.notes.append(varieties)

    def about(row):
        return [f"{label}: {shown(q)}" for label, q in zip((stock, held, reserved), row[1:4]) if q != "" and (q or label == stock)]

    add(free, whole[4], about(whole) + ([f"{word('cmp.goods.warehouse')}: {whole[0]}"] if whole is places[0] and whole[0] else []), "free")
    if whole is not places[0]:
        used = sorted((p for p in places if any(p[1:4])), key=lambda p: -(p[4] or 0))
        for p in used[:_NAMED]:
            add(f"{free} ({p[0]})", p[4], about(p))
        if len(used) > _NAMED:
            it.notes.append(it.text("warehouses", names=", ".join(p[0] for p in used[_NAMED:])))

    wanted = lambda r: r.get("ArtCode", "").casefold() == code.casefold() and _value(r, "Quant") > _value(r, "Shipd2")
    orders = it.read("cmp.deliver.read_orders", "ORVc", deliver_today._ORDER, "1", deliver_today._ORDER_ROWS, {"filter.Closed": "0"})
    count = sum(any(map(wanted, rows)) for rows in orders or [])
    add(sales, whole[5], [it.text("orders", n=count)] if count else [], "deliver")
    found = it.read("cmp.way.read_purchase", "POVc", goods_way._HEAD, "1", goods_way._ROWS, {"filter.Closed": "0"}) or []
    mine = [[r for r in rows if wanted(r)] for rows in found]
    parts = goods_way._parts([rows for rows in mine if rows and rows[0].get("OKFlag") == "1"], {}, it.today, it.today)[0]
    drafts = sum((_value(r, "Quant") - _value(r, "Shipd2") for rows in mine for r in rows if r.get("OKFlag") != "1"), Decimal(0))
    add(purchases, whole[6], _arrivals(it, parts) + ([f"{word('cmp.column.planned')}: {shown(drafts)}"] if drafts else []), "arrive")


def _arrivals(it, parts):
    """'6 (planned 03.01.2027)', the earliest first. What has no date comes last."""
    days = Counter()
    for p in parts:
        days[p["state"] == "none", "" if p["state"] == "confirm" else p["day"] or p["text"], p["state"]] += p["left"]
    when = lambda day, state: it.word("cmp.way.day_late" if state == "late" else "cmp.way.day", day=_show(day) if _valid(day) else day) if day else it.word("cmp.way." + state)
    cells = [f"{it.shown(q)} ({when(day, state)})" for (_, day, state), q in sorted(days.items())]
    return cells[:_TRIES] + ([it.word("cmp.goods.more", n=len(cells) - _TRIES)] if len(cells) > _TRIES else [])


def _sales(it, card, history, short, add):
    """Sold is what was invoiced. What left the stock is named when it is not the same: an invoice without a delivery, or the other way round."""
    code, stocked, today = card["Code"], card.get("ItemType") == "1", it.today.isoformat()
    label = lambda n: it.text("sold", n=n)
    if history is None:
        for n in _PERIODS:
            add(label(n), "", [])
        return add(it.text("last_sale"), "", [])
    past = [r for r in history if r["TransDate"] <= today]
    for n in _PERIODS:
        start, left = (it.today - timedelta(days=n - 1)).isoformat(), Counter()
        lines = [dict(r, ItemType=card.get("ItemType")) for r in past if r["TransDate"] >= start]
        invoiced = -sum((_value(r, "Qty") for r in lines if r.get("FileName") in _INVOICED), Decimal(0))
        stock_lasts.count_sales(lines, left, defaultdict(set), code)
        add(label(n), float(invoiced), [it.text("left", q=it.shown(left[code.upper()]))] if stocked and left[code.upper()] != invoiced else [],
            "sales" if n == _PERIODS[-1] else "")
    out = [r for r in past if _value(r, "Qty") < 0 and (r.get("FileName") in _INVOICED or r.get("FileName") == "SHVc")]
    if out:
        last = max(out, key=lambda r: (r["TransDate"], int(r.get("SerNr") or 0)))
        kind = stock_answers._kind(partial(stock_answers._text, it.language), last["FileName"])
        add(it.text("last_sale"), last["TransDate"], [f"{kind} {last.get('TransNr', '')}: {it.shown(-_value(last, 'Qty'))}"])
    else:
        add(it.text("last_sale"), "", [it.text("never_in", n=stock_answers.HISTORY_MONTHS) if short else it.text("never")])


def _lasts(it, card, history, add):
    part = it.part()
    lines = None if history is None else [dict(r, ItemType=card["ItemType"]) for r in history]
    _, table, _ = stock_lasts.run(part, {"item": card["Code"]}, it.language, it.hr_gate, it.today, lines)
    word = lambda key: it.word("cmp.lasts." + key)
    if not table:
        it.unread += part.unread
        return add(it.text("until"), "", [] if part.unread else [it.text("no_pace", n=stock_lasts._NUMBERS["period"])], "lasts")
    it.unread += part.unread
    row = table[0]
    add(it.text("until"), row[5], [f"{word('week')}: {it.shown(row[4])}", *([f"{word('order')}: {it.shown(row[7])}"] if row[7] else []), row[9]], "lasts")


def _prices(it, card, history, short, add):
    """The base price, the price of the last goods receipt and what stays between them. Returns the zone of the last supplier's receipt."""
    from . import comparisons as cmp

    code, kept, zone = card["Code"], {}, ""
    names = {"BaseCurBlock": "cmp.month.base", "PUVc": "cmp.goods.PUVc.plural", "ITVc": "cmp.rise.read_ITVc", "PLVc": "cmp.newprice.read_PLVc"}

    def read(register, fields, *args, **more):
        return it.read(names.get(register, "cmp.rise.read_" + register), register, fields, *args, **more)

    def vat_rates():
        if "rates" not in kept:
            kept["rates"] = read("VATCodeBlock", rises.VAT_FIELDS)
        return kept["rates"]

    base = next((r["BaseCur1"] for r in read("BaseCurBlock", "BaseCur1") or [] if r.get("BaseCur1")), "")
    price, details, net = _value(card, "UPrice1"), [it.text("no_price")], None
    if price > 0:
        sales = rises._sale_prices(read, {code.upper(): card}, it.today, vat_rates)
        net = (sales or {}).get(code.upper())
        details = [base]
        if sales is not None:
            taxed = (read("AccBlock", "BasePriceInclVAT VATCodeDom") or [{}])[0].get("BasePriceInclVAT", "0") not in ("", "0")
            details.append(it.text("with_vat" if taxed else "without_vat"))
        if (units := _value(card, "PriceFactor")) not in (0, 1):
            details.append(it.text("units", n=it.shown(units)))
    lists = [] if cmp._ODD_CODE.search(code) else read("PLVc", "ArtCode PLCode ExVatPrice CustCode", f"{code}:{code}") or []
    lists = [*dict.fromkeys(r.get("PLCode", "") for r in lists if not r.get("CustCode") and _value(r, "ExVatPrice") > 0)]
    if lists:
        details.append(it.text("lists", n=len(lists), names=", ".join(lists[:_NAMED]) + (" …" if len(lists) > _NAMED else "")))
    add(it.word("cmp.rise.sale"), float(price) if price > 0 else "", details, "price")

    last = {}
    came = [r for r in history or [] if r.get("FileName") == "PUVc" and _value(r, "Qty") > 0 and r["TransDate"] <= it.today.isoformat()]
    receipts = {(r["TransDate"], int(r["TransNr"])) for r in came if r.get("TransNr", "").isdigit()}       # an opening balance has no number
    for _, number in sorted(receipts, reverse=True)[:_TRIES]:
        found = read("PUVc", "SerNr ExportFlag " + rises._HEAD.replace("SerNr ", ""), f"{number}:{number}", rises._ROWS)
        if not found:
            break
        zone = zone or found[0][0].get("ExportFlag", "")
        _, last, suppliers, _, _ = rises._prices([(it.today, found)], it.today, base, code, vat_rates)
        if last:
            break
    if not last:
        add(it.text("bought"), "", [it.text("never_in", n=stock_answers.HISTORY_MONTHS) if short else it.text("never")] if history is not None and not came else
            [it.text("no_cost")] if came else [], "bought")
        return zone
    (_, who), (day, number, cost) = next(iter(last.items()))
    add(it.text("bought"), float(rises._rounded(cost)), [base, f"{suppliers[who]} ({who})" if suppliers[who] else who, _show(day)], "bought")
    if net:
        add(it.word("cmp.column.margin"), float(((net - cost) / net * 100).quantize(Decimal("0.1"), ROUND_HALF_UP)), [it.text("margin")], "margin")
    return zone


def _gaps(it, card, history, zone, add):
    """The card check for this item. It looks at the documents of a year; one item has them in its history."""
    code, start = card["Code"], card_gaps._start(it.today, 12).isoformat()
    year = lambda rows: {(r["FileName"], r.get("TransNr")): r for r in rows if r.get("FileName") in ("IVVc", "PUVc") and start <= r.get("TransDate", "") <= it.today.isoformat()}
    documents, found, issues = year(history or []), {}, []
    used, plain = Counter({code: len(documents)} if documents else {}), card_gaps._Reads(it.reader, it.hr_gate).read
    invoices = [r for (kind, _), r in documents.items() if kind == "IVVc" and _value(r, "Qty") < 0]
    missing = card.get("ItemType") == "1" and (not card.get("EKNCode") or not (_value(card, "Weight") or _value(card, "NetWeight")))
    eu = zone in card_gaps._EU
    if missing and invoices and not eu:
        last = max(int(r.get("TransNr") or 0) for r in invoices)
        eu = any(r.get("ExportFlag") in card_gaps._EU for r in it.read("cmp.goods.IVVc.plural", "IVVc", "SerNr ExportFlag", f"{last}:{last}") or [])
    name = card.get("Name", "")
    if used and name and ":" not in name:
        for other in it.read("cmp.confirm.check_items", "INVc", "Name Code Terminated", f"{name}:{name}") or []:
            if other.get("Code") != code and other.get("Terminated") != "1" and len(used) <= _NAMED:
                lines = it.read("cmp.confirm.check_history", "ItemHistVc", "ArtCode TransDate FileName TransNr", f"{other['Code']}:{other['Code']}",
                                filters={"filter.TransDate": f"{start}:{it.today.isoformat()}"})
                if theirs := year(lines or []):
                    used[other["Code"]] = len(theirs)

    def read(register, fields, span="", *, sort="Code", **more):
        if register == "INVc" and sort == "Code" and span == f"{code}:{code}":
            return [card]
        if sort == "BarCode":           # the check of all cards reads every barcode of the company
            if not (span := card.get("BarCode", "")):
                return []
            if card_gaps._ODD_RANGE_VALUE.search(span):
                raise card_gaps._Unread(register)
            span = f"{span}:{span}"
        return plain(register, fields, span, sort=sort, **more)

    def gap(kind, cards, _, shared_field=None):
        cards = cards if isinstance(cards, list) else [cards]
        if own := next((c for c in cards if c["Code"] == code), None):
            found[kind] = card_gaps.explain(it.language, kind, own, cards, shared_field)

    card_gaps._item_gaps(read, used, {code} if eu else set(), {code} if invoices else set(), gap, issues)
    it.sentences += dict.fromkeys(card_gaps._text(it.language, e.reason, source=card_gaps._text(it.language, e.source)) for e in issues)
    whole = not issues and history is not None
    add(it.text("gaps"), len(found) if found or whole else "", [" ".join(f"{card_gaps._text(it.language, kind)}: {found[kind]}" for kind in card_gaps._GAPS if kind in found)], "gaps")
    if missing and used and not eu:
        it.notes.append(it.text("intrastat"))


def run(reader, spec, language, hr_gate, today):
    from . import questions

    it = _Item(reader, language, hr_gate, today)
    text, title, rows = it.text, _text(language, "name"), []
    reader.unread = it.unread
    card, why = _find(it, spec["item"].strip())
    if not card:
        return title, [], [why]
    code, stocked = card["Code"], card.get("ItemType") == "1"

    def add(what, figure, details, ask=""):
        rows.append((what, figure, "; ".join(filter(None, details)), questions.text(language, "items") if ask == "gaps" else
                     text("ask." + ask, item=code) if ask else ""))

    group = card.get("Group", "")
    if group:
        named = it.read("cmp.rise.read_ITVc", "ITVc", "Code Comment", codes={group}) or [{}]
        group = text("group", group=" ".join(filter(None, (group, named[0].get("Comment")))) if named else group)
    add(text("item", item=code), card.get("Name", ""), [text("closed" if card.get("Terminated") == "1" else "in_use"), group,
                                                        card.get("Unittext") and text("unit", unit=card["Unittext"])])
    if stocked:
        _stock(it, card, add)
    else:
        add(it.word("cmp.goods.stock"), "", [text("no_stock")])
    history, short = _history(it, code)
    _sales(it, card, history, short, add)
    if stocked:
        _lasts(it, card, None if short else history, add)         # the oldest movement can stand before a cut history
    zone = _prices(it, card, history, short, add)
    _gaps(it, card, history, zone, add)

    notes = [text("first", item=code)]
    if it.unread:
        notes.append(it.word("cmp.deliver.unread", names=", ".join(dict.fromkeys(it.unread))))
    notes += dict.fromkeys(it.sentences)
    if stocked:
        notes.append(text("free"))
    return title, rows, [*notes, text("basis"), *it.notes]
