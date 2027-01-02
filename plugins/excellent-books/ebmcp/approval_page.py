"""Loopback approval and settings pages. Only a validated HTTP POST can change state.

The bootstrap capability is exchanged once for an instance- and page-bound cookie.
Cookies alone are insufficient: POST also requires this page's CSRF token and the
exact Origin. This boundary assumes no hostile process controls the user's browser.
"""
from base64 import b64encode
from contextlib import nullcontext
from dataclasses import dataclass, field, replace
from hashlib import sha256
from html import escape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import contextvars
import json
import re
import secrets
import socket
import sys
import threading
import time
import unicodedata
from urllib.parse import parse_qs

from . import attachments, comparison_texts, config, page_texts, preview_texts, privacy, write_outcome
from .approval import (ApprovalError, AttachmentError, AttachmentsBusy, ConnectionChanged, Declined,
                       Expired, Finished, InProgress, UploadReservation,
                       NotApproved, OwnerUnknown, UnfinishedWriteCheckRequired, UnfinishedWriteUnavailable,
                       page_slots, plan_register)
from .fonts import FONT_CSS

# Words the connector itself writes into a preview (company/person, stocked item, new record) are
# shown in the person's language only where every name is the connector's own: item, contact and
# goods-receipt previews, and a record change's top-level details. Inside a Books record a field
# may be named anything, so its value is never relabelled (Sol re-check of fdf30654, MUST).
_CONNECTOR_KINDS = ("items", "contacts", "goods_receipt")
_CONNECTOR_NAMES = contextvars.ContextVar("connector_names", default=False)


def _shown(register, field, value, language):
    return preview_texts.value(register, field, value, language, connector=_CONNECTOR_NAMES.get())


def _with_connector_names(own, render, *args, **kwargs):
    token = _CONNECTOR_NAMES.set(own)
    try:
        return render(*args, **kwargs)
    finally:
        _CONNECTOR_NAMES.reset(token)


BOOTSTRAP_SECONDS = 120
RESULT_GRACE_SECONDS = 5
# An expired or declined preview keeps its page reachable this long after the server first sees
# it end, so a click after sleep or a long pause gets "the preview expired", not "site can't be
# reached" (review 2026-11-17 Task 13 MUST 1). Both clocks, as every other deadline here.
ENDED_GRACE_SECONDS = 120
_IDLE_POLL_SECONDS = 1
_BODY_LIMIT = 4096
MULTIPART_LIMIT = attachments.MAX_PLAN_BYTES + 1024 * 1024
# What a refused request may still send, in bytes and seconds, before its socket closes (finish).
_DRAIN_BYTES = 65536
_DRAIN_SECONDS = 1
_CSP = ("default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; "
        "frame-ancestors 'none'; base-uri 'none'")
_LOCAL_CSP = _CSP.replace("form-action", "font-src data:; form-action", 1)
# same-origin, not no-referrer: under no-referrer a browser sends "Origin: null" with the
# page's own form POST, and the strict Origin check refused every real click (review M1,
# measured in Edge 157 on 2026-11-17). A cross-origin request still sends no Referer.
_REFERRER_POLICY = "same-origin"
HEADERS = {
    "Cache-Control": "no-store",
    "Referrer-Policy": "no-referrer",
    "X-Frame-Options": "DENY",
    "Content-Security-Policy": _CSP,
    "Content-Type": "text/html; charset=utf-8",
}
_POST_ACTIONS = {"p": ("approve", "decline", "decline-all"),
                 "s": ("save", "options", "forget")}
# Settings expire after inactivity on either clock.
CONSENT_PAGE_SECONDS = 1800


def is_multipart(types):
    return len(types) == 1 and types[0].partition(";")[0].strip().lower() == "multipart/form-data"


def read_multipart(content_type, body):
    """Only browser form-data. Keep binary parts in memory without MIME decoding or disk spooling."""
    boundary = re.fullmatch(r'\s*boundary=(?:"([^"]+)"|([^;\s]+))\s*',
                            content_type.partition(";")[2], re.I)
    if not boundary:
        raise ValueError
    value = boundary[1] or boundary[2]
    if not re.fullmatch(r"[a-zA-Z0-9'()+_,./:=?-]{1,70}", value):
        raise ValueError
    marker = b"--" + value.encode("ascii")
    delimiter = re.compile(rb"\r\n" + re.escape(marker) + rb"(?=\r\n|--(?:\r\n)?\Z)")
    if not body.startswith(marker + b"\r\n"):
        raise ValueError
    pos = len(marker) + 2
    fields, files = {}, {}
    while True:
        end = body.find(b"\r\n\r\n", pos, pos + _BODY_LIMIT)
        if end == -1:
            raise ValueError
        header = body[pos:end].decode("utf-8")
        part = re.fullmatch(
            r'Content-Disposition:\s*form-data; *name="([^"\r\n]+)"'
            r'(?:; *filename="([^"\r\n]*)")?(?:\r\nContent-Type: *[^\r\n]+)?', header, re.I)
        if not part:
            raise ValueError
        name, filename = part.groups()
        start = end + 4
        match = delimiter.search(body, start)
        if not match:
            raise ValueError
        end = match.start()
        if filename is None:
            if name in fields or len(fields) >= 5 or end - start > _BODY_LIMIT:
                raise ValueError
            fields[name] = body[start:end].decode("utf-8")
        else:
            if not filename or not re.fullmatch(r"file_[0-9]", name):
                raise ValueError
            slot = int(name[5:])
            if slot in files or len(files) >= attachments.MAX_FILES:
                raise ValueError
            filename = filename.replace("%22", '"').replace("%0D", "\r").replace("%0A", "\n")
            part_data = memoryview(body)[start:end]
            # At the 50 MB limit the form headers leave no room for a second full copy.
            data = (part_data.toreadonly() if len(body) > attachments.MAX_PLAN_BYTES else bytes(part_data))
            files[slot] = attachments.AttachedFile(filename, data).picked()
        pos = match.end()
        if body.startswith(b"--", pos):
            return fields, files
        pos += 2


_PICKER_SCRIPT = r"""
const inputs = [...document.querySelectorAll('input[type=file]')];
const approve = document.querySelector('button.approve');
let submitting = false;
const limit = document.getElementById('attachment-limit');
const utf8 = new TextEncoder();
// Match attachments.books_name. A UTF-8 byte limit also bounds the character count.
function storedName(name) {
    name = name.replace(/%22/g, '"').replace(/%0[DA]/g, '');
    name = name.split(/[\\/]/).pop().replace(/[\x00-\x1f\x7f-\x9f]/g, '').replace(/[":*?|'&<>]/g, '_');
    if (utf8.encode(name).length <= 100) return name;
    const chars = Array.from(name);
    const dot = chars.lastIndexOf('.');
    const hasExt = dot > 0 && chars.slice(0, dot).some(c => c !== '.');
    const ext = hasExt ? chars.slice(dot, dot + 16).join('') : '';
    let remaining = 100 - utf8.encode(ext).length;
    let stem = '';
    for (const c of hasExt ? chars.slice(0, dot) : chars) {
        remaining -= utf8.encode(c).length;
        if (remaining < 0) break;
        stem += c;
    }
    return stem + ext;
}
function showPicks() {
    let total = 0;
    for (const input of inputs) {
        const file = input.files[0];
        if (file) total += file.size;
        const kb = file && file.size ? Math.max(1, Math.floor((file.size + 16) / 1024)) : 0;
        input.nextElementSibling.textContent = file ? storedName(file.name) + ' (' + kb + ' KB)' : '';
    }
    const overLimit = total > Number(limit.dataset.remaining);
    limit.hidden = !overLimit;
    approve.disabled = submitting || overLimit ||
        inputs.some(input => !input.files.length || !input.files[0].size);
}
approve.form.addEventListener('submit', event => {
    if (approve.disabled) {
        event.preventDefault();
        return;
    }
    submitting = true;
    approve.disabled = true;
});
for (const input of inputs) input.addEventListener('change', showPicks);
showPicks();
"""
_PICKER_HASH = b64encode(sha256(_PICKER_SCRIPT.encode()).digest()).decode("ascii")


def picker_csp(csp):
    return csp + f"; script-src 'sha256-{_PICKER_HASH}'"


def _text(value):
    # Keep addresses readable as text, without literal URL schemes in HTML bodies.
    return escape(str(value), quote=True).replace("://", "&#58;//")


def company_display_name(company, label="Company"):
    if company.name:
        return f"{company.name} ({company.number})"
    return f"{label} {company.number}"


def plan_company_name(envelope, cfg, label):
    companies = getattr(cfg, "companies", ())
    if len(companies) > 1:
        for company in companies:
            if company.number == envelope.company:
                return company_display_name(company, label)
    return ""


def _equal(left, right):
    return secrets.compare_digest(left.encode("utf-8"), right.encode("utf-8"))


@dataclass(frozen=True)
class _Settings:
    """The plugin's Connect Excellent Books page (settings_page.py): one target, its own route."""


SETTINGS = _Settings()


@dataclass(frozen=True)
class _Bootstrap:
    target: str | _Settings
    deadline: float
    wall_deadline: float


@dataclass
class _Page:
    target: str | _Settings
    cookie: str
    csrf: str
    active: bool = True
    approved_post: bytes | None = None  # Read-only redirect for an identical field-only click.
    seen: tuple = (0.0, 0.0)        # (monotonic, wall) of the last request (settings)
    # Settings pages only (settings_page.py): the page language, the forms drawn (each form's own
    # token -> the settings revision, consent text and connection it was drawn for; Astra review
    # of slice 3, MUST 2 and 4), and each spent token's own submission and answer (a double
    # submit of the same form waits for ITS answer and sends no second login; Astra recheck,
    # NEW MUST 1).
    language: str | None = None
    forms: dict = field(default_factory=dict)
    results: dict = field(default_factory=dict)

    @property
    def route(self):
        if isinstance(self.target, _Settings):
            return "s"
        return "p"


class _Server(ThreadingHTTPServer):
    daemon_threads = True
    # HTTPServer sets SO_REUSEADDR; on Windows that lets another program bind the same port
    # and take the page over (review S3). Windows gets exclusive use of the address instead.
    allow_reuse_address = False
    allow_reuse_port = False
    # socketserver's backlog of 5 is too small for a browser's parallel requests: macOS refuses
    # or resets connections past it, where Windows and Linux wait (Kaia's review of PR #4).
    request_queue_size = 64

    def server_bind(self):
        if sys.platform == "win32":
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()

    def handle_error(self, request, client_address):
        # The standard implementation prints tracebacks, which may contain secrets.
        pass


class PageServer:
    def __init__(self, store, texts=page_texts, clock=time.monotonic, wall_clock=time.time):
        self.store = store
        self.texts = texts
        # Both clocks, as PlanStore: the monotonic one stops while a Mac sleeps.
        self._clock = clock
        self._wall = wall_clock
        self._lock = threading.RLock()
        self._instance = secrets.token_urlsafe(16)
        self._bootstraps = {}
        self._pages = {}
        self._server = None
        self._thread = None
        self._idle_timer = None
        self._done_seen = {}
        self._ended_seen = {}
        # Plans whose bootstrap was exchanged for a page at least once (Approvals relaunches a
        # window that was never loaded, review Task 13 S2).
        self._loaded = set()
        self.port = None

    def start(self):
        with self._lock:
            if self._server is not None:
                return
            server = _Server(("127.0.0.1", 0), _Handler)
            server.owner = self
            self.port = server.server_address[1]
            self._server = server
            self._thread = threading.Thread(
                target=server.serve_forever, kwargs={"poll_interval": 0.05}, daemon=True)
            self._thread.start()
            self._schedule_idle_check(server)

    def _schedule_idle_check(self, server):
        # One daemon timer per running server. A generation check protects a restarted socket.
        def check():
            with self._lock:
                if self._server is not server:
                    return
                self._idle_timer = None
                self.stop_if_idle()
                if self._server is server:
                    self._schedule_idle_check(server)

        self._idle_timer = threading.Timer(_IDLE_POLL_SECONDS, check)
        self._idle_timer.daemon = True
        self._idle_timer.start()

    def stop_if_idle(self):
        with self._lock:
            if self._server is None:
                return
            active = self.store.active()
            # Observe completion even while other previews wait, without resetting its grace.
            known = {page.target for page in self._pages.values() if page.route == "p"}
            known.update(bootstrap.target for bootstrap in self._bootstraps.values()
                         if isinstance(bootstrap.target, str))
            for pid in known:
                plan = self.store.get(pid)
                if plan is None:
                    continue
                if plan.state == "done":
                    self._done_seen.setdefault(pid, (self._clock(), self._wall()))
                elif plan.state in ("expired", "declined"):
                    self._ended_seen.setdefault(pid, (self._clock(), self._wall()))
            grace = (self._within(self._done_seen, RESULT_GRACE_SECONDS)
                     or self._within(self._ended_seen, ENDED_GRACE_SECONDS))
            if active or grace:
                return
            # A loaded settings page keeps the socket available for later withdrawal.
            # Retire write approval state on its own schedule even if that socket stays open.
            self._pages = {key: page for key, page in self._pages.items()
                           if page.route == "s"}
            self._bootstraps = {
                key: item for key, item in self._bootstraps.items()
                if isinstance(item.target, _Settings) and self._bootstrap_alive(item)
            }
            self._done_seen.clear()
            self._ended_seen.clear()
            self._loaded.clear()
            self._pages = {key: page for key, page in self._pages.items()
                           if not self._consent_expired(page)}
            if self._pages or self._bootstraps:
                return
            # Hold the lifecycle lock through shutdown so start cannot reuse a closing socket.
            self._server.shutdown()
            self._server.server_close()
            self._thread.join()
            self._server = self._thread = None
            if self._idle_timer is not None:
                self._idle_timer.cancel()
                self._idle_timer = None

    def _within(self, seen, seconds):
        """Any first sighting still inside its grace on BOTH clocks (either one ends it)."""
        now, wall = self._clock(), self._wall()
        return any(now - mono < seconds and wall - at < seconds for mono, at in seen.values())

    def unopened(self, plan_id):
        """True when no page was ever loaded for the plan and no live bootstrap waits for it:
        the window was closed, or opened behind others and never seen."""
        with self._lock:
            if plan_id in self._loaded:
                return False
            return not any(item.target == plan_id and self._bootstrap_alive(item)
                           for item in self._bootstraps.values())

    def bootstrap_url(self, plan_id):
        with self._lock:
            if self.store.get(plan_id) is None:
                raise NotApproved("Unknown plan; make a new preview.")
            return self._bootstrap_url(plan_id)

    def _consent_expired(self, page):
        """A settings page expires CONSENT_PAGE_SECONDS after its last request."""
        if page.route != "s":
            return False
        mono, wall = page.seen
        return (self._clock() - mono >= CONSENT_PAGE_SECONDS
                or self._wall() - wall >= CONSENT_PAGE_SECONDS)

    def _language(self, language):
        """A page language the texts have, else the default. The pages follow the browser's
        Accept-Language, as the hosted ones (Sol review of 14fbad6, MUST-FIX)."""
        if hasattr(self.texts, "language_or_default"):
            return self.texts.language_or_default(language)
        return language if language in self.texts.TEXTS else self.texts.DEFAULT_LANGUAGE

    def _page_copy(self, language):
        if hasattr(self.texts, "page_copy"):
            return self.texts.page_copy(language)
        return self.texts.TEXTS[language]

    def settings_bootstrap_url(self):
        """A one-time address for the plugin's settings page; only the launcher sees it."""
        with self._lock:
            return self._bootstrap_url(SETTINGS)

    def discard_settings_bootstrap(self, url):
        with self._lock:
            bootstrap = self._bootstraps.get(url.rsplit("/", 1)[1])
            if bootstrap is not None and isinstance(bootstrap.target, _Settings):
                del self._bootstraps[url.rsplit("/", 1)[1]]
            self.stop_if_idle()

    def _bootstrap_url(self, target):
        self.start()
        self._bootstraps = {key: value for key, value in self._bootstraps.items()
                            if self._bootstrap_alive(value)}
        secret = secrets.token_urlsafe(16)
        self._bootstraps[secret] = _Bootstrap(target, self._clock() + BOOTSTRAP_SECONDS,
                                              self._wall() + BOOTSTRAP_SECONDS)
        return f"http://127.0.0.1:{self.port}/a/{secret}"

    def _bootstrap_alive(self, bootstrap):
        return self._clock() < bootstrap.deadline and self._wall() < bootstrap.wall_deadline

    def _exchange(self, bootstrap):
        target = bootstrap.target
        if isinstance(target, _Settings):
            # One loaded settings page at a time: a newer tab ends an older tab's authority.
            for page_id, page in list(self._pages.items()):
                if page.route == "s":
                    del self._pages[page_id]
        else:
            self._loaded.add(target)
        page_id = self._instance + "_" + secrets.token_urlsafe(16)
        authority = _Page(target, secrets.token_urlsafe(32), secrets.token_urlsafe(32),
                          seen=(self._clock(), self._wall()))
        self._pages[page_id] = authority
        return page_id, authority

    def _render(self, plan=None, page_id=None, authority=None, message=None, language=None,
                *, query_language=None):
        language = self._language(plan_page_language(plan, query_language, language))
        copy = self._page_copy(language)
        if plan is None:
            return render_message(message, language=language, copy=copy, local=True)
        csrf = None
        queued = []
        refresh = None
        path = f"/p/{page_id}"
        if authority is not None and authority.active and plan.state == "pending":
            csrf = authority.csrf
            # Only the page plan's own connection's plans, by what each was issued for (Astra
            # recheck of ddce18b, MUST 3), and still that connection's now.
            queued = [(plan_target(p, language), None) for p in self.store.pending()
                      if p.plan_id != plan.plan_id and self.store.same_owner(p, plan)
                      and self.store.belongs_now(p)]
        if plan.state in ("approved", "executing") and page_id is not None:
            # A refresh after a local POST must use an explicit GET target.
            refresh = f"1;url={path}{language_query(query_language)}"
        marker = self.store.unfinished_marker(plan) if plan.state == "pending" else None
        cfg = config.read_snapshot().cfg
        company = (f'{copy["company"]} {plan.envelope.company}' if cfg is None
                   else plan_company_name(plan.envelope, cfg, copy["company"]))
        return render_plan(plan, path, language=language, copy=copy, message=message,
                           csrf=csrf, queued=queued, refresh=refresh, unfinished=marker,
                           company=company, query_language=query_language)


_STYLE = (
    "body{font:1rem/1.4 system-ui,sans-serif;max-width:52rem;margin:0 auto;padding:1rem;"
    "background:#fff;color:#111}"
    "h1{font-size:1.4rem;overflow-wrap:anywhere}h2{font-size:1.1rem;margin-top:1.4rem}h3{font-size:1rem}"
    "pre{white-space:pre-wrap;overflow-wrap:anywhere}"
    ".spaces{white-space:pre-wrap;background:#ffe08a;outline:1px dotted #8a5a00}"
    "dl{display:grid;grid-template-columns:fit-content(45%) minmax(0,1fr);gap:.2rem 1rem}"
    "dt{font-weight:bold}dd{margin:0;overflow-wrap:anywhere}"
    "table{border-collapse:collapse;width:100%;table-layout:fixed;margin:.4rem 0}"
    "th,td{border:1px solid #bbb;padding:.3rem .4rem;text-align:left;vertical-align:top;"
    "overflow-wrap:anywhere}"
    "th{background:#f2f2f2}"
    "details{margin:.6rem 0}summary{cursor:pointer;font-weight:bold;padding:.3rem 0}"
    ".scroll{overflow-x:auto;max-width:100%}"
    "table.grid{width:auto;table-layout:auto}"
    "table.grid th{white-space:nowrap}table.prices th{white-space:normal;overflow-wrap:normal}"
    "table.grid td{overflow-wrap:break-word;min-width:3rem;max-width:20rem}"
    "section{padding:.6rem .8rem;margin:1rem 0}section h2{margin:0 0 .4rem}"
    "section.warning{border:2px solid #a40000;background:#fff3f3}"
    "section.confirm{border:1px solid #777;background:#f7f7f7}"
    ".status{font-weight:bold;padding:.6rem;border:1px solid #777}"
    "fieldset{margin:1rem 0}label{display:block}"
    ".buttons{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1rem}"
    "button{font:inherit;padding:.6rem 1rem;min-height:2.75rem}"
    "form.needs-ack:not(:has(input[name=ack]:checked)) button.approve"
    "{pointer-events:none;opacity:.4}")

_LOCAL_FONTS = FONT_CSS + """
:root {--page-font:"Barlow Semi Condensed","Roboto Condensed",system-ui,sans-serif}
"""
_LOCAL_STYLE = r"""
:root {
  --dk:#090C42; --bb:#5390FF; --lb:#DEE7FF; --lp:#F2E7FF; --rx:#4D29F1;
  --line:#7D80A6; --muted:#3A3D6B; --err:#A1112E; --errbg:#FDEEF1;
}
* {box-sizing:border-box}
[hidden] {display:none !important}
html {-webkit-text-size-adjust:100%}
body {
  margin:0; background:#F6F8FF; color:var(--dk); overflow-wrap:anywhere;
  font:400 1.0625rem/1.55 var(--page-font,system-ui,sans-serif);
}
.wrap {max-width:44rem; margin:0 auto; padding:0 1rem 2rem}
.top {display:flex; flex-wrap:wrap; gap:.5rem; align-items:center;
      justify-content:space-between; padding:1.2rem 0}
.top svg {display:block; width:auto; max-width:100%; height:60px}
.hero {background:var(--lb); border-radius:14px; padding:1.8rem 1.6rem}
.hero p {font-weight:700; font-size:1.15rem; margin:.5rem 0 0; max-width:34rem}
h1,h2,h3 {font-weight:900; line-height:1.15; margin:0 0 .6rem}
h1 {font-size:clamp(1.9rem,5vw,2.6rem); line-height:1.1; margin:0}
h2 {font-size:1.45rem}
h3 {font-size:1.15rem}
.card {background:#fff; border-radius:14px; padding:1.6rem; margin:1.2rem 0;
       box-shadow:0 1px 2px rgba(9,12,66,.06),0 6px 24px rgba(9,12,66,.06)}
a {color:var(--rx)}
:focus-visible {outline:2px solid var(--rx); outline-offset:2px}
input[type=text],input[type=password],textarea {
  width:100%; min-width:0; min-height:48px; padding:.6rem .8rem; font:inherit;
  color:var(--dk); background:#fff; border:1px solid var(--line); border-radius:8px;
}
input[type=text]:focus,input[type=password]:focus,textarea:focus {border-color:var(--rx)}
textarea {min-height:9rem; resize:vertical}
label,legend {font-weight:700}
label {display:block}
.tick {display:flex; gap:.75rem; align-items:flex-start; min-height:44px; cursor:pointer}
.tick input {flex:none; width:1.4rem; height:1.4rem; margin:.15rem 0 0; accent-color:var(--dk)}
fieldset {min-width:0; border:1px solid var(--line); border-radius:8px; margin:1rem 0}
.buttons {display:flex; flex-wrap:wrap; gap:.75rem; align-items:center; margin-top:1.4rem}
button {
  min-height:48px; max-width:100%; padding:.6rem 1.4rem; font:inherit; font-weight:700;
  overflow-wrap:anywhere; color:var(--dk); background:#fff; border:1px solid var(--dk);
  border-radius:8px; cursor:pointer;
}
button:hover {border-color:var(--rx); color:var(--rx)}
button.primary,button.approve {color:#fff; background:var(--dk)}
button.primary:hover,button.approve:hover {color:#fff; background:var(--rx); border-color:var(--rx)}
button:disabled,form.needs-ack:not(:has(input[name=ack]:checked)) button.approve {
  pointer-events:none; color:var(--muted); background:var(--lb); border-color:var(--line);
}
.status {display:flex; align-items:flex-start; gap:.8rem; margin:1.2rem 0;
         padding:1rem 1.2rem; font-weight:700; border:1px solid var(--bb);
         border-radius:12px; background:#fff}
.status[role=alert],section.warning {
  color:var(--err); background:var(--errbg); border-color:var(--err);
}
.status[role=alert]:focus {outline:2px solid var(--rx); outline-offset:2px}
.status-icon {flex:none; width:28px; height:28px; display:grid; place-items:center;
              border-radius:50%; background:var(--bb); color:var(--dk)}
.status-icon::after {content:""; width:11px; height:6px; border:solid currentColor;
                    border-width:0 0 2px 2px; transform:translateY(-1px) rotate(-45deg)}
[role=alert] .status-icon {color:#fff; background:var(--err)}
[role=alert] .status-icon::after {content:"!"; width:auto; height:auto; border:0; transform:none}
input[aria-invalid=true],input[aria-invalid=true]:focus {border-color:var(--err)}
.tick input[aria-invalid=true] {outline:1px solid var(--err); outline-offset:2px}
.tick input[aria-invalid=true]:focus-visible {outline:2px solid var(--rx)}
.consent {background:var(--lp); border-radius:12px; padding:1.2rem 1.3rem; margin:1.4rem 0}
.consent h2 {font-size:1.25rem}
details {border-top:1px solid var(--lb); padding:.2rem 0}
details:last-child {border-bottom:1px solid var(--lb)}
summary {cursor:pointer; font-weight:700; min-height:48px; display:flex; gap:.5rem;
         align-items:center; list-style:none}
summary::-webkit-details-marker {display:none}
summary::after {content:"+"; margin-left:auto; font-weight:900; font-size:1.3rem}
details[open] > summary::after {content:"\2212"}
pre {white-space:pre-wrap; overflow-wrap:anywhere}
.spaces {white-space:pre-wrap; background:#ffe08a; outline:1px dotted #8a5a00}
dl {display:grid; grid-template-columns:fit-content(45%) minmax(0,1fr);
    gap:.35rem 1.2rem; margin:0 0 1.4rem}
dt {color:var(--muted)}
dd {margin:0; font-weight:700}
table {border-collapse:collapse; width:100%; table-layout:fixed; margin:.4rem 0}
th,td {border:1px solid var(--lb); padding:.3rem .4rem; text-align:left; vertical-align:top}
th {background:var(--lb)}
.scroll {overflow-x:auto; max-width:100%}
table.grid {width:auto; table-layout:auto}
table.grid th {white-space:nowrap}
table.prices th {white-space:normal; overflow-wrap:normal}
table.grid td {overflow-wrap:break-word; min-width:3rem; max-width:20rem}
section.warning,section.confirm {border:1px solid var(--err); border-radius:12px;
                                padding:.6rem .8rem; margin:1rem 0}
section.confirm {border-color:var(--lb); background:var(--lb)}
section.warning p:first-child,section.confirm p:first-child {margin-top:0}
section.warning p:last-child,section.confirm p:last-child {margin-bottom:0}
@media (max-width:30rem) {
  .top svg {height:42px}
  .hero {border-radius:0; margin:0 -1rem; padding:1.5rem 1rem}
  .card {padding:1.2rem 1rem; border-radius:12px}
  .buttons button {width:100%}
}
"""

# Use a native disabled button until checked, with no script or CSP exception. Browsers which
# lack :has keep the approval disabled.
_UNFINISHED_STYLE = (
    "#approval-form .approve-enabled{display:none}"
    "body:has(#unfinished-checked:checked) #approval-form .approve-enabled{display:inline-block}"
    "body:has(#unfinished-checked:checked) #approval-form .approve-disabled{display:none}")


# The official deploy/start/excellent-books-logo.svg. Inline HTML supplies the SVG namespace.
_LOGO = (
    '<svg role="img" id="excellent-books-logo" viewBox="0 0 388.35 184.25" aria-label="Excellent Books">'
    '<defs>'
    '<style>.b{fill:#5390ff;}.c{fill:#fff;}.d{fill:#090c42;}</style>'
    '</defs>'
    '<path class="d" d="M68.8,76.11c0-3.99-.63-6.78-1.9-8.37-1.27-1.59-3.41-2.38-6.43-2.38s-5.21.84-6.59,2.5c-1.38,1.67-2.09,4.42-2.14,8.25h17.05ZM73.65,92.11l2.26-.24.16,6.55c-6.14,1.24-11.59,1.86-16.33,1.86-5.98,0-10.28-1.64-12.89-4.93-2.61-3.29-3.92-8.54-3.92-15.76,0-14.33,5.85-21.5,17.54-21.5s16.97,6.17,16.97,18.51l-.57,6.3h-25.06c.05,3.34.78,5.79,2.18,7.35,1.4,1.56,4.01,2.34,7.84,2.34s7.76-.16,11.8-.49"/>'
    '<path class="d" d="M137.02,58.08c2.86,0,6.22.38,10.1,1.13l2.02.4-.32,6.95c-4.26-.43-7.41-.65-9.46-.65-4.1,0-6.84.92-8.24,2.75-1.4,1.83-2.1,5.28-2.1,10.35s.67,8.57,2.02,10.51c1.35,1.94,4.15,2.91,8.41,2.91l9.46-.65.24,7.03c-5.44.97-9.54,1.45-12.29,1.45-6.14,0-10.47-1.66-12.97-4.97-2.5-3.31-3.76-8.74-3.76-16.29s1.32-12.92,3.96-16.13c2.64-3.21,6.95-4.81,12.93-4.81"/>'
    '<path class="d" d="M180.5,76.11c0-3.99-.63-6.78-1.9-8.37-1.27-1.59-3.41-2.38-6.43-2.38s-5.21.84-6.59,2.5c-1.38,1.67-2.09,4.42-2.14,8.25h17.05ZM185.35,92.11l2.26-.24.16,6.55c-6.14,1.24-11.59,1.86-16.33,1.86-5.98,0-10.28-1.64-12.89-4.93-2.61-3.29-3.92-8.54-3.92-15.76,0-14.33,5.85-21.5,17.54-21.5s16.97,6.17,16.97,18.51l-.57,6.3h-25.06c.05,3.34.78,5.79,2.18,7.35,1.4,1.56,4.01,2.34,7.84,2.34s7.76-.16,11.8-.49"/>'
    '<rect class="d" x="197.5" y="42.16" width="8.81" height="57.23"/>'
    '<rect class="d" x="216.58" y="42.16" width="8.81" height="57.23"/>'
    '<path class="d" d="M259.86,76.11c0-3.99-.63-6.78-1.9-8.37-1.27-1.59-3.41-2.38-6.43-2.38s-5.21.84-6.59,2.5c-1.38,1.67-2.09,4.42-2.14,8.25h17.05ZM264.71,92.11l2.26-.24.16,6.55c-6.14,1.24-11.59,1.86-16.33,1.86-5.98,0-10.28-1.64-12.89-4.93-2.61-3.29-3.92-8.54-3.92-15.76,0-14.33,5.85-21.5,17.54-21.5s16.97,6.17,16.97,18.51l-.57,6.3h-25.06c.05,3.34.78,5.79,2.18,7.35,1.4,1.56,4.01,2.34,7.84,2.34s7.76-.16,11.8-.49"/>'
    '<path class="d" d="M285.37,99.39h-8.81v-40.41h8.73v2.51c3.93-2.26,7.65-3.39,11.15-3.39,5.39,0,9.07,1.52,11.03,4.57,1.97,3.05,2.95,8.07,2.95,15.07v21.66h-8.73v-21.42c0-4.36-.47-7.46-1.41-9.3-.94-1.83-2.87-2.75-5.78-2.75-2.75,0-5.39.54-7.92,1.62l-1.21.49v31.36Z"/>'
    '<path class="d" d="M343.92,66.49h-13.55v17.78c0,3.29.24,5.47.73,6.55.49,1.08,1.72,1.62,3.72,1.62l5.74.06-.99,7.78c-3.61.7-4.07,0-5.96,0-4.58,0-7.72-1.05-9.42-3.15-1.7-2.1-2.55-6.06-2.55-11.88v-18.75h-6.54l.83-7.52h5.71v-11.72h8.73v11.72h14.49l-.94,7.52Z"/>'
    '<polygon class="d" points="79.62 58.97 92.24 79.18 79.62 99.39 89.13 99.39 101.75 79.18 89.13 58.97 79.62 58.97"/>'
    '<polygon class="d" points="118.36 58.97 108.85 58.97 100.98 71.57 104.79 77.68 105.68 79.11 105.78 79.11 118.36 58.97"/>'
    '<polygon class="d" points="105.69 79.25 104.79 80.68 100.98 86.79 108.85 99.39 118.36 99.39 105.78 79.25 105.69 79.25"/>'
    '<polygon class="b" points="338.68 107.24 246.36 108 242.24 140.17 334.47 140.17 338.68 107.24"/>'
    '<path class="c" d="M262.62,132.89c-1.41,1.04-3.13,1.56-5.16,1.56h-6.99c-.1,0-.18-.04-.25-.11s-.08-.16-.06-.26l2.56-20.83c.02-.1.07-.19.14-.26.07-.07.16-.11.26-.11h6.47c4.23,0,6.35,1.64,6.35,4.93,0,.47-.02.83-.06,1.08-.25,1.97-1.12,3.41-2.62,4.31-.1.06-.12.12-.06.18,1.29.92,1.94,2.27,1.94,4.04,0,.19-.02.48-.06.89-.23,2.01-1.04,3.54-2.45,4.58ZM259.54,129.32c.44-.48.66-1.17.66-2.05,0-.6-.16-1.05-.48-1.37s-.77-.48-1.34-.48h-2.06c-.1,0-.15.05-.15.15l-.52,4.31c-.04.1,0,.15.12.15h2.03c.72,0,1.3-.24,1.74-.72ZM257.15,117.41l-.46,3.91c-.04.1,0,.15.12.15h1.76c.76,0,1.36-.22,1.79-.66s.65-1.06.65-1.86c0-.53-.16-.95-.49-1.25-.33-.3-.8-.45-1.42-.45h-1.76c-.08,0-.14.05-.18.15Z"/>'
    '<path class="c" d="M268.69,133.1c-1.16-1.11-1.74-2.59-1.74-4.44,0-.25.02-.62.06-1.11l.96-7.76c.16-1.42.62-2.67,1.36-3.74.74-1.08,1.69-1.92,2.87-2.51s2.47-.89,3.91-.89c1.99,0,3.57.55,4.73,1.65,1.16,1.1,1.74,2.57,1.74,4.42,0,.23-.02.58-.06,1.08l-.96,7.76c-.18,1.44-.65,2.7-1.39,3.79-.74,1.09-1.7,1.93-2.87,2.53-1.17.59-2.48.89-3.91.89-1.97,0-3.54-.55-4.7-1.66ZM275.7,129.63c.49-.48.78-1.11.86-1.89l.99-8.07c.02-.1.03-.25.03-.43,0-.66-.18-1.19-.54-1.6-.36-.41-.85-.62-1.46-.62-.7,0-1.28.24-1.76.72s-.76,1.12-.86,1.93l-1.02,8.07c-.02.1-.03.26-.03.46,0,.66.18,1.18.55,1.57.37.39.86.59,1.48.59.68,0,1.26-.24,1.76-.72Z"/>'
    '<path class="c" d="M285.11,133.1c-1.16-1.11-1.74-2.59-1.74-4.44,0-.25.02-.62.06-1.11l.96-7.76c.16-1.42.62-2.67,1.36-3.74.74-1.08,1.69-1.92,2.87-2.51s2.47-.89,3.91-.89c1.99,0,3.57.55,4.73,1.65,1.16,1.1,1.74,2.57,1.74,4.42,0,.23-.02.58-.06,1.08l-.96,7.76c-.18,1.44-.65,2.7-1.39,3.79-.74,1.09-1.7,1.93-2.87,2.53-1.17.59-2.48.89-3.91.89-1.97,0-3.54-.55-4.7-1.66ZM292.12,129.63c.49-.48.78-1.11.86-1.89l.99-8.07c.02-.1.03-.25.03-.43,0-.66-.18-1.19-.54-1.6-.36-.41-.85-.62-1.46-.62-.7,0-1.28.24-1.76.72s-.76,1.12-.86,1.93l-1.02,8.07c-.02.1-.03.26-.03.46,0,.66.18,1.18.55,1.57.37.39.86.59,1.48.59.68,0,1.26-.24,1.76-.72Z"/>'
    '<path class="c" d="M299.42,134.34c-.06-.07-.08-.16-.06-.26l2.56-20.83c.02-.1.07-.19.14-.26.07-.07.16-.11.26-.11h4.25c.1,0,.18.04.25.11.06.07.08.16.06.26l-.92,7.49c-.02.08,0,.13.05.14.05.01.1-.02.14-.08l5.51-7.67c.08-.16.23-.25.43-.25h4.65c.19,0,.28.06.28.18,0,.06-.03.14-.09.25l-6.47,9s-.03.11-.03.22l4.25,11.49.03.12c0,.21-.12.31-.37.31h-4.62c-.17,0-.3-.09-.4-.28l-2.77-7.7c-.06-.1-.13-.1-.22,0l-1.23,1.66c-.04.08-.06.14-.06.18l-.71,5.76c-.02.1-.07.19-.14.26s-.16.11-.26.11h-4.25c-.1,0-.18-.04-.25-.11Z"/>'
    '<path class="c" d="M317.44,133.23c-1.15-.98-1.73-2.29-1.73-3.93,0-.16.02-.43.06-.8l.12-.8c.02-.1.07-.19.14-.26.07-.07.16-.11.26-.11h4.19c.1,0,.19.04.25.11.06.07.08.16.06.26l-.06.55c-.08.58.07,1.06.46,1.46.39.4.96.6,1.69.6.68,0,1.2-.19,1.56-.57.36-.38.54-.83.54-1.34,0-.47-.21-.87-.62-1.2-.41-.33-1.2-.81-2.37-1.45-.99-.53-1.82-1.04-2.51-1.53-.69-.48-1.28-1.11-1.77-1.89-.49-.78-.74-1.7-.74-2.74,0-1.36.34-2.56,1.02-3.62.68-1.06,1.6-1.88,2.77-2.46,1.17-.58,2.46-.88,3.88-.88,1.93,0,3.48.51,4.64,1.54,1.16,1.03,1.74,2.38,1.74,4.07,0,.17-.02.45-.06.86l-.06.58c-.02.1-.07.19-.15.26-.08.07-.17.11-.28.11h-4.16c-.23,0-.34-.12-.34-.37l.09-.52c.06-.6-.09-1.1-.46-1.53-.37-.42-.91-.63-1.63-.63-.55,0-1.01.15-1.37.46-.36.31-.58.73-.66,1.26-.04.39.03.73.22,1.03s.49.59.92.88c.43.29,1.1.68,2,1.17l.86.52c.92.58,1.65,1.07,2.17,1.48.52.41.97.93,1.34,1.57.37.64.55,1.39.55,2.25,0,.17-.02.43-.06.8-.25,1.93-1.08,3.46-2.51,4.58-1.43,1.12-3.19,1.68-5.28,1.68s-3.56-.49-4.71-1.46Z"/>'
    '</svg>'
)
_LOCAL_END = "</main></div></body></html>"


def _page_start(language, title, refresh=None, form_referrer=False, extra_style="", *, local=False,
                navigation="", intro="", referrer_policy=_REFERRER_POLICY):
    parts = [f'<!doctype html><html lang="{_text(language)}"><meta charset="utf-8">',
             '<meta name="viewport" content="width=device-width,initial-scale=1">']
    if refresh is not None:
        parts.append(f'<meta http-equiv="refresh" content="{_text(refresh)}">')
    if form_referrer:
        # Keep the same-origin form POST's Origin header even behind a proxy.
        parts.append(f'<meta name="referrer" content="{_text(referrer_policy)}">')
    style = _LOCAL_STYLE if local else _STYLE
    if local and refresh is None:
        style = _LOCAL_FONTS + style
    parts.append(f'<title>{_text(title)}</title><style>{style}{extra_style}</style>')
    if local:
        parts.append(f'<body><div class="wrap"><header class="top">{_LOGO}{navigation}</header>'
                     f'<main><div class="hero"><h1 id="page-title">{_text(title)}</h1>')
        if intro:
            parts.append(f'<p>{_text(intro)}</p>')
        parts.append("</div>")
    else:
        parts.append(f'<body><h1>{_text(title)}</h1>')
    return parts


_STATUS_ICON = '<span class="status-icon" aria-hidden="true"></span>'
_APPROVAL_ALERTS = frozenset({
    "error", "other_browser", "approval_unavailable", "connection_changed",
    "connection_changed_result", "settings_unreadable",
    "consent_needed", "expired", "unfinished_required", "unfinished_unavailable",
})


def _status(text, *, alert=False, success=False):
    role = "alert" if alert else "status"
    icon = _STATUS_ICON if alert or success else ""
    return f'<p role="{role}" class="status">{icon}{_text(text)}</p>'


def render_message(message, *, language="en", copy=None, refresh=None, local=False):
    copy = page_texts.hosted_copy(language) if copy is None else copy
    parts = _page_start(language, copy["title"], refresh, local=local)
    if message:
        parts.append(_status(copy[message], alert=local and message in _APPROVAL_ALERTS))
    return "".join(parts) + (_LOCAL_END if local else "</body></html>")


def render_open_where_connected(language, copy):
    parts = _page_start(language, copy["hosted_open_where_connected_title"], local=True)
    parts.append(f'<p class="card"><span role="status">'
                 f'{_text(copy["hosted_open_where_connected"])}</span></p>')
    return "".join(parts) + _LOCAL_END


def _queued(queued, copy):
    if not queued:
        return []
    parts = [f'<h2>{_text(copy["queued"])}</h2><ul>']
    for target, href in queued:
        label = _text(target)
        if href is not None:
            label = f'<a href="{escape(href)}">{label}</a>'
        parts.append(f"<li>{label}</li>")
    parts.append("</ul>")
    return parts


def _decline_all_form(action, csrf, copy):
    return (f'<form method="post" action="{escape(action)}">'
            f'<input type="hidden" name="csrf" value="{escape(csrf)}">'
            f'<div class="buttons"><button type="submit" class="decline-all">'
            f'{_text(copy["decline_all"])}</button></div></form>')


def render_list(queued, *, language="en", copy=None, decline_all=None):
    copy = page_texts.hosted_copy(language) if copy is None else copy
    parts = _page_start(language, copy["hosted_inbox"], form_referrer=decline_all is not None)
    parts.extend(_queued(queued, copy))
    if decline_all is not None:
        parts.append(_decline_all_form(*decline_all, copy))
    if not queued:
        parts.append(_status(copy["hosted_empty"]))
    return "".join(parts) + "</body></html>"


def plan_page_language(plan, query_language, browser_language):
    # An explicit page choice takes precedence over the plan's chat choice and the browser.
    stored = getattr(plan, "preview_language", None) or getattr(plan, "payload", {}).get("preview_language")
    return query_language or page_texts.language_choice(stored) or browser_language


def language_query(language):
    return f"?lang={language}" if language else ""


def plan_target(plan, language):
    register = plan_register(plan)
    target, _, number = plan.envelope.target.partition(" ")
    if not register or target.casefold() != register.casefold():
        return plan.envelope.target
    try:
        preview = json.loads(plan.envelope.preview)
    except ValueError:
        preview = None
    name = preview_texts.record_type(register, preview if isinstance(preview, dict) else {}, language)
    return f"{name} {number}" if number and number != "(new)" else name


def plan_action(plan, language):
    if plan.envelope.operation == "decide":
        return page_texts.translated(language, "approval.decide")
    return preview_texts.value(None, "action", plan.envelope.operation, language, connector=True)


_TOOL_NAME = re.compile(r"\b(?:find_records|describe_register|show_documents|download_file|find_report|run_report|"
                        r"product_help|plan_goods_receipt|plan_items|plan_contacts|plan_record_change|"
                        r"apply_approved|sign_out|open_settings)\b")


def _result_text(text):
    """Keep Books' reason when the tool advice follows it after a comma."""
    parts = []
    for sentence in re.split(r"(?<=[.!?])(?<!e\.g\.)\s+", text):
        if tool := _TOOL_NAME.search(sentence):
            reason = sentence[:tool.start()].rpartition(", ")[0]
            if not parts and reason:
                parts.append(reason + ".")
        else:
            parts.append(sentence)
    return " ".join(parts)


def reason_texts():
    """Only the sentences left after removing tool advice are shown on the page."""
    for kind, table in (("general", write_outcome.BOOKS_REFUSALS), ("field", write_outcome.FIELD_REFUSALS),
                        ("header", write_outcome.HEADER_REFUSALS), ("named", write_outcome.NAMED_FIELD)):
        for key, text in table.items():
            name = ".".join(key) if isinstance(key, tuple) else key
            if shown := _result_text(text.replace("%s", "{field}")):
                yield f"reason.{kind}.{name}", shown


def _reason(code, text, language):
    translations = page_texts.REASONS_ET if language == "et" else page_texts.TRANSLATIONS.get(language)
    if not translations:
        return text
    shown = _result_text(text)
    # A single Books error code can have explanations for several fields.
    parts = []
    for key, template in reason_texts():
        if key.split(".")[2] != code or key not in translations:
            continue
        pattern = re.escape(template).replace(re.escape("{field}"), r"(?P<field>[A-Za-z][A-Za-z0-9_]{0,40})")
        for match in re.finditer(pattern, shown):
            parts.append((match.start(), match.end(), translations[key].format(**match.groupdict())))
    result = ""
    pos = 0
    for start, end, value in sorted(parts, key=lambda part: (part[0], -part[1])):
        if start >= pos:
            result += shown[pos:start] + value
            pos = end
    return result + shown[pos:]


def render_outcome(outcome, register, language, copy, *, local=False, message=None, record_id=None):
    outcome = privacy.mask_private_keys(outcome)[0]
    register = outcome.get("register") or register
    if not local:
        outcome = _public_preview(outcome, register or "")
    summary = preview_texts.outcome_summary(outcome, register, language, record_id=record_id)
    parts = _page_start(language, copy["result"], local=local)
    if message:
        parts.append(_status(copy[message]))
    sentences = summary.splitlines()
    evidence = preview_texts.write_result(outcome, register, language, person=True)
    sentences += _evidence(evidence, register, language, copy)
    for bucket in ("created", "updated", "not_as_planned", "refused", "not_found_after_create", "unverified") if evidence.get("records_planned") else ():
        for row in evidence.get(bucket) or ():
            name = row.get("record_id") or preview_texts.record_place(row["record"], evidence["records_planned"])
            sentences += [f"{name}: {_result_text(text)}" for text in _evidence(row, register, language, copy)]
    for text in sentences:
        if text and (shown := _result_text(text)):
            parts.append(f"<p>{_text(shown)}</p>")
    return "".join(parts) + (_LOCAL_END if local else "</body></html>")


def _evidence(evidence, register, language, copy):
    sentences = []
    if (evidence.get("status") == write_outcome.REFUSED
            and evidence.get("proof") == write_outcome.MESSAGE_PROOF):
        if evidence.get("http_status") in (403, 405):
            sentences.append(page_texts.translated(language, "outcome.access",
                                                   (write_outcome.ACCESS_REFUSED, page_texts.ACCESS_REFUSED_ET)))
        elif register == "QTVc":
            sentences.append(page_texts.translated(language, "outcome.quotation"))      # the note is for the AI
    if fields := evidence.get("not_saved"):
        names = [f'{copy["line"]} {row["line"]} {row["field"]}' if "line" in row else row["field"]
                 for row in fields]
        sentences.append(", ".join(names))
    if fields := evidence.get("changed_after_write"):
        template = write_outcome.CHANGED_AFTER_WRITE.replace("%s", "{fields}")
        sentences.append(page_texts.translated(language, "outcome.changed",
                                               (template, page_texts.CHANGED_AFTER_WRITE_ET))
                         .format(fields=", ".join(fields)))
    for code, reason in (evidence.get("erp_explanations") or {}).items():
        sentences.append(_reason(code, reason or code, language))
    return sentences


def decision_status(plan, language):
    """Only the choice stored by the first click can be shown as selected."""
    key = "approval.you_approved" if plan._decision == "approve" else "approval.you_rejected"
    chosen = page_texts.translated(language, key).format(document=plan_target(plan, language).lower())
    progress = (page_texts.translated(language, "approval.selected") if plan.state == "approved"
                else page_texts.page_copy(language)["executing"])
    return f"{chosen} {progress}"


_DECISION_STYLE = (
    'button.approve[value="approve"]{color:#fff;background:#090C42;border:1px solid #090C42}'
    'button.approve.reject{color:#A1112E;background:#fff;border:1px solid #A1112E}'
    'button.approve.reject:hover{background:#FDEEF1}'
    'form.needs-ack:not(:has(input[name=ack]:checked)) button.approve.reject{opacity:1;'
    'color:#3A3D6B;background:#fff;border-color:#7D80A6}')


def render_plan(plan, path, *, language="en", copy=None, message=None, csrf=None, queued=(),
                refresh=None, who=(), valid_for="", blocked=None, decline_all=None, hosted=False, unfinished=None,
                company="", query_language=None):
    language = page_texts.language_or_default(language)
    copy = page_texts.page_copy(language) if copy is None else copy
    if plan.state == "done" and plan.outcome is not None:
        return render_outcome(plan.outcome, plan_register(plan), language, copy, local=not hosted,
                              message=message, record_id=plan.payload.get("record_id"))
    check_unfinished = unfinished is not None and csrf is not None and blocked is None
    deciding = plan.envelope.operation == "decide"
    title = page_texts.translated(language, "approval.decision_title") if deciding else copy["title"]
    if company:
        title += f" - {company}"
    parts = _page_start(language, title, refresh, form_referrer=hosted and csrf is not None,
                        local=not hosted,
                        extra_style=(_DECISION_STYLE if deciding else "") + (_UNFINISHED_STYLE if check_unfinished else ""))
    if message:
        alert = not hosted and (message in _APPROVAL_ALERTS or message.startswith("ack_required"))
        selected = deciding and plan._decision and message in ("approved", "hosted_approved", "executing")
        parts.append(_status(decision_status(plan, language) if selected else copy[message], alert=alert))
    if blocked is not None:
        parts.append(_status(blocked))
    if not hosted:
        parts.append('<div class="card">')
    if unfinished is not None:
        number = "one" if unfinished.count == 1 else "many"
        description = copy.get(f"unfinished_description_{unfinished.kind}_{number}",
                               copy["unfinished_description_unknown"])
        warning = copy["unfinished_write"].format(
            description=unfinished.description or description.format(count=unfinished.count),
            register=", ".join(unfinished.registers) or copy["unfinished_register_unknown"],
            time=unfinished.local_time or copy["unfinished_time_unknown"])
        parts.append(f'<section class="warning"><p>{_text(warning)}</p>')
        if check_unfinished:
            label = "<label>" if hosted else '<label class="tick">'
            parts.append(label + '<input type="checkbox" id="unfinished-checked" '
                         'form="approval-form" name="unfinished_checked" value="1"> '
                         f'{_text(copy["unfinished_checked"])}</label>')
        parts.append("</section>")
    envelope = plan.envelope
    if valid_for:
        parts.append(f"<p>{_text(valid_for)}</p>")
    if not deciding:
        parts.append(f'<h2>{_text(copy["fields"])}</h2>')
    # A private key can appear in an ordinary text field, too.
    register = None if envelope.kind == "record_change" else plan_register(plan)
    parts.extend(_preview(privacy.mask_key_text(envelope.preview)[0], copy, register=register,
                          language=language, deciding=deciding,
                          kind=envelope.kind, hide_secrets=hosted, pending=plan.state == "pending"))
    if not deciding and _changes_existing_record(envelope):
        parts.append(f'<p class="race">{_text(copy["race_gap"])}</p>')
    target = "chat_record" if language == "et" and not _changes_existing_record(envelope) else "target"
    parts.append("<dl>")
    for label, value in (("operation", plan_action(plan, language)),
                         (target, None if deciding else plan_target(plan, language)),
                         ("server", envelope.server), ("company", envelope.company),
                         ("books_user", envelope.books_user), *who):
        if value is not None and value != "":
            parts.append(f'<dt>{_text(copy[label])}</dt><dd>{_text(value)}</dd>')
    parts.append("</dl>")
    if csrf is not None and plan.state == "pending":
        path = escape(path)
        query = escape(language_query(query_language))
        show_ack = envelope.needs_ack and blocked is None
        form_class = ' class="needs-ack"' if show_ack else ""
        form_id = ' id="approval-form"' if check_unfinished else ""
        default_action = "approve" if blocked is None else "decline"
        picks = page_slots(plan) if blocked is None else []
        encoding = ' enctype="multipart/form-data"' if picks else ""
        hidden = (f'<input type="hidden" name="csrf" value="{escape(csrf)}">'
                  f'<input type="hidden" name="digest" value="{envelope.digest()}">')
        parts.append(f'<form{form_class}{form_id} method="post"{encoding} '
                     f'action="{path}/{default_action}{query}">{hidden}')
        if picks:
            hints = json.loads(envelope.preview)["attachments"]
            remaining = attachments.MAX_PLAN_BYTES - sum(s["size"] or 0 for s in plan.payload["attach"])
            parts.append(f'<p>{_text(copy["attachments_pick"])}</p>')
            parts.append(f'<p id="attachment-limit" role="alert" data-remaining="{remaining}" hidden>'
                         f'{_text(copy["attachments_limit"])}</p>')
            for i in picks:
                hint = privacy.mask_key_text(hints[i]["file_name"])[0]
                parts.append(f'<p><label>{_text(hint)} '
                             f'<input type="file" name="file_{i}" required style="max-width:100%">'
                             '<output style="display:block;overflow-wrap:anywhere"></output></label></p>')
        if check_unfinished:
            parts.append(f'<input type="hidden" name="unfinished_marker" '
                         f'value="{_text(unfinished.token)}">')
        if show_ack:
            kind = _ack_kind(envelope)
            label = "<label>" if hosted else '<label class="tick">'
            parts.append(f'<fieldset><legend>{_text(copy["ledger" + kind])}</legend>'
                         f'{label}<input type="checkbox" name="ack" value="1"> '
                         f'{_text(copy["ack" + kind])}</label></fieldset>')
        # CSS dims Approve until the tick. The server also requires the tick for keyboard submits.
        parts.append('<div class="buttons">')
        actions = [(default_action, default_action)]
        if blocked is None and deciding:
            actions = []
            for choice in ("approve", "reject"):
                caption = page_texts.translated(language, "approval." + choice)
                css = "approve" if choice == "approve" else "approve reject"
                if check_unfinished:
                    parts.append(f'<button type="submit" class="approve-disabled" disabled>{_text(caption)}</button>')
                    css += " approve-enabled"
                parts.append(f'<button type="submit" class="{css}" name="decision" value="{choice}" '
                             f'formaction="{path}/approve{query}">{_text(caption)}</button>')
        if blocked is None:
            actions.append(("decline", "decline"))
        if not hosted and (not deciding or queued):
            actions.append(("decline-all", "decline_all"))
        for action, label in actions:
            button_class = action
            caption = (page_texts.translated(language, "approval.close")
                       if action == "decline" and deciding else copy[label])
            if action == "approve" and plan.payload.get("auto_send"):
                caption = page_texts.translated(language, "approval.send_button")
            if action == "approve" and check_unfinished:
                parts.append(f'<button type="submit" class="approve-disabled" disabled>'
                             f'{_text(caption)}</button>')
                button_class += " approve-enabled"
            extra = ""
            if picks:
                extra = " disabled" if action == "approve" else ' form="decline-form"'
            parts.append(f'<button type="submit" class="{button_class}"{extra} '
                         f'formaction="{path}/{action}{query}">{_text(caption)}</button>')
        parts.append("</div></form>")
        if picks:
            # Declining must neither require nor upload a file.
            parts.append(f'<form id="decline-form" method="post" action="{path}/decline{query}">'
                         f'{hidden}</form><script>{_PICKER_SCRIPT}</script>')
    if decline_all is not None and (not deciding or queued):
        parts.append(_decline_all_form(*decline_all, copy))
    if not hosted:
        parts.append("</div>")
        if queued:
            parts.append('<div class="card">')
    parts.extend(_queued(queued, copy))
    if not hosted and queued:
        parts.append("</div>")
    return "".join(parts) + ("</body></html>" if hosted else _LOCAL_END)


# Preview keys shown in a block of their own; every key not drawn otherwise is in "details".
_WARNINGS = ("warning", "warnings")
_NOTES = ("confirm", "note")


def _changes_existing_record(envelope):
    """The race gap exists wherever an existing record is changed, whatever the label:
    OK-ing a document is a PATCH with operation "approve" (review M2)."""
    return envelope.operation != "create" and envelope.kind in ("record_change", "records") and (
        envelope.before != "" or any(write[0] == "PATCH" for write in envelope.writes))


def _scalar(value):
    if value is None:
        return ""
    if isinstance(value, bool):
        return "✓" if value else "–"
    # The form sends `a  b` byte for byte; HTML would show it as `a b`. Keep and mark the run
    # (Task 19 re-check MUST 5, PARTLY: interior spaces collapsed in table cells).
    return _SPACES.sub(lambda m: f'<span class="spaces">{m.group(0)}</span>', _text(value))


_SPACES = re.compile(r" {2,}")


def _value(value, depth=0):
    """Any JSON value as escaped HTML: a dict as a two-column table, a list item after item."""
    if isinstance(value, dict):
        if not value:
            return ""
        if depth > 4:
            return f"<pre>{_text(json.dumps(value, ensure_ascii=False))}</pre>"
        rows = "".join(f'<tr><th scope="row">{_text(k)}</th><td>{cell}</td></tr>'
                       for k, v in value.items() if (cell := _value(v, depth + 1)))
        return f'<table class="pairs">{rows}</table>' if rows else _text(json.dumps(value, ensure_ascii=False))
    if isinstance(value, list):
        if all(not isinstance(v, (dict, list)) for v in value):
            return ", ".join(_scalar(v) for v in value)
        return "".join(_value(v, depth + 1) for v in value)
    return _scalar(value)


def _blank(language):
    return page_texts.translated(language, "preview.blank")


def _field_table(fields, copy, register=None, language="en"):
    """Before and after per field, or the value a new record gets."""
    if not isinstance(fields, list) or not all(isinstance(f, dict) and "field" in f for f in fields):
        return _value(fields)
    changed = any("before" in f or "after" in f for f in fields)
    heads = ("field", "before", "after") if changed else ("field", "value")
    rows = []
    names = preview_texts.labels(register, (f["field"] for f in fields), language)
    for f, (field, caption) in zip(fields, names):
        values = [_value(_shown(register, field, f.get(h, ""), language)) for h in heads[1:]]
        rest = {k: v for k, v in f.items() if k not in heads}
        if changed:
            cells = "".join(f"<td>{value}</td>" for value in values)
            rows.append(f"<tr><td>{_value(caption)}</td>{cells}</tr>")
        else:
            # A blank value is sent as well, and can switch off what Books would fill in itself.
            cell = values[0] or _value(rest) or _blank(language)
            rows.append(f'<tr><th scope="row">{_value(caption)}</th><td>{cell}</td></tr>')
            if not values[0]:
                continue
        if rest:
            rows.append(f'<tr><td colspan="{len(heads)}">{_value(rest)}</td></tr>')
    head = "".join(f"<th>{_text(copy['col_' + h])}</th>" for h in heads)
    return f'<table class="fields"><tr>{head}</tr>{"".join(rows)}</table>'


def _preview_pairs(data, register, language, *, copy=None, batch=None, blanks=False, new_claim=False,
                   deciding=False):
    """One row per value. `blanks`: the fields go to Books as they are, so an empty one is shown."""
    rows = []
    for field, caption in preview_texts.labels(register, data, language, new_claim=new_claim):
        if deciding and field == "OKFlag":
            caption = page_texts.translated(language, "approval.confirmed_books")
        if field in ("matched_on", "vendor_matched_on"):    # for the AI, as in the chat preview
            continue
        item = data[field]
        record_list = ((batch is not None and field in (batch, "refused", "already"))
                       or (register == "PUVc" and field == "already_received"))
        if record_list and isinstance(item, list) and all(isinstance(record, dict) for record in item):
            cell = "".join(_preview_pairs(record, register, language, copy=copy)
                           for record in item)
        elif copy is not None and batch is None and field == "fields":
            cell = _field_table(item, copy, register, language)
        elif field == "also_on" and isinstance(item, list):
            cell = "<ul>" + "".join(f"<li>{_text(code)}</li>" for code in item) + "</ul>"
        else:
            cell = _value(_shown(register, field, item, language))
        if cell := cell or (_blank(language) if blanks and item == "" else ""):
            rows.append(f'<tr><th scope="row">{_text(caption)}</th><td>{cell}</td></tr>')
    return f'<table class="pairs">{"".join(rows)}</table>' if rows else ""


def _named_fields(data):
    fields = data.get("fields", ())
    if not (data.get("contact_name") or data.get("item_name")):
        return fields
    names = {"CustCode": "contact_name", "VECode": "contact_name", "CUCode": "contact_name",
             "ArtCode": "item_name"}
    shown = []
    for field in fields:
        shown.append(field)
        key = names.get(field["field"])
        if name := data.get(key):
            shown.append({"field": key, "value": name})
    return shown


def _lines(lines, copy, register, language, item_names, prices, *, blanks=False, new_claim=False):
    parts = []
    for number, line in enumerate(lines, 1):
        if not isinstance(line, dict):
            parts.append(f"<p>{_value(line)}</p>")
            continue
        title = f'{_text(copy["line"])} {_text(line.get("line", number))}'
        if line.get("new_line"):
            title += f' ({_text(copy["new_line"])})'
        parts.append(f"<h3>{title}</h3>")
        if "fields" in line:
            parts.append(_field_table(line["fields"], copy, register, language))
        flat = {k: v for k, v in line.items() if k not in ("line", "new_line", "fields", "line_now")}
        parts.append(_preview_pairs(flat, register, language, blanks=blanks, new_claim=new_claim))
        if name := item_names.get(str(line.get("line", number))):
            parts.append(_preview_pairs({"item_name": name}, register, language))
        if price := prices.get(str(line.get("line", number))):
            parts.append(_preview_pairs({"expected_price": price}, register, language))
        if isinstance(line.get("line_now"), dict) and line["line_now"]:
            now = _preview_pairs(line["line_now"], register, language)
            parts.append(f'<details class="line-now"><summary>{_text(copy["line_now"])}</summary>'
                         f'{now}</details>')
        elif "line_now" in line:
            parts.append(_value({"line_now": line["line_now"]}))
    return parts


def _row_table(lines, copy, register, language):
    """The rows as ONE table with a column per field."""
    columns = list(dict.fromkeys(key for line in lines.values() for key in line))
    labels = preview_texts.labels(register, columns, language)
    head = f'<th>{_text(copy["line"])}</th>' + "".join(
        f"<th>{_text(caption)}</th>" for _, caption in labels)
    rows = "".join(
        f"<tr><td>{_text(number)}</td>"
        + "".join(f"<td>{_value(_shown(register, c, line.get(c, ''), language))}</td>"
                  for c in columns) + "</tr>"
        for number, line in lines.items())
    return f'<div class="scroll"><table class="grid"><tr>{head}</tr>{rows}</table></div>'


def _document_now(document, copy, register, language, *, deciding=False):
    """The whole record as it is now (the plan's fingerprint covers all of it), folded: the header
    one field per row, the lines ONE table with a column per field (Task 33 run, 2026-11-23:
    tables in tables were unreadable). None when the shape is not the planner's."""
    if not isinstance(document, dict) or set(document) != {"header", "lines"}:
        return None
    header, lines = document["header"], document["lines"]
    if not isinstance(header, dict) or not isinstance(lines, dict) or not all(
            isinstance(line, dict) for line in lines.values()):
        return None
    parts = [f'<details class="document-now"><summary>{_text(copy["document_now"])}</summary>']
    if header:
        parts.append(_preview_pairs(header, register, language, deciding=deciding))
    if lines:
        parts.append(_row_table(lines, copy, register, language))
    parts.append("</details>")
    return "".join(parts)


def _ack_kind(envelope) -> str:
    """"_payment" for a payment's approval (its tick names the payment, not the ledger), else
    "". Read from the preview's register; anything unreadable keeps the ledger text."""
    from .changes import PAYMENT_REGISTERS
    try:
        register = json.loads(envelope.preview).get("register", "")
    except (ValueError, AttributeError):
        return ""
    return "_payment" if str(register).casefold() in PAYMENT_REGISTERS else ""


def _public_preview(value, register):
    if isinstance(value, dict):
        return {key: _public_preview(item, register) for key, item in value.items()
                if not privacy.is_secret_field(key, register=register)}
    if isinstance(value, list):
        return [_public_preview(item, register) for item in value if not (
            isinstance(item, dict) and privacy.is_secret_field(item.get("field"), register=register))]
    return value


def _person_warnings(data):
    for key in _WARNINGS:
        if warning := data.get(key):
            yield from warning if isinstance(warning, list) else (warning,)


def _warning_fields(warning, register, language):
    fields = {key: value for key, value in warning.items() if key != "why"}
    if "field" in fields:
        fields["field"] = preview_texts.label(register, fields["field"], language)
    return fields


def _preview(text, copy, *, register=None, language="en", kind="", hide_secrets=False, pending=True,
             deciding=False):
    return _with_connector_names(kind in _CONNECTOR_KINDS, _preview_drawn, text, copy, register=register,
                                 language=language, kind=kind, hide_secrets=hide_secrets, pending=pending,
                                 deciding=deciding)


def _decision_amount(data, register, language):
    """The party and amount shown both on the page and in the plan summary."""
    header = data["document_now"]["header"]
    supplier = register in ("VIVc", "POVc", "PUVc")
    names = ("VEName", "Addr0", "VECode") if supplier else ("Addr0", "CustName", "CustCode")
    party = next((key for key in names if header.get(key, "").strip()), None)
    total = {"VIVc": "PayVal", "PUVc": "TotUPrice"}.get(register, "Sum4")
    if party:
        field = party if party.endswith("Code") else "VEName" if supplier else "CustName"
        yield preview_texts.label(register, field, language), header[party]
    if header.get(total, "").strip():
        label = preview_texts.label(register, "total" if register == "PUVc" else total, language)
        yield label, f'{header[total]} {header.get("CurncyCode", "")}'.rstrip()


def _decision_preview(data, copy, register, language):
    document = data["document_now"]
    head = document["header"]
    name = preview_texts.record_type(register, data, language)
    rows = {copy["chat_record"]: f'{name} {data["record_id"]}'}
    rows.update(_decision_amount(data, register, language))
    date = {"QTVc": "QTDate", "ORVc": "OrdDate", "POVc": "TransDate", "PUVc": "TransDate"}.get(register, "InvDate")
    fields = [date, "ValidUntilDate" if register == "QTVc" else "DueDate"]
    if register == "VIVc":
        fields.append("InvoiceNr")
    elif register == "PUVc":
        fields.append("EXCVEInvoiceNr")
    elif register != "POVc":
        fields.extend(("CustOrdNr", "RefStr"))
    for field in (*fields, "InvComment" if register == "IVVc" else "Comment"):
        if head.get(field, "").strip():
            label = "OrdDate" if register == "POVc" and field == "TransDate" else field
            rows[preview_texts.label(register, label, language)] = head[field]
    rows[page_texts.translated(language, "approval.decide_as")] = data["approval_person"]
    if data["approval_people"]:
        rows[page_texts.translated(language, "approval.people")] = data["approval_people"]
    if data["approval_files"]:
        rows[page_texts.translated(language, "preview.attachments")] = data["approval_files"]
    return [_value(rows), _document_now(document, copy, register, language, deciding=True),
            *_warning_section(data, copy, register, language)]


def _preview_drawn(text, copy, *, register=None, language="en", kind="", hide_secrets=False, pending=True,
                   deciding=False):
    """Render the stored preview as escaped tables and blocks, omitting empty values and internal keys."""
    try:
        data = json.loads(text)
    except ValueError:
        data = None
    if not isinstance(data, dict):
        return [f"<pre>{_text(text)}</pre>"]
    if hide_secrets:
        data = _public_preview(data, data.get("register", ""))
    # The pending note includes the attachment summary. Approved pages omit that note.
    picked = (not pending and any(item["route"] == "page" and item["kb"] is not None
                                  for item in data.get("attachments", ())))
    summary = preview_texts._attachment_summary(data, language) if picked else None
    register = register or data.get("register")
    if kind == "records":
        return _records_drawn(data, copy, register, language, hide_secrets, pending)
    data = preview_texts.project(data, language)
    if deciding:
        return _decision_preview(data, copy, register, language)
    parts, details, document = [], {}, None
    has_register = isinstance(register, str) and bool(register)
    if has_register:
        record_type = preview_texts.record_type(register, data, language)
        parts.append(f'<table class="pairs"><tr><th scope="row">{_text(copy["record_type"])}</th>'
                     f'<td>{_value(record_type)}</td></tr></table>')
    for key, value in data.items():
        if (key in ("status", "contact_name", "payer_name", "item_name", "item_names", "expected_prices", "correlation")
                or key in _WARNINGS or key in _NOTES or key == "claim_sources"
                or (key == "register" and has_register)):
            continue
        if key == "fields":
            parts.append(_field_table(_named_fields(data), copy, register, language))
        elif key == "lines" and isinstance(value, list) and value:
            parts.append(f'<h2>{_text(copy["lines"])}</h2>')
            parts.extend(_lines(value, copy, register, language, data.get("item_names", {}), data.get("expected_prices", {}),
                                blanks=kind == "record_change",
                                new_claim=register == "ExpVc" and data.get("action") == "create"))
        elif key in ("approval_person", "approval_people", "approval_files"):
            caption = {"approval_person": comparison_texts.say(language, "cmp.approval.person"),
                       "approval_people": page_texts.translated(language, "approval.people"),
                       "approval_files": page_texts.translated(language, "preview.attachments")}[key]
            parts.append(f"<h2>{_text(caption)}</h2>{_value(value) or '–'}")
        elif key == "price_note":
            parts.append(f"<p>{_value(value)}</p>")
        elif key == "price_terms":              # what the price above is in
            parts.append(_preview_pairs(value, register, language))
        elif key == "document_now" and (drawn := _document_now(
                value, copy, register, language, deciding=deciding)) is not None:
            document = drawn
        else:
            details[key] = value
    if document:
        parts.append(document)
    if details:
        parts.append(f'<h2>{_text(copy["details"])}</h2>')
        if kind in ("items", "contacts"):
            parts.append(_preview_pairs(details, register, language, copy=copy, batch=kind))
        else:
            # A record change's top-level details (action, record_id) are the connector's own.
            parts.append(_with_connector_names(True, _preview_pairs, details, register, language))
    parts.extend(_warning_section(data, copy, register, language))
    notes = list(data.get("claim_sources", ())) if pending else []
    notes += [data[k] for k in _NOTES if data.get(k) and (pending or k != "note")]
    if summary:
        notes.append(summary)
    if notes:
        parts.append('<section class="confirm">'
                     + "".join(f"<p>{_value(n)}</p>" for n in notes) + "</section>")
    return parts


def _warning_section(data, copy, register, language):
    warnings = list(_person_warnings(data))
    if not warnings:
        return []
    parts = [f'<section class="warning" role="note"><h2>{_text(copy["warning"])}</h2>']
    for warning in warnings:
        if isinstance(warning, dict) and "why" in warning:
            parts.append(f"<p>{_value(warning['why'])}</p>")
            parts.append(_preview_pairs(_warning_fields(warning, register, language), register, language))
        else:
            parts.append(f"<p>{_value(warning)}</p>")
    return [*parts, "</section>"]


def _records_drawn(data, copy, register, language, hide_secrets, pending):
    """Every record in full under its number, drawn as the preview of one record is."""
    shown = preview_texts.project(dict(data, records=None), language)
    parts = [f'<p class="records"><strong>{_text(shown["title"])}</strong></p>']
    prices = _only_prices(data["records"])
    if prices:
        parts += _price_table(data["records"], copy, register, language)
    for heading, record in () if prices else _record_headings(data, register, language):
        parts.append(f'<h2 class="record">{_text(heading)}</h2>')
        if "document_now" in record:            # an invoice to confirm: the title says what is done to all of them
            shown_now = preview_texts.invoice_digest(record["document_now"], register)
            parts.append(_preview_pairs(shown_now["header"], register, language))
            if shown_now["lines"]:
                parts.append(_row_table(shown_now["lines"], copy, register, language))
            parts.append(_document_now(record["document_now"], copy, register, language))
            parts.extend(_warning_section(preview_texts.project(record, language), copy, register, language))
            continue
        parts.extend(_preview_drawn(json.dumps(record), copy, register=register, language=language,
                                    kind="record_change", hide_secrets=hide_secrets, pending=pending))
    if note := shown.get("price_note"):
        parts.append(f"<p>{_text(note)}</p>")
    parts.extend(_warning_section(shown, copy, register, language))
    if pending:
        parts.append(f'<section class="confirm"><p>{_text(shown["note"])}</p></section>')
    return parts


def _only_prices(records):
    return bool(records) and all(_identity(record)[1] and set(record) <= {"register", "record_id", "identity", "fields", "warnings"} for record in records)


def _alike(identities):
    """What all the prices belong to: said once."""
    return {k: v for k, v in identities[0].items() if k not in _ITEM and all(i.get(k) == v for i in identities)}


def _price_table(records, copy, register, language):
    """One row for one price, as the chat has one line for it. The name is last: on a phone the prices must be in sight."""
    identities = [_identity(record)[1] for record in records]
    same = _alike(identities)
    columns = [k for k in dict.fromkeys(k for i in identities for k in i) if k not in same]
    first = [c for c in columns if c in _ITEM[:2]]
    last = sorted((c for c in columns if c not in first), key=lambda c: c in _ITEM)
    captions = dict(preview_texts.labels(register, [*first, *last], language))
    heads = ["", *(captions[c] for c in first), copy["col_before"], copy["col_after"], *(captions[c] for c in last)]
    rows, warned = [], []
    for number, (record, identity) in enumerate(zip(records, identities), 1):
        change, = record["fields"]
        cells = [str(number), *(_value(_shown(register, c, identity.get(c, ""), language)) for c in first),
                 *(_value(_shown(register, change["field"], change.get(when, ""), language)) for when in ("before", "after")),
                 *(_value(_shown(register, c, identity.get(c, ""), language)) for c in last)]
        rows.append("<tr>" + "".join(f"<td>{cell}</td>" for cell in cells) + "</tr>")
        own = preview_texts.project(record, language)
        warned += [f"{number}. {next(iter(identity.values()))}: {warning}" for warning in _person_warnings(own)]
    return [*([_preview_pairs(same, register, language)] if same else ()),
            f'<div class="scroll"><table class="grid prices"><tr>{"".join(f"<th>{_text(h)}</th>" for h in heads)}</tr>{"".join(rows)}</table></div>',
            *_warning_section({"warnings": warned}, copy, register, language)]


def _identity(record):
    """What an existing record is known by (its list, code and name), apart from the rest of its preview."""
    identity = record.get("identity", {})
    hidden = ("identity", "record_id") if identity else ()
    return {key: value for key, value in record.items() if key not in hidden}, identity


def _record_headings(data, register, language):
    name = preview_texts.record_type(register, {}, language)
    for number, record in enumerate(data["records"], 1):
        place = preview_texts.record_place(number, len(data["records"]))
        if "document_now" in record:            # an existing document is known by its number
            yield f"{preview_texts.record_type(register, record, language)} {record['record_id']} ({place})", record
        else:
            yield f"{name} {place}", record


_CHAT_ESCAPES = {
    ord(char): chr(92) + f"u{ord(char):04x}"
    for char in "<>\u0085\u2028\u2029\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069"
}


def _chat_value(value):
    # Keep a field on its own line even if its value contains markup or a line break. Text is
    # shown as written (opus review of d341919: no JSON escapes the person would misread);
    # only control and direction characters are made visible.
    if isinstance(value, str):
        # Every control and format character (C0, C1, zero-width, direction marks, BOM, soft
        # hyphen) is shown as its code (Sol recheck of ca80413).
        return "".join((chr(92) + f"u{ord(char):04x}" if ord(char) <= 0xFFFF
                        else chr(92) + f"U{ord(char):08x}")
                       if unicodedata.category(char) in ("Cc", "Cf") else char
                       for char in value).translate(_CHAT_ESCAPES)
    return json.dumps(value, ensure_ascii=False).translate(_CHAT_ESCAPES)


def _chat_preview_value(register, field, value, language):
    return _chat_value(_shown(register, field, value, language))


def _chat_pairs(data, register, language, *, new_claim=False):
    for field, caption in preview_texts.labels(register, data, language, new_claim=new_claim):
        value = data[field]
        entries = value if field == "also_on" and isinstance(value, list) else (value,)
        for entry in entries:
            yield f"{_chat_value(caption)}: {_chat_preview_value(register, field, entry, language)}"


def _chat_fields(fields, register, language):
    names = preview_texts.labels(register, (f["field"] for f in fields), language)
    for row, (field, caption) in zip(fields, names):
        name = _chat_value(caption)
        if "before" in row or "after" in row:
            before, after = (_chat_preview_value(register, field, row.get(key, ""), language)
                             for key in ("before", "after"))
            yield f"{name}: {before} → {after}"
        elif "value" in row:
            yield f"{name}: {_chat_preview_value(register, field, row['value'], language)}"
        for key, value in row.items():
            if key not in ("field", "value", "before", "after", "personal"):
                yield f"  {name} ({key}): {_chat_value(value)}"


_CHAT_PARTY_FIELDS = ("CustCode", "CustName", "Addr0", "VECode", "VEName", "CUCode", "CUName")
_CHAT_DOCUMENT_FIELDS = (
    *_CHAT_PARTY_FIELDS, "Sum4", "PayVal", "CurPayVal", "RecVal", "BaseSum4",
    "CurncyCode", "InvDate", "OrdDate", "ShipDate", "TransDate", "PayDate",
)
_CHAT_EXPENSE_PARTY_FIELDS = ("Person", "Name")
_CHAT_EXPENSE_FIELDS = (*_CHAT_EXPENSE_PARTY_FIELDS, "PayVal", "TransDate", "CurncyCode")
_CHAT_ACTIVITY_FIELDS = ("CUCode", "CUName", "ActType", "TransDate", "StartTime", "Comment")
_CHAT_PAYMENT_ROW_FIELDS = (
    *_CHAT_PARTY_FIELDS, "VISerNr", "InvoiceNr", "RecVal", "CurncyCode", "BankVal", "BankCurncy",
)


_CHAT_ROWS = 40         # of one invoice to confirm; the texts of the rows are left out first
_CHAT_AMOUNT_FIELDS = ("Sum4", "PayVal", "CurPayVal", "RecVal", "BaseSum4", "BankVal")


def _chat_text_fields(values: dict, shown: tuple) -> set:
    return {key for key in shown if isinstance(values.get(key), str) and values[key].strip()}


def _chat_names(values: dict, shown: tuple, party_fields=_CHAT_PARTY_FIELDS) -> bool:
    """A party with a non-blank text value AND an amount that reads as a non-zero number, in this
    one dict and among the fields the summary SHOWS for it (Sol review of 14e0151: pooled names,
    "0" and blanks passed; Sol recheck of c2efbaa: a header BankVal or a row PayVal qualified
    without being shown)."""
    party = bool(_chat_text_fields(values, shown).intersection(party_fields))
    for key in _CHAT_AMOUNT_FIELDS:
        if key not in shown or not isinstance(values.get(key), (str, int, float)):
            continue
        try:
            amount = float(str(values.get(key) or "").strip().replace(",", "."))
        except ValueError:
            continue
        if amount == amount and amount not in (0.0, float("inf"), float("-inf")):
            return party
    return False


def _chat_document_now(document, register, copy, language):
    """Identify the existing record being approved using the fields shown in the summary.
    Activities need a customer or comment, a type, and a date. Other documents need a party
    and amount in the header or together on every payment row. Otherwise the browser page
    shows the whole record for approval (opus recheck of 0259f3f: a yes to "OKFlag: 0 -> 1"
    alone; Sol review of 14e0151)."""
    from .changes import PAYMENT_REGISTERS

    if not isinstance(document, dict) or set(document) != {"header", "lines"}:
        return None
    header, lines = document["header"], document["lines"]
    if not isinstance(header, dict) or not isinstance(lines, dict) or not all(
            isinstance(row, dict) for row in lines.values()):
        return None
    register = register.casefold()
    payment = register in PAYMENT_REGISTERS
    shown = _CHAT_DOCUMENT_FIELDS
    if register == "expvc":
        shown = _CHAT_EXPENSE_FIELDS
        if not _chat_names(header, shown, _CHAT_EXPENSE_PARTY_FIELDS):
            return None
    elif register == "actvc":
        shown = _CHAT_ACTIVITY_FIELDS
        text_fields = _chat_text_fields(header, shown)
        if not (text_fields.intersection(("CUCode", "CUName", "Comment"))
                and {"ActType", "TransDate"} <= text_fields):
            return None
    elif register == "puvc":
        # Many receipts wait for their prices, and some have no supplier. The goods and the date say what is confirmed.
        shown = (*_CHAT_DOCUMENT_FIELDS, "PONr", "Location")
        if not (str(header.get("TransDate") or "").strip() and any(row.get("ArtCode") and row.get("Quant") for row in lines.values())):
            return None
    elif not (_chat_names(header, shown) or (payment and lines and all(
            _chat_names(row, _CHAT_PAYMENT_ROW_FIELDS) for row in lines.values()))):
        return None
    evidence = {key: value for key, value in header.items() if key in shown and str(value or "").strip()}
    parts = list(_chat_pairs(evidence, register, language))
    if payment:
        # OPVc can carry the supplier and bank amount only on the payment row.
        for number, row in lines.items():
            parts.append(f"{copy['line']} {_chat_value(number)}")
            evidence = {key: value for key, value in row.items()
                        if key in _CHAT_PAYMENT_ROW_FIELDS and str(value or "").strip()}
            parts.extend(_chat_pairs(evidence, register, language))
    return parts


def _pure_approval(envelope, data) -> bool:
    """An existing record whose only change is its approval field(s): no other header field and
    no line. A create that approves, or an edit made together with the approval, would be
    judged on values the write itself changes, so it is approved on the browser page only
    (Sol review of 14e0151, MUST 1 and 2)."""
    from .changes import approval_fields

    if not data.get("record_id") or data.get("lines"):
        return False
    fields = data.get("fields")
    if not isinstance(fields, list) or not fields:
        return False
    allowed = set(approval_fields(data.get("register")))
    return all(isinstance(field, dict) and str(field.get("field", "")).casefold() in allowed
               for field in fields)


def chat_confirmation(envelope, register, language, *, company="", for_approval=True):
    def text(item_names, most=_CHAT_ROWS):
        return _with_connector_names(envelope.kind in _CONNECTOR_KINDS, _chat_confirmation_text, envelope, register,
                                     language, company=company, for_approval=for_approval, item_names=item_names, most=most)

    full = text(True)
    # A long document keeps its summary: the item names give way first, then the last rows of an invoice (the page shows them).
    for shorter in ((False, _CHAT_ROWS), (False, 15)):
        if full and len(full) > 2900:
            full = text(*shorter)
    return full


_ITEM = ("Code", "ArtCode", "Name", "item_name")


def _price_lines(records, register, language, copy):
    """One line for one price, so a person can read many of them. What is the same for all of them is said once, above."""
    identities = [_identity(record)[1] for record in records]
    same = _alike(identities)
    yield from _chat_pairs({k: v for k, v in same.items() if k != "PLCode"}, register, language)       # the title names the one price list
    yield ""
    for number, (record, identity) in enumerate(zip(records, identities), 1):
        code, *name = [_chat_value(identity[k]) for k in _ITEM if identity.get(k)]
        more = "; ".join(_chat_pairs({k: v for k, v in identity.items() if k not in same and k not in _ITEM}, register, language))
        values = "; ".join(line.partition(": ")[2] for line in _chat_fields(record["fields"], register, language))
        yield f"{number}. {', '.join([code + (f' ({more})' if more else ''), *name])}: {values}"       # the name last: Books' own text
        yield from (f"   {copy['warning']}: {_chat_value(warning)}" for warning in _person_warnings(preview_texts.project(record, language)))


_NO_LINKS = preview_texts.message("conversion_links", deliveries="–", invoices="–")


def _fields_of(part):
    return {field["field"]: field["value"] for field in part["fields"]}


def _supplier_head(head, register, language, between):
    """The currency is beside the total and the supplier's name beside its code, so that ten fit in the chat."""
    pairs = dict(zip(head, _chat_pairs(head, register, language)))
    for field, beside, sign in (("CurncyCode", "PayVal", " "), ("CurncyCode", "total", " "), ("VEName", "VECode", ", ")):
        if field in pairs and beside in pairs:
            pairs[beside] += sign + _chat_value(head[field])
            del pairs[field]
    return between.join(pairs.values())


def _bill_lines(head, rows, register, language, item_names, between):
    """A purchase invoice in one line, and one line for each cost row: "- 4000, Objects 02: 10.00, text"."""
    yield _supplier_head(head, register, language, between)
    for row in rows:
        value = {k: _chat_preview_value(register, k, v, language) for k, v in row.items()}
        what = [value["AccNumber"]] if "AccNumber" in value else []
        what += [f"{_chat_value(preview_texts.label(register, k, language))} {value[k]}" for k in ("Objects", "Item") if k in value]
        if "Item" in value and "qty" in value:
            what[-1] += f" × {value['qty']}"
        text = [value["Comment"]] if "Comment" in value and (item_names or not what) else []          # last: Books' own text
        yield "- " + ", ".join(filter(None, (": ".join(filter(None, (", ".join(what), value.get("Sum", "")))), *text)))


def _row_lines(rows, register, language, item_names):
    """One line for each row of a sales invoice, delivery or goods receipt: "- 2 × 10.00 = 20.00: code, name". The name last:
    Books' own text."""
    for row in rows:
        value = {k: _chat_preview_value(register, k, v, language) for k, v in row.items()}
        price = value.get("Price", value.get("UPrice"))
        amounts = value.get("Quant", "") + (f" × {price}" if price is not None else "") + (
            f" − {value['vRebate']} %" if "vRebate" in value else "") + (f" = {value['Sum']}" if "Sum" in value else "")
        more = ("ordered", "received", *(("Location", "PONr") if register == "PUVc" else ()))
        if so_far := [f"{_chat_value(preview_texts.label(register, k, language))} {value[k]}" for k in more if k in value]:
            amounts += f" ({', '.join(so_far)})"
        names = [value[k] for k in ("ArtCode", "Spec") if k in value and (item_names or k == "ArtCode" or "ArtCode" not in value)]
        yield "- " + ": ".join(filter(None, (amounts, ", ".join(names))))


def _invoice_lines(head, rows, register, language, item_names, between="; "):
    if register == "VIVc":
        return [*_bill_lines(head, rows, register, language, item_names, between)]
    return [_supplier_head(head, register, language, between) if register == "PUVc" else between.join(_chat_pairs(head, register, language)),
            *_row_lines(rows, register, language, item_names)]


def _short_lines(envelope, data, register, language, copy, *, for_approval, item_names):
    """Each invoice to confirm or delivery to make: one line with what it is and for whom, and one line for each row, so
    that ten fit in the chat. None = one of the invoices does not say enough for a yes in the chat, by the same rule as for one."""
    parts = []
    for heading, record in _record_headings(data, register, language):
        if "document_now" not in record:
            head, rows = _fields_of(record), [_fields_of(line) for line in record["lines"]]
        elif for_approval and not (_pure_approval(envelope, record)
                                   and _chat_document_now(record["document_now"], register, copy, language)):
            return None
        else:
            shown = preview_texts.invoice_digest(record["document_now"], register)
            head, rows = shown["header"], shown["lines"].values()
        parts += ["", heading, *_invoice_lines(head, rows, register, language, item_names)]
        said = [w for w in record.get("warnings", ()) if w != _NO_LINKS]
        parts += [f"{copy['warning']}: {_chat_value(warning)}"
                  for warning in _person_warnings(preview_texts.project(dict(record, warnings=said), language))]
    return parts


def _chat_records(envelope, data, register, language, *, for_approval, item_names):
    """Every record in full under its number, as the text of one record is."""
    copy = page_texts.page_copy(language)
    shown = preview_texts.project(dict(data, records=None), language)
    parts = [_chat_value(shown["title"])]
    prices = _only_prices(data["records"])
    if prices:
        parts += _price_lines(data["records"], register, language, copy)
    confirming = envelope.needs_ack
    short = confirming or register in ("SHVc", "PUVc")
    if short:
        lines = _short_lines(envelope, data, register, language, copy, for_approval=for_approval, item_names=item_names)
        if lines is None:
            return None
        parts += lines
    for heading, record in () if prices or short else _record_headings(data, register, language):
        record, identity = _identity(record)
        single = replace(envelope, kind="record_change", operation="create", preview=json.dumps(record))
        parts += ["", heading, *_chat_pairs(identity, register, language), _chat_confirmation_text(single, register, language, company="", for_approval=for_approval,
                                                       item_names=item_names, headed=True)]
    parts += ["", *([copy["race_gap"]] if _changes_existing_record(envelope) else ()),
              *(_chat_value(shown[key]) for key in ("price_note", "note") if key in shown),
              *(f"{copy['warning']}: {_chat_value(warning)}" for warning in _person_warnings(shown)),
              *([copy["chat_warning" + _ack_kind(envelope)]] if confirming else ())]
    return "\n".join(parts)


def _chat_confirmation_text(envelope, register, language, *, company, for_approval, item_names, headed=False, most=_CHAT_ROWS):
    """Summarise the stored preview and identify the existing document being approved."""
    try:
        data = json.loads(envelope.preview)
    except ValueError:
        return None
    if not isinstance(data, dict) or not register:
        return None
    _, keys = privacy.mask_private_keys(data)
    if keys:
        return None

    language = page_texts.language_or_default(language)
    copy = page_texts.page_copy(language)
    display = preview_texts.project(data, language)
    parts = []
    if company:
        parts.append(f"{copy['company']}: {_chat_value(company)}")
    if envelope.kind == "records":
        text = _chat_records(envelope, data, register, language, for_approval=for_approval, item_names=item_names)
        return None if text is None else "\n".join([*parts, text])
    if not headed:                              # one of several records has its own heading
        record_type = preview_texts.record_type(register, data, language)
        parts.append(f"{copy['record_type']}: {_chat_value(record_type)}")
    if envelope.kind in ("items", "contacts"):
        for record in data[envelope.kind]:
            parts.append(f"{copy['chat_record']}: {_chat_value(record['code'])}")
            # A role-only change still identifies the existing contact (reviews of contacts and
            # d341919).
            details = {key: value for key, value in record.items()
                       if key not in ("code", "fields") and value != ""}
            parts.extend(_chat_pairs(details, register, language))
            if "fields" in record:
                parts.extend(_chat_fields(record["fields"], register, language))
    elif envelope.kind == "goods_receipt":
        # The lines give the quantities and any earlier receipts are named in the warning.
        details = {key: value for key, value in data.items()
                   if key not in (*_WARNINGS, *_NOTES, "status", "register", "lines", "already_received",
                                  "will_change_stock_by", "correlation", "vendor_matched_on")
                   and value != ""}
        parts.extend(_chat_pairs(details, register, language))
    elif envelope.kind == "record_change":
        if not headed:
            record = data.get("record_id") or copy["chat_new_record"]
            parts.append(f"{copy['chat_record']}: {_chat_value(record)}")
        if register == "IVVc" and any(f.get("field") == "ClientContact" for f in data.get("fields", ())):
            current = data.get("document_now", {}).get("header", {})
            if current.get("OKFlag") == "1":
                parts.extend(_chat_pairs({k: current[k] for k in ("CustCode", "Addr0", "CustName") if current.get(k)},
                                         register, language))
        parts.extend(_chat_fields(_named_fields(display), register, language))
        parts.extend(_chat_pairs(data.get("price_terms", {}), register, language))
        if envelope.operation == "decide" and not for_approval:
            parts.extend(f"{label}: {_chat_value(value)}" for label, value in _decision_amount(display, register, language))
        elif envelope.operation == "approve" or envelope.needs_ack:
            # Chat approval requires an existing record identified by the summary and changing
            # only its approval fields. The browser page shows the whole record for the rest.
            digest = (_chat_document_now(data.get("document_now"), register, copy, language)
                      if _pure_approval(envelope, data) else None)
            if digest is None and for_approval:
                return None
            if digest and register in ("IVVc", "VIVc", "PUVc"):         # as each of several: what it is, for whom and its rows
                shown = preview_texts.invoice_digest(data["document_now"], register)
                rows = list(shown["lines"].values())
                digest = _invoice_lines(shown["header"], rows[:most], register, language, item_names, between="\n")
                if len(rows) > most:
                    digest.append("- " + comparison_texts.say(language, "cmp.goods.more", n=len(rows) - most))
            parts.extend(digest or ())
    else:
        return None

    if envelope.kind in ("record_change", "goods_receipt"):
        for number, line in enumerate(data.get("lines", ()), 1):
            title = f"{copy['line']} {_chat_value(line.get('line', number))}"
            if line.get("new_line"):
                title += f" ({copy['new_line']})"
            parts.append(title)
            parts.extend(_chat_fields(line.get("fields", ()), register, language))
            details = {key: value for key, value in line.items()
                       if key not in ("line", "new_line", "fields", "line_now")
                       and (envelope.kind != "goods_receipt"
                            or (key != "matched_on" and value not in (None, "")))}
            parts.extend(_chat_pairs(details, register, language,
                                     new_claim=register == "ExpVc" and data.get("action") == "create"))
            if item_names and (name := data.get("item_names", {}).get(str(line.get("line", number)))):
                parts.extend(_chat_pairs({"item_name": name}, register, language))
            if (price := data.get("expected_prices", {}).get(str(line.get("line", number)))):
                parts.extend(_chat_pairs({"expected_price": price}, register, language))
        for key in ("rows_total", "expected_total"):
            if key in data:
                parts.extend(_chat_pairs({key: data[key]}, register, language))
        if "price_note" in display:
            parts.append(_chat_value(display["price_note"]))
    if not headed and _changes_existing_record(envelope):
        parts.append(copy["race_gap"])
    parts.extend(_chat_value(source) for source in display.get("claim_sources", ()))
    if note := display.get("note"):
        parts.append(_chat_value(note))
    # Keep the ledger warning next to the acknowledgement when a check failed.
    if (envelope.needs_ack and isinstance(display.get("warning"), str)
            and preview_texts.message("approval.unknown") in data.get("warnings", ())):
        display = dict(display, warning=[*display["warnings"], display["warning"]], warnings=[])
    for warning in _person_warnings(display):
        if isinstance(warning, dict) and "why" in warning:
            parts.append(f"{copy['warning']}: {_chat_value(warning['why'])}")
            parts.extend(_chat_pairs(_warning_fields(warning, register, language), register, language))
        else:
            parts.append(f"{copy['warning']}: {_chat_value(warning)}")
    if envelope.kind in ("items", "contacts") and (refused := display.get("refused")):
        parts.append(f"{preview_texts.label(register, 'refused', language)}:")
        for entry in refused:
            parts.extend(_chat_pairs(entry, register, language))
    if confirm := display.get("confirm"):
        sending = isinstance(data["confirm"], dict) and data["confirm"].get("msg") in (
            "approval.send_preview", "approval.send_to")
        label = "note" if sending or envelope.kind == "goods_receipt" else "warning"
        parts.append(f"{copy[label]}: {_chat_value(confirm)}")
    if envelope.needs_ack:
        parts.append(copy["chat_warning" + _ack_kind(envelope)])
    return "\n".join(parts)


class _Handler(BaseHTTPRequestHandler):
    _upload = None

    # HTTP/1.0 closes each response, including refused bodies we deliberately do not read.
    def log_message(self, format, *args):
        pass

    def setup(self):
        super().setup()
        self.connection.settimeout(5)

    def finish(self):
        """Close gently. A refusal answers before reading the body, and Windows resets a socket
        closed with unread bytes, so the client lost the answer (WinError 10053, about one run
        in five). Half-close, then read what is still coming, bounded in bytes and time."""
        super().finish()
        try:
            self.connection.shutdown(socket.SHUT_WR)
            deadline = time.monotonic() + _DRAIN_SECONDS
            drained = 0
            while drained < _DRAIN_BYTES:
                # Each receive waits only for what is left, so the whole drain ends on time
                # (Sol re-check NIT: a byte at 0.9 s allowed another full second).
                left = deadline - time.monotonic()
                if left <= 0:
                    break
                self.connection.settimeout(left)
                chunk = self.connection.recv(16384)
                if not chunk:
                    break
                drained += len(chunk)
        except OSError:
            pass

    @property
    def owner(self):
        return self.server.owner

    def _language(self):
        """The browser's language for this answer (a request whose headers were never read: the
        default)."""
        headers = getattr(self, "headers", None)
        return page_texts.language_from_header(
            headers.get("Accept-Language", "") if headers is not None else "")

    def _approval_query_language(self):
        query = self.path.partition("?")[2]
        return page_texts.language_choice(parse_qs(query, keep_blank_values=True).get("lang", [None])[-1])

    def _render_plan(self, plan, page_id=None, authority=None, message=None):
        return self.owner._render(plan, page_id, authority, message,
                                  language=self._language(),
                                  query_language=self._approval_query_language())

    def _respond(self, status, body=None, *, cookie=None, location=None, csp=None, message="error"):
        # A retry can arrive as soon as the client receives this response.
        upload = getattr(self, "_upload", None)
        if upload is not None:
            upload.release()
        if csp is None and body and _PICKER_SCRIPT in body:
            csp = picker_csp(_LOCAL_CSP)
        body = (body if body is not None else self.owner._render(
            message=message, language=self._language())).encode("utf-8")
        self.send_response(status)
        # `csp`: the settings page's own policy (its one inline script, by hash).
        for name, value in {**HEADERS, "Referrer-Policy": _REFERRER_POLICY,
                            "Content-Security-Policy": csp or _LOCAL_CSP,
                            "Content-Length": str(len(body))}.items():
            self.send_header(name, value)
        if cookie:
            self.send_header("Set-Cookie", cookie)
        if location:
            self.send_header("Location", location)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def send_error(self, code, message=None, explain=None):
        self._respond(code)

    def __getattr__(self, name):
        if name.startswith("do_"):
            return self._method_not_allowed
        raise AttributeError(name)

    def _method_not_allowed(self):
        self._respond(405 if self._host_ok() else 403)

    def _host_ok(self):
        return self.headers.get_all("Host", []) == [f"127.0.0.1:{self.owner.port}"]

    @staticmethod
    def _cookie(route, page_id, value, clear=False):
        return (f"ebmcp_{page_id}={value}; HttpOnly; SameSite=Strict; Path=/{route}/{page_id}"
                + ("; Max-Age=0" if clear else ""))

    def _authority(self, route, page_id):
        authority = self.owner._pages.get(page_id)
        if authority is None or authority.route != route or not authority.active:
            return None
        if self.owner._consent_expired(authority):
            del self.owner._pages[page_id]
            return None
        # Split by hand: SimpleCookie drops the whole header on one illegal name, and another
        # program on 127.0.0.1 can set one (review NIT: that failed closed, but blocked us).
        name = "ebmcp_" + page_id
        for header in self.headers.get_all("Cookie", []):
            for pair in header.split(";"):
                key, sep, value = pair.strip().partition("=")
                if sep and key == name and _equal(value.strip(), authority.cookie):
                    return authority
        return None

    def _connection_changed(self, page_id, authority, state="pending"):
        """A plan of a connection the settings no longer name, in any state: no preview, no
        outcome, no buttons, and this page's authority ends (Astra recheck of the slice 2 fix,
        MUST 3; of 3485c9a, MUST 3). A pending plan stays pending, and the page no longer counts
        as loaded, so asking again once its connection is saved opens a fresh window."""
        authority.active = False
        authority.cookie = authority.csrf = ""
        self.owner._loaded.discard(authority.target)
        message = ("connection_changed_result" if state in ("executing", "done")
                   else "connection_changed")
        self._respond(409, self.owner._render(message=message, language=self._language()),
                      cookie=self._cookie("p", page_id, "", clear=True))

    def _withheld(self, page_id, authority, plan, message, code):
        """No preview and no outcome, and this page stays as it was: the settings could not be
        read just now, or the plan's consent is off (Astra recheck of ddce18b, regression and NEW
        MUST 1). An approved or executing plan still shows its true state and refreshes."""
        progress = plan.state in ("approved", "executing")
        if progress and message == "settings_unreadable":
            message, code = plan.state, 200
        if plan.state != "pending":
            authority.csrf = ""
        query_language = self._approval_query_language()
        language = self.owner._language(plan_page_language(plan, query_language, self._language()))
        self._respond(code, render_message(
            message, language=language, copy=self.owner._page_copy(language), local=True,
            refresh=f"1;url=/p/{page_id}{language_query(query_language)}" if progress else None))

    def _shown_now(self, page_id, authority, plan, consent_needed=True):
        """Whether `plan`'s preview or outcome may be served now; when not, the answer is sent."""
        owner = self.owner.store.owner_state(plan)
        if owner is False:
            self._connection_changed(page_id, authority, plan.state)
            return False
        if owner is None:
            self._withheld(page_id, authority, plan, "settings_unreadable", 503)
            return False
        consent_now = self.owner.store.consent_state(plan) if consent_needed else True
        if consent_now is not True:
            self._withheld(page_id, authority, plan, "settings_unreadable" if consent_now is None
                           else "consent_needed", 503 if consent_now is None else 403)
            return False
        return True

    def _result(self, page_id, authority, plan, status=None):
        if plan is not None and not self._shown_now(page_id, authority, plan):
            return
        state = plan.state if plan is not None else "approval_unavailable"
        if state != "pending":
            # Approval authority ends immediately; only read-only progress access survives.
            authority.csrf = ""
        if state not in ("pending", "approved", "executing"):
            authority.active = False
            # Drop the server-side secrets as well as deleting the browser cookie.
            authority.cookie = authority.csrf = ""
        code = status if status is not None else (410 if state == "expired" else 200)
        self._respond(code, self._render_plan(
            plan, page_id, authority, message=None if state == "pending" else state),
            cookie=self._cookie("p", page_id, "", clear=True) if not authority.active else None)

    def do_GET(self):
        if not self._host_ok():
            self._respond(403)
            return
        with self.owner._lock:
            path = self.path.partition("?")[0] if self.path.startswith("/p/") else self.path
            parts = path.split("/")
            if len(parts) == 3 and parts[1] == "a":
                bootstrap = self.owner._bootstraps.pop(parts[2], None)
                if bootstrap is None or not self.owner._bootstrap_alive(bootstrap):
                    self._respond(404, message="approval_unavailable")
                    return
                page_id, authority = self.owner._exchange(bootstrap)
                route = authority.route
                self._respond(303, self.owner._render(language=self._language()),
                              cookie=self._cookie(route, page_id, authority.cookie),
                              location=f"/{route}/{page_id}")
            elif len(parts) == 3 and parts[1] == "s":
                # The settings page: only ?lang=<code> may follow its id (the et/en switch).
                page_id, _, query = parts[2].partition("?")
                authority = self._authority("s", page_id)
                if authority is None:
                    self._respond(403)
                    return
                from . import settings_page
                settings_page.get(self, page_id, authority, query)
            elif len(parts) == 3 and parts[1] in _POST_ACTIONS:
                route, page_id = parts[1:]
                authority = self._authority(route, page_id)
                if authority is None:
                    # Kaupo 2026-12-07 approved this text; the same answer with or without a page.
                    self._respond(403, message="other_browser" if route == "p" else "error")
                    return
                self._result(page_id, authority, self.owner.store.get(authority.target))
            else:
                self._respond(404)

    def do_POST(self):
        if (not self._host_ok() or self.headers.get_all("Origin", []) !=
                [f"http://127.0.0.1:{self.owner.port}"]):
            self._respond(403)
            return
        lengths = self.headers.get_all("Content-Length", [])
        try:
            length = int(lengths[0]) if len(lengths) == 1 else -1
        except ValueError:
            length = -1
        if length < 0 or self.headers.get("Transfer-Encoding") is not None:
            self._respond(400)
            return
        types = self.headers.get_all("Content-Type", [])
        multipart = is_multipart(types) and self.path.startswith("/p/") and (
            self.path.partition("?")[0].endswith("/approve"))
        if length > (MULTIPART_LIMIT if multipart else _BODY_LIMIT):
            self._respond(413)
            return
        path = self.path.partition("?")[0] if self.path.startswith("/p/") else self.path
        parts = path.split("/")
        if len(parts) != 4 or parts[3] not in _POST_ACTIONS.get(parts[1], ()):
            self._respond(404)
            return
        with (UploadReservation() if multipart else nullcontext()) as self._upload:
            self._post_form(parts, types, length, multipart)

    def _post_form(self, parts, types, length, multipart):
        files = {}
        if multipart:
            with self.owner._lock:
                authority = self._authority("p", parts[2])
                if authority is None:
                    self._respond(403)
                    return
                plan = self.owner.store.get(authority.target)
                if plan is not None and plan.state in ("expired", "declined"):
                    self._result(parts[2], authority, plan)
                    return
                if not authority.csrf or plan is None or plan.state != "pending":
                    self._respond(403)
                    return
                if not page_slots(plan):
                    self._respond(400)
                    return
                try:
                    self.owner.store.reserve_upload(self._upload, length)
                except AttachmentsBusy as exc:
                    plan = self.owner.store.get(authority.target)
                    self._respond(503, self.owner._render(
                        message=exc.message, language=plan_page_language(
                            plan, self._approval_query_language(), self._language())))
                    return
        try:
            raw = self.rfile.read(length)
            if len(raw) != length:
                self._respond(400)
                return
            # The settings Save form has two fields per company. Its body is already bounded.
            limit = None if parts[1] == "s" and parts[3] == "save" else 32
            if multipart:
                fields, files = read_multipart(types[0], raw)
                form = {k: [v] for k, v in fields.items()}
                del raw
            else:
                form = parse_qs(raw.decode("utf-8"), keep_blank_values=True,
                                errors="strict", max_num_fields=limit)
        except (UnicodeError, ValueError):
            self._respond(400)
            return
        if parts[1] == "s":
            # The settings page takes the lock itself: its sign-in test runs outside it.
            from . import settings_page
            settings_page.post(self, parts[2], parts[3], form)
            return
        with self.owner._lock:
            route, page_id, action = parts[1:]
            authority = self._authority(route, page_id)
            csrf = form.get("csrf", [])
            if (authority is not None and action == "approve" and not multipart
                    and authority.approved_post == sha256(raw).digest()):
                self._respond(303, location=f"/p/{page_id}")
                return
            # An emptied token (approval authority ended) matches nothing, not even "".
            if (authority is None or not authority.csrf or len(csrf) != 1
                    or not _equal(csrf[0], authority.csrf)):
                self._respond(403)
                return
            plan = self.owner.store.get(authority.target)
            if plan is None or plan.state != "pending":
                # An unconsumed second page may still render expiry/done once. Approved and
                # executing pages are read-only, including the dangerous decline-all action.
                if (plan is not None and plan._decision and action == "approve"
                        and form.get("digest") == [plan.envelope.digest()]
                        and form.get("decision") != [plan._decision]):
                    self._result(page_id, authority, plan, status=409)
                    return
                if plan is not None and plan.state in ("approved", "executing"):
                    authority.csrf = ""
                    if (action == "approve" and not plan.payload.get("attach")
                            and form.get("digest") == [plan.envelope.digest()]):
                        authority.approved_post = sha256(raw).digest()
                        self._respond(303, location=f"/p/{page_id}")
                        return
                    self._respond(403)
                else:
                    self._result(page_id, authority, plan, status=404 if plan is None else None)
                return
            # Nothing new starts for another connection's plan or on an unreadable read; an
            # approval also needs the plan's consent on now. Declining needs neither consent.
            if not self._shown_now(page_id, authority, plan,
                                   consent_needed=action == "approve"):
                return
            acknowledged = form.get("ack") == ["1"]
            if action == "approve" and (plan.envelope.needs_ack or "ack" in form) and not acknowledged:
                self._respond(400, self._render_plan(plan, page_id, authority,
                                                    "ack_required" + _ack_kind(plan.envelope)))
                return
            try:
                if action == "approve":
                    # The digest of the page the person saw, not the store's own (review NIT).
                    digest = form.get("digest", [])
                    marker = form.get("unfinished_marker", [])
                    choices = form.get("decision", [])
                    if len(choices) > 1:
                        self._respond(400)
                        return
                    checked = form.get("unfinished_checked") == ["1"] and len(marker) == 1
                    self.owner.store.approve(plan.plan_id, digest[0] if len(digest) == 1 else "",
                                             acknowledged, files=files, reservation=self._upload,
                                             unfinished_marker=marker[0] if checked else None,
                                             decision=choices[0] if choices else None)
                    if not plan.payload.get("attach"):
                        authority.approved_post = sha256(raw).digest()
                elif action == "decline":
                    self.owner.store.decline(plan.plan_id)
                else:
                    for pending in self.owner.store.pending():
                        if not (self.owner.store.same_owner(pending, plan)
                                and self.owner.store.belongs_now(pending)):
                            # Another connection's plan is neither shown nor declined from here,
                            # judged by the page plan's own connection, not only by the settings
                            # now (Astra recheck of 3485c9a and of ddce18b, MUST 3).
                            continue
                        try:
                            self.owner.store.decline(pending.plan_id)
                        except (Expired, Declined, Finished, InProgress, NotApproved):
                            # Another caller may have started/finished/evicted it since the snapshot.
                            continue
            except (Expired, Declined, Finished):
                self._result(page_id, authority, self.owner.store.get(plan.plan_id))
                return
            except ConnectionChanged:
                self._connection_changed(page_id, authority)
                return
            except OwnerUnknown:
                self._withheld(page_id, authority, plan, "settings_unreadable", 503)
                return
            except UnfinishedWriteCheckRequired:
                self._respond(400, self._render_plan(plan, page_id, authority, "unfinished_required"))
                return
            except UnfinishedWriteUnavailable:
                self._respond(409, self._render_plan(plan, page_id, authority, "unfinished_unavailable"))
                return
            except AttachmentError as exc:
                status = 503 if isinstance(exc, AttachmentsBusy) else 400
                self._respond(status, self._render_plan(plan, page_id, authority, exc.message))
                return
            except ApprovalError:
                self._respond(409, self._render_plan(plan, message="error"))
                return
            self._result(page_id, authority, self.owner.store.get(plan.plan_id))
