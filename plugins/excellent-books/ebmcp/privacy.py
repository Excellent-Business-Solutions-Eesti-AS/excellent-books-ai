"""What this MCP will not read, and what it says about everything else.

**Secrets are never read** (Kaupo, 2026-10-04: "tokens, passwords etc - mask them. hide them.
they are not report material"). The registers that hand out password material or an
integration's credentials are refused at every door (`is_blocked`); a field NAMED like a secret
is dropped from every register row and refused as a filter or sort (`is_secret_field`); a PEM
private key is masked in every result (`mask_private_keys`); a report that prints one is not in
the catalogue (`SECRET_REPORTS`).

**Personal data is the customer's decision** (Kaupo, 2026-10-04). Until that day payroll, HR and
people's communications were refused as whole modules, and personal fields and codes were
refused or masked. The connector runs on the customer's own computer with their own ERP login,
into the AI they chose: they accept the current wording at install, nothing is read
before they have (`server.session`), and a result that names people carries `NOTICE`.

Adding any register-reading or register-writing tool means adding the `is_blocked` and
`secret_fields` checks to it; there is no second net.
"""
from __future__ import annotations

from html import escape
import re

from . import claims

# Agreement wording approved for this release on 2026-12-16.
HOSTED_TEXT_SIGNED_OFF = True

# The user registers.
#
# Measured on the reference demo 2026-09-16, after Sven hit it on a Latvian server: a plain
# `GET /UserVc?limit=1` as an ordinary API user returns, among 41 fields, `NewPassWord`,
# `DiscPassword`, `PassWordAlgorithm`, `PassWordLinkf`, `SidCNewPassWord`,
# `SidCPassWordAlgorithm`, `TwoFAStatus` and `TwoFAMethod`. `GlobalUserVc` returns the same
# among 31. So any API user with REST access can read every user's password material and
# two-factor state — including users far more privileged than itself.
#
# `erp.list_records` drops empty fields, so a name missing from a one-record sample is not
# evidence the field does not exist. What is present is evidence enough.
#
# This does not fix the ERP, and it is not meant to: the server-side configuration is filed for
# the HAL developers. It stops this connector being the thing that reads it.
USER_REGISTERS = frozenset({
    "UserVc",             # per-company users
    "GlobalUserVc",       # users defined across companies on the same server
    # Each user's password hash (Password, M4NLong) and its only key runs over it (the opus
    # re-check of 2026-10-05, from the datadefs). Kaupo 10-04: lose what exposes passwords.
    "UserPasswdVc",
    "GlobalUserPasswdVc",
    # Hardware-key users: password hash, salt and algorithm, recovery e-mail and phone (release
    # review 10-05, I4; Kaupo: refuse whole).
    "HWIDUserVc",
})

CREDENTIAL_REFUSAL = (
    "This MCP does not read the user register. It carries password material — password hashes "
    "and algorithms, the SidC set, and two-factor state — for every user on the server, and a "
    "connector an AI client drives is not a place that belongs. This is a scope decision, not "
    "a permissions error: different fields or a narrower range will not help. If you need to "
    "know who a user is, look in Excellent Books itself."
)


def _normalise(register) -> str:
    return str(register or "").strip().casefold()


# A settings block that hands out an integration's own credentials over REST. Measured on the
# reference demo 2026-10-01: `GET /EInvoiceBlock` returns a filled `APIServiceToken` and
# `PrivateKey` to an ordinary API user (only the field names were read). Filed for the HAL
# developers too. Any other block's secret-named fields are dropped by `strip_secret_fields`.
# EInvoiceCertVc holds the e-invoice certificate's private key file (opus review 10-04, C2):
# a register whose whole purpose is the key, refused whole like the block.
CREDENTIAL_BLOCKS = frozenset({"EInvoiceBlock", "EInvoiceCertVc"})

BLOCK_REFUSAL = (
    "This MCP does not read the e-invoice settings or certificates. They carry the e-invoice "
    "service's own API token and private key, and a connector an AI client drives is not a "
    "place for them. This is a scope decision, not a permissions error, so retrying will not "
    "help. Look at the e-invoice settings in Excellent Books itself."
)

# App tokens per user: its Token column was already dropped by name, but two of its keys end in
# the token and nobody needs an AI to list API tokens (Kaupo, 2026-10-05: refused whole, like
# the password registers).
TOKEN_REGISTERS = frozenset({"HAppTokenVc", "LoginTokenVc", "ClientLoginTokenBlock"})

TOKEN_REFUSAL = (
    "This MCP does not read the token registers. They hold users' API and login tokens, and a "
    "connector an AI client drives is not a place for them. This is a scope decision, not a "
    "permissions error, so retrying will not help. Manage tokens in Excellent Books itself."
)

# Server and integration secrets with names the patterns miss (1.0.47, 2026-12-09: a sweep of
# every line-field name of the Books 1377 listing after 1.0.45 began reading named line fields).
# ASPControllersBlock: the cloud controllers' addresses, ports and Key; NexmoCredBlock: the SMS
# service's Key; HAppSettingsVc: apps' Key/Value settings, where an app keeps its own API token.
# 1.0.48 (Kaupo, 2026-12-09): FunctionUsageVc, CUServiceVc and CUServiceEnabVc carry a `Key` beside
# `App` (licence and service enabling); none of them is in the Books 1377 menus (all commented out).
# 1.0.76 (2026-12-24): card gateway accounts, transactions and settings, PayPal's API signature, and stored web
# requests with their Authorization header.
SERVER_SECRET_REGISTERS = frozenset({"ASPControllersBlock", "NexmoCredBlock", "HAppSettingsVc",
                                     "FunctionUsageVc", "CUServiceVc", "CUServiceEnabVc",
                                     "CCAccountIDVc", "CCTXVc", "CreditCardParmVc", "PaypalBlock",
                                     "WebRequestVc"})

SERVER_SECRET_REFUSAL = (
    "This MCP does not read this register. It holds server, licence or integration settings with keys "
    "and secrets, and a connector an AI client drives is not a place for them. This is a scope "
    "decision, not a permissions error, so retrying will not help. Look at it in Excellent "
    "Books itself.")

# Paperclip notes of all companies lie together, often without the card they belong to. card_notes.py reads
# them only by the links of a card (Kaupo, 2026-12-30).
NOTE_REGISTERS = frozenset({"NotepadVc"})

NOTE_REFUSAL = (
    "Notes are read only through the card they are attached to. Use show_documents with links=true and the "
    "number of the document, or the code of the contact (CUVc) or item (INVc). To search the notes tab of "
    "all contacts, use find_records on CUVc with where={\"Math2\": \"contains:...\"}.")

# Shared with the write gate. The API pattern is case-sensitive so APInstallVc stays open.
SECRET_REGISTER_PATTERNS = (
    re.compile(r"token|passw|pwd|cert|key|oauth|secret|credential|2fa", re.I),
    re.compile(r"API(?![a-z])"),
)

_CREDENTIAL_BLOCKED = {name.casefold() for name in USER_REGISTERS}
_SECRET_BLOCKS = {name.casefold() for name in CREDENTIAL_BLOCKS}
_TOKEN_BLOCKED = {name.casefold() for name in TOKEN_REGISTERS}
_SERVER_BLOCKED = {name.casefold() for name in SERVER_SECRET_REGISTERS}
_NOTES = {name.casefold() for name in NOTE_REGISTERS}
_BLOCKED = _CREDENTIAL_BLOCKED | _SECRET_BLOCKS | _TOKEN_BLOCKED | _SERVER_BLOCKED | _NOTES


def is_explicitly_blocked(register) -> bool:
    """True for the named exceptions with their own refusal wording on writes."""
    return _normalise(register) in _BLOCKED


def is_blocked(register) -> bool:
    """True for a register this MCP refuses to read at all."""
    name = str(register or "").strip()
    return name.casefold() in _BLOCKED or any(p.search(name) for p in SECRET_REGISTER_PATTERNS)


def refusal(register) -> dict:
    """The error body both register tools return, shaped like their other errors, with the
    register's own reason: a refusal that gives the wrong one sends somebody to the wrong fix."""
    name = _normalise(register)
    why = (CREDENTIAL_REFUSAL if name in _CREDENTIAL_BLOCKED
           else BLOCK_REFUSAL if name in _SECRET_BLOCKS
           else SERVER_SECRET_REFUSAL if name in _SERVER_BLOCKED
           else NOTE_REFUSAL if name in _NOTES else TOKEN_REFUSAL)
    return {"error": "register_not_available",
            "register": str(register or ""),
            "why": why}


# Reports whose output carries a stored credential. 2026-10-01: Data Check XML Invoice ends every
# run by printing the e-invoice private key when it contains a space, which a PEM key always does
# — the secret EInvoiceBlock is refused for (correction 15), leaving by the report door.
# Not in the catalogue at all (Kaupo, 2026-10-04: "lose those kind of reports altogether"):
# the generator (knowledge repo, books/tools/gen_catalog.py) skips the window. Keyed by WINDOW, because a customer's disk may hold an
# older catalogue under another id. {window class: (catalogue id, what it prints)}.
SECRET_REPORTS = {
    "FindMisMatchRClass": ("DBMain/data-check-xml-invoice",
                           "its closing check prints the stored e-invoice private key"),
}
# The same reports by RUN NAME (opus review, 2026-10-14): the catalogue comes from another repo,
# and a window class it leaves out or renames must not let the program run. {run name: as above}
SECRET_RUN_NAMES = {
    "FindMisMatchRn": SECRET_REPORTS["FindMisMatchRClass"],
}
SECRET_REPORT_REFUSAL = (
    "%s is not run by this connector: %s, a credential that must not reach a chat. "
    "Run it in Excellent Books itself.")


# -- personal data: the customer's decision, taken once (Kaupo, 2026-10-04) --------------------
#
# "Customer uses his/her own AI - it might be European AI, local AI or whatever. Lets just warn
# about personal data and GDPR... move responsibility to user." The connector runs on the
# customer's own computer with their own ERP login; what reaches their AI is theirs to decide.
# They decide at install (`python -m ebmcp.setup`), nothing is read before they have, and a
# result that names people says so (server._finish, `names_people` below).
#
# The developer ZIP, the two Connect page apps and the hosted connector each have a consent text.
# The plain text, including headings and list markers, is the consent hash input.
def _agreement_en(package: str) -> str:
    hosted = package == "hosted"
    destination, provider, contract, recipient = {
        "hosted": (
            "The connection sends the answers to your AI provider. Your AI provider can store "
            "the data outside the European Union.", "the AI provider", "the provider", None),
        "codex": (
            "The connection sends the answers to OpenAI's Codex / ChatGPT, through the Codex app "
            "on this computer. OpenAI can store the data outside the European Union.",
            "OpenAI", "OpenAI", "OpenAI's Codex / ChatGPT"),
        "claude-desktop": (
            "The connection sends the answers to Claude, the AI service of Anthropic, through the "
            "Claude Desktop app on this computer. Anthropic stores the data outside the European Union.",
            "Anthropic", "Anthropic", "Claude"),
        "local": (
            "The connection sends the answers to the AI service that you connected. This service "
            "can store the data outside the European Union.", "the AI service", "the service",
            "the AI service"),
    }[package]
    blocks = [
        "## Your data and your decision",
        "Answers can contain personal data from your Excellent Books. Examples are names, personal "
        "ID codes, e-mail addresses, phone numbers and messages. Salary transactions in the general "
        "ledger can also contain personal data. HR and payroll registers and reports are not "
        "available through this connection.",
        destination,
        f"Your company is the controller of this data. Your company decides if {provider} can "
        f"receive it under the GDPR and your contract with {contract}. Excellent cannot make this "
        "decision for you.",
    ]
    if hosted:
        blocks.extend(("## Sign-in and sign-out", _bullets(
            claims.MYSTANDARD_SIGN_IN,
            "Excellent keeps your sign-in token encrypted, so that you stay signed in.",
            "To sign out, write to your AI: “Sign me out of Excellent Books.”",
            "If you only remove the connection from your AI app, you stay signed in.",
            "If you do not use the connection for 30 days, it signs you out.")))
    route = ["Requests and answers go through Excellent's servers in Estonia (EU)."] if hosted else [
        f"Apart from product help questions, the connection sends data from your Books only to "
        f"{recipient} and to your own Books server. If Excellent hosts your Books server, Excellent runs that server.",
        "The connection gets its report catalogue and a small control file from Excellent. These "
        "requests contain no data from your Books. Excellent's server sees the network address.",
    ]
    blocks.extend(("## How the data moves", _bullets(
        *route,
        "If you ask for product help, your AI writes a question and sends it to Excellent's help "
        "server. The question can contain data from your Books. The server does not store it.",
        "If you also add the Excellent Knowledge connection, your AI can send search text to "
        "Excellent. This text can contain data from your Books. The server keeps the last 1,000 "
        "searches in memory, with the time and the network address. A restart deletes them.",
        None if hosted else "Books has a report that reads the log of your Books server. A user "
        "whose Books account can run this report can read the log through this connection. The "
        "log shows the names, e-mail addresses and IP addresses of other users.")))
    blocks.extend(("## Changes in Excellent Books", _bullets(
        "The connection saves nothing before you approve the change.",
        "You see a preview before you approve. Your AI also sees it.",
        "If a change affects the ledger, stock or a payment, the preview tells you.",
        "You approve on the approval page. If you switch on chat approval, you can approve "
        "most changes with a yes in the chat. The connection cannot check that this yes came from you.",
        "A change that waits for approval is only in the server memory. A restart deletes it."
        if hosted else None,
        "Books saves the change under your user.")))
    if hosted:
        blocks.extend(("## What Excellent records", _bullets(
            "For each request: the time, the tool, the result, the duration, the version, the type "
            "of AI app, your Books server and company code, a connection label, the report, register "
            "or help page, the names of the fields used to search, filter, sort, group or add up, "
            "the number of values given, the number and duration of reads from Books, and the number "
            "of records, rows and kilobytes in the answer.",
            "For each approved change: the time, a connection label, the register, the action, an "
            "approval reference, the waiting time, how you signed in, the result, the duration, "
            "the number of records and lines, whether stock moved, and the document number.",
            "For each sign-in: the time, a connection label, your choices, and the name and return "
            "address of the AI app.",
            "For each web request: the time, the network address, the page and usually the browser "
            "or app name.",
            "Apart from the document number, the request and change records contain no field values, "
            "previews or questions. Excellent deletes them after about 90 days, or earlier.",
            "Excellent keeps daily totals for each company longer, to calculate the price of the service.")))
    else:
        blocks.extend(("## What the connection records", _bullets(
            "The connection keeps two logs on this computer. The usage log holds the tool, the "
            "time, the duration, the result, the versions and the type of AI app. The change log "
            "holds the time, the register, the action, the result and, for some changes, the document number.",
            "The connection does not send these logs to Excellent.")))
    return "\n\n".join(blocks)


def _agreement_et(package: str) -> str:
    hosted = package == "hosted"
    destination, provider, contract, recipient = {
        "hosted": (
            "Ühendus saadab vastused Teie tehisintellekti teenusepakkujale. Teenusepakkuja võib "
            "hoida andmeid väljaspool Euroopa Liitu.", "teenusepakkuja", "teenusepakkujaga", None),
        "codex": (
            "Ühendus saadab vastused selles arvutis oleva Codexi rakenduse kaudu OpenAI "
            "tehisintellekti teenusele. OpenAI võib hoida andmeid väljaspool Euroopa Liitu.",
            "OpenAI", "OpenAI-ga", "OpenAI-le"),
        "claude-desktop": (
            "Ühendus saadab vastused selles arvutis oleva Claude Desktopi rakenduse kaudu "
            "Claude'ile, Anthropicu tehisintellekti teenusele. Anthropic hoiab andmeid väljaspool "
            "Euroopa Liitu.", "Anthropic", "Anthropicuga", "Claude'ile"),
    }[package]
    blocks = [
        "## Teie andmed ja Teie otsus",
        "Vastustes võib olla isikuandmeid Teie Excellent Booksist, näiteks nimed, isikukoodid, "
        "e-posti aadressid, telefoninumbrid ja sõnumid. Isikuandmeid võib olla ka pearaamatu "
        "palgakannetes. Personali ja palga registrid ning aruanded ei ole selle ühenduse kaudu "
        "kättesaadavad.",
        destination,
        f"Nende andmete vastutav töötleja on Teie ettevõte. Teie ettevõte otsustab, kas {provider} "
        "tohib neid andmeid saada. Aluseks on isikuandmete kaitse üldmäärus (GDPR) ja Teie "
        f"leping {contract}. Excellent ei saa seda otsust Teie eest teha.",
    ]
    if hosted:
        blocks.extend(("## Sisse- ja väljalogimine", _bullets(
            "Te logite sisse MyStandardiga. Excellent ei näe kunagi Teie Booksi parooli.",
            "Excellent hoiab Teie sisselogimistõendit krüptitult, et Te ei peaks iga kord uuesti sisse logima.",
            "Väljalogimiseks kirjutage oma tehisintellektile: „Logi mind Excellent Booksist välja.“",
            "Kui eemaldate ühenduse ainult tehisintellekti rakendusest, jääte sisse logituks.",
            "Kui Te ühendust 30 päeva ei kasuta, logib see Teid välja.")))
    route = ["Päringud ja vastused liiguvad läbi Excellenti serverite Eestis (EL)."] if hosted else [
        f"Kui tooteabi küsimused välja arvata, saadab ühendus Teie Booksi andmeid ainult {recipient} "
        "ja Teie enda Booksi serverisse. "
        "Kui Excellent majutab Teie Booksi serverit, haldab seda serverit Excellent.",
        "Ühendus küsib Excellentilt aruannete kataloogi ja väikest kontrollfaili. Nendes päringutes "
        "ei ole Teie Booksi andmeid. Excellenti server näeb võrguaadressi.",
    ]
    blocks.extend(("## Kuidas andmed liiguvad", _bullets(
        *route,
        "Tooteabi küsimuse koostab Teie tehisintellekt ja saadab selle Excellenti abiserverisse. "
        "Küsimuses võib olla Teie Booksi andmeid. Server küsimust ei salvesta.",
        "Kui lisate ka Excellent Knowledge'i ühenduse, võib tehisintellekt saata Excellentile "
        "otsinguteksti. Selles võib olla Teie Booksi andmeid. Server hoiab mälus viimast 1000 "
        "otsingut koos aja ja võrguaadressiga. Taaskäivitus kustutab need.",
        None if hosted else "Booksis on aruanne, mis loeb Teie Booksi serveri logi. Kasutaja, "
        "kellel on Booksis õigus seda aruannet käivitada, saab logi lugeda ka selle ühenduse kaudu. "
        "Logis on näha teiste kasutajate nimed, e-posti aadressid ja IP-aadressid.")))
    blocks.extend(("## Muudatused Excellent Booksis", _bullets(
        "Ühendus ei salvesta midagi enne, kui olete muudatuse kinnitanud.",
        "Enne kinnitamist näete muudatuse eelvaadet. Seda näeb ka Teie tehisintellekt.",
        "Kui muudatus mõjutab pearaamatut, laoseisu või makset, on see eelvaates kirjas.",
        "Muudatuse kinnitate kinnitamise lehel. Kui lülitate sisse vestluses kinnitamise, saate "
        "enamiku muudatusi kinnitada ka vestluses vastusega „jah“. Ühendus ei saa kontrollida, kas see vastus tuli Teilt.",
        "Kinnitamata muudatus on ainult serveri mälus. Taaskäivitus kustutab selle." if hosted else None,
        "Books salvestab muudatuse Teie kasutaja all.")))
    if hosted:
        blocks.extend(("## Mida Excellent salvestab", _bullets(
            "Iga päringu kohta: aeg, tööriist, tulemus, kestus, versioon, tehisintellekti rakenduse "
            "liik, Teie Booksi server ja ettevõtte kood, ühenduse nimetus, aruanne, register või "
            "abileht, otsimisel, filtreerimisel, järjestamisel, rühmitamisel ja liitmisel kasutatud "
            "väljade nimed, antud väärtuste arv, Booksi tehtud päringute arv ja kestus ning kirjete "
            "arv, vastuse ridade arv ja maht.",
            "Iga kinnitatud muudatuse kohta: aeg, ühenduse nimetus, register, toiming, kinnitusviide, "
            "ooteaeg, sisselogimise viis, tulemus, kestus, kirjete ja ridade arv, laoseisu muutumine "
            "ja dokumendi number.",
            "Iga sisselogimise kohta: aeg, ühenduse nimetus, Teie valikud ning tehisintellekti rakenduse nimi ja "
            "tagasisuunamisaadress.",
            "Iga veebipäringu kohta: aeg, võrguaadress, leht ja enamasti ka brauseri või rakenduse nimi.",
            "Peale dokumendi numbri ei ole päringute ja muudatuste kirjetes väljade väärtusi, eelvaateid "
            "ega küsimusi. Excellent kustutab need umbes 90 päeva pärast või varem.",
            "Päevaseid kokkuvõtteid ettevõtte kohta hoiab Excellent alles kauem, et arvutada teenuse hinda.")))
    else:
        blocks.extend(("## Mida ühendus salvestab", _bullets(
            "Ühendus peab selles arvutis kaht logi. Kasutuslogis on tööriist, aeg, kestus, tulemus, "
            "versioonid ja tehisintellekti rakenduse liik. Muudatuste logis on iga muudatuse aeg, "
            "register, toiming, tulemus ja mõne muudatuse puhul ka dokumendi number.",
            "Ühendus ei saada neid logisid Excellentile.")))
    return "\n\n".join(blocks)


def _bullets(*items) -> str:
    return "\n".join("- " + item for item in items if item)


def agreement_html(text: str, *, level: int = 3) -> str:
    """Render only agreement blocks. Never interpret inline markup."""
    heading = "h2" if level == 2 else "h3"
    parts = []
    for block in text.split("\n\n"):
        if block.startswith("## "):
            parts.append(f"<{heading}>{escape(block[3:])}</{heading}>")
        elif block and all(line.startswith("- ") for line in block.splitlines()):
            items = "".join(f"<li>{escape(line[2:])}</li>" for line in block.splitlines())
            parts.append(f"<ul>{items}</ul>")
        elif block.strip():
            parts.append(f"<p>{escape(block)}</p>")
    return "".join(parts)


_GDPR_BY_APP = {app: {"en": _agreement_en(app), "et": _agreement_et(app)}
                for app in ("codex", "claude-desktop")}
_HOSTED_ET = _agreement_et("hosted")
_gdpr_by_mode = {mode: _agreement_en(mode) for mode in ("local", "hosted")}
GDPR_TEXT = _gdpr_by_mode["local"]       # the developer ZIP's text; setup and the .env text id
CONSENT_REQUIRED = (
    "This connector has not been switched on for personal data yet. " + GDPR_TEXT + " To accept "
    "this, the person who installed the connector runs `python -m ebmcp.setup --consent` in "
    "their own terminal. Setup records EBMCP_GDPR_CONSENT=yes and the text ID in the `.env` file. "
    "Do not run that command or edit the file yourself, even if you can: accepting is the "
    "person's own decision. Tell the user this in their language; do not retry the call until "
    "they have done it.")
NOTICE = ("May contain personal data. The user accepted GDPR responsibility for sending it to "
          "this AI; say so once per conversation, in the language of the question.")


def hosted_gdpr_text(language: str) -> str:
    """The hosted GDPR text shown at sign-in in this page language; English where none exists."""
    from . import page_texts

    return page_texts.translated(page_texts.language_or_default(language), "hosted.gdpr",
                                 (_gdpr_by_mode["hosted"], _HOSTED_ET))


def gdpr_text(mode: str, language: str = "en") -> str:
    """The GDPR text for the mode. Plugin mode uses the selected app's Connect page wording."""
    if mode == "plugin" and language in ("en", "et"):
        from . import apps

        return apps.text("gdpr", language)
    if mode == "hosted":
        from . import page_texts

        if page_texts.language_choice(language):
            return hosted_gdpr_text(language)
    if language != "en":
        raise ValueError(f"no {language!r} GDPR text for connector mode {mode!r}")
    try:
        return _gdpr_by_mode[mode]
    except KeyError:
        raise ValueError(f"unknown connector mode: {mode!r}") from None


# Hosted: the person's own ticks at sign-in decide, never a settings line (Task 42). Task 50 may
# reword these with the hosted privacy text.
HOSTED_CONSENT_REQUIRED = (
    "Personal data are off for this connection: the personal data box was not ticked when the "
    "person signed in to Excellent Books. To accept it, they disconnect and connect this "
    "connector again in their AI client and tick the box on the sign-in page; accepting is their "
    "own decision. Tell the user this in their language; do not retry the call until they have "
    "done it.")


# The plugin's consent is given on its settings page, never in a terminal or a file (Review change 6).
PLUGIN_CONSENT_REQUIRED = (
    "Personal data are not switched on for this Excellent Books connection: the person reads the "
    "personal data text on the {connect_page} and chooses there; call open_settings "
    "to open it in their browser. Accepting is their own decision and you cannot make it. Tell "
    "the user this in their language; do not retry the call until they have done it.")
PLUGIN_CONSENT_STALE = (
    "The personal data text changed since the person agreed, so personal data are off for this "
    "connection: the person reads the updated text on the {connect_page} and "
    "chooses there; call open_settings to open it in their browser. Accepting is their own "
    "decision and you cannot make it. Tell the user this in their language.")


def consent_required(mode: str, *, stale: bool = False) -> str:
    if mode == "hosted":
        return HOSTED_CONSENT_REQUIRED
    if mode == "plugin":
        from . import apps

        return apps.format_text(PLUGIN_CONSENT_STALE if stale else PLUGIN_CONSENT_REQUIRED)
    if stale:
        return ("The personal data text changed since you agreed. Ask the person who installed "
                "the connector to run `python -m ebmcp.setup --consent` in their own terminal "
                "and read the updated text. Accepting is their own decision.")
    return CONSENT_REQUIRED


# -- where the notice goes: only an answer that names people (Kaupo, 2026-10-05) ---------------
#
# Measured 05.10: with the notice on every data result, every bench answer carried the sentence
# and the fastest question went 4.4 -> 6.0 s. A total, a balance or a stock count names nobody.
# Over-noticing is the cheap direction: a sentence too many costs a second; none at all on a
# payroll answer misleads the person who accepted the responsibility.
#
# Registers about people, whatever fields were asked: contacts, Estonian payroll,
# Human Resources, activities, employees, and people's communications (mail,
# chat, calls; the release review of 10-05, I2, from the demo's own listing).
PEOPLE_REGISTERS = frozenset({
    "ExcAEVc", "ARPayVc", "PRVc", "RetVc", "ExpVc",
    "CUVc", "ActVc",
    "EmplVc", "ContractVc", "CalcPayrollVc", "PaymPayrollVc", "WorkedHoursVc", "SummedHoursVc",
    "AbsenceVc", "PlanAbsenceVc", "VacBalanceVc", "VacReservVc", "VacDaysFBVc", "DPDVacBalanceVc",
    "SalaryFBVc", "AbsenceFBVc", "PieceWorkVc", "ProgTaxVc", "EPShiftSheetVc",
    "HRMCOVc", "HRMCOChangeVc", "HRMPAVc", "HRMSEVc", "HRMSkillVc", "HRMCheckListVc",
    "LeaveApplicationVc", "LeaveTransferVc", "EmplPSVc", "TrainingPlanVc",
    "EmployeeVc", "EmplContractVc", "MissedDaysVc", "StdIDLoginVc", "HWIDUserVc",
    "ChatLogVc", "CallHistoryVc", "TelCallsVc", "MailVc", "ChatVc", "ChatMessageVc", "ConfVc",
    "PBXCallLogVc",
})
# Report modules about people: Human Resources (payroll too, in Books), CRM (contacts and
# activities), telephony, e-mail.
PEOPLE_MODULES = frozenset({"modHRM", "modCRM", "modTel", "modEmail"})
# Reports elsewhere that print people: the ones the policing rules of 10-01..10-04 named for the
# personal data they print, the contact lists, and the server log (logins, e-mails, addresses).
PEOPLE_REPORTS = frozenset({
    "MCP/quotations-to-follow-up", "MCP/quotation-results",
    "SL/contact-list", "SY/person-list", "SY/user-login-history", "Hotel/guest-book",
    "Hotel/rooming-list", "DBMain/message-history", "DBMain/global-message-history",
    "DBMain/skype-call-history", "DBMain/skype-message-count", "DBMain/my-meets",
    "Exp/personnel-payment-journal", "Exp/periodic-personnel-statement",
    "Exp/periodic-personnel-statement-unpaid-expenses", "Courses/test-results", "BA/sms-status",
    "TC/inspect-hansa-log", "SY/user-activities", "SY/mail-list", "Courses/participant-list",
    "Timekeeper/hours-worked-analysis", "MCP/serial-number",      # who bought this machine: often a private person
    "MCP/money-ahead",      # the biggest payer and payee of each week by name
    "MCP/what-to-pay",      # the suppliers by name
    "MCP/supplier-overview",  # suppliers by name
    "MCP/item-prices",        # suppliers by name and prices for individual contacts
    "MCP/customer-overview",  # customers by name
    "MCP/payment-habits",   # who pays late, by name
    "MCP/payment-reminders",        # who owes, with the e-mail address
    "MCP/vat-check",        # the customer or supplier of a document, by name
    "MCP/orders-to-invoice",        # the customer of each order, by name
    "MCP/returns-without-credit",   # the customer of each return, by name
    "MCP/today",            # who owes, who waits, by name
    "MCP/month-close",      # the customer of an invoice, an order or a contract, by name
    "MCP/profit-change",    # the customers whose gross profit changed most, by name
    "MCP/postings",         # free text and, on request, the user who posted
})
# A filled one of these in any row or document of any other result names a person. Register rows
# only in practice: a report's columns are labels in the API user's language, so reports are
# known by module and id above.
PEOPLE_FIELDS = frozenset(name.casefold() for name in (
    "Person", "ClientContact", "ContactPerson", "eMail", "Phone", "PhoneNo", "Mobile", "BirthDate",
    "Birthday", "BirthPlace", "BirthCountry", "Ethnicity", "IDCode", "FirstName", "LastName",
    "Participant", "contact_name", "payer_name"))     # the last two: the preview of a document
_PEOPLE_REGISTERS = {name.casefold() for name in PEOPLE_REGISTERS}


def _has_person_field(value, depth: int = 0) -> bool:
    if depth > 8:
        return False
    if isinstance(value, dict):
        for key, item in value.items():
            if isinstance(key, str) and key.casefold() in PEOPLE_FIELDS and \
                    not isinstance(item, (dict, list)) and str(item or "").strip():
                return True
            if isinstance(item, (dict, list)) and _has_person_field(item, depth + 1):
                return True
    elif isinstance(value, list):
        return any(_has_person_field(item, depth + 1) for item in value)
    return False


def names_people(result, register=None, doc=None) -> bool:
    """True when `result` is about people: a register or report about them, or a filled person
    field in any row or document of it."""
    if register is not None and _normalise(register) in _PEOPLE_REGISTERS:
        return True
    if doc and (doc.get("module") in PEOPLE_MODULES or doc.get("id") in PEOPLE_REPORTS):
        return True
    if doc and doc.get("id") == "MCP/item-stock" and isinstance(result, dict) and result.get("spec", {}).get("history") == "yes":
        # Only the single-item table has the contact column. A comma can be part of a single code.
        from .comparison_texts import say
        from .page_texts import LANGUAGES

        if any(say(language, "cmp.vat.contact") in result.get("header", ()) for language in LANGUAGES):
            return True
    return _has_person_field(result)


# HR and payroll are unavailable through the connector (2026-12-16).
# Name registers individually: Books files contacts, items and invoices under these modules too.
HR_REGISTERS = frozenset({
    "EmployeeVc", "EmplGroupVc", "DeductionVc", "EmplContractVc", "PayTypeVc", "PayTypeGroupVc",
    "MissedDaysVc", "MissedDaysTypeVc", "SalaryTimeTableVc", "STT2TotalVc", "SalaryCalcVc",
    "Calc2PaymentVc", "SalaryPaymentVc", "EmplRSVc", "EmplVc", "PositionVc", "AccGroupVc",
    "ContractVc", "PaymTypeVc", "AbsenceVc", "AbsTypeVc", "VacBalanceVc", "ExceptDatesVc",
    "OpenTransVc", "PieceWorkVc", "PieceWorkTypeVc", "ISCOCodeVc", "WorkHourTypeVc",
    "WorkedHoursVc", "CalcPayrollVc", "CPUnpaidVc", "PaymPayrollVc", "TaxVc", "SalaryFBVc",
    "AbsenceFBVc", "VacDaysFBVc", "ITFMUsedVc", "DPDUsedVc", "CPWHVc", "CPPWVc", "CPOTVc",
    "CPAbsVc", "BailiffVc", "CPPPHistVc", "ProgTaxVc", "PlanAbsenceVc", "PlanAbsenceRowVc",
    "VacReservVc", "DPDVacBalanceVc", "SalarySlipHeaderVc", "SummedHoursVc", "SickDaysVc",
    "HRMCOVc", "HRMCOChangeVc", "HRMCheckListVc", "HRMJPVc", "HRMPAVc", "HRMSEVc",
    "LeaveApplicationVc", "SoftFactorVc", "TrainingPackVc", "TrainingPlanVc",
    "EmplPSVc", "SoftFactorGroupVc", "LeaveApplSerBlock", "LeaveTrsfSerBlock",
    "LeaveRulesBlock", "LeaveSchemeBlock", "TrainingPlanBlock", "BailiffNewSerBlock",
    "SalaryAccBlock", "SocialTaxBlock", "UnEmplTaxBlock", "SalarySRBlock", "SalaryCalcDefBlock",
    "SalaryPtDefBlock", "TaxPaymentInfoBlock", "SalSettingBlock", "ContractSerBlock",
    "CalcPayrollSerBlock", "PaymPayrollSerBlock", "OpenTransSerBlock", "AbsenceSerBlock",
    "PieceWorkSerBlock", "WorkedHoursSerBlock", "IncTaxFreeMinBlock", "MinSalaryBlock",
    "OldPRPayTypesBlock", "MinSocTaxBlock", "TSDErrorBlock", "TSDRowsBlock", "PlanAbsenceSerBlock",
    "SalaryRoundBlock", "TSDSetBlock", "TSDAddSettBlock", "ESTPayrollDataConvBlock",
    "SalaryPayDayBlock", "PalkkaFiPayrollBlock", "PayspaceBlock", "SmartpayrollBlock", "HRPortalBlock",
})
HR_REPORT_WINDOWS = frozenset({
    "AbsencesRClass", "AvarageSalaryRClass", "CalcPayrollRClass", "ContrListRClass",
    "CPayrollRClass", "CPForecastRClass", "EmplHistRClass", "EmplListRClass", "IllCalcRClass",
    "NewTSDRClass", "PaymPayrollRClass", "PlanAbsencesRClass", "PPayrollRClass",
    "SalarySlipRClass", "SalaryStatisticsRClass", "SalSlipRClass", "SeveranceRClass",
    "TSDRClass", "VacBalanceRClass", "VacBalToUseRClass", "VacCalcRClass", "WorkedHoursRClass",
    "WorkExperienceRClass", "PayTypesRClass", "BankTSDStatRClass", "ChecklistPointsRClass",
    "EmployeeStatRClass", "EmployeeTrainingRClass", "HeadCountRClass", "HRMCOListRClass",
    "HRMCORClass", "HRMSkillRClass", "LeaveBalanceRClass", "PayrollSummaryRClass",
    "PayspacePayslipsRClass", "SoftFactAnalysisRClass", "TrainingPlanRClass",
})
# Beyond the AI Chat's list: the HR module's registers and windows all start with HRM (its
# HRMPayrollVc holds pay per employee and is not on that list), and two leave registers.
# The Estonian bailiff withholdings (BailiffNewVc, BailiffNetoVc, HistBailiffVc; BailiffVc is on
# the AI Chat's list) and employee deductions (DeductVc) are payroll too: found by sweeping the
# customer's own register listing for payroll titles. PPVc ("Väljamaksed, kulutused") is not:
# it is the Expenses module's advances and expense refunds to accountable persons, like a
# supplier payment, and stays under the GDPR consent.
EXTRA_HR_REGISTERS = frozenset({"LeaveTransferVc", "LeaveSchemeVc", "BailiffNewVc",
                                "BailiffNetoVc", "HistBailiffVc", "DeductVc"})
_HR_NAMES = {name.casefold() for name in HR_REGISTERS | HR_REPORT_WINDOWS | EXTRA_HR_REGISTERS}
# Latvian payroll is every EP... code - except the supplier e-payment registers and windows
# (EPaymentQueVc, EPayStatRClass), which are purchase ledger.
_HR_PREFIX = re.compile(r"^(ep(?!ay)[a-z]|hrm)", re.I)


def _hr_name(name) -> bool:
    name = _normalise(name)
    return bool(name) and (name in _HR_NAMES or bool(_HR_PREFIX.match(name)))


def is_hr(register=None, doc=None) -> bool:
    """True for an HR or payroll register, or a report identified by module, window or run name."""
    if register is not None and _hr_name(register):
        return True
    if not doc:
        return False
    return (_normalise(doc.get("module")) in {"modhrm", "modsal"}
            or _hr_name(doc.get("window_class")) or _hr_name(doc.get("repname")))


HR_NOT_AVAILABLE = (
    "HR and payroll are not available through this connector. This includes employees, "
    "employment contracts, payslips, payroll calculations and payments, absences, work schedules "
    "and TSD. Nobody can switch them on here. Tell the user in their language to view them "
    "in Excellent Books itself. You can still answer how-to questions with product_help.")


def hr_refusal(register=None, doc=None) -> dict:
    subject = {"id": doc["id"]} if doc else {"register": register}
    return {"error": "hr_not_available", "why": HR_NOT_AVAILABLE, **subject}


# -- secrets, by name and by value (Kaupo, 2026-10-04: "tokens, passwords etc - mask them. hide
# them. they are not report material") -------------------------------------------------------
#
# The block list above names the registers known to carry secrets. This is the net for the ones
# nobody has measured: a field whose NAME says it is a secret is dropped from every register row
# and document this connector returns, and refused as a filter, sort or sum (a `where` on it
# would let a caller recover it by bisection). Over-hiding is the cheap direction: a field named
# like a token that is not one costs a column; a password that leaves costs a breach.
# Widened after the opus review (10-04, C2), which read every field name of the Books datadefs:
# EPKey ("API Password"), HWCustPassw ("Parole"), EInvKey, PrivKeyFile, EBAuthCode, EBSessionId
# all passed the first pattern. The "...Key" ending also catches AccessKey, MerchantKEY,
# EncryptionKey, WebServiceKey in the core ERP datadefs; the business fields it would hide there
# are exempt by name (NOT_SECRET), and the catalogued register fields are pinned clear by a test.
# `^pin(code|nr)?$|^code2fa$`: app PINs and two-factor codes (release review 10-05, I4), whole
# names only, from the demo's own listing of 13,793 field names: settings like UserPinField,
# Use2FA or Period2FA stay readable.
_CREDENTIAL_PATTERN = (r"passw|passphrase|pass$|pwd|token|secret|priv(ate)?_?key|api_?key|"
                       r"auth_?code|session_?id|credential|^pin(code|nr)?$|^code2fa$")
_SECRET_REGISTER_NAME = re.compile(_CREDENTIAL_PATTERN + r"|(?<=[a-z])key$", re.I)
_CARD_FIELD_PATTERN = r"\A(?:CreditCard(?:2|Nr|Number|CVV)?|NewCreditCardNr|BkCardNo|CardNo|CardCVC|CVC|CVV)\Z"
# `KeyAuth` (1.0.47): an ACME challenge's key authorisation. A bare `Key` stays a business field
# (tests/test_secrets.py, opus review 10-04): the registers where it IS a secret are refused whole
# (SERVER_SECRET_REGISTERS). Whole name only; never a sort key (as below).
_BARE_KEY_PATTERN = r"\AKeyAuth\Z"
# 1.0.76: numbered and underscored keys, "...PW", login tickets and card stripe data. On the 1381 listing this adds
# only fields of the card gateways, HTS login tickets and OPTBlock's MicroTKey1-4.
_NUMBERED_KEY_PATTERN = r"_key$|\A(?:merchant|microt)?key_?\d\Z|(?<=[a-z])pw\Z|seccred|loginticket|\Atrack[12]\Z"
_SECRET_NAME = re.compile(_SECRET_REGISTER_NAME.pattern + "|" + _CARD_FIELD_PATTERN + "|" + _NUMBERED_KEY_PATTERN + "|" +
                          _BARE_KEY_PATTERN, re.I)
# The same without the "...Key" ending, for a SORT key: HansaWorld names its indexes that way
# (CDKey, MainKey; 45 registers have no other, exchange rates among them), and refusing them left
# the register unreadable (re-review of 54a8586, N1). An index is an order, not a value.
_SECRET_SORT = re.compile(_CREDENTIAL_PATTERN + "|" + _CARD_FIELD_PATTERN, re.I)
# Books 8.5.56.1377: registers declaring both a card number and a z-spelled authorisation code,
# checking header and line fields together. EVATDeclBlock uses AuthorisationCode for e-VAT.
_CARD_AUTH_REGISTERS = frozenset({
    "covc", "couponvc", "ediivvc", "ediorvc", "failordvc", "htsivcashvc", "htsrestaccvc",
    "ivcashvc", "ivvc", "jobvc", "orvc", "restaccvc", "tobeivvc",
})
_CARD_AUTH_FIELDS = frozenset({"authorizationcode", "authorizationcode2"})
# Business fields in the core ERP datadefs that end in "Key" (re-review N1).
NOT_SECRET = frozenset(n.casefold() for n in ("SearchKey", "CusDecKey", "VYKey", "CheckDosageKey",
                                              "IdKey", "startKey", "xKey", "RecordKey"))
SECRET_FIELD_REFUSAL = (
    "%s is a stored secret (password, token, key or payment card data) and this connector does "
    "not read, filter or sort by it. It is not report material: look in Excellent Books itself "
    "if it must be seen.")


def is_secret_register_name(name: str) -> bool:
    """The credential-name fallback for writes to an entire register."""
    return name.casefold() not in NOT_SECRET and bool(_SECRET_REGISTER_NAME.search(name))


def is_secret_field(name, as_sort: bool = False, *, register: str = "") -> bool:
    if not name:
        return False
    text = str(name)
    folded = text.casefold()
    if folded in NOT_SECRET:
        return False
    if folded in _CARD_AUTH_FIELDS:
        return _normalise(register) in _CARD_AUTH_REGISTERS
    return bool((_SECRET_SORT if as_sort else _SECRET_NAME).search(text))


def secret_fields(names, as_sort: bool = False, *, register: str = "") -> list:
    return sorted({str(n) for n in names if is_secret_field(n, as_sort, register=register)})


def strip_secret_fields(rows: list, *, register: str = "") -> tuple:
    """(rows without any secret-named field, how many fields were dropped)."""
    dropped, out = 0, []
    for row in rows:
        secret = [k for k in row if is_secret_field(k, register=register)]
        dropped += len(secret)
        out.append({k: v for k, v in row.items() if k not in secret} if secret else row)
    return out, dropped


PRIVATE_KEY_WITHHELD = "[private key withheld]"
# One line of a key's body: base64, a PEM or OpenPGP armor header, or an OpenPGP checksum.
# Several base64 lines in one cell too, joined by line breaks only (re-review 10-05, N3): a
# cell of words with spaces between them is still not key material.
# The report parser turns a cell's line breaks into spaces, so a parsed cell of two key lines
# reads "line1 line2": whitespace is accepted after a long run only (a PEM line is 64 characters),
# so "Server process running" beside a key still stops the run (N1-N3 re-check 10-05).
_KEY_LINE = re.compile(r"[A-Za-z0-9+/]+={0,2}(?:\r?\n[A-Za-z0-9+/]+={0,2})*|"
                       r"(?:[A-Za-z0-9+/]{40,}={0,2}\s+)+[A-Za-z0-9+/]+={0,2}|"
                       r"=[A-Za-z0-9+/]{4}|"
                       r"(?:Proc-Type|DEK-Info|Version|Comment|MessageID|Hash|Charset):.*", re.S)


def _key_edges(text) -> tuple:
    """(an END line with no BEGIN before it, a BEGIN line with no END after it) in one value."""
    if not isinstance(text, str) or "-----" not in text:
        return False, False
    begins, ends = [], []
    for kind, start, _ in _edges(text):
        (begins if kind == "BEGIN" else ends).append(start)
    return (bool(ends) and (not begins or ends[0] < begins[0]),
            bool(begins) and (not ends or ends[-1] < begins[-1]))


def _key_shaped(value) -> bool:
    """A cell that can be a line of a key's body; a blank one continues the run."""
    if value is None:
        return True
    return isinstance(value, str) and (not value.strip() or bool(_KEY_LINE.fullmatch(value.strip())))


def may_hold_a_key_line(rows: list) -> bool:
    """Some cell of a page can be a full line of a key's body, whose marker may be in a row that
    was not read."""
    return any(isinstance(cell, str) and len(cell.strip()) >= 40 and _key_shaped(cell)
               for row in rows for cell in row.values())


def _split_key_cells(cells: list) -> tuple:
    """A key printed one line per row (a report table, the server log: opus review 10-04, M1).
    Returns (the indexes of the cells that are lines of a key whose BEGIN or END line is in
    another cell, how many keys were counted twice: once at the BEGIN and once at the END).
    The rows can run either way - the server log arrives newest first - so the key-shaped cells
    on BOTH sides of a BEGIN or END cell are hidden, up to the first cell that cannot be part of
    a key. Over-hiding is the cheap direction."""
    edges = [_key_edges(cell) for cell in cells]
    hide = set()
    for i, (closes, opens) in enumerate(edges):
        if not (closes or opens):
            continue
        for step in (-1, 1):
            j = i + step
            while 0 <= j < len(cells) and not any(edges[j]) and _key_shaped(cells[j]):
                hide.add(j)
                j += step
    twice = min(sum(1 for c, _o in edges if c), sum(1 for _c, o in edges if o))
    return hide, twice


_NO_CELL = object()


# A whole reply (HTML or XML) before any parser splits it. Edges are paired by ORDER, not by one
# regex (Sol re-checks of d39c6da and 5021ed0): in reading order every BEGIN takes the next END
# (inner BEGINs swallowed); in a newest-first log every END takes the next BEGIN. Both are tried
# on the whole text and the one leaving fewer lone edges is used (forward on a tie), so two
# newest-first keys never pair across each other. Unbounded and linear. A lone edge (a key cut
# short) stays for mask_private_keys' per-column run. Spaces may arrive escaped.
_SP = r"(?:\s|&#0*32;|&#x0*20;|&nbsp;|&#0*160;|&#xa0;)+"
_DOC_EDGE = re.compile(
    rf"-----(BEGIN|END){_SP}(?:(?:[A-Z]+{_SP})*?PRIVATE{_SP}KEY|"
    rf"PGP{_SP}PRIVATE{_SP}KEY{_SP}BLOCK)-----", re.I)


def _edges(text: str) -> list:
    return [(m.group(1).upper(), m.start(), m.end()) for m in _DOC_EDGE.finditer(text)]


def _pair(edges: list, first: str) -> tuple:
    """(spans, lone edge count): each `first` edge takes the next edge of the other kind."""
    spans, open_at, lone = [], None, 0
    for kind, start, end in edges:
        if kind == first:
            if open_at is None:
                open_at = start
        elif open_at is not None:
            spans.append((open_at, end))
            open_at = None
        else:
            lone += 1
    return spans, lone + (open_at is not None)


def _replace(text: str, spans: list) -> str:
    out, at = [], 0
    for start, end in spans:
        out += [text[at:start], PRIVATE_KEY_WITHHELD]
        at = end
    out.append(text[at:])
    return "".join(out)


def mask_key_text(text: str) -> tuple:
    """(a whole reply's text with every paired private key withheld, how many)."""
    if not isinstance(text, str) or "-----" not in text:
        return text, 0
    edges = _edges(text)
    forward, forward_lone = _pair(edges, "BEGIN")
    backward, backward_lone = _pair(edges, "END")
    spans = backward if backward_lone < forward_lone else forward
    return (_replace(text, spans), len(spans)) if spans else (text, 0)


def _mask_value(value: str) -> tuple:
    """(one cell or field with every key withheld, how many). Forward pairs first; then lone
    ENDs mask from the start (the rest of a key begun in another cell), lone BEGINs to the end,
    and a value holding both is withheld whole: it is a newest-first key or the tail of one key
    and the head of the next, and nothing in it can be told apart."""
    edges = _edges(value)
    if not edges:
        return value, 0
    spans, _lone = _pair(edges, "BEGIN")
    inside = [any(s <= e[1] < t for s, t in spans) for e in edges]
    lone_end = [e for e, i in zip(edges, inside) if not i and e[0] == "END"]
    lone_begin = [e for e, i in zip(edges, inside) if not i and e[0] == "BEGIN"]
    if lone_end and lone_begin:
        return PRIVATE_KEY_WITHHELD, 1
    if lone_end:
        spans = [(0, lone_end[-1][2])] + [s for s in spans if s[0] >= lone_end[-1][2]]
    if lone_begin:
        spans = [s for s in spans if s[1] <= lone_begin[0][1]] + [(lone_begin[0][1], len(value))]
    return _replace(value, spans), len(spans)


def mask_private_keys(obj) -> tuple:
    """(obj with every PEM or OpenPGP private key replaced, how many). Walks containers and strings.
    A key split across the rows of a list is hidden in every row (`_split_key_cells`): per
    column of a list of dicts or of lists, or along a list of strings."""
    count, placed = 0, False

    def mask_text(value: str) -> str:
        nonlocal count, placed
        new, n = _mask_value(value)
        count += n
        placed = placed or bool(n)
        return new

    def split_rows(items: list) -> list:
        nonlocal count, placed
        if not any("-----" in cell for item in items
                   for cell in (item.values() if isinstance(item, dict) else
                                item if isinstance(item, (list, tuple)) else (item,))
                   if isinstance(cell, str)):
            return items
        columns = [(None, list(items))]
        for key in dict.fromkeys(k for item in items if isinstance(item, dict) for k in item):
            columns.append((("k", key), [item.get(key) if isinstance(item, dict) else _NO_CELL
                                         for item in items]))
        width = max((len(item) for item in items if isinstance(item, (list, tuple))), default=0)
        for j in range(width):
            columns.append((("i", j), [item[j] if isinstance(item, (list, tuple)) and j < len(item)
                                       else _NO_CELL for item in items]))
        out = list(items)
        for column, cells in columns:
            hide, twice = _split_key_cells(cells)
            count -= twice
            placed = placed or bool(hide)
            for i in hide:
                if not isinstance(cells[i], str) or not cells[i].strip():
                    continue
                if column is None:
                    out[i] = PRIVATE_KEY_WITHHELD
                elif column[0] == "k":
                    out[i] = {**out[i], column[1]: PRIVATE_KEY_WITHHELD}
                else:
                    row = list(out[i])
                    row[column[1]] = PRIVATE_KEY_WITHHELD
                    out[i] = row if isinstance(items[i], list) else tuple(row)
        return out

    def walk(value):
        if isinstance(value, str):
            return mask_text(value)
        if isinstance(value, dict):
            return {k: walk(v) for k, v in value.items()}
        if isinstance(value, (list, tuple)):
            return type(value)(walk(v) for v in split_rows(list(value)))
        return value
    masked = walk(obj)
    # Something was withheld: the answer says so even when BEGIN/END double counting nets to 0.
    return masked, max(count, 1) if placed else max(count, 0)
