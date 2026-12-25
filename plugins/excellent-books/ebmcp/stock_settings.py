"""What the stock settings of this company do, and which of them do not fit together.

Rules: docs/research/2026-12-25-receipt-warnings-stock-settings-rules.md, part B. Only settings whose meaning is measured
or known are here. The names are those of the settings cards in Excellent Books, in English and Estonian.
"""
import re
from functools import partial

from . import reports
from .comparison_texts import decimal_sign, say
from .year_check import _read

_TICK, _TEXT = "tick", "text"
_SHOWN = 15         # the first ones, in this order; the others only when the person asks about them
# card, field, name (en, et), and a tick, a text or the choices 0, 1, ...
_SETTINGS = (
    ("MainStockBlock", "Chronology", "Chronology in Stock", "Kronoloogia laos", (("None", "Ei"), ("Per Location",
     "Lao kohta"), ("For all Locations", "Üle ladude"))),
    ("MainStockBlock", "ChronologyPerItem", "Per Item", "Artikli kohta", _TICK),
    ("MainStockBlock", "ChronologyOkOnly", "Ignore UnOKed Records", "Ignoreeri kinnitamata kaarte", _TICK),
    ("MainStockBlock", "dontAllowOvership", "Over Delivery", "Miinusesse lähetamine", (("Allow", "Luba"),
     ("Do Not Allow", "Ära luba"), ("Always Deliver", "Läheta alati"))),
    ("MainStockBlock", "AllowInvBeforeShip", "Invoices before Delivery", "Arved enne lähetust", _TICK),
    ("MainStockBlock", "DelivPlainItems", "Automatic delivery for Service and Plain Items",
     "Automaatne lähetus tavalistele ja teenusartiklitele", _TICK),
    ("MainStockBlock", "requireLocation", "Require Location", "Nõua ladu", _TICK),
    ("MainStockBlock", "MainStock", "Main Location", "Põhiladu", _TEXT),
    ("CostAccBlock", "PrimaryCostModel", "Primary Cost Model", "Peamine kulumudel", (("None", "Ei"), ("Cost Price",
     "Ostuhind"), ("% of Base Price", "% baashinnast"), ("Weighted Average", "Kaalutud keskmine"), ("Queued",
     "Kulujärjekord"))),
    ("MainStockBlock", "NoSerOnPU", "No Serial No. on Goods Receipts", "Ära nõua seerianumbrit laosissetulekul", _TICK),
    ("MainStockBlock", "SetDelDateToCurrent", "Set Delivery and Stock Movement Date to Day of OK",
     "Lähetuse ja laoliikumise kuupäevaks kinnitamise kuupäev", _TICK),
    ("MainStockBlock", "BKSHUpdOnPU", "Update Delivery Qty on OK-ing Goods Receipt",
     "Uuenda lähetatavat kogust laosissetuleku kinnitamisel", _TICK),
    ("MainStockBlock", "DelOrdQty", "Allow Delivered Qty greater than Ordered",
     "Luba lähetada rohkem, kui oli tellitud", _TICK),
    ("MainStockBlock", "dontAllowOverreceive", "Over Receive", "Rohkem kui ostutellitud", (("Allow", "Luba"),
     ("Do Not Allow", "Ära luba"))),
    ("CostAccBlock", "NoNLCostOnShip", "Cost of Sales Posting", "Müügikulu konteerimine", (("From Deliveries",
     "Lähetustel"), ("From Invoices (no posting from Deliveries)", "Arvetel (ei postita lähetuselt)"),
     ("From Invoices with Accrual from Deliveries", "Arvetel (kulu lähetuselt)"))),
    ("CostAccBlock", "QueuedCostModel", "Queued Cost Model", "Kulujärjekorra kulumudel", (("FIFO Price", "FIFO"),
     ("LIFO Price", "LIFO"))),
    ("CostAccBlock", "FIFOPerLocation", "Queued Cost Model per Location", "Kulujärjekord lao kohta", _TICK),
    ("CostAccBlock", "WAPerLocation", "Weighted Average per Location", "Kaalutud keskmine lao kohta", _TICK),
    ("CostAccBlock", "FIFOPerSerialNr", "Cost Price for Serial Number", "Seerianumbripõhine kulu konteerimine", _TICK),
    ("CostAccBlock", "ItemGroupCostModel", "Use Item Groups for Cost Model", "Kasuta artikliklasside kulumudelit",
     _TICK),
    ("CostAccBlock", "ItemGroupAccounts", "Use Item Groups for Cost Accounts", "Kasuta konteerimisel artikliklasse",
     _TICK),
    ("CostAccBlock", "RetCostPriceFromSH", "Original Cost on Returned Goods",
     "Algne kulu (lähetuselt) tagast. kaupadel", _TICK),
    ("CostAccBlock", "RetFIFOQue", "Credit Notes and Returned Goods", "Kreeditarved ja tagastatud kaubad",
     (("Insert as New Entry in Cost Queue", "Sisesta kulujärjekorda uue kirjena"),
     ("Insert at Original Position in Cost Queue", "Sisesta kulujärjekorda algsele positsioonile"))),
    ("CostAccBlock", "UpdateInv", "Cost Price at Invoicing", "Ostuhind arve tegemise hetkel", (("From Sales Order",
     "Müügitellimuselt"), ("From Item", "Artiklilt"), ("From Delivery/Shipment Notfication", "Tarne teatiselt"))),
    ("CostAccBlock", "CostAccForNonStocked", "Cost Accounting for Plain and Service Items",
     "Konteeri tavaliste ja teenusartiklite kulu", _TICK),
    ("CostAccBlock", "CompCostAccounts", "Post Structured Items Cost of Sales on Invoice",
     "Konteeri struktuurartiklite kulu müügiarvel", _TICK),
    ("CostAccBlock", "CorespondingAccounts", "Separate Transaction rows per Item",
     "Iga artikli kohta eraldi rida finantskandel", _TICK),
    ("CostAccBlock", "ObjOnStock", "Tag/Object on Stock Account", "Objekt laokontodele", _TICK),
    ("CostAccBlock", "UpdWeightAvFromRet", "Update Weighted Average from Returned Goods and Credit Notes",
     "Uuenda kaalutud keskmist tag. kaupadest ja kreeditarvetest", _TICK),
    ("CostAccBlock", "UpdWeightAvFromRetPU", "Update Weighted Average from Returned Goods to Supplier",
     "Uuenda kaalutud keskmist tarnijale tagastatud kaupadest", _TICK),
    ("CostAccBlock", "BookInPriceVariance", "Post Cost Price Variance (When using Cost Model \"Cost Price\")",
     "Konteeri Ostuhinna erinevus (kui kasutad mudelit \"Ostuhind\")", _TICK),
    ("CostAccBlock", "CostPerc", "% (beside % of Base Price)", "% (% baashinnast kõrval)", _TEXT),
    ("CostAccBlock", "WABase2", "Weighted Average in Base Currency 2", "Kaalutud keskmine Baasvaluuta 2-s", _TICK),
    ("MainStockBlock", "AllowInvBeforePU", "Purchase Invoices before Goods Receipt", "Ostuarve enne laosissetulekut",
     _TICK),
    ("MainStockBlock", "RecevPlainItems", "Service and Plain Items on Purchase Order",
     "Tavalised ja teenusartiklid ostutellimusel", (("No automatic receiving", "Tavaline"), ("Automatic receiving",
     "Automaatne sissetulek"), ("Allow amending received Quantity", "Luba muuta saadud kogust"))),
    ("MainStockBlock", "UpdateAvailable", "Decrease Available on Deliveries", "Vähenda laokogust lähetustel",
     (("Delivery is OKed", "Kui lähetus on kinnitatud"), ("When Delivery has been Created", "Kui lähetus on tehtud"))),
    ("MainStockBlock", "DelivSetBatch", "Automatically set Batch Serial Number on Delivery",
     "Automaatne partiinumber lähetusele", _TICK),
    ("MainStockBlock", "SortBatchOnBestBefore", "Sort Batch Serial Number on Best Before Date",
     "Sorteeri partiinumbrid parim enne kuupäeva järgi", _TICK),
    ("MainStockBlock", "ExtraCostsCalculation", "Extra Costs Calculation", "Lisakulude kalkulatsioon", (("Value",
     "Väärtus"), ("Weight", "Kaal"))),
    ("MainStockBlock", "BKUnderShipWarn", "Warn if delivering less than ordered",
     "Hoiata, kui lähetatakse vähem, kui on tellitud", _TICK),
    ("MainStockBlock", "BKSerialAlert", "Alert about Serial No. for Item without Serial No.Tracking",
     "Hoiata mittenõutud seerianumbri sisestamisel", _TICK),
    ("MainStockBlock", "NoSerOnNoneItems", "Do not allow Serial No. for Items without Serial No. Tracking",
     "Do not allow Serial No. for Items without Serial No. Tracking", _TICK),
    ("MainStockBlock", "NoBBOnNoneItems", "Do not allow Best Before for Items without Serial No. Tracking",
     "Do not allow Best Before for Items without Serial No. Tracking", _TICK),
    ("MainStockBlock", "ForceReason", "Force Reason", "Nõua põhjus lahtri täitmist", _TICK),
    ("MainStockBlock", "PONoOnPURowsOnly", "PO number only on Goods Receipt rows (not in header)",
     "Ostutell. nr ainult laosiss. ridadel (mitte päises)", _TICK),
    ("MainStockBlock", "UnitConvCalc", "Unit 2 Conversion Calculation", "Ühiku 2 arvutamine",
     (("Multiply by Coefficient", "Korruta koefitsiendiga"), ("Divide by Coefficient", "Jaga koefitsiendiga"))),
    ("MainStockBlock", "DefServiceLoc", "Service Location", "Teenindusladu", _TEXT),
    ("MainStockBlock", "updateSVGM", "Update Known Serial Number Register", "Uuenda müüdud seadmete registrit", _TICK),
    ("MainStockBlock", "MoreRowsOnStockTake", "Show 10 000 rows on stocktakings", "Kuva inventuuril 10 000 rida",
     _TICK),
    ("MainStockBlock", "NoWarnOnBarcodeScan", "Ignore barcode scan warnings", "Ignoreeri skanneerimisel hoiatusi",
     _TICK),
    ("MainStockBlock", "NoShowSerNrOnATile", "Do Not Show Serial/Batch No. in Delivery flip A",
     "Ära näita Seeria/Partii nr. Lähetuse A-vahelehel", _TICK),
)
_FUTURE = ("Disallow creating new records with trans. dates later than current date",
           "Ära luba luua kaarte tuleviku kuupäevaga")
_BY_FIELD = {row[1]: row for row in _SETTINGS}
_TOGETHER = {"Chronology", "ChronologyPerItem", "dontAllowOvership", "PrimaryCostModel", "QueuedCostModel", "FIFOPerLocation"}      # _conflicts

_STOCK = r"\b(stock|inventory|warehouses?|goods receipts?|deliver\w*|cost|ladu\w*|lao\w*|lähet\w*|kulu\w*|kronoloogia\w*|chronology)\b"
_SETTING = (r"\b(settings?|set ?up|configured|seadistus\w*|seaded|seadeid|seadistatud|häälestatud)\b|\blaosead\w*")
_MODEL = (r"\b(cost(ing)? (model|method)|valuation method|kulumudel\w*|kuluarvestus\w*)\b|"
          r"\b(we|our|us|meil|meie|me)\b.*\b(fifo|lifo|weighted average|kaalutud keskmi\w*)\b")
_BELOW = r"\b(stock|inventory|ladu|laoseis\w*|lattu|laos|lähetada)\b"
_ZERO = r"\b(below zero|under zero|negative|minus|miinus\w*|more than (is|we have) in stock|rohkem,? kui (on )?laos( on)?)\b"
_MAY = r"\b(can|could|may|allow(s|ed)?|let|possible|võib|võime|saab|saame|tohib|lubatud|lubab|luba)\b"
_OURS = r"\b(our|we|my|us|meie|meil|me|minu|mul)\b"
KEYWORDS = "|".join((_SETTING, _MODEL, _ZERO))
# How to change a setting is product help. A list of items is another answer.
_OTHER = (r"\bhow (to|(do|can|could|should|would) (i|we|you))\b|\bwhere (do|can|is|are|to)\b|\bwhy\b|\bdifference\b|"
          r"\b(change|switch|enable|disable|activate|turn|edit)\b|"
          r"\b(which|what|show|list)\b( me)?( all)?( the)? (items?|products?|goods|orders?|deliver\w*|documents?)\b|"
          r"\bkuidas (?!.*\b(on seadistatud|seadistatud on|töötavad|töötab|mõjutavad)\b)|\b(kus|kust|miks|vahe|erinevus)\b|"
          r"\b(muuda|muuta|muudan|seadistada|seadistan|häälestada|sisse lülitada|välja lülitada)\b|"
          r"\b(millis\w*|mis|näita) (artik\w*|kaub\w*|toot\w*|tellimus\w*|lähetus\w*)\b|"
          r"\b(printer|print|e-?mail|user|kasutaja\w*|trüki\w*|prindi\w*|template|report|aruan\w*)\b")


def matches(question, keywords):
    own = (question or keywords or "").casefold().replace("’", "'")
    text = f"{question or ''} {keywords or ''}".casefold().replace("’", "'")
    asked = (re.search(_SETTING, text) and re.search(_STOCK, text) or re.search(_MODEL, text)
             or re.search(_BELOW, text) and re.search(_ZERO, text) and re.search(_MAY, own) and re.search(_OURS, own))
    return bool(asked) and not re.search(_OTHER, own)


def _text(language, key, **values):
    return say(language, "cmp.settings." + key, **values)


def entry(make, rid):
    spec = {"setting": dict(type="string", label=" / ".join(_text(lang, "spec.setting") for lang in ("en", "et")))}
    return make(rid, "modIN", *(_text(lang, k) for k in ("name", "question") for lang in ("en", "et")), KEYWORDS, spec)


def excel_spec(field, value, language):
    return _text(language, "spec." + field), value


def headings(language, spec):
    return [_text(language, key) for key in ("setting", "now", "means")]


def check_spec(spec, language, today):
    if "setting" in spec and (not isinstance(spec["setting"], str) or len(spec["setting"].strip()) < 2):
        raise reports.SpecError(_text(language, "bad"))


def _name(language, pair):
    """Books' own word. The other languages show the English one."""
    return pair[language == "et"]


def _row(language, setting, values):
    _, field, en, et, kind = setting
    now, name = values.get(field, ""), _name(language, (en, et))
    meaning = partial(_text, language)
    if kind == _TICK:
        if now == "1":
            return name, meaning("on"), meaning("m." + field)
        return (name, meaning("off"), meaning("when_on", meaning=meaning("m." + field))) if now in ("", "0") else (
            name, now, meaning("unknown"))
    if kind == _TEXT:
        return name, decimal_sign(language, now) if field == "CostPerc" else now or meaning("empty"), meaning("m." + field)
    choice = now or "0"
    if not choice.isdecimal() or int(choice) >= len(kind):
        return name, now, meaning("unknown")
    shown = _name(language, kind[int(choice)])
    if field == "PrimaryCostModel" and choice == "4":
        shown = _model(language, values)
    each = field in ("Chronology", "dontAllowOvership", "PrimaryCostModel", "dontAllowOverreceive", "NoNLCostOnShip")
    return name, shown, meaning(f"m.{field}.{choice}" if each else "m." + field)


def _model(language, values):
    queued = _BY_FIELD["QueuedCostModel"][4]
    order = values.get("QueuedCostModel") or "0"
    kind = f" ({_name(language, queued[int(order)])})" if order in ("0", "1") else ""
    return _name(language, _BY_FIELD["PrimaryCostModel"][4][4]) + kind


def _conflicts(language, stock, cost, lock):
    """Settings that work against each other. None = that card could not be read."""
    text = partial(_text, language)

    def name(field):
        return _name(language, _BY_FIELD[field][2:4])

    notes, dated = [], (stock or {}).get("Chronology") in ("1", "2")
    if stock is not None and cost is not None and cost.get("PrimaryCostModel") == "4":
        model = _model(language, cost)
        if stock.get("dontAllowOvership") != "1":
            notes.append(text("below_zero", model=model, setting=name("dontAllowOvership"),
                              value=_name(language, _BY_FIELD["dontAllowOvership"][4][1])))
        if not dated:
            notes.append(text("no_order", model=model, setting=name("Chronology")))
        elif (cost.get("FIFOPerLocation") == "1") != (stock["Chronology"] == "1"):
            notes.append(text("queue", queue=name("FIFOPerLocation"), setting=name("Chronology")))
        if notes:
            notes.append(text("consultant"))
    if dated and lock is not None and lock.get("DisallowFutureDate") != "1":
        notes.append(text("future", setting=_name(language, _FUTURE), card=text("DBLockBlock")))
    return notes


def run(reader, spec, language, hr_gate, today):
    from . import comparisons

    text = partial(_text, language)
    values, unread, absent = {}, [], set()
    for card in ("MainStockBlock", "CostAccBlock", "DBLockBlock"):
        fields = [row[1] for row in _SETTINGS if row[0] == card] or ["DisallowFutureDate"]
        # An older Books does not have every setting: ask for the rest without them.
        absent.update((comparisons._listing(reader.session, card, fields) or {}).get("unknown", ()))
        fields = " ".join(f for f in fields if f not in absent)
        rows = _read(reader, card, fields, spec, language, hr_gate) if fields else None
        values[card] = None if rows is None else (rows or [{}])[0]
        if rows is None:
            unread.append(text(card))
    word = " ".join(spec.get("setting", "").split()).casefold()
    wanted = [s for s in _SETTINGS if word in s[2].casefold() or word in s[3].casefold()] if word else _SETTINGS[:_SHOWN]
    wanted = [s for s in wanted if s[1] not in absent]
    table = [_row(language, s, values[s[0]]) for s in wanted if values[s[0]] is not None]
    # A question about another setting, such as serial numbers, gets no advice about the cost model.
    about = not word or any(s[1] in _TOGETHER for s in wanted)
    notes = _conflicts(language, *values.values()) if about else []
    if unread:
        notes.insert(0, text("unread", names=", ".join(unread)))
    elif about and not notes:
        notes.append(text("fits"))
    if word and not wanted:
        notes.insert(0, text("none", word=spec["setting"].strip(), stock=text("MainStockBlock"), cost=text("CostAccBlock")))
    if not word and table:
        notes += [text("own_model"), text("more", n=len(table))]
    return text("title"), table, notes
