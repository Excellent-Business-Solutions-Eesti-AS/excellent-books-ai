"""Which sales prices must go up after a purchase price rise, and to what?

Design: docs/superpowers/specs/2026-12-25-1.0.89-design.md, part B. A price that keeps its margin grows as much as the purchase
price did, so VAT, price factor and rounding cannot spoil the suggestion. They count only for the margins and for a margin the
person asks for. Exact fractions until the last step: a rounded ratio that is rounded up again would add a cent.
"""
import math
import re
from collections import defaultdict
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from fractions import Fraction
from functools import partial
from types import SimpleNamespace

from . import purchase_rises as rises
from . import reports
from .comparison_texts import decimal_sign, say
from .ledger_check import _value
from .year_check import _show

ID = "MCP/new-sales-prices"
_ITEMS = 200                    # the prices are read item by item, the dearest rise first
_RESERVE = 10                   # seconds
_NAMED = 10
_RECORDS = 50                   # price changes in one plan_record_change call
_CARD = " CalcPrice LastBasePriceChange"
_LIST = "Code InclVAT CurncyCode DepPrice StartDate EndDate VATCode"
_PRICE = "ArtCode PLCode ExVatPrice CustCode DonotRecalculate VATCode"
_OWN = ("margin", "item")

_PRICES = r"((sales?|selling|list|base|retail) )?prices?(?! (list|formula))"
_ASKED = (rf"\b(suggest\w*|propos\w*|recommend\w*|calculat\w*|work out|give me|tell me|need|set|make)\b.*\b(new|higher|right|better) {_PRICES}\b|"
          rf"\b(what|which)\b.*\bnew (sales?|selling) prices?\b|\bwhat should\b.*\b(sales?|selling) prices?\b|\bnew (sales?|selling) prices? (report|answer|suggestion)|"
          rf"\bprices?\b.*\b(go up|rise|raised?|increased?)\b.*\bto (what|how much|which (price|level))\b|"
          rf"\bhow much\b.*\b(raise|increase|put up)\b.*\b(sales?|selling|our|my|the) prices?\b|"
          r"\b(paku\w*|soovita\w*|arvuta\w*|leia|anna|koosta\w*|vaja|tee)\b.*\b(uu(ed|si|s|t|e|te)|kõrgema\w*|õige\w*) (müügi|baas)?hin[dn]\w*|"
          r"\b(mis|milli\w*|kui suur\w*)\b.*\buu(ed|s|e|t|si) müügihin[dn]\w*|\bkui palju\b.*\b(müügi)?hin[dn]\w*\b.*\btõst\w*|\bkui palju\b.*\btõst\w*\b.*\b(müügi)?hin[dn]\w*|"
          r"\b(müügi)?hin[dn]\w*\b.*\btõst\w*\b.*\b(mis tasemeni|millise hinnani|mille?ni|kui kõrgele)\b")
_OTHER = (r"\b(how (do|to|can) (i |we |you |one )?|where|new purchase prices?|new (supplier|vendor|buying) prices?|below cost|under cost|customers?|clients?|"
          r"invoices?|orders?|contracts?|quot\w*|gross[ -]profit|(took|taken|came) (effect|into)|brutokasum\w*|salar\w*|wages|rent|electricity|price lists?|competitor\w*|"
          r"kuidas|kus|omahin\w*|uu(ed|si|e) (ostu|tarnija)\w*|klien\w*|\w*arve(t|te|d|l|lt|st|id)?|\w*tellimus\w*|leping\w*|pakkumi\w*|palk|palga\w*|üür\w*|elekt\w*|hinnakir\w*|konkuren\w*)\b")


def matches(question, keywords):
    question = re.sub(r"\([^)]*\)", " ", question or "")         # an AI lists other answers it thinks of in brackets
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    if not re.search(_ASKED, own) and re.search(rises._ASKED, own):
        return False            # the person asks what went up: the AI's own words must not turn it into another question
    return bool(re.search(_ASKED, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.newprice." + key, **values)


def _label(language, field):
    return _text(language, "spec." + field) if field in _OWN else say(language, "cmp.rise.spec." + field)


def entry(make, rid):
    kinds = dict(margin="string", supplier="string", item="string", days="integer", min_percent="number")
    spec = {key: dict(type=kind, label=" / ".join(_label(lang, key) for lang in ("en", "et"))) for key, kind in kinds.items()}
    return make(rid, "modPL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _ASKED, spec)


def excel_spec(field, value, language):
    return _label(language, field), value


def headings(language, spec):
    return [say(language, "cmp.goods.item"), say(language, "cmp.column.name"), say(language, "cmp.column.price_list"), _text(language, "price"),
            say(language, "cmp.column.includes_vat"), _text(language, "cost_before"), _text(language, "cost_now"), say(language, "cmp.rise.margin_before"),
            say(language, "cmp.rise.margin_now"), _text(language, "new"), _text(language, "after"), say(language, "cmp.lasts.remark")]


def _margin(spec):
    """The margin that every price must have, or None."""
    if "margin" not in spec:
        return None
    value = Decimal(str(spec["margin"]).strip().removesuffix("%").strip().replace(",", "."))
    if not value.is_finite() or not 0 <= value < 100:
        raise ValueError
    return value


def check_spec(spec, language, today):
    try:
        _margin(spec)
    except (ValueError, InvalidOperation):
        raise reports.SpecError(_text(language, "bad_margin")) from None
    rises.check_spec({k: v for k, v in spec.items() if k != "margin"}, language, today)


def rounded_up(price, stored):
    """The next price with as many decimals as Books shows for the price now, and never less than two. As text, for the change."""
    places = max(2, len(str(stored).partition(".")[2]))
    # A rate has 28 digits: what is left after nine more places is no part of the price.
    return f"{Decimal(math.ceil(round(price * 10 ** places, 9))).scaleb(-places):f}"


def _costs(pairs):
    """The purchase price of one item before and now. With several suppliers: the average, each counts by what was bought now."""
    total = sum(Fraction(now.quantity) for _, _, now in pairs)
    before = sum(Fraction(b.value) / Fraction(b.quantity) * Fraction(now.quantity) for _, b, now in pairs) / total
    return before, sum(Fraction(now.value) for _, _, now in pairs) / total, total


def _calculated(row, plist, card):
    """True when the maintenance Calculate Prices writes this price again."""
    group, item = card.get("Group", "").casefold(), row.get("ArtCode", "").casefold()
    return row.get("DonotRecalculate", "0") in ("", "0") and any(
        r.get("Formula") and (r.get("ItemCode", "").casefold() in ("", item, group) or r.get("CodeType") not in ("Item", "Item Group")) for r in plist)


def _found(f, today):
    """(the prices to look at, {why a price is left out: its names}, price lists with other kinds of prices, items not checked,
    formula prices that are below the purchase price now)"""
    from . import comparisons as cmp

    day, prices, out, unchecked, low = today.isoformat(), [], defaultdict(list), [], []
    setting = f.read("AccBlock", "BasePriceInclVAT VATCodeDom")
    lists = f.read("PLDefVc", _LIST, lines="ItemCode Formula CodeType")
    taxed = lambda head, field="InclVAT": head.get(field, "0") not in ("", "0")
    base_taxed = taxed((setting or [{}])[0], "BasePriceInclVAT")
    codes = rises.vat_codes(f.read, f.cards, (setting or [{}])[0]) if base_taxed or any(taxed(rows[0]) for rows in lists or []) else {}
    lists = None if lists is None else {rows[0].get("Code", "").casefold(): rows for rows in lists}
    in_use = lambda head: head.get("StartDate", "") <= day and day <= (head.get("EndDate") or "9999-12-31")
    others = [rows[0]["Code"] for rows in (lists or {}).values() if rows[0].get("DepPrice", "0") not in ("", "0") and in_use(rows[0])]

    bought = defaultdict(list)
    for (code, who), pair in f.pairs.items():
        if all(side.receipts for side in pair):
            bought[code].append((who, *pair))
    for at, code in enumerate(dict.fromkeys(row[0][0] for row in f.table)):
        card = f.cards.get(code)
        if not card or at >= _ITEMS or f.reader.remaining() < _RESERVE:
            unchecked.append((card or {}).get("Code", code))
            continue
        pairs = bought[code]
        before, now, quantity = _costs(pairs)
        item = SimpleNamespace(code=code, card=card, before=before, now=now, quantity=quantity, pairs=pairs)
        if not f.asked and (now <= before or (now / before - 1) * 100 < f.least):
            out["average"].append(card["Code"])
            continue
        if card.get("CalcPrice"):
            out["item_formula"].append(card["Code"])
            continue
        factor = Fraction(_value(card, "PriceFactor")) or 1

        def add(name, stored, with_vat, vat_code, formula=False):
            vat = rises.vat_factor(vat_code, day, f.vat_rates()) if with_vat else 1
            if vat is None:
                out["vat"].append(name or card["Code"])
                return
            one = Fraction(Decimal(stored)) / vat / factor
            if formula:
                if one < now:
                    low.append(f"{card['Code']} / {name}")
                return
            prices.append(SimpleNamespace(item=item, list=name, stored=stored, taxed=with_vat, one=one, back=vat * factor))

        if setting is not None:
            if _value(card, "UPrice1") > 0:
                add("", card["UPrice1"], base_taxed, codes.get(code))
            else:
                out["no_base"].append(card["Code"])
        if lists is None:
            continue
        rows = None if cmp._ODD_CODE.search(card["Code"]) else f.read("PLVc", _PRICE, f"{card['Code']}:{card['Code']}")
        if rows is None:
            unchecked.append(card["Code"])
            continue
        for row in rows:
            if row.get("ArtCode", "").upper() != code:
                continue
            plist, name = lists.get(row.get("PLCode", "").casefold()), row.get("PLCode", "")
            head = plist[0] if plist else {}
            if head.get("DepPrice", "0") not in ("", "0") and in_use(head):
                continue                                # named as a list
            why = ("unknown" if not plist else "ended" if not in_use(head) else "customer" if row.get("CustCode") else "formula" if _calculated(row, plist, card)
                   else "currency" if head.get("CurncyCode", "") not in ("", f.base) else "empty" if _value(row, "ExVatPrice") <= 0 else "")
            if why:
                out[why].append(name)
            if not why or why == "formula" and _value(row, "ExVatPrice") > 0 and head.get("CurncyCode", "") in ("", f.base):
                add(name, row["ExVatPrice"], taxed(head), row.get("VATCode") or head.get("VATCode") or codes.get(code), bool(why))
    return prices, out, others, unchecked, low


def run(reader, spec, language, hr_gate, today):
    text, title, margin = partial(_text, language), _text(language, "name"), _margin(spec)
    f = rises.compared(reader, spec, language, hr_gate, today, _CARD)
    if f is None:
        return title, [], [say(language, "cmp.rise.no_table", names=say(language, rises._NAMES["PUVc"]))]
    f.reader, f.asked = reader, margin is not None and bool(str(spec.get("item", "")).strip())      # one item and a margin: no rise is needed
    if not f.asked:
        f.table = [row for row in f.table if row[5]]
    percent = decimal_sign(language, f"{f.least.normalize():f}")
    ending = [*rises.doubts(f, language), *rises.basis(f, language)]
    if not f.table:
        first = say(language, "cmp.rise.none", percent=percent, all=f.both) if f.both else rises.nothing(f, language)
        return title, [], [first, *ending]
    prices, out, others, unchecked, low = _found(f, today)

    def number(value):
        return Decimal(value.numerator) / Decimal(value.denominator)

    def share(price, cost):
        return float(number((price - cost) / price * 100).quantize(Decimal("0.1"), ROUND_HALF_UP))

    good, listed = 0, []
    for p in prices:
        item, new, remarks = p.item, None, []
        # A price on a price list has no date of its own. A new base price in the period says that somebody has already looked at
        # the prices of this item, also through this answer: without this the next run would raise them once more.
        changed = item.card.get("LastBasePriceChange", "")
        if margin is not None:
            new = rounded_up(item.now / (1 - Fraction(margin) / 100) * p.back, p.stored)
        elif p.one < item.before:
            remarks.append(text("below"))
        elif changed >= f.start.isoformat():            # the margin before the rise was that of another price
            remarks.append(text("changed", day=_show(changed)))
        else:
            new = rounded_up(Fraction(Decimal(p.stored)) * item.now / item.before, p.stored)
        if new is not None and Decimal(new) <= Decimal(p.stored):
            good += 1
            continue
        if len(item.pairs) > 1:
            remarks.append(text("suppliers", n=len(item.pairs)))
        if len(set().union(*(now.receipts for _, _, now in item.pairs))) == 1:
            remarks.append(say(language, "cmp.rise.one"))
        day, _, last = max(f.last[item.code, who] for who, _, _ in item.pairs)
        item.over = last <= item.before < item.now
        if item.over:
            remarks.append(text("cheaper", price=decimal_sign(language, str(rises._rounded(last))), day=_show(day)))
        elif abs(Fraction(last) / item.now - 1) * 100 >= max(f.least, rises._PERCENT):
            remarks.append(rises.last_price(language, day, last))
        after = "" if new is None else share(Fraction(Decimal(new)) / p.back, item.now)
        effect = 0 if new is None else (Fraction(Decimal(new)) / p.back - p.one) * item.quantity
        listed.append((p, new, (new is None, -effect, item.code, p.list), (
            item.card["Code"], item.card.get("Name", ""), p.list or text("base"), float(p.stored), say(language, "cmp.yes" if p.taxed else "cmp.no"),
            *(float(rises._rounded(number(cost))) for cost in (item.before, item.now)),
            share(p.one, item.before), share(p.one, item.now), "" if new is None else float(new), after, "; ".join(remarks))))
    listed.sort(key=lambda row: row[2])
    ready = [(p, new) for p, new, _, _ in listed if new is not None]

    def named(names):
        names = [*dict.fromkeys(names)]
        return ", ".join(names[:_NAMED]) + (" …" if len(names) > _NAMED else "")

    risen, shown = len({row[0][0] for row in f.table if row[5]}), "" if margin is None else decimal_sign(language, f"{margin.normalize():f}")
    notes = [text("sum", percent=percent, items=risen, n=len(ready))]
    if ready:
        notes.append(text("keep") if margin is None else text("rule_margin", margin=shown))
        if margin is None:
            notes.append(text("again"))
    if len(listed) > len(ready):
        notes.append(text("no_margin", n=len(listed) - len(ready)))
    if good:
        notes.append(text("good", margin=shown, n=good))
    if out:
        notes.append(text("left_out", items="; ".join(f"{say(language, 'cmp.rise.out.vat') if why == 'vat' else text('out.' + why)}: {len(names)} ({named(names)})"
                                                      for why, names in out.items())))
    if "formula" in out:
        notes.append(text("formula"))
    if low:
        notes.append(text("formula_low", names=named(low)))
    if others:
        notes.append(text("others", names=named(others)))
    if unchecked:
        notes.append(text("unchecked", n=len(unchecked), names=named(unchecked)))
    reader.price_changes = _calls(ready, language, margin is None and _show(f.start.isoformat()))
    return title, [row for _, _, _, row in listed], [*notes, *rises.doubts(f, language), *rises.basis(f, language), text("limits")]


def _calls(ready, language, since):
    """One plan_record_change call for the base prices and one for the prices on price lists. The person approves each of them once."""
    if not ready:
        return None
    found, by_hand, doubtful = {"INVc": [], "PLVc": []}, [], {}
    for p, new in ready:
        code = p.item.card["Code"]
        if p.item.over:
            doubtful[code] = None
            continue
        if "/" in code + p.list:                        # no address of its own in Books
            by_hand.append(f"{code} ({p.list})" if p.list else code)
        elif p.list:
            found["PLVc"].append(dict(record_id=f"{p.list}/{code}", fields={"ExVatPrice": new}))
        else:
            found["INVc"].append(dict(record_id=code, fields={"UPrice1": new}))
    calls = [dict(register=register, **({"records": records[:_RECORDS]} if len(records) > 1 else records[0]), language=language)
             for register, records in found.items() if records]
    why = ("Suggestions, the person decides. Show them with their remarks first. Make a plan_record_change call only when the person wants these prices. "
           "One approval covers one call. For fewer prices leave out records.")
    if doubtful:
        why += (f" These items are not in the calls, because their last purchase was not dearer than before: {', '.join(doubtful)}. "
                "Ask the person about them, and add their prices only when the person wants them.")
    if since and found["PLVc"]:
        why += (f" Books keeps no date for a price on a price list. Before the PLVc call ask the person whether these price list prices were raised already "
                f"after {since}. If so, do not make that call.")
    if len(calls) > 1:
        why += " The base prices and the prices on price lists are separate calls: make the second one after the first is finished."
    if more := [r["record_id"] for records in found.values() for r in records[_RECORDS:]]:
        why += (f" A call takes {_RECORDS} prices. For the rest make a call from the rows of this table: {', '.join(more)}.")
    if by_hand:
        why += f" These prices can be changed only in Excellent Books: {', '.join(by_hand)}."
    if calls:
        why += " Do not run this answer again after the change to raise more prices: it would raise the new prices once more."
    return dict(why=why, calls=calls)
