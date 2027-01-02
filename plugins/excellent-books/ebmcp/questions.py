"""What a customer can ask: one list of example questions, for the page /questions and for the AI."""

import html as _html
import re

from . import guide, page_texts

URL = "https://booksmcp.excellent.ee/questions"
NAMES = {"en": "English", "et": "Eesti", "fi": "Suomi", "lv": "Latviešu", "lt": "Lietuvių", "nb": "Norsk", "sv": "Svenska"}

# Group -> its questions. The ready answer that must come first in find_report, or None for a record or product help.
GROUPS = {
    "month": {"today": "today", "approvals": "approvals", "month": "month-overview",
              "sales": "sales-by-month", "sales_customers": "sales-by-month",
              "profit": "gross-profit-by-month", "profit_change": "profit-change", "object_result": "object-result", "suppliers": "purchases-by-month"},
    "customers": {"owes": None, "pays_late": "payment-habits", "remind": "payment-reminders", "customer": None, "compare": "customer-overview", "not_invoiced": "customers-without-invoices",
                  "quotations": "quotations-to-follow-up", "won": "quotation-results", "contracts": "contracts-due"},
    "stock": {"deliver": "deliver-today", "to_invoice": "orders-to-invoice", "order": "order-status", "late": "order-status", "free": "item-stock", "item": "item-overview",
              "history": "item-stock", "item_prices": "item-prices", "returns": "returns-without-credit",
              "stocktaking": "stocktaking-differences",
              "buy": "open-orders-against-stock", "run_out": "stock-lasts", "unsold": "stock-without-sales",
              "documents": "unconfirmed-stock-documents", "confirm": "confirm-check", "twice": "stock-twice",
              "settings": "stock-settings", "counters": "order-counters",
              "serial": "serial-number", "expiring": "batches-expiring",
              "below_cost": "prices-below-cost"},
    "purchases": {"compare_suppliers": "supplier-overview", "arrive": "goods-on-the-way", "arrive_order": "goods-on-the-way",
                  "recinv": "receipts-against-invoices", "bills": "purchase-invoices-to-confirm",
                  "pay": "what-to-pay", "einvoices": "e-invoices-not-entered",
                  "payments": "invoices-on-unconfirmed-payments", "enough": "money-ahead",
                  "dearer": "purchase-price-rises",
                  "new_prices": "new-sales-prices"},
    "books": {"month_close": "month-close",
              "trial": None, "postings": "postings", "ledger": "ledger-against-account", "stock_value": "stock-against-ledger",
              "vat_check": "vat-check", "after_vat": "late-entries",
              "accruals": "accruals-due", "assets": "fixed-assets-check", "locked": "invoice-change-check",
              "year": "new-year-check", "year_close": "year-close"},
    "cards": {"items": "card-gaps", "contacts": "card-gaps"},
    "files": {"excel": None, "pdf": None},
    "changes": {"order_from_quotation": None, "invoice_from_quotation": None, "invoice": None, "receive": None, "price": None},
    "help": {"credit": None, "vat": None},
}

TEXTS = {
    "ask.title": ("What you can ask", "Mida saab küsida"),
    "ask.lead": (
        "Copy a question, change the names and numbers to yours, and send it to your AI. Use your own words and your own language.",
        "Kopeerige küsimus, pange sisse oma nimed ja numbrid ning saatke see oma AI-le. Võite küsida oma sõnadega ja oma keeles."),
    "ask.rights": (
        "The answers show only what your own Excellent Books user may see.",
        "Vastused näitavad ainult seda, mida teie enda Excellent Booksi kasutaja näha tohib."),
    "ask.group.month": ("How is the business doing", "Kuidas ettevõttel läheb"),
    "ask.today": ("What needs my attention today?", "Mida pean täna tegema?"),
    "ask.approvals": ("What is waiting for my approval?", "Mis ootab minu kooskõlastust?"),
    "ask.month": ("How did last month go?", "Kuidas eelmine kuu läks?"),
    "ask.sales": ("Compare this year's sales with last year by month.", "Võrdle selle aasta müüki eelmise aastaga kuude kaupa."),
    "ask.sales_customers": (
        "Which customers bought less than last year?", "Millised kliendid ostsid vähem kui eelmisel aastal?"),
    "ask.profit": (
        "What is our gross profit this year by item group?", "Milline on meie selle aasta müügikate artikliklasside kaupa?"),
    "ask.object_result": ("How did department KONTOR do in November?", "Kuidas läks osakonnal KONTOR novembris?"),
    "ask.profit_change": ("Why is the profit smaller than last year?", "Miks on kasum väiksem kui eelmisel aastal?"),
    "ask.suppliers": (
        "How much did we buy from each supplier this year?", "Kui palju me sel aastal igalt tarnijalt ostsime?"),
    "ask.group.customers": ("Customers and sales", "Kliendid ja müük"),
    "ask.owes": ("Which customers have overdue invoices?", "Millistel klientidel on arved üle tähtaja?"),
    "ask.pays_late": (
        "Which customers pay late, and is it getting worse?",
        "Millised kliendid maksavad arveid hilinemisega ja kas see läheb hullemaks?"),
    "ask.remind": ("Whom should I remind about unpaid invoices today?", "Kellele peaksin täna tasumata arvete kohta meeldetuletuse saatma?"),
    "ask.customer": (
        "Give me an overview of customer 1010: debt, latest invoices and orders.",
        "Anna ülevaade kliendist 1010: võlg, viimased arved ja tellimused."),
    "ask.compare_suppliers": ("Compare suppliers 50 and 60. Show our purchases, what we owe them and open purchase orders.",
                              "Võrdle tarnijaid 50 ja 60. Näita meie oste, võlga neile ja avatud ostutellimusi."),
    "ask.compare": (
        "Compare customers 1010 and 1020: sales, debt and open orders.", "Võrdle kliente 1010 ja 1020: müük, võlg ja avatud tellimused."),
    "ask.not_invoiced": (
        "Which customers have not been invoiced this year?", "Millistele klientidele pole sel aastal arvet tehtud?"),
    "ask.stocktaking": ("Which counted quantities differed from the stock quantities saved on the last stocktaking?", "Milliste artiklite loendatud kogus erines viimasel inventuuril dokumendile salvestatud laokogusest?"),
    "ask.quotations": ("Which quotations should I follow up?", "Milliste pakkumiste kohta peaksin kliendilt üle küsima?"),
    "ask.won": ("How many quotations became orders this year?", "Mitu pakkumist sai sel aastal tellimuseks?"),
    "ask.contracts": ("Which contracts are due for an invoice?", "Millised lepingud on arveldamata?"),
    "ask.group.stock": ("Orders and stock", "Tellimused ja ladu"),
    "ask.deliver": ("What can I deliver today?", "Mida saan täna välja saata?"),
    "ask.to_invoice": ("Which delivered orders are not invoiced?", "Millised lähetatud tellimused on arveldamata?"),
    "ask.returns": ("Which returned goods are not credited yet?", "Millised tagastused on krediteerimata?"),
    "ask.order": ("Where is sales order 301 stuck?", "Kus on müügitellimus 301 kinni?"),
    "ask.late": ("Which sales orders are late?", "Millised müügitellimused on hiljaks jäänud?"),
    "ask.free": ("How many of item 2007 are free to sell?", "Kui palju artiklit 2007 saab veel müüa?"),
    "ask.history": ("What happened to item 2006? Why is its stock wrong?", "Mis juhtus artikliga 2006? Miks on selle laoseis vale?"),
    "ask.item": ("Tell me everything about item 2007.", "Räägi mulle kõik artikli 2007 kohta."),
    "ask.item_prices": ("What do we pay suppliers for item 2006 and what are its sales prices?", "Mis hinnaga me artiklit 2006 ostame ja müüme?"),
    "ask.buy": ("What must we buy for the open sales orders?", "Mida peame avatud müügitellimuste jaoks juurde ostma?"),
    "ask.run_out": (
        "Which items run out in the next weeks, and how much do I order?",
        "Milline kaup saab lähinädalatel otsa ja kui palju seda juurde tellida?"),
    "ask.unsold": ("Which stock items have not sold this year?", "Millist laokaupa pole sel aastal müüdud?"),
    "ask.documents": (
        "Which deliveries and goods receipts are not confirmed?", "Millised lähetused ja laosissetulekud on kinnitamata?"),
    "ask.confirm": ("Why can't I confirm delivery 176?", "Miks ma ei saa lähetust 176 kinnitada?"),
    "ask.twice": ("Did any goods leave stock twice?", "Kas mõni kaup arvestati laost maha kaks korda?"),
    "ask.settings": ("What do our stock settings do?", "Mida meie laoseadistused teevad?"),
    "ask.counters": ("Is the Deficiency List right?", "Kas aruanne Täiendamisvajadus on õige?"),
    "ask.serial": (
        "Where is serial number 1122577 and who bought it?", "Kus on seerianumber 1122577 ja kes selle ostis?"),
    "ask.expiring": ("Which batches expire soon?", "Millised partiid aeguvad varsti?"),
    "ask.below_cost": ("Which items have a price below cost?", "Milliste artiklite hind on alla omahinna?"),
    "ask.group.purchases": ("Purchases and payments", "Ostud ja tasumine"),
    "ask.arrive": ("What is late from suppliers and what arrives this week?",
                   "Mis on tarnijatel hilinenud ja mis kaup saabub sel nädalal?"),
    "ask.arrive_order": ("When do the goods for sales order 363 arrive?", "Millal saabub müügitellimuse 363 kaup?"),
    "ask.recinv": ("Which goods receipts have no purchase invoice?", "Millistel laosissetulekutel puudub ostuarve?"),
    "ask.bills": ("Which purchase invoices are not confirmed?", "Millised ostuarved on kinnitamata?"),
    "ask.pay": ("Which purchase invoices are due next week?", "Milliste ostuarvete tähtaeg on järgmisel nädalal?"),
    "ask.einvoices": (
        "Which received e-invoices are not purchase invoices yet?", "Millistest saabunud e-arvetest pole veel ostuarvet tehtud?"),
    "ask.payments": (
        "Which unpaid invoices are already on an unconfirmed receipt or payment?",
        "Millised tasumata arved on juba kinnitamata laekumisel või tasumisel?"),
    "ask.enough": ("Will we have enough money in the next weeks?", "Kas meil on lähinädalatel piisavalt raha?"),
    "ask.dearer": ("Which purchase prices went up?", "Millised ostuhinnad on tõusnud?"),
    "ask.new_prices": ("Suggest new sales prices for the items that became dearer.", "Paku kallinenud kaubale uued müügihinnad."),
    "ask.group.books": ("Bookkeeping", "Raamatupidamine"),
    "ask.trial": ("Show the trial balance for last month.", "Näita eelmise kuu saldoaruannet."),
    "ask.month_close": ("Can I close December?", "Kas detsembri võib sulgeda?"),
    "ask.postings": ("Show the postings on account 4010 last month.", "Näita konto 4010 eelmise kuu kandeid."),
    "ask.ledger": (
        "Why does the sales ledger not match its account?", "Miks müügireskontro ei klapi konto saldoga?"),
    "ask.stock_value": (
        "Why does the stock value not match the stock account?", "Miks laoseisu väärtus ei klapi laokontoga?"),
    "ask.vat_check": ("Is the VAT of November ready to file?", "Kas novembri käibemaksuga on kõik korras?"),
    "ask.after_vat": (
        "What was entered in November after we filed the VAT return?",
        "Mida sisestati novembrisse pärast käibedeklaratsiooni esitamist?"),
    "ask.accruals": ("Which accruals are due and not booked?", "Millised periodiseerimised on tähtajaks kandmata?"),
    "ask.assets": ("Is the depreciation of November booked?", "Kas novembri amortisatsioon on kantud?"),
    "ask.locked": ("Why can't I change invoice 1023?", "Miks ma ei saa arvet 1023 muuta?"),
    "ask.year": ("Are we ready for the new year?", "Kas oleme uueks aastaks valmis?"),
    "ask.year_close": ("Is the closing entry for the year done?", "Kas aasta lõpetamise kanne on tehtud?"),
    "ask.group.cards": ("Items and contacts", "Artiklid ja kontaktid"),
    "ask.items": (
        "Which item cards lack data or share a barcode?", "Millistel artiklikaartidel on andmed puudu või vöötkood kordub?"),
    "ask.contacts": (
        "Which customers have no VAT number or a duplicate one?", "Millistel klientidel puudub KMKR number või on see sama mis mõnel teisel kliendil?"),
    "ask.group.files": ("Files", "Failid"),
    "ask.excel": ("Give me all unpaid sales invoices in Excel.", "Anna kõik tasumata müügiarved Excelis."),
    "ask.pdf": ("Save sales invoice 728 as a PDF.", "Salvesta müügiarve 728 PDF-ina."),
    "ask.group.changes": ("Changes in Excellent Books", "Muudatused Excellent Booksis"),
    "ask.changes_note": (
        "You see a preview first. Nothing is saved before you approve it. The person who connected Excellent Books chooses whether changes are allowed.",
        "Kõigepealt näete eelvaadet. Midagi ei salvestata enne, kui olete selle heaks kiitnud. Kas muudatused on lubatud, otsustab see, kes Excellent Booksi ühendas."),
    "ask.order_from_quotation": ("Make a sales order from quotation 322.", "Tee pakkumisest 322 müügitellimus."),
    "ask.invoice_from_quotation": ("Make a sales invoice from quotation 353.", "Koosta pakkumisest 353 müügiarve."),
    "ask.invoice": (
        "Make a sales invoice for customer 1010: 3 hours of consulting at 80 euros.",
        "Tee kliendile 1010 müügiarve: 3 tundi konsultatsiooni, 80 eurot tund."),
    "ask.receive": ("Receive the rest of purchase order 86.", "Võta ostutellimuse 86 ülejäänud kaup lattu."),
    "ask.price": ("Change the price of item 2007 to 12.90.", "Muuda artikli 2007 hinnaks 12,90."),
    "ask.group.help": ("How to use Excellent Books", "Kuidas Excellent Booksi kasutada"),
    "ask.credit": ("How do I make a credit note?", "Kuidas teha kreeditarvet?"),
    "ask.vat": ("How do I close a VAT period?", "Kuidas käibemaksuperioodi sulgeda?"),
}

# Asked of the AI itself. A question about a record ("what can I ask for this item") has more words.
_ASKED = re.compile(
    r"\bwhat (?:else )?(?:can|could|should) (?:i|we) ask\b(?=\W*$|\s+(?:you|here|this|it|in|the ai|claude|chatgpt|copilot|excellent|books|about)\b)(?!.*\bfor\b)|\bwhat (?:else )?can (?:you|it|this connector) (?:do|answer)\b(?! (?:about|for|if|when)\b)|"
    r"\b(?:example|sample) questions?\b|\bmida (?:ma |me |veel )*(?:saan|saame|saab|võin|võib)(?: \w+){0,3} küsida\b|"
    r"\bmida (?:sa|te) (?:oskad|oskate|saad|saate)(?: teha)?\s*\??$", re.I)


def text(language, key):
    return page_texts.translated(language, "ask." + key, TEXTS["ask." + key])


def asked(question, keywords=""):
    return any(_ASKED.search(part) for part in (question, keywords) if part)


def answer():
    """The list for the AI. The page opens in the language of the person's browser."""
    return {"matches": [], "examples": {text("en", "group." + group): [text("en", key) for key in keys]
                                        for group, keys in GROUPS.items()},
            "page": URL,
            "note": "Name a few of these examples, translated into the person's language, and give them the page link. "
                    "The page is in seven languages."}


def html(language):
    e = _html.escape
    links = " · ".join(f"<strong>{name}</strong>" if code == language else
                       f'<a href="?lang={code}" hreflang="{code}" lang="{code}">{name}</a>' for code, name in NAMES.items())
    parts = [f'<p class="lang">{links}</p>', f"<h1>{e(text(language, 'title'))}</h1>",
             f"<p>{e(text(language, 'lead'))}</p>", f"<p>{e(text(language, 'rights'))}</p>"]
    for group, keys in GROUPS.items():
        parts.append(f"<h2>{e(text(language, 'group.' + group))}</h2>")
        if group == "changes":
            parts.append(f"<p>{e(text(language, 'changes_note'))}</p>")
        parts.append("<ul>" + "".join(f"<li>{e(text(language, key))}</li>" for key in keys) + "</ul>")
    page = guide._PAGE % {"title": e(text(language, "title")), "body": "\n".join(parts)}
    return page.replace('<html lang="en">', f'<html lang="{language}">', 1)
