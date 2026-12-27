"""Money ahead: the bank and cash balance of today, then the open invoices by due date, week by week.

Rules: docs/superpowers/specs/2026-12-25-1.0.86-design.md, part D. Start + everything in - everything out = the last balance.
"""
import re
from collections import Counter
from datetime import date, timedelta
from decimal import Decimal
from functools import partial

from . import control, erp, records, reports, supplier_prepayments
from .comparison_texts import amount_text, say
from .ledger_check import _value
from .quotations import _days
from .year_check import _read, _show, _valid, time_limit

ID = "MCP/money-ahead"
MOST = 13
_HABIT_SECONDS = 15         # how late customers usually pay is an extra: the answer does not wait long for it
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


_SIDES = {"ARVc": "InvoiceNr CustCode CustName DueDate BookRVal ARCurncyCode", "APVc": "VECode VEName DueDate BookRVal CurncyCode"}
_BY_DUE_DATE = {register: " ".join(["DueDate", *(f for f in fields.split() if f != "DueDate")]) for register, fields in _SIDES.items()}
_YEAR = timedelta(days=365)
_OLD_SECONDS = 20       # for the older invoices of each side
_OLD_MOST = 50_000      # and when there are clearly more of them, the reading does not start: 5,000 take two seconds on a big company
_SAMPLE = 500


def _by_due_date(read, register, today):
    """(invoices, the first due date they cover): for a company with too many open invoices for one read. What falls due from
    today on comes first, then the overdue ones of the last year. None: the first part could not be read."""
    fields = _BY_DUE_DATE[register]
    rows, day = read(register, fields, period=today.isoformat() + ":"), today
    if rows is not None:
        year = read(register, fields, period=f"{(today - _YEAR).isoformat()}:{(today - timedelta(days=1)).isoformat()}")
        if year is not None:
            rows, day = rows + year, today - _YEAR
    return rows, day


def _too_many(read, register, sample, day):
    """The pace of the oldest due dates, over the whole time until `day`. Old invoices that were brought over at once have a few
    due dates too: so the pace in the middle of the time must say the same."""
    def pace(rows, start):
        dates = [date.fromisoformat(r["DueDate"]) for r in rows if _valid(r.get("DueDate"))]
        return bool(dates) and len(dates) * (day - start(dates)).days > _OLD_MOST * ((dates[-1] - dates[0]).days + 1)
    if not pace(sample, lambda dates: dates[0]):
        return False
    first = next(date.fromisoformat(r["DueDate"]) for r in sample if _valid(r.get("DueDate")))
    middle = first + (day - first) / 2
    later = read(register, _BY_DUE_DATE[register], period=f"{middle.isoformat()}:{(day - timedelta(days=1)).isoformat()}", first=_SAMPLE)
    return later is None or len(later) == _SAMPLE and pace(later, lambda _: first)


def far_too_many(read, register, today):
    """So many open invoices are older than a year that an answer with a part of the time cannot read them all."""
    day = today - _YEAR
    try:
        sample = read(register, _BY_DUE_DATE[register], period=f":{(day - timedelta(days=1)).isoformat()}", first=_SAMPLE)
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        return False
    return sample is not None and len(sample) == _SAMPLE and _too_many(read, register, sample, day)


def _older(reader, read, register, day):
    """The open invoices due before this day and those without a due date, or None when there is no time for all of them."""
    span = f":{(day - timedelta(days=1)).isoformat()}"
    try:
        with time_limit(reader, _OLD_SECONDS):
            sample = read(register, _BY_DUE_DATE[register], period=span, first=_SAMPLE)
            if sample is None or len(sample) < _SAMPLE:
                return sample
            return None if _too_many(read, register, sample, day) else read(register, _BY_DUE_DATE[register], period=span)
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        return None


def _slower(reader, language, hr_gate, today, base, income, points):
    """The points of the balance when customers pay as late as they usually do, and what could not be read. Nothing comes before
    its due date. `points`: (balance, when, last day), and the last day is empty before any invoice is paid."""
    from . import payment_habits

    quick, unread = type(reader)(reader.session, records._now(), seconds=min(_HABIT_SECONDS, reader.remaining())), []

    def read(register, fields, period, lines=""):
        rows = _read(quick, register, fields, {}, language, hr_gate, period, lines=lines, filters={})
        if rows is None:
            unread.append(say(language, "cmp.wait." + register))
        return rows

    delay = payment_habits.usual_delay(read, today, base)
    if unread or delay is None:
        return [], unread
    comes = [(due, (date.fromisoformat(due) + timedelta(days=delay(r.get("CustCode", "")))).isoformat(), value)
             for due, _, value, r in income if due]
    return [(balance - sum(value for due, day, value in comes if due <= last < day), when) for balance, when, last in points], []


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    title, unread = text("name"), []
    reader.unread = unread

    def read(label, register, fields, period=None, lines=""):
        rows = _read(reader, register, fields, {}, language, hr_gate, period, lines=lines, filters={})
        if rows is None:
            unread.append(say(language, "cmp." + label))
        return rows

    base = next((r["BaseCur1"] for r in read("month.base", "BaseCurBlock", "BaseCur1") or [] if r.get("BaseCur1")), "")

    def money(value):
        return f"{amount_text(language, value)} {base}".rstrip()

    quiet = partial(_read, reader, spec={}, language=language, hr_gate=hr_gate, filters={})
    invoices, since = {}, {}        # since: the first due date read, for a side with too many open invoices
    for register, fields in _SIDES.items():
        invoices[register] = quiet(register, fields, record_cap=records.READ_CAP)
        if invoices[register] is None:
            invoices[register], since[register] = _by_due_date(quiet, register, today)
    if None in invoices.values():               # half of the invoices would give a wrong balance
        return title, [], [text("no_table", names=", ".join(say(language, "cmp.wait." + r) for r, rows in invoices.items() if rows is None))]
    prepaid = Counter()
    for r in read("year.prepayments", "ARPayVc", "CUPNr CustCode BookRVal") or []:
        prepaid[r.get("CustCode", "")] += _value(r, "BookRVal")
    payments = read("wait.OPVc", "OPVc", "DoneFlag SerNr OrderedFlag Invalid RejectedFlag", "0:0",
                    "VECode BankCurncy BankVal ovst") or []
    bank, why = _bank(reader, language, hr_gate)
    start = Decimal(str(bank["total"])).quantize(Decimal("0.01")) if bank else _ZERO
    for register in [*since]:                   # last, because it can take long
        if (older := _older(reader, quiet, register, since[register])) is not None:
            invoices[register] += older
            del since[register]
    reader.cut = bool(since)
    sales, bills = invoices.values()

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

    ends = [""] * (1 + bool(sent)) + [(today - timedelta(days=1)).isoformat()] + [last for _, last in weeks]
    slower, slower_unread = ([], []) if reader.brief else _slower(
        reader, language, hr_gate, today, base, income, [(*p, last) for p, last in zip(points, ends)])

    reader.points = points, careful, slower
    if slower_unread:
        reader.cut = True

    notes = [text("sum", start=money(start), **lowest(points)) if bank else text("no_balance", why=why, **lowest(points)).replace("  ", " ")]
    if late:
        notes.append(text("without", overdue=money(late), **lowest(careful)))
    if slower:
        notes.append(text("slower", **lowest(slower)))
    if slower_unread:
        notes.append(text("slower_unread", names=", ".join(dict.fromkeys(slower_unread))))
    for oldest in sorted(set(since.values())):
        notes.append(text("old", day=_show(oldest.isoformat()), names=", ".join(say(language, "cmp.wait." + r) for r in since if since[r] == oldest)))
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
    if not reader.brief:
        advances = supplier_prepayments.read(reader, hr_gate, day)
        if advances:
            notes.append(f"{say(language, 'cmp.supplier.unused')}: {money(sum(advances.values()))}.")
    foreign = Counter(code for side, field in ((income, "ARCurncyCode"), (costs, "CurncyCode")) for i in side
                      if "" < i[0] <= until and (code := i[3].get(field)) and base and code != base)
    if foreign:
        notes.append(text("foreign", items=", ".join(f"{code}: {n}" for code, n in sorted(foreign.items())), base=base))
    for key, chosen in (("undated", lambda day: not day), ("later", lambda day: day > until)):
        come, go = (total(i for i in side if chosen(i[0])) for side in (income, costs))
        if come or go:
            notes.append(text(key, until=_show(until), come=money(come), go=money(go)))
    return title, rows, [*notes, text("basis"), text("limits")]
