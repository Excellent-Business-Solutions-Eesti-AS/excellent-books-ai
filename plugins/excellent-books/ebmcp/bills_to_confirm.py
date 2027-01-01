"""Which purchase invoices are not confirmed, and the ready call that confirms them with one yes.

Design: docs/superpowers/specs/2026-12-26-1.0.91-design.md, part A. An invoice that Books would refuse (measured, write recipes
section 24) or that has a warning in the preview has a remark here and is not in the ready call.
"""
import re
from collections import Counter
from datetime import date
from functools import partial

from . import approvals, changes, records, reports
from .comparison_texts import amount_text, say
from .ledger_check import _value
from .preview_texts import label, message, render
from .year_check import _read, _show, _valid, date_warnings, time_limit

ID = "MCP/purchase-invoices-to-confirm"
_READY = 10             # invoices in one call (changes.MAX_RECORDS)
_NUMBER_SECONDS = 20    # for the numbers of the suppliers: one read for each invoice of the ready call
_SHOWN = ("SerNr", "VECode", "VEName", "InvoiceNr", "InvDate", "TransDate", "DueDate", "PayVal", "CurncyCode")

_BILLS = (r"((purchase|supplier|vendor)('?s'?)? (invoices|bills)|bills|invoices (from|of) (our |the )?(suppliers|vendors)|ostuarve\w*|"
          r"ostupoole\w* (?:\w+ ){0,2}arve\w*|arve\w*\b.*\bostupoole\w*|"
          r"(tarnija|hankija)(te|d|tel)? arve\w*)")
_WAITS = (r"(unconfirmed|unapproved|(not|never|isn't|aren't) (yet )?(been )?(confirmed|approved|ok'?d)|without (an? )?(approval|confirmation|ok)|"
          r"(wait\w*|ready|still|need\w*|left|have) (for |to )?(be )?(confirm\w*|approv\w*)|(can|may|should|must|could) (i|we|be) (now |safely )?(confirm\w*|approv\w*)|"
          r"kinnitamata|kinnitada|kinnitamist|kinnitamiseks|(pole|ei ole) (veel )?kinnitatud|kinnitatud (pole|ei ole))")
_DO = r"^(please |now |palun )*(confirm|approve|kinnita|kinnitame)\b.*"
_GO = rf"^(?=.*\b{_BILLS}\b)(?=.*\b{_WAITS}(?!\w))|{_DO}\b{_BILLS}\b"
_OTHER = (r"\b(how (do|to|can|does|should)|why|who|where|payments?|paid|unpaid|due|overdue|orders?|sales|customers?|receipts?|e-?invoices?|journal|credit notes?|"
          r"vat|accruals?|deliver\w+|prices?|(invoice|bill) (no\.? ?|nr\.? ?)?\d+|"
          r"kuidas|miks|kes|kus|tasumi\w*|tasumata|maksmata|maksetähta\w*|tellimus\w*|müügi\w*|klien\w*|laosissetulek\w*|e-arve\w*|päevaraamat\w*|kreeditarve\w*|"
          r"käibemaks\w*|periodiseeri\w*|lähetus\w*|ostuarvet? (nr\.? ?)?\d+)\b")


def matches(question, keywords):
    text, own = (part.casefold().replace("’", "'") for part in (f"{question or ''} {keywords or ''}", question or keywords or ""))
    return any(re.search(_GO, part) for part in (text, (keywords or "").casefold())) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.bills." + key, **values)


def entry(make, rid):
    spec = {key: dict(type="string", label=" / ".join(say(lang, name) for lang in ("en", "et")))
            for key, name in (("month", "cmp.bills.spec.month"), ("supplier", "cmp.pay.spec.supplier"))}
    doc = make(rid, "modPL", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), _GO, spec)
    doc["verified"]["spec"] = {}
    return doc


def excel_spec(field, value, language):
    return say(language, "cmp.bills.spec.month" if field == "month" else "cmp.pay.spec.supplier"), value


def headings(language, spec):
    """The words of the preview: the person sees the same invoice twice."""
    return [*(label("VIVc", field, language) for field in _SHOWN), say(language, "cmp.lasts.remark")]


def check_spec(spec, language, today):
    if "month" in spec:
        month = str(spec["month"])
        try:
            if not re.fullmatch("[0-9]{4}-[0-9]{2}", month):
                raise ValueError
            date.fromisoformat(month + "-01")
        except ValueError:
            raise reports.SpecError(_text(language, "bad_month")) from None


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    title, unread = text("name"), []

    def read(register, fields, span=None, codes=None, name=None):
        rows = _read(reader, register, fields, {}, language, hr_gate, span, codes=codes, filters={},
                     record_cap=records.READ_CAP if register == "VIVc" else None)
        if rows is None:
            unread.append(say(language, name or "cmp.wait." + register))
        return rows

    month, supplier = str(spec.get("month", "")), str(spec.get("supplier", "")).strip().casefold()
    if month:
        title += ": " + _show(month)
    found = read("VIVc", "OKFlag SerNr VECode VEName InvoiceNr InvDate TransDate DueDate PayVal CurncyCode InvType Invalid", "0:0")
    if found is None:
        return title, [], [text("unreadable")]
    found = [r for r in found if r.get("SerNr") and r.get("Invalid", "0") in ("", "0") and r.get("OKFlag", "0") in ("", "0")]
    bills = [r for r in found if (r.get("TransDate") or r.get("InvDate", "")).startswith(month)
             and (not supplier or r.get("VECode", "").casefold() == supplier)]
    if not bills:
        return title, [], [text("none")]

    calendar = read("YearBlock", "StartDate EndDate", name="cmp.year.menu.years")
    locks = read("DBLockBlock", "PLLock", name="cmp.year.menu.locking")
    cards = {r.get("Code", ""): r for r in read("CUVc", "Code OnHoldFlag blockedFlag RegNr1 VATNr", codes={r["VECode"] for r in bills if r.get("VECode")}) or []}
    same = {}
    for r in found:                     # two that wait can have one number: both are named, whatever the person asked for
        same.setdefault(r.get("InvoiceNr", "").strip().casefold(), []).append(r)

    def card(code):
        return cards.get(changes.own_letters(cards, code), {})

    def company(code):
        return {(k, card(code)[k].casefold()) for k in ("RegNr1", "VATNr") if card(code).get(k)}

    remarks, dated = {}, {}
    for r in bills:
        day, own = r.get("TransDate") or r.get("InvDate", ""), card(r.get("VECode", ""))
        if day not in dated:
            dated[day] = date_warnings("VIVc", day, True, calendar, locks) if _valid(day) else []
        more = [render(w, language) for w in dated[day]]
        more += [say(language, "cmp.confirm." + key) for flag, key in (("blockedFlag", "closed"), ("OnHoldFlag", "hold"))
                 if own.get(flag, "0") not in ("", "0")]
        if not _value(r, "PayVal"):
            more.append(text("zero"))
        number, code = r.get("InvoiceNr", "").strip(), r.get("VECode", "").casefold()
        for other in same[number.casefold()] if number and code else []:
            contact = other.get("VECode", "")
            if other is r:
                continue
            if contact.casefold() == code:
                more.append(render(message("bill_exists", invoice=other["SerNr"], number=number), language))
            elif company(r["VECode"]) & company(contact):
                more.append(render(message("bill_contact", invoice=other["SerNr"], number=number, contact=contact), language))
        remarks[r["SerNr"]] = more

    bills.sort(key=lambda r: (r.get("TransDate") or r.get("InvDate", ""), int(r["SerNr"]) if r["SerNr"].isdecimal() else 0))
    good, ready = [r for r in bills if not remarks[r["SerNr"]]], []
    with time_limit(reader, _NUMBER_SECONDS):       # against the confirmed invoices too, only as many as one call takes
        for r in good:
            if len(ready) == _READY or unread:
                break
            more = [render(w, language) for w in changes.bill_warnings(read, r, r["SerNr"])]
            remarks[r["SerNr"]] = more
            if not more and not unread:
                ready.append(r["SerNr"])
        # Check only the candidates of this call. Do not fill gaps by scanning more invoices.
        can_plan = not unread and not changes.vivc_build_reason("VIVc", reader.session.system_version, reader.session)
        if ready and can_plan:
            rules = approvals.rules(reader.session, "VIVc") if reader.remaining() > 0 else None
            if rules is None or any(r.get("Closed", "0") == "0" for r in rules):
                candidates, ready = ready, []
                for number in candidates:
                    state = (approvals.checked_state(reader.session, "VIVc", number)
                             if reader.remaining() > 0 else "unknown")
                    if state in ("approved", "not_required"):
                        ready.append(number)
                    else:
                        remarks[number].append(render(message("approval." + state), language))
    left = sum(not remarks[r["SerNr"]] for r in bills)
    if can_plan:
        reader.confirmations = calls(ready, left, language)

    sums = Counter()
    rows = []
    for r in sorted(bills, key=lambda r: bool(remarks[r["SerNr"]])):
        total = _value(r, "PayVal") * (-1 if r.get("InvType") == "3" else 1)        # Books keeps the total of a credit note positive
        sums[r.get("CurncyCode", "")] += total
        rows.append((*(float(total) if f == "PayVal" else r.get(f, "") for f in _SHOWN), "; ".join(remarks[r["SerNr"]])))
    notes = [text("sum", n=len(bills), amount=", ".join(f"{amount_text(language, v)} {k}".rstrip() for k, v in sorted(sums.items(), key=lambda s: -abs(s[1]))))]
    if len(bills) > left:
        notes.append(text("look", n=len(bills) - left))
    if unread:
        notes.append(say(language, "cmp.deliver.unread", names=", ".join(dict.fromkeys(unread))))
    elif left > len(ready):
        notes.append(text("reach", n=len(ready)))
    return title, rows, notes


def calls(numbers, left, language):
    """One plan_record_change call that confirms these purchase invoices, the oldest first."""
    if not numbers:
        return None
    records = [dict(record_id=n, fields={"OKFlag": "1"}) for n in numbers]
    why = ("One plan_record_change call that confirms " + ("these purchase invoices" if len(records) > 1 else "this purchase invoice")
           + ". Make it only when the person wants to confirm" + (" them. One approval covers all of them. For fewer invoices leave out records."
                                                                  if len(records) > 1 else " it.")
           + " Invoices with a remark are not in the call.")
    if left > len(numbers):
        why += f" These are the oldest {len(numbers)} of {left}. When they are confirmed, run this answer again for the next."
    return dict(why=why, calls=[dict(register="VIVc", **({"records": records} if len(records) > 1 else records[0]), language=language)])
