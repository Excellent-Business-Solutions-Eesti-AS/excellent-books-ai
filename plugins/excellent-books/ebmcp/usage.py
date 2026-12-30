"""Local, counts-only JSON lines for MCP tool usage."""

from collections import Counter, defaultdict
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import json
import logging
import math
import os
from pathlib import Path
import re
import threading
from urllib.parse import urlsplit

from . import audit, config

_HOSTED_FIELDS = ("actor", "server", "subject", "company", "books_reads", "books_seconds",
                  "records_read", "writes_applied")
FIELDS = ("at", "tool", "outcome", "seconds", "version", "build", "client", *_HOSTED_FIELDS)
_MAX_TEXT = 128
_HOST_LABEL = r"[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?"
_ORIGIN = re.compile(rf"https?://(?:{_HOST_LABEL}(?:\.{_HOST_LABEL})*\.?|\[[0-9a-fA-F:.]+\])"
                     r"(?::[0-9]{1,5})?")
# Kaupo 2026-11-19 (45f review N5): hosted usage lines are kept as long as the write trail.
RETENTION_DAYS = audit.RETENTION_DAYS
_lock = threading.Lock()
_writer: ThreadPoolExecutor | None = None
_writer_lock = threading.Lock()


def _background() -> ThreadPoolExecutor:
    global _writer
    with _writer_lock:
        if _writer is None:
            # One worker keeps the lines in order; its thread is joined at interpreter exit, so
            # a queued line is still written on a normal shutdown.
            _writer = ThreadPoolExecutor(max_workers=1, thread_name_prefix="ebmcp-usage")
        return _writer


def hosted_plan(state: str) -> None:
    """Count a hosted plan transition without including plan or connection details.

    The callers hold the plan store's lock (an expiry is found under it) or run on the event loop
    (the approve route, `state()` polled by a waiting apply_approved): the line is built here
    and written on a worker thread, never by the caller (opus review of 45f, N1)."""
    record_later("hosted_plan_" + state)


def record_later(tool: str, *, resolve_client: Callable[[], str | None] | None = None, **facts) -> None:
    """Build the line now and append it on the usage worker. Hosted tool calls run on the event
    loop, and the daily prune holds `_lock` across reads, rewrites, fsync and replace: a direct
    append would stall every answer behind it (Sol review 2026-11-20, A). An EBMCP_USAGE_LOG path
    is read now (no disk work); the data folder is found on the worker, because `config.data_dir`
    can create folders (Sol re-check 2026-11-20, SHOULD 4). Never raises."""
    try:
        named = os.environ.get("EBMCP_USAGE_LOG")
        entry = _entry(tool, facts)
        _background().submit(_write_found, named, entry, resolve_client)
    except Exception:
        pass


def _write_found(named, entry: dict, resolve_client: Callable[[], str | None] | None) -> None:
    """On the worker: stamp the line now, so the log's times follow its order (one worker keeps
    the submission order; a caller paused after stamping could put a newer time ahead of an older
    one, Sol re-check of abed9f9, NIT). The time is the write time, normally the same second."""
    if resolve_client is not None:
        try:
            if (label := resolve_client()) is not None:
                entry["client"] = label
        except Exception:
            pass  # Keep the original label if the OAuth store is unavailable.
    try:
        _write(Path(named) if named else _folder_path(), _encode(entry))
    except Exception:
        pass


def flush(timeout: float | None = None) -> bool:
    """Wait until every queued usage line is written (tests, and the hosted shutdown, which gives
    it what is left of the drain window). False when `timeout` seconds pass first."""
    try:
        _background().submit(lambda: None).result(timeout)
    except TimeoutError:
        return False
    return True


def _short_scalar(value) -> bool:
    if type(value) is str:
        return len(value) <= _MAX_TEXT
    if type(value) is int:
        return value.bit_length() <= 64
    if type(value) is float:
        return math.isfinite(value)
    return type(value) is bool


# What a call was about, never what a person typed (Kaupo, 2026-12-01: where users get stuck): a
# catalogue report id, a register code, or the public help page product_help found first.
# A report id (module part may hold digits: AT2/...), a register code, or a public page; a page may
# carry a video id (?v=...) and no other query text (Astra review 2026-12-02).
_SUBJECT = re.compile(r"[A-Za-z][A-Za-z0-9]{0,15}/[a-z0-9][a-z0-9-]{0,80}"
                      r"|[A-Z][A-Za-z0-9_]{0,40}(?:Vc|Block)"
                      r"|https://[A-Za-z0-9.-]+(?:/[A-Za-z0-9._~%/+-]*)?(?:\?v=[A-Za-z0-9_-]{1,32})?")


def valid_subject(value) -> bool:
    return isinstance(value, str) and len(value) <= _MAX_TEXT and bool(_SUBJECT.fullmatch(value))


def valid_company(value) -> bool:
    """Only an already resolved Books code, without trimming or changing it."""
    try:
        return type(value) is str and config._company_code(value) == value
    except config.ConfigError:
        return False


def valid_server_origin(value) -> bool:
    """Check the shape of an already checked Books origin, without resolving its host."""
    if not isinstance(value, str) or len(value) > _MAX_TEXT or not _ORIGIN.fullmatch(value):
        return False
    try:
        urlsplit(value).port  # Also checks a bracketed IP and the port range.
    except ValueError:
        return False
    return True


def _path() -> Path:
    """Use the explicit log path or data folder, with the container log beside its OAuth DB."""
    named = os.environ.get("EBMCP_USAGE_LOG")
    if named:
        return Path(named)
    return _folder_path()


def _folder_path() -> Path:
    folder = config.data_dir()
    return (audit._oauth_log_dir(folder) or folder) / "usage.log"


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _entry(tool: str, facts: dict) -> dict:
    """Every field but the time, which `_encode` adds."""
    facts = dict(facts, tool=tool)
    facts.pop("at", None)
    if config.mode() != "hosted":
        for field in _HOSTED_FIELDS:
            facts.pop(field, None)
    if "server" in facts and not valid_server_origin(facts["server"]):
        del facts["server"]
    if "subject" in facts and not valid_subject(facts["subject"]):
        del facts["subject"]
    if "company" in facts and not valid_company(facts["company"]):
        del facts["company"]
    if tool != "apply_approved":
        facts.pop("writes_applied", None)
    for field in ("books_reads", "books_seconds", "records_read", "writes_applied"):
        value = facts.get(field)
        if not (type(value) is int or field == "books_seconds" and type(value) is float) or value < 0:
            facts.pop(field, None)
    entry = {field: facts[field] for field in FIELDS if _short_scalar(facts.get(field))}
    if (tool in ("show_documents", "download_file", "run_report", "find_records", "file_download")
            and config.mode() == "hosted"):
        for field in ("file_count", "file_kb"):
            if type(facts.get(field)) is int and facts[field] >= 0:
                entry[field] = facts[field]
    if tool == "apply_approved":
        entry.update(audit.attachment_fields(tool, facts))
        register = facts.get("register")
        if isinstance(register, str) and re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{0,40}", register):
            entry["register"] = register
    return entry


def _encode(entry: dict) -> bytes:
    at = _now().isoformat(timespec="seconds").replace("+00:00", "Z")
    return (json.dumps({"at": at, **entry}) + "\n").encode("utf-8")


def _line(tool: str, facts: dict) -> bytes:
    return _encode(_entry(tool, facts))


def _write(path: Path, line: bytes) -> None:
    try:
        with _lock:
            path.parent.mkdir(parents=True, exist_ok=True)
            audit._rotate(path, len(line))
            with path.open("ab") as handle:
                handle.write(line)
    except Exception:
        pass


def record(tool: str, **facts) -> None:
    """Append one event. A usage log failure never affects a tool result."""
    try:
        _write(_path(), _line(tool, facts))
    except Exception:
        pass


DAILY_COUNTS = ("calls", "ok_calls", "books_reads", "books_seconds", "records_read", "writes_applied")


def valid_count(field, value):
    return (type(value) is int and 0 <= value < 2**64
            or field == "books_seconds" and type(value) is float and 0 <= value < math.inf)


def _daily_totals(path, first_open_day, finished):
    totals = defaultdict(Counter)
    for candidate in audit.log_paths(path):
        try:
            source = candidate.open("rb")
        except FileNotFoundError:
            continue
        with source:
            for line in source:
                try:
                    row = json.loads(line)
                    at = datetime.fromisoformat(row["at"])
                    if at.tzinfo is None:
                        continue
                    day = at.astimezone(timezone.utc).date().isoformat()
                    if day >= first_open_day or day in finished:
                        continue
                    server, company = row["server"], row.get("company")
                    if not valid_server_origin(server) or (company is not None and not valid_company(company)):
                        continue
                    tool = row["tool"]
                    if not isinstance(tool, str) or not tool or tool.startswith("hosted_plan_"):
                        continue
                    counts = {field: row.get(field, 0) for field in DAILY_COUNTS[2:]}
                    if not all(valid_count(k, v) for k, v in counts.items()):
                        continue
                    counts.update(calls=1, ok_calls=int(row.get("outcome") == "ok"))
                    totals[day, server, company].update(counts)
                except (ValueError, KeyError, TypeError, OverflowError, RecursionError):
                    continue
    return totals


def _save_daily(path: Path, now: datetime) -> None:
    daily = path.with_name("usage-daily.jsonl")
    try:
        previous = daily.read_bytes()
    except FileNotFoundError:
        previous = b""
    finished = {json.loads(line)["date"] for line in previous.splitlines()}
    # Leave an hour for late usage lines before closing a UTC day permanently.
    first_open_day = (now.astimezone(timezone.utc) - timedelta(hours=1)).date()
    totals = _daily_totals(path, first_open_day.isoformat(), finished)
    if not totals:
        return

    # Publish all companies together. A partial append could mark an incomplete day finished.
    temporary = daily.with_suffix(".jsonl.tmp")
    temporary.unlink(missing_ok=True)
    try:
        with os.fdopen(os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb") as out:
            out.write(previous)
            if previous and not previous.endswith(b"\n"):
                out.write(b"\n")
            for day, server, company in sorted(totals, key=lambda k: (k[0], k[1], k[2] or "")):
                counts = totals[day, server, company]
                row = dict(date=day, server=server, company=company, **counts)
                out.write((json.dumps(row, allow_nan=False) + "\n").encode())
            out.flush()
            os.fsync(out.fileno())
        temporary.replace(daily)
        audit._fsync_dir(daily.parent)
    finally:
        temporary.unlink(missing_ok=True)


def prune(now: datetime) -> int:
    """Remove hosted usage lines older than RETENTION_DAYS, backups included (hosted.py runs it at
    start and daily). Local and plugin mode leave the customer's own usage log alone."""
    try:
        if config.mode() == "hosted":
            cutoff = now - timedelta(days=RETENTION_DAYS)
            with _lock:
                path = _path()
                try:
                    _save_daily(path, now)
                except Exception as exc:
                    logging.getLogger(__name__).warning(
                        "Daily usage totals failed (%s). Usage cleanup skipped.", type(exc).__name__)
                    return 0
                return audit.prune_files(path, cutoff)
    except (OSError, config.ConfigError):
        pass
    return 0
