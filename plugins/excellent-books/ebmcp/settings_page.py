"""The ChatGPT/Codex plugin's Connect Excellent Books page (design 2026-11-23, slice 3).

Served by the loopback page server of the approval window (approval_page.PageServer, route "s"),
with its protections: a one-time secret address exchanged for a page-bound cookie, the exact Host
on GET and Origin on POST, no-store, frame denial. On top of those:

- Every drawn form carries its own token, bound to the settings revision (a counter kept in the
  settings file, never a content hash) and the consent text it drew (Astra review of slice 3,
  MUST 2 and 4, and its recheck). A POST spends its token under the page
  lock; each spent token keeps its own submission and answer, so a double submit of the same form
  waits for ITS answer and never signs in twice, and a different submission on a spent token is
  refused (recheck, NEW MUST 1).
- Save, options and Forget hold the settings lock (config.plugin_settings_locked) from the stale
  check through the test sign-in to the last write: a form drawn from an older revision is refused
  before any request, and no other save or Forget lands in between (MUST 2 and 3).
- The consent covers the server and login named in this post. A tick accepts the text this form
  drew. The page clears the box when the server or user changes. Editing companies keeps consent.
- Save records the consent FIRST, then the settings; a failed settings write takes a NEW consent
  back. Forget writes its tombstone first (one atomic write: the login is gone, the revision goes
  on), then writes the withdrawal for every id the old login had, without reading the consent
  store first (recheck, MUST 3 and NEW MUST 2).
- An empty password keeps the saved one only for the saved server root and case-folded user.
  The stored root is the root that passed sign-in, compared without cleaning it again.
- The test sign-in uses one Basic login and one HSESSION read per company (no redirects,
  verified HTTPS), under one total deadline. A failure saves nothing and is shown as fixed
  text by category, never Books' words.
- The password is never drawn back into the page, logged or kept outside the settings file.
"""
from base64 import b64encode
from dataclasses import replace
from hashlib import sha256
from itertools import zip_longest
import json
import re
import secrets
import threading
import time
import urllib.error
from urllib.parse import parse_qs, urlsplit

from . import config, consent, erp, page_texts
from .approval_page import (
    _LOCAL_CSP, _LOCAL_END, _STATUS_ICON, _equal, _page_start, _text, company_display_name,
)


SIGN_IN_TIMEOUT = 20.0        # one socket operation of the test sign-in
# Keep 25 s for the first login and read, and add 5 s of shared time per extra company.
# Cap at 40 s to leave time to finish the response and release the settings lock (45 s
# for a competing POST, 60 s for a duplicate Save).
SIGN_IN_DEADLINE = 25.0
SIGN_IN_EXTRA_COMPANY_SECONDS = 5.0
SIGN_IN_MAX_DEADLINE = 40.0
SAVE_WAIT_SECONDS = 60       # how long a double submit waits for the first Save's answer
LOCK_WAIT_SECONDS = 45       # how long a POST waits for another save's settings lock
FORMS_KEPT = 8               # drawn forms per page whose tokens still work
# The release scan reads a quoted password key followed by ":" as a hard-coded value.
_PASSWORD_KEY = config.PLUGIN_REQUIRED[-1]

# The hashed script handles copy, the consultant request, company rows and the live destination.
# Server and user edits clear the password and reset the consent box; company edits keep it
# (one consent per server and user, Kaupo 2026-11-25). An error message takes the focus. Without the script, the request text, consent
# box and one empty company row are available on the form.
SCRIPT = (
    "document.querySelectorAll('button[data-copy]').forEach(function(b){"
    "b.hidden=false;b.addEventListener('click',function(){"
    "var t=document.getElementById(b.getAttribute('data-copy'));"
    "var s=document.getElementById(b.getAttribute('data-copy')+'-done');"
    "function ok(){if(s){s.hidden=false;}}"
    "if(navigator.clipboard){navigator.clipboard.writeText(t.value).then(ok,function(){"
    "t.select();});}else{t.select();}});});"
    "var requestToggle=document.getElementById('request-toggle'),"
    "requestHelp=document.getElementById('request-help');"
    "if(requestToggle&&requestHelp){requestToggle.hidden=false;requestHelp.hidden=true;"
    "requestToggle.addEventListener('click',function(){requestHelp.hidden=!requestHelp.hidden;"
    "requestToggle.setAttribute('aria-expanded',String(!requestHelp.hidden));});}"
    "var f=document.getElementById('server'),d=document.getElementById('dest-host'),"
    "p=document.getElementById('dest'),w=document.getElementById('password'),"
    "g=document.getElementById('gdpr');"
    "function host(v){v=v.trim();var i=v.indexOf('://');if(i>=0){v=v.slice(i+3);}"
    "v=v.split('/')[0].split('?')[0].split('#')[0];return v.slice(v.lastIndexOf('@')+1);}"
    "if(f&&d&&p){f.addEventListener('input',function(){var h=host(f.value);"
    "d.textContent=h;p.hidden=!h;});}"
    "var b=document.getElementById('gdpr-box'),c=document.getElementById('consent-given'),"
    "t=document.getElementById('consent-text');"
    "if(b){b.hidden=true;}"
    "function resetConsent(){if(g){g.checked=false;}"
    "if(b){b.hidden=false;}if(c){c.hidden=true;}if(t){t.open=true;}}"
    "['server','user'].forEach(function(n){var e=document.getElementById(n);"
    "if(e){e.addEventListener('input',function(){if(w){w.value='';}resetConsent();});}});"
    "var rows=document.getElementById('company-rows'),add=document.querySelector('[data-company-add]');"
    "if(rows&&add){"
    "var last=rows.lastElementChild;"
    "if(rows.children.length>1&&!Array.from(last.querySelectorAll('input')).some(function(input){"
    "return input.value.trim();})&&!last.querySelector('[aria-invalid]')){last.remove();}"
    "function labelRemoveButtons(){"
    "rows.querySelectorAll('[data-company-remove]').forEach(function(button,index){"
    "button.setAttribute('aria-label',button.getAttribute('data-company-remove')+' '+(index+1));"
    "button.hidden=false;});}"
    "labelRemoveButtons();"
    "add.hidden=false;"
    "add.addEventListener('click',function(){"
    "var spare=Array.from(rows.querySelectorAll('input[name=company_number]')).find(function(input){"
    "return !input.value.trim();});"
    "if(spare){spare.focus();return;}"
    "var maxRows=rows.dataset&&Number(rows.dataset.maxRows);"
    "if(maxRows&&rows.children.length>=maxRows){return;}"
    "var row=rows.lastElementChild.cloneNode(true);if(row.classList){row.classList.remove('failed');}"
    "row.querySelectorAll('input').forEach(function(input){"
    "input.defaultValue='';input.value='';input.removeAttribute('aria-invalid');"
    "input.setAttribute('aria-describedby','company-hint');});"
    "rows.appendChild(row);labelRemoveButtons();row.querySelector('input').focus();});"
    "rows.addEventListener('click',function(event){"
    "if(!event.target.matches('[data-company-remove]')){return;}"
    "var row=event.target.parentElement,inputs=Array.from(row.querySelectorAll('input'));"
    "var next=row.nextElementSibling||row.previousElementSibling;"
    "if(next){row.remove();labelRemoveButtons();next.querySelector('input').focus();}"
    "else{inputs.forEach(function(input){input.value='';});inputs[0].focus();}});}"
    "var m=document.getElementById('msg');"
    "if(m&&m.getAttribute('role')==='alert'){m.focus();}")
_SCRIPT_HASH = b64encode(sha256(SCRIPT.encode("utf-8")).digest()).decode("ascii")
CSP = _LOCAL_CSP.replace("default-src 'none';",
                        "default-src 'none'; script-src 'sha256-%s';" % _SCRIPT_HASH)

_EXTRA_STYLE = """
.lang {display:flex; flex-wrap:wrap; gap:.25rem; padding:3px; border:1px solid var(--lb);
       border-radius:999px; background:#fff}
.lang a {display:inline-flex; align-items:center; justify-content:center; min-height:44px;
         min-width:44px; padding:0 .9rem; border-radius:999px; color:var(--dk);
         text-decoration:none; font-weight:700}
.lang a[aria-current] {background:var(--dk); color:#fff}
.lang a:hover {text-decoration:underline}
.field,.companies {margin:0 0 1.15rem}
.field label,.companies legend {margin:0 0 .3rem}
.hint {display:block; color:var(--muted); font-size:.98rem; margin:.3rem 0 0}
.tip {background:var(--lb); border-radius:8px; padding:.55rem .75rem; color:var(--dk)}
.connection-summary p {margin:0; font-weight:700}
.companies {border:0; padding:0}
.companies legend {padding:0}
.company-head,.company-row {
  display:grid; grid-template-columns:minmax(0,min(30%,6.5rem)) minmax(0,1fr) 48px;
  gap:.5rem; align-items:center;
}
.company-head {color:var(--muted); font-size:.95rem; margin:0 0 .2rem}
.company-row {margin:0 0 .5rem}
.company-row.failed input[name=company_number] {border-color:var(--err)}
.company-row button {width:100%; padding:0; border-color:var(--line); font-size:1.4rem}
.company-row button:hover {border-color:var(--err); color:var(--err)}
[data-company-add] {width:100%; margin-top:.1rem; background:var(--lb); border:1px dashed var(--bb)}
[data-company-add]:hover {border-style:solid}
.consent .tick {margin-top:1rem}
.scrolltext {max-height:12.5rem; overflow:auto; background:#fff; border-radius:8px;
             padding:.8rem 1rem; font-size:1rem}
.scrolltext p {margin:0 0 .6rem}
.scrolltext p:last-child {margin-bottom:0}
.switch {display:flex; gap:.9rem; align-items:flex-start; min-height:44px;
         padding:.6rem 0; cursor:pointer}
.switch input {
  appearance:none; flex:none; width:46px; height:28px; margin:.1rem 0 0;
  border-radius:999px; background:var(--line); position:relative; cursor:pointer;
}
.switch input::after {content:""; position:absolute; top:3px; left:3px; width:22px; height:22px;
                      border-radius:50%; background:#fff}
.switch input:checked {background:var(--dk)}
.switch input:checked::after {left:21px}
.switch .hint {font-weight:400; margin:0}
@media (max-width:30rem) {
  .company-head,.company-row {grid-template-columns:minmax(0,min(30%,5rem)) minmax(0,1fr) 44px}
  .scrolltext {max-height:none}
}
@media (forced-colors:active) {
  .switch input {appearance:auto}
  .switch input::after {content:none}
}
"""

# What "Copy support details" may say: the version, the build, the last step and the failure
# category of this connector process. No host, user, password or Books text ever goes in. The
# build belongs to the connection that proved it and is shown only for that connection (recheck,
# NIT).
_SUPPORT = {"stage": "page_not_opened", "error": "none", "build": None, "build_for": None}
_SUPPORT_LOCK = threading.Lock()
_BUILD = re.compile(r"[0-9]+(?:\.[0-9]+){3}")


def _note(stage, error="none", build=None, *, connection=None, keep_build=False):
    """The last step for the support details. The build is the one this step proved for
    `connection` (None: not known), so a failed sign-in, a Forget or another server never shows
    an older build (Astra review of slice 3, NIT); only saving the choices keeps it."""
    with _SUPPORT_LOCK:
        _SUPPORT["stage"], _SUPPORT["error"] = stage, error
        if not keep_build:
            _SUPPORT["build"], _SUPPORT["build_for"] = build, connection


def support_details(values=None) -> str:
    """The support text (English, for Excellent's support): never a host, user or secret.
    `values`: the saved settings (None: read them now)."""
    from . import __version__

    values = config.read_plugin_settings() if values is None else values
    with _SUPPORT_LOCK:
        facts = dict(_SUPPORT)
    build = facts["build"]
    if build is not None and (facts["build_for"] is None
                              or facts["build_for"] != _connection(values)):
        build = None                      # proved for another connection than the saved one
    configured = all(values.get(key, "").strip() for key in config.PLUGIN_REQUIRED)
    approve = "chat" if config._is_chat(config._approval_word(
        values.get(config.APPROVE_IN_KEY, "")), "plugin") else "browser"
    return "\n".join((
        "Excellent Books plugin, support details",
        "Connector version: %s" % __version__,
        "Books build: %s" % (build or "unknown"),
        "Settings saved: %s" % ("yes" if configured else "no"),
        "Last step: %s" % facts["stage"],
        "Error category: %s" % facts["error"],
        "Saving changes: %s" % ("on" if config._said_yes(values.get(config.WRITES_KEY)) else "off"),
        "Approval: %s" % approve,
    ))


# -- the test sign-in ---------------------------------------------------------------------------

def _sign_in_guard():
    """The signed control file's stops apply to this login too (erp.Session.guard)."""
    from . import control
    return control.guard


def _category(status):
    """The fixed failure category of an HTTP status from either sign-in request."""
    if status in (401, 403):
        return "credentials"
    if status == 404:
        return "company_missing"
    return "unreachable" if status >= 500 else "not_books"


def _cookie_read(session, timeout):
    """The read on the HSESSION cookie: never redirected, never a second login. (status, body)."""
    in_login, session._in_login = session._in_login, True
    try:
        response = session.request(session.cfg.api_base + "/CUVc?fields=Code&limit=1",
                                   timeout=timeout, follow_redirects=False)
    finally:
        session._in_login = in_login
    return response.status, response.body


def sign_in_test(cfg, deadline=None):
    """One Basic login without redirects, then one read on its HSESSION cookie. Returns
    (category, build): category None when it worked, else one of credentials, company_missing,
    unreachable, not_books, rest_off, control_unreachable, unavailable. A CompanyAccessError
    is passed to the caller so it can name the company. No failure keeps the password.
    `deadline`: a time.monotonic() value both requests' timeouts stay inside."""
    from . import control

    def left():
        if deadline is None:
            return SIGN_IN_TIMEOUT
        return max(0.5, min(SIGN_IN_TIMEOUT, deadline - time.monotonic()))

    session = erp.Session(cfg, timeout=left())
    session.guard = _sign_in_guard()
    try:
        try:
            session._basic_login(follow_redirects=False)
            if deadline is not None and time.monotonic() >= deadline:
                raise TimeoutError("the test sign-in ran out of time")
            status, body = _cookie_read(session, left())
        finally:
            session.cfg = cfg = None          # a failure's traceback keeps no password
    except erp.RestApiNotAllowed:
        return "rest_off", None
    except control.Stopped as exc:
        # The control file from knowledge.excellent.ee could not be confirmed: say so plainly.
        if exc.refusal.get("error") == "control_unavailable":
            return "control_unreachable", None
        return "unavailable", None
    except urllib.error.HTTPError as exc:
        return _category(exc.code), None
    except erp.SignInAgain:
        return "credentials", None
    except erp.CompanyAccessError:
        raise
    except (erp.RedirectRefused, erp.ErpError):
        return "not_books", None
    except (urllib.error.URLError, OSError, TimeoutError):
        return "unreachable", None
    except Exception:
        return "unavailable", None
    if status != 200:
        return _category(status), None
    if not erp._answers_for_cuvc(body):       # a proxy's sign-in page can also answer 200
        return "not_books", None
    build = session.system_version
    return None, (build if isinstance(build, str) and _BUILD.fullmatch(build) else None)


def _signs_in_elsewhere(cfg, deadline):
    """Whether the same login signs in to the next listed company. Called only after the first
    company refused it: ONE more Basic login, so a typo costs two failed logins however many
    companies are listed (a lockout or fail2ban in front of Books counts them; Kaia's review of
    PR #5). A user outside the first two listed companies is told the password is wrong."""
    if time.monotonic() >= deadline:
        return False
    try:
        category, _build = sign_in_test(cfg.for_company(cfg.companies[1].number), deadline)
    except erp.CompanyAccessError:
        return False
    if time.monotonic() >= deadline:
        return False                         # a late answer does not count
    return category is None


def _sign_in_within_deadline(cfg):
    """Test each company under the same deadline. The worker holds no lock and writes nothing,
    so if a server stalls the settings lock is released and the late result is discarded."""
    budget = min(SIGN_IN_DEADLINE + SIGN_IN_EXTRA_COMPANY_SECONDS * (len(cfg.companies) - 1),
                 SIGN_IN_MAX_DEADLINE)
    deadline = time.monotonic() + budget
    timed_out = ("company_timeout", None, cfg.companies[0].number)
    result = None

    def _set_timed_out(value):
        nonlocal timed_out
        timed_out = value

    def run():
        nonlocal timed_out, result
        build = None
        for earlier, company in enumerate(cfg.companies):
            number = company.number
            timed_out = ("company_timeout_after_sign_in" if earlier else "company_timeout",
                         None, number)
            if time.monotonic() >= deadline:
                return
            try:
                category, company_build = sign_in_test(cfg.for_company(number), deadline)
            except erp.CompanyAccessError as exc:
                category, company_build, number = "company_access", None, exc.company
            if time.monotonic() >= deadline:
                return
            if category is not None:
                if earlier and category == "credentials":
                    category = "company_access"
                elif category == "credentials" and len(cfg.companies) > 1:
                    # If the next company stalls, the answer is this refusal.
                    _set_timed_out(("credentials", None, number))
                    if _signs_in_elsewhere(cfg, deadline):
                        # A non-global user outside this company gets a wrong password's answer
                        # (probe 2026-11-25): the login works elsewhere, so name the company.
                        category = "company_access"
                result = (category, None, number)
                return
            build = build or company_build
        result = (None, build, None)

    worker = threading.Thread(target=run, name="ebmcp-settings-sign-in", daemon=True)
    worker.start()
    worker.join(max(0, deadline - time.monotonic()))
    return result or timed_out


# -- drawing the page ---------------------------------------------------------------------------

_FORMS_LOCK = threading.Lock()


def _new_form(authority, version, digest):
    """A token for one drawn form, bound to the revision and the consent text it was drawn for."""
    token = secrets.token_urlsafe(32)
    with _FORMS_LOCK:
        authority.forms[token] = (version, digest)
        while len(authority.forms) > FORMS_KEPT:
            del authority.forms[next(iter(authority.forms))]
    return token


def _take_form(authority, token):
    """Spend a drawn form's token: (version, digest), or None when it is not one of ours."""
    with _FORMS_LOCK:
        for key in list(authority.forms):
            if _equal(token, key):
                return authority.forms.pop(key)
    return None


class _Result:
    """One spent token's submission (its fingerprint) and, once done, its own answer."""

    def __init__(self, fingerprint):
        self.fingerprint = fingerprint
        self.done = threading.Event()
        self.answer = None


def _fingerprint(action, form):
    """What a submission asked for: the action and every field but the token, the password only
    as typed or not (never kept)."""
    fields = sorted((key, values) for key, values in form.items()
                    if key not in ("csrf", "password"))
    typed = bool(form.get("password", [""])[0]) if form.get("password") else False
    return sha256(json.dumps([action, fields, typed]).encode("utf-8")).hexdigest()


def _spent(authority, token):
    with _FORMS_LOCK:
        for key, result in authority.results.items():
            if _equal(token, key):
                return result
    return None


def _keep_result(authority, token, result):
    with _FORMS_LOCK:
        authority.results[token] = result
        while len(authority.results) > FORMS_KEPT:
            del authority.results[next(iter(authority.results))]


def _copy(language):
    return page_texts.settings_texts(language)


def _language(handler, authority, query=""):
    asked = parse_qs(query).get("lang", [""])[0] if query else ""
    if asked in page_texts.SETTINGS_TEXTS:
        authority.language = asked
    elif authority.language not in page_texts.SETTINGS_TEXTS:
        authority.language = page_texts.language_from_header(
            handler.headers.get("Accept-Language", ""))
        if authority.language not in page_texts.SETTINGS_TEXTS:
            authority.language = page_texts.DEFAULT_LANGUAGE
    return authority.language


def _host(address):
    try:
        return urlsplit(config.clean_server_url(address)).netloc
    except config.ConfigError:
        return ""


def _company_numbers(companies):
    return frozenset(company.number for company in companies)


def _login_identity(server, user):
    """Compare the server root, company numbers and case-folded user like connection_id."""
    server = server.strip()
    try:
        root = config.plugin_server_root(server)
    except config.ConfigError:
        root = "typed:" + server
    return root, user.strip().casefold()


def _saved_companies(values):
    try:
        return config._plugin_companies(values)
    except (KeyError, ValueError):
        return ()


def _saved_config(values):
    """The saved identity without its password, or None when the file names none."""
    try:
        return config.Config(
            api_base=config.plugin_api_base(values), user=values["EBMCP_USER"], password="",
            companies=config._plugin_companies(values))
    except (KeyError, ValueError):
        return None


def _connection(values):
    """The saved connection's id, or None when the file names none."""
    try:
        cfg = _saved_config(values)
        return config.connection_id(cfg) if cfg is not None else None
    except config.ConfigError:
        return None


def _consent_keys(values):
    """The saved login's consent keys, including roots saved before /api/<n> cleanup."""
    found = []
    try:
        server, user = values["EBMCP_SERVER_URL"].strip(), values["EBMCP_USER"]
        companies = config._plugin_companies(values)
        company = companies[0].number
    except (KeyError, ValueError):
        return found
    bases = []
    try:
        bases.append(config.plugin_api_base(values))
    except (KeyError, config.ConfigError):
        pass
    try:
        bases.append("%s/api/%d" % (config._validated_url(server).geturl().rstrip("/"), company))
    except config.ConfigError:
        pass
    try:
        bases.append(config.compose_api_base(server, company))
    except config.ConfigError:
        pass
    for base in bases:
        try:
            found.append(consent.key(config.Config(api_base=base, user=user, password="",
                                                   companies=companies)))
        except config.ConfigError:
            continue
    return list(dict.fromkeys(found))


def _invalid(name, faults, hint_id=None):
    """aria-invalid and aria-describedby for a field the message names (fix 6)."""
    described = " ".join(part for part in (hint_id, "msg" if name in faults else None) if part)
    return ((' aria-invalid="true"' if name in faults else "")
            + (f' aria-describedby="{described}"' if described else ""))


def _field(name, label, value, copy, *, kind="text", autocomplete="off", hint=None, faults=()):
    hint_id = f"{name}-hint"
    parts = [f'<p class="field"><label for="{name}">{_text(copy[label])}</label>'
             f'<input id="{name}" name="{name}" type="{kind}" value="{_text(value)}" '
             f'autocomplete="{autocomplete}" spellcheck="false"'
             + _invalid(name, faults, hint_id if hint else None) + ">"]
    if hint:
        parts.append(f'<span class="hint" id="{hint_id}">{_text(hint)}</span>')
    parts.append("</p>")
    return "".join(parts)


# A typing limit for the company name: the browser stops the typing, so a long name never pushes
# a form past its body limit (Kaupo's live check 2026-11-26). Not checked again on the server. The
# number has none: maxlength cuts a pasted value, and "0000012" would become company 1 (Sol).
COMPANY_NAME_MAX = 60


def _company_fields(rows, copy, faults, failed_company, *, max_rows=None):
    limit = f' data-max-rows="{max_rows}"' if max_rows is not None else ""
    parts = [f'<fieldset class="companies" aria-describedby="company-hint">'
             f'<legend>{_text(copy["company"])}</legend><div class="company-head" aria-hidden="true">'
             f'<span>{_text(copy["company_number_heading"])}</span>'
             f'<span>{_text(copy["company_name_heading"])}</span></div>'
             f'<div id="company-rows"{limit}>']
    rows = [(number or "", name or "") for number, name in rows
            if (number or "").strip() or (name or "").strip()]
    remove_label = _text(copy["company_remove"])
    if max_rows is None or len(rows) < max_rows:
        rows.append(("", ""))
    for index, (number, name) in enumerate(rows):
        failed = failed_company is not None and bool(number.strip()) and (
            config._company_number(number.strip()) == failed_company)
        # The blank row is for the next company, except where the field was left empty.
        marked = failed if failed_company is not None else bool(number or name) or index == 0
        invalid = _invalid("company", faults if marked else (), "company-hint")
        row_class = "company-row failed" if failed else "company-row"
        parts.append(f'<div class="{row_class}">'
                     f'<input name="company_number" type="text" value="{_text(number)}" '
                     f'inputmode="numeric" autocomplete="off" '
                     f'aria-label="{_text(copy["company_number"])}"{invalid}>'
                     f'<input name="company_name" type="text" value="{_text(name)}" '
                     f'autocomplete="off" maxlength="{COMPANY_NAME_MAX}" aria-describedby="company-hint" '
                     f'aria-label="{_text(copy["company_name"])}">'
                     f'<button type="button" data-company-remove="{remove_label}" hidden '
                     f'aria-label="{remove_label} {index + 1}">&#215;</button></div>')
    parts.append(f'</div><button type="button" data-company-add hidden>'
                 f'{_text(copy["company_add"])}</button>'
                 f'<p class="hint tip" id="company-hint">{_text(copy["company_hint"])}</p></fieldset>')
    return "".join(parts)


# The field a message is about (fix 6): it gets aria-invalid and points at the message.
_FAULTS = {"address_invalid": ("server",), "https_only": ("server",), "unreachable": ("server",),
           "not_books": ("server",), "company_invalid": ("company",),
           "company_missing": ("company",), "company_access": ("company",),
           "user_invalid": ("user",), "rest_off": ("user",),
           "credentials": ("user", "password"), "password_needed": ("password",),
           "password_invalid": ("password",), "gdpr_required": ("gdpr",)}
# Messages that report success; every other one is an alert that takes the focus.
_DONE = frozenset({"connected", "options_saved", "forgotten", "forgotten_login"})


def _message(copy, message, failed_company=None):
    text = copy[message]
    if message in ("company_access", "company_missing", "company_timeout",
                   "company_timeout_after_sign_in"):
        text = text.format(company=failed_company)
    if message in _DONE:
        return f'<p id="msg" role="status" class="status">{_STATUS_ICON}{_text(text)}</p>'
    return f'<p id="msg" role="alert" tabindex="-1" class="status">{_STATUS_ICON}{_text(text)}</p>'


def render(page_id, authority, language, *, message=None, typed=None, failed_company=None):
    """The whole page. Draws only saved or just-typed values, never a password, and never a
    ticked consent box; each drawn form gets a token bound to this read's revision and the
    consent text drawn."""
    copy = _copy(language)
    path = f"/s/{page_id}"
    pills = "".join(
        (f'<a href="{path}?lang={code}" lang="{code}" hreflang="{code}"'
         + (' aria-current="page"' if code == language else "") + f'>{_text(name)}</a>')
        for code, name in (("en", "English"), ("et", "Eesti")))
    parts = _page_start(language, copy["title"], extra_style=_EXTRA_STYLE, local=True,
                        navigation=f'<nav class="lang" aria-label="{_text(copy["language"])}">'
                                   f'{pills}</nav>',
                        intro=copy["intro"])
    try:
        saved, version, _forgotten = config.read_plugin_state()
    except (config.ConfigError, OSError):
        parts.append(_message(copy, "unreadable"))
        return "".join(parts) + _LOCAL_END
    configured = all(saved.get(key, "").strip() for key in config.PLUGIN_REQUIRED)
    companies = _saved_companies(saved)
    shown = typed if typed is not None else {
        "server": saved.get("EBMCP_SERVER_URL", ""), "user": saved.get("EBMCP_USER", ""),
        "company_rows": [(str(company.number), company.name) for company in companies],
        "companies": companies}
    same_login = configured and _login_identity(shown["server"], shown["user"]) == _login_identity(
        saved["EBMCP_SERVER_URL"], saved["EBMCP_USER"])
    own = same_login and companies and _company_numbers(shown.get("companies", ())) == _company_numbers(companies)
    cfg = _saved_config(saved) if same_login else None
    consented = cfg is not None and consent.given("gdpr", consent.key(cfg))
    if message:
        parts.append(_message(copy, message, failed_company))
    if own and consented:
        key = "connected_to_companies" if len(companies) > 1 else "connected_to"
        company_names = ", ".join(
            company_display_name(company) if company.name else str(company.number)
            for company in companies
        )
        summary = copy[key].format(
            host=_host(saved["EBMCP_SERVER_URL"]), company=company_names,
            user=saved["EBMCP_USER"])
        parts.append(f'<div class="card connection-summary"><p class="dest">{_text(summary)}</p></div>')
    faults = _FAULTS.get(message, ())
    if message == "missing":
        faults = tuple(name for name in ("server", "user") if not shown[name])
        if not shown.get("companies"):
            faults += ("company",)
        if shown.get("password_missing"):
            faults += ("password",)
    text = consent.plugin_gdpr_texts()[language]
    digest = sha256(text.encode("utf-8")).hexdigest()
    token = _text(_new_form(authority, version, digest))
    parts.append(f'<form class="card" method="post" action="{path}/save">'
                 f'<input type="hidden" name="csrf" value="{token}">'
                 f'<input type="hidden" name="text" value="{digest}">')
    parts.append(_field("server", "server", shown.get("server", ""), copy,
                        hint=copy["server_hint"], faults=faults))
    parts.append(_company_fields(shown["company_rows"], copy, faults, failed_company))
    parts.append(_field("user", "user", shown.get("user", ""), copy, autocomplete="username",
                        faults=faults))
    # new-password: a browser must not fill a remembered password in for a changed destination
    # (Astra review of slice 3, SHOULD); the script also clears it on server or user edits.
    parts.append(_field("password", "password", "", copy, kind="password",
                        autocomplete="new-password",
                        hint=copy["password_keep"] if configured else None, faults=faults))
    host = _host(shown.get("server", ""))
    parts.append(f'<p class="dest" id="dest"{"" if host else " hidden"}>'
                 f'{_text(copy["destination"])} <strong id="dest-host">{_text(host)}</strong></p>')
    parts.append(f'<section class="consent"><h2 id="consent-heading">'
                 f'{_text(copy["consent_heading"])}</h2>')
    paragraphs = "".join(f"<p>{_text(para)}</p>" for para in text.split("\n\n") if para.strip())
    scrolltext = ('<div class="scrolltext" tabindex="0" role="region" '
                  f'aria-labelledby="consent-heading">{paragraphs}</div>')
    # Never ticked in advance: a yes is given on this form, in this post.
    box = ('<label class="tick"><input type="checkbox" id="gdpr" name="gdpr" value="yes"'
           + _invalid("gdpr", faults) + f'> <span>{_text(copy["consent_yes"])}</span></label></p>')
    if consented:
        # The script hides the box until a destination is edited. Without it the same box stays
        # available, so a changed connection can be submitted with consent in one Save.
        parts.append(f'<p id="consent-given">{_text(copy["consent_given"])}</p>'
                     f'<details id="consent-text"><summary>{_text(copy["consent_show"])}'
                     f'</summary>{scrolltext}</details><p id="gdpr-box">{box}')
    else:
        parts.append(f"{scrolltext}<p>{box}")
    parts.append("</section>")
    parts.append(f'<div class="buttons"><button type="submit" class="primary">{_text(copy["save"])}</button>'
                 f'<button type="button" class="secondary" id="request-toggle" '
                 f'aria-controls="request-help" aria-expanded="false" hidden>'
                 f'{_text(copy["dont_know"])}</button></div>')
    parts.append('<div id="request-help">'
                 f'<p>{_text(copy["dont_know_help"])}</p>'
                 + _copy_area("request", copy["dont_know"], copy["request_text"],
                              copy["copy_request"], copy) + "</div></form>")
    if own:
        parts.extend(_more(path, token, saved, copy))
    parts.append(f'<script>{SCRIPT}</script>{_LOCAL_END}')
    return "".join(parts)


def _copy_area(name, label, text, button, copy):
    return (f'<textarea id="{name}" readonly aria-label="{_text(label)}">{_text(text)}</textarea>'
            f'<div class="buttons"><button type="button" data-copy="{name}" hidden>'
            f'{_text(button)}</button></div>'
            f'<p id="{name}-done" role="status" hidden>{_text(copy["copied"])}</p>')


def _more(path, token, saved, copy):
    writes = config._said_yes(saved.get(config.WRITES_KEY))
    chat = config._is_chat(config._approval_word(saved.get(config.APPROVE_IN_KEY, "")), "plugin")
    return [
        f'<section class="card"><h2>{_text(copy["more_heading"])}</h2>',
        f'<form method="post" action="{path}/options"><input type="hidden" name="csrf" '
        f'value="{token}">',
        '<label class="switch"><input type="checkbox" name="writes" value="yes"'
        + (" checked" if writes else "") + f'><span>{_text(copy["writes"])}'
        f'<span class="hint">{_text(copy["writes_help"])}</span></span></label>',
        '<label class="switch"><input type="checkbox" name="chat" value="yes"'
        + (" checked" if chat else "") + f'><span>{_text(copy["chat"])}'
        f'<span class="hint">{_text(copy["chat_help"])}</span></span></label>',
        f'<p class="hint">{_text(copy["restart_note"])}</p>',
        f'<div class="buttons"><button type="submit" class="primary">{_text(copy["options_save"])}'
        '</button></div></form></section>',
        f'<section class="card"><h2>{_text(copy["forget_heading"])}</h2><p>{_text(copy["forget_help"])}</p>',
        f'<form method="post" action="{path}/forget"><input type="hidden" name="csrf" '
        f'value="{token}"><p><label class="tick"><input type="checkbox" name="confirm" '
        f'value="yes"> <span>{_text(copy["forget_confirm"])}</span></label></p>'
        f'<div class="buttons"><button type="submit">{_text(copy["forget"])}</button></div></form></section>',
        f'<section class="card"><h2>{_text(copy["support_heading"])}</h2>'
        f'<p>{_text(copy["support_help"])}</p>',
        _copy_area("support", copy["support_heading"], support_details(saved),
                   copy["copy_support"], copy),
        "</section>",
    ]


# -- requests -------------------------------------------------------------------------------------

def get(handler, page_id, authority, query):
    """GET /s/<page>[?lang=xx], under the page server's lock."""
    owner = handler.owner
    authority.seen = (owner._clock(), owner._wall())
    language = _language(handler, authority, query)
    with _SUPPORT_LOCK:
        if _SUPPORT["stage"] == "page_not_opened":
            _SUPPORT["stage"] = "page_opened"
    handler._respond(200, render(page_id, authority, language), csp=CSP)


def post(handler, page_id, action, form):
    """POST /s/<page>/<action>. The token is spent under the page lock; the work (a sign-in test,
    a file write) runs outside it, under the settings lock. A repeat of the same submission on a
    spent token gets that submission's own answer; a different one is refused."""
    owner = handler.owner
    fingerprint = _fingerprint(action, form)
    with owner._lock:
        authority = handler._authority("s", page_id)
        token = form.get("csrf", [])
        if authority is None or len(token) != 1:
            handler._respond(403)
            return
        result = _spent(authority, token[0])
        if result is None:
            bound = _take_form(authority, token[0])
            if bound is None:
                handler._respond(403)
                return
            version, digest = bound
            result, first = _Result(fingerprint), True
            _keep_result(authority, token[0], result)
        else:
            first = False
        authority.seen = (owner._clock(), owner._wall())
        language = _language(handler, authority)
    if not first:
        if not _equal(result.fingerprint, fingerprint):
            # Another submission on a spent token: never the first one's answer (NEW MUST 1).
            handler._respond(409, render(page_id, authority, language, message="error"), csp=CSP)
            return
        result.done.wait(SAVE_WAIT_SECONDS)
        answer = result.answer
        if answer is None:
            answer = (409, render(page_id, authority, language, message="in_progress"))
        handler._respond(*answer, csp=CSP)
        return
    answer = None
    try:
        work = {"save": _save, "options": _options, "forget": _forget}[action]
        try:
            with config.plugin_settings_locked(timeout=LOCK_WAIT_SECONDS):
                answer = work(page_id, authority, language, form, version, digest)
        except config.SettingsBusy:
            answer = (503, render(page_id, authority, language, message="save_failed"))
    except Exception:
        answer = (500, render(page_id, authority, language, message="error"))
    finally:
        form.pop("password", None)
        result.answer = answer
        result.done.set()
    handler._respond(*answer, csp=CSP)


def _one(form, name):
    values = form.get(name, [])
    return values[0] if len(values) == 1 else ""


def _posted_company_rows(form):
    if "company_number" not in form and "company_name" not in form:
        return [(_one(form, "company"), "")]
    return list(zip_longest(form.get("company_number", ()), form.get("company_name", ())))


def _parse_company_rows(rows):
    entries = []
    for number, name in rows:
        # A row is exactly one company. Refuse separators before joining to the stored line.
        if number is None or name is None or any(char in number + name for char in ",;\r\n\x00"):
            raise config.ConfigError(config.BAD_COMPANY)
        number, name = number.strip(), name.strip()
        if number or name:
            entries.append(f"{config._company_number(number)} {name}")
    return config.parse_companies("; ".join(entries)) if entries else []


def _current(page_id, authority, language, version):
    """Under the settings lock: (saved values, forgotten, None) when the file is still the
    revision the form was drawn from, else (None, None, the answer to send). Nothing is sent
    before this passes."""
    try:
        saved, now, forgotten = config.read_plugin_state()
    except (config.ConfigError, OSError):
        return None, None, (503, render(page_id, authority, language, message="unreadable"))
    if version is None or now != version:
        return None, None, (409, render(page_id, authority, language, message="stale"))
    return saved, forgotten, None


def _take_back(decision, before, previous):
    """A consent this Save recorded for a connection that did not have one: put back as it was
    (`previous`, from consent.snapshot) after the settings write failed, so the page's "nothing
    was changed" stays true (recheck, NEW MUST 2). A missing or stale consent stays missing or
    stale, never a withdrawal (Kaia's review of PR #4). True when nothing is left to take back."""
    if before == "given":
        return True                 # record() changed nothing
    try:
        consent.restore("gdpr", decision, previous)
    except (OSError, config.ConfigError):
        return False
    return consent.status("gdpr", decision) == before


def _save(page_id, authority, language, form, version, digest):
    """Test connection and save, under the settings lock. Every refusal before the sign-in sends
    nothing at all."""
    typed = {"server": _one(form, "server").strip(), "user": _one(form, "user").strip(),
             "company_rows": _posted_company_rows(form)}
    if any(char in typed["server"] for char in "@?#"):
        # An address with a login, a query or a fragment in it is never drawn back: it may hold a
        # password or a token (Astra review of slice 3, SHOULD, and its recheck, SHOULD 2).
        typed["server"] = ""
        return 400, render(page_id, authority, language, message="address_invalid", typed=typed)

    def again(message, status=400, failed_company=None):
        return status, render(page_id, authority, language, message=message, typed=typed,
                              failed_company=failed_company)

    posted = _one(form, "text")
    shown = consent.plugin_text_language(digest)
    # The yes is for the text THIS form drew (MUST 4), not any current plugin wording.
    if shown is None or not posted or not _equal(posted, digest):
        return again("error")
    saved, forgotten, refused = _current(page_id, authority, language, version)
    if refused is not None:
        return refused
    password = _one(form, "password")
    try:
        companies = typed["companies"] = _parse_company_rows(typed["company_rows"])
    except ValueError:
        return again("company_invalid")
    if not (typed["server"] and companies and typed["user"]):
        typed["password_missing"] = not password   # a flag for aria-invalid, never the password
        return again("missing")
    raw = typed["server"]
    if "://" in raw and not raw.lower().startswith("https://"):
        return again("https_only")
    try:
        server = config.plugin_server_root(raw)
    except config.ConfigError:
        return again("address_invalid")
    if urlsplit(server).scheme != "https":
        return again("https_only")
    company = companies[0].number
    if not erp.login_user_ok(typed["user"]):
        return again("user_invalid")
    # Compare the saved root as stored (MUST 1) and the user case-folded like connection_id.
    # The password and consent belong to this login. Write settings also cover the company set.
    same_login = (not forgotten and saved.get("EBMCP_SERVER_URL") == server
                  and saved.get("EBMCP_USER", "").casefold() == typed["user"].casefold())
    same = same_login and _company_numbers(_saved_companies(saved)) == _company_numbers(companies)
    if not password and same_login:
        password = saved.get(_PASSWORD_KEY, "")
    cfg = config.Config(api_base="%s/api/%d" % (server, company), user=typed["user"],
                        password=password, companies=companies)
    decision = consent.key(cfg)
    if same_login and not same:
        old = _saved_config(saved)
        if old is not None:
            # The old list can hold decisions for companies removed by this Save.
            aliases = dict.fromkeys((*consent.key(old).legacy_ids, *decision.legacy_ids))
            decision = replace(decision, legacy_ids=tuple(aliases))
    ticked = _one(form, "gdpr") == "yes"
    before = consent.status("gdpr", decision)
    # The consent skips the tick only for the saved login, compared like the page compares it
    # (a root saved as ".../" is the same login; Sol re-check of 2317d23).
    consent_login = not forgotten and _login_identity(
        saved.get("EBMCP_SERVER_URL", ""), saved.get("EBMCP_USER", "")) == _login_identity(
        server, typed["user"])
    if not ticked and not (consent_login and before == "given"):
        return again("gdpr_required")
    if not password:
        return again("password_needed")
    if any(char in password for char in "\r\n\x00"):
        return again("password_invalid")
    connection = config.connection_id(cfg)
    category, build, failed_company = _sign_in_within_deadline(cfg)
    cfg = None
    if category is not None:
        password = None
        _note("sign_in_failed", category)
        return again(category, 401 if category == "credentials" else 502, failed_company)
    values = {"EBMCP_SERVER_URL": server, "EBMCP_COMPANY": str(company),
              config.COMPANIES_KEY: config.format_companies(companies),
              "EBMCP_USER": typed["user"], _PASSWORD_KEY: password,
              # A new connection starts with writing off and browser approval (Review change 6).
              config.WRITES_KEY: saved.get(config.WRITES_KEY, "no") if same else "no",
              config.APPROVE_IN_KEY: saved.get(config.APPROVE_IN_KEY, "browser") if same
              else "browser"}
    password = None
    previous = None
    try:
        # The consent first: without it nothing is saved, so no login is ever usable with a
        # missing consent (MUST 3). Without a tick the consent on record stands.
        if ticked:
            previous = consent.snapshot("gdpr", decision)
            consent.record("gdpr", decision, consent.plugin_gdpr_texts()[shown])
    except (OSError, config.ConfigError):
        values = None
        _note("consent_failed", "consent_failed")
        return again("consent_failed", 500)
    if same_login and not same:
        consent.status("hr", decision)  # Carry forward a legacy HR decision before replacing the list.
    try:
        config.save_plugin_settings(values, expected_version=version)
    except config.StaleSettings:
        # Only a hand edit gets past the settings lock; the sign-in was sent by then.
        _note("save_refused_stale", "stale")
        if ticked and not _take_back(decision, before, previous):
            return again("consent_kept", 500)
        return 409, render(page_id, authority, language, message="stale_after_test")
    except (config.ConfigError, OSError):
        _note("save_failed", "save_failed")
        if ticked and not _take_back(decision, before, previous):
            return again("consent_kept", 500)
        return again("save_failed", 500)
    finally:
        values = None
    _note("connected", "none", build, connection=connection)
    return 200, render(page_id, authority, language, message="connected")


def _options(page_id, authority, language, form, version, digest):
    """Saving changes and chat approval, under the settings lock: no sign-in (switching off must
    work while Books is down). Switching off takes effect at once; switching on after the host
    restarts the connector (config.plugin_switch_on)."""
    saved, _forgotten, refused = _current(page_id, authority, language, version)
    if refused is not None:
        return refused
    if not all(saved.get(key, "").strip() for key in config.PLUGIN_REQUIRED):
        return 409, render(page_id, authority, language, message="stale")
    values = dict(saved)
    values[config.WRITES_KEY] = "yes" if _one(form, "writes") == "yes" else "no"
    values[config.APPROVE_IN_KEY] = "chat" if _one(form, "chat") == "yes" else "browser"
    try:
        config.save_plugin_settings(values, expected_version=version)
    except config.StaleSettings:
        return 409, render(page_id, authority, language, message="stale")
    except (config.ConfigError, OSError):
        return 500, render(page_id, authority, language, message="save_failed")
    finally:
        values = saved = None
    _note("choices_saved", keep_build=True)
    return 200, render(page_id, authority, language, message="options_saved")


def _forget(page_id, authority, language, form, version, digest):
    """Under the settings lock: check the revision, write Forget's tombstone (one atomic write:
    the login is gone, the revision goes on), then write the GDPR withdrawal for every id the old
    login had, without reading the consent store first (recheck, MUST 3 and NEW MUST 2; customer
    test fix 4). A failed tombstone changes nothing; "withdrawn" is said only when a withdrawal
    was written. The separate HR decision stays on record."""
    if _one(form, "confirm") != "yes":
        return 400, render(page_id, authority, language, message="forget_needs_confirm")
    saved, _forgotten, refused = _current(page_id, authority, language, version)
    if refused is not None:
        return refused
    decisions = _consent_keys(saved)
    saved = None
    try:
        config.forget_plugin_settings(expected_version=version)
    except config.StaleSettings:
        return 409, render(page_id, authority, language, message="stale")
    except (config.ConfigError, OSError):
        _note("forget_failed", "forget_failed")
        return 500, render(page_id, authority, language, message="forget_failed")
    had = failed = False
    for decision in decisions:
        try:
            had = consent.withdraw("gdpr", decision) or had
        except (OSError, config.ConfigError):
            failed = True
    if failed:
        _note("forget_consent_failed", "forget_failed")
        return 500, render(page_id, authority, language, message="forget_consent_failed")
    _note("forgotten")
    return 200, render(page_id, authority, language,
                       message="forgotten" if had else "forgotten_login")
