"""Which customers pay late, by how many days, and is it getting worse?

Design: docs/superpowers/specs/2026-12-25-1.0.87-design.md, part A. Days late = receipt date minus due date: plus is late,
minus is early. The receipt history report prints the opposite sign.
"""
import re
from calendar import monthrange
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import ROUND_HALF_UP, Decimal
from functools import partial
from typing import NamedTuple

from . import dates, reports
from .comparison_texts import amount_text, decimal_sign, say
from .ledger_check import _value
from .money_ahead import _open
from .year_check import _read, _show, _valid

ID = "MCP/payment-habits"
FEW = 3                         # fewer payments prove no habit
_BEFORE = timedelta(days=92)    # most invoices are paid within three months; the older ones get a read of their own
_DATES = ("sStartDate", "sEndDate")
_INVOICE = "PayDate CurncyCode InvType Invalid Sum4 BaseSum4"

_PAYS = r"(pay(s|ing|ments?|ers?)?|paid|maks(ab|avad|is|id|sid|ta|tud|nud|mi\w*|ja\w*|e|ed|ete)|tasu(b|vad|s|sid|da|nud|mi\w*|ti|takse)?|laeku\w*)"
_LATE = (r"(late|lateness|delay\w*|slow(ly|er|est)?|on time|in time|(later|earlier) than|(after|before|past) (the |their |its )?due( date)?|"
         r"hilja|hiljem|hiljaks|hiline\w*|viivit\w*|õige(l ajal|aegselt)|aeglas\w*|(pärast|enne|peale) tähta\w*|üle tähtaja|tähtajaks|tähtajal)")
_ASKED = (rf"\b{_PAYS}\b.*\b{_LATE}\b|\b{_LATE}\b.*\b{_PAYS}\b|"
          r"\bpay(ment|ing) (discipline|habits?|behaviou?r|moral\w*)\b|\b(good|bad|best|worst|reliable|poor|slow\w*)[ -]pay(ers?|ing)\b|"
          r"\bmakse(distsipliin|harjumus|käitumi|moraal)\w*|\b(hal[bv]\w*|kehv\w*|hea\w*|parim\w*|korrali\w*) maksja\w*")
_OTHER = (r"\b((?<!are )(?<!get )we (\w+ )?(pay|paid|paying)|our (own )?payments?|suppliers?|vendors?|purchas\w*|ow(es?|ed|ing)|salar\w*|wages|payroll|tax(es)?|vat|"
          r"interest|remind\w*|fees?|fines?|penalt\w*|discounts?|orders?|deliver\w*|enough|forecast\w*|cash|how (do|to|can|should) (i|we|you)|"
          r"(can|may) (i|we|they|customers?) pay|unconfirmed|"
          r"maksame|tasume|(oleme|me) (\w+ ){0,3}(maksnud|tasunud)|maksime|tasusime|tarnija\w*|ostuarve\w*|viivis\w*|intress\w*|meeldetuletus\w*|palk|palga\w*|maksud|maksuamet\w*|"
          r"käibemaks\w*|kuidas|(saa[nb]|saavad|võib) (\w+ ){0,2}(maksta|tasuda)|tellimus\w*|lähet\w*|võlgu|piisa\w*|jätku\w*|raha(voo\w*)?|kinnitamata|allahindlus\w*)\b|"
          r"\b(invoice|arve(t|st|l|le|lt)?) (no\.? ?|nr\.? ?)?\d")


class Payment(NamedTuple):
    customer: str
    name: str
    invoice: str
    days: int           # after the due date; minus = before it
    value: Decimal      # in the base currency
    day: date


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return bool(re.search(_ASKED, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.pays." + key, **values)


def entry(make, rid):
    spec = {key: dict(type="date" if key in _DATES else "string", label=" / ".join(_text(lang, "spec." + key) for lang in ("en", "et")))
            for key in (*_DATES, "customer")}
    doc = make(rid, "modSL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _ASKED, spec)
    doc["verified"]["spec"] = {}
    return doc


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def headings(language, spec):
    return [say(language, "cmp.column.customer"), say(language, "cmp.column.customer_name"),
            *(_text(language, k) for k in ("invoices", "late", "average", "recent", "earlier", "overdue", "oldest")),
            say(language, "cmp.lasts.remark")]


def _year_before(day):
    year = day.year - 1
    return date(year, day.month, min(day.day, monthrange(year, day.month)[1])) + timedelta(days=1)


def _period(spec, today):
    end = date.fromisoformat(spec["sEndDate"]) if "sEndDate" in spec else today
    return date.fromisoformat(spec["sStartDate"]) if "sStartDate" in spec else _year_before(end), end


def check_spec(spec, language, today):
    if any(not isinstance(v, str) or not dates.is_iso_day(v) or not _valid(v) for k, v in spec.items() if k in _DATES):
        raise reports.SpecError(say(language, "cmp.twice.bad"))
    start, end = _period(spec, today)
    if start > end or start > today:
        raise reports.SpecError(say(language, "cmp.twice.bad"))
    if "customer" in spec and not str(spec["customer"]).strip():
        raise reports.SpecError(say(language, "cmp.goods.bad", field=say(language, "cmp.column.customer")))


def _invoices(read, numbers, first, last):
    """{invoice number: its row}. An invoice can be much older than its payment: what the first read does not have is read
    by number, all in one read."""
    rows = read("IVVc", "InvDate SerNr " + _INVOICE, f"{(first - _BEFORE).isoformat()}:{last.isoformat()}")
    if rows is None:
        return None
    found = {r.get("SerNr"): r for r in rows}
    if older := sorted(int(n) for n in numbers - found.keys()):
        found |= {r.get("SerNr"): r for r in read("IVVc", "SerNr " + _INVOICE, f"{older[0]}:{older[-1]}") or []}
    return found


def _base_value(value, invoice, base):
    """At the rate of the invoice, so that a payment weighs the same as the invoice it pays."""
    if total := _value(invoice, "Sum4"):
        if in_base := _value(invoice, "BaseSum4"):
            return value * in_base / total
    return value if invoice.get("CurncyCode", "") in ("", base) else None


def payments(read, start, end, base, customer=""):
    """(payments of invoices, what is left out and how often, {invoice on an unconfirmed receipt}), or None when the
    receipts or the invoices cannot be read."""
    receipts = read("IPVc", "TransDate SerNr OKFlag Invalid", f"{start.isoformat()}:{end.isoformat()}",
                    "InvoiceNr CustCode CustName InvVal stp ovst")
    if receipts is None:
        return None
    out, waiting, rows = Counter(), set(), []
    for r in (r for lines in receipts for r in lines):
        if customer and r.get("CustCode", "").casefold() != customer.casefold():
            continue
        if r.get("Invalid") == "1" or r.get("ovst", "0") not in ("", "0"):
            continue
        if r.get("OKFlag") != "1":
            out["unconfirmed"] += 1
            waiting.add(r.get("InvoiceNr"))
        elif r.get("stp") != "1":           # a discount, a write-off, a bank fee
            out["other"] += 1
        elif not r.get("InvoiceNr"):
            out["account"] += 1
        else:
            rows.append(r)
    if not rows:
        return [], out, waiting
    days = [date.fromisoformat(r["TransDate"]) for r in rows]
    invoices = _invoices(read, {r["InvoiceNr"] for r in rows}, min(days), max(days))
    if invoices is None:
        return None
    paid = []
    for r, day in zip(rows, days):
        invoice, value = invoices.get(r["InvoiceNr"]), _value(r, "InvVal")
        if invoice is None:
            out["missing"] += 1
        elif invoice.get("InvType") == "3" or invoice.get("Invalid") == "1" or value <= 0:
            out["refund"] += 1
        elif not invoice.get("PayDate"):
            out["undated"] += 1
        elif (value := _base_value(value, invoice, base)) is None:
            out["rate"] += 1
        else:
            late = (day - date.fromisoformat(invoice["PayDate"])).days
            paid.append(Payment(r.get("CustCode", ""), r.get("CustName", ""), r["InvoiceNr"], late, value, day))
    return paid, out, waiting


def average(paid, step="0.1"):
    """Days after the due date, a big payment counts more. None without a payment."""
    total = sum(p.value for p in paid)
    return (sum(p.days * p.value for p in paid) / total).quantize(Decimal(step), ROUND_HALF_UP) if total else None


def usual_delay(read, today, base):
    """A function: how many whole days after the due date this customer usually pays, never minus. The average of all stands
    for a customer with few payments. None when it cannot be read, or when nothing was paid in the last 12 months."""
    found = payments(read, _year_before(today), today, base)
    if not found or not found[0]:
        return None
    by = defaultdict(list)
    for p in found[0]:
        by[p.customer].append(p)
    everyone = max(0, int(average(found[0], "1")))
    own = {code: max(0, int(average(paid, "1"))) for code, paid in by.items() if len(paid) >= FEW}
    return lambda code: own.get(code, everyone)


def _split(paid, recent):
    return [p for p in paid if p.day < recent], [p for p in paid if p.day >= recent]


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    title, unread, unreadable = text("name"), [], {"ARPayVc": "cmp.year.prepayments", "BaseCurBlock": "cmp.month.base"}

    def read(register, fields, span=None, lines=""):
        rows = _read(reader, register, fields, {}, language, hr_gate, span, lines=lines, filters={})
        if rows is None:
            unread.append(say(language, unreadable.get(register, "cmp.wait." + register)))
        return rows

    start, end = _period(spec, today)
    recent = end - timedelta(days=((end - start).days + 1) // 4 - 1)
    customer = str(spec.get("customer", "")).strip()
    period = dict(start=_show(start.isoformat()), end=_show(end.isoformat()))
    base = next((r["BaseCur1"] for r in read("BaseCurBlock", "BaseCur1") or [] if r.get("BaseCur1")), "")
    found = payments(read, start, end, base, customer)
    if found is None:
        return title, [], [text("no_table", names=", ".join(unread))]
    paid, out, waiting = found
    ours = lambda r: not customer or r.get("CustCode", "").casefold() == customer.casefold()
    plain = customer if re.fullmatch(r"[^:,%]+", customer) else ""         # one customer: only their open invoices are read
    sales = read("ARVc", ("CustCode InvoiceNr" if plain else "InvoiceNr CustCode") + " CustName DueDate BookRVal",
                 f"{plain}:{plain}" if plain else None)
    prepaid = Counter()
    for r in read("ARPayVc", "CUPNr CustCode BookRVal") or []:
        prepaid[r.get("CustCode", "")] += _value(r, "BookRVal")

    def money(value):
        return f"{amount_text(language, value)} {base}".rstrip()

    def when(days):
        key = "after" if days > 0 else "before" if days < 0 else "on"
        return text(key, n=decimal_sign(language, str(abs(days))))

    # Credit notes and prepayments pay for the earliest invoices, as in the answer about the money of the next weeks.
    open_invoices, credits, _ = _open([r for r in sales or [] if ours(r)], "CustCode", "CustName", prepaid if not customer else
                                      {code: value for code, value in prepaid.items() if code.casefold() == customer.casefold()})
    by, overdue, names = defaultdict(list), defaultdict(list), {}
    for due, name, value, r in open_invoices:
        if "" < due < today.isoformat():
            overdue[r.get("CustCode", "")].append((due, value, r.get("InvoiceNr")))
            names[r.get("CustCode", "")] = name
    for p in paid:
        by[p.customer].append(p)
        names[p.customer] = p.name or names.get(p.customer, p.customer)

    table = []
    for code in {**by, **overdue}:
        mine, late_now = by.get(code, []), overdue.get(code, [])
        parts = _split(mine, recent)
        before, now = map(average, parts)
        remarks = []
        if not mine:
            remarks.append(text("nothing"))
        elif min(map(len, parts)) < FEW:
            remarks.append(text("too_few"))
        elif now - before >= 1:
            remarks.append(text("later", n=decimal_sign(language, str(now - before))))
        elif before - now >= 1:
            remarks.append(text("sooner", n=decimal_sign(language, str(before - now))))
        if any(number in waiting for _, _, number in late_now):
            remarks.append(text("waiting"))
        table.append(dict(
            code=code, paid=len({p.invoice for p in mine}), late=len({p.invoice for p in mine if p.days > 0}), average=average(mine),
            now=now, before=before, overdue=sum((value for _, value, _ in late_now), Decimal(0)),
            oldest=min((due for due, _, _ in late_now), default=""), remark="; ".join(remarks)))
    table.sort(key=lambda r: (-r["overdue"], -(r["average"] if r["average"] is not None else 0), r["code"]))

    def number(value):
        return "" if value is None else float(value)

    rows = [(r["code"], names[r["code"]], r["paid"], r["late"], *(number(r[k]) for k in ("average", "now", "before")),
             "" if sales is None else float(r["overdue"]), (today - date.fromisoformat(r["oldest"])).days if r["oldest"] else "", r["remark"])
            for r in table]

    def who(r):
        return f"{names[r['code']]} ({r['code']})"

    payers, owing = [r for r in table if r["paid"]], [r for r in table if r["overdue"]]
    silent = [r for r in owing if not r["paid"]]
    if customer:
        notes = [text("one", who=who(r), days=when(r["average"]), n=r["paid"], late=r["late"]) for r in payers]
        notes = notes or [text("one_nothing", who=who(table[0]) if table else customer, **period)]
        if owing:
            notes.append(text("one_overdue", amount=money(owing[0]["overdue"]), day=_show(owing[0]["oldest"])))
        elif sales is not None:
            notes.append(text("one_clear"))
    else:
        notes = [text("sum", late=sum(r["average"] > 0 for r in payers), n=len(payers), days=when(average(paid))) if paid else
                 text("none", **period)]
        if latest := sorted((r for r in payers if r["average"] > 0), key=lambda r: -r["average"])[:3]:
            notes.append(text("latest", names="; ".join(f"{who(r)}, {when(r['average'])}" for r in latest)))
        if owing:
            worst = owing[0]
            notes.append(text("worst", who=who(worst), amount=money(worst["overdue"]), day=_show(worst["oldest"]),
                              how=text("how", days=when(worst["average"])) if worst["paid"] else text("how_nothing")))
        if silent:
            notes.append(text("silent", n=len(silent), amount=money(sum(r["overdue"] for r in silent))))
    if paid:
        parts = _split(paid, recent)
        before, now = map(average, parts)
        if min(map(len, parts)) < FEW:
            notes.append(text("trend_few", day=_show(recent.isoformat()), few=FEW))
        else:
            key = "trend_later" if now - before >= 1 else "trend_sooner" if before - now >= 1 else "trend_same"
            notes.append(text(key, day=_show(recent.isoformat()), now=when(now), before=when(before)))
    if unread:
        notes.append(say(language, "cmp.deliver.unread", names=", ".join(dict.fromkeys(unread))))
    if out:
        notes.append(text("left_out", items="; ".join(f"{text('out.' + key)}: {n}" for key, n in out.most_common())))
    if credits and owing:
        notes.append(text("credits"))
    return title, rows, [*notes, text("basis", **period), text("limits")]
