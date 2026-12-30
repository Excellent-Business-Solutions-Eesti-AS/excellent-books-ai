"""Browser-bound MyStandard sign-in for hosted OAuth."""
from __future__ import annotations

import asyncio
import hmac
import logging
import re
import secrets
from base64 import b64encode
from collections import deque
from contextlib import ExitStack
from dataclasses import dataclass, field, replace
from hashlib import sha256
from html import escape
from math import ceil
from threading import Event, Lock
from time import monotonic
from urllib.parse import parse_qsl, urlsplit

from pydantic import AnyHttpUrl
from mcp.server.auth.handlers.authorize import AuthorizationHandler
from starlette.concurrency import run_in_threadpool
from starlette.requests import ClientDisconnect, Request
from starlette.responses import HTMLResponse, JSONResponse, RedirectResponse, Response

from . import approval_page, auth, config, consent, control, erp, hosted, hosted_approve
from . import hosted_store, page_texts, privacy, settings_page, standardid

AUTHORIZE_PER_ADDRESS = 60
AUTHORIZE_WINDOW = 600
HOST_FAILURES = 100
LOGIN_SUCCESSES = 100
MAX_COMPANY_ROWS = 20
_FAILURE_WINDOW = 15 * 60
_SUCCESS_WINDOW = 60 * 60
_COOKIE = "ebmcp_signin"
_BODY_LIMIT = 16 * 1024
_ROUTE = "/auth/books"
_SIGNOUT_ROUTE = "/signout"
_TOKEN = re.compile(r"[A-Za-z0-9_-]{43}")
_STATE = re.compile(r"[A-Za-z0-9_-]{1,256}")
_COMPANY_FIELDS = ("company_number", "company_name")
_SINGLE_FIELDS = {"state", "csrf", "language", "server", "gdpr", "hr", "writes", "approve_in_chat"}
_HEADERS = {"Cache-Control": "no-store", "X-Frame-Options": "DENY",
            "Referrer-Policy": approval_page._REFERRER_POLICY}
_STYLE = settings_page._EXTRA_STYLE + """
.signin .tick input {min-height:44px; line-height:inherit; margin:-.6rem 0 0;
                     margin-block-start:calc((1lh - 44px) / 2)}
.signin .consent .tick {min-height:0}
.signin .changes .write-option {margin:0}
.signin .changes .tick {margin-top:0}
.signin .changes #chat-approval {margin-top:1rem}
.signin .changes #chat-approval-help {margin:.3rem 0 0; color:var(--muted); font-size:.98rem}
.signin .changes > p:not([class]) {margin:1rem 0 0; color:var(--muted); font-size:.98rem}
.signin .scrolltext ol {margin:.6rem 0 0; padding-inline-start:1.4rem}
@media (max-width:30rem) {
  .signin .scrolltext {max-height:min(12rem, 38vh); overflow:auto}
  .top {padding:.5rem 0}
  .hero {padding:.75rem 1rem}
  .hero h1 {font-size:1.55rem}
  .hero p {font-size:1rem; line-height:1.35}
  .status[role=alert] {margin:.65rem 0; padding:.55rem .75rem; line-height:1.35}
  .card.signin {padding:.75rem .8rem; margin:.65rem 0}
  .signin .field,.signin .companies {margin-bottom:.65rem}
  .signin .hint {line-height:1.35}
  .signin .tip {padding:.35rem .6rem}
  .signin .company-head {line-height:1.2}
  .signin #company-rows {max-height:8rem; overflow:auto; padding:4px; margin-inline:-4px}
  .signin .company-row:last-child {margin-bottom:0}
  .signin .consent {padding:.4rem .55rem; margin:.6rem 0}
  .signin .tick {gap:.55rem; line-height:1.35}
  .signin .consent .tick {margin:.9rem 0 .35rem}
  .signin .changes .write-option .tick {margin-top:.35rem}
  .signin #chat-approval-help,.signin .changes > p:not([class]) {
    font-size:.98rem; line-height:1.4; margin:.35rem 0 .65rem
  }
  .signin #chat-approval-help {max-height:5.5rem; overflow:auto}
}
"""
_RESULT_STYLE = """
a.signin-continue {display:inline-flex; align-items:center; justify-content:center;
                   min-height:44px; min-width:44px; padding:.6rem 1.4rem; border-radius:8px;
                   font-weight:700; color:#fff; background:var(--dk); text-decoration:none}
a.signin-continue:hover {background:var(--rx)}
"""
_CHAT_SCRIPT = (
    "(()=>{"
    "const writes=document.querySelector('.signin input[name=writes]');"
    "const option=document.getElementById('chat-approval');"
    "const chat=option.querySelector('input[name=approve_in_chat]');"
    "function update(){option.hidden=chat.disabled=!writes.checked;"
    "if(!writes.checked){chat.checked=false;}}"
    "writes.addEventListener('change',update);update();"
    "})();"
)
_CHAT_SCRIPT_HASH = b64encode(sha256(_CHAT_SCRIPT.encode("utf-8")).digest()).decode("ascii")
_LOGGER = logging.getLogger(__name__)

_BudgetKey = tuple[str, str]
_Attempt = tuple[_BudgetKey, _BudgetKey]


@dataclass
class _Bucket:
    completed: deque[float] = field(default_factory=deque)
    active: int = 0

    def expire(self, cutoff: float) -> None:
        while self.completed and self.completed[0] <= cutoff:
            self.completed.popleft()


class _LoginLimit:
    """Sliding per-host failure and per-address success budgets."""

    def __init__(self) -> None:
        self._lock = Lock()
        self._buckets: dict[_BudgetKey, _Bucket] = {}
        self._prune_at = 0.0

    @staticmethod
    def _window(key: _BudgetKey) -> int:
        return _SUCCESS_WINDOW if key[0] == "address" else _FAILURE_WINDOW

    def begin(self, address: str, host: str) -> _Attempt | int:
        keys = (("host", host), ("address", hosted._rate_key(address)))
        with self._lock:
            now = monotonic()
            if now >= self._prune_at:
                for key, bucket in list(self._buckets.items()):
                    bucket.expire(now - self._window(key))
                    if not bucket.active and not bucket.completed:
                        del self._buckets[key]
                self._prune_at = now + 60
            retry = 0
            for key, limit in zip(keys, (HOST_FAILURES, LOGIN_SUCCESSES)):
                bucket = self._buckets.get(key)
                if bucket is None:
                    continue
                cutoff = now - self._window(key)
                bucket.expire(cutoff)
                if len(bucket.completed) >= limit:
                    retry = max(retry, ceil(bucket.completed[-limit] - cutoff))
                elif key == keys[-1] and len(bucket.completed) + bucket.active >= limit:
                    retry = max(retry, 1)
            if retry:
                return retry
            if len(self._buckets) + sum(key not in self._buckets for key in keys) > hosted._MAX_TRACKED:
                return 60
            for key in keys:
                self._buckets.setdefault(key, _Bucket()).active += 1
            return keys

    def finish(self, keys: _Attempt, outcome: bool | None) -> None:
        with self._lock:
            now = monotonic()
            for key in keys:
                bucket = self._buckets[key]
                bucket.active -= 1
                if outcome is not None and (key == keys[-1]) == outcome:
                    bucket.completed.append(now)
                if not bucket.active and not bucket.completed:
                    del self._buckets[key]


def _language(request: Request) -> str:
    return page_texts.language_from_header(request.headers.get("accept-language", ""))


@dataclass(frozen=True)
class _Form:
    state: str = field(repr=False)
    csrf: str = field(repr=False)
    server: str = ""
    rows: tuple = (("1", ""),)
    gdpr: bool = False
    writes: bool = False
    approve_in_chat: bool = False
    client_name: str = ""
    gemini: bool = False


def _render(path: str, headers: dict[str, str], language: str, form: _Form | None = None,
            message: str = "", status: int = 200, retry: int = 0, writing: bool = False,
            failed_company: str | None = None) -> HTMLResponse:
    copy = page_texts.hosted_copy(language)
    shared = page_texts.signin_copy(language)
    intro = ""
    if form is not None:
        if form.gemini:
            policy = headers["Content-Security-Policy"].replace(
                "form-action 'self'", f"form-action 'self' {auth.GEMINI_ORIGIN}")
            headers = {**headers, "Content-Security-Policy": policy}
        intro = copy["signin_intro"] + " " + copy["signin_client"].format(
            client=form.client_name or copy["signin_client_unnamed"])
    # A retry form on the callback URL must also withhold that URL on same-origin requests.
    html = approval_page._page_start(
        language, copy["signin_title"], form_referrer=True,
        referrer_policy=headers.get("Referrer-Policy", _HEADERS["Referrer-Policy"]),
        extra_style=_STYLE, local=True, intro=intro,
    )
    if message:
        text = copy[message]
        if message == "signin_company_invalid":
            text = shared["company_invalid"]
        if failed_company is not None:
            text = text.format(company=failed_company)
        html.append(f'<p id="msg" role="alert" tabindex="-1" class="status">{escape(text)}</p>')
    if form is not None:
        company_copy = {**shared,
                        "company_hint": copy["signin_company_hint"],
                        "company_add": copy["signin_company_add"],
                        "company_remove": copy["signin_company_remove"]}
        gdpr_text = privacy.hosted_gdpr_text(language)
        english = gdpr_text == privacy.gdpr_text("hosted")
        gdpr_lang = ' lang="en"' if english and language != "en" else ""
        gdpr_checked = " checked" if form.gdpr else ""
        gdpr_label = escape(copy["signin_personal_data"])
        html.extend([
            f'<form class="card signin" method="post" action="{escape(path)}">',
            f'<input type="hidden" name="state" value="{escape(form.state)}">',
            f'<input type="hidden" name="csrf" value="{escape(form.csrf)}">',
            f'<input type="hidden" name="language" value="{escape(language)}">',
            f'<p class="field"><label for="server">{escape(copy["signin_address"])}</label>'
            f'<input type="text" id="server" name="server" value="{escape(form.server)}" required '
            'autocapitalize="off" spellcheck="false" inputmode="url" autocomplete="url" '
            'aria-describedby="server-hint">'
            f'<span class="hint" id="server-hint">{escape(copy["signin_address_hint"])}</span></p>',
            settings_page._company_fields(form.rows, company_copy,
                                          ("company",) if message in (
                                              "signin_company_invalid", "signin_company_named") else (),
                                          failed_company, max_rows=MAX_COMPANY_ROWS),
            f'<fieldset class="consent"><legend>{gdpr_label}</legend>',
            f'<span class="hint">{escape(copy["signin_gdpr_scroll"])}</span>',
            f'<div class="scrolltext" tabindex="0" role="region" aria-label="{gdpr_label}"{gdpr_lang}>',
            privacy.agreement_html(gdpr_text, level=2),
            '</div>',
            f'<label class="tick"><input type="checkbox" name="gdpr" required{gdpr_checked}> '
            f'{escape(copy["signin_gdpr_tick"])}</label></fieldset>',
        ])
        if writing:
            writes_checked = " checked" if form.writes else ""
            chat_checked = " checked" if form.approve_in_chat else ""
            chat_label = escape(copy["signin_chat_tick"])
            html.append(f'<fieldset class="consent changes"><legend>'
                        f'{escape(copy["signin_changes"])}</legend>'
                        f'<p class="write-option"><label class="tick">'
                        f'<input type="checkbox" name="writes"{writes_checked} '
                        f'aria-describedby="writes-help"> {escape(copy["signin_writes_tick"])}</label>'
                        # Share the Connect page's write-switch help (claims.ONE_SWITCH).
                        f'<span class="hint" id="writes-help">'
                        f'{escape(shared["writes_help"])}</span></p>'
                        '<div id="chat-approval"><label class="tick">'
                        '<input type="checkbox" name="approve_in_chat" value="yes" '
                        f'aria-describedby="chat-approval-help"{chat_checked}> '
                        f'{chat_label}</label>'
                        '<div id="chat-approval-help" tabindex="0" role="region" '
                        f'aria-label="{chat_label}">{escape(copy["signin_chat_help"])}</div></div>')
            notice = page_texts.hosted_text("hosted_audit_notice", language)
            fallback = language in page_texts.TRANSLATIONS and notice == page_texts.hosted_text("hosted_audit_notice")
            marked = ' lang="en"' if fallback else ""
            html.append(f'<p{marked}>{escape(notice)}</p></fieldset>')
        html.append(f'<button class="primary" type="submit">{escape(copy["signin_submit"])}</button>')
        html.append(f'<p class="hint">{escape(copy["signin_stay"])}</p></form>'
                    f'<script>{settings_page.SCRIPT}</script>')
        if writing:
            html.append(f'<script>{_CHAT_SCRIPT}</script>')
    if retry:
        headers = {**headers, "Retry-After": str(retry)}
    return HTMLResponse("".join(html) + approval_page._LOCAL_END, status_code=status, headers=headers)


def _done(language, companies, target, signout, headers):
    copy = page_texts.hosted_copy(language)
    parts = approval_page._page_start(language, copy["signin_done_title"],
                                     refresh=f"2;url={target}", extra_style=_RESULT_STYLE, local=True)
    names = ", ".join(approval_page.company_display_name(company, copy["company"])
                      for company in companies)
    parts.extend([f'<p>{escape(copy["signin_done_companies"].format(companies=names))}</p>',
                  f'<p>{escape(copy["signin_done_back"])}</p>',
                  f'<p><a href="{escape(target)}" class="signin-continue">'
                  f'{escape(copy["signin_done_continue"])}</a></p>',
                  f'<p><a href="{escape(signout)}">{escape(copy["signin_done_signout"])}</a></p>'])
    return HTMLResponse("".join(parts) + approval_page._LOCAL_END,
                        headers={**headers, "Referrer-Policy": "no-referrer"})


async def _read_form(request: Request) -> dict[str, str | list[str]] | None:
    content_type = request.headers.get("content-type", "").split(";", 1)[0].strip().lower()
    if content_type != "application/x-www-form-urlencoded":
        return None
    body = bytearray()
    try:
        async for chunk in request.stream():
            if len(body) + len(chunk) > _BODY_LIMIT:
                return None
            body.extend(chunk)
        pairs = parse_qsl(body.decode("utf-8"), keep_blank_values=True, errors="strict",
                          max_num_fields=len(_SINGLE_FIELDS) + MAX_COMPANY_ROWS * 2)
    except (ValueError, ClientDisconnect):
        return None
    form = {name: [] for name in _COMPANY_FIELDS}
    for name, value in pairs:
        if name in _COMPANY_FIELDS:
            form[name].append(value)
            if len(form[name]) > MAX_COMPANY_ROWS:
                return None
        elif name in _SINGLE_FIELDS and name not in form:
            form[name] = value
        else:
            return None
    return form


class _BrowserForms:
    def __init__(self) -> None:
        self.signing_key = secrets.token_bytes(32)
        self.limit = _LoginLimit()

    def csrf(self, binding: str) -> str:
        return hmac.digest(self.signing_key, binding.encode(), "sha256").hex()


async def check_form(request: Request, env) -> Response | None:
    """Validate the form origin, browser cookie and CSRF before parking the login."""
    forms = request.state.books_forms
    issuer = urlsplit(str(AnyHttpUrl(hosted._issuer(env))))
    origin = f"{issuer.scheme}://{issuer.netloc}"

    def invalid(status=400):
        return _render(hosted_approve.base_path(env) + _ROUTE, request.state.signin_headers,
                       _language(request), message="signin_invalid", status=status)

    if request.headers.getlist("origin") != [origin]:
        return invalid(403)
    data = await _read_form(request)
    if data is None:
        return invalid()
    state = data.get("state", "")
    browser = request.cookies.get(signin_cookie_name(env), "")
    writing = hosted.writes_enabled(env)
    nonce = hosted_approve.read_nonce_cookie(request.headers, env) if writing else None
    if not _STATE.fullmatch(state) or (writing and nonce is None):
        return invalid()
    expected = forms.csrf(f"{state}.{browser}")
    if (not _TOKEN.fullmatch(browser)
            or not hmac.compare_digest(data.get("csrf", "").encode(), expected.encode())):
        return invalid()
    request.state.books_form = data
    request.state.books_nonce = nonce
    return None


def signin_cookie_name(env) -> str:
    if not hosted_approve.base_path(env) and not hosted_approve._loopback_http(env):
        return "__Host-" + _COOKIE
    return _COOKIE


def _set_browser_cookie(response: Response, browser: str, env) -> None:
    response.set_cookie(signin_cookie_name(env), browser, max_age=auth._PENDING_TTL,
                        path=hosted_approve.base_path(env) + "/",
                        secure=not hosted_approve._loopback_http(env),
                        httponly=True, samesite="lax")


def authorization_handler(provider, env):
    handler = AuthorizationHandler(provider)
    signin_url = provider.cfg.issuer_url + _ROUTE + "?"
    # Per address only (Kaupo 2026-12-21): ChatGPT shares one client_id across its users, so a
    # per-client quota would let a stranger lock them all out. The size caps and the pending-row
    # cap bound the disk on their own.
    by_address = hosted._RegistrationLimit(AUTHORIZE_PER_ADDRESS, AUTHORIZE_WINDOW)

    async def authorize(request: Request) -> Response:
        retry_after = by_address.retry_after(request.client.host if request.client else "")
        if retry_after:
            return JSONResponse({"error": "too_many_requests"}, status_code=429,
                                headers={"Retry-After": str(retry_after)})
        params = request.query_params if request.method == "GET" else await request.form()
        state = params.get("state")
        if isinstance(state, str) and len(state) > auth.MAX_STATE:
            # Refused here: the SDK's error redirect would copy the state into the Location header.
            return JSONResponse({"error": "invalid_request",
                                 "error_description": "The state exceeds %d characters."
                                 % auth.MAX_STATE}, status_code=400)

        browser = request.cookies.get(signin_cookie_name(env), "")
        if not _TOKEN.fullmatch(browser):
            browser = secrets.token_urlsafe(32)
        token = auth._books_signin_browser.set(browser)
        try:
            response = await handler.handle(request)
        finally:
            auth._books_signin_browser.reset(token)
        if response.headers.get("location", "").startswith(signin_url):
            _set_browser_cookie(response, browser, env)
        return response

    return authorize


def _company_in_address(raw: str) -> str:
    """The company code at the end of a pasted Books address, or an empty string."""
    try:
        # Read as config.clean_server_url reads it: trimmed, trailing slashes ignored (Sol review).
        path = urlsplit(raw.strip()).path.rstrip("/")
        found = config._API_COMPANY_PATH.search(path)
        return config._decode_company_code(found[1]) if found else ""
    except ValueError:
        return ""


def _origin_without_invalid_company(raw: str, env) -> str:
    """Return the checked origin only if removing a bad company code fixes the address."""
    try:
        path = urlsplit(raw.strip()).path.rstrip("/")
    except ValueError:
        return ""
    found = config._API_COMPANY_PATH.search(path)
    if not found:
        return ""
    try:
        config._decode_company_code(found[1])
    except ValueError:
        try:
            return hosted.check_destination(raw.strip().rstrip("/").removesuffix(found[0]), env)
        except hosted.NotAllowed:
            return ""
    return ""


def _untouched(rows) -> bool:
    """True while the company rows are the form's own default: company 1, no name."""
    typed = [((number or "").strip(), (name or "").strip()) for number, name in rows]
    # A browser without JavaScript posts the blank spare row too (Sol review).
    return [row for row in typed if row != ("", "")] == [("1", "")]


def _sign_in_companies(sessions, origin, companies, keeper, available, publish):
    cfg = config.Config(config.compose_api_base(origin, companies[0].number),
                        erp.MYSTANDARD_USER, "", gdpr_consent=True, companies=companies)
    session = None
    refused = []
    rest_off = False
    with erp.one_connection(), ExitStack() as opened:       # a login for each company, and nothing is written here
        for company in companies:
            timeout = available()
            try:
                if session is None:
                    session, slot = opened.enter_context(sessions.sign_in(
                        cfg.for_company(company.number), keeper, timeout))
                else:
                    other = session.for_company(company.number)
                    normal_timeout, other.timeout = other.timeout, timeout
                    try:
                        other.login(initial=True)
                    finally:
                        other.timeout = normal_timeout
            except erp.ConnectorBlocked:
                raise           # the whole server, not one company
            except erp.RestApiNotAllowed:
                # Access groups are per company: name it like any company that did not open,
                # and try the others (review of acf6dc34).
                rest_off = True
                refused.append(company.number)
            except (erp.SignInAgain, erp.CompanyAccessError):
                refused.append(company.number)
        available()
        if session is None:
            return ("signin_rest_api_refused" if rest_off else "signin_mystandard_refused"), None
        if refused:
            return "signin_company_named", refused[0]
        return publish(session, slot), None


def add_routes(mcp_server, provider: auth.HostedProvider, sessions: hosted.BooksSessions, env,
               approvers: hosted_approve.Approvers | None = None) -> None:
    """Register the browser routes before FastMCP builds the Starlette app."""
    prefix = hosted_approve.base_path(env)
    action = prefix + _ROUTE
    signout_action = prefix + _SIGNOUT_ROUTE
    issuer = str(AnyHttpUrl(hosted._issuer(env))).rstrip("/")
    client = standardid.client_from_env(env, issuer)
    sid_url = urlsplit(client.auth_url)
    origins = (hosted.redirect_origins(env) | set(auth.LOOPBACK_FORM_SOURCES)
               | {f"{sid_url.scheme}://{sid_url.netloc}"})
    form_action = " ".join(("form-action 'self'", *sorted(origins)))
    writing = hosted.writes_enabled(env)
    csp = settings_page.CSP.replace("form-action 'self'", form_action)
    if writing:
        csp = csp.replace("script-src ", f"script-src 'sha256-{_CHAT_SCRIPT_HASH}' ")
    headers = {**_HEADERS, "Content-Security-Policy": csp}
    callback_headers = {**headers, "Referrer-Policy": "origin"}
    forms = _BrowserForms()
    cookie_name = signin_cookie_name(env)
    if writing and approvers is None:
        raise ValueError("Hosted writing needs an approver session store.")
    in_flight: set[str] = set()

    def page(language, form=None, message="", status=200):
        return _render(action, headers, language, form, message, status, writing=writing)

    def invalid(language, *, callback=False):
        return _render(action, callback_headers if callback else headers, language,
                       message="signin_invalid", status=400)

    def unavailable(language, *, callback=False):
        _LOGGER.warning("Hosted sign-in could not complete.")
        return _render(action, callback_headers if callback else headers, language,
                       message="signin_unavailable", status=503)

    @mcp_server.custom_route(_SIGNOUT_ROUTE, methods=["GET"])
    async def signout(request: Request) -> Response:
        language = _language(request)
        copy = page_texts.hosted_copy(language)
        parts = approval_page._page_start(language, copy["signout_title"], local=True,
                                         intro=copy["signout_help"])
        return HTMLResponse("".join(parts) + approval_page._LOCAL_END, headers=headers)

    @mcp_server.custom_route(_ROUTE, methods=["GET"])
    async def get(request: Request) -> Response:
        language = _language(request)
        state = request.query_params.get("state", "")
        browser = request.cookies.get(cookie_name, "")
        try:
            if (not _STATE.fullmatch(state) or not _TOKEN.fullmatch(browser)
                    or not await run_in_threadpool(provider.has_pending_books_login, state, browser)):
                return invalid(language)
            csrf = forms.csrf(f"{state}.{browser}")
            name, gemini = await run_in_threadpool(provider.books_client, state)
            response = page(language, _Form(state, csrf, client_name=name, gemini=gemini))
            if writing:
                response.headers.append("set-cookie", hosted_approve.set_nonce_cookie(
                    secrets.token_urlsafe(32), env))
            return response
        except Exception:
            return unavailable(language)

    @mcp_server.custom_route(_ROUTE, methods=["POST"])
    async def post(request: Request) -> Response:
        language = _language(request)
        request.state.books_forms = forms
        request.state.signin_headers = headers
        try:
            if refusal := await check_form(request, env):
                return refusal
            data = request.state.books_form
            if data.get("language") in page_texts.LANGUAGES:
                language = data["language"]
            state = data["state"]
            if state in in_flight:
                return page(language, message="signin_in_progress", status=409)
            browser = request.cookies[cookie_name]
            if not await run_in_threadpool(provider.has_pending_books_login, state, browser):
                return invalid(language)
            writes = writing and data.get("writes") == "on"
            name, gemini = await run_in_threadpool(provider.books_client, state)
            form = _Form(state, data["csrf"], data.get("server", ""),
                         tuple(settings_page._posted_company_rows(data)), data.get("gdpr") == "on",
                         writes=writes,
                         approve_in_chat=writes and data.get("approve_in_chat") == "yes",
                         client_name=name, gemini=gemini)
            try:
                origin = hosted.check_destination(form.server, env)
            except hosted.NotAllowed:
                if any(char in form.server for char in "@?#"):
                    # An address with a login, a query or a fragment is never drawn back: it may
                    # hold a password or a token (as the local page does; Astra 2026-11-28, B3).
                    form = replace(form, server="")
                elif origin := _origin_without_invalid_company(form.server, env):
                    return page(language, replace(form, server=origin), "signin_company_invalid", 400)
                return page(language, form, "signin_address_refused", 400)
            # Only the checked origin goes on: the pasted text may carry a private path (B3).
            named = _company_in_address(form.server)
            form = replace(form, server=origin)
            if named and named != "1" and _untouched(form.rows):
                # The address was copied with its company ("/api/MED") and the form still shows the
                # default 1: show the address's company and let the person sign in with it (B1).
                return page(language, replace(form, rows=((named, ""),)),
                            "signin_company_from_address", 400)
            if not form.gdpr:
                return page(language, form, "signin_gdpr_required", 400)
            try:
                companies = settings_page._parse_company_rows(form.rows)
                if not companies:
                    raise config.ConfigError(config.BAD_COMPANY)
            except ValueError:
                return page(language, form, "signin_company_invalid", 400)
            sid_state = secrets.token_urlsafe(32)
            nonce = request.state.books_nonce
            gdpr_hash, hr_hash = consent.hosted_hashes(language)
            parked = {"browser_hash": sha256(browser.encode()).hexdigest(),
                      "nonce_hash": sha256(nonce.encode()).hexdigest() if nonce else None,
                      "server": form.server,
                      "companies": [[company.number, company.name] for company in companies],
                      "gdpr": form.gdpr, "hr": False, "writes": form.writes,
                      "approve_in_chat": form.approve_in_chat, "language": language,
                      "gdpr_hash": gdpr_hash, "hr_hash": hr_hash}
            if not await run_in_threadpool(provider.park_signin, state, sid_state, parked):
                return invalid(language)
            response = RedirectResponse(standardid.authorize_url(client, sid_state), 303, headers)
            _set_browser_cookie(response, browser, env)
            if nonce is not None:
                # The form and the StandardID round trip each have a pending-login window.
                response.headers.append("set-cookie", hosted_approve.set_nonce_cookie(nonce, env))
            return response
        except Exception:
            return unavailable(language)
    async def finish(request, language, browser, parked):
        state = parked["state"]
        consent_language = parked.get("language", "en")
        companies = tuple(config.Company(*row) for row in parked["companies"])
        name, gemini = await run_in_threadpool(provider.books_client, state)
        form = _Form(state, forms.csrf(f"{state}.{browser}"), parked["server"],
                     tuple((company.number, company.name) for company in companies),
                     parked["gdpr"], writes=parked["writes"],
                     approve_in_chat=parked.get("approve_in_chat", False), client_name=name, gemini=gemini)

        def retry(message, status, *, after=0, failed=None):
            return _render(action, callback_headers, consent_language, form, message, status, after,
                           writing, failed_company=failed)

        query = request.query_params
        codes = query.getlist("code")
        if "error" in query or len(codes) != 1 or not codes[0]:
            return retry("signin_mystandard_cancelled", 400)
        gdpr_hash, hr_hash = consent.hosted_hashes(consent_language)
        if parked.get("gdpr_hash") != gdpr_hash:
            return invalid(language, callback=True)
        try:
            origin = hosted.check_destination(form.server, env)
        except hosted.NotAllowed:
            return retry("signin_address_refused", 400)
        address = request.client.host if request.client else ""
        attempt = forms.limit.begin(address, urlsplit(origin).netloc)
        if isinstance(attempt, int):
            return retry("signin_limited", 429, after=attempt)

        in_flight.add(state)
        keeper = None
        published = None
        outcome = None
        finished = False
        gate_started = False
        cancelled = Event()

        def on_rotate(token):
            if published is not None:
                hosted._save_rotation(provider.store, published, token)

        def settle():
            nonlocal finished
            finished = True
            in_flight.discard(state)
            forms.limit.finish(attempt, outcome)
            if keeper is not None and published is None:
                keeper.end()
            elif published is not None and cancelled.is_set():
                asyncio.create_task(asyncio.to_thread(sessions.drop, published))

        try:
            try:
                tokens = await run_in_threadpool(standardid.exchange, client, codes[0])
            except standardid.Refused:
                return retry("signin_mystandard_cancelled", 400)
            except erp.MyStandardUnavailable:
                return retry("signin_mystandard_unavailable", 502)
            keeper = standardid.TokenKeeper(client, secrets.token_urlsafe(16), tokens.refresh_token,
                                            access_token=tokens.access_token,
                                            expires_in=tokens.expires_in, on_rotate=on_rotate)
            del tokens
            loop = asyncio.get_running_loop()
            budget = min(settings_page.SIGN_IN_DEADLINE +
                         settings_page.SIGN_IN_EXTRA_COMPANY_SECONDS * (len(companies) - 1),
                         settings_page.SIGN_IN_MAX_DEADLINE)

            def work():
                nonlocal outcome
                deadline = monotonic() + budget
                loop.call_soon_threadsafe(start_deadline)

                def available():
                    remaining = deadline - monotonic()
                    if remaining <= 0 or cancelled.is_set():
                        raise TimeoutError()
                    return min(settings_page.SIGN_IN_TIMEOUT, remaining)

                def publish(session, slot):
                    nonlocal published, outcome
                    outcome = True
                    now = int(hosted.time())
                    grant_id = (hosted.GEMINI_GRANT_PREFIX if form.gemini else "") + secrets.token_urlsafe(32)
                    conn = hosted.BooksConnection(grant_id, session, form.gdpr,
                                                  hr=False, writes=form.writes,
                                                  approve_in_chat=form.approve_in_chat,
                                                  language=consent_language,
                                                  client=form.client_name,
                                                  signed_in_at=now, last_used_at=now)
                    try:
                        provider.store.save_connection(hosted_store.Saved(
                            grant_id=conn.grant_id, origin=conn.origin,
                            companies=tuple((c.number, c.name) for c in companies),
                            gdpr=conn.gdpr, hr=conn.hr, writes=conn.writes, client=conn.client,
                            approve_in_chat=conn.approve_in_chat, language=conn.language,
                            key=keeper.key, refresh_token=keeper.refresh_token,
                            signed_in_at=conn.signed_in_at, last_used=conn.last_used_at,
                            gdpr_hash=gdpr_hash, hr_hash=hr_hash,
                        ))
                        sessions.put(conn, slot)
                        target = provider.complete_books_login(state, conn)
                        if approvers is not None and parked["nonce_hash"] is not None:
                            handoff = approvers.handoff(conn.grant_id, target,
                                                       nonce_hash=bytes.fromhex(parked["nonce_hash"]))
                            target = hosted_approve.attach_url(handoff, env)
                        response = _done(language, companies, target, signout_action, callback_headers)
                        available()
                    except BaseException:
                        sessions.drop(conn.grant_id)
                        raise
                    published = conn.grant_id
                    return response

                result, failed = _sign_in_companies(sessions, origin, companies, keeper,
                                                     available, publish)
                if isinstance(result, str):
                    outcome = False
                    return retry(result, 401, failed=failed)
                return result

            async with asyncio.timeout(None) as deadline_scope:
                def start_deadline():
                    if not finished and not cancelled.is_set():
                        deadline_scope.reschedule(loop.time() + budget)

                gate_started = True
                return await hosted.SERVER_GATE.run(
                    origin, "signin:" + parked["browser_hash"][:16], work, on_finished=settle,
                )
        except asyncio.CancelledError:
            cancelled.set()
            if finished and published is not None:
                asyncio.create_task(asyncio.to_thread(sessions.drop, published))
            raise
        except (hosted.Full, control.Stopped, hosted.Busy):
            return retry("signin_busy", 503)
        except (OSError, erp.ErpError) as exc:
            cancelled.set()
            if finished and published is not None:
                await run_in_threadpool(sessions.drop, published)
            if isinstance(exc, erp.ConnectorBlocked):
                return retry("signin_connector_blocked", 502)
            message = ("signin_mystandard_unavailable" if isinstance(exc, erp.MyStandardUnavailable)
                       else "signin_unreachable")
            return retry(message, 502)
        except ValueError:
            return invalid(language, callback=True)
        finally:
            if not gate_started:
                settle()

    @mcp_server.custom_route(standardid.CALLBACK_PATH, methods=["GET"])
    async def callback(request: Request) -> Response:
        language = _language(request)
        browser = request.cookies.get(cookie_name, "")
        states = request.query_params.getlist("state")
        if request.method != "GET" or len(states) != 1 or not _TOKEN.fullmatch(states[0]):
            return invalid(language, callback=True)
        try:
            parked = await run_in_threadpool(provider.take_signin, states[0], browser)
            if parked is None or not await run_in_threadpool(
                provider.has_pending_books_login, parked["state"], browser
            ) or parked["state"] in in_flight:
                return invalid(language, callback=True)
            return await finish(request, language, browser, parked)
        except Exception:
            return unavailable(language, callback=True)
