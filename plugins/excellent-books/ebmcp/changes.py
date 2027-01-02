"""Creating and changing any record the connector's ERP user may change, the way the Books AI
Chat does: `plan` writes nothing and returns a preview plus a single-use `plan_id`; `execute`
requires an Approved object, writes exactly that envelope and reads the record back.

Whose rights apply: the ERP user in `.env`. Books checks them on every call. What this module
adds is what no ERP right covers:

- registers that run the system are never written: every settings block (`*Block`), access and
  API registers, timed jobs and server control (a PATCH there can restart the server), job
  queues, logins and licences, histories, prepayments, and the registers Books keeps itself from
  the documents (`CLOSED` by name, `CLOSED_PATTERNS` by name pattern, `closed_reason`); nor a
  register that holds credentials (`privacy.is_explicitly_blocked`, shared secret patterns);
- a posting or state tick other than the register's approval (SentOKFlag, FinnishedFlag,
  UpdStockFlag, ClosedFlag, PrelBook...: `POSTING_TICK`) is refused in any value until measured;
- field names are checked against the session's field listing (`register_fields`), because
  Books silently ignores a name it does not know. No listing, no plan. Secret-named fields,
  system fields (UUID, ServerSequence, SyncFlags), packed matrices and the record's own key on
  an update are refused;
- document approval cannot be cleared and documents cannot be marked invalid. Setting an
  approval includes a warning in the preview. Quotations have no approval. Supplier and personnel
  payments can only be saved as drafts. OKFlag, DoneFlag and OrderedFlag are refused where
  they do not approve the register (`RESERVED_APPROVALS`) and on every line;
- a payment (IPVc, OPVc) is written only with the fields measured on pkorea (`PAYMENT_FIELDS`);
- a value holding a control character (a line break, a tab) is refused: the approval page could
  not show it apart from a space;
- a create without the field Books refuses it for (`REQUIRED_ON_CREATE`, a purchase-invoice line
  without its account: `REQUIRED_ON_LINE`) is refused at plan with Books' own error code, and a
  field Books drops silently (`FIELD_HINTS`, IVVc Comment) is refused with the field to use;
- nothing is deleted: there is no delete here;
- an invoice goes only to a contact marked as a customer, checked at plan and before writing,
  on an update too (the record's own contact when the change does not name one);
- a create never lands on an existing code: checked at plan and again before writing;
- an update is refused when the record changed after the preview;
- `PUVc` is closed here because a goods receipt has its own measured rules
  (plan_goods_receipt). Purchase invoice (VIVc) writes require a measured Books build at
  preview and dispatch. Payment recipes are separate (docs/2026-11-16-write-recipes.md);
- at most `MAX_ROWS` lines, refused above that rather than cut.

Lines are numbered from 1, as show_documents numbers them; the wire's row index is that minus
one. Fields go out in the previewed order, lines after the header, the approval last: field
order changes the result in Books (docs/corrections-for-other-repos.md item 7).

Measured on the demo: a successful create answers with the whole new record, `url` and number
included. A reply without the record does NOT prove a refusal: receipts.py measured a create
that answered with progress messages only and still made a correct record. So a create is
"created" only when the new record is read back, and "unverified" otherwise. A PATCH answers
with an empty document, so an update is proved only by reading the record back.
`POST /<register>/<id>` creates ANOTHER record (receipts.py): updates go out as PATCH.
`session.request` returns a 4xx/5xx as a response, so every status is checked here.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import sys
import unicodedata
import urllib.parse
from collections import Counter
from dataclasses import replace
from decimal import ROUND_HALF_UP, Decimal
from functools import cache, partial
from pathlib import Path
from time import monotonic
from typing import NamedTuple, Optional
from xml.etree import ElementTree

from . import (approval, approvals, apps, attachments, audit, claim_plan, config, control, credentials, customer_lines, dates, erp, page_texts,
               preview_texts, privacy, purchase_lines, receipt_warnings, register_fields, remote_catalog, report_html, unfinished_write, write_outcome, year_check)
from .attachments import AttachedFile
from .money import pad as pad_money, total as money_total
from .preview_texts import message

MAX_ROWS = 200
# Header lengths from the register definition, refused at plan time on every path that writes
# the register (create_items and this module). REST stores an over-length string whole, so the
# window would cut it later (Task 8 review S4; Sol re-check 2026-11-17 MUST 6). INVc: Code M4Code
# 20, Name M4Str 100, Unittext M4Str 10, Group M4Code 5, BarCode M4Code 20, AlternativeCode
# M4Str 40 (checked 2026-11-17).
FIELD_LIMITS = {"invc": {"Code": 20, "Name": 100, "Unittext": 10, "Group": 5, "BarCode": 20,
                         "AlternativeCode": 40}}
# The fields that approve a document, per register, in wire order (Books' spelling). Measured on
# pkorea 1370 (docs/2026-11-16-write-recipes.md). Quotations have no approval. Supplier and personnel
# payments are draft-only in the connector. Registers without an entry use DEFAULT_APPROVAL_FIELDS.
APPROVAL_FIELDS = {
    "ivvc": ("OKFlag",), "orvc": ("OKFlag",), "shvc": ("OKFlag",), "povc": ("OKFlag",),
    "puvc": ("OKFlag",), "vivc": ("OKFlag",), "ipvc": ("OKFlag",),
    "expvc": ("OKFlag",),                # measured 2026-12-03, write recipes section 13
    "opvc": (),
    "ppvc": (),
    "qtvc": (),
}
DEFAULT_APPROVAL_FIELDS = ("okflag", "doneflag")      # casefolded
# Approval and payment status names are reserved on every line. A header can set one only
# when the register allows it (Sol review 2026-11-18, MUST 1 and 2).
RESERVED_APPROVALS = ("okflag", "doneflag", "orderedflag")
# Posting and state ticks that are not a register's approval (Task 22 gate, A MUST-3; Kaupo
# 2026-11-18): StockMovVc SentOKFlag sends stock out of the from-location, ProdVc FinnishedFlag
# finishes a production, UpdStockFlag moves stock on returns and cash invoices, ClosedFlag and
# PrelBook change what a document books. None was measured through REST, so each is refused in
# any value, on the header and on lines, until it is measured and added to MEASURED_TICKS as
# (register, field), casefolded. `(?<!o)ok` keeps "Book" out. The names this refuses on pkorea
# 1370 are pinned by tests/test_changes.py::test_the_posting_ticks_refused_on_1370_are_pinned.
POSTING_TICK = re.compile(r"(?<!o)ok(flag|status)?$|done(flag)?$|finn?ish(ed)?(flag)?$|updstock"
                          r"|sent(ok)?flag$|closedflag$|prelbook$|stockedflag$|transferflag$"
                          r"|confirmedflag$|approvalstatus|unok", re.I)
MEASURED_TICKS = frozenset()
# Not a tick but a link to the step after this one: an expense claim's paid-by payout (Sol review
# of a253c403). Refused like a posting tick.
LINK_FIELDS = frozenset({("expvc", "ppoknr")})
# Round 2 (Kaupo 2026-11-18): on a register with a measured approval table (APPROVAL_FIELDS),
# EVERY field ending in "Flag" is refused unless it approves that register: the write recipes
# measured no other Flag as safe to send. On the other registers these state flags are refused
# too (judged from the pkorea 1370 listing: a document made from this one, a step done, sent,
# exported, received, paid, locked): InvFlag InvdFlag IVFlag ORFlag POFlag PUFlag QTFlag VIFlag
# PIFlag ShipFlag *MadeFlag ExportedFlag RejectedFlag ReceivedFlag TreatedFlag SubmittedFlag
# DeliveredFlag PaidFlag NotPaidFlag UpdatedFlag MovedFlag DeletedFlag LockedFlag StockMovFlag.
# Master-data flags (CUVc blockedFlag, OnHoldFlag; INVc Terminated) stay writable: a person
# sees them in the preview and sets them back the same way.
STATE_FLAG = re.compile(r"^(inv|invd|iv|or|po|pu|qt|vi|pi|ship)flag$|madeflag$|exportedflag$"
                        r"|rejectedflag$|receivedflag$|treatedflag$|submittedflag$"
                        r"|deliveredflag$|(not)?paidflag$|updatedflag$|movedflag$"
                        r"|deletedflag$|^lockedflag$|stockmovflag$", re.I)
# Why a register without an approval step refuses reserved approval fields.
NO_APPROVAL = {
    "qtvc": "a quotation is not approved in Books: it has no OK. It is accepted or "
            "turned into an order in Excellent Books itself.",
    "ppvc": "a personnel payment is ordered and marked done in Excellent Books itself. "
            "This connector saves it only as a draft.",
    "opvc": "a supplier payment is ordered and marked done in Excellent Books itself, because "
            "ordering it there leads to sending it to the bank. This connector saves it only "
            "as a draft.",
}
PAYMENT_REGISTERS = ("ipvc", "opvc")
# The measured draft fields and incoming payment confirmation (write recipes sections 8, 8b and
# 8c). Other status fields may send or change a payment. IPVc TransDate is the day the money
# arrived: Books copies it to each line's PayDate and to the posting (8c). A prepayment line is
# OrderNr + RecVal, or CustCode + CUPNr + VATCode + RecVal (8c).
PAYMENT_FIELDS = {
    "ipvc": {"header": ("PayMode", "TransDate", "Comment", "OKFlag"),
             "lines": ("InvoiceNr", "RecVal", "OrderNr", "CustCode", "CUPNr", "VATCode",
                       "BankFeeVal")},
    "opvc": {"header": ("PayMode", "PayDate"),
             "lines": ("VISerNr", "RecVal", "Comment")},
}
# A create Books refuses without these fields, saving nothing (measured on pkorea 1370,
# docs/2026-11-16-write-recipes.md); checked at plan so the person approves nothing doomed.
PRICE_NEEDED = (
    "A price needs ExVatPrice (in the price list's currency, with VAT when the list includes VAT): "
    "Excellent Books keeps a price record without one, and quotations, orders and invoices for that "
    "list or customer then get no price for the item. Nothing was planned. Give ExVatPrice%s and "
    "plan again; a price that should no longer apply is deleted in Excellent Books itself.")
REQUIRED_ON_CREATE = {"qtvc": ("CustCode",), "ivvc": ("CustCode",), "povc": ("PayDeal",),
                      "vivc": ("PayDeal",), "shvc": ("SerNr",), "opvc": ("PayDate",),
                      "trvc": ("TransDate",), "actvc": ("ActType",),
                      "plvc": ("PLCode", "ArtCode", "ExVatPrice"), "pldefvc": ("Code",),
                      "expvc": ("Person",)}
# Required although Books saves without it, because it then saves the wrong thing (measured
# 2026-12-03, write recipes section 13: an expense claim without Person is filed under the
# connector's own login user).
REQUIRED_WHY = {("expvc", "person"): (
    "An expense claim needs Person, the code of the employee who paid: without it Excellent "
    "Books files the claim under the connector's own login user. Nothing was planned. Give "
    "Person%s and plan again."),
    # Measured 2026-12-04 (write recipes section 18): Books saves a price record without a price,
    # and a quotation row for that list or customer then has no price at all; a blanked
    # customer price did not fall back to the list price.
    ("plvc", "exvatprice"): PRICE_NEEDED}
REQUIRED_ON_ANY_CREATE_LINE = {"trvc": ("AccNumber",)}
REQUIRED_ON_LINE = {"vivc": ("AccNumber",)}       # 1010 even when the line names an item
# Measured Books error codes and messages for missing fields.
REQUIRED_CODES = {"custcode": ("1125", "Enter Customer Code"),
                  "paydeal": ("1256", "Enter payment term"),
                  "sernr": ("1557", "Not in any defined series"),
                  "paydate": ("1053", "Enter date"),
                  "acttype": ("1058", "May not be blank Activity Type"),
                  "accnumber": ("1010", "Account missing")}
# A field Books accepts and silently drops on that register: refused, with the one to use.
FIELD_HINTS = {("ivvc", "Comment"): "InvComment"}
INVALID_FIELDS = ("invalid",)                  # annuls an approved document without un-OK
CONTACT_FIELD_REFUSAL = "Enter %s directly in Excellent Books."
# Header totals Books computes from the lines: sent before the rows they lose the last row's VAT
# (PayVal/VATVal, measured on pkorea), so they go after the lines, the approval after them.
AFTER_LINES = re.compile(r"^(sum\d|basesum\d|vatval|payval)$", re.I)
SYSTEM_FIELDS = ("uuid", "serversequence", "syncflags")
KEY_FIELDS = ("sernr", "code")
# A register field Books stores as TEXT and reads as a date in a form that flips at runtime
# (docs/2026-11-16-write-recipes.md section 1, measured 2026-11-17 and 11-18 on pkorea): QTVc
# ValidUntilDate took the company form one day and ISO the next, inside one server process; a
# refused form answers 1142 and saves nothing; "" saves on every day measured; an UPDATE of it
# was refused in every form on 11-18. Decided (Kaupo, 2026-11-18, final): a create carries up to
# three bound variants of the same body, the next sent only after FALLBACK_ERROR on this field
# with no record saved: the person's date in the company form (or, with none given, the field
# left out, so Books fills its own default), the date in ISO, then the field empty. A change of
# the field on an existing record is refused.
TEXT_DATES = {"QTVc": "ValidUntilDate"}
FALLBACK_ERROR = "1142"
# Decided 2026-12-03 (Kaupo), after pkorea 1377 and the source: Books' own default and any date
# sent through the API are stored as ISO text ("2027-01-31", shown so in the window), and Books
# then refuses every later change of that quotation through the API (1142 on ValidUntilDate).
# A quotation created with the date blank stays changeable, so a create with no date given sends
# it blank and says so (write recipes section 14).
BLANK_DEFAULT_RESULT = ("The quotation was saved with a blank valid-until date, as planned. Set "
                        "the valid-until date in Excellent Books itself.")
BLANK_RESULT = ("The quotation was saved with a blank valid-until date: Excellent Books refused "
                "the date in every form this connector may send. Set the valid-until date in "
                "Excellent Books itself.")
# The blank variant went out but the read-back shows a date (Sol review 2026-11-18, SHOULD).
BLANK_NOT_STORED = ("The last step sent the valid-until date blank, and Excellent Books stored "
                    "%r there (as read back). Check the valid-until date in Excellent Books.")


# Measured on pkorea 2026-12-03 (write recipes section 14): Books keeps a whole-document discount
# sent through its API but leaves every amount at full price, on orders, quotations and invoices.
WHOLE_DISCOUNT_IGNORED = frozenset({"orvc", "qtvc", "ivvc"})
WHOLE_DISCOUNT_REFUSED = ("%s (a discount on the whole document) is kept by Excellent Books when sent "
                          "through its API, but the amounts stay at full price. "
                          "Put the discount on each line instead, as vRebate (per "
                          "cent). Nothing was planned.")
APPROVED_ORDER_REFUSED = ("Sales order %s is approved (OK) in Excellent Books, and Books takes no "
                          "change to an approved order through its API. Change it "
                          "in Excellent Books itself. Nothing was planned.")
CREDIT_NOTE_ROUTE = ("For a whole credit note in IVVc, use from_record=\"IVVc:<invoice number>\" "
                     "if no credit note exists. For partial credit, use InvType 3, CredInv set to the "
                     "invoice number and rows with positive quantities and prices. You can also use Create "
                     "Credit Note in the original invoice's Operations menu in Excellent Books.")

# Measured on pkorea 2026-12-03 (write recipes section 15): Books answers 1102 to every PATCH
# of an OK'd sales invoice, its comment included, although the window lets the comment be changed
# (Kaupo, 2026-12-03; IVVc 360 InvComment via the API: 1102).
APPROVED_INVOICE_REFUSED = ("Sales invoice %s is confirmed. An amount is corrected with a credit note. " + CREDIT_NOTE_ROUTE
                            + " The comment can still be changed in the invoice window in Excellent Books. "
                            "Nothing was planned.")
# Measured on pkorea 2026-12-03 (write recipes section 16): a VAT amount on a purchase invoice
# line, sent with the invoice total, made Books store a header VAT of 2,400,000.16 and its OK post
# 2,399,976.16 of input VAT (VIVc 173); with mixed lines the total itself came out wrong (VIVc 177).
VIVC_LINE_VAT_REFUSED = ("VATVal on a purchase invoice line is not sent through this connector: "
                         "Excellent Books computes each line's VAT from its VAT code (VATCode), "
                         "and a VAT amount given on a line made Books post a wrong VAT amount. "
                         "Leave VATVal off the lines. The supplier's own "
                         "VAT total goes on the invoice itself, as VATVal: Books takes it as "
                         "given and adds it to the lines for the total. Nothing was planned.")
# Books' API answers 1102 to every change of an OK'd purchase invoice, its comment included
# (VIVc 172 and 215, 2026-12-03), although the window lets the comment be changed (Kaupo).
APPROVED_PURCHASE_INVOICE_REFUSED = (
    "Purchase invoice %s is approved (OK) in Excellent Books, and Books' API refuses every change "
    "to an approved purchase invoice, its comment included. The comment can "
    "still be changed in the purchase invoice window in Excellent Books. Any other correction is "
    "made in Excellent Books; a supplier's credit note is entered as a new purchase invoice with "
    "negative amounts. Nothing was planned.")
# Books answers 1102 for a Comment or line Sum change (write recipes section 21).
APPROVED_EXPENSE_CLAIM_REFUSED = (
    "Expense claim %s is approved (OK) in Excellent Books, and Books refuses every change to an "
    "approved claim, its comment included. A correction is made in Excellent "
    "Books, or as a new claim with a negative line. Nothing was planned.")
DONE_ACTIVITY_REFUSED = (
    "Activity %s is done (OK) in Excellent Books, and Books refuses every change to a done "
    "activity and cannot reopen it. Change it in Excellent Books, or "
    "plan a new activity. Nothing was planned.")
CONFIRMED_RECEIPT_REFUSED = (
    "Goods receipt %s is confirmed (OK) in Excellent Books already, and Books refuses every change to a confirmed "
    "receipt. A correction is made in Excellent Books. Nothing was planned.")
UPDATE_REFUSED = ("%s of an existing %s is not changed through this connector: Excellent Books "
                  "refuses that change through its API in every date form. "
                  "Set it in Excellent Books itself. Nothing was planned.")
DATE_TYPE = "M4Date"            # register_fields type of a real date field (sent as ISO)
# What Books itself sets on a PATCH, so the read-back after an approval does not name it as
# changed. Measured on pkorea:4455, build 8.5.56.1370, 2026-11-17 (docs/erp-register-access.md):
# OK (OKFlag 1) on an un-OK'd invoice; a line Quant change; a line added with ArtCode + Quant
# (with and without OK in the same PATCH). Only measured fields belong here. `approve_if_blank`:
# OK fills these only when they were blank at plan time (RefStr), so a filled one that changed
# is still named. `new_line`: on a line the plan adds, compared with an empty line, Books' own
# fill is left out; the plan's own fields there are checked as `not_saved`.
DERIVED = {
    "puvc": {"approve": ("LocOKNr",)},          # a counter of the warehouse, write recipes section 26
    "ivvc": {
        "approve": ("CalcFinRef", "OKBy", "Prntdf", "RegTime", "TransTime"),
        "approve_if_blank": ("RefStr",),
        "line_change": {"when": ("Quant",),
                        "header": ("BaseSum4", "CalcFinRef", "RetValue", "RetnValue", "Sum1",
                                   "Sum3", "Sum4", "SumIncCom", "TotGP", "TotQty", "TransTime"),
                        "line": ("Sum", "rowGP")},
        "new_line": {"header": ("BaseSum4", "CalcFinRef", "GPProc", "RetValue", "RetnValue",
                                "Sum1", "Sum3", "Sum4", "SumIncCom", "TotGP", "TotQty",
                                "TransTime"),
                     "line": ("BasePrice", "Price", "SalesAcc", "Spec", "Sum", "UnitCode",
                              "UnitComment", "VATCode", "rowGP", "stp")},
    },
}
LINE_ONLY_REFUSED = ("stp",)                # a line's type: Books sets it

_SETTINGS = ("{name} is a settings block. Settings, number series and access rules change how "
             "the whole company's Excellent Books works, so a person changes them in Excellent "
             "Books itself.")
_ACCESS = ("{name} holds access rights or API settings. An administrator changes them in "
           "Excellent Books itself.")
_TIMED = ("{name} holds timed jobs that run maintenance or imports on the server. They are set "
          "up in Excellent Books itself.")
_SERVER = ("{name} controls a server: a change there can restart it. It is not changed through "
           "this connector.")
_LEDGER = ("{name} is kept by Excellent Books itself from the documents (transactions, open "
           "invoices, stock status). Change the document instead, and Books updates it.")
_QUEUE = ("{name} is a queue of jobs Excellent Books carries out itself (e-mails, payments, bank "
          "requests, exports): a change there can send something out of Books. It is not changed "
          "through this connector.")
_LOGIN = ("{name} holds logins or licences. An administrator changes them in Excellent Books "
          "itself.")
_HISTORY = ("{name} is a history Excellent Books keeps itself. It is not changed through this "
            "connector.")
_SECRET = ("{name} holds credentials, keys, tokens, certificates or API settings. It is not "
           "changed through this connector; an administrator changes it in Excellent Books.")
_PREPAYMENT = ("{name} holds prepayments, which Excellent Books keeps itself from the payments. "
               "Change the payment instead, in Excellent Books.")
CLOSED = {
    "puvc": ("Goods receipts go through plan_goods_receipt, which knows their own rules. Here a receipt that exists "
             "can only be confirmed: give record_id and in fields only OKFlag, set to 1."),
    "accessvc": _ACCESS, "apiinterfacevc": _ACCESS,
    "timedmaintvc": _TIMED, "timedimportvc": _TIMED,
    "remotecloudservervc": _SERVER,
    "arvc": _LEDGER, "apvc": _LEDGER, "itemstatusvc": _LEDGER,
    "arpayvc": _PREPAYMENT, "appayvc": _PREPAYMENT,
    # Round 4 (Sol re-check section 3), by name where no family pattern fits safely.
    "visitedurlvc": _HISTORY,
    "acmeworkspacevc": _SECRET, "authcustvc": _SECRET, "fingerprintregvc": _SECRET,
    "x509attributesvc": _SECRET,
    "epprivvc": _ACCESS, "htsrestaccvc": _ACCESS, "acceptgroupvc": _ACCESS,
    "acceptancerulesvc": _ACCESS,
    "connectiondetailsvc": _SERVER, "dnsrecordvc": _SERVER, "fedservvc": _SERVER,
    "pop3servvc": _SERVER, "noderebuildvc": _SERVER,
    "asyncstatusvc": _TIMED, "epaymentstatusvc": _QUEUE, "excidletaskplanvc": _TIMED,
    "htsprogramrunsvc": _TIMED, "stoppedmailsvc": _QUEUE, "txservicereplyvc": _QUEUE,
    "instockvc": _LEDGER, "plannedpaymentvc": _LEDGER, "plannedpaymentsvc": _LEDGER,
    "purgetrvc": _LEDGER,
}
# The owner's W1 categories by NAME PATTERN as well (Task 22 gate, A MUST-1; Kaupo 2026-11-18):
# a hand list missed 40 such registers on pkorea 1370. Whether REST accepts a write on them is
# unmeasured, which is the reason to fail closed. `que(?!st)` is a queue (QueVc, QueueVc,
# QueuedLogActionVc), not a Request or Quest. The registers still writable on 1370 are pinned by
# tests/test_changes.py::test_the_registers_still_writable_on_1370_are_pinned.
CLOSED_PATTERNS = (
    (re.compile(r"que(?!st)", re.I), _QUEUE),
    (re.compile(r"server", re.I), _SERVER),
    (re.compile(r"^http\w*redirectvc$", re.I), _SERVER),
    (re.compile(r"^backup", re.I), _SERVER),
    (re.compile(r"login", re.I), _LOGIN),
    (re.compile(r"licen[cs]", re.I), _LOGIN),
    (re.compile(r"hist", re.I), _HISTORY),
    # Credentials (Task 22 gate round 2, Kaupo 2026-11-18): tokens, passwords, certificates,
    # keys, OAuth, secrets, credentials, two-factor, and API registers. Shared with reads.
    # On pkorea 1370 these close (all unmeasured, none a write recipe's register):
    # token: ExcTokenVc OAuthAccessTokenVc OAuthRefreshTokenVc SingleTokenVc; passw/pwd:
    # PartnerPasswdSettingsVc PassWordVc; cert: AvalaraCertificateVc CertificateVc
    # ClientCertificateVc EPCertTypeVc EPCertVc NotificationCertificateVc WHCertificateVc; key:
    # IntEnabKeyReqVc PlKeyVc VYKeyVc; API: APIInterfaceTaskVc APIRecordTaskVc APIRecordVc API_PMVc
    # LAPITransPackageRelVc LogisticsAPITransVc LogisticsAPIVc; oauth: + OAuthClientContextVc
    # OAuthCodeVc; credential: CredentialRequestV1Vc CredentialVc CredentialsCacheV2Vc
    # CredentialsCacheVc DevCredentialVc; 2fa: Code2FAVc Congifure2FAVc Method2FAVc.
    *((pattern, _SECRET) for pattern in privacy.SECRET_REGISTER_PATTERNS),
    # Users and access rights (Task 22 gate round 3; the owner's W1 decision 2026-11-11 closes
    # access/user/API). `User` is case-sensitive so the customer-service registers (CUService*,
    # "USer" only by case) stay open. On 1370 this closes 31 *User* and 6 *Access* registers.
    (re.compile(r"User"), _ACCESS),
    (re.compile(r"access", re.I), _ACCESS),
    # Round 4 (Sol re-check section 3; Kaupo 2026-11-18: keep the deny-list). On 1370:
    # Sess: EXCSignSessVc HWIDSessionsVc ProdPlanSessionVc WebNGPaySessionVc WebNGQSessionVc;
    # Log (not Logistics): ASPActionLogVc ChatLogVc CloudRecordLogVc DBLogVc LogActionV1Vc
    # PBXCallLogVc PerfLogVc SiteMinderUUIDLogVc UsageLogVc; His<n>Vc: ROHisVc ROHis2Vc;
    # <x>Archive: ASPArchiveVc RegArchiveVc RegArchiveDetailVc (ArchiveVc stays open); Sign/SigC:
    # BiometricSignVc ConfSignVc EXCExternalSignersVc HobSigCacheVc HobSignaturesVc (+EXCSignSess);
    # Whitelist: PBXIPWhitelistVc; AutoTask: EXCAutoTaskVc; Dated..Action: EPDatedActionsVc;
    # Web..Request: WebRequestVc; WebService: CustWebServiceVc WebServiceStatusVc WebServiceVc;
    # Cloud: CloudMachineStatsVc CloudMigrationVc CloudNodeVc CloudWatchpointVc (+CloudRecordLog);
    # Hosting: HostingCenterVc HostingConfigurationVc; LocalMachine: LocalMachineVc,
    # LocalMachineSetVc, LocalMachineIBVc, LocalMachineITLVc, LocalMachineSPVc; ^HAL: HALRecordDefVc
    # HALRulesVc; Stats: CloudMachineStatsVc SystemPressureStatsVc. The rest by name (CLOSED).
    (re.compile(r"Sess|Sig[nC]|Whitelist"), _SECRET),
    (re.compile(r"AutoTask|Dated\w*Action|Web\w*Request"), _TIMED),
    (re.compile(r"WebService|Hosting|LocalMachine|^HAL|Stats|Cloud"), _SERVER),
    (re.compile(r"Log(?!ist)|His\d*Vc$|\wArchive"), _HISTORY),
)

# Standard registers without an entry window in Books 8.5.56.1377.
NO_ENTRY_WINDOW = frozenset("""
aichatvc ascountryvc asinappvc aspeventsvc aspplannedupdatesvc asproductstatusvc asproductvc
asstorevc assubmlocvc assubmissionvc at2movvc at2puvc at2respvc atvc acceptancevc
accountrecondatavc actdisp2vc actexportvc activegroupcallvc amazonec2pricelistvc
amazoninstancelistvc anna2contextvc annachatnodevc appstorereviewvc appstorestatvc
approvalrequestvc autoreplylistvc autodefheadervc automatedtestsvc buqtvc bademailaddressvc
bankrecvc banktrsetvc boletovc bouncedmailvc brazileinvtypevc buttongridvc cctxvc clinivvc
cloutvivc cmunread2vc cocuservicevc coivvc cpdigiuploadvc csvc cubalvc cuexpvc cuivvc
cuserviceusagevc cargreqpackvc chatfiltervc chatnamecustomervc clientsyncprogressvc couplotevc
couponconvc credcardtransvc credmanpayplanvc creditcardparmvc custcontmodulevc custrentstatvc
dbchangetestvc dateversionvc defjobcustvc discountstaircasevc docrowvc docvc excbrowsecolumnvc
exckprsvc excsearchrecordvc excwebngupdatesvc easyrentvc emailvalidationvc enablerfilestatevc
eventplacevc excaevc excurgroupvc excurtypevc excursionvc excursionrsvc favactvc giftreceiptvc
guestrsvc hobmakevc htscompaniesregvc htsfilevc htsseenvc halfunctionvc hansaversionvc
iapproductvc icsvc insercovc iusvc intinrsvc invbalvc invitationsvc invrsvc itempackvc
itempricevc json_regdefvc jobrestypemtrxvc kmcountvc langformatvc loanfeesmatrixvc
locloypointsredeemvc lookupresultvc loypointsredeemvc m4jobvc mpesatransvc machineshiftvc
mailreadvc maintcheckcachevc mexicanpaymethodvc nutritionfactssetvc oledocvc oppvc objbalvc
objstatvc offsernrivvc optincustomervc pbvc persvc plprogramvc privwipvc prpoinvc prsoinvc
pagesetupvc planmessagetextvc presencemessagev1vc presencereplyv1vc pricedetailsvc printselvc
prodpack2vc pushdevicev1vc pushmessagev1vc qtanalysisvc relistsetvc ritvc reasonvc recvervc
receiptentryvc receivedmessagevc recentcallsvc rentresbookvc repdefvc reqtranfvc rescatvc
reseventtypevc reseventtypersvc restdepvc restitemdepvc restpanelvc reststatrsvc retorlinkvc
routevc royaltyexceptionvc royaltymaintvc royaltyrepvc rtlangvc rustaxexpvc rustaxpervc
smprofilevc stvc swmvc savedllmscorevc savedskypedatavc scoredcodevc serbalvc servcuvc
servicerequestheadervc simplewebpagevc sitevc slowfunctionsvc softfvc sortrecord3vc
standardinviteclientvc stockusedvc subitemgroupvc subitemvc subscriptiontransvc subscriptionvc
systaxvc systemusagesettingvc tbvc txivvivc tablelayoutvc tableviewvc talkbotpronmodelvc
talkbotpronwordvc taxmatrixvc taxschedvc teltrunkvc termsacceptancevc timingdatavc tobeivvc urlvc
usrowvc unokedvc usedipaddressvc vatcodevc vativmonthseqvc vebalvc veprretentionvc vmheadvc vsvc
varmatrxentryvc variancestatusvc vehiclevc wrvc webappversionsvc webavailableapp2vc
webngfastlinkvc webngforumcatvc webngforumfavoritesvc webngshopbasketmatrixvc windowdynvaluesvc
windowstatevc wizardvc xsrsvc youtubechannelvc youtubevideovc rcvcv2
""".split())

# A dropped connection must not close a register our recipes write regularly.
_RECIPE_REGISTERS = frozenset({
    "ivvc", "vivc", "orvc", "qtvc", "opvc", "ipvc", "expvc", "actvc", "plvc", "pldefvc",
    "trvc", "cuvc", "invc", "puvc", "shvc",
})
_write_crashes = set()

# An invoice needs a contact marked for that side; Books refuses it otherwise, after the person
# has already approved the preview. An activity only needs the supplied contact to exist.
CONTACT_SIDE = {"ivvc": ("custcode", "CUType", "a customer"),
                "actvc": ("cucode", None, None)}

# Not every OK is a ledger posting (Sol re-check 2026-11-20, SHOULD 5; write recipes sections 4
# and 5): an order's OK changes the quantities on order, a delivery's moves stock out.
APPROVE_WARNING = message("document_approval")
ACTIVITY_DONE_WARNING = message("activity_done")


# Measured 2026-11-17 (write recipes section 8b): an incoming payment's OK lowers the
# customer invoice's open amount by the payment amount.
def payment_warning(register: str, header: dict) -> dict:
    """The warning for confirming an incoming payment."""
    setting = {k.casefold() for k, v in header.items() if v == "1"}
    if register.casefold() == "ipvc" and "okflag" in setting:
        return message("payment_approval")
    return message("payment_end")


_NAME = re.compile(r"^[A-Za-z][A-Za-z0-9_]{0,40}$")
_TRANSACTION_ID = re.compile(r"[0-9]+/[0-9]+")
# Registers keyed by two fields, addressed as "<first>/<second>" (measured: TRVc 2026-12-02,
# PLVc 2026-12-03, docs/2026-11-16-write-recipes.md sections 10 and 12). A customer's own price
# adds a third, "<list>/<item>/<customer>"; a price list with dates is "<code>/<start date>"
# (measured 2026-12-04, section 18). A part holding "/" is not reachable through the REST API
# at all (an item "ZZP1045/9" answered 404 even on INVc), so each "/" separates parts.
COMPOSITE_KEYS = {"trvc": ("IntYc", "Number"), "plvc": ("PLCode", "ArtCode")}
OPTIONAL_KEY_PARTS = {"plvc": "CustCode", "pldefvc": "StartDate"}
_URL = re.compile(r"""\burl=['"]/api/[^/'"]+/([^/'"]+)/([^'"]+)['"]""")


class ChangeError(Exception):
    """A refusal the person should see; nothing was written."""
    code = "refused"


class ErpRefused(ChangeError):
    """Excellent Books answered a read with an HTTP error; nothing was written."""
    code = "erp_refused"


class RecordChanged(ChangeError):
    """Somebody changed or removed the record after the preview; nothing was written."""


class VivcBuildUnverified(ChangeError):
    code = "vivc_build_unverified"


VIVC_VERIFIED_BUILDS = ("8.5.56.1370", "8.5.56.1377", "8.5.56.1381")  # 1377: live VIVc gates on pkorea 2026-11-27


def vivc_build_reason(register: Optional[str], build: Optional[str],
                      session=None) -> Optional[str]:
    if (register or "").casefold() == "vivc" and build not in VIVC_VERIFIED_BUILDS \
            and not erp.employee_mode(session):
        # Only the version number of Books' own text (Astra recheck of ddce18b, NEW MUST 2).
        shown = erp.version_text(build)
        shown = shown if shown[:1].isdigit() else "unknown"
        return (f"Purchase invoice writing is unverified for Books build {shown}. "
                "Please enter the invoice in Excellent Books.")
    return None


def approval_fields(register) -> tuple:
    """The casefolded fields that approve a document of `register`, in wire order. A register
    not in APPROVAL_FIELDS keeps DEFAULT_APPROVAL_FIELDS (review 2026-11-17 M8)."""
    found = APPROVAL_FIELDS.get(str(register or "").strip().casefold())
    return DEFAULT_APPROVAL_FIELDS if found is None else tuple(f.casefold() for f in found)


_NO_WINDOW = ("{name} has no entry window in Excellent Books. Saving to it from outside "
              "restarts Excellent Books for all users.")


# Resolve attachment targets without requiring a field listing for attachment-only plans.
_FILE_NAMES = {name.casefold(): name for name in attachments.UPLOAD_REGISTERS | attachments.LINK_REGISTERS}

# Keep the case-sensitive field-write rules intact and fold their access and secret checks here.
_ATTACH_WRITE_PATTERNS = tuple(
    re.compile(pattern.pattern, pattern.flags | re.I)
    for pattern, reason in CLOSED_PATTERNS
    if reason in (_SECRET, _ACCESS) and pattern not in privacy.SECRET_REGISTER_PATTERNS
)


def attach_refusal(register, *, language=None) -> str | None:
    """Files need an accessible record with an entry window and Books upload support."""
    name = str(register or "").strip()
    folded = name.casefold()
    if privacy.is_explicitly_blocked(folded):
        return privacy.refusal(name)["why"]
    if privacy.is_hr(folded):
        return privacy.HR_NOT_AVAILABLE
    if folded.endswith("block"):
        return _SETTINGS.format(name=name)
    if folded in NO_ENTRY_WINDOW:
        return _NO_WINDOW.format(name=name)
    # Uppercase preserves the API match in APIRecordVc. Adding IGNORECASE to
    # API(?![a-z]) would reject the match whenever any letter follows API.
    if (privacy.is_blocked(folded.upper())
            or CLOSED.get(folded) in (_SECRET, _ACCESS)
            or any(pattern.search(folded) for pattern in _ATTACH_WRITE_PATTERNS)
            or privacy.is_secret_register_name(folded)
            or privacy.is_secret_register_name(folded.removesuffix("vc"))):
        return f"{name} is a secret register. Choose another register."
    if folded not in _FILE_NAMES:
        return preview_texts.attachment_tool_message(preview_texts.message("attach_unsupported"), language)
    return None


def closed_reason(register, *, language=None) -> Optional[str]:
    """Why `register` is never written here, or None. Pinned by a test."""
    name = str(register or "").strip()
    folded = name.casefold()
    if folded == "attach2vc":
        return page_texts.translated(language, "link.closed")
    if folded.endswith("block"):
        return _SETTINGS.format(name=name)
    reason = CLOSED.get(folded) or next(
        (why for pattern, why in CLOSED_PATTERNS if pattern.search(name)), None)
    # A register name privacy reads as a secret, with or without its "Vc" (round 2).
    if not reason and (privacy.is_secret_register_name(name)
                       or privacy.is_secret_register_name(re.sub(r"Vc$", "", name))):
        reason = _SECRET
    if not reason and folded in NO_ENTRY_WINDOW:
        reason = _NO_WINDOW
    return reason.format(name=name) if reason else None


def _crash_marker(session, register):
    key = session.cfg.origin.casefold() + "\n" + register.casefold()
    digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
    return config.data_dir() / ".cache" / "write-crashes" / digest


def _remember_write_crash(session, register):
    marker = _crash_marker(session, register)
    try:
        marker.parent.mkdir(parents=True, exist_ok=True)
        marker.touch()
    except OSError:
        _write_crashes.add(marker.name)


def _check_write_crash(session, register):
    if register.casefold() in _RECIPE_REGISTERS:
        return
    marker = _crash_marker(session, register)
    if marker.name in _write_crashes or marker.exists():
        raise ChangeError("Excellent Books stopped during an earlier write to this register, "
                          "so this connector does not write to it any more. The usual reason "
                          "is that the register has no entry window. After the window is added, "
                          "Excellent support can open it again.")


def _own_register(register, build):
    if register.casefold() in _RECIPE_REGISTERS:
        return False
    standard = remote_catalog.register_fields(build)
    if standard is None and build != "8.5.56.1377":
        standard = remote_catalog.register_fields("8.5.56.1377")
    return bool(standard) and register.casefold() not in map(str.casefold, standard)


def _flag(name: str, value: str) -> str:
    """An approval value as Books stores it, "1" or "0": 1.0, 01 and true must not post a
    document without the preview's warning."""
    word = value.strip().casefold()
    if word in ("1", "true", "yes", "on"):
        return "1"
    if word in ("", "0", "false", "no", "off"):
        return "0"
    try:
        number = float(word)
    except ValueError:
        number = None
    if number in (0.0, 1.0):
        return "1" if number else "0"
    raise ChangeError("%s is a tick box: 1 or 0, not %r." % (name, value))


def _value(value) -> str:
    if isinstance(value, bool):
        return "1" if value else "0"
    if isinstance(value, (int, float, str)):
        text = str(value).strip()
        if isinstance(value, float) and "e" in text:
            return format(Decimal(text), "f")
        return text
    raise ChangeError("Field values must be text or numbers.")


def _get(session, path: str, **params):
    """A REST read whose HTTP status is checked. None for 404 (no such record)."""
    response = session.rest_get(path, **params)
    status = getattr(response, "status", 200)
    if status == 404:
        return None
    if status >= 400:
        raise ErpRefused("Excellent Books answered HTTP %d when this connector read %s. Nothing "
                         "was written. %s" % (status, path.split("?")[0],
                                              "It said: %s" % erp.reply_problems(response.text)
                                              if erp.reply_problems(response.text) else ""))
    return response


def _listing(session, register: str, *, retry=True):
    """Return {} for a missing register and None for an unavailable listing. Case-insensitive: the
    listing is keyed by Books' own spelling, and "ivvc" must not skip the field check."""
    entry = register_fields.declared(session, register)
    if entry:
        return register, entry
    if getattr(session, "listing_waits", False):
        return register, None
    try:
        every = register_fields.customer_registers(session) or {}
    except erp.CompanyAccessError:
        raise
    except Exception:
        every = {}
    for name in every:
        if name.casefold() == register.casefold():
            return name, register_fields.declared(session, name)
    if retry and register_fields.refresh(session):
        return _listing(session, register, retry=False)
    return register, {} if every else None


def _register(register, *, attaching=False, writing_fields=True, language=None, confirming=False) -> str:
    """confirming: the only change is the confirmation of a record that exists. A goods receipt is open for nothing else."""
    name = str(register or "").strip()
    if not _NAME.match(name):
        raise ChangeError("%r is not a register name." % name)
    if attaching:
        name = _FILE_NAMES.get(name.casefold(), name)
        if reason := attach_refusal(name, language=language):
            raise ChangeError(reason)
        if not writing_fields:
            return name
    if privacy.is_explicitly_blocked(name):
        raise ChangeError(privacy.refusal(name)["why"])
    reason = closed_reason(name, language=language)
    if reason and not (confirming and name.casefold() == "puvc"):
        raise ChangeError(reason)
    return name


def _record_id(register: str, record_id) -> str:
    rid = str(record_id or "").strip()
    if rid and register.casefold() == "trvc":
        if not _TRANSACTION_ID.fullmatch(rid):
            raise ChangeError("Give the transaction ID as '<year code>/<number>', e.g. '60/1'.")
        return rid
    if rid and register.casefold() == "plvc":
        parts = rid.split("/")
        if (len(parts) not in (2, 3) or not all(p.strip() for p in parts) or len(rid) > 80
                or any(c in rid for c in "?#\\") or not rid.isprintable() or has_control(rid)):
            raise ChangeError("Give the price as '<price list code>/<item code>', e.g. 'A1/2007', "
                              "or '<price list code>/<item code>/<customer code>' for one "
                              "customer's own price.")
        return rid
    if rid and register.casefold() == "pldefvc" and "/" in rid:
        code, _, start = rid.partition("/")
        if not code.strip() or not dates.is_iso_day(start) or len(rid) > 60 \
                or any(c in code for c in "?#\\") or not rid.isprintable() or has_control(rid):
            raise ChangeError("Give the price list as its code, e.g. 'A1' (or '<code>/<start "
                              "date>', e.g. 'CAMP/2026-01-01').")
        return rid
    if rid and (len(rid) > 60 or any(c in rid for c in "/?#\\") or not rid.isprintable()
                or has_control(rid) or set(rid) == {"."}):
        raise ChangeError("%r is not a record number or code." % rid)
    return rid


def _created_file_id(register: str, encoded: str) -> str:
    """Validate Books' lookup key before building even the first read-back path."""
    try:
        key = urllib.parse.unquote(encoded.removesuffix("/"), errors="strict")
        # Check controls before _record_id strips surrounding whitespace.
        if not has_control(key) and "{created}" not in key:
            return _record_id(register, key)
    except (ChangeError, UnicodeDecodeError):
        pass
    return ""


def _record_path(register: str, record_id: str | None = None) -> str:
    if record_id is None:
        return "/" + register
    folded = register.casefold()
    parts = (record_id.split("/") if folded in ("trvc", "plvc", "pldefvc") else [record_id])
    return "/" + register + "/" + "/".join(urllib.parse.quote(part, safe="") for part in parts)


def _transaction_id(header: dict) -> str:
    return "%s/%s" % (header.get("IntYc", ""), header.get("Number", ""))


def _composite_id(register: str, header: dict) -> str:
    return "/".join(_key_parts(register, header))


def _key_parts(register: str, header: dict) -> tuple:
    """The record's key as its parts: (list, item[, customer]) for a price, (code[, start
    date]) for a price list, (year code, number) for a journal entry."""
    folded = register.casefold()
    fields = (COMPOSITE_KEYS.get(folded) or ("Code",)) + (
        (OPTIONAL_KEY_PARTS[folded],) if folded in OPTIONAL_KEY_PARTS else ())
    parts = [str(header.get(f) or "") for f in fields]
    if folded in OPTIONAL_KEY_PARTS and not parts[-1].strip():
        parts.pop()
    return tuple(parts)


def _lines(rows, update: bool) -> list:
    """[{"line": n from 1, field: value, ...}] in the order given."""
    out = []
    for place, row in enumerate(rows or [], 1):
        if not isinstance(row, dict):
            raise ChangeError("Each line must be a set of field names and values.")
        if "index" in row or "row" in row:
            raise ChangeError("Give the line number as \"line\", from 1, as show_documents "
                              "numbers the lines.")
        if update and "line" not in row:
            # Numbered by position they would overwrite the record's own first lines.
            raise ChangeError("To change lines of an existing record, give each line its "
                              "\"line\" number, from 1, as show_documents shows them. To add a "
                              "line, give the next free number.")
        fields = row.get("fields") if isinstance(row.get("fields"), dict) else row
        number = _value(row.get("line", place))
        if not number.isdigit() or int(number) < 1:
            raise ChangeError("A line number is a whole number from 1.")
        values = {str(k): _value(v) for k, v in fields.items() if k not in ("line", "fields")}
        out.append(dict({"line": int(number)}, **values))
    numbers = [line["line"] for line in out]
    if len(set(numbers)) != len(numbers):
        raise ChangeError("Each line number may appear once.")
    return out


def _check_names(session, entry, register: str, header: dict, lines: list, *, retry=True) -> tuple:
    """Return the names in Books' spelling and the listing that checked them."""
    names = list(header) + [k for line in lines for k in line if k != "line"]
    for name in names:
        if not _NAME.match(str(name)):
            raise ChangeError("%r is not a field name." % name)
    secret = privacy.secret_fields(names, register=register)
    if secret:
        raise ChangeError("%s is a stored secret (password, token, key or payment card data) and "
                          "this connector does not write it. Change it in Excellent Books itself."
                          % ", ".join(secret))
    if entry == {}:
        own = (" A register the company added itself is changed in Excellent Books or in the Books connector "
               "on the person's computer." if register_fields._standard_only(session) else "")
        raise ChangeError(f"Excellent Books lists no register named {register}. "
                          f'Find the code with describe_register(search="..."), then plan again.{own}')
    if not entry:
        if register_fields._standard_only(session):
            raise ChangeError("The fields for %s are unavailable on this MyStandard connection. "
                              "Nothing was planned. You can still plan new contacts, new items "
                              "and goods receipts here. Make this change in the Excellent Books "
                              "connector on your computer (the Claude Desktop extension or "
                              "the Codex plugin)." % register)
        if getattr(session, "listing_waits", False):
            raise ChangeError("A report is running on this Excellent Books server, and the fields of %s are "
                              "not read yet. Nothing was planned. Plan again when the report has finished, "
                              "in some minutes." % register)
        raise ChangeError("This Excellent Books did not list the fields of %s, so the field "
                          "names cannot be checked, and Books ignores a name it does not know. "
                          "Nothing was planned. Make the change in Excellent Books itself."
                          % register)
    heads = {n.casefold(): n for n in entry.get("header") or []}
    rows = {n.casefold(): n for n in entry.get("lines") or []}
    invalid_header = [n for n in header if n.casefold() not in heads]
    invalid_lines = [n for line in lines for n in line if n != "line" and n.casefold() not in rows]
    refusals = ["%s is a field of the lines, not of the header: give it in rows. Nothing was planned."
                % rows[n.casefold()] for n in invalid_header if n.casefold() in rows]
    refusals += ["%s is a field of the %s header, not of its lines: give it with fields, not rows. "
                 "Nothing was planned." % (heads[n.casefold()], register)
                 for n in invalid_lines if n.casefold() in heads]
    unknown = [n for n in invalid_header + invalid_lines
               if n.casefold() not in heads and n.casefold() not in rows]
    # A field the company added can also stand on the other side under a name already listed.
    if (unknown or refusals) and retry and register_fields.refresh(session):
        entry = register_fields.declared(session, register, fetch=False)
        return _check_names(session, entry, register, header, lines, retry=False)
    if unknown:
        near = register_fields.closest(unknown, entry, register=register)
        refusals.append("%s has no field %s.%s%s" % (
            register, ", ".join(sorted(set(unknown))),
            " Nearest names: %s." % ", ".join(near) if near else
            f' describe_register(register="{register}") lists its fields.',
            " This connection checks the standard fields of this Excellent Books version: a field "
            "the company added itself is changed in Excellent Books or in the Books connector on "
            "the person's computer." if register_fields._standard_only(session) else ""))
    if refusals:
        raise ChangeError(" ".join(dict.fromkeys(refusals)))
    header = {heads[k.casefold()]: v for k, v in header.items()}
    lines = [{(k if k == "line" else rows[k.casefold()]): v for k, v in line.items()}
             for line in lines]
    types = entry.get("types") or {}
    system = [n for n in list(header) + [k for line in lines for k in line if k != "line"]
              if n.casefold() in SYSTEM_FIELDS or types.get(n) == register_fields.PACKED]
    credit = [k for line in lines for k in line if k.casefold() in LINE_ONLY_REFUSED]
    system += credit
    if system:
        raise ChangeError("%s is kept by Excellent Books itself and is not written through this "
                          "connector.%s" % (", ".join(sorted(set(system))),
                                            " " + CREDIT_NOTE_ROUTE
                                            if credit and register.casefold() == "ivvc" else ""))
    if register.casefold() in WHOLE_DISCOUNT_IGNORED:
        whole = sorted(k for k in header if k.casefold() == "discperc")
        if whole:
            raise ChangeError(WHOLE_DISCOUNT_REFUSED % ", ".join(whole))
    if register.casefold() == "vivc" and any(
            k.casefold() == "vatval" for line in lines for k in line):
        raise ChangeError(VIVC_LINE_VAT_REFUSED)
    return header, lines, entry


def too_long(register: str, fields: dict, *, limits=None) -> list:
    """[(field, length, limit)] for each value longer than `FIELD_LIMITS` allows, in order."""
    limits = limits or FIELD_LIMITS.get(register.casefold(), {})
    limits = {k.casefold(): (k, n) for k, n in limits.items()}
    return [(limits[k.casefold()][0], len(v), limits[k.casefold()][1])
            for k, v in fields.items()
            if k.casefold() in limits and len(v) > limits[k.casefold()][1]]


# Books reads a number field by dropping what is not a digit or a point, at HTTP 200: INVc UPrice1
# "12,50" was stored as 1250.00, "9,99" as 999.00 and "1 234.50" as 1.00 (pkorea 1377, 2026-12-03).
_NUMBER_TYPE = re.compile(r"^M4(?:[0-9]*U?Val|Qty|Rate|Int|Long)$")
_WIRE_NUMBER = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)")
# A whole number may come as an AI's JSON float (1.0); it goes out as "1" (Sol re-check of 3a54ea28).
_WHOLE_NUMBER = re.compile(r"([+-]?[0-9]+)(?:\.0*)?")
# Times Books stored right (write recipes section 22): H:MM, HH:MM, H:MM:SS, HH:MM:SS, HH.MM and
# HHMM, 24-hour. "2:30 PM" was stored as 02:30. An accepted time goes out as HH:MM:SS, the form
# Books reads back, so the read-back compares like with like (Claude review of Sol's build).
_WIRE_TIME = re.compile(r"(?P<h>[01]?[0-9]|2[0-3]):(?P<m>[0-5][0-9])(?::(?P<s>[0-5][0-9]))?"
                        r"|(?P<hd>[01]?[0-9]|2[0-3])\.(?P<md>[0-5][0-9])"
                        r"|(?P<hh>[01][0-9]|2[0-3])(?P<mm>[0-5][0-9])")


# Decimals Books keeps, measured 2026-12-04 (write recipes sections 18, 19 and 21): a price
# 12.3456 was saved as 12.346, a journal amount 1.005 as 1.01, and a claim's 12.405 as 12.41.
MAX_DECIMALS = {("plvc", "exvatprice"): (3, "header", "Round it, or use the item's price factor "
                                                      "in Excellent Books for more."),
                ("trvc", "debval"): (2, "lines", "Round it to cents."),
                ("trvc", "credval"): (2, "lines", "Round it to cents."),
                ("expvc", "sum"): (2, "lines", "Round it to cents.")}
_DECIMAL_WORDS = {2: "two", 3: "three"}


def _check_price_decimals(register: str, header: dict, lines=()) -> None:
    folded = register.casefold()
    for (reg, field), (most, side, advice) in MAX_DECIMALS.items():
        if reg != folded:
            continue
        for fields in ([header] if side == "header" else list(lines)):
            for name, value in fields.items():
                text = str(value).strip()
                if name.casefold() == field and "." in text and \
                        len(text.split(".", 1)[1].rstrip("0")) > most:
                    raise ChangeError("%s %s: Excellent Books keeps at most %s decimals here. "
                                      "Nothing was planned. %s"
                                      % (name, value, _DECIMAL_WORDS[most], advice))


def _check_numbers_and_times(entry: dict, header: dict, lines: list) -> dict:
    """Check numbers and times and remember which zero values Books can omit on a read."""
    header_types = entry.get("types") or {}
    # An old listing has no line types; a name on both sides keeps only its header type there.
    line_types = (entry.get("line_types") if "line_types" in entry else
                  {n: k for n, k in header_types.items() if n not in set(entry.get("header") or [])})
    wrong, wrong_times = [], []
    for fields, types in [(header, header_types)] + [(line, line_types or {}) for line in lines]:
        for name, value in fields.items():
            kind = str(types.get(name) or "")
            if name == "line" or (kind != "M4Time" and not _NUMBER_TYPE.match(kind)):
                continue
            text = str(value).strip()
            if not text:
                continue
            if kind == "M4Time":
                found = _WIRE_TIME.fullmatch(text)
                if not found:
                    wrong_times.append("%s %r" % (name, value))
                else:
                    hour = found.group("h") or found.group("hd") or found.group("hh")
                    minute = found.group("m") or found.group("md") or found.group("mm")
                    fields[name] = "%02d:%s:%s" % (int(hour), minute, found.group("s") or "00")
            elif kind in ("M4Int", "M4Long"):
                found = _WHOLE_NUMBER.fullmatch(text)
                if found:
                    fields[name] = found.group(1)
                else:
                    wrong.append("%s %r (a whole number, for example 3)" % (name, value))
            elif not _WIRE_NUMBER.fullmatch(text):
                wrong.append("%s %r (for example 12.50)" % (name, value))
    if wrong:
        raise ChangeError("%s: a number field takes digits, with a decimal point where it has "
                          "decimals, and nothing else (no thousands separator, no currency). "
                          "Excellent Books would read 12,50 as 1250. Nothing was planned."
                          % ", ".join(wrong))
    if wrong_times:
        raise ChangeError("%s: give the time as 24-hour HH:MM, for example 14:30. "
                          "Excellent Books would read 2:30 PM as 02:30. Nothing was planned."
                          % ", ".join(wrong_times))

    def omitted(kind):
        return kind in ("M4Set", "M4Mark") or _NUMBER_TYPE.fullmatch(kind or "") is not None

    return {"header": tuple(k for k in header if omitted(header_types.get(k))),
            "lines": tuple(sorted({k for line in lines for k in line
                                   if k != "line" and omitted((line_types or {}).get(k))}))}


def _check_lengths(register: str, header: dict, *, limits=None) -> None:
    over = too_long(register, header, limits=limits)
    if over:
        raise ChangeError("%s. Shorten it and plan again." % "; ".join(
            "%s is %d characters; %s holds %d" % (field, length, field, limit)
            for field, length, limit in over))


def _normalise_flags(register: str, header: dict, lines: list) -> None:
    """Approval and invalid flags become "1" or "0" in place, before any rule reads them."""
    flags = set(approval_fields(register)) | set(DEFAULT_APPROVAL_FIELDS) | set(INVALID_FIELDS)
    for fields in [header] + lines:
        for name in list(fields):
            if str(name).casefold() in flags:
                fields[name] = _flag(name, fields[name])


def _check_reserved(register: str, header: dict, lines: list) -> None:
    """Refuses an approval name where it does not approve the register, and on any line. Runs
    before the field listing, so the reason is the approval's, not "no such field"."""
    fields = approval_fields(register)
    no_approval = NO_APPROVAL.get(register.casefold())
    for line in lines:
        for name in line:
            if str(name).casefold() in RESERVED_APPROVALS:
                why = no_approval or ("approving a document on its lines was never measured. "
                                      "Approve the document itself.")
                raise ChangeError("An approval (%s) on a line is not written through this "
                                  "connector: %s Nothing was planned." % (name, why))
    for name in header:
        folded = str(name).casefold()
        if folded in RESERVED_APPROVALS and folded not in fields:
            listed = APPROVAL_FIELDS.get(register.casefold())
            why = no_approval or (
                "%s is approved with %s." % (register, ", ".join(listed))
                if listed else "This connector does not write %s." % name)
            raise ChangeError("%s is not an approval of %s: %s Nothing was planned."
                              % (name, register, why))


def posting_tick(register: str, name) -> bool:
    """True for a posting or state tick that is refused in any value (POSTING_TICK). The
    approval names are RESERVED_APPROVALS' business, checked before this."""
    folded = str(name).casefold()
    reg = str(register).casefold()
    if folded in RESERVED_APPROVALS or (reg, folded) in MEASURED_TICKS:
        return False
    if (reg, folded) in LINK_FIELDS:
        return True
    # Round 4 (Sol re-check MUST): a document state without a Flag suffix (QTVc
    # AcceptanceStatus, ORVc OrderStatus, IVVc Status...) is refused there too: none is measured.
    if reg in APPROVAL_FIELDS and folded.endswith(("flag", "status")):
        return True
    return bool(POSTING_TICK.search(folded) or STATE_FLAG.search(folded))


def _check_posting_ticks(register: str, header: dict, lines: list) -> None:
    for fields in [header] + lines:
        for name in fields:
            if name != "line" and posting_tick(register, name):
                raise ChangeError(
                    "%s on %s is a posting or status tick this connector has not measured: "
                    "setting or clearing it may post the document, move stock, send or close "
                    "it, or mark a step done that was not. "
                    "Change it in Excellent Books itself. Nothing was planned." % (name, register))


def _check_payment_fields(register: str, header: dict, lines: list) -> None:
    """A payment carries only its measured fields (PAYMENT_FIELDS); names in Books' spelling."""
    allowed = PAYMENT_FIELDS.get(register.casefold())
    if not allowed:
        return
    # By name, not by capitals: the lookup gives the listing's spelling, which may be PAYMODE.
    head = {f.casefold() for f in allowed["header"]}
    rows = {f.casefold() for f in allowed["lines"]}
    other = [k for k in header if str(k).casefold() not in head]
    other += [k for line in lines for k in line
              if k != "line" and str(k).casefold() not in rows]
    if other:
        def names(fields):
            return ", ".join(fields[:-1]) + " and " + fields[-1]

        kind = "A supplier payment draft" if register.casefold() == "opvc" else "An incoming payment"
        raise ChangeError(f"{kind} takes {names(allowed['header'])}, and on its lines {names(allowed['lines'])}. "
                          f"Not written here: {', '.join(sorted(set(other)))}. Nothing was planned.")


AMOUNT_DIGITS = 12                # under a trillion: 999,999,999,999.99 at most


def _amount(value) -> Optional[Decimal]:
    """A finite amount written with a decimal point, else None (Sol review: "NaN" raised at the
    comparison, "49,60" was dropped from a total). An amount of a trillion or more is no payment
    a warning can judge: "1e1000000" is finite but overflows a sum (Sol re-check of 7c431af1)."""
    try:
        amount = Decimal(str(value).strip())
    except (ArithmeticError, ValueError):
        return None
    # adjusted() reads the exponent; abs() or a comparison would round and overflow.
    return amount if amount.is_finite() and amount.adjusted() < AMOUNT_DIGITS else None


def _merged_lines(lines: list, current_lines: dict | None) -> list:
    merged = {n: dict(fields) for n, fields in (current_lines or {}).items()}
    for line in lines:
        merged.setdefault(line.get("line"), {}).update(_fields_of(line))
    return list(merged.values())


def bill_warnings(read, header, record_id=None, *, same_contact_only=False):
    """The same number of the supplier on another purchase invoice. read(register, fields, range) gives the rows or None.
    One at a time: a later read that fails does not take the first warnings away."""
    def identifiers(code):
        if not code or ":" in code:
            return set()
        cards = read("CUVc", "Code RegNr1 VATNr", f"{code}:{code}")
        return {(k, r[k].casefold()) for r in cards or [] if r.get("Code", "").casefold() == code.casefold()
                for k in ("RegNr1", "VATNr") if r.get(k)}

    nr, code = header.get("InvoiceNr", "").strip(), header.get("VECode", "").strip()
    if not nr or not code or ":" in nr:
        return
    # To confirm: the invoice itself and the cancelled ones are no duplicates of it.
    bills = [r for r in read("VIVc", "InvoiceNr SerNr VECode Invalid", f"{nr}:{nr}") or []
             if not record_id or r.get("SerNr") != record_id and r.get("Invalid", "0") in ("", "0")]
    others = {}
    for r in bills:
        if r.get("InvoiceNr", "").casefold() != nr.casefold() or not r.get("SerNr"):
            continue
        if r.get("VECode", "").casefold() == code.casefold():
            yield message("bill_exists", invoice=r["SerNr"], number=nr)
        elif not same_contact_only and r.get("VECode"):
            others[r["SerNr"]] = r["VECode"]
    ours = identifiers(code) if others else set()
    for invoice, other in others.items():
        if ours and ours & identifiers(other):
            yield message("bill_contact", invoice=invoice, number=nr, contact=other)


def _waiting_warnings(session, register, header, lines, record_id, current_lines):
    from . import comparisons, records, unconfirmed_payments

    warnings = []
    reader = comparisons._Reader(session, records._now(), seconds=1)

    def read(reg, fields, span, matrix=""):
        head, rows = fields.split(), matrix.split()
        names = head + rows
        if reader.remaining() <= 0 or records._read_refusal(reg, head[0], names):
            return
        declared = register_fields.declared(session, reg, fetch=False)
        if declared and records._not_declared(reg, declared, names):
            return
        data = comparisons._read(reader, comparisons.PAYMENTS, reg, head, rows, {}, "en",
                                 period=span, record_cap=records.READ_CAP)
        return data if isinstance(data, list) else None

    try:
        if register == "VIVc":
            for warning in bill_warnings(read, header, record_id):
                warnings.append(warning)
        elif register == "ExpVc":
            # A receipt split across accounts needs one warning. All lines share one second.
            read_once = cache(read)
            seen = set()
            for row in _merged_lines(lines, current_lines):
                code, nr = row.get("VECode", "").strip(), row.get("DocNr", "").strip()
                pair = code.casefold(), nr.casefold()
                if code and nr and pair not in seen:
                    seen.add(pair)
                    warnings.extend(bill_warnings(read_once, {"VECode": code, "InvoiceNr": nr},
                                                  same_contact_only=True))
        else:
            buy = register == "OPVc"
            key, value, currency = ("VISerNr", "PInvVal", "PInvCurncy") if buy else ("InvoiceNr", "InvVal", "InvCurncy")
            numbers = {str(r[key]).strip().lstrip("0") for r in _merged_lines(lines, current_lines) if r.get(key)}
            if not numbers:
                return []
            amounts = {}
            for r in unconfirmed_payments.documents(read, buy) or []:
                if r["SerNr"] == record_id or r.get(key) not in numbers:
                    continue
                kind = ("also_ordered" if r.get("OrderedFlag") == "1" else "also_draft") if buy else "also_receipt"
                group = kind, r[key], r["SerNr"], r.get(currency, "")
                amounts[group] = amounts.get(group, 0) + Decimal(r.get(value) or 0)
            for (kind, invoice, document, unit), amount in amounts.items():
                warnings.append(message(kind, invoice=invoice, document=document,
                                        amount=unconfirmed_payments.amount("en", amount, unit)))
    except Exception:
        pass  # An optional check cannot stop the plan or erase an earlier warning.
    if len(warnings) > 10:
        warnings[10:] = [message("also_more", n=len(warnings) - 10)]
    return warnings


def _paid_bills(session, lines):
    """{line: supplier, the supplier's number and currency} of a supplier payment: the person approves money by more than our number."""
    names, deadline = {}, monotonic() + 10
    for line in lines[:30]:
        number = str(_fields_of(line).get("VISerNr") or "").strip().lstrip("0")
        if not number.isdecimal() or (left := deadline - monotonic()) <= 0:
            continue
        try:
            found = write_outcome.checked_records(_get(session, "/VIVc", sort="SerNr", range=f"{number}:{number}",
                                                       fields="SerNr,VECode,VEName,InvoiceNr,CurncyCode", timeout=left), "VIVc")
        except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain):
            raise
        except Exception:           # a help for the reader, never a stop
            continue
        bill = next((r for r in found if r.get("SerNr") == number), None)
        if bill:
            who = " ".join(filter(None, (bill.get("VEName", "").strip()[:30], f"({bill['VECode']})" if bill.get("VECode") else "")))
            names[str(line["line"])] = ", ".join(filter(None, (who, bill.get("InvoiceNr", "").strip(), bill.get("CurncyCode", ""))))
    return names


def _expense_warnings(lines: list, current_lines: dict | None) -> list:
    """Check the resulting lines the plan writes, including their unchanged fields."""
    warnings = []
    for line in lines:
        number = line["line"]
        row = {k.casefold(): v for k, v in (current_lines or {}).get(number, {}).items()}
        row.update({k.casefold(): v for k, v in _fields_of(line).items()})
        if not str(row.get("vatcode") or "").strip():
            warnings.append(message("expense_vat_missing", line=str(number)))
        if not str(row.get("accnumber") or "").strip():
            warnings.append(message("expense_account_missing", line=str(number)))
        saved = (current_lines or {}).get(number)
        if saved and line.get("AccNumber") and line["AccNumber"] != saved.get("AccNumber") and not {
                "Comment", "VATCode", "VATSum"} <= line.keys():
            warnings.append(message("expense_account_changed", line=str(number)))
    return warnings


def payment_warnings(session, register: str, lines: list, current: dict | None = None,
                     current_lines: dict | None = None) -> list:
    """Measured 2026-12-03 (write recipes section 8c): Books accepts an incoming payment above an
    invoice's open amount, also on an invoice paid already, and leaves the customer in credit.
    The preview says so; nothing is refused (Kaupo 2026-11-24: no more walls). Only a sure case
    warns: a failed or substituted read, or an invoice in another currency, says nothing.
    A change to a draft payment (an amount alone, or its OK) is checked as the whole payment will
    stand: its lines now with the planned fields over them. An approved payment is already in
    the open amount, so it is not compared again."""
    if register.casefold() != "ipvc":
        return []
    if current is not None:
        if str(current.get("OKFlag", "")).strip() == "1":
            return []
        lines = _merged_lines(lines, current_lines)
    paid, unsure, fees = {}, set(), []
    for line in lines:
        named = {str(k).casefold(): v for k, v in _fields_of(line).items()}
        fee = _bank_fee(named)
        if fee:
            fees.append(fee)
        number = str(named.get("invoicenr") or "").strip()
        if not re.fullmatch(r"[0-9]{1,12}", number):     # "²" passes isdigit, not int (Sol)
            continue
        number = str(int(number))                         # Books keeps 5, not 005
        value = _amount(named.get("recval"))
        if value is None:
            unsure.add(number)                            # a total without it would be too low
        else:
            paid[number] = money_total((paid.get(number, Decimal(0)), value))
    warnings = []
    for number, value in paid.items():
        if number in unsure:
            continue
        span = "%s:%s" % (number, number)
        try:
            response = session.rest_get("/ARVc", sort="InvoiceNr", range=span,
                                        fields="InvoiceNr,RVal,BookRVal", timeout=30)
            rows = write_outcome.checked_records(response, "ARVc")
            echo = erp.data_attrs(response.body)
        except Exception:  # a warning only: no read, no warning
            continue
        # Books echoes what it read; a missing or substituted span or key proves nothing.
        if echo.get("range", "").strip() not in (number, span) or echo.get("sort", "InvoiceNr") != "InvoiceNr":
            continue
        rows = [r for r in rows if str(r.get("InvoiceNr", "")).strip() == number]
        amounts = [(_amount(r.get("RVal")), _amount(r.get("BookRVal"))) for r in rows]
        if any(o is None or b is None or b != o for o, b in amounts):
            continue                                      # another currency or unreadable
        try:
            warning = _overpaid(number, value, money_total(o for o, _ in amounts))
        except ArithmeticError:       # An extreme amount cannot be compared reliably.
            continue
        if warning:
            warnings.append(warning)
    return warnings + fees


def _bank_fee(named: dict) -> Optional[dict]:
    """Measured 2026-12-04 (write recipes section 8c): Books books RecVal against the invoice and
    the fee apart (bank account credit, bank services debit); RecVal 48.10 + fee 1.50 left 1.50
    open on a 49.60 invoice. Every fee that is a number other than zero is named; the note
    says nothing about the bank line, which is in the bank's currency (Sol review and re-check of
    eea52159)."""
    raw = str(named.get("bankfeeval") or "").strip()
    try:
        amount = Decimal(raw)
    except (ArithmeticError, ValueError):
        return None
    if not amount.is_finite() or amount == 0:
        return None
    number = str(named.get("invoicenr") or "").strip()
    if number:
        return message("bank_fee_invoice", fee=raw, invoice=number)
    return message("bank_fee_line", fee=raw)


def _overpaid(number: str, value: Decimal, still_open: Decimal) -> Optional[dict]:
    if value <= still_open:
        return None
    more = pad_money(format(money_total((value, still_open.copy_negate())), "f"))
    if still_open <= 0:
        return message("payment_already_paid", invoice=number, excess=more)
    return message("payment_overpaid", invoice=number, open=pad_money(format(still_open, "f")),
                   payment=pad_money(format(value, "f")), excess=more)


CREDIT_HISTORY_LIMIT = 10


def _invoice_number(value) -> str:
    number = str(value or "").strip()
    return number.lstrip("0") if re.fullmatch(r"[0-9]+", number) else ""


def _effective_credit_header(header, current=None):
    return {k.casefold(): v for fields in (current or {}, header) for k, v in fields.items()}


def _credit_read(session, register, path, *, lines=False, missing_ok=False, **params):
    response = session.rest_get(path, timeout=30, **params)
    if missing_ok and getattr(response, "status", None) == 404:
        return [], {}
    rows = write_outcome.checked_records(response, register, lines=lines)
    if not write_outcome.has_data_root(response.body):
        raise write_outcome.ReadFailed("Incomplete Books data")
    return rows, erp.data_attrs(response.body)


def _return_delivery_rows(session, header: dict, lines: list, current=None, current_lines=None) -> list:
    """Link new returns to delivery rows before approval. Only warn when confirming an existing return."""
    from . import comparisons, records

    delivery = header.get("SHNr", (current or {}).get("SHNr", ""))
    if not delivery.strip(" 0") or (current is not None and header.get("OKFlag") != "1"):
        return []

    # records_with_lines drops empty tags but keeps SHRow "0". A caller's field always wins.
    rows = dict(current_lines or {})
    for line in lines:
        n = line["line"]
        rows[n] = {**rows[n], **line} if n in rows else line
    missing = {n: row for n, row in rows.items() if row.get("ArtCode") and "SHRow" not in row}
    if not missing:
        return []

    number = _invoice_number(delivery)
    names = ["SerNr", "ArtCode"]
    if any(row.get("SerialNr") for row in missing.values()):
        names.append("SerialNr")
    delivered = {}
    try:
        if (number and not records._read_refusal("SHVc", "SerNr", names)
                and not comparisons._listing(session, "SHVc", names)):
            found, echo = _credit_read(session, "SHVc", _record_path("SHVc", number),
                                       lines=True, fields=",".join(names))
            if (len(found) == 1 and _invoice_number(found[0][0].get("SerNr")) == number
                    and echo.get("register", "SHVc") == "SHVc"
                    and echo.get("range", "").strip() in ("", number, f"{number}:{number}")):
                delivered = found[0][1]
    except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain, erp.RestApiNotAllowed):
        raise
    except Exception:
        pass  # An unreadable delivery leaves the same warning as no matching item.

    entry = register_fields.declared(session, "RetVc", fetch=False) or {}
    fill = current is None and "SHRow" in (entry.get("lines") or ())
    warnings = []
    for n, row in missing.items():
        item = row["ArtCode"].casefold()
        candidates = [i for i, source in delivered.items() if source.get("ArtCode", "").casefold() == item]
        if serial := row.get("SerialNr"):
            matches = [i for i in candidates if delivered[i].get("SerialNr") == serial]
            if len(matches) == 1:
                candidates = matches
        # The parser numbers lines from 1. Books takes the original zero-based rownumber.
        if fill and len(candidates) == 1:
            row["SHRow"] = str(candidates[0] - 1)
        else:
            warnings.append(message("return_delivery_row", rows=n, delivery=delivery,
                                    candidates=", ".join(str(i - 1) for i in candidates)))
    return warnings


def _credit_open_amount(session, number, invoice_currency, credit_currency):
    span = "%s:%s" % (number, number)
    rows, echo = _credit_read(session, "ARVc", "/ARVc", sort="InvoiceNr", range=span,
                              fields="InvoiceNr,RVal,BookRVal,ARCurncyCode")
    if echo.get("range", "").strip() not in (number, span) or echo.get("sort", "InvoiceNr") != "InvoiceNr":
        return None
    if not rows and bool(invoice_currency) != bool(credit_currency):
        return None
    currency = invoice_currency or credit_currency
    amounts = []
    for row in rows:
        value, base = _amount(row.get("RVal")), _amount(row.get("BookRVal"))
        row_currency = row.get("ARCurncyCode", "").casefold()
        if (_invoice_number(row.get("InvoiceNr")) != number or value is None or value != base
                or (credit_currency and not invoice_currency and not row_currency)
                or (currency and row_currency and currency != row_currency)):
            return None
        amounts.append(value)
    return money_total(amounts)


def _credit_items(lines):
    items = {}
    for line in lines:
        if item := line.get("ArtCode"):
            items.setdefault(item.casefold(), []).append(line)
    return items


def _credit_quantity(lines):
    quantities = [_amount(line.get("Quant")) for line in lines]
    return (sum(quantities, Decimal(0))
            if all(value is not None and value >= 0 for value in quantities) else None)


def _credit_line_warnings(number, lines, invoice_lines, approved_lines, still_open):
    warnings = []
    invoiced = _credit_items(invoice_lines)
    credited = _credit_items(approved_lines)
    for item, planned in _credit_items(lines).items():
        original = invoiced.get(item, [])
        invoiced_qty = _credit_quantity(original)
        credited_qty = _credit_quantity(credited.get(item, []))
        planned_qty = _credit_quantity(planned)
        if None not in (invoiced_qty, credited_qty, planned_qty):
            remaining = max(Decimal(0), invoiced_qty - credited_qty)
            if planned_qty > remaining:
                warnings.append(message("credit_quantity", item=planned[0]["ArtCode"],
                                        quantity=str(planned_qty), remaining=str(remaining), invoice=number))
        prices = [_amount(line.get("Price")) for line in original]
        if prices and None not in prices:
            highest = max(prices)
            for line in planned:
                price = _amount(line.get("Price"))
                if price is not None and price > highest:
                    warnings.append(message("credit_price", item=line["ArtCode"], price=str(price),
                                            highest=str(highest), invoice=number))

    products = [(_amount(line.get("Quant")), _amount(line.get("Price"))) for line in lines
                if any(line.get(field) for field in ("ArtCode", "Quant", "Price"))]
    if products and all(qty is not None and qty >= 0 and price is not None
                        for qty, price in products):
        total = money_total(qty * price for qty, price in products)
        if total > 0 and total > still_open:
            warnings.append(message("credit_total", total=pad_money(format(total, "f")),
                                    open=pad_money(format(still_open, "f")), invoice=number))
    return warnings


def credit_note_warnings(session, header, lines, current=None, current_lines=None) -> list:
    """Require a valid invoice for the credit, then compare it and its earlier credits."""
    effective = _effective_credit_header(header, current)
    if _amount(effective.get("invtype")) != 3 or (current or {}).get("OKFlag") == "1":
        return []
    number = _invoice_number(effective.get("credinv"))
    if not number:
        return [message("credit_missing_invoice")]
    unchecked = f"Could not check invoice {number}. Nothing was planned. Try again."
    try:
        originals, echo = _credit_read(
            session, "IVVc", "/IVVc/" + number, lines=True, missing_ok=True,
            fields="SerNr,CustCode,OKFlag,CurncyCode,TransDate,ArtCode,Quant,Price")
    except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain):
        raise
    except Exception:
        raise ChangeError(unchecked) from None

    span = f"{number}:{number}"
    if (echo.get("register", "IVVc") != "IVVc"
            or echo.get("range", "").strip() not in ("", number, span)):
        raise ChangeError(unchecked)
    if not originals:
        raise ChangeError(f"Invoice {number} was not found. Give the right invoice number in CredInv. "
                          "Nothing was planned.")
    if len(originals) != 1 or _invoice_number(originals[0][0].get("SerNr")) != number:
        raise ChangeError(unchecked)
    invoice, invoice_lines = originals[0]
    if invoice.get("OKFlag") != "1":
        raise ChangeError(f"Invoice {number} is not approved. Approve it first in Excellent Books. "
                          "Nothing was planned.")
    invoice_customer = invoice.get("CustCode", "").casefold()
    if not invoice_customer:
        raise ChangeError(unchecked)
    if invoice_customer != effective.get("custcode", "").casefold():
        raise ChangeError(f"Invoice {number} belongs to another customer. Use the invoice's own "
                          "customer on the credit note. Nothing was planned.")
    planned = _merged_lines(lines, current_lines)
    stock = [] if (current or {}).get("UpdStockFlag") == "1" else credit_stock_warning(
        session, number, invoice.get("TransDate", ""), {line.get("ArtCode", "").upper() for line in planned})
    return _compare_credit(session, number, invoice, invoice_lines, effective, planned, current) + stock


def credit_stock_warning(session, number, day, items=None) -> list:
    """Goods that the invoice took out of stock come back only with the credit note's own tick (measured 2026-12-25).
    The item history is the proof: Books decides for each invoice row, whatever the invoice's tick says."""
    if not day:
        return []
    moved = year_check._optional(
        session, "ItemHistVc", "TransDate FileName TransNr ArtCode Qty StockAffectf Invalid", period=f"{day}:{day}",
        filters={"filter.FileName": "IVVc", "filter.TransNr": number}) or []
    codes = {r.get("ArtCode", "") for r in moved
             if r.get("FileName") == "IVVc" and r.get("TransNr") == number and r.get("StockAffectf") == "1"
             and r.get("Invalid") != "1" and r.get("Qty", "").startswith("-")}
    codes = sorted(c for c in codes if c and (items is None or c.upper() in items))
    return [message("credit_stock", invoice=number, codes=codes)] if codes else []


def _compare_credit(session, number, invoice, invoice_lines, effective, planned, current) -> list:
    """The invoice's open amount and earlier credits against the planned rows."""
    span = f"{number}:{number}"
    unavailable = message("credit_unavailable", invoice=number)
    currency = invoice.get("CurncyCode", "").casefold()
    planned_currency = effective.get("curncycode", "").casefold()
    differ = currency and planned_currency and currency != planned_currency
    if differ:
        unavailable = message("credit_currency_mismatch", invoice=number)
    try:
        still_open = None if differ else _credit_open_amount(session, number, currency, planned_currency)
    except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain):
        raise
    except Exception:  # an advisory read can fail without blocking the plan
        still_open = None
    try:
        credits, echo = _credit_read(
            session, "IVVc", "/IVVc", lines=True, sort="CredInv", range=span,
            limit=CREDIT_HISTORY_LIMIT, fields="SerNr,InvType,CredInv,OKFlag,Invalid,Sum4,ArtCode,Quant")
        if echo.get("range", "").strip() not in (number, span) or echo.get("sort") != "CredInv":
            return [unavailable]
        if any(_invoice_number(note.get("CredInv")) != number or not note.get("SerNr")
               for note, _ in credits):
            return [unavailable]
    except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain):
        raise
    except Exception:  # an advisory read can fail without blocking the plan
        return [unavailable]

    earlier = [(note, rows) for note, rows in credits
               if note.get("InvType") == "3" and note.get("Invalid") != "1"
               and note["SerNr"] != (current or {}).get("SerNr")]
    history = []
    for note, _ in earlier:
        entry = {"number": note["SerNr"], "approved": note.get("OKFlag") == "1"}
        if "Sum4" in note:
            entry["total"] = note["Sum4"]
        history.append(entry)
    if still_open is None:      # nothing to compare with: the earlier credit notes still count
        return ([message("credit_earlier", invoice=number, history=history)] if history else []) + [unavailable]
    summary = {"invoice": number, "open": pad_money(format(still_open, "f"))}
    if history:
        summary["history"] = history
    if len(credits) >= CREDIT_HISTORY_LIMIT:
        key = "credit_history_limited" if history else "credit_history_limited_empty"
        return [message(key, limit=CREDIT_HISTORY_LIMIT, **summary)]
    warnings = [message("credit_history" if history else "credit_history_empty", **summary)]
    if not invoice_lines or any(not rows for note, rows in earlier if note.get("OKFlag") == "1"):
        return warnings + [unavailable]
    approved_lines = [line for note, rows in earlier if note.get("OKFlag") == "1"
                      for line in rows.values()]
    try:
        return warnings + _credit_line_warnings(
            number, planned, invoice_lines.values(),
            approved_lines, still_open)
    except ArithmeticError:
        return warnings + [unavailable]


CONTROL_REFUSAL = ("%s holds a line break, tab, invisible character, special space or other "
                   "control character. The approval page cannot show it apart from a space or "
                   "from nothing, so it is not written. Write the value on one line with plain "
                   "spaces. Nothing was planned.")
# Cc controls; Cf invisible format marks (zero-width space and joiner, BOM, soft hyphen, text
# direction overrides); Zl/Zp line and paragraph separators; any space but the plain one
# (a no-break or figure space looks like a space). Sol review of 41d7c81, MUST.
# Co private use has no agreed look. Letters that render blank: braille blank and the Hangul
# fillers (re-check of dcd94b9).
# Cn unassigned and Cs lone surrogates: no agreed look either, and a surrogate cannot even be
# encoded (Sol re-check of dcd94b9). U+034F, the combining grapheme joiner, shows as nothing.
_UNSEEN = {"Cc", "Cf", "Cn", "Co", "Cs", "Zl", "Zp"}
_BLANK_LETTERS = {"\u2800", "\u3164", "\u115f", "\u1160", "\uffa0", "\u034f"}


def has_control(value) -> bool:
    """A character the approval page cannot show as what it is, anywhere in the value. The one
    rule for every write tool: record changes, items, contacts and receipts (Task 22 gate, A
    NIT-1)."""
    return any(unicodedata.category(c) in _UNSEEN or c in _BLANK_LETTERS
               or (unicodedata.category(c) == "Zs" and c != " ")
               for c in str(value if value is not None else ""))


def _check_controls(header: dict, lines: list) -> None:
    """Refuses a value with a control character: the approval page shows a line break or a tab
    like a space, so the person could not see what is sent (Sol review 2026-11-18, MUST 5)."""
    for fields in [header] + lines:
        for name, value in fields.items():
            if name != "line" and has_control(value):
                raise ChangeError(CONTROL_REFUSAL % name)


def _check_approval(register: str, header: dict, lines: list, record_id: str) -> bool:
    """Refuses un-OK and Invalid. True when the change sets an approval."""
    _normalise_flags(register, header, lines)
    fields = approval_fields(register)
    approving = False
    for name, value in list(header.items()) + [(k, v) for r in lines for k, v in r.items()]:
        folded = str(name).casefold()
        off = record_id and folded in fields and value != "1"
        if off or (folded in INVALID_FIELDS and value not in ("", "0")):
            raise ChangeError("Taking the approval (%s) off a document or marking it invalid is "
                              "not done through this connector. A person does it in Excellent "
                              "Books, where the correction is visible." % name)
        approving = approving or (folded in fields and value == "1")
    return approving


def _check_required(register: str, header: dict, lines: list, record_id: str,
                    current_lines=None) -> None:
    """Refuses writes with missing required fields, naming Books' error code when known."""
    folded = register.casefold()

    def refuse(field, where=""):
        source = write_outcome.FIELD_SOURCES.get(field.casefold())
        if (folded, field.casefold()) in REQUIRED_WHY:
            raise ChangeError(REQUIRED_WHY[(folded, field.casefold())]
                              % (" (%s)" % source if source else ""))
        error = REQUIRED_CODES.get(field.casefold())
        said = ' (its error %s, "%s")' % error if error else ""
        raise ChangeError("Excellent Books refuses a %s without %s%s%s. "
                          "Nothing was planned. Give %s%s and plan again."
                          % (register, field, where, said, field,
                             " (%s)" % source if source else ""))

    if not record_id:
        for field in REQUIRED_ON_CREATE.get(folded, ()):
            given = next((v for k, v in header.items() if k.casefold() == field.casefold()), "")
            if not str(given).strip():
                refuse(field)
        for field in REQUIRED_ON_ANY_CREATE_LINE.get(folded, ()):
            if not any(k.casefold() == field.casefold() and str(v).strip()
                       for line in lines for k, v in line.items()):
                source = write_outcome.FIELD_SOURCES.get(field.casefold())
                raise ChangeError("Give %s on at least one %s line%s and plan again."
                                  % (field, register, " (%s)" % source if source else ""))
    for line in lines:
        existing = record_id and line["line"] in (current_lines or {})
        for field in REQUIRED_ON_LINE.get(folded, ()):
            key = next((k for k in line if k.casefold() == field.casefold()), None)
            if existing and key is None:
                continue                   # an existing line keeps the value it has
            if not str(line.get(key, "") if key else "").strip():
                refuse(field, " on line %d" % line["line"])


def _check_hints(register: str, header: dict) -> None:
    for name in header:
        for (reg, field), better in FIELD_HINTS.items():
            if reg == register.casefold() and field.casefold() == str(name).casefold():
                raise ChangeError("%s has no %s field: Excellent Books drops it without saying "
                                  "so. Its free-text field is %s. Nothing was planned; plan "
                                  "again with %s." % (register, name, better, better))


def _read_whole(session, register: str, record_id: str, *, created_with_files=False) -> tuple:
    """(the record's header, {line: fields}, its raw XML) or (None, {}, ""). A record that is
    not the one asked for is None too: a path the ERP read as the whole register must not stand
    in for it.

    The raw XML is the record element's content: what the parser leaves out (empty values,
    attributes, fields after </rows>, a repeated tag) still counts in the fingerprint. Its own
    opening tag is left out: measured 2026-11-17, a single-record read carries the server's
    newest `sequence` there, which moves when anything on the server is written."""
    response = _get(session, _record_path(register, record_id))
    if response is None:
        return None, {}, ""
    for raw, (header, lines) in zip(erp._elements(response.body, register),
                                    erp.records_with_lines(response.body, register)):
        if created_with_files:
            # Use judge_create's normalization for the lookup and the subsequent proof.
            if register.casefold() not in COMPOSITE_KEYS:
                for name in ("SerNr", "Code"):
                    if name in header:
                        header[name] = write_outcome._clean(header[name])
            if register.casefold() == "pldefvc" and header.get("StartDate"):
                header["StartDate"] = dates.to_wire(
                    "StartDate", header["StartDate"], lambda: _fresh_date_format(session), date_only=True)
        if register.casefold() in ("plvc", "pldefvc"):
            # Part by part, never the joined text (Sol review 2026-12-03): "<list>/<item>" is
            # the price for everyone, never a customer's own price.
            # Without case, as Books matches codes (measured 2026-12-04: "zzl1045a/<item>"
            # answered with the ZZL1045A price).
            if tuple(p.casefold() for p in _key_parts(register, header)) == tuple(
                    p.casefold() for p in record_id.split("/")):
                return header, lines, raw
            continue
        keys = ((_composite_id(register, header),) if register.casefold() in COMPOSITE_KEYS
                else (header.get("SerNr"), header.get("Code")))
        if record_id in keys:
            return header, lines, raw
    problems = erp.reply_problems(response.text)
    if problems:
        # An HTTP 200 carrying an error is not "no such record".
        raise ErpRefused("Excellent Books answered with an error when this connector read %s %s: "
                         "%s. Nothing was written." % (register, record_id, problems))
    if not write_outcome.has_data_root(response.body):
        raise ErpRefused("Excellent Books did not return a data document for %s %s." %
                         (register, record_id))
    return None, {}, ""


# A code typed in other letters (1.0.91). Books finds "a1" for "A1" too, and keeps a code on a document as it was sent.
_CODE_FIELDS = {"custcode": "CUVc", "cucode": "CUVc", "invoicetocode": "CUVc", "vecode": "CUVc", "artcode": "INVc",
                "itemcode": "INVc", "item": "INVc", "plcode": "PLDefVc"}
_CODE_KEYS = {"invc": "Code", "cuvc": "Code", "pldefvc": "Code", "plvc": "ArtCode"}


def own_letters(codes, typed: str) -> str:
    """The code as Books has it. A code that exists as it was typed, or in two other spellings, stays as it is."""
    same = {code for code in codes if code.casefold() == typed.casefold()}
    return same.pop() if len(same) == 1 else typed


def _own_codes(session, rows, skip=()) -> None:
    """Item, customer, supplier and price list codes in the letters of their cards. A failed read leaves them as typed."""
    seen = {}
    for fields in rows:
        for name, code in fields.items():
            card = _CODE_FIELDS.get(name.casefold())
            if card and name.casefold() not in skip and code.upper() != code.lower():
                if (card, code) not in seen:
                    if len(seen) == 30:         # one read each, as in _preview_rows
                        return
                    seen[card, code] = (_read_card(session, card, code, "Code") or {}).get("Code") or code
                fields[name] = seen[card, code]


def _find_whole(session, register: str, record_id: str) -> tuple:
    """The record's number or code as Books has it, and `_read_whole` of that record."""
    found = _read_whole(session, register, record_id)
    sort = _CODE_KEYS.get(register.casefold())
    stored = found[0] and _composite_id(register, found[0])
    # _read_whole compares the letters of an item and a contact, not those of a price and a price list.
    if not sort or found[0] and (stored == record_id or register.casefold() in ("invc", "cuvc")):
        return (record_id, *found)
    code = record_id.split("/")[1 if sort == "ArtCode" else 0]
    try:
        response = _get(session, "/" + register, sort=sort, range=f"{code}:{code}",
                        fields="PLCode,ArtCode,CustCode" if sort == "ArtCode" else "Code,StartDate" if register.casefold() == "pldefvc" else "Code")
        keys = [_composite_id(register, record) for record in write_outcome.checked_records(response, register)]
    except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain):
        raise
    except Exception:
        keys = []
    if not keys:                # the preview shows the record that Books gives for these letters
        return (stored or record_id, *found)
    own = own_letters(keys, record_id)
    if stored != own:           # the path found nothing, or the same code in other letters
        found = _read_whole(session, register, own)
        if found[0] is not None and _composite_id(register, found[0]) != own:
            found = None, {}, ""
    return (own, *found)


def _read(session, register: str, record_id: str) -> tuple:
    """(the record's header, {line: fields}) or (None, {})."""
    header, lines, _ = _read_whole(session, register, record_id)
    return header, lines


def _check_manual_transaction(session, record_id: str, header: dict) -> list:
    year_codes = set()
    try:
        response = session.rest_get("/YearBlock")
        if (response.status == 200 and write_outcome.has_data_root(response.body)
                and not erp.reply_problems(response.body)):
            years = [line for _, lines in erp.records_with_lines(response.body, "YearBlock") for line in lines.values()]
            year_codes = {line["IntYc"] for line in years if "IntYc" in line}
    except Exception:
        pass  # An unreadable fiscal-year setting cannot establish that the transaction is manual.
    if not year_codes:
        raise ErpRefused("Excellent Books' fiscal-year codes could not be verified in YearBlock, "
                         "so transaction %s cannot be changed. Nothing was written." % record_id)
    if header["IntYc"] not in year_codes:
        raise ChangeError("Transaction %s was made by Excellent Books from a document, so it is "
                          "not changed through this connector. Correct the source document in "
                          "Excellent Books, or plan a new correcting journal entry." % record_id)
    return years


_TR_RATES = ("FrRate", "ToRateB1", "ToRateB2", "BaseRate1", "BaseRate2")
_TR_SIDES = {"DebVal": "CredVal", "CredVal": "DebVal", "DebVal2": "CredVal2", "CredVal2": "DebVal2",
             "CurDebVal": "CurCredVal", "CurCredVal": "CurDebVal"}
# Books recalculates currency amounts if the base amount follows them (probe C).
_TR_WIRE = ("AccNumber", "Curncy", *_TR_RATES, *_TR_SIDES, "Objects", "VATCode", "Comment", "CompCode",
            "BranchCode", "ExtraComment", "TaxTemplateCode", "Qty", "NomVal")
_TR_READ = ("IntYc", "Number", "TransDate", "Comment", "stp", "ovst", *_TR_WIRE)
_TR_NUMERIC = frozenset((*_TR_RATES, *_TR_SIDES, "Qty", "NomVal", "ovst"))
_TR_SYSTEM = frozenset((
    "stp", "ovst", "SerNr", "DueDate", "UpdDate", "BRSerNr", "BRRowNr", "Typ", "CorspSer", "Sign",
    "OldTransDate", "CorrNr", "CorrDate", "CorrYc", "Reconsf", "ReconCode", "ReconDate", "ACShort",
    "TAccNumber", "TFromFileName", "TFromCode", "SAFTType", "RvrsVATCode"))


def _reversal_text(language, key, **args):
    return preview_texts.render(message("reversal_" + key, **args), language)


def _reversal_source(session, source, language):
    from . import documents, records

    for register, names in (("TRVc", _TR_READ),
                            ("YearBlock", ("IntYc", "StartDate", "EndDate"))):
        if refused := records._read_refusal(register, "", names):
            raise ChangeError(refused["why"])
    key = source.removeprefix("TRVc:")
    if re.fullmatch(r"[^/:\s]+\.[0-9]+", key):
        resolved = documents._printed_transaction(session, key, 30)
        if isinstance(resolved, dict):
            if resolved["error"] == "printed_number_unavailable":
                raise ChangeError(_reversal_text(language, "id"))
            raise ChangeError(resolved["why"])
        key = "/".join(resolved)
    elif not source.startswith("TRVc:") or not _TRANSACTION_ID.fullmatch(key):
        raise ChangeError(_reversal_text(language, "id"))
    header, rows, raw = _read_whole(session, "TRVc", key)
    if header is None:
        raise ChangeError(_reversal_text(language, "missing", entry=key))
    years = _check_manual_transaction(session, key, header)
    return key, header, rows, fingerprint(header, rows, raw), years


def _reversal_rows(rows, language):
    result, omitted = [], set()
    for number, row in rows.items():
        if row.get("ovst", "0") != "0":
            continue
        if row.get("stp") != "1":
            raise ChangeError(_reversal_text(language, "type", line=number, kind=row.get("stp", "–")))
        omitted.update(k for k in _public_fields(row, "TRVc") if k not in _TR_WIRE and k not in _TR_SYSTEM)
        line = {_TR_SIDES.get(k, k): row[k] for k in _TR_WIRE if k in row}
        for k in ("Qty", "NomVal"):
            if k in row:
                if not _WIRE_NUMBER.fullmatch(row[k]):
                    raise ChangeError(_reversal_text(language, "value", line=number, field=k))
                line[k] = format(Decimal(row[k]).copy_negate(), "f")
        result.append(line)
    return result, omitted


def _posting_value(field, value):
    # Account and object codes keep leading zeros. Books omits zero amounts.
    if field in _TR_NUMERIC:
        if not value:
            return Decimal(0)
        if _WIRE_NUMBER.fullmatch(value):
            return Decimal(value)
    return value


def _existing_reversal(session, source, day, lines):
    """One optional indexed read. Compare posting fields in order, never the generated header comment."""
    from . import records

    if records._read_refusal("TRVc", "TransDate", _TR_READ):
        return
    span = f"{day}:{day}"
    try:
        reply = session.rest_get("/TRVc", sort="TransDate", range=span, timeout=4)
        entries = write_outcome.checked_records(reply, "TRVc", lines=True)
    except (erp.SignInAgain, erp.CompanyAccessError):
        raise
    except (erp.ErpError, OSError, erp.HTTPException):
        return
    echo = erp.data_attrs(reply.body)
    if echo.get("sort") != "TransDate" or echo.get("range") not in (day, span):
        return

    def posting(row):
        return tuple(_posting_value(k, row.get(k)) for k in _TR_WIRE)

    expected = [posting(line) for line in lines]
    for head, rows in entries:
        key = _composite_id("TRVc", head)
        if head.get("TransDate") != day or key == source or not _TRANSACTION_ID.fullmatch(key):
            continue
        active = [r for r in rows.values() if r.get("ovst", "0") == "0"]
        if (len(active) == len(lines) and all(r.get("stp") == "1" for r in active)
                and [posting(r) for r in active] == expected):
            return key
    return ""  # The read succeeded and no reversal matched. None means the check failed.


def _preview_name(record):
    name = record and record.get("Name")
    if name and not has_control(name):
        return privacy.mask_private_keys(name)[0]


def _check_contact(session, register: str, header: dict, current=None, *,
                   read_currency=False, preview=None, card=None, more=()) -> Optional[str]:
    """`card`, a dict, gets the contact's fields. `more` are read in the same call. If that fails, the
    needed fields are read alone."""
    side = CONTACT_SIDE.get(register.casefold())
    if not side:
        return
    field, flag, word = side
    code = next((v for k, v in header.items() if k.casefold() == field), "")
    if flag and not code and current:
        # An update that does not name the contact still goes to the record's own one.
        code = next((v for k, v in current.items() if k.casefold() == field), "")
    if not code:
        return
    # One key value is a range on the index, never a filter (CLAUDE.md, measured up to 100x).
    needed = [part for part in ("Code", flag, "CurncyCode" if read_currency else None,
                                "Name" if preview is not None else None) if part]

    def read(fields):
        response = _get(session, "/CUVc", fields=",".join(fields), sort="Code", range="%s:%s" % (code, code))
        rows = erp.list_records(response.body if response else b"", "CUVc")
        own = own_letters((r.get("Code", "") for r in rows), code)
        return [r for r in rows if r.get("Code") == own]

    found = []
    if more:
        try:
            found = read([*needed, *more])
        except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain):
            raise
        except Exception:
            pass
    found = found or read(needed)
    if not found:
        if not flag:
            raise ChangeError("Excellent Books has no contact with the code %s. Use the code of an "
                              "existing customer or supplier (find_records on CUVc). Nothing was "
                              "planned." % code)
        raise ChangeError(f"Excellent Books has no contact with the code {code}. CustCode takes the code, "
                          "not the name. Find it with find_records on CUVc.")
    if flag and str(found[0].get(flag) or "") != "1":
        entry = json.dumps({"code": code, "role": "customer"}, ensure_ascii=False)
        raise ChangeError(f"The contact {code} is not marked as {word}. "
                          f"plan_contacts with {entry} adds the Customer tick. Then plan the invoice again.")
    if preview is not None and (name := _preview_name(found[0])):
        preview["contact_name"] = name
    if card is not None:
        card.update(found[0])
    return found[0].get("CurncyCode") if read_currency else None


def _read_card(session, register, code, fields="Code,Name", *, timeout=None):
    """Return a preview card, {} for an empty answer, or None for an inconclusive read."""
    try:
        span = f"{code}:{code}"
        response = _get(session, "/" + register, sort="Code", range=span, fields=fields, timeout=timeout)
        records = write_outcome.checked_records(response, register)
        if not records:
            echo = erp.data_attrs(response.body)
            if (echo.get("register", register) != register or echo.get("sort", "Code") != "Code"
                    or echo.get("range") not in (code, span)):
                return None
            return {}
        # Books finds "a1" for "A1": the card is the right one, whatever letters the row has.
        own = own_letters((record.get("Code", "") for record in records), code)
        return next((record for record in records if record.get("Code") == own), None)
    except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain):
        raise
    except Exception:
        return None


def _preview_rows(session, preview, lines, warnings):
    """Names, warnings and the total. Returns the item cards it read."""
    codes = dict.fromkeys(line["ArtCode"] for line in lines if line.get("ArtCode"))
    cards = {}
    fields = "Code,Name,PriceFactor" + (receipt_warnings.extra_fields(session, "INVc", "InPrice")
                                        if preview["register"].casefold() == "povc" else "")
    if len(codes) <= 30:
        deadline = monotonic() + 10
        for code in codes:
            remaining = deadline - monotonic()
            if remaining <= 0:
                break
            cards[code] = _read_card(session, "INVc", code, fields, timeout=remaining)
        own = {code: card["Code"] for code, card in cards.items() if card}
        for line in lines:
            if line.get("ArtCode") in own:
                line["ArtCode"] = own[line["ArtCode"]]
        cards = {own.get(code, code): card for code, card in cards.items()}
        codes = dict.fromkeys(own.get(code, code) for code in codes)
        missing = [code for code, card in cards.items() if card == {} and re.fullmatch(r"[\w ./-]+", code)]
        if len(missing) == 1:
            warnings.append(message("unknown_item_code", code=missing[0]))
        elif missing:
            warnings.append(message("unknown_item_codes", codes=missing[:10], more=max(0, len(missing) - 10)))
        if monotonic() >= deadline:
            cards.clear()   # Never show partial names or a total after the deadline.
        names = {code: name for code, card in cards.items() if (name := _preview_name(card))}
        if names:
            # A code is data. As a dictionary key it could look like a secret field.
            preview["item_names"] = {str(line["line"]): names[line["ArtCode"]] for line in lines
                                     if line.get("ArtCode") in names}

    items = [line for line in lines if line.get("ArtCode") or "Quant" in line or "Price" in line]
    if preview["register"].casefold() in ("ivvc", "orvc", "qtvc") and any(
            line.get("ArtCode") and not line.get("Price") for line in items):
        preview["price_note"] = message("row_without_price")
        return cards
    # A discount, or a price for several units (PriceFactor), makes quantity x price another sum.
    if not items or any(word in key.casefold() for line in items for key in line
                        for word in ("reb", "disc", "pricefactor")):
        return cards
    if any(not cards.get(code) or _amount(cards[code].get("PriceFactor") or 1) not in (0, 1) for code in codes):
        return cards
    if all(_WIRE_NUMBER.fullmatch(line.get(key, "")) for line in items for key in ("Quant", "Price")):
        sums = (Decimal(line["Quant"]) * Decimal(line["Price"]) for line in items)
        if preview["register"].casefold() == "povc":        # Books adds the rounded rows (order 114, recipes section 5)
            sums = (row.quantize(Decimal("0.01"), ROUND_HALF_UP) for row in sums)
        total = money_total(sums)
        if total.adjusted() < AMOUNT_DIGITS:
            preview["rows_total"] = str(total.quantize(Decimal("0.01"), ROUND_HALF_UP))
    return cards


def _code_key(header: dict) -> Optional[str]:
    """The record key a create names itself (Code or SerNr), or None."""
    return next((k for k in header if k.casefold() in KEY_FIELDS), None)


def _resolve_price_list(session, code: str) -> Optional[str]:
    """The record_id of the price list `code`: "<code>", or "<code>/<start date>" for a list
    with dates (Books keys it so, and one code holds one period), or None."""
    if _read(session, "PLDefVc", code)[0] is not None:
        return code
    response = _get(session, "/PLDefVc", sort="Code", range=code)
    found = [h for h in (erp.list_records(response.body, "PLDefVc") if response else [])
             if str(h.get("Code") or "").casefold() == code.casefold()
             and str(h.get("StartDate") or "").strip()]
    return _composite_id("PLDefVc", found[0]) if len(found) == 1 else None


def _price_warnings(session, header: dict, preview=None) -> list:
    """A customer's own price is used only on that customer's own price list (measured
    2026-12-04: on another list Books ignored it and the quotation took the base price)."""
    customer, price_list = (str(header.get(k) or "").strip() for k in ("CustCode", "PLCode"))
    if not customer:
        return []
    try:
        response = _get(session, "/CUVc/" + urllib.parse.quote(customer, safe=""))
        found = [h for h in (erp.list_records(response.body, "CUVc") if response else [])
                 if h.get("Code") == customer]
    except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain):
        raise               # the session's own answers (Sol re-check of 35d339a2)
    except Exception:
        return []           # a warning that cannot be read never blocks the plan
    if not found:
        return []
    if preview is not None and (name := _preview_name(found[0])):
        preview["contact_name"] = name
    own = str(found[0].get("PLCode") or "").strip()
    if own == price_list:
        return []
    if own:
        return [message("price_list_mismatch", customer=customer, own_list=own, proposed_list=price_list)]
    return [message("price_list_missing", customer=customer, proposed_list=price_list)]


def _refuse_existing_code(session, register: str, header: dict) -> None:
    folded = register.casefold()
    if folded in OPTIONAL_KEY_PARTS:
        # Sol review of 9e7d245f, MUST 1: a "/" in a part reads as another key, and such a code
        # is not reachable through the REST API at all (measured 2026-12-04, item ZZP1045/9).
        slashed = [k for k in header if "/" in str(header[k])
                   and k in (COMPOSITE_KEYS.get(folded) or ("Code",)) + (OPTIONAL_KEY_PARTS[folded],)]
        if slashed:
            raise ChangeError("%s holds \"/\", which the Excellent Books API cannot read back, so "
                              "this is not written through this connector. Nothing was planned. "
                              "Enter it in Excellent Books itself." % ", ".join(slashed))
    if register.casefold() == "plvc" and all(str(header.get(k, "")).strip()
                                             for k in COMPOSITE_KEYS["plvc"]):
        price = _composite_id(register, header)
        if _read(session, register, price)[0] is not None:
            whose = (" for customer %s" % header["CustCode"]
                     if str(header.get("CustCode") or "").strip() else "")
            raise ChangeError("Item %s has a price on price list %s%s already. Nothing was "
                              "planned: to change it, plan an update with record_id '%s'."
                              % (header["ArtCode"], header["PLCode"], whose, price))
        return
    if register.casefold() == "pldefvc" and str(header.get("Code") or "").strip():
        # One code holds one period (measured 2026-12-04: a second answered 1545).
        found = _resolve_price_list(session, str(header["Code"]).strip())
        if found:
            raise ChangeError("A price list with the code %s exists already. Nothing was planned: "
                              "to change it, plan an update with record_id '%s'."
                              % (header["Code"], found))
        return
    for key in [k for k in header if k.casefold() in KEY_FIELDS]:
        if _read(session, register, header[key])[0] is not None:
            raise ChangeError("A %s record with the %s %s exists already. Nothing was planned: "
                              "to change it, plan an update with record_id %s." % (
                                  register, "code" if key.casefold() == "code" else "number",
                                  header[key], header[key]))


def fingerprint(header: dict, lines: dict, raw: str = "") -> str:
    """Hash everything read, including secret-named fields and each line's number, and the
    record's raw XML (`_read_whole`) for what the parser does not see.

    The parsed header and lines are order-independent; values, field presence and row numbers
    are not. The raw XML is hashed as Books sent it, so a reordered or respelled record counts
    as a change: deliberately conservative (a refused write, never a missed change; two reads
    of an unchanged record were byte-identical, measured 2026-11-17).
    The input is the parsed document from _read_whole, not its filtered public preview.
    """
    canonical = json.dumps((header, lines, raw), sort_keys=True, ensure_ascii=False,
                           separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _public_fields(fields: dict, register: str) -> dict:
    return {k: v for k, v in fields.items() if not privacy.is_secret_field(k, register=register)}


def _fields_of(line: dict) -> dict:
    return {k: v for k, v in line.items() if k != "line"}


# A person's identity and health data on a contact are entered in Books, never by an AI (Kaupo,
# 2026-12-01, review S3 and its S2 list). RegNr1/RegNr2 hold a person's code but a company's
# registry numbers, so they are refused on a person only.
CONTACT_PERSON_FIELDS = frozenset(name.casefold() for name in (
    "BirthDate", "Birthday", "BirthPlace", "BirthCountry", "Ethnicity", "IDNr", "PassportNr",
    "SocialSecurityNr", "CPRNr", "VisaNr", "MilitaryDocNr", "Nationality", "Gender", "MarStatus",
    "Age", "HealthStatus", "HealthIssues", "Disability", "DisabledStatus"))
CONTACT_PERSON_ONLY = ("regnr1", "regnr2")


def _check_contact_fields(header: dict, lines: list) -> Optional[str]:
    """Refuse personal fields before discovery. Return a registration number field that needs
    the contact's kind checked, or None."""
    names = {name.casefold(): name for fields in (header, *lines) for name in fields}
    for field in sorted(CONTACT_PERSON_FIELDS & names.keys()):
        raise ChangeError(CONTACT_FIELD_REFUSAL % names[field])
    found = next((names[f] for f in CONTACT_PERSON_ONLY if f in names), None)
    if found is None:
        return None
    if any(name.casefold() == "custtype" and _flag(name, value) != "0"
           for name, value in header.items()):
        raise ChangeError(CONTACT_FIELD_REFUSAL % found)
    return found


_PLAN_LIMIT = "The files in one plan can total at most 50 MB."
_INLINE_LIMIT = "For files over 5 MB, use the approval page or a local path."
_PATH_CHANGED = "The file changed since the preview. Nothing was sent. Plan the change again."
PATH_UNAVAILABLE = "A local path is unavailable here. Choose the file on the approval page."
_DEVICE = re.compile(r"con|conin\$|conout\$|prn|aux|nul|(?:com|lpt)[1-9¹²³]", re.I)
_PRIVATE_KEY = re.compile(rb"-----BEGIN [^-\r\n]*PRIVATE KEY-----")
_JSON_SETTING = re.compile(rb'"(?:%s)"\s*:' % "|".join(credentials.CONFIG_KEYS).encode("ascii"), re.I)


def _check_path_name(raw: str) -> None:
    """Reject network paths and Windows devices without consulting the filesystem."""
    name = raw.replace("\\", "/")
    if name.startswith(("//", "/??/", "/dev/")) or "\0" in name:
        raise ChangeError(PATH_UNAVAILABLE)
    # Only a drive letter may precede a colon. Reject URLs and alternate data streams.
    tail = re.sub(r"^[A-Za-z]:(?=/)", "", name)
    parts = tail.casefold().split("/")
    if ":" in tail or any(_DEVICE.fullmatch(part.split(".", 1)[0].rstrip()) for part in parts):
        raise ChangeError(PATH_UNAVAILABLE)
    leaf = parts[-1].rstrip(" .")
    if (any(part.rstrip(" .") == ".ssh" for part in parts)
            or leaf in {".env", config.PLUGIN_SETTINGS_NAME} or leaf.startswith(".env.")
            or leaf.endswith((".pem", ".key", ".ppk", ".p12", ".pfx"))
            or leaf.startswith(("id_rsa", "id_ed25519", "id_ecdsa", "id_dsa"))
            or "credential" in leaf):
        raise ChangeError(PATH_UNAVAILABLE)


def _path_for_comparison(path: Path) -> Path:
    """macOS realpath can keep the caller's spelling on a case-insensitive volume."""
    if sys.platform in ("darwin", "win32"):
        return Path(str(path).casefold())
    return path


def _connector_link(path: Path, roots) -> bool:
    """Resolving a hard link does not reveal the original settings or key filename."""
    if path.stat().st_nlink < 2:
        return False
    for protected in (config.ENV_FILE, config.plugin_settings_file()):
        if protected.is_file() and os.path.samefile(path, protected):
            return True
    for root in roots:
        if not root.is_dir():
            continue
        for entry in root.iterdir():
            try:
                _check_path_name(entry.name)
            except ChangeError:
                if entry.is_file() and os.path.samefile(path, entry):
                    return True
    return False


def _local_path(raw: str) -> Path:
    try:
        mode = config.mode()
        if mode not in ("plugin", "local") or any(
                key.startswith("OIDC_") and os.environ[key].strip() for key in os.environ):
            raise ChangeError(PATH_UNAVAILABLE)
        _check_path_name(raw)
        path = Path(raw).resolve(strict=True)
        _check_path_name(str(path))
        roots = (config.data_dir(), config.PROJECT_ROOT,
                 *(config.plugin_data_dir(folder) for folder in apps.FOLDER.values()))
        candidate = _path_for_comparison(path)
        if (any(candidate.is_relative_to(_path_for_comparison(root.resolve())) for root in roots)
                or candidate == _path_for_comparison(config.ENV_FILE)
                or _connector_link(path, roots)):
            raise ChangeError(PATH_UNAVAILABLE)
        return path
    except (OSError, RuntimeError, ValueError):
        raise ChangeError(PATH_UNAVAILABLE) from None


def _path_file(path: Path, limit: int, too_large: str, reservation=None) -> AttachedFile:
    try:
        if not path.is_file():
            raise ChangeError("Choose a readable local file or use the approval page.")
        size = path.stat().st_size
        if size > limit:
            raise ChangeError(too_large)
        if reservation is not None:
            reservation.reserve(reservation.size + attachments.planned_size(path.name, size))
        # Bound the read even if another process replaces or extends the file after stat.
        with path.open("rb") as stream:
            data = stream.read(size + 1)
    except (OSError, ValueError):
        raise ChangeError("Could not read the local file. Choose it on the approval page.") from None
    if len(data) > size:
        raise ChangeError("The file changed while it was being read. Try again when it stops changing.")
    if not data:
        raise ChangeError("Choose a non-empty file on the approval page.")
    _check_file_content(data)
    return AttachedFile(path.name, data)


def _check_file_content(data: bytes, refusal: str = PATH_UNAVAILABLE) -> None:
    # Also recognise ASCII configuration keys in UTF-16 and in otherwise binary files.
    content = data.replace(b"\0", b"")
    if (_PRIVATE_KEY.search(content) or _JSON_SETTING.search(content)
            or credentials.looks_like_config(content.decode("latin-1"))):
        raise ChangeError(refusal)


def reread_path_file(slot: dict) -> AttachedFile:
    """Recheck the planned local file before any upload."""
    path = _local_path(slot["path"])
    if str(path) != slot["path"]:
        raise ChangeError(_PATH_CHANGED)
    f = _path_file(path, slot["size"], _PATH_CHANGED)
    if f.size != slot["size"] or f.sha256 != slot["sha256"]:
        raise ChangeError(_PATH_CHANGED)
    return f


def _inline_bytes(encoded: str) -> bytes:
    encoded = "".join(encoded.split())
    encoded = re.sub(r"^data:[^;,]+;base64,", "", encoded, flags=re.I)
    if len(encoded) > 4 * ((attachments.MAX_INLINE_BYTES + 2) // 3):
        raise ChangeError(_INLINE_LIMIT)
    try:
        data = base64.b64decode(encoded, validate=True)
    except ValueError:
        raise ChangeError("Give valid base64 or choose the file on the approval page.") from None
    if len(data) > attachments.MAX_INLINE_BYTES:
        raise ChangeError(_INLINE_LIMIT)
    if not data:
        raise ChangeError("Give base64 for a non-empty file or choose one on the approval page.")
    _check_file_content(data, "This file appears to contain connector settings or a private key. "
                              "Choose a different file on the approval page.")
    return data


def _plan_files(session, register, record_id, attach, preview, payload, reservation) -> tuple:
    if len(attach) > attachments.MAX_FILES:
        raise ChangeError(f"Attach at most {attachments.MAX_FILES} files in one plan.")
    remaining = attachments.MAX_PLAN_BYTES
    writes, slots, shown = [], [], []
    for number, entry in enumerate(attach):
        slot = dict(slot=number, register=register, record_id=record_id)
        if not isinstance(entry, dict) or not all(isinstance(v, str) for v in entry.values()):
            raise ChangeError("Each attachment needs a file_name or path with text values.")
        if entry.keys() == {"path"}:
            route = "path"
            path = _local_path(entry["path"])
            f = _path_file(path, remaining, _PLAN_LIMIT, reservation)
            slot["path"] = str(path)
        elif entry.keys() == {"file_name", "base64"}:
            route = "inline"
            f = AttachedFile(entry["file_name"], _inline_bytes(entry["base64"]))
            reservation.reserve(reservation.size + attachments.upload_size(f))
        elif entry.keys() == {"file_name"}:
            route = "page"
            f = AttachedFile(entry["file_name"], b"")
        else:
            raise ChangeError("Give file_name with optional base64, or path alone.")
        if not f.stored_name:
            raise ChangeError("Give a file name that Excellent Books can store.")
        remaining -= f.size
        if remaining < 0:
            raise ChangeError(_PLAN_LIMIT)
        write = approval.file_triple(session, slot, f)
        pending = route == "page"
        if pending:
            write = (*write[:2], f"pending-file-slot:{number}")
        writes.append(write)
        slots.append(dict(slot, route=route, sha256=None if pending else f.sha256,
                          size=None if pending else f.size))
        shown.append(dict(slot=number, route=route, file_name=f.stored_name,
                          kb=None if pending else f.kb))
        if route == "path":
            shown[-1]["path"] = slot["path"]
    if attachments.duplicate_slots(shown):
        raise ChangeError(preview_texts.attachment_tool_message(message("attach_duplicate"), payload["preview_language"]))
    payload["attach"] = slots
    preview["attachments"] = shown
    return tuple(writes)


def plan(session, store: approval.PlanStore, register, fields=None, rows=None,
         record_id=None, *, language: str | None = None, attach=None, from_record=None) -> dict:
    """Checks the change and returns its preview and plan_id. Writes nothing."""
    drawn = _draft(session, register, fields, rows, record_id, language=language, attach=attach,
                   from_record=from_record)
    if isinstance(drawn, dict):
        return drawn                            # stopped by the control file
    register = drawn.payload["register"]
    if register == "PUVc" and drawn.writes:
        from . import receipts_to_confirm
        receipts_to_confirm.add_checks(session, drawn, receipts_to_confirm.reader(session))
    if PRICE_FIELDS.get(register) in dict(drawn.payload["header"]):
        if terms := _price_terms(session, drawn.payload["document_header"] or dict(drawn.payload["header"]), register, {}):
            drawn.preview["price_terms"] = terms
    return _issue_change(session, store, *drawn[:3], attach, drawn.before, approving=drawn.approving)


class Draft(NamedTuple):
    """One checked change, not issued yet."""
    preview: dict
    payload: dict
    writes: tuple
    before: str
    approving: bool
    source: tuple = ()          # a conversion: the source document, (header, rows)


def _check_activity_task(current, language):
    if current and current.get("TodoFlag") == "6":
        raise ChangeError(page_texts.translated(language, "approval.task"))


def _invoice_usercode(session, language):
    from . import approval_decide
    try:
        return approval_decide._person(session)
    except ValueError as exc:
        raise ChangeError(page_texts.translated(language, "invoice.sign_in")) from exc


def _draft(session, register, fields, rows, record_id, *, language, attach=None, from_record=None) -> Draft | dict:
    stopped = control.register_refusal(register, write=True)   # before the listing is read
    if stopped:
        return stopped
    if from_record is not None:
        if register.casefold() != "trvc":
            raise ChangeError(_reversal_text(language, "id"))
        conflicts = [k for k, given in (("rows", rows is not None), ("record_id", record_id),
                                        ("attach", attach is not None)) if given]
        if conflicts:
            raise ChangeError(_reversal_text(language, "arguments", names=", ".join(conflicts)))
    if attach is not None and not isinstance(attach, list):
        raise ChangeError("Give attach as a list of files.")
    file_register = _FILE_NAMES.get(str(register).strip().casefold())
    if attach and file_register in attachments.LINK_REGISTERS:
        if session.system_version is None and not session.cookie:
            session.login()
        if not erp.supports_link_files(session.system_version):
            raise ChangeError(page_texts.translated(language, "link.build"))
        if file_register != "ExpVc" and not str(record_id or "").strip():
            raise ChangeError(page_texts.translated(language, "link.existing"))
    attach_only = bool(attach) and not fields and not rows
    confirms = bool(str(record_id or "").strip()) and not rows and not attach and isinstance(fields, dict) and [str(k).casefold() for k in fields] == ["okflag"]
    register = _register(register, attaching=bool(attach), writing_fields=not attach_only, language=language, confirming=confirms)
    _check_write_crash(session, register)
    if register.casefold() == "pivc" and str(record_id or "").strip():
        raise ChangeError(page_texts.translated(language, "purchase_item.change"))
    record_id = _record_id(register, record_id)
    if attach and register in attachments.LINK_REGISTERS:
        _check_link_right(session, register, language)
    if record_id and register.casefold() == "pldefvc" and "/" not in record_id:
        record_id = _resolve_price_list(session, record_id) or record_id
    if fields is not None and not isinstance(fields, dict):
        raise ChangeError("fields is a set of field names and values.")
    header = {str(k): _value(v) for k, v in (fields or {}).items()}
    years, reversal_id, source_digest = None, "", ""
    if from_record is not None:
        if extra := header.keys() - {"TransDate", "Comment"}:
            raise ChangeError(_reversal_text(language, "fields", names=", ".join(sorted(extra))))
        if not header.get("TransDate"):
            raise ChangeError(_reversal_text(language, "date"))
        reversal_id, original, source_rows, source_digest, years = _reversal_source(session, from_record, language)
        rows, omitted = _reversal_rows(source_rows, language)
        # Write recipes section 19 verified a 300-character comment.
        comment = _reversal_text(language, "comment", entry=reversal_id)
        if original.get("Comment"):
            comment += ": " + original["Comment"]
        header.setdefault("Comment", comment[:300])
    lines = _lines(rows, update=bool(record_id))
    if len(lines) > MAX_ROWS:
        raise ChangeError("%d lines is more than this connector writes at once (%d). Import a "
                          "file in Excellent Books instead." % (len(lines), MAX_ROWS))
    if attach_only and not record_id:
        raise ChangeError("Give the number or code of an existing record to attach files.")
    if attach_only:
        record_id, current, current_lines, raw = _find_whole(session, register, record_id)
        if current is None:
            raise ChangeError("No %s record %s was found." % (register, record_id))
        if register == "ActVc":
            _check_activity_task(current, language)
        preview = {"status": "planned", "register": register, "action": "update",
                   "record_id": record_id, "note": approval.APPLY_NOTE,
                   "document_now": {"header": _public_fields(current, register),
                                    "lines": {n: _public_fields(v, register)
                                              for n, v in current_lines.items()}}}
        payload = {"register": register, "record_id": record_id, "preview_language": language,
                   "header": (), "lines": (), "variants": (), "before": (), "line_before": (),
                   "document_header": current, "document_lines": current_lines,
                   "system_version": getattr(session, "system_version", None),
                   **unfinished_write.plan_identity(session)}
        return Draft(preview, payload, (), fingerprint(current, current_lines, raw), False)
    if not header and not lines:
        raise ChangeError("There is nothing to write: give at least one field.")
    new_claim = not record_id and register.casefold() == "expvc"
    if new_claim:
        person_source = claim_plan.person(session, header)
        if not person_source:
            _check_required(register, header, lines, record_id)  # Before even fetching the listing.
        if any(k.casefold() == "curncycode" for line in lines for k in line):
            raise ChangeError(page_texts.translated(language, "claim.currency"))
    contact_reg_nr = register.casefold() == "cuvc" and _check_contact_fields(header, lines)
    register, entry = _listing(session, register)
    # Again on Books' own spelling: the listing may resolve "excautotaskvc" to a name a
    # case-sensitive W1 pattern closes (Task 22 gate round 4, Sol MUST).
    _register(register, attaching=bool(attach), language=language, confirming=confirms)
    if reason := vivc_build_reason(register, getattr(session, "system_version", None), session):
        raise VivcBuildUnverified(reason)
    current, current_lines, current_raw = None, {}, ""
    if contact_reg_nr and record_id:
        # A read error keeps its own answer (review S3 of 2026-12-01); both fail closed.
        record_id, current, current_lines, current_raw = _find_whole(session, register, record_id)
        # Books leaves CustType out of a one-record read when it is 0, a company (measured
        # on pkorea 1377, review M1 of 2026-12-01); a person reads "1".
        if any(name.casefold() == "custtype" and str(value).strip() not in ("", "0")
               for name, value in (current or {}).items()):
            raise ChangeError(CONTACT_FIELD_REFUSAL % contact_reg_nr)
    _check_controls(header, lines)
    _check_hints(register, header)
    _check_reserved(register, header, lines)
    _check_posting_ticks(register, header, lines)
    header, lines, entry = _check_names(session, entry, register, header, lines)
    if record_id and register.casefold() == "expvc":
        for line in lines:
            claim_plan.order_fields(line)
    _check_payment_fields(register, header, lines)
    _check_lengths(register, header)
    # Before _dates, which copies the header into a quotation's variants: the whole-number rewrite
    # ("3.0" -> "3") must reach every copy (Sol re-check of d30cf770, MUST). Ticks first: "true" on
    # an approval field typed M4Int is a tick, not a number.
    _normalise_flags(register, header, lines)
    is_invoice = register.casefold() == "ivvc"
    is_activity = register.casefold() == "actvc"
    if is_invoice and not record_id:
        named = _effective_credit_header(header)
        if _amount(named.get("invtype")) == 3 and not _invoice_number(named.get("credinv")):
            raise ChangeError("Give CredInv as the credited invoice number in digits and plan again.")
    zero_checks = _check_numbers_and_times(entry, header, lines)
    _check_price_decimals(register, header, lines)
    supplier, terms = None, []
    if not record_id:
        if register.casefold() == "povc":
            supplier, terms = purchase_lines.supplier(session, header)
        if new_claim:
            claim = claim_plan.fill_claim(session, header, lines, language, person_source)
            if "error" in claim:
                return claim
            _check_controls(header, lines)
            header, lines, entry = _check_names(session, entry, register, header, lines)
        _check_required(register, header, lines, record_id)
    # Before _dates, which copies the header. Cards that are read below anyway give their letters there (as_on_card, _preview_rows).
    contact = CONTACT_SIDE.get(register.casefold(), (None,))[0] or not record_id and {
        "orvc": "custcode", "qtvc": "custcode", "povc": "vecode", "vivc": "vecode"}.get(register.casefold())
    skip = {contact, "artcode" if not record_id and register.casefold() in (
        "ivvc", "orvc", "qtvc", "povc") else None}
    if register == "PIVc" and ":" in header.get("ItemCode", ""):
        skip.add("itemcode")
    _own_codes(session, [header, *lines], skip)
    header, lines, shown, date_format, variants, date_checks = _dates(
        session, entry, register, header, lines, record_id)
    if register.casefold() == "trvc":
        # Sol review 2026-12-02: a key here could move an entry under a document's code.
        own = sorted({k for k in list(header) + [n for line in lines for n in line]
                      if str(k).casefold() in ("intyc", "number")})
        if own:
            raise ChangeError("%s is not set through this connector: Excellent Books numbers "
                              "a journal entry itself. Nothing was planned." % ", ".join(own))
    if register.casefold() == "plvc" and record_id:
        # CustCode too (measured 2026-12-04): a PATCH of CustCode made the list price one
        # customer's own, and every other customer on the list lost it.
        own = [k for k in header if k.casefold() in ("plcode", "artcode", "custcode")]
        if own:
            raise ChangeError("%s names the price itself and is not changed through this "
                              "connector: plan a new price on that list, for that item or for "
                              "that customer. Nothing was planned." % ", ".join(own))
        if any(k.casefold() == "exvatprice" and not str(v).strip() for k, v in header.items()):
            raise ChangeError(PRICE_NEEDED % "")
    if register.casefold() == "pldefvc" and record_id:
        own = [k for k in header if k.casefold() == "startdate"]
        if own:
            raise ChangeError("StartDate is part of a price list's key in Excellent Books (a list "
                              "with dates is kept under its code and start date), so it is not "
                              "changed through this connector. Change it in Excellent Books "
                              "itself. Nothing was planned.")
    key = [k for k in header if k.casefold() in KEY_FIELDS]
    if attach and not record_id and any(not header[k].strip() for k in key):
        raise ChangeError("A record number or code cannot be blank when attaching files.")
    if record_id and key:
        raise ChangeError("%s is the record's own number or code and is not changed through "
                          "this connector." % ", ".join(key))
    if record_id and is_activity:
        # A request to clear OKFlag on a done activity gets the same refusal as any other edit.
        current, current_lines, current_raw = _read_whole(session, register, record_id)
        _check_activity_task(current, language)
        if current and str(current.get("OKFlag", "")).strip() == "1":
            raise ChangeError(DONE_ACTIVITY_REFUSED % record_id)
    approving = _check_approval(register, header, lines, record_id)

    preview = {"status": "planned", "register": register,
               "action": "update" if record_id else "create"}
    before, line_before = {}, {}
    invoice_usercode = None
    if record_id:
        if not (contact_reg_nr or is_activity):
            record_id, current, current_lines, current_raw = _find_whole(session, register, record_id)
        if current is None:
            raise ChangeError("No %s record %s was found." % (register, record_id))
        if register.casefold() == "trvc":
            years = _check_manual_transaction(session, record_id, current)
        # Review 2026-11-30 MUST: an ordered payment waits for the bank; only a draft changes.
        if register.casefold() in ("opvc", "ppvc") and any(
                str(v).strip() == "1" for k, v in current.items()
                if k.casefold() in ("orderedflag", "doneflag")):
            kind = "Supplier" if register.casefold() == "opvc" else "Personnel"
            raise ChangeError("%s payment %s is already ordered in Excellent Books, so it "
                              "is not changed through this connector: only a draft is. Change "
                              "it in Excellent Books itself. Nothing was planned." % (kind, record_id))
        if register.casefold() == "orvc" and str(current.get("OKFlag", "")).strip() == "1":
            raise ChangeError(APPROVED_ORDER_REFUSED % record_id)
        if is_invoice and str(current.get("OKFlag", "")).strip() == "1":
            if set(header) != {"ClientContact"} or lines or attach:
                others = [k for k in header if k != "ClientContact"]
                others.extend(k for line in lines for k in line if k != "line")
                if attach:
                    others.append("attach")
                why = APPROVED_INVOICE_REFUSED % record_id
                if others != ["OKFlag"]:        # confirming it again is not a wish to change a field
                    why += " " + page_texts.translated(language, "invoice.only_contact").format(
                        fields=", ".join(others or ["rows"]))
                raise ChangeError(why)
            if not erp.supports_1381(getattr(session, "system_version", None)):
                raise ChangeError(page_texts.translated(language, "invoice.build"))
            if not re.fullmatch("[1-9][0-9]*", record_id) or current.get("SerNr") != record_id:
                raise ChangeError(APPROVED_INVOICE_REFUSED % record_id)
            _check_lengths(register, header, limits={"ClientContact": 60})
            invoice_usercode = _invoice_usercode(session, language)
        if register.casefold() == "vivc" and str(current.get("OKFlag", "")).strip() == "1":
            raise ChangeError(APPROVED_PURCHASE_INVOICE_REFUSED % record_id)
        if register.casefold() == "expvc" and str(current.get("OKFlag", "")).strip() == "1":
            raise ChangeError(APPROVED_EXPENSE_CLAIM_REFUSED % record_id)
        if register.casefold() == "puvc" and str(current.get("OKFlag", "")).strip() == "1":
            raise ChangeError(CONFIRMED_RECEIPT_REFUSED % record_id)
        _check_required(register, header, lines, record_id, current_lines)

    review = approvals.review(session, register, record_id, approving, language,
                              header={**(current or {}), **header},
                              before_change=current if lines or len(header) > 1 else None)
    if isinstance(review, dict):
        return review
    return_warnings = []
    if register == "RetVc":
        return_warnings = _return_delivery_rows(session, header, lines, current, current_lines)
    if record_id:
        before = {k: current.get(k, "") for k in header}
        preview["record_id"] = record_id
        preview["document_now"] = {
            "header": _public_fields(current, register),
            "lines": {n: _public_fields(v, register) for n, v in current_lines.items()}}
        preview["fields"] = [{"field": k, "before": before[k], "after": v}
                             for k, v in header.items()]
        shown = []
        for line in lines:
            now = current_lines.get(line["line"])
            if now is None:
                line_before[line["line"]] = None          # must still be absent at apply
                shown.append(dict({"line": line["line"], "new_line": True}, **_fields_of(line)))
                continue
            now = _public_fields(now, register)
            line_before[line["line"]] = {k: now.get(k, "") for k in _fields_of(line)}
            shown.append({"line": line["line"],
                          "fields": [{"field": k, "before": now.get(k, ""), "after": v}
                                     for k, v in _fields_of(line).items()],
                          "line_now": now})
        if lines:
            preview["lines"] = shown
    else:
        _refuse_existing_code(session, register, header)
        preview["fields"] = [dict({"field": k, "value": v}, **shown.get(k, {}))
                             for k, v in header.items()]
        # A field the create leaves to Books (QTVc ValidUntilDate with no date given).
        preview["fields"] += [dict({"field": k}, **extra) for k, extra in shown.items()
                              if k not in header]
        if lines:
            preview["lines"] = lines

    def as_on_card(card):
        """The contact's code in the letters of its card, in all that is shown and sent."""
        name = next((k for k in header if k.casefold() == contact), None)
        if name and card.get("Code"):
            for fields in (header, *variants):
                fields[name] = card["Code"]
            next(f for f in preview["fields"] if f["field"] == name)["after" if record_id else "value"] = card["Code"]

    effective = _effective_credit_header(header, current) if is_invoice else {}
    planned_fields = {k.casefold() for k in header}
    setting_customer = not record_id or "custcode" in planned_fields
    use_default_currency = (_amount(effective.get("invtype")) == 3 and setting_customer
                            and "curncycode" not in planned_fields)
    about_customer = customer_lines.applies(register, header, current, approving)
    more, card = customer_lines.card_fields(session) if about_customer else (), {}
    default_currency = _check_contact(session, register, header, current, card=card, more=more,
                                      read_currency=use_default_currency,
                                      preview=preview if (is_invoice or is_activity) and not record_id else None)
    as_on_card(card)
    warnings = payment_warnings(session, register, lines, current if record_id else None,
                                current_lines if record_id else None)
    warnings += return_warnings + review
    if not record_id and register.casefold() == "opvc":
        warnings.append(message("payment_draft"))
    if not record_id and register.casefold() == "cuvc" and not planned_fields & {"cutype", "vetype"}:
        warnings.append(message("contact_default"))
    if is_invoice:
        credit_header = dict(header, CurncyCode=default_currency) if default_currency else header
        warnings += credit_note_warnings(session, credit_header, lines, current, current_lines)
    if new_claim:
        preview["claim_sources"] = claim["sources"]
        if not approving and len(claim["warnings"]) == 1:
            preview["warning"] = claim["warnings"][0]
        else:
            warnings += claim["warnings"]
    elif register.casefold() == "expvc":
        warnings += _expense_warnings(lines, current_lines)
    if register.casefold() == "plvc":
        warnings = list(warnings or []) + _price_warnings(
            session, current if record_id else header, preview=None if record_id else preview)
        if not record_id and (item := header.get("ArtCode")):
            if name := _preview_name(_read_card(session, "INVc", item)):
                preview["item_name"] = name
        if record_id and len(record_id.split("/")) == 2:
            # Sol check of b9d9b7b3: a customer's own price stays as it is (measured 12-04).
            warnings.append(message("price_list_edit", list=record_id.split("/")[0], record_id=record_id))
    if _own_register(register, getattr(session, "system_version", None)):
        warnings.append(message("own_register", register=register))
    build = getattr(session, "system_version", None)
    if reason := vivc_build_reason(register, build, session):
        raise VivcBuildUnverified(reason)
    code = next((v for k, v in header.items() if k.casefold() == contact), "")
    if not record_id and code and register.casefold() not in CONTACT_SIDE:
        card = supplier if supplier is not None else _read_card(session, "CUVc", code, ",".join(("Code", "Name", *more)))
        if more and not card:
            card = _read_card(session, "CUVc", code)
        if card == {}:                  # read, and not there. None: the read failed
            warnings.append(message("contact_missing", code=code))
        card = card or {}
        as_on_card(card)
        if name := _preview_name(card):
            preview["contact_name"] = name
    warnings += terms
    if not record_id and lines and register.casefold() in ("ivvc", "orvc", "qtvc", "povc"):
        cards = _preview_rows(session, preview, lines, warnings)
        if supplier is not None:
            warnings += purchase_lines.show(session, preview, header, lines, supplier, cards)
    day = header.get("TransDate", (current or {}).get("TransDate") if approving else None)
    if reversal_id:
        old_day = original.get("TransDate", "")
        warnings.append(message("reversal_source", entry=reversal_id, day=year_check._show(old_day) or "–",
                                comment=original.get("Comment", "–")))
        if omitted:
            warnings.append(message("reversal_omitted", names=", ".join(sorted(omitted))))
        if any(line.get("VATCode") for line in lines):
            warnings.append(message("reversal_vat", day=year_check._show(day)))
        if day < old_day:
            warnings.append(message("reversal_earlier"))
        match = _existing_reversal(session, reversal_id, day, lines)
        if match is None:
            warnings.append(message("reversal_unchecked"))
        elif match:
            warnings.append(message("reversal_already", entry=match))
    warnings += year_check.plan_warnings(session, register, day, approving, years=years)
    if about_customer:
        # First: a closed customer stops the document in Books.
        warnings[:0] = customer_lines.plan_lines(
            session, register, header, current, lines, card if is_invoice or not record_id else None,
            record_id=record_id, approving=approving, current_lines=current_lines, preview=preview)
    if register in ("IPVc", "OPVc", "ExpVc") or register == "VIVc" and not record_id:
        warnings += _waiting_warnings(session, register, header, lines, record_id, current_lines)
    if register == "OPVc" and (names := _paid_bills(session, lines)):
        preview["item_names"] = names
    if approving and [name.casefold() for name in header] == ["okflag"]:
        if register == "VIVc":                  # the check of a new one; two of one plan with one number are found too
            warnings += _waiting_warnings(session, register, current, (), record_id, None)
        elif register == "IVVc" and current.get("UpdStockFlag") == "1" and not (
                current.get("OrderNr") or "").strip("0 "):          # with an order Books ignores the tick
            warnings.append(message("invoice_stock"))
    if warnings:
        preview["warnings"] = warnings
    if approving:
        preview["warning"] = (payment_warning(register, header)
                              if register.casefold() in PAYMENT_REGISTERS else APPROVE_WARNING)
        if is_activity and header.get("OKFlag") == "1":
            preview["warning"] = ACTIVITY_DONE_WARNING
    elif not record_id and register.casefold() == "trvc":
        preview["warning"] = message("journal_saved")
    preview["note"] = approval.APPLY_NOTE
    payload = {
        "register": register, "record_id": record_id, "preview_language": language,
        "header": tuple(header.items()),
        # What each bound write sends in the header, in envelope order (TEXT_DATES fallbacks).
        "variants": tuple(tuple(v.items()) for v in variants),
        "lines": tuple((line["line"], tuple(_fields_of(line).items())) for line in lines),
        "before": tuple(before.items()),
        "line_before": tuple((n, None if v is None else tuple(v.items()))
                             for n, v in sorted(line_before.items())),
        "document_header": current, "document_lines": current_lines,
        "system_version": build,
        "date_format": date_format,
        "date_checks": date_checks,
        "zero_checks": zero_checks,
        **unfinished_write.plan_identity(session)}
    if invoice_usercode:
        payload["invoice_usercode"] = invoice_usercode
        url = erp.invoice_contact_url(session.cfg, record_id, invoice_usercode)
        write = ("POST", url.removeprefix(session.cfg.origin), erp.invoice_contact_body(header["ClientContact"]))
        return Draft(preview, payload, (write,), fingerprint(current, current_lines, current_raw), False)
    if reversal_id:
        # A normal POST. The conversion executor reserves "from_record" for linked documents.
        payload["reversal_of"] = reversal_id
    path = (urllib.parse.urlsplit(session.cfg.api_base).path.rstrip("/")
            + _record_path(register, record_id or None))
    writes = tuple(("PATCH" if record_id else "POST", path,
                    _form(variant, [(r["line"], _fields_of(r)) for r in lines],
                          approval_fields(register),
                          register.casefold() in APPROVAL_FIELDS,
                          BEFORE_LINES.get(register.casefold(), frozenset())).decode("ascii"))
                   for variant in variants)
    return Draft(preview, payload, writes,
                 fingerprint(current, current_lines, current_raw) if record_id else source_digest, approving)


# One yes for several records: new purchase orders (1.0.88), price changes and invoices from sales
# orders (1.0.89), deliveries from sales orders and confirmations of sales invoices (1.0.90) and of purchase
# invoices (1.0.91), confirmations of goods receipts (1.0.93).
# Another register or form needs its own measured recipe first.
MAX_RECORDS = 10
MAX_PRICES = 50
_NAME_ALL_SECONDS = 20              # how long a plan goes on after a record that cannot be planned
PRICE_FIELDS = {"PLVc": "ExVatPrice", "INVc": "UPrice1"}
_BATCH = {                          # register: (its form, how many)
    "POVc": ('{"fields": {...}, "rows": [...]}', MAX_RECORDS),
    "IVVc": ('{"from_record": "ORVc:<number>"} or all {"from_record": "QTVc:<number>"} for new invoices, '
             'or each {"record_id": "<invoice>", "fields": {"OKFlag": "1"}} to '
             'confirm an invoice', MAX_RECORDS),
    "VIVc": ('{"record_id": "<invoice>", "fields": {"OKFlag": "1"}} to confirm a purchase invoice', MAX_RECORDS),
    "SHVc": ('{"from_record": "ORVc:<number>"}', MAX_RECORDS),
    "PUVc": ('{"from_record": "POVc:<number>"} for a new receipt, or each {"record_id": "<receipt>", "fields": {"OKFlag": "1"}} to '
             'confirm a receipt', MAX_RECORDS),
    "PLVc": ('{"record_id": "<price list>/<item>", "fields": {"ExVatPrice": "12.90"}}', MAX_PRICES),
    "INVc": ('{"record_id": "<item>", "fields": {"UPrice1": "12.90"}}', MAX_PRICES)}
# The same words under every record are said once for the plan.
_SAID_ONCE = {"price_list_edit": "price_list_edits", "conversion": "conversion", "receipts_stock": "receipts_stock",
              "quotation_invoice": "quotation_invoice",
              **dict.fromkeys(("receipt_delivery", "receipt_deliveries", "receipt_many"), "receipts_deliveries")}


def plan_records(session, store: approval.PlanStore, register, records, *, language: str | None = None) -> dict:
    """Checks several records of one form and returns one preview for one approval. Writes nothing.
    One record that cannot be planned refuses the whole plan; the answer names all such records."""
    register = next((name for name in _BATCH if name.casefold() == str(register or "").strip().casefold()), None)
    if register is None:
        raise ChangeError("records plans several new purchase orders (POVc), deliveries (SHVc) from sales orders, "
                          "invoices (IVVc) from sales orders or quotations, goods receipts (PUVc) from purchase orders, "
                          "confirmations of sales invoices (IVVc), purchase invoices (VIVc) or goods receipts (PUVc), or price changes (PLVc, INVc). "
                          "Plan every other record on its own. "
                          "Nothing was planned.")
    form, most = _BATCH[register]
    if not isinstance(records, list) or not 2 <= len(records) <= most:
        raise ChangeError("Give 2 to %d records of %s in records, each %s. Plan one record without records. "
                          "Nothing was planned." % (most, register, form))
    confirming = register == "VIVc" or register in ("IVVc", "PUVc") and isinstance(records[0], dict) and "record_id" in records[0]
    if confirming and register == "PUVc":
        from . import receipts_to_confirm
        checks = receipts_to_confirm.reader(session)
    one = (_draft_price if register in PRICE_FIELDS else _draft_confirmation if confirming else _draft_invoice if register == "IVVc"
           else _draft_delivery if register == "SHVc" else _draft_receipt if register == "PUVc" else _draft_order)
    if one is _draft_invoice and isinstance(records[0], dict) and str(records[0].get("from_record")).startswith("QTVc:"):
        one = partial(_draft_invoice, source="QTVc")
    drafts, seen, names, refused, started = [], {}, {}, [], monotonic()
    held = None
    for number, record in enumerate(records, 1):
        try:
            draft = one(session, register, record, language)
            if confirming and isinstance(draft, dict) and draft.get("approval"):
                if held is None:
                    held = draft
                reason = page_texts.translated(language, "approval.held").format(
                    index=number, total=len(records), kind=preview_texts.record_type(register, {}, language),
                    number=draft["record_id"], reason=draft["why"])
                refused.append((None, reason))
                continue
            if isinstance(draft, dict):
                return draft                    # stopped by the control file
            if confirming and register == "PUVc":
                receipts_to_confirm.add_checks(session, draft, checks)
            # The approval counts its writes one by one. Two equal ones could not be told apart, and
            # the same record twice is a mistake of the caller.
            existing = bool(draft.payload["record_id"])
            marks = ((_stored_key(draft.payload),) if existing else (record["from_record"],) if register == "PUVc"   # its write has a mark of its own
                     else draft.writes)
            if twin := next((seen[m] for m in marks if m in seen), None):
                raise ChangeError("It is the same%s as record %d." % (" record" if existing else "", twin))
        except ChangeError as exc:
            # Every record that cannot be planned is named at once: the next plan is then right.
            refused.append((exc, "Record %d of %d: %s" % (number, len(records), str(exc).replace("Nothing was planned.", "").strip())))
            if len(refused) == MAX_RECORDS or monotonic() - started > _NAME_ALL_SECONDS:
                break
            continue
        seen.update(dict.fromkeys(marks, number))
        drafts.append(draft)
    if refused:
        if held is not None:
            return {**held, "why": " ".join(said for _, said in refused)}
        first = refused[0][0]
        raise type(first)(" ".join([*(said for _, said in refused), "Nothing was planned."])) from first
    if register == "SHVc":
        from . import conversions
        conversions.add_quantities(session, drafts)
    if confirming and register == "PUVc":
        drafts.sort(key=lambda d: receipts_to_confirm.age(d.payload))
    first = drafts[0].payload
    if register in PRICE_FIELDS:
        shown = [_shown_price(session, d, names) for d in drafts]
    else:
        shown = [{k: v for k, v in d.preview.items() if k not in ("status", "action", "note")} for d in drafts]
    preview = {"status": "planned", "register": register, "action": "batch", "title": _batch_title(register, drafts, confirming),
               "records": shown, "note": approval.APPLY_NOTE}
    if confirming:                              # what the yes does, once: it is the same for all of them
        preview["warning"] = message({"IVVc": "invoices_approval", "PUVc": "receipts_approval"}.get(register, "bills_approval"))
        for record in shown:
            record.pop("warning")
    if notes := [r["price_note"] for r in shown if "price_note" in r]:
        if all(note == notes[0] for note in notes):     # said once, not under every order
            preview["price_note"] = notes[0]
            for record in shown:
                record.pop("price_note", None)
    warned = [{w["msg"] for w in record.get("warnings", ()) if isinstance(w, dict) and "msg" in w}
              for record in shown]
    everywhere = set.intersection(*warned)
    once, common = {}, {}
    # Keep a single warning on its document. For a subset, identify each affected document or source order.
    for key in ("approval.rule", "approval.unknown"):
        affected = [i for i, keys in enumerate(warned) if key in keys]
        if len(affected) < 2:
            continue
        if key in everywhere:
            common[key] = message(key)
        else:
            places = []
            for i in affected:
                payload = drafts[i].payload
                number = payload["record_id"] or payload["from_record"].partition(":")[2]
                places.append(f"{preview_texts.record_place(i + 1, len(shown))} ({number})")
            common[key] = message(key, places=", ".join(places))
    if confirming and common:
        preview["warning"] = [*common.values(), preview["warning"]]
    else:
        once.update(common)
    # These name their customer themselves. The lines of a credit limit do not: they stay together under the record.
    same = Counter(json.dumps(w, sort_keys=True) for record in shown for w in record.get("warnings", ())
                   if isinstance(w, dict) and str(w.get("msg")).startswith(("debt_overdue", "debt_credits", "debt_note")))
    for record in shown:
        own = []
        for warning in record.pop("warnings", ()):
            if isinstance(warning, dict) and warning.get("msg") in common:
                continue
            if key := _SAID_ONCE.get(warning.get("msg")) if isinstance(warning, dict) and warning.get("msg") in everywhere else None:
                once[key] = message(key)
            elif same[text := json.dumps(warning, sort_keys=True)] > 1:
                once[text] = warning
            else:
                own.append(warning)
        if own:
            record["warnings"] = own
    if confirming and register == "IVVc" and (credits := [r["record_id"] for r in shown if preview_texts.is_credit_note(r)]):
        once["credits"] = message("credits_approval", numbers=", ".join(credits))
    if once:
        preview["warnings"] = list(once.values())
    before = [d.before for d in drafts]
    envelope = approval.Envelope(
        kind="records", server=session.cfg.origin, company=session.cfg.company,
        books_user=session.usercode or session.cfg.user, operation="approve" if confirming else "batch",
        target="%s x%d" % (register, len(drafts)), writes=tuple(w for d in drafts for w in d.writes),
        # What each record was at the preview, in the order of the records: the approval covers it.
        before=json.dumps(before) if any(before) else "",
        preview=json.dumps(preview, sort_keys=True, ensure_ascii=False, separators=(",", ":")),
        needs_ack=confirming)
    preview["plan_id"] = store.issue(envelope, {
        "register": register, "preview_language": language, "system_version": first["system_version"],
        "records": tuple(d.payload for d in drafts), **unfinished_write.plan_identity(session)})
    if confirming:                              # the page shows every whole invoice; ten of them are no use to the AI
        preview["records"] = [dict(r, document_now=preview_texts.invoice_digest(r["document_now"], register),
                                   **({"document_type": "credit note"} if preview_texts.is_credit_note(r) else {})) for r in shown]
    return preview_texts.tool_preview(preview, language)


def _draft_order(session, register, record, language) -> Draft | dict:
    if not isinstance(record, dict) or record.keys() - {"fields", "rows"}:
        raise ChangeError("Give only fields and rows: each one is a new record of the same register.")
    draft = _draft(session, register, record.get("fields"), record.get("rows"), None, language=language)
    if isinstance(draft, dict):
        return draft
    if draft.approving:
        raise ChangeError("Several records are saved unconfirmed. Leave the approval field out and "
                          "confirm the record afterwards with a plan of its own.")
    if _warned(draft, "contact_missing"):
        raise ChangeError("There is no contact card with the code %s, so Excellent Books would refuse it and the "
                          "records after it." % _contact_code(draft.payload))
    return draft


def _draft_price(session, register, record, language) -> Draft | dict:
    """An ordinary change of one existing record, and of its price only."""
    price = PRICE_FIELDS[register]
    if not isinstance(record, dict) or record.keys() != {"record_id", "fields"} or not str(record["record_id"] or "").strip():
        raise ChangeError("Give record_id and fields, and nothing else: %s." % _BATCH[register][0])
    fields = record["fields"]
    if not isinstance(fields, dict) or [str(name).casefold() for name in fields] != [price.casefold()]:
        raise ChangeError("Several records of %s change only the price: give %s in fields. Plan every other change on "
                          "its own." % (register, price))
    if not _value(next(iter(fields.values()))):
        raise ChangeError("Give the new price in %s." % price)
    draft = _draft(session, register, fields, None, record["record_id"], language=language)
    if not isinstance(draft, dict) and [name for name, _ in draft.payload["header"]] != [price]:
        raise ChangeError("Only %s can be changed here." % price)
    return draft


def _draft_invoice(session, register, record, language, *, source="ORVc") -> Draft | dict:
    from . import conversions

    if (not isinstance(record, dict) or record.keys() != {"from_record"}
            or not re.fullmatch(source + ":[1-9][0-9]*", str(record["from_record"]))):
        raise ChangeError(f"Give only from_record, as {source}:<number> for each invoice.")
    draft = conversions.draft(session, register, record["from_record"], language)
    if not isinstance(draft, dict) and (stop := _warned(draft, "hold_from_order", "hold_from_quotation", "debt_closed", "conversion_empty")):
        if source == "QTVc":
            raise ChangeError(preview_texts.render(stop, language))
        raise ChangeError("%s Leave this order out." % preview_texts.english_message(stop))
    return draft


def _draft_delivery(session, register, record, language) -> Draft | dict:
    from . import conversions

    if (not isinstance(record, dict) or record.keys() != {"from_record"}
            or not re.fullmatch("ORVc:[1-9][0-9]*", str(record["from_record"]))):
        raise ChangeError("Give only from_record, as ORVc:<number>: each one is a delivery from a sales order.")
    draft = conversions.draft(session, register, record["from_record"], language)
    if isinstance(draft, dict):
        return draft
    header, rows = draft.source
    if not any(conversions.left_to_deliver(row) for row in rows.values()):
        raise ChangeError("Nothing on this order is left to deliver: all of it is on deliveries already. Leave this order out.")
    card = _read_card(session, "CUVc", header["CustCode"], "Code,OnHoldFlag,blockedFlag") or {}
    if stop := next((why for flag, why in (("OnHoldFlag", "on hold"), ("blockedFlag", "closed")) if card.get(flag) == "1"), None):
        raise ChangeError("Customer %s is %s, so Books makes no delivery. Leave this order out." % (header["CustCode"], stop))
    return draft


def _draft_receipt(session, register, record, language) -> Draft | dict:
    from . import receipts

    if (not isinstance(record, dict) or record.keys() != {"from_record"}
            or not re.fullmatch("POVc:[1-9][0-9]*", str(record["from_record"]))):
        raise ChangeError("Give only from_record, as POVc:<number>: each one is a goods receipt from a purchase order. For a part "
                          "of an order use plan_goods_receipt.")
    return receipts.draft(session, record["from_record"].partition(":")[2], language)


def _draft_confirmation(session, register, record, language) -> Draft | dict:
    """An ordinary approval of one sales invoice, purchase invoice or goods receipt, and nothing else."""
    kind = {"IVVc": "sales invoice", "PUVc": "goods receipt"}.get(register, "purchase invoice")
    if not isinstance(record, dict) or record.keys() != {"record_id", "fields"} or not str(record["record_id"] or "").strip():
        raise ChangeError('Give record_id and fields {"OKFlag": "1"}, and nothing else: each one confirms a %s. ' % kind
                          + {"IVVc": "Invoices from sales orders are a plan of their own.",
                             "PUVc": "Receipts from purchase orders are a plan of their own."}.get(
                                 register, "A new purchase invoice is a plan of its own."))
    fields = record["fields"]
    if not isinstance(fields, dict) or [str(name).casefold() for name in fields] != ["okflag"]:
        raise ChangeError('Several %ss are only confirmed: give {"OKFlag": "1"} in fields. Plan every other change on its own.' % kind)
    return _draft(session, register, fields, None, record["record_id"], language=language)


def _warned(draft: Draft, *keys):
    return next((w for w in draft.preview.get("warnings", ()) if isinstance(w, dict) and w.get("msg") in keys), None)


def _stored_key(payload) -> str:
    """The key as Books stores it."""
    return _composite_id(payload["register"], payload["document_header"]) or payload["record_id"]


def _price_terms(session, header, register, seen: dict) -> dict:
    """The currency of a price, and whether VAT is in it. What could not be read is left out."""
    def one(name, path, own="", **query):
        if name not in seen:
            try:
                rows = write_outcome.checked_records(_get(session, path, **query), path.strip("/"))
                own = own and own_letters((r.get("Code", "") for r in rows), own)
                seen[name] = next((r for r in rows if not own or r.get("Code") == own), None)
            except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain):
                raise
            except Exception:
                seen[name] = None
        return seen[name]

    def terms(currency, card, field):
        currency = currency or (one("BaseCurBlock", "/BaseCurBlock", fields="BaseCur1") or {}).get("BaseCur1")
        return {**({"CurncyCode": currency} if currency else {}), "InclVAT": "0" if card.get(field, "0") in ("", "0") else "1"}

    if register == "INVc":
        block = one("AccBlock", "/AccBlock", fields="BasePriceInclVAT")
        return {} if block is None else terms("", block, "BasePriceInclVAT")
    code = header.get("PLCode", "")
    plist = one("list " + code, "/PLDefVc", own=code, sort="Code", range=f"{code}:{code}", fields="Code,CurncyCode,InclVAT")
    return {} if plist is None else terms(plist.get("CurncyCode"), plist, "InclVAT")


def _shown_price(session, draft: Draft, names: dict) -> dict:
    """The price's list, item and name beside the old and new price. `names` keeps what was read for the records before."""
    header, register = draft.payload["document_header"], draft.payload["register"]
    if register == "INVc":
        identity = {"Code": header.get("Code") or draft.payload["record_id"], "Name": _preview_name(header)}
    else:
        item = header.get("ArtCode")
        if item and item not in names:
            names[item] = _preview_name(_read_card(session, "INVc", item))
        identity = {**{k: header.get(k) for k in ("PLCode", "ArtCode", "CustCode")}, "item_name": names.get(item)}
    identity |= _price_terms(session, header, register, names.setdefault(None, {}))
    return {"register": register, "record_id": draft.payload["record_id"], "identity": {k: v for k, v in identity.items() if v},
            "fields": draft.preview["fields"], "warnings": draft.preview.get("warnings", ())}


def _batch_title(register, drafts, confirming=False) -> dict:
    count = len(drafts)
    if confirming:
        if register == "PUVc":
            return message("receipts_confirm_title", receipts=count)
        return message("confirm_title" if register == "IVVc" else "bills_confirm_title", invoices=count)
    if register == "SHVc":
        return message("deliveries_title", deliveries=count)
    if register == "PUVc":
        return message("receipts_title", receipts=count)
    if register == "INVc":
        return message("item_prices_title", items=count)
    if register == "IVVc":
        if drafts[0].payload["from_record"].startswith("QTVc:"):
            return message("quotation_invoices_title", invoices=count)
        return message("invoices_title", invoices=count)
    if register == "PLVc":
        lists = {str(d.payload["document_header"].get("PLCode")) for d in drafts}
        return message("prices_title", prices=count, lists=len(lists)) if len(lists) > 1 else message(
            "prices_title_one", prices=count, list=lists.pop())
    contacts = {_contact_code(d.payload).casefold() for d in drafts}
    return message("orders_title" if len(contacts) > 1 else "orders_title_one", orders=count, suppliers=len(contacts))


def _contact_code(payload) -> str:
    return next((v for k, v in payload["header"] if k.casefold() in ("vecode", "custcode")), "")


def _check_link_right(session, register, language, *, fresh=False):
    if session.register_right(register, fresh=fresh) != "full":
        raise ChangeError(page_texts.translated(language, "link.right").format(register=register))


def _check_attachment_access(session, register, target, language):
    # An auto-numbered create has no ID yet. Probe the read route with zero only.
    # Apply always reads the actual record again immediately before deduplication.
    try:
        session.attach_list(register, target or "0")
    except erp.AttachmentAccessDenied:
        raise ChangeError(preview_texts.attachment_tool_message(message("attach_access"), language)) from None
    except (control.Stopped, erp.CompanyAccessError, erp.SignInAgain):
        raise                                   # the same answers every other read gives
    except Exception:
        # An inconclusive probe must not discard a field change. Apply always checks
        # the list again and skips the upload if it cannot verify duplicates.
        return


def _issue_change(session, store, preview, payload, writes, attach, before, *, approving):
    with approval.UploadReservation() as reservation:
        return _issue_reserved(session, store, preview, payload, writes, attach, before, approving, reservation)


def _issue_reserved(session, store, preview, payload, writes, attach, before, approving, reservation):
    register, record_id = payload["register"], payload["record_id"]
    if attach:
        target = record_id
        if not record_id:
            header = dict(payload["header"])
            if register.casefold() in OPTIONAL_KEY_PARTS:
                target = _composite_id(register, header)
            else:
                key = _code_key(header)
                target = header[key] if key else None
        _check_attachment_access(session, register, target, payload["preview_language"])
        store.expire_files()
        writes += _plan_files(session, register, target, attach, preview, payload, reservation)
    envelope = approval.Envelope(
        kind="record_change", server=session.cfg.origin, company=session.cfg.company,
        books_user=session.usercode or session.cfg.user,
        operation="approve" if approving else "update" if record_id else "create",
        target="%s %s" % (register, record_id or "(new)"),
        writes=writes, before=before,
        preview=json.dumps(preview, sort_keys=True, ensure_ascii=False, separators=(",", ":")),
        needs_ack=approving)
    if attach:
        picks = any(slot["route"] == "page" for slot in payload["attach"])
        preview["plan_id"] = store.issue(envelope, payload, file_session=session if picks else None,
                                         reservation=reservation)
    else:
        preview["plan_id"] = store.issue(envelope, payload)
    return preview_texts.tool_preview(preview, payload["preview_language"])


def _fresh_date_format(session):
    """The company's date format read now, not the session's cached copy: a plan binds the
    format its bytes were written in (review 2026-11-17 M2), and execution checks it again."""
    kept = getattr(session, "_erp_date_format", None)
    try:
        session._erp_date_format = None
    except AttributeError:
        return dates.erp_format(session)
    try:
        found = dates.erp_format(session)
    except Exception:
        session._erp_date_format = kept
        raise
    if found is None and kept:
        # A failed fresh read refuses this plan; it must not replace the copy reports still
        # use, which erp_format would then never read again (re-check 2026-11-17).
        session._erp_date_format = kept
    return found


def _delivery_type(session) -> Optional[str]:
    """Read the company's current PlanDeliveryBlock.FieldType, if available."""
    block = "PlanDeliveryBlock"
    try:
        response = session.rest_get("/" + block, fields="FieldType", timeout=20)
    except (erp.CompanyAccessError, erp.SignInAgain):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        return None
    if (response.status != 200 or not write_outcome.has_data_root(response.body)
            or erp.reply_problems(response.body)):
        return None
    entries = erp.list_records(response.body, block)
    value = entries[0].get("FieldType", "") if len(entries) == 1 else ""
    return value if value.isdecimal() else None


# Planned-ship text fields Books reads by PlanDeliveryBlock.FieldType even with no M4Date
# companion (opus review of the Task 33 fix, SHOULD 3: POVc line PlanShipRow is converted by
# Books' own field code; QTVc line PlanShip, SVOVc/WOVc PlanShiprw are the same family).
PLAN_SHIP_NAMES = frozenset({"PlanShip", "PlanShipRow", "PlanShiprw"})
# PlanDeliveryBlock.FieldType, from Books' own paste code: 1 date, 2 week (nn), 3 week (yynn);
# anything else is free text.
WEEK_FORMS = {"2": "nn, for example 49", "3": "yynn, for example 2649"}


def _is_week(text: str, kind: str) -> bool:
    """A week number in the form FieldType asks for: nn (2) or yynn (3), week 1 to 53."""
    if not text.isascii() or not text.isdecimal() or len(text) not in ((1, 2) if kind == "2" else (4,)):
        return False
    return 1 <= int(text[-2:] if kind == "3" else text) <= 53


def _date_text_fields(types, fields) -> set:
    """An M4Str with an M4Date companion on the same side of the record, or a planned-ship
    field by name."""
    names = set(fields)
    return {name for name in names if types.get(name) == "M4Str" and (
        name in PLAN_SHIP_NAMES
        or (name + "Date" in names and types.get(name + "Date") == DATE_TYPE))}


_DATE_LOOKING = re.compile(
    r"^[0-9]{6}(?:[0-9]{2})?$|^[0-9]{1,4}[./-][0-9]{1,4}\.?$|"
    r"\b[0-9]{1,4}[^\w]+[0-9]{1,2}[^\w]+[0-9]{1,4}|"
    r"\b[0-9]{1,2}[^\w]+[^\W\d_]+[^\w]+[0-9]{2,4}\b|"
    r"\b[^\W\d_]+[^\w]+[0-9]{1,2}[^\w]+[0-9]{2,4}\b")


def _dates(session, entry, register: str, header: dict, lines: list, record_id) -> tuple:
    """(header, lines, shown, date_format, variants, date_checks).

    A date field (M4Date in the listing, or a name ending in "Date" the listing gives no type)
    goes out as ISO: measured 2026-11-17, QTVc QTDate sent as 01.12.2026 was stored as 1912-12-26
    at HTTP 200. A value in the company's own format is converted, text that is not a date is
    refused. A date-text field in date mode uses the same ISO wire form (Task 33).

    A TEXT_DATES field is the exception (QTVc ValidUntilDate): `variants` are the headers of the
    bound writes of one create, in the order they may be sent: the person's date in the company
    form, then in ISO, then empty; with no date given or given empty, one write with it empty
    (Kaupo 2026-12-03: Books' own default would block later changes). `header` is what the person sees (the date as ISO), `shown` adds what
    the preview says about it. A change of it on an existing record is refused.
    `date_format` is the company format the bytes depend on, or None when none was needed."""
    text_field = TEXT_DATES.get(register)
    header, shown, known = dict(header), {}, []
    header_types = entry.get("types") or {}
    # Line fields have their own types (520 names are on both sides on pkorea 1370); a listing
    # cached before line_types existed gives none, and the name rule applies to its lines.
    line_types = entry.get("line_types") or {}
    header_names = entry.get("header") or []
    header_text = _date_text_fields(header_types, header_names)
    # Old listings put line types in "types". A name shared by both sides lost its line type.
    line_names = entry.get("lines") or []
    line_text = (_date_text_fields(line_types, line_names) if "line_types" in entry else
                 _date_text_fields(header_types, (set(line_names) - set(header_names))
                                   | (set(line_names) & PLAN_SHIP_NAMES)))
    date_checks = {}
    date_header, date_lines = set(), set()

    def is_date(name, types):
        # The customer's own listing decides: M4Date is a date, whatever its name (315 on pkorea
        # 1370 do not end in "Date"); an M4Int or M4Str field named "...Date" is not (33 and 17).
        # Only a field the listing gives no type falls back to the name (re-checks 2026-11-17).
        kind = types.get(name)
        return kind == DATE_TYPE if kind else dates.is_iso_field(name)

    def fmt():
        if not known:
            known.append(_fresh_date_format(session))
        return known[0]

    def no_format(name):
        return ChangeError(
            "%s is read by Excellent Books in the company's own date format, and this connector "
            "could not read that format (SysFormatBlock), so the date cannot be sent reliably. "
            "Nothing was planned. Leave %s out (the quotation is then saved with it blank), or set "
            "it in Excellent Books." % (name, name))

    def convert(name, value, local, *, date_only=False):
        value = str(value).strip()
        if not value:
            return value
        if not any(c.isdigit() for c in value):
            raise ChangeError("%s: %r is not a date. Write it as YYYY-MM-DD%s." % (
                name, value, ', or empty ("") to leave it blank' if local else ""))
        if local and not fmt():
            raise no_format(name)
        try:
            return dates.to_wire(name, value, fmt, local=local, date_only=date_only)
        except (OSError, erp.HTTPException, erp.ErpError) as exc:
            if not date_only or isinstance(exc, (erp.CompanyAccessError, erp.SignInAgain)):
                raise
            raise ChangeError("%s: the company's date format could not be read. "
                              "Write it as YYYY-MM-DD." % name) from None
        except ValueError as exc:
            if date_only:
                raise ChangeError("%s: write a valid date as YYYY-MM-DD." % name) from None
            raise ChangeError(str(exc)) from None

    def convert_field(name, value, types, date_text, checked):
        if name in date_text:
            if not str(value).strip():
                return value                    # clearing it is the same in every mode
            if "delivery_type" not in date_checks:
                date_checks["delivery_type"] = _delivery_type(session)
            kind = date_checks["delivery_type"]
            text = str(value).strip()
            looks_like_date = _DATE_LOOKING.search(text) or dates.is_iso_day(text)
            if kind is None:
                # Opus review MUST 2: unread, "next week" was sent raw and Books stored today.
                raise ChangeError(
                    "%s: the company's planned delivery setting in Excellent Books (date, week "
                    "number or text) could not be read, so no value can be sent to it safely. "
                    "Nothing was planned. Set it in Excellent Books itself." % name)
            if kind == "1":
                checked.add(name)
                return convert(name, value, False, date_only=True)
            if kind in WEEK_FORMS:
                # Opus review MUST 1: a week-mode company reads "2026-12-03" as week numbers;
                # Sol re-check of 016c4ff: only a real week number goes ("Dec 3", "99" did not).
                if not _is_week(text, kind):
                    raise ChangeError(
                        "%s: this company keeps the planned delivery as a week number (%s), "
                        "not a date. Nothing was planned. Give the week number." % (
                            name, WEEK_FORMS[kind]))
                return text
            if looks_like_date and not dates.is_iso_day(text):
                raise ChangeError("%s: write a date as YYYY-MM-DD." % name)
        elif is_date(name, types):
            checked.add(name)
            return convert(name, value, False)
        return value

    # Opus review NIT 7: Books fills the date from the text field; both in one plan disagree.
    for names, fields in [(header_text, header)] + [(line_text, line) for line in lines]:
        both = sorted(n for n in names if n in fields and n + "Date" in fields)
        if both:
            raise ChangeError("Give %s only: Excellent Books fills %sDate from it. Nothing was "
                              "planned." % (both[0], both[0]))
    for name in list(header):
        if name == text_field:
            if record_id:
                raise ChangeError(UPDATE_REFUSED % (name, register))
        else:
            header[name] = convert_field(name, header[name], header_types, header_text, date_header)
    lines = [{k: (convert_field(k, v, line_types, line_text, date_lines) if k != "line" else v)
              for k, v in line.items()} for line in lines]

    variants = [header]
    if text_field and not record_id and text_field in (entry.get("header") or []):
        date_header.add(text_field)
        given = header.get(text_field)
        if given is None:
            header[text_field] = ""
            variants = [header]
            shown[text_field] = {"note": message("quotation_date_omitted")}
        elif str(given).strip():
            company = convert(text_field, given, True)
            header[text_field] = convert(text_field, given, False)     # ISO: what is shown
            forms = []
            for value in (company, header[text_field], ""):
                if value not in forms:
                    forms.append(value)
            variants = [dict(header, **{text_field: value}) for value in forms]
            key = "quotation_date_retry" if len(forms) > 2 else "quotation_date_no_retry"
            shown[text_field] = {"note": message(key, date=header[text_field])}
        else:
            header[text_field] = ""
            variants = [header]
            shown[text_field] = {"note": message("quotation_date_blank")}
    date_checks.update(header=tuple(sorted(date_header)), lines=tuple(sorted(date_lines)))
    return header, lines, shown, (known[0] if known else None), variants, date_checks


CONTACT_FIRST = frozenset({"set_field.custcode", "set_field.vecode"})
# A header total that goes BEFORE the lines on this register (measured on pkorea 2026-12-03,
# write recipes section 16): a purchase invoice's VATVal sent before the rows is the supplier's
# VAT, saved and posted as given (VIVc 188, 190); after the rows Books answers 1011. PayVal stays
# after: before the rows it saved a VAT of 2,400,000.16 (VIVc 185).
BEFORE_LINES = {"vivc": frozenset({"vatval"})}


def _form(header: dict, lines: list, approving=DEFAULT_APPROVAL_FIELDS,
          ordered=False, before_lines=frozenset()) -> bytes:
    """The previewed order: header fields, then the lines, then the header totals, then the
    approval fields last: in `approving`'s order when the register's order is measured
    (`ordered`), else in the order given, as before Task 19a. A total in `before_lines`
    stays with the header fields."""
    approval = [(k, v) for k, v in header.items() if k.casefold() in approving]
    if ordered:
        approval.sort(key=lambda pair: approving.index(pair[0].casefold()))

    def after(k):
        return AFTER_LINES.match(k) and k.casefold() not in before_lines

    totals = [(k, v) for k, v in header.items() if after(k) and k.casefold() not in approving]
    pairs = [("set_field.%s" % k, v) for k, v in header.items()
             if k.casefold() not in approving and not after(k)]
    # The customer or supplier first, as the window does: Books fills the payment term and the
    # currency from it over a value sent before (pkorea 2026-12-03, write recipes section 15).
    pairs.sort(key=lambda pair: pair[0].casefold() not in CONTACT_FIRST)
    for number, fields in lines:
        pairs += [("set_row_field.%d.%s" % (number - 1, k), v) for k, v in fields.items()]
    pairs += [("set_field.%s" % k, v) for k, v in totals + approval]
    # Spaces as %20: Books stores a '+' literally (receipts.py).
    return urllib.parse.urlencode(pairs, quote_via=urllib.parse.quote).encode("ascii")


_PLAIN_DECIMAL = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)")


def _plain_number(text: str) -> bool:
    if not _PLAIN_DECIMAL.fullmatch(text) or report_html.has_leading_zero(text):
        return False
    whole, _, fraction = text.lstrip("+-").partition(".")
    digits = (whole + fraction.rstrip("0")).lstrip("0")
    return len(digits) <= 15


def _same(wanted: str, stored) -> bool:
    stored = "" if stored is None else str(stored)
    if wanted == stored:
        return True
    return (_plain_number(wanted) and _plain_number(stored)
            and float(wanted) == float(stored))


UNVERIFIED = ("Excellent Books did not confirm this write, and that does not prove it failed: "
              "a create can answer with messages only and still make the record. Do NOT plan "
              "the same change again. Read the register first (find_records, newest records, "
              "or the record itself) and tell the person what you find.")


NOTHING_SAVED_NOTE = ("Excellent Books refused this and nothing was saved: it answered with an "
                      "error and no record, and nothing at all was written on the Books server "
                      "between the moment before the write and the moment after it.")


# The smallest read of a register without SerNr (measured 2026-12-04: TRVc sort=SerNr is 422).
SEQUENCE_KEYS = {"trvc": "TransDate"}


def _server_sequence(session, register: str) -> Optional[str]:
    """Books' server-wide write sequence (`<data sequence=...>`), read with the smallest read of
    `register`; None when it cannot be read. Measured on pkorea 1377, 2026-12-03: the same value
    on every register, unchanged by reads (password and MyStandard sign-ins alike, after the
    session's first request), moved by every write anywhere on the server."""
    key = SEQUENCE_KEYS.get(register.casefold(), "SerNr")
    try:
        response = session.rest_get("/%s" % register, timeout=30, sort=key, limit=1,
                                    fields=key)
    except Exception:
        return None
    if getattr(response, "status", None) != 200:
        return None
    return write_outcome.server_sequence(response.body)


def _unchanged_sequence(session, register: str, before: Optional[str]) -> bool:
    return before is not None and _server_sequence(session, register) == before


def _nothing_saved(session, register: str, status, body, before: Optional[str]) -> bool:
    """True only when Books' answer is a refusal by shape (HTTP 200, no <data> root, at least
    one <error code=...>) AND its server-wide write sequence did not move across the write: then
    no record was saved, by this write or anyone's. Anything else stays unverified."""
    return (status == 200 and write_outcome.is_refusal_shape(body)
            and _unchanged_sequence(session, register, before))


def _keyless_refusal(session, register: str, response, before: Optional[str]) -> Optional[str]:
    """Return Books' messages only if the keyless reply and a fresh read confirm the baseline."""
    if getattr(response, "status", None) != 200 or before is None:
        return None
    text = write_outcome._evidence_text(response.body)
    if text is None:
        return None
    declaration = write_outcome._DECLARATION.match(text)
    start = declaration.end() if declaration else 0
    try:
        root = ElementTree.fromstring(text[:start] + "<reply>" + text[start:] + "</reply>")
    except (ElementTree.ParseError, LookupError, ValueError):
        return None
    data = [node for node in root.iter() if write_outcome._local(node.tag) == "data"]
    if len(data) != 1 or data[0] not in root or data[0].tag != "data":
        return None
    doc = data[0]
    if (doc.get("sequence") != before or doc.get("register", register) != register
            or len(doc) != 1 or doc[0].tag != register
            or doc[0].get("register", register) != register
            or not doc[0].get("url", "").endswith("/" + register + "/")):
        return None
    messages = [node for node in root if node.tag in ("message", "error") and not len(node)]
    for node in messages:
        if not node.get("description", "").strip() and node.text:
            node.set("description", node.text.strip())
    if not any(node.get("description", "").strip() for node in messages):
        return None
    if not _unchanged_sequence(session, register, before):
        return None
    return "".join(ElementTree.tostring(node, encoding="unicode") for node in messages)


def _refused_nothing_saved(register: str, reply: str, lines: int, approved, *, keyless=False) -> dict:
    """A refusal by shape with Books' write sequence unmoved: nothing was saved."""
    audit.record("apply_record_change", register=register, outcome="failed",
                 reason="refused_nothing_saved", lines=lines, **audit.approval_facts(approved))
    said = erp.reply_problems(reply)
    if keyless:
        note = "Excellent Books refused this and nothing was saved. " + write_outcome.said_note(
            "Its messages are in erp_said.")
    else:
        note = NOTHING_SAVED_NOTE + write_outcome.said_note(
            " Tell the person what Books asked for (erp_explanations, erp_said) "
            "and plan it again with that.", " Then plan it again.")
    return {"status": write_outcome.REFUSED, "proof": write_outcome.WRITE_SEQUENCE_PROOF,
            "register": register, "erp_said": said,
            **write_outcome.refusal_explanations(said), "note": note}


def _unverified(register: str, reply: str, why: str, lines: int,
                explain: Optional[str] = None, approved=None) -> dict:
    # Audited as returned (Sol re-check 2026-11-17, SHOULD 3): "failed" here told the log the
    # write did not happen, when nobody knows.
    audit.record("apply_record_change", register=register, outcome=write_outcome.UNVERIFIED,
                 reason=why, lines=lines, **audit.approval_facts(approved))
    said = erp.reply_problems(reply)
    result = {"status": write_outcome.UNVERIFIED, "register": register,
              "erp_said": said, **write_outcome.refusal_explanations(said), "note": UNVERIFIED}
    if explain:
        result["why"] = explain
    return result


def _changed_since(planned: dict, current: dict, current_lines: dict) -> list:
    changed = [k for k, v in planned["before"] if not _same(v, current.get(k))]
    for number, fields in planned["line_before"]:
        if fields is None:
            if number in current_lines:
                changed.append("line %d was added" % number)
            continue
        now = current_lines.get(number) or {}
        changed += ["line %d %s" % (number, k) for k, v in fields if not _same(v, now.get(k))]
    return changed


def _confirmation_check(session, planned, header):
    try:
        current = planned["document_header"] or {}
        review = approvals.review(session, planned["register"], planned["record_id"], True,
                                  planned["preview_language"], dispatch=True, header={**current, **header},
                                  before_change=current if planned["lines"] or len(header) > 1 else None)
    except Exception as exc:
        return {"why": write_outcome.before_write_why(exc, write_outcome.NOT_SENT)}
    return review if isinstance(review, dict) else None


def _before_writing(session, planned: dict, envelope: approval.Envelope,
                    register: str, record_id: str, header: dict):
    """The checks just before the write; anything refused here wrote nothing."""
    if planned.get("attach") and register in attachments.LINK_REGISTERS:
        _check_link_right(session, register, planned["preview_language"], fresh=True)
    if planned.get("date_format") and _fresh_date_format(session) != planned["date_format"]:
        # The approved bytes carry dates written in that format; resent now, Books would read
        # them as other dates at HTTP 200 (review 2026-11-17 M2).
        raise ChangeError("The company's date format in Excellent Books changed since the "
                          "preview. Nothing was written. Plan the change again.")
    date_checks = planned.get("date_checks", {})
    if ("delivery_type" in date_checks
            and _delivery_type(session) != date_checks["delivery_type"]):
        raise ChangeError("The company's planned delivery field setting changed or could not be "
                          "confirmed. Nothing was written. Plan the change again.")
    # Check the plan's contact first. The full fingerprint then proves the document still
    # names that contact, with no further ERP read between the document check and dispatch.
    writing_fields = not planned.get("attach") or bool(header or planned["lines"])
    if writing_fields and register.casefold() == "ivvc":
        _check_contact(session, register, header, planned["document_header"])
    if code := planned.get("invoice_usercode"):
        if code != _invoice_usercode(session, planned["preview_language"]):
            raise ChangeError(page_texts.translated(planned["preview_language"], "invoice.sign_in"))
    if key := planned.get("reversal_of"):
        language = planned["preview_language"]
        _, _, _, digest, _ = _reversal_source(session, "TRVc:" + key, language)
        if digest != envelope.before:
            raise RecordChanged(_reversal_text(language, "changed", entry=key))
    if record_id:
        if writing_fields and register.casefold() == "trvc":
            _check_manual_transaction(session, record_id, planned["document_header"])
        # A concurrent edit during the approval check must still fail the fingerprint.
        if envelope.operation == "approve" and (register in approvals.STATUS_REGISTERS
                or register in ("POVc", "PUVc") and (planned["lines"] or len(header) > 1)):
            if refusal := _confirmation_check(session, planned, header):
                return refusal
        current, current_lines, raw = _read_whole(session, register, record_id)
        if current is None:
            raise RecordChanged("%s record %s is no longer there. Nothing was written."
                                % (register, record_id))
        if fingerprint(current, current_lines, raw) != envelope.before:
            changed = _changed_since(planned, current, current_lines)
            raise RecordChanged("The record changed since the preview (%s). Nothing was written. "
                                "Plan the change again, so the person sees what it is now."
                                % (", ".join(changed) or "another field of the record"))
    else:
        _refuse_existing_code(session, register, header)


def execute(session, approved: approval.Approved, plan: approval.Plan, *, still_allowed=None) -> dict:
    """Send the approved bytes, then read back. The caller finishes the plan with this outcome."""
    if (not isinstance(approved, approval.Approved) or not approved.live()
            or not isinstance(plan, approval.Plan) or plan.plan_id != approved.plan_id
            or plan.envelope != approved.envelope
            or not approved.matches(session.cfg.origin, session.cfg.company, session.usercode or session.cfg.user)
            or approved.envelope.kind not in ("record_change", "records")):
        return {"error": "refused", "why": "A live approval for this plan and connection is required."}
    try:
        return _execute(session, approved, still_allowed)
    except ChangeError as exc:
        return {"error": exc.code, "why": str(exc)}


def _execute(session, approved: approval.Approved, still_allowed) -> dict:
    # Do not let a caller's mutable payload choose the record read back for a create.
    plan = approved._store.get(approved.plan_id)
    if not isinstance(plan, approval.Plan) or plan.envelope != approved.envelope:
        return {"error": "refused", "why": "A live approval for this plan and connection is required."}
    if plan.envelope.operation == "decide":
        from . import approval_decide
        return approval_decide.execute(session, approved, plan)
    if plan.payload.get("approval") == "send":
        from . import approval_send
        return approval_send.execute(session, approved, plan)
    if plan.payload.get("from_record"):
        from . import conversions
        return conversions.execute(session, approved, plan)
    if approved.envelope.kind == "records":
        return _execute_records(session, approved, plan, still_allowed)

    def write_record(forms):
        return _write_record(session, approved, plan, still_allowed, forms)

    slots = plan.payload.get("attach")
    writes = approved.envelope.writes
    if not slots:
        return write_record(writes)

    forms, uploads = writes[:-len(slots)], writes[-len(slots):]
    # Keep one audit line, including the record executor's refusal evidence and counts.
    with audit.capture_executor() as facts:
        try:
            result = write_record(forms)
        except ChangeError as exc:
            result = {"error": exc.code, "why": str(exc)}
            facts["outcome"] = "refused"
    saved = "error" not in result and (not forms or (
        result.get("status") in ("updated", "created") and not result.get("not_saved")))
    if saved and not plan.payload["record_id"]:
        saved = (result.get("status") == "created"
                 and approved._store._confirm_created(approved, result["record_id"]))
        if saved:
            slots = [dict(slot, record_id=result["record_id"]) for slot in slots]
    stop = None if saved else result.pop("_attachment_stop", "The record change was not confirmed.")
    preview = json.loads(approved.envelope.preview)["attachments"]
    entries = []
    for slot, triple, shown in zip(slots, uploads, preview, strict=True):
        kb = shown["kb"]
        if slot["register"] in attachments.LINK_REGISTERS:      # Books rounds down here (pkorea 1381, 2026-12-29)
            kb = (slot["size"] or shown["size"]) // 1024
        f = attachments.StoredFile(shown["file_name"], kb)
        # Keep only a fingerprint of the duplicate check, never the name or file bytes.
        identity = (plan.payload["connection"], slot["register"].casefold(), slot["record_id"],
                    f.stored_name, f.kb)
        key = hashlib.sha256(json.dumps(identity).encode()).digest()
        try:
            if stop:
                outcome, why = write_outcome.NOT_ATTEMPTED, stop
            else:
                outcome, why = _apply_file(session, approved, slot, triple[2], f, key, still_allowed)
        except erp.SignInAgain as exc:
            expired = isinstance(exc, erp.CallerTokenExpired)
            stop = "The sign-in token expired." if expired else "Sign in to Excellent Books again."
            result["error"] = "token_expired" if expired else "sign_in_again"
            outcome, why = write_outcome.send_failure(exc), stop
        except erp.NotSent as exc:
            # A dispatch refusal may already have consumed its triple. Stop the rest too.
            stop = write_outcome.not_sent_why(exc)
            outcome, why = write_outcome.NOT_ATTEMPTED, stop
        if outcome == write_outcome.UNVERIFIED:
            approved._store.remember_upload(key)
        if outcome in (write_outcome.NOT_ATTEMPTED, write_outcome.ALREADY_ATTACHED):
            if not approved.skip_next(*triple) and not stop:
                stop = write_outcome.NOT_SENT
        entry = {"slot": slot["slot"], "outcome": outcome, "kb": shown["kb"]}
        if isinstance(why, dict) and why.get("msg") == "attach_uncertain":
            entry["retry_after"] = why["args"]["time"]
            why = preview_texts.attachment_tool_message(why, plan.payload.get("preview_language"))
        if why:
            entry["why"] = why
        entries.append(entry)
    result["attachments"] = entries
    result.setdefault("register", plan.payload["register"])
    if not forms:
        result["attachments_only"] = True
    counts = write_outcome.attachment_counts(result)
    if saved:
        if counts["attach_unverified"]:
            facts["outcome"] = "unverified"
        elif counts["attach_not_attempted"]:
            facts["outcome"] = "stopped"
        else:
            facts["outcome"] = "ok"
        if not forms:
            result["status"] = write_outcome.attachment_status(counts)
        if counts["attach_already_attached"]:
            result["note"] = (result.get("note", "") + " Excellent Books already lists the files "
                              "marked already_attached with the same name and size in KB.").strip()
    audit.record("apply_record_change", register=plan.payload["register"],
                 **facts, **counts, **audit.approval_facts(approved))
    return result


def _write_record(session, approved, plan, still_allowed, forms) -> dict:
    result = _execute_record(session, approved, plan, still_allowed, forms)
    if plan.payload["register"] == "PUVc" and result.get("status") == "updated":
        from . import receipts_to_confirm
        receipts_to_confirm.add_stock(session, plan.payload, result)
    if result.get("erp_said") and (result.get("status") not in ("created", "updated")
                                   or result.get("confirmed") is False):
        fields = {**(plan.payload["document_header"] or {}), **dict(plan.payload["header"])}
        write_outcome.add_refusal_facts(result, session, plan.payload["register"], fields, result["erp_said"])
    return result


RECORD_BUCKETS = ("created", "refused", "not_found_after_create", write_outcome.UNVERIFIED,
                  write_outcome.NOT_ATTEMPTED)
# not_as_planned: read back, and Books holds another price than the approved one.
CHANGE_BUCKETS = ("updated", "changed_after_preview", "not_as_planned", "refused", write_outcome.UNVERIFIED,
                  write_outcome.NOT_ATTEMPTED)
_BUCKET_OF = {"created": "created", "updated": "updated", "not_saved": "not_as_planned", write_outcome.REFUSED: "refused",
              "not_created": "not_found_after_create", "changed_after_preview": "changed_after_preview",
              write_outcome.NOT_ATTEMPTED: write_outcome.NOT_ATTEMPTED}
NO_LONGER_ALLOWED = "Not sent: writing is no longer allowed here, or the time of this call ran out."
_EARLIER_FAILED = "Not sent, because record %d before it was not proven saved."
_LATER_RECEIPT = ("Not sent, because record %d has an earlier date and was not confirmed by this approval. Excellent Books keeps the stock in date order: "
                  "after this receipt it could refuse the earlier one.")


def _judge_unconfirmed(session, register, record_id, digest, replies, result):
    """An invoice that is read back without its approval. Books refused it only when Books said so and nothing in it changed:
    then the others go on. Without that nobody knows what happened to the request. A record that did change stays as it is."""
    try:
        same = fingerprint(*_read_whole(session, register, record_id)) == digest
    except Exception:
        same = None
    if same is False:
        return
    del result["not_saved"]
    if same and write_outcome.is_update_refusal(replies[-1].body) and not any(getattr(r, "resent", False) for r in replies):
        result.update(status=write_outcome.REFUSED, proof=write_outcome.READ_BACK_PROOF, note=_of_receipts(register, NOT_CONFIRMED))
    else:
        result.update(status=write_outcome.UNVERIFIED, note=_of_receipts(register, CONFIRM_UNPROVEN))


def _execute_records(session, approved, plan, still_allowed) -> dict:
    """The approved records in order, each written and proven by reading it back before the next one is sent.
    The first that is refused, uncertain or cannot be sent stops the rest. A record that somebody changed after
    the preview is not written, and the others go on. So they do after an invoice that Books refused to confirm,
    when it is read back as it was: confirmations do not depend on each other. Only a goods receipt with a later date waits
    for the earlier ones. Each record ends in one bucket."""
    from . import conversions, receipts, receipts_to_confirm

    register, records = plan.payload["register"], plan.payload["records"]
    writes, at = approved.envelope.writes, 0
    before = json.loads(approved.envelope.before) if approved.envelope.before else [""] * len(records)
    change = bool(records[0]["record_id"])
    confirming = change and register not in PRICE_FIELDS
    done = "updated" if change else "created"
    out = write_outcome.Outcomes(CHANGE_BUCKETS if change else RECORD_BUCKETS)
    sent, stopped, proven, lines = False, None, True, 0
    earlier = None                              # the first goods receipt that was not confirmed, and its date
    for number, payload in enumerate(records, 1):
        count = len(payload["variants"]) if "variants" in payload else 1
        forms, at = writes[at:at + count], at + count
        entry = _record_entry(number, payload)
        lines += len(payload.get("lines", ()))
        why = _EARLIER_FAILED % stopped if stopped else (
            _LATER_RECEIPT % earlier[0] if earlier and receipts_to_confirm.age(payload)[0] > earlier[1] else None)
        if why is None:
            single = replace(plan, payload=payload, envelope=replace(
                plan.envelope, kind="record_change", operation="approve" if confirming else "update" if change else "create",
                writes=forms, before=before[number - 1]))
            result = {"status": write_outcome.UNVERIFIED, "note": UNVERIFIED}
            # One audit line for the plan, below: a record's own line would count one approval several times.
            with audit.capture_executor():
                try:
                    if still_allowed is not None and not still_allowed():
                        result = {"status": write_outcome.NOT_ATTEMPTED, "note": NO_LONGER_ALLOWED}
                    elif register == "PUVc" and not change:
                        result = receipts.execute_draft(session, approved, single)
                    elif payload.get("from_record"):
                        result = conversions.execute(session, approved, single)
                    else:
                        replies = []
                        result = _execute_record(session, approved, single, still_allowed, forms, replies)
                        if confirming and result.get("status") == "not_saved":
                            _judge_unconfirmed(session, register, payload["record_id"], before[number - 1], replies, result)
                        if register == "PUVc" and result.get("status") == "updated":
                            receipts_to_confirm.add_stock(session, payload, result)
                except RecordChanged as exc:
                    result = {"status": "changed_after_preview", "note": CONFIRM_CHANGED if confirming else str(exc)}
                except ChangeError as exc:              # raised before the first byte
                    result = {"status": write_outcome.NOT_ATTEMPTED, "note": str(exc)}
                except Exception:
                    pass        # it may have been sent: uncertain, and the records before it stay in the outcome
            bucket = _BUCKET_OF.get(result.get("status"))
            bucket = bucket if bucket in out.buckets else write_outcome.UNVERIFIED
            unsent = bucket in (write_outcome.NOT_ATTEMPTED, "changed_after_preview")
            sent = sent or not unsent
            if bucket == done:
                out.put(number, bucket, _created_entry(entry, result))
                continue
            if payload.get("date_order"):
                earlier = earlier or (number, receipts_to_confirm.age(payload)[0])
            if bucket != "changed_after_preview" and result.get("proof") != write_outcome.READ_BACK_PROOF:
                stopped = number
                proven = unsent or bucket == "not_as_planned" or (
                    bucket == "refused" and result.get("proof") == write_outcome.WRITE_SEQUENCE_PROOF)
            if result.get("erp_said"):
                try:
                    write_outcome.add_refusal_facts(result, session, register, {
                        **(payload["document_header"] or {}), **dict(payload["header"])}, result["erp_said"])
                except Exception:
                    pass                                # it only explains more
            if unsent:
                result = {"why": result.get("note", write_outcome.NOT_SENT),
                          **{k: result[k] for k in ("approval", "people", "next") if k in result}}
            out.put(number, bucket, dict(entry, **{k: v for k, v in result.items() if k != "register"}))
        else:
            out.put(number, write_outcome.NOT_ATTEMPTED, dict(entry, why=why))
        for later in forms:                             # what was not sent now is never sent on this approval
            approved.skip_next(*later)
    lists = out.lists()
    audit.record("apply_record_change", register=register,
                 outcome=write_outcome.batch_audit_outcome(lists, sent=sent, ok=(done,), failed=(
                     "refused", "not_found_after_create", "not_as_planned")),
                 reason="stopped_at_record_%d" % stopped if stopped else None,
                 lines=lines, **{done: len(lists[done])}, **audit.approval_facts(approved))
    note = _of_receipts(register, CONFIRM_NOTE) if confirming else PRICES_NOTE if change else RECORDS_NOTE
    if any(entry.get("proof") not in write_outcome.PROVEN for entry in lists["refused"]):
        note = note.replace("A record in refused was not saved: Books said why.",
                            "Books gave a reason for the one in refused, but it is not proven that nothing was saved: check it in Excellent Books.")
    result = dict(lists, register=register, records_planned=len(records),
                  note="The records in %s were read back from Excellent Books after writing. " % done + note)
    if stopped or lists.get("changed_after_preview") or confirming and lists["refused"]:
        result["next"] = ("" if proven else (CONFIRM_NEXT_CHECK if confirming else PRICES_NEXT_CHECK if change else RECORDS_NEXT_CHECK)
                          % stopped) + records_next(result)
    return result


RECORDS_NOTE = ("Tell the person which exist, with their numbers. A record in refused was not saved: Books said why. "
                "One in unverified may have been saved. One in not_attempted was not sent.")
RECORDS_NEXT = ("When the reason is solved, plan only the records that do not exist in Excellent Books. Never plan one in "
                "created again: Books would save it a second time.")
RECORDS_NEXT_CHECK = "First check record %d in Excellent Books: it may exist. "
INVOICES_NEXT = ("When the reason is solved, plan only the orders that have no new invoice in Excellent Books. Never plan an "
                 "order in created again: Books could make a second invoice.")
DELIVERIES_NEXT = ("When the reason is solved, plan only the orders that have no new delivery in Excellent Books. Never plan an "
                   "order in created again: Books could make a second delivery.")
RECEIPTS_NEXT = ("When the reason is solved, plan only the orders that have no new goods receipt in Excellent Books. The goods of "
                 "an order in created are on its new receipt already.")
NOT_CONFIRMED = "Books did not confirm this invoice. It was read back afterwards and nothing in it changed."
CONFIRM_UNPROVEN = ("It is not proven that Books refused this invoice. It was not confirmed when it was read back, but that can change. "
                    "Check it in Excellent Books before anything is planned again.")
CONFIRM_CHANGED = page_texts.WRITE_SUMMARY["confirmation_changed"][0]
CONFIRM_NOTE = ("Tell the person which invoices are confirmed and which are not. A record in refused was not saved: Books said why. "
                f"changed_after_preview — {CONFIRM_CHANGED} One in not_as_planned was read "
                "back unconfirmed, but something in it changed. One in unverified may be confirmed. One in not_attempted was not sent.")
CONFIRM_NEXT = ("Plan the invoices that are not confirmed again, when the reason is solved. Planning them again is harmless: a "
                "confirmed invoice is refused at the preview.")
CONFIRM_NEXT_CHECK = "First check record %d in Excellent Books: it may be confirmed. "
PRICES_NOTE = ("Tell the person which prices changed and which did not. One in changed_after_preview was not written: somebody "
               "changed it after the preview. One in not_as_planned has another price now than the approved one: Books said "
               "why. One in unverified may have been changed. One in not_attempted was not sent.")
PRICES_NEXT = ("Plan the prices that did not change again, when the reason is solved. Planning a price again is harmless: the "
               "new preview shows the price as it is now.")
PRICES_NEXT_CHECK = "First check record %d in Excellent Books: its price may have changed. "


def _of_receipts(register, text) -> str:
    """The words about confirmed invoices, for goods receipts."""
    return text.replace("invoice", "goods receipt") if register == "PUVc" else text


def records_next(outcome) -> str:
    """What the AI may plan again after a stop. A document planned twice exists twice; a price or a confirmation does not."""
    register = outcome.get("register")
    if register in PRICE_FIELDS:
        return PRICES_NEXT
    if "updated" in outcome:
        return _of_receipts(register, CONFIRM_NEXT)
    if register == "IVVc" and any(row.get("from_record", "").startswith("QTVc:")
                                  for bucket in RECORD_BUCKETS for row in outcome.get(bucket, ())):
        return ("Check the linked invoices in Excellent Books. Plan only quotations with no new invoice. "
                "Never plan a quotation in created again.")
    return {"IVVc": INVOICES_NEXT, "SHVc": DELIVERIES_NEXT, "PUVc": RECEIPTS_NEXT}.get(register, RECORDS_NEXT)


def _record_entry(number: int, payload: dict) -> dict:
    """The record's place in the preview and what it is known by."""
    if payload.get("from_record"):
        return {"record": number, "from_record": payload["from_record"]}
    if payload["record_id"]:
        return {"record": number, "record_id": payload["record_id"]}
    return {"record": number, "contact": _contact_code(payload)}


def _created_entry(entry: dict, result: dict) -> dict:
    kept = {k: v for k, v in result.items() if k not in ("status", "register", "note", "not_saved")}
    if result.get("not_saved"):
        kept.update(not_saved=result["not_saved"], note=result["note"])
    return dict(entry, **kept)


def unsent_attachments(envelope: approval.Envelope) -> list[dict]:
    """A session failure can happen before the executor gets the plan."""
    return [dict(slot=f["slot"], kb=f["kb"], outcome=write_outcome.NOT_ATTEMPTED)
            for f in json.loads(envelope.preview)["attachments"]]


def _apply_file(session, approved, slot, body, f, key, still_allowed):
    """A failed list read blocks a blind upload. After dispatch it leaves the file uncertain."""
    register, record_id = slot["register"], slot["record_id"]
    approved.check_upload_window()
    if slot["route"] == "path":
        try:
            reread_path_file(slot)  # Verify the path and hash, then release the local copy.
        except ChangeError as exc:
            return write_outcome.NOT_ATTEMPTED, str(exc)
    try:
        before = session.attach_list(register, record_id)
    except erp.SignInAgain as exc:
        raise erp.attachment_sign_in_error(exc, sent=False) from exc
    except Exception:
        return write_outcome.NOT_ATTEMPTED, "Could not read the attachment list to check for duplicates."
    listed = attachments.judge(before, before, f) == write_outcome.ALREADY_ATTACHED
    if why := approved._store.upload_uncertain(key, listed=listed):
        return write_outcome.NOT_ATTEMPTED, why
    if listed:
        return write_outcome.ALREADY_ATTACHED, None
    if still_allowed is not None:
        try:
            allowed = still_allowed()
        except erp.SignInAgain as exc:
            raise erp.attachment_sign_in_error(exc, sent=False) from exc
        except Exception:
            allowed = False
        if not allowed:
            raise erp.WritePolicyRefused("Writing is no longer allowed.")
    approved.check_upload_window()
    try:
        response = session.attach_upload(approved, register, record_id, body)
    except (erp.SignInAgain, erp.NotSent):
        raise
    except Exception:
        return write_outcome.UNVERIFIED, None
    if response is None or response.status in (401, 403):
        return write_outcome.UNVERIFIED, None
    try:
        after = session.attach_list(register, record_id)
    except erp.SignInAgain as exc:
        raise erp.attachment_sign_in_error(exc, sent=True) from exc
    except Exception:
        return write_outcome.UNVERIFIED, None
    outcome = attachments.judge(before, after, f)
    if register in attachments.LINK_REGISTERS and outcome == write_outcome.SAVED:
        uuid = erp._field(response.text, "UUID")
        if (uuid, f.stored_name, f.kb) not in after:
            return write_outcome.UNVERIFIED, None
    return outcome, None


_CREATE_RESENT = ("The create request was sent twice. The first request may have created a record. "
                  "Check in Excellent Books.")


_PURCHASE_ITEM_KEY = ("ItemCode", "Location", "VECode", "VEItemCode")


def _purchase_items(session, header):
    """Matching (address, fields) pairs, or None when the list cannot prove absence or uniqueness.

    On Books 1381 even an existing purchase item's own address can answer 404.
    Empty parts of that address matter, including the last one.
    """
    from . import records

    item = header.get("ItemCode", "")
    if not item or ":" in item:
        return None  # An empty range reads everything and a colon asks for a span.
    wanted = tuple(header.get(k, "").casefold() for k in _PURCHASE_ITEM_KEY)
    try:
        reply = session.rest_get("/PIVc", sort="ItemCode", range=item, limit=records.READ_CAP + 1, timeout=5)
        if reply.status != 200:
            return None
        root = ElementTree.fromstring(reply.body)
        if (root.tag != "data" or len(root) > records.READ_CAP
                or root.get("register") != "PIVc" or root.get("sort") != "ItemCode"
                or not records._same_span(item.casefold(), root.get("range", "").casefold())):
            return None
        matches = []
        for row in root:
            if (row.tag != "PIVc" or not row.findtext("ItemCode")
                    or any(row.find(k) is None for k in _PURCHASE_ITEM_KEY)):
                return None
            fields = {f.tag: (f.text or "").strip() for f in row}
            if tuple(fields.get(k, "").casefold() for k in _PURCHASE_ITEM_KEY) != wanted:
                continue
            prefix = f"/api/{session.cfg.company}/PIVc/"
            url = row.get("url", "")
            address = url.removeprefix(prefix)
            parts = address.split("/")
            if not url.startswith(prefix) or len(parts) != 4 or any(
                    part.casefold() != value and urllib.parse.unquote(part).casefold() != value
                    for part, value in zip(parts, wanted)):
                return None
            matches.append((address, fields))
        return matches
    except Exception:
        # A failed check cannot cancel the approved POST or prove that it created a record.
        return None


def _contact_result(session, approved, planned, response):
    from . import approval_decide, approval_send
    number = planned["record_id"]
    result = {"register": "IVVc", "record_id": number}
    try:
        # A single read omits an empty name. Reject duplicate fields and unrelated invoices.
        stored, = approval_decide._rows(session, "IVVc", "SerNr,ClientContact", number=number)
        if stored["SerNr"] != number:
            raise ValueError
        name = stored["ClientContact"]
        if name == dict(planned["header"])["ClientContact"]:
            result.update(status="updated")
        elif (name.strip() == dict(planned["before"])["ClientContact"].strip()
                and (reason := approval_send._reply(response)[0])):
            result.update(status="refused", proof=write_outcome.READ_BACK_PROOF, why=reason)
            # A missing right names the register, in every language of the server. Anything else is the invoice's own fault.
            if ElementTree.fromstring(response.body)[0].get("errstr").strip().endswith(" IVVc"):
                result.update(why=page_texts.translated(planned["preview_language"], "invoice.right"),
                              refused_field="ClientContact")
            else:
                result["erp_explanations"] = {"ClientContact": reason}
    except approval_decide._ERRORS:
        pass
    if "status" not in result:
        return _unverified("IVVc", "", "contact_unverified", 0, approved=approved)
    audit.record("apply_record_change", register="IVVc", lines=0,
                 outcome="ok" if result["status"] == "updated" else "refused",
                 document=number if isinstance(session, erp.HostedSession) else None,
                 **audit.approval_facts(approved))
    return result


def _execute_record(session, approved, plan, still_allowed, forms, replies=None) -> dict:
    planned, envelope = plan.payload, plan.envelope
    register, record_id = planned["register"], planned["record_id"]
    created_with_files = not record_id and bool(planned.get("attach"))
    header = dict(planned["header"])
    lines = [(number, dict(fields)) for number, fields in planned["lines"]]
    contact = planned.get("invoice_usercode")
    headers = {"Content-Type": "application/json" if contact else erp.FORM_CONTENT_TYPE}
    # One record, up to three bound variants of its create (TEXT_DATES): the next is sent only
    # after the previous reply matches the strict refusal shape (write_outcome.refused_on).
    # When a baseline is available, the write sequence must still match. The rest are passed
    # over on the approval's counter, so none can be sent later (Sol review 2026-11-18).
    variants = [dict(v) for v in planned.get("variants") or (planned["header"],)]
    text_field = TEXT_DATES.get(register)
    index = 0
    # A serial-numbered create (not code-keyed, not a composite key: a journal entry or a
    # price): Books' server-wide write sequence is read once, last before the FIRST send, so a
    # refusal can be proven (_nothing_saved) and a save by an earlier variant is never hidden by
    # a later baseline (Sol review of 24071fa6, MUST 1).
    # A journal entry too (2026-12-04): Books numbers it, and before this every refusal but 1011
    # (a date outside the fiscal years, an unknown account or object) was unverified.
    purchase_item = not record_id and register.casefold() == "pivc"
    sequenced = (not record_id and not purchase_item and not _code_key(variants[0])
                 and (register.casefold() == "trvc" or register.casefold() not in COMPOSITE_KEYS))
    sequence_before = None
    reply = ""
    # A password session resends a write once after a 401/403 and returns only the second
    # reply: a refusal then says nothing about the first send (Sol re-check of 01c7a6c9, MUST 1).
    resent = False
    try:
        _check_write_crash(session, register)
        try:
            review = _before_writing(session, planned, envelope, register, record_id, header)
            if purchase_item:
                absent_before = _purchase_items(session, header) == []
        except ChangeError:
            raise
        except Exception as exc:
            raise ErpRefused(write_outcome.before_write_why(
                exc, "Excellent Books could not be reached to check the record before "
                     "writing. Nothing was written. Plan the change again."))
        if not forms:
            return {"register": register, "record_id": record_id}
        if reason := vivc_build_reason(register, getattr(session, "system_version", None), session):
            raise VivcBuildUnverified(reason)
        for index, (method, path, form_body) in enumerate(forms):
            try:
                erp.check_desktop_write_budget()
                if index and still_allowed is not None and not still_allowed():
                    raise erp.WritePolicyRefused(write_outcome.NOT_SENT)
                if sequenced and not index:
                    sequence_before = _server_sequence(session, register)
                elif sequence_before is not None and not _unchanged_sequence(
                        session, register, sequence_before):
                    # The form before answered 1142, yet the server wrote: it may have been
                    # saved, so no further form goes out (Sol re-check of a68b191d, MUST 1).
                    return _unverified(register, "", "server_wrote_between_forms", len(lines),
                                       approved=approved)
                if not record_id and envelope.operation == "approve" and register in approvals.STATUS_REGISTERS:
                    review = _confirmation_check(session, planned, header)
                if review:
                    audit.record("apply_record_change", register=register, outcome="failed",
                                 reason="not_attempted", lines=len(lines), **audit.approval_facts(approved))
                    return {"status": write_outcome.NOT_ATTEMPTED, "register": register,
                            "record_id": record_id, "note": review["why"],
                            **{k: review[k] for k in ("approval", "people", "next") if k in review}}
                response = session.request(session.cfg.origin + path,
                                           form_body.encode("utf-8" if contact else "ascii"), headers,
                                           method=method, approved=approved)
            except erp.WriteConnectionLost as exc:
                # Books that still answers on this sign-in did not restart: no block.
                if (exc.dropped and not exc.books_answering
                        and register.casefold() not in _RECIPE_REGISTERS):
                    _remember_write_crash(session, register)
                return dict(_unverified(register, "", "write_connection_lost", len(lines),
                                        approved=approved), note=exc.suspension_reason,
                            **write_outcome.connection_loss(exc))
            except erp.VersionChanged:
                reason = vivc_build_reason(register, getattr(session, "system_version", None), session)
                return _unverified(register, "", "version_changed", len(lines), reason,
                                   approved=approved)
            except Exception as exc:
                if write_outcome.send_failure(exc) == write_outcome.NOT_ATTEMPTED:
                    if index and not _unchanged_sequence(session, register, sequence_before):
                        return _unverified(register, reply, "earlier_form_unverified", len(lines),
                                           approved=approved)
                    audit.record("apply_record_change", register=register, outcome="failed",
                                 reason="not_attempted", lines=len(lines),
                                 **audit.approval_facts(approved))
                    return {"status": write_outcome.NOT_ATTEMPTED, "register": register,
                            "note": write_outcome.not_sent_why(exc)}
                # A timeout after the request left: it may have been written.
                return _unverified(register, "", "no_reply", len(lines), approved=approved)
            if contact:
                return _contact_result(session, approved, planned, response)
            if replies is not None:
                replies.append(response)
            reply = response.text
            status = getattr(response, "status", 200)
            resent = resent or bool(getattr(response, "resent", False))
            if created_with_files and resent:
                # Even a successful second reply leaves the first create unresolved.
                result = _unverified(register, "", "create_resent", len(lines), _CREATE_RESENT,
                                     approved=approved)
                if status >= 400:
                    result["http_status"] = status
                    result["erp_said"] = write_outcome.access_refusal(status, response.body) or []
                return dict(result, _attachment_stop=_CREATE_RESENT)
            if status >= 400:
                said = write_outcome.access_refusal(status, response.body)
                if said is not None:     # the allowlisted access-rights refusal, by message only
                    # A denial of a retry only covers that form. Earlier forms need the
                    # sequence comparison above, which can run only with a readable baseline.
                    # A denial of a resend does not cover the first send.
                    if resent or (index and sequence_before is None):
                        # Unverified, but in the denial's filtered words only: the raw reply
                        # can echo a session (Sol re-check of b4a8d421, MUST).
                        return dict(_unverified(register, "", "earlier_form_unverified",
                                                len(lines), approved=approved),
                                    erp_said=said, http_status=status)
                    audit.record("apply_record_change", register=register, outcome="failed",
                                 reason="access_refused_http_%d" % status, lines=len(lines),
                                 **audit.approval_facts(approved))
                    return {"status": write_outcome.REFUSED, "proof": write_outcome.MESSAGE_PROOF,
                            "register": register,
                            "erp_said": said, "http_status": status,
                            "note": write_outcome.ACCESS_REFUSED}
                if write_outcome.access_unclear(status, response.body):
                    return dict(_unverified(register, reply, "http_401_empty", len(lines),
                                            approved=approved),
                                http_status=status, note=write_outcome.ACCESS_UNCLEAR)
                return _unverified(register, reply, "http_%d" % status, len(lines),
                                   approved=approved)
            refused = bool(text_field) and write_outcome.refused_on(
                status, reply, FALLBACK_ERROR, text_field, update=bool(record_id))
            if not (refused and index + 1 < len(forms)):
                break
    finally:
        for later in forms[index:]:
            if approved.peek_next(*later):
                approved.skip_next(*later)
    if refused:
        # A 1142 can accompany a save across create variants: a create proves its refusal
        # only with an unchanged sequence. An update recognizes the reply by message only
        # (measured 2026-11-18, QTVc 70 and 74). A resend is kept unverified in either case.
        if resent or (not record_id and not _unchanged_sequence(session, register, sequence_before)):
            return _unverified(register, reply, "refused_without_sequence_proof", len(lines),
                               approved=approved)
        audit.record("apply_record_change", register=register, outcome="failed",
                     reason="refused_%s_every_form" % FALLBACK_ERROR, lines=len(lines),
                     **audit.approval_facts(approved))
        if record_id:
            note = ("Excellent Books refused this change with its error %s on the %s the %s "
                    "already holds (Books reads that date in a form that changes from day to "
                    "day). Books normally saves nothing in this case, but this connector could "
                    "not confirm it: check in Excellent Books before trying again. Tell the "
                    "person that the change is made in Excellent Books itself."
                    % (FALLBACK_ERROR, text_field, register))
            proof = write_outcome.MESSAGE_PROOF
        else:
            note = ("Excellent Books refused the %s %s in every form this connector may send "
                    "(its error %s), so nothing was saved. Tell the person; the %s is created "
                    "in Excellent Books itself." % (register, text_field, FALLBACK_ERROR,
                                                   register))
            proof = write_outcome.WRITE_SEQUENCE_PROOF
        said = erp.reply_problems(reply)
        return {"status": write_outcome.REFUSED, "proof": proof, "register": register, "erp_said": said,
                **write_outcome.refusal_explanations(said), "note": note}
    header = variants[index] if index < len(variants) else header
    blank = bool(text_field) and len(variants) > 1 and header.get(text_field) == ""
    # One write with the date blank: planned so (no date given, or the person's own blank).
    blank_default = (bool(text_field) and not record_id and len(variants) == 1
                     and header.get(text_field) == "")

    code_key = _code_key(header)
    made = None
    keyed_by_what_was_sent = False
    if purchase_item:
        after = _purchase_items(session, header)
    if not record_id and (created_with_files or purchase_item or register.casefold() in OPTIONAL_KEY_PARTS):
        # Hosted mode filters reply_problems. Check Books' own messages in the raw reply,
        # never a record field. A duplicate can echo our code, name and other values.
        # On a claim it is the receipt number of a line: nothing is saved, and the sequence below proves it.
        receipt = (register == "ExpVc" and "<ExpVc" not in reply
                   and re.search(r"""<error\b[^>]*\bfield=['"]DocNr['"]""", reply))
        if not receipt and (re.search(r"""<error\b[^>]*\bcode=['"](1547|1545)['"]""", reply)
                or re.search(r"""<message\b[^>]*already registered""", reply, re.I)
                or ((created_with_files or purchase_item) and reply.strip().casefold() == "already registered")):
            kind = {"plvc": "price", "pldefvc": "price list"}.get(register.casefold(), "record")
            return _unverified(register, reply, "identity_not_confirmed", len(lines),
                               "Excellent Books answered that this %s is already registered: the "
                               "one there may be someone else's. Check it in Excellent Books." % kind,
                               approved=approved)
    if not record_id and register.casefold() == "trvc":
        if write_outcome.refused_on(status, response.body, "1011", "DebVal"):
            if resent or not _unchanged_sequence(session, register, sequence_before):
                return _unverified(register, reply, "refused_without_sequence_proof", len(lines),
                                   approved=approved)
            audit.record("apply_record_change", register=register, outcome="failed",
                         reason="refused_1011", lines=len(lines), **audit.approval_facts(approved))
            said = erp.reply_problems(reply)
            return {"status": write_outcome.REFUSED, "proof": write_outcome.WRITE_SEQUENCE_PROOF,
                    "register": register, "erp_said": said,
                    **write_outcome.refusal_explanations(said),
                    "note": "Excellent Books refused the unbalanced transaction. Nothing was saved."}
        returned = erp.list_records(response.body, register)
        if len(returned) == 1:
            key = _transaction_id(returned[0])
            if _TRANSACTION_ID.fullmatch(key):
                record_id = key
        if not record_id:
            if sequenced and not resent and _nothing_saved(session, register, status, response.body,
                                                           sequence_before):
                return _refused_nothing_saved(register, reply, len(lines), approved)
            if sequenced and not resent and (messages := _keyless_refusal(
                    session, register, response, sequence_before)):
                return _refused_nothing_saved(register, messages, len(lines), approved, keyless=True)
            return _unverified(register, reply, "no_record_in_reply", len(lines), approved=approved)
    elif purchase_item:
        # An error in the reply: the row may be a colleague's, saved between our two reads.
        if not absent_before or not after or len(after) != 1 or resent or re.search(r"<error\b", reply):
            return _unverified(register, reply, "identity_not_confirmed", len(lines), approved=approved)
        record_id, stored = after[0]
        stored_lines = {}
    elif not record_id and register.casefold() in OPTIONAL_KEY_PARTS:
        # The key is what was sent (its parts hold no "/"), never the reply's URL.
        record_id = _composite_id(register, header)
        keyed_by_what_was_sent = True
    elif not record_id:
        made = _URL.search(reply)
        if made and made.group(1).casefold() == register.casefold():
            # Books ends a code-keyed URL with "/" (PLVc, measured 2026-12-03); a key never does.
            if created_with_files:
                record_id = _created_file_id(register, made.group(2))
                if not record_id:
                    return _unverified(register, reply, "invalid_record_id", len(lines), approved=approved)
            else:
                record_id = urllib.parse.unquote(made.group(2).rstrip("/"))
        elif code_key:
            record_id = header[code_key]          # a code-keyed register: look for that code
        else:
            if sequenced and not resent and _nothing_saved(session, register, status, response.body,
                                                           sequence_before):
                return _refused_nothing_saved(register, reply, len(lines), approved)
            if sequenced and not resent and (messages := _keyless_refusal(
                    session, register, response, sequence_before)):
                return _refused_nothing_saved(register, messages, len(lines), approved, keyless=True)
            return _unverified(register, reply, "no_record_in_reply", len(lines), approved=approved)

    if not purchase_item:
        try:
            stored, stored_lines, _ = _read_whole(session, register, record_id,
                                                  created_with_files=created_with_files)
        except Exception:
            # Not knowing is not "not there": a failed read never says nothing was made.
            result = _unverified(register, reply, "read_back_failed", len(lines), approved=approved)
            return dict(result, number_in_reply=record_id) if made else result       # the person knows where to look
    created = not planned["record_id"]
    if stored is None and created and not made and (
            keyed_by_what_was_sent or (code_key and record_id == header[code_key])):
        # The code was absent just before the write and is absent after it: not made.
        audit.record("apply_record_change", register=register, outcome="failed",
                     reason="not_created", lines=len(lines),
                     **audit.approval_facts(approved))
        said = erp.reply_problems(reply)
        return {"status": "not_created", "register": register, "erp_said": said,
                **write_outcome.refusal_explanations(said),
                "note": "Excellent Books did not create it: no record with this code exists "
                        "after the write. " + write_outcome.said_note(
                            "Tell the person what Books asked for (erp_said) and plan it again "
                            "with that.", " Then plan it again.")}
    if stored is None:
        result = _unverified(register, reply, "not_read_back", len(lines), approved=approved)
        return dict(result, number_in_reply=record_id) if made else result
    if created_with_files:
        # A reply URL only locates the read. Require the exact key in that read, including
        # every composite part. A matching Code cannot stand in for a different SerNr.
        if register.casefold() in COMPOSITE_KEYS or register.casefold() in OPTIONAL_KEY_PARTS:
            proven = _composite_id(register, stored)
        elif code_key:
            proven = stored.get(code_key)
        else:
            proven = stored.get("SerNr") or stored.get("Code")
        if (not proven or write_outcome._clean(proven) != record_id
                or planned["attach"][0]["record_id"] not in (None, record_id)):
            return _unverified(register, reply, "identity_not_confirmed", len(lines), approved=approved)
    if created and code_key:
        # Books answers HTTP 200 "Already registered" for a code another user made in between,
        # stores nothing and echoes our values: the record read back must carry our code AND
        # our name to be ours (Sol re-check 2026-11-17, MUST 1).
        name_key = next((k for k in header if k.casefold() == "name"), None)
        verdict, theirs = write_outcome.judge_create(
            stored, header[code_key], header[name_key] if name_key else None,
            code_field=code_key, name_field=name_key or "Name")
        if verdict != write_outcome.CREATED:
            return _unverified(register, reply, "identity_not_confirmed", len(lines),
                               "A %s record with this %s is there%s; it may not be the one "
                               "approved. Check it in Excellent Books." % (
                                   register, "code" if code_key.casefold() == "code" else
                                   "number", " under another name (%s)" % theirs if theirs
                                   else ", but not as approved"), approved=approved)
    date_checks = planned.get("date_checks", {})
    zero_checks = planned.get("zero_checks", {})
    known_format = [planned["date_format"]] if planned.get("date_format") else []

    def readback_format():
        if not known_format:
            try:
                known_format.append(_fresh_date_format(session))
            except (OSError, erp.HTTPException, erp.ErpError):
                known_format.append(None)
        return known_format[0]

    def field_saved(field, wanted, kept, side):
        if purchase_item and side == "header" and field in _PURCHASE_ITEM_KEY:
            return wanted.casefold() == (kept or "").casefold()
        if planned.get("reversal_of") and side == "lines":
            return _posting_value(field, wanted) == _posting_value(field, kept)
        if kept in (None, "") and field in zero_checks.get(side, ()) and _amount(wanted) == 0:
            return True
        if field not in date_checks.get(side, ()):
            return _same(wanted, kept)
        if wanted == (kept or ""):
            return True
        if not wanted or not kept or not any(c.isdigit() for c in kept):
            return False
        try:
            return (dates.to_wire(field, wanted, readback_format, local=False, date_only=True)
                    == dates.to_wire(field, kept, readback_format, local=False, date_only=True))
        except ValueError:
            return False

    not_saved = [{"field": k, "wanted": v, "stored": stored.get(k, "")}
                 for k, v in header.items() if not field_saved(k, v, stored.get(k), "header")]
    for number, fields in lines:
        now = stored_lines.get(number)
        if now is None:
            not_saved.append({"line": number, "field": "(the whole line)", "wanted": "a line",
                              "stored": ""})
            continue
        not_saved += [{"line": number, "field": k, "wanted": v, "stored": now.get(k, "")}
                      for k, v in fields.items() if not field_saved(k, v, now.get(k), "lines")]
    if planned.get("reversal_of"):
        # Books omits zeros and fills an empty Comment with the account name.
        expected = dict(lines)
        for number, now in stored_lines.items():
            fields = expected.get(number, {})
            for k in (*_TR_WIRE, "ovst"):
                if k == "Comment" or k in fields or k not in now:
                    continue
                wanted = "0" if k in _TR_NUMERIC else ""
                if not field_saved(k, wanted, now[k], "lines"):
                    not_saved.append({"line": number, "field": k, "wanted": wanted, "stored": now[k]})
    if purchase_item and not_saved:
        return _unverified(register, reply, "identity_not_confirmed", len(lines), approved=approved)
    if created and register.casefold() == "plvc" and any("line" not in e for e in not_saved):
        # Sol review 2026-12-03 MUST 1: "Already registered" in a race echoes our price and keeps
        # theirs; a price not stored as approved may not be ours.
        return _unverified(register, reply, "identity_not_confirmed", len(lines),
                           "A price for item %s on price list %s is there, but not as approved; "
                           "it may be someone else's. Check it in Excellent Books."
                           % (header.get("ArtCode"), header.get("PLCode")), approved=approved)
    # A create that happened is "created" even when Books changed a value: the record exists,
    # and calling it anything else invites a second create.
    status = "created" if created else "not_saved" if not_saved else "updated"
    approving = approval_fields(register)
    approval_saved = any(k.casefold() in approving and v == "1"
                         and _same(v, stored.get(k)) for k, v in header.items())
    approval_saved = approval_saved or any(
        k.casefold() in approving and v == "1"
        and _same(v, stored_lines.get(number, {}).get(k))
        for number, fields in lines for k, v in fields.items())
    # After a saved approval, the rest of the document is compared with the plan-time read. A
    # difference is reported, never a failure: Books saved what the person approved (review
    # 2026-11-17 M1), and the read-back cannot tell Books' own work from another user's.
    changed_after = (_changed_after_write(register, planned["document_header"],
                                          planned["document_lines"], stored, stored_lines,
                                          header, lines)
                     if not created and envelope.needs_ack and approval_saved else [])
    # A code can be a personal ID. Only a serial number confirmed by the read-back is
    # eligible for the hosted write trail.
    document = None
    if (isinstance(session, erp.HostedSession) and stored.get("SerNr") == record_id
            and stored.get("Code") != record_id):
        document = record_id
    audit.record("apply_record_change", register=register,
                 outcome="ok" if created or not not_saved else "failed",
                 reason=("fields_changed_by_erp" if created and not_saved else
                         "fields_not_saved" if not_saved else
                         "changed_after_write" if changed_after else None), lines=len(lines),
                 document=document,
                 **audit.approval_facts(approved))
    result = {"status": status, "register": register, "record_id": record_id,
              "not_saved": not_saved,
              "note": "The record and its lines were read back from Excellent Books after "
                      "writing."}
    if envelope.operation == "approve" and approval_saved:
        result["confirmed"] = True
    elif created:
        # Only known documents have a confirmation state. Payment drafts are completed in Books.
        # Most companies never confirm a sales order, so nothing is said there.
        flags = APPROVAL_FIELDS.get(register.casefold()) if register.casefold() != "orvc" else None
        if register.casefold() in ("opvc", "ppvc"):
            flags = ("DoneFlag",)
        if flags and not any(_same("1", stored.get(field)) for field in flags):
            result["confirmed"] = False
    if (blank or blank_default) and created:
        # Said from the read-back, not from what was sent (Sol review 2026-11-18, SHOULD).
        kept = str(stored.get(text_field) or "").strip()
        result["valid_until"] = (BLANK_NOT_STORED % kept if kept else
                                 BLANK_RESULT if blank else BLANK_DEFAULT_RESULT)
        result["note"] += " " + result["valid_until"]
    # The reply of a confirmed goods receipt has messages, and even an error, about the deliveries that Books works through (section 26).
    said = [] if register == "PUVc" and approval_saved else erp.reply_problems(reply)
    if said:
        result["erp_said"] = said
        if status == "not_saved":
            result.update(write_outcome.refusal_explanations(said))
        result["note"] += (" Books also sent the messages in erp_said; on a write that was "
                           "read back they are usually progress, not failure.")
    if not_saved:
        result["note"] += (" The fields in not_saved did not take the value asked for: Books "
                           "refused or recalculated them. Tell the person; do not apply again.")
    if changed_after:
        result["changed_after_write"] = changed_after
        result["note"] += " " + write_outcome.CHANGED_AFTER_WRITE % ", ".join(changed_after)
    return result


def _changed_after_write(register: str, before: dict, before_lines: dict, after: dict,
                         after_lines: dict, set_header: dict, set_lines: list) -> list:
    """The fields of the document that differ from the plan-time read, other than the ones the
    plan set, the approval fields and what Books is measured to derive on this write (DERIVED).
    Header names first, then "line N field"; "line N" for a line that appeared or went; a
    secret-named field only as "a field that is not shown". A line the plan added is compared
    with an empty line, leaving out its own fields (checked as `not_saved`) and Books' measured
    fill of a new line."""
    derived = DERIVED.get(register.casefold(), {})
    own = approval_fields(register)
    approving = any(k.casefold() in own for k in set_header) or any(
        k.casefold() in own for _, fields in set_lines for k in fields)
    change = derived.get("line_change") or {}
    when = {f.casefold() for f in change.get("when", ())}
    recalculated = {n for n, fields in set_lines if when & {k.casefold() for k in fields}}
    added = {n for n, _ in set_lines if n not in (before_lines or {})}
    new_line = derived.get("new_line") or {}
    skip = {k.casefold() for k in set_header} | set(own)
    if approving:
        skip |= {f.casefold() for f in derived.get("approve", ())}
        filled = {k.casefold() for k, v in (before or {}).items() if v not in ("", None)}
        skip |= {f.casefold() for f in derived.get("approve_if_blank", ())
                 if f.casefold() not in filled}
    if recalculated:
        skip |= {f.casefold() for f in change.get("header", ())}
    if added:
        skip |= {f.casefold() for f in new_line.get("header", ())}
    names, hidden = [], False

    def differ(old: dict, new: dict, skipped: set, label: str) -> None:
        nonlocal hidden
        for k in sorted(set(old) | set(new)):
            if k.casefold() in skipped or old.get(k) == new.get(k):
                continue
            if privacy.is_secret_field(k, register=register):
                hidden = True
            else:
                names.append(label + k)

    differ(before or {}, after or {}, skip, "")
    written = {n: {k.casefold() for k in fields} for n, fields in set_lines}
    line_derived = {f.casefold() for f in change.get("line", ())}
    for number in sorted(set(before_lines) | set(after_lines)):
        old, new = before_lines.get(number), after_lines.get(number)
        if number in added and new is not None:
            differ({}, {k: v for k, v in new.items() if v not in ("", None)},
                   set(own) | written[number]
                   | {f.casefold() for f in new_line.get("line", ())}, "line %d " % number)
            continue
        if old is None or new is None:
            names.append("line %d" % number)
            continue
        skipped = set(own) | written.get(number, set())
        if number in recalculated:
            skipped |= line_derived
        differ(old, new, skipped, "line %d " % number)
    if hidden:
        names.append("a field that is not shown")
    return names
