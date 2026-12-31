"""What stands between an AI client's request and a customer's ERP.

Two jobs, both done before any HTTP call is made:

- `gate` refuses a report the catalogue says must not run. Six Nominal Ledger windows restart
  the whole server (measured 2026-09-14), three of them only once an optional flag is set, so
  a report that ran cleanly once is not thereby safe. The refusal carries the entry's own
  explanation and somewhere else to go, because a model that can only say "no" is no help.
- `build_spec` validates what the model asked for against the fields the window actually
  declares. The declared spec is the allowlist: an undeclared field is a typo or an invention,
  and forwarding it would let a model probe the ERP with arbitrary keys.
"""
from __future__ import annotations

import json
import re
import time
import types
from calendar import monthrange
from collections import Counter
from contextvars import ContextVar
from dataclasses import replace
from datetime import date, datetime, timezone
from decimal import Decimal
from functools import wraps
from hashlib import sha256
from math import ceil
from pathlib import Path
from typing import Optional
from xml.etree import ElementTree

from . import card_notes, config, control, dates, erp_fields, privacy, register_fields, remote_catalog, supplier_prepayments


# A comparison with optional reports must distinguish a session stop from a report refusal.
propagate_stops = ContextVar("propagate_stops", default=False)


class SpecError(ValueError):
    """The requested spec cannot be sent to the ERP as it stands."""

    code = "bad_spec"


class GroupByError(SpecError):
    """The grouping needs one heading or a pair of different headings."""

    code = "bad_group_by"


class MissingColumnError(SpecError):
    def __init__(self, option, name, columns):
        self.column = (option, name)
        super().__init__("%s names column %r, which this report does not have. Columns: %s"
                         % (option, name, ", ".join(columns)))


# Reports that closed the ERP's connection, by origin, Books build and run name, kept in memory
# only when the marker on disk could not be written.
CRASHED: set = set()
# One dropped connection proves nothing: a Books restart at 06:00 blocked Outstanding Orders for
# every server on that build for nine days (2026-12-22). The first drop pauses the report on that
# Books server, a second one (or a drop on two servers) blocks it until the next Books build.
CRASH_PAUSE_MINUTES = 15

# Task 34 review SHOULD 3: a network drop looks the same, so say what lifts the block.
CRASH_LIFT = ("The block ends when the Books server moves to a new build. If Books was not "
              "restarted (a VPN or network drop), Excellent support can lift it: they remove the marker "
              "in the connector's data folder (.cache/report-crashes, or .cache/register-fields for "
              "the register listing), then the connector is restarted.")
CRASHED_WHY = ("running this report closed the ERP's connection earlier, "
               "which is how a server restart looks from here, so it is blocked on this "
               "Books build. " + CRASH_LIFT)
HOSTED_CRASHED_WHY = ("running this report closed the connection to Books earlier, which can "
                      "mean that the report stops the Books server. The connector has blocked it. The person can write to "
                      "Excellent support (info@excellent.ee) with the name of the report; support can "
                      "remove the block.")
CRASH_PAUSED_WHY = ("the connection to Books closed while this report was running. Books may have been restarting at "
                    "that moment. The report is paused on this Books server for %d more minutes; after "
                    "that it can be run again. Do not look for a way around the pause.")


# Boxes that turn a report from a read into an action. The report itself stays runnable with
# them unticked; run_report has no step where a person could confirm the action first.
# Keyed by RUN NAME, like WRITE_REACHING_FLAGS: the catalogue id comes from another repo since
# 14.10, and a renamed or split id must never unlock the box (opus review, 2026-10-14).
ACTION_FLAGS = {
    "SyncCheckRn": {"flags[0]", "flags[1]"},       # SY/sync-check: Re-send missing / different
}
ACTION_FLAG_REFUSAL = ("%s would make this report re-send records instead of only reading "
                       "them, an action this connector does not take without a person "
                       "confirming it. Run the report without it.")


# The run names of every entry that was `do-not-run` on 2026-10-14, when the catalogue moved to
# the Excellent Knowledge server: they restart the ERP, write (POS X/Z, production operations),
# act elsewhere or answer wrongly (InvoiceRn ignores its sflags). The run name is what the ERP
# executes; the window is only the form. Refused here whatever a fetched catalogue says, so a
# catalogue from elsewhere can only add refusals (remote_catalog.do_not_run_names), never lift
# one: lifting needs a connector release.
REFUSED_RUN_NAMES = frozenset({
    "ASPListNotUsedServersRn", "ASPRemoteCloudServerListRn", "AssetAtTimeRn", "AT2ListDateRn",
    "CouponRn", "ActListRn", "EMPlanRn", "ActReqListRn", "EstAddrLookupRn", "ChqDepRn", "CCardRn",
    "CouponListRn", "KeyRn", "CredManInfoRn", "IntRn", "TestProdRepRn",
    "EbayGetInventoryLocationsRn", "HalSpecRn", "CashFlowRn", "VATInfRn", "VAT2Rn", "VAT3Rn",
    "XBRLReportRn", "HTSOPStatRn", "POSZRn", "ProdOperationsRn", "AgedRecRn", "IntraStaRn",
    "InvoiceRn", "SLVATBaseSLVRn", "SLVATSLVRn", "LinkListRn",
    # 2026-11-27 (OAuth sweep on 1377): POS/chd-end-of-day starts the fiscal printer program and
    # waits for the device, an action outside Books like POSZRn.
    "CHDVFPReconcileRn",
    # 2026-11-27 (OAuth sweep, 1370 and 1377): Integ/check-amazon-submission-result asks Amazon for a
    # feed result and held a Books connection 300 s, an action outside Books (Kaupo: refuse).
    "AmazonCheckSubmissionResultRn",
})
RUN_NAME_REFUSAL = ("%s runs as %s, a run name this connector does not run: it restarts the ERP, "
                    "writes, or answers wrongly over the API.")


def refused_run_names() -> frozenset:
    """The in-code floor plus every do-not-run run name of the catalogue held, its cached
    versions and the never-pruned ledger (remote_catalog.do_not_run_names): refusals only add
    up. Compare with remote_catalog.fold."""
    return REFUSED_RUN_NAMES | remote_catalog.do_not_run_names()


def _folded(table: dict) -> dict:
    out = {}
    for name, value in table.items():
        out.setdefault(remote_catalog.fold(name), set()).update(value)
    return out


_BOX = re.compile(r"(s?flags)\[?([0-9]+)\]?")


def box(name) -> str:
    """The box a spec name reaches on the wire, whatever its spelling: `flags[4]` goes out as
    `flags4` (erp._wire_spec), so `flags[4]`, `flags4` and `FLAGS[4]` are one box. Every block
    and default check compares these (Sol re-check of 6ff701b, MUST B)."""
    folded = str(name).strip().casefold()
    match = _BOX.fullmatch(folded)
    return "%s%s" % (match[1], match[2]) if match else folded


def boxes(table: dict, doc: dict) -> set:
    """The boxes `table` ({run name: boxes}) blocks for any program this entry runs."""
    folded = _folded(table)
    return set().union(*(folded.get(remote_catalog.fold(name), ())
                         for name in remote_catalog.run_names(doc)))


# Hosted mode: the server's own log spans every user of the Books server, other people's logins
# included, so a shared hosted connector does not read it (Sol review of 59de990, MUST 3; Task 44
# decides for good). By reader and by RUN NAME, like every refusal here.
# ServerLogRn prints the same log; UserHistRn lists users' login events (Sol review of fef70bc).
HOSTED_REFUSED_RUN_NAMES = frozenset({"InspectHansaLogRn", "ServerLogRn", "UserHistRn"})
HOSTED_LOG_REFUSAL = ("%s reads the Books server's own log. That log belongs to the whole Books "
                      "server, which several companies can share, and shows every user's logins, so "
                      "the hosted connector does not run it. Ask the person who runs the Books "
                      "server, or use a connector installed on your own computer.")


WRITE_REACHING_REFUSAL = ("%s reaches code in Excellent Books that can write. The connector "
                          "refuses this option. Run the report without it.")


def _hosted() -> bool:
    from . import config
    try:
        return config.mode() == "hosted"
    except config.ConfigError:
        return False


def _stdio() -> bool:
    """True in plugin mode. An unreadable mode uses local behavior."""
    from . import config
    try:
        return config.stdio_mode()
    except config.ConfigError:
        return False


def safe_reason(exc: BaseException) -> str:
    """A failure's text for a result. Plugin mode keeps the HTTP status and the kind of
    failure, never the exception's own words: an HTTP reason phrase or a re-login error can echo
    the login or a cookie (Astra recheck of the slice 2 fix, MUST 4). Local keeps the words;
    hosted sessions already replace them (erp._hosted_transport_error)."""
    import urllib.error

    from . import erp
    if not _stdio():
        return str(exc)
    if isinstance(exc, urllib.error.HTTPError):
        return "Excellent Books answered HTTP %d" % exc.code
    if isinstance(exc, (OSError, erp.SignInAgain, erp.RedirectRefused)):
        return str(erp._hosted_transport_error(exc))
    return "the request to Excellent Books failed"


STDIO_USERCODE_NOTE = (
    " NOTE: the Books user's Code for this connection could not be confirmed. On many servers the "
    "sign-in uses an e-mail address while reports need the user's Code, and that gives exactly "
    "this refusal: ask the Books administrator to check the user's Code before the access group.")


def _reads_the_server_log(doc: dict) -> bool:
    folded = {remote_catalog.fold(h) for h in HOSTED_REFUSED_RUN_NAMES}
    return doc.get("reader") == "server_log" or any(
        remote_catalog.fold(n) in folded for n in remote_catalog.run_names(doc))


def log_refusal(doc: dict, session) -> Optional[dict]:
    """Hosted: the server-log readers only on a server proven to hold one company (Task 44)."""
    if _hosted() and _reads_the_server_log(doc) and not _proven_single_company(session):
        return {"error": "not_available_here", "id": doc.get("id"), "alternatives": [],
                "why": HOSTED_LOG_REFUSAL % doc.get("id")}
    return None


def _proven_single_company(session) -> bool:
    """Only a server listed in EBMCP_HOSTED_LOG_SERVERS (proof in the hosted gate, Task 48) may
    have its log read in hosted mode; without a session the origin cannot be proven (Task 44)."""
    import os
    from urllib.parse import urlsplit

    from . import hosted

    origin = getattr(getattr(session, "cfg", None), "origin", None)
    if not origin:
        return False
    parts = urlsplit(origin)
    netloc = parts.netloc.lower()
    if parts.scheme == "https":
        netloc = hosted._default_port(netloc)     # "host:443" is "host", both sides
    return netloc in hosted.log_servers(os.environ)


def _crash_name(doc: dict) -> str:
    """What a crash sticks to: the RUN NAME (another catalogue entry with the same run name
    runs the same Books report and would restart the server too; CLAUDE.md, rechecker of b5e5797),
    else the id."""
    if _is_listing(doc):
        return remote_catalog.fold(register_fields.RUN_NAME)   # however it is named, one key
    # Folded like every run-name refusal here: a spelling variant is the same Books report.
    return remote_catalog.fold(str(doc.get("repname") or doc.get("id") or ""))


def _is_listing(doc: dict) -> bool:
    return (doc.get("id") == register_fields.REPORT_ID
            or doc.get("repname") == register_fields.RUN_NAME)


def _crash_key(doc: dict, session):
    # Catalogue preflight has no Books build. The worker checks again with the live session.
    origin = getattr(getattr(session, "cfg", None), "origin", None)
    if session is None or (not origin and _hosted()):
        return None
    return origin, getattr(session, "system_version", None), _crash_name(doc)


def _hosted_crash_marker(doc: dict, session) -> Path | None:
    name = _crash_name(doc)
    version = getattr(session, "system_version", None)
    if _is_listing(doc):
        return register_fields._build_marker(version)
    if not name or not version:
        return None
    build = re.sub(r"[^A-Za-z0-9.]+", "-", version).strip("-") or "unknown"
    digest = sha256(name.encode("utf-8")).hexdigest()[:32]
    origin = str(getattr(getattr(session, "cfg", None), "origin", None) or "")
    server = sha256(origin.casefold().encode("utf-8")).hexdigest()[:12]
    return config.data_dir() / ".cache" / "report-crashes" / f"build-{build}-{digest}-{server}.crashed"


def _drops(marker: Path) -> list:
    """The times (epoch seconds) this report dropped the connection. A marker that cannot be read
    counts as two drops: the block then holds. Calls that ran side by side, also in two programs,
    end in the same restart: a time within the pause after a drop belongs to that drop."""
    try:
        times = sorted(int(line) for line in marker.read_text(encoding="ascii").split())
    except FileNotFoundError:
        return []
    except (OSError, ValueError):
        return [0, 0]
    drops = []
    for at in times:
        if not drops or at - drops[-1] >= CRASH_PAUSE_MINUTES * 60:
            drops.append(at)
    return drops or [0, 0]


def _remember_hosted_crash(doc: dict, session) -> None:
    if _is_listing(doc):
        crash_key = _crash_key(doc, session)
        if crash_key is not None:
            CRASHED.add(crash_key)
        register_fields._remember_build_crash(getattr(session, "system_version", None))
        return
    marker = _hosted_crash_marker(doc, session)
    try:
        if marker is None:
            raise OSError
        marker.parent.mkdir(parents=True, exist_ok=True)
        with marker.open("a", encoding="ascii") as handle:
            handle.write(f"{int(time.time())}\n")
    except OSError:  # Not on disk: refused until this process ends.
        crash_key = _crash_key(doc, session)
        if crash_key is not None:
            CRASHED.add(crash_key)


def crash_refusal(doc: dict, session=None) -> Optional[dict]:
    crash_key = _crash_key(doc, session)
    blocked = crash_key is not None and crash_key in CRASHED
    marker = _hosted_crash_marker(doc, session) if session is not None and not blocked else None
    wait = 0
    if marker is not None and _is_listing(doc):
        blocked = marker.exists()
    elif marker is not None:
        drops = _drops(marker)
        servers = list(marker.parent.glob(marker.name.rsplit("-", 1)[0] + "-*.crashed"))
        blocked = len(drops) > 1 or len(servers) > 1
        if drops and not blocked:
            wait = CRASH_PAUSE_MINUTES * 60 - (time.time() - drops[-1])
    if not blocked and wait <= 0:
        return None
    why = (HOSTED_CRASHED_WHY if _hosted() else CRASHED_WHY) if blocked else (
        CRASH_PAUSED_WHY % ceil(wait / 60))
    return {"error": "not_runnable", "id": doc.get("id"), "why": why,
            "alternatives": doc.get("not_for") or []}


MYSTANDARD_REPORTS_OFF = (
    "A report run over a MyStandard sign-in restarts this Excellent Books version, so reports "
    "are switched off on this connection and nothing was sent. find_records and show_documents "
    "work here; reports work in the Excellent Books connector on the person's computer "
    "(the Claude Desktop extension or the Codex plugin)."
)


# 2026-11-27 (gdb + HalCallStack on pkorea 4455): these reports end with HansaWorld's
# AutomatedSalesOrderly usage counter, whose save into company 0 kills Books ("holding wrong DV")
# when the report runs over a MyStandard sign-in. MainRn and ResRn skip the counter for web runs
# (RepSpec.Media mtHttp); MainRn only from build 1370. Books build 1381 has the product fix
# (ESTSTD-2011); before it these run names stay off on MyStandard sessions.
# The second line onwards: the OAuth sweep of every catalogue report on pkorea 4455 (plain 1370,
# 2026-11-27); each one restarted Books with "holding wrong DV". docs/2026-11-27-oauth-report-sweep.md
MYSTANDARD_COUNTER_RUN_NAMES = frozenset({"TrialRn", "TransRn", "VAT2Rn", "MBARn", "AccListRn",
                                          "LitiSAFRn",
                                          "NLRateRn", "TransGenRn", "CorstRn", "RevBudgJRn",
                                          "TransITARn", "MultiCurAccRn", "Tax100Rn", "ACRecRn",
                                          "IncExpBookRn", "BudgJRn", "ALLVATRn", "CorspRn",
                                          "AllCompaniesCorrRn"})
MYSTANDARD_COUNTER_BEFORE_1370 = frozenset({"MainRn"})
MYSTANDARD_COUNTER_REFUSAL = (
    "This report restarts this Excellent Books version when it runs over a MyStandard sign-in, so "
    "the hosted connector does not run it and nothing was sent. Other reports work here. This one "
    "works here from Excellent Books build 8.5.56.1381. Until that update it works in the "
    "Excellent Books connector on the person's computer (the Claude Desktop extension or the "
    "Codex plugin), or in Excellent Books itself."
)


def mystandard_counter_report(run_names, build) -> bool:
    """True when one of the run names ends with the counter on this Books build."""
    folded = {remote_catalog.fold(n) for n in run_names}
    blocked = set()
    text = str(build)
    # An unknown or malformed build ("9", "", None) is the oldest (Astra review of 0285856d).
    number = (tuple(int(part) for part in text.split("."))
              if re.fullmatch(r"[0-9]+(?:\.[0-9]+){3}", text) else ())
    if number < (8, 5, 56, 1381):
        blocked |= {remote_catalog.fold(n) for n in MYSTANDARD_COUNTER_RUN_NAMES}
    if number < (8, 5, 56, 1370):
        blocked |= {remote_catalog.fold(n) for n in MYSTANDARD_COUNTER_BEFORE_1370}
    return bool(folded & blocked)


def mystandard_refusal(doc: dict, session) -> dict | None:
    from .erp import MyStandardSession

    if isinstance(session, MyStandardSession) and not session.reports_allowed():
        return {"error": "not_runnable", "id": doc.get("id"), "why": MYSTANDARD_REPORTS_OFF,
                "alternatives": doc.get("not_for") or []}
    if isinstance(session, MyStandardSession) and mystandard_counter_report(
            remote_catalog.run_names(doc), session.system_version):
        return {"error": "not_runnable", "id": doc.get("id"), "why": MYSTANDARD_COUNTER_REFUSAL,
                "alternatives": doc.get("not_for") or []}
    return None


def gate(doc: dict, session=None) -> Optional[dict]:
    """`None` when the report may run, otherwise the refusal to hand back."""
    # The signed control file's stops first: by id and by folded run name (Task 18).
    stopped = control.report_refusal(doc)
    if stopped:
        return stopped
    if session is not None:
        refused = mystandard_refusal(doc, session)
        if refused:
            return refused
        # Without a session (the catalogue preflight) the origin cannot be proven yet: the check
        # is DEFERRED to dispatch, which every report passes right before it goes to Books - so a
        # listed server is not refused early, and an unlisted one is still refused before any
        # request (Sol review of fef70bc).
        logged = log_refusal(doc, session)
        if logged:
            return logged
    secret_runs = {remote_catalog.fold(n): v for n, v in privacy.SECRET_RUN_NAMES.items()}
    secret_windows = {remote_catalog.fold(n): v for n, v in privacy.SECRET_REPORTS.items()}
    window = doc.get("window_class")
    secret = (secret_windows.get(remote_catalog.fold(window)) if window else None) or next(
        (secret_runs[remote_catalog.fold(n)] for n in sorted(remote_catalog.run_names(doc))
         if remote_catalog.fold(n) in secret_runs), None)
    if secret:
        return {"error": "not_runnable", "id": doc.get("id"), "alternatives": [],
                "why": privacy.SECRET_REPORT_REFUSAL % (doc.get("id"), secret[1])}
    refusing = {remote_catalog.fold(n) for n in refused_run_names()}
    refused = {n for n in remote_catalog.run_names(doc) if remote_catalog.fold(n) in refusing}
    if refused and doc.get("status") != "do-not-run":
        return {"error": "not_runnable", "id": doc.get("id"),
                "why": RUN_NAME_REFUSAL % (doc.get("id"), ", ".join(sorted(refused))),
                "alternatives": doc.get("not_for") or []}
    crashed = crash_refusal(doc, session)
    if crashed:
        return crashed
    if doc.get("status") == "do-not-run":
        pitfalls = doc.get("pitfalls") or []
        return {
            "error": "not_runnable",
            "id": doc.get("id"),
            "why": pitfalls[0] if pitfalls else "this report is not available over the API",
            "alternatives": doc.get("not_for") or [],
        }
    return None


def setting_labels(doc: dict) -> dict:
    """The report settings safe to offer on a run card or in a refusal."""
    blocked = {box(name) for name in boxes(ACTION_FLAGS, doc) | boxes(WRITE_REACHING_FLAGS, doc)}

    def label(value):
        label, dot, choices = str(value or "").partition(" · ")       # our own choices, such as goods_receipts, are typed as they stand
        text = (label.replace("_", "") + dot + choices).strip()
        return "" if text.lower().startswith("unverified") else text

    labels = {}
    for name, field in (doc.get("spec") or {}).items():
        if box(name) in blocked:
            continue
        field = field if isinstance(field, dict) else {}
        options = ", ".join(f"{key} {label(value)}".strip()
                            for key, value in (field.get("options") or {}).items())
        labels[name] = ": ".join(part for part in (label(field.get("label")), options) if part)
    return labels


def check_given(doc: dict, given: dict) -> None:
    """The refusals that need no ERP: a field the catalogue does not declare, a box that makes
    the report act. Raises `SpecError`. The tool checks before login, and `_run` checks
    before reading the customer's field list."""
    declared = doc.get("spec") or {}
    unknown = sorted(k for k in given if k not in declared)
    if unknown:
        accepted = ", ".join(f"{name}: {label}" if label else name
                             for name, label in sorted(setting_labels(doc).items()))
        question = len(given) == 1 and given[unknown[0]] == "?"
        prefix = "" if question else "unknown field(s) %s. " % ", ".join(unknown)
        raise SpecError(prefix + "This report accepts: " + (accepted or "no fields"))

    def ticked(table):
        blocked = {box(name) for name in boxes(table, doc)}
        return sorted(name for name, value in given.items()
                      if box(name) in blocked and not _unticked(value))

    acting = ticked(ACTION_FLAGS)
    if acting:
        raise SpecError(ACTION_FLAG_REFUSAL % ", ".join(acting))
    reaching = ticked(WRITE_REACHING_FLAGS)
    if reaching:
        raise SpecError(WRITE_REACHING_REFUSAL % ", ".join(reaching))


def _unticked(value) -> bool:
    """An action box counts as unticked only when it plainly is. Not by the declared type: the
    catalogue says what that is, and an integer-typed box sent as 2 re-sent records while the
    boolean reading called it false (PR #1 review, 2026-10-19)."""
    if value is None or value is False:
        return True
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return value == 0
    return str(value).strip().lower() in ("", "0", "false", "no", "off")


def check_available_fields(doc: dict, given: dict, allowed) -> None:
    """Refuse required or supplied fields that the caller's Books build lacks."""
    lacking = lacks_required(doc, allowed)
    if lacking:
        raise SpecError(REQUIRED_NOT_ON_THIS_ERP % ", ".join(lacking))
    if allowed is not None:
        absent = sorted(k for k in given if k not in allowed)
        if absent:
            declared = doc.get("spec") or {}
            # What this ERP has that the catalogue lacks is said too: a renamed field shows up
            # here as one missing and one extra (opus review 04.10, N7).
            extra = sorted(set(allowed) - set(declared))
            raise SpecError(NOT_ON_THIS_ERP % (", ".join(absent),
                                               ", ".join(sorted(set(declared) & set(allowed)))
                                               or "no fields")
                            + (ALSO_ON_THIS_ERP % ", ".join(extra) if extra else ""))


def build_spec(doc: dict, given: dict, date_format=None, allowed=None) -> dict:
    """The spec to send, cast to the types the window declares.

    A date goes out in the form the ERP reads for that field (`ebmcp/dates.py`): ISO for a name
    ending in "Date", `date_format` (the ERP's `SysFormatBlock`, or a function that reads it,
    called only when a value needs it) for any other.

    `allowed` is what the window declares on the customer's OWN ERP (`erp_fields.allowed`): a
    field outside it is refused, because an unknown field restarts the ERP, and only defaults
    inside it are sent. None (cannot tell) sends no default at all.

    Raises `SpecError` naming the field and what it is for, so the model can correct itself
    without another round trip.
    """
    declared = doc.get("spec") or {}
    check_given(doc, given)
    check_available_fields(doc, given, allowed)

    # The client's window defaults (Kaupo, 2026-10-03): the hook that ticks them when the window
    # opens never runs over the API, so they are sent unless the caller set the field — never a
    # box that makes the report act, reaches write code or costs a timeout.
    defaults = client_defaults(doc, given, allowed)
    given = dict(defaults, **given)

    missing = [(name, f) for name, f in declared.items()
               if f.get("required") and name not in given]
    if missing:
        raise SpecError("missing required field(s): " + "; ".join(
            "%s (%s)" % (name, f.get("meaning") or f.get("label") or "no description")
            for name, f in missing))

    sent = {}
    for name, value in given.items():
        field_type = declared[name].get("type")
        if field_type == "date":
            try:
                value = dates.to_wire(name, value, date_format)
            except ValueError as bad:
                raise SpecError(str(bad)) from None
        sent[name] = _typed(value, field_type)
    return sent


def _period_dates(period):
    if isinstance(period, str):
        if re.fullmatch(r"[0-9]{4}", period):
            year = int(period)
            return date(year, 1, 1), date(year, 12, 31)
        if re.fullmatch(r"[0-9]{4}-[0-9]{2}", period):
            year, month = map(int, period.split("-"))
            return date(year, month, 1), date(year, month, monthrange(year, month)[1])
        start, sep, end = period.partition(":")
        if sep and dates.is_iso_day(start) and dates.is_iso_day(end):
            return date.fromisoformat(start), date.fromisoformat(end)
    raise ValueError


def period_specs(doc, given, periods):
    """Turn period labels into ordinary report specs before opening a Books session."""
    if not isinstance(periods, list) or not 2 <= len(periods) <= 6:
        raise SpecError("Give two to six periods.")
    declared = doc.get("spec") or {}
    date_fields = [name for name, field in declared.items() if field.get("type") == "date"]
    pair = ("sStartDate", "sEndDate")
    if all(name in declared for name in pair):
        date_fields = pair
    elif len(date_fields) != 1:
        raise SpecError(f"{doc['id']} needs a start and end date pair or one date field to use periods.")
    if given_dates := [name for name in date_fields if name in given]:
        raise SpecError(f"Leave {', '.join(given_dates)} out of spec when using periods.")

    specs = {}
    seen = set()
    for period in periods:
        try:
            start, end = _period_dates(period)
        except ValueError:
            raise SpecError("Give a valid month, year or date range for each period.") from None
        if start > end:
            raise SpecError("A period's end date must be on or after its start date.")
        if (start, end) in seen:
            raise SpecError("Give each period only once.")
        seen.add((start, end))
        values = (start, end) if len(date_fields) == 2 else (end,)
        specs[period] = {**given, **{name: value.isoformat() for name, value in zip(date_fields, values)}}
    note = ("This report has one date field. Each period was read with its last day in it. "
            "The report decides what that means: the state on that day, or that day only."
            if len(date_fields) == 1 else "")
    return specs, note


DEFAULTS_NOTE = ("Also sent, as the client sets them when this report's window opens: %s. Send a "
                 "field yourself to change it.")
# Opus review 04.10 (M2): it ended "send them yourself", and the model did, sending exactly what
# the gate held back. The list stays; sending them is the person's decision.
DEFAULTS_UNCONFIRMED = ("Not sent: %s, which the client sets when this report's window opens. This "
                        "connector could not confirm those fields on this ERP's version, and a "
                        "field the ERP does not know restarts it. If the answer looks incomplete, "
                        "say so and why; do not add these fields yourself — sending them is the "
                        "person's decision.")
# Re-review 04.10 (S3): run without it, a report missing its period answered as though it had one.
REQUIRED_NOT_ON_THIS_ERP = ("this report cannot run as catalogued on this ERP's version: its window "
                            "there has no %s, which the catalogue says it needs. Use another report, "
                            "or tell the person this connector's catalogue does not match their "
                            "Books version.")


# `allowed` when nobody asked this ERP (no ERP behind the door): the catalogue alone decides.
_UNCHECKED = object()


def lacks_required(doc: dict, allowed) -> list:
    """The required fields (as "name (label)") this ERP's window does not declare; [] when the
    gate cannot tell or nothing is missing."""
    if allowed is None or allowed is _UNCHECKED:
        return []
    return ["%s (%s)" % (n, f.get("label") or n) for n, f in (doc.get("spec") or {}).items()
            if isinstance(f, dict) and f.get("required") and n not in allowed]


# Astra's review 04.10, Kaupo 05.10: when the customer's own list cannot be read, a caller's fields
# no longer go out on the catalogue's check alone. On another build one unknown field restarts the
# ERP; nothing is sent, and a run with no fields at all still runs.
UNVERIFIED_FIELDS = ("nothing was sent: this connector could not confirm that this ERP's version has "
                     "the field(s) %s, and a field the ERP does not know restarts it. %s %s")
# Release review 10-05 (I1): "run it without fields" on a report that needs fields was a bad_spec,
# a second dead turn. Which advice follows depends on whether the report has required fields.
UNVERIFIED_BARE = ("Run it without fields only if the person wants the report's own defaults; "
                   "otherwise tell them the report cannot be filtered from here right now.")
UNVERIFIED_NEEDED = ("It needs %s, so it cannot run from here on this ERP right now: tell the person, "
                     "and that it runs in Excellent Books itself.")
UNVERIFIED_LIST = ("Its list of report fields could not be read from Excellent Books. Most often the "
                   "Books server allows the REST API but not WebExcellentAPI, which reports use: the "
                   "Books administrator can allow it. Otherwise this connector tries again in a few "
                   "minutes.")
# Spec section 4.3, word for word, from the control file's `builds` block. Never advice to
# delay or undo a Books update.
OFF_BUILD_PENDING = ("This report is checked on each Excellent Books version before it runs from "
                     "here. Your server runs %s; Excellent is checking that version and expects to "
                     "finish by %s. Until then, run this report in Excellent Books itself. Nothing "
                     "is wrong with your server.")
OFF_BUILD_UNLISTED = ("This report is checked on each Excellent Books version before it runs from "
                      "here. Your server runs %s; Excellent checks each new version within five "
                      "working days of its release. Until then, run this report in Excellent Books "
                      "itself. Nothing is wrong with your server.")
# Kaupo 2026-11-18: Excellent verified the server's build, but this report has not passed on it.
OFF_BUILD_REPORT_NOT_PASSED = ("This report has not passed Excellent's check on your Books version "
                               "yet. Run it in Excellent Books itself. Nothing is wrong with your "
                               "server.")


def off_its_build(doc: dict, session) -> Optional[str]:
    """The refusal text for a Books-window entry whose fields cannot be checked on this ERP,
    known without asking it: the session's version is not among the entry's checked builds.
    None when that is not the case (another entry, a checked build, or a version not known yet)."""
    from .erp import employee_mode

    version = getattr(session, "system_version", None)
    builds = erp_fields.checked_on(doc)
    if employee_mode(session):
        return None       # Excellent's own servers: any build (Kaupo, 2026-12-04)
    if doc.get("spec_source") == "books-window" and version and version not in builds:
        status, until = control.build_status(version)
        if status == "verified":
            # The build is verified, this report is not among its checked builds.
            return OFF_BUILD_REPORT_NOT_PASSED
        # Only the version number of Books' own `systemversion` text goes out (Astra recheck of
        # ddce18b, MUST 4).
        from .erp import version_text

        shown = version_text(version)
        return OFF_BUILD_PENDING % (shown, until) if status == "pending"             else OFF_BUILD_UNLISTED % shown
    return None


REPORTS_CLOSED = ("Reports are closed on this Books server. Reading records still works. "
                  "Do not try other reports. Ask the server administrator to enable reports.")


def unverified(doc: dict, given: dict, session) -> dict:
    """The refusal for fields `erp_fields.allowed` could not check, with which of the two
    reasons it was: a list that could not be read, or a Books-window entry off its build."""
    off_build = off_its_build(doc, session)
    if off_build:
        return {"error": "fields_unverified", "id": doc.get("id"), "why": off_build}
    if erp_fields.reports_closed(session):
        return {"error": "reports_closed", "id": doc.get("id"), "why": REPORTS_CLOSED}
    failure = erp_fields.listing_failure(session)
    if failure and failure.tells_now():
        failure.raise_error()       # an earlier call's failure: the text below says when it is tried again
    reason = UNVERIFIED_LIST
    needed = ["%s (%s)" % ((f.get("label") or n).replace("_", ""), n)
              for n, f in (doc.get("spec") or {}).items() if isinstance(f, dict) and f.get("required")]
    advice = UNVERIFIED_NEEDED % ", ".join(needed) if needed else UNVERIFIED_BARE
    return {"error": "fields_unverified", "id": doc.get("id"),
            "why": UNVERIFIED_FIELDS % (", ".join(sorted(given)), reason, advice)}


ALSO_ON_THIS_ERP = ". This ERP also declares %s, which this connector's catalogue does not have"
NOT_ON_THIS_ERP = ("this report on this ERP's version has no field(s) %s (the catalogue was read "
                   "from another Books version), and an unknown field restarts the ERP, so "
                   "nothing was sent. Here it accepts: %s")

# Boxes that reach write code which does not write today (docs/report-descriptions/v2/
# writing-reports.md: re-check after a source upgrade). A caller may send them; a default never.
# Keyed by RUN NAME: POS/fiscal-control-report-sweden is the cash-up program behind another
# window, and its default ticked the same box (opus review, 2026-10-04).
WRITE_REACHING_FLAGS = {
    "ProInvRn": {"flags[4]"},       # TS/project-invoicing: invoice building, stores commented out
    "CashupRn": {"flags[2]"},       # POS/cash-up and its twin: a helper that returns outside a maintenance
}
# A default that turns a common report into a timeout: the window opens the Transaction Journal
# in Detailed, and one month on the 40 GB database took 88 s even in Overview.
COSTLY_DEFAULTS = {
    "TransRn": {"ArtMode"},         # NL/transaction-journal
    "SMJRn": {"ArtMode"},           # NL/simulation-journal
}


def client_defaults(doc: dict, given: dict, allowed=None) -> dict:
    """{field: value} of the window's defaults the caller left out (catalog `client_default`,
    read from the window's defaults hook by tools/window_defaults.py). A box the client ticks
    with 2 is still a ticked box. Only fields in `allowed` (`erp_fields.allowed`: what the
    customer's own ERP declares); None, cannot tell, is none at all."""
    if allowed is None:
        return {}
    blocked = {box(name) for name in boxes(ACTION_FLAGS, doc) | boxes(WRITE_REACHING_FLAGS, doc)
               | boxes(COSTLY_DEFAULTS, doc)}
    set_by_caller = {box(name) for name in given}
    out = {}
    for name, field in (doc.get("spec") or {}).items():
        value = field.get("client_default")
        if (value in (None, 0) or box(name) in set_by_caller or box(name) in blocked
                or name not in allowed):
            continue
        out[name] = bool(value) if field.get("type") == "boolean" else value
    return out


def _typed(value, field_type: Optional[str]):
    """Cast one value to the declared M4 type. The ERP is fed JSON, and a boolean sent as the
    string "1" is a different request from a boolean sent as true."""
    if field_type == "boolean":
        if isinstance(value, bool):
            return value
        return str(value).strip().lower() in ("1", "true", "yes", "on")
    if field_type == "integer":
        try:
            return int(value)
        except (TypeError, ValueError):
            return value
    if field_type == "number":
        try:
            return float(str(value).replace(",", "."))
        except (TypeError, ValueError):
            return value
    return value


# -- shaping the result ------------------------------------------------------------------
#
# The model never receives raw report output. Transaction Journal returned 14,825 rows for one
# month and Transaction Summary 1,582 in 215 seconds; handing that to a client wastes its
# context and answers nothing. Filter, total and truncate here, and say what was cut.

_COMPARISONS = (">=", "<=", "!=", ">", "<", "=")
_CONTAINS = "contains:"
# An ISO date or timestamp compares as text, which orders it correctly; the ERP's own
# `dd.mm.yyyy` would not, so only this shape qualifies. The cell is cut to the length of the
# value asked for, so `<=2026-09-30 15:38` includes 15:38:54 and `2026-09-30 15:38` is the
# whole minute (the server log, S8).
_ISO = re.compile(r"^\d{4}-\d\d-\d\d(?: \d{1,2}(?::\d{0,2}){0,2})?$")   # "…15:3" = 15:30-15:39
_MONTH = re.compile(r"^\d{4}-(?:0[1-9]|1[0-2])(?![^-])")

# Any report: the rows of one answer stay under this many characters of JSON, below what an MCP
# client accepts. Measured 2026-09-30: max_rows=20000 on the server log made 1,977,940 chars,
# the client refused it, and the turn was lost.
RESULT_CHARS = 80000


MANY_NEGATIONS = ("where %s: a list matches ANY of its values, so several \"!=\" in one list exclude "
                  "nothing - every row differs from one of them. Exclude one value, or list the "
                  "values wanted instead.")


def check_where(where: Optional[dict]) -> None:
    """Refuse a `where` that would match every row while reading as a filter (re-review 04.10,
    S5: ["!=;;;", "!=LOG"] kept the stock total row and doubled the sum)."""
    for name, condition in (where or {}).items():
        if isinstance(condition, (list, tuple)) and \
                sum(1 for c in condition if str(c).strip().startswith("!=")) > 1:
            raise SpecError(MANY_NEGATIONS % name)


def group_columns(group_by, columns, aliases=None):
    """Try the whole heading, then the shortest valid heading before a comma."""
    aliases = aliases or {}
    whole = aliases.get(group_by, group_by)
    if not group_by or "," not in group_by or whole in columns:
        return whole
    text = group_by.strip()
    columns = set(columns)
    if aliases.get(text, text) in columns:
        return aliases.get(text, text)
    for heading in sorted(columns | aliases.keys(), key=len):
        if heading and text.startswith(heading):
            tail = text[len(heading):].lstrip()
            if tail.startswith(","):
                left, right = aliases.get(heading, heading), tail[1:].strip()
                right = aliases.get(right, right)
                if right and left != right and right in columns:
                    return left, right
    if text.count(",") == 1:
        parts = tuple(aliases.get(part.strip(), part.strip()) for part in text.split(","))
        if all(parts) and parts[0] != parts[1] and not any(
                name.endswith((":month", ":year")) and name not in columns for name in parts):
            return parts  # The ordinary column check can name the unknown heading.
    raise GroupByError("Group by one or two printed headings, for example Customer,Name.")


def postprocess(records: list, select: Optional[list] = None, where: Optional[dict] = None,
                sums: Optional[list] = None, group_by: str | tuple[str, str] | None = None,
                max_rows: int = 200, *, prepared_where=None, group_headings=(), source_columns=None) -> dict:
    """Filter, total, group and truncate parsed report rows.

    `totals` and `groups` cover every row that matched `where`, not only the page returned —
    a total that quietly covered the first `max_rows` would be wrong in a way the reader
    cannot see.
    """
    columns = _columns(records) if source_columns is None else source_columns
    for name in list(where or {}):
        _require_column(name, columns, "where")
    check_where(where)
    group_columns_read = [*columns, *group_headings] if group_headings else columns
    if isinstance(group_by, str) and "," in group_by:
        group_by = group_columns(group_by, group_columns_read)
    if isinstance(group_by, tuple):
        for column in group_by:
            _require_column(column, group_columns_read, "group_by")
    elif group_by:
        _require_column(group_by, columns, "group_by")
    for name in (sums or []):
        _require_column(name, columns, "sum")

    matches = prepared_where or _prepare_where(where)
    matching = [r for r in records if matches(r)]

    totals = {name: _total(matching, name) for name in (sums or [])}
    groups = _grouped(matching, group_by, sums or []) if group_by else []

    rows = matching[:max_rows]
    if select:
        for name in select:
            _require_column(name, columns, "select")
        rows = [{k: r.get(k) for k in select} for r in rows]

    return {
        "rows": rows,
        "row_count_total": len(matching),
        "row_count_before_where": len(records),
        "truncated": len(matching) > len(rows),
        "totals": totals,
        **({"group_fields": group_by} if isinstance(group_by, tuple) else {}),
        "groups": groups,
    }


def _columns(records: list) -> list:
    seen: dict = {}
    for record in records:
        for key in record:
            seen[key] = True
    return list(seen)


def _require_column(name: str, columns: list, where_used: str) -> None:
    if columns and name not in columns:
        raise MissingColumnError(where_used, name, columns)


def _total(records: list, column: str) -> float:
    # Decimal addition keeps the finest input precision without exposing float rounding noise.
    values = (_as_number(r.get(column)) for r in records)
    return float(sum(Decimal(str(n)) for n in values if n is not None))


def _group_value(record, column):
    cell = record.get(column)
    return "" if cell is None else cell


def group_key(record, column):
    if isinstance(column, tuple):
        return tuple(_group_value(record, name) for name in column)
    return _group_value(record, column)


def _grouped(records: list, column, sums: list) -> list:
    buckets: dict = {}
    for record in records:
        buckets.setdefault(group_key(record, column), []).append(record)
    two = isinstance(column, tuple)
    return [{**({"key": key[0], "key2": key[1]} if two else {"key": key}),
             "count": len(rows), "sums": {name: _total(rows, name) for name in sums}}
            for key, rows in buckets.items()]


def _order_two(groups, first, periods, group_amounts):
    from collections import defaultdict

    def amount(group):
        if not first:
            return group["count"]
        exact = group_amounts.get((group["key"], group["key2"])) if group_amounts else None
        if exact and first in exact:
            return exact[first]
        return Decimal(str(group["sums"][first] or 0))

    totals = defaultdict(dict)
    for group in groups:
        by_currency = totals[group["key"]]
        currency = group.get("currency") if first else None
        by_currency[currency] = by_currency.get(currency, 0) + amount(group)
    first_keys = sorted(totals, key=lambda key: (0 if periods[0] else -max(totals[key].values()), str(key)))
    rank = {key: index for index, key in enumerate(first_keys)}
    return sorted(groups, key=lambda group: (
        rank[group["key"]], 0 if periods[1] else -amount(group), str(group["key2"])))


def _code_equality(cell, condition) -> Optional[bool]:
    """Keep integer codes with leading zeros distinct during equality checks."""
    from .report_html import has_leading_zero

    got = str(cell).strip() if cell is not None else ""
    wanted = str(condition).strip()
    if got and any(has_leading_zero(value) and value.lstrip("-").isdecimal()
                   for value in (got, wanted)):
        return got == wanted
    return None


def _matches(cell, condition) -> bool:
    """One `where` clause. Equality preserves code spellings and can match numeric cells
    against textual numbers. A list matches any of its conditions."""
    if isinstance(condition, (list, tuple)):
        return any(_matches(cell, one) for one in condition)
    text = str(condition).strip()
    if text == "":
        # A blank element is not parsed into the row at all, so "" must match a missing cell:
        # where={"DueDate": ""} lists the undated invoices (order-register re-review M3).
        return cell is None or not str(cell).strip()

    if text.lower().startswith(_CONTAINS):
        # A missing cell is blank, never the word "None" (Sol review 2026-12-09).
        return text[len(_CONTAINS):].strip().lower() in ("" if cell is None else str(cell)).lower()

    for operator_text in _COMPARISONS:
        if text.startswith(operator_text):
            raw = text[len(operator_text):].strip()
            iso = _iso_pair(cell, raw)
            if iso:
                got, wanted = iso
                return {">=": got >= wanted, "<=": got <= wanted, "!=": got != wanted,
                        ">": got > wanted, "<": got < wanted, "=": got == wanted}[operator_text]
            if operator_text == "=" and raw == "":
                return cell is None or not str(cell).strip()
            if operator_text in ("=", "!=") and not _ISO.match(raw):
                same = _code_equality(cell, raw)
                if same is not None:
                    return same if operator_text == "=" else not same
            wanted = _as_number(raw)
            got = _as_number(cell)
            # "=" and "!=" with a TEXT condition compare the text: before 2026-10-04 they compared
            # numbers only, so {"Location": "!=;;;"} matched nothing. A numeric condition stays
            # numeric (a blank cell is not "!=0": the balance sheet's 19 non-zero lines, not 111),
            # a missing cell never matches, and an ISO date against another form matches nothing.
            if wanted is None and operator_text in ("=", "!=") and cell is not None \
                    and not _ISO.match(raw):
                same = str(cell).strip().lower() == raw.lower()
                return same if operator_text == "=" else not same
            if operator_text == "!=" and wanted is not None and got is None \
                    and cell is not None and str(cell).strip():
                return True             # "!=10001" kept no text code such as ACME (re-review N3)
            if wanted is None or got is None:
                return False
            if operator_text == ">=":
                return got >= wanted
            if operator_text == "<=":
                return got <= wanted
            if operator_text == "!=":
                return got != wanted
            if operator_text == ">":
                return got > wanted
            if operator_text == "<":
                return got < wanted
            return got == wanted

    iso = _iso_pair(cell, text)
    if iso:
        return iso[0] == iso[1]
    same = _code_equality(cell, condition)
    if same is not None:
        return same
    wanted, got = _as_number(text), _as_number(cell)
    if wanted is not None and got is not None:
        return wanted == got
    return str(cell).strip().lower() == text.lower()


def _prepare_where(where):
    """Share the same predicates between the page boundary and the final rows."""
    tests = [(field, _prepare_condition(value)) for field, value in (where or {}).items()]
    return lambda row, zero_fields=(): all(test(row.get(field), field in zero_fields)
                                           for field, test in tests)


def _prepare_condition(condition):
    """Index plain alternatives. Only explicit operators need individual comparisons."""
    from .report_html import has_leading_zero

    def code(text):
        return has_leading_zero(text) and text.lstrip("-").isdecimal()

    words, numbers, dates, operators = set(), set(), {}, []

    def add(value):
        if isinstance(value, (list, tuple)):
            for item in value:
                add(item)
            return
        text = str(value).strip()
        if text.lower().startswith(_CONTAINS):
            part = text[len(_CONTAINS):].strip().lower()
            operators.append(lambda cell, _: part in ("" if cell is None else str(cell)).lower())
        elif text.startswith(_COMPARISONS):
            operators.append(_prepare_comparison(text))
        elif _ISO.match(text):
            dates.setdefault(len(text), set()).add(text)
        else:
            words.add(text.lower())
            if not code(text) and (number := _as_number(text)) is not None:
                numbers.add(number)

    add(condition)

    def matches(cell, blank_zero=False):
        text = str(cell).strip()
        if text.lower() in words or (cell is None and "" in words):
            return True
        if blank_zero and (cell is None or not text) and 0 in numbers:
            return True
        if numbers and not code(text) and _as_number(cell) in numbers:
            return True
        if dates and _ISO.match(text) and any(text[:n] in values for n, values in dates.items()):
            return True
        return any(test(cell, blank_zero) for test in operators)

    return matches


def _prepare_comparison(text):
    import operator
    op = next(prefix for prefix in _COMPARISONS if text.startswith(prefix))
    compare = {">=": operator.ge, "<=": operator.le, "!=": operator.ne,
               ">": operator.gt, "<": operator.lt, "=": operator.eq}[op]
    raw = text[len(op):].strip()
    if op not in ("=", "!=") and _MONTH.fullmatch(raw):       # ">=2026-03": whole months
        return lambda cell, _: bool(_MONTH.match(str(cell).strip())) and compare(str(cell).strip()[:7], raw)
    if _ISO.match(raw):
        return lambda cell, _: bool(pair := _iso_pair(cell, raw)) and compare(*pair)
    if op == "=" and not raw:
        return lambda cell, _: cell is None or not str(cell).strip()
    wanted = _as_number(raw)
    folded = raw.lower()

    def matches(cell, blank_zero=False):
        if blank_zero and wanted is not None and (cell is None or not str(cell).strip()):
            return compare(0, wanted)
        if op in ("=", "!="):
            same = _code_equality(cell, raw)
            if same is not None:
                return same if op == "=" else not same
            if wanted is None:
                return cell is not None and compare(str(cell).strip().lower(), folded)
        got = _as_number(cell)
        if op == "!=" and got is None:
            return cell is not None and bool(str(cell).strip())
        return wanted is not None and got is not None and compare(got, wanted)

    return matches


def table_answer(answer, max_rows, *, full_table=False, language="en", group_amounts=None,
                 all_groups=False):
    """Keep the summary visible even when the client cuts the end of the JSON."""
    groups = answer.get("groups")
    if group_fields := answer.get("group_fields"):
        first = next(iter(groups[0]["sums"] if groups else answer["totals"]), None)
        register = answer.get("register")
        periods = [register and field.endswith((":month", ":year")) for field in group_fields]
        answer["groups"] = groups = _order_two(groups, first, periods, group_amounts)
        if not register:
            answer["notes"].append("Grouped by %s and %s, largest first by %s."
                                   % (*group_fields, first or "count"))
        if not full_table:
            answer.pop("group_fields")
    if groups and not full_table:
        total = len(groups)
        answer["groups_total"] = total
        if not all_groups:
            _page_groups(answer, max_rows, language)
    for key in ("rows", "groups"):
        if key in answer:
            answer[key] = answer.pop(key)
    return answer


def _page_groups(answer, max_rows, language="en"):
    groups = answer["groups"]
    shown = fit_budget({"rows": groups[:max_rows]})["rows"]
    _keep_whole_first_key(groups, shown)
    answer["groups"] = shown
    if len(shown) < len(groups):
        answer["truncated"] = True
        answer["notes"].append(_group_page_note(len(shown), len(groups), language))


def _keep_whole_first_key(groups, shown):
    if not shown or len(shown) == len(groups) or "key2" not in shown[-1]:
        return
    last = shown[-1]["key"]
    if shown[0]["key"] != last and groups[len(shown)]["key"] == last:
        while shown[-1]["key"] == last:
            shown.pop()


def _group_page_note(shown, total, language="en"):
    from .comparison_texts import plural
    return plural(language, "cmp.groups", shown, total=plural(language, "cmp.groups.total", total))


def fit_budget(shaped: dict, narrow: str = "where or select") -> dict:
    """Cut `rows` to RESULT_CHARS of JSON, keeping the first ones. Totals and groups are left
    alone — they already cover every matching row — and `budget_note` says what happened."""
    rows = shaped.get("rows") or []
    if len(json.dumps(rows, ensure_ascii=False)) <= RESULT_CHARS:
        return shaped
    kept, used = [], 2
    for row in rows:
        size = len(json.dumps(row, ensure_ascii=False)) + 2
        if used + size > RESULT_CHARS:
            break
        kept.append(row)
        used += size
    shaped["rows"] = kept
    shaped["truncated"] = True
    shaped["budget_note"] = ("returned %d of the %d matching rows: more would pass %d characters, "
                             "about what an AI client accepts in one answer. Totals and groups "
                             "cover all of them; narrow with %s to see the rest."
                             % (len(kept), shaped.get("row_count_total", len(rows)), RESULT_CHARS,
                                narrow))
    return shaped


def _group_currencies(entry):
    return (set(entry.pop("_currency_codes", ())) | set(entry.get("totals_by_currency", {}))
            | {group["currency"] for group in entry["groups"] if "currency" in group})


def _period_comparison(entries, sums, first_period):
    by_period = {
        entry["period"]: {(group["key"], group.get("key2")): group for group in entry["groups"]}
        for entry in entries
    }
    keys = dict.fromkeys(key for groups in by_period.values() for key in groups)
    first = by_period.get(first_period, {})

    def amount(key):
        group = first.get(key)
        if group is None:
            return 0
        return group["sums"][sums[0]] if sums else group["count"]

    ordered = sorted(keys, key=amount, reverse=True)
    if any(key[1] is not None for key in keys):         # two fields: the rows of one first key stand together
        whole = Counter()
        for key in keys:
            whole[key[0]] += amount(key)
        ordered.sort(key=lambda key: (-whole[key[0]], str(key[0])))
    comparison = []
    for key in ordered:
        row = {"key": key[0]}
        if key[1] is not None:
            row["key2"] = key[1]
        if sums:
            row["sums"] = {field: {period: groups[key]["sums"][field] if key in groups else 0
                                   for period, groups in by_period.items()} for field in sums}
        else:
            row["counts"] = {period: groups[key]["count"] if key in groups else 0
                             for period, groups in by_period.items()}
        comparison.append(row)
    return comparison


_ROW_PREVIEW_NOTE = re.compile(r"^(?:Showing \d+ of \d+ rows;|returned \d+ of \d+ matching rows:)")
_GROUP_PREVIEW_NOTE = re.compile(r"^Showing \d+ of \d+ groups\.")


def _remove_preview_notes(entry, *patterns):
    if "notes" in entry:
        entry["notes"] = [note for note in entry["notes"]
                          if not any(pattern.match(note) for pattern in patterns)]


def periods_answer(doc, language, entries, note, group_by, sums, max_rows):
    titles = doc.get("title") or {}
    answer = {"id": doc["id"], "title": titles.get(language) or titles.get("en") or doc["id"],
              "periods": entries, "notes": [note] if note else []}
    read = [entry for entry in entries if "error" not in entry]
    if group_by:
        currencies = [_group_currencies(entry) for entry in read]
        if len(set().union(*currencies)) > 1:
            reason = ("at least one period contains several currencies" if any(len(codes) > 1 for codes in currencies)
                      else "the periods use different currencies")
            answer["notes"].append(f"Use the period groups because {reason}.")
            for entry in read:
                _page_groups(entry, max_rows)
        else:
            answer["comparison"] = _period_comparison(read, sums or [], entries[0]["period"])
            for entry in read:
                _remove_preview_notes(entry, _ROW_PREVIEW_NOTE)
                del entry["groups"], entry["rows"]
                entry.pop("truncated", None)
    for entry in entries:
        entry.pop("id", None)
        for name in ("notice", "hr_warning", "update"):
            if name in entry:
                answer.setdefault(name, entry.pop(name))
    # A failure without notes gives no evidence that the note applies to its period.
    common = [note for note in dict.fromkeys(entries[0].get("notes", []))
              if all(note in entry.get("notes", []) for entry in entries[1:])]
    answer["notes"].extend(common)
    for entry in entries:
        if "notes" in entry:
            local = [note for note in entry.pop("notes") if note not in common]
            if local:
                entry["notes"] = local
    unread = [entry["period"] for entry in entries if entry.get("error") == "not_read"]
    if unread:
        if any(entry.get("error") == "too_slow" for entry in entries):
            answer["notes"].append(f"Books may still be running the timed-out report. "
                                   f"Ask again for {', '.join(unread)} after it finishes.")
        else:
            answer["notes"].append(f"Ask again for {', '.join(unread)} because the time limit was reached.")
    return answer


def fit_periods_budget(answer):
    """Fit the entire reply. Keep dates, errors, totals and counts ahead of previews."""
    def size(value):
        return len(json.dumps(value, ensure_ascii=False))

    if size(answer) <= RESULT_CHARS:
        return answer
    answer["notes"].append("Some rows or groups were left out to fit the answer size limit.")
    tables = []
    truncation = []
    for entry in [answer, *answer["periods"]]:
        _remove_preview_notes(entry, _ROW_PREVIEW_NOTE, _GROUP_PREVIEW_NOTE)
        if "period" in entry and (entry.get("rows") or entry.get("groups")):
            truncation.append((entry, entry.get("truncated", False),
                               len(entry.get("rows", [])), len(entry.get("groups", []))))
            entry["truncated"] = True
        for field in ("rows", "groups", "comparison"):
            if entry.get(field):
                rows = entry[field]
                two_fields = field != "rows" and "key2" in rows[0]
                if two_fields:
                    total = entry.get("groups_total", len(rows))
                    entry.setdefault("notes", []).append(_group_page_note(total, total))
                tables.append((entry, field, rows, two_fields))
                entry[field] = []
    available = RESULT_CHARS - size(answer)
    for index, (entry, field, rows, two_fields) in enumerate(tables):
        share = available // (len(tables) - index)
        page = entry[field]
        for row in rows:
            cost = size(row) + (2 if page else 0)
            if cost > share:
                break
            page.append(row)
            share -= cost
            available -= cost
        if two_fields:
            before = size(page) + size(entry["notes"])
            _keep_whole_first_key(rows, page)
            total = entry.get("groups_total", len(rows))
            if len(page) < total:
                entry["notes"][-1] = _group_page_note(len(page), total)
            else:
                entry["notes"].pop()
            available += before - size(page) - size(entry["notes"])
    for entry, was_truncated, rows, groups in truncation:
        if len(entry.get("rows", [])) == rows and len(entry.get("groups", [])) == groups:
            entry["truncated"] = was_truncated
    if size(answer) > RESULT_CHARS:
        return {"error": "result_too_large", "id": answer["id"],
                "why": "The period summaries exceed the answer size limit. Narrow the report and ask again."}
    return answer


def _iso_pair(cell, wanted: str) -> Optional[tuple]:
    """`(cell cut to the value's length, value)` when both are ISO dates or timestamps."""
    got = str(cell).strip()
    if _ISO.match(wanted) and _ISO.match(got) and len(got) >= len(wanted):
        return got[:len(wanted)], wanted
    return None


def _as_number(value) -> Optional[float]:
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    from . import report_html            # local: report_html owns the ERP's number format
    return report_html.to_number(value)


# -- running one, end to end ---------------------------------------------------------------


# %s is the refusal sentence. Local mode quotes Books' own words for troubleshooting.
# Hosted mode uses a fixed sentence so the Books text stays on the server.
_ACCESS_DENIED = (
    "%s It gives the same refusal for two different "
    "problems: the run name in the catalogue no longer matches this build, or the API user's "
    "access group lacks Full on the module row and the report window row. Check the access "
    "group first — it is the common one — then the run name."
)


LANGUAGES = {"en": "ENG", "et": "EST", "ru": "RUS", "fi": "FIN",
             "lv": "LAT", "lt": "LIT", "no": "NOR", "sv": "SWE"}


def _order_status_language(lang: str) -> str:
    language = next((key for key, code in LANGUAGES.items() if code == lang), "en")
    return "nb" if language == "no" else language


def language_refusal(language: str) -> Optional[dict]:
    if language != "" and language not in LANGUAGES:
        return {"error": "bad_language", "why": "Choose a report language from " + ", ".join(LANGUAGES)}
    return None


def run(doc: dict, session, spec: dict, select: Optional[list] = None,
        where: Optional[dict] = None, sums: Optional[list] = None,
        group_by: Optional[str] = None, max_rows: int = 200,
        timeout: float = 60.0, join: Optional[dict] = None, raw: bool = False,
        language: str = "", *, full_table=False, period_batch=False) -> dict:
    """`_run`, and a failure after sending names the client's defaults that went with it: a
    timeout with the Detailed mode ticked by default is narrowed by that box, not the period."""
    if COMPANY_UNPROVEN and _company(session) != "1":   # P6 fallback, before any HTTP
        return {"error": "company_unproven", "id": doc.get("id"), "why": COMPANY_UNPROVEN}
    if refused := language_refusal(language):
        return refused
    seen: dict = {}
    result = _run(doc, session, spec, select, where, sums, group_by, max_rows, timeout, join, raw,
                  seen, language=language, full_table=full_table, period_batch=period_batch)
    if result.get("error") and supplier_prepayments.selected(doc, spec or {}):
        from .comparison_texts import say
        why = say("nb" if language == "no" else language, "cmp.supplier.prepayment_unknown")
        result = dict(result, why=(why + " " + result.get("why", "")).strip())
    if result.get("error") and seen.get("sending"):
        added = client_defaults(doc, spec or {}, seen.get("allowed"))
        if added:
            result["defaults_sent"] = sorted(added)
    return result


def probe_window_field(doc: dict, session, field: str, value, *, build: str,
                       timeout: float = 90.0) -> dict:
    """Test one parsed Books-window field and return only its outcome and counts."""
    from .erp import ErpError, HTTPException, RestApiNotAllowed, SignInAgain, VersionChanged

    not_sent = {"dispatched": False}
    if config.mode() != "local":
        return dict(not_sent, error="probe_unavailable")
    if not build or getattr(session, "system_version", None) != build or not getattr(session, "cookie", None):
        return dict(not_sent, error="probe_build_mismatch")
    if getattr(session, "usercode_resolved", False) is not True:
        return dict(not_sent, error="probe_usercode_unresolved")
    if COMPANY_UNPROVEN and _company(session) != "1":
        return dict(not_sent, error="company_unproven")
    if doc.get("spec_source") != "books-window" or doc.get("reader") or field not in (doc.get("spec") or {}):
        return dict(not_sent, error="bad_spec")
    probe = dict(doc, spec={field: doc["spec"][field]})
    seen: dict = {}
    try:
        result = _run(probe, session, {field: value}, timeout=timeout, raw=True, seen=seen, probe_field=field)
    except (RestApiNotAllowed, SignInAgain):
        result = {"error": "probe_session_lost"}
    except control.Stopped as exc:
        result = {"error": exc.refusal["error"]}
    except VersionChanged:
        result = {"error": "probe_build_mismatch"}
    except HTTPException:
        result = {"error": "unreachable"}
    except TimeoutError:
        result = {"error": "too_slow"}
    except (OSError, ErpError):
        result = {"error": "transport_error"}
    else:
        if seen.get("sending") and session.system_version != build:
            result = {"error": "probe_build_mismatch"}

    if error := result.get("error"):
        if not seen.get("sending"):
            return dict(not_sent, error=error)
        if error == "probe_field_refused":
            return {"error": error, "field": field}
        if result.get("parsed_books_reply") is True:
            return {"error": error, "parsed_books_reply": True}
        return {"error": error}
    return {"rows": len(result.get("records") or []), "seconds": result.get("seconds")}


def _probe_books_refusal(body: bytes, field: Optional[str] = None) -> Optional[dict]:
    from . import report_html

    # The report parser can extract an errstr from a fragment. Clearing a probe
    # reservation requires a complete Books error envelope.
    try:
        root = ElementTree.fromstring(report_html._decode(body))
    except ElementTree.ParseError:
        return None
    reply = root.find("res") if root.tag == "data" else None
    if reply is None or "errstr" not in reply.attrib:
        return None
    if field is not None and re.fullmatch(
            rf"""Invalid value for field (['"]){re.escape(field)}\1\.?""",
            reply.attrib["errstr"].strip()):
        return {"error": "probe_field_refused"}
    return {"error": "access_denied", "parsed_books_reply": True}


# P6 (Task 35, review 2026-11-17 M12): reports name their company with `compno` (erp.web_api).
# Measured on pkorea 2026-11-18, companies 1 and 4: each answers from its own company
# (docs/probes/2026-11-P6-company.md), so nothing is refused. Should Books ever answer from
# the wrong company, set COMPANY_UNPROVEN = COMPANY_UNPROVEN_TEXT: reports on any company but 1
# are then refused before any HTTP; register reads (REST /api/<code>) are unaffected.
COMPANY_UNPROVEN: Optional[str] = None
COMPANY_UNPROVEN_TEXT = (
    "Reports are tested on Books company 1 only, and this connector is set up for another "
    "company, so it does not run reports here: one could answer from the wrong company. "
    "Registers (find_records, show_documents) still answer from the configured company.")


def _company(session) -> Optional[str]:
    try:
        return session.cfg.company
    except Exception:            # cannot tell = not company 1
        return None


def _drop_log_read(session) -> None:
    try:
        del session._server_log_read
    except AttributeError:
        pass


def field_refusal(doc, session, spec, allowed):
    """Refuse when the customer's own ERP cannot confirm the report's fields."""
    # A Books-window entry off its checked builds is refused with no fields given too.
    if allowed is None and (spec or off_its_build(doc, session)):
        return unverified(doc, spec, session)
    return None


def dispatch_refusal(doc, session):
    """A stop or a new build can change eligibility while the fields are being read."""
    return control.report_dispatch(doc) or log_refusal(doc, session) or crash_refusal(doc, session)


def _report_currency_codes(report, records, matches):
    # Printed currency-code columns can disappear from the preview after select or paging.
    headings = {"currency", "currency code", "curncy", "curncycode", "valuuta", "valuutta",
                "valuutakood", "valuta", "valūta", "valiuta", "валюта"}
    fields = report.keys()
    columns = [field for field in fields if field.casefold().strip().rstrip(".") in headings]
    # The ledger also prints currencies in unlabelled cells, next to an amount.
    unnamed = [field for field in fields if field.strip().casefold() == "c"
               or (report.layout == "ledger" and re.fullmatch(r"c[0-9]+", field))]
    if not (columns or unnamed):
        return []
    matching = [row for row in records if matches(row)]
    codes = {str(row[field]).strip().upper() for row in matching for field in columns if row.get(field)}
    for field in unnamed:
        values = {str(row[field]).strip() for row in matching if row.get(field)}
        if values and all(re.fullmatch(r"[A-Z]{3}", value) for value in values):
            codes.update(values)
    return sorted(codes - {""})


def _retry_today():
    return date.today().isoformat()


def _retry_key(doc, session, spec, sent, language, lang, day):
    from .erp import _report_body
    # Resolve duplicate flag names in wire order. Blank dates can mean today.
    body = _report_body(doc.get("window_class"), doc.get("repname"), sent, lang)
    values = [_company(session), session.system_version, doc.get("id"), spec, sent, language, day, body]
    return sha256(json.dumps(values, sort_keys=True).encode()).digest()


def _keep_for_correction(slot, generation, key, report, read_at):
    # Bound the actual UTF-8 bytes held, including headings, sections and totals.
    data = bytearray()
    for part in json.JSONEncoder(ensure_ascii=False, separators=(",", ":")).iterencode(vars(report)):
        data.extend(part.encode())
        if len(data) > 5_000_000:
            return
    slot.keep(generation, key, read_at, data)


def _track_generation(run):
    @wraps(run)
    def tracked(doc, session, *args, **kwargs):
        from .erp import ReportRetry
        slot = getattr(session, "report_retry", None)
        token = ReportRetry.active.set((session, getattr(slot, "generation", None)))
        try:
            return run(doc, session, *args, **kwargs)
        finally:
            ReportRetry.active.reset(token)
    return tracked


@_track_generation
def _run(doc: dict, session, spec: dict, select: Optional[list] = None,
         where: Optional[dict] = None, sums: Optional[list] = None,
         group_by: Optional[str] = None, max_rows: int = 200,
         timeout: float = 60.0, join: Optional[dict] = None, raw: bool = False,
         seen: Optional[dict] = None, *, probe_field: Optional[str] = None, language: str = "",
         full_table=False, period_batch=False) -> dict:
    """Gate, build, call, parse, shape. Every failure comes back as a payload the model can
    act on, never as an exception and never as the ERP's own wording.

    `raw` hands back every parsed record unshaped — for code in this connector that reads a
    report itself (the bank balance, records.read_block) and must not lose rows to the model's
    row budget. The gate, the crash memory and the error handling are the same."""
    from . import report_html
    from .erp import (VERSION_CHANGED, CompanyAccessError, ErpError, HTTPException,
                      ConnectorBlocked, ReportsClosed, RestApiNotAllowed, SignInAgain, VersionChanged,
                      books_unreachable, desktop_read_timeout, supports_1381, version_text)

    refusal = gate(doc, session)
    if refusal:
        if refusal.get("error") == "stopped":
            _drop_log_read(session)     # nor served from this session's saved log read
        return refusal

    try:
        if join:
            refusal = check_join(join)
            if refusal:
                return dict(refusal, id=doc.get("id"))
        # The customer's own fields for this window: read after every refusal that needs no ERP,
        # so a refused request never reaches it at all (once per Books version, then from disk).
        check_given(doc, spec or {})
        if join:
            join = dict(join)
            refusal = _check_join_fields(session, join)
            if refusal:
                return dict(refusal, id=doc.get("id"))
        allowed = (erp_fields.allowed(session, doc) if probe_field is None
                   else frozenset({probe_field}))
        checked_on = getattr(session, "system_version", None)
        if seen is not None:
            seen["allowed"] = allowed
        if refused := field_refusal(doc, session, spec or {}, allowed):
            return refused
        # The ERP's date format is read only if a date needs it, after every refusal above.
        sent = build_spec(doc, spec, date_format=lambda: dates.erp_format(session), allowed=allowed)
    except SpecError as exc:
        return {"error": "bad_spec", "id": doc.get("id"), "why": str(exc)}
    except control.Stopped as exc:          # before the broad handler: a stop is its own answer
        if propagate_stops.get():
            raise
        return dict(exc.refusal)
    except (OSError, ErpError, HTTPException) as exc:
        if isinstance(exc, (RestApiNotAllowed, SignInAgain, CompanyAccessError, ConnectorBlocked)):
            raise
        if probe_field is not None:
            error = "probe_build_mismatch" if isinstance(exc, VersionChanged) else "probe_date_lookup_failed"
            return {"error": error}
        if period_batch and erp_fields._is_timeout(exc):
            raise
        if isinstance(exc, HTTPException) or (
                _hosted() and (books_unreachable(exc) or erp_fields._is_timeout(exc))):
            raise
        # Reading the date format, not running the report: never a crash to remember.
        return {"error": "unreachable", "id": doc.get("id"),
                "why": "the ERP could not be reached to read its date format: %s"
                       % safe_reason(exc)[:160]}

    # A reader of its own for a reply the table parser cannot read (S8, the server log).
    log_reader = doc.get("reader") == "server_log"
    reader_notes = []
    def _labelled(names):
        return ", ".join("%s (%s)" % ((doc["spec"][name].get("label") or name).replace("_", ""), name)
                         for name in names)
    added = client_defaults(doc, spec or {}, allowed)
    left_out = {}
    if added:
        reader_notes.append(DEFAULTS_NOTE % _labelled(added))
    elif allowed is None:
        left_out = client_defaults(doc, spec or {}, frozenset(doc.get("spec") or {}))
        if left_out:
            reader_notes.append(DEFAULTS_UNCONFIRMED % _labelled(left_out))
    # Keep the instructions about defaults out of Excel. Later reader notes can be data warnings.
    chat_notes = reader_notes.copy()
    if log_reader:
        from . import server_log
        # The size is a field the connector writes itself, after build_spec: it goes out only
        # when this ERP declares it (opus review 04.10, M1). Without it the server reads its own
        # default, about the last 100 KB (measured 04.10), and no bigger reread is tried.
        if allowed is not None and "long1" in allowed:
            sent, size_note = server_log.size(sent)
            reader_notes += [size_note] if size_note else []
        else:
            sent = {k: v for k, v in sent.items() if k != "long1"}
            reader_notes.append(server_log.UNSIZED_NOTE)

    # A re-login after the check (reading the date format, say) can reveal an upgraded ERP; the
    # fields were checked against the old build, so nothing is sent (re-review 04.10, S1).
    now_on = getattr(session, "system_version", None)
    if probe_field is not None:
        if now_on != checked_on or not session.cookie:
            return {"error": "probe_build_mismatch"}
    if checked_on and now_on and now_on != checked_on:
        return {"error": "unreachable", "id": doc.get("id"),
                "why": VERSION_CHANGED % (version_text(checked_on), version_text(now_on))}
    # The report's own stops again, right before it goes out: one may have arrived while the
    # fields were read (review 2026-11-18, MUST 2).
    stopped = dispatch_refusal(doc, session)
    if stopped:
        _drop_log_read(session)
        return stopped
    if probe_field is not None and getattr(session, "usercode_resolved", False) is not True:
        return {"error": "probe_usercode_unresolved"}
    if period_batch:
        try:
            timeout = desktop_read_timeout(timeout)
        except TimeoutError:
            return {"error": "not_read"}
    if seen is not None:
        seen["sending"] = True
    lang = LANGUAGES[language] if language and supports_1381(now_on) else ""
    if language and not lang:
        reader_notes.append("The requested language was not applied. It requires Books 8.5.56.1381 or newer.")
    options = {"lang": lang} if lang else {}
    # The log has its own paging and reuse rules. Internal readers ask for raw rows.
    retry = None
    if not (log_reader or raw or period_batch or join or probe_field is not None or
            (doc.get("id") or "").startswith("MCP/")):
        retry = getattr(session, "report_retry", None)
    reused = None
    try:
        if retry is not None:
            day = _retry_today()
            key = _retry_key(doc, session, spec, sent, language, lang, day)
            _, generation = retry.active.get()
            reused = retry.take(generation, key)
        if reused:
            # No socket this time. Apply the same live session and control checks.
            session._before_send()
            session._guard("POST", session.cfg.server_root + "/WebExcellentAPI.hal?action=report")
            if stopped := dispatch_refusal(doc, session):
                if seen is not None:
                    seen["sending"] = False
                _drop_log_read(session)
                return stopped
            if not retry.valid(generation, reused[0]):
                reused = None
        if reused:
            _, read_at, data = reused
            report = report_html.Report(**json.loads(data))
            response = types.SimpleNamespace(seconds=0.0)
            reader_notes.append(f"Reused rows read at {read_at}.")
        elif log_reader:
            got = server_log.read(session, doc, sent, timeout, **options)
            bound = server_log.lower_bound((where or {}).get("Time"))
            first_kb = None
            bigger = server_log.reread_size(got.kb, got.report, bound) if "long1" in sent else None
            if bigger:
                first_kb, first_seconds = got.kb, got.seconds
                sent = dict(sent, long1=bigger)
                got = server_log.read(session, doc, sent, timeout, **options)
                got.seconds += first_seconds
            report, response = got.report, types.SimpleNamespace(seconds=got.seconds)
            reader_notes += [n for n in (server_log.reuse_note(got),
                                         server_log.reach_note(report, bound, got.kb, first_kb))
                             if n]
        elif supplier_prepayments.selected(doc, sent):
            report, seconds = supplier_prepayments.balances(doc, session, sent, timeout, language, options)
            response = types.SimpleNamespace(seconds=seconds)
            read_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
        else:
            response = session.run_report(doc["window_class"], doc["repname"], sent,
                                          timeout=timeout, **options)
            read_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
            if getattr(response, "status", 200) != 200:
                if probe_field is not None:
                    if response.status in (401, 403):
                        return _probe_books_refusal(response.body) or {"error": "access_denied"}
                    if response.status == 408:
                        return {"error": "too_slow"}
                    error = "unreachable" if response.status >= 500 else "probe_unconfirmed"
                    return {"error": error, "id": doc.get("id")}
                failed = report_html.ReportError("the ERP answered HTTP %d" % response.status)
                failed.status = response.status
                raise failed
            report = report_html.parse_report(response.body, keep_cells=raw and doc.get("id") == "NL/nominal-ledger",
                                              ledger=doc["repname"] in ("ARRn", "APRn"),
                                              statement=doc["repname"] in ("APS2Rn", "ARS2Rn"),
                                              order_status=doc["repname"] == "ORInfoRn")
            if probe_field is not None and not re.fullmatch(
                    rb"(?:\xef\xbb\xbf)?\s*(?:<\?xml[^>]*\?>\s*)?<report(?:\s[^>]*)?>.*</report>\s*",
                    response.body, re.DOTALL):
                return {"error": "probe_unconfirmed"}
    except ReportsClosed:
        return {"error": "probe_unconfirmed" if probe_field else "reports_closed",
                "id": doc.get("id"), "why": REPORTS_CLOSED}
    except report_html.ReportError as exc:
        if probe_field is not None and exc.errstr is not None:
            return _probe_books_refusal(response.body, probe_field) or {"error": "probe_unconfirmed"}
        ledger_denied = doc.get("id") == "NL/nominal-ledger" and getattr(exc, "status", None) == 403
        if exc.errstr is not None or ledger_denied:
            hosted = _hosted()
            # Hosted and plugin mode pass on neither Books' words nor the login (Astra
            # review of slice 2, MUST 4): the unconfirmed user code is the saved login itself.
            fixed = hosted or _stdio()
            detail = ("Excellent Books refused this report." if fixed or ledger_denied else
                      "the ERP refused this report and said: %s." % exc.errstr)
            why = _ACCESS_DENIED % detail
            # The one clue that separates the two causes. If nothing confirmed the UserVc Code,
            # the connector is very likely sending a login e-mail where a Code belongs, and the
            # refusal is the ERP saying it does not know that user — not that rights are short.
            unconfirmed = getattr(session, "usercode_resolved", True) is False
            if unconfirmed and not fixed:
                why += (" NOTE: the UserVc Code for this connector was never confirmed, so %r "
                        "is being sent as `usercode` on trust. On many servers REST logs in "
                        "with an e-mail while the report endpoint wants the Code, and that "
                        "produces exactly this refusal. Check that before the access group, or "
                        "set EBMCP_USERCODE in `.env`."
                        % getattr(session, "usercode", None))
            elif unconfirmed and not hosted:
                why += STDIO_USERCODE_NOTE
            return {"error": "access_denied", "id": doc.get("id"), "why": why}
        status = getattr(exc, "status", None)
        if _stdio() and status:
            # The number is no secret and tells the person what to check (Astra recheck).
            why = "Excellent Books answered HTTP %d and returned no report." % status
        elif _hosted() or _stdio():
            why = "Excellent Books did not return a readable report."
        else:
            why = str(exc)
        return {"error": "report_error", "id": doc.get("id"), "why": why}
    except control.Stopped as exc:
        # The report request can stop during re-login after its first attempt.
        if propagate_stops.get():
            raise
        if seen is not None and probe_field is None:
            seen["sending"] = False
        return dict(exc.refusal)
    except (OSError, ErpError) as exc:
        if isinstance(exc, (RestApiNotAllowed, SignInAgain, CompanyAccessError, ConnectorBlocked)):
            raise
        if isinstance(exc, VersionChanged):     # the report was not resent on the new build
            if probe_field is not None:
                return {"error": "probe_build_mismatch"}
            if seen is not None:
                seen["sending"] = False
            return {"error": "unreachable", "id": doc.get("id"), "why": str(exc)}
        if isinstance(exc, TimeoutError) or (period_batch or _hosted()) and erp_fields._is_timeout(exc):
            timeout = getattr(exc, "report_timeout", timeout)
            retry_when = " after Books finishes" if period_batch else ""
            return {"error": "too_slow", "id": doc.get("id"),
                    "why": ("The report did not finish in %.0f s. A shorter period rarely helps. "
                            "Narrow it with its own filters (an item, item group or customer in the run card's "
                            "other_fields) and run it once more%s. If it is already narrow, tell the person "
                            "to run it in Excellent Books." % (timeout, retry_when)),
                    "advice": _how_to_narrow(doc)}
        if _looks_like_a_crash(exc):
            if probe_field is None or _hosted():
                _remember_hosted_crash(doc, session)
            refused = crash_refusal(doc, session)
            return {"error": "crashed_the_server", "id": doc.get("id"),
                    "why": refused["why"] if refused else CRASH_PAUSED_WHY % CRASH_PAUSE_MINUTES}
        if _hosted() and books_unreachable(exc):
            raise
        error = "transport_error" if probe_field is not None else "unreachable"
        return {"error": error, "id": doc.get("id"), "why": safe_reason(exc)[:200]}

    if retry is not None:
        _, generation = retry.active.get()
    source_report = report
    records = report.records()
    if full_table and any(report.sections):     # an Excel row has no heading above it
        for row, section in zip(records, report.sections):
            # A total row has no code: the last heading above it is not its section.
            row.setdefault("Section", section if next(iter(row.values()), None) not in (None, "") else "")
    # Every private key is withheld from the WHOLE parsed report before anything narrows it: a
    # key printed one line per row loses its BEGIN and END rows to a join or a filter, and
    # server._finish could no longer tell its body lines from data (Task 22 gate, Sol SHOULD;
    # the join and raw paths, parked privacy SHOULD 1).
    records, keys_withheld = privacy.mask_private_keys(records)
    # Withheld already in the raw text (report_html.decode_checked): the answer still says so.
    keys_withheld += repr(report).count(privacy.PRIVATE_KEY_WITHHELD)
    before_join = len(records)
    joined_note = ""
    if join:
        # Asked again right before the lookup: a stop may have arrived while the report ran.
        stopped = control.register_refusal(join.get("register"))
        if stopped:
            return stopped
        try:
            join_options = {"require_complete": True} if full_table else {}
            records, joined_note = _join(session, records, join, _columns(records), **join_options)
        except SpecError as exc:
            return {"error": "bad_spec", "id": doc.get("id"), "why": str(exc)}
        except control.Stopped as exc:
            return dict(exc.refusal)
        except (OSError, ErpError) as exc:
            if isinstance(exc, (RestApiNotAllowed, SignInAgain, CompanyAccessError, ConnectorBlocked)):
                raise
            return {"error": "join_failed", "id": doc.get("id"),
                    "why": "the report ran, but the %s lookup behind the filter failed: %s"
                           % (join.get("register"), safe_reason(exc)[:120])}

    if raw:
        if report.empty and report.layout == "printed":
            return {"records": [], "notes": _notes(doc, report, {"truncated": False}, lang)}
        return {"id": doc.get("id"), "records": records,
                "seconds": getattr(response, "seconds", None)}

    # The log arrives newest first. A lower Time bound asks for what happened FROM that time,
    # so it pages forward from the bound, oldest first; without one the newest page stays.
    page_from_bound = log_reader and bound is not None
    if full_table:
        max_rows = len(records)
    elif log_reader:
        max_rows, cap_note = server_log.cap_rows(max_rows)
        reader_notes += [cap_note] if cap_note else []
    try:
        if report.layout == "prepayments":
            from . import comparisons
            matches = comparisons._exact(records, where, code_fields=report.header[:1])
            if where or join:
                report = replace(report, footer=[])
            if report.header[3] in (sums or []) and len({r[report.header[2]] for r in records if matches(r)}) > 1:
                from .comparison_texts import say
                raise SpecError(say(supplier_prepayments.language_of(report, language), "cmp.wait.no_sum"))
        else:
            matches = _prepare_where(where)
        shaped = postprocess(records, select=select, where=where, sums=sums, group_by=group_by,
                             prepared_where=matches, group_headings=report.keys() if group_by and "," in group_by else (),
                             max_rows=(len(records) or 1) if page_from_bound else max_rows)
        if period_batch and group_by:
            shaped["_currency_codes"] = _report_currency_codes(report, records, matches)
        if (sums or group_by) and report.layout == "sectioned" and len(report.keys()) >= 2:
            account, label = report.keys()[:2]
            if any(r.get(account) in ("", None) and r.get(label) and matches(r) for r in records):
                reader_notes.append("This report prints its own subtotal rows; they are in this sum. "
                                    "Read the printed total row, or filter to the rows with an account number.")
        # The HR cap judges the whole report: a join narrows rows like a `where` does.
        shaped["row_count_before_where"] = before_join
        if page_from_bound:
            unreached = not server_log.reached(report, bound)
            if full_table and unreached:
                return {"error": "partial_read",
                        "why": "The log did not reach the requested time. Narrow the period."}
            keep = min(max_rows, server_log.UNREACHED_ROWS) if unreached else max_rows
            shaped["rows"] = shaped["rows"][-keep:][::-1] if keep > 0 else []
            shaped["truncated"] = shaped["row_count_total"] > len(shaped["rows"])
            reader_notes.append(server_log.unreached_note(bound, len(shaped["rows"])) if unreached
                                else server_log.forward_note(bound))
        if not full_table:
            shaped = fit_budget(shaped)
        if keys_withheld:
            shaped["private_keys_withheld"] = keys_withheld
        if "budget_note" in shaped:
            reader_notes.append(shaped.pop("budget_note"))
    except SpecError as exc:
        # The guard already names every valid column; raised through the MCP tool it would
        # reach the model as a stack trace instead.
        result = {"error": exc.code, "id": doc.get("id"), "why": str(exc)}
        if reused:
            result["read_at_utc"] = read_at
            result["why"] += f" Reused rows read at {read_at}."
        elif retry is not None and isinstance(exc, MissingColumnError) and response.seconds > 5:
            try:
                # First login may have learned the build. Keep the original day and applied language.
                if now_on != session.system_version:
                    key = _retry_key(doc, session, spec, sent, language, lang, day)
                _keep_for_correction(retry, generation, key, source_report, read_at)
            except Exception:
                pass  # Saving the rows must never hide the list of valid columns.
        if period_batch and isinstance(exc, MissingColumnError):
            result["_missing_column"] = list(exc.column)
        return result
    if reused:
        shaped["read_at_utc"] = read_at
    if full_table:
        shaped["chat_notes"] = chat_notes
    shaped.update({
        "id": doc.get("id"),
        "repname": doc.get("repname"),
        "spec": sent,
        "seconds": round(getattr(response, "seconds", 0.0), 2),
        "layout": report.layout,
        "header": report.keys(),
        "empty": report.empty,
        "sections": list(dict.fromkeys(report.sections))[:20] if report.sections else [],
        "footer": report.footer,
        "notes": ([joined_note] if joined_note else []) + reader_notes + _notes(doc, report, shaped, lang, sent),
    })
    if report.layout in ("ledger", "statement") and not full_table and len(report.block_footers) > 20:
        shaped["notes"].append('Contact subtotals (block_footers) were left out. Download Excel for all of them, '
                               'or%s use group_by "%s" with sum on the balance column. The footer covers the whole '
                               'report as printed.' % ((", except in History,", "Block code")
                                                       if report.layout == "ledger" else ("", shaped["header"][0])))
    elif report.block_footers:
        shaped["block_footers"] = report.block_footers
        if report.layout in ("ledger", "statement"):
            note = ("The block_footers hold each contact's subtotal. The footer holds the grand total "
                    "for the whole report as printed." if report.layout == "statement" else
                    "The block_footers include contact subtotals and any separate prepayments. "
                    "The block_footers and footer cover the whole report as printed.")
            shaped["notes"].append(note)
            chat_notes.append(note)
    if full_table:
        if added:
            shaped["client_defaults"] = list(added)
        if left_out:
            shaped["missing_defaults"] = [(doc["spec"][k].get("label") or k).replace("_", "") for k in left_out]
        if report.block_details_left_out:
            shaped["block_details_left_out"] = report.block_details_left_out
        titles = doc.get("title") or {}
        shaped["title"] = report.title or titles.get(language) or titles.get("en") or doc["id"]
        labels = report.names or report.header
        if labels:
            shaped["headings"] = dict(zip(shaped["header"][-len(labels):], labels))
    return table_answer(shaped, max_rows, full_table=full_table, all_groups=period_batch)


# -- joining to a register the report cannot filter on ---------------------------------------

_JOIN_LIMIT = 20000


_NAME = re.compile(r"^[A-Za-z][A-Za-z0-9_]{1,31}$")


def check_join(spec: dict) -> Optional[dict]:
    """A join is a register read like any other, so it is refused BEFORE the report runs: by
    the secret gate (a filtered read of the user register answers "which records have this
    value" — opus review, 2026-10-01; a secret-named field likewise), and when its register or
    field is anything but a plain name, since both go into a URL. Returns a refusal, raises SpecError, or None."""
    column, register, field = spec.get("column"), spec.get("register"), spec.get("field")
    if not (column and register and field):
        raise SpecError("join needs column, register and field; got %r" % (spec,))
    if privacy.is_hr(register=register):
        return privacy.hr_refusal(register)
    if privacy.is_blocked(register):
        return privacy.refusal(register)
    from . import records            # local: records imports this module
    ranged = records._NEEDS_RANGE_FOLDED.get(str(register).casefold())
    if ranged:
        # A join is a filter, and a filter reads every record (Kaupo, 2026-12-04: no full ActVc reads).
        return {"error": "needs_range", "register": ranged,
                "why": "A join cannot use %s: it would read every record. " % ranged +
                       "Read it with find_records and a range instead."}
    for what, name in (("register", register), ("field", field)):
        if not _NAME.match(str(name)):
            raise SpecError("the join's %s must be a plain name such as CUVc or CountryCode, "
                            "not %r" % (what, name))
    # After the name check: a malformed field is a bad spec whatever it spells.
    secret = privacy.secret_fields([field], register=register)
    if secret:
        return {"error": "secret_field", "register": str(register), "fields": secret,
                "why": privacy.SECRET_FIELD_REFUSAL % ", ".join(secret)}
    # A report column has no source register. Books would compare a register filter before masking.
    if (str(field).strip().casefold() in {f.casefold() for f in card_notes.fields_for(register)}
            or str(column).strip().casefold() in {f.casefold() for fields in card_notes.FIELDS.values() for f in fields}):
        return {"error": "bad_spec", "why": "A join cannot use notes. Search masked notes with find_records."}
    return control.register_refusal(register)        # a stopped register stops a join too


def _check_join_fields(session, spec: dict) -> Optional[dict]:
    from . import records

    register = spec["register"]
    for attempt in range(2):
        declared = register_fields.declared_for_read(session, register)
        listing = declared
        if listing is None and register_fields._standard_only(session):
            listing = register_fields.declared(session, register)
        changes, refused = records._field_cases(register, records.load(register), listing, [spec["field"]])
        if refused:
            return refused
        field = changes.get(spec["field"], spec["field"])
        if changes and (refused := check_join(dict(spec, field=field))):
            return refused
        missing = sorted({field, "Code"} - set((declared or {}).get("header") or []))
        if declared is None or not missing:
            spec["field"] = field
            return None
        if attempt or not register_fields.refresh(session):
            break
    return {"error": "unknown_field", "register": register, "unknown": missing,
            "why": ("This ERP's Export/Import Format listing for %s does not declare the "
                    "header field(s) %s needed for the join." % (register, ", ".join(missing)))}


def _join(session, records: list, spec: dict, columns: list, *, require_complete=False) -> tuple:
    """Restrict rows to those whose `column` matches a record in another register.

    A sales report has no country filter, because country lives on the customer. So the codes
    are fetched once and the rows filtered here. `filter.<Field>=<value>` is the only filter
    syntax the REST API supports — no ranges, no LIKE, no OR — and getting it wrong returns
    every record, which makes the join silently do nothing.
    """
    from .erp import ErpError, list_records, reply_problems
    from .records import NO_REGISTER_RIGHT  # local: records imports this module
    from .write_outcome import has_data_root

    column, register = spec.get("column"), spec.get("register")
    field, value = spec.get("field"), spec.get("value")
    if not (column and register and field):
        raise SpecError("join needs column, register and field; got %r" % (spec,))
    _require_column(column, columns, "join")

    response = session.rest_get("/%s" % register,
                                **{"filter.%s" % field: value, "fields": "Code",
                                   "limit": _JOIN_LIMIT})
    if response.status in (401, 403):
        raise ErpError(NO_REGISTER_RIGHT)
    if response.status != 200:
        raise ErpError("HTTP %s" % response.status)
    joined = list_records(response.body, register)
    if require_complete and len(joined) >= _JOIN_LIMIT:
        raise SpecError("The join lookup reached its limit. Narrow the register filter.")
    if not joined:
        if reply_problems(response.body, structured=True):
            raise ErpError("Excellent Books returned an error.")
        if not has_data_root(response.body):
            raise ErpError("Excellent Books did not return a data document.")
    codes = {_code_text(row["Code"]) for row in joined if row.get("Code")}

    if not codes:
        return [], ("no %s record has %s = %s, so there was nothing to match. That is a "
                    "different answer from this report having no rows for them."
                    % (register, field, value))

    kept = [r for r in records if _code_text(r.get(column)) in codes]
    note = ("restricted to the %d %s records where %s = %s; %d of %d rows matched."
            % (len(codes), register, field, value, len(kept), len(records)))
    if len(codes) >= _JOIN_LIMIT:
        note += (" The lookup hit its %d-record ceiling, so the filter may be incomplete —"
                 " narrow it before trusting the total." % _JOIN_LIMIT)
    return kept, note


def _code_text(value) -> str:
    """A customer code like 10000000 comes back from the parser as a float, and `str()` would
    make it "10000000.0" — which matches nothing, silently."""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value).strip()


def _how_to_narrow(doc: dict) -> str:
    """The window's own optional filters, which are the only honest answer to "too slow".

    A required field cannot narrow anything — it was already sent — so it is left out.
    """
    offered = setting_labels(doc)       # never a box the next call would refuse
    optional = [(name, f.get("label") or name)
                for name, f in (doc.get("spec") or {}).items() if name in offered and not f.get("required")]
    if not optional:
        return "This report has no optional filters. A shorter period rarely helps."
    listed = ", ".join("%s (%s)" % (name, label) for name, label in optional[:8])
    return "Available filters: " + listed


def _looks_like_a_crash(exc: Exception) -> bool:
    from .erp import looks_like_a_crash
    return looks_like_a_crash(exc)


LABELS_NOTE = ("Headings are in the Books user's language. Pass language=\"en\" for English headings "
               "(Books 8.5.56.1381 or newer).")
LANGUAGE_NOTE = "Headings may be in English if this language is not installed on the Books server."


# Books gives every contact without a VAT number the total of all such contacts (demo, 2026-12-30):
# the report, and the one that counts each contact's own amounts.
_VAT_NUMBER_REPORTS = {"PL/vat-supplier-purchases": "PL/supplier-statistics",
                       "SL/vat-customer-sales": "SL/customer-sales-statistics"}


def _notes(doc: dict, report, shaped: dict, lang: str = "", sent: Optional[dict] = None) -> list:
    notes = []
    right = _VAT_NUMBER_REPORTS.get(doc.get("id"))
    if right and not report.empty and not (sent or {}).get("flags[5]"):      # Credit Notes Only counts right
        from .comparison_texts import say
        # Not in chat_notes: an Excel file must carry this warning too.
        notes.append(say(_order_status_language(report.lang), "cmp.supplier.no_vat_number", right=right))
    if not lang:
        notes.append(LABELS_NOTE)
    elif lang != "ENG":
        notes.append(LANGUAGE_NOTE)
    if report.empty:
        notes.append("The report ran and returned no table. That usually means a definition or "
                     "setting it depends on is missing, not that there is no data — this "
                     "entry's pitfalls say which.")
        notes.append("If reports that normally show data all come back empty, Books may be in "
                     "restricted use because its Enabler (database key) has expired or could "
                     "not be renewed "
                     "(https://www.excellent.ee/kasutajatugi/miks-programm-laeheb-piiratud-kasutusse/).")
        # Quoted here so the model does not spend a turn on books_describe_report to find out
        # why: books_find_report sends it straight to run_report (S1), so this is where it learns.
        for pitfall in (doc.get("pitfalls") or [])[:4]:
            notes.append("Pitfall: %s" % _first_sentence(pitfall, 240))
    elif shaped["row_count_total"] and report.width <= 2 and all(len(r) <= 2 for r in report.rows):
        notes.append("This looks like the report's own title block rather than data: a narrow "
                     "result with very few rows is what an unfilled report prints.")
    guidance = []
    if doc.get("id") == "PL/prepayment-history-p-l" and (report.empty or (
            report.width <= 2 and not report.header and not report.footer and not report.block_footers)):
        from .comparison_texts import say
        language = next((key for key, code in LANGUAGES.items() if code == lang), "en")
        guidance.append(say(language, "cmp.supplier.prepayment_unknown"))
    if report.layout == "order_status":
        from .comparison_texts import say
        guidance.append(say(_order_status_language(report.lang), "cmp.status.omitted"))
        if report.width < 16:           # several orders: no document columns
            guidance.append(say(_order_status_language(report.lang), "cmp.status.several"))
    elif report.layout == "ledger":
        guidance.append("Block code and Block name identify the contact. Payments and credit notes have rows "
                        "of their own, under their own numbers, right after their invoice. In History the "
                        "balance is a running one: only the last row before the next invoice counts, so do "
                        "not sum that column. Sum each currency separately.")
    elif report.block_footers and report.layout != "statement":
        guidance.append("Block code and Block name come from each block heading. For Activities, "
                        "Contacts, they give the customer code and name. The block_footers and "
                        "footer cover the whole report as printed.")
        if report.block_details_left_out:
            guidance.append("%d detail lines the report printed under the customers and activities "
                            "(contact card details, activity text) are not in these rows. Read a "
                            "customer's card with find_records on CUVc, an activity's text as the "
                            "line field Text of ActVc." % report.block_details_left_out)
    notes.extend(guidance)
    if "chat_notes" in shaped:
        shaped["chat_notes"].extend(guidance)
    if shaped["truncated"]:
        notes.append("Showing %d of %d rows; the totals cover all of them."
                     % (len(shaped["rows"]), shaped["row_count_total"]))
    return notes


# -- describing one ------------------------------------------------------------------------

def _first_sentence(text, limit: int = 160) -> str:
    text = " ".join(str(text or "").split())
    end = re.search(r"(?<=[.!?])\s", text)
    sentence = text[:end.start()] if end else text
    return sentence if len(sentence) <= limit else sentence[:limit - 1].rstrip() + "…"
