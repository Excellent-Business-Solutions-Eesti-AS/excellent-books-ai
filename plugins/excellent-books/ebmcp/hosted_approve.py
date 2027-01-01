"""Hosted browser pages for approvals and short-lived file links."""
from __future__ import annotations

import hmac
import logging
import math
import re
import secrets
import time
from collections import deque
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import datetime, timezone
from hashlib import sha256
from html import escape
from threading import Lock
from typing import Literal, Optional
from urllib.parse import parse_qsl, quote, unquote, urlsplit

from pydantic import AnyHttpUrl
from starlette.concurrency import run_in_threadpool
from starlette.requests import ClientDisconnect, Request
from starlette.responses import HTMLResponse, RedirectResponse, Response
from starlette.routing import Route

from . import approval, approval_page, control, erp, hosted, hosted_store, page_texts, standardid, usage

MAX_APPROVERS = 2000
STRIKES = 10
STRIKE_SECONDS = 900
HANDOFF_SECONDS = 60
NONCE_SECONDS = 900
REFRESH_SECONDS = 10
_ATTACH = "/approve/attach"
_PRIVATE_PATHS = (_ATTACH, "/auth/books", standardid.CALLBACK_PATH, "/file/")
_HEADERS = approval_page.HEADERS


def base_path(env) -> str:
    return urlsplit(str(AnyHttpUrl(hosted._issuer(env)))).path.rstrip("/")


def cookie_name(env) -> str:
    return "ebmcp_approver_test" if base_path(env) == "/test" else "ebmcp_approver"


@dataclass(frozen=True, repr=False)
class ApproverCookies:
    session: str
    binding: str


def _loopback_http(env) -> bool:
    """Dev mode on a loopback HTTP issuer: the one case whose cookies go without the __Host-
    prefix and Secure. Dev mode alone also allows an https public issuer, where a sibling could
    then plant the binding or the hand-off nonce (opus review of 8e83038, N2)."""
    if not hosted._dev(env):
        return False
    url = hosted._http_url(hosted._issuer(env))
    return url is not None and url.scheme == "http" and hosted._is_loopback(url.host)


def _host_cookie_name(name: str, env) -> str:
    prefix = "" if _loopback_http(env) else "__Host-"
    suffix = "_test" if base_path(env) == "/test" else ""
    return f"{prefix}{name}{suffix}"


def binding_cookie_name(env) -> str:
    return _host_cookie_name("ebmcp_approver_binding", env)


def set_approver_cookies(response: Response, cookies: ApproverCookies, env) -> None:
    secure = "" if _loopback_http(env) else "; Secure"
    attributes = f"HttpOnly{secure}; SameSite=Lax; Max-Age={hosted_store.UNUSED_SECONDS}"
    response.headers.append("set-cookie", f"{cookie_name(env)}={cookies.session}; "
                            f"{attributes}; Path={base_path(env)}/approve")
    response.headers.append("set-cookie", f"{binding_cookie_name(env)}={cookies.binding}; "
                            f"{attributes}; Path=/")


def nonce_cookie_name(env) -> str:
    return _host_cookie_name("ebmcp_handoff", env)


def _nonce_cookie(value: str, env, age: int) -> str:
    secure = "" if _loopback_http(env) else "; Secure"
    return f"{nonce_cookie_name(env)}={value}; HttpOnly{secure}; SameSite=Strict; Path=/; Max-Age={age}"


def set_nonce_cookie(value: str, env) -> str:
    return _nonce_cookie(value, env, NONCE_SECONDS)


def _named_cookies(headers, name: str):
    for header in headers.getlist("cookie"):
        for part in header.split(";"):
            key, _, value = part.partition("=")
            if key.strip() == name:
                value = value.strip()
                yield value[1:-1] if value.startswith('"') and value.endswith('"') else value


def _read_named_cookie(headers, name: str) -> Optional[str]:
    values = _named_cookies(headers, name)
    value = next(values, None)
    if next(values, None) is not None:
        return None
    return value or None


def read_approver_cookies(headers, env, approvers: "Approvers") -> ApproverCookies | None:
    """The browser's pair. Every approver value is read, since a sibling site can plant
    duplicates; the store picks the one this binding opens (opus review of 8e83038, S1)."""
    binding = _read_named_cookie(headers, binding_cookie_name(env))
    sessions = [value for value in dict.fromkeys(_named_cookies(headers, cookie_name(env))) if value]
    if binding is None or not sessions:
        return None
    return approvers.pick([ApproverCookies(session, binding) for session in sessions])


def read_nonce_cookie(headers, env) -> Optional[str]:
    return _read_named_cookie(headers, nonce_cookie_name(env))


def _decoded(text: str) -> str:
    """Percent-decoded until stable (a copied link may be encoded more than once)."""
    for _ in range(8):
        plain = unquote(text)
        if plain == text:
            break
        text = plain
    return text.casefold()


def _mentions_private_path(text: str) -> bool:
    decoded = _decoded(text)
    return any(path in decoded for path in _PRIVATE_PATHS)


def _withheld_target(target: str) -> str:
    path, query_mark, _ = target.partition("?")
    decoded = _decoded(path).rstrip("/")
    if any(decoded in (route, "/test" + route) for route in _PRIVATE_PATHS):
        return path + ("?[withheld]" if query_mark else "")
    return "[target withheld]"


class AccessLogFilter(logging.Filter):
    """Keeps the hand-off token and browser sign-in parameters out of access logs.

    Uvicorn 0.42 logs (client, method, target, http version, status) and its AccessFormatter
    unpacks exactly those five, so that shape is kept and only the target is changed. The token
    only ever travels in the target. A private route keeps its path and loses
    its whole query; any other target that mentions a private route, at any depth of percent
    encoding, is withheld whole. Nothing is decoded into the line. Any other record shape that
    mentions a private route, and any error here, drops the line: the filter fails closed
    (Sol re-checks of 5c3bbcd and 65d0463).
    """

    def filter(self, record: logging.LogRecord) -> bool:
        try:
            args = record.args
            if isinstance(args, tuple) and len(args) == 5 and type(args[2]) is str:
                if _mentions_private_path(args[2]):
                    record.args = (*args[:2], _withheld_target(args[2]), *args[3:])
                return True
            return not _mentions_private_path(f"{record.msg} {args!r}")
        except Exception:
            return False


def _hash(value: str) -> bytes:
    return sha256(value.encode()).digest()


@dataclass(repr=False)
class _ApproverSession:
    binding_hash: bytes
    csrf_key: bytes
    grants: dict[str, str]
    last_used: float
    strikes: deque[float] = field(default_factory=deque)


@dataclass(repr=False)
class _Handoff:
    grant_id: str
    redirect: str
    nonce_hash: bytes
    expires: float
    redeemed: bool = False
    cookies: ApproverCookies | None = None


class Approvers:
    def __init__(self, sessions: hosted.BooksSessions, clock=time.monotonic):
        self._sessions = sessions
        self._clock = clock
        self._lock = Lock()
        self._approvers: dict[bytes, _ApproverSession] = {}
        self._handoffs: dict[bytes, _Handoff] = {}
        # A Books drop calls back here with the Books lock held. Never acquire that lock
        # while holding the approver lock.
        sessions.add_drop_listener(self.forget)

    def handoff(self, grant_id: str, redirect: str, *, nonce_hash: bytes) -> str:
        token = secrets.token_urlsafe(32)
        with self._lock:
            now = self._clock()
            for key, pending in list(self._handoffs.items()):
                if pending.expires <= now:
                    del self._handoffs[key]
            self._handoffs[_hash(token)] = _Handoff(grant_id, redirect, nonce_hash,
                                                    now + HANDOFF_SECONDS)
        return token

    def redeem(self, token: str, nonce: Optional[str]) -> _Handoff | None:
        key = _hash(token)
        with self._lock:
            pending = self._handoffs.get(key)
            if pending is None:
                return None
            if pending.expires <= self._clock():
                del self._handoffs[key]
                return None
            if nonce is None or not hmac.compare_digest(pending.nonce_hash, _hash(nonce)):
                if not pending.redeemed:
                    del self._handoffs[key]
                return None
            pending.redeemed = True
            return pending

    def _bound_entry(self, key: bytes, binding: str) -> _ApproverSession | None:
        """Look up a cookie pair with the approver lock held."""
        entry = self._approvers.get(key)
        if entry is not None and hmac.compare_digest(entry.binding_hash, _hash(binding)):
            return entry
        return None

    def pick(self, candidates: list[ApproverCookies]) -> ApproverCookies | None:
        """One approver value is passed on as it is; of several, the one whose entry this binding
        opens. Bindings are random per entry, so at most one matches, and a planted value never
        does. When none match, treat the request as having no approver cookie."""
        if len(candidates) == 1:
            return candidates[0]
        with self._lock:
            found = [pair for pair in candidates
                     if self._bound_entry(_hash(pair.session), pair.binding) is not None]
        return found[0] if len(found) == 1 else None

    def attach(self, cookies: ApproverCookies | None, grant_id: str,
               via: Literal["signin"], *, handoff: _Handoff | None = None) -> ApproverCookies:
        with self._lock:
            if handoff is not None and handoff.cookies is not None:
                # Either response can win when the refresh and Continue requests overlap.
                return handoff.cookies
            fresh = ApproverCookies(secrets.token_urlsafe(32), secrets.token_urlsafe(32))
            csrf_key = secrets.token_bytes(32)
            old = None
            if cookies is not None:
                key = _hash(cookies.session)
                old = self._bound_entry(key, cookies.binding)
                if old is not None:
                    del self._approvers[key]
            grants = dict(old.grants) if old is not None else {}
            grants[grant_id] = via
            if len(self._approvers) >= MAX_APPROVERS:
                stalest = min(self._approvers, key=lambda key: self._approvers[key].last_used)
                del self._approvers[stalest]
            entry = _ApproverSession(_hash(fresh.binding), csrf_key, grants, self._clock())
            if old is not None:
                # strikes travel with the grants: a new sign-in does not wash them away
                # (Sol re-check of 7fd4980)
                entry.strikes = deque(old.strikes)
            self._approvers[_hash(fresh.session)] = entry
            if handoff is not None:
                handoff.cookies = fresh
        # A drop can occur between proving the grant and publishing this entry.
        if not self._sessions.holds(grant_id):
            self.forget(grant_id)
        return fresh

    def _live_grants(self, key: bytes, binding: str) -> list[tuple[hosted.BooksConnection, str]]:
        with self._lock:
            entry = self._bound_entry(key, binding)
            if entry is None:
                return []
            entry.last_used = self._clock()
            grants = tuple(entry.grants)

        found = []
        for grant_id in grants:
            conn = self._sessions.peek(grant_id)   # looking is not using (NIT 3)
            if conn is None:
                self.forget(grant_id)
            else:
                found.append(conn)

        with self._lock:
            if self._approvers.get(key) is not entry:
                return []
            return [(conn, entry.grants[conn.grant_id]) for conn in found
                    if conn.grant_id in entry.grants]

    def connections(self, cookies: ApproverCookies) -> list:
        return [conn for conn, _ in self._live_grants(_hash(cookies.session), cookies.binding)]

    def find(self, cookies: ApproverCookies, plan_id: str) -> Optional[tuple]:
        key = _hash(cookies.session)
        for conn, via in self._live_grants(key, cookies.binding):
            plan = conn.plans.get(plan_id)
            if plan is not None:
                with self._lock:
                    entry = self._bound_entry(key, cookies.binding)
                    if entry is not None and conn.grant_id in entry.grants:
                        return conn, plan, via
        return None

    def csrf(self, cookies: ApproverCookies, plan_id: str, digest: str) -> str:
        with self._lock:
            entry = self._bound_entry(_hash(cookies.session), cookies.binding)
            if entry is None:
                return ""
            entry.last_used = self._clock()
            message = f"{len(plan_id)}:{plan_id}{digest}".encode()
            return hmac.digest(entry.csrf_key, message, "sha256").hex()

    def csrf_ok(self, cookies: ApproverCookies, plan_id: str, digest: str, token: str) -> bool:
        expected = self.csrf(cookies, plan_id, digest)
        return bool(expected) and hmac.compare_digest(expected.encode(), token.encode())

    def strike(self, cookies: ApproverCookies) -> bool:
        key = _hash(cookies.session)
        with self._lock:
            entry = self._bound_entry(key, cookies.binding)
            if entry is None:
                return False
            now = self._clock()
            entry.last_used = now
            while entry.strikes and entry.strikes[0] <= now - STRIKE_SECONDS:
                entry.strikes.popleft()
            entry.strikes.append(now)
            if len(entry.strikes) < STRIKES:
                return False
            del self._approvers[key]
            return True

    def forget(self, grant_id: str) -> None:
        with self._lock:
            for key, entry in list(self._approvers.items()):
                entry.grants.pop(grant_id, None)
                if not entry.grants:
                    del self._approvers[key]
            for key, pending in list(self._handoffs.items()):
                if pending.grant_id == grant_id:
                    del self._handoffs[key]

    def __len__(self) -> int:
        with self._lock:
            return len(self._approvers)


def attach_url(token: str, env) -> str:
    return f"{base_path(env)}{_ATTACH}?t={token}"


def add_attach_route(mcp_server, sessions: hosted.BooksSessions, approvers: Approvers, env) -> None:
    issuer_host = urlsplit(str(AnyHttpUrl(hosted._issuer(env)))).netloc
    allow_unforwarded = hosted._dev(env)

    def refused(request: Request) -> HTMLResponse:
        language = page_texts.language_from_header(request.headers.get("accept-language", ""))
        copy = page_texts.hosted_copy(language)
        parts = approval_page._page_start(language, copy["signin_title"], local=True,
                                          intro=copy["signin_link_expired"])
        return HTMLResponse("".join(parts) + approval_page._LOCAL_END, status_code=400,
                            headers=_HEADERS)

    @mcp_server.custom_route(_ATTACH, methods=["GET"])
    async def attach(request: Request) -> Response:
        token = request.query_params.get("t", "")
        # An invalid first attempt burns the token (plan Step 3; opus review of 45b, NIT 4).
        def burned():
            approvers.redeem(token, None)
            return refused(request)
        # Starlette adds HEAD to GET routes automatically.
        if request.method != "GET":
            approvers.redeem(token, None)
            return Response(status_code=405, headers={**_HEADERS, "Allow": "GET"})
        forwarded = request.headers.getlist("x-forwarded-host")
        if "authorization" in request.headers:
            return burned()
        if forwarded != [issuer_host] and not (allow_unforwarded and not forwarded):
            return burned()
        handoff = approvers.redeem(token, read_nonce_cookie(request.headers, env))
        if handoff is None:
            return refused(request)
        if not sessions.holds(handoff.grant_id):
            return refused(request)
        fresh = approvers.attach(read_approver_cookies(request.headers, env, approvers),
                                 handoff.grant_id, "signin", handoff=handoff)
        response = RedirectResponse(handoff.redirect, status_code=303, headers=_HEADERS)
        set_approver_cookies(response, fresh, env)
        # Let the nonce expire. Continue and refresh can deliver the same one-use code.
        return response


_APPROVE = "/approve"
_DECLINE_ALL = "decline-all"
_FORM_LIMIT = 4096


def file_page(file, language: str) -> str:
    title = page_texts.translated(language, "file.title")
    button = escape(page_texts.translated(language, "file.download"))
    parts = approval_page._page_start(language, title, local=True)
    parts.append(
        f'<section class="card"><p><bdi>{escape(file.name)}</bdi> ({file.kb} KB)</p>'
        f'<form method="post"><div class="buttons"><button class="primary" type="submit">'
        f'{button}</button></div></form></section></main></div></body></html>')
    return "".join(parts)


def add_file_route(mcp_server, links: hosted.FileLinks) -> None:
    headers = {**_HEADERS, "Content-Security-Policy": approval_page._LOCAL_CSP,
               "X-Content-Type-Options": "nosniff"}

    @mcp_server.custom_route("/file/{token}", methods=["GET", "POST"])
    async def download(request: Request) -> Response:
        item = links.get(request.path_params["token"])
        if item is None:
            language = page_texts.language_from_header(request.headers.get("accept-language"))
            message = "".join(f'<p lang={lang}>{escape(page_texts.translated(lang, "file.unavailable"))}</p>'
                              for lang in (("en", "et") if language in page_texts.TEXTS else (language,)))
            return HTMLResponse("<!doctype html><meta charset=utf-8><title>404</title>" + message,
                                status_code=404, headers=headers)
        file = item.file
        if request.method != "POST":
            return HTMLResponse(file_page(file, item.language), headers=headers)
        name = file.stored_name.rstrip(" .") or "file"
        fallback = re.sub(r"[^a-zA-Z0-9._ -]", "_", name)
        disposition = f'attachment; filename="{fallback}"; filename*=UTF-8\'\'{quote(name, safe="")}'
        content_type = "application/pdf" if file.data[:5] == b"%PDF-" else "application/octet-stream"
        usage.record_later("file_download", file_count=1, file_kb=file.kb)
        return Response(file.data, headers={**headers, "Content-Type": content_type,
                                            "Content-Disposition": disposition})


def _inbox_url(env) -> str:
    return str(AnyHttpUrl(hosted._issuer(env))).rstrip("/") + _APPROVE


def url(plan_id: str, env) -> str:
    return _inbox_url(env) + "/" + quote(plan_id, safe="")


def _timestamp(seconds: float) -> str:
    return datetime.fromtimestamp(seconds, timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def _valid_for(state, seconds, copy):
    minutes = math.ceil(seconds / 60)
    kind = "preview" if state == "pending" else "approval"
    return copy[kind + ("_one" if minutes == 1 else "_many")].format(minutes=minutes)


def _deadline(plan: approval.Plan) -> tuple[str, str]:
    expires = plan.preview_deadline
    if plan._approved_wall is None:
        return "hosted_preview_until", _timestamp(expires)
    expires = min(expires, plan._approved_wall + approval.APPROVAL_SECONDS)
    return "hosted_approval_until", _timestamp(expires)


def _write_refusal(conn, plan):
    if conn.plans.draining():
        exc = hosted.Draining()
        return {"error": exc.code, "why": str(exc)}
    refusal = conn.issue_refusal(fetch=False)
    if refusal:
        return refusal
    plan_cfg = conn.session.cfg.for_company(plan.envelope.company)
    registers = {erp.rest_register(path, plan_cfg.api_base) for _, path, _ in plan.envelope.writes}
    if plan.envelope.operation == "decide":
        registers.update(("ActVc", approval.plan_register(plan)))
    if "Attach2Vc" in registers:
        # A page pick still has a pending body here. The plan already names its target.
        registers.remove("Attach2Vc")
        registers.add(approval.plan_register(plan))
    for register in sorted(registers - {None}):
        refusal = control.register_refusal(register, write=True)
        if refusal:
            return refusal
    return None


def _blocked(stopped, copy):
    """The page's sentence for a refusal: the restart notice in the browser's language (Sol review
    of 14fbad6, SHOULD-FIX; the tool answer stays English), any other as its policy wrote it."""
    if not stopped:
        return None
    if stopped.get("error") == hosted.Draining.code:
        return copy["hosted_draining"]
    return stopped["why"]


async def _read_approval_form(request: Request, store, reservation):
    types = request.headers.getlist("content-type")
    multipart = approval_page.is_multipart(types)
    limit = approval_page.MULTIPART_LIMIT if multipart else _FORM_LIMIT
    lengths = request.headers.getlist("content-length")
    if lengths:
        if len(lengths) != 1 or not re.fullmatch(r"[0-9]+", lengths[0]):
            return 400, {}, {}
        length = lengths[0].lstrip("0")
        if len(length) > len(str(limit)) or (length and int(length) > limit):
            return 413, {}, {}
    if multipart:
        if not lengths or "transfer-encoding" in request.headers:
            return 400, {}, {}
        limit = int(length or "0")
        store.reserve_upload(reservation, limit)
    body = bytearray(limit) if multipart else bytearray()
    received = 0
    try:
        async for chunk in request.stream():
            if received + len(chunk) > limit:
                return 413, {}, {}
            body[received:received + len(chunk)] = chunk
            received += len(chunk)
        if multipart:
            if received != limit:
                return 400, {}, {}
            form, files = await run_in_threadpool(approval_page.read_multipart, types[0], body)
            if form.keys() - {"csrf", "digest", "ack"}:
                return 400, {}, {}
            return 200, form, files
        if (len(types) != 1 or types[0].split(";", 1)[0].strip().lower()
                != "application/x-www-form-urlencoded"):
            return 400, {}, {}
        pairs = parse_qsl(body.decode("utf-8"), keep_blank_values=True, strict_parsing=True,
                          errors="strict", max_num_fields=4)
    except (ValueError, ClientDisconnect):
        return 400, {}, {}
    form = dict(pairs)
    if len(pairs) == 4 and set(form) != {"csrf", "digest", "ack", "decision"}:
        return 400, {}, {}
    return (200, form, {}) if len(pairs) == len(form) else (400, {}, {})


class _AuthorityLost(Exception):
    pass


class _ApprovalEndpoint:
    """Let the approval handler reply to all methods with its own response headers."""

    def __init__(self, handle):
        self.handle = handle

    async def __call__(self, scope, receive, send):
        response = await self.handle(Request(scope, receive))
        await response(scope, receive, send)


def add_routes(mcp_server, sessions, approvers, env) -> None:
    if not hosted.writes_enabled(env):
        return
    from . import hosted_signin

    inbox = _inbox_url(env)
    parts = urlsplit(inbox)
    origin = f"{parts.scheme}://{parts.netloc}"
    allow_unforwarded = hosted._dev(env)
    decline_all_url = inbox + "/" + _DECLINE_ALL

    def pending(connections):
        return [(conn, plan) for conn in connections for plan in conn.plans.pending()]

    def queued(connections, copy, language, current=None):
        # Two plans with one target must not be two identical links (opus review of 45c, S2):
        # each entry names the operation and until when its preview is valid, and, when this
        # browser can approve for several connections or companies, whose user and company it is.
        several = len(connections) > 1
        entries = []
        for conn, plan in pending(connections):
            if plan.plan_id == current:
                continue
            key, until = _deadline(plan)
            # the plan id's tail separates two plans issued in the same second (Sol re-check)
            label = (f"{approval_page.plan_target(plan, language)} "
                     f"({approval_page.plan_action(plan, language)}, "
                     f"{copy[key].lower()} {until}, #{plan.plan_id[-6:]})")
            if several or len(conn.session.cfg.companies) > 1:
                label = (f"{copy['books_user']} {conn.user}, {copy['company'].lower()} "
                         f"{plan.envelope.company}: {label}")
            entries.append((label, url(plan.plan_id, env)))
        return entries

    def decline_all_form(cookies):
        return decline_all_url, approvers.csrf(cookies, _DECLINE_ALL, "")

    def show_plan(cookies, conn, plan, language, query_language, *, message=None, stopped=None,
                  status=200, expired_status=410):
        language = approval_page.plan_page_language(plan, query_language, language)
        copy = page_texts.hosted_copy(language)
        if isinstance(plan, approval.DonePlan):
            failed = (plan.outcome or {}).get("error") == "audit_unavailable"
            return HTMLResponse(approval_page.render_outcome(
                plan.outcome, plan.register, language, copy,
                message="hosted_audit_unavailable" if failed else None,
            ), status_code=status, headers=_HEADERS)
        elif isinstance(plan, approval.ClosedPlan):
            message = "hosted_approval_expired" if plan.status == "approval_expired" else plan.state
        if isinstance(plan, approval.ClosedPlan):
            return HTMLResponse(approval_page.render_message(message, language=language, copy=copy),
                                status_code=expired_status if plan.state == "expired" else status,
                                headers=_HEADERS)
        if plan.state == "done" and (plan.outcome or {}).get("error") == "audit_unavailable":
            message = "hosted_audit_unavailable"
        elif plan.state != "pending":
            message = "hosted_approved" if plan.state == "approved" else plan.state
        waiting = plan.state == "pending"
        age = int((time.time() - conn.signed_in_at) / 60)
        age_key = "signed_in_now" if age <= 0 else "signed_in_one" if age == 1 else "signed_in_many"
        who = [
            ("hosted_client", conn.client[:hosted.CLIENT_NAME_CHARS] or copy["hosted_client_unknown"]),
            ("hosted_signin_time", copy[age_key].format(minutes=age)),
        ]
        valid_for = ""
        if plan.state in ("pending", "approved"):
            valid_for = _valid_for(plan.state, conn.plans._seconds_left(plan), copy)
        headers = _HEADERS
        if waiting and not stopped and approval.page_slots(plan):
            headers = {**headers, "Content-Security-Policy": approval_page.picker_csp(
                headers["Content-Security-Policy"])}
        return HTMLResponse(approval_page.render_plan(
            plan, url(plan.plan_id, env), language=language, copy=copy, message=message,
            csrf=approvers.csrf(cookies, plan.plan_id, plan.envelope.digest()) if waiting else None,
            who=who, valid_for=valid_for, queued=queued(approvers.connections(cookies), copy, language, plan.plan_id),
            refresh=str(REFRESH_SECONDS) if plan.state in ("approved", "executing") else None,
            blocked=_blocked(stopped, copy), decline_all=decline_all_form(cookies) if waiting else None,
            hosted=True, query_language=query_language,
        ), status_code=status, headers=headers)

    async def handle(request: Request) -> Response:
        headers = request.headers
        query_language = page_texts.language_choice(request.query_params.get("lang"))
        language = query_language or hosted_signin._language(request)
        copy = page_texts.hosted_copy(language)

        def message(key, status, *, extra_headers=None, plan=None):
            rendered = approval_page.plan_page_language(plan, query_language, language)
            return HTMLResponse(approval_page.render_message(key, language=rendered),
                                status_code=status, headers={**_HEADERS, **(extra_headers or {})})

        def reconnect():
            return HTMLResponse(approval_page.render_open_where_connected(language, copy),
                                headers={**_HEADERS, "Content-Security-Policy": approval_page._LOCAL_CSP})

        if request.path_params.get("path", "") == _ATTACH.rsplit("/", 1)[1]:
            # Starlette gives a method other than GET/HEAD on the attach route to this catch-all.
            # The first attempt still burns the hand-off token (opus review of 45c, S1).
            approvers.redeem(request.query_params.get("t", ""), None)
            return message("error", 405, extra_headers={"Allow": "GET"})

        if "authorization" in headers:
            return message("error", 400)
        forwarded = headers.getlist("x-forwarded-host")
        if forwarded != [parts.netloc] and not (allow_unforwarded and not forwarded):
            return message("error", 400)
        cookies = read_approver_cookies(headers, env, approvers)

        path = request.path_params.get("path", "")
        plan_id, slash, action = path.partition("/")
        if path == _DECLINE_ALL:
            action, allowed = _DECLINE_ALL, "POST"
        elif not slash:
            allowed = "GET"
        elif plan_id and action in ("approve", "decline"):
            allowed = "POST"
        else:
            return message("gone", 404)
        if request.method != allowed:
            return message("error", 405, extra_headers={"Allow": allowed})

        def refused(status, key="error"):
            if cookies is not None:
                approvers.strike(cookies)
            return message(key, status)

        def answered(status, *, used_plan=None):
            # A state outcome (a double click, a click after a decline): no strike (45c review N1).
            if status == 409 and isinstance(used_plan, approval.Plan) and used_plan._decision:
                lang = approval_page.plan_page_language(used_plan, query_language, language)
                texts = dict(page_texts.hosted_copy(lang), title=page_texts.translated(lang, "approval.decision_title"),
                             already_used=approval_page.decision_status(used_plan, lang))
                return HTMLResponse(approval_page.render_message("already_used", language=lang, copy=texts),
                                    status_code=status, headers=_HEADERS)
            return message("already_used" if used_plan is not None else "error", status,
                           plan=used_plan)

        if allowed == "GET":
            if cookies is None:
                return reconnect()
            if not plan_id:
                connections = approvers.connections(cookies)
                if not connections:
                    return reconnect()
                waiting = queued(connections, copy, language)
                return HTMLResponse(approval_page.render_list(
                    waiting, language=language, copy=copy,
                    decline_all=decline_all_form(cookies) if waiting else None,
                ), headers=_HEADERS)
            found = approvers.find(cookies, plan_id)
            if found is None:
                return reconnect()
            conn, plan, _ = found
            if isinstance(plan, approval.ClosedPlan):
                return show_plan(cookies, conn, plan, language, query_language)
            # 45c review N6; in a worker thread: the control lock may wait on a file lock, and an
            # approved page asks again on every refresh (Sol re-check of 1c932f4)
            stopped = (await run_in_threadpool(_write_refusal, conn, plan)
                       if plan.state in ("pending", "approved") else None)
            latest = conn.plans.get(plan_id)
            if latest is None:
                return reconnect()
            if isinstance(latest, approval.ClosedPlan):
                return show_plan(cookies, conn, latest, language, query_language)
            plan = latest
            page = await run_in_threadpool(show_plan, cookies, conn, plan, language, query_language,
                                           stopped=stopped)
            # WHEN it was first drawn: the call's click phase starts there, not when its poller
            # next looks (Sol re-check of 186d2fc, finding 3). A refresh keeps the first time.
            # Stamped once the page exists, never before the policy check (Sol re-check of
            # eadb7c1, B2): a GET cancelled or failed before drawing starts no click phase.
            conn.opened.setdefault(plan_id, time.monotonic())
            return page

        if headers.getlist("origin") != [origin]:
            return refused(403)
        if headers.getlist("sec-fetch-site") not in ([], ["same-origin"]):
            return refused(403)
        upload = None
        if approval_page.is_multipart(headers.getlist("content-type")):
            if action != "approve":
                return refused(400)
            if cookies is None:
                return refused(403)
            upload = approvers.find(cookies, plan_id)
            if upload is None:
                return refused(403, "attachments_ended")
            conn, plan, _ = upload
            if isinstance(plan, approval.ClosedPlan):
                return show_plan(cookies, conn, plan, language, query_language,
                                 status=409, expired_status=409)
            if plan.state in ("approved", "executing"):
                return answered(403, used_plan=plan)
            if plan.state != "pending" or not approval.page_slots(plan):
                return refused(400)
        with approval.UploadReservation() as reservation:
            try:
                status, form, files = await _read_approval_form(
                    request, upload[0].plans if upload else None, reservation)
            except approval.AttachmentsBusy as exc:
                return message(exc.message, 503, plan=upload[1])
            if status != 200:
                return refused(status)
            if cookies is None:
                return refused(403)
            return await run_in_threadpool(submit, cookies, plan_id, action, form, files,
                                           reservation, language, query_language, refused,
                                           answered, message)

    def submit(cookies, plan_id, action, form, files, reservation, language, query_language,
               refused, answered, message):
        token = form.get("csrf", "")
        if action == _DECLINE_ALL:
            connections = approvers.connections(cookies)
            if not connections or not approvers.csrf_ok(cookies, _DECLINE_ALL, "", token):
                return refused(403)
            # The token is bound to the browser, not to the list it was drawn with: a stale page
            # also declines plans issued after it. Accepted: a decline never writes (45c review N3).
            for conn, plan in pending(connections):
                with sessions.hold_connection(conn) as live:
                    latest = conn.plans.get(plan.plan_id) if live else None
                    if latest is None or latest.state != "pending":
                        continue
                    try:
                        conn.plans.decline(plan.plan_id)
                    except approval.ApprovalError:
                        continue
                usage.hosted_plan("declined")
            return RedirectResponse(inbox, status_code=303, headers=_HEADERS)

        found = approvers.find(cookies, plan_id)
        if found is None:
            return refused(404, "attachments_ended" if files else "gone")
        conn, plan, via = found
        if isinstance(plan, approval.ClosedPlan):
            # The old form proves its own digest via CSRF; the plan no longer has one.
            if not approvers.csrf_ok(cookies, plan_id, form.get("digest", ""), token):
                return refused(403)
            return show_plan(cookies, conn, plan, language, query_language, status=409)
        digest = plan.envelope.digest()
        if not approvers.csrf_ok(cookies, plan_id, digest, token):
            return refused(403)
        if not hmac.compare_digest(digest.encode(), form.get("digest", "").encode()):
            return refused(400)
        location = url(plan_id, env) + approval_page.language_query(query_language)

        def chat_approved(current):
            return (action == "approve" and isinstance(current, approval.Plan)
                    and current.state in ("approved", "executing") and current._via == "chat"
                    and not current.payload.get("attach") and current.envelope.digest() == digest)

        if chat_approved(plan):
            return RedirectResponse(location, status_code=303, headers=_HEADERS)
        if plan.state != "pending":
            return answered(409, used_plan=plan if action == "approve" else None)

        acknowledged = form.get("ack") == "1"
        if action == "approve" and (plan.envelope.needs_ack or "ack" in form) and not acknowledged:
            return show_plan(cookies, conn, plan, language, query_language, status=400,
                             message="ack_required" + approval_page._ack_kind(plan.envelope))

        @contextmanager
        def guard():
            # Only the final authority and policy checks and the store swap share this lock.
            with sessions.hold_connection(conn) as live:
                if not live:
                    raise _AuthorityLost(404)
                if not approvers.csrf_ok(cookies, plan_id, digest, token):
                    raise _AuthorityLost(403)
                latest = conn.plans.get(plan_id)
                if latest is None:
                    raise _AuthorityLost(404)
                if latest.state != "pending":
                    raise approval.ApprovalError()
                if action == "approve":
                    stopped = _write_refusal(conn, latest)
                    if stopped is not None:
                        raise hosted.PlanRefused(stopped)
                yield

        try:
            if action == "approve":
                if not conn.plans.draining():
                    control.may_write(hosted=True)
                conn.plans.approve(plan_id, digest, acknowledged, via=via, files=files,
                                   reservation=reservation, guard=guard, decision=form.get("decision"))
                transition = "approved"
            else:
                with guard():
                    conn.plans.decline(plan_id)
                transition = "declined"
        except _AuthorityLost as exc:
            if exc.args[0] == 403:
                return refused(403)
            return refused(404, "attachments_ended" if files else "gone")
        except approval.AttachmentError as exc:
            status = 503 if isinstance(exc, approval.AttachmentsBusy) else 400
            return message(exc.message, status, plan=plan)
        except approval.ApprovalError as exc:
            latest = conn.plans.get(plan_id)
            if latest is None:
                return refused(404, "gone")
            if chat_approved(latest):
                return RedirectResponse(location, status_code=303, headers=_HEADERS)
            if isinstance(exc, hosted.Draining):
                stopped = {"error": exc.code, "why": str(exc)}
            elif isinstance(exc, hosted.PlanRefused):
                stopped = exc.refusal
            elif isinstance(latest, approval.ClosedPlan):
                stopped = None
            else:
                return answered(409, used_plan=latest if action == "approve"
                                and latest.state != "pending" else None)
            return show_plan(cookies, conn, latest, language, query_language, status=409,
                             stopped=stopped)
        usage.hosted_plan(transition)
        return RedirectResponse(location, status_code=303, headers=_HEADERS)

    endpoint = _ApprovalEndpoint(handle)
    # The exact attach endpoint takes precedence over this route.
    mcp_server._custom_starlette_routes.extend([
        Route(_APPROVE, endpoint), Route(_APPROVE + "/{path:path}", endpoint),
    ])
