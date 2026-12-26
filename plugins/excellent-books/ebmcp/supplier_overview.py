"""Supplier table. The card lookup, deadlines and open balances follow the customer table."""
import re
from collections import Counter
from decimal import Decimal
from functools import partial

from . import customer_overview as contacts
from . import item_overview, records
from .ledger_check import _value
from .year_check import _valid

ID = "MCP/supplier-overview"
_SUPPLIERS = r"\b(suppliers?|vendors?|tarnija\w*|hankija\w*)\b"
_TABLE = r"\b(supplier (overview|table|comparison)|suppliers side by side|tarnijad kõrvuti|tarnijate võrdlus|table of up to 25 suppliers)\b"
_TOPICS = (r"\b(purchases?(?! (orders?|invoices?|prices?))|spend|spending|spent|bought|ostud|ostude|oste|ostusid|ostsime)\b",
           r"\b(bills?|invoices?|payables?|debt|outstanding(?! (?:purchase )?orders?)|owe|overdue(?! (?:purchase )?orders?)|unpaid|(?:ostu)?arve\w*|võlg\w*|tasumata)\b",
           r"\b(orders?|(?:ostu)?tellimus\w*)\b")


def matches(question, keywords):
    q = (question or keywords or "").casefold()
    topics = sum(bool(re.search(topic, q)) for topic in _TOPICS)
    if contacts.other_period(q, _SUPPLIERS):
        return False
    if re.search(r"\b(kuude|kuuti|"
                 r"which|whose|list|find|select|millis\w*|loetle|leia|without|kelle\w*|pay|payments?|maksta|maksma|tasuda|"
                 r"prices?|hind\w*|hinna\w*|credit limits?|cards?|kaart\w*|profit\w*|margins?|ledger|statements?)\b", q):
        return False
    if not re.search(_SUPPLIERS, q):
        return bool(keywords and question and not topics and matches(keywords, ""))
    if re.search(r"\b(by|per|each)\s+" + _SUPPLIERS, q):
        return False
    table = re.search(_TABLE, q)
    if topics:
        named = re.search(_SUPPLIERS + r"\s+(?!(?:with|by|as|who|that|have|and|on|ja)\b)\w+", q)
        return topics >= 2 and bool(named or table)
    return bool(table or re.search(contacts._COMPARE, q))


entry = partial(contacts.entry, role="supplier", table=_TABLE)
excel_spec = contacts.excel_spec
check_spec = partial(contacts.check_spec, role="supplier")
headings = partial(contacts.headings, role="supplier")


def _held_bills(read, code, open_numbers, bills, short):
    """APVc and VIVc share SerNr. A bill still open can predate the two years of purchase history."""
    if not open_numbers:
        return 0
    missing = open_numbers.difference(r.get("SerNr") for r in bills)
    if short and missing:
        numbers = sorted(missing, key=int)
        older = read("VIVc", "SerNr VECode Closed HoldSum", period=f"{numbers[0]}:{numbers[-1]}",
                     filters={"filter.VECode": code})
        if older is None:
            return None
        bills = [*bills, *older]
    return len({r["SerNr"] for r in bills if r.get("VECode") == code and r.get("SerNr") in open_numbers
                and (_value(r, "Closed") or _value(r, "HoldSum"))})


def run(reader, spec, language, hr_gate, today):
    from . import comparisons as cmp

    base = None

    def purchases(read, code, today, end, open_numbers):
        nonlocal base
        fields = cmp._PURCHASE_FIELDS.replace(" VECode", "") + " InvDate Closed HoldSum PayVal"
        lines = "stp ovst Sum"
        bills = read("VIVc", "VECode " + fields, lines=lines, period=f"{code}:{code}",
                     first=records.READ_CAP + 1, first_timeout=item_overview._HISTORY_SECONDS)
        start, prior = f"{today.year}-01-01", f"{today.year - 1}-01-01"
        short = bills is not None and len(bills) > records.READ_CAP
        if short:
            bills = read("VIVc", fields + " VECode", lines=lines, period=f"{prior}:{today}", filters={"filter.VECode": code})
        if bills is None:
            return
        invoices = contacts._for_code([dict(group[0], matrix=group) for group in bills], code, "VECode")
        if invoices is None:
            return
        kept, *_ = records.apply_count_rule(invoices, cmp._PURCHASE_COUNT, {})
        totals = [Decimal(0), Decimal(0)]
        omitted = Counter()
        latest, unknown = "", False
        for bill in kept:
            day = bill.get("TransDate")
            if not _valid(day):
                return
            if day > str(today):
                continue
            if bill.get("InvType") != "3" and _bill_total(bill) >= 0:
                issued = bill.get("InvDate")
                if not _valid(issued):
                    unknown = True
                elif issued <= str(today):
                    latest = max(latest, issued)
            if day < start and not prior <= day <= end:
                continue
            if base is None and bill.get("CurncyCode"):
                currencies = read("BaseCurBlock", "BaseCur1")
                base = next((r["BaseCur1"] for r in currencies or [] if r.get("BaseCur1")), "")
            index = int(day < start)
            amount, _ = cmp._purchase_amount(bill, "supplier", base, omitted, require_rate=True)
            if amount is not None and not amount.is_finite():
                return
            if amount is None:
                totals[index] = None
            elif totals[index] is not None:
                totals[index] += amount
        change = cmp._changes(*totals)[1] if None not in totals else ""
        current, previous = (cmp._printed(v) if v is not None else "" for v in totals)
        held = _held_bills(read, code, open_numbers, kept, short)
        return current, previous, cmp._printed(change), "" if unknown else latest, unknown or short and not latest, held

    return contacts.run(reader, spec, language, hr_gate, today, role="supplier", history=purchases)


def _bill_total(bill):
    if bill.get("PayVal"):
        return _value(bill, "PayVal")
    return sum(_value(r, "Sum") for r in bill["matrix"] if r.get("stp") == "1" and not _value(r, "ovst"))
