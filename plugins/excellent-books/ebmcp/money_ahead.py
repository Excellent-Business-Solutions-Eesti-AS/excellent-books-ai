"""Money ahead: the bank and cash balance of today, then the open invoices by due date, week by week.

Rules: docs/superpowers/specs/2026-12-25-1.0.86-design.md, part D. Start + everything in - everything out = the last balance.
"""
import re
from collections import Counter
from datetime import timedelta
from decimal import Decimal
from functools import partial

from . import reports
from .comparison_texts import amount_text, say
from .ledger_check import _value
from .quotations import _days
from .year_check import _read, _show

ID = "MCP/money-ahead"
MOST = 13
_ZERO = Decimal(0)

_MONEY = r"\b(money|funds|cash( ?flow)?|liquidity|bank balance|raha(voo\w*|voog\w*)?|likviidsus\w*|panga(saldo|jää[kg]i?))\b"
_STRONG = (rf"^(?=.*{_MONEY})(?=.*\b(enough|sufficient|run(s|ning)? (out|short|low)|short(age|fall)|have the (money|cash|funds) to|forecasts?|projections?|"
           r"piisa\w*|jätku\w*|jagu\w*|otsa|puudujää\w*|prognoos\w*)\b)|\blikviidsusprognoos\w*|\brahavooprognoos\w*|"
           r"\b(can|could|able to|manage to|afford to)\b(?! you\b).*\bpay\b.*\b(all|everything|our|bills|next|coming)\b|"
           r"^(?=.*\b(jõuame|suudame|saame|jaksame)\b)(?=.*\b(maksta|tasuda)\b).*\b(kõik|arved|järgmis\w*|lähi\w*)\b")
_WEAK = (rf"^(?=.*{_MONEY})(?=.*\b(next|coming|upcoming|ahead|will (we|i|there)|(in|after) (\d+|two|three|four|a few) weeks|"
         r"järgmis\w*|lähi\w*|tuleva\w*|ettepoole|nädala pärast)\b)")
_SIDE = (r"\b(pay|paying|paid|payments?|owe[sd]?|owing|who|whom|which|overdue|due|suppliers?|customers?|receive|collect|com(e|es|ing) in|"
         r"kes|kellele|kellelt|mill\w*|maks\w*|tasu\w*|laeku\w*|tarnija\w*|klien\w*|tähta\w*|sisse)\b|võl[ag]")
_OTHER = (r"\b(how (do|to|can|should) (i|we|you)|how to|reports?|statements?|budgets?|invoices? \d+|cash (invoices?|sales?|register|desk|in|out)|"
          r"lists?|projects?|last|previous|was|were|did|supplier \w*\d+|customer \w*\d+|"
          r"kuidas|eelarve\w*|arve \d+|projekti?\w*|eelmis\w*|oli|olid|kassas)\b|aruan|"
          r"^(?!.*\b(balance|saldo|receipts? and payments?)\b).*\b(receipts? forecasts?|payments? forecasts?|laekumis\w* prognoos\w*|maks\w* prognoos\w*)\b")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    if re.search(_OTHER, own):
        return False
    # A question about one side only (what do we pay, who owes us) stays with the open invoices.
    return bool(re.search(_STRONG, own) or not re.search(_SIDE, own) and re.search(f"{_STRONG}|{_WEAK}", text))


def _text(language, key, **values):
    return say(language, "cmp.ahead." + key, **values)


def entry(make, rid):
    spec = {"weeks": dict(type="integer", label=" / ".join(_text(lang, "spec.weeks") for lang in ("en", "et")))}
    return make(rid, "modNL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), f"{_STRONG}|{_WEAK}", spec)


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def headings(language, spec):
    return [_text(language, k) for k in ("period", "in", "out", "after", "most_in", "most_out")]


def check_spec(spec, language, today):
    try:
        if not 1 <= _days(spec.get("weeks", 4)) <= MOST:
            raise ValueError
    except ValueError:
        raise reports.SpecError(_text(language, "bad", most=MOST)) from None


def _weeks(today, count):
    """Monday to Sunday. The first one starts today; the last one ends at least `count` full weeks from today."""
    last, weeks = today + timedelta(days=7 * count - 1), []
    while today <= last:
        end = today + timedelta(days=6 - today.weekday())
        weeks.append((today.isoformat(), end.isoformat()))
        today = end + timedelta(days=1)
    return weeks


def _open(rows, who, name, credits):
    """What each open invoice still brings or takes: (due date, contact, amount, invoice). Credit notes carry a minus sign in
    Books. They and the prepayments pay for the earliest invoices of the same contact, whatever their own date is."""
    credits = Counter(credits)
    for r in rows:
        if (value := _value(r, "BookRVal")) < 0:
            credits[r.get(who, "")] -= value
    given, left = sum(credits.values(), _ZERO), []
    for r in sorted((r for r in rows if _value(r, "BookRVal") > 0), key=lambda r: r.get("DueDate") or "~"):
        value, contact = _value(r, "BookRVal"), r.get(who, "")
        used = min(value, max(_ZERO, credits[contact]))
        credits[contact] -= used
        if value > used:
            left.append((r.get("DueDate", ""), r.get(name) or contact, value - used, r))
    unused = sum(credits.values(), _ZERO)
    return left, given - unused, unused


def _ordered(rows, base, names):
    """Payments sent to the bank and not confirmed: Books has taken them off the open invoices, but not yet off the bank account."""
    counted, other, numbers = [], Counter(), []
    for r in (r for lines in rows for r in lines):
        value = _value(r, "BankVal")
        if (r.get("OrderedFlag") != "1" or "1" in (r.get("DoneFlag"), r.get("Invalid"), r.get("RejectedFlag"))
                or r.get("ovst", "0") not in ("", "0") or not value):
            continue
        if (currency := r.get("BankCurncy") or base) == base:
            counted.append(("", names.get(r.get("VECode", ""), r.get("VECode", "")), value, r))
            numbers.append(r.get("SerNr", ""))
        else:
            other[currency] += value
    return counted, other, list(dict.fromkeys(numbers))


def _bank(reader, language, hr_gate):
    """The same balance as the month overview and find_records on PMBlock. (answer or None, why not)"""
    from .month_overview import _Overview

    overview = _Overview(reader, {}, language, hr_gate)
    before, token = len(overview.notes), reports.propagate_stops.set(True)
    try:
        bank = overview.part(overview.text("money"), overview.bank)
    finally:
        reports.propagate_stops.reset(token)
    if bank and bank["accounts"]:
        return bank, ""
    return None, " ".join(overview.notes[before:])


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    title, unread = text("name"), []

    def read(label, register, fields, period=None, lines=""):
        rows = _read(reader, register, fields, {}, language, hr_gate, period, lines=lines, filters={})
        if rows is None:
            unread.append(say(language, "cmp." + label))
        return rows

    base = next((r["BaseCur1"] for r in read("month.base", "BaseCurBlock", "BaseCur1") or [] if r.get("BaseCur1")), "")

    def money(value):
        return f"{amount_text(language, value)} {base}".rstrip()

    sales = read("wait.ARVc", "ARVc", "InvoiceNr CustCode CustName DueDate BookRVal ARCurncyCode")
    bills = read("wait.APVc", "APVc", "VECode VEName DueDate BookRVal CurncyCode")
    if sales is None or bills is None:          # half of the invoices would give a wrong balance
        return title, [], [text("no_table", names=", ".join(unread))]
    prepaid = Counter()
    for r in read("year.prepayments", "ARPayVc", "CUPNr CustCode BookRVal") or []:
        prepaid[r.get("CustCode", "")] += _value(r, "BookRVal")
    payments = read("wait.OPVc", "OPVc", "DoneFlag SerNr OrderedFlag Invalid RejectedFlag", "0:0",
                    "VECode BankCurncy BankVal ovst") or []
    bank, why = _bank(reader, language, hr_gate)
    start = Decimal(str(bank["total"])).quantize(Decimal("0.01")) if bank else _ZERO

    income, in_used, in_unused = _open(sales, "CustCode", "CustName", prepaid)
    costs, out_used, out_unused = _open(bills, "VECode", "VEName", {})
    sent, sent_other, numbers = _ordered(payments, base, {r.get("VECode", ""): r["VEName"] for r in bills if r.get("VEName")})
    weeks = _weeks(today, _days(spec.get("weeks", 4)))
    day, until = today.isoformat(), weeks[-1][1]

    periods = [(text("sent"), text("when_sent"), [], sent)] if sent else []
    periods.append((text("overdue"), text("when_overdue"), *([i for i in side if "" < i[0] < day] for side in (income, costs))))
    for first, last in weeks:
        label = f"{_show(first)} – {_show(last)}"
        periods.append((label, label, *([i for i in side if first <= i[0] <= last] for side in (income, costs))))

    def total(items):
        return sum((i[2] for i in items), _ZERO)

    def most(items):
        by, names = Counter(), {}
        for _, name, value, r in items:         # two companies can have the same name
            code = r.get("CustCode") or r.get("VECode", "")
            by[code] += value
            names[code] = name
        return "".join(f"{names[code]}: {amount_text(language, value)}" for code, value in by.most_common(1))

    rows, balance, late = [], start, total(periods[bool(sent)][2])
    points, careful = [(start, text("today"))], [(start, text("today"))]
    for n, (label, when, come, go) in enumerate(periods):
        balance += total(come) - total(go)
        points.append((balance, when))
        careful.append((balance - (late if n >= bool(sent) else 0), when))
        rows.append((label, float(total(come)), float(total(go)), float(balance) if bank else "", most(come), most(go)))

    def lowest(points):
        low, when = min(points, key=lambda p: p[0])
        return dict(low=money(low), when=when)

    notes = [text("sum", start=money(start), **lowest(points)) if bank else text("no_balance", why=why, **lowest(points)).replace("  ", " ")]
    if late:
        notes.append(text("without", overdue=money(late), **lowest(careful)))
    if unread:
        notes.append(say(language, "cmp.deliver.unread", names=", ".join(unread)))
    if bank:
        for key, known in (("accounts", True), ("no_balance", False)):
            if accounts := [r["account"] for r in bank["accounts"] if (r["balance"] is not None) == known]:
                notes.append(say(language, "cmp.month." + key, accounts=", ".join(accounts)))
    if sent:
        notes.append(text("sent_note", n=", ".join(numbers[:5]) + (" …" if len(numbers) > 5 else "")))
    if sent_other:
        notes.append(text("sent_other", amounts=", ".join(f"{amount_text(language, v)} {c}".rstrip() for c, v in sorted(sent_other.items()))))
    if in_used or out_used:
        notes.append(text("credits", customers=money(in_used), suppliers=money(out_used)))
    if in_unused or out_unused:
        notes.append(text("unused", customers=money(in_unused), suppliers=money(out_unused)))
    foreign = Counter(code for side, field in ((income, "ARCurncyCode"), (costs, "CurncyCode")) for i in side
                      if "" < i[0] <= until and (code := i[3].get(field)) and base and code != base)
    if foreign:
        notes.append(text("foreign", items=", ".join(f"{code}: {n}" for code, n in sorted(foreign.items())), base=base))
    for key, chosen in (("undated", lambda day: not day), ("later", lambda day: day > until)):
        come, go = (total(i for i in side if chosen(i[0])) for side in (income, costs))
        if come or go:
            notes.append(text(key, until=_show(until), come=money(come), go=money(go)))
    return title, rows, [*notes, text("basis"), text("limits")]
