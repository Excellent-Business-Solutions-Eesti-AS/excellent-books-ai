"""Parse what `action=report` returns.

The ERP answers with the report's own screen HTML wrapped as `<report><lang>…</lang><table>…
</table></report>` — and with `<report><lang></lang></report>`, no table at all, when there is
nothing to show. Measured layouts on the demo DB (2026-09-14):

- flat        Trial Balance: meta rows, one header row, data rows, `Group` subtotals, `Total`.
- sectioned   Balance Sheet, P&L: one-cell rows are section headings ("AKTIVA", "1. Raha ja
              pangakontod"); the header can be NARROWER than the data (P&L labels only the two
              amount columns: "Period | Accumulated").
- multiline   Transaction Journal: one record is two <tr> — a 7-cell line, then a 3-cell
              amounts line.
- blocks      Nominal Ledger: a one-cell "ACCOUNT nnnn name" row opens a block of 4/5/6-cell
              sub-rows.

Labels follow the API user's language, so nothing keys on a word except the known footer labels.
Narrow rows of two or more cells after the last row of the data width are also footers if their
first nonempty cell has no digits and a cell parses as a number. The header is found positionally:
the first row of the data width if it carries no digits, else the last digit-free row of two or
more cells before it. The catalogue's per-report `output.layout` is the final authority; this
module is the guess it starts from.

An error comes back as `<data><res errstr="…" newdata=''></res></data>` — "Access denied" for
both a rights problem and a repname the server cannot find.
"""
from __future__ import annotations

import html
import re
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from itertools import accumulate
from typing import Iterable, Optional

FOOTER_LABELS = {
    "total", "group", "sum", "subtotal",              # en
    "kokku", "grupp", "vahesumma", "kogukäive",       # et (Trial Balance grand total, 1370)
    "kopā", "kopa", "grupa",                          # lv
    "iš viso", "is viso", "grupė", "grupe",           # lt
    "yhteensä", "yhteensa", "ryhmä", "ryhma",         # fi
    "totalt", "gruppe",                               # no / sv
    "итого", "всего", "группа",                       # ru
    "по группе", "оборот",                            # ru (Trial Balance, 1381)
}
SECTION_SEP = " › "

_DATE_LIKE = re.compile(r"^\d{1,2}[./-]\d{1,2}[./-]\d{2,4}$")
_HAS_DIGIT = re.compile(r"\d")
_LEADING_ZERO = re.compile(r"^-?0\d")
_POINT_NUMBER = re.compile(r"-?\d+\.\d{1,2}")
# an amount ends in a decimal separator plus one or two digits; an id never does
_DECIMAL_TAIL = re.compile(r"[.,]\d{1,2}$")

# The percentage widths identify Books' Activities, Contacts block layout in either print mode.
# Match the combined layout without depending on the API user's language or the customer codes.
_BLOCK_COLUMNS = ("Block code", "Block name")
_BLOCK_HEADING_WIDTHS = (20, 80)
_BLOCK_LABEL_WIDTHS = (10, 16, 8, 11, 19, 36)
_BLOCK_DATA_WIDTHS = (10, 7, 7, 2, 7, 1, 11, 19, 36)
_BLOCK_FOOTER_WIDTHS = (10, 7, 7, 53, 11, 1, 11)
_WIDTH_PERCENT = re.compile(r"""<t[dh]\b[^>]*?\swidth\s*=\s*["']?(\d+)%""", re.I)


class ReportError(Exception):
    """A report did not come back.

    `errstr` is the ERP's own message when the failure was its error envelope
    (`<data><res errstr="..."></res></data>`), and None when it was anything else — an HTTP
    status, a body that would not parse. The DISTINCTION is what callers branch on, because the
    words are in the server's own language: an English server says "Access denied" and a Latvian
    one says "Piekluve liegta". Matching the English cost a Latvian consultant the explanation
    of what to check, and a list of translations would always be one locale behind.
    """

    def __init__(self, message, errstr=None):
        super().__init__(message)
        self.errstr = errstr


@dataclass
class Report:
    title: str
    lang: str
    meta: list
    header: list
    rows: list
    footer: list
    width: int
    sections: list = field(default_factory=list)   # one section path per data row ("" when none)
    layout: str = "flat"                            # flat | sectioned | multiline | blocks | ledger | statement | order_status | empty
    empty: bool = False
    raw_row_count: int = 0
    block_footers: list = field(default_factory=list)
    block_details_left_out: int = 0                # detail lines under a block's rows, not kept
    names: Optional[list] = None                   # one per cell, where the widths pair them

    def keys(self) -> list:
        """Header labels as record keys. A header narrower than its rows is paired with them by the
        printed widths; without widths it labels the RIGHTMOST columns and the rest are c1, c2, …"""
        if self.names:
            return _unique(self.names)
        labels = list(self.header)
        if len(labels) < self.width:
            labels = ["c%d" % (i + 1) for i in range(self.width - len(labels))] + labels
        return _unique(labels)

    def records(self, rows: Optional[Iterable] = None, numeric: Optional[set] = None) -> list:
        """Rows as dicts. Cells that parse as numbers become floats; pass `numeric` (column
        labels) to restrict that to known amount columns."""
        named = self.keys()
        if self.layout == "printed":  # Preserve cell positions, widths, transaction numbers and decimal strings.
            return [dict(zip(named, row)) for row in self.rows]
        comma = any(_COMMA_AMOUNT.search(cell) for row in self.rows for cell in row)
        out = []
        for row in (self.rows if rows is None else rows):
            keys = named
            if self.names and len(row) < len(named):    # a posting under its transaction
                keys = ["c%d" % (i + 1) for i in range(len(row))]
            cells = list(row) + [""] * (len(keys) - len(row))
            rec = {}
            for at, (key, cell) in enumerate(zip(keys, cells)):
                if self.layout == "order_status":
                    # Only quantities are numbers. Even a list of document numbers can look like a decimal.
                    value = to_number(cell) if 7 <= at < 14 and (numeric is None or key in numeric) else None
                elif self.layout in ("statement", "prepayments") and at < 2:
                    value = None
                elif (self.block_footers or self.layout == "ledger") and key in _BLOCK_COLUMNS:
                    value = None
                # Transaction 2026.10 is not the number 2026.1 (Sol review 2026-12-23).
                elif (comma or at == 0) and _YEAR_NUMBER.fullmatch(cell.strip()):
                    value = None
                # Nor is the item code 1.10 the number 1.1, or 001.50 the number 1.5.
                elif has_leading_zero(cell.strip()) or (
                        (comma or at == 0) and _POINT_NUMBER.fullmatch(cell.strip())):
                    value = None
                elif numeric is not None:
                    value = to_number(cell) if key in numeric else None
                else:
                    value = to_amount(cell)
                rec[key] = cell if value is None else value
            # A row wider than the columns keeps its further cells: a short Payment Journal has the
            # title block's two columns, and its amounts were dropped here (2026-12-22).
            for i, cell in enumerate(cells[len(keys):], start=len(keys) + 1):
                if cell:
                    value = to_amount(cell) if numeric is None else None
                    rec["c%d" % i] = cell if value is None else value
            out.append(rec)
        return out


def decode_checked(source) -> str:
    """The reply as text, or `ReportError` with `errstr` set when it is the ERP's error
    envelope. Detected by SHAPE, never by the words, which are in the server's language."""
    text = _decode(source)
    # A private key is withheld from the raw text before parsing splits it over rows, sections
    # and headings, where no masker can join its pieces again (Sol review of 03ad0bf, MUST 2).
    # Every report and the server log come through here, the log's cached read too.
    if "-----" in text:
        from . import privacy
        text = privacy.mask_key_text(text)[0]
    err = re.search(r"<res\b[^>]*\berrstr=(\"([^\"]*)\"|'([^']*)')", text)
    if err:
        found = err.group(2) if err.group(2) is not None else err.group(3)
        raise ReportError(found, errstr=found)
    return text


def parse_report(source, *, ledger: bool = False, statement: bool = False,
                 order_status: bool = False, keep_cells: bool = False) -> Report:
    text = decode_checked(source)

    lang_match = re.search(r"<lang>(.*?)</lang>", text, flags=re.S)
    lang = _clean(lang_match.group(1)) if lang_match else ""

    trs = re.findall(r"<tr\b[^>]*>(.*?)</tr>", text, flags=re.S | re.I)
    raw_rows = [_cells(tr) for tr in trs]
    if keep_cells:
        # Nominal Ledger needs the single-cell account headings and the last account's footer.
        rows = [r for r in raw_rows if any(r)]
        return Report("", lang, [], [], rows, [], max(map(len, rows), default=0), layout="printed", empty=not rows)
    blocks = _parse_blocks(trs, raw_rows, lang)
    if blocks is not None:
        return blocks
    if ledger or statement or order_status:
        printed = [(_percent_widths(tr), row, tr) for tr, row in zip(trs, raw_rows) if any(row)]
        if order_status:
            reader = _parse_order_status
        else:
            reader = _parse_statement if statement else _parse_ledger
        parsed = reader(printed, raw_rows, lang)
        if parsed is not None:
            return parsed
    rows = [r for r in raw_rows if any(c for c in r)]
    if not rows:
        return Report("", lang, [], [], [], [], 0, layout="empty", empty=True, raw_row_count=len(raw_rows))

    width = _modal_width(rows)
    first_modal = next(i for i, r in enumerate(rows) if len(r) == width)
    last_modal = next(i for i in range(len(rows) - 1, first_modal - 1, -1) if len(rows[i]) == width)
    if _looks_like_header(rows[first_modal]):
        header_at: Optional[int] = first_modal
    else:
        header_at = next((i for i in range(first_modal - 1, -1, -1)
                          if len(rows[i]) >= 2 and _looks_like_header(rows[i])), None)
    if header_at is None and width == 2:
        # Books prints the title and each filter in two equal halves. A column label can
        # span several cells, so take the width from the data immediately below the labels.
        printed = (tr for tr, row in zip(trs, raw_rows) if any(row))
        labels = next((i for i, tr in enumerate(printed) if _percent_widths(tr) != (50, 50)), None)
        if (labels and labels + 1 < len(rows) and _looks_like_header(rows[labels])
                and width < len(rows[labels]) < len(rows[labels + 1])
                and not _looks_like_header(rows[labels + 1])):
            header_at = labels
            width = len(rows[header_at + 1])
            last_modal = max(i for i, r in enumerate(rows) if len(r) == width)
    if header_at is None:
        # A short run of a report with two-cell sub-lines lets the title block's width win the
        # vote (Activities, Persons for one month, 2026-11-30). Only here, where no header was
        # found, a wider all-label row followed by a data row of its own width is the header,
        # when its data rows are at least half as many as the outvoting width's rows: a lone summary table
        # under an empty journal, or under real two-cell data, is not (Sol review, 2026-11-30).
        def data_rows_below(i: int) -> int:     # rows of its width with a digit; label rows never count
            return sum(1 for r in rows[i + 1:] if len(r) == len(rows[i]) and any(_HAS_DIGIT.search(c) for c in r))
        outvoting = sum(1 for r in rows if len(r) == width)
        # Directly under the title block (its rows are two equal halves) one data row is enough:
        # Sales Ledger Checking for a single day (1.0.81).
        halves = [_percent_widths(tr) == (50, 50) for tr, row in zip(trs, raw_rows) if any(row)]
        wider = next((i for i in range(len(rows) - 1)
                      if len(rows[i]) >= 3 and len(rows[i]) > width and _looks_like_header(rows[i])
                      and len(rows[i + 1]) == len(rows[i])
                      and any(_HAS_DIGIT.search(c) for c in rows[i + 1])
                      and (all(halves[:i]) and not any(to_amount(c) is not None for r in rows[:i] for c in r)
                           or 2 * data_rows_below(i) >= outvoting)), None)
        if wider is not None:
            header_at = wider
            width = len(rows[wider])
            last_modal = next(i for i in range(len(rows) - 1, wider - 1, -1) if len(rows[i]) == width)

    above = rows[:header_at or 0]
    labels = next((i for i, r in enumerate(above) if sum(map(bool, r)) >= 3 and _looks_like_header(r)), len(above))
    if any(sum(map(bool, r)) >= 3 and any(to_amount(c) is not None for c in r) for r in above[labels:]):
        # A document page (Invoice Status) prints several tables. Column labels with amounts under
        # them, above this header, are its history with the receipts, not a page title: no one
        # header fits, so all rows stay.
        header, meta, body = [], [], rows
    elif header_at is None:
        header, meta, body = [], rows[:first_modal], rows[first_modal:]
    else:
        header, meta, body = rows[header_at], rows[:header_at], rows[header_at + 1:]

    data, sections, footer, at = [], [], [], []
    path: list = []
    previous_was_heading = False
    for i, r in enumerate(body, start=len(rows) - len(body)):
        if len(r) == 1:
            if r[0].startswith("="):            # a definition's formula line, not a section's name
                path = path if previous_was_heading else []
            else:
                path = path + [r[0]] if previous_was_heading else [r[0]]
            previous_was_heading = True
            continue
        previous_was_heading = False
        trailing_summary = (i > last_modal and len(r) < width
                            and not _HAS_DIGIT.search(next(c for c in r if c))
                            and any(to_number(c) is not None for c in r))
        # Invoiceable Orders prints the margin and its percentage before the currency total.
        margin = (last_modal < i < len(rows) - 1 and len(r) < width and to_amount(r[0]) is not None
                  and r[-1].endswith("%") and not any(r[1:-1]))
        if trailing_summary or margin or _is_footer(r):
            footer.append(r)
            continue
        if i == len(rows) - 1 and len(r) < width and _closing_numbers(trs, r):
            footer.append(_under_labels(trs, rows, header_at, r))
            continue
        data.append(r)
        at.append(i)
        sections.append(SECTION_SEP.join(path))

    names = None
    if header and len(header) < width:
        printed = [(tr, row) for tr, row in zip(trs, raw_rows) if any(row)]
        names = _labels_by_position(printed[header_at],
                                    [p for p in printed[header_at + 1:] if len(p[1]) == width])
        if names:
            full = next(tr for tr, row in printed[header_at + 1:] if len(row) == width)
            edges = list(accumulate(_percent_widths(full), initial=0))
            data = [_unmerged(printed[i][0], r, edges) for i, r in zip(at, data)]
    title = meta[0][0] if meta and meta[0] and meta[0][0] else ""
    return Report(title, lang, meta, header, data, footer, width, sections,
                  _layout(data, sections), False, len(raw_rows), names=names)


def _closing_numbers(trs: list, row: list) -> bool:
    """Receipt History ends with the averages of all customers: only numbers, no label, under a line."""
    at = max(i for i, tr in enumerate(trs) if any(_cells(tr)))
    return (at > 0 and "<hr" in trs[at - 1].lower() and not row[0] and all(to_number(c) is not None for c in row if c)
            and any(to_amount(c) is not None for c in row))


def _under_labels(trs: list, rows: list, header_at: Optional[int], row: list) -> list:
    """The row with each number under its own label, when the printed edges agree; else as it is."""
    if header_at is None:
        return row
    printed = [tr for tr in trs if any(_cells(tr))]
    edges, ends = (list(accumulate(_percent_widths(tr))) for tr in (printed[header_at], printed[-1]))
    if len(edges) != len(rows[header_at]) or len(ends) != len(row) or not set(ends) <= set(edges):
        return row
    cells = dict(zip(ends, row))
    return [cells.get(edge, "") for edge in edges]


def _parse_blocks(trs: list, raw_rows: list, lang: str) -> Optional[Report]:
    label_at = next((i for i, (tr, row) in enumerate(zip(trs, raw_rows))
                     if len(row) == len(_BLOCK_LABEL_WIDTHS)
                     and _percent_widths(tr) == _BLOCK_LABEL_WIDTHS), None)
    if label_at is None:
        return None

    # Books splits the date area into date, time and a spacer, and the activity area into
    # activity type and private mark. Their labels share the left edges of the first cells.
    data_starts = list(accumulate(_BLOCK_DATA_WIDTHS[:-1], initial=0))
    labels = [f"c{i + 1}" for i in range(len(data_starts))]
    for start, label in zip(accumulate(_BLOCK_LABEL_WIDTHS[:-1], initial=0), raw_rows[label_at]):
        if label:
            labels[data_starts.index(start)] = label
    header = [*_BLOCK_COLUMNS, *labels]

    data, sections, block_footers = [], [], []
    left_out = 0
    last_data_at = -1
    heading_at = first_heading = None
    in_block = False
    for i, (tr, row) in enumerate(zip(trs, raw_rows)):
        if not any(row):
            continue
        widths = _percent_widths(tr)
        if heading_at is None and widths == _BLOCK_HEADING_WIDTHS and len(row) == 2 and all(row):
            heading_at = i
        elif heading_at is not None and widths == _BLOCK_LABEL_WIDTHS:
            if first_heading is None:
                first_heading = heading_at
            code, name = raw_rows[heading_at]
            in_block = True
        elif in_block and widths == _BLOCK_DATA_WIDTHS:
            data.append([code, name, *row])
            sections.append(code)
            last_data_at = i
        elif in_block and widths == _BLOCK_FOOTER_WIDTHS:
            block_footers.append({"code": code, "name": name, "footer": row})
            footer_at = i
            heading_at = None
            in_block = False
        elif in_block or heading_at is not None:
            left_out += 1           # a customer's card details, an activity's text or contact
    if not block_footers:
        return None
    meta = [r for r in raw_rows[:first_heading] if any(r)]
    # A last block without its own footer: its rows are data, never the report footer too.
    footer = [r for r in raw_rows[max(footer_at, last_data_at) + 1:] if any(r)]
    return Report(meta[0][0] if meta else "", lang, meta, header, data, footer, len(header),
                  sections, layout="blocks", raw_row_count=len(raw_rows), block_footers=block_footers,
                  block_details_left_out=left_out)


_DATE_CELL = re.compile(r"\d{1,4}([./-])\d{1,2}\1\d{1,4}")


def _parse_order_status(printed: list, raw_rows: list, lang: str) -> Optional[Report]:
    """One row for each item row of an order. The document numbers come only with a single order: in a run of
    several, Books leaves out documents of the later ones (336:341 lost the invoice of 337, 2026-12-29)."""
    from .comparison_texts import say
    from .reports import _order_status_language

    starts = [i for i, (w, _, _) in enumerate(printed) if w == (18, 19, 31, 1, 31)]
    if not starts or any(w != (50, 50) or len(row) != 2 for w, row, _ in printed[:starts[0]]):
        return None
    meta = [r for _, r, _ in printed[:starts[0]]]
    labels = printed[starts[0]][1]
    single = len(starts) == 1
    order_row = (18, 19, 15, 24, 0, 24)
    quantities = delivery_title = invoice_title = None
    data = []
    for start, end in zip(starts, starts[1:] + [len(printed)]):
        if end - start < 2 or len(printed[start][1]) != 5:
            return None
        widths, order, _ = printed[start + 1]
        if widths != order_row or len(order) != 6 or not order[0] or order[5]:
            return None
        items, deliveries, invoices = [], [], []
        section, title = "address", None
        for w, row, _ in printed[start + 2:end]:
            if w == (47, 19, 9, 8, 8, 9) and section == "address":
                quantities, section = row, "items"
            elif w == (2, 16, 14, 14, 12, 8, 9, 8, 8, 9):
                # The labels end where the quantities end: 47, 66, 75, 83, 91 and 100 %. The cell that ends at
                # 58 % is the reserved quantity. Books prints it without a label: it showed 1 when one item of
                # order 486 was reserved. It is negative when more was picked than ordered (order 461).
                if section != "items" or len(row) != len(w) or row[0]:
                    return None
                items.append(row[1:])
            elif w == order_row or (section in ("address", "items")
                                    and sum(to_number(c) is not None for c in row) > 1):
                return None             # the items in a layout that is not known
            elif w == (100,):
                # The title of the next part, or the comment of an invoice: more invoices can follow a comment.
                title = row[0]
                section = section if section == "invoices" else "other"
                continue
            elif single and w == (12, 15, 14, 21, 10, 10, 9, 9):
                delivery_title, section = title, "deliveries"
            elif single and w[:3] == (12, 13, 37):
                invoice_title, section = title, "invoices"
            elif section == "deliveries" and w == (12, 15, 14, 21, 38) and row[0]:
                deliveries.append(row[0])
            elif section == "invoices" and w[:5] == (10, 8, 27, 11, 16) and row[0]:
                # Books' own words: the type, so that a credit note is seen, and at the end the mark of an unconfirmed one.
                words = ", ".join(c for c in (row[1], *row[6:]) if c)
                invoices.append(f"{row[0]} ({words})" if words else row[0])
            elif section == "invoices" and title is not None and w != (4, 37, 37, 17, 5):
                section = "other"       # not a comment, so the title of the next part
            elif section in ("deliveries", "invoices") and row[0].isdigit() and any(map(_DATE_CELL.fullmatch, row)):
                return None             # a document in a layout that is not known
            title = None
        documents = [", ".join(deliveries), ", ".join(invoices)] if single else []
        data.extend(order[:5] + item + documents for item in items or [[""] * 9])

    if not quantities:
        return None
    language = _order_status_language(lang)
    header = [*labels[:3], say(language, "cmp.column.customer_name"), labels[3],
              say(language, "cmp.column.item"), say(language, "cmp.status.item_name"),
              quantities[0], say(language, "cmp.goods.reserved"), *quantities[1:]]
    if single:
        header += [delivery_title or say(language, "cmp.status.deliveries"),
                   invoice_title or say(language, "cmp.status.invoices")]
    return Report(meta[0][0] if meta else "", lang, meta, header, data, [], len(header),
                  layout="order_status", raw_row_count=len(raw_rows))


def _parse_statement(printed: list, raw_rows: list, lang: str) -> Optional[Report]:
    """Open invoices share the first two headings with their contact."""
    at = next((i for i, (w, _, _) in enumerate(printed) if w == (20, 11, 21, 9, 9, 30)), None)
    if at is None or any(len(w) != len(r) for w, r, _ in printed[at:]):
        return None
    header = printed[at][1]
    data, subtotals = [], []
    contact = None
    for widths, row, _ in printed[at + 1:-1]:
        if contact is None and widths == _BLOCK_HEADING_WIDTHS and row[0]:
            contact = row
            start = len(data)
        elif contact and widths == (25, 25, 50) and len(data) == start:
            continue    # phone or alias
        elif contact and widths == (31, 21, 9, 9, 30) and not row[0]:
            data.append(contact + row[1:])
        elif contact and widths == (100,) and len(data) > start and to_amount(row[0]) is not None:
            subtotals.append({"code": contact[0], "name": contact[1], "footer": row})
            contact = None
        else:
            return None
    widths, total, _ = printed[-1]
    if contact or not data or widths != (100,) or to_amount(total[0]) is None:
        return None
    meta = [r for _, r, _ in printed[:at]]
    return Report(meta[0][0] if meta else "", lang, meta, header, data, [total], len(header),
                  layout="statement", raw_row_count=len(raw_rows), block_footers=subtotals)


def _parse_ledger(printed: list, raw_rows: list, lang: str) -> Optional[Report]:
    """Sales and purchase ledgers print the contact above its invoices and payments."""
    # Sales in currency splits the last contact cell into 21, 0, 21.
    contacts = {(20, 38, 42): 1, (20, 38, 21, 0, 21): 1, (16, 4, 32, 48): 2, (16, 4, 32, 45, 3): 2}
    payment = (11, 9, 30, 14, 14, 10, 12)
    first = next((i for i, (w, r, _) in enumerate(printed) if w in contacts and r[0]), None)
    if not first or first + 1 == len(printed):
        return None
    head, labels, heading = printed[first - 1]
    invoice, sample, _ = printed[first + 1]
    if (sample[0] or len(invoice) < 6 or invoice == payment or len(head) < 2
            or sum(head) != 100 or sum(invoice) != 100
            or any(len(w) != len(r) for w, r, _ in printed[first - 1:])):
        return None

    # A payment merges the number and date, but splits cost from the closing balance.
    body = printed[first:]
    edges = list(accumulate(invoice, initial=0))
    if any(w == payment for w, _, _ in body):
        balance_start = sum(payment[:-1])
        if edges[-2] < balance_start:
            edges.insert(-1, balance_start)
        if not set(accumulate(payment)) <= set(edges):
            return None
    data, block_footers, footer = [], [], []
    after_detail = totals = closed = False
    for widths, row, tr in body:
        if widths == (60, 16, 16, 3, 5):
            totals = True
        if totals or "%" in row:
            footer.append(row)
        elif widths in contacts and row[0]:
            code, name = row[0], row[contacts[widths]]
            closed = False
        elif widths in (invoice, payment) and not row[0]:
            if closed:      # a subtotal, then an invoice: the contact row between them has a new shape
                return None
            if widths == payment:
                row = _unmerged(tr, row, edges)
            elif len(edges) == len(row) + 2:
                row = [*row[:-1], "", row[-1]]
            if len(row) != len(edges) - 1:
                return None
            data.append([code, name, *row[1:], ""])
            after_detail = True
            continue
        elif after_detail and len(row) == 2 and not row[0] and to_amount(row[1]) is None:
            data[-1][-1] = row[1]
        else:
            if any(_DATE_CELL.fullmatch(cell.strip()) for cell in row):     # an invoice in a new shape
                return None
            block_footers.append({"code": code, "name": name, "footer": row})
            closed = closed or bool(row[0]) or len(row) > 2    # an amount alone can stand among the rows
        after_detail = False

    if not data:
        return None
    # The first label belongs to the contact. Number unnamed columns after removing spacers.
    columns = [i for i, values in enumerate(zip(*data)) if i < 2 or any(values)]
    filled = [True if i + 1 in columns and i else None for i in range(len(edges) - 1)]
    names = _match_labels((heading, labels), edges, filled, ledger=True)
    header = [*_BLOCK_COLUMNS, *names[1:], ""]
    header = [header[i] or f"c{n}" for n, i in enumerate(columns, 1)]
    data = [[row[i] for i in columns] for row in data]
    meta = [r for _, r, _ in printed[:first - 1]]
    return Report(meta[0][0] if meta else "", lang, meta, header, data, footer, len(header),
                  layout="ledger", raw_row_count=len(raw_rows), block_footers=block_footers)


def _labels_by_position(head: tuple, body: list) -> Optional[list]:
    """One name per data cell when Books prints fewer labels than cells, or None (cannot tell).

    The widths say where each label and cell stand. A label names the cell under it whose own
    edge (right for a right-aligned one) is nearest its own, a filled column before an empty one.
    Rows of two layouts (a transaction and its postings) have no one set of names."""
    shapes = {_percent_widths(tr) for tr, _ in body}
    if len(shapes) != 1:
        return None
    widths = shapes.pop()
    if len(widths) != len(body[0][1]) or len(_percent_widths(head[0])) != len(head[1]):
        return None
    body = [(_right_aligned(tr), row) for tr, row in body]
    starts = list(accumulate(widths, initial=0))
    filled = [next((right[i] for right, row in body if row[i]), None) for i in range(len(widths))]
    names = _match_labels(head, starts, filled)
    if names is not None:
        return [name or "c%d" % (i + 1) for i, name in enumerate(names)]


def _match_labels(head, edges, filled, *, ledger=False):
    """Match printed headings to free cells. None in filled marks a column with no values."""
    names = [""] * len(filled)
    bounds = list(accumulate(_percent_widths(head[0]), initial=0))
    labels = list(zip(bounds, bounds[1:], _right_aligned(head[0]), head[1]))
    if ledger:
        # Skip the contact label. The rightmost balance heading wins over a merged cost cell.
        labels = sorted(labels[1:], key=lambda x: -x[1] if x[2] else x[0])
    for start, end, right, label in labels:
        if not label:
            continue
        choices = []
        for i, alignment in enumerate(filled):
            overlap = min(edges[i + 1], end) - max(edges[i], start)
            if names[i] or overlap <= 0:
                continue
            if ledger:
                if alignment is None:
                    continue
                distance = abs(edges[i + 1] - end) if right else -overlap
            else:
                at_right = right if alignment is None else alignment
                distance = abs(edges[i + at_right] - (end if right else start))
            choices.append((alignment is None, distance, i))
        if not choices:
            if ledger:
                continue
            return None
        choices.sort()
        # A contact heading spanning two invoice cells equally names neither (purchase aged).
        if ledger and len(choices) > 1 and choices[0][1] == choices[1][1]:
            continue
        names[choices[0][2]] = label
    return names


def _unmerged(tr: str, row: list, edges: list) -> list:
    """A row that only merges cells of the full layout, spread over it again; any other as it is.
    One that starts with another cell is a total or a posting, never an amount of the column."""
    own = list(accumulate(_percent_widths(tr), initial=0))
    if (len(set(own)) != len(row) + 1 or len(own) >= len(edges) or own[1] != edges[1]
            or not set(own) <= set(edges)):
        return row
    spread = [""] * (len(edges) - 1)
    for start, end, right, cell in zip(own, own[1:], _right_aligned(tr), row):
        spread[edges.index(end) - 1 if right else edges.index(start)] = cell
    return spread


def _right_aligned(tr: str) -> list:
    return [bool(re.search(r"""align\s*=\s*["']?right""", td, re.I))
            for td in re.findall(r"<t[dh]\b.*?(?=<t[dh]\b|</tr>|$)", tr, flags=re.S | re.I)]


def _percent_widths(tr: str) -> tuple:
    return tuple(map(int, _WIDTH_PERCENT.findall(tr)))


# A printed transaction number of a fiscal year, and an amount that shows the decimal sign is a comma.
_YEAR_NUMBER = re.compile(r"(?:19|20)\d\d\.\d+")
_COMMA_AMOUNT = re.compile(r"\d,\d\d\s*$")


def to_amount(text) -> Optional[float]:
    """`to_number`, but only for cells that are actually amounts.

    Customer 10000000 reached the model as `10000000.0`, which is not a customer number and
    would not match one if echoed into a lookup. This ERP prints money with a decimal
    separator and always two decimals ("1 549 400,00", "-6 114 199,03") and identifiers
    without one, so a cell carrying no decimal separator stays text. Arithmetic is unaffected:
    `reports.postprocess` re-parses strings whenever it totals or compares.
    """
    if text is None:
        return None
    s = str(text).replace(" ", "").replace(" ", "").strip()
    if not _DECIMAL_TAIL.search(s):
        return None
    return to_number(text)


def has_leading_zero(text: str) -> bool:
    return _LEADING_ZERO.match(text) is not None


def to_number(text) -> Optional[float]:
    """'1 234,56' → 1234.56; '1,234.56' → 1234.56; '-0,00' → 0.0; dates and words → None."""
    if text is None:
        return None
    s = str(text).replace("\xa0", "").replace(" ", "").replace(" ", "").strip()
    if not s or _DATE_LIKE.match(s):
        return None
    negative = s.startswith("-") or (s.startswith("(") and s.endswith(")"))
    s = s.strip("()-+")
    if not s or not re.fullmatch(r"[0-9.,]+", s) or not any(ch.isdigit() for ch in s):
        return None
    if "," in s and "." in s:
        decimal = "," if s.rfind(",") > s.rfind(".") else "."
        s = s.replace("." if decimal == "," else ",", "").replace(decimal, ".")
    elif "," in s:
        parts = s.split(",")
        s = parts[0] + "." + parts[1] if len(parts) == 2 else s.replace(",", "")
    elif s.count(".") > 1:
        s = s.replace(".", "")
    try:
        value = float(s)
    except ValueError:
        return None
    return -value if negative else value


# ----------------------------------------------------------------------------- helpers


def _decode(source) -> str:
    if isinstance(source, str):
        return source
    try:
        return source.decode("utf-8")
    except UnicodeDecodeError:
        return source.decode("cp1252", "replace")


def _clean(fragment: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def _cells(tr: str) -> list:
    return [_clean(td) for td in re.findall(r"<t[dh]\b[^>]*>(.*?)(?=<t[dh]\b|</tr>|$)", tr, flags=re.S | re.I)]


def _modal_width(rows: list) -> int:
    counts = Counter(len(r) for r in rows if len(r) >= 2)
    if not counts:
        return max(len(r) for r in rows)
    best = max(counts.values())
    return max(w for w, n in counts.items() if n == best)


def _looks_like_header(row: list) -> bool:
    """Column labels carry no digits; data lines nearly always do (a code, a date, an amount)."""
    return any(c for c in row) and not any(_HAS_DIGIT.search(c) for c in row)


def _is_footer(row: list) -> bool:
    # NFC: a decomposed "a" plus diaeresis is the same label; strip again after the colon, so
    # "Kogukäive :" is the label too (review 2026-11-17).
    first = unicodedata.normalize("NFC", row[0] if row else "")
    first = first.strip().rstrip(":").strip().lower()
    return first in FOOTER_LABELS


def _layout(data: list, sections: list) -> str:
    if not data:
        return "empty"
    widths = Counter(len(r) for r in data)
    has_sections = any(sections)
    if len(widths) >= 2:
        (w1, n1), (w2, n2) = widths.most_common(2)
        share = min(n1, n2) / len(data)
        alternates = all(len(data[i]) != len(data[i + 1]) for i in range(min(6, len(data) - 1)))
        if share >= 0.3 and alternates and not has_sections:
            return "multiline"
    if has_sections and len(widths) >= 3:
        return "blocks"
    if has_sections:
        return "sectioned"
    return "flat"


def _unique(labels: list) -> list:
    seen: Counter = Counter()
    out = []
    for label in labels:
        seen[label] += 1
        out.append(label if seen[label] == 1 else "%s (%d)" % (label, seen[label]))
    return out
