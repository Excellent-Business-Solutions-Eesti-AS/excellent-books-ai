"""Fixed comparisons over Books registers and reports."""
import re
from calendar import monthrange
from collections import Counter, defaultdict
from dataclasses import replace
from datetime import date, datetime
from decimal import Decimal, ROUND_HALF_UP
from functools import partial
from itertools import islice

from . import (control, dates, erp, ledger_check, page_texts, privacy, records, register_fields, remote_catalog,
               reports, year_check)
from .comparison_texts import amount_text, plural, say
from . import item_movements, serial_numbers
from . import (accruals, card_gaps, confirm_check, contracts_due, deliver_today, incoming_einvoices, invoice_change,
               late_entries, month_overview, order_list, order_status, quotations, stock_answers, stock_ledger, stock_settings, stock_twice,
               unconfirmed_payments)
from . import buy_for_orders, goods_way, money_ahead, order_counters, stock_lasts, stocktaking
from . import orders_to_invoice, returns_credit
from . import payment_habits
from . import payment_reminders
from . import purchase_rises
from . import new_sales_prices
from . import vat_check
from . import approval_answer, today
from . import fixed_assets
from . import month_close
from . import bills_to_confirm
from . import object_result, profit_change
from . import postings
from . import customer_overview, item_overview, item_prices, supplier_overview
from . import what_to_pay
from . import year_close
from . import receipt_invoices

LATE = "MCP/late-entries"
ACCRUALS = "MCP/accruals-due"
CARD_GAPS = "MCP/card-gaps"
INVOICE_CHANGE = "MCP/invoice-change-check"
CONFIRM = "MCP/confirm-check"
DELIVER = "MCP/deliver-today"
STOCK_TWICE = "MCP/stock-twice"
SETTINGS = "MCP/stock-settings"
STOCK_LEDGER = "MCP/stock-against-ledger"
_CLOSE = {LATE: late_entries, ACCRUALS: accruals, CARD_GAPS: card_gaps, INVOICE_CHANGE: invoice_change,
          CONFIRM: confirm_check, contracts_due.ID: contracts_due, DELIVER: deliver_today,
          STOCK_TWICE: stock_twice, SETTINGS: stock_settings, STOCK_LEDGER: stock_ledger}
_CLOSE |= {serial_numbers.ID: serial_numbers.NUMBER, serial_numbers.EXPIRING: serial_numbers.EXPIRES}
GOODS_WAY = "MCP/goods-on-the-way"
_CLOSE[GOODS_WAY] = goods_way
_CLOSE[money_ahead.ID] = money_ahead
STOCK_LASTS = "MCP/stock-lasts"
_CLOSE[STOCK_LASTS] = stock_lasts
COUNTERS = "MCP/order-counters"
_CLOSE[COUNTERS] = order_counters
_CLOSE[payment_habits.ID] = payment_habits
_CLOSE[payment_reminders.ID] = payment_reminders
_CLOSE[purchase_rises.ID] = purchase_rises
_CLOSE[new_sales_prices.ID] = new_sales_prices
_CLOSE[vat_check.ID] = vat_check
_CLOSE[orders_to_invoice.ID] = orders_to_invoice
_CLOSE[returns_credit.ID] = returns_credit
_CLOSE[today.ID] = today
_CLOSE[approval_answer.ID] = approval_answer
_CLOSE[month_close.ID] = month_close
_CLOSE[fixed_assets.ID] = fixed_assets
_CLOSE[bills_to_confirm.ID] = bills_to_confirm
_CLOSE[profit_change.ID] = profit_change
_CLOSE[object_result.ID] = object_result
_CLOSE[postings.ID] = postings
_CLOSE[item_overview.ID] = item_overview
_CLOSE[item_prices.ID] = item_prices
_CLOSE[customer_overview.ID] = customer_overview
_CLOSE[supplier_overview.ID] = supplier_overview
_CLOSE[what_to_pay.ID] = what_to_pay
_CLOSE[stocktaking.ID] = stocktaking
_CLOSE[year_close.ID] = year_close
_CLOSE[receipt_invoices.ID] = receipt_invoices
_QUOTATIONS = (quotations.FOLLOW, quotations.RESULTS)
PAYMENTS = "MCP/invoices-on-unconfirmed-payments"
EINVOICES = "MCP/e-invoices-not-entered"
_WAITING = {PAYMENTS: unconfirmed_payments, EINVOICES: incoming_einvoices}

STOCK = "MCP/stock-without-sales"
ORDERS = "MCP/open-orders-against-stock"
ORDER_STATUS = "MCP/order-status"
PRICES = "MCP/prices-below-cost"
CUSTOMERS = "MCP/customers-without-invoices"
SALES = "MCP/sales-by-month"
GROSS_PROFIT = "MCP/gross-profit-by-month"
PURCHASES = "MCP/purchases-by-month"
LEDGER = "MCP/ledger-against-account"
MONTH = "MCP/month-overview"
YEAR = "MCP/new-year-check"
ITEM_STOCK = "MCP/item-stock"
UNCONFIRMED_STOCK = "MCP/unconfirmed-stock-documents"
SECONDS = 120
SHOWN = 200            # order numbers in one cell: a cut list made an AI read all orders itself
LIMIT = 250_000
LIMIT_WITH_LINES = 60_000
LINE_LIMIT = 150_000
PAGE_WITH_LINES = 1_000
FEW_CARDS = 3             # more: one page of the register first, it is all of it for most companies (5,000 cards in 0.6 s)
SOME_CARDS, LOOK = 8, 300     # up to so many: a look at 300 cards first (0.1 s). A full page takes 0.6 to 2 s
EXACT_CARDS = 200           # one short read each (0.07 s); above this a pass over the whole register is faster
_ODD_CODE = re.compile(r"""[:,&<>"'\t\r\n]|^\s|\s$""")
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
    **{rid: module.entry(_entry, rid) for rid, module in _CLOSE.items()},
    **{rid: quotations.entry(_entry, rid) for rid in _QUOTATIONS},
    **{rid: _entry(rid, mod.MODULE, say("en", mod.PREFIX + "title"), say("et", mod.PREFIX + "title"),
                   say("en", mod.PREFIX + "question"), say("et", mod.PREFIX + "question"), mod.KEYWORDS,
                   {k: {"type": "date" if k == "since" else "string",
                        "label": " / ".join(say(lang, mod.PREFIX + "spec." + k) for lang in ("en", "et"))}
                    for k in mod.SPEC}) for rid, mod in _WAITING.items()},
    ORDER_STATUS: _entry(ORDER_STATUS, "modSO", say("en", "cmp.order.title"), say("et", "cmp.order.title"),
                         say("en", "cmp.order.question"), say("et", "cmp.order.question"),
                         r"^(?=.*\b(orders?\b|(müügi)?tellimus))(?=.*\b(stuck\b|stages?\b|(?<!(?<!line )item )status\b|late\b|overdue\b|"
                         r"where (is|are)|shipped\b|open (sales )?orders? (of|for|by (the |our )?customer) |kliendi avatud|"
                         r"been invoiced\b|(why|can't|cannot|won't)\b.*\b(invoice|deliver)|miks\b.*\b(arve|lähetus)|past (their |the )?planned delivery date|"
                         r"kinni\b|seis|hilj|hiline|kus\b|etap|lähetatud|tarnimata|lähetamata|arve tehtud|lähetuse kuupäeva ületanud))",
                         {k: {"type": "boolean" if k == "late" else "date" if k in ("from", "to") else "string",
                              "label": " / ".join(say(lang, "cmp.order.spec." + k) for lang in ("en", "et"))
                              + (' · goods rows / artikliread: SO/order-status, f1="484:486"' if k == "order" else "")}
                          for k in ("order", "customer", "late", "from", "to", "salesman")}),
    ITEM_STOCK: stock_answers.entry(_entry, ITEM_STOCK, item=True),
    UNCONFIRMED_STOCK: stock_answers.entry(_entry, UNCONFIRMED_STOCK, item=False),
    YEAR: _entry(YEAR, "modNL", say("en", "cmp.year.title"), say("et", "cmp.year.title"),
                 say("en", "cmp.year.question"), say("et", "cmp.year.question"),
                 r"\b(ready for (the )?((new|next) (fiscal |financial )?year|20\d\d)|year change|next fiscal year|"
                 r"(new year|20\d\d) (is )?set up|(set up|ready|open) for 20\d\d|next (fiscal|financial) year (is )?(ready|open|set up)|(new year|fiscal year 20\d\d) (check|set[- ]?up|settings|exist)|"
                 r"(valmis|korras|seadistatud|olemas|tehtud)\b.*\b(uueks aastaks|uue aasta jaoks|(arvestus|majandus)aasta(ks)? 20\d\d|20\d\d\. aastaks)|"
                 r"(uueks aastaks|uue aasta jaoks|(uus|järgmine) (arvestus|majandus)?aasta|(arvestus|majandus)aasta(ks)? 20\d\d|"
                 r"20\d\d\. aastaks)\b.*\b(valmis|korras|seadistatud|olemas|tehtud|avatud)|aastavahetus\w*)\b",
                 {"date": {"type": "date", "label": "Any date in the new fiscal year / Kuupäev uuel arvestusaastal"}}),
    LEDGER: _entry(LEDGER, "modNL", "Ledger against account", "Reskontro ja bilansikonto võrdlus",
                   "Why does the sales (purchase) ledger not match its account in the balance sheet?",
                   "Miks müügireskontro (ostureskontro) ei klapi bilansiga?",
                   r"^(?!.*(\bbank|\bpang|\bpank))(?=.*(\b(sales|purchase|customer|supplier|sub)\)?[ -]?ledger|receivables?|payables?|"
                   r"debtors|creditors|reskontro|ostjate (võl|laekumata)|tarnijate võl|võl\w* tarnijate|owe suppliers|"
                   r"\b(open|unpaid|customer|supplier) invoices\b.*\baccount \d|lahtis\w* (müügi|ostu)?arve\w*.*\bkonto \d))"
                   r"(.*(match|reconcil|agree|out of balance|discrepanc|klapi|ühti|lahkne|\bkokku ei (lähe|vii)\b|\bei (lähe|vii)\b.*\bkokku\b)|"
                   r"(?=.*(balance sheet|general ledger|nominal ledger|bilans|pearaamat|"
                   r"(?<!by )(?<!per )\baccount\b(?! (receivable|payable))|\bkonto(?!de (kaupa|lõikes))))"
                   r".*(compar|against|\bvs\b|versus|differ|võrd|kontrolli|\bvahe\b|erine))",
                   {"side": {"type": "string", "label": "customers (default) or suppliers / kliendid või tarnijad"},
                    "date": {"type": "date", "label": "Date (default today) / Kuupäev (vaikimisi täna)"},
                    "account": {"type": "string", "label": "Only if the person names one account / Üks nimetatud konto"}}),
    MONTH: _entry(MONTH, "modNL", say("en", "cmp.month.title"), say("et", "cmp.month.title"),
                  say("en", "cmp.month.question"), say("et", "cmp.month.question"),
                  month_overview.KEYWORDS, {"month": {"type": "string", "label":
                      say("en", "cmp.month.setting") + " / " + say("et", "cmp.month.setting")}}),
    SALES: _entry(SALES, "modSL", "Sales by month", "Müük kuude kaupa",
                  "Compare sales with last year by month, customer, item group, item or salesperson.",
                  "Võrdle müüki eelmise aastaga kuude, klientide, artikliklasside, artiklite või müügimeeste kaupa.",
                  r"^(?=.*(\b(sales|sell|sold|selling|revenue|turnover|buy|buys|buying|bought)\b|\bmüü|\bkäive|\bkäibe|\bosta(b|vad|nud)\b))"
                  r"(.*(\b(by|per|each|every) (calendar )?month\b|\bmonthly\b|\bmonth[ -](by|over|on)[ -]month\b|"
                  r"\b(each|every)( one)? of (the )?(last|past|previous) \w+ months\b|"
                  r"\bkuude (kaupa|lõikes)\b|\bkuuti\b|\biga(l)? kuu(l)?\b|\bigakui)|"
                  r"(?=.*\b(klien\w*|kellelt|kelle käest)\b)(?=.*\b(suurim\w*|kõige (rohkem|enam))\b).*\bmüügi(käi[vbt]|tulu)\w*|"
                  r"(?=.*\b(parem|halvem|rohkem|vähem|suurem|väiksem|võrrel\w*)\b).*\bmulluse(st|ga)\b|"
                  r"(?=.*(\bcompar|\bagainst\b|\bversus\b|\bvs\b|\bthan\b|\bgr[oe]w|võrd|\bkasva|\bkui\b(?! (?:suur|palju)\b)))"
                  r".*(\b(last|previous) (year|january|february|march|april|may|june|july|august|september|october|november|december)\b|\bmullu|eelmis\w* aasta)|.*\b(sales|revenue|turnover) growth\b|.*\byear[ -](over|on)[ -]year\b)",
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
                  r"^(?=.*\b(stock|items?|goods|products?|inventory|lao\w*|riiuli[ls]|arti\w+|kaup\w*|kauba\w*)\b)(?!.*\b(customers?|klien))"
                  r".*\b(unsold|(no|without|zero) sales|not (been )?sold|"
                  r"(didn['’]t|did not|doesn['’]t|does not) sell|(haven['’]t|hasn['’]t) (been )?sold|"
                  r"müümata|müügita|(ei|pole)\b.*\b(müüdud|müünud|müü))\b", _PERIOD),
    ORDERS: _entry(ORDERS, "modSO", "Open sales orders against stock", "Müügitellimused ja laoseis",
                   "Which open sales orders can we not deliver, what must we buy?",
                   "Milliseid müügitellimusi ei saa laoseisu tõttu täita ja mida tuleb osta?",
                   r"^(?=.*(\borders\b|\bsales order|tellimus))(?!(?!.*(\bsales order|müügitellimus)).*(\bpurchase order|ostutellimus))"
                   r".*(\bshort(ages?)?\b|\b(cannot|can't) (be )?(deliver|fulfil)|\bnot (deliverable|fulfil)|\bundeliverable|"
                   r"\b(purchase|stock) requirement|\bwhat (to|must we|should we|do we need to) (buy|purchase)|"
                   r"\bpurchase orders? (?:must|should|do) (?:i|we) (?:need to )?(?:make|create|place) for (?:our |the )?(?:open )?sales orders?\b|"
                   r"\bmüügitellimus\w*[^.?]*\bostutellimus\w* katmata\b|"
                   r"\borders? (against|vs|versus) stock|\b(insufficient|not enough|without enough) stock\b|(?=.*\bsales orders?\b)(?=.*\bpurchase orders?\b).*\bstock\b|"
                   r"\b(enough|sufficient|have (we |the |any )*|availab\w+|cover\w*)\b[^.?]*\bstock\b|"
                   r"\bstock\b[^.?]*\b(enough|sufficient|availab\w+|need(ed|s)?|required|cover\w*|to (buy|purchase))\b|"
                   r"\b(items?|products?|goods|what|which)\b[^.?]*\b(to (buy|purchase)|needs? to (be )?(order|purchas|buy|bought)\w*)|"
                   r"\b(piisa\w*|jätku\w*)|\bmida\b.*\btelli(ma|da)\b|"
                   r"tellimus\w* ja laoseis|puudu|ei saa\b.*(täit|tarni)|ei piisa|\bmida\b.*\bosta)",
                   {"f1": {"type": "string", "label": "Item code / Artikli kood"},
                    "per_warehouse": {"type": "boolean", "label": "By warehouse (default no) / "
                                      "Ladude kaupa (vaikimisi ei)"},
                    "warehouse": {"type": "string", "label": "One warehouse code (implies per_warehouse) / "
                                  "Ühe lao kood (lülitab sisse valiku per_warehouse)"}, **buy_for_orders.SPEC}),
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
ENTRIES[GROSS_PROFIT] = _entry(
    GROSS_PROFIT, "modSL", say("en", "cmp.gp.title"), say("et", "cmp.gp.title"),
    say("en", "cmp.gp.question"), say("et", "cmp.gp.question"),
    r"\b(gross[ -]profits?|margins?|brutomarginaal\w*|brutokasum(it?|iga|ist)?|"
    r"(müügi)?(katet?|katte(ga|st|lt|d|id|protsenti?)?)|"
    r"how much ((do|did) we (earn|make)|have we earned|are we earning) (on|from))\b|"
    # Profit alone can mean the company's result. Look for a sales breakdown.
    r"^(?=.*\b(customers?|clients?|items?|products?|goods|salespeople|salespersons?)\b)"
    r".*\b(profitable|profitability|(most|least|highest|lowest|how much) profits?|profit (by|per|on)|"
    r"unprofitable|lo(se|sing|st) (us )?money|at a loss)\b|"
    r"^(?=.*\b(klien|kaup|kauba|artik|toode|toot|müügi))"
    r".*\b(kasum(it?)?|kasumlik\w*|kahjum(is|iga|it)|kahjumlik\w*|teeni(me|sime|nud))\b",
    _monthly_spec(ENTRIES[SALES]["spec"]["by"]["label"]))
# Give short searches exact matches. Search also scores "kate" as a prefix of "kategooria".
ENTRIES[GROSS_PROFIT]["answers_et"].append("Kui suur oli kate ja milline oli müügikatte protsent?")

_NOT_GROSS_PROFIT = re.compile(
    r"\b(profit (and|&|or) loss|p&l|net[ -](profit|margin)s?|budget\w*|commission\w*|bonus(es)?|"
    r"pages?|print(ing|outs?|ed)?|(left|right|bottom) margins?|interest|deposits?|"
    r"(per|by|on) invoices?|row by row|price lists?|sales quantit(y|ies)|minimum turnover)\b|"
    r"\b(fifo|(queued|actual|inventory) costs?)\b|kulujärjekor|laokulu|"  # Books' own report has that cost.
    r"kasumiaru|puhaskasum|eelarv|komisjonitasu|preemia|boonus|hinnakir|müügikogus|käive (on )?vähemalt|"
    r"\b((müügi)?arve(te|d)|arve (kaupa|lõikes|kohta)|rea kaupa)\b")


# The same verb can mean what customers buy from us or what we buy from suppliers.
_NOT_SALES = re.compile(r"\border|\bpurchas|\bsupplier|categor|kategoor|budget|eelarv|profit|kasum|\bvat\b|käibemaks|"
                        r"tellimus|tarnija|\bostu|ledger|reskontro|receipt|laekum|\btax\b")
_NOT_PURCHASES = re.compile(
    r"\b(customer|client|sales?|sell|sold|revenue|turnover|profit|order|owe|debt|unpaid|overdue|outstanding|"
    r"payable|payment|due\b|not (?:yet )?approved|approv(?!ed (?:purchase |supplier |vendor )?(?:bills?|invoices?)\b)|unapprov|on hold|pending|unconfirmed|vat\b|tax\b|budget|cheap|lowest price|"
    r"journal|statistics|history|ledger|invoice by invoice|invoice number|categor|classification|price|"
    r"from us\b|pay\b|paid\b|authori[sz])|"
    r"\b(klien|müü|käive|käibe|kasum|tasum|maksm|kinnit|heakskii|km\b|odav|soods|hin[dn]|meilt\b|arvenumb)|"
    r"tellimus|võl[ga]|tähta|käibemaks|eelarv|päevik|statistika|reskontro|nimekiri|tarnijaklass|klassifikatsioon")
_REPORT_NAMES = re.compile(r"\b(journal|statistics|history|invoice list)\b")
_PURCHASE_COMPARISON = re.compile(
    r"\b(monthly|months|month[ -](by|over|on)[ -]month|year[ -](over|on)[ -]year|last year|previous year|a year ago)\b|"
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


_HOW_TO = re.compile(
    r"\bhow (?:do|to|can|should|must)\b(?: (?:i|we|you|one))? (?:make|create|enter|add|write|register|change|copy|delete|confirm|turn|convert)\b|"
    r"\bkuidas\b.*\b(?:teha|teen|teeme|luua|loon|sisestada|sisestan|lisada|lisan|koostada|koostan|muuta|muudan|kustutada|kinnitada)\b")


# The words of our own instructions and of the find_report description: an AI that read them asks with them. Longest first.
_OWN_WORDS = sorted(((words, rid) for rid, several in {
    approval_answer.ID: "approvals; approval status; kooskõlastused",
    MONTH: "how a month went for the owner; month results",
    month_close.ID: "whether a month can be closed",
    what_to_pay.ID: "what to pay; what to pay suppliers; what to pay to suppliers; which bills to pay; supplier payment proposal; one payment draft ready to plan",
    payment_reminders.ID: "whom to remind about unpaid invoices; late payers, reminders; reminders",
    payment_habits.ID: "late payers",
    object_result.ID: "object result",
    supplier_overview.ID: "supplier table; table of up to 25 suppliers",
    customer_overview.ID: "customer table; table of up to 25 customers",
    item_overview.ID: "item in full; everything about one item; item table; table of up to 25 items",
    item_prices.ID: "item prices",
    ITEM_STOCK: "item history, why stock is wrong",
    "IN/item-history": "item history report; report called item history",
    postings.ID: "postings: account, text, amount; TRVc postings: account, text, amount",
    INVOICE_CHANGE: "why an invoice cannot be changed or un-confirmed; can't confirm/change",
    EINVOICES: "e-invoices to enter",
    receipt_invoices.ID: "received not invoiced",
    serial_numbers.EXPIRING: "serials, expiry; expiry",
    serial_numbers.ID: "serials",
    quotations.FOLLOW: "quotations",
    quotations.RESULTS: "accepted quotations",
    stocktaking.ID: "stocktaking; stocktaking differences",
}.items() for words in several.split("; ")), key=lambda one: -len(one[0]))


# What the person saved or did already, and how something is done, is another question.
_NOT_OWN = r"\b(where (can|do|does|is|are)|how (do|can|to)|saved|yesterday|last (week|month|year))\b"


def own_words(question, keywords):
    """The answer that our own texts describe with these words. Up to two words must be the whole question: "reminders" stands in many."""
    text = " ".join((question or keywords or "").casefold().replace("’", "'").split()).strip(" .?!")
    text = postings.without_search(text)
    if re.search(postings._TEXT, text) and postings.matches(text, ""):
        return postings.ID
    for role, contacts, report in ((supplier_overview, supplier_overview._SUPPLIERS, PURCHASES),
                                   (customer_overview, customer_overview._CUSTOMERS, SALES)):
        if (re.search(contacts, text) and (re.search(customer_overview._COMPARE, text) or re.search(role._TABLE, text))
                and customer_overview.other_period(text, contacts)):
            if any(re.search(topic, text) for topic in role._TOPICS[1:]) or re.search(r"\b(profit|margin|prices?)\b", text):
                return None
            return report
    return next((rid for words, rid in _OWN_WORDS
                 if text == words or len(words.split()) > 2 and not re.search(_NOT_OWN, text) and re.search(rf"(?<!\w){re.escape(words)}(?! attention)(?!\w)", text)), None)


def item_history(question, keywords):
    text = (question or keywords or "").casefold()
    if re.search(r"\b(?:item history report|report (?:called )?item history)\b", text):
        return False
    if re.search(r"\b(?:item history|stock history (?:of|for) items?|artikli(?:te)? (?:(?!\w*(?:hin[dn]|müü))\S+ ){0,6}(?:lao)?ajalugu|"
                 r"tuotehistoria|artikula vēsture|prekės istorija|artikkelhistorikk|artikelhistorik)\b", text):
        return True
    elsewhere = re.search(stock_answers._ELSEWHERE, text)
    if not elsewhere and re.search(rf"\b(?:{stock_answers._HAPPENED})\b", text):
        return True
    item = re.search(r"\b(?:(?:item|article|product)s?|artikli(?:te)?|toote|toodete|tuotteen|tuotteiden|artikul[au]|prek(?:ės|ių)|artikkel(?:en)?|artiklene|artikel(?:n)?|artiklarna)\b", text)
    if item and not re.search(stock_answers._MONEY, text) and re.search(r"\b(?:movements (?:of|for)|liikumis\w*)\b", text):
        return True
    if item and re.search(r"\b(?:stock movements?|laoliikumis\w*|laokan(?:nete|deid|ded)|varastotapahtum\w*|krājumu kustīb\w*|"
                          r"atsargų judėjim\w*|lagerbevegels\w*|lagerrörels\w*)\b", text):
        return True
    # A stock value or account difference is a ledger question.
    if re.search(r"\b(?:stock (?:value|account|valuation)|laoväärtus|laokonto)\b", text):
        return False
    stock = re.search(r"\b(?:stock|laoseis|varastosaldo|atlikums|likutis|(?:lager)?beholdningen|lagersaldot)\b", text)
    if not stock:
        return False
    if re.search(r"\b(?:documents?|dokument\w*|asiakirj\w*|tositte\w*|bilag\w*|underlag\w*)\b", text) and re.search(
            r"\b(?:differs? from|different from|does(?:n't| not) match|erine\w*|ei klapi|eroaa|poikkeaa|atšķiras|nesakrīt|"
            r"skiriasi|nesutampa|avviker|stemmer ikke|skiljer|stämmer inte)\b", text):
        return True
    return (text.strip(" .?!") in ("why stock is wrong", "why is the stock wrong")
            or bool(item and re.search(r"\b(?:wrong|incorrect|vale|väärä|nepareizs|neteisingas|feil|fel)\b", text)))


# Books prints the goods rows. Only the register answer has complete document lists.
SEVERAL_ORDERS = re.compile(
    r"^(?!.*(?:\bpurchase|ostutellimus|\b(?:service|work|production) orders?\b|\b(?:create|make|change|confirm|loo|muuda|kinnita)\b))"
    r".*(?:\borders?\b|\b(?:müügi)?tellimus\w*)\D{0,12}\d+\s*(?:-|–|:|,|\bto\b|\bkuni\b|\band\b|\bja\b)\s*\d+", re.I | re.S)


def matches(rid, question, keywords):
    """Generic words like stock or invoices alone must not displace a catalogue report."""
    if rid == own_words(question, keywords):
        return True
    question, keywords = postings.without_search(question), postings.without_search(keywords)
    if rid != today.ID and question and today.matches(question, ""):
        return False            # the AI's keywords name one topic, the person asked for all of them
    if rid != month_close.ID and question and month_close.matches(question, ""):
        return False            # the same: the check before closing a month names the VAT, the ledgers and the late entries
    if rid != item_overview.ID and question and item_overview.matches(question, "") and not item_history(question, keywords):
        return False            # the same: everything about one item names its stock, orders and prices
    numbered_orders = rid == ORDER_STATUS and SEVERAL_ORDERS.search(question or "")
    if rid != customer_overview.ID and not numbered_orders and question and customer_overview.matches(question, ""):
        return False
    if rid == GROSS_PROFIT and object_result.matches(question, keywords):
        return False
    if rid in (approval_answer.ID, bills_to_confirm.ID) and re.search(
            r"\bapproval from me\b", question or keywords or "", re.I):
        return rid == approval_answer.ID
    if rid == approval_answer.ID and bills_to_confirm.matches(question or keywords, ""):
        return False            # "Which bills can I approve?" asks for the purchase invoice list.
    if rid == item_prices.ID and (new_sales_prices.matches(question, keywords) or purchase_rises.matches(question, keywords)
                                 or any(re.search(ENTRIES[PRICES]["keywords"], s.casefold()) for s in (question, keywords) if s)):
        return False
    if rid in (purchase_rises.ID, GROSS_PROFIT, PRICES) and new_sales_prices.matches(question, keywords):
        return False            # "new prices with a margin of 30 %" asks for prices
    if rid in (stocktaking.ID, item_overview.ID) and item_history(question, keywords):
        return False
    if rid in _CLOSE:
        return _CLOSE[rid].matches(question, keywords)
    if rid in _QUOTATIONS:
        return quotations.matches(rid, question, keywords)
    if rid == YEAR and year_check.rate_question(question, keywords):
        return True
    if rid in _WAITING:
        return _WAITING[rid].matches(question, keywords)
    if rid == ORDER_STATUS:
        if any(_CLOSE[other].matches(question, keywords) for other in (CONFIRM, INVOICE_CHANGE, DELIVER, GOODS_WAY, orders_to_invoice.ID)):
            return False
        text = f"{question or ''} {keywords or ''}".casefold()
        if matches(ORDERS, question, keywords) or re.search(
                r"\b(value|amount|worth|summa|väärtus|purchas|supplier|vendor|shortage|buy|how (do|to|can)|where (can|do)|customers? (without|not)|"
                r"customers?.*(no invoice|not .*invoiced)|as of\b|unconfirmed orders?|orders? (are |is )?unconfirmed|"
                r"order confirmation|(?:service|work|production) orders?\b|ostu|tarnija|puudujää|osta\b|kuidas|kus saab|trüki|"
                r"seisuga|kinnitamata|kinnitus)", text):
            return False
        if numbered_orders:
            return True
        if re.search(r"\bkliend.*arve", text):
            return False
        if re.search(r"\b(orders|(?:müügi)?tellimus\w+)\b", text) and re.search(
                r"\b(deliveries|delivery|invoices?|unpaid|lähetus\w*|arve[di]\w*|tasumata)\b", text):
            return True
        # A numbered order can name a customer such as Northern Stock or Laomaja.
        if re.search(r"\b(stock|lao)", text) and not re.search(
                r"\b(order|(?:müügi)?tellimus)\s+\d+\b.*\b(for|customer|klient|kliendile)\s+.*\b(stock|lao)", text):
            return False
    if rid == ORDERS and _HOW_TO.search((question or keywords or "").casefold()):
        return False            # product help, whatever the AI's own keywords say
    if rid in (ITEM_STOCK, UNCONFIRMED_STOCK):
        if item_history(question, keywords):
            return rid == ITEM_STOCK
        return stock_answers.matches(rid == ITEM_STOCK, question, keywords)
    if rid == MONTH:
        return month_overview.matches(question, keywords)
    if rid == YEAR and re.search(
            r"\b(closing entr|annual report|how (do|can|to)|where (do|can|is)|what changed|balance sheet|sales|orders|report|budget|vacation|payroll|salar|wages|"
            r"lõpukanne|aastaaruan|kuidas|menüü|bilans|mis muutu|aruan|tellimus|eelarv|puhkus|palk|palga|töötasu)", f"{question} {keywords}".casefold()):
        return False
    if rid in (SALES, PURCHASES, GROSS_PROFIT):
        text = f"{question or ''} {keywords or ''}".casefold()
        if (re.search(ENTRIES[GROSS_PROFIT]["keywords"], text)
                and not _NOT_GROSS_PROFIT.search(text) and not re.search(ENTRIES[PRICES]["keywords"], text)):
            return rid == GROSS_PROFIT
        if rid == GROSS_PROFIT:
            return False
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
_INVOICES = "InvDate OKFlag Invalid"
_MONTHLY_BY = {SALES: ("month", "customer", "item_group", "item", "salesperson"),
               PURCHASES: ("month", "supplier", "item_group", "item", "account")}
_MONTHLY_BY[GROSS_PROFIT] = _MONTHLY_BY[SALES]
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
    ORDERS: {"INVc": "Code Name ItemType Terminated", "ORVc": "SerNr OrdDate Closed OKFlag OSFlag CustCode Reserved PlanShip PlanShipDate",
             "POVc": "SerNr Closed OKFlag OSFlag PlanShip PlanShipDate", "ItemStatusVc": _STATUS},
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
    if rid in _WAITING:
        return
    if rid == ORDER_STATUS:
        yield order_status.source(spec)
        return
    if rid in (YEAR, ITEM_STOCK, UNCONFIRMED_STOCK) or rid in _CLOSE or rid in _QUOTATIONS:
        return  # Each read is optional. Name unavailable registers in the answer.
    if rid == LEDGER:
        yield from ledger_check.sources(spec)
        return
    if rid == MONTH:
        # Discovery and preflight require only sales. Other sources can fail separately.
        yield "IVVc", _SALES_FIELDS.split(), []
        return
    if rid in _MONTHLY_BY:
        by = spec.get("by", "month")
        items = by in ("item", "item_group")
        if rid == PURCHASES:
            yield "VIVc", _PURCHASE_FIELDS.split(), ["stp", "ovst", "AccNumber", "Sum", "Item"]
        else:
            head = _SALES_FIELDS.split()
            if by in ("customer", "salesperson"):
                head.append("CustCode" if by == "customer" else "SalesMan")
            lines = ["ArtCode", "Sum", "VATCode"] if items else []
            if rid == GROSS_PROFIT:
                head.append("TotGP")
                if items:
                    lines.extend(["rowGP", "BasePrice", "stp", "MotherArtCode"])
            yield "IVVc", head, lines
        if by in ("customer", "supplier"):
            yield "CUVc", ["Code", "Name"], []
        if by == "account":
            yield "AccVc", ["AccNumber", "Comment"], []
        if items:
            yield "INVc", ["Code", "Name" if by == "item" else "Group"], []
            if by == "item_group":
                yield "ITVc", ["Code", "Comment"], []
            if rid in (SALES, GROSS_PROFIT):
                yield "VATCodeBlock", ["VATCode", "IncVatpr", "ExVatpr", "ValidFrom", "ValidUntil"], []
        if rid in (SALES, GROSS_PROFIT):
            yield "BaseCurBlock", ["BaseCur1"], []
        return
    split = rid == ORDERS and _per_warehouse(spec)
    for reg, header in _SOURCES[rid].items():
        if reg == "ActVc" and not reports._typed(spec.get("flags[1]"), "boolean"):
            continue
        lines = ""
        if reg in ("ORVc", "POVc"):
            lines = _LINES
            if split or reg == "ORVc":
                header += " Location"
            if reg == "ORVc":
                lines += " Shipd1 PlanShipRow PlanShipRowDate Location"
            else:
                lines += " Shipd1 PlanShipRow" + (" OrdNr" if "until" in spec else "")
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


def _listing(session, reg, fields, *, unchecked=None):
    for attempt in range(2):
        declared = register_fields.declared_for_read(session, reg)
        if declared is None:
            if unchecked is not None:
                unchecked.update(fields)
            return None
        refused = records._not_declared(reg, declared, fields)
        if not refused or attempt or not register_fields.refresh(session):
            return refused


def period_help(doc, given):
    """Direct the caller to the date choices available for this request."""
    spec = doc["spec"]
    dates = {"sStartDate", "sEndDate", "month", "months", "from", "to", "until", "date", "since",
             "filed", "year", "previous_year", "against", "days", "weeks", "period", "old"}
    fields = [name for name, field in spec.items() if name in dates or field.get("type") == "date"]
    if not fields or (doc["id"] == ITEM_STOCK and given.get("history") != "yes"):
        return "This answer has no period selection. Leave periods out."
    choices = ", ".join("spec." + name for name in fields)
    if "by" in spec:
        choices += " with by=month"
    help_text = f"Leave periods out and choose the applicable fields from {choices}."
    if doc["id"] == object_result.ID and "months" in spec:
        help_text += " For several months, use spec.months with 2 to 12 distinct YYYY-MM values. Excel is available."
    return help_text


def check_spec(doc, spec, language="en"):
    prefix = "cmp.purchases.spec." if doc["id"] == PURCHASES else "cmp.spec."
    reports.check_given(doc, spec)
    if doc["id"] in (CARD_GAPS, contracts_due.ID):
        return _CLOSE[doc["id"]].check_spec(spec, language)
    if doc["id"] in _CLOSE:
        return _CLOSE[doc["id"]].check_spec(spec, language, date.today())
    if doc["id"] in _QUOTATIONS:
        return quotations.check_spec(doc["id"], spec, language, date.today())
    if doc["id"] in _WAITING:
        return _WAITING[doc["id"]].check_spec(spec, language)
    if doc["id"] == ORDER_STATUS:
        return order_status.check_spec(spec, language, date.today())
    if doc["id"] in (ITEM_STOCK, UNCONFIRMED_STOCK):
        return stock_answers.check_spec(doc["id"] == ITEM_STOCK, spec, language)
    if doc["id"] == YEAR:
        return year_check.check_spec(spec, language)
    if doc["id"] == LEDGER:
        return ledger_check.check_spec(spec, language, date.today())
    if doc["id"] == MONTH:
        month_overview.periods(spec, date.today(), language)
    if doc["id"] == ORDERS:
        buy_for_orders.check_spec(spec, language)
        split = str(spec.get("per_warehouse", False)).strip().lower()
        if split not in ("yes", "no", "true", "false", "1", "0", "on", "off"):
            raise reports.SpecError(say(language, "cmp.spec.per_warehouse"))
        if "warehouse" in spec and (not isinstance(spec["warehouse"], str) or not spec["warehouse"].strip()):
            raise reports.SpecError(say(language, "cmp.spec.warehouse"))
    if "sStartDate" in doc["spec"]:
        for name in _PERIOD:
            value = spec.get(name)
            if not isinstance(value, str) or not dates.is_iso_day(value):
                raise reports.SpecError(say(language, prefix + "date", name=name))
            try:
                date.fromisoformat(value)
            except ValueError:
                raise reports.SpecError(say(language, prefix + "invalid", name=name)) from None
        if spec["sStartDate"] > spec["sEndDate"]:
            raise reports.SpecError(say(language, prefix + "order"))
    if doc["id"] in _MONTHLY_BY:
        choices = _MONTHLY_BY[doc["id"]]
        start, end = (date.fromisoformat(spec[k]) for k in _PERIOD)
        if (end.year - start.year) * 12 + end.month - start.month >= 12:
            raise reports.SpecError(say(language, prefix + "months"))
        if spec.get("by", "month") not in choices:
            raise reports.SpecError(say(language, prefix + "by", choices=", ".join(choices)))
        previous = str(spec.get("previous_year", True)).strip().lower()
        if previous not in ("yes", "no", "true", "false", "1", "0", "on", "off"):
            raise reports.SpecError(say(language, prefix + "previous"))
        if start.year == 1 and _previous(spec):
            raise reports.SpecError(say(language, prefix + "year"))


class _Reader(records._PageReads):
    """Reject an error or substituted range even on the first or an empty page."""

    pages = 0
    check_company_access = False
    denied_registers = frozenset()
    # For an answer made of several ready answers (today.py): the replies that its parts share, no extras that take long,
    # and what a part says about itself: a read without the right, what it could not read, what it cut.
    # unsure: all was read, but this was not compared (a sentence in the person's language). Only the month close check looks at it.
    # shared: the fields of the reads that the parts have in common, when they are not those of today.py.
    kept, shared, brief, denied, unread, cut, unsure = None, today._SHARED, False, False, (), False, ""
    # common, wanted: what several items of one answer share, and their codes (stock_answers.once).
    common, wanted = None, ()

    def _same(self, path, params):
        """The name of a reply that the parts share. A part asks for the fields of all of them, so one read is enough."""
        if self.kept is not None and "fields" in params:
            params["fields"] = today.shared_fields(self.session, path[1:], params.get("sort", ""), params["fields"], self.shared)
        return (path, *sorted((k, str(v)) for k, v in params.items() if k != "timeout"))

    def holds(self, path, **params):
        return bool(self.kept) and self._same(path, params) in self.kept

    def rest_get(self, path, **params):
        same = self._same(path, params)
        if self.kept and same in self.kept:
            self.last_status = 200
            return replace(self.kept[same], seconds=0.0)        # the pages after it are timed by the last read
        self.last_status = None
        reply = super().rest_get(path, **params)
        self.last_status = reply.status
        if reply.status in (401, 403):
            self.denied = True
            self.denied_registers |= {path[1:]}
            if self.check_company_access and b"no access to company" in reply.body.lower():
                raise erp.CompanyAccessError(self.session.company)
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
        if self.kept is not None and len(reply.body) + sum(len(r.body) for r in self.kept.values()) <= today.KEPT_BYTES:
            self.kept[same] = reply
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


def _narrower(rid, reg, spec, language, prior, reason):
    if rid in _WAITING:
        return ""
    if rid == ORDER_STATUS:
        return "" if "order" in spec else say(language, "cmp.order.narrow")
    if rid in (ITEM_STOCK, UNCONFIRMED_STOCK):
        return ""
    if rid in (LEDGER, YEAR):
        return ""
    if rid == MONTH:
        return ""  # The overview has a fixed span.
    if reg in ("IVVc", "VIVc"):
        if reason == "key" or spec["sStartDate"] == spec["sEndDate"]:
            if prior:
                return say(language, "cmp.advice.omit")
            return ""
        if prior:
            return say(language, "cmp.advice.shorten_or_omit")
        return say(language, "cmp.advice.shorten")
    if rid in _MONTHLY_BY and reg in ("INVc", "CUVc", "ITVc", "AccVc"):
        return say(language, "cmp.advice.month")
    if rid == ORDERS and reg in ("INVc", "ItemStatusVc") and not _code(spec):
        return say(language, "cmp.advice.item")
    if reg == "PLVc" and not _code(spec):
        return say(language, "cmp.advice.price_list")
    return ""


def _in_time(rid, spec, language):
    """What makes this comparison shorter when the time ran out, whatever register came last."""
    reg = {ORDERS: "INVc", PRICES: "PLVc"}.get(rid, "IVVc")
    return _narrower(rid, reg, spec, language, rid in _MONTHLY_BY and _previous(spec), "time")


def _incomplete(reg, count, key, language, *, limit=None, lines=False, slow=False, pages=0, advice=""):
    at = f" ({key})" if key else ""
    if limit is not None:
        why = plural(language, "cmp.limit.lines" if lines else "cmp.limit.records", limit,
                     grouped=True, reg=reg, at=at)
        if advice:
            why += " " + advice
    elif slow and pages > 1:
        why = say(language, "cmp.timeout", reg=reg)
        if advice:
            why += " " + advice
    elif slow:
        why = say(language, "cmp.slow")
    else:
        why = plural(language, "cmp.incomplete", count, reg=reg, at=at)
    return {"error": "comparison_incomplete", "register": reg, "records_read": count,
            "stopped_at": key, "why": why}


# OSFlag is Books' own mark of an open order. These say that goods are still to come, and Books sorts by them too.
_UNDELIVERED = {"ORVc": "ShipFlag", "POVc": "PUFlag"}
_ORDER_DATE = {"ORVc": "OrdDate", "POVc": "TransDate"}


def _read(reader, rid, reg, head, lines, spec, language, *, period=None, record_cap=None, filters=None):
    sort, limit = head[0], LIMIT_WITH_LINES if lines else LIMIT
    limit = record_cap or limit
    cap = min(records.READ_CAP, PAGE_WITH_LINES) if lines else records.READ_CAP
    span = period or _card_span(rid, reg, spec)
    if sort in ("InvDate", "TransDate"):
        span = period or spec["sStartDate"] + ":" + spec["sEndDate"]
    params = dict(sort=sort, fields=",".join(head + lines))
    # A lookup by order number includes closed orders too.
    if rid != ORDER_STATUS or reg != "ORVc" or "order" not in spec:
        params.update(_filter(reg, spec) if filters is None else filters)
    if span:
        params["range"] = span
    done, room = [], LINE_LIMIT         # complete records of the small pages, and the lines that may still come
    try:
        if reg.endswith("Block"):
            reply = reader.rest_get("/" + reg, timeout=records.TIMEOUT, fields=params["fields"])
            if reader.remaining() <= 0 or len(records.list_records(reply.body, reg)) > 1:
                return _incomplete(reg, 0, None, language, slow=reader.remaining() <= 0, pages=reader.pages)
            return privacy.mask_private_keys(records.list_lines(reply.body, reg))[0]
        while True:
            params["limit"] = cap + 1
            first = reader.rest_get("/" + reg, timeout=records.TIMEOUT, **params)
            # A non-empty order line location overrides the header. Other header fields stay protected.
            page = records._read_on(reader, reg, params, first, sort, span, cap,
                                    None, bool(lines), set(head) - set(lines), max_records=limit - len(done),
                                    max_lines=room if lines else None)
            if page["why"] == "key" and cap == records.READ_CAP and sort in ("OSFlag", _UNDELIVERED.get(reg)):
                # Restart once by date, keeping the open, closed and customer filters and the same deadline.
                del first, page
                params["filter." + sort] = params.pop("range")
                sort, span = _ORDER_DATE[reg], ""
                params["sort"] = sort
                if sort not in head:            # the pages follow this field
                    params["fields"] += "," + sort
                continue
            if page["why"] != "key" or cap == records.READ_CAP:
                break
            # One key filled the small page. Go on once from that key with full pages, under the same deadline.
            if page["kept"]:
                done = page["records"][:page["kept"]]
                room -= sum(map(len, done))
                span = params["range"] = f"{page['stopped_at']}:{records._span_end(span)}"
            del first, page
            cap = records.READ_CAP
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except (OSError, erp.HTTPException, erp.ErpError) as exc:
        return _incomplete(reg, 0, None, language, slow=isinstance(getattr(exc, "reason", exc), TimeoutError),
                           pages=reader.pages, advice=_in_time(rid, spec, language))
    page["records"], page["kept"] = done + page["records"], len(done) + page["kept"]
    if record_cap and (page["why"] in ("limit", "key", "lines") or page["kept"] > limit):
        return None
    if page["why"] or page["kept"] > limit or reader.remaining() <= 0:
        reason = page["why"]
        bound = {"lines": LINE_LIMIT, "key": cap, "limit": limit}.get(reason, limit if page["kept"] > limit else None)
        advice = _narrower(rid, reg, spec, language, period, reason) if bound else _in_time(rid, spec, language)
        at = None if sort in ("OSFlag", _UNDELIVERED.get(reg)) else page["stopped_at"]       # a mark names no place
        failure = _incomplete(reg, min(page["kept"], limit), at, language,
                              limit=bound, lines=reason == "lines", pages=reader.pages, advice=advice,
                              slow=reason in ("timeout", "time") or reader.remaining() <= 0)
        if rid == MONTH and bound and period:
            months = dict.fromkeys(day[:7] for day in period.split(":"))
            failure["why"] = " – ".join(months) + ". " + failure["why"]
        return failure
    if not page["records"] and head[0] == "OSFlag" and period == "1":
        # Imported orders can lack the mark. A finished order lacks it too and is seldom ticked as closed, so ask only for
        # the orders with goods still to deliver.
        return _read(reader, rid, reg, [_UNDELIVERED[reg], *head], lines, spec, language, period="0",
                     record_cap=record_cap, filters=filters)
    return privacy.mask_private_keys(page["records"])[0]


def _still_open(read, reg, head):
    """The open orders with goods still to come, by number. Finished orders are seldom ticked as closed: all that are not
    closed can be the whole history. read(fields, period, filters) gives a list, or what it says when it could not read."""
    fields = ["OSFlag", *(f for f in head if f != "OSFlag")]
    rows = read(fields, "1", {"filter.Closed": "0"})
    if isinstance(rows, list) and any(r[0].get("OSFlag") == "1" for r in rows):
        # The mark compares the totals of an order: too much of one item hides what is missing of another.
        more = read([_UNDELIVERED[reg], *fields], "0", {"filter.Closed": "0", "filter.OSFlag": "0"})
        if not isinstance(more, list):
            return more
        rows = rows + more
    # Once each: the mark can change between the two reads.
    return [r for _, r in sorted({int(r[0].get("SerNr", 0)): r for r in rows}.items())] if isinstance(rows, list) else rows


# The blind test of 2026-12-25: this answer lists items, and the AI looked for the orders and the arrival dates in 14 more calls.
AFTER = {ORDERS: f"These rows are items. One row for each open order, with what can go out today and what is missing: "
                 f"run_report {DELIVER}. When the missing goods arrive, and who waits: run_report {GOODS_WAY}.",
         purchase_rises.ID: f"New sales prices that keep the margin, with ready plan calls: run_report {new_sales_prices.ID}."}


class _TooMany(Exception):
    """One code has more records than one page holds."""


def _cards(reader, reg, fields, codes, language, advice="", filters=None):
    """The records of these codes only. A company can have 275,000 item cards and open orders for 40 of them."""
    try:
        if (reg, fields[0]) in (("PIVc", "ItemCode"), ("PLVc", "ArtCode")) and len(codes) == 1 and not filters:
            rows, _ = stock_answers._filtered(reader, reg, fields, next(iter(codes)), None, range_only=True)
        else:
            rows = _needed(reader, reg, fields, codes, filters or {})
    except (erp.RestApiNotAllowed, erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
        raise
    except _TooMany as exc:
        return _incomplete(reg, 0, str(exc), language)
    except (OSError, erp.HTTPException, erp.ErpError) as exc:
        return _incomplete(reg, 0, None, language, slow=isinstance(getattr(exc, "reason", exc), TimeoutError),
                           pages=reader.pages, advice=advice)
    return _incomplete(reg, 0, None, language, slow=True, pages=reader.pages, advice=advice) if rows is None else rows


def _needed(reader, reg, fields, codes, filters):
    """None: the time ran out. A few codes are asked for one by one. For more, one page comes first: it is the
    whole register for most companies."""
    wanted = {code.casefold(): code for code in codes if code}
    if not wanted:
        return []

    def page(span=None, most=records.READ_CAP):
        reply = reader.rest_get("/" + reg, sort="Code", fields=",".join(fields), limit=most + 1,
                                timeout=records.TIMEOUT, **filters, **({"range": span} if span else {}))
        return privacy.mask_private_keys(records.list_records(reply.body, reg))[0], getattr(reply, "seconds", 0) or 0

    plain = not any(map(_ODD_CODE.search, wanted))
    single, few = plain and len(wanted) <= FEW_CARDS, plain and len(wanted) <= min(SOME_CARDS, EXACT_CARDS)
    if reader.holds("/" + reg, sort="Code", fields=",".join(fields), limit=records.READ_CAP + 1, **filters):
        single = few = False            # another part of the answer has read the first page: it costs nothing
    rows, seconds = ([], 0) if single else page(most=min(LOOK, records.READ_CAP)) if few else page()
    single = single or few and len(rows) > min(LOOK, records.READ_CAP)
    if single or plain and len(rows) > records.READ_CAP and len(wanted) <= EXACT_CARDS:
        rows = []
        for code in sorted(wanted.values()):
            if reader.remaining() <= 0:
                return None
            rows += page(f"{code}:{code}")[0]
            if len(rows) > records.READ_CAP and sum(r.get("Code", "").casefold() == code.casefold() for r in rows) > records.READ_CAP:
                raise _TooMany(code)
        return [r for r in rows if r.get("Code", "").casefold() in wanted]
    kept = []
    while len(rows) > records.READ_CAP:
        # A code with a colon or a comma cannot start a range: go back to the last one that can.
        last = next((r["Code"] for r in reversed(rows) if r.get("Code") and not _ODD_CODE.search(r["Code"])), "")
        if not last or last == rows[0].get("Code"):
            raise _TooMany(rows[-1].get("Code", ""))
        if reader.remaining() <= seconds:
            return None
        # The next page starts at the last code again and reads all its records.
        start = next(i for i, r in enumerate(rows) if r.get("Code") == last)
        kept += [r for r in rows[:start] if r.get("Code", "").casefold() in wanted]
        rows, seconds = page(last + ":")
    if reader.remaining() <= 0:
        return None
    return kept + [r for r in rows if r.get("Code", "").casefold() in wanted]


def _valuation(stock, session, reader, *, exact=False):
    """{item code: [quantity, value]}. The register decides what is in stock; this only adds the value."""
    result = reports.run(stock, session, {"flags[18]": 1}, raw=True, timeout=min(60, reader.remaining()))
    if exact and "error" in result:
        return result
    valued = defaultdict(lambda: [0, 0])
    for row in result.get("records", []):
        if len(row) < 6:
            continue
        item, _, _, qty, _, value = list(row.values())[:6]
        qty, value = reports._as_number(qty), reports._as_number(value)
        if item and qty is not None and value is not None:
            total = valued[_spaces(item)]         # the report prints several spaces as one
            total[0] += qty
            total[1] += Decimal(str(value)) if exact else value
    if exact and not valued and result.get("records"):
        return {"error": "unavailable"}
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


_TITLES = {ORDER_STATUS: "cmp.order.title", STOCK: "cmp.stock.title", PRICES: "cmp.prices.title",
           **{rid: mod.PREFIX + "title" for rid, mod in _WAITING.items()},
           CUSTOMERS: "cmp.customers.title",
           GROSS_PROFIT: "cmp.gp.title", LEDGER: "cmp.ledger.title", YEAR: "cmp.year.title",
           ORDERS: "cmp.orders.title", SALES: "cmp.sales.title", PURCHASES: "cmp.purchases.title"}
_COLUMNS = {
    MONTH: ("measure", "change", "change_percent"),
    STOCK: ("item", "name", "unit", "stock", "value", "closed"),
    PRICES: ("price_list", "item", "name", "customer", "price", "cost", "difference", "includes_vat"),
    CUSTOMERS: ("customer", "customer_name", "created", "unconfirmed_invoice"),
    ORDERS: ("item", "name", "deliver", "unconfirmed", "stock", "short", "on_order", "planned", "buy", "orders"),
}


def _headings(rid, language, *, split=False, monthly=True, previous=False, months=()):
    if rid in _CLOSE:
        return _CLOSE[rid].headings(language, split)
    if rid in _QUOTATIONS:
        return quotations.headings(rid, language, split)
    if rid in _WAITING:
        return _WAITING[rid].headings(language, split)
    if rid == ORDER_STATUS:
        return order_status.headings(language, split)
    if rid in (ITEM_STOCK, UNCONFIRMED_STOCK):
        return stock_answers.headings(rid == ITEM_STOCK, language, split)
    if rid == YEAR:
        return year_check.headings(language)
    if rid == LEDGER:
        return ledger_check.headings(language)
    if rid == GROSS_PROFIT:
        keys = ["month"] if monthly else ["code", "name"]
        keys.extend(["sales", "gp_cost", "profit", "margin"])
        if previous:
            keys.extend(["last_profit", "last_margin", "profit_change" if monthly else "change"])
    elif rid in _MONTHLY_BY:
        keys = ["month", "sales" if rid == SALES else "purchases"] if monthly else ["code", "name", "total"]
        if previous:
            keys.extend(["last_month" if monthly else "last_period", "change", "change_percent"])
    else:
        keys = list(_COLUMNS[rid])
        if split:
            keys.insert(2, "warehouse")
            keys.insert(-2, "free")
    headings = [say(language, "cmp.column." + key) for key in keys]
    if rid == ORDERS:
        headings.extend(buy_for_orders.headings(language))
    if not monthly and rid != GROSS_PROFIT:
        headings[2:2] = months
    return headings


def _month_rows(rid, spec):
    return spec.get("by", "month") == "month" or (rid == GROSS_PROFIT and bool(_code(spec)))


def resolve_columns(rid, spec, language, select, where, sums, group_by):
    """Resolve English aliases once for both the answer and its workbook. Month codes are literal."""
    if not (select or where or sums or group_by):
        return select, where, sums, group_by
    split = order_status.single(spec) if rid == ORDER_STATUS else rid == ORDERS and _per_warehouse(spec)
    options = dict(split=split, monthly=_month_rows(rid, spec), previous=rid in _MONTHLY_BY and _previous(spec))
    if rid in _CLOSE or rid in _QUOTATIONS or rid == ITEM_STOCK:
        options["split"] = spec
    if rid == PAYMENTS:
        options["split"] = spec.get("side") == "suppliers"
    printed = _headings(rid, language, **options)
    english = _headings(rid, "en", **options)
    if rid == ITEM_STOCK and spec.get("history") == "yes" and item_movements.several(spec):
        # A literal code containing commas can still win after the column names are resolved.
        printed += item_movements.headings(language, {})
        english += item_movements.headings("en", {})
    aliases = {en: local for en, local in zip(english, printed) if en not in printed}
    if rid == stocktaking.ID:
        aliases["Books quantity"] = printed[4]
    for asked, ours in (("Item", "Item code"), ("Item code", "Item")):       # the AI takes the name from another answer
        if ours in english and asked not in english and asked not in printed:
            aliases[asked] = printed[english.index(ours)]

    def column(name):
        return aliases.get(name, name)

    return (select and [column(name) for name in select],
            where and {column(name): value for name, value in where.items()},
            sums and [column(name) for name in sums], reports.group_columns(group_by, printed, aliases))


def excel_spec(rid, field, value, language):
    """Localise comparison options in the workbook. Keep codes and the AI's run card intact."""
    if rid in _CLOSE:
        return _CLOSE[rid].excel_spec(field, value, language)
    if rid in _QUOTATIONS:
        return quotations.excel_spec(field, value, language)
    if rid in _WAITING:
        if field == "side":
            value = say(language, "cmp.wait." + value)
        return say(language, _WAITING[rid].PREFIX + "spec." + field), value
    if rid == ORDER_STATUS:
        if isinstance(value, list):
            value = ", ".join(map(str, value))
        return say(language, "cmp.order.spec." + field), reports._typed(value, "boolean") if field == "late" else value
    if rid == ITEM_STOCK and field in _PERIOD:
        return say(language, "cmp.moves." + field), value
    if rid in (ITEM_STOCK, UNCONFIRMED_STOCK):
        return stock_answers.excel_spec(field, value, language)
    if rid == YEAR:
        return say(language, "cmp.year.date"), value
    if rid == LEDGER:
        return ledger_check.excel_spec(field, value, language)
    if rid == ORDERS and field in buy_for_orders.LABELS:
        return say(language, buy_for_orders.LABELS[field]), value
    label = {"flags[1]": "activities"}.get(field, field)
    if field == "f1":
        label = {ORDERS: "item_code", PRICES: "price_list"}.get(rid, field)
    elif field == "by":
        prefix = "cmp.column." if value in ("month", "item", "customer") else "cmp.excel."
        value = say(language, prefix + value)
    elif field in ("previous_year", "per_warehouse", "flags[1]"):
        value = reports._typed(value, "boolean")
    return say(language, "cmp.excel." + label), value


def _waiting(reader, rid, spec, language, hr_gate):
    failures = reader.unread = {}

    def read(reg, fields, span="", lines="", *, exists=False):
        head, matrix = fields.split(), lines.split()
        names = head + matrix
        reason = "unread"
        if reg in failures:
            return None
        try:
            if reader.remaining() > 0 and not (hr_gate(register=reg) or records._read_refusal(reg, head[0], names)
                                                or _listing(reader.session, reg, names)):
                if exists:
                    reply = reader.rest_get("/" + reg, sort=head[0], fields=",".join(names), limit=1,
                                            timeout=records.TIMEOUT)
                    result = records.list_records(reply.body, reg)
                else:
                    result = _read(reader, rid, reg, head, matrix, {}, language, period=span, record_cap=records.READ_CAP)
                if isinstance(result, list) and reader.remaining() > 0:
                    return result
                if result is None:
                    reason = "cap"
        except (erp.SignInAgain, erp.CompanyAccessError, control.Stopped):
            raise
        except (OSError, erp.HTTPException, erp.ErpError):
            pass
        if reader.remaining() <= 0:
            reason = "time"
        failures[reg] = say(language, "cmp.wait." + reason, source=say(language, "cmp.wait." + reg))

    today = date.today()
    table, notes = _WAITING[rid].run(read, spec, language, today)
    reader.unsure = getattr(read, "unsure", ())           # e-invoices: (date, number)
    if failures:
        notes[:0] = failures.values()
    notes.append(say(language, "cmp.wait.read", day=year_check._show(today.isoformat()),
                     time=datetime.now().strftime("%H:%M")))
    headings = _headings(rid, language, split=spec.get("side") == "suppliers")
    return headings, [dict(zip(headings, map(ledger_check._printed, row))) for row in table], notes


def run(doc, session, spec, select, where, sums, group_by, max_rows, language, hr_gate, **options):
    answer = _table_run(doc, session, spec, select, where, sums, group_by, max_rows, language, hr_gate, **options)
    # The last two make their own sentences after the filter.
    if (where and answer.get("notes") and doc["id"] not in (CUSTOMERS, GROSS_PROFIT)
            and answer.get("row_count_before_where", 0) > answer.get("row_count_total", 0)):
        answer["notes"].insert(0 if answer["row_count_total"] else 1, say(language, "cmp.filtered"))     # "No rows" stays first
    if doc["id"] == ORDERS:
        buy_for_orders.fit_notes(answer, language)
    return answer


def _table_run(doc, session, spec, select, where, sums, group_by, max_rows, language, hr_gate, *,
         full_table=False, report_offered=None):
    rid = doc["id"]
    monthly = rid in _MONTHLY_BY
    profit = _GrossProfit() if rid == GROSS_PROFIT else None
    remaining = erp.desktop_read_remaining.get()
    reader = _Reader(session, records._now(), seconds=remaining() if remaining else SECONDS)
    token = erp.desktop_read_remaining.set(reader.remaining)
    try:
        history = rid == ITEM_STOCK and spec.get("history") == "yes"
        if rid in (ITEM_STOCK, UNCONFIRMED_STOCK) and not history:
            answer = stock_answers.run(reader, rid, spec, language, hr_gate, select, where, sums, group_by,
                                       max_rows, full_table)
            if rid != ITEM_STOCK or answer.get("error") != "no_such_item" or "," not in spec["item"]:
                return answer
            # Only a confirmed miss can turn the code into a list. Keep the same read deadline.
            codes = item_overview._asked(spec["item"].split(","))
            if len(codes) < 2:
                return answer
            rid, spec = item_overview.ID, {"item": codes}
            if stopped := refusal(ENTRIES[rid], spec, hr_gate):
                return stopped
            select, where, sums, group_by = resolve_columns(rid, spec, language, select, where, sums, group_by)
        if history or rid in _CLOSE or rid in _QUOTATIONS:
            if rid in _QUOTATIONS:
                header = _headings(rid, language, split=spec)
                if rid == quotations.RESULTS and "decision" not in spec and header[3] in (sums or []):
                    raise reports.SpecError(say(language, "cmp.gp.no_sum"))
                title, values, notes = quotations.run(reader, rid, spec, language, hr_gate, date.today())
            else:
                module = item_movements if history else _CLOSE[rid]
                options = {"filtered": True} if rid == postings.ID and where else {}
                header = module.headings(language, spec, **options)
                if history:
                    if sums and any(say(language, key) in sums for key in ("cmp.moves.after", "cmp.moves.cost")):
                        raise reports.SpecError(say(language, "cmp.moves.no_sum"))
                    options.update(full_table=full_table, filtered=where or bool(sums or group_by))
                if rid == stocktaking.ID and sums:
                    raise reports.SpecError(stocktaking.text(language, "no_sum"))
                if rid == item_prices.ID and sums:
                    raise reports.SpecError(item_prices.text(language, "no_sum"))
                if rid == object_result.ID:
                    if sums:
                        raise reports.SpecError(say(language, "cmp.object.overlap"))
                    options.update(report_offered=report_offered, where=where)
                if rid == contracts_due.ID:
                    contracts_due.check_sums(sums, language)
                if rid == postings.ID:
                    options["full_table"] = full_table
                result = module.run(reader, spec, language, hr_gate, date.today(), **options)
                if isinstance(result, dict):
                    return result
                title, values, notes = result
                if history and getattr(reader, "single_item", None):
                    header = module.headings(language, {})
                if rid == item_overview.ID and getattr(reader, "single_item", None):
                    single = {"item": [reader.single_item]}
                    header = module.headings(language, single)
                    select, where, sums, group_by = resolve_columns(rid, single, language, select, where, sums, group_by)
            rows = [dict(zip(header, row)) for row in values]
            if rid == postings.ID:
                failure = postings.signs(reader, rows, header, notes, language, hr_gate, spec,
                                         where, group_by, select, max_rows, full_table)
                if failure:
                    return failure
            match = _exact(rows, where, code_fields=(header[1],)) if rid == CARD_GAPS else None
            if history:
                many = item_movements.several(spec) and not getattr(reader, "single_item", None)
                if not many and (sums or group_by):
                    opening = say(language, "cmp.moves.opening")
                    rows = [r for r in rows if r[header[1]] != opening]
                match = _exact(rows, where, code_fields=header[:1] if many else header[2:4])
            if rid == stocktaking.ID:
                match = _exact(rows, where, code_fields=header[:3])
            if rid == quotations.RESULTS and "decision" in spec:
                match = _exact(rows, where, code_fields=[header[i] for i in (0, 3, 5, 6, 8)])
                if header[7] in (sums or []) and len({r[header[8]] for r in rows if match(r)}) > 1:
                    raise reports.SpecError(say(language, "cmp.wait.no_sum"))
            if rid == item_prices.ID:
                match = _exact(rows, where, code_fields=[header[i] for i in (1, 4, 5, 7)])
                header = [h for h in header if h in (select or ()) or any(r[h] != "" for r in rows)]
                select = select or header
            if rid in (customer_overview.ID, supplier_overview.ID, object_result.ID):
                match = _exact(rows, where, code_fields=(header[0],))
            if rid in (customer_overview.ID, supplier_overview.ID):
                selected = [] if reader.unread_cards else [r for r in rows if match(r)]
                # An unread filter value matters only if all known conditions match.
                for row in rows:
                    missing = {header[i] for i in reader.unread_fields.get(row[header[0]], ())}
                    if missing.intersection(where or {}):
                        known = {k: v for k, v in where.items() if k not in missing}
                        if _exact(rows, known, code_fields=(header[0],))(row):
                            selected = []
                            break
                amounts = [header[i] for i in (2, 3, 5, 6, 8)]
                sums = [name for name in sums or amounts if name in amounts and selected and all(r[name] != "" for r in selected)]
            if rid == approval_answer.ID and sums:
                raise reports.SpecError(say(language, "cmp.approval.no_sum"))
            if rid == quotations.FOLLOW and header[5] in (sums or []):
                match = reports._prepare_where(where)
                if len({row[header[6]] for row in rows if match(row)}) > 1:
                    raise reports.SpecError(say(language, "cmp.wait.no_sum"))
            if rid == returns_credit.ID and sums:
                match = reports._prepare_where(where)
                if reader.unread or any(r[header[8]] == "" and match(r) for r in rows):
                    sums = [field for field in sums if field != header[8] and not reader.unread]
            answer = reports.postprocess(rows, select, where, sums, group_by, len(rows) if full_table else max_rows,
                                         prepared_where=match)
            if rid == postings.ID and spec.get("text"):
                postings.excerpts(answer, language, spec, group_by)
            if not full_table and "budget_note" in reports.fit_budget(answer):
                notes.append(answer.pop("budget_note"))
            answer.update(id=rid, spec=spec, title=title, header=header, notes=notes, empty=not answer["row_count_total"])
            if rid == returns_credit.ID and reader.unread:
                answer.update(not_read=reader.unread, partial=True, empty=False)
            if rid in (customer_overview.ID, supplier_overview.ID, object_result.ID, item_prices.ID,
                       stocktaking.ID, year_close.ID, *_QUOTATIONS) and reader.unread:
                answer.update(not_read=reader.unread, partial=True)
            if history:
                if reader.unread:
                    answer["not_read"] = reader.unread
                if item_movements.incomplete(reader, header, where, group_by):
                    answer.update(partial=True, empty=False)
                if many and answer["rows"] and not full_table:
                    code = next(row[header[0]] for row in rows if match(row))
                    if code in reader.open_items:
                        answer["next"] = dict(tool="run_report", calls=[dict(id=rid, spec=dict(spec, item=code))])
                elif not many and answer["rows"] and not full_table and getattr(reader, "stock_twice", False):
                    answer["next"] = dict(tool="run_report", calls=[dict(id=STOCK_TWICE, spec={})])
            if rid == year_close.ID and answer["rows"] and not (full_table or where or group_by) and getattr(reader, "closing_entry", None):
                answer["next"] = reader.closing_entry
            if (rid == approval_answer.ID and answer["rows"] and not (full_table or where or group_by)
                    and getattr(reader, "approval_confirmation", None)):
                answer["next"] = dict(tool="plan_record_change", calls=[reader.approval_confirmation])
            if rid == object_result.ID and reader.report_calls and not full_table and not group_by:
                shown = [r[header[0]] for r in rows if match(r)][:len(answer["rows"])]
                calls = [call for code, call in reader.report_calls if code in shown]
                if calls:
                    answer["next"] = dict(tool="run_report", calls=calls)
            if (orders := getattr(reader, "purchase_orders", None)) and not full_table:
                if where or group_by or answer["truncated"]:        # no order for a row that is not shown
                    suppliers = ", ".join(dict.fromkeys(o["fields"]["VECode"] for call in orders["calls"] for o in call.get("records", [call])))
                    orders = dict(calls=[], why="The ready purchase orders are left out, because this table does not show every item. "
                                                f"For them run this answer without a filter for one supplier at a time, supplier: {suppliers}.")
                answer["next"] = orders
            if (invoices := getattr(reader, "order_invoices", None)) and not full_table:
                shown = {row[header[0]] for row in rows[:len(answer["rows"])]}
                if where or group_by or not all(record["from_record"].partition(":")[2] in shown
                                                for call in invoices["calls"] for record in call.get("records", [call])):
                    invoices = dict(calls=[], why="The ready invoices are left out, because this table does not show every order. For them run "
                                                  "this answer again without a filter, or with customer for one customer.")
                answer["next"] = invoices
            if (deliveries := getattr(reader, "order_deliveries", None)) and not full_table:
                shown = {row[header[0]] for row in rows[:len(answer["rows"])]}
                if where or group_by or not all(record["from_record"].partition(":")[2] in shown
                                                for call in deliveries["calls"] for record in call.get("records", [call])):
                    deliveries = dict(calls=[], why="The ready deliveries are left out, because this table does not show every order. For them run "
                                                    "this answer again without a filter, or with customer for one customer.")
                answer["next"] = deliveries
            if (arrived := getattr(reader, "order_receipts", None)) and not full_table:
                numbers = {r["from_record"].partition(":")[2] for call in arrived["calls"] for r in call.get("records", ()) if "from_record" in r}
                numbers |= {call["purchase_order"] for call in arrived["calls"] if "purchase_order" in call} | getattr(reader, "receipt_orders", set())
                if where or group_by or numbers & {row[header[0]] for row in rows[len(answer["rows"]):]}:
                    arrived = dict(calls=[], why="The ready goods receipts are left out, because this table does not show every order. For them run "
                                                 "this answer again without a filter, or with supplier for one supplier.")
                answer["next"] = arrived
            if (bills := getattr(reader, "confirmations", None)) and not full_table:
                shown = {row[header[0]] for row in rows[:len(answer["rows"])]}
                if where or group_by or not all(record["record_id"] in shown for call in bills["calls"] for record in call.get("records", [call])):
                    bills = dict(calls=[], why="The ready confirmation is left out, because this table does not show every invoice. For it run "
                                               "this answer again without a filter, or with supplier for one supplier.")
                answer["next"] = bills
            if (payment := getattr(reader, "payment_draft", None)) and not full_table:
                shown = {row[header[0]] for row in rows[:len(answer["rows"])]}
                if where or group_by or not all(line["VISerNr"] in shown for call in payment["calls"] for line in call["rows"]):
                    payment = dict(calls=[], why="The ready payment is left out, because this table does not show every invoice. For it run this answer "
                                                 "again without a filter, or with an earlier until, or with supplier for one supplier.")
                answer["next"] = payment
            if (changes := getattr(reader, "price_changes", None)) and not full_table:
                if where or group_by or answer["truncated"]:        # no change of a price that is not shown
                    items = ", ".join(dict.fromkeys(str(row[header[0]]) for row in rows if row[header[9]] != ""))
                    changes = dict(calls=[], why="The ready price changes are left out, because this table does not show every price. For them run this answer "
                                                 f"without a filter and with a high max_rows, for one item at a time, item: {items}.")
                answer["next"] = changes
            if (letters := getattr(reader, "reminders", None)) and not full_table:
                shows = reports._prepare_where(where)
                if ready := payment_reminders.ready(letters, {row[header[0]] for row in rows if shows(row)}, spec, reader.receipts_read):
                    answer["reminders"] = ready
            return reports.table_answer(answer, max_rows, full_table=full_table, language=language)
        if rid == MONTH:
            return month_overview.run(reader, spec, select, where, sums, group_by, max_rows, language,
                                      hr_gate, full_table=full_table)
        stock = remote_catalog.report("IN/stock-list") if rid == STOCK else None
        if stock and (refused := hr_gate(doc=stock)):
            return refused
        sources = list(_sources(rid, spec))
        for reg, head, lines in sources:
            unchecked = profit.unchecked if profit and reg == "IVVc" else None
            if refused := _listing(session, reg, head + lines, unchecked=unchecked):
                return refused
        if rid == LEDGER:
            return ledger_check.run(reader, spec, language, hr_gate, select, where, sums, group_by, max_rows, full_table)
        if rid == YEAR:
            return year_check.run(reader, spec, language, hr_gate, select, where, sums, group_by, max_rows, full_table)
        if profit and sums:
            percentages = {say(lang, "cmp.column." + key) for lang in (language, "en")
                           for key in ("margin", "last_margin")}
            if percentages.intersection(sums):
                raise reports.SpecError(say(language, "cmp.gp.no_sum"))
        if rid == ORDERS and _per_warehouse(spec) and sums:
            free = {say(lang, "cmp.column.free") for lang in page_texts.LANGUAGES}
            if any(name in free for name in sums):
                raise reports.SpecError(say(language, "cmp.orders.no_sum"))
        data = {}
        if stock and reader.remaining() > 0:
            data["values"] = _valuation(stock, session, reader)
        if rid == ORDERS:                      # the orders first: they name the items to read
            sources.sort(key=lambda source: source[0] in ("INVc", "ItemStatusVc"))
        for reg, head, lines in sources:
            if rid == ORDER_STATUS:
                if sums:
                    raise reports.SpecError(say(language, "cmp.order.no_sum" if order_status.single(spec) else "cmp.list.no_sum"))
                rows = order_status.read_orders(
                    lambda span, filters: _read(reader, rid, reg, head, lines, spec, language, period=span, filters=filters),
                    spec, date.today())
            elif rid == ORDERS and reg in ("INVc", "ItemStatusVc") and not _code(spec):
                rows = _cards(reader, reg, head, {r.get("ArtCode", "") for order in data["ORVc"] for r in order},
                              language, _in_time(rid, spec, language), _filter(reg, spec))
            elif rid == ORDERS and reg in _UNDELIVERED:
                rows = _still_open(lambda fields, period, filters: _read(
                    reader, rid, reg, fields, lines, spec, language, period=period, filters=filters), reg, head)
            else:
                rows = _read(reader, rid, reg, head, lines, spec, language)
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
                    prior = _read(reader, rid, reg, head, lines, spec, language, period=span)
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
                base = _read(reader, rid, block, fields, [], spec, language)
                if isinstance(base, list):
                    data[block] = base
        code = _code(spec)
        code_fields = ()
        if monthly:
            headings, exact, notes, total = _sales(data, spec, language, rid, profit=profit)
            if profit and profit.counted:
                for field in ("rowGP",) if spec.get("by") in ("item", "item_group") else ("TotGP",):
                    if field in profit.unchecked:
                        return {"error": "fields_unverified", "register": "IVVc",
                                "why": say(language, "cmp.gp.unverified", field=field)}
            rows = [{k: _printed(v) for k, v in row.items()} for row in exact]
            defaults = [total]
            margin = None
            if profit:
                start = 1 if _month_rows(rid, spec) else 2
                defaults = headings[start:start + 3]
                margin = (defaults[0], total, headings[start + 3])
            sums = list(dict.fromkeys([*(sums or []), *defaults]))
            code_fields = (headings[0],)
        elif rid in _WAITING:
            headings, rows, notes = _waiting(reader, rid, spec, language, hr_gate)
            code_fields = tuple(headings[:3])
            if sums and len({row[headings[-3]] for row in rows}) > 1:
                raise reports.SpecError(say(language, "cmp.wait.no_sum"))
        elif rid == ORDER_STATUS:
            if order_status.single(spec) and not data[reg]:
                return dict(id=rid, spec=spec, empty=True, notes=[say(language, "cmp.order.missing", n=spec["order"])])
            seconds = reader.remaining()
            with year_check.time_limit(reader, seconds if order_status.single(spec) else seconds / 2):
                headings, rows, notes, order_amounts = order_status.run(reader, data[reg], spec, language, hr_gate, date.today())
            code_fields = (headings[0],)
        elif rid == ORDERS:
            headings, rows, notes = _orders(data, reader, spec, language,
                                            partial(year_check._read, reader, spec={}, language=language, hr_gate=hr_gate))
            if _per_warehouse(spec):
                code_fields = (headings[0], headings[2])
        else:
            compare = {STOCK: _stock, PRICES: _prices, CUSTOMERS: _customers}[rid]
            headings, rows, notes = compare(data, code, language)
        if rid == STOCK and len(headings) == 6:
            sums = list(dict.fromkeys([*(sums or []), headings[4]]))
        matches = _exact(rows, where, code_fields=code_fields)
        if rid == ORDER_STATUS and order_amounts:
            notes.extend(order_list.totals(language, (order_amounts[r[headings[0]]] for r in rows if matches(r))))
        shaped = reports.postprocess(rows, select, where, sums, group_by, len(rows) if full_table else max_rows,
                                     prepared_where=matches)
        group_amounts = None
        if monthly:
            group_amounts = _sales_totals(shaped, rows, exact, matches, group_by, margin=margin)
            if profit:
                selected = (row[headings[0]] for row in rows if matches(row))
                if spec.get("by") in ("item", "item_group"):
                    notes.extend(profit.item_notes(selected, language))
                else:
                    notes.extend(profit.header_notes(selected, language))
        if rid == CUSTOMERS:
            listed = shaped["row_count_total"]
            yes = _yes(True, language)
            unconfirmed = sum(r[headings[3]] == yes and matches(r) for r in rows)
            none = listed - unconfirmed
            # The original Estonian customer summary prints even large numbers without spaces.
            counted = partial(plural, language, grouped=language != "et")
            notes.append(counted("cmp.customers.listed", listed,
                                 unconfirmed=counted("cmp.customers.unconfirmed", unconfirmed),
                                 none=counted("cmp.customers.none", none)))
        if not full_table:
            shaped = reports.fit_budget(shaped)
            if "budget_note" in shaped:
                note = shaped.pop("budget_note")
                if language != "en":
                    total = plural(language, "cmp.budget.total", shaped["row_count_total"])
                    limit = plural(language, "cmp.budget.limit", reports.RESULT_CHARS)
                    note = plural(language, "cmp.budget", len(shaped["rows"]), total=total, limit=limit)
                notes.append(note)
        if rid in (SALES, PURCHASES) and _previous(spec):
            negative = (amounts[headings[-3]] < 0 for row, amounts in zip(rows, exact) if matches(row))
            _negative_note(shaped, headings, negative, language, notes)
        if rows and not shaped["row_count_total"]:
            notes.insert(int("cutoff" in data) + (rid == PURCHASES),
                         say(language, "cmp.no_rows"))
        if rid not in _WAITING and reader.remaining() <= 0 and not getattr(reader, "supplier_timeout", False):
            return _incomplete(reg, len(data.get(reg, [])), None, language, slow=True, pages=reader.pages,
                               advice=_in_time(rid, spec, language))
        shaped.update(id=rid, spec=spec, title=say(language, _TITLES[rid]),
                      header=headings, notes=notes, empty=not shaped["row_count_total"])
        answer = reports.table_answer(shaped, max_rows, full_table=full_table, language=language,
                                      group_amounts=group_amounts)
        if rid == ORDERS and not full_table and (orders := getattr(reader, "purchase_orders", None)):
            if orders["calls"] and (where or group_by or answer["truncated"]):
                orders = dict(calls=[], why=say(language, "cmp.buy.partial"))
            answer["next"] = orders
        if rid == ORDERS and not (full_table or group_by) and answer.get("rows"):
            buy_for_orders.add_notes(reader, language, rows, matches, answer)
        if profit and report_offered:
            if note := _fifo_note(report_offered, session, spec, language):
                notes.append(note)
        return answer
    except reports.SpecError as exc:
        return {"error": exc.code, "id": rid, "why": str(exc)}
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


def _yes(value, language):
    return say(language, "cmp.yes" if value else "cmp.no")


def _stock(data, code, language):
    sold = {line["ArtCode"] for invoice in data["IVVc"] for line in invoice
            if line.get("ArtCode") and line.get("OKFlag") == "1" and line.get("Invalid") != "1"
            and line.get("InvType") != "3" and Decimal(line.get("Quant", 0)) > 0}
    items = _index(data["INVc"])
    headings = _headings(STOCK, language)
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
        notes.append(say(language, "cmp.stock.unavailable"))
    elif unknown:
        notes.append(plural(language, "cmp.stock.unknown", unknown))
    rows = [dict(zip(headings, (*row, _yes(items.get(row[0], {}).get("Terminated") == "1", language))))
            for row in stock if row[0] and row[3] > 0 and row[0] not in sold]
    negative = sum(1 for row in stock if row[0] and row[3] < 0)
    sales = sum(1 for row in stock if row[3] > 0 and row[0] in sold)
    if not rows:
        notes.insert(0, say(language, "cmp.stock.empty"))
    current = say(language, "cmp.stock.current")
    if currency := data.get("currency"):
        current += " " + say(language, "cmp.stock.currency", currency=currency)
    notes.append(current)
    excluded = plural(language, "cmp.stock.excluded", negative, sold=plural(language, "cmp.stock.sold", sales))
    notes.append(excluded + " " + say(language, "cmp.stock.sale"))
    return headings, rows, notes


def _printed(value):
    return float(round(value, 2)) if isinstance(value, Decimal) else value


def _margin(profit, net):
    return profit * 100 / net if net > 0 else ""


def _changes(total, prior):
    change = total - prior
    return change, change * 100 / prior if prior > 0 else ""


def _negative_note(shaped, headings, negative, language, notes):
    rows = shaped["rows"]
    if rows and headings[-1] in rows[0] and any(islice(negative, len(rows))):
        notes.append(say(language, "cmp.month.negative"))


def _sales_totals(shaped, rows, exact, matches, group_by, *, margin=None):
    """Filter on printed cells, but add the unrounded amounts even for a short page or Excel."""
    totals = Counter()
    groups = defaultdict(Counter)
    pair = shaped.get("group_fields")
    for row, amounts in zip(rows, exact):
        if not matches(row):
            continue
        for key in shaped["totals"]:
            value = amounts.get(key)
            if isinstance(value, Decimal):
                totals[key] += value
                if group_by:
                    group_key = reports.group_key(row, pair) if pair else row[group_by]
                    groups[group_key][key] += value

    def update(target, amounts):
        target.update({k: _printed(v) for k, v in amounts.items()})
        if margin:
            net, profit, percent = margin
            target[percent] = _printed(_margin(amounts[profit], amounts[net]))

    update(shaped["totals"], totals)
    for group in shaped["groups"]:
        key = (group["key"], group["key2"]) if pair else group["key"]
        update(group["sums"], groups[key])
    return groups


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


def _purchase_amount(invoice, by, base, omitted, *, require_rate=False):
    rows = []
    for row in invoice["matrix"]:
        if row.get("ovst", "") not in ("", "0") or row.get("stp") == "6":
            continue
        if row.get("stp") != "1":
            omitted["rows"] += bool(row.get("stp") or row.get("Sum"))      # an invoice without rows has neither
            continue
        rows.append((row, Decimal(row.get("Sum", 0))))

    to_rate = from_rate = Decimal(1)
    if invoice.get("CurncyCode", "") not in ("", base):      # blank is the base currency, also when its code is unknown
        to_rate = Decimal(invoice.get("ToRateB1") or 0)
        from_rate = Decimal(invoice.get("FrRate") or 0)
        if not to_rate or not from_rate:
            if base or require_rate:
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


def _fifo_note(report_offered, session, spec, language):
    try:
        if not report_offered("SL/gp-invoices", session):
            return
    except control.Stopped:
        raise
    except (OSError, erp.HTTPException, erp.ErpError, RuntimeError):
        return  # An optional report check must not discard a completed comparison.
    start, end = (date.fromisoformat(spec[k]) for k in _PERIOD)
    first_end = min(end, start.replace(day=monthrange(start.year, start.month)[1]))
    return say(language, "cmp.gp.fifo", start=start, end=end, first_end=first_end)


class _GrossProfit:
    """Keep cost warnings by output month or code until the caller's filter has been applied."""

    def __init__(self):
        self.unchecked = set()
        self.counted = False
        self.currency = ""
        self.details = defaultdict(Counter)

    def parts(self, invoice, shares):
        self.counted = True
        if invoice.get("TotGP"):
            self.unchecked.discard("TotGP")
        # Both profit fields are stored in base currency. Sign the original decimals once.
        sign = -1 if invoice.get("InvType") == "3" else 1
        if "matrix" not in invoice:
            key, net = shares[0]
            yield key, net, sign * Decimal(invoice.get("TotGP") or 0), False, False
            return

        lines = invoice["matrix"]
        mothers = {r["MotherArtCode"] for r in lines if r.get("MotherArtCode")}
        amounts = iter(shares)
        for row in lines:
            code = row.get("ArtCode", "")
            # _sale_amount creates one share per Sum, in order, then any freight residual.
            if row.get("Sum"):
                _, net = next(amounts)
            elif row.get("rowGP"):
                net = Decimal(0)
            else:
                continue
            if row.get("rowGP"):
                self.unchecked.discard("rowGP")
            split = row.get("stp") == "32" or bool(row.get("MotherArtCode")) or code in mothers
            missing = bool(code and net and not split and not Decimal(row.get("BasePrice") or 0))
            yield code, net, sign * Decimal(row.get("rowGP") or 0), split, missing
        for code, net in amounts:
            yield code, net, Decimal(0), False, False

    def cost_summary(self, selected, language):
        summary = Counter()
        for key in selected:
            summary.update(self.details.get(key, {}))
        net = f'{amount_text(language, summary["net"])} {self.currency}'.rstrip()
        return summary, net

    def item_notes(self, selected, language):
        summary, net = self.cost_summary(selected, language)
        yield plural(language, "cmp.gp.missing", summary["missing"], net=net)
        if summary["split"]:
            yield say(language, "cmp.gp.split")

    def header_notes(self, selected, language):
        summary, net = self.cost_summary(selected, language)
        missing, total = summary["missing"], summary["positive"]
        if not missing:
            return
        if total == 1:
            yield say(language, "cmp.gp.no_cost.single", net=net)
        else:
            yield plural(language, "cmp.gp.no_cost", missing, total=total, net=net)
        if missing == total:
            yield say(language, "cmp.gp.all_no_cost")


def _unconfirmed(invoices, count, amount_for, date_field):
    """The unconfirmed invoices, their net amount (None when a rate is missing) and the net amount by month."""
    # A draft can also fail the invoice type rule. Apply every rule except confirmation.
    drafts = (row for row in invoices if row.get("OKFlag") != "1")
    valid, _, _, _ = records.apply_count_rule(drafts, count, {"OKFlag": []})
    amounts = [amount_for(row)[0] for row in valid]
    if None in amounts:
        return len(valid), None, {}
    months = Counter()
    for row, amount in zip(valid, amounts):
        months[row[date_field][:7]] += amount
    return len(valid), sum(amounts, Decimal(0)), months


def _left_out(language, unconfirmed, base, prefix="cmp.sales."):
    n, net, months = unconfirmed
    if n and net is not None:
        shown = f"{amount_text(language, net)} {base}".rstrip()
        if 1 < len(months) <= 12:
            shown += " (" + "; ".join(f"{m}: {amount_text(language, months[m])}" for m in sorted(months)) + ")"
        return plural(language, "cmp.gp.summary", n, net=shown)
    count = plural(language, prefix + "summary", n)
    return count if net is not None else count + " " + say(language, "cmp.month.draft_rate")


def _sales_values(data, by, code, items, language, *, register, date_field, key_field, count, amount_for,
                  draft_for=None, profit=None):
    no_item = say(language, "cmp.no_item")
    none = say(language, "cmp.none")
    values = defaultdict(Counter)
    shared, unconfirmed = False, None
    if profit:
        # apply_count_rule signs a header copy only. Keep both profit fields raw for parts().
        count = dict(count, negative_fields=[f for f in count.get("negative_fields") or []
                                             if f not in ("TotGP", "rowGP")])
    for source in (register, "prior"):
        invoices = data.get(source, [])
        if register == "VIVc" or by in ("item", "item_group"):
            invoices = [dict(lines[0], matrix=lines) for lines in invoices]
        kept, *_ = records.apply_count_rule(invoices, count, {})
        if source == register and draft_for:
            unconfirmed = _unconfirmed(invoices, count, draft_for, date_field)
        for invoice in kept:
            amount, parts = amount_for(invoice)
            if amount is None:
                continue
            month = invoice[date_field][:7]
            if source == "prior":
                month = f"{int(month[:4]) + 1:04}" + month[4:]
            if parts is None:
                parts = [(month if by == "month" else invoice.get(key_field, ""), amount)]
            if profit:
                parts = profit.parts(invoice, parts)
            for part in parts:
                key, value = part[:2]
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
                # Filter on the original code before combining this salesperson's individual and shared sales.
                output_key = month if profit and code else key or none
                bucket = values[output_key]
                bucket["prior" if source == "prior" else month] += value
                if profit:
                    stored, split, missing = part[2:]
                    bucket["prior_profit" if source == "prior" else "profit"] += stored
                    if split:
                        profit.details[output_key]["split"] += 1
                    if source == register and "matrix" not in invoice:
                        costs = profit.details[output_key]
                        has_cost = round(stored, 2) != round(value, 2)
                        costs["costed"] += has_cost
                        if value > 0:
                            costs["positive"] += 1
                            missing = not has_cost
                        elif value < 0:
                            costs["credits"] += 1
                    if missing and source == register:
                        profit.details[output_key]["missing"] += 1
                        profit.details[output_key]["net"] += value
    return values, unconfirmed, shared


def _sales(data, spec, language, rid, *, profit=None):
    by = spec.get("by", "month")
    monthly = _month_rows(rid, spec)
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
            data, by, code, items, language, register="VIVc", date_field="TransDate", key_field="VECode",
            count=_PURCHASE_COUNT, amount_for=partial(_purchase_amount, by=by, base=base, omitted=omitted),
            draft_for=partial(_purchase_amount, by="month", base=base, omitted=Counter(), require_rate=True))
    else:
        rates = defaultdict(list)
        for rate in data.get("VATCodeBlock", []):
            if rate.get("VATCode"):
                rates[rate["VATCode"]].append(rate)
        entry = records.load("IVVc") or {}
        amount = partial(_sale_amount, rates=rates, currency=entry.get("currency_rule") or _CURRENCY)
        values, unconfirmed, shared = _sales_values(
            data, by, code, items, language, register="IVVc", date_field="InvDate",
            key_field="SalesMan" if by == "salesperson" else "CustCode", count=entry.get("count_rule") or _COUNT,
            amount_for=amount, draft_for=amount, profit=profit)
    if by == "account":
        cards = _index(data["AccVc"], "AccNumber")
    elif by in ("customer", "supplier"):
        cards = _index(data["CUVc"])
    else:
        cards = items if by == "item" else _index(data.get("ITVc", []))
    headings = _headings(rid, language, monthly=monthly, previous=_previous(spec), months=months)
    keys = [m for m in months if by != "month" or not code or m == code] if monthly else sorted(values)
    if profit:
        total_column = say(language, "cmp.column.profit")
    else:
        total_column = headings[-4] if _previous(spec) else headings[-1]  # before the three comparison columns
    rows = []
    for key in keys:
        sales = values.get(key, Counter())
        total = sum((sales[m] for m in months), Decimal(0))
        cells = [key]
        if not monthly:
            cells.append(cards.get(key, {}).get("Comment" if by in ("item_group", "account") else "Name", ""))
            if not profit:
                cells.extend(sales[m] for m in months)
        cells.append(total)
        if profit:
            gross = sales["profit"]
            cells.extend([total - gross, gross, _margin(gross, total)])
            if _previous(spec):
                last = sales["prior_profit"]
                cells.extend([last, _margin(last, sales["prior"]), gross - last])
        elif _previous(spec):
            prior = sales["prior"]
            cells.extend([prior, *_changes(total, prior)])
        rows.append(dict(zip(headings, cells)))
    if not monthly:
        rows.sort(key=lambda row: -row[total_column])
    notes = (_purchase_notes(language, base, monthly, omitted, _left_out(language, unconfirmed, base, "cmp.purchases."))
             if rid == PURCHASES else [])
    prefix = "cmp.purchases." if rid == PURCHASES else "cmp.sales."
    if "cutoff" in data:
        notes.insert(int(rid == PURCHASES), say(language, prefix + "cutoff", cutoff=data["cutoff"]))
    if not values or not rows:
        notes.append(say(language, prefix + "empty"))
    if rid == PURCHASES:
        return headings, rows, notes, total_column
    label = f" ({base})" if base else ""
    notes.append(say(language, "cmp.sales.basis", label=label) + " " + _left_out(language, unconfirmed, base))
    if shared:
        notes.append(say(language, "cmp.gp.shared" if profit and code else "cmp.sales.shared"))
    if profit:
        profit.currency = base
        notes.extend([say(language, "cmp.gp.basis"), say(language, "cmp.gp.cost")])
    return headings, rows, notes, total_column


def _purchase_notes(language, base, monthly, omitted, left_out, *, require_rate=False):
    currency = say(language, "cmp.purchases.currency", base=base) if base else say(language, "cmp.purchases.unknown")
    notes = [say(language, "cmp.purchases.basis", currency=currency) + " " + left_out]
    if monthly:
        notes.append(say(language, "cmp.purchases.excluded"))
    if not base and not require_rate:
        notes.append(say(language, "cmp.purchases.rates"))
    if n := omitted["rates"]:
        notes.append(plural(language, "cmp.purchases.missing", n))
    if n := omitted["rows"]:
        notes.append(plural(language, "cmp.purchases.other", n))
    return notes


def _waiting_orders(read, orders, cards, stock, short):
    """{(item, warehouse): the orders that wait for it, in their turn}, by the sharing of deliver_today: the same orders
    wait in every answer. What this answer has read already is not read again."""
    orders = [rows for rows in orders if rows[0].get("Closed") != "1"]
    have = {"read_orders": [rows for rows in orders if rows[0].get("OSFlag") == "1"] or orders}
    have |= {name: rows for name, rows in (("items", cards), ("stock", stock)) if rows is not None}
    wanted = {code.upper() for code in short}

    def read_for_turn(name, *args, **more):
        if name in have:
            return have[name]
        if name != "stock":
            return read(name, *args, **more)
        # All rows set the turn of an order. The stock is needed only for the goods that are short.
        return read(name, *args, **more | dict(codes={c for c in more["codes"] if c.upper() in wanted}))

    found = deliver_today.shared(read_for_turn, date.today())
    if not found or not found["orders"]:
        return {}
    varied = defaultdict(set)           # that sharing gives a variety no stock: its order waits
    for rows in orders:
        for r in rows:
            if r.get("VARList") and Decimal(r.get("Quant", 0)) > max(Decimal(r.get("Shipd1", 0)), Decimal(r.get("Shipd2", 0))):
                varied[rows[0]["SerNr"]].add((r.get("ArtCode", "").upper(), r.get("Location") or found["main"]))
    waiting = defaultdict(dict)
    # An order of a customer on hold or closed gets nothing before the others: it comes last.
    for o in sorted(found["orders"], key=lambda o: bool(o["stop"])):
        for key in {r["key"] for r in o["goods"] if r["got"] < r["left"]} | varied[o["n"]]:
            if key[0] in wanted:
                waiting[key][int(o["n"])] = waiting[key[0]][int(o["n"])] = None
    return waiting


def _orders(data, reader, spec, language, read_register):
    code, warehouse = _code(spec), spec.get("warehouse", "").strip()
    buying = buy_for_orders.Buying(spec, language, date.today(), code)
    split = "MainStockBlock" in data
    headings = _headings(ORDERS, language, split=split)
    main = next((r["MainStock"] for r in data.get("MainStockBlock", []) if r.get("MainStock")), "")

    def place(line):
        return line.get("Location", main) if split else ""

    data["ORVc"] = list(buying.orders(data["ORVc"], place))
    fallback = Counter()
    none = say(language, "cmp.none")
    items = _index(data["INVc"])
    # Books can keep a code in capitals on documents and in the stock when the card has small letters.
    spelled = {c.upper(): c for c in items}

    def card(written):
        return written if written in items else spelled.get(written.upper(), written)

    available = Counter()
    for key, quantity in _quantities(data, split).items():
        available[(card(key[0]), key[1]) if split else card(key)] += quantity
    demand = defaultdict(Counter)
    unconfirmed, incoming, planned = Counter(), Counter(), Counter()
    excluded, orders = set(), set()
    varieties = False
    for reg in ("ORVc", "POVc"):
        for order in data[reg]:
            if order[0].get("Closed") == "1":
                continue
            for line in order:
                item = card(line.get("ArtCode") or "")
                if not item or (code and item != card(code)):
                    continue
                qty = Decimal(line.get("Quant", 0)) - Decimal(line.get("Shipd2", 0))
                if qty <= 0:
                    continue
                if reg == "POVc" and not (qty := buying.bought(line, item, qty, place(line))):
                    continue
                if line.get("VARList"):
                    varieties = True
                    buying.varied.add(item)
                location = line.get("Location", main)
                key = (item, location) if split else item
                if split and reg == "POVc" and not line.get("Location"):
                    fallback[reg] += 1
                if reg == "POVc":
                    buying.incoming(key, line)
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
                demand[key][int(number)] += qty
                buying.places[item].add(line.get("Location", ""))
                if line.get("OKFlag") != "1":
                    unconfirmed[key] += qty
    free = Counter()
    if split:
        # Reserve each warehouse's own demand before filtering the result.
        for key, stock in available.items():
            own = demand[key].total() if key in demand else 0
            free[key[0]] += max(0, stock - own)
    waiting, unread, once = {}, [], {}

    def read(name, register, fields, period=None, lines="", filters={}, codes=None):
        if register in once:            # who waits has read it already
            return once[register]
        found = read_register(register, fields, period=period, lines=lines, filters=filters, codes=codes)
        if found is None:
            unread.append(say(language, ("cmp.deliver." if name.startswith("read_") else "cmp.confirm.check_") + name))
        if register in ("StockReservVc", "MainStockBlock"):
            once[register] = found
        return found

    # Who waits is asked only when several orders want goods that are short.
    shortages = {key for key, amounts in demand.items() if amounts.total() > (0 if split and not key[1] else available[key])}
    if any(len(demand[key]) > 1 for key in shortages):
        # With one item asked, only its card was read. A turn can depend on the other rows of an order.
        short_codes = {key[0] for key in shortages} if split else shortages
        waiting = _waiting_orders(read, data["ORVc"], None if code else data["INVc"], data["ItemStatusVc"] if split else None,
                                  short_codes)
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
        # None waits by that sharing (a variety, goods on a delivery that waits, a failed read): all that want the item.
        asked = waiting.get((item.upper(), location or "") if split else item.upper(), {})
        missed = [str(n) for n in asked if n in amounts] or [str(n) for n in sorted(amounts)]
        numbers = ", ".join(missed[:SHOWN])
        if len(missed) > SHOWN:
            numbers = plural(language, "cmp.orders.more", len(missed) - SHOWN, numbers=numbers)
        need = max(0, short - incoming[key])
        cells = [item, items[item].get("Name", ""), float(total), float(unconfirmed[key]),
                 float(stock), float(short), float(incoming[key]), float(planned[key]),
                 float(need), numbers]
        if split:
            cells.insert(2, location or none)
            cells.insert(-2, float(free[item] - max(0, available[key] - total)))
        buying.add(dict(zip(headings, cells)), key, item, location, missed, need, planned[key])
    checked = (len({item for item, _ in demand}) if split else len(demand)) + len(excluded)
    notes = [plural(language, "cmp.orders.checked", checked, orders=plural(language, "cmp.orders.open", len(orders)))]
    if not any(not warehouse or (key[1] or none) == warehouse for key in shortages):
        if warehouse:
            key = "cmp.orders.covered_both" if code else "cmp.orders.covered_warehouse"
        else:
            key = "cmp.orders.covered_item" if code else "cmp.orders.covered"
        notes[0] = say(language, key, warehouse=warehouse, code=code) + " " + notes[0]
    enough = plural(language, "cmp.orders.enough_split" if split else "cmp.orders.enough", covered,
                    excluded=plural(language, "cmp.orders.excluded", len(excluded)))
    wanted = {(key[0] if split else key).upper() for key in demand}
    reserved = any(r.get("ArtCode", "").upper() in wanted and r.get("Donef") != "1" and Decimal(r.get("Quant", 0)) > Decimal(r.get("QuantDone", 0))
                   for r in read("read_reservations", "StockReservVc", "SerNr ArtCode Donef FromLocation FromSerNr Quant QuantDone") or [])
    notes.append(" ".join([enough, say(language, "cmp.orders.priority"), *([say(language, "cmp.orders.reservations")] if reserved else [])]))
    if unread:
        notes.append(say(language, "cmp.deliver.unread", names=", ".join(dict.fromkeys(unread))))
    if split:
        notes.append(plural(language, "cmp.orders.main" if main else "cmp.orders.no_main", fallback["ORVc"],
                            purchases=plural(language, "cmp.orders.purchase_lines", fallback["POVc"]), main=main))
        notes.append(say(language, "cmp.orders.move") + " " + say(language, "cmp.orders.no_sum"))
    if varieties:
        notes.append(say(language, "cmp.orders.varieties"))
    main_stock = once.get("MainStockBlock")
    rows = buying.finish(reader, read_register, items, notes, unread, split, warehouse, main_stock)
    return headings, rows, notes


def _prices(data, code, language):
    headings = _headings(PRICES, language)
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
                                            float(price), float(cost), float(cost - price), _yes(taxed, language)))))
        elif taxed:
            vat[name] += 1          # below cost with VAT is certain, above it is not
        else:
            skipped["higher"] += 1
    rows.sort(key=lambda row: -row[headings[6]])
    left_out = [plural(language, "cmp.prices." + key, skipped[key])
                for key in ("higher", "zero", "cost", "inactive", "unknown") if skipped[key]]
    notes = [say(language, "cmp.prices.basis")]
    if left_out:
        reasons = say(language, "cmp.prices.separator").join(left_out)
        notes.append(say(language, "cmp.prices.excluded", reasons=reasons))
    if vat:
        notes.append(plural(language, "cmp.prices.vat", vat.total(), names=", ".join(sorted(vat))))
    if currency:
        key = "cmp.prices.foreign" if data.get("currency") else "cmp.prices.no_base"
        notes.append(plural(language, key, currency.total(), names=", ".join(sorted(currency))))
    if not rows:
        notes.insert(0, say(language, "cmp.prices.empty"))
    return headings, rows, notes


def _customers(data, code, language):
    headings = _headings(CUSTOMERS, language)
    confirmed, unconfirmed = set(), set()
    for row in data["IVVc"]:
        if row.get("CustCode") and row.get("Invalid") != "1":
            (confirmed if row.get("OKFlag") == "1" else unconfirmed).add(row["CustCode"])
    active = {r["CUCode"] for r in data.get("ActVc", []) if r.get("CUCode")}
    customers = [r for r in data["CUVc"] if r.get("Code") and r.get("CUType") == "1" and r.get("Closed") != "1"]
    remaining = [r for r in customers if r["Code"] not in confirmed]
    rows = [dict(zip(headings, (r["Code"], r.get("Name", ""), r.get("DateCreated", ""),
                                _yes(r["Code"] in unconfirmed, language)))) for r in remaining if r["Code"] not in active]
    excluded = len(customers) - len(remaining)
    notes = [plural(language, "cmp.customers.checked", len(customers)) + " " +
             plural(language, "cmp.customers.confirmed", excluded)]
    if "ActVc" in data:
        blank = sum(not r.get("CUCode") for r in data["ActVc"])
        removed = len(remaining) - len(rows)
        notes.append(plural(language, "cmp.customers.removed", removed) + " " +
                     plural(language, "cmp.customers.blank", blank))
    if not rows:
        notes.insert(0, say(language, "cmp.customers.empty"))
    return headings, rows, notes
