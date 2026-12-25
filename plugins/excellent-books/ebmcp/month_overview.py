"""The owner's month. Compare documents by month and keep today's balances separate."""
import re
from calendar import monthrange
from collections import Counter
from datetime import timedelta
from decimal import Decimal
from functools import partial

from . import control, erp, records, remote_catalog, reports
from .comparison_texts import amount_text, plural, say


_PERIOD = (r"month(?:ly)?|january|february|march|april|may(?!\s+(?:i|we|you)\b)|june|july|august|"
           r"september|october|november|december|kuu(?:l|st|d)?|(?:mai|juuni|juuli)(?:s|st)?|"
           r"(?:jaanuar|veebruar|märts|aprill|august)(?:i(?:s|st)?)?|"
           r"(?:septemb|oktoob|novemb|detsemb)(?:er|ri(?:s|st|kuu(?:l|st)?)?)")
_SUMMARY = r"overview|summary|(?:lühi)?kokkuvõ(?:tet?|tte)|ülevaade|ülevaadet|ülevaate"
KEYWORDS = (
    rf"\b(?:{_PERIOD})\b.*\b(?:{_SUMMARY}|at a glance)\b|"
    rf"\b(?:{_SUMMARY})\b.*\b(?:{_PERIOD})\b|"
    rf"\bhow (?:did|was|is|has) (?:(?:our|the|a|last|this|past|previous) ){{0,2}}(?:{_PERIOD})\b|"
    r"\bhow(?: are we doing| did we do|(?: is|['’]s) it going|"
    r"(?: is| did|['’]s) (?:the |our |my )?(?:business|company) (?:doing|do))\b|"
    rf"\bkuidas\b.*\b(?:läks|läheb|läinud|möödus)\b.*\b(?:{_PERIOD}|meil|firmal|ettevõttel)\b|"
    rf"\bkuidas\b.*\b(?:{_PERIOD}|meil|firmal|ettevõttel)\b.*\b(?:läks|läheb|läinud|möödus)\b")
_TOPIC = re.compile(rf"{_PERIOD}|{_SUMMARY}|[12][0-9]{{3}}")
_SUBJECT = re.compile(
    r"\b(?:sale|sell(?:s|ing)?\b|sold|revenue|turnover|vat|tax|budget|order|stock|inventor|salar|pay|wage|account|project|"
    r"customer|supplier|item|purchase|invoice|profit|loss|cash|balance|activit|maintenance|expense|asset|ledger|"
    r"cost|debt|owe|mail|hours|müü|käi[bv]e|maks|eelarv|tellim|lao|ladu|palk|palga|töötasu|konto|projekt|"
    r"klien|tarnij|artik|kau[bp]|ost|arve|kasum|kahju|raha|bilans|tegevus|hooldus|kulu|põhivara|reskontro|"
    r"töötun|võl|tasu|pank|panga|bank|give may (?:a|an|the)\b)")
_WORDS = set("""
    please can could would you i get give show me us a an the of for in at glance figures
    last this past previous current our my owner company business see quick short brief aasta
    how did was is has are we it do doing go going gone been
    compared compare comparison with to than against versus vs same year two minutes
    võrreldes võrrelda sama aastaga aastal ajaga mullusega mullu have and ja own
    palun anna tee näita mulle meile meie meil firma firmal ettevõte ettevõttel omanikule
    eelmine eelmise eelmisel eelmisest möödunud see selle sel sellel sellest
    kuidas läks läheb läinud möödus on
""".split())


# comparisons registers the search pattern above when it loads.
from . import comparisons as c


_MONTH = re.compile(r"\b(?:jan|feb|veeb|mar|mär|apr|may|mai|jun|juu|jul|aug|sep|oct|okt|nov|dec|det)[a-zäöüõ]*")


def matches(question, keywords):
    def general(text):
        text = re.sub(r"['’]s\b", "", text)
        return all(word in _WORDS or _TOPIC.fullmatch(word) for word in re.findall(r"\w+", text))

    text = (question or "").casefold()
    extra = (keywords or "").casefold()
    if _SUBJECT.search(text) or len({m[:3] for m in _MONTH.findall(text)}) > 1:      # two named months: not this table
        return False
    return bool((general(text) and re.search(KEYWORDS, text)) or
                (general(extra) and not _SUBJECT.search(extra) and re.search(KEYWORDS, extra)))


def periods(spec, today, language):
    """Three inclusive date ranges, in display order. Only an unfinished month clips the other two."""
    current = today.replace(day=1)
    month = spec.get("month", "")
    if month == "":
        first = (current - timedelta(days=1)).replace(day=1)
    else:
        try:
            if not isinstance(month, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}", month):
                raise ValueError
            first = c.date.fromisoformat(month + "-01")
            if first.year == 1:
                raise ValueError
        except ValueError:
            raise reports.SpecError(say(language, "cmp.month.invalid")) from None
    if first > current:
        raise reports.SpecError(say(language, "cmp.month.future"))
    before = (first - timedelta(days=1)).replace(day=1)
    through = today.day if first == current else 31
    return [(start.isoformat(), start.replace(day=min(through, monthrange(start.year, start.month)[1])).isoformat())
            for start in (first, before, first.replace(year=first.year - 1))]


def invoice_ranges(periods):
    (_, end), (start, _), (old, through) = periods
    if c.date.fromisoformat(through) + timedelta(days=1) >= c.date.fromisoformat(start):
        return [(old, max(end, through))]
    return [(start, end), (old, through)]


class _Unavailable(Exception):
    def __init__(self, refusal):
        self.refusal = refusal


def _check(refusal):
    if refusal:
        raise _Unavailable(refusal)


class _Overview:
    def __init__(self, reader, spec, language, hr_gate):
        self.reader = reader
        self.session = reader.session
        self.language = language
        self.hr_gate = hr_gate
        self.today = c.date.today()
        self.periods = periods(spec, self.today, language)
        self.months = [start[:7] for start, _ in self.periods]
        measure, *changes = c._headings(c.MONTH, language)
        self.header = [measure, *self.months, *changes]
        self.rows = []
        self.negative = set()
        self.notes = [self.text("warning")]
        if self.months[0] == self.today.isoformat()[:7]:
            (_, end), (before_start, before), (last_start, last) = self.periods
            self.notes.append(self.text("unfinished", end=end, before_start=before_start, before=before,
                                        last_start=last_start, last=last))
        self.notes.append(self.text("change", month=self.months[0]))
        self.summary = {self.text("now"): self.text("as_of")}
        self.base = ""

    def text(self, key, **values):
        return say(self.language, "cmp.month." + key, **values)

    def remaining(self):
        left = self.reader.remaining()
        if left <= 0:
            raise TimeoutError
        return min(records.TIMEOUT, left)

    def part(self, name, read, *, required=False):
        """One refusal per unavailable part. Discard a late reply even if the transport returned it."""
        try:
            self.remaining()
            result = read()
            self.remaining()
            return result
        except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
            raise
        except _Unavailable as exc:
            refusal = exc.refusal
        except TimeoutError:
            refusal = dict(error="too_slow")
        except (erp.ErpError, erp.HTTPException, OSError, ArithmeticError, ValueError):
            refusal = dict(error="unavailable")
        reason = {"too_slow": "timeout", "books_timeout": "timeout", "erp_refused": "access", "access_denied": "access",
                  "unknown_field": "fields", "fields_unverified": "fields", "not_runnable": "report"}.get(
                      refusal["error"])
        if self.reader.remaining() <= 0:
            reason = "timeout"
        why = self.text(reason) if reason else refusal.get("why") or self.text("unavailable")
        note = self.text("skip", part=name, why=why)
        if required:
            raise _Unavailable(dict(refusal, why=note))
        self.notes.append(note)

    def fields(self, reg, head, lines=(), *, unchecked=None):
        self.remaining()
        fields = [*head, *lines]
        _check(self.hr_gate(register=reg) or records._read_refusal(reg, head[0], fields)
               or c._listing(self.session, reg, fields, unchecked=unchecked))
        return True

    def read(self, reg, head, lines=(), *, period=None):
        self.remaining()
        result = c._read(self.reader, c.MONTH, reg, head, list(lines), {}, self.language, period=period)
        if isinstance(result, dict):
            if getattr(self.reader, "last_status", None) in (401, 403):
                raise _Unavailable(dict(error="access_denied", register=reg))
            _check(result)
        return result

    def invoices(self, reg, head, lines=()):
        # The newer range can include days after the previous month's cutoff.
        selected = {month: [] for month in self.months}
        ends = dict(zip(self.months, (end for _, end in self.periods)))
        for start, end in invoice_ranges(self.periods):
            for row in self.read(reg, head, lines, period=start + ":" + end):
                day = (row[0] if lines else row).get(head[0])
                if not day:
                    raise _Unavailable(dict(error="unavailable"))
                if start <= day <= end and day <= ends.get(day[:7], ""):
                    selected[day[:7]].append(row)
        return list(selected.values())

    def row(self, label, values, *, margin=False):
        if all(value == 0 for value in values):
            self.notes.append(self.text("zero", part=label))
            return
        current, _, last = values
        if "" in (current, last):
            change = percent = ""
        elif margin:
            change, percent = current - last, ""
        else:
            change, percent = c._changes(Decimal(current), Decimal(last))
            if last < 0:
                self.negative.add(label)
        cells = [label, *values, change, percent]
        self.rows.append(dict(zip(self.header, map(c._printed, cells))))

    def currency(self):
        self.fields("BaseCurBlock", ["BaseCur1"])
        rows = self.read("BaseCurBlock", ["BaseCur1"])
        return next((r["BaseCur1"] for r in rows if r.get("BaseCur1")), "")

    def sales(self):
        head = c._SALES_FIELDS.split()
        self.fields("IVVc", head)
        unchecked = set()
        for field, label in (("CustCode", self.text("customers")), ("TotGP", say(self.language, "cmp.column.profit"))):
            if self.part(label, lambda: self.fields("IVVc", [field], unchecked=unchecked)):
                head.append(field)
        periods = self.invoices("IVVc", head)
        # A damaged optional amount must not prevent the sales calculation.
        for invoices in periods:
            for invoice in invoices:
                try:
                    if not Decimal(invoice.get("TotGP") or 0).is_finite():
                        raise ArithmeticError
                except ArithmeticError:
                    invoice.pop("TotGP", None)
                    if "TotGP" in head:
                        head.remove("TotGP")
                        self.notes.append(self.text("no_field"))
        return periods, head, unchecked

    def sales_rows(self, periods, head, unchecked):
        profit = c._GrossProfit()
        profit.unchecked = unchecked
        rule = (records.load("IVVc") or {}).get("count_rule") or c._COUNT
        sales, customers, gross, margins = [], [], [], []
        for (start, end), invoices in zip(self.periods, periods):
            spec = dict(sStartDate=start, sEndDate=end, previous_year=False)
            data = {"IVVc": invoices, "BaseCurBlock": [{"BaseCur1": self.base}]}
            headings, rows, notes, _ = c._sales(data, spec, self.language, c.GROSS_PROFIT, profit=profit)
            row = rows[0]
            sales.append(row[headings[1]])
            gross.append(row[headings[3]])
            margins.append(row[headings[4]])
            kept, *_ = records.apply_count_rule(invoices, rule, {})
            customers.append(len({r["CustCode"] for r in kept if r.get("CustCode")}))
            if start == self.periods[0][0]:
                credits = sum(r.get("InvType") == "3" for r in kept)
                counted = partial(plural, self.language)
                self.notes.append(self.text("sales_count", month=self.months[0],
                    invoices=counted("cmp.month.invoices", len(kept) - credits),
                    credits=counted("cmp.month.credits", credits),
                    customers=counted("cmp.month.clients", customers[0]) if "CustCode" in head else ""))
                # The sales comparison supplies the basis and the signed net of the drafts.
                self.notes.append(notes[-3])
        self.row(self.text("sales"), sales)
        if "CustCode" in head:
            self.row(self.text("customers"), customers)
        if "TotGP" not in head:
            return
        if "TotGP" in unchecked and profit.counted:
            self.notes.append(self.text("no_field"))
            return
        costs, _ = profit.cost_summary(self.months, self.language)
        if not costs["costed"] and (costs["positive"] or costs["credits"]):
            self.notes.append(self.text("no_cost"))
            return
        blank, partial_cost = [], []
        for i, month in enumerate(self.months):
            costs, net = profit.cost_summary([month], self.language)
            missing, total = costs["missing"], costs["positive"]
            if (total and missing == total) or (not total and costs["credits"] and not costs["costed"]):
                gross[i] = margins[i] = ""
                blank.append(month)
            elif missing:
                partial_cost.append(plural(self.language, "cmp.month.partial_cost", missing,
                                           month=month, total=total, net=net))
        if blank:
            self.notes.append(self.text("blank_cost", months=", ".join(blank)))
        if partial_cost:
            self.notes.append(", ".join(partial_cost) + ".")
        self.row(say(self.language, "cmp.column.profit"), gross)
        if all(value <= 0 for value in sales):
            self.notes.append(self.text("undefined"))
        elif any(value != "" for value in margins):
            self.row(self.text("margin"), margins, margin=True)
        if any(gross) or any(value != "" for value in margins):
            self.notes.append(say(self.language, "cmp.gp.basis"))
        if any(margins) or (0 in margins and "" in margins):
            self.notes.append(self.text("points"))

    def purchases(self):
        reg, head, lines = next(c._sources(c.PURCHASES, {}))
        self.fields(reg, head, lines)
        periods = self.invoices(reg, head, lines)
        omitted = Counter()
        amount = partial(c._purchase_amount, by="month", base=self.base, omitted=omitted, require_rate=True)
        values, _, _ = c._sales_values({reg: [r for period in periods for r in period]}, "month", "", {},
            self.language, register=reg, date_field="TransDate", key_field="VECode",
            count=c._PURCHASE_COUNT, amount_for=amount)
        drafts = (dict(r[0], matrix=r) for r in periods[0] if r[0].get("OKFlag") != "1")
        valid, *_ = records.apply_count_rule(drafts, c._PURCHASE_COUNT, {"OKFlag": []})
        # With no base currency, count confirmed omissions separately from the draft warning.
        draft_omitted = omitted if self.base else Counter()
        draft_amounts = [amount(row, omitted=draft_omitted)[0] for row in valid]
        if None in draft_amounts:
            note = plural(self.language, "cmp.purchases.summary", len(valid)) + " " + self.text("draft_rate")
        else:
            net = sum(draft_amounts, Decimal(0))
            note = plural(self.language, "cmp.gp.summary", len(valid), net=f"{amount_text(self.language, net)} {self.base}".rstrip())
        notes = [self.text("purchase_count", month=self.months[0], drafts=note)]
        notes.extend(c._purchase_notes(self.language, self.base, True, omitted, "", require_rate=True)[1:])
        return [Decimal(values[m][m]) for m in self.months], notes

    def open_invoices(self, reg):
        fields = ["DueDate", "BookRVal"]
        self.fields(reg, fields)
        rows = self.read(reg, fields)
        today = self.today.isoformat()
        # The open-start DueDate range in records.find includes undated items.
        overdue = [row for row in rows if row.get("DueDate", "") < today]
        return reports._total(rows, "BookRVal"), reports._total(overdue, "BookRVal")

    def bank(self):
        entry = records.load("PMBlock") or {}
        fields = entry.get("default_fields") or []
        if not {"Code", "AccNr"} <= set(fields) or not (entry.get("balances") or {}).get("report"):
            raise _Unavailable(dict(error="fields_unverified"))
        self.fields("PMBlock", fields)
        answer = records.read_block(self.session, "PMBlock", entry, self.today.isoformat(),
                                    timeout=self.remaining(), hr_gate=self.hr_gate, remaining=self.reader.remaining)
        if "error" in answer:
            _check(answer)
        if answer.get("total") is None:
            raise _Unavailable(dict(error="unavailable", why=" ".join(answer["notes"][:2])))
        return answer

    def stock(self):
        doc = remote_catalog.report("IN/stock-list")
        if not doc:
            raise _Unavailable(dict(error="not_runnable"))
        _check(self.hr_gate(doc=doc) or reports.gate(doc, self.session))
        self.remaining()
        valued = c._valuation(doc, self.session, self.reader, exact=True)
        if isinstance(valued.get("error"), str):
            _check(valued)
        return sum((value for _, value in valued.values()), Decimal(0))

    def balance(self, key, value):
        name = self.text(key)
        if value:
            self.summary[name] = float(value)
        else:
            self.notes.append(self.text("zero", part=name))

    def collect(self):
        sales = self.part(self.text("sales"), self.sales, required=True)
        self.base = self.part(self.text("base"), self.currency) or ""
        try:
            self.sales_rows(*sales)
        except ArithmeticError:
            why = self.text("skip", part=self.text("sales"), why=self.text("unavailable"))
            raise _Unavailable(dict(error="comparison_incomplete", register="IVVc", why=why)) from None
        purchases = self.part(self.text("purchases"), self.purchases)
        if purchases:
            values, notes = purchases
            self.row(self.text("purchases"), values)
            self.notes.extend(notes)
        for key, reg in (("ar", "ARVc"), ("ap", "APVc")):
            amounts = self.part(self.text(key), partial(self.open_invoices, reg))
            if amounts:
                self.balance(key, amounts[0])
                self.balance(key + "_overdue", amounts[1])
        bank = self.part(self.text("money"), self.bank)
        if bank:
            self.balance("money", bank["total"])
            read = [r["account"] for r in bank["accounts"] if r["balance"] is not None]
            missing = [r["account"] for r in bank["accounts"] if r["balance"] is None]
            if read:
                self.notes.append(self.text("accounts", accounts=", ".join(read)))
            if missing:
                self.notes.append(self.text("no_balance", accounts=", ".join(missing)))
        stock = self.part(self.text("stock"), self.stock)
        if stock is not None:
            self.balance("stock", stock)
        self.notes.append(self.text("next"))


def run(reader, spec, select, where, sums, group_by, max_rows, language, hr_gate, *, full_table):
    if sums:
        raise reports.SpecError(say(language, "cmp.month.no_sum"))
    if group_by:
        raise reports.SpecError(say(language, "cmp.month.no_group"))
    overview = _Overview(reader, spec, language, hr_gate)
    token = reports.propagate_stops.set(True)
    try:
        overview.collect()
    except _Unavailable as exc:
        return exc.refusal
    finally:
        reports.propagate_stops.reset(token)
    rows = overview.rows
    matches = reports._prepare_where(where)
    shaped = reports.postprocess(rows, select, where, None, group_by, len(rows) if full_table else max_rows,
                                 prepared_where=matches)
    negative = (row[overview.header[0]] in overview.negative for row in rows if matches(row))
    c._negative_note(shaped, overview.header, negative, language, overview.notes)
    shaped.pop("totals")
    shaped.update(id=c.MONTH, title=overview.text("title"), spec=spec, header=overview.header,
                  summary=overview.summary, notes=overview.notes, empty=not shaped["row_count_total"])
    return reports.table_answer(shaped, max_rows, full_table=full_table, language=language)
