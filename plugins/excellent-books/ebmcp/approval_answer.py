"""Approvals for the signed-in person and the history of one document."""
import re
from decimal import Decimal, InvalidOperation

from . import approvals, control, erp, page_texts, privacy, reports
from .comparison_texts import say
from .year_check import _read, _show

ID = "MCP/approvals"
_LIMIT = 25
_ASKED = (r"\b(approvals?|approvers?|kooskõlasta\w*|kooskõlastus\w*|kooskõlastaj\w*)\b|"
          r"\bkes (?:peab (?:ostu|müügi)?arve \d+ kinnitama|kinnitas (?:ostu|müügi)?arve \d+)\b|"
          r"\bminu kinnitada\b|\bis (?:sales |purchase )?order \d+ approved\b|"
          r"\b(who|what|which|must i|do i)\b.*\bapprove[sd]?\b|\bwhat (waits|is waiting) for me\b|"
          r"\b(why (can.?t|cannot|can not) i confirm|miks (ma )?ei saa kinnitada)\b.*\b(invoice|arve)\w*|"
          r"\bmiks\b.*(?:arve\w*.*ei saa kinnitada|ei saa\b.*arve\w*.*kinnitada)|"
          r"\boot(?:ab|avad) minu (kinnitust|heakskiitu)\b")
# Only known document layouts. A link to an activity is the parent task, never another document.
_CUSTOMER = "CustCode Addr0 Sum4 CurncyCode"
_SUPPLIER = "VECode VEName PayVal CurncyCode"
_DOCUMENTS = {
    "IVVc": ("cmp.late.sales_invoice", _CUSTOMER), "VIVc": ("cmp.late.purchase_invoice", _SUPPLIER),
    "QTVc": ("cmp.quote.quotation", _CUSTOMER), "ORVc": ("cmp.approval.order", _CUSTOMER),
    "POVc": ("cmp.way.purchase", "VECode Addr0 Sum4 CurncyCode"),
    "PUVc": ("cmp.late.goods_receipt", _SUPPLIER),
    "OPVc": ("cmp.late.supplier_payment", "CurPayVal PayCurCode"),
    "ExpVc": ("cmp.late.expense_claim", "Person Name PayVal CurncyCode"),
}
_NUMBER = re.compile("[1-9][0-9]{0,11}")
_STOP = (control.Stopped, erp.SignInAgain, erp.CompanyAccessError, erp.RestApiNotAllowed)


def matches(question, keywords):
    return bool(re.search(_ASKED, f"{question or ''} {keywords or ''}".casefold()))


def text(language, key, **values):
    return say(language, "cmp.approval." + key, **values)


def entry(make, rid):
    label = " / ".join(text(lang, "spec") for lang in ("en", "et"))
    return make(rid, "modNL", *(text(lang, key) for key in ("name", "question") for lang in ("en", "et")),
                _ASKED, {"document": dict(type="string", label=label)})


def check_spec(spec, language, today):
    if "document" in spec:
        reg, _, number = str(spec["document"]).partition(":")
        if reg not in _DOCUMENTS or not _NUMBER.fullmatch(number):
            raise reports.SpecError(text(language, "spec"))


def excel_spec(field, value, language):
    return text(language, "spec"), value


def headings(language, spec):
    columns = ("cmp.change.document", "cmp.late.number")
    if spec.get("document"):
        columns += ("cmp.way.state", "cmp.approval.person", "cmp.approval.decision", "cmp.late.date")
    else:
        columns += ("cmp.approval.partner", "cmp.accrual.amount", "cmp.pay.currency", "cmp.approval.since")
    return [say(language, key) for key in columns]


def person(session):
    lookup = getattr(session, "signed_in_person", None)
    if lookup:
        code = lookup()
    else:
        if isinstance(session, erp.HostedSession):
            return None
        if isinstance(session, erp.Session) and not session.cookie:
            session.login()
        # A configured report code does not prove that this login owns the tasks.
        cfg = getattr(session, "cfg", None)
        if getattr(cfg, "usercode", None) and cfg.usercode != cfg.user:
            return None
        code = session.usercode if getattr(session, "usercode_resolved", False) else None
    if isinstance(code, str) and code.isprintable() and "," not in code and "\ufffd" not in code:
        return code.strip()


class _Links:
    """Budget and exclusions are shared by all rows, including failed lookups."""

    def __init__(self, reader, hr_gate, budget):
        self.reader, self.hr_gate, self.left = reader, hr_gate, budget
        self.hidden = self.more = 0

    def document(self, task):
        if task.get("PrivateFlag") != "0" or not _NUMBER.fullmatch(task.get("SerNr", "")):
            self.hidden += 1
            return
        if not self.left or self.reader.remaining() <= 0:
            self.more += 1
            return
        self.left -= 1
        session = self.reader.session
        try:
            links = session.record_links("ActVc", task["SerNr"], timeout=self.reader.remaining())
        except _STOP:
            raise
        except (erp.ErpError, OSError, erp.HTTPException, ValueError):
            links = []
        targets = {(reg, key, company) for reg, key, company in links if reg != "ActVc"}
        if len(targets) == 1:
            reg, number, company = targets.pop()
            if (company in ("", session.company) and _NUMBER.fullmatch(number)
                    and not privacy.is_blocked(reg) and not privacy.is_hr(reg)
                    and reg in _DOCUMENTS and not self.hr_gate(register=reg) and not control.register_refusal(reg)):
                return reg, number
        self.hidden += 1

    def notes(self, language):
        return [text(language, key, n=n) for key, n in (("hidden", self.hidden), ("more", self.more)) if n]


def _waiting(reader, language, hr_gate, code):
    tasks = _read(reader, "ActVc", "TodoFlag SerNr MainPersons OKFlag PrivateFlag TransDate CUName CUCode",
                  {}, language, hr_gate, period="6", filters={"filter.OKFlag": "0", "listfilter.MainPersons": code})
    if tasks is None:
        reader.unsure = True
        return [], [text(language, "unread")]
    links, rows = _Links(reader, hr_gate, _LIMIT), []
    can_decide = False
    for task in sorted(tasks, key=lambda a: a.get("TransDate", "")):
        if (task.get("TodoFlag") != "6" or task.get("OKFlag", "0") != "0"
                or code not in (p.strip() for p in task.get("MainPersons", "").split(","))):
            continue
        target = links.document(task)
        if not target:
            continue
        reg, number = target
        name, fields = _DOCUMENTS[reg]
        docs = _read(reader, reg, "SerNr " + fields, {}, language, hr_gate, period=number, filters={})
        if not docs or len(docs) != 1 or docs[0].get("SerNr") != number:
            links.hidden += 1
            continue
        doc = docs[0]
        can_decide |= reg in erp.DECISION_REGISTERS
        party = next((doc[k] for k in ("VEName", "Addr0", "Name", "VECode", "CustCode", "Person") if doc.get(k)), "")
        value, currency = fields.split()[-2:]
        try:
            amount = Decimal(doc.get(value, ""))
        except InvalidOperation:
            amount = Decimal("NaN")
        rows.append((say(language, name), number, party or task.get("CUName") or task.get("CUCode", ""),
                     float(amount) if amount.is_finite() else "", doc.get(currency, ""), _show(task.get("TransDate", ""))))
    notes = links.notes(language)
    if links.hidden or links.more:
        reader.unsure = True
    if can_decide:
        notes.append(text(language, "decide") + ' plan_record_change(register, record_id, approval="decide")')
    return rows, notes if notes or rows else [text(language, "none")]


def _detail(reader, document, language, hr_gate, code):
    reg, number = document.split(":")
    confirmable = reg in ("IVVc", "VIVc", "ORVc")
    fields = "SerNr OKFlag" if confirmable else "SerNr"
    docs = _read(reader, reg, fields, {}, language, hr_gate, period=number, filters={})
    if not docs or len(docs) != 1 or docs[0].get("SerNr") != number:
        return [], [text(language, "unread")]
    session = reader.session
    state = approvals.checked_state(session, reg, number)
    links = _Links(reader, hr_gate, _LIMIT - 1)  # One link read starts from the document.

    def visible(task):
        target = links.document(task)
        if target and target != (reg, number):
            links.hidden += 1
        return target == (reg, number)

    people = approvals.people(session, reg, number, visible=visible) if not hr_gate(register="ActVc") else None
    prefix = (say(language, _DOCUMENTS[reg][0]), number, text(language, state))
    rows = [(*prefix, p["person"], text(language, p["state"]), _show(p["date"])) for p in people or []]
    if reg in ("POVc", "PUVc"):
        note = text(language, "no_status")
    elif state == "not_required" and confirmable and docs[0].get("OKFlag") == "1":
        note = text(language, "confirmed")
    elif state == "not_required" and confirmable and docs[0].get("OKFlag") == "0":
        note = text(language, "try_confirm")
        reader.approval_confirmation = dict(register=reg, record_id=number, fields={"OKFlag": "1"}, language=language)
    elif state == "waiting":
        pending = sorted({p["person"] for p in people or [] if p["state"] == "open"})
        if code in pending and reg in erp.DECISION_REGISTERS:
            note = text(language, "wait")
        elif pending:
            note = page_texts.translated(language, "approval.waits_for").format(people=", ".join(pending))
        else:
            note = page_texts.translated(language, "approval.waiting")
    elif state == "not_sent" and reg == "OPVc":
        note = page_texts.translated(language, "approval.send_books")
    elif state in ("unknown", "not_sent"):
        note = page_texts.translated(language, "approval.unknown" if state == "unknown" else "approval.send")
    else:
        note = text(language, "revise" if state == "rejected" else "done")
    notes = [note, *links.notes(language)]
    if people is None:
        notes.append(text(language, "links"))
        notes.append(page_texts.translated(language, "approval.incomplete"))
    return rows or [(*prefix, "", "", "")], notes


def run(reader, spec, language, hr_gate, today):
    session, title = reader.session, text(language, "name")
    code = person(session)
    if not code:
        reader.unsure = True
        return title, [], [text(language, "identity")]
    cookie = getattr(session, "cookie", None)
    rows, notes = (_detail(reader, spec["document"], language, hr_gate, code) if spec.get("document")
                   else _waiting(reader, language, hr_gate, code))
    if cookie != getattr(session, "cookie", None):
        reader.unsure = True
        return title, [], [text(language, "identity")]
    return title, rows, notes
