"""One template for every Excellent Books document.

Quotations, orders, invoices, purchase invoices, goods receipts, deliveries, transactions.
Not a list of special cases: the page is built from what the register actually carries, so a
register nobody listed still renders, named by its own code.

Six were measured on the demo database and they differ in exactly three ways:

- **the key.** `SerNr` everywhere except `TRVc`, which carries `Number`. Asking `TRVc` for a
  `SerNr` returns one empty element per record rather than an error, so it counts correctly by
  accident and transfers nothing.
- **the other party.** `CustCode`/`Addr0` on the sales side, `VECode`/`VEName` on the purchase
  side, neither on a transaction.
- **the line.** An item line (`ArtCode`, `Quant`, `Price`) on invoices, orders, receipts and
  deliveries; an account line (`AccNumber`, `Comment`) on purchase invoices and transactions.
  Printing empty Kogus and Ühikuhind headings on an account document would tell the reader the
  data is missing rather than absent, so a column appears only when a line fills it.

The layout follows the Books invoice window rather than a printed invoice. Consultants already
read that window, and a printout implies a document fit to send a customer — which this is not,
having no logo, terms or bank details. The window also shows what a printout hides: payment
terms, salesman, objects, the OK flag.

The HTML is self-contained, with no fonts, scripts or images to fetch, because it is handed to
a client to display and nothing can be assumed about where it ends up.
"""
from __future__ import annotations

import base64
import json
import re
import time
from datetime import date
from decimal import Decimal
from itertools import count
from pathlib import Path
from typing import Optional
from urllib.parse import quote
from xml.etree import ElementTree

from . import attachments, card_notes, changes, config, control, erp, privacy, records, remote_catalog
from .erp import reply_problems
from .erp import unescape as _unescape

MAX_DOCUMENTS = 10
PREVIEW_LIMIT = 3
# One number matches one record, or a few with a shared key; a "number" written as a span
# ("1:99999999") would otherwise bring the whole register, every field (Sol review, 2026-12-04).
FETCH_LIMIT = 10
# A 199-line order renders 45 KB of HTML and carries 199 rows into the model's context. The
# document stays whole: `line_count` is the true figure, `lines_omitted` says what was cut, and
# `max_lines` raises the cap for the caller who genuinely wants every line.
MAX_LINES = 50
_IDENTIFIER = re.compile(r"^[A-Za-z][A-Za-z0-9_]{1,31}$")
_FIELD = re.compile(r"<([A-Za-z0-9_]+)>([^<]*)</\1>")

KINDS = {
    "IVVc": ("Arve", "Sales invoice"),
    "ORVc": ("Tellimus", "Sales order"),
    "QTVc": ("Pakkumine", "Quotation"),
    "VIVc": ("Ostuarve", "Purchase invoice"),
    "PUVc": ("Laosissetulek", "Goods receipt"),
    "SHVc": ("Lähetus", "Delivery"),
    "TRVc": ("Kanne", "Transaction"),
    "IPVc": ("Laekumine", "Receipt"),
    "PPVc": ("Väljamakse", "Personnel payment"),   # Expenses module: advances and expense refunds
    "ActVc": ("Tegevus", "Activity"),
}

# Keep link names separate from the page titles.
_LINK_KINDS = {code: KINDS[code][1] for code in (
    "ORVc", "QTVc", "SHVc", "IVVc", "IPVc", "PUVc", "VIVc", "ActVc")}
_LINK_KINDS.update(RetVc="Return", OPVc="Supplier payment", POVc="Purchase order",
                   IVVc="Sales invoice or credit note")
_HEADER_LINKS = {
    "SHVc": {"OrderNr": "ORVc"}, "RetVc": {"SHNr": "SHVc", "OrdNr": "ORVc"},
    "IVVc": {"OrderNr": "ORVc", "CredInv": "IVVc", "QTNr": "QTVc"},
    "ORVc": {"QuoteNr": "QTVc"}, "QTVc": {"OrderNr": "ORVc"},
    "PUVc": {"PONr": "POVc"}, "VIVc": {"POSerNr": "POVc"},
}
# One invoice can cover several orders or deliveries: then only its lines name them.
_LINE_LINKS = {"IVVc": {"OrdNr": "ORVc", "SHNr": "SHVc"}, "PUVc": {"PONr": "POVc"},
               "VIVc": {"PONr": "POVc", "PUNr": "PUVc"}}
_LINK_SEARCHES = {"ORVc": {"SHVc": "OrderNr", "IVVc": "OrderNr"},     # all are indexed keys
                  "POVc": {"PUVc": "PONr", "VIVc": "POSerNr"}, "SHVc": {"RetVc": "SHNr"}}
_PAID_BY = {"IVVc": ("IPVc", "IVVc"), "VIVc": ("OPVc", "VIVc")}     # an invoice's payments and credit notes
_LINK_INVOICES = 5          # one more read each
_LINK_LIMIT = 50
_LINK_SECONDS = 12.0        # for all documents of one call; the hosted limit is 25 for everything
_LINKS_ABOUT = ("A link shows that documents are related, not that an invoice is paid or a document "
                "is approved: read the document for that. Other related documents may exist. "
                "through names the linked invoice that a payment or credit note belongs to. "
                "links_other counts files, e-mails and other records that are not listed here.")

# Keys outside the usual Code lookups in find_records. AccVc refuses sort=Code (422, measured 2026-12-30).
KEYS = {"TRVc": "Number", "AccVc": "AccNumber", "LocationVc": "Code", "ActTypeVc": "Code"}

# A key that restarts in every sub-system does not name a record on its own. TRVc's Number
# series begins at 1 again for each register that posts into it, so "transaction 1000" is
# several different transactions and `IntYc` says which one. Addressed as "IVVc:1000" or
# "201:1000". Books resolves printed numbers such as "ARVE.286" to the same pair.
SUB_KEYS = {"TRVc": "IntYc"}
# A date finds a bare number across sub-systems. TRVc refuses sort=Number with HTTP 422.
RANGE_KEY = {"TRVc": "TransDate"}
# research/excellent-api-and-sources.md, from Confluence ERA/3739713637. A value under 200 is a
# transaction somebody entered by hand, which belongs to no register — hence no entry here.
SUB_SYSTEMS = {"IVVc": "201", "VIVc": "203", "PUVc": "205", "SHVc": "206"}

# Whose document is it. First pair present wins.
PARTIES = [("CustCode", "Addr0", "Klient"), ("VECode", "VEName", "Tarnija"),
           ("CUCode", "CUName", "Klient")]

CARD_KEYS = ("Code", "AccNumber")

# The Books window's own wording, for the fields worth showing above the grid.
HEADER_LABELS = {
    "IntYc": "Alamsüsteem",
    "InvDate": "Arve kp.", "OrdDate": "Tellimuse kp.", "TransDate": "Kande kp.",
    "RegDate": "Kirjendatud", "PayDate": "Laekumistähtaeg", "DueDate": "Tähtaeg",
    "PayDeal": "Tasumistingimus", "CurncyCode": "Valuuta", "Rate": "Kurss",
    "CredInv": "Krediteeritav arve",
    "SalesMan": "Müügimees", "OurContact": "Meie esindaja", "CustContact": "Nende esindaja",
    "RefStr": "Viitenumber", "Objects": "Objektid", "ObjStr": "Objektid",
    "Location": "Ladu", "ProjNr": "Projekt", "PONr": "Ostutellimuse nr", "InvoiceNr": "Tarnija arve nr",
    "OfficialSerNr": "Amet. ser.nr.", "CustOrdNr": "Kliendi tell. nr.",
    "Comment": "Kommentaar", "OKFlag": "Kinnitatud", "ShipDate": "Lähetuse kp.",
}
# Where a register's own window words a field otherwise (an activity starts, it is not posted).
REGISTER_LABELS = {("ActVc", "TransDate"): "Alguskp."}
HEADER_ORDER = ["IntYc", "InvDate", "OrdDate", "TransDate", "RegDate", "ShipDate", "PayDeal",
                "PayDate", "DueDate", "CurncyCode", "Rate", "SalesMan", "OurContact",
                "CustContact", "RefStr", "CustOrdNr", "PONr", "InvoiceNr", "CredInv", "OfficialSerNr",
                "Objects", "ObjStr", "Location", "ProjNr", "OKFlag", "Comment"]

# The grid, in the Books column order: Artikkel | Kogus | Nimetus | Ühikuhind | % | Summa.
ROW_COLUMNS = [
    ("ArtCode", "Artikkel", "code"), ("Quant", "Kogus", "qty"), ("Spec", "Nimetus", "text"),
    ("UnitCode", "Ühik", "text"), ("Price", "Ühikuhind", "money"), ("vRebate", "%", "qty"),
    ("AccNumber", "Konto", "code"), ("Comment", "Selgitus", "text"),
    ("Objects", "Objekt", "text"), ("VATCode", "KM", "text"), ("Sum", "Summa", "money"),
    ("DebVal", "Deebet", "money"), ("CredVal", "Kreedit", "money"),
    # An activity's (ActVc) text is on its lines (1.0.45, from a user's report 2026-12-08).
    ("TextCode", "Tekstikood", "code"), ("Text", "Tekst", "text"),
]

# Totals along the bottom, in the order Books prints them.
TOTALS = [("Sum1", "Vahesumma"), ("DiscSum", "Allahindlus"), ("Sum3", "KM"),
          ("Sum4", "KOKKU"), ("PayVal", "KOKKU"), ("RecVal", "Kokku"),
          ("DSum", "Deebet kokku"), ("CSum", "Kreedit kokku")]

_OK = {"1": "Jah", "0": "Ei"}
# The grand total, as opposed to a subtotal. Sum1 is Vahesumma and must never be reported as
# the document's total — it is the figure before VAT.
GRAND_TOTALS = ("Sum4", "PayVal", "RecVal")


# -- the tool ---------------------------------------------------------------------------------

def _document_key(register: str) -> str:
    if register in KEYS:
        return KEYS[register]
    # Only use known indexes. A field in the listing need not be safe to sort by.
    catalogue = remote_catalog.loaded()
    entry = catalogue.registers.get(register, {}) if catalogue else {}
    keys = entry.get("keys") or {}
    if entry.get("kind") != "block" and "SerNr" not in keys:
        if "Code" in keys or records._USUAL_KEYS.get(register) == "Code":
            return "Code"
    return "SerNr"


def _register_refusal(register: str, *, check_hr: bool) -> dict | None:
    if privacy.is_blocked(register):                      # see ebmcp/privacy.py
        return privacy.refusal(register)
    if check_hr and privacy.is_hr(register):
        return privacy.hr_refusal(register)
    if not _IDENTIFIER.match(str(register or "")):
        return {"error": "bad_register",
                "why": "%r is not a register name. Give a plain code such as IVVc or ORVc."
                       % register}
    return control.register_refusal(register)


def download(session, register: str, numbers: list, download: str, *, file_link=None) -> dict:
    refusal = _register_refusal(register, check_hr=True)
    if refusal:
        return refusal
    return _download(session, register, numbers, download, file_link)


def show(session, register: str, numbers: list, max_lines: int = MAX_LINES,
         date: str = "", files: bool = False, links: bool = False) -> dict:
    """Return document summaries and a page, or one contact or item overview with links."""
    refusal = _register_refusal(register, check_hr=links)
    if refusal:
        return refusal
    requested = [str(n) for n in (numbers or []) if str(n).strip()]
    key = _document_key(register)
    if len(requested) > MAX_DOCUMENTS:
        sort = RANGE_KEY.get(register, key)
        if register == "TRVc":
            requested = [_address(n)[1].rsplit(".", 1)[-1] for n in requested]
        where = json.dumps({key: requested}, ensure_ascii=False)
        advice = f'Use find_records(register="{register}", sort="{sort}", where={where}).'
        if register == "TRVc":
            advice += " Use numeric transaction numbers and check IntYc because numbers repeat."
        if register in records.NEEDS_RANGE:
            advice = f"Ask for them {MAX_DOCUMENTS} at a time."
        return {"error": "too_many", "why": f"Give at most {MAX_DOCUMENTS} document numbers.",
                "advice": advice}
    if len(requested) > PREVIEW_LIMIT and links:
        return {"error": "too_many",
                "why": f"For more than {PREVIEW_LIMIT} documents omit links=true."}
    if links and str(register).casefold() == "invc":
        return _overview(session, "INVc", numbers)
    if str(register).casefold() == "cuvc":
        if links:
            return _overview(session, "CUVc", numbers)
        # A contact has no document number (SerNr), so a lookup here is a 422 from the ERP.
        return {"error": "not_a_document",
                "why": ("%s is the contact register. For the overview, notes and files, "
                        "use links=true with one code in numbers. Read individual fields with "
                        "find_records on CUVc, sort=\"Code\" and range=\"<code>:<code>\", "
                        "naming the fields you need." % register)}

    numbers = requested
    if not numbers:
        return {"error": "no_numbers", "why": "give at least one document number"}
    sub_key = SUB_KEYS.get(register)
    addresses = []
    for number in numbers:
        if sub_key and "." in number:
            addresses.append((None, number.strip()))
            continue
        number = number.strip()
        wanted, plain = _address(number) if sub_key else (None, number)
        if sub_key and not date and wanted is None:
            return {"error": "need_sub_system_or_date",
                    "why": ("TRVc numbers repeat across sub-systems. Give the register and "
                            f"number (IVVc:{plain}) or the transaction date.")}
        if wanted is _BAD:
            return {"error": "bad_sub_system",
                    "why": ("%r does not name a sub-system of %s. Write the register that made "
                            "the transaction, %s, or its own code — %s:%s."
                            % (number.split(":", 1)[0], register,
                               " / ".join(sorted(SUB_SYSTEMS)), "IVVc", plain))}
        addresses.append((wanted, plain))

    found, missing, ambiguous = [], [], {}
    notes = []
    deadline = time.monotonic() + 60.0
    unread = []
    for index, (wanted, plain) in enumerate(addresses):
        try:
            lookup_date = date
            printed = None
            if sub_key and "." in plain:
                printed = plain
                resolved = _printed_transaction(session, plain, _remaining(deadline))
                if isinstance(resolved, dict):
                    if resolved["error"] == "notfound" and len(numbers) > 1:
                        missing.append(plain)
                        notes.append("%s: %s" % (plain, resolved["why"]))
                        continue
                    return resolved
                wanted, plain = resolved
                lookup_date = ""
            matches = _fetch(session, register, key, plain, wanted, lookup_date, _remaining(deadline),
                             with_notes=links and register in card_notes.CARDS)
        except OSError as exc:
            if len(numbers) == 1 or not isinstance(getattr(exc, "reason", exc), TimeoutError):
                raise
            unread = numbers[index:]
            notes.append("Time ran out. Documents not read in time: " + ", ".join(unread) + ".")
            break
        if isinstance(matches, dict):          # the ERP refused; say that, not "not found"
            return matches
        if sub_key and wanted:
            matches = [d for d in matches if d["header"].get(sub_key) == wanted]
        if sub_key or ":" not in plain or key in CARD_KEYS:
            if key in CARD_KEYS:
                expected = changes.own_letters((d["header"].get(key, "") for d in matches), plain)
                exact = [d for d in matches if d["header"].get(key) == expected]
            else:
                expected = _number_key(plain)
                exact = [d for d in matches if _number_key(d["header"].get(key, "")) == expected]
            if len(exact) != len(matches):
                notes.append("For %s, left out %d returned document(s) with a different %s."
                             % (plain, len(matches) - len(exact), key))
            matches = exact
        if not matches:
            missing.append(printed or plain)
        elif sub_key and len(matches) > 1:
            ambiguous[plain] = [d["header"].get(sub_key, "") for d in matches]
        elif len(matches) > 1 and key in CARD_KEYS:
            # For example a stock row for each warehouse: the first alone would be a wrong answer.
            return {"error": "several_records",
                    "why": f'{register} has {len(matches)} records with the code {plain}. Read them with '
                           f'find_records("{register}", sort="{key}", range="{plain}:{plain}").'}
        else:
            if len(matches) > 1:
                notes.append("%s matched %d documents. Only the first is shown."
                             % (plain, len(matches)))
            if printed:
                matches[0]["printed_number"] = printed
            found.append(matches[0])

    if ambiguous:
        # Serving the first of several is a wrong document served silently, which is worse than
        # a question. The choices are written the way they must be sent back.
        choices = ["%s:%s" % (_register_of(sub) or sub, plain)
                   for plain, subs in sorted(ambiguous.items()) for sub in subs]
        return {"error": "ambiguous", "choices": choices,
                **({"not_found": missing} if missing else {}),
                **({"not_read": unread, "notes": notes} if unread else {}),
                "why": ("%s %s belongs to more than one sub-system — its Number series starts "
                        "again in each. Ask for one of the choices."
                        % (register, ", ".join(sorted(ambiguous))))}

    if not found and unread:
        result = {"error": "books_timeout", "why": notes[-1]}
    elif not found:
        result = {"error": "not_found",
                  "why": "no %s document numbered %s" % (register, ", ".join(missing))}
    else:
        for doc in found:
            doc["line_count"] = len(doc["rows"])
            doc["rows"] = doc["rows"][:max(0, max_lines)]

        result = {"register": register,
                  "documents": [_summary(register, key, d) for d in found]}
        if len(numbers) <= PREVIEW_LIMIT:
            result["html"] = render(register, found, key)
        if files:
            _add_files(session, register, result, deadline if not unread else 0)
        if links:
            result["links_about"] = _LINKS_ABOUT
            deadline = min(deadline, time.monotonic() + _LINK_SECONDS) if not unread else 0
            summaries = result["documents"]
            _add_links(session, register, found, summaries, deadline)
            if register in card_notes.CARDS:
                fetched = {d["header"][key]: d["card_reply"] for d in found if key in d["header"]}
                cards = card_notes.read(session, register, fetched, deadline, fetched=fetched)
                for doc in summaries:
                    doc.update(cards.get(doc["number"], {"notes_unavailable": card_notes.UNREAD}))
            # A REST attachment appears under <links>. Only attach_list supplies the file size.
            if not files and (register in attachments.LINK_REGISTERS or register in card_notes.CARDS and any(
                    d["card_reply"] is None or b"<links" in d["card_reply"].body for d in found)):
                _add_files(session, register, result, deadline)
                for doc in summaries:
                    if not doc.get("files"):
                        doc.pop("files", None)
        if missing:
            result["not_found"] = missing
    if unread:
        result["not_read"] = unread
    if notes:
        result["notes"] = notes
    return result


def _remaining(deadline):
    left = erp.desktop_read_timeout(deadline - time.monotonic())
    if left <= 0:
        raise TimeoutError
    return left


def _add_files(session, register: str, result: dict, deadline) -> None:
    """Names and sizes of the files on each shown document. An unread list is never "no files"."""
    if register not in attachments.UPLOAD_REGISTERS | attachments.LINK_REGISTERS:
        result["files_unavailable"] = (
            "Excellent Books does not list attached files of %s through this connection. Files "
            "may exist: look at the record's attachments in Excellent Books." % register)
        return
    unread = [doc["number"] for doc in result["documents"]]
    for doc in result["documents"]:
        number = doc["number"]
        if register == "TRVc":
            if not doc["header"].get("IntYc"):
                continue
            number = f"{doc['header']['IntYc']}/{number}"
        try:
            listed = session.attach_list(register, number, timeout=min(30.0, _remaining(deadline)))
        except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain,
                erp.MyStandardUnavailable, erp.RestApiNotAllowed):
            raise                              # the same answers every other read gives
        except erp.ErpError:
            continue                           # this document's list only
        except Exception:
            break                              # a timeout or a lost connection: ask no more
        doc["files"] = [{"name": name, "size_kb": kb} for _uuid, name, kb in listed]
        unread.remove(doc["number"])
    if unread:
        result["files_unavailable"] = (
            "The attached files of %s could not be read. That means the list was not read, not "
            "that there are none. Do not send the same read again: look at the record's "
            "attachments in Excellent Books." % ", ".join(map(str, unread)))


_MAX_DOWNLOAD = 25 * 1024 * 1024


def _download(session, register: str, numbers: list, download: str, file_link) -> dict:
    if (not numbers or len(numbers) != 1 or type(numbers[0]) not in (str, int)
            or not str(numbers[0]).strip() or ":" in str(numbers[0])):
        return {"error": "one_document", "why": "Give one document number for a download."}
    number = str(numbers[0]).strip()
    pdf = download == "pdf"
    if pdf and register not in erp.PDF_REGISTERS:
        return {"error": "pdf_unavailable",
                "why": "Books provides a PDF only for " + ", ".join(erp.PDF_REGISTERS) + "."}
    if not pdf and register in attachments.LINK_REGISTERS:
        return {"error": "files_unavailable",
                "why": "Books does not send the files of this document here. Open the file in Excellent Books."}
    if not pdf and register not in attachments.UPLOAD_REGISTERS:
        return {"error": "files_unavailable", "why": "Books cannot list files for this document."}
    if isinstance(session, erp.Session) and session.system_version is None and not session.cookie:
        session.login()
    if not erp.supports_1381(getattr(session, "system_version", None)):
        return {"error": "download_unavailable",
                "why": "Downloading files requires Books 8.5.56.1381 or newer."}
    if config.mode() == "hosted" and file_link is None:
        raise erp.SignInAgain("Sign in to Excellent Books again.")

    invoice = pdf and register == "IVVc"
    try:
        file = _read_file(session, register, number, download)
    except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain,
            erp.MyStandardUnavailable, erp.RestApiNotAllowed):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        why = "The file could not be read from Books. Do not repeat this request."
        if invoice:
            why += " Books may have marked this invoice as printed."
        return {"error": "erp_refused", "why": why}
    if isinstance(file, dict):
        return file
    result = {"register": register, "number": number}
    if invoice:
        result["printed"] = "Books marks this invoice as printed."
        if _unconfirmed(session, number):
            result["not_confirmed"] = "This invoice is not confirmed (OK) in Books. Say so with the file."
    if file.size > _MAX_DOWNLOAD:
        return dict(result, error="file_too_large",
                    why=f"The file is {file.size} bytes. The maximum is 25 MB.")
    return deliver_download(session, file, file_link, result)


def _unconfirmed(session, number) -> bool:
    """Only a readable invoice without its OK. A failed check never costs the person the file."""
    try:
        root = erp.link_data(session.rest_get("/IVVc/" + number, fields="SerNr,OKFlag", timeout=5), session.company)
        invoices = root.findall(".//IVVc")
        return len(invoices) == 1 and invoices[0].findtext("OKFlag", "0") != "1"
    except Exception:
        return False


def deliver_download(session, file: attachments.AttachedFile, file_link, result: dict) -> dict:
    """Deliver an existing file in the caller's Books turn."""
    if config.mode() == "hosted" and file_link is None:
        raise erp.SignInAgain("Sign in to Excellent Books again.")
    if file_link is not None:
        link = file_link(session, file)
        if "error" in link:
            return dict(result, **link)
        return dict(result, download=link)
    try:
        path = _save_download(file)
    except (OSError, RuntimeError):
        return dict(result, error="save_failed", why="Could not save the file on this computer.")
    result["download"] = {"name": path.name, "kb": file.kb, "path": str(path)}
    return result


def _read_file(session, register: str, number: str, download: str) -> attachments.AttachedFile | dict:
    if download == "pdf":
        name = None
        response = session.web_api("document", register=register, id=number)
    else:
        listed = session.attach_list(register, number, timeout=30.0)
        matches = [row for row in listed if row[1] == download]
        if not matches:
            matches = [row for row in listed if row[1].casefold() == download.casefold()]
        if len(matches) != 1:
            return {"error": "ambiguous" if matches else "not_found",
                    "why": "The file name must identify one attachment on this document.",
                    "files": [row[1] for row in listed]}
        uuid, name, kb = matches[0]
        if kb * 1024 > _MAX_DOWNLOAD:
            return {"error": "file_too_large", "why": f"The file is {kb} KB. The maximum is 25 MB."}
        response = session.sub_action("getfile", regname=register, id=number, file=uuid)
    return _file_reply(response, name, session.company)


def _file_reply(response: erp.Response, name: str | None, company: str) -> attachments.AttachedFile | dict:
    """Only the PDF reply supplies a name. The attachment name comes from getattachlist."""
    if response.status in (401, 403) and b"no access to company" in response.body.lower():
        raise erp.CompanyAccessError(company)
    if response.status != 200:
        raise erp.ErpError("Books refused the file request.")
    try:
        root = ElementTree.fromstring(response.body)
    except (ElementTree.ParseError, ValueError, LookupError):
        raise erp.ErpError("Invalid Books file response.") from None
    if root.tag != "data" or any(node.get("errstr") or node.get("description") for node in root.iter()):
        raise erp.ErpError("Books returned a file error.")
    tags = [node.tag for node in root]
    pdf = name is None
    if pdf:
        if (tags != ["file"] or [node.tag for node in root[0]] != ["name", "base64"]
                or any(len(node) for node in root[0])):
            raise erp.ErpError("Invalid Books PDF response.")
        name = root[0].findtext("name")
        encoded = root[0].findtext("base64")
        if not name and not encoded:
            return {"error": "not_found", "why": "Books has no such document or no form for it."}
    else:
        if (tags not in (["res"], ["res", "file"]) or any(len(node) for node in root)
                or (root[0].text or "").strip()):
            raise erp.ErpError("Invalid Books attachment response.")
        if tags == ["res"]:
            return {"error": "not_found", "why": "Books did not return this attachment."}
        encoded = root.findtext("file")
    if not name.strip() or not encoded or len(encoded) % 4 or encoded.endswith("==="):
        raise erp.ErpError("Incomplete Books file response.")
    try:
        data = base64.b64decode(encoded, validate=True)
    except ValueError:
        raise erp.ErpError("Invalid Books file encoding.") from None
    if pdf and not data.startswith(b"%PDF-"):
        raise erp.ErpError("Books did not return a PDF.")
    return attachments.AttachedFile(name, data)


def _save_download(file: attachments.AttachedFile) -> Path:
    home = Path.home()
    downloads = home / "Downloads"
    folder = (downloads if downloads.is_dir() else home) / "Excellent Books"
    folder.mkdir(exist_ok=True)
    name = file.stored_name.rstrip(" .") or "file"
    if re.fullmatch(r"CON|PRN|AUX|NUL|CONIN\$|CONOUT\$|(?:COM|LPT)[1-9¹²³]",
                    name.partition(".")[0].rstrip(), re.I):
        name = "_" + name
    original = target = folder / name
    for index in count(2):
        try:
            stream = target.open("xb")
        except FileExistsError:
            target = folder / f"{original.stem} ({index}){original.suffix}"
            continue
        try:
            with stream:
                stream.write(file.data)
        except OSError:
            target.unlink(missing_ok=True)
            raise
        return target


def _link_allowed(register: str, kinds=_LINK_KINDS) -> bool:
    return (register in kinds and not privacy.is_blocked(register)
            and not privacy.is_hr(register) and not control.register_refusal(register))


# Section, indexed key, latest-first date (only for documents), fields besides the key.
_CUSTOMER = {
    "ARVc": ("receivables", "CustCode", None, "DueDate,BookRVal"),
    "IVVc": ("invoices", "CustCode", "InvDate", "SerNr,InvDate,PayDate,Sum4,CurncyCode,OKFlag,InvType,Invalid"),
    "ORVc": ("orders", "CustCode", "OrdDate", "SerNr,OrdDate,Sum4,CurncyCode,Closed"),
    "QTVc": ("quotations", "CustCode", "QTDate", "SerNr,QTDate,Sum4,CurncyCode"),
    "SHVc": ("deliveries", "CustCode", "ShipDate", "SerNr,ShipDate"),
    "ActVc": ("activities", "CUCode", "TransDate", "SerNr,TransDate,ActType,Comment"),
}
_SUPPLIER = {
    "APVc": ("payables", "VECode", None, "DueDate,BookRVal"),
    "VIVc": ("purchase_invoices", "VECode", "InvDate", "SerNr,InvDate,PayVal,CurncyCode,OKFlag,InvoiceNr,InvType,Invalid"),
    "POVc": ("purchase_orders", "VECode", "TransDate", "SerNr,TransDate,Sum4,CurncyCode,OKFlag,Closed"),
    "PUVc": ("goods_receipts", "VECode", "TransDate", "SerNr,TransDate,PayVal,CurncyCode,OKFlag"),
}
_ITEM = {
    "ItemStatusVc": ("stock", "Code", None, "Location,Instock,OrddOut,POQty,POUnOKQty,RsrvQty,InShipment"),
    "PLVc": ("price_lists", "ArtCode", None, "PLCode,ExVatPrice,CustCode"),
}


_PRICE_ROWS = 20


def _decimal(value):
    number = Decimal(value)
    if not number.is_finite():
        raise ValueError
    return number


def _stock_overview(rows):
    if not rows:                            # an item gets its first row with its first stock or order
        return {"locations": [], "note": "Books has no stock or open orders for this item."}

    def quantity(row, field):
        return float(_decimal(row[field])) if field in row else None

    locations, total = [], None
    missing = False
    for row in rows:
        # POUnOKQty includes POQty. Subtract before converting to display numbers.
        unconfirmed = None
        if "POUnOKQty" in row and "POQty" in row:
            unconfirmed = float(_decimal(row["POUnOKQty"]) - _decimal(row["POQty"]))
        quantities = {
            "in_stock": quantity(row, "Instock"),
            "on_sales_orders": quantity(row, "OrddOut"),
            "on_purchase_orders": quantity(row, "POUnOKQty"),
            "of_which_not_confirmed": unconfirmed,
            "reserved": quantity(row, "RsrvQty"),
            "in_shipment": quantity(row, "InShipment"),
        }
        if None in quantities.values():
            missing = True
        if row.get("Location") == ";;;":
            if total is not None:
                raise ValueError
            total = quantities
        else:
            locations.append({"Location": row.get("Location", ""), **quantities})
    note = ("Orders and reserved are Books' own counters, which can be out of date. For figures from the documents and what is "
            "free to sell, use run_report MCP/item-stock. on_sales_orders includes unconfirmed orders.")
    if missing:
        note += " Quantities shown as null could not be read."
    return {"total": total or {"error": "could not be read"}, "locations": locations, "note": note}


def _overview_section(register, rows, date_field, today, cap, code):
    if len(rows) > cap:
        # Books cannot read newest first. Even the latest five would be a guess.
        return {"note": f"More than {cap} records."}
    if register == "ItemStatusVc":
        return _stock_overview(rows)
    if register == "PLVc":
        answer = {"count": len(rows), "rows": rows[:_PRICE_ROWS]}
        if len(rows) > _PRICE_ROWS:
            answer["more"] = (f"The first {_PRICE_ROWS}. For the rest: "
                              f'find_records("PLVc", sort="ArtCode", range="{code}:{code}").')
        if rows:
            answer["note"] = "ExVatPrice uses the price list's currency and includes VAT if the list does."
        return answer
    if register in ("ARVc", "APVc"):
        total = overdue = Decimal(0)
        undated = 0
        for row in rows:
            amount = _decimal(row["BookRVal"])
            total += amount
            # No due date counts as overdue and is named apart: records.BLANK_DATES_BELONG.
            undated += not row.get("DueDate")
            if not row.get("DueDate") or date.fromisoformat(row["DueDate"]) < today:
                overdue += amount
        answer = {"count": len(rows), "total_base": float(total), "overdue_base": float(overdue)}
        if undated:
            answer["note"] = f"overdue_base includes {undated} open invoice(s) with no due date."
        return answer

    rows.sort(key=lambda r: (r.get(date_field, ""), int(r["SerNr"])), reverse=True)
    latest = rows[:5]
    answer = {"count": len(rows), "latest": latest}
    if register in ("IVVc", "VIVc", "POVc", "PUVc"):
        for row in latest:
            row["confirmed"] = row.pop("OKFlag", "") == "1"
            # Books stores a credit note with a positive amount.
            if row.pop("InvType", "") == "3":
                row["credit_note"] = True
            if row.pop("Invalid", "") == "1":
                row["invalid"] = True
    return answer


def _overview(session, master, numbers):
    kind, noun = ("item", "item") if master == "INVc" else ("customer", "contact")
    code = str(numbers[0]) if numbers and len(numbers) == 1 else ""
    if not code.strip() or ":" in code:
        return {"error": f"bad_{kind}_code", "why": f"Give one {noun} code in numbers."}
    deadline = time.monotonic() + _LINK_SECONDS
    today = date.today()
    no_right = set()

    def read(register, key, fields, limit):
        nonlocal deadline
        left = deadline - time.monotonic()
        if left <= 0:
            return None
        try:
            span = f"{code}:{code}"
            reply = session.rest_get("/" + register, sort=key, range=span,
                                     fields=key + "," + fields, limit=limit, timeout=left)
            if reply.status in (401, 403):
                no_right.add(register)
            root = erp.link_data(reply, session.company)
            rows = root.findall(".//" + register)
            single_card = register == master and len(rows) == 1
            echoed = root.get("range", span)
            valid_range = echoed in (code, span) or (
                single_card and echoed.casefold() in (code.casefold(), span.casefold()))
            if (root.get("register", register) != register or root.get("sort", key) != key
                    or not valid_range):
                return None
            raw = erp._elements(reply.body, register) if register == "ActVc" else None
            if raw is not None and len(raw) != len(rows):
                return None  # Cannot pair the text with its activity.
            keep = set(fields.split(","))
            exact = []
            for index, row in enumerate(rows):
                returned = row.findtext(key)
                if not returned and (register in _SUPPLIER or register in _ITEM):
                    return None  # A missing key cannot establish an empty section.
                if returned != code and not (single_card and returned and returned.casefold() == code.casefold()):
                    continue
                item = {f.tag: f.text for f in row if f.tag in keep and f.text}
                if register == master:
                    item[key] = returned
                # link_data removes unescaped comments. Restore them as text only.
                if raw is not None and (comment := erp._field(raw[index], "Comment")):
                    item["Comment"] = _unescape(comment)
                exact.append(item)
            if len(rows) >= limit and len(exact) < limit and register != master:
                return None  # The span filled the page with other codes too.
            return exact
        except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain,
                erp.MyStandardUnavailable, erp.RestApiNotAllowed):
            raise
        except erp.ErpError:
            return None
        except Exception:
            deadline = 0  # As for links, stop after a timeout or a lost connection.
            return None

    fields = "Name,Unittext,UPrice1" if master == "INVc" else "Name,CUType,VEType"
    cards = read(master, "Code", fields, FETCH_LIMIT)
    if cards is None:
        return {"error": "erp_refused", "why": records.NO_REGISTER_RIGHT if master in no_right
                else f"The {noun} could not be read."}
    if not cards:
        return {"error": "not_found", "why": f"No {noun} with code {code}."}

    card, overview = cards[0], {}
    code = card["Code"]
    result = {"register": master, "code": code, "name": card.get("Name", ""), "overview": overview}
    if master == "INVc":
        sections = _ITEM
        result.update(unit=card.get("Unittext", ""), sales_price=card.get("UPrice1"),
                      note="For the latest sales, use the Item History report.")
    elif card.get("VEType") == "1":
        # Books can omit a zero M4Int, so only an explicit CUType of 1 adds customer sections.
        sections = _CUSTOMER | _SUPPLIER if card.get("CUType") == "1" else _SUPPLIER
    else:
        sections = _CUSTOMER

    cap = config.read_cap(records.READ_CAP)
    for register, (section, key, date_field, fields) in sections.items():
        overview[section] = {"error": "could not be read"}
        if not _link_allowed(register, sections):
            continue
        rows = read(register, key, fields, cap + 1)
        if register in no_right:
            overview[section]["why"] = records.NO_REGISTER_RIGHT
        if rows is not None:
            try:
                overview[section] = _overview_section(register, rows, date_field, today, cap, code)
            except (KeyError, ValueError, ArithmeticError):
                pass  # An unreadable amount or serial invalidates only this section.
    result.update(card_notes.read(session, master, [code], deadline)[code])
    doc = {"number": code}
    listed = {"documents": [doc]}
    _add_files(session, master, listed, deadline)
    if doc.get("files"):
        result["files"] = doc["files"]
    if "files_unavailable" in listed:
        result["files_unavailable"] = listed["files_unavailable"]
    return result


def _indexed_links(session, register: str, field: str, number: str, timeout: float, *,
                   complete=False) -> list:
    reply = session.rest_get("/" + register, sort=field, range=f"{number}:{number}",
                             fields="SerNr," + field, limit=_LINK_LIMIT, timeout=timeout)
    root = erp.link_data(reply, session.company)
    if complete:
        # A partial or substituted range cannot prove that a write made nothing.
        if (root.get("register", register) != register or root.get("sort", field) != field
                or root.get("range", f"{number}:{number}") not in (number, f"{number}:{number}")
                or len(root.findall(".//" + register)) >= _LINK_LIMIT
                or any(child.tag.endswith("Vc") and child.tag != register for child in root)):
            raise erp.ErpError("The linked document search was incomplete.")
    return [(row.findtext("SerNr", "").strip(), row.findtext(field, "").strip())
            for row in root.findall(".//" + register)[:_LINK_LIMIT]]


def _add_links(session, register: str, found: list, summaries: list, deadline) -> None:
    """Keep good sources when another fails. After a timeout only headers are still available."""
    stopped, deadline = False, min(deadline, time.monotonic() + _LINK_SECONDS)

    def read(source, fetch):
        nonlocal stopped
        left = deadline - time.monotonic()
        stopped = stopped or left <= 0
        if not stopped:
            try:
                return fetch(left)
            except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain,
                    erp.MyStandardUnavailable, erp.RestApiNotAllowed):
                raise
            except erp.ErpError:
                pass
            except Exception:
                stopped = True
        notes.append(f"The connector could not read {source}.")
        return []

    company = str(getattr(session, "company", ""))
    for raw, doc in zip(found, summaries):
        doc["links"] = []
        if register not in _LINK_KINDS:
            doc["links_note"] = "Linked documents are listed for sales and purchase documents only."
            continue
        number = doc["number"]
        own = _number_key(number)
        notes, candidates = [], []
        named = [(target, raw["header"].get(field, ""))
                 for field, target in _HEADER_LINKS.get(register, {}).items()]
        candidates.extend((target, value, "") for target, value in named + raw["line_refs"]
                          if _number_key(value) not in ("", "0", "-1"))
        if erp.supports_record_links(getattr(session, "system_version", None)):
            candidates.extend(read("the document link list", lambda left: session.record_links(
                register, number, timeout=left)))
        else:
            notes.append("Books' own link list was not read. It requires a known build of "
                         "8.5.56.1381 or newer.")
        for target, field in _LINK_SEARCHES.get(register, {}).items():
            if not _link_allowed(target):
                notes.append("A related register could not be searched.")
                continue
            rows = read(_LINK_KINDS[target] + " search results",
                        lambda left: _indexed_links(session, target, field, number, left))
            if len(rows) == _LINK_LIMIT:
                notes.append(f"The {_LINK_KINDS[target]} search reached {_LINK_LIMIT} rows. "
                             "More documents may exist.")
            matches = [(target, serial, "") for serial, parent in rows
                       if serial and _number_key(parent) == own]
            if len(matches) != len(rows):
                notes.append("Books returned rows outside the requested search. We left them out.")
            candidates.extend(matches)

        def shown(target, comp):
            other_company = (company.isdecimal() and comp.isdecimal()
                             and int(comp) > 0 and int(comp) != int(company))
            return not other_company and _link_allowed(target)

        links = {}
        for target, value, comp in candidates:
            if not shown(target, comp):
                doc["links_other"] = doc.get("links_other", 0) + 1
                continue
            key = _number_key(value)
            if key not in ("", "0", "-1") and (target, key) != (register, own):
                links[target, key] = {}

        def order(pair):
            return pair[0], len(pair[1]), pair[1]

        # An order names its invoice and only the invoice names its receipt: go that one step here.
        invoices = [pair for pair in sorted(links, key=order) if pair[0] in _PAID_BY and register not in _PAID_BY]
        if invoices and erp.supports_record_links(getattr(session, "system_version", None)):
            for source, serial in invoices[:_LINK_INVOICES]:
                for target, value, comp in read(f"the payments of invoice {serial}", lambda left: session.record_links(
                        source, serial, timeout=left)):
                    key = _number_key(value)
                    if (target in _PAID_BY[source] and shown(target, comp) and key not in ("", "0", "-1")
                            and (target, key) != (source, serial)):
                        links.setdefault((target, key), {"through": f"{source} {serial}"})
            if len(invoices) > _LINK_INVOICES:
                notes.append(f"Payments are listed for the first {_LINK_INVOICES} of {len(invoices)} invoices.")
        doc["links"] = [{"register": pair[0], "kind": _LINK_KINDS[pair[0]], "number": pair[1], **links[pair]}
                        for pair in sorted(links, key=order)]
        if stopped:
            notes.append("Books answered too slowly. Do not repeat this read.")
        if not links and not notes:
            notes.append("Books names no related document we can show. Others may exist.")
        if notes:
            doc["links_note"] = " ".join(notes)


_BAD = object()


def _number_key(number: str) -> str:
    """Canonical spelling for integer document numbers, including zero-padded input."""
    text = number.strip().casefold()
    match = re.fullmatch(r"([+-]?)([0-9]+)(?:\.0+)?", text)
    if not match:
        return text
    sign, digits = match.groups()
    digits = digits.lstrip("0") or "0"
    return "-" + digits if sign == "-" and digits != "0" else digits


def _address(number: str) -> tuple:
    """Split "IVVc:1000" or "201:1000" into the sub-system and the number itself.

    Only a register with a composite key is read this way: `range` takes `a:b` everywhere
    else, so splitting on a colon in general would turn a range into a prefix.
    """
    if re.fullmatch(r"\s*\d+\s*/\s*\d+\s*", number):   # a write's "60/1" form
        number = number.replace("/", ":", 1)
    prefix, separator, rest = number.partition(":")
    if not separator:
        return None, number
    prefix, rest = prefix.strip(), rest.strip()
    if prefix in SUB_SYSTEMS:
        return SUB_SYSTEMS[prefix], rest
    return (prefix, rest) if prefix.isdigit() else (_BAD, rest)


def _register_of(sub_system: str) -> Optional[str]:
    return next((r for r, code in SUB_SYSTEMS.items() if code == sub_system), None)


# Estonian, English (also every other report language) and Russian. Measured on 5,201 postings, Books 8.5.56.1381.
_PRINTED_PREFIXES = {
    "201": ("ARVE", "S/INV", "СЧ/КЛ"),
    "202": ("LAEK", "RECPT", "ПЛ/КЛ"),
    "203": ("OST", "P/INV", "СЧ/П"),
    "204": ("TAS", "PAYMT", "ПЛ/П"),
    "205": ("SIS", "GREC", "ПСТПЛ"),
    "206": ("LÄH", "DELIV", "ОТГР"),
    "207": ("KULU", "EXPNS", "АВ/ОТЧЕТ"),
    "209": ("LLIIK", "STMOV", "ПРМ"),
    "213": ("LMK", "STDPR", "СПИС"),
    "220": ("TAG", "RETURN", "ВОЗВРАТ"),
    "237": ("TAGH", "RETPU", "ВЗВПС"),
}
_PRINTED_SUB = {prefix: sub for sub, forms in _PRINTED_PREFIXES.items() for prefix in forms}


def _printed_forms(number):
    """Try the company's own spelling first. Only translations need a subsystem check."""
    yield number, None
    prefix, _, digits = number.partition(".")
    sub = _PRINTED_SUB.get(prefix)
    if sub and re.fullmatch("[0-9]+", digits):
        for other in dict.fromkeys(_PRINTED_PREFIXES[sub]):
            if other != prefix:
                yield f"{other}.{digits}", sub


def _printed_transaction(session, number: str, timeout, allowance=None):
    """Only Books knows the printed prefix and the user's account access."""
    deadline = time.monotonic() + timeout
    # A local session learns its build on the first login.
    if isinstance(session, erp.Session) and session.system_version is None and not session.cookie:
        session.login()
    if not erp.supports_1381(getattr(session, "system_version", None)):
        return {"error": "printed_number_unavailable",
                "why": ("Printed numbers require Books 8.5.56.1381 or newer. Give the "
                        "register and number (IVVc:286) or the number and transaction date.")}
    for form, expected in _printed_forms(number):
        left = _remaining(deadline)
        if allowance is not None and next(allowance, None) is None:
            return None
        response = session.sub_action("getreporttransaction", number=form, timeout=left)
        try:
            reply = response.json() if response.status == 200 else None
        except ValueError:
            break
        if not isinstance(reply, dict):
            break
        error = reply.get("error")
        if error == "notfound" and "trid" not in reply:
            continue
        if error == "noaccess":
            return {"error": error, "why": "You do not have access to this transaction."}
        if error == "blocked":
            return {"error": error, "why": "This transaction includes an account you may not see."}
        trid = reply.get("trid")
        if not error and isinstance(trid, str) and re.fullmatch(r"[0-9]+/[0-9]+", trid):
            identity = trid.split("/")
            if expected is None or identity[0] == expected:
                return identity
            continue            # here the prefix means something else
        break
    else:
        why = ("Books could not find this transaction. Check the printed number and fiscal year."
               if expected else "Give the number exactly as printed in the Books user's language.")
        return {"error": "notfound", "why": why}
    return {"error": "erp_refused", "why": "Books could not resolve the printed transaction number."}


def _fetch(session, register: str, key: str, number: str, sub: Optional[str] = None,
           date: str = "", timeout=60.0, *, with_notes=False):
    """Every record the key matches, or an error dict when the ERP refused the call.

    More than one record means the key does not identify one on its own, which is the caller's
    problem to resolve and not ours to guess at. The error dict matters as much: reading a
    non-200 as "no such document" told the user a document did not exist when the truth was
    that the ERP had rejected the key — `sort=Number` on TRVc is 422, and every lookup of a
    transaction reported not_found because of it.
    """
    range_key = RANGE_KEY.get(register)
    direct = register == "TRVc" and not date
    if direct:
        response = session.rest_get(f"/{register}/{sub}/{quote(number, safe='')}", timeout=timeout)
    else:
        params = ({"sort": range_key, "range": "%s:%s" % (date, date), "filter.%s" % key: number}
                  if range_key else {"sort": key, "range": number})
        if with_notes:
            params["get_links"] = 1
            deadline = time.monotonic() + timeout
        response = session.rest_get("/%s" % register, timeout=timeout, **params, limit=FETCH_LIMIT)
        if with_notes and response.status in (400, 422) and re.search(rb"\bget_links\b", response.body, re.I):
            with_notes = False
            params.pop("get_links")
            response = session.rest_get("/%s" % register, timeout=_remaining(deadline), **params, limit=FETCH_LIMIT)
    status = getattr(response, "status", 200)
    if direct and status == 404:
        return []
    if status in (401, 403):
        return {"error": "erp_refused", "status": status, "why": records.NO_REGISTER_RIGHT}
    if status >= 400 or (direct and status != 200):
        return {"error": "erp_refused", "status": status,
                "why": ("the ERP answered %s reading %s. That is the register refusing the "
                        "lookup, not a document that does not exist." % (status, register))}
    body = response.body
    text = body.decode("utf-8", "replace") if isinstance(body, (bytes, bytearray)) else str(body)
    docs = []
    for inner in re.findall(r"<%s\b[^>]*>(.*?)</%s>" % (register, register), text, re.S):
        header = {k: _unescape(v.strip()) for k, v in _FIELD.findall(inner.split("<rows", 1)[0])
                  if v.strip() and not (k == "PONr" and v.strip() in ("0", "-1"))}          # made without a purchase order
        rows, line_refs = [], []
        for place, (attrs, chunk) in enumerate(
                re.findall(r"<row\b([^>]*)>(.*?)</row>", inner, re.S)):
            row = {k: _unescape(v.strip()) for k, v in _FIELD.findall(chunk)
                   if v.strip() and any(k == f for f, _l, _t in ROW_COLUMNS)}
            line_refs += [(_LINE_LINKS[register][k], v.strip()) for k, v in _FIELD.findall(chunk)
                          if k in _LINE_LINKS.get(register, {})]
            if row:
                # The line number plan_record_change takes: the row's own rownumber + 1, so a
                # blank row skipped here does not shift the numbers after it.
                number = re.search(r"""rownumber=['"](\d+)['"]""", attrs)
                row["line"] = (int(number.group(1)) if number else place) + 1
                rows.append(row)
        docs.append({"header": header, "rows": rows, "line_refs": line_refs,
                     "card_reply": response if with_notes else None})
    if not docs and reply_problems(body, structured=True):
        return {"error": "erp_refused", "status": status,
                "why": "Excellent Books returned an error reading %s." % register}
    return docs


def _card_fields(register: str, header: dict) -> dict:
    """A card's own fields. Its notes come with links=true, read by card_notes."""
    skip = {"UUID", "ServerSequence", "SyncFlags", *card_notes.fields_for(register)}
    (fields,), _hidden = privacy.strip_secret_fields(
        [{k: card_notes.mask(v) for k, v in header.items() if k not in skip}], register=register)
    return fields


def _party(header: dict, key: str = "") -> tuple:
    if key in CARD_KEYS:
        return "", "", ""        # an address on a warehouse card is no customer
    for code_field, name_field, label in PARTIES:
        if header.get(code_field) or header.get(name_field):
            return header.get(code_field, ""), header.get(name_field, ""), label
    return "", "", ""


def _is_credit_note(register: str, header: dict) -> bool:
    return register.casefold() == "ivvc" and header.get("InvType") == "3"


def _summary(register: str, key: str, doc: dict) -> dict:
    """What the model reads; the page is for the person."""
    header = doc["header"]
    code, name, _label = _party(header, key)
    total = next((_number(header[f]) for f in GRAND_TOTALS if header.get(f)), None)
    line_count = doc.get("line_count", len(doc["rows"]))
    summary = {"register": register, "number": header.get(key), "party_code": code, "party": name,
               "date": header.get("InvDate") or header.get("OrdDate") or header.get("TransDate"),
               "total": total, "line_count": line_count,
               "header": _card_fields(register, header) if key in CARD_KEYS else {
                          k: v for k, v in header.items()
                          if k in HEADER_LABELS or k == key
                          or k in dict((f, l) for f, l in TOTALS)},
               "rows": doc["rows"]}
    if _is_credit_note(register, header):
        summary["kind"] = "Credit note"
    sub_key = SUB_KEYS.get(register)
    if sub_key:
        summary["sub_system"] = header.get(sub_key)
        if "printed_number" in doc:
            summary["printed_number"] = doc["printed_number"]
    if line_count > len(doc["rows"]):
        summary["lines_omitted"] = line_count - len(doc["rows"])
    return summary


# -- formatting --------------------------------------------------------------------------------

def eur(value, *, unit_price=False) -> str:
    """Estonian money with two decimals, or more on a unit price."""
    try:
        amount = float(value)
    except (TypeError, ValueError):
        return "" if value is None else str(value)
    whole, _, frac = ("%.2f" % abs(amount)).partition(".")
    if unit_price and re.fullmatch(r"[+-]?\d+\.\d{3,}", str(value)):
        whole, frac = str(value).lstrip("+-").split(".")
    grouped = ""
    while len(whole) > 3:
        grouped = " " + whole[-3:] + grouped
        whole = whole[:-3]
    return ("-" if amount < 0 else "") + whole + grouped + "," + frac


def _number(value) -> Optional[float]:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _qty(value) -> str:
    number = _number(value)
    if number is None:
        return "" if value is None else str(value)
    return str(int(number)) if number == int(number) else ("%g" % number)


def _escape(text) -> str:
    return (str("" if text is None else text).replace("&", "&amp;")
            .replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;"))


# -- the page ----------------------------------------------------------------------------------

_CSS = """
:root{--paper:#eef1f4;--sheet:#fff;--ink:#15191f;--soft:#4d5765;--faint:#7a8490;--rule:#dbe0e7;
--strong:#aeb7c2;--accent:#14556e;--tint:#eaf1f5;--head:#f3f6f8}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--paper:#0d1115;--sheet:#151b21;
--ink:#e8edf2;--soft:#9fabb8;--faint:#76828f;--rule:#27313a;--strong:#3c4956;--accent:#6fb6d2;
--tint:#16303b;--head:#1b232b}}
:root[data-theme=dark]{--paper:#0d1115;--sheet:#151b21;--ink:#e8edf2;--soft:#9fabb8;
--faint:#76828f;--rule:#27313a;--strong:#3c4956;--accent:#6fb6d2;--tint:#16303b;--head:#1b232b}
.ebdoc-page,.ebdoc-page *{box-sizing:border-box}
.ebdoc-page{background:var(--paper);color:var(--ink);padding:16px;display:flex;
flex-direction:column;gap:18px;font:14px/1.45 "Segoe UI",system-ui,-apple-system,sans-serif}
.ebdoc{background:var(--sheet);border:1px solid var(--strong);max-width:60rem;width:100%;
margin:0 auto;display:flex;flex-direction:column}
.ebdoc-bar{display:flex;flex-wrap:wrap;gap:8px 20px;align-items:baseline;
padding:12px 16px;border-bottom:1px solid var(--strong);background:var(--head)}
.ebdoc-bar .kind{font-size:.68rem;letter-spacing:.14em;text-transform:uppercase;
color:var(--accent);font-weight:700}
.ebdoc-bar .nr{font-size:1.5rem;font-weight:600;font-variant-numeric:tabular-nums}
.ebdoc-bar .who{margin-left:auto;text-align:right;color:var(--soft);font-size:.9rem}
.ebdoc-bar .who b{color:var(--ink);font-weight:600}
.ebdoc-fields{display:grid;grid-template-columns:repeat(auto-fit,minmax(13rem,1fr));
gap:2px 18px;padding:12px 16px;border-bottom:1px solid var(--rule)}
.ebdoc-fields div{display:flex;gap:10px;align-items:baseline;
border-bottom:1px dotted var(--rule);padding:3px 0}
.ebdoc-fields dt{color:var(--soft);font-size:.82rem;min-width:8.5rem}
.ebdoc-fields dd{margin:0;font-variant-numeric:tabular-nums}
.ebdoc-grid{overflow-x:auto}
.ebdoc table{border-collapse:collapse;width:100%;min-width:34rem}
.ebdoc thead th{background:var(--tint);font-size:.68rem;letter-spacing:.08em;
text-transform:uppercase;color:var(--soft);font-weight:700;text-align:left;padding:7px 10px;
border-bottom:1px solid var(--strong);white-space:nowrap}
.ebdoc td{padding:5px 10px;border-bottom:1px solid var(--rule);vertical-align:top}
.ebdoc th.r,.ebdoc td.r{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.ebdoc td.rownr{color:var(--faint);text-align:right;width:2.4rem;
font-variant-numeric:tabular-nums}
.ebdoc td.more{color:var(--faint);font-style:italic}
.ebdoc th.rownr{width:2.4rem}
.ebdoc td.code{color:var(--accent);font-weight:500;white-space:nowrap;
font-variant-numeric:tabular-nums}
.ebdoc-sums{display:flex;justify-content:flex-end;padding:12px 16px;
border-top:1px solid var(--strong)}
.ebdoc-sums dl{display:grid;grid-template-columns:auto auto;gap:4px 24px;margin:0;
min-width:16rem}
.ebdoc-sums dt{color:var(--soft);font-size:.86rem}
.ebdoc-sums dd{margin:0;text-align:right;font-variant-numeric:tabular-nums}
.ebdoc-sums .grand dt,.ebdoc-sums .grand dd{font-weight:700;font-size:1.05rem;
border-top:1px solid var(--strong);padding-top:5px;margin-top:2px}
.ebdoc-sums .grand{display:contents}
.ebdoc-foot{padding:8px 16px;color:var(--faint);font-size:.76rem;
border-top:1px solid var(--rule)}
"""


def render(register: str, docs: list, key: str | None = None) -> str:
    key = key or _document_key(register)
    return "\n".join(["<style>%s</style>" % _CSS, '<div class="ebdoc-page">']
                     + [_one(register, d, key) for d in docs] + ["</div>"])


def _one(register: str, doc: dict, key: str) -> str:
    header, rows = doc["header"], doc["rows"]
    line_count = doc.get("line_count", len(rows))
    kind_et, kind_en = (("Kreeditarve", "Credit note") if _is_credit_note(register, header)
                        else KINDS.get(register, (register, register)))
    code, name, party_label = _party(header, key)
    if key in CARD_KEYS:
        name = card_notes.mask(header.get("Name") or header.get("Comment", ""))

    out = ['<article class="ebdoc">']
    out.append('<div class="ebdoc-bar"><span class="kind">%s</span>'
               '<span class="nr">%s</span>%s</div>'
               % (_escape(kind_et), _escape(header.get(key, "")),
                  ('<span class="who">%s<br><b>%s</b> %s</span>'
                   % (_escape(party_label), _escape(name), _escape(code))) if (name or code) else ""))

    fields = []
    for field in HEADER_ORDER:
        value = header.get(field)
        if not value:
            continue
        if field == "OKFlag":
            value = _OK.get(value, value)
        elif field == "IntYc":
            register_of = _register_of(value)
            value = "%s (%s)" % (value, register_of) if register_of else value
        label = REGISTER_LABELS.get((register, field), HEADER_LABELS[field])
        fields.append("<div><dt>%s</dt><dd>%s</dd></div>" % (_escape(label), _escape(value)))
    if fields:
        out.append('<dl class="ebdoc-fields">%s</dl>' % "".join(fields))

    columns = [c for c in ROW_COLUMNS if any(r.get(c[0]) for r in rows)]
    if columns:
        head = "".join('<th class="%s">%s</th>' % ("r" if kind in ("money", "qty") else "",
                                                   _escape(label))
                       for _f, label, kind in columns)
        body = []
        for index, row in enumerate(rows, 1):
            cells = ['<td class="rownr">%d</td>' % row.get("line", index)]
            for field, _label, kind in columns:
                value = row.get(field, "")
                if kind == "money":
                    cells.append('<td class="r">%s</td>' % _escape(eur(value, unit_price=field == "Price")))
                elif kind == "qty":
                    cells.append('<td class="r">%s</td>' % _escape(value if field == "Quant" else _qty(value)))
                elif kind == "code":
                    cells.append('<td class="code">%s</td>' % _escape(value))
                else:
                    cells.append("<td>%s</td>" % _escape(value))
            body.append("<tr>%s</tr>" % "".join(cells))
        omitted = line_count - len(rows)
        if omitted > 0:
            body.append('<tr><td class="rownr"></td><td class="more" colspan="%d">'
                        "… ja veel %d rida</td></tr>" % (len(columns), omitted))
        out.append('<div class="ebdoc-grid"><table><thead><tr><th class="rownr"></th>%s</tr>'
                   "</thead><tbody>%s</tbody></table></div>" % (head, "".join(body)))

    sums, seen_grand = [], False
    for field, label in TOTALS:
        if not header.get(field) or (label == "KOKKU" and seen_grand):
            continue
        grand = label == "KOKKU"
        seen_grand = seen_grand or grand
        sums.append('<div class="%s"><dt>%s</dt><dd>%s</dd></div>'
                    % ("grand" if grand else "", _escape(label), _escape(eur(header[field]))))
    if sums:
        out.append('<div class="ebdoc-sums"><dl>%s</dl></div>' % "".join(sums))

    out.append('<div class="ebdoc-foot">%s · %s · %d rida · Excellent Books</div>'
               % (_escape(register), _escape(kind_en), line_count))
    out.append("</article>")
    return "".join(out)
