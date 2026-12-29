"""Books file attachments, upload XML, list read-back and shared memory limit."""

import base64
from dataclasses import dataclass, field
import hashlib
import json
from os.path import splitext
import re
from threading import Lock
from typing import Literal
from urllib.parse import quote, urlencode
from xml.etree import ElementTree
from xml.sax.saxutils import escape, unescape


# Books can answer OK without storing a file outside its doupload register list.
UPLOAD_REGISTERS = frozenset({
    "IVVc", "VIVc", "QTVc", "ORVc", "SHVc", "RetVc", "ActVc", "CUVc", "INVc",
    "OPVc", "IPVc", "COVc", "SVOVc", "WSVc", "StockTakeVc",
})
LINK_REGISTERS = frozenset({"ExpVc", "PUVc", "TRVc"})

MAX_FILES = 10
MAX_PLAN_BYTES = 52_428_800
MAX_HELD_BYTES = 104_857_600
MAX_INLINE_BYTES = 5_242_880


def books_name(name: str) -> str:
    """The filename Books returns in getattachlist."""
    name = name.replace("\\", "/").rsplit("/", 1)[-1]
    name = re.sub(r"[\x00-\x1f\x7f-\x9f]", "", name)
    name = re.sub(r"""[":*?|'&<>]""", "_", name)
    if len(name.encode("utf-8")) <= 100:
        return name
    stem, extension = splitext(name)
    extension = extension[:16]
    remaining = 100 - len(extension.encode("utf-8"))
    # A UTF-8 byte limit also bounds the character count. Drop a partial final character.
    return stem.encode("utf-8")[:remaining].decode("utf-8", "ignore") + extension


@dataclass(frozen=True)
class AttachedFile:
    name: str = field(repr=False)
    data: bytes | memoryview = field(repr=False)

    @property
    def size(self) -> int:
        return len(self.data)

    @property
    def sha256(self) -> str:
        return hashlib.sha256(self.data).hexdigest()

    @property
    def kb(self) -> int:
        # Measured on pkorea 1377 (2026-12-20): any file from 1 to 1007 bytes lists as 1 KB.
        return max(1, (self.size + 16) // 1024) if self.size else 0

    @property
    def stored_name(self) -> str:
        return books_name(self.name)

    def picked(self) -> "AttachedFile":
        """A browser pick may supply a path in either Windows or POSIX form."""
        return AttachedFile(self.name.replace("\\", "/").rsplit("/", 1)[-1], self.data)


def upload_body(f: AttachedFile, *, for_approval: bool = False) -> str:
    """Books requires file as the root element. A wrapper produces an empty file."""
    name = escape(f.stored_name)
    if for_approval:
        # The XML wrapper and base64 are ASCII. Map only the name before joining,
        # so even an emoji never widens the entire string during construction.
        name = name.encode("utf-8").decode("latin-1")
    encoded = base64.b64encode(f.data).decode("ascii")
    return f"<file><filename>{name}</filename><base64>{encoded}</base64></file>"


def base64_size(size: int) -> int:
    return 4 * ((size + 2) // 3)


def planned_size(name: str, size: int) -> int:
    wrapper = upload_body(AttachedFile(name, b""), for_approval=True)
    return len(wrapper) + base64_size(size)


def upload_size(f: AttachedFile) -> int:
    return planned_size(f.name, f.size)


def duplicate_slots(shown: list[dict]) -> bool:
    """Page hints have no size until the person picks the actual files."""
    keys = [(item["file_name"], item["kb"]) for item in shown if item["kb"] is not None]
    return len(keys) != len(set(keys))


def action_path(action: Literal["doupload", "getattachlist"], register: str,
                record_id: str, company: str) -> str:
    return (f"action=action&register={action}&id={quote(record_id, safe='')}"
            f"&regname={quote(register, safe='')}&compno={quote(company, safe='')}")


def request_path(action: Literal["doupload", "getattachlist"], register: str, record_id: str,
                 company: str, *, usercode: str, root_path: str = "") -> str:
    """Include the Books web root and the same usercode encoding as Session.web_api."""
    query = action_path(action, register, record_id, company)
    dispatch, params = query.split("&", 1)
    user = urlencode({"usercode": usercode})
    return f"{root_path}/WebExcellentAPI.hal?{dispatch}&{user}&{params}"


def write_triple(register: str, record_id: str, company: str, f: AttachedFile | str, *,
                 usercode: str, root_path: str = "") -> tuple[str, str, str]:
    """Bind the approval to the resolved Books user and the exact UTF-8 upload."""
    path = request_path("doupload", register, record_id, company,
                        usercode=usercode, root_path=root_path)
    return "POST", path, f if isinstance(f, str) else upload_body(f, for_approval=True)


def link_triple(register: str, record_id: str, company: str, f: AttachedFile | str, *,
                root_path: str = "") -> tuple[str, str, str]:
    """Keep the proxy root on the request only. The first field binds the file to its record."""
    base = "/api/" + quote(company, safe="")
    path = root_path + base + "/Attach2Vc"
    if isinstance(f, str):
        return "POST", path, f
    target = f"{base}/{register}/{quote(record_id, safe='/')}"
    fields = json.dumps({"linkfrom": target, "FileName": f.stored_name}, ensure_ascii=False,
                        separators=(",", ":"))
    # As for doupload, keep one character per UTF-8 byte in the approval.
    prefix = '{"data":{"Attach2Vc":[' + fields[:-1] + ',"attachment":"'
    encoded = base64.b64encode(f.data).decode("ascii")
    return "POST", path, "".join((prefix.encode("utf-8").decode("latin-1"), encoded, '"}]}}'))


def link_register(body: str | bytes) -> str | None:
    """Read the fixed start of a link write without decoding the file for policy checks."""
    pattern = r'\{"data":\{"Attach2Vc":\[\{"linkfrom":"/api/[^/]+/([^/]+)/'
    match = re.match(pattern.encode() if isinstance(body, bytes) else pattern, body)
    if not match:
        return None
    register = match[1].decode("latin-1") if isinstance(body, bytes) else match[1]
    return register if register in LINK_REGISTERS else None


_ROW = re.compile(r"<AttachVc(?:\s[^>]*)?>(.*?)</AttachVc>", re.DOTALL)


def _row_field(row: str, tag: str) -> str:
    match = re.search(rf"<{tag}>(.*?)</{tag}>", row, re.DOTALL)
    if not match:
        return ""
    return unescape(match.group(1), {"&quot;": '"', "&apos;": "'"})


def parse_list(body: str) -> list[tuple[str, str, int]]:
    """Books can return unescaped filenames. Only the surrounding XML is strict."""
    try:
        root = ElementTree.fromstring(_ROW.sub("<AttachVc/>", body))
    except ElementTree.ParseError as exc:
        raise ValueError("Invalid attachment list XML") from exc
    if root.tag != "data":
        raise ValueError("Expected a data root in the attachment list")
    if any(res.get("errstr") for res in root.iter("res")) or root.find(".//error") is not None:
        raise ValueError("Books returned an attachment list error")
    if any(res.get("regname", "AttachVc") != "AttachVc" for res in root.iter("res")):
        raise ValueError("Expected an attachment list for AttachVc")

    rows = []
    for match in _ROW.finditer(body):
        row = match.group(1)
        uuid = _row_field(row, "UUID").strip()
        name = _row_field(row, "Name")
        size = _row_field(row, "Size").strip()
        if not uuid or not name.strip() or not re.fullmatch(r"[0-9]+", size):
            raise ValueError("Missing or invalid attachment UUID, Name or Size")
        rows.append((uuid, name, int(size)))
    if len(rows) != len(root.findall(".//AttachVc")):
        raise ValueError("Incomplete attachment row")
    return rows


def parse_links(body: str) -> list[tuple[str, str, int]]:
    """Books writes Comment and Users as raw text, even when they contain XML characters."""
    text = re.sub(r"<Users>.*?</Users>", "", body, flags=re.S)
    text = re.sub(r"<Comment>(.*?)</Comment>", lambda m: "<Comment>" + escape(m[1]) + "</Comment>",
                  text, flags=re.S)
    try:
        root = ElementTree.fromstring(text)
    except ElementTree.ParseError as exc:
        raise ValueError("Invalid link list XML") from exc
    if (root.tag != "data" or not len(root) or root[0].tag != "res" or root[0].get("regname") != "LinkVc"
            or root[0].get("errstr") or root.find(".//error") is not None):
        raise ValueError("Expected a LinkVc list")
    files = []
    for row in root[1:]:
        target = row.findtext("VcName", "").strip()
        if row.tag != "LinkVc" or not target:
            raise ValueError("Incomplete link row")
        if target != "Attach2Vc":
            continue
        uuid = row.findtext("ID", "").strip()
        name = row.findtext("Comment", "")
        size = row.findtext("Size", "").strip()
        if not uuid or not name.strip() or not re.fullmatch(r"[0-9]+", size):
            raise ValueError("Missing or invalid attachment ID, Comment or Size")
        files.append((uuid, name, int(size)))
    return files


@dataclass(frozen=True)
class StoredFile:
    """The two values Books lists, available from the approved preview without decoding XML."""
    stored_name: str
    kb: int


def judge(before: list, after: list,
          f: AttachedFile | StoredFile) -> Literal["already_attached", "saved", "unverified"]:
    """Use the same list twice to check for duplicates before uploading."""
    target = (f.stored_name, f.kb)

    if any((name, kb) == target for _, name, kb in before):
        return "already_attached"
    previous = {uuid for uuid, _, _ in before}
    matches = [uuid for uuid, name, kb in after if (name, kb) == target]
    if len(matches) == 1 and matches[0] and matches[0] not in previous:
        return "saved"
    return "unverified"


class HeldBytes:
    """Count attachment bytes held across plans in this process."""

    def __init__(self) -> None:
        self._held = 0
        self._lock = Lock()

    def reserve(self, n: int) -> bool:
        with self._lock:
            if n < 0 or self._held + n > MAX_HELD_BYTES:
                return False
            self._held += n
            return True

    def release(self, n: int) -> None:
        with self._lock:
            if n < 0:
                raise ValueError("Invalid attachment byte release")
            self._held = max(0, self._held - n)


HELD = HeldBytes()
