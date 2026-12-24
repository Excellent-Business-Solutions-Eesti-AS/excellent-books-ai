"""Words for ready comparisons. Keep a separate key for each counted form."""

from datetime import date, timedelta

from . import page_texts


TEXTS = {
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
        "The net amount of unconfirmed purchases is unknown because an exchange rate is missing.",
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

    # Historically only purchase validation messages are in Estonian.
    "cmp.spec.per_warehouse": ("Set per_warehouse to yes or no.", ""),
    "cmp.spec.warehouse": ("Give one warehouse code.", ""),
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
        "Unconfirmed sales orders count. Stock goes to the oldest order first. To buy excludes quantities still due on open purchase orders.",
        "Arvestasin ka kinnitamata müügitellimusi. Kaup läheb esmalt vanimale tellimusele. Ostuvajadusest lahutasin avatud ostutellimuste saabumata kogused."),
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
}


def say(language, key, **values):
    text = page_texts.translated(language, key, TEXTS[key])
    return text.format(**values) if values else text


_NORMAL = {
    "can_be": ("journal_no_contact", "journal_no_invoice", "other_account", "credit_other_contact", "opening"),
    "yes": ("payment_ordered", "prepayment", "different_dates"),
    "no": ("changed_transaction", "credit_missing_invoice", "credit_unconfirmed_invoice", "balance_without_transaction"),
}


def ledger_row(language, finding, names, sales):
    def word(key, **values):
        return say(language, "cmp.ledger." + key, **values)

    def money(value):
        return format(value, ".2f").replace(".", "," if language == "et" else ".")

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
