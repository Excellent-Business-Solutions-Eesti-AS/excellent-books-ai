"""Prices of one item. Keep purchase terms, actual purchases and sales prices separate.

Design: docs/superpowers/specs/2026-12-26-1.0.96-design.md, part A. A receipt and its invoice are one purchase.
"""
import re
from collections import Counter, defaultdict
from datetime import timedelta
from decimal import Decimal
from functools import partial

from . import item_overview, new_sales_prices, purchase_rises, reports
from .comparison_texts import say
from .ledger_check import _printed, _value
from .quotations import _days
from .year_check import _show, time_limit

ID = "MCP/item-prices"
_DAYS, _LONGEST = 365, 730
_PURCHASE = "ItemCode VECode VEName VEItemCode Location PurPrice CurncyCode DefaultChoice VEUnit PIFactor MinPOQty PlannedDelDays"
_LISTS = "Code Comment CurncyCode InclVAT DepPrice StartDate EndDate PLReplCode VATCode"
_PRICES = "ArtCode PLCode ExVatPrice CustCode VATCode DonotRecalculate NoOtherPricing"
_INVOICE = "TransDate InvDate SerNr OKFlag Invalid InvType VECode VEName CurncyCode"
_PRICE = (r"\b(prices?|price ?lists?|(?:what|how much) (?:does|did) .+ cost|how much is (?:the |our )?(?:item|article|product)|"
          r"(what|how much) (do|did) we pay|hinnakir\w*|(sisseostu|ostu|müügi|baas|tarnija)?hin(d|da|du|dade\w*|na|nad|naga|nale|nasid)|maksab|maksame)\b")
_OTHER = (r"\b(items|products|articles|groups?|customers?|clients?|discounts?|stock|inventory|valuation|worth|below|under|"
          r"set|chang\w*|update|edit|raise|lower|suggest|new|how (do|can|to)|statistics|monthly|by month|history|which (item|product)|cheapest|invoices?|orders?|profits?|margins?|turnover|last (month|year|quarter)|"
          r"artik(lid|lite|leid)|too(ted|dete|teid)|kaubad|kaupade|klien\w*|allahind\w*|laoväärt\w*|laoseis\w*|omahin\w*|"
          r"muut\w*|muuda\w*|tõst\w*|aland\w*|määra\w*|uus|uued|paku\w*|statisti\w*|kuude|ajalugu|müüs\w*|kasum\w*|\w*käi(ve|bed?|vet)|mullu\w*|eelmis\w* (kuu|aasta|kvartal)\w*|aastal|kõige kallim\w*|tellimus\w*)\b")


def matches(question, keywords):
    own = question or keywords or ""
    if re.search(_OTHER, own, re.I):
        return False
    item = re.search(rf"\b{item_overview._ONE}\b", own, re.I)
    rest = re.sub(r"\b(price ?list|hinnakiri|hinnakirja)\s+\S+", "", own, flags=re.I)
    code = re.search(rf"\b(?!I\b){item_overview._CODE}", rest if not rest.isupper() else rest.lower(), re.I)
    return bool((item or code) and re.search(_PRICE, own, re.I))


def text(language, key, **values):
    return say(language, "cmp.itemprice." + key, **values)


def entry(make, rid):
    spec = {k: dict(type=kind, required=k == "item", label=" / ".join(text(lang, k) for lang in ("en", "et")))
            for k, kind in (("item", "string"), ("days", "integer"))}
    doc = make(rid, "modIN", *(text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _PRICE, spec)
    doc["verified"]["spec"] = {"item": "2006"}
    doc["run_hint"] = text("en", "days")
    return doc


def excel_spec(field, value, language):
    return text(language, field), value


def check_spec(spec, language, today):
    from . import comparisons as cmp

    item = spec.get("item")
    if (not isinstance(item, (str, int)) or isinstance(item, bool) or not str(item).strip()
            or cmp._ODD_CODE.search(str(item).strip()) or ";" in str(item)):
        raise reports.SpecError(text(language, "one"))
    try:
        if 1 <= _days(spec.get("days", _DAYS)) <= _LONGEST:
            return
    except ValueError:
        pass
    raise reports.SpecError(say(language, "cmp.lasts.bad_days", field=text(language, "days"), most=_LONGEST))


_COLUMNS = ("late.kind way.supplier supplier_name supplier_item column.warehouse column.price_list list_name vat.contact "
            "column.price pay.currency vat column.unit factor minimum goods.date goods.document low high rise.bought "
            "start quote.until way.state lasts.remark").split()


def headings(language, spec):
    return [say(language, "cmp." + k) if "." in k else text(language, k) for k in _COLUMNS]


def _shown(price):
    """Two decimals when they are exact. A stored price keeps its own; a division gets four."""
    short = price.quantize(Decimal("0.01"))
    if short != price:
        short = price if price.as_tuple().exponent >= -6 else price.quantize(Decimal("0.0001"))
    return format(short, "f")


def _history(read, code, base, first, today, receipts):
    """Only whole date ranges count. Keep all distinct prices on the last document in document order."""
    name, reg, head, lines = (("cmp.goods.PUVc.plural", "PUVc", purchase_rises._HEAD, purchase_rises._ROWS) if receipts else
                              ("cmp.wait.VIVc", "VIVc", _INVOICE, "Item qty Sum stp ovst"))
    found, end = {}, today
    while end >= first:
        begin = max(first, end - purchase_rises._PART)
        docs = read(name, reg, head, f"{begin}:{end}", lines=lines)
        if docs is None:
            break
        for rows in docs:
            h = rows[0]
            if (h.get("OKFlag") != "1" or h.get("Invalid") == "1" or not h.get("VECode")
                    or not receipts and h.get("InvType") not in ("1", "2")):
                continue
            key = h["VECode"], h.get("CurncyCode") or base, _value(h, "InclVAT") != 0     # prices with and without VAT do not compare
            stamp = h["TransDate"], int(h.get("SerNr") or 0)
            for r in rows:
                if (r.get("stp") != "1" or r.get("ovst", "0") not in ("", "0")
                        or r.get("ArtCode" if receipts else "Item", "").casefold() != code.casefold()):
                    continue
                qty = _value(r, "Quant" if receipts else "qty")
                if qty <= 0:
                    continue
                price = _value(r, "UPrice") if receipts else _value(r, "Sum") / qty
                if price < 0:
                    continue
                last, prices, supplier, low, high, bought = found.get(key, (stamp, {}, h, price, price, 0))
                if stamp > last:
                    last, prices, supplier = stamp, {}, h
                if stamp == last:
                    prices.setdefault(price, _shown(price))
                found[key] = last, prices, supplier, min(low, price), max(high, price), bought + qty
        end = begin - timedelta(days=1)
    return found, end + timedelta(days=1)


def _sales(lists, prices, card, today, base, language, unknown, notes):
    """A contact price also represents its list. Do not invent a zero for a missing price record."""
    t = partial(text, language)
    periods = defaultdict(list)
    for rows in lists or []:
        periods[rows[0]["Code"]].append(rows)

    def status(h):
        if h.get("StartDate", "") > today:
            return "future"
        return "expired" if h.get("EndDate") and h["EndDate"] < today else "current"

    definitions = {code: next((d for d in reversed(group) if status(d[0]) == "current"), group[-1])
                   for code, group in periods.items()}
    alike = Counter(code.casefold() for code in definitions)
    folded = {code.casefold(): code for code in definitions if alike[code.casefold()] == 1}
    seen, ordered = set(), []

    def terms(row, definition):
        if _value(definition[0], "DepPrice"):
            yield t("quantity")
        if new_sales_prices._calculated(row, definition, card):
            yield t("formula")

    for r in prices or []:
        code, contact = r.get("PLCode", ""), r.get("CustCode", "")
        known = code if code in definitions else folded.get(code.casefold())
        seen.add(known)
        definition = definitions.get(known)
        h = definition[0] if definition else {}
        start, end = h.get("StartDate", ""), h.get("EndDate", "")
        state = status(h)
        rank = 3 if definition and state != "current" else 2 if not definition else int(bool(contact))
        remarks = list(terms(r, definition)) if definition else []
        if h.get("PLReplCode"):
            remarks.append(t("replacement", code=h["PLReplCode"]))
        row = dict(kind=t("special" if contact else "list"), price_list=code, list_name=h.get("Comment", ""), contact=contact,
                   price=r.get("ExVatPrice", ""), currency=(h.get("CurncyCode") or base) if definition else unknown,
                   vat=t("included" if _value(h, "InclVAT") else "excluded") if definition else unknown,
                   start=start, until=end, state=t(state) if definition else unknown, remark=", ".join(remarks))
        ordered.append((rank, row))
    missing = [code for code in definitions if code not in seen]
    if prices is not None and missing:
        groups = defaultdict(list)

        def note(shown):
            labels = [", ".join(codes) + (f" ({detail})" if detail else "") for detail, codes in groups.items() if codes]
            if shown < len(missing):
                labels.append("… " + say(language, "cmp.way.more", n=len(missing) - shown))
            return t("missing", n=len(missing), lists=" / ".join(labels))

        def label_for(head):
            label = " — ".join(filter(None, (head["Code"], head.get("Comment"))))
            start, end = head.get("StartDate"), head.get("EndDate")
            if start or end:
                label += f" ({start or '…'} – {end or '…'})"
            return label

        shown = 0
        for code in missing[:item_overview._SHOWN]:
            added = []
            for definition in periods[code]:
                codes = groups[", ".join(terms({"ArtCode": card["Code"]}, definition))]
                codes.append(label_for(definition[0]))
                added.append(codes)
            if len(note(shown + 1)) > 6000:
                for codes in added:
                    codes.pop()
                continue
            shown += 1
        notes.append(note(shown))
    return [r for _, r in sorted(ordered, key=lambda pair: pair[0])]


class _Item(item_overview._Item):
    """A name can resolve to a code Books cannot use as a range. Never scan all cards."""

    def read(self, name, register, fields, *args, codes=None, **options):
        from . import comparisons as cmp

        if codes and any(map(cmp._ODD_CODE.search, codes)):
            self.unread.append(self.word(name))
            return None
        return super().read(name, register, fields, *args, codes=codes, **options)


def run(reader, spec, language, hr_gate, today):
    t, word = partial(text, language), partial(say, language)
    it = _Item(reader, language, hr_gate, today, seconds=20)
    reader.unread = it.unread
    card, reason = item_overview._find(it, str(spec["item"]).strip())
    if not card:
        return t("name"), [], [t("unknown_item") if reason == word("cmp.goods.unknown") else reason]
    code, unit = card["Code"], card.get("Unittext", "")
    title = " ".join(filter(None, (t("name"), code, card.get("Name"), unit)))
    read, unknown = it.read, word("cmp.post.unknown")
    currency = read("cmp.quote.base_currency", "BaseCurBlock", "BaseCur1")
    base = (currency or [{}])[0].get("BaseCur1") or word("cmp.quote.base_currency")
    settings = read("cmp.rise.read_AccBlock", "AccBlock", "BasePriceInclVAT VATCodeDom")
    purchases = read("cmp.lasts.purchase_items", "PIVc", _PURCHASE, codes={code})
    lists = read("cmp.newprice.read_PLDefVc", "PLDefVc", _LISTS, lines="ItemCode Formula CodeType")
    prices = read("cmp.newprice.read_PLVc", "PLVc", _PRICES, codes={code})
    first = today - timedelta(days=_days(spec.get("days", _DAYS)) - 1)
    with time_limit(it.reader, 10):
        with time_limit(it.reader, 6):
            receipts, start = _history(read, code, base, first, today, True)
        bills, since = _history(read, code, base, first, today, False)

    rows, notes = [], []
    if it.unread:
        notes.append(t("unread", names=", ".join(it.unread)))
    if purchases == []:
        notes.append(t("none"))
    for p in purchases or []:
        remarks = [t("default")] if _value(p, "DefaultChoice") else []
        if p.get("PlannedDelDays"):
            remarks.append(t("delivery", n=p["PlannedDelDays"]))
        rows.append(dict(kind=t("purchase"), supplier=p.get("VECode", ""), supplier_name=p.get("VEName", ""), supplier_item=p.get("VEItemCode", ""),
                         warehouse=p.get("Location", ""), price=p.get("PurPrice", ""), currency=p.get("CurncyCode") or base, vat=unknown,
                         unit=p.get("VEUnit", ""), factor=p.get("PIFactor", ""), minimum=p.get("MinPOQty", ""), remark=", ".join(remarks)))
    dates = lambda day: f"{_show(str(day))} – {_show(str(today))}"
    notes.append(t("period", dates=dates(first)))
    for kind, found, covered in (("receipt", receipts, start), ("bill", bills, since)):
        if first < covered <= today:
            source = word("cmp.goods.PUVc.plural" if kind == "receipt" else "cmp.wait.VIVc")
            notes.append(t("short", source=source, dates=dates(covered)))
        for (supplier, cur, incl), (_, values, h, low, high, qty) in sorted(found.items()):
            if kind == "bill" and any(key[:2] == (supplier, cur) for key in receipts):
                continue
            rows.append(dict(kind=t(kind), supplier=supplier, supplier_name=h.get("VEName", ""), price=" / ".join(values.values()),
                             currency=cur, vat=t("included" if incl else "excluded"),
                             date=h["TransDate"], document=h.get("SerNr", ""), low=_shown(low), high=_shown(high), bought=_printed(qty)))
    varied = [f"{r['supplier']} {r['low']}–{r['high']} {r['currency']}" for r in rows if r.get("low") != r.get("high")]
    if varied:                  # the last price alone can mislead
        notes.append(t("varied", prices=", ".join(varied[:item_overview._FOUND]) + (" …" if len(varied) > item_overview._FOUND else "")))
    if not receipts and not bills and min(start, since) <= today:
        notes.append(t("no_match"))
    vat = t("included" if _value((settings or [{}])[0], "BasePriceInclVAT") else "excluded") if settings is not None else unknown
    sales = [dict(kind=t("base"), price=card.get("UPrice1", ""), currency=base, vat=vat)]
    sales.extend(_sales(lists, prices, card, today.isoformat(), base, language, unknown, notes))
    rows.extend(dict(r, factor=card.get("PriceFactor", "")) for r in sales)
    counts = Counter(r["kind"] for r in rows)
    notes.insert(0, ", ".join(f"{kind} ({n})" for kind, n in counts.items()))
    keys = [k.split(".")[-1] for k in _COLUMNS]
    return title, [[r.get(k, "") for k in keys] for r in rows], notes
