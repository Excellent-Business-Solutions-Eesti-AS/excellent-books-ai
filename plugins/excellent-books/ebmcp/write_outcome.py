"""What a write's outcome is: one set of rules under every executor (changes.py, receipts.py for
receipts and items, contacts.py).

Settled in the Task 6-9 reviews and their re-check (2026-11-17):

- A write stopped before any HTTP (`erp.NotSent`: the gate refused it, or the login before it
  failed) is `not_attempted`. Any other failure while sending is a lost reply, `unverified`: it
  may have landed, so it is never "not created".
- A read whose answer cannot be trusted - no reply, an HTTP error, or an HTTP 200 with an error
  or an empty result outside a Books data document - is `ReadFailed`. It cannot establish absence,
  a free code or zero stock. An unread read-back makes its writes `unverified`.
- A create is ours only when the read-back shows its code AND its name. Books answers HTTP 200
  "Already registered" for a code that exists, stores nothing and echoes the rejected values
  (measured on CUVc), so neither the reply nor the code alone proves it.
- Every planned write ends in exactly one bucket (`Outcomes`), keyed by its place in the
  approved envelope, so two roles on one contact never merge into one result.
"""
from __future__ import annotations

import re
from typing import Optional
from xml.etree import ElementTree

from . import erp

NOT_ATTEMPTED = "not_attempted"
UNVERIFIED = "unverified"
SAVED = "saved"
ALREADY_ATTACHED = "already_attached"
ATTACHMENT_OUTCOMES = (SAVED, ALREADY_ATTACHED, UNVERIFIED, NOT_ATTEMPTED)
CREATED = "created"
ABSENT = "absent"
# Books returned a recognized refusal. Only sequence proof confirms that nothing was saved.
REFUSED = "refused"
WRITE_SEQUENCE_PROOF = "write_sequence"
MESSAGE_PROOF = "message"
READ_BACK_PROOF = "read_back"          # an existing record, read back exactly as it was before the write
PROVEN = (WRITE_SEQUENCE_PROOF, READ_BACK_PROOF)

NOT_SENT = "The approval did not cover this write, so nothing was sent. Plan it again."
NOT_LOGGED_IN = ("Excellent Books could not be logged in to before this write, so nothing was "
                 "sent. Try again.")

# Meanings and next steps from docs/2026-11-16-write-recipes.md. Several codes are Books' general
# messages (1053 "Enter date", 1142 "wrong date", 1010 "Account missing"), so the measured
# meaning is keyed by (code, field) and any other field gets the code's general sentence, with
# the field named when Books names one (Task 22 gate, opus C SF3 and N6). 1120 ("code not in
# use") stays unlisted: Kaupo 2026-11-18, not measured as a write refusal sentence.
# 1985 (Task 22 gate, opus C SF5): an OK posts stock value and cannot be undone here, and the
# earlier receipts may wait for someone else's prices; the count of them is left out on purpose.
# Sol re-check (SF5 PARTLY): OKing them through the connector is not offered at all; they can be
# someone else's receipts waiting for prices.
_CHRONOLOGY = ("Books keeps stock in date order: earlier goods receipts are waiting for OK. "
               "Check and confirm them in Excellent Books: they may be waiting for prices or an "
               "invoice, and an OK cannot be undone through this connector.")
# Where a valid value for a required field is read (Sol document-plan review 2026-12-02 MUST 1,
# registers read on pkorea 2026-12-03: PDVc Code/pdComment, AccVc AccNumber/Comment).
FIELD_SOURCES = {"custcode": 'a contact code from find_records(register="CUVc", sort="Code")',
                 "artcode": 'an item code from find_records(register="INVc", sort="Code")',
                 "paydeal": 'a payment term code from find_records(register="PDVc", sort="Code")',
                 "accnumber": 'an account number from find_records(register="AccVc", sort="AccNumber")',
                 "vecode": 'a supplier code from find_records(register="CUVc", sort="Code")',
                 "acttype": 'an activity type code from find_records(register="ActTypeVc", sort="Code")',
                 "itemgroup": 'an item group from find_records(register="ITVc", sort="Code")',
                 "plcode": 'a price list code from find_records(register="PLDefVc", sort="Code")',
                 "object": 'an object code from find_records(register="ObjVc", sort="Code")',
                 # Persons (UserVc) are never read here (privacy.is_blocked): earlier claims name them.
                 "person": ('the person code as in Books, e.g. from earlier expense claims: '
                            'find_records(register="ExpVc", sort="Person", group_by="Person")')}
BOOKS_REFUSALS = {
    "1985": _CHRONOLOGY,
    "1256": "Books needs a payment term. Choose one for this document, %s." % FIELD_SOURCES["paydeal"],
    "1125": ("Books needs a customer code. Choose the customer for this document, %s."
             % FIELD_SOURCES["custcode"]),
    "1010": ("Books says an account is missing. Enter the account it asks for, %s."
             % FIELD_SOURCES["accnumber"]),
    "1011": "Books refused the transaction because its debits and credits are out of balance.",
    "1053": "Books needs a date that is missing. Enter the date Books asks for.",
    "1557": ("Books needs a document number from a series that covers this date. Check the "
             "series in Books and choose a number from it."),
    "1142": "Books did not accept a date. Check the dates of this document.",
    "1202": "Books needs the payment ordered before it can be reconciled. Order it in Excellent Books first.",
    "1102": "Books refused this change to a confirmed record. Check in Books how to correct it.",
    # Books' own message 1547 is "Already registered" on every register (ERA message codes); kept
    # here because hosted mode withholds Books' wording (Sol re-check of 2d2e8d3a).
    "1547": ("Books says this is already registered, a duplicate: for example a supplier's "
             "invoice number entered before. Check whether this is entered already."),
    # Incoming payments, measured on pkorea 2026-12-03 (write recipes section 8c).
    "20852": "Books did not accept a date: it is before the date of the document it refers to.",
    "1289": ("A payment line without an invoice is a prepayment: give the sales order it is for "
             "(OrderNr), or a prepayment number (CUPNr) with its VAT code (VATCode)."),
    "1252": "Books did not find the order this refers to. Check the order number.",
}
# Measured on the OrdRow reference row (write recipes section 20). The planner checks
# these conditions itself for the header-only CredInv route.
CREDIT_REFERENCE_REFUSALS = {
    "2072": "The invoice in CredInv must be approved in Excellent Books before it can be credited.",
    "1119": "Books did not find the invoice to credit. Give its invoice number in CredInv.",
    "1218": "The invoice in CredInv belongs to another customer. Use the same CustCode as the invoice.",
}

FISCAL_YEAR_REFUSAL = ("Books puts no entry outside its fiscal years: the date is in no fiscal "
                       "year this company has (Nominal Ledger, Fiscal Years). Use a date inside "
                       "one, or add the year in Excellent Books first.")

# With the field Books names: the measured meaning on its own field, else the general one.
FIELD_REFUSALS = {
    ("1010", "AccNumber"): ("A line is missing an account. Enter the account on that line, %s."
                            % FIELD_SOURCES["accnumber"]),
    ("1053", "PayDate"): "Books needs the payment date. Enter the date of the payment.",
    ("1547", "DocNr"): ("This receipt is already on an expense claim: Books knows its number. Find that claim "
                        "before you enter the receipt again."),
    ("1142", "ValidUntilDate"): ("Books did not accept the quotation's valid-until date. A "
                                 "quotation whose valid-until date was set through the API "
                                 "(it shows like 2027-01-31) takes no change through the API: "
                                 "make this change, or set the date, in Excellent Books itself."),
    ("1102", "OKFlag"): ("Books refused to undo the confirmation. Check in Books how to correct "
                         "the record."),
    ("20852", "InvoiceNr"): ("The payment is dated before the invoice date. Use the day the money "
                             "arrived (TransDate), which cannot be before the invoice date."),
    # A payment line's customer comes from its invoice: an invoice Books cannot pay (not OK'd,
    # or no such number) answers 1120 on the line's CustCode.
    ("1120", "CustCode"): ("Books did not find the customer of this payment line. On an invoice "
                           "line it comes from the invoice: that invoice is not an approved sales "
                           "invoice with an amount to pay; check the number against the open "
                           'invoices, find_records(register="ARVc", sort="InvoiceNr"). On a '
                           "prepayment line, check the customer code."),
    ("1252", "CUPNr"): ("This company uses sales order numbers as prepayment numbers: give an "
                        "existing sales order as OrderNr instead."),
    # Expense claims (ExpVc), measured on pkorea 2026-12-03 (write recipes section 13); only in
    # the measured form (Sol review of a253c403: by code alone they would mislead elsewhere).
    ("2130", "SerNr"): ("Books cannot confirm this: the person's card has no account it needs "
                        "(for an expense claim, the claim account). Set it on the person's card "
                        "in Excellent Books, then confirm again."),
    ("1028", "Person"): "Books does not know this person code. Give %s." % FIELD_SOURCES["person"],
    ("1075", "SerNr"): FISCAL_YEAR_REFUSAL,  # approving a claim, write recipes section 21
    ("1058", "VATCode"): ("Books needs a VAT code (VATCode) on this line. On a prepayment it is "
                          "the VAT code of the sale the prepayment is for."),
    # A quotation line with an item code Books does not have (pkorea 2026-12-03).
    ("1120", "ArtCode"): ("Books does not know the item code on this line. Use %s."
                          % FIELD_SOURCES["artcode"]),
    # Sales invoice lines, measured on pkorea 2026-12-03 (write recipes section 15).
    ("1574", "Quant"): ("Books takes no negative quantity on this line. A credit note takes "
                        "positive quantities. Plan it in IVVc with InvType 3 and the invoice "
                        "number in CredInv, or use Create Credit Note from the original invoice."),
    **{(code, field): why for code, why in CREDIT_REFERENCE_REFUSALS.items()
       for field in ("OrdRow", "CredInv")},
    ("2210", "ArtCode"): ("This company needs an item code on every line with a quantity or a "
                          "price. Use %s. A line with only a text (Spec) needs no item."
                          % FIELD_SOURCES["artcode"]),
    ("1120", "VATCode"): ("Books does not know the VAT code on this line. Use a VAT code this "
                          "company has, as on its earlier documents; on an item line, leave "
                          "VATCode out and Books takes the item's own."),
    # Purchase invoices booked to accounts, measured on pkorea 2026-12-03 (write recipes section 16).
    ("1007", "AccNumber"): ("Books does not know the account on this line. Use %s."
                            % FIELD_SOURCES["accnumber"]),
    ("1120", "VECode"): ("Books does not know this supplier code. Choose the supplier, %s."
                         % FIELD_SOURCES["vecode"]),
    # Confirming a purchase invoice, measured on pkorea 2026-12-26 (write recipes section 24).
    ("20872", "VECode"): ("Books refuses this because the supplier is closed. Check the supplier's contact card in "
                          "Excellent Books."),
    ("20869", "VECode"): ("Books refuses this because the supplier is on hold. Find out who put the supplier on hold."),
    ("1030", "PayVal"): ("Books refuses this because the document has no amounts and there is nothing to post. Enter the "
                         "amounts on its rows first."),
    # Confirming a goods receipt, measured on pkorea 2026-12-26 (write recipes section 26).
    ("1265", "VECode"): ("Books refuses this because the supplier is closed or on hold. Check the supplier's contact card in "
                         "Excellent Books."),
    ("1266", "ArtCode"): "Books refuses this because the item is closed. Check the item card in Excellent Books.",
    ("26200", "TransDate"): ("Books refuses this date because there is a later stock record of the same item. Use a later date, or "
                             "check the history of the item in Excellent Books."),
    # Contacts and items, measured on pkorea 2026-12-03 (write recipes section 17).
    ("1256", "PayDeal"): ("Books needs a payment term it knows. Choose one, %s."
                          % FIELD_SOURCES["paydeal"]),
    ("1501432", "RegNr1"): ("This company asks for a registration number (RegNr1) on a company "
                            "contact. Add the company's registration number; a private person "
                            "needs none."),
    ("1582", "CurncyCode"): ("Books does not know this currency code. Use a currency this company "
                             "has, as on its earlier documents (for example EUR or USD)."),
    ("30229", "eMail"): ("Books did not accept the e-mail address. Give one address, like "
                         "name@example.com."),
    ("1120", "CountryCode"): ("Books does not know this country code. Use a country code from "
                              "Books' own country list (for example EE, LV or FI)."),
    ("1120", "Group"): "Books does not know this group code. For an item, use %s." % (
        FIELD_SOURCES["itemgroup"]),
    ("1951", "VATCode"): ("Books says the VAT code is missing or one it does not know. Use a VAT "
                          "code this company has, as on its earlier documents or items."),
    # Prices and price lists, measured on pkorea 2026-12-04 (write recipes section 18).
    ("1120", "PLCode"): ("Books does not know this price list code. Use %s, or plan the new "
                         "price list first." % FIELD_SOURCES["plcode"]),
    ("25601", "CustCode"): ("Books does not know this customer code. Choose the customer, %s."
                            % FIELD_SOURCES["custcode"]),
    ("1931", "SalesAcc"): ("Books does not know this sales account. Use %s."
                           % FIELD_SOURCES["accnumber"]),
    ("1290", "PLReplCode"): ("Books does not know the price list named in PLReplCode. Use %s."
                             % FIELD_SOURCES["plcode"]),
    ("1058", "PLReplCode"): ("A price list with dates replaces another price list during those "
                             "dates: give that list's code as PLReplCode, %s."
                             % FIELD_SOURCES["plcode"]),
    ("43020", "StartDate"): "The start date is after the end date. Give the dates in order.",
    # Journal entries, measured on pkorea 2026-12-04 (write recipes section 19).
    ("1075", "Number"): FISCAL_YEAR_REFUSAL,
    ("1043", "Objects"): ("Books does not know this object on the line. Use %s."
                          % FIELD_SOURCES["object"]),
    ("1545", "Code"): ("Books says this code is already in use (a price list code holds one "
                       "list, whatever its dates). Use another code, or change the existing one."),
    # Activities, measured on pkorea 2026-12-04.
    ("2242", "EndTime"): ("The end time is before the start time. Give an end time after StartTime, "
                         "or leave it out."),
    ("1058", "EndDate"): ("Books needs an end date (EndDate) on or after the start date (TransDate); "
                         "it answers this when the end date is before the start."),
    ("1028", "MainPersons"): ("Books does not know this person code. Give the person's code as "
                             "Excellent Books has it (for example from earlier activities: "
                             "find_records on ActVc grouped by MainPersons)."),
    ("1969", "ActType"): ("Books does not know this activity type. Use a code from ActTypeVc "
                         "(find_records on ActTypeVc)."),
}
# A line's meaning only when Books names the row (Sol re-check, SF3 PARTLY; measured:
# `<error code='1010' row='0' field='AccNumber'/>`); without one the field is named instead.
LINE_REFUSALS = {("1010", "AccNumber"), ("1120", "CustCode"), ("1120", "ArtCode"),
                 ("1574", "Quant"), ("2210", "ArtCode"), ("1120", "VATCode"),
                 ("1007", "AccNumber")} | {(code, "OrdRow") for code in CREDIT_REFERENCE_REFUSALS}
# The same code on the header, where Books names no row (measured on pkorea 2026-12-03: an order
# or a quotation for a customer code Books does not have).
HEADER_REFUSALS = {
    ("1120", "CustCode"): ("Books does not know this customer code. Choose the customer, %s."
                           % FIELD_SOURCES["custcode"]),
    # A price names its item on the header (pkorea 2026-12-04).
    ("1120", "ArtCode"): "Books does not know this item code. Use %s." % FIELD_SOURCES["artcode"],
}
NAMED_FIELD = {"1010": ("Books needs an account in %%s. Enter that account, %s."
                        % FIELD_SOURCES["accnumber"]),
               "1053": "Books needs a date in %s. Enter that date.",
               "1142": "Books did not accept the date in %s. Check that date."}
_FIELD_NAME = re.compile(r"^[A-Za-z][A-Za-z0-9_]{0,40}$")


# A write the user's access rights refuse (Task 21; docs/probes/2026-11-P1-P2.md). Measured on
# pkorea 2026-11-18: a purchase invoice POSTed by a user whose access group has that module off
# answered HTTP 401 with an EMPTY body, again after a fresh login, and the server log shows it
# was never processed; a read refused by rights answers 405 with one `<error description=...>`
# element and nothing else.
# Decided (Kaupo 2026-11-18, Task 22 gate, Sol MUST and SHOULD): an empty 401 cannot prove that
# nothing was saved (an expired session or a proxy answers the same), so it stays `unverified`
# with ACCESS_UNCLEAR. Only a 403/405 whose whole body is one <error> whose description says "not
# allowed" (any case, at most ACCESS_TEXT_MAX characters) is `refused`, and only that description
# is passed on: no other error text is copied into the result.
ACCESS_REFUSED = ("Excellent Books refused this: your user's access rights do not allow it. "
                  "Books normally saves nothing in this case, but this connector could not confirm "
                  "it: check in Excellent Books before trying again.")
CHANGED_AFTER_WRITE = ("Books or another user changed these fields after the write: %s; "
                       "check them in Books.")
ACCESS_UNCLEAR = ("Excellent Books answered with an access error (HTTP 401, no text), so usually "
                  "your user's rights do not allow this. Whether anything was saved is not "
                  "known: check in Excellent Books before trying again.")
ACCESS_TEXT_MAX = 200
_ACCESS_ERROR = re.compile(r"\s*<error description='([^'<>]+)'>\s*</error>\s*")


def _text(body) -> str:
    return body.decode("utf-8", "replace") if isinstance(body, (bytes, bytearray)) else (body or "")


# Books' measured denials are a few plain words ("the resource api is not allowed"). Anything
# else in the description (a digit, `=`, `-`, `/`, a word long enough to be a token) could be an
# echoed secret, and the outcome is stored for the approval page: the refusal then stands in our
# fixed words only (Phase 0 gate, parked privacy SHOULD 2).
_PLAIN_WORDS = re.compile(r"[^\W\d_]{1,12}(?:[ ,.:;']+[^\W\d_]{1,12})*[.!]?")


def access_refusal(status: int, body) -> Optional[list]:
    """Books' words (`erp_said`) when the reply is the allowlisted access refusal, else None.
    An empty list: the refusal, with words that are not passed on."""
    found = _ACCESS_ERROR.fullmatch(_text(body)) if status in (403, 405) else None
    if not found:
        return None
    description = erp.unescape(found.group(1))
    if "not allowed" not in description.casefold() or len(description) > ACCESS_TEXT_MAX:
        return None
    if erp.withholds_books_wording():
        # Hosted and plugin mode: the same code/field/row-only rule as every other Books reply (Sol re-check of
        # eadb7c1, B3); plain words can still name a user or echo a session.
        return erp.reply_problems(body)
    if not _PLAIN_WORDS.fullmatch(description.strip()):
        return []
    return [{"description": description}]


def access_unclear(status: int, body) -> bool:
    """An empty HTTP 401 on a write: usually the user's rights, never proof of nothing saved."""
    return status == 401 and not _text(body).strip()


class ReadFailed(erp.ErpError):
    """A read whose answer cannot be trusted; its text says why (HTTP status or the ERP error)."""


def send_failure(exc: BaseException) -> str:
    """The outcome of an exception raised while sending one approved write."""
    return NOT_ATTEMPTED if isinstance(exc, erp.NotSent) else UNVERIFIED


def has_unverified_attachment(result: dict) -> bool:
    return any(f["outcome"] == UNVERIFIED for f in result.get("attachments", ()))


def attachment_status(counts: dict) -> str:
    """Overall status for a file-only plan. A mixed plan keeps the record's own status."""
    if counts["attach_unverified"]:
        return UNVERIFIED
    if counts["attach_saved"]:
        return "updated"
    if counts["attach_not_attempted"]:
        return NOT_ATTEMPTED
    return ALREADY_ATTACHED


def attachment_counts(result: dict) -> dict:
    """Only total Books KB and fixed outcome counts may leave the apply result for logs."""
    entries = result.get("attachments")
    if not entries or result.get("already_applied") or result.get("replayed"):
        return {}
    return {"attach_kb": sum(entry["kb"] for entry in entries),
            **{"attach_" + bucket: sum(entry["outcome"] == bucket for entry in entries)
               for bucket in ATTACHMENT_OUTCOMES}}


def connection_loss(exc: erp.WriteConnectionLost) -> dict:
    return {"why": str(exc), "books_answering": exc.books_answering}


# Per record: in a batch an earlier record may have been sent (Sol review of 0ab49a7, MUST).
REST_API_OFF = erp.REST_API_NOT_ALLOWED + " This was not sent."


def before_write_why(exc: BaseException, default: str) -> str:
    """What to say when a read BEFORE a write failed: the user's missing REST API right in its
    own words (a cached session logged in again; Phase 0 gate item 4), else `default`."""
    seen = set()
    while exc is not None and id(exc) not in seen:
        if isinstance(exc, erp.ConnectorBlocked):
            return str(exc) + " This was not sent."
        if isinstance(exc, erp.RestApiNotAllowed):
            return REST_API_OFF
        seen.add(id(exc))
        exc = exc.__cause__        # explicit chains only: never an unrelated earlier error
    return default


def not_sent_why(exc: BaseException) -> str:
    """What to tell the person about a write that was `not_attempted`."""
    if isinstance(exc, erp.UnapprovedWrite):
        return NOT_SENT
    if isinstance(exc, erp.WritePolicyRefused):
        return str(exc)
    if isinstance(exc.__cause__, erp.RestApiNotAllowed):
        return str(exc)            # the REST API is off for this user (Task 22 gate round 2)
    return NOT_LOGGED_IN


HOSTED_SAID = ("erp_said holds only Books' error codes and field names, not its wording: open "
               "the record in Excellent Books, or enter it there, to read Books' own message.")


def said_note(local: str, hosted_extra: str = "") -> str:
    """A note's sentence about erp_said. Hosted withholds Books' wording (erp.WITHHELD), so it
    must not claim erp_said explains what to fill in (Sol re-check of eadb7c1, SHOULD)."""
    return HOSTED_SAID + hosted_extra if erp.withholds_books_wording() else local


def refusal_explanations(problems: list) -> dict:
    """Optional result field to show beside the original Books reply."""
    explanations = {}
    for problem in problems:
        code = problem.get("error")
        field = str(problem.get("field") or "")
        field = field if _FIELD_NAME.match(field) else ""
        measured = FIELD_REFUSALS.get((code, field))
        if (code, field) in LINE_REFUSALS and not str(problem.get("row") or "").strip():
            measured = HEADER_REFUSALS.get((code, field))
        # 1120 and 1058 are explained only in their measured payment forms (FIELD_REFUSALS).
        if not (measured or code in BOOKS_REFUSALS):
            continue
        sentence = measured or (
            NAMED_FIELD[code] % field if field and code in NAMED_FIELD else BOOKS_REFUSALS[code])
        if sentence not in explanations.get(code, ""):
            explanations[code] = ("%s %s" % (explanations[code], sentence)
                                  if code in explanations else sentence)
    return {"erp_explanations": explanations} if explanations else {}


def add_refusal_facts(result, session, register, fields, said):
    from . import preview_texts, year_check

    codes = {p.get("error") for p in said}
    for fiscal, group in ((True, ("1075", "1047")), (False, ("1557", "1033"))):
        matching = [code for code in group if code in codes]
        if matching and (fact := year_check.refusal_fact(session, register, fields, fiscal)):
            answers = result.setdefault("erp_explanations", {})
            for code in matching:
                base = answers.get(code, FISCAL_YEAR_REFUSAL if fiscal else BOOKS_REFUSALS["1557"])
                answers[code] = base + " " + preview_texts.english_message(fact)
                result.setdefault("refusal_facts", {})[code] = fact


_DECLARATION = re.compile(r"^\s*<\?xml[^>]*\?>")


def server_sequence(body) -> Optional[str]:
    """The `sequence` on the <data> root of a complete Books document: its server-wide write
    counter. Parsed, never searched: a comment or a cut-off reply gives None (Sol review of
    24071fa6, MUST 2)."""
    text = _evidence_text(body)
    try:
        root = ElementTree.fromstring(text) if text is not None else None
    except (ElementTree.ParseError, LookupError, ValueError):
        return None
    sequence = root.get("sequence") if root is not None and root.tag == "data" else None
    return sequence if sequence and sequence.isdigit() else None


def is_refusal_shape(body) -> bool:
    """A create answer that is a refusal by its shape: a complete reply of top-level elements
    with no <data> element anywhere (no record) and at least one <error> with a code. Measured
    on pkorea 1377, 2026-12-03 (write recipes section 15): messages alone come with saved
    records too. A reply that does not parse is no refusal."""
    text = _evidence_text(body)
    if text is None:
        return False
    try:
        root = ElementTree.fromstring("<reply>%s</reply>" % _DECLARATION.sub("", text, 1))
    except (ElementTree.ParseError, LookupError, ValueError):
        return False
    if any(_local(element.tag) == "data" for element in root.iter()):
        return False
    # Only Books' own plain <error> counts; a namespaced one is someone else's.
    return any(element.tag == "error" and (element.get("code") or "").strip()
               for element in root)


def is_update_refusal(body) -> bool:
    """The same for a change of a record that exists: Books can wrap its messages and errors in a bare <data>
    (invoice 866, 2026-12-26). A <data> with an attribute or a record in it is no refusal."""
    if is_refusal_shape(body):
        return True
    text = _evidence_text(body)
    try:
        root = ElementTree.fromstring(text or "")
    except (ElementTree.ParseError, LookupError, ValueError):
        return False
    return (root.tag == "data" and not root.attrib and all(element.tag in ("message", "error") for element in root)
            and any(element.tag == "error" and (element.get("code") or "").strip() for element in root))


def _evidence_text(body) -> Optional[str]:
    """A reply as text for evidence: strict UTF-8 (a damaged byte is no evidence, Sol re-check
    of a68b191d), without a leading byte-order mark or blank space."""
    if isinstance(body, (bytes, bytearray)):
        try:
            body = bytes(body).decode("utf-8")
        except UnicodeDecodeError:
            return None
    return (body or "").lstrip("\ufeff \t\r\n")


def _local(tag) -> str:
    """An element's name without a namespace (Sol re-check of 4209d5a0)."""
    return str(tag).rsplit("}", 1)[-1]


def has_data_root(body) -> bool:
    """Only a complete Books data document can establish absence on a read."""
    try:
        return ElementTree.fromstring(body).tag == "data"
    except (ElementTree.ParseError, LookupError, ValueError):
        return False


def checked_records(response, register: str, lines: bool = False) -> list:
    """The records of a REST read, or ReadFailed.

    `lines=False`: `erp.list_records` (header fields); `lines=True`: `erp.records_with_lines`.
    An HTTP 200 whose body says `<error>` or `<message>` and holds no record of `register` is an
    ERP refusal, not an empty answer (changes._read_whole measured the shape first).
    """
    if response is None:
        raise ReadFailed("no reply")
    status = getattr(response, "status", 200)
    if status != 200:
        raise ReadFailed("HTTP %s" % status)
    body = getattr(response, "body", b"") or b""
    records = (erp.records_with_lines(body, register) if lines
               else erp.list_records(body, register))
    if not records:
        problems = erp.reply_problems(body)
        if problems:
            raise ReadFailed("Excellent Books answered with an error: %s" % problems)
        if not has_data_root(body):
            raise ReadFailed("Excellent Books did not return a data document.")
    return records


# The measured refusal, as an ALLOWLIST (Sol re-check 2026-11-18: a deny-list missed a record url
# on a message, a "saved" text, a url in the declaration). Anything outside it is no refusal.
_DECLARATIONS = ("<?xml version='1.0' encoding='UTF-8' standalone='yes'?>", "<?xml version='1.0'?>")
_ATTRIBUTES = r"""(?:\s+[A-Za-z_][A-Za-z0-9_]*\s*=\s*(?:'[^'<>&]*'|"[^"<>&]*"))*"""
# One refusal element, complete: <message .../> or <message ...></message> with nothing inside.
_REFUSAL = re.compile(r"\s*<(message|error)(%s)\s*(?:/>|>\s*</\1\s*>)" % _ATTRIBUTES)
_WRAPPER = re.compile(r"\s*<data\s*>")
_WRAPPER_END = re.compile(r"\s*</data\s*>")
_ATTRIBUTE = re.compile(r"""([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(?:'([^']*)'|"([^"]*)")""")
# The date refusal texts by the API user's language (measured: en, et).
REFUSAL_TEXTS = {"Erroneous date", "Vale kuupäev"}


def refused_on(status, reply, code: str, field: str, update: bool = False) -> bool:
    """Match the measured reply shape for a refusal of `field` with error `code`: HTTP status
    exactly 200, a strict UTF-8 reply that is one of the measured XML declarations (or none), then
    at most one <message> whose only attribute is `description` with a known refusal text, then
    one or more <error> elements whose attributes are only `code` = code, `field` = field and an
    empty `description`, and nothing else: no record, no url, no entity, no namespace, no text.
    A QTVc PATCH can wrap the refusal in a bare <data> (QTVc 83, 2026-11-18).
    Used for QTVc date fallbacks and the TRVc create refusal on DebVal. The caller checks the
    write sequence to establish that nothing was saved."""
    if status != 200:
        return False
    if isinstance(reply, (bytes, bytearray)):
        try:
            text = bytes(reply).decode("utf-8")
        except UnicodeDecodeError:
            return False
    else:
        text = str(reply or "")
    position = 0
    stripped = text.lstrip()
    for declaration in _DECLARATIONS:
        if stripped.startswith(declaration):
            position = len(text) - len(stripped) + len(declaration)
            break
    else:
        if stripped.startswith("<?"):
            return False
    journal_balance = (code, field) == ("1011", "DebVal")
    messages_allowed = {"Transaction out of Balance"} if journal_balance else REFUSAL_TEXTS
    wrapper = _WRAPPER.match(text, position) if update or journal_balance else None
    if wrapper:
        position = wrapper.end()
    messages = errors = 0
    while True:
        element = _REFUSAL.match(text, position)
        if not element:
            break
        found = _ATTRIBUTE.findall(element.group(2))
        attributes = {name: single or double for name, single, double in found}
        if len(attributes) != len(found):
            return False                                 # a repeated attribute
        if element.group(1) == "message":
            # The balance refusal is recognised by its code and field: its message is in the API
            # user's own language (measured in English only), and the shape check still holds.
            if (errors or messages or set(attributes) != {"description"}
                    or not (journal_balance or attributes["description"] in messages_allowed)):
                return False
            messages += 1
        else:
            # The balance refusal names its line too: row='1' (measured on pkorea 2026-12-02).
            allowed = {"code", "field", "description"} | ({"row"} if journal_balance else set())
            if (not {"code", "field"} <= set(attributes) <= allowed
                    or attributes.get("description", "") != ""
                    or (attributes["code"], attributes["field"]) != (code, field)):
                return False
            errors += 1
        position = element.end()
    if wrapper:
        closing = _WRAPPER_END.match(text, position)
        if not closing:
            return False
        position = closing.end()
    return errors > 0 and not text[position:].strip()


def _clean(value) -> str:
    return str(value or "").strip()


def judge_create(stored: Optional[dict], code: str, name: Optional[str],
                 code_field: str = "Code", name_field: str = "Name") -> tuple:
    """(CREATED | ABSENT | UNVERIFIED, the name stored under that code or None).

    `stored` is the record the read-back found for `code`, or None when a read that worked found
    nothing. `name=None` means the create named no name (a register without one): the code alone
    decides. A different stored code or name is UNVERIFIED: another user's record, or ours
    renamed, cannot be told apart, and calling it created invites nobody to look."""
    if stored is None:
        return ABSENT, None
    if _clean(stored.get(code_field)) != _clean(code):
        return UNVERIFIED, _clean(stored.get(name_field)) or None
    if name is not None and _clean(stored.get(name_field)) != _clean(name):
        return UNVERIFIED, _clean(stored.get(name_field))
    return CREATED, None


class Outcomes:
    """Each planned write in exactly one bucket.

    `put(key, bucket, entry)` places it; a second `put` for the same key MOVES it (a lost reply
    first held as unverified, then decided by the read-back). Keys are the write's place in the
    envelope, or ("plan", n) for what was refused before the plan was issued; the lists keep the
    order of each key's first `put`."""

    def __init__(self, buckets):
        self.buckets = tuple(buckets)
        self._at = {}

    def put(self, key, bucket: str, entry: dict) -> None:
        if bucket not in self.buckets:
            raise ValueError("unknown bucket %r" % bucket)
        self._at[key] = (bucket, entry)

    def bucket(self, key) -> Optional[str]:
        found = self._at.get(key)
        return found[0] if found else None

    def keys(self, bucket: str) -> list:
        return [key for key, (where, _) in self._at.items() if where == bucket]

    def lists(self) -> dict:
        out = {bucket: [] for bucket in self.buckets}
        for where, entry in self._at.values():
            out[where].append(entry)
        return out


def batch_audit_outcome(lists: dict, sent: bool, ok=(CREATED,),
                        failed=("not_found_after_create",)) -> str:
    """One audit word for a batch: `unverified` before anything else; nothing sent is `stopped`
    (something left unattempted) or `refused`; then `failed` when a bucket in `failed` holds
    anything, `ok` when one in `ok` does."""
    if lists.get(UNVERIFIED):
        return UNVERIFIED
    if not sent:
        return "stopped" if lists.get(NOT_ATTEMPTED) else "refused"
    if any(lists.get(bucket) for bucket in failed):
        return "failed"
    return "ok" if any(lists.get(bucket) for bucket in ok) else "failed"
