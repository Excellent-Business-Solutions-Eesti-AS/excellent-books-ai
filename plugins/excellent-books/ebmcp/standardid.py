"""Use StandardID authorization codes and keep a hosted Books bearer current."""
from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from http.client import HTTPException
from threading import Lock
from urllib.parse import urlencode

from . import erp


AUTH_URL = "https://standard-id.hansaworld.com/oauth-authorize"
TOKEN_URL = "https://standard-id.hansaworld.com/oauth-token"
CALLBACK_PATH = "/auth/standardid/callback"
_SIGN_IN_AGAIN = "Sign in to Excellent Books again."
_REFRESH_EARLY = 60
_MAX_RECHECK_SECONDS = 3600


@dataclass(frozen=True)
class Client:
    client_id: str
    client_secret: str = field(repr=False)
    redirect_uri: str
    auth_url: str = AUTH_URL
    token_url: str = TOKEN_URL


def client_from_env(env, issuer: str) -> Client:
    dev = (env.get("EBMCP_HOSTED_DEV") or "").strip().lower() == "yes"
    return Client(
        client_id=(env.get("STANDARDID_CLIENT_ID") or "").strip(),
        client_secret=(env.get("STANDARDID_CLIENT_SECRET") or "").strip(),
        redirect_uri=issuer.rstrip("/") + CALLBACK_PATH,
        auth_url=(env.get("STANDARDID_AUTH_URL") or AUTH_URL) if dev else AUTH_URL,
        token_url=(env.get("STANDARDID_TOKEN_URL") or TOKEN_URL) if dev else TOKEN_URL,
    )


def authorize_url(client: Client, state: str) -> str:
    query = urlencode({
        "client_id": client.client_id,
        "redirect_uri": client.redirect_uri,
        "response_type": "code",
        "state": state,
        "access_type": "offline",
    })
    return f"{client.auth_url}?{query}"


@dataclass
class Tokens:
    access_token: str = field(repr=False)
    refresh_token: str = field(repr=False)
    expires_in: int


class Refused(Exception):
    def __init__(self):
        super().__init__("MyStandard refused the sign-in.")


class _NoRedirects(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


_OPENER = urllib.request.build_opener(_NoRedirects())


def _send(url: str, form: dict, timeout: float = 15.0) -> tuple[int, bytes]:
    request = urllib.request.Request(
        url, data=urlencode(form).encode("ascii"), method="POST",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    try:
        response = _OPENER.open(request, timeout=timeout)
    except urllib.error.HTTPError as exc:
        response = exc
    with response:
        return response.code, response.read(65536)


def _request_tokens(client: Client, **grant: str) -> Tokens:
    form = dict(grant, client_id=client.client_id, client_secret=client.client_secret)
    try:
        status, body = _send(client.token_url, form)
    except (OSError, HTTPException, ValueError):
        status, body = 0, b""

    payload = None
    if status == 200 or 400 <= status < 500:
        try:
            payload = json.loads(body)
        except (ValueError, RecursionError):
            pass
    if isinstance(payload, dict) and payload.get("error") == "invalid_grant":
        raise Refused()
    if status == 200 and isinstance(payload, dict) and "error" not in payload:
        access_token = payload.get("access_token")
        refresh_token = payload.get("refresh_token", grant.get("refresh_token"))
        if (isinstance(access_token, str) and access_token
                and isinstance(refresh_token, str) and refresh_token):
            expires_in = payload.get("expires_in")
            if isinstance(expires_in, str) and expires_in.isdecimal():
                try:
                    expires_in = int(expires_in)
                except ValueError:  # The string can exceed Python's integer conversion limit.
                    expires_in = 0
            return Tokens(access_token, refresh_token,
                          expires_in if type(expires_in) is int else 0)

    # Raise outside the handlers so transport or JSON errors do not survive in the context.
    raise erp.MyStandardUnavailable()


def exchange(client: Client, code: str) -> Tokens:
    return _request_tokens(client, grant_type="authorization_code", code=code,
                           redirect_uri=client.redirect_uri)


def refresh(client: Client, refresh_token: str) -> Tokens:
    return _request_tokens(client, grant_type="refresh_token", refresh_token=refresh_token)


class TokenKeeper:
    def __init__(self, client, key: str, refresh_token: str, *,
                 access_token: str | None = None, expires_in: int = 0,
                 on_rotate=lambda token: None, clock=time.monotonic):
        self.key = key
        self.dead = False
        self.evicted = False
        self._client = client
        self._tokens = Tokens(access_token or "", refresh_token, expires_in)
        self._on_rotate = on_rotate
        self._rotation_pending = False
        self._clock = clock
        self._refresh_at = clock() + min(expires_in, _MAX_RECHECK_SECONDS) - _REFRESH_EARLY
        self._lock = Lock()

    @property
    def refresh_token(self) -> str:
        return self._tokens.refresh_token

    def _save_rotation(self) -> None:
        if self._rotation_pending:
            self._on_rotate(self._tokens.refresh_token)
            self._rotation_pending = False

    def retry_pending_rotation(self) -> None:
        if self._rotation_pending:
            with self._lock:
                self._save_rotation()

    def refresh_expired(self) -> None:
        """Recheck MyStandard access before reusing a Books cookie after the deadline."""
        if self._clock() >= self._refresh_at + _REFRESH_EARLY:
            self.bearer()
        else:
            self.retry_pending_rotation()

    def bearer(self, *, not_this: str | None = None) -> str:
        observed = self._tokens
        with self._lock:
            if self.dead:
                raise erp.SignInAgain(_SIGN_IN_AGAIN)
            self._save_rotation()
            current = self._tokens
            if current.access_token and current.access_token != not_this and (
                current is not observed or self._clock() < self._refresh_at
            ):
                return current.access_token

            try:
                updated = refresh(self._client, current.refresh_token)
            except Refused:
                self.dead = True
            else:
                self._refresh_at = (self._clock() + min(updated.expires_in, _MAX_RECHECK_SECONDS)
                                    - _REFRESH_EARLY)
                self._tokens = updated
                if updated.refresh_token != current.refresh_token:
                    self._rotation_pending = True
                    self._save_rotation()
                return updated.access_token
            raise erp.SignInAgain(_SIGN_IN_AGAIN)

    def end(self, *, evict: bool = False) -> None:
        with self._lock:
            if evict and not self.dead:
                self._save_rotation()
                self.evicted = True
            self.dead = True
            self._tokens = Tokens("", "", 0)
            self._rotation_pending = False
