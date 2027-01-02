"""Field labels and planner messages for approval previews."""

import re
from decimal import Decimal

from . import page_texts
from .comparison_texts import decimal_sign, document_name, say
from .page_texts import translated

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
    "exvatprice": ("Price on the price list", "Hind hinnakirjas"),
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
    "inclvat": ("Prices include VAT", "Hinnad sisaldavad käibemaksu"),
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
    "arcurncycode": ("Currency", "Valuuta"),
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
    "contact_name": ("Contact name", "Kontakti nimi"),
    "item_name": ("Item name", "Artikli nimetus"),
    "rows_total": ("Rows in total (quantity x price)", "Ridade summa (kogus x hind)"),
    "expected_price": ("Price Books takes", "Hind Booksist"),
    "expected_total": ("Expected total without VAT", "Eeldatav summa ilma käibemaksuta"),
    "register": ("Register", "Register"),
    "action": ("Action", "Tegevus"),
    "operation": ("Operation", "Toiming"),
    "record_id": ("Record ID", "Kirje tunnus"),
    "field": ("Field", "Väli"),
    "value": ("Value", "Väärtus"),
    "why": ("Reason", "Põhjus"),
    "refused": ("Refused", "Excellent Books lükkas tagasi"),
}

_OVERRIDES = {
    ("orvc", "quotenr"): ("Quotation number", "Pakkumise number"),
    ("ivvc", "qtnr"): ("Quotation number", "Pakkumise number"),
    ("ivvc", "clientcontact"): ("Contact person", "Kontaktisik"),
    ("shvc", "ship"): ("Quantity delivered", "Lähetatud kogus"),
    ("opvc", "item_name"): ("Supplier and invoice", "Tarnija ja arve"),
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
    ("ivvc", "sum1"): ("Total excluding VAT", "Kokku käibemaksuta"),
    ("ivvc", "sum3"): ("VAT", "Käibemaks"),
    ("invc", "uprice1"): ("Sales price", "Müügihind"),
    ("arvc", "invoicenr"): ("Invoice number", "Arve number"),
    ("arvc", "rval"): ("Outstanding", "Tasumata summa"),
    ("arvc", "bookrval"): ("Outstanding in base currency", "Tasumata summa baasvaluutas"),
    ("apvc", "sernr"): ("Document number", "Dokumendi number"),
    ("apvc", "invoicenr"): ("Supplier invoice number", "Tarnija arve number"),
    ("apvc", "rval"): ("Outstanding", "Tasumata summa"),
    ("apvc", "bookrval"): ("Outstanding in base currency", "Tasumata summa baasvaluutas"),
    ("opvc", "orderedflag"): ("Ordered", "Tellitud"),
    ("opvc", "paydate"): ("Payment date", "Tasumise kuupäev"),
    ("opvc", "recval"): ("Amount to pay", "Tasutav summa"),
    ("opvc", "visernr"): ("Purchase invoice number in Books", "Ostuarve number Booksis"),
    ("orvc", "sernr"): ("Order number", "Tellimuse number"),
    ("pldefvc", "code"): ("Price list code", "Hinnakirja kood"),
    ("plvc", "custcode"): ("Customer this price applies to", "Klient, kellele hind kehtib"),
    ("puvc", "transdate"): ("Goods receipt date", "Laosissetuleku kuupäev"),
    ("retvc", "ordnr"): ("Order number", "Tellimuse number"),
    ("retvc", "transdate"): ("Return date", "Tagastuse kuupäev"),
    ("retvc", "shnr"): ("Delivery number", "Lähetuse number"),
    ("retvc", "ordrow"): ("Order row (from 0)", "Tellimuse rida (alates 0)"),
    ("retvc", "shrow"): ("Delivery row (from 0)", "Lähetuse rida (alates 0)"),
    ("puvc", "ordrow"): ("Order row (from 0)", "Tellimuse rida (alates 0)"),
    ("puvc", "ordered"): ("Ordered", "Tellitud"),
    ("puvc", "received"): ("Already received", "Varem saadud"),
    ("puvc", "receiving_now"): ("Receiving now", "Saabub nüüd"),
    ("puvc", "left_after"): ("Left after this receipt", "Jääb saada"),
    ("puvc", "order_price"): ("Order unit price", "Ühikuhind tellimusel"),
    ("puvc", "order_discount"): ("Order discount", "Tellimuse allahindlus"),
    ("puvc", "order_sum"): ("Order row total used for unit price", "Ühikuhinna aluseks olev tellimuserea summa"),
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
    ("trvc", "frrate"): ("Exchange rate: currency", "Kurss: valuuta"),
    ("trvc", "torateb1"): ("Exchange rate: base currency", "Kurss: baasvaluuta"),
    ("trvc", "intyc"): ("Subsystem", "Alamsüsteem"),
    ("vivc", "invoicenr"): ("Supplier’s invoice number", "Tarnija arve number"),
    ("vivc", "payval"): _COMMON["sum4"],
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
        "purchase_order": "ponr", "order_row": "ordrow", "currency": "curncycode",
    },
    "vivc": {"item": "artcode", "qty": "quant"},
}

_CHECKBOXES = frozenset({"okflag", "doneflag", "orderedflag", "terminated", "inclvat"})
# CUType and VEType are the Customer and Supplier ticks only on a contact card; elsewhere they hold
# other values and stay as they are.
_REGISTER_CHECKBOXES = frozenset({("cuvc", "cutype"), ("cuvc", "vetype"), ("puvc", "closed_in_books"),
                                  # Closed is a tick on contacts and orders, a number elsewhere
                                  # (field listing 8.5.56.1369); every Invalid is a number.
                                  ("cuvc", "closed"), ("orvc", "closed")})

_RECORD_TYPES = {
    "ivvc": ("Sales invoice", "Müügiarve"),
    "ipvc": ("Incoming payment", "Laekumine"),
    "expvc": ("Expense claim", "Kulutus"),
    "actvc": ("Activity", "Tegevus"),
    "plvc": ("Price", "Hind"),
    "pldefvc": ("Price list", "Hinnakiri"),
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
    "retvc": ("Customer return", "Tagastatud kaubad"),
}
_BOOKS_VALUES = {("ivvc", "invtype"): {"3": ("Credit note", "Kreeditarve")}}
EXCEL_INVOICE_TYPES = {"1": ("Invoice", "Arve"), "2": ("Cash note", "Sularahaarve"),
                       **_BOOKS_VALUES[("ivvc", "invtype")]}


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
    if key in ("ivvc", "vivc"):           # Books keeps the total of a credit note positive: the name is the only sign of it
        code = _number_key(_invoice_type(preview))
        if names := _BOOKS_VALUES[("ivvc", "invtype")].get(code):
            return translated(language, "books.ivvc.invtype." + code, names)
    names = _RECORD_TYPES.get(key)
    return translated(language, "record." + key, names) if names else register or ""


def is_credit_note(preview):
    return _number_key(_invoice_type(preview)) == "3"


_INVOICE_FIELDS = ("InvDate", "Sum4", "CurncyCode", "CredInv", "CustCode", "Addr0")          # the name last: Books' own text
_INVOICE_ROW_FIELDS = ("ArtCode", "Spec", "Quant", "Price", "vRebate", "Sum")
_BILL_FIELDS = ("InvDate", "DueDate", "PayVal", "VATVal", "CurncyCode", "CredInv", "InvoiceNr", "VECode", "VEName")
_BILL_ROW_FIELDS = ("AccNumber", "Objects", "Item", "qty", "Sum", "Comment")
_RECEIPT_FIELDS = ("TransDate", "PONr", "Location", "total", "CurncyCode", "VECode", "VEName")
_RECEIPT_ROW_FIELDS = ("ArtCode", "Spec", "Quant", "UPrice", "Location", "PONr")


def invoice_digest(document, register):
    """What a person confirms on one of several invoices or goods receipts: customer or supplier, dates, total and rows."""
    def some(fields, names):
        return {name: fields[name] for name in names if str(fields.get(name) or "").strip()}
    if register == "PUVc":                # the total in the currency of the prices: Books keeps the sum of a row in the base currency
        head = document["header"]
        order = head.get("PONr") if head.get("PONr") != "0" else ""
        rows = {number: dict(row, Location=place if (place := row.get("Location")) != head.get("Location") else "",
                             PONr=po if (po := row.get("PONr")) not in (order, "0") else "")
                for number, row in document["lines"].items()}
        return {"header": some(dict(head, PONr=order, total=head.get("TotUPrice")), _RECEIPT_FIELDS),
                "lines": {number: shown for number, row in rows.items() if (shown := some(row, _RECEIPT_ROW_FIELDS))}}
    header, names, row_names = document["header"], _INVOICE_FIELDS, _INVOICE_ROW_FIELDS
    if register == "VIVc":                # without the supplier's own VAT total Books posts the one it calculated
        header = dict(header, VATVal=header.get("VATVal") or header.get("CalcVATVal"))
        names, row_names = _BILL_FIELDS, _BILL_ROW_FIELDS
    posted = ("TransDate",) if header.get("TransDate") != header.get("InvDate") else ()         # the ledger has another date
    return {"header": some(header, (names[0], *posted, *names[1:])),
            # A row with none of these only links the credited invoice, which is above.
            "lines": {number: shown for number, row in document["lines"].items() if (shown := some(row, row_names))}}


def label(register, field, language):
    register = register.casefold() if isinstance(register, str) else ""
    key = _lookup_field(register, field)
    if captions := _OVERRIDES.get((register, key)):
        return translated(language, f"field.{register}.{key}", captions)
    if captions := _COMMON.get(key):
        return translated(language, "field." + key, captions)
    return field


GROUP_HEADINGS = {"key": ("Group", "Rühm"), "name": ("Name", "Nimi"), "count": ("Count", "Arv"),
                   "records": ("Records", "Kirjeid"), "currency": ("Currency", "Valuuta")}
BALANCE_HEADINGS = {"account": ("Account", "Konto"), "payment_modes": ("Payment modes", "Makseviisid"),
                     "names": ("Names", "Nimed"), "balance": ("Balance", "Saldo")}


_EXCEL_INFO = {
    "Register": ("Register", "Register"),
    "Report": ("Report", "Aruanne"),
    "Company": ("Company", "Ettevõte"),
    "Time": ("Time", "Aeg"),
    "Rows": ("Rows", "Ridu"),
    "Period": ("Period", "Periood"),
    "Spec": ("Report filter", "Aruande filter"),
    "Sort": ("Sorted by", "Järjestus"),
    "Range": ("Range", "Vahemik"),
    "Match": ("Exact match", "Täpne vaste"),
    "Where": ("Filter", "Filter"),
    "Group by": ("Grouped by", "Rühmitus"),
    "Total": ("Total", "Kokku"),
    "Currency split": ("By currency", "Valuutade kaupa"),
    "base_currency": ("Base currency", "Baasvaluuta"),
    "other_currencies": ("Other currencies", "Muud valuutad"),
    "totals": ("Totals", "Kokku"),
    "totals_in_base_currency": ("Totals in base currency", "Kokku baasvaluutas"),
    "serials": ("Document numbers", "Dokumentide numbrid"),
    "invoices": ("Invoices", "Arveid"),
    "orders": ("Sales orders", "Müügitellimusi"),
    "service orders": ("Service orders", "Teenindustellimusi"),
    "rows": ("Rows", "Ridu"),
    "(blank)": ("(blank)", "(tühi)"),
    "Full report footer": ("Full report footer", "Aruande lõpuread"),
    "Note": ("Note", "Märkus"),
    "Notice": ("Notice", "Teade"),
}


def excel_label(key, language):
    """Translate the connector label, leaving any Books heading beside it intact."""
    category, sep, field = key.partition(" · ")
    words = _EXCEL_INFO.get(category)
    return translated(language, "excel." + category, words) + sep + field if words else key


EXCEL_GDPR = ("If you share personal data with AI, you are responsible for complying with the GDPR.",
              "Kui saadate isikuandmeid tehisintellektile, vastutate andmekaitsenõuete (GDPR) täitmise eest.")


def report_note(text, language):
    """Keep unfamiliar report warnings and all data in a join filter intact."""
    if text == page_texts.EXTRA["note.language"][0]:
        return translated(language, "note.language")
    if language not in page_texts.TRANSLATIONS or not isinstance(text, str):
        return text
    for key, en in page_texts.REPORT_NOTES.items():
        if text == en:
            return translated(language, key)
    if not text.startswith("restricted to the "):
        return text
    limit = page_texts.REPORT_NOTES["note.join_limit"]
    suffix = re.search(re.escape(limit).replace(re.escape("{limit}"), r"(\d+)") + "$", text)
    main = text[:suffix.start()] if suffix else text
    match = re.fullmatch(r"restricted to the (\d+) (\w+) records where (\w+) = (.*); (\d+) of (\d+) rows matched\.",
                         main, re.DOTALL)
    if not match:
        return text
    fields = ("count", "register", "field", "value", "kept", "total")
    shown = translated(language, "note.join").format(**dict(zip(fields, match.groups())))
    if suffix:
        shown += translated(language, "note.join_limit").format(limit=suffix[1])
    return shown


def file_note(key, args, language):
    if key.startswith("file.lines_"):
        fields = args["fields"]
        names = ", ".join(fields)
        if language == "en" and len(fields) > 1:
            names = ", ".join(fields[:-1]) + " and " + fields[-1]
        args = dict(args, fields=names)
    elif key.startswith("file.due_"):
        credit = translated(language, "file.credit").format(**args) if args["negative"] else ""
        args = dict(args, credit=credit)
    return translated(language, key).format(**args)


def _file_notes(result, language):
    templates = result.get("file_note_templates", ())
    for index, pair in enumerate(result.get("file_notes", ())):
        if language in page_texts.TRANSLATIONS and index < len(templates):
            key, args = templates[index]
            if page_texts.TRANSLATIONS[language].get(key):
                yield file_note(key, args, language)
                continue
        yield pair[1] if language == "et" else pair[0]


def excel_notes(result, language, columns=()):
    """Describe the selection and totals in the workbook, using the counts from the read."""
    def note(key, **args):
        return translated(language, "note." + key).format(**args)

    if accounts := result.get("accounts"):
        yield note("balances", date=result["date"])
        if unknown := [a["account"] for a in accounts if a["balance"] is None]:
            yield note("unknown", names=", ".join(unknown))
    rule = result.get("count_rule")
    if rule:
        if rule["invoice_types"]:
            yield note("confirmed_invoices" if rule["confirmed"] else "invoices")
        elif rule["confirmed"] and result["register"] == "OPVc":
            yield note("payments")
        elif rule["confirmed"]:
            yield note("confirmed")
        if rule["credit_notes"]:
            yield note("credit")
        for reason, n in rule["left_out"].items():
            yield note(reason + (".one" if n == 1 else ".many"), n=n)
        if not rule["left_out"]:
            yield note("none")
    yield from _file_notes(result, language)
    if result.get("base_currency_only"):
        yield note("base")
    split = result.get("currency_split") or {}
    for noun, other in split.get("other_currencies", {}).items():
        if isinstance(other, int) and noun in split.get("base_currency", {}):
            total = other + split["base_currency"][noun]
            key = "currency.one" if other == 1 else "currency.many"
            name = excel_label(noun, language) if language == "et" or (
                "note." + key in page_texts.TRANSLATIONS.get(language, {})) else noun
            yield note(key, noun=name, total=total, other=other)
    if missing := result.get("missing_defaults"):
        yield note("defaults") + " · " + ", ".join(missing)
    if details := result.get("block_details_left_out"):
        yield note("details", details=details)
    # The ledger parser appends at most one unlabelled comment after the balance.
    # Use the original order even when the file contains only selected columns.
    balance = None
    if result.get("layout") == "ledger" and (header := result.get("header")):
        balance = header[-1]
        if len(header) > 1 and re.fullmatch(r"c\d+", balance) and not any(
                isinstance(row.get(balance), (int, float)) for row in result.get("rows", ())):
            balance = header[-2]
    if balance and balance in columns:
        yield note("ledger")
    if result.get("block_footers"):
        yield note("subtotals")


def labels(register, fields, language, *, new_claim=False):
    """Keep the original fields and their order, qualifying only colliding captions."""
    def field_label(field):
        if new_claim and field == "VATSum":
            return label(register, "VATVal", language)
        if new_claim and field == "WayList":
            return translated(language, "claim.way_list")
        return label(register, field, language)

    pairs = [(field, field_label(field)) for field in fields]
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
    if not person and language in page_texts.TRANSLATIONS:
        language = "en"
    result = dict(outcome)
    facts = result.pop("refusal_facts", {})
    if person and facts:
        reasons = result["erp_explanations"] = dict(result["erp_explanations"])
        for code, fact in facts.items():
            reasons[code] = reasons[code].removesuffix(english_message(fact)) + render(fact, language)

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
    for key in ("created", "updated", "not_as_planned", "refused", "unverified", "not_found_after_create", "outcome"):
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
                place = translated(language, "preview.line") + number
                captions.append(f"{place} {field_name(field)}" if field else place)
            else:
                captions.append(field_name(name))
        result["changed_after_write"] = captions
        if isinstance(note := result.get("note"), str):
            result["note"] = note.replace(", ".join(names), ", ".join(captions))
    return result


_SUMMARY_BUCKETS = {
    "created": "saved", "updated": "saved", "roles_added": "saved", "not_as_planned": "partial",
    "changed_after_preview": "changed", "refused": "unsaved",
    "not_found_after_create": "unsaved", "not_attempted": "unsaved",
    "flags_not_set": "partial", "unverified": "uncertain", "already": "already",
}


def outcome_summary(outcome, register, language, *, record_id=None):
    """Describe the verified outcome and identify records without exposing result internals."""
    outcome = outcome.get("outcome", outcome)
    summary = _record_summary(outcome, register, language, record_id)
    if why := _conversion_reason(outcome, language):
        summary += "\n" + why
    if not outcome.get("attachments"):
        return summary
    labels = [(key, translated(language, "preview." + key))
              for key in ("saved", "already_attached", "unverified", "not_attempted")]
    buckets = [f["outcome"] for f in outcome["attachments"]]
    if outcome.get("register") == "ExpVc" and outcome.get("status") == "created" and {"not_attempted", "unverified"} & set(buckets):
        summary += "\n" + translated(language, "link.claim_saved")
    parts = [f"{label} {buckets.count(key)}" for key, label in labels if key in buckets]
    title = translated(language, "preview.attachments")
    summary = f"{summary}\n{title} — {', '.join(parts)}.".strip()
    for retry in dict.fromkeys(f.get("retry_after") for f in outcome["attachments"]):
        if retry:
            summary += "\n" + render(message("attach_uncertain", time=retry), language)
    return summary


def quotation_nothing(contact, language):
    text = render(message("quotation_nothing"), language)
    if contact:
        text += " " + render(message("hold_from_quotation", contact=contact), language)
    return text


def _conversion_reason(outcome, language):
    """A warning, a refusal, or what is new on the source after a lost reply."""
    if outcome.get("from_record") and outcome.get("approval") in ("not_sent", "waiting", "rejected"):
        source, _, number = outcome["from_record"].partition(":")
        return f"{record_type(source, {}, language)} {number}. " + translated(language, "approval." + outcome["approval"])
    if found := outcome.get("conversion_found"):
        return render(message("conversion_found", numbers=", ".join(found)), language)
    if outcome.get("quotation_nothing"):
        return quotation_nothing(outcome.get("conversion_hold"), language)
    if outcome.get("warnings") and outcome.get("from_record", "").startswith("QTVc:"):
        from . import erp
        warning = outcome["warnings"][0]
        if warning == erp.WITHHELD:
            warning = render(message("quotation_warning"), language)
        return f"{page_texts.page_copy(language)['warning']}: {warning}"
    if contact := outcome.get("conversion_hold"):
        return render(message("conversion_hold", contact=contact), language)
    if outcome.get("conversion_nothing"):
        return render(message("credit_nothing" if outcome.get("credit_note") else "conversion_nothing"), language)
    return None


def record_place(number, planned):
    """"2/3": the place of a record in the preview. It is never read as the record's own number."""
    return f"{number}/{planned}"


def _records_summary(outcome, name, copy, language):
    """Several records of one plan: the saved ones by number, the others by their place in the preview."""
    from . import write_outcome

    lines, reasons = {}, []
    for bucket, key in _SUMMARY_BUCKETS.items():
        for row in outcome.get(bucket) or ():
            place, saved = record_place(row["record"], outcome["records_planned"]), bucket in ("created", "updated")
            said = copy[key]
            if bucket == "created":
                said = copy["unconfirmed"] if row.get("confirmed") is False else said
            elif bucket == "updated":
                said = copy["confirmed"] if row.get("confirmed") is True else said
            elif bucket == "refused" and row.get("proof") not in write_outcome.PROVEN:
                said = copy["uncertain"]
            if bucket == "not_as_planned" or saved and row.get("not_saved"):
                said = " ".join(dict.fromkeys((said, copy["partial"], copy["check"])))
            source, _, number = row.get("from_record", "").partition(":")
            known = (f"{record_type(source, {}, language)} {number}" if source else
                     row.get("contact") or (None if saved else row.get("record_id")))
            lines.setdefault(said, []).append(f"{row['record_id'] if saved else place}" + (f" ({known})" if known else ""))
            if why := _conversion_reason(row, language):
                reasons.append(f"{place}: {why}")
    return "\n".join([f"{name} {', '.join(numbers)}. {said}" for said, numbers in lines.items()] + reasons)


def _record_summary(outcome, register, language, record_id):
    from . import write_outcome

    if outcome.get("credit_note"):
        name = translated(language, "books.ivvc.invtype.3", _BOOKS_VALUES[("ivvc", "invtype")]["3"])
    else:
        name = record_type(outcome.get("register") or register, {}, language)
    copy = {key: translated(language, "summary." + key, pair) for key, pair in page_texts.WRITE_SUMMARY.items()}
    status = outcome.get("status")
    if status in ("awaiting_approval", "approved", "executing"):
        return copy[status]
    if outcome.get("records_planned"):
        if register in ("IVVc", "VIVc", "PUVc"):
            copy["changed"] = copy["confirmation_changed"]
        return _records_summary(outcome, name, copy, language)
    if isinstance(outcome.get("created"), list):
        sentences = []
        for bucket, key in _SUMMARY_BUCKETS.items():
            codes = ", ".join(str(row["code"]) for row in outcome.get(bucket, ()) if row.get("code"))
            if codes:
                sentences.append(f"{name} {codes}. {copy[key]}")
        return "\n".join(sentences) or copy["unsaved"]
    number = outcome.get("record_id") or outcome.get("document") or record_id
    target = " ".join(str(part) for part in (name, number) if part)
    if status == "refused" and outcome.get("refused_field") == "ClientContact":
        return f"{target}. {copy['unsaved']} " + translated(language, "invoice.right")
    if status == "refused" and "ClientContact" in (outcome.get("erp_explanations") or {}):
        return f"{target}. {copy['unsaved']}"      # Books' own reason stands next to it
    if status == "updated" and outcome.get("decision") in ("approve", "reject"):
        key = "approval.you_approved" if outcome["decision"] == "approve" else "approval.you_rejected"
        result = translated(language, key).format(document=target.lower())
        if names := outcome.get("waiting_for"):
            result += " " + translated(language, "approval.still_waits").format(people=", ".join(names))
        elif outcome["approval"] == "waiting":
            result += " " + translated(language, "approval.waiting")
        if (outcome.get("register") or register) != "QTVc":
            result += " " + translated(language, "approval.confirmed" if outcome["confirmed"] else "approval.unconfirmed")
        return result
    if outcome.get("approval") == "waiting" and not outcome.get("from_record"):
        return f"{target}. " + translated(language, "approval.waiting")
    if status == "updated" and outcome.get("approval") == "approved" and "confirmed" in outcome:
        result = translated(language, "approval.sent_approved")
        if (outcome.get("register") or register) != "QTVc":
            result += " " + translated(language, "approval.confirmed" if outcome["confirmed"] else "approval.unconfirmed")
        return result
    if status == "not_saved" and outcome.get("approvers"):
        return f"{target}. " + translated(language, "approval.choose") + " " + ", ".join(outcome["approvers"])
    if outcome.get("attachments_only") and status in ("updated", "already_attached", "not_attempted"):
        return target
    if (status in ("created", "updated", "written") or outcome.get("posted") is True
            or (status == "not_saved" and outcome.get("confirmed") is True)):
        message = copy["saved"]
        if outcome.get("confirmed") is True:
            message = copy["confirmed"]
        elif outcome.get("confirmed") is False:
            message = copy["unconfirmed"]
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


def checkbox(register, field):
    register = str(register or "").casefold()
    key = _lookup_field(register, field)
    return key in _CHECKBOXES or (register, key) in _REGISTER_CHECKBOXES


def value(register, field, value, language, *, connector=False):
    register = register.casefold() if isinstance(register, str) else ""
    key = _lookup_field(register, field)
    if connector and isinstance(value, str):
        owner = register if (register, field) in _CONNECTOR_VALUES else None
        known = _CONNECTOR_VALUES.get((owner, field), {})
        if names := known.get(value):
            return translated(language, f"value.{owner or '*'}.{field}.{value}", names)
    elif not connector and type(value) in (str, int, float):
        known = _BOOKS_VALUES.get((register, key), {})
        if known and (names := known.get(_number_key(value))):
            return translated(language, f"books.{register}.{key}.{_number_key(value)}", names)
    if isinstance(value, bool):
        checked = value
    else:
        if not checkbox(register, field):
            return _field_amount(register, field, value)
        if value is not None and (type(value) not in (int, str) or value not in (0, 1, "0", "1", "")):
            return value
        checked = value in (1, "1")
    return translated(language, "preview.yes" if checked else "preview.no")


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
_RECEIPT_STOCK = "The receipt is created already confirmed, so stock moves immediately."

# Each pair uses the same named placeholders. Planners supply the original display precision.
_SERIES_NAMES = {
    "IV": ("sales invoices", "Müügiarvete"), "IVCash": ("POS invoices", "Kassaarvete"),
    "IP": ("incoming payments", "Laekumiste"), "VI": ("purchase invoices", "Ostuarvete"),
    "OP": ("outgoing payments", "Tasumiste"), "TR": ("transactions", "Kannete"),
    "OR": ("sales orders", "Müügitellimuste"), "QT": ("quotations", "Pakkumiste"),
    "PO": ("purchase orders", "Ostutellimuste"), "PU": ("goods receipts", "Laosissetulekute"),
    "SH": ("deliveries", "Lähetuste"), "SD": ("write-offs", "Mahakandmiste"),
    "StockMov": ("stock movements", "Laoliikumiste"), "Ret": ("returned goods", "Tagastatud kaupade"),
    "RetPU": ("returns to suppliers", "Tarnijatele tagastuste"), "StockTake": ("stocktakings", "Inventuuride"),
    "Exp": ("expense claims", "Kulutuste"), "CO": ("contracts", "Lepingute"),
    "CLIn": ("cash in", "Kassa sissetulekute"), "CLOut": ("cash out", "Kassa väljaminekute"),
    "Prod": ("productions", "Tootmiste"), "SVO": ("service orders", "Teenindustellimuste"),
    "WO": ("work orders", "Töökäskude"), "PR": ("projects", "Projektide"),
}
_OUTSIDE = (
    ("year_after", "{day} is outside your fiscal years (the last one ends on {end}). ",
     "Kuupäeva {day} jaoks arvestusaastat ei ole (viimane lõpeb {end}). "),
    ("year_before", "{day} is outside your fiscal years (the first one starts on {start}). ",
     "Kuupäeva {day} jaoks arvestusaastat ei ole (esimene algab {start}). "),
    ("year_gap", "{day} is outside your fiscal years. ", "Kuupäeva {day} jaoks arvestusaastat ei ole. "),
)
_PLAN_LINES = {
    **{key: (en + "Books will refuse this until the year is added.",
             et + "Books ei luba seda enne arvestusaasta lisamist.") for key, en, et in _OUTSIDE},
    **{key + "_draft": (en + "Books saves the document but refuses to confirm it until the year is added.",
                        et + "Books salvestab dokumendi, kuid ei luba seda kinnitada enne arvestusaasta lisamist.")
       for key, en, et in _OUTSIDE},
    "invoice_send": (
        "If your company sends e-invoices automatically, Books also sends this invoice to the customer "
        "when you approve. That cannot be taken back.",
        "Kui teie ettevõte saadab e-arveid automaatselt, saadab Books arve kinnitamisel ka kliendile. "
        "Seda ei saa tagasi võtta."),
    "date_locked": ("Books is locked up to {day}. It may refuse this date.",
                    "Books on lukus kuni {day}. Books ei pruugi seda kuupäeva lubada."),
    "last_year": ("Your last fiscal year ends on {day}.", "Teie viimane arvestusaasta lõpeb {day}."),
    "series_end": ("The number series of {name} end on {day}: {ranges}.",
                   "{name} numbriseeriad lõpevad {day}: {ranges}."),
    "receipt_delivery": (
        "Confirming this receipt can change the quantities on 1 unconfirmed delivery, also for other items.",
        "Selle laosissetuleku kinnitamine võib muuta koguseid 1 kinnitamata lähetusel, ka teistel artiklitel."),
    "receipt_deliveries": (
        "Confirming this receipt can change the quantities on {count} unconfirmed deliveries, also for other items.",
        "Selle laosissetuleku kinnitamine võib muuta koguseid {count} kinnitamata lähetusel, ka teistel artiklitel."),
    "receipt_many": (
        "Confirming this receipt can change the quantities on more than 1,000 unconfirmed deliveries, also for other items.",
        "Selle laosissetuleku kinnitamine võib muuta koguseid enam kui 1000 kinnitamata lähetusel, ka teistel artiklitel."),
}
_RECEIPTS_PART = (" {receipts} of it is on receipts nobody confirmed.",
                  " Sellest {receipts} on laekumistel, mida keegi ei ole kinnitanud.")
_OVERDUE = {
    "debt_overdue_one": ("Customer {customer}: 1 invoice overdue, {amount}, due {day}.",
                         "Kliendil {customer} on üle tähtaja 1 arve, {amount}, tähtaeg oli {day}."),
    "debt_overdue": ("Customer {customer}: {count} invoices overdue, {amount}, the oldest due {day}.",
                     "Kliendil {customer} on üle tähtaja {count} arvet, {amount}, vanima tähtaeg oli {day}."),
}
_ON_HOLD = ("{contact} is on hold in Books. ", "Kontakt {contact} on Booksis ootel. ")
_HOLD_LINES = {
    "hold_order": ("Books saves the order, but makes no invoice from it until the hold is taken off.",
                   "Books salvestab tellimuse, kuid ei tee sellest arvet enne, kui märge „Ootel“ on eemaldatud."),
    "hold_quotation": ("Books saves the quotation, but makes no invoice from its order until the hold is taken off.",
                       "Books salvestab pakkumise, kuid ei tee selle tellimusest arvet enne, kui märge „Ootel“ on eemaldatud."),
    "hold_invoice": ("Books saves the invoice, but refuses to confirm it until the hold is taken off.",
                     "Books salvestab arve, kuid ei luba seda kinnitada enne, kui märge „Ootel“ on eemaldatud."),
    "hold_confirm": ("Books refuses to confirm the invoice until the hold is taken off.",
                     "Books ei luba arvet kinnitada enne, kui märge „Ootel“ on eemaldatud."),
    "hold_from_order": ("Books makes no invoice from an order until the hold is taken off, and gives no reason.",
                        "Books ei tee tellimusest arvet enne, kui märge „Ootel“ on eemaldatud, ega ütle põhjust."),
}
_LIMIT = ("Customer {customer}: credit limit {limit}, ", "Kliendi {customer} krediidilimiit on {limit}, ")
_CUSTOMER_LINES = {
    "debt_closed": ("Customer {customer} is closed in Books. Books refuses this document.",
                    "Klient {customer} on Booksis suletud. Books ei luba seda dokumenti salvestada."),
    "payer_for": ("{payer} pays for {customer}.", "Kliendi {customer} eest maksab {payer}."),
    "payer_direct": (
        "{payer} pays for {customer}, but this invoice stays on {customer}. Books does not move it to the payer.",
        "Kliendi {customer} eest maksab {payer}, aga see arve jääb kliendile {customer}. Books ei vii seda maksjale üle."),
    "payer_invoice": ("The invoice goes to {payer}, who pays for {customer}.",
                      "Arve saaja on {payer}, kes maksab kliendi {customer} eest."),
    **{key: (_ON_HOLD[0] + en, _ON_HOLD[1] + et) for key, (en, et) in _HOLD_LINES.items()},
    "hold_payer": ("{contact} pays for this customer and is on hold in Books. Check that before you confirm the invoice.",
                   "Selle kliendi eest maksab {contact}, kes on Booksis ootel. Kontrollige seda enne arve kinnitamist."),
    **_OVERDUE,
    **{key + "_receipts": tuple(a + b for a, b in zip(pair, _RECEIPTS_PART)) for key, pair in _OVERDUE.items()},
    "debt_credits": ("Unused credit notes of customer {customer}: {amount}.",
                     "Kliendi {customer} kasutamata kreeditarved: {amount}."),
    "debt_limit": (_LIMIT[0] + "balance {balance}.", _LIMIT[1] + "saldo {balance}."),
    "debt_limit_with": (_LIMIT[0] + "balance {balance}, with this document {after}.",
                        _LIMIT[1] + "saldo {balance}, koos selle dokumendiga {after}."),
    "debt_limit_order": (_LIMIT[0] + "balance {balance}, with the whole order {after}.",
                         _LIMIT[1] + "saldo {balance}, koos kogu tellimusega {after}."),
    "debt_limit_overdue": (_LIMIT[0] + "overdue balance {balance}.", _LIMIT[1] + "üle tähtaja saldo {balance}."),
    "debt_orders_in": ("The balance includes {amount} of orders not invoiced yet.",
                       "Saldos on ka arveldamata tellimused summas {amount}."),
    "debt_orders_out": ("The balance is without open orders.", "Saldos ei ole avatud tellimusi."),
    "debt_orders_part": ("Partly invoiced orders left out of the balance: {n}.",
                         "Osaliselt arveldatud tellimusi, mida saldos ei ole: {n}."),
    "debt_limit_card": ("This limit is from the contact card. Dated limits were not checked.",
                        "See limiit on kontaktikaardilt. Kuupäevaga limiidid jäid kontrollimata."),
    "debt_limit_refuse": ("Your company's setting makes Books refuse a document over the credit limit.",
                          "Teie ettevõtte seadistuse tõttu ei luba Books krediidilimiiti ületavat dokumenti salvestada."),
    "debt_limit_warn": ("Your company's setting makes Books warn about a document over the credit limit.",
                        "Teie ettevõtte seadistuse tõttu hoiatab Books krediidilimiiti ületava dokumendi eest."),
    "debt_limit_any": ("Your company's rule stops the credit when any invoice is overdue.",
                       "Teie ettevõtte reegli järgi peatab krediidi iga üle tähtaja arve."),
    "debt_note": ("Sales note on the card of {customer}: \"{note}\"",
                  "Kliendi {customer} kaardil on müügihoiatus: „{note}“"),
    "conversion_hold": (
        "Books made no invoice. {contact} is on hold, and Books makes no invoice from an order until the hold is taken off.",
        "Books ei koostanud arvet. Kontakt {contact} on ootel ja Books ei tee tellimusest arvet enne, "
        "kui märge „Ootel“ on eemaldatud."),
}
_MESSAGES = {
    **_PLAN_LINES,
    **_CUSTOMER_LINES,
    "quotation_warning": ("Open the invoice in Books to read the message.", "Teate lugemiseks avage arve Booksis."),
    "quotation_invoice": (
        "The invoice covers the whole quotation and stays unconfirmed.",
        "Arve hõlmab kogu pakkumist ja jääb kinnitamata."),
    "quotation_invoices_title": (
        "Books will create {invoices} unconfirmed sales invoices from quotations.",
        "Books koostab pakkumistest {invoices} kinnitamata müügiarvet."),
    "quotation_order": (
        "Quotation {number} already has order {order}. Make the invoice from that order.",
        "Pakkumisest {number} on juba koostatud tellimus {order}. Koostage arve sellest tellimusest."),
    "quotation_draft": (
        "Quotation {number} already has invoice {invoice}. Change or confirm that one.",
        "Pakkumisest {number} on juba koostatud arve {invoice}. Muutke või kinnitage see arve."),
    "quotation_confirmed": (
        "Quotation {number} already has confirmed invoice {invoice}.",
        "Pakkumisest {number} koostatud arve {invoice} on juba kinnitatud."),
    "quotation_later": (
        "Quotation {number} has rows that are to be invoiced later. Make this invoice in Books.",
        "Pakkumisel {number} on ridu, mille arve koostatakse hiljem. Koostage see arve Booksis."),
    "quotation_invoiced": (
        "Quotation {number} already has invoice {invoice}. If you invoice the new order too, the customer gets two invoices.",
        "Pakkumisest {number} on juba koostatud arve {invoice}. Kui koostate arve ka uuest tellimusest, saab klient kaks arvet."),
    "quotation_nothing": (
        "Books made no invoice and gave no reason.",
        "Books ei koostanud arvet ega öelnud põhjust."),
    "hold_from_quotation": (
        "{contact} is on hold in Books. Remove the hold before invoicing the quotation.",
        "Kontakt {contact} on Booksis ootel. Enne pakkumisest arve koostamist eemaldage märge „Ootel“."),
    "quotation_links": (
        "Books could not verify all orders and invoices linked to quotation {number}.",
        "Books ei saanud kontrollida kõiki pakkumisega {number} seotud tellimusi ja arveid."),
    "conversion": (
        "The customer, rows and total shown are from the source document. Excellent Books "
        "chooses the rows and quantities and creates an unconfirmed document. "
        "The connector reads the new document back to check it.",
        "Klient, read ja kogusumma pärinevad alusdokumendilt. Excellent Books valib read ja "
        "kogused ning koostab kinnitamata dokumendi. Ühendus loeb uue dokumendi kontrolliks uuesti."),
    "conversion_credit": (
        "Excellent Books creates an unconfirmed credit note for the whole invoice with today's date. "
        "Approving the credit note later lowers the customer's balance.",
        "Excellent Books koostab kogu arve kohta tänase kuupäevaga kinnitamata kreeditarve. "
        "Kui kinnitate kreeditarve hiljem, väheneb kliendi saldo."),
    "credit_nothing": ("Books made no credit note.", "Books ei koostanud kreeditarvet."),
    "conversion_part": (
        "The invoice will not have the whole order, so it is smaller than the total shown here. Expected quantities: {rows}.",
        "Arvele ei lähe kogu tellimus, seega on arve summa siin näidatust väiksem. Eeldatavad kogused: {rows}."),
    "conversion_empty": (
        "Nothing on this order is left to invoice: it is already on invoices, or not delivered yet. Excellent Books would probably make no invoice.",
        "Sellel tellimusel ei ole midagi arveldada: kaup on juba arvetel või lähetamata. Tõenäoliselt Excellent Books arvet ei koosta."),
    "delivery_part": (
        "The delivery will not have the whole order. Expected / ordered: {rows}.",
        "Lähetusele ei lähe kogu tellimus. Eeldatav kogus / tellitud kogus: {rows}."),
    "return_delivery_row": (
        "Row {rows} of this return does not name its delivery row. The stock will change, "
        "but the item history will not show the return. Delivery {delivery} has this item "
        "on rows {candidates} (SHRow, counted from 0).",
        "Tagastuse real {rows} puudub lähetuse rida. Laoseis muutub, kuid artikli ajalukku see tagastus ei jõua. "
        "Lähetuses {delivery} on see artikkel ridadel {candidates} (SHRow, loendatud nullist)."),
    "conversion_links": (
        "Existing deliveries: {deliveries}. Existing invoices: {invoices}. "
        "Check the quantities on the new document before you confirm it.",
        "Senised lähetused: {deliveries}. Senised arved: {invoices}. "
        "Enne uue dokumendi kinnitamist kontrollige selle koguseid."),
    "conversion_nothing": (
        "Books made no document. Usually everything on the order is already delivered or invoiced.",
        "Books ei koostanud dokumenti. Tavaliselt on kogu tellimus siis juba lähetatud või arve koostatud."),
    "conversion_found": (
        "New on the source document since the preview: {numbers}. It can also be another user's document.",
        "Pärast eelvaadet lisandus alusdokumendile: {numbers}. See võib olla ka teise kasutaja dokument."),
    "attach_duplicate": (page_texts.TEXTS["en"]["attachments_duplicate"],
                         page_texts.TEXTS["et"]["attachments_duplicate"]),
    "attach_access": (
        "This Excellent Books server does not allow the connector's file route. "
        "Ask your administrator to allow WebExcellentAPI for this user.",
        "See Excellent Booksi server ei luba ühenduse kaudu faile lisada. "
        "Paluge administraatoril lubada sellel kasutajal kasutada teenust WebExcellentAPI."),
    "attach_uncertain": (
        "Check the record in Excellent Books. If the file is missing, try again after {time}.",
        "Kontrollige kirjet Excellent Booksis. Kui fail puudub, proovige uuesti pärast {time}."),
    "attach_unsupported": (
        "Books cannot keep files on this kind of record through the connector. "
        "Attach the file in Excellent Books.",
        "Selle ühenduse kaudu ei saa sellisele kirjele faile lisada. Lisage fail Excellent Booksis."),
    "own_register": (
        "{register} is your company's own register. It must have an entry window in Excellent Books. "
        "Without one, saving restarts Excellent Books for all users.",
        "{register} on Teie ettevõtte enda register. Sellel peab Excellent Booksis olema sisestusaken. "
        "Ilma selleta taaskäivitub Excellent Books salvestamisel kõigil kasutajatel."),
    "apply_note": _NOT_WRITTEN,
    "items_note": _ITEMS_NOT_WRITTEN,
    "hosted_apply_note": _NOT_WRITTEN,
    "hosted_items_note": _ITEMS_NOT_WRITTEN,
    "receipt_later": (
        "Excellent Books will refuse this receipt. There is a later stock record: {document}, {day} ({where}). Use {day} or a later date.",
        "Excellent Books ei kinnita seda laosissetulekut. On olemas hilisem laokanne: {document}, {day} ({where}). Pange kuupäevaks {day} või hilisem."),
    "receipt_later_many": (
        "Excellent Books will refuse this receipt. There are later stock records, for example {document}, {day} ({where}). Use a later date.",
        "Excellent Books ei kinnita seda laosissetulekut. On olemas hilisemaid laokandeid, näiteks {document}, {day} ({where}). Pange hilisem kuupäev."),
    "receipt_later_future": (
        "Excellent Books will refuse this receipt. A stock record has a date in the future: {document}, {day}. It blocks {where} until that day. Correct that document first.",
        "Excellent Books ei kinnita seda laosissetulekut. Ühe laokande kuupäev on tulevikus: {document}, {day}. Kuni selle päevani ei saa kinnitada: {where}. Parandage enne see dokument."),
    "receipt_later_unchecked": (
        "I could not check the date order fully: there are more than 1,000 later stock records.",
        "Kuupäevade järjekorda ei õnnestunud täielikult kontrollida, sest hilisemaid laokandeid on üle 1000."),
    "receipt_before_order": (
        "Excellent Books will refuse this receipt. Its date {day} is before the date of purchase order {number}, {order_day}.",
        "Excellent Books ei salvesta seda laosissetulekut. Selle kuupäev {day} on varasem kui ostutellimuse {number} kuupäev {order_day}."),
    "receipt_closed": (
        "Excellent Books will refuse this receipt. Closed items: {codes}. Take the tick “Closed” off the item card first, or remove the row.",
        "Excellent Books ei kinnita seda laosissetulekut. Suletud artiklid: {codes}. Võtke enne artiklikaardilt märge „Suletud“ ära või eemaldage rida."),
    "receipt_structured": (
        "Excellent Books will refuse this receipt. Structured items cannot be received: {codes}. Receive their parts.",
        "Excellent Books ei kinnita seda laosissetulekut. Struktuurartiklit ei saa lattu võtta: {codes}. Võtke lattu selle osad."),
    "receipt_not_stocked": (
        "Not stocked items: {codes}. Excellent Books may refuse this receipt because of them. If it does not, their stock does not change.",
        "Need ei ole laoartiklid: {codes}. Excellent Books võib seetõttu jätta laosissetuleku kinnitamata. Kui ta selle kinnitab, siis nende laoseis ei muutu."),
    "receipt_supplier": (
        "Excellent Books will refuse this receipt. Supplier {supplier} is closed or on hold.",
        "Excellent Books ei kinnita seda laosissetulekut. Tarnija {supplier} on suletud või ootel."),
    "receipt_serial": (
        "Excellent Books may refuse this receipt. A serial or batch number is needed for: {codes}. Enter this receipt in Excellent Books.",
        "Excellent Books võib jätta selle laosissetuleku kinnitamata. Seeria- või partiinumbrit vajavad: {codes}. Sisestage see laosissetulek Excellent Booksis."),
    "receipt_over": (
        "This receipt takes in more than is left on purchase order {number}: {items}.",
        "Selle laosissetulekuga võetakse lattu rohkem, kui ostutellimusel {number} on veel saada: {items}."),
    "receipt_over_item": (
        "{code} ({left} left, {now} here)",
        "{code} (saada {left}, siin {now})"),
    "orders_title": (
        "{orders} purchase orders for {suppliers} suppliers will be created.",
        "Luuakse {orders} ostutellimust {suppliers} tarnijale."),
    "orders_title_one": (
        "{orders} purchase orders for one supplier will be created.",
        "Luuakse {orders} ostutellimust ühele tarnijale."),
    "prices_title": (
        "{prices} prices on {lists} price lists will be changed.",
        "Muudetakse {prices} hinda {lists} hinnakirjas."),
    "prices_title_one": (
        "{prices} prices on price list {list} will be changed.",
        "Muudetakse {prices} hinda hinnakirjas {list}."),
    "item_prices_title": (
        "The sales price on {items} item cards will be changed.",
        "Muudetakse müügihinda {items} artiklikaardil."),
    "price_list_edits": (
        "These are the prices of the price list for everybody. A customer with an own price for an item keeps that price.",
        "Need on hinnakirja üldised hinnad. Kui kliendil on artiklile oma hind, jääb see kehtima."),
    "invoices_title": (
        "{invoices} unconfirmed sales invoices will be made from sales orders.",
        "Müügitellimustest koostatakse {invoices} kinnitamata müügiarvet."),
    "deliveries_title": (
        "{deliveries} unconfirmed deliveries will be made from sales orders.",
        "Müügitellimustest koostatakse {deliveries} kinnitamata lähetust."),
    "receipts_title": (
        "{receipts} unconfirmed goods receipts will be made from purchase orders.",
        "Ostutellimustest koostatakse {receipts} kinnitamata laosissetulekut."),
    "receipts_stock": (
        "The stock does not change yet. The goods go into stock when a person confirms each receipt in Excellent Books.",
        "Laoseis veel ei muutu. Kaup läheb lattu siis, kui laosissetulek Excellent Booksis kinnitatakse."),
    "receipts_deliveries": (
        "When these receipts are confirmed, the quantities on unconfirmed deliveries can change, also for other items.",
        "Nende laosissetulekute kinnitamine võib muuta koguseid kinnitamata lähetustel, ka teistel artiklitel."),
    "receipt_waiting": (
        "Part of this purchase order is already on a receipt that nobody has confirmed: {codes}.",
        "Osa sellest ostutellimusest on juba laosissetulekul, mida keegi ei ole kinnitanud: {codes}."),
    "confirm_title": (
        "{invoices} sales invoices will be confirmed (OK).",
        "Kinnitatakse {invoices} müügiarvet."),
    "invoices_approval": (
        "This approves all these invoices (OK). Excellent Books posts them to the ledger. It cannot be "
        "undone through this connector: an approved invoice is reversed with a credit note, "
        "which can be planned here. If your company sends e-invoices automatically, Books also sends "
        "these invoices to the customers when you approve. That cannot be taken back.",
        "Kõik need arved kinnitatakse ja Excellent Books teeb nende kohta raamatupidamiskanded. Kinnitatud "
        "arvet saab tühistada kreeditarvega. Kreeditarve saab koostada ka siin. Kui teie ettevõte saadab "
        "e-arveid automaatselt, saadab Books need arved kinnitamisel ka klientidele. Seda ei saa tagasi võtta."),
    "receipts_confirm_title": (
        "{receipts} goods receipts will be confirmed (OK).",
        "Kinnitatakse {receipts} laosissetulekut (OK)."),
    "receipt_approval": (
        "This confirms the goods receipt (OK). The goods go into stock at once. Excellent Books also posts the receipt to the "
        "ledger, if the settings of your company say so. A mistake can only be corrected in Excellent Books.",
        "Laosissetulek kinnitatakse (OK) ja kaup läheb kohe lattu. Kui teie ettevõtte seadistused seda ette näevad, teeb Excellent Books laosissetuleku kohta ka raamatupidamiskande. Vigu saab parandada ainult Excellent Booksis."),
    "receipts_approval": (
        "This confirms all these goods receipts (OK). The goods go into stock at once. Excellent Books also posts the receipts to the "
        "ledger, if the settings of your company say so. A mistake can only be corrected in Excellent Books.",
        "Kõik need laosissetulekud kinnitatakse (OK) ja kaup läheb kohe lattu. Kui teie ettevõtte seadistused seda ette näevad, teeb Excellent Books nende kohta ka raamatupidamiskanded. Vigu saab parandada ainult Excellent Booksis."),
    "receipt_over_setting": (
        "Your setting “Over Receive” does not allow this. Excellent Books may refuse the confirmation.",
        "Seadistus „Rohkem kui ostutellitud“ ei luba seda. Excellent Books võib kinnitamisest keelduda."),
    "receipt_unchecked": (
        "I could not check: {checks}. Excellent Books may still refuse the confirmation.",
        "Kontrollimata jäi: {checks}. Excellent Books võib kinnitamisest siiski keelduda."),
    "bills_confirm_title": (
        "{invoices} purchase invoices will be confirmed (OK).",
        "Kinnitatakse {invoices} ostuarvet."),
    "bill_approval": (
        "This approves the purchase invoice (OK). Excellent Books posts it to the ledger. It cannot be "
        "undone through this connector: only a person in Excellent Books can correct it.",
        "Ostuarve kinnitatakse ja Excellent Books teeb selle kohta raamatupidamiskande. "
        "Kinnitamist ei saa siin tagasi võtta. Vigu saab parandada ainult Excellent Booksis."),
    "bills_approval": (
        "This approves all these purchase invoices (OK). Excellent Books posts them to the ledger. It cannot be "
        "undone through this connector: only a person in Excellent Books can correct them.",
        "Kõik need ostuarved kinnitatakse ja Excellent Books teeb nende kohta raamatupidamiskanded. "
        "Kinnitamist ei saa siin tagasi võtta. Vigu saab parandada ainult Excellent Booksis."),
    "credits_approval": (
        "Credit notes among them: {numbers}. A confirmed credit note lowers the customer's balance.",
        "Nende seas on kreeditarved: {numbers}. Kinnitatud kreeditarve vähendab kliendi saldot."),
    "invoice_stock": (
        "“Update Stock” is ticked on this invoice: confirming it also changes the stock.",
        "Arvel on märge „Muuda ladu“: kinnitamine muudab ka laoseisu."),
    "contact_missing": (
        "There is no contact card with the code {code}. Excellent Books will not save this document.",
        "Kontaktikaarti koodiga {code} ei ole. Excellent Books seda dokumenti ei salvesta."),
    "purchase_terms": (
        "The payment terms {terms} come from the supplier card.",
        "Tasumistingimus {terms} on võetud tarnija kaardilt."),
    "purchase_prices": (
        "Excellent Books puts these prices on the order itself when it saves it. They come from the supplier's purchase items or from the item card.",
        "Need hinnad paneb Excellent Books tellimusele salvestamisel ise. Hind tuleb tarnija ostuartiklilt või artiklikaardilt."),
    "purchase_unread": (
        "I could not read the prices. Excellent Books puts them on the order when it saves it.",
        "Hindu ei õnnestunud lugeda. Excellent Books paneb need tellimusele salvestamisel."),
    "purchase_unchecked": (
        "I could not read all I need from the supplier's card and purchase items, so there are no expected prices and no total here. Excellent Books works them out when it saves the order.",
        "Kõiki vajalikke andmeid tarnija kaardilt ja ostuartiklitelt ei õnnestunud lugeda, seepärast eeldatavaid hindu ega kogusummat siin ei ole. Excellent Books arvutab need tellimuse salvestamisel."),
    "purchase_price_none": (
        "No price: {codes}. Excellent Books saves these rows without one.",
        "Hind puudub: {codes}. Excellent Books salvestab need read ilma hinnata."),
    "purchase_price_later": (
        "These prices are in another currency or for another unit: {codes}. Excellent Books converts them when it saves the order, so there is no total here.",
        "Need hinnad on teises valuutas või teise ühiku kohta: {codes}. Excellent Books arvutab need tellimuse salvestamisel ümber, seepärast kogusummat siin ei ole."),
    "purchase_discount": (
        "The supplier card has the discount matrix {matrix}. Excellent Books works out the prices when it saves the order, so they are not shown here.",
        "Tarnija kaardil on hinnaalandusmaatriks {matrix}. Excellent Books arvutab hinnad tellimuse salvestamisel, seepärast neid siin ei ole."),
    "purchase_place": (
        "The supplier's purchase item is for another warehouse: {items}. Excellent Books takes the cost price from the item card. To get the supplier's price, put that warehouse on the order.",
        "Tarnija ostuartikkel on teise lao jaoks: {items}. Excellent Books võtab ostuhinna artiklikaardilt. Tarnija hinna saamiseks märkige tellimusele see ladu."),
    "purchase_place_item": (
        "{code} (warehouse {place})",
        "{code} (ladu {place})"),
    "purchase_minimum": (
        "Less than the supplier's minimum order quantity: {items}.",
        "Kogus on väiksem kui tarnija minimaalne tellimiskogus: {items}."),
    "purchase_minimum_item": (
        "{code} ({quantity} here, {minimum} at least)",
        "{code} (siin {quantity}, vähemalt {minimum})"),
    "purchase_other": (
        "Another supplier is the usual one for: {items}.",
        "Nende artiklite vaikimisi tarnija on teine: {items}."),
    "purchase_other_item": (
        "{code} (supplier {supplier})",
        "{code} (tarnija {supplier})"),
    "receipt_open_order": (
        "This supplier has open purchase orders for the same goods: {codes}. To take the goods in against one of them, plan this receipt again with its number. Without it, the order stays open.",
        "Sellel tarnijal on sama kauba kohta avatud ostutellimusi: {codes}. Kui kaup tuli mõne neist järgi, koostage laosissetulek uuesti selle ostutellimuse numbriga. Muidu jääb ostutellimus avatuks."),
    "receipt_same": (
        "Goods receipt {number} of {day} from this supplier has the same items and quantities. Is this the same delivery?",
        "Selle tarnija laosissetulekul {number} ({day}) on samad artiklid ja kogused. Kas see on sama tarne?"),
    "receipt_price_card": (
        "Check the price. It is far from the cost price on the item card: {items}.",
        "Kontrollige hinda. See erineb palju artiklikaardi ostuhinnast: {items}."),
    "receipt_price_card_item": (
        "{code} ({price} here, {cost} on the card)",
        "{code} (siin {price}, kaardil {cost})"),
    "receipt_price_order": (
        "The price is not the same as on purchase order {number}: {items}.",
        "Hind erineb ostutellimuse {number} hinnast: {items}."),
    "receipt_price_order_item": (
        "{code} ({price} here, {cost} on the order)",
        "{code} (siin {price}, tellimusel {cost})"),
    "receipt_price_zero": (
        "The price is 0: {codes}. The goods come into stock without a value, and the cost price on the item card can become 0.",
        "Hind on 0: {codes}. Kaup tuleb lattu ilma väärtuseta ja ostuhind artiklikaardil võib muutuda nulliks."),
    "receipt_price_none": (
        "No price is given, and the item card has no cost price: {codes}. Excellent Books may take the goods in at 0.",
        "Hinda ei ole antud ja artiklikaardil ei ole ostuhinda: {codes}. Excellent Books võib võtta kauba lattu hinnaga 0."),
    "receipt_future": (
        "The receipt date {day} is in the future.",
        "Laosissetuleku kuupäev {day} on tulevikus."),
    "receipt_future_order": (
        "The receipt date {day} is in the future. After this receipt, Excellent Books can refuse earlier stock documents for these items until that day.",
        "Laosissetuleku kuupäev {day} on tulevikus. Pärast seda laosissetulekut ei pruugi Excellent Books kuni selle päevani kinnitada nende artiklite varasema kuupäevaga laodokumente."),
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
    "bill_exists": (
        "Purchase invoice {invoice} already has the number {number} for this supplier. "
        "Books refuses a second one when the company's setting forbids it.",
        "Selle tarnija ostuarvel {invoice} on juba number {number}. "
        "Kui ettevõtte seadistus keelab sama numbri kasutamise, ei salvesta Books teist arvet.",
    ),
    "bill_contact": (
        "Purchase invoice {invoice} with the number {number} exists under contact {contact}, the same company.",
        "Sama ettevõtte kontaktil {contact} on juba ostuarve {invoice} numbriga {number}.",
    ),
    "also_receipt": (
        "Invoice {invoice} is already on unconfirmed receipt {document} for {amount}.",
        "Arve {invoice} on juba kinnitamata laekumisel {document} summas {amount}.",
    ),
    "also_draft": (
        "Purchase invoice {invoice} is already on draft payment {document} for {amount}.",
        "Ostuarve {invoice} on juba tasumise mustandil {document} summas {amount}.",
    ),
    "also_more": ("There are {n} more lines like this.", "Selliseid ridu on veel {n}."),
    "also_ordered": (
        "Purchase invoice {invoice} is already on ordered payment {document} for {amount}. It awaits confirmation.",
        "Ostuarve {invoice} on juba tellitud tasumisel {document} summas {amount}. Tasumine on kinnitamata.",
    ),
    "payment_draft": (
        "This saves a payment draft. Nothing is sent to the bank. Order it in Excellent Books.",
        "Salvestatakse tasumise mustand. Panka ei saadeta midagi. Tasumise märgite tellituks Excellent Booksis.",
    ),
    "contact_default": (
        "Excellent Books ticks Customer on a new contact. If this is a supplier, say so in the chat.",
        "Excellent Books märgib uue kontakti kliendiks. Kui see on tarnija, öelge seda vestluses.",
    ),
    "reversal_comment": (
        "Reversal of {entry}",
        "Tagasikanne {entry}"),
    "reversal_source": (
        "Original entry {entry} ({day}) — {comment}",
        "Algne kanne {entry} ({day}) — {comment}"),
    "reversal_vat": (
        "A line has a VAT code. The reversal changes the VAT return for the period containing {day}.",
        "Real on käibemaksukood. Tagasikanne muudab selle perioodi käibedeklaratsiooni, kuhu kuulub {day}."),
    "reversal_earlier": (
        "The reversal date is before the original entry date.",
        "Tagasikande kuupäev on algse kande kuupäevast varasem."),
    "reversal_already": (
        "It looks taken back already, by entry {entry}.",
        "Näib, et kanne {entry} on juba selle kande tagasikanne."),
    "reversal_unchecked": (
        "This connector could not check whether this entry has already been taken back.",
        "Ühendus ei saanud kontrollida, kas sellele kandele on juba tehtud tagasikanne."),
    "reversal_omitted": (
        "The reversal omits these line fields: {names}.",
        "Tagasikandest jäävad välja järgmised reaväljad: {names}."),
    "reversal_date": (
        "Ask for the reversal date (TransDate). Use 1 January for a year-end revaluation or the original date to reverse a closing entry.",
        "Küsige tagasikande kuupäeva (TransDate). Aastalõpu ümberhindamise korral kasutage 1. jaanuari ja lõpetuskande tühistamiseks algse kande kuupäeva."),
    "reversal_arguments": (
        "With TRVc from_record, omit {names}. The connector reverses the lines.",
        "Kui kasutate registris TRVc parameetrit from_record, jätke {names} välja. Ühendus vahetab ridadel deebeti ja kreediti."),
    "reversal_fields": (
        "Give only TransDate and optionally Comment. Omit {names}.",
        "Andke ainult TransDate ja soovi korral Comment. Jätke välja {names}."),
    "reversal_id": (
        "Give the manual entry ID with its fiscal year code and number, for example TRVc:55/4.",
        "Andke käsitsi sisestatud kande arvestusaasta kood ja kande number, näiteks TRVc:55/4."),
    "reversal_missing": (
        "Books could not find entry {entry}.",
        "Books ei leidnud kannet {entry}."),
    "reversal_type": (
        "Line {line} has stp {kind}. Only lines with stp 1 can be reversed.",
        "Real {line} on stp {kind}. Tagasikande saab teha ainult siis, kui stp on 1."),
    "reversal_value": (
        "Line {line} has an invalid {field} value.",
        "Real {line} on välja {field} väärtus vigane."),
    "reversal_changed": (
        "Entry {entry} changed since the preview. Nothing was written. Plan again.",
        "Kanne {entry} on pärast eelvaadet muutunud. Midagi ei salvestatud. Koostage uus plaan."),
    "journal_saved": (
        "A journal entry is in the ledger as soon as it is saved.",
        "Kanne on pearaamatus kohe, kui see on salvestatud.",
    ),
    "invoice_missing_price": (
        "Excellent Books sets the price, VAT and total when it saves: they are not shown here. "
        "To see them first, create the invoice without confirming it.",
        "Hinna, käibemaksu ja kogusumma paneb Excellent Books salvestamisel ning siin neid ei näe. "
        "Kui soovite need enne üle vaadata, looge arve kinnitamata.",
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
        "Kulutus kinnitatakse. Excellent Books teeb selle kohta raamatupidamiskande: "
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
    "expense_account_changed": (
        "Line {line}. With a new account, Excellent Books also replaces the text, the VAT code and the VAT amount, "
        "except those given in this change.",
        "Rida {line}. Koos uue kontoga asendab Excellent Books ka teksti, käibemaksukoodi ja käibemaksusumma, "
        "kui neid selles muudatuses ei ole antud.",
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
    "credit_earlier": ("Invoice {invoice} already has credit notes: {history}.",
                       "Arvel {invoice} on juba kreeditarved: {history}."),
    "credit_history_empty": (_CREDIT_OPEN + " There are no earlier credit notes.",
                             _CREDIT_OPEN_ET + " Varasemaid kreeditarveid pole."),
    "credit_history_limited": (
        _CREDIT_OPEN + " Earlier credit notes include {history}. " + _CREDIT_UNAVAILABLE + _CREDIT_LIMIT,
        _CREDIT_OPEN_ET + " Varasemate kreeditarvete hulgas on {history}. "
        + _CREDIT_UNAVAILABLE_ET + _CREDIT_LIMIT_ET,
    ),
    "credit_history_limited_empty": (_CREDIT_OPEN + " " + _CREDIT_UNAVAILABLE + _CREDIT_LIMIT,
                                     _CREDIT_OPEN_ET + " " + _CREDIT_UNAVAILABLE_ET + _CREDIT_LIMIT_ET),
    "credit_stock": (
        "Invoice {invoice} took goods out of stock: {codes}. They come back only if “Update Stock” is ticked on the credit note. If the goods were returned, tick it in Excellent Books before the credit note is confirmed.",
        "Arve {invoice} vähendas laoseisu: {codes}. Kaup tuleb lattu tagasi ainult siis, kui kreeditarvel on märge „Muuda ladu“. Kui kaup tagastati, pange see märge Excellent Booksis enne kreeditarve kinnitamist."),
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
    "unknown_item_code": (
        "Excellent Books has no item with the code {code}. Check the code before you approve.",
        "Excellent Booksis ei ole artiklit koodiga {code}. Kontrollige koodi enne kinnitamist.",
    ),
    "unknown_item_codes": (
        "Excellent Books has no items with the codes {codes}. Check the codes before you approve.",
        "Excellent Booksis ei ole artikleid koodidega {codes}. Kontrollige koode enne kinnitamist.",
    ),
    "row_without_price": (
        "A row has no price: Excellent Books fills it in from its price list or the item when it saves.",
        "Real puudub hind: Excellent Books lisab selle salvestamisel hinnakirjast või artiklilt.",
    ),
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
    **{key: pair[0] for key, pair in _PLAN_LINES.items()},
    "contact_default": "Excellent Books ticks Customer on a new contact. For a supplier use plan_contacts.",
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
    "invoices_approval": _MESSAGES["invoices_approval"][0] + _APPROVAL_DIRECTION,
    "bill_approval": _MESSAGES["bill_approval"][0] + _APPROVAL_DIRECTION,
    "bills_approval": _MESSAGES["bills_approval"][0] + _APPROVAL_DIRECTION,
    "receipt_approval": _MESSAGES["receipt_approval"][0] + _APPROVAL_DIRECTION,
    "receipts_approval": _MESSAGES["receipts_approval"][0] + _APPROVAL_DIRECTION,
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
            and isinstance(value["msg"], str)
            and (value["msg"] in _MESSAGES or value["msg"].startswith(("claim.", "approval.")) and value["msg"] in page_texts.EXTRA)
            and isinstance(value["args"], dict))


def _credit_history(entries, language):
    parts = []
    for entry in entries:
        status = translated(language, "preview.approved" if entry["approved"] else "preview.draft")
        total_label = translated(language, "preview.total")
        total = f", {total_label} {_money(entry['total'])}" if "total" in entry else ""
        parts.append(f"{entry['number']} ({status}{total})")
    return ", ".join(parts)


def _item_lengths(entries, language):
    template = translated(language, "preview.item_length")
    if language == "et":
        return ". ".join(template.format_map(dict(entry, field=label("INVc", entry["field"], language)))
                         for entry in entries)
    return "; ".join(template.format_map(entry) for entry in entries)


def _receipt_args(args, language, tool):
    """At most three items are named. Numbers and document names follow the language of the text."""
    args = dict(args)
    for name in ("codes", "items"):
        if name in args:
            shown = [_render(entry, language, tool=tool) for entry in args[name][:3]]
            more = len(args[name]) - len(shown)
            args[name] = ", ".join(shown) + (translated(language, "preview.more").format(more=more) if more else "")
    if "checks" in args:
        args["checks"] = ", ".join(say(language, "cmp.result.read_years" if name == "years" else "cmp.confirm.check_" + name)
                                   for name in args["checks"])
    if "document" in args:
        args["document"] = document_name(language, **args["document"])
        args["where"] = f"{args['codes']}, {args['location']}" if args["location"] else args["codes"]
    for name in ("price", "cost"):
        if name in args:
            args[name] = decimal_sign(language, _money(args[name]))
    for name in ("left", "now", "quantity", "minimum"):
        if name in args:
            args[name] = decimal_sign(language, args[name])
    return args


def _render(value, language, *, tool=False):
    if not _is_message(value):
        return value
    key, args = value["msg"], value["args"]
    if key.startswith("approval."):
        prefix = args["places"] + " — " if "places" in args else ""
        return prefix + translated(language, key).format(**args)
    if key.startswith("claim."):
        prefix = ""
        if "lines" in args:
            numbers = list(map(str, args["lines"]))
            if len(numbers) == 1:
                prefix = translated(language, "preview.line") + numbers[0]
            else:
                last = translated(language, "claim.and") + " " + numbers[-1]
                prefix = translated(language, "claim.lines") + " " + ", ".join(numbers[:-1]) + " " + last
            prefix += ": "
            fields = args.get("fields", {})
            if len(fields) == 2:
                field = translated(language, "claim.pair").format(account=fields["AccNumber"])
                args = dict(args, field=field, value=fields["VATCode"])
            elif fields:
                field, value = next(iter(fields.items()))
                args = dict(args, field=label("ExpVc", field, language), value=value)
        elif "field" in args:
            args = dict(args, field=label("ExpVc", args["field"], language))
            if "line" in args:
                prefix = translated(language, "preview.line") + str(args["line"]) + ". "
        text = translated(language, key).format_map(args)
        if "lines" in args and text[1:2].islower():      # after the colon; "VAT" keeps its capitals
            text = text[0].lower() + text[1:]
        return prefix + text
    en, *translations = _MESSAGES[key]
    tool_template = _TOOL_TEMPLATES.get(key) if tool else None
    et = tool_template is None and language == "et" and bool(translations and translations[0])
    template = tool_template or (translations[0] if et else en)
    if not tool and (message_text := page_texts.TRANSLATIONS.get(language, {}).get("message." + key)):
        template = message_text
    elif not et:
        language = "en"
    localized = language != "en"
    if key == "return_delivery_row" and not args.get("candidates"):
        # Only the last sentence names the candidate rows, in every language.
        template = template.rsplit(". ", 1)[0] + "."
    elif key in ("credit_history", "credit_history_limited", "credit_earlier"):
        args = dict(args, history=_credit_history(args["history"], language))
    elif key in ("bank_fee_invoice", "bank_fee_line"):
        args = dict(args, fee=_money(args["fee"]))
    elif key == "credit_price":
        args = dict(args, price=_money(args["price"]), highest=_money(args["highest"]))
    elif key == "unknown_item_codes":
        codes = ", ".join(args["codes"])
        if more := args["more"]:
            codes += translated(language, "preview.more").format(more=more)
        args = dict(args, codes=codes)
    elif key == "series_end":
        name = page_texts.TRANSLATIONS.get(language, {}).get("series." + args["prefix"]) if localized else None
        args = dict(args, name=name or _SERIES_NAMES[args["prefix"]][int(language == "et")])
    elif key == "credit_stock" or key.startswith(("receipt_", "purchase_")) and key != "receipt_seen":
        args = _receipt_args(args, language, tool)
    elif key == "receipt_seen":
        args = dict(args, receipts=", ".join(f"{r['document']} ({r['date']})" for r in args["receipts"]))
    elif key == "item_duplicate_code":
        field = args["field"]
        args = dict(args, field=label("INVc", field, language) if localized else field.replace("_", " "))
    elif key == "item_control":
        args = dict(args, fields=", ".join(label("INVc", f, language) if localized else f for f in args["fields"]))
    elif key == "item_too_long":
        args = dict(args, fields=_item_lengths(args["fields"], language))
    elif key == "contact_duplicate_number":
        field = args["number_kind"]
        number = translated(language, {"VATNr": "preview.vat", "RegNr1": "preview.registration"}[field])
        args = dict(args, number_kind=number)
    return template.format_map(args)


def render(message, language):
    """Render a message from a planner-owned position for the person."""
    return _render(message, language)


def attachment_tool_message(message, language):
    """Preserve the two existing tool languages independently of the approval page."""
    return render(message, language if language in page_texts.TEXTS else "en")


def english_message(message):
    """Keep the existing English tool wording, including any instructions to the AI."""
    return _render(message, "en", tool=True)


def _warning(value, format_message):
    if isinstance(value, dict) and "why" in value:
        return dict(value, why=format_message(value["why"]))
    return format_message(value)


def _attachment_summary(preview, language):
    if preview["action"] == "create":
        header = {f["field"]: f.get("value") for f in preview["fields"]}
        record = page_texts.page_copy(language)["chat_new_record"]
    else:
        header = preview["document_now"]["header"]
        record = preview["record_id"]
    party = next((header[key] for key in ("Name", "CustName", "VEName", "CUName", "Addr0",
                                          "CustCode", "VECode", "CUCode") if header.get(key)), "")
    title = translated(language, "preview.attachments")
    target = f"{record_type(preview['register'], preview, language)} {record}"
    parts = [f"{title} — {target}" + (f" ({party})" if party else "")]
    for item in preview["attachments"]:
        if item["route"] == "page" and item["kb"] is None:
            detail = translated(language, "preview.choose")
        else:
            detail = f"{item['kb']} KB"
        source = f" — {item['path']}" if "path" in item else ""
        parts.append(f"{item['file_name']} ({detail}){source}")
    return ". ".join(parts)


def _project(preview, format_message, *, tool=False, language="en"):
    result = dict(preview)
    register = result.get("register")
    if (isinstance(register, str) and register.casefold() == "expvc"
            and result.get("warning") == message("document_approval")):
        # Keep the original warning key in the stored preview, which the approval digest binds.
        result["warning"] = message("expense_approval")
    elif (isinstance(register, str) and register.casefold() == "vivc"
            and result.get("warning") == message("document_approval")):
        result["warning"] = message("bill_approval")
    elif (isinstance(register, str) and register.casefold() == "ivvc"
            and result.get("warning") == message("document_approval")):
        # An approved sales invoice is reversed by a credit note, which this connector plans
        # (Kaupo's test 2026-12-07); a credit note itself keeps the document warning.
        if _number_key(_invoice_type(result)) != "3":
            result["warning"] = message("invoice_approval")
            if result.get("price_note"):
                result["warning"] = (format_message(result["warning"]) + " "
                                     + format_message(message("invoice_missing_price")))
        result["warning"] = format_message(result["warning"]) + " " + format_message(message("invoice_send"))
    for key in ("warning", "warnings"):
        if key in result:
            value = result[key]
            if isinstance(value, list):
                rendered = [_warning(entry, format_message) for entry in value]
                result[key] = (" ".join(rendered) if tool and key == "warning"
                               and (result.get("status") == "ready_to_post" or result.get("action") == "batch") else rendered)
            else:
                result[key] = _warning(value, format_message)
    if isinstance(result.get("refused"), list):
        result["refused"] = [_warning(entry, format_message) for entry in result["refused"]]
    for key in ("title", "note", "confirm", "price_note"):
        if key in result:
            result[key] = format_message(result[key])
    if result.get("claim_sources"):
        result["claim_sources"] = [format_message(entry) for entry in result["claim_sources"]]
    if isinstance(result.get("records"), list):         # changes.plan_records: each is a preview of its own
        result["records"] = [_project(record, format_message, tool=tool, language=language)
                             for record in result["records"]]
    if result.get("attachments"):
        if tool:
            # Only the approval page and chat confirmation need the local source path.
            result["attachments"] = [{k: v for k, v in item.items() if k != "path"}
                                     for item in result["attachments"]]
        summary = _attachment_summary(result, language)
        if tool:
            result["attachment_summary"] = summary
        else:
            # Both the approval window and chat show the note. Keep the slots in the stored preview.
            result.pop("attachments")
            result["note"] = f"{summary}. {result['note']}"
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
    result = _project(preview, lambda value: _render(value, language, tool=True),
                      tool=True, language=language)
    if "plan_id" in result and "note" in result:
        # Keep the operational directions for the AI, including hosted's note replacement.
        result["note"] = english_message(preview["note"])
    return result


def project(preview, language):
    """Render only the planner's display positions, leaving customer data alone."""
    return _project(preview, lambda value: render(value, language), language=language)
