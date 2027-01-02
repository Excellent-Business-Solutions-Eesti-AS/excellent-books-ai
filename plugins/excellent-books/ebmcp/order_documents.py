"""Grouped register reads and invoices whose order numbers appear only on the rows."""
from collections import defaultdict
from contextlib import nullcontext

from .comparison_texts import say
from .payment_reminders import _spans
from .year_check import _valid


class Unread(Exception):
    pass


def grouped(read, language, key, reg, fields, numbers, lines="", failed=None):
    index = fields.split()[0]
    for span in _spans(numbers):
        try:
            for rows in read(key, reg, fields, span, lines):
                # All these ranges start above zero. A missing key would silently discard a document.
                number = (rows[0] if lines else rows).get(index, "")
                if not number.isdecimal() or not int(number):
                    raise Unread(say(language, "cmp." + key))
                if number in numbers:
                    yield rows
        except Unread:
            if failed is None:
                raise
            low, high = map(int, span.split(":"))
            failed.update(n for n in numbers if low <= int(n) <= high)


def parts_by_order(rows, use_header):
    parts = defaultdict(list)
    for r in rows:
        n = r.get("OrdNr", "")
        if not (n.isdecimal() and int(n)):
            n = r.get("OrderNr") if use_header else None
        parts[n].append(r)
    return parts


def collective(read, collect, headers, priority, today, lines, extra="", failed=None, needs_invoice=None,
               gaps=(), share=nullcontext):
    """Share each date range across orders. The overview can also check an earlier payer, and reads the period
    once when the orders with a gap have more than five payers and customers."""
    fields = "InvDate SerNr InvType OKFlag Invalid" + extra
    payers, choices = defaultdict(dict), {}
    for n, h in headers.items():
        customer = h.get("CustCode")
        payer = h.get("InvoiceToCode") or customer
        choices[n] = [payer] if payer and _valid(h.get("OrdDate")) else []
        if needs_invoice and choices[n] and customer and customer != payer:
            choices[n].append(customer)
        for code in choices[n]:
            payers[code][n] = h["OrdDate"]

    gaps = [n for n in gaps if choices[n]]
    if len({code for n in gaps for code in choices[n]}) > 5:
        try:
            with share():
                collect(read("twice.read_invoices", "IVVc", fields,
                             f"{min(headers[n]['OrdDate'] for n in gaps)}:{today}", lines), headers)
            return
        except Unread:
            pass        # One old order can make the period too long: then the five payers.

    searched = set()
    for n in sorted(headers, key=priority.get, reverse=True):
        for payer in choices[n]:
            if needs_invoice and not needs_invoice(n):
                break
            if payer in searched:
                continue
            if len(searched) == 5:
                break
            searched.add(payer)
            wanted = payers[payer]
            try:
                collect(read("twice.read_invoices", "IVVc", fields,
                             f"{min(wanted.values())}:{today}", lines, {"filter.CustCode": payer}), wanted)
            except Unread:  # Keep the original gap for manual review.
                if failed is not None:
                    failed.update(wanted)
