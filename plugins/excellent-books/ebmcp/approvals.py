"""Company approval rules and activities in Books. These reads never approve a write."""

import re
from time import monotonic
from xml.etree import ElementTree

from . import control, erp, page_texts, privacy, write_outcome
from .preview_texts import _number_key, message, record_type


STATUS_REGISTERS = erp.APPROVAL_STATUS_REGISTERS
_SALES_RULES = {"1": ("6", "Sales Invoices"), "2": ("8", "Sales Cash Notes"),
                "3": ("7", "Sales Credit Notes")}
_RULE_NAMES = {
    "POVc": ("0", "Purchase Orders"), "VIVc": ("2", "Purchase Invoices"),
    "ExpVc": ("3", "Expenses"),
    "QTVc": ("4", "Quotations"), "ORVc": ("5", "Sales Orders"),
    "IVVc": tuple(name for pair in _SALES_RULES.values() for name in pair),
    "PUVc": ("11", "Goods Receipts"), "OPVc": ("Payments",),
}
_STATES = {"0": "not_required", "2": "not_sent", "3": "waiting", "4": "approved", "5": "rejected"}
_RESULTS = {"AcceptedActType": "approved", "RejectedActType": "rejected",
            "NotNeededActType": "not_needed", "CancelledActType": "cancelled"}
_READ_ERRORS = (erp.ErpError, OSError, erp.HTTPException, ValueError, write_outcome.ReadFailed, ElementTree.ParseError)


def _allowed(register):
    return not (privacy.is_blocked(register) or privacy.is_hr(register) or control.register_refusal(register))


def _read(session, register, **params):
    response = session.rest_get("/" + register, **params)
    return write_outcome.checked_records(response, register)


def state(session, register, number):
    """Books also returns zero for a missing document. First prove that the number exists."""
    number = str(number)
    if register not in STATUS_REGISTERS or not re.fullmatch("[0-9]+", number) or not _allowed(register):
        return "unknown"
    try:
        response = session.rest_get(f"/{register}/{number}", fields="SerNr")
        if response is None:
            return "unknown"
        root = erp.link_data(response, session.cfg.company)
        if (root.get("register", register) != register or len(root) != 1 or root[0].tag != register
                or len(root[0].findall("SerNr")) != 1
                or root[0].findtext("SerNr") != number):
            return "unknown"
    except (erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except _READ_ERRORS:
        return "unknown"
    return checked_state(session, register, number)


def checked_state(session, register, number):
    """For a document just identified by the planner's full read or the dispatch check."""
    if register not in STATUS_REGISTERS or not _allowed(register) or not hasattr(session, "sub_action"):
        return "unknown"
    try:
        response = session.sub_action("checkapprovalstatus", regname=register, id=number)
        if response is None or response.status != 200 or not response.body:
            return "unknown"
        root = ElementTree.fromstring(response.body)
        if (root.tag != "data" or [node.tag for node in root] != ["res", "DummyVc"]
                or root[0].get("errstr") != "" or root[0].get("regname") != "DummyVc"
                or root.find(".//error") is not None or len(root.findall(".//approvalstatus")) != 1):
            return "unknown"
        code = root[1].findtext("approvalstatus")
        if code == "0" and root[1].findtext("message", "").strip():
            return "unknown"
        return _STATES.get(code, "unknown")
    except (erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except _READ_ERRORS:
        return "unknown"


def _company_rules(session, fresh):
    """Keep the company's rules on this session only. A failed read can be retried."""
    if not _allowed("AcceptanceRulesVc"):
        return None
    company = session.cfg.company
    cached = getattr(session, "_approval_rules", None)
    now = monotonic()
    if fresh or cached is None or cached[0] != company or now - cached[2] >= 600:
        session._approval_rules = None
        try:
            fields = ("Register,Closed,CustCode,Objects,AutomaticApprovalforApprover,OKApproved,"
                      "AcceptanceActType," + ",".join(_RESULTS))
            response = session.rest_get("/AcceptanceRulesVc", fields=fields)
            if response is None:
                return None
            root = erp.link_data(response, company)
            if root.get("register", "AcceptanceRulesVc") != "AcceptanceRulesVc":
                return None
            rows = []
            for node in root:
                if (node.tag != "AcceptanceRulesVc" or not node.findtext("Register")
                        or node.findtext("Closed", "0") not in ("0", "1")
                        or any(len(node.findall(key)) > 1 for key in (
                            "Register", "Closed", "CustCode", "AutomaticApprovalforApprover", "OKApproved"))):
                    return None
                row = {field.tag: field.text.strip() for field in node if field.text}
                if node.get("sequence"):
                    row["_sequence"] = node.get("sequence")
                rows.append(row)
        except (erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
            raise
        except _READ_ERRORS:
            return None
        cached = session._approval_rules = (company, rows, now)
    return cached[1]


def rules(session, register, *, fresh=False):
    rows = _company_rules(session, fresh)
    return None if rows is None else [r for r in rows if r["Register"] in _RULE_NAMES[register]]


def _result(activity, company_rules):
    if activity.get("OKFlag", "0") == "0":
        return "open"
    matches = [r for r in company_rules if not r.get("AcceptanceActType")
               or r["AcceptanceActType"] == activity.get("ActType")]
    own = [r for r in matches if r.get("CustCode") and r["CustCode"] == activity.get("CUCode")]
    result = activity.get("ActResult")
    applicable = own or [r for r in matches if not r.get("CustCode")]
    found = {state for rule in applicable for field, state in _RESULTS.items()
             if result and rule.get(field) == result}
    return found.pop() if len(found) == 1 else "unknown"


def _linked_tasks(session, register, number, fields, read):
    """Read each parent's children, or the task itself for a direct document link."""
    links = {key for reg, key, company in session.record_links(register, str(number))
             if reg == "ActVc" and company in ("", session.cfg.company) and re.fullmatch("[1-9][0-9]*", key)}
    if len(links) > 20:
        return None
    tasks = []
    for key in sorted(links):
        children = read(session, "ActVc", fields=fields, sort="Mother", range=key)
        found = [t for t in children if t.get("TodoFlag") == "6" and t.get("Mother") == key]
        if not found:
            direct = read(session, "ActVc", fields=fields, sort="SerNr", range=key)
            found = [t for t in direct if t.get("TodoFlag") == "6" and t.get("SerNr") == key
                     and t.get("Mother") not in links]
        tasks.extend(found)
        if len(tasks) > 20:
            return None
    return tasks


def people(session, register, number, *, visible=None):
    """On 1381 the document links to a parent task. Its children carry the actual results.
    A detailed report checks each child's links and distinguishes unreadable from empty."""
    if (register not in _RULE_NAMES or not _allowed(register) or not _allowed("ActVc")
            or not hasattr(session, "record_links") or not re.fullmatch("[0-9]+", str(number))):
        return None if visible else []
    try:
        fields = "SerNr,Mother,TodoFlag,MainPersons,OKFlag,ActType,ActResult,CUCode,TransDate,EndDate,PrivateFlag"
        rows = _linked_tasks(session, register, number, fields, _read)
        if rows is None:
            return None
        relevant = [a for a in rows if (visible is None or visible(a)) and a.get("PrivateFlag", "0") == "0"]
        company_rules = (rules(session, register) or []) if any(a.get("OKFlag") == "1" for a in relevant) else []
    except (erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except _READ_ERRORS:
        return None if visible else []
    result = []
    for activity in relevant:
        status = _result(activity, company_rules)
        date = activity.get("TransDate", "") if status == "open" else activity.get("EndDate", "")
        for person in activity.get("MainPersons", "").split(","):
            if person.strip():
                result.append({"person": person.strip(), "state": status, "date": date})
    return result


def _rule_names(register, header):
    names = _RULE_NAMES[register]
    if register == "IVVc":
        fields = {k.casefold(): v for k, v in header.items()}
        return _SALES_RULES.get(_number_key(fields.get("invtype")), names)
    return names


def _applies(opened, register, header):
    names = _rule_names(register, header)
    fields = {k.casefold(): v for k, v in header.items()}
    field = "vecode" if register in ("POVc", "PUVc", "VIVc") else "custcode"
    partner = fields.get(field, "").strip().casefold()
    unknown_supplier = register in ("POVc", "PUVc") and not partner
    return any(r["Register"] in names and (unknown_supplier or r.get("CustCode", "").casefold() in ("", partner))
               for r in opened)


def review(session, register, number, confirming, language, *, dispatch=False, conversion=False, header=None,
           before_change=None):
    """Check company rules first. Recheck confirmations and conversions before sending."""
    if register not in STATUS_REGISTERS and register not in ("POVc", "PUVc", "ExpVc"):
        return []
    can_check = number and register in STATUS_REGISTERS
    if not can_check and not confirming:
        return []
    rows = _company_rules(session, dispatch)
    if rows is None and not (confirming or conversion):
        return []
    opened = [r for r in rows or () if r.get("Closed", "0") == "0"]
    if rows is not None and not opened:
        return []
    if register == "ExpVc":
        if rows is None:
            return [message("approval.unknown")]
        return [message("approval.rule")] if any(r["Register"] in _RULE_NAMES[register] for r in opened) else []
    # Books checks the saved amounts and partner, before this change takes effect.
    if number and confirming and before_change is not None and any(
            _applies(opened, register, doc) for doc in (before_change, header)):
        return {"error": "refused", "register": register, "record_id": number,
                "why": page_texts.translated(language, "approval.change_first")}
    if not can_check:
        if rows is None:
            return [message("approval.unknown")]
        if register == "IVVc" and not number:
            # Books defaults a new invoice to a normal sale. An existing type may be unreadable.
            header = {"InvType": "1", **(header or {})}
        if not _applies(opened, register, header or {}):
            return []
        if register not in STATUS_REGISTERS:
            return [message("approval.rule")]
        return {"error": "refused", "register": register,
                "why": page_texts.translated(language, "approval.save_first")}

    status = checked_state(session, register, number)
    if status == "unknown":
        return [message("approval.unknown")] if confirming or conversion else []
    if status == "approved" and not conversion and (not confirming or before_change is not None):
        return [message("approval.edit_approved")]
    if status not in ("not_sent", "waiting", "rejected"):
        return []
    key = "approval." + status
    if not (confirming or conversion):
        return [message(key)] if status == "waiting" else []
    refusal = {"error": "refused", "register": register, "record_id": number,
               "approval": status, "why": page_texts.translated(language, key)}
    approvers = people(session, register, number)
    if approvers is None:
        refusal["why"] += " " + page_texts.translated(language, "approval.incomplete")
    elif approvers:
        refusal["people"] = approvers
    if conversion:
        refusal["why"] = f"{record_type(register, {}, language)} {number}. " + refusal["why"]
    if status == "not_sent":
        refusal["next"] = (page_texts.translated(language, "approval.send") +
                           f' plan_record_change(register="{register}", record_id="{number}", approval="send")')
    return refusal
