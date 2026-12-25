"""Supplier e-invoices still waiting for a purchase invoice."""
import re
from collections import Counter, defaultdict
from datetime import date

from . import reports
from .comparison_texts import plural, say
from .ledger_check import _value
from .unconfirmed_payments import totals
from .year_check import _show, _valid

MODULE = "modAP"
PREFIX = "cmp.ein."
SPEC = ("supplier", "since")
KEYWORDS = r"\be[- ]?(invoices?\b|arve)"
SAFE_FIELDS = tuple(("SerNr VersionNr InvDate PayDate OKFlag OKStatus RejectReason InvType CurncyCode Sum4 InvoiceNr "
                     "VECode VECompName VERegNr1 VEVATNr VISerNr EXCDocType").split())


def matches(question, keywords):
    text = f"{question or ''} {keywords or ''}".casefold()
    return bool(re.search(KEYWORDS, text) and
                not re.search(r"\b(sent|send|outgoing|sales|customer|saade|saata|müügi|klien|goods|kaup)|"
                              r"purchase invoices?\b.*(unconfirmed|not (yet )?confirmed)|unconfirmed purchase|"
                              r"kinnitamata ostuarve|ostuarve.*kinnitamata", text)
                and re.search(r"\b(received|incoming|arriv|supplier|entered|unprocessed|waiting|twice|purchase invoice|"
                              r"saabun|tarnija|topelt|töötlemata|ostuarve|sisesta|ootab)", text))


def headings(language, split):
    return [say(language, PREFIX + k) for k in "date supplier number total currency due state".split()]


def check_spec(spec, language):
    if ("since" in spec and not _valid(spec["since"]) or "supplier" in spec
            and (not isinstance(spec["supplier"], str) or not spec["supplier"].strip())):
        raise reports.SpecError(say(language, PREFIX + "bad"))


def _normal(value):
    return "".join(value.casefold().split())


def _key(row):
    supplier = next((row[k] for k in ("VERegNr1", "VEVATNr", "VECode", "VECompName") if row.get(k)), "")
    return _normal(supplier), _normal(row.get("InvoiceNr", ""))


def run(read, spec, language, today):
    def text(key, **args):
        return say(language, PREFIX + key, **args)

    def counted(key, n):
        return plural(language, PREFIX + key, n)

    def incoming(sort, span, **kwargs):
        fields = " ".join((sort, *(k for k in SAFE_FIELDS if k != sort)))
        return read("VEIVVc", fields, span, **kwargs)

    docs = incoming("OKFlag", "0:0")
    if docs is None:
        return [], []
    if not docs:
        any_docs = incoming("OKFlag", "", exists=True)
        return [], [] if any_docs is None else [text("none" if any_docs else "empty")]

    supplier = spec.get("supplier", "").strip().casefold()
    groups, dates = defaultdict(dict), set()
    empty = 0
    for row in docs:
        if _value(row, "OKFlag") or row.get("InvDate", "") < spec.get("since", ""):
            continue
        if supplier and supplier != row.get("VECode", "").casefold() and supplier not in row.get("VECompName", "").casefold():
            continue
        key = _key(row)
        if not any(key) and not _value(row, "Sum4"):
            empty += 1
            continue
        groups[key][row["SerNr"]] = row
        if _valid(row.get("InvDate")):
            dates.add(row["InvDate"])

    spans = [f"{min(dates)}:{max(dates)}"] if len(dates) > 25 else [f"{day}:{day}" for day in sorted(dates)]
    for span in spans:
        copies = incoming("InvDate", span)
        if copies is None:
            return [], []
        for r in copies:
            if _value(r, "OKFlag") and (key := _key(r)) in groups:
                groups[key][r["SerNr"]] = r

    contacts, purchases = {}, {}

    def codes(rows):
        result = {r["VECode"].casefold() for r in rows if r.get("VECode")}
        for value in dict.fromkeys(r[k] for r in rows for k in ("VERegNr1", "VEVATNr") if r.get(k)):
            if ":" in value:
                continue
            for key in ("RegNr1", "VATNr"):
                if (key, value) not in contacts:
                    hits = read("CUVc", key + " Code", f"{value}:{value}")
                    if hits is None:
                        return None
                    contacts[key, value] = {c["Code"].casefold() for c in hits if c.get("Code")
                                            and c.get(key, "").casefold() == value.casefold()}
                result.update(contacts[key, value])
        return result

    def bills(key, value):
        if (key, value) not in purchases:
            purchases[key, value] = read("VIVc", key + " " + " ".join(
                k for k in ("SerNr", "InvoiceNr", "VECode", "Invalid") if k != key), f"{value}:{value}")
        return purchases[key, value]

    pending, table, notes = [], [], []
    bad_links, rejected, handled, unmatched, others, unchecked, manual = [], [], [], [], [], [], []
    read.unsure = []

    def cannot(copies, label):
        unchecked.append(label)
        read.unsure.append((min(c.get("InvDate", "") for c in copies), label))       # the oldest: it can belong to the month asked about

    for (_, num), group in groups.items():
        copies = list(group.values())
        r = max(copies, key=lambda x: (_value(x, "VersionNr"), _value(x, "SerNr")))
        number = r.get("InvoiceNr", "")
        label = number or r.get("VECompName") or r["SerNr"]
        linked = void = False
        for copy in copies:
            if _value(copy, "VISerNr") <= 0:
                continue
            if copy.get("EXCDocType") != "VIVc":
                handled.append(label)
                break
            found = bills("SerNr", copy["VISerNr"])
            if found is None:
                cannot(copies, label)
                break
            if found and all(_value(b, "Invalid") for b in found):      # that purchase invoice does not count any more
                void = True
                continue
            linked = True
            if any(num and _normal(b.get("InvoiceNr", "")) == num for b in found):
                handled.append(label)
                break
            if found:
                ids = codes(copies)
                if ids is None:
                    cannot(copies, label)
                    break
                if any(b.get("VECode", "").casefold() in ids for b in found):
                    handled.append(label)
                    break
        else:
            if linked:
                bad_links.append(label)
            elif any(_value(c, "OKStatus") == 2 for c in copies):
                rejected.append(label)
                continue
            elif not void and any(_value(c, "OKFlag") for c in copies):
                handled.append(label)
                continue
            pending.append((r, copies, linked))

    waiting = [r for r, _, linked in pending if not linked]
    batch = len({_key(r)[1] for r in waiting}) > 25
    by_number = defaultdict(list)
    if batch:
        oldest = min((r["InvDate"] for r in waiting if _valid(r.get("InvDate"))), default=today.isoformat())
        data = read("VIVc", "InvDate SerNr InvoiceNr VECode Invalid", oldest + ":")
        if data is None:
            return [], []
        for b in data:
            by_number[_normal(b.get("InvoiceNr", ""))].append(b)

    amounts, credits, days = Counter(), Counter(), []
    records = repeated = late = count = credit_count = 0
    for r, copies, linked in pending:
        day, due = r.get("InvDate", ""), r.get("PayDate", "")
        number, currency = r.get("InvoiceNr", ""), r.get("CurncyCode", "")
        credit = _value(r, "InvType") == 3
        total = _value(r, "Sum4") * (-1 if credit else 1)
        flags = []
        if linked:
            flags.append(text("link"))
        else:
            if not number or ":" in number and not batch or not _valid(day):
                cannot(copies, number or r["SerNr"])
                continue
            hits = by_number[_normal(number)] if batch else bills("InvoiceNr", number)
            if hits is None:
                continue
            hits = [b for b in hits if not _value(b, "Invalid") and _normal(b.get("InvoiceNr", "")) == _normal(number)]
            ids = codes(copies) if hits else set()      # a number nobody entered needs no supplier check
            if ids is None:
                continue
            entered = [b["SerNr"] for b in hits if b.get("VECode", "").casefold() in ids]
            if entered:
                manual.append(f"{number} ({', '.join(entered)})")
                continue
            if hits:
                (others if ids else unmatched).append(number)
            count += 1
            records += len(copies)
            repeated += len(copies) > 1
            late += _valid(due) and due < today.isoformat()
            days.append(day)
            amounts[currency] += total
            if credit:
                credit_count += 1
                credits[currency] -= total
            flags.append(text("waiting"))
            if len(copies) > 1:
                flags.append(text("twice") if len(copies) == 2 else text("copies", n=len(copies)))
            if credit:
                flags.append(text("credit"))
        table.append([day, r.get("VECompName") or r.get("VECode", ""), number, total, currency, _show(due), ", ".join(flags)])

    if count:
        notes.append(text("summary", invoices=counted("invoices", count), records=counted("records", records),
                          repeated=repeated, amount=totals(language, amounts)))
        if credits:
            notes.append(text("credits", credits=counted("credit_count", credit_count), amount=totals(language, credits)))
        notes.append(text("late", n=late, day=_show(min(days)), days=(today - date.fromisoformat(min(days))).days))
    elif not pending and not unchecked:
        notes.append(text("none"))
    for key, values in (("manual", manual), ("bad_links", bad_links), ("handled", handled), ("rejected", rejected),
                        ("others", others), ("unmatched", unmatched), ("unchecked", unchecked)):
        if values:
            notes.append(text(key, n=len(values), numbers=", ".join(values)))
    if empty:
        notes.append(text("blank", n=empty))
    table.sort(key=lambda row: row[0])
    for row in table:
        row[0] = _show(row[0])
    return table, notes
