"""Read card text and only the company-zero notes linked from those cards."""
import re
import time
from urllib.parse import quote

from . import attachments, control, erp, privacy

FIELDS = {
    "CUVc": ("Math2",), "INVc": ("Math", "Math2"),
    **dict.fromkeys("ORVc QTVc IVVc VIVc POVc PUVc SHVc RetVc ActVc ExpVc".split(), ("Math",)),
}
CARDS = (FIELDS.keys() | attachments.UPLOAD_REGISTERS | attachments.LINK_REGISTERS) - {"TRVc"}
_NOTE = re.compile(r"/api/0/NotepadVc/([0-9]+)")
# A password word with its endings hides the next word. PIN, PUK and pass need a sign or a digit, for "pass through" stays.
# A value on the next line is hidden when it stands alone or has a digit. "/" joins a user and a password. Bounded blanks: no slow input.
_GAP = r"[^\S\n]{0,40}"
_WORD = r"(?:parool|salasõn|password|passcode|parole|slaptažod|salasan|passord|lösenord|парол)\w*"
_CODE = r"(?:passwd|pwd|pass)\b|(?:PIN|PUK)[12]?(?:[- ]?(?:kood|code|kod)\w*)?\b"
_IS = r"(?:is|on|ir|yra|är|er)\b"
_SECRET = re.compile(
    rf"(\b(?:(?:{_WORD}|{_CODE}){_GAP}(?:{_IS}{_GAP})?(?:[:=]|[-–](?=\s)){_GAP}(?:\n{_GAP}(?=\S+{_GAP}(?:\n|$)|\S{{0,60}}\d))?"
    rf"|(?:{_WORD}|{_CODE}){_GAP}{_IS}[^\S\n]{{1,9}}|{_WORD}[^\S\n]{{1,9}}(?!(?:ei|pole|not|no|nav|nėra|ikke|inte|нет)\b)|(?:{_CODE})[^\S\n]{{1,9}}(?=\S*\d)))"
    rf"[^\s/]\S*(?:{_GAP}/{_GAP}\S+)*", re.I)
UNREAD = "Some notes could not be read. Check the card in Excellent Books."
DENIED = "With your current access rights, you are not allowed to read these notes."
_MORE = "Read the rest on the card in Excellent Books."


def fields_for(register):
    return next((fields for name, fields in FIELDS.items() if name.casefold() == register.casefold()), ())


def mask(text):
    return _SECRET.sub(r"\1[hidden]", text.replace("\r\n", "\n").replace("\r", "\n"))


def _allowed(register, fields):
    return (not privacy.is_hr(register) and not privacy.is_blocked(register)
            and not control.register_refusal(register) and not privacy.secret_fields(fields, register=register))


def _rows(session, reply, register, key, span):
    if reply.status in (401, 403):
        raise PermissionError
    root = erp.link_data(reply, getattr(session, "company", ""))
    echoed = root.get("range", span)
    if (root.get("register", register) != register or root.get("sort", key) != key
            or echoed not in (span, f"{span}:{span}")):
        raise erp.ErpError("Unexpected card range")
    return root.findall(register)


def read(session, register, codes, deadline, *, fetched=None):
    """Reuse the full document replies when available. Resolve note links only after matching the card key."""
    key = "Code" if register in ("CUVc", "INVc") else "SerNr"
    fields = (key, *FIELDS.get(register, ()))
    result = {code: {"notes_unavailable": UNREAD} for code in codes}
    if register not in CARDS or not _allowed(register, fields):
        return result
    stopped = False

    def get(target, sort, span, **options):
        nonlocal stopped
        left = deadline - time.monotonic()
        if stopped or left <= 0:
            raise TimeoutError
        try:
            return session.rest_get("/" + target, sort=sort, range=span,
                                    timeout=erp.desktop_read_timeout(left), **options)
        except (OSError, erp.HTTPException):
            stopped = True
            raise

    # One bounded index span for nearby codes. Fall back to exact keys for any missing cards.
    pending = {}
    company = getattr(session, "company", "")
    base = "/api/" + quote(str(company), safe="")

    def collect(reply, span, wanted):
        for row in _rows(session, reply, register, key, span):
            code = row.findtext(key)
            if code not in wanted:
                continue
            # The same code can exist in another company. Only the note itself lives in company 0.
            if company and row.get("url") and erp.rest_register(row.get("url"), base) != register:
                continue
            texts = []
            for field in fields[1:]:
                if value := row.findtext(field):
                    label = {"tab": "Notes"} if register == "CUVc" else {"field": field}
                    texts.append(dict(label, text=value))
            links = {}
            for link in row.findall("links/link"):
                if found := _NOTE.fullmatch(link.findtext("url", "")):
                    links.setdefault(found[1], link.get("comment", ""))
            pending[code] = (texts, links)

    params = dict(fields=",".join(fields), get_links=1)
    if not fetched and len(result) > 1 and all(":" not in code for code in result):
        first, *_, last = sorted(result, key=str.casefold)
        span = f"{first}:{last}"
        try:
            collect(get(register, key, span, limit=len(result) + 1, **params), span, result)
        except (erp.ErpError, OSError, erp.HTTPException):
            pass
    for code in result:
        if code in pending or not code or ":" in code:
            continue
        try:
            reply = fetched[code] if fetched is not None else get(register, key, code, **params)
            if reply is not None:
                collect(reply, code, {code})
        except PermissionError:
            result[code]["notes_unavailable"] = DENIED
        except (erp.ErpError, OSError, erp.HTTPException):
            continue

    allowed = not control.register_refusal("NotepadVc")     # privacy.NOTE_REGISTERS: closed at every other door
    cache = {}
    for code, (texts, links) in pending.items():
        card = result[code] = {}
        notes = []
        if len(links) > 10:
            card["notes_unavailable"] = "Only the first 10 notes were read. " + _MORE
        for number, title in list(links.items())[:10]:
            if not allowed:
                card["notes_unavailable"] = DENIED
                break
            try:
                if number not in cache:
                    reply = get("NotepadVc", "SerNr", number)
                    rows = _rows(session, reply, "NotepadVc", "SerNr", number)
                    if len(rows) != 1 or rows[0].findtext("SerNr") != number:
                        raise erp.ErpError("Unexpected note")
                    cache[number] = rows[0].findtext("Math", "")
                notes.append(dict(title=title, text=cache[number]))
            except PermissionError:
                card["notes_unavailable"] = DENIED
                allowed = False
                break
            except (erp.ErpError, OSError, erp.HTTPException):
                card["notes_unavailable"] = UNREAD
        left = 15000
        for part, entries in (("card_text", texts), ("notes", notes)):
            for item in privacy.mask_private_keys(entries)[0]:
                if not left:
                    card.setdefault("notes_unavailable", "More text is available on the card in Excellent Books.")
                    break
                if "title" in item:
                    item["title"] = mask(item["title"])
                text = mask(item["text"])
                item["text"] = text[:min(6000, left)]
                left -= len(item["text"])
                if len(item["text"]) < len(text):
                    item.update(cut=True, how=_MORE)
                card.setdefault(part, []).append(item)
    return result
