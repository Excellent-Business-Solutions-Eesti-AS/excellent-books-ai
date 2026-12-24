"""Person-facing Finnish text. Run py -m tools.language_catalogue for the source pairs."""

TEXTS: dict[str, str] = {
    "balance.account": "Tili",
    "balance.balance": "Saldo",
    "balance.names": "Nimet",
    "balance.payment_modes": "Maksutavat",
    "books.ivvc.invtype.3": "Hyvityslasku",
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
    "message.conversion_credit": (
        "Excellent Books luo koko laskusta hyväksymättömän hyvityslaskun, jonka päiväys on tämä "
        "päivä. Kun hyväksytte hyvityslaskun myöhemmin, asiakkaan saldo pienenee."
    ),
    "message.conversion_found": (
        "Esikatselun jälkeen alkuperäiseen asiakirjaan liitetyt uudet asiakirjat: {numbers}. Joukossa "
        "voi olla myös toisen käyttäjän asiakirja."
    ),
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
    "message.receipt_closed": (
        "Booksissa suljetut tuotteet: {codes}. Nämä tuotteet on merkitty suljetuiksi "
        "tuotekorteilla. Tavaran vastaanottoasiakirja kasvattaisi silti myös niiden varastosaldoa. "
        "Tarkistakaa ennen hyväksymistä, että näin on tarkoitus tehdä."
    ),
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
