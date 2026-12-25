"""Which purchase prices went up, what does it cost, and which sales prices are now too low?

Design: docs/superpowers/specs/2026-12-25-1.0.88-design.md, part B. Measured on the demo: the supplier's price of one stock
unit is UPrice of the receipt row, in the currency of the receipt. CostPrice has freight and customs in it, InPrice is only a
copy from the item card.
"""
import re
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from functools import partial

from . import reports
from .comparison_texts import amount_text, decimal_sign, say
from .ledger_check import _value
from .quotations import _days
from .year_check import _read, _show

ID = "MCP/purchase-price-rises"
_DAYS, _LONGEST = 90, 366
_YEAR = timedelta(days=365)     # the prices before are from so many days
_PART = timedelta(days=45)      # one read of the goods receipts covers so many days and the day before them
_RESERVE = 30                   # of 120 seconds: for the item cards of the listed items
_PERCENT, _MOST = Decimal(2), 1000
_THIN = 10                      # percent: a margin under this is named
_NAMED = 5
_HEAD = "TransDate SerNr OKFlag Invalid VECode VEName CurncyCode FrRate ToRateB1 BaseRate1 BaseRate2 InclVAT"
_ROWS = "ArtCode Quant UPrice VATCode stp ovst"

_BOUGHT = (r"(purchas(e|ing) (cost|price)s?|buying prices?|cost prices?|(supplier|vendor)s?('s?)? (\w+ )?prices?|prices? (of|from|by) (\w+ )?(suppliers?|vendors?)|prices? we pay|"
           r"(sisse)?ostuhin\w*|sisseostu hin\w*|tarnija\w* (\w+ )?hin[dn]\w*|hin[dn]\w* tarnija\w*)")
_UP = (r"(up|ris(e|es|en|ing)|rose|increas\w*|higher|raised?|raising|hikes?|jump\w*|gr[eo]wn?|changed?|"
       r"tõus\w*|tõst(is|sid|nud|etud|eti)|kasva\w*|suurene\w*|kalline\w*|kallimaks|kõrgemaks|kõrgemad?|muutu\w*)")
_SALES = r"((sales?|selling) prices?|müügihin\w*)"
_LOW = (r"(too low|not enough|below (the |our )?(new )?(purchase|buying) prices?|(need|have) to (go up|be raised|rise)|"
        r"liiga (madal\w*|väike\w*|väikse\w*)|liiga odav\w*|madalaks|alla (\w+ )?ostuhin\w*|(peaks|tuleks|vaja) (\w+ )?tõst\w*)")
_ASKED = (rf"\b{_BOUGHT}(?!\w).*\b{_UP}\b|\b{_UP}\b.*\b{_BOUGHT}(?!\w)|\b{_SALES}\b.*\b{_LOW}(?!\w)|\b{_LOW}(?!\w).*\b{_SALES}\b|"
          r"\b(got|gotten|getting|become|became|becoming) (\w+ )?more expensive\b|\bprice (rises?|increases?|hikes?)\b|\b(suppliers?|vendors?)\b.*\braised?\b.*\bprices?\b|"
          r"\bpay(ing)? more (for|than)\b|\bcosts? (us )?more to buy\b|"
          r"\bkallinenud\b|\bkallines\b|\bläi(nud|ks|nd) (\w+ )?kallimaks\b|\bhinnatõus\w*|\btarnija\w*\b.*\bhin[dn]\w*\b.*\btõst\w*|\btarnija\w*\b.*\btõst\w*\b.*\bhin[dn]\w*|"
          r"\bmaksame (\w+ )?rohkem\b.*\b(kauba|kaupade|artikli\w*|toodete|sama)\b")
_OTHER = (r"\b(how (do|to|can|should|must) (i |we |you |one )?(?!much)|below cost|under cost|customers?|clients?|invoices?|orders?|contracts?|quot\w*|salar\w*|wages|rent|electricity|"
          r"price lists?|stock value|payments?|interest|budget|forecast|(?<!sales )(?<!selling )price to (charge|ask)|"
          r"kuidas|omahin\w*|klien\w*|\w*arve(t|te|d|l|lt|st|id)?|tellimus\w*|leping\w*|pakkumi\w*|palk|palga\w*|üür\w*|elekt\w*|hinnakir\w*|laoväärtus\w*|eelarve\w*|laenu\w*)\b")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return bool(re.search(_ASKED, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.rise." + key, **values)


def entry(make, rid):
    kinds = dict(supplier="string", item="string", days="integer", min_percent="number")
    spec = {key: dict(type=kind, label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et"))) for key, kind in kinds.items()}
    return make(rid, "modPL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _ASKED, spec)


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def headings(language, spec):
    return [say(language, "cmp.goods.item"), say(language, "cmp.column.name"), say(language, "cmp.way.supplier"),
            *(_text(language, k) for k in ("before", "now", "rise", "percent", "bought", "receipts", "extra", "sale", "margin_before", "margin_now")),
            say(language, "cmp.lasts.remark")]


def _percent(spec):
    value = Decimal(str(spec.get("min_percent", _PERCENT)).strip().replace(",", "."))
    if not value.is_finite() or not 0 <= value <= _MOST:
        raise ValueError
    return value


def check_spec(spec, language, today):
    try:
        good = 0 < _days(spec.get("days", _DAYS)) <= _LONGEST
    except ValueError:
        good = False
    if not good:
        raise reports.SpecError(say(language, "cmp.lasts.bad_days", field=_text(language, "spec.days"), most=_LONGEST))
    try:
        _percent(spec)
    except (ValueError, InvalidOperation):
        raise reports.SpecError(_text(language, "bad_percent", field=_text(language, "spec.min_percent"), most=_MOST)) from None
    for key in ("supplier", "item"):
        if key in spec and not str(spec[key]).strip():
            raise reports.SpecError(say(language, "cmp.goods.bad", field=_text(language, "spec." + key)))


def _rate(head, base):
    """What one unit of the receipt's currency is worth in the base currency. None: nobody knows."""
    if head.get("CurncyCode", "") in ("", base):
        return Decimal(1)
    for to, of in (("ToRateB1", "FrRate"), ("BaseRate1", "BaseRate2")):
        if _value(head, to) and _value(head, of):
            return _value(head, to) / _value(head, of)
    return None if base else Decimal(1)


def _net(value, code, day, rates):
    """The price without VAT. None: no rate for this VAT code on this day."""
    from . import comparisons as cmp

    rate = next((r for r in rates or [] if code and r.get("VATCode") == code
                 and r.get("ValidFrom", "") <= day <= r.get("ValidUntil", "9999-12-31")), None)
    return rate and cmp._line_net(dict(Sum=value, InclVAT="2", VATCode=code, InvDate=day), {code: [rate]})


def _receipts(read, reader, first, start, today, filters):
    """(first day of the part, its goods receipts), the newest part first and only one in memory. A busy company gets a
    shorter time before the change, never a wrong price."""
    end, spent = today, 0
    while end >= first:
        begin = max(start if end >= start else first, end - _PART)
        left = reader.remaining()
        if spent and left - spent < _RESERVE:           # the next part takes about as long as the last one
            return
        rows = read("PUVc", _HEAD, f"{begin.isoformat()}:{end.isoformat()}", _ROWS, filters)
        if rows is None:
            return
        spent = left - reader.remaining()
        yield begin, rows
        del rows
        end = begin - timedelta(days=1)


class _Bought:
    """What was bought of one item from one supplier in one of the two periods."""

    def __init__(self):
        self.quantity, self.value, self.receipts = Decimal(0), Decimal(0), set()

    @property
    def price(self):
        return self.value / self.quantity


def _prices(parts, start, base, item, vat_rates):
    """{(item, supplier): (before, now)}, {the same: (day, number, price) of the last purchase}, supplier names, what is left
    out, and the first day that was read"""
    pairs, last, names, out, covered = defaultdict(lambda: (_Bought(), _Bought())), {}, {}, Counter(), None

    def days():
        nonlocal covered
        for covered, receipts in parts:
            yield from receipts
            del receipts

    for rows in days():
        head = rows[0]
        rows = [r for r in rows if r.get("stp") == "1" and r.get("ovst", "0") in ("", "0") and r.get("ArtCode")
                and (not item or r["ArtCode"].casefold() == item.casefold())]
        if not rows or head.get("Invalid") == "1":
            continue
        rate = _rate(head, base)
        if why := ("unconfirmed" if head.get("OKFlag") != "1" else "supplier" if not head.get("VECode") else "rate" if rate is None else ""):
            out[why] += 1
            continue
        day, supplier = head["TransDate"], head["VECode"]
        names.setdefault(supplier, head.get("VEName", ""))
        for r in rows:
            quantity, price = _value(r, "Quant"), _value(r, "UPrice") * rate
            if quantity <= 0 or price <= 0:
                out["free"] += 1
                continue
            if head.get("InclVAT", "0") not in ("", "0") and (price := _net(price, r.get("VATCode"), day, vat_rates())) is None:
                out["vat"] += 1
                continue
            key = r["ArtCode"].upper(), supplier
            side = pairs[key][day >= start.isoformat()]
            side.quantity += quantity
            side.value += quantity * price
            side.receipts.add(head.get("SerNr"))
            last[key] = max(last.get(key, ("", 0, 0)), (day, int(head.get("SerNr") or 0), price))
    return pairs, last, names, out, covered


def _sale_prices(read, cards, today, vat_rates):
    """{item: base price of one unit without VAT, None without one}. None when nobody knows if the prices have VAT in them."""
    setting = read("AccBlock", "BasePriceInclVAT VATCodeDom")
    if setting is None:
        return None
    setting = (setting or [{}])[0]
    taxed, groups = setting.get("BasePriceInclVAT", "0") not in ("", "0"), {}
    if taxed and any(not c.get("VATCode") and c.get("Group") for c in cards.values()):
        found = read("ITVc", "Code VATCodeDom")
        groups = None if found is None else {r.get("Code"): r.get("VATCodeDom") for r in found}
    prices = {}
    for code, card in cards.items():
        price = _value(card, "UPrice1") / (_value(card, "PriceFactor") or 1)
        if taxed:
            code_vat = card.get("VATCode")
            if not code_vat and not (groups is None and card.get("Group")):       # an unread group can have a rate of its own
                code_vat = (groups or {}).get(card.get("Group")) or setting.get("VATCodeDom")
            price = _net(price, code_vat, today.isoformat(), vat_rates())
        prices[code] = price if price and price > 0 else None
    return prices


def _rounded(price):
    """Two decimals, four for a price under one."""
    return price.quantize(Decimal("0.01") if price >= 1 else Decimal("0.0001"), ROUND_HALF_UP)


def run(reader, spec, language, hr_gate, today):
    from . import comparisons as cmp

    text = partial(_text, language)
    least, days = _percent(spec), _days(spec.get("days", _DAYS))
    supplier, item = (str(spec.get(k, "")).strip() for k in ("supplier", "item"))
    start = today - timedelta(days=days - 1)
    first, title, unread, kept = start - _YEAR, text("name"), [], {}
    names_of = {"PUVc": "cmp.goods.PUVc.plural", "BaseCurBlock": "cmp.month.base", "INVc": "cmp.confirm.check_items"}

    def read(register, fields, span=None, lines="", filters={}, codes=None):        # {}: no filter of the other answers
        rows = _read(reader, register, fields, {}, language, hr_gate, span, lines=lines, filters=filters, codes=codes)
        if rows is None and register != "PUVc":
            unread.append(say(language, names_of.get(register, "cmp.rise.read_" + register)))
        return rows

    def vat_rates():
        if "rates" not in kept:
            kept["rates"] = read("VATCodeBlock", "VATCode IncVatpr ExVatpr ValidFrom ValidUntil")
        return kept["rates"]

    base = next((r["BaseCur1"] for r in read("BaseCurBlock", "BaseCur1") or [] if r.get("BaseCur1")), "")
    parts = _receipts(read, reader, first, start, today, {"filter.VECode": supplier} if supplier else {})
    pairs, last, names, out, covered = _prices(parts, start, base, item, vat_rates)
    if covered is None or covered >= start:
        return title, [], [text("no_table", names=say(language, names_of["PUVc"]))]

    table, fell, new, compared = [], 0, 0, 0
    for key, (before, now) in pairs.items():
        if not now.receipts:
            continue
        if not before.receipts:
            new += 1
            continue
        compared += 1
        percent = (now.price / before.price - 1) * 100
        fell += percent < 0 and -percent >= least
        up = percent > 0 and percent >= least
        if up or item:
            table.append((key, before, now, percent, (now.price - before.price) * now.quantity, up))
    table.sort(key=lambda r: (-r[4], r[0]))

    # The item cards of the listed items only, the dearest rises first.
    codes, cards, unlooked = [*dict.fromkeys(r[0][0] for r in table)], {}, 0
    for at in range(0, len(codes), cmp.EXACT_CARDS):
        if at and reader.remaining() < _RESERVE / 2:
            unlooked = len(codes) - at
            break
        found = read("INVc", "Code Name UPrice1 PriceFactor VATCode Group", codes=set(codes[at:at + cmp.EXACT_CARDS]))
        if found is None:
            break
        cards |= {r.get("Code", "").upper(): r for r in found}
    sales = _sale_prices(read, cards, today, vat_rates) if cards else {}

    def money(value):
        return f"{amount_text(language, value)} {base}".rstrip()

    def number(value, step="0.1"):
        return Decimal(value).quantize(Decimal(step), ROUND_HALF_UP)

    def named(listed):
        return f"{len(listed)} ({', '.join(listed[:_NAMED])}{' …' if len(listed) > _NAMED else ''})" if listed else "0"

    rows, below, thin = [], [], []
    for (code, who), before, now, percent, extra, up in table:
        card, sale, remarks = cards.get(code, {}), (sales or {}).get(code), []
        shown = card.get("Code", code)
        if len(now.receipts) == 1:
            remarks.append(text("one"))
        day, _, price = last[code, who]
        if abs(price / now.price - 1) * 100 >= max(least, _PERCENT):
            remarks.append(text("last", price=decimal_sign(language, str(_rounded(price))), day=_show(day)))
        margins = [sale and number((sale - side.price) / sale * 100) for side in (before, now)]
        if sale and sale < now.price:
            below.append(shown)
            remarks.append(text("below"))
        elif sale and (sale - now.price) / sale * 100 < _THIN:
            thin.append(shown)
            remarks.append(text("thin", n=_THIN))
        unit = now.price - before.price
        rows.append((shown, card.get("Name", ""), f"{names[who]} ({who})" if names[who] else who, float(_rounded(before.price)),
                     float(_rounded(now.price)), float(number(unit, "0.01" if now.price >= 1 else "0.0001")), float(number(percent)),
                     float(now.quantity), len(now.receipts), float(number(extra, "0.01")),
                     *("" if v is None else float(v) for v in (sale and _rounded(sale), *margins)), "; ".join(remarks)))

    since, risen = _show(start.isoformat()), [r for r in table if r[5]]
    limit = decimal_sign(language, f"{least.normalize():f}")
    if not compared:
        notes = [text("nothing", start=since, end=_show(today.isoformat()))]
    elif risen:
        notes = [text("sum", percent=limit, n=len(risen), all=compared, day=since, amount=money(sum(r[4] for r in risen))),
                 text("biggest", names="; ".join(f"{cards.get(code, {}).get('Name') or code} ({code}), +{decimal_sign(language, str(number(percent)))} %, "
                                                 f"{money(extra)}" for (code, _), _, _, percent, extra, _ in risen[:3]))]
    else:
        notes = [text("none", percent=limit, all=compared)]
    if below or thin:
        notes.append(text("low", below=named(below), thin=named(thin), n=_THIN))
    if fell and not item:
        notes.append(text("fell", percent=limit, n=fell))
    if new:
        notes.append(text("new", day=since, n=new))
    if covered > first:
        notes.append(text("cut", day=_show(covered.isoformat())))
    if unread:
        notes.append(say(language, "cmp.deliver.unread", names=", ".join(dict.fromkeys(unread))))
    if unlooked:
        notes.append(text("cards_cut", n=unlooked))
    if sales and (unpriced := sum(v is None for v in sales.values())):
        notes.append(text("no_sale", n=unpriced))
    if out:
        notes.append(text("left_out", items="; ".join(f"{say(language, _OUT.get(key, 'cmp.rise.out.' + key))}: {n}" for key, n in out.most_common())))
    return title, rows, [*notes, text("basis", start=since, end=_show(today.isoformat()), first=_show(covered.isoformat()),
                                      last=_show((start - timedelta(days=1)).isoformat())), text("limits")]


_OUT = {"unconfirmed": "cmp.serial.read_drafts_PUVc"}
