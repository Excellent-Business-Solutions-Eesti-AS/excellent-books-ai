"""An assigned Books activity can be decided only on the person's approval page."""
import json
import re
from xml.etree import ElementTree

from . import (approval, approval_answer, approvals, audit, changes, control, erp, privacy,
               unfinished_write, write_outcome)
from .page_texts import translated
from .preview_texts import message

_TASK = "SerNr,Mother,TodoFlag,MainPersons,OKFlag,ActType,ActResult,CUCode,PrivateFlag"
_RULE = ("Register,Closed,CustCode,Objects,AcceptanceActType,AcceptedActType,RejectedActType,"
         "NotNeededActType,CancelledActType,OKApproved")
_ZERO_FIELDS = frozenset({"OKFlag", "PrivateFlag", "Closed", "OKApproved", "Mother"})
_ERRORS = (ValueError, erp.ErpError, OSError, erp.HTTPException, ElementTree.ParseError)


def _person(session):
    code = approval_answer.person(session)
    # A configured override alone is not evidence that the login owns that code.
    if not erp.valid_approvers([code]) or (not hasattr(session, "signed_in_person")
            and session.cfg.usercode and session.cfg.usercode != session.cfg.user):
        raise ValueError
    return code


def _check_access(register):
    for reg in (register, "ActVc", "AcceptanceRulesVc"):
        if (privacy.is_blocked(reg) or privacy.is_hr(reg) or control.register_refusal(reg)
                or reg != "AcceptanceRulesVc" and control.register_refusal(reg, write=True)):
            raise ValueError


def _rows(session, register, fields, *, number=None, **params):
    path = "/" + register + ("/" + number if number else "")
    response = session.rest_get(path, fields=fields, **params)
    root = erp.link_data(response, session.company)
    if root.get("register", register) != register:
        raise ValueError
    keys = fields.split(",")
    for node in root:
        if node.tag != register or any(len(node.findall(key)) > 1 for key in keys):
            raise ValueError
        # A single-record read leaves zero fields out. The list read does not.
        yield {key: node.findtext(key) or ("0" if key in _ZERO_FIELDS else "") for key in keys}


def _document(session, register, number):
    response = session.rest_get(f"/{register}/{number}")
    root = erp.link_data(response, session.company)
    if (root.get("register", register) != register or len(root) != 1 or root[0].tag != register
            or len(root[0].findall("SerNr")) != 1 or root[0].findtext("SerNr") != number
            or len(root[0].findall("OKFlag")) > 1):
        raise ValueError
    (header, rows), = erp.records_with_lines(response.body, register)
    raw, = erp._elements(response.body, register)
    if header.get("SerNr") != number or header.get("OKFlag", "0") not in ("0", "1"):
        raise ValueError
    public = {"header": changes._public_fields(header, register),
              "lines": {n: changes._public_fields(row, register) for n, row in rows.items()}}
    return public, changes.fingerprint(header, rows, raw)


def _linked(session, task, register, number):
    # Books links the document to a parent and each child back to the document.
    links = session.record_links("ActVc", task["SerNr"])
    return (all(company in ("", session.company) for _, _, company in links)
            and {(reg, key) for reg, key, _ in links if reg != "ActVc"} == {(register, number)}
            and all(key == task["Mother"] for reg, key, _ in links if reg == "ActVc"))


def _current_task(session, old, register, number):
    task, = _rows(session, "ActVc", _TASK, number=old["SerNr"])
    if (any(task[k] != old[k] for k in ("SerNr", "Mother", "MainPersons", "ActType", "CUCode",
                                        "TodoFlag", "PrivateFlag"))
            or not _linked(session, task, register, number)):
        raise ValueError
    return task


def _tasks(session, register, number):
    tasks = approvals._linked_tasks(session, register, number, _TASK, _rows)
    if tasks is None:
        raise ValueError
    seen = set()
    for task in tasks:
        n = task["SerNr"]
        if task["PrivateFlag"] != "0" or not re.fullmatch("[1-9][0-9]*", n):
            continue
        if n in seen:
            raise ValueError
        seen.add(n)
        if _linked(session, task, register, number):
            yield task


def _rule(session, register, task, header):
    names = approvals._rule_names(register, header)
    rules = [r for r in _rows(session, "AcceptanceRulesVc", _RULE)
             if r["Register"] in names and r["Closed"] == "0"
             and r["AcceptanceActType"] and r["AcceptanceActType"] == task["ActType"]]
    own = [r for r in rules if r["CustCode"] and r["CustCode"] == task["CUCode"]]
    matching = own or [r for r in rules if not r["CustCode"]]
    for rule in matching:
        results = [rule[k] for k in approvals._RESULTS if rule[k]]
        if (not rule["AcceptedActType"] or not rule["RejectedActType"] or len(set(results)) != len(results)
                or rule["OKApproved"] not in ("0", "1")):
            raise ValueError
    # Rules for different objects must give the same meaning to both decisions.
    (accepted, rejected), = {(r["AcceptedActType"], r["RejectedActType"]) for r in matching}
    # Keep every reviewed rule for the dispatch check, independent of list order.
    return dict(AcceptedActType=accepted, RejectedActType=rejected,
                matching=sorted(matching, key=lambda r: tuple(r.values())),
                OKApproved="1" if any(r["OKApproved"] == "1" for r in matching) else "0")


def _pending(session, register, number):
    return [t for t in _tasks(session, register, number) if t["OKFlag"] == "0"]


def _names(tasks):
    return sorted({p.strip() for t in tasks for p in t["MainPersons"].split(",") if p.strip()})


def _review(session, register, number, language):
    person = _person(session)
    _check_access(register)
    changes._check_write_crash(session, register)
    changes._check_write_crash(session, "ActVc")
    if not erp.supports_1381(session.system_version):
        raise ValueError
    pending = _pending(session, register, number)
    names = _names(pending)
    own = [t for t in pending if person in (p.strip() for p in t["MainPersons"].split(","))]
    if not own:
        why = translated(language, "approval.not_yours")
        if names:
            why += " " + translated(language, "approval.waits_for").format(people=", ".join(names))
        raise changes.ChangeError(why)
    task, = own
    files = sorted(session.attach_list(register, number))
    document, digest = _document(session, register, number)
    partner = document["header"].get("VECode" if register in ("POVc", "PUVc", "VIVc") else "CustCode")
    if partner and task["CUCode"] and task["CUCode"] != partner:
        raise ValueError
    rule = _rule(session, register, dict(task, CUCode=partner or task["CUCode"]), document["header"])
    if register in approvals.STATUS_REGISTERS and approvals.checked_state(session, register, number) != "waiting":
        raise ValueError
    if person != _person(session):
        raise ValueError
    return dict(person=person, task=task, rule=rule, files=files, others=[n for n in names if n != person],
                system_version=session.system_version, digest=digest), document


def _writes(session, review):
    return tuple(("GET", erp.decision_url(session.cfg, choice, review["task"]["SerNr"],
                                          review["person"]).removeprefix(session.cfg.origin), "")
                 for choice in approval.DECISIONS)


def plan(session, store, register, number, language):
    why = translated(language, "approval.no_decision")
    if register not in erp.DECISION_REGISTERS or not re.fullmatch("[1-9][0-9]*", number):
        raise changes.ChangeError(why)
    try:
        review, document = _review(session, register, number, language)
    except (erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except _ERRORS as exc:
        raise changes.ChangeError(why) from exc
    ack = review["rule"]["OKApproved"] == "1"
    preview = dict(register=register, record_id=number, document_now=document,
                   warning=message("approval.automatic") if ack else None,
                   approval_person=review["person"], approval_people=review["others"],
                   approval_files=[name for _, name, _ in review["files"]])
    envelope = approval.Envelope(
        kind="record_change", server=session.cfg.origin, company=session.company,
        books_user=session.usercode or session.cfg.user, operation="decide", target=f"{register} {number}",
        writes=_writes(session, review), before=review["digest"], needs_ack=ack,
        preview=json.dumps(preview, sort_keys=True, ensure_ascii=False, separators=(",", ":")))
    payload = dict(register=register, record_id=number, approval="decide", review=review,
                   preview_language=language, system_version=review["system_version"],
                   **unfinished_write.plan_identity(session))
    return dict(status="planned", register=register, record_id=number, plan_id=store.issue(envelope, payload),
                note=approval.DECIDE_NOTE)


def _apply(session, approved, plan):
    data = plan.payload
    register, number = data["register"], data["record_id"]
    choice = plan._decision
    try:
        review, _ = _review(session, register, number, data["preview_language"])
        if (choice not in approval.DECISIONS or plan._via == "chat" or review != data["review"]
                or _writes(session, review) != plan.envelope.writes):
            raise ValueError
        # Listing the other approvers and reading the document can take time.
        old = review["task"]
        if _current_task(session, old, register, number) != old or _person(session) != review["person"]:
            raise ValueError
        method, path, _ = plan.envelope.writes[approval.DECISIONS.index(choice)]
    except Exception:
        return {"status": "not_attempted", "note": translated(data["preview_language"], "approval.no_decision")}
    try:
        response = session.request(session.cfg.origin + path, method=method, approved=approved)
    except erp.NotSent as exc:
        return {"status": "not_attempted", "note": write_outcome.not_sent_why(exc)}

    # HTTP 200 and an empty result are identical for a real decision and a no-op.
    # A matching concurrent change cannot turn an explicit refusal into success.
    if response.status != 200 or response.resent:
        raise ValueError
    if response.body.strip():
        erp.link_data(response, session.company)
    task = _current_task(session, old, register, number)
    expected = review["rule"]["AcceptedActType" if choice == "approve" else "RejectedActType"]
    if task["OKFlag"] != "1" or task["ActResult"] != expected:
        raise ValueError
    document, _ = _document(session, register, number)
    state = approvals.checked_state(session, register, number) if register in approvals.STATUS_REGISTERS else "unknown"
    if register in approvals.STATUS_REGISTERS and state not in (("approved", "waiting") if choice == "approve"
                                                               else ("rejected", "waiting")):
        raise ValueError
    result = {"status": "updated", "decision": choice, "approval": state,
              "confirmed": document["header"].get("OKFlag") == "1"}
    if state == "waiting" or register in ("POVc", "PUVc"):
        try:
            result["waiting_for"] = _names(_pending(session, register, number))
        except _ERRORS:
            pass  # The decision is verified. Do not reuse names from before the click.
    return result


def execute(session, approved, plan):
    try:
        result = _apply(session, approved, plan)
    except Exception:
        result = {"status": "unverified"}
    result.update(register=plan.payload["register"], record_id=plan.payload["record_id"])
    audit.record("apply_record_change", register=result["register"], lines=0,
                 outcome={"updated": "ok", "not_attempted": "failed"}.get(result["status"], "unverified"),
                 document=result["record_id"] if isinstance(session, erp.HostedSession) else None,
                 **audit.approval_facts(approved))
    return result
