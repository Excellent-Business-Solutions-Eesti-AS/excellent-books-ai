"""Store consent dates and text hashes by kind, Books server and login."""

from contextlib import contextmanager
from dataclasses import dataclass, field, replace
from datetime import date
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import secrets
import tempfile

from . import config, control, page_texts, privacy


@dataclass(frozen=True)
class ConsentKey:
    id: str
    legacy_ids: tuple[str, ...] = field(default=(), compare=False)


def key(cfg: config.Config) -> ConsentKey:
    """A shared decision with the former company keys available for upgrade and withdrawal."""
    legacy = [config.connection_id(cfg)]
    if len(cfg.companies) > 1:
        for number in sorted(company.number for company in cfg.companies):
            single = replace(cfg.for_company(number), companies=())
            legacy.append(config.connection_id(single))
    return ConsentKey(config.consent_id(cfg), tuple(legacy))


def hr_text(copy):
    """The exact wording the HR window shows."""
    points = " ".join("%d. %s: %s" % (n, copy["consent_hr_%d_head" % n],
                                      copy["consent_hr_%d_body" % n]) for n in range(1, 5))
    return copy["consent_hr_intro"] + " " + points


def _digest(text: str) -> str:
    return sha256(text.encode("utf-8")).hexdigest()


PLUGIN_LANGUAGES = ("en", "et")


def plugin_gdpr_texts() -> dict:
    """The selected app's GDPR text in each Connect page language."""
    return {language: privacy.gdpr_text("plugin", language) for language in PLUGIN_LANGUAGES}


def plugin_text_language(digest) -> str | None:
    """The settings-page language whose plugin GDPR text has this hash, else None: a yes records
    exactly the wording that page drew."""
    if not isinstance(digest, str):
        return None
    for language, text in plugin_gdpr_texts().items():
        if secrets.compare_digest(_digest(text), digest):
            return language
    return None


def current_hashes(kind: str) -> frozenset[str]:
    """Current wording hashes for the selected app's consent records."""
    if kind == "gdpr":
        return frozenset(_digest(text) for text in plugin_gdpr_texts().values())
    if kind == "hr":
        return frozenset([_digest(privacy.HR_CONSENT_TEXT),
                          *(_digest(hr_text(copy)) for copy in page_texts.TEXTS.values())])
    return frozenset()


def page_digest(copy) -> str:
    """The hash of the wording shown on the HR consent form."""
    return _digest(hr_text(copy))


def hosted_hashes(language: str) -> tuple[str, str]:
    """Hash the GDPR and HR wording shown at hosted sign-in."""
    return (_digest(privacy.hosted_gdpr_text(language)),
            page_digest(page_texts.hosted_copy(language)))


def page_language(digest: str) -> str | None:
    """The language of the current HR consent text with this hash, if any."""
    if not isinstance(digest, str):
        return None
    for language, copy in page_texts.TEXTS.items():
        if secrets.compare_digest(page_digest(copy), digest):
            return language
    return None


def _store() -> Path:
    return config.data_dir() / "consent-plugin.json"


def _read(path: Path) -> dict:
    try:
        data = json.loads(path.read_bytes())
    except (FileNotFoundError, ValueError, RecursionError):
        return {}
    return data if isinstance(data, dict) else {}


def _entries(data: dict, kind: str) -> dict:
    entries = data.get(kind)
    return entries if isinstance(entries, dict) else {}


def _accepted(entry) -> bool:
    """A well-formed acceptance that has not been withdrawn."""
    if not isinstance(entry, dict) or "withdrawn" in entry:
        return False
    day, digest = entry.get("date"), entry.get("sha256")
    if not isinstance(day, str) or not isinstance(digest, str):
        return False
    try:
        return date.fromisoformat(day).isoformat() == day and bool(re.fullmatch("[0-9a-f]{64}", digest))
    except ValueError:
        return False


def _row_status(kind: str, entry) -> str:
    if not _accepted(entry):
        return "off"
    return "given" if entry["sha256"] in current_hashes(kind) else "stale"


def _legacy_id(entries: dict, kind: str, decision: ConsentKey) -> str | None:
    def priority(old_id):
        row = entries[old_id]
        day = (row.get("withdrawn") or row.get("date")) if isinstance(row, dict) else None
        return (day if isinstance(day, str) else "",
                ("given", "stale", "off").index(_row_status(kind, row)))

    # Separate companies could have separate decisions. Use the most recent, with a withdrawal
    # or stale wording winning a same-day tie with a current acceptance.
    return max((old_id for old_id in decision.legacy_ids if old_id in entries),
               key=priority, default=None)


def _known_legacy_ids(entries: dict, decision: ConsentKey) -> list[str]:
    # A migrated company may have been removed from settings by the time consent is withdrawn.
    row = entries.get(decision.id)
    stored = row.get("legacy_ids") if isinstance(row, dict) else None
    keys = (*decision.legacy_ids, *(stored if isinstance(stored, list) else ()))
    return list(dict.fromkeys(key for key in keys
                              if isinstance(key, str) and key != decision.id and key in entries))


def _status(data, kind: str, decision: ConsentKey) -> tuple[str, str | None]:
    if not isinstance(data, dict):
        return "off", None
    entries = data.get(kind, {})
    if not isinstance(entries, dict):
        return "off", None
    if decision.id in entries:
        return _row_status(kind, entries[decision.id]), None
    old_id = _legacy_id(entries, kind, decision)
    if old_id is not None:
        return _row_status(kind, entries[old_id]), old_id
    # A damaged store may have held a withdrawal, so it never counts as a first consent.
    return ("off" if data.get("lost") else "none"), None


def status(kind: str, decision: ConsentKey | str) -> str:
    """Read the decision as none, off, stale or given. Copy a legacy decision when writable."""
    decision = decision if isinstance(decision, ConsentKey) else ConsentKey(decision)
    try:
        path = _store()
        state, old_id = _status(json.loads(path.read_bytes()), kind, decision)
    except FileNotFoundError:
        return "none"
    except (OSError, ValueError, RecursionError):
        return "off"
    if old_id is not None:
        try:
            with _locked_store(path):
                # A concurrent decision may have won since the first read.
                data = json.loads(path.read_bytes())
                state, old_id = _status(data, kind, decision)
                if old_id is not None:
                    entries = data[kind]
                    row = entries[old_id]
                    entries[decision.id] = (dict(row, legacy_ids=_known_legacy_ids(entries, decision))
                                            if isinstance(row, dict) else row)
                    _save(path, data)
        except FileNotFoundError:
            return "none"
        except (ValueError, RecursionError):
            return "off"
        except OSError:
            pass  # An existing decision still applies in a read-only folder.
    return state


def given(kind: str, decision: ConsentKey | str) -> bool:
    return status(kind, decision) == "given"


def stale(kind: str, decision: ConsentKey | str) -> bool:
    return status(kind, decision) == "stale"


def _save(path: Path, data: dict) -> None:
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="wb", dir=path.parent, prefix=".consent-",
                                         delete=False) as stream:
            temporary = Path(stream.name)
            stream.write((json.dumps(data, sort_keys=True) + "\n").encode("utf-8"))
            stream.flush()
            os.fsync(stream.fileno())
        control._replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def _evidence(row: dict) -> dict:
    """Only dates and the text hash are kept as history, whatever an old file held."""
    return {key: row[key] for key in ("date", "sha256", "withdrawn") if isinstance(row.get(key), str)}


def _damaged(raw: bytes) -> bool:
    try:
        return not isinstance(json.loads(raw), dict)
    except (ValueError, RecursionError):
        return True


@contextmanager
def _locked_store(path: Path):
    # The per-user folder can be shared by multiple connector processes.
    with path.with_suffix(".lock").open("a+b") as lock:
        if os.fstat(lock.fileno()).st_size == 0:
            lock.write(b"\0")
            lock.flush()
        control._take_lock(lock)
        try:
            yield
        finally:
            control._release_lock(lock)


def _update(kind: str, decision: ConsentKey | str, entry: dict | None) -> bool:
    """True when this call wrote the store."""
    decision = decision if isinstance(decision, ConsentKey) else ConsentKey(decision)
    path = _store()
    if entry is None and not path.exists():
        return False
    # The folder may not exist yet (a fresh install; found by a real Edge click, 2026-11-18).
    path.parent.mkdir(parents=True, exist_ok=True)
    with _locked_store(path):
        data = _read(path)
        if not data and entry is not None and path.exists():
            raw = path.read_bytes()
            if _damaged(raw):
                # A click replaces a store nobody can read. Keep the bytes aside and mark the
                # new store, so an unknown decision never counts as "never decided".
                aside = path.with_name("%s.corrupt-%s-%s" % (
                    path.name, date.today().isoformat(), secrets.token_hex(4)))
                aside.write_bytes(raw)
                data = {"lost": date.today().isoformat()}
        entries = _entries(data, kind)
        old_id = decision.id if decision.id in entries else _legacy_id(entries, kind, decision)
        old = entries.get(old_id)
        legacy_ids = _known_legacy_ids(entries, decision)
        if entry is None:
            # Date the shared and legacy withdrawals in one write, retaining acceptance evidence.
            accepted = [k for k in (decision.id, *legacy_ids) if _accepted(entries.get(k))]
            if not accepted:
                return False
            today = date.today().isoformat()
            for k in accepted:
                entries[k] = dict(entries[k], withdrawn=today)
            if decision.id not in entries:
                entries[decision.id] = entries[old_id]
        else:
            if _row_status(kind, old) == "given":
                if old_id == decision.id:
                    return False
                entry = old
            elif isinstance(old, dict):
                history = old.get("history") if isinstance(old.get("history"), list) else []
                rows = [_evidence(row) for row in history + [old] if isinstance(row, dict)]
                entry = dict(entry, history=[row for row in rows if row])
            entries[decision.id] = entry
        if legacy_ids and isinstance(entries[decision.id], dict):
            entries[decision.id] = dict(entries[decision.id], legacy_ids=legacy_ids)
        data[kind] = entries
        _save(path, data)
        return True


def record(kind: str, decision: ConsentKey | str, text: str) -> None:
    """Keep the first acceptance while its wording remains current and consent is active."""
    entry = {"date": date.today().isoformat(), "sha256": _digest(text)}
    _update(kind, decision, entry)


def withdraw(kind: str, decision: ConsentKey | str) -> bool:
    """True when an acceptance was withdrawn (written); False when there was none to withdraw.
    Raises when the store cannot be read or written."""
    return _update(kind, decision, None)


def snapshot(kind: str, decision: ConsentKey | str):
    """The entry record() would change, as it is, for restore()."""
    decision_id = decision.id if isinstance(decision, ConsentKey) else decision
    entry = _entries(_read(_store()), kind).get(decision_id)
    return json.loads(json.dumps(entry)) if entry is not None else None


def restore(kind: str, decision: ConsentKey | str, previous) -> None:
    """Put back the entry snapshot() returned, after a record() whose purpose failed (the plugin's
    Save could not write its settings): the record is left as it was, never turned into a
    withdrawal (Kaia's review of PR #4). Raises when the store cannot be read or written."""
    decision_id = decision.id if isinstance(decision, ConsentKey) else decision
    path = _store()
    if previous is None and not path.exists():
        return
    with _locked_store(path):
        data = _read(path)
        entries = _entries(data, kind)
        if previous is None:
            entries.pop(decision_id, None)
        else:
            entries[decision_id] = previous
        data[kind] = entries
        _save(path, data)
