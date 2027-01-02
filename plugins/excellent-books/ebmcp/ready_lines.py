"""One line in the answer to a read that names the ready answer or the one call the AI is putting together itself.

Design: docs/superpowers/specs/2026-12-26-1.0.93-design.md, part B. Usage log of 2026-12-26: 471 direct reads against 7 searches for a
report, so a ready answer is found only where the AI looks. A wrong line costs trust: none after a read with a filter that the ready
answer cannot take, none for an answer that was run already, one line at most, each once in ten minutes. The line after reads
of one record at a time comes once, and again after ten minutes without such a read: a sign-in lasts for many chats.
"""
import json
import re
from contextlib import nullcontext
from datetime import timedelta
from functools import wraps

from . import comparisons as cmp
from . import control, customer_overview, item_overview, orders_to_invoice, payment_reminders, records, remote_catalog, what_to_pay

SECONDS = 600
_IN_A_ROW = 3
_PRIMARY = {"ORVc": "SerNr", "POVc": "SerNr", "ItemStatusVc": "Code"}
_MARKS = {"Closed", "OKFlag", "OSFlag", "ShipFlag", "PUFlag", "InvFlag", "Invalid", "DoneFlag", "InvType", "Location", "DueDate", "PlanShip", "PlanShipDate"}
_PAST = "a period that is over"            # the ready answers show the state of today
_ITEM = item_overview.ID
_GOODS = ("What is late from suppliers, what arrives when, what is already on an unconfirmed goods receipt and which sales orders wait for it, in one call: "
          f"run_report {cmp.GOODS_WAY}{{spec}}.")
_PAY = f"Which purchase invoices to pay, without those on a payment already, and with a ready payment draft, in one call: run_report {what_to_pay.ID}{{spec}}."
_STATUS = f"run_report {cmp.ORDER_STATUS}{{spec}} says for one order or all open ones what is delivered, invoiced and stuck, and why."
_ITEMS = (f"Several items in one call, one row for each: run_report {_ITEM} with spec={{items}}, up to {item_overview.MOST} items. It has the stock, what is free, "
          "open orders, what was sold in the last 30, 90 and 365 days, margin, last purchase price and sales price.")
_CUSTOMER, _SUPPLIER = {"CustCode", "CustName"}, {"VECode", "VEName"}
# (two registers read together, the filters that the answer can take, not when this was read too, the line). The first pair that fits decides.
_PAIRS = (
    ({"ORVc", "ItemStatusVc"}, _CUSTOMER | {"ArtCode", "Code", "SerNr"}, (),
     f"Orders and stock together have ready answers for all orders at once, one run_report call each: {cmp.ORDERS} (what is short, what to buy) and "
     f"{cmp.DELIVER} (what can go out today)."),
    ({"ORVc", "IVVc"}, _CUSTOMER | {"SerNr", "OrderNr"}, (), _STATUS),
    ({"ORVc", "SHVc"}, _CUSTOMER | {"SerNr", "OrderNr"}, (), _STATUS),
    ({"ORVc", "POVc"}, _SUPPLIER, ("ItemStatusVc",), _GOODS),
    ({"POVc", "PUVc"}, _SUPPLIER, (), _GOODS),
    ({"SHVc", "IVVc"}, _CUSTOMER, (),
     f"Delivered orders that are not invoiced yet, with the sum and ready invoices, in one call: run_report {orders_to_invoice.ID}{{spec}}."),
    ({"VIVc", "OPVc"}, _SUPPLIER, (), _PAY),
    ({"RetVc", "IVVc"}, {"CustCode"}, (),
     f"Returned goods without a credit note, with quantities and amounts: run_report {cmp.returns_credit.ID}{{spec}}."),
    ({"APVc", "OPVc"}, _SUPPLIER, (), _PAY),
    ({"ARVc", "IPVc"}, _CUSTOMER, (),
     f"Which customers to remind about overdue invoices, and whom not because of an unconfirmed receipt, in one call: run_report {payment_reminders.ID}{{spec}}."),
    ({"INVc", "ItemStatusVc"}, {"Code", "Name"}, ("ORVc", "POVc"), _ITEMS),
)
# Reports of Books that show what a register holds. Only without a filter other than the period.
_AS_REGISTER = {"IN/stock-list": "ItemStatusVc", "SL/sales-ledger": "ARVc", "PL/purchase-ledger": "APVc", "SO/order-journal": "ORVc", "PO/purchase-order-journal": "POVc",
                "PL/purchase-invoice-journal": "VIVc", "SL/receipt-journal": "IPVc", "PL/payment-journal": "OPVc",
                "IN/goods-receipt-journal": "PUVc", "IN/delivery-journal": "SHVc"}
_ONE_ITEM = {_ITEM: "item", cmp.ITEM_STOCK: "item", "SL/item-sales-statistics": "f1"}


def _values(condition):
    """The plain values asked for; none for a comparison, a part of a name or a span."""
    listed = condition if isinstance(condition, (list, tuple)) else [condition]
    found = [str(v).strip() for v in listed if isinstance(v, (str, int)) and not isinstance(v, bool)]
    plain = [v for v in found if v and not re.match(r"[<>=!]|contains:", v) and ":" not in v]
    return plain if len(plain) == len(listed) else []


def _past(end, days=31):
    try:
        return cmp.date.fromisoformat(str(end)[:10]) < cmp.date.today() - timedelta(days=days)
    except ValueError:
        return False


def _filters(sort, span, match, where, group_by):
    """{field: its plain values} of everything that narrows or splits a read"""
    fields = {name.partition(":")[0].strip(): [] for name in str(group_by or "").split(",") if name.strip()}
    for given in (match, where):
        fields |= {name: _values(value) for name, value in (given or {}).items()}
    if span:
        start, colon, end = str(span).strip().partition(":")
        if sort.endswith("Date") and sort not in _MARKS:
            fields |= {_PAST: []} if _past(end if colon else start) else {}
        else:
            fields[sort] = [start] if start and end in ("", start) and not (colon and not end) else []
    return fields


def _tell(seen, now, text, key=None):
    """The line, once in ten minutes, and not when its answer was run already or is switched off."""
    answers = [rid for rid in re.findall(r"MCP/[\w-]+", text) if rid in cmp.ENTRIES]
    key = key or ("told", *answers)
    lately = lambda what: now - seen.get(what, -SECONDS) < SECONDS
    if lately(key) or any(lately(("run", rid)) or control.report_refusal(cmp.ENTRIES[rid]) for rid in answers):
        return ""
    seen[key] = now
    return text


def _in_a_row(seen, source, field, values, now, period=None):
    """Consecutive single-code reads of the same source."""
    if not field or len(values) != 1:
        seen.pop("row", None)
        return []
    previous, codes = seen.get("row", (None, {}))
    codes = {code: at for code, at in codes.items() if now - at < SECONDS} if previous == (source, field, period) else {}
    codes[values[0]] = now
    if len(codes) > item_overview.MOST:
        del codes[next(iter(codes))]
    seen["row"] = (source, field, period), codes
    threshold = 2 if field == "VECode" and source in ("APVc", "VIVc", "POVc") else _IN_A_ROW
    return list(codes) if len(codes) >= threshold else []


def _line(seen, register, fields, now, hint=""):
    seen[register], seen["by", register] = now, fields
    if hint:
        return hint
    for pair, known, without, text in _PAIRS:
        if register not in pair or any(now - seen.get(reg, -SECONDS) >= SECONDS for reg in pair):
            continue
        left, right = (seen.get(("by", reg), {}) for reg in sorted(pair))
        contacts = [{k: set(v) for k, v in read.items() if v and k in _CUSTOMER | _SUPPLIER} for read in (left, right)]
        if all(contacts) and contacts[0] != contacts[1]:
            continue
        by = left | right
        if by.keys() - _MARKS - known:
            continue
        if any(now - seen.get(reg, -SECONDS) < SECONDS for reg in without):
            return ""
        if text is _ITEMS:
            if "Code" not in seen["by", "ItemStatusVc"] or not (codes := by["Code"]):       # the whole stock is another question
                return ""
            return _tell(seen, now, text.replace("{items}", _spec(item=codes[:item_overview.MOST])))
        one = {name: by[field][0] for name, field in (("customer", "CustCode"), ("supplier", "VECode")) if len(by.get(field, ())) == 1}
        return _tell(seen, now, text.replace("{spec}", " with spec=" + _spec(**one) if one else ""))
    return ""


def _spec(**given):
    return json.dumps(given, ensure_ascii=False)


def _history_hint(seen, values, now, dates):
    """A single code per read, with the same period for every item."""
    if any("," in code for code in values):
        values = []
    codes = _in_a_row(seen, "ItemHistVc", "ArtCode", values, now, dates)
    if not codes:
        return ""
    spec = _spec(item=",".join(codes), history="yes", **dates)
    return _tell(seen, now, f"Compare stock with item history in one call: run_report {cmp.ITEM_STOCK} with spec={spec}.")


def posting_call(sort, span, where, *, match=None, group_by=None, example=False):
    if group_by or (match or {}).keys() & (where or {}).keys():
        return ""
    spec = {}
    conditions = {}
    for field, value in {**(match or {}), **(where or {})}.items():
        if field == "AccNumber" and 0 < len(codes := _values(value)) <= 10:
            spec["account"] = codes[0] if len(codes) == 1 else codes
        elif field in ("Text", "Stext") and isinstance(value, str) and "text" not in spec:
            text = value.removeprefix("contains:").removeprefix("=").strip()
            if not text or text.startswith(("!", "<", ">", "=")):
                return ""
            spec["text"] = text
            conditions["Text"] = value
        elif field in ("DebVal", "CredVal") and "amount" not in spec:
            spec["amount"] = str(value).removeprefix("=")
            if not spec["amount"].strip():
                return ""
            conditions["Debit" if field == "DebVal" else "Credit"] = value
        else:
            return ""
    if not spec:
        if not example:
            return ""
        spec["account"] = "4010"
    if span:
        if sort != "TransDate":
            return ""
        start, sep, end = span.partition(":")
        spec.update({"from": start, "until": end if sep else start})
    try:
        cmp.postings._options(spec, cmp.date.today())
    except (ValueError, TypeError, ArithmeticError):
        return ""
    filters = f", where={_spec(**conditions)}" if conditions else ""
    return (f'For posting lines use run_report("{cmp.postings.ID}", spec={_spec(**spec)}{filters}). '
            'If reports are unavailable, read TRVc with find_records one month at a time.')


def _single_key(session, register, codes, now):
    # Hosted company sessions share a sign-in. Only the counts belong to the root.
    seen = getattr(session, "_root", session).read_lately
    key = ("single", register)
    count, last = seen.get(key, (0, now))
    count = 1 if now - last >= SECONDS else count + 1
    seen[key] = count, now
    if count != _IN_A_ROW:
        return ""
    if register == "ORVc":
        doc = remote_catalog.report("SO/order-status")
        if not doc or control.report_refusal(doc):
            return ""
        return ('For neighbouring orders, run_report SO/order-status with spec={"f1": "first:last"} gives quantities '
                'and stock. It prints deliveries and invoices only for one order.')
    if register == "POVc":
        line = f"To see what to buy for open sales orders by supplier, run_report {cmp.ORDERS}."
    else:
        spec = " with spec=" + _spec(item=codes) if codes else " with item set to a list of codes"
        line = f"For stock and free quantities of several items, run_report {_ITEM}{spec}."
    return _tell(session.read_lately, now, line, key=("hint", register))


def _one_hint(fn):
    """A read and a report can finish together and both see the same untold hint."""
    @wraps(fn)
    def update(session, *args, **kwargs):
        with getattr(getattr(session, "_root", session), "_hint_lock", nullcontext()):
            return fn(session, *args, **kwargs)
    return update


@_one_hint
def after_records(session, register, sort, span, match, where, group_by, sums, now, reads=1, *, rows=True):
    """After find_records. Four customers' AIs read orders and stock record by record, 14 calls a question."""
    seen = getattr(session, "read_lately", None)
    if seen is None:
        return ""
    single = (register in _PRIMARY and sort == _PRIMARY[register] and str(span or "").strip()
              and ":" not in str(span) and not (match or where or group_by or sums))
    if single and not rows:
        return ""
    fields = _filters(sort or "", span, match, where, group_by)
    field, values = next(iter(fields.items())) if len(fields) == 1 else ("", [])
    if register == "ItemHistVc" and field == "ArtCode" and not (group_by or sums or (span and sort != field)):
        return _history_hint(seen, values if rows else [], now, {})
    # Contact names only need an equality check for pairs. Never keep them in the session.
    names = {k for k in fields if k.casefold() in ("custname", "vename") or (register.casefold() == "cuvc" and k.casefold() == "name")}
    if names:
        fields = {k: list(map(hash, v)) if k in names else v for k, v in fields.items()}
        field = ""
    period = (sort, span) if span and sort and sort.endswith("Date") else None
    if not single and field == _PRIMARY.get(register):
        field = ""  # A filter or span must not feed the consecutive-code hint either.
    codes = _in_a_row(seen, register, "" if field in _MARKS or field == _PAST else field, values, now, period)
    if single:
        return _line(seen, register, fields, now, _single_key(session, register, codes, now))
    if (register, field) in (("PIVc", "ItemCode"), ("PLVc", "ArtCode")) and len(values) == 1 and not (group_by or sums):
        return _tell(seen, now, f"{cmp.item_prices.text('en', 'hint')}: run_report {cmp.item_prices.ID} with spec={_spec(item=values[0])}.")
    if register == "TRVc" and reads > 1 and (call := posting_call(sort, span, where, match=match, group_by=group_by)):
        return _tell(seen, now, call)
    if line := _line(seen, register, fields, now):
        return line
    if not codes or register.casefold() in records._NEEDS_RANGE_FOLDED:
        return ""
    if (register, field) in (("ItemStatusVc", "Code"), ("ItemHistVc", "ArtCode")):         # stock or sales of some items
        return _tell(seen, now, _ITEMS.replace("{items}", _spec(item=codes)))
    lead = "Several codes in one call, not one call for each: "
    if not period and field == "VECode" and register in ("VIVc", "APVc", "POVc"):
        hint = f"Purchases, unpaid purchase invoices and orders together: run_report {cmp.supplier_overview.ID} with spec={_spec(supplier=codes)}."
        if not sums:
            return _tell(seen, now, hint)
        lead = hint + " For these sums: "
    if field == "CustCode" and register in ("IVVc", "ARVc", "ORVc"):
        hint = f"Sales, open invoices and orders together: run_report {customer_overview.ID} with spec={_spec(customer=codes)}."
        if not sums:
            return _tell(seen, now, hint)
        lead = hint + " For these sums: "
    order = f"sort={json.dumps(sort)}, " if sort == field or period else ""
    dates = f"range={json.dumps(span)}, " if period else ""
    return _tell(seen, now, lead + "find_records with "
                            f"register={json.dumps(register)}, {order}{dates}where={_spec(**{field: codes})}"
                            + (f", sum={json.dumps(sums)}, group_by={json.dumps(field)}" if sums else "") + ("." if period else " and no range."),
                 ("told", register))


@_one_hint
def after_report(session, rid, spec, rows, now):
    """After run_report, with or without rows"""
    seen = getattr(session, "read_lately", None)
    if seen is None:
        return rows and cmp.AFTER.get(rid, "")
    if rid in cmp.ENTRIES:
        seen["run", rid] = now
    if rid == "IN/item-history":
        dates = {key: spec[key] for key in ("sStartDate", "sEndDate") if spec.get(key)}
        single = rows and all(key in dates or key == "f1" or value in ("", None) for key, value in spec.items())
        return _history_hint(seen, _values(spec.get("f1")) if single else [], now, dates)
    field = _ONE_ITEM.get(rid, "")
    if field and any(k not in (field, "sStartDate", "sEndDate") and v not in ("", None) and (k, v) != ("history", "no") for k, v in spec.items()):
        field = ""
    if field and ("sStartDate" in spec or "sEndDate" in spec):
        today = cmp.date.today()
        starts = {(today - timedelta(days=n - 1)).isoformat() for n in item_overview._TABLE_PERIODS}
        if spec.get("sStartDate") not in starts or spec.get("sEndDate") != today.isoformat():
            field = ""
    codes = _in_a_row(seen, rid, field, _values(spec.get(field)), now)
    if codes and rows:
        seen.pop(("run", _ITEM), None)         # it was run for one item each time
        return _tell(seen, now, _ITEMS.replace("{items}", _spec(item=codes)))
    if rid in cmp.AFTER and rows:
        return _tell(seen, now, cmp.AFTER[rid])
    if rid in _AS_REGISTER:
        given = {name: [] for name, value in spec.items() if value not in ("", None) and not name.startswith(("flags", "sStartDate", "sEndDate", "d1", "ArtMode", "Language"))}
        return _line(seen, _AS_REGISTER[rid], given | ({_PAST: []} if _past(spec.get("sEndDate") or spec.get("d1")) else {}), now)
    return ""
