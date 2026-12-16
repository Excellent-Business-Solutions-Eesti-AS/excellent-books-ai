"""Persist hosted Books connections alongside their OAuth grants."""
from __future__ import annotations

import base64
import json
import logging
import re
import secrets
import sqlite3
import time
from dataclasses import asdict, dataclass, field, replace

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from . import auth


TOKEN_KEY_ENV = "EBMCP_HOSTED_TOKEN_KEY"
UNUSED_SECONDS = 30 * 86400
TOUCH_SECONDS = 3600
_KEY_ERROR = "Hosted mode needs EBMCP_HOSTED_TOKEN_KEY: 32 random bytes, base64url."
_KEY_MISMATCH = ("EBMCP_HOSTED_TOKEN_KEY cannot open the hosted OAuth database. Put back the key it was "
                 "made with, or move the database file aside to start empty (everyone signs in again).")
_CANARY = b"hosted-token-key-canary"
_LOGGER = logging.getLogger(__name__)


class BadKey(ValueError):
    pass


def read_key(env) -> bytes:
    value = env.get(TOKEN_KEY_ENV)
    value = value.strip() if isinstance(value, str) else ""
    # A 32-byte value encodes to 43 base64url characters and one padding character.
    if not re.fullmatch(r"[A-Za-z0-9_-]{43}=?", value):
        raise BadKey(_KEY_ERROR)
    return base64.urlsafe_b64decode(value[:43] + "=")


@dataclass(frozen=True)
class Saved:
    grant_id: str
    origin: str
    companies: tuple[tuple[str, str], ...]
    gdpr: bool
    writes: bool
    client: str
    key: str
    refresh_token: str = field(repr=False)
    signed_in_at: int
    last_used: int
    approve_in_chat: bool = False
    language: str = "en"
    gdpr_hash: str = ""
    hr: bool = False
    hr_hash: str = ""
    writes_suspended: bool = False


class HostedOAuthStore(auth.OAuthStore):
    def __init__(self, db_path: str, key: bytes, clock=time.time):
        if len(key) != 32:
            raise BadKey(_KEY_ERROR)
        self._cipher = AESGCM(key)
        self._clock = clock
        self.on_purge = None
        super().__init__(db_path)

    def _init_db(self) -> None:
        # The base initializer calls our _prune, so the connections table must exist first.
        with self._conn() as c:
            c.execute("BEGIN IMMEDIATE")
            c.execute("""
                CREATE TABLE IF NOT EXISTS connections(
                    grant_id TEXT PRIMARY KEY, nonce BLOB NOT NULL,
                    sealed BLOB NOT NULL, last_used INTEGER NOT NULL)
            """)
            c.execute("""
                CREATE TABLE IF NOT EXISTS token_key_canary(
                    id INTEGER PRIMARY KEY, nonce BLOB NOT NULL, sealed BLOB NOT NULL)
            """)
            self._check_key(c)
        super()._init_db()

    def _check_key(self, c: sqlite3.Connection) -> None:
        row = c.execute("SELECT nonce, sealed FROM token_key_canary WHERE id = 1").fetchone()
        if row is not None:
            if self._unseal(row, _CANARY) != _CANARY:
                raise BadKey(_KEY_MISMATCH)
            return

        # On upgrade, verify the key against existing data before recording it as correct.
        # This read never goes through the code that deletes unreadable connection rows.
        if c.execute("SELECT 1 FROM connections LIMIT 1").fetchone() and not any(
            self._unseal(row, row["grant_id"].encode("utf-8")) is not None
            for row in c.execute("SELECT grant_id, nonce, sealed FROM connections")
        ):
            raise BadKey(_KEY_MISMATCH)
        nonce = secrets.token_bytes(12)
        sealed = self._cipher.encrypt(nonce, _CANARY, _CANARY)
        c.execute("INSERT INTO token_key_canary VALUES (1, ?, ?)", (nonce, sealed))

    def _unseal(self, row: sqlite3.Row, purpose: bytes) -> bytes | None:
        try:
            return self._cipher.decrypt(row["nonce"], row["sealed"], purpose)
        except (InvalidTag, TypeError, ValueError):
            return None

    def _write_connection(self, c: sqlite3.Connection, saved: Saved) -> None:
        payload = asdict(saved)
        del payload["grant_id"], payload["last_used"]
        if not saved.writes_suspended:
            del payload["writes_suspended"]
        nonce = secrets.token_bytes(12)
        sealed = self._cipher.encrypt(nonce, json.dumps(payload).encode("utf-8"),
                                      saved.grant_id.encode("utf-8"))
        c.execute("INSERT OR REPLACE INTO connections(grant_id, nonce, sealed, last_used) "
                  "VALUES (?, ?, ?, ?)", (saved.grant_id, nonce, sealed, saved.last_used))

    def save_connection(self, saved: Saved) -> None:
        with self._conn(write=True) as c:
            self._write_connection(c, saved)

    def _read_connection(self, c: sqlite3.Connection, grant_id: str) -> Saved | None:
        row = c.execute("SELECT nonce, sealed, last_used FROM connections WHERE grant_id = ?",
                        (grant_id,)).fetchone()
        if row is None:
            return None
        plaintext = self._unseal(row, grant_id.encode("utf-8"))
        if plaintext is None:
            self._delete_grant(c, grant_id)
            return None
        payload = json.loads(plaintext)
        payload["companies"] = tuple((str(code), name) for code, name in payload["companies"])
        return Saved(grant_id=grant_id, last_used=row["last_used"], **payload)

    def load_connection(self, grant_id: str) -> Saved | None:
        # A failed authentication deletes the grant in the same transaction as the read.
        with self._conn(write=True) as c:
            return self._read_connection(c, grant_id)

    def rotate_refresh(self, grant_id: str, refresh_token: str) -> bool:
        with self._conn(write=True) as c:
            saved = self._read_connection(c, grant_id)
            if saved is None:
                return False
            self._write_connection(c, replace(saved, refresh_token=refresh_token))
            return True

    def suspend_writes(self, grant_id: str) -> None:
        try:
            with self._conn(write=True) as c:
                saved = self._read_connection(c, grant_id)
                if saved is not None and not saved.writes_suspended:
                    self._write_connection(c, replace(saved, writes_suspended=True))
        except sqlite3.Error:
            _LOGGER.error("Could not persist the hosted write suspension.")

    def touch(self, grant_id: str, now: int) -> int | None:
        with self._conn(write=True) as c:
            updated = c.execute("UPDATE connections SET last_used = ? "
                                "WHERE grant_id = ? AND last_used <= ?",
                                (now, grant_id, now - TOUCH_SECONDS))
            if updated.rowcount:
                # An active connection can still renew its AI credential after access-token
                # pruning, even if the AI app has yet to exchange this refresh token.
                c.execute("UPDATE refresh_tokens SET rt_json = json_set(rt_json, '$.expires_at', ?) "
                          "WHERE json_extract(rt_json, '$.grant_id') = ? "
                          "AND json_extract(rt_json, '$.expires_at') < ?",
                          (now + UNUSED_SECONDS, grant_id, now + UNUSED_SECONDS))
                return now
            row = c.execute("SELECT last_used FROM connections WHERE grant_id = ?",
                            (grant_id,)).fetchone()
            return row["last_used"] if row is not None else None

    def connection_count(self) -> int:
        with self._conn() as c:
            return c.execute("SELECT COUNT(*) FROM connections").fetchone()[0]

    def existing_connections(self, grants: list[str]) -> set[str]:
        with self._conn() as c:
            return {row[0] for row in c.execute(
                "SELECT grant_id FROM connections WHERE grant_id IN (SELECT value FROM json_each(?))",
                (json.dumps(grants),))}

    @staticmethod
    def _delete_grants(c: sqlite3.Connection, match: str, value: str | int) -> None:
        for table, payload in auth._GRANT_ROWS:
            c.execute(f"DELETE FROM {table} WHERE json_extract({payload}, '$.grant_id') {match}",
                      (value,))
        c.execute(f"DELETE FROM connections WHERE grant_id {match}", (value,))

    def _delete_grant(self, c: sqlite3.Connection, grant_id: str) -> None:
        self._delete_grants(c, "= ?", grant_id)

    def delete_grant(self, grant_id: str) -> None:
        with self._conn(write=True) as c:
            self._delete_grant(c, grant_id)

    def drop_all_grants(self) -> None:
        with self._conn(write=True) as c:
            super()._drop_grant_rows(c)
            c.execute("DELETE FROM connections")

    def purge_expired(self) -> None:
        super().purge_expired()
        # Release SQLite before ending keepers, since a keeper can be saving a rotation.
        if self.on_purge is not None:
            self.on_purge()

    def _prune(self, c: sqlite3.Connection) -> None:
        now = int(self._clock())
        cutoff = now - UNUSED_SECONDS
        expired = "SELECT grant_id FROM connections WHERE last_used <= ?"
        if c.execute(f"{expired} LIMIT 1", (cutoff,)).fetchone() is not None:
            self._delete_grants(c, f"IN ({expired})", cutoff)
        super()._prune(c, now)
        grants = " UNION ALL ".join(
            f"SELECT json_extract({payload}, '$.grant_id') AS id FROM {table}"
            for table, payload in auth._GRANT_ROWS)
        # Publishing first saves the sealed row. Give the sign-in one code lifetime to issue it.
        c.execute(f"DELETE FROM connections WHERE last_used <= ? "
                  f"AND grant_id NOT IN (SELECT id FROM ({grants}) WHERE id IS NOT NULL)",
                  (now - auth._PENDING_TTL,))
