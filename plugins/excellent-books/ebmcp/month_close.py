"""Can the month be closed? One row for every topic, also when all is well.

Design: docs/superpowers/specs/2026-12-25-1.0.90-design.md, part A. Every row comes from the ready answer that its question opens.
A topic is in order only when that answer read everything it needs. Whatever was not read says that it was not checked.
"""
import re
from collections import Counter, namedtuple
from datetime import date, timedelta
from decimal import Decimal
from functools import partial

from . import accruals, contracts_due, fixed_assets, late_entries, ledger_check, orders_to_invoice, records, returns_credit, stock_answers, stock_ledger, vat_check, year_check
from .comparison_texts import amount_text, say
from .today import _Day, _Found, _look, _some, _waiting
from .year_check import _read, _show, _valid

ID = "MCP/month-close"
SECONDS = 100           # of the 120 that one answer has: the rest is for the table and the way back
_TOP = 3
_ZERO = Decimal(0)

_NAME = (r"(month|period|month[- ]end|january|february|march|april|may|june|july|august|september|october|november|december|20\d\d-\d\d|\d\d?[./]20\d\d)")
_KUU = (r"((jaanuar|veebruar|märts|aprill|juun|juul|august)(i|it|)|mai|maid|(septemb|oktoob|novemb|detsemb)(er|ri|rit)|kuu|kuud|perioodi?|raamatud|"
        r"20\d\d-\d\d|\d\d?[./]20\d\d)( ?kuud?)?( 20\d\d)?")
# What is closed is the month itself: "close November", not "close November's VAT" or "close the orders of November".
_ALONE = (rf"(?!( (of )?{_NAME})?( 20\d\d)?(['’]|\s+\(?(the )?(vat|tax\w*|sales?|purchas\w+|orders?|invoices?|receipts?|payments?|pay(roll|slips?)|salar\w+|bank\w*|stock\w*|inventor\w+|"
          r"ledgers?|accounts?|accruals?|assets?|tills?|cash|registers?|shifts?|days?|quot\w+|offers?|contracts?|projects?|activit\w+|tickets?|deliver\w+|documents?|reconcil\w+|returns?|"
          r"balance\w*|entr\w+|prices?|journals?)\b))")
_END = r"(?=$|\s*[^\w\s'’]|\s+(ja|või|kui|enne|ilma|koos|nii|juba|nüüd|booksis|raamatupidamises)\b)"
_SHUT = r"(sulge(da|me|n)|lukusta(da|me|n)|lukku)"
_OBJECT = (rf"\b(close|closing|lock|locking) ((the|a|this|last|our|my|previous|current|accounting) |books (for |of )?)*({_NAME}|books)\b{_ALONE}|"
           rf"\b{_NAME}([- ]end)?[- ](clos(e|ing)|lock(ing)?)\b{_ALONE}|"
           rf"\bclosing check(s|list)? (for|of) (the )?{_NAME}\b|\b(month|{_NAME})[- ]end check(s|list)?\b|\b(check(s|list)?|left|missing|ready|do) (for|before|at|by) (the )?month[- ]end\b|"
           rf"\b(is|are) (the )?{_NAME}( 20\d\d)? ready (to|for|to be) (close|closing|closed|lock|locking|locked)\b|\bcan (the )?{_NAME}( 20\d\d)? be (closed|locked)\b|"
           rf"\b{_KUU} ((võib|võin|võime|saab|saan|saame|tohib|juba|nüüd|veel|ära|täna|sel nädalal|booksis|raamatupidamises) )*{_SHUT}\b|\b{_KUU} (sulgemi|lukustami)\w*|"
           rf"\b{_KUU} (on|oleks) (juba |nüüd )?(sulgemiseks|lukustamiseks) valmis\b|\b{_KUU} valmis (sulgemiseks|lukustamiseks)\b|\bkuu ?lõpu kontroll\w*|"
           rf"\b(sulgeda|lukustada) ((selle|eelmise|meie) )*{_KUU}{_END}")
_CHECK = (r"\b(can|could|may|must|should|need|ready|safe|ok|okay|before|missing|left|undone|stops?|prevents?|check\w*|"
          r"kas|võib|võin|võime|saab|saan|saame|enne|valmis|puudu|tegemata|pooleli|vaja|takista\w*|kontroll\w*|üle vaadata)\b")
_ASKED = rf"^(?=.*{_CHECK}).*?({_OBJECT})"
_SHUTS = r"\b(clos(e|ing|ed)|lock(ing|ed)?|sulge\w*|sulgemi\w*|suletud|lukusta\w*|lukku|lukus)\b"
# How a month is locked is a question about the product. Before the month is named, the other words name what the person asks about.
_OTHER = (r"\b(how (do|to|can|did|does|should)|where|why|who|when(?! (closing|locking|(i|we) (close|lock)))|which(?! (checks?|things|steps))|years?|orders?|quot\w+|offers?|contracts?|projects?|activit\w+|invoices?|"
          r"tills?|cash|register|shift|day|salar\w+|payroll|ticket\w*|"
          r"kuidas|kus|miks|kes|millal|mill(ine|ised|iste|istele)|aasta\w*|\w*tellimus\w*|pakkumi\w*|leping\w*|projekt\w*|tegevus\w*|\w*arve|\w*arve[dt]\w*|kassa\w*|päev\w*|"
          r"pal(k|ga|gad))\b")


def matches(question, keywords):
    own, more = ((part or "").casefold() for part in (question or keywords, keywords))
    if asked := re.search(_ASKED, own):
        return not re.search(_OTHER, own[:asked.end()])
    # In the other languages the AI's English keywords say it. A person who names closing here closes something else.
    return bool(re.search(_ASKED, more)) and not re.search(_SHUTS, own) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.close." + key, **values)


def entry(make, rid):
    spec = {"month": dict(type="string", label=" / ".join(say(lang, "cmp.vat.spec.month") for lang in ("en", "et")))}
    doc = make(rid, "modNL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _ASKED, spec)
    for language, field in (("en", "answers"), ("et", "answers_et")):
        doc[field].extend(_text(language, "examples").split("\n"))
    doc["verified"]["spec"] = {}
    return doc


excel_spec, check_spec = vat_check.excel_spec, vat_check.check_spec


def headings(language, spec):
    return [say(language, "cmp.today.what"), _text(language, "result"), say(language, "cmp.today.count"),
            _text(language, "sum"), _text(language, "important"), say(language, "cmp.today.ask")]


class _Close(_Day):
    """The month: its first and last day, and the day of the balances, which is never after today."""

    def __init__(self, language, hr_gate, today, spec):
        super().__init__(language, hr_gate, today)
        self.text = partial(_text, language)
        first, last = vat_check._month(spec, today)
        self.gone = set()           # topics that this company does not have
        self.first, self.last, self.balance = first.isoformat(), last.isoformat(), min(last, today).isoformat()
        self.next_year = (last + timedelta(days=1)).isoformat() if last.month == 12 else ""
        # The month before. Its VAT return can still be open: then nothing is late in it, and the month before that is checked.
        if first.replace(day=20) > today:
            first = (first - timedelta(days=1)).replace(day=1)
        self.before = (first - timedelta(days=1)).isoformat()[:7]

    def rows(self, answer, reader, spec):
        """(rows, notes) of a ready answer with the usual form."""
        return answer.run(reader, spec, self.language, self.hr_gate, self.today)[1:]

    def full(self, answer, reader, *args):
        """(answer, its rows as lists) of a ready answer that makes its own table."""
        reply = answer.run(reader, *args, self.language, self.hr_gate, None, None, None, None, 1, True)
        reader.cut |= "error" in reply
        return reply, [list(r.values()) for r in reply.get("rows", [])]


def _not_read(notes):
    """Not checked, with the reason in the words of the ready answer."""
    return _Found(None, None, notes[:1])


def _counted(counts, names):
    return [f"{names(key)}: {n}" for key, n in counts.most_common(_TOP) if n]


def _drafts(register, fields, tick, value, currency, contact, day, reader):
    """No ready answer lists them. The rule is that of the later entries, so the counts are those in its notes."""
    span = "0:0" if tick == "OKFlag" else f"{day.first}:{day.last}"
    docs = _read(reader, register, fields, {}, day.language, day.hr_gate, span, record_cap=records.READ_CAP)
    if docs is None:
        reader.cut = True
        return None
    rows = []
    for d in docs:
        when = d.get("TransDate") or d.get("InvDate")
        if any(d.get(k, "0") not in ("", "0") for k in (tick, "RejectedFlag", "Invalid")) or not when:
            continue
        if not _valid(when):
            reader.cut = True
        elif day.first <= when <= day.last:
            amount = ledger_check._value(d, value)
            if contact:         # an invoice, in the base currency
                amount = vat_check._money(d, amount, day.base) if day.base else None
            who = next((d[k] for k in contact.split() if d.get(k)), "") if contact else _show(when)
            rows.append((d["SerNr"], who, amount, d.get(currency, "") if currency else ""))
    rows.sort(key=lambda r: -abs(r[2] or 0))
    total = day.total(rows, 2, 3) if all(r[2] is not None for r in rows) else None
    return _Found(len(rows), total, _some(rows, lambda r: f"{r[0]}: {r[1]}" + (f" ({day.money(r[2], r[3])})" if r[2] else "")))


_INVOICE = "OKFlag SerNr TransDate InvDate Invalid InvType CurncyCode ToRateB1 FrRate "
_sales = partial(_drafts, "IVVc", _INVOICE + "CustCode Addr0 Sum4", "OKFlag", "Sum4", "", "Addr0 CustCode")
_purchases = partial(_drafts, "VIVc", _INVOICE + "VECode VEName PayVal", "OKFlag", "PayVal", "", "VEName VECode")
_receipts = partial(_drafts, "IPVc", "OKFlag SerNr TransDate RejectedFlag Invalid CurPayVal PayCurCode", "OKFlag", "CurPayVal", "PayCurCode", "")
_payments = partial(_drafts, "OPVc", "TransDate SerNr DoneFlag RejectedFlag Invalid CurPayVal PayCurCode", "DoneFlag", "CurPayVal", "PayCurCode", "")


def _einvoices(day, reader):
    from . import comparisons as cmp

    rows = [r for r in _waiting(day, reader, cmp.EINVOICES) if "-".join(reversed(r[0].split("."))) <= day.last]
    enter = [r for r in rows if r[6].startswith(day.word("cmp.ein.waiting"))]
    wrong = Counter(r[6] for r in rows if r not in enter)           # a link to check in Books, not an invoice to enter
    left = [number for when, number in reader.unsure if not _valid(when) or when <= day.last]
    reader.unsure = day.word("cmp.ein.unchecked", numbers=", ".join(left)) if left else ""
    return _Found(len(enter) or ("" if wrong else 0), day.total(enter, 3, 4) if enter else None,
                  [*_counted(wrong, str), *_some(enter, lambda r: f"{r[2]}: {r[1]} ({day.money(r[3], r[4])})")][:_TOP])


def _orders(day, reader):
    waited = max(0, (day.today - date.fromisoformat(day.last)).days)        # delivered in the month or before it
    rows = day.rows(orders_to_invoice, reader, {"days": waited})[0]
    known = "" not in [r[5] for r in rows]          # empty: the order has a currency without a rate
    return _Found(len(rows), sum((Decimal(str(r[5])) for r in rows), _ZERO) if known else None,
                  _some(rows, lambda r: f"{r[0]}: {r[2]}" + (f" ({day.money(r[5])})" if r[5] != "" else "")))


def _returns(day, reader):
    from .comparisons import _last_year

    end = date.fromisoformat(day.last)
    rows, notes = day.rows(returns_credit, reader, {"from": _last_year(end), "days": max(0, (day.today - end).days)})
    if reader.unread:
        return _not_read([day.word("cmp.year.rate_unread", name=reader.unread[0])])
    known = [Decimal(str(r[8])) for r in rows if r[8] != ""]
    total = sum(known, _ZERO) if len(known) == len(rows) else None
    examples = _some(rows, lambda r: f"{r[0]}: {r[4] or r[3]}" + (f" ({day.money(r[8])})" if r[8] != "" else ""))
    if known and total is None:
        examples.append(notes[0])  # The first note labels the subtotal and counts the missing amounts.
    return _Found(len(rows), total, examples)


def _contracts(day, reader):
    rows = day.rows(contracts_due, reader, {"date": day.last})[0]
    due, check = ([r for r in rows if r[2] == day.word("cmp.contract." + state)] for state in ("due", "check"))
    return _Found(len(due) or ("" if check else 0), day.total(due, 7, 8) if due else None,
                  [*_counted(Counter({"check": len(check)}), lambda k: day.word("cmp.contract.check")),
                   *_some(due, lambda r: f"{r[0]}: {r[1]} ({day.money(r[7], r[8])})")][:_TOP])


def _documents(day, reader):
    from . import comparisons as cmp

    rows = [r for r in day.full(stock_answers, reader, cmp.UNCONFIRMED_STOCK, {})[1] if day.first <= r[2] <= day.last]
    return _Found(len(rows), None, _counted(Counter(r[0] for r in rows), str))


def _accruals(day, reader):
    _, notes = day.rows(accruals, reader, {"date": day.last})
    if not hasattr(reader, "bookings"):
        return _not_read(notes)
    reader.cut |= reader.start > day.last           # that answer does not go so far back
    parts = dict(zip(("due", "draft", "stage_rows"), reader.bookings))
    key = next((k for k, rows in parts.items() if rows), "due")
    first = parts.pop(key)
    return _Found(len(first), sum((r[3] for r in first), _ZERO) if first else None,
                  [*([day.text(key)] if key != "due" else []), *_counted(Counter({k: len(rows) for k, rows in parts.items()}), day.text),
                   *_some(sorted(first, key=lambda r: -r[3]), lambda r: f"{r[1] or r[0]}: {day.money(r[3])}")][:_TOP])


def _assets(day, reader):
    rows, notes = day.rows(fixed_assets, reader, {"month": day.last[:7]})
    if getattr(reader, "no_assets", False):
        day.gone.add("assets")
        return None
    if not hasattr(reader, "open_rows"):
        return _not_read(notes)
    rows = rows[:reader.open_rows]
    return _Found(len(rows), reader.unbooked or None, _some(rows, lambda r: f"{r[0]}: {r[2] or r[1]}" + (f" ({day.money(r[6])})" if r[6] != "" else "")))


def _late(day, reader):
    rows = day.rows(late_entries, reader, {"month": day.before})[0]
    after, changed = ([r for r in rows if r[0] == day.word("cmp.late." + group)] for group in ("after", "later"))
    counted = after or changed
    label = [f"{changed[0][0]}: {sum(r[2] for r in changed)}"] if changed else []
    return _Found(sum(r[2] for r in counted), sum((Decimal(str(r[3])) for r in counted), _ZERO) if counted else None,
                  [*label, *_some(sorted(counted, key=lambda r: -r[3]), lambda r: f"{r[1]}: {r[2]}")][:_TOP])


def _vat(day, reader):
    _, notes = day.rows(vat_check, reader, {"month": day.last[:7]})
    if not hasattr(reader, "found"):
        return _not_read(notes)
    return _Found(reader.found.total(), None, _counted(reader.found, lambda check: day.word("cmp.vat.check." + check)))


def _ledger(side, day, reader):
    from . import comparisons as cmp

    spec = {"side": side, "date": day.balance}
    if (cmp.refusal(cmp.ENTRIES[cmp.LEDGER], spec, day.hr_gate)
            or any(cmp._listing(reader.session, reg, head + lines) for reg, head, lines in cmp._sources(cmp.LEDGER, spec))):
        reader.cut = True
        return None
    answer, rows = day.full(ledger_check, reader, spec)
    if "error" in answer:
        return None if "register" in answer else _not_read([answer["why"]])
    total, left = (answer["summary"][k] for k in ("difference", "not_located"))
    if total is None or left is None:
        reader.cut = True
        if total is None or not rows:
            return None
    total = Decimal(str(total))
    fine = left is not None and Decimal(str(left)) == 0 and (all(r[1] == day.word("cmp.ledger.yes") for r in rows) if rows else not total)
    if fine:            # that answer says so too: nothing needs fixing
        return _Found(0, total, [day.word("cmp.ledger.timing")] if rows else [])
    return _Found(len(rows) or "", total, _some(sorted(rows, key=lambda r: -abs(Decimal(str(r[8])))),
                                                lambda r: f"{r[0]}" + (f" ({r[2]})" if r[2] else "") + f": {day.money(r[8])}"))


def _stock(day, reader):
    rows, notes = day.rows(stock_ledger, reader, {"date": day.balance})
    if reader.cut and not rows:
        return _not_read(notes) if len(notes) == 1 else None
    causes = {}
    for r in rows:
        causes[r[7]] = causes.get(r[7], _ZERO) + Decimal(str(r[6]))
    return _Found(len(rows), sum(causes.values(), _ZERO), _some(sorted(causes.items(), key=lambda c: -abs(c[1])), lambda c: f"{c[0]}: {day.money(c[1])}"))


def _year(day, reader):
    answer, rows = day.full(year_check, reader, {"date": day.next_year})
    if "error" in answer:
        return None
    if reader.other_year:           # a fiscal year from July to June has no change here: that answer is about July
        day.next_year = ""
        return None
    fine = [day.word("cmp.year." + state) for state in ("ok", "info", "rate_ok", "not_yet")]
    open_ = [r for r in rows if r[1] not in fine]
    # A read that failed has a row of its own in that answer. Alone it is no finding.
    return _Found(reader.todo or ("" if open_ and not reader.cut else 0), None, _some(open_, lambda r: f"{r[0]}: {r[1]}"))


# The order of the table. `turn` is the order of the reading: the slow ones last (demo, 2026-12-25).
_Topic = namedtuple("_Topic", "key find answer name turn")
_TOPICS = (
    _Topic("sales", _sales, None, "", 0),
    _Topic("purchases", _purchases, "MCP/purchase-invoices-to-confirm", "", 1),
    _Topic("receipts", _receipts, None, "", 2),
    _Topic("payments", _payments, None, "", 3),
    _Topic("einvoices", _einvoices, "MCP/e-invoices-not-entered", "cmp.today.topic.einvoices", 8),
    _Topic("orders", _orders, orders_to_invoice.ID, "cmp.today.topic.invoice", 9),
    _Topic("returns", _returns, returns_credit.ID, "cmp.returns.name", 16),
    _Topic("contracts", _contracts, contracts_due.ID, "cmp.today.topic.contracts", 4),
    _Topic("documents", _documents, "MCP/unconfirmed-stock-documents", "cmp.goods.waiting", 5),
    _Topic("accruals", _accruals, "MCP/accruals-due", "cmp.accrual.title", 6),
    _Topic("assets", _assets, fixed_assets.ID, "cmp.asset.name", 14),
    _Topic("late", _late, "MCP/late-entries", "", 7),
    _Topic("vat", _vat, vat_check.ID, "cmp.vat.name", 10),
    _Topic("customers", partial(_ledger, "customers"), None, "", 11),
    _Topic("suppliers", partial(_ledger, "suppliers"), None, "", 12),
    _Topic("stock", _stock, "MCP/stock-against-ledger", "cmp.value.name", 13),
    _Topic("year", _year, "MCP/new-year-check", "cmp.year.title", 15),
)


def run(reader, spec, language, hr_gate, today):
    from . import comparisons as cmp

    day, kept, end = _Close(language, hr_gate, today, spec), {}, records._now() + min(SECONDS, reader.remaining())
    topics = [t for t in _TOPICS if t.key != "year" or day.next_year]
    when = dict(month=_show(day.last[:7]), before=_show(day.before), end=_show(day.last), day=_show(day.balance), year=day.next_year[:4])

    def part(left):
        """A reader for one topic. When little time is left, the next topics must get some of it too."""
        rest = end - records._now()
        mine = cmp._Reader(reader.session, records._now(), seconds=min(rest, 2 * rest / (left + 1)))
        mine.kept, mine.brief = kept, True
        return mine

    currency = _read(part(len(topics)), "BaseCurBlock", "BaseCur1", {}, language, hr_gate) or []
    day.base = next((r["BaseCur1"] for r in currency if r.get("BaseCur1")), "")
    found, unsure, missing = {}, {}, {"slow": [], "unread": [], "denied": [], "unsure": []}
    for n, topic in enumerate(sorted(topics, key=lambda t: t.turn)):
        mine = part(len(topics) - n)
        found[topic.key], why = _look(topic, day, mine)
        unsure[topic.key] = mine.unsure
        why = why or mine.unsure and "unsure"
        if why and not (found[topic.key] and found[topic.key].count is None):       # else the row says why
            missing[why].append(topic.key)

    topics = [t for t in topics if (t.key != "year" or day.next_year) and t.key not in day.gone]
    name = lambda topic: day.word(topic.name) if topic.name else day.text("topic." + topic.key, month=when["before"])
    groups, states = {"look": [], "unchecked": [], "ok": []}, {}
    for topic in topics:
        one = found[topic.key] or _Found(None, None, [])
        partly = any(topic.key in keys for keys in missing.values())
        state = states[topic.key] = "look" if one.count or one.count == "" else "unchecked" if partly or one.count is None else "ok"
        result = day.word("cmp.year.ok") if state == "ok" else day.text("look_partly" if state == "look" and partly else state)
        groups[state].append((name(topic), result, "" if state == "unchecked" else one.count, "" if one.total is None or state == "unchecked" else float(one.total),
                              "; ".join(one.urgent) or state == "unchecked" and unsure[topic.key] or "", day.text("ask." + topic.key, **when)))
    look, left, ok = (len(groups[k]) for k in ("look", "unchecked", "ok"))
    notes = [day.text("rows" if look else "none_read" if left else "none", month=when["month"], look=look, ok=ok, left=left, n=ok)]
    notes += [day.word("cmp.today.slow", names=names) if why == "slow" else day.text(why, names=names) for why, keys in missing.items()
              if (names := ", ".join(name(t) for t in topics if t.key in keys))]
    # A comparison that did not run has no date.
    ran = any(states[key] != "unchecked" for key in ("customers", "suppliers", "stock"))
    notes.append(" ".join(day.text(key, month=when["month"], day=when["day"]) for key, show in (
        ("open", today <= date.fromisoformat(day.last)), ("as_of", ran), ("now", True)) if show))
    if look:
        notes.append(day.word("cmp.today.basis", base=day.base or day.word("cmp.contract.base_currency")))
    notes += [day.text("closes", setting=day.word("cmp.year.menu.locking")), day.text("not_here")]
    return f"{day.text('name')}: {when['month']}", [row for rows in groups.values() for row in rows], notes
