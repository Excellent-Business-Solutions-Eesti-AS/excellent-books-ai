"""Goods receipts that exist and wait for confirmation: what the preview checks, what is read back, and the ready call.

Measured on Books 1381: docs/2026-11-16-write-recipes.md, section 26. The reasons why Books refuses a receipt are those of confirm_check.
"""
from collections import Counter
from datetime import date, timedelta
from types import SimpleNamespace

from . import confirm_check, control, erp, receipt_warnings, records, year_check
from .ledger_check import _value
from .preview_texts import message

_PLAN_SECONDS = 25      # for the checks of all receipts of one plan. What could not be checked is said.
_READY_SECONDS = 3      # a ready call is an extra of an answer
_ASKED_SECONDS = 12     # the person asked for the goods receipts themselves
_READY_DAYS = 31        # Old drafts must not take all three seconds and hide today's goods.
_READY = 10             # receipts in one call (changes.MAX_RECORDS)
_ALL_CHECKS = ("contact", "items", "order", "settings", "history")


def reader(session, seconds=_PLAN_SECONDS):
    """One reader for all receipts of a plan: a card, an order or a setting is read once."""
    from . import comparisons

    shared = comparisons._Reader(session, records._now(), seconds=seconds)
    shared.kept, shared.shared, shared.settings, shared.dated = {}, {}, None, {}
    return shared


def _look(shared, number, today, hr_gate=lambda **_: None):
    """What confirm_check knows about this receipt, or None. The reasons are in English: only a refused plan says them."""
    try:
        seen = confirm_check.check(shared, {"document": "receipt", "number": number}, "en", hr_gate, today)
    except (erp.SignInAgain, erp.CompanyAccessError, erp.RestApiNotAllowed, control.Stopped):
        raise
    except Exception:
        return None
    return None if seen["stop"] else seen


def _free(seen):
    """Stocked items that come in without a price."""
    return list(dict.fromkeys(r["ArtCode"] for r in seen["goods"] if seen["items"].get(r["ArtCode"], {}).get("ItemType") == "1"
                              and _value(r, "Quant") > 0 and not _value(r, "UPrice")))


def add_checks(session, draft, shared) -> None:
    """All that is known about this confirmation goes into the preview. A known refusal refuses the plan, with every reason."""
    from .changes import ChangeError

    number, day = draft.payload["record_id"], draft.payload["document_header"].get("TransDate", "")
    seen = _look(shared, number, date.today())
    # Receiving more than ordered is only read from the setting and was not measured, so it is a warning.
    stops = [f for f in seen["found"] if f[4] != "over_receipt"] if seen else []
    if day not in shared.dated:
        shared.dated[day] = year_check._optional(session, "YearBlock", "StartDate EndDate")
    calendar = shared.dated[day]
    if calendar and year_check._valid(day) and not year_check._active(calendar, day):
        stops.append(("The date is outside the company's fiscal years", year_check._show(day), "Check the date or add the fiscal year."))
    if stops:
        raise ChangeError("Excellent Books would not confirm goods receipt %s. %s Leave this receipt out, or solve it in Excellent Books first. "
                          "Nothing was planned." % (number, " ".join(f"{why} ({where}). {do}" for why, where, do, *_ in stops)))
    if shared.settings is None:
        settings = year_check.stock_settings(session)
        shared.settings = settings, year_check.delivery_warnings(session, settings)
    settings, deliveries = shared.settings
    warnings = deliveries + receipt_warnings.future(settings, day, deliveries)
    if seen:
        orders = {}
        for order, *over in seen["over"]:
            orders.setdefault(order, []).append(over)
        for order, over in orders.items():
            warnings += receipt_warnings.over_order(SimpleNamespace(number=order), over)
        if seen["found"]:
            warnings.append(message("receipt_over_setting"))
        if free := _free(seen):
            warnings.append(message("receipt_price_zero", codes=free))
    unread = list(seen["unread"] if seen else _ALL_CHECKS)
    if calendar is None:
        unread.append("years")
    if unread:
        warnings.append(message("receipt_unchecked", checks=unread))
    # Keep the company's approval warning alongside the stock checks.
    warnings += [w for w in draft.preview.pop("warnings", ()) if w.get("msg", "").startswith("approval.")]
    if warnings:
        draft.preview["warnings"] = warnings
    draft.preview["warning"] = message("receipt_approval")
    # Books keeps the stock in date order: after a later receipt of the same item an earlier one is refused.
    draft.payload["date_order"] = settings is None or settings.get("Chronology") in ("1", "2")


def age(payload):
    """The oldest first, so that a later receipt does not stop an earlier one."""
    number = payload["record_id"]
    return payload["document_header"].get("TransDate", ""), int(number) if number.isdigit() else 0


def add_stock(session, payload, result) -> None:
    """What this receipt itself brought into stock. OKFlag is the proof of the confirmation, this is what the person asks for."""
    number, day = payload["record_id"], payload["document_header"].get("TransDate", "")
    rows = year_check._optional(session, "ItemHistVc", "TransDate FileName TransNr ArtCode Location Qty StockAffectf",
                                period=f"{day}:{day}", filters={"filter.TransNr": number}, record_cap=records.READ_CAP) if day else None
    moved = Counter()
    try:
        for r in rows:
            if r.get("FileName") == "PUVc" and r.get("TransNr") == number and r.get("StockAffectf") == "1":
                moved[r.get("ArtCode", ""), r.get("Location", "")] += _value(r, "Qty")
    except Exception:                   # not read, or not a number: the receipt is confirmed all the same
        result["stock_note"] = "The stock could not be read back. Look at the item in Excellent Books."
        return
    result["into_stock"] = [dict(item=item, warehouse=place, quantity=receipt_warnings._plain(q)) for (item, place), q in moved.items()]


def ready(answer, found, language, hr_gate, today, seconds=_READY_SECONDS):
    """The call that confirms these receipts: found = [(date, number)]. Only receipts dated today or earlier for which nothing
    speaks against the confirmation, as far as the time for this extra goes."""
    first, last = (today - timedelta(days=_READY_DAYS)).isoformat(), today.isoformat()
    due = {(day, int(n)) for day, n in found if year_check._valid(day) and day <= last and str(n).isdigit()}
    recent = sorted(pair for pair in due if pair[0] >= first)
    if not recent or answer.brief:         # one topic of many shows no ready call: no time for the checks
        return None
    older, left = len(due) - len(recent), len(due)
    shared, numbers = reader(answer.session, min(seconds, answer.remaining())), []
    calendar = year_check._optional(answer.session, "YearBlock", "StartDate EndDate")
    for _, number in recent:
        if len(numbers) == _READY or shared.remaining() <= 0:
            break
        seen = _look(shared, str(number), today, hr_gate)
        day = seen and seen["head"].get("TransDate")
        if not year_check._valid(day):
            continue
        if day > last:
            left -= 1
            continue
        if day < first or year_check.date_warnings("PUVc", day, True, calendar, None):
            continue
        if not seen["found"] and not seen["over"] and seen["goods"] and set(seen["unread"]) <= {"earlier"} and not _free(seen):
            numbers.append((day, number))
            left -= 1
    if not numbers:
        return None
    batch = [dict(record_id=str(n), fields={"OKFlag": "1"}) for _, n in sorted(numbers)]
    many = len(batch) > 1
    why = ("One plan_record_change call that confirms " + ("these goods receipts" if many else "this goods receipt")
           + ". Make it only when the goods have really arrived: ask the person. After the approval the goods are in stock."
           + (" One approval covers all of them. For fewer receipts leave out records." if many else ""))
    if left:
        why += (f" {left} more unconfirmed goods receipts dated today or earlier are not in the call." if left > 1 else
                " 1 more unconfirmed goods receipt dated today or earlier is not in the call.")
        if older:
            why += f" Receipts older than {_READY_DAYS} days were not checked."
        if left > older:
            why += " Some need a look first, or there was no time to check them."
        why += " After this call run this answer again."
    return dict(why=why, calls=[dict(register="PUVc", **({"records": batch} if many else batch[0]), language=language)])
