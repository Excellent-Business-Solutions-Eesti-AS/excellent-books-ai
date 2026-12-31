"""Reading a register directly — the fast path for a question about current state.

`sort` names the key and `range` filters on it. They are one mechanism, not two: the ERP echoes
`sort`, `key` and `range` back in the response's own `<data …>` attributes, so a call can be
checked against what the server thought it was asked. Measured on the 40 GB demo database,
`ARVc` sorted by `DueDate` over December 2025 returns all 5,611 open invoices in 0.57 s, where
`ARRn` — the report that answers the same question — times out at 90 s and does not even parse
as a table. Reports exist to compute, group and format; a support register already holds the
answer, and the ERP indexes it.

**Three narrowing parameters, and the ERP treats each one differently when it is wrong.** This
is the whole reason this module has gates rather than passing arguments through:

- **`sort` fails two different ways, and only one of them is cheap.** A name the register does
  not carry at all is HTTP 422 in 0.02 s. A field it *does* carry but is not indexed on — the
  realistic mistake, `CustName` rather than `CustCode` — **hangs**: it did not answer in 120 s
  on the demo database. So a catalogued register's key list is enforced, and every call carries
  a timeout, because "it will error quickly" turned out to be true only of the wrong half.
- **`fields` is silently lenient.** Ask for `InvoiceNr,NoSuchField,RVal` and two columns come
  back, no error. Harmless in its rows, but a column missing for that reason reads as a field
  that is empty, so an unknown name is refused rather than dropped.
- **`filter.` is silently WRONG.** `filter.NoSuchField=X` returns every row in the range as
  though it had filtered, and `filter` is NOT echoed in the response attributes, so nothing in
  the answer reveals it. That is why a server-side filter is only offered against a field list
  somebody checked — `match` needs the register catalogue, and `where` (which filters here,
  after the rows arrive) is always available instead.

A register nobody catalogued still answers, the same decision as the document template: the
tool would otherwise be useless the first time somebody asks about a register we did not think
of. What it cannot do for such a register is `match`, and it says which checks it skipped.
"""
from __future__ import annotations

import datetime
import re
import time
from collections import Counter, defaultdict
from dataclasses import replace
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path
from typing import Optional

import yaml

from . import card_notes, config, control, money, preview_texts, privacy, register_fields, remote_catalog, reports
from .erp import (CompanyAccessError, HTTPException, IncompleteRead, MyStandardUnavailable, Response,
                  UUID_SORT_REFUSAL, _ROOT_DATA, _elements, data_attrs,
                  desktop_read_remaining, iter_record_lines, list_lines, list_records,
                  records_with_lines)

READ_CAP = 5000
FOUND = 20      # at most this many found records are read one by one (0.06 s each) for each page of the search
KEYS = 100      # at most this many codes of one `where` list are read by the index (6 to 12 s)
EXCEL_ROWS = 100_000
# Totals, groups, count rules and filtered lists resume at the last key reached
# within this time budget (ESTSTD-2042). Measured on pkorea 2026-12-11: one
# 5,001-record read takes 0.6-4 s, so a million records would take minutes.
PAGE_BUDGET = 60.0
HOSTED_PAGE_BUDGET = 25.0
# In the plugin, the read stops this long before Claude Desktop's own end of the call, to shape
# the answer (approval.DESKTOP_CALL_BUDGET_SECONDS).
PLUGIN_ANSWER_SECONDS = 5.0
_now = time.monotonic
# Registers that grow without end are read only with a range on one of their keys (Kaupo,
# 2026-12-04: "dont GET all ActVc records"; keys measured on pkorea 1377).
NEEDS_RANGE = {"ActVc": ("TransDate", "CUCode", "ActType", "PRCode", "SerNr")}
_NEEDS_RANGE_FOLDED = {name.casefold(): name for name in NEEDS_RANGE}
NEEDS_RANGE_WHY = ("%s (activities: every call, mail and task) is read only with a range: a date "
                   "span on TransDate (2026-11-01:2026-11-30), one customer on CUCode, one "
                   "activity type on ActType or one project on PRCode; a span needs both ends. "
                   "Ask the person which period or customer they mean; do not read it slice "
                   "by slice to cover everything.")
MAX_ROWS = 200
# The page when nothing was filtered, summed or grouped (project review 2026-10-04, Kaupo: yes).
# The overdue question read 200 rows of ARVc, 44,985 chars, and took 12-15 s against 4-6 s for
# answers of 2k chars; a page of 50 with the count, and a hint to sum or group, answers it.
PAGE_ROWS = 50
PAGE_HINT = ("Showing %d of %d rows. Do not page through them: sum=[...] totals every row, and "
             "group_by=<field> answers \"by customer\" or \"by supplier\" in one call. Pass "
             "max_rows only when the person asked to see the rows themselves.")
# where={"Closed": ""} matched no order: a checkbox is "0" or "1", never blank, and an empty
# answer read as "no open orders" (live claude.ai test, 2026-12-02).
BLANK_FILTER_NOTE = ("Nothing matched, and a filter value was blank (\"\"). A blank matches "
                     "only an empty field. Use \"0\" for an unticked box such as Closed. Do not "
                     "report \"none\" before checking the value.")


NUMBER_TYPE = re.compile(r"M4(?:[0-9]*U?Val|Qty|Rate|Int|Long)")


def _zero_fields(where, types, rows):
    """Books can omit zero. Infer a number only when no type is known and all filled cells agree."""
    result = set()
    for field in where:
        kind = types.get(field)
        if kind:
            if kind == "M4Mark" or NUMBER_TYPE.fullmatch(kind):
                result.add(field)
            continue
        for row in rows:
            value = row.get(field)
            if value is not None and str(value).strip():
                if reports._as_number(value) is None:
                    result.discard(field)
                    break
                result.add(field)
    return result


def _has_blank(*filters) -> bool:
    """True when a where/match filter asks for a blank value."""
    for given in filters:
        for value in (given or {}).values() if isinstance(given, dict) else ():
            values = value if isinstance(value, list) else [value]
            if any(isinstance(v, str) and v.strip() in ("", "=") for v in values):
                return True
    return False
# A floor under the hang above. Long enough for the slowest measured good call (1.82 s
# untrimmed over 5,611 records) with room to spare, short enough to be an answer.
TIMEOUT = 60.0
NO_REGISTER_RIGHT = ("The Books user may not read this register. Ask a Books administrator "
                     "to check the user's access group and change it if needed.")

# Used with fullmatch: "$" alone lets a trailing newline through (Sol review, 2026-12-04).
_IDENTIFIER = re.compile(r"^[A-Za-z][A-Za-z0-9_]{1,31}$")
_cache: dict = {}

# A register a model reaches for that answers with nothing, and where the answer lives instead.
# VEVc answers HTTP 200 and no records on the demo (a made-up register answers 404), and a
# supplier lookup spent up to five of its eight calls there (speed repeat runs, 2026-09-30).
# Said only when it came back empty, so a database that does use it is not contradicted.
# Pointed at the purchase registers, where `VEName` finds a supplier and its VECode in one call.
EMPTY_HERE = {
    "VEVc": ("VEVc returned no records. Suppliers are contacts, and the purchase registers carry "
             "the supplier's name: find_records on APVc (open purchase invoices) or VIVc (all "
             "purchase invoices) with where={\"VEName\": \"contains:<part of the name>\"} gives "
             "its VECode in one call."),
}


# -- the span, and the two different ways it loses records -------------------------------------
#
# Measured on the demo 2026-09-16, three repeats of every call. A `range` costs records in two
# unrelated ways, and only one of them leaves a trace in the response:
#
#   A. THE ERP SUBSTITUTES A SPAN IT CAN READ. `range` is parsed in the key's own type, and a
#      span that does not parse is replaced rather than refused — HTTP 200 throughout:
#
#        sort=DueDate    range=0:zzzzzzzz  -> echoed 2026-09-01:2026-09-16     0 of 2210
#        sort=DueDate    range=abc:def     -> echoed 2026-09-16:2026-09-16     0 of 2210
#        sort=SerNr      range=0:zzzzzzzz  -> echoed 0:0                       0 of 200
#        sort=SerNr      range=2020-01-01:2030-12-31 -> echoed 2020:2030       0 of 200
#        sort=TransDate  range=0:zzzzzzzz  -> echoed 2026-09-01:2026-09-16    72 of 200
#
#      The last is the dangerous one: 72 is a plausible answer, and it answers a question
#      nobody asked. The substitute is visible in the `<data …>` echo, so it is checkable.
#
#   B. THE SPAN IS HONOURED AND RECORDS STILL FALL OUTSIDE IT. Echoed verbatim, and short:
#
#        ARVc sort=CustCode      range=0:zzzzzzzz  ->  2197 of 2210  (3,761.28 of receivables)
#        ItemStatusVc sort=Code  range=0:zzzzzzzz  ->   125 of 130
#
#      No endpoint pair fixes this. A span ending at U+FFFF loses the same 13,
#      one starting at '!' loses 2, and 0x01 to U+10FFFF returns exactly those 2
#      and loses the other 2,208. The ERP's collation is not code-point order and cannot be
#      reasoned about from here.
#
# So B is answered before the call rather than after it: a span that MEANS "everything" is a
# model writing "no filter", not a customer band, and it is dropped. An unranged read is
# free of that span's losses, and measured it is no slower — ARVc unranged 0.09 s against 0.10 s.
# A deliberate narrowing is still sent, because a person who asks for C000001:C000050 wants
# C000001:C000050. A is answered by reading the echo and refusing rows from the wrong question.

_OPEN_LOW = re.compile(r"^0*1?$")           # "", "0", "1", "00000000" — a model writing "from
                                            # the beginning". A real code never looks like this.


def _open_high(bound: str) -> bool:
    """An upper bound that means "to the end": empty, a run of z/Z/9, or a top code point."""
    if bound == "":
        return True
    if len(bound) >= 4 and (set(bound) <= set("z") or set(bound) <= set("Z")
                            or set(bound) <= set("9")):
        return True
    return len(bound) == 1 and ord(bound) >= 0xFFF0


def is_catch_all(span: str) -> bool:
    """Does this span mean "the whole register"? Then it is not a span.

    Deliberately asymmetric: a false positive costs one unranged read, which is complete and
    measured no slower. A false negative leaves the caller the narrowing they asked for. Being
    wrong here can make the answer slower; it cannot make it short.
    """
    if not span or ":" not in span:
        return False                        # a bare value is an exact match — the ERP expands
    low, _, high = span.partition(":")
    return bool(_OPEN_LOW.match(low.strip())) and _open_high(high.strip())


# A start date no business record needs: a model writing "from the beginning" as a date.
# Measured 2026-10-04 (the bench's correctness check): e01 sent DueDate 2000-01-01:<yesterday>
# and lost 3 of 2,212 overdue invoices, the three with no due date, which sort before every date.
_GUESSED_START = re.compile(r"^([01]\d\d\d|2000)-\d\d-\d\d$")


# Where a blank date belongs in an open-start answer: the due date of an OPEN invoice (an
# invoice with no due date is still owed; the documented overdue rule is range=":<yesterday>").
# Nowhere else: on ORVc PlanShipDate 152 of 171 orders have no planned date, and dropping a
# guessed start there ADDED them to "planned before X" (the SVOVc/ORVc agent, 2026-10-04).
BLANK_DATES_BELONG = {("ARVc", "DueDate"), ("APVc", "DueDate")}
# Where a blank date means "not set" and must NOT come with an open start: the planned date of an
# order. ":X" on ORVc PlanShipDate returned 173 orders, 154 of them with no planned date; with a
# real lower bound (1900-01-01:X) the ERP returned the 19 that have one (measured 2026-10-04,
# order-register review M1). An open start there is rewritten to that bound, and said.
BLANK_MEANS_UNSET = {("ORVc", "PlanShipDate"), ("SVOVc", "PlanShipDate")}
LOWEST_DATE = "1900-01-01"
CURRENCY_NOUNS = {"ORVc": "orders", "SVOVc": "service orders"}


def guessed_start(sort: str, span: str, register: str = "") -> bool:
    """Does this span start on a date that only means "from the start"? Then the start goes.
    Only on the keys of BLANK_DATES_BELONG, and only when the span reaches past 2000:
    "2000-01-01:2000-12-31" is a question about 2000 (re-review 04.10, S4)."""
    if (str(register or ""), str(sort or "")) not in BLANK_DATES_BELONG:
        return False
    low, sep, high = str(span or "").partition(":")
    low, high = low.strip(), high.strip()
    return bool(sep) and bool(_GUESSED_START.match(low)) and (not high or high[:4] > "2000")


def _same_span(asked: str, echoed: str) -> bool:
    """`range=9906` comes back as `9906:9906` — the ERP's own expansion, not a substitution.
    Reading that as one would refuse every exact-value lookup."""
    expand = lambda s: s if ":" in s else "%s:%s" % (s, s)
    return expand(asked.strip()) == expand(echoed.strip())


def _rule_fields(rule: dict) -> set:
    return set(rule.get("keep") or {}) | set(rule.get("drop") or {}) | \
        set(rule.get("negative_when") or {}) | ({rule["serial"]} if rule.get("serial") else set())


# The OK box: OKFlag on invoices, DoneFlag on payments (Kaupo, 2026-10-01).
CONFIRMED_BY = {"OKFlag", "DoneFlag"}
# A note names what it left out by number up to this many; past it, a count only.
NAMED_UP_TO = 5


_LAST_WORD = re.compile(r"[A-Z][a-z0-9]*$")


def _missing_why(register: str, entry: dict, missing: list, allowed: set) -> str:
    """Why a where, sum or group on `missing` was refused, and where to look instead: the
    register file's own pointer (`elsewhere`), else its fields ending in the same word —
    `CustName` on APVc is `VEName` there."""
    hints = []
    for name in missing:
        pointer = (entry.get("elsewhere") or {}).get(name)
        tail = _LAST_WORD.search(str(name))
        alike = sorted(f for f in allowed if tail and f != name and f.endswith(tail.group(0)))
        if pointer:
            hints.append(pointer)
        elif alike:
            hints.append("For %s, the nearest here: %s." % (name, ", ".join(alike)))
    # "Catalogued": the ERP may have the field (SVOVc TotCost does), this connector does not read
    # it, and "has no field" told the model it does not exist (order-register review N6).
    return ("%s has no catalogued field %s, so the register was not read: a where, sum or group "
            "on it could match nothing. %s" % (register, ", ".join(missing), " ".join(hints))).strip()


def _clear(names, register: str) -> list:
    """Names that may be shown in an error or a note: never a secret-named one."""
    return [n for n in names if not privacy.is_secret_field(n, register=register)]


def _not_declared(register: str, declared: dict, asked: list,
                  entry: Optional[dict] = None, known: Optional[set] = None) -> Optional[dict]:
    """The refusal for a name this customer's ERP does not declare (register_fields.py), or
    None. Uncatalogued: the nearest declared names and how many there are, never the whole list
    (IVVc declares over 400). Catalogued: the catalogued fields this ERP does declare."""
    have = register_fields.names(declared)
    missing = [n for n in dict.fromkeys(asked) if n and n not in have]
    if not missing:
        return None
    answer = {"error": "unknown_field", "register": register, "unknown": missing}
    if entry is None:
        close = register_fields.closest(missing, declared, register=register)
        answer.update(did_you_mean=close, declared_fields=len(have), why=(
            "%s has no field %s on this ERP: its own Export/Import Format listing declares %d "
            "fields for %s, none by that name. The ERP drops an unknown name from `fields` without "
            "saying so and ignores a filter on one, returning everything, so the register was not "
            "read.%s" % (register, ", ".join(missing), len(have), register,
                         " did_you_mean lists the nearest names it does declare." if close else "")))
        return answer
    usable = sorted(set(known or ()) & have)
    answer.update(fields=_clear(usable, register),
                  did_you_mean=register_fields.closest(missing, {"header": usable},
                                                       register=register), why=(
                      "%s is in this connector's catalogue of %s, but this ERP's own Export/Import "
                      "Format listing does not declare it (another Books version): the ERP would "
                      "drop it from `fields` without a word and ignore a filter on it, so the "
                      "register was not read." % (", ".join(missing), register)))
    return answer


def _line_fields_note(register, entry, fields, *, action="read", omitted=False):
    names = fields[0] if len(fields) == 1 else ", ".join(fields[:-1]) + " and " + fields[-1]
    what = "is a line field" if len(fields) == 1 else "are line fields"
    lines = _clear([*(entry.get("line_fields") or {}), *(entry.get("item_lines") or {})], register)
    if lines:
        noun = "invoice line" if register == "IVVc" else "line"
        field = "field" if len(fields) == 1 else "fields"
        text = (f"find_records does not {action} the {noun} {field} {names}. "
                f"Line fields it reads on {register}: {', '.join(lines)}. ")
        if register == "IVVc":
            return text + "For sales and gross profit by item, use find_report."
    else:
        text = f"{names} {what} of {register}. "
        if omitted:
            text += f"find_records reads only the header of {register}, so these columns are not in this answer. "
        else:
            headers = _clear(entry["fields"], register)
            text += (f"find_records filters, totals and groups {register} by its header fields only: "
                     f"{', '.join(headers)}. ")
    return text + "For the lines, run a report (find_report) or open one document with show_documents."


def _left_out(rows: list, what: str, serial: str = "SerNr") -> tuple:
    """How many records `rows` are — a record read by line is several rows — and which, when
    few: "1 unconfirmed (702)", "7 unconfirmed"."""
    numbers = list(dict.fromkeys(str(r.get(serial) or "") for r in rows))
    count = len(numbers) if all(numbers) else len(rows)
    named = " (%s)" % ", ".join(numbers) if all(numbers) and count <= NAMED_UP_TO else ""
    return count, "%d %s%s" % (count, what, named)


def _amount_text(value, original):
    """Keep Books' decimal places when signing or converting an amount."""
    places = max(2, len(str(original).partition(".")[2]))
    return f"{value:.{places}f}"


def apply_count_rule(rows: list, rule: dict, callers: dict, *, line_sums=(), selected=None) -> tuple:
    """Return counted rows, the rule note, the reason if all were excluded and counts for Excel.

    `rule` comes from the register's YAML (`count_rule`). A field the caller filters on
    themselves (a `where`, or the key of a span) is left alone, so "which invoices are not
    confirmed" still has an answer. Stored-positive amounts are turned negative here, rows and
    totals alike, so a total over the result is a total the reader can use.
    """
    keep = {f: set(v) for f, v in (rule.get("keep") or {}).items() if f not in callers}
    drop = {f: set(v) for f, v in (rule.get("drop") or {}).items() if f not in callers}
    negative = {f: set(v) for f, v in (rule.get("negative_when") or {}).items()}
    left_out = {"unconfirmed": [], "invalidated": [], "of another kind": []}
    kept = []
    for row in rows:
        if any(str(row.get(f) or "") in values for f, values in drop.items()):
            left_out["invalidated"].append(row)
            continue
        missing = [f for f, values in keep.items() if str(row.get(f) or "") not in values]
        if missing:
            left_out["unconfirmed" if CONFIRMED_BY & set(missing) else "of another kind"] \
                .append(row)
            continue
        if any(str(row.get(f) or "") in values for f, values in negative.items()):
            row = dict(row)
            for field in rule.get("negative_fields") or []:
                number = reports._as_number(row.get(field))
                if number:
                    row[field] = _amount_text(-number, row[field])
            for field in line_sums:
                number = reports._as_number(row.get(field))
                if number:
                    row[field] = format(Decimal(str(-number)), "f")
        kept.append(row)
    # The catalogue describes the whole rule. Once a filter replaces part of it,
    # describe only the remaining conditions and the actual choice.
    if callers:
        chosen = ", ".join(f"{f}={v}" for f, values in callers.items() for v in values)
        said = [f"Your filters selected {chosen}."]
        for field, values in keep.items():
            if field in CONFIRMED_BY:
                said.append(f"Only confirmed records count ({field}=1).")
            else:
                said.append(f"Kept {field} values {', '.join(sorted(values))}.")
        for field, values in drop.items():
            said.append(f"Excluded invalidated records ({field}={', '.join(sorted(values))}).")
        if negative:
            said.append("Credit notes are subtracted.")
    else:
        said = [str(rule.get("says") or "").strip()]
    if selected:
        left_out = {what: list(filter(selected, gone)) for what, gone in left_out.items()}
    excluded = {what: _left_out(gone_rows, what, rule.get("serial") or "SerNr")
                for what, gone_rows in left_out.items() if gone_rows}
    gone = ", ".join(text for _, text in excluded.values())
    if gone:
        said.append("Left out: %s." % gone)
    reason = next(iter(excluded), None) if not kept else None
    counts = {"confirmed": bool(CONFIRMED_BY.intersection(keep)), "invoice_types": "InvType" in keep,
              "credit_notes": bool(negative),
              "left_out": {what: count for what, (count, _) in excluded.items()}}
    return kept, " ".join(s for s in said if s), reason, counts


# -- a settings block: the payment modes and their balances (Kaupo, 2026-10-01, Q4) ----------

_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _balance_date(span: str):
    """The date the balances are taken at: the END of `range` ("2026-09-30", ":2026-09-30" or
    "2026-09-01:2026-09-30"), today when there is none. None when it is not a date."""
    import datetime
    end = str(span or "").split(":")[-1].strip()
    if not end:
        return datetime.date.today().isoformat()
    return end if _DATE.match(end) else None


def _balance_report(report_id: str, session=None, hr_gate=None) -> dict:
    """The catalogue entry of the report a block's balances come from, or the refusal: the same
    gate as run_report (with the session: what this sign-in may run), because a fetched
    catalogue decides what the entry says."""
    doc = remote_catalog.report(report_id)
    if doc is None:
        return {"error": "unknown_report", "id": report_id,
                "why": "the catalogue has no %s, so the balances cannot be read." % report_id}
    return (hr_gate and hr_gate(doc=doc)) or reports.gate(doc, session) or doc


def _balance_source(balances: dict, session, hr_gate=None) -> tuple:
    """(entry or refusal, report id, extra spec, the report that was refused or None).

    The entry may name a second report (`fallback`: report + spec) for a sign-in the first does
    not run on: over MyStandard the Trial Balance restarts Books before 1381, and the Balance Sheet with
    every account listed gives the same balances (pkorea 1377, 2026-11-28). The second report
    passes the same gate; with none that may run, the first refusal stands."""
    first = _balance_report(balances["report"], session, hr_gate)
    second = balances.get("fallback")
    second = second if isinstance(second, dict) else {}
    if "error" not in first or not second.get("report"):
        return first, balances["report"], {}, None
    other = _balance_report(second["report"], session, hr_gate)
    if "error" in other:
        return first, balances["report"], {}, None
    return other, second["report"], dict(second.get("spec") or {}), balances["report"]


def read_block(session, register: str, entry: dict, span: str = "",
               timeout: Optional[float] = None, *, hr_gate=None, remaining=None) -> dict:
    """A settings block read three fields wide, with each row's account balance attached.

    PMBlock: the payment modes. Kaupo, 2026-10-01: "money in the bank" is every payment-mode
    account with its balance, and one total. The balance is the last column of the Trial
    Balance at the date and the account its first — by POSITION, because the column labels
    follow the API user's language. Accounts are counted once, however many modes share one.
    """
    stopped = control.register_refusal(register)
    if stopped:
        return stopped
    date = _balance_date(span)
    if date is None:
        return {"error": "bad_date", "register": register,
                "why": ("`range` on %s is the date the balances are taken at, written "
                        "YYYY-MM-DD (e.g. \":2026-09-30\"), not %r. Leave it out for today."
                        % (register, span))}
    wanted = list(entry.get("default_fields") or [])
    response = session.rest_get("/%s" % register, timeout=timeout or TIMEOUT,
                                fields=",".join(wanted))
    if getattr(response, "status", 200) >= 400:
        return {"error": "erp_refused", "status": response.status,
                "why": NO_REGISTER_RIGHT if response.status in (401, 403)
                else "the ERP answered %s for the %s setting." % (response.status, register)}
    modes = [{f: row[f] for f in wanted if row.get(f)}
             for row in list_lines(response.body, register) if row.get("Code")]
    modes, _hidden = privacy.strip_secret_fields(modes, register=register)
    answer = {"register": register, "date": date, "modes": modes, "notes": []}
    balances = entry.get("balances") or {}
    if not balances.get("report"):
        return answer

    accounts: dict = {}
    for mode in modes:
        if mode.get("AccNr"):
            accounts.setdefault(mode["AccNr"], []).append(mode)
    doc, source, extra, instead_of = _balance_source(balances, session, hr_gate)
    if remaining:
        timeout = min(timeout or TIMEOUT, remaining())
        if timeout <= 0:
            raise TimeoutError
    got = doc if "error" in doc else reports.run(
        doc, session, dict(extra, sStartDate=date, sEndDate=date), raw=True,
        timeout=timeout or 60.0)
    if "error" in got:
        answer.update(error=got["error"], why=got.get("why"))
        return answer
    found = {}
    for record in got["records"]:
        cells = list(record.values())
        if len(cells) >= 2:
            found[str(cells[0]).strip()] = reports._as_number(cells[-1])
    lines = [{"account": account, "payment_modes": [m["Code"] for m in group],
              "names": list(dict.fromkeys(m.get("Comment") or m["Code"] for m in group)),
              "balance": found.get(account)}
             for account, group in accounts.items()]
    known = [line["balance"] for line in lines if line["balance"] is not None]
    unknown = [line["account"] for line in lines if line["balance"] is None]
    answer.pop("modes")                     # every mode is named in `accounts`
    answer.update(accounts=lines,
                  total=reports._total(lines, "balance") if known or not unknown else None,
                  seconds=round((getattr(response, "seconds", 0) or 0) + (got["seconds"] or 0),
                                2))
    answer["notes"].append("Each payment-mode account appears once. Balances are from %s at %s."
                           % (source, date))
    if instead_of:
        answer["notes"].append("%s does not run with this sign-in, so the balances were read from "
                               "%s. An account that is not on the company's balance sheet has no "
                               "balance here." % (instead_of, source))
    if unknown and known:
        answer["notes"].append("The total covers %d of %d accounts. It excludes %s because their "
                               "balances were unavailable."
                               % (len(known), len(lines), ", ".join(unknown)))
    elif unknown:
        answer["notes"].append("No total is available. %s gave no balance for %s."
                               % ("The Trial Balance" if not instead_of else source,
                                  ", ".join(unknown)))
    answer["notes"].extend(entry.get("always_say") or [])
    return answer


# -- an invoice in another currency (Kaupo, 2026-10-01, Q2) ----------------------------------

SERIALS = 20            # invoice numbers named in a currency split; the count covers them all
OPEN_INVOICE_CURRENCY = {"ARVc": "ARCurncyCode", "APVc": "CurncyCode",
                         "ARPayVc": "CurncyCode", "ExcAEVc": "ERCurncyCode"}


_TO_INVOICE_INPUTS = ("Shipd2", "Invd", "Quant", "Sum")


def _to_invoice(row: dict, calculated: set) -> None:
    shipped, invoiced, quantity, amount = (
        Decimal(str(reports._as_number(row.get(f)) or 0)) for f in _TO_INVOICE_INPUTS)
    due = max(Decimal(0), shipped - invoiced) if quantity >= 0 else Decimal(0)
    if "ToInvoice" in calculated:
        row["ToInvoice"] = format(due.normalize(), "f")
    if "ToInvoiceSum" in calculated:
        value = amount * due / quantity if quantity > 0 and due else Decimal(0)
        row["ToInvoiceSum"] = str(value.quantize(Decimal("0.01"), ROUND_HALF_UP))


def _inclusive(row):
    return row.get("InclVAT") in ("1", "2") and bool(row.get("Sum1"))


def _net_sum1(row):
    if not _inclusive(row):
        return row
    try:
        # Use the stored precision so 124.00 less 24.00 groups with 100.00.
        amount = Decimal(row["Sum1"]) - Decimal(row.get("Sum3") or 0)
    except InvalidOperation:
        return row
    return dict(row, Sum1=format(amount, "f"))


def _currency_fields(rule: dict) -> set:
    return {rule.get("amount"), rule.get("base"), rule.get("serial"), rule.get("field")} - {None}


def _other_currency(row: dict, rule: dict) -> bool:
    """True when the record's base-currency total is not its own total, past rounding."""
    amount = reports._as_number(row.get(rule["amount"]))
    base = reports._as_number(row.get(rule["base"]))
    if rule["base"] == "BookRVal":
        # Books supplies the booked balance even for a rate close to one. It omits zeros.
        return (amount or 0) != (base or 0)
    if base is None:
        return False            # blank only on zero-value drafts (3 of 3,803 on :4455)
    if amount is None:
        # A blank own total gives no rate: two demo orders carry BaseSum4 with Sum4 blank, and
        # converting at rate 0 zeroed their Sum1 (order-register review N3). Left as they are.
        return False
    if not amount:
        return bool(base)
    return abs(base / amount - 1) > float(rule.get("tolerance", 0.001))


def _in_base_currency(row: dict, rule: dict) -> dict:
    """The record with its amounts in the base currency: `amount` becomes `base`, every other
    converted field scales by the record's own rate, base / amount."""
    amount = reports._as_number(row.get(rule["amount"]))
    base = reports._as_number(row.get(rule["base"])) or 0.0
    if rule["base"] == "BookRVal":
        return {**row, rule["amount"]: row.get(rule["base"]) or "0"}
    ratio = base / amount if amount else 0.0
    out = dict(row)
    for field in rule.get("converts") or []:
        number = reports._as_number(row.get(field))
        if number is not None:
            out[field] = (_amount_text(base, row.get(rule["base"])) if field == rule["amount"]
                          else _amount_text(number * ratio, row[field]))
    return out


def _per_currency(matched: list, field: str, sums: Optional[list], group_by: str | tuple[str, str] | None,
                  max_rows: int, say: str = "") -> Optional[dict]:
    """For a register whose records NAME their currency and carry no base-currency amount
    (Payments: B1BankVal is blank on every demo line). There is no rate to convert at, so the
    amounts are never added across currencies: totals and groups are given per currency."""
    by: dict = {}
    for row in matched:
        by.setdefault(row.get(field) or "", []).append(row)
    if len(by) <= 1:
        return None
    # Books omits blank cells. Check names against the whole read even if a currency has no values.
    source_columns = reports._columns(matched) if isinstance(group_by, tuple) else None
    totals = {code or "(blank)": reports.postprocess(part, None, None, sums, None, 1,
                                                    source_columns=source_columns)["totals"]
              for code, part in by.items()}
    groups = []
    if group_by:
        for code, part in by.items():
            shaped = reports.postprocess(part, None, None, sums, group_by, max_rows,
                                         source_columns=source_columns)
            for group in shaped["groups"]:
                groups.append(dict(group, currency=code or "(blank)"))
    note = ("These rows are in %d currencies (%s), and amounts in different currencies are never "
            "added together: totals_by_currency has one total per currency, and each group is "
            "one %s in one currency. Say each currency's figure separately.%s"
            % (len(by), ", ".join(sorted(code or "(blank)" for code in by)),
               " and ".join(group_by) if isinstance(group_by, tuple) else group_by or "group",
               # The register's own word on what "(blank)" is (order-register review N4).
               (" " + " ".join(str(say).split())) if say else ""))
    return {"totals": {}, "groups": groups, "totals_by_currency": totals,
            "currency_split": {code or "(blank)": {"rows": len(part)} for code, part in by.items()},
            "note": note}


def apply_currency_rule(rows: list, rule: dict, where: Optional[dict], sums: Optional[list],
                        group_by: str | tuple[str, str] | None, max_rows: int, *,
                        whole_record_split: bool = False, own_currency_groups: bool = False) -> Optional[dict]:
    """Totals and groups in ONE currency when some records are in another; None when none are.

    `rule` comes from the register's YAML (`currency_rule`). A sum over invoices in EUR, GBP
    and USD is no number at all, and nothing in it shows that it is mixed - so the records in
    another currency are converted at their own rate for the totals and groups, and the split
    says how much of the answer that was. The rows themselves are not touched.
    """
    matched = reports.postprocess(rows, None, where, None, None, len(rows) or 1)["rows"]
    if rule.get("field"):
        return _per_currency(matched, rule["field"], sums, group_by, max_rows, rule.get("say"))
    serial = rule.get("serial")
    if whole_record_split and (not serial or any(not r.get(serial) for r in matched)):
        return None  # The repeated header amounts cannot be identified safely.
    other = [r for r in matched if _other_currency(r, rule)]
    if not other:
        return None
    home = [r for r in matched if not _other_currency(r, rule)]
    converted = [_in_base_currency(r, rule) for r in other]
    group_rows = home + converted
    if isinstance(group_by, tuple):
        # Use the converted keys and keep the original row order for name ties.
        by_row = dict(zip(map(id, other), converted))
        group_rows = [by_row.get(id(row), row) for row in matched]
    whole = reports.postprocess(group_rows, None, None, sums, group_by, max_rows)
    present = [f for f in rule.get("converts") or [] if any(f in r for r in matched)]
    noun = rule.get("noun") or "invoices"
    if whole_record_split:
        # Keep line totals and groups above. The split's amounts belong to whole records.
        converted_by_serial = {r[serial]: amount for r, amount in zip(other, converted)}
        home = list({r[serial]: r for r in home if r[serial] not in converted_by_serial}.values())
        other = list({r[serial]: r for r in other}.values())
        converted = list(converted_by_serial.values())
    # Records, not lines: a by-line read carries each record once per line (review S7).
    count = (lambda rs: len({r.get(serial) for r in rs})) if serial and serial != "CUPNr" and all(
        r.get(serial) for r in matched) else len
    markers = ("0", "-1") if serial == "CUPNr" else ()
    split = {           # keyed by the register's own noun and counted in records, like the note
        "base_currency": {noun: count(home),
                          "totals": {f: reports._total(home, f) for f in present}},
        "other_currencies": {noun: count(other),
                             "serials": list(dict.fromkeys(
                                 r[serial] for r in other if r.get(serial) and r[serial] not in markers))[:SERIALS],
                             "totals_in_base_currency": {f: reports._total(converted, f)
                                                         for f in present}},
    }
    note = ("%d of %d %s are in another currency than the base one (their %s differs "
            "from %s). Every total%s here is in the base currency: those %s were "
            "converted at their own rate, %s to %s and the other amounts in proportion. The rows "
            "show each one in its own currency, and currency_split shows the two parts.%s"
            % (count(other), count(matched), noun, rule["base"], rule["amount"],
               "" if own_currency_groups else " and group", noun,
               rule["amount"],
               rule["base"], (" " + " ".join(str(rule["say"]).split())) if rule.get("say") else ""))
    if serial in ("CUPNr", "ExpenceNr"):
        note = (f"Balances that differ after conversion to the base currency: {count(other)} of {count(matched)}. "
                "The rows show the original balances. Totals use the base currency.")
    if whole_record_split:
        note = ("Of the %d %s with matching lines, %d are in another currency. "
                "The currency_split totals cover the whole %s, once each, in the base currency."
                % (count(matched), noun, count(other), noun))
    return {"totals": whole["totals"], "groups": whole["groups"], "currency_split": split,
            "note": note, **({"group_rows": group_rows} if isinstance(group_by, tuple) else {})}


def _one_currency_note(rows: list, rule: dict) -> str:
    """The rule checked every record and none is in another currency: say so, or the AI
    hedges ("I did not check the rest": live claude.ai test 2026-12-02, 193 open orders)."""
    serial = rule.get("serial")
    if serial in ("CUPNr", "ExpenceNr"):
        return "The balances match their amounts in the base currency. No conversion was needed."
    keyed = bool(serial) and all(r.get(serial) for r in rows)
    count = len({r.get(serial) for r in rows}) if keyed else len(rows)
    return ("All %d %s are in the base currency (%s equals %s on each), so the totals need no "
            "conversion." % (count, rule.get("noun") or "invoices", rule["base"], rule["amount"]))


def rule_of(entry: Optional[dict]) -> Optional[dict]:
    """The register's count rule, if its file declares one."""
    return (entry or {}).get("count_rule")


def _exact_value(span: str) -> str:
    """The value of a one-value span ("X" or "X:X"), or "" for a real span."""
    span = str(span or "").strip()
    if not span:
        return ""
    if ":" not in span:
        return span
    low, _, high = span.partition(":")
    return low.strip() if low.strip() and low.strip() == high.strip() else ""


def load(register: str, root: Optional[Path] = None) -> Optional[dict]:
    """The catalogue entry for a register, or None when nobody has written one. From the fetched
    catalogue (remote_catalog); `root` reads `<root>/<register>.yaml` instead (tests)."""
    if not _IDENTIFIER.fullmatch(str(register or "")):
        return None
    if root is None:
        return remote_catalog.register(register)
    key = (str(root), register)
    if key not in _cache:
        path = Path(root) / ("%s.yaml" % register)
        _cache[key] = yaml.safe_load(path.read_text(encoding="utf-8")) if path.exists() else None
    return _cache[key]


# Open invoices sorted by due date: a span with a START (a model's guessed "from" date) leaves out
# everything due before it. One extra INDEXED read (`range=:<start-1>`, about 0.3 s; never a
# filter, which reads every record) counts what lies before, so the answer says so (bench e01).
EARLIER_NOTE_REGISTERS = {"ARVc", "APVc"}
EARLIER_TIMEOUT = 10.0
_ISO_DATE = re.compile(r"^\d{4}-\d\d-\d\d$")


def _count_by_key(session, register: str, sort: str, cap: int, timeout) -> Optional[tuple]:
    """(records in the register up to cap + 1, seconds), read by the key field alone, or None when
    Books did not answer that question."""
    try:
        response = _whole(session.rest_get("/%s" % register, timeout=timeout or TIMEOUT, sort=sort,
                                           fields=sort, limit=cap + 1))
    except (OSError, HTTPException):
        return None                             # cut short or too slow: the full read decides
    if getattr(response, "status", 200) >= 400:
        return None
    echo = data_attrs(response.body)
    if echo.get("range") or echo.get("sort") != sort:
        return None
    return len(list(_elements(response.body, register))), getattr(response, "seconds", None) or 0


def _earlier_count(session, register: str, sort: str, span: str,
                   timeout: Optional[float] = None, filtered: bool = False, *,
                   cap: Optional[int] = None) -> Optional[dict]:
    """How many open invoices fall due before the span's start, or None: not applicable, or the
    extra read did not answer. It never raises: the main answer stands without it.

    Task 22 gate (Sol SHOULD): a filtered question (match, where) gets no count, because this
    read is register-wide; the count stands only when Books echoes the range and sort sent; an
    invoice with no due date (it sorts first, so the open start holds it) is counted apart."""
    if (register not in EARLIER_NOTE_REGISTERS or sort != "DueDate" or ":" not in span
            or filtered):
        return None
    start = span.partition(":")[0].strip()
    if not _ISO_DATE.match(start):
        return None                         # an open start (nothing before it) or not a date
    cap = config.read_cap(READ_CAP) if cap is None else cap
    try:
        before = (datetime.date.fromisoformat(start) - datetime.timedelta(days=1)).isoformat()
        asked = ":" + before
        response = session.rest_get("/%s" % register,
                                    timeout=min(timeout or EARLIER_TIMEOUT, EARLIER_TIMEOUT),
                                    sort="DueDate", range=asked, fields="SerNr,DueDate",
                                    limit=cap + 1)
        if getattr(response, "status", 200) >= 400:         # the status before the body
            return None
        echo = data_attrs(response.body)
        if (not echo.get("range") or not _same_span(asked, echo["range"])
                or echo.get("sort") != "DueDate"):
            # No echo or another span or key: not our count. Books 1370 echoes the sort on
            # ARVc and APVc (pkorea 2026-11-18), so a missing one is no count either.
            return None
        found = list_records(response.body, register)
    except CompanyAccessError:
        raise
    except Exception:                       # noqa: BLE001 - a timeout or a parse: say nothing
        return None
    if len(found) > cap:
        return None
    undated = sum(1 for r in found if not str(r.get("DueDate") or "").strip())
    count = len(found) - undated
    if not count and not undated:
        return None
    note = "%d more open invoices fall due before %s" % (count, start)
    if undated:
        note += ", and %d have no due date" % undated
    out = {"count": count, "before": start, "note": note}
    if undated:
        out["undated"] = undated
    return out


def _name_groups(groups: list, rows: list, group_by: str, field: str,
                 currency_field: Optional[str], *, key_field="key", name_field="name") -> None:
    counts = defaultdict(Counter)
    for row in rows:
        if name := row.get(field):
            currency = (row.get(currency_field) or "(blank)") if currency_field else None
            key = (row.get(group_by) or "", currency)
            counts[key][name] += 1
    for group in groups:
        names = counts.get((group[key_field], group.get("currency")))
        if names:
            group[name_field] = names.most_common(1)[0][0]


class _PageReads:
    """Share one deadline across register reads, including an optional earlier-invoice count."""

    def __init__(self, session, started: float, *, seconds=None):
        self.session = session
        hosted = config.mode() == "hosted"
        self.seconds = seconds if seconds is not None else (HOSTED_PAGE_BUDGET if hosted else PAGE_BUDGET)
        self.deadline = started + self.seconds
        # A caller's remaining server turn can shorten this deadline.
        self.call_left = desktop_read_remaining.get()
        self.margin = 0 if hosted else PLUGIN_ANSWER_SECONDS

    def remaining(self) -> float:
        left = self.deadline - _now()
        if self.call_left:
            left = min(left, self.call_left() - self.margin)
        return left

    def rest_get(self, path: str, *, timeout: float, **params):
        left = self.remaining()
        if left <= 0:
            raise TimeoutError("The register read budget expired.")
        # The transport rechecks this before dispatch, including on login and retries.
        token = desktop_read_remaining.set(self.remaining)
        try:
            reply = self.session.rest_get(path, timeout=min(timeout, left), **params)
        finally:
            desktop_read_remaining.reset(token)
        return _whole(reply)


class _NamePages:
    """The session, with the pages of codes and names it read in the last ten minutes. Books' own pages go
    through the same checks and filters as new ones, so a kept list cannot answer differently."""
    AGED = "The names and count come from a list that was read "

    def __init__(self, session, register, cap):
        self.session, self.register, self.cap, self.oldest = session, register, cap, None

    def rest_get(self, path, **params):
        kept, span = self.session.kept_names, params.get("range", "")
        if page := kept.get(self.register, span):
            self.oldest = min(page[0], self.oldest or page[0])
            return Response(200, page[1], 0.0)
        reply = _whole(self.session.rest_get(path, **params))
        echo = data_attrs(reply.body)
        if (reply.status == 200 and echo.get("sort") == params["sort"] and _same_span(span, echo.get("range", ""))
                # A register of one page is read new each time: under a second, and never out of date.
                and (kept.has(self.register) or len(list(_elements(reply.body, self.register))) > self.cap)):
            kept.put(self.register, span, reply.body)
        return reply

    def note(self):
        minutes = int((_now() - self.oldest) // 60) + 1
        return (f"{self.AGED}less than {minutes} minute{'s' if minutes > 1 else ''} ago. A record added or renamed "
                "since then can be missing here: read it by its code.")


def _whole(reply):
    """Without a length on the reply, a connection closed early looks like a short, complete list."""
    body = reply.body.strip() if isinstance(reply.body, bytes) else b""
    root = _ROOT_DATA.match(body) if getattr(reply, "status", 200) == 200 else None
    if root and not root[1].endswith(b"/>") and not body.endswith(b"</data>"):
        raise IncompleteRead(b"")
    return reply


def _record_ids(body, register: str) -> list:
    """Each record's own address (`url='/api/1/IVVc/1001'`), in the order `_elements` reads
    them. A missing address cannot identify a record across two overlapping reads."""
    text = body.decode("utf-8", "replace") if isinstance(body, (bytes, bytearray)) else str(body)
    found = re.finditer(r"<%s\b([^>]*)>(.*?)</%s>" % (re.escape(register), re.escape(register)),
                        text, flags=re.S)
    return [url.group(1) if (url := re.search(r"\burl=['\"]([^'\"]*)['\"]", m.group(1)))
            else None for m in found]


def _span_end(span: str) -> str:
    """The upper end of a span: "" for an open end or no span at all."""
    low, sep, high = str(span or "").partition(":")
    return high.strip() if sep else low.strip()


def _after_key_range(register: str, sort: str, value: str, end: str) -> Optional[str]:
    """Dates have a known successor. Books' text collation does not."""
    if not sort.casefold().endswith("date") or not _ISO_DATE.fullmatch(value):
        return None
    try:
        following = (datetime.date.fromisoformat(value) + datetime.timedelta(days=1)).isoformat()
    except (ValueError, OverflowError):
        return None
    span = f"{following}:{end}"
    if (end and following > end) or guessed_start(sort, span, register):
        return None
    return span


def _read_on(reader, register: str, params: dict, first, sort: str, span: str, cap: int,
             timeout: Optional[float], by_line: bool, header_only, stop_before=None, *,
             max_records=None, max_lines=None) -> dict:
    """Read past `cap` from the last key each read reached (ESTSTD-2042).

    Each further read asks `range=<last key>:<end of the span>`. The range includes the last
    key, so the records already read at the edge are dropped by their own address. A key value
    that holds more records than one read cannot be passed; the reading stops there, as it does
    when the time is up or the ERP answers another question than the one asked. A filtered list
    can stop at its first unseen match. Only complete keys before the stop count.
    A max_lines refusal skips expansion of the offending page. Discard the whole result.
    """
    def parts(body, previous=()):
        nonlocal max_lines, stop, why
        texts = card_notes.fields_for(register)
        heads = list_records(body, register, text_fields=texts)
        keys = [str(h.get(sort, "")) for h in heads]
        ids = _record_ids(body, register)
        if max_lines is not None:
            # Count before expanding the page. A record without lines yields a header alone.
            for key, rid, fragment in zip(keys, ids, _elements(body, register)):
                if rid not in previous:
                    max_lines -= fragment.count("</row>")
                    if max_lines < 0:
                        stop, why = key, "lines"
                        return keys, ids, []
        recs = list(iter_record_lines(body, register, header_only=header_only, text_fields=texts)) if by_line \
            else heads
        return keys, ids, recs

    end, reads, stop, why = _span_end(span), 1, None, None
    keys, ids, recs = parts(first.body)
    seen, page, last_seconds = set(ids), keys, getattr(first, "seconds", 0.0) or 0.0
    checked = 0
    while not why and len(page) > cap:
        if max_records is not None and len(keys) > max_records:
            stop, why = keys[max_records], "limit"
            break
        last = page[-1]
        if all(k == last for k in page):
            stop, why = last, "key"
            break
        if not all(ids):
            stop, why = last, "address"
            break
        if stop_before:
            # Count only fresh rows, including the lookahead record. As for totals,
            # leave the entire first uncovered key for the inclusive continuation.
            boundary = stop_before(recs[checked:])
            checked = len(recs)
            if boundary is not None and boundary in keys:
                stop, why = boundary, "page"
                break
        left = reader.remaining()
        if left <= 0 or last_seconds > left:
            stop, why = last, "time"
            break
        asked = "%s:%s" % (last, end)
        try:
            reply = reader.rest_get("/%s" % register, timeout=timeout or TIMEOUT,
                                    **dict(params, range=asked))
        except MyStandardUnavailable:
            stop, why = last, "mystandard"
            break
        except (OSError, HTTPException) as exc:
            stop = last
            cause = getattr(exc, "reason", exc)
            why = "timeout" if isinstance(cause, TimeoutError) else "connection"
            break
        reads += 1
        echo = data_attrs(reply.body) if getattr(reply, "status", 200) < 400 else {}
        if (getattr(reply, "status", 200) >= 400 or echo.get("sort", sort) != sort
                or not echo.get("range") or not _same_span(asked, echo["range"])):
            stop, why = last, "echo"
            break
        last_seconds = getattr(reply, "seconds", 0.0) or 0.0
        boundary = {rid for key, rid in zip(page, ids) if key == last}
        page, ids, more = parts(reply.body, seen)
        if not all(ids):
            stop, why = last, "address"
            break
        if boundary.isdisjoint(rid for key, rid in zip(page, ids) if key == last):
            stop, why = last, "overlap"
            break
        fresh = [i for i, rid in enumerate(ids) if rid not in seen]
        if not fresh and len(page) > cap:
            stop, why = last, "key"
            break
        seen.update(ids)
        keys += [page[i] for i in fresh]
        if why:
            break
        recs += [more[i] for i in fresh]
    # Keep the lookahead through private-key masking, just like a single capped read.
    kept = keys.index(stop) if stop is not None and stop in keys else len(keys)
    result = {"records": recs, "kept": kept, "reads": reads, "why": why, "stopped_at": stop}
    if why == "key":
        if after := _after_key_range(register, sort, stop, end):
            result["after_key_range"] = after
    elif stop is not None and why != "address":
        _resume_at(result, register, sort, stop, end)
    return result


def _resume_at(paged: dict, register: str, sort: str, stop: str, end: str) -> None:
    paged.pop("continue_range", None)
    resume = f"{stop}:{end}"
    if not is_catch_all(resume) and not guessed_start(sort, resume, register):
        paged["continue_range"] = resume


def _whole_page(rows: list, sort: str, limit: int) -> tuple:
    """The rows one answer holds, ending before the key of the first row left out, and that key.

    The next read starts at that key. Without this the rows cut by the page or by the answer's
    size would be in no answer at all (Sol, 2026-12-23). One key that fills the page by itself
    cannot be cut: every row comes back, with the key they share."""
    page = reports.fit_budget({"rows": rows[:limit]})["rows"]
    if len(page) == len(rows):
        return rows, None
    key = rows[len(page)].get(sort, "")
    kept = [r for r in page if r.get(sort, "") != key]
    return (kept or rows), key


def _paged_note(paged: dict, register: str, sort: str, cap: int, budget: float, *, kept_names=False) -> str:
    value = paged["stopped_at"]
    if value is None:
        parts = f"Read in {paged['reads']} parts from the last {sort} each part reached."
        return parts if kept_names else parts + " The count and totals cover every matching record."
    cause = {"page": "the requested page is full and at least one more row matches",
             "fill": f"the rows of one {sort} alone do not fit in one answer",
             "key": f"more than {cap:,} {register} records have {sort} {value}",
             "time": f"another read would exceed the available time (up to {budget:g} seconds)",
             "timeout": "the next ERP read timed out",
             "connection": "the connection to Books failed during the next read",
             "mystandard": "MyStandard was unavailable during the next read",
             "address": "Books omitted a record address needed to identify overlapping records",
             "overlap": "the next page did not repeat any record at the inclusive range boundary",
             "echo": "the ERP did not read the next part as it was asked"}[paged["why"]]
    if paged["why"] == "key":
        after = (f"Split the records at {sort} {value} into separate reads with server-side "
                 "match filters on another header field. Use disjoint filters covering every "
                 "record at that value, or ask the person to narrow the question.")
        if "after_key_range" in paged:
            after += f" Read the later dates separately with sort={sort}, range={paged['after_key_range']}."
    elif paged["why"] == "fill":
        after = ("Repeat this same range with a larger max_rows, or with fewer fields if the answer "
                 "is already at its size limit. Nothing after these rows has been shown.")
    elif "continue_range" in paged:
        after = f"Call again with sort={sort}, range={paged['continue_range']} and add the parts."
    else:
        after = ("Recalculate the original range in smaller, disjoint parts. "
                 "Use their totals in place of this partial subtotal.")
    coverage = (f"The count and totals cover only the records before {sort} {value}."
                if paged["kept"] else "No complete part could be totalled.")
    return f"PARTIAL: {cause}. {coverage} Tell the person the answer is partial. {after}"


# Uncatalogued registers measured on Books 8.5.56.1381, 2026-12-23.
_USUAL_KEYS = {
    **dict.fromkeys("INVc ITVc DIVc ObjVc DepVc PLDefVc PDVc PRVc RecVc CCatVc CTypeVc".split(), "Code"),
    **dict.fromkeys("QTVc SHVc COVc IPVc StockMovVc ExpVc ProdVc".split(), "SerNr"),
    "AccVc": "AccNumber", "SVOSerVc": "SerialNr",
}

_BAD_PERIOD = "Group a date field by :month or :year, for example InvDate:month."
_BAD_GROUP = "Group by one or two different fields, for example CustCode,InvDate:month."


def _period_column(rows, field, column, period, listing, on_line):
    """Keep the original date for filters. Validate every filled date before grouping."""
    types = (listing or {}).get("types") or {}
    if on_line:
        types = (listing or {}).get("line_types") or types
    kind = types.get(field)
    if kind and kind != "M4Date":
        return False
    width = 7 if period == "month" else 4
    dated = False
    for row in rows:
        value = row.get(field) or ""
        if value:
            if not _ISO_DATE.fullmatch(value):
                return False
            try:
                datetime.date.fromisoformat(value)
            except ValueError:
                return False
            dated = True
        row[column] = value[:width]
    return dated or kind == "M4Date" or field.casefold().endswith("date")


def _key_kind(listing, sort):
    """The key's type in this Books' field listing. A document number is a number without a listing too."""
    return ((listing or {}).get("types") or {}).get(sort) or ("M4Long" if sort == "SerNr" else None)


def _key_values(condition, kind="M4Code"):
    """The plain values asked for, in the order Books sorts them; none when that order is not known.
    Two spellings of one code are one value: Books' index and `where` read upper and lower case as the same."""
    values = condition if isinstance(condition, (list, tuple)) else [condition]
    if not values or any(not isinstance(v, (str, int, float)) for v in values):
        return []
    keys = list({key.lower(): key for key in (str(v).strip() for v in values)}.values())
    if any(not key or ":" in key or key.startswith(reports._COMPARISONS) for key in keys):
        return []
    in_order = sorted(keys, key=str.lower)
    if not all(re.fullmatch(r"\d{1,18}", key) for key in keys):
        return in_order
    as_numbers = sorted(keys, key=int)
    if kind in ("M4Long", "M4Int"):
        return as_numbers
    return in_order if kind or as_numbers == in_order else []


def _read_keys(reader, register, params, timeout, keys):
    """Return complete replies, empty codes, unread codes and the code that exceeded the limit.
    A substituted key needs the usual read."""
    replies, empty = [], []
    sort = params["sort"]
    for i, key in enumerate(keys):
        try:
            reply = reader.rest_get("/%s" % register, timeout=timeout or TIMEOUT, **dict(params, range=key))
        except (OSError, HTTPException):
            return (replies, empty, keys[i:], None) if i or reader.remaining() <= 0 else None
        echo = data_attrs(reply.body)
        if (getattr(reply, "status", 200) >= 400 or echo.get("sort", sort) != sort
                or not _same_span(key, echo.get("range", ""))):
            return None
        rows = list_records(reply.body, register)
        if (any(str(r.get(sort, "")).lower() != key.lower() for r in rows)
                or privacy.may_hold_a_key_line(rows + list_lines(reply.body, register))):
            return None
        if len(rows) >= params["limit"]:
            return replies, empty, keys[i:], key
        if rows:
            replies.append(reply)
        else:           # the same span echoed and nothing in it: measured on six registers, 2026-12-26
            empty.append(key)
    return replies, empty, [], None


def _joined(replies, sort, like=None):
    """Exact replies as the one list the rest of the read expects. `like`: the reply to copy when none is left."""
    rows = b"".join(r.body.strip()[_ROOT_DATA.match(r.body.strip()).end(1):-len(b"</data>")] for r in replies)
    return replace(like or replies[0], body=b'<data sort="%s">' % sort.encode() + rows + b"</data>",
                   seconds=sum(getattr(r, "seconds", None) or 0 for r in replies))


def _above_scan_limit(session, register, params, cap, timeout):
    """Return the key-only reply if the register is too large to scan."""
    filters = {k: v for k, v in params.items() if k.startswith("filter.")}
    reply = _whole(session.rest_get("/%s" % register, timeout=timeout or TIMEOUT, sort=params["sort"],
                                    fields=params["sort"], limit=cap + 1, **filters))
    return reply if getattr(reply, "status", 200) < 400 and len(list(_elements(reply.body, register))) > cap else None


def _is_one_key(session, register, sort, value, kind, timeout):
    """Whether a code with a comma in it exists. Never asked for a number: Books drops the comma and
    answers 1,19 with invoice 119 (measured 2026-12-26)."""
    if kind in ("M4Long", "M4Int"):
        return False
    reply = session.rest_get("/%s" % register, timeout=timeout or TIMEOUT, sort=sort, range=value, limit=1, fields=sort)
    return (_same_span(value, data_attrs(reply.body).get("range", "")) and
            any(str(r.get(sort, "")).lower() == value.lower() for r in list_records(reply.body, register)))


def _comparison_note(register):
    from . import comparisons, report_search

    offered = []
    ids = [comparisons.ORDERS]
    if register == "ItemStatusVc":
        ids.append(comparisons.STOCK)
    for rid in ids:
        doc = comparisons.ENTRIES.get(rid)
        if not doc or comparisons.refusal(doc, {}, privacy.is_hr):
            continue
        try:
            reports.check_given(doc, report_search.example_spec(doc))
        except reports.SpecError:
            continue
        offered.append(f'{doc["title"]["en"]} with id="{rid}"')
    return "Use run_report for " + " or ".join(offered) + " in one call." if offered else ""


def _field_cases(register, entry, listing, asked):
    """Keep exact names. Correct only unique matches across both sources: other letters, or the name the plan
    tools use for the field (`vat_number` is VATNr)."""
    entry = entry or {}
    pool = register_fields.names(listing or {})
    pool.update(card_notes.fields_for(register))
    for section in ("keys", "fields", "line_fields", "item_lines"):
        pool.update(entry.get(section) or {})
    pool.update(_rule_fields(entry.get("count_rule") or {}))
    pool.update(_currency_fields(entry.get("currency_rule") or {}))
    if register == "ORVc":
        pool.update(register_fields.ORDER_CALCULATED)
    missing = {name for name in asked if name and name not in pool}
    if not missing:
        return {}, None
    folded = defaultdict(list)
    for field in pool:
        folded[field.casefold()].append(field)
    changes = {}
    for name in missing:
        matches = folded[str(name).casefold()] or folded[preview_texts._lookup_field(str(register).casefold(), str(name))]
        if len(matches) > 1:
            return {}, {"error": "unknown_field", "register": register, "unknown": [name],
                        "why": f"More than one field matches {name}. Give the exact field name."}
        if matches:
            changes[name] = matches[0]
    return changes, None


def _read_refusal(register, sort, fields, where=None, match=None, sums=None, group_fields=()):
    if privacy.is_hr(register=register):
        return privacy.hr_refusal(register)
    if privacy.is_blocked(register):
        return privacy.refusal(register)
    stopped = control.register_refusal(register)
    if stopped:
        return stopped
    if str(sort).strip().casefold() == "uuid":
        return {"error": "not_a_key", "why": UUID_SORT_REFUSAL}
    # A secret-named field is neither read nor used to narrow: a `where` or a `sort` on it would
    # recover it by bisection (Kaupo, 2026-10-04: secrets are not report material).
    secret = privacy.secret_fields(list(fields or []) + list(where or {}) + list(match or {}) +
                                   list(sums or []) + list(group_fields), register=register) + \
        privacy.secret_fields([sort], as_sort=True, register=register)
    if secret:
        return {"error": "secret_field", "register": str(register or ""), "fields": secret,
                "why": privacy.SECRET_FIELD_REFUSAL % ", ".join(secret)}


def preview_notes(register, rows):
    """Shorten only the rows shown in chat, after filtering and any workbook export."""
    if register and len(rows) > 1:
        clipped = False
        for field in card_notes.fields_for(register):
            for row in rows:
                if len(row.get(field, "")) > 500:
                    row[field] = row[field][:500]
                    clipped = True
        if clipped:
            return preview_texts.file_note("file.notes_preview", {}, "en")


def find(session, register: str, sort: str, range: str = "", fields: Optional[list] = None,
         match: Optional[dict] = None, where: Optional[dict] = None,
         sums: Optional[list] = None, max_rows: Optional[int] = None,
         root: Optional[Path] = None, timeout: Optional[float] = None,
         group_by: Optional[str] = None, *, _retry=True, full_table=False, _added_currency=None,
         _found=None) -> dict:
    """One register, one key, one span — filtered, totalled, grouped and truncated here.

    `group_by` exists because of the first speed baseline (2026-09-30): "group those by
    customer and show the three largest" took 110 s and 37 turns, the model reading each
    customer's invoices with a call of its own. Grouped, the rows themselves are left out —
    the model asked for the groups, and reading 200 rows it did not ask for is time too.
    """
    # Before argument validation and before any call: a blocked register is refused for the
    # reason it is blocked, not sent back for a missing `sort`. See ebmcp/privacy.py.
    parts = (group_by or "").split(",", 2)
    two = len(parts) == 2
    # Keep a single field's spelling. Both fields in a pair may have surrounding spaces.
    group_parts = [(part.strip() if len(parts) > 1 else part).partition(":") for part in parts]
    if refused := _read_refusal(register, sort, fields, where, match, sums,
                                [name for name, _, _ in group_parts]):
        return refused
    if not _IDENTIFIER.fullmatch(str(register or "")):
        return {"error": "bad_register",
                "why": "%r is not a register name. Give a plain code such as ARVc or APVc."
                       % register}
    if len(parts) > 2 or (two and (group_parts[0] == group_parts[1] or any(
            not _IDENTIFIER.fullmatch(name) for name, _, _ in group_parts))):
        return {"error": "bad_group_by", "why": _BAD_GROUP}
    if any(sep and (period not in ("month", "year") or not _IDENTIFIER.fullmatch(name))
           for name, sep, period in group_parts):
        return {"error": "bad_group_by", "why": _BAD_PERIOD}
    if (load(register, root) or {}).get("kind") == "block":
        # A settings block has one record and no key; its own reader, below.
        answer = read_block(session, register, load(register, root), range, timeout)
        unused = [name for name, value in (("group_by", group_by), ("where", where), ("match", match), ("sum", sums)) if value]
        if unused and "notes" in answer:
            answer["notes"].insert(0, "Not used: %s. This answer always lists every account once with one total. "
                                      "Group or filter these rows yourself." % " and ".join(unused))
        return answer
    sort = str(sort) if str(sort or "").strip() else ""      # a padded name stays refused below
    entry = load(register, root)
    keys = list((entry or {}).get("keys") or {})
    if not sort and not str(range or "").strip():
        # Copilot Studio asks the person for an input its model leaves empty (Kaupo's test,
        # 2026-12-17). Only without a range: a span is read in the key's own type, so a guessed
        # key would answer wrongly at HTTP 200.
        if keys:
            sort = entry.get("route_sort") or keys[0]
        elif entry is None:
            sort = _USUAL_KEYS.get(register, "")
    if not _IDENTIFIER.fullmatch(sort):
        return {"error": "no_sort",
                "why": ("`sort` names the key Excellent Books ranges over; without it a range fails "
                        "and a filter does not answer. Choose the key yourself and call again%s. "
                        "Do not ask the person."
                        % (": one of " + ", ".join(keys) if keys else
                           ", usually Code for a list such as items, SerNr for documents"))}

    if fields is not None and not list(fields):
        fields = None                   # `fields=[]` is no list at all: the defaults, not every field

    # Rebuild defaults and line selection from the caller's fields after a listing change.
    requested = (sort, range, fields, match, where, sums, max_rows, root, timeout,
                 group_by)

    def retry():
        return find(session, register, *requested, _retry=False, full_table=full_table,
                    _added_currency=_added_currency)

    notes = []
    file_notes = []

    def file_note(key, **args):
        if full_table:
            file_notes.append(("file." + key, args))

    # A missing customer listing leaves the read unchecked. Standard names can still fix case.
    started = _now()
    declared = register_fields.declared_for_read(session, register)
    texts = card_notes.fields_for(register)
    if declared is not None and texts:
        # A local copy for this read only. The held listing also authorizes writes.
        declared = dict(declared, header=list(dict.fromkeys([*(declared.get("header") or []), *texts])))
    listing = declared
    if listing is None and register_fields._standard_only(session):
        listing = register_fields.declared(session, register)
    group_fields = [name for name, _, _ in group_parts if name]
    if declared is not None and register_fields.may_be_newer(session, declared, [
            sort, *group_fields, *(fields or []), *(where or {}), *(sums or [])], match or ()):
        declared = None         # read unchecked, as with no listing
    changes, refused = _field_cases(register, entry, listing, [
        sort, *group_fields, *(fields or []), *(where or {}), *(match or {}), *(sums or [])])
    if refused:
        return refused
    if changes:
        def real(name):
            return changes.get(name, name)

        notes.append("Read here: %s." % ", ".join(f"{asked} as {name}" for asked, name in changes.items()))
        sort = real(sort)
        group_parts = [(real(name), sep, period) for name, sep, period in group_parts]
        group_fields = [real(name) for name in group_fields]
        fields = [real(f) for f in fields] if fields else fields
        sums = [real(f) for f in sums] if sums else sums
        for filters in (where, match):
            if filters and len({real(k) for k in filters}) != len(filters):
                return {"error": "invalid_arguments", "why": "Give each filter field only once."}
        where = {real(k): v for k, v in where.items()} if where else where
        match = {real(k): v for k, v in match.items()} if match else match
        if refused := _read_refusal(register, sort, fields, where, match, sums, group_fields):
            return refused
        if two and group_parts[0] == group_parts[1]:
            return {"error": "bad_group_by", "why": _BAD_GROUP}
    # Never ask Books whether a guess matches a password. Both filters see only masked text.
    local_match = {f: v for f, v in (match or {}).items() if f in texts}
    if local_match:
        local_where = where
        match = {f: v for f, v in match.items() if f not in texts}
        where = {**local_match, **(where or {})}
    # Check and fetch the base fields. Only local grouping uses the derived columns.
    group_columns = tuple("".join(part) for part in group_parts)
    group_column = group_columns if two else group_columns[0]
    period = group_parts[0][2]
    group_names = (entry or {}).get("group_names") or {}
    name_fields = [group_names.get(name) for name in group_fields]
    # Legacy line_fields can opt in through defaults. Only the caller can opt in to item_lines.
    line_fields = set((entry or {}).get("line_fields") or {})
    order_fields = register_fields.ORDER_CALCULATED if register == "ORVc" else ()
    required = list(where or {}) + list(sums or []) + group_fields + list(match or {})
    explicit = list(fields or []) + required
    calculated = set(order_fields).intersection(explicit)
    line_fields.update(calculated)
    header_fields = set((entry or {}).get("fields") or {})
    item_lines = set((entry or {}).get("item_lines") or {}) - header_fields
    known = header_fields | line_fields | item_lines
    rule = (entry or {}).get("count_rule")
    count_orders = bool(calculated.intersection(where or {}))
    # `readable` = `known` plus what this Books declares. The catalogue's list says what each
    # column MEANS; this Books' own listing (or, on a MyStandard session, the signed standard
    # one) says what EXISTS, so a header field either has may be READ: named in fields, where
    # and match (Kaupo's test door 2026-12-04: CUVc PLCode was refused while describe_register
    # listed it and plan_record_change accepted it). Totals and groups stay on the catalogue's
    # list: its sign, currency and name rules are what make them right (Sol check of fb753fd2:
    # IVVc Sum2 has no credit-note sign rule, ClientContact names a person). A packed matrix is
    # never added (no server filter on one, release review 10-05, M9).
    readable = known.union(texts)
    if entry is not None:
        types = (listing or {}).get("types") or {}
        readable |= {f for f in (listing or {}).get("header") or []
                     if register_fields.PACKED not in str(types.get(f) or "")}
    # Check only the requested columns here, before adding fields for filters or totals.
    # Leave all other refusals to the original checks below.
    unread_lines = set((listing or {}).get("lines") or []) - readable if entry else set()

    def line_refusal(names):
        lines = [f for f in names if f in unread_lines]
        if lines:
            action = "total" if set(lines).intersection(sums or []) else "read"
            return "Nothing was read. " + _line_fields_note(register, entry, lines, action=action)

    def posting_hint(names=None):
        if register != "TRVc" or names is not None and not {"AccNumber", "DebVal", "CredVal", "Comment"}.intersection(names):
            return ""
        from .ready_lines import posting_call
        call = posting_call(sort, range, where, match=match, group_by=group_by, example=True)
        return " " + call if call else ""

    omitted = {}
    if fields and (entry is not None or declared is not None):
        available = readable
        if declared is not None:
            have = register_fields.names(declared)
            available = (readable & have) | calculated if entry is not None else have
        missing = [f for f in dict.fromkeys(fields) if f not in available]
        needed = {sort, _added_currency, *required}
        if entry:
            needed.update(_rule_fields(rule or {}))
            needed.update(_currency_fields(entry.get("currency_rule") or {}))
        if (missing and needed.isdisjoint(missing)
                and any(f in available and f != _added_currency for f in fields)):
            if _retry and register_fields.refresh(session):
                return retry()
            _retry = False
            fields = [f for f in fields if f in available]
            explicit = fields + required
            unknown = [f for f in missing if f not in unread_lines]
            omitted = {"unknown_fields": missing,
                       "did_you_mean": register_fields.closest(unknown, {"header": available}, register=register)}
            lines = [f for f in missing if f in unread_lines]
            if lines:
                note = _line_fields_note(register, entry, lines, omitted=True)
                notes.append(note)
                readable_lines = _clear([*(entry.get("line_fields") or {}), *(entry.get("item_lines") or {})],
                                        register)
                kind = ("invoice" if register == "IVVc" else "other") if readable_lines else "header"
                file_note("lines_" + kind + ("_one" if len(lines) == 1 else "_many"),
                          register=register, fields=lines, available=", ".join(readable_lines))
            if unknown:
                key = "missing" if len(unknown) == 1 else "missing_many"
                args = dict(register=register, names=", ".join(unknown))
                notes.append(preview_texts.file_note("file." + key, args, "en"))
                file_note(key, **args)
    if calculated:
        if calculated.intersection([*group_fields, *(match or {})]):
            return {"error": "unknown_field", "fields": sorted(header_fields),
                    "why": "Use calculated line fields in fields, where or sum. "
                           "Use a header field for match or group_by."}
        # Check the stored inputs against the listing. Keep the requested names for the answer.
        explicit = [f for f in explicit if f not in calculated] + list(_TO_INVOICE_INPUTS)
    by_item_line = bool(item_lines.intersection([*explicit, sort]))
    if entry is None and declared is not None:
        refused = _not_declared(register, declared, explicit)
        if refused:
            if _retry and register_fields.refresh(session):
                return retry()
            refused["why"] += posting_hint(refused["unknown"])
            return refused
        # A server-side filter on a LINE field was never measured: refused, not guessed at. Nor
        # on a packed matrix, a base64 blob (release review 10-05, M9).
        types = declared.get("types") or {}
        on_lines = [f for f in (match or {}) if f not in set(declared.get("header") or [])
                    or register_fields.PACKED in str(types.get(f) or "")]
        if on_lines:
            return {"error": "cannot_filter", "register": register, "fields": on_lines,
                    "why": ("%s is a line field of %s on this ERP, and a server-side filter on a "
                            "line field was never measured, so it is not sent. Use `where` "
                            "instead: it filters here, after the rows arrive."
                            % (", ".join(on_lines), register)) + posting_hint()}
    if entry is None:
        notes.append(f"{register}: field meanings are not described here; check a doubtful column with the person.")

        if sums or group_by:
            notes.append("This total counts every record read: unconfirmed and cancelled ones too, "
                         "credit notes are not subtracted and currencies are not converted.")

    # A LINE field this Books declares on an uncatalogued register (an activity's Text, 1.0.45)
    # is read one row per line when the caller names it in `fields` or `where`; read header-only
    # it came back as no value at all. Listed and filtered here only: a total or a group over
    # lines would count each record once per line (Kaupo, 2026-12-09: the read door only).
    declared_lines, declared_header = set(), set()
    lines_listing = None
    if entry is None:
        lines_listing = listing
        if lines_listing:
            declared_header = set(lines_listing.get("header") or [])
            types = dict(lines_listing.get("types") or {}, **(lines_listing.get("line_types") or {}))
            declared_lines = {f for f in lines_listing.get("lines") or []
                              if f not in declared_header
                              and register_fields.PACKED not in str(types.get(f) or "")}
    by_declared_line = bool(declared_lines.intersection(list(fields or []) + list(where or {})))
    on_lines = [f for f in dict.fromkeys(list(sums or []) + group_fields) if f in declared_lines]
    if on_lines or (by_declared_line and (sums or group_by)):
        named = sorted(on_lines or declared_lines.intersection(list(fields or []) +
                                                               list(where or {})))
        return {"error": "line_fields_listed_only", "register": register, "fields": named,
                "why": ("%s %s a line field of %s: it is listed one row per line and filtered with "
                        "`where`, never totalled or grouped, because a record with several lines "
                        "would count once per line. Read the lines without sum and group_by, or "
                        "total and group without the line field."
                        % (", ".join(named), "is" if len(named) == 1 else "are", register)) + posting_hint()}
    if entry is None and fields:
        # A `where` names what it filters: fetched with the named fields (a line field among
        # them is then seen on the lines, below, even with no listing).
        fields = list(fields) + [f for f in (where or {}) if f not in fields
                                 and _IDENTIFIER.fullmatch(str(f))]   # a name, never "A,B"
        for name, _, field_period in group_parts:
            if (two or field_period) and name not in fields:
                fields.append(name)

    if match:
        if entry is None and declared is None:
            if _retry and register_fields.refresh(session):
                return retry()
            return {"error": "cannot_filter",
                    "why": ("a server-side filter on %s cannot be checked against anything, and "
                            "the ERP IGNORES a filter naming a field the register does not have "
                            "— it returns every row as though it had filtered, and says nothing. "
                            "Use `where` instead: it filters here, after the rows arrive."
                            % register) + posting_hint(match)}
    if match and entry is not None:
        on_items = [f for f in match if f in item_lines]
        if on_items:
            return {"error": "cannot_filter", "register": register, "fields": on_items,
                    "why": ("Use `where` to filter item lines. The ERP's server-side filters "
                            "are checked for header fields.")}
        unknown = [f for f in match if f not in readable]
        if unknown and _retry and register_fields.refresh(session):
            return retry()
        # A server-side filter on a LINE field was never measured: refused, not guessed at.
        unknown += [f for f in match if f in line_fields and f not in unknown]
        if unknown:
            return {"error": "unknown_field", "fields": sorted(entry["fields"]),
                    "why": line_refusal(unknown) or ("%s has no field %s. A filter on a field a register does not have is "
                            "ignored by the ERP and returns everything, so it is refused here."
                            % (register, ", ".join(sorted(unknown))))}

    # A where, sum or group on a name the catalogued register does not have read the whole
    # register only to fail afterwards — ItemStatusVc `Name` in 9 stored benchmark runs, APVc
    # `CustName` in one. Refused before the read, with where to look instead.
    if entry is not None:
        allowed = known | (_rule_fields(entry["count_rule"]) if entry.get("count_rule") else set()) \
            | (_currency_fields(entry["currency_rule"]) if entry.get("currency_rule") else set())
        asked = list(where or {}) + list(sums or []) + group_fields
        # A where filters rows here, so any readable name; a total or a group: the catalogue's.
        totals = set(sums or []) | set(group_fields)
        missing = [f for f in dict.fromkeys(asked)
                   if f not in allowed and (f in totals or f not in readable)]
        if missing:
            if _retry and not totals.intersection(missing) and register_fields.refresh(session):
                return retry()
            return {"error": "unknown_field", "fields": sorted(entry["fields"]),
                    "why": line_refusal(missing) or _missing_why(register, entry, missing, allowed)}

    # A grouped answer leaves every row out, so only what the groups are built from is fetched
    # (the count rule adds its own below). k08 read a year of IVVc for 4.3-5.4 s with the full
    # default list, 2026-09-30. A name the register does not have keeps the old path, so it is
    # still refused as an unknown column by name. Only for a catalogued register: on any other,
    # a name only the LINES carry, or no field at all, comes back as records with no header
    # field (ORVc, fields=ArtCode,Quant, 2026-10-01), which grouped into one group "" with a
    # total of 0 instead of an error (opus review). The full read's columns refuse the name.
    grouped = list(dict.fromkeys(group_fields + list(sums or []) + list(where or {}))) \
        if group_by else []
    if fields is None and grouped and entry is not None and set(grouped) <= readable:
        fields = grouped
    elif fields is None and entry:
        fields = [f for f in entry.get("default_fields") or [] if f not in item_lines]
        base = (entry.get("currency_rule") or {}).get("base")
        if full_table and base and base not in fields:      # a file's column must add up to its total
            fields.append(base)
        # What the caller filters or totals on is fetched too. Without it a `where` on a
        # catalogued field outside the defaults was refused as an unknown column, a lost turn.
        fields += [f for f in list(where or {}) + list(sums or [])
                   if f in readable and f not in fields]
        if two:
            fields += [f for f in dict.fromkeys(group_fields) if f in readable and f not in fields]
    elif fields and entry:
        # Named fields too: a where, sum or group on a field left out of them is fetched with
        # them, not refused as an unknown column after the read (7 stored benchmark runs).
        fields = list(fields) + [f for f in dict.fromkeys(list(where or {}) + list(sums or []) +
                                                          group_fields)
                                 if f and f in readable and f not in fields]
    if full_table and not group_by and fields and "BookRVal" in fields:
        currency_field = OPEN_INVOICE_CURRENCY.get(register)
        if currency_field in readable and currency_field not in fields:
            fields.append(currency_field)
    if sort in item_lines:
        if sort not in (fields or []):
            fields = [*(fields or []), sort]
        explicit.append(sort)
    if fields and entry:
        unknown = [f for f in fields if f not in readable]
        if unknown:
            if _retry and register_fields.refresh(session):
                return retry()
            return {"error": "unknown_field", "fields": sorted(entry["fields"]),
                    "why": line_refusal(unknown) or ("%s has no field %s. The ERP drops an unknown name from `fields` "
                            "without saying so, which reads afterwards as a field that is empty."
                            % (register, ", ".join(sorted(unknown))))}
        for field in name_fields:
            if field and field not in fields:
                fields.append(field)
    if entry is not None and declared is not None:
        # The catalogue was read on the demo's build; this customer's may lack a field. One the
        # caller named is refused; a default nobody named is left out, and said.
        refused = _not_declared(register, declared, explicit, entry, known)
        if refused:
            if _retry and register_fields.refresh(session):
                return retry()
            return refused
        have = register_fields.names(declared) | calculated
        gone = [f for f in fields or [] if f not in have]
        if gone:
            fields = [f for f in fields if f in have]
            # The group name is a convenience nobody asked for: left out quietly (review M4).
            gone = [f for f in gone if f not in name_fields]
        if gone:
            shown = _clear(gone, register)
            notes.append("Left out of the default fields: %s. This ERP's own Export/Import Format "
                         "listing does not declare %s (another Books version), so the ERP would "
                         "have returned %s empty." % (", ".join(shown) or "%d field(s)" % len(gone),
                                                      "it" if len(gone) == 1 else "them",
                                                      "it" if len(gone) == 1 else "them"))
    if sort in texts or sort in order_fields or (entry and sort not in keys):
        return {"error": "not_a_key", "keys": sorted(keys),
                "why": ("%s is not a key %s is indexed on. Sorting on a field the register "
                        "carries but is not indexed on does not fail — it HANGS; %s did not "
                        "answer in 120 seconds. Use one of the keys listed."
                        % (sort, register, "sort=CustName on ARVc"))}

    span = str(range or "").strip()
    listed = [code for part in span.split(",") if (code := part.strip())]
    # A list of codes. A name can hold a comma, two dates mean a period, and activities need a range.
    if len(listed) > 1 and ":" not in span and sort not in (where or {}) \
            and not sort.casefold().endswith(("date", "name")) and str(register).casefold() not in _NEEDS_RANGE_FOLDED \
            and not privacy.is_secret_field(sort, register=register) \
            and not _is_one_key(session, register, sort, span, _key_kind(listing, sort), timeout):
        result = find(session, register, sort, "", requested[2], requested[3], {**(requested[4] or {}), sort: listed},
                      *requested[5:], _retry=_retry, full_table=full_table, _added_currency=_added_currency)
        if "notes" in result:
            result["notes"].insert(0, f"`range` was read as a list of {len(listed)} values of {sort}.")
        return result
    if is_catch_all(span):
        notes.append("The span %r means the whole register, so it was not sent: the ERP applies "
                     "one in the key's own type and a catch-all loses records silently — 13 of "
                     "2,210 open invoices on a code key, and all 2,210 on a date key. This read "
                     "is unranged." % span)
        span = ""
    elif guessed_start(sort, span, register):
        notes.append("The start %s was dropped: it means \"from the start\", and a start date loses "
                     "the records with no date at all, which sort before every date (3 of 2,212 open "
                     "invoices on the demo). This read is from the start."
                     % span.partition(":")[0].strip())
        span = ":" + span.partition(":")[2].strip()
        if is_catch_all(span):          # "2000-01-01:" was the whole register: read unranged
            span = ""
    elif (register, sort) in BLANK_MEANS_UNSET and span.startswith(":"):
        span = LOWEST_DATE + span
        notes.append("Records with no %s are left out: an open start would bring every one of them "
                     "(154 of 173 orders on the demo have none). To see those, read without a range "
                     "and where={\"%s\": \"\"}." % (sort, sort))
        file_note("no_date", fields=sort)
    ranged = _NEEDS_RANGE_FOLDED.get(str(register).casefold())   # Books reads "actvc" as ActVc
    if ranged and (not span or (":" in span and not all(
            end.strip() for end in span.split(":", 1)))):
        # An open end ("2000-01-01:", ":2026-11-30") is the whole register again.
        return {"error": "needs_range", "keys": list(NEEDS_RANGE[ranged]),
                "why": NEEDS_RANGE_WHY % ranged}
    # An open invoice with no due date is in an open-start answer and counts as overdue; the answer
    # names it apart (Kaupo, 2026-10-04). The due date is fetched so a grouped read can count it.
    undated = (register, sort) in BLANK_DATES_BELONG and span.startswith(":")

    crule = (entry or {}).get("currency_rule")
    if "ToInvoiceSum" in calculated and crule and "Sum" in (crule.get("converts") or []):
        # The split names what was summed: an order's own amounts would count once per line.
        crule = dict(crule, converts=[f for f in crule["converts"]
                                      if f in (sums or []) or f in group_fields] + ["ToInvoiceSum"])
    if crule and register in CURRENCY_NOUNS and not crule.get("noun"):
        crule = dict(crule, noun=CURRENCY_NOUNS[register])
    by_line = bool(calculated) or by_item_line or by_declared_line or (
        bool(line_fields) and (not fields or not line_fields.isdisjoint(fields)))
    # A header amount repeats on every line: summed over a by-line read it counts each record once
    # per line (one order of 100.00 with two lines summed to 200.00; order-register review M3).
    line_sums = line_fields | item_lines
    item_sums = [f for f in dict.fromkeys(sums or []) if f in item_lines]
    item_money = [f for f in item_sums if f.casefold() in money.FIELD_KEYS]
    item_currency = (crule or {}).get("field")
    if item_currency is None and "CurncyCode" in header_fields:
        item_currency = "CurncyCode"
    header_sums = [f for f in (sums or []) if by_line and f not in line_sums]
    if header_sums:
        return {"error": "header_sum_on_lines",
                "why": ("%s is each %s record's own total, repeated on every line of it, so summed "
                        "over lines it would count a record once per line. Sum it without line "
                        "fields (one row per record), or sum a line field (%s)."
                        % (", ".join(header_sums), register,
                           ", ".join(_clear(sorted(line_sums), register)) or "none"))}
    serial = (rule_of(entry) or {}).get("serial") or "SerNr"
    exact = _exact_value(span)
    if crule and crule.get("field") and not by_line:
        # Read by header: the record's own currency, so the check never pulls the lines.
        crule = dict(crule, field=crule["header_field"]) if crule.get("header_field") else None
    count_fields = _rule_fields(rule) if rule else set()
    callers = defaultdict(list)
    for filters in (where, match, {sort: span} if span else None):
        for field, value in (filters or {}).items():
            if field in count_fields and field != serial:
                callers[field].append(" or ".join(map(str, value)) if isinstance(value, list) else value)
    currency_fields = _currency_fields(crule) if crule else set()
    if declared is not None and (count_fields or currency_fields):
        have = register_fields.names(declared)
        missing = [f for f in sorted(count_fields | currency_fields) if f not in have]
        if missing:
            # Not the caller's field, so no `fields` to retry with: a retry would meet the same
            # refusal (Task 22 gate, opus C SF6; memory "instruction rules need a stop condition").
            return {"error": "rule_field_missing", "register": register, "unknown": missing,
                    "why": ("%s's counting or currency rule needs %s, which this ERP's own "
                            "Export/Import Format listing does not declare (another Books "
                            "version), so %s cannot be counted or totalled correctly here. Do "
                            "not retry with other fields: use a report for this question."
                            % (register, ", ".join(missing), register))}
    cap = config.read_cap(READ_CAP)
    limit = max_rows if max_rows is not None else (MAX_ROWS if where or match else PAGE_ROWS)
    listing_page = not (sums or group_by or full_table) and limit > 0
    plain_list = listing_page and not where and not privacy.is_secret_field(sort, register=register)
    # A list of a whole register shows its first page like any other: with a count rule it read
    # 35,000 invoices for 54 s to show 50 (docs/research/2026-12-24-large-company.md).
    first_page = plain_list and not (span or match)
    reads_on = bool((rule and not first_page) or sums or group_by or count_orders or
                    (full_table and not privacy.is_secret_field(sort, register=register)) or
                    (where and not ranged and not privacy.is_secret_field(sort, register=register)))
    if (register in ("CUVc", "INVc") and where and listing_page and sort == "Code" not in where and _found is None
            and not (exact or match or local_match or by_line or (fields and set(fields) <= {sort, *where}))):
        # Finding a contact by name read eleven fields of all 7,299 contacts: 6.7 s. Find the codes
        # with the searched fields only (1.7 s), then read just those records.
        most = KEYS if register == "INVc" else FOUND
        found = find(session, register, sort, span, [sort, *where], None, where, None, most + 1, root, timeout)
        hits = found.get("rows") or []
        if found.get("row_count_total") == 0:
            if fields:
                found["fields"] = list(fields)
            found["notes"] = list(dict.fromkeys([*notes, *found["notes"]]))
            return found
        # A blank searched field needs the whole list to be told from a wrong field name.
        few = min(most, FOUND * found.get("reads", 1))
        if (found.get("row_count_total") == len(hits) == len({row.get(sort) for row in hits}) <= few
                and all(row.get(f) for row in hits for f in (sort, *where))):
            codes = {"codes": [row[sort] for row in hits], "partial": found.get("partial")}
            result = find(session, register, *requested, full_table=full_table, _found=codes)
            if result is None:      # no time left to read the whole list again: keep what was found
                found["notes"].append(f"The time ran out before the other fields were read: only {', '.join([sort, *where])} "
                                      f"are here. Read them with where={{\"{sort}\": [<the codes in these rows>]}}.")
                return found
            if codes.get("read") and "notes" in result:
                result["notes"] += [n for n in found["notes"] if n.startswith(_NamePages.AGED)]
            if codes.get("read") and found.get("partial") and "rows" in result:
                stopped = {k: found[k] for k in ("partial", "stopped_at", "after_key_range", "continue_range",
                                                 "row_count_total", "reads", "truncated") if k in found}
                if "continue_range" in result:      # the full records filled the answer sooner
                    return {**stopped, **result, "stopped_at": result["continue_range"].rstrip(":")}
                result = {**result, **stopped, "notes": list(dict.fromkeys([*result["notes"], *found["notes"]]))}
            return result
    key_added = deferred_key = False
    params = {"sort": sort, "limit": cap + 1}
    if span:
        params["range"] = span
    check_vat = register in ("IVVc", "ORVc") and (not fields or "Sum1" in fields)
    vat_added = set()
    if fields:
        # The rule needs its own fields whatever the caller asked to see.
        sent = list(fields) + sorted(count_fields - set(fields))
        if calculated:
            sent = [f for f in sent if f not in calculated]
            sent += [f for f in (*_TO_INVOICE_INPUTS, serial, "CurncyCode") if f not in sent]
            if "InclVAT" not in sent and (listing is None or "InclVAT" in register_fields.names(listing)):
                sent.append("InclVAT")
        # And the currency check's own (header-only) fields, whatever was asked.
        sent += sorted(currency_fields - set(sent))
        if check_vat:
            vat_added = {"InclVAT", "Sum3"} - set(sent)
            sent += sorted(vat_added)
            if crule and "Sum3" in vat_added:
                crule = dict(crule, converts=[f for f in crule.get("converts", []) if f != "Sum3"])
        if item_money and item_currency and item_currency not in sent:
            sent.append(item_currency)
        # The key itself on an exact-value read (to check the rows) or an undated count, and the
        # serial on a grouped by-line read (to count records, not lines).
        sent += [f for f in ([sort] if exact or undated else []) +
                 ([serial] if by_line and group_by else [])
                 if f and f not in sent and (f in known or (
                     (f in declared_header or entry is None)
                     and not privacy.is_secret_field(f, register=register)))]
        # A sort key need not be a declared column. Keep an unchecked projection
        # unchanged unless it actually needs a continuation.
        deferred_key = (plain_list and not reads_on and sort not in sent and entry is None
                        and sort not in declared_header and sort != _USUAL_KEYS.get(register))
        if (reads_on or plain_list) and sort not in sent and not deferred_key:
            sent.append(sort)
            key_added = True
        params["fields"] = ",".join(sent)
    for field, value in (match or {}).items():
        params["filter.%s" % field] = value

    # A plain listing of every field shows one page, so only that page is read in full and the
    # rest is counted by the key: INVc 2.5 s -> 0.3 s, CUVc 7.1 s -> 0.7 s (docs/2026-12-22-find-
    # records-speed.md). Not with a range, and not when the page holds what can be a line of a
    # private key stored one line per record: the mask needs to see that key's marker. A sort key
    # with a secret's name may order a read but is never asked for as a field.
    page = PAGE_ROWS if max_rows is None else max_rows
    # Named header fields too (1.0.81): ten fields of every item took 1.9 s to show one page.
    header_page = bool(fields) and set(fields) <= declared_header | header_fields and not calculated
    short = (not full_table and not (rule or crule)
             and (header_page or (entry is None and not fields))
             and not (by_line or span or where or match or sums or group_by)
             and 0 < page < cap and not privacy.is_secret_field(sort, register=register))
    if short:
        params["limit"] = page + 1
    # Only the response tells us whether this read will need another page.
    # Read by its codes, a count rule says what it left out for these codes, not for the whole register.
    points = (_key_values(where[sort], _key_kind(listing, sort))
              if where and sort in where and not ranged and (entry is not None or listing) else [])
    if points and str(range or "").strip():     # the rest of such a list, from the code its last page stopped at
        first = [point.lower() + ":" for point in points]
        points = points[first.index(span.lower()):] if span.lower() in first else []
    if (listing_page and min(len(points), KEYS) > limit) or (full_table and len(points) > KEYS):
        points = []  # Let Books order the page and supply the first unseen key.
    source = session
    if (register == "INVc" and getattr(session, "kept_names", None) is not None and set(where or ()) == {"Name"}
            and params.keys() <= {"sort", "limit", "fields", "range"} and sort == "Code" and not full_table
            and set(params.get("fields", "").split(",")) == {"Code", "Name"}):
        source = _NamePages(session, register, cap)
    reader = source
    found_now = _found and _read_keys(_PageReads(session, started), register, params, timeout, _found["codes"])
    # Two pages of contacts took 7.7 s. Reading 100 codes separately took 10.8 s.
    scan_limit = cap
    if register == "CUVc" and sort == "Code" and len(points) <= KEYS:
        scan_limit = max(cap, 2 * cap * len(points) // KEYS)
    keyed, not_read, oversized = None, [], None
    empty_selection = any(value == [] for value in (where or {}).values())
    if points and not empty_selection:
        reader = _PageReads(session, started)
        try:
            size = _above_scan_limit(session, register, params, scan_limit, timeout)
        except OSError as exc:
            if not isinstance(getattr(exc, "reason", exc), TimeoutError):
                raise
            not_read = points
        else:
            if reader.remaining() <= 0:
                not_read = points
            elif size:
                keyed = _read_keys(reader, register, params, timeout, points[:KEYS])
    if empty_selection or not_read:
        response = Response(200, b"<data/>", 0.0)
    elif keyed:
        response = _joined(keyed[0], sort, size)
    elif found_now and found_now[0] and not found_now[2]:
        _found["read"] = True
        response = _joined(found_now[0], sort)
    elif _found and (_found["partial"] or found_now and found_now[2]):
        return None
    else:
        response = _whole(source.rest_get("/%s" % register, timeout=timeout or TIMEOUT, **params))
    if deferred_key and getattr(response, "status", 200) < 400:
        projected = list_lines(response.body, register)
        if len(projected) > min(cap, limit) or reports.fit_budget({"rows": projected}).get("truncated"):
            with_key = dict(params, fields=params["fields"] + "," + sort)
            try:
                again = _PageReads(session, started).rest_get("/%s" % register, timeout=timeout or TIMEOUT,
                                                              **with_key)
            except (OSError, HTTPException):
                again = None        # the page already read is an answer, only without where to go on
            if (again is not None and getattr(again, "status", 200) < 400
                    and data_attrs(again.body).get("sort", sort) == sort
                    and len(list_lines(again.body, register)) >= len(projected)):
                response, params, key_added = again, with_key, True
    counted = None
    if (short and getattr(response, "status", 200) < 400
            and data_attrs(response.body).get("sort", sort) == sort      # else refused below
            and len(list(_elements(response.body, register))) > page):
        if not privacy.may_hold_a_key_line(list_records(response.body, register)):
            counted = _count_by_key(session, register, sort, cap, timeout)
        if counted is None or counted[0] <= page:       # no count to trust: the full read
            counted, short = None, False
            params["limit"] = cap + 1
            response = _whole(session.rest_get("/%s" % register, timeout=timeout or TIMEOUT, **params))
    if not fields and not short:
        notes.append("Name `fields` next time: it is faster.")
    if getattr(response, "status", 200) == 422:
        return {"error": "bad_key", "keys": sorted((entry or {}).get("keys") or {}),
                "why": ("the ERP refused %r as a key for %s. `sort` must name a field the "
                        "register is indexed on, not any field it carries."
                        % (sort, register))}
    # A failed login raises. Only the register's own answer reaches this point.
    if getattr(response, "status", 200) in (401, 403):
        return {"error": "erp_refused", "status": response.status,
                "why": NO_REGISTER_RIGHT}
    if getattr(response, "status", 200) >= 400:
        return {"error": "erp_refused", "status": response.status,
                "why": "the ERP answered %s for this register read." % response.status}

    # What the server thought it was asked. A substituted span or key answers a different
    # question with an HTTP 200, and the rows look like an answer — so they are not returned.
    echo = data_attrs(response.body)
    if echo.get("sort") and echo["sort"] != sort:
        return {"error": "sort_replaced", "asked": sort, "used": echo["sort"],
                "why": ("the ERP sorted %s on %r, not the %r that was asked for. A different key "
                        "is a different order, and with a span a different set of records."
                        % (register, echo["sort"], sort))}
    sent_span = "" if keyed or empty_selection or not_read or _found and _found.get("read") else span
    if sent_span and "range" not in echo:
        notes.append("The ERP did not say which span it used. It normally echoes `range` back, "
                     "and a span it cannot read in the key's own type is SUBSTITUTED rather "
                     "than refused — so this count could not be verified against the request.")
        file_note("period")
    elif sent_span and not _same_span(span, echo["range"]):
        return {"error": "range_replaced", "asked": span, "used": echo["range"],
                "why": ("the ERP could not read %r as a span over %s and used %r instead — it "
                        "substitutes rather than refusing, and answers HTTP 200. The records it "
                        "returned are the answer to a different question, so they are not shown. "
                        "Give the span in the key's own type (a date key wants dates, a serial "
                        "key wants numbers), or leave `range` out to read the whole register."
                        % (span, sort, echo["range"]))}
    elif not sent_span and echo.get("range"):
        return {"error": "range_replaced", "asked": "", "used": echo["range"],
                "why": ("no span was sent and the ERP narrowed to %r on its own. The count would "
                        "read as the whole register and is not." % echo["range"])}

    if entry is None and lines_listing is None and not by_line and (fields or where or two):
        # No listing to say which fields are lines (1.0.46): the answer's own shape does. A named
        # field no record carries in its header but some line does is read by line, from this
        # same answer.
        named = list(fields or []) + list(where or {}) + (group_fields if two else [])
        shapes = records_with_lines(response.body, register)
        # Every header ELEMENT, a blank one too: a blank header field is still the header's.
        seen_head = {name for fragment in _elements(response.body, register)
                     for name in re.findall(r"<([A-Za-z0-9_]+)\b", fragment.split("<rows", 1)[0])}
        seen_line = {k for _head, lines in shapes for line in lines.values() for k in line}
        found = [f for f in dict.fromkeys(named) if f in seen_line and f not in seen_head]
        if found:
            if sums or group_by:
                return {"error": "line_fields_listed_only", "register": register,
                        "fields": sorted(found),
                        "why": ("%s %s a line field of %s: it is listed one row per line and "
                                "filtered with `where`, never totalled or grouped. Read the lines "
                                "without sum and group_by, or total and group without it."
                                % (", ".join(sorted(found)),
                                   "is" if len(found) == 1 else "are", register)) + posting_hint()}
            declared_lines, declared_header = set(found), seen_head
            by_declared_line = by_line = True
    if by_line:
        # A line can have its own value under a header field's name. In an item-line read,
        # the invoice currency and count rules still belong to the header.
        header_only = (header_fields | count_fields | currency_fields | vat_added | {serial, item_currency}
                       if by_item_line else declared_header if by_declared_line else ())
        record_lines = list(iter_record_lines(response.body, register, header_only=header_only, text_fields=texts))
        over_cap = len(record_lines) > cap
    else:
        header_only = ()
        rows = list_records(response.body, register, text_fields=texts)
        over_cap = (counted[0] if counted else len(rows)) > cap
    if keyed:
        _, empty, late, oversized = keyed
        not_read = late + points[KEYS:]
        over_cap = False        # these codes can have more records than one page holds
        if not by_line:
            known_columns = set(header_fields) | set((listing or {}).get("header") or [])
            for row in rows:        # a blank field is not sent: it is still a column of this register
                row.update({field: "" for field in where if field in known_columns and field not in row})
        if not_read == []:
            notes.append(f"{register} has more than {cap:,} records, so each {sort} asked for was read by itself.")
        if empty:
            notes.append(f"No record in {register} for {sort} {', '.join(empty)}.")
    if not_read:
        if oversized:
            next_read = (f"{sort} {oversized} has more than {cap:,} records. Split it with separate match filters. "
                         "Read any remaining codes separately.")
        else:
            why = "The time ran out." if not keyed or late else f"One call reads at most {KEYS} codes."
            next_read = f'{why} Call again with where={{"{sort}": <not_read>}} and add the parts.'
        notes.append(f"PARTIAL: {len(not_read)} of the {len(points)} values of {sort} are in not_read. "
                     f"The count and totals cover only the other codes. {next_read}")
    paged = None
    filtered_list = bool(where) and listing_page
    types = dict((listing or {}).get("types") or {})
    if by_line:
        types.update({f: t for f, t in ((listing or {}).get("line_types") or {}).items() if f not in header_only})
    # The catalogue names some amounts too, for a Books whose listing could not be read.
    amounts = [*((rule or {}).get("negative_fields") or []),
               *(((entry or {}).get("currency_rule") or {}).get("converts") or [])]
    if crule and crule.get("base"):
        amounts.append(crule["base"])
    number_types = {**dict.fromkeys(amounts, "M4Val"), **types}
    if local_match:
        test_where = reports._prepare_where(local_where)

        def predicate(row, zero_fields):
            return test_where(row, zero_fields) and all(
                str(row.get(f, "")).casefold() == str(value).casefold() for f, value in local_match.items())
    else:
        predicate = reports._prepare_where(where) if where else None

    def mask_notes(batch):
        if texts:
            for row in batch:
                for field in texts:
                    if field in row:
                        row[field] = card_notes.mask(row[field])

    if over_cap and reads_on:
        reader = _PageReads(source, started)
        matches = 0
        last_shown = None

        def stop_before(fresh):
            nonlocal matches, last_shown
            batch = [row for lines in fresh for row in lines] if by_line else fresh
            batch, _ = privacy.mask_private_keys(batch)
            mask_notes(batch)
            zero_fields = _zero_fields(where, number_types, batch)
            if rule:
                batch = apply_count_rule(batch, rule, callers)[0]
            for row in batch:
                key = row.get(sort, "")
                if matches <= limit:
                    if calculated:
                        _to_invoice(row, calculated)
                    if not predicate(row, zero_fields):
                        continue
                    matches += 1
                    if matches == limit:
                        last_shown = key
                # When matches share the last key, resume at the next distinct key.
                if matches > limit and key != last_shown:
                    return key
            return None

        # A filter, counting rule or group can reduce many more records to a small file.
        file_limit = EXCEL_ROWS if full_table and not (where or rule or group_by or by_line) else None
        line_limit = EXCEL_ROWS if full_table and by_line and not (where or rule or group_by) else None
        paged = _read_on(reader, register, params, response, sort, span, cap, timeout,
                         by_line, header_only, stop_before if filtered_list else None,
                         max_records=file_limit, max_lines=line_limit)
        if paged["why"] in ("limit", "lines"):
            return {"error": "too_many_records",
                    "why": f"No file was created. Narrow the selection to at most {EXCEL_ROWS:,} rows."}
        if full_table and paged["why"] in ("time", "timeout"):
            return {"error": "too_many_records", "register": register, "partial": True,
                    "stopped_at": paged["stopped_at"],
                    "why": "No file was created. The read ran out of time before the list was complete. "
                           "Narrow the selection or use more specific filters."}
        if not paged["kept"]:
            result = {"error": "too_many_records", "register": register, "cap": cap,
                      "sort": sort, "range": span, "partial": True, "stopped_at": paged["stopped_at"],
                      "why": _paged_note(paged, register, sort, cap, reader.seconds)}
            if "after_key_range" in paged:
                result["after_key_range"] = paged["after_key_range"]
            if entry and entry.get("keys"):
                result["keys"] = sorted(entry["keys"])
            return result
        over_cap = False
        if by_line:
            record_lines = paged["records"]
        else:
            rows = paged["records"]
    if over_cap:
        lead = f"More than {cap:,} {register} records match this read"
        advice = "Do not read the register in pieces."
        safe_key = not privacy.is_secret_field(sort, register=register)
        if not by_declared_line and safe_key:
            advice += " For a total or count, use sum or group_by to read every matching record in one call."
            if types.get(sort) == "M4Date" or (not types.get(sort) and sort.casefold().endswith("date")):
                advice += f' For monthly groups use group_by="{sort}:month".'
        if not where and not ranged and safe_key:
            advice += " For specific records add where."
        if safe_key:
            advice += f' For the whole list use download="excel" (up to {EXCEL_ROWS:,} rows).'
        if register in ("ItemStatusVc", "ORVc") and (note := _comparison_note(register)):
            advice += " " + note
        if where or match:
            # Books applies `match` before its limit, `where` runs here on the records kept (Sol).
            seen = (f"the matches among the first {cap:,} records read" if where else
                    f"the first {cap:,} matching records")
            notes.append(f"{lead}, so this listing is not complete: it shows {seen} only and there "
                         f"may be more. Present them as examples, never count or total them. "
                         f"{advice}")
        else:
            notes.append(f"{lead}, so this listing is not complete. {advice}")
    if by_line:
        rows = [row for lines in record_lines for row in lines]
    if key_added and not listing_page: # read to go on from, not asked to be shown
        rows = [{k: v for k, v in r.items() if k != sort} for r in rows]
    rows, hidden = privacy.strip_secret_fields(rows, register=register)
    if hidden:
        notes.append("%d stored secret%s (password, token, key or payment card data) left out: "
                     "they are not report material." % (hidden, "s" if hidden != 1 else ""))
        file_note("secret")
    # A private key is withheld from ALL the rows read, before anything narrows them, as reports
    # do (reports.run): a key stored one line per row loses its BEGIN and END rows to a filter or
    # a page, and server._finish could no longer tell a body line from data (Astra 2026-11-28, B4).
    rows, keys = privacy.mask_private_keys(rows)
    mask_notes(rows)
    if keys:
        notes.append("%d private key%s withheld: a key is never report material."
                     % (keys, "s" if keys != 1 else ""))
    # The lookahead may be the only row that identifies a number on this page.
    zero_fields = _zero_fields(where, number_types, rows) if where else set()
    incomplete = over_cap or (paged is not None and paged["stopped_at"] is not None)
    lookahead = []
    if incomplete:
        # Keep the extra record through masking, in case it holds a split private key's edge.
        covered = paged["kept"] if paged else cap
        row_cap = sum(len(lines) for lines in record_lines[:covered]) if by_line else covered
        if plain_list and over_cap:
            lookahead = rows[row_cap:row_cap + 1]
        rows = rows[:row_cap]
    returns_by_customer = register == "RetVc" and group_columns == ("ArtCode", "CustCode")
    if by_line and not returns_by_customer:
        notes.append("One row per line of each %s record, its own fields repeated on every line "
                     "— count the records by their number, not by rows." % register)
    if not rows and register in EMPTY_HERE:
        notes.append(EMPTY_HERE[register])
    # An exact value the ERP could not match is answered with its nearest records: ORVc
    # CustOrdNr "ZZPROBE-OR1" returned the order whose number is "test123" (review S5).
    if exact and rows and any(sort in r for r in rows):
        wanted = exact.strip().casefold()
        kept = [r for r in rows if str(r.get(sort, "")).strip().casefold() == wanted]
        if len(kept) != len(rows):
            notes.append("%d record(s) the ERP returned for %s=%s carry another value and are left "
                          "out: it answers a value it cannot match with its nearest records."
                          % (len(rows) - len(kept), sort, exact))
        rows = kept
    if calculated:
        for row in rows:
            _to_invoice(row, calculated)
    # A catalogued field no record carries is blank on all of them, not a missing column: an
    # undelivered order has no Shipd2 on any line (review S1).
    if entry and rows:
        asked = list(dict.fromkeys(list(sums or []) + list(where or {}) +
                                   group_fields))
        absent = [f for f in asked if f in readable and not any(f in r for r in rows)]
        if absent:
            for r in rows:
                for f in absent:
                    r.setdefault(f, "")
            notes.append("No record here carries %s: it counts as blank, and sums to 0."
                         % ", ".join(absent))
            file_note("empty", fields=", ".join(absent))
    if entry is None and rows:
        # A declared field can be blank on every record.
        blank_columns = declared_lines | (declared_header & zero_fields) | set(texts)
        absent = [f for f in where or {} if f in blank_columns and not any(f in r for r in rows)]
        for r in rows:
            for f in absent:
                r.setdefault(f, "")
    for (name, _, field_period), column in zip(group_parts, group_columns):
        if not field_period:
            continue
        if (entry is None and name not in declared_header and rows
                and not any(name in row for row in rows)):
            return {"error": "unknown_column", "why": f"group_by names an unknown column {name!r}."}
        if not _period_column(rows, name, column, field_period, listing, name in line_sums):
            return {"error": "bad_group_by", "why": _BAD_PERIOD}
    if rule:
        signed_sums = [f for f in item_sums if f.casefold() == "quant" or f in item_money]
        found = exact and sort == serial and any(r.get(serial) == exact for r in rows)
        selected = (lambda row: predicate(row, zero_fields)) if where else None
        rows, said, reason, counts = apply_count_rule(rows, rule, callers, line_sums=signed_sums, selected=selected)
        if found and reason:
            noun = {"IVVc": "Invoice", "OPVc": "Payment"}.get(register, "Record")
            if reason == "unconfirmed":
                reason = "not confirmed"
            notes.insert(0, f"{noun} {exact} exists. It is not counted because it is {reason}.")
        notes.append(f"Only among the first {cap:,} records read: {said}" if over_cap else said)
    # Older invoice reads can lack the whole booked column. A blank among booked balances is zero.
    has_base = register not in ("ARVc", "APVc") or any(r.get("BookRVal") for r in rows)
    # `where` is applied here, to the values the ERP holds.
    read_any = bool(rows)
    if where and rows:
        try:            # sums and group_by checked over the rows READ, not the matched ones (MF1)
            rows = reports.postprocess(rows, None, where, None if item_money else sums,
                                       group_column or None, len(rows),
                                       prepared_where=lambda row: predicate(row, zero_fields))["rows"]
        except reports.SpecError as bad:
            return {"error": "unknown_column", "why": str(bad)}
        # The parser keeps only filled values: a field every matched row leaves blank (nothing of
        # this customer's delivered: Shipd2) is blank, and sums to 0 (re-review MF1).
        for f in list(sums or []) + group_fields:
            if rows and not any(f in r for r in rows):
                for r in rows:
                    r.setdefault(f, "")
    shown = None
    if filtered_list or plain_list:
        if not incomplete or (plain_list and over_cap):
            candidates = rows + lookahead if lookahead else rows
            page, key = _whole_page(candidates, sort, min(limit, len(rows)))
            if key and len(page) < len(candidates):
                shown = {"rows": page}
                _resume_at(shown, register, sort, key, _span_end(span))
            elif lookahead and not rows and lookahead[0].get(sort):   # the count rule left this page empty
                shown = {"rows": []}
                _resume_at(shown, register, sort, lookahead[0][sort], _span_end(span))
        elif paged and paged["stopped_at"] is not None:
            matched = len(rows)
            rows, key = _whole_page(rows, sort, limit)
            if key is not None:
                paged.pop("after_key_range", None)
                if len(rows) < matched:
                    paged.update(stopped_at=key, why="page")
                    _resume_at(paged, register, sort, key, _span_end(span))
                else:       # going on from the next key would leave rows of this one out
                    paged["why"] = "fill"
                    paged.pop("continue_range", None)
        if key_added:
            rows = [{k: v for k, v in r.items() if k != sort} for r in rows]
    if "ToInvoiceSum" in calculated:
        inclusive = len({r.get(serial) for r in rows if r.get("InclVAT") == "1"})
        vat = "Amounts are without VAT."
        if inclusive:
            noun = "order" if inclusive == 1 else "orders"
            vat = f"Amounts include VAT for {inclusive} {noun} with InclVAT 1. Other amounts are without VAT."
        notes.append(vat + " Service lines count after delivery or when stock settings deliver them automatically.")
        file_note("vat_none" if not inclusive else "vat_one" if inclusive == 1 else "vat_many",
                  inclusive=inclusive)
    no_due_date = 0
    if undated and rows and not over_cap:     # a partial read gives no count (Sol)
        without_date = [r for r in rows if not str(r.get(sort) or "").strip()]
        no_due_date = len(without_date)
        if no_due_date:
            verb = "has" if no_due_date == 1 else "have"
            lead = ("The 1 invoice here has" if no_due_date == len(rows) == 1 else
                    "All %d invoices here have" % no_due_date if no_due_date == len(rows) else
                    "%d of the %d invoices here %s" % (no_due_date, len(rows), verb))
            owed = ": an open invoice with no due date is still owed and counts as overdue"
            credit = ""
            negative = 0
            if register == "ARVc":
                amounts = [reports._as_number(r.get("RVal")) or 0 for r in without_date]
                negative = sum(amount < 0 for amount in amounts)
                if negative:
                    credit = f" {negative} of them are negative (credit), not a debt."
                if not any(amount > 0 for amount in amounts):
                    owed = ""
                elif any(amount <= 0 for amount in amounts):
                    owed = ": a positive open invoice with no due date is still owed and counts as overdue"
            notes.append(f'{lead} no due date.{credit} They are in this answer{owed}. '
                         f'Name them apart ("{no_due_date} of these {verb} no due date"); where={{"{sort}": ""}} lists them.')
            variant = ("single" if no_due_date == len(rows) == 1 else "all" if no_due_date == len(rows)
                       else "some_one" if no_due_date == 1 else "some_many")
            file_note("due_" + variant, count=no_due_date, total=len(rows), negative=negative)

    asked_rows = max_rows
    if full_table:
        max_rows = len(rows)
    elif max_rows is None:
        max_rows = MAX_ROWS if (where or sums or group_by or match) else PAGE_ROWS
    currency = None
    # Apply the document's VAT before currency conversion, after credit signs and filters.
    # Keep stored amounts for the page and for Excel.
    total_rows = rows
    if check_vat and any(_inclusive(r) for r in rows):
        total_rows = [_net_sum1(r) for r in rows]
    # BookRVal and BaseSum4 are base amounts already: a group of them is not in its own currency.
    own_currency_groups = bool(rows and crule and not crule.get("field") and not over_cap
                               and set(sums or ()) & set(crule.get("converts") or [crule.get("amount")])
                               and OPEN_INVOICE_CURRENCY.get(register, item_currency) in group_fields)
    try:
        if item_money and rows:
            codes = {r.get(item_currency) or "" for r in rows}
            unnamed_foreign = (crule and not crule.get("field") and any(
                not r.get(item_currency) and _other_currency(r, crule) for r in rows))
            if len(codes) > 1 or unnamed_foreign:
                if item_currency in group_fields and not unnamed_foreign:
                    currency = _per_currency(rows, item_currency, sums, group_column, max_rows)
                else:
                    return {"error": "mixed_currency_line_sum",
                            "why": ("Line amounts (%s) use each record's own currency. To sum them, "
                                    "group by currency or filter to one currency%s."
                                    % (", ".join(item_money),
                                       f" with {item_currency}" if item_currency else ""))}
        shaped = reports.postprocess(total_rows, None, None, None if currency else sums,
                                     group_column or None, max_rows) \
            if read_any else {"rows": [], "row_count_total": 0, "truncated": False, "totals": {},
                          "groups": []}
        if not currency and crule and rows and has_base and not over_cap:  # listings can have split totals too
            currency = apply_currency_rule(total_rows, crule, None, sums, group_column or None, max_rows,
                                           whole_record_split=by_item_line, own_currency_groups=own_currency_groups)
    except reports.SpecError as bad:
        return {"error": "unknown_column", "why": str(bad)}
    if counted:
        shaped["row_count_total"] = min(counted[0], cap)
    base_only = False
    if currency:
        shaped["totals"] = currency["totals"]
        if "totals_by_currency" in currency:
            own_currency_groups = False
        if not own_currency_groups:
            shaped["groups"] = currency["groups"]
        notes.append(currency["note"])
    elif crule and rows and sums and not over_cap and not by_item_line and not crule.get("field"):
        notes.append(_one_currency_note(rows, crule))
        base_only = True
    if own_currency_groups:
        notes.append("Each group is in its own currency. The totals are in the base currency.")
    if currency and "totals_by_currency" in currency:
        shaped["totals_by_currency"] = currency["totals_by_currency"]

    if total_rows is not rows and ("Sum1" in (sums or []) or "Sum1" in group_fields or
                                   (currency and "totals_by_currency" not in currency)):
        inclusive = len({r.get(serial, i) for i, r in enumerate(rows) if _inclusive(r)})
        notes.append(f"{inclusive} documents have prices that include VAT: their VAT was taken off Sum1 in the total.")
        file_note("amounts", inclusive=inclusive)
    if check_vat and not group_by:
        shaped["rows"] = [{k: v for k, v in r.items() if k not in vat_added}
                          for r in rows[:max_rows]]
    if paged and sums and asked_rows is None and not group_by and not full_table:
        shaped.update(rows=[], truncated=False)
    elif not group_by and not full_table:
        if note := preview_notes(register, shaped["rows"]):
            notes.append(note)
        shaped = reports.fit_budget(shaped, narrow="where, fields, sum or group_by")
    if shown and "continue_range" in shown:
        page = len(shown["rows"])
        shaped.update(rows=shaped["rows"][:page], truncated=True)
        noun = "matching rows" if where else "rows"
        count = f"more than {cap:,} records" if over_cap else f"{shaped['row_count_total']} {noun}"
        better = "" if where else ("Do not page through them for a total or \"by customer\": sum=[...] and "
                                   "group_by=<field> cover every row in one call. ")
        if over_cap:
            notes.append(f"Showing {page} of {count}.")
        else:
            notes.append(f"Showing {page} of {count}. {better}For the rest, call again with sort={sort}, "
                         f"range={shown['continue_range']} and the same filters.")
    elif budget_note := shaped.get("budget_note"):
        notes.append("The answer size limit allows %d rows from this listing." % len(shaped["rows"])
                     if incomplete else budget_note)
    elif shaped["truncated"] and asked_rows is None and not group_by and not incomplete:
        notes.append(PAGE_HINT % (len(shaped["rows"]), shaped["row_count_total"]))
    if check_vat and not group_by and any(_inclusive(r) for r in rows[:len(shaped["rows"])]):
        notes.append("In the rows shown, Sum1 includes VAT on documents with VAT-inclusive prices.")
        file_note("rows")
    if register == "ItemStatusVc" and {"OrddOut", "POQty", "RsrvQty"}.intersection(fields or ()):
        notes.append("OrddOut, POQty and RsrvQty are Books' own counters and can be out of date. For what is free to "
                     "sell, what holds it and where stock went, use run_report MCP/item-stock with the item code.")
    for note in (entry or {}).get("always_say") or []:
        if register == "IVVc" and currency and "totals_by_currency" not in currency:
            note = note.removeprefix("Amounts are in each invoice's own currency.").lstrip()
        if note:
            notes.append(note)
    # Unread rows may still match the filter.
    if not incomplete and not shaped["row_count_total"] and _has_blank(where, match):
        notes.append(BLANK_FILTER_NOTE)
    earlier = _earlier_count(reader, register, sort, span, timeout,
                             filtered=bool(match or where), cap=cap)
    answer = {"register": register, "sort": sort, "range": span,
              "seconds": ((getattr(response, "seconds", None) or 0) + counted[1] if counted
                          else getattr(response, "seconds", None)),
              "fields": fields or [],
              "rows": shaped["rows"], "row_count_total": shaped["row_count_total"],
              "truncated": over_cap or shaped["truncated"], "totals": shaped["totals"],
              "notes": notes}
    answer.update(omitted)
    kept_names = source is not session and source.oldest is not None
    if kept_names:
        notes.append(source.note())
    if not_read:
        answer.update(partial=True, truncated=True, stopped_at=not_read[0], not_read=not_read)
    if full_table:
        if changes:
            answer["field_cases"] = changes
        if listing:
            answer["field_types"] = types
            answer["mark_fields"] = [f for f, t in types.items() if t == "M4Mark"]
        if rule:
            answer["count_rule"] = counts
        if base_only:
            answer["base_currency_only"] = True
        if file_notes:
            # Keep the existing pairs for workbook consumers. Only a full table needs the
            # arguments for rendering in the reader's language, after the privacy pass.
            answer["file_notes"] = [tuple(preview_texts.file_note(key, args, lang) for lang in ("en", "et"))
                                    for key, args in file_notes]
            answer["file_note_templates"] = file_notes
    if over_cap:                    # row_count_total counts what was kept, not what matched
        answer["records_more_than"] = cap
        if where or match or rule:  # a count of the matches in part of the register (Sol)
            answer.pop("row_count_total", None)
            answer.pop("count_rule", None)
    if paged:
        answer["reads"] = paged["reads"]
        notes.append(_paged_note(paged, register, sort, cap, reader.seconds, kept_names=kept_names))
        if paged["stopped_at"] is not None:
            answer.update(partial=True, stopped_at=paged["stopped_at"])
            if paged["why"] in ("page", "fill"):
                answer["truncated"] = True
            for field in ("continue_range", "after_key_range"):
                if field in paged:
                    answer[field] = paged[field]
    if shown and "continue_range" in shown:
        answer["continue_range"] = shown["continue_range"]
    if count_orders:
        answer["orders"] = len({r.get(serial) for r in rows})
    if no_due_date:
        answer["no_due_date"] = no_due_date
    if earlier:
        answer["earlier"] = earlier
    if currency:
        answer["currency_split"] = currency["currency_split"]
        if "totals_by_currency" in shaped:
            answer["totals_by_currency"] = shaped["totals_by_currency"]
    group_amounts = None
    if group_by:
        if two:
            answer["group_fields"] = group_columns
            groups = shaped["groups"]
            measure = (sums or ["count"])[0]
            first_order = "in date order" if period else f"largest first by {measure}"
            second_order = "date order" if group_parts[1][2] else "largest first"
            order = f"{first_order}, then {second_order} within each first key"
        elif period:
            groups = sorted(shaped["groups"], key=lambda g: g["key"])
            order = "in date order"
        else:
            first = (sums or [None])[0]
            groups = sorted(shaped["groups"], key=lambda g: (-(g["sums"].get(first) or 0.0)
                                                              if first else -g["count"], str(g["key"])))
            order = "largest first by %s" % (first or "count")
        group_rows = (currency or {}).get("group_rows", total_rows)
        if own_currency_groups:
            if two and currency:
                # Rank by the base amounts attached to the original grouping keys.
                converted_groups = {}
                for original, converted in zip(total_rows, group_rows):
                    converted_groups.setdefault(reports.group_key(original, group_column), []).append(converted)
                group_amounts = {key: {measure: reports._total(part, measure)}
                                 for key, part in converted_groups.items()}
            group_rows = total_rows
        for index, (column, field) in enumerate(zip(group_columns, name_fields)):
            if not field:
                continue
            currency_field = ((crule or {}).get("field") or item_currency
                              if currency and "totals_by_currency" in currency else None)
            suffix = "2" if index else ""
            _name_groups(groups, group_rows if two else rows, column, field, currency_field,
                         key_field="key" + suffix, name_field="name" + suffix)
        if by_line:
            # A group's count is lines; `records` is how many distinct records they belong to.
            serials: dict = {}
            split = ((crule or {}).get("field") or item_currency) if any("currency" in g for g in groups) else None
            for r in group_rows:
                key = reports.group_key(r, group_column)
                code = (r.get(split) or "(blank)") if split else None
                serials.setdefault((key, code), set()).add(r.get(serial))
            for g in groups:
                key = (g["key"], g["key2"]) if two else g["key"]
                g["records"] = len(serials.get((key, g.get("currency")), ()))
            if not returns_by_customer:
                notes.append("On a by-line read a group's count is its lines; `records` is how many "
                             "%s records they belong to." % register)
        answer.update(rows=[], groups=groups, groups_total=len(groups), truncated=False)
        if returns_by_customer:
            notes.append("Grouped by item and customer. The count is the number of return lines. "
                         "One return can have several lines and appear under several items.")
        else:
            notes.append("Grouped by %s, %s; the rows themselves are left out. Call "
                         "again without group_by to see them." % (" and ".join(group_columns), order))
    return reports.table_answer(answer, max_rows, full_table=full_table, group_amounts=group_amounts)
