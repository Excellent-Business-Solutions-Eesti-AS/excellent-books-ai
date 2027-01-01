"""What needs me today: one row for each ready answer that has something to do. No calculation of its own.

Design: docs/superpowers/specs/2026-12-25-1.0.89-design.md, part A. Every topic runs the ready answer that the row names, with
a reader of its own: what an answer leaves on its reader for the AI (purchase orders, reminders) stays out of this one.
"""
import re
from collections import namedtuple
from datetime import timedelta
from decimal import Decimal
from functools import partial

from . import (approval_answer, approvals, contracts_due, control, deliver_today, erp, goods_way, money_ahead, orders_to_invoice, payment_reminders, quotations,
               records, register_fields, reports, stock_answers, stock_lasts, what_to_pay)
from .comparison_texts import amount_text, say
from .year_check import _read, _show, _valid, time_limit

ID = "MCP/today"
SECONDS = 60            # for the whole answer
SOON = 7                # days: purchase invoices due, and how long a stock document may wait
KEPT_BYTES = 30_000_000        # replies that the topics share: three of them read the same open orders
_TOP = 3
# (register, sort): the fields of the topics that read the same records.
_SHARED = {key: [*dict.fromkeys(fields.split())] for key, fields in {
    ("INVc", "Code"): "Code ItemType SerNrf Name MinLevel Terminated",
    ("CUVc", "Code"): orders_to_invoice._CARD + " RemndrFlag eMail LangCode Person",
    ("ORVc", "OSFlag"): " ".join((deliver_today._ORDER, orders_to_invoice._HEAD, deliver_today._ORDER_ROWS, orders_to_invoice._ROWS)),
    ("SHVc", "OKFlag"): "OKFlag SerNr ShipDate Location Invalid OrderNr ArtCode Ship OrdRow",
    ("PUVc", "OKFlag"): "OKFlag SerNr TransDate Location Invalid PONr ArtCode Quant",
    ("OPVc", "DoneFlag"): "DoneFlag SerNr TransDate Invalid RejectedFlag OrderedFlag VISerNr VECode PrepayNr PInvCurncy PInvVal BankCurncy BankVal RecVal ovst",
    ("ARVc", "InvoiceNr"): "InvoiceNr CustCode CustName DueDate BookRVal RVal ARCurncyCode OfficialSerNr",
    ("MainStockBlock", ""): "MainStock Chronology ChronologyPerItem"}.items()}
_AREAS = ("sales", "purchases", "stock", "money")
_ZERO = Decimal(0)

_ASKED = (r"\bwhat(['’]s| is| are| else| things?)?\b.*\b(needs?|requires?|deserves?)\b( \w+){0,2} (attention|action)\b|\bwhat needs (me|us)\b|"
          r"\bwhat (do|should|must|shall|can) (i|we) (need to |have to |start )?(do|doing|handle|deal with|look at|take care of|focus on|work on|start( with)?)\b"
          r".*\b(today|now|first|this morning)\b|"
          r"\b(what|anything|something)(['’]s| is| are)? (the )?(most |really |so )*(urgent|critical|pressing)\b|\burgent (things|matters|topics)\b|"
          r"\b(morning|daily) (briefing|brief|check|round)\b|\bmorning (overview|summary)\b|\b(overview|summary) (of|for) (today(?!')|my day|the day|this morning)\b|"
          r"\btoday['’]s (overview|priorities)\b|\bmis on täna teha\b|"
          r"^(?=.*\b(mida|mis)\b)(?=.*\b(täna|praegu|kohe|esimesena|kõigepealt|hommikul)\b)(?=.*\b(tegema|teha|ette võtma|alustama|alustada)\b)"
          r"(?=.*\b(pean|peame|peaksin|peaksime|tuleb|tuleks|vaja)\b)|"
          r"\b(mis|mida)\b.*\bvaja(b|vad)\b.*\b(tähelepanu|tegutsemist|sekkumist)\b|"
          r"\b(mis|midagi) on (täna |praegu |kõige )*(kiire(i?m|loomuli(ne|st|sem))?|kiireloomulist|pakilis(t|em)|pakiline|põletav(at)?)\b|"
          r"\b(hommiku(ne|st|se)?|tänane|tänast) ?(üle|kokku)(vaade|vaadet|vaate|võte|võtet|võtte)\b")
# The person named one subject: another ready answer has all of it. A number names one record.
_OTHER = (r"\d|\b(how|why|where|who|whom|which|tasks?|to-?dos?|activit\w*|calendar|meetings?|appointments?|e?-?mails?|calls?|deliver\w*|ship\w*|"
          r"remind\w*|pay\w*|paid|invoic\w*|bills?|orders?|buy\w*|purchase orders?|contracts?|quot(es?|ations?)|offers?|documents?|items?|customers?|suppliers?|"
          r"vat|tax(es)?|prices?|reports?|accounts?|ledger|balance|projects?|production|salar\w*|payroll|hr|assets?|budget|month|year|clos(e|ing)|settings?|cash|till|register|sold|sell\w*|sales (overview|summary|figures)|today'?s sales|turnover|revenue|"
          r"kuidas|miks|kus|kes|kellele|mill(al|ine|ised|iste|istele)|ülesan\w*|tegevus\w*|kalend\w*|kohtumis\w*|e-?kir\w*|e-?post\w*|helista\w*|"
          r"lähet\w*|saat[am]\w*|tarni\w*|meelde\w*|maks\w*|tasu\w*|laeku\w*|telli\w*|ost(?!udes\b)\w+|müü(?!gis\b)\w*|kassa\w*|leping\w*|pakkumi\w*|kinnita\w*|käibe\w*|"
          r"hin(d|na|nad|du)|aruan\w*|konto\w*|saldo\w*|projekt\w*|toot\w*|pal(k|ga|gad)|kuu\w*|aasta\w*|sulge\w*|seadistus\w*|artik\w*|klien\w*)\b|arve")

_Found = namedtuple("_Found", "count total urgent")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return bool(re.search(_ASKED, text)) and not re.search(_OTHER, own)


def shared_fields(session, register, sort, fields, shared=_SHARED):
    """The fields to ask for, in one order. A field that this Books does not name is asked only when the topic itself asks for it."""
    names = fields.split(",")
    if (wide := shared.get((register, sort))) and (declared := register_fields.declared(session, register, fetch=False)):
        names = [n for n in wide if n in names or n in register_fields.names(declared)] + [n for n in names if n not in wide]
    return ",".join(names)


def _text(language, key, **values):
    return say(language, "cmp.today." + key, **values)


def entry(make, rid):
    spec = {"area": dict(type="string", label=" / ".join(_text(lang, "spec.area") for lang in ("en", "et")))}
    doc = make(rid, "modNL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _ASKED, spec)
    for language, field in (("en", "answers"), ("et", "answers_et")):
        doc[field].extend(_text(language, "examples").split("\n"))
    return doc


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def headings(language, spec):
    return [_text(language, k) for k in ("what", "count", "sum", "urgent", "ask")]


def check_spec(spec, language, today):
    if "area" in spec and spec["area"] not in _AREAS:
        raise reports.SpecError(_text(language, "bad"))


class _Day:
    """What the topics share: the replies already read, the base currency and the words."""

    def __init__(self, language, hr_gate, today):
        self.language, self.hr_gate, self.today = language, hr_gate, today
        self.text, self.word, self.base = partial(_text, language), partial(say, language), ""

    def close(self, answer, reader):
        """The rows of a ready answer with the usual form, without its title and notes."""
        return answer.run(reader, {}, self.language, self.hr_gate, self.today)[1]

    def money(self, value, currency=""):
        return f"{amount_text(self.language, Decimal(str(value)))} {currency or self.base}".rstrip()

    def total(self, rows, amount, currency):
        """Only in the base currency: a sum of euros and dollars, or of the euros alone, would be wrong."""
        if {r[currency] for r in rows} <= {"", self.base, self.word("cmp.contract.base_currency"), self.word("cmp.quote.base_currency")}:
            return sum((Decimal(str(r[amount])) for r in rows), _ZERO)

    def due(self, day):
        return self.text("due", day=day) if day else self.text("no_due")


def _some(rows, line):
    return [line(r) for r in rows[:_TOP]]


def _money(day, reader):
    rows = day.close(money_ahead, reader)
    if not rows or rows[0][3] == "":                    # no invoices or no bank balance: nobody knows
        reader.cut = True
        return None
    # The forecasts of that answer: by the due dates, without the overdue invoices, with every customer as late as usual.
    for points, why in zip(reader.points, ("", "unpaid", "slower")):
        low, when = min(points, key=lambda p: p[0]) if points else (_ZERO, "")
        if low < 0:
            return _Found("", low, [f"{when}: {day.money(low)}" + (f" ({day.text(why)})" if why else "")])


def _bills(day, reader):
    """As in the money ahead: a credit note pays the invoices of its supplier. what_to_pay lists the invoices without that, and says so."""
    read = partial(_read, reader, spec={}, language=day.language, hr_gate=day.hr_gate, filters={})
    rows = read("APVc", money_ahead._SIDES["APVc"], record_cap=records.READ_CAP)
    if rows is None:            # too many for one read: those due from a year ago on
        rows, _ = money_ahead._by_due_date(read, "APVc", day.today)
        reader.cut = True
    now, until = day.today.isoformat(), (day.today + timedelta(days=SOON)).isoformat()
    due = [i for i in money_ahead._open(rows or [], "VECode", "VEName", {})[0] if "" < i[0] <= until]
    due.sort(key=lambda i: -i[2])
    late = sum(i[0] < now for i in due)
    return _Found(len(due), sum((i[2] for i in due), _ZERO), [*([day.text("overdue", n=late)] if late else []), *_some(
        due, lambda i: f"{i[1]}: {day.money(i[2])} ({day.due(_show(i[0]))})")])


def _deliver(day, reader):
    going = [day.word("cmp.deliver.full"), day.word("cmp.deliver.part")]
    rows = [r for r in day.close(deliver_today, reader) if r[4] in going]
    planned = lambda r: day.word("cmp.way.day", day=_show(r[3]) if _valid(r[3]) else r[3]) if r[3] else day.text("ordered", day=_show(r[2])) if r[2] else ""
    return _Found(len(rows), None, _some(rows, lambda r: f"{r[0]}: {r[1]}" + (f" ({planned(r)})" if planned(r) else "")))


def _invoice(day, reader):
    rows = day.close(orders_to_invoice, reader)
    known = "" not in [r[5] for r in rows]          # empty: the order has a currency without a rate
    return _Found(len(rows), sum((Decimal(str(r[5])) for r in rows), _ZERO) if known else None,
                  _some(rows, lambda r: f"{r[0]}: {r[2]}" + (f" ({day.money(r[5])})" if r[5] != "" else "")))


def _lasts(day, reader):
    rows = day.close(stock_lasts, reader)
    return _Found(len(rows), None, _some(rows, lambda r: f"{r[0]}: {r[1]} ({_show(r[5]) if _valid(r[5]) else r[5]})"))


def _late(day, reader):
    rows, orders = [r for r in day.close(goods_way, reader) if r[5] == day.word("cmp.way.late")], {}
    for r in sorted(rows, key=lambda r: not r[6]):          # what a customer waits for comes first
        orders.setdefault(r[0], r)
    return _Found(len(orders), None, _some([*orders.values()], lambda r: f"{r[0]}: {r[1]} ({day.word('cmp.way.day', day=_show(r[4]))}"
                                           + (", " + day.text("waits") if r[6] else "") + ")"))


def _remind(day, reader):
    rows = [r for r in day.close(payment_reminders, reader) if r[3] > 0]
    return _Found(len(rows), sum((Decimal(str(r[3])) for r in rows), _ZERO),
                  _some(rows, lambda r: f"{r[1]}: {day.money(r[3])} ({day.text('days', n=r[6])})"))


def _contracts(day, reader):
    rows = [r for r in day.close(contracts_due, reader) if r[2] == day.word("cmp.contract.due")]
    return _Found(len(rows), day.total(rows, 7, 8), _some(rows, lambda r: f"{r[0]}: {r[1]} ({day.text('since', day=r[4])})"))


def _quotations(day, reader):
    rows = quotations.run(reader, quotations.FOLLOW, {}, day.language, day.hr_gate, day.today)[1]
    return _Found(len(rows), day.total(rows, 5, 6), _some(rows, lambda r: f"{r[0]}: {r[2]} ({r[7]})"))


def _waiting(day, reader, rid, spec={}):
    from . import comparisons as cmp

    return [tuple(r.values()) for r in cmp._waiting(reader, rid, spec, day.language, day.hr_gate)[1]]


def _receipts(day, reader):
    from . import comparisons as cmp

    rows = _waiting(day, reader, cmp.PAYMENTS)
    # No sum: an invoice can be on receipts for more than it is, and that answer says what is covered.
    return _Found(len(rows), None, _some(rows, lambda r: f"{r[0]}: {r[1]} ({day.due(r[2])})"))


def _payments(day, reader):
    from . import comparisons as cmp

    rows = _waiting(day, reader, cmp.PAYMENTS, {"side": "suppliers"})
    return _Found(len(rows), None, _some(rows, lambda r: f"{r[0]}: {r[1]} ({day.due(r[3])})"))


def _einvoices(day, reader):
    from . import comparisons as cmp

    # A wrong link is a thing to check in Books, not an invoice to enter.
    rows = [r for r in _waiting(day, reader, cmp.EINVOICES) if r[6].startswith(day.word("cmp.ein.waiting"))]
    return _Found(len(rows), day.total(rows, 3, 4), _some(rows, lambda r: f"{r[2]}: {r[1]} ({day.due(r[5])})"))


def _documents(day, reader):
    from . import comparisons as cmp

    answer = stock_answers.run(reader, cmp.UNCONFIRMED_STOCK, {}, day.language, day.hr_gate, None, None, None, None, 1, True)
    if "error" in answer:
        reader.cut = True
    rows = [r for r in map(tuple, map(dict.values, answer.get("rows", []))) if r[3] != "" and r[3] > SOON]
    return _Found(len(rows), None, _some(rows, lambda r: f"{r[0]} {r[1]} ({_show(r[2])})"))


# The order of the table: the most urgent first. `turn` is the order of the reading: the fast ones first (demo, 2026-12-25).
_Topic = namedtuple("_Topic", "key find answer ask areas turn")
_TOPICS = (
    _Topic("money", _money, money_ahead.ID, "ask.enough", ("money",), 6),
    _Topic("bills", _bills, what_to_pay.ID, "cmp.today.ask.bills", ("purchases", "money"), 5),
    _Topic("deliver", _deliver, "MCP/deliver-today", "ask.deliver", ("sales", "stock"), 7),
    _Topic("invoice", _invoice, orders_to_invoice.ID, "ask.to_invoice", ("sales", "money"), 8),
    _Topic("lasts", _lasts, "MCP/stock-lasts", "ask.run_out", ("purchases", "stock"), 10),
    _Topic("late", _late, "MCP/goods-on-the-way", "ask.arrive", ("purchases", "stock"), 9),
    _Topic("remind", _remind, payment_reminders.ID, "ask.remind", ("sales", "money"), 11),
    _Topic("receipts", _receipts, "MCP/invoices-on-unconfirmed-payments", "cmp.today.ask.receipts", ("sales", "money"), 0),
    _Topic("payments", _payments, "MCP/invoices-on-unconfirmed-payments", "cmp.today.ask.payments", ("purchases", "money"), 1),
    _Topic("contracts", _contracts, contracts_due.ID, "ask.contracts", ("sales",), 3),
    _Topic("einvoices", _einvoices, "MCP/e-invoices-not-entered", "ask.einvoices", ("purchases",), 12),
    _Topic("quotations", _quotations, quotations.FOLLOW, "ask.quotations", ("sales",), 2),
    _Topic("documents", _documents, "MCP/unconfirmed-stock-documents", "ask.documents", ("stock",), 4),
)


def _ask(language, key):
    from . import questions

    return questions.text(language, key[4:]) if key.startswith("ask.") else say(language, key)


def _look(topic, day, reader):
    """(what the answer found or None, why it is not the whole truth: "slow", "denied", "unread" or "")."""
    from . import comparisons as cmp

    found = None
    try:
        if topic.answer and cmp.refusal(cmp.ENTRIES[topic.answer], {}, day.hr_gate):
            return None, "unread"
        found = topic.find(day, reader)
        if not (reader.unread or reader.cut):
            return found, ""
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (erp.ErpError, erp.HTTPException, OSError, ArithmeticError, ValueError):
        pass
    return found, "slow" if reader.remaining() <= 0 else "denied" if reader.denied else "unread"


def _personal(day, reader):
    """The personal list can span several areas. Show it once in the whole-day overview."""
    from . import comparisons as cmp

    if reader.remaining() <= 0:
        return None, [], True
    rules = approvals._company_rules(reader.session, fresh=False)
    if not any(r.get("Closed", "0") == "0" for r in rules or ()):
        return None, [], False
    unavailable = [approval_answer.text(day.language, "unread")]
    if reader.remaining() <= 0 or cmp.refusal(cmp.ENTRIES[approval_answer.ID], {}, day.hr_gate):
        return None, unavailable, True
    # Identity and link lookups also use the session directly.
    token = erp.desktop_read_remaining.set(reader.remaining)
    try:
        with time_limit(reader, 10):
            title, rows, notes = approval_answer.run(reader, {}, day.language, day.hr_gate, day.today)
            if reader.remaining() <= 0:
                return None, unavailable, True
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (erp.ErpError, erp.HTTPException, OSError, ValueError):
        return None, unavailable, True
    finally:
        erp.desktop_read_remaining.reset(token)
    if not rows:
        return None, notes if reader.unsure else [], bool(reader.unsure)
    urgent = [f"{kind} {number}: {party}" + (f" ({day.money(amount, unit)})" if amount != "" else "")
              + (f" – {since}" if since else "") for kind, number, party, amount, unit, since in rows[:_TOP]]
    return (title, len(rows), "", "; ".join(urgent), approval_answer.text(day.language, "question")), notes, False


def run(reader, spec, language, hr_gate, today):
    from . import comparisons as cmp

    day, kept, end = _Day(language, hr_gate, today), {}, records._now() + min(SECONDS, reader.remaining())
    topics = [t for t in _TOPICS if spec.get("area", t.areas[0]) in t.areas]

    def part(left, key=""):
        """A reader for one topic. When little time is left, the next topics must get some of it too."""
        rest = end - records._now()
        mine = cmp._Reader(reader.session, records._now(), seconds=min(rest, 2 * rest / (left + 1)))
        mine.kept, mine.brief = kept, key != "money"        # how late the customers pay changes that answer
        return mine

    currency = _read(part(len(topics)), "BaseCurBlock", "BaseCur1", {}, language, hr_gate) or []
    day.base = next((r["BaseCur1"] for r in currency if r.get("BaseCur1")), "")
    found, missing = {}, {"slow": [], "unread": [], "denied": []}
    for n, topic in enumerate(sorted(topics, key=lambda t: t.turn)):
        found[topic.key], why = _look(topic, day, part(len(topics) - n, topic.key))
        if why:
            missing[why].append(topic.key)

    personal, extra, unsure = _personal(day, part(1)) if "area" not in spec else (None, [], False)
    table = [personal] if personal else []
    for topic in topics:
        if (one := found[topic.key]) and (one.count or one.count == ""):
            table.append((day.text("topic." + topic.key), one.count, "" if one.total is None else float(one.total),
                          "; ".join(one.urgent), _ask(language, topic.ask)))
    names = lambda keys: ", ".join(day.text("topic." + t.key) for t in topics if t.key in keys)
    unsure = unsure or any(missing.values())
    notes = [day.text("rows", n=len(table)) if table else day.text("none_read" if unsure else "none", names=names(found))]
    notes += [day.text(why, names=names(keys)) for why, keys in missing.items() if keys]
    if table:
        notes.append(day.text("basis", base=day.base or say(language, "cmp.contract.base_currency")))
    return day.text("name"), table, [*notes, " ".join([*extra, day.text("limits")])]
