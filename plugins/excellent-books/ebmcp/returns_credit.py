"""Confirmed customer returns for which the invoiced quantity still exceeds net deliveries."""
import re
from collections import Counter, defaultdict, namedtuple
from contextlib import suppress
from datetime import date
from decimal import Decimal
from functools import partial

from . import orders_to_invoice as orders, purchase_rises, questions, reports, stock_answers
from .comparison_texts import amount_text, decimal_sign, plural, say
from .ledger_check import _value
from .orders_to_invoice import _factor, _mixed, _on, _row, _sum
from .payment_reminders import _spans
from .quotations import _days
from .year_check import _read, _valid, time_limit

ID = "MCP/returns-without-credit"
_OTHER = (r"\b((vat|tax) returns?|suppliers?|vendors?|purchas\w*|how (do|to|can|should)|why|unconfirmed|not (yet )?confirmed|drafts?|"
          r"issued|väljastatud|\w*toimittaj\w*|piegādātāj\w*|tiekėj\w*|leverandør\w*|leverantör\w*|"
          r"käibedeklaratsioon\w*|tarnija\w*|hankija\w*|ostu\w*|kuidas|miks|kinnitamata|mustand\w*)\b|"
          r"\b(returns?|invoices?|credit (notes?|memos?)|tagastus\w*|(?:kreedit|müügi)?arve\w*)\s*(?:(?:no|nr|number|#)\.?\s*)?\d")
_FIELDS = {"customer": ("string", "cmp.toinvoice.spec.customer"), "from": ("date", "cmp.recinv.spec.since"),
           "days": ("integer", "cmp.returns.days")}
_Balance = namedtuple("_Balance", "items invoices pending notes left possible billed cap ambiguous")


def matches(question, keywords):
    text = f"{question or ''} {keywords or ''}".casefold()
    if text.strip() == ID.casefold():
        return True
    if re.search(_OTHER, text):
        return False
    return bool(re.search(r"\b(returns?|returned|goods came back|tagast\w*)\b", text) and
                re.search(r"\b(uncredited|(?:not|ha(?:ve|s)n['’]t) (?:yet )?(?:been )?credited|all returns\b.*\bcredited|"
                          r"(?:no|without|owe|need|missing|not have)\b.*\bcredit (notes?|memos?)|"
                          r"(?:pole|ei ole)\b.*\b(?:kreeditarvet|krediteeritud)|kõik tagastused\b.*\bkrediteeritud|"
                          r"tagastuste kohta on kreeditarved tehtud|"
                          r"krediteerimata|kreeditarveta|kreeditarve (teha|tegema|koostada|puudub)|puudub kreeditarve)\b", text) or
                re.search(r"\b(palautukset ilman hyvityslaskua|atgrieztās preces bez kredītrēķina|"
                          r"grąžintos prekės be kreditinės sąskaitos|returer (uten kreditnota|utan kreditfaktura)|"
                          r"palautetut tuotteet .*hyvittämättä|atgrieztajām precēm .*nav kredītrēķina|"
                          r"grąžintoms prekėms .*neišrašyta kreditinė sąskaita|returnert\w* .*ikke kreditert|"
                          r"returnera\w* .*inte krediterats)\b", text))


def _text(language, key, **values):
    return say(language, "cmp.returns." + key, **values)


def entry(make, rid):
    spec = {k: dict(type=kind, label=" / ".join(say(lang, key) for lang in ("en", "et"))) for k, (kind, key) in _FIELDS.items()}
    return make(rid, "modSO", *(_text(lang, "name") for lang in ("en", "et")),
                *(questions.text(lang, "returns") for lang in ("en", "et")), "^" + rid.casefold() + "$", spec)


def excel_spec(field, value, language):
    return say(language, _FIELDS[field][1]), value


def headings(language, spec):
    return [say(language, "cmp." + k) for k in ("returns.number", "recinv.date", "recinv.days", "column.customer", "column.customer_name",
                                                "order.order", "status.invoices", "returns.goods", "returns.amount", "lasts.remark")]


def check_spec(spec, language, today):
    orders.check_spec(spec, language, today)
    if "from" in spec and (not _valid(spec["from"]) or spec["from"] > today.isoformat()):
        raise reports.SpecError(say(language, "cmp.ledger.bad_date"))


def _match(r, items):
    i = _row(r, items)
    if i is not None:
        return i
    same = [i for i, item in items.items() if item["ArtCode"].casefold() == r["ArtCode"].casefold()]
    return same[0] if len(same) == 1 else None


def _quantities(rows, items=None):
    counts = Counter()
    for r in rows:
        if r.get("ArtCode"):
            counts[r["ArtCode"] if items is None else _match(r, items)] += _value(r, "Quant")
    return counts


def _balance(order, documents, updated, owners):
    number = order[0]["SerNr"]
    items = {i: r for i, r in enumerate(order) if r.get("ArtCode")}
    codes = {r["ArtCode"].casefold() for r in items.values()}
    sold, credited, drafts = Counter(), Counter(), Counter()
    invoices, pending, notes, ambiguous = [], [], [], False
    for rows in documents:
        h = rows[0]
        credit, confirmed = h["InvType"] == "3", _on(h, "OKFlag")
        if credit and not confirmed:
            pending.append(h["SerNr"])
            continue
        if credit:
            notes.append((h["SerNr"], h.get("InvDate"), Counter()))
        elif confirmed:
            invoices.append(h["SerNr"])
        amounts = credited if credit else sold if confirmed else drafts
        for r in rows:
            code = r.get("ArtCode", "").casefold()
            # Credit rows lack OrdNr. Check the item across the entire original invoice.
            linked = owners.get((h.get("CredInv"), code), ()) if credit else ()
            if code not in codes or (linked and number not in linked):
                continue
            i = _match(r, items)
            if len(linked) > 1 or (i is None and (credit or not confirmed)):
                ambiguous = True
                continue
            amounts[i] += _value(r, "Quant")
            if credit:
                notes[-1][2][i] += _value(r, "Quant")
    # Compare both balances newest first. Only the invoices found can give an amount.
    left, possible = Counter(), Counter()
    billed = bool(invoices)
    for i, r in items.items():
        shipped = max(0, _value(r, "Shipd2"))
        net = _value(r, "Invd") - drafts[i] - (0 if updated else credited[i])
        billed |= net > 0
        left[i] = max(0, sold[i] - credited[i] - shipped)
        possible[i] = max(left[i], net - shipped)
    # Add all confirmed returns to these rows, including those outside the period.
    cap = {i: -q for i, q in credited.items() if q > 0 and left[i]}
    return _Balance(items, invoices, pending, notes, left, possible, billed, cap, ambiguous)


def _unused(notes, gaps):
    """A credit note covers the return linked to it, then the returns up to its own day, oldest first.
    What is left of each: [(number, day, quantities, all used)]."""
    result = []
    notes = [(number, when, counts, Counter(counts)) for number, when, counts in notes]
    returns = [gaps[n] for n in sorted(gaps, key=lambda n: (gaps[n][0], int(n)))]

    def cover(rest, gap):
        used = rest & gap
        rest.subtract(used)
        gap.subtract(used)

    for number, _, _, rest in notes:
        for _, gap, link in returns:
            if link == number:
                cover(rest, gap)
    for number, when, counts, rest in sorted(notes, key=lambda n: n[1] if _valid(n[1]) else "9999"):
        for day, gap, _ in returns:
            if not _valid(when) or day <= when:
                cover(rest, gap)
        rest = +rest
        result.append((number, when, rest, bool(+counts) and not rest))
    return result


def _amount(head, items, quantities, base, discount, rates):
    mixed = _mixed(dict(h=head, items=items))
    factor = _factor(head | {"InclVAT": "0"} if mixed else head, base)
    if factor is None:
        return None
    total = Decimal(0)
    for i, q in quantities.items():
        value = _sum(items[i], q, discount)
        if mixed:
            vat = purchase_rises.vat_factor(items[i].get("VATCode"), head.get("OrdDate", ""), rates)
            if not vat:
                return None
            value = value * vat.denominator / vat.numerator
        total += value
    return round(total * factor, 2)


class _Unread(Exception):
    pass


def run(reader, spec, language, hr_gate, today):
    from .comparisons import _last_year

    text = partial(_text, language)
    start, least = spec.get("from", _last_year(today)), _days(spec.get("days", 0))
    period = f"{start} – {today.isoformat()}"
    title = f"{text('name')} ({period})"
    reader.unread = []
    customer = str(spec.get("customer", "")).strip().casefold()

    def read(key, reg, fields, span=None, lines="", filters=None):
        rows = _read(reader, reg, fields, {}, language, hr_gate, span, lines=lines, filters=filters or {})
        if rows and customer and reg == "RetVc":
            rows = [doc for doc in rows if doc[0].get("CustCode", "").casefold() == customer]
        if rows is None or lines and any(not doc[0].get("SerNr", "").isdecimal() for doc in rows):
            raise _Unread(say(language, "cmp." + key))
        return rows

    def several(key, reg, fields, numbers, lines, failed=None):
        index = fields.split()[0]
        for span in _spans(numbers):
            try:
                for rows in read(key, reg, fields, span, lines):
                    # All these ranges start above zero. A missing key would silently discard a document.
                    number = rows[0].get(index, "")
                    if not number.isdecimal() or not int(number):
                        raise _Unread(say(language, "cmp." + key))
                    if number in numbers:
                        yield rows
            except _Unread:
                if failed is None:
                    raise
                low, high = map(int, span.split(":"))
                failed.update(n for n in numbers if low <= int(n) <= high)

    def goods(counts):
        return "; ".join(f"{code}: {decimal_sign(language, stock_answers._number(q))}" for code, q in counts.items() if q)

    def collect(documents, wanted=None):
        sales = {}
        for rows in documents:
            h = rows[0]
            if _on(h, "Invalid"):
                continue
            if h.get("InvType") == "3" and wanted is None:
                credits[h["SerNr"]] = rows
            elif h.get("InvType") in ("1", "2") and (wanted is None or any(r.get("OrdNr") in wanted for r in rows)):
                sales[h["SerNr"]] = rows
        # Do not use any new invoices until their credit notes have been read in full.
        notes = several("change.check_credits", "IVVc", "CredInv SerNr OrderNr InvDate InvType OKFlag Invalid", sales.keys() - originals, lines)
        credits.update({d[0]["SerNr"]: d for d in notes if not _on(d[0], "Invalid") and d[0].get("InvType") == "3"})
        for serial, rows in sales.items():
            parts = defaultdict(list)
            for r in rows:
                n = r.get("OrdNr", "")
                if not (n.isdecimal() and int(n)):
                    n = r.get("OrderNr") if wanted is None else None
                if n and r.get("ArtCode"):
                    owners[serial, r["ArtCode"].casefold()].add(n)
                parts[n].append(r)
            targets = wanted if wanted is not None else {rows[0]["OrderNr"]}
            for n in parts.keys() & targets:
                originals[serial].add(n)
                docs[n].setdefault(serial, parts[n])

    def calculate():
        linked = defaultdict(list)
        for rows in credits.values():
            h = rows[0]
            for n in originals.get(h.get("CredInv"), (h.get("OrderNr"),)):
                linked[n].append(rows)
        return {n: _balance(order, [*docs[n].values(), *linked[n]], updated, owners) for n, order in found.items()}

    result, manual, unbilled = [], [], []
    checked, replace = 0, False
    try:
        by_order, docs, credits = defaultdict(list), defaultdict(dict), {}
        originals, owners, past = defaultdict(set), defaultdict(set), defaultdict(dict)
        lines, sale_lines = "ArtCode Quant OrdRow", "ArtCode Quant OrdNr OrdRow"
        for rows in read("twice.read_returns", "RetVc", "TransDate SerNr CustCode CustName OrdNr InvoiceNr OKFlag Closed Invalid",
                         f"{start}:{today.isoformat()}", lines, {"filter.OKFlag": "1", "filter.Closed": "0"}):
            h = rows[0]
            if any(_on(h, k) for k in ("InvoiceNr", "Closed", "Invalid")) or not _on(h, "OKFlag"):
                continue
            by_order[h.get("OrdNr", "") if _valid(h.get("TransDate")) else ""].append(rows)
        numbers = {n for n in by_order if n.isdecimal() and int(n) > 0}
        with time_limit(reader, 60):
            found = {rows[0]["SerNr"]: rows for rows in several("returns.orders", "ORVc",
                     "SerNr CustCode InvoiceToCode OrdDate CurncyCode InclVAT Sum1 Sum3 Sum4 BaseSum4 Closed", numbers, orders._ROWS)}
            collect(several("twice.read_invoices", "IVVc", "OrderNr SerNr CredInv InvDate InvType OKFlag Invalid", found, sale_lines))
        setting = (read("toinvoice.read_setting", "OrdSettBlock", "CredIVUpdateOR") or [{}])[0] if found else {}
        updated = setting.get("CredIVUpdateOR") == "1"
        balances = calculate()
        payers, newest = defaultdict(dict), defaultdict(tuple)
        for n, b in balances.items():
            h = found[n][0]
            payer = h.get("InvoiceToCode") or h.get("CustCode")
            if not b.ambiguous and b.possible != b.left and payer and _valid(h.get("OrdDate")):
                payers[payer][n] = h["OrdDate"]
                latest = max((d[0]["TransDate"], int(d[0]["SerNr"])) for d in by_order[n])
                newest[payer] = max(newest[payer], latest)
        with time_limit(reader, min(60, reader.remaining() / 2)):
            for payer in sorted(payers, key=newest.get, reverse=True)[:5]:
                wanted = payers[payer]
                with suppress(_Unread):  # Keep the original gap for manual review.
                    collect(read("twice.read_invoices", "IVVc", "InvDate SerNr InvType OKFlag Invalid",
                                 f"{min(wanted.values())}:{today}", sale_lines, {"filter.CustCode": payer}), wanted)
        if payers:
            balances = calculate()
        uncertain = {n for n, b in balances.items() if b.ambiguous}
        # A credit note older than a return may belong to an earlier one: outside the period, closed or linked to its note.
        last = {n: max((d[0].get("TransDate", "") for d in rows), default="") for n, rows in by_order.items()}
        history = {n: b for n, b in balances.items() if not b.ambiguous
                   and (b.cap or any(counts and _valid(when) and when < last[n] for _, when, counts in b.notes))}
        missed = set()
        with time_limit(reader, min(60, reader.remaining() / 2)):  # Leave time to price the other orders.
            for rows in several("twice.read_returns", "RetVc", "OrdNr SerNr TransDate CustCode InvoiceNr OKFlag Invalid", history, lines, failed=missed):
                if _on(rows[0], "OKFlag") and not _on(rows[0], "Invalid"):
                    b = history[rows[0]["OrdNr"]]
                    counts = _quantities(rows, b.items)
                    past[rows[0]["OrdNr"]][rows[0]["SerNr"]] = rows[0].get("TransDate", ""), counts, rows[0].get("InvoiceNr")
                    for i in b.cap:
                        b.cap[i] += counts[i]
        uncertain |= {n for n in missed if history[n].cap}
        for b in history.values():
            for i, cap in b.cap.items():
                b.left[i] = min(b.left[i], max(0, cap))
                b.possible[i] = min(b.possible[i], max(0, cap))
        base = discount = rates = None
        for number, returns in by_order.items():
            b = balances.get(number)
            head, items = (found[number][0], b.items) if b else ({}, {})
            # Allocate before applying the age filter. A newer return can use up the whole balance.
            shares, gaps = [], past[number]
            for rows in sorted(returns, key=lambda a: (a[0].get("TransDate", ""), int(a[0]["SerNr"])), reverse=True):
                h = rows[0]
                day = h.get("TransDate", "")
                age = (today - date.fromisoformat(day)).days if _valid(day) else ""
                show = age == "" or age >= least
                checked += show
                prefix = (h["SerNr"], day, age, h.get("CustCode", ""), h.get("CustName", ""), h.get("OrdNr", ""))
                requested = _quantities(rows, items)
                unclear = not b or number in uncertain or None in requested or not requested
                unclear |= head.get("CustCode", "").casefold() != prefix[3].casefold()
                take = possible = None
                if not unclear:
                    take, possible = requested & b.left, requested & b.possible
                    b.left.subtract(take)
                    b.possible.subtract(possible)
                gaps[h["SerNr"]] = day, requested - (take or Counter()), None
                if show:
                    shares.append((rows, prefix, unclear, take, possible))
            credits_left = _unused(b.notes, gaps) if b else []
            for rows, prefix, unclear, take, possible in shares:
                h, day = rows[0], prefix[1]
                gap = gaps[h["SerNr"]][1]
                older = [n for n, when, rest, _ in credits_left if not unclear and _valid(when) and when < day and rest & gap]
                remarks = [text("exists", number=n) for n, _, _, used in credits_left if (unclear or not used) and n not in older]
                if unclear or possible != take or older:
                    reasons = [text("missing")] if possible != take else []
                    reasons.extend(text("older", number=n) for n in older)
                    remark = " – ".join([*reasons, text("manual"), *remarks])
                    manual.append((*prefix, "", goods(_quantities(rows)), "", remark))
                    continue
                if not b.billed:
                    unbilled.append(h["SerNr"])
                    continue
                if not take:
                    continue
                if base is None:
                    base = (read("month.base", "BaseCurBlock", "BaseCur1") or [{}])[0].get("BaseCur1")
                    if not base:
                        raise _Unread(say(language, "cmp.month.base"))
                if discount is None and any(_value(items[i], "vRebate") for i in take):
                    discount = (read("toinvoice.read_setting", "GeneralOptionBlock", "UseDiscount") or [{}])[0].get("UseDiscount", "")
                if rates is None and _mixed(dict(h=head, items=items)):
                    rates = read("rise.read_VATCodeBlock", "VATCodeBlock", purchase_rises.VAT_FIELDS)
                value = _amount(head, items, take, base, discount, rates)
                remarks.extend(text("draft", number=n) for n in b.pending)
                replace |= not _on(head, "Closed")
                if value is None:
                    remarks.append(say(language, "cmp.rise.out.vat") if _factor(head, base) is not None else
                                   say(language, "cmp.toinvoice.no_rate", currency=head["CurncyCode"]))
                counts = Counter()
                for i, q in take.items():
                    counts[items[i]["ArtCode"]] += q
                result.append((*prefix, ", ".join(b.invoices), goods(counts), value, "; ".join(remarks)))
    except _Unread as exc:
        reader.unread.append(str(exc))
        return title, [], [text("failed", name=str(exc))]

    result.sort(key=lambda r: (r[8] is None, -(r[8] or 0)))
    manual.sort(key=lambda r: r[2] == "")
    notes = []
    if not result and not manual:
        notes.append(text("none", period=period, n=checked) if checked else text("zero", period=period))
    if unbilled:
        notes.append(text("unbilled", n=len(unbilled), numbers=", ".join(sorted(unbilled, key=int)[:5])))
    if result or manual:
        known = [r[8] for r in result if r[8] is not None]
        missing = len(manual) + len(result) - len(known)
        amount = f"{amount_text(language, sum(known))} {base}" if known else ""
        if known and missing:
            notes.insert(0, plural(language, "cmp.returns.known", missing, amount=amount))
        else:
            notes.append(text("total", amount=amount) if known else text("partial"))
        notes.append(text("unlinked"))
    if replace:
        notes.append(text("replace"))
    return title, [(*r[:8], float(r[8]) if r[8] is not None else "", r[9]) for r in result] + manual, notes
