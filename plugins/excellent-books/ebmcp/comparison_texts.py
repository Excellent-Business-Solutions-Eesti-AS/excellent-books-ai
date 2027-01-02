"""Words for ready comparisons. Keep a separate key for each counted form."""

from datetime import date, timedelta

from . import page_texts


TEXTS = {
    "cmp.returns.name": ("Returned goods without a credit note", "Tagastused ilma kreeditarveta"),
    "cmp.returns.days": ("Only returns at least this many days old", "Tagastuse vanus päevades vähemalt"),
    "cmp.returns.goods": ("Goods", "Kaup"),
    "cmp.returns.amount": ("Amount without VAT", "Summa käibemaksuta"),
    "cmp.returns.orders": ("sales orders", "müügitellimused"),
    "cmp.returns.manual": ("check by hand", "kontrolli käsitsi"),
    "cmp.returns.draft": ("credit note {number} waits for confirmation", "kreeditarve {number} ootab kinnitamist"),
    "cmp.returns.number": ("Return", "Tagastus"),
    "cmp.returns.replace": ("Books counts returned goods as still to deliver on the order. If the customer gets a replacement, do not credit the return.", "Books arvestab tagastatud kauba tellimusel uuesti lähetamata kaubaks. Kui klient saab asenduskauba, ära koosta tagastuse kohta kreeditarvet."),
    "cmp.returns.zero": ("There are no returns to check in the period {period}.", "Perioodil {period} ei ole tagastusi, mida kontrollida."),
    "cmp.returns.older": ("credit note {number} is older than this return",
                          "kreeditarve {number} on sellest tagastusest varasem"),
    "cmp.returns.exists": ("credit note {number} exists, check it first",
                           "kreeditarve {number} on juba olemas, kontrolli kõigepealt seda"),
    "cmp.returns.unlinked": ("A credit note without an invoice number and an order number is not seen here.",
                             "Siin ei näe sa kreeditarvet, millel pole arve ega tellimuse numbrit."),
    "cmp.returns.failed": ("I could not read all the data for {name}. I cannot tell which returns need a credit note. Ask again with a later start date (from) or for one customer (customer).",
                           "Kõiki andmeid ei õnnestunud lugeda ({name}). Ma ei saa öelda, millised tagastused vajavad kreeditarvet. Küsi uuesti ja vali hilisem alguskuupäev (from) või üks klient (customer)."),
    "cmp.returns.missing": ("Books shows more invoiced than the invoices I found",
                            "Booksi andmetel on arveldatud suurem kogus kui leitud arvetel"),
    "cmp.returns.known.one": ("Known amounts without VAT are {amount}. {count} return has no amount.",
                              "Teadaolevad summad ilma käibemaksuta on kokku {amount}. Summa puudub {count} tagastusel."),
    "cmp.returns.known.many": ("Known amounts without VAT are {amount}. {count} returns have no amount.",
                               "Teadaolevad summad ilma käibemaksuta on kokku {amount}. Summa puudub {count} tagastusel."),
    "cmp.returns.known.few": ("Known amounts without VAT are {amount}. {count} returns have no amount.",
                              "Teadaolevad summad ilma käibemaksuta on kokku {amount}. Summa puudub {count} tagastusel."),
    "cmp.returns.none": ("No credit note is due for the returns I checked ({n}) in the period {period}.", "Kontrollisin perioodi {period} tagastusi ({n}) ja ükski neist ei vaja kreeditarvet."),
    "cmp.returns.unbilled": ("Returns for orders not invoiced ({n}) need no credit note. Return numbers include {numbers}.", "Arveldamata tellimuste tagastused ({n}) ei vaja kreeditarvet. Nende hulgas on {numbers}."),
    "cmp.returns.total": ("Total to credit without VAT is {amount}.", "Krediteerida kokku käibemaksuta {amount}."),
    "cmp.returns.partial": ("The total is unknown because some amounts are missing.", "Kogusumma pole teada, sest osa summasid puudub."),
    "cmp.close.ask.returns": ("Which goods returned by {end} are not credited yet?", "Millised kuni {end} tehtud tagastused on krediteerimata?"),
    "cmp.recinv.name": ("Goods receipts against purchase invoices", "Laosissetulekute ja ostuarvete võrdlus"),
    "cmp.recinv.spec.supplier": ("Supplier code or name", "Tarnija kood või nimi"),
    "cmp.recinv.spec.receipt": ("Goods receipt number", "Laosissetuleku number"),
    "cmp.recinv.spec.order": ("Purchase order number", "Ostutellimuse number"),
    "cmp.recinv.spec.date": ("Date (default today)", "Kuupäev (vaikimisi täna)"),
    "cmp.recinv.spec.since": ("Start date (default 12 months earlier)", "Alguskuupäev (vaikimisi 12 kuud varem)"),
    "cmp.recinv.spec.account": ("Explain the goods receipt control account (default if time permits)", "Selgita lao vahekonto saldot (vaikimisi siis, kui aega jätkub)"),
    "cmp.recinv.account_unread": (
        "I could not read the goods receipt control account in full. The document comparison is unchanged.",
        "Lao vahekonto andmeid ei õnnestunud täielikult lugeda. Dokumentide võrdlus jäi samaks."),
    "cmp.recinv.account_unknown": ("I found no goods receipt control account on the selected suppliers’ goods receipts.",
                                   "Valitud tarnijate laosissetulekutelt ei leidnud ma lao vahekontot."),
    "cmp.recinv.account_off": ("The settings specify no ledger entries for goods receipts.",
                               "Seadistuse järgi ei koostata laosissetulekutest finantskandeid."),
    "cmp.recinv.account_start": ("There are no ledger entries for receipts before {day} under the current settings.",
                                 "Seadistuse järgi ei koostata enne {day} tehtud laosissetulekutest finantskandeid."),
    "cmp.recinv.account_first": ("Goods receipt control account {code}", "Lao vahekonto {code}"),
    "cmp.recinv.account_next": ("Account {code}", "Lao vahekonto {code}"),
    "cmp.recinv.account_sum": ("{account} has a balance of {amount}. Credits are positive.",
                               "{account} saldo on {amount}. Kreedit on plussiga."),
    "cmp.recinv.account_movement": (
        "{account}: {amount} from {since} to {day}. It is not on the balance sheet, so its opening balance is not included. "
        "Credits are positive. The trial balance shows the full balance.",
        "{account}: periood {since}–{day} kokku {amount}. Kontot ei ole bilansis, seega algsaldot siin ei ole. "
        "Kreedit on plussiga. Kogu saldot näitab saldoaruanne."),
    "cmp.recinv.account_sheet_unread": (
        "{account}: {amount} from {since} to {day}. I could not read the balance sheet, so the opening balance is not included. "
        "Credits are positive. The trial balance shows the full balance.",
        "{account}: periood {since}–{day} kokku {amount}. Bilanssi ei õnnestunud lugeda, seega algsaldot siin ei ole. "
        "Kreedit on plussiga. Kogu saldot näitab saldoaruanne."),
    "cmp.recinv.account_selected": ("{account} for the selected documents only: {amount}. Credits are positive.",
                                    "{account} summa ainult valitud dokumentide kohta on {amount}. Kreedit on plussiga."),
    "cmp.recinv.account_others": ("Accounts excluded from the explanation: {codes}.", "Selgitusest jäid välja kontod: {codes}."),
    "cmp.recinv.account_absent": ("Receipts without a ledger entry: {n}, worth {amount}. They are not in the account figures.",
                                  "Finantskandeta laosissetulekuid: {n}, kokku {amount}. Vahekonto summades neid ei ole."),
    "cmp.recinv.account_opening_unknown": ("I could not verify the opening balance.", "Algsaldot ei õnnestunud kontrollida."),
    "cmp.recinv.account_line": ("{code} {label}: {amount}.", "{code} {label}: {amount}."),
    "cmp.recinv.account.waiting": ("Received and not invoiced", "Kaup on käes, arve puudub"),
    "cmp.recinv.account.returned": ("Returned goods still on this account", "Tagastatud kaup, mis on kontol alles"),
    "cmp.recinv.account.not_received": ("Invoiced and not received", "Arve on käes, kaup puudub"),
    "cmp.recinv.account.one_side": ("The receipt or its invoice is not on this account", "Laosissetulek või selle arve ei ole sellel kontol"),
    "cmp.recinv.account.other_account": ("Invoices booked on another account", "Arved on kantud teisele kontole"),
    "cmp.recinv.other_invoices": ("Invoices on another account: {items}.", "Arved teisel kontol: {items}."),
    "cmp.recinv.account.difference": ("Price and quantity differences", "Hinna- ja kogusevahed"),
    "cmp.recinv.account.extra": ("Freight, customs and other extra costs", "Transport, toll ja muud lisakulud"),
    "cmp.recinv.account.combined_costs": ("Goods and extra costs, split unknown", "Kaup ja lisakulud, jaotus teadmata"),
    "cmp.recinv.account.no_supplier": ("Receipts without a supplier", "Tarnijata laosissetulekud"),
    "cmp.recinv.account.older": ("Matched with documents before the period", "Seotud perioodi eel tehtud dokumentidega"),
    "cmp.recinv.account.before": ("Opening balance", "Algsaldo"),
    "cmp.recinv.account.other:manual": ("Manual entries", "Käsitsi tehtud kanded"),
    "cmp.recinv.account_biggest": ("Largest other entries: {items}.",
                                   "Suurimad muud kanded: {items}."),
    "cmp.recinv.account_gap": ("Unexplained amount: {amount}.", "Selgitamata summa: {amount}."),
    "cmp.recinv.bad_dates": (
        "Use YYYY-MM-DD for since and date. Choose a date up to today and a start date no later than that date.",
        "Sisesta since ja date kujul AAAA-KK-PP. Lõppkuupäev ei tohi olla tänasest hilisem ega alguskuupäev lõppkuupäevast hilisem."),
    "cmp.recinv.bad_number": ("Enter a positive whole number for {field}.", "Sisesta väljale {field} positiivne täisarv."),
    "cmp.recinv.bad_supplier": ("Enter a supplier code or name.", "Sisesta tarnija kood või nimi."),
    "cmp.recinv.choose": (
        "I could not identify a single supplier for “{supplier}”. Enter the supplier code.",
        "Otsinguga „{supplier}“ ei leidnud ma üht kindlat tarnijat. Sisesta tarnija kood."),
    "cmp.recinv.PUVc": ("goods receipts", "laosissetulekud"),
    "cmp.recinv.VIVc": ("purchase invoices", "ostuarved"),
    "cmp.recinv.RetPUVc": ("returns to suppliers", "tagastused tarnijatele"),
    "cmp.recinv.CUVc": ("contacts", "kontaktid"),
    "cmp.recinv.unavailable": (
        "I could not read {register}. Check read access to this register or try a shorter period.",
        "Registrit „{register}“ ei õnnestunud lugeda. Kontrolli registri lugemisõigust või vali lühem periood."),
    "cmp.recinv.rates": (
        "I could not compare the amounts in base currency. Check the exchange rates and amounts.",
        "Summasid ei õnnestunud baasvaluutas võrrelda. Kontrolli valuutakursse ja summasid."),
    "cmp.recinv.supplier": ("Supplier", "Tarnija"),
    "cmp.recinv.company": ("Name", "Nimi"),
    "cmp.recinv.receipt": ("Receipt", "Laosissetulek"),
    "cmp.recinv.order": ("Order", "Ostutellimus"),
    "cmp.recinv.date": ("Date", "Kuupäev"),
    "cmp.recinv.received": ("Received", "Saadud"),
    "cmp.recinv.invoice": ("Invoice", "Ostuarve"),
    "cmp.recinv.invoiced": ("Invoiced", "Arvel"),
    "cmp.recinv.difference": ("Difference", "Vahe"),
    "cmp.recinv.what": ("What", "Selgitus"),
    "cmp.recinv.days": ("Days", "Päevi"),
    "cmp.recinv.equal": ("Matches", "Klapib"),
    "cmp.recinv.waiting": ("Received and not invoiced", "Kaup on käes, arve puudub"),
    "cmp.recinv.part": ("Quantity still to invoice ({qty})", "Arvelt puuduv kogus ({qty})"),
    "cmp.recinv.more": ("Extra quantity invoiced ({qty})", "Arvel on kogus {qty} võrra suurem"),
    "cmp.recinv.missing": ("Invoiced and not received", "Arve on käes, kaup puudub"),
    "cmp.recinv.price": ("Different price", "Erinev hind"),
    "cmp.recinv.amount": ("Different amount, quantity unknown", "Erinev summa, kogus teadmata"),
    "cmp.recinv.unlinked": (
        "Purchase invoices here do not name their goods receipts. The table compares totals by supplier.",
        "Siinsetel ostuarvetel puudub viide laosissetulekule. Tabelis on summad tarnijate kaupa."),
    "cmp.recinv.by_supplier": ("Supplier total", "Tarnija kokku"),
    "cmp.recinv.combined": ("Received {received} and invoiced {invoiced}.", "Kaupa saadi summas {received}, arvetel oli kokku {invoiced}."),
    "cmp.recinv.nothing": ("There is nothing open in this period.", "Sel perioodil ei ole lahtisi summasid."),
    "cmp.recinv.no_accounts": (
        "I found no goods receipt control account. I could not check for invoices without goods.",
        "Laosissetulekutelt ei leidnud ma lao vahekontot. Ma ei saanud kontrollida, milliste ostuarvete kohta pole kaup saabunud."),
    "cmp.recinv.not_found": ("I found no matching documents in this period.", "Sel perioodil ei leidnud ma vastavaid dokumente."),
    "cmp.recinv.receipts.one": ("{count} receipt", "{count} laosissetulek"),
    "cmp.recinv.receipts.few": ("{count} receipts", "{count} laosissetulekut"),
    "cmp.recinv.receipts.many": ("{count} receipts", "{count} laosissetulekut"),
    "cmp.recinv.invoices.one": ("{count} invoice", "{count} ostuarve"),
    "cmp.recinv.invoices.few": ("{count} invoices", "{count} ostuarvet"),
    "cmp.recinv.invoices.many": ("{count} invoices", "{count} ostuarvet"),
    "cmp.recinv.goods_total": (
        "As of {day}, received and not invoiced: {goods}, {waiting}. Over 30 days old: {old}.",
        "Seisuga {day} on kaup käes, aga arvet pole: {goods}, kokku {waiting}. Neist üle 30 päeva vanu: {old}."),
    "cmp.recinv.missing_total": (
        "Invoiced and not received: {bills}, {missing}.",
        "Arve on käes, aga kaupa pole: {bills}, kokku {missing}."),
    "cmp.recinv.no_supplier": (
        "Not counted: {goods} without a supplier, {amount}, for example opening stock. No invoice comes for them.",
        "Välja jäi {goods} ilma tarnijata, kokku {amount}, näiteks algsaldod. Nende kohta arvet ei tule."),
    "cmp.recinv.few_links": (
        "Only {n} of {total} receipts are linked to an invoice. If invoices are entered here without a link, "
        "this list also has goods that are already invoiced.",
        "Laosissetulekuid on {total}, neist arvega seotud ainult {n}. Kui arved sisestatakse siin ilma viiteta, "
        "on nimekirjas ka juba arveldatud kaup."),
    "cmp.recinv.most": ("Most is open with: {list}.", "Kõige rohkem on lahti: {list}."),
    "cmp.recinv.reason.price": ("Different price", "Erinev hind"),
    "cmp.recinv.reason.more": ("More units invoiced than received", "Arvel on kogus suurem"),
    "cmp.recinv.reason.amount": ("Different amount", "Erinev summa"),
    "cmp.recinv.changed": ("{reason} ({goods}). {effect}", "{reason} ({goods}). {effect}"),
    "cmp.recinv.higher": ("The invoice total is {amount} higher.", "Arvete summa on {amount} suurem."),
    "cmp.recinv.lower": ("The invoice total is {amount} lower.", "Arvete summa on {amount} väiksem."),
    "cmp.recinv.same": ("The amounts match.", "Summad klapivad."),
    "cmp.recinv.credits": ("I subtracted credit notes {numbers}.", "Lahutasin kreeditarved {numbers}."),
    "cmp.recinv.returns": ("Returns to suppliers reduced the value received by {amount}.", "Tagastused tarnijatele vähendasid kauba väärtust {amount} võrra."),
    "cmp.recinv.draft": (
        "Receipt {receipts} has unconfirmed invoices ({invoices}). I left them out of the totals.",
        "Laosissetulekuga {receipts} seotud ostuarved ({invoices}) on kinnitamata. Jätsin need summadest välja."),
    "cmp.recinv.probably": (
        "Receipt {receipts} and invoice {invoices} are probably for the same goods. I kept them separate.",
        "Laosissetulek {receipts} ja ostuarve {invoices} on tõenäoliselt sama kauba kohta. Arvestasin neid eraldi."),
    "cmp.recinv.many_drafts": (
        "{n} receipts have unconfirmed invoices, for example {invoices}. I left them out of the totals.",
        "{n} laosissetulekuga on seotud kinnitamata ostuarved, näiteks {invoices}. Jätsin need summadest välja."),
    "cmp.recinv.many_probable": (
        "{n} receipts probably belong to invoices that do not name them, for example {pairs}. I kept them separate.",
        "{n} laosissetulekut on tõenäoliselt seotud arvetega, millel viide puudub, näiteks {pairs}. Arvestasin neid eraldi."),
    "cmp.recinv.older": (
        "Invoices referring to earlier receipts outside the period ({n}) do not count as missing goods.",
        "Varasematele laosissetulekutele viitavaid arveid ({n}) ei arvestanud ma puuduva kaubana."),
    "cmp.recinv.lookback_failed": (
        "I could not read the receipts before {day}. Their invoices may stand here as goods not received.",
        "Enne {day} tehtud laosissetulekuid ei õnnestunud lugeda. Nende arved võivad siin olla puuduva kauba all."),
    "cmp.recinv.period": ("Period from {since} to {day}.", "Periood {since}–{day}."),
    "cmp.recinv.cut": (
        "The comparison is complete from {day}. I could not read earlier records in {register}.",
        "Võrdlus on täielik alates {day}. Registri „{register}“ varasemaid andmeid ei õnnestunud lugeda."),
    "cmp.recinv.rule": (
        "I match confirmed documents by receipt, order or supplier and invoice number. The table is in base currency without VAT or extra receipt costs.",
        "Seon kinnitatud dokumendid laosissetuleku, ostutellimuse või tarnija ja arvenumbri järgi. Tabeli summad on baasvaluutas ilma käibemaksu ja laosissetuleku lisakuludeta."),
    "cmp.buy.notes": ("Some supplier notes could not be read.", "Osa tarnijate märkmeid jäi lugemata."),
    "cmp.buy.denied": ("You lack access to some supplier notes.", "Sinu õigustega ei saa osa tarnijate märkmeid lugeda."),
    "cmp.buy.needed": ("Needed by", "Vaja hiljemalt"),
    "cmp.buy.quantity": ("Order quantity", "Tellimiskogus"),
    "cmp.buy.orders": ("Sales order numbers", "Müügitellimuste numbrid"),
    "cmp.buy.until": ("Planned delivery up to", "Planeeritud tarne kuni"),
    "cmp.buy.numbers": (
        "Enter one or more numbers separated by commas in {field}.",
        "Sisesta väljale „{field}“ üks või mitu numbrit. Eralda numbrid komaga."),
    "cmp.buy.variety": ("choose the variety before ordering", "vali enne tellimist teisend"),
    "cmp.buy.missing": ("no default supplier", "vaikimisi tarnija puudub"),
    "cmp.buy.places": ("needed in several warehouses: ask for one warehouse to order", "vaja mitmes laos: tellimiseks küsi ühe lao kaupa"),
    "cmp.buy.unchecked": ("supplier not checked", "tarnija on kontrollimata"),
    "cmp.buy.all": (
        "Quantities include all open sales orders for the items shown.",
        "Kogustes arvestasin näidatud artiklite kõiki avatud müügitellimusi."),
    "cmp.buy.omitted": (
        "Goods planned after {day} are left out (orders: {n}). If there is no planned date, I use the order date.",
        "Pärast kuupäeva {day} planeeritud kaup jäi välja (tellimusi: {n}). Kui tarnekuupäev puudub, kasutan tellimuse kuupäeva."),
    "cmp.buy.timeout": (
        "Time ran out while checking suppliers. Supplier and order quantities are unavailable.",
        "Tarnijate kontrollimiseks ei jätkunud aega. Tarnijad ja tellimiskogused jäid näitamata."),
    "cmp.buy.cap": (
        "The supplier is not checked for {n} of the items to buy. Make the ready purchase orders first, then ask again.",
        "Ostmist vajavatest artiklitest jäi tarnija kontrollimata: {n}. Loo kõigepealt valmis ostutellimused ja küsi siis uuesti."),
    "cmp.buy.warehouse": ("Choose one warehouse to prepare purchase orders.", "Ostutellimuste koostamiseks vali üks ladu."),
    "cmp.buy.partial": (
        "To prepare purchase orders, show the full table without filters or groups, or ask for one supplier.",
        "Ostutellimuste koostamiseks kuva kogu tabel ilma filtrite ja rühmadeta või küsi ühte tarnijat."),
    "cmp.year_close.name": ("Year closing entry", "Aasta lõpetamise kanne"),
    "cmp.year_close.comment": ("Closing entry of the year {year}", "Aasta {year} lõpetamise kanne"),
    "cmp.year_close.question": ("Is the closing entry for the year done?", "Kas aasta lõpetamise kanne on tehtud?"),
    "cmp.year_close.date": ("Any day in the fiscal year, by default the last year that ended", "Kuupäev arvestusaastal, vaikimisi viimane lõppenud arvestusaasta"),
    "cmp.year_close.result_account": ("Calculated result account", "Arvestusliku tulemuse konto"),
    "cmp.year_close.retained_account": ("Retained earnings account", "Eelmiste perioodide kasumi/kahjumi konto"),
    "cmp.year_close.bad": ("Give one account number per field.", "Anna kummaski väljas üks kontonumber."),
    "cmp.year_close.bad_date": ("Enter any day in the fiscal year as YYYY-MM-DD.",
                                "Sisesta arvestusaasta mis tahes kuupäev kujul YYYY-MM-DD."),
    "cmp.year_close.year": ("Year", "Aasta"),
    "cmp.year_close.moved": ("Moved", "Üle kantud"),
    "cmp.year_close.left": ("Left to move", "Üle kanda"),
    "cmp.year_close.entries": ("Entries", "Kanded"),
    "cmp.year_close.done": ("done", "tehtud"),
    "cmp.year_close.todo": ("to do", "tegemata"),
    "cmp.year_close.partly": ("partly", "osaliselt"),
    "cmp.year_close.open": ("not ended", "aasta kestab"),
    "cmp.year_close.locked": ("locked", "lukustatud"),
    "cmp.year_close.unknown": ("cannot say", "ei saa öelda"),
    "cmp.year_close.review": ("check next year",
                              "kontrolli järgmist aastat"),
    "cmp.year_close.later": ("The result account has entries in the next fiscal year ({entries}). They may be the closing entry for {year}. Check them first.",
                             "Arvestusliku tulemuse kontol on järgmisel arvestusaastal kandeid ({entries}). Nendega võib olla {year}. aasta tulemus juba üle kantud. Kontrolli neid kandeid esmalt."),
    "cmp.year_close.match": ("The entries in the next fiscal year ({entries}) match the remaining result for {year}.",
                             "Järgmise arvestusaasta kannete ({entries}) summa ühtib {year}. aasta tulemuse veel üle kandmata osaga."),
    "cmp.year_close.unclear": ("I could not identify a single Balance Sheet result row shared by most Profit & Loss accounts.",
                               "Ma ei leidnud bilansis üht kindlat tulemuse rida, mida kasutab enamik kasumiaruande kontosid."),
    "cmp.year_close.omitted": ("Balance Sheet row {row} omits accounts with activity ({codes}). The result cannot match Profit & Loss until you add the missing accounts to the Balance Sheet report definition.",
                               "Bilansi realt {row} puuduvad summaga kontod ({codes}). Bilansi tulemus ei saa ühtida kasumiaruande tulemusega enne, kui lisad puuduvad kontod bilansi kirjeldusse."),
    "cmp.year_close.majority": ("Result account {code} shares report row {row} with most Profit & Loss accounts.",
                                "Arvestusliku tulemuse kontol {code} ja enamikul kasumiaruande kontodel on ühine aruanderida {row}."),
    "cmp.year_close.unchecked": ("I could not check {year}.",
                                 "Ma ei saanud {year}. aastat kontrollida."),
    "cmp.year_close.calendar": ("I could not identify a single fiscal year. Check the fiscal years in Books.", "Ma ei leidnud üht kindlat arvestusaastat. Kontrolli Booksis arvestusaastaid."),
    "cmp.year_close.failed": ("I could not read {source}. No closing entry is proposed.", "Ma ei saanud andmeid lugeda ({source}). Ma ei paku lõpetamise kannet."),
    "cmp.year_close.sign": ("I could not verify the sign of the result for {year} against Profit & Loss.", "Ma ei saanud kontrollida {year}. aasta tulemuse märki kasumiaruande alusel."),
    "cmp.year_close.manual": ("Give the two accounts and the amount for an ordinary journal entry.", "Tavalise finantskande jaoks anna kaks kontot ja summa."),
    "cmp.year_close.info": ("{label} {code} comes from Company Info.", "{label} {code} on ettevõtte andmetest."),
    "cmp.year_close.common": ("Result account {code} shares report row {row} with all Profit & Loss accounts.", "Arvestusliku tulemuse kontol {code} ja kõigil kasumiaruande kontodel on ühine aruanderida {row}."),
    "cmp.year_close.choose": ("Give result_account. Matching open accounts ({n}) {codes}", "Anna result_account. Sobivad avatud kontod ({n}) {codes}"),
    "cmp.year_close.invalid": ("Account {code} is missing or closed.", "Konto {code} puudub või on suletud."),
    "cmp.year_close.income": ("Account {code} is in Profit & Loss. The entry would change the result.", "Konto {code} on kasumiaruandes. Kanne muudaks tulemust."),
    "cmp.year_close.unrelated": ("Account {code} has no report row in common with all Profit & Loss accounts.", "Kontol {code} pole kõigi kasumiaruande kontodega ühist aruanderida."),
    "cmp.year_close.carry": ("Account {code} is neither income nor cost. Its balance carries over to the next year.", "Konto {code} ei ole tulu- ega kulukonto. Saldo kandub järgmisse aastasse."),
    "cmp.year_close.before": ("Retained earnings account {code} comes from closing entry {number}.", "Eelmiste perioodide kasumi/kahjumi konto {code} on lõpetamise kandest {number}."),
    "cmp.year_close.ask": ("Give retained_account. Open equity accounts and whether the Balance Sheet includes them", "Anna retained_account. Avatud omakapitali kontod ja nende kajastumine bilansis"),
    "cmp.year_close.owners": ("The owners can decide to transfer the profit to other accounts.", "Omanike otsusel võib kasumi kanda ka teistele kontodele."),
    "cmp.year_close.same": ("Use two different accounts.", "Kasuta kaht eri kontot."),
    "cmp.year_close.missing": ("{code} · The Balance Sheet does not have this account. After the entry its totals would not match. Add the account to the Balance Sheet first (Nominal Ledger > Settings > Report Settings).",
                          "Kontot {code} ei ole bilansis. Pärast kannet ei läheks bilanss tasakaalu. Lisa konto esmalt bilanssi (Finants > Seadistused > Aruannete seadistused)."),
    "cmp.year_close.changed": ("Entries were changed after the closing entry for {year}. Correct only the difference.", "Pärast {year}. aasta lõpetamise kannet muudeti kandeid. Paranda ainult vahe."),
    "cmp.year_close.first": ("Year {year} is still open. Close the oldest year first.", "Aasta {year} on lõpetamata. Lõpeta esmalt vanim aasta."),
    "cmp.year_close.lock": ("Books cannot save the entry for {year}. You can only move the lock date forward.", "Books ei saa {year}. aasta kannet salvestada. Lukustamise kuupäeva saad ainult edasi nihutada."),
    "cmp.year_close.why": ("Use plan_record_change only after checking the year and approving the annual report. After saving, run this answer again. The amount left must be zero. If the year changes later, correct the closing entry.",
                      "Kasuta plan_record_change alles pärast aasta kontrolli ja majandusaasta aruande kinnitamist. Pärast salvestamist küsi uuesti. Üle kanda peab jääma null. Kui aasta andmed hiljem muutuvad, paranda lõpetamise kannet."),
    "cmp.stocktaking.confirmed": ("confirmed", "kinnitatud"),
    "cmp.stocktaking.name": ("Stocktaking differences", "Inventuuri vahed"),
    "cmp.stocktaking.question": ("Which counted quantities differed from the stock quantities saved on the last stocktaking?",
                                 "Milliste artiklite loendatud kogus erines viimasel inventuuril dokumendile salvestatud laokogusest?"),
    "cmp.stocktaking.number": ("Stocktaking number (default is the latest stocktaking, including drafts)",
                               "Inventuuri number (vaikimisi viimane inventuur, ka kinnitamata)"),
    "cmp.stocktaking.bad": ("Enter a positive whole number for the stocktaking.",
                            "Sisesta inventuuri numbriks positiivne täisarv."),
    "cmp.stocktaking.serial": ("Serial or batch", "Seeria- või partiinumber"),
    "cmp.stocktaking.counted": ("Counted", "Loendatud"),
    "cmp.stocktaking.books": ("Stock quantity saved on the stocktaking", "Dokumendile salvestatud laokogus"),
    "cmp.stocktaking.unknown": ("Books did not supply the stock quantity for this row. The difference is unknown.",
                                "Sellel real puudub Booksi laokogus. Vahet ei saa arvutada."),
    "cmp.stocktaking.invalid": ("I could not read the counted quantity.", "Ma ei saanud loendatud kogust lugeda."),
    "cmp.stocktaking.zero": ("The count may be zero or missing. If zero, the difference is {difference}.",
                             "Kogus võib olla null või loendamata. Kui kogus on null, on vahe {difference}."),
    "cmp.stocktaking.counts": ("Rows with differences: {different}. Unknown: {unknown}. Matching: {same}.",
                               "Erinevusega ridu: {different}. Vahe teadmata: {unknown}. Kogused ühtivad: {same}."),
    "cmp.stocktaking.all_unknown": ("I could not calculate a difference for any row ({n} in total).",
                                    "Inventuuris on {n} rida. Ühelgi real ei saa vahet arvutada."),
    "cmp.stocktaking.none": ("No counted quantities were recorded.", "Loendatud koguseid pole kirjas."),
    "cmp.stocktaking.pending": ("No counted quantities were recorded. Counting may still be pending.",
                                "Loendatud koguseid pole kirjas. Võimalik, et kaup on veel loendamata."),
    "cmp.stocktaking.incomplete": ("I could not read {source}. The result is incomplete.",
                                   "Ma ei saanud andmeid lugeda registrist „{source}“. Tulemus on osaline."),
    "cmp.stocktaking.specify": ("Enter the stocktaking number.", "Sisesta inventuuri number."),
    "cmp.stocktaking.empty": ("I found no stocktakings.", "Ma ei leidnud ühtegi inventuuri."),
    "cmp.stocktaking.missing": ("I could not find stocktaking {number}.", "Ma ei leidnud inventuuri nr {number}."),
    "cmp.stocktaking.draft": ("draft", "kinnitamata"),
    "cmp.stocktaking.title": ("Stocktaking {number} ({date}, {status})", "Inventuur nr {number} ({date}, {status})"),
    "cmp.stocktaking.effect": ("The comparison uses the stock quantity saved on the stocktaking. Today’s stock may differ. The stocktaking itself does not change stock. Check goods receipts and write-offs separately.",
                               "Võrdluse aluseks on inventuuri dokumendile salvestatud laokogus. Tänane laoseis võib erineda. Inventuur ise laoseisu ei muuda. Kontrolli eraldi laosissetulekuid ja laomahakandmisi."),
    "cmp.stocktaking.no_sum": ("The items may have different units. Compare quantities one row at a time.",
                               "Artiklitel võivad olla erinevad ühikud. Võrdle koguseid ridade kaupa."),
    "cmp.post.source": ("Found in", "Vaste asukoht"),
    "cmp.post.line": ("Posting text", "Kanderea tekst"),
    "cmp.post.header": ("Transaction comment", "Kande kommentaar"),
    "cmp.post.both": ("Both", "Mõlemad"),
    "cmp.post.unknown": ("Unknown", "Teadmata"),
    "cmp.post.unresolved": ("I could not match every posting to a transaction. The unmatched rows show the text from the Books report, up to 20 characters.",
                            "Kõiki kandeid ei saanud üheselt tuvastada. Nendel ridadel kuvatakse kuni 20 märki Booksi aruande tekstist."),
    "cmp.post.shortened": ("Books shortens posting texts to 20 characters. I could not read all the full texts.", "Books näitab kanderea tekstist ainult 20 esimest märki. Ma ei saanud kõiki tekste tervikuna lugeda."),
    "cmp.post.title": ("Postings", "Kanded"),
    "cmp.post.question": ("What was posted to account 5110?", "Millised kanded on kontol 5110?"),
    "cmp.post.account": ("Account", "Konto"),
    "cmp.post.accounts": ("One account, a range or up to 10 accounts", "Üks konto, kontovahemik või kuni 10 kontot"),
    "cmp.post.name": ("Account name", "Konto nimi"),
    "cmp.post.transaction": ("Transaction", "Kanne"),
    "cmp.post.credit": ("Credit", "Kreedit"),
    "cmp.post.balance": ("Balance", "Saldo"),
    "cmp.post.closing": ("Closing balance", "Lõppsaldo"),
    "cmp.post.who": ("Posted by", "Kande koostaja"),
    "cmp.post.start": ("Start date", "Alguskuupäev"),
    "cmp.post.end": ("End date", "Lõppkuupäev"),
    "cmp.post.none": ("No postings on account {code} in this period.", "Kontol {code} ei ole sel perioodil kandeid."),
    "cmp.post.missing": ("Account {code} was not found among the accounts you may see.", "Ma ei leidnud kontot {code} nende kontode hulgast, mida sa näed."),
    "cmp.post.empty": ("No postings match this search.", "Otsingule vastavaid kandeid ei ole."),
    "cmp.post.totals": ("Transactions in this period with the requested total (IntYc/Number)", "Selle kogusummaga kanded perioodil (IntYc/Number)"),
    "cmp.post.unread": ("I could not check all transaction totals.", "Ma ei saanud kõigi kannete kogusummasid kontrollida."),
    "cmp.post.signs": ("Some user codes are unavailable.", "Osa kasutajakoode jäi leidmata."),
    "cmp.post.shorter": ("Some user codes are unavailable. Ask for a shorter period.", "Osa kasutajakoode jäi leidmata. Vali lühem periood."),
    "cmp.post.more": ("{n} more accounts with postings", "Kandeid on veel {n} kontol"),
    "cmp.post.bad": ("Give an account, text or amount and a valid period. Without an account, use at most one year.", "Sisesta konto, tekst või summa ja sobiv periood. Kui sa kontot ei sisesta, võib periood olla kuni aasta pikk."),
    "cmp.post.fields": ("I could not verify the nominal ledger filters", "Ma ei saanud pearaamatu filtreid kontrollida"),
    "cmp.post.denied": ("Books did not allow access to the nominal ledger", "Books ei andnud juurdepääsu pearaamatule"),
    "cmp.post.layout": ("I could not read the entire nominal ledger", "Ma ei saanud kogu pearaamatut lugeda"),
    "cmp.post.none_total": ("No transaction total matches this amount in the period.", "Ühegi selle perioodi kande kogusumma ei vasta otsitud summale."),
    "cmp.post.failed": ("Books could not provide the nominal ledger", "Books ei saanud väljastada pearaamatut"),
    "cmp.post.blocked": ("{why} ({reason}). Use {call} one month at a time.", "{why} ({reason}). Kasuta {call} ühe kuu kaupa."),
    "cmp.year.rate": ("Exchange rate {day}, {code}", "Valuutakurss {day}, {code}"),
    "cmp.year.rate_ok": ("OK", "OK"),
    "cmp.year.rate_count": ("Exchange rates entered for {day}: {n} of {total}.",
        "Kuupäeva {day} valuutakursse on sisestatud {n}, vaja on {total}."),
    "cmp.year.not_yet": ("not yet", "veel sisestamata"),
    "cmp.year.rate_action": ("Enter rates in System > Registers > Exchange Rates.",
        "Sisesta kursid: Üldine > Registrid > Valuutakursid."),
    "cmp.year.rate_note": ("Without a rate for that day, Books uses the last earlier rate, usually without a warning. I check the dates and changes. This excludes supplier prepayments and accounts without a currency on the account card. {link}",
                           "Kui selle päeva kurssi pole, kasutab Books viimast varasemat kurssi, tavaliselt hoiatuseta. Kontrollin kuupäevi ja muutusi. Tarnijate ettemaksed ja valuutata kontod jäävad kontrollist välja. {link}"),
    "cmp.year.rate_unread": ("I could not check {name}.", "Kontrollimata jäi {name}."),
    "cmp.year.sales": ("Open sales invoices", "Laekumata müügiarved"),
    "cmp.year.purchases": ("Open purchase invoices", "Tasumata ostuarved"),
    "cmp.year.prepayments": ("Customer prepayments", "Klientide ettemaksed"),
    "cmp.year.accounts": ("Currency accounts", "Valuutakontod"),
    "cmp.year.base": ("base currencies", "baasvaluutad"),
    "cmp.year.base_rates": ("Base currency rates", "Baasvaluutakursid"),
    "cmp.year.rates": ("exchange rates", "valuutakursid"),
    "cmp.year.base_action": ("Check the rate between the base currencies in Books.",
                             "Kontrolli Booksis baasvaluutade omavahelist kurssi."),
    "cmp.year.age.one": ("{count} day earlier", "{count} päev varem"),
    "cmp.year.age.few": ("{count} days earlier", "{count} päeva varem"),
    "cmp.year.age.many": ("{count} days earlier", "{count} päeva varem"),
    "cmp.year.no_rate": ("I found no rate up to this date", "Selle kuupäevani ei leidnud ma ühtegi kurssi"),
    "cmp.year.jump": ("The rate changed by over 8%", "Kurss muutus üle 8%"),
    "cmp.year.old": ("Over a week old at year end", "Aasta lõpus üle nädala vana"),

    "cmp.accrual.title": ("Accruals due and not booked", "Kandmata periodiseerimised"),
    "cmp.accrual.question": ("Which accrual rows are due and not booked?",
                             "Millised periodiseerimise read on kandmata?"),
    "cmp.accrual.spec.date": ("Due through this date (default yesterday)",
                              "Tähtaeg kuni selle päevani (vaikimisi eilne)"),
    "cmp.accrual.spec.from": ("Start date for simulations", "Simulatsioonide alguskuupäev"),
    "cmp.accrual.simulation": ("Simulation", "Simulatsioon"),
    "cmp.accrual.origin": ("From", "Alusdokument"),
    "cmp.accrual.due": ("Due", "Tähtaeg"),
    "cmp.accrual.amount": ("Amount", "Summa"),
    "cmp.accrual.note": ("Note", "Märkus"),
    "cmp.accrual.as_of": ("Accruals due and not booked as of {day}", "Kandmata periodiseerimised seisuga {day}"),
    "cmp.accrual.bad": ("Use YYYY-MM-DD. Start no later than today or the due date, whichever comes first.",
                        "Kasuta kuju AAAA-KK-PP. Algus ei tohi olla tänasest ega tähtpäevast hilisem."),
    "cmp.accrual.years": ("I could not find the previous fiscal year. Give the start date for simulations.",
                          "Ma ei leidnud eelmist arvestusaastat. Sisesta simulatsioonide alguskuupäev."),
    "cmp.accrual.unread": ("I could not check {name}.", "Kontrollimata jäi {name}."),
    "cmp.accrual.simulations": ("the simulation bookings (read limit 5,000 simulations)",
                                "simulatsioonide kannete nimekiri (kuni 5000 simulatsiooni)"),
    "cmp.accrual.older": ("the number of older simulations", "varasemate simulatsioonide arv"),
    "cmp.accrual.locks": ("the transaction lock", "kannete lukustus"),
    "cmp.accrual.purchase": ("Purchase invoice", "Ostuarve"),
    "cmp.accrual.sales": ("Sales invoice", "Müügiarve"),
    "cmp.accrual.missing": ("Invoice not found", "Arvet ei leitud"),
    "cmp.accrual.unchecked": ("Invoice not checked", "Arve on kontrollimata"),
    "cmp.accrual.invalid": ("Invalidated invoice", "Tühistatud arve"),
    "cmp.accrual.credit": ("Credit note", "Kreeditarve"),
    "cmp.accrual.stage": ("Year-end adjustment, stage {n}", "Aastalõpu korrigeerimine, etapp {n}"),
    "cmp.accrual.difference": ("Debit and credit differ by {amount}", "Deebeti ja kreediti vahe on {amount}"),
    "cmp.accrual.locked": ("Locked month", "Kuu on lukus"),
    "cmp.accrual.outside": ("Outside the fiscal years in Books", "Kuupäev jääb arvestusaastatest välja"),
    "cmp.accrual.due_count.one": ("{count} accrual booking is due and not booked ({total}): {p} from purchase invoices ({purchase}), {s} from sales invoices ({sales}). It was due on {oldest}.",
        "Tähtajaks on koostamata {count} periodiseerimiskanne ({total}). Ostuarvetest {p} ({purchase}), müügiarvetest {s} ({sales}). Tähtaeg oli {oldest}."),
    "cmp.accrual.due_count.few": ("{count} accrual bookings are due and not booked ({total}): {p} from purchase invoices ({purchase}), {s} from sales invoices ({sales}). The oldest was due on {oldest}.",
        "Tähtajaks on koostamata {count} periodiseerimiskannet ({total}). Ostuarvetest {p} ({purchase}), müügiarvetest {s} ({sales}). Varaseim tähtaeg oli {oldest}."),
    "cmp.accrual.due_count.many": ("{count} accrual bookings are due and not booked ({total}): {p} from purchase invoices ({purchase}), {s} from sales invoices ({sales}). The oldest was due on {oldest}.",
        "Tähtajaks on koostamata {count} periodiseerimiskannet ({total}). Ostuarvetest {p} ({purchase}), müügiarvetest {s} ({sales}). Varaseim tähtaeg oli {oldest}."),
    "cmp.accrual.none": ("No accrual bookings made from invoices are due in the simulations I checked.",
                         "Kontrollitud simulatsioonides ei ole arvetest pärit periodiseerimiskandeid, mille tähtaeg on käes."),
    "cmp.accrual.drafts.one": ("{count} booking ({total}) has no invoice. Due on {oldest}. Check first. It may be a draft or plan.",
                               "{count} kanne ({total}) on arveta. Tähtaeg oli {oldest}. Kontrolli enne kandmist, kas see on mustand või plaan."),
    "cmp.accrual.drafts.few": ("{count} more bookings ({total}) in simulations not made from an invoice ({sims}). The oldest was due on {oldest}. They may be drafts or plans: check before booking.",
        "Veel {count} kannet ({total}) on arveta simulatsioonides ({sims}). Varaseim tähtaeg oli {oldest}. Need võivad olla mustandid või plaanid. Kontrolli enne kandmist."),
    "cmp.accrual.drafts.many": ("{count} more bookings ({total}) in simulations not made from an invoice ({sims}). The oldest was due on {oldest}. They may be drafts or plans: check before booking.",
        "Veel {count} kannet ({total}) on arveta simulatsioonides ({sims}). Varaseim tähtaeg oli {oldest}. Need võivad olla mustandid või plaanid. Kontrolli enne kandmist."),
    "cmp.accrual.uneven.one": ("Books cannot make a balanced entry for {count} booking. Debit and credit differ.",
                               "Books ei saa koostada {count} tasakaalus kannet, sest deebet ja kreedit ei võrdu."),
    "cmp.accrual.uneven.few": ("Books cannot make balanced entries for {count} bookings. Debit and credit differ.",
                               "Books ei saa koostada {count} tasakaalus kannet, sest deebet ja kreedit ei võrdu."),
    "cmp.accrual.uneven.many": ("Books cannot make balanced entries for {count} bookings. Debit and credit differ.",
                                "Books ei saa koostada {count} tasakaalus kannet, sest deebet ja kreedit ei võrdu."),
    "cmp.accrual.stages.one": ("The list shows {count} year-end adjustment separately.",
                               "Eraldi on näidatud {count} aastalõpu korrigeerimiskanne."),
    "cmp.accrual.stages.few": ("The list shows {count} year-end adjustments separately.",
                               "Eraldi on näidatud {count} aastalõpu korrigeerimiskannet."),
    "cmp.accrual.stages.many": ("The list shows {count} year-end adjustments separately.",
                                "Eraldi on näidatud {count} aastalõpu korrigeerimiskannet."),
    "cmp.accrual.range": ("I checked simulations dated from {day}. Give an earlier start date to include older ones.",
                          "Kontrollisin simulatsioone alates {day}. Varasemate kaasamiseks anna varasem alguskuupäev."),
    "cmp.accrual.older_count.one": ("Books has {count} older simulation.", "Booksis on {count} varasem simulatsioon."),
    "cmp.accrual.older_count.few": ("Books has {count} older simulations.",
                                    "Booksis on {count} varasemat simulatsiooni."),
    "cmp.accrual.older_count.many": ("Books has {count} older simulations.",
                                     "Booksis on {count} varasemat simulatsiooni."),
    "cmp.accrual.menu": ("To book them: Nominal Ledger > Registers > Simulations > Create > Create Transaction, or Nominal Ledger > Functions > Maintenance > Generate N/L Accrual Transactions.",
        "Kandmiseks vali Finants > Registrid > Simulatsioonid > Koosta > Finantskanne või Finants > Funktsioonid > Hooldus > Koosta perioodilised kanded."),

    "cmp.close.name": (
        "Check before closing the month",
        "Kontroll enne kuu sulgemist"),
    "cmp.close.question": (
        "Can I close the month? What must I check before closing the month?",
        "Kas kuu võib sulgeda? Mida kontrollida enne kuu sulgemist?"),
    "cmp.close.examples": (
        "Month close check\nIs November ready to close?\nWhat is missing before I close November?",
        "Kuu sulgemise kontroll\nKas november on sulgemiseks valmis?\nMis on enne novembri sulgemist veel tegemata?"),
    "cmp.close.result": (
        "Result",
        "Tulemus"),
    "cmp.close.sum": (
        "Sum or difference",
        "Summa või vahe"),
    "cmp.close.important": (
        "Most important",
        "Kõige olulisem"),
    "cmp.close.look": (
        "look at this",
        "vaata üle"),
    "cmp.close.unchecked": (
        "could not check",
        "kontrollimata"),
    "cmp.bills.name": (
        "Purchase invoices not confirmed",
        "Kinnitamata ostuarved"),
    "cmp.bills.question": (
        "Which purchase invoices are not confirmed?",
        "Millised ostuarved on kinnitamata?"),
    "cmp.bills.spec.month": (
        "Month of posting (YYYY-MM, default all)",
        "Kande kuu (AAAA-KK, vaikimisi kõik)"),
    "cmp.bills.bad_month": (
        "Give the month as YYYY-MM.",
        "Sisesta kuu kujul AAAA-KK."),
    "cmp.bills.sum": (
        "Purchase invoices not confirmed: {n}. Total including VAT: {amount}.",
        "Kinnitamata ostuarveid: {n}. Summa koos käibemaksuga: {amount}."),
    "cmp.bills.look": (
        "With a remark: {n}. Look at these before you confirm them.",
        "Märkusega arveid: {n}. Vaata need enne kinnitamist üle."),
    "cmp.bills.zero": (
        "the total is zero: check the rows",
        "arve summa on null: kontrolli ridu"),
    "cmp.bills.none": (
        "There are no unconfirmed purchase invoices.",
        "Kinnitamata ostuarveid ei ole."),
    "cmp.bills.unreadable": (
        "I could not read the purchase invoices, so I cannot say which are not confirmed.",
        "Ostuarveid ei õnnestunud lugeda, seega ma ei tea, millised on kinnitamata."),
    "cmp.bills.reach": (
        "I looked for the supplier's number on other invoices only for the first {n} invoices without a remark. The others are checked when it is their turn.",
        "Kontrollisin ainult esimese {n} märkuseta arve puhul, kas tarnija arve number on juba mõnel teisel arvel. Ülejäänud arveid kontrollin siis, kui nende kord tuleb."),
    "cmp.topay.name": (
        "Purchase invoices to pay",
        "Tasumist ootavad ostuarved"),
    "cmp.topay.question": (
        "What do I have to pay this week? Which supplier invoices should we pay, and which of them are overdue?",
        "Mida pean sel nädalal maksma? Millised ostuarved tuleb tasuda ja millised neist on üle tähtaja?"),
    "cmp.topay.spec.until": (
        "Due until this date (default: 7 days from today)",
        "Maksetähtaeg kuni selle päevani (vaikimisi 7 päeva pärast)"),
    "cmp.topay.spec.from": (
        "Due from this date (default: the overdue ones too)",
        "Maksetähtaeg alates sellest päevast (vaikimisi ka üle tähtaja arved)"),
    "cmp.topay.bad": (
        "Give the dates as YYYY-MM-DD. The first date cannot be later than the last one.",
        "Sisesta kuupäevad kujul AAAA-KK-PP. Esimene päev ei saa olla viimasest hilisem."),
    "cmp.topay.until": (
        "until {until}",
        "kuni {until}"),
    "cmp.topay.days": (
        "Days overdue",
        "Päevi üle tähtaja"),
    "cmp.topay.unreadable": (
        "I could not read the open purchase invoices, so I cannot say what to pay.",
        "Tasumata ostuarveid ei õnnestunud lugeda, seega ma ei tea, mida tuleb maksta."),
    "cmp.topay.none": (
        "There are no unpaid purchase invoices due {period}.",
        "Tasumata ostuarveid tähtajaga {period} ei ole."),
    "cmp.topay.no_supplier": (
        "I found no contact with the code {code}.",
        "Kontakti koodiga {code} ma ei leidnud."),
    "cmp.topay.sum": (
        "Unpaid purchase invoices due {period}: {n}. Open: {amount}.",
        "Tasumata ostuarveid tähtajaga {period}: {n}. Tasuda on {amount}."),
    "cmp.topay.late": (
        "Overdue: {n}. Open: {amount}.",
        "Neist üle tähtaja: {n}. Tasuda on {amount}."),
    "cmp.topay.look": (
        "With a remark: {n}. Look at these before you pay them.",
        "Märkusega arveid: {n}. Vaata need enne maksmist üle."),
    "cmp.topay.reach": (
        "I checked if the invoice is on hold and has a bank account only for the first {n} invoices without a remark.",
        "Kas arve on ootel ja kas pangakonto on olemas, kontrollisin ainult esimese {n} märkuseta arve puhul."),
    "cmp.topay.credit": (
        "the supplier has a credit note: {items}",
        "tarnijal on kreeditarve: {items}"),
    "cmp.topay.credits": (
        "Unused credit notes of these suppliers are not deducted: {amount}. Match them with the invoices in Books first.",
        "Nende tarnijate kasutamata kreeditarveid ei ole maha arvatud: {amount}. Seo need enne maksmist Booksis arvetega."),
    "cmp.topay.hold": (
        "the invoice is on hold",
        "arve on ootel"),
    "cmp.topay.held": (
        "part of the invoice is on hold: {amount}",
        "osa arvest on ootel: {amount}"),
    "cmp.topay.no_account": (
        "no bank account on the invoice or on the contact card",
        "pangakonto puudub nii arvel kui ka kontaktikaardil"),
    "cmp.topay.undated": (
        "Unpaid purchase invoices without a due date are not in the table: {n} ({amount}).",
        "Tabelis ei ole maksetähtajata tasumata ostuarveid: {n} ({amount})."),
    "cmp.topay.money": (
        "Money in bank and cash today: {start}. After all the invoices in the table are paid: {left}.",
        "Pangas ja kassas on täna {start}. Kui kõik tabelis olevad arved on makstud, jääb alles {left}."),
    "cmp.topay.money_ordered": (
        "Money in bank and cash today: {start}. Of this, {ordered} is on ordered payments that are not confirmed. After these and all the invoices in the table are paid: {left}.",
        "Pangas ja kassas on täna {start}. Tellitud, kuid kinnitamata tasumiste summa on {ordered}. Kui need ja kõik tabelis olevad arved on makstud, jääb alles {left}."),
    "cmp.topay.sent_other": (
        "Ordered payments in another currency are not deducted: {amounts}.",
        "Teises valuutas tellitud tasumisi ei ole maha arvatud: {amounts}."),
    "cmp.topay.no_balance": (
        "I do not know how much money there is today. {why}",
        "Ma ei tea, kui palju raha täna on. {why}"),
    "cmp.topay.books": (
        "You order the payment and send it to the bank in Books.",
        "Tasumise märgid tellituks ja saadad panka Booksis."),
    "cmp.topay.limits": (
        "Not in the table: unconfirmed purchase invoices, salaries and taxes. I cannot see prepayments to suppliers here.",
        "Tabelis ei ole kinnitamata ostuarveid, palku ega makse. Ettemakseid tarnijatele ma siin ei näe."),
    "cmp.close.topic.sales": (
        "Unconfirmed sales invoices",
        "Kinnitamata müügiarved"),
    "cmp.close.topic.purchases": (
        "Unconfirmed purchase invoices",
        "Kinnitamata ostuarved"),
    "cmp.close.topic.receipts": (
        "Unconfirmed customer receipts",
        "Kinnitamata laekumised"),
    "cmp.close.topic.payments": (
        "Unconfirmed supplier payments",
        "Kinnitamata tasumised"),
    "cmp.close.topic.customers": (
        "Sales ledger against its account",
        "Müügireskontro ja konto võrdlus"),
    "cmp.close.topic.suppliers": (
        "Purchase ledger against its account",
        "Ostureskontro ja konto võrdlus"),
    "cmp.close.topic.late": (
        "Entries made later into {month}",
        "Hiljem sisestatud kanded kuus {month}"),
    "cmp.close.ask.sales": (
        "Which sales invoices dated in {month} are not confirmed?",
        "Näita kuu {month} kinnitamata müügiarveid."),
    "cmp.close.ask.purchases": (
        "Which purchase invoices dated in {month} are not confirmed?",
        "Millised ostuarved kuupäevaga {month} on kinnitamata?"),
    "cmp.close.ask.receipts": (
        "Which customer receipts dated in {month} are not confirmed?",
        "Millised laekumised kuupäevaga {month} on kinnitamata?"),
    "cmp.close.ask.payments": (
        "Which supplier payments dated in {month} are not confirmed?",
        "Millised tasumised kuupäevaga {month} on kinnitamata?"),
    "cmp.close.ask.einvoices": (
        "Which received e-invoices dated up to {end} are not purchase invoices yet?",
        "Millistest kuni {end} saabunud e-arvetest pole veel ostuarvet tehtud?"),
    "cmp.close.ask.orders": (
        "Which orders delivered by {end} are not invoiced?",
        "Millised kuni {end} lähetatud tellimused on arveldamata?"),
    "cmp.close.ask.contracts": (
        "Which contracts are due for an invoice by {end}?",
        "Millised lepingud on seisuga {end} arveldamata?"),
    "cmp.close.ask.documents": (
        "Which stock documents dated in {month} are not confirmed?",
        "Millised laodokumendid kuupäevaga {month} on kinnitamata?"),
    "cmp.close.ask.accruals": (
        "Which accruals are due by {end} and not booked?",
        "Millised periodiseerimised on seisuga {end} tähtajaks kandmata?"),
    "cmp.close.ask.assets": (
        "Is the depreciation of {month} booked, and do the fixed assets match the ledger?",
        "Kas kuu {month} amortisatsioon on kantud ja kas põhivara klapib pearaamatuga?"),
    "cmp.close.ask.late": (
        "What was entered in {before} after we filed the VAT return?",
        "Mida sisestati kuusse {before} pärast käibedeklaratsiooni esitamist?"),
    "cmp.close.ask.vat": (
        "Is the VAT of {month} ready to file?",
        "Kas kuu {month} käibemaksuga on kõik korras?"),
    "cmp.close.ask.customers": (
        "Why does the sales ledger not match its account on {day}?",
        "Miks müügireskontro ei klapi konto saldoga seisuga {day}?"),
    "cmp.close.ask.suppliers": (
        "Why does the purchase ledger not match its account on {day}?",
        "Miks ostureskontro ei klapi konto saldoga seisuga {day}?"),
    "cmp.close.ask.stock": (
        "Why does the stock value not match the stock account on {day}?",
        "Miks laoseisu väärtus ei klapi laokontoga seisuga {day}?"),
    "cmp.close.ask.year": (
        "Are we ready for the new year {year}?",
        "Kas oleme uueks aastaks {year} valmis?"),
    "cmp.close.draft": (
        "Bookings in simulations without an invoice",
        "Kanded arveta simulatsioonides"),
    "cmp.close.stage_rows": (
        "Year-end adjustments",
        "Aastalõpu korrigeerimiskanded"),
    "cmp.close.rows": (
        "Look at these before you close {month}. Topics to look at: {look}, in order: {ok}, could not check: {left}.",
        "Vaata need enne kuu {month} sulgemist üle. Üle vaadata: {look}, korras: {ok}, kontrollimata: {left}."),
    "cmp.close.none": (
        "All {n} topics that I check are in order for {month}. I found nothing that must be fixed first.",
        "Kõik {n} teemat, mida kontrollin, on kuus {month} korras. Ma ei leidnud midagi, mida enne sulgemist parandada."),
    "cmp.close.none_read": (
        "I found nothing to fix in {month}, but I could not check everything. Not checked: {left}.",
        "Ma ei leidnud kuus {month} midagi parandada, aga kõike ma kontrollida ei saanud. Kontrollimata teemasid: {left}."),
    "cmp.close.unread": (
        "I could not read all the data for: {names}. The figures there can be incomplete.",
        "Kõiki andmeid ei õnnestunud lugeda: {names}. Sealsed arvud võivad olla poolikud."),
    "cmp.close.denied": (
        "Books gave no access to all the data for: {names}. The figures there can be incomplete.",
        "Booksis puudub õigus kõiki andmeid näha: {names}. Sealsed arvud võivad olla poolikud."),
    "cmp.close.look_partly": (
        "look at this, not everything was checked",
        "vaata üle, kõike ei kontrollitud"),
    "cmp.close.unsure": (
        "I read the data for these, but could not compare everything: {names}. The full answer says what is left out.",
        "Andmed on loetud, aga kõike ei saanud võrrelda: {names}. Mis välja jäi, näed täisvastusest."),
    "cmp.close.unvalued": (
        "For some documents I could not work out the amount in the base currency, so I could not compare them.",
        "Osal dokumentidel ei saanud summat baasvaluutas arvutada, seepärast jäid need võrdlemata."),
    "cmp.close.open": (
        "{month} is not over yet. Run this check again after the month ends.",
        "Kuu {month} ei ole veel läbi. Tee see kontroll pärast kuu lõppu uuesti."),
    "cmp.close.as_of": (
        "The balances are compared as of {day}.",
        "Saldod on võrreldud seisuga {day}."),
    "cmp.close.now": (
        "Documents, orders and contracts are as they are in Books now.",
        "Dokumendid, tellimused ja lepingud on nii, nagu need praegu Booksis on."),
    "cmp.close.closes": (
        "I closed nothing. You close the month in Books yourself, in the setting “{setting}”.",
        "Ma ei sulgenud midagi. Kuu sulged Booksis sina ise, seadistuses „{setting}“."),
    "cmp.close.not_here": (
        "Not checked here: salaries and the bank reconciliation. Check them yourself before you close.",
        "Siin ei ole kontrollitud palku ega seda, kas pangakontod klapivad väljavõttega. Kontrolli need enne sulgemist ise üle."),
    "cmp.result.name": (
        "Why the profit changed",
        "Miks kasum muutus"),
    "cmp.result.question": (
        "Why is the profit smaller than last year?",
        "Miks on kasum väiksem kui eelmisel aastal?"),
    "cmp.result.examples": (
        "Why did November make less than October?\nWhat changed our profit compared with last year?\nWhich income and costs made the profit fall?",
        "Miks kasum langes?\nMis muutis kasumit võrreldes eelmise aastaga?\nMiks teenisime novembris vähem kui oktoobris?"),
    "cmp.result.spec.sStartDate": (
        "First day of a longer period (instead of month)",
        "Pikema perioodi esimene päev (kuu asemel)"),
    "cmp.result.spec.sEndDate": (
        "Last day of that period",
        "Selle perioodi viimane päev"),
    "cmp.result.spec.against": (
        "previous = the period just before, year_ago = the same period last year (default: previous for one month, year_ago for a longer period)",
        "previous = vahetult eelnev periood, year_ago = sama periood aasta tagasi (vaikimisi ühe kuu puhul previous, pikema perioodi puhul year_ago)"),
    "cmp.result.bad": (
        "Give month as YYYY-MM, or sStartDate and sEndDate as YYYY-MM-DD: at most 12 months, and not a period that starts in the future. against is previous or year_ago.",
        "Anna month kujul AAAA-KK või sStartDate ja sEndDate kujul AAAA-KK-PP. Periood võib olla kuni 12 kuud pikk ega tohi alata tulevikus. against on previous või year_ago."),
    "cmp.result.title": (
        "Why the profit changed: {now} against {before}",
        "Miks kasum muutus: {now} võrreldes perioodiga {before}"),
    "cmp.result.what": (
        "What",
        "Rida"),
    "cmp.result.code": (
        "Account or code",
        "Konto või kood"),
    "cmp.result.now": (
        "This period",
        "See periood"),
    "cmp.result.before": (
        "Earlier period",
        "Varasem periood"),
    "cmp.result.moved": (
        "Effect on the profit",
        "Mõju kasumile"),
    "cmp.result.row.result": (
        "Profit or loss",
        "Kasum või kahjum"),
    "cmp.result.row.account": (
        "Account",
        "Konto"),
    "cmp.result.row.rest": (
        "Other accounts ({n})",
        "Muud kontod ({n})"),
    "cmp.result.row.customer": (
        "Customer, gross profit",
        "Klient, müügikate"),
    "cmp.result.row.item": (
        "Item, gross profit",
        "Artikkel, müügikate"),
    "cmp.result.smaller": (
        "The result is {sum} smaller than in {before}: {new} now, {old} then.",
        "Tulemus on {sum} võrra väiksem kui perioodil {before}: nüüd {new}, siis {old}."),
    "cmp.result.bigger": (
        "The result is {sum} bigger than in {before}: {new} now, {old} then.",
        "Tulemus on {sum} võrra suurem kui perioodil {before}: nüüd {new}, siis {old}."),
    "cmp.result.same": (
        "The result is the same as in {before}: {new}.",
        "Tulemus on sama mis perioodil {before}: {new}."),
    "cmp.result.checked": (
        "The accounts add up, to the cent, to the line “{line}” of the report “{name}” in both periods.",
        "Kontode summa klapib mõlemal perioodil sendi täpsusega aruande „{name}“ reaga „{line}“."),
    "cmp.result.unbalanced": (
        "Careful: the accounts add up to {new} and {old}, but the last line of the report “{name}”, “{line}”, shows {x} and {y}. Check the settings of that report in Books before you use these figures.",
        "Ettevaatust: kontode summad on {new} ja {old}, kuid aruande „{name}“ viimasel real „{line}“ on {x} ja {y}. Kontrolli enne nende summade kasutamist Booksis selle aruande seadistust."),
    "cmp.result.rule": (
        "The figures come from the report “{name}” in Books. Income has a plus and costs have a minus. In the last column a minus made the profit smaller.",
        "Arvud on Booksi aruandest „{name}“. Tulud on plussiga ja kulud miinusega. Viimases veerus näitab miinus, et see rida vähendas kasumit."),
    "cmp.result.statement": (
        "Profit & Loss",
        "Kasumiaruanne"),
    "cmp.result.no_report": (
        "I could not run the report “{name}” in Books, so I cannot say why the profit changed.",
        "Booksi aruannet „{name}“ ei õnnestunud koostada, seetõttu ei saa öelda, miks kasum muutus."),
    "cmp.result.no_signs": (
        "I could not read {name}. Without this I cannot tell income from costs, so I show no figures.",
        "Lugeda ei õnnestunud: {name}. Ilma selleta ei saa tulusid ja kulusid eristada, seega jäid summad näitamata."),
    "cmp.result.empty": (
        "The report “{name}” has no figures in these two periods.",
        "Aruandes „{name}“ ei ole kummalgi perioodil ühtegi summat."),
    "cmp.result.nothing": (
        "There are no figures in {period}, so the whole result of the other period counts as a change.",
        "Perioodil {period} ei ole ühtegi summat, seega läheb muutusena arvesse kogu teise perioodi tulemus."),
    "cmp.result.open": (
        "{period} is not over yet: some of its income and costs are still missing.",
        "Periood {period} ei ole veel läbi: osa tulusid ja kulusid on veel puudu."),
    "cmp.result.depreciation": (
        "Depreciation is booked in {here} ({sum}) but not in {there}.",
        "Amortisatsioon on kantud perioodil {here} ({sum}), kuid mitte perioodil {there}."),
    "cmp.result.accruals": (
        "Some accruals are not booked yet. They will change the result: {sums}.",
        "Osa periodiseerimisi on veel kandmata. Need muudavad tulemust: {sums}."),
    "cmp.result.closing": (
        "{period} has a year-end closing entry ({numbers}). It takes the result off the income and cost accounts, so the two periods cannot be compared as they are.",
        "Perioodil {period} on aasta lõpetamise kanne ({numbers}). See viib tulemuse tulude ja kulude kontodelt ära, seetõttu ei saa neid perioode otse võrrelda."),
    "cmp.result.sales": (
        "Customers and items: the {n} whose gross profit changed most, from confirmed invoices. Do not add them to the accounts. All of them are in MCP/gross-profit-by-month.",
        "Kinnitatud arvete põhjal on siin mõlema rühma {n} suurimat müügikatte muutust: klientide ja artiklite lõikes. Ära liida neid muutusi kontode summadele. Kõik muutused leiad vastusest MCP/gross-profit-by-month."),
    "cmp.result.read_signs": (
        "the setting “Presentation of Balances”",
        "seadistus „Saldoesitus“"),
    "cmp.result.read_accounts": (
        "chart of accounts",
        "kontoplaan"),
    "cmp.result.read_classes": (
        "asset classes",
        "põhivaraklassid"),
    "cmp.result.read_simulations": (
        "simulations",
        "simulatsioonid"),
    "cmp.result.read_years": (
        "fiscal years",
        "arvestusaastad"),
    "cmp.result.read_entries": (
        "ledger entries of the last day of the year",
        "aasta viimase päeva finantskanded"),
    "cmp.result.read_sales": (
        "sales invoices (customers and items are left out)",
        "müügiarved (kliendid ja artiklid jäid välja)"),
    "cmp.result.read_vat": (
        "VAT codes (customers and items are left out)",
        "käibemaksukoodid (kliendid ja artiklid jäid välja)"),
    "cmp.result.read_cards": (
        "names of customers or items",
        "klientide või artiklite nimetused"),
    "cmp.asset.name": (
        "Fixed assets check",
        "Põhivara kontroll"),
    "cmp.asset.question": (
        "Is the depreciation of the month booked? Do the fixed assets match the ledger?",
        "Kas kuu amortisatsioon on kantud? Kas põhivara klapib pearaamatuga?"),
    "cmp.asset.examples": (
        "Fixed assets check\nWhich assets have no depreciation this month?\nWhy do the fixed assets not match the balance sheet?",
        "Põhivara kontroll\nMillistel põhivaradel on selle kuu amortisatsioon kandmata?\nMiks põhivara ei klapi bilansiga?"),
    "cmp.asset.what": (
        "What",
        "Mida kontrolliti"),
    "cmp.asset.code": (
        "Asset or class",
        "Põhivara või klass"),
    "cmp.asset.asset_name": (
        "Name",
        "Nimetus"),
    "cmp.asset.account": (
        "Account",
        "Konto"),
    "cmp.asset.by_assets": (
        "By the assets",
        "Põhivara järgi"),
    "cmp.asset.in_ledger": (
        "In the ledger",
        "Pearaamatus"),
    "cmp.asset.row.not_booked": (
        "Depreciation not booked",
        "Amortisatsioon kandmata"),
    "cmp.asset.row.amount": (
        "Depreciation booked with another sum",
        "Amortisatsioon kantud teise summaga"),
    "cmp.asset.row.double": (
        "Simulation still active after the booking",
        "Pärast kannet jäi simulatsioon alles"),
    "cmp.asset.row.no_account": (
        "Class without a usable account",
        "Klassil puudub sobiv konto"),
    "cmp.asset.row.card": (
        "Books cannot depreciate this asset",
        "Books ei saa seda põhivara amortiseerida"),
    "cmp.asset.row.value": (
        "Purchase value",
        "Ostuväärtus"),
    "cmp.asset.row.used": (
        "Depreciation so far",
        "Seni arvestatud amortisatsioon"),
    "cmp.asset.row.booked": (
        "Depreciation booked",
        "Amortisatsioon kantud"),
    "cmp.asset.do.same": (
        "In order.",
        "Klapib."),
    "cmp.asset.do.not_booked": (
        "Assets: {assets}. Run “{maintenance}” in the Assets module. If you book depreciation once a quarter or a year, it can wait until then.",
        "Põhivarad: {assets}. Käivita Põhivarade moodulis hooldus „{maintenance}“. Kui kannad amortisatsiooni kord kvartalis või aastas, võib see oodata."),
    "cmp.asset.do.waits": (
        "It is in a simulation: {numbers}. Check it and make the entry from it.",
        "See on simulatsioonis: {numbers}. Kontrolli simulatsiooni ja koosta sellest kanne."),
    "cmp.asset.do.double": (
        "The depreciation of the month is booked, but this simulation is still active: {numbers}. An entry from it would book the depreciation twice.",
        "Kuu amortisatsioon on juba kantud, aga see simulatsioon on veel aktiivne: {numbers}. Kui teed sellest kande, saab amortisatsioon kaks korda kantud."),
    "cmp.asset.do.less": (
        "Less is booked than Books calculates. Look for an asset that was added or changed after the entry.",
        "Kantud on vähem, kui Books arvutab. Vaata, kas mõni põhivara lisati või seda muudeti pärast kande tegemist."),
    "cmp.asset.do.more": (
        "More is booked than Books calculates. Check if the depreciation of the month is booked twice, or if the entry also covers an earlier month or an asset that is now gone.",
        "Amortisatsiooni on kantud rohkem, kui Books arvutab. Kontrolli, kas kuu on kantud kaks korda või on kandes ka varasema kuu või sellise põhivara amortisatsioon, mida enam ei ole."),
    "cmp.asset.do.empty": (
        "Fill in the {fields} for this class in the setting “{setting}”.",
        "Lisa sellele klassile seadistuses „{setting}“: {fields}."),
    "cmp.asset.do.unknown": (
        "Not in the chart of accounts: {codes}. Add the account or correct it on the class.",
        "Kontoplaanis puudub: {codes}. Lisa konto või paranda see klassi juures."),
    "cmp.asset.do.card": (
        "Missing on the asset card: {fields}.",
        "Põhivara kaardil puudub: {fields}."),
    "cmp.asset.do.not_shown": (
        "The Balance Sheet does not show account {account}. The account has no balance, or it is missing from the Balance Sheet.",
        "Bilansis ei ole kontot {account}: kontol pole saldot või on konto bilansi kirjeldusest puudu."),
    "cmp.asset.do.value": (
        "Look for a purchase without an asset card, or for an asset bought, sold or written off without an entry.",
        "Otsi ostu, millel pole põhivara kaarti, või põhivara, mille ostust, müügist või mahakandmisest pole kannet."),
    "cmp.asset.do.used": (
        "Check if the depreciation of the earlier months is booked, and if an asset was changed or added later. Books calculates it again from the start date.",
        "Kontrolli, kas varasemate kuude amortisatsioon on kantud ja kas mõnda põhivara muudeti või lisati hiljem. Books arvutab amortisatsiooni iga kord alguskuupäevast uuesti."),
    "cmp.asset.do.explained": (
        "The difference comes from this month's depreciation row above.",
        "Vahe tuleb selle kuu amortisatsioonist, vaata rida ülal."),
    "cmp.asset.maintenance": (
        "Create Depreciation Transactions",
        "Koosta amortisatsiooni kanded"),
    "cmp.asset.setting": (
        "Assets N/L Classes",
        "Põhivaraklassid"),
    "cmp.asset.field.Asset1Acc": (
        "asset account",
        "põhivara konto"),
    "cmp.asset.field.Depr1Acc": (
        "depreciation account",
        "amortisatsiooni konto"),
    "cmp.asset.field.Cost1Acc": (
        "cost account",
        "kulukonto"),
    "cmp.asset.card.value": (
        "purchase value",
        "ostuväärtus"),
    "cmp.asset.card.class": (
        "class",
        "põhivaraklass"),
    "cmp.asset.card.model": (
        "depreciation model",
        "amortisatsioonimudel"),
    "cmp.asset.card.start": (
        "start date",
        "alguskuupäev"),
    "cmp.asset.card.percent": (
        "percentage or years on the depreciation model",
        "amortisatsioonimudeli protsent või aastad"),
    "cmp.asset.read_assets": (
        "asset cards",
        "põhivara kaardid"),
    "cmp.asset.read_classes": (
        "asset classes",
        "põhivaraklassid"),
    "cmp.asset.read_categories": (
        "asset categories",
        "põhivarakategooriad"),
    "cmp.asset.read_models": (
        "depreciation models",
        "amortisatsioonimudelid"),
    "cmp.asset.read_disposals": (
        "asset disposals",
        "põhivara mahakandmised"),
    "cmp.asset.read_revaluations": (
        "asset revaluations",
        "põhivara ümberhindlused"),
    "cmp.asset.read_entries": (
        "entries of the month",
        "kuu kanded"),
    "cmp.asset.read_simulations": (
        "simulations of the month",
        "kuu simulatsioonid"),
    "cmp.asset.read_years": (
        "fiscal years",
        "arvestusaastad"),
    "cmp.asset.read_accounts": (
        "chart of accounts",
        "kontoplaan"),
    "cmp.asset.read_report": (
        "the report “Depreciations Report”",
        "aruanne „Amortisatsiooni aruanne“"),
    "cmp.asset.none": (
        "There are no fixed assets in Excellent Books, so there is nothing to check.",
        "Excellent Booksis pole ühtegi põhivara, seega pole midagi kontrollida."),
    "cmp.asset.unreadable": (
        "I could not check the fixed assets, because I could not read: {names}.",
        "Põhivara ei saanud kontrollida, sest lugeda ei õnnestunud: {names}."),
    "cmp.asset.unread": (
        "Not checked, because I could not read: {names}.",
        "Osa jäi kontrollimata, sest lugeda ei õnnestunud: {names}."),
    "cmp.asset.sum": (
        "Depreciation for {month}: Books calculates {calculated}, booked {booked}.",
        "Amortisatsioon kuus {month}: Books arvutab {calculated}, kantud on {booked}."),
    "cmp.asset.fine": (
        "The fixed assets are in order. I found nothing to fix.",
        "Põhivaraga on kõik korras. Ma ei leidnud midagi parandada."),
    "cmp.asset.fine_partly": (
        "I found nothing to fix in what I could check.",
        "Selles, mida sain kontrollida, ma midagi parandada ei leidnud."),
    "cmp.asset.how.model": (
        "The booked sum matches the calculation by the period of the depreciation model.",
        "Kantud summa klapib, kui arvutada amortisatsioonimudeli perioodi järgi."),
    "cmp.asset.how.days": (
        "The booked sum matches the calculation by days.",
        "Kantud summa klapib, kui arvutada päevade järgi."),
    "cmp.asset.how.quarter": (
        "The booked sum matches the depreciation from the start of the quarter to the end of this month.",
        "Kantud summa vastab amortisatsioonile kvartali algusest selle kuu lõpuni."),
    "cmp.asset.how.year": (
        "The booked sum matches the depreciation from the start of the fiscal year to the end of this month.",
        "Kantud summa vastab amortisatsioonile arvestusaasta algusest selle kuu lõpuni."),
    "cmp.asset.no_sheet": (
        "I could not read the Balance Sheet, so I did not compare the values with the ledger.",
        "Bilanssi ei õnnestunud lugeda, seepärast jäid väärtused pearaamatuga võrdlemata."),
    "cmp.asset.left.both": (
        "Values not compared on account {codes}: the class uses one account for the asset and its depreciation.",
        "Väärtused jäid kontol {codes} võrdlemata: klassil on põhivara ja amortisatsiooni jaoks sama konto."),
    "cmp.asset.left.revalued": (
        "Values not compared on account {codes}: an asset there was revalued.",
        "Väärtused jäid kontol {codes} võrdlemata: seal on ümberhinnatud põhivara."),
    "cmp.asset.left.partly": (
        "Values not compared on account {codes}: a part of an asset there was sold or written off.",
        "Väärtused jäid kontol {codes} võrdlemata: osa sealsest põhivarast on müüdud või maha kantud."),
    "cmp.asset.left.unknown": (
        "Values not compared on account {codes}: the Depreciations Report does not show every asset there.",
        "Väärtused jäid kontol {codes} võrdlemata: amortisatsiooni aruandes pole kõiki sealseid põhivarasid."),
    "cmp.asset.left.sold": (
        "Depreciation of the month not compared on account {codes}: an asset there was sold or written off in the month.",
        "Kuu amortisatsioon jäi kontol {codes} võrdlemata: sealne põhivara müüdi või kanti selles kuus maha."),
    "cmp.asset.left.inactive": (
        "Depreciation so far not compared on account {codes}: an inactive asset there may or may not be depreciated.",
        "Seni arvestatud amortisatsioon jäi kontol {codes} võrdlemata: seal on mitteaktiivne põhivara ja pole teada, kas seda amortiseeritakse."),
    "cmp.asset.resting": (
        "Inactive assets, not checked for missing depreciation: {names}.",
        "Mitteaktiivsed põhivarad, mille puhul ei kontrollitud, kas amortisatsioon on kandmata: {names}."),
    "cmp.asset.rule": (
        "The figures of the assets come from the Depreciations Report in Books, with depreciation model 1. The booked sum is the total of the entries of the month on the depreciation account. A difference of a cent for each asset counts as rounding.",
        "Põhivara summad tulevad Booksi aruandest „Amortisatsiooni aruanne“, amortisatsioonimudeli 1 järgi. Kantud summa on kuu kannete summa amortisatsiooni kontol. Ühesendine vahe põhivara kohta loetakse ümardamiseks."),
    "cmp.approval.name": ("My approvals", "Minu kooskõlastused"),
    "cmp.approval.links": ("I could not check the approvers.", "Kooskõlastajaid ei saanud kontrollida."),
    "cmp.approval.question": ("What is waiting for my approval?", "Mis ootab minu kooskõlastust?"),
    "cmp.approval.spec": ("Leave blank for my approvals or give a document, e.g. VIVc:482.", "Oma kooskõlastuste vaatamiseks jätke väli tühjaks või märkige dokument, nt VIVc:482."),
    "cmp.approval.identity": ("I could not identify the signed-in person. No approvals are shown.", "Sisseloginud isikut ei õnnestunud tuvastada. Kooskõlastusi ei kuvata."),
    "cmp.approval.order": ("Sales order", "Müügitellimus"),
    "cmp.approval.partner": ("Partner", "Partner"),
    "cmp.approval.person": ("Approver", "Kooskõlastaja"),
    "cmp.approval.decision": ("Decision", "Otsus"),
    "cmp.approval.since": ("Waiting since", "Ootel alates"),
    "cmp.approval.hidden": ("Approval activities omitted for privacy or because I could not verify the document link: {n}.", "Privaatsuse või kontrollimata dokumendiseose tõttu jäid välja järgmised kooskõlastustegevused: {n}."),
    "cmp.approval.more": ("Additional approval activities I did not check: {n}.", "Kontrollimata jäi veel {n} kooskõlastustegevust."),
    "cmp.approval.unread": ("I could not check approvals in Excellent Books.", "Kooskõlastusi ei saanud Excellent Booksis kontrollida."),
    "cmp.approval.none": ("No documents are waiting for your approval.", "Ükski dokument ei oota teie kooskõlastust."),
    "cmp.approval.no_sum": ("Approval amounts can cover different documents and currencies. Check each amount separately.", "Dokumentide liigid ja valuutad võivad erineda. Kontrollige iga summat eraldi."),
    "cmp.approval.not_required": ("Approval not required", "Kooskõlastust pole vaja"),
    "cmp.approval.not_sent": ("Not sent for approval", "Kooskõlastamiseks saatmata"),
    "cmp.approval.waiting": ("Waiting for approval", "Ootab kooskõlastust"),
    "cmp.approval.open": ("Pending", "Ootel"),
    "cmp.approval.approved": ("Approved", "Kooskõlastatud"),
    "cmp.approval.rejected": ("Rejected", "Tagasi lükatud"),
    "cmp.approval.not_needed": ("Not needed", "Pole enam vaja"),
    "cmp.approval.cancelled": ("Cancelled", "Tühistatud"),
    "cmp.approval.unknown": ("Unknown", "Teadmata"),
    "cmp.approval.decide": ("Name the document you want to approve or reject. Make your decision on the approval page.", "Nimetage dokument, mille soovite kooskõlastada või tagasi lükata. Tehke otsus kinnituslehel."),
    "cmp.approval.no_status": ("Books does not give the approval status of purchase orders and goods receipts to this connection. The rows show the approvers.", "Books ei edasta selle ühenduse kaudu ostutellimuste ega laosissetulekute kooskõlastuse olekut. Ridadel näete kooskõlastajaid."),
    "cmp.approval.wait": ("It waits for your decision. You can approve or reject it on the approval page: ask for it here in the chat.", "Dokument ootab teie otsust. Saate selle kooskõlastada või tagasi lükata kinnituslehel. Küsige lehe linki siin vestluses."),
    "cmp.approval.revise": ("Contact the approver before correcting the document.", "Enne dokumendi parandamist võtke ühendust kooskõlastajaga."),
    "cmp.approval.confirmed": ("This document is already confirmed.",
                                "See dokument on juba kinnitatud."),
    "cmp.approval.try_confirm": ("The approval rules do not hold this document back. To see another reason, plan the confirmation: Books names it.",
                                  "Kooskõlastusreeglid ei takista selle dokumendi kinnitamist. Muu põhjuse leidmiseks paluge koostada kinnitamise eelvaade. Books näitab põhjust."),
    "cmp.approval.done": ("No further approval is needed. Check whether Books has already confirmed the document.", "Rohkem kooskõlastusi pole vaja. Kontrollige, kas dokument on Booksis juba kinnitatud."),
    "cmp.today.name": (
        "What needs me today",
        "Mis vajab täna tähelepanu"),
    "cmp.today.question": (
        "What needs my attention today? What is urgent?",
        "Mida pean täna tegema? Mis on kiire?"),
    "cmp.today.examples": (
        "Morning overview\nWhat should I do first today?\nWhat needs attention in sales, purchases, stock or money today?",
        "Hommikune ülevaade\nMis vajab täna minu tähelepanu?\nMis on täna kõige kiirem?\nMis vajab täna tähelepanu müügis, ostus, laos või rahaasjades?"),
    "cmp.today.spec.area": (
        "Only one part: sales, purchases, stock or money (default: all)",
        "Ainult üks osa: sales (müük), purchases (ostud), stock (ladu) või money (raha). Vaikimisi kõik"),
    "cmp.today.bad": (
        "Set area to sales, purchases, stock or money.",
        "Pane area väärtuseks sales, purchases, stock või money."),
    "cmp.today.what": (
        "What",
        "Teema"),
    "cmp.today.count": (
        "How many",
        "Mitu"),
    "cmp.today.sum": (
        "Sum",
        "Summa"),
    "cmp.today.urgent": (
        "Most urgent",
        "Kõige kiiremad"),
    "cmp.today.ask": (
        "Ask next",
        "Küsi edasi"),
    "cmp.today.topic.money": (
        "Money runs short",
        "Raha ei jätku"),
    "cmp.today.topic.bills": (
        "Purchase invoices overdue or due in 7 days",
        "Ostuarved, mille maksetähtaeg on möödas või saabub 7 päeva jooksul"),
    "cmp.today.topic.deliver": (
        "Orders that can go out today",
        "Tellimused, mille saab täna välja saata"),
    "cmp.today.topic.invoice": (
        "Orders delivered and not invoiced",
        "Lähetatud ja arveldamata tellimused"),
    "cmp.today.topic.lasts": (
        "Items that run out in the next 30 days",
        "Kaup, mis saab 30 päeva jooksul otsa"),
    "cmp.today.topic.late": (
        "Late purchase orders",
        "Hilinenud ostutellimused"),
    "cmp.today.topic.remind": (
        "Customers to remind about overdue invoices",
        "Kliendid, kellele saata meeldetuletus arvete kohta, mille maksetähtaeg on möödas"),
    "cmp.today.topic.receipts": (
        "Unpaid sales invoices on unconfirmed receipts",
        "Tasumata müügiarved kinnitamata laekumistel"),
    "cmp.today.topic.payments": (
        "Unpaid purchase invoices on unconfirmed payments",
        "Tasumata ostuarved kinnitamata tasumistel"),
    "cmp.today.topic.contracts": (
        "Contracts to invoice",
        "Arveldamata lepingud"),
    "cmp.today.topic.einvoices": (
        "E-invoices without a purchase invoice",
        "E-arved, millest pole veel ostuarvet tehtud"),
    "cmp.today.topic.quotations": (
        "Quotations to follow up",
        "Pakkumised, mille kohta kliendilt üle küsida"),
    "cmp.today.topic.documents": (
        "Stock documents not confirmed for more than 7 days",
        "Üle 7 päeva kinnitamata laodokumendid"),
    "cmp.today.ask.bills": (
        "Which purchase invoices are overdue or due in the next 7 days?",
        "Millised tasumata ostuarved on üle tähtaja või tuleb maksta 7 päeva jooksul?"),
    "cmp.today.ask.receipts": (
        "Which unpaid sales invoices are on an unconfirmed receipt?",
        "Millised tasumata müügiarved on kinnitamata laekumisel?"),
    "cmp.today.ask.payments": (
        "Which unpaid purchase invoices are on an unconfirmed payment?",
        "Millised tasumata ostuarved on kinnitamata tasumisel?"),
    "cmp.today.due": (
        "due {day}",
        "tähtaeg {day}"),
    "cmp.today.no_due": (
        "no due date",
        "tähtaeg puudub"),
    "cmp.today.overdue": (
        "overdue already: {n}",
        "tähtaeg juba möödas: {n}"),
    "cmp.today.ordered": (
        "ordered {day}",
        "tellitud {day}"),
    "cmp.today.waits": (
        "a customer waits",
        "klient ootab"),
    "cmp.today.days": (
        "days overdue: {n}",
        "päevi üle tähtaja: {n}"),
    "cmp.today.since": (
        "since {day}",
        "alates {day}"),
    "cmp.today.slower": (
        "if customers pay as late as usual",
        "kui kliendid maksavad sama hilja kui tavaliselt"),
    "cmp.today.unpaid": (
        "if customers do not pay their overdue invoices",
        "kui kliendid ei maksa arveid, mille tähtaeg on möödas"),
    "cmp.today.rows": (
        "Topics that need you: {n}. The most urgent comes first. The question at the end of a row opens the full list.",
        "Teemasid, mis vajavad tähelepanu: {n}. Kõige kiirem on esimene. Rea lõpus olev küsimus avab kogu loendi."),
    "cmp.today.none": (
        "Nothing is urgent today. I checked: {names}.",
        "Täna ei ole midagi kiiret. Kontrollisin: {names}."),
    "cmp.today.none_read": (
        "I found nothing urgent, but I could not check everything.",
        "Ma ei leidnud midagi kiiret, aga kõike ma kontrollida ei saanud."),
    "cmp.today.slow": (
        "I ran out of time for: {names}. Ask about each of them separately.",
        "Aega ei jätkunud: {names}. Küsi nende kohta eraldi."),
    "cmp.today.unread": (
        "I could not read everything for: {names}. A row can be missing or incomplete.",
        "Kõiki andmeid ei õnnestunud lugeda: {names}. Rida võib puududa või olla poolik."),
    "cmp.today.denied": (
        "Books gave no access to all the data for: {names}. A row can be missing or incomplete.",
        "Booksis puudub õigus kõiki andmeid näha: {names}. Rida võib puududa või olla poolik."),
    "cmp.today.basis": (
        "Sums are in {base}. If a row also has amounts in other currencies, it has no sum.",
        "Summad on valuutas {base}. Kui teemas on ka teiste valuutade summasid, jääb summa tühjaks."),
    "cmp.today.limits": (
        "Not here: activities, e-mails and salaries. I changed nothing in Books.",
        "Siin ei ole tegevusi, e-kirju ega palku. Booksis ma midagi ei muutnud."),
    "cmp.deliver.name": ("What can be delivered today", "Mida saab täna välja saata"),
    "cmp.deliver.question": (
        "What can I deliver today? Which orders can we ship now?",
        "Mida saan täna välja saata? Millised tellimused saab kohe lähetada?"),
    "cmp.deliver.spec.order": (
        "Order number: show only this order",
        "Tellimuse number: näita ainult seda tellimust"),
    "cmp.deliver.spec.item": (
        "Item code: show only the orders that need this item",
        "Artiklikood: näita ainult tellimusi, millel see artikkel on"),
    "cmp.deliver.spec.customer": (
        "Customer code: show only the orders of this customer",
        "Kliendi kood: näita ainult selle kliendi tellimusi"),
    "cmp.deliver.answer": ("Can it go today", "Kas saab täna saata"),
    "cmp.deliver.missing": ("What is missing", "Mis on puudu"),
    "cmp.deliver.full": ("in full", "täies mahus"),
    "cmp.deliver.part": ("in part", "osaliselt"),
    "cmp.deliver.none": ("not at all", "üldse mitte"),
    "cmp.deliver.confirm": ("only confirm the delivery", "ainult lähetus kinnitada"),
    "cmp.deliver.stopped": ("stopped", "seisab"),
    "cmp.deliver.unchecked": ("not checked", "kontrollimata"),
    "cmp.deliver.sum": (
        "Orders today: {full} can go in full, {part} in part, {none} not at all.",
        "Tellimused täna: täies mahus saab välja saata {full}, osaliselt {part}, üldse mitte {none}."),
    "cmp.deliver.sum_confirm": (
        "Only the delivery needs to be confirmed: {n}.",
        "Lähetus on olemas ja vajab ainult kinnitamist: {n}."),
    "cmp.deliver.sum_stopped": (
        "Stopped, because the customer is on hold or closed: {n}.",
        "Seisab, sest klient on ootel või suletud: {n}."),
    "cmp.deliver.sum_unchecked": (
        "Not checked, because of a structured item, a variety or a missing item card: {n}.",
        "Kontrollimata, sest real on struktuurartikkel või teisend või puudub artiklikaart: {n}."),
    "cmp.deliver.same_goods": (
        "They may need the same goods as the other orders.",
        "Neil võib vaja olla sama kaupa mis teistel tellimustel."),
    "cmp.deliver.shared": (
        "The Books report “Deliverable List” can show more orders, because it promises the same stock to every order. Here each piece goes to one order only.",
        "Booksi aruanne „Lähetatavad tellimused“ võib näidata rohkem tellimusi, sest see lubab sama kauba igale tellimusele. Siin on iga ühik arvestatud ainult ühele tellimusele."),
    "cmp.deliver.scarce": ("{item}: wanted {wanted}, free {free}", "{item}: soovitud {wanted}, vaba {free}"),
    "cmp.deliver.order": (
        "Several orders want the same goods: {items}. An order marked as reserved comes first, then the earliest planned date. An order without that date counts by its order date.",
        "Sama kaupa tahab mitu tellimust: {items}. Esimesena saab kauba reserveeritud tellimus, seejärel varaseima planeeritud kuupäevaga tellimus. Kui seda kuupäeva pole, loeb tellimuse kuupäev."),
    "cmp.deliver.elsewhere": ("other warehouses have {q}", "teistes ladudes on {q}"),
    "cmp.deliver.wait": ("delivery {n} is not confirmed", "lähetus {n} on kinnitamata"),
    "cmp.deliver.day": (
        "Books refuses today's date: later stock record {day}",
        "Books ei luba kasutada tänast kuupäeva: hilisem laokanne {day}"),
    "cmp.deliver.later": (
        "Books refuses today's date for these goods, because a later stock record exists: {items}.",
        "Tänase kuupäevaga Books neid kaupu lähetada ei lase, sest on olemas hilisem laokanne: {items}."),
    "cmp.deliver.serial": (
        "Enter the serial or batch number before you confirm the delivery. Orders: {orders}.",
        "Sisesta enne lähetuse kinnitamist seeria- või partiinumber. Tellimusi: {orders}."),
    "cmp.deliver.main": (
        "Orders without a warehouse: {n}. I used the main warehouse {main}.",
        "Laota tellimusi: {n}. Nende puhul arvestasin pealaoga {main}."),
    "cmp.deliver.basis": (
        "This covers the stocked goods on the orders that Books marks as open. Unconfirmed orders are included.",
        "Arvesse lähevad laoartiklid tellimustel, mille Books on märkinud avatuks. Ka kinnitamata tellimused on sees."),
    "cmp.deliver.no_orders": (
        "I found no open order with goods left to deliver.",
        "Ma ei leidnud ühtegi avatud tellimust, millel on kaupa lähetada."),
    "cmp.deliver.unreadable": (
        "I cannot say what can be delivered, because I could not read: {names}.",
        "Ma ei saa öelda, mida saab välja saata, sest lugeda ei õnnestunud: {names}."),
    "cmp.deliver.unread": (
        "I could not check: {names}. This can change the answer.",
        "Kontrollida ei õnnestunud: {names}. See võib vastust muuta."),
    "cmp.deliver.read_orders": ("open sales orders", "avatud müügitellimused"),
    "cmp.deliver.read_deliveries": ("unconfirmed deliveries", "kinnitamata lähetused"),
    "cmp.deliver.read_plans": ("the setting for planned dates", "planeeritud kuupäevade seadistus"),
    "cmp.deliver.read_reservations": ("stock reservations", "kauba reserveeringud"),

    "cmp.rise.name": ("Purchase prices that went up", "Tõusnud ostuhinnad"),
    "cmp.rise.question": (
        "Which purchase prices went up, how much more do we pay, and which sales prices are now too low?",
        "Millised ostuhinnad on tõusnud, kui palju me nüüd rohkem maksame ja millised müügihinnad on liiga madalad?"),
    "cmp.rise.spec.supplier": ("Supplier code: only this supplier", "Tarnija kood: ainult see tarnija"),
    "cmp.rise.spec.item": (
        "Item code: only this item, also when its price did not go up",
        "Artiklikood: ainult see artikkel, ka siis, kui hind ei ole tõusnud"),
    "cmp.rise.spec.days": (
        "Purchases of how many last days show the price now (default 90)",
        "Mitme viimase päeva ostud näitavad praegust hinda (vaikimisi 90)"),
    "cmp.rise.spec.min_percent": ("Smallest rise to show, in percent (default 2)", "Väikseim näidatav hinnatõus protsentides (vaikimisi 2)"),
    "cmp.rise.before": ("Price before", "Hind enne"),
    "cmp.rise.now": ("Price now", "Hind nüüd"),
    "cmp.rise.rise": ("Rise", "Hinnatõus"),
    "cmp.rise.percent": ("Rise %", "Hinnatõus %"),
    "cmp.rise.bought": ("Quantity bought", "Ostetud kogus"),
    "cmp.rise.receipts": ("Goods receipts", "Laosissetulekuid"),
    "cmp.rise.extra": ("Extra cost", "Lisakulu"),
    "cmp.rise.sale": ("Sales price", "Müügihind"),
    "cmp.rise.margin_before": ("Margin % before", "Kate % enne"),
    "cmp.rise.margin_now": ("Margin % now", "Kate % nüüd"),
    "cmp.rise.one": ("only one purchase: this may be no lasting rise", "ainult üks ost: hinnatõus ei pruugi jääda püsima"),
    "cmp.rise.last": ("last price {price} on {day}", "viimane hind {price} ({day})"),
    "cmp.rise.below": ("sales price is below the purchase price", "müügihind on ostuhinnast madalam"),
    "cmp.rise.thin": ("margin is under {n} %", "kate on alla {n} %"),
    "cmp.rise.bad_percent": ("Give a number from 0 to {most} for {field}.", "Anna väljale „{field}“ arv vahemikus 0 kuni {most}."),
    "cmp.rise.no_table": (
        "I cannot say which purchase prices went up, because I could not read: {names}. Fewer days or one supplier can help.",
        "Ma ei saa öelda, millised ostuhinnad on tõusnud, sest lugeda ei õnnestunud: {names}. Abiks võib olla väiksem päevade arv või üks tarnija."),
    "cmp.rise.sum": (
        "Purchase prices that went up by {percent} % or more: {n}. Prices compared: {all}. The purchases since {day} cost {amount} more than at the prices before.",
        "Vähemalt {percent} % tõusnud ostuhindu: {n}. Võrreldud hindu: {all}. Alates {day} ostetud kaup läks varasemate hindadega võrreldes maksma {amount} rohkem."),
    "cmp.rise.biggest": ("Most extra cost: {names}.", "Kõige suurem lisakulu: {names}."),
    "cmp.rise.none": (
        "No purchase price went up by {percent} % or more. Prices compared: {all}.",
        "Ükski ostuhind ei ole tõusnud {percent} % või rohkem. Võrreldud hindu: {all}."),
    "cmp.rise.nothing": (
        "I have no prices to compare: no item was bought from the same supplier both from {start} to {end} and in the year before.",
        "Hindu ei ole millegagi võrrelda: ühtegi artiklit ei ostetud samalt tarnijalt nii vahemikus {start} – {end} kui ka sellele eelnenud aasta jooksul."),
    "cmp.rise.low": (
        "Sales price below the new purchase price: {below}. Margin under {n} %: {thin}.",
        "Müügihind on uuest ostuhinnast madalam: {below}. Kate on alla {n} %: {thin}."),
    "cmp.rise.fell": (
        "Purchase prices that went down by {percent} % or more: {n}. They are not in the table.",
        "Vähemalt {percent} % langenud ostuhindu: {n}. Neid tabelis ei ole."),
    "cmp.rise.new": (
        "Items bought since {day} that have no earlier price from the same supplier: {n}. I cannot compare them.",
        "Alates {day} ostetud artikleid, millel ei ole samalt tarnijalt varasemat hinda: {n}. Neid ei saa võrrelda."),
    "cmp.rise.cut": (
        "I could not read all goods receipts. The prices before are only from {day} on.",
        "Kõiki laosissetulekuid lugeda ei õnnestunud. Varasemad hinnad on arvestatud alles alates {day}."),
    "cmp.rise.cards_cut": (
        "There was no time to read {n} item cards. Those rows have no item name and no sales price.",
        "Aega jäi puudu, et lugeda {n} artiklikaarti. Nendel ridadel puuduvad artikli nimetus ja müügihind."),
    "cmp.rise.no_sale": (
        "Listed items without a usable sales price on the item card: {n}.",
        "Tabelis on artikleid, mille kaardil ei ole kasutatavat müügihinda: {n}."),
    "cmp.rise.left_out": ("Not in the comparison: {items}.", "Võrdlusest on välja jäänud: {items}."),
    "cmp.rise.out.supplier": ("goods receipts without a supplier", "tarnijata laosissetulekud"),
    "cmp.rise.out.rate": ("goods receipts in another currency without a rate", "teises valuutas laosissetulekud, millel puudub kurss"),
    "cmp.rise.out.free": ("rows without a price", "ilma hinnata read"),
    "cmp.rise.out.vat": ("prices with VAT whose VAT rate I could not find", "käibemaksuga hinnad, mille maksumäära ma ei leidnud"),
    "cmp.rise.read_AccBlock": ("the setting that says if sales prices include VAT", "seadistus, mis määrab, kas müügihinnad sisaldavad käibemaksu"),
    "cmp.rise.read_ITVc": ("item groups", "artikliklassid"),
    "cmp.rise.read_VATCodeBlock": ("VAT rates", "käibemaksumäärad"),
    "cmp.rise.basis": (
        "Price now: the average of confirmed goods receipts from {start} to {end}. Price before: the average from {first} to {last}. A big quantity counts more than a small one. It is the supplier's price for one stock unit in the base currency, without VAT, freight and customs.",
        "Hind nüüd on kinnitatud laosissetulekute keskmine vahemikus {start} – {end}, hind enne vahemikus {first} – {last}. Suurem kogus mõjutab keskmist rohkem. See on tarnija hind ühe laoühiku kohta baasvaluutas, ilma käibemaksu, transpordi- ja tollikuluta."),
    "cmp.rise.limits": (
        "The sales price is the base price on the item card without VAT. The margin does not know price lists, discounts, freight and customs. For price lists, ask which items have a price below cost.",
        "Müügihind on artiklikaardi baashind ilma käibemaksuta. Kate ei arvesta hinnakirju, allahindlusi, transpordi- ega tollikulu. Hinnakirjade kohta küsi, milliste artiklite hind on alla omahinna."),

    "cmp.newprice.name": ("New sales prices", "Uued müügihinnad"),
    "cmp.newprice.question": (
        "Suggest new sales prices for the items whose purchase price went up.",
        "Paku uued müügihinnad artiklitele, mille ostuhind on tõusnud."),
    "cmp.newprice.spec.margin": (
        "Margin in percent that every price must have, for example 30. Without it each price keeps the margin it had before the rise",
        "Kate protsentides, mis igal hinnal peab olema, näiteks 30. Ilma selleta jääb igale hinnale tõusueelne kate"),
    "cmp.newprice.spec.item": ("Item code: only this item", "Artiklikood: ainult see artikkel"),
    "cmp.newprice.bad_margin": (
        "Give the margin as a percent from 0 to under 100, for example 30.", "Anna kate protsentides: vähemalt 0 ja alla 100, näiteks 30."),
    "cmp.newprice.price": ("Sales price now", "Müügihind praegu"),
    "cmp.newprice.cost_before": ("Purchase price before", "Ostuhind enne"),
    "cmp.newprice.cost_now": ("Purchase price now", "Ostuhind nüüd"),
    "cmp.newprice.new": ("Suggested price", "Soovitatav hind"),
    "cmp.newprice.after": ("Margin % after", "Kate % pärast"),
    "cmp.newprice.base": ("base price", "baashind"),
    "cmp.newprice.below": ("was below the purchase price already before the rise", "oli juba enne tõusu ostuhinnast madalam"),
    "cmp.newprice.changed": ("the base price was changed on {day}", "baashinda muudeti {day}"),
    "cmp.newprice.suppliers": ("average purchase price of {n} suppliers", "{n} tarnija keskmine ostuhind"),
    "cmp.newprice.cheaper": (
        "check first: the last purchase price was only {price} on {day}, not higher than before", "kontrolli enne: viimane ostuhind oli ainult {price} ({day}), mitte kõrgem kui varem"),
    "cmp.newprice.sum": (
        "Items whose purchase price went up by {percent} % or more: {items}. Suggested new prices: {n}.",
        "Artikleid, mille ostuhind on tõusnud vähemalt {percent} %: {items}. Uute hindade soovitusi: {n}."),
    "cmp.newprice.keep": (
        "These are suggestions, you decide. A suggested price keeps the margin % that the price had with the old purchase price. It is rounded up.",
        "Need on soovitused, otsustad sina. Soovitatav hind hoiab sama kateprotsendi, mis hinnal oli vana ostuhinna juures. Hind on ümardatud ülespoole."),
    "cmp.newprice.rule_margin": (
        "These are suggestions, you decide. A suggested price gives a margin of {margin} %. It is rounded up.",
        "Need on soovitused, otsustad sina. Soovitatava hinnaga on kate {margin} %. Hind on ümardatud ülespoole."),
    "cmp.newprice.again": (
        "I cannot see when a price on a price list was last changed. If you have raised it already after the purchase price rise, do not raise it again.",
        "Ma ei näe, millal hinnakirja hinda viimati muudeti. Kui oled seda pärast ostuhinna tõusu juba tõstnud, ära tõsta uuesti."),
    "cmp.newprice.no_margin": (
        "Prices without a suggestion: {n}. I do not know their right margin, the remark says why. Tell me the margin % that you want.",
        "Soovituseta hindu: {n}. Ma ei tea, milline kate neil olema peaks, põhjus on märkuses. Ütle, millist kateprotsenti soovid."),
    "cmp.newprice.good": (
        "Prices that already have a margin of {margin} % or more: {n}. They are not in the table.",
        "Hindu, millel on juba vähemalt {margin} % katet: {n}. Neid tabelis ei ole."),
    "cmp.newprice.left_out": ("Left out: {items}.", "Välja on jäänud: {items}."),
    "cmp.newprice.out.formula": ("prices that a price formula calculates", "hinnavalemiga arvutatavad hinnad"),
    "cmp.newprice.out.customer": ("customers' own prices", "kliendi erihinnad"),
    "cmp.newprice.out.ended": ("prices on price lists that are not in use today", "hinnad hinnakirjades, mis täna ei kehti"),
    "cmp.newprice.out.currency": ("prices in another currency", "hinnad teises valuutas"),
    "cmp.newprice.out.empty": ("price list rows without a price", "hinnakirja read, millel puudub hind"),
    "cmp.newprice.out.unknown": ("prices on price lists that do not exist", "hinnad hinnakirjades, mida ei ole olemas"),
    "cmp.newprice.out.item_formula": ("items whose price an item formula calculates", "artiklid, mille hind tuleb arvutusvalemist"),
    "cmp.newprice.out.no_base": ("items without a base price", "baashinnata artiklid"),
    "cmp.newprice.out.average": (
        "items whose average purchase price from all suppliers did not go up that much", "artiklid, mille kõigi tarnijate keskmine ostuhind nii palju ei tõusnud"),
    "cmp.newprice.formula": (
        "Do not change the prices of a price formula by hand. Change the base price or the formula, then run the maintenance Calculate Prices in Books.",
        "Hinnavalemiga hindu ära muuda käsitsi. Muuda baashinda või valemit ja käivita siis Booksis hooldus „Arvuta hinnad ümber“."),
    "cmp.newprice.formula_low": (
        "Formula prices that are now below the new purchase price (item / price list): {names}.",
        "Valemiga hinnad, mis on nüüd uuest ostuhinnast madalamad (artikkel / hinnakiri): {names}."),
    "cmp.newprice.others": (
        "I did not check price lists with quantity-dependent prices or buyback prices: {names}.",
        "Ma ei kontrollinud hinnakirju, kus on kogusest sõltuvad hinnad või tagasiostuhinnad: {names}."),
    "cmp.newprice.unchecked": (
        "Items whose prices I could not check in full: {n} ({names}). Ask about them one by one.",
        "Artikleid, mille kõiki hindu kontrollida ei õnnestunud: {n} ({names}). Küsi nende kohta ükshaaval."),
    "cmp.newprice.read_PLDefVc": ("price lists", "hinnakirjad"),
    "cmp.newprice.read_PLVc": ("prices on price lists", "hinnakirjade hinnad"),
    "cmp.newprice.limits": (
        "I calculate with exact purchase prices, the table shows them rounded. The margin does not count VAT, discounts, freight and customs.",
        "Arvutan täpsete ostuhindadega, tabelis on need ümardatud. Kate ei arvesta käibemaksu, allahindlusi, transpordi- ega tollikulu."),

    "cmp.pays.name": ("How customers pay", "Kuidas kliendid maksavad"),
    "cmp.pays.question": (
        "Which customers pay late, by how many days, and is it getting worse? With the money that is overdue now.",
        "Millised kliendid maksavad arveid hilinemisega, mitu päeva hiljem ja kas see läheb hullemaks? Näitab ka praegu tähtaja ületanud summat."),
    "cmp.pays.spec.sStartDate": (
        "First receipt date (default one year ago)",
        "Laekumise kuupäev alates (vaikimisi aasta tagasi)"),
    "cmp.pays.spec.sEndDate": ("Last receipt date (default today)", "Laekumise kuupäev kuni (vaikimisi täna)"),
    "cmp.pays.spec.customer": ("Customer code: show only this customer", "Kliendi kood: näita ainult seda klienti"),
    "cmp.pays.invoices": ("Invoices paid", "Makstud arveid"),
    "cmp.pays.late": ("Paid late", "Neist hilinemisega"),
    "cmp.pays.average": ("Days late on average (minus = early)", "Hilinemine keskmiselt, päeva (miinus = enne tähtaega)"),
    "cmp.pays.recent": ("Last quarter of the period", "Perioodi viimane veerand"),
    "cmp.pays.earlier": ("Before that", "Enne seda"),
    "cmp.pays.overdue": ("Overdue now", "Praegu üle tähtaja"),
    "cmp.pays.oldest": ("Oldest, days overdue", "Vanim, päevi üle tähtaja"),
    "cmp.pays.after": ("{n} days after the due date", "{n} päeva pärast tähtaega"),
    "cmp.pays.before": ("{n} days before the due date", "{n} päeva enne tähtaega"),
    "cmp.pays.on": ("on the due date", "tähtajal"),
    "cmp.pays.nothing": (
        "no confirmed receipt for an invoice in this period",
        "sel perioodil ei ole ühtegi kinnitatud arve laekumist"),
    "cmp.pays.too_few": ("too few payments to compare", "võrdluseks on makseid liiga vähe"),
    "cmp.pays.later": ("pays {n} days later than before", "maksab {n} päeva hiljem kui varem"),
    "cmp.pays.sooner": ("pays {n} days earlier than before", "maksab {n} päeva varem kui enne"),
    "cmp.pays.waiting": (
        "a payment of an overdue invoice is on an unconfirmed receipt",
        "tähtaja ületanud arve makse on kinnitamata laekumisel"),
    "cmp.pays.no_table": (
        "I cannot say how customers pay, because I could not read: {names}. A shorter period can help.",
        "Ma ei saa öelda, kuidas kliendid maksavad, sest lugeda ei õnnestunud: {names}. Abiks võib olla lühem periood."),
    "cmp.pays.latest": ("The latest payers on average: {names}.", "Keskmiselt kõige rohkem hilinevad: {names}."),
    "cmp.pays.sum": (
        "Customers who pay late on average: {late} of {n}. All payments together came on average {days}.",
        "Keskmiselt hilinemisega maksvaid kliente: {late}, maksjaid kokku {n}. Kõik maksed kokku laekusid keskmiselt {days}."),
    "cmp.pays.none": (
        "I found no payment of an invoice from {start} to {end}.",
        "Ajavahemikul {start} – {end} ei leidnud ma ühtegi arvega seotud laekumist."),
    "cmp.pays.worst": (
        "Most overdue money now: {who}, {amount}. The oldest of these invoices was due on {day}. {how}",
        "Kõige rohkem on praegu üle tähtaja: {who}, {amount}. Vanima arve tähtaeg oli {day}. {how}"),
    "cmp.pays.how": ("This customer pays on average {days}.", "See klient maksab keskmiselt {days}."),
    "cmp.pays.how_nothing": (
        "There is no confirmed receipt for an invoice of this customer in the period.",
        "Sel perioodil ei ole sellelt kliendilt ühtegi kinnitatud arve laekumist."),
    "cmp.pays.silent": (
        "Customers with overdue invoices and no confirmed receipt for an invoice in the period: {n}. Overdue: {amount}.",
        "Kliente, kellel on arveid üle tähtaja, kuid sel perioodil ei ole ühtegi kinnitatud arve laekumist: {n}. Üle tähtaja on {amount}."),
    "cmp.pays.trend_later": (
        "Payments now come later than before. Payments from {day}: on average {now}. Before that: {before}.",
        "Maksed laekuvad nüüd hiljem kui varem. Maksed alates {day}: keskmiselt {now}. Enne seda: {before}."),
    "cmp.pays.trend_sooner": (
        "Payments now come earlier than before. Payments from {day}: on average {now}. Before that: {before}.",
        "Maksed laekuvad nüüd varem kui enne. Maksed alates {day}: keskmiselt {now}. Enne seda: {before}."),
    "cmp.pays.trend_same": (
        "Payments come at about the same time as before. Payments from {day}: on average {now}. Before that: {before}.",
        "Maksed laekuvad umbes sama kiiresti kui varem. Maksed alates {day}: keskmiselt {now}. Enne seda: {before}."),
    "cmp.pays.trend_few": (
        "I cannot say if it is getting better or worse. That needs at least {few} payments before {day} and {few} from that day.",
        "Ma ei saa öelda, kas läheb paremaks või hullemaks. Selleks on vaja vähemalt {few} makset enne {day} ja {few} alates sellest päevast."),
    "cmp.pays.one": (
        "{who} pays on average {days}. Invoices paid in the period: {n}. Of them paid late: {late}.",
        "{who} maksab keskmiselt {days}. Perioodil makstud arveid: {n}. Neist hilinemisega: {late}."),
    "cmp.pays.one_nothing": (
        "I found no payment of an invoice by customer {who} from {start} to {end}.",
        "Ajavahemikul {start} – {end} ei leidnud ma kliendilt {who} ühtegi arvega seotud laekumist."),
    "cmp.pays.one_overdue": (
        "Overdue now: {amount}. The oldest of these invoices was due on {day}.",
        "Praegu on üle tähtaja {amount}. Vanima arve tähtaeg oli {day}."),
    "cmp.pays.one_clear": (
        "This customer has no overdue invoices now.",
        "Praegu ei ole sellel kliendil ühtegi arvet üle tähtaja."),
    "cmp.pays.left_out": (
        "Receipt rows that are not in the averages: {items}.",
        "Laekumiste read, mida keskmistes ei ole: {items}."),
    "cmp.pays.out.unconfirmed": ("unconfirmed receipts", "kinnitamata laekumised"),
    "cmp.pays.out.account": ("prepayments without an invoice", "arveta ettemaksed"),
    "cmp.pays.out.other": ("discounts, write-offs and bank fees", "allahindlused, mahakandmised ja pangateenustasud"),
    "cmp.pays.out.refund": ("credit notes, refunds and corrections", "kreeditarved, tagasimaksed ja parandused"),
    "cmp.pays.out.missing": ("payments whose invoice I could not find", "maksed, mille arvet ma ei leidnud"),
    "cmp.pays.out.undated": ("invoices without a due date", "tähtajata arved"),
    "cmp.pays.out.rate": ("payments in another currency without a rate", "teises valuutas maksed, millel puudub kurss"),
    "cmp.pays.credits": (
        "Credit notes and customer prepayments are taken off the customer's earliest overdue invoices.",
        "Kreeditarved ja ettemaksed on arvestatud sama kliendi kõige varasemate üle tähtaja arvete katteks."),
    "cmp.pays.basis": (
        "Receipts from {start} to {end}, compared with the due date of the invoice. A big payment counts more than a small one, and a part payment counts with its amount.",
        "Laekumisi ajavahemikul {start} – {end} on võrreldud arvete tähtaegadega. Suurem makse mõjutab keskmist rohkem ja osamakse läheb arvesse oma summas."),
    "cmp.pays.limits": (
        "Not in the averages: overdue invoices that are still unpaid, and invoices settled with a credit note, a prepayment, a journal entry or cash.",
        "Keskmistes ei ole arveid, mis on üle tähtaja ja veel maksmata, ega arveid, mis on tasutud kreeditarve, ettemaksu, kande või sularahaga."),

    "cmp.remind.name": ("Payment reminders", "Meeldetuletused tasumata arvete kohta"),
    "cmp.remind.question": (
        "Which customers should I send a payment reminder to today? With the overdue invoices, the e-mail address, and the reason when a customer should not get one.",
        "Millistele klientidele peaksin täna tasumata arvete kohta meeldetuletuse saatma? Näitab üle tähtaja arveid, e-posti aadressi ja põhjust, miks mõnele neist ei tasu meeldetuletust saata."),
    "cmp.remind.spec.days": ("Only invoices at least so many days overdue (default 1)", "Ainult arved, mis on üle tähtaja vähemalt nii mitu päeva (vaikimisi 1)"),
    "cmp.remind.bad": ("Give a whole number of days overdue, 1 or more.", "Sisesta täisarvuna, mitu päeva on maksetähtajast möödunud. Arv peab olema vähemalt 1."),
    "cmp.remind.advice": ("Advice", "Soovitus"),
    "cmp.remind.ask": ("To ask for now", "Praegu küsida"),
    "cmp.remind.invoices": ("Overdue invoices", "Arveid üle tähtaja"),
    "cmp.remind.usual": ("Usual delay, days (minus = early)", "Tavaline hilinemine, päeva (miinus = enne tähtaega)"),
    "cmp.remind.last": ("Last reminder", "Viimane meeldetuletus"),
    "cmp.remind.waiting": ("On unconfirmed receipts", "Kinnitamata laekumistel"),
    "cmp.remind.email": ("E-mail", "E-post"),
    "cmp.remind.language": ("Language", "Keel"),
    "cmp.remind.level": ("(level {n})", "(tase {n})"),
    "cmp.remind.advice.remind": ("remind", "saada meeldetuletus"),
    "cmp.remind.advice.confirm": ("confirm the receipt first", "kinnita enne laekumine"),
    "cmp.remind.advice.mail": ("remind: no e-mail address in Books", "saada meeldetuletus: e-posti aadressi Booksis ei ole"),
    "cmp.remind.advice.lately": ("wait: reminded in the last {n} days", "oota: viimase {n} päeva jooksul on juba meelde tuletatud"),
    "cmp.remind.advice.not": ("do not remind", "ära saada meeldetuletust"),
    "cmp.remind.off": ("“Reminders” is not ticked on the contact card", "kontaktikaardil ei ole märgitud „Märgukirjad“"),
    "cmp.remind.no_card": ("I did not find the contact card", "kontaktikaarti ei leitud"),
    "cmp.remind.marked": ("“No Reminder” is ticked on invoices: {numbers}", "„Ära koosta märgukirju“ on märgitud arvetel: {numbers}"),
    "cmp.remind.disputed": ("disputed invoices: {numbers}", "vaidlustatud arved: {numbers}"),
    "cmp.remind.on_receipt": (
        "leave out, because a payment is on an unconfirmed receipt: invoices {numbers}",
        "jäta välja, sest makse on kinnitamata laekumisel: arved {numbers}"),
    "cmp.remind.part": (
        "ask only for the rest, because a part payment is on an unconfirmed receipt: invoices {numbers}",
        "küsi ainult ülejäänut, sest osamakse on kinnitamata laekumisel: arved {numbers}"),
    "cmp.remind.loose": ("unconfirmed receipts without an invoice number: {amount}", "kinnitamata laekumised ilma arve numbrita: {amount}"),
    "cmp.remind.sum": (
        "Customers to remind now: {n}. To ask for: {ask}. All customers with overdue invoices: {all}. Overdue: {overdue}.",
        "Kliente, kellele nüüd meeldetuletus saata: {n}. Küsida: {ask}. Kokku on üle tähtaja arvetega kliente {all}. Üle tähtaja on {overdue}."),
    "cmp.remind.covered": (
        "Not in the table: customers whose overdue invoices are covered by their credit notes or prepayments: {names}. Match those with the invoices in Books first.",
        "Tabelis ei ole kliente, kelle üle tähtaja arved on nende kreeditarvete või ettemaksetega kaetud: {names}. Seo need enne Booksis arvetega."),
    "cmp.remind.no_mail": ("Of these, without an e-mail address in Books: {n}.", "Neist ilma e-posti aadressita Booksis: {n}."),
    "cmp.remind.others": ("The others: {items}.", "Ülejäänud: {items}."),
    "cmp.remind.none": ("I found no overdue invoices. Days overdue: {days} or more.", "Ma ei leidnud arveid, mis on üle tähtaja vähemalt {days} päeva."),
    "cmp.remind.no_table": (
        "I cannot say whom to remind, because I could not read: {names}. Ask about one customer: that can help.",
        "Ma ei saa öelda, kellele meeldetuletus saata, sest lugeda ei õnnestunud: {names}. Abiks võib olla küsida ühe kliendi kohta."),
    "cmp.remind.no_usual": (
        "I could not read how late these customers usually pay. That column is empty.",
        "Ma ei saanud lugeda, kui palju need kliendid tavaliselt hilinevad. See veerg on tühi."),
    "cmp.remind.undated": ("Open invoices without a due date: {n}. They are not in this list.", "Tähtajata tasumata arveid: {n}. Neid selles loendis ei ole."),
    "cmp.remind.books": (
        "Books can also send reminders by e-mail: Sales Ledger > Functions > Maintenance > Create summarized Reminder Email. Guide in Estonian: https://www.excellent.ee/kasutajatugi/kuidas-meeldetuletusi-voi-margukirju-booksist-saata-e-mailiga/",
        "Ka Books saab meeldetuletusi e-mailiga saata: Müügiarved > Funktsioonid > Hooldus > Koosta koond meeldetuletuse e-mail. Juhend: https://www.excellent.ee/kasutajatugi/kuidas-meeldetuletusi-voi-margukirju-booksist-saata-e-mailiga/"),
    "cmp.remind.limits": (
        "I sent nothing and changed nothing in Books. The last reminder comes from the invoice. A reminder sent in another way, or without raising the reminder level, is not visible here, and the customer stays in this list.",
        "Ma ei saatnud midagi ega muutnud Booksis midagi. Viimane meeldetuletus on võetud arvelt. Kui meeldetuletus saadeti muul viisil või märgukirjataset ei suurendatud, ei ole seda siin näha ja klient jääb loendisse."),
    "cmp.toinvoice.name": (
        "Delivered orders that are not invoiced",
        "Lähetatud tellimused, mis on arveldamata"),
    "cmp.toinvoice.question": (
        "Which delivered sales orders are not invoiced yet? With the sum, how long they wait, and what stops the invoice. The invoices are ready to make with one yes.",
        "Millised lähetatud müügitellimused on arveldamata? Näitab summat, ootamise aega ja arvet takistavaid põhjuseid. Arved saab koostada ühe kinnitusega."),
    "cmp.toinvoice.spec.customer": (
        "Customer code",
        "Kliendi kood"),
    "cmp.toinvoice.spec.days": (
        "Only orders waiting at least so many days (default 0)",
        "Ainult tellimused, mis on oodanud vähemalt nii mitu päeva (vaikimisi 0)"),
    "cmp.toinvoice.bad": (
        "Give a whole number of days, 0 or more.",
        "Sisesta päevade arv täisarvuna, 0 või rohkem."),
    "cmp.toinvoice.first": (
        "First delivery not invoiced",
        "Esimene arveldamata lähetus"),
    "cmp.toinvoice.waiting": (
        "Days waiting",
        "Ootab päevi"),
    "cmp.toinvoice.delivered": (
        "Delivered and not invoiced, without VAT",
        "Lähetatud ja arveldamata, käibemaksuta"),
    "cmp.toinvoice.invoice": (
        "On the invoice from the order, without VAT",
        "Tellimusest koostatud arvel, käibemaksuta"),
    "cmp.toinvoice.project": (
        "the order belongs to project {code}: make the invoice from the project",
        "tellimus kuulub projekti {code} alla: koosta arve projektist"),
    "cmp.toinvoice.hold": (
        "the customer or the payer is on hold: Books makes no invoice",
        "klient või maksja on ootel: Books arvet ei koosta"),
    "cmp.toinvoice.closed": (
        "the customer is closed: Books makes no invoice",
        "klient on suletud: Books arvet ei koosta"),
    "cmp.toinvoice.group": (
        "the payer has the tick “Group Inv. Only”: use the maintenance function “Group Invoicing”",
        "maksjal on märge „Ainult koondarved“: kasuta hooldusfunktsiooni „Koosta koondarved“"),
    "cmp.toinvoice.edi": (
        "EDI customer: Books can take the quantities from another document, make the invoice in Books",
        "EDI klient: Books võib võtta kogused teiselt dokumendilt, koosta arve Booksis"),
    "cmp.toinvoice.draft": (
        "already on an unconfirmed invoice: {numbers}. Check and confirm it first",
        "juba kinnitamata arvel: {numbers}. Kontrolli ja kinnita see enne"),
    "cmp.toinvoice.undelivered": (
        "the invoice would also have goods that are not delivered, because “Invoice Before Delivery” is ticked on the order",
        "arvele läheks ka lähetamata kaup, sest tellimusel on märge „Arve enne lähetust“"),
    "cmp.toinvoice.over": (
        "more is delivered than ordered: check the quantities first",
        "lähetatud on rohkem kui tellitud: kontrolli enne koguseid"),
    "cmp.toinvoice.returned": (
        "too much is invoiced, for example after a return: the invoice would have a minus row",
        "arveldatud on liiga palju, näiteks pärast tagastust: arvele tuleks miinusega rida"),
    "cmp.toinvoice.services": (
        "only services or plain items, which Books counts as delivered at once: is the work done?",
        "ainult teenused või tavaartiklid, mille Books loeb kohe lähetatuks: kas töö on tehtud?"),
    "cmp.toinvoice.goods_left": (
        "the goods are not delivered yet, only services or plain items count as delivered",
        "kaup on veel lähetamata, lähetatuks loetakse ainult teenused või tavaartiklid"),
    "cmp.toinvoice.no_delivery": (
        "I found no confirmed delivery of this order: check the order first",
        "ma ei leidnud selle tellimuse kinnitatud lähetust: kontrolli enne tellimust"),
    "cmp.toinvoice.no_rate": (
        "no rate for {currency} on the order",
        "tellimusel puudub valuuta {currency} kurss"),
    "cmp.toinvoice.part": (
        "partly delivered: the invoice has only what is delivered",
        "osaliselt lähetatud: arvele läheb ainult lähetatu"),
    "cmp.toinvoice.overdue": (
        "the payer has overdue invoices: {amount}",
        "maksjal on arveid üle tähtaja: {amount}"),
    "cmp.toinvoice.currency": (
        "on the invoice {amount}, here at the rate of the order",
        "arvel {amount}, siin tellimuse kursiga"),
    "cmp.toinvoice.prepaid": (
        "the prepayment of the order, {amount}, is taken off on the invoice",
        "tellimuse ettemaks {amount} arvestatakse arvel maha"),
    "cmp.toinvoice.old": (
        "old order, from {day}",
        "vana tellimus, kuupäevaga {day}"),
    "cmp.toinvoice.sum": (
        "Orders delivered and not invoiced: {n}. Delivered value without VAT: {amount}.",
        "Lähetatud ja arveldamata tellimusi: {n}. Lähetatud kauba väärtus käibemaksuta: {amount}."),
    "cmp.toinvoice.ready": (
        "Ready to invoice now: {n}. Invoices without VAT: {amount}.",
        "Kohe saab arveldada: {n}. Arvete kogusumma käibemaksuta: {amount}."),
    "cmp.toinvoice.look": (
        "Look at these first: {n}. The remark says why.",
        "Vaata need enne üle: {n}. Põhjus on märkuses."),
    "cmp.toinvoice.undone": (
        "Other open orders with something to deliver or invoice later: {n}. They are not in this table.",
        "Muid avatud tellimusi, millel on veel midagi lähetada või hiljem arveldada: {n}. Neid tabelis ei ole."),
    "cmp.toinvoice.none": (
        "I found no open order with delivered goods that are not invoiced.",
        "Ma ei leidnud ühtegi avatud tellimust, millel oleks lähetatud, aga arveldamata kaupa."),
    "cmp.toinvoice.unreadable": (
        "I cannot say which orders wait for an invoice, because I could not read: {names}.",
        "Ma ei saa öelda, millised tellimused ootavad arvet, sest lugeda ei õnnestunud: {names}."),
    "cmp.toinvoice.basis": (
        "The invoice from an order has the delivered goods that are not invoiced yet. One exception: with the tick “Invoice Before Delivery” on an order that is not fully delivered, the invoice has all the ordered goods.",
        "Tellimusest koostatud arvele läheb lähetatud ja veel arveldamata kaup. Üks erand: kui tellimusel on märge „Arve enne lähetust“ ja kaup ei ole täielikult lähetatud, läheb arvele kogu tellitud kaup."),
    "cmp.toinvoice.by_delivery": (
        "This company makes invoices from the deliveries. Then the invoice can differ from this table, so I prepared no invoices. Make them in Books.",
        "Selles ettevõttes koostatakse arved lähetuste põhjal. Siis võib arve sellest tabelist erineda, seepärast ma arveid ette ei valmistanud. Koosta need Booksis."),
    "cmp.toinvoice.credited": (
        "Closed orders are not here. An order whose invoice was credited is not here either: Books still counts it as invoiced.",
        "Suletud tellimusi siin ei ole. Siin ei ole ka tellimusi, mille arve on krediteeritud: Books loeb need endiselt arveldatuks."),
    "cmp.toinvoice.read_drafts": (
        "unconfirmed sales invoices",
        "kinnitamata müügiarved"),
    "cmp.toinvoice.read_deliveries": (
        "confirmed deliveries",
        "kinnitatud lähetused"),
    "cmp.toinvoice.read_setting": (
        "settings for orders",
        "tellimuste seadistused"),
    "cmp.vat.name": ("VAT check before filing", "Käibemaksu kontroll enne deklaratsiooni esitamist"),
    "cmp.vat.question": (
        "Which documents of the month look unusual before we file the VAT return? VAT errors, missing VAT codes, VAT numbers.",
        "Millised kuu dokumendid on enne käibedeklaratsiooni esitamist ebatavalised? Käibemaksu vead, puuduvad käibemaksukoodid ja KMKR numbrid."),
    "cmp.vat.spec.month": ("Month (YYYY-MM, default the last full month)", "Kuu (AAAA-KK, vaikimisi eelmine kuu)"),
    "cmp.vat.bad_month": (
        "Give the month as YYYY-MM. It cannot be in the future.",
        "Sisesta kuu kujul AAAA-KK. See ei saa olla tulevikus."),
    "cmp.vat.finding": ("What looks unusual", "Mis on ebatavaline"),
    "cmp.vat.document": ("Document", "Dokument"),
    "cmp.vat.numbers": ("Numbers", "Numbrid"),
    "cmp.vat.contact": ("Contact", "Kontakt"),
    "cmp.vat.sum": ("Sum without VAT", "Summa käibemaksuta"),
    "cmp.vat.details": ("Details", "Selgitus"),
    "cmp.vat.check.no_code": ("Row without a VAT code", "Käibemaksukoodita rida"),
    "cmp.vat.check.ledger": ("Ledger row without the usual VAT code", "Kanderida ilma tavapärase käibemaksukoodita"),
    "cmp.vat.check.vat_account": ("Entry made by hand on a VAT account", "Käsitsi tehtud kanne käibemaksukontol"),
    "cmp.vat.check.difference": ("VAT does not match the VAT code", "Käibemaks ei vasta käibemaksukoodile"),
    "cmp.vat.check.new_code": ("New VAT code for this contact", "Kontakti jaoks uus käibemaksukood"),
    "cmp.vat.check.sale_number": ("EU sale with zero VAT and no VAT number", "0% käibemaksuga EL-i müük ilma KMKR numbrita"),
    "cmp.vat.check.purchase_number": (
        "Input VAT, but the supplier has no VAT number",
        "Sisendkäibemaks, kuid tarnijal puudub KMKR number"),
    "cmp.vat.transactions": ("ledger transactions", "finantskanded"),
    "cmp.vat.looked": ("Confirmed documents checked for {month}: {what}.", "Kontrollisin kinnitatud dokumente, {month}: {what}."),
    "cmp.vat.found": ("Documents that look unusual. {what}.", "Ebatavalised dokumendid. {what}."),
    "cmp.vat.nothing": ("I see nothing unusual in what I checked.", "Kontrollitud dokumentides ma midagi ebatavalist ei leidnud."),
    "cmp.vat.nothing_partly": (
        "I see nothing unusual in the part that I could check. The check is not complete.",
        "Selles osas, mida sain kontrollida, ma midagi ebatavalist ei leidnud. Kontroll ei ole täielik."),
    "cmp.vat.nothing_read": ("I could not check the documents of this month.", "Selle kuu dokumente ma kontrollida ei saanud."),
    "cmp.vat.left_out": (
        "Not checked, because Books did not give all the data: {what}.",
        "Kontrollimata jäi, sest Books ei andnud kõiki andmeid: {what}."),
    "cmp.vat.no_proof": (
        "This is a list of unusual documents, not a VAT return and not tax advice. A document in the list can be right, and an empty list does not prove that the return is right.",
        "See on ebatavaliste dokumentide loend, mitte käibedeklaratsioon ega maksunõu. Loendis olev dokument võib olla õige ja tühi loend ei tõesta, et deklaratsioon on õige."),
    "cmp.vat.more": ("The table shows the {shown} most important rows of {n}.", "Tabelis on {shown} tähtsamat rida, kokku on neid {n}."),
    "cmp.vat.unconfirmed": (
        "Not confirmed, so not in the VAT return yet (sums with VAT): {what}.",
        "Kinnitamata ja seetõttu veel käibedeklaratsioonist väljas (summad käibemaksuga): {what}."),
    "cmp.vat.why_code": (
        "Why a missing VAT code matters: the VAT report of Books leaves out a ledger row on a sales or cost account when its VAT code is missing or wrong.",
        "Miks puuduv käibemaksukood on oluline: Booksi käibemaksuaruanne jätab müügi- või kulukonto kanderea välja, kui selle käibemaksukood puudub või on vale."),
    "cmp.vat.usual": (
        "Purchase invoices without VAT that have rows without a VAT code and are not in the table: {n}. The supplier has no VAT number or usually has no VAT code.",
        "Käibemaksuta ostuarveid, millel on käibemaksukoodita ridu ja mida tabelis ei ole: {n}. Tarnijal puudub KMKR number või tema arvetel tavaliselt käibemaksukoodi ei ole."),
    "cmp.vat.cost_rows": (
        "Ledger rows without a VAT code on cost accounts that usually have one: {n}. They are not in the table, because accruals and depreciation normally have no VAT code. Purchase invoices are checked separately.",
        "Käibemaksukoodita kanderidu kulukontodel, kus kood tavaliselt on: {n}. Tabelis neid ei ole, sest perioodistamisel ja kulumil käibemaksukoodi tavaliselt ei ole. Ostuarveid kontrollin eraldi."),
    "cmp.vat.skipped": (
        "Sales invoices whose VAT I did not calculate: {n}. They have freight, reverse charge, a special row or a VAT code without one clear rate.",
        "Müügiarveid, mille käibemaksu ma üle ei arvutanud: {n}. Neil on veokulu, pöördkäibemaks, eriliiki rida või käibemaksukood, millel pole üht kindlat määra."),
    "cmp.vat.empty": ("There are no confirmed documents in {month}.", "Kuus {month} ei ole ühtegi kinnitatud dokumenti."),
    "cmp.vat.compared": (
        "What is usual comes from the documents from {day} to {end}.",
        "Tavapärase leidsin ajavahemiku {day} – {end} dokumentidest."),
    "cmp.vat.limits": (
        "Rows below 1.00 are not listed. An entry on two VAT accounts, or one that brings a VAT account to zero for the month, counts as the closing of the VAT period. Documents entered or changed after the filing are a separate question: “What was entered after we filed the VAT return?”",
        "Ridu summaga alla 1,00 loendis ei ole. Kande, mis on kahel käibemaksukontol või viib käibemaksukonto kuu deebet- ja kreeditkäibe tasakaalu, loen käibemaksuperioodi sulgemiseks. Pärast esitamist sisestatud või muudetud dokumentide kohta küsi eraldi: „Mida sisestati pärast käibedeklaratsiooni esitamist?“"),
    "cmp.vat.no_rate": ("sum unknown, no exchange rate", "summa teadmata, kurss puudub"),
    "cmp.vat.contacts": ("{n} contacts", "{n} kontakti"),
    "cmp.vat.ledger": (
        "Account {account}: {coded} of {n} rows have a VAT code.",
        "Konto {account}: käibemaksukood on {coded} real {n}-st."),
    "cmp.vat.account": (
        "Account {account}. No row of the entry has a VAT code.",
        "Konto {account}. Kande ühelgi real ei ole käibemaksukoodi."),
    "cmp.vat.difference": (
        "VAT on the document {vat}, VAT code {codes} gives {expected}.",
        "Dokumendil on käibemaks {vat}, käibemaksukoodi {codes} järgi oleks see {expected}."),
    "cmp.vat.calculated": (
        "VAT on the document {vat}, Books calculates {expected}.",
        "Dokumendil on käibemaks {vat}, Books arvutab {expected}."),
    "cmp.vat.rate_first": (
        "Most invoices with this code differ. Check first if the rate of the code was changed later.",
        "Enamikul selle koodiga arvetel käibemaksusummad ei klapi. Kontrolli kõigepealt, kas koodi määra on hiljem muudetud."),
    "cmp.vat.new_code": ("VAT code now {now}, before {before}.", "Käibemaksukood on nüüd {now}, varem {before}."),
    "cmp.vat.free": ("VAT code {codes} has rate 0.", "Käibemaksukoodi {codes} määr on 0."),
    "cmp.vat.deducted": ("Input VAT {vat}.", "Sisendkäibemaks {vat}."),

    "cmp.ahead.name": (
        "Money in the next weeks",
        "Raha lähinädalatel"),
    "cmp.ahead.question": (
        "Will we have enough money in the next weeks? The bank balance and the open customer and supplier invoices, week by week.",
        "Kas meil on lähinädalatel piisavalt raha? Pangasaldo ning klientide ja tarnijate tasumata arved nädalate kaupa."),
    "cmp.ahead.spec.weeks": (
        "Weeks ahead (1 to 13, default 4)",
        "Mitu nädalat ette vaadata (1 kuni 13, vaikimisi 4)"),
    "cmp.ahead.bad": (
        "Give the number of weeks as a whole number from 1 to {most}.",
        "Anna nädalate arv täisarvuna 1 kuni {most}."),
    "cmp.ahead.period": (
        "Period",
        "Periood"),
    "cmp.ahead.in": (
        "In",
        "Tuleb"),
    "cmp.ahead.out": (
        "Out",
        "Läheb"),
    "cmp.ahead.after": (
        "Balance after",
        "Saldo pärast"),
    "cmp.ahead.most_in": (
        "Most from",
        "Kõige rohkem tuleb"),
    "cmp.ahead.most_out": (
        "Most to",
        "Kõige rohkem läheb"),
    "cmp.ahead.overdue": (
        "Overdue until today",
        "Tähtaja ületanud tänase seisuga"),
    "cmp.ahead.sent": (
        "Ordered payments, not confirmed",
        "Tellitud, kuid kinnitamata tasumised"),
    "cmp.ahead.today": (
        "today",
        "täna"),
    "cmp.ahead.when_overdue": (
        "after the overdue invoices",
        "pärast tähtaja ületanud arveid"),
    "cmp.ahead.when_sent": (
        "after the ordered payments",
        "pärast tellitud tasumisi"),
    "cmp.ahead.sum": (
        "Money in bank and cash today: {start}. Lowest point: {low} ({when}).",
        "Pangas ja kassas on täna {start}. Madalaim seis on {low} ({when})."),
    "cmp.ahead.no_balance": (
        "I do not know how much money there is today. {why} The table shows only what comes in and goes out. Lowest point compared with today: {low} ({when}).",
        "Ma ei tea, kui palju raha täna on. {why} Tabel näitab ainult seda, mis tuleb ja mis läheb. Madalaim seis tänasega võrreldes on {low} ({when})."),
    "cmp.ahead.without": (
        "If customers do not pay their overdue invoices ({overdue}), the lowest point is {low} ({when}).",
        "Kui kliendid tähtaja ületanud arveid ({overdue}) ei maksa, on madalaim seis {low} ({when})."),
    "cmp.ahead.slower": (
        "If customers pay as late as they did in the last 12 months, the lowest point is {low} ({when}).",
        "Kui kliendid maksavad sama hilja kui viimase 12 kuu jooksul, on madalaim seis {low} ({when})."),
    "cmp.ahead.slower_unread": (
        "I do not know how late customers usually pay, because I could not read: {names}.",
        "Ma ei tea, kui hilja kliendid tavaliselt maksavad, sest lugeda ei õnnestunud: {names}."),
    "cmp.ahead.no_table": (
        "I cannot say if there is enough money, because I could not read: {names}.",
        "Ma ei saa öelda, kas raha jätkub, sest lugeda ei õnnestunud: {names}."),
    "cmp.ahead.sent_note": (
        "These payments are ordered but not confirmed: {n}. Books has taken their invoices off the unpaid list, but the money is still in the balance of today. That is why they have their own row.",
        "Need tasumised on tellitud, kuid kinnitamata: {n}. Books on nende arved tasumata arvete hulgast juba välja võtnud, aga raha on tänases saldos veel sees. Seepärast on need tabelis eraldi real."),
    "cmp.ahead.sent_other": (
        "Ordered payments in another currency are not in the table: {amounts}.",
        "Teises valuutas tellitud tasumisi tabelis ei ole: {amounts}."),
    "cmp.ahead.credits": (
        "Credit notes and customer prepayments are used for the earliest invoices of the same company. Customers pay less: {customers}. We pay less: {suppliers}.",
        "Kreeditarved ja klientide ettemaksed on arvestatud sama ettevõtte kõige varasemate arvete katteks. Kliendid maksavad vähem: {customers}. Meie maksame vähem: {suppliers}."),
    "cmp.ahead.unused": (
        "Credit notes and prepayments without an open invoice are not in the table. Customers: {customers}. Suppliers: {suppliers}.",
        "Kreeditarveid ja ettemakseid, millele ei vasta ühtegi tasumata arvet, tabelis ei ole. Kliendid: {customers}. Tarnijad: {suppliers}."),
    "cmp.ahead.supplier_prepayments": (
        "Unused prepayments to suppliers in base currency: {amount}.",
        "Tarnijatele tehtud kasutamata ettemaksed baasvaluutas: {amount}."),
    "cmp.ahead.foreign": (
        "Invoices in another currency are in the table in {base}, as Books keeps them. Number of invoices: {items}.",
        "Teises valuutas arved on tabelis baasvaluutas ({base}), nii nagu Books neid hoiab. Arvete arv: {items}."),
    "cmp.ahead.old": (
        "There are too many open invoices to read them all. Not in this answer: {names} that were due before {day}, and those without a due date.",
        "Tasumata arveid on nii palju, et ma ei jõudnud kõiki lugeda. Vastusest jäid välja {names}, mille tähtaeg oli enne {day}, ja tähtajata arved."),
    "cmp.ahead.undated": (
        "Invoices without a due date are not in the table. In: {come}. Out: {go}.",
        "Tähtajata arveid tabelis ei ole. Tuleks: {come}. Läheks: {go}."),
    "cmp.ahead.later": (
        "Invoices due after {until} are not in the table. In: {come}. Out: {go}.",
        "Arveid, mille tähtaeg on pärast {until}, tabelis ei ole. Tuleks: {come}. Läheks: {go}."),
    "cmp.ahead.basis": (
        "The table assumes that overdue invoices are paid now and the others on the due date. Within a week the balance can be lower for a few days.",
        "Tabel eeldab, et tähtaja ületanud arved makstakse kohe ja ülejäänud tähtajal. Nädala sees võib saldo olla mõnel päeval madalam."),
    "cmp.ahead.limits": (
        "Not in the table: salaries, taxes, loans, orders and contracts without an invoice, unconfirmed invoices, prepayments to suppliers.",
        "Tabelis ei ole palku, makse, laene, arveta tellimusi ja lepinguid, kinnitamata arveid ega ettemakseid tarnijatele."),
    "cmp.way.name": ("Goods on the way from suppliers", "Tarnijatelt tulemas olev kaup"),
    "cmp.way.question": (
        "What is late from suppliers? What goods arrive this week, and who waits for them? When do the goods for this sales order arrive?",
        "Mis on tarnijatel hilinenud? Mis kaup saabub sel nädalal ja kes seda ootab? Millal saabub selle müügitellimuse kaup?"),
    "cmp.way.spec.days": ("Days ahead (default 7)", "Mitu päeva ette vaadata (vaikimisi 7)"),
    "cmp.way.spec.item": ("Item code: show only this item", "Artiklikood: näita ainult seda artiklit"),
    "cmp.way.spec.supplier": ("Supplier code: show only this supplier", "Tarnija kood: näita ainult seda tarnijat"),
    "cmp.way.spec.order": ("Sales order number: when do its goods arrive?", "Müügitellimuse number: millal selle kaup saabub?"),
    "cmp.way.purchase": ("Purchase order", "Ostutellimus"),
    "cmp.way.supplier": ("Supplier", "Tarnija"),
    "cmp.way.left": ("Still to receive", "Veel saada"),
    "cmp.way.planned": ("Planned date", "Planeeritud kuupäev"),
    "cmp.way.state": ("Status", "Seis"),
    "cmp.way.who": ("Who waits", "Kes ootab"),
    "cmp.way.ordered": ("Ordered on", "Tellitud"),
    "cmp.way.late": ("late", "hilinenud"),
    "cmp.way.soon": ("soon", "varsti"),
    "cmp.way.confirm": ("receipt not confirmed", "laosissetulek kinnitamata"),
    "cmp.way.later": ("later", "hiljem"),
    "cmp.way.none": ("no date", "kuupäev puudub"),
    "cmp.way.sum": (
        "Purchase orders with goods still to receive: {late} late, {soon} due by {until}, {later} later, {none} without a planned date.",
        "Ostutellimused, millelt on kaupa veel saada: hilinenud {late}, hiljemalt {until} saabub {soon}, hiljem saabub {later}, planeeritud kuupäevata on {none}."),
    "cmp.way.nothing": (
        "I found no open purchase order with goods still to receive.",
        "Ma ei leidnud ühtegi avatud ostutellimust, millelt on kaupa veel saada."),
    "cmp.way.waiting": ("Sales orders that wait for these goods: {n}.", "Seda kaupa ootavad müügitellimused: {n}."),
    "cmp.way.nobody": ("No open sales order waits for these goods.", "Ükski avatud müügitellimus seda kaupa ei oota."),
    "cmp.way.held": (
        "Goods are already on a goods receipt that is not confirmed. Purchase orders (receipts): {items}. Check the receipt and confirm it.",
        "Kaup on juba laosissetulekul, mis on kinnitamata. Ostutellimused (laosissetulekud): {items}. Kontrolli laosissetulek üle ja kinnita see."),
    "cmp.way.undated": (
        "Without a planned date I cannot see that goods are late. Enter the planned delivery date on the purchase order or on its row.",
        "Planeeritud kuupäevata ei näe ma, kas kaup hilineb. Sisesta planeeritud tarnekuupäev ostutellimusele või selle reale."),
    "cmp.way.undated_shown": (
        "Of the {n} purchase orders without a date, the list shows {shown}: those that a customer waits for and the newest. Ask by item or supplier to see the others.",
        "Kuupäevata ostutellimusi on {n}, nimekirjas on neist {shown}: need, mille kaupa klient ootab, ja kõige uuemad. Ülejäänute nägemiseks küsi artikli või tarnija kaupa."),
    "cmp.way.words": (
        "These planned dates are a week number or a text, so I cannot say if they are late: {items}.",
        "Nende ostutellimuste planeeritud kuupäev on nädala number või tekst, seega ei saa ma öelda, kas kaup hilineb: {items}."),
    "cmp.way.plain": (
        "Rows with items that are not kept in stock are left out: {n}.",
        "Välja on jäetud read, mille artiklit laos ei hoita: {n}."),
    "cmp.way.drafts": (
        "Purchase orders that are not confirmed are left out: {n}.",
        "Välja on jäetud kinnitamata ostutellimused: {n}."),
    "cmp.way.basis": (
        "Sales orders get the free stock first. The rest comes from the purchase orders, the earliest planned date first.",
        "Müügitellimused saavad kõigepealt laost vaba kauba. Ülejäänu tuleb ostutellimustelt, varaseim planeeritud kuupäev ees."),
    "cmp.way.more": ("and {n} more", "ja veel {n}"),
    "cmp.way.unreadable": (
        "I cannot say what is on the way, because I could not read: {names}.",
        "Ma ei saa öelda, mis kaup on tulemas, sest lugeda ei õnnestunud: {names}."),
    "cmp.way.who_unread": (
        "I could not check who waits for the goods, because I could not read: {names}.",
        "Ma ei saanud kontrollida, kes kaupa ootab, sest lugeda ei õnnestunud: {names}."),
    "cmp.way.order_unreadable": (
        "I cannot say when the goods for sales order {order} arrive, because I could not read: {names}.",
        "Ma ei saa öelda, millal müügitellimuse {order} kaup saabub, sest lugeda ei õnnestunud: {names}."),
    "cmp.way.read_purchase": ("open purchase orders", "avatud ostutellimused"),
    "cmp.way.read_receipts": ("unconfirmed goods receipts", "kinnitamata laosissetulekud"),
    "cmp.way.alone": (
        "Give the sales order number without an item or a supplier.",
        "Sisesta müügitellimuse number ilma artikli ja tarnijata."),
    "cmp.way.day": ("planned {day}", "planeeritud {day}"),
    "cmp.way.day_late": ("planned {day}, already late", "planeeritud {day}, juba hilinenud"),
    "cmp.way.from": ("{item}: {q} from purchase order {n} ({when})", "{item}: {q} ostutellimuselt {n} ({when})"),
    "cmp.way.order_waits": ("Sales order {order} waits for goods from suppliers. {items}.", "Müügitellimus {order} ootab kaupa tarnijatelt. {items}."),
    "cmp.way.order_last": (
        "The last of these goods are planned for {day}.",
        "Viimane osa sellest kaubast on planeeritud kuupäevaks {day}."),
    "cmp.way.order_taken": (
        "The open purchase orders do not have enough for this sales order. Missing: {items}.",
        "Avatud ostutellimustel ei ole selle müügitellimuse jaoks piisavalt kaupa. Puudu: {items}."),
    "cmp.way.order_missing": (
        "No open purchase order has these goods: {items}.",
        "Seda kaupa ei ole ühelgi avatud ostutellimusel: {items}."),
    "cmp.way.order_full": (
        "Sales order {order} does not wait for a supplier. The free stock covers everything that is left to deliver.",
        "Müügitellimus {order} ei oota tarnijalt kaupa. Kõik, mis on veel lähetada, on laos vabalt olemas."),
    "cmp.way.order_confirm": (
        "Sales order {order} does not wait for a supplier. Only its delivery must be confirmed: {n}.",
        "Müügitellimus {order} ei oota tarnijalt kaupa. Vaja on ainult lähetus kinnitada: {n}."),
    "cmp.way.order_stopped": (
        "Sales order {order} is stopped, so it gets no goods. Reason: {why}.",
        "Müügitellimus {order} seisab ja kaupa ei saa. Põhjus: {why}."),
    "cmp.way.order_unknown": (
        "I found no open sales order {order} with stocked goods left to deliver.",
        "Ma ei leidnud avatud müügitellimust {order}, millel on laokaupa lähetada."),

    "cmp.object.title": ("Object result", "Objekti tulemus"),
    "cmp.object.question": ("How did department KONTOR do in November?", "Kuidas läks osakonnal KONTOR novembris?"),
    "cmp.object.spec": ("Up to 25 object (tag) codes or names in a list or separated by commas", "Kuni 25 objekti koodi või nime loendina või komadega eraldatult"),
    "cmp.object.type": ("Object type", "Objektitüüp"),
    "cmp.object.count": ("Objects", "Objekte"),
    "cmp.object.untyped": ("Without a type", "Tüübita"),
    "cmp.object.income": ("Income", "Tulud"),
    "cmp.object.cost": ("Expenses", "Kulud"),
    "cmp.object.result": ("Result", "Tulemus"),
    "cmp.object.choose": ("Give 1 to 25 object codes or names, or choose one object type.", "Anna 1–25 objekti koodi või nime või vali üks objektitüüp."),
    "cmp.object.size": ("This type has {n} objects. Choose up to 25 codes.", "Seda tüüpi objekte on {n}. Vali kuni 25 koodi."),
    "cmp.object.several": ("I found several matches for “{name}”. Choose a code from {choices}.", "Nimele „{name}“ on mitu vastet. Vali kood loendist {choices}."),
    "cmp.object.dates": ("Give month as YYYY-MM or both from and until as YYYY-MM-DD. The period cannot start in the future.", "Sisesta kuu (month) kujul AAAA-KK või mõlemad kuupäevad (from ja until) kujul AAAA-KK-PP. Periood ei saa alata tulevikus."),
    "cmp.object.overlap": ("Do not add the results. A ledger line can carry several objects.", "Ära liida tulemusi kokku. Ühel kandereal võib olla mitu objekti."),
    "cmp.object.mismatch": ("The accounts do not reconcile with the result in Profit & Loss.", "Kontode summad ei klapi kasumiaruande tulemusega."),
    "cmp.object.unread": ("I could not read this company's Profit & Loss report or its layout.", "Ma ei saanud selle ettevõtte kasumiaruannet lugeda või selle vormi tõlgendada."),
    "cmp.object.previous": ("Set previous_year to yes or no.", "Vali previous_year väärtuseks yes või no."),
    "cmp.object.classes": ("Account {code} is neither an income account nor an expense account in the chart of accounts.", "Konto {code} ei ole kontoplaanis tulu- ega kulukonto."),
    "cmp.object.missing_account": ("I could not find account {code} in the chart of accounts.", "Ma ei leidnud kontoplaanist kontot {code}."),
    "cmp.object.no_card": ("This object has no card.", "Objektil ei ole kaarti."),
    "cmp.object.by_code": ("Ask for objects without a type by code.", "Tüübita objekte saab küsida koodi järgi."),
    "cmp.object.empty": ("No income or costs for {names} in this period.", "{names} – sel perioodil ei ole tulusid ega kulusid."),
    "cmp.object.empty_count": ("{n} objects have no income or costs in this period.", "{n} objektil ei ole sel perioodil tulusid ega kulusid."),
    "cmp.object.empty_last": ("No income or costs for {names} in the same period last year.", "{names} – mullu samal perioodil ei olnud tulusid ega kulusid."),
    "cmp.object.empty_last_count": ("{n} objects had no income or costs in the same period last year.", "{n} objektil ei olnud mullu samal perioodil tulusid ega kulusid."),
    "cmp.object.months": ("Months (2 to 12, YYYY-MM)",
        "Kuud (2–12 kuud, AAAA-KK)"),
    "cmp.object.bad_months": ("Choose objects or one object type. List 2 to 12 different months in YYYY-MM format. Skip future months. Leave the single month, start date and end date blank.", "Vali objektid või üks objektitüüp. Sisesta loendina 2–12 eri kuud kujul AAAA-KK. Ära vali tulevasi kuid. Jäta ühe kuu väli ning algus- ja lõppkuupäev tühjaks."),
    "cmp.object.month_limit": ("I can read up to 60 profit and loss statements. With this selection the maximum number of months is {n}. Choose fewer objects or months.",
        "Saan lugeda kuni 60 kasumiaruannet. Selle valiku korral on suurim kuude arv {n}. Vali vähem objekte või kuid."),
    "cmp.object.month_detail": ("For the figures by account, ask about one object and one month.", "Kontode kaupa summade nägemiseks küsi ühe objekti ja ühe kuu kohta."),
    "cmp.supplier.title": ("Suppliers side by side", "Tarnijate võrdlus"),
    "cmp.supplier.question": ("Compare suppliers 50 and 60. Show our purchases, unpaid purchase invoices and open purchase orders.", "Võrdle tarnijaid 50 ja 60. Näita oste, tasumata ostuarveid ja avatud ostutellimusi."),
    "cmp.supplier.spec": ("Supplier codes or names, up to 25 in a list or separated by commas", "Kuni 25 tarnija koodi või nime loendina või komadega eraldatult"),
    "cmp.supplier.purchases": ("Purchases this year", "Ostud sel aastal"),
    "cmp.supplier.open": ("Unpaid purchase invoices", "Tasumata ostuarved"),
    "cmp.supplier.orders": ("Open purchase orders", "Avatud ostutellimused"),
    "cmp.supplier.last": ("Last purchase invoice date", "Viimase ostuarve kuupäev"),
    "cmp.supplier.held.one": ("{count} purchase invoice is on hold", "{count} arve on ootel"),
    "cmp.supplier.held.few": ("{count} purchase invoices are on hold", "{count} arvet on ootel"),
    "cmp.supplier.held.many": ("{count} purchase invoices are on hold", "{count} arvet on ootel"),
    "cmp.supplier.first": ("To find the biggest suppliers, run {call} first. Then give their codes.", "Suurimate tarnijate leidmiseks käivita esmalt {call}. Seejärel anna nende koodid."),
    "cmp.supplier.several": ("Several suppliers match “{name}”. Choose a supplier code. {names}", "Nimele „{name}“ vastab mitu tarnijat. Vali tarnija kood. {names}"),
    "cmp.supplier.again": ("I could not read all data for {names}. Ask again for up to 25 suppliers at a time.", "Osa tarnijate andmeid jäi lugemata ({names}). Küsi uuesti kuni 25 tarnija kohta korraga."),
    "cmp.supplier.basis": ("Purchases from 1 January through {today} and through {end} last year. Confirmed purchase invoices without VAT, less credit notes. All amounts in base currency.",
                           "Ostud selle aasta 1. jaanuarist kuni {today} ja eelmise aasta 1. jaanuarist kuni {end}. Liitsin kinnitatud ostuarvete käibemaksuta summad ja lahutasin kreeditarvete käibemaksuta summad. Summad on baasvaluutas."),
    "cmp.customer.title": ("Customers side by side", "Klientide võrdlus"),
    "cmp.customer.question": (
        "Compare customers 10003 and 10009. Show sales, open invoices and orders.",
        "Võrdle kliente 10003 ja 10009. Näita müüki, tasumata arveid ja tellimusi."),
    "cmp.customer.spec": (
        "Customer codes or names, up to 25 in a list or separated by commas",
        "Kuni 25 kliendi koodi või nime, loendina või komadega eraldatult"),
    "cmp.customer.sales": ("Sales this year", "Müük sel aastal"),
    "cmp.customer.open": ("Open invoices", "Tasumata arved"),
    "cmp.customer.overdue": ("Of which overdue", "Sellest üle tähtaja"),
    "cmp.customer.orders": ("Open orders", "Avatud tellimused"),
    "cmp.customer.last": ("Last invoice date", "Viimase arve kuupäev"),
    "cmp.customer.undated": ("Overdue includes invoices without a due date", "Arvestasin ka tähtajata arved ületähtajaliste arvete hulka"),
    "cmp.customer.first": (
        "To find the biggest customers, run {call} first. Then give their codes.",
        "Suurimate klientide leidmiseks käivita esmalt {call}. Seejärel anna nende koodid."),
    "cmp.customer.several": (
        "Several customers match “{name}”. Use a code from this list. {names}",
        "Nimele „{name}“ vastab mitu klienti. Vali loendist kliendi kood. {names}"),
    "cmp.customer.again": (
        "Some data could not be read for {names}. Ask again for up to 25 customers at a time.",
        "Ma ei saanud lugeda kõiki nende klientide andmeid: {names}. Küsi uuesti kuni 25 kliendi kohta korraga."),
    "cmp.customer.basis": (
        "Sales from 1 January through {today} and through {end} last year. Confirmed invoices without VAT, less credit notes. All amounts in base currency.",
        "Müük 1. jaanuarist kuni {today} ja mullu kuni {end}. Arvestasin kinnitatud arveid ilma käibemaksuta ja lahutasin kreeditarved. Summad on baasvaluutas."),

    "cmp.itemprice.name": ("Purchase and sales prices", "Ostu- ja müügihinnad"),
    "cmp.itemprice.question": ("What do we pay suppliers for one item and what does it cost in each price list?", "Mis hinnaga ostame artiklit tarnijatelt ja kui palju see eri hinnakirjades maksab?"),
    "cmp.itemprice.item": ("Item code or name", "Artikli kood või nimetus"),
    "cmp.itemprice.days": ("Purchase history in days (1–730, default 365)", "Ostuajaloo pikkus päevades (1–730, vaikimisi 365)"),
    "cmp.itemprice.hint": ("Purchase and sales prices in one report", "Ostu- ja müügihinnad ühe päringuga"),
    "cmp.itemprice.one": ("Enter one item code or name.", "Sisesta ühe artikli kood või nimetus."),
    "cmp.itemprice.no_sum": ("Unit prices cannot be added up.", "Ühikuhindu ei saa liita."),
    "cmp.itemprice.unknown_item": ("Item not found. Check the code or name.", "Artiklit ei leitud. Kontrolli koodi või nimetust."),
    "cmp.itemprice.supplier_name": ("Supplier name", "Tarnija nimi"),
    "cmp.itemprice.supplier_item": ("Supplier's item code", "Tarnija artiklikood"),
    "cmp.itemprice.list_name": ("List name", "Hinnakirja nimetus"),
    "cmp.itemprice.vat": ("VAT", "Käibemaks"),
    "cmp.itemprice.included": ("included", "hinnas"),
    "cmp.itemprice.excluded": ("excluded", "lisandub"),
    "cmp.itemprice.factor": ("Factor", "Koefitsient"),
    "cmp.itemprice.minimum": ("Minimum quantity", "Miinimumkogus"),
    "cmp.itemprice.low": ("Lowest", "Madalaim hind"),
    "cmp.itemprice.high": ("Highest", "Kõrgeim hind"),
    "cmp.itemprice.start": ("Valid from", "Kehtib alates"),
    "cmp.itemprice.purchase": ("Purchase item", "Ostuartikkel"),
    "cmp.itemprice.receipt": ("Last goods receipt", "Viimane laosissetulek"),
    "cmp.itemprice.bill": ("Last purchase invoice", "Viimane ostuarve"),
    "cmp.itemprice.base": ("Base price", "Baashind"),
    "cmp.itemprice.list": ("Price list", "Hinnakiri"),
    "cmp.itemprice.special": ("Customer's own price", "Kliendi erihind"),
    "cmp.itemprice.current": ("current", "kehtib"),
    "cmp.itemprice.future": ("future", "hakkab kehtima"),
    "cmp.itemprice.expired": ("expired", "aegunud"),
    "cmp.itemprice.default": ("default supplier", "vaikimisi tarnija"),
    "cmp.itemprice.delivery": ("delivery time {n} d", "tarneaeg {n} p"),
    "cmp.itemprice.replacement": ("replaces price list {code}", "asendab hinnakirja {code}"),
    "cmp.itemprice.quantity": ("depends on quantity", "sõltub kogusest"),
    "cmp.itemprice.formula": ("formula may recalculate the price", "valem võib hinda muuta"),
    "cmp.itemprice.missing": ("Lists without a stored price for this item ({n}) — {lists}.", "Hinnakirjad, kus artiklil pole salvestatud hinda ({n}) — {lists}."),
    "cmp.itemprice.unread": ("I could not check all the data for {names}.", "Osa andmeid jäi kontrollimata ({names})."),
    "cmp.itemprice.none": ("No purchase item on file.", "Ostuartiklit ei ole."),
    "cmp.itemprice.period": ("Purchases for {dates}. I show purchase invoices only if I find no goods receipt from the same supplier in the same currency.", "Ostud ajavahemikul {dates}. Näitan ostuarveid ainult siis, kui samalt tarnijalt ei ole selles valuutas laosissetulekut."),
    "cmp.itemprice.short": ("For {source}, prices and quantities cover only {dates}.", "Hinnad ja kogused põhinevad ainult perioodi {dates} dokumentidel ({source})."),
    "cmp.itemprice.no_match": ("No matching purchase in the checked period.", "Kontrollitud ajavahemikul ei leidnud ma selle artikli oste."),
    "cmp.itemprice.varied": ("The purchase price changed during the period: {prices}.", "Ostuhind on sel ajavahemikul muutunud: {prices}."),
    "cmp.item.name": ("Everything about one item", "Kõik ühe artikli kohta"),
    "cmp.item.question": (
        "Tell me everything about this item. How is this item doing?",
        "Mis seis on selle artikliga? Räägi mulle kõik selle artikli kohta."),
    "cmp.item.examples": (
        "Overview of item 2007\nWhat do we know about this product?\nHow is this product doing?\nCompare items 2006, 2007 and 2012: stock, sales and margin",
        "Anna ülevaade artiklist 2007\nMida me selle toote kohta teame?\nKuidas sellel artiklil läheb?\nVõrdle artikleid 2006, 2007 ja 2012: laoseis, müük ja kate"),
    "cmp.item.spec": ("Item code or name, or a list of up to 25 codes for one table", "Ühe artikli kood või nimi või kuni 25 artiklikoodi ühe tabeli jaoks"),
    "cmp.item.table": ("Items side by side", "Artiklid kõrvuti"),
    "cmp.item.arrives": ("First arrival", "Esimene saabumine"),
    "cmp.item.left_in": ("sold from stock in the last {n} days: {q}", "müük laost viimase {n} päevaga: {q}"),
    "cmp.item.not_read": ("not read: {names}", "lugemata: {names}"),
    "cmp.item.many": (
        "Items in the table: {n}. Ask about one item alone to see its warehouses, its orders and what to ask next.",
        "Artikleid tabelis: {n}. Kui küsid ühe artikli kohta eraldi, näed selle laoandmeid ja tellimusi. Saad ka soovitusi, mida edasi küsida."),
    "cmp.item.missing": ("Not found: {items}.", "Ei leidnud: {items}."),
    "cmp.item.too_many": (
        "At most {n} items fit in one table. Ask separately for: {items}.",
        "Ühte tabelisse mahub kuni {n} artiklit. Küsi eraldi nende kohta: {items}."),
    "cmp.item.again": (
        "Not everything could be read for: {items}. An empty figure there is unknown, not zero. Ask again for these items.",
        "Kõike ei õnnestunud lugeda nende artiklite kohta: {items}. Tühi lahter tähendab, et arv on teadmata, mitte null. Küsi nende kohta uuesti."),
    "cmp.item.figure": ("Figure", "Väärtus"),
    "cmp.item.details": ("Details", "Täpsemalt"),
    "cmp.item.item": ("Item {item}", "Artikkel {item}"),
    "cmp.item.in_use": ("in use", "kasutusel"),
    "cmp.item.closed": ("the item card is closed", "artiklikaart on suletud"),
    "cmp.item.group": ("item group {group}", "artikliklass {group}"),
    "cmp.item.unit": ("unit {unit}", "ühik {unit}"),
    "cmp.item.no_stock": ("Books keeps no stock for this item", "Books selle artikli kohta laoarvestust ei pea"),
    "cmp.item.orders": ("sales orders: {n}", "müügitellimusi: {n}"),
    "cmp.item.warehouses": ("More warehouses with this item: {names}.", "Seda artiklit on veel ladudes: {names}."),
    "cmp.item.sold": ("Sold in the last {n} days", "Müüdud viimase {n} päevaga"),
    "cmp.item.left": ("sold from stock: {q}", "müük laost: {q}"),
    "cmp.item.last_sale": ("Last sale", "Viimane müük"),
    "cmp.item.never": ("none found", "ei leidnud"),
    "cmp.item.never_in": ("none in the last {n} months", "viimase {n} kuu jooksul ei olnud"),
    "cmp.item.until": ("Stock runs out", "Kaup saab otsa"),
    "cmp.item.no_pace": (
        "cannot say: no sales from stock in the last {n} days",
        "ei saa öelda: viimase {n} päeva jooksul ei ole seda laost müüdud"),
    "cmp.item.no_price": ("no base price on the item card", "artiklikaardil ei ole baashinda"),
    "cmp.item.with_vat": ("base price with VAT", "baashind koos käibemaksuga"),
    "cmp.item.without_vat": ("base price without VAT", "baashind käibemaksuta"),
    "cmp.item.units": ("for {n} units", "{n} ühiku hind"),
    "cmp.item.lists": ("other prices on price lists: {n} ({names})", "teised hinnad hinnakirjades: {n} ({names})"),
    "cmp.item.bought": ("Last purchase price", "Viimane ostuhind"),
    "cmp.item.no_cost": ("the last goods receipts have no price that can be used", "viimastel laosissetulekutel ei ole hinda, mida kasutada"),
    "cmp.item.margin": ("base price without VAT against the last purchase price", "baashind käibemaksuta võrreldes viimase ostuhinnaga"),
    "cmp.item.gaps": ("Gaps on the item card", "Puudused artiklikaardil"),
    "cmp.item.ask.free": ("How many of item {item} are free to sell?", "Kui palju artiklit {item} saab veel müüa?"),
    "cmp.item.ask.deliver": ("What can I deliver today of item {item}?", "Mida saan täna artiklist {item} välja saata?"),
    "cmp.item.ask.arrive": ("When does item {item} arrive from the supplier?", "Millal saabub artikkel {item} tarnijalt?"),
    "cmp.item.ask.sales": ("Compare the sales of item {item} by month with last year.", "Võrdle artikli {item} müüki kuude kaupa eelmise aastaga."),
    "cmp.item.ask.lasts": ("How long does item {item} last, and how much do I order?", "Kui kauaks artiklit {item} jätkub ja kui palju seda juurde tellida?"),
    "cmp.item.ask.price": ("Suggest a new sales price for item {item}.", "Paku artiklile {item} uus müügihind."),
    "cmp.item.ask.bought": ("Did the purchase price of item {item} go up?", "Kas artikli {item} ostuhind on tõusnud?"),
    "cmp.item.ask.margin": ("What is the gross profit of item {item} this year?", "Milline on artikli {item} selle aasta müügikate?"),
    "cmp.item.first": (
        "Item {item} on one page. The question at the end of a row opens more about it.",
        "Artikkel {item} ühes tabelis. Rea lõpus olev küsimus näitab selle kohta rohkem."),
    "cmp.item.free": (
        "Free is what is in stock, less unconfirmed deliveries and reservations. Goods on sales orders are not taken off. A warehouse that is short counts as 0.",
        "Vaba on laos olev kogus, millest on maha arvatud kinnitamata lähetused ja reserveeritud kaup. Müügitellimustel olev kaup ei ole maha arvatud. Ladu, kus kaupa jääb puudu, läheb arvesse nullina."),
    "cmp.item.basis": (
        "Sold is the quantity on confirmed invoices and cash notes, less credit notes. Sold from stock is what deliveries and invoices took from the stock, less returns: the pace comes from it.",
        "Müüdud on kogus kinnitatud arvetel ja kassaarvetel, kreeditarved maha arvatud. Müük laost on kogus, mille lähetused ja arved laost välja viisid, tagastused maha arvatud. Müügitempo arvutan selle järgi."),
    "cmp.item.intrastat": (
        "The commodity code or the weight is missing on the card. That matters only if you buy this item from other EU countries or sell it there. I looked at its last goods receipt and last invoice only.",
        "Kaardil puudub EKN kood või kaal. See on oluline ainult siis, kui ostad seda artiklit teistest EL-i riikidest või müüd sinna. Vaatasin ainult viimast laosissetulekut ja viimast arvet."),
    "cmp.item.unreadable": (
        "I cannot say anything about this item, because I could not read: {names}.",
        "Ma ei saa selle artikli kohta midagi öelda, sest lugeda ei õnnestunud: {names}."),
    "cmp.item.several": (
        "More than one item fits “{item}”: {items}. Ask again with the item code.",
        "„{item}“ sobib mitme artikliga: {items}. Küsi uuesti artiklikoodiga."),
    "cmp.lasts.name": ("How long the stock lasts", "Kui kauaks kaupa jätkub"),
    "cmp.lasts.question": (
        "Which items run out in the next weeks, and how much do I order? How long does our stock last?",
        "Milline kaup saab lähinädalatel otsa ja kui palju seda juurde tellida? Kui kauaks meie kaupa jätkub?"),
    "cmp.lasts.spec.days": ("Days ahead (default 30)", "Mitu päeva ette vaadata (vaikimisi 30)"),
    "cmp.lasts.spec.period": (
        "Sales of how many last days show the pace (default 90)",
        "Mitme viimase päeva müügi järgi arvutada (vaikimisi 90)"),
    "cmp.lasts.spec.item": (
        "Item code: only this item, also when its stock is enough",
        "Artiklikood: ainult see artikkel, ka siis, kui kaupa jätkub"),
    "cmp.lasts.spec.supplier": (
        "Supplier code: only the items usually bought from this supplier",
        "Tarnija kood: ainult artiklid, mida tavaliselt ostetakse sellelt tarnijalt"),
    "cmp.lasts.spec.warehouse": (
        "Warehouse code: only this warehouse (default: all together)",
        "Lao kood: ainult see ladu (vaikimisi kõik laod kokku)"),
    "cmp.lasts.promised": ("Still to deliver", "Veel lähetada"),
    "cmp.lasts.week": ("Sold per week", "Müük nädalas"),
    "cmp.lasts.out": ("Runs out", "Saab otsa"),
    "cmp.lasts.coming": ("Coming", "Tulemas"),
    "cmp.lasts.order": ("To order", "Vaja tellida"),
    "cmp.lasts.remark": ("Remark", "Märkus"),
    "cmp.lasts.bad_days": (
        "Give a whole number from 1 to {most} for {field}.",
        "Anna väljale „{field}“ täisarv vahemikus 1 kuni {most}."),
    "cmp.lasts.unreadable": (
        "I cannot say how long the stock lasts, because I could not read: {names}.",
        "Ma ei saa öelda, kui kauaks kaupa jätkub, sest lugeda ei õnnestunud: {names}."),
    "cmp.lasts.purchase_items": ("purchase items", "ostuartiklid"),
    "cmp.lasts.minimum": ("minimum stock levels", "artikli minimaaltasemed"),
    "cmp.lasts.purchase_settings": ("purchase order settings", "ostutellimuste seadistused"),
    "cmp.lasts.cut": (
        "There were too many stock movements to read. The pace is from the last {n} days only, from {start}.",
        "Laoliikumisi oli lugemiseks liiga palju. Müügitempo on arvutatud ainult viimase {n} päeva järgi, alates {start}."),
    "cmp.lasts.no_sales": (
        "From {start} to {end} I found no sales that took goods out of stock. Without sales I cannot say how long the stock lasts.",
        "Vahemikus {start} kuni {end} ei leidnud ma müüki, millega kaup laost välja läks. Ilma müügita ei saa ma öelda, kui kauaks kaupa jätkub."),
    "cmp.lasts.no_items": (
        "No item has {supplier} as its usual supplier in the purchase items. Ask without the supplier.",
        "Ostuartiklite registris pole tarnijat {supplier} märgitud ühegi artikli vaikimisi tarnijaks. Küsi ilma tarnijata."),
    "cmp.lasts.now": ("out now", "otsas"),
    "cmp.lasts.far": ("not within {n} days", "mitte {n} päeva jooksul"),
    "cmp.lasts.closed": ("item card is closed: do not order", "artiklikaart on suletud: ära telli"),
    "cmp.lasts.few_days": ("uncertain, days with sales: {n}", "ebakindel, müügiga päevi: {n}"),
    "cmp.lasts.new": ("new item, pace from {n} days", "uus artikkel, tempo {n} päeva järgi"),
    "cmp.lasts.raised": (
        "{q} is needed, raised to the supplier's order quantity",
        "vaja on {q}, suurendatud tarnija tellimiskoguseni"),
    "cmp.lasts.drafted": (
        "{q} is already on unconfirmed purchase order {orders}: do not order it twice",
        "{q} on juba kinnitamata ostutellimusel {orders}: ära telli topelt"),
    "cmp.lasts.no_supplier": (
        "These items have no usual supplier in the purchase items, so choose one first: {items}.",
        "Nendel artiklitel ei ole ostuartiklite registris vaikimisi tarnijat, vali enne tarnija: {items}."),
    "cmp.lasts.too_late": (
        "enough is ordered, but it can come too late",
        "kaupa on piisavalt tellitud, kuid see võib hiljaks jääda"),
    "cmp.lasts.sum": (
        "Items that run out by {day}: {n}, out already: {now}. Other items with sales have enough: {enough}.",
        "Hiljemalt {day} otsa saavaid artikleid on {n}, neist juba otsas on {now}. Teisi müüdud artikleid jätkub: {enough}."),
    "cmp.lasts.none": (
        "No item with sales runs out by {day}. Items checked: {n}.",
        "Ükski müüdud artikkel ei saa hiljemalt {day} otsa. Kontrollitud artikleid: {n}."),
    "cmp.lasts.uncertain": (
        "{n} of the listed items were sold on fewer than 3 days. Their pace is uncertain: check before you order.",
        "Nimekirjas on {n} artiklit, mida müüdi vähem kui kolmel päeval. Nende tempo on ebakindel: kontrolli enne tellimist."),
    "cmp.lasts.undated": (
        "Goods that are late or have no planned date are not used for the day the stock runs out. They are taken off “To order”. Ask the supplier for the date.",
        "Hilinenud või planeeritud kuupäevata kaupa ma otsasaamise päeva arvutamisel ei arvesta. Veerust „Vaja tellida“ on see maha võetud. Küsi tarnijalt kuupäev."),
    "cmp.lasts.unchecked": (
        "For {n} items I did not check if they are new. A new item can run out sooner than shown.",
        "{n} artikli puhul ma ei kontrollinud, kas need on uued. Uus artikkel võib otsa saada varem, kui siin näha."),
    "cmp.lasts.suppliers_cut": (
        "Only the first {n} rows show the supplier and use its order quantities. Ask by supplier to see the others.",
        "Ainult esimesel {n} real on tarnija näha ja tema tellimiskogused arvesse võetud. Ülejäänute nägemiseks küsi tarnija kaupa."),
    "cmp.lasts.varieties": (
        "These sales orders have rows with varieties, which I did not count: {orders}.",
        "Nendel müügitellimustel on teisenditega ridu, mida ma ei arvestanud: {orders}."),
    "cmp.lasts.basis": (
        "The pace comes from the goods sold out of stock from {start} to {end}, less returns. Write-offs and production are not counted. It is the past: a season or one large sale can change it.",
        "Tempo aluseks on {start} kuni {end} laost müüdud kaup, millest tagastused on maha võetud. Mahakandmisi ja tootmist ma ei arvesta. See on minevik: hooaeg või üks suur müük võib pilti muuta."),
    "cmp.lasts.formula": (
        "To order = sales of {n} days + still to deliver + minimum level - in stock - what comes in these days. Items without sales are not here, also when an order waits for them.",
        "Vaja tellida = {n} päeva müük + veel lähetada + minimaaltase - laoseis - selle aja jooksul saabuv kaup. Müügita artikleid siin ei ole, ka siis, kui mõni tellimus neid ootab."),
    "cmp.counter.name": ("Ordered quantities in Books against the open orders", "Booksi tellitud kogused ja avatud tellimused"),
    "cmp.counter.question": (
        "Is the Deficiency List right? Do the ordered quantities in Item Status match the open orders?",
        "Kas aruanne Täiendamisvajadus on õige? Kas artikli hetkeseisu tellitud kogused klapivad avatud tellimustega?"),
    "cmp.counter.kind": ("Order kind", "Tellimuse liik"),
    "cmp.counter.kept": ("Counter in Books", "Books arvestab"),
    "cmp.counter.open": ("On the open orders", "Avatud tellimustel"),
    "cmp.counter.difference": ("Difference", "Vahe"),
    "cmp.counter.missing": ("Missing orders", "Puuduvad tellimused"),
    "cmp.counter.kind.sales": ("Sales orders", "Müügitellimused"),
    "cmp.counter.kind.purchase": ("Purchase orders", "Ostutellimused"),
    "cmp.counter.kind.confirmed": ("Confirmed purchase orders", "Kinnitatud ostutellimused"),
    "cmp.counter.sum": (
        "Stocked items compared with the open orders: {n}. Right: {right}. Wrong: {wrong}.",
        "Võrdlesin laoartiklite tellitud koguseid avatud tellimustega. Artikleid kokku: {n}. Õiged: {right}. Valed: {wrong}."),
    "cmp.counter.idle": (
        "Items with no ordered quantity in Books and no open order: {n}.",
        "Artikleid, millel pole Booksis tellitud kogust ega avatud tellimust: {n}."),
    "cmp.counter.part": ("I compared only these: {kinds}.", "Võrdlesin ainult neid: {kinds}."),
    "cmp.counter.deficiency": (
        "The Books report “Deficiency List” uses these counters.", "Booksi aruanne „Täiendamisvajadus“ kasutab neid koguseid."),
    "cmp.counter.much": ("It can show too much to buy for: {items}.", "See võib näidata liiga suurt ostuvajadust artiklitel {items}."),
    "cmp.counter.little": ("It can show too little to buy for: {items}.", "See võib näidata liiga väikest ostuvajadust artiklitel {items}."),
    "cmp.counter.gone": (
        "These orders are no longer in the register, but Books still counts their quantities: {orders}.",
        "Neid tellimusi registris enam ei ole, aga Books arvestab nende koguseid edasi: {orders}."),
    "cmp.counter.cause": (
        "Where no missing order is named, the item history does not show the cause.",
        "Kui puuduvat tellimust ei ole nimetatud, siis artikli ajaloost põhjust ei selgu."),
    "cmp.counter.looked": (
        "I looked for missing orders only for the {n} items with the biggest difference.",
        "Puuduvaid tellimusi otsisin ainult suurima vahega artiklitel. Neid oli {n}."),
    "cmp.counter.repair": (
        "The maintenance “Recalculate Item Status” (module Technics > Functions > Maintenance) counts these quantities again. Run it at the end of the working day: in a big database it takes long. Then ask me again.",
        "Hooldus „Arvuta artikli hetkeseis ümber“ (moodul Tehnika > Funktsioonid > Hooldus) arvutab need kogused uuesti. Käivita see tööpäeva lõpus: suures andmebaasis võtab see kaua aega. Seejärel küsi minult uuesti."),
    "cmp.counter.unchecked": (
        "Not checked, because this comparison cannot prove a fault there: {items}.",
        "Kontrollimata jäid artiklid, mille puhul see võrdlus viga ei tõesta: {items}."),
    "cmp.counter.why.plain": ("not stocked items", "ei ole laoartikkel"),
    "cmp.counter.why.structured": ("structured items and their parts", "struktuurartiklid ja nende osad"),
    "cmp.counter.why.variety": ("items with a variety", "teisendiga artiklid"),
    "cmp.counter.why.drop": ("drop shipment", "kaup läheb tarnijalt otse kliendile"),
    "cmp.counter.why.over": ("more was delivered or received than ordered", "lähetatud või saabunud on rohkem, kui telliti"),
    "cmp.counter.why.finished": (
        "a finished order can be the reason, and there are too many of them to read",
        "põhjus võib olla lõpetatud tellimuses, aga neid on lugemiseks liiga palju"),
    "cmp.counter.why.card": ("no item card", "artiklikaart puudub"),
    "cmp.counter.why.moving": ("the counter changed during the check", "kogus muutus kontrolli ajal"),
    "cmp.counter.basis": (
        "My other answers about stock and orders add up the order lines. They do not use these counters.",
        "Minu teised vastused lao ja tellimuste kohta liidavad tellimuste ridu ega kasuta neid koguseid."),
    "cmp.counter.unknown": (
        "I found no ordered quantities of a stocked item with the code {item}.", "Ma ei leidnud laoartiklit koodiga {item}, millel oleks tellitud koguseid."),
    "cmp.counter.unreadable": (
        "I cannot compare the ordered quantities, because I could not read: {names}.", "Tellitud koguseid ei saa võrrelda, sest lugeda ei õnnestunud: {names}."),
    "cmp.counter.unread": (
        "I could not read: {names}. What depends on it is not in this answer.", "Lugeda ei õnnestunud: {names}. Sellest sõltuvat osa vastuses ei ole."),
    "cmp.counter.read_kept": ("the counters of the items", "artiklite tellitud kogused"),
    "cmp.counter.read_recipes": ("recipes", "retseptid"),

    "cmp.twice.name": ("Did goods leave stock twice or not at all", "Kas kaup läks laost kaks korda või üldse mitte"),
    "cmp.twice.question": (
        "Did any goods leave stock twice? Which invoiced goods have not left stock?",
        "Kas mõni kaup arvestati laost maha kaks korda? Milline arvel olev kaup on veel laost maha arvestamata?"),
    "cmp.twice.spec.sStartDate": (
        "First invoice date (default three months ago)",
        "Arve kuupäev alates (vaikimisi kolm kuud tagasi)"),
    "cmp.twice.spec.sEndDate": ("Last invoice date (default today)", "Arve kuupäev kuni (vaikimisi täna)"),
    "cmp.twice.bad": (
        "Give the dates as YYYY-MM-DD. The first date must not be after today or after the last date.",
        "Sisesta kuupäevad kujul AAAA-KK-PP. Algus ei tohi olla tänasest ega lõpust hilisem."),
    "cmp.twice.title": (
        "Goods that left stock twice or not at all, invoices {start} – {end}",
        "Laost kaks korda või üldse mitte läinud kaup, arved {start} – {end}"),
    "cmp.twice.quantity": ("Quantity", "Kogus"),
    "cmp.twice.pair": ("invoice {invoice} and delivery {delivery}", "arve {invoice} ja lähetus {delivery}"),
    "cmp.twice.sum_twice": (
        "The same item left stock twice: {items}.",
        "Sama artikkel arvestati laost maha kaks korda: {items}."),
    "cmp.twice.sum_none": ("I found no goods that left stock twice.", "Ma ei leidnud kaupa, mis oleks laost kaks korda maha arvestatud."),
    "cmp.twice.sum_unsure": (
        "I cannot say if goods left stock twice, because I could not check everything.",
        "Ma ei saa öelda, kas mõni kaup arvestati laost maha kaks korda, sest kõike ei õnnestunud kontrollida."),
    "cmp.twice.sum_check": ("Possibly twice, please check: {items}.", "Võib-olla kaks korda, kontrolli üle: {items}."),
    "cmp.twice.sum_ahead": ("Invoiced, but still in stock: {items}.", "Arve on tehtud, aga kaup on veel laos: {items}."),
    "cmp.twice.no_delivery": ("no delivery", "lähetust pole"),
    "cmp.twice.twice": (
        "Twice: the delivery and the invoice both took it from stock",
        "Kaks korda: kaup arvestati laost maha nii lähetuse kui ka arve alusel"),
    "cmp.twice.twice_do": (
        "Check the row that was added to the invoice by hand. If the goods went out once, stock is too low.",
        "Kontrolli arvele käsitsi lisatud rida. Kui kaup läks välja ühe korra, on laoseis liiga väike."),
    "cmp.twice.check": (
        "Check: a delivery without an order took the same quantity for the same customer",
        "Kontrolli: sama kliendi tellimuseta lähetus võttis laost sama koguse"),
    "cmp.twice.check_do": (
        "Check if this is one sale. If it is, stock is too low.",
        "Kontrolli, kas see on üks müük. Kui on, siis on laoseis liiga väike."),
    "cmp.twice.wait": ("Not out of stock yet: the delivery is not confirmed", "Veel laos: lähetus on kinnitamata"),
    "cmp.twice.wait_do": ("Confirm the delivery when the goods go out.", "Kinnita lähetus, kui kaup välja läheb."),
    "cmp.twice.none": (
        "Not out of stock yet: the order has no delivery for these goods",
        "Veel laos: tellimusel pole selle kauba lähetust"),
    "cmp.twice.none_do": (
        "Make a delivery from the order when the goods go out.",
        "Tee tellimusest lähetus, kui kaup välja läheb."),
    "cmp.twice.still": (
        "Invoices without an order that moved no stock: {n}. This is right if your goods leave with a delivery. If they should leave with the invoice, the tick “Update Stock” was missing.",
        "Tellimuseta arveid, mis laoseisu ei muutnud: {n}. See on õige, kui kaup läheb välja lähetusega. Kui kaup peab välja minema arvega, oli märge „Muuda ladu“ panemata."),
    "cmp.twice.old": (
        "Invoices that I did not judge, because the item history does not have them: {n}, the newest from {day}.",
        "Arveid, mida ma ei hinnanud, sest artikli ajaloos neid pole: {n}, uusim {day}."),
    "cmp.twice.rule": (
        "I used the item history as proof, not the tick “Update Stock” on the invoice. With the tick, a row made from an order still takes nothing from stock, but a row added by hand does.",
        "Tõendiks võtsin artikli ajaloo, mitte arve märke „Muuda ladu“. Ka märkega ei võta tellimusest tehtud rida laost midagi, aga käsitsi lisatud rida võtab."),
    "cmp.twice.unreadable": (
        "I cannot answer, because I could not read: {names}. Try a shorter period.",
        "Ma ei saa vastata, sest lugeda ei õnnestunud: {names}. Proovi lühemat perioodi."),
    "cmp.twice.unread": (
        "I could not check: {names}. More cases can exist.",
        "Kontrollida ei õnnestunud: {names}. Juhtumeid võib olla rohkem."),
    "cmp.twice.read_invoices": ("sales invoices", "müügiarved"),
    "cmp.twice.read_deliveries": ("deliveries", "lähetused"),
    "cmp.twice.read_returns": ("returns from customers", "tagastused klientidelt"),
    "cmp.twice.read_orders": ("open sales orders", "avatud müügitellimused"),

    "cmp.serial.name": ("Where is this serial or batch number", "Kus see seeria- või partiinumber on"),
    "cmp.serial.question": (
        "Where is this serial or batch number, who bought it and when did it come in?",
        "Kus see seeria- või partiinumber on, kes selle ostis ja millal see lattu tuli?"),
    "cmp.serial.spec.serial": (
        "Serial or batch number, a part of it is enough. Keep the zeros at the start, for example \"00123\"",
        "Seeria- või partiinumber, piisab osast. Jäta algusnullid alles, näiteks \"00123\""),
    "cmp.serial.spec.item": ("Item code", "Artiklikood"),
    "cmp.serial.spec.days": ("How many days ahead (default 90)", "Mitu päeva ette vaadata (vaikimisi 90)"),
    "cmp.serial.spec.location": ("Warehouse code", "Lao kood"),
    "cmp.serial.bad": ("Enter a value as text: {field}.", "Sisesta väärtus tekstina: {field}."),
    "cmp.serial.one": (
        "Give one serial or batch number, not a range.",
        "Anna üks seeria- või partiinumber, mitte vahemik."),
    "cmp.serial.bad_days": (
        "Give the number of days as a whole number from 0 to {most}.",
        "Anna päevade arv täisarvuna 0 kuni {most}."),
    "cmp.serial.title": ("Serial or batch number {number}", "Seeria- või partiinumber {number}"),
    "cmp.serial.item": ("Item", "Artikkel"),
    "cmp.serial.item_name": ("Name", "Nimetus"),
    "cmp.serial.number": ("Serial or batch number", "Seeria- või partiinumber"),
    "cmp.serial.what": ("What", "Mis"),
    "cmp.serial.contact": ("Customer or supplier", "Klient või tarnija"),
    "cmp.serial.best": ("Best before", "Parim enne"),
    "cmp.serial.days": ("Days left", "Päevi jäänud"),
    "cmp.serial.value": ("Value", "Väärtus"),
    "cmp.serial.state": ("State", "Seis"),
    "cmp.serial.now": ("In stock now", "Praegu laos"),
    "cmp.serial.sold": ("Sold, by “Known Serial Numbers”", "Müüdud, registri „Müüdud seadmed“ järgi"),
    "cmp.serial.waiting": ("{kind}, not confirmed", "{kind}, kinnitamata"),
    "cmp.serial.pieces": ("quantity {q}", "kogus {q}"),
    "cmp.serial.in_stock": (
        "Item {item}, number {number}. In stock by warehouse: {places}.",
        "Artikkel {item}, number {number}. Laos ladude kaupa: {places}."),
    "cmp.serial.gone": (
        "Item {item}, number {number}. It is not in stock.",
        "Artikkel {item}, number {number}. Laos seda ei ole."),
    "cmp.serial.found": ("Item {item}, number {number}.", "Artikkel {item}, number {number}."),
    "cmp.serial.below": (
        "A quantity below zero means that the goods left this warehouse without coming in with this number. Check the number on the goods receipt.",
        "Miinuses kogus tähendab, et kaup läks sellest laost välja, aga selle numbriga pole seda sisse tulnud. Kontrolli numbrit laosissetulekul."),
    "cmp.serial.came": ("Came in: {items}.", "Tuli lattu: {items}."),
    "cmp.serial.bought": ("Bought by: {items}.", "Ostja: {items}."),
    "cmp.serial.back": (
        "It was sold, but it came back or was credited.",
        "See müüdi, kuid tuli tagasi või krediteeriti."),
    "cmp.serial.returned": ("Came back: {items}.", "Tagasi tuli: {items}."),
    "cmp.serial.credited": (
        "Credited, but the stock did not change: credit note {numbers}.",
        "Krediteeritud, aga laoseis ei muutunud: kreeditarve {numbers}."),
    "cmp.serial.no_customer": ("I could not read the customer of: {items}.", "Järgmistelt dokumentidelt ei õnnestunud kliendi andmeid lugeda: {items}."),
    "cmp.serial.left": ("Left stock without a sale: {items}.", "Läks laost välja ilma müügita: {items}."),
    "cmp.serial.known": (
        "“Known Serial Numbers” says: sold to {who} on {day}.",
        "Register „Müüdud seadmed“ ütleb: müüdud {day}, klient {who}."),
    "cmp.serial.known_undated": (
        "“Known Serial Numbers” names the customer {who}, without a sales date.",
        "Registris „Müüdud seadmed“ on klient {who}, müügi kuupäeva pole."),
    "cmp.serial.known_back": (
        "It is in stock now, so it may have come back. Please check.",
        "Praegu on see laos, seega võis see tagasi tulla. Kontrolli üle."),
    "cmp.serial.warranty": ("Warranty until {day}.", "Garantii kuni {day}."),
    "cmp.serial.no_document": ("without a document number", "dokumendi numbrita"),
    "cmp.serial.no_sale": (
        "The item history shows no sale of this number. A sale can be older than the history.",
        "Artikli ajaloos selle numbri müüki ei ole. Müük võib olla ajaloost vanem."),
    "cmp.serial.no_way": (
        "The item history does not show how it left or who bought it. A sale can be older than the history.",
        "Artikli ajaloost ei selgu, kuidas see laost läks ega kes selle ostis. Müük võib olla ajaloost vanem."),
    "cmp.serial.draft": ("Not confirmed yet: {document}.", "Veel kinnitamata: {document}."),
    "cmp.serial.items": (
        "The same number is on {n} items: {items}. Give the item code to see only one.",
        "Sama number on {n} artiklil: {items}. Kui soovid näha ainult üht, anna artiklikood."),
    "cmp.serial.other_item": (
        "Number {number} is not on item {item}. It is on: {items}.",
        "Artiklil {item} numbrit {number} pole. Selle numbriga artiklid: {items}."),
    "cmp.serial.several": (
        "{n} numbers contain “{part}”. Which one do you mean?",
        "Numbreid, milles on „{part}“: {n}. Millist neist mõtled?"),
    "cmp.serial.not_found": (
        "I found no serial or batch number that contains “{number}” in the stock of each number or in “Known Serial Numbers”. The item history and the unconfirmed deliveries and goods receipts do not have exactly this number either.",
        "Ma ei leidnud seeria- ja partiinumbrite kaupa peetavast laoseisust ega registrist „Müüdud seadmed“ ühtegi numbrit, mis sisaldaks „{number}“. Täpselt seda numbrit pole ka artikli ajaloos, kinnitamata lähetustel ega kinnitamata laosissetulekutel."),
    "cmp.serial.unreadable": (
        "I did not find the number {number}, but I could not check everything. I could not read: {names}.",
        "Ma ei leidnud numbrit {number}, kuid kõike ei õnnestunud kontrollida. Lugeda ei saanud: {names}."),
    "cmp.serial.unread": (
        "I could not check: {names}. This can change the answer.",
        "Kontrollida ei õnnestunud: {names}. See võib vastust muuta."),
    "cmp.serial.cap": (
        "This number is on {all} documents. I opened {n} of them, sales first. The others are listed without a name.",
        "See number on {all} dokumendil. Avasin neist {n}, müügid eespool. Teised on loetelus ilma nimeta."),
    "cmp.serial.read_stock": ("the stock of each serial and batch number", "laoseis seeria- ja partiinumbrite kaupa"),
    "cmp.serial.read_known": ("the register “Known Serial Numbers”", "register „Müüdud seadmed“"),
    "cmp.serial.read_drafts_SHVc": ("unconfirmed deliveries", "kinnitamata lähetused"),
    "cmp.serial.read_drafts_PUVc": ("unconfirmed goods receipts", "kinnitamata laosissetulekud"),
    "cmp.serial.read_documents": ("some of the documents", "osa dokumentidest"),
    "cmp.serial.read_places": ("warehouses", "laod"),
    "cmp.serial.expiring.name": ("Goods that expire soon", "Peagi aeguv kaup"),
    "cmp.serial.expiring.question": (
        "Which batches expire soon or have expired?",
        "Millised partiid aeguvad varsti või on juba aegunud?"),
    "cmp.serial.expiring.title": (
        "Goods in stock with a best-before date up to {day}",
        "Laos olev kaup, mille „parim enne“ kuupäev on hiljemalt {day}"),
    "cmp.serial.expiring.expired": ("expired", "aegunud"),
    "cmp.serial.expiring.expiring": ("expires soon", "aegub peagi"),
    "cmp.serial.expiring.sum_expired": (
        "Expired and still in stock: {n}, value {value}. {items}.",
        "Aegunud, aga veel laos: {n}, väärtus {value}. {items}."),
    "cmp.serial.expiring.sum_expiring": (
        "Expires by {day}: {n}, value {value}. {items}.",
        "Aegub hiljemalt {day}: {n}, väärtus {value}. {items}."),
    "cmp.serial.expiring.no_expired": ("Nothing in stock has expired.", "Laos ei ole aegunud kaupa."),
    "cmp.serial.expiring.no_expiring": ("Nothing in stock expires by {day}.", "Kuni {day} ei aegu laos midagi."),
    "cmp.serial.expiring.unpriced": (
        "Without a cost price, so not in the value: {n}.",
        "Omahinnata ja seetõttu väärtusest väljas: {n}."),
    "cmp.serial.expiring.unknown": (
        "I did not find this code in Books: {field} {code}.",
        "Booksis sellist koodi ei ole: {field} {code}."),
    "cmp.serial.expiring.unreadable": (
        "I cannot answer, because I could not read: {names}. Give an item code to read less.",
        "Ma ei saa vastata, sest lugeda ei õnnestunud: {names}. Anna artiklikood, siis on lugemist vähem."),
    "cmp.serial.expiring.basis": (
        "Only goods with a serial or batch number and a best-before date are here. Goods whose last day is today have not expired yet. The value is the quantity times the cost price of the number.",
        "Siin on ainult seeria- või partiinumbriga kaup, millel on „parim enne“ kuupäev. Kui see kuupäev on täna, ei ole kaup veel aegunud. Väärtus on kogus korda selle numbri omahind."),
    "cmp.value.name": ("Stock value against the stock account", "Laoseisu väärtuse ja laokonto võrdlus"),
    "cmp.value.question": (
        "Why does the stock value not match the stock account in the balance sheet?",
        "Miks laoseisu väärtus ei klapi laokonto saldoga bilansis?"),
    "cmp.value.spec.date": ("Date (default today)", "Kuupäev (vaikimisi täna)"),
    "cmp.value.spec.sStartDate": (
        "First date, to compare only the changes of one period",
        "Alguskuupäev, kui võrrelda ainult ühe perioodi muutusi"),
    "cmp.value.bad": (
        "Give the dates as YYYY-MM-DD. The date must not be after today, and the first date must not be after it.",
        "Sisesta kuupäevad kujul AAAA-KK-PP. Kuupäev ei tohi olla tänasest hilisem ja algus ei tohi olla sellest hilisem."),
    "cmp.value.title": ("Stock value and the stock account, {day}", "Laoseisu väärtus ja laokonto, {day}"),
    "cmp.value.title_period": (
        "Changes in the stock value and the stock account, {start} – {end}",
        "Laoseisu väärtuse ja laokonto muutused, {start} – {end}"),
    "cmp.value.text": ("Item or text", "Artikkel või tekst"),
    "cmp.value.stock": ("In stock", "Laos"),
    "cmp.value.account": ("On the account", "Kontol"),
    "cmp.value.difference": ("Difference", "Vahe"),
    "cmp.value.cause": ("Cause", "Põhjus"),
    "cmp.value.do": ("What to do", "Mida teha"),
    "cmp.value.journal": ("Journal entry", "Käsitsi tehtud kanne"),
    "cmp.value.documents": ("Documents: {n}", "Dokumente: {n}"),
    "cmp.value.sum": (
        "On {day} the stock value by the item history is {stock}. The stock account ({codes}) shows {account}. The difference is {difference}.",
        "Seisuga {day} on laoseisu väärtus artikli ajaloo järgi {stock}. Laokontol ({codes}) on {account}. Vahe on {difference}."),
    "cmp.value.sum_period": (
        "From {start} to {day} the stock value changed by {stock}. The stock account ({codes}) changed by {account}. The difference is {difference}.",
        "Perioodil {start} – {day} muutus laoseisu väärtus {stock} võrra. Laokonto ({codes}) saldo muutus {account} võrra. Vahe on {difference}."),
    "cmp.value.cut": (
        "This is not the whole difference. I could not read all the older documents and entries, so I compared only from {day}. I did not examine the difference from before that day. To look further back, give a shorter period with a first and a last date.",
        "See ei ole kogu vahe. Kõiki vanemaid dokumente ja kandeid ei õnnestunud lugeda, seepärast võrdlesin ainult alates {day}. Varasemat vahet ma ei uurinud. Varasema aja vaatamiseks anna lühem periood alguse ja lõpuga."),
    "cmp.value.before": ("I did not examine the difference from before {day}.", "Enne {day} tekkinud vahet ma ei uurinud."),
    "cmp.value.no_sheet": (
        "I could not read the balance sheet, so the figure of the account is the sum of its entries. The balance sheet can show another figure.",
        "Bilanssi ei õnnestunud lugeda, seepärast on konto summa arvutatud kannetest. Bilansis võib olla teine summa."),
    "cmp.value.off_sheet": (
        "The balance sheet does not show the account {codes}. Its figure here is the sum of its entries.",
        "Bilansis pole kontot {codes}. Selle summa on siin arvutatud kannetest."),
    "cmp.value.opening": (
        "Opening balance without documents: {stock} in stock and {account} on the account, difference {difference}. {do}",
        "Dokumentideta algsaldo: laos {stock} ja kontol {account}, vahe {difference}. {do}"),
    "cmp.value.group": ("{cause}: {detail}. Difference {sum}. {do}", "{cause}: {detail}. Vahe {sum}. {do}"),
    "cmp.value.months": (
        "The biggest differences from documents, by month: {months}.",
        "Dokumentide suurimad vahed kuude kaupa: {months}."),
    "cmp.value.same": ("Documents with the same amount in stock and on the account: {n}.", "Dokumente, mille summa on laos ja kontol sama: {n}."),
    "cmp.value.equal": ("I found no document with a difference.", "Ma ei leidnud ühtegi dokumenti, mille summad erinevad."),
    "cmp.value.list": ("The report “Stock List” can show another value than the item history. {parts}", "Aruanne „Laoseis“ võib näidata teist väärtust kui artikli ajalugu. {parts}"),
    "cmp.value.list_closed": ("It leaves out closed items, here {amount}.", "Suletud artikleid seal ei ole. Nende väärtus on {amount}."),
    "cmp.value.list_part": ("I checked only the {n} items with the biggest value.", "Vaatasin ainult {n} suurima väärtusega artiklit."),
    "cmp.value.list_below": (
        "Items with a quantity below zero: {n}. The report values them in its own way.",
        "Miinuses artikleid: {n}. Nende väärtuse arvutab aruanne teisiti."),
    "cmp.value.rule": (
        "Difference = stock minus account. Do not delete or unconfirm stock documents to correct it. The report “Transaction Checking” also compares documents with their entries.",
        "Vahe = ladu miinus konto. Ära kustuta laodokumente ega võta neilt kinnitust maha, et vahet parandada. Dokumente ja nende kandeid võrdleb ka aruanne „Kannete kontroll“."),
    "cmp.value.unreadable": (
        "I cannot compare, because I could not read: {names}.",
        "Ma ei saa võrrelda, sest lugeda ei õnnestunud: {names}."),
    "cmp.value.shorter": ("Give a shorter period with a first and a last date.", "Anna lühem periood alguse ja lõpuga."),
    "cmp.value.unread": (
        "I could not check: {names}. This can change the answer.",
        "Kontrollida ei õnnestunud: {names}. See võib vastust muuta."),
    "cmp.value.no_account": (
        "No stock account is set in the setting “Account Usage Stock”, on a warehouse or on an item group. I have nothing to compare the stock with.",
        "Laokontot pole seadistuses „Lausendamine, ladu“, laokaardil ega artikliklassil. Mul pole laoseisu millegagi võrrelda."),
    "cmp.value.read_accounts": ("the setting “Account Usage Stock”", "seadistus „Lausendamine, ladu“"),
    "cmp.value.read_warehouses": ("the stock accounts of the warehouses", "ladude laokontod"),
    "cmp.value.read_groups": ("the stock accounts of the item groups", "artikliklasside laokontod"),
    "cmp.value.read_costs": ("the setting “Cost Accounting”", "seadistus „Kuluarvestus“"),
    "cmp.value.read_years": ("the fiscal years", "arvestusaastad"),
    "cmp.value.read_entries": ("ledger entries", "finantskanded"),
    "cmp.value.read_openings": ("opening balances", "algsaldod"),
    "cmp.value.cause.opening": ("Opening balance without documents", "Dokumentideta algsaldo"),
    "cmp.value.do.opening": (
        "Ask your accountant to compare the opening stock with the opening balance of the account.",
        "Palu raamatupidajal võrrelda lao algseisu konto algsaldoga."),
    "cmp.value.cause.no_entry": ("The document has no ledger entry", "Dokumendil pole finantskannet"),
    "cmp.value.do.no_entry": (
        "The entry was deleted or never made. With your accountant, make it with the maintenance “Create N/L Transactions”.",
        "Kanne on kustutatud või jäi tegemata. Koosta see koos raamatupidajaga hooldusega „Koosta pearaamatu kanded“."),
    "cmp.value.cause.setting": (
        "No ledger entry: the setting “Sub Systems” makes none for this document",
        "Finantskannet pole: seadistus „Allsüsteemid“ seda sellele dokumendile ei tee"),
    "cmp.value.do.setting": (
        "Check the tick and the start date in the setting “Sub Systems” with your accountant.",
        "Vaata koos raamatupidajaga üle märge ja alguskuupäev seadistuses „Allsüsteemid“."),
    "cmp.value.cause.other_account": ("The entry does not use the stock account", "Kandes pole laokontot"),
    "cmp.value.do.other_account": (
        "Open the entry and check its accounts. An account was changed, or the cost was not posted.",
        "Ava kanne ja kontrolli kontosid. Kontot on muudetud või jäi kulu kandmata."),
    "cmp.value.cause.amount": ("The entry has another amount", "Kande summa on teine"),
    "cmp.value.do.amount": (
        "Compare the cost on the document with its entry. The entry was changed, or the cost was calculated again later.",
        "Võrdle dokumendi kulu selle kandega. Kannet on muudetud või arvutati kulu hiljem ümber."),
    "cmp.value.cause.no_stock": ("The entry is on the stock account, but stock did not change", "Kanne on laokontol, aga laoseis ei muutunud"),
    "cmp.value.do.no_stock": (
        "Open the document. Check if it is confirmed and why it did not change stock.",
        "Ava dokument. Kontrolli, kas see on kinnitatud ja miks see laoseisu ei muutnud."),
    "cmp.value.cause.date": ("The document and its entry have different dates", "Dokumendil ja kandel on erinev kuupäev"),
    "cmp.value.do.date": (
        "Compare the two dates. The difference goes away when both dates are inside the period.",
        "Võrdle kuupäevi. Vahe kaob, kui mõlemad kuupäevad on perioodi sees."),
    "cmp.value.cause.manual": ("An entry was made on the stock account by hand", "Laokontole on tehtud käsitsi kanne"),
    "cmp.value.do.manual": (
        "Ask your accountant why the entry uses the stock account.",
        "Küsi raamatupidajalt, miks see kanne on laokontol."),
    "cmp.value.cause.other": ("A document that does not change stock uses the stock account", "Laokontot kasutab dokument, mis laoseisu ei muuda"),
    "cmp.value.do.other": (
        "Open the document and check the account on its rows.",
        "Ava dokument ja kontrolli kontot selle ridadel."),
    "cmp.value.stock_document": ("Other stock document", "Muu laodokument"),
    "cmp.value.cause.unknown": ("A stock document whose ledger entry I cannot identify", "Laodokument, mille finantskannet ma ei suuda tuvastada"),
    "cmp.value.do.unknown": ("Open the document and look for its entry.", "Ava dokument ja otsi üles selle kanne."),
    "cmp.value.cause.unchecked": (
        "I could not check whether the document or its entry has an earlier date",
        "Ma ei saanud kontrollida, kas dokumendil või selle kandel on varasem kuupäev"),
    "cmp.value.do.unchecked": (
        "Open the document and compare its date with the date of its entry.",
        "Ava dokument ja võrdle selle kuupäeva kande kuupäevaga."),
    "cmp.value.cause.on_invoice": (
        "Delivered and invoiced at different times",
        "Lähetus ja arve on tehtud eri ajal"),
    "cmp.value.do.on_invoice": (
        "By your setting “Cost Accounting” the invoice posts the cost, not the delivery. Check deliveries without an invoice.",
        "Seadistuse „Kuluarvestus“ järgi kannab kulu arve, mitte lähetus. Vaata üle lähetused, millel pole arvet."),
    "cmp.value.cause.rounding": ("Rounding, up to 0.05 on a document", "Ümardamine, dokumendil kuni 0,05"),
    "cmp.value.do.rounding": ("Nothing.", "Midagi pole vaja teha."),

    "cmp.confirm.name": ("Why can't this stock document be confirmed", "Miks seda laodokumenti ei saa kinnitada"),
    "cmp.confirm.question": ("Why can't I confirm delivery 176? What date can I use to confirm it?",
                             "Miks ma ei saa lähetust 176 kinnitada? Mis kuupäevaga saab seda kinnitada?"),
    "cmp.confirm.spec.document": ("delivery, receipt (goods receipt) or movement (stock movement)",
                                  "delivery (lähetus), receipt (laosissetulek) või movement (laoliikumine)"),
    "cmp.confirm.spec.number": ("Document number", "Dokumendi number"),
    "cmp.confirm.bad": ("Give document = delivery, receipt or movement, and one document number.",
                        "Anna document = delivery, receipt või movement ja ühe dokumendi number."),
    "cmp.confirm.title": ("{document}: why it cannot be confirmed", "{document}: miks ei saa kinnitada"),
    "cmp.confirm.cause": ("Reason", "Põhjus"),
    "cmp.confirm.where": ("Where", "Kus"),
    "cmp.confirm.missing": ("I did not find this document: {document}.", "Sellist dokumenti ei leitud: {document}."),
    "cmp.confirm.unreadable": ("I could not read this document: {document}.", "Seda dokumenti ei õnnestunud lugeda: {document}."),
    "cmp.confirm.confirmed": ("{document} is already confirmed.", "{document} on juba kinnitatud."),
    "cmp.confirm.stopped": ("{document}: Books does not confirm it now. Reason: {reason}.",
                            "{document}: Books praegu seda ei kinnita. Põhjus: {reason}."),
    "cmp.confirm.setting": ("{document}: Your settings do not allow this confirmation. Reason: {reason}.",
                            "{document}: seadistused ei luba seda praegu kinnitada. Põhjus: {reason}."),
    "cmp.confirm.more": ("The table has more reasons. Books shows one at a time, so correct them all.",
                         "Tabelis on veel põhjuseid. Books näitab neid ühekaupa, seega paranda kõik."),
    "cmp.confirm.unsure": ("{document}: I cannot tell why it cannot be confirmed. I could not check: {names}.",
                           "{document}: ma ei saa öelda, miks seda kinnitada ei saa. Kontrollimata jäi: {names}."),
    "cmp.confirm.nothing": ("{document}: I found no reason that stops the confirmation. I checked: {names}.",
                            "{document}: ma ei leidnud põhjust, mis kinnitamist takistab. Kontrollisin: {names}."),
    "cmp.confirm.checked_delivery": ("the customer, locations, serial and batch numbers, quantities, the date",
                                     "klient, laod, seeria- ja partiinumbrid, kogused, kuupäev"),
    "cmp.confirm.checked_receipt": ("the supplier, items, the purchase order, locations, serial and batch numbers, quantities, the date",
                                    "tarnija, artiklid, ostutellimus, laod, seeria- ja partiinumbrid, kogused, kuupäev"),
    "cmp.confirm.checked_movement": ("if the goods are sent, quantities, the date", "kas kaup on saadetud, kogused, kuupäev"),
    "cmp.confirm.earliest": ("The earliest date that works is {day}.", "Varaseim sobiv kuupäev on {day}."),
    "cmp.confirm.today": (
        "At confirmation Books puts today's date on this document. Your setting “Set Delivery and Stock Movement Date to Day of OK” is on.",
        "Kinnitamisel paneb Books sellele dokumendile tänase kuupäeva. Sees on seadistus „Lähetuse ja laoliikumise kuupäevaks kinnitamise kuupäev“."),
    "cmp.confirm.earlier": (
        "Your setting “Ignore UnOKed Records” is off. Then an earlier unconfirmed stock document can stop this one too. Ask me which stock documents are not confirmed.",
        "Seadistus „Ignoreeri kinnitamata kaarte“ on väljas. Siis võib kinnitamist takistada ka varasem kinnitamata laodokument. Küsi minult, millised laodokumendid on kinnitamata."),
    "cmp.confirm.rights": (
        "I cannot see user rights or what stops the ledger posting. If Books shows a message, copy its text here.",
        "Kasutajaõigusi ja kande koostamise takistusi ma ei näe. Kui Books näitab teadet, kopeeri selle tekst siia."),
    "cmp.confirm.check_settings": ("stock settings", "laoseadistused"),
    "cmp.confirm.check_contact": ("contact card", "kontaktikaart"),
    "cmp.confirm.check_items": ("item cards", "artiklikaardid"),
    "cmp.confirm.check_order": ("order", "tellimus"),
    "cmp.confirm.check_history": ("item history", "artikli ajalugu"),
    "cmp.confirm.check_location": ("location card", "laokaart"),
    "cmp.confirm.check_stock": ("quantity in stock", "laoseis"),
    "cmp.confirm.check_earlier": ("earlier unconfirmed stock documents", "varasemad kinnitamata laodokumendid"),
    "cmp.confirm.sales_order": ("Sales order {number}", "Müügitellimus {number}"),
    "cmp.confirm.purchase_order": ("Purchase order {number}", "Ostutellimus {number}"),
    "cmp.confirm.all_items": ("all items", "kõik artiklid"),
    "cmp.confirm.closed": ("The contact is closed", "Kontakt on suletud"),
    "cmp.confirm.closed_do": ("Check why the contact is closed. If it must be open, take the tick “Closed” off the contact card.",
                              "Uuri, miks kontakt on suletud. Kui see peab avatud olema, võta kontaktikaardilt maha märge „Suletud“."),
    "cmp.confirm.hold": ("The contact is on hold", "Kontakt on ootel"),
    "cmp.confirm.hold_receipt": ("The contact is on hold. Books says that it is closed", "Kontakt on ootel. Booksi teates on, et see on suletud"),
    "cmp.confirm.hold_do": ("Ask who put the contact on hold. Then take the tick “On Hold” off the contact card.",
                            "Uuri, kes pani kontakti ootele. Seejärel võta kontaktikaardilt maha märge „Ootel“."),
    "cmp.confirm.item": ("The item is closed", "Artikkel on suletud"),
    "cmp.confirm.item_do": ("Take the tick “Closed” off the item card. You can close the item again after the goods receipt.",
                            "Võta artiklikaardilt maha märge „Suletud“. Pärast laosissetulekut saad artikli uuesti sulgeda."),
    "cmp.confirm.order_date": ("The date {date} is before the date of the purchase order, {day}",
                               "Kuupäev {date} on varasem kui ostutellimuse kuupäev {day}"),
    "cmp.confirm.date_do": ("Set the date to {day} or later.", "Pane kuupäevaks {day} või hilisem."),
    "cmp.confirm.place": ("The row is in location {row}, the document in {head}", "Rea ladu on {row}, dokumendi ladu {head}"),
    "cmp.confirm.place_do": ("Use one location on one document. Make a separate document for the other location.",
                             "Kasuta ühel dokumendil ühte ladu. Teise lao jaoks tee eraldi dokument."),
    "cmp.confirm.serial": ("The serial or batch number is missing", "Seeria- või partiinumber puudub"),
    "cmp.confirm.serial_do": ("Enter the number on the row.", "Sisesta number reale."),
    "cmp.confirm.later": ("There is a later stock record: {document}, {day}", "On olemas hilisem laokanne: {document}, {day}"),
    "cmp.confirm.future": ("A stock record has a date in the future, probably by mistake: {document}, {day}",
                           "Ühe laokande kuupäev on tulevikus, tõenäoliselt ekslikult: {document}, {day}"),
    "cmp.confirm.future_do": ("Check the date of that document. It blocks confirmation until {day} for: {place}.",
                              "Kontrolli selle dokumendi kuupäeva. Kuni {day} takistab see kinnitamist: {place}."),
    "cmp.confirm.unsent": ("The goods are not marked as sent", "Kaup ei ole saadetuks märgitud"),
    "cmp.confirm.unsent_do": ("Tick “Sent” first. Then confirm the stock movement.", "Pane enne märge „Saadetud“. Seejärel kinnita laoliikumine."),
    "cmp.confirm.location": ("The location is missing. Your setting “Require Location” is on", "Ladu on puudu. Sees on seadistus „Nõua ladu“"),
    "cmp.confirm.location_do": ("Enter the location on the document.", "Sisesta dokumendile ladu."),
    "cmp.confirm.stock": (
        "Your setting “Over Delivery” does not allow taking out more than is in stock. In stock: {have}. On the document: {need}",
        "Seadistus „Miinusesse lähetamine“ ei luba laost välja võtta rohkem, kui seal on. Laos: {have}. Dokumendil: {need}"),
    "cmp.confirm.stock_do": ("Receive the goods first or lower the quantity.", "Võta enne kaup lattu või vähenda kogust."),
    "cmp.confirm.over_delivery": (
        "Your setting “Allow Delivered Qty greater than Ordered” is off. Left on the order: {have}. On the document: {need}",
        "Seadistus „Luba lähetada rohkem, kui oli tellitud“ on väljas. Tellimusel lähetamata: {have}. Dokumendil: {need}"),
    "cmp.confirm.over_receipt": (
        "Your setting “Over Receive” does not allow this. Left on the order: {have}. On the document: {need}",
        "Seadistus „Rohkem kui ostutellitud“ ei luba seda. Tellimusel saabumata: {have}. Dokumendil: {need}"),
    "cmp.confirm.over_do": ("Lower the quantity or correct the order.", "Vähenda kogust või paranda tellimust."),

    "cmp.change.name": ("Why can't this invoice be changed", "Miks seda arvet ei saa muuta"),
    "cmp.change.question": ("Why can't I change invoice 1023? Can I un-confirm it?",
                            "Miks ma ei saa arvet 1023 muuta? Kas kinnitust saab maha võtta?"),
    "cmp.change.spec.invoice": ("Invoice number", "Arve number"),
    "cmp.change.spec.side": ("sales (default) or purchases", "sales (vaikimisi) või purchases: müügi- või ostuarve"),
    "cmp.change.sales": ("Sales invoice", "Müügiarve"),
    "cmp.change.purchases": ("Purchase invoice", "Ostuarve"),
    "cmp.change.bad": ("Give one invoice number. For a purchase invoice, also give side = purchases.",
                       "Sisesta üks arve number. Ostuarve puhul anna ka side = purchases."),
    "cmp.change.title_sale": ("Can sales invoice {number} be changed?", "Kas müügiarvet {number} saab muuta?"),
    "cmp.change.title_purchase": ("Can purchase invoice {number} be changed?", "Kas ostuarvet {number} saab muuta?"),
    "cmp.change.finding": ("Finding", "Leid"),
    "cmp.change.document": ("Document", "Dokument"),
    "cmp.change.means": ("What it means", "Mida see tähendab"),
    "cmp.change.do": ("What to do", "Mida teha"),
    "cmp.change.missing_sale": ("I did not find sales invoice {number}. For a purchase invoice, give side = purchases.",
                                "Müügiarvet {number} ei leitud. Ostuarve puhul anna side = purchases."),
    "cmp.change.missing_purchase": ("I did not find purchase invoice {number}. For a sales invoice, leave side out.",
                                    "Ostuarvet {number} ei leitud. Müügiarve puhul jäta side ära."),
    "cmp.change.unread_sale": ("I could not read sales invoice {number}.", "Müügiarvet {number} ei õnnestunud lugeda."),
    "cmp.change.unread_purchase": ("I could not read purchase invoice {number}.", "Ostuarvet {number} ei õnnestunud lugeda."),
    "cmp.change.open": (
        "Invoice {number} is not confirmed: it can be changed. If Books refuses the change, your user group may lack the right. I cannot see its rights.",
        "Arve {number} ei ole kinnitatud: seda saab muuta. Kui Books muudatust ei luba, võib kasutajagrupil õigus puududa. Grupi õigusi ma ei näe."),
    "cmp.change.confirmed_sale": (
        "Invoice {number} is confirmed. If this connection can save, you can change only the contact person here (Books 8.5.56.1381 or newer).",
        "Arve {number} on kinnitatud. Kui selles ühenduses on salvestamine lubatud, saad siin muuta ainult kontaktisikut (Booksi versioon 8.5.56.1381 või uuem)."),
    "cmp.change.confirmed": ("Invoice {number} is confirmed. This connector and the web API cannot change it.",
                             "Arve {number} on kinnitatud. Selle ühenduse ega veebi-API kaudu seda muuta ei saa."),
    "cmp.change.free": (
        "In Books I found nothing else that stands in the way, but your user group needs the right to take the confirmation off. I did not check if accruals are already booked for this invoice.",
        "Booksis ma muid takistusi ei leidnud, kuid kinnituse mahavõtmiseks peab kasutajagrupil olema õigus. Ma ei kontrollinud, kas arve periodiseerimised on juba kantud."),
    "cmp.change.unsure": (
        "In Books I cannot tell if its confirmation can be taken off. I could not check: {names}. Check that in Books, or ask me again.",
        "Ma ei saa öelda, kas Booksis saab kinnitust maha võtta. Kontrollimata jäi: {names}. Vaata see Booksis üle või küsi minult uuesti."),
    "cmp.change.sure": ("In Books its confirmation cannot be taken off. Reason: {reasons}.",
                        "Booksis ei saa kinnitust maha võtta. Põhjus: {reasons}."),
    "cmp.change.probable": ("In Books its confirmation can probably not be taken off. Reason: {reasons}.",
                            "Tõenäoliselt ei saa Booksis kinnitust maha võtta. Põhjus: {reasons}."),
    "cmp.change.cancelled_note": ("Invoice {number} is cancelled. Books does not let anyone change a cancelled invoice. Make a copy and correct the copy.",
                                  "Arve {number} on tühistatud. Tühistatud arvet Books muuta ei luba. Tee arvest koopia ja paranda koopiat."),
    "cmp.change.still_open": (
        "In the Books window you can still change some fields of a confirmed invoice, for example: due date, customer name and address, delivery address, VAT number, contact, phone, e-mail, language, comment, interest code, bank, expected payment date, delivery terms. Not these: customer, other dates, payment terms, tags, currency, rows, price, account, VAT code.",
        "Booksi aknas saab kinnitatud arvel endiselt muuta näiteks neid välju: maksetähtaeg, kliendi nimi ja aadress, lähetusaadress, KMKR number, kontaktisik, telefon, e-post, keel, kommentaar, viivise kood, pank, oodatav laekumise kuupäev, lähetustingimused. Muuta ei saa: klient, muud kuupäevad, tasumistingimus, objektid, valuuta, read, hind, konto, käibemaksukood."),
    "cmp.change.rights": (
        "I cannot see the rights of your user group. The right to take a confirmation off is called “UnOK all records 2”. It is off by default.",
        "Kasutajagrupi õigusi ma ei näe. Kinnituse mahavõtmise õiguse nimi on „Kõikide kaartide kinnituste mahavõtmine 2“. Vaikimisi seda õigust ei ole."),
    "cmp.change.way_free": (
        "If the customer does not have the invoice yet: in Books choose Record > Invalidate, copy the invoice and correct the copy. If the customer has it: make a credit note and a new invoice. I can plan the credit note. You approve it before it is saved.",
        "Kui klient ei ole arvet veel saanud: vali Booksis Kaart > Tühista, tee arvest koopia ja paranda koopiat. Kui arve on kliendil käes: tee kreeditarve ja uus arve. Kreeditarve plaani saan mina koostada. Enne salvestamist kinnitad selle sina."),
    "cmp.change.way_credit": (
        "The way out is a credit note and a new invoice. I can plan the credit note. You approve it before it is saved.",
        "Lahendus on kreeditarve ja uus arve. Kreeditarve plaani saan mina koostada. Enne salvestamist kinnitad selle sina."),
    "cmp.change.way_stock": (
        "The way out is a credit note, then a goods return in Books, then a new invoice. I can plan the credit note. You approve it before it is saved.",
        "Lahendus on kreeditarve, seejärel Booksis kauba tagastus ja uus arve. Kreeditarve plaani saan mina koostada. Enne salvestamist kinnitad selle sina."),
    "cmp.change.way_credited": ("The invoice already has a credit note. Check what it covers before you make another one.",
                                "Arvel on juba kreeditarve. Enne uue tegemist vaata, mida see katab."),
    "cmp.change.way_credit_open": ("An unconfirmed credit note for this invoice exists already. Check it before you make another one.",
                                   "Sellel arvel on juba kinnitamata kreeditarve. Vaata see enne uue tegemist üle."),
    "cmp.change.way_is_credit": ("This is a credit note, so another credit note does not correct it. Correct it in Books.",
                                 "See on kreeditarve, seega teise kreeditarvega seda parandada ei saa. Paranda see Booksis."),
    "cmp.change.way_buy": ("The way out is a credit note for the purchase invoice, then the correct invoice.",
                           "Lahendus on ostuarve kreeditarve ja seejärel õige arve."),
    "cmp.change.way_buy_free": ("In Books choose Record > Invalidate, copy the invoice and correct the copy.",
                                "Vali Booksis Kaart > Tühista, tee arvest koopia ja paranda koopiat."),
    "cmp.change.unread": ("I could not check: {names}. Something there can still stand in the way.",
                          "Kontrollimata jäi: {names}. Seal võib olla veel takistusi."),
    "cmp.change.check_receipts": ("confirmed receipts and ledger transactions", "kinnitatud laekumised ja kanded"),
    "cmp.change.check_payments": ("payments and ledger transactions", "tasumised ja kanded"),
    "cmp.change.check_credits": ("credit notes", "kreeditarved"),
    "cmp.change.check_waiting": ("unconfirmed receipts", "kinnitamata laekumised"),
    "cmp.change.check_lock": ("locked period", "lukustatud periood"),
    "cmp.change.check_items": ("stock items", "laoartiklid"),
    "cmp.change.check_queue": ("e-invoice queue", "e-arvete järjekord"),
    "cmp.change.cancelled": ("Is cancelled", "On tühistatud"),
    "cmp.change.cancelled_means": ("Books does not let anyone change a cancelled invoice.", "Tühistatud arvet Books muuta ei luba."),
    "cmp.change.cancelled_do": ("Make a copy and correct the copy.", "Tee arvest koopia ja paranda koopiat."),
    "cmp.change.receipt": ("Is on a confirmed receipt", "On kinnitatud laekumisel"),
    "cmp.change.receipt_means": ("Books keeps the confirmation while the receipt is confirmed.",
                                 "Kuni laekumine on kinnitatud, arve kinnitust maha võtta ei saa."),
    "cmp.change.receipt_do": ("Take the confirmation off the receipt or cancel it first. Or make a credit note.",
                              "Võta enne kinnitus maha laekumiselt või tühista see. Või tee kreeditarve."),
    "cmp.change.payment": ("Is on an ordered or confirmed payment", "On tellitud või kinnitatud tasumisel"),
    "cmp.change.payment_means": ("Books keeps the confirmation while the payment is ordered or confirmed.",
                                 "Kuni tasumine on tellitud või kinnitatud, arve kinnitust maha võtta ei saa."),
    "cmp.change.payment_do": ("Correct or cancel the payment in Books first. Or enter a credit note.",
                              "Paranda või tühista enne tasumine Booksis. Või sisesta kreeditarve."),
    "cmp.change.credited": ("Has a confirmed credit note", "Arvel on kinnitatud kreeditarve"),
    "cmp.change.credited_means": ("Books keeps the confirmation while the credit note is in force.",
                                  "Kuni kreeditarve kehtib, arve kinnitust maha võtta ei saa."),
    "cmp.change.credited_do": ("Check what the credit note covers. Cancel it first only if it is wrong.",
                               "Vaata, mida kreeditarve katab. Tühista see enne ainult siis, kui see on vale."),
    "cmp.change.locked": ("The period is locked", "Periood on lukustatud"),
    "cmp.change.locked_means": ("Books is locked up to {day}. The transaction date of the invoice is {date}.",
                                "Books on lukustatud kuni {day}. Arve kande kuupäev on {date}."),
    "cmp.change.locked_do": ("Make a credit note in an open month.", "Tee kreeditarve avatud kuusse."),
    "cmp.change.ledger": ("Is on a ledger transaction", "On pearaamatu kandel"),
    "cmp.change.ledger_means": ("The transaction probably sets off the invoice. Then Books keeps the confirmation.",
                                "Tõenäoliselt tasaarveldab see kanne arve. Siis kinnitust maha võtta ei saa."),
    "cmp.change.ledger_do": ("Check that transaction and correct it first.", "Kontrolli seda kannet ja paranda enne see."),
    "cmp.change.stock": ("Changed the stock", "On muutnud laoseisu"),
    "cmp.change.stock_more": ("and possibly others", "ja võib-olla veel mõni"),
    "cmp.change.stock_means": ("Books probably does not allow the confirmation to be taken off after stock has moved.",
                               "Kui arve on laoseisu muutnud, ei luba Books tõenäoliselt kinnitust maha võtta."),
    "cmp.change.stock_do": ("Make a credit note, then a goods return.", "Tee kreeditarve ja seejärel kauba tagastus."),
    "cmp.change.sent": ("Was sent as an e-invoice", "On saadetud e-arvena"),
    "cmp.change.sent_means": ("Good to know: the customer already has the old invoice. A change in Books does not reach the customer.",
                              "Hea teada: vana arve on juba kliendil. Muudatus Booksis kliendini ei jõua."),
    "cmp.change.sent_do": ("Send a credit note and a new invoice.", "Saada kreeditarve ja uus arve."),
    "cmp.change.receipt_open": ("Is on an unconfirmed receipt", "On kinnitamata laekumisel"),
    "cmp.change.receipt_open_means": ("Good to know: this does not stop a change, but the row on the receipt stays as it is.",
                                      "Hea teada: see muutmist ei takista, kuid laekumise rida jääb samaks."),
    "cmp.change.receipt_open_do": ("Correct the row on the receipt too.", "Paranda ka laekumise rida."),
    "cmp.change.payment_open": ("Is on a draft payment", "On tasumise mustandil"),
    "cmp.change.payment_open_means": ("Good to know: this does not stop a change, but the row on the payment stays as it is.",
                                      "Hea teada: see muutmist ei takista, kuid tasumise rida jääb samaks."),
    "cmp.change.payment_open_do": ("Correct the row on the payment too.", "Paranda ka tasumise rida."),
    "cmp.change.credit_open": ("Has an unconfirmed credit note", "Arvel on kinnitamata kreeditarve"),
    "cmp.change.credit_open_means": ("Good to know: somebody already started a credit note.", "Hea teada: keegi on kreeditarvet juba alustanud."),
    "cmp.change.credit_open_do": ("Check it before you make another one.", "Vaata see enne uue tegemist üle."),
    "cmp.change.is_credit": ("Is a credit note", "On kreeditarve"),
    "cmp.change.is_credit_means": ("Good to know: it credits the invoice named here.", "Hea teada: see krediteerib siin nimetatud arvet."),
    "cmp.change.is_credit_do": ("Check that invoice too.", "Vaata üle ka see arve."),
    "cmp.change.made_from": ("Was made from another record", "On koostatud teisest kaardist"),
    "cmp.change.made_from_means": ("Good to know: this does not stop a change.", "Hea teada: see muutmist ei takista."),
    "cmp.change.made_from_do": ("If the mistake is there too, correct it there.", "Kui viga on ka seal, paranda see ka seal."),
    "cmp.change.from_order": ("order {number}", "tellimus {number}"),
    "cmp.change.from_quotation": ("quotation {number}", "pakkumine {number}"),
    "cmp.change.from_service": ("service order {number}", "teenindustellimus {number}"),
    "cmp.change.from_project": ("project {number}", "projekt {number}"),
    "cmp.change.from_contract": ("contract {number}", "leping {number}"),
    "cmp.late.title": ("Entries after filing and entries not made from a document",
                       "Kanded pärast deklaratsiooni esitamist ja kanded, mis ei ole koostatud dokumendist"),
    "cmp.late.question": ("What was entered after we filed the VAT return? Which entries were not made from a document?",
                          "Mis kanded lisati pärast käibedeklaratsiooni esitamist? Millised kanded ei ole koostatud dokumendist?"),
    "cmp.late.spec.month": ("Month (YYYY-MM)", "Kuu (AAAA-KK)"),
    "cmp.late.spec.filed": ("Filing day", "Deklaratsiooni esitamise kuupäev"),
    "cmp.late.spec.kind": ("Document kind for details", "Dokumendiliik üksikute kannete vaatamiseks"),
    "cmp.late.spec.year": ("Fiscal year alone for the auditor’s list",
                           "Audiitori nimekirja jaoks ainult arvestusaasta"),
    "cmp.late.bad_month": ("Give the month as YYYY-MM.", "Sisesta kuu kujul AAAA-KK."),
    "cmp.late.bad_year": ("Give only the four-digit fiscal year.", "Sisesta ainult neljakohaline arvestusaasta."),
    "cmp.late.bad_filed": ("Choose a filing day from {end} to today.",
                           "Vali esitamise kuupäev vahemikus {end} kuni tänaseni."),
    "cmp.late.bad_kind": ("Choose one document kind from {kinds}.", "Vali üks dokumendiliik loendist {kinds}."),
    "cmp.late.group": ("Group", "Rühm"),
    "cmp.late.kind": ("Kind", "Liik"),
    "cmp.late.count": ("Count", "Arv"),
    "cmp.late.debit_total": ("Debit total", "Deebet kokku"),
    "cmp.late.first": ("First entered", "Esimene sisestus"),
    "cmp.late.last": ("Last entered", "Viimane sisestus"),
    "cmp.late.number": ("Number", "Number"),
    "cmp.late.date": ("Date", "Kuupäev"),
    "cmp.late.entered": ("Entered", "Sisestatud"),
    "cmp.late.changed": ("Changed", "Muudetud"),
    "cmp.late.text": ("Text", "Tekst"),
    "cmp.late.debit": ("Debit", "Deebet"),
    "cmp.late.sales_invoice": ("Sales invoice", "Müügiarve"),
    "cmp.late.purchase_invoice": ("Purchase invoice", "Ostuarve"),
    "cmp.late.customer_receipt": ("Customer receipt", "Laekumine"),
    "cmp.late.supplier_payment": ("Supplier payment", "Tasumine"),
    "cmp.late.goods_receipt": ("Goods receipt", "Laosissetulek"),
    "cmp.late.delivery": ("Delivery", "Lähetus"),
    "cmp.late.expense_claim": ("Expense claim", "Kulutus"),
    "cmp.late.stock_write_off": ("Stock write-off", "Mahakandmine"),
    "cmp.late.customer_return": ("Goods returned by a customer", "Kliendi tagastatud kaup"),
    "cmp.late.supplier_return": ("Goods returned to a supplier", "Tarnijale tagastatud kaup"),
    "cmp.late.pos_balance": ("POS balance", "POS saldo"),
    "cmp.late.non_document": ("Entries not made from a document", "Kanded, mis ei ole koostatud dokumendist"),
    "cmp.late.other": ("Other document (code {code})", "Muu dokument (kood {code})"),
    "cmp.late.after": ("Entered after", "Hiljem sisestatud"),
    "cmp.late.later": ("Changed after", "Hiljem muudetud"),
    "cmp.late.month": ("{month} · Entered after {day}", "{month} · Sisestatud pärast {day}"),
    "cmp.late.after_note": ("{n} of the month’s {size} transactions were entered after {day}. Their total debit is {total}.",
        "Kuu {size} kandest {n} on sisestatud pärast {day}. Nende deebet kokku on {total}."),
    "cmp.late.most": ("Most of the money: {kind} ({total}).",
        "Suurem osa summast: {kind} ({total})."),
    "cmp.late.later_note": ("Entered by {day} but changed later: {n}. Total debit {total}.",
        "Hiljemalt {day} sisestatud, kuid hiljem muudetud kandeid on {n}. Deebet kokku on {total}."),
    "cmp.late.none": ("I see no entries made after {day} among the month’s transactions ({size}).",
                      "Kuu kannete ({size}) hulgas ei näe ma pärast {day} sisestatud kandeid."),
    "cmp.late.unread": ("I could not check {name}.", "Kontrollimata jäi {name}."),
    "cmp.late.no_kind": ("I see no later entries or changes for this kind ({kind}).",
                         "Selle liigi puhul ei näe ma hilisemaid kandeid ega muudatusi ({kind})."),
    "cmp.late.years": ("the fiscal year codes", "arvestusaastate koodid"),
    "cmp.late.no_year": ("I could not identify fiscal year {year}.", "Ma ei leidnud üheselt arvestusaastat {year}."),
    "cmp.late.transactions": ("I could not check the ledger transactions. The read limit is {most}.",
                              "Ma ei saanud finantskandeid kontrollida. Korraga saan lugeda kuni {most} kannet."),
    "cmp.late.open.one": ("I see {count} unconfirmed document dated in the month — {detail}. It enters the ledger on confirmation.",
                          "Kuu kuupäevaga on kinnitamata {count} dokument — {detail}. Kinnitamisel tekib kanne."),
    "cmp.late.open.few": ("I see {count} unconfirmed documents dated in the month — {detail}. They enter the ledger on confirmation.",
                          "Kuu kuupäevaga on kinnitamata {count} dokumenti — {detail}. Kinnitamisel tekivad kanded."),
    "cmp.late.open.many": ("I see {count} unconfirmed documents dated in the month — {detail}. They enter the ledger on confirmation.",
                           "Kuu kuupäevaga on kinnitamata {count} dokumenti — {detail}. Kinnitamisel tekivad kanded."),
    "cmp.late.none_open": ("I see no unconfirmed documents dated in the month.",
                           "Ma ei näe valitud kuu kuupäevaga kinnitamata dokumente."),
    "cmp.late.filing": ("I used {day} as the filing day. Estonia’s default is the 20th of the month after the VAT period. You can give another day.",
                        "Kasutasin esitamise päevana kuupäeva {day}. Eesti vaikimisi tähtpäev on maksustamisperioodile järgneva kuu 20. päev. Võid anda teise kuupäeva."),
    "cmp.late.limits": ("I use the dates Books stores. I cannot see entries deleted, moved out of the month or imported with old dates. Document changes that leave the transaction untouched do not show.",
                        "Lähtun Booksi salvestatud kuupäevadest. Kustutatud, teise kuusse tõstetud või vana kuupäevaga imporditud kanded ei kajastu. Dokumendi muudatust ei näe, kui kanne jäi samaks."),
    "cmp.late.entries.one": ("{count} entry, total debit {total}, {users}.",
                             "{count} kanne, deebet kokku {total}, {users}."),
    "cmp.late.entries.few": ("{count} entries, total debit {total}, {users}.",
                             "{count} kannet, deebet kokku {total}, {users}."),
    "cmp.late.entries.many": ("{count} entries, total debit {total}, {users}.",
                              "{count} kannet, deebet kokku {total}, {users}."),
    "cmp.late.users.one": ("{count} user", "{count} kasutaja"),
    "cmp.late.unsigned": ("(entries without a user — {n})", "(kasutajata kandeid {n})"),
    "cmp.late.users.few": ("{count} users", "{count} kasutajat"),
    "cmp.late.users.many": ("{count} users", "{count} kasutajat"),
    "cmp.late.marked.one": ("{count} entry is marked as made from a simulation.", "Simulatsioonist koostatuks on märgitud {count} kanne."),
    "cmp.late.marked.few": ("{count} entries are marked as made from a simulation.", "Simulatsioonist koostatuks on märgitud {count} kannet."),
    "cmp.late.marked.many": ("{count} entries are marked as made from a simulation.", "Simulatsioonist koostatuks on märgitud {count} kannet."),
    "cmp.late.automatic": ("This list can include entries Books made itself. I cannot always tell how an entry was made.",
                           "Siin võib olla ka Booksi enda koostatud kandeid. Kande koostamise viisi ei saa alati kindlaks teha."),

    "cmp.wait.IPVc": ("receipts", "laekumised"),
    "cmp.wait.OPVc": ("payments", "tasumised"),
    "cmp.wait.ARVc": ("open sales invoices", "tasumata müügiarved"),
    "cmp.wait.APVc": ("open purchase invoices", "tasumata ostuarved"),
    "cmp.wait.IVVc": ("sales invoices", "müügiarved"),
    "cmp.wait.VIVc": ("purchase invoices", "ostuarved"),
    "cmp.wait.CUVc": ("contacts", "kontaktid"),
    "cmp.wait.VEIVVc": ("supplier e-invoices", "tarnija e-arved"),
    "cmp.wait.unread": ("I could not read {source}.", "Lugemine ebaõnnestus ({source})."),
    "cmp.wait.cap": ("I could not check all {source}. The limit is 5,000 records.",
        "Kõiki andmeid ei saanud kontrollida ({source}). Piir on 5000 kirjet."),
    "cmp.wait.time": ("I ran out of time while checking {source}.", "Kontrolliks ei jätkunud aega ({source})."),
    "cmp.wait.no_sum": ("Select one currency before adding amounts.", "Summade liitmiseks vali üks valuuta."),
    "cmp.wait.read": ("Read on {day} {time}.", "Andmed seisuga {day} {time}."),
    "cmp.wait.customers": ("Customers", "Kliendid"),
    "cmp.wait.suppliers": ("Suppliers", "Tarnijad"),
    "cmp.pay.title": ("Invoices on unconfirmed receipts or payments", "Arved kinnitamata laekumistel või tasumistel"),
    "cmp.pay.question": ("Which unpaid invoices are on unconfirmed receipts, draft payments or ordered payments?",
        "Millised tasumata arved on kinnitamata laekumisel, tasumise mustandil või tellitud tasumisel?"),
    "cmp.pay.spec.side": ("Customers (default) or suppliers", "Kliendid (vaikimisi) või tarnijad"),
    "cmp.pay.spec.invoice": ("Our invoice number", "Meie arve number"),
    "cmp.pay.spec.customer": ("Customer code", "Kliendi kood"),
    "cmp.pay.spec.supplier": ("Supplier code", "Tarnija kood"),
    "cmp.pay.bad": ("Choose customers or suppliers. Give only the corresponding code and a positive invoice number if needed.",
        "Vali kliendid või tarnijad. Vajaduse korral lisa vastav kood ja positiivne arve number."),
    "cmp.pay.invoice": ("Invoice", "Arve"),
    "cmp.pay.supplier": ("Supplier", "Tarnija"),
    "cmp.pay.number": ("Supplier's number", "Tarnija arve number"),
    "cmp.pay.due": ("Due date", "Maksetähtaeg"),
    "cmp.pay.open": ("Open", "Tasumata"),
    "cmp.pay.on_pay": ("On payments", "Tasumistel"),
    "cmp.pay.currency": ("Currency", "Valuuta"),
    "cmp.pay.payments": ("Payments", "Tasumised"),
    "cmp.pay.note": ("Note", "Märkus"),
    "cmp.pay.customer": ("Customer", "Klient"),
    "cmp.pay.on_rec": ("On receipts", "Laekumistel"),
    "cmp.pay.receipts": ("Receipts", "Laekumised"),
    "cmp.pay.absent": ("Invoice {n} is on no unconfirmed receipt. Open: {amount}.",
        "Arvet {n} ei ole ühelgi kinnitamata laekumisel. Tasumata on {amount}."),
    "cmp.pay.absent_buy": ("Purchase invoice {n} is on no unconfirmed payment. Open: {amount}.",
        "Ostuarvet {n} ei ole ühelgi kinnitamata tasumisel. Tasumata on {amount}."),
    "cmp.pay.not_listed": ("I found invoice {n} on neither the selected documents nor the open list.",
        "Arvet {n} ei leidnud ma valitud dokumentidelt ega tasumata arvete seast."),
    "cmp.pay.more": (" and {n} more", " ja veel {n}"),
    "cmp.pay.conflict": ("Invoice {n} has different currencies. Check the amounts in Books.",
        "Arvel {n} on eri valuutad. Kontrolli summasid Booksis."),
    "cmp.pay.draft": ("draft", "mustand"),
    "cmp.pay.part": ("part", "osaliselt"),
    "cmp.pay.over": ("more than open, possible double entry", "rohkem kui tasumata, võimalik topeltsisestus"),
    "cmp.pay.odd": ("Invoice {n}: {on} entered, {due} open ({kind}).",
        "Arve {n}: sisestatud {on}, tasumata {due} ({kind})."),
    "cmp.pay.ordered": ("ordered, not done (part)", "tellitud, kinnitamata (osaliselt)"),
    "cmp.pay.hidden": ("ordered, not done (whole, off the open list)",
        "tellitud, kinnitamata (kogu summa, tasumata arvete loendist väljas)"),
    "cmp.pay.owed": ("Invoice {n} is on an ordered payment. Books shows {open} open. The supplier is owed {owed} until confirmation.",
        "Arve {n} on tellitud tasumisel. Books näitab tasumata summana {open}. Kuni kinnitamiseni on võlg tarnijale {owed}."),
    "cmp.pay.drafts": ("{n} of {total} open purchase invoices are on {docs}. Debt covered: {debt}.",
        "Tasumata ostuarveid on {total}, neist {n} on {docs}. Kaetud võlg on {debt}."),
    "cmp.pay.one_draft": ("Purchase invoice {n} is on {docs}. Debt covered: {debt}.",
        "Ostuarve {n} on {docs}. Kaetud võlg on {debt}."),
    "cmp.pay.sales": ("{n} of {total} open invoices are on {docs}. Debt covered: {debt}.",
        "Tasumata arveid on {total}, neist {n} on {docs}. Kaetud võlg on {debt}."),
    "cmp.pay.one_sale": ("Invoice {n} is on {docs}. Debt covered: {debt}. Books counts it as unpaid until confirmation.",
        "Arve {n} on {docs}. Kaetud võlg on {debt}. Kuni laekumise kinnitamiseni loeb Books arve tasumata arveks."),
    "cmp.pay.orders": ("Ordered payments that are not confirmed: {docs}. Purchase invoices on them: {n} ({amount}). Past due: {late}.",
        "Tellitud, kuid kinnitamata tasumisi on {docs}. Neil olevaid ostuarveid: {n} ({amount}), neist üle tähtaja {late}."),
    "cmp.pay.late": ("Past due: {n}.",
        "Neist üle tähtaja on {n}."),
    "cmp.pay.remind": ("Past due: {n}. Books keeps them on the overdue list until the receipts are confirmed. Check and confirm the receipts before sending reminders.",
        "Üle tähtaja on {n}. Kuni laekumiste kinnitamiseni näitab Books neid võlgnevuste loendis. Enne meeldetuletuste saatmist kontrolli ja kinnita laekumised."),
    "cmp.pay.none": ("I found no unconfirmed receipts with open invoices.",
        "Ma ei leidnud kinnitamata laekumistelt tasumata arveid."),
    "cmp.pay.no_pay": ("I found no unconfirmed payments with these invoices.",
        "Ma ei leidnud kinnitamata tasumistelt neid arveid."),
    "cmp.pay.stale": ("Nothing is open on these invoices (invoice – document): {rows}. Check before confirming: an invoice that is already paid would be overpaid.",
        "Nendel arvetel ei ole midagi tasuda (arve – dokument): {rows}. Kontrolli enne kinnitamist, sest juba tasutud arve saaks üle tasutud."),
    "cmp.pay.age": ("Days since the receipt date: {days}. Older than 30 days: {old}.",
        "Laekumise kuupäevast möödunud päevi: {days}. Üle 30 päeva vanuseid on {old}."),
    "cmp.pay.draft_age": ("Days since the date of the draft payments: {days}. Older than 30 days: {old}.",
        "Tasumise mustandi kuupäevast möödunud päevi: {days}. Üle 30 päeva vanuseid on {old}."),
    "cmp.pay.order_age": ("Days since the date of the ordered payments: {days}. Older than 30 days: {old}.",
        "Tellitud tasumise kuupäevast möödunud päevi: {days}. Üle 30 päeva vanuseid on {old}."),
    "cmp.pay.advance": ("Prepayment rows without an invoice, not counted: {n} ({amount}).",
        "Arveta ettemaksuridu on {n} ({amount}). Neid ma ei arvestanud."),
    "cmp.pay.account": ("Rows without an invoice, not counted: {n}.",
        "Arveta ridu on {n}. Neid ma ei arvestanud."),
    "cmp.ein.title": ("Received e-invoices awaiting purchase invoices",
        "Saabunud e-arved, millest pole veel ostuarvet tehtud"),
    "cmp.ein.question": ("Which received supplier e-invoices are waiting or arrived twice?",
        "Millised tarnija e-arved on töötlemata või saabunud topelt?"),
    "cmp.ein.spec.supplier": ("Supplier code or part of the name", "Tarnija kood või osa nimest"),
    "cmp.ein.spec.since": ("Invoice date from", "Arve kuupäev alates"),
    "cmp.ein.bad": ("Give a supplier code or name. Use YYYY-MM-DD for the invoice date.",
        "Sisesta tarnija kood või nimi. Arve kuupäeva vorming on AAAA-KK-PP."),
    "cmp.ein.date": ("Date", "Kuupäev"),
    "cmp.ein.supplier": ("Supplier", "Tarnija"),
    "cmp.ein.number": ("Supplier's number", "Tarnija arve number"),
    "cmp.ein.total": ("Total", "Summa"),
    "cmp.ein.currency": ("Currency", "Valuuta"),
    "cmp.ein.due": ("Due date", "Maksetähtaeg"),
    "cmp.ein.state": ("State", "Seis"),
    "cmp.ein.empty": ("This company has no supplier e-invoices in Books.",
        "Sellel ettevõttel pole Booksis tarnija e-arveid."),
    "cmp.ein.none": ("I found no waiting supplier e-invoices for this selection.",
        "Ma ei leidnud valitud tingimustel ootel e-arveid."),
    "cmp.ein.link": ("the link does not fit", "seos ei sobi"),
    "cmp.ein.waiting": ("waiting", "ootel"),
    "cmp.ein.twice": ("arrived twice", "saabunud kaks korda"),
    "cmp.ein.copies": ("copies: {n}", "koopiaid {n}"),
    "cmp.ein.credit": ("credit note", "kreeditarve"),
    "cmp.ein.summary": ("Waiting: {invoices} ({records}). Total: {amount}. Invoices received more than once: {repeated}.",
        "Ootel on {invoices} ({records}). Kokku {amount}. Korduvalt saabunud arveid on {repeated}."),
    "cmp.ein.credits": ("I deducted {amount} for {credits}.", "Arvestasin maha {credits} summas {amount}."),
    "cmp.ein.credit_count.one": ("{count} credit note", "{count} kreeditarve"),
    "cmp.ein.credit_count.few": ("{count} credit notes", "{count} kreeditarvet"),
    "cmp.ein.credit_count.many": ("{count} credit notes", "{count} kreeditarvet"),
    "cmp.ein.late": ("Past due: {n}. The oldest invoice is dated {day} (days since then: {days}).",
        "Üle tähtaja on {n}. Vanima arve kuupäev on {day} (möödunud päevi: {days})."),
    "cmp.ein.manual": ("Already entered by hand (purchase invoice numbers in brackets): {numbers}. Books leaves the e-invoice unmarked.",
        "Käsitsi sisestatud arved (ostuarvete numbrid sulgudes): {numbers}. Books ei märgi e-arvet sel juhul käsitletuks."),
    "cmp.ein.bad_links": ("Marked handled, but the link does not fit ({n}): {numbers}. Check in Books.",
        "Märgitud käsitletuks, kuid seos ei sobi ({n}): {numbers}. Kontrolli Booksis."),
    "cmp.ein.handled": ("Already handled ({n}): {numbers}.", "Juba käsitletud ({n}): {numbers}."),
    "cmp.ein.rejected": ("Books marked these as rejected ({n}): {numbers}.", "Booksis tagasi lükatud ({n}): {numbers}."),
    "cmp.ein.others": ("Same number at another supplier: {numbers}.", "Sama number teisel tarnijal: {numbers}."),
    "cmp.ein.unmatched": ("The number is already on a purchase invoice, but I could not match the supplier ({n}): {numbers}. Check in Books.",
        "Sama numbriga ostuarve on olemas, kuid tarnijat ei õnnestunud kokku viia ({n}): {numbers}. Kontrolli Booksis."),
    "cmp.ein.unchecked": ("I cannot check these invoice numbers: {numbers}.",
        "Neid arveid ei saa kontrollida: {numbers}."),
    "cmp.ein.blank": ("I skipped empty records without a supplier, number or total: {n}.",
        "Välja jäid tühjad kirjed, millel pole tarnijat, numbrit ega summat ({n})."),
    "cmp.pay.pay.one": ("{count} payment", "{count} tasumine"),
    "cmp.pay.pay.few": ("{count} payments", "{count} tasumist"),
    "cmp.pay.pay.many": ("{count} payments", "{count} tasumist"),
    "cmp.pay.rec.one": ("{count} receipt", "{count} laekumine"),
    "cmp.pay.rec.few": ("{count} receipts", "{count} laekumist"),
    "cmp.pay.rec.many": ("{count} receipts", "{count} laekumist"),
    "cmp.pay.receipts_doc.one": ("{count} unconfirmed receipt", "{count} kinnitamata laekumisel"),
    "cmp.pay.receipts_doc.few": ("{count} unconfirmed receipts", "{count} kinnitamata laekumisel"),
    "cmp.pay.receipts_doc.many": ("{count} unconfirmed receipts", "{count} kinnitamata laekumisel"),
    "cmp.pay.drafts_doc.one": ("{count} draft payment", "{count} tasumise mustandil"),
    "cmp.pay.drafts_doc.few": ("{count} draft payments", "{count} tasumise mustandil"),
    "cmp.pay.drafts_doc.many": ("{count} draft payments", "{count} tasumise mustandil"),
    "cmp.ein.invoices.one": ("{count} supplier invoice", "{count} tarnija arve"),
    "cmp.ein.invoices.few": ("{count} supplier invoices", "{count} tarnija arvet"),
    "cmp.ein.invoices.many": ("{count} supplier invoices", "{count} tarnija arvet"),
    "cmp.ein.records.one": ("{count} record", "{count} kirje"),
    "cmp.ein.records.few": ("{count} records", "{count} kirjet"),
    "cmp.ein.records.many": ("{count} records", "{count} kirjet"),
    "cmp.status.item_name": ("Item name", "Artikli nimetus"),
    "cmp.status.deliveries": ("Deliveries", "Lähetused"),
    "cmp.status.invoices": ("Invoices", "Arved"),
    "cmp.status.omitted": (
        "This table omits returned goods, prepayments, gross profit, productions, activities and approval steps. See the report in Books for these details.",
        "Tabelist jäävad välja tagastatud kaubad, ettemaksud, müügikate, tootmised, tegevused ja kinnitamise etapid. Neid näed Booksi aruandes."),
    "cmp.status.several": (
        "Deliveries and invoices are left out, because Books does not print all of them when several orders run together. Ask for one order to see them.",
        "Lähetused ja arved on välja jäetud, sest mitme tellimuse korraga küsimisel ei trüki Books neid kõiki. Küsi ühte tellimust, siis on need näha."),
    "cmp.order.title": ("Sales order status", "Müügitellimuse seis"),
    "cmp.order.question": ("Where is an order stuck? Which orders are late? What stage are open orders at?",
                           "Kus on tellimus kinni? Millised tellimused on hiljaks jäänud? Mis seisus on müügitellimused?"),
    "cmp.order.spec.order": ("One number for details, up to 100 numbers (484,486) or a span (484:560) for the table. Use alone",
                              "Üks number näitab tellimuse ridu. Kuni 100 numbrit (484,486) või vahemik (484:560) näitab tabelit. Kasuta eraldi"),
    "cmp.order.spec.from": ("First order date, including closed orders",
                             "Esimene tellimuse kuupäev, ka suletud tellimused"),
    "cmp.order.spec.to": ("Last order date (default today)",
                           "Tellimuse lõppkuupäev (vaikimisi täna)"),
    "cmp.order.spec.salesman": ("Salesperson code",
                                 "Müüja kood"),
    "cmp.list.dates": ("Use YYYY-MM-DD and put the earlier date first.",
                        "Kasuta vormingut AAAA-KK-PP ja sisesta varasem kuupäev esimesena."),
    "cmp.list.salesman": ("Give one salesperson code.",
                           "Sisesta ühe müüja kood."),
    "cmp.list.counter": ("Books' own counter shows nothing invoiced on orders {numbers}, but the invoices in the table name them. Go by the invoices.",
                          "Booksi enda loenduri järgi on tellimused {numbers} arveldamata, kuid tabelis olevad arved nimetavad neid. Lähtu arvetest."),
    "cmp.list.limit": ("More than 2,000 orders: deliveries, invoices and sums are not read. Give a period, a customer or a salesperson.",
                        "Üle 2000 tellimuse. Lähetusi, arveid ja summasid ei loeta. Määra periood, klient või müüja."),
    "cmp.list.missing": ("Orders {numbers} were not found.", "Tellimusi {numbers} ei leitud."),
    "cmp.list.billed": ("Invoiced without VAT",
                         "Arveldatud käibemaksuta"),
    "cmp.list.unpaid": ("Unpaid",
                         "Tasumata"),
    "cmp.list.currency": ("Amounts in the order currency",
                           "Summad tellimuse valuutas"),
    "cmp.list.count": ("Orders in the selection ({n}).",
                        "Valitud tellimusi kokku {n}."),
    "cmp.list.no_sum": ("Leave out sum: the notes already total the amounts for each currency.",
                        "Jäta sum ära: märkustes on summad valuutade kaupa juba kokku liidetud."),
    "cmp.list.drafts": ("Books already counts a draft invoice as invoiced. The amounts here do not.",
                        "Booksi loenduris on kinnitamata arve juba arveldatud, siinsetes summades seda ei ole."),
    "cmp.list.left_out.one": ("An invoiced or unpaid amount is empty for {count} order. The totals leave it out.",
                             "{count} tellimusel on arveldatud või tasumata summa tühi. Kokkuvõte seda ei sisalda."),
    "cmp.list.left_out.few": ("An invoiced or unpaid amount is empty for {count} orders. The totals leave those out.",
                             "{count} tellimusel on arveldatud või tasumata summa tühi. Kokkuvõte neid ei sisalda."),
    "cmp.list.left_out.many": ("An invoiced or unpaid amount is empty for {count} orders. The totals leave those out.",
                             "{count} tellimusel on arveldatud või tasumata summa tühi. Kokkuvõte neid ei sisalda."),
    "cmp.list.failed": ("Could not read {what} for orders {numbers}.",
                         "Tellimuste {numbers} andmeid ei saanud lugeda ({what})."),
    "cmp.list.collective": ("Each order shows the whole unpaid balance of collective invoices {numbers}. The total counts each invoice once.",
                             "Koondarvete {numbers} kogu tasumata summa on näha igal seotud tellimusel. Kokkuvõttes läheb iga arve arvesse üks kord."),
    "cmp.list.total": ("{currency} total. Orders without VAT {amount}, invoiced without VAT {billed}, unpaid including VAT {unpaid}.",
                        "Kokku ({currency}). Tellimused käibemaksuta {amount}, arveldatud käibemaksuta {billed}, tasumata koos käibemaksuga {unpaid}."),
    "cmp.order.spec.customer": ("Customer code for the overview", "Kliendi kood ülevaate jaoks"),
    "cmp.order.spec.late": ("Only late orders in the overview", "Ülevaates ainult hilinenud tellimused"),
    "cmp.order.combine": ("Use order numbers without other filters.",
                           "Sisesta tellimuste numbrid ilma muude valikuteta."),
    "cmp.order.number": ("Give up to 100 order numbers or a range like 484:560.",
                          "Sisesta kuni 100 tellimuse numbrit või vahemik, näiteks 484:560."),
    "cmp.order.code": ("Give one customer code.", "Sisesta ühe kliendi kood."),
    "cmp.order.boolean": ("Set late to yes or no.", "Vali late väärtuseks yes või no."),
    "cmp.order.no_sum": ("Quantities of different items cannot be added up here.",
                         "Eri artiklite koguseid ei saa siin kokku liita."),
    "cmp.order.missing": ("Order {n} was not found.", "Tellimust {n} ei leitud."),
    "cmp.order.narrow": ("Ask for one customer.", "Küsi ühe kliendi tellimusi."),
    "cmp.order.unread": ("Could not read {reg}.", "Registrit {reg} ei saanud lugeda."),
    "cmp.order.item": ("Item", "Artikkel"),
    "cmp.order.name": ("Name", "Nimetus"),
    "cmp.order.ordered": ("Ordered", "Tellitud"),
    "cmp.order.on": ("On deliveries", "Lähetustel"),
    "cmp.order.delivered": ("Delivered", "Lähetatud"),
    "cmp.order.invoiced": ("Invoiced", "Arveldatud"),
    "cmp.order.left": ("Left to deliver", "Lähetamata"),
    "cmp.order.order": ("Order", "Tellimus"),
    "cmp.order.customer": ("Customer", "Klient"),
    "cmp.order.date": ("Order date", "Tellimuse kuupäev"),
    "cmp.order.plan": ("Planned date", "Planeeritud lähetus"),
    "cmp.order.stage": ("Stage", "Seis"),
    "cmp.order.days": ("Late (days)", "Hilinenud (päevi)"),
    "cmp.order.closed": ("Closed", "Suletud"),
    "cmp.order.empty": ("No quantity", "Kogus puudub"),
    "cmp.order.none": ("No delivery", "Lähetus koostamata"),
    "cmp.order.pending": ("Delivery not confirmed", "Lähetus kinnitamata"),
    "cmp.order.partial": ("Partly delivered", "Osaliselt lähetatud"),
    "cmp.order.full": ("Nothing left to deliver", "Lähetada ei ole enam midagi"),
    "cmp.order.unbilled.one": ("Nothing left to deliver, not fully invoiced {count}",
                               "Lähetada ei ole enam midagi, kuid lõpuni arveldamata on {count} tellimus"),
    "cmp.order.unbilled.few": ("Nothing left to deliver, not fully invoiced {count}",
                               "Lähetada ei ole enam midagi, kuid lõpuni arveldamata on {count} tellimust"),
    "cmp.order.unbilled.many": ("Nothing left to deliver, not fully invoiced {count}",
                                "Lähetada ei ole enam midagi, kuid lõpuni arveldamata on {count} tellimust"),
    "cmp.order.done": ("Done", "Lõpetatud"),
    "cmp.order.unknown": ("Delivery stage unknown", "Lähetuse seis teadmata"),
    "cmp.order.zero": ("Nothing invoiced", "Arveldamata"),
    "cmp.order.zero_quantity": ("Invoiced quantity 0", "Arveldatud kogus 0"),
    "cmp.order.credit_possible": ("A credit note may have reduced the invoiced quantity.",
                                  "Kreeditarve võis arveldatud kogust vähendada."),
    "cmp.order.open_one": ("Open one order to see why.", "Põhjuse vaatamiseks ava üks tellimus."),
    "cmp.order.some": ("Partly invoiced", "Osaliselt arveldatud"),
    "cmp.order.all": ("Fully invoiced", "Täielikult arveldatud"),
    "cmp.order.start.closed": ("Order {n} is closed. Books makes no delivery from a closed order.",
                               "Tellimus {n} on suletud. Suletud tellimusest Books lähetust ei koosta."),
    "cmp.order.group": (
        "The contact card of the payer has the tick “Group Inv. Only”. Books makes no invoice from this order and gives no reason. Use the maintenance function “Group Invoicing”.",
        "Maksja kontaktikaardil on märge „Ainult koondarved“. Books sellest tellimusest arvet ei koosta ega ütle põhjust. Kasuta hooldusfunktsiooni „Koosta koondarved“."),
    "cmp.order.project": ("The order belongs to project {code}. Books makes no invoice from the order. Make the invoice from the project.",
                          "Tellimus kuulub projekti {code} alla. Books tellimusest arvet ei koosta. Koosta arve projektist."),
    "cmp.order.onhold": ("The customer or the payer is on hold. Books makes no invoice from this order and gives no reason.",
                       "Klient või maksja on ootel. Books sellest tellimusest arvet ei koosta ega ütle põhjust."),
    "cmp.order.still": ("You can still make an invoice from it.", "Arve saab sellest siiski koostada."),
    "cmp.order.start.empty": ("Order {n} has no row with a quantity above 0.",
                              "Tellimusel {n} ei ole ühtegi rida, mille kogus on suurem kui 0."),
    "cmp.order.start.none": ("No delivery is made for order {n}: {left} on {rows} wait.",
                             "Tellimusest {n} ei ole lähetust koostatud: ootel on kogus {left} ({rows})."),
    "cmp.order.waiting": ("Order {n}: {left} on {rows} wait.", "Tellimus {n}: ootel on kogus {left} ({rows})."),
    "cmp.order.start.partial": ("Delivered {done} of {q}; {left} on {rows} are left.",
                                "Lähetatud on {done} tellitud kogusest {q}; lähetamata on {left} ({rows})."),
    "cmp.order.back": ("Delivered {done} of {q} ({qty} came back with return {numbers}); {left} on {rows} are left.",
                       "Lähetatud on {done} tellitud kogusest {q} (tagastatud kaupade kaardiga {numbers} tuli tagasi {qty}); lähetamata on {left} ({rows})."),
    "cmp.order.returns": ("With returns {numbers}, {qty} came back. The delivered quantity is {done} of {q}. The remaining quantity on {rows} is {left}.",
                          "Tagastatud kaupade kaartidega {numbers} tuli tagasi {qty}. Lähetatud on {done} tellitud kogusest {q}. Lähetamata on {left} ({rows})."),
    "cmp.order.start.zero": ("Nothing is left to deliver and no invoice is made.",
                             "Lähetada ei ole enam midagi, arvet ei ole koostatud."),
    "cmp.order.start.some": ("Nothing is left to deliver; invoiced {inv} of {q}.",
                             "Lähetada ei ole enam midagi; arveldatud on {inv} tellitud kogusest {q}."),
    "cmp.order.start.all": ("Nothing is left to deliver or to invoice on order {n}.",
                            "Tellimusel {n} ei ole enam midagi lähetada ega arveldada."),
    "cmp.order.start.confirm": ("Nothing is left to deliver or to invoice. {invoices}",
                                "Lähetada ega arveldada ei ole enam midagi. {invoices}"),
    "cmp.order.hold": ("Unconfirmed delivery quantity on the order: {held}.",
                       "Kinnitamata lähetuste kogus tellimusel: {held}."),
    "cmp.order.step.none": ("Next step: make the delivery.", "Järgmine samm: koosta lähetus."),
    "cmp.order.step.pending": ("Next step: confirm the delivery.", "Järgmine samm: kinnita lähetus."),
    "cmp.order.step.partial": ("Next step: make a delivery for the rest.", "Järgmine samm: koosta lähetus ülejäänud kogusele."),
    "cmp.order.step.zero": ("Next step: make the invoice.", "Järgmine samm: koosta arve."),
    "cmp.order.step.some": ("Next step: invoice the rest.", "Järgmine samm: koosta arve ülejäänud kogusele."),
    "cmp.order.step.confirm": ("Next step: confirm the invoice.", "Järgmine samm: kinnita arve."),
    "cmp.order.check_returns": ("This list does not check returns. Open one order to see them.",
                                "Tagastusi see loetelu ei kontrolli. Nende nägemiseks ava üks tellimus."),
    "cmp.order.ahead.one": ("{qty} is invoiced and not delivered.", "Arveldatud, aga lähetamata on {qty}."),
    "cmp.order.ahead.few": ("{qty} are invoiced and not delivered.", "Arveldatud, aga lähetamata on {qty}."),
    "cmp.order.ahead.many": ("{qty} are invoiced and not delivered.", "Arveldatud, aga lähetamata on {qty}."),
    "cmp.order.link": ("Delivery {n} is linked to the order and carries no quantity for the waiting rows.",
                       "Lähetus {n} on tellimusega seotud, aga ootel ridade kogust sellel ei ole."),
    "cmp.order.links": ("Deliveries {n} are linked to the order and carry no quantity for the waiting rows.",
                        "Lähetused {n} on tellimusega seotud, aga ootel ridade kogust neil ei ole."),
    "cmp.order.advance": ("Prepayment invoice {n} is linked to the order; it is not counted as invoiced quantity.",
                          "Tellimusega on seotud ettemaksuarve {n}; arveldatud koguse hulka seda ei loeta."),
    "cmp.order.collective": ("Invoice {n} is a collective invoice: it also covers order {others}.",
                             "Arve {n} on koondarve: sellel on ka tellimus {others}."),
    "cmp.order.collective_many": ("Collective invoice {n} also covers orders {others}.",
                                  "Koondarvel {n} on ka tellimused {others}."),
    "cmp.order.credited": ("Invoice {n} (credit note {credit}): the order's invoiced quantity does not show the credit note.",
                           "Arve {n} (kreeditarve {credit}): tellimuse arveldatud kogus kreeditarvet ei näita."),
    "cmp.order.credit_link": ("Invoice {n} (credit note {credit}).", "Arve {n} (kreeditarve {credit})."),
    "cmp.order.absent": ("The order shows {qty} invoiced; no invoice that names this order was found.",
                         "Tellimusel on arveldatud {qty}, kuid selle tellimuse numbriga arvet ei leitud."),
    "cmp.order.planned_text": ("Planned delivery: {text}.", "Planeeritud lähetus: {text}."),
    "cmp.order.no_late": ("Books keeps planned dates as text here, so late orders cannot be listed.",
                          "Booksis on planeeritud lähetuse kuupäevad tekstina, seega ei saa hilinenud tellimusi kuvada."),
    "cmp.order.drift": ("The order's own figures do not agree with its documents; the stage above uses the order's figures. Check row {rows} and the Recalculate Orders function.",
                        "Tellimuse enda kogused ei lähe dokumentidega kokku; ülaltoodud seis põhineb tellimuse kogustel. Kontrolli ridu ({rows}) ja hooldust „Arvuta tellimused ümber“."),
    "cmp.order.delivery": ("Delivery", "Lähetus"),
    "cmp.order.invoice": ("Invoice", "Arve"),
    "cmp.order.cash": ("Cash note", "Sularahaarve"),
    "cmp.order.prepay": ("Prepayment invoice", "Ettemaksuarve"),
    "cmp.order.credit": ("Credit note", "Kreeditarve"),
    "cmp.order.interest": ("Interest invoice", "Intressiarve"),
    "cmp.order.other": ("Document", "Dokument"),
    "cmp.order.return": ("Return", "Tagastatud kaubad"),
    "cmp.order.ok": ("confirmed", "kinnitatud"),
    "cmp.order.draft": ("not confirmed", "kinnitamata"),
    "cmp.order.document": ("{kind} {number}, {state}", "{kind} {number}, {state}"),
    "cmp.order.rows.one": (
        "{count} row",
        "{count} rida"),
    "cmp.order.rows.few": (
        "{count} rows",
        "{count} rida"),
    "cmp.order.rows.many": (
        "{count} rows",
        "{count} rida"),
    "cmp.order.hold.one": (
        "Delivery {numbers} is made and not confirmed. It holds {held}.",
        "Lähetus {numbers} on koostatud, aga kinnitamata. See hoiab kinni kogust {held}."),
    "cmp.order.hold.few": (
        "Deliveries {numbers} are made and not confirmed. They hold {held}.",
        "Lähetused {numbers} on koostatud, aga kinnitamata. Need hoiavad kinni kogust {held}."),
    "cmp.order.hold.many": (
        "Deliveries {numbers} are made and not confirmed. They hold {held}.",
        "Lähetused {numbers} on koostatud, aga kinnitamata. Need hoiavad kinni kogust {held}."),
    "cmp.order.draft.one": (
        "Invoice {numbers} is not confirmed.",
        "Arve {numbers} on kinnitamata."),
    "cmp.order.draft.few": (
        "Invoices {numbers} are not confirmed.",
        "Arved {numbers} on kinnitamata."),
    "cmp.order.draft.many": (
        "Invoices {numbers} are not confirmed.",
        "Arved {numbers} on kinnitamata."),
    "cmp.order.over.one": (
        "{count} row shows more delivered or invoiced than ordered.",
        "{count} real on lähetatud või arveldatud rohkem kui tellitud."),
    "cmp.order.over.few": (
        "{count} rows show more delivered or invoiced than ordered.",
        "{count} real on lähetatud või arveldatud rohkem kui tellitud."),
    "cmp.order.over.many": (
        "{count} rows show more delivered or invoiced than ordered.",
        "{count} real on lähetatud või arveldatud rohkem kui tellitud."),
    "cmp.order.late.one": (
        "The planned delivery date {day} has passed ({count} day).",
        "Planeeritud lähetuse kuupäev {day} on möödas ({count} päev)."),
    "cmp.order.late.few": (
        "The planned delivery date {day} has passed ({count} days).",
        "Planeeritud lähetuse kuupäev {day} on möödas ({count} päeva)."),
    "cmp.order.late.many": (
        "The planned delivery date {day} has passed ({count} days).",
        "Planeeritud lähetuse kuupäev {day} on möödas ({count} päeva)."),
    "cmp.order.excluded.one": (
        "{count} other document carries this order number but is invalid or does not match the order. It is not counted.",
        "Sama tellimuse numbriga on veel {count} dokument, mis on tühistatud või ei vasta tellimusele. Seda ei arvestatud."),
    "cmp.order.excluded.few": (
        "{count} other documents carry this order number but are invalid or do not match the order. They are not counted.",
        "Sama tellimuse numbriga on veel {count} dokumenti, mis on tühistatud või ei vasta tellimusele. Neid ei arvestatud."),
    "cmp.order.excluded.many": (
        "{count} other documents carry this order number but are invalid or do not match the order. They are not counted.",
        "Sama tellimuse numbriga on veel {count} dokumenti, mis on tühistatud või ei vasta tellimusele. Neid ei arvestatud."),
    "cmp.order.more.one": (
        "and {count} more",
        "ja veel {count}"),
    "cmp.order.more.few": (
        "and {count} more",
        "ja veel {count}"),
    "cmp.order.more.many": (
        "and {count} more",
        "ja veel {count}"),
    "cmp.order.open.one": (
        "{count} order Books marks as open.",
        "Booksis on avatuks märgitud {count} tellimus."),
    "cmp.order.open.few": (
        "{count} orders Books marks as open.",
        "Booksis on avatuks märgitud {count} tellimust."),
    "cmp.order.open.many": (
        "{count} orders Books marks as open.",
        "Booksis on avatuks märgitud {count} tellimust."),
    "cmp.order.past.one": (
        "{count} is past its planned date",
        "planeeritud lähetuse kuupäev on möödas {count} tellimusel"),
    "cmp.order.past.few": (
        "{count} are past their planned date",
        "planeeritud lähetuse kuupäev on möödas {count} tellimusel"),
    "cmp.order.past.many": (
        "{count} are past their planned date",
        "planeeritud lähetuse kuupäev on möödas {count} tellimusel"),
    "cmp.order.undated.one": (
        "{count} has no planned date",
        "{count} tellimusel kuupäeva ei ole"),
    "cmp.order.undated.few": (
        "{count} have no planned date",
        "{count} tellimusel kuupäeva ei ole"),
    "cmp.order.undated.many": (
        "{count} have no planned date",
        "{count} tellimusel kuupäeva ei ole"),
    "cmp.order.old.one": (
        "{count} without a planned date is older than 30 days.",
        "Kuupäevata tellimustest on {count} vanem kui 30 päeva."),
    "cmp.order.old.few": (
        "{count} without a planned date are older than 30 days.",
        "Kuupäevata tellimustest on {count} vanem kui 30 päeva."),
    "cmp.order.old.many": (
        "{count} without a planned date are older than 30 days.",
        "Kuupäevata tellimustest on {count} vanem kui 30 päeva."),
    "cmp.order.text.one": (
        "{count} planned as text.",
        "Planeeritud lähetus on tekstina {count} tellimusel."),
    "cmp.order.text.few": (
        "{count} planned as text.",
        "Planeeritud lähetus on tekstina {count} tellimusel."),
    "cmp.order.text.many": (
        "{count} planned as text.",
        "Planeeritud lähetus on tekstina {count} tellimusel."),
    "cmp.settings.name": (
        "What do our stock settings do",
        "Mida meie laoseadistused teevad"),
    "cmp.settings.question": (
        "What do our stock settings do? Which cost model do we use? Can our stock go below zero?",
        "Mida meie laoseadistused teevad? Milline kulumudel meil on? Kas meie ladu võib miinusesse minna?"),
    "cmp.settings.title": (
        "Stock settings",
        "Laoseadistused"),
    "cmp.settings.spec.setting": (
        "A word from the name of one setting (optional)",
        "Sõna ühe seadistuse nimest (valikuline)"),
    "cmp.settings.bad": (
        "Give one word or a part of the name of the setting, at least 2 characters.",
        "Anna üks sõna või osa seadistuse nimest, vähemalt 2 tähemärki."),
    "cmp.settings.setting": (
        "Setting",
        "Seadistus"),
    "cmp.settings.now": (
        "Now",
        "Praegu"),
    "cmp.settings.means": (
        "What it means",
        "Mida see tähendab"),
    "cmp.settings.on": (
        "On",
        "Sees"),
    "cmp.settings.off": (
        "Off",
        "Väljas"),
    "cmp.settings.when_on": (
        "Off now. When it is on: {meaning}",
        "Praegu väljas. Kui see on sees: {meaning}"),
    "cmp.settings.empty": (
        "Not set",
        "Määramata"),
    "cmp.settings.unknown": (
        "I do not know this value. See the setting in Excellent Books.",
        "Seda väärtust ma ei tunne. Vaata seadistust Excellent Booksis."),
    "cmp.settings.below_zero": (
        "Your cost model is {model}, and stock can go below zero. When stock is below zero, the cost of the goods is wrong. The setting “{setting}” should be “{value}”.",
        "Kasutusel on kulumudel {model} ja laoseis võib minna miinusesse. Kui laoseis on miinuses, on kauba kulu vale. Seadistus „{setting}“ peaks olema „{value}“."),
    "cmp.settings.no_order": (
        "Your cost model is {model}, but Books does not check the order of the dates. A document with an older date can make the cost of the goods wrong. See “{setting}”.",
        "Kasutusel on kulumudel {model}, aga Books ei kontrolli kuupäevade järjekorda. Vanema kuupäevaga dokument võib kauba kulu valeks muuta. Vaata seadistust „{setting}“."),
    "cmp.settings.queue": (
        "“{queue}” and “{setting}” do not fit together. The cost queue and the order of the dates should both be per location, or both for all locations.",
        "„{queue}“ ja „{setting}“ ei sobi kokku. Kulujärjekord ja kuupäevade järjekord peaksid mõlemad olema lao kohta või mõlemad üle ladude."),
    "cmp.settings.future": (
        "One document with a wrong date in the future blocks an item until that day. The setting “{setting}” prevents this, and it is off. You find it under “{card}”.",
        "Üks vale tuleviku kuupäevaga dokument blokeerib artikli kuni selle päevani. Seda hoiab ära seadistus „{setting}“, mis on praegu väljas. Selle leiad kohast „{card}“."),
    "cmp.settings.consultant": (
        "Do not change the cost model or the cost queue yourself when stock is in use. Ask your Excellent consultant first.",
        "Ära muuda kulumudelit ega kulujärjekorda ise, kui ladu on kasutusel. Küsi enne oma Excellenti konsultandilt."),
    "cmp.settings.fits": (
        "I found no settings that work against each other.",
        "Omavahel vastuolus seadistusi ma ei leidnud."),
    "cmp.settings.more": (
        "These are the {n} most important settings. Ask about another one by a word from its name.",
        "Need on {n} kõige olulisemat seadistust. Teise kohta küsi selle nime mõne sõnaga."),
    "cmp.settings.none": (
        "I cannot explain a setting with “{word}” in its name. Look for it in Excellent Books under “{stock}” and “{cost}”.",
        "Ma ei oska selgitada seadistust, mille nimes on „{word}“. Otsi seda Excellent Booksist kohtadest „{stock}“ ja „{cost}“."),
    "cmp.settings.unread": (
        "I could not read these settings: {names}. The answer does not include them.",
        "Neid seadistusi ei õnnestunud lugeda: {names}. Vastuses neid ei ole."),
    "cmp.settings.own_model": (
        "An item or an item group can have its own cost model.",
        "Artiklil või artikliklassil võib olla oma kulumudel."),
    "cmp.settings.MainStockBlock": (
        "Stock Settings",
        "Laoseadistused"),
    "cmp.settings.CostAccBlock": (
        "Cost Accounting",
        "Kuluarvestus"),
    "cmp.settings.DBLockBlock": (
        "Locking",
        "Kuu lukustamine"),
    "cmp.settings.m.Chronology.0": (
        "Books does not check the order of the dates.",
        "Books kuupäevade järjekorda ei kontrolli."),
    "cmp.settings.m.Chronology.1": (
        "Books confirms a stock document only if no later one is confirmed in the same location.",
        "Books kinnitab laodokumendi ainult siis, kui samas laos pole kinnitatud ühtegi hilisema kuupäevaga laodokumenti."),
    "cmp.settings.m.Chronology.2": (
        "Books confirms a stock document only if no later one is confirmed in any location.",
        "Books kinnitab laodokumendi ainult siis, kui üheski laos pole kinnitatud ühtegi hilisema kuupäevaga laodokumenti."),
    "cmp.settings.m.ChronologyPerItem": (
        "The order of the dates is checked for each item on its own. A later document for another item does not stop you.",
        "Kuupäevade järjekorda kontrollitakse iga artikli kohta eraldi. Teise artikli hilisem dokument kinnitamist ei takista."),
    "cmp.settings.m.ChronologyOkOnly": (
        "Older documents that nobody has confirmed do not stop a newer one.",
        "Vanemad kinnitamata dokumendid ei takista uuema kinnitamist."),
    "cmp.settings.m.dontAllowOvership.0": (
        "Stock can go below zero. A delivery from an order suggests only what is in stock.",
        "Laoseis võib minna miinusesse. Tellimusest tehtud lähetus pakub ainult seda kogust, mis on laos."),
    "cmp.settings.m.dontAllowOvership.1": (
        "Books refuses to deliver more than is in stock.",
        "Books ei luba lähetada rohkem, kui on laos."),
    "cmp.settings.m.dontAllowOvership.2": (
        "Stock can go below zero. A delivery from an order suggests the whole ordered quantity.",
        "Laoseis võib minna miinusesse. Tellimusest tehtud lähetus pakub kogu tellitud kogust."),
    "cmp.settings.m.AllowInvBeforeShip": (
        "An order can be invoiced before the goods are delivered.",
        "Tellimusest saab teha arve enne, kui kaup on lähetatud."),
    "cmp.settings.m.DelivPlainItems": (
        "Plain and service items count as delivered when the order is saved. They are not on deliveries.",
        "Tavalised ja teenusartiklid loetakse lähetatuks kohe, kui tellimus salvestatakse. Lähetustel neid ei ole."),
    "cmp.settings.m.requireLocation": (
        "Every stock document needs a location.",
        "Igal laodokumendil peab olema ladu."),
    "cmp.settings.m.MainStock": (
        "The location that Books uses when a document names none.",
        "Ladu, mida Books kasutab, kui dokumendil ladu ei ole."),
    "cmp.settings.m.PrimaryCostModel.0": (
        "Books makes no cost entries when goods leave stock.",
        "Books ei tee kauba väljaminekul kulukandeid."),
    "cmp.settings.m.PrimaryCostModel.1": (
        "Goods leave stock at the cost price on the item card.",
        "Kaup läheb laost välja artiklikaardi ostuhinnaga."),
    "cmp.settings.m.PrimaryCostModel.2": (
        "Goods leave stock at a percentage of the base price.",
        "Kaup läheb laost välja protsendina baashinnast."),
    "cmp.settings.m.PrimaryCostModel.3": (
        "Goods leave stock at the average price of the receipts.",
        "Kaup läheb laost välja laosissetulekute keskmise hinnaga."),
    "cmp.settings.m.PrimaryCostModel.4": (
        "Goods leave stock at the prices of the receipts, in a queue: FIFO takes the oldest first, LIFO the newest.",
        "Kaup läheb laost välja laosissetulekute hindadega järjekorras: FIFO võtab enne vanima, LIFO uusima."),
    "cmp.settings.m.NoSerOnPU": (
        "Goods can be received without the serial or batch number. A delivery still needs it.",
        "Kaupa saab lattu võtta ilma seeria- või partiinumbrita. Lähetusel on number ikka vaja."),
    "cmp.settings.m.SetDelDateToCurrent": (
        "A delivery or stock movement gets the date of the day when it is confirmed. A goods receipt keeps its own date.",
        "Lähetus või laoliikumine saab kinnitamise päeva kuupäeva. Laosissetuleku kuupäev jääb samaks."),
    "cmp.settings.m.BKSHUpdOnPU": (
        "When you confirm a goods receipt, Books recalculates the quantities on all unconfirmed deliveries.",
        "Laosissetuleku kinnitamisel arvutab Books kõigi kinnitamata lähetuste kogused uuesti."),
    "cmp.settings.m.DelOrdQty": (
        "A delivery may have more than the customer ordered.",
        "Lähetusel võib olla rohkem, kui klient tellis."),
    "cmp.settings.m.dontAllowOverreceive.0": (
        "A goods receipt may have more than is left on the purchase order.",
        "Laosissetulekul võib olla rohkem, kui ostutellimusel on veel saada."),
    "cmp.settings.m.dontAllowOverreceive.1": (
        "Books refuses a goods receipt with more than is left on the purchase order.",
        "Books ei luba laosissetulekut, millel on rohkem, kui ostutellimusel on veel saada."),
    "cmp.settings.m.NoNLCostOnShip.0": (
        "The delivery posts the cost of the goods to the ledger, not the invoice.",
        "Kauba kulu läheb pearaamatusse lähetuselt, mitte arvelt."),
    "cmp.settings.m.NoNLCostOnShip.1": (
        "The invoice posts the cost of the goods to the ledger. The delivery posts nothing.",
        "Kauba kulu läheb pearaamatusse arvelt. Lähetus kannet ei tee."),
    "cmp.settings.m.NoNLCostOnShip.2": (
        "The invoice posts the cost of the goods. Until then, the delivery keeps it on an accrual account.",
        "Kauba kulu läheb kuluks arvelt. Seni hoiab lähetus seda vahekontol."),
    "cmp.settings.m.QueuedCostModel": (
        "Which goods leave the cost queue first: the oldest (FIFO) or the newest (LIFO).",
        "Milline kaup läheb kulujärjekorrast enne välja: vanim (FIFO) või uusim (LIFO)."),
    "cmp.settings.m.FIFOPerLocation": (
        "Each location has its own cost queue. Do not change this after stock is in use.",
        "Igal laol on oma kulujärjekord. Ära muuda seda, kui ladu on juba kasutusel."),
    "cmp.settings.m.WAPerLocation": (
        "The average cost is kept for each location.",
        "Keskmist ostuhinda peetakse iga lao kohta eraldi."),
    "cmp.settings.m.FIFOPerSerialNr": (
        "An item with a serial or batch number leaves stock at the price paid for that number.",
        "Seeria- või partiinumbriga artikkel läheb laost välja selle numbri enda ostuhinnaga."),
    "cmp.settings.m.ItemGroupCostModel": (
        "An item group can have its own cost model.",
        "Artikliklassil võib olla oma kulumudel."),
    "cmp.settings.m.ItemGroupAccounts": (
        "Stock and cost accounts come from the item group.",
        "Lao- ja kulukontod võetakse artikliklassilt."),
    "cmp.settings.m.RetCostPriceFromSH": (
        "Goods that a customer returns come back at the cost they left with.",
        "Kliendi tagastatud kaup tuleb lattu tagasi sama ostuhinnaga, millega see välja läks."),
    "cmp.settings.m.RetFIFOQue": (
        "Where returned goods stand in the cost queue: as a new entry or in their old place.",
        "Kuhu tagastatud kaup kulujärjekorras läheb: uue kirjena lõppu või oma vanale kohale."),
    "cmp.settings.m.UpdateInv": (
        "Which cost price an invoice from an order gets for its gross profit. It does not change the ledger.",
        "Millise ostuhinna saab tellimusest tehtud arve müügikatte jaoks. Pearaamatut see ei muuda."),
    "cmp.settings.m.CostAccForNonStocked": (
        "Books makes cost entries also for plain and service items.",
        "Books teeb kulukanded ka tavalistele ja teenusartiklitele."),
    "cmp.settings.m.CompCostAccounts": (
        "An invoice also posts the cost of the parts of a structured item.",
        "Arve kannab kuluks ka struktuurartikli osade ostuhinna."),
    "cmp.settings.m.CorespondingAccounts": (
        "The ledger transaction has separate rows for each item, not one total.",
        "Finantskandel on iga artikli kohta eraldi read, mitte üks kogusumma."),
    "cmp.settings.m.ObjOnStock": (
        "The object is also put on the stock account row.",
        "Objekt läheb ka laokonto reale."),
    "cmp.settings.m.UpdWeightAvFromRet": (
        "Returns from customers change the average cost.",
        "Klientide tagastused muudavad keskmist ostuhinda."),
    "cmp.settings.m.UpdWeightAvFromRetPU": (
        "Returns to suppliers change the average cost.",
        "Tagastused tarnijale muudavad keskmist ostuhinda."),
    "cmp.settings.m.BookInPriceVariance": (
        "The difference between the price on the receipt and on the item card goes to the ledger. It works only with the model “Cost Price”.",
        "Laosissetuleku hinna ja artiklikaardi ostuhinna vahe läheb pearaamatusse. See töötab ainult mudeliga „Ostuhind“."),
    "cmp.settings.m.CostPerc": (
        "The percentage for the cost model “% of Base Price”.",
        "Protsent kulumudeli „% baashinnast“ jaoks."),
    "cmp.settings.m.WABase2": (
        "The average cost is also kept in the second base currency.",
        "Keskmist ostuhinda peetakse ka teises baasvaluutas."),
    "cmp.settings.m.AllowInvBeforePU": (
        "You can make a purchase invoice from a purchase order before the goods arrive.",
        "Ostutellimusest saab teha ostuarve enne, kui kaup kohale jõuab."),
    "cmp.settings.m.RecevPlainItems": (
        "How plain and service items on a purchase order are received: with a goods receipt, automatically, or typed on the order.",
        "Kuidas ostutellimuse tavalised ja teenusartiklid vastu võetakse: laosissetulekuga, automaatselt või kogus tellimusele sisestades."),
    "cmp.settings.m.UpdateAvailable": (
        "When a delivery takes goods out of the free quantity: when it is confirmed, or already when it is made. The stock itself changes only at confirmation.",
        "Millal lähetus vaba kogust vähendab: kinnitamisel või juba tegemisel. Laoseis ise muutub alles kinnitamisel."),
    "cmp.settings.m.DelivSetBatch": (
        "Books fills in the batch numbers on a new delivery. Serial numbers are always typed.",
        "Books paneb uuele lähetusele partiinumbrid ise. Seerianumbrid tuleb alati sisestada."),
    "cmp.settings.m.SortBatchOnBestBefore": (
        "The batch that expires first is used first when Books fills in batch numbers.",
        "Kui Books paneb partiinumbrid ise, võtab ta enne selle partii, mis aegub esimesena."),
    "cmp.settings.m.ExtraCostsCalculation": (
        "How freight and other extra costs of a receipt are shared between its rows: by value or by weight.",
        "Kuidas transport ja muud lisakulud laosissetuleku ridade vahel jagatakse: väärtuse või kaalu järgi."),
    "cmp.settings.m.BKUnderShipWarn": (
        "Books shows a message when a delivery has less than was ordered. It does not stop you.",
        "Books näitab teadet, kui lähetusel on vähem, kui telliti. Tööd see ei takista."),
    "cmp.settings.m.BKSerialAlert": (
        "Books shows a message when you type a serial number for an item that needs none.",
        "Books näitab teadet, kui sisestad seerianumbri artiklile, mis seda ei vaja."),
    "cmp.settings.m.NoSerOnNoneItems": (
        "Books refuses a serial number on an item without serial number tracking.",
        "Books ei luba seerianumbrit artiklile, mille seerianumbreid ei jälgita."),
    "cmp.settings.m.NoBBOnNoneItems": (
        "Books refuses a best-before date on an item without serial number tracking.",
        "Books ei luba parim enne kuupäeva artiklile, mille seerianumbreid ei jälgita."),
    "cmp.settings.m.ForceReason": (
        "Returns and write-offs need a reason.",
        "Tagastustele ja mahakandmistele tuleb märkida põhjus."),
    "cmp.settings.m.PONoOnPURowsOnly": (
        "A receipt from a purchase order has the order number on its rows, not at the top.",
        "Ostutellimusest tehtud laosissetulekul on tellimuse number ridadel, mitte päises."),
    "cmp.settings.m.UnitConvCalc": (
        "How reports calculate the quantity in the second unit: multiply or divide by the coefficient.",
        "Kuidas aruanded arvutavad koguse teises ühikus: koefitsiendiga korrutades või jagades."),
    "cmp.settings.m.DefServiceLoc": (
        "The location for goods that come in for repair.",
        "Ladu, kuhu tuleb remonti toodud kaup."),
    "cmp.settings.m.updateSVGM": (
        "Books keeps the serial numbers of sold goods for warranty checks.",
        "Books hoiab müüdud kauba seerianumbrid alles garantii kontrollimiseks."),
    "cmp.settings.m.MoreRowsOnStockTake": (
        "A stocktaking can have up to 10,000 rows.",
        "Inventuuril võib olla kuni 10 000 rida."),
    "cmp.settings.m.NoWarnOnBarcodeScan": (
        "Books shows no warnings while you scan barcodes.",
        "Books ei näita vöötkoodide skannimisel hoiatusi."),
    "cmp.settings.m.NoShowSerNrOnATile": (
        "The serial number column is not on the first tab of a delivery.",
        "Seerianumbri veerg ei ole lähetuse esimesel vahelehel."),
    "cmp.moves.sStartDate": ("First date to show (history=yes)", "Alguskuupäev (history=yes)"),
    "cmp.moves.sEndDate": ("Last date to show (history=yes)", "Lõppkuupäev (history=yes)"),
    "cmp.moves.dates": ("Use dates only with history=yes. Enter dates as YYYY-MM-DD, with the earlier date first.",
                        "Kuupäevi saab kasutada ainult valikuga history=yes. Sisesta kuupäevad kujul AAAA-KK-PP, varasem enne."),
    "cmp.moves.after": ("Stock after", "Laoseis pärast kannet"),
    "cmp.moves.stock": ("Stock in Books", "Laoseis Booksis"),
    "cmp.moves.total": ("Movements add up to", "Laokanded annavad kokku"),
    "cmp.moves.last": ("Last movement", "Viimane laokanne"),
    "cmp.moves.numbers": ("history counts serial numbers, not pieces", "ajalugu loeb seerianumbreid, mitte tükke"),
    "cmp.moves.day": ("below zero on 1 day", "alla nulli ühel päeval"),
    "cmp.moves.days": ("below zero on {n} days", "alla nulli {n} päeval"),
    "cmp.moves.counted": ("counted differently {n}", "inventuuril erinev kogus {n} korral"),
    "cmp.moves.unusual": ("unusual cost {n}", "ebatavaline omahind {n} korral"),
    "cmp.moves.places": ("stock and movements differ in some warehouses", "laoseis ja laokanded erinevad mõnes laos"),
    "cmp.moves.cost": ("Cost for one", "Ühiku omahind"),
    "cmp.moves.no_sum": ("You cannot add up stock balances or unit costs. Sum In or Out instead.",
                         "Laoseise ega ühiku omahindu ei saa liita. Liida veeru „Sisse“ või „Välja“ kogused."),
    "cmp.moves.opening": ("Opening stock", "Algsaldo"),
    "cmp.moves.empty": ("No movements.", "Laokandeid ei ole."),
    "cmp.moves.history": ('"Stock after" follows the item history, which Books counts apart from the stock figure.',
                          "Veerg „Laoseis pärast kannet“ põhineb artikli ajalool, mida Books arvestab laoseisust eraldi."),
    "cmp.moves.more": ("And {n} more.", "Ja veel {n}."),
    "cmp.moves.changed": ("Stock changed between reads. I skipped the comparison for the affected warehouses.",
                          "Laoseis muutus kahe lugemise vahel. Jätsin nende ladude andmed võrdlemata."),
    "cmp.moves.varieties": ("This item has varieties. I did not compare stock with the movements.",
                            "Artiklil on teisendid. Ma ei võrrelnud laoseisu laokannetega."),
    "cmp.moves.consignment": ("The history includes consignment stock. I did not compare stock with the movements.",
                              "Artikli ajaloos on komisjonikaupa. Ma ei võrrelnud laoseisu laokannetega."),
    "cmp.moves.blank": ("(no warehouse)", "(ladu määramata)"),
    "cmp.moves.zero": ("Stock below zero at the end of the day ({q}).", "Päeva lõpus oli laoseis alla nulli ({q})."),
    "cmp.moves.count": ("{doc} on {day} ({place}) recorded a count of {qty} and stock of {stock}.",
                        "{doc}, {day} ({place}). Loendati {qty}, laoseis oli {stock}."),
    "cmp.moves.later": ("Possible correction on {day} ({doc}).", "Võimalik parandus {day} ({doc})."),
    "cmp.moves.none": ("I found no such change in the 31 days after it.",
                       "Ma ei leidnud 31 päeva jooksul pärast inventuuri sellist muutust."),
    "cmp.moves.odd": ("Check the unit cost of {cost}. The earlier median was {usual}.",
                      "Kontrolli ühiku omahinda {cost}. Varasem mediaan oli {usual}."),
    "cmp.moves.freight": ("This is the cost in stock, freight included.", "Lao omahind sisaldab veokulu."),
    "cmp.moves.free": ("Free receipts in the history ({n}).", "Tasuta laosissetulekuid ajaloos kokku {n}."),
    "cmp.moves.value": ("Change in value {q}", "Väärtuse muutus {q}"),
    "cmp.moves.number": ("balance without a document, for example from a stock archive",
                         "saldo ilma dokumendita, näiteks laoarhiivist"),
    "cmp.moves.older": ("I left out {n} older movements from the screen. Choose a shorter period to see them.",
                        "Jätsin ekraanil kuvamata {n} varasemat laokannet. Nende nägemiseks vali lühem periood."),
    "cmp.moves.whole": ("The dates do not change this list. For movements in a period, ask about one item.",
                        "Kuupäevad seda loendit ei muuda. Perioodi laokandeid küsi ühe artikli kohta."),
    "cmp.moves.count_unknown": ("{doc}, {day}: the counted quantity or the stock quantity is missing, so I cannot compare them.",
                                "{doc}, {day}: loendatud kogus või Booksi laokogus puudub, seega ma ei saa neid võrrelda."),
    "cmp.moves.cut": ("The history is incomplete. The row or time limit prevented a full check.",
                      "Artikli ajalugu on puudulik. Ridade arvu või aja piirang ei võimaldanud kõiki kandeid kontrollida."),
    "cmp.moves.incomplete": ("The history is incomplete. I could not read all movements.",
                             "Artikli ajalugu on puudulik. Ma ei saanud kõiki laokandeid lugeda."),
    "cmp.moves.contacts": ("Some contacts are missing. I check up to 50 of the newest documents while time permits.",
                           "Osa kontakte puudub. Kui aega jätkub, kontrollin kuni 50 uusimat dokumenti."),
    "cmp.moves.takings": ("I check only the 20 newest stocktakings.", "Kontrollin ainult 20 viimast inventuuri."),
    "cmp.moves.drafts": ("The table shows only confirmed stock changes, not plans, drafts or stocktakings. "
                         "For drafts and open orders, run MCP/item-stock without history.",
                         "Tabelis on ainult kinnitatud laomuutused, mitte plaanid, mustandid ega inventuurid. "
                         "Mustandite ja avatud tellimuste vaatamiseks käivita MCP/item-stock ilma valikuta history."),
    "cmp.goods.title": ("Stock of one item", "Ühe artikli laoseis"),
    "cmp.goods.question": ("How much of this item is in stock, free and on order? Where did my stock go?",
                           "Kui palju artiklit on laos, vaba ja tellitud? Kuhu mu laoseis kadus?"),
    "cmp.goods.waiting": ("Unconfirmed stock documents", "Kinnitamata laodokumendid"),
    "cmp.goods.held": ("Which stock documents are not confirmed and what do they hold?",
                        "Millised laodokumendid on kinnitamata ja mida nad kinni hoiavad?"),
    "cmp.goods.item": ("Item code", "Artiklikood"),
    "cmp.goods.warehouse": ("Warehouse", "Ladu"),
    "cmp.goods.history": ("Show history (yes/no)", "Näita ajalugu (yes/no)"),
    "cmp.goods.kind": ("Document kind", "Dokumendi liik"),
    "cmp.goods.bad": ("Enter a code for {field}.", "Sisesta kood väljale „{field}“."),
    "cmp.goods.choose": ("Choose {field} from {choices}.", "Välja „{field}“ valikud on {choices}."),
    "cmp.goods.unknown": ("Item not found. Use find_records in INVc to find the code by name.",
                          "Artiklit ei leitud. Otsi kood nime järgi registrist INVc tööriistaga find_records."),
    "cmp.goods.all_warehouses": ("The item table covers all warehouses.", "Artiklite tabel hõlmab kõiki ladusid."),
    "cmp.goods.stock": ("In stock", "Laos"),
    "cmp.goods.deliveries": ("On unconfirmed deliveries", "Kinnitamata lähetustel"),
    "cmp.goods.reserved": ("Reserved", "Reserveeritud"),
    "cmp.goods.free": ("Free", "Vaba"),
    "cmp.goods.sales": ("On sales orders", "Tellimustel"),
    "cmp.goods.purchases": ("On purchase orders", "Ostutellimustel"),
    "cmp.goods.total": ("Total", "Kokku"),
    "cmp.goods.date": ("Date", "Kuupäev"),
    "cmp.goods.document": ("Document", "Dokument"),
    "cmp.goods.number": ("Number", "Number"),
    "cmp.goods.in": ("In", "Sisse"),
    "cmp.goods.out": ("Out", "Välja"),
    "cmp.goods.days": ("Days", "Päevi"),
    "cmp.goods.rows": ("Rows", "Ridu"),
    "cmp.goods.contents": ("What it holds", "Mida hoiab kinni"),
    "cmp.goods.effect": ("Effect", "Mõju"),
    "cmp.goods.no_sum": ("The warehouse table already includes totals. Use its Free figure.",
                         "Ladude tabelis on kogused juba kokku liidetud. Vaata veergu „Vaba“."),
    "cmp.goods.unread": ("Could not read {name} ({reg}).", "Andmeid ei saanud lugeda. {name} ({reg})."),
    "cmp.goods.none": ("Books has no stock records for {code}.", "Booksis ei ole artikli {code} kohta ühtegi laokannet."),
    "cmp.goods.empty": ("No stock records in {wh}.", "Laos {wh} puuduvad laokanded."),
    "cmp.goods.0": ("a plain item", "tavaline artikkel"),
    "cmp.goods.2": ("a structured item", "struktuurartikkel"),
    "cmp.goods.3": ("a service", "teenus"),
    "cmp.goods.nonstock": ("{code} is {kind}. Books keeps no stock for it.",
                           "{code} on {kind}. Books selle kohta laoarvestust ei pea."),
    "cmp.goods.single": ("{q} in stock in {wh}", "laos {wh} on {q}"),
    "cmp.goods.multiple": ("{q} in stock in total.", "kokku laos {q}."),
    "cmp.goods.place": ("{wh}: {q} in stock", "Ladu {wh}: laos {q}"),
    "cmp.goods.all": (", all of it on unconfirmed deliveries, so 0 is free",
                      ". Kogu kogus on kinnitamata lähetustel, seega vaba on 0"),
    "cmp.goods.on_delivery": (", {q} on unconfirmed deliveries", ", kinnitamata lähetustel {q}"),
    "cmp.goods.set_aside": (", {q} reserved", ", reserveeritud {q}"),
    "cmp.goods.available": (", {q} free", ", vaba {q}"),
    "cmp.goods.short": ("{wh} is short by {q}.", "Laos {wh} jääb puudu {q}."),
    "cmp.goods.formula": ("Free is stock minus unconfirmed deliveries minus reservations. "
                          "A reserved quantity that is already on a delivery is taken off once. "
                          "The connector works it out; Books has no such figure.",
                          "Vaba kogus on laoseis miinus kinnitamata lähetused ja reserveeringud. "
                          "Kui reserveeritud kogus on juba lähetusel, lahutatakse see ainult üks kord. "
                          "Selle arvutab ühendus. Booksis sellist arvu ei ole."),
    "cmp.goods.shipments": ("Unconfirmed deliveries: {items}.", "Kinnitamata lähetused: {items}."),
    "cmp.goods.delivery": ("{n}{date} ({q})", "{n} ({date}kogus {q})"),
    "cmp.goods.zero": ("Delivery {n} holds 0 of it now.", "Lähetusel {n} on praegu selle artikli kogus 0."),
    "cmp.goods.orders": ("Sales orders to deliver: {items}.", "Tellimustel veel lähetamata: {items}."),
    "cmp.goods.sale": ("{n}{date} ({left} of {q}{detail})", "{n} ({date}{left}/{q}{detail})"),
    "cmp.goods.on_draft": (", {q} on an unconfirmed delivery", ", kinnitamata lähetusel {q}"),
    "cmp.goods.purchase": ("Purchase order {n}{date}: {q} to come", "Ostutellimus {n}{date}: veel saabumata {q}"),
    "cmp.goods.list_date": (" of {day}", "{day}, "),
    "cmp.goods.dated": (" of {day}", " ({day})"),
    "cmp.goods.planned": (", planned {day}", ", planeeritud {day}"),
    "cmp.goods.unconfirmed": (", not confirmed", ", kinnitamata"),
    "cmp.goods.undated": (". It has no planned date, so Books does not say when",
                          ". Planeeritud kuupäeva ei ole, seega Booksist ei selgu, millal kaup saabub"),
    "cmp.goods.reservation": ("Reservation {n} in {wh}: {q}", "Reserveering {n} laos {wh}: {q}"),
    "cmp.goods.pending": ("Not confirmed yet: {items}.", "Veel kinnitamata: {items}."),
    "cmp.goods.transfer": ("{q} from {wh} to {to}", "{q} laost {wh} lattu {to}"),
    "cmp.goods.more": ("and {n} more", "ja veel {n}"),
    "cmp.goods.negative": ("Stock in {wh} is below zero: {q}.", "Laoseis laos {wh} on miinuses: {q}."),
    "cmp.goods.closed.one": ("The item card is closed, but {q} is still in stock.", "Artiklikaart on suletud, kuid laos on veel {q}."),
    "cmp.goods.closed.few": ("The item card is closed, but {q} are still in stock.", "Artiklikaart on suletud, kuid laos on veel {q}."),
    "cmp.goods.closed.many": ("The item card is closed, but {q} are still in stock.", "Artiklikaart on suletud, kuid laos on veel {q}."),
    "cmp.goods.varieties": ("This item has varieties. Orders and deliveries of the varieties are not in these figures.",
                            "Artiklil on teisendid. Teisendite tellimused ja lähetused nendes arvudes ei sisaldu."),
    "cmp.goods.rewrite": ("Books recalculates unconfirmed delivery quantities when a goods receipt is confirmed. "
                          "A delivery shows less than its order row.",
                          "Laosissetuleku kinnitamisel arvutab Books kinnitamata lähetuste kogused uuesti "
                          "(„Uuenda lähetatavat kogust laosissetuleku kinnitamisel“). Lähetusel on kogus väiksem kui tellimuse real."),
    "cmp.goods.numbers": ("Serial or batch numbers in stock", "Laos olevad seeria- või partiinumbrid"),
    "cmp.goods.second": ("Books shows {b} {unit2} in the second unit", "Books näitab teises ühikus {b} {unit2}"),
    "cmp.goods.history_name": ("Item history", "Artikli ajalugu"),
    "cmp.goods.long": ("Long history. Only the last {months} months are shown. Stock was not checked against history.",
                       "Näitan pika ajaloo viimast {months} kuud. Ajalugu ja laoseisu ei võrreldud."),
    "cmp.goods.mismatch": ("Books shows {a} in {wh}, but the movements add up to {h}. "
                           "The data does not say which is right. Ask your consultant to check.",
                           "Books näitab laos {wh} kogust {a}, kuid laokanded annavad kokku {h}. "
                           "Andmetest ei selgu, kumb on õige. Palu konsultandil see üle vaadata."),
    "cmp.goods.serial_difference": ("Books shows {a} in {wh}, but the movements add up to {h}.",
                                    "Books näitab laos {wh} kogust {a}, kuid laokanded annavad kokku {h}."),
    "cmp.goods.serial_reason": ("The item needs a serial number for each piece, and the history counts serial numbers, not pieces: "
                               "a row of 15 with one number counts 1, a row without a number counts 0.",
                               "Igal tükil peab olema oma seerianumber. Artikli ajaloos loeb Books seerianumbreid, mitte tükke. "
                               "Kui real on 15 tükki ja üks seerianumber, läheb arvesse 1. Kui seerianumbrit pole, läheb arvesse 0."),
    "cmp.goods.no_receipt": ("The item history shows no confirmed goods receipt.",
                             "Artikli ajaloos ei ole kinnitatud laosissetulekut."),
    "cmp.goods.invoice": ("Invoice {n} took {q} out of stock itself.", "Arve {n} võttis ise laost maha {q}."),
    "cmp.goods.invoice_in": ("Invoice {n} added {q} to stock.", "Arve {n} lisas lattu {q}."),
    "cmp.goods.counted": ("Stocktaking counted {q}", "Inventuuril loendati {q}"),
    "cmp.goods.stocktake": ("stocktaking {n} counted {q}", "inventuur {n}, loendati {q}"),
    "cmp.goods.count": ("A stocktaking is a count. It changes no stock by itself.",
                        "Inventuur on loendus ja laoseisu see ise ei muuda."),
    "cmp.goods.movements": ("Movements so far: {items}.", "Senised laokanded: {items}."),
    "cmp.goods.window": ("Movements in the last {months} months: {items}.", "Viimase {months} kuu laokanded: {items}."),
    "cmp.goods.latest": ("Latest: {items}.", "Viimased kanded: {items}."),
    "cmp.goods.both": ("{a} in and {b} out", "{a} sisse ja {b} välja"),
    "cmp.goods.SHVc.plural": ("deliveries", "lähetused"),
    "cmp.goods.PUVc.plural": ("goods receipts", "laosissetulekud"),
    "cmp.goods.StockMovVc.plural": ("stock movements", "laoliikumised"),
    "cmp.goods.SDVc.plural": ("write-offs", "laomahakandmised"),
    "cmp.goods.RetVc.short": ("return from customer", "tagastus kliendilt"),
    "cmp.goods.RetPUVc.short": ("return to supplier", "tagastus tarnijale"),
    "cmp.goods.RetVc.plural": ("returns from customers", "tagastused klientidelt"),
    "cmp.goods.RetPUVc.plural": ("returns to suppliers", "tagastused tarnijatele"),
    "cmp.goods.IVVc.plural": ("invoices", "arved"),
    "cmp.goods.SRVc.plural": ("stock revaluations", "lao ümberhindlused"),
    "cmp.goods.ProdVc.plural": ("productions", "tootmised"),
    "cmp.goods.ProdOperationVc.plural": ("production operations", "tootmisoperatsioonid"),
    "cmp.goods.IVCashVc.plural": ("cash notes", "kassaarved"),
    "cmp.goods.SHVc": ("Delivery", "Lähetus"),
    "cmp.goods.PUVc": ("Goods receipt", "Laosissetulek"),
    "cmp.goods.StockMovVc": ("Stock movement", "Laoliikumine"),
    "cmp.goods.SDVc": ("Write-off", "Laomahakandmine"),
    "cmp.goods.RetVc": ("Return from customer", "Tagastatud kaubad"),
    "cmp.goods.RetPUVc": ("Return to supplier", "Tagastatud kaubad tarnijale"),
    "cmp.goods.StockTakeVc": ("Stocktaking", "Inventuur"),
    "cmp.goods.IVVc": ("Invoice", "Arve"),
    "cmp.goods.SRVc": ("Stock revaluation", "Lao ümberhindlus"),
    "cmp.goods.ProdVc": ("Production", "Tootmine"),
    "cmp.goods.ProdOperationVc": ("Production operation", "Tootmisoperatsioon"),
    "cmp.goods.IVCashVc": ("Cash note", "Kassaarve"),
    "cmp.goods.hold.SHVc": ("leaves stock when confirmed", "läheb kinnitamisel laost maha"),
    "cmp.goods.hold.PUVc": ("not in stock yet", "veel lattu võtmata"),
    "cmp.goods.hold.StockMovVc": ("not received yet", "veel vastu võtmata"),
    "cmp.goods.hold.SDVc": ("not written off yet", "veel maha kandmata"),
    "cmp.goods.hold.RetVc": ("not taken back into stock yet", "veel lattu tagasi võtmata"),
    "cmp.goods.hold.RetPUVc": ("not taken out of stock yet", "veel laost välja kandmata"),
    "cmp.goods.hold.StockTakeVc": ("a count, changes no stock", "loendus, mis laoseisu ei muuda"),
    "cmp.goods.header.one": ("{count} stock document is not confirmed", "{count} laodokument on kinnitamata"),
    "cmp.goods.header.few": ("{count} stock documents are not confirmed", "{count} laodokumenti on kinnitamata"),
    "cmp.goods.header.many": ("{count} stock documents are not confirmed", "{count} laodokumenti on kinnitamata"),
    "cmp.goods.SHVc.one": ("{count} delivery", "{count} lähetus"),
    "cmp.goods.SHVc.few": ("{count} deliveries", "{count} lähetust"),
    "cmp.goods.SHVc.many": ("{count} deliveries", "{count} lähetust"),
    "cmp.goods.PUVc.one": ("{count} goods receipt", "{count} laosissetulek"),
    "cmp.goods.PUVc.few": ("{count} goods receipts", "{count} laosissetulekut"),
    "cmp.goods.PUVc.many": ("{count} goods receipts", "{count} laosissetulekut"),
    "cmp.goods.StockMovVc.one": ("{count} stock movement", "{count} laoliikumine"),
    "cmp.goods.StockMovVc.few": ("{count} stock movements", "{count} laoliikumist"),
    "cmp.goods.StockMovVc.many": ("{count} stock movements", "{count} laoliikumist"),
    "cmp.goods.SDVc.one": ("{count} write-off", "{count} laomahakandmine"),
    "cmp.goods.SDVc.few": ("{count} write-offs", "{count} laomahakandmist"),
    "cmp.goods.SDVc.many": ("{count} write-offs", "{count} laomahakandmist"),
    "cmp.goods.RetVc.one": ("{count} return from customer", "{count} tagastus kliendilt"),
    "cmp.goods.RetVc.few": ("{count} returns from customers", "{count} tagastust klientidelt"),
    "cmp.goods.RetVc.many": ("{count} returns from customers", "{count} tagastust klientidelt"),
    "cmp.goods.RetPUVc.one": ("{count} return to supplier", "{count} tagastus tarnijale"),
    "cmp.goods.RetPUVc.few": ("{count} returns to suppliers", "{count} tagastust tarnijatele"),
    "cmp.goods.RetPUVc.many": ("{count} returns to suppliers", "{count} tagastust tarnijatele"),
    "cmp.goods.StockTakeVc.one": ("{count} stocktaking", "{count} inventuur"),
    "cmp.goods.StockTakeVc.few": ("{count} stocktakings", "{count} inventuuri"),
    "cmp.goods.StockTakeVc.many": ("{count} stocktakings", "{count} inventuuri"),
    "cmp.goods.promised": ("The deliveries hold: {items}. Confirming a delivery takes its stocked items out of stock.",
                           "Lähetused hoiavad kinni: {items}. Lähetuse kinnitamisel võtab Books sellel olevad laoartiklid laost maha."),
    "cmp.goods.oldest": ("oldest {day}", "vanim {day}"),
    "cmp.goods.partial": ("Partial list.", "Osaline loetelu."),
    "cmp.goods.wait": ("An unconfirmed document can wait on purpose, for example until prices are known.",
                       "Kinnitamata dokument võib oodata ka meelega, näiteks kuni hinnad selguvad."),
    "cmp.year.menu.maintenance": ("Happy New Year!", "Head uut aastat!"),
    "cmp.year.menu.years": ("Fiscal Years", "Arvestusaastad"),
    "cmp.year.menu.locking": ("Locking", "Kuu lukustamine"),
    "cmp.year.menu.series": ("Number Series -", "Numbriseeriad -"),
    "cmp.year.title": ("Ready for the new year", "Valmis uueks aastaks"),
    "cmp.year.question": ("Are we ready for the new year?", "Kas oleme uueks aastaks valmis?"),
    "cmp.year.date": ("Date", "Kuupäev"),
    "cmp.year.bad_date": ("Enter a date in the new fiscal year as YYYY-MM-DD.",
                          "Sisesta uue arvestusaasta kuupäev kujul AAAA-KK-PP."),
    "cmp.year.what": ("What", "Mida"),
    "cmp.year.state": ("State", "Seis"),
    "cmp.year.detail": ("Detail", "Selgitus"),
    "cmp.year.action": ("What to do", "Mida teha"),
    "cmp.year.missing": ("missing", "puudub"),
    "cmp.year.overlaps": ("overlaps", "kattub"),
    "cmp.year.ends": ("ends", "lõpeb"),
    "cmp.year.partly": ("partly", "osaliselt"),
    "cmp.year.blocks": ("blocks", "takistab"),
    "cmp.year.check": ("check", "kontrolli"),
    "cmp.year.ok": ("in order", "korras"),
    "cmp.year.info": ("information", "teadmiseks"),
    "cmp.year.ready": ("Ready for {day} as far as I can see.", "Minu kontrolli järgi on kuupäevaks {day} kõik valmis."),
    "cmp.year.partial": ("In what I could check, nothing is missing for {day}. Not checked: {number}.",
                         "Kontrollitu põhjal ei ole kuupäevaks {day} midagi puudu. Kontrollimata jäi: {number}."),
    "cmp.year.todo.one": ("Not ready for {day}: {count} thing to do.", "Kuupäevaks {day} pole kõik valmis. Teha on veel {count} asi."),
    "cmp.year.todo.few": ("Not ready for {day}: {count} things to do.", "Kuupäevaks {day} pole kõik valmis. Teha on veel {count} asja."),
    "cmp.year.todo.many": ("Not ready for {day}: {count} things to do.", "Kuupäevaks {day} pole kõik valmis. Teha on veel {count} asja."),
    "cmp.year.unknown": ("I could not find the start of the fiscal year.", "Ma ei leidnud arvestusaasta algust."),
    "cmp.year.unread": ("I could not check {name} ({reg}).", "Kontrollimata jäi {name} ({reg})."),
    "cmp.year.manual": ("Check in Books.", "Kontrolli Booksis."),
    "cmp.year.fiscal": ("Fiscal year", "Arvestusaasta"),
    "cmp.year.absent": ("There is no fiscal year for {day}.", "Kuupäeva {day} jaoks arvestusaastat ei ole."),
    "cmp.year.current": ("The year from {day} has started, but it is missing in Books.", "{day} alanud arvestusaasta puudub Booksis."),
    "cmp.year.none_set": ("No fiscal years are set up in Books.", "Booksis pole ühtegi arvestusaastat seadistatud."),
    "cmp.year.gap": ("There is a gap between fiscal years.", "Arvestusaastate vahele jääb tühimik."),
    "cmp.year.overlap": ("The fiscal years overlap.", "Arvestusaastad kattuvad."),
    "cmp.year.confirm": ("Books cannot confirm documents for this year.", "Selle aasta dokumente ei saa kinnitada."),
    "cmp.year.dates": ("Check the dates in {years}.", "Kontrolli kuupäevi seadistuses „{years}“."),
    "cmp.year.add": ("Add the year in {years}.", "Lisa aasta seadistuses „{years}“."),
    "cmp.year.series": ("Number series", "Numbriseeriad"),
    "cmp.year.none": ("No series ends. Nothing to add.", "Ükski numbriseeria ei lõpe. Midagi ei ole vaja lisada."),
    "cmp.year.continue": ("Series in use on {before}: {old}, on {day}: {new}.", "Numbriseeriaid kehtis {before}: {old}, {day}: {new}."),
    "cmp.year.until": ("Ends on {day}: {ranges}.", "Lõpeb {day}: {ranges}."),
    "cmp.year.extend": ("Add a series for the new year.", "Lisa uue aasta numbriseeria."),
    "cmp.year.extend_many": ("Add the missing series by hand.", "Lisa puuduvad numbriseeriad käsitsi."),
    "cmp.year.vat": ("VAT codes", "Käibemaksukoodid"),
    "cmp.year.valid.one": ("{count} VAT code checked. It stays valid.", "Kontrollisin {count} käibemaksukoodi. See jääb kehtima."),
    "cmp.year.valid.few": ("{count} VAT codes checked. None ends.", "Kontrollisin {count} käibemaksukoodi. Ühegi kehtivus ei lõpe."),
    "cmp.year.valid.many": ("{count} VAT codes checked. None ends.", "Kontrollisin {count} käibemaksukoodi. Ühegi kehtivus ei lõpe."),
    "cmp.year.successor": ("Check which codes to use next.", "Kontrolli, milliseid koode edaspidi kasutada."),
    "cmp.year.lock": ("Locked through {day}.", "Lukus kuni {day}."),
    "cmp.year.blocked": ("Books refuses documents through {day}.", "Books ei luba sisestada dokumente kuni {day}."),
    "cmp.year.forward": ("Check with your accountant. The date can only move forward.",
                         "Küsi raamatupidajalt nõu. Kuupäeva saab muuta ainult hilisemaks."),
    "cmp.year.unlocked": ("No month is locked.", "Ükski kuu ei ole lukus."),
    "cmp.year.documents": ("{yes} confirmed, {no} not confirmed. {samples}",
                           "Kinnitatud {yes}, kinnitamata {no}. {samples}"),
    "cmp.year.wait": ("Waits for the fiscal year.", "Ootab arvestusaasta lisamist."),
    "cmp.year.steps": (
        "System > Functions > Maintenance > “{maintenance}” adds the year and number series. "
        "To add the year by hand, open Nominal Ledger > Settings > {years}. "
        "If one register has several series, add them by hand. The connector cannot change settings.",
        "Üldine > Funktsioonid > Hooldus > „{maintenance}“ lisab aasta ja numbriseeriad. "
        "Kui lisad aasta käsitsi, ava Finants > Seadistused > {years}. "
        "Kui registril on mitu numbriseeriat, lisa need käsitsi. Ühendus ei saa seadistusi muuta."),
    "cmp.year.bank": ("If you use a bank link, e-invoices or another connected system, add the new year before the old one ends.",
                      "Kui kasutad pangaliidest, e-arveid või muud liidest, lisa uus aasta enne vana aasta lõppu."),
    "cmp.year.scope": (
        "I did not check series on a person’s card, default series, the prepayment setting, report periods, "
        "the result account or payroll settings and series. See the guide in Estonian – {link}",
        "Kontrollimata jäid isikukaardi numbriseeriad, vaikimisi numbriseeriad, ettemaksu seadistus, aruandeperioodid, "
        "tulemuse konto ning palgaarvestuse seadistused ja numbriseeriad. Vaata juhendit – {link}"),
    "cmp.year.IVCash": ("POS invoice", "Kassaarve"),
    "cmp.year.SD": ("Write-off", "Mahakandmine"),
    "cmp.year.StockMov": ("Stock movement", "Laoliikumine"),
    "cmp.year.Ret": ("Returned goods", "Tagastatud kaup"),
    "cmp.year.RetPU": ("Return to supplier", "Tagastus tarnijale"),
    "cmp.year.StockTake": ("Stocktaking", "Inventuur"),
    "cmp.year.CO": ("Contract", "Leping"),
    "cmp.year.CLIn": ("Cash in", "Kassa sissetulek"),
    "cmp.year.CLOut": ("Cash out", "Kassa väljaminek"),
    "cmp.year.Prod": ("Production", "Tootmine"),
    "cmp.year.SVO": ("Service order", "Teenindustellimus"),
    "cmp.year.WO": ("Work order", "Töökäsk"),
    "cmp.year.PR": ("Project", "Projekt"),
    "cmp.ledger.title": ("Ledger against account", "Reskontro ja bilansikonto võrdlus"),
    "cmp.ledger.side": ("Ledger", "Reskontro"),
    "cmp.ledger.customers": ("Sales ledger", "Müügireskontro"),
    "cmp.ledger.suppliers": ("Purchase ledger", "Ostureskontro"),
    "cmp.ledger.account": ("Control account", "Reskontro konto"),
    "cmp.ledger.cause": ("Cause", "Põhjus"),
    "cmp.ledger.document": ("Document", "Dokument"),
    "cmp.ledger.date": ("Date", "Kuupäev"),
    "cmp.ledger.contact": ("Contact", "Kontakt"),
    "cmp.ledger.name": ("Name", "Nimi"),
    "cmp.ledger.normal": ("Normal?", "Tavapärane?"),
    "cmp.ledger.on_account": ("On the account", "Kontol"),
    "cmp.ledger.in_ledger": ("In the ledger", "Reskontros"),
    "cmp.ledger.difference": ("Difference", "Vahe"),
    "cmp.ledger.yes": ("yes", "jah"),
    "cmp.ledger.can_be": ("can be", "võib olla"),
    "cmp.ledger.no": ("no", "ei"),
    "cmp.ledger.not_known": ("not known", "ei ole teada"),
    "cmp.ledger.action": ("What to do", "Mida teha"),
    "cmp.ledger.bad_side": ("Choose customers or suppliers for side.", "Vali side väärtuseks customers või suppliers."),
    "cmp.ledger.bad_account": ("Enter one account code.", "Sisesta ühe konto kood."),
    "cmp.ledger.bad_date": ("Enter a date up to today in YYYY-MM-DD format.",
                            "Sisesta kuupäev kujul AAAA-KK-PP kuni tänaseni."),
    "cmp.ledger.no_report": ("The balance sheet is unavailable in this catalogue.",
                             "Selles aruannete loendis pole bilanssi."),
    "cmp.ledger.invalid": ("Books returned an unreadable amount.", "Booksist saadud summat ei saanud lugeda."),
    "cmp.ledger.no_account": ("Enter one control account. Neither settings nor invoices supplied an account.",
                              "Sisesta reskontro konto. Seadistustest ja arvetelt ei leidnud kontot."),
    "cmp.ledger.sign": ("The transactions could not confirm the sign of the liability. The comparison uses the printed sign.",
                        "Kohustise saldo märki ei saanud kannete põhjal kontrollida. Võrdluses on saldo bilansis näidatud märgiga."),
    "cmp.ledger.absent": ("The balance sheet did not show the control account ({codes}). Check the balance sheet definition.",
                          "Bilansis puudub reskontro konto ({codes}). Kontrolli bilansi kirjeldust."),
    "cmp.ledger.calendar": ("The fiscal year was unavailable. The comparison uses the calendar year.",
                            "Majandusaastat ei saanud lugeda. Võrdlus lähtub kalendriaastast."),
    "cmp.ledger.whole": ("The account total covers only the named account. The ledger total covers the whole ledger.",
                         "Konto saldo hõlmab ainult valitud kontot. Reskontro saldo hõlmab kogu reskontrot."),
    "cmp.ledger.fallback": ("The settings gave no control accounts. The comparison uses the accounts on invoices.",
                            "Seadistustest ei leidnud reskontro kontosid. Võrdluses on arvetel märgitud kontod."),
    "cmp.ledger.changed": ("The transaction count changed again during the second check. Run the comparison again.",
                           "Kannete arv muutus ka teise kontrolli ajal. Käivita võrdlus uuesti."),
    "cmp.ledger.count_limit": ("The transaction count reached the read limit. New postings may have gone undetected.",
                               "Kannete arv jõudis lugemispiirini. Uued kanded võisid jääda märkamata."),
    "cmp.ledger.limit": ("Even the last month exceeded the read limit. Documents were not compared. Only totals are shown.",
                         "Ka viimase kuu kirjete arv ületas lugemispiiri. Dokumente ei võrreldud. Näha on ainult kogusummad."),
    "cmp.ledger.shorter": ("The full period exceeded the read limit. Documents were compared from {start}.",
                           "Kogu perioodi kirjete arv ületas lugemispiiri. Dokumente võrreldi alates {start}."),
    "cmp.ledger.unread": ("The comparison is not complete: Books did not give some of the documents.",
                          "Võrdlus ei ole täielik, sest osa dokumente ei saanud Booksist lugeda."),
    "cmp.ledger.no_years": ("Books did not give the fiscal years, so an earlier date cannot be compared. Ask for today.",
                            "Arvestusaastaid ei saanud Booksist lugeda, seega varasemat kuupäeva võrrelda ei saa. Küsi tänase seisuga."),
    "cmp.ledger.earlier": ("Journals from earlier in the year were too many to read. The amount paid on account may be incomplete.",
                           "Aasta varasemaid kandeid oli lugemiseks liiga palju. Kontole makstud summa võib olla puudulik."),
    "cmp.ledger.unknown": ("Later entries could not be valued. The ledger total and difference on this date are unknown.",
                           "Hilisemate dokumentide summat ei saanud arvutada. Selle kuupäeva reskontro saldo ja vahe pole teada."),
    "cmp.ledger.currency": ("Exchange differences, revaluations, write-offs and amounts in a second base currency may appear as journals or remain unexplained.",
                            "Kursivahed, ümberhindlused, mahakandmised ja teise baasvaluuta summad võivad kajastuda kannetena või jääda selgitamata."),
    "cmp.ledger.equal": ("On {day}, the balance of {account} ({name}) and open invoices both total {account_total}.",
                         "Seisuga {day} on konto {account} ({name}) saldo ja lahtised arved kokku võrdsed ({account_total})."),
    "cmp.ledger.summary": ("On {day}, {account} ({name}) totals {account_total}. Open invoices total {open_invoices}. "
                           "Difference {difference}. Found in documents {found_in_documents}. Normal timing, nothing to fix {normal_timing}. "
                           "Place known but cause unknown {cause_unknown}. Not located {not_located}.",
                           "Seisuga {day} on kontol {account} ({name}) {account_total}. Lahtised arved kokku {open_invoices}. "
                           "Vahe {difference}. Dokumentidest leitud {found_in_documents}. Ajutine vahe, parandada pole vaja {normal_timing}. "
                           "Teada on vahe tekkimise koht, kuid põhjus on teadmata {cause_unknown}. Leidmata {not_located}."),
    "cmp.ledger.timing": ("Nothing needs fixing. The difference is temporary.",
                          "Midagi pole vaja parandada. Vahe on ajutine."),
    "cmp.ledger.only_prepayments": ("Nothing needs fixing because the difference comes only from prepayments or amounts paid on account.",
                                    "Midagi pole vaja parandada, sest vahe tuleb ainult ettemaksetest või kontole makstud summadest."),
    "cmp.ledger.report_difference": ("The ledger report deducts prepayments and amounts paid on account from open invoices.",
                                     "Reskontro aruanne lahutab lahtistest arvetest ettemaksed ja kontole makstud summad."),
    "cmp.ledger.account_line": ("Account {code} ({name}) totals {amount}. Open invoices {opened}. Difference {difference}.",
                                "Kontol {code} ({name}) on {amount}. Lahtised arved kokku {opened}. Vahe {difference}."),
    "cmp.ledger.sales_report": ("Sales Ledger", "Müügireskontro"),
    "cmp.ledger.purchase_report": ("Purchase Ledger", "Ostureskontro"),
    "cmp.ledger.booked": (
        "Use the amounts booked in the general ledger for the account balance. An exchange difference on a fully used prepayment is no longer available.",
        "Konto saldo aluseks on pearaamatu kanded. Kui ettemakse on täielikult kasutatud, ei ole kursivahe kasutamata ettemakse."),
    "cmp.ledger.report": ("Unused prepayments {prepayments}, paid on account {on_account}. {report} report total {report_total}.",
                          "Kasutamata ettemaksed {prepayments}, kontole makstud {on_account}. Aruande „{report}“ kogusumma {report_total}."),
    "cmp.ledger.no_prepayments": ("Unused prepayments could not be read. The {report} report total is unknown.",
                                  "Kasutamata ettemakseid ei saanud lugeda. Aruande „{report}“ kogusumma pole teada."),
    "cmp.ledger.dated": ("For an earlier date, the report total here is an estimate. Prepayments used later, credit notes and exchange rates can change it.",
                         "Varasema kuupäeva puhul on aruande kogusumma siin hinnanguline. Seda võivad muuta hiljem kasutatud ettemaksed, kreeditarved ja valuutakursid."),
    "cmp.ledger.ai": ("For the AI, the balance has no transaction. Do not search for it with other reports.",
                      "Tehisintellektile – ära otsi kandeta saldo põhjust teiste aruannetega."),
    "cmp.ledger.sales_credit": ("Sales credit note", "Müügikreeditarve"),
    "cmp.ledger.purchase_credit": ("Purchase credit note", "Ostukreeditarve"),
    "cmp.ledger.201": ("Sales invoice", "Müügiarve"),
    "cmp.ledger.202": ("Receipt", "Laekumine"),
    "cmp.ledger.203": ("Purchase invoice", "Ostuarve"),
    "cmp.ledger.204": ("Supplier payment", "Tasumine"),
    "cmp.ledger.FBVc": ("Opening balance", "Algsaldo"),
    "cmp.ledger.journal": ("Journal", "Kanne"),
    "cmp.ledger.other": ("Document", "Dokument"),
    "cmp.ledger.journal_no_contact": ("Journal on the account without a contact", "Kanne kontol ilma kontaktita"),
    "cmp.ledger.journal_no_invoice": ("Journal with a contact, without an invoice", "Kanne kontaktiga, kuid arveta"),
    "cmp.ledger.payment_ordered": ("Supplier payment ordered, not confirmed", "Tasumine on tellitud, kuid kinnitamata"),
    "cmp.ledger.other_account": ("Invoice posted to another account", "Arve kanne läks teisele kontole"),
    "cmp.ledger.changed_transaction": ("The transaction differs from the document", "Kanne erineb dokumendist"),
    "cmp.ledger.no_transaction": (
        "Confirmed document without a transaction (probably)",
        "Kinnitatud dokument ilma kandeta (tõenäoliselt)"),
    "cmp.ledger.different_dates": ("Different dates", "Erinevad kuupäevad"),
    "cmp.ledger.credit_missing_invoice": (
        "Credit note whose invoice does not exist",
        "Kreeditarve krediteerib arvet, mida ei ole"),
    "cmp.ledger.credit_unconfirmed_invoice": (
        "Credit note whose invoice is not confirmed",
        "Kreeditarve krediteerib kinnitamata arvet"),
    "cmp.ledger.credit_other_contact": ("Credit note on another contact's invoice", "Kreeditarve on teise kliendi arvele"),
    "cmp.ledger.opening": ("Opening balance entry", "Kontol on algsaldo"),
    "cmp.ledger.balance_without_transaction": ("In the balance sheet without a transaction", "Bilansis ilma kandeta"),
    "cmp.ledger.before_window": ("Before {date}", "Enne {date}"),
    "cmp.ledger.prepayment": (
        "Receipt row without an invoice on the account (prepayment)",
        "Kontol on arveta laekumise rida (ettemaks)"),
    "cmp.ledger.other_document": (
        "Posted by another kind of document (probably)",
        "Kanne pärineb teist liiki dokumendist (tõenäoliselt)"),
    "cmp.ledger.no_effect": (
        "A posting without a matching ledger entry (probably)",
        "Kandele vastav reskontrokirje puudub (tõenäoliselt)"),
    "cmp.ledger.supplier_prepayment": (
        "Payment row without an invoice on the account (prepayment)",
        "Kontol on arveta tasumise rida (ettemaks)"),
    "cmp.ledger.supplier_credit": ("Credit note on another contact's invoice", "Kreeditarve on teise tarnija arvele"),
    "cmp.ledger.do.journal_no_contact": (
        "If the journal is about an invoice, enter a receipt or a credit note instead and reverse the journal (Nominal Ledger > Transactions).",
        "Kui kanne käib arve kohta, sisesta selle asemel laekumine või kreeditarve ja tühista kanne paranduskandega (Finants > Kanded)."),
    "cmp.ledger.do.supplier_journal_no_contact": (
        "If the journal is about an invoice, enter a payment or a credit note instead and reverse the journal (Nominal Ledger > Transactions).",
        "Kui kanne käib arve kohta, sisesta selle asemel tasumine või kreeditarve ja tühista kanne paranduskandega (Finants > Kanded)."),
    "cmp.ledger.do.journal_no_invoice": (
        "The Sales Ledger report shows this amount as paid on account; if that is meant, leave it.",
        "Müügireskontro aruanne näitab seda summat kontole laekumisena; kui see on teadlik, jäta nii."),
    "cmp.ledger.do.supplier_journal_no_invoice": (
        "The Purchase Ledger report shows this amount as paid on account; if that is meant, leave it.",
        "Ostureskontro aruanne näitab seda summat kontole tasumisena; kui see on teadlik, jäta nii."),
    "cmp.ledger.do.payment_ordered": (
        "When the bank has paid, tick OK on the payment (Purchase Ledger > Payments).",
        "Kui pank on makse teinud, märgi tasumisel valik Kinnita (Ostuarved > Tasumised)."),
    "cmp.ledger.do.other_account": (
        "If account {other_account} is not meant, credit the invoice and make a new one.",
        "Kui konto {other_account} ei ole teadlik valik, krediteeri arve ja koosta uus."),
    "cmp.ledger.do.changed_transaction": (
        "Open the document's transaction and check which one is right (transaction {posted}, document {document}).",
        "Ava dokumendi kanne ja kontrolli, kumb on õige (kandes {posted}, dokumendil {document})."),
    "cmp.ledger.do.no_transaction": (
        "If the document is not an opening invoice from before the Sub Systems start date, make its transaction with the maintenance Create N/L Transactions.",
        "Kui dokument ei ole enne allsüsteemide alguskuupäeva sisestatud algsaldo arve, koosta sellele kanne hooldusega „Koosta finantskanded“."),
    "cmp.ledger.do.different_dates": (
        "The two sides differ only between the document date and the transaction date; nothing to fix if that is meant.",
        "Vahe on ainult dokumendi kuupäeva ja kande kuupäeva vahel; kui see on teadlik, pole midagi parandada."),
    "cmp.ledger.do.credit_missing_invoice": (
        "Check the credited invoice number ({invoice}) on the credit note and correct it with a new credit note.",
        "Kontrolli kreeditarvel krediteeritava arve numbrit ({invoice}) ja paranda see uue kreeditarvega."),
    "cmp.ledger.do.credit_unconfirmed_invoice": (
        "Confirm invoice {invoice} or correct the credit note.",
        "Kinnita arve {invoice} või paranda kreeditarve."),
    "cmp.ledger.do.credit_other_contact": (
        "The total is right, the balances of the two customers are not; correct it only if it was not meant.",
        "Kogusumma on õige, kahe kliendi saldod mitte; paranda ainult siis, kui see ei olnud teadlik."),
    "cmp.ledger.do.supplier_credit_other_contact": (
        "The total is right, the balances of the two suppliers are not; correct it only if it was not meant.",
        "Kogusumma on õige, kahe tarnija saldod mitte; paranda ainult siis, kui see ei olnud teadlik."),
    "cmp.ledger.do.opening": (
        "Compare the opening balance of the account (Nominal Ledger > Settings > Brought Forward Balances) with the open invoices entered at the start.",
        "Võrdle konto algsaldot (Finants > Seadistused > Algsaldod) alguses sisestatud lahtiste arvetega."),
    "cmp.ledger.do.balance_without_transaction": (
        "The reason cannot be read from here: ask your Books support.",
        "Põhjust ei saa siit lugeda: pöördu Booksi kasutajatoe poole."),
    "cmp.ledger.do.before_window": (
        "Ask the same comparison for {previous} to see the documents of that year.",
        "Küsi sama võrdlust kuupäeva {previous} kohta, siis näed selle aasta dokumente."),
    "cmp.ledger.do.prepayment": (
        "Nothing to fix: the difference stays until the prepayment is linked to an invoice.",
        "Parandada pole vaja: vahe kestab seni, kuni ettemaks arvega seotakse."),
    "cmp.ledger.do.other_document": (
        "Open the transaction and see which document it comes from.",
        "Ava kanne ja vaata, millisest dokumendist see pärineb."),
    "cmp.column.measure": ("Measure", "Näitaja"),
    "cmp.excel.month": ("Month", "Kuu"),
    "cmp.month.title": ("Month overview", "Kuu kokkuvõte"),
    "cmp.month.question": (
        "How did last month go? How is the business doing this month? A summary for the owner.",
        "Kuidas eelmine kuu läks? Kuidas meil läheb? Ülevaade omanikule."),
    "cmp.month.setting": (
        "Month YYYY-MM (default last finished month)",
        "Kuu kujul YYYY-MM (vaikimisi viimane lõppenud kuu)"),
    "cmp.month.invalid": (
        "Give a month as YYYY-MM with a previous year to compare.",
        "Sisesta kuu kujul YYYY-MM. Võrdluseks peab olema ka eelmine aasta."),
    "cmp.month.future": ("Choose this month or an earlier month.", "Vali käesolev või varasem kuu."),
    "cmp.month.no_sum": (
        "These measures use different units and cannot be added up.",
        "Näitajaid ei saa kokku liita, sest neil on erinevad ühikud."),
    "cmp.month.no_group": (
        "These measures use different units and cannot be grouped.",
        "Näitajaid ei saa rühmitada, sest neil on erinevad ühikud."),
    "cmp.month.warning": (
        "This table is not a profit and loss statement. Purchase invoices cannot be subtracted from sales.",
        "See tabel ei ole kasumiaruanne. Ostuarveid ei saa müügist lahutada."),
    "cmp.month.unfinished": (
        "Through {end}. Compared with {before_start} to {before} and {last_start} to {last}.",
        "Seisuga {end}. Võrdlusperioodid on {before_start} kuni {before} ja {last_start} kuni {last}."),
    "cmp.month.change": (
        "Change compares {month} with the same month last year.",
        "Muutus näitab kuu {month} erinevust eelmise aasta sama kuuga võrreldes."),
    "cmp.month.points": (
        "The change in gross margin is in percentage points.",
        "Katte protsendi muutus on protsendipunktides."),
    "cmp.month.sales": ("Sales without VAT", "Müük käibemaksuta"),
    "cmp.month.customers": ("Customers invoiced", "Kliente, kellele esitati arve"),
    "cmp.month.margin": ("Gross margin %", "Kate %"),
    "cmp.month.undefined": (
        "Gross margin is undefined because net sales were zero or negative in all three periods.",
        "Katte protsenti ei saa arvutada, sest kõigil kolmel perioodil oli müügisumma null või negatiivne."),
    "cmp.month.purchases": (
        "Purchase invoices without VAT (goods and costs)",
        "Ostuarved käibemaksuta (kaubad ja kulud)"),
    "cmp.month.now": ("Now", "Praegu"),
    "cmp.month.as_of": (
        "Balances as of now, not as of the month end.",
        "Saldod on praeguse seisuga, mitte kuu lõpu seisuga."),
    "cmp.month.ar": ("Receivables", "Kliendid võlgu"),
    "cmp.month.ar_overdue": ("Receivables overdue", "Klientide tähtaja ületanud võlg"),
    "cmp.month.ap": ("Payables", "Võlg tarnijatele"),
    "cmp.month.ap_overdue": ("Payables overdue", "Tähtaja ületanud võlg tarnijatele"),
    "cmp.month.money": ("Money in bank and cash", "Raha pangas ja kassas"),
    "cmp.month.accounts": (
        "The balance is as in the books and includes accounts {accounts}. Any receipts and payments not entered yet are missing.",
        "Summa hõlmab järgmiste kontode saldosid raamatupidamise järgi ({accounts}). Sisestamata laekumised ja tasumised ei kajastu selles."),
    "cmp.month.no_balance": ("Books gave no balance for {accounts}. Usually nothing has been posted there.",
                             "Kontodel {accounts} saldot ei ole. Tavaliselt ei ole neile midagi kantud."),
    "cmp.month.stock": ("Stock value", "Laoseisu väärtus"),
    "cmp.month.base": ("Base currency", "Baasvaluuta"),
    "cmp.month.no_cost": (
        "Gross profit and gross margin are omitted because no invoice or credit note had a cost price.",
        "Müügikate ja katte protsent jäid välja, sest ühelgi arvel ega kreeditarvel ei olnud ostuhinda."),
    "cmp.month.blank_cost": (
        "Gross profit and margin are blank for {months} because cost prices are missing.",
        "Ostuhinna puudumise tõttu jäid müügikate ja katte protsent näitamata ({months})."),
    "cmp.month.partial_cost.one": (
        "{month} ({count} of {total} invoices has no cost, net {net})",
        "{month} ({total} arvest puudub kulu {count} arvel, summa käibemaksuta {net})"),
    "cmp.month.partial_cost.few": (
        "{month} ({count} of {total} invoices have no cost, net {net})",
        "{month} ({total} arvest puudub kulu {count} arvel, summa käibemaksuta {net})"),
    "cmp.month.partial_cost.many": (
        "{month} ({count} of {total} invoices have no cost, net {net})",
        "{month} ({total} arvest puudub kulu {count} arvel, summa käibemaksuta {net})"),
    "cmp.month.no_field": (
        "Gross profit and margin are unavailable because Books could not verify the invoice profit (TotGP).",
        "Müügikate ja katte protsent jäid välja, sest Books ei saanud kontrollida arve müügikatet (TotGP)."),
    "cmp.month.draft_rate": (
        "The net amount of unconfirmed purchase invoices is unknown because an exchange rate is missing.",
        "Kinnitamata ostuarvete käibemaksuta summa ei ole teada, sest valuutakurss puudub."),
    "cmp.month.zero": ("{part} was zero and is omitted.", "{part} jäi välja, sest väärtus oli null."),
    "cmp.month.skip": ("{part} omitted. {why}", "{part} jäi välja. {why}"),
    "cmp.month.timeout": (
        "There was no time left to finish this part.",
        "Selle osa lugemiseks ei jätkunud aega."),
    "cmp.month.access": ("This sign-in does not have access.", "Sellel kasutajal ei ole lugemisõigust."),
    "cmp.month.unavailable": (
        "Books did not return a usable result.",
        "Books ei tagastanud kasutatavat tulemust."),
    "cmp.month.fields": (
        "Books could not verify the required fields.",
        "Books ei saanud vajalikke välju kontrollida."),
    "cmp.month.report": (
        "This report cannot run with this sign-in.",
        "Selle kasutajaga ei saa aruannet käivitada."),
    "cmp.month.sales_count": (
        "{month} sales included {invoices} and {credits}{customers}.",
        "Kuu {month} müük hõlmas {invoices} ja {credits}{customers}."),
    "cmp.month.purchase_count": (
        "Purchase invoices for {month} exclude VAT and count confirmed invoices by transaction date. {drafts}",
        "Kuu {month} ostuarved on käibemaksuta. Arvestasin kinnitatud ostuarveid kande kuupäeva järgi. {drafts}"),
    "cmp.month.next": (
        "For sales by customer or item, use MCP/sales-by-month. For purchases by supplier, use MCP/purchases-by-month. For the month's result, use NL/profit-loss. To see who is overdue, check ARVc by due date.",
        "Müüki kliendi või artikli kaupa näitab MCP/sales-by-month. Oste tarnija kaupa näitab MCP/purchases-by-month. Kuu tulemust näitab NL/profit-loss. Tähtaja ületanud arveid vaata registrist ARVc tähtaja järgi."),
    "cmp.month.invoices.one": ("{count} invoice", "{count} arvet"),
    "cmp.month.invoices.few": ("{count} invoices", "{count} arvet"),
    "cmp.month.invoices.many": ("{count} invoices", "{count} arvet"),
    "cmp.month.credits.one": ("{count} credit note", "{count} kreeditarvet"),
    "cmp.month.credits.few": ("{count} credit notes", "{count} kreeditarvet"),
    "cmp.month.credits.many": ("{count} credit notes", "{count} kreeditarvet"),
    "cmp.month.clients.one": (" to {count} customer", " {count} kliendile"),
    "cmp.month.clients.few": (" to {count} customers", " {count} kliendile"),
    "cmp.month.clients.many": (" to {count} customers", " {count} kliendile"),
    # Report titles. Search uses the fixed catalogue entries.
    "cmp.sales.title": ("Sales by month", "Müük kuude kaupa"),
    "cmp.gp.title": ("Gross profit by month", "Müügikate"),
    "cmp.gp.question": (
        "Compare gross profit and margin with last year by month, customer, item group, item or salesperson.",
        "Võrdle müügikatet eelmise aastaga kuude, klientide, artikliklasside, artiklite või müügimeeste kaupa."),
    "cmp.purchases.title": ("Purchases by month", "Ostud kuude kaupa"),
    "cmp.stock.title": ("Stock without sales", "Müümata kaup laos"),
    "cmp.orders.title": ("Open sales orders against stock", "Müügitellimused ja laoseis"),
    "cmp.prices.title": ("Price list prices below cost", "Hinnakirja hinnad alla omahinna"),
    "cmp.customers.title": ("Customers without invoices", "Arveteta kliendid"),

    "cmp.column.item": ("Item", "Artikkel"),
    "cmp.column.name": ("Name", "Nimetus"),
    "cmp.column.unit": ("Unit", "Ühik"),
    "cmp.column.stock": ("In stock", "Laoseis"),
    "cmp.column.value": ("Value", "Väärtus"),
    "cmp.column.closed": ("Closed", "Suletud"),
    "cmp.column.month": ("Month", "Kuu"),
    "cmp.column.sales": ("Sales", "Müük"),
    "cmp.column.gp_cost": ("Cost", "Kulu ostuhinnas"),
    "cmp.column.profit": ("Gross profit", "Müügikate"),
    "cmp.column.margin": ("Margin %", "Kate %"),
    "cmp.column.last_profit": ("Gross profit last year", "Müügikate eelmisel aastal"),
    "cmp.column.last_margin": ("Margin % last year", "Kate % eelmisel aastal"),
    "cmp.column.profit_change": ("Change of gross profit", "Müügikatte muutus"),
    "cmp.column.purchases": ("Purchases", "Ostud"),
    "cmp.column.code": ("Code", "Kood"),
    "cmp.column.total": ("Total", "Kokku"),
    "cmp.column.last_month": ("Same month last year", "Sama kuu eelmisel aastal"),
    "cmp.column.last_period": ("Same period last year", "Sama periood eelmisel aastal"),
    "cmp.column.change": ("Change", "Muutus"),
    "cmp.column.change_percent": ("Change %", "Muutus %"),
    "cmp.month.negative": (
        "Change % is blank when last year's value was negative.",
        "Kui eelmise aasta väärtus oli negatiivne, jääb muutuse protsent tühjaks."),
    "cmp.column.deliver": ("To deliver", "Tarnida"),
    "cmp.column.unconfirmed": ("of it unconfirmed", "Sellest kinnitamata"),
    "cmp.column.short": ("Short now", "Puudu"),
    "cmp.column.on_order": ("On purchase orders", "Ostutellimustel"),
    "cmp.column.planned": ("of it on unconfirmed purchase orders", "Sellest kinnitamata ostutellimustel"),
    "cmp.column.buy": ("To buy", "Osta"),
    "cmp.column.orders": ("Orders short", "Puudujäägiga tellimused"),
    "cmp.column.warehouse": ("Warehouse", "Ladu"),
    "cmp.column.free": ("Free in other warehouses", "Teistes ladudes vaba"),
    "cmp.column.price_list": ("Price list", "Hinnakiri"),
    "cmp.column.customer": ("Customer", "Klient"),
    "cmp.column.price": ("Price", "Hind"),
    "cmp.column.cost": ("Cost price", "Omahind"),
    "cmp.column.difference": ("Difference", "Vahe"),
    "cmp.column.includes_vat": ("Price includes VAT", "Hind sisaldab käibemaksu"),
    "cmp.column.customer_name": ("Name", "Nimi"),
    "cmp.column.created": ("Created", "Loodud"),
    "cmp.column.unconfirmed_invoice": ("Unconfirmed invoice", "Kinnitamata arve"),
    "cmp.yes": ("yes", "jah"),
    "cmp.no": ("no", "ei"),
    "cmp.no_item": ("(no item)", "(artiklita)"),
    "cmp.none": ("(none)", "(puudub)"),

    # Most of these are read by the AI only, so the Estonian text is empty.
    "cmp.spec.per_warehouse": ("Set per_warehouse to yes or no.", "Pane per_warehouse väärtuseks yes või no."),
    "cmp.spec.warehouse": ("Give one warehouse code.", "Sisesta ühe lao kood."),
    "cmp.spec.date": ("Give {name} as YYYY-MM-DD.", ""),
    "cmp.spec.invalid": ("Invalid date for {name}.", ""),
    "cmp.spec.order": ("sStartDate must not be later than sEndDate.", ""),
    "cmp.spec.months": ("Choose at most 12 calendar months.", ""),
    "cmp.spec.by": ("Choose by from {choices}.", ""),
    "cmp.spec.previous": ("Set previous_year to yes or no.", ""),
    "cmp.spec.year": ("There is no previous year for this start date.", ""),
    "cmp.purchases.spec.date": ("Give {name} as YYYY-MM-DD.", "Sisesta {name} kujul YYYY-MM-DD."),
    "cmp.purchases.spec.invalid": ("Invalid date for {name}.", "Kontrolli kuupäeva väljal {name}."),
    "cmp.purchases.spec.order": (
        "sStartDate must not be later than sEndDate.",
        "Alguskuupäev ei tohi olla lõppkuupäevast hilisem."),
    "cmp.purchases.spec.months": ("Choose at most 12 calendar months.", "Vali kuni 12 kalendrikuud."),
    "cmp.purchases.spec.by": ("Choose by from {choices}.", "Vali väljale by üks väärtus loendist {choices}."),
    "cmp.purchases.spec.previous": ("Set previous_year to yes or no.", "Vali väljale previous_year väärtus yes või no."),
    "cmp.purchases.spec.year": (
        "There is no previous year for this start date.",
        "Selle alguskuupäeva puhul ei ole eelmist aastat."),

    "cmp.advice.omit": ("Omit last year (previous_year: no).", "Jäta eelmine aasta välja (previous_year: no)."),
    "cmp.advice.shorten_or_omit": (
        "Try a shorter period or omit last year (previous_year: no).",
        "Vali lühem periood või jäta eelmine aasta välja (previous_year: no)."),
    "cmp.advice.shorten": ("Try a shorter period.", "Vali lühem periood."),
    "cmp.advice.month": ("Compare by month (by: month).", "Vali võrdlus kuude kaupa (by: month)."),
    "cmp.advice.item": ("Choose one item (f1).", "Vali üks artikkel (f1)."),
    "cmp.advice.price_list": ("Choose one price list (f1).", "Vali üks hinnakiri (f1)."),
    "cmp.limit.lines.one": (
        "{reg}{at} has more than {count} lines. Do not retry.",
        "Registris {reg}{at} on üle {count} rida. Ära korda sama päringut."),
    "cmp.limit.lines.few": (
        "{reg}{at} has more than {count} lines. Do not retry.",
        "Registris {reg}{at} on üle {count} rida. Ära korda sama päringut."),
    "cmp.limit.lines.many": (
        "{reg}{at} has more than {count} lines. Do not retry.",
        "Registris {reg}{at} on üle {count} rida. Ära korda sama päringut."),
    "cmp.limit.records.one": (
        "{reg}{at} has more than {count} records. Do not retry.",
        "Registris {reg}{at} on üle {count} kirje. Ära korda sama päringut."),
    "cmp.limit.records.few": (
        "{reg}{at} has more than {count} records. Do not retry.",
        "Registris {reg}{at} on üle {count} kirje. Ära korda sama päringut."),
    "cmp.limit.records.many": (
        "{reg}{at} has more than {count} records. Do not retry.",
        "Registris {reg}{at} on üle {count} kirje. Ära korda sama päringut."),
    "cmp.timeout": (
        "Time ran out reading {reg}. This is too much for one answer here.",
        "Registri {reg} lugemisel sai aeg otsa. Ühe vastuse jaoks on andmeid liiga palju."),
    "cmp.slow": (
        "Books answered too slowly this time. Try once more later.",
        "Books vastas seekord liiga aeglaselt. Proovi hiljem veel üks kord."),
    "cmp.incomplete.one": (
        "Could not finish reading {reg}{at}. Read {count} records.",
        "Registri {reg} lugemine jäi pooleli{at}. Loetud kirjeid: {count}."),
    "cmp.incomplete.few": (
        "Could not finish reading {reg}{at}. Read {count} records.",
        "Registri {reg} lugemine jäi pooleli{at}. Loetud kirjeid: {count}."),
    "cmp.incomplete.many": (
        "Could not finish reading {reg}{at}. Read {count} records.",
        "Registri {reg} lugemine jäi pooleli{at}. Loetud kirjeid: {count}."),
    "cmp.no_rows": ("No rows match the filter.", "Filtrile ei vasta ükski rida."),
    "cmp.filtered": ("The sentences describe the whole answer. The filter changes only the rows and the totals.",
                     "Laused kirjeldavad kogu vastust. Filter muudab ainult ridu ja kogusummasid."),
    "cmp.groups.one": ("Showing {count} of {total}. Narrow the selection to see more.", "Näitan {count} rühma {total}."),
    "cmp.groups.few": ("Showing {count} of {total}. Narrow the selection to see more.", "Näitan {count} rühma {total}."),
    "cmp.groups.many": ("Showing {count} of {total}. Narrow the selection to see more.", "Näitan {count} rühma {total}."),
    "cmp.groups.total.one": ("{count} groups", "{count} rühmast"),
    "cmp.groups.total.few": ("{count} groups", "{count} rühmast"),
    "cmp.groups.total.many": ("{count} groups", "{count} rühmast"),
    "cmp.budget.one": (
        "returned {count} of the {total}: more would pass {limit}, about what an AI client accepts in one answer. Totals and groups cover all of them; narrow with where or select to see the rest.",
        "Vastuse pikkus on piiratud {limit}. Näitan {count} rida {total}. Summad ja rühmad hõlmavad kõiki filtrile vastavaid ridu."),
    "cmp.budget.few": (
        "returned {count} of the {total}: more would pass {limit}, about what an AI client accepts in one answer. Totals and groups cover all of them; narrow with where or select to see the rest.",
        "Vastuse pikkus on piiratud {limit}. Näitan {count} rida {total}. Summad ja rühmad hõlmavad kõiki filtrile vastavaid ridu."),
    "cmp.budget.many": (
        "returned {count} of the {total}: more would pass {limit}, about what an AI client accepts in one answer. Totals and groups cover all of them; narrow with where or select to see the rest.",
        "Vastuse pikkus on piiratud {limit}. Näitan {count} rida {total}. Summad ja rühmad hõlmavad kõiki filtrile vastavaid ridu."),
    "cmp.budget.limit.one": ("{count} characters", "{count} märgiga"),
    "cmp.budget.limit.few": ("{count} characters", "{count} märgiga"),
    "cmp.budget.limit.many": ("{count} characters", "{count} märgiga"),
    "cmp.budget.total.one": ("{count} matching rows", "{count} reast"),
    "cmp.budget.total.few": ("{count} matching rows", "{count} reast"),
    "cmp.budget.total.many": ("{count} matching rows", "{count} reast"),

    "cmp.stock.unavailable": (
        "The Stock List was unavailable. Only quantities are shown, without stock value.",
        "Laoseisu aruannet ei saanud kasutada. Näitan koguseid ilma laoväärtuseta."),
    "cmp.stock.unknown.one": (
        "The value of {count} item is unknown and not in the total.",
        "Laoväärtust ei õnnestunud kindlaks teha: {count}. Need artiklid on kogusummast väljas."),
    "cmp.stock.unknown.few": (
        "The value of {count} items is unknown and not in the total.",
        "Laoväärtust ei õnnestunud kindlaks teha: {count}. Need artiklid on kogusummast väljas."),
    "cmp.stock.unknown.many": (
        "The value of {count} items is unknown and not in the total.",
        "Laoväärtust ei õnnestunud kindlaks teha: {count}. Need artiklid on kogusummast väljas."),
    "cmp.stock.empty": (
        "No item with positive stock was unsold in the period.",
        "Laos ei ole ühtegi artiklit, mida sel perioodil ei müüdud."),
    "cmp.stock.current": ("Stock and value as of now.", "Laoseis ja laoväärtus praeguse seisuga."),
    "cmp.stock.currency": ("The base currency is {currency}.", "Baasvaluuta on {currency}."),
    "cmp.stock.excluded.one": (
        "Closed items are included. Excluded {count} item with negative stock and {sold}.",
        "Arvestasin ka suletud artikleid. Negatiivse laoseisuga artikleid jäi välja {count}, {sold}."),
    "cmp.stock.excluded.few": (
        "Closed items are included. Excluded {count} items with negative stock and {sold}.",
        "Arvestasin ka suletud artikleid. Negatiivse laoseisuga artikleid jäi välja {count}, {sold}."),
    "cmp.stock.excluded.many": (
        "Closed items are included. Excluded {count} items with negative stock and {sold}.",
        "Arvestasin ka suletud artikleid. Negatiivse laoseisuga artikleid jäi välja {count}, {sold}."),
    "cmp.stock.sold.one": ("{count} sold item", "müüdud artikleid {count}"),
    "cmp.stock.sold.few": ("{count} sold items", "müüdud artikleid {count}"),
    "cmp.stock.sold.many": ("{count} sold items", "müüdud artikleid {count}"),
    "cmp.stock.sale": (
        "A positive quantity on a confirmed, valid invoice in the period counts as a sale. A credit note is not a sale and does not undo one.",
        "Artikkel läks müüduna arvesse, kui selle kogus oli perioodi kinnitatud ja tühistamata arvel positiivne. Kreeditarve ei ole müük ega tühista tehtud müüki."),

    "cmp.sales.cutoff": (
        "The period is unfinished. Last year's sales are included only through {cutoff}.",
        "Periood kestab veel. Eelmise aasta müük on arvestatud kuni {cutoff}."),
    "cmp.purchases.cutoff": (
        "The period is unfinished. Last year's purchases are included only through {cutoff}.",
        "Periood kestab veel. Eelmise aasta ostud on arvestatud kuni {cutoff}."),
    "cmp.sales.empty": ("No sales matched the selection.", "Valikule vastavat müüki ei olnud."),
    "cmp.purchases.empty": ("No purchases matched the selection.", "Valikule vastavaid oste ei olnud."),
    "cmp.sales.basis": (
        "Sales exclude VAT and use the base currency{label}. Counted confirmed, valid invoices and cash notes by invoice date. Credit notes were subtracted.",
        "Müük on käibemaksuta baasvaluutas{label}. Arvestasin arve kuupäeva järgi kinnitatud ja tühistamata müügiarveid ning sularahaarveid. Lahutasin kreeditarved."),
    "cmp.sales.summary.one": (
        "Left out {count} unconfirmed invoice in the period.",
        "Kinnitamata arveid jäi perioodil välja {count}."),
    "cmp.sales.summary.few": (
        "Left out {count} unconfirmed invoices in the period.",
        "Kinnitamata arveid jäi perioodil välja {count}."),
    "cmp.sales.summary.many": (
        "Left out {count} unconfirmed invoices in the period.",
        "Kinnitamata arveid jäi perioodil välja {count}."),
    "cmp.sales.shared": (
        "A shared sale appears on a separate line with all its salesperson codes.",
        "Mitme müügimehe ühine müük on eraldi real."),
    "cmp.gp.no_sum": ("You cannot add up percentages.", "Protsente ei saa kokku liita."),
    "cmp.gp.unverified": (
        "Books returned no field listing and no {field} values. I cannot tell whether gross profit is zero or the field is unavailable.",
        "Books ei tagastanud väljade loendit ega välja {field} väärtusi. Ei saa kindlaks teha, kas müügikate on null või väli puudub."),
    "cmp.gp.basis": (
        "The cost is the item card's cost price on the day of the invoice, not the stock (FIFO) cost in the ledger. Books' report GP, Invoices gives the same figures with these choices: confirmed only; normal, cash and credit notes; cost Cost Price.",
        "Müügikate on arvutatud artiklikaardi ostuhinna järgi, mis kehtis arve koostamise päeval, mitte laokulu (FIFO) järgi. Aruanne „Arvete müügikate“ annab samad summad valikutega: ainult kinnitatud; tavalised, sularaha- ja kreeditarved; alus Ostuhind."),
    "cmp.gp.cost": (
        "Freight and rows without an item are in sales but add no profit, so they lower the margin %. An item without a cost price shows 100 %.",
        "Transpordikulu ja artiklita read lähevad müügi sisse, kuid katet ei lisa, seega langetavad need katte protsenti. Ostuhinnata artikli kate on 100 %."),
    "cmp.gp.summary.one": (
        "Left out {count} unconfirmed invoice in the period, net {net}.",
        "Perioodil jäi välja {count} kinnitamata arve summas {net} käibemaksuta."),
    "cmp.gp.summary.few": (
        "Left out {count} unconfirmed invoices in the period, net {net}.",
        "Perioodil jäi välja {count} kinnitamata arvet kogusummas {net} käibemaksuta."),
    "cmp.gp.summary.many": (
        "Left out {count} unconfirmed invoices in the period, net {net}.",
        "Perioodil jäi välja {count} kinnitamata arvet kogusummas {net} käibemaksuta."),
    "cmp.gp.shared": (
        "Each shared sale that includes this salesperson counts in full.",
        "Selle müügimehe osalusel tehtud ühismüük läheb arvesse täies summas."),
    "cmp.gp.no_cost.single": (
        "1 of 1 invoice has no cost, net {net}.",
        "Ainsal arvel puudub kulu. Arve summa käibemaksuta on {net}."),
    "cmp.gp.no_cost.one": (
        "{count} of {total} invoices has no cost, net {net}.",
        "{total} arvest puudub kulu {count} arvel. Selle summa käibemaksuta on {net}."),
    "cmp.gp.no_cost.few": (
        "{count} of {total} invoices have no cost, net {net}.",
        "{total} arvest puudub kulu {count} arvel. Nende kogusumma käibemaksuta on {net}."),
    "cmp.gp.no_cost.many": (
        "{count} of {total} invoices have no cost, net {net}.",
        "{total} arvest puudub kulu {count} arvel. Nende kogusumma käibemaksuta on {net}."),
    "cmp.gp.all_no_cost": ("The margin cannot be judged.", "Katte protsenti ei saa hinnata."),
    "cmp.gp.missing.one": (
        "This period has {count} row without a cost price. Net sales on that row total {net}.",
        "Sel perioodil oli ostuhinnata ridu {count}. Nende müük käibemaksuta oli {net}."),
    "cmp.gp.missing.few": (
        "This period has {count} rows without a cost price. Net sales on those rows total {net}.",
        "Sel perioodil oli ostuhinnata ridu {count}. Nende müük käibemaksuta oli {net}."),
    "cmp.gp.missing.many": (
        "This period has {count} rows without a cost price. Net sales on those rows total {net}.",
        "Sel perioodil oli ostuhinnata ridu {count}. Nende müük käibemaksuta oli {net}."),
    "cmp.gp.split": (
        "A structured item split into components shows a 100 % margin. Its cost appears on the component rows as negative profit. Read these rows together.",
        "Komponentideks jagatud struktuurartikli kate on 100 %. Kulu kajastub komponentide ridadel negatiivse müügikattena. Vaata neid ridu koos."),
    "cmp.gp.fifo": (
        'FIFO cost per invoice (choice Queued Cost). By month it differs from the cost account when delivery and invoice are in different months. For {start} to {end}, use run_report(id="SL/gp-invoices", spec) one month at a time. Start with sStartDate={start}, sEndDate={first_end}, flags[11]=1, flags[1]=0, flags[5]=1. For services and undelivered invoices this report shows a 100 % margin.',
        'FIFO kulu arve kohta (valik Kulujärjekord). Kui lähetus ja arve on eri kuudel, erineb kuu kulu kulukonto summast. Perioodi {start} kuni {end} kohta käivita run_report(id="SL/gp-invoices", spec) ühe kuu kaupa. Alusta seadetega sStartDate={start}, sEndDate={first_end}, flags[11]=1, flags[1]=0, flags[5]=1. Teenuste ja lähetamata kauba arvete puhul näitab see aruanne katteks 100 %.'),
    "cmp.purchases.currency": ("Amounts are in the base currency ({base}).", "Summad on baasvaluutas ({base})."),
    "cmp.purchases.unknown": ("The base currency is unknown.", "Baasvaluuta on teadmata."),
    "cmp.purchases.basis": (
        "Purchases exclude VAT. {currency} Counted confirmed, valid purchase invoices by transaction date. Credit notes were subtracted.",
        "Ostud on käibemaksuta. {currency} Arvestasin kinnitatud ja tühistamata ostuarveid kande kuupäeva järgi. Lahutasin kreeditarved."),
    "cmp.purchases.summary.one": (
        "Left out {count} unconfirmed invoice in the period.",
        "Kinnitamata arveid jäi perioodil välja {count}."),
    "cmp.purchases.summary.few": (
        "Left out {count} unconfirmed invoices in the period.",
        "Kinnitamata arveid jäi perioodil välja {count}."),
    "cmp.purchases.summary.many": (
        "Left out {count} unconfirmed invoices in the period.",
        "Kinnitamata arveid jäi perioodil välja {count}."),
    "cmp.purchases.excluded": (
        "Goods received but not yet invoiced, and costs without a purchase invoice, are excluded.",
        "Välja jäi saabunud kaup, mille kohta pole veel arvet, ja kulud, millel pole ostuarvet."),
    "cmp.purchases.rates": (
        "Converted amounts with a currency and a rate. Kept amounts without a rate as they were.",
        "Kui arvel oli valuuta ja kurss, teisendasin summa. Kursita summad jäid muutmata."),
    "cmp.purchases.missing.one": (
        "Left out {count} invoice with a missing exchange rate.",
        "Puuduva valuutakursi tõttu jäi välja {count} arve."),
    "cmp.purchases.missing.few": (
        "Left out {count} invoices with a missing exchange rate.",
        "Puuduva valuutakursi tõttu jäi välja {count} arvet."),
    "cmp.purchases.missing.many": (
        "Left out {count} invoices with a missing exchange rate.",
        "Puuduva valuutakursi tõttu jäi välja {count} arvet."),
    "cmp.purchases.other.one": ("Left out {count} row of other types.", "Jätsin välja {count} muud tüüpi rida."),
    "cmp.purchases.other.few": ("Left out {count} rows of other types.", "Jätsin välja {count} muud tüüpi rida."),
    "cmp.purchases.other.many": ("Left out {count} rows of other types.", "Jätsin välja {count} muud tüüpi rida."),

    "cmp.orders.more.one": ("{numbers} and {count} more", "{numbers} ja veel {count}"),
    "cmp.orders.more.few": ("{numbers} and {count} more", "{numbers} ja veel {count}"),
    "cmp.orders.more.many": ("{numbers} and {count} more", "{numbers} ja veel {count}"),
    "cmp.orders.checked.one": ("Checked {count} item on {orders}.", "Kontrollisin {count} artiklit {orders}."),
    "cmp.orders.checked.few": ("Checked {count} items on {orders}.", "Kontrollisin {count} artiklit {orders}."),
    "cmp.orders.checked.many": ("Checked {count} items on {orders}.", "Kontrollisin {count} artiklit {orders}."),
    "cmp.orders.open.one": ("{count} open sales order", "{count} avatud müügitellimusel"),
    "cmp.orders.open.few": ("{count} open sales orders", "{count} avatud müügitellimusel"),
    "cmp.orders.open.many": ("{count} open sales orders", "{count} avatud müügitellimusel"),
    "cmp.orders.covered": ("No open order is short.", "Ühelgi avatud müügitellimusel ei ole puudujääki."),
    "cmp.orders.covered_item": (
        "No open order is short of item {code}.",
        "Artiklit {code} on kõigi avatud müügitellimuste jaoks piisavalt."),
    "cmp.orders.covered_warehouse": (
        "No open order is short in warehouse {warehouse}.",
        "Laos {warehouse} ei ole ühelgi avatud müügitellimusel puudujääki."),
    "cmp.orders.covered_both": (
        "No open order is short of item {code} in warehouse {warehouse}.",
        "Laos {warehouse} ei ole ühelgi avatud müügitellimusel artikli {code} osas puudujääki."),
    "cmp.orders.enough.one": (
        "Left out {count} item with enough stock and {excluded}.",
        "Piisava laoseisuga artikleid jäi välja {count}. {excluded}."),
    "cmp.orders.enough.few": (
        "Left out {count} items with enough stock and {excluded}.",
        "Piisava laoseisuga artikleid jäi välja {count}. {excluded}."),
    "cmp.orders.enough.many": (
        "Left out {count} items with enough stock and {excluded}.",
        "Piisava laoseisuga artikleid jäi välja {count}. {excluded}."),
    "cmp.orders.enough_split.one": (
        "Left out {count} item and warehouse combination with enough stock and {excluded}.",
        "Piisava laoseisu tõttu jäi välja {count} rida. {excluded}."),
    "cmp.orders.enough_split.few": (
        "Left out {count} item and warehouse combinations with enough stock and {excluded}.",
        "Piisava laoseisu tõttu jäi välja {count} rida. {excluded}."),
    "cmp.orders.enough_split.many": (
        "Left out {count} item and warehouse combinations with enough stock and {excluded}.",
        "Piisava laoseisu tõttu jäi välja {count} rida. {excluded}."),
    "cmp.orders.excluded.one": ("{count} non-stocked item", "Lisaks jäi välja {count} artiklit, mis ei ole laoartiklid"),
    "cmp.orders.excluded.few": ("{count} non-stocked items", "Lisaks jäi välja {count} artiklit, mis ei ole laoartiklid"),
    "cmp.orders.excluded.many": ("{count} non-stocked items", "Lisaks jäi välja {count} artiklit, mis ei ole laoartiklid"),
    "cmp.orders.priority": (
        "Unconfirmed sales orders count. Stock goes first to an order marked as reserved, then to the earliest planned date. An order without that date counts by its order date. An order of a customer on hold or closed comes last. To buy excludes quantities still due on open purchase orders.",
        "Arvestasin ka kinnitamata müügitellimusi. Esimesena saab kauba reserveeritud tellimus, seejärel varaseima planeeritud kuupäevaga tellimus. Kui seda kuupäeva pole, loeb tellimuse kuupäev. Ootel või suletud kliendi tellimus on viimane. Ostuvajadusest lahutasin avatud ostutellimuste saabumata kogused."),
    "cmp.orders.reservations": (
        "The stock here includes reserved goods. To take reservations into account, ask what can be delivered today.",
        "Laoseis sisaldab siin ka reserveeritud kaupa. Kui soovid reserveeringuid arvestada, küsi, mida saab täna välja saata."),
    "cmp.orders.main.one": (
        "Assigned {count} sales order line and {purchases} without a warehouse to main warehouse {main}.",
        "Kui tellimusel ja real ladu puudus, kasutasin pealadu {main}. Selliseid ridu oli müügitellimustel {count} ja {purchases}."),
    "cmp.orders.main.few": (
        "Assigned {count} sales order lines and {purchases} without a warehouse to main warehouse {main}.",
        "Kui tellimusel ja real ladu puudus, kasutasin pealadu {main}. Selliseid ridu oli müügitellimustel {count} ja {purchases}."),
    "cmp.orders.main.many": (
        "Assigned {count} sales order lines and {purchases} without a warehouse to main warehouse {main}.",
        "Kui tellimusel ja real ladu puudus, kasutasin pealadu {main}. Selliseid ridu oli müügitellimustel {count} ja {purchases}."),
    "cmp.orders.no_main.one": (
        "No main warehouse is set. {count} sales order line and {purchases} have no warehouse. Counted zero stock for them.",
        "Pealadu on määramata. Laota ridu on müügitellimustel {count} ja {purchases}. Nende laoseis on 0."),
    "cmp.orders.no_main.few": (
        "No main warehouse is set. {count} sales order lines and {purchases} have no warehouse. Counted zero stock for them.",
        "Pealadu on määramata. Laota ridu on müügitellimustel {count} ja {purchases}. Nende laoseis on 0."),
    "cmp.orders.no_main.many": (
        "No main warehouse is set. {count} sales order lines and {purchases} have no warehouse. Counted zero stock for them.",
        "Pealadu on määramata. Laota ridu on müügitellimustel {count} ja {purchases}. Nende laoseis on 0."),
    "cmp.orders.purchase_lines.one": ("{count} purchase order line", "ostutellimustel {count}"),
    "cmp.orders.purchase_lines.few": ("{count} purchase order lines", "ostutellimustel {count}"),
    "cmp.orders.purchase_lines.many": ("{count} purchase order lines", "ostutellimustel {count}"),
    "cmp.orders.move": (
        "A stock move from another warehouse may cover the shortage.",
        "Puudujäägi katmiseks võib piisata kauba toomisest teisest laost."),
    "cmp.orders.no_sum": (
        "Do not add up free stock. The same goods can appear on several rows.",
        "Vaba laoseisu ei tohi kokku liita. Sama kaup võib olla mitmel real."),
    "cmp.orders.varieties": (
        "Some order lines specify a variety. Stock combines all varieties of each item.",
        "Tellimusel on teisendiga artikkel. Laoseis hõlmab kõiki artikli teisendeid."),

    "cmp.prices.basis": (
        "Compared prices, including customer prices, with the cost price on the item card.",
        "Võrdlesin hindu, ka kliendipõhiseid, artiklikaardi omahinnaga."),
    "cmp.prices.excluded": ("Price rows left out: {reasons}.", "Välja jäänud hinnaread: {reasons}."),
    "cmp.prices.separator": ("; ", "; "),
    "cmp.prices.higher.one": ("{count} at or above cost", "{count} (hind on omahinnaga võrdne või kõrgem)"),
    "cmp.prices.higher.few": ("{count} at or above cost", "{count} (hind on omahinnaga võrdne või kõrgem)"),
    "cmp.prices.higher.many": ("{count} at or above cost", "{count} (hind on omahinnaga võrdne või kõrgem)"),
    "cmp.prices.zero.one": ("{count} without a price above zero", "{count} (hind puudub, on null või negatiivne)"),
    "cmp.prices.zero.few": ("{count} without a price above zero", "{count} (hind puudub, on null või negatiivne)"),
    "cmp.prices.zero.many": ("{count} without a price above zero", "{count} (hind puudub, on null või negatiivne)"),
    "cmp.prices.cost.one": ("{count} whose item has no cost price", "{count} (artiklil puudub omahind)"),
    "cmp.prices.cost.few": ("{count} whose item has no cost price", "{count} (artiklil puudub omahind)"),
    "cmp.prices.cost.many": ("{count} whose item has no cost price", "{count} (artiklil puudub omahind)"),
    "cmp.prices.inactive.one": (
        "{count} from lists that ended or have not started",
        "{count} (hinnakiri on aegunud või pole veel jõustunud)"),
    "cmp.prices.inactive.few": (
        "{count} from lists that ended or have not started",
        "{count} (hinnakiri on aegunud või pole veel jõustunud)"),
    "cmp.prices.inactive.many": (
        "{count} from lists that ended or have not started",
        "{count} (hinnakiri on aegunud või pole veel jõustunud)"),
    "cmp.prices.unknown.one": ("{count} from unknown price lists", "{count} (hinnakirja ei ole olemas)"),
    "cmp.prices.unknown.few": ("{count} from unknown price lists", "{count} (hinnakirja ei ole olemas)"),
    "cmp.prices.unknown.many": ("{count} from unknown price lists", "{count} (hinnakirja ei ole olemas)"),
    "cmp.prices.vat.one": (
        "{count} price with VAT is not below cost as it stands, but may be without VAT ({names}).",
        "Käibemaksuga hindu, mis ei ole sellisena alla omahinna, kuid käibemaksuta võivad olla: {count} ({names})."),
    "cmp.prices.vat.few": (
        "{count} prices with VAT are not below cost as they stand, but may be without VAT ({names}).",
        "Käibemaksuga hindu, mis ei ole sellisena alla omahinna, kuid käibemaksuta võivad olla: {count} ({names})."),
    "cmp.prices.vat.many": (
        "{count} prices with VAT are not below cost as they stand, but may be without VAT ({names}).",
        "Käibemaksuga hindu, mis ei ole sellisena alla omahinna, kuid käibemaksuta võivad olla: {count} ({names})."),
    "cmp.prices.foreign.one": (
        "Excluded {count} row in another currency ({names}).",
        "Jätsin välja {count} rida muus valuutas ({names})."),
    "cmp.prices.foreign.few": (
        "Excluded {count} rows in another currency ({names}).",
        "Jätsin välja {count} rida muus valuutas ({names})."),
    "cmp.prices.foreign.many": (
        "Excluded {count} rows in another currency ({names}).",
        "Jätsin välja {count} rida muus valuutas ({names})."),
    "cmp.prices.no_base.one": (
        "Could not read the base currency. Excluded {count} row from lists with a currency ({names}).",
        "Baasvaluutat ei õnnestunud lugeda. Jätsin välja {count} rida, mille hinnakirjal on valuuta ({names})."),
    "cmp.prices.no_base.few": (
        "Could not read the base currency. Excluded {count} rows from lists with a currency ({names}).",
        "Baasvaluutat ei õnnestunud lugeda. Jätsin välja {count} rida, mille hinnakirjal on valuuta ({names})."),
    "cmp.prices.no_base.many": (
        "Could not read the base currency. Excluded {count} rows from lists with a currency ({names}).",
        "Baasvaluutat ei õnnestunud lugeda. Jätsin välja {count} rida, mille hinnakirjal on valuuta ({names})."),
    "cmp.prices.empty": ("No comparable price is below cost.", "Ükski võrreldav hind ei ole alla omahinna."),

    "cmp.customers.checked.one": ("Checked {count} active customer.", "Kontrollisin {count} aktiivset klienti."),
    "cmp.customers.checked.few": ("Checked {count} active customers.", "Kontrollisin {count} aktiivset klienti."),
    "cmp.customers.checked.many": ("Checked {count} active customers.", "Kontrollisin {count} aktiivset klienti."),
    "cmp.customers.confirmed.one": (
        "Excluded {count} with a confirmed, valid invoice in the period.",
        "Perioodil oli {count} kliendil kinnitatud ja tühistamata arve."),
    "cmp.customers.confirmed.few": (
        "Excluded {count} with a confirmed, valid invoice in the period.",
        "Perioodil oli {count} kliendil kinnitatud ja tühistamata arve."),
    "cmp.customers.confirmed.many": (
        "Excluded {count} with a confirmed, valid invoice in the period.",
        "Perioodil oli {count} kliendil kinnitatud ja tühistamata arve."),
    "cmp.customers.removed.one": (
        "Excluded {count} customer with activities in the period.",
        "Jätsin välja {count} klienti, kellel oli perioodil tegevus."),
    "cmp.customers.removed.few": (
        "Excluded {count} customers with activities in the period.",
        "Jätsin välja {count} klienti, kellel oli perioodil tegevus."),
    "cmp.customers.removed.many": (
        "Excluded {count} customers with activities in the period.",
        "Jätsin välja {count} klienti, kellel oli perioodil tegevus."),
    "cmp.customers.blank.one": ("{count} activity had no customer code.", "Kliendikoodita tegevusi oli {count}."),
    "cmp.customers.blank.few": ("{count} activities had no customer code.", "Kliendikoodita tegevusi oli {count}."),
    "cmp.customers.blank.many": ("{count} activities had no customer code.", "Kliendikoodita tegevusi oli {count}."),
    "cmp.customers.empty": ("No active customer meets the conditions.", "Ükski aktiivne klient ei vasta tingimustele."),
    "cmp.customers.listed.one": (
        "Of the {count} listed, {unconfirmed}; {none}.",
        "Nimekirjas on {count} klient. Neist {unconfirmed} ja {none}."),
    "cmp.customers.listed.few": (
        "Of the {count} listed, {unconfirmed}; {none}.",
        "Nimekirjas on {count} klienti. Neist {unconfirmed} ja {none}."),
    "cmp.customers.listed.many": (
        "Of the {count} listed, {unconfirmed}; {none}.",
        "Nimekirjas on {count} klienti. Neist {unconfirmed} ja {none}."),
    "cmp.customers.unconfirmed.one": (
        "{count} has an unconfirmed invoice in the period",
        "{count} kliendil on perioodil kinnitamata arve"),
    "cmp.customers.unconfirmed.few": (
        "{count} have an unconfirmed invoice in the period",
        "{count} kliendil on perioodil kinnitamata arve"),
    "cmp.customers.unconfirmed.many": (
        "{count} have an unconfirmed invoice in the period",
        "{count} kliendil on perioodil kinnitamata arve"),
    "cmp.customers.none.one": ("{count} has no invoice at all", "{count} kliendil pole ühtegi arvet"),
    "cmp.customers.none.few": ("{count} have no invoice at all", "{count} kliendil pole ühtegi arvet"),
    "cmp.customers.none.many": ("{count} have no invoice at all", "{count} kliendil pole ühtegi arvet"),

    # Excel only. The run card keeps its original bilingual labels.
    "cmp.excel.by": ("Group by", "Rühmitus"),
    "cmp.excel.previous_year": ("Compare with last year (default yes)", "Võrdle eelmise aastaga (vaikimisi jah)"),
    "cmp.excel.f1": ("One code for the selected grouping", "Üks valitud rühma kood"),
    "cmp.excel.item_code": ("Item code", "Artikli kood"),
    "cmp.excel.price_list": ("Price list code", "Hinnakirja kood"),
    "cmp.excel.per_warehouse": ("By warehouse (default no)", "Ladude kaupa (vaikimisi ei)"),
    "cmp.excel.warehouse": ("One warehouse code (implies per_warehouse)", "Ühe lao kood (lülitab sisse valiku per_warehouse)"),
    "cmp.excel.activities": ("Also exclude customers with activities", "Jäta välja ka tegevustega kliendid"),
    "cmp.excel.supplier": ("Supplier", "Tarnija"),
    "cmp.excel.item_group": ("Item group", "Artikliklass"),
    "cmp.excel.account": ("Cost account", "Kulukonto"),
    "cmp.excel.salesperson": ("Salesperson", "Müügimees"),
    "cmp.cards.title": ("Gaps on item and customer cards", "Puudused artikli- ja kliendikaartidel"),
    "cmp.cards.question": ("Which item cards lack data or have duplicate barcodes? "
                           "Which customers have missing or duplicate registration or VAT numbers?",
                           "Millistel artiklikaartidel on andmed puudu või vöötkood kordub? "
                           "Millistel klientidel puudub või kordub registrikood või KMKR number?"),
    "cmp.cards.spec.kind": ("Cards to check (all, items, or customers)",
                            "Kontrollitavad kaardid (kõik, artiklid või kliendid)"),
    "cmp.cards.spec.months": ("Months to check (default 12)", "Kontrollitavate kuude arv (vaikimisi 12)"),
    "cmp.cards.kind.all": ("All", "Kõik"),
    "cmp.cards.kind.items": ("Items", "Artiklid"),
    "cmp.cards.kind.customers": ("Customers", "Kliendid"),
    "cmp.cards.bad_kind": ("Set kind to all, items or customers.", "Vali kind väärtuseks all, items või customers."),
    "cmp.cards.bad_months": ("Give months as a positive whole number.", "Sisesta kuude arv positiivse täisarvuna."),
    "cmp.cards.gap": ("Gap", "Puudus"),
    "cmp.cards.code": ("Code", "Kood"),
    "cmp.cards.card_name": ("Name", "Nimi"),
    "cmp.cards.why": ("Why it matters", "Miks see on oluline"),
    "cmp.cards.documents": ("Documents", "Dokumente"),
    "cmp.cards.commodity": ("Missing commodity code", "EKN kood puudub"),
    "cmp.cards.why.commodity": ("The Intrastat report has no goods code for this item.",
                                "Sellel artiklil puudub Intrastati aruandes kaubakood."),
    "cmp.cards.weight": ("Missing weight", "Kaal puudub"),
    "cmp.cards.why.weight": ("The Intrastat report shows zero net mass for this item.",
                             "Intrastati aruandes on selle artikli netomass null."),
    "cmp.cards.barcode": ("Duplicate barcode", "Korduv vöötkood"),
    "cmp.cards.why.barcode": ("A scan finds only one of them.", "Skannimisel leiab Books neist ainult ühe."),
    "cmp.cards.same_as": ("Same as {codes}.", "Sama mis {codes}."),
    "cmp.cards.shared.barcode": ("Barcode {value} is also on {codes}.",
                                 "Vöötkood {value} on ka siin: {codes}."),
    "cmp.cards.shared.double_registration": ("Registration number {value} is also on {codes}.",
                                             "Registrikood {value} on ka siin: {codes}."),
    "cmp.cards.shared.double_vat": ("VAT number {value} is also on {codes}.",
                                    "KMKR-number {value} on ka siin: {codes}."),
    "cmp.cards.cost": ("Missing cost price", "Omahind puudub"),
    "cmp.cards.why.cost": ("Gross profit shows the whole sales price as profit.",
                           "Brutokasumi arvestuses läheb kogu müügihind kasumina arvesse."),
    "cmp.cards.group": ("Missing item group", "Artikliklass puudub"),
    "cmp.cards.why.group": ("Your Books settings require an item group.", "Booksi seadistuses on artikliklass kohustuslik."),
    "cmp.cards.registration": ("Missing registration number", "Registrikood puudub"),
    "cmp.cards.why.registration": ("The invoice list of the VAT return and e-invoices identify the customer by it.",
                                   "Käibedeklaratsiooni lisa ja e-arved tuvastavad kliendi registrikoodi järgi."),
    "cmp.cards.vat": ("Missing VAT number", "KMKR number puudub"),
    "cmp.cards.why.vat": ("An EU invoice with zero VAT must show the buyer's VAT number.",
                          "Nullmääraga ELi arvel peab olema ostja KMKR number."),
    "cmp.cards.term": ("Missing payment term", "Maksetingimus puudub"),
    "cmp.cards.why.term": ("Books requires a payment term on the invoice.", "Books nõuab arvel maksetingimust."),
    "cmp.cards.address": ("Missing address", "Aadress puudub"),
    "cmp.cards.why.address": ("The invoice must show the buyer's address. It may have been entered on the invoice.",
                              "Arvel peab olema ostja aadress. Aadress võis olla sisestatud arvele."),
    "cmp.cards.double_registration": ("Duplicate registration number", "Korduv registrikood"),
    "cmp.cards.double_vat": ("Duplicate VAT number", "Korduv KMKR number"),
    "cmp.cards.why.double_registration": ("Debt, credit limit and history can be split between the cards.",
                                          "Võlg, krediidilimiit ja ajalugu võivad kaartide vahel jaguneda."),
    "cmp.cards.why.double_vat": ("Debt, credit limit and history can be split between the cards.",
                                 "Võlg, krediidilimiit ja ajalugu võivad kaartide vahel jaguneda."),
    "cmp.cards.name": ("Cards with the same name", "Sama nimega kaardid"),
    "cmp.cards.why.name": ("Check whether stock and sales are split between these cards.",
                           "Kontrolli, kas laoseis ja müük jagunevad nende kaartide vahel."),
    "cmp.cards.summary": ("Checked {cards} cards from documents dated {start} to {end}. Found {gaps} gaps.",
                          "Kontrollisin {cards} kaarti perioodi {start}–{end} dokumentidelt. Leidsin {gaps} puudust."),
    "cmp.cards.partial": ("Checked {cards} cards from {start} to {end} and found {gaps} gaps so far. Some checks are incomplete.",
                          "Kontrollisin {cards} kaarti perioodist {start}–{end} ja leidsin {gaps} puudust. Osa kontrolle jäi pooleli."),
    "cmp.cards.omit_items": ("Not in the list, because they rarely cause harm: missing item groups, VAT codes, units and barcodes{email}.",
                             "Loendist on välja jäetud puuduv artikliklass, KM-kood, ühik ja vöötkood{email}, sest need teevad harva kahju."),
    "cmp.cards.omit_items_with_group": ("Not in the list, because they rarely cause harm: missing VAT codes, units and barcodes{email}.",
                                        "Loendist on välja jäetud puuduv KM-kood, ühik ja vöötkood{email}, sest need teevad harva kahju."),
    "cmp.cards.omit_email_part": (", and missing e-mail addresses", " ning e-posti aadress"),
    "cmp.cards.omit_email": ("Missing e-mail addresses appear only as a total.",
                             "Puuduvate e-posti aadresside kohta kuvatakse ainult koguarv."),
    "cmp.cards.email_count": ("Customers without an e-mail address: {emails}.",
                              "E-posti aadressita kliente: {emails}."),
    "cmp.cards.intrastat": ("Check commodity codes and weights if you file Intrastat. "
                            "Intrastat applies above the annual trade threshold.",
                            "Kui esitad Intrastati aruandeid, kontrolli EKN koode ja kaalu. "
                            "Intrastati aruandeid tuleb esitada aastase kaubavahetuse lävendi ületamisel."),
    "cmp.cards.books_report": ("In Books, use the report Nominal Ledger → Contacts VAT data check to check customer registration and VAT numbers.",
                               "Klientide registrikoode ja KMKR numbreid saad Booksis kontrollida aruandega "
                               "Finants → Kontaktide KM andmete kontroll."),
    "cmp.cards.shorter": ("The requested period exceeds the limit for documents or rows (30,000 documents or 150,000 rows). Used a shorter period of {months} months.",
                          "Soovitud perioodil on liiga palju dokumente või ridu (piir on 30 000 dokumenti või 150 000 rida). Kasutasin lühemat perioodi ({months} kuud)."),
    "cmp.cards.too_many": ("The last month alone exceeds the limit for documents or rows (30,000 documents or 150,000 rows). The card check could not finish.",
                           "Ainuüksi viimases kuus on liiga palju dokumente või ridu (piir on 30 000 dokumenti või 150 000 rida). Kaartide kontroll jäi pooleli."),
    "cmp.cards.unread": ("Could not read all {source} required for this check.",
                         "Kontrolliks vajalikku registrit „{source}“ ei saanud täielikult lugeda."),
    "cmp.cards.time": ("The time limit stopped the check while reading {source}.",
                       "Ajalimiit sai täis registri „{source}“ lugemisel."),
    "cmp.cards.IVVc": ("sales invoices", "Müügiarved"),
    "cmp.cards.PUVc": ("goods receipts", "Laosissetulekud"),
    "cmp.cards.VIVc": ("purchase invoices", "Ostuarved"),
    "cmp.cards.INVc": ("item cards", "Artiklid"),
    "cmp.cards.CUVc": ("contact cards", "Kontaktid"),
    "cmp.cards.ItemSettingBlock": ("item settings", "Artikli seadistused"),
    "cmp.quote.title.follow": ("Quotations to follow up", "Järeltegevust vajavad pakkumised"),
    "cmp.quote.title.results": ("Quotation results", "Pakkumiste tulemused"),
    "cmp.quote.question.follow": ("Which open quotations should we chase?", "Millised pakkumised vajavad järeltegevust?"),
    "cmp.quote.question.results": ("How many of our quotations became orders?", "Kui suur osa pakkumistest saab tellimuseks?"),
    "cmp.quote.examples.follow": ("Which quotations expire this week?\nWhich quotations are past their valid-until date?\nOpen quotations by salesperson",
                                   "Millised pakkumised aeguvad sel nädalal?\nMilliste pakkumiste kehtivusaeg on möödas?\nAvatud pakkumised müügiesindajate kaupa"),
    "cmp.quote.examples.results": ("What is our win rate this year?\nWin rate by salesperson",
                                    "Kui suur on meie pakkumiste võidumäär sel aastal?\nPakkumiste võidumäär müügiesindajate kaupa"),
    "cmp.quote.spec.days": ("Days until expiry (default 7)", "Päevi kehtivusaja lõpuni (vaikimisi 7)"),
    "cmp.quote.spec.old": ("Age in days for quotations without a valid-until date (default 30)",
                           "Kehtivuskuupäevata pakkumise vanus päevades (vaikimisi 30)"),
    "cmp.quote.spec.salesperson": ("Salesperson code", "Müügiesindaja kood"),
    "cmp.quote.spec.customer": ("Customer code", "Kliendi kood"),
    "cmp.quote.spec.from": ("First quotation or decision date (default start of the year of the last date)",
                            "Pakkumise või otsuse alguskuupäev (vaikimisi lõppkuupäeva aasta algus)"),
    "cmp.quote.spec.to": ("Last quotation or decision date (default today)", "Pakkumise või otsuse lõppkuupäev (vaikimisi täna)"),
    "cmp.quote.spec.decision": ("Decision (accepted or rejected)", "Otsus (accepted või rejected)"),
    "cmp.quote.hint": (
        "For quotations accepted or rejected during a period, set decision=accepted or rejected. The dates then select decisions. Otherwise they select quotations made.",
        "Kui soovid perioodil aktsepteeritud või tagasilükatud pakkumisi, vali decision=accepted või rejected. Siis arvestatakse otsuse kuupäeva. Muul juhul arvestatakse pakkumise kuupäeva."),
    "cmp.quote.bad_decision": ("Choose accepted or rejected quotations. Leave grouping unset.",
                               "Vali aktsepteeritud või tagasilükatud pakkumised. Jäta rühmitus määramata."),
    "cmp.quote.quotation_date": ("Quotation date", "Pakkumise kuupäev"),
    "cmp.quote.decision_date": ("Decision date", "Otsuse kuupäev"),
    "cmp.quote.customer_code": ("Customer code", "Kliendi kood"),
    "cmp.quote.order": ("Order", "Tellimus"),
    "cmp.quote.marked": ("Accepted", "Aktsepteeritud"),
    "cmp.quote.declined": ("Rejected", "Tagasi lükatud"),
    "cmp.quote.list_accepted": ("Accepted quotations", "Aktsepteeritud pakkumised"),
    "cmp.quote.list_rejected": ("Rejected quotations", "Tagasilükatud pakkumised"),
    "cmp.quote.undated_orders": ("Quotations with an order number and no decision date (all dates). Excluded from the period. Quotation and order numbers ({n}): {pairs}.",
                                 "Pakkumised, millel on tellimuse number, kuid puudub otsuse kuupäev (kõik perioodid). Need jäid perioodi arvestusest välja. Pakkumiste ja tellimuste numbrid ({n}): {pairs}."),
    "cmp.quote.unmarked_orders": (
        "Dated quotations with an order but no acceptance mark (all dates). Excluded from the acceptance count. Quotations and orders ({n}): {pairs}.",
        "Otsuse kuupäev ja tellimuse number on olemas, kuid aktsepteerimise märge puudub (kõik perioodid). Neid pakkumisi ei loetud aktsepteerituks. Pakkumised ja tellimused ({n}): {pairs}."),
    "cmp.quote.invalid_dates": (
        "Decisions with a missing or unreadable date (all dates) excluded from the period ({n}). Quotation numbers: {numbers}.",
        "Otsuse kuupäev puudub või on loetamatu (kõik perioodid). Perioodi arvestusest jäi välja {n} pakkumist. Pakkumiste numbrid: {numbers}."),
    "cmp.quote.period_only": (
        "I read only the decision period. Orders without a decision date or acceptance mark were not checked.",
        "Lugesin ainult valitud perioodi otsuseid. Otsuse kuupäeva või aktsepteerimise märketa pakkumiste tellimused jäid kontrollimata."),
    "cmp.supplier.unused": ("Unused prepayments in base currency", "Kasutamata ettemaksed baasvaluutas"),
    "cmp.topay.advance": ("This supplier has unused prepayments of {amount}. Check them before paying.", "Sellele tarnijale tehtud ettemaksetest on kasutamata {amount}. Kontrolli neid enne tasumist."),
    "cmp.topay.excluded": ("The table excludes unconfirmed purchase invoices, salaries and taxes.", "Tabelis ei ole kinnitamata ostuarveid, palku ega makse."),
    "cmp.supplier.no_vat_number": (
        "A contact without a VAT number is shown with the total of all contacts without a VAT number, not its own, and the final total counts that amount once for each of them. Do not use these rows or the final total. Each contact's own amounts are in {right}.",
        "KMKR numbrita kontakti real on kõigi KMKR numbrita kontaktide summa kokku, mitte tema enda oma, ja lõppsumma loeb selle iga sellise kontakti kohta uuesti. Ära kasuta neid ridu ega lõppsummat. Iga kontakti enda summad on aruandes {right}."),
    "cmp.supplier.prepayment_unknown": (
        "I could not establish the outstanding supplier prepayments. This does not mean the balance is zero.",
        "Ma ei saanud tarnijatele tehtud ettemaksete jääki kindlaks teha. See ei tähenda, et jääk on null."),
    "cmp.quote.spec.by": ("Group by none (default), month, salesperson or customer",
                          "Rühmitus: none (vaikimisi), month (kuu), salesperson (müügiesindaja) või customer (klient)"),
    "cmp.quote.quotation": ("Quotation", "Pakkumine"),
    "cmp.quote.quotations": ("Quotations", "Pakkumisi"),
    "cmp.quote.date": ("Date", "Kuupäev"),
    "cmp.quote.customer": ("Customer", "Klient"),
    "cmp.quote.salesperson": ("Salesperson", "Müügiesindaja"),
    "cmp.quote.until": ("Valid until", "Kehtib kuni"),
    "cmp.quote.net": ("Net value", "Summa km-ta"),
    "cmp.quote.currency": ("Currency", "Valuuta"),
    "cmp.quote.reason": ("Reason", "Põhjus"),
    "cmp.quote.group": ("Group", "Rühm"),
    "cmp.quote.all": ("All", "Kõik"),
    "cmp.quote.none": ("No grouping", "Rühmituseta"),
    "cmp.quote.month": ("Month", "Kuu"),
    "cmp.quote.ordered": ("Became an order", "Vormistati tellimuseks"),
    "cmp.quote.share": ("Share", "Osakaal"),
    "cmp.quote.accepted": ("Accepted or invoiced without an order", "Aktsepteeritud või arveldatud tellimuseta"),
    "cmp.quote.rejected": ("Rejected", "Tagasi lükatud"),
    "cmp.quote.closed": ("Closed", "Suletud"),
    "cmp.quote.undecided": ("Undecided", "Otsustamata"),
    "cmp.quote.quoted_value": ("Net value quoted", "Pakkumiste summa km-ta"),
    "cmp.quote.ordered_value": ("Net value that became orders", "Tellimuseks saanud pakkumiste summa km-ta"),
    "cmp.quote.contact": ("Contact date reached", "Ühenduse võtmise kuupäev on käes"),
    "cmp.quote.contact_field": ("Contact date", "Ühenduse võtmise kuupäev"),
    "cmp.quote.expires": ("Expires within {days} days", "Aegub {days} päeva jooksul"),
    "cmp.quote.expired": ("Past the valid-until date", "Kehtivusaeg on möödas"),
    "cmp.quote.old": ("No valid-until date and older than {days} days", "Kehtivuskuupäevata ja üle {days} päeva vana"),
    "cmp.quote.no_salesperson": ("No salesperson", "Müügiesindajata"),
    "cmp.quote.no_customer": ("No customer", "Kliendita"),
    "cmp.quote.base_currency": ("base currency", "baasvaluuta"),
    "cmp.quote.open_count": ("Open quotations: {n}. Listed for follow-up: {listed}.", "Avatud pakkumisi on {n}. Järeltegevust vajab {listed}."),
    "cmp.quote.open_summary": ("{n} open quotations worth {total} without VAT ({currency}). {listed} listed for follow-up.",
                               "Avatud pakkumisi on {n}, kokku {total} km-ta ({currency}). Järeltegevust vajab {listed}."),
    "cmp.quote.reason_count": ("{reason}: {n}.", "{reason}: {n}."),
    "cmp.quote.salespeople": ("Open quotations by salesperson: {detail}.", "Avatud pakkumised müügiesindajate kaupa: {detail}."),
    "cmp.quote.zero_value": ("Open quotations with a zero or negative net value: {n}.",
                              "Null- või miinussummaga avatud pakkumisi on {n}."),
    "cmp.quote.partial": ("Open quotations that may be partly invoiced: {n}.",
                           "Avatud pakkumisi, mis võivad olla osaliselt arveldatud, on {n}."),
    "cmp.quote.bad_date": ("Unreadable dates treated as blank ({field}): {n}.",
                             "Loetamatuid kuupäevi käsitleti tühjana ({field}): {n}."),
    "cmp.quote.results_summary": ("{n} quotations dated {start} to {end}. {ordered} became orders ({share}%).",
                                    "Pakkumisi ajavahemikul {start} kuni {end} oli {n}. Tellimuseks vormistati {ordered} ({share}%)."),
    "cmp.quote.none_in_period": ("No quotations dated {start} to {end}.", "Ajavahemikul {start} kuni {end} pakkumisi ei olnud."),
    "cmp.quote.states": ("Accepted or invoiced without an order: {accepted}. Rejected: {rejected}. Closed: {closed}. Undecided: {undecided}, including {past} past their valid-until date.",
                           "Tellimuseta aktsepteeritud või arveldatud: {accepted}. Tagasi lükatud: {rejected}. Suletud: {closed}. Otsustamata: {undecided}, neist aegunud {past}."),
    "cmp.quote.base": ("Net values are in the base currency ({currency}).", "Summad on käibemaksuta baasvaluutas ({currency})."),
    "cmp.quote.base_unknown": ("Net values are in the base currency.", "Summad on käibemaksuta baasvaluutas."),
    "cmp.quote.missing_base": ("Quotations without a base currency amount excluded from base currency totals: {n}.",
                               "Pakkumisi, millel baasvaluuta summa puudub: {n}. Baasvaluuta kokkuvõtetes neid ei ole."),
    "cmp.quote.win_rate": ("Win rate among decided quotations: {share}%.", "Otsustatud pakkumiste võidumäär on {share}%."),
    "cmp.quote.too_few_rejected": ("Fewer than 10 quotations are marked rejected. If lost quotations are not marked, a win rate would be too high, so I do not give one.",
                                    "Tagasilükatuks on märgitud alla 10 pakkumise. Kui kaotatud pakkumisi ei märgita, tuleks võidumäär liiga kõrge, seega ma seda ei arvuta."),
    "cmp.quote.recent": ("This is the result so far: {n} are still undecided, so the share can rise.",
                          "See on senine tulemus: otsustamata on veel {n} pakkumist, seega võib osakaal kasvada."),
    "cmp.quote.cap": ("The {register} read exceeded the 30,000-quotation limit. Ask for a shorter period.",
                       "Registri {register} päring ületas 30 000 pakkumise piiri. Küsi lühema perioodi kohta."),
    "cmp.quote.narrow_results": ("Use the from and to fields.", "Kasuta välju from ja to."),
    "cmp.quote.unread": ("I could not read usable data from {register}.", "Registrist {register} ei saanud kasutatavaid andmeid lugeda."),
    "cmp.quote.bad_days": ("Give a non-negative whole number for {field}.", "Anna väljale {field} mittenegatiivne täisarv."),
    "cmp.quote.bad_code": ("Give a code for {field}.", "Anna väljale {field} kood."),
    "cmp.quote.bad_by": ("Set by to none, month, salesperson or customer.",
                           "Vali välja by väärtuseks none, month, salesperson või customer."),
    "cmp.quote.bad_period": ("Use YYYY-MM-DD. The start date must be on or before the end date.",
                               "Kasuta kuju YYYY-MM-DD. Alguskuupäev peab olema hiljemalt lõppkuupäeval."),
    "cmp.contract.title": ("Contracts due for invoicing", "Arveldamata lepingud"),
    "cmp.contract.question": ("Which contracts are due for an invoice?", "Millised lepingud on arveldamata?"),
    "cmp.contract.examples": ("Which contracts will the invoicing function skip and why?\nWhich contracts were never invoiced?",
                              "Millised lepingud jätab arvete koostamine vahele ja miks?\nMillistele lepingutele pole kunagi arvet tehtud?"),
    "cmp.contract.spec.date": ("Invoice date up to and including (default today)", "Arve kuupäev kuni (kaasa arvatud, vaikimisi täna)"),
    "cmp.contract.spec.customer": ("Customer code", "Kliendi kood"),
    "cmp.contract.contract": ("Contract", "Leping"),
    "cmp.contract.customer": ("Customer", "Klient"),
    "cmp.contract.state": ("State", "Olek"),
    "cmp.contract.periods": ("Periods waiting", "Arveldamata perioode"),
    "cmp.contract.first": ("First waiting date", "Varaseim arve kuupäev"),
    "cmp.contract.last": ("Last waiting date", "Hiliseim arve kuupäev"),
    "cmp.contract.net_period": ("Net per period", "Netosumma perioodi kohta"),
    "cmp.contract.net_waiting": ("Net waiting", "Arveldamata netosumma"),
    "cmp.contract.currency": ("Currency", "Valuuta"),
    "cmp.contract.invoiced": ("Last invoiced", "Viimase arve kuupäev"),
    "cmp.contract.reason": ("Reason", "Põhjus"),
    "cmp.contract.due": ("Due", "Arveldamata"),
    "cmp.contract.skipped": ("Skipped", "Jääb vahele"),
    "cmp.contract.nothing": ("Nothing to invoice", "Pole midagi arveldada"),
    "cmp.contract.check": ("Check in Books", "Kontrolli Booksis"),
    "cmp.contract.unconfirmed": ("Contract not confirmed", "Leping kinnitamata"),
    "cmp.contract.no_start": ("No start date", "Alguskuupäev puudub"),
    "cmp.contract.zero_period": ("Period length is zero", "Perioodi pikkus on null"),
    "cmp.contract.on_hold": ("Customer on hold", "Klient on ootel"),
    "cmp.contract.blocked": ("Customer closed", "Klient on suletud"),
    "cmp.contract.zero_value": ("Contract value is zero", "Lepingu summa on null"),
    "cmp.contract.row_period": ("Rows have their own billing period. Check the report Invoiceable Contracts in Books.",
                                 "Ridadel on oma arveldusperiood. Vaata Booksi aruannet Lepingute arvesoovitus."),
    "cmp.contract.calendar_month": ("The company bills by calendar month. Check the report Invoiceable Contracts in Books.",
                                     "Ettevõte arveldab kalendrikuude kaupa. Vaata Booksi aruannet Lepingute arvesoovitus."),
    "cmp.contract.customer_unchecked": ("Check the customer status in Books.", "Kontrolli kliendi olekut Booksis."),
    "cmp.contract.settings_unchecked": ("Check the contract settings in Books.", "Kontrolli lepingu seadistusi Booksis."),
    "cmp.contract.bad_data": ("Check the contract dates, billing settings and values in Books.",
                               "Kontrolli lepingu kuupäevi, arveldusseadistusi ja summasid Booksis."),
    "cmp.contract.bad_date": ("Give a valid date as YYYY-MM-DD.", "Sisesta kehtiv kuupäev kujul AAAA-KK-PP."),
    "cmp.contract.bad_customer": ("Give one customer code.", "Sisesta ühe kliendi kood."),
    "cmp.contract.no_sum": ("See the first note for estimated net amounts by currency.",
                             "Valuutade kaupa hinnangulised netosummad on esimeses märkuses."),
    "cmp.contract.no_contracts": ("No contracts found.", "Lepinguid ei leitud."),
    "cmp.contract.no_contracts_customer": ("No contracts found for customer {code}.", "Kliendile {code} lepinguid ei leitud."),
    "cmp.contract.none_due": ("No contracts are due for invoicing by this date.", "Selle kuupäeva seisuga pole arveldamata lepinguid."),
    "cmp.contract.none_checked": ("No waiting periods found among the contracts I could check.",
                                  "Kontrollitud lepingutel arveldamata perioode ei leitud."),
    "cmp.contract.base_currency": ("Base currency", "Baasvaluuta"),
    "cmp.contract.unread": ("Could not read {register} in Books.", "Booksist ei saanud lugeda registrit {register}."),
    "cmp.contract.contract_cap": ("The COVc read reached the 5,000-record limit. Any contracts beyond that limit were not read.",
                                   "Registri COVc lugemisel täitus 5000 kirje piir. Sellest piirist üle jäävaid lepinguid ei loetud."),
    "cmp.contract.customer_missing": ("Some customer records or statuses were missing in CUVc.",
                                       "Registrist CUVc puudus osa kliendikaarte või nende olekuid."),
    "cmp.contract.due_count.one": ("{count} contract is due for {periods}. Net estimate {amounts}.",
                                    "Arveldamata on {count} leping ja {periods}. Hinnanguline netosumma {amounts}."),
    "cmp.contract.due_count.few": ("{count} contracts are due for {periods}. Net estimate {amounts}.",
                                    "Arveldamata on {count} lepingut ja {periods}. Hinnanguline netosumma {amounts}."),
    "cmp.contract.due_count.many": ("{count} contracts are due for {periods}. Net estimate {amounts}.",
                                     "Arveldamata on {count} lepingut ja {periods}. Hinnanguline netosumma {amounts}."),
    "cmp.contract.period_count.one": ("{count} period", "{count} periood"),
    "cmp.contract.period_count.few": ("{count} periods", "{count} perioodi"),
    "cmp.contract.period_count.many": ("{count} periods", "{count} perioodi"),
    "cmp.contract.skip_count": ("Books will skip {n}: {reasons}.", "Books jätab vahele {n}: {reasons}."),
    "cmp.contract.nothing_count": ("Contracts with a zero amount ({n}).", "Nullsummaga lepinguid on {n}."),
    "cmp.contract.current.one": ("{count} contract is up to date.", "Arveldamata perioode pole {count} lepingul."),
    "cmp.contract.current.few": ("{count} contracts are up to date.", "Arveldamata perioode pole {count} lepingul."),
    "cmp.contract.current.many": ("{count} contracts are up to date.", "Arveldamata perioode pole {count} lepingul."),
    "cmp.contract.never": ("Due contracts with no last invoice date on the contract or its rows ({n}). These may be contracts you’ve never invoiced.",
                            "Arveldamata lepinguid, mille kaardil ega ridadel pole viimase arve kuupäeva, on {n}. Neile ei pruugi olla kunagi arvet tehtud."),
    "cmp.contract.old_gaps": ("For older periods, the company may have invoiced another way. Books can recalculate prices when it makes the invoices.",
                               "Ettevõte võis varasemate perioodide eest arved muul viisil koostada. Books võib arvete koostamisel hinnad uuesti arvutada."),
    "cmp.contract.preview": ("Contracts to check in the Invoiceable Contracts report in Books: {n}. Its dates can differ from the actual invoice dates.",
                              "Booksi aruandest Lepingute arvesoovitus tuleb üle vaadata lepinguid: {n}. Aruande ja tegelike arvete kuupäevad võivad erineda."),
    "cmp.contract.menu": ("In Books, go to Contracts > Functions > Maintenance > Create Contract Invoices. Set the end of the invoice date range to {day}. The connector cannot run this function.",
                           "Ava Booksis Lepingud > Funktsioonid > Hooldus > Koosta lepinguarved. Määra arve kuupäeva vahemiku lõpuks {day}. Ühendus ei saa seda hooldust käivitada."),
}


def say(language, key, **values):
    text = page_texts.translated(language, key, TEXTS[key])
    return text.format(**values) if values else text


_NORMAL = {
    "can_be": ("journal_no_contact", "journal_no_invoice", "other_account", "credit_other_contact", "opening"),
    "yes": ("payment_ordered", "prepayment", "different_dates"),
    "no": ("changed_transaction", "credit_missing_invoice", "credit_unconfirmed_invoice", "balance_without_transaction"),
}


def order_notes(language, o, unread, update):
    from .year_check import _show

    def text(key, **values):
        return say(language, "cmp.order." + key, **values)

    def number(d):
        return d["n"] + (" (" + _show(d["day"]) + ")" if d["day"] else "")

    def marked(d):
        return d["n"] if d["ok"] else d["n"] + " (" + text("draft") + ")"

    def inline(numbers, limit=5):
        shown = ", ".join(numbers[:limit])
        if len(numbers) > limit:
            shown += " " + plural(language, "cmp.order.more", len(numbers) - limit)
        return shown

    def quantity(value):
        value = format(value, "f") if not isinstance(value, int) else str(value)
        return decimal_sign(language, value.rstrip("0").rstrip(".") if "." in value else value)

    stage, docs = o["stage"], o["docs"]
    deliveries = [d for d in docs if d["kind"] == "delivery"]
    pending = [number(d) for d in deliveries if not d["ok"]]
    returns = [d for d in docs if d["kind"] == "return" and d["ok"]]
    drafts = [d["n"] for d in o["sales"] if not d["ok"]]
    invoices = plural(language, "cmp.order.draft", len(drafts), numbers=inline(drafts))
    totals = {k: quantity(sum(r[k] for r in o["items"])) for k in ("q", "done", "inv", "left")}
    values = dict(totals, n=o["n"], rows=plural(language, "cmp.order.rows", len(o["waiting"])), invoices=invoices)
    step = o["invoice"] if stage == "full" else stage
    if step == "all" and drafts:
        step = "confirm"
    excluded_sale = any(d["kind"] in ("invoice", "cash") and d["h"].get("Invalid") != "1"
                        and d["h"].get("CustCode") in (o["h"].get("CustCode"), o["h"].get("InvoiceToCode"))
                        for d in o["excluded"])
    if step in ("zero", "some") and (o["credit_adjusted"] or step == "zero" and (
            o["sales"] or excluded_sale or "IVVc" in unread or any(d["kind"] == "credit" for d in docs))):
        first, step = text("full") + ".", None
    elif returns and stage in ("none", "partial"):
        first = text("back" if len(returns) == 1 else "returns", **values, qty=quantity(sum(d["qty"] for d in returns)),
                     numbers=inline([d["n"] for d in returns]))
    elif stage == "none" and (pending or unread.intersection(("RetVc", "SHVc"))):
        first, step = text("waiting", **values), None
    elif stage == "pending":
        held = quantity(o["held"])
        first = (plural(language, "cmp.order.hold", len(pending), numbers=inline(pending), held=held)
                 if pending else text("hold", held=held))
    elif stage == "unknown":
        first = text("unknown") + "."
    else:
        first = text("start." + step, **values)
    if (step in ("none", "partial", "pending", "zero", "some", "confirm") and not returns
            and not (step == "partial" and pending)
            and not (step in ("zero", "some") and o["to_invoice"])
            and not (step in ("none", "partial") and "onhold" in o["to_invoice"])       # the note below says why it stands
            and not unread.intersection(("RetVc", "SHVc", "IVVc")) and (stage != "pending" or pending)):
        first += " " + text("step." + step)
    notes = [first]
    notes += [text(key, code=o["h"].get("PRCode")) for key in o["to_invoice"]]
    if stage == "none" and deliveries and not returns and "RetVc" not in unread:
        notes.append(text("link" if len(deliveries) == 1 else "links", n=inline([d["n"] for d in deliveries])))
    if o["ahead"] and stage != "full":
        notes.append(plural(language, "cmp.order.ahead", o["ahead"], qty=quantity(o["ahead"])))
    if drafts and step != "confirm":
        notes.append(invoices)
    for d in docs:
        if d["kind"] == "prepay":
            notes.append(text("advance", n=marked(d)))
        if d["others"]:
            notes.append(text("collective" if len(d["others"]) == 1 else "collective_many",
                              n=d["n"], others=inline(d["others"], 4)))
        if d["kind"] == "credit" and d["h"].get("CredInv"):
            notes.append(text("credited" if update is False else "credit_link",
                              n=d["h"]["CredInv"], credit=marked(d)))
    if not o["sales"] and not excluded_sale and any(r["inv"] for r in o["items"]) and "IVVc" not in unread:
        notes.append(text("absent", qty=totals["inv"]))
    if o["over"]:
        notes.append(plural(language, "cmp.order.over", len(o["over"])))
    if o["late"]:
        notes.append(plural(language, "cmp.order.late", o["late"], day=_show(o["first"])))
    if o["texts"]:
        notes.append(text("planned_text", text=", ".join(o["texts"])))
    if o["drift"]:
        notes.append(text("drift", rows=", ".join(str(i + 1) for i in o["drift"])))
    if o["excluded"]:
        notes.append(plural(language, "cmp.order.excluded", len(o["excluded"])))
    notes.extend(text("unread", reg=reg) for reg in sorted(unread))
    notes.extend(text("document", kind=text(d["kind"]), number=number(d), state=text("ok" if d["ok"] else "draft"))
                 for d in docs[:20])
    if len(docs) > 20:
        notes.append(plural(language, "cmp.order.more", len(docs) - 20))
    return notes


def order_overview(language, orders, counts, steps, total, no_late, open_only):
    from collections import Counter

    def text(key):
        return say(language, "cmp.order." + key)

    def counted(key, n):
        return plural(language, "cmp.order." + key, n)

    table = []
    for o in orders:
        h, stage, inv = o["h"], o["stage"], o["invoice"]
        if o.get("counter_mismatch"):
            inv = None
        elif inv == "zero" and "credit_possible" in steps:
            inv = "zero_quantity"
        day = h.get("OrdDate", "")
        plan = ", ".join(filter(None, [o["first"], *o["texts"]]))
        left = Counter()
        for r in o["waiting"]:
            left[r["code"]] += r["left"]
        remaining = (float(sum(left.values())) if len(left) <= 1 else
                     ", ".join(f"{code}: {qty}" for code, qty in left.items()))
        table.append([o["n"], h.get("Addr0") or h.get("CustCode", ""), day, plan, text(stage),
                      text(inv) if inv else "", remaining, o["late"] or "", *o["details"]])
    summary = counted("open", total) if open_only else say(language, "cmp.list.count", n=total)
    stages = ("closed", "empty", "none", "pending", "partial", "unbilled", "done", "unknown")
    for parts in ([counted(key, counts[key]) if key == "unbilled" else f"{text(key)} {counts[key]}"
                   for key in stages if counts[key]],
                  [counted(key, counts[key]) for key in ("past", "undated") if counts[key]]):
        if parts:
            sentence = ", ".join(parts)
            summary += " " + sentence[0].upper() + sentence[1:].lower() + "."
    notes = [summary] + [counted(key, counts[key]) for key in ("text", "old") if counts[key]]
    if no_late:
        notes.append(text("no_late"))
    for step in ("none", "pending", "partial", "zero", "some"):
        if step in steps and not (step == "zero" and "credit_possible" in steps):
            notes.append(text(step) + ". " + text("open_one" if step == "partial" else "step." + step))
    if "credit_possible" in steps:
        notes.append(text("credit_possible"))
    return table, notes


def document_name(language, register, number):
    key = "cmp.goods." + register
    return f"{say(language, key if key in TEXTS else 'cmp.goods.document')} {number}"


def decimal_sign(language, number):
    """Every supported language except English writes a decimal comma."""
    return number if language == "en" else number.replace(".", ",")


def amount_text(language, value):
    return decimal_sign(language, format(value, ".2f"))


def ledger_row(language, finding, names, sales):
    def word(key, **values):
        return say(language, "cmp.ledger." + key, **values)

    def money(value):
        return amount_text(language, value)

    cause, kind, contacts = finding["cause"], finding["kind"], finding["contacts"]
    normal = next((key for key, causes in _NORMAL.items() if cause in causes), "not_known")
    label = kind if kind in ("201", "202", "203", "204", "FBVc") else "journal"
    if cause == "other_document":
        label = "other"
    if cause.startswith("credit_"):
        label = "sales_credit" if sales else "purchase_credit"
    document = f"{word(label)} {finding['number']}" if kind else ""
    reason, action, day = cause, cause, finding["date"]
    if not sales:
        reason = {"prepayment": "supplier_prepayment", "credit_other_contact": "supplier_credit"}.get(cause, cause)
        if cause in ("journal_no_contact", "journal_no_invoice", "credit_other_contact"):
            action = "supplier_" + cause
    if cause == "no_effect":
        action = "other_document"
    posted, ledger = finding["on_account"], finding["in_ledger"]
    values = dict(finding, posted=money(posted), document=money(ledger))
    if cause == "before_window":
        start = date.fromisoformat(day)
        values.update(date=start.strftime("%d.%m.%Y"), previous=(start - timedelta(days=1)).strftime("%d.%m.%Y"))
    if cause == "different_dates":
        day += " / " + finding["other_date"]
    return (word(reason, **values), word(normal), document, day, ", ".join(contacts),
            ", ".join(names.get(c, "") for c in contacts), posted, ledger, finding["amount"], word("do." + action, **values))


def plural_form(language, n):
    """one: 1, 21 (lv, lt); few: 2-9, 22-29 (lv, lt only); many: everything else, 0 and 10-20 included."""
    if language not in ("lv", "lt"):
        return "one" if n == 1 else "many"
    if 11 <= n % 100 <= 19 or n % 10 == 0:
        return "many"
    return "one" if n % 10 == 1 else "few"


def plural(language, key, count, *, grouped=False, **values):
    form = key + "." + plural_form(language, count)
    if language in page_texts.TRANSLATIONS and not page_texts.TRANSLATIONS[language].get(form):
        # A missing Latvian or Lithuanian singular for 21 needs the English plural.
        form = key + "." + plural_form("en", count)
        fallback = "en"
    else:
        fallback = language
    if grouped:
        count = f"{count:,}".replace(",", "," if language == "en" else " ")
    return say(fallback, form, count=count, **values)
