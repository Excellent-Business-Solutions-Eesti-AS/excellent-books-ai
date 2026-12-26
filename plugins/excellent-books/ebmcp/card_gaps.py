"""Find actionable gaps on item and customer cards from recent Books activity."""
import re
from calendar import monthrange
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation
from functools import partial

from . import control, erp, records, reports
from .comparison_texts import say
from .year_check import _show

PREFIX = "cmp.cards."
DOCUMENT_LIMIT = 30_000
EXACT_LOOKUPS = 50
_DAY = timedelta(days=1)
# Books does not read these back unchanged in a range. A space inside is fine.
_ODD_RANGE_VALUE = re.compile(r"""[:,&<>"'\t\r\n]|^\s|\s$""")
_FILLED = " :"             # every value that is not empty: +372 sorts below 0 (measured 2026-12-25)
_EU = {"1", "3"}
_GOODS = {"1", "2"}         # stocked and structured; Books leaves the type out of a plain item
_DOCUMENTS = (
    ("IVVc", "InvDate", "ArtCode"),
    ("PUVc", "TransDate", "ArtCode"),
    ("VIVc", "TransDate", "Item"),
)
_ITEM_FIELDS = "Code Name Terminated ItemType EKNCode Weight NetWeight InPrice WeighedAvPrice"
_CONTACT_FIELDS = ("Code Name blockedFlag CustType ExportFlag RegNr1 VATNr PayDeal "
                   "InvAddr0 InvAddr1 InvAddr2 InvAddr3 eMail")
_GAPS = ("commodity", "weight", "barcode", "cost", "group", "registration", "vat", "term",
         "double_registration", "double_vat", "address", "name")
_SUBJECT = (r"\b(item cards|items|products|customers|customer cards|contact cards|contacts|"
            r"artikli(?:kaartide|kaardid|tel|d)|klientidel|kliendikaarte|kliendikaartidel|kontaktidel|kontaktikaartidel)")
_FIELD = (r"\b(data|gaps?|commodity codes?|intrastat|weight|cost price|item groups?|registration (?:number|code)|"
          r"vat (?:number|id)|payment terms?|address|andmed|andmeid|puuduvaid andmeid|ekn|kaal|omahind|"
          r"artikli(?:klass|grupp)|registri(?:kood|number)|kmkr|käibemaksukohustuslase number|maksetingimus|aadress)")
_MISSING = r"\b(lack|missing|no|without|incomplete|gaps?|puudu|puudub|puuduvad|puudulik|ilma)\b"
_DOUBLE = r"\b(duplicate|duplicates|used twice|shared|same|double|korduv|korduvad|sama|topelt|dubleeri)"
_DUPLICABLE = r"\b(bar\s?codes?|registration (?:numbers?|codes?)|vat (?:numbers?|ids?)|vöötkoode?|vöötkoodid|registrikood|kmkr)"
_OTHER = (r"\b(price lists?|selling price|sales price|stock (?:levels?|list|valuation|balance|availability)|"
          r"(?:in|out of) stock|how (?:many|much).*stock|warehouse stock|hinnakir|müügihind|"
          r"laoseis|laos|laojääk|how (?:do|can) i (?:add|change|set)|kuidas (?:lisada|muuta|seadistada))")
_ONE_CARD = (r"\b(?:on|for|of|does|is|check|show)\s+(?:the\s+)?(?:item|customer|contact) card\b|"
             r"\b(?:ühe|selle|näita|kontrolli)\s+(?:artikli|kliendi|kontakti)kaart(?:i|i?l)?\b")


def matches(question, keywords):
    phrases = tuple((phrase or "").casefold() for phrase in (question, keywords))
    if any(re.search(_OTHER, phrase) or re.search(_ONE_CARD, phrase) for phrase in phrases):
        return False
    for phrase in phrases:
        if re.search(r"\b(?:card gaps|what is missing on (?:our )?item cards)\b", phrase):
            return True
        if re.search(_DOUBLE, phrase) and re.search(_DUPLICABLE, phrase):
            return True
        if re.search(_SUBJECT, phrase) and (re.search(_MISSING, phrase) and re.search(_FIELD, phrase)
                                            or re.search(_DOUBLE, phrase) and re.search(
                                                r"customer cards|contact cards|kliendikaart|kontaktikaart", phrase)):
            return True
    return False


def _text(language, key, **values):
    return say(language, PREFIX + key, **values)


def entry(make, rid):
    spec = {key: {"type": kind, "label": " / ".join(_text(lang, "spec." + key) for lang in ("en", "et"))}
            for key, kind in (("kind", "string"), ("months", "integer"))}
    return make(rid, "modCRM", *(_text(lang, key) for key in ("title", "question") for lang in ("en", "et")),
                _FIELD + "|" + _DUPLICABLE + "|" + _DOUBLE, spec)


def check_spec(spec, language):
    months = spec.get("months", 12)
    if spec.get("kind", "all") not in ("all", "items", "customers"):
        raise reports.SpecError(_text(language, "bad_kind"))
    if not re.fullmatch(r"[0-9]{1,6}", str(months)) or not 1 <= int(months) < 120_000:
        raise reports.SpecError(_text(language, "bad_months"))


def headings(language, _spec):
    return [_text(language, key) for key in ("gap", "code", "card_name", "why", "documents")]


def excel_spec(field, value, language):
    return _text(language, "spec." + field), _text(language, "kind." + value) if field == "kind" else value


class _Unread(Exception):
    def __init__(self, source, reason="unread"):
        self.source, self.reason = source, reason


class _TooManyDocuments(Exception):
    pass


class _Reads:
    def __init__(self, reader, hr_gate):
        self.reader = reader
        self.hr_gate = hr_gate
        self.checked = set()

    def read(self, register, fields, span="", *, sort="Code", lines="", document_room=None, filters=None):
        from .comparisons import LINE_LIMIT, _listing

        head, matrix = fields.split(), lines.split()
        names = list(dict.fromkeys([*head, *matrix]))
        try:
            if self.reader.remaining() <= 0:
                raise _Unread(register, "time")
            check = register, sort, fields, lines
            if check not in self.checked:
                if (self.hr_gate(register=register) or records._read_refusal(register, sort, names)
                        or _listing(self.reader.session, register, names)):
                    raise _Unread(register)
                self.checked.add(check)
            path = "/" + register
            params = {"fields": ",".join(names)}
            if register.endswith("Block"):
                reply = self.reader.rest_get(path, timeout=records.TIMEOUT, **params)
                rows = records.list_records(reply.body, register)
                if len(rows) > 1:
                    raise _Unread(register)
            else:
                # The last record is the inclusive lookahead. Keep the wire limit at 5,000.
                cap = records.READ_CAP - 1
                params.update(sort=sort, limit=cap + 1, **(filters or {}))
                if span:
                    params["range"] = span
                reply = self.reader.rest_get(path, timeout=records.TIMEOUT, **params)
                page = records._read_on(self.reader, register, params, reply, sort, span, cap, None,
                                        bool(matrix), set(head) - set(matrix), max_records=document_room,
                                        max_lines=LINE_LIMIT if matrix else None)
                rows = page["records"]
                for field, value in (filters or {}).items():
                    if any((row[0] if matrix else row).get(field.removeprefix("filter.")) != value for row in rows):
                        raise _Unread(register)
                if document_room is not None and (len(rows) > document_room or page["why"] in ("limit", "lines")):
                    raise _TooManyDocuments
                if page["why"] == "key" and document_room is not None and sort.endswith("Date"):
                    return self._dense_dates(register, fields, span, sort, lines, document_room, page["stopped_at"])
                if page["why"]:
                    reason = "time" if page["why"] in ("time", "timeout") else "unread"
                    raise _Unread(register, reason)
            if self.reader.remaining() <= 0:
                raise _Unread(register, "time")
            return rows
        except (erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
            raise
        except (OSError, erp.HTTPException, erp.ErpError) as exc:
            reason = "time" if isinstance(exc, TimeoutError) or self.reader.remaining() <= 0 else "unread"
            raise _Unread(register, reason) from exc

    def _dense_dates(self, register, fields, span, key, lines, room, stopped_at):
        # A whole page at one date needs the serial key. Check that Books applied the date filter.
        low, high = map(date.fromisoformat, span.split(":"))
        if not stopped_at or not low.isoformat() <= stopped_at <= high.isoformat():
            raise _Unread(register)
        day = date.fromisoformat(stopped_at)
        rows = self.read(register, fields, sort="SerNr", lines=lines, document_room=room,
                         filters={"filter." + key: stopped_at})
        for start, end in ((low, day - _DAY), (day + _DAY, high)):
            if start <= end:
                rows.extend(self.read(register, fields, f"{start}:{end}", sort=key, lines=lines,
                                      document_room=room - len(rows)))
        return rows


def _start(today, months):
    index = max(0, (today.year - 1) * 12 + today.month - 1 - months)
    year, month = index // 12 + 1, index % 12 + 1
    return date(year, month, min(today.day, monthrange(year, month)[1])) + _DAY


def _number(row, field):
    try:
        amount = Decimal(row.get(field) or "0")
    except InvalidOperation:
        return None
    return amount if amount.is_finite() else None


def _activity(read, start, today, items, customers):
    item_docs, contact_docs = Counter(), Counter()
    eu, sold = set(), set()
    room = DOCUMENT_LIMIT
    for register, key, item in _DOCUMENTS if items else _DOCUMENTS[:1]:
        sales = register == "IVVc"
        fields = f"{key} SerNr Invalid" + (" CustCode" if sales and customers else "")
        if items:
            fields += " ExportFlag" + (" InvType" if sales else "")
        # Only a sale needs its quantity. The rows of a purchase invoice have no field Quant.
        rows = (item + (" Quant" if sales else "")) if items else ""
        docs = read(register, fields, f"{start}:{today}", sort=key, lines=rows, document_room=room)
        room -= len(docs)
        for doc in docs:
            head = doc[0] if items else doc
            if head.get("Invalid") == "1":
                continue
            if customers and sales and head.get("CustCode"):
                contact_docs[head["CustCode"]] += 1
            if items:
                codes = {row[item] for row in doc if row.get(item)}
                item_docs.update(codes)
                if head.get("ExportFlag") in _EU:
                    eu.update(codes)
                if sales and head.get("InvType") != "3":
                    sold.update(row[item] for row in doc if row.get(item) and (_number(row, "Quant") or 0) > 0)
    return item_docs, contact_docs, eu, sold


def _cards(read, register, fields, codes):
    wanted = set(codes)
    codes = sorted(codes)
    if not codes:
        return []
    if len(codes) < EXACT_LOOKUPS and not any(_ODD_RANGE_VALUE.search(code) for code in codes):
        rows = [row for code in codes for row in read(register, fields, f"{code}:{code}")]
    else:
        # No range: a code can hold characters that Books does not read back in a range.
        rows = read(register, fields)
    return list({row["Code"]: row for row in rows if row.get("Code") in wanted}.values())


def _shared(rows, field, eligible=None):
    """Groups of cards with the same value; `eligible` = at least one of these cards is in the group."""
    groups = defaultdict(dict)
    for row in rows:
        if row.get("Code") and row.get(field):
            groups[row[field].casefold()][row["Code"]] = row
    return [list(cards.values()) for cards in groups.values()
            if len(cards) > 1 and (eligible is None or eligible & cards.keys())]


def _number_owners(read, field, values):
    """Contact cards that hold one of these numbers. The register is read whole only for many numbers."""
    fields = f"Code Name blockedFlag CUType InvoiceToCode {field}"
    if len(values) < EXACT_LOOKUPS and not any(_ODD_RANGE_VALUE.search(value) for value in values):
        return [row for value in sorted(values) for row in read("CUVc", fields, f"{value}:{value}", sort=field)]
    wanted = {value.casefold() for value in values}
    pairs = [row for row in read("CUVc", f"Code {field}", _FILLED, sort=field)
             if (row.get(field) or "").casefold() in wanted]
    return _cards(read, "CUVc", fields, {row["Code"] for group in _shared(pairs, field) for row in group})


def _item_gaps(read, item_docs, eu, sold, add, issues):
    checked = 0
    require_group = None
    try:
        setting = read("ItemSettingBlock", "DemandItemGroup")
        require_group = any(row.get("DemandItemGroup") == "1" for row in setting)
    except _Unread as exc:
        issues.append(exc)
    try:
        fields = _ITEM_FIELDS + (" Group" if require_group else "")
        cards = [r for r in _cards(read, "INVc", fields, item_docs)
                 if r.get("Terminated") != "1" and r.get("ItemType") in _GOODS]
        checked = len(cards)
        for card in cards:
            code = card["Code"]
            if code in eu and card.get("ItemType") == "1":
                if not card.get("EKNCode"):
                    add("commodity", card, item_docs)
                if _number(card, "Weight") == _number(card, "NetWeight") == 0:
                    add("weight", card, item_docs)
            if code in sold and _number(card, "InPrice") == _number(card, "WeighedAvPrice") == 0:
                add("cost", card, item_docs)
            if require_group and not card.get("Group"):
                add("group", card, item_docs)
        for group in _shared(cards, "Name"):
            add("name", group, item_docs)
    except _Unread as exc:
        issues.append(exc)
    try:
        # Any kind of item: a scan can take a service card instead of the goods.
        cards = read("INVc", "Code Name Terminated BarCode", _FILLED, sort="BarCode")
        for group in _shared((r for r in cards if r.get("Terminated") != "1"), "BarCode"):
            add("barcode", group, item_docs, "BarCode")
    except _Unread as exc:
        issues.append(exc)
    return checked, require_group


def _customer_gaps(read, contact_docs, add, issues):
    try:
        cards = [r for r in _cards(read, "CUVc", _CONTACT_FIELDS, contact_docs) if r.get("blockedFlag") != "1"]
    except _Unread as exc:
        issues.append(exc)
        return 0, None
    checked = {r["Code"] for r in cards}
    for card in cards:
        if card.get("CustType", "0") == "0":
            zone = card.get("ExportFlag", "0")
            if zone == "0" and not card.get("RegNr1"):
                add("registration", card, contact_docs)
            if zone in _EU and not card.get("VATNr"):
                add("vat", card, contact_docs)
            if not any(card.get(f"InvAddr{i}") for i in range(4)):
                add("address", card, contact_docs)
        if not card.get("PayDeal"):
            add("term", card, contact_docs)
    for gap, field in (("double_registration", "RegNr1"), ("double_vat", "VATNr")):
        try:
            owners = _number_owners(read, field, {r[field] for r in cards if r.get(field)})
            for group in _shared((r for r in owners if r.get("blockedFlag") != "1"
                                  and (r.get("CUType") == "1" or r["Code"] in checked)
                                  and not r.get("InvoiceToCode")), field, checked):
                add(gap, group, contact_docs, field)
        except _Unread as exc:
            issues.append(exc)
    return len(cards), sum(not r.get("eMail") for r in cards)


def explain(language, gap, card, cards, shared_field):
    """Why this gap matters, with the codes of the other cards that share the value."""
    text = partial(_text, language)
    others, reason = [other["Code"] for other in cards if other is not card], text("why." + gap)
    if others:
        codes = ", ".join(others[:5]) + (" ..." if len(others) > 5 else "")
        same = (text("shared." + gap, codes=codes, value=card[shared_field])
                if shared_field else text("same_as", codes=codes))
        reason = same + " " + reason
    return reason


def run(reader, spec, language, hr_gate, today):
    text = partial(_text, language)
    title = text("title")
    read = _Reads(reader, hr_gate).read
    requested = months = int(spec.get("months", 12))
    kind = spec.get("kind", "all")
    items, customers = kind != "customers", kind != "items"
    while True:
        start = _start(today, months)
        try:
            item_docs, contact_docs, eu, sold = _activity(read, start, today, items, customers)
            break
        except _TooManyDocuments:
            if months == 1:
                return title, [], [text("too_many")]
            months //= 2
        except _Unread as exc:
            notes = [text(exc.reason, source=text(exc.source))]
            if months != requested:
                notes.append(text("shorter", months=months))
            return title, [], notes

    gaps, issues = defaultdict(list), []

    def add(gap, cards, documents, shared_field=None):
        """One card, or the cards that share a value: they stay together and name each other."""
        cards = cards if isinstance(cards, list) else [cards]
        cards.sort(key=lambda card: (not documents[card["Code"]], card["Code"]))
        for card in cards:
            gaps[gap].append((not documents[cards[0]["Code"]], cards[0]["Code"], card["Code"],
                              card.get("Name", ""), explain(language, gap, card, cards, shared_field), documents[card["Code"]]))

    n_items, group = _item_gaps(read, item_docs, eu, sold, add, issues) if items else (0, False)
    n_customers, emails = _customer_gaps(read, contact_docs, add, issues) if customers else (0, None)
    rows = []
    for gap in _GAPS:
        # Stable: the cards of a group keep their own order behind the group's first card.
        for _, _, code, name, why, count in sorted(gaps.get(gap, []), key=lambda hit: hit[:2]):
            rows.append((text(gap), code, name, why, count))
    notes = [text("partial" if issues else "summary", cards=n_items + n_customers, gaps=len(rows),
                  start=_show(start.isoformat()), end=_show(today.isoformat()))]
    if gaps:
        notes.append(", ".join(f"{text(gap)} ({len(gaps[gap])})" for gap in _GAPS if gap in gaps) + ".")
    if items:
        notes.append(text("omit_items" if group is False else "omit_items_with_group",
                          email=text("omit_email_part") if customers else ""))
    elif customers:
        notes.append(text("omit_email"))
    if emails is not None:
        notes.append(text("email_count", emails=emails))
    if items:
        notes.append(text("intrastat"))
    if customers:
        notes.append(text("books_report"))
    if months != requested:
        notes.append(text("shorter", months=months))
    notes.extend(dict.fromkeys(text(exc.reason, source=text(exc.source)) for exc in issues))
    return title, rows, notes
