"""Fixed comparisons. Only stock valuation needs a Books report."""
import re
from calendar import monthrange
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal, ROUND_HALF_UP
from functools import partial

from . import control, dates, erp, privacy, records, register_fields, remote_catalog, reports

STOCK = "MCP/stock-without-sales"
ORDERS = "MCP/open-orders-against-stock"
PRICES = "MCP/prices-below-cost"
CUSTOMERS = "MCP/customers-without-invoices"
SALES = "MCP/sales-by-month"
PURCHASES = "MCP/purchases-by-month"
SECONDS = 120
SHOWN = 200            # order numbers in one cell: a cut list made an AI read all orders itself
LIMIT = 250_000
LIMIT_WITH_LINES = 60_000
LINE_LIMIT = 150_000
PAGE_WITH_LINES = 1_000
_PERIOD = {"sStartDate": {"type": "date", "required": True, "label": "Start date / Alguskuupäev"},
           "sEndDate": {"type": "date", "required": True, "label": "End date / Lõppkuupäev"}}


def _entry(rid, module, title, et, question, question_et, keywords, spec):
    example = {"sStartDate": "2026-01-01", "sEndDate": "2026-01-31"} if "sStartDate" in spec else {}
    return {"id": rid, "module": module, "status": "runs", "title": {"en": title, "et": et},
            "answers": [question], "answers_et": [question_et], "keywords": keywords,
            "spec": spec, "verified": {"spec": example}}


def _monthly_spec(groupings):
    return {**_PERIOD,
            "by": {"type": "string", "label": groupings},
            "previous_year": {"type": "boolean", "label": "Compare with last year (default yes) / "
                              "Võrdle eelmise aastaga (vaikimisi jah)"},
            "f1": {"type": "string", "label": "One code for the selected grouping / Üks valitud rühma kood"}}


ENTRIES = {
    SALES: _entry(SALES, "modSL", "Sales by month", "Müük kuude kaupa",
                  "Compare sales with last year by month, customer, item group, item or salesperson.",
                  "Võrdle müüki eelmise aastaga kuude, klientide, artikliklasside, artiklite või müügimeeste kaupa.",
                  r"^(?=.*(\b(sales|sell|sold|selling|revenue|turnover|buy|buys|buying|bought)\b|\bmüü|\bkäive|\bkäibe|\bosta(b|vad|nud)\b))"
                  r"(.*(\b(by|per|each|every) (calendar )?month\b|\bmonthly\b|\bmonth[ -](by|over|on)[ -]month\b|"
                  r"\bkuude (kaupa|lõikes)\b|\bkuuti\b|\biga(l)? kuu(l)?\b|\bigakui)|"
                  r"(?=.*(\bcompar|\bagainst\b|\bversus\b|\bvs\b|\bthan\b|\bgr[oe]w|võrd|\bkasva|\bkui\b))"
                  r".*(\b(last|previous) year|\bmullu|eelmis\w* aasta)|.*\b(sales|revenue|turnover) growth\b|.*\byear[ -](over|on)[ -]year\b)",
                  _monthly_spec("month (default), customer, item_group, item, salesperson / "
                                "kuu (vaikimisi), klient, artikliklass, artikkel, müügimees")),
    PURCHASES: _entry(PURCHASES, "modPL", "Purchases by month", "Ostud kuude kaupa",
                      "Compare purchases with last year by month, supplier, item group, item or cost account.",
                      "Võrdle oste eelmise aastaga kuude, tarnijate, artikliklasside, artiklite või kulukontode kaupa.",
                      r"\b(purchas\w*|buy|buys|buying|bought|costs?|expenses?|spend|spending|spent|expenditure)\b|"
                      r"\b(ostud|ostude|ostusid|oste|ost[as]\w*|ostnud|ostuarve\w*|kulu\w*)\b",
                      _monthly_spec("month (default), supplier, item_group, item, account / "
                                    "kuu (vaikimisi), tarnija, artikliklass, artikkel, kulukonto")),
    STOCK: _entry(STOCK, "modIN", "Stock without sales", "Müümata kaup laos",
                  "What is in stock and was not sold in the period?",
                  "Milliseid laos olevaid artikleid perioodil ei müüdud?",
                  r"\b(dead|dormant) stock|slow[ -]moving|\bseis(ev|va)\w* (kau|arti)|\blaos\b.*\bseisa|aeglaselt liiku|"
                  r"^(?=.*\b(stock|items?|goods|products?|inventory|lao\w*|arti\w+|kaup\w*|kauba\w*)\b)(?!.*\b(customers?|klien))"
                  r".*\b(unsold|(no|without|zero) sales|not (been )?sold|haven't (been )?sold|"
                  r"müümata|müügita|(ei|pole)\b.*\bmüüdud)\b", _PERIOD),
    ORDERS: _entry(ORDERS, "modSO", "Open sales orders against stock", "Müügitellimused ja laoseis",
                   "Which open sales orders can we not deliver, what must we buy?",
                   "Milliseid müügitellimusi ei saa laoseisu tõttu täita ja mida tuleb osta?",
                   r"^(?=.*(\borders\b|\bsales order|tellimus))(?!(?!.*(\bsales order|müügitellimus)).*(\bpurchase order|ostutellimus))"
                   r".*(\bshort(ages?)?\b|\b(cannot|can't) (be )?(deliver|fulfil)|\bnot (deliverable|fulfil)|\bundeliverable|"
                   r"\b(purchase|stock) requirement|\bwhat (to|must we|should we|do we need to) (buy|purchase)|"
                   r"\borders? (against|vs|versus) stock|\b(insufficient|not enough|without enough) stock\b|(?=.*\bsales orders?\b)(?=.*\bpurchase orders?\b).*\bstock\b|"
                   r"tellimus\w* ja laoseis|puudu|ei saa\b.*(täit|tarni)|ei piisa|\bmida\b.*\bosta)",
                   {"f1": {"type": "string", "label": "Item code / Artikli kood"},
                    "per_warehouse": {"type": "boolean", "label": "By warehouse (default no) / "
                                      "Ladude kaupa (vaikimisi ei)"},
                    "warehouse": {"type": "string", "label": "One warehouse code (implies per_warehouse) / "
                                  "Ühe lao kood (lülitab sisse valiku per_warehouse)"}}),
    PRICES: _entry(PRICES, "modIN", "Price list prices below cost", "Hinnakirja hinnad alla omahinna",
                   "Which price list prices are below the item's cost price?",
                   "Millised hinnakirja hinnad jäävad alla artikli omahinna?",
                   r"^(?=.*(\bprices?\b|hinnakir|hinnad|hinda|\bhind))(?=.*(\bcost|omahin))"
                   r".*(\b(below|under|less than|lower than)\b|\balla\b|madala|odava)",
                   {"f1": {"type": "string", "label": "Price list code / Hinnakirja kood"}}),
    CUSTOMERS: _entry(CUSTOMERS, "modCRM", "Customers without invoices", "Arveteta kliendid",
                      "Which active customers got no invoice in the period?",
                      "Millistele klientidele ei ole perioodil arveid esitatud?",
                      r"^(?=.*(\bcustomers?\b|klien|\bkellele\b))(?!.*(paid|overdue|\bdue\b|maks|tasu|võl|deliver|\border|tellimus|tarni|lähet))"
                      r".*(\binactive|passiiv|\b(no|not|without|neither|nor|haven't)\b.*\b(invoice|bought|purchase)|"
                      r"arveta|\bilma arve|arvet ei (ole )?(esita|saa|tei)|\b(ei|pole)\b.*\b(arve|ost))",
                      {**_PERIOD, "flags[1]": {"type": "boolean", "label":
                       "Also exclude customers with activities / Jäta välja ka tegevustega kliendid"}}),
}


# The same verb can mean what customers buy from us or what we buy from suppliers.
_NOT_SALES = re.compile(r"\border|\bpurchas|\bsupplier|categor|kategoor|budget|eelarv|profit|kasum|\bvat\b|käibemaks|"
                        r"tellimus|tarnija|\bostu|ledger|reskontro|receipt|laekum|\btax\b")
_NOT_PURCHASES = re.compile(
    r"\b(customer|client|sales?|sell|sold|revenue|turnover|profit|order|owe|debt|unpaid|overdue|outstanding|"
    r"payable|payment|due\b|approv|unapprov|on hold|pending|unconfirmed|vat\b|tax\b|budget|cheap|lowest price|"
    r"journal|statistics|history|ledger|invoice by invoice|invoice number|categor|classification|price|"
    r"from us\b|pay\b|paid\b|authori[sz])|"
    r"\b(klien|müü|käive|käibe|kasum|tasum|maksm|kinnit|heakskii|km\b|odav|soods|hin[dn]|meilt\b|arvenumb)|"
    r"tellimus|võl[ga]|tähta|käibemaks|eelarv|päevik|statistika|reskontro|nimekiri|tarnijaklass|klassifikatsioon")
_REPORT_NAMES = re.compile(r"\b(journal|statistics|history|invoice list)\b")
_PURCHASE_COMPARISON = re.compile(
    r"\b(monthly|months|month[ -](by|over|on)[ -]month|year[ -](over|on)[ -]year|last year|previous year)\b|"
    r"\b(by|per|each|every|across) (month|supplier|vendor|item|product|cost account|account)|"
    r"\b(kuude|kuuti|kuus|iga(l)? kuu(l)?|igakui\w*|kaupa|lõikes|järgi|mullu\w*)\b|eelmis\w* aasta")
_OUR_PURCHASES = re.compile(
    r"\b(how much (did|do|have) we (buy|bought|purchase|purchased)|what (do we buy|have we bought)|"
    r"our (purchases|costs|expenses|spending)|mida me ostame|"
    r"spend|spent|spending|kui palju (me )?(ostsime|ostame|oleme ostnud)|kulutasime|kulutame|raha kulub|"
    r"(top|biggest|largest|main) suppliers|supplier (do|did|have) we (buy|bought)|"
    r"(igalt|kellelt|milliselt|millistelt)\b.*\b(ostsime|ostame|ostnud)|kaubale kulu\w*|"
    r"meie (kulud|ostud))\b")
_SUPPLIER_REPORT = re.compile(
    r"\b(this|one) supplier\b|\bsupplier \d|\b(selle\w*|ühe) tarnija|\btarnija\w* \d|"
    r"\btotal purchases per supplier for\b|ostude kogusumma")


_ALL_COSTS = re.compile(r"\b(costs?|expenses?|expenditure|kulud|kulude|kulusid|kulukont\w*)\b")
_FROM_SUPPLIERS = re.compile(r"\b(purchas|buy|bought|spen[dt]|supplier|vendor|item|product|ost[ua]|osts|tarnija|artik|kaup\b)")


def _purchases_match(text):
    if _SUPPLIER_REPORT.search(text) or not re.search(ENTRIES[PURCHASES]["keywords"], text):
        return False
    if _ALL_COSTS.search(text) and not _FROM_SUPPLIERS.search(text):
        return False          # wages and depreciation have no purchase invoice: profit and loss answers
    return bool(_PURCHASE_COMPARISON.search(text) or _OUR_PURCHASES.search(text))


def matches(rid, question, keywords):
    """Generic words like stock or invoices alone must not displace a catalogue report."""
    if rid in (SALES, PURCHASES):
        text = f"{question or ''} {keywords or ''}".casefold()
        # "purchase statistics" as an AI's keywords is a guess at a name, not the person's wish.
        asked = f"{question or ''} {_REPORT_NAMES.sub('', (keywords or '').casefold())}".casefold()
        purchases = not _NOT_PURCHASES.search(asked) and _purchases_match(asked)
        if rid == PURCHASES:
            return purchases
        if purchases or _NOT_SALES.search(text):
            return False
    return any(re.search(ENTRIES[rid]["keywords"], text.casefold()) for text in (question, keywords) if text)


# First field is the paging key. Keep header values when a line repeats their names.
_STATUS = "Code Location Instock"
_LINES = "ArtCode Quant Shipd2 VARList"
_FREE = ("Free in other warehouses", "Teistes ladudes vaba")
_NO_SUM = ("Do not add up free stock. The same goods can appear on several rows.",
           "Vaba laoseisu ei tohi kokku liita. Sama kaup võib olla mitmel real.")
_INVOICES = "InvDate OKFlag Invalid"
_MONTHLY_BY = {SALES: ("month", "customer", "item_group", "item", "salesperson"),
               PURCHASES: ("month", "supplier", "item_group", "item", "account")}
_SALES_FIELDS = _INVOICES + " SerNr InvType InclVAT Sum1 Sum3 Sum4 BaseSum4"
_PURCHASE_FIELDS = "TransDate OKFlag Invalid SerNr InvType VECode CurncyCode ToRateB1 FrRate"
_PURCHASE_COUNT = {"keep": {"OKFlag": ["1"]}, "drop": {"Invalid": ["1"]}}
# The IVVc rules when no signed catalogue is available.
_COUNT = {"keep": {"OKFlag": ["1"], "InvType": ["1", "2", "3"]}, "drop": {"Invalid": ["1"]},
          "negative_when": {"InvType": ["3"]}, "negative_fields": ["Sum1", "Sum3", "Sum4", "BaseSum4"]}
_CURRENCY = {"amount": "Sum4", "base": "BaseSum4", "converts": ["Sum1", "Sum3", "Sum4"], "tolerance": 0.001}
_SOURCES = {
    STOCK: {"INVc": "Code Name Unittext Terminated", "IVVc": _INVOICES + " InvType",
            "ItemStatusVc": _STATUS},
    ORDERS: {"INVc": "Code Name ItemType", "ORVc": "SerNr OrdDate Closed OKFlag",
             "POVc": "SerNr Closed OKFlag", "ItemStatusVc": _STATUS},
    PRICES: {"PLDefVc": "Code InclVAT CurncyCode StartDate EndDate", "INVc": "Code Name InPrice",
             "PLVc": "ArtCode PLCode ExVatPrice CustCode"},
    CUSTOMERS: {"CUVc": "Code Name CUType Closed DateCreated", "IVVc": _INVOICES + " CustCode",
                "ActVc": "TransDate CUCode"},
}


# Books applies these before its record limit. ';;;' is an item's total over its locations.
_FILTERS = {"ORVc": ("Closed", "0"), "POVc": ("Closed", "0"), "ItemStatusVc": ("Location", ";;;")}


def _per_warehouse(spec):
    return "warehouse" in spec or reports._typed(spec.get("per_warehouse"), "boolean")


def _filter(reg, spec):
    if reg == "ItemStatusVc" and _per_warehouse(spec):
        return {}
    field, value = ("PLCode", _code(spec)) if reg == "PLVc" else _FILTERS.get(reg, ("", ""))
    return {f"filter.{field}": value} if value else {}


def _code(spec):
    return str(spec.get("f1") or "").strip()


def _sources(rid, spec):
    if rid in _MONTHLY_BY:
        by = spec.get("by", "month")
        items = by in ("item", "item_group")
        if rid == PURCHASES:
            yield "VIVc", _PURCHASE_FIELDS.split(), ["stp", "ovst", "AccNumber", "Sum", "Item"]
        else:
            head = _SALES_FIELDS.split()
            if by in ("customer", "salesperson"):
                head.append("CustCode" if by == "customer" else "SalesMan")
            yield "IVVc", head, ["ArtCode", "Sum", "VATCode"] if items else []
        if by in ("customer", "supplier"):
            yield "CUVc", ["Code", "Name"], []
        if by == "account":
            yield "AccVc", ["AccNumber", "Comment"], []
        if items:
            yield "INVc", ["Code", "Name" if by == "item" else "Group"], []
            if by == "item_group":
                yield "ITVc", ["Code", "Comment"], []
            if rid == SALES:
                yield "VATCodeBlock", ["VATCode", "IncVatpr", "ExVatpr", "ValidFrom", "ValidUntil"], []
        if rid == SALES:
            yield "BaseCurBlock", ["BaseCur1"], []
        return
    split = rid == ORDERS and _per_warehouse(spec)
    for reg, header in _SOURCES[rid].items():
        if reg == "ActVc" and not reports._typed(spec.get("flags[1]"), "boolean"):
            continue
        lines = ""
        if reg in ("ORVc", "POVc"):
            lines = _LINES
            if split:
                header += " Location"
                if reg == "ORVc":
                    lines += " Location"
        elif reg == "IVVc" and rid == STOCK:
            lines = "ArtCode Quant"
        yield reg, header.split(), lines.split()
    if split:
        yield "MainStockBlock", ["MainStock"], []


def refusal(doc, spec, hr_gate):
    if stopped := control.report_refusal(doc):
        return stopped
    for reg, head, lines in _sources(doc["id"], spec):
        if stopped := hr_gate(register=reg) or records._read_refusal(reg, head[0], head + lines):
            return stopped


def _listing(session, reg, fields):
    for attempt in range(2):
        declared = register_fields.declared_for_read(session, reg)
        if declared is None:
            return None
        refused = records._not_declared(reg, declared, fields)
        if not refused or attempt or not register_fields.refresh(session):
            return refused


def check_spec(doc, spec, language="en"):
    et = doc["id"] == PURCHASES and language == "et"
    reports.check_given(doc, spec)
    if doc["id"] == ORDERS:
        split = str(spec.get("per_warehouse", False)).strip().lower()
        if split not in ("yes", "no", "true", "false", "1", "0", "on", "off"):
            raise reports.SpecError("Set per_warehouse to yes or no.")
        if "warehouse" in spec and (not isinstance(spec["warehouse"], str) or not spec["warehouse"].strip()):
            raise reports.SpecError("Give one warehouse code.")
    if "sStartDate" in doc["spec"]:
        for name in _PERIOD:
            value = spec.get(name)
            if not isinstance(value, str) or not dates.is_iso_day(value):
                raise reports.SpecError(f"Sisesta {name} kujul YYYY-MM-DD." if et else f"Give {name} as YYYY-MM-DD.")
            try:
                date.fromisoformat(value)
            except ValueError:
                raise reports.SpecError(f"Kontrolli kuupäeva väljal {name}." if et else
                                        f"Invalid date for {name}.") from None
        if spec["sStartDate"] > spec["sEndDate"]:
            raise reports.SpecError("Alguskuupäev ei tohi olla lõppkuupäevast hilisem." if et else
                                    "sStartDate must not be later than sEndDate.")
    if doc["id"] in _MONTHLY_BY:
        choices = _MONTHLY_BY[doc["id"]]
        start, end = (date.fromisoformat(spec[k]) for k in _PERIOD)
        if (end.year - start.year) * 12 + end.month - start.month >= 12:
            raise reports.SpecError("Vali kuni 12 kalendrikuud." if et else "Choose at most 12 calendar months.")
        if spec.get("by", "month") not in choices:
            prompt = "Vali väljale by üks väärtus loendist " if et else "Choose by from "
            raise reports.SpecError(prompt + ", ".join(choices) + ".")
        previous = str(spec.get("previous_year", True)).strip().lower()
        if previous not in ("yes", "no", "true", "false", "1", "0", "on", "off"):
            raise reports.SpecError("Vali väljale previous_year väärtus yes või no." if et else
                                    "Set previous_year to yes or no.")
        if start.year == 1 and _previous(spec):
            raise reports.SpecError("Selle alguskuupäeva puhul ei ole eelmist aastat." if et else
                                    "There is no previous year for this start date.")


class _Reader(records._PageReads):
    """Reject an error or substituted range even on the first or an empty page."""

    pages = 0

    def rest_get(self, path, **params):
        reply = super().rest_get(path, **params)
        echo = erp.data_attrs(reply.body)
        body = reply.body.strip()
        root = erp._ROOT_DATA.match(body)
        if (reply.status != 200 or not root or erp._PROBLEM.search(body.decode("utf-8", "replace"))
                or not (root[1].endswith(b"/>") and body.endswith(b"/>")
                        or body.endswith(b"</data>") and re.match(
                            rb"\s*(?:</data>|<" + path[1:].encode() + rb"\b)", body[root.end(1):]))
                or echo.get("register", path[1:]) != path[1:]
                or ("sort" in echo and echo["sort"] != params.get("sort", ""))
                or not records._same_span(params.get("range", ""), echo.get("range", ""))):
            raise OSError("Incomplete register response")
        if not path.endswith("Block"):
            self.pages += 1
        return reply


def _card_span(rid, reg, spec):
    # f1 on prices is a price list. An item group still needs every item's group.
    code = str(spec.get("f1") or "")
    if not code or re.search(r"""[\s:,&<>"']""", code):
        return ""
    if rid == ORDERS and reg in ("INVc", "ItemStatusVc"):
        return f"{code}:{code}"
    if rid in _MONTHLY_BY and (reg, spec.get("by")) in (
            ("INVc", "item"), ("CUVc", "customer"), ("CUVc", "supplier")):
        return f"{code}:{code}"
    return ""


def _narrower(rid, reg, spec, et, prior, reason):
    if reg in ("IVVc", "VIVc"):
        if reason == "key" or spec["sStartDate"] == spec["sEndDate"]:
            if prior:
                return "Jäta eelmine aasta välja (previous_year: no)." if et else "Omit last year (previous_year: no)."
            return ""
        if prior:
            return ("Vali lühem periood või jäta eelmine aasta välja (previous_year: no)." if et else
                    "Try a shorter period or omit last year (previous_year: no).")
        return "Vali lühem periood." if et else "Try a shorter period."
    if rid in _MONTHLY_BY and reg in ("INVc", "CUVc", "ITVc", "AccVc"):
        return "Vali võrdlus kuude kaupa (by: month)." if et else "Compare by month (by: month)."
    if rid == ORDERS and reg in ("INVc", "ItemStatusVc") and not _code(spec):
        return "Vali üks artikkel (f1)." if et else "Choose one item (f1)."
    if reg == "PLVc" and not _code(spec):
        return "Vali üks hinnakiri (f1)." if et else "Choose one price list (f1)."
    return ""


def _in_time(rid, spec, et):
    """What makes this comparison shorter when the time ran out, whatever register came last."""
    reg = {ORDERS: "INVc", PRICES: "PLVc"}.get(rid, "IVVc")
    return _narrower(rid, reg, spec, et, rid in _MONTHLY_BY and _previous(spec), "time")


def _incomplete(reg, count, key, et, *, limit=None, lines=False, slow=False, pages=0, advice=""):
    at = f" ({key})" if key else ""
    if limit is not None:
        size = f"{limit:,}".replace(",", " " if et else ",")
        unit = ("rida" if lines else "kirje") if et else ("lines" if lines else "records")
        why = (f"Registris {reg}{at} on üle {size} {unit}. Ära korda sama päringut." if et else
               f"{reg}{at} has more than {size} {unit}. Do not retry.")
        if advice:
            why += " " + advice
    elif slow and pages > 1:
        why = (f"Registri {reg} lugemisel sai aeg otsa. Ühe vastuse jaoks on andmeid liiga palju." if et else
               f"Time ran out reading {reg}. This is too much for one answer here.")
        if advice:
            why += " " + advice
    elif slow:
        why = ("Books vastas seekord liiga aeglaselt. Proovi hiljem veel üks kord." if et else
               "Books answered too slowly this time. Try once more later.")
    else:
        why = (f"Registri {reg} lugemine jäi pooleli{at}. Loetud kirjeid: {count}." if et else
               f"Could not finish reading {reg}{at}. Read {count} records.")
    return {"error": "comparison_incomplete", "register": reg, "records_read": count,
            "stopped_at": key, "why": why}


def _read(reader, rid, reg, head, lines, spec, et, *, period=None):
    sort, limit = head[0], LIMIT_WITH_LINES if lines else LIMIT
    cap = min(records.READ_CAP, PAGE_WITH_LINES) if lines else records.READ_CAP
    span = _card_span(rid, reg, spec)
    if sort in ("InvDate", "TransDate"):
        span = period or spec["sStartDate"] + ":" + spec["sEndDate"]
    params = dict(sort=sort, fields=",".join(head + lines))
    params.update(_filter(reg, spec))
    if span:
        params["range"] = span
    try:
        if reg.endswith("Block"):
            reply = reader.rest_get("/" + reg, timeout=records.TIMEOUT, fields=params["fields"])
            if reader.remaining() <= 0 or len(records.list_records(reply.body, reg)) > 1:
                return _incomplete(reg, 0, None, et, slow=reader.remaining() <= 0, pages=reader.pages)
            return privacy.mask_private_keys(records.list_lines(reply.body, reg))[0]
        while True:
            params["limit"] = cap + 1
            first = reader.rest_get("/" + reg, timeout=records.TIMEOUT, **params)
            # A non-empty order line location overrides the header. Other header fields stay protected.
            page = records._read_on(reader, reg, params, first, sort, span, cap,
                                    None, bool(lines), set(head) - set(lines), max_records=limit,
                                    max_lines=LINE_LIMIT if lines else None)
            if page["why"] != "key" or cap == records.READ_CAP:
                break
            # One key filled the small page. Restart the range once under the same deadline.
            del first, page
            cap = records.READ_CAP
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError) as exc:
        return _incomplete(reg, 0, None, et, slow=isinstance(getattr(exc, "reason", exc), TimeoutError),
                           pages=reader.pages, advice=_in_time(rid, spec, et))
    if page["why"] or page["kept"] > limit or reader.remaining() <= 0:
        reason = page["why"]
        bound = {"lines": LINE_LIMIT, "key": cap, "limit": limit}.get(reason, limit if page["kept"] > limit else None)
        return _incomplete(reg, min(page["kept"], limit), page["stopped_at"], et,
                           limit=bound, lines=reason == "lines", pages=reader.pages,
                           slow=reason in ("timeout", "time") or reader.remaining() <= 0,
                           advice=_narrower(rid, reg, spec, et, period, reason) if bound else _in_time(rid, spec, et))
    return privacy.mask_private_keys(page["records"])[0]


def _valuation(stock, session, reader):
    """{item code: [quantity, value]}. The register decides what is in stock; this only adds the value."""
    result = reports.run(stock, session, {"flags[18]": 1}, raw=True, timeout=min(60, reader.remaining()))
    valued = defaultdict(lambda: [0, 0])
    for row in result.get("records", []):
        if len(row) < 6:
            continue
        item, _, _, qty, _, value = list(row.values())[:6]
        qty, value = reports._as_number(qty), reports._as_number(value)
        if item and qty is not None and value is not None:
            total = valued[_spaces(item)]         # the report prints several spaces as one
            total[0] += qty
            total[1] += value
    return valued


def _spaces(code):
    return " ".join(str(code).split())


def _exact(rows, where, *, code_fields=()):
    """A code asked for exactly is that code: 1.10 is not 1.1, and A is not a."""
    exact = {}
    for field, wanted in (where or {}).items():
        wanted = {str(w) for w in (wanted if isinstance(wanted, (list, tuple)) else [wanted])}
        if field in code_fields and not any(w.strip().lower().startswith((*reports._COMPARISONS, reports._CONTAINS))
                                            for w in wanted):
            exact[field] = {w.strip() for w in wanted}
        elif wanted <= {row[field] for row in rows if isinstance(row.get(field), str)}:
            exact[field] = wanted
    general = reports._prepare_where(where)
    return lambda row: general(row) and all(row[field] in wanted for field, wanted in exact.items())


def _previous(spec):
    return reports._typed(spec.get("previous_year", True), "boolean")


def _last_year(day, *, end=False):
    last = monthrange(day.year - 1, day.month)[1]
    number = last if end and day.day == monthrange(day.year, day.month)[1] else min(day.day, last)
    return day.replace(year=day.year - 1, day=number).isoformat()


def run(doc, session, spec, select, where, sums, group_by, max_rows, language, hr_gate, *, full_table=False):
    rid = doc["id"]
    monthly = rid in _MONTHLY_BY
    et = language == "et"
    reader = _Reader(session, records._now(), seconds=SECONDS)
    token = erp.desktop_read_remaining.set(reader.remaining)
    try:
        stock = remote_catalog.report("IN/stock-list") if rid == STOCK else None
        if stock and (refused := hr_gate(doc=stock)):
            return refused
        sources = list(_sources(rid, spec))
        for reg, head, lines in sources:
            if refused := _listing(session, reg, head + lines):
                return refused
        if rid == ORDERS and _per_warehouse(spec) and any(name in _FREE for name in sums or []):
            raise reports.SpecError(_NO_SUM[et])
        data = {}
        if stock and reader.remaining() > 0:
            data["values"] = _valuation(stock, session, reader)
        for reg, head, lines in sources:
            rows = _read(reader, rid, reg, head, lines, spec, et)
            if isinstance(rows, dict):
                return rows
            data[reg] = rows
            if monthly and reg in ("IVVc", "VIVc") and _previous(spec):
                start, end = (date.fromisoformat(spec[k]) for k in _PERIOD)
                through = min(end, date.today())
                # An unfinished period stops at the same day; a finished February ends on its last day.
                last = _last_year(through, end=through == end)
                if through < end:
                    data["cutoff"] = last
                if start <= through:
                    span = _last_year(start) + ":" + last
                    prior = _read(reader, rid, reg, head, lines, spec, et, period=span)
                    if isinstance(prior, dict):
                        return prior
                    data["prior"] = prior
        if rid in (PRICES, STOCK):
            data["currency"] = _base_currency(reader)
        if rid == PURCHASES:
            # Optional setting. Respect the same gates and skip the read if any gate is closed.
            block = "BaseCurBlock"
            fields = ["BaseCur1"]
            if not (hr_gate(register=block) or records._read_refusal(block, fields[0], fields)
                    or _listing(session, block, fields)):
                base = _read(reader, rid, block, fields, [], spec, et)
                if isinstance(base, list):
                    data[block] = base
        code = _code(spec)
        code_fields = ()
        if monthly:
            headings, exact, notes, total = _sales(data, spec, et, rid)
            rows = [{k: _printed(v) for k, v in row.items()} for row in exact]
            sums = list(dict.fromkeys([*(sums or []), total]))
            code_fields = (headings[0],)
        elif rid == ORDERS:
            headings, rows, notes = _orders(data, code, et, spec.get("warehouse", "").strip())
            if _per_warehouse(spec):
                code_fields = (headings[0], headings[2])
        else:
            compare = {STOCK: _stock, PRICES: _prices, CUSTOMERS: _customers}[rid]
            headings, rows, notes = compare(data, code, et)
        if rid == STOCK and len(headings) == 6:
            sums = list(dict.fromkeys([*(sums or []), headings[4]]))
        matches = _exact(rows, where, code_fields=code_fields)
        shaped = reports.postprocess(rows, select, where, sums, group_by, len(rows) if full_table else max_rows,
                                     prepared_where=matches)
        if monthly:
            _sales_totals(shaped, rows, exact, matches, group_by)
        if rid == CUSTOMERS:
            listed = shaped["row_count_total"]
            unconfirmed = sum(r[headings[3]] == _yes(True, et) and matches(r) for r in rows)
            none = listed - unconfirmed
            notes.append((f"Nimekirjas on {listed} {'klient' if listed == 1 else 'klienti'}. "
                          f"Neist {unconfirmed} kliendil on perioodil kinnitamata arve ja {none} kliendil pole ühtegi arvet.")
                         if et else
                         (f"Of the {listed:,} listed, {unconfirmed:,} {'has' if unconfirmed == 1 else 'have'} "
                          f"an unconfirmed invoice in the period; {none:,} {'has' if none == 1 else 'have'} no invoice at all."))
        if not full_table:
            shaped = reports.fit_budget(shaped)
            if "budget_note" in shaped:
                note = shaped.pop("budget_note")
                if et:
                    note = (f"Vastuse pikkus on piiratud {reports.RESULT_CHARS} märgiga. "
                            f"Näitan {len(shaped['rows'])} rida {shaped['row_count_total']} reast. "
                            "Summad ja rühmad hõlmavad kõiki filtrile vastavaid ridu.")
                notes.append(note)
        if rows and not shaped["row_count_total"]:
            notes.insert(int("cutoff" in data) + (rid == PURCHASES),
                         "Filtrile ei vasta ükski rida." if et else "No rows match the filter.")
        if reader.remaining() <= 0:
            return _incomplete(reg, len(data.get(reg, [])), None, et, slow=True, pages=reader.pages,
                               advice=_in_time(rid, spec, et))
        shaped.update(id=rid, spec=spec, title=doc["title"]["et" if et else "en"],
                      header=headings, notes=notes, empty=not shaped["row_count_total"])
        return reports.table_answer(shaped, max_rows, full_table=full_table, et=et)
    except reports.SpecError as exc:
        return {"error": "bad_spec", "id": rid, "why": str(exc)}
    finally:
        erp.desktop_read_remaining.reset(token)


def _base_currency(reader):
    """A list may name the base currency itself. Unknown = every list with a currency is left out."""
    if privacy.is_blocked("BaseCurBlock") or control.register_refusal("BaseCurBlock"):
        return ""
    try:
        reply = reader.session.rest_get("/BaseCurBlock", timeout=min(10, reader.remaining()))
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError):
        raise
    except (OSError, erp.HTTPException, erp.ErpError):
        return ""
    found = re.findall(r"<BaseCur1>\s*([A-Za-z]+)\s*</BaseCur1>", reply.body.decode("utf-8", "replace"))
    return found[0] if reply.status == 200 and len(found) == 1 else ""


def _index(rows, key="Code"):
    return {row[key]: row for row in rows if row.get(key)}


def _quantities(data, per_warehouse=False):
    totals = Counter()
    for row in data["ItemStatusVc"]:
        location = row.get("Location", "")
        if not row.get("Code"):
            continue
        if per_warehouse and location != ";;;":
            totals[row["Code"], location] += Decimal(row.get("Instock", 0))
        elif not per_warehouse and location == ";;;":
            totals[row["Code"]] += Decimal(row.get("Instock", 0))
    return totals


def _yes(value, et):
    return ("jah" if value else "ei") if et else ("yes" if value else "no")


def _count(n, word, plural=None):
    return f"{n} {word if n == 1 else plural or word + 's'}"


def _stock(data, code, et):
    sold = {line["ArtCode"] for invoice in data["IVVc"] for line in invoice
            if line.get("ArtCode") and line.get("OKFlag") == "1" and line.get("Invalid") != "1"
            and line.get("InvType") != "3" and Decimal(line.get("Quant", 0)) > 0}
    items = _index(data["INVc"])
    headings = (["Artikkel", "Nimetus", "Ühik", "Laoseis", "Väärtus", "Suletud"] if et else
                ["Item", "Name", "Unit", "In stock", "Value", "Closed"])
    notes, stock, unknown = [], [], 0
    for item, qty in _quantities(data).items():
        card = items.get(item, {})
        printed, value = data.get("values", {}).get(_spaces(item), (None, None))
        if printed is None or abs(printed - float(qty)) > 0.01:
            value = None
        stock.append((item, card.get("Name", ""), card.get("Unittext", ""), float(qty), value))
        unknown += value is None and qty > 0 and item not in sold
    stock.sort(key=lambda row: (row[4] is None, -(row[4] or 0), row[0]))
    if all(row[4] is None for row in stock if row[3] > 0):
        headings.pop(4)
        stock = [row[:4] for row in stock]
        notes.append("Laoseisu aruannet ei saanud kasutada. Näitan koguseid ilma laoväärtuseta." if et else
                     "The Stock List was unavailable. Only quantities are shown, without stock value.")
    elif unknown:
        notes.append(f"Laoväärtust ei õnnestunud kindlaks teha: {unknown}. Need artiklid on kogusummast väljas." if et else
                     f"The value of {_count(unknown, 'item')} is unknown and not in the total.")
    rows = [dict(zip(headings, (*row, _yes(items.get(row[0], {}).get("Terminated") == "1", et))))
            for row in stock if row[0] and row[3] > 0 and row[0] not in sold]
    negative = sum(1 for row in stock if row[0] and row[3] < 0)
    sales = sum(1 for row in stock if row[3] > 0 and row[0] in sold)
    if not rows:
        notes.insert(0, "Laos ei ole ühtegi artiklit, mida sel perioodil ei müüdud." if et else
                     "No item with positive stock was unsold in the period.")
    current = "Laoseis ja laoväärtus praeguse seisuga." if et else "Stock and value as of now."
    if currency := data.get("currency"):
        current += f" Baasvaluuta on {currency}." if et else f" The base currency is {currency}."
    notes.append(current)
    notes.append((f"Arvestasin ka suletud artikleid. Negatiivse laoseisuga artikleid jäi välja {negative}, "
                  f"müüdud artikleid {sales}. Artikkel läks müüduna arvesse, kui selle kogus oli perioodi "
                  "kinnitatud ja tühistamata arvel positiivne. Kreeditarve ei ole müük ega tühista tehtud müüki.") if et else
                 (f"Closed items are included. Excluded {_count(negative, 'item')} with negative stock "
                  f"and {_count(sales, 'sold item')}. "
                  "A positive quantity on a confirmed, valid invoice in the period counts as a sale. "
                  "A credit note is not a sale and does not undo one."))
    return headings, rows, notes


def _printed(value):
    return float(round(value, 2)) if isinstance(value, Decimal) else value


def _sales_totals(shaped, rows, exact, matches, group_by):
    """Filter on printed cells, but add the unrounded amounts even for a short page or Excel."""
    totals = Counter()
    groups = defaultdict(Counter)
    for row, amounts in zip(rows, exact):
        if not matches(row):
            continue
        for key in shaped["totals"]:
            value = amounts.get(key)
            if isinstance(value, Decimal):
                totals[key] += value
                if group_by:
                    groups[row[group_by]][key] += value
    shaped["totals"].update({k: _printed(v) for k, v in totals.items()})
    for group in shaped["groups"]:
        group["sums"].update({k: _printed(v) for k, v in groups[group["key"]].items()})


def _line_net(row, rates):
    amount = Decimal(row["Sum"])
    if row.get("InclVAT") in ("1", "2"):
        for rate in rates.get(row.get("VATCode"), ()):
            if rate.get("ValidFrom", "") <= row["InvDate"] <= rate.get("ValidUntil", "9999-12-31"):
                if rate.get("IncVatpr"):
                    return amount * (100 - Decimal(rate["IncVatpr"])) / 100
                return amount * 100 / (100 + Decimal(rate.get("ExVatpr", 0)))
    return amount


def _shares(shares, total, *, purchases=False):
    """Reconcile the signed row amounts with the invoice before grouping or filtering."""
    difference = total - sum(value for _, value in shares)
    if difference and shares and (purchases or abs(difference) <= Decimal("0.05")):
        i = max(range(len(shares)), key=lambda i: abs(shares[i][1]))
        code, amount = shares[i]
        shares[i] = code, amount + difference
    elif difference and not purchases:
        shares.append(("", difference))
    return shares


def _sale_amount(invoice, rates, currency):
    net = records._net_sum1(invoice)
    if records._other_currency(net, currency):
        net = records._in_base_currency(net, currency)
    amount = Decimal(net.get("Sum1", 0))
    if "matrix" not in invoice:
        return amount, None
    lines = invoice["matrix"]
    head = lines[0]
    factor = Decimal(-1 if head.get("InvType") == "3" else 1)
    if records._other_currency(head, currency) and Decimal(head.get(currency["amount"]) or 0):
        factor *= Decimal(head[currency["base"]]) / Decimal(head[currency["amount"]])
    shares = [(r.get("ArtCode", ""), _line_net(r, rates) * factor) for r in lines if r.get("Sum")]
    return amount, _shares(shares, amount)


def _purchase_amount(invoice, by, base, omitted):
    rows = []
    for row in invoice["matrix"]:
        if row.get("ovst", "") not in ("", "0") or row.get("stp") == "6":
            continue
        if row.get("stp") != "1":
            omitted["rows"] += bool(row.get("stp") or row.get("Sum"))      # an invoice without rows has neither
            continue
        rows.append((row, Decimal(row.get("Sum", 0))))

    to_rate = from_rate = Decimal(1)
    if invoice.get("CurncyCode", "") not in ("", base):
        to_rate = Decimal(invoice.get("ToRateB1") or 0)
        from_rate = Decimal(invoice.get("FrRate") or 0)
        if not to_rate or not from_rate:
            if base:
                omitted["rates"] += 1
                return None, []
            to_rate = from_rate = Decimal(1)

    sign = -1 if invoice.get("InvType") == "3" else 1

    def convert(value):
        return (value * to_rate / from_rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) * sign

    amount = convert(sum((value for _, value in rows), Decimal(0)))
    if by in ("supplier", "month"):
        return amount, None
    field = "AccNumber" if by == "account" else "Item"
    shares = [(row.get(field, ""), convert(value)) for row, value in rows]
    return amount, _shares(shares, amount, purchases=True)


def _sales_values(data, by, code, items, et, *, register, date_field, key_field, count, amount_for):
    no_item = "(artiklita)" if et else "(no item)"
    none = "(puudub)" if et else "(none)"
    values = defaultdict(Counter)
    shared = False
    for source in (register, "prior"):
        invoices = data.get(source, [])
        if register == "VIVc" or by in ("item", "item_group"):
            invoices = [dict(lines[0], matrix=lines) for lines in invoices]
        kept, _, _, counts = records.apply_count_rule(invoices, count, {})
        if source == register:
            unconfirmed = counts["left_out"].get("unconfirmed", 0)
        for invoice in kept:
            amount, parts = amount_for(invoice)
            if amount is None:
                continue
            month = invoice[date_field][:7]
            if source == "prior":
                month = f"{int(month[:4]) + 1:04}" + month[4:]
            if parts is None:
                parts = [(month if by == "month" else invoice.get(key_field, ""), amount)]
            for key, value in parts:
                if by == "item_group" and key:
                    key = items.get(key, {}).get("Group", "")
                elif by in ("item", "item_group") and not key:
                    key = no_item
                if register == "VIVc" and not key:
                    key = none
                people = [person.strip() for person in key.split(",")] if by == "salesperson" else []
                if code and code != key and code not in people:
                    continue
                shared |= len(people) > 1
                values[key or none]["prior" if source == "prior" else month] += value
    return values, unconfirmed, shared


def _sales(data, spec, et, rid):
    by = spec.get("by", "month")
    monthly = by == "month"
    code = _code(spec)
    start, end = (date.fromisoformat(spec[k]) for k in _PERIOD)
    months = []
    for i in range(start.year * 12 + start.month - 1, end.year * 12 + end.month):
        year, month = divmod(i, 12)
        months.append(f"{year:04}-{month + 1:02}")
    items = _index(data.get("INVc", []))
    base = next((r["BaseCur1"] for r in data.get("BaseCurBlock", []) if r.get("BaseCur1")), "")
    if rid == PURCHASES:
        omitted = Counter()
        values, unconfirmed, shared = _sales_values(
            data, by, code, items, et, register="VIVc", date_field="TransDate", key_field="VECode",
            count=_PURCHASE_COUNT, amount_for=partial(_purchase_amount, by=by, base=base, omitted=omitted))
        title = "Ostud" if et else "Purchases"
    else:
        rates = defaultdict(list)
        for rate in data.get("VATCodeBlock", []):
            if rate.get("VATCode"):
                rates[rate["VATCode"]].append(rate)
        entry = records.load("IVVc") or {}
        values, unconfirmed, shared = _sales_values(
            data, by, code, items, et, register="IVVc", date_field="InvDate",
            key_field="SalesMan" if by == "salesperson" else "CustCode", count=entry.get("count_rule") or _COUNT,
            amount_for=partial(_sale_amount, rates=rates, currency=entry.get("currency_rule") or _CURRENCY))
        title = "Müük" if et else "Sales"
    if by == "account":
        cards = _index(data["AccVc"], "AccNumber")
    elif by in ("customer", "supplier"):
        cards = _index(data["CUVc"])
    else:
        cards = items if by == "item" else _index(data.get("ITVc", []))
    if monthly:
        headings = ["Kuu" if et else "Month", title]
        keys = [m for m in months if not code or m == code]
        previous = "Sama kuu eelmisel aastal" if et else "Same month last year"
    else:
        headings = (["Kood", "Nimetus", *months, "Kokku"] if et else ["Code", "Name", *months, "Total"])
        keys = sorted(values)
        previous = "Sama periood eelmisel aastal" if et else "Same period last year"
    total_column = headings[-1]
    if _previous(spec):
        headings += [previous, "Muutus", "Muutus %"] if et else [previous, "Change", "Change %"]
    rows = []
    for key in keys:
        sales = values.get(key, Counter())
        total = sum((sales[m] for m in months), Decimal(0))
        cells = [key]
        if not monthly:
            cells.append(cards.get(key, {}).get("Comment" if by in ("item_group", "account") else "Name", ""))
            cells.extend(sales[m] for m in months)
        cells.append(total)
        if _previous(spec):
            prior = sales["prior"]
            change = total - prior
            cells.extend([prior, change, change * 100 / prior if prior else ""])
        rows.append(dict(zip(headings, cells)))
    if not monthly:
        rows.sort(key=lambda row: -row[total_column])
    notes = _purchase_notes(et, base, monthly, unconfirmed, omitted) if rid == PURCHASES else []
    if "cutoff" in data:
        cutoff = data["cutoff"]
        notes.insert(int(rid == PURCHASES),
                     f"Periood kestab veel. Eelmise aasta {title.lower()} on arvestatud kuni {cutoff}." if et else
                     f"The period is unfinished. Last year's {title.lower()} are included only through {cutoff}.")
    if not values or not rows:
        selection = "vastavaid oste" if rid == PURCHASES else "vastavat müüki"
        notes.append(f"Valikule {selection} ei olnud." if et else f"No {title.lower()} matched the selection.")
    if rid == PURCHASES:
        return headings, rows, notes, total_column
    label = f" ({base})" if base else ""
    notes.append((f"Müük on käibemaksuta baasvaluutas{label}. Arvestasin arve kuupäeva järgi kinnitatud ja "
                  f"tühistamata müügiarveid ning sularahaarveid. Lahutasin kreeditarved. "
                  f"Kinnitamata arveid jäi perioodil välja {unconfirmed}.") if et else
                 (f"Sales exclude VAT and use the base currency{label}. Counted confirmed, valid invoices and cash "
                  f"notes by invoice date. Credit notes were subtracted. "
                  f"Left out {_count(unconfirmed, 'unconfirmed invoice')} in the period."))
    if shared:
        notes.append("Mitme müügimehe ühine müük on eraldi real." if et else
                     "A shared sale appears on a separate line with all its salesperson codes.")
    return headings, rows, notes, total_column


def _purchase_notes(et, base, monthly, unconfirmed, omitted):
    if base:
        currency = f"Summad on baasvaluutas ({base})." if et else f"Amounts are in the base currency ({base})."
    else:
        currency = "Baasvaluuta on teadmata." if et else "The base currency is unknown."
    notes = [(f"Ostud on käibemaksuta. {currency} Arvestasin kinnitatud ja tühistamata ostuarveid "
              f"kande kuupäeva järgi. Lahutasin kreeditarved. Kinnitamata arveid jäi perioodil välja {unconfirmed}.")
             if et else
             (f"Purchases exclude VAT. {currency} Counted confirmed, valid purchase invoices by transaction date. "
              f"Credit notes were subtracted. Left out {_count(unconfirmed, 'unconfirmed invoice')} in the period.")]
    if monthly:
        notes.append("Välja jäi saabunud kaup, mille kohta pole veel arvet, ja kulud, millel pole ostuarvet." if et else
                     "Goods received but not yet invoiced, and costs without a purchase invoice, are excluded.")
    if not base:
        notes.append("Kui arvel oli valuuta ja kurss, teisendasin summa. Kursita summad jäid muutmata." if et else
                     "Converted amounts with a currency and a rate. Kept amounts without a rate as they were.")
    if n := omitted["rates"]:
        notes.append(f"Puuduva valuutakursi tõttu jäi välja {n} {'arve' if n == 1 else 'arvet'}." if et else
                     f"Left out {_count(n, 'invoice')} with a missing exchange rate.")
    if n := omitted["rows"]:
        notes.append(f"Jätsin välja {n} muud tüüpi rida." if et else
                     f"Left out {_count(n, 'row')} of other types.")
    return notes


def _orders(data, code, et, warehouse=""):
    headings = (["Artikkel", "Nimetus", "Tarnida", "Sellest kinnitamata", "Laoseis", "Puudu",
                 "Ostutellimustel", "Sellest kinnitamata ostutellimustel", "Osta", "Puudujäägiga tellimused"] if et else
                ["Item", "Name", "To deliver", "of it unconfirmed", "In stock", "Short now",
                 "On purchase orders", "of it on unconfirmed purchase orders", "To buy", "Orders short"])
    split = "MainStockBlock" in data
    main = next((r["MainStock"] for r in data.get("MainStockBlock", []) if r.get("MainStock")), "")
    fallback = Counter()
    none = "(puudub)" if et else "(none)"
    if split:
        headings.insert(2, "Ladu" if et else "Warehouse")
        headings.insert(-2, _FREE[et])
    items = _index(data["INVc"])
    available = _quantities(data, split)
    demand = defaultdict(Counter)
    unconfirmed, incoming, planned = Counter(), Counter(), Counter()
    excluded, orders = set(), set()
    varieties = False
    for reg in ("ORVc", "POVc"):
        for order in data[reg]:
            if order[0].get("Closed") == "1":
                continue
            for line in order:
                item = line.get("ArtCode")
                if not item or (code and item != code):
                    continue
                qty = Decimal(line.get("Quant", 0)) - Decimal(line.get("Shipd2", 0))
                if qty <= 0:
                    continue
                if line.get("VARList"):
                    varieties = True
                location = line.get("Location", main)
                key = (item, location) if split else item
                if split and reg == "POVc" and not line.get("Location"):
                    fallback[reg] += 1
                if reg == "POVc":
                    incoming[key] += qty
                    if line.get("OKFlag") != "1":
                        planned[key] += qty
                    continue
                number = line.get("SerNr", 0)
                orders.add(number)
                if items.get(item, {}).get("ItemType") != "1":
                    excluded.add(item)
                    continue
                if split and not line.get("Location"):
                    fallback[reg] += 1
                demand[key][line.get("OrdDate", ""), int(number)] += qty
                if line.get("OKFlag") != "1":
                    unconfirmed[key] += qty
    free = Counter()
    if split:
        # Reserve each warehouse's own demand before filtering the result.
        for key, stock in available.items():
            own = demand[key].total() if key in demand else 0
            free[key[0]] += max(0, stock - own)
    rows = []
    covered = 0
    for key, amounts in demand.items():
        item, location = key if split else (key, None)
        if warehouse and (location or none) != warehouse:
            continue
        total = amounts.total()
        # An order without a warehouse or a main warehouse cannot use unassigned stock.
        stock = 0 if split and not location else available[key]
        short = total - stock
        if short <= 0:
            covered += 1
            continue
        left = stock
        missed = []
        for date_number in sorted(amounts):
            left -= amounts[date_number]
            if left < 0:
                missed.append(str(date_number[1]))
        numbers = ", ".join(missed[:SHOWN])
        if len(missed) > SHOWN:
            numbers += (f" ja veel {len(missed) - SHOWN}" if et else f" and {len(missed) - SHOWN} more")
        cells = [item, items[item].get("Name", ""), float(total), float(unconfirmed[key]),
                 float(stock), float(short), float(incoming[key]), float(planned[key]),
                 float(max(0, short - incoming[key])), numbers]
        if split:
            cells.insert(2, location or none)
            cells.insert(-2, float(free[item] - max(0, available[key] - total)))
        rows.append(dict(zip(headings, cells)))
    checked = (len({item for item, _ in demand}) if split else len(demand)) + len(excluded)
    notes = [(f"Kontrollisin {checked} artiklit {len(orders)} avatud müügitellimusel." if et else
              f"Checked {_count(checked, 'item')} on {_count(len(orders), 'open sales order')}.")]
    if not rows and warehouse:
        which = (f" artikli {code} osas" if et else f" of item {code}") if code else ""
        notes[0] = (f"Laos {warehouse} ei ole ühelgi avatud müügitellimusel{which} puudujääki. " if et else
                    f"No open order is short{which} in warehouse {warehouse}. ") + notes[0]
    elif not rows:
        notes[0] = ((f"Artiklit {code} on kõigi avatud müügitellimuste jaoks piisavalt. " if code else
                     "Ühelgi avatud müügitellimusel ei ole puudujääki. ") if et else
                    (f"No open order is short of item {code}. " if code else "No open order is short. ")) + notes[0]
    unit = "item and warehouse combination" if split else "item"
    enough = (f"Piisava laoseisu tõttu jäi välja {covered} rida. " if split else
              f"Piisava laoseisuga artikleid jäi välja {covered}. ")
    notes.append((enough +
                  f"Lisaks jäi välja {len(excluded)} artiklit, mis ei ole laoartiklid. "
                  "Arvestasin ka kinnitamata müügitellimusi. Kaup läheb esmalt vanimale tellimusele. "
                  "Ostuvajadusest lahutasin avatud ostutellimuste saabumata kogused.") if et else
                 (f"Left out {_count(covered, unit)} with enough stock and {_count(len(excluded), 'non-stocked item')}. "
                  "Unconfirmed sales orders count. Stock goes to the oldest order first. "
                  "To buy excludes quantities still due on open purchase orders."))
    if split:
        sales, purchases = fallback["ORVc"], fallback["POVc"]
        if main:
            notes.append(f"Kui tellimusel ja real ladu puudus, kasutasin pealadu {main}. Selliseid ridu oli "
                         f"müügitellimustel {sales} ja ostutellimustel {purchases}." if et else
                         f"Assigned {_count(sales, 'sales order line')} and {_count(purchases, 'purchase order line')} "
                         f"without a warehouse to main warehouse {main}.")
        else:
            notes.append(f"Pealadu on määramata. Laota ridu on müügitellimustel {sales} ja ostutellimustel "
                         f"{purchases}. Nende laoseis on 0." if et else
                         f"No main warehouse is set. {_count(sales, 'sales order line')} and "
                         f"{_count(purchases, 'purchase order line')} have no warehouse. Counted zero stock for them.")
        notes.append(("Puudujäägi katmiseks võib piisata kauba toomisest teisest laost. " if et else
                      "A stock move from another warehouse may cover the shortage. ") + _NO_SUM[et])
    if varieties:
        notes.append("Tellimusel on teisendiga artikkel. Laoseis hõlmab kõiki artikli teisendeid." if et else
                     "Some order lines specify a variety. Stock combines all varieties of each item.")
    return headings, rows, notes


def _prices(data, code, et):
    headings = (["Hinnakiri", "Artikkel", "Nimetus", "Klient", "Hind", "Omahind", "Vahe", "Hind sisaldab käibemaksu"] if et else
                ["Price list", "Item", "Name", "Customer", "Price", "Cost price", "Difference", "Price includes VAT"])
    lists = _index(data["PLDefVc"])
    items = _index(data["INVc"])
    today = date.today().isoformat()
    rows, skipped = [], Counter()
    vat, currency = Counter(), Counter()
    for row in data["PLVc"]:
        name = row.get("PLCode", "")
        if code and name != code:
            continue
        entry = lists.get(name)
        if not entry:
            skipped["unknown"] += 1
            continue
        if entry.get("StartDate", "") > today or entry.get("EndDate", today) < today:
            skipped["inactive"] += 1
            continue
        taxed = entry.get("InclVAT", "0") != "0"
        foreign = entry.get("CurncyCode", "") not in ("", data.get("currency", ""))
        if foreign:
            currency[name] += 1
            continue
        item = items.get(row.get("ArtCode"), {})
        price = Decimal(row.get("ExVatPrice", 0))          # Books leaves a zero price out
        cost = Decimal(item.get("InPrice", 0))
        if price <= 0:
            skipped["zero"] += 1
        elif not cost:
            skipped["cost"] += 1
        elif price < cost:
            rows.append(dict(zip(headings, (name, row["ArtCode"], item.get("Name", ""), row.get("CustCode", ""),
                                            float(price), float(cost), float(cost - price), _yes(taxed, et)))))
        elif taxed:
            vat[name] += 1          # below cost with VAT is certain, above it is not
        else:
            skipped["higher"] += 1
    rows.sort(key=lambda row: -row[headings[6]])
    left_out = [(skipped[key], text) for key, text in (
        ("higher", "hind on omahinnaga võrdne või kõrgem" if et else "at or above cost"),
        ("zero", "hind puudub, on null või negatiivne" if et else "without a price above zero"),
        ("cost", "artiklil puudub omahind" if et else "whose item has no cost price"),
        ("inactive", "hinnakiri on aegunud või pole veel jõustunud" if et else "from lists that ended or have not started"),
        ("unknown", "hinnakirja ei ole olemas" if et else "from unknown price lists")) if skipped[key]]
    notes = ["Võrdlesin hindu, ka kliendipõhiseid, artiklikaardi omahinnaga." if et else
             "Compared prices, including customer prices, with the cost price on the item card."]
    if left_out:
        notes.append(("Välja jäänud hinnaread: " if et else "Price rows left out: ")
                     + "; ".join(f"{n} ({text})" if et else f"{n} {text}" for n, text in left_out) + ".")
    if vat:
        n, names = vat.total(), ", ".join(sorted(vat))
        notes.append(f"Käibemaksuga hindu, mis ei ole sellisena alla omahinna, kuid käibemaksuta võivad olla: {n} ({names})."
                     if et else f"{_count(n, 'price')} with VAT {'is' if n == 1 else 'are'} not below cost as "
                     f"{'it stands' if n == 1 else 'they stand'}, but may be without VAT ({names}).")
    if currency:
        names = ", ".join(sorted(currency))
        known = data.get("currency")
        notes.append((f"Jätsin välja {currency.total()} rida muus valuutas ({names})." if known else
                      f"Baasvaluutat ei õnnestunud lugeda. Jätsin välja {currency.total()} rida, mille hinnakirjal on valuuta ({names}).")
                     if et else
                     (f"Excluded {_count(currency.total(), 'row')} in another currency ({names})." if known else
                      f"Could not read the base currency. Excluded {_count(currency.total(), 'row')} from lists "
                      f"with a currency ({names})."))
    if not rows:
        notes.insert(0, "Ükski võrreldav hind ei ole alla omahinna." if et else "No comparable price is below cost.")
    return headings, rows, notes


def _customers(data, code, et):
    headings = (["Klient", "Nimi", "Loodud", "Kinnitamata arve"] if et else
                ["Customer", "Name", "Created", "Unconfirmed invoice"])
    confirmed, unconfirmed = set(), set()
    for row in data["IVVc"]:
        if row.get("CustCode") and row.get("Invalid") != "1":
            (confirmed if row.get("OKFlag") == "1" else unconfirmed).add(row["CustCode"])
    active = {r["CUCode"] for r in data.get("ActVc", []) if r.get("CUCode")}
    customers = [r for r in data["CUVc"] if r.get("Code") and r.get("CUType") == "1" and r.get("Closed") != "1"]
    remaining = [r for r in customers if r["Code"] not in confirmed]
    rows = [dict(zip(headings, (r["Code"], r.get("Name", ""), r.get("DateCreated", ""),
                                _yes(r["Code"] in unconfirmed, et)))) for r in remaining if r["Code"] not in active]
    excluded = len(customers) - len(remaining)
    notes = [(f"Kontrollisin {len(customers)} aktiivset klienti. Perioodil oli {excluded} kliendil kinnitatud ja "
              "tühistamata arve.") if et else
             (f"Checked {_count(len(customers), 'active customer')}. Excluded {excluded} with a confirmed, valid invoice "
              "in the period.")]
    if "ActVc" in data:
        blank = sum(not r.get("CUCode") for r in data["ActVc"])
        removed = len(remaining) - len(rows)
        notes.append(f"Jätsin välja {removed} klienti, kellel oli perioodil tegevus. Kliendikoodita tegevusi oli {blank}."
                     if et else f"Excluded {_count(removed, 'customer')} with activities in the period. "
                     f"{_count(blank, 'activity', 'activities')} had no customer code.")
    if not rows:
        notes.insert(0, "Ükski aktiivne klient ei vasta tingimustele." if et else
                     "No active customer meets the conditions.")
    return headings, rows, notes
