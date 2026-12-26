"""Why the profit changed: the income statement of two periods, account by account, and the sales that moved most.

Design: docs/superpowers/specs/2026-12-26-1.0.92-design.md, part A. The figures are those of Books' own report Profit & Loss, one run for
each period: only its settings say which accounts belong to the result. The accounts are added up here and compared with a line of that report.
"""
import re
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from functools import partial

from . import accruals, control, dates, erp, records, remote_catalog, reports, vat_check, year_check
from .comparison_texts import amount_text, say
from .ledger_check import _ZERO, _cell, _printed, _value
from .year_check import _read, _show

ID = "MCP/profit-change"
_REPORT = "NL/profit-loss"
_CHOICES = {"AccSpec": 1, "Comparison": 0, "Notation": 0, "SimVerf": 0, "basecurncy": 0, "flags[4]": 0}
_ROWS, _SOLD = 10, 3            # accounts, and customers and items
SALES_SECONDS = 30              # the accounts are the answer: the invoices of a big company must not hold it up
_AGAINST = ("previous", "year_ago")
_EQUITY = "2"
_TICKS = [f"NS0[{i}]" for i in range(5)]            # for each account type: Books shows its balance with the sign turned

_MONTH = (r"(january|february|march|april|may|june|july|august|september|october|november|december|(this|last) (month|year|quarter)|"
          r"(jaanuar|veebruar|märts|aprill|mai|juuni|juuli|august|septemb|oktoob|novemb|detsemb)\w*|(see|eelmine|sel|eelmisel) (kuu|aasta|kuul|aastal))")
_PROFIT = r"\b((net |operating )?(profits?|results?|earnings|losses|loss|bottom line)|(puhas|äri)?kasum(i|it|is|ist|iga|isse)?|(puhas|äri)?kahjum(i|it|is|iga)?|(majandus)?tulemus(t|e|ed)?)\b"
_EARN = rf"\b((do|did|does|are|have|has) (we|{_MONTH}) (now )?(earn|make|made|earned|making|earning|los(e|ing|t))|teeni(me|sime|ti|b|s)|jä(i|ime|i meil|änud)\b.* (vähem|rohkem) (kätte|üle))\b"
_WHY = (r"\b(why|what|which|reasons?|explain\w*|because|where did|how come|miks|mis|mille|millest|mil(line|lised|liste)|põhjus\w*|selgita\w*|seleta\w*|kuidas on muutunud)\b")
_MOVED = (r"\b(chang\w*|differ\w*|small\w*|low\w*|less|fell|fall\w*|drop\w*|declin\w*|decreas\w*|down|shr[aiu]nk\w*|wors\w*|bad|high\w*|bigg\w*|larg\w*|more|gr[eo]w\w*|increas\w*|r[io]s\w*|"
          r"up|better|disappear\w*|(a|the|at a) loss|"
          r"muut\w*|erine\w*|väik\w*|väh\w*|lang[eu]\w*|kahane\w*|kuku\w*|kukku\w*|halve\w*|halb|suur\w*|rohkem|kasva\w*|tõus\w*|parane\w*|parem\w*|madal\w*|kõrge\w*|kadu\w*|kahjum(is|i|isse))\b")
_ASKED = rf"^(?=.*{_WHY})(?=.*({_PROFIT}|{_EARN}))(?=.*{_MOVED})"
# Another answer has it, or it is a question about the product. "Which customers" alone is a question about the sales.
_OTHER = (r"\b(gross|balance sheets?|reports?|stock|inventory|(which|what|some|most) (items?|products?|goods|customers?|orders?|invoices?)|margins?|budget\w*|how (do|to|can|should)|where (do|can|is)|per (item|customer|project|department|object|invoice)|by (item|customer|project|department|object|month|invoice)|"
          r"(on|from|with|of) (this |the |an? |our )?(items?|products?|customers?|projects?|orders?|invoices?)|projects?|departments?|tags?|objects?|salar\w*|tax(es)?|vat|cash|bank|"
          r"what (is|was|were|are) (the |our |my )?(net |operating )?(profit|result|loss)|exchange|currency|forecast\w*|next (month|year)|search results?|test results?|"
          r"most profitable|kasumiaru\w*|aruan\w*|bilan\w*|lao\w*|bruto\w*|müügikat\w*|kat(e|et|te)|eelarve\w*|kuidas (teha|saa\w*|ma|me|vaadata)|projekt\w*|osakon\w*|objekt\w*|"
          r"(artikli|kliendi|kauba|tellimuse|arve)\w* (kasum|lõikes|kaupa)\w*|artikl\w*|kau[pb]\w*|too(de|ted|dete)|klien\w*|arve\w*|pal(k|ga|gad)|maks\w*|käibemaks\w*|raha\w*|pank\w*|valuuta\w*|kursi\w*|prognoos\w*|järgmi\w*|"
          r"mis on (meie |firma )?(kasum|tulemus)|kui suur)\b")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return bool(re.search(_ASKED, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.result." + key, **values)


def entry(make, rid):
    labels = {"month": "cmp.vat.spec.month"} | {k: "cmp.result.spec." + k for k in ("sStartDate", "sEndDate", "against")}
    spec = {k: dict(type="date" if k.endswith("Date") else "string", label=" / ".join(say(lang, key) for lang in ("en", "et"))) for k, key in labels.items()}
    doc = make(rid, "modNL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _ASKED, spec)
    for language, field in (("en", "answers"), ("et", "answers_et")):
        doc[field].extend(_text(language, "examples").split("\n"))
    doc["verified"]["spec"] = {}
    return doc


def excel_spec(field, value, language):
    return (say(language, "cmp.vat.spec.month") if field == "month" else _text(language, "spec." + field)), value


def _shift(day, months, end):
    """The same day some months earlier. The last day of a month stays the last day of a month."""
    year, month = divmod(day.year * 12 + day.month - 1 - months, 12)
    first = date(year, month + 1, 1)
    last = (first + timedelta(days=31)).replace(day=1) - timedelta(days=1)
    return last if end and (day + timedelta(days=1)).day == 1 else first.replace(day=min(day.day, last.day))


def _periods(spec, today):
    """((first, last), (first, last) of the period before). ValueError: not a period that can be compared."""
    against = spec.get("against")
    if "sStartDate" in spec or "sEndDate" in spec:
        days = [spec.get(k) for k in ("sStartDate", "sEndDate")]
        if "month" in spec or not all(isinstance(d, str) and dates.is_iso_day(d) for d in days):
            raise ValueError
        first, last = map(date.fromisoformat, days)
    else:
        if "month" in spec and not re.fullmatch(r"[0-9]{4}-[0-9]{2}", str(spec["month"])):
            raise ValueError
        first, last = vat_check._month(spec, today)
    months = (last.year - first.year) * 12 + last.month - first.month + 1
    if not first <= last or first > today or months > 12 or against not in (None, *_AGAINST):
        raise ValueError
    whole = first.day == 1 and (last + timedelta(days=1)).day == 1
    if (against or ("previous" if months == 1 else "year_ago")) == "year_ago":
        months = 12
    elif not whole:
        return (first, last), (first - (last - first) - timedelta(days=1), first - timedelta(days=1))
    return (first, last), (_shift(first, months, False), _shift(last, months, True))


def check_spec(spec, language, today):
    try:
        _periods(spec, today)
    except (ValueError, OverflowError, TypeError):
        raise reports.SpecError(_text(language, "bad")) from None


def headings(language, spec):
    return [_text(language, "what"), _text(language, "code"), say(language, "cmp.asset.asset_name"), *(_text(language, k) for k in ("now", "before", "moved"))]


def _named(first, last):
    whole = first.day == 1 and (first.year, first.month) == (last.year, last.month) and (last + timedelta(days=1)).day == 1
    return _show(first.isoformat()[:7]) if whole else f"{_show(first.isoformat())}–{_show(last.isoformat())}"


def _statement(reader, first, last, hr_gate):
    """({account: (name, figure as printed)}, [(line, figure)]) of the income statement, or None. No postings: both are empty."""
    doc = remote_catalog.report(_REPORT)
    if not doc or hr_gate(doc=doc) or reports.gate(doc, reader.session) or reader.remaining() <= 0:
        return None
    try:
        got = reports.run(doc, reader.session, {**_CHOICES, "sStartDate": first.isoformat(), "sEndDate": last.isoformat()}, raw=True,
                          timeout=min(60, reader.remaining()))
    except (erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        return None
    if "error" in got:
        return None
    accounts, lines, seen = {}, [], set()
    for cells in (list(r.values()) for r in got.get("records", [])):
        if len(cells) < 4 or not any(str(c).strip() for c in cells[2:4]):
            continue                # the head of the report
        code, name = (str(c).strip() for c in cells[:2])
        try:
            figures = [_cell(c) for c in cells[2:4]]
        except InvalidOperation:    # a figure that cannot be read is not zero
            return None
        if not code:
            lines.append((name, figures[0]))
        elif (code, *figures) not in seen:          # an account can stand under two lines of the report
            seen.add((code, *figures))
            accounts[code] = name, accounts.get(code, ("", _ZERO))[1] + figures[0]
    return accounts, lines


def _turned(reader, hr_gate):
    """The account types that Books shows with the sign turned, or None. The names of these fields have brackets: the usual reader drops them."""
    if hr_gate(register="CYBlock") or records._read_refusal("CYBlock", _TICKS[0], _TICKS) or reader.remaining() <= 0:
        return None
    try:
        reply = reader.rest_get("/CYBlock", fields=",".join(_TICKS), timeout=records.TIMEOUT)
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        return None
    ticks = re.findall(r"<NS0\[(\d)\]>\s*(\d)", reply.body.decode("utf-8", "replace"))
    return {kind for kind, tick in ticks if tick != "0"} if ticks else None


def _proof(now, before, totals):
    """The last line of the income statement that shows these sums in both periods. A line can have the sign turned."""
    earlier = dict(before)
    for name, figure in reversed(now or [(name, _ZERO) for name, _ in before]):
        if any((figure * sign, earlier.get(name, _ZERO) * sign) == totals for sign in (1, -1)):
            return name


def _sold(read, spans, language):
    """{"customer" or "item": {code: [gross profit now, before]}}, and what the gross profit answer says about missing costs. None: not read."""
    from . import comparisons as cmp

    rates, found = read("read_vat", "VATCodeBlock", "VATCode IncVatpr ExVatpr ValidFrom ValidUntil"), []
    for first, last in spans:
        found.append(read("read_sales", "IVVc", cmp._SALES_FIELDS + " CustCode TotGP", f"{first}:{last}", "ArtCode Sum VATCode rowGP BasePrice stp MotherArtCode"))
        if found[-1] is None or rates is None:
            return None, []
    moved, notes = {}, []
    for by in ("customer", "item"):
        profit, sums = cmp._GrossProfit(), defaultdict(lambda: [_ZERO, _ZERO])
        for i, (invoices, (first, last)) in enumerate(zip(found, spans)):
            data = dict(IVVc=[g[0] for g in invoices] if by == "customer" else invoices, VATCodeBlock=rates, CUVc=[])
            spec = dict(by=by, previous_year=False, sStartDate=first.isoformat(), sEndDate=last.isoformat())
            for row in cmp._sales(data, spec, language, cmp.GROSS_PROFIT, profit=profit)[1]:
                code, _, _, _, gross, _ = row.values()
                sums[code][i] += gross
        moved[by] = sums
        if by == "customer":
            notes = list(profit.header_notes(sums, language))
    return moved, notes


def run(reader, spec, language, hr_gate, today):
    from . import comparisons as cmp

    text, money = partial(_text, language), partial(amount_text, language)
    spans = _periods(spec, today)
    (first, last), (old_first, old_last) = spans
    now, before = (_named(*span) for span in spans)
    title, unread = text("title", now=now, before=before), []
    reader.unread = unread

    def read(name, register, fields, period=None, lines="", **options):
        rows = _read(reader, register, fields, {}, language, hr_gate, period, lines=lines, **options)
        if rows is None and text(name) not in unread:
            unread.append(text(name))
        return rows

    statements = []
    for span in spans:
        statements.append(_statement(reader, *span, hr_gate))
        if statements[-1] is None:
            return title, [], [text("no_report", name=text("statement"))]
    (new, new_lines), (old, old_lines) = statements
    if not new and not old:
        return title, [], [text("empty", name=text("statement"))]
    turned, chart = _turned(reader, hr_gate), read("read_accounts", "AccVc", "AccNumber AccType")
    kinds = {r.get("AccNumber"): r.get("AccType", "0") for r in chart or []}
    # The report prints an account by the sign of its type. Without it a cost could look like an income.
    if turned is None or not all(code in kinds for code in (*new, *old)):
        return title, [], [text("no_signs", name=text("read_signs") if turned is None else text("read_accounts"))]
    effect = lambda code, side: side[code][1] * (1 if kinds[code] in turned else -1) if code in side else _ZERO
    accounts = {code: (effect(code, new), effect(code, old)) for code in {*new, *old}}
    totals = tuple(sum(pair, _ZERO) for pair in zip(*accounts.values()))
    base = cmp._base_currency(reader)

    def row(what, code, name, pair):
        return text("row." + what, n=code) if what == "rest" else text("row." + what), "" if what == "rest" else code, name, *(_printed(v + _ZERO) for v in (*pair, pair[0] - pair[1]))         # no "-0.0"

    def biggest(sums):
        return sorted((c for c, (a, b) in sums.items() if a != b), key=lambda c: (-abs(sums[c][0] - sums[c][1]), c))

    top = biggest(accounts)
    top = top if len(top) <= _ROWS + 1 else top[:_ROWS]
    rest = [pair for c, pair in accounts.items() if c not in top and any(pair)]
    rows = [row("result", "", "", totals), *(row("account", c, (new.get(c) or old[c])[0], accounts[c]) for c in top)]
    if rest:
        rows.append(row("rest", len(rest), "", tuple(sum(pair, _ZERO) for pair in zip(*rest))))
    change = totals[0] - totals[1]
    notes = [text("smaller" if change < 0 else "bigger" if change else "same", sum=f"{money(abs(change))} {base}".rstrip(), before=before, new=money(totals[0]), old=money(totals[1]))]
    if line := _proof(new_lines, old_lines, totals):
        notes.append(text("checked", line=line, name=text("statement")))
    else:
        shown = new_lines or old_lines or [("", _ZERO)]
        notes.append(text("unbalanced", new=money(totals[0]), old=money(totals[1]), line=shown[-1][0], name=text("statement"),
                          x=money(new_lines[-1][1] if new_lines else _ZERO), y=money(old_lines[-1][1] if old_lines else _ZERO)))
    notes.append(text("rule", name=text("statement")))

    # What makes the comparison unfair, only when it is so.
    if today <= last:
        notes.append(text("open", period=now))
    for side, period in ((new, now), (old, before)):
        if not side:
            notes.append(text("nothing", period=period))
    classes = read("read_classes", "AC2Block", "Code Cost1Acc")
    booked = [sum((accounts[c][i] for c in {r.get("Cost1Acc") for r in classes or []} if c in accounts), _ZERO) for i in (0, 1)]
    if bool(booked[0]) != bool(booked[1]) and new and old:
        here, there = (now, before) if booked[0] else (before, now)
        notes.append(text("depreciation", here=here, there=there, sum=money(abs(booked[0] or booked[1]))))
    until = min(last, today).isoformat()
    waiting = read("read_simulations", "SMVc", "TransDate SerNr SimStat FileName TransNr", f"{_shift(old_first, 12, False)}:{until}",
                   "TransDate RowSimStat AccNumber DebVal CredVal", record_cap=records.READ_CAP)
    due = accruals._bookings([[r for r in g if r.get("AccNumber") in accounts] for g in waiting or []], until)
    if due is None:
        unread.append(text("read_simulations"))
    late = [sum((credit - debit for (origin, _, day, *_), (debit, credit) in (due or {}).items() if origin and a.isoformat() <= day <= b.isoformat()), _ZERO) for a, b in spans]
    if any(late):
        notes.append(text("accruals", sums="; ".join(f"{p}: {money(v)}" for p, v in zip((now, before), late) if v)))
    for year in read("read_years", "YearBlock", "StartDate EndDate IntYc") or []:
        end = year.get("EndDate", "")
        period = next((p for p, (a, b) in zip((now, before), spans) if a.isoformat() <= end <= b.isoformat()), "")
        if not period or end > today.isoformat():
            continue
        entries = read("read_entries", "TRVc", "TransDate Number IntYc", f"{end}:{end}", vat_check._LEDGER_LINES, filters={"filter.IntYc": year.get("IntYc", "")})
        closing = [g[0].get("Number", "") for g in entries or [] if _closes(g, accounts, kinds)]
        if closing:
            notes.append(text("closing", period=period, numbers=", ".join(closing[:_SOLD])))

    # The sales, from the invoices. They are not a part of the sum above.
    sold, costs = None, []
    with year_check.time_limit(reader, SALES_SECONDS):
        sold, costs = _sold(read, spans, language)
        for by, register in (("customer", "CUVc"), ("item", "INVc")) if sold else ():
            codes = biggest(sold[by])[:_SOLD]
            cards = read("read_cards", register, "Code Name", codes=codes) if codes else []
            names = {r.get("Code"): r.get("Name", "") for r in cards or []}
            rows += [row(by, c, names.get(c, ""), sold[by][c]) for c in codes]
    if sold and any(r[0] in (text("row.customer"), text("row.item")) for r in rows):
        notes += [text("sales", n=_SOLD), *costs]
    if unread:
        notes.append(say(language, "cmp.asset.unread", names=", ".join(dict.fromkeys(unread))))
    return title, rows, notes


def _closes(lines, accounts, kinds):
    """An entry that takes the result of the year from the income and cost accounts to an account of the equity."""
    lines = [r for r in lines if r.get("stp", "1") == "1" and r.get("ovst", "0") in ("", "0") and r.get("AccNumber")]
    result = [r for r in lines if r["AccNumber"] in accounts]
    return bool(result) and len(result) < len(lines) and all(kinds.get(r["AccNumber"]) == _EQUITY for r in lines if r not in result) and (
        sum((_value(r, "CredVal") - _value(r, "DebVal") for r in result), _ZERO) != 0)
