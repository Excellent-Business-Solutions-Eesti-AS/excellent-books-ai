"""Talking to one Excellent Books server: REST (`/api/N/…`) and WebExcellentAPI.

Session rule, measured in the HUGE database project and confirmed here: `Authorization: Basic`
goes out ONCE, to log in; every later call carries the `HSESSION` cookie. Each Basic login makes
the ERP build a whole server session (login plus user-context load), so per-call Basic hammers
it. The ERP drops idle sessions, so a 401/403 triggers one re-login and retry. A 401 that says
"no access to company" is an access refusal and stops the request immediately.

WebExcellentAPI honours the same cookie (measured 2026-09-14), so one login serves both APIs.
Attachment uploads are never replayed.
"""
from __future__ import annotations

import base64
import html
import http.client
import json
import os
import re
import select
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass, replace
from http.client import HTTPException, IncompleteRead
from io import BytesIO
from threading import Event, Lock, Timer
from typing import Callable, Iterator, Optional
from weakref import WeakSet, WeakValueDictionary
from xml.etree import ElementTree

from .config import Config, ConfigError, _API_COMPANY_PATH, _company_code, _decode_company_code
from . import approval, attachments, kept_names


# A form without a charset is read as Latin-1 by the ERP: "OÜ" is stored as "OÃ" (measured 15.10).
FORM_CONTENT_TYPE = "application/x-www-form-urlencoded; charset=UTF-8"
MYSTANDARD_USER = "MyStandard"


BUSY_ADVICE = ('Send slow questions one at a time and put several codes in one call, '
               'for example run_report("MCP/customer-overview", {"customer":["10003", "10009"]}).')


UUID_SORT_REFUSAL = ("Sorting by UUID restarts Excellent Books. Sort by the record's own key.")


class ErpError(Exception):
    pass


class AttachmentAccessDenied(ErpError):
    """The Books user cannot read the WebExcellentAPI attachment list."""


class CompanyAccessError(ErpError):
    """Books refused access to the session's configured company."""

    _message = "Excellent Books denied access to company {company}."

    def __init__(self, company: str | int):
        self.company = _company_code(company)
        super().__init__(self._message.format(company=self.company))


class SignInAgain(ErpError):
    """A hosted connection needs a fresh sign-in from the user."""


class MyStandardUnavailable(OSError):
    """MyStandard could not complete the current token request."""

    def __init__(self, message: str = "MyStandard did not answer. Try again in a minute."):
        super().__init__(message)


class CallerTokenExpired(SignInAgain):
    """A hosted call outwaited the access token it came with: nothing more is sent, the grant
    stays (the client renews the token itself). A SignInAgain so every place that answers an
    ended session as itself answers this as itself too; the server tells the two apart."""


class NotSent(ErpError):
    """No write was processed: an executor reports it `not_attempted`.

    The connector stopped before dispatch, or Books rejected the first send before processing it.
    """


class MyStandardReportRefused(NotSent):
    """This Books build is not enabled for MyStandard reports."""


class _MyStandardUnavailableNotSent(MyStandardUnavailable, NotSent):
    """The bearer could not be obtained before sending the requested operation."""


def _linked_receipt(kind, form) -> bool:
    """A receipt for a purchase order, alone or one of several, is never sent twice: it could exceed the balance just checked."""
    return kind in ("goods_receipt", "records") and "set_row_field.0.OrdRow=" in form


class UnapprovedWrite(NotSent):
    """Refused before any HTTP: no matching, live approval covers this write."""


class WritePolicyRefused(NotSent):
    """A write was stopped before processing, with a reason safe to show to the person."""


class _CompanyAccessWriteRefused(CompanyAccessError, WritePolicyRefused):
    """Books denied the company before a write could be processed."""

    _message = CompanyAccessError._message + " Nothing was saved."


WRITE_CHECK_FAILED = ("The write settings could not be checked before this change was sent. "
                      "Nothing was sent.")
GUARD_CHECK_FAILED = ("The connector's stop settings could not be checked before this change was "
                      "sent. Nothing was sent.")


class SignInAgainNotSent(SignInAgain, NotSent):
    """Hosted: the Books session ended before the first send of a write, so nothing left
    (blind judge of 3485c9a, SHOULD 3). Answered as SignInAgain, recorded not_attempted."""


class CallerTokenExpiredNotSent(CallerTokenExpired, NotSent):
    """Hosted: the caller's token expired before the first send of a write; nothing left."""


def attachment_sign_in_error(exc: SignInAgain, *, sent: bool) -> SignInAgain:
    """A failed list login describes the list request. Classify the upload separately."""
    if isinstance(exc, CallerTokenExpired):
        return CallerTokenExpired() if sent else CallerTokenExpiredNotSent()
    return SignInAgain() if sent else SignInAgainNotSent()


class DesktopWriteDeadline(WritePolicyRefused):
    def __init__(self):
        super().__init__("This call was running out of time, so the write was not sent.")


class WriteNotConnected(WritePolicyRefused):
    """The connection to Books was refused, or its name not found, before this write's first
    send: the socket never connected, so no byte of the request left (Astra recheck of ddce18b,
    judge (b)). Recorded not_attempted."""

    def __init__(self):
        super().__init__("Excellent Books could not be reached, so this write was not sent.")


def _never_connected(exc: BaseException) -> bool:
    """Only failures that happen before a socket connects: a refused connection (the server
    answered the connect with a reset) or a name that does not resolve. A timeout, a reset or a
    TLS failure can come after bytes left, so they are not here."""
    import socket

    reason = exc.reason if isinstance(exc, urllib.error.URLError) else exc
    return isinstance(reason, (ConnectionRefusedError, socket.gaierror))


class DesktopWriteTimeout(ErpError):
    def __init__(self):
        super().__init__("Books may have saved this record before the request timed out. "
                         "Check it in Excellent Books.")


class DesktopWriteBudget:
    """One apply call's budget, shared by its worker and its ERP requests."""

    READ_BACK_SECONDS = 5
    MIN_SEND_SECONDS = 5
    # 45 s send budget + 10 s batch read-back grace = 55 s < Desktop's ~60 s cutoff.
    # Control-file catch-up shares the time remaining in those windows.
    BATCH_READ_BACK_GRACE_SECONDS = 10

    def __init__(self, remaining: Callable[[], float], *, document: bool):
        self.remaining = remaining
        self.document = document
        self.stopped = False

    def can_write(self, remaining: Optional[float] = None) -> bool:
        if remaining is None:
            remaining = self.remaining()
        if remaining >= self.MIN_SEND_SECONDS + self.READ_BACK_SECONDS:
            return True
        self.stopped = True
        return False

    def check_write(self) -> None:
        if not self.can_write():
            raise DesktopWriteDeadline()

    def request_timeout(self, timeout: float, *, write_attempt: int = 0,
                        read_grace: bool = False) -> float:
        remaining = self.remaining()
        if write_attempt and not self.can_write(remaining):
            if write_attempt > 1:
                raise DesktopWriteTimeout()    # the first attempt was sent
            raise DesktopWriteDeadline()
        if not write_attempt and _desktop_batch_read_back.get():
            remaining += self.BATCH_READ_BACK_GRACE_SECONDS
        elif read_grace and self.document:
            # Keep the existing grace for document reads, including receipt stock reads.
            remaining = min(remaining + self.READ_BACK_SECONDS,
                            max(remaining, self.READ_BACK_SECONDS))
        if remaining <= 0:
            raise TimeoutError("The Desktop write call ran out of time.")
        return min(timeout, remaining)


desktop_write_budget: ContextVar[Optional[DesktopWriteBudget]] = ContextVar(
    "desktop_write_budget", default=None)
_desktop_batch_read_back: ContextVar[bool] = ContextVar("desktop_batch_read_back", default=False)
desktop_read_remaining: ContextVar[Optional[Callable[[], float]]] = ContextVar(
    "desktop_read_remaining", default=None)


def desktop_read_timeout(timeout: float) -> float:
    """Cap each dispatch, including login and retries, by the plugin call or hosted turn."""
    remaining = desktop_read_remaining.get()
    if remaining is not None:
        timeout = min(timeout, remaining())
        if timeout <= 0:
            raise TimeoutError("The Desktop read call ran out of time.")
    return timeout


@contextmanager
def desktop_batch_read_back():
    """Allow only the batch's final verification reads to use its extra time."""
    token = _desktop_batch_read_back.set(True)
    try:
        yield
    finally:
        _desktop_batch_read_back.reset(token)


def check_desktop_write_budget() -> None:
    if budget := desktop_write_budget.get():
        budget.check_write()


class WriteConnectionLost(ErpError):
    """Books may have saved the record before the connection failed."""

    def __init__(self, books_answering: bool, suspension_reason: str, dropped: bool = False):
        super().__init__("Books stopped answering during the write; check in Excellent Books "
                         "whether the record was saved")
        self.books_answering = books_answering
        self.suspension_reason = suspension_reason
        self.dropped = dropped


# Current callers: run_report (top level), erp_fields.allowed, attach_list, record_links and TRVc
# (the `action=action` dispatcher). Two sets, so `action=action&register=report` is not a read
# (Task 11 review NIT).
READ_ACTIONS = frozenset({"report"})
READ_SUB_ACTIONS = frozenset({"getreportfilters", "getattachlist", "getrecordlinks",
                              "getreporttransaction", "getuseraccessrights", "checkapprovalstatus"})
APPROVAL_STATUS_REGISTERS = frozenset({"IVVc", "VIVc", "ORVc", "QTVc", "OPVc"})
# A different field here can restart Books. Never build this body from arguments.
PERSON_BODY = ('{"vcname":"ActVc","fieldname":"__new","rowindex":-1,"headerfields":"MainPersons:1",'
               '"rowfields":"","values":{"header":{},"rows":[]}}')
_ACCESS_ORDER = ("unknown", "none", "read", "full")
PDF_REGISTERS = ("IVVc", "ORVc", "QTVc", "VIVc")
DOWNLOAD_REPLY_BYTES = 36 * 1024 * 1024     # a 25 MB file as base64, with its wrapper


def supports_1381(version) -> bool:
    parts = str(version).split(".")
    return (len(parts) == 4 and _VERSION.fullmatch(str(version)) is not None
            and tuple(map(int, parts)) >= (8, 5, 56, 1381))


supports_record_links = supports_1381


def _at_least(version, build: int) -> bool:
    parts = str(version).split(".")
    return (len(parts) == 4 and _VERSION.fullmatch(str(version)) is not None
            and tuple(map(int, parts)) >= (8, 5, 56, build))


def supports_link_files(version) -> bool:
    return _at_least(version, 1368)


def supports_person_lookup(version) -> bool:
    """Measured through MyStandard on 1374 and 1381. Reports crash 1370 and 1377 through that sign-in alone, so
    1370 is not assumed (with a password it works on 1368)."""
    return _at_least(version, 1374)


# These action names are writes even though Books requires GET. Never add them to
# READ_SUB_ACTIONS. The same constructor binds the preview and checks the raw wire URL.
SEND_FOR_APPROVAL = "sendforapproval"
UPDATE_CONFIRMED = "updateconfirmedrecord"
DECISION_ACTIONS = {"approve": "approveactivity", "reject": "rejectactivity"}
DECISION_REGISTERS = frozenset({"IVVc", "VIVc", "ORVc", "QTVc", "POVc", "PUVc"})
# Payments stay drafts. Only these documents also have a verifiable approval state.
SEND_REGISTERS = APPROVAL_STATUS_REGISTERS - {"OPVc"}
CONVERSIONS = {
    ("QTVc", "ORVc"): "createsalesorderfromquotation",
    ("QTVc", "IVVc"): "createslinvoicefromquotation",
    ("ORVc", "SHVc"): "createdeliveryfromorder",
    ("ORVc", "IVVc"): "createslinvoicefromorder",
    ("IVVc", "IVVc"): "createslcreditinvoicefrominvoice",
}


def conversion_url(cfg, source, target, number):
    query = dict(action="action", register=CONVERSIONS[source, target], id=number, compno=cfg.company)
    if source in ("QTVc", "IVVc"):
        query["regname"] = source
    return cfg.server_root + "/WebExcellentAPI.hal?" + urllib.parse.urlencode(query)


def valid_approvers(codes):
    return (bool(codes) and all(isinstance(code, str) and re.fullmatch(r"[\w.@+-]+", code) for code in codes)
            and len({code.casefold() for code in codes}) == len(codes))


def approval_send_url(cfg, register, number, approvers=()):
    if (register not in SEND_REGISTERS or not re.fullmatch("[1-9][0-9]*", number)
            or approvers and not valid_approvers(approvers)):
        raise ValueError("Invalid approval request")
    query = dict(action="action", register=SEND_FOR_APPROVAL, id=number, compno=cfg.company, regname=register)
    if approvers:
        query["acceptanceby"] = ",".join(approvers)
    return cfg.server_root + "/WebExcellentAPI.hal?" + urllib.parse.urlencode(query)


def decision_url(cfg, decision, activity, person):
    if not re.fullmatch("[1-9][0-9]*", activity) or not valid_approvers([person]):
        raise ValueError("Invalid approval activity or person")
    query = dict(action="action", register=DECISION_ACTIONS[decision], id=activity,
                 compno=cfg.company, usercode=person)
    return cfg.server_root + "/WebExcellentAPI.hal?" + urllib.parse.urlencode(query)


def invoice_contact_url(cfg, number, person):
    query = dict(action="action", register=UPDATE_CONFIRMED, regname="IVVc", id=number,
                 usercode=person, compno=cfg.company)
    return cfg.server_root + "/WebExcellentAPI.hal?" + urllib.parse.urlencode(query)


def invoice_contact_body(name):
    # Books stores JSON Unicode escapes literally. Bind the actual text to the approval.
    return json.dumps({"content": {"fields": [{"field": "ClientContact", "value": name}]}},
                      ensure_ascii=False, separators=(",", ":"))


def _conversion_target(cfg, url, query):
    number = query.get("id", [""])[0]
    if re.fullmatch("[1-9][0-9]*", number):
        for decision, action in DECISION_ACTIONS.items():
            if query.get("register") == [action]:
                person = query.get("usercode", [""])[0]
                if valid_approvers([person]) and url == decision_url(cfg, decision, number, person):
                    return "ActVc"
        if query.get("register") == [SEND_FOR_APPROVAL]:
            target = query.get("regname", [""])[0]
            codes = query["acceptanceby"][0].split(",") if "acceptanceby" in query else ()
            if (target in SEND_REGISTERS and (not codes or valid_approvers(codes))
                    and url == approval_send_url(cfg, target, number, codes)):
                return target
        for (source, target), action in CONVERSIONS.items():
            if query.get("register") == [action] and url == conversion_url(cfg, source, target, number):
                return target
    return None


def _read_action(action: str, params: dict) -> bool:
    if action == "action":
        registers = params.get("register", [])
        return len(registers) == 1 and registers[0] in READ_SUB_ACTIONS
    return action in READ_ACTIONS


def _download_register(query: dict) -> str | None:
    """File reads have their own exact allowlist. Neither is a general web read."""
    if any(len(values) != 1 or not values[0].strip() for values in query.values()):
        return None
    if (query.keys() == {"action", "register", "id", "compno"}
            and query["action"] == ["document"] and query["register"][0] in PDF_REGISTERS):
        return query["register"][0]
    if (query.keys() == {"action", "register", "regname", "id", "file", "compno"}
            and query["action"] == ["action"] and query["register"] == ["getfile"]
            and query["regname"][0] in attachments.UPLOAD_REGISTERS):
        return query["regname"][0]
    return None


def _web_gate(url: str, method: str, server_root: str, company: str | None = None, *,
              attachment_list: bool = False, record_links: bool = False,
              report_transaction: bool = False, download_register: str | None = None,
              rights_user: str | None = None) -> tuple:
    """(web, read): whether `url` is a WebExcellentAPI call, and whether it is one allowlisted
    read. Parameter names case-folded: whether HAL reads `Action` as `action` is not measured,
    so `Action=x&action=report` counts as two actions and is refused. Shared by a first request
    and every redirect it receives (Sol re-check 2026-11-17, HIGH).

    A read also names exactly the configured `company`, once, as `compno` spelled so: Books
    answers from the company `compno` names whatever the cookie (P6), so a URL built anywhere
    but web_api, or a redirect, must not reach another one (Task 22 gate round 2, Sol SHOULD)."""
    parts = urllib.parse.urlsplit(url)
    web_path = urllib.parse.urlsplit(server_root).path + "/WebExcellentAPI.hal"
    params = {}
    for key, value in urllib.parse.parse_qsl(parts.query, keep_blank_values=True):
        params.setdefault(key.casefold(), []).append(value)
    actions = params.get("action", [])
    web = "webexcellentapi" in urllib.parse.unquote(parts.path).casefold()
    compnos = [value for key, value in urllib.parse.parse_qsl(parts.query, keep_blank_values=True)
               if key.casefold() == "compno"]
    named = [key for key, _ in urllib.parse.parse_qsl(parts.query, keep_blank_values=True)
             if key.casefold() == "compno"]
    download = (method == "GET" and download_register is not None
                and _download_register(params) == download_register)
    read = (web and parts.path == web_path and method in ("GET", "POST")
            and len(actions) == 1 and (download or _read_action(actions[0], params))
            and not any(name in CONVERSIONS.values() or name in (SEND_FOR_APPROVAL, UPDATE_CONFIRMED)
                        or name in DECISION_ACTIONS.values()
                        for name in params.get("register", ()))
            and company is not None and compnos == [company] and named == ["compno"])
    if read and actions == ["action"] and params["register"] == ["getattachlist"]:
        # Only the session can confirm the exact user and target. A redirect cannot.
        read = method == "GET" and attachment_list
    if read and actions == ["action"] and params["register"] == ["getrecordlinks"]:
        # A redirect cannot check the build or the target register.
        read = (method == "GET" and record_links
                and params.keys() == {"action", "register", "regname", "id", "compno"}
                and all(len(values) == 1 and values[0] for values in params.values()))
    if read and actions == ["action"] and params["register"] == ["getreporttransaction"]:
        read = (method == "GET" and report_transaction
                and params.keys() == {"action", "register", "number", "compno"}
                and len(params["number"]) == 1 and bool(params["number"][0]))
    if read and actions == ["action"] and params["register"] == ["checkapprovalstatus"]:
        register = params.get("regname", [""])[0]
        number = params.get("id", [""])[0]
        expected = {"action": ["action"], "register": ["checkapprovalstatus"], "compno": [company],
                    "regname": [register], "id": [number]}
        if rights_user:
            expected["usercode"] = [rights_user]
        read = (method == "GET" and rights_user is not None and register in APPROVAL_STATUS_REGISTERS
                and bool(re.fullmatch("[0-9]+", number))
                and urllib.parse.parse_qs(parts.query, keep_blank_values=True) == expected)
    if read and actions == ["action"] and params["register"] == ["getuseraccessrights"]:
        # A redirect has no session identity. MyStandard sends no usercode.
        expected = {"action": ["action"], "register": ["getuseraccessrights"], "compno": [company]}
        if rights_user:
            expected["usercode"] = [rights_user]
        read = (method == "GET" and rights_user is not None
                and urllib.parse.parse_qs(parts.query, keep_blank_values=True) == expected)
    return web, read


class RedirectRefused(ErpError):
    """An authenticated request was redirected to another origin."""


def _same_origin(a: str, b: str) -> bool:
    def origin(url):
        parsed = urllib.parse.urlsplit(url)
        port = parsed.port
        if port is None:
            port = {"http": 80, "https": 443}.get(parsed.scheme)
        return parsed.scheme, parsed.hostname, port

    return origin(a) == origin(b)


def _rest_company_path(path: str, root_path: str) -> re.Match | None:
    return re.match(re.escape(root_path) + r"/(?i:api)/([^/]+)(?:/(.*))?\Z", path, re.ASCII)


class _SameOriginRedirects(urllib.request.HTTPRedirectHandler):
    """Every redirect destination passes the gate a first request passes (Sol re-check
    2026-11-17, HIGH: an allowed GET was redirected to a same-origin `action=action&register=
    createsalesorderfromquotation` and followed): GET only, the same origin, and no
    WebExcellentAPI call that is not one allowlisted read. Refused before anything is sent to
    it. The ERP's web root rides on the request (`_ROOT`); a request without one is refused."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if getattr(req, _NO_REDIRECT, False):
            raise RedirectRefused("redirect refused for a single Books read")
        if req.get_method() != "GET":
            # A redirect changes the approved destination (302 can even turn POST into a
            # mutating GET). The original request was sent, so this is not UnapprovedWrite.
            raise RedirectRefused("redirect refused for a non-GET request")
        if not _same_origin(req.full_url, newurl):
            source = urllib.parse.urlsplit(req.full_url)
            target = urllib.parse.urlsplit(newurl)
            raise RedirectRefused("redirect refused from %s://%s to %s://%s" % (
                source.scheme, source.hostname, target.scheme, target.hostname))
        root = getattr(req, _ROOT, None)
        if root is None:
            raise RedirectRefused("redirect refused: no destination check for this request")
        web, read = _web_gate(newurl, "GET", root, getattr(req, _COMPANY, None))
        if web and not read:
            raise RedirectRefused("redirect refused to a WebExcellentAPI call that is not a "
                                  "read this connector makes")
        # Nor to another company's REST path: a cookie answers for whichever company the URL
        # names (P6), so a redirect must not choose one (Sol review of 59de990, SHOULD).
        rest = _rest_company_path(urllib.parse.urlsplit(newurl).path,
                                  urllib.parse.urlsplit(root).path)
        if rest:
            try:
                target_company = _decode_company_code(rest[1])
            except ConfigError:
                raise RedirectRefused("redirect refused to an invalid company code") from None
            if target_company != getattr(req, _COMPANY, None):
                raise RedirectRefused("redirect refused to another company")
        guard = getattr(req, _GUARD, None)
        if guard is not None:
            guard("GET", newurl)        # the signed control file's stops hold for the next hop
        before_send = getattr(req, _BEFORE_SEND, None)
        if before_send is not None:
            before_send()               # the connection is asked again before the cookie hops on
        new = super().redirect_request(req, fp, code, msg, headers, newurl)
        if new is not None:
            setattr(new, _ROOT, root)   # the next hop is checked the same way
            setattr(new, _COMPANY, getattr(req, _COMPANY, None))
            setattr(new, _GUARD, guard)
            setattr(new, _BEFORE_SEND, before_send)
        return new


_ROOT = "_ebmcp_server_root"
_REPORT_URL = re.compile(r"/WebExcellentAPI\.hal\?(?:[^#]*&)?action=report(?:&|$)")
_COMPANY = "_ebmcp_company"
_GUARD = "_ebmcp_control_guard"
_NO_REDIRECT = "_ebmcp_no_redirect"
_BEFORE_SEND = "_ebmcp_before_send"
_UNSENT_WRITE = "_ebmcp_unsent_write"


def write_register(write, api_base: str) -> Optional[str]:
    """Target for the plan's policy check and local recovery marker."""
    method, path, body = write
    parts = urllib.parse.urlsplit(path)
    if (method == "POST" and parts.path.endswith("/WebExcellentAPI.hal")
            and urllib.parse.parse_qs(parts.query).get("register") == [UPDATE_CONFIRMED]):
        return "IVVc"
    if method == "GET":
        query = urllib.parse.parse_qs(parts.query)
        if query.get("register", [""])[0] in DECISION_ACTIONS.values():
            return "ActVc"
        if query.get("register") == [SEND_FOR_APPROVAL]:
            target = query.get("regname", [""])[0]
            return target if target in SEND_REGISTERS else None
        return next((target for (_, target), action in CONVERSIONS.items()
                     if query.get("register") == [action]), None)
    register = rest_register(path, api_base)
    if method == "POST" and register == "Attach2Vc":
        return attachments.link_register(body)
    return register


def rest_register(url: str, api_base: str) -> Optional[str]:
    """The register a REST URL (or path) names: the first segment after the configured base's
    own path, so a base like /proxy/api/archive/api/1 is not misread. None for any other path."""
    base = urllib.parse.urlsplit(api_base).path.rstrip("/")
    company = _API_COMPANY_PATH.search(base)
    if not company:
        return None
    rest = _rest_company_path(urllib.parse.urlsplit(url).path, base[:company.start()])
    if not rest or not rest[2]:
        return None
    try:
        if _decode_company_code(rest[1]) != _decode_company_code(company[1]):
            return None
    except ConfigError:
        return None
    first = rest[2].split("/", 1)[0]
    return urllib.parse.unquote(first) or None


class _SendCheck(urllib.request.BaseHandler):
    """Runs right before EVERY send: the first request and each redirect hop, after urllib has
    read the previous answer's body (http_error_302 drains it only after redirect_request). A
    request carrying `_BEFORE_SEND` asks its session again here (Sol re-check of b6967c4)."""

    handler_order = 1000            # after urllib's own pre-processors: nothing runs between

    def http_request(self, req):
        before_send = getattr(req, _BEFORE_SEND, None)
        if before_send is not None:
            try:
                before_send()
            except SignInAgain as exc:
                # A pre-processor runs before urllib opens any socket, so on a write's first hop
                # nothing has left yet (Astra recheck of ddce18b, judge SHOULD 3). A redirect hop
                # (never marked) stays a possible write.
                if not getattr(req, _UNSENT_WRITE, False) or isinstance(exc, NotSent):
                    raise
                kind = (CallerTokenExpiredNotSent if isinstance(exc, CallerTokenExpired)
                        else SignInAgainNotSent)
                raise kind(str(exc)) from None
        return req

    https_request = http_request


class _Kept:
    """The connection of one call, and the last reply on it."""
    con = last = None
    host = ""

    def close(self):
        if self.con is not None:
            self.con.close()
        self.con = self.last = None

    def ready(self, host) -> bool:
        """The last reply was read to its end, and Books has not hung up since."""
        if self.con is None or self.con.sock is None or self.host != host or self.last.length != 0:
            return False
        self.last.close()
        try:
            return not select.select([self.con.sock], [], [], 0)[0]
        except (OSError, ValueError):
            return False


_kept: ContextVar[_Kept | None] = ContextVar("kept_connection", default=None)


@contextmanager
def one_connection():
    """The register reads inside share one connection: opening one takes longer than most reads (45 of 100 ms, 2026-12-25).
    For one read or plan of one person, in one thread (`server._with_session`). Nothing of it is left afterwards."""
    box = _Kept()
    token = _kept.set(box)
    try:
        yield
    finally:
        _kept.reset(token)
        box.close()


class _OneConnection(urllib.request.HTTPSHandler):
    """A write, a conversion, a report and every read outside `one_connection` get a connection of their own, as before.
    Nothing is sent twice: a connection that breaks is an error, as it is on a new one."""

    def https_open(self, req):
        box = _kept.get()
        # _tunnel_host: a proxy stands between, and only urllib knows how to go through it.
        if (box is None or req.get_method() != "GET" or req.has_proxy() or req._tunnel_host
                or not _rest_company_path(urllib.parse.urlsplit(req.full_url).path, urllib.parse.urlsplit(getattr(req, _ROOT, "")).path)):
            return super().https_open(req)
        if not box.ready(req.host):
            box.close()
            box.con, box.host = http.client.HTTPSConnection(req.host, timeout=req.timeout), req.host
        elif req.timeout is not None:
            box.con.sock.settimeout(req.timeout)
        headers = {name.title(): value for name, value in {**req.headers, **req.unredirected_hdrs}.items()}
        try:
            try:
                box.con.request("GET", req.selector, headers=headers)
            except OSError as exc:              # what urllib makes of it
                raise urllib.error.URLError(exc) from exc
            reply = box.last = box.con.getresponse()
        except BaseException:
            box.close()
            raise
        reply.url, reply.msg = req.full_url, reply.reason
        return reply


_OPENER = urllib.request.build_opener(_SameOriginRedirects, _SendCheck, _OneConnection)


@dataclass
class BooksUsage:
    """Shared with this tool's worker thread. Never retain a request or reply."""
    reads: int = 0
    seconds: float = 0.0
    records: int = 0


books_usage: ContextVar[BooksUsage | None] = ContextVar("books_usage", default=None)
# Only register elements, never the <data> envelope, lines or links in report output.
_RECORD_URL = re.compile(rb"""<[A-Za-z]\w*(?:Vc|Block)(?=\s)[^<>]*?\surl\s*=\s*['"]/api/""")


def _read_body(response, deadline, limit):
    """read1 returns after one buffered read, even when Books keeps trickling bytes."""
    stream = response.fp if isinstance(response, urllib.error.HTTPError) else response
    read = getattr(stream, "read1", None)
    whole = False
    if read is None:
        # Some response adapters only support a single, argument-free read.
        from inspect import signature
        read = stream.read
        whole = not signature(read).parameters
    body = BytesIO()
    while True:
        left = deadline - time.monotonic()
        if left <= 0:
            raise TimeoutError("Excellent Books did not answer in time.")
        raw = getattr(getattr(stream, "fp", None), "raw", None)
        sock = getattr(raw, "_sock", None)
        if sock is not None:
            sock.settimeout(left)
        size = 64 * 1024
        if limit is not None:
            size = min(size, limit + 1 - body.tell())
        chunk = read() if whole else read(size)
        if time.monotonic() >= deadline:
            raise TimeoutError("Excellent Books did not answer in time.")
        if not chunk:
            if getattr(stream, "length", None):  # read1 lacks read()'s Content-Length check
                raise IncompleteRead(body.getvalue(), stream.length)
            break
        body.write(chunk)
        if whole or getattr(stream, "length", None) == 0 or (limit is not None and body.tell() > limit):
            break
    return body.getvalue()


def _books_io(*, request=None, timeout=None, response=None, records=False, limit=None, deadline=None):
    """Time the opener and the existing body read separately, including failed attempts."""
    counts = books_usage.get()
    try:
        started = time.perf_counter() if counts is not None else None
    except Exception:
        counts = None
    body = None
    try:
        if request is not None:
            return _OPENER.open(request, timeout=timeout)
        if deadline is not None:
            body = _read_body(response, deadline, limit)
        elif limit is None:
            body = response.read()
        else:
            body = response.read(limit + 1)
        if limit is not None and len(body) > limit:
            raise ErpError("The file from Books is over the size limit.")
        return body
    except (SignInAgain, NotSent):
        counts = None  # The last pre-send check stopped dispatch.
        raise
    finally:
        if counts is not None:
            try:
                counts.seconds += time.perf_counter() - started
                if request is not None:
                    # urllib follows redirects inside open(), tracking visits on the first request.
                    counts.reads += 1 + sum(getattr(request, "redirect_dict", {}).values())
                if records and body:
                    counts.records += sum(1 for _ in _RECORD_URL.finditer(body))
            except Exception:
                pass  # Counting must never replace a reply or a transport exception.


@dataclass
class Response:
    status: int
    body: bytes
    seconds: float
    content_type: str = ""
    # The reply to a resend after re-authentication: the first send may have reached Books.
    resent: bool = False
    endpoint_missing: bool = False

    @property
    def text(self) -> str:
        return self.body.decode("utf-8", "replace")

    def json(self):
        return json.loads(self.text)


# -- the report endpoint's flag naming ---------------------------------------------------------
#
# `getreportfilters` declares a checkbox as `flags[0]` — its real name on the RcVc spec record,
# and the name the catalogue carries and the model uses. The report endpoint does not accept it
# that way. Measured: for any key beginning "flags" it takes the rest of the name as the
# index and adds the brackets itself ("flags0" is read as "flags[0]"),
# so it wants the index BARE. Handed `flags[0]` it builds
# `flags[[0]]`, and that restarted the ERP: three reports sat as `do-not-run` because of it,
# and no flag this tool advertised had ever actually been applied.
#
# `sflags[...]` must NOT be rewritten. Only names that START with "flags" get the brackets
# added, so an sflags name is used verbatim — the convention is
# inverted between the two, which is worth knowing before "tidying" this.

_FLAG = re.compile(r"^flags\[(\d+)\]$")
# 2026-09-30, :4455 on 8.5.56.1369: `sflags0` sent to InvoiceRn restarted the ERP. hansa.log:
# "Field name not found in F4FieldNumber 1 sflags0", a backtrace, then the server came back up.
# The parser does not refuse a spec field the window lacks, it crashes on it. build_spec only
# lets declared names through; this refuses the one wrong spelling a "tidy" rewrite would make.
_BARE_SFLAG = re.compile(r"^sflags\d+$")
# 2026-10-01: the parser takes what follows "flags" as the index, so plain `flags` (declared by
# two Panama VAT windows, label "Lines") would go in as `flags[]` — the malformed-name class
# that restarts the ERP (correction 1). Inferred, not measured.
_NO_INDEX_FLAG = re.compile(r"^s?flags$")


def _wire_spec(spec: dict) -> dict:
    """The spec as `action=report` wants it: declared names in, endpoint names out.

    Booleans go out as 1/0, never as JSON true/false. That is the quiet half of the same
    problem and it fails worse than the crash: measured 2026-09-14, `flags12` sent as `true`
    returned a 30-byte empty report while `1` returned all 231 accounts, and Budget Journal
    with `flags0: true` printed no "OKed Only" header — the flag was accepted, ignored, and
    nothing said so. A value that silently does nothing is worse than one that errors.
    """
    wire = {}
    for key, value in (spec or {}).items():
        if _BARE_SFLAG.match(key):
            raise ErpError("%s is not a spec field name — sflags go out bracketed, as "
                           "sflags[N]. Sent bare, the ERP restarts (measured 2026-09-30)." % key)
        if _NO_INDEX_FLAG.match(key):
            raise ErpError("%s has no index, so this connector cannot send it: the ERP reads a "
                           "flags name without one as a malformed field, which can restart it. "
                           "Run the report without this field." % key)
        match = _FLAG.match(key)
        wire["flags%s" % match.group(1) if match else key] = (
            int(value) if isinstance(value, bool) else value)
    return wire


def _report_body(window_class, repname, spec, lang):
    body = {"reportwindow": window_class, "repname": repname, "spec": _wire_spec(spec)}
    if lang:
        body["lang"] = lang
    return body


VERSION_CHANGED = ("the ERP was upgraded from %s to %s while this connector was running. The "
                   "request was not resent: its fields were checked against the old build. "
                   "Plan it again (or run the report again).")
_VERSION = re.compile(r"[0-9]{1,6}(?:\.[0-9]{1,6}){0,5}")


def version_text(value) -> str:
    """Only the version number of a Books build, for a message: `systemversion` is the ERP's own
    unvalidated text, so anything after the number is dropped (Astra recheck, MUST 4 residual)."""
    match = _VERSION.match(str(value or "").strip())
    return match.group(0) if match else "an unknown build"


# Measured on pkorea 2026-11-18 (docs/probes/2026-11-P1-P2.md): a user whose access group does
# not allow the action Rest API gets HTTP 405 and exactly this element on the login read.
_API_OFF = re.compile(r"\s*<error description='the resource api is not allowed'>\s*</error>\s*")
REST_API_NOT_ALLOWED = ("This Excellent Books user may not use the REST API. An administrator "
                        "can allow it in the user's access group (action Rest API).")


class ReportsClosed(ErpError):
    """The report endpoint returned a 404 without a sign-in prompt."""


def _unchallenged_404(exc):
    return exc.code == 404 and exc.headers is not None and not any(
        name.lower() == "www-authenticate" for name in exc.headers)


def _books_not_found(body):
    # Measured for a missing company (multi-company design, 2026-11-24, line 36).
    return b"the resource was not found" in body.lower()


def _blocked_login(body):
    # Only the fixed CUVc login check. Keep opaque and Books replies on the old path.
    text = body.strip().lower()
    return not _books_not_found(text) and (
        not text or text.startswith((b"<!doctype html", b"<html", b"404", b"not found")))


class RestApiNotAllowed(ErpError):
    """The login was refused because the REST API is off for this user."""
    code = "rest_api_not_allowed"


class ConnectorBlocked(RestApiNotAllowed):
    """The fixed CUVc login read got a web server 404 instead of a Books reply.
    A kind of RestApiNotAllowed: every read that lets a refused login through lets this one through too."""
    code = "connector_blocked"

    def __init__(self):
        address = "80.79.120.239" if _hosted_mode() else "this computer's address"
        super().__init__("Excellent Books did not respond to this connection request. "
                         "Check the server address. If it is correct, ask the server administrator "
                         f"to allow connections from {address}.")


class VersionChanged(ErpError):
    """The ERP build changed during authentication; no non-GET is resent."""


def _inspect_unauthorized(exc: urllib.error.HTTPError, deadline=None) -> tuple[bytes, bool]:
    """Read a 401 once. An unreadable body leaves the ordinary auth retry available."""
    try:
        with exc:
            body = _books_io(response=exc, deadline=deadline)
    except (OSError, HTTPException) as error:
        if deadline is not None and isinstance(error, TimeoutError):
            raise
        body = b""
    return body, b"no access to company" in body.lower()


def _retry_now():
    return time.monotonic()


class ReportRetry:
    """One correction per sign-in. A company or a separate report login shares this slot."""

    _all = WeakSet()
    _lock = Lock()
    active = ContextVar("report_run", default=(None, None))
    seconds = 180

    def __init__(self):
        self.entry = None
        self.generation = 0
        self._timer = None
        with self._lock:
            self._all.add(self)

    def _clear(self):
        self.entry = None
        if self._timer:
            self._timer.cancel()
            self._timer = None

    def end(self):
        with self._lock:
            self.generation = None
            self._clear()

    def _advance(self, login=None):
        if self.generation is None:
            return
        owner, started = self.active.get()
        self._clear()
        # Follow only this call's own login, and never cross another change.
        if login is not None and owner is login and started == self.generation:
            self.active.set((login, started + 1))
        self.generation += 1

    def changed(self, login=None):
        with self._lock:
            self._advance(login)

    @classmethod
    def plugin_changed(cls):
        # Forget or a new sign-in, including a reconnect with the same settings.
        with cls._lock:
            for slot in cls._all:
                slot._advance()

    @classmethod
    def expire(cls):
        with cls._lock:
            now = _retry_now()
            for slot in cls._all:
                if slot.entry and slot.entry[0] <= now:
                    slot._clear()

    def keep(self, generation, key, read_at, data):
        with self._lock:
            if generation is None or generation != self.generation:
                return  # the sign-in ended while Books was answering
            self._clear()
            # Slots can disappear without a clear, so count only the live entries.
            held = [slot for slot in self._all if slot.entry]
            excess = len(data) + sum(len(slot.entry[3]) for slot in held) - 50_000_000
            if excess > 0:
                for slot in sorted(held, key=lambda s: s.entry[0]):
                    excess -= len(slot.entry[3])
                    slot._clear()
                    if excess <= 0:
                        break
            self.entry = (_retry_now() + self.seconds, key, read_at, data)
            if not _hosted_mode():  # only hosted has a periodic sweep
                self._timer = Timer(self.seconds, ReportRetry.expire)
                self._timer.daemon = True
                self._timer.start()

    def take(self, generation, key):
        with self._lock:
            if generation == self.generation and self.entry:
                expires, saved_key, read_at, data = self.entry
                if expires <= _retry_now():
                    self._clear()
                elif saved_key == key:
                    self._clear()
                    return expires, read_at, data
        return None

    def valid(self, generation, expires):
        with self._lock:
            return generation == self.generation and _retry_now() < expires


class Session:
    _write_reset = "restart the connector"

    def __init__(self, cfg: Config, timeout: float = 120.0):
        self.cfg = cfg
        self.timeout = timeout
        self._cookie: Optional[str] = None
        self._approval_choices = {}
        self.usercode: Optional[str] = None
        # False means nothing confirmed the code — the configured value is being used on trust.
        # A report refusal says so, because that is the moment it explains the symptom.
        self.usercode_resolved = False
        # The Books build, from the login read's `<data systemversion=…>` echo. The report-field
        # gate (erp_fields.py) keys the customer's own window fields by it.
        self.system_version: Optional[str] = None
        # (method, url) -> None, raising before any socket: the signed control file's stops
        # (control.guard, called with api_base= and login=). The server sets it; a session made
        # elsewhere has none.
        self.guard: Optional[Callable[..., None]] = None
        # The connector alone can schedule field-list retries in its shared ERP turn.
        self.schedule_field_retry: Optional[Callable[..., None]] = None
        self._in_login = False          # True while login() resolves the user code
        self.read_lately = {}           # ready_lines: what was read and run in the last minutes
        self._rights: dict[str, str] | None = None      # register -> its strongest access
        self.report_retry = ReportRetry()
        self.kept_names = kept_names.KeptNames()    # records.find: this sign-in's and company's own list
        # (method, url) -> None, raising NotSent: the connector's live check of its write switch,
        # connection and consent, right before every protected dispatch (Astra review of slice 2,
        # MUST 2). The server sets it; a session made elsewhere has none.
        self.write_check: Optional[Callable[[str, str], None]] = None
        self._writes_suspended = Event()

    @property
    def cookie(self):
        return self._cookie

    @cookie.setter
    def cookie(self, value):
        with self.report_retry._lock:
            self.report_retry._advance(self)
            if self._cookie != value:
                self.usercode_resolved = False
                self._approval_rules = None
                self._approval_choices = {}
                self._person_checked = False
                self._person = None
            self._cookie = value

    @property
    def company(self) -> str:
        return self.cfg.company

    def suspend_writes(self) -> None:
        self._writes_suspended.set()

    @property
    def write_suspension_reason(self) -> Optional[str]:
        if self._writes_suspended.is_set():
            return ("Writing is suspended. Check in Excellent Books whether the record was "
                    f"saved, then {self._write_reset} to resume writing.")
        return None

    def _read_refused(self, method, web, timeout) -> bool:
        """A register read outside the user's access group: Books answers 401 with the cookie still
        good (docs/probes/2026-11-P1-P2.md). A new login would only build one more server session.
        A MyStandard session asks the same in its own `_login_again`."""
        if method != "GET" or web or not self.cookie or isinstance(self, MyStandardSession):
            return False
        try:
            return self._still_signed_in(timeout=min(15.0, timeout))
        except (ErpError, OSError, HTTPException):
            return False

    def _still_signed_in(self, *, follow_redirects: bool = True, timeout: float = 15.0) -> bool:
        # The same small CUVc read as sign-in, with no re-login if the cookie is refused.
        in_login, self._in_login = self._in_login, True
        try:
            response = self.request(self.cfg.api_base + "/CUVc?fields=Code&limit=1",
                                    timeout=timeout, follow_redirects=follow_redirects)
        finally:
            self._in_login = in_login
        # A proxy's sign-in page can also answer HTTP 200.
        return response.status == 200 and _answers_for_cuvc(response.body)

    def __repr__(self) -> str:
        return f"Session(origin={self.cfg.origin!r})"

    # -- login ---------------------------------------------------------------------------
    def login(self) -> None:
        # Never redirected: urllib would carry the Authorization header to the new path, and one
        # host can serve other applications beside Books (Astra review of slice 2, MUST 6).
        self._basic_login(follow_redirects=False)
        self._resolve_login_user()

    def _login_again(self) -> None:
        """Drop the cookie and log in again for the single authentication retry in `request`."""
        self.cookie = None
        self.login()

    def _before_send(self) -> None:
        """Right before every dispatch. A configured login has nothing to check here."""

    def _basic_login(self, *, follow_redirects: bool = True) -> None:
        self.report_retry.changed(self)  # Even a failed first login affects the shared slot.
        if not login_user_ok(self.cfg.user):
            # RFC 7617: a Basic user-id has no colon. Books splits at the first one, so
            # "A:b" + "c" logs in as A with password "b:c" while every later lookup by the
            # typed name reads "A:b" (opus review of 45d, S1). Refused before any request.
            raise ErpError("the user name cannot contain a colon or a control character")
        url = "%s/CUVc?fields=Code&limit=1" % self.cfg.api_base
        self._guard("GET", url, login=True)
        token = base64.b64encode(("%s:%s" % (self.cfg.user, self.cfg.password)).encode()).decode()
        request = urllib.request.Request(url, headers={"Authorization": "Basic " + token})
        setattr(request, _ROOT, self.cfg.server_root)
        setattr(request, _COMPANY, self.cfg.company)
        setattr(request, _NO_REDIRECT, not follow_redirects)
        setattr(request, _GUARD, self._hop_guard())     # a redirect hop is no login read
        try:
            budget = desktop_write_budget.get()
            timeout = (budget.request_timeout(self.timeout) if budget
                       else desktop_read_timeout(self.timeout))
            response = _books_io(request=request, timeout=timeout)
        except urllib.error.HTTPError as exc:
            error_body = None
            if exc.code == 401:
                error_body, company_denied = _inspect_unauthorized(exc)
                if company_denied:
                    raise CompanyAccessError(self.cfg.company) from None
            if _unchallenged_404(exc):
                with exc:
                    error_body = exc.read1(2048)       # a login has no total deadline: the start is enough
                if _blocked_login(error_body):
                    raise ConnectorBlocked() from None
            if exc.code == 405 and _API_OFF.fullmatch(_books_io(response=exc).decode("utf-8", "replace")):
                raise RestApiNotAllowed(REST_API_NOT_ALLOWED) from None
            if withholds_books_wording():
                # Plugin mode keeps the status only: Books' reason phrase can echo the
                # login or a cookie, and a re-login failure reaches report results (Astra
                # recheck of the slice 2 fix, MUST 4). Hosted sign-in does the same.
                raise _hosted_transport_error(exc) from None
            if error_body is not None:
                # Local callers can still read the ordinary sign-in response.
                raise urllib.error.HTTPError(exc.url, exc.code, exc.msg, exc.headers,
                                             BytesIO(error_body)) from None
            raise
        finally:
            # The login header holds the password in base64: gone before anything is raised or
            # kept (Task 39 review MUST-FIX).
            token = request = None
        with response:
            for header, value in response.getheaders():
                if header.lower() == "set-cookie" and "HSESSION=" in value:
                    self.cookie = value.split("HSESSION=", 1)[1].split(";", 1)[0]
            attrs = data_attrs(_books_io(response=response, records=True))
            self.system_version = attrs.get("systemversion") or None
        if not self.cookie:
            raise ErpError("login did not return an HSESSION cookie")

    def _resolve_login_user(self) -> None:
        # The user lookup is a REST read: a 401/403 on it must not log in again, or a user who
        # may log in but not read the user registers nests Basic logins (Task 22 gate, Sol SHOULD).
        self._in_login = True
        try:
            self.resolve_usercode()
        finally:
            self._in_login = False

    # -- the signed control file's check, before every socket ----------------------------
    def _guard(self, method: str, url: str, login: bool = False) -> None:
        """Raises (control.Stopped) when a stop or a lapsed lease refuses this request. Only
        the login read is exempt from register reading stops: it reads one CUVc code."""
        if self.guard is not None:
            self.guard(method, url, api_base=self.cfg.api_base, login=login)

    def _hop_guard(self, login: bool = False):
        """The same check for a redirect's next hop (carried on the urllib request)."""
        if self.guard is None:
            return None
        return lambda method, url: self._guard(method, url, login=login)

    # -- which user the REPORT endpoint thinks you are ------------------------------------
    #
    # Two different identifiers, used as one until Sven found it on a Latvian server,
    # 2026-09-16. REST authenticates with a login e-mail on many servers; `action=report` wants
    # the UserVc `Code`. Send the e-mail as `usercode` and every report is refused — and the
    # refusal reads like a rights problem, so the consultant checks access groups that were
    # never wrong. That is the expensive part: the symptom points away from the cause.
    #
    # Resolved ONCE, at login, and kept on the session like the cookie: one extra request per
    # session, not per call.
    #
    # It reads `fields=Code` and nothing else, deliberately. `UserVc` hands out password
    # material — `NewPassWord`, `PassWordAlgorithm`, the `SidC` set, two-factor state — to any
    # API user that can read it, which is why `privacy.py` blocks the register from every TOOL.
    # This internal read is the one exception and it stays exactly one field wide.
    #
    # Measured on the reference demo: 14 users, of which only 7 carry a `LoginEmailAddr` at
    # all, so the e-mail search misses for half of them and the rest of the chain is not
    # decoration.

    USER_REGISTERS = ("/UserVc", "/GlobalUserVc")

    def _first_code(self, path, *, only_row: bool = False, equals: Optional[str] = None,
                    **params) -> Optional[str]:
        """The `Code` a user-register read returns, or None. Only `Code` is ever
        read from these registers (they hold password material).

        A row is never taken on position alone (opus review of 45d, S1): the code found here
        becomes the hosted connection's label and the report usercode. `only_row` refuses an
        answer of more than one row (a range read must name one user); `equals` refuses a code
        that is not the one asked for, case-insensitively."""
        try:
            response = self.rest_get(path, timeout=15.0, fields="Code", **params)
        except CompanyAccessError:
            raise
        except Exception:
            return None
        if getattr(response, "status", 200) >= 400:
            return None
        rows = [(register, fragment) for register in ("UserVc", "GlobalUserVc")
                for fragment in _elements(response.body, register)]
        if only_row and len(rows) != 1:
            # rows are counted, not codes: a second row without a Code still means "not one
            # user" (Sol re-check of 7fd4980)
            return None
        for _, fragment in rows:
            code = _field(fragment, "Code")
            if not code:
                continue
            if equals is not None and code.strip().casefold() != equals.strip().casefold():
                return None
            return code
        return None

    def resolve_usercode(self) -> str:
        """The UserVc Code for the configured user, looked up once and remembered.

        Order: an explicit override, then each user register by login e-mail, then each by code
        in case the configured value is already one. `GlobalUserVc` is searched because a user
        defined across companies on the same server is not in the company's own `UserVc`
        (Kaupo, 2026-09-16; the register was verified present and served).

        **A failure is not fatal.** Hard-erroring here would break every install where the API
        user cannot read UserVc but the configured value was already correct — which is the
        demo, and probably most customers. So the configured value stands and
        `usercode_resolved` stays False, and the report refusal says that it was never
        confirmed. The diagnosis arrives at the moment the symptom does, without a working
        install being broken to get it.
        """
        if self.cfg.usercode:
            self.usercode, self.usercode_resolved = self.cfg.usercode, True
            return self.usercode
        user = self.cfg.user
        if login_user_ok(user):
            by_email = [(path, dict(only_row=True, sort="LoginEmailAddr", range=user))
                        for path in self.USER_REGISTERS]
            by_code = [("%s/%s" % (path, urllib.parse.quote(user, safe="@")), dict(equals=user))
                       for path in self.USER_REGISTERS]
            # A login that looks like an e-mail is looked up by e-mail first; any other by its
            # own code first, so another user's e-mail field cannot claim it (Sol re-check).
            for path, params in (by_email + by_code if "@" in user else by_code + by_email):
                found = self._first_code(path, **params)
                if found:
                    self.usercode, self.usercode_resolved = found, True
                    return found
        self.usercode, self.usercode_resolved = self.cfg.user, False
        return self.usercode

    def _attachment_list_url(self, register: str, record_id: str) -> str:
        if not self.cookie:
            self.login()  # Login may resolve the Books usercode.
        return self.cfg.server_root + attachments.request_path(
            "getattachlist", register, record_id, self.company, usercode=self.usercode or self.cfg.user)

    def _attachment_target(self, url: str, method: str) -> tuple[str, str] | None:
        """Accept only the exact attachment URL for this user, company and action."""
        if (method not in ("GET", "POST") or not (self.usercode or self.cfg.user)
                or not url.startswith(self.cfg.server_root + "/WebExcellentAPI.hal?")):
            return None
        # Refuse other actions and ambiguous targets before a raw GET can trigger login.
        params = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query, keep_blank_values=True)
        action = "doupload" if method == "POST" else "getattachlist"
        if (params.keys() != {"action", "register", "regname", "id", "usercode", "compno"}
                or any(len(values) != 1 or not values[0] for values in params.values())
                or params["action"] != ["action"] or params["register"] != [action]
                or params["compno"] != [self.company]):
            return None
        target = params["regname"][0], params["id"][0]
        if method == "GET":
            expected = self._attachment_list_url(*target)
        else:
            expected = self.cfg.server_root + attachments.request_path(
                "doupload", *target, self.company, usercode=self.usercode or self.cfg.user)
        return target if url == expected else None

    # -- one request, with the single re-login --------------------------------------------
    def request(self, url: str, body: bytes | str | None = None, headers: Optional[dict] = None,
                timeout: Optional[float] = None, method: Optional[str] = None,
                approved=None, *, follow_redirects: bool = True, _file_check: bool = False) -> Response:
        """POST with a body, GET without; `method="PATCH"` updates the record at `url` in place
        (a POST there would create another one — see receipts.py).

        The one chokepoint (Task 11 review, 2026-11-17). Before any HTTP it refuses: another
        origin than the configured one (by scheme, host and port, so `host.` and the IP literal
        are other origins); a GET with a body; a header other than Content-Type (the approval
        covers method, path, query and body, not a Content-Length that cuts the body); any
        WebExcellentAPI call outside the read list, exact action GETs, invoice contact and upload POSTs,
        and any write without the live approval of exactly these bytes.
        """
        method = (method or ("POST" if body is not None else "GET")).upper()
        if method in {"PUT", "DELETE"}:
            raise UnapprovedWrite("PUT and DELETE are not supported. Nothing was sent.")
        if not _same_origin(url, self.cfg.origin):
            raise UnapprovedWrite("This connector talks only to the configured Excellent Books "
                                  "server. Nothing was sent.")
        if method == "GET" and body is not None:
            raise UnapprovedWrite("A GET carries no body. Nothing was sent.")
        if any(str(name).casefold() != "content-type" for name in (headers or {})):
            raise UnapprovedWrite("Only Content-Type may be set on a request. Nothing was sent.")
        parts = urllib.parse.urlsplit(url)
        attachment = self._attachment_target(url, method)
        if method == "POST" and parts.path == urllib.parse.urlsplit(self.cfg.api_base).path + "/Attach2Vc":
            target = attachments.link_register(body) if isinstance(body, (str, bytes)) else None
            if not target:
                raise UnapprovedWrite("The approval does not cover this write. Nothing was sent.")
            attachment = (target, "")
        link_register = None
        approval_register = None
        download_register = None
        conversion = None
        contact = False
        report_transaction = False
        if method == "POST" and parts.path.endswith("/WebExcellentAPI.hal"):
            query = urllib.parse.parse_qs(parts.query, keep_blank_values=True)
            if query.get("register") == [UPDATE_CONFIRMED]:
                number = query.get("id", [""])[0]
                code = query.get("usercode", [""])[0]
                if (re.fullmatch("[1-9][0-9]*", number) and valid_approvers([code])
                        and url == invoice_contact_url(self.cfg, number, code)
                        and headers == {"Content-Type": "application/json"} and type(body) is bytes):
                    contact = True
                    conversion = "IVVc"   # Same build, control, no redirect and no retry as other actions.
        if method == "GET" and parts.path.endswith("/WebExcellentAPI.hal"):
            query = urllib.parse.parse_qs(parts.query, keep_blank_values=True)
            download_register = _download_register(query)
            if query.get("action") == ["action"]:
                conversion = _conversion_target(self.cfg, url, query)
                if query.get("register") == ["getrecordlinks"]:
                    link_register = query.get("regname", [None])[0]
                elif query.get("register") == ["checkapprovalstatus"]:
                    approval_register = query.get("regname", [None])[0]
                elif query.get("register") == ["getreporttransaction"]:
                    report_transaction = "number" in query
        person = (method == "POST" and isinstance(self, MyStandardSession)
                  and url == self._person_url() and headers == {"Content-Type": "application/json"}
                  and type(body) in (str, bytes) and body in (PERSON_BODY, PERSON_BODY.encode()))
        if person:
            web = read = True
            body = PERSON_BODY.encode()
        else:
            rights_user = "" if isinstance(self, MyStandardSession) else self.usercode or self.cfg.user
            web, read = _web_gate(url, method, self.cfg.server_root, self.cfg.company,
                                  attachment_list=bool(attachment and method == "GET"),
                                  download_register=download_register,
                                  record_links=bool(link_register), report_transaction=report_transaction,
                                  rights_user=rights_user)
        upload = bool(attachment and method == "POST")
        if web and not (read or ((upload or conversion) and isinstance(approved, approval.Approved))):
            raise UnapprovedWrite("This WebExcellentAPI call is not allowed. Nothing was sent.")
        # The signed control file and local HR check identify registers by REST path.
        # Use the target register for those checks only. The approved URL stays unchanged.
        policy_url = (self.cfg.api_base + "/" + urllib.parse.quote(attachment[0], safe="")
                      if attachment else url)
        if link_register:
            policy_url = self.cfg.api_base + "/" + urllib.parse.quote(link_register, safe="")
        if approval_register:
            policy_url = self.cfg.api_base + "/" + approval_register
        if download_register:
            policy_url = self.cfg.api_base + "/" + download_register
        if report_transaction:
            policy_url = self.cfg.api_base + "/TRVc"
        # Control classifies writes by method and register. Approval retains the exact request.
        policy_method = method
        if conversion:
            policy_method, policy_url = "POST", self.cfg.api_base + "/" + conversion
        protected = bool(conversion) or (method != "GET" and not read)
        budget = desktop_write_budget.get()

        def guard(attempt):
            """The signed control file's check. Before the first send of a write, a check that
            cannot decide (its catch-up fetch failed, say) refuses cleanly: not_attempted, in
            fixed words (Astra recheck of 3485c9a, NEW MUST 2). A read keeps its own failure."""
            if person and not supports_person_lookup(self.system_version):
                raise ErpError("The person lookup requires Books 8.5.56.1374 or newer.")
            if _file_check and link_register in attachments.LINK_REGISTERS:
                if not supports_link_files(self.system_version):
                    raise ErpError("Reading file links requires Books 8.5.56.1368 or newer.")
            elif link_register and not supports_record_links(self.system_version):
                raise ErpError("Reading document links requires Books 8.5.56.1381 or newer.")
            if download_register and not supports_1381(self.system_version):
                raise ErpError("Downloading files requires Books 8.5.56.1381 or newer.")
            if report_transaction and not supports_1381(self.system_version):
                raise ErpError("Printed transaction numbers require Books 8.5.56.1381 or newer.")
            try:
                self._guard(policy_method, policy_url)
                if conversion == "ActVc":
                    # The action writes the activity and can confirm the linked document.
                    document = approved.envelope.target.partition(" ")[0]
                    if approved.envelope.operation != "decide" or document not in DECISION_REGISTERS:
                        raise UnapprovedWrite("Invalid approval target.")
                    self._guard("POST", self.cfg.api_base + "/" + document)
            except NotSent as exc:
                if protected and attempt == 2:
                    # The first attempt went out, so this is no pre-dispatch refusal.
                    stopped = ErpError("Writing was stopped during re-authentication; this "
                                       "write may already have reached Books.")
                    stopped.refusal = getattr(exc, "refusal", None)
                    raise stopped from exc
                raise
            except Exception:
                if not protected:
                    raise
                if attempt == 2:
                    raise ErpError("Writing was stopped during re-authentication; this write "
                                   "may already have reached Books.") from None
                raise WritePolicyRefused(GUARD_CHECK_FAILED) from None

        guard(1)                            # a stop refuses here, before any login or socket

        def matching_approval():
            return (isinstance(approved, approval.Approved) and approved.live()
                    and approved.matches(self.cfg.origin, self.cfg.company,
                                         self.usercode or self.cfg.user))

        def before_upload():
            self._before_send()
            approved.check_upload_window()

        triple = None
        if protected:
            if reason := self.write_suspension_reason:
                raise WritePolicyRefused(reason)
            # REST forms are ASCII. Upload approvals map each UTF-8 byte to one
            # Latin-1 character, including when a caller supplies raw wire bytes.
            form = "" if conversion and not contact else None
            if contact:
                if matching_approval():
                    planned = approved._store.get(approved.plan_id).payload
                    fields = dict(planned.get("header", ()))
                    if (planned.get("invoice_usercode") == code and planned.get("record_id") == number
                            and fields.keys() == {"ClientContact"}):
                        expected = invoice_contact_body(fields["ClientContact"])
                        form = expected if body == expected.encode("utf-8") else None
            elif upload and type(body) is str:
                form = body
            elif isinstance(body, bytes):
                try:
                    form = body.decode("latin-1" if upload else "ascii")
                except UnicodeDecodeError:
                    pass
            triple = (method, urllib.parse.urlunsplit(("", "", parts.path, parts.query, "")), form)
            # Checked, not consumed: a login that fails next sent nothing (Task 11 review NIT).
            if not matching_approval() or form is None or not approved.peek_next(*triple):
                raise UnapprovedWrite("The approval does not cover this write. Nothing was sent.")
            self.kept_names.clear()         # a new item is found by its name right after this
            self.report_retry.changed()     # and a report run after this shows it
            if budget:
                budget.check_write()
            if upload and type(body) is str:
                # Keep the stored string in the triple for take_next.
                body = form.encode("latin-1")
        if not self.cookie:
            try:
                self.login()
            except NotSent:
                raise
            except CompanyAccessError as exc:
                if protected:
                    raise _CompanyAccessWriteRefused(exc.company) from None
                raise
            except RestApiNotAllowed as exc:
                if protected:      # nothing was sent: not_attempted, in its own words (round 2)
                    raise NotSent(str(exc) + " Nothing was sent.") from exc
                raise
            except Exception as exc:
                if protected:
                    if budget:
                        budget.check_write()
                    raise NotSent("Excellent Books could not be logged in to before this "
                                  "write, so nothing was sent.") from exc
                raise
        deadline = None
        for attempt in (1, 2):
            if protected:
                if conversion and not supports_1381(self.system_version):
                    raise WritePolicyRefused("Conversions require Books 8.5.56.1381 or newer. "
                                             "Use the function in Excellent Books itself.")
                register = rest_register(url, self.cfg.api_base)
                if register and register.casefold() == "vivc":
                    from .changes import vivc_build_reason

                    if reason := vivc_build_reason(register, self.system_version, self):
                        raise WritePolicyRefused(reason)
                # A preflight GET can re-login on a new build before this write starts.
                # Check the store-owned snapshot at dispatch as well as at the server gate.
                build = approved._store.get(approved.plan_id).payload.get("system_version")
                if build and build != self.system_version:
                    raise UnapprovedWrite("The Books build differs from the approved preview. "
                                          "Plan it again. Nothing was sent.")
            if protected and attempt == 2 and not matching_approval():
                # The single authentication retry: the first attempt may already have sent this
                # write, so this is not a pre-dispatch refusal (not_attempted).
                raise ErpError("The connection or approval changed during authentication; write stopped.")
            # Again right before this dispatch: a login or a re-login may have brought a stop.
            guard(attempt)
            if protected and self.write_check is not None:
                # The switch, connection and consent as they are now, after every read the
                # executor made since the approval was checked; the retry asks again. A check
                # that cannot decide (an unreadable settings file) refuses: before the first
                # send that is a clean not_attempted, never a write that may have landed
                # (Astra recheck of the slice 2 fix, NEW MUST).
                try:
                    self.write_check(policy_method, policy_url)
                except Exception as exc:
                    if attempt == 2:
                        stopped = ErpError("Writing was stopped during re-authentication; this "
                                           "write may already have reached Books.")
                        raise stopped from exc
                    if isinstance(exc, NotSent):
                        raise
                    raise WritePolicyRefused(WRITE_CHECK_FAILED) from None
            try:
                self._before_send()         # liveness at send time, not only at the call's start
            except SignInAgain as exc:
                if not (protected and attempt == 1) or isinstance(exc, NotSent):
                    raise
                # Before this write's first send nothing has left (blind judge, SHOULD 3). A
                # redirect hop asks again inside the send and stays a possible write.
                kind = (CallerTokenExpiredNotSent if isinstance(exc, CallerTokenExpired)
                        else SignInAgainNotSent)
                raise kind(str(exc)) from None
            # The send budget is decided before the entry is taken (Astra recheck of 3485c9a,
            # NEW MUST 2): running out of time here leaves the entry and the marker untouched.
            try:
                request_timeout = desktop_read_timeout(timeout or self.timeout)
                if budget:
                    request_timeout = budget.request_timeout(
                        request_timeout, write_attempt=attempt if protected else 0,
                        read_grace=not protected)
            except NotSent:
                raise
            except Exception:
                if protected and attempt == 1:
                    raise DesktopWriteDeadline() from None
                raise
            if protected and attempt == 1:
                # Login can resolve a different user: recheck after it, then consume the entry.
                # Consumed LAST, after every check that can refuse, so a refusal leaves the entry
                # unsent and the approval's counter where it was; after it only the socket can
                # fail (Astra recheck, NEW MUST; recheck of 3485c9a, NEW MUST 2).
                if conversion == "ActVc" or contact:
                    from .approval_answer import person as signed_in_code
                    if (approved.envelope.operation != ("update" if contact else "decide") or not self.cookie
                            or query["usercode"] != [signed_in_code(self)]):
                        raise UnapprovedWrite("The approval does not match this sign-in.")
                matched = matching_approval()
                if matched:
                    created_id = approved.created_upload_id() if upload else None
                    matched = (approved.take_next_created(*triple, created_id, cfg=self.cfg)
                               if created_id is not None else approved.take_next(*triple, cfg=self.cfg))
                if not matched:
                    raise UnapprovedWrite("The connection or approval changed before dispatch. "
                                          "Nothing was sent.")
            hdrs = dict(headers or {})
            hdrs["Cookie"] = "HSESSION=%s" % self.cookie
            req = urllib.request.Request(
                url, data=body, headers=hdrs,
                method=method)
            setattr(req, _ROOT, self.cfg.server_root)
            setattr(req, _COMPANY, self.cfg.company)
            setattr(req, _NO_REDIRECT, bool(attachment or download_register or conversion or person
                                               or "register=getuseraccessrights" in url)
                    or not follow_redirects)
            setattr(req, _GUARD, self._hop_guard())
            setattr(req, _BEFORE_SEND, before_upload if upload else self._before_send)
            # This request object is only ever the first hop (a redirect builds a new one): a
            # liveness refusal in its pre-send check is before any byte left (judge SHOULD 3).
            setattr(req, _UNSENT_WRITE, protected and attempt == 1)
            # A file is bounded by its size, and Books marks an invoice printed before it answers.
            # A hosted report's time is a total too: Claude ends the call at 240 s.
            hosted_report = isinstance(self, HostedSession) and _REPORT_URL.search(url)
            if (method == "GET" or hosted_report) and not protected and not self._in_login and not download_register and (
                    timeout is not None or desktop_read_remaining.get() is not None):
                now = time.monotonic()
                if deadline is None:
                    deadline = now + request_timeout
                else:
                    request_timeout = min(request_timeout, deadline - now)
                    if request_timeout <= 0:
                        raise TimeoutError("Excellent Books did not answer in time.")
            started = time.time()
            try:
                try:
                    with _books_io(request=req, timeout=request_timeout) as r:
                        return Response(r.status, _books_io(response=r, deadline=deadline,
                                                            records=not web and method == "GET",
                                                            limit=DOWNLOAD_REPLY_BYTES if download_register
                                                            else None),
                                        time.time() - started,
                                        r.headers.get("Content-Type", ""), resent=attempt > 1)
                except urllib.error.HTTPError as exc:
                    error_body = None
                    mystandard_write = protected and isinstance(self, MyStandardSession)
                    if exc.code == 401:
                        error_body, company_denied = _inspect_unauthorized(exc, deadline)
                        if company_denied and not conversion and (upload or not mystandard_write):
                            # A refusal on the retry cannot establish what the first write did.
                            if protected and attempt == 1:
                                raise _CompanyAccessWriteRefused(self.cfg.company) from None
                            raise CompanyAccessError(self.cfg.company) from None
                    linked_receipt = protected and _linked_receipt(approved.envelope.kind, form)
                    if (exc.code in (401, 403) and attempt == 1 and not self._in_login
                            and not upload and not conversion and not linked_receipt
                            and not self._read_refused(method, web, request_timeout)):
                        before = self.system_version
                        try:
                            if budget:
                                budget.request_timeout(self.timeout, write_attempt=2 if protected else 0)
                            self._login_again()
                        except NotSent as refused:
                            if not protected:
                                raise
                            # The first attempt went out: this write may have reached Books.
                            maybe = ErpError("Re-authentication was refused after this write was "
                                             "sent; it may already have reached Books.")
                            maybe.refusal = getattr(refused, "refusal", None)
                            raise maybe from refused
                        except Exception as failed:
                            if not protected:
                                raise
                            # Books answered this write, so it left: any re-login failure (a lost
                            # connection included) must not reach the outer handler, which would
                            # read it as the write's own first connect and say not_attempted
                            # (Astra final recheck: preserve uncertainty once Books has answered).
                            raise ErpError("Re-authentication failed after this write was sent; "
                                           "it may already have reached Books.") from failed
                        # A new build may have different fields. Do not resend the old request.
                        if before != self.system_version \
                                and not person and (method != "GET" or "action=report" in url):
                            raise VersionChanged(VERSION_CHANGED % (
                                version_text(before), version_text(self.system_version)))
                        if mystandard_write:
                            raise ErpError("Excellent Books returned an access error after this "
                                           "write was sent. Check in Books before trying again.") from None
                        if attachment and method == "GET":
                            url = self._attachment_list_url(*attachment)
                        continue
                    if error_body is None and deadline is not None:
                        with exc:
                            error_body = _books_io(response=exc, deadline=deadline)
                    elif error_body is None:
                        error_body = _books_io(response=exc)
                    if (self._in_login and url == self.cfg.api_base + "/CUVc?fields=Code&limit=1"
                            and _unchallenged_404(exc) and _blocked_login(error_body)):
                        raise ConnectorBlocked() from None
                    return Response(exc.code, error_body, time.time() - started,
                                    exc.headers.get("Content-Type", "") if exc.headers else "",
                                    resent=attempt > 1,
                                    endpoint_missing=web and _unchallenged_404(exc)
                                    and not _books_not_found(error_body))
            except (OSError, HTTPException) as exc:
                if budget and isinstance(getattr(exc, "reason", exc), TimeoutError):
                    if protected:
                        # The write may have landed. Latch without probing or resending it,
                        # and let the executor verify earlier successful writes.
                        self.suspend_writes()
                        budget.can_write()
                        raise DesktopWriteTimeout() from None
                    if not budget.document and not _desktop_batch_read_back.get():
                        budget.can_write()  # A preflight read may have used the send budget.
                if protected and attempt == 1 and _never_connected(exc):
                    # A protected request is never redirected, so this was its first and only
                    # hop: the connect itself failed and nothing left (judge (b)).
                    raise WriteNotConnected() from None
                if not protected or not _write_transport_lost(exc):
                    raise
                dropped = (not isinstance(getattr(exc, "reason", exc), TimeoutError)
                           and not _never_connected(exc) and looks_like_a_crash(exc))
            # Latch before the probe, and discard the transport exception's details.
            self.suspend_writes()
            try:
                answering = bool(self.cookie) and self._still_signed_in(follow_redirects=False)
            except Exception:
                answering = False
            raise WriteConnectionLost(answering, self.write_suspension_reason, dropped)
        raise ErpError("unreachable")

    # -- the two APIs ----------------------------------------------------------------------
    def rest_get(self, path: str, timeout: Optional[float] = None, **params) -> Response:
        """GET {api_base}{path}?params. Path starts with '/', e.g. '/IVVc/1234'.

        `timeout` is reserved, never a query parameter: the ERP has no such argument, and a
        register read CAN hang — sorting on a field a register carries but is not indexed on
        did not answer in 120 s on the demo database.
        """
        if "%" in str(params.get("range") or ""):
            # Books decodes `range` twice and `filter.` once: "SOODUS 10%" came back as another code
            # (pkorea 1381, both sign-ins, 2026-12-25).
            params["range"] = str(params["range"]).replace("%", "%25")
        query = ("?" + urllib.parse.urlencode(params)) if params else ""
        for name, value in urllib.parse.parse_qsl(urllib.parse.urlsplit(path + query).query):
            if name.strip().casefold() == "sort" and value.strip().casefold() == "uuid":
                raise ErpError(UUID_SORT_REFUSAL)
        return self.request(self.cfg.api_base + path + query, timeout=timeout)

    def web_api(self, action: str, body: Optional[dict] = None, timeout: Optional[float] = None,
                **params) -> Response:
        """/WebExcellentAPI.hal?action=…&usercode=… ; JSON body → POST.

        `usercode` is added from the config unless given: the server looks the user's access
        group up from it and answers "Access denied" without it — the same words it uses for a
        repname it cannot find, so check the name before blaming rights.
        """
        if action == "document" or (action == "action" and params.get("register") == "getfile"):
            if body is not None or "compno" in params:
                raise UnapprovedWrite("Invalid download request. Nothing was sent.")
            query = urllib.parse.urlencode({"action": action, **params, "compno": self.company})
            return self.request(self.cfg.server_root + "/WebExcellentAPI.hal?" + query, timeout=timeout)
        if not _read_action(action, {"register": [params.get("register", "")]}):
            raise UnapprovedWrite("This WebExcellentAPI action is not read-only. Nothing was sent.")
        if action == "action" and params["register"] == "getattachlist":
            if (body is not None or not params.get("regname") or not params.get("id")
                    or params.keys() - {"register", "regname", "id", "usercode", "compno"}):
                raise UnapprovedWrite("Invalid attachment list request. Nothing was sent.")
            url = self._attachment_list_url(params["regname"], params["id"])
            return self.request(url, timeout=timeout)
        # `compno` is the configured company, always, and last so no caller can name another:
        # Books answers from the company it names even on a cookie logged in to a different
        # one (P6, measured on pkorea 2026-11-18: docs/probes/2026-11-P6-company.md).
        params = {"action": action, "usercode": self.usercode or self.cfg.user, **params,
                  "compno": self.cfg.company}
        if action == "action" and params["register"] in ("getrecordlinks", "getreporttransaction"):
            params.pop("usercode")
        url = "%s/WebExcellentAPI.hal?%s" % (self.cfg.server_root, urllib.parse.urlencode(params))
        data = json.dumps(body).encode("utf-8") if body is not None else None
        headers = {"Content-Type": "application/json"} if data is not None else None
        return self.request(url, data, headers, timeout)

    def sub_action(self, register: str, **params) -> Response:
        """The `action=action&register=<name>` family: getreportfilters, getstartupitems, …"""
        if register != "getfile" and register not in READ_SUB_ACTIONS:
            raise UnapprovedWrite("This sub-action is not read-only. Nothing was sent.")
        return self.web_api("action", register=register, **params)

    def register_right(self, register: str, *, fresh=False) -> str:
        if fresh or self._rights is None:
            self._rights = None
            try:
                if not self.cookie:
                    self.login()  # Resolve the local usercode before web_api builds the URL.
                response = self.sub_action("getuseraccessrights")
                rows = response.json() if response.status == 200 else None
            except (SignInAgain, MyStandardUnavailable, CompanyAccessError, NotSent):
                raise
            except (ErpError, OSError, HTTPException, ValueError):
                return "unknown"
            if not isinstance(rows, list) or not all(isinstance(row, dict) for row in rows):
                return "unknown"
            # One row per module that lists the register. A closed module lowers its own row only.
            rights = {}
            for row in rows:
                name, access = row.get("window_class"), row.get("access")
                if row.get("type") == "register" and isinstance(name, str):
                    access = access if access in ("none", "read", "full") else "unknown"
                    rights[name] = max(rights.get(name, "unknown"), access, key=_ACCESS_ORDER.index)
            self._rights = rights
        return self._rights.get(register, "unknown")

    def record_links(self, register: str, record_id: str,
                     timeout: float | None = None) -> list[tuple[str, str, str]]:
        """Only the linked register, number and company. An error is never an empty list."""
        response = self.sub_action("getrecordlinks", regname=register, id=record_id, timeout=timeout)
        root = link_data(response, self.company)
        if not len(root) or root[0].tag != "res" or root[0].get("regname") != "LinkVc":
            raise ErpError("Books did not return a document link list.")
        links = []
        for row in root[1:]:               # the rows follow <res>, they are not inside it
            target = row.findtext("VcName", "").strip()
            number = row.findtext("ID", "").strip()
            company = row.findtext("CompNr", "").strip()
            if row.tag != "LinkVc" or not target or not number:
                raise ErpError("Books returned an incomplete document link.")
            links.append((target, number, company))
        return links

    def attach_list(self, register: str, record_id: str,
                    timeout: float | None = None) -> list[tuple[str, str, int]]:
        if register in attachments.LINK_REGISTERS:
            if register == "TRVc":
                record_id = ":".join(reversed(record_id.split("/")))
            query = urllib.parse.urlencode(dict(action="action", register="getrecordlinks",
                                                regname=register, id=record_id, compno=self.company))
            response = self.request(self.cfg.server_root + "/WebExcellentAPI.hal?" + query,
                                    timeout=timeout, _file_check=True, follow_redirects=False)
            parse = attachments.parse_links
        else:
            response = self.sub_action("getattachlist", regname=register, id=record_id, timeout=timeout)
            parse = attachments.parse_list
        if response.status in (401, 403):
            if b"no access to company" in response.body.lower():
                raise CompanyAccessError(self.company)
            raise AttachmentAccessDenied(f"Books attachment list returned HTTP {response.status}.")
        if response.status == 405 and "not allowed" in response.text.casefold():
            raise AttachmentAccessDenied("Books denied access to the attachment list.")
        if response.status != 200:
            raise ErpError(f"Books attachment list returned HTTP {response.status}.")
        text = response.text
        if re.search(r"""(?:^\s*|<(?:res|error)\b[^>]*\s(?:errstr|description)\s*=\s*["'])"""
                     r"""(?:access denied|not allowed)\b""", text, re.I):
            raise AttachmentAccessDenied("Books denied access to the attachment list.")
        try:
            return parse(text)
        except ValueError:
            raise ErpError("Books returned an invalid attachment list.") from None

    def attach_triple(self, register: str, record_id: str,
                      f: attachments.AttachedFile | str, *, allow_login: bool = True) -> tuple[str, str, str]:
        """Build the exact upload for both approval and dispatch after resolving the user."""
        if not self.cookie:
            if not allow_login:
                raise approval.AttachmentSessionEnded()
            self.login()
        root = urllib.parse.urlsplit(self.cfg.server_root).path
        if register in attachments.LINK_REGISTERS:
            return attachments.link_triple(register, record_id, self.company, f, root_path=root)
        return attachments.write_triple(
            register, record_id, self.company, f, usercode=self.usercode or self.cfg.user,
            root_path=root)

    def attach_upload(self, approved: approval.Approved, register: str, record_id: str,
                      f: attachments.AttachedFile | str, timeout: float | None = None) -> Response:
        if not isinstance(approved, approval.Approved) or not approved.live():
            raise UnapprovedWrite("The approval does not cover this write. Nothing was sent.")
        try:
            method, path, body = self.attach_triple(register, record_id, f)
        except SignInAgain as exc:
            raise attachment_sign_in_error(exc, sent=False) from exc
        except NotSent:
            raise
        except Exception as exc:
            raise NotSent("Could not prepare the upload. Nothing was sent.") from exc
        if register == "ExpVc" and isinstance(f, str) and (created_id := approved.created_upload_id()):
            body = approval.created_link_body(body, self.company, created_id)
            if body is None or record_id != created_id:
                raise UnapprovedWrite("The approval does not cover this write. Nothing was sent.")
        content = "application/json" if register in attachments.LINK_REGISTERS else "application/xml; charset=UTF-8"
        return self.request(self.cfg.origin + path, body, {"Content-Type": content}, timeout,
                            method=method, approved=approved)

    def run_report(self, window_class: str, repname: str, spec: dict,
                   timeout: Optional[float] = None, *, lang: str = "") -> Response:
        """POST action=report. Only this method sends reports. The language belongs to the action."""
        body = _report_body(window_class, repname, spec, lang)
        response = self.web_api("report", body, timeout=timeout)
        if getattr(response, "endpoint_missing", False) is True:
            raise ReportsClosed()
        return response


def scrub_traceback(exc: BaseException) -> None:
    """Clear the locals of every finished frame in `exc`'s traceback and its chained exceptions.

    A failed sign-in (a wrong password, most often) raised an error whose frames held the Config
    with the password, the base64 token and the request with its Authorization header; any code
    that kept the exception kept the password (Task 39 review MUST-FIX). Frames still running
    cannot be cleared; their callers drop their own copies before re-raising."""
    import inspect

    # Generator and coroutine frames are left alone: on Python 3.11-3.12 clearing a SUSPENDED one
    # closes it under its caller (Sol re-check of 581e3b8); the login path has none.
    resumable = inspect.CO_GENERATOR | inspect.CO_COROUTINE | inspect.CO_ASYNC_GENERATOR
    seen, stack = set(), [exc]
    while stack:
        current = stack.pop()
        if current is None or id(current) in seen:
            continue
        seen.add(id(current))
        tb = current.__traceback__
        while tb is not None:
            if not tb.tb_frame.f_code.co_flags & resumable:
                try:
                    tb.tb_frame.clear()
                except RuntimeError:        # still running: its own code drops its copies
                    pass
            tb = tb.tb_next
        stack += [current.__cause__, current.__context__]


# The envelope of a REST register read: the document's ROOT element is <data ...> (after an
# optional XML declaration), answering for CUVc by its register attribute or its first record.
# Not any "<data" in an HTML page or a comment (Sol re-checks of 6ff701b and b6967c4).
_ROOT_DATA = re.compile(rb"\s*(?:<\?xml[^>]*\?>\s*)?(<data(?:\s[^>]*)?/?>)\s*(<CUVc\b)?")


def _answers_for_cuvc(body) -> bool:
    match = _ROOT_DATA.match(body or b"")
    if not match:
        return False
    return data_attrs(match[1]).get("register") == "CUVc" or (
        "register" not in data_attrs(match[1]) and match[2] is not None)


_HOSTED_TRANSPORT_ERRORS = (OSError, SignInAgain, RedirectRefused)


def books_unreachable(exc: BaseException) -> bool:
    """Read diagnosis only. A closed connection cannot prove a write was never sent."""
    import errno

    if isinstance(exc, urllib.error.HTTPError):
        return False
    if getattr(exc, "books_unreachable", False) or _never_connected(exc):
        return True
    reason = getattr(exc, "reason", exc)
    return (isinstance(reason, (ConnectionError, IncompleteRead))      # closed before or within its answer
            or isinstance(exc, urllib.error.URLError) and isinstance(reason, str)
            or isinstance(reason, OSError) and reason.errno in (errno.ENETUNREACH, errno.EHOSTUNREACH)
            or isinstance(reason, (OSError, HTTPException)) and looks_like_a_crash(reason))


def _hosted_transport_error(exc: Exception) -> Exception:
    """Keep status and exception type while discarding the original transport details."""
    original = exc
    if isinstance(exc, urllib.error.HTTPError):
        error = urllib.error.HTTPError("", exc.code, "Excellent Books returned an HTTP error.",
                                       None, None)
    elif isinstance(exc, CallerTokenExpired):
        # Nothing-sent stays nothing-sent (SignInAgainNotSent): the class is kept, the text fixed.
        error = (CallerTokenExpiredNotSent if isinstance(exc, NotSent) else CallerTokenExpired)(
            "This call's sign-in token expired while it waited.")
    elif isinstance(exc, SignInAgain):
        error = (SignInAgainNotSent if isinstance(exc, NotSent) else SignInAgain)(
            "Sign in to Excellent Books again.")
    elif isinstance(exc, MyStandardUnavailable):
        error = (_MyStandardUnavailableNotSent if isinstance(exc, NotSent)
                 else MyStandardUnavailable)()
    elif isinstance(exc, RedirectRefused):
        error = RedirectRefused("Excellent Books redirected the request to a disallowed address.")
    else:
        if isinstance(exc, urllib.error.URLError) and isinstance(exc.reason, BaseException):
            original = exc.reason
        if looks_like_a_crash(exc):
            error = ConnectionResetError("Excellent Books closed the connection.")
        elif isinstance(exc, TimeoutError):
            error = TimeoutError("Excellent Books did not answer in time.")
        elif isinstance(original, TimeoutError):
            error = urllib.error.URLError(TimeoutError("Excellent Books did not answer in time."))
        else:
            error = OSError("Could not reach Excellent Books.")
    error.books_error_type = getattr(original, "books_error_type", type(original).__name__)
    error.books_unreachable = books_unreachable(exc)
    return error


class ReportLoginRefused(ErpError):
    """Books refused the login for reports, while the person's normal login stands. Nothing was sent."""


class ReportRunning(TimeoutError):
    """Another report of this Books server was still out. Nothing was sent."""


_report_locks = {}
_report_locks_guard = Lock()
_discovery_locks = WeakValueDictionary()


def _report_lock(origin):
    with _report_locks_guard:
        if origin not in _report_locks:
            _report_locks[origin] = Lock()
        return _report_locks[origin]


class HostedSession(Session):
    """A hosted Books session with guarded requests and sanitized transport errors."""

    _write_reset = "sign out and sign in again"

    @property
    def alive(self) -> bool:
        return self.cookie is not None

    def end(self) -> None:
        self.report_retry.end()
        self.cookie = None
        self.kept_names.clear()

    def run_report(self, window_class: str, repname: str, spec: dict,
                   timeout: Optional[float] = None, *, lang: str = "", lock_wait=None) -> Response:
        # ESTSTD-2070: even a field listing can mix cells with another report.
        lock = _report_lock(self.cfg.origin)
        seconds = desktop_read_timeout(timeout or self.timeout)
        started = None
        if not lock.acquire(blocking=False):
            started = time.monotonic()
            wait = seconds if lock_wait is None else min(seconds, lock_wait)
            if not lock.acquire(timeout=wait):
                raise ReportRunning("Another report is still running.")
        try:
            if started is not None:
                seconds -= time.monotonic() - started
                if seconds <= 0:
                    raise TimeoutError("The report ran out of time waiting for Books.")
            return super().run_report(window_class, repname, spec, timeout=seconds, lang=lang)
        except (TimeoutError, urllib.error.URLError) as exc:
            exc.report_timeout = seconds
            raise
        finally:
            lock.release()

    def request(self, url: str, body: bytes | str | None = None, headers: Optional[dict] = None,
                timeout: Optional[float] = None, method: Optional[str] = None,
                approved=None, *, follow_redirects: bool = True, _file_check: bool = False) -> Response:
        try:
            return super().request(url, body, headers, timeout, method, approved,
                                   follow_redirects=follow_redirects, _file_check=_file_check)
        except _HOSTED_TRANSPORT_ERRORS as exc:
            error = _hosted_transport_error(exc)
        finally:
            if approved is not None and isinstance(self, MyStandardSession):
                # A page already in flight can repopulate the list cleared before the save.
                # Leave that page with the old list, even if the save's reply was lost.
                self.kept_names = kept_names.KeptNames()
        # A suppressed context still carries the original error object. Raise after handling it.
        raise error

    def _before_send(self) -> None:
        """A call resolves its connection, may wait for its turn, then sends: the connection is
        asked again here, so a revoke, a drop or inactivity expiry that came in between sends
        nothing, not even the dead cookie (Sol review of 59de990, MUST 2). `ended` is set by
        hosted.BooksConnection."""
        ended = getattr(self, "ended", None)
        if not self.alive or (ended is not None and ended()):
            self.cookie = None
            raise SignInAgain("Sign in to Excellent Books again.")
        # The bearer is checked when the request arrives; a call that waited for its turn past
        # the token's end sends nothing more (Sol re-check of 6ff701b, MUST A).
        from . import hosted
        if hosted.caller_token_expired():
            raise CallerTokenExpired("This call's sign-in token expired while it waited.")

    def logout(self) -> bool:
        """Return False. No REST logout was documented on 2026-11-19.

        Source: https://api-docs.excellent.ee/rest-api-docs.html
        """
        return False


def employee_mode(session) -> bool:
    """A hosted session on one of Excellent's own Books servers (hosted.employee_servers): reports
    and purchase invoices run on any Books build there. Read again on every check, so a server
    taken off the list loses it at the next call. Never in a local or plugin install."""
    if not isinstance(session, HostedSession):
        return False
    from . import config, hosted
    try:
        if config.mode() != "hosted":
            return False
    except config.ConfigError:
        return False
    return hosted.is_employee_origin(getattr(session.cfg, "origin", None), os.environ)


class MyStandardSession(HostedSession):
    """An HSESSION minted with a StandardID bearer for one Books company."""

    def __init__(self, cfg: Config, tokens):
        from . import control

        self._root = self
        self.normal = self
        self.second_read = False            # the login of the second read lane
        self.second_read_after = 0.0        # Books refused that login: not tried again before this time
        super().__init__(cfg)
        self.tokens = tokens
        self.guard = control.hosted_guard
        self.ended = None
        self.grant_id = None
        self.on_suspend_writes: Optional[Callable[[], None]] = None
        self._company_sessions = {cfg.company: self}
        self._person_checked = False
        self._person: str | None = None
        self._hint_lock = Lock()
        # A successful listing belongs to the server and company, across grants.
        with _report_locks_guard:
            self.discovery_lock = _discovery_locks.setdefault(cfg.api_base, Lock())

    @property
    def kept_names(self):
        return self.normal._kept_names

    @kept_names.setter
    def kept_names(self, value):
        self.normal._kept_names = value

    def suspend_writes(self) -> None:
        super().suspend_writes()
        if persist := self._root.on_suspend_writes:
            persist()

    @property
    def guard(self) -> Optional[Callable[..., None]]:
        return self._root._guard_callback

    @guard.setter
    def guard(self, check: Optional[Callable[..., None]]) -> None:
        self._root._guard_callback = check

    @property
    def ended(self) -> Optional[Callable[[], bool]]:
        return self._root._ended

    @ended.setter
    def ended(self, check: Optional[Callable[[], bool]]) -> None:
        self._root._ended = check

    @property
    def grant_id(self) -> Optional[str]:
        return self._root._grant_id

    @grant_id.setter
    def grant_id(self, grant_id: Optional[str]) -> None:
        self._root._grant_id = grant_id

    @classmethod
    def open(cls, cfg: Config, tokens, timeout: float = 20.0) -> MyStandardSession:
        session = cls.restored(cfg, tokens)
        normal_timeout, session.timeout = session.timeout, timeout
        session.login(initial=True)
        session.timeout = normal_timeout
        return session

    @classmethod
    def restored(cls, cfg: Config, tokens) -> MyStandardSession:
        return cls(cfg, tokens)

    @property
    def alive(self) -> bool:
        return not self.tokens.dead

    def end(self, *, evict: bool = False) -> None:
        self.report_retry.end()
        self.tokens.end(evict=evict)
        for session in tuple(self._company_sessions.values()):
            session.cookie = None
            session.kept_names.clear()

    def logout_companies(self) -> None:
        for session in tuple(self._company_sessions.values()):
            if session.cookie:
                session.logout()

    def _before_send(self) -> None:
        super()._before_send()
        # A different company can still have a live cookie after a rotation save failed.
        try:
            if self.cookie:
                self.tokens.refresh_expired()
            else:
                self.tokens.retry_pending_rotation()
        except MyStandardUnavailable:
            raise _MyStandardUnavailableNotSent() from None

    def login(self, *, initial: bool = False) -> None:
        self.cookie = None
        if self.second_read and time.monotonic() < self.normal.second_read_after:
            raise ReportLoginRefused("Excellent Books refused the second login.")
        url = self.cfg.api_base + "/CUVc?fields=Code&limit=1"
        token = None
        try:
            for _ in range(2):
                self._before_send()
                self._guard("GET", url, login=True)
                token = (self.tokens.bearer() if token is None
                         else self.tokens.bearer(not_this=token))
                if self._bearer_login(url, token):
                    if not self.alive:  # Sign-out while Books was returning the new cookie.
                        self.cookie = None
                        raise SignInAgain("Sign in to Excellent Books again.")
                    return
                if initial:
                    # A Books user outside a company can get the same refusal as an
                    # unknown login. Let the callback check the other listed companies
                    # with the fresh bearer before deciding whether to end the grant.
                    raise SignInAgain("Sign in to Excellent Books again.")
            if self.second_read:        # never ends the sign-in: the first lane may be renewing its login
                self.normal.second_read_after = time.monotonic() + 15 * 60
            if self.second_read or self.normal is not self and self.normal.cookie:
                # The person keeps the sign-in. If it is over, their next read finds that out.
                raise ReportLoginRefused("Excellent Books refused to open a session for reports. "
                                         "Reading records still works. Try the report again in some minutes.")
            self.end()
            raise SignInAgain("Sign in to Excellent Books again.")
        except MyStandardUnavailable:
            error = _MyStandardUnavailableNotSent()
        except CallerTokenExpired:
            error = CallerTokenExpiredNotSent("This call's sign-in token expired while it waited.")
        except SignInAgain:
            error = SignInAgainNotSent("Sign in to Excellent Books again.")
        finally:
            token = None
        # Session.request preserves these on first login and accounts for an earlier write send
        # when re-authentication fails.
        raise error

    def _bearer_login(self, url: str, token: str) -> bool:
        request = urllib.request.Request(url, method="GET")
        setattr(request, _NO_REDIRECT, True)
        setattr(request, _BEFORE_SEND, self._before_send)
        request.add_header("Authorization", "Bearer " + token)
        try:
            try:
                with _books_io(request=request, timeout=desktop_read_timeout(self.timeout)) as response:
                    cookie = None
                    for header, value in response.getheaders():
                        if header.lower() == "set-cookie" and "HSESSION=" in value:
                            cookie = value.split("HSESSION=", 1)[1].split(";", 1)[0]
                    attrs = data_attrs(_books_io(response=response, records=True))
                    version = attrs.get("systemversion") or None
            except urllib.error.HTTPError as exc:
                if exc.code == 401:
                    _, company_denied = _inspect_unauthorized(exc)
                    if not company_denied:
                        return False
                    error = CompanyAccessError(self.cfg.company)
                else:
                    with exc:
                        if exc.code == 403:
                            return False
                        if _unchallenged_404(exc) and _blocked_login(exc.read1(2048)):
                            error = ConnectorBlocked()
                        elif exc.code == 405 and _API_OFF.fullmatch(_books_io(response=exc).decode("utf-8", "replace")):
                            error = RestApiNotAllowed(REST_API_NOT_ALLOWED)
                        else:
                            error = _hosted_transport_error(exc)
            else:
                if not cookie:
                    raise ErpError("login did not return an HSESSION cookie")
                self.cookie, self.system_version = cookie, version
                return True
        except _HOSTED_TRANSPORT_ERRORS + (HTTPException,) as exc:
            error = _hosted_transport_error(exc)
        finally:
            request.remove_header("Authorization")
            token = None
        raise error

    def _login_again(self) -> None:
        # Session.request is still handling the rejected cookie call. A failure
        # during re-login can inherit its HTTP reason in the exception context.
        rejected = sys.exception()
        if isinstance(rejected, urllib.error.HTTPError) and rejected.code in (401, 403):
            rejected.msg = "Excellent Books refused the session."
        if self.cookie and self._still_signed_in():
            return
        self.login()

    def resolve_usercode(self) -> None:
        self.usercode = None
        self.usercode_resolved = False

    def _person_url(self) -> str:
        query = urllib.parse.urlencode({"action": "windowactions", "compno": self.company})
        return self.cfg.server_root + "/WebExcellentAPI.hal?" + query

    def signed_in_person(self) -> str | None:
        if self._person_checked:
            return self._person
        if not self.cookie or self.system_version is None:
            self.login()
        if not supports_person_lookup(self.system_version):
            return None
        try:
            response = self.request(self._person_url(), PERSON_BODY, {"Content-Type": "application/json"})
            data = response.json() if response.status == 200 else None
        except (SignInAgain, MyStandardUnavailable, CompanyAccessError, NotSent):
            raise
        except (ErpError, OSError, HTTPException, ValueError):
            data = None
        self._person_checked = True  # One try per sign-in and company, including a blank answer.
        if (isinstance(data, dict) and data.get("success", True) is True
                and data.get("res", True) is True and isinstance(data.get("record"), dict)):
            code = data["record"].get("MainPersons")
            if isinstance(code, str) and code.strip() and "," not in code and "\ufffd" not in code and code.isprintable():
                self._person = code.strip()
        return self._person

    def reports_allowed(self) -> bool:
        from . import hosted

        if employee_mode(self):
            # Any build; the build is learnt first so the crash markers and the run-name
            # refusals see it (blind review of 0285856d, SHOULD 2).
            if not self.cookie or self.system_version is None:
                self.login()
            # No known build, no report: the crash markers are per build (Astra re-check of 25db7234).
            return self.system_version is not None
        builds = hosted.report_builds(os.environ)
        # Sign-in learns the build for restored and company sessions. An empty list needs no login.
        if builds and (not self.cookie or self.system_version is None):
            self.login()
        return hosted.report_build_allowed(self.system_version, builds)

    def web_api(self, action: str, body: Optional[dict] = None, timeout: Optional[float] = None,
                **params) -> Response:
        if action == "document" or (action == "action"
                                    and params.get("register") in ("getattachlist", "getfile")):
            return super().web_api(action, body, timeout, **params)
        if action == "report" and not self.reports_allowed():
            from .reports import MYSTANDARD_REPORTS_OFF

            raise MyStandardReportRefused(MYSTANDARD_REPORTS_OFF)
        if action == "report":
            from .reports import MYSTANDARD_COUNTER_REFUSAL, mystandard_counter_report

            if mystandard_counter_report([(body or {}).get("repname", "")], self.system_version):
                raise MyStandardReportRefused(MYSTANDARD_COUNTER_REFUSAL)
        if not _read_action(action, {"register": [params.get("register", "")]}):
            raise UnapprovedWrite("This WebExcellentAPI action is not read-only. Nothing was sent.")
        params = {name: value for name, value in params.items() if name.casefold() != "usercode"}
        params = {"action": action, **params, "compno": self.cfg.company}
        url = "%s/WebExcellentAPI.hal?%s" % (self.cfg.server_root, urllib.parse.urlencode(params))
        data = json.dumps(body).encode("utf-8") if body is not None else None
        headers = {"Content-Type": "application/json"} if data is not None else None
        return self.request(url, data, headers, timeout)

    def for_company(self, code: str | int) -> MyStandardSession:
        code = _company_code(code)
        if code not in self._company_sessions:
            session = self.restored(self.cfg.for_company(code), self.tokens)
            # BooksConnection can attach the grant after the company sessions have logged in.
            session._root = self._root
            session.report_retry = self.report_retry
            session._company_sessions = self._company_sessions
            session._writes_suspended = self._writes_suspended
            self._company_sessions[code] = session
        return self._company_sessions[code]

    def for_reports(self) -> MyStandardSession:
        """The same person's own Books login for reports. A report can run beside a read or a save (hosted.REPORT_GATE);
        with one login, a renewal by one of them would change the cookie and the build under the other."""
        return self._separate_login("reports")

    def for_second_read(self) -> MyStandardSession:
        return self._separate_login("read")

    def _separate_login(self, purpose: str) -> MyStandardSession:
        key = purpose, self.cfg.company        # never a company code
        if key not in self._company_sessions:
            session = self.restored(self.cfg, self.tokens)
            session._root = self._root
            session._company_sessions = self._company_sessions
            session._writes_suspended = self._writes_suspended
            session.read_lately = self.read_lately          # what was run and read counts for one chat
            session.report_retry = self.report_retry
            session.normal = self.normal
            session.second_read = purpose == "read"
            return self._company_sessions.setdefault(key, session)
        return self._company_sessions[key]


# -- reading REST list responses --------------------------------------------------------------
#
# `<data register='CUVc' …><CUVc register='CUVc' sequence='1123' url='…'><Code>C000001</Code>
#  <CountryCode>EE</CountryCode></CUVc>…</data>`
#
# Every element carries attributes, so a pattern looking for `<CUVc>` matches nothing and
# returns a plausible-looking zero. Match the tag followed by a word boundary.

_LEAF = re.compile(r"<([A-Za-z0-9_]+)>([^<]*)</\1>")
_DATA = re.compile(r"<data\b([^>]*)>")
# Either quote (valid-until re-check NIT: a double-quoted 1142 lost its diagnostic).
# A name starts the attribute: `request-range=` never answers as `range` (Sol review 41d7c81).
_ATTR = re.compile(r"""(?<![\w:.-])([A-Za-z0-9_]+)=(?:'([^']*)'|"([^"]*)")""")


def _attrs(text: str) -> dict:
    return {name: single or double for name, single, double in _ATTR.findall(text)}


# A connection the ERP dropped mid-request is how a server restart looks from here. Matched by
# TYPE first: on Windows a reset reads "[WinError 10054] An existing connection was forcibly
# closed by the remote host", and only the Linux wording was matched before (release review
# 10-05, I3). http.client.RemoteDisconnected is a ConnectionResetError.
_CRASH_TEXT = ("remote end closed", "remotedisconnected", "connection reset", "forcibly closed")


def looks_like_a_crash(exc: BaseException) -> bool:
    if isinstance(exc, urllib.error.URLError) and isinstance(getattr(exc, "reason", None),
                                                             BaseException):
        exc = exc.reason
    if isinstance(exc, ConnectionResetError):
        return True
    text = ("%s %s" % (type(exc).__name__, exc)).lower()
    return any(mark in text for mark in _CRASH_TEXT)


def _write_transport_lost(exc: BaseException) -> bool:
    if isinstance(exc, urllib.error.HTTPError):
        return False
    if isinstance(exc, urllib.error.URLError):
        # urllib can wrap an exception or report the transport failure as text.
        return not isinstance(exc.reason, urllib.error.HTTPError)
    return isinstance(exc, (OSError, HTTPException))


def link_data(response: Response, company: str) -> ElementTree.Element:
    """Both the link list and the indexed lookups must return a complete data envelope."""
    if response.status in (401, 403) and b"no access to company" in response.body.lower():
        raise CompanyAccessError(company)
    if response.status != 200:
        raise ErpError(f"Books document links returned HTTP {response.status}.")
    try:
        # Books does not escape these free texts ("A & B"), and nobody reads them here.
        text = re.sub(r"<(Comment|Users)>.*?</\1>", "", response.text, flags=re.S)
        root = ElementTree.fromstring(text)
    except ElementTree.ParseError:
        raise ErpError("Books returned invalid document link data.") from None
    if (root.tag != "data" or root.find(".//error") is not None
            or reply_problems(response.body, structured=True)
            or any(res.get("errstr") for res in root.iter("res"))):
        raise ErpError("Books refused the document link read.")
    return root


def data_attrs(body) -> dict:
    """The `<data …>` element's own attributes — what the server thought it was asked.

    `register`, `sequence`, `systemversion`, `linkid`, `sort`, `key` and, when one was given,
    `range`. This is not bookkeeping: the ERP answers a span it cannot read in the key's own
    type by SUBSTITUTING one, and the substitute appears here and nowhere else. Measured
    2026-09-16 on the demo, `sort=DueDate&range=0:zzzzzzzz` came back
    `range='2026-09-01:2026-09-16'` — the current month — having returned 0 of 2,210 open
    invoices with an HTTP 200. `filter` is NOT echoed, which is why a filter can only be sent
    against a checked field list; see `ebmcp/records.py`.
    """
    text = body.decode("utf-8", "replace") if isinstance(body, (bytes, bytearray)) else str(body)
    found = _DATA.search(text[:2000])
    return {k: html.unescape(v) for k, v in _attrs(found.group(1)).items()} if found else {}


_PROBLEM = re.compile(r"<(message|error)\b([^>]*)>")


def reply_problems(body, *, structured: bool = False) -> list:
    """What a write's reply complained about, in the order it said it.

    Measured on :4455 (8.5.56.1370, 2026-11-11), a company contact without a registration number:
    `<message description='Enter Reg.nr.1'/><error code='1501432' description='' field='RegNr1'/>`
    at HTTP 200, and no record. Two root elements, so it is read by shape, not as XML. This
    EXPLAINS a record the read-back did not find; it never decides whether one exists - a
    receipt create returned three errors and a correct record (receipts.py).
    """
    if not body:
        return []
    text = body.decode("utf-8", "replace") if isinstance(body, (bytes, bytearray)) else str(body)
    if "-----" in text:
        # Withheld before the elements split it into separate fields (Sol review of 03ad0bf,
        # MUST 1): the outcome is stored for the approval page as well as answered.
        from . import privacy
        text = privacy.mask_key_text(text)[0]
    problems = []
    structured = structured or withholds_books_wording()
    for kind, attrs in _PROBLEM.findall(text[:20000]):
        found = {k: html.unescape(v) for k, v in _attrs(attrs).items()}
        if structured:
            entry = _structured_problem(kind, found)
        elif kind == "message":
            entry = {"message": found.get("description", "")}
        else:
            entry = {"error": found.get("code", ""), "field": found.get("field", ""),
                     "row": found.get("row", ""), "description": found.get("description", "")}
        entry = {k: v for k, v in entry.items() if v}
        if entry:
            problems.append(entry)
    return problems


# Hosted: Books' own wording never leaves in a write outcome (Sol re-check of 186d2fc, finding 5):
# a diagnostic can echo the session cookie, and the outcome is stored for the approval page as
# well as answered. No sweep for that exists (privacy.mask_private_keys withholds private keys),
# so only the structured parts stay: the error code, a field NAME and a row number.
WITHHELD = ("Books' wording is not passed on by this connector: open the record in "
            "Excellent Books, or enter it there, to read Books' own message.")
_CODE = re.compile(r"[0-9]{1,12}")
_FIELD = re.compile(r"[A-Za-z][A-Za-z0-9_]{0,40}")


def _structured_problem(kind: str, found: dict) -> dict:
    if kind == "message":
        # Kept as a fact (Books said something) so a caller's "an error came back" test holds.
        return {"message": WITHHELD}
    code, field, row = (str(found.get(name, "")) for name in ("code", "field", "row"))
    return {"error": code if _CODE.fullmatch(code) else "",
            "field": field if _FIELD.fullmatch(field) else "",
            "row": row if _CODE.fullmatch(row) else "",
            # A refusal with neither a code nor a field still says one was there.
            "description": WITHHELD if not (_CODE.fullmatch(code) or _FIELD.fullmatch(field))
            else ""}


def withholds_books_wording() -> bool:
    """Hosted and plugin mode pass on only Books' codes, field names and row numbers: a
    Books diagnostic can echo the session cookie (Astra review of slice 2, MUST 4). The local
    developer install keeps Books' own words."""
    from . import config
    try:
        return config.mode() in ("hosted", "plugin")
    except config.ConfigError:
        return False


def _hosted_mode() -> bool:
    from . import config
    try:
        return config.mode() == "hosted"
    except config.ConfigError:
        return False


def _elements(body: bytes, register: str) -> list:
    text = body.decode("utf-8", "replace") if isinstance(body, (bytes, bytearray)) else str(body)
    return re.findall(r"<%s\b[^>]*>(.*?)</%s>" % (re.escape(register), re.escape(register)),
                      text, flags=re.S)


def _field(fragment: str, field: str) -> Optional[str]:
    found = re.search(r"<%s\b[^>]*>(.*?)</%s>" % (re.escape(field), re.escape(field)),
                      fragment, flags=re.S)
    return found.group(1).strip() if found else None


def unescape(text: str) -> str:
    """XML entities arrive escaped. Re-escaping them for HTML without decoding first turns
    "Tom &amp; Co" into "Tom &amp;amp; Co" on the page."""
    return (text.replace("&lt;", "<").replace("&gt;", ">")
            .replace("&quot;", '"').replace("&apos;", "'").replace("&amp;", "&"))


def list_records(body, register: str, *, text_fields=()) -> list:
    """Every record as a flat dict of its own fields.

    Everything from `<rows` on is dropped: a register with matrix rows would otherwise flatten
    its last row into the record and overwrite the header's own `Sum` with a line's.
    """
    records = []
    for fragment in _elements(body, register):
        head = fragment.split("<rows", 1)[0]
        records.append({k: (html.unescape if k in text_fields else unescape)(v.strip())
                        for k, v in _LEAF.findall(head) if v.strip()})
    return records


def list_lines(body, register: str) -> list:
    """Every record as one flat dict PER LINE: the header's fields, then the line's own.

    For a register whose answer is on its lines (Payments: which invoice, to whom, how much).
    A line field overrides a header field of the same name. A record without lines is one row
    of its header alone, so no record is lost from a count.
    """
    return [row for lines in iter_record_lines(body, register) for row in lines]


def iter_record_lines(body, register: str, *, header_only=(), text_fields=()) -> Iterator[list[dict]]:
    """Yield each record's flattened rows together, in wire order."""
    for fragment in _elements(body, register):
        head, _, rest = fragment.partition("<rows")
        header = {k: (html.unescape if k in text_fields else unescape)(v.strip())
                  for k, v in _LEAF.findall(head) if v.strip()}
        lines = re.findall(r"<row\b[^>]*>(.*?)</row>", rest, flags=re.S)
        rows = []
        for line in lines:
            row = dict(header)
            row.update({k: unescape(v.strip()) for k, v in _LEAF.findall(line)
                        if k not in header_only and v.strip()})
            rows.append(row)
        yield rows or [header]


def records_with_lines(body, register: str) -> list:
    """Every record as (its header fields, {line number from 1: that line's fields}). The line
    number is the row's own `rownumber` plus one, as show_documents numbers lines; a row
    without the attribute takes its place in the list."""
    out = []
    for fragment in _elements(body, register):
        head, _, rest = fragment.partition("<rows")
        header = {k: unescape(v.strip()) for k, v in _LEAF.findall(head) if v.strip()}
        lines = {}
        for place, (attrs, inner) in enumerate(
                re.findall(r"<row\b([^>]*)>(.*?)</row>", rest, flags=re.S)):
            number = re.search(r"""rownumber=['"](\d+)['"]""", attrs)
            lines[(int(number.group(1)) if number else place) + 1] = {
                k: unescape(v.strip()) for k, v in _LEAF.findall(inner) if v.strip()}
        out.append((header, lines))
    return out


def login_user_ok(user: str) -> bool:
    """A user name Basic can carry unambiguously: no colon, no control character."""
    return bool(user) and ":" not in user and not any(ord(c) < 32 or ord(c) == 127 for c in user)


def list_values(body, register: str, field: str) -> list:
    """Every record's `field`, in order. Records without it are skipped, not guessed at."""
    values = (_field(fragment, field) for fragment in _elements(body, register))
    return [v for v in values if v]


def list_pairs(body, register: str, key: str, field: str) -> dict:
    """`{key: field}` for records carrying both — the shape a join needs."""
    pairs = {}
    for fragment in _elements(body, register):
        code, value = _field(fragment, key), _field(fragment, field)
        if code and value:
            pairs[code] = value
    return pairs
