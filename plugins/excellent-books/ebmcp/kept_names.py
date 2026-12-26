"""Item codes and names for the next search.

Compressed pages stay in memory for ten minutes per sign-in and company.
"""
from __future__ import annotations

import time
import zlib
from threading import Lock
from weakref import WeakSet

SECONDS = 600
MAX_BYTES = 48 * 1024 * 1024    # all sessions together. 275,000 names take about 5 MB
_all: WeakSet[KeptNames] = WeakSet()
_lock = Lock()


def _now() -> float:
    return time.monotonic()


class KeptNames:
    def __init__(self):
        self.pages: dict[tuple[str, str], tuple[float, bytes]] = {}     # (register, range) -> (read at, body)
        with _lock:
            _all.add(self)

    def get(self, register: str, span: str) -> tuple[float, bytes] | None:
        with _lock:
            page = self.pages.get((register, span))
        return (page[0], zlib.decompress(page[1])) if page and _now() - page[0] < SECONDS else None

    def has(self, register: str) -> bool:
        with _lock:
            return any(kept == register for kept, _ in self.pages)

    def put(self, register: str, span: str, body: bytes) -> None:
        if register != "INVc":
            return
        packed = zlib.compress(body, 1)
        expire()
        with _lock:
            self.pages[register, span] = (_now(), packed)
            total = _total()
            for _, key, owner in sorted(((page[0], key, owner) for owner in _all for key, page in owner.pages.items()),
                                        key=lambda entry: entry[0]) if total > MAX_BYTES else ():
                if total <= MAX_BYTES:
                    break
                total -= len(owner.pages.pop(key)[1])

    def clear(self) -> None:
        """After a write, and when the sign-in ends."""
        with _lock:
            self.pages.clear()


def _total() -> int:
    return sum(len(page[1]) for owner in _all for page in owner.pages.values())


def total() -> int:
    with _lock:
        return _total()


def expire() -> None:
    old = _now() - SECONDS
    with _lock:
        for owner in _all:
            for key in [key for key, page in owner.pages.items() if page[0] <= old]:
                del owner.pages[key]
