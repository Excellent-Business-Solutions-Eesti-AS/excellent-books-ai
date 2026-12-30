"""What to buy for open sales orders. Only the exact shortage after all open purchases can start a new order."""
import json
import re
from collections import Counter, defaultdict
from functools import partial
from itertools import islice

from . import card_notes, goods_way, reports, stock_answers, stock_lasts
from .comparison_texts import decimal_sign, say
from .ledger_check import _value
from .year_check import _valid, time_limit

LABELS = {"supplier": "cmp.pay.spec.supplier", "customer": "cmp.pay.spec.customer",
          "order": "cmp.buy.orders", "until": "cmp.buy.until"}
SPEC = {key: dict(type="date" if key == "until" else "string",
                  label=" / ".join(say(lang, label) for lang in ("en", "et"))) for key, label in LABELS.items()}


def headings(language):
    return [say(language, key) for key in ("cmp.buy.needed", "cmp.way.supplier", "cmp.buy.quantity", "cmp.lasts.remark")]


def add_notes(reader, language, rows, matches, answer):
    """Keep supplier codes outside the table, even when two names coincide or select hides the column."""
    shown = (pair for row, pair in zip(rows, reader.row_suppliers) if matches(row))
    suppliers = {code: name for code, name in islice(shown, len(answer["rows"])) if code}
    if not suppliers:
        return
    codes = list(suppliers)[:20]
    with time_limit(reader, reader.remaining() - 15):
        cards = card_notes.read(reader.session, "CUVc", codes, reader.deadline)
    left = 15000
    omitted = len(suppliers) > len(codes)
    for code, card in cards.items():
        for item in card.get("card_text", []) + card.get("notes", []):
            text = item["text"]
            shown_text = text[:min(500, left)]
            omitted |= len(shown_text) < min(500, len(text))
            if shown_text:
                answer.setdefault("supplier_notes", []).append(dict(
                    supplier=code, name=suppliers[code], text=shown_text,
                    more=len(text) > len(shown_text) or bool(item.get("cut"))))
                left -= len(shown_text)
    failures = [card["notes_unavailable"] for card in cards.values() if "notes_unavailable" in card]
    if failures or omitted:
        key = "cmp.buy.denied" if card_notes.DENIED in failures else "cmp.buy.notes"
        answer["notes"].append(say(language, key))


def fit_notes(answer, language):
    """Keep the original table and purchase plans. Drop the last previews first."""
    notes = answer.get("supplier_notes")
    if not notes or len(json.dumps(answer, ensure_ascii=False)) <= reports.RESULT_CHARS:
        return
    warning = say(language, "cmp.buy.notes")
    if warning not in answer["notes"]:
        answer["notes"].append(warning)
    while notes and len(json.dumps(answer, ensure_ascii=False)) > reports.RESULT_CHARS:
        notes.pop()
    if not notes:
        del answer["supplier_notes"]


def check_spec(spec, language):
    for field in ("supplier", "customer", "order"):
        if field not in spec:
            continue
        value = spec[field]
        label = say(language, LABELS[field])
        if field == "order":
            if not re.fullmatch(r"{0}(?:\s*,\s*{0})*".format(r"[1-9][0-9]*(?:\s*:\s*[1-9][0-9]*)?"), str(value).strip()):
                raise reports.SpecError(say(language, "cmp.buy.numbers", field=label))
        elif type(value) not in (str, int) or not str(value).strip():
            raise reports.SpecError(say(language, "cmp.goods.bad", field=label))
    if "until" in spec and not _valid(spec["until"]):
        raise reports.SpecError(say(language, "cmp.purchases.spec.date", name=say(language, LABELS["until"])))


def _outstanding(row):
    return bool(row.get("ArtCode")) and _value(row, "Quant") > _value(row, "Shipd2")


def _planned(head, row):
    """The planned delivery of one line, "" when there is none. A week number is not a date."""
    typed = row.get("PlanShipRowDate")
    return typed if _valid(typed) else goods_way._planned(head, row)[0]


class Buying:
    def __init__(self, spec, language, today, code=""):
        self.code = code
        self.text = partial(say, language)
        self.language, self.today = language, today.isoformat()
        self.until = spec.get("until")
        self.customer = str(spec.get("customer", "")).strip().casefold()
        # "484,486" or a range "484:486", as everywhere in this connector.
        self.numbers = [[int(n) for n in part.split(":")] for part in str(spec.get("order", "")).split(",") if part]
        self.supplier = str(spec.get("supplier", "")).strip().casefold()
        self.dates, self.selected, self.omitted, self.later = {}, set(), 0, {}
        self.varied, self.places = set(), defaultdict(set)
        self.drafts, self.states = defaultdict(dict), defaultdict(dict)
        self.lines = []

    def orders(self, orders, place):
        """Only the date limits demand, line by line: one order can have goods for this week and for the spring. Customer and
        number select items after stock has been shared."""
        for rows in orders:
            head = rows[0]
            if head.get("Closed") == "1":
                continue
            number, kept, wanted, later, left_out = head.get("SerNr", "0"), [], defaultdict(Counter), set(), False
            for row in rows:
                item, day = row.get("ArtCode", "").upper(), _planned(head, row)
                if _outstanding(row):
                    if self.until and (day or head.get("OrdDate", "")) > self.until:
                        later.add(item)
                        left_out |= not self.code or item == self.code.upper()
                        continue
                    wanted[item][place(row)] += _value(row, "Quant") - _value(row, "Shipd2")
                    if day:
                        self.dates[number, item] = min(day, self.dates.get((number, item), day))
                kept.append(row)
            self.omitted += left_out
            self.later.update({(number, item): wanted[item] for item in later})
            if ((not self.numbers or any(part[0] <= int(number) <= part[-1] for part in self.numbers))
                    and (not self.customer or self.customer == head.get("CustCode", "").casefold())):
                self.selected.add(number)
            if kept:
                yield kept

    def bought(self, line, item, quantity, place):
        """What a purchase line brings. Linked to an order with later goods, it counts only for what that order needs now."""
        left = self.later.get((line.get("OrdNr"), item.upper()))
        if left is None:
            return quantity
        taken = min(quantity, left[place])
        left[place] -= taken
        return taken

    def incoming(self, key, line):
        if line.get("OKFlag") != "1":
            self.drafts[key][line.get("SerNr", "")] = None
        if _value(line, "Shipd1") < _value(line, "Quant"):
            day = goods_way._planned(line, line)[0]
            if not day or day < self.today:
                self.states[key]["cmp.way.late" if day else "cmp.way.none"] = None

    def add(self, row, key, item, location, missed, need, draft):
        if self.selected.isdisjoint(missed):
            return
        day = min((self.dates[n, item.upper()] for n in missed if (n, item.upper()) in self.dates), default="")
        remarks = []
        if draft:
            numbers = list(self.drafts[key])
            names = ", ".join(numbers[:stock_lasts._SHOWN]) + (" …" if len(numbers) > stock_lasts._SHOWN else "")
            remarks.append(self.text("cmp.lasts.drafted", q=self.shown(draft), orders=names))
        if self.states[key]:
            remarks.append(self.text("cmp.way.purchase") + " (" + ", ".join(map(self.text, self.states[key])) + ")")
        self.lines.append((row, item, location or "", day, need, remarks))

    def shown(self, quantity):
        return decimal_sign(self.language, stock_answers._number(quantity))

    def _suppliers(self, reader, read_register, codes, notes):
        """The supplier's row for each item and warehouse, the multiples setting, and why no order can be made."""
        failed = []

        def read(name, register, fields, period=None, **options):
            rows = read_register(register, fields, period=period, **options)
            if rows is None:
                failed.append(self.text("cmp.lasts." + name))
            return rows

        rows, checked = stock_lasts._supplier_rows(read, codes, failed)
        found = defaultdict(list)
        for r in rows:
            found[r.get("ItemCode", "").upper()].append(r)
        choices, broken = {}, False
        for _, item, place, _, need, _ in self.lines:
            if item in checked:
                choice = {}
                candidates = found[item.upper()]
                stock_lasts._choose(choice, [r for r in candidates if r.get("ItemCode") == item] or candidates, place)
                choices[item, place] = choice = choice.get(item.upper(), {})
                normal = _value(choice, "NormPOQty")
                broken |= bool(normal and need % normal)
        multiples = False
        if not failed and broken:       # the setting changes nothing for whole multiples
            settings = read("purchase_settings", "POSettingBlock", "UseNormOrdMult") or []
            multiples = any(r.get("UseNormOrdMult") == "1" for r in settings)
        reason = ""
        if reader.remaining() <= 0:
            reader.supplier_timeout = True
            reason = self.text("cmp.buy.timeout")
        elif failed:
            reason = self.text("cmp.deliver.unread", names=failed[0])
        elif len(checked) < len(codes):
            notes.append(self.text("cmp.buy.cap", n=len(codes) - len(checked)))
        if reason:
            notes.append(reason)
            return {}, False, reason
        return choices, multiples, ""

    def finish(self, reader, read_register, items, notes, unread, split, warehouse, main_stock=None):
        text = self.text
        if self.until:
            notes.append(text("cmp.buy.omitted", day=self.until, n=self.omitted))
        if self.customer or self.numbers:
            notes.append(text("cmp.buy.all"))
        # A supplier filter needs the supplier of every row, not only of what is still to be bought.
        codes = list(dict.fromkeys(item for _, item, _, _, need, _ in self.lines if need or self.supplier))
        if not split:
            self._place(main_stock, read_register)
        choices, multiples, reason = {}, False, ""
        if codes:
            # Keep some seconds to return the stock figures if a supplier read takes too long.
            with time_limit(reader, reader.remaining() - 3):
                choices, multiples, reason = self._suppliers(reader, read_register, codes, notes)
        failed = bool(reason)           # no supplier is known: the figures stay
        if unread:
            reason = text("cmp.deliver.unread", names=", ".join(dict.fromkeys(unread)))
        if split and not reason and (not warehouse or warehouse == text("cmp.none")):
            reason = text("cmp.buy.warehouse")
        rows, ready = [], defaultdict(list)
        reader.row_suppliers = []
        columns = headings(self.language)
        for row, item, place, day, need, remarks in self.lines:
            choice = choices.get((item, place))
            supplier, name = (choice or {}).get("VECode", ""), (choice or {}).get("VEName", "")
            if self.supplier and not failed and self.supplier not in (supplier.casefold(), name.casefold()):
                continue
            quantity = 0 if not need else ""
            if items[item].get("Terminated") == "1":
                remarks.append(text("cmp.lasts.closed"))
            elif not need or failed:
                pass
            elif item in self.varied:
                remarks.append(text("cmp.buy.variety"))
            elif choice is None:
                remarks.append(text("cmp.buy.unchecked"))
            elif not supplier:
                remarks.append(text("cmp.buy.missing"))
            else:
                quantity = stock_lasts.to_order(need, _value(choice, "NormPOQty"), _value(choice, "MinPOQty"), multiples, whole=False)
                quantity = int(quantity) if quantity == int(quantity) else float(quantity)
                if quantity > need:
                    remarks.append(text("cmp.lasts.raised", q=self.shown(need)))
                if place is None:
                    remarks.append(text("cmp.buy.places"))
                else:
                    ready[supplier, place].append(dict(ArtCode=item, Quant=quantity))
            row.update(zip(columns, (day, name or supplier, quantity, "; ".join(remarks))))
            reader.row_suppliers.append((supplier, name))
            rows.append(row)
        if not rows and (self.lines or self.customer or self.numbers):
            notes.append(text("cmp.no_rows"))
        if any(need for _, _, _, _, need, _ in self.lines):
            reader.purchase_orders = dict(calls=[], why=reason) if reason else stock_lasts._calls(ready, warehouse, self.language)
        return rows

    def _place(self, main_stock, read_register):
        """Where the goods must come. Without a choice of warehouse it is the one that all the orders of the item name: an
        order without a warehouse is for the main one. None: they name several, and only an answer by warehouse can tell how
        many each needs. A purchase order for the wrong warehouse would leave the shortage, and the goods bought again."""
        main = ""
        if any(any(self.places[item]) for _, item, _, _, need, _ in self.lines if need):
            main = next((r["MainStock"] for r in main_stock or read_register("MainStockBlock", "MainStock") or [] if r.get("MainStock")), "")
        for at, (row, item, _, *rest) in enumerate(self.lines):
            places = {"" if place == main else place for place in self.places[item]}
            self.lines[at] = (row, item, places.pop() if len(places) == 1 else None, *rest)
