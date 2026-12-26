"""Whom to remind about overdue invoices today, and what the reminder can say. Nothing is sent and nothing is written.

Design: docs/superpowers/specs/2026-12-25-1.0.88-design.md, part A. The marks are on the invoices, the row is for the customer:
an invoice that must not be reminded, or that is on an unconfirmed receipt, stays out of the reminder of its customer.
"""
import re
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal
from functools import partial

from . import money_ahead, payment_habits, records, reports, unconfirmed_payments
from .comparison_texts import amount_text, say
from .ledger_check import _value
from .money_ahead import _open
from .quotations import _days
from .year_check import _read, _show, _valid, time_limit

ID = "MCP/payment-reminders"
LATELY = 7              # days: a new reminder so soon after the last one only annoys
_ADVICE = ("remind", "mail", "confirm", "lately", "not")        # the order of the rows; the first two get a reminder
_NAMED = 5              # invoice numbers in one remark
_LETTERS, _INVOICES, _ONE = 10, 25, 200       # reminders in one answer, invoices in each, invoices when one customer was asked
_READS, _NEAR = 20, 500         # reads of the invoices, and the gap in the numbers that is worth a read of its own
_HABIT_SECONDS = 15
_ZERO = Decimal(0)

_ASKED = (r"^(?=.*\b(remind\w*|dunning|\w*meeldetuletus\w*|märgukir\w*|võlatea\w*|võla (?:kohta|pärast) kir[ij]\w*|meelde (ma |me )?(tuletada|tuletatud|tuletama)|tuleta\w* meelde)\b)"
          r"(?=.*\b(who|whom|which|customers?|clients?|debtors?|overdue|unpaid|invoices?|payments?|pay|ow(e|es|ed|ing)|today|letters?|"
          r"kes|keda|kellele|kellel|mill\w*|klien\w*|võlg\w*|võla\w*|arve\w*|maks\w*|tasu\w*|täna)\b)|"
          r"\bchas(e|ing)\b.*\b(pay\w*|money|debts?|overdue|unpaid|invoices?)\b|\b(overdue|unpaid|debt\w*|payments?)\b.*\bto chase\b")
_OTHER = (r"\b(how (do|to|can|should) (i|we|you)|remind (me|us)|reminded (me|of)|(can|does|will) books|automatic\w*|where|"
          r"not (to )?(remind|send)|unconfirmed|not confirmed|receipts?|laekumi\w*|suppliers?|vendors?|purchas\w*|orders?|deliver\w*|quotations?|quotes?|offers?|contracts?|"
          r"activit\w*|tasks?|meetings?|texts?|templates?|settings?|levels?|invoice (no\.? ?)?\d+|"
          r"kuidas|kus|ei tohi|kinnitamata|automaat\w*|tuleta mulle|tarnija\w*|ostu\w*|tellimus\w*|lähet\w*|pakkumi\w*|leping\w*|"
          r"tegevus\w*|ülesan\w*|kohtumi\w*|\w*tekst\w*|\w*mall\w*|seadistus\w*|\w*tase\w*|arve(t|le|l)? (nr\.? ?)?\d+)\b")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return bool(re.search(_ASKED, text)) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.remind." + key, **values)


def _label(language, field):
    return say(language, ("cmp.pays.spec." if field == "customer" else "cmp.remind.spec.") + field)


def entry(make, rid):
    spec = {key: dict(type=kind, label=" / ".join(_label(lang, key) for lang in ("en", "et")))
            for key, kind in (("customer", "string"), ("days", "integer"))}
    doc = make(rid, "modSL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _ASKED, spec)
    doc["verified"]["spec"] = {}
    return doc


def excel_spec(field, value, language):
    return _label(language, field), value


def headings(language, spec):
    return [say(language, "cmp.column.customer"), say(language, "cmp.column.customer_name"), _text(language, "advice"),
            _text(language, "ask"), say(language, "cmp.pays.overdue"), _text(language, "invoices"), say(language, "cmp.pays.oldest"),
            *(_text(language, k) for k in ("usual", "last", "waiting", "email", "language")), say(language, "cmp.lasts.remark")]


def check_spec(spec, language, today):
    try:
        if _days(spec.get("days", 1)) < 1:
            raise ValueError
    except ValueError:
        raise reports.SpecError(_text(language, "bad")) from None
    if "customer" in spec and not str(spec["customer"]).strip():
        raise reports.SpecError(say(language, "cmp.goods.bad", field=say(language, "cmp.column.customer")))


def _on(row, field):
    return row.get(field, "0") not in ("", "0")


def _spans(numbers):
    """Few reads for all these numbers: one old invoice must not make us read every invoice since then."""
    found = sorted({int(n) for n in numbers if n.isdecimal()})
    wide = sorted((i for i in range(1, len(found)) if found[i] - found[i - 1] > _NEAR), key=lambda i: found[i - 1] - found[i])
    cuts = [0, *sorted(wide[:_READS - 1]), len(found)]
    return [f"{found[a]}:{found[b - 1]}" for a, b in zip(cuts, cuts[1:]) if a < b]


def _waiting(rows, base):
    """({invoice: money on unconfirmed receipts, in its own currency}, {customer: money on them without an invoice, base currency})."""
    on, loose = Counter(), Counter()
    for r in rows:
        if r.get("InvoiceNr", "") not in ("", "0"):
            on[r["InvoiceNr"]] += _value(r, "InvVal")
        else:
            loose[r.get("CustCode", "").casefold()] += next(
                (_value(r, side + "Val") for side in ("Bank", "Rec") if r.get(side + "Curncy", "") in ("", base) and _value(r, side + "Val")), _ZERO)
    return on, loose


def _in_base(r, value):
    """Money in the currency of an open invoice, in the base currency at the rate of that invoice."""
    total = _value(r, "RVal")
    return round(value * _value(r, "BookRVal") / total, 2) if total else value


def _last(invoices):
    """(day, level) of the last reminder that Books has on these invoices."""
    return max(((r["LastRemDate"] if _valid(r.get("LastRemDate")) else "", int(max(_ZERO, _value(r, "LastRemndr")))) for r in invoices),
               default=("", 0))


def _own_currency(r, value):
    """The part of an open invoice that is still to pay, in the currency of the invoice."""
    total = _value(r, "BookRVal")
    return (round(_value(r, "RVal") * value / total, 2) if total else value), r.get("ARCurncyCode", "")


def _letter(code, name, card, email, spoken, ask, base):
    totals, invoices = Counter(), []
    for due, value, r in ask:
        amount, currency = _own_currency(r, value)
        totals[currency or base] += amount
        invoices.append(dict(invoice=r.get("OfficialSerNr") or r.get("InvoiceNr"), due=_show(due),
                             amount=f"{amount_text('en', amount)} {currency or base}".rstrip()))
    return dict(customer=code, name=name, **{key: value for key, value in (("contact", card.get("Person")), ("email", email),
                                                                          ("language", spoken)) if value},
                total=", ".join(f"{amount_text('en', v)} {c}".rstrip() for c, v in totals.items()), invoices=invoices)


def ready(letters, codes, spec, receipts_read=True):
    """What the AI needs to write the reminders of the rows that are shown."""
    letters = [x for x in letters if x["customer"] in codes]
    if not letters:
        return None
    most = _ONE if spec.get("customer") else _INVOICES
    shown = [{**x, "invoices": x["invoices"][:most]} | ({"more_invoices": len(x["invoices"]) - most} if len(x["invoices"]) > most else {})
             for x in letters[:_LETTERS]]
    why = ("Offer to write the reminders. When the person wants them: one reminder for each customer below, in the customer's language (a code "
           "of this company; if there is none, ask), with the invoice numbers, due dates and sums from here. Polite, no threats, no interest "
           "or fees unless the person asks. Without an email the person must find the address or call. Nothing has been sent: "
           "the person sends the reminders.")
    if not receipts_read:
        why += " The unconfirmed receipts could not be read: some of these invoices can be paid already. Say so before you write."
    if any("more_invoices" in x for x in shown):
        why += " more_invoices: so many invoices are not listed here. The total has them all." + (
            "" if spec.get("customer") else f" Run this answer with customer to list up to {_ONE}.")
    if len(letters) > _LETTERS:
        why += f" These are the first {_LETTERS} of {len(letters)}. For the others run this answer with customer: " + ", ".join(
            x["customer"] for x in letters[_LETTERS:][:50]) + "."
    return dict(why=why, customers=shown)


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    title, unread = text("name"), []
    reader.unread = unread
    names = {"ARPayVc": "cmp.year.prepayments", "BaseCurBlock": "cmp.month.base", "IPVc": "cmp.pays.out.unconfirmed"}

    def read(register, fields, span=None, lines="", codes=None):
        rows = _read(reader, register, fields, {}, language, hr_gate, span, lines=lines, filters={}, codes=codes)
        if rows is None:
            unread.append(say(language, names.get(register, "cmp.wait." + register)))
        return rows

    def money(value):
        return f"{amount_text(language, value)} {base}".rstrip()

    def listed(numbers):
        return ", ".join(numbers[:_NAMED]) + (" …" if len(numbers) > _NAMED else "")

    def failed():
        return title, [], [text("no_table", names=", ".join(dict.fromkeys(unread)))]

    customer, least = str(spec.get("customer", "")).strip().casefold(), _days(spec.get("days", 1))
    base = next((r["BaseCur1"] for r in read("BaseCurBlock", "BaseCur1") or [] if r.get("BaseCur1")), "")
    plain = customer if re.fullmatch(r"[^:,%]+", customer) else ""         # one customer: only their invoices are read
    fields = ("CustCode InvoiceNr" if plain else "InvoiceNr CustCode") + " CustName DueDate BookRVal RVal ARCurncyCode OfficialSerNr"
    sales = None
    if reader.brief and not plain:          # one topic of many: no time for 100,000 open invoices
        quiet = partial(_read, reader, spec={}, language=language, hr_gate=hr_gate, filters={})
        sales = quiet("ARVc", fields, record_cap=records.READ_CAP)
        if sales is None and money_ahead.far_too_many(quiet, "ARVc", today):
            unread.append(say(language, "cmp.wait.ARVc"))
            return failed()
    if sales is None:
        sales = read("ARVc", fields, f"{plain}:{plain}" if plain else None)
    if sales is None:
        return failed()
    ours = lambda r: not customer or r.get("CustCode", "").casefold() == customer
    prepaid = Counter()
    for r in read("ARPayVc", "CUPNr CustCode BookRVal") or []:
        if ours(r):
            prepaid[r.get("CustCode", "")] += _value(r, "BookRVal")
    # Credit notes and prepayments pay for the earliest invoices, as in the other answers about open invoices.
    unpaid, credits, _ = _open([r for r in sales if ours(r)], "CustCode", "CustName", prepaid)
    overdue = lambda day: _valid(day) and (today - date.fromisoformat(day)).days >= least
    late = [i for i in unpaid if overdue(i[0])]
    owing = {i[3].get("CustCode", "") for i in late}
    covered = sorted({r.get("CustCode", "") for r in sales if ours(r) and _value(r, "BookRVal") > 0 and overdue(r.get("DueDate", ""))} - owing)
    undated = sum(not i[0] for i in unpaid)

    invoices = {}
    for span in _spans(r.get("InvoiceNr", "") for *_, r in late):
        rows = read("IVVc", "SerNr LastRemndr LastRemDate NoRemndrFlag DisputedFlag Invalid eMail LangCode", span)
        if rows is None:            # without the marks a disputed invoice would look like any other
            return failed()
        invoices |= {r.get("SerNr"): r for r in rows}
    late = [i for i in late if not _on(invoices.get(i[3].get("InvoiceNr"), {}), "Invalid")]
    by = defaultdict(list)
    for due, _, value, r in late:
        by[r.get("CustCode", "")].append((due, value, r))
    cards = read("CUVc", "Code RemndrFlag eMail LangCode Person", codes=[*by]) if by else []
    if cards is None:
        return failed()
    cards = {r.get("Code", "").casefold(): r for r in cards}
    waiting = unconfirmed_payments.documents(read, False) if by else []
    on, loose = _waiting(waiting or [], base)

    paid = defaultdict(list)            # an extra: the answer does not wait long for it
    slow = False
    if by and not reader.brief:
        before = len(unread)
        with time_limit(reader, _HABIT_SECONDS):
            found = payment_habits.payments(read, payment_habits._year_before(today), today, base, customer)
        slow = found is None or len(unread) > before
        del unread[before:]
        for p in [] if slow else found[0]:
            paid[p.customer].append(p)

    table, letters = [], []
    for code, due in by.items():
        record = lambda i: invoices.get(i[2].get("InvoiceNr"), {})
        number = lambda i: i[2].get("InvoiceNr", "")
        card, extra, remarks = cards.get(code.casefold()), max(_ZERO, loose[code.casefold()]), []
        marked = [i for i in due if _on(record(i), "NoRemndrFlag")]
        disputed = [i for i in due if _on(record(i), "DisputedFlag") and i not in marked]
        there = [i for i in due if on[number(i)] > 0]
        allowed = [i for i in due if i not in marked and i not in disputed]
        left = [(day, value - (_in_base(r, on[r.get("InvoiceNr", "")]) if on[r.get("InvoiceNr", "")] > 0 else 0), r) for day, value, r in allowed]
        ask = [i for i in left if i[1] > 0]
        rests = {number(i) for i in ask}
        rest = sum((value for _, value, _ in ask), _ZERO)
        day, level = _last(map(record, due))
        recent = [r for r in map(record, ask) if _valid(r.get("LastRemDate")) and (today - date.fromisoformat(r["LastRemDate"])).days <= LATELY]
        newest = [record(i) for i in reversed(ask or due)]
        email = (card or {}).get("eMail") or next((r["eMail"] for r in newest if r.get("eMail")), "")
        spoken = (card or {}).get("LangCode") or next((r["LangCode"] for r in newest if r.get("LangCode")), "")
        off = card is not None and not _on(card, "RemndrFlag")
        advice = ("not" if off or not allowed else "confirm" if rest <= extra else "lately" if recent else "remind" if email else "mail")
        if off:
            remarks.append(text("off"))
        if card is None:
            remarks.append(text("no_card"))
        remarks += [text(key, numbers=listed([*map(number, some)])) for key, some in
                    (("marked", marked), ("disputed", disputed), ("on_receipt", [i for i in there if number(i) not in rests]),
                     ("part", [i for i in there if number(i) in rests])) if some]
        if extra:
            remarks.append(text("loose", amount=money(extra)))
        name, mine = due[-1][2].get("CustName") or code, paid.get(code, [])
        table.append(dict(
            code=code, name=name, advice=advice, ask=rest if advice in _ADVICE[:2] else _ZERO, overdue=sum(v for _, v, _ in due), n=len(due),
            oldest=(today - date.fromisoformat(due[0][0])).days,
            usual=float(payment_habits.average(mine)) if len(mine) >= payment_habits.FEW else "",
            last=" ".join(filter(None, (_show(day), text("level", n=level) if level else ""))),
            waiting=sum((_in_base(i[2], on[number(i)]) for i in there), extra), email=email, language=spoken, remark="; ".join(remarks)))
        if advice in _ADVICE[:2]:
            letters.append((table[-1], _letter(code, name, card or {}, email, spoken, ask, base)))

    order = lambda r: (_ADVICE.index(r["advice"]), -(r["ask"] or r["overdue"]), r["code"])
    table.sort(key=order)
    reader.receipts_read = waiting is not None
    reader.reminders = [letter for _, letter in sorted(letters, key=lambda pair: order(pair[0]))]
    said = {key: text("advice." + key, n=LATELY) for key in _ADVICE}
    rows = [(r["code"], r["name"], said[r["advice"]], float(r["ask"]), float(r["overdue"]), r["n"], r["oldest"], r["usual"], r["last"],
             "" if waiting is None else float(r["waiting"]), r["email"], r["language"], r["remark"]) for r in table]

    if not table:
        notes = [text("none", days=least)]
    else:
        by_advice = Counter(r["advice"] for r in table)
        notes = [text("sum", n=len(letters), ask=money(sum((r["ask"] for r in table), _ZERO)), all=len(table),
                      overdue=money(sum(r["overdue"] for r in table)))]
        if by_advice["mail"]:
            notes.append(text("no_mail", n=by_advice["mail"]))
        others = {key: by_advice[key] for key in _ADVICE[2:] if by_advice[key]}
        if others:
            notes.append(text("others", items="; ".join(f"{said[key]}: {n}" for key, n in others.items())))
    if unread:
        notes.append(say(language, "cmp.deliver.unread", names=", ".join(dict.fromkeys(unread))))
    if table and slow:
        notes.append(text("no_usual"))
    if undated:
        notes.append(text("undated", n=undated))
    if credits and table:
        notes.append(say(language, "cmp.pays.credits"))
    if covered:
        notes.append(text("covered", names=", ".join(covered[:20]) + (" …" if len(covered) > 20 else "")))
    return title, rows, [*notes, *([text("books"), text("limits")] if table else [])]
