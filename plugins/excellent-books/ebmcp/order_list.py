"""Documents and amounts for the sales order overview. Stages stay on the order."""
from collections import Counter, defaultdict
from decimal import Decimal
from functools import partial

from . import purchase_rises, records
from .comparison_texts import amount_text, plural, say
from .ledger_check import _value
from .order_documents import Unread, collective, grouped, parts_by_order
from .year_check import _read, time_limit

DOCUMENT_LIMIT = 2000
_EXTRA = " CustCode Sum1 Sum3 InclVAT CurncyCode"
_INVOICE = "SerNr InvDate InvType OKFlag Invalid" + _EXTRA
_LINES = "ArtCode OrdNr OrdRow Quant Sum VATCode stp"


def headings(language):
    return [say(language, "cmp." + k) for k in ("quote.customer_code", "returns.amount", "pay.currency", "status.deliveries",
                                                 "status.invoices", "list.billed", "list.unpaid")]


def note_numbers(language, numbers):
    shown = ", ".join(sorted(numbers, key=int)[:10])
    if len(numbers) > 10:
        return plural(language, "cmp.orders.more", len(numbers) - 10, numbers=shown)
    return shown


def _net(h):
    return _value(h, "Sum1") - (_value(h, "Sum3") if records._inclusive(h) else 0)


def _share(rows, part, rates):
    h = rows[0]
    if not records._inclusive(h) or not _value(h, "Sum3"):
        return sum(_value(r, "Sum") for r in part)
    if len({r.get("VATCode") for r in rows if _value(r, "Sum")}) == 1 and _value(h, "Sum1"):
        return round(sum(_value(r, "Sum") for r in part) * _net(h) / _value(h, "Sum1"), 2)
    total = Decimal(0)
    for r in part:
        if _value(r, "Sum"):
            factor = purchase_rises.vat_factor(r.get("VATCode"), h.get("InvDate", ""), rates())
            if not factor:
                return None
            total += _value(r, "Sum") * factor.denominator / factor.numerator
    return round(total, 2)


def _credit_parts(original, credit):
    """Use every order on the original invoice, even outside the selection."""
    owners, parts, unclear = defaultdict(set), defaultdict(list), set()
    for r in original:
        if r.get("ArtCode") and r.get("OrdNr") not in (None, "", "0"):
            owners[r["ArtCode"]].add(r["OrdNr"])
    all_orders = set().union(*owners.values())
    for r in credit:
        if not r.get("ArtCode") and not _value(r, "Sum"):
            continue
        linked = owners.get(r.get("ArtCode")) or all_orders
        if len(linked) == 1:
            parts[next(iter(linked))].append(r)
        else:
            unclear.update(linked)
    if not parts and not unclear:
        unclear = all_orders
    return parts, unclear


def details(reader, orders, language, hr_gate, today, types):
    if not orders:
        return [], {}
    skip = len(orders) > DOCUMENT_LIMIT
    notes = [say(language, "cmp.list.limit")] if skip else []
    to_check = [] if skip else orders
    headers = {o["n"]: o["h"] for o in to_check}
    failures = defaultdict(set)
    word = partial(say, language)

    def read(key, reg, fields, span=None, lines="", filters=None):
        rows = _read(reader, reg, fields, {}, language, hr_gate, span, lines=lines, filters=filters or {})
        if rows is None or ("SerNr" in fields and any(not (r[0] if lines else r).get("SerNr", "").isdecimal() for r in rows)):
            raise Unread(key)
        return rows

    several = partial(grouped, read, language)

    def matches(h, n, *, invoice=True):
        order = headers[n]
        return (h.get("Invalid") != "1" and h.get("CustCode")
                and (h["CustCode"] == order.get("CustCode")
                     or invoice and h["CustCode"] == order.get("InvoiceToCode")))

    def label(h, kind):
        number = h["SerNr"]
        if kind not in ("delivery", "invoice"):
            number = word("cmp.order." + kind) + " " + number
        if h.get("OKFlag") != "1":
            number += " (" + word("cmp.order.draft") + ")"
        return number

    deliveries = defaultdict(list)
    for reg, key, kind, message in (("SHVc", "OrderNr", "delivery", "twice.read_deliveries"),
                                    ("RetVc", "OrdNr", "return", "twice.read_returns")):
        for h in several(message, reg, key + " SerNr CustCode OKFlag Invalid", headers, failed=failures[message]):
            if matches(h, h[key], invoice=False):
                deliveries[h[key]].append(label(h, kind))

    documents, owners = defaultdict(dict), defaultdict(set)
    billed, drafts = defaultdict(Counter), defaultdict(Counter)
    shared, split_credits = set(), set()

    def collect(documents_read, wanted=None):
        for rows in documents_read:
            h = rows[0]
            serial, kind = h["SerNr"], types.get(h.get("InvType"), "other")
            sale = kind in ("invoice", "cash")
            if wanted is not None and not sale:
                continue
            parts = parts_by_order(rows, wanted is None)
            targets = parts.keys() & wanted.keys() if wanted is not None else [h["OrderNr"]]
            for n in targets:
                if not matches(h, n) or serial in documents[n]:
                    continue
                part = parts.get(n, [])
                if sale:
                    if not part:
                        continue
                    owners[serial].add(n)
                    if any(k not in (None, "", "0", n) for k in parts):
                        shared.add(serial)
                    quantities = billed[n] if h.get("OKFlag") == "1" else drafts[n]
                    for r in part:
                        if r.get("ArtCode") and r.get("stp", "1") in ("1", "32"):
                            quantities[r.get("OrdRow") or "0"] += _value(r, "Quant")
                documents[n][serial] = kind, rows, part

    invoice_key = "twice.read_invoices"
    collect(several(invoice_key, "IVVc", "OrderNr CredInv " + _INVOICE, headers, _LINES, failures[invoice_key]))

    items = {o["n"]: o["items"] for o in to_check if o["n"] not in failures[invoice_key]}

    def gap(n):
        # Books counts a draft invoice as invoiced too (26 of 27 demo orders, 2027-01-02).
        return any(r["inv"] > billed[n][str(r["i"])] + drafts[n][str(r["i"])] for r in items[n])

    # Search the gaps first, then deliveries with zero invoiced.
    missing = {n for n in items if gap(n)}
    candidates = {n: headers[n] for n in items if n in missing or
                  (not billed[n] and not drafts[n] and any(r["done"] for r in items[n]))}
    priority = {n: (n in missing, h.get("OrdDate", ""), int(n)) for n, h in candidates.items()}
    unread = set()

    def share():
        return time_limit(reader, reader.remaining() / 2)

    with share():       # Leave time for the credit notes and the balances.
        collective(read, collect, candidates, priority, today, _LINES, " CredInv" + _EXTRA, unread,
                   lambda n: gap(n) or not billed[n] and not drafts[n], missing, share)
    # Where Books itself counts nothing as invoiced, no invoice found means 0.
    missing = {n for n in missing if gap(n)}
    failures[invoice_key] |= unread & missing
    missing -= unread
    if waiting := {serial for docs in documents.values() for serial, (kind, rows, _) in docs.items()
                   if kind in ("invoice", "cash") and rows[0].get("OKFlag") != "1"}:
        notes.append(plural(language, "cmp.order.draft", len(waiting), numbers=note_numbers(language, waiting))
                     + " " + word("cmp.list.drafts"))
    if missing:
        notes.append(word("cmp.returns.missing") + " (" + note_numbers(language, missing) + ").")

    failed = set()
    for rows in several("change.check_credits", "IVVc", "CredInv OrderNr " + _INVOICE, owners, _LINES, failed):
        h = rows[0]
        if h.get("InvType") != "3":
            continue
        original, serial = h["CredInv"], h["SerNr"]
        if original in shared:
            owner = next(iter(owners[original]))
            parts, unclear = _credit_parts(documents[owner][original][1], rows)
            if len(parts.keys() | unclear) > 1:
                split_credits.add(serial)
        for n in owners[original]:
            if not matches(h, n):
                continue
            if original in shared:
                # A header link may already have added the entire credit to this order.
                if n not in parts and n not in unclear:
                    documents[n].pop(serial, None)
                    continue
                if n in unclear and h.get("OKFlag") == "1":
                    failures["list.billed"].add(n)
            documents[n][serial] = "credit", rows, parts.get(n, []) if original in shared else []
    for serial in failed:
        failures["change.check_credits"].update(owners[serial])

    base = None

    def currency_code(row, field="CurncyCode"):
        nonlocal base
        if code := row.get(field):
            return code
        if base is None:
            block = _read(reader, "BaseCurBlock", "BaseCur1", {}, language, hr_gate)
            base = block[0].get("BaseCur1", "") if block else ""
        return base

    by_invoice = defaultdict(set)
    for n, docs in documents.items():
        for serial, (_, rows, _) in docs.items():
            if rows[0].get("OKFlag") == "1":
                by_invoice[serial].add(n)
    balances, failed = Counter(), set()
    for r in several("list.unpaid", "ARVc", "InvoiceNr RVal ARCurncyCode", by_invoice, failed=failed):
        serial = r["InvoiceNr"]
        for n in by_invoice[serial]:
            if currency_code(r, "ARCurncyCode") != currency_code(headers[n]):
                failures["list.unpaid"].add(n)
        balances[serial] += _value(r, "RVal")
    for serial in failed:
        failures["list.unpaid"].update(by_invoice[serial])

    rates = None

    def vat_rates():
        nonlocal rates
        if rates is None:
            rates = _read(reader, "VATCodeBlock", purchase_rises.VAT_FIELDS, {}, language, hr_gate) or []
        return rates

    amounts, discrepancies = {}, set()
    for o in orders:
        n, h = o["n"], o["h"]
        currency, amount = currency_code(h), _net(h)
        o["details"] = [h.get("CustCode", ""), float(amount), currency]
        if skip:
            o["details"].extend(["", "", "", ""])
            amounts[n] = currency, amount, None, None
            continue
        shipped = "" if n in failures["twice.read_deliveries"] or n in failures["twice.read_returns"] else ", ".join(deliveries[n])
        invoices, invoiced, unpaid = [], Decimal(0), {}
        confirmed = credited = False
        for serial, (kind, rows, part) in documents[n].items():
            doc = rows[0]
            invoices.append(label(doc, kind))
            if doc.get("OKFlag") != "1":
                continue
            if kind in ("invoice", "cash"):
                confirmed = True
            credited |= kind == "credit"
            if currency_code(doc) != currency:
                failures["list.currency"].add(n)
                continue
            unpaid[serial] = balances[serial]
            if kind in ("invoice", "cash", "credit"):
                value = _share(rows, part, vat_rates) if serial in shared or serial in split_credits else _net(doc)
                if value is None:
                    failures["list.billed"].add(n)
                else:
                    invoiced += -value if kind == "credit" else value
        unknown = n in failures[invoice_key] or n in failures["change.check_credits"]
        incomplete = unknown or n in missing or n in failures["list.currency"]
        no_amount = incomplete or n in failures["list.billed"]
        no_balance = incomplete or n in failures["list.unpaid"]
        amounts[n] = currency, amount, None if no_amount else invoiced, None if no_balance else unpaid
        o["details"].extend([shipped, "" if unknown else ", ".join(invoices),
                             "" if no_amount else float(invoiced), "" if no_balance else float(sum(unpaid.values()))])
        # After a credit note the counter can rightly be zero again.
        if o["invoice"] == "zero" and confirmed and not credited and not unknown:
            discrepancies.add(n)
            o["counter_mismatch"] = True

    if discrepancies:
        notes.append(word("cmp.list.counter", numbers=note_numbers(language, discrepancies)))
    if shared:
        notes.append(word("cmp.list.collective", numbers=note_numbers(language, shared)))
    for key, numbers in failures.items():
        if numbers:
            notes.append(word("cmp.list.failed", what=word("cmp." + key), numbers=note_numbers(language, numbers)))
    return notes, amounts


def totals(language, selected):
    """Count a shared balance once across all matching orders, including undisplayed rows."""
    notes, totals, counted, left_out = [], defaultdict(Counter), set(), 0
    word = partial(say, language)
    for currency, amount, invoiced, unpaid in selected:
        total = totals[currency]
        total["amount"] += amount
        left_out += invoiced is None or unpaid is None
        if invoiced is not None:
            total["has_amount"] = True
            total["billed"] += invoiced
        if unpaid is not None:
            total["has_balance"] = True
            for serial, balance in unpaid.items():
                if serial not in counted:
                    total["unpaid"] += balance
                    counted.add(serial)
    for currency, total in totals.items():
        notes.append(word("cmp.list.total", currency=currency or word("cmp.month.base"),
                          amount=amount_text(language, total["amount"]),
                          billed=amount_text(language, total["billed"]) if total["has_amount"] else "–",
                          unpaid=amount_text(language, total["unpaid"]) if total["has_balance"] else "–"))
    if left_out and any(t["has_amount"] or t["has_balance"] for t in totals.values()):
        notes.append(plural(language, "cmp.list.left_out", left_out))
    return notes
