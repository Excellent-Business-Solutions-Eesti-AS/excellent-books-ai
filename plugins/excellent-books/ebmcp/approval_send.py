"""Send one existing document for company approval under a normal connector approval."""
import re
from xml.etree import ElementTree

from . import approval, approvals, audit, changes, control, erp, unfinished_write, write_outcome
from .page_texts import translated
from .preview_texts import message


_HEADER = ("TransDate", "CustCode", "CustName", "Addr0", "VECode", "VEName", "InvNr",
           "Sum4", "PayVal", "CurncyCode")


def _document(session, register, number):
    response = session.rest_get(f"/{register}/{number}")
    root = erp.link_data(response, session.cfg.company)
    if (root.get("register", register) != register or len(root) != 1 or root[0].tag != register
            or len(root[0].findall("SerNr")) != 1 or root[0].findtext("SerNr") != number
            or len(root[0].findall("OKFlag")) > 1 or root[0].findtext("OKFlag", "0") not in ("0", "1")):
        raise ValueError
    (header, rows), = erp.records_with_lines(response.body, register)
    raw, = erp._elements(response.body, register)
    if header.get("SerNr") != number:
        raise ValueError
    return header, changes.fingerprint(header, rows, raw)


def _snapshot(session, register, number):
    rules = approvals.rules(session, register, fresh=True)
    state = approvals.checked_state(session, register, number)
    header, digest = _document(session, register, number)
    names = approvals._rule_names(register, header)
    partner = header.get("VECode" if register == "VIVc" else "CustCode", "").strip().casefold()
    matching = [r for r in rules or () if r.get("Closed", "0") == "0" and r["Register"] in names
                and (not partner or r.get("CustCode", "").casefold() in ("", partner))]
    # A missing flag on a list read is not proof that Books will leave the task open.
    automatic = rules is None or any(r.get("AutomaticApprovalforApprover") != "0" for r in matching)
    ack = automatic and (rules is None or any(r.get("OKApproved") != "0" for r in matching))
    reviewed = None if rules is None else sorted(changes.fingerprint(r, {}) for r in matching)
    return header, digest, state, reviewed, automatic, ack


def _key(session, register, number):
    return session.company, session.usercode, register, number


def _offered(session, key, digest, state, codes):
    # Approval activities can change without altering a single field of the invoice.
    before, status, offered = session._approval_choices.get(key, (None, None, ()))
    return (digest == before and state == status and erp.valid_approvers(codes)
            and set(codes).issubset(offered))


def plan(session, store, register, number, approvers, language):
    invalid = translated(language, "approval.send_only")
    if (register not in erp.SEND_REGISTERS or not re.fullmatch("[1-9][0-9]*", number)
            or approvers is not None and (not isinstance(approvers, list) or not erp.valid_approvers(approvers))):
        raise changes.ChangeError(invalid)
    if refused := control.register_refusal(register, write=True):
        return refused
    changes._check_write_crash(session, register)
    if session.system_version is None and not session.cookie:
        session.login()
    build = session.system_version
    try:
        if not erp.supports_1381(build):
            raise ValueError
        header, digest, state, reviewed, automatic, ack = _snapshot(session, register, number)
        if state == "unknown" or session.system_version != build:
            raise ValueError
    except (erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (ValueError, OSError, erp.ErpError, ElementTree.ParseError) as exc:
        raise changes.ChangeError(translated(language, "approval.check_send")) from exc
    if state in ("waiting", "not_required", "approved"):
        raise changes.ChangeError(translated(language, "approval." + state))
    if approvers is not None and not _offered(session, _key(session, register, number), digest, state, approvers):
        raise changes.ChangeError(invalid)
    header = changes._public_fields(header, register)
    codes = tuple(approvers or ())
    confirm = message("approval.send_to", people=", ".join(codes)) if codes else message("approval.send_preview")
    preview = {"status": "planned", "register": register, "record_id": number, "action": "update",
               "fields": [{"field": k, "value": header[k]} for k in _HEADER if header.get(k)],
               "confirm": confirm, "note": approval.APPLY_NOTE}
    if automatic:
        preview["warnings"] = [message("approval.auto_send")]
        if ack:
            preview["warnings"].append(message("approval.automatic"))
    payload = {"register": register, "record_id": number, "approval": "send", "approvers": codes,
               "send_rules": reviewed, "auto_send": automatic,
               "state": state, "preview_language": language, "system_version": build,
               **unfinished_write.plan_identity(session)}
    path = erp.approval_send_url(session.cfg, register, number, codes).removeprefix(session.cfg.origin)
    return changes._issue_change(session, store, preview, payload, (("GET", path, ""),), None, digest,
                                 approving=ack)


def _reply(response):
    if response.status != 200:
        raise ValueError
    if not response.body.strip():
        return "", []
    root = ElementTree.fromstring(response.body)
    if root.tag == "data" and not len(root) and not root.attrib and not (root.text or "").strip():
        return "", []
    if (root.tag != "data" or [node.tag for node in root] not in (["res"], ["res", "DummyVc"])
            or root.find(".//error") is not None or len(root[0])):
        raise ValueError
    reason = root[0].get("errstr", "").strip()
    if reason:
        if root[0].get("newdata") or root.findtext("DummyVc/selectapprovers") == "1":
            raise ValueError
        if erp.withholds_books_wording():
            reason = erp.WITHHELD
        return reason, []
    choice = root.find("DummyVc")
    if choice is not None and choice.findtext("selectapprovers") == "1":
        if len(root.findall("DummyVc/availapprovers")) != 1:
            raise ValueError
        codes = [code.strip() for code in choice.findtext("availapprovers", "").split(",")]
        if not erp.valid_approvers(codes):
            raise ValueError
        return "", codes
    return "", []


def _send(session, approved, plan):
    payload = plan.payload
    register, number, codes = payload["register"], payload["record_id"], payload["approvers"]
    try:
        changes._check_write_crash(session, register)
        sequence = changes._server_sequence(session, register)
        _, digest, state, reviewed, automatic, ack = _snapshot(session, register, number)
        if (reviewed != payload["send_rules"] or automatic != payload["auto_send"]
                or ack != plan.envelope.needs_ack):
            return {"status": "not_attempted",
                    "note": translated(payload["preview_language"], "approval.rule_changed")}
        key = _key(session, register, number)
        url = erp.approval_send_url(session.cfg, register, number, codes)
        if (digest != plan.envelope.before or state != payload["state"] or state not in ("not_sent", "rejected")
                or session.system_version != payload["system_version"]
                or codes and not _offered(session, key, digest, state, codes)
                or plan.envelope.writes != (("GET", url.removeprefix(session.cfg.origin), ""),)):
            raise ValueError
    except Exception:
        return {"status": "not_attempted", "note": translated(payload["preview_language"], "approval.check_send")}
    choices = session._approval_choices
    choices.pop(key, None)
    try:
        response = session.request(url, method="GET", approved=approved)
    except erp.NotSent as exc:
        return {"status": "not_attempted", "note": write_outcome.not_sent_why(exc)}
    after = approvals.checked_state(session, register, number)
    header, _ = _document(session, register, number)
    reason, offered = _reply(response)
    if reason:
        if after != state or not changes._unchanged_sequence(session, register, sequence):
            return {"status": "unverified"}
        return {"status": "refused", "why": reason, "erp_explanations": {"approval": reason},
                "proof": write_outcome.READ_BACK_PROOF}
    if offered:
        if (choices is not session._approval_choices or after != state
                or not changes._unchanged_sequence(session, register, sequence)):
            return {"status": "unverified"}
        if len(choices) >= 50:
            choices.pop(next(iter(choices)))
        choices[key] = digest, state, tuple(offered)
        return {"status": "not_saved", "approvers": offered,
                "next": translated(payload["preview_language"], "approval.choose")}
    if after == "waiting":
        return {"status": "updated", "approval": after}
    if after == "approved":
        return {"status": "updated", "approval": after, "confirmed": header.get("OKFlag") == "1"}
    return {"status": "unverified"}


def execute(session, approved, plan):
    try:
        result = _send(session, approved, plan)
    except Exception:
        # A lost or ambiguous answer must leave the recovery marker in place.
        result = {"status": "unverified"}
    result.update(register=plan.payload["register"], record_id=plan.payload["record_id"])
    status = result["status"]
    audit.record("apply_record_change", register=result["register"], lines=0,
                 outcome={"updated": "ok", "not_attempted": "failed", "not_saved": "refused"}.get(status, status),
                 document=result["record_id"] if isinstance(session, erp.HostedSession) else None,
                 **audit.approval_facts(approved))
    return result
