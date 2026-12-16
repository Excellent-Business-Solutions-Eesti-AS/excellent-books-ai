"""Field labels and planner messages for approval previews."""

import re
from decimal import Decimal

from . import page_texts

from .money import FIELD_KEYS as _MONEY_FIELDS, pad as _money

_COMMON = {
    "okflag": ("Approved", "Kinnitatud"),
    "doneflag": ("Completed", "Lõpetatud"),
    "paymode": ("Payment method", "Tasumisviis"),
    "comment": ("Comment", "Kommentaar"),
    "ordernr": ("Order number", "Tellimuse number"),
    "custcode": ("Customer code", "Kliendi kood"),
    "vatcode": ("VAT code", "Käibemaksukood"),
    "bankfeeval": ("Bank fee", "Pangatasu"),
    "paydeal": ("Payment terms", "Tasumistingimus"),
    "sernr": ("Document number", "Dokumendi number"),
    "acttype": ("Activity type", "Tegevuse tüüp"),
    "plcode": ("Price list", "Hinnakiri"),
    "artcode": ("Item code", "Artikli kood"),
    "exvatprice": ("Price excluding VAT", "Hind ilma käibemaksuta"),
    "code": ("Code", "Kood"),
    "accnumber": ("Account number", "Konto number"),
    "name": ("Name", "Nimi"),
    "barcode": ("Barcode", "Vöötkood"),
    "alternativecode": ("Alternative code", "Alternatiivkood"),
    "itemtype": ("Item type", "Artikli tüüp"),
    "vatnr": ("VAT registration number", "Käibemaksukohustuslase number"),
    "regnr1": ("Registration number", "Registrikood"),
    "regnr2": ("Reg. no. 2", "Reg.nr. 2"),
    "custname": ("Customer name", "Kliendi nimi"),
    # Additional fields shown by the supported workflows.
    "vecode": ("Supplier code", "Tarnija kood"),
    "vename": ("Supplier name", "Tarnija nimi"),
    "invdate": ("Invoice date", "Arve kuupäev"),
    "orddate": ("Order date", "Tellimuse kuupäev"),
    "qtdate": ("Quotation date", "Pakkumise kuupäev"),
    "shipdate": ("Delivery date", "Lähetuse kuupäev"),
    "duedate": ("Due date", "Tähtaeg"),
    "validuntildate": ("Valid until", "Kehtib kuni"),
    "credinv": ("Invoice being credited", "Krediteeritav arve"),
    "invtype": ("Invoice type", "Arve tüüp"),
    "quant": ("Quantity", "Kogus"),
    "price": ("Unit price", "Ühikuhind"),
    "sum": ("Amount", "Summa"),
    "sum4": ("Total including VAT", "Kokku koos käibemaksuga"),
    "basesum4": ("Total in base currency", "Kokku baasvaluutas"),
    "vatval": ("VAT amount", "Käibemaksusumma"),
    "curncycode": ("Currency", "Valuuta"),
    "spec": ("Description", "Kirjeldus"),
    "vrebate": ("Discount %", "Allahindlus %"),
    "custordnr": ("Customer order number", "Kliendi tellimuse number"),
    "ourcontact": ("Our representative", "Meie esindaja"),
    "custcontact": ("Customer contact", "Kliendi kontaktisik"),
    "refstr": ("Reference number", "Viitenumber"),
    "curpayval": ("Payment total in currency", "Makse summa valuutas"),
    "payval": ("Payment total", "Makse summa"),
    "bankval": ("Bank amount", "Pangasumma"),
    "bankcurncy": ("Bank currency", "Pangavaluuta"),
    "ponr": ("Purchase order number", "Ostutellimuse number"),
    "excveinvoicenr": ("Supplier’s invoice number", "Tarnija arve number"),
    "veitemcode": ("Supplier’s item code", "Tarnija artiklikood"),
    "uprice": ("Unit price", "Ühikuhind"),
    "location": ("Warehouse", "Ladu"),
    "startdate": ("Start date", "Alguskuupäev"),
    "starttime": ("Start time", "Algusaeg"),
    "endtime": ("End time", "Lõpuaeg"),
    "enddate": ("End date", "Lõpukuupäev"),
    "mainpersons": ("Responsible people", "Vastutajad"),
    "text": ("Text", "Tekst"),
    "deadlinedate": ("Deadline date", "Tähtaja kuupäev"),
    "deadlinetime": ("Deadline time", "Tähtaja kellaaeg"),
    "unitcode": ("Unit", "Ühik"),
    "objects": ("Objects", "Objektid"),
    "objstr": ("Objects", "Objektid"),
    "regdate": ("Recorded on", "Kirjendatud"),
    "regtime": ("Recording time", "Kirjendamise kellaaeg"),
    "okmark": ("Approval mark", "Kinnitamise märge"),
    "okby": ("Approved by", "Kinnitaja"),
    "rate": ("Exchange rate", "Kurss"),
    "salesman": ("Salesperson", "Müügiesindaja"),
    "projnr": ("Project number", "Projekti number"),
    "officialsernr": ("Official serial number", "Ametlik seerianumber"),
    "invalid": ("Invalid", "Kehtetu"),
    "closed": ("Closed", "Suletud"),
    # Connector-owned preview details and batch messages.
    "register": ("Register", "Register"),
    "action": ("Action", "Tegevus"),
    "operation": ("Operation", "Toiming"),
    "record_id": ("Record ID", "Kirje tunnus"),
    "field": ("Field", "Väli"),
    "value": ("Value", "Väärtus"),
    "why": ("Reason", "Põhjus"),
    "refused": ("Refused", "Keeldutud"),
}

_OVERRIDES = {
    ("actvc", "okflag"): ("Done", "Tehtud"),
    ("actvc", "transdate"): ("Activity date", "Tegevuse kuupäev"),
    ("actvc", "cucode"): ("Contact code", "Kontakti kood"),
    ("actvc", "cuname"): ("Contact name", "Kontakti nimi"),
    ("actvc", "contact"): ("Contact person", "Kontaktisik"),
    ("cuvc", "code"): ("Contact code", "Kontakti kood"),
    ("cuvc", "person"): ("Contact person", "Kontaktisik"),
    ("cuvc", "cutype"): ("Customer", "Klient"),
    ("cuvc", "vetype"): ("Supplier", "Tarnija"),
    ("cuvc", "custtype"): ("Contact type", "Kontakti tüüp"),
    ("cuvc", "invaddr0"): ("Address", "Aadress"),
    ("cuvc", "invaddr1"): ("Address line 2", "Aadressi teine rida"),
    ("cuvc", "invaddr2"): ("City", "Linn"),
    ("cuvc", "invaddr3"): ("Postal code", "Sihtnumber"),
    ("cuvc", "region"): ("Region", "Piirkond"),
    ("cuvc", "countrycode"): ("Country code", "Riigi kood"),
    ("cuvc", "email"): ("Email", "E-post"),
    ("cuvc", "phone"): ("Phone", "Telefon"),
    ("cuvc", "mobile"): ("Mobile phone", "Mobiiltelefon"),
    ("cuvc", "wwwaddr"): ("Website", "Veebisait"),
    ("cuvc", "role"): ("Contact role", "Kontakti roll"),
    ("cuvc", "contacts"): ("Contacts", "Kontaktid"),
    ("cuvc", "already"): ("Roles already set", "Rollid juba märgitud"),
    ("expvc", "transdate"): ("Expense claim date", "Kulutuse kuupäev"),
    ("expvc", "person"): ("Employee", "Töötaja"),
    ("expvc", "name"): ("Employee name", "Töötaja nimi"),
    ("expvc", "expdate"): ("Receipt date", "Tšeki kuupäev"),
    ("expvc", "docnr"): ("Document number", "Dokumendi number"),
    ("expvc", "sum"): ("Amount including VAT", "Summa koos käibemaksuga"),
    ("expvc", "payval"): ("Claim total", "Kulutuse summa"),
    ("expvc", "ppoknr"): ("Linked payout number", "Seotud väljamakse number"),
    ("invc", "code"): ("Item code", "Artikli kood"),
    ("invc", "name"): ("Item name", "Artikli nimetus"),
    ("invc", "unittext"): ("Unit", "Ühik"),
    ("invc", "group"): ("Item group", "Artikliklass"),
    ("invc", "terminated"): ("Closed", "Suletud"),
    ("invc", "items"): ("Items", "Artiklid"),
    ("invc", "also_on"): ("Also used by items", "Kasutusel ka artiklitel"),
    ("ipvc", "transdate"): ("Date payment received", "Laekumise kuupäev"),
    ("ipvc", "paydate"): ("Date payment received", "Laekumise kuupäev"),
    ("ipvc", "invoicenr"): ("Sales invoice number", "Müügiarve number"),
    ("ipvc", "recval"): ("Amount received", "Saadud summa"),
    ("ipvc", "cupnr"): ("Prepayment number", "Ettemakse number"),
    ("ivvc", "paydate"): ("Payment due date", "Laekumistähtaeg"),
    ("ivvc", "invcomment"): ("Invoice comment", "Arve kommentaar"),
    ("ivvc", "sernr"): ("Invoice number", "Arve number"),
    ("opvc", "orderedflag"): ("Ordered", "Tellitud"),
    ("opvc", "paydate"): ("Payment date", "Tasumise kuupäev"),
    ("opvc", "recval"): ("Amount paid", "Tasutud summa"),
    ("opvc", "visernr"): ("Purchase invoice number in Books", "Ostuarve number Booksis"),
    ("orvc", "sernr"): ("Order number", "Tellimuse number"),
    ("pldefvc", "code"): ("Price list code", "Hinnakirja kood"),
    ("plvc", "custcode"): ("Customer this price applies to", "Klient, kellele hind kehtib"),
    ("puvc", "transdate"): ("Goods receipt date", "Laosissetuleku kuupäev"),
    ("puvc", "name"): ("Item name", "Artikli nimetus"),
    ("puvc", "comment_in_books"): ("Comment in Books", "Kommentaar Booksis"),
    ("puvc", "closed_in_books"): ("Closed in Books", "Booksis suletud"),
    ("puvc", "will_change_stock_by"): ("Stock increase by item", "Laoseisu kasv artiklite kaupa"),
    ("puvc", "price_set_by"): ("Unit price set by", "Ühikuhinna määraja"),
    ("puvc", "total_set_by"): ("Total set by", "Kogusumma määraja"),
    ("puvc", "total"): ("Total", "Kokku"),
    ("puvc", "already_received"): ("Earlier goods receipts", "Varasemad laosissetulekud"),
    ("puvc", "document"): ("Document number", "Dokumendi number"),
    ("qtvc", "sernr"): ("Quotation number", "Pakkumise number"),
    ("trvc", "number"): ("Entry number", "Kande number"),
    ("trvc", "debval"): ("Debit", "Deebet"),
    ("trvc", "credval"): ("Credit", "Kreedit"),
    ("trvc", "curdebval"): ("Debit in currency", "Deebet valuutas"),
    ("trvc", "curcredval"): ("Credit in currency", "Kreedit valuutas"),
    ("trvc", "curncy"): ("Currency", "Valuuta"),
    ("trvc", "intyc"): ("Subsystem", "Alamsüsteem"),
    ("vivc", "invoicenr"): ("Supplier’s invoice number", "Tarnija arve number"),
    **{(register, "transdate"): ("Posting date", "Kande kuupäev")
       for register in ("ivvc", "vivc", "opvc", "trvc")},
    **{(register, "addr0"): ("Customer name on document", "Kliendi nimi dokumendil")
       for register in ("ivvc", "orvc", "qtvc", "shvc")},
}

# Raw preview aliases emitted by the specialized planners.
_ALIASES = {
    "cuvc": {
        "vat_number": "vatnr", "registration_number": "regnr1", "address": "invaddr0",
        "address2": "invaddr1", "city": "invaddr2", "postcode": "invaddr3", "country": "countrycode",
        "website": "wwwaddr", "contact_person": "person", "type": "custtype",
        "customer": "cutype", "supplier": "vetype",
    },
    "invc": {"unit": "unittext", "alternative_code": "alternativecode", "item_type": "itemtype"},
    "puvc": {
        "vendor": "vecode", "vendor_name": "vename", "date": "transdate",
        "supplier_invoice_nr": "excveinvoicenr", "item": "artcode", "quantity": "quant",
        "unit_price": "uprice", "vendor_item_code": "veitemcode",
    },
}

_CHECKBOXES = frozenset({"okflag", "doneflag", "orderedflag", "terminated"})
# CUType and VEType are the Customer and Supplier ticks only on a contact card; elsewhere they hold
# other values and stay as they are.
_REGISTER_CHECKBOXES = frozenset({("cuvc", "cutype"), ("cuvc", "vetype"), ("puvc", "closed_in_books"),
                                  # Closed is a tick on contacts and orders, a number elsewhere
                                  # (field listing 8.5.56.1369); every Invalid is a number.
                                  ("cuvc", "closed"), ("orvc", "closed")})

_RECORD_TYPES = {
    "ivvc": ("Sales invoice", "Müügiarve"),
    "ipvc": ("Incoming payment", "Laekumine"),
    "expvc": ("Expense claim", "Kuluaruanne"),
    "actvc": ("Activity", "Tegevus"),
    "puvc": ("Goods receipt", "Laosissetulek"),
    "orvc": ("Sales order", "Müügitellimus"),
    "qtvc": ("Quotation", "Pakkumine"),
    "cuvc": ("Contact", "Kontakt"),
    "invc": ("Item", "Artikkel"),
    "opvc": ("Outgoing payment", "Tasumine"),
    "vivc": ("Purchase invoice", "Ostuarve"),
    "trvc": ("Transaction", "Kanne"),
    "povc": ("Purchase order", "Ostutellimus"),
    "shvc": ("Delivery", "Lähetus"),
}
_BOOKS_VALUES = {("ivvc", "invtype"): {"3": ("Credit note", "Kreeditarve")}}


def _number_key(value):
    """A whole number written any way planning accepts ("3", "03", "+3", 3.0) as "3"; else the
    value as text (Sol re-check of 01c7a6c9, MUST 2: planning reads InvType as a number)."""
    try:
        number = Decimal(str(value).strip())
    except (ArithmeticError, ValueError):
        return str(value)
    if number.is_finite() and number == number.to_integral_value() and number.adjusted() < 6:
        return str(int(number))
    return str(value)


def _lookup_field(register, field):
    key = field.casefold() if isinstance(field, str) else ""
    return _ALIASES.get(register, {}).get(key, key)


def _invoice_type(preview):
    fields = preview.get("fields")
    if isinstance(fields, list):
        for field in fields:
            if isinstance(field, dict) and _lookup_field("ivvc", field.get("field")) == "invtype":
                return field.get("after", field.get("value"))
    document = preview.get("document_now")
    header = document.get("header") if isinstance(document, dict) else None
    if isinstance(header, dict):
        return next((raw for field, raw in header.items() if field.casefold() == "invtype"), None)
    return None


def record_type(register, preview, language):
    key = register.casefold() if isinstance(register, str) else ""
    names = _RECORD_TYPES.get(key)
    if key == "ivvc":
        invoice_type = _invoice_type(preview)
        names = _BOOKS_VALUES[(key, "invtype")].get(_number_key(invoice_type), names)
    return names[language == "et"] if names else register or ""


def label(register, field, language):
    register = register.casefold() if isinstance(register, str) else ""
    key = _lookup_field(register, field)
    captions = _OVERRIDES.get((register, key)) or _COMMON.get(key)
    if captions is None:
        return field
    en, *translations = captions
    if language == "et" and translations and translations[0]:
        return translations[0]
    return en


def labels(register, fields, language):
    """Keep the original fields and their order, qualifying only colliding captions."""
    pairs = [(field, label(register, field, language)) for field in fields]
    seen, duplicates = set(), set()
    for _, caption in pairs:
        if isinstance(caption, str):
            if caption in seen:
                duplicates.add(caption)
            seen.add(caption)
    for field, caption in pairs:
        if isinstance(caption, str) and caption in duplicates:
            caption = f"{caption} ({field})"
        yield field, caption


def _field_amount(register, field, value):
    key = _lookup_field(register, field)
    if key in _MONEY_FIELDS or (register == "puvc" and key == "total"):
        return _money(value, decimal_comma=register == "puvc")
    return value


def _preview_amounts(data, register):
    """Format amounts in the preview's field tables and document snapshot."""
    if isinstance(data, list):
        return [_preview_amounts(row, register) for row in data]
    if not isinstance(data, dict):
        return data
    field = data.get("field")
    return {
        key: _preview_amounts(item, register)
        if key in ("fields", "lines", "document_now", "header", "line_now") or str(key).isdecimal()
        else _field_amount(register, field if key in ("before", "after", "value") else key, item)
        for key, item in data.items()
    }


_RESULT_LINE = re.compile(r"line ([0-9]+)(?: (.+))?")


def write_result(outcome, register, language, *, person=False):
    """Label write evidence for the approval page or the tool caller."""
    result = dict(outcome)

    def evidence(row):
        if not isinstance(row, dict) or "field" not in row:
            return row
        caption = label(register, row["field"], language)
        if person:
            return dict(row, field=caption)
        return dict(row, field_label=caption) if caption != row["field"] else row

    def field_name(field):
        caption = label(register, field, language)
        return caption if person or caption == field else f"{caption} ({field})"

    for key in ("erp_said", "not_saved"):
        if isinstance(rows := result.get(key), list):
            result[key] = [evidence(row) for row in rows]
    for key in ("refused", "unverified", "not_found_after_create", "outcome"):
        if isinstance(nested := result.get(key), dict):
            result[key] = write_result(nested, register, language, person=person)
        elif isinstance(nested, list):
            result[key] = [write_result(row, register, language, person=person)
                           if isinstance(row, dict) else row for row in nested]
    if names := result.get("changed_after_write"):
        captions = []
        for name in names:
            if line := _RESULT_LINE.fullmatch(name):
                number, field = line.groups()
                place = ("Rida " if language == "et" else "Line ") + number
                captions.append(f"{place} {field_name(field)}" if field else place)
            else:
                captions.append(field_name(name))
        result["changed_after_write"] = captions
        if isinstance(note := result.get("note"), str):
            result["note"] = note.replace(", ".join(names), ", ".join(captions))
    return result


_SUMMARY_BUCKETS = {
    "created": "saved", "roles_added": "saved", "refused": "unsaved",
    "not_found_after_create": "unsaved", "not_attempted": "unsaved",
    "flags_not_set": "partial", "unverified": "uncertain", "already": "already",
}


def outcome_summary(outcome, register, language, *, record_id=None):
    """Describe the verified outcome and identify records without exposing result internals."""
    from . import write_outcome

    outcome = outcome.get("outcome", outcome)
    name = record_type(outcome.get("register") or register, {}, language)
    copy = {key: pair[language == "et"] for key, pair in page_texts.WRITE_SUMMARY.items()}
    status = outcome.get("status")
    if status in ("awaiting_approval", "approved", "executing"):
        return copy[status]
    if isinstance(outcome.get("created"), list):
        sentences = []
        for bucket, key in _SUMMARY_BUCKETS.items():
            codes = ", ".join(str(row["code"]) for row in outcome.get(bucket, ()) if row.get("code"))
            if codes:
                sentences.append(f"{name} {codes}. {copy[key]}")
        return "\n".join(sentences) or copy["unsaved"]
    number = outcome.get("record_id") or outcome.get("document") or record_id
    if status in ("created", "updated", "written") or outcome.get("posted") is True:
        message = copy["saved"]
        if outcome.get("not_saved"):
            message += f" {copy['partial']} {copy['check']}"
        elif outcome.get("changed_after_write"):
            message += f" {copy['check']}"
    elif outcome.get("posted") is False and outcome.get("document"):
        message = copy["receipt_unapproved"]
    elif status == "not_saved":
        message = f"{copy['partial']} {copy['check']}"
    elif (status == "unverified" or outcome.get("posted") == "unverified"
          or (status == "refused" and outcome.get("proof") != write_outcome.WRITE_SEQUENCE_PROOF)):
        message = copy["uncertain"]
    elif (status in ("refused", "not_attempted", "not_written", "not_created",
                     "declined", "connection_changed") or outcome.get("error") == "declined"):
        message = copy["unsaved"]
    else:
        return outcome.get("why") or outcome.get("note") or outcome.get("message") or ""
    target = " ".join(str(part) for part in (name, number) if part)
    return f"{target}. {message}" if target else message


# Values the connector writes into a preview itself, shown in the person's language.
# Keyed by the connector's own lower-case preview names, matched exactly: a Books field (OKFlag,
# Group, an added Action) never matches, so a customer's value is never relabelled (Sol re-check
# of a6257c4d, MUST).
_SET_BY_BOOKS = {"set by Excellent Books": ("set by Excellent Books", "määrab Excellent Books")}
_CONNECTOR_VALUES = {
    ("cuvc", "type"): {"company": ("company", "ettevõte"), "person": ("person", "eraisik")},
    ("cuvc", "role"): {"customer": ("customer", "klient"), "supplier": ("supplier", "tarnija")},
    ("invc", "item_type"): {"stocked": ("stocked item", "laoartikkel")},
    ("invc", "unit"): _SET_BY_BOOKS,
    ("invc", "group"): _SET_BY_BOOKS,
    (None, "action"): {"create": ("new record", "uus kirje"), "update": ("change", "muudatus"),
                       "approve": ("approval", "kinnitamine"), "batch": ("several records", "mitu kirjet")},
}


def value(register, field, value, language, *, connector=False):
    register = register.casefold() if isinstance(register, str) else ""
    key = _lookup_field(register, field)
    if connector and isinstance(value, str):
        known = _CONNECTOR_VALUES.get((register, field)) or _CONNECTOR_VALUES.get((None, field)) or {}
        if names := known.get(value):
            return names[language == "et"]
    elif not connector and type(value) in (str, int, float):
        known = _BOOKS_VALUES.get((register, key), {})
        if known and (names := known.get(_number_key(value))):
            return names[language == "et"]
    if isinstance(value, bool):
        checked = value
    else:
        if key not in _CHECKBOXES and (register, key) not in _REGISTER_CHECKBOXES:
            return _field_amount(register, field, value)
        if value is not None and (type(value) not in (int, str) or value not in (0, 1, "0", "1", "")):
            return value
        checked = value in (1, "1")
    if language == "et":
        return "Jah" if checked else "Ei"
    return "Yes" if checked else "No"


_NOT_WRITTEN = ("Nothing is written yet.", "Midagi pole veel salvestatud.")
_ITEMS_NOT_WRITTEN = ("Nothing has been written yet. The group decides the cost account.",
                      "Midagi pole veel salvestatud. Kulukonto määrab artikliklass.")
_CORRECT_IN_BOOKS = "It cannot be undone through this connector: only a person in Excellent Books can correct it."
_CORRECT_IN_BOOKS_ET = "Seda saab parandada ainult Excellent Booksis."
_FEE_PERSON = (": Excellent Books books the amount received against the invoice or prepayment and "
                "the fee apart, out of the bank account to bank services. When the bank credited "
                "the payment less its fee, the amount received is the full amount the customer paid.")
_FEE = (": Excellent Books books RecVal against the invoice or prepayment and the fee apart, "
        "out of the bank account to bank services. When the bank credited the payment less its "
        "fee, RecVal is the full amount the customer paid.")
_FEE_ET = (". Excellent Books kannab saadud summa arve katteks või ettemaksuks. Pangatasu "
           "võetakse pangakontolt maha ja kantakse pangateenuste kulukontole. Kui pank pidas "
           "tasu kinni, on saadud summa kogu summa, mille klient maksis.")
_CREDIT_OPEN = "Invoice {invoice} has {open} open."
_CREDIT_OPEN_ET = "Arvel {invoice} on tasumata {open}."
_CREDIT_UNAVAILABLE = "This preview could not compare the credit note with invoice {invoice}."
_CREDIT_UNAVAILABLE_ET = "Eelvaates ei õnnestunud kreeditarvet arvega {invoice} võrrelda."
_CREDIT_LIMIT = " At least {limit} records reference this invoice."
_CREDIT_LIMIT_ET = " Sellele arvele viitab vähemalt {limit} kirjet."
_PRICE_MISMATCH = (", not price list {proposed_list}: Excellent Books uses a customer's own "
                   "price only on that customer's own price list, so this price is not used "
                   "until customer {customer} is moved to price list {proposed_list}.")
_PRICE_MISMATCH_ET = (". See kliendihind hakkab kehtima siis, kui kliendile {customer} määratakse "
                      "hinnakiri {proposed_list}.")
_LIST_PRICE_EDIT = ("This is price list {list}'s price for the item. A customer with an own "
                    "price for it keeps that price")
_DATE_END = (" Through the connector Books stores this date as 2027-01-31-style text and then "
             "takes no further change of this quotation; change it in Excellent Books.")
_DATE_END_ET = (" Kui Books kuupäeva salvestab, kuvatakse see kujul 2027-01-31. Pärast seda saab "
                "pakkumist muuta ainult Excellent Booksis.")
_RECEIPT_STOCK = "The receipt is created already OK'd, so stock moves immediately."

# Each pair uses the same named placeholders. Planners supply the original display precision.
_MESSAGES = {
    "own_register": (
        "{register} is your company's own register. It must have an entry window in Excellent Books. "
        "Without one, saving restarts Excellent Books for all users.",
        "{register} on Teie ettevõtte enda register. Sellel peab Excellent Booksis olema sisestusaken. "
        "Ilma selleta taaskäivitub Excellent Books salvestamisel kõigil kasutajatel."),
    "apply_note": _NOT_WRITTEN,
    "items_note": _ITEMS_NOT_WRITTEN,
    "hosted_apply_note": _NOT_WRITTEN,
    "hosted_items_note": _ITEMS_NOT_WRITTEN,
    "receipt_closed": (
        "Closed in Books: {codes}. These items are marked Closed on their item card and this "
        "receipt would still take stock in against them. Check that is intended before confirming.",
        "Booksis suletud artiklid: {codes}. Laosissetulek suurendab ka nende artiklite laoseisu. "
        "Kontrollige enne kinnitamist, kas see on õige.",
    ),
    "receipt_lookup_failed": (
        "This connector could not check Excellent Books for an earlier goods receipt with supplier "
        "invoice number {invoice} from this vendor. Check in Books that this delivery has not been "
        "received already.",
        "Ei õnnestunud kontrollida, kas selle tarnija arve numbriga {invoice} on Booksis juba "
        "laosissetulek. Kontrollige Booksis, kas see tarne on juba vastu võetud.",
    ),
    "receipt_seen": (
        "Excellent Books already has a goods receipt from this vendor with supplier invoice "
        "number {invoice}: {receipts}. Check this is not the same delivery before approving; "
        "approving takes the goods in again.",
        "Selle tarnija arve numbriga {invoice} on Booksis juba laosissetulekuid: {receipts}. "
        "Kontrollige enne kinnitamist, ega tegu ole sama tarnega. Kinnitamisel võetakse kaup uuesti lattu.",
    ),
    "receipt_confirm": (
        "Nothing has been written. " + _RECEIPT_STOCK,
        "Midagi pole veel salvestatud. Laosissetulek luuakse kinnitatuna ja laoseis suureneb kohe.",
    ),
    "item_duplicate_code": (
        "Another item already has this {field}: a goods receipt line with it would match both "
        "items and be refused.",
        "Sama välja „{field}“ väärtus on juba teisel artiklil. Selle väärtusega laosissetuleku "
        "rida ei saa vastu võtta, sest kood viitab mitmele artiklile.",
    ),
    "item_control": (
        "These fields contain unsupported characters: {fields}. Write the value on one line "
        "with plain spaces.",
        "Sobimatud märgid järgmistel väljadel: {fields}. Väärtuses on näiteks reavahetus, "
        "tabeldusmärk või nähtamatu märk. Kirjutage väärtus ühele reale ja kasutage tavalisi tühikuid.",
    ),
    "item_missing": ("An item needs both a code and a name.",
                     "Artiklil peab olema nii kood kui ka nimetus."),
    "item_too_long": ("{fields}. This item is not created.",
                      "{fields}. Artiklit ei looda."),
    "item_repeated": ("This code is listed more than once; only one of them is planned.",
                      "See kood kordub loendis. Arvesse võeti neist ainult üks."),
    "item_exists": ("An item with this code already exists.",
                    "Sellise koodiga artikkel on juba olemas."),
    "contact_duplicate_number": (
        "Contact {other} has the same {number_kind} as {code}. They may be the same company: "
        "check before approving, Excellent Books saves it anyway.",
        "Kontaktidel {other} ja {code} on sama {number_kind}. Tegu võib olla sama ettevõttega. "
        "Kontrollige enne kinnitamist. Books lubab kontakti ka sama numbriga salvestada.",
    ),
    "contact_exists": ("A contact with this code already exists.",
                       "Sellise koodiga kontakt on juba olemas."),
    "contacts_all_roles_present": (
        "Nothing to plan or write. All requested roles are already ticked.",
        "Midagi pole vaja salvestada. Soovitud rollid on juba märgitud.",
    ),
    "contacts_nothing_to_plan": (
        "Nothing to plan or write; see refused and already.",
        "Midagi pole vaja salvestada. Vaadake, millised muudatused jäeti välja ja millised olid juba tehtud.",
    ),
    "document_approval": (
        "This approves the document (OK). That does what approving it in Excellent Books does: "
        "an invoice is posted to the ledger, a delivery moves stock out, and an order changes "
        "the quantities on order. " + _CORRECT_IN_BOOKS,
        "Dokument kinnitatakse. Arve kohta tehakse raamatupidamiskanne, lähetus vähendab "
        "laoseisu ja tellimus muudab tellitud koguseid. " + _CORRECT_IN_BOOKS_ET,
    ),
    "invoice_approval": (
        "This approves the invoice (OK). Excellent Books posts it to the ledger. It cannot be "
        "undone through this connector: an approved invoice is reversed with a credit note, "
        "which can be planned here.",
        "Arve kinnitatakse ja Excellent Books teeb selle kohta raamatupidamiskande. Kinnitatud "
        "arvet saab tühistada kreeditarvega. Kreeditarve saab koostada ka siin.",
    ),
    "expense_approval": (
        "This approves the expense claim (OK). Excellent Books posts it to the ledger: "
        "the costs go to their expense accounts and the amount is owed to the employee. "
        + _CORRECT_IN_BOOKS,
        "Kuluaruanne kinnitatakse. Excellent Books teeb selle kohta raamatupidamiskande: "
        "kulud kantakse kulukontodele ja summa jääb kohustuseks töötaja ees. "
        + _CORRECT_IN_BOOKS_ET,
    ),
    "activity_done": (
        "This marks the activity done (OK). Books then refuses any change to it and it cannot be "
        "reopened through this connector: only a person in Excellent Books can correct it.",
        "Tegevus märgitakse tehtuks. Pärast seda ei saa tegevust siin muuta ega uuesti avada. "
        + _CORRECT_IN_BOOKS_ET,
    ),
    "payment_approval": (
        "This confirms an incoming payment: the customer invoice's open amount goes down by the "
        "amount paid at once (a prepayment is kept as the customer's credit). " + _CORRECT_IN_BOOKS,
        "Laekumine kinnitatakse. Arve tasumata summa väheneb kohe laekunud summa võrra. "
        "Kui laekumine on ettemaks, jääb see kliendile ettemaksuks. " + _CORRECT_IN_BOOKS_ET,
    ),
    "payment_end": (_CORRECT_IN_BOOKS, _CORRECT_IN_BOOKS_ET),
    "bank_fee_invoice": ("Bank fee {fee} on invoice {invoice}" + _FEE_PERSON,
                         "Arve {invoice} laekumise pangatasu on {fee}" + _FEE_ET),
    "bank_fee_line": ("Bank fee {fee} on this line" + _FEE_PERSON, "Pangatasu sellel real on {fee}" + _FEE_ET),
    "payment_already_paid": (
        "Invoice {invoice} has nothing left to pay in Excellent Books: it is paid already, or it "
        "is not an approved invoice. A paid invoice still takes this payment, which leaves the "
        "customer {excess} in credit: check that it was not entered twice.",
        "Arvel {invoice} pole Excellent Booksis tasumata summat. Arve on juba tasutud või "
        "kinnitamata. Tasutud arvele saab siiski laekumise lisada ja siis jääb kliendile "
        "{excess} ettemaksuks. Kontrollige, kas laekumine on juba sisestatud.",
    ),
    "payment_overpaid": (
        "Invoice {invoice} has {open} left to pay; this payment is {payment}, which is {excess} "
        "more. Books accepts it and leaves the customer {excess} in credit.",
        "Arvel {invoice} on tasumata {open}. Laekumine on {payment} ehk {excess} võrra suurem. "
        "Books võtab laekumise vastu ja kliendile jääb {excess} ettemaksuks.",
    ),
    "expense_vat_missing": (
        "Line {line} has no VAT code. Excellent Books picks one itself, which may differ "
        "from the receipt's rate. Use the VAT code from the receipt.",
        "Real {line} pole käibemaksukoodi. Excellent Books valib selle ise. See määr võib "
        "erineda tšekil olevast. Kasutage tšekil märgitud määra koodi.",
    ),
    "expense_account_missing": (
        "Line {line} has no expense account. Enter an expense account for this line. "
        "Excellent Books may refuse to save it without one.",
        "Real {line} puudub kulukonto. Sisestage sellele reale kulukonto. "
        "Excellent Books võib muidu salvestamisest keelduda.",
    ),
    "credit_missing_invoice": (
        "This preview could not compare the credit note: the invoice being credited is not given.",
        "Kreeditarvet ei saanud võrrelda, sest väli „Krediteeritav arve“ on täitmata.",
    ),
    "credit_unavailable": (_CREDIT_UNAVAILABLE, _CREDIT_UNAVAILABLE_ET),
    "credit_currency_mismatch": (_CREDIT_UNAVAILABLE + " The currencies differ.",
                                 _CREDIT_UNAVAILABLE_ET + " Arved on eri valuutades."),
    "credit_history": (_CREDIT_OPEN + " Earlier credit notes are {history}.",
                       _CREDIT_OPEN_ET + " Varasemad kreeditarved: {history}."),
    "credit_history_empty": (_CREDIT_OPEN + " There are no earlier credit notes.",
                             _CREDIT_OPEN_ET + " Varasemaid kreeditarveid pole."),
    "credit_history_limited": (
        _CREDIT_OPEN + " Earlier credit notes include {history}. " + _CREDIT_UNAVAILABLE + _CREDIT_LIMIT,
        _CREDIT_OPEN_ET + " Varasemate kreeditarvete hulgas on {history}. "
        + _CREDIT_UNAVAILABLE_ET + _CREDIT_LIMIT_ET,
    ),
    "credit_history_limited_empty": (_CREDIT_OPEN + " " + _CREDIT_UNAVAILABLE + _CREDIT_LIMIT,
                                     _CREDIT_OPEN_ET + " " + _CREDIT_UNAVAILABLE_ET + _CREDIT_LIMIT_ET),
    "credit_quantity": (
        "Item {item} has a credit quantity {quantity} above the {remaining} remaining on invoice {invoice}.",
        "Artikli {item} kogus kreeditarvel on {quantity}. Arvel {invoice} saab veel krediteerida "
        "ainult {remaining}.",
    ),
    "credit_price": (
        "Item {item} has a credit price {price} above {highest}, its highest price on invoice {invoice}.",
        "Artikli {item} hind {price} kreeditarvel ületab selle artikli kõrgeima hinna {highest} arvel {invoice}.",
    ),
    "credit_total": (
        "Credit total {total} before VAT and discounts exceeds the {open} open on invoice {invoice}.",
        "Kreeditarve summa {total} enne käibemaksu ja allahindlusi ületab arve {invoice} tasumata summa {open}.",
    ),
    "price_list_mismatch": ("Customer {customer} uses price list {own_list}" + _PRICE_MISMATCH,
                            "Klient {customer} kasutab hinnakirja {own_list}" + _PRICE_MISMATCH_ET),
    "price_list_missing": ("Customer {customer} uses no price list" + _PRICE_MISMATCH,
                           "Kliendil {customer} pole hinnakirja" + _PRICE_MISMATCH_ET),
    "price_list_edit": (
        _LIST_PRICE_EDIT + ".",
        "See on artikli hind hinnakirjas {list}. Kui kliendil on oma hind, jääb see kehtima.",
    ),
    "quotation_date_omitted": (
        "Left blank: set it in Excellent Books (a date set through the connector would block "
        "later changes of this quotation)",
        "Kuupäev jäetakse tühjaks. Määrake see Excellent Booksis. Kui kuupäev määrata siin, saab "
        "pakkumist hiljem muuta ainult Excellent Booksis.",
    ),
    "quotation_date_blank": ("Leave blank", "Jäetakse tühjaks"),
    "quotation_date_retry": (
        "{date} (if Books refuses this date, it is tried once more in another date form, then "
        "saved blank)" + _DATE_END,
        "{date}. Kui Books kuupäeva ei aktsepteeri, proovitakse seda teises vormingus. Kui ka see "
        "ei õnnestu, salvestatakse pakkumine ilma selle kuupäevata." + _DATE_END_ET,
    ),
    "quotation_date_no_retry": (
        "{date} (if Books refuses this date, the quotation is saved with this date blank)" + _DATE_END,
        "{date}. Kui Books kuupäeva ei aktsepteeri, salvestatakse pakkumine ilma selle kuupäevata."
        + _DATE_END_ET,
    ),
}

_APPROVAL_DIRECTION = (" Say this to the person in plain words and apply only if they confirm "
                       "the approval itself.")
_PAYMENT_DIRECTION = (" Say this to the person in plain words and apply only if they confirm "
                      "this payment step itself.")
_TOOL_TEMPLATES = {
    "bank_fee_invoice": "Bank fee {fee} on invoice {invoice}" + _FEE,
    "bank_fee_line": "Bank fee {fee} on this line" + _FEE,
    "credit_missing_invoice": "This preview could not compare the credit note without an invoice number in CredInv.",
    "item_duplicate_code": "another item already carries this {field}, so a receipt line giving it will match both "
                           "and be refused as ambiguous",
    "item_missing": "an item needs both a code and a name",
    "item_too_long": "{fields}. Shorten it and plan again.",
    "item_repeated": "this code is listed twice in this batch; only the first is planned",
    "item_exists": "an item with this code already exists",
    "contact_exists": "a contact with this code already exists",
    "receipt_confirm": "Nothing has been written. The person must approve these exact lines "
                       "before apply_approved can execute this plan. " + _RECEIPT_STOCK,
    "item_control": "{fields} holds a line break, tab, invisible character, special space or other "
                    "control character. The approval page cannot show it apart from a space or "
                    "from nothing, so it is not written. Write the value on one line with plain "
                    "spaces. Nothing was planned.",
    "apply_note": "Nothing is written yet. Show this preview to the person and call apply_approved "
                  "with the plan_id to open the approval page.",
    "items_note": "Nothing has been written. The person approves these item cards in the approval "
                  "window; only then are they created. The group decides the cost account.",
    "hosted_apply_note": "Nothing is written yet. Show this preview to the person and give them its "
                         "approve_url: they sign in if asked and press Approve on that page. Then call "
                         "apply_approved with the plan_id.",
    "hosted_items_note": "Nothing has been written. Give the person approve_url to review and approve "
                         "these item cards before they are created. The group decides the cost account.",
    "document_approval": _MESSAGES["document_approval"][0] + _APPROVAL_DIRECTION,
    "invoice_approval": _MESSAGES["invoice_approval"][0] + _APPROVAL_DIRECTION,
    "expense_approval": _MESSAGES["expense_approval"][0] + _APPROVAL_DIRECTION,
    "activity_done": _MESSAGES["activity_done"][0] + _APPROVAL_DIRECTION,
    "payment_approval": _MESSAGES["payment_approval"][0] + _PAYMENT_DIRECTION,
    "payment_end": _CORRECT_IN_BOOKS + _PAYMENT_DIRECTION,
    "expense_vat_missing": "Line {line} has no VATCode: Excellent Books then picks a VAT code "
                           "itself, which may not be the receipt's rate. "
                           "Give VATCode from the receipt.",
    # Kaupo 2026-12-08: the AI asks, never picks (1.0.40 blind test: its own 5980 got Books 1084 after the yes).
    "expense_account_missing": "Line {line} has no expense account (AccNumber). Ask the person which "
                               "expense account to use, wait for their answer and plan again with it; never "
                               "choose one yourself. Excellent Books may refuse an account that is not allowed "
                               "here.",
    "price_list_edit": _LIST_PRICE_EDIT + "; one customer's own price is a "
                       "separate record, changed with record_id '{record_id}/<customer>'.",
}

_QUOTATION_NOTES = frozenset({"quotation_date_omitted", "quotation_date_blank",
                              "quotation_date_retry", "quotation_date_no_retry"})


def message(key, **args):
    return {"msg": key, "args": args}


def _is_message(value):
    return (isinstance(value, dict) and value.keys() == {"msg", "args"}
            and isinstance(value["msg"], str) and value["msg"] in _MESSAGES
            and isinstance(value["args"], dict))


def _credit_history(entries, estonian):
    parts = []
    for entry in entries:
        if estonian:
            status = "kinnitatud" if entry["approved"] else "mustand"
            total_label = "kokku"
        else:
            status = "approved" if entry["approved"] else "draft"
            total_label = "total"
        total = f", {total_label} {_money(entry['total'])}" if "total" in entry else ""
        parts.append(f"{entry['number']} ({status}{total})")
    return ", ".join(parts)


def _item_lengths(entries, estonian):
    if estonian:
        return ". ".join(f"{label('INVc', entry['field'], 'et')}: {entry['length']} märki "
                         f"(lubatud kuni {entry['limit']})" for entry in entries)
    return "; ".join(f"{entry['key']} ({entry['field']}) is {entry['length']} characters; "
                     f"an item's {entry['field']} in Excellent Books holds {entry['limit']}"
                     for entry in entries)


def _render(value, language, *, tool=False):
    if not _is_message(value):
        return value
    key, args = value["msg"], value["args"]
    en, *translations = _MESSAGES[key]
    tool_template = _TOOL_TEMPLATES.get(key) if tool else None
    et = tool_template is None and language == "et" and bool(translations and translations[0])
    template = tool_template or (translations[0] if et else en)
    if key in ("credit_history", "credit_history_limited"):
        args = dict(args, history=_credit_history(args["history"], et))
    elif key in ("bank_fee_invoice", "bank_fee_line"):
        args = dict(args, fee=_money(args["fee"]))
    elif key == "credit_price":
        args = dict(args, price=_money(args["price"]), highest=_money(args["highest"]))
    elif key == "receipt_closed":
        args = dict(args, codes=", ".join(args["codes"]))
    elif key == "receipt_seen":
        args = dict(args, receipts=", ".join(f"{r['document']} ({r['date']})" for r in args["receipts"]))
    elif key == "item_duplicate_code":
        field = args["field"]
        args = dict(args, field=label("INVc", field, "et") if et else field.replace("_", " "))
    elif key == "item_control":
        args = dict(args, fields=", ".join(label("INVc", f, "et") if et else f for f in args["fields"]))
    elif key == "item_too_long":
        args = dict(args, fields=_item_lengths(args["fields"], et))
    elif key == "contact_duplicate_number":
        field = args["number_kind"]
        number = label("CUVc", field, "et").lower() if et else {
            "VATNr": "VAT number", "RegNr1": "registration number",
        }[field]
        args = dict(args, number_kind=number)
    return template.format_map(args)


def render(message, language):
    """Render a message from a planner-owned position for the person."""
    return _render(message, language)


def english_message(message):
    """Keep the existing English tool wording, including any instructions to the AI."""
    return _render(message, "en", tool=True)


def _warning(value, format_message):
    if isinstance(value, dict) and "why" in value:
        return dict(value, why=format_message(value["why"]))
    return format_message(value)


def _project(preview, format_message, *, tool=False):
    result = dict(preview)
    register = result.get("register")
    if (isinstance(register, str) and register.casefold() == "expvc"
            and result.get("warning") == message("document_approval")):
        # Keep the original warning key in the stored preview, which the approval digest binds.
        result["warning"] = message("expense_approval")
    elif (isinstance(register, str) and register.casefold() == "ivvc"
            and result.get("warning") == message("document_approval")
            and _number_key(_invoice_type(result)) != "3"):
        # An approved sales invoice is reversed by a credit note, which this connector plans
        # (Kaupo's test 2026-12-07); a credit note itself keeps the document warning.
        result["warning"] = message("invoice_approval")
    for key in ("warning", "warnings"):
        if key in result:
            value = result[key]
            if isinstance(value, list):
                rendered = [_warning(entry, format_message) for entry in value]
                result[key] = (" ".join(rendered) if tool and key == "warning"
                               and result.get("status") == "ready_to_post" else rendered)
            else:
                result[key] = _warning(value, format_message)
    if isinstance(result.get("refused"), list):
        result["refused"] = [_warning(entry, format_message) for entry in result["refused"]]
    for key in ("note", "confirm"):
        if key in result:
            result[key] = format_message(result[key])
    fields = result.get("fields")
    if result.get("register") == "QTVc" and result.get("action") == "create" and isinstance(fields, list):
        rendered = []
        for field in fields:
            note = field.get("note") if isinstance(field, dict) else None
            if (isinstance(field, dict) and field.get("field") == "ValidUntilDate"
                    and _is_message(note) and note["msg"] in _QUOTATION_NOTES):
                field = dict(field)
                field.pop("note")
                destination = "set_by" if tool and note["msg"] == "quotation_date_blank" else "value"
                field[destination] = format_message(note)
            rendered.append(field)
        result["fields"] = rendered
    if tool:
        register = register or ("PUVc" if result.get("status") == "ready_to_post" else "")
        return _preview_amounts(result, register.casefold())
    return result


def english(preview):
    """Build the tool result without changing the preview stored for approval."""
    return _project(preview, english_message, tool=True)


def tool_preview(preview, language):
    """Render the chat preview in the existing tool result shape."""
    if language != "et":
        return english(preview)
    result = _project(preview, lambda value: _render(value, language, tool=True), tool=True)
    if "plan_id" in result and "note" in result:
        # Keep the operational directions for the AI, including hosted's note replacement.
        result["note"] = english_message(preview["note"])
    return result


def project(preview, language):
    """Render only the planner's display positions, leaving customer data alone."""
    return _project(preview, lambda value: render(value, language))
