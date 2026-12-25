"""Person-facing Finnish text. Run py -m tools.language_catalogue for the source pairs."""

TEXTS: dict[str, str] = {
    "ask.title": "Mitä voitte kysyä",
    "ask.lead": "Kopioikaa kysymys, vaihtakaa siihen omat nimenne ja numeronne ja lähettäkää se tekoälyavustajallenne. Voitte kysyä omin sanoin ja omalla kielellänne.",
    "ask.rights": "Vastauksissa näkyy vain se, mitä oma Excellent Books -käyttäjänne saa nähdä.",
    "ask.group.month": "Miten yrityksellä menee",
    "ask.month": "Miten viime kuukausi meni?",
    "ask.sales": "Vertaa tämän vuoden myyntiä viime vuoden myyntiin kuukausittain.",
    "ask.sales_customers": "Mitkä asiakkaat ostivat vähemmän kuin viime vuonna?",
    "ask.profit": "Mikä on tämän vuoden myyntikatteemme tuoteryhmittäin?",
    "ask.suppliers": "Paljonko ostimme tänä vuonna kultakin toimittajalta?",
    "ask.group.customers": "Asiakkaat ja myynti",
    "ask.owes": "Millä asiakkailla on erääntyneitä laskuja?",
    "ask.customer": "Anna yhteenveto asiakkaasta 1010: velka, viimeisimmät laskut ja tilaukset.",
    "ask.not_invoiced": "Keitä asiakkaita ei ole laskutettu tänä vuonna?",
    "ask.quotations": "Mistä tarjouksista minun pitäisi kysyä asiakkaalta?",
    "ask.won": "Kuinka monta tarjousta muuttui tilaukseksi tänä vuonna?",
    "ask.contracts": "Mistä sopimuksista pitää tehdä lasku?",
    "ask.group.stock": "Tilaukset ja varasto",
    "ask.order": "Missä vaiheessa myyntitilaus 301 on jumissa?",
    "ask.late": "Mitkä myyntitilaukset ovat myöhässä?",
    "ask.free": "Paljonko tuotetta 2007 on vapaana myytäväksi?",
    "ask.buy": "Mitä meidän pitää ostaa avoimia myyntitilauksia varten?",
    "ask.unsold": "Mitä varastotuotteita ei ole myyty lainkaan tänä vuonna?",
    "ask.documents": "Mitkä toimitukset ja saapuvat toimitukset ovat hyväksymättä?",
    "ask.deliver": "Mitä voin toimittaa tänään?",
    "ask.arrive": "Mikä on toimittajilta myöhässä ja mitä saapuu tällä viikolla?",
    "ask.arrive_order": "Milloin myyntitilauksen 363 tuotteet saapuvat?",
    "ask.twice": "Lähtikö tavaraa varastosta kahdesti?",
    "ask.confirm": "Miksi en voi hyväksyä toimitusta 176?",
    "ask.settings": "Mitä varastoasetuksemme tekevät?",
    "ask.serial": "Missä sarjanumero 1122577 on ja kuka sen osti?",
    "ask.expiring": "Mitkä erät vanhenevat pian?",
    "ask.below_cost": "Minkä tuotteiden hinta alittaa kustannushinnan?",
    "ask.group.purchases": "Ostot ja maksut",
    "ask.pay": "Mitkä ostolaskut erääntyvät ensi viikolla?",
    "ask.einvoices": "Mistä saapuneista verkkolaskuista ei ole vielä tehty ostolaskua?",
    "ask.payments": "Mitkä maksamattomat laskut ovat jo hyväksymättömällä suorituksella tai maksulla?",
    "ask.group.books": "Kirjanpito",
    "ask.trial": "Näytä viime kuukauden koetase.",
    "ask.ledger": "Miksi myyntireskontra ei täsmää tasetilin kanssa?",
    "ask.stock_value": "Miksi varaston arvo ei täsmää varastotilin kanssa?",
    "ask.after_vat": "Mitä marraskuulle kirjattiin ALV-ilmoituksen lähettämisen jälkeen?",
    "ask.accruals": "Mitkä jaksotukset ovat jääneet kirjaamatta, vaikka kirjauspäivä on mennyt?",
    "ask.locked": "Miksi en voi muuttaa laskua 1023?",
    "ask.year": "Olemmeko valmiita uuteen vuoteen?",
    "ask.group.cards": "Tuotteet ja kontaktit",
    "ask.items": "Miltä tuotekorteilta puuttuu tietoja tai millä on sama viivakoodi?",
    "ask.contacts": "Miltä asiakkailta puuttuu ALV-numero tai millä asiakkailla on sama ALV-numero kuin toisella asiakkaalla?",
    "ask.group.files": "Tiedostot",
    "ask.excel": "Anna kaikki maksamattomat myyntilaskut Excel-tiedostona.",
    "ask.pdf": "Tallenna myyntilasku 728 PDF-tiedostona.",
    "ask.group.changes": "Muutokset Excellent Booksissa",
    "ask.changes_note": "Näette ensin esikatselun. Mitään ei tallenneta ennen kuin hyväksytte sen. Se, joka yhdisti Excellent Booksin, valitsee, ovatko muutokset sallittuja.",
    "ask.order_from_quotation": "Tee tarjouksesta 322 myyntitilaus.",
    "ask.invoice": "Tee asiakkaalle 1010 myyntilasku: 3 tuntia konsultointia, 80 euroa tunnilta.",
    "ask.receive": "Ota ostotilauksen 86 loput tavarat vastaan.",
    "ask.price": "Muuta tuotteen 2007 hinnaksi 12,90.",
    "ask.group.help": "Excellent Booksin käyttö",
    "ask.credit": "Miten teen hyvityslaskun?",
    "ask.vat": "Miten suljen ALV-kauden?",
    "message.year_after": "{day} ei kuulu mihinkään määritettyyn tilikauteen. Viimeinen tilikausi päättyy {end}. Books hylkää pyynnön, kunnes lisäätte tilikauden.",
    "message.year_before": "{day} ei kuulu mihinkään määritettyyn tilikauteen. Ensimmäinen tilikausi alkaa {start}. Books hylkää pyynnön, kunnes lisäätte tilikauden.",
    "message.year_gap": "{day} ei kuulu mihinkään määritettyyn tilikauteen. Books hylkää pyynnön, kunnes lisäätte tilikauden.",
    "message.year_after_draft": "{day} ei kuulu mihinkään määritettyyn tilikauteen. Viimeinen tilikausi päättyy {end}. Books tallentaa asiakirjan, mutta sen voi hyväksyä vasta, kun tilikausi on lisätty.",
    "message.year_before_draft": "{day} ei kuulu mihinkään määritettyyn tilikauteen. Ensimmäinen tilikausi alkaa {start}. Books tallentaa asiakirjan, mutta sen voi hyväksyä vasta, kun tilikausi on lisätty.",
    "message.year_gap_draft": "{day} ei kuulu mihinkään määritettyyn tilikauteen. Books tallentaa asiakirjan, mutta sen voi hyväksyä vasta, kun tilikausi on lisätty.",
    "message.invoice_send": "Jos yrityksenne lähettää verkkolaskut automaattisesti, Books lähettää myös tämän laskun asiakkaalle, kun hyväksytte sen. Lähetystä ei voi perua.",
    "message.date_locked": "Viimeinen lukittu päivä Booksissa on {day}. Books ei ehkä hyväksy asiakirjan päivämäärää.",
    "message.last_year": "Viimeinen tilikautenne päättyy {day}.",
    "message.series_end": "{name} numerosarjat päättyvät {day}: {ranges}.",
    "message.receipt_delivery": "Kun hyväksytte tämän saapuvan toimituksen, määrät voivat muuttua yhdellä hyväksymättömällä toimituksella. Muutos voi koskea myös muita tuotteita.",
    "message.receipt_deliveries": "Kun hyväksytte tämän saapuvan toimituksen, määrät voivat muuttua {count} hyväksymättömällä toimituksella. Muutos voi koskea myös muita tuotteita.",
    "message.receipt_many": "Kun hyväksytte tämän saapuvan toimituksen, määrät voivat muuttua yli 1 000 hyväksymättömällä toimituksella. Muutos voi koskea myös muita tuotteita.",
    "message.bill_exists": "Tämän toimittajan ostolaskulla {invoice} on jo laskunumero {number}. Jos yrityksen asetus kieltää saman numeron käytön, Books ei tallenna toista laskua.",
    "message.bill_contact": "Ostolasku {invoice} numerolla {number} löytyy jo saman yrityksen liikekumppanikortilta {contact}.",
    "message.also_receipt": "Lasku {invoice} on jo hyväksymättömällä suorituksella {document}, summa {amount}.",
    "message.also_draft": "Ostolasku {invoice} on jo maksuluonnoksella {document}, summa {amount}.",
    "message.also_more": "Vastaavia rivejä on vielä {n}.",
    "message.also_ordered": "Ostolasku {invoice} on jo maksutoimeksiannolla {document}, summa {amount}. Maksu odottaa hyväksyntää.",
    "message.debt_closed": "Asiakas {customer} on Booksissa suljettu. Books ei anna tallentaa tätä asiakirjaa.",
    "message.payer_for": "{payer} maksaa asiakkaan {customer} puolesta.",
    "message.payer_direct": "{payer} maksaa asiakkaan {customer} puolesta, mutta tämä lasku jää asiakkaalle {customer}. Books ei siirrä sitä maksajalle.",
    "message.payer_invoice": "Laskun saaja on {payer}, joka maksaa asiakkaan {customer} puolesta.",
    "message.hold_order": "Liikekumppanin {contact} kortilla on Booksissa merkintä ”Pidossa”. Books tallentaa tilauksen, mutta ei luo siitä laskua ennen kuin merkintä poistetaan.",
    "message.hold_quotation": "Liikekumppanin {contact} kortilla on Booksissa merkintä ”Pidossa”. Books tallentaa tarjouksen, mutta ei luo siitä tehdystä tilauksesta laskua ennen kuin merkintä poistetaan.",
    "message.hold_invoice": "Liikekumppanin {contact} kortilla on Booksissa merkintä ”Pidossa”. Books tallentaa laskun, mutta sitä ei voi hyväksyä ennen kuin merkintä poistetaan.",
    "message.hold_confirm": "Liikekumppanin {contact} kortilla on Booksissa merkintä ”Pidossa”. Laskua ei voi hyväksyä Booksissa ennen kuin merkintä poistetaan.",
    "message.hold_from_order": "Liikekumppanin {contact} kortilla on Booksissa merkintä ”Pidossa”. Books ei luo tilauksesta laskua ennen kuin merkintä poistetaan, eikä se kerro syytä.",
    "message.hold_payer": "{contact} maksaa tämän asiakkaan puolesta, ja maksajan kortilla on Booksissa merkintä ”Pidossa”. Tarkistakaa asia ennen kuin hyväksytte laskun.",
    "message.debt_overdue_one": "Asiakas {customer}: 1 erääntynyt lasku, {amount}, eräpäivä {day}.",
    "message.debt_overdue": "Asiakas {customer}: {count} erääntynyttä laskua, {amount}, vanhin eräpäivä {day}.",
    "message.debt_overdue_one_receipts": "Asiakas {customer}: 1 erääntynyt lasku, {amount}, eräpäivä {day}. Summasta {receipts} on suorituksilla, joita kukaan ei ole hyväksynyt.",
    "message.debt_overdue_receipts": "Asiakas {customer}: {count} erääntynyttä laskua, {amount}, vanhin eräpäivä {day}. Summasta {receipts} on suorituksilla, joita kukaan ei ole hyväksynyt.",
    "message.debt_credits": "Asiakkaan {customer} käyttämättömät hyvityslaskut: {amount}.",
    "message.debt_limit": "Asiakas {customer}: luottoraja {limit}, saldo {balance}.",
    "message.debt_limit_with": "Asiakas {customer}: luottoraja {limit}, saldo {balance}, tämän asiakirjan kanssa {after}.",
    "message.debt_limit_order": "Asiakas {customer}: luottoraja {limit}, saldo {balance}, koko tilauksen kanssa {after}.",
    "message.debt_limit_overdue": "Asiakas {customer}: luottoraja {limit}, erääntynyt saldo {balance}.",
    "message.debt_orders_in": "Saldoon sisältyy vielä laskuttamattomia tilauksia: {amount}.",
    "message.debt_orders_out": "Saldo ei sisällä avoimia tilauksia.",
    "message.debt_orders_part": "Osittain laskutettuja tilauksia, jotka eivät sisälly saldoon: {n}.",
    "message.debt_limit_card": "Tämä luottoraja on liikekumppanikortilta. Päivämäärään sidottuja luottorajoja ei tarkistettu.",
    "message.debt_limit_refuse": "Yrityksenne asetuksen vuoksi Books ei anna tallentaa asiakirjaa, joka ylittää luottorajan.",
    "message.debt_limit_warn": "Yrityksenne asetuksen vuoksi Books varoittaa asiakirjasta, joka ylittää luottorajan.",
    "message.debt_limit_any": "Yrityksenne säännön mukaan luotto keskeytyy, jos yksikin lasku on erääntynyt.",
    "message.debt_note": "Myynnin varoitus asiakkaan {customer} kortilla: ”{note}”",
    "series.IV": "Myyntilaskujen",
    "series.IVCash": "Kassalaskujen",
    "series.IP": "Suoritusten",
    "series.VI": "Ostolaskujen",
    "series.OP": "Maksujen",
    "series.TR": "Tositteiden",
    "series.OR": "Myyntitilausten",
    "series.QT": "Tarjousten",
    "series.PO": "Ostotilausten",
    "series.PU": "Saapuvien toimitusten",
    "series.SH": "Toimitusten",
    "series.SD": "Varasto-ottojen",
    "series.StockMov": "Varastosiirtojen",
    "series.Ret": "Palautettujen tuotteiden",
    "series.RetPU": "Toimittajalle palautettujen tuotteiden",
    "series.StockTake": "Varastovertailujen",
    "series.Exp": "Kululaskujen",
    "series.CO": "Sopimusten",
    "series.CLIn": "”Kassa sisään” -asiakirjojen",
    "series.CLOut": "”Kassa ulos” -asiakirjojen",
    "series.Prod": "Tuotantojen",
    "series.SVO": "Huoltotilausten",
    "series.WO": "Työmääräinten",
    "series.PR": "Projektien",
    "cmp.order.title": "Myyntitilauksen tila",
    "cmp.order.question": "Mihin tilaus on pysähtynyt? Mitkä tilaukset ovat myöhässä? Missä vaiheessa avoimet tilaukset ovat?",
    "cmp.order.spec.order": "Yhden myyntitilauksen numero ilman muita valintoja",
    "cmp.order.spec.customer": "Asiakaskoodi yleiskatsausta varten",
    "cmp.order.spec.late": "Yleiskatsauksessa vain myöhässä olevat tilaukset",
    "cmp.order.combine": "Antakaa pelkkä tilausnumero. Käyttäkää valintoja customer ja late vain yleiskatsauksessa.",
    "cmp.order.number": "Antakaa yhden myyntitilauksen numero.",
    "cmp.order.code": "Antakaa yhden asiakkaan koodi.",
    "cmp.order.boolean": "Antakaa kentän late arvoksi yes tai no.",
    "cmp.order.no_sum": "Eri tuotteiden määriä ei voi laskea tässä yhteen.",
    "cmp.order.missing": "Tilausta {n} ei löytynyt.",
    "cmp.order.narrow": "Pyytäkää yhden asiakkaan tilaukset.",
    "cmp.order.unread": "Tietoja ei voitu lukea: {reg}.",
    "cmp.order.item": "Tuote",
    "cmp.order.name": "Nimi",
    "cmp.order.ordered": "Tilattu",
    "cmp.order.on": "Toimituksilla",
    "cmp.order.delivered": "Toimitettu",
    "cmp.order.invoiced": "Laskutettu",
    "cmp.order.left": "Toimittamatta",
    "cmp.order.order": "Tilaus",
    "cmp.order.customer": "Asiakas",
    "cmp.order.date": "Tilauspäivä",
    "cmp.order.plan": "Suunniteltu toimituspäivä",
    "cmp.order.stage": "Vaihe",
    "cmp.order.days": "Myöhässä (päivää)",
    "cmp.order.closed": "Suljettu",
    "cmp.order.empty": "Ei nollaa suurempia määriä",
    "cmp.order.none": "Ei toimitusta",
    "cmp.order.pending": "Toimitus hyväksymättä",
    "cmp.order.partial": "Osittain toimitettu",
    "cmp.order.full": "Ei enää toimitettavaa",
    "cmp.order.unbilled.one": "Ei enää toimitettavaa, laskutus kesken: {count}",
    "cmp.order.unbilled.few": "Ei enää toimitettavaa, laskutus kesken: {count}",
    "cmp.order.unbilled.many": "Ei enää toimitettavaa, laskutus kesken: {count}",
    "cmp.order.done": "Valmis",
    "cmp.order.unknown": "Toimituksen vaihe ei ole tiedossa",
    "cmp.order.zero": "Ei laskutettu",
    "cmp.order.zero_quantity": "Laskutettu määrä 0",
    "cmp.order.credit_possible": "Hyvityslasku on voinut pienentää laskutettua määrää.",
    "cmp.order.open_one": "Avatkaa yksi tilaus nähdäksenne syyn.",
    "cmp.order.some": "Osittain laskutettu",
    "cmp.order.all": "Kokonaan laskutettu",
    "cmp.order.start.closed": "Tilaus {n} on suljettu. Books ei luo toimitusta suljetusta tilauksesta.",
    "cmp.order.group": "Maksajan kontaktikortilla on valinta ”Vain koontilask.”. Books ei luo laskua tästä tilauksesta eikä kerro syytä. Käyttäkää ylläpitotoimintoa ”Koontilaskutus”.",
    "cmp.order.project": "Tilaus kuuluu projektiin {code}. Books ei luo laskua tilauksesta. Luokaa lasku projektista.",
    "cmp.order.onhold": "Asiakas tai maksaja on pidossa. Books ei luo laskua tästä tilauksesta eikä kerro syytä.",
    "cmp.order.still": "Siitä voi silti luoda laskun.",
    "cmp.order.start.empty": "Tilauksella {n} ei ole yhtään riviä, jolla määrä olisi yli 0.",
    "cmp.order.start.none": "Tilauksesta {n} ei ole luotu toimitusta. Toimittamatta: {left} ({rows}).",
    "cmp.order.waiting": "Tilaus {n}. Toimittamatta: {left} ({rows}).",
    "cmp.order.start.partial": "Tilattu {q}, toimitettu {done}. Toimittamatta: {left} ({rows}).",
    "cmp.order.back": "Tilattu {q}, toimitettu {done}. Palautettu määrä: {qty} (palautus {numbers}). Toimittamatta: {left} ({rows}).",
    "cmp.order.returns": "Palautukset {numbers}: palautettu yhteensä {qty}. Tilattu {q}, toimitettu {done}. Toimittamatta: {left} ({rows}).",
    "cmp.order.start.zero": "Toimitettavaa ei enää ole. Laskua ei ole luotu.",
    "cmp.order.start.some": "Toimitettavaa ei enää ole. Tilattu {q}, laskutettu {inv}.",
    "cmp.order.start.all": "Tilauksella {n} ei ole enää toimitettavaa eikä laskutettavaa.",
    "cmp.order.start.confirm": "Toimitettavaa tai laskutettavaa ei enää ole. {invoices}",
    "cmp.order.hold": "Tilauksen hyväksymättömillä toimituksilla oleva määrä: {held}.",
    "cmp.order.step.none": "Luokaa seuraavaksi toimitus.",
    "cmp.order.step.pending": "Hyväksykää seuraavaksi toimitus.",
    "cmp.order.step.partial": "Luokaa seuraavaksi toimitus jäljellä olevalle määrälle.",
    "cmp.order.step.zero": "Luokaa seuraavaksi lasku.",
    "cmp.order.step.some": "Laskuttakaa seuraavaksi jäljellä oleva määrä.",
    "cmp.order.step.confirm": "Hyväksykää seuraavaksi lasku.",
    "cmp.order.check_returns": "Tässä luettelossa ei tarkisteta palautuksia. Avatkaa yksi tilaus nähdäksenne sen palautukset.",
    "cmp.order.ahead.one": "Laskutettu mutta toimittamatta: {qty}.",
    "cmp.order.ahead.few": "Laskutettu mutta toimittamatta: {qty}.",
    "cmp.order.ahead.many": "Laskutettu mutta toimittamatta: {qty}.",
    "cmp.order.link": "Toimitus {n} liittyy tilaukseen, mutta se ei sisällä odottavien rivien määriä.",
    "cmp.order.links": "Toimitukset {n} liittyvät tilaukseen, mutta ne eivät sisällä odottavien rivien määriä.",
    "cmp.order.advance": "Ennakkolasku {n} liittyy tilaukseen. Sitä ei lasketa mukaan laskutettuun määrään.",
    "cmp.order.collective": "Lasku {n} on koontilasku. Se sisältää myös tilauksen {others}.",
    "cmp.order.collective_many": "Koontilasku {n} sisältää myös tilaukset {others}.",
    "cmp.order.credited": "Lasku {n} (hyvityslasku {credit}). Hyvityslasku ei näy tilauksen laskutetussa määrässä.",
    "cmp.order.credit_link": "Lasku {n} (hyvityslasku {credit}).",
    "cmp.order.absent": "Tilauksen mukaan laskutettu määrä on {qty}. Tällä tilausnumerolla ei löytynyt laskua.",
    "cmp.order.planned_text": "Suunniteltu toimitus: {text}.",
    "cmp.order.no_late": "Books tallentaa suunnitellut toimituspäivät tässä tekstinä. Siksi myöhässä olevia tilauksia ei voi luetella.",
    "cmp.order.drift": "Tilauksen määrät eroavat asiakirjojen määristä. Yllä näkyvä vaihe perustuu tilauksen määriin. Tarkistettavat tilausrivit: {rows}. Tarkistakaa myös toiminto ”Laske uudestaan tilaukset”.",
    "cmp.order.delivery": "Toimitus",
    "cmp.order.invoice": "Lasku",
    "cmp.order.cash": "Käteislasku",
    "cmp.order.prepay": "Ennakkolasku",
    "cmp.order.credit": "Hyvityslasku",
    "cmp.order.interest": "Korkolasku",
    "cmp.order.other": "Asiakirja",
    "cmp.order.return": "Palautetut tuotteet",
    "cmp.order.ok": "hyväksytty",
    "cmp.order.draft": "hyväksymättä",
    "cmp.order.document": "{kind} {number}, {state}",
    "cmp.order.rows.one": "{count} rivi",
    "cmp.order.rows.few": "{count} riviä",
    "cmp.order.rows.many": "{count} riviä",
    "cmp.order.hold.one": "Toimitus {numbers} on luotu, mutta sitä ei ole hyväksytty. Se sitoo määrän {held}.",
    "cmp.order.hold.few": "Toimitukset {numbers} on luotu, mutta niitä ei ole hyväksytty. Ne sitovat yhteensä {held}.",
    "cmp.order.hold.many": "Toimitukset {numbers} on luotu, mutta niitä ei ole hyväksytty. Ne sitovat yhteensä {held}.",
    "cmp.order.draft.one": "Laskua {numbers} ei ole hyväksytty.",
    "cmp.order.draft.few": "Laskuja {numbers} ei ole hyväksytty.",
    "cmp.order.draft.many": "Laskuja {numbers} ei ole hyväksytty.",
    "cmp.order.over.one": "{count} rivillä on toimitettu tai laskutettu enemmän kuin on tilattu.",
    "cmp.order.over.few": "{count} rivillä on toimitettu tai laskutettu enemmän kuin on tilattu.",
    "cmp.order.over.many": "{count} rivillä on toimitettu tai laskutettu enemmän kuin on tilattu.",
    "cmp.order.late.one": "Suunniteltu toimituspäivä {day} oli {count} päivä sitten.",
    "cmp.order.late.few": "Suunniteltu toimituspäivä {day} oli {count} päivää sitten.",
    "cmp.order.late.many": "Suunniteltu toimituspäivä {day} oli {count} päivää sitten.",
    "cmp.order.excluded.one": "Samalla tilausnumerolla on lisäksi {count} asiakirja, joka on mitätöity tai ei vastaa tilausta. Sitä ei laskettu mukaan.",
    "cmp.order.excluded.few": "Samalla tilausnumerolla on lisäksi {count} asiakirjaa, jotka on mitätöity tai jotka eivät vastaa tilausta. Niitä ei laskettu mukaan.",
    "cmp.order.excluded.many": "Samalla tilausnumerolla on lisäksi {count} asiakirjaa, jotka on mitätöity tai jotka eivät vastaa tilausta. Niitä ei laskettu mukaan.",
    "cmp.order.more.one": "ja vielä {count}",
    "cmp.order.more.few": "ja vielä {count}",
    "cmp.order.more.many": "ja vielä {count}",
    "cmp.order.open.one": "Booksissa on merkitty avoimeksi {count} tilaus.",
    "cmp.order.open.few": "Booksissa on merkitty avoimeksi {count} tilausta.",
    "cmp.order.open.many": "Booksissa on merkitty avoimeksi {count} tilausta.",
    "cmp.order.past.one": "{count} tilauksen suunniteltu toimituspäivä on jo ohi",
    "cmp.order.past.few": "{count} tilauksen suunniteltu toimituspäivä on jo ohi",
    "cmp.order.past.many": "{count} tilauksen suunniteltu toimituspäivä on jo ohi",
    "cmp.order.undated.one": "{count} tilaukselta puuttuu suunniteltu toimituspäivä",
    "cmp.order.undated.few": "{count} tilaukselta puuttuu suunniteltu toimituspäivä",
    "cmp.order.undated.many": "{count} tilaukselta puuttuu suunniteltu toimituspäivä",
    "cmp.order.old.one": "Yli 30 päivää vanhoja tilauksia ilman suunniteltua toimituspäivää on {count}.",
    "cmp.order.old.few": "Yli 30 päivää vanhoja tilauksia ilman suunniteltua toimituspäivää on {count}.",
    "cmp.order.old.many": "Yli 30 päivää vanhoja tilauksia ilman suunniteltua toimituspäivää on {count}.",
    "cmp.order.text.one": "Suunniteltu toimitus on merkitty tekstinä {count} tilaukselle.",
    "cmp.order.text.few": "Suunniteltu toimitus on merkitty tekstinä {count} tilaukselle.",
    "cmp.order.text.many": "Suunniteltu toimitus on merkitty tekstinä {count} tilaukselle.",
    "cmp.settings.name": "Mitä varastoasetuksemme tekevät",
    "cmp.settings.question": "Mitä varastoasetuksemme tekevät? Mitä kustannusmallia käytämme? Voiko varastosaldomme mennä miinukselle?",
    "cmp.settings.title": "Varaston asetukset",
    "cmp.settings.spec.setting": "Sana yhden asetuksen nimestä (valinnainen)",
    "cmp.settings.bad": "Antakaa yksi sana tai osa asetuksen nimestä, vähintään 2 merkkiä.",
    "cmp.settings.setting": "Asetus",
    "cmp.settings.now": "Nyt",
    "cmp.settings.means": "Mitä se tarkoittaa",
    "cmp.settings.on": "Päällä",
    "cmp.settings.off": "Pois",
    "cmp.settings.when_on": "Nyt pois päältä. Kun se on päällä: {meaning}",
    "cmp.settings.empty": "Ei asetettu",
    "cmp.settings.unknown": "En tunne tätä arvoa. Katsokaa asetus Excellent Booksista.",
    "cmp.settings.below_zero": "Kustannusmallinne on {model}, ja varastosaldo voi mennä miinukselle. Kun saldo on miinuksella, tavaran kustannus on väärin. Asetuksen ”{setting}” pitäisi olla ”{value}”.",
    "cmp.settings.no_order": "Kustannusmallinne on {model}, mutta Books ei tarkista päivämäärien järjestystä. Vanhemmalla päivämäärällä tehty asiakirja voi tehdä tavaran kustannuksesta väärän. Katsokaa ”{setting}”.",
    "cmp.settings.queue": "”{queue}” ja ”{setting}” eivät sovi yhteen. Kustannusjonon ja päivämääräjärjestyksen pitäisi molempien olla varastokohtaisia tai molempien koskea kaikkia varastoja.",
    "cmp.settings.future": "Yksikin asiakirja, jolla on virheellinen tuleva päivämäärä, estää tuotteen käytön kyseiseen päivään asti. Asetus ”{setting}” estää tämän, mutta se on pois päältä. Löydätte sen kohdasta ”{card}”.",
    "cmp.settings.consultant": "Älkää muuttako kustannusmallia tai kustannusjonoa itse, kun varasto on käytössä. Kysykää ensin Excellentin konsultilta.",
    "cmp.settings.fits": "En löytänyt asetuksia, jotka olisivat ristiriidassa keskenään.",
    "cmp.settings.more": "Nämä ovat {n} tärkeintä asetusta. Kysykää muusta asetuksesta jollakin sen nimen sanalla.",
    "cmp.settings.none": "En osaa selittää asetusta, jonka nimessä on ”{word}”. Etsikää sitä Excellent Booksista kohdista ”{stock}” ja ”{cost}”.",
    "cmp.settings.unread": "Näitä asetuksia ei voitu lukea: {names}. Ne eivät ole mukana vastauksessa.",
    "cmp.settings.own_model": "Tuotteella tai tuoteryhmällä voi olla oma kustannusmalli.",
    "cmp.settings.MainStockBlock": "Varaston asetukset",
    "cmp.settings.CostAccBlock": "Kustannustiliöinti",
    "cmp.settings.DBLockBlock": "Lukitukset",
    "cmp.settings.m.Chronology.0": "Books ei tarkista päivämäärien järjestystä.",
    "cmp.settings.m.Chronology.1": "Books hyväksyy varastoasiakirjan vain, jos samassa varastossa ei ole hyväksytty myöhempää.",
    "cmp.settings.m.Chronology.2": "Books hyväksyy varastoasiakirjan vain, jos missään varastossa ei ole hyväksytty myöhempää.",
    "cmp.settings.m.ChronologyPerItem": "Päivämäärien järjestys tarkistetaan jokaiselle tuotteelle erikseen. Toisen tuotteen myöhempi asiakirja ei estä hyväksyntää.",
    "cmp.settings.m.ChronologyOkOnly": "Vanhemmat hyväksymättömät asiakirjat eivät estä uudemman hyväksymistä.",
    "cmp.settings.m.dontAllowOvership.0": "Varastosaldo voi mennä miinukselle. Tilauksesta tehty toimitus ehdottaa vain varastossa olevaa määrää.",
    "cmp.settings.m.dontAllowOvership.1": "Books ei salli toimittaa enempää kuin varastossa on.",
    "cmp.settings.m.dontAllowOvership.2": "Varastosaldo voi mennä miinukselle. Tilauksesta tehty toimitus ehdottaa koko tilattua määrää.",
    "cmp.settings.m.AllowInvBeforeShip": "Tilauksen voi laskuttaa ennen kuin tavarat on toimitettu.",
    "cmp.settings.m.DelivPlainItems": "Tavalliset tuotteet ja palvelut katsotaan toimitetuiksi, kun tilaus tallennetaan. Ne eivät ole toimituksilla.",
    "cmp.settings.m.requireLocation": "Jokaisella varastoasiakirjalla on oltava varasto.",
    "cmp.settings.m.MainStock": "Varasto, jota Books käyttää, kun asiakirjalla ei ole varastoa.",
    "cmp.settings.m.PrimaryCostModel.0": "Books ei tee kulukirjauksia, kun tavarat lähtevät varastosta.",
    "cmp.settings.m.PrimaryCostModel.1": "Tavarat lähtevät varastosta tuotekortin kustannushinnalla.",
    "cmp.settings.m.PrimaryCostModel.2": "Tavarat lähtevät varastosta hinnalla, joka on prosenttiosuus perushinnasta.",
    "cmp.settings.m.PrimaryCostModel.3": "Tavarat lähtevät varastosta saapuvien toimitusten keskihinnalla.",
    "cmp.settings.m.PrimaryCostModel.4": "Tavarat lähtevät varastosta saapuvien toimitusten hinnoilla jonossa: FIFO ottaa ensin vanhimman, LIFO uusimman.",
    "cmp.settings.m.NoSerOnPU": "Tavarat voi vastaanottaa ilman sarja- tai eränumeroa. Toimituksella numero tarvitaan silti.",
    "cmp.settings.m.SetDelDateToCurrent": "Toimitus tai varastosiirto saa hyväksymispäivän päivämäärän. Saapuva toimitus säilyttää oman päivämääränsä.",
    "cmp.settings.m.BKSHUpdOnPU": "Kun hyväksytte saapuvan toimituksen, Books laskee kaikkien hyväksymättömien toimitusten määrät uudelleen.",
    "cmp.settings.m.DelOrdQty": "Toimituksella voi olla enemmän kuin asiakas tilasi.",
    "cmp.settings.m.dontAllowOverreceive.0": "Saapuvalla toimituksella voi olla enemmän kuin ostotilauksella on jäljellä.",
    "cmp.settings.m.dontAllowOverreceive.1": "Books ei salli saapuvaa toimitusta, jolla on enemmän kuin ostotilauksella on jäljellä.",
    "cmp.settings.m.NoNLCostOnShip.0": "Tavaran kustannus kirjataan pääkirjaan toimituksesta, ei laskusta.",
    "cmp.settings.m.NoNLCostOnShip.1": "Tavaran kustannus kirjataan pääkirjaan laskusta. Toimitus ei tee kirjausta.",
    "cmp.settings.m.NoNLCostOnShip.2": "Tavaran kustannus kirjataan laskusta. Siihen asti toimitus pitää sen siirtotilillä.",
    "cmp.settings.m.QueuedCostModel": "Mitkä tavarat lähtevät kustannusjonosta ensin: vanhimmat (FIFO) vai uusimmat (LIFO).",
    "cmp.settings.m.FIFOPerLocation": "Jokaisella varastolla on oma kustannusjono. Älkää muuttako tätä, kun varasto on jo käytössä.",
    "cmp.settings.m.WAPerLocation": "Keskihinta pidetään jokaiselle varastolle erikseen.",
    "cmp.settings.m.FIFOPerSerialNr": "Sarja- tai eränumerollinen tuote lähtee varastosta hinnalla, joka siitä numerosta maksettiin.",
    "cmp.settings.m.ItemGroupCostModel": "Tuoteryhmällä voi olla oma kustannusmalli.",
    "cmp.settings.m.ItemGroupAccounts": "Varasto- ja kulutilit tulevat tuoteryhmältä.",
    "cmp.settings.m.RetCostPriceFromSH": "Asiakkaan palauttamat tavarat tulevat takaisin samalla kustannuksella, jolla ne lähtivät.",
    "cmp.settings.m.RetFIFOQue": "Mihin palautetut tavarat tulevat kustannusjonossa: uutena merkintänä vai vanhalle paikalleen.",
    "cmp.settings.m.UpdateInv": "Minkä kustannushinnan tilauksesta tehty lasku saa myyntikatetta varten. Se ei muuta pääkirjaa.",
    "cmp.settings.m.CostAccForNonStocked": "Books tekee kulukirjaukset myös tavallisille tuotteille ja palveluille.",
    "cmp.settings.m.CompCostAccounts": "Lasku kirjaa myös tuotepuutuotteen osien kustannuksen.",
    "cmp.settings.m.CorespondingAccounts": "Kirjanpidotapahtumassa on omat rivit jokaiselle tuotteelle, ei yhtä loppusummaa.",
    "cmp.settings.m.ObjOnStock": "Kohde tulee myös varastotilin riville.",
    "cmp.settings.m.UpdWeightAvFromRet": "Asiakaspalautukset muuttavat keskihintaa.",
    "cmp.settings.m.UpdWeightAvFromRetPU": "Palautukset toimittajille muuttavat keskihintaa.",
    "cmp.settings.m.BookInPriceVariance": "Saapuvan toimituksen hinnan ja tuotekortin kustannushinnan ero kirjataan pääkirjaan. Tämä toimii vain mallilla ”Cost Price”.",
    "cmp.settings.m.CostPerc": "Prosentti kustannusmallille ”% of Base Price”.",
    "cmp.settings.m.WABase2": "Keskihinta pidetään myös toisessa perusvaluutassa.",
    "cmp.settings.m.AllowInvBeforePU": "Ostotilauksesta voi tehdä ostolaskun ennen kuin tavarat saapuvat.",
    "cmp.settings.m.RecevPlainItems": "Miten ostotilauksen tavalliset tuotteet ja palvelut vastaanotetaan: saapuvalla toimituksella, automaattisesti vai syöttämällä vastaanotettu määrä tilaukselle.",
    "cmp.settings.m.UpdateAvailable": "Milloin toimitus vähentää vapaata määrää: hyväksyttäessä vai jo luotaessa. Itse varastosaldo muuttuu vasta hyväksyttäessä.",
    "cmp.settings.m.DelivSetBatch": "Books lisää eränumerot uudelle toimitukselle. Sarjanumerot syötetään aina itse.",
    "cmp.settings.m.SortBatchOnBestBefore": "Kun Books lisää eränumerot, se valitsee ensimmäiseksi erän, jonka viimeinen käyttöpäivä tai parasta ennen -päiväys on aikaisin.",
    "cmp.settings.m.ExtraCostsCalculation": "Miten rahti ja muut lisäkulut jaetaan saapuvan toimituksen riveille: arvon vai painon mukaan.",
    "cmp.settings.m.BKUnderShipWarn": "Books näyttää ilmoituksen, kun toimituksella on vähemmän kuin tilattiin. Se ei estä jatkamista.",
    "cmp.settings.m.BKSerialAlert": "Books näyttää ilmoituksen, kun syötätte sarjanumeron tuotteelle, joka ei tarvitse sitä.",
    "cmp.settings.m.NoSerOnNoneItems": "Books ei salli sarjanumeroa tuotteelle, jonka sarjanumeroita ei seurata.",
    "cmp.settings.m.NoBBOnNoneItems": "Books ei salli parasta ennen -päiväystä tuotteelle, jonka sarjanumeroita ei seurata.",
    "cmp.settings.m.ForceReason": "Palautuksille ja varastosta poistoille on annettava syy.",
    "cmp.settings.m.PONoOnPURowsOnly": "Ostotilauksesta tehdyllä saapuvalla toimituksella tilausnumero on riveillä, ei otsikossa.",
    "cmp.settings.m.UnitConvCalc": "Miten raportit laskevat määrän toisessa yksikössä: kertomalla vai jakamalla kertoimella.",
    "cmp.settings.m.DefServiceLoc": "Varasto korjattavaksi tuleville tavaroille.",
    "cmp.settings.m.updateSVGM": "Books säilyttää myytyjen tavaroiden sarjanumerot takuun tarkistamista varten.",
    "cmp.settings.m.MoreRowsOnStockTake": "Inventaariossa voi olla enintään 10 000 riviä.",
    "cmp.settings.m.NoWarnOnBarcodeScan": "Books ei näytä varoituksia, kun luette viivakoodeja.",
    "cmp.settings.m.NoShowSerNrOnATile": "Sarjanumerosarake ei ole toimituksen ensimmäisellä välilehdellä.",
    "cmp.goods.title": "Yhden tuotteen varastosaldo",
    "cmp.goods.question": "Paljonko tuotetta on varastossa, vapaana ja tilattuna? Mihin varastosaldo katosi?",
    "cmp.goods.waiting": "Hyväksymättömät varastoasiakirjat",
    "cmp.goods.held": "Mitkä varastoasiakirjat ovat hyväksymättä ja mitä määriä ne sitovat?",
    "cmp.goods.item": "Tuotekoodi",
    "cmp.goods.warehouse": "Varasto",
    "cmp.goods.history": "Näytä historia (yes/no)",
    "cmp.goods.kind": "Asiakirjalaji",
    "cmp.goods.bad": "Antakaa koodi kenttään ”{field}”.",
    "cmp.goods.choose": "Valitkaa kenttään ”{field}” jokin seuraavista arvoista: {choices}.",
    "cmp.goods.unknown": "Tuotetta ei löytynyt. Hakekaa koodi nimen perusteella rekisteristä INVc työkalulla find_records.",
    "cmp.goods.stock": "Varastossa",
    "cmp.goods.deliveries": "Hyväksymättömillä toimituksilla",
    "cmp.goods.reserved": "Varattu",
    "cmp.goods.free": "Vapaana",
    "cmp.goods.sales": "Myyntitilauksilla",
    "cmp.goods.purchases": "Ostotilauksilla",
    "cmp.goods.total": "Yhteensä",
    "cmp.goods.date": "Päivämäärä",
    "cmp.goods.document": "Asiakirja",
    "cmp.goods.number": "Numero",
    "cmp.goods.in": "Sisään",
    "cmp.goods.out": "Ulos",
    "cmp.goods.days": "Päiviä",
    "cmp.goods.rows": "Rivejä",
    "cmp.goods.contents": "Sidotut määrät",
    "cmp.goods.effect": "Vaikutus",
    "cmp.goods.no_sum": "Varastotaulukossa on jo yhteismäärät. Käyttäkää sarakkeen ”Vapaana” lukua.",
    "cmp.goods.unread": "Tietoja ei voitu lukea: {name} ({reg}).",
    "cmp.goods.none": "Booksissa ei ole varastokirjauksia tuotteelle {code}.",
    "cmp.goods.empty": "Varastossa {wh} ei ole varastokirjauksia.",
    "cmp.goods.0": "tavallinen tuote",
    "cmp.goods.2": "tuotepuutuote",
    "cmp.goods.3": "palvelu",
    "cmp.goods.nonstock": "{code} on {kind}. Books ei seuraa sen varastosaldoa.",
    "cmp.goods.single": "varastossa {wh} on {q}",
    "cmp.goods.multiple": "varastossa yhteensä {q}.",
    "cmp.goods.place": "{wh}: varastossa {q}",
    "cmp.goods.all": ", ja koko määrä on hyväksymättömillä toimituksilla, joten vapaana on 0",
    "cmp.goods.on_delivery": ", hyväksymättömillä toimituksilla {q}",
    "cmp.goods.set_aside": ", varattu {q}",
    "cmp.goods.available": ", vapaana {q}",
    "cmp.goods.short": "Varastosta {wh} puuttuu {q}.",
    "cmp.goods.formula": "Vapaa määrä saadaan vähentämällä varastosaldosta hyväksymättömien toimitusten määrät ja varaukset. Jos varattu määrä on jo toimituksella, se vähennetään vain kerran. Yhteys laskee vapaan määrän. Booksissa ei ole tätä lukua.",
    "cmp.goods.shipments": "Hyväksymättömät toimitukset: {items}.",
    "cmp.goods.delivery": "{n} ({date}määrä {q})",
    "cmp.goods.zero": "Toimituksella {n} tämän tuotteen määrä on nyt 0.",
    "cmp.goods.orders": "Myyntitilauksilla vielä toimittamatta: {items}.",
    "cmp.goods.sale": "{n} ({date}jäljellä {left}, tilattu {q}{detail})",
    "cmp.goods.on_draft": ", hyväksymättömällä toimituksella {q}",
    "cmp.goods.purchase": "Ostotilaus {n}{date}: saapumatta {q}",
    "cmp.goods.list_date": "{day}, ",
    "cmp.goods.dated": " ({day})",
    "cmp.goods.planned": ", suunniteltu toimitus {day}",
    "cmp.goods.unconfirmed": ", tilaus hyväksymättä",
    "cmp.goods.undated": ". Suunniteltu toimituspäivä puuttuu, joten Booksista ei selviä, milloin tavara saapuu",
    "cmp.goods.reservation": "Varaus {n} varastossa {wh}: {q}",
    "cmp.goods.pending": "Vielä hyväksymättä: {items}.",
    "cmp.goods.transfer": "{q} varastosta {wh} varastoon {to}",
    "cmp.goods.more": "(näyttämättä: {n})",
    "cmp.goods.negative": "Varaston {wh} saldo on negatiivinen: {q}.",
    "cmp.goods.closed.one": "Tuotekortti on suljettu, mutta varastossa on vielä {q}.",
    "cmp.goods.closed.few": "Tuotekortti on suljettu, mutta varastossa on vielä {q}.",
    "cmp.goods.closed.many": "Tuotekortti on suljettu, mutta varastossa on vielä {q}.",
    "cmp.goods.varieties": "Tuotteella on variaatioita. Näissä luvuissa eivät ole mukana variaatioiden tilaukset eivätkä toimitukset.",
    "cmp.goods.rewrite": "Kun saapuva toimitus hyväksytään, Books laskee hyväksymättömien toimitusten määrät uudelleen. Toimituksella määrä on pienempi kuin tilausrivillä.",
    "cmp.goods.numbers": "Varastossa olevat sarja- tai eränumerot",
    "cmp.goods.second": "Books näyttää määrän toisessa yksikössä: {b} {unit2}",
    "cmp.goods.history_name": "Tuotehistoria",
    "cmp.goods.long": "Historia on pitkä. Vain viimeiset {months} kuukautta näkyvät. Varastosaldoa ei verrattu historiaan.",
    "cmp.goods.mismatch": "Booksin mukaan varaston {wh} saldo on {a}, mutta varastotapahtumien summa on {h}. Tiedoista ei selviä, kumpi on oikein. Pyytäkää konsulttia tarkistamaan asia.",
    "cmp.goods.no_receipt": "Tuotehistoriassa ei ole hyväksyttyä saapuvaa toimitusta.",
    "cmp.goods.invoice": "Lasku {n} pienensi varastosaldoa suoraan. Vähennetty määrä: {q}.",
    "cmp.goods.invoice_in": "Lasku {n} lisäsi varastoon {q}.",
    "cmp.goods.counted": "Varastovertailussa laskettu määrä: {q}",
    "cmp.goods.stocktake": "varastovertailu {n}, laskettu määrä {q}",
    "cmp.goods.count": "Varastovertailussa lasketaan varastossa oleva määrä. Vertailu ei itsessään muuta varastosaldoa.",
    "cmp.goods.movements": "Varastotapahtumat tähän asti: {items}.",
    "cmp.goods.window": "Varastotapahtumat viimeisten {months} kuukauden aikana: {items}.",
    "cmp.goods.latest": "Viimeisimmät varastotapahtumat: {items}.",
    "cmp.goods.both": "{a} sisään ja {b} ulos",
    "cmp.goods.SHVc.plural": "toimitukset",
    "cmp.goods.PUVc.plural": "saapuvat toimitukset",
    "cmp.goods.StockMovVc.plural": "varastosiirrot",
    "cmp.goods.SDVc.plural": "varasto-otot",
    "cmp.goods.RetVc.short": "asiakaspalautus",
    "cmp.goods.RetPUVc.short": "toimittajapalautus",
    "cmp.goods.RetVc.plural": "asiakaspalautukset",
    "cmp.goods.RetPUVc.plural": "toimittajapalautukset",
    "cmp.goods.IVVc.plural": "laskut",
    "cmp.goods.SRVc.plural": "varaston uudelleenarvostukset",
    "cmp.goods.ProdVc.plural": "tuotannot",
    "cmp.goods.ProdOperationVc.plural": "tuotantotoiminnot",
    "cmp.goods.IVCashVc.plural": "kassalaskut",
    "cmp.goods.SHVc": "Toimitus",
    "cmp.goods.PUVc": "Saapuva toimitus",
    "cmp.goods.StockMovVc": "Varastosiirto",
    "cmp.goods.SDVc": "Varasto-otto",
    "cmp.goods.RetVc": "Palautetut tuotteet",
    "cmp.goods.RetPUVc": "Palautetut tuotteet toimittajalle",
    "cmp.goods.StockTakeVc": "Varastovertailu",
    "cmp.goods.IVVc": "Lasku",
    "cmp.goods.SRVc": "Varaston uudelleenarvostus",
    "cmp.goods.ProdVc": "Tuotanto",
    "cmp.goods.ProdOperationVc": "Tuotantotoiminto",
    "cmp.goods.IVCashVc": "Kassalasku",
    "cmp.goods.hold.SHVc": "poistuu varastosta hyväksyttäessä",
    "cmp.goods.hold.PUVc": "ei vielä varastossa",
    "cmp.goods.hold.StockMovVc": "ei vielä vastaanotettu",
    "cmp.goods.hold.SDVc": "ei vielä kirjattu varasto-otoksi",
    "cmp.goods.hold.RetVc": "ei vielä otettu takaisin varastoon",
    "cmp.goods.hold.RetPUVc": "ei vielä otettu varastosta",
    "cmp.goods.hold.StockTakeVc": "pelkkä laskenta, ei muuta varastosaldoa",
    "cmp.goods.header.one": "Hyväksymättä on {count} varastoasiakirja",
    "cmp.goods.header.few": "Hyväksymättä on {count} varastoasiakirjaa",
    "cmp.goods.header.many": "Hyväksymättä on {count} varastoasiakirjaa",
    "cmp.goods.SHVc.one": "{count} toimitus",
    "cmp.goods.SHVc.few": "{count} toimitusta",
    "cmp.goods.SHVc.many": "{count} toimitusta",
    "cmp.goods.PUVc.one": "{count} saapuva toimitus",
    "cmp.goods.PUVc.few": "{count} saapuvaa toimitusta",
    "cmp.goods.PUVc.many": "{count} saapuvaa toimitusta",
    "cmp.goods.StockMovVc.one": "{count} varastosiirto",
    "cmp.goods.StockMovVc.few": "{count} varastosiirtoa",
    "cmp.goods.StockMovVc.many": "{count} varastosiirtoa",
    "cmp.goods.SDVc.one": "{count} varasto-otto",
    "cmp.goods.SDVc.few": "{count} varasto-ottoa",
    "cmp.goods.SDVc.many": "{count} varasto-ottoa",
    "cmp.goods.RetVc.one": "{count} asiakaspalautus",
    "cmp.goods.RetVc.few": "{count} asiakaspalautusta",
    "cmp.goods.RetVc.many": "{count} asiakaspalautusta",
    "cmp.goods.RetPUVc.one": "{count} toimittajapalautus",
    "cmp.goods.RetPUVc.few": "{count} toimittajapalautusta",
    "cmp.goods.RetPUVc.many": "{count} toimittajapalautusta",
    "cmp.goods.StockTakeVc.one": "{count} varastovertailu",
    "cmp.goods.StockTakeVc.few": "{count} varastovertailua",
    "cmp.goods.StockTakeVc.many": "{count} varastovertailua",
    "cmp.goods.promised": "Toimitukset sitovat seuraavat määrät: {items}. Kun toimitus hyväksytään, Books vähentää varastosaldosta toimitukseen sisältyvien varastotuotteiden määrät.",
    "cmp.goods.oldest": "vanhin {day}",
    "cmp.goods.partial": "Luettelo on osittainen.",
    "cmp.goods.wait": "Joskus asiakirjan hyväksymistä lykätään tarkoituksella, esimerkiksi kunnes hinnat ovat tiedossa.",
    "cmp.year.menu.maintenance": "Onnellista uutta vuotta!",
    "cmp.year.menu.years": "Tilikaudet",
    "cmp.year.menu.locking": "Lukitukset",
    "cmp.year.menu.series": "Numerosarjat -",
    "cmp.year.title": "Valmius uuteen vuoteen",
    "cmp.year.question": "Olemmeko valmiita uuteen vuoteen?",
    "cmp.year.date": "Päivämäärä",
    "cmp.year.bad_date": "Antakaa uudelle tilikaudelle kuuluva päivämäärä muodossa YYYY-MM-DD.",
    "cmp.year.what": "Tarkistuskohde",
    "cmp.year.state": "Tila",
    "cmp.year.detail": "Selite",
    "cmp.year.action": "Mitä tehdä",
    "cmp.year.missing": "puuttuu",
    "cmp.year.overlaps": "päällekkäin",
    "cmp.year.ends": "päättyy",
    "cmp.year.partly": "osittain",
    "cmp.year.blocks": "estää",
    "cmp.year.check": "tarkistakaa",
    "cmp.year.ok": "kunnossa",
    "cmp.year.info": "tiedoksi",
    "cmp.year.ready": "Tarkistuksen perusteella kaikki on valmista tilikaudelle, jonka alkupäivä on {day}.",
    "cmp.year.partial": "Tarkistetuista kohdista ei puutu mitään päivään {day} mennessä. Tarkistamatta jäi: {number}.",
    "cmp.year.todo.one": "Valmistelut ovat kesken tilikaudelle, jonka alkupäivä on {day}. Jäljellä on {count} tehtävä.",
    "cmp.year.todo.few": "Valmistelut ovat kesken tilikaudelle, jonka alkupäivä on {day}. Jäljellä on {count} tehtävää.",
    "cmp.year.todo.many": "Valmistelut ovat kesken tilikaudelle, jonka alkupäivä on {day}. Jäljellä on {count} tehtävää.",
    "cmp.year.unknown": "En löytänyt tilikauden alkupäivää.",
    "cmp.year.unread": "En voinut tarkistaa kohdetta {name} ({reg}).",
    "cmp.year.manual": "Tarkistakaa asia Booksissa.",
    "cmp.year.fiscal": "Tilikausi",
    "cmp.year.absent": "Päivämäärälle {day} ei ole tilikautta.",
    "cmp.year.current": "Tilikausi alkoi {day}, mutta se puuttuu Booksista.",
    "cmp.year.none_set": "Booksiin ei ole määritetty yhtään tilikautta.",
    "cmp.year.gap": "Tilikausien välissä on katkos.",
    "cmp.year.overlap": "Tilikaudet menevät päällekkäin.",
    "cmp.year.confirm": "Tämän tilikauden asiakirjoja ei voi hyväksyä Booksissa.",
    "cmp.year.dates": "Tarkistakaa päivämäärät kohdasta {years}.",
    "cmp.year.add": "Lisätkää tilikausi kohdassa {years}.",
    "cmp.year.series": "Numerosarjat",
    "cmp.year.none": "Mikään numerosarja ei pääty. Mitään ei tarvitse lisätä.",
    "cmp.year.continue": "Käytössä olevia numerosarjoja {before}: {old}, {day}: {new}.",
    "cmp.year.until": "Voimassa viimeistä päivää {day}: {ranges}.",
    "cmp.year.extend": "Lisätkää uudelle vuodelle numerosarja.",
    "cmp.year.extend_many": "Lisätkää puuttuvat numerosarjat käsin.",
    "cmp.year.vat": "Alv-koodit",
    "cmp.year.valid.one": "Tarkistin {count} ALV-koodin. Se pysyy voimassa.",
    "cmp.year.valid.few": "Tarkistin {count} ALV-koodia. Yhdenkään voimassaolo ei pääty.",
    "cmp.year.valid.many": "Tarkistin {count} ALV-koodia. Yhdenkään voimassaolo ei pääty.",
    "cmp.year.successor": "Tarkistakaa, mitä koodeja käytätte jatkossa.",
    "cmp.year.lock": "Viimeinen lukittu päivä on {day}.",
    "cmp.year.blocked": "Books ei salli asiakirjoja, joiden päiväys on {day} tai aiempi.",
    "cmp.year.forward": "Kysykää neuvoa kirjanpitäjältänne. Päivämäärää voi siirtää vain myöhemmäksi.",
    "cmp.year.unlocked": "Yhtään kuukautta ei ole lukittu.",
    "cmp.year.documents": "Hyväksyttyjä: {yes}, hyväksymättömiä: {no}. {samples}",
    "cmp.year.wait": "Odottaa tilikauden lisäämistä.",
    "cmp.year.steps": "Järjestelmä > Toiminnot > Ylläpito > “{maintenance}” lisää tilikauden ja numerosarjat. Jos lisäätte tilikauden käsin, avatkaa Kirjanpito > Asetukset > {years}. Jos rekisterissä on useita numerosarjoja, lisätkää ne käsin. Yhteyden kautta ei voi muuttaa asetuksia.",
    "cmp.year.bank": "Jos käytätte pankkiyhteyttä, verkkolaskuja tai muuta liitettyä järjestelmää, lisätkää uusi tilikausi ennen vanhan päättymistä.",
    "cmp.year.scope": "En tarkistanut henkilön kortin numerosarjoja, oletusnumerosarjoja, ennakkomaksuasetusta, raporttikausia, tulostiliä enkä palkanlaskennan asetuksia ja numerosarjoja. Katsokaa vironkielinen ohje – {link}",
    "cmp.year.IVCash": "Kassalaskut",
    "cmp.year.SD": "varasto-otot",
    "cmp.year.StockMov": "varastosiirrot",
    "cmp.year.Ret": "palautetut tuotteet",
    "cmp.year.RetPU": "palautetut tuotteet toimittajalle",
    "cmp.year.StockTake": "varastovertailu",
    "cmp.year.CO": "Sopimukset",
    "cmp.year.CLIn": "Kassa sisään",
    "cmp.year.CLOut": "Kassa ulos",
    "cmp.year.Prod": "tuotannot",
    "cmp.year.SVO": "huoltotilaukset",
    "cmp.year.WO": "työmääräimet",
    "cmp.year.PR": "projektit",
    "cmp.year.rate": "Valuuttakurssi {day}, {code}",
    "cmp.year.rate_ok": "OK",
    "cmp.year.rate_count": "Päivälle {day} on syötetty {n}/{total} valuuttakurssia.",
    "cmp.year.not_yet": "ei vielä syötetty",
    "cmp.year.rate_action": "Syöttäkää kurssit kohdassa Järjestelmä > Rekisterit > Vaihtokurssit.",
    "cmp.year.rate_note": "Jos kyseisen päivän kurssi puuttuu, Books käyttää viimeisintä sitä edeltävää kurssia, yleensä ilman varoitusta. Tarkistan kurssien päivämäärät ja muutokset. Jätän pois toimittajille maksetut ennakot ja tilit, joiden kortilla ei ole valuuttaa. {link}",
    "cmp.year.rate_unread": "Tarkistus ei onnistunut ({name}).",
    "cmp.year.sales": "Maksamattomat myyntilaskut",
    "cmp.year.purchases": "Maksamattomat ostolaskut",
    "cmp.year.prepayments": "Asiakkailta saadut ennakkomaksut",
    "cmp.year.accounts": "Valuuttatilit",
    "cmp.year.base": "perusvaluutat",
    "cmp.year.base_rates": "Perusvaluuttojen kurssit",
    "cmp.year.rates": "valuuttakurssit",
    "cmp.year.base_action": "Tarkistakaa perusvaluuttojen välinen kurssi Booksissa.",
    "cmp.year.age.one": "{count} päivä aiemmin",
    "cmp.year.age.few": "{count} päivää aiemmin",
    "cmp.year.age.many": "{count} päivää aiemmin",
    "cmp.year.no_rate": "En löytänyt kurssia tälle päivälle enkä sitä edeltävältä ajalta",
    "cmp.year.jump": "Kurssi muuttui yli 8 %",
    "cmp.year.old": "Tilikauden lopussa yli viikon vanha",
    "cmp.accrual.title": "Kirjaamatta jääneet jaksotukset",
    "cmp.accrual.question": "Mitkä jaksotusrivit ovat jääneet kirjaamatta, vaikka kirjauspäivä on mennyt?",
    "cmp.accrual.spec.date": "Kirjaukset tähän päivään asti (oletus: eilinen)",
    "cmp.accrual.spec.from": "Simulaatioiden alkupäivä",
    "cmp.accrual.simulation": "Simulaatio",
    "cmp.accrual.origin": "Alkuperäinen lasku",
    "cmp.accrual.due": "Kirjauspäivä",
    "cmp.accrual.amount": "Summa",
    "cmp.accrual.note": "Huomautus",
    "cmp.accrual.as_of": "Kirjaamatta jääneet jaksotukset, tilanne {day}",
    "cmp.accrual.bad": "Käyttäkää muotoa YYYY-MM-DD. Alkupäivä ei saa olla myöhempi kuin tämä päivä eikä myöhempi kuin valittu loppupäivä.",
    "cmp.accrual.years": "En löytänyt edellistä tilikautta. Antakaa simulaatioiden alkupäivä.",
    "cmp.accrual.unread": "Tarkistus ei onnistunut ({name}).",
    "cmp.accrual.simulations": "simulaatioiden kirjaukset, lukuraja 5 000 simulaatiota",
    "cmp.accrual.older": "aiempien simulaatioiden määrä",
    "cmp.accrual.locks": "tositteiden lukitus",
    "cmp.accrual.purchase": "Ostolasku",
    "cmp.accrual.sales": "Myyntilasku",
    "cmp.accrual.missing": "Laskua ei löytynyt",
    "cmp.accrual.unchecked": "Laskua ei tarkistettu",
    "cmp.accrual.invalid": "Mitätöity lasku",
    "cmp.accrual.credit": "Hyvityslasku",
    "cmp.accrual.stage": "Tilikauden lopun oikaisu, vaihe {n}",
    "cmp.accrual.difference": "Debetin ja kreditin erotus on {amount}",
    "cmp.accrual.locked": "Lukittu kuukausi",
    "cmp.accrual.outside": "Päivä on Booksin tilikausien ulkopuolella",
    "cmp.accrual.due_count.one": "{count} jaksotus ({total}) on kirjaamatta, vaikka kirjauspäivä on mennyt. Ostolaskuista: {p} ({purchase}). Myyntilaskuista: {s} ({sales}). Kirjauspäivä oli {oldest}.",
    "cmp.accrual.due_count.few": "{count} jaksotusta ({total}) on kirjaamatta, vaikka kirjauspäivä on mennyt. Ostolaskuista: {p} ({purchase}). Myyntilaskuista: {s} ({sales}). Varhaisin kirjauspäivä oli {oldest}.",
    "cmp.accrual.due_count.many": "{count} jaksotusta ({total}) on kirjaamatta, vaikka kirjauspäivä on mennyt. Ostolaskuista: {p} ({purchase}). Myyntilaskuista: {s} ({sales}). Varhaisin kirjauspäivä oli {oldest}.",
    "cmp.accrual.none": "Tarkistetuissa simulaatioissa ei ole laskuista tehtyjä jaksotuksia, jotka olisi pitänyt jo kirjata.",
    "cmp.accrual.drafts.one": "{count} kirjauksella ({total}) ei ole laskua. Kirjauspäivä oli {oldest}. Tarkistakaa ennen kirjaamista, onko kyse luonnoksesta tai suunnitelmasta.",
    "cmp.accrual.drafts.few": "Lisäksi {count} kirjausta ({total}) on laskuun perustumattomissa simulaatioissa ({sims}). Varhaisin kirjauspäivä oli {oldest}. Tarkistakaa ennen kirjaamista, ovatko ne luonnoksia tai suunnitelmia.",
    "cmp.accrual.drafts.many": "Lisäksi {count} kirjausta ({total}) on laskuun perustumattomissa simulaatioissa ({sims}). Varhaisin kirjauspäivä oli {oldest}. Tarkistakaa ennen kirjaamista, ovatko ne luonnoksia tai suunnitelmia.",
    "cmp.accrual.uneven.one": "Books ei voi luoda tasapainoista tositetta {count} kirjauksesta. Debet ja kredit eivät täsmää.",
    "cmp.accrual.uneven.few": "Books ei voi luoda tasapainoisia tositteita {count} kirjauksesta. Debet ja kredit eivät täsmää.",
    "cmp.accrual.uneven.many": "Books ei voi luoda tasapainoisia tositteita {count} kirjauksesta. Debet ja kredit eivät täsmää.",
    "cmp.accrual.stages.one": "Luettelossa näkyy erikseen {count} tilikauden lopun oikaisu.",
    "cmp.accrual.stages.few": "Luettelossa näkyy erikseen {count} tilikauden lopun oikaisua.",
    "cmp.accrual.stages.many": "Luettelossa näkyy erikseen {count} tilikauden lopun oikaisua.",
    "cmp.accrual.range": "Tarkistin simulaatiot päivästä {day} alkaen. Jos haluatte mukaan vanhemmatkin, antakaa aiempi alkupäivä.",
    "cmp.accrual.older_count.one": "Booksissa on {count} vanhempi simulaatio.",
    "cmp.accrual.older_count.few": "Vanhempia simulaatioita Booksissa: {count}.",
    "cmp.accrual.older_count.many": "Vanhempia simulaatioita Booksissa: {count}.",
    "cmp.accrual.menu": "Kirjatkaa kohdassa Kirjanpito > Rekisterit > Simulaatiot > Luo > Luo tapahtuma tai Kirjanpito > Toiminnot > Ylläpito > Luo jaksotettuja tositteita.",
    "cmp.deliver.name": "Mitä voidaan toimittaa tänään",
    "cmp.deliver.question": "Mitä voin toimittaa tänään? Mitkä tilaukset voidaan lähettää nyt?",
    "cmp.deliver.spec.item": "Tuotekoodi: näytä vain tilaukset, joilla tämä tuote on",
    "cmp.deliver.spec.customer": "Asiakaskoodi: näytä vain tämän asiakkaan tilaukset",
    "cmp.deliver.answer": "Voiko lähteä tänään",
    "cmp.deliver.missing": "Mitä puuttuu",
    "cmp.deliver.full": "kokonaan",
    "cmp.deliver.part": "osittain",
    "cmp.deliver.none": "ei lainkaan",
    "cmp.deliver.confirm": "vain toimitus hyväksyttävä",
    "cmp.deliver.stopped": "pysäytetty",
    "cmp.deliver.unchecked": "tarkistamatta",
    "cmp.deliver.sum": "Tilaukset tänään: kokonaan voidaan toimittaa {full}, osittain {part}, ei lainkaan {none}.",
    "cmp.deliver.sum_confirm": "Vain toimitus on vielä hyväksyttävä: {n}.",
    "cmp.deliver.sum_stopped": "Pysäytetty, koska asiakas on pidossa tai suljettu: {n}.",
    "cmp.deliver.sum_unchecked": "Tarkistamatta, koska rivillä on tuotepuutuote tai variaatio tai tuotekortti puuttuu: {n}.",
    "cmp.deliver.shared": "Booksin raportti ”Toimitusmahdollisuus” voi näyttää enemmän tilauksia, koska se lupaa saman varaston jokaiselle tilaukselle. Tässä jokainen kappale annetaan vain yhdelle tilaukselle.",
    "cmp.deliver.scarce": "{item}: tarve {wanted}, vapaana {free}",
    "cmp.deliver.order": "Useampi tilaus tarvitsee samaa tuotetta: {items}. Varattu tilaus on ensimmäinen, sitten aikaisin suunniteltu päivä. Jos sitä ei ole, ratkaisee tilauspäivä.",
    "cmp.deliver.elsewhere": "muissa varastoissa on {q}",
    "cmp.deliver.wait": "toimitus {n} on hyväksymättä",
    "cmp.deliver.day": "Books ei hyväksy tämän päivän päivämäärää: myöhempi varastokirjaus {day}",
    "cmp.deliver.later": "Books ei hyväksy näille tuotteille tämän päivän päivämäärää, koska niistä on myöhempi varastokirjaus: {items}.",
    "cmp.deliver.serial": "Lisätkää sarja- tai eränumero ennen toimituksen hyväksymistä. Tilauksia: {orders}.",
    "cmp.deliver.main": "Tilauksia ilman varastoa: {n}. Käytin niille päävarastoa {main}.",
    "cmp.deliver.basis": "Mukana ovat varastotuotteet tilauksilla, jotka Books on merkinnyt avoimiksi. Myös hyväksymättömät tilaukset ovat mukana.",
    "cmp.deliver.no_orders": "En löytänyt avointa tilausta, jolla olisi tuotteita toimittamatta.",
    "cmp.deliver.unreadable": "En voi sanoa, mitä voidaan toimittaa, koska en voinut lukea: {names}.",
    "cmp.deliver.unread": "Tarkistamatta jäi: {names}. Tämä voi muuttaa vastausta.",
    "cmp.deliver.read_orders": "avoimet myyntitilaukset",
    "cmp.deliver.read_deliveries": "hyväksymättömät toimitukset",
    "cmp.deliver.read_plans": "suunniteltujen päivien asetus",
    "cmp.deliver.read_reservations": "varaston varaukset",
    "cmp.serial.name": "Missä tämä sarja- tai eränumero on",
    "cmp.serial.question": "Missä tämä sarja- tai eränumero on, kuka sen osti ja milloin se tuli varastoon?",
    "cmp.serial.spec.serial": "Sarja- tai eränumero, osa numerosta riittää. Säilyttäkää alun nollat, esimerkiksi \"00123\"",
    "cmp.serial.spec.item": "Tuotekoodi",
    "cmp.serial.spec.days": "Montako päivää eteenpäin (oletus 90)",
    "cmp.serial.spec.location": "Varaston koodi",
    "cmp.serial.bad": "Antakaa arvo tekstinä: {field}.",
    "cmp.serial.one": "Antakaa yksi sarja- tai eränumero, ei numeroväliä.",
    "cmp.serial.bad_days": "Antakaa päivien määrä kokonaislukuna väliltä 0–{most}.",
    "cmp.serial.title": "Sarja- tai eränumero {number}",
    "cmp.serial.item": "Tuote",
    "cmp.serial.item_name": "Nimi",
    "cmp.serial.number": "Sarja- tai eränumero",
    "cmp.serial.what": "Mitä",
    "cmp.serial.contact": "Asiakas tai toimittaja",
    "cmp.serial.best": "Parasta ennen",
    "cmp.serial.days": "Päiviä jäljellä",
    "cmp.serial.value": "Arvo",
    "cmp.serial.state": "Tila",
    "cmp.serial.now": "Nyt varastossa",
    "cmp.serial.sold": "Myyty, rekisterin ”Tunnetut sarjanrot” mukaan",
    "cmp.serial.waiting": "{kind}, hyväksymättä",
    "cmp.serial.pieces": "määrä {q}",
    "cmp.serial.in_stock": "Tuote {item}, numero {number}. Varastossa varastoittain: {places}.",
    "cmp.serial.gone": "Tuote {item}, numero {number}. Sitä ei ole varastossa.",
    "cmp.serial.found": "Tuote {item}, numero {number}.",
    "cmp.serial.below": "Negatiivinen määrä tarkoittaa, että tavara lähti tästä varastosta, vaikka sitä ei ollut kirjattu sinne tällä numerolla. Tarkistakaa numero saapuvalta toimitukselta.",
    "cmp.serial.came": "Tuli varastoon: {items}.",
    "cmp.serial.bought": "Ostaja: {items}.",
    "cmp.serial.back": "Se myytiin, mutta se palautui tai hyvitettiin.",
    "cmp.serial.returned": "Palautui: {items}.",
    "cmp.serial.no_customer": "Seuraavista asiakirjoista ei voitu lukea asiakastietoja: {items}.",
    "cmp.serial.left": "Lähti varastosta ilman myyntiä: {items}.",
    "cmp.serial.known": "Rekisterin ”Tunnetut sarjanrot” mukaan myyty: {who}, {day}.",
    "cmp.serial.known_undated": "Rekisterissä ”Tunnetut sarjanrot” asiakas on {who}, mutta myyntipäivä puuttuu.",
    "cmp.serial.known_back": "Se on nyt varastossa, joten se on voinut palautua. Tarkistakaa asia.",
    "cmp.serial.warranty": "Takuu voimassa {day} asti.",
    "cmp.serial.no_document": "ilman asiakirjan numeroa",
    "cmp.serial.no_sale": "Tuotehistoriassa ei näy tämän numeron myyntiä. Myynti voi olla historiaa vanhempi.",
    "cmp.serial.no_way": "Tuotehistoriasta ei näy, miten se lähti varastosta tai kuka sen osti. Myynti voi olla historiaa vanhempi.",
    "cmp.serial.draft": "Vielä hyväksymättä: {document}.",
    "cmp.serial.items": "Sama numero on {n} tuotteella: {items}. Antakaa tuotekoodi, jos haluatte nähdä vain yhden.",
    "cmp.serial.other_item": "Tuotteella {item} ei ole numeroa {number}. Se on tuotteella: {items}.",
    "cmp.serial.several": "Numeroita, joissa on ”{part}”: {n}. Mitä niistä tarkoitatte?",
    "cmp.serial.not_found": "Sarja- ja eränumerokohtaisista varastosaldoista tai rekisteristä ”Tunnetut sarjanrot” ei löytynyt sarja- tai eränumeroa, joka sisältäisi merkkijonon ”{number}”. Täsmälleen tätä numeroa ei ole myöskään tuotehistoriassa, hyväksymättömillä toimituksilla eikä hyväksymättömillä saapuvilla toimituksilla.",
    "cmp.serial.unreadable": "En löytänyt numeroa {number}, mutta en voinut tarkistaa kaikkea. Lukematta jäi: {names}.",
    "cmp.serial.unread": "Tarkistamatta jäi: {names}. Tämä voi muuttaa vastausta.",
    "cmp.serial.cap": "Tämä numero on {all} asiakirjalla. Avasin niistä {n} aloittaen myyntiasiakirjoista. Muut ovat luettelossa ilman nimeä.",
    "cmp.serial.read_stock": "varastosaldo sarja- ja eränumeroittain",
    "cmp.serial.read_known": "rekisteri ”Tunnetut sarjanrot”",
    "cmp.serial.read_drafts_SHVc": "hyväksymättömät toimitukset",
    "cmp.serial.read_drafts_PUVc": "hyväksymättömät saapuvat toimitukset",
    "cmp.serial.read_documents": "osa asiakirjoista",
    "cmp.serial.read_places": "varastot",
    "cmp.serial.expiring.name": "Pian vanhenevat tavarat",
    "cmp.serial.expiring.question": "Mitkä erät vanhenevat pian tai ovat jo vanhentuneet?",
    "cmp.serial.expiring.title": "Varastossa olevat tavarat, joiden parasta ennen -päivä on viimeistään {day}",
    "cmp.serial.expiring.expired": "vanhentunut",
    "cmp.serial.expiring.expiring": "vanhenee pian",
    "cmp.serial.expiring.sum_expired": "Vanhentunut, mutta vielä varastossa: {n}, arvo {value}. {items}.",
    "cmp.serial.expiring.sum_expiring": "Vanhenee {day} mennessä: {n}, arvo {value}. {items}.",
    "cmp.serial.expiring.no_expired": "Varastossa ei ole vanhentunutta tavaraa.",
    "cmp.serial.expiring.no_expiring": "Mikään varastossa oleva tavara ei vanhene {day} mennessä.",
    "cmp.serial.expiring.unpriced": "Ilman kustannushintaa, joten puuttuu arvosta: {n}.",
    "cmp.serial.expiring.unknown": "Tätä koodia ei löytynyt Booksista: {field} {code}.",
    "cmp.serial.expiring.unreadable": "En voi vastata, koska en voinut lukea: {names}. Antakaa tuotekoodi, niin luettavaa on vähemmän.",
    "cmp.serial.expiring.basis": "Mukana on vain sarja- tai eränumerollinen tavara, jolla on parasta ennen -päivä. Tavara, jonka viimeinen päivä on tänään, ei ole vielä vanhentunut. Arvo on määrä kertaa numeron kustannushinta.",
    "cmp.way.name": "Toimittajilta tulossa olevat tuotteet",
    "cmp.way.question": "Mikä on toimittajilta myöhässä? Mitä tuotteita saapuu tällä viikolla ja kuka niitä odottaa? Milloin tämän myyntitilauksen tuotteet saapuvat?",
    "cmp.way.spec.days": "Montako päivää eteenpäin (oletus 7)",
    "cmp.way.spec.item": "Tuotekoodi: näytä vain tämä tuote",
    "cmp.way.spec.supplier": "Toimittajan koodi: näytä vain tämä toimittaja",
    "cmp.way.spec.order": "Myyntitilauksen numero: milloin sen tuotteet saapuvat?",
    "cmp.way.purchase": "Ostotilaus",
    "cmp.way.supplier": "Toimittaja",
    "cmp.way.left": "Vielä saamatta",
    "cmp.way.planned": "Suunniteltu päivä",
    "cmp.way.state": "Tila",
    "cmp.way.who": "Kuka odottaa",
    "cmp.way.ordered": "Tilattu",
    "cmp.way.late": "myöhässä",
    "cmp.way.soon": "pian",
    "cmp.way.confirm": "saapuva toimitus hyväksymättä",
    "cmp.way.later": "myöhemmin",
    "cmp.way.none": "ei päivää",
    "cmp.way.sum": "Ostotilaukset, joilta tuotteita on vielä saamatta: myöhässä {late}, viimeistään {until} saapuu {soon}, myöhemmin {later}, ilman suunniteltua päivää {none}.",
    "cmp.way.nothing": "En löytänyt avointa ostotilausta, jolta tuotteita on vielä saamatta.",
    "cmp.way.waiting": "Näitä tuotteita odottavat myyntitilaukset: {n}.",
    "cmp.way.nobody": "Mikään avoin myyntitilaus ei odota näitä tuotteita.",
    "cmp.way.held": "Tuotteet ovat jo saapuvassa toimituksessa, jota ei ole hyväksytty. Ostotilaukset (saapuvat toimitukset): {items}. Tarkistakaa saapuva toimitus ja hyväksykää se.",
    "cmp.way.undated": "Ilman suunniteltua päivää en näe, ovatko tuotteet myöhässä. Lisätkää suunniteltu toimituspäivä ostotilaukselle tai sen riville.",
    "cmp.way.undated_shown": "Ostotilauksia ilman päivää on {n}, ja luettelossa niistä on {shown}: ne, joiden tuotteita asiakas odottaa, ja uusimmat. Muut näette kysymällä tuotteen tai toimittajan mukaan.",
    "cmp.way.words": "Näiden suunniteltu päivä on viikkonumero tai teksti, joten en voi sanoa, ovatko ne myöhässä: {items}.",
    "cmp.way.plain": "Pois on jätetty rivit, joiden tuotetta ei pidetä varastossa: {n}.",
    "cmp.way.drafts": "Pois on jätetty hyväksymättömät ostotilaukset: {n}.",
    "cmp.way.basis": "Myyntitilauksiin käytetään ensin vapaana oleva varastosaldo. Loput tuotteet tulevat ostotilauksilta, joista ensimmäisenä käytetään sitä, jolla on aikaisin suunniteltu toimituspäivä.",
    "cmp.way.more": "ja vielä {n}",
    "cmp.way.unreadable": "En voi sanoa, mitä on tulossa, koska en voinut lukea: {names}.",
    "cmp.way.who_unread": "En voinut tarkistaa, kuka tuotteita odottaa, koska en voinut lukea: {names}.",
    "cmp.way.order_unreadable": "En voi sanoa, milloin myyntitilauksen {order} tuotteet saapuvat, koska en voinut lukea: {names}.",
    "cmp.way.read_purchase": "avoimet ostotilaukset",
    "cmp.way.read_receipts": "hyväksymättömät saapuvat toimitukset",
    "cmp.way.alone": "Antakaa myyntitilauksen numero ilman tuotetta ja toimittajaa.",
    "cmp.way.day": "suunniteltu {day}",
    "cmp.way.day_late": "suunniteltu {day}, jo myöhässä",
    "cmp.way.from": "{item}: {q} ostotilaukselta {n} ({when})",
    "cmp.way.order_waits": "Myyntitilaus {order} odottaa tuotteita toimittajilta. {items}.",
    "cmp.way.order_last": "Viimeiset näistä tuotteista on suunniteltu päivälle {day}.",
    "cmp.way.order_taken": "Avoimilla ostotilauksilla ei ole tarpeeksi tuotteita tälle myyntitilaukselle. Puuttuu: {items}.",
    "cmp.way.order_missing": "Näitä tuotteita ei ole millään avoimella ostotilauksella: {items}.",
    "cmp.way.order_full": "Myyntitilaus {order} ei odota toimittajaa. Vapaana oleva varastosaldo kattaa kaiken, mitä on vielä toimittamatta.",
    "cmp.way.order_confirm": "Myyntitilaus {order} ei odota toimittajaa. Vain toimitus on vielä hyväksyttävä: {n}.",
    "cmp.way.order_stopped": "Myyntitilaus {order} on pysäytetty, joten se ei saa tuotteita. Syy: {why}.",
    "cmp.way.order_unknown": "En löytänyt avointa myyntitilausta {order}, jolla olisi varastotuotteita toimittamatta.",
    "cmp.twice.name": "Lähtikö tavara varastosta kahdesti tai ei lainkaan",
    "cmp.twice.question": "Lähtikö tavaraa varastosta kahdesti? Mitkä laskutetut tuotteet eivät ole lähteneet varastosta?",
    "cmp.twice.spec.sStartDate": "Laskun päivä alkaen (oletus kolme kuukautta sitten)",
    "cmp.twice.spec.sEndDate": "Laskun päivä asti (oletus tänään)",
    "cmp.twice.bad": "Antakaa päivät muodossa VVVV-KK-PP. Alkupäivä ei saa olla tämän päivän eikä loppupäivän jälkeen.",
    "cmp.twice.title": "Varastosta kahdesti tai ei lainkaan lähteneet tuotteet, laskut {start} – {end}",
    "cmp.twice.quantity": "Määrä",
    "cmp.twice.pair": "lasku {invoice} ja toimitus {delivery}",
    "cmp.twice.sum_twice": "Sama tuote lähti varastosta kahdesti: {items}.",
    "cmp.twice.sum_none": "En löytänyt tuotteita, jotka olisivat lähteneet varastosta kahdesti.",
    "cmp.twice.sum_unsure": "En voi sanoa, lähtikö tavaraa varastosta kahdesti, koska en voinut tarkistaa kaikkea.",
    "cmp.twice.sum_check": "Mahdollisesti kahdesti, tarkistakaa: {items}.",
    "cmp.twice.sum_ahead": "Laskutettu, mutta vielä varastossa: {items}.",
    "cmp.twice.no_delivery": "ei toimitusta",
    "cmp.twice.twice": "Kahdesti: sekä toimitus että lasku vähensivät varastoa",
    "cmp.twice.twice_do": "Tarkistakaa laskulle käsin lisätty rivi. Jos tavara lähti kerran, varastosaldo on liian pieni.",
    "cmp.twice.check": "Tarkistakaa: saman asiakkaan toimitus ilman tilausta vei saman määrän",
    "cmp.twice.check_do": "Tarkistakaa, onko kyse yhdestä myynnistä. Jos on, varastosaldo on liian pieni.",
    "cmp.twice.wait": "Vielä varastossa: toimitus on hyväksymättä",
    "cmp.twice.wait_do": "Hyväksykää toimitus, kun tavara lähtee.",
    "cmp.twice.none": "Vielä varastossa: tilauksella ei ole toimitusta näille tuotteille",
    "cmp.twice.none_do": "Tehkää tilauksesta toimitus, kun tavara lähtee.",
    "cmp.twice.still": "Laskuja ilman tilausta, jotka eivät muuttaneet varastoa: {n}. Tämä on oikein, jos tavara lähtee toimituksella. Jos sen pitäisi lähteä laskulla, valinta ”Päivitä varasto” puuttui.",
    "cmp.twice.old": "Laskuja, joita en arvioinut, koska niitä ei ole tuotteen historiassa: {n}, uusin {day}.",
    "cmp.twice.rule": "Käytin todisteena tuotteen historiaa, en laskun valintaa ”Päivitä varasto”. Valinnasta huolimatta tilauksesta tehty rivi ei vähennä varastoa, mutta käsin lisätty rivi vähentää.",
    "cmp.twice.unreadable": "En voi vastata, koska en voinut lukea: {names}. Kokeilkaa lyhyempää jaksoa.",
    "cmp.twice.unread": "Tarkistamatta jäi: {names}. Tapauksia voi olla enemmän.",
    "cmp.twice.read_invoices": "myyntilaskut",
    "cmp.twice.read_deliveries": "toimitukset",
    "cmp.twice.read_returns": "palautukset asiakkailta",
    "cmp.twice.read_orders": "avoimet myyntitilaukset",
    "cmp.value.name": "Varaston arvo ja varastotili",
    "cmp.value.question": "Miksi varaston arvo ei täsmää taseen varastotilin kanssa?",
    "cmp.value.spec.date": "Päivä (oletus tänään)",
    "cmp.value.spec.sStartDate": "Alkupäivä, kun verrataan vain yhden jakson muutoksia",
    "cmp.value.bad": "Antakaa päivät muodossa VVVV-KK-PP. Päivä ei saa olla tämän päivän jälkeen, eikä alkupäivä saa olla sen jälkeen.",
    "cmp.value.title": "Varaston arvo ja varastotili, {day}",
    "cmp.value.title_period": "Varaston arvon ja varastotilin muutokset, {start} – {end}",
    "cmp.value.text": "Tuote tai teksti",
    "cmp.value.stock": "Varastossa",
    "cmp.value.account": "Tilillä",
    "cmp.value.difference": "Erotus",
    "cmp.value.cause": "Syy",
    "cmp.value.do": "Mitä tehdä",
    "cmp.value.journal": "Käsin tehty tosite",
    "cmp.value.documents": "Asiakirjoja: {n}",
    "cmp.value.sum": "Varaston arvo {day} on tuotehistorian mukaan {stock}. Varastotilillä ({codes}) on {account}. Erotus on {difference}.",
    "cmp.value.sum_period": "Jaksolla {start} – {day} varaston arvo muuttui {stock} verran. Varastotilin ({codes}) saldo muuttui {account} verran. Erotus on {difference}.",
    "cmp.value.cut": "Tämä ei ole koko erotus. En voinut lukea kaikkia vanhempia asiakirjoja ja tositteita, joten vertasin vain päivästä {day} alkaen. Sitä aikaisempaa erotusta en tutkinut. Jos haluatte katsoa kauemmas, antakaa lyhyempi jakso, jolla on alku- ja loppupäivä.",
    "cmp.value.before": "En tutkinut erotusta, joka on syntynyt ennen päivää {day}.",
    "cmp.value.no_sheet": "En voinut lukea tasetta, joten tilin summa on laskettu tositteista. Taseessa voi olla toinen summa.",
    "cmp.value.off_sheet": "Taseessa ei näy tiliä {codes}. Sen summa on tässä laskettu tositteista.",
    "cmp.value.opening": "Alkusaldo ilman asiakirjoja: varastossa {stock} ja tilillä {account}, erotus {difference}. {do}",
    "cmp.value.group": "{cause}: {detail}. Erotus {sum}. {do}",
    "cmp.value.months": "Asiakirjojen suurimmat erotukset kuukausittain: {months}.",
    "cmp.value.same": "Asiakirjoja, joiden summa on sama varastossa ja tilillä: {n}.",
    "cmp.value.equal": "En löytänyt asiakirjaa, jonka summat eroavat.",
    "cmp.value.list": "Raportti ”Varastoluettelo” voi näyttää eri arvon kuin tuotehistoria. {parts}",
    "cmp.value.list_closed": "Siinä ei ole suljettuja tuotteita, tässä {amount}.",
    "cmp.value.list_part": "Tarkistin vain {n} arvoltaan suurinta tuotetta.",
    "cmp.value.list_below": "Tuotteita, joiden määrä on alle nollan: {n}. Raportti laskee niiden arvon toisin.",
    "cmp.value.rule": "Erotus = varasto miinus tili. Älkää poistako varastoasiakirjoja tai peruuttako niiden hyväksyntää erotuksen korjaamiseksi. Myös raportti ”Tietuetarkistus” vertaa asiakirjoja niiden tositteisiin.",
    "cmp.value.unreadable": "En voi verrata, koska en voinut lukea: {names}.",
    "cmp.value.shorter": "Antakaa lyhyempi jakso, jolla on alku- ja loppupäivä.",
    "cmp.value.unread": "Tarkistamatta jäi: {names}. Tämä voi muuttaa vastausta.",
    "cmp.value.no_account": "Varastotiliä ei ole asetuksessa ”Tiliöinti, varasto”, varastolla eikä tuoteryhmällä. Minulla ei ole mitään, mihin verrata varastoa.",
    "cmp.value.read_accounts": "asetus ”Tiliöinti, varasto”",
    "cmp.value.read_warehouses": "varastojen varastotilit",
    "cmp.value.read_groups": "tuoteryhmien varastotilit",
    "cmp.value.read_costs": "asetus ”Kustannustiliöinti”",
    "cmp.value.read_years": "tilikaudet",
    "cmp.value.read_entries": "pääkirjan tositteet",
    "cmp.value.read_openings": "alkusaldot",
    "cmp.value.cause.opening": "Alkusaldo ilman asiakirjoja",
    "cmp.value.do.opening": "Pyytäkää kirjanpitäjää vertaamaan varaston alkusaldoa tilin alkusaldoon.",
    "cmp.value.cause.no_entry": "Asiakirjalla ei ole tositetta pääkirjassa",
    "cmp.value.do.no_entry": "Tosite on poistettu tai jäänyt tekemättä. Luokaa se kirjanpitäjän kanssa ylläpitotoiminnolla ”Luo Kirjanpidontosite”.",
    "cmp.value.cause.setting": "Ei tositetta: asetus ”Tositemuodostus - Esijärj.” ei tee sitä tälle asiakirjalle",
    "cmp.value.do.setting": "Tarkistakaa kirjanpitäjän kanssa asetuksen ”Tositemuodostus - Esijärj.” valinta ja alkupäivä.",
    "cmp.value.cause.other_account": "Tositteella ei ole varastotiliä",
    "cmp.value.do.other_account": "Avatkaa tosite ja tarkistakaa sen tilit. Tiliä on muutettu tai kustannusta ei ole kirjattu.",
    "cmp.value.cause.amount": "Tositteen summa on eri",
    "cmp.value.do.amount": "Verratkaa asiakirjan kustannusta tositteeseen. Tositetta on muutettu tai kustannus on laskettu myöhemmin uudelleen.",
    "cmp.value.cause.no_stock": "Tosite on varastotilillä, mutta varasto ei muuttunut",
    "cmp.value.do.no_stock": "Avatkaa asiakirja. Tarkistakaa, onko se hyväksytty ja miksi se ei muuttanut varastoa.",
    "cmp.value.cause.date": "Asiakirjalla ja tositteella on eri päivä",
    "cmp.value.do.date": "Verratkaa päiviä. Erotus poistuu, kun molemmat päivät ovat jakson sisällä.",
    "cmp.value.cause.manual": "Varastotilille on tehty tosite käsin",
    "cmp.value.do.manual": "Kysykää kirjanpitäjältä, miksi tosite on varastotilillä.",
    "cmp.value.cause.other": "Varastotiliä käyttää asiakirja, joka ei muuta varastoa",
    "cmp.value.do.other": "Avatkaa asiakirja ja tarkistakaa sen rivien tili.",
    "cmp.value.stock_document": "Muu varastoasiakirja",
    "cmp.value.cause.unknown": "Varastoasiakirja, jonka tositetta en pysty tunnistamaan",
    "cmp.value.do.unknown": "Avatkaa asiakirja ja etsikää sen tosite.",
    "cmp.value.cause.unchecked": "En voinut tarkistaa, onko asiakirjalla tai sen tositteella aikaisempi päivä",
    "cmp.value.do.unchecked": "Avatkaa asiakirja ja verratkaa sen päivää tositteen päivään.",
    "cmp.value.cause.on_invoice": "Toimitus ja lasku on tehty eri aikaan",
    "cmp.value.do.on_invoice": "Asetuksen ”Kustannustiliöinti” mukaan kustannuksen kirjaa lasku eikä toimitus. Tarkistakaa toimitukset, joilla ei ole laskua.",
    "cmp.value.cause.rounding": "Pyöristys, enintään 0,05 asiakirjaa kohden",
    "cmp.value.do.rounding": "Ei mitään.",
    "cmp.confirm.name": "Miksi tätä varastoasiakirjaa ei voi hyväksyä",
    "cmp.confirm.question": "Miksi en voi hyväksyä toimitusta 176? Millä päivämäärällä sen voi hyväksyä?",
    "cmp.confirm.spec.document": "delivery (toimitus), receipt (saapuva toimitus) tai movement (varastosiirto)",
    "cmp.confirm.spec.number": "Asiakirjan numero",
    "cmp.confirm.bad": "Antakaa document = delivery, receipt tai movement ja yhden asiakirjan numero.",
    "cmp.confirm.title": "{document}: miksi sitä ei voi hyväksyä",
    "cmp.confirm.cause": "Syy",
    "cmp.confirm.where": "Missä",
    "cmp.confirm.missing": "Tätä asiakirjaa ei löytynyt: {document}.",
    "cmp.confirm.unreadable": "Tätä asiakirjaa ei voitu lukea: {document}.",
    "cmp.confirm.confirmed": "{document} on jo hyväksytty.",
    "cmp.confirm.stopped": "{document}: Books ei hyväksy sitä nyt. Syy: {reason}.",
    "cmp.confirm.setting": "{document}: asetuksenne eivät salli hyväksyntää nyt. Syy: {reason}.",
    "cmp.confirm.more": "Taulukossa on muitakin syitä. Books näyttää ne yksi kerrallaan. Korjatkaa kaikki taulukossa mainitut ongelmat.",
    "cmp.confirm.unsure": "{document}: en pysty sanomaan, miksi sitä ei voi hyväksyä. Tarkistamatta jäi: {names}.",
    "cmp.confirm.nothing": "{document}: en löytänyt syytä, joka estäisi hyväksynnän. Tarkistin: {names}.",
    "cmp.confirm.checked_delivery": "asiakas, varastot, sarja- ja eränumerot, määrät, päivämäärä",
    "cmp.confirm.checked_receipt": "toimittaja, tuotteet, ostotilaus, varastot, sarja- ja eränumerot, määrät, päivämäärä",
    "cmp.confirm.checked_movement": "onko tavara lähetetty, määrät, päivämäärä",
    "cmp.confirm.earliest": "Aikaisin sopiva päivämäärä on {day}.",
    "cmp.confirm.today": "Books merkitsee asiakirjaan hyväksynnän yhteydessä tämän päivän päivämäärän. Asetus ”Aseta toimitus ja varastosiirtopäivä hyväksyntäpäiväksi” on käytössä.",
    "cmp.confirm.earlier": "Asetus ”Ohita hyväksymättömät tietueet” ei ole käytössä. Silloin myös aiempi hyväksymätön varastoasiakirja voi estää hyväksynnän. Kysykää minulta, mitkä varastoasiakirjat ovat hyväksymättä.",
    "cmp.confirm.rights": "En näe käyttöoikeuksia enkä sitä, mikä estää kirjanpidon tositteen luomisen. Jos Books näyttää ilmoituksen, kopioikaa sen teksti tähän.",
    "cmp.confirm.check_settings": "varaston asetukset",
    "cmp.confirm.check_contact": "kontaktikortti",
    "cmp.confirm.check_items": "tuotekortit",
    "cmp.confirm.check_order": "tilaus",
    "cmp.confirm.check_history": "tuotteen historia",
    "cmp.confirm.check_location": "varastokortti",
    "cmp.confirm.check_stock": "varastosaldo",
    "cmp.confirm.check_earlier": "aiemmat hyväksymättömät varastoasiakirjat",
    "cmp.confirm.sales_order": "Myyntitilaus {number}",
    "cmp.confirm.purchase_order": "Ostotilaus {number}",
    "cmp.confirm.all_items": "kaikki tuotteet",
    "cmp.confirm.closed": "Kontakti on suljettu",
    "cmp.confirm.closed_do": "Selvittäkää, miksi kontakti on suljettu. Jos sen pitää olla auki, poistakaa kontaktikortilta valinta ”Suljettu”.",
    "cmp.confirm.hold": "Kontakti on pidossa",
    "cmp.confirm.hold_receipt": "Kontakti on pidossa. Booksin ilmoituksen mukaan se on suljettu",
    "cmp.confirm.hold_do": "Selvittäkää, kuka asetti kontaktin pitoon. Poistakaa sitten kontaktikortilta valinta ”Pidossa”.",
    "cmp.confirm.item": "Tuote on suljettu",
    "cmp.confirm.item_do": "Poistakaa tuotekortilta valinta ”Suljettu”. Voitte sulkea tuotteen uudelleen, kun saapuva toimitus on hyväksytty.",
    "cmp.confirm.order_date": "Päivämäärä {date} on aikaisempi kuin ostotilauksen päivämäärä {day}",
    "cmp.confirm.date_do": "Asettakaa päivämääräksi {day} tai myöhempi.",
    "cmp.confirm.place": "Rivin varasto on {row}, asiakirjan varasto {head}",
    "cmp.confirm.place_do": "Käyttäkää yhdellä asiakirjalla yhtä varastoa. Tehkää toiselle varastolle oma asiakirja.",
    "cmp.confirm.serial": "Sarja- tai eränumero puuttuu",
    "cmp.confirm.serial_do": "Lisätkää numero riville.",
    "cmp.confirm.later": "Varastossa on myöhempi kirjaus: {document}, {day}",
    "cmp.confirm.future": "Varastokirjauksen päivämäärä on tulevaisuudessa, luultavasti vahingossa: {document}, {day}",
    "cmp.confirm.future_do": "Tarkistakaa kyseisen asiakirjan päivämäärä. Se estää hyväksynnän {day} asti: {place}.",
    "cmp.confirm.unsent": "Tavaraa ei ole merkitty lähetetyksi",
    "cmp.confirm.unsent_do": "Valitkaa ensin ”Lähetetty”. Hyväksykää sitten varastosiirto.",
    "cmp.confirm.location": "Varasto puuttuu. Asetus ”Vaadi varasto” on käytössä",
    "cmp.confirm.location_do": "Lisätkää varasto asiakirjalle.",
    "cmp.confirm.stock": "Asetus ”Ylitoimitus” ei salli ottaa varastosta enempää kuin siellä on. Varastossa: {have}. Asiakirjalla: {need}",
    "cmp.confirm.stock_do": "Ottakaa ensin tavara varastoon tai pienentäkää määrää.",
    "cmp.confirm.over_delivery": "Asetus ”Salli toimitettu määrä suuremmaksi kuin tilattu määrä” ei ole käytössä. Tilauksella toimittamatta: {have}. Asiakirjalla: {need}",
    "cmp.confirm.over_receipt": "Asetus ”Ylisaapuvat toimitukset” ei salli tätä. Tilauksella saapumatta: {have}. Asiakirjalla: {need}",
    "cmp.confirm.over_do": "Pienentäkää määrää tai korjatkaa tilausta.",
    "cmp.change.name": "Miksi tätä laskua ei voi muuttaa",
    "cmp.change.question": "Miksi en voi muuttaa laskua 1023? Voiko sen hyväksynnän poistaa?",
    "cmp.change.spec.invoice": "Laskun numero",
    "cmp.change.spec.side": "sales = myyntilasku (oletus), purchases = ostolasku",
    "cmp.change.sales": "Myyntilasku",
    "cmp.change.purchases": "Ostolasku",
    "cmp.change.bad": "Antakaa yksi laskun numero. Jos kyseessä on ostolasku, antakaa myös side = purchases.",
    "cmp.change.title_sale": "Voiko myyntilaskua {number} muuttaa?",
    "cmp.change.title_purchase": "Voiko ostolaskua {number} muuttaa?",
    "cmp.change.finding": "Havainto",
    "cmp.change.document": "Asiakirja",
    "cmp.change.means": "Mitä se tarkoittaa",
    "cmp.change.do": "Mitä tehdä",
    "cmp.change.missing_sale": "En löytänyt myyntilaskua {number}. Jos kyseessä on ostolasku, antakaa side = purchases.",
    "cmp.change.missing_purchase": "En löytänyt ostolaskua {number}. Jos kyseessä on myyntilasku, jättäkää side pois.",
    "cmp.change.unread_sale": "En pystynyt lukemaan myyntilaskua {number}.",
    "cmp.change.unread_purchase": "En pystynyt lukemaan ostolaskua {number}.",
    "cmp.change.open": "Laskua {number} ei ole hyväksytty, joten sitä voi muuttaa. Jos Books ei salli muutosta, käyttäjäryhmältänne saattaa puuttua oikeus. En näe ryhmän oikeuksia.",
    "cmp.change.confirmed": "Lasku {number} on hyväksytty. Sitä ei voi muuttaa tämän yhteyden eikä web-API:n kautta.",
    "cmp.change.free": "Booksissa en löytänyt muita esteitä, mutta käyttäjäryhmällänne on oltava oikeus poistaa hyväksyntä. En tarkistanut, onko laskun jaksotuksia jo kirjattu.",
    "cmp.change.unsure": "En pysty sanomaan, voiko laskun hyväksynnän poistaa Booksissa. Tarkistamatta jäi: {names}. Tarkistakaa asia Booksissa tai kysykää minulta uudelleen.",
    "cmp.change.sure": "Laskun hyväksyntää ei voi poistaa Booksissa. Syy: {reasons}.",
    "cmp.change.probable": "Laskun hyväksyntää ei todennäköisesti voi poistaa Booksissa. Syy: {reasons}.",
    "cmp.change.cancelled_note": "Lasku {number} on mitätöity. Books ei anna kenenkään muuttaa mitätöityä laskua. Tehkää laskusta kopio ja korjatkaa kopio.",
    "cmp.change.still_open": "Booksin ikkunassa voitte yhä muuttaa joitakin hyväksytyn laskun kenttiä, esimerkiksi näitä: eräpäivä, asiakkaan nimi ja osoite, toimitusosoite, ALV-numero, yhteyshenkilö, puhelin, sähköposti, kieli, kommentti, korkokoodi, pankki, odotettu maksupäivä ja toimitusehdot. Näitä ette voi muuttaa: asiakas, muut päivämäärät, maksuehto, kohteet, valuutta, rivit, hinta, tili ja ALV-koodi.",
    "cmp.change.rights": "En näe käyttäjäryhmänne oikeuksia. Hyväksynnän poistamiseen tarvittavan oikeuden nimi on ”UnOK all records 2”. Oletuksena se ei ole käytössä.",
    "cmp.change.way_free": "Jos asiakas ei ole vielä saanut laskua: valitkaa Booksissa Tietue > Mitätöi, kopioikaa lasku ja korjatkaa kopio. Jos asiakas on jo saanut laskun: tehkää hyvityslasku ja uusi lasku. Voin valmistella hyvityslaskun. Te hyväksytte sen ennen tallennusta.",
    "cmp.change.way_credit": "Ratkaisu on hyvityslasku ja uusi lasku. Voin valmistella hyvityslaskun. Te hyväksytte sen ennen tallennusta.",
    "cmp.change.way_stock": "Ratkaisu on ensin hyvityslasku, sitten tuotteiden palautus Booksissa (Palautetut tuotteet) ja lopuksi uusi lasku. Voin valmistella hyvityslaskun. Te hyväksytte sen ennen tallennusta.",
    "cmp.change.way_credited": "Laskulla on jo hyvityslasku. Tarkistakaa, mitä se kattaa, ennen kuin teette uuden.",
    "cmp.change.way_credit_open": "Laskulle on jo olemassa hyväksymätön hyvityslasku. Tarkistakaa se ennen kuin teette uuden.",
    "cmp.change.way_is_credit": "Tämä on hyvityslasku, joten sitä ei voi korjata toisella hyvityslaskulla. Korjatkaa se Booksissa.",
    "cmp.change.way_buy": "Ratkaisu on ostolaskun hyvityslasku ja sen jälkeen oikea lasku.",
    "cmp.change.way_buy_free": "Valitkaa Booksissa Tietue > Mitätöi, kopioikaa lasku ja korjatkaa kopio.",
    "cmp.change.unread": "Tarkistamatta jäi: {names}. Sieltä voi vielä löytyä jokin este.",
    "cmp.change.check_receipts": "hyväksytyt suoritukset ja pääkirjan tositteet",
    "cmp.change.check_payments": "maksut ja pääkirjan tositteet",
    "cmp.change.check_credits": "hyvityslaskut",
    "cmp.change.check_waiting": "hyväksymättömät suoritukset",
    "cmp.change.check_lock": "lukittu kausi",
    "cmp.change.check_items": "varastotuotteet",
    "cmp.change.check_queue": "verkkolaskujen jono",
    "cmp.change.cancelled": "Lasku on mitätöity",
    "cmp.change.cancelled_means": "Books ei anna kenenkään muuttaa mitätöityä laskua.",
    "cmp.change.cancelled_do": "Tehkää laskusta kopio ja korjatkaa kopio.",
    "cmp.change.receipt": "Lasku on hyväksytyllä suorituksella",
    "cmp.change.receipt_means": "Laskun hyväksyntää ei voi poistaa niin kauan kuin suoritus on hyväksytty.",
    "cmp.change.receipt_do": "Poistakaa ensin suorituksen hyväksyntä tai mitätöikää suoritus. Tai tehkää hyvityslasku.",
    "cmp.change.payment": "Lasku on maksutoimeksiannolla tai hyväksytyllä maksulla",
    "cmp.change.payment_means": "Laskun hyväksyntää ei voi poistaa niin kauan kuin maksu on maksutoimeksiantona tai hyväksytty.",
    "cmp.change.payment_do": "Korjatkaa tai mitätöikää ensin maksu Booksissa. Tai syöttäkää hyvityslasku.",
    "cmp.change.credited": "Laskulla on hyväksytty hyvityslasku",
    "cmp.change.credited_means": "Laskun hyväksyntää ei voi poistaa niin kauan kuin hyvityslasku on voimassa.",
    "cmp.change.credited_do": "Tarkistakaa, mitä hyvityslasku kattaa. Mitätöikää se ensin vain, jos se on virheellinen.",
    "cmp.change.locked": "Kausi on lukittu",
    "cmp.change.locked_means": "Books on lukittu päivään {day} saakka, kyseinen päivä mukaan lukien. Laskun kirjauspäivä on {date}.",
    "cmp.change.locked_do": "Tehkää hyvityslasku avoimelle kuukaudelle.",
    "cmp.change.ledger": "Lasku on pääkirjan tositteella",
    "cmp.change.ledger_means": "Tosite todennäköisesti kuittaa laskun. Silloin laskun hyväksyntää ei voi poistaa.",
    "cmp.change.ledger_do": "Tarkistakaa ja korjatkaa ensin kyseinen tosite.",
    "cmp.change.stock": "Lasku on muuttanut varastosaldoa",
    "cmp.change.stock_means": "Books ei todennäköisesti salli hyväksynnän poistamista sen jälkeen, kun varastosaldo on muuttunut.",
    "cmp.change.stock_do": "Tehkää hyvityslasku ja sen jälkeen tuotteiden palautus.",
    "cmp.change.sent": "Lasku on lähetetty verkkolaskuna",
    "cmp.change.sent_means": "Hyvä tietää: asiakkaalla on jo vanha lasku. Booksissa tehty muutos ei välity asiakkaalle.",
    "cmp.change.sent_do": "Lähettäkää hyvityslasku ja uusi lasku.",
    "cmp.change.receipt_open": "Lasku on hyväksymättömällä suorituksella",
    "cmp.change.receipt_open_means": "Hyvä tietää: tämä ei estä muutosta, mutta suorituksen rivi pysyy ennallaan.",
    "cmp.change.receipt_open_do": "Korjatkaa myös suorituksen rivi.",
    "cmp.change.payment_open": "Lasku on maksuluonnoksella",
    "cmp.change.payment_open_means": "Hyvä tietää: tämä ei estä muutosta, mutta maksun rivi pysyy ennallaan.",
    "cmp.change.payment_open_do": "Korjatkaa myös maksun rivi.",
    "cmp.change.credit_open": "Laskulla on hyväksymätön hyvityslasku",
    "cmp.change.credit_open_means": "Hyvä tietää: joku on jo aloittanut hyvityslaskun.",
    "cmp.change.credit_open_do": "Tarkistakaa se ennen kuin teette uuden.",
    "cmp.change.is_credit": "Lasku on hyvityslasku",
    "cmp.change.is_credit_means": "Hyvä tietää: se hyvittää tässä mainitun laskun.",
    "cmp.change.is_credit_do": "Tarkistakaa myös se lasku.",
    "cmp.change.made_from": "Lasku on luotu toisesta tietueesta",
    "cmp.change.made_from_means": "Hyvä tietää: tämä ei estä muutosta.",
    "cmp.change.made_from_do": "Jos virhe on myös siellä, korjatkaa se sielläkin.",
    "cmp.change.from_order": "tilaus {number}",
    "cmp.change.from_quotation": "tarjous {number}",
    "cmp.change.from_service": "huoltotilaus {number}",
    "cmp.change.from_project": "projekti {number}",
    "cmp.change.from_contract": "sopimus {number}",
    "cmp.cards.title": "Puutteet tuote- ja asiakaskorteilla",
    "cmp.cards.question": "Miltä tuotekorteilta puuttuu tietoja tai millä on sama viivakoodi? Miltä asiakkailta rekisterinumero tai ALV-numero puuttuu tai millä asiakkailla se on sama?",
    "cmp.cards.spec.kind": "Tarkistettavat kortit (kaikki, tuotteet tai asiakkaat)",
    "cmp.cards.spec.months": "Tarkistettavien kuukausien määrä (oletus 12)",
    "cmp.cards.kind.all": "Kaikki",
    "cmp.cards.kind.items": "Tuotteet",
    "cmp.cards.kind.customers": "Asiakkaat",
    "cmp.cards.bad_kind": "Valitkaa kentän kind arvoksi all, items tai customers.",
    "cmp.cards.bad_months": "Antakaa kuukausien määrä positiivisena kokonaislukuna.",
    "cmp.cards.gap": "Puute",
    "cmp.cards.code": "Koodi",
    "cmp.cards.card_name": "Nimi",
    "cmp.cards.why": "Miksi se on tärkeää",
    "cmp.cards.documents": "Asiakirjoja",
    "cmp.cards.commodity": "EKN-koodi puuttuu",
    "cmp.cards.why.commodity": "Intrastat-raportista puuttuu tämän tuotteen tavarakoodi.",
    "cmp.cards.weight": "Paino puuttuu",
    "cmp.cards.why.weight": "Intrastat-raportissa tämän tuotteen nettopaino on nolla.",
    "cmp.cards.barcode": "Sama viivakoodi usealla tuotteella",
    "cmp.cards.why.barcode": "Skannaus löytää niistä vain yhden.",
    "cmp.cards.same_as": "Sama kuin: {codes}.",
    "cmp.cards.shared.barcode": "Viivakoodi {value} on myös täällä: {codes}.",
    "cmp.cards.shared.double_registration": "Rekisterinumero {value} on myös täällä: {codes}.",
    "cmp.cards.shared.double_vat": "ALV-numero {value} on myös täällä: {codes}.",
    "cmp.cards.cost": "Kustannushinta puuttuu",
    "cmp.cards.why.cost": "Myyntikatteessa koko myyntihinta näkyy katteena.",
    "cmp.cards.group": "Tuoteryhmä puuttuu",
    "cmp.cards.why.group": "Booksin asetustenne mukaan tuoteryhmä on pakollinen.",
    "cmp.cards.registration": "Rekisterinumero puuttuu",
    "cmp.cards.why.registration": "ALV-ilmoituksen laskuluettelossa ja verkkolaskuissa asiakas tunnistetaan sen perusteella.",
    "cmp.cards.vat": "ALV-numero puuttuu",
    "cmp.cards.why.vat": "EU-laskulla, jonka ALV on nolla, on oltava ostajan ALV-numero.",
    "cmp.cards.term": "Maksuehto puuttuu",
    "cmp.cards.why.term": "Books vaatii laskulle maksuehdon.",
    "cmp.cards.address": "Osoite puuttuu",
    "cmp.cards.why.address": "Laskulla on oltava ostajan osoite. Se on voitu syöttää suoraan laskulle.",
    "cmp.cards.double_registration": "Sama rekisterinumero usealla kortilla",
    "cmp.cards.double_vat": "Sama ALV-numero usealla kortilla",
    "cmp.cards.why.double_registration": "Velka, luottoraja ja historia voivat jakautua eri korteille.",
    "cmp.cards.why.double_vat": "Velka, luottoraja ja historia voivat jakautua eri korteille.",
    "cmp.cards.name": "Tarkistettavat samannimiset tuotekortit",
    "cmp.cards.why.name": "Tarkistakaa, jakautuvatko varastosaldo ja myynti näiden korttien kesken.",
    "cmp.cards.summary": "Tarkistin ajan {start}–{end} asiakirjoilla olevat kortit. Kortteja: {cards}. Puutteita: {gaps}.",
    "cmp.cards.partial": "Tarkistin kortteja ajalta {start}–{end}. Kortteja tähän mennessä: {cards}. Puutteita: {gaps}. Osa tarkistuksista jäi kesken.",
    "cmp.cards.omit_items": "Näitä ei ole luettelossa, koska niistä on harvoin haittaa: puuttuvat tuoteryhmät, ALV-koodit, yksiköt ja viivakoodit{email}.",
    "cmp.cards.omit_items_with_group": "Näitä ei ole luettelossa, koska niistä on harvoin haittaa: puuttuvat ALV-koodit, yksiköt ja viivakoodit{email}.",
    "cmp.cards.omit_email_part": ", samoin puuttuvat sähköpostiosoitteet",
    "cmp.cards.omit_email": "Puuttuvista sähköpostiosoitteista näytetään vain kokonaismäärä.",
    "cmp.cards.email_count": "Asiakkaita ilman sähköpostiosoitetta: {emails}.",
    "cmp.cards.intrastat": "Jos annatte Intrastat-ilmoituksia, tarkistakaa EKN-koodit ja painot. Intrastat koskee yrityksiä, joiden vuotuinen kauppa ylittää ilmoitusrajan.",
    "cmp.cards.books_report": "Voitte tarkistaa asiakkaiden rekisterinumerot ja ALV-numerot Booksin raportilla ”Yhteystietojen verotietotarkastus” (Kirjanpito).",
    "cmp.cards.shorter": "Pyydetyllä jaksolla on liikaa asiakirjoja tai rivejä (raja on 30 000 asiakirjaa tai 150 000 riviä). Käytin lyhyempää jaksoa ({months} kk).",
    "cmp.cards.too_many": "Jo pelkästään viimeisen kuukauden ajalta on liikaa asiakirjoja tai rivejä (raja on 30 000 asiakirjaa tai 150 000 riviä). Korttien tarkistus jäi kesken.",
    "cmp.cards.unread": "En pystynyt lukemaan kaikkia tarkistukseen tarvittavia tietoja ({source}).",
    "cmp.cards.time": "Tarkistusaika loppui kesken lukemisen ({source}).",
    "cmp.cards.IVVc": "myyntilaskut",
    "cmp.cards.PUVc": "saapuvat toimitukset",
    "cmp.cards.VIVc": "ostolaskut",
    "cmp.cards.INVc": "tuotekortit",
    "cmp.cards.CUVc": "liikekumppanikortit",
    "cmp.cards.ItemSettingBlock": "tuoteasetukset",
    "cmp.quote.title.follow": "Seurantaa vaativat tarjoukset",
    "cmp.quote.title.results": "Tarjousten tulokset",
    "cmp.quote.question.follow": "Mitkä avoimet tarjoukset vaativat seurantaa?",
    "cmp.quote.question.results": "Kuinka monesta tarjouksestamme tuli tilaus?",
    "cmp.quote.examples.follow": "Mitkä tarjoukset vanhenevat tällä viikolla?\nMitkä tarjoukset ovat jo vanhentuneet?\nAvoimet tarjoukset myyjittäin",
    "cmp.quote.examples.results": "Mikä on tarjoustemme voittoprosentti tänä vuonna?\nVoittoprosentti myyjittäin",
    "cmp.quote.spec.days": "Päiviä voimassaolon päättymiseen (oletus 7)",
    "cmp.quote.spec.old": "Tarjouksen ikä päivinä, kun voimassaolon päättymispäivä puuttuu (oletus 30)",
    "cmp.quote.spec.salesperson": "Myyjän koodi",
    "cmp.quote.spec.customer": "Asiakaskoodi",
    "cmp.quote.spec.from": "Ensimmäinen tarjouspäivä (oletus: viimeisen päivän vuoden alku)",
    "cmp.quote.spec.to": "Viimeinen tarjouspäivä (oletus: tänään)",
    "cmp.quote.spec.by": "Ryhmittely: none (ei ryhmittelyä, oletus), month (kuukausi), salesperson (myyjä) tai customer (asiakas)",
    "cmp.quote.quotation": "Tarjous",
    "cmp.quote.quotations": "Tarjouksia",
    "cmp.quote.date": "Päivämäärä",
    "cmp.quote.customer": "Asiakas",
    "cmp.quote.salesperson": "Myyjä",
    "cmp.quote.until": "Voimassa asti",
    "cmp.quote.net": "Summa ilman ALV:tä",
    "cmp.quote.currency": "Valuutta",
    "cmp.quote.reason": "Syy",
    "cmp.quote.group": "Ryhmä",
    "cmp.quote.all": "Kaikki",
    "cmp.quote.none": "Ei ryhmittelyä",
    "cmp.quote.month": "Kuukausi",
    "cmp.quote.ordered": "Tilaukseksi muuttuneita",
    "cmp.quote.share": "Osuus",
    "cmp.quote.accepted": "Hyväksyttyjä tai laskutettuja ilman tilausta",
    "cmp.quote.rejected": "Hylättyjä",
    "cmp.quote.closed": "Suljettuja",
    "cmp.quote.undecided": "Ratkaisematta",
    "cmp.quote.quoted_value": "Tarjousten summa ilman ALV:tä",
    "cmp.quote.ordered_value": "Tilaukseksi muuttuneiden summa ilman ALV:tä",
    "cmp.quote.contact": "Yhteydenottopäivä on tullut",
    "cmp.quote.contact_field": "Yhteydenottopäivä",
    "cmp.quote.expires": "Voimassaolo päättyy {days} päivän kuluessa",
    "cmp.quote.expired": "Voimassaolo on päättynyt",
    "cmp.quote.old": "Voimassaolon päättymispäivä puuttuu ja tarjous on yli {days} päivän ikäinen",
    "cmp.quote.no_salesperson": "Ei myyjää",
    "cmp.quote.no_customer": "Ei asiakasta",
    "cmp.quote.base_currency": "perusvaluutta",
    "cmp.quote.open_summary": "Avoimia tarjouksia: {n}. Summa ilman ALV:tä: {total} ({currency}). Seurantaa vaativia: {listed}.",
    "cmp.quote.reason_count": "{reason}: {n}.",
    "cmp.quote.salespeople": "Avoimet tarjoukset myyjittäin: {detail}.",
    "cmp.quote.zero_value": "Avoimia tarjouksia, joiden summa ilman ALV:tä on nolla tai negatiivinen: {n}.",
    "cmp.quote.partial": "Avoimia tarjouksia, jotka on ehkä osittain laskutettu: {n}.",
    "cmp.quote.bad_date": "Päivämääriä, joita ei voitu lukea ja joita käsiteltiin tyhjinä ({field}): {n}.",
    "cmp.quote.results_summary": "Tarjouksia ajalta {start}–{end}: {n}. Tilaukseksi muuttuneita: {ordered} ({share} %).",
    "cmp.quote.none_in_period": "Ajalta {start}–{end} ei ole tarjouksia.",
    "cmp.quote.states": "Hyväksyttyjä tai laskutettuja ilman tilausta: {accepted}. Hylättyjä: {rejected}. Suljettuja: {closed}. Ratkaisematta: {undecided}. Näistä vanhentuneita: {past}.",
    "cmp.quote.base": "Summat ovat ilman ALV:tä perusvaluutassa ({currency}).",
    "cmp.quote.base_unknown": "Summat ovat ilman ALV:tä perusvaluutassa.",
    "cmp.quote.missing_base": "Tarjouksia, joilta puuttuu summa perusvaluutassa: {n}. Ne eivät ole mukana perusvaluutan yhteissummissa.",
    "cmp.quote.win_rate": "Ratkaistujen tarjousten voittoprosentti on {share} %.",
    "cmp.quote.too_few_rejected": "Hylätyiksi on merkitty alle 10 tarjousta. Jos hävittyjä tarjouksia ei merkitä, voittoprosentti olisi liian suuri, joten en ilmoita sitä.",
    "cmp.quote.recent": "Tämä on tulos tähän mennessä. Vielä ratkaisematta: {n}. Osuus voi siis kasvaa.",
    "cmp.quote.cap": "Rekisterin {register} lukeminen ylitti 30 000 tarjouksen rajan. Pyytäkää lyhyempää jaksoa.",
    "cmp.quote.narrow_results": "Käyttäkää kenttiä from ja to.",
    "cmp.quote.unread": "En saanut käyttökelpoisia tietoja rekisteristä {register}.",
    "cmp.quote.bad_days": "Antakaa kenttään {field} kokonaisluku, joka on nolla tai suurempi.",
    "cmp.quote.bad_code": "Antakaa koodi kenttään {field}.",
    "cmp.quote.bad_by": "Valitkaa kentän by arvoksi none, month, salesperson tai customer.",
    "cmp.quote.bad_period": "Käyttäkää muotoa YYYY-MM-DD. Alkupäivä ei saa olla loppupäivän jälkeen.",
    "cmp.contract.title": "Laskutettavat sopimukset",
    "cmp.contract.question": "Mistä sopimuksista pitää tehdä lasku?",
    "cmp.contract.examples": "Mitkä sopimukset laskutustoiminto ohittaa ja miksi?\nMitä sopimuksia ei ole koskaan laskutettu?",
    "cmp.contract.spec.date": "Laskun päivämäärä enintään (kyseinen päivä mukaan lukien, oletus: tänään)",
    "cmp.contract.spec.customer": "Asiakaskoodi",
    "cmp.contract.contract": "Sopimus",
    "cmp.contract.customer": "Asiakas",
    "cmp.contract.state": "Tila",
    "cmp.contract.periods": "Laskuttamattomia jaksoja",
    "cmp.contract.first": "Ensimmäinen odottava laskupäivä",
    "cmp.contract.last": "Viimeinen odottava laskupäivä",
    "cmp.contract.net_period": "Nettosumma jaksoa kohden",
    "cmp.contract.net_waiting": "Laskuttamaton nettosumma",
    "cmp.contract.currency": "Valuutta",
    "cmp.contract.invoiced": "Viimeksi laskutettu",
    "cmp.contract.reason": "Syy",
    "cmp.contract.due": "Laskutettava",
    "cmp.contract.skipped": "Ohitetaan",
    "cmp.contract.nothing": "Ei laskutettavaa",
    "cmp.contract.check": "Tarkistakaa Booksissa",
    "cmp.contract.unconfirmed": "Sopimusta ei ole hyväksytty",
    "cmp.contract.no_start": "Alkupäivä puuttuu",
    "cmp.contract.zero_period": "Jakson pituus on nolla",
    "cmp.contract.on_hold": "Asiakas on pidossa",
    "cmp.contract.blocked": "Asiakas on suljettu",
    "cmp.contract.zero_value": "Sopimuksen summa on nolla",
    "cmp.contract.row_period": "Riveillä on oma laskutusjakso. Tarkistakaa Booksin raportti ”Sopimus, laskutusalusta”.",
    "cmp.contract.calendar_month": "Yritys laskuttaa kalenterikuukausittain. Tarkistakaa Booksin raportti ”Sopimus, laskutusalusta”.",
    "cmp.contract.customer_unchecked": "Tarkistakaa asiakkaan tila Booksissa.",
    "cmp.contract.settings_unchecked": "Tarkistakaa sopimusasetukset Booksissa.",
    "cmp.contract.bad_data": "Tarkistakaa sopimuksen päivämäärät, laskutusasetukset ja summat Booksissa.",
    "cmp.contract.bad_date": "Antakaa kelvollinen päivämäärä muodossa YYYY-MM-DD.",
    "cmp.contract.bad_customer": "Antakaa yksi asiakaskoodi.",
    "cmp.contract.no_sum": "Arvioidut nettosummat valuutoittain ovat ensimmäisessä huomautuksessa.",
    "cmp.contract.no_contracts": "Sopimuksia ei löytynyt.",
    "cmp.contract.no_contracts_customer": "Asiakkaalle {code} ei löytynyt sopimuksia.",
    "cmp.contract.none_due": "Valittuun päivämäärään mennessä laskutettavia sopimuksia ei ole.",
    "cmp.contract.none_checked": "Niissä sopimuksissa, jotka pystyin tarkistamaan, ei ole laskuttamattomia jaksoja.",
    "cmp.contract.base_currency": "Perusvaluutta",
    "cmp.contract.unread": "Rekisteriä {register} ei voitu lukea Booksista.",
    "cmp.contract.contract_cap": "Rekisterin COVc lukeminen pysähtyi 5 000 tietueen rajaan. Rajan ylittäviä sopimuksia ei luettu.",
    "cmp.contract.customer_missing": "Rekisteristä CUVc puuttui osa asiakaskorteista tai niiden tilatiedoista.",
    "cmp.contract.due_count.one": "Laskutettavia sopimuksia: {count}. Laskutettavana yhteensä {periods}. Arvioitu nettosumma: {amounts}.",
    "cmp.contract.due_count.few": "Laskutettavia sopimuksia: {count}. Laskutettavana yhteensä {periods}. Arvioitu nettosumma: {amounts}.",
    "cmp.contract.due_count.many": "Laskutettavia sopimuksia: {count}. Laskutettavana yhteensä {periods}. Arvioitu nettosumma: {amounts}.",
    "cmp.contract.period_count.one": "{count} jakso",
    "cmp.contract.period_count.few": "{count} jaksoa",
    "cmp.contract.period_count.many": "{count} jaksoa",
    "cmp.contract.skip_count": "Sopimuksia, jotka Books ohittaa: {n}. Syyt: {reasons}.",
    "cmp.contract.nothing_count": "Sopimuksia, joiden summa on nolla: {n}.",
    "cmp.contract.current.one": "{count} sopimus on ajan tasalla.",
    "cmp.contract.current.few": "{count} sopimusta on ajan tasalla.",
    "cmp.contract.current.many": "{count} sopimusta on ajan tasalla.",
    "cmp.contract.never": "Laskutettavia sopimuksia, joilta viimeisin laskupäivä puuttuu sekä sopimuskortilta että riveiltä: {n}. Näitä sopimuksia ei ehkä ole koskaan laskutettu.",
    "cmp.contract.old_gaps": "Yritys on voinut laskuttaa vanhemmat jaksot muulla tavalla. Books voi laskea hinnat uudelleen, kun se luo laskut.",
    "cmp.contract.preview": "Sopimuksia, jotka on tarkistettava Booksin raportilla ”Sopimus, laskutusalusta”: {n}. Raportin päivämäärät voivat poiketa laskujen todellisista päivämääristä.",
    "cmp.contract.menu": "Valitkaa Booksissa Sopimus > Toiminnot > Ylläpito > Luo sopimuslaskut. Asettakaa laskujen päivämäärävälin loppupäiväksi {day}. Tämä yhteys ei voi suorittaa kyseistä toimintoa.",
    "cmp.late.title": "ALV-ilmoituksen lähettämisen jälkeen syötetyt tositteet ja tositteet, joita ei ole luotu asiakirjasta",
    "cmp.late.question": "Mitä kirjattiin ALV-ilmoituksen lähettämisen jälkeen? Mitä tositteita ei luotu asiakirjasta?",
    "cmp.late.spec.month": "Kuukausi (YYYY-MM)",
    "cmp.late.spec.filed": "ALV-ilmoituksen lähetyspäivä",
    "cmp.late.spec.kind": "Asiakirjalaji yksittäisten tositteiden näyttämistä varten",
    "cmp.late.spec.year": "Tilintarkastajan luetteloon vain tilikausi",
    "cmp.late.bad_month": "Antakaa kuukausi muodossa YYYY-MM.",
    "cmp.late.bad_year": "Antakaa vain nelinumeroinen tilikausi.",
    "cmp.late.bad_filed": "Lähetyspäivä voi olla aikaisintaan {end} ja viimeistään tänään.",
    "cmp.late.bad_kind": "Valitkaa yksi asiakirjalaji luettelosta: {kinds}.",
    "cmp.late.group": "Ryhmä",
    "cmp.late.kind": "Laji",
    "cmp.late.count": "Lukumäärä",
    "cmp.late.debit_total": "Debet yhteensä",
    "cmp.late.first": "Ensimmäinen syöttöpäivä",
    "cmp.late.last": "Viimeinen syöttöpäivä",
    "cmp.late.number": "Tositenumero",
    "cmp.late.date": "Kirjauspäivä",
    "cmp.late.entered": "Syötetty",
    "cmp.late.changed": "Muutettu",
    "cmp.late.text": "Teksti",
    "cmp.late.debit": "Debet",
    "cmp.late.sales_invoice": "Myyntilasku",
    "cmp.late.purchase_invoice": "Ostolasku",
    "cmp.late.customer_receipt": "Suoritus",
    "cmp.late.supplier_payment": "Maksu",
    "cmp.late.goods_receipt": "Saapuva toimitus",
    "cmp.late.delivery": "Toimitus",
    "cmp.late.expense_claim": "Kululasku",
    "cmp.late.stock_write_off": "Varasto-otto",
    "cmp.late.customer_return": "Asiakkaan palauttamat tuotteet",
    "cmp.late.supplier_return": "Toimittajalle palautetut tuotteet",
    "cmp.late.pos_balance": "Kassasaldo",
    "cmp.late.non_document": "Tositteet, joita ei ole luotu asiakirjasta",
    "cmp.late.other": "Muu asiakirja (koodi {code})",
    "cmp.late.after": "Syötetty myöhemmin",
    "cmp.late.later": "Muutettu myöhemmin",
    "cmp.late.month": "{month} · Syötetty päivän {day} jälkeen",
    "cmp.late.after_note": "Kuukauden {size} tositteesta {n} on syötetty päivän {day} jälkeen. Niiden debetsumma on {total}.",
    "cmp.late.most": "Suurin osa summasta: {kind} ({total}).",
    "cmp.late.later_note": "Viimeistään {day} syötettyjä ja sen jälkeen muutettuja tositteita: {n}. Debet yhteensä {total}.",
    "cmp.late.none": "Kuukauden tositteissa ({size}) ei näy päivän {day} jälkeen syötettyjä tositteita.",
    "cmp.late.unread": "Tarkistus ei onnistunut ({name}).",
    "cmp.late.no_kind": "Tässä lajissa ei näy myöhemmin syötettyjä tai muutettuja tositteita ({kind}).",
    "cmp.late.years": "tilikausien koodit",
    "cmp.late.no_year": "En pystynyt tunnistamaan tilikautta {year}.",
    "cmp.late.transactions": "En voinut tarkistaa pääkirjan tositteita. Lukuraja on 5 000 tositetta.",
    "cmp.late.open.one": "Kyseiselle kuukaudelle on päivätty {count} hyväksymätön asiakirja ({detail}). Kun se hyväksytään, siitä syntyy tosite pääkirjaan.",
    "cmp.late.open.few": "Kyseiselle kuukaudelle on päivätty {count} hyväksymätöntä asiakirjaa ({detail}). Kun ne hyväksytään, niistä syntyy tositteet pääkirjaan.",
    "cmp.late.open.many": "Kyseiselle kuukaudelle on päivätty {count} hyväksymätöntä asiakirjaa ({detail}). Kun ne hyväksytään, niistä syntyy tositteet pääkirjaan.",
    "cmp.late.none_open": "Kyseisen kuukauden päivämäärillä ei näy hyväksymättömiä asiakirjoja.",
    "cmp.late.filing": "Käytin lähetyspäivää {day}. Virossa oletus on kohdekuukautta seuraavan kuukauden 20. päivä. Voitte antaa muun päivän.",
    "cmp.late.limits": "Käytän Booksiin tallennettuja päivämääriä. En näe poistettuja, toiseen kuukauteen siirrettyjä tai vanhalla päivämäärällä tuotuja tositteita. Asiakirjan muutos näkyy vain, jos tosite muuttui.",
    "cmp.late.entries.one": "{count} tosite, debet yhteensä {total}, {users}.",
    "cmp.late.entries.few": "{count} tositetta, debet yhteensä {total}, {users}.",
    "cmp.late.entries.many": "{count} tositetta, debet yhteensä {total}, {users}.",
    "cmp.late.users.one": "{count} käyttäjä",
    "cmp.late.unsigned": "(tositteita ilman käyttäjää: {n})",
    "cmp.late.users.few": "{count} käyttäjää",
    "cmp.late.users.many": "{count} käyttäjää",
    "cmp.late.marked.one": "{count} tosite on merkitty simulaatiosta luoduksi.",
    "cmp.late.marked.few": "Simulaatiosta luoduiksi merkittyjä tositteita: {count}.",
    "cmp.late.marked.many": "Simulaatiosta luoduiksi merkittyjä tositteita: {count}.",
    "cmp.late.automatic": "Luettelossa voi olla myös Booksin luomia tositteita. Tositteiden luontitapaa ei voi aina päätellä.",
    "cmp.wait.IPVc": "suoritukset",
    "cmp.wait.OPVc": "maksut",
    "cmp.wait.ARVc": "maksamattomat myyntilaskut",
    "cmp.wait.APVc": "maksamattomat ostolaskut",
    "cmp.wait.IVVc": "myyntilaskut",
    "cmp.wait.VIVc": "ostolaskut",
    "cmp.wait.CUVc": "liikekumppanit",
    "cmp.wait.VEIVVc": "toimittajien verkkolaskut",
    "cmp.wait.unread": "Lukeminen ei onnistunut ({source}).",
    "cmp.wait.cap": "En voinut tarkistaa kaikkia tietoja ({source}). Lukuraja on 5 000 tietuetta.",
    "cmp.wait.time": "Tarkistusaika loppui kesken ({source}).",
    "cmp.wait.no_sum": "Valitkaa yksi valuutta ennen summien yhteenlaskua.",
    "cmp.wait.read": "Tiedot luettu {day} klo {time}.",
    "cmp.wait.customers": "Asiakkaat",
    "cmp.wait.suppliers": "Toimittajat",
    "cmp.pay.title": "Laskut hyväksymättömillä suorituksilla tai maksuilla",
    "cmp.pay.question": "Mitkä maksamattomat laskut ovat hyväksymättömillä suorituksilla, maksuluonnoksilla tai maksutoimeksiannoilla?",
    "cmp.pay.spec.side": "Asiakkaat (oletus) tai toimittajat",
    "cmp.pay.spec.invoice": "Oma laskunumero",
    "cmp.pay.spec.customer": "Asiakaskoodi",
    "cmp.pay.spec.supplier": "Toimittajakoodi",
    "cmp.pay.bad": "Valitkaa customers (asiakkaat) tai suppliers (toimittajat). Antakaa tarvittaessa vain valintaa vastaava koodi ja positiivinen laskunumero.",
    "cmp.pay.invoice": "Lasku",
    "cmp.pay.supplier": "Toimittaja",
    "cmp.pay.number": "Toimittajan laskunumero",
    "cmp.pay.due": "Eräpäivä",
    "cmp.pay.open": "Maksamatta",
    "cmp.pay.on_pay": "Maksuille kirjattu",
    "cmp.pay.currency": "Valuutta",
    "cmp.pay.payments": "Maksut",
    "cmp.pay.note": "Huomautus",
    "cmp.pay.customer": "Asiakas",
    "cmp.pay.on_rec": "Suorituksille kirjattu",
    "cmp.pay.receipts": "Suoritukset",
    "cmp.pay.absent": "Lasku {n} ei ole millään hyväksymättömällä suorituksella. Maksamatta: {amount}.",
    "cmp.pay.absent_buy": "Ostolasku {n} ei ole millään hyväksymättömällä maksulla. Maksamatta: {amount}.",
    "cmp.pay.not_listed": "En löytänyt laskua {n} valituilta asiakirjoilta enkä maksamattomien laskujen luettelosta.",
    "cmp.pay.more": " ja {n} muuta",
    "cmp.pay.conflict": "Laskulla {n} on eri valuuttoja. Tarkistakaa summat Booksissa.",
    "cmp.pay.draft": "luonnos",
    "cmp.pay.part": "osa avoimesta summasta",
    "cmp.pay.over": "yli avoimen summan, mahdollinen kaksoiskirjaus",
    "cmp.pay.odd": "Lasku {n}: syötetty {on}, maksamatta {due} ({kind}).",
    "cmp.pay.ordered": "maksutoimeksianto, ei maksettu (osa summasta)",
    "cmp.pay.hidden": "maksutoimeksianto, ei maksettu (koko summa, lasku ei näy avoimissa)",
    "cmp.pay.owed": "Lasku {n} on maksutoimeksiannolla. Books näyttää avoimena {open}. Toimittajalle ollaan velkaa {owed}, kunnes maksu hyväksytään.",
    "cmp.pay.drafts": "Maksamattomista ostolaskuista {n}/{total} on kirjattu {docs}. Katettu summa: {debt}.",
    "cmp.pay.one_draft": "Ostolasku {n} on kirjattu {docs}. Katettu summa: {debt}.",
    "cmp.pay.sales": "Maksamattomista laskuista {n}/{total} on kirjattu {docs}. Katettu summa: {debt}.",
    "cmp.pay.one_sale": "Lasku {n} on kirjattu {docs}. Katettu summa: {debt}. Books näyttää laskun maksamattomana, kunnes suoritus hyväksytään.",
    "cmp.pay.orders": "Hyväksymättömiä maksutoimeksiantoja: {docs}. Ostolaskuja niillä: {n} ({amount}). Erääntyneitä: {late}.",
    "cmp.pay.late": "Erääntyneitä: {n}.",
    "cmp.pay.remind": "Erääntyneitä: {n}. Books pitää laskut erääntyneiden laskujen luettelossa, kunnes suoritukset hyväksytään. Tarkistakaa ja hyväksykää suoritukset ennen muistutusten lähettämistä.",
    "cmp.pay.none": "En löytänyt hyväksymättömiltä suorituksilta maksamattomia laskuja.",
    "cmp.pay.no_pay": "En löytänyt näitä laskuja hyväksymättömiltä maksuilta.",
    "cmp.pay.stale": "Näillä laskuilla ei ole avointa summaa (lasku – asiakirja): {rows}. Tarkistakaa ennen hyväksymistä. Muuten jo maksetulle laskulle tulee liikasuoritus.",
    "cmp.pay.age": "Suoritusten ikä päivinä: {days}. Yli 30 päivää vanhoja: {old}.",
    "cmp.pay.draft_age": "Maksuluonnosten ikä päivinä: {days}. Yli 30 päivää vanhoja: {old}.",
    "cmp.pay.order_age": "Maksutoimeksiantojen ikä päivinä: {days}. Yli 30 päivää vanhoja: {old}.",
    "cmp.pay.advance": "Pois jätetyt ennakkomaksurivit ilman laskua: {n} ({amount}).",
    "cmp.pay.account": "Pois jätetyt rivit ilman laskua: {n}.",
    "cmp.ein.title": "Saapuneet verkkolaskut, joista ei ole vielä tehty ostolaskua",
    "cmp.ein.question": "Mitkä toimittajien verkkolaskut odottavat käsittelyä tai ovat saapuneet kahdesti?",
    "cmp.ein.spec.supplier": "Toimittajakoodi tai osa nimestä",
    "cmp.ein.spec.since": "Laskun aikaisin päiväys",
    "cmp.ein.bad": "Antakaa toimittajan koodi tai nimi. Antakaa laskun päiväys muodossa YYYY-MM-DD.",
    "cmp.ein.date": "Laskun päiväys",
    "cmp.ein.supplier": "Toimittaja",
    "cmp.ein.number": "Toimittajan laskunumero",
    "cmp.ein.total": "Yhteensä",
    "cmp.ein.currency": "Valuutta",
    "cmp.ein.due": "Eräpäivä",
    "cmp.ein.state": "Tila",
    "cmp.ein.empty": "Tällä yrityksellä ei ole Booksissa toimittajien verkkolaskuja.",
    "cmp.ein.none": "En löytänyt valituilla ehdoilla toimittajien verkkolaskuja, jotka odottavat käsittelyä.",
    "cmp.ein.link": "linkitys ostolaskuun ei täsmää",
    "cmp.ein.waiting": "odottaa käsittelyä",
    "cmp.ein.twice": "saapunut kahdesti",
    "cmp.ein.copies": "kopioita: {n}",
    "cmp.ein.credit": "hyvityslasku",
    "cmp.ein.summary": "Odottaa käsittelyä: {invoices} ({records}). Yhteensä {amount}. Useammin kuin kerran saapuneita laskuja: {repeated}.",
    "cmp.ein.credits": "Vähensin {amount} ({credits}).",
    "cmp.ein.credit_count.one": "{count} hyvityslasku",
    "cmp.ein.credit_count.few": "{count} hyvityslaskua",
    "cmp.ein.credit_count.many": "{count} hyvityslaskua",
    "cmp.ein.late": "Erääntyneitä: {n}. Vanhimman laskun päiväys on {day}. Ikä päivinä: {days}.",
    "cmp.ein.manual": "Syötetty jo käsin (ostolaskujen numerot sulkeissa): {numbers}. Books ei merkitse verkkolaskua käsitellyksi.",
    "cmp.ein.bad_links": "Merkitty käsitellyiksi, mutta linkitys ostolaskuun ei täsmää ({n}): {numbers}. Tarkistakaa Booksissa.",
    "cmp.ein.handled": "Käsitelty jo ({n}): {numbers}.",
    "cmp.ein.rejected": "Books on merkinnyt nämä hylätyiksi ({n}): {numbers}.",
    "cmp.ein.others": "Sama laskunumero toisella toimittajalla: {numbers}.",
    "cmp.ein.unmatched": "Ostolaskulla on jo sama numero, mutta en voinut varmistaa, että toimittaja on sama ({n}): {numbers}. Tarkistakaa Booksissa.",
    "cmp.ein.unchecked": "En voi tarkistaa näitä laskunumeroita: {numbers}.",
    "cmp.ein.blank": "Ohitin tyhjät tietueet, joilta puuttuivat toimittaja, laskunumero ja summa: {n}.",
    "cmp.pay.pay.one": "{count} maksu",
    "cmp.pay.pay.few": "{count} maksua",
    "cmp.pay.pay.many": "{count} maksua",
    "cmp.pay.rec.one": "{count} suoritus",
    "cmp.pay.rec.few": "{count} suoritusta",
    "cmp.pay.rec.many": "{count} suoritusta",
    "cmp.pay.receipts_doc.one": "{count} hyväksymättömälle suoritukselle",
    "cmp.pay.receipts_doc.few": "{count} hyväksymättömälle suoritukselle",
    "cmp.pay.receipts_doc.many": "{count} hyväksymättömälle suoritukselle",
    "cmp.pay.drafts_doc.one": "{count} maksuluonnokselle",
    "cmp.pay.drafts_doc.few": "{count} maksuluonnokselle",
    "cmp.pay.drafts_doc.many": "{count} maksuluonnokselle",
    "cmp.ein.invoices.one": "{count} lasku toimittajalta",
    "cmp.ein.invoices.few": "{count} laskua toimittajilta",
    "cmp.ein.invoices.many": "{count} laskua toimittajilta",
    "cmp.ein.records.one": "{count} tietue",
    "cmp.ein.records.few": "{count} tietuetta",
    "cmp.ein.records.many": "{count} tietuetta",
    "cmp.ledger.title": "Reskontran ja tasetilin vertailu",
    "cmp.ledger.side": "Reskontra",
    "cmp.ledger.customers": "Myyntireskontra",
    "cmp.ledger.suppliers": "Ostoreskontra",
    "cmp.ledger.account": "Reskontratili",
    "cmp.ledger.cause": "Syy",
    "cmp.ledger.document": "Asiakirja",
    "cmp.ledger.date": "Päivämäärä",
    "cmp.ledger.contact": "Liikekumppani",
    "cmp.ledger.name": "Nimi",
    "cmp.ledger.normal": "Tavanomaista?",
    "cmp.ledger.on_account": "Tilillä",
    "cmp.ledger.in_ledger": "Reskontrassa",
    "cmp.ledger.difference": "Erotus",
    "cmp.ledger.yes": "kyllä",
    "cmp.ledger.can_be": "voi olla",
    "cmp.ledger.no": "ei",
    "cmp.ledger.not_known": "ei tiedossa",
    "cmp.ledger.action": "Mitä tehdä",
    "cmp.ledger.bad_side": "Valitkaa kentän side arvoksi customers tai suppliers.",
    "cmp.ledger.bad_account": "Antakaa yhden tilin koodi.",
    "cmp.ledger.bad_date": "Antakaa tämä päivä tai aiempi päivämäärä muodossa YYYY-MM-DD.",
    "cmp.ledger.no_report": "Tase ei ole saatavilla tässä raporttiluettelossa.",
    "cmp.ledger.invalid": "Booksin palauttamaa summaa ei voitu lukea.",
    "cmp.ledger.no_account": "Antakaa yksi reskontratili. Tiliä ei löytynyt asetuksista eikä laskuilta.",
    "cmp.ledger.sign": "Velkasaldon etumerkkiä ei voitu varmistaa tositteista. Vertailussa käytetään taseessa näkyvää etumerkkiä.",
    "cmp.ledger.absent": "Reskontratili ({codes}) puuttui taseesta. Tarkistakaa taseen määritys.",
    "cmp.ledger.calendar": "Tilikauden tietoja ei saatu. Vertailussa käytetään kalenterivuotta.",
    "cmp.ledger.whole": "Tilin saldo koskee vain valittua tiliä. Reskontran saldo kattaa koko reskontran.",
    "cmp.ledger.fallback": "Asetuksista ei löytynyt reskontratilejä. Vertailussa käytetään laskuille merkittyjä tilejä.",
    "cmp.ledger.changed": "Tositteiden määrä muuttui myös toisella tarkistuskerralla. Käynnistäkää vertailu uudelleen.",
    "cmp.ledger.count_limit": "Tositteiden määrä saavutti lukurajan. Uusia kirjauksia on voinut jäädä huomaamatta.",
    "cmp.ledger.limit": "Jo viimeisen kuukauden tietueiden määrä ylitti lukurajan. Asiakirjoja ei verrattu. Näkyvissä ovat vain kokonaissummat.",
    "cmp.ledger.shorter": "Koko jakson tietueiden määrä ylitti lukurajan. Asiakirjoja verrattiin päivästä {start} alkaen.",
    "cmp.ledger.unread": "Vertailu jäi kesken, koska Books ei palauttanut kaikkia asiakirjoja.",
    "cmp.ledger.no_years": "Books ei palauttanut tilikausia, joten vertailua ei voi tehdä aiemmalta päivältä. Pyytäkää vertailu tältä päivältä.",
    "cmp.ledger.earlier": "Aiemmin samalla tilikaudella kirjattuja tositteita oli liikaa luettavaksi. Ilman laskua tehtyjen maksujen yhteissumma voi olla puutteellinen.",
    "cmp.ledger.unknown": "Myöhempien kirjausten arvoa ei voitu laskea. Reskontran saldo ja erotus eivät ole tiedossa kyseiseltä päivältä.",
    "cmp.ledger.currency": "Kurssierot, uudelleenarvostukset, saatavien ja velkojen poiskirjaukset sekä toisen perusvaluutan summat voivat näkyä tositteina tai jäädä selittämättä.",
    "cmp.ledger.equal": "Päivänä {day} tilin {account} ({name}) saldo ja avointen laskujen yhteissumma ovat yhtä suuret. Kumpikin on {account_total}.",
    "cmp.ledger.summary": "Tilin {account} ({name}) saldo {day}: {account_total}. Avoimet laskut yhteensä: {open_invoices}. Erotus: {difference}. Asiakirjoista löytynyt osuus: {found_in_documents}. Tilapäinen erotus, ei korjattavaa: {normal_timing}. Erotuksen syntykohta tiedossa, syy tuntematon: {cause_unknown}. Paikantamatta: {not_located}.",
    "cmp.ledger.timing": "Mitään ei tarvitse korjata. Erotus on tilapäinen.",
    "cmp.ledger.only_prepayments": "Mitään ei tarvitse korjata. Erotus johtuu vain ennakkomaksuista tai maksuista ilman laskua.",
    "cmp.ledger.report_difference": "Reskontraraportti vähentää avointen laskujen summasta ennakkomaksut ja maksut ilman laskua.",
    "cmp.ledger.account_line": "Tilin {code} ({name}) saldo: {amount}. Avoimet laskut yhteensä: {opened}. Erotus: {difference}.",
    "cmp.ledger.sales_report": "Myyntireskontra",
    "cmp.ledger.purchase_report": "Ostoreskontra",
    "cmp.ledger.report": "Käyttämättömät ennakkomaksut: {prepayments}, maksut ilman laskua: {on_account}. Raportin {report} loppusumma: {report_total}.",
    "cmp.ledger.no_prepayments": "Käyttämättömiä ennakkomaksuja ei voitu lukea. Raportin {report} loppusumma ei ole tiedossa.",
    "cmp.ledger.dated": "Aiemman päivän raportin loppusumma on tässä arvio. Myöhemmin käytetyt ennakkomaksut, hyvityslaskut ja valuuttakurssit voivat muuttaa sitä.",
    "cmp.ledger.ai": "Tekoälylle: saldolla ei ole tositetta. Älkää etsikö syytä muista raporteista.",
    "cmp.ledger.sales_credit": "Myynnin hyvityslasku",
    "cmp.ledger.purchase_credit": "Oston hyvityslasku",
    "cmp.ledger.201": "Myyntilasku",
    "cmp.ledger.202": "Suoritus",
    "cmp.ledger.203": "Ostolasku",
    "cmp.ledger.204": "Maksu toimittajalle",
    "cmp.ledger.FBVc": "Alkusaldo",
    "cmp.ledger.journal": "Tosite",
    "cmp.ledger.other": "Asiakirja",
    "cmp.ledger.journal_no_contact": "Tilille kirjattu tosite ilman liikekumppania",
    "cmp.ledger.journal_no_invoice": "Tositteella on liikekumppani mutta ei laskua",
    "cmp.ledger.payment_ordered": "Maksutoimeksianto toimittajalle on tehty, mutta maksua ei ole hyväksytty",
    "cmp.ledger.other_account": "Lasku on kirjattu toiselle tilille",
    "cmp.ledger.changed_transaction": "Tosite poikkeaa asiakirjasta",
    "cmp.ledger.no_transaction": "Hyväksytyltä asiakirjalta puuttuu todennäköisesti tosite",
    "cmp.ledger.different_dates": "Eri päivämäärät",
    "cmp.ledger.credit_missing_invoice": "Hyvityslasku viittaa laskuun, jota ei ole",
    "cmp.ledger.credit_unconfirmed_invoice": "Hyvityslasku viittaa hyväksymättömään laskuun",
    "cmp.ledger.credit_other_contact": "Hyvityslasku koskee toisen asiakkaan laskua",
    "cmp.ledger.opening": "Alkusaldon kirjaus",
    "cmp.ledger.balance_without_transaction": "Taseessa ilman tositetta",
    "cmp.ledger.before_window": "Ennen päivää {date}",
    "cmp.ledger.prepayment": "Tilillä on suoritusrivi ilman laskua (ennakkomaksu)",
    "cmp.ledger.other_document": "Tosite on todennäköisesti luotu muunlaisesta asiakirjasta",
    "cmp.ledger.no_effect": "Kirjaukselta puuttuu todennäköisesti vastaava reskontramerkintä",
    "cmp.ledger.supplier_prepayment": "Tilillä on maksurivi ilman laskua (ennakkomaksu)",
    "cmp.ledger.supplier_credit": "Hyvityslasku koskee toisen toimittajan laskua",
    "cmp.ledger.do.journal_no_contact": "Jos tosite koskee laskua, kirjatkaa sen sijaan suoritus tai hyvityslasku ja kumotkaa tosite vastakirjauksella (Kirjanpito > Tositteet).",
    "cmp.ledger.do.supplier_journal_no_contact": "Jos tosite koskee laskua, kirjatkaa sen sijaan maksu tai hyvityslasku ja kumotkaa tosite vastakirjauksella (Kirjanpito > Tositteet).",
    "cmp.ledger.do.journal_no_invoice": "Raportissa Myyntireskontra summa näkyy suorituksena ilman laskua. Jos näin oli tarkoitus, älkää muuttako sitä.",
    "cmp.ledger.do.supplier_journal_no_invoice": "Raportissa Ostoreskontra summa näkyy maksuna ilman laskua. Jos näin oli tarkoitus, älkää muuttako sitä.",
    "cmp.ledger.do.payment_ordered": "Kun pankki on suorittanut maksun, merkitkää maksun tiedoissa valintaruutu OK (Ostoreskontra > Maksut).",
    "cmp.ledger.do.other_account": "Jos tiliä {other_account} ei ollut tarkoitus käyttää, hyvittäkää lasku ja tehkää uusi.",
    "cmp.ledger.do.changed_transaction": "Avatkaa asiakirjan tosite ja tarkistakaa, kumpi summa on oikein (tositteella {posted}, asiakirjassa {document}).",
    "cmp.ledger.do.no_transaction": "Jos kyseessä ei ole alkusaldolasku, joka on päivätty ennen asetuksen Tositemuodostus - Esijärj. alkupäivää, luokaa asiakirjalle tosite ylläpitotoiminnolla Luo Kirjanpidontosite.",
    "cmp.ledger.do.different_dates": "Erotusta on vain asiakirjan päivämäärän ja tositteen päivämäärän välillä. Jos näin oli tarkoitus, mitään ei tarvitse korjata.",
    "cmp.ledger.do.credit_missing_invoice": "Tarkistakaa hyvityslaskusta hyvitettävän laskun numero ({invoice}) ja korjatkaa se uudella hyvityslaskulla.",
    "cmp.ledger.do.credit_unconfirmed_invoice": "Hyväksykää lasku {invoice} tai korjatkaa hyvityslasku.",
    "cmp.ledger.do.credit_other_contact": "Kokonaissumma on oikein, mutta kahden asiakkaan saldot ovat väärin. Korjatkaa saldot vain, jos näin ei ollut tarkoitus.",
    "cmp.ledger.do.supplier_credit_other_contact": "Kokonaissumma on oikein, mutta kahden toimittajan saldot ovat väärin. Korjatkaa saldot vain, jos näin ei ollut tarkoitus.",
    "cmp.ledger.do.opening": "Verratkaa tilin alkusaldoa (Kirjanpito > Asetukset > Alkusaldot) alussa kirjattuihin avoimiin laskuihin.",
    "cmp.ledger.do.balance_without_transaction": "Syy ei selviä tästä. Ottakaa yhteyttä Books-tukeen.",
    "cmp.ledger.do.before_window": "Pyytäkää sama vertailu päivältä {previous}, niin näette kyseisen vuoden asiakirjat.",
    "cmp.ledger.do.prepayment": "Mitään ei tarvitse korjata. Erotus säilyy, kunnes ennakkomaksu kohdistetaan laskuun.",
    "cmp.ledger.do.other_document": "Avatkaa tosite ja katsokaa, mistä asiakirjasta se on luotu.",
    "cmp.column.measure": "Tunnusluku",
    "cmp.excel.month": "Kuukausi",
    "cmp.month.title": "Kuukausikatsaus",
    "cmp.month.question": "Miten viime kuukausi meni? Miten yrityksellä menee tässä kuussa? Yhteenveto omistajalle.",
    "cmp.month.setting": "Kuukausi muodossa YYYY-MM (oletuksena viimeisin päättynyt kuukausi)",
    "cmp.month.invalid": "Antakaa kuukausi muodossa YYYY-MM. Vertailuun tarvitaan myös edellinen vuosi.",
    "cmp.month.future": "Valitkaa kuluva tai aiempi kuukausi.",
    "cmp.month.no_sum": "Tunnuslukuja ei voi laskea yhteen, koska niillä on eri yksiköt.",
    "cmp.month.no_group": "Tunnuslukuja ei voi ryhmitellä, koska niillä on eri yksiköt.",
    "cmp.month.warning": "Tämä taulukko ei ole tuloslaskelma. Ostolaskuja ei voi vähentää myynnistä.",
    "cmp.month.unfinished": "Tiedot päivään {end} asti. Vertailujaksot ovat {before_start}–{before} ja {last_start}–{last}.",
    "cmp.month.change": "Muutos näyttää kuukauden {month} ja edellisen vuoden vastaavan kuukauden välisen eron.",
    "cmp.month.points": "Myyntikateprosentin muutos ilmoitetaan prosenttiyksikköinä.",
    "cmp.month.sales": "Myynti ilman ALV:tä",
    "cmp.month.customers": "Laskutetut asiakkaat",
    "cmp.month.margin": "Myyntikate %",
    "cmp.month.undefined": "Myyntikateprosenttia ei voi laskea, koska nettomyynti oli kaikilla kolmella jaksolla nolla tai negatiivinen.",
    "cmp.month.purchases": "Ostolaskut ilman ALV:tä (tavarat ja kulut)",
    "cmp.month.now": "Nyt",
    "cmp.month.as_of": "Saldot kuvaavat nykyhetkeä, eivät kuukauden lopun tilannetta.",
    "cmp.month.ar": "Myyntisaamiset",
    "cmp.month.ar_overdue": "Erääntyneet myyntisaamiset",
    "cmp.month.ap": "Ostovelat",
    "cmp.month.ap_overdue": "Erääntyneet ostovelat",
    "cmp.month.money": "Rahat pankissa ja kassassa",
    "cmp.month.accounts": "Saldo sisältää seuraavien tilien kirjanpitosaldot: {accounts}. Kirjaamattomat suoritukset ja maksut puuttuvat.",
    "cmp.month.no_balance": "Books ei palauttanut saldoa seuraaville tileille: {accounts}. Yleensä niille ei ole kirjattu mitään.",
    "cmp.month.stock": "Varaston arvo",
    "cmp.month.base": "Perusvaluutta",
    "cmp.month.no_cost": "Myyntikate ja myyntikateprosentti jäivät pois, koska yhdelläkään laskulla tai hyvityslaskulla ei ollut kustannushintaa.",
    "cmp.month.blank_cost": "Myyntikate ja myyntikateprosentti jäivät tyhjiksi puuttuvien kustannushintojen vuoksi ({months}).",
    "cmp.month.partial_cost.one": "{month} (laskuja ilman kustannusta {count}/{total}, veroton summa {net})",
    "cmp.month.partial_cost.few": "{month} (laskuja ilman kustannusta {count}/{total}, veroton summa {net})",
    "cmp.month.partial_cost.many": "{month} (laskuja ilman kustannusta {count}/{total}, veroton summa {net})",
    "cmp.month.no_field": "Myyntikate ja myyntikateprosentti eivät ole saatavilla, koska Books ei voinut varmistaa laskun myyntikatetta (TotGP).",
    "cmp.month.draft_rate": "Hyväksymättömien ostolaskujen veroton summa ei ole tiedossa, koska valuuttakurssi puuttuu.",
    "cmp.month.zero": "{part}: arvo oli nolla, joten rivi jäi pois.",
    "cmp.month.skip": "{part}: tämä osa jäi pois. {why}",
    "cmp.month.timeout": "Aika ei riittänyt tämän osan loppuun saattamiseen.",
    "cmp.month.access": "Tällä käyttäjällä ei ole käyttöoikeutta.",
    "cmp.month.unavailable": "Books ei palauttanut käyttökelpoista tulosta.",
    "cmp.month.fields": "Books ei voinut tarkistaa tarvittavia kenttiä.",
    "cmp.month.report": "Tällä käyttäjätunnuksella ei voi suorittaa tätä raporttia.",
    "cmp.month.sales_count": "Kuukauden {month} myyntiin sisältyi {invoices} ja {credits}{customers}.",
    "cmp.month.purchase_count": "Kuukauden {month} ostolaskut ovat ilman arvonlisäveroa. Mukana ovat hyväksytyt ostolaskut kirjauspäivän mukaan. {drafts}",
    "cmp.month.next": "Myynti asiakkaittain tai tuotteittain näkyy raportissa MCP/sales-by-month. Ostot toimittajittain näkyvät raportissa MCP/purchases-by-month. Kuukauden tuloksen näyttää NL/profit-loss. Tarkistakaa eräpäivän mukaan rekisteristä ARVc, keiden maksut ovat myöhässä.",
    "cmp.month.invoices.one": "{count} lasku",
    "cmp.month.invoices.few": "{count} laskua",
    "cmp.month.invoices.many": "{count} laskua",
    "cmp.month.credits.one": "{count} hyvityslasku",
    "cmp.month.credits.few": "{count} hyvityslaskua",
    "cmp.month.credits.many": "{count} hyvityslaskua",
    "cmp.month.clients.one": " (asiakkaita yhteensä: {count})",
    "cmp.month.clients.few": " (asiakkaita yhteensä: {count})",
    "cmp.month.clients.many": " (asiakkaita yhteensä: {count})",
    "cmp.gp.title": "Myyntikate kuukausittain",
    "cmp.gp.question": "Verratkaa myyntikatetta ja myyntikateprosenttia edelliseen vuoteen kuukausittain, asiakkaittain, tuoteryhmittäin, tuotteittain tai myyjittäin.",
    "cmp.column.gp_cost": "Kustannukset",
    "cmp.column.profit": "Myyntikate",
    "cmp.column.margin": "Kate %",
    "cmp.column.last_profit": "Myyntikate viime vuonna",
    "cmp.column.last_margin": "Kate % viime vuonna",
    "cmp.column.profit_change": "Myyntikatteen muutos",
    "cmp.month.negative": "Jos edellisen vuoden arvo oli negatiivinen, Muutos % jää tyhjäksi.",
    "cmp.gp.no_sum": "Prosenttilukuja ei voi laskea yhteen.",
    "cmp.gp.unverified": "Books ei palauttanut kenttäluetteloa eikä kentän {field} arvoja. En voi päätellä, onko myyntikate nolla vai onko kenttä poissa käytöstä tai muuten saavuttamattomissa.",
    "cmp.gp.basis": "Kustannus perustuu tuotekortin kustannushintaan, joka oli voimassa laskun päiväyksenä. Kirjanpidon FIFO-varastokustannusta ei käytetä. Samat luvut saa Booksissa raportista Kate, laskut. Valitkaa vain hyväksytyt laskut. Ottakaa mukaan tavalliset laskut, käteislaskut ja hyvityslaskut. Valitkaa kustannuksen perusteeksi Kustannushinta.",
    "cmp.gp.cost": "Rahti ja rivit ilman tuotetta sisältyvät myyntiin, mutta eivät lisää myyntikatetta. Siksi ne pienentävät myyntikateprosenttia. Ilman kustannushintaa tuotteen myyntikate on 100 %.",
    "cmp.gp.summary.one": "Jaksolta jäi pois {count} hyväksymätön lasku. Veroton summa: {net}.",
    "cmp.gp.summary.few": "Jaksolta jäi pois {count} hyväksymätöntä laskua. Veroton summa yhteensä: {net}.",
    "cmp.gp.summary.many": "Jaksolta jäi pois {count} hyväksymätöntä laskua. Veroton summa yhteensä: {net}.",
    "cmp.gp.shared": "Jos tämä myyjä on mukana usean myyjän yhteisessä kaupassa, koko kaupan summa lasketaan mukaan.",
    "cmp.gp.no_cost.single": "Laskuja ilman kustannusta: 1/1. Veroton summa: {net}.",
    "cmp.gp.no_cost.one": "Laskuja ilman kustannusta: {count}/{total}. Veroton summa: {net}.",
    "cmp.gp.no_cost.few": "Laskuja ilman kustannusta: {count}/{total}. Veroton summa yhteensä: {net}.",
    "cmp.gp.no_cost.many": "Laskuja ilman kustannusta: {count}/{total}. Veroton summa yhteensä: {net}.",
    "cmp.gp.all_no_cost": "Myyntikateprosenttia ei voi arvioida.",
    "cmp.gp.missing.one": "Jaksolla on {count} rivi ilman kustannushintaa. Rivin veroton myynti on {net}.",
    "cmp.gp.missing.few": "Jaksolla on {count} riviä ilman kustannushintaa. Näiden rivien veroton myynti on yhteensä {net}.",
    "cmp.gp.missing.many": "Jaksolla on {count} riviä ilman kustannushintaa. Näiden rivien veroton myynti on yhteensä {net}.",
    "cmp.gp.split": "Kun tuotepuutuote on jaettu osiin, sen myyntikateprosentti on 100 %. Kustannus näkyy osien riveillä negatiivisena myyntikatteena. Tarkastelkaa rivejä yhdessä.",
    "cmp.gp.fifo": "Laskukohtainen FIFO-kustannus (valinta \"Queued Cost\"). Jos toimitus ja lasku ovat eri kuukausilta, kuukauden kustannus poikkeaa kulutilin summasta. Ajakaa run_report(id=\"SL/gp-invoices\", spec) jaksolta {start}–{end} kuukausi kerrallaan. Aloittakaa asetuksilla sStartDate={start}, sEndDate={first_end}, flags[11]=1, flags[1]=0, flags[5]=1. Palveluissa ja toimittamattomien tavaroiden laskuissa raportin näyttämä myyntikate on 100 %.",
    "balance.account": "Tili",
    "balance.balance": "Saldo",
    "balance.names": "Nimet",
    "balance.payment_modes": "Maksutavat",
    "books.ivvc.invtype.3": "Hyvityslasku",
    "cmp.sales.title": "Myynti kuukausittain",
    "cmp.purchases.title": "Ostot kuukausittain",
    "cmp.stock.title": "Varastossa olevat tuotteet, joita ei ole myyty",
    "cmp.orders.title": "Avoimet myyntitilaukset ja varastosaldot",
    "cmp.prices.title": "Kustannushinnan alittavat hinnastohinnat",
    "cmp.customers.title": "Asiakkaat, joille ei ole tehty laskuja",
    "cmp.column.item": "Tuote",
    "cmp.column.name": "Nimi",
    "cmp.column.unit": "Yksikkö",
    "cmp.column.stock": "Varastossa",
    "cmp.column.value": "Arvo",
    "cmp.column.closed": "Suljettu",
    "cmp.column.month": "Kuukausi",
    "cmp.column.sales": "Myynti",
    "cmp.column.purchases": "Ostot",
    "cmp.column.code": "Koodi",
    "cmp.column.total": "Yhteensä",
    "cmp.column.last_month": "Sama kuukausi viime vuonna",
    "cmp.column.last_period": "Sama jakso viime vuonna",
    "cmp.column.change": "Muutos",
    "cmp.column.change_percent": "Muutos %",
    "cmp.column.deliver": "Toimitettava",
    "cmp.column.unconfirmed": "Josta hyväksymättä",
    "cmp.column.short": "Puuttuu nyt",
    "cmp.column.on_order": "Ostotilauksilla",
    "cmp.column.planned": "Josta hyväksymättömillä ostotilauksilla",
    "cmp.column.buy": "Ostettava",
    "cmp.column.orders": "Tilaukset, joihin varastosaldo ei riitä",
    "cmp.column.warehouse": "Varasto",
    "cmp.column.free": "Vapaana muissa varastoissa",
    "cmp.column.price_list": "Hinnasto",
    "cmp.column.customer": "Asiakas",
    "cmp.column.price": "Hinta",
    "cmp.column.cost": "Kustannushinta",
    "cmp.column.difference": "Erotus",
    "cmp.column.includes_vat": "Hinta sisältää ALV:n",
    "cmp.column.customer_name": "Nimi",
    "cmp.column.created": "Luotu",
    "cmp.column.unconfirmed_invoice": "Hyväksymätön lasku",
    "cmp.yes": "kyllä",
    "cmp.no": "ei",
    "cmp.no_item": "(ei tuotetta)",
    "cmp.none": "(ei määritetty)",
    "cmp.spec.per_warehouse": "Valitkaa kentän per_warehouse arvoksi yes tai no.",
    "cmp.spec.warehouse": "Antakaa yhden varaston koodi.",
    "cmp.spec.date": "Antakaa päivämäärä kenttään {name} muodossa YYYY-MM-DD.",
    "cmp.spec.invalid": "Kentän {name} päivämäärä on virheellinen.",
    "cmp.spec.order": "Kentän sStartDate päivämäärä ei saa olla myöhempi kuin kentän sEndDate päivämäärä.",
    "cmp.spec.months": "Valitkaa enintään 12 kalenterikuukautta.",
    "cmp.spec.by": "Valitkaa kenttään by jokin seuraavista arvoista: {choices}.",
    "cmp.spec.previous": "Valitkaa kentän previous_year arvoksi yes tai no.",
    "cmp.spec.year": "Tälle aloituspäivälle ei ole edellistä vuotta.",
    "cmp.purchases.spec.date": "Antakaa päivämäärä kenttään {name} muodossa YYYY-MM-DD.",
    "cmp.purchases.spec.invalid": "Kentän {name} päivämäärä on virheellinen.",
    "cmp.purchases.spec.order": "Kentän sStartDate päivämäärä ei saa olla myöhempi kuin kentän sEndDate päivämäärä.",
    "cmp.purchases.spec.months": "Valitkaa enintään 12 kalenterikuukautta.",
    "cmp.purchases.spec.by": "Valitkaa kenttään by jokin seuraavista arvoista: {choices}.",
    "cmp.purchases.spec.previous": "Valitkaa kentän previous_year arvoksi yes tai no.",
    "cmp.purchases.spec.year": "Tälle aloituspäivälle ei ole edellistä vuotta.",
    "cmp.advice.omit": "Jättäkää edellinen vuosi pois (previous_year: no).",
    "cmp.advice.shorten_or_omit": "Valitkaa lyhyempi jakso tai jättäkää edellinen vuosi pois (previous_year: no).",
    "cmp.advice.shorten": "Valitkaa lyhyempi jakso.",
    "cmp.advice.month": "Verratkaa lukuja kuukausittain (by: month).",
    "cmp.advice.item": "Valitkaa yksi tuote (f1).",
    "cmp.advice.price_list": "Valitkaa yksi hinnasto (f1).",
    "cmp.limit.lines.one": "Rekisterissä {reg}{at} on yli {count} rivi. Älkää toistako samaa hakua.",
    "cmp.limit.lines.few": "Rekisterissä {reg}{at} on yli {count} riviä. Älkää toistako samaa hakua.",
    "cmp.limit.lines.many": "Rekisterissä {reg}{at} on yli {count} riviä. Älkää toistako samaa hakua.",
    "cmp.limit.records.one": "Rekisterissä {reg}{at} on yli {count} tietue. Älkää toistako samaa hakua.",
    "cmp.limit.records.few": "Rekisterissä {reg}{at} on yli {count} tietuetta. Älkää toistako samaa hakua.",
    "cmp.limit.records.many": "Rekisterissä {reg}{at} on yli {count} tietuetta. Älkää toistako samaa hakua.",
    "cmp.timeout": "Rekisterin {reg} lukemiseen varattu aika loppui. Tietoja on liikaa yhteen vastaukseen.",
    "cmp.slow": "Books vastasi tällä kertaa liian hitaasti. Yrittäkää myöhemmin vielä kerran.",
    "cmp.incomplete.one": "Rekisterin {reg} lukeminen keskeytyi{at}. Luettu {count} tietue.",
    "cmp.incomplete.few": "Rekisterin {reg} lukeminen keskeytyi{at}. Luettu {count} tietuetta.",
    "cmp.incomplete.many": "Rekisterin {reg} lukeminen keskeytyi{at}. Luettu {count} tietuetta.",
    "cmp.no_rows": "Yksikään rivi ei vastaa suodatusehtoja.",
    "cmp.groups.one": "Näkyvissä on {count} ryhmä {total}. Näette lisää rajaamalla hakua.",
    "cmp.groups.few": "Näkyvissä on {count} ryhmää {total}. Näette lisää rajaamalla hakua.",
    "cmp.groups.many": "Näkyvissä on {count} ryhmää {total}. Näette lisää rajaamalla hakua.",
    "cmp.groups.total.one": "{count} ryhmästä",
    "cmp.groups.total.few": "{count} ryhmästä",
    "cmp.groups.total.many": "{count} ryhmästä",
    "cmp.budget.one": "Vastauksessa näkyy {count} rivi {total}. Tekoälysovelluksen vastausraja on noin {limit}. Useampi rivi ei mahtuisi yhteen vastaukseen. Summat ja ryhmät kattavat kaikki ehdot täyttävät rivit. Rajatkaa tulosta kentillä where tai select nähdäksenne loput.",
    "cmp.budget.few": "Vastauksessa näkyy {count} riviä {total}. Tekoälysovelluksen vastausraja on noin {limit}. Useampi rivi ei mahtuisi yhteen vastaukseen. Summat ja ryhmät kattavat kaikki ehdot täyttävät rivit. Rajatkaa tulosta kentillä where tai select nähdäksenne loput.",
    "cmp.budget.many": "Vastauksessa näkyy {count} riviä {total}. Tekoälysovelluksen vastausraja on noin {limit}. Useampi rivi ei mahtuisi yhteen vastaukseen. Summat ja ryhmät kattavat kaikki ehdot täyttävät rivit. Rajatkaa tulosta kentillä where tai select nähdäksenne loput.",
    "cmp.budget.limit.one": "{count} merkki",
    "cmp.budget.limit.few": "{count} merkkiä",
    "cmp.budget.limit.many": "{count} merkkiä",
    "cmp.budget.total.one": "{count} ehdot täyttävästä rivistä",
    "cmp.budget.total.few": "{count} ehdot täyttävästä rivistä",
    "cmp.budget.total.many": "{count} ehdot täyttävästä rivistä",
    "cmp.stock.unavailable": "Varastosaldoraportti ei ollut käytettävissä. Raportissa näkyvät vain määrät ilman varaston arvoa.",
    "cmp.stock.unknown.one": "Varastoarvoa ei saatu selville kaikille tuotteille. Yhteissummasta puuttuu {count} tuotteen arvo.",
    "cmp.stock.unknown.few": "Varastoarvoa ei saatu selville kaikille tuotteille. Yhteissummasta puuttuu {count} tuotteen arvo.",
    "cmp.stock.unknown.many": "Varastoarvoa ei saatu selville kaikille tuotteille. Yhteissummasta puuttuu {count} tuotteen arvo.",
    "cmp.stock.empty": "Kaikkia tuotteita, joiden varastosaldo on positiivinen, on myyty jakson aikana.",
    "cmp.stock.current": "Määrät ja varaston arvo kuvaavat nykytilannetta.",
    "cmp.stock.currency": "Perusvaluutta on {currency}.",
    "cmp.stock.excluded.one": "Myös suljetut tuotteet ovat mukana. Pois jäi {count} tuote, jonka varastosaldo on negatiivinen, sekä {sold}.",
    "cmp.stock.excluded.few": "Myös suljetut tuotteet ovat mukana. Pois jäi {count} tuotetta, joiden varastosaldo on negatiivinen, sekä {sold}.",
    "cmp.stock.excluded.many": "Myös suljetut tuotteet ovat mukana. Pois jäi {count} tuotetta, joiden varastosaldo on negatiivinen, sekä {sold}.",
    "cmp.stock.sold.one": "{count} myyty tuote",
    "cmp.stock.sold.few": "{count} myytyä tuotetta",
    "cmp.stock.sold.many": "{count} myytyä tuotetta",
    "cmp.stock.sale": "Tuote lasketaan myydyksi, jos sen määrä on positiivinen jakson aikana päivätyllä hyväksytyllä laskulla, jota ei ole mitätöity. Hyvityslasku ei ole myyntiä eikä kumoa aiempaa myyntiä.",
    "cmp.sales.cutoff": "Jakso on vielä kesken. Viime vuoden myynti on mukana vain päivään {cutoff} asti.",
    "cmp.purchases.cutoff": "Jakso on vielä kesken. Viime vuoden ostot ovat mukana vain päivään {cutoff} asti.",
    "cmp.sales.empty": "Valintaa vastaavaa myyntiä ei ollut.",
    "cmp.purchases.empty": "Valintaa vastaavia ostoja ei ollut.",
    "cmp.sales.basis": "Myynti ilmoitetaan ilman arvonlisäveroa perusvaluutassa{label}. Hyväksytyt myyntilaskut ja käteislaskut, joita ei ole mitätöity, on laskettu mukaan laskun päivämäärän perusteella. Hyvityslaskut on vähennetty.",
    "cmp.sales.summary.one": "Jaksolta jäi pois {count} hyväksymätön lasku.",
    "cmp.sales.summary.few": "Jaksolta jäi pois {count} hyväksymätöntä laskua.",
    "cmp.sales.summary.many": "Jaksolta jäi pois {count} hyväksymätöntä laskua.",
    "cmp.sales.shared": "Usean myyjän yhteinen myynti näkyy omalla rivillään, jolla ovat kaikkien myyjien koodit.",
    "cmp.purchases.currency": "Summat ovat perusvaluutassa ({base}).",
    "cmp.purchases.unknown": "Perusvaluutta ei ole tiedossa.",
    "cmp.purchases.basis": "Ostot ilmoitetaan ilman arvonlisäveroa. {currency} Hyväksytyt ostolaskut, joita ei ole mitätöity, on laskettu mukaan kirjauspäivän perusteella. Hyvityslaskut on vähennetty.",
    "cmp.purchases.summary.one": "Jaksolta jäi pois {count} hyväksymätön ostolasku.",
    "cmp.purchases.summary.few": "Jaksolta jäi pois {count} hyväksymätöntä ostolaskua.",
    "cmp.purchases.summary.many": "Jaksolta jäi pois {count} hyväksymätöntä ostolaskua.",
    "cmp.purchases.excluded": "Mukana eivät ole vastaanotetut tavarat, joita ei ole vielä laskutettu, eivätkä kulut, joista ei ole ostolaskua.",
    "cmp.purchases.rates": "Jos laskulla oli sekä valuutta että valuuttakurssi, summa muunnettiin. Ilman kurssia summa säilyi ennallaan.",
    "cmp.purchases.missing.one": "Puuttuvan valuuttakurssin vuoksi pois jäi {count} ostolasku.",
    "cmp.purchases.missing.few": "Puuttuvan valuuttakurssin vuoksi pois jäi {count} ostolaskua.",
    "cmp.purchases.missing.many": "Puuttuvan valuuttakurssin vuoksi pois jäi {count} ostolaskua.",
    "cmp.purchases.other.one": "Pois jäi {count} muuntyyppinen rivi.",
    "cmp.purchases.other.few": "Pois jäi {count} muuntyyppistä riviä.",
    "cmp.purchases.other.many": "Pois jäi {count} muuntyyppistä riviä.",
    "cmp.orders.more.one": "{numbers} ja vielä {count}",
    "cmp.orders.more.few": "{numbers} ja vielä {count}",
    "cmp.orders.more.many": "{numbers} ja vielä {count}",
    "cmp.orders.checked.one": "Tarkistettu {count} tuote {orders}.",
    "cmp.orders.checked.few": "Tarkistettu {count} tuotetta {orders}.",
    "cmp.orders.checked.many": "Tarkistettu {count} tuotetta {orders}.",
    "cmp.orders.open.one": "{count} avoimelta myyntitilaukselta",
    "cmp.orders.open.few": "{count} avoimelta myyntitilaukselta",
    "cmp.orders.open.many": "{count} avoimelta myyntitilaukselta",
    "cmp.orders.covered": "Varastosaldo riittää kaikkiin avoimiin myyntitilauksiin.",
    "cmp.orders.covered_item": "Tuotetta {code} riittää kaikkiin avoimiin myyntitilauksiin.",
    "cmp.orders.covered_warehouse": "Varastossa {warehouse} mistään avoimesta myyntitilauksesta ei puutu tavaraa.",
    "cmp.orders.covered_both": "Varastossa {warehouse} mistään avoimesta myyntitilauksesta ei puutu tuotetta {code}.",
    "cmp.orders.enough.one": "Riittävän varastosaldon vuoksi pois jäi {count} tuote. {excluded}.",
    "cmp.orders.enough.few": "Riittävän varastosaldon vuoksi pois jäi {count} tuotetta. {excluded}.",
    "cmp.orders.enough.many": "Riittävän varastosaldon vuoksi pois jäi {count} tuotetta. {excluded}.",
    "cmp.orders.enough_split.one": "Riittävän varastosaldon vuoksi pois jäi {count} rivi (tuote ja varasto). {excluded}.",
    "cmp.orders.enough_split.few": "Riittävän varastosaldon vuoksi pois jäi {count} riviä (tuote ja varasto). {excluded}.",
    "cmp.orders.enough_split.many": "Riittävän varastosaldon vuoksi pois jäi {count} riviä (tuote ja varasto). {excluded}.",
    "cmp.orders.excluded.one": "Lisäksi pois jäi {count} tuote, joka ei ole varastotuote",
    "cmp.orders.excluded.few": "Lisäksi pois jäi {count} tuotetta, jotka eivät ole varastotuotteita",
    "cmp.orders.excluded.many": "Lisäksi pois jäi {count} tuotetta, jotka eivät ole varastotuotteita",
    "cmp.orders.priority": "Myös hyväksymättömät myyntitilaukset ovat mukana. Tavara varataan ensin vanhimmalle tilaukselle. Ostotarpeesta on vähennetty avoimien ostotilausten vielä saapumattomat määrät.",
    "cmp.orders.main.one": "Jos tilaukselta ja riviltä puuttui varasto, käytettiin päävarastoa {main}. Tällaisia rivejä oli myyntitilauksilla {count} ja {purchases}.",
    "cmp.orders.main.few": "Jos tilaukselta ja riviltä puuttui varasto, käytettiin päävarastoa {main}. Tällaisia rivejä oli myyntitilauksilla {count} ja {purchases}.",
    "cmp.orders.main.many": "Jos tilaukselta ja riviltä puuttui varasto, käytettiin päävarastoa {main}. Tällaisia rivejä oli myyntitilauksilla {count} ja {purchases}.",
    "cmp.orders.no_main.one": "Päävarastoa ei ole määritetty. Rivejä ilman varastoa on myyntitilauksilla {count} ja {purchases}. Näillä riveillä varastosaldoksi laskettiin nolla.",
    "cmp.orders.no_main.few": "Päävarastoa ei ole määritetty. Rivejä ilman varastoa on myyntitilauksilla {count} ja {purchases}. Näillä riveillä varastosaldoksi laskettiin nolla.",
    "cmp.orders.no_main.many": "Päävarastoa ei ole määritetty. Rivejä ilman varastoa on myyntitilauksilla {count} ja {purchases}. Näillä riveillä varastosaldoksi laskettiin nolla.",
    "cmp.orders.purchase_lines.one": "ostotilauksilla {count}",
    "cmp.orders.purchase_lines.few": "ostotilauksilla {count}",
    "cmp.orders.purchase_lines.many": "ostotilauksilla {count}",
    "cmp.orders.move": "Siirto toisesta varastosta voi riittää kattamaan puuttuvan määrän.",
    "cmp.orders.no_sum": "Älkää laskeko vapaita varastosaldoja yhteen. Sama tavara voi näkyä usealla rivillä.",
    "cmp.orders.varieties": "Joillakin tilausriveillä on määritetty tuotevariantti. Varastosaldo sisältää tuotteen kaikki variantit.",
    "cmp.prices.basis": "Hintoja, myös asiakaskohtaisia hintoja, verrattiin tuotekortin kustannushintaan.",
    "cmp.prices.excluded": "Pois jätetyt hintarivit: {reasons}.",
    "cmp.prices.separator": "; ",
    "cmp.prices.higher.one": "{count} (hinta on vähintään kustannushinnan suuruinen)",
    "cmp.prices.higher.few": "{count} (hinta on vähintään kustannushinnan suuruinen)",
    "cmp.prices.higher.many": "{count} (hinta on vähintään kustannushinnan suuruinen)",
    "cmp.prices.zero.one": "{count} (hinta puuttuu tai on nolla tai negatiivinen)",
    "cmp.prices.zero.few": "{count} (hinta puuttuu tai on nolla tai negatiivinen)",
    "cmp.prices.zero.many": "{count} (hinta puuttuu tai on nolla tai negatiivinen)",
    "cmp.prices.cost.one": "{count} (tuotteelta puuttuu kustannushinta)",
    "cmp.prices.cost.few": "{count} (tuotteelta puuttuu kustannushinta)",
    "cmp.prices.cost.many": "{count} (tuotteelta puuttuu kustannushinta)",
    "cmp.prices.inactive.one": "{count} (hinnaston voimassaolo on päättynyt tai ei ole vielä alkanut)",
    "cmp.prices.inactive.few": "{count} (hinnaston voimassaolo on päättynyt tai ei ole vielä alkanut)",
    "cmp.prices.inactive.many": "{count} (hinnaston voimassaolo on päättynyt tai ei ole vielä alkanut)",
    "cmp.prices.unknown.one": "{count} (hinnastoa ei löydy)",
    "cmp.prices.unknown.few": "{count} (hinnastoa ei löydy)",
    "cmp.prices.unknown.many": "{count} (hinnastoa ei löydy)",
    "cmp.prices.vat.one": "{count} hinta ei alita kustannushintaa verollisena, mutta voi alittaa sen ilman arvonlisäveroa ({names}).",
    "cmp.prices.vat.few": "{count} hintaa ei alita kustannushintaa verollisena, mutta ne voivat alittaa sen ilman arvonlisäveroa ({names}).",
    "cmp.prices.vat.many": "{count} hintaa ei alita kustannushintaa verollisena, mutta ne voivat alittaa sen ilman arvonlisäveroa ({names}).",
    "cmp.prices.foreign.one": "Pois jäi {count} rivi muussa valuutassa ({names}).",
    "cmp.prices.foreign.few": "Pois jäi {count} riviä muussa valuutassa ({names}).",
    "cmp.prices.foreign.many": "Pois jäi {count} riviä muussa valuutassa ({names}).",
    "cmp.prices.no_base.one": "Perusvaluuttaa ei saatu luettua. Pois jäi {count} rivi hinnastoista, joille on määritetty valuutta ({names}).",
    "cmp.prices.no_base.few": "Perusvaluuttaa ei saatu luettua. Pois jäi {count} riviä hinnastoista, joille on määritetty valuutta ({names}).",
    "cmp.prices.no_base.many": "Perusvaluuttaa ei saatu luettua. Pois jäi {count} riviä hinnastoista, joille on määritetty valuutta ({names}).",
    "cmp.prices.empty": "Yksikään vertailukelpoinen hinta ei alita kustannushintaa.",
    "cmp.customers.checked.one": "Tarkistettu {count} aktiivinen asiakas.",
    "cmp.customers.checked.few": "Tarkistettu {count} aktiivista asiakasta.",
    "cmp.customers.checked.many": "Tarkistettu {count} aktiivista asiakasta.",
    "cmp.customers.confirmed.one": "Pois jäi {count} asiakas, jolla oli jaksolla hyväksytty lasku, jota ei ole mitätöity.",
    "cmp.customers.confirmed.few": "Pois jäi {count} asiakasta, joilla oli jaksolla hyväksytty lasku, jota ei ole mitätöity.",
    "cmp.customers.confirmed.many": "Pois jäi {count} asiakasta, joilla oli jaksolla hyväksytty lasku, jota ei ole mitätöity.",
    "cmp.customers.removed.one": "Pois jäi {count} asiakas, jolla oli jaksolla toimenpiteitä.",
    "cmp.customers.removed.few": "Pois jäi {count} asiakasta, joilla oli jaksolla toimenpiteitä.",
    "cmp.customers.removed.many": "Pois jäi {count} asiakasta, joilla oli jaksolla toimenpiteitä.",
    "cmp.customers.blank.one": "Asiakaskoodi puuttui {count} toimenpiteeltä.",
    "cmp.customers.blank.few": "Asiakaskoodi puuttui {count} toimenpiteeltä.",
    "cmp.customers.blank.many": "Asiakaskoodi puuttui {count} toimenpiteeltä.",
    "cmp.customers.empty": "Yksikään aktiivinen asiakas ei täytä ehtoja.",
    "cmp.customers.listed.one": "Luettelossa on {count} asiakas. {unconfirmed}. {none}.",
    "cmp.customers.listed.few": "Luettelossa on {count} asiakasta. {unconfirmed}. {none}.",
    "cmp.customers.listed.many": "Luettelossa on {count} asiakasta. {unconfirmed}. {none}.",
    "cmp.customers.unconfirmed.one": "Jakson aikana {count} asiakkaalla on hyväksymätön lasku",
    "cmp.customers.unconfirmed.few": "Jakson aikana {count} asiakkaalla on hyväksymätön lasku",
    "cmp.customers.unconfirmed.many": "Jakson aikana {count} asiakkaalla on hyväksymätön lasku",
    "cmp.customers.none.one": "Jakson aikana {count} asiakkaalla ei ole yhtään laskua",
    "cmp.customers.none.few": "Jakson aikana {count} asiakkaalla ei ole yhtään laskua",
    "cmp.customers.none.many": "Jakson aikana {count} asiakkaalla ei ole yhtään laskua",
    "cmp.excel.by": "Ryhmittely",
    "cmp.excel.previous_year": "Vertailu edelliseen vuoteen (oletus kyllä)",
    "cmp.excel.f1": "Yksi koodi valitun ryhmittelyperusteen mukaan",
    "cmp.excel.item_code": "Tuotekoodi",
    "cmp.excel.price_list": "Hinnaston koodi",
    "cmp.excel.per_warehouse": "Varastoittain (oletus ei)",
    "cmp.excel.warehouse": "Yhden varaston koodi (ottaa käyttöön asetuksen per_warehouse)",
    "cmp.excel.activities": "Jättäkää pois myös asiakkaat, joilla on toimenpiteitä",
    "cmp.excel.supplier": "Toimittaja",
    "cmp.excel.item_group": "Tuoteryhmä",
    "cmp.excel.account": "Kulutili",
    "cmp.excel.salesperson": "Myyjä",
    "column.code": "Koodi",
    "column.name": "Nimi",
    "column.other": "Muu",
    "excel.(blank)": "(tyhjä)",
    "excel.Company": "Yritys",
    "excel.Currency split": "Valuutoittain",
    "excel.Full report footer": "Koko raportin loppurivit",
    "excel.Group by": "Ryhmittelyperuste",
    "excel.Match": "Täsmällinen vastaavuus",
    "excel.Note": "Huomautus",
    "excel.Notice": "Ilmoitus",
    "excel.Period": "Kausi",
    "excel.Range": "Väli",
    "excel.Register": "Rekisteri",
    "excel.Report": "Raportti",
    "excel.Rows": "Rivejä",
    "excel.Sort": "Lajitteluperuste",
    "excel.Spec": "Raportin suodatin",
    "excel.Time": "Aika",
    "excel.Total": "Yhteensä",
    "excel.Where": "Suodatin",
    "excel.base_currency": "Perusvaluutta",
    "excel.gdpr": (
        "Jos jaatte henkilötietoja tekoälypalvelun kanssa, vastaatte yleisen "
        "tietosuoja-asetuksen (GDPR) noudattamisesta."
    ),
    "excel.invoices": "Laskuja",
    "excel.orders": "Myyntitilauksia",
    "excel.other_currencies": "Muut valuutat",
    "excel.rows": "Rivejä",
    "excel.serials": "Asiakirjanumerot",
    "excel.service orders": "Huoltotilauksia",
    "excel.totals": "Yhteissummat",
    "excel.totals_in_base_currency": "Yhteissummat perusvaluutassa",
    "field.accnumber": "Tilinumero",
    "field.action": "Toiminto",
    "field.acttype": "Toimenpidetyyppi",
    "field.actvc.contact": "Yhteyshenkilö",
    "field.actvc.cucode": "Kontaktin koodi",
    "field.actvc.cuname": "Kontaktin nimi",
    "field.actvc.okflag": "Tehty",
    "field.actvc.transdate": "Toimenpiteen päivämäärä",
    "field.alternativecode": "Vaihtoehtoinen koodi",
    "field.apvc.bookrval": "Avoin summa perusvaluutassa",
    "field.apvc.invoicenr": "Toimittajan laskunumero",
    "field.apvc.rval": "Avoin summa",
    "field.apvc.sernr": "Asiakirjanumero",
    "field.arcurncycode": "Valuutta",
    "field.artcode": "Tuotekoodi",
    "field.arvc.bookrval": "Avoin summa perusvaluutassa",
    "field.arvc.invoicenr": "Laskunumero",
    "field.arvc.rval": "Avoin summa",
    "field.bankcurncy": "Pankkitilin valuutta",
    "field.bankfeeval": "Pankkikulu",
    "field.bankval": "Summa pankkitilin valuutassa",
    "field.barcode": "Viivakoodi",
    "field.basesum4": "Yhteensä perusvaluutassa",
    "field.closed": "Suljettu",
    "field.code": "Koodi",
    "field.comment": "Kommentti",
    "field.contact_name": "Kontaktin nimi",
    "field.credinv": "Hyvitettävä lasku",
    "field.curncycode": "Valuutta",
    "field.curpayval": "Maksu yhteensä valuutassa",
    "field.custcode": "Asiakaskoodi",
    "field.custcontact": "Asiakkaan yhteyshenkilö",
    "field.custname": "Asiakkaan nimi",
    "field.custordnr": "Asiakkaan tilausnumero",
    "field.cuvc.already": "Jo valitut roolit",
    "field.cuvc.code": "Kontaktin koodi",
    "field.cuvc.contacts": "Kontaktit",
    "field.cuvc.countrycode": "Maakoodi",
    "field.cuvc.custtype": "Kontaktin tyyppi",
    "field.cuvc.cutype": "Asiakas",
    "field.cuvc.email": "Sähköposti",
    "field.cuvc.invaddr0": "Osoite",
    "field.cuvc.invaddr1": "Osoiterivi 2",
    "field.cuvc.invaddr2": "Kaupunki",
    "field.cuvc.invaddr3": "Postinumero",
    "field.cuvc.mobile": "Matkapuhelin",
    "field.cuvc.person": "Yhteyshenkilö",
    "field.cuvc.phone": "Puhelin",
    "field.cuvc.region": "Alue",
    "field.cuvc.role": "Kontaktin rooli",
    "field.cuvc.vetype": "Toimittaja",
    "field.cuvc.wwwaddr": "Verkkosivusto",
    "field.deadlinedate": "Määräpäivä",
    "field.deadlinetime": "Määräajan kellonaika",
    "field.doneflag": "Valmis",
    "field.duedate": "Eräpäivä",
    "field.enddate": "Päättymispäivä",
    "field.endtime": "Päättymisaika",
    "field.excveinvoicenr": "Toimittajan laskunumero",
    "field.expvc.docnr": "Asiakirjanumero",
    "field.expvc.expdate": "Kuitin päivämäärä",
    "field.expvc.name": "Työntekijän nimi",
    "field.expvc.payval": "Kululasku yhteensä",
    "field.expvc.person": "Työntekijä",
    "field.expvc.ppoknr": "Liitetyn maksatuksen numero",
    "field.expvc.sum": "Summa arvonlisäveroineen",
    "field.expvc.transdate": "Kululaskun päivämäärä",
    "field.exvatprice": "Hinta ilman arvonlisäveroa",
    "field.field": "Kenttä",
    "field.invalid": "Mitätöity",
    "field.invc.also_on": "Myös seuraavien tuotteiden käytössä",
    "field.invc.code": "Tuotekoodi",
    "field.invc.group": "Tuoteryhmä",
    "field.invc.items": "Tuotteet",
    "field.invc.name": "Tuotteen nimi",
    "field.invc.terminated": "Suljettu",
    "field.invc.unittext": "Yksikkö",
    "field.invc.uprice1": "Myyntihinta",
    "field.invdate": "Laskun päivämäärä",
    "field.invtype": "Laskutyyppi",
    "field.ipvc.cupnr": "Ennakkomaksun numero",
    "field.ipvc.invoicenr": "Myyntilaskun numero",
    "field.ipvc.paydate": "Maksun saapumispäivä",
    "field.ipvc.recval": "Saatu summa",
    "field.ipvc.transdate": "Maksun saapumispäivä",
    "field.item_name": "Tuotteen nimi",
    "field.itemtype": "Tuotetyyppi",
    "field.ivvc.addr0": "Asiakkaan nimi asiakirjassa",
    "field.ivvc.invcomment": "Laskun kommentti",
    "field.ivvc.paydate": "Maksun eräpäivä",
    "field.ivvc.sernr": "Laskunumero",
    "field.ivvc.sum1": "Yhteensä ilman arvonlisäveroa",
    "field.ivvc.sum3": "ALV",
    "field.ivvc.transdate": "Kirjauspäivä",
    "field.location": "Varasto",
    "field.mainpersons": "Vastuuhenkilöt",
    "field.name": "Nimi",
    "field.objects": "Kohteet",
    "field.objstr": "Kohteet",
    "field.officialsernr": "Virallinen sarjanumero",
    "field.okby": "Hyväksyjä",
    "field.okflag": "Hyväksytty",
    "field.okmark": "Hyväksymismerkintä",
    "field.operation": "Toiminto",
    "field.opvc.orderedflag": "Määrätty maksuun",
    "field.opvc.paydate": "Maksupäivä",
    "field.opvc.recval": "Maksettava summa",
    "field.opvc.transdate": "Kirjauspäivä",
    "field.opvc.visernr": "Ostolaskun numero Booksissa",
    "field.orddate": "Tilauspäivä",
    "field.ordernr": "Tilausnumero",
    "field.orvc.addr0": "Asiakkaan nimi asiakirjassa",
    "field.orvc.quotenr": "Tarjousnumero",
    "field.orvc.sernr": "Tilausnumero",
    "field.ourcontact": "Edustajamme",
    "field.paydeal": "Maksuehto",
    "field.paymode": "Maksutapa",
    "field.payval": "Maksu yhteensä",
    "field.plcode": "Hinnasto",
    "field.pldefvc.code": "Hinnaston koodi",
    "field.plvc.custcode": "Asiakas, jota hinta koskee",
    "field.ponr": "Ostotilauksen numero",
    "field.price": "Yksikköhinta",
    "field.projnr": "Projektinumero",
    "field.puvc.already_received": "Aiemmat tavaran vastaanottoasiakirjat",
    "field.puvc.closed_in_books": "Suljettu Booksissa",
    "field.puvc.comment_in_books": "Kommentti Booksissa",
    "field.puvc.document": "Asiakirjanumero",
    "field.puvc.left_after": "Vielä saamatta tämän vastaanoton jälkeen",
    "field.puvc.name": "Tuotteen nimi",
    "field.puvc.order_discount": "Tilauksen alennus",
    "field.puvc.order_price": "Tilauksen yksikköhinta",
    "field.puvc.order_sum": "Yksikköhinnan perusteena oleva tilausrivin summa",
    "field.puvc.ordered": "Tilattu",
    "field.puvc.ordrow": "Tilausrivi (numerointi alkaa nollasta)",
    "field.puvc.price_set_by": "Yksikköhinnan määrittää",
    "field.puvc.received": "Jo vastaanotettu",
    "field.puvc.receiving_now": "Vastaanotetaan nyt",
    "field.puvc.total": "Yhteensä",
    "field.puvc.total_set_by": "Kokonaissumman määrittää",
    "field.puvc.transdate": "Tavaran vastaanottoasiakirjan päivämäärä",
    "field.puvc.will_change_stock_by": "Varastosaldon lisäys tuotteittain",
    "field.qtdate": "Tarjouksen päivämäärä",
    "field.qtvc.addr0": "Asiakkaan nimi asiakirjassa",
    "field.qtvc.sernr": "Tarjousnumero",
    "field.quant": "Määrä",
    "field.rate": "Valuuttakurssi",
    "field.record_id": "Tietueen tunniste",
    "field.refstr": "Viitenumero",
    "field.refused": "Hylätty",
    "field.regdate": "Tallennuspäivä",
    "field.register": "Rekisteri",
    "field.regnr1": "Rekisterinumero",
    "field.regnr2": "Rekisterinumero 2",
    "field.regtime": "Tallennusaika",
    "field.rows_total": "Rivit yhteensä (määrä × hinta)",
    "field.salesman": "Myyjä",
    "field.sernr": "Asiakirjanumero",
    "field.shipdate": "Toimituspäivä",
    "field.shvc.addr0": "Asiakkaan nimi asiakirjassa",
    "field.shvc.ship": "Toimitettu määrä",
    "field.spec": "Kuvaus",
    "field.startdate": "Alkamispäivä",
    "field.starttime": "Alkamisaika",
    "field.sum": "Summa",
    "field.sum4": "Yhteensä arvonlisäveroineen",
    "field.text": "Teksti",
    "field.trvc.credval": "Kredit",
    "field.trvc.curcredval": "Kredit valuutassa",
    "field.trvc.curdebval": "Debet valuutassa",
    "field.trvc.curncy": "Valuutta",
    "field.trvc.debval": "Debet",
    "field.trvc.intyc": "Osajärjestelmä",
    "field.trvc.number": "Tositenumero",
    "field.trvc.transdate": "Kirjauspäivä",
    "field.unitcode": "Yksikkö",
    "field.uprice": "Yksikköhinta",
    "field.validuntildate": "Viimeinen voimassaolopäivä",
    "field.value": "Arvo",
    "field.vatcode": "ALV-koodi",
    "field.vatnr": "ALV-numero",
    "field.vatval": "ALV:n määrä",
    "field.vecode": "Toimittajakoodi",
    "field.veitemcode": "Toimittajan tuotekoodi",
    "field.vename": "Toimittajan nimi",
    "field.vivc.invoicenr": "Toimittajan laskunumero",
    "field.vivc.transdate": "Kirjauspäivä",
    "field.vrebate": "Alennus %",
    "field.why": "Syy",
    "file.amounts": (
        "Asiakirjoja, joiden hinnat sisältävät arvonlisäveron, on {inclusive}. Kokonaissummaa "
        "laskettaessa näiden asiakirjojen arvonlisävero on vähennetty Sum1-kentän arvosta."
    ),
    "file.credit": (
        " Negatiivisia saldoja on {negative}. Ne ovat hyvityssaldoja, eivät velkaa."
    ),
    "file.download": "Ladatkaa",
    "file.due_all": (
        "Eräpäivä puuttuu kaikista laskuista ({count}).{credit} Laskut ovat mukana tiedostossa."
    ),
    "file.due_single": "Ainoasta laskusta puuttuu eräpäivä.{credit} Lasku on mukana tiedostossa.",
    "file.due_some_many": (
        "Laskuja on {total}, ja niistä {count} on ilman eräpäivää.{credit} Nämä laskut ovat "
        "mukana tiedostossa."
    ),
    "file.due_some_one": (
        "Laskuja on {total}, ja niistä {count} on ilman eräpäivää.{credit} Tämä lasku on mukana "
        "tiedostossa."
    ),
    "file.empty": "Seuraavat kentät ovat tyhjiä kaikissa tietueissa: {fields}.",
    "file.lines_header_many": (
        "Kentät {fields} ovat rekisterin {register} rivikenttiä. find_records lukee rekisteristä "
        "{register} vain otsikkotiedot, joten nämä sarakkeet puuttuvat vastauksesta. Näette "
        "rivit ajamalla raportin (find_report) tai avaamalla yhden asiakirjan (show_documents)."
    ),
    "file.lines_header_one": (
        "Kenttä {fields} on rekisterin {register} rivikenttä. find_records lukee rekisteristä "
        "{register} vain otsikkotiedot, joten tämä sarake puuttuu vastauksesta. Näette rivit "
        "ajamalla raportin (find_report) tai avaamalla yhden asiakirjan (show_documents)."
    ),
    "file.lines_invoice_many": (
        "find_records ei lue laskun rivikenttiä {fields}. Rekisteristä {register} se lukee "
        "seuraavat rivikentät: {available}. Näette myynnin ja myyntikatteen tuotteittain "
        "toiminnolla find_report."
    ),
    "file.lines_invoice_one": (
        "find_records ei lue laskun rivikenttää {fields}. Rekisteristä {register} se lukee "
        "seuraavat rivikentät: {available}. Näette myynnin ja myyntikatteen tuotteittain "
        "toiminnolla find_report."
    ),
    "file.lines_other_many": (
        "find_records ei lue rivikenttiä {fields}. Rekisteristä {register} se lukee seuraavat "
        "rivikentät: {available}. Näette rivit ajamalla raportin (find_report) tai avaamalla "
        "yhden asiakirjan (show_documents)."
    ),
    "file.lines_other_one": (
        "find_records ei lue rivikenttää {fields}. Rekisteristä {register} se lukee seuraavat "
        "rivikentät: {available}. Näette rivit ajamalla raportin (find_report) tai avaamalla "
        "yhden asiakirjan (show_documents)."
    ),
    "file.missing": (
        "Tässä rekisterissä ({register}) ei ole kenttää {names}, joten sarake puuttuu "
        "vastauksesta. Se ei tarkoita, että arvo olisi tyhjä."
    ),
    "file.missing_many": (
        "Tässä rekisterissä ({register}) ei ole kenttiä {names}, joten nämä sarakkeet puuttuvat "
        "vastauksesta. Se ei tarkoita, että arvot olisivat tyhjiä."
    ),
    "file.no_date": "Tiedostosta puuttuvat tietueet, joilta puuttuu seuraava päivämäärä: {fields}.",
    "file.period": "Excellent Books ei vahvistanut käyttämäänsä kautta tai väliä.",
    "file.rows": (
        "Näytetyillä riveillä Sum1 sisältää arvonlisäveron, jos asiakirjan hinnat sisältävät "
        "arvonlisäveron."
    ),
    "file.secret": "Salasanat, avaimet ja maksukorttitiedot on jätetty pois.",
    "file.title": "Tiedoston lataus",
    "file.unavailable": "Tiedosto ei ole saatavilla.",
    "file.vat_many": (
        "Summat sisältävät arvonlisäveron niissä tilauksissa, joissa InclVAT on 1. Näitä "
        "tilauksia on {inclusive}. Muut summat ovat ilman arvonlisäveroa."
    ),
    "file.vat_none": "Summat ovat ilman arvonlisäveroa.",
    "file.vat_one": (
        "Summat sisältävät arvonlisäveron siinä tilauksessa, jossa InclVAT on 1. Tällaisia "
        "tilauksia on {inclusive}. Muut summat ovat ilman arvonlisäveroa."
    ),
    "group.count": "Lukumäärä",
    "group.currency": "Valuutta",
    "group.key": "Ryhmä",
    "group.name": "Nimi",
    "group.records": "Tietueita",
    "hosted.approval_many": "Hyväksyntä on voimassa vielä {minutes} minuuttia",
    "hosted.approval_one": "Hyväksyntä on voimassa vielä 1 minuutin",
    "hosted.gdpr": (
        "## Tietonne ja päätöksenne\n\nVastaukset voivat sisältää henkilötietoja Excellent "
        "Booksistanne. Tällaisia tietoja ovat esimerkiksi nimet, henkilötunnukset, "
        "sähköpostiosoitteet, puhelinnumerot ja viestit. Myös pääkirjan palkkakirjaukset voivat "
        "sisältää henkilötietoja. Henkilöstöhallinnon ja palkanlaskennan rekisterit ja raportit eivät "
        "ole käytettävissä tämän yhteyden kautta.\n\nYhteys lähettää vastaukset tekoälypalvelunne "
        "tarjoajalle. Tekoälypalvelunne tarjoaja voi säilyttää tietoja Euroopan unionin ulkopuolella.\n\n"
        "Yrityksenne on näiden tietojen rekisterinpitäjä. Yrityksenne päättää, saako tekoälypalvelun "
        "tarjoaja vastaanottaa tiedot yleisen tietosuoja-asetuksen (GDPR) ja palveluntarjoajan kanssa "
        "tekemänne sopimuksen perusteella. Excellent ei voi tehdä tätä päätöstä puolestanne.\n\n## "
        "Sisään- ja uloskirjautuminen\n\n- Kirjaudutte sisään MyStandardilla. Excellent ei koskaan näe "
        "Books-salasanaanne.\n- Excellent säilyttää kirjautumistunnisteenne salattuna, jotta pysytte "
        "kirjautuneena.\n- Kun haluatte kirjautua ulos, kirjoittakaa tekoälylle: ”Kirjaa minut ulos "
        "Excellent Booksista.”\n- Jos vain poistatte yhteyden tekoälysovelluksestanne, pysytte "
        "kirjautuneena.\n- Jos ette käytä yhteyttä 30 päivään, yhteys kirjaa teidät ulos.\n\n## Miten "
        "tiedot liikkuvat\n\n- Pyynnöt ja vastaukset kulkevat Virossa (EU) sijaitsevien Excellentin "
        "palvelimien kautta.\n- Jos pyydätte apua tuotteen käyttöön, tekoäly laatii kysymyksen ja "
        "lähettää sen Excellentin ohjepalvelimelle. Kysymys voi sisältää tietoja Booksistanne. "
        "Palvelin ei tallenna kysymystä.\n- Jos lisäätte myös Excellent Knowledge -yhteyden, tekoäly "
        "voi lähettää hakutekstiä Excellentille. Teksti voi sisältää tietoja Booksistanne. Palvelin "
        "säilyttää muistissa 1 000 viimeisintä hakua sekä kunkin haun ajankohdan ja IP-osoitteen. Ne "
        "poistuvat, kun palvelin käynnistyy uudelleen.\n\n## Muutokset Excellent Booksissa\n\n- Yhteys ei "
        "tallenna mitään ennen kuin hyväksytte muutoksen.\n- Näette esikatselun ennen hyväksymistä. "
        "Myös tekoäly näkee sen.\n- Jos muutos vaikuttaa pääkirjaan, varastoon tai maksuun, näette sen "
        "esikatselussa.\n- Hyväksytte muutokset hyväksyntäsivulla. Jos otatte keskustelussa "
        "hyväksymisen käyttöön, voitte hyväksyä useimmat muutokset vastaamalla keskustelussa ”kyllä”. "
        "Yhteys ei voi tarkistaa, että vastaus tuli teiltä.\n- Hyväksyntää odottava muutos on vain "
        "palvelimen muistissa. Se poistuu, kun palvelin käynnistyy uudelleen.\n- Books tallentaa "
        "muutoksen käyttäjätunnuksellanne.\n\n## Mitä Excellent tallentaa\n\n- Jokaisesta pyynnöstä: "
        "ajankohta, työkalu, tulos, kesto, versio, tekoälysovelluksen tyyppi, Books-palvelimenne ja "
        "yrityksenne koodi, yhteyden tunniste, raportti, rekisteri tai ohjesivu, Booksista tehtyjen "
        "tiedonhakujen määrä ja kesto sekä tietueiden määrä.\n- Jokaisesta hyväksytystä muutoksesta: "
        "ajankohta, yhteyden tunniste, rekisteri, toiminto, hyväksynnän viite, odotusaika, "
        "kirjautumistapa, tulos, kesto, tietueiden ja rivien määrä, tieto siitä, syntyikö "
        "varastotapahtuma, sekä asiakirjanumero.\n- Jokaisesta kirjautumisesta: ajankohta, yhteyden "
        "tunniste, valintanne sekä tekoälysovelluksen nimi ja paluuosoite.\n- Jokaisesta "
        "verkkopyynnöstä: ajankohta, IP-osoite, sivu ja yleensä selaimen tai sovelluksen nimi.\n- "
        "Asiakirjanumeroa lukuun ottamatta pyyntöjen ja muutosten lokitiedot eivät sisällä kenttien "
        "arvoja, esikatseluja eivätkä kysymyksiä. Excellent poistaa nämä lokitiedot noin 90 päivän "
        "kuluttua tai aiemmin.\n- Excellent säilyttää kunkin yrityksen päivittäisiä yhteissummia "
        "pidempään palvelun hinnan laskemista varten."
    ),
    "hosted.gone": (
        "Tämä muutos ei enää odota hyväksyntää. Se on voinut vanhentua, se on voitu hylätä tai se "
        "on voinut kadota palvelun käynnistyessä uudelleen. Jos painoitte painiketta ”Hyväksykää”, "
        "tarkistakaa Excellent Booksista, tallentuiko muutos, ennen kuin pyydätte tekoälyä "
        "valmistelemaan sen uudelleen."
    ),
    "hosted.hosted_approval_expired": (
        "Hyväksyntä vanheni. Mitään ei tallennettu. Luokaa uusi esikatselu."
    ),
    "hosted.hosted_approval_until": "Hyväksynnän voimassaolo päättyy",
    "hosted.hosted_approved": "Hyväksytty. Jatkakaa palaamalla keskusteluun.",
    "hosted.hosted_audit_notice": (
        "Excellent säilyttää muutoslokia asiakirjanumeroineen noin 90 päivää. Esikatselu säilyy "
        "muistissa."
    ),
    "hosted.hosted_audit_unavailable": (
        "Muutosloki ei ole käytettävissä. Pyytäkää tekoälyä valmistelemaan muutos uudelleen "
        "ennen kuin hyväksytte sen."
    ),
    "hosted.hosted_client": "Tekoälysovellus (sovelluksen itse ilmoittama nimi)",
    "hosted.hosted_client_unknown": "Sovellus ei ilmoittanut nimeään",
    "hosted.hosted_draining": (
        "Palvelu käynnistyy uudelleen. Jos olette jo hyväksynyt muutoksen, tarkistakaa ensin "
        "Excellent Booksista, tallentuiko se. Kun palvelu on taas käytettävissä, kirjautukaa "
        "uudelleen sisään ja pyytäkää tekoälyä valmistelemaan muutos uudelleen."
    ),
    "hosted.hosted_empty": "Yksikään esikatselu ei odota hyväksyntäänne.",
    "hosted.hosted_inbox": "Tarkastustanne odottavat muutokset",
    "hosted.hosted_open_where_connected": (
        "Avatkaa linkki selaimessa, jossa muodostitte yhteyden Excellent Booksiin. Linkki toimii "
        "siinä selaimessa palvelun seuraavaan uudelleenkäynnistykseen asti. Jos palvelu on "
        "käynnistynyt uudelleen tai haluatte hyväksyä muutoksen toisessa selaimessa, poistakaa "
        "yhteys tekoälypalvelustanne ja muodostakaa se uudelleen. Jos painoitte jo painiketta "
        "”Hyväksykää”, tarkistakaa ensin tilanne Excellent Booksista. Muutos on saattanut jo "
        "tallentua. Kun olette muodostanut yhteyden uudelleen, pyytäkää tekoälyä valmistelemaan "
        "muutos uudelleen. Jos otitte keskustelussa hyväksymisen käyttöön, se toimii myös "
        "uudelleenkäynnistyksen jälkeen."
    ),
    "hosted.hosted_open_where_connected_title": (
        "Avatkaa linkki selaimessa, jossa muodostitte yhteyden"
    ),
    "hosted.hosted_preview_until": "Esikatselun voimassaolo päättyy",
    "hosted.hosted_signin_time": "Kirjautumisaika",
    "hosted.preview_many": "Esikatselu on voimassa vielä {minutes} minuuttia",
    "hosted.preview_one": "Esikatselu on voimassa vielä 1 minuutin",
    "hosted.signed_in_many": "{minutes} minuuttia sitten",
    "hosted.signed_in_now": "Juuri nyt",
    "hosted.signed_in_one": "1 minuutti sitten",
    "hosted.signin_changes": "Muutokset",
    "hosted.signin_done_signout": (
        "Kun haluatte kirjautua ulos, kirjoittakaa tekoälylle: ”Kirjaa minut ulos Excellent "
        "Booksista.”"
    ),
    "hosted.signin_personal_data": "Henkilötiedot",
    "hosted.signout_help": (
        "Kirjoittakaa tekoälylle: ”Kirjaa minut ulos Excellent Booksista.” Teidät kirjataan heti "
        "ulos. Pelkkä yhteyden poistaminen tekoälysovelluksesta ei kirjaa teitä ulos. Voitte "
        "myös peruuttaa käyttöoikeuden MyStandardissa. Peruutus tulee voimaan tunnin kuluessa."
    ),
    "hosted.signout_title": "Näin kirjaudutte ulos",
    "invoice.1": "Lasku",
    "invoice.2": "Käteislasku",
    "invoice.3": "Hyvityslasku",
    "message.activity_done": (
        "Toimenpide merkitään tehdyksi (OK). Sen jälkeen Books hylkää kaikki siihen tehtävät "
        "muutokset. Toimenpidettä ei voi avata uudelleen tämän yhteyden kautta. Vain käyttäjä "
        "voi korjata sen suoraan Excellent Booksissa."
    ),
    "message.apply_note": "Mitään ei ole vielä tallennettu.",
    "message.attach_access": (
        "Tämä Excellent Books -palvelin ei salli tämän yhteyden käyttämää tiedostonsiirtoreittiä. "
        "Pyytäkää ylläpitäjää sallimaan tälle käyttäjälle WebExcellentAPI-palvelun käyttö."
    ),
    "message.attach_duplicate": (
        "Kahdella tiedostolla on sama nimi ja sama koko kilotavuina. Nimetkää toinen tiedosto "
        "uudelleen."
    ),
    "message.attach_uncertain": (
        "Tarkistakaa tietue Excellent Booksissa. Jos tiedosto puuttuu, yrittäkää uudelleen "
        "ajankohdan {time} jälkeen."
    ),
    "message.attach_unsupported": (
        "Books ei voi tallentaa liitteitä tällaiseen tietueeseen tämän yhteyden kautta. "
        "Liittäkää tiedosto suoraan Excellent Booksissa."
    ),
    "message.bank_fee_invoice": (
        "Laskun {invoice} suorituksen pankkikulu on {fee}. Excellent Books kirjaa saadun summan "
        "laskun suoritukseksi tai ennakkomaksuksi. Se kirjaa pankkikulun erikseen pankkitililtä "
        "pankkipalvelujen kulutilille. Jos pankki vähensi kulun ennen summan hyvittämistä "
        "tilille, saatu summa on asiakkaan maksama koko summa."
    ),
    "message.bank_fee_line": (
        "Tämän rivin pankkikulu on {fee}. Excellent Books kirjaa saadun summan laskun "
        "suoritukseksi tai ennakkomaksuksi. Se kirjaa pankkikulun erikseen pankkitililtä "
        "pankkipalvelujen kulutilille. Jos pankki vähensi kulun ennen summan hyvittämistä "
        "tilille, saatu summa on asiakkaan maksama koko summa."
    ),
    "message.contact_default": (
        "Excellent Books valitsee uudelle kontaktille Asiakas-valintaruudun. Jos kyseessä on "
        "toimittaja, kertokaa siitä keskustelussa."
    ),
    "message.contact_duplicate_number": (
        "Kontakteilla {other} ja {code} on sama {number_kind}. Kyseessä voi olla sama yritys. "
        "Tarkistakaa tiedot ennen hyväksymistä, sillä Excellent Books tallentaa kontaktin "
        "samasta numerosta huolimatta."
    ),
    "message.contact_exists": "Tällä koodilla on jo kontakti.",
    "message.contacts_all_roles_present": (
        "Valmisteltavaa tai tallennettavaa ei ole. Kaikki pyydetyt roolit on jo valittu."
    ),
    "message.contacts_nothing_to_plan": (
        "Valmisteltavaa tai tallennettavaa ei ole. Tarkistakaa, mitkä muutokset hylättiin ja "
        "mitkä oli jo tehty."
    ),
    "message.conversion": (
        "Asiakas, rivit ja kokonaissumma ovat peräisin alkuperäisestä asiakirjasta. Excellent "
        "Books valitsee rivit ja määrät ja luo hyväksymättömän asiakirjan. Yhteys lukee uuden "
        "asiakirjan uudelleen tarkistusta varten."
    ),
    "message.credit_stock": (
        "Lasku {invoice} vähensi varastosaldoa: {codes}. Tavara palaa varastoon vain, jos hyvityslaskussa on valittu ”Päivitä varasto”. Jos tavara palautettiin, tehkää valinta Excellent Booksissa ennen hyvityslaskun hyväksymistä."),
    "message.conversion_credit": (
        "Excellent Books luo koko laskusta hyväksymättömän hyvityslaskun, jonka päiväys on tämä "
        "päivä. Kun hyväksytte hyvityslaskun myöhemmin, asiakkaan saldo pienenee."
    ),
    "message.conversion_found": (
        "Esikatselun jälkeen alkuperäiseen asiakirjaan liitetyt uudet asiakirjat: {numbers}. Joukossa "
        "voi olla myös toisen käyttäjän asiakirja."
    ),
    "message.conversion_hold": "Books ei luonut laskua. Liikekumppanin {contact} kortilla on merkintä ”Pidossa”, eikä Books luo tilauksesta laskua ennen kuin merkintä poistetaan.",
    "message.conversion_links": (
        "Aiemmat toimitukset: {deliveries}. Aiemmat laskut: {invoices}. Tarkistakaa uuden "
        "asiakirjan määrät ennen kuin hyväksytte sen."
    ),
    "message.conversion_nothing": (
        "Books ei luonut asiakirjaa. Yleensä koko tilaus on tällöin jo toimitettu tai laskutettu."
    ),
    "message.credit_currency_mismatch": (
        "Esikatselussa ei voitu verrata hyvityslaskua laskuun {invoice}. Laskut ovat eri "
        "valuutoissa."
    ),
    "message.credit_earlier": "Laskuun {invoice} liittyy jo hyvityslaskuja: {history}.",
    "message.credit_history": (
        "Laskusta {invoice} on avoinna {open}. Aiemmat hyvityslaskut: {history}."
    ),
    "message.credit_history_empty": (
        "Laskusta {invoice} on avoinna {open}. Aiempia hyvityslaskuja ei ole."
    ),
    "message.credit_history_limited": (
        "Laskusta {invoice} on avoinna {open}. Aiempia hyvityslaskuja ovat muun muassa "
        "{history}. Esikatselussa ei voitu verrata hyvityslaskua laskuun {invoice}. Tähän "
        "laskuun viittaa vähintään {limit} tietuetta."
    ),
    "message.credit_history_limited_empty": (
        "Laskusta {invoice} on avoinna {open}. Esikatselussa ei voitu verrata hyvityslaskua "
        "laskuun {invoice}. Tähän laskuun viittaa vähintään {limit} tietuetta."
    ),
    "message.credit_missing_invoice": (
        "Esikatselussa ei voitu verrata hyvityslaskua alkuperäiseen laskuun, koska hyvitettävää "
        "laskua ei ole ilmoitettu."
    ),
    "message.credit_nothing": "Books ei luonut hyvityslaskua.",
    "message.credit_price": (
        "Tuotteen {item} hinta hyvityslaskulla on {price}. Se ylittää tuotteen korkeimman hinnan "
        "{highest} laskulla {invoice}."
    ),
    "message.credit_quantity": (
        "Tuotteen {item} määrä hyvityslaskulla on {quantity}. Määrä ylittää laskulla {invoice} "
        "jäljellä olevan määrän {remaining}."
    ),
    "message.credit_total": (
        "Hyvityslaskun summa {total} ennen arvonlisäveroa ja alennuksia ylittää laskun {invoice} "
        "avoimen summan {open}."
    ),
    "message.credit_unavailable": "Esikatselussa ei voitu verrata hyvityslaskua laskuun {invoice}.",
    "message.document_approval": (
        "Asiakirja hyväksytään (OK). Vaikutus on sama kuin hyväksyttäessä asiakirja Excellent "
        "Booksissa. Lasku kirjataan pääkirjaan, toimitus pienentää varastosaldoa ja tilaus "
        "muuttaa tilattuja määriä. Tätä ei voi perua tämän yhteyden kautta. Vain käyttäjä voi "
        "korjata asian suoraan Excellent Booksissa."
    ),
    "message.expense_account_missing": (
        "Riviltä {line} puuttuu kulutili. Antakaa riville kulutili. Muuten Excellent Books voi "
        "hylätä tallennuksen."
    ),
    "message.expense_approval": (
        "Kululasku hyväksytään (OK). Excellent Books kirjaa sen pääkirjaan. Kulut kirjataan "
        "kulutileille ja summa velaksi työntekijälle. Tätä ei voi perua tämän yhteyden kautta. "
        "Vain käyttäjä voi korjata asian suoraan Excellent Booksissa."
    ),
    "message.expense_vat_missing": (
        "Riviltä {line} puuttuu ALV-koodi. Excellent Books valitsee koodin itse. Sen mukainen "
        "verokanta voi poiketa kuitin verokannasta. Käyttäkää kuitissa ilmoitettua ALV-koodia."
    ),
    "message.hosted_apply_note": "Mitään ei ole vielä tallennettu.",
    "message.hosted_items_note": "Mitään ei ole vielä tallennettu. Tuoteryhmä määrää kulutilin.",
    "message.invoice_approval": (
        "Lasku hyväksytään (OK). Excellent Books kirjaa sen pääkirjaan. Hyväksyntää ei voi perua "
        "tämän yhteyden kautta. Hyväksytty lasku kumotaan hyvityslaskulla, jonka voitte "
        "valmistella täällä."
    ),
    "message.invoice_missing_price": (
        "Excellent Books määrittää hinnan, arvonlisäveron ja kokonaissumman vasta "
        "tallennettaessa, joten ne eivät näy tässä. Jos haluatte tarkistaa ne ensin, luokaa "
        "lasku hyväksymättä sitä."
    ),
    "message.item_control": (
        "Seuraavissa kentissä on merkkejä, joita ei tueta: {fields}. Kirjoittakaa arvo yhdelle "
        "riville ja käyttäkää tavallisia välilyöntejä."
    ),
    "message.item_duplicate_code": (
        "Toisella tuotteella on jo sama arvo kentässä ”{field}”. Tavaran vastaanottoasiakirjan "
        "rivi, jolla on tämä arvo, vastaisi molempia tuotteita ja hylättäisiin."
    ),
    "message.item_exists": "Tällä koodilla on jo tuote.",
    "message.item_missing": "Tuotteella on oltava sekä koodi että nimi.",
    "message.item_repeated": (
        "Koodi esiintyy luettelossa useita kertoja. Vain yksi esiintymä otetaan mukaan."
    ),
    "message.item_too_long": "{fields}. Tätä tuotetta ei luoda.",
    "message.items_note": "Mitään ei ole vielä tallennettu. Tuoteryhmä määrää kulutilin.",
    "message.journal_saved": "Tosite kirjataan pääkirjaan heti tallennettaessa.",
    "message.own_register": (
        "{register} on yrityksenne oma rekisteri. Sillä on oltava syöttöikkuna Excellent "
        "Booksissa. Jos syöttöikkuna puuttuu, tallennus käynnistää Excellent Booksin uudelleen "
        "kaikille käyttäjille."
    ),
    "message.payment_already_paid": (
        "Laskulla {invoice} ei ole avointa summaa Excellent Booksissa. Lasku on jo maksettu tai "
        "sitä ei ole hyväksytty. Books hyväksyy suorituksen myös maksetulle laskulle, jolloin "
        "asiakkaalle jää {excess} hyvityssaldoa. Tarkistakaa, ettei suoritusta ole syötetty "
        "kahdesti."
    ),
    "message.payment_approval": (
        "Suoritus hyväksytään. Asiakkaan laskun avoin summa pienenee heti maksetun summan verran. "
        "Ennakkomaksu jää asiakkaan hyvityssaldoksi. Tätä ei voi perua tämän yhteyden kautta. Vain "
        "käyttäjä voi korjata asian suoraan Excellent Booksissa."
    ),
    "message.payment_draft": (
        "Lähtevä maksu tallennetaan luonnoksena. Pankkiin ei lähetetä mitään. Määrätkää se "
        "maksuun Excellent Booksissa."
    ),
    "message.payment_end": (
        "Tätä ei voi perua tämän yhteyden kautta. Vain käyttäjä voi korjata asian suoraan "
        "Excellent Booksissa."
    ),
    "message.payment_overpaid": (
        "Laskusta {invoice} on avoinna {open}. Suorituksen summa on {payment} eli {excess} "
        "enemmän. Books hyväksyy suorituksen, jolloin asiakkaalle jää {excess} hyvityssaldoa."
    ),
    "message.price_list_edit": (
        "Tämä on tuotteen hinta hinnastossa {list}. Jos asiakkaalla on tuotteelle asiakaskohtainen "
        "hinta, se säilyy."
    ),
    "message.price_list_mismatch": (
        "Asiakkaalla {customer} on käytössä hinnasto {own_list}, ei hinnasto {proposed_list}. "
        "Excellent Books käyttää asiakaskohtaista hintaa vain asiakkaan omassa hinnastossa. "
        "Hinta tulee käyttöön vasta, kun asiakkaalle {customer} määritetään hinnasto "
        "{proposed_list}."
    ),
    "message.price_list_missing": (
        "Asiakkaalle {customer} ei ole määritetty hinnastoa {proposed_list} eikä muutakaan "
        "hinnastoa. Excellent Books käyttää asiakaskohtaista hintaa vain asiakkaan omassa "
        "hinnastossa. Hinta tulee käyttöön vasta, kun asiakkaalle {customer} määritetään "
        "hinnasto {proposed_list}."
    ),
    "message.quotation_date_blank": "Jätetään tyhjäksi",
    "message.quotation_date_no_retry": (
        "{date}. Jos Books hylkää päivämäärän, tarjous tallennetaan ilman sitä. Jos Books "
        "hyväksyy tämän yhteyden kautta annetun päivämäärän, se tallentaa sen tekstinä muodossa "
        "2027-01-31. Sen jälkeen tarjousta ei voi enää muuttaa tämän yhteyden kautta. Tehkää "
        "muutokset suoraan Excellent Booksissa."
    ),
    "message.quotation_date_omitted": (
        "Päivämäärä jätetään tyhjäksi. Antakaa se suoraan Excellent Booksissa. Jos annatte "
        "päivämäärän tämän yhteyden kautta, ette voi enää muuttaa tarjousta sen kautta."
    ),
    "message.quotation_date_retry": (
        "{date}. Jos Books hylkää päivämäärän, sitä yritetään tallentaa vielä kerran toisessa "
        "muodossa. Jos sekin epäonnistuu, tarjous tallennetaan ilman päivämäärää. Jos Books "
        "hyväksyy tämän yhteyden kautta annetun päivämäärän, se tallentaa sen tekstinä muodossa "
        "2027-01-31. Sen jälkeen tarjousta ei voi enää muuttaa tämän yhteyden kautta. Tehkää "
        "muutokset suoraan Excellent Booksissa."
    ),
    "message.receipt_later": (
        "Excellent Books ei hyväksy tätä saapuvaa toimitusta. Varastossa on myöhempi kirjaus: {document}, {day} ({where}). Asettakaa päivämääräksi {day} tai myöhempi."),
    "message.receipt_later_many": (
        "Excellent Books ei hyväksy tätä saapuvaa toimitusta. Varastossa on myöhempiä kirjauksia, esimerkiksi {document}, {day} ({where}). Asettakaa myöhempi päivämäärä."),
    "message.receipt_later_future": (
        "Excellent Books ei hyväksy tätä saapuvaa toimitusta. Varastokirjauksen päivämäärä on tulevaisuudessa: {document}, {day}. Se estää hyväksynnän siihen päivään asti: {where}. Korjatkaa ensin kyseinen asiakirja."),
    "message.receipt_later_unchecked": (
        "Päivämääräjärjestystä ei voitu tarkistaa kokonaan, koska myöhempiä varastokirjauksia on yli 1 000."),
    "message.receipt_before_order": (
        "Excellent Books ei hyväksy tätä saapuvaa toimitusta. Sen päivämäärä {day} on aikaisempi kuin ostotilauksen {number} päivämäärä {order_day}."),
    "message.receipt_closed": (
        "Excellent Books ei hyväksy tätä saapuvaa toimitusta. Suljetut tuotteet: {codes}. Poistakaa ensin tuotekortilta valinta ”Suljettu” tai poistakaa rivi."),
    "message.receipt_structured": (
        "Excellent Books ei hyväksy tätä saapuvaa toimitusta. Tuotepuutuotteita ei voi vastaanottaa varastoon: {codes}. Vastaanottakaa niiden osat."),
    "message.receipt_not_stocked": (
        "Nämä eivät ole varastotuotteita: {codes}. Excellent Books voi siksi hylätä tämän saapuvan toimituksen. Jos se hyväksyy sen, näiden varastosaldo ei muutu."),
    "message.receipt_supplier": (
        "Excellent Books ei hyväksy tätä saapuvaa toimitusta. Toimittaja {supplier} on suljettu tai pidossa."),
    "message.receipt_serial": (
        "Excellent Books voi hylätä tämän saapuvan toimituksen. Sarja- tai eränumero tarvitaan näille: {codes}. Syöttäkää tämä saapuva toimitus Excellent Booksissa."),
    "message.receipt_over": (
        "Tällä saapuvalla toimituksella vastaanotetaan enemmän kuin ostotilauksella {number} on jäljellä: {items}."),
    "message.receipt_over_item": (
        "{code} (jäljellä {left}, tässä {now})"),
    "message.receipt_open_order": (
        "Tällä toimittajalla on avoimia ostotilauksia samoista tuotteista: {codes}. Jos tuotteet kuuluvat johonkin niistä, tehkää saapuva toimitus uudelleen ostotilauksen numerolla. Muuten ostotilaus jää avoimeksi."),
    "message.receipt_same": (
        "Tämän toimittajan saapuvassa toimituksessa {number} ({day}) on samat tuotteet ja määrät. Onko kyseessä sama toimitus?"),
    "message.receipt_price_card": (
        "Tarkistakaa hinta. Se poikkeaa paljon tuotekortin kustannushinnasta: {items}."),
    "message.receipt_price_card_item": (
        "{code} (tässä {price}, kortilla {cost})"),
    "message.receipt_price_order": (
        "Hinta poikkeaa ostotilauksen {number} hinnasta: {items}."),
    "message.receipt_price_order_item": (
        "{code} (tässä {price}, tilauksella {cost})"),
    "message.receipt_price_zero": (
        "Hinta on 0: {codes}. Tavarat tulevat varastoon ilman arvoa, ja tuotekortin kustannushinta voi muuttua nollaksi."),
    "message.receipt_price_none": (
        "Hintaa ei ole annettu, eikä tuotekortilla ole kustannushintaa: {codes}. Excellent Books voi ottaa tavarat varastoon hintaan 0."),
    "message.receipt_future": (
        "Saapuvan toimituksen päivämäärä {day} on tulevaisuudessa."),
    "message.receipt_future_order": (
        "Saapuvan toimituksen päivämäärä {day} on tulevaisuudessa. Sen jälkeen Excellent Books voi hylätä näiden tuotteiden aikaisemmat varastoasiakirjat siihen päivään asti."),
    "message.receipt_confirm": (
        "Mitään ei ole vielä tallennettu. Tavaran vastaanottoasiakirja luodaan hyväksyttynä, joten "
        "varastosaldo kasvaa heti."
    ),
    "message.receipt_lookup_failed": (
        "Yhteys ei voinut tarkistaa, onko Excellent Booksissa jo tämän toimittajan tavaran "
        "vastaanottoasiakirja laskunumerolla {invoice}. Tarkistakaa Booksista, ettei toimitusta "
        "ole jo vastaanotettu."
    ),
    "message.receipt_seen": (
        "Tämän toimittajan aiemmat tavaran vastaanottoasiakirjat laskunumerolla {invoice} "
        "Excellent Booksissa: {receipts}. Tarkistakaa ennen hyväksymistä, ettei kyseessä ole sama "
        "toimitus. Hyväksyminen lisää tavarat varastoon uudelleen."
    ),
    "message.row_without_price": (
        "Riviltä puuttuu hinta. Excellent Books hakee sen tallennettaessa hinnastosta tai "
        "tuotekortilta."
    ),
    "message.unknown_item_code": (
        "Excellent Booksissa ei ole tuotetta koodilla {code}. Tarkistakaa koodi ennen "
        "hyväksymistä."
    ),
    "message.unknown_item_codes": (
        "Excellent Booksissa ei ole tuotteita koodeilla {codes}. Tarkistakaa koodit ennen "
        "hyväksymistä."
    ),
    "note.balances": (
        "Saldot ajankohtana {date} perusvaluutassa. Mukana ovat vain hyväksytyt tositteet."
    ),
    "note.base": "Kaikki summat ovat perusvaluutassa.",
    "note.confirmed": "Laskennassa otettiin huomioon vain hyväksytyt tietueet.",
    "note.confirmed_invoices": (
        "Yhteissummiin sisältyvät hyväksytyt laskut, käteislaskut ja hyvityslaskut."
    ),
    "note.credit": "Hyvityslaskujen summat on vähennetty.",
    "note.currency.many": (
        "{noun} on yhteensä {total}. Niistä {other} on muussa valuutassa. Yhteissummat ovat "
        "perusvaluutassa."
    ),
    "note.currency.one": (
        "{noun} on yhteensä {total}. Niistä {other} on muussa valuutassa. Yhteissummat ovat "
        "perusvaluutassa."
    ),
    "note.defaults": "Käyttämättä jääneet oletussuodattimet",
    "note.details": (
        "Tiedostosta jätettiin pois kontakteja ja toimenpiteitä koskevia tietorivejä. Pois "
        "jätettyjä rivejä on {details}."
    ),
    "note.invalidated.many": "Laskennasta jätettiin pois {n} mitätöityä tietuetta.",
    "note.invalidated.one": "Laskennasta jätettiin pois {n} mitätöity tietue.",
    "note.invoices": "Yhteissummiin sisältyvät laskut, käteislaskut ja hyvityslaskut.",
    "note.join": (
        "Haku rajattiin rekisterin {register} tietueisiin, joissa {field} = {value}. Tällaisia "
        "tietueita oli {count}. Kaikkiaan {total} rivistä {kept} täytti ehdon."
    ),
    "note.join_limit": (
        " Haku saavutti {limit} tietueen enimmäismäärän, joten suodatus voi olla puutteellinen. "
        "Rajatkaa hakua tarkemmin ennen kuin luotatte yhteissummaan."
    ),
    "note.language": (
        "Jos tätä kieltä ei ole asennettu Books-palvelimelle, otsikot voivat olla englanniksi."
    ),
    "note.language_unavailable": (
        "Pyydettyä kieltä ei otettu käyttöön. Se edellyttää Booksin versiota 8.5.56.1381 tai "
        "uudempaa."
    ),
    "note.ledger": (
        "Maksut ja hyvityslaskut näkyvät omilla riveillään. Jos maksut näkyvät laskun alla, saldo "
        "on juokseva. Älkää laskeko viimeisen summasarakkeen saldoja yhteen."
    ),
    "note.log": (
        "Loki kattaa koko Books-palvelimen ja kaikki sen yritykset. Siinä näkyvät muiden "
        "käyttäjien kirjautumiset, IP-osoitteet ja joitakin käyttötilastoja. Books sallii lokin "
        "lukemisen kaikille käyttäjille, joilla on oikeus ajaa tämä raportti."
    ),
    "note.none": "Laskentasääntö ei jättänyt yhtään tietuetta pois.",
    "note.of another kind.many": "Laskennasta jätettiin pois {n} muuntyyppistä tietuetta.",
    "note.of another kind.one": "Laskennasta jätettiin pois {n} muuntyyppinen tietue.",
    "note.payments": "Laskennassa otettiin huomioon vain hyväksytyt lähtevät maksut.",
    "note.subtotal_warning": (
        "Raportti tulostaa omat välisummarivinsä, jotka sisältyvät tähän summaan. Katsokaa "
        "raportin yhteensä-riviä tai rajatkaa tulos riveihin, joilla on tilinumero."
    ),
    "note.subtotals": "Välisummat ja loppusumma koskevat koko tulostettua raporttia.",
    "note.title_only": (
        "Tulos näyttää sisältävän vain raportin otsikkotiedot. Tyhjä raportti tuottaa tällaisen "
        "tuloksen, jossa on vähän sarakkeita ja vain muutama rivi."
    ),
    "note.unconfirmed.many": "Laskennasta jätettiin pois {n} hyväksymätöntä tietuetta.",
    "note.unconfirmed.one": "Laskennasta jätettiin pois {n} hyväksymätön tietue.",
    "note.unknown": "Seuraavien tilien saldoja ei saatu: {names}. Ne eivät sisälly yhteissummaan.",
    "outcome.access": (
        "Excellent Books hylkäsi muutoksen, koska käyttäjätunnuksellanne ei ole siihen oikeutta. "
        "Yleensä Books ei tällöin tallenna mitään, mutta yhteys ei voinut varmistaa asiaa. "
        "Tarkistakaa Excellent Booksista, tallentuiko muutos, ennen kuin yritätte uudelleen."
    ),
    "outcome.changed": (
        "Books tai toinen käyttäjä muutti seuraavia kenttiä tallennuksen jälkeen: {fields}. "
        "Tarkistakaa ne Booksissa."
    ),
    "outcome.quotation": (
        "Excellent Books hylkäsi muutoksen virheellä 1142. Virhe koskee tarjouksen (QTVc) nykyistä "
        "ValidUntilDate-kentän arvoa. Books lukee päivämäärän muodossa, joka vaihtelee päivittäin. "
        "Yleensä Books ei tällöin tallenna mitään, mutta yhteys ei voinut varmistaa asiaa. "
        "Tarkistakaa Excellent Booksista, tallentuiko muutos, ennen kuin yritätte uudelleen. Muutos "
        "on tehtävä suoraan Excellent Booksissa."
    ),
    "page.ack": "Ymmärrän hyväksymisen vaikutukset ja sen, ettei hyväksyntää voi perua täällä",
    "page.ack_payment": "Ymmärrän, että maksu muuttuu eikä muutosta voi perua täällä",
    "page.ack_required": "Merkitkää ennen hyväksymistä, että ymmärrätte varoituksen.",
    "page.ack_required_payment": (
        "Merkitkää ennen hyväksymistä, että ymmärrätte maksua koskevan varoituksen."
    ),
    "page.already_used": (
        "Tämä esikatselu on jo hyväksytty. Voitte seurata etenemistä keskustelussa."
    ),
    "page.approval_unavailable": (
        "Tämä hyväksyntälinkki on jo käytetty tai vanhentunut. Palatkaa keskusteluun. Jos "
        "painoitte jo painiketta ”Hyväksykää”, tarkistakaa Excellent Booksista, tallentuiko "
        "muutos, ennen kuin pyydätte uutta esikatselua."
    ),
    "page.approve": "Hyväksykää",
    "page.approved": "Hyväksytty. Muutosta tallennetaan...",
    "page.attachments_busy": "Excellent Books on varattu. Yrittäkää myöhemmin uudelleen.",
    "page.attachments_duplicate": (
        "Kahdella tiedostolla on sama nimi ja sama koko kilotavuina. Nimetkää toinen tiedosto "
        "uudelleen."
    ),
    "page.attachments_ended": "Excellent Books -istuntonne päättyi. Muodostakaa yhteys uudelleen.",
    "page.attachments_limit": (
        "Yhteen muutokseen voi liittää enintään 10 tiedostoa, joiden yhteiskoko on enintään 50 Mt."
    ),
    "page.attachments_missing": "Valitkaa hyväksyntäsivulla tiedosto jokaiselle liitteelle.",
    "page.books_user": "Books-käyttäjä",
    "page.chat_code": "Hyväksyntäkoodi",
    "page.chat_new_record": "uusi tietue",
    "page.chat_record": "Tietue",
    "page.chat_warning": "Tämän muutoksen hyväksyntää ei voi perua täällä.",
    "page.chat_warning_payment": "Hyväksyminen muuttaa maksua. Muutosta ei voi perua täällä.",
    "page.col_after": "Jälkeen",
    "page.col_before": "Ennen",
    "page.col_field": "Kenttä",
    "page.col_value": "Arvo",
    "page.company": "Yritys",
    "page.connection_changed": (
        "Tämä esikatselu liittyy eri Books-yhteyteen kuin nyt tallennettu yhteys. Mitään ei "
        "tallennettu. Pyytäkää tekoälyä valmistelemaan esikatselu uudelleen."
    ),
    "page.connection_changed_result": (
        "Tämä muutos liittyy eri Books-yhteyteen kuin nyt tallennettu yhteys. Tarkistakaa tulos "
        "keskustelusta."
    ),
    "page.consent_needed": (
        "Näiden tietojen jakamista koskeva suostumus on poistettu käytöstä tässä Books-yhteydessä, "
        "joten tietoja ei näytetä. Ottakaa suostumus käyttöön yhteysasetuksissa ja ladatkaa sivu "
        "uudelleen."
    ),
    "page.decline": "Hylätkää",
    "page.decline_all": "Hylätkää kaikki",
    "page.declined": "Hylätty. Esikatselussa näkyvää muutosta ei toteuteta.",
    "page.details": "Muut tiedot",
    "page.document_now": "Asiakirjan nykyinen sisältö (avatkaa nähdäksenne kaikki kentät ja rivit)",
    "page.done": "Valmis. Tulos näkyy alla.",
    "page.error": "Pyyntöä ei voitu käsitellä.",
    "page.executing": "Esikatselussa näkyvää muutosta toteutetaan. Tarkistakaa tulos keskustelusta.",
    "page.expired": "Esikatselu vanheni. Luokaa uusi esikatselu ennen hyväksymistä.",
    "page.fields": "Kentät ja asiakirjan esikatselu",
    "page.ledger": "Hyväksymistä koskevan varoituksen kuittaus",
    "page.ledger_payment": "Maksua koskevan varoituksen kuittaus",
    "page.line": "Rivi",
    "page.line_now": "Koko rivin nykyinen sisältö",
    "page.lines": "Rivit",
    "page.new_line": "uusi rivi",
    "page.note": "Huomautus",
    "page.operation": "Toiminto",
    "page.other_browser": (
        "Tämä sivu avautuu vain selaimessa, jossa se avattiin ensimmäisen kerran. Käyttäkää "
        "samaa selainta tai pyytäkää keskustelussa tekoälyä valmistelemaan muutos uudelleen."
    ),
    "page.queued": "Jonossa olevat esikatselut",
    "page.race_gap": (
        "Jos joku muuttaa samaa asiakirjaa Booksissa juuri tallennushetkellä, sitä ei voi estää. "
        "Saatte siitä ilmoituksen tallennuksen jälkeen."
    ),
    "page.record_type": "Tietuetyyppi",
    "page.result": "Tulos",
    "page.server": "Palvelin",
    "page.settings_unreadable": (
        "Yhteysasetuksia ei voitu juuri nyt lukea, joten tietoja ei näytetä eikä uusia "
        "toimintoja käynnistetä. Ladatkaa sivu hetken kuluttua uudelleen."
    ),
    "page.signin_address": "Excellent Books -palvelimen osoite",
    "page.signin_address_hint": (
        "Esimerkiksi https://yrityksenne.excellent.ee:1234 — jos olette epävarma, kysykää "
        "Books-ylläpitäjältänne."
    ),
    "page.signin_address_refused": (
        "Tätä osoitetta ei ole Excellent Books -palvelinten luettelossa. Tarkistakaa osoite ja "
        "portti tai kysykää Excellent-konsultiltanne."
    ),
    "page.signin_busy": "Kirjautumispalvelu on varattu. Yrittäkää myöhemmin uudelleen.",
    "page.signin_chat_help": (
        "Jos otatte käyttöön muutosten hyväksymisen keskustelussa, muutos tallennetaan, kun "
        "vastaatte keskustelussa ”kyllä”. Jos muutos johtaa kirjaukseen pääkirjassa, aiheuttaa "
        "varastotapahtuman tai muuttaa maksua, näette sen ennen vastaamista. Tekoäly välittää "
        "vastauksenne eteenpäin. Yhteys ei voi tarkistaa, että vastaus tuli teiltä."
    ),
    "page.signin_chat_tick": "Sallin muutosten hyväksymisen keskustelussa",
    "page.signin_client": "Kirjautumista pyysi {client}.",
    "page.signin_client_unnamed": "tekoälysovellus",
    "page.signin_company_add": "+ Lisätkää yritys",
    "page.signin_company_from_address": (
        "Liittämässänne osoitteessa oli eri yritys kuin lomakkeella. Alla näkyy nyt osoitteesta "
        "saatu yrityksen koodi. Tarkistakaa se ja kirjautukaa uudelleen sisään."
    ),
    "page.signin_company_hint": (
        "Antakaa yrityksen koodi Booksin yritysluettelon Koodi-sarakkeesta, esimerkiksi 1 tai "
        "MED. Sama MyStandard-kirjautuminen koskee kaikkia yrityksiä."
    ),
    "page.signin_company_invalid": (
        "Antakaa kukin yrityksen koodi vain kerran ja ilman välilyöntejä, esimerkiksi 1 tai MED."
    ),
    "page.signin_company_named": (
        "Yritystä {company} ei voitu avata tällä kirjautumisella. Poistakaa se luettelosta tai "
        "pyytäkää Books-ylläpitäjältänne käyttöoikeutta."
    ),
    "page.signin_company_remove": "Poistakaa yritys",
    "page.signin_done_back": "Ohjaamme teidät takaisin tekoälypalveluunne.",
    "page.signin_done_companies": "Yhdistetyt yritykset: {companies}.",
    "page.signin_done_continue": "Jatkakaa",
    "page.signin_done_title": "Olette kirjautunut sisään",
    "page.signin_gdpr_required": "Valitkaa henkilötietoja koskeva valintaruutu.",
    "page.signin_gdpr_scroll": "Voitte lukea koko tekstin vierittämällä ruudun sisältöä.",
    "page.signin_gdpr_tick": (
        "Annan suostumukseni henkilötietojen jakamiseen käyttämäni tekoälypalvelun kanssa"
    ),
    "page.signin_in_progress": "Kirjautuminen on jo käynnissä.",
    "page.signin_intro": (
        "Yhdistäkää tekoälypalvelunne Excellent Booksiin. Kirjaudutte sisään MyStandardilla. "
        "Tällä sivulla ei koskaan kysytä Books-salasanaanne."
    ),
    "page.signin_invalid": "Aloittakaa kirjautuminen uudelleen tekoälypalvelustanne.",
    "page.signin_limited": (
        "Kirjautumisyrityksiä on ollut liian monta. Yrittäkää myöhemmin uudelleen."
    ),
    "page.signin_link_expired": (
        "Tämä kirjautumislinkki on jo käytetty tai vanhentunut. Palatkaa tekoälysovellukseenne "
        "ja muodostakaa yhteys Excellent Booksiin uudelleen."
    ),
    "page.signin_mystandard_cancelled": (
        "Kirjautuminen MyStandardilla jäi kesken. Yrittäkää uudelleen."
    ),
    "page.signin_mystandard_refused": (
        "Excellent Books ei hyväksynyt tätä MyStandard-kirjautumista. Books-käyttäjänne "
        "kirjautumissähköpostin on oltava sama kuin MyStandard-tilinne sähköpostiosoite. Ottakaa "
        "yhteyttä Books-ylläpitäjäänne."
    ),
    "page.signin_mystandard_unavailable": (
        "MyStandard ei vastannut. Yrittäkää minuutin kuluttua uudelleen."
    ),
    "page.signin_rest_api_refused": (
        "Books-käyttäjällänne ei ole oikeutta käyttää REST API -rajapintaa. Pyytäkää "
        "Books-ylläpitäjäänne sallimaan käyttäjällenne toiminto ”Rest API”. Kirjautukaa sitten "
        "uudelleen sisään."
    ),
    "page.signin_stay": (
        "Pysytte kirjautuneena, kunnes kirjaudutte ulos. Kun haluatte kirjautua ulos, "
        "kirjoittakaa tekoälylle: ”Kirjaa minut ulos Excellent Booksista.”"
    ),
    "page.signin_submit": "Kirjautukaa MyStandardilla",
    "page.signin_title": "Kirjautuminen Excellent Booksiin",
    "page.signin_unavailable": (
        "Kirjautuminen ei ole juuri nyt käytettävissä. Yrittäkää myöhemmin uudelleen."
    ),
    "page.signin_unreachable": "Excellent Books -palvelimeen ei saada yhteyttä.",
    "page.signin_writes_tick": (
        "Tekoäly saa valmistella muutoksia. Jokainen muutos odottaa hyväksyntääni"
    ),
    "page.target": "Muutettava tietue",
    "page.title": "Tarkistakaa muutos ennen tallennusta",
    "page.unfinished_checked": "Tarkistin asian Excellent Booksista",
    "page.unfinished_description_contacts_many": "kontaktimuutosten erä, {count} tallennusta",
    "page.unfinished_description_contacts_one": "kontaktimuutosten erä, {count} tallennus",
    "page.unfinished_description_goods_receipt_many": "tavaran vastaanottoasiakirja, {count} riviä",
    "page.unfinished_description_goods_receipt_one": "tavaran vastaanottoasiakirja, {count} rivi",
    "page.unfinished_description_items_many": "tuotemuutosten erä, {count} tallennusta",
    "page.unfinished_description_items_one": "tuotemuutosten erä, {count} tallennus",
    "page.unfinished_description_record_change_many": "tietueen muutos, {count} tallennusta",
    "page.unfinished_description_record_change_one": "tietueen muutos, {count} tallennus",
    "page.unfinished_description_unknown": "tuntematon muutos",
    "page.unfinished_register_unknown": "tuntematon",
    "page.unfinished_required": (
        "Tarkistakaa tilanne Excellent Booksista ja merkitkää valintaruutu ennen hyväksymistä."
    ),
    "page.unfinished_time_unknown": "tuntematon",
    "page.unfinished_unavailable": (
        "Varoitusta ei voitu poistaa. Jos aiempaa muutosta tallennetaan vielä, odottakaa "
        "tallennuksen päättymistä."
    ),
    "page.unfinished_write": (
        "Aiempi tallennus on saattanut jäädä kesken ({description}, rekisteri: {register}, "
        "ajankohta: {time}). Tarkistakaa tilanne Excellent Booksista ennen hyväksymistä."
    ),
    "page.warning": "Varoitus",
    "preview.already_attached": "Jo liitetty",
    "preview.approved": "hyväksytty",
    "preview.attachments": "Liitteet",
    "preview.blank": "(tyhjä)",
    "preview.choose": "Valitkaa tiedosto hyväksyntäsivulla",
    "preview.draft": "luonnos",
    "preview.item_length": (
        "Kentässä {key} ({field}) on {length} merkkiä. Excellent Booksissa tuotteen kenttään "
        "{field} mahtuu enintään {limit} merkkiä"
    ),
    "preview.line": "Rivi ",
    "preview.more": " ja {more} muuta",
    "preview.no": "Ei",
    "preview.not_attempted": "Ei lähetetty",
    "preview.registration": "rekisterinumero",
    "preview.saved": "Tallennettu",
    "preview.total": "yhteensä",
    "preview.unverified": "Vahvistamatta",
    "preview.vat": "ALV-numero",
    "preview.yes": "Kyllä",
    "reason.field.1007.AccNumber": "Books ei tunnista tämän rivin tiliä.",
    "reason.field.1010.AccNumber": "Riviltä puuttuu tili.",
    "reason.field.1028.MainPersons": "Books ei tunnista tätä henkilökoodia.",
    "reason.field.1028.Person": (
        "Books ei tunnista tätä henkilökoodia. Antakaa henkilökoodi siinä muodossa kuin se on "
        "Booksissa. Voitte tarkistaa koodin esimerkiksi aiemmista kululaskuista."
    ),
    "reason.field.1043.Objects": "Books ei tunnista rivillä olevaa kohdetta.",
    "reason.field.1053.PayDate": "Books edellyttää maksupäivää. Antakaa maksupäivä.",
    "reason.field.1058.EndDate": (
        "Books edellyttää, että päättymispäivä (EndDate) on sama kuin alkamispäivä (TransDate) "
        "tai sitä myöhempi. Tämä ilmoitus tulee, kun päättymispäivä on ennen alkamispäivää."
    ),
    "reason.field.1058.PLReplCode": (
        "Hinnasto, jolle on määritetty voimassaoloaika, korvaa toisen hinnaston siksi ajaksi. "
        "Antakaa korvattavan hinnaston koodi kentässä PLReplCode."
    ),
    "reason.field.1058.VATCode": (
        "Books edellyttää tälle riville ALV-koodia (VATCode). Jos kyseessä on ennakkomaksu, "
        "käyttäkää sen myynnin ALV-koodia, jota ennakkomaksu koskee."
    ),
    "reason.field.1075.Number": (
        "Books ei kirjaa tositteita tilikausien ulkopuolelle. Päivämäärä ei kuulu yrityksen "
        "mihinkään tilikauteen (Kirjanpito, Tilikaudet). Valitkaa jonkin tilikauden päivämäärä "
        "tai lisätkää tilikausi ensin Excellent Booksissa."
    ),
    "reason.field.1075.SerNr": (
        "Books ei kirjaa tositteita tilikausien ulkopuolelle. Päivämäärä ei kuulu yrityksen "
        "mihinkään tilikauteen (Kirjanpito, Tilikaudet). Valitkaa jonkin tilikauden päivämäärä "
        "tai lisätkää tilikausi ensin Excellent Booksissa."
    ),
    "reason.field.1102.OKFlag": (
        "Books ei sallinut hyväksynnän perumista. Tarkistakaa Booksista, miten tietueen voi "
        "korjata."
    ),
    "reason.field.1119.CredInv": (
        "Books ei löytänyt hyvitettävää laskua. Antakaa sen laskunumero kentässä CredInv."
    ),
    "reason.field.1119.OrdRow": (
        "Books ei löytänyt hyvitettävää laskua. Antakaa sen laskunumero kentässä CredInv."
    ),
    "reason.field.1120.ArtCode": "Books ei tunnista tämän rivin tuotekoodia.",
    "reason.field.1120.CountryCode": (
        "Books ei tunnista tätä maakoodia. Käyttäkää Booksin omassa maaluettelossa olevaa "
        "koodia, esimerkiksi EE, LV tai FI."
    ),
    "reason.field.1120.CustCode": (
        "Books ei löytänyt tämän suoritusrivin asiakasta. Jos kyseessä on ennakkomaksu, "
        "tarkistakaa asiakaskoodi."
    ),
    "reason.field.1120.Group": "Books ei tunnista tätä ryhmäkoodia.",
    "reason.field.1120.PLCode": "Books ei tunnista tätä hinnaston koodia.",
    "reason.field.1120.VATCode": (
        "Books ei tunnista tämän rivin ALV-koodia. Käyttäkää yrityksen käytössä olevaa "
        "ALV-koodia, joka löytyy esimerkiksi aiemmista asiakirjoista. Jättäkää tuoteriviltä "
        "VATCode pois, niin Books käyttää tuotteen omaa ALV-koodia."
    ),
    "reason.field.1120.VECode": "Books ei tunnista tätä toimittajakoodia.",
    "reason.field.1142.ValidUntilDate": (
        "Books ei hyväksynyt tarjouksen viimeistä voimassaolopäivää. Jos päivä on asetettu "
        "rajapinnan kautta, se näkyy muodossa 2027-01-31 eikä tarjousta voi enää muuttaa "
        "rajapinnan kautta. Tehkää muutos tai asettakaa päivämäärä suoraan Excellent Booksissa."
    ),
    "reason.field.1218.CredInv": (
        "Kentässä CredInv ilmoitettu lasku kuuluu toiselle asiakkaalle. Käyttäkää samaa "
        "CustCode-arvoa kuin laskulla."
    ),
    "reason.field.1218.OrdRow": (
        "Kentässä CredInv ilmoitettu lasku kuuluu toiselle asiakkaalle. Käyttäkää samaa "
        "CustCode-arvoa kuin laskulla."
    ),
    "reason.field.1252.CUPNr": (
        "Tässä yrityksessä myyntitilausten numeroita käytetään ennakkomaksujen numeroina. "
        "Antakaa siis olemassa olevan myyntitilauksen numero kentässä OrderNr."
    ),
    "reason.field.1256.PayDeal": "Käyttäkää Booksissa määritettyä maksuehtoa.",
    "reason.field.1290.PLReplCode": "Books ei tunnista kentässä PLReplCode ilmoitettua hinnastoa.",
    "reason.field.1501432.RegNr1": (
        "Tässä yrityksessä yrityskontaktilla on oltava rekisterinumero (RegNr1). Lisätkää "
        "yrityksen rekisterinumero. Yksityishenkilö ei tarvitse sitä."
    ),
    "reason.field.1545.Code": (
        "Booksin mukaan koodi on jo käytössä. Samalla koodilla voi olla vain yksi hinnasto "
        "voimassaoloajasta riippumatta. Käyttäkää toista koodia tai muuttakaa nykyistä hinnastoa."
    ),
    "reason.field.1574.Quant": (
        "Books ei salli negatiivista määrää tällä rivillä. Hyvityslaskussa käytetään positiivisia "
        "määriä. Valmistelkaa hyvityslasku rekisterissä IVVc. Antakaa kenttään InvType arvo 3 ja "
        "kenttään CredInv laskunumero. Voitte myös käyttää alkuperäisen laskun toimintoa ”Luo "
        "hyvityslasku”."
    ),
    "reason.field.1582.CurncyCode": (
        "Books ei tunnista tätä valuuttakoodia. Käyttäkää yrityksen käytössä olevaa valuuttaa, "
        "esimerkiksi EUR tai USD. Voitte tarkistaa valuutan aiemmista asiakirjoista."
    ),
    "reason.field.1931.SalesAcc": "Books ei tunnista tätä myyntitiliä.",
    "reason.field.1951.VATCode": (
        "Booksin mukaan ALV-koodi puuttuu tai on tuntematon. Käyttäkää yrityksen käytössä olevaa "
        "ALV-koodia. Voitte tarkistaa sen aiemmista asiakirjoista tai tuotekorteilta."
    ),
    "reason.field.1969.ActType": "Books ei tunnista tätä toimenpidetyyppiä.",
    "reason.field.2072.CredInv": (
        "Kentässä CredInv ilmoitettu lasku on hyväksyttävä Excellent Booksissa ennen kuin sen "
        "voi hyvittää."
    ),
    "reason.field.2072.OrdRow": (
        "Kentässä CredInv ilmoitettu lasku on hyväksyttävä Excellent Booksissa ennen kuin sen "
        "voi hyvittää."
    ),
    "reason.field.20852.InvoiceNr": (
        "Suoritus on päivätty ennen laskun päivämäärää. Käyttäkää päivää, jolloin rahat saapuivat "
        "tilille (TransDate). Se ei voi olla laskun päivämäärää aikaisempi."
    ),
    "reason.field.2130.SerNr": (
        "Books ei voi hyväksyä tietuetta, koska henkilön kortilta puuttuu tarvittava tili. "
        "Kululaskun tapauksessa kyseessä on kululaskutili. Lisätkää tili henkilön kortille "
        "Excellent Booksissa ja yrittäkää hyväksymistä uudelleen."
    ),
    "reason.field.2210.ArtCode": (
        "Tässä yrityksessä jokaisella rivillä, jolla on määrä tai hinta, on oltava tuotekoodi. "
        "Pelkkää tekstiä (Spec) sisältävä rivi ei tarvitse tuotetta."
    ),
    "reason.field.2242.EndTime": (
        "Päättymisaika on ennen alkamisaikaa. Antakaa kentän StartTime arvoa myöhäisempi "
        "päättymisaika tai jättäkää se pois."
    ),
    "reason.field.25601.CustCode": "Books ei tunnista tätä asiakaskoodia.",
    "reason.field.30229.eMail": (
        "Books ei hyväksynyt sähköpostiosoitetta. Antakaa yksi osoite, esimerkiksi "
        "name@example.com."
    ),
    "reason.field.43020.StartDate": (
        "Alkamispäivä on päättymispäivän jälkeen. Antakaa päivämäärät aikajärjestyksessä."
    ),
    "reason.general.1010": "Booksin mukaan tili puuttuu.",
    "reason.general.1011": "Books hylkäsi tositteen, koska debet- ja kreditsummat eivät täsmää.",
    "reason.general.1053": (
        "Booksin edellyttämä päivämäärä puuttuu. Antakaa Booksin pyytämä päivämäärä."
    ),
    "reason.general.1102": (
        "Books hylkäsi tämän hyväksyttyyn tietueeseen tehdyn muutoksen. Tarkistakaa Booksista, "
        "miten tietueen voi korjata."
    ),
    "reason.general.1125": "Books edellyttää asiakaskoodia.",
    "reason.general.1142": (
        "Books ei hyväksynyt päivämäärää. Tarkistakaa tämän asiakirjan päivämäärät."
    ),
    "reason.general.1202": (
        "Books sallii täsmäytyksen vasta, kun maksu on määrätty maksuun. Tehkää tämä ensin "
        "Excellent Booksissa."
    ),
    "reason.general.1252": "Books ei löytänyt viitattua tilausta. Tarkistakaa tilausnumero.",
    "reason.general.1256": "Books edellyttää maksuehtoa.",
    "reason.general.1289": (
        "Suoritusrivi ilman laskua on ennakkomaksu. Antakaa joko siihen liittyvän myyntitilauksen "
        "numero (OrderNr) tai ennakkomaksun numero (CUPNr) ja sen ALV-koodi (VATCode)."
    ),
    "reason.general.1547": (
        "Booksin mukaan samat tiedot on jo tallennettu. Kyseessä voi olla esimerkiksi aiemmin "
        "syötetty toimittajan laskunumero. Tarkistakaa, onko tieto jo syötetty."
    ),
    "reason.general.1557": (
        "Books edellyttää asiakirjanumeroa numerosarjasta, joka on voimassa kyseisenä päivänä. "
        "Tarkistakaa numerosarja Booksista ja valitkaa siitä numero."
    ),
    "reason.general.1985": (
        "Books käsittelee varastotapahtumat päivämääräjärjestyksessä. Aiemmat tavaran "
        "vastaanottoasiakirjat odottavat hyväksyntää (OK). Tarkistakaa ja hyväksykää ne Excellent "
        "Booksissa. Ne saattavat odottaa hintoja tai laskua, eikä hyväksyntää voi perua tämän "
        "yhteyden kautta."
    ),
    "reason.general.20852": (
        "Books ei hyväksynyt päivämäärää, koska se on viitatun asiakirjan päivämäärää aikaisempi."
    ),
    "reason.header.1120.ArtCode": "Books ei tunnista tätä tuotekoodia.",
    "reason.header.1120.CustCode": "Books ei tunnista tätä asiakaskoodia.",
    "reason.named.1010": "Books edellyttää tiliä kentässä {field}.",
    "reason.named.1053": "Books edellyttää päivämäärää kentässä {field}. Antakaa päivämäärä.",
    "reason.named.1142": "Books ei hyväksynyt kentän {field} päivämäärää. Tarkistakaa päivämäärä.",
    "record.actvc": "Toimenpide",
    "record.cuvc": "Kontakti",
    "record.expvc": "Kululasku",
    "record.invc": "Tuote",
    "record.ipvc": "Suoritus",
    "record.ivvc": "Myyntilasku",
    "record.opvc": "Lähtevä maksu",
    "record.orvc": "Myyntitilaus",
    "record.pldefvc": "Hinnasto",
    "record.plvc": "Hinta",
    "record.povc": "Ostotilaus",
    "record.puvc": "Tavaran vastaanottoasiakirja",
    "record.qtvc": "Tarjous",
    "record.shvc": "Toimitus",
    "record.trvc": "Tosite",
    "record.vivc": "Ostolasku",
    "signin.company": "Yritykset Booksissa",
    "signin.company_invalid": (
        "Antakaa kukin yrityksen koodi vain kerran ja ilman välilyöntejä, esimerkiksi 1 tai MED. "
        "Yritysten nimissä ei saa olla pilkkuja eikä puolipisteitä."
    ),
    "signin.company_name": "Yrityksen nimi (valinnainen)",
    "signin.company_name_heading": "Nimi (valinnainen)",
    "signin.company_number": "Yrityksen koodi",
    "signin.company_number_heading": "Koodi",
    "signin.writes_help": (
        "Sama asetus koskee kaikkia muutoksia. Toimittajalle lähtevä maksu tallennetaan vain "
        "luonnoksena. Tekoäly ei voi määrätä sitä maksuun eikä lähettää sitä pankkiin."
    ),
    "summary.already": "Tiedot ovat jo ajan tasalla.",
    "summary.approved": "Hyväksytty. Odottaa tallennusta.",
    "summary.awaiting_approval": "Odottaa hyväksyntää.",
    "summary.check": "Tarkistakaa asia Excellent Booksista.",
    "summary.confirmed": "Hyväksytty.",
    "summary.executing": "Muutosta tallennetaan.",
    "summary.partial": "Osa muutoksista jäi tallentamatta.",
    "summary.receipt_unapproved": (
        "Tallennettu. Hyväksykää tavaran vastaanottoasiakirja Excellent Booksissa."
    ),
    "summary.saved": "Tallennettu.",
    "summary.uncertain": (
        "Tallennusta ei voitu varmistaa. Tarkistakaa tilanne Excellent Booksista ennen kuin "
        "yritätte uudelleen."
    ),
    "summary.unconfirmed": "Tallennettu hyväksymättömänä.",
    "summary.unsaved": "Ei tallennettu.",
    "value.*.action.approve": "hyväksyminen",
    "value.*.action.batch": "useita tietueita",
    "value.*.action.create": "uusi tietue",
    "value.*.action.update": "muutos",
    "value.cuvc.role.customer": "asiakas",
    "value.cuvc.role.supplier": "toimittaja",
    "value.cuvc.type.company": "yritys",
    "value.cuvc.type.person": "yksityishenkilö",
    "value.invc.group.set by Excellent Books": "Excellent Books määrittää",
    "value.invc.item_type.stocked": "varastotuote",
    "value.invc.unit.set by Excellent Books": "Excellent Books määrittää",
}
