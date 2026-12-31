"""Compare confirmed goods receipts with purchase invoice rows, in base currency without VAT."""
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from functools import partial

from . import reports, stock_answers, stock_ledger
from .comparison_texts import amount_text, decimal_sign, plural, say
from .ledger_check import _ZERO, _base, _printed, _value
from .year_check import _read, _show, _valid

ID = "MCP/receipts-against-invoices"
MODULE = "modPL"
PREFIX = "cmp.recinv."
_FIELDS = ("supplier", "receipt", "order", "date", "since", "account")
_LOOKBACK = timedelta(days=90)

_EXTRA = "ShipCost CustomsCost Cost1 Cost2 Cost3 Cost4 Cost5 ExtraCost"
RECEIPT = ("TransDate SerNr VECode VEName PONr OKFlag Invalid EXCVEInvoiceNr SumCostPrice "
           "InclVAT VATVal CurncyCode FrRate ToRateB1 " + _EXTRA)
RECEIPT_ROWS = "ArtCode Quant UPrice CostPrice CredAcc PONr OrdRow ovst"
INVOICE = "TransDate SerNr VECode VEName InvoiceNr InvType OKFlag Invalid POSerNr CredInv CurncyCode FrRate ToRateB1"
INVOICE_ROWS = "stp AccNumber Sum qty Item PONr PUNr PURow OrdRow ovst"
RETURN = "TransDate SerNr VECode OKFlag Invalid PUNr PONr SumCostPrice"
RETURN_ROWS = "ArtCode Quant PUNr PURow"


@dataclass
class Pair:
    receipts: list[str]
    orders: list[str]
    supplier: str
    name: str
    day: str
    received: Decimal
    returned: Decimal
    invoices: list[str]
    invoiced: Decimal
    how: str
    quantity: tuple | None
    draft: list[str]
    probably: str
    draft_count: int = 0
    extra: Decimal = _ZERO
    charges: tuple = ()       # signed amounts by invoice, target and account
    has_credit: bool = False
    extras: tuple = ()        # one amount per receipt when a single order joins several
    split_prices: dict = field(default_factory=dict)  # goods by account for receipts with shared extra costs
    earlier: Counter = field(default_factory=Counter)  # goods by account already in the opening balance
    earlier_bills: set[str] = field(default_factory=set)
    returns: tuple = ()       # receipt, return number, receipt account and value

    @property
    def left(self):
        return self.received - self.returned - self.invoiced


def kind(pair) -> str:
    if pair.has_credit and abs(pair.left) <= stock_ledger._ROUNDING:
        return "equal"
    if pair.left and (not pair.invoices or not pair.invoiced and any(v < 0 for _, _, v in pair.charges)):
        return "waiting"
    if pair.quantity:
        received, invoiced = pair.quantity
        if received != invoiced:
            return "part" if received > invoiced else "more"
    if abs(pair.left) <= stock_ledger._ROUNDING:
        return "equal"
    return "price" if pair.quantity else "amount"


def _waiting(state, pair):
    return state == "waiting" or state == "part" and pair.left > 0


def _cents(amount):
    return amount.quantize(Decimal("0.01"), ROUND_HALF_UP)


def _in_base(amount, row):
    # Books can name the base currency without giving rates.
    currency = "" if row.get("FrRate") or row.get("ToRateB1") else row.get("CurncyCode", "")
    amount = _base(amount, row, currency)
    if amount is None:
        raise InvalidOperation
    return _cents(amount)


def goods_value(receipt, rows) -> tuple[Decimal, Decimal]:
    """Some receipts already exclude freight and other costs. UPrice is the supplier's price before these costs."""
    total = _cents(_value(receipt, "SumCostPrice"))
    extra = _cents(sum(_value(receipt, key) for key in _EXTRA.split()))
    if extra:
        price = sum((_value(r, "Quant") * _value(r, "UPrice") for r in rows), _ZERO)
        if _value(receipt, "InclVAT"):
            price -= _value(receipt, "VATVal")
        if abs(total - _in_base(price, receipt)) > Decimal("0.05"):
            total -= extra
    return total, extra


def _link(row, field):
    value = row.get(field, "")
    return "" if value in ("0", "-1") else value


def _active(rows):
    return [r for r in rows if r.get("ovst", "0") in ("", "0")]


def _probably(found, loose, linked):
    """Look at whole invoices. A suggestion must be unique in both directions."""
    amounts, candidates = Counter(), defaultdict(list)
    for r in loose:
        if r["cause"] != "extra" and r["invoice"] not in linked:
            amounts[r["supplier"].casefold(), r["invoice"], r["day"]] += r["amount"]
    for (supplier, number, day), amount in amounts.items():
        candidates[supplier, amount].append((number, date.fromisoformat(day)))
    possible, counts = [], Counter()
    for p in found:
        if kind(p) == "waiting" and p.supplier:
            day = date.fromisoformat(p.day)
            numbers = [n for n, d in candidates[p.supplier.casefold(), p.left] if abs((d - day).days) <= 60]
            counts.update(numbers)
            if len(numbers) == 1:
                possible.append((p, numbers[0]))
    for p, number in possible:
        if counts[number] == 1:
            p.probably = number


def pairs(receipts, invoices, returns, day, accounts, *, since="", older_bills=None) -> tuple[list[Pair], list[dict], int]:
    """Each document is a group of rows from year_check._read. Count its header amount only once."""
    def current(head):
        return head.get("Invalid", "0") in ("", "0") and "" < head.get("TransDate", "") <= str(day)

    def number(head, field):
        return head.get("VECode", "").casefold(), head.get(field, "").strip().casefold()

    goods, orders, numbers, excluded = {}, defaultdict(list), defaultdict(list), {}
    positions = {}
    for rows in receipts:
        h, n = rows[0], rows[0]["SerNr"]
        positions[n] = {str(i): r for i, r in enumerate(rows)}
        rows = _active(rows)
        if not rows or not current(h) or h.get("OKFlag") != "1":
            excluded[n] = h.get("TransDate", "")
            continue
        goods[n] = rows
        if not h.get("VECode"):
            continue
        for order in dict.fromkeys(_link(r, "PONr") for r in rows):
            if order:
                orders[order].append(n)
        key = number(h, "EXCVEInvoiceNr")
        if all(key):
            numbers[key].append(n)

    returned, back = defaultdict(list), Counter()
    for rows in returns:
        h = rows[0]
        if current(h) and h.get("OKFlag") == "1":
            total = _cents(_value(h, "SumCostPrice"))
            costs, quantities = Counter(), Counter()
            priced = True
            for r in rows:
                n, qty = r.get("PUNr"), _value(r, "Quant")
                back[n] += qty
                row = positions[n].get(r.get("PURow", "0"), goods[n][0]) if n in goods else {}
                key = n, row.get("CredAcc")
                price = _value(row, "CostPrice")
                priced = priced and bool(price)
                costs[key] += qty * price
                quantities[key] += qty
            # Use one basis for the whole return. Carry rounding into the next share.
            shares = costs if priced else quantities
            weight = sum(shares.values())
            for (n, code), cost in shares.items():
                value = _cents(total * cost / weight) if weight else total
                returned[n].append((n, h["SerNr"], code, value))
                total -= value
                weight -= cost

    matched, drafts, groups = defaultdict(list), defaultdict(list), {n: [n] for n in goods}
    loose, older = [], older_bills if older_bills is not None else set()
    by_bill, loose_bills, outside = defaultdict(dict), {}, set()
    for rows in sorted(invoices, key=lambda g: g[0].get("InvType") == "3"):
        h = rows[0]
        if not current(h):
            continue
        bill, confirmed, sign = h["SerNr"], h.get("OKFlag") == "1", -1 if h.get("InvType") == "3" else 1
        lines = [r for r in _active(rows) if r.get("stp") == "1"]
        # When a row names its receipt, the rows without a link and an item are costs.
        unmatched = Counter()
        if any(_link(r, "PUNr") or _link(r, "PONr") for r in lines):
            costs = [r for r in lines if not (_link(r, "PUNr") or _link(r, "PONr") or r.get("Item"))]
            lines = [r for r in lines if r not in costs]
            for r in costs:
                if confirmed and r.get("AccNumber") in accounts:
                    unmatched["extra", "", "", r["AccNumber"], ""] += _value(r, "Sum")
        control = any(r.get("AccNumber") in accounts for r in lines)
        same = numbers.get(number(h, "InvoiceNr"))
        for r in lines:
            order = _link(r, "PONr") or _link(h, "POSerNr")
            account, receipt = r.get("AccNumber"), _link(r, "PUNr")
            credited = _link(h, "CredInv") if sign < 0 and not receipt and not _link(r, "PONr") else ""
            if receipt in goods:
                how, targets = "receipt", [receipt]
            elif not receipt and order in orders:
                how, targets = "order", orders[order]
            elif credited in by_bill:
                targets = list(by_bill[credited])
                how = next(iter(by_bill[credited].values()))
            elif (receipt and receipt not in excluded) or credited in outside:
                if confirmed:
                    outside.add(bill)
                    if h["TransDate"] >= since:
                        older.add(bill)
                continue
            elif not receipt and same is not None and credited not in loose_bills and (not control or account in accounts):
                how, targets = "number", same
            else:
                if confirmed and (account in accounts or credited in loose_bills or excluded.get(receipt, "") > str(day)):
                    order = loose_bills.get(credited, order)
                    loose_bills.setdefault(bill, order)
                    unmatched["not_received", receipt, order, account, credited] += _value(r, "Sum")
                continue
            if not confirmed:
                for n in targets:
                    drafts[n].append(bill)
                continue
            # An order or a credited invoice can join several receipts.
            if len(targets) > 1 and any(groups[n] is not groups[targets[0]] for n in targets):
                group = list(dict.fromkeys(i for n in targets for i in groups[n]))
                for n in group:
                    groups[n] = group
            by_bill[bill].update(dict.fromkeys(targets, how))
            matched[targets[0]].append((how, r, sign))
        for (cause, _, order, account, credited), value in unmatched.items():
            loose.append(dict(cause=cause, invoice=bill, order=order, credited=credited,
                              supplier=h.get("VECode", ""), name=h.get("VEName", ""),
                              day=h["TransDate"], account=account, amount=sign * _in_base(value, h)))

    def pair(group):
        heads = [goods[i][0] for i in group]
        h = heads[0]
        values = [goods_value(goods[i][0], goods[i]) for i in group]
        split_prices, earlier = {}, Counter()
        for i, (value, extra) in zip(group, values):
            previous = goods[i][0]["TransDate"] < since
            if (extra or previous) and len({r.get("CredAcc") for r in goods[i]}) > 1:
                prices = Counter()
                for r in goods[i]:
                    prices[r.get("CredAcc")] += _value(r, "Quant") * _value(r, "UPrice" if extra else "CostPrice")
                prices = {code: _in_base(v, goods[i][0]) if extra else _cents(v) for code, v in prices.items()}
                split_prices[i] = prices if sum(prices.values()) == value else {}
            if previous:
                earlier.update(split_prices.get(i, {goods[i][0].get("CredAcc"): value}))
        rows = [r for i in group for r in goods[i]]
        lines = [line for i in group for line in matched[i]]
        hows = {how for how, _, _ in lines}
        if len(group) > 1 and len(hows) > 1:
            hows.discard("receipt")
        how = next((k for k in ("receipt", "order", "number") if k in hows), "")
        quantity = None
        counted = [r for _, r, _ in lines if r.get("Item") or r.get("Sum")]      # a row with text only is no goods
        if counted and all(r.get("Item") and r.get("qty") for r in counted):
            quantity = (sum(_value(r, "Quant") for r in rows) - sum(back[i] for i in group),
                        sum(sign * _value(r, "qty") for _, r, sign in lines))
        amounts, headers = Counter(), {}
        for i in group:
            for _, r, sign in matched[i]:
                headers[r["SerNr"]] = r
                amounts[i, r["SerNr"], r.get("AccNumber")] += sign * _value(r, "Sum")
        charges = tuple((n, account, _in_base(v, headers[n])) for (_, n, account), v in amounts.items())
        returns = tuple(item for i in group for item in returned[i])
        return Pair(receipts=group, orders=list(dict.fromkeys(o for r in rows if (o := _link(r, "PONr")))),
                    supplier=h.get("VECode", ""), name=h.get("VEName", ""), day=min(r["TransDate"] for r in heads),
                    received=sum(v for v, _ in values), extra=sum(e for _, e in values),
                    returned=sum((v for _, _, _, v in returns), _ZERO), returns=returns,
                    invoices=list(dict.fromkeys(r["SerNr"] for _, r, _ in lines)),
                    invoiced=sum((v for _, _, v in charges), _ZERO), charges=charges, extras=tuple(e for _, e in values),
                    has_credit=any(sign < 0 for _, _, sign in lines),
                    how=how, quantity=quantity, split_prices=split_prices, earlier=earlier,
                    earlier_bills={n for n, head in headers.items() if head["TransDate"] < since},
                    draft_count=sum(bool(drafts[i]) for i in group),
                    draft=list(dict.fromkeys(b for i in group for b in drafts[i])), probably="")

    found = []
    for n, group in groups.items():
        if n != group[0]:
            continue
        if all(goods[i][0]["TransDate"] < since for i in group):
            older.update(r["SerNr"] for i in group for _, r, _ in matched[i] if r["TransDate"] >= since)
        else:
            found.append(pair(group))
    _probably(found, loose, by_bill.keys() | older)
    return found, loose, len(older)


def _text(language, key, **values):
    return say(language, PREFIX + key, **values)


_ACCOUNT = (r"\b(grni|goods receipts? control account|purchase accruals? account|ostojen jaksotustili|"
            r"piegādātāju starpkonts|pirkimų kontrolinė sąskaita|periodiseringskonto (for innkjøp|för inköp))\b|"
            r"^(?=.*\b(account|konto\w*) 9000\b)(?=.*\b(why|zero|miks|null\w*)\b)")
_OTHER = (r"\b(goods receipt[ /-]+purchase invoice comparison|goods-receipt-purchase-invoice-comparison|"
          r"(employee|bank) receipts?|"
          r"sales|customers?|expenses?|cash|deliver(ed|ies|y)|e-?invoices?|invoice numbers?|payments?|confirm\w*|unconfirmed|how (do|to|can)|"
          r"(panga|kassa) vahekonto\w*|müügi\w*|lähet\w*|laekumi\w*|e-arve\w*|kinnita\w*|kuidas)\b")
_RECEIVED = (r"\b((goods|stock) receipts?|goods (we )?((haven't|have not|not) (yet )?)?received|what we received|what did we receive|"
             r"laosissetulek\w*|kauba sissetulek\w*|kätte (sai\w*|saadud)|vastu võ(e|t)\w*|"
             r"saadud (kaup|kauba)\w*|(kaupa|kaupu) (pole|ei ole)( veel)?( laos)?(?=[?.!]*$)|"
             r"(kaup|kaubad?|kaupa|kaupu)\b.*\b(käes|kätte|saadud|saabunud|kohal|tuli|puudu\w*))\b")
_INVOICE = r"\b(invoices?|invoiced|un-?invoiced|bills?|billed|unbilled|(ostu)?arve\w*)\b"
_COMPARE = (r"\b(received?|receipts?)\W+((and|but) )?(not (yet )?(invoiced|billed)|"
            r"(without|no|not got|not received) (an? )?(purchase |supplier )?(invoice|bill))\b|"
            r"\binvoiced\W+((and|but) )?not (yet )?received\b|\bun-?invoiced (goods )?receipts?\b|"
            r"\b(supplier|vendor) invoiced? (us )?(another|a different|the wrong) (price|quantity)\b|"
            r"\b(tarnija|hankija) arvel\b.*\b(teine|erinev|vale) (hind|kogus)\b|\b(three|3)[- ]way match\w*|"
            r"\bkauba kohta\b.*\b(tarnija|hankija)\b")


def matches(question, keywords):
    own = (question or keywords or "").strip().casefold().replace("’", "'")
    if own == ID.casefold() or any(own == _text(lang, "name").casefold() for lang in ("en", "et")):
        return True
    if re.search(_OTHER, own) or stock_ledger.matches(own, ""):
        return False
    for text in (own, (keywords or "").casefold().replace("’", "'")):
        if re.search(_ACCOUNT, text):
            return True
        if re.search(r"\b(vahe|kontroll)konto\w*", text) and re.search(r"\b(lao|laosisset\w*|ostuarve\w*|9000)\b", text):
            return True
        if not re.search(_INVOICE, text):
            continue
        if re.search(_COMPARE, text) or re.search(_RECEIVED, text):
            return True
        if re.search(r"\breceipts?\b", text) and re.search(r"\b((purchase|supplier|vendor) invoices?|prices?|quantit(y|ies))\b", text):
            return True
    return False


def entry(make, rid):
    spec = {k: dict(type="date" if k in ("date", "since") else "boolean" if k == "account" else "string",
                    label=" / ".join(_text(lang, "spec." + k) for lang in ("en", "et"))) for k in _FIELDS}
    en, et = (_text(lang, "name") for lang in ("en", "et"))
    return make(rid, MODULE, en, et, en, et, "^" + re.escape(rid.casefold()) + "$", spec)


def _explain_account(value):
    return str(value).strip().lower() not in ("no", "false", "0", "off")


def excel_spec(field, value, language):
    return _text(language, "spec." + field), _explain_account(value) if field == "account" else value


def headings(language, spec):
    return [_text(language, k) for k in "supplier company receipt order date received invoice invoiced difference what days".split()]


def check_spec(spec, language, today):
    day = spec.get("date", today.isoformat())
    since = spec.get("since", day)
    if not (_valid(day) and _valid(since) and "0002-01-01" <= since <= day <= today.isoformat()):
        raise reports.SpecError(_text(language, "bad_dates"))
    for key in ("receipt", "order"):
        if key in spec and not re.fullmatch("[1-9][0-9]*", str(spec[key]).strip()):
            raise reports.SpecError(_text(language, "bad_number", field=key))
    if "supplier" in spec and (not isinstance(spec["supplier"], str) or not spec["supplier"].strip()):
        raise reports.SpecError(_text(language, "bad_supplier"))


def _documents(read, since, day, supplier, today):
    """Keep only complete spans of all three registers. Invoice windows include the look-back period."""
    receipts, invoices, returns = [], [], []
    failed = ""

    def part(reg, fields, lines, start, end, *, required=True):
        nonlocal failed
        span = f"{start}:{end}"
        if supplier:
            fields = "VECode " + fields.replace(" VECode", "")
            got = read(reg, fields, period=f"{supplier}:{supplier}", lines=lines, filters={"filter.TransDate": span})
        else:
            got = read(reg, fields, period=span, lines=lines)
        if got is None:
            if required:
                failed = reg
            return
        if not lines:
            got = [[r] for r in got]
        return got if not supplier else [g for g in got if g[0].get("VECode") == supplier]

    def side(name, span):
        start, end = map(date.fromisoformat, span.split(":"))
        end = min(end, day)       # _collect also looks ahead for stock postings
        if name == "entries":
            return part("PUVc", RECEIPT, RECEIPT_ROWS, start, end)
        bills = part("VIVc", INVOICE, INVOICE_ROWS, start - _LOOKBACK, end if end == day else end - _LOOKBACK)
        if bills is None:
            return
        back = part("RetPUVc", RETURN, RETURN_ROWS, start, end)
        if back is not None:
            returns.extend(back)
            return bills

    def keep(goods, bills):
        receipts.extend(goods)
        invoices.extend(bills)

    covered, _ = stock_ledger._collect(side, since, day, keep)
    lookback_failed = False
    if covered:
        start, end = covered - _LOOKBACK, covered - timedelta(days=1)
        goods = part("PUVc", RECEIPT, RECEIPT_ROWS, start, end, required=False)
        back = part("RetPUVc", RETURN, RETURN_ROWS, start, end, required=False)
        lookback_failed = goods is None or back is None
        if not lookback_failed:
            receipts.extend(goods)
            returns.extend(back)
        if day < today:
            receipts.extend(part("PUVc", "TransDate SerNr", "", day + timedelta(days=1),
                                 min(day + timedelta(days=60), today), required=False) or [])
    return receipts, invoices, returns, covered, failed, lookback_failed


def _answer(found, loose, bills, older, day, spec, dates, language, no_accounts):
    text, money = partial(_text, language), partial(amount_text, language)
    specific = "receipt" in spec or "order" in spec
    opening = [p for p in found if not p.supplier]
    found = [p for p in found if p.supplier]
    waiting, different, missing = [], defaultdict(list), defaultdict(list)
    rows, notes = [], []
    for r in loose:
        number = r["credited"] if r["credited"] in missing else r["invoice"]
        missing[number].append(r)
    missing = {n: lines for n, lines in missing.items()
               if all(r["invoice"] == n for r in lines) or sum(r["amount"] for r in lines)}
    grouped = (not specific and len(found) >= 5 and len(missing) >= 5 and not older
               and not any(p.how or p.draft for p in found))

    def count(group):
        return plural(language, PREFIX + "receipts", sum(len(p.receipts) for p in group))

    def age(when):
        return (day - date.fromisoformat(when)).days

    def row(group, code, name, goods, orders, when, received, invoices, invoiced, what):
        rows.append((group, (code, name, goods, orders, when, _printed(received), invoices, _printed(invoiced),
                             _printed(received - invoiced), what, age(when) if when else "")))

    total = sum(len(p.receipts) for p in found)
    linked = sum(len(p.receipts) for p in found if p.invoices)
    if not grouped and (total and not linked and missing or total >= 20 and linked * 10 < total):
        notes.append(text("few_links", n=linked, total=total))
    if grouped:
        notes.append(text("unlinked"))
        received, invoiced, names = Counter(), Counter(), {}
        for p in found:
            names[p.supplier] = p.name
            received[p.supplier] += p.received - p.returned
        for r in loose:
            names.setdefault(r["supplier"], r["name"])
            invoiced[r["supplier"]] += r["amount"]
        for code in sorted(names):
            row(0, code, names[code], "", "", "", received[code], "", invoiced[code], text("by_supplier"))
        notes.append(text("combined", received=money(sum(received.values())), invoiced=money(sum(invoiced.values()))))
    else:
        if no_accounts:
            notes.append(text("no_accounts"))
        for p in found:
            state = kind(p)
            if state == "equal":
                if not specific:
                    continue
            elif _waiting(state, p):
                waiting.append(p)
            else:
                direction = "higher" if p.left < 0 else "lower" if p.left > 0 else "same"
                different["amount" if state == "part" else state, direction].append(p)
            qty = decimal_sign(language, stock_answers._number(abs(p.quantity[0] - p.quantity[1]))) if p.quantity else ""
            row(0 if _waiting(state, p) else 2, p.supplier, p.name, ", ".join(p.receipts), ", ".join(p.orders),
                p.day, p.received - p.returned, ", ".join(p.invoices), p.invoiced, text(state, qty=qty))
        for number, lines in missing.items():
            r = lines[0]
            orders = ", ".join(dict.fromkeys(x["order"] for x in lines if x["order"]))
            row(1, r["supplier"], r["name"], "", orders, r["day"], _ZERO, number, sum(x["amount"] for x in lines), text("missing"))
        rows.sort(key=lambda item: (item[0], item[1][4]))
        if not (waiting or missing or different or opening or no_accounts):
            notes.append(text("nothing") if found or loose or not specific else text("not_found"))
        if waiting:
            notes.append(text("goods_total", day=_show(day.isoformat()), goods=count(waiting), waiting=money(sum(p.left for p in waiting)),
                              old=sum(age(dates[n]) > 30 for p in waiting for n in p.receipts)))
        if missing:
            notes.append(text("missing_total", bills=plural(language, PREFIX + "invoices", len(missing)),
                              missing=money(sum(r["amount"] for r in loose))))
        for (state, direction), group in different.items():
            notes.append(text("changed", reason=text("reason." + state), goods=count(group),
                              effect=text(direction, amount=money(abs(sum(p.left for p in group))))))
        if len(waiting) > 20 and "supplier" not in spec:
            amounts, names = Counter(), {}
            for p in waiting:
                amounts[p.supplier] += p.left
                names[p.supplier] = p.name
            notes.append(text("most", list="; ".join(f"{names[code]} ({code}) {money(v)}" for code, v in amounts.most_common(5))))

    if opening:
        notes.append(text("no_supplier", goods=count(opening), amount=money(sum(p.received for p in opening))))
        if "receipt" in spec:
            for p in opening:
                row(0, "", p.name, ", ".join(p.receipts), ", ".join(p.orders), p.day, p.received, "", _ZERO, "")
    used = {n for p in found for n in p.invoices} | {r["invoice"] for r in loose}
    credits = [g[0]["SerNr"] for g in bills if g[0].get("InvType") == "3" and g[0]["SerNr"] in used]
    if credits:
        notes.append(text("credits", numbers=", ".join(credits)))
    if returned := sum(p.returned for p in found):
        notes.append(text("returns", amount=money(returned)))
    drafts = [p for p in found if p.draft and kind(p) != "equal"]
    n = sum(p.draft_count for p in drafts)
    if n > 5:
        numbers = list(dict.fromkeys(b for p in drafts for b in p.draft))
        notes.append(text("many_drafts", n=n, invoices=", ".join(numbers[:5])))
    else:
        for p in drafts:
            notes.append(text("draft", receipts=", ".join(p.receipts), invoices=", ".join(p.draft)))
    probable = [p for p in found if p.probably]
    if len(probable) > 5:
        examples = [f"{' + '.join(p.receipts)} - {p.probably}" for p in probable[:5]]
        notes.append(text("many_probable", n=sum(len(p.receipts) for p in probable), pairs=", ".join(examples)))
    elif not grouped:
        for p in probable:
            notes.append(text("probably", receipts=", ".join(p.receipts), invoices=p.probably))
    if older:
        notes.append(text("older", n=older))
    return [r for _, r in rows], notes


def account_lines(pairs, loose, entries, accounts, balances, since, day, *, older=(), manual=(), other=None,
                  selected=False, shared=(), absent=None, elsewhere=None) -> list[tuple[str, Decimal]]:
    """Credit is positive. balances are the debit-positive opening balances from the balance sheet."""
    posted, causes = Counter(), Counter()
    for group in entries:
        h = group[0]
        if not str(since) <= h.get("TransDate", "") <= str(day):
            continue
        key = h.get("IntYc", ""), h.get("Number", "")
        for r in group:
            if r.get("AccNumber") in accounts and r.get("stp", "1") == "1" and r.get("ovst", "0") in ("", "0"):
                posted[key] += _value(r, "CredVal") - _value(r, "DebVal")
    causes["before"] = -sum(((balances or {}).get(a, _ZERO) for a in accounts), _ZERO)

    # Split an invoice across its receipts once. Any variance transfer stays in the net posting.
    allocated = Counter()
    for p in pairs:
        received = sum((p.earlier[a] for a in accounts), _ZERO)
        causes["older"] -= received
        extra, cause = _ZERO, "waiting" if received else "one_side"
        returned = _ZERO
        for n, number, account, value in p.returns:
            key = "237", number
            if key in shared:
                if key in posted and account in accounts:
                    causes["returned"] -= value
            else:
                causes["returned"] += posted.pop(key, _ZERO)
            if account in accounts and (("205", n) in posted or account in p.earlier):
                returned += value
        for n, cost in zip(p.receipts, p.extras or (p.extra,)):
            if ("205", n) not in posted:
                continue
            if absent is not None:
                absent.discard(n)
            if cause == "one_side":
                cause = "waiting"
            amount = posted.pop(("205", n))
            received += amount
            if n in p.split_prices:
                # Only the difference between this posting and its goods belongs to this account.
                prices = p.split_prices[n]
                codes = prices.keys() & accounts
                share = amount - sum(prices[a] for a in codes)
                if not codes or not min(0, cost) <= share <= max(0, cost):
                    cause = "combined_costs"
                    continue
                cost = share
            extra += cost
        if not p.supplier:
            causes["no_supplier"] += received
            continue
        causes["extra"] += extra
        causes["returned"] += returned
        received -= returned
        invoiced = _ZERO
        outside = Counter()
        here = {n for n, account, _ in p.charges if account in accounts}
        for n, account, value in p.charges:
            if n not in here:
                outside[n, account] += value
            elif account in accounts:
                if n in p.earlier_bills:
                    causes["older"] += value
                elif ("203", n) in posted:
                    allocated[n] -= value
                else:
                    causes["one_side"] += value
                invoiced += value
        if cause == "waiting" and sum(outside.values()) > 0 and received - extra > invoiced:
            value = received - extra - invoiced
            if kind(p) == "part":
                value = min(value, sum(outside.values()))
            causes["other_account"] += value
            received -= value
            if elsewhere is not None:
                elsewhere.update(outside)
        if cause == "waiting" and invoiced and not _waiting(kind(p), p):
            cause = "difference"
        causes[cause] += received - extra - invoiced
    for r in loose:
        if r["account"] in accounts and ("203", r["invoice"]) in posted:
            allocated[r["invoice"]] -= r["amount"]
            causes[r["cause"]] -= r["amount"]
    for (source, number), amount in posted.items():
        if source == "203" and number in shared:
            continue     # only the selected lines of this invoice belong to the requested receipt or order
        if source == "203" and (number in allocated or number in older):
            causes["older" if number in older else "difference"] += amount - allocated[number]
        elif not selected and source == "237":
            causes["returned"] += amount
        elif not selected and amount:
            label = "manual" if source in manual or source.isdigit() and int(source) < 200 else source
            causes["other:" + label] += amount
            if other is not None:
                other.append((source, number, amount))
    return sorted(((k, _cents(v)) for k, v in causes.items() if _cents(v)), key=lambda item: -abs(item[1]))


def _control_accounts(goods, day):
    weights = Counter()
    for group in goods:
        h = group[0]
        if (not h.get("VECode") or h.get("OKFlag") != "1" or h.get("Invalid", "0") not in ("", "0")
                or not "" < h.get("TransDate", "") <= str(day)):
            continue
        rows = _active(group)
        items = [r for r in rows if r.get("ArtCode") and r.get("CredAcc")]
        if not items:
            continue
        value, extra = goods_value(h, rows)
        if len({r.get("CredAcc") for r in rows}) == 1:
            weights[items[0]["CredAcc"]] += abs(value)
        else:
            for r in items:
                if extra and r.get("UPrice"):
                    price = _in_base(_value(r, "Quant") * _value(r, "UPrice"), h)
                else:
                    price = _value(r, "Quant") * _value(r, "CostPrice")
                weights[r["CredAcc"]] += abs(price)
    threshold = sum(weights.values()) / 10
    accounts = [code for code, value in weights.most_common(3) if value >= threshold] or list(weights)
    return accounts, sorted(weights.keys() - set(accounts))


def _account(reader, read, hr_gate, language, found, loose, older, goods, since, day, selected, shared):
    text, money = partial(_text, language), partial(amount_text, language)
    unread = [text("account_unread")]

    def document(source):
        return stock_ledger._kind(language, stock_ledger._KINDS.get(source, source))

    numbers = {n for p in found for n in p.receipts}
    accounts, others = _control_accounts((g for g in goods if g[0]["SerNr"] in numbers), day)
    if not accounts:
        return [text("account_unknown")]
    receipts = defaultdict(set)
    for group in goods:
        if group[0]["SerNr"] not in numbers or group[0]["TransDate"] < since.isoformat():
            continue
        for r in _active(group):
            if code := r.get("CredAcc"):
                receipts[code].add(group[0]["SerNr"])
    settings = read("TRGenBlock", "PUGenTrans PUStartDate")
    if settings is None:
        return unread
    settings = (settings or [{}])[0]
    if settings.get("PUGenTrans") != "1":
        return [text("account_off")]
    start = settings.get("PUStartDate", "")
    if start and all(g[0]["TransDate"] < start for g in goods if g[0]["SerNr"] in numbers):
        return [text("account_start", day=_show(start))]

    first = stock_ledger._first_day(reader, "TRVc", hr_gate)
    if first is None:
        return unread
    entries = []

    def side(name, span):
        if name == "history":
            return []      # the receipt list is already complete
        low, high = span.split(":")
        return read("TRVc", "TransDate IntYc Number", period=f"{low}:{min(high, day.isoformat())}",
                    lines="AccNumber DebVal CredVal stp ovst")

    def keep(groups, _):
        for group in groups:
            rows = [r for r in group if r.get("AccNumber") in accounts]
            if rows:
                entries.append(rows)

    if first and first <= day:
        begin = max(first, since)
        if stock_ledger._collect(side, begin, day, keep)[0] != begin:
            return unread
    years = read("YearBlock", "IntYc StartDate EndDate")
    opening, closing, movement = {}, {}, "account_movement"
    if not selected:
        closing = stock_ledger._sheet(reader, accounts, day.isoformat(), years, hr_gate)
        if closing is None:
            closing, movement = {}, "account_sheet_unread"
        elif closing:
            opening = stock_ledger._balances(reader, closing.keys(), (since - timedelta(days=1)).isoformat(), years, hr_gate) or {}
    if (selected or closing) and reader.remaining() <= 0:
        return unread
    notes = []
    manual = {y.get("IntYc") for y in years or []}
    posted, unposted = set(), set()
    for code in accounts:
        other, absent, elsewhere = [], receipts[code].copy(), Counter()
        causes = account_lines(found, loose, entries, {code}, opening, since, day, older=older,
                               manual=manual, other=other, selected=selected, shared=shared, absent=absent, elsewhere=elsewhere)
        net = sum((v for cause, v in causes if cause != "before"), _ZERO)
        balance = closing.get(code, net)
        if code in opening:
            # The sheet can print either credits or debits as positive. A tie favours credits.
            change = balance - opening[code]
            if abs(net + change) < abs(net - change):
                balance = -balance
            else:
                causes = [(k, -v if k == "before" else v) for k, v in causes]
        total = sum((v for _, v in causes), _ZERO)
        account = text("account_next" if notes else "account_first", code=code)
        if not selected and code not in closing:
            notes.append(text(movement, account=account, amount=money(total),
                              since=_show(since.isoformat()), day=_show(day.isoformat())))
        else:
            notes.append(text("account_selected" if selected else "account_sum", account=account, amount=money(balance)))
        unposted |= absent
        posted |= receipts[code] - absent
        if code in closing and code not in opening:
            notes.append(text("account_opening_unknown"))
        for cause, amount in causes:
            if cause.startswith("other:") and cause != "other:manual":
                label = document(cause.split(":")[1])
            else:
                label = text("account." + cause)
            notes.append(text("account_line", code=code, label=label, amount=money(amount)))
            if cause == "other_account":
                notes.append(text("other_invoices", items=", ".join(
                    f"{n} ({a}, {money(v)})" for (n, a), v in elsewhere.most_common(5))))
        if other:
            biggest = sorted(other, key=lambda item: -abs(item[2]))[:5]
            notes.append(text("account_biggest", items=", ".join(
                (f"{document(k)} {n}" if k in stock_ledger._KINDS else f"{k}/{n}") + f" ({money(v)})" for k, n, v in biggest)))
        if balance != total:
            notes.append(text("account_gap", amount=money(balance - total)))
    if values := [goods_value(g[0], _active(g))[0] for g in goods if g[0]["SerNr"] in unposted - posted and g[0].get("VECode")]:
        notes.append(text("account_absent", n=len(values), amount=money(sum(values, _ZERO))))
    if others:
        notes.append(text("account_others", codes=", ".join(others)))
    return notes


def run(reader, spec, language, hr_gate, today):
    from . import comparisons, customer_overview

    text = partial(_text, language)
    initial = reader.remaining()
    day = date.fromisoformat(spec.get("date", today.isoformat()))
    since = date.fromisoformat(spec.get("since") or comparisons._last_year(day))
    title = text("name")
    supplier, receipt, order = (str(spec.get(k, "")).strip() for k in _FIELDS[:3])

    def read(reg, fields, **options):
        return _read(reader, reg, fields, {}, language, hr_gate, **options)

    def unavailable(reg):
        return title, [], [text("unavailable", register=text(reg))]

    if supplier:
        cards = customer_overview._find(read, supplier, supplier=True)
        if cards is None:
            return unavailable("CUVc")
        if len(cards) != 1:
            return title, [], [text("choose", supplier=supplier)]
        supplier = cards[0]["Code"]
    # Read the supplier's other receipts too. An invoice may name just their common order.
    if receipt or order:
        key, value = ("SerNr", receipt) if receipt else ("PONr", order)
        selected = read("PUVc", key + " VECode TransDate", period=f"{value}:{value}")
        if selected is None:
            return unavailable("PUVc")
        selected = [r for r in selected if r.get(key) == value and (not supplier or r.get("VECode") == supplier)]
        if "since" not in spec:
            since = min((date.fromisoformat(r["TransDate"]) for r in selected
                         if _valid(r.get("TransDate")) and r["TransDate"] <= day.isoformat()), default=since)
        codes = {r["VECode"] for r in selected if r.get("VECode")}
        if not supplier and len(codes) == 1:
            supplier, = codes
    goods, bills, back, covered, failed, lookback_failed = _documents(read, since, day, supplier, today)
    if covered is None:
        return unavailable(failed)
    older_bills = set()
    try:
        accounts, _ = _control_accounts(goods, day)
        found, loose, older = pairs(goods, bills, back, day, accounts, since=covered.isoformat(), older_bills=older_bills)
    except InvalidOperation:
        return title, [], [text("rates")]
    costs = [r for r in loose if r["cause"] == "extra" and r["day"] >= covered.isoformat()]
    loose = [r for r in loose if r["cause"] != "extra" and r["day"] >= covered.isoformat()]
    shared = set()
    if receipt or order:
        def chosen(p):
            return (not receipt or receipt in p.receipts) and (not order or order in p.orders)

        shared = older_bills | {n for p in found if not chosen(p) for n in p.invoices}
        shared.update(("237", number) for p in found if not chosen(p) for _, number, _, _ in p.returns)
        shared.update(r["invoice"] for r in loose if receipt or r["order"] != order)
        found = [p for p in found if chosen(p)]
        loose = [r for r in loose if not receipt and r["order"] == order]
        selected_bills = {n for p in found for n in p.invoices} | {r["invoice"] for r in loose}
        costs = [r for r in costs if r["invoice"] in selected_bills and r["invoice"] not in shared]
        older = 0
    dates = {g[0]["SerNr"]: g[0].get("TransDate") for g in goods}
    missing = {r["invoice"] for r in loose}
    no_accounts = not accounts and not receipt and any(g[0].get("OKFlag") == "1" and g[0].get("Invalid") != "1"
                                                      and g[0].get("TransDate", "") >= covered.isoformat()
                                                      and g[0]["SerNr"] not in missing for g in bills)
    rows, notes = _answer(found, loose, bills, older, day, spec, dates, language, no_accounts)
    notes.append(text("period", since=_show(since.isoformat()), day=_show(day.isoformat())))
    if covered > since:
        reader.cut = True
        notes.append(text("cut", day=_show(covered.isoformat()), register=text(failed)))
    if lookback_failed:
        notes.append(text("lookback_failed", day=_show(covered.isoformat())))
    filtered = bool(supplier or receipt or order)
    if _explain_account(spec.get("account", not filtered and bool(found))):
        if reader.remaining() <= 0 or "account" not in spec and reader.remaining() < initial * 0.4:
            notes.append(text("account_unread"))
        elif accounts or "account" in spec:
            try:
                notes.extend(_account(reader, read, hr_gate, language, found, loose + costs, older_bills, goods,
                                      covered, day, filtered, shared))
            except InvalidOperation:
                notes.append(text("account_unread"))
    notes.append(text("rule"))
    return title, rows, notes
