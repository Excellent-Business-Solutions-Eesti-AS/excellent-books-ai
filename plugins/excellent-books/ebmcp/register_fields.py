"""The register fields the customer's OWN ERP declares — checked before find_records reads.

`find_records` checks field names against the register catalogue (fetched with the report
catalogue since 14.10, remote_catalog.py) for the ten registers catalogued there. On any other register a name the register lacks is dropped from `fields` without a word
(it reads as an empty column) and a server-side `filter.` on it returns everything, so `match`
was refused there outright. 12.5% of the stored bench `find_records` calls hit such a register
(VIVc 65, INVc 53 of 1,357).

Kaupo, 2026-10-05: the ERP's own Export/Import Format report (`TC/export-import-format`,
`ExpImpRn`) prints the field list of every register and block on the customer's OWN server and
Books version, more accurate than any copy. It is run once per Books version with the register
code empty and Include Blocks ticked (measured on the demo: 2,372 registers and blocks, 41,936
rows, 2.6 s), kept on disk like `erp_fields`, and `declared(session, register)` answers from it.
If reports are off or this report is paused or blocked, MyStandard sessions can check writes
against the signed standard listing for their exact Books build.

**Absence proves nothing.** A register the listing lacks is read unchecked, exactly as before,
never refused for being absent. **The listing has no keys**: `sort` is never checked against it.

The report's labels and its two notes ("Matrix Rows repeated until empty line", "This Register
is base64 encoded data") are in the API user's language, so the rows are read by SHAPE and
POSITION, never by their words (`parse`).
"""
from __future__ import annotations

import difflib
import json
import os
import re
import threading
import time
from contextlib import nullcontext
from hashlib import sha256
from pathlib import Path
from typing import Optional
from weakref import WeakKeyDictionary

from . import card_notes, config, control, erp_fields, privacy, remote_catalog

REPORT_ID = "TC/export-import-format"
RUN_NAME = "ExpImpRn"           # the listing's run name: a crash sticks by run name, not only by id
# Every register and block: the register code empty, Include Blocks ticked (blocks are listed
# only with it). Both fields go out only if this ERP's own window declares them (_fetch).
SPEC = {"f1": "", "flags[0]": True}

# On the customer's own computer, next to the connector; never shipped. Register and field
# names and data types only, nothing from the customer's data.
CACHE_DIR: Optional[Path] = None

FETCH_TIMEOUT = 30.0        # the whole listing took 2.6 s on the demo
RETRY_AFTER = 300.0         # a failed read is not repeated on every call, nor given up for good

PACKED = "M4PackedMatrix"   # a data type, never translated

_memory: dict = {}          # (server, version) -> (registers or None, when, background only)
_hosted_memory = WeakKeyDictionary()  # per-session failures and lists without a known build
_hosted_success = erp_fields._HostedListings()  # same entries as _memory
_refresh_lock = threading.Lock()
_attempts: dict[tuple, float] = {}
REFRESH_INTERVAL = 600
READS = 4                   # of a listing that comes back damaged
_STANDARD = object()        # session entry from the signed listing, never a customer report

_TITLE = re.compile(r"^([A-Za-z][A-Za-z0-9_]*)(?: \(.*\))?$")
_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
# A short or cut listing is kept in memory only (release review 10-05, M2).
CORE_REGISTERS = frozenset({"CUVc", "IVVc", "INVc"})
# Measured on one build only: the demo's 1369 listing held 2,367 registers. A customer listing
# under it is refetched once per process start (Task 22 gate, opus C N5).
MIN_CACHED_REGISTERS = 1500



SEARCH_LIMIT = 25
ORDER_CALCULATED = ("ToInvoice", "ToInvoiceSum")
# English words for the registers people ask about most (find_records' list and the documents),
# because titles come in the Books user's language: "contacts" found only ContactSyncVc on an
# Estonian Books (live claude.ai test 2026-12-02). Searched beside the code and title.
ENGLISH_WORDS = {
    "ARVc": "open sales invoices receivables customer ledger",
    "APVc": "open purchase invoices payables supplier ledger",
    "CUVc": "contacts customers suppliers",
    "INVc": "items products articles",
    "ItemStatusVc": "stock on hand inventory",
    "IVVc": "sales invoices",
    "VIVc": "purchase invoices supplier invoices",
    "ORVc": "sales orders",
    "POVc": "purchase orders",
    "PUVc": "goods receipts",
    "SHVc": "deliveries shipments",
    "QTVc": "quotations quotes offers",
    "IPVc": "receipts incoming payments",
    "OPVc": "payments outgoing supplier payments",
    "SVOVc": "service orders",
    "TRVc": "transactions journal entries",
    "PMBlock": "payment modes bank cash balances",
}


def describe(registers: dict, register: str = "", search: str = "", *, standard: bool,
             build: str | None = None) -> dict:
    """describe_register's answer from a held listing: one register's fields with their types,
    or the registers whose code or title holds `search`. Field names only, never record data;
    registers this MCP refuses and fields named like a secret are left out (privacy)."""
    source = ("the standard field listing for Books " + str(build) if standard
              else "your own Excellent Books")
    note = ("This is the standard listing: fields your company added are not in it."
            if standard else "Read from your Excellent Books, including fields your company added.")
    register = str(register or "").strip()
    words = str(search or "").casefold().split()
    if register:
        if privacy.is_hr(register=register):
            return privacy.hr_refusal(register=register)
        if privacy.is_blocked(register):
            return privacy.refusal(register)
        entry = registers.get(register)
        if not isinstance(entry, dict):
            allowed = [name for name in registers
                       if not privacy.is_blocked(name) and not privacy.is_hr(register=name)]
            same = [name for name in allowed if name.lower() == register.lower()]
            near = same + [name for name in difflib.get_close_matches(register, allowed, n=5)
                           if name not in same]
            near = near[:5]
            return {"error": "unknown_register", "register": register, "did_you_mean": near,
                    "why": "That code is not in " + ("the standard field listing"
                           if standard else "this Excellent Books' field listing") +
                           ". Check the spelling, or search by a word from its title with search=."}

        from . import preview_texts

        held = remote_catalog.loaded()
        catalogue = held.registers.get(register, {}) if held else {}
        item_lines = catalogue.get("item_lines") or {}

        def matches(name, labels):
            if not words:
                return True
            text = " ".join((name, str(labels.get(name, "")), preview_texts.label(register, name, "en"),
                             preview_texts.label(register, name, "et"))).casefold()
            return all(word in text for word in words)

        def fields(names, types, labels):
            return {name: types.get(name, "") for name in names
                    if not privacy.is_secret_field(name, register=register) and matches(name, labels)}

        header = fields(entry.get("header", ()), entry.get("types") or {}, catalogue.get("fields") or {})
        for field in card_notes.fields_for(register):
            if field not in entry.get("header", ()):
                label = "Notes tab (Märkmed)" if register == "CUVc" else "Notes text"
                header.update(fields([field], {field: label + " (read only)"}, {field: label}))
        line_labels = {**(catalogue.get("line_fields") or {}), **item_lines}
        lines = fields(entry.get("lines", ()), entry.get("line_types") or {}, line_labels)
        if register == "ORVc":
            lines.update({name: "calculated by the connector" for name in ORDER_CALCULATED
                          if matches(name, line_labels)})
        result = {"register": register, "title": entry.get("title", register),
                  "header": header, "lines": lines, "source": source, "note": note}
        types = dict(entry.get("types") or {}, **(entry.get("line_types") or {}))
        line_only = lines.keys() - set(entry.get("header") or ())
        if not catalogue and any(PACKED not in str(types.get(name) or "") for name in line_only):
            result["note"] += (" Naming a line field in find_records `fields` or `where` reads "
                               "one row per line.")
        if item_lines:
            line_only -= set(catalogue.get("fields") or {})
            available = {name: desc for name, desc in item_lines.items() if name in line_only}
            if available:
                result["item_lines"] = available
                result["note"] += (" Naming an item_lines field in find_records reads invoice "
                                   "lines, one row per line.")
        return result
    if not words:
        return {"error": "invalid_arguments",
                "why": "Give register= (a code such as IVVc) or search= (a word from its title)."}
    found = [{"register": name, "title": entry.get("title", name)}
             for name, entry in registers.items()
             if isinstance(entry, dict) and not privacy.is_blocked(name) and not privacy.is_hr(register=name)
             and all(word in (name + " " + str(entry.get("title", "")) + " "
                              + ENGLISH_WORDS.get(name, "")).casefold() for word in words)]
    found.sort(key=lambda hit: (len(hit["register"]), hit["register"]))
    if not found:
        return {"registers": [], "count": 0, "truncated": False, "source": source,
                "why": "No register code or title holds those words. " + (
                    "Titles in the standard listing are Estonian: try an Estonian word, or a "
                    "register code." if standard else "Titles are in the Books user's language: "
                    "try the word in that language, or a register code.")}
    return {"registers": found[:SEARCH_LIMIT], "count": len(found),
            "truncated": len(found) > SEARCH_LIMIT, "source": source,
            "note": ("Titles are in Estonian (the standard listing was read in Estonian); search also matches codes." if standard else
                     "Titles are in the language of the Books user this connector signs in as.")}


def forget() -> None:
    """Drop what this process remembers (tests; a restarted connector starts this way)."""
    _memory.clear()
    _hosted_memory.clear()
    _hosted_success.clear()
    _attempts.clear()


# -- reading the listing ----------------------------------------------------------------------
#
# Measured on the demo (8.5.56.1369), every row seven cells:
#
#   ["IVVc (Invoices)", "-", "IVVc4", "", ...]          a register: code (title), "-" or its
#   ["ActVc (Activities)", "ActView", "ActVc3", ...]    view, its file
#   ["0", "SerNr", "M4Long", "0", "Value with ...]      a header field, numbered
#   ["Matrix Rows repeated until empty line", "", ...]  the line fields start (only cell 0)
#   ["", "stp", "M4Int", "0", ...]                      a line field (cell 0 empty)
#   ["154", "TaxMatrix", "M4PackedMatrix", ...]         a packed sub-register, then INDENTED:
#   ["", "This Register is base64 encoded data", ...]     a note (only cell 1)
#   ["", "TaxMatrixVc (TaxMatrixVc)", "-", ...]           its title at cell 1
#   ["", "0", "SerNr", "M4Long", ...]                     its header fields, numbered at cell 1
#   ["", "Matrix Rows repeated until empty line", ...]    its lines (only cell 1)
#   ["", "VATCode", "M4Code", ...]                        its line fields: SAME shape as the
#                                                         parent's line fields
#
# A packed field in the HEADER ends at the parent's next numbered field. A packed field among
# the LINES (IVVc, VIVc, ORVc... 18 of the 42) prints its sub-register's fields unnumbered, in
# the same shape as the parent's line fields that follow, so where it ends is not in the rows.
# Its fields are then matched against the shape the same sub-register has elsewhere in the
# listing (every one on the demo prints TaxMatrixVc). When that shape is unknown, the rows stay
# with the parent: a name allowed by mistake is what happened before this gate, a name refused
# by mistake breaks a call that works.


def _cells(row) -> list:
    cells = ["" if c is None else str(c).strip() for c in (row or [])]
    return cells + [""] * (7 - len(cells))


def _scan(rows, shapes: dict) -> tuple:
    """(registers, {packed sub-register code: {"header": set, "lines": set}})."""
    out: dict = {}
    learned: dict = {}
    reg = None
    section = "header"
    sub = None

    def add(side, name, dtype):
        if reg is None or not _NAME.match(name):
            return
        if name not in reg["_" + side]:
            reg[side].append(name)
            reg["_" + side].add(name)
        reg["types"].setdefault(name, dtype)
        if side == "lines":
            reg["line_types"].setdefault(name, dtype)   # a name on both sides keeps its own type

    def learn(phase, name):
        if _NAME.match(name):
            learned.setdefault(sub["code"], {"header": set(), "lines": set()})[phase].add(name)

    for raw in rows:
        c = _cells(raw)
        if c[0]:
            sub = None
            if c[0].isdigit():
                add("header", c[1], c[2])
            elif not any(c[1:]):
                section = "lines"
            elif _TITLE.match(c[0]) and c[1] and c[2]:
                code = _TITLE.match(c[0]).group(1)
                reg = out.get(code)
                if reg is None:
                    reg = out[code] = {"title": c[0], "header": [], "lines": [], "types": {},
                                       "line_types": {}, "_header": set(), "_lines": set()}
                section = "header"
            else:                       # the title block of an empty listing, or a page header
                reg = None
            continue
        if reg is None or not c[1]:
            continue
        if c[1].isdigit():              # a numbered field of a packed sub-register
            if sub is not None:
                learn(sub["phase"], c[2])
            continue
        if not any(c[2:]):              # the note before a packed sub-register, or its lines
            if sub is not None:
                sub["phase"] = "lines"
            continue
        if not _NAME.match(c[1]) or c[2] == "-":
            code = (_TITLE.match(c[1]) or _TITLE.match(c[1].split(" ", 1)[0]))
            code = code.group(1) if code else c[1]
            sub = {"code": code, "at": section, "phase": "header",
                   "shape": shapes.get(code), "used": set()}
            continue
        if sub is not None and sub["at"] == "header":
            learn(sub["phase"], c[1])   # ends at the parent's next numbered field
            continue
        if sub is not None:
            shape, key = sub["shape"], (sub["phase"], c[1])
            if shape and c[1] in shape[sub["phase"]] and key not in sub["used"]:
                sub["used"].add(key)
                continue
            sub = None                  # the parent's line fields again (or shape unknown)
        add("lines", c[1], c[2])        # cell 0 empty: a line field
    return out, learned


def parse(rows) -> dict:
    """{register: {"title", "header": [names in order], "lines": [names], "types": {name: type},
    "line_types": {line field: type}}}
    from the Export/Import Format report's rows (lists of cells, by position). A register or
    block listed twice gets the fields of both listings."""
    rows = list(rows or [])
    first, learned = _scan(rows, {})
    shapes = {code: {"header": set(e["header"]), "lines": set(e["lines"])}
              for code, e in first.items()}
    shapes.update(learned)              # the shape it has where it is packed wins
    registers, _ = _scan(rows, shapes)
    return {code: {"title": e["title"], "header": e["header"], "lines": e["lines"],
                   "types": e["types"], "line_types": e["line_types"]}
            for code, e in registers.items() if e["header"] or e["lines"]}


# -- reading it from the customer's own ERP, once per Books version ---------------------------

def _report_doc() -> Optional[dict]:
    from . import reports
    doc = remote_catalog.report(REPORT_ID)  # none held, or without the entry: nothing is sent
    return None if doc is None or reports.gate(doc) else doc


def _cache_file(server: str, version: str) -> Path:
    folder = CACHE_DIR if CACHE_DIR is not None else config.data_dir() / ".cache" / "register-fields"
    prefix = sha256(server.encode("utf-8")).hexdigest()[:12]
    slug = re.sub(r"[^A-Za-z0-9.]+", "-", version).strip("-")
    return folder / f"{prefix}-{slug}.json"


def _paused(session) -> bool:
    """Automatic and explicit runs share the report's pause and block."""
    from . import reports
    return reports.crash_refusal({"id": REPORT_ID, "repname": RUN_NAME}, session) is not None


def _is_disk_cacheable(registers: object) -> bool:
    return (isinstance(registers, dict) and len(registers) >= MIN_CACHED_REGISTERS
            and CORE_REGISTERS <= registers.keys())


def _read_disk(path: Path) -> Optional[dict]:
    try:
        registers = json.loads(path.read_text(encoding="utf-8")).get("registers")
    except (OSError, ValueError, AttributeError):
        return None
    return registers if _is_disk_cacheable(registers) else None


def _write_disk(path: Path, version: str, registers: dict) -> None:
    """Whole or not at all, like erp_fields: two connectors on one PC never leave half a file."""
    if config.mode() == "hosted":
        return
    part = path.with_suffix(".%d.part" % os.getpid())
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        part.write_text(json.dumps({"version": version, "fetched": time.strftime("%Y-%m-%d %H:%M"),
                                    "registers": registers}, separators=(",", ":")),
                        encoding="utf-8")
        os.replace(part, path)
    except OSError:         # a read-only install still has the copy in memory
        try:
            part.unlink()
        except OSError:
            pass


def _damaged(registers) -> bool:
    """Books mixes the cells of two reports that run at the same moment (ESTSTD-2070). Such a listing
    lacks registers and refuses good fields. It shows in the codes: measured 450 to 880 that are
    field names, against 3 in a good listing."""
    return sum(not code.endswith(("Vc", "Block")) for code in registers) > 20


def _fetch(session, server: str, timeout=FETCH_TIMEOUT):
    """The listing, through the same two calls run_report makes (Session.run_report, which wires
    the spec with erp._wire_spec, and report_html.parse_report) — not reports.run, whose gate
    is for the model's requests. Sent only if this ERP's own window declares both fields."""
    from . import report_html, reports
    from .erp import HostedSession, ReportRunning, looks_like_a_crash
    # The P6 fallback holds for this automatic report too (Task 22 gate round 2, Sol SHOULD).
    if reports.COMPANY_UNPROVEN and reports._company(session) != "1":
        return None
    doc = _report_doc()
    if not doc:
        return None
    # The same report refusals apply to this automatic run.
    doc = dict(doc, id=REPORT_ID)
    if reports.gate(doc, session):
        return None
    allowed = erp_fields.allowed(session, doc)
    if allowed is None or not set(SPEC) <= set(allowed):
        return erp_fields.listing_failure(session)
    try:
        previous, deadline = None, time.time() + timeout
        for _ in range(READS):
            # Asked again right before each dispatch: a stop may have arrived meanwhile.
            if control.report_dispatch(doc) or reports.crash_refusal(doc, session) or time.time() > deadline:
                return None
            options = {"lock_wait": 5} if isinstance(session, HostedSession) else {}
            response = session.run_report(doc["window_class"], doc["repname"], dict(SPEC),
                                          timeout=timeout, **options)
            if getattr(response, "status", 200) != 200:
                return None
            registers = parse(report_html.parse_report(response.body).rows) or None
            if registers is None or registers == previous or not _damaged(registers):
                return registers
            previous = registers
        return None
    except (control.Stopped, ReportRunning):
        raise
    except Exception as exc:    # a timeout, an error envelope, a version change, a dropped line
        erp_fields._raise_a_stop(exc)   # the REST-API-off refusal too (Task 22 gate round 2)
        if erp_fields._is_timeout(exc):
            return erp_fields._failure(exc)
        if looks_like_a_crash(exc):
            reports._remember_hosted_crash(doc, session)
            if config.mode() == "hosted":
                return erp_fields._ListingFailure(exc, ConnectionError, blocked=True)
        return erp_fields._failure(exc)


def customer_registers(session, *, retry=False) -> Optional[dict]:
    """The {register: fields} for this session, or None when they cannot be read."""
    from .erp import MyStandardSession, ReportRunning

    if not (hasattr(session, "run_report") and hasattr(session, "sub_action")):
        return None
    session.listing_waits = False
    memory = erp_fields._memory_for(session, _memory, _hosted_memory)
    local = memory is _memory
    server = str(getattr(getattr(session, "cfg", None), "api_base", "") or "")
    if getattr(session, "system_version", None) is None:
        # Logs in to learn the version, with erp_fields' own memory of a failed login.
        erp_fields.customer_windows(session)
    # The permission check can log in again and learn a different build.
    mystandard = not local and isinstance(session, MyStandardSession)
    use_signed = mystandard and not session.reports_allowed()
    version = getattr(session, "system_version", None)
    key = (server, version)
    cached = memory.get(key)
    if cached and isinstance(cached[0], erp_fields._ListingFailure) and cached[0].blocked:
        # Only the call that lost the connection reports the reset. The marker controls retries.
        if cached[0].current_turn():
            return None
        memory.pop(key, None)
    elif cached and cached[2] is _STANDARD:
        memory.pop(key, None)
    paused = _paused(session)
    if use_signed or (paused and mystandard and version and held(session) is None):
        # Keep the signed standard fields in the session's memory for held(), separate from
        # the customer-specific report results shared with other hosted sessions.
        registers = remote_catalog.register_fields(version)
        memory[key] = (registers, time.time(), _STANDARD)
        return registers
    if not paused and erp_fields._use_cached(memory, key, session, customer_registers, retry, RETRY_AFTER):
        return held(session)
    registers = held(session)
    if registers is not None:
        return registers
    registers = _read_disk(_cache_file(server, version)) if local and version else None
    when = None
    if registers is not None:
        try:
            when = _cache_file(server, version).stat().st_mtime
        except OSError:
            pass
    if registers is None:
        if paused:
            return None  # Do not let RETRY_AFTER extend the pause.
        try:
            registers = _fetch(session, server, erp_fields.RETRY_TIMEOUT if retry else FETCH_TIMEOUT)
        except ReportRunning:
            session.listing_waits = True    # a long report is out: ask again at the next call
            return None
        # A re-login inside the fetch can reveal a new build: the list is that build's.
        version = getattr(session, "system_version", None) or version
        key = (server, version)
        if isinstance(registers, erp_fields._ListingFailure):
            memory[key] = (registers, time.time(), False)
            return None
        if registers is None and _paused(session):  # A drop or a new marker during discovery.
            return None
        if local and version and _is_disk_cacheable(registers):
            _write_disk(_cache_file(server, version), version, registers)
    timed_out = registers is erp_fields._TIMED_OUT
    if timed_out:
        registers = None
    shared_key = erp_fields._shared_key(session, version) if not local else None
    if shared_key is not None and registers is not None:
        _hosted_success[shared_key] = (registers, time.time(), False)
        memory.pop(key, None)
    else:
        background_only = local and (timed_out or (retry and registers is None))
        memory[key] = (registers, time.time() if when is None else when, background_only)
    return registers


def refresh(session, *, older_than=0) -> bool:
    """Replace a held customer listing. Two reads at once: the second waits for the listing of the first."""
    before = held(session)
    with getattr(session, "discovery_lock", nullcontext()):
        return held(session) is not before or _refresh(session, older_than)


def _refresh(session, older_than) -> bool:
    """Reserve the attempt before running the report."""
    if held(session) is None or _standard_only(session) or _paused(session):
        return False
    server = str(getattr(getattr(session, "cfg", None), "api_base", "") or "")
    version = getattr(session, "system_version", None)
    key = (server, version)
    memory = erp_fields._memory_for(session, _memory, _hosted_memory)
    local = memory is _memory
    shared = not local and erp_fields._shared_key(session, version) is not None
    cache = _hosted_success if shared else memory
    with _refresh_lock:
        cached = cache.get(key)
        now = time.time()
        if (not cached or not cached[0]
                or now - cached[1] < REFRESH_INTERVAL or now - cached[1] <= older_than
                or key in _attempts and now - _attempts[key] < REFRESH_INTERVAL):
            return False
        _attempts[key] = now
    try:
        registers = _fetch(session, server)
    except ReportRunning:
        _attempts.pop(key, None)
        return False
    build = getattr(session, "system_version", None) or version
    if not _is_disk_cacheable(registers):       # also after a dropped connection: the held list stays
        return False
    if local and build:
        _write_disk(_cache_file(server, build), build, registers)
    # A re-login can reveal a different build during the report.
    if not local and erp_fields._shared_key(session, build) is not None:
        _hosted_success[server, build] = (registers, time.time(), False)
        memory.pop((server, build), None)
    else:
        memory[server, build] = (registers, time.time(), False)
    return True


def held(session) -> Optional[dict]:
    """What this process already holds for the session's server and version, never an ERP call."""
    key = (str(getattr(getattr(session, "cfg", None), "api_base", "") or ""),
           getattr(session, "system_version", None))
    memory = erp_fields._memory_for(session, _memory, _hosted_memory)
    if key in memory:
        registers = memory[key][0]
        return None if isinstance(registers, erp_fields._ListingFailure) else registers
    if memory is not _memory:
        cached = _hosted_success.get(erp_fields._shared_key(session, key[1]))
        return cached[0] if cached else None
    return None


def listing_failure(session):
    return erp_fields.listing_failure(session, _hosted_memory)


def _standard_only(session) -> bool:
    """Signed fields are for writes only, even after a pause ends and before the next fetch."""
    from .erp import MyStandardSession

    if config.mode() != "hosted" or not isinstance(session, MyStandardSession):
        return False
    try:
        if not session.reports_allowed():
            return True
        version = getattr(session, "system_version", None)
        cached = _hosted_memory.get(session, {}).get(erp_fields._shared_key(session, version))
        if cached:
            return cached[2] is _STANDARD and cached[0] is not None
        return bool(version and held(session) is None and _paused(session))
    except Exception:       # a failed re-login: treat as standard, so reads stay unchecked
        return True


def declared_for_read(session, register: str) -> Optional[dict]:
    """declared() for a READ check. The signed standard listing checks writes only: reads on it
    stay unchecked, exactly as with no listing (a customer-added field must still be readable)."""
    # Discovery can find a newly published standard listing after an earlier miss.
    entry = declared(session, register)
    return None if _standard_only(session) else entry


def may_be_newer(session, entry: dict, asked, filters=()) -> bool:
    """True if `entry` lacks a requested name while the listing is paused or blocked. The held copy
    cannot be refreshed then, so the customer may have added the field since. Never for a filter that
    goes to Books: it ignores an unknown name there and returns every record."""
    have = {name.casefold() for name in (*names(entry), *ORDER_CALCULATED)}
    missing = {name for name in (*asked, *filters) if name and name.casefold() not in have}
    return bool(missing) and not missing.intersection(filters) and _paused(session)


def declared(session, register: str, fetch: bool = True) -> Optional[dict]:
    """{"title", "header", "lines", "types"} of `register` on this customer's ERP, or None:
    cannot tell (no ERP, the listing could not be read, or the register is not in it). None is
    never a refusal: the listing is not a complete list of what REST serves."""
    try:
        registers = customer_registers(session) if fetch else held(session)
    except control.Stopped:
        raise
    except Exception as exc:
        erp_fields._raise_a_stop(exc)   # the REST-API-off refusal too (Task 22 gate round 2)
        return None
    return (registers or {}).get(str(register or "")) or None


def names(entry: dict) -> set:
    """Every field the register declares, header and lines."""
    return set(entry.get("header") or []) | set(entry.get("lines") or [])


def closest(asked, entry: dict, limit: int = 10, *, register: str = "") -> list:
    """The declared names nearest to `asked`, at most `limit`, never a secret-named one."""
    import difflib
    from . import privacy
    pool = sorted(n for n in names(entry) if not privacy.is_secret_field(n, register=register))
    by_fold: dict = {}
    for name in pool:
        by_fold.setdefault(name.casefold(), []).append(name)
    out: list = []
    for name in asked:
        folded = str(name).casefold()
        for match in difflib.get_close_matches(folded, list(by_fold), n=limit, cutoff=0.6):
            out.extend(n for n in by_fold[match] if n not in out)
    return out[:limit]


def warm(session) -> None:
    """Read the listing at start, in the ERP turn, so the first find_records does not wait for
    it (2.6 s on the demo). Never raises: a connector without an ERP still starts."""
    before = getattr(session, "timeout", None)
    try:
        if before:
            session.timeout = min(before, 20.0)     # a short login: an ERP that does not answer
        customer_registers(session)
    except Exception:
        pass
    finally:
        if before:
            session.timeout = before
