"""Stock movements and checks for one or several items, by warehouse."""
from collections import Counter, defaultdict, deque
from dataclasses import dataclass, field
from datetime import date, timedelta
from decimal import Decimal
from functools import partial
from statistics import median

from . import control, erp, item_overview, records, reports, serial_numbers, stock_answers, stocktaking
from .comparison_texts import TEXTS, say
from .ledger_check import _printed, _value
from .stocktaking import _quantity
from .year_check import _read, _show, _valid, time_limit

HISTORY = "ArtCode SerNr Location FileName TransNr TransDate Qty TotCostPrice StockAffectf Invalid ConsigStock"
_DATES = ("sStartDate", "sEndDate")
_SHOWN, _CONTACTS, _TAKINGS = 100, 50, 20


@dataclass
class Move:
    day: str
    kind: str
    number: str
    place: str
    change: Decimal | None
    after: Decimal | None
    cost: Decimal | None
    value: Decimal
    order: int
    remarks: list = field(default_factory=list)


def moves(rows: list[dict], whole: bool) -> list[Move]:
    """Combine document lines for the same date and warehouse. Keep the two dates of a transfer apart."""
    grouped = defaultdict(list)
    for row in rows:
        kind = row.get("FileName", "")
        if row.get("Invalid") == "1" or kind.startswith("Fut"):
            continue
        if row.get("StockAffectf") != "1" and kind != "StockTakeVc":
            continue
        number = row.get("TransNr", "")
        key = kind, number if number.strip("0") else "", row.get("Location", ""), row.get("TransDate", "")
        grouped[key].append(row)

    found = []
    for (kind, number, place, day), lines in grouped.items():
        order = max(int(r.get("SerNr", 0)) for r in lines)
        change = total = value = Decimal(0)
        incoming = outgoing = False
        for row in lines:
            qty, amount = _value(row, "Qty"), _value(row, "TotCostPrice")
            change += qty
            total += amount
            value += -amount if qty < 0 else amount
            incoming |= qty > 0
            outgoing |= qty < 0
        if kind == "StockTakeVc":
            change = None
        cost = total / abs(change) if change and not (incoming and outgoing) else None
        found.append(Move(day, kind, number, place, change, None, cost, value, order))

    found.sort(key=lambda m: (m.day, m.order))
    if whole:
        stock = Counter()
        for move in found:
            stock[move.place] += move.change or Decimal(0)
            move.after = stock[move.place]
    return found


def balances(found: list[Move]) -> Counter:
    stock = Counter()
    for move in found:
        if move.change is not None:
            stock[move.place] += move.change
    return stock


def below_zero(found) -> list[Move]:
    last = {(m.place, m.day): m for m in found if m.change is not None}
    return [m for m in last.values() if m.after is not None and m.after < 0]


def odd_costs(found) -> list[tuple[Move, Decimal]]:
    """Compare with up to five recent paid receipts. Rank increases and decreases by the same factor."""
    paid = defaultdict(lambda: deque(maxlen=5))
    odd = []
    for move in found:
        if move.kind != "PUVc" or move.cost is None or move.cost <= 0:
            continue
        earlier = paid[move.place]
        if len(earlier) >= 3:
            usual = median(earlier)
            if move.cost > usual * 2 or move.cost * 2 < usual:
                odd.append((move, usual))
        earlier.append(move.cost)

    def factor(pair):
        move, usual = pair
        return max(move.cost, usual) / min(move.cost, usual)

    return sorted(odd, key=factor, reverse=True)


@dataclass
class Count:
    number: str
    day: str
    place: str
    serial: str
    counted: Decimal | None        # one of the two is missing: nothing to compare
    stock: Decimal | None
    later: Move | None


def counts(documents: list[list[dict]], code: str, found) -> list[Count]:
    """Compare each count with its own saved stock, including separate rows for serial numbers."""
    if found and found[0].after is None:
        return []
    orders = {(m.number, m.place): m.order for m in found if m.kind == "StockTakeVc"}
    different = []
    for rows in documents:
        if not rows or rows[0].get("OKFlag") != "1":
            continue
        head = rows[0]
        number, day = head.get("SerNr", ""), head.get("TransDate", "")
        if not _valid(day):
            continue
        end = (date.fromisoformat(day) + timedelta(days=31)).isoformat()
        for row in rows:
            if row.get("ArtCode", "").casefold() != code.casefold():
                continue
            counted, stock = _quantity(row, "Qty"), _quantity(row, "InStock")
            if counted == stock:
                continue
            place = row.get("Location", "")
            if counted is None or stock is None:
                different.append(Count(number, day, place, row.get("SerialNr", ""), counted, stock, None))
                continue
            order = orders.get((number, place))
            later = next((m for m in found if m.place == place and m.change == counted - stock
                          and (day < m.day <= end or (m.day == day and order is not None and m.order > order))), None)
            different.append(Count(number, day, place, row.get("SerialNr", ""), counted, stock, later))
    return different


def several(spec) -> bool:
    return "," in spec.get("item", "") and len(item_overview._asked(spec["item"].split(","))) > 1


def headings(language, spec):
    if several(spec):
        return [say(language, key) for key in ("cmp.column.item", "cmp.column.name", "cmp.moves.stock", "cmp.moves.total",
                                              "cmp.column.difference", "cmp.moves.last", "cmp.lasts.remark")]
    columns = ["cmp.goods." + key for key in "date document number warehouse in out".split()]
    columns += ["cmp.moves.after", "cmp.vat.contact", "cmp.moves.cost", "cmp.lasts.remark"]
    return [say(language, key) for key in columns]


def check_spec(spec, language, today):
    days = [spec[k] for k in _DATES if k in spec]
    if days and (spec.get("history") != "yes" or not all(map(_valid, days)) or days != sorted(days)):
        raise reports.SpecError(say(language, "cmp.moves.dates"))


class _Item(item_overview._Item):
    """Ask for the serial number setting on the same card read, also after a name lookup."""

    def read(self, name, register, fields, *args, codes=None, **options):
        if register == "INVc" and codes:
            fields = stock_answers.CARD
        return super().read(name, register, fields, *args, codes=codes, **options)


def _key(it, reg, fields, code):
    """The rows, and whether they are only the last 24 months of a long history."""
    from . import comparisons

    names = fields.split()
    try:
        if it.reader.remaining() > 0 and not (it.hr_gate(register=reg) or records._read_refusal(reg, names[0], names)
                                              or comparisons._listing(it.reader.session, reg, names)):
            return stock_answers._filtered(it.reader, reg, names, code, it.today)
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        pass
    it.unread.append(reg)
    return [], True


def _stock(it, code, warehouse):
    from . import comparisons

    rows = _read(it.reader, "ItemStatusVc", stock_answers.STATUS, {}, it.language, it.hr_gate, codes={code})
    if rows is None or any("Instock" in r and _quantity(r, "Instock") is None for r in rows):
        it.unread.append("ItemStatusVc")
        return None, False
    stock = Counter()
    for (_, wh), qty in comparisons._quantities({"ItemStatusVc": rows}, True).items():
        if not warehouse or wh == warehouse:
            stock[wh] += qty
    return stock, any(r.get("Variety") for r in rows)


def _document(it, reg, number, fields, lines=""):
    rows = _read(it.reader, reg, fields, {}, it.language, it.hr_gate, f"{number}:{number}", lines=lines, record_cap=1)
    if rows and (rows[0][0] if lines else rows[0]).get("SerNr") == number:
        return rows[0]
    if reg not in it.unread:
        it.unread.append(reg)


def _contacts(it, shown, rows, filtered, omitted):
    """Apply the other filters before spending the 50 lookups on names."""
    from . import comparisons

    if isinstance(filtered, dict):
        header = headings(it.language, {})
        where = {k: v for k, v in filtered.items() if k != header[7]}
        records = [dict(zip(header, row)) for row in rows]
        matches = comparisons._exact(records, where, code_fields=header[2:4])
        shown = [m for m, r in zip(shown, records) if matches(r)]
    keys = dict.fromkeys((m.kind, m.number) for m in shown if m.kind in serial_numbers._CONTACT and m.number)
    contacts = {}
    for i, (kind, number) in enumerate(keys):
        left = it.reader.remaining() - 15
        if i == _CONTACTS or left <= 0:
            omitted.append("contacts")
            break
        fields = serial_numbers._CONTACT[kind]
        with time_limit(it.reader, left):
            if doc := _document(it, kind, number, fields):
                _, code, name = fields.split()
                contacts[kind, number] = doc.get(name) or doc.get(code, "")
            else:
                omitted.append("contacts")
    return contacts


def incomplete(reader, header, where, group_by):
    """Missing names affect the result only when they decide which rows or groups it contains."""
    if reader.cut or any(reg not in serial_numbers._CONTACT for reg in reader.unread):
        return True
    if not getattr(reader, "contacts_missing", False):
        return False
    groups = group_by if isinstance(group_by, tuple) else (group_by,)
    return header[7] in (where or {}) or header[7] in groups


def _kind(it, m):
    key = "cmp.goods." + m.kind
    return it.word(key) if m.kind.endswith("Vc") and key in TEXTS else m.kind


def _checks(it, text, found, stock, changed, takings, card, warehouse):
    def document(m):
        return f"{_kind(it, m)} {m.number}".rstrip()

    def name_three(marked):
        for m, remark in marked[:3]:
            it.notes.append(f"{document(m)}, {_show(m.day)} ({m.place or text('blank')}). {remark}")
        if len(marked) > 3:
            it.notes[-1] += " " + text("more", n=len(marked) - 3)

    if stock is not None:
        totals = balances(found)
        differences = stock_answers._differences(stock, totals, partial(stock_answers._text, it.language),
                                                 card.get("SerNrf") == "1", changed=changed, blank=text("blank"), shown=it.shown)
        if differences:
            differences[-1] += " " + text("history")
            it.notes.extend(differences)
        negative = []
        for m in reversed(below_zero(found)):
            if m.place not in changed and totals[m.place] == stock[m.place]:
                m.remarks.append(text("zero", q=it.shown(m.after)))
                negative.append((m, m.remarks[-1]))
        name_three(negative)
        it.outer.stock_twice = bool(negative or (differences and card.get("SerNrf") != "1"))
    unknown = set()
    for c in counts(takings, card["Code"], found):
        if warehouse and c.place != warehouse:
            continue
        if c.counted is None or c.stock is None:
            if c.number not in unknown:
                it.notes.append(text("count_unknown", doc=f"{it.word('cmp.goods.StockTakeVc')} {c.number}", day=_show(c.day)))
            unknown.add(c.number)
            continue
        place = ", ".join(filter(None, (c.place or text("blank"), c.serial)))
        note = text("count", doc=f"{it.word('cmp.goods.StockTakeVc')} {c.number}", day=_show(c.day),
                    place=place, qty=it.shown(c.counted), stock=it.shown(c.stock))
        later = text("later", doc=document(c.later), day=_show(c.later.day)) if c.later else text("none")
        it.notes.append(note + " " + later)

    unusual = []
    for m, usual in odd_costs(found):
        m.remarks.append(text("odd", cost=it.shown(round(m.cost, 4)), usual=it.shown(round(usual, 4))))
        unusual.append((m, m.remarks[-1]))
    name_three(unusual)
    if unusual:
        it.notes.append(text("freight"))
    if free := sum(m.kind == "PUVc" and m.cost == 0 for m in found):
        it.notes.append(text("free", n=free))


def _history(it, card, wh):
    code = card["Code"]
    stocked = card.get("ItemType") == "1"
    stock, varieties = _stock(it, code, wh) if stocked else (None, False)
    history, cut = _key(it, "ItemHistVc", HISTORY, code)
    it.long = cut and "ItemHistVc" not in it.unread
    readable = [r for r in history if all(k not in r or _quantity(r, k) is not None for k in ("Qty", "TotCostPrice"))]
    # Books treats a colon in filter.ArtCode as a range. An empty reply proves nothing.
    if len(readable) != len(history) or (":" in code and not history and "ItemHistVc" not in it.unread):
        it.unread.append("ItemHistVc")
        cut = True
    cut = cut or it.reader.remaining() <= 0
    found = moves([r for r in readable if not wh or r.get("Location", "") == wh], not cut)
    consignment = any(r.get("ConsigStock", "0") != "0" for r in history)
    changed = set()
    if not (cut or varieties or consignment) and stock is not None and stock != balances(found):
        # A document can be confirmed between reads. Never reuse the first reply.
        it.reader = it.part()
        it.reader.kept = None
        again, varieties = _stock(it, code, wh)
        if again is not None:
            changed = {place for place in stock.keys() | again.keys() if stock[place] != again[place]}
            stock = again
    reason = "varieties" if varieties else "consignment" if consignment else "changed" if changed else ""
    return found, stock, changed, reason, cut


def _nonstock(it, card):
    return it.word("cmp.goods.nonstock", code=card["Code"], kind=it.word("cmp.goods." + card.get("ItemType", "0")))


def _takings(it, newest, omitted):
    numbers = list(dict.fromkeys(m.number for m in newest if m.change is None and m.number))
    if len(numbers) > _TAKINGS:
        omitted.append("takings")
    return [doc for number in numbers[:_TAKINGS]
            if (doc := _document(it, "StockTakeVc", number, stocktaking._HEAD, stocktaking._LINES))]


def _items(it, typed):
    items, missing, retry = {}, [], []
    for name in typed[:item_overview.MOST]:
        one = it.one()
        card, why = item_overview._find(one, name)
        if card:
            items.setdefault(card["Code"], (one, card))
        elif one.unread:
            retry.append(name)
            it.unread.append("INVc")
        elif why == it.word("cmp.goods.unknown"):
            missing.append(name)
        else:
            it.notes.append(why)
    if missing:
        it.notes.append(it.text("missing", items=", ".join(missing)))
    if rest := typed[item_overview.MOST:]:
        it.notes.append(it.text("too_many", n=item_overview.MOST, items=", ".join(rest)))
    return items, retry


def _table(it, title, text, spec):
    """Read each history once, then check the newest stocktakings across the list."""
    items, retry = _items(it, item_overview._asked(spec["item"].split(",")))
    wh = spec.get("warehouse", "").strip()
    histories, newest, omitted = {}, [], []
    for code, (one, card) in items.items():
        # All three reads, including the fresh stock recheck, share this item's deadline.
        one.end = min(it.end, records._now() + item_overview._HISTORY_SECONDS)
        one.reader = one.part()
        found, stock, changed, reason, cut = _history(one, card, wh)
        cut = cut or one.reader.remaining() <= 0
        histories[code] = found, stock, changed, reason, cut
        if not cut:
            newest.extend(m for m in found if m.change is None)
        if one.unread or (cut and not one.long):
            retry.append(code)
            it.unread.extend(one.unread)
        if cut:
            it.outer.cut = True
            it.notes.append(f"{code}: " + (it.word("cmp.goods.long", months=stock_answers.HISTORY_MONTHS) if one.long else
                                          text("incomplete" if "ItemHistVc" in one.unread else "cut")))
        elif card.get("ItemType") != "1":
            it.notes.append(_nonstock(it, card))
        elif reason:
            it.notes.append(f"{code}: " + text(reason))
        elif not any(m.change is not None for m in found):
            it.notes.append(f"{code}: " + text("empty"))

    newest.sort(key=lambda m: (m.day, m.order), reverse=True)
    takings = _takings(it, newest, omitted)
    it.unread[:] = dict.fromkeys(it.unread)
    if retry:
        it.notes.append(it.text("again", items=", ".join(retry)))
    it.notes.extend(text(key) for key in omitted)
    it.notes.extend(it.word("cmp.goods.unread", name=stock_answers.label(it.language, reg), reg=reg) for reg in it.unread)
    it.notes.append(text("drafts"))

    if any(spec.get(k) for k in _DATES):
        it.notes.append(text("whole"))
    ranked, it.outer.open_items = [], set()
    for code, (one, card) in items.items():
        found, stock, changed, reason, cut = histories[code]
        serial = card.get("SerNrf") == "1"
        total, difference, remarks = balances(found), None, []
        if not cut and stock is not None and reason not in ("varieties", "consignment") and "ItemStatusVc" not in one.unread:
            if not changed:
                difference = stock.total() - total.total()
            gaps = {p for p in stock.keys() | total.keys() if p not in changed and stock[p] != total[p]}
            if gaps and not difference and not serial:
                remarks.append(text("places"))
            days = {m.day for m in below_zero(found) if m.place not in changed and m.place not in gaps}
            if days:
                remarks.append(text("day") if len(days) == 1 else text("days", n=len(days)))
        if not cut:
            different = sum(None not in (c.counted, c.stock) and (not wh or c.place == wh) for c in counts(takings, code, found))
            if different:
                remarks.append(text("counted", n=different))
        if unusual := odd_costs(found):
            remarks.append(text("unusual", n=len(unusual)))
        if remarks or (difference and not serial):
            it.outer.open_items.add(code)
        if serial and not cut:
            remarks.insert(0, text("numbers"))
        last = next((m.day for m in reversed(found) if m.change is not None), "")
        row = [code, card.get("Name", ""), "" if stock is None else _printed(stock.total()),
               "" if cut else _printed(total.total()), "" if difference is None else _printed(difference),
               "" if cut else last, "; ".join(remarks)]
        ranked.append(((serial, -abs(difference or 0)), row))
    ranked.sort(key=lambda pair: pair[0])
    return title, [row for _, row in ranked], it.notes


def run(reader, spec, language, hr_gate, today, *, full_table=False, filtered=False):
    many = several(spec)
    it = _Item(reader, language, hr_gate, today, item_overview.MANY_SECONDS if many else item_overview.SECONDS)

    def text(key, **values):
        return it.word("cmp.moves." + key, **values)

    title, typed = it.word("cmp.goods.history_name"), spec["item"].strip()
    reader.unread = it.unread
    if "," in typed or ":" in typed:
        cards, failed = _key(it, "INVc", stock_answers.CARD, typed)
        if not cards and not failed and ":" in typed:
            cards = it.read("cmp.confirm.check_items", "INVc", stock_answers.CARD, codes={typed})
        if failed or (many and cards is None):
            return dict(error="comparison_incomplete", why=it.word("cmp.goods.unread", name=it.word("cmp.goods.item"), reg="INVc"))
        if many and not cards:
            return _table(it, title, text, spec)
        card, why = (cards[0], None) if cards else (None, it.word("cmp.goods.unknown"))
        if many:
            reader.single_item = card["Code"]
    else:
        card, why = item_overview._find(it, typed)
    if not card:
        if it.unread:
            it.unread[:] = ["INVc"]
        return title, [], [why]

    code, wh = card["Code"], spec.get("warehouse", "").strip()
    found, stock, changed, reason, cut = _history(it, card, wh)

    intro = " ".join(filter(None, (code, card.get("Name"))))
    if stock is not None:
        amount = f"{it.shown(stock.total())} {card.get('Unittext', '')}".strip()
        intro += ": " + (it.word("cmp.goods.single", q=amount, wh=wh) + "." if wh else it.word("cmp.goods.multiple", q=amount))
    it.notes.append(intro)
    if card.get("ItemType") != "1":
        it.notes.append(_nonstock(it, card))
    elif reason:
        it.notes.append(text(reason))
    if reason in ("varieties", "consignment") or "ItemStatusVc" in it.unread:
        stock = None

    omitted, takings = [], []
    if not cut and (left := it.reader.remaining()) > 0:
        with time_limit(it.reader, left / 2):      # the stocktakings must not use the time of the history
            takings = _takings(it, reversed(found), omitted)
    reader.cut = cut or it.reader.remaining() <= 0
    if reader.cut:
        stock, takings = None, []
    _checks(it, text, found, stock, changed, takings, card, wh)

    table = [m for m in reversed(found) if m.change is not None]
    start, end = (spec.get(k) for k in _DATES)
    shown = [m for m in table if (not start or m.day >= start) and (not end or m.day <= end)]
    older = 0
    if not (full_table or filtered) and len(shown) > _SHOWN:
        older = len(shown) - _SHOWN
        shown = shown[:_SHOWN]
    rows = []
    for m in shown:
        if not reader.cut:
            if not m.number:
                m.remarks.append(text("number"))
            if m.kind == "SRVc" and not m.change:
                m.remarks.append(text("value", q=it.shown(m.value)))
        rows.append([m.day, _kind(it, m), m.number, m.place, _printed(max(m.change, 0)), _printed(max(-m.change, 0)),
                     "" if reader.cut else _printed(m.after), "", "" if m.cost is None else _printed(round(m.cost, 4)), " ".join(m.remarks)])
    contacts = _contacts(it, shown, rows, filtered, omitted)
    reader.contacts_missing = "contacts" in omitted
    for m, row in zip(shown, rows):
        row[7] = contacts.get((m.kind, m.number), "")
    if not reader.cut and (start or end or older):
        newer = sum(m.day > end for m in table) if end else 0
        before = table[newer + len(shown):]
        opening = balances(before)
        for place in sorted(opening.keys() | {m.place for m in shown}):
            rows.append(["", text("opening"), "", place, "", "", _printed(opening[place]), "", "", ""])
    if not table and not reader.cut:
        it.notes.append(text("empty"))
    if older:
        it.notes.append(text("older", n=older))
    if reader.cut:
        it.notes.append(it.word("cmp.goods.long", months=stock_answers.HISTORY_MONTHS) if it.long else
                        text("incomplete" if "ItemHistVc" in it.unread else "cut"))
    it.notes.extend(text(key) for key in dict.fromkeys(omitted))
    it.notes.extend(it.word("cmp.goods.unread", name=stock_answers.label(language, reg), reg=reg) for reg in it.unread)
    it.notes.append(text("drafts"))
    return title, rows, it.notes
