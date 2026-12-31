"""Stock now, its history and the stock documents still waiting in Books."""
import re
from calendar import monthrange
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal
from functools import partial

from . import control, erp, ledger_check, privacy, receipts_to_confirm, records, reports, year_check
from .comparison_texts import TEXTS, plural, say

HISTORY_ROWS = records.READ_CAP
HISTORY_MONTHS = 24
_LISTED = 5
HISTORY = "ArtCode SerNr Location FileName TransNr TransDate Qty StockAffectf Invalid"
OPEN = {"ORVc": ("OSFlag SerNr Closed OKFlag Location PlanShip OrdDate Reserved", "ArtCode Quant Shipd2 Shipd1 Location"),
        "POVc": ("OSFlag SerNr Closed OKFlag Location PlanShip TransDate", "ArtCode Quant Shipd2 PlanShipRow")}
CARD, STATUS, SETTINGS = "Code Name ItemType Terminated Unittext Unittext2 SerNrf", "Code Location Instock Instock2 Variety", "MainStock BKSHUpdOnPU"
_DOCS = {
    "SHVc": ("deliveries", "Ship", "ShipDate Location Invalid OrderNr"),
    "PUVc": ("goods_receipts", "Quant", "TransDate Location Invalid"),
    "StockMovVc": ("stock_movements", "Quant", "TransDate SentTransDate OrdTransDate RegDate FrLocation ToLocation Invalid"),
    "SDVc": ("write_offs", "Qty", "TransDate Location Invalid"),
    "RetVc": ("returns", "Quant", "TransDate Location Invalid"),
    "RetPUVc": ("returns", "Quant", "TransDate Location Invalid"),
    "StockTakeVc": ("stocktakings", "Qty", "TransDate Location"),
}
_KINDS = tuple(dict.fromkeys(kind for kind, *_ in _DOCS.values()))
_HAPPENED = (r"what happened to (?:this |the |my |our |these )?(?:item|article|product)s?|mis (?:juhtus|on juhtunud|on toimunud|toimus) (?:selle |nende )?(?:artikl(?:i|ite)ga|too(?:te|dete)ga)|"
             r"mis on artikl(?:i|ite)ga \S+ .*\b(?:toimunud|juhtunud)|"
             r"mitä (?:tälle |näille )?tuotte(?:elle|ille) .*?tapahtui|mitä (?:tälle )?tuotteelle tapahtui|"
             r"kas notika ar (?:šo |šiem )?artikul(?:u|iem)|kas nutiko (?:šiai |šioms )?prek(?:ei|ėms)|"
             r"hva (?:skjedde|har skjedd) med (?:denne |disse )?artik(?:kel(?:en)?|lene?)|"
             r"vad (?:hände|har hänt) med (?:den här |de här )?artik(?:eln?|larna)|"
             # The shelf against Books: only with a word for the item or the place.
             r"(?:shelf|shelves|warehouse|items?)\b.*\b(?:less|fewer|more) than (?:the )?books|(?:less|fewer|more)\b.*\b(?:shelf|shelves|warehouse|items?)\b.*\bthan (?:the )?books|"
             r"(?:laos|riiuli[ls]|artikl\w+)\b.*\b(?:vähem|rohkem) kui books")
# These words name another subject, whatever happened to the item.
_MONEY = r"\b(?:sales|sold|prices?|costs|value|valuation|accounts?|margins?|\w*müü[gk]\w*|\w*hin(?:d|na|da|nad|du)\w*|\w*väärtus\w*|\w*konto\w*)\b"
_ELSEWHERE = _MONEY + (r"|\b(?:orders?|invoices?|bills?|groups?|cards?|count(?:s|ed|ing)?|stocktak\w*|"
                       r"\w*tellimus\w*|\w*arve[ltdg]?\w*|\w*grup\w*|\w*inventuur\w*)\b")
_ITEM = (r"\b("
         r"where did (my |our |the )?stock go|kuhu .*?(?:laoseis|artikkel \S+|artikli \S+ (?:laoseis|kogus)) .*?(?:kadus|kadunud)|where did item \S+ go|stock of (one |an? )?item|"
         r"kuhu\b(?=.*\blaost\b).*\bkadu(?:s|sid|nud)\b|"
         r"(?:free|available) to promise\b|(?:mitu|palju)\b(?=.*\b(?:laos\w*|riiuli[ls]|tükki)\b).*\blubada\b|"
         r"item stock|(?:ühe )?artikli laoseis|how much of \S+(?: \S+)? is (?:free|in stock)|"
         r"how (?:much|many) .*?\b(?:can|could) (?:we|i|you) (?:still )?sell|free to sell|can (?:still )?be sold(?! off)|"
         r"available (?:stock|quantity) (?:of |for )?(?:an? |one )?item|palju .*?\b(?:saame|saab|saan|võime) .*?müüa|"
         r"how many \S+ are on hand|palju on \S+ .*?laos .*?vaba|"
         r"palju artiklit \S+ on laos|stock shows .*?deliver only|laos on .*?lähetada ainult|"
         r"(?:item|artiklit|artikli|artikkel) \S+.*?(?:in stock|vaba|laos)|(?:in stock|free) for item \S+)")
_WAITING = (r"\b(?:stock (?:documents?|paperwork|counts?)|deliver(?:y|ies)|goods receipts?|stock movements?|write-offs?|returns?|stocktakings?|"
            r"laodokumen\w*|lähetus\w*|laosissetulek\w*|laoliikumis\w*|laomahakandmis\w*|tagastus\w*|inventuur\w*)\b")
# "Confirm the goods receipts" asks for the list with its ready call. One receipt by number, why and how are other questions.
_TO_CONFIRM = (r"^(?!.*\b(?:why|can't|cannot|how|undo|reverse|cancel|remove|miks|ei saa|kuidas|tühista\w*|tagasi)\b)(?!.*\d{3}).*(?:\bconfirm(?:ing|ation)?\b.*\bgoods receipts\b|"
               r"\bgoods receipts\b.*\bconfirm(?:ing|ation)?\b|\bkinnita(?!tud)\w*\b.*\b(?:lao|kauba )sissetulekud\b|"
               r"\b(?:lao|kauba )sissetulekud\b.*\bkinnita(?!tud))")
_LESS = r"\b(?:less (?:is )?free than (?:in )?stock|vaba .*?vähem kui laos|vähem vaba kui laos|vaba kogus väiksem kui laokogus)\b"
_OTHER = (r"\b(?:valu(?:e|ation)|sold|unsold|dead stock|slow.moving|what (?:to |should we )(?:buy|purchase)|stock list|"
          r"safety stock|how much should we (?:buy|purchase)|miinimumvaru|palju .*?juurde osta|how do i confirm|kuidas kinnitada|"
          r"all (?:the )?(?:items|products)|stock of items|every item|by item|invoices?|payments?|(?<!on )orders?\b|"
          r"laoväärtus|väärtus|müümata|müüdud|"
          r"artikleid|artiklite|seisev kaup|puudujääk|mida .*?osta|kõigi|kõik|(?:müügi|ostu)?(?:tellimus|arve)|makse|tasumis|laekumis)")


def matches(item, question, keywords):
    for text in (question, keywords):
        text = (text or "").casefold().replace("’", "'")
        if re.search(_TO_CONFIRM, text):
            return not item
        if re.search(_OTHER, re.sub(r"\b(?:purchase orders? due|ostutellimused saabuvad|can (?:still )?be sold)\b", "", text)):
            return False
        pending = re.sub(r"\b(?:excluding|exclude|without|except|no|not) (?:the )?drafts?\b", "", text)
        if re.search(_WAITING, text) and re.search(r"\b(unconfirmed|unapproved|not (?:yet )?(?:confirmed|approved)|pending|drafts?|kinnitamata|vastu võtmata)\b", pending):
            return not item
        if re.search(_ITEM, text):
            return item
        if re.search(_LESS, text):
            return not item
    return False


def _text(language, key, **values):
    if "count" in values:
        return plural(language, "cmp.goods." + key, **values)
    fields = {k: _number(v) if isinstance(v, Decimal) else v for k, v in values.items()}
    return say(language, "cmp.goods." + key, **fields)


def entry(make, rid, item):
    title, question = ("title", "question") if item else ("waiting", "held")
    spec = {}
    for key in ("item", "warehouse", "history" if item else "kind"):
        label = " / ".join(_text(lang, key) for lang in ("en", "et"))
        spec[key] = dict(type="string", label=label + (" · " + ", ".join(_KINDS) if key == "kind" else ""))
    if item:
        for field in ("sStartDate", "sEndDate"):
            spec[field] = dict(type="date", label=" / ".join(say(lang, "cmp.moves." + field) for lang in ("en", "et")))
        spec["item"].update(required=True, label=spec["item"]["label"] + " · several items in one call: A,B,C")
    doc = make(rid, "modIN", _text("en", title), _text("et", title), _text("en", question),
               _text("et", question), _ITEM if item else _WAITING, spec)
    if item:
        doc["verified"]["spec"] = {"item": "A"}
    return doc


def check_spec(item, spec, language):
    for key in ("item", "warehouse"):
        if key in spec or (item and key == "item"):
            if not isinstance(spec.get(key), str) or not spec[key].strip():
                raise reports.SpecError(_text(language, "bad", field=_text(language, key)))
    for key, choices in (("history", ("yes", "no")), ("kind", _KINDS)):
        if key in spec and spec[key] not in choices:
            raise reports.SpecError(_text(language, "choose", field=key, choices=", ".join(choices)))
    if item:
        from . import item_movements
        item_movements.check_spec(spec, language, date.today())


def headings(item, language, spec):
    if spec and spec.get("history") == "yes":
        from . import item_movements
        return item_movements.headings(language, spec)
    keys = "warehouse stock deliveries reserved free sales purchases" if item else "document number date days warehouse rows contents effect"
    return [_text(language, k) for k in keys.split()]


def excel_spec(field, value, language):
    return _text(language, field), value == "yes" if field == "history" else value


def _quantity(row, key):
    return Decimal(row.get(key) or 0)


def _filtered(reader, reg, names, code, today, *, range_only=False):
    """Page a single repeated key by offset. A date window always needs both ends."""
    from . import comparisons

    key = names[0]
    params = dict(fields=",".join(names), timeout=records.TIMEOUT, limit=records.READ_CAP + 1)
    if code and not (":" in code or "%" in code):
        params.update(sort=key, range=f"{code}:{code}")
    elif range_only:
        raise OSError
    if reg == "ItemHistVc":
        params["limit"] = HISTORY_ROWS + 1
    rows = []
    while True:
        if code and "range" not in params:
            params["filter." + key] = code
        try:
            reply = reader.rest_get("/" + reg, **params)
        except OSError:
            if range_only or reader.last_status != 200 or "range" not in params:
                raise
            del params["range"], params["sort"]
            continue
        page = records.list_records(reply.body, reg)
        limit = params["limit"] - 1
        if reg == "ItemHistVc" and len(page) > limit and "filter.TransDate" not in params:
            year, month = divmod(today.year * 12 + today.month - 1 - HISTORY_MONTHS, 12)
            start = today.replace(year=year, month=month + 1, day=min(today.day, monthrange(year, month + 1)[1]))
            params.update({"filter.TransDate": f"{start}:{today}", "limit": records.READ_CAP + 1})
            continue
        rows.extend(r for r in page[:limit] if (not code or r.get(key, "").casefold() == code.casefold())
                    and ("filter.TransDate" not in params or str(start) <= r.get("TransDate", "") <= str(today)))
        if len(page) <= limit:
            return privacy.mask_private_keys(rows)[0], "filter.TransDate" in params
        params["offset"] = params.get("offset", 0) + limit
        if params["offset"] >= comparisons.LIMIT:
            raise OSError


def _documents(read, spec, main, registers=_DOCS, unresolved=None):
    item, warehouse = spec.get("item", "").strip().upper(), spec.get("warehouse", "").strip()
    for reg, (kind, amount, fields) in _DOCS.items():
        if reg not in registers or spec.get("kind", kind) != kind:
            continue
        lines = "ArtCode " + amount + {"SHVc": " Location OrdRow", "PUVc": " Location"}.get(reg, "")
        for doc in read(reg, "OKFlag SerNr " + fields, lines):
            head = doc[0]
            if head.get("OKFlag") == "1" or head.get("Invalid") == "1":
                continue
            movement = reg == "StockMovVc"
            day = head.get("ShipDate" if reg == "SHVc" else "TransDate", "")
            if movement:
                day = day or head.get("SentTransDate") or head.get("OrdTransDate") or head.get("RegDate", "")
            amounts, matched = Counter(), []
            for line in doc:
                code = line.get("ArtCode", "").upper()
                wh = line.get("FrLocation" if movement else "Location") or main
                to = line.get("ToLocation", "") if movement else ""
                if not code or (item and item != code):
                    continue
                if not wh and unresolved is not None:
                    unresolved.add(reg)
                    continue
                if warehouse and warehouse not in (wh, to):
                    continue
                matched.append(line)
                amounts[code, wh, to] += _quantity(line, amount)
            if matched or not (item or warehouse):
                yield reg, head.get("SerNr", ""), day, matched, amounts


def _number(q):
    value = format(q, "f") if isinstance(q, Decimal) else str(q)
    return value.rstrip("0").rstrip(".") if "." in value else value


def _list(text, parts, sep=", ", suffix="", total=None):
    shown = (sep.join(parts[:_LISTED]) + suffix).rstrip(".")
    more = (len(parts) if total is None else total) - _LISTED
    return shown + (" " + text("more", n=more) if more > 0 else "")


def _waiting(docs, text, today):
    rows, counts, oldest, held = [], Counter(), {}, Counter()
    for reg, number, day, lines, amounts in docs:
        counts[reg] += 1
        if year_check._valid(day):
            oldest[reg] = min(day, oldest.get(reg, day))
        else:
            day = ""
        if reg == "SHVc":
            held.update(amounts)
        wh = ", ".join(dict.fromkeys(a + (" → " + b if b else "") for _, a, b in amounts))
        days = (today - today.fromisoformat(day)).days if day else ""
        codes = list(dict.fromkeys(code for code, _, _ in amounts))
        parts = [f"{code}: {_number(q)}" + (f" ({loc})" if ", " in wh else "")
                 for (code, loc, _), q in amounts.items() if code in codes[:3]]
        cell = ", ".join(parts) + (" " + text("more", n=len(codes) - 3) if len(codes) > 3 else "")
        rows.append((text(reg), number, day, days, wh, len(lines), cell, text("hold." + reg) if lines else ""))
    rows.sort(key=lambda r: (r[2] or "~", int(r[1] or 0)))
    parts = [text(reg, count=n) + (" (" + text("oldest", day=year_check._show(oldest[reg])) + ")" if reg in oldest else "")
             for reg, n in counts.items()]
    notes = [text("header", count=len(rows)) + (": " + ", ".join(parts) if parts else "") + "."]
    ranked = [(code, wh, q) for (code, wh, _), q in held.most_common() if q]
    if ranked:
        common = len({wh for _, wh, _ in ranked[:5]}) == 1
        parts = [f"{code} {_number(q)}" + (f" ({wh})" if wh and not common else "") for code, wh, q in ranked[:5]]
        wh = ranked[0][1]
        items = _list(text, parts, suffix=f" ({wh})" if common and wh else "", total=len(ranked))
        notes.append(text("promised", items=items))
    return rows, notes


def _kind(text, kind, n=1):
    if not kind.endswith("Vc") or "cmp.goods." + kind not in TEXTS:
        return kind
    if n > 1:
        return text(kind + ".plural")
    return text(kind + ".short") if kind in ("RetVc", "RetPUVc") else text(kind).lower()


def _change(text, plus, minus):
    if plus and minus:
        return text("both", a=plus, b=minus)
    return _number(plus or minus) + " " + text("out" if minus else "in").lower()


def _differences(stock, balance, text, serial, *, changed=(), blank="", shown=_number, limit=None):
    """Explain serial counting once, after the last difference the answer will show."""
    key = "serial_difference" if serial else "mismatch"
    notes = [text(key, wh=wh or blank, a=shown(stock[wh]), h=shown(balance[wh]))
             for wh in sorted(stock.keys() | balance.keys()) if wh not in changed and stock[wh] != balance[wh]]
    if serial and notes and (limit is None or limit > 0):
        last = len(notes) if limit is None else min(limit, len(notes))
        notes[last - 1] += " " + text("serial_reason")
    return notes


def _history(rows, warehouse, stock, missing, window, text, odd, serial):
    grouped, latest = Counter(), {}
    received = False
    for r in rows:
        kind, wh = r.get("FileName", ""), r.get("Location", "")
        if kind.startswith("Fut") or r.get("Invalid") == "1":
            continue
        if r.get("StockAffectf") != "1" and kind != "StockTakeVc":
            continue
        received |= kind in ("PUVc", "RetVc", "ProdVc", "ProdOperationVc")
        if warehouse and wh != warehouse:
            continue
        key = kind, r.get("TransNr", ""), wh
        grouped[key] += _quantity(r, "Qty")
        latest[key] = max(latest.get(key, ("", 0)), (r.get("TransDate", ""), int(r.get("SerNr", 0))))
    balance, by_kind, numbers = Counter(), defaultdict(Counter), defaultdict(set)
    recent, invoices, counted, total = [], [], False, 0
    for key in sorted(grouped, key=latest.get, reverse=True):
        kind, number, wh = key
        day, q = latest[key][0], grouped[key]
        if kind == "StockTakeVc":
            detail = text("stocktake", n=number, q=q)
            counted |= total < 5
        else:
            plus, minus = max(q, 0), max(-q, 0)
            if not q:
                continue
            balance[wh] += q
            numbers[kind].add(number)
            by_kind[kind]["in"] += plus
            by_kind[kind]["out"] += minus
            if kind == "IVVc":
                invoices.append(text("invoice" if minus else "invoice_in", n=number, q=minus or plus))
            if total < 5:
                detail = f"{_kind(text, kind)} {number}".rstrip() + f", {_change(text, plus, minus)}"
        if total < 5:
            recent.append(f"{year_check._show(day)} {detail} ({wh})".strip())
        total += 1
    if invoices:
        odd.append(_list(text, invoices, " ") + ".")
    if not window and not {"ItemHistVc", "ItemStatusVc"}.intersection(missing):
        odd.extend(_differences(stock, balance, text, serial, limit=_LISTED - len(odd)))
        if any(stock.values()) and not received:
            odd.append(text("no_receipt"))
    parts, notes = [], []
    for kind in dict.fromkeys(["PUVc", *_DOCS, *by_kind]):
        if kind in by_kind:
            n, amounts = len(numbers[kind]), by_kind[kind]
            change = _change(text, amounts["in"], amounts["out"])
            parts.append(f"{_kind(text, kind, n)} {change}" + (f" ({n})" if n > 1 else ""))
    if parts:
        notes.append(text("window" if window else "movements", months=HISTORY_MONTHS, items=_list(text, parts)))
    if recent:
        items = _list(text, recent, "; ", total=total)
        notes.append(text("latest", items=items) + (" " + text("count") if counted else ""))
    return bool(grouped), notes


def _item(read, card, status, settings, spec, text, missing, window):
    from . import comparisons

    warehouse, main = spec.get("warehouse", "").strip(), settings.get("MainStock", "")
    code, stock = card["Code"], Counter()
    for (_, wh), qty in comparisons._quantities({"ItemStatusVc": status}, True).items():
        if not warehouse or wh == warehouse:
            stock[wh] += qty
    held, reserved, extra, sales, purchases = (Counter() for _ in range(5))
    orders, reservations, incoming, deliveries, zeros, receipts = [], [], [], [], [], []
    urgent, odd, numbers, units = [], [], [], []
    unresolved = set() if "MainStockBlock" in missing else None
    shipped, rewrite = Counter(), False
    for _, number, day, lines, amounts in _documents(read, spec, main, ("SHVc",), unresolved):
        for (_, wh, _), q in amounts.items():
            held[wh] += q
        for line in lines:
            shipped[line.get("OrderNr"), line.get("OrdRow", "0")] += _quantity(line, "Ship")
        if quantity := amounts.total():
            date = text("list_date", day=year_check._show(day)) if day else ""
            deliveries.append(text("delivery", n=number, date=date, q=quantity))
        else:
            zeros.append(text("zero", n=number))
    open_sales = read("ORVc", *OPEN["ORVc"])
    for row in read("StockReservVc", "ArtCode SerNr Donef FromLocation Quant QuantDone"):
        wh = row.get("FromLocation") or main
        if row.get("ArtCode", "").casefold() != code.casefold() or row.get("Donef") == "1":
            continue
        if not wh and unresolved is not None:
            unresolved.add("StockReservVc")
        elif not warehouse or wh == warehouse:
            q = _quantity(row, "Quant") - _quantity(row, "QuantDone")
            reserved[wh] += q
            extra[wh] += q
            reservations.append(text("reservation", n=row.get("SerNr", ""), wh=wh, q=q))
    open_purchases = read("POVc", *OPEN["POVc"])
    for reg, target, docs in (("ORVc", sales, open_sales), ("POVc", purchases, open_purchases)):
        sale = reg == "ORVc"
        for doc in docs:
            for i, row in enumerate(doc):
                wh, n = row.get("Location") or main, row.get("SerNr", "")
                if row.get("Closed") == "1" or row.get("ArtCode", "").casefold() != code.casefold():
                    continue
                q, sent = _quantity(row, "Quant"), _quantity(row, "Shipd2")
                if (left := q - sent) <= 0:
                    continue
                marked = sale and row.get("Reserved") == "1"
                if not wh and unresolved is not None:
                    unresolved.update((reg, "StockReservVc") if marked else (reg,))
                    continue
                if warehouse and wh != warehouse:
                    continue
                target[wh] += left
                plan = row.get("PlanShipRow") or row.get("PlanShip")
                planned = text("planned", day=year_check._show(plan) if year_check._valid(plan) else plan) if plan else ""
                day = row.get("OrdDate" if sale else "TransDate")
                date = text("list_date" if sale else "dated", day=year_check._show(day)) if day else ""
                if sale:
                    rewrite |= not warehouse and shipped.get((n, str(i)), left) < left
                    if (on_deliveries := _quantity(row, "Shipd1")) > sent:
                        planned = text("on_draft", q=on_deliveries - sent) + planned
                    if marked:
                        reserved[wh] += left
                        extra[wh] += max(0, q - max(sent, on_deliveries))
                        planned = ", " + text("reserved").lower() + planned
                    orders.append((not marked, -left, text("sale", n=n, date=date, q=q, left=left, detail=planned)))
                else:
                    line = text("purchase", n=n, date=date, q=left)
                    if row.get("OKFlag") != "1":
                        line += text("unconfirmed")
                    incoming.append(line + (planned or text("undated")))
    for reg, number, day, lines, amounts in _documents(read, spec, main, _DOCS.keys() - {"SHVc", "StockTakeVc"}):
        for (_, wh, to), q in amounts.items():
            detail = (text("transfer", wh=wh, to=to, q=q) if reg == "StockMovVc" else
                      _change(text, q, 0) if reg in ("PUVc", "RetVc") else _change(text, 0, q))
            receipts.append(f"{_kind(text, reg)} {number} ({detail})")
    history = read("ItemHistVc", HISTORY, key=code)
    if card.get("SerNrf") in ("1", "2"):
        numbers = [f"{r.get('Serial', '')} ({r.get('Location', '')}, {_number(_quantity(r, 'Quant'))})"
                   for r in read("SerBalVc", "Item Serial Location Quant", key=code)
                   if _quantity(r, "Quant") and (not warehouse or warehouse == r.get("Location"))]
    varieties = any(r.get("Variety") for r in status)
    if card.get("Terminated") == "1" and any(stock.values()):
        odd.append(text("closed", count=stock.total(), q=_number(stock.total())))
    rewrite = rewrite and settings.get("BKSHUpdOnPU") == "1"
    blind = varieties or {"MainStockBlock", "ItemStatusVc", "SHVc", "ORVc", "StockReservVc"}.intersection(missing)
    unknown = missing.keys() | (unresolved or set())
    places = sorted(stock.keys() | held.keys() | reserved.keys() | sales.keys() | purchases.keys())
    rows, unit, multiple = [], card.get("Unittext", ""), len(places) > 1
    intro = " ".join(filter(None, (code, card.get("Name"))))
    focus = warehouse or (main if main and main in places else max(places, key=stock.__getitem__, default=None))
    for wh in places:
        a, b, c = stock[wh], held[wh], reserved[wh]
        free = a - b - extra[wh]
        rows.append((wh, "" if "ItemStatusVc" in missing else a, "" if "SHVc" in unknown else b,
                     "" if "ORVc" in missing or "StockReservVc" in unknown else c, "" if blind else max(0, free),
                     "" if "ORVc" in unknown else sales[wh], "" if "POVc" in unknown else purchases[wh]))
        if free < 0 and not blind:
            urgent.append(text("short", wh=wh, q=-free))
        if wh == focus and "ItemStatusVc" not in missing:
            amount = f"{_number(stock.total())} {unit}".strip()
            if multiple:
                intro += ": " + text("multiple", q=amount) + " " + text("place", wh=wh, q=a)
            else:
                intro += ": " + (text("single", wh=wh, q=amount) if wh else text("place", wh=text("total"), q=amount))
            if not blind:
                intro += text("all") if a > 0 and a == b and not c else "".join(
                    text(key, q=q) for key, q in (("on_delivery", b), ("set_aside", c), ("available", max(0, free))) if q)
        if a < 0:
            urgent.append(text("negative", wh=wh, q=a))
        if card.get("Unittext2") and "ItemStatusVc" not in missing:
            second = sum(_quantity(r, "Instock2") for r in status if r.get("Location", "") == wh)
            units.append((f"{wh}: " if multiple else "") + text("second", b=second, unit2=card["Unittext2"]))
    # Shortages come first and share the five places with the history warnings.
    has_history, summaries = _history(history, warehouse, stock, missing, window, text, urgent, card.get("SerNrf") == "1")
    if not rows and not missing and not has_history and not window:
        waiting = [text("pending", items=_list(text, receipts))] if receipts else []
        return [], [text("empty", wh=warehouse) if warehouse else text("none", code=code)] + waiting
    if multiple:
        rows.append((text("total"), *("" if "" in col else sum(col) for col in list(zip(*rows))[1:])))
    notes = [intro.rstrip(".") + "."]
    if deliveries or (rewrite and zeros):
        total = len(deliveries) + (len(zeros) if rewrite else 0)
        shown = text("shipments", items=", ".join(deliveries[:5])) if deliveries else ""
        if rewrite and len(deliveries) < 5:
            shown = " ".join(filter(None, [shown, *zeros[:5 - len(deliveries)]]))
        notes.append(_list(text, [shown], total=total) + ".")
    orders = [line for _, _, line in sorted(orders, key=lambda order: order[:2])]
    for key, parts in (("orders", orders), ("", reservations), ("", incoming), ("pending", receipts)):
        if parts:
            items = _list(text, parts, ", " if key else ". ")
            notes.append(text(key, items=items) if key else items + ".")
    if urgent or odd:
        notes.append(_list(text, urgent + odd, " ") + ".")
    if varieties:
        notes.append(text("varieties"))
    notes.extend(summaries)
    if rewrite:
        notes.append(text("rewrite"))
    if numbers:
        notes.append(text("numbers") + ": " + _list(text, numbers) + ".")
    if units:
        notes.append(_list(text, units, ". ") + ".")
    if not varieties:
        notes.append(text("formula"))
    return rows, notes


_LABELS = {"INVc": "item", "MainStockBlock": "warehouse", "StockReservVc": "reserved", "ItemStatusVc": "stock",
           "SHVc": "deliveries", "ORVc": "sales", "POVc": "purchases", "ItemHistVc": "history_name", "SerBalVc": "numbers"}


def label(language, reg):
    return _text(language, _LABELS.get(reg, reg))


def once(reader, key, fresh):
    """The records of a register that several items of one answer share: read once, also when the read fails, and only the
    documents and rows with one of the items are kept. Else every item would go through all open orders again."""
    if reader.common is None:
        return fresh()
    if key not in reader.common:
        rows = fresh()
        if isinstance(rows, list) and any("ArtCode" in str(part).split() for part in key):
            rows = [doc for doc in rows if any(r.get("ArtCode", "").casefold() in reader.wanted for r in (doc if isinstance(doc, list) else (doc,)))]
        reader.common[key] = rows
    return reader.common[key]


def run(reader, rid, spec, language, hr_gate, select, where, sums, group_by, max_rows, full_table):
    from . import comparisons

    text = partial(_text, language)
    item = rid == comparisons.ITEM_STOCK
    header = headings(item, language, spec)
    if item and sums:
        raise reports.SpecError(text("no_sum"))
    today, missing, window = comparisons.date.today(), {}, []
    reader.unread = missing

    def read(reg, fields, lines="", *, key=""):
        if key:
            return fresh(reg, fields, lines, key)
        rows = once(reader, (reg, fields, lines), lambda: None if (rows := fresh(reg, fields, lines)) == [] and reg in missing else rows)
        if rows is None:
            missing[reg] = text("unread", reg=reg, name=label(language, reg))
        return rows or []

    def fresh(reg, fields, lines="", key=""):
        head, matrix = fields.split(), lines.split()
        names = head + matrix
        if item and reader.brief and (reg == "SerBalVc" or reg in _DOCS and reg != "SHVc"):
            return []           # inside another answer: only what the figures of the warehouses need
        if reg == "ItemHistVc" and reader.common is not None:
            return []           # one of several items: its history can take long and has its own turn
        try:
            if reader.remaining() > 0 and not (hr_gate(register=reg) or records._read_refusal(reg, head[0], names)
                                               or comparisons._listing(reader.session, reg, names)):
                if key or reg == "StockReservVc":
                    data, short = _filtered(reader, reg, names, key, today)
                    if not data and reg == "INVc" and "," in key and ":" in key:
                        # A colon can turn a filter into a span. Verify the miss before splitting the code.
                        data = comparisons._cards(reader, reg, head, {key}, language)
                    if short:
                        window.append(text("long", months=HISTORY_MONTHS))
                elif reg == "POVc":
                    data = comparisons._still_open(lambda fields, period, filters: comparisons._read(
                        reader, rid, reg, fields, matrix, {"warehouse": ""}, language, period=period, filters=filters), reg, head)
                else:
                    data = comparisons._read(reader, rid, reg, head, matrix, {"warehouse": ""}, language,
                                             period="0" if reg in _DOCS else "1" if reg == "ORVc" else None)
                if isinstance(data, list) and reader.remaining() > 0:
                    amounts = {"Instock", "Instock2", "Quant", "QuantDone", "Qty", "Ship", "Shipd1", "Shipd2"}.intersection(names)
                    for doc in data:
                        for row in doc if matrix else (doc,):
                            if any(not _quantity(row, k).is_finite() for k in amounts):
                                raise ArithmeticError
                    return data
        except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
            raise
        except (OSError, erp.HTTPException, erp.ErpError, ArithmeticError):
            pass
        missing[reg] = text("unread", reg=reg, name=label(language, reg))
        return []

    if reader.remaining() <= 0:
        return comparisons._incomplete("INVc" if item else "MainStockBlock", 0, None, language, slow=True)
    stocked = False
    if item:
        cards = read("INVc", CARD, key=spec["item"].strip())
        if not cards:
            if missing:
                return dict(error="comparison_incomplete", why=missing["INVc"])
            return dict(error="no_such_item", why=text("unknown"))
        card = cards[0]
        stocked = card.get("ItemType") == "1"
        if stocked:
            status = read("ItemStatusVc", STATUS, key=card["Code"])
        else:
            rows, notes = [], [text("nonstock", code=card["Code"], kind=text(card.get("ItemType", "0")))]
    if stocked or not item:
        settings = (read("MainStockBlock", SETTINGS if item else "MainStock") or [{}])[0]
        if item:
            rows, notes = _item(read, card, status, settings, spec, text, missing, window)
        else:
            docs = list(_documents(read, spec, settings.get("MainStock", "")))
            rows, notes = _waiting(docs, text, today)
            notes.append(text("wait"))
        if missing:
            notes[0] = text("partial") + (" " + notes[0] if item or rows else "")
        notes[1:1] = list(missing.values()) + window
    records_out = [dict(zip(header, map(ledger_check._printed, row))) for row in rows]
    matches = comparisons._exact(records_out, where, code_fields=(text("warehouse"), text("number")))
    answer = reports.postprocess(records_out, select, where, sums, group_by, len(rows) if full_table else max_rows,
                                 prepared_where=matches)
    closing = notes.pop()
    if not full_table and "budget_note" in reports.fit_budget(answer):
        notes.append(answer.pop("budget_note"))
    answer.update(id=rid, spec=spec, title=text("title" if item else "waiting"), header=header,
                  notes=notes, empty=not answer["row_count_total"])
    answer = reports.table_answer(answer, max_rows, full_table=full_table, language=language)
    if len(notes) > 11:
        notes[10:] = [" ".join(notes[10:])]
    notes.append(closing)
    if not item and not full_table and not missing and (found := [(day, n) for reg, n, day, *_ in docs if reg == "PUVc"]):
        shown = {row.get(text("number")) for row in answer["rows"]}
        if ready := receipts_to_confirm.ready(reader, found, language, hr_gate, today,
                                              receipts_to_confirm._ASKED_SECONDS if spec.get("kind") == "goods_receipts" else receipts_to_confirm._READY_SECONDS):
            if where or group_by or select or not all(r["record_id"] in shown for r in ready["calls"][0].get("records", ready["calls"])):
                ready = dict(calls=[], why="The ready confirmation of goods receipts is left out, because this table does not show every receipt. "
                                           "For it run this answer again without a filter, with kind receipts and a higher max_rows.")
            answer["next"] = ready
    return answer
