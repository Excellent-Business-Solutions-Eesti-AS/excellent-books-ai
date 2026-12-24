"""Person-facing text (lt). Run py -m tools.language_catalogue for the source pairs.

Fill TEXTS with "catalogue.key": "translated text" entries. Keep the English placeholders,
HTML tags and links. Preserve significant spaces, line breaks and GDPR list structure.
"""

TEXTS: dict[str, str] = {
    "balance.account": "Sąskaita",
    "balance.balance": "Likutis",
    "balance.names": "Pavadinimai",
    "balance.payment_modes": "Mokėjimo būdai",

    "books.ivvc.invtype.3": "Kreditinė sąskaita",

    "column.code": "Kodas",
    "column.name": "Pavadinimas",
    "column.other": "Kita",

    "excel.(blank)": "(tuščia)",
    "excel.Company": "Įmonė",
    "excel.Currency split": "Pagal valiutą",
    "excel.Full report footer": "Visos ataskaitos baigiamosios eilutės",
    "excel.Group by": "Grupuota pagal",
    "excel.Match": "Tikslus atitikimas",
    "excel.Note": "Pastaba",
    "excel.Notice": "Pranešimas",
    "excel.Period": "Laikotarpis",
    "excel.Range": "Intervalas",
    "excel.Register": "Registras",
    "excel.Report": "Ataskaita",
    "excel.Rows": "Eilutės",
    "excel.Sort": "Rikiuota pagal",
    "excel.Spec": "Ataskaitos filtras",
    "excel.Time": "Laikas",
    "excel.Total": "Iš viso",
    "excel.Where": "Filtras",
    "excel.base_currency": "Bazinė valiuta",
    "excel.gdpr": (
        "Jei dalijatės asmens duomenimis su dirbtiniu intelektu, Jūs atsakote už Bendrojo duomenų apsaugos "
        "reglamento (BDAR) laikymąsi."
    ),
    "excel.invoices": "Sąskaitos faktūros",
    "excel.orders": "Pardavimo užsakymai",
    "excel.other_currencies": "Kitos valiutos",
    "excel.rows": "Eilutės",
    "excel.serials": "Dokumentų numeriai",
    "excel.service orders": "Techninės priežiūros užsakymai",
    "excel.totals": "Bendros sumos",
    "excel.totals_in_base_currency": "Bendros sumos bazine valiuta",

    "field.accnumber": "Sąskaitos numeris",
    "field.action": "Veiksmas",
    "field.acttype": "Veiklos rūšis",
    "field.actvc.contact": "Kontaktinis asmuo",
    "field.actvc.cucode": "Kontakto kodas",
    "field.actvc.cuname": "Kontakto pavadinimas",
    "field.actvc.okflag": "Atlikta",
    "field.actvc.transdate": "Veiklos data",
    "field.alternativecode": "Alternatyvus kodas",
    "field.apvc.bookrval": "Neapmokėta suma bazine valiuta",
    "field.apvc.invoicenr": "Tiekėjo sąskaitos faktūros numeris",
    "field.apvc.rval": "Neapmokėta suma",
    "field.apvc.sernr": "Dokumento numeris",
    "field.arcurncycode": "Valiuta",
    "field.artcode": "Prekės kodas",
    "field.arvc.bookrval": "Neapmokėta suma bazine valiuta",
    "field.arvc.invoicenr": "Sąskaitos faktūros numeris",
    "field.arvc.rval": "Neapmokėta suma",
    "field.bankcurncy": "Banko valiuta",
    "field.bankfeeval": "Banko mokestis",
    "field.bankval": "Suma banko valiuta",
    "field.barcode": "Brūkšninis kodas",
    "field.basesum4": "Iš viso bazine valiuta",
    "field.closed": "Uždaryta",
    "field.code": "Kodas",
    "field.comment": "Komentaras",
    "field.contact_name": "Kontakto pavadinimas",
    "field.credinv": "Kredituojama sąskaita faktūra",
    "field.curncycode": "Valiuta",
    "field.curpayval": "Bendra mokėjimo suma valiuta",
    "field.custcode": "Pirkėjo kodas",
    "field.custcontact": "Pirkėjo kontaktinis asmuo",
    "field.custname": "Pirkėjo pavadinimas",
    "field.custordnr": "Pirkėjo užsakymo numeris",
    "field.cuvc.already": "Jau priskirti vaidmenys",
    "field.cuvc.code": "Kontakto kodas",
    "field.cuvc.contacts": "Kontaktai",
    "field.cuvc.countrycode": "Šalies kodas",
    "field.cuvc.custtype": "Kontakto tipas",
    "field.cuvc.cutype": "Pirkėjas",
    "field.cuvc.email": "Elektroninio pašto adresas",
    "field.cuvc.invaddr0": "Adresas",
    "field.cuvc.invaddr1": "Antroji adreso eilutė",
    "field.cuvc.invaddr2": "Miestas",
    "field.cuvc.invaddr3": "Pašto kodas",
    "field.cuvc.mobile": "Mobilusis telefonas",
    "field.cuvc.person": "Kontaktinis asmuo",
    "field.cuvc.phone": "Telefonas",
    "field.cuvc.region": "Regionas",
    "field.cuvc.role": "Kontakto vaidmuo",
    "field.cuvc.vetype": "Tiekėjas",
    "field.cuvc.wwwaddr": "Interneto svetainė",
    "field.deadlinedate": "Termino data",
    "field.deadlinetime": "Termino laikas",
    "field.doneflag": "Baigta",
    "field.duedate": "Mokėjimo terminas",
    "field.enddate": "Pabaigos data",
    "field.endtime": "Pabaigos laikas",
    "field.excveinvoicenr": "Tiekėjo sąskaitos faktūros numeris",
    "field.expvc.docnr": "Dokumento numeris",
    "field.expvc.expdate": "Kvito data",
    "field.expvc.name": "Darbuotojo vardas ir pavardė",
    "field.expvc.payval": "Bendra avanso apyskaitos suma",
    "field.expvc.person": "Darbuotojas",
    "field.expvc.ppoknr": "Susietos išmokos numeris",
    "field.expvc.sum": "Suma su PVM",
    "field.expvc.transdate": "Avanso apyskaitos data",
    "field.exvatprice": "Kaina be PVM",
    "field.field": "Laukas",
    "field.invalid": "Negalioja",
    "field.invc.also_on": "Taip pat naudojama šioms prekėms",
    "field.invc.code": "Prekės kodas",
    "field.invc.group": "Prekės grupė",
    "field.invc.items": "Prekės",
    "field.invc.name": "Prekės pavadinimas",
    "field.invc.terminated": "Uždaryta",
    "field.invc.unittext": "Vienetas",
    "field.invc.uprice1": "Pardavimo kaina",
    "field.invdate": "Sąskaitos faktūros data",
    "field.invtype": "Sąskaitos faktūros tipas",
    "field.ipvc.cupnr": "Avansinio mokėjimo numeris",
    "field.ipvc.invoicenr": "Pardavimo sąskaitos faktūros numeris",
    "field.ipvc.paydate": "Įplaukos data",
    "field.ipvc.recval": "Gauta suma",
    "field.ipvc.transdate": "Įplaukos data",
    "field.item_name": "Prekės pavadinimas",
    "field.itemtype": "Prekės tipas",
    "field.ivvc.addr0": "Pirkėjo pavadinimas dokumente",
    "field.ivvc.invcomment": "Sąskaitos faktūros komentaras",
    "field.ivvc.paydate": "Mokėjimo terminas",
    "field.ivvc.sernr": "Sąskaitos faktūros numeris",
    "field.ivvc.sum1": "Iš viso be PVM",
    "field.ivvc.sum3": "PVM",
    "field.ivvc.transdate": "Registravimo apskaitoje data",
    "field.location": "Sandėlis",
    "field.mainpersons": "Atsakingi asmenys",
    "field.name": "Pavadinimas",
    "field.objects": "Objektai",
    "field.objstr": "Objektai",
    "field.officialsernr": "Oficialus serijos numeris",
    "field.okby": "Patvirtino",
    "field.okflag": "Patvirtinta",
    "field.okmark": "Patvirtinimo žyma",
    "field.operation": "Veiksmas",
    "field.opvc.orderedflag": "Pateiktas mokėjimo nurodymas",
    "field.opvc.paydate": "Mokėjimo data",
    "field.opvc.recval": "Mokėtina suma",
    "field.opvc.transdate": "Registravimo apskaitoje data",
    "field.opvc.visernr": "Pirkimo sąskaitos faktūros numeris programoje Books",
    "field.orddate": "Užsakymo data",
    "field.ordernr": "Užsakymo numeris",
    "field.orvc.addr0": "Pirkėjo pavadinimas dokumente",
    "field.orvc.quotenr": "Pasiūlymo numeris",
    "field.orvc.sernr": "Užsakymo numeris",
    "field.ourcontact": "Mūsų atstovas",
    "field.paydeal": "Mokėjimo sąlyga",
    "field.paymode": "Mokėjimo būdas",
    "field.payval": "Bendra mokėjimo suma",
    "field.plcode": "Kainoraštis",
    "field.pldefvc.code": "Kainoraščio kodas",
    "field.plvc.custcode": "Pirkėjas, kuriam taikoma ši kaina",
    "field.ponr": "Pirkimų užsakymo numeris",
    "field.price": "Vieneto kaina",
    "field.projnr": "Projekto numeris",
    "field.puvc.already_received": "Ankstesni prekių gavimai",
    "field.puvc.closed_in_books": "Uždaryta programoje Books",
    "field.puvc.comment_in_books": "Komentaras programoje Books",
    "field.puvc.document": "Dokumento numeris",
    "field.puvc.left_after": "Po šio gavimo liks gauti",
    "field.puvc.name": "Prekės pavadinimas",
    "field.puvc.order_discount": "Užsakymo nuolaida",
    "field.puvc.order_price": "Vieneto kaina užsakyme",
    "field.puvc.order_sum": "Užsakymo eilutės suma, pagal kurią apskaičiuota vieneto kaina",
    "field.puvc.ordered": "Užsakyta",
    "field.puvc.ordrow": "Užsakymo eilutė (nuo 0)",
    "field.puvc.price_set_by": "Vieneto kainą nustato",
    "field.puvc.received": "Jau gauta",
    "field.puvc.receiving_now": "Gaunama dabar",
    "field.puvc.total": "Iš viso",
    "field.puvc.total_set_by": "Bendrą sumą nustato",
    "field.puvc.transdate": "Prekių gavimo data",
    "field.puvc.will_change_stock_by": "Atsargų padidėjimas pagal prekes",
    "field.qtdate": "Pasiūlymo data",
    "field.qtvc.addr0": "Pirkėjo pavadinimas dokumente",
    "field.qtvc.sernr": "Pasiūlymo numeris",
    "field.quant": "Kiekis",
    "field.rate": "Valiutos kursas",
    "field.record_id": "Įrašo identifikatorius",
    "field.refstr": "Nuorodos numeris",
    "field.refused": "Atmesta",
    "field.regdate": "Įrašymo data",
    "field.register": "Registras",
    "field.regnr1": "Registracijos numeris",
    "field.regnr2": "Antrasis registracijos numeris",
    "field.regtime": "Įrašymo laikas",
    "field.rows_total": "Eilučių suma (kiekis × kaina)",
    "field.salesman": "Pardavėjas",
    "field.sernr": "Dokumento numeris",
    "field.shipdate": "Pristatymo data",
    "field.shvc.addr0": "Pirkėjo pavadinimas dokumente",
    "field.shvc.ship": "Pristatytas kiekis",
    "field.spec": "Apibūdinimas",
    "field.startdate": "Pradžios data",
    "field.starttime": "Pradžios laikas",
    "field.sum": "Suma",
    "field.sum4": "Iš viso su PVM",
    "field.text": "Tekstas",
    "field.trvc.credval": "Kreditas",
    "field.trvc.curcredval": "Kreditas valiuta",
    "field.trvc.curdebval": "Debetas valiuta",
    "field.trvc.curncy": "Valiuta",
    "field.trvc.debval": "Debetas",
    "field.trvc.intyc": "Posistemė",
    "field.trvc.number": "Operacijos numeris",
    "field.trvc.transdate": "Registravimo apskaitoje data",
    "field.unitcode": "Vienetas",
    "field.uprice": "Vieneto kaina",
    "field.validuntildate": "Galioja iki",
    "field.value": "Reikšmė",
    "field.vatcode": "PVM kodas",
    "field.vatnr": "PVM registracijos numeris",
    "field.vatval": "PVM suma",
    "field.vecode": "Tiekėjo kodas",
    "field.veitemcode": "Tiekėjo prekės kodas",
    "field.vename": "Tiekėjo pavadinimas",
    "field.vivc.invoicenr": "Tiekėjo sąskaitos faktūros numeris",
    "field.vivc.transdate": "Registravimo apskaitoje data",
    "field.vrebate": "Nuolaida %",
    "field.why": "Priežastis",

    "file.amounts": (
        "Dokumentų, kuriuose kainos nurodytos su PVM, skaičius: {inclusive}. Skaičiuojant bendrą sumą, šių "
        "dokumentų PVM atimtas iš Sum1."
    ),
    "file.credit": (
        " Sąskaitų faktūrų su neigiamu likučiu skaičius: {negative}. Tai kreditinis likutis, o ne skola."
    ),
    "file.download": "Atsisiųsti",
    "file.due_all": (
        "Nė vienoje sąskaitoje faktūroje nenurodytas mokėjimo terminas (iš viso {count}).{credit} Visos "
        "sąskaitos faktūros yra faile."
    ),
    "file.due_single": (
        "Vienintelėje sąskaitoje faktūroje nenurodytas mokėjimo terminas.{credit} Ši sąskaita faktūra yra faile."
    ),
    "file.due_some_many": (
        "Sąskaitos faktūros be mokėjimo termino: {count} iš {total}.{credit} Šios sąskaitos faktūros yra faile."
    ),
    "file.due_some_one": (
        "Sąskaitos faktūros be mokėjimo termino: {count} iš {total}.{credit} Ši sąskaita faktūra yra faile."
    ),
    "file.empty": "Nė viename įraše neužpildyta: {fields}.",
    "file.lines_header_many": (
        "{fields} yra registro {register} eilučių laukai. find_records nuskaito tik registro {register} įrašų "
        "antraštes, todėl atsakyme šių stulpelių nėra. Jei norite matyti eilutes, suformuokite ataskaitą "
        "(find_report) arba atverkite vieną dokumentą naudodami show_documents."
    ),
    "file.lines_header_one": (
        "{fields} yra registro {register} eilutės laukas. find_records nuskaito tik registro {register} įrašų "
        "antraštes, todėl atsakyme šio stulpelio nėra. Jei norite matyti eilutes, suformuokite ataskaitą "
        "(find_report) arba atverkite vieną dokumentą naudodami show_documents."
    ),
    "file.lines_invoice_many": (
        "find_records nenuskaito sąskaitos faktūros eilučių laukų {fields}. Registre {register} nuskaitomi "
        "šie eilučių laukai: {available}. Pardavimus ir bendrąjį pelną pagal prekes rasite naudodami "
        "find_report."
    ),
    "file.lines_invoice_one": (
        "find_records nenuskaito sąskaitos faktūros eilutės lauko {fields}. Registre {register} nuskaitomi "
        "šie eilučių laukai: {available}. Pardavimus ir bendrąjį pelną pagal prekes rasite naudodami "
        "find_report."
    ),
    "file.lines_other_many": (
        "find_records nenuskaito eilučių laukų {fields}. Registre {register} nuskaitomi šie eilučių laukai: "
        "{available}. Jei norite matyti eilutes, suformuokite ataskaitą (find_report) arba atverkite vieną "
        "dokumentą naudodami show_documents."
    ),
    "file.lines_other_one": (
        "find_records nenuskaito eilutės lauko {fields}. Registre {register} nuskaitomi šie eilučių laukai: "
        "{available}. Jei norite matyti eilutes, suformuokite ataskaitą (find_report) arba atverkite vieną "
        "dokumentą naudodami show_documents."
    ),
    "file.missing": (
        "Čia registre {register} nėra lauko {names}, todėl atsakyme nėra šio stulpelio. Tai nereiškia, kad "
        "reikšmė tuščia."
    ),
    "file.missing_many": (
        "Čia registre {register} nėra laukų {names}, todėl atsakyme nėra šių stulpelių. Tai nereiškia, kad "
        "reikšmės tuščios."
    ),
    "file.no_date": "Į failą neįtraukti įrašai, kuriuose nenurodyta ši data: {fields}.",
    "file.period": "Excellent Books nepatvirtino, kokį laikotarpį ar intervalą taikė.",
    "file.rows": "Jei dokumente kainos nurodytos su PVM, rodomose eilutėse Sum1 apima PVM.",
    "file.secret": "Slaptažodžiai, raktai ir mokėjimo kortelių duomenys neįtraukti.",
    "file.title": "Atsisiųsti failą",
    "file.unavailable": "Failas nepasiekiamas.",
    "file.vat_many": (
        "Sumos nurodytos su PVM tiems užsakymams, kuriuose InclVAT yra 1 (iš viso {inclusive}). Kitos sumos "
        "nurodytos be PVM."
    ),
    "file.vat_none": "Sumos nurodytos be PVM.",
    "file.vat_one": (
        "Sumos nurodytos su PVM tam užsakymui, kuriame InclVAT yra 1 (iš viso {inclusive}). Kitos sumos "
        "nurodytos be PVM."
    ),

    "group.count": "Skaičius",
    "group.currency": "Valiuta",
    "group.key": "Grupė",
    "group.name": "Pavadinimas",
    "group.records": "Įrašai",


    "hosted.approval_many": "Patvirtinimas dar galioja {minutes} min.",
    "hosted.approval_one": "Patvirtinimas dar galioja 1 minutę",
    "hosted.gdpr": (
        "## Jūsų duomenys ir Jūsų sprendimas\n\nAtsakymuose gali būti asmens duomenų iš Jūsų Excellent "
        "Books. Pavyzdžiui, vardų ir pavardžių, asmens kodų, elektroninio pašto adresų, telefono "
        "numerių ir žinučių. Asmens duomenų gali būti ir didžiosios knygos darbo užmokesčio "
        "operacijose. Per šią jungtį personalo ir darbo užmokesčio apskaitos registrai ir ataskaitos "
        "nepasiekiami.\n\nJungtis siunčia atsakymus Jūsų dirbtinio intelekto paslaugos teikėjui. Šis "
        "teikėjas gali saugoti duomenis už Europos Sąjungos ribų.\n\nŠių duomenų valdytoja yra Jūsų "
        "įmonė. Jūsų įmonė sprendžia, ar pagal Bendrąjį duomenų apsaugos reglamentą (BDAR) ir Jūsų "
        "sutartį su dirbtinio intelekto paslaugos teikėju šis teikėjas gali gauti šiuos duomenis. "
        "Excellent negali priimti šio sprendimo už Jus.\n\n## Prisijungimas ir atsijungimas\n\n- "
        "Prisijungiate per MyStandard. Excellent niekada nemato Jūsų Books slaptažodžio.\n- Kad Jūsų "
        "seansas liktų aktyvus, Excellent saugo užšifruotą Jūsų prisijungimo prieigos raktą.\n- Jei "
        "norite atsijungti, parašykite savo dirbtinio intelekto asistentui: „Atjunk mane nuo "
        "Excellent Books.“\n- Jei tik pašalinsite jungtį iš dirbtinio intelekto programėlės, Jūsų "
        "seansas liks aktyvus.\n- Jei jungties nenaudosite 30 dienų, ji Jus atjungs.\n\n## Kaip "
        "perduodami duomenys\n\n- Užklausos ir atsakymai perduodami per Excellent serverius Estijoje "
        "(ES).\n- Jei prašote pagalbos naudojantis produktu, Jūsų dirbtinio intelekto asistentas "
        "suformuluoja klausimą ir siunčia jį į Excellent pagalbos serverį. Klausime gali būti duomenų "
        "iš Jūsų Books. Serveris klausimo neišsaugo.\n- Jei taip pat pridėsite Excellent Knowledge "
        "jungtį, Jūsų dirbtinio intelekto asistentas galės siųsti paieškos tekstą bendrovei "
        "Excellent. Šiame tekste gali būti duomenų iš Jūsų Books. Serveris atmintyje saugo 1 000 "
        "paskutinių paieškų kartu su laiku ir tinklo adresu. Paleidus serverį iš naujo, šie duomenys "
        "ištrinami.\n\n## Pakeitimai programoje Excellent Books\n\n- Jungtis nieko neišsaugo, kol "
        "nepatvirtinate pakeitimo.\n- Prieš patvirtindami matote pakeitimo peržiūrą. Ją mato ir Jūsų "
        "dirbtinio intelekto asistentas.\n- Jei pakeitimas turi įtakos didžiajai knygai, atsargoms ar "
        "mokėjimui, tai nurodoma peržiūroje.\n- Pakeitimus tvirtinate patvirtinimo puslapyje. Jei "
        "įjungsite tvirtinimą pokalbyje, daugumą pakeitimų galėsite patvirtinti pokalbyje atsakydami "
        "„taip“. Jungtis negali patikrinti, ar „taip“ atsakėte būtent Jūs.\n- Patvirtinimo laukiantis "
        "pakeitimas saugomas tik serverio atmintyje. Paleidus serverį iš naujo, jis ištrinamas.\n- "
        "Books išsaugo pakeitimą Jūsų vartotojo vardu.\n\n## Ką registruoja Excellent\n\n- Apie kiekvieną "
        "užklausą: laiką, įrankį, rezultatą, trukmę, versiją, dirbtinio intelekto programėlės tipą, "
        "Jūsų Books serverį ir įmonės kodą, jungties žymą, ataskaitą, registrą arba pagalbos puslapį, "
        "duomenų nuskaitymų iš Books skaičių ir trukmę bei įrašų skaičių.\n- Apie kiekvieną "
        "patvirtintą pakeitimą: laiką, jungties žymą, registrą, veiksmą, patvirtinimo "
        "identifikatorių, laukimo laiką, prisijungimo būdą, rezultatą, trukmę, įrašų ir eilučių "
        "skaičių, ar buvo atsargų judėjimas, ir dokumento numerį.\n- Apie kiekvieną prisijungimą: "
        "laiką, jungties žymą, Jūsų pasirinkimus, dirbtinio intelekto programėlės pavadinimą ir "
        "grįžimo adresą.\n- Apie kiekvieną žiniatinklio užklausą: laiką, tinklo adresą, puslapį ir "
        "paprastai naršyklės arba programėlės pavadinimą.\n- Išskyrus dokumento numerį, užklausų ir "
        "pakeitimų įrašuose nėra laukų reikšmių, peržiūrų ar klausimų. Excellent ištrina šiuos įrašus "
        "maždaug po 90 dienų arba anksčiau.\n- Kad galėtų apskaičiuoti paslaugos kainą, Excellent "
        "ilgiau saugo kiekvienos įmonės dienos suminius rodiklius."
    ),
    "hosted.gone": (
        "Šis pakeitimas nebelaukia patvirtinimo. Galėjo baigtis jo galiojimo laikas, jis galėjo būti atmestas "
        "arba dingti iš naujo paleidus paslaugą. Jei paspaudėte „Patvirtinti“, prieš prašydami asistento dar "
        "kartą parengti pakeitimą patikrinkite, ar jis jau išsaugotas programoje Excellent Books."
    ),
    "hosted.hosted_approval_expired": "Patvirtinimas nebegalioja. Nieko neišsaugota. Parenkite naują peržiūrą.",
    "hosted.hosted_approval_until": "Patvirtinimas galioja iki",
    "hosted.hosted_approved": "Patvirtinta. Jei norite tęsti, grįžkite į pokalbį.",
    "hosted.hosted_audit_notice": (
        "Excellent apie 90 dienų saugo atliktų pakeitimų audito įrašus, įskaitant dokumento numerį. "
        "Peržiūra lieka atmintyje."
    ),
    "hosted.hosted_audit_unavailable": (
        "Pakeitimų audito žurnalas nepasiekiamas. Prieš tvirtindami paprašykite asistento dar kartą parengti "
        "šį pakeitimą."
    ),
    "hosted.hosted_client": "Dirbtinio intelekto programėlė (pačios programėlės nurodytas pavadinimas)",
    "hosted.hosted_client_unknown": "Programėlės pavadinimas nenurodytas",
    "hosted.hosted_draining": (
        "Paslauga paleidžiama iš naujo. Jei jau patvirtinote šį pakeitimą, pirmiausia patikrinkite jį "
        "programoje Excellent Books. Kai paslauga vėl veiks, prisijunkite iš naujo ir paprašykite asistento "
        "dar kartą parengti pakeitimą."
    ),
    "hosted.hosted_empty": "Nė viena peržiūra nelaukia Jūsų patvirtinimo.",
    "hosted.hosted_inbox": "Jūsų peržiūros laukiantys pakeitimai",
    "hosted.hosted_open_where_connected": (
        "Atverkite šią nuorodą naršyklėje, kurioje prijungėte Excellent Books. Ten ji veiks, kol paslauga bus "
        "paleista iš naujo. Jei paslauga paleista iš naujo arba norite tvirtinti kitoje naršyklėje, savo "
        "dirbtinio intelekto paslaugoje atjunkite jungtį ir vėl ją prijunkite. Jei jau paspaudėte "
        "„Patvirtinti“, pirmiausia patikrinkite duomenis programoje Excellent Books. Pakeitimas jau gali būti "
        "išsaugotas. Vėl prisijungę paprašykite asistento dar kartą parengti pakeitimą. Jei įjungėte "
        "tvirtinimą pokalbyje, jis veiks ir iš naujo paleidus paslaugą."
    ),
    "hosted.hosted_open_where_connected_title": "Atverkite nuorodą ten, kur prisijungėte",
    "hosted.hosted_preview_until": "Peržiūra galioja iki",
    "hosted.hosted_signin_time": "Prisijungimo laikas",
    "hosted.preview_many": "Peržiūra dar galioja {minutes} min.",
    "hosted.preview_one": "Peržiūra dar galioja 1 minutę",
    "hosted.signed_in_many": "Prieš {minutes} min.",
    "hosted.signed_in_now": "Ką tik",
    "hosted.signed_in_one": "Prieš 1 minutę",
    "hosted.signin_changes": "Pakeitimai",
    "hosted.signin_done_signout": (
        "Jei norite atsijungti, pasakykite savo dirbtinio intelekto asistentui: „Atjunk mane nuo Excellent "
        "Books.“"
    ),
    "hosted.signin_personal_data": "Asmens duomenys",
    "hosted.signout_help": (
        "Pasakykite savo dirbtinio intelekto asistentui: „Atjunk mane nuo Excellent Books.“ Būsite iškart "
        "atjungti. Jei tik pašalinsite jungtį iš dirbtinio intelekto programėlės, Jūsų seansas liks aktyvus. "
        "Prieigą galite atšaukti ir per MyStandard. Tai įsigalios per valandą."
    ),
    "hosted.signout_title": "Kaip atsijungti",

    "invoice.1": "Sąskaita faktūra",
    "invoice.2": "Grynųjų pinigų sąskaita faktūra",
    "invoice.3": "Kreditinė sąskaita",

    "message.activity_done": (
        "Veikla bus pažymėta kaip atlikta (OK). Tada Books atmes visus jos pakeitimus ir per šią jungtį "
        "veiklos nebebus galima atverti iš naujo. Ją pataisyti galės tik vartotojas programoje Excellent Books."
    ),
    "message.apply_note": "Kol kas nieko neišsaugota.",
    "message.attach_access": (
        "Šis Excellent Books serveris neleidžia jungčiai pridėti failų. Paprašykite administratoriaus "
        "leisti šiam vartotojui naudoti WebExcellentAPI."
    ),
    "message.attach_duplicate": (
        "Dviejų failų pavadinimai ir dydžiai kilobaitais sutampa. Pervadinkite vieną iš jų."
    ),
    "message.attach_uncertain": (
        "Patikrinkite įrašą programoje Excellent Books. Jei failo nėra, bandykite dar kartą po {time}."
    ),
    "message.attach_unsupported": (
        "Per šią jungtį Books negali saugoti failų prie tokio tipo įrašų. Pridėkite failą programoje "
        "Excellent Books."
    ),
    "message.bank_fee_invoice": (
        "Banko mokestis už sąskaitą faktūrą {invoice} yra {fee}. Excellent Books gautą sumą priskiria "
        "sąskaitos faktūros apmokėjimui arba avansiniam mokėjimui. Mokestį registruoja atskirai, iš banko "
        "sąskaitos į banko paslaugų sąnaudų sąskaitą. Jei bankas įskaitė mokėjimą išskaičiavęs mokestį, gauta "
        "suma yra visa pirkėjo sumokėta suma."
    ),
    "message.bank_fee_line": (
        "Banko mokestis šioje eilutėje yra {fee}. Excellent Books gautą sumą priskiria sąskaitos faktūros "
        "apmokėjimui arba avansiniam mokėjimui. Mokestį registruoja atskirai, iš banko sąskaitos į banko "
        "paslaugų sąnaudų sąskaitą. Jei bankas įskaitė mokėjimą išskaičiavęs mokestį, gauta suma yra visa "
        "pirkėjo sumokėta suma."
    ),
    "message.contact_default": (
        "Naujam kontaktui Excellent Books pažymi langelį „Pirkėjas“. Jei tai tiekėjas, nurodykite tai pokalbyje."
    ),
    "message.contact_duplicate_number": (
        "Kontaktų {other} ir {code} lauko „{number_kind}“ reikšmė sutampa. Tai gali būti ta pati įmonė. "
        "Patikrinkite prieš tvirtindami, nes Excellent Books vis tiek išsaugos kontaktą."
    ),
    "message.contact_exists": "Kontaktas su šiuo kodu jau yra.",
    "message.contacts_all_roles_present": "Nėra ko planuoti ar išsaugoti. Visi prašyti vaidmenys jau pažymėti.",
    "message.contacts_nothing_to_plan": (
        "Nėra ko planuoti ar išsaugoti. Peržiūrėkite atmestus pakeitimus ir jau priskirtus vaidmenis."
    ),
    "message.conversion": (
        "Rodomas pirkėjas, eilutės ir bendra suma paimti iš pradinio dokumento. Excellent Books parenka "
        "eilutes ir kiekius ir sukuria nepatvirtintą dokumentą. Jungtis dar kartą nuskaito naują dokumentą, "
        "kad jį patikrintų."
    ),
    "message.conversion_credit": (
        "Excellent Books sukuria nepatvirtintą kreditinę sąskaitą visai sąskaitos faktūros sumai šios "
        "dienos data. Vėliau patvirtinus kreditinę sąskaitą, pirkėjo likutis sumažės."
    ),
    "message.conversion_found": (
        "Po peržiūros prie pradinio dokumento pridėta: {numbers}. Tai gali būti ir kito vartotojo dokumentas."
    ),
    "message.conversion_links": (
        "Esami siuntimai: {deliveries}. Esamos sąskaitos faktūros: {invoices}. Prieš tvirtindami naują "
        "dokumentą patikrinkite jame nurodytus kiekius."
    ),
    "message.conversion_nothing": (
        "Books nesukūrė dokumento. Paprastai tai reiškia, kad visas užsakymas jau pristatytas arba už jį jau "
        "išrašyta sąskaita faktūra."
    ),
    "message.credit_currency_mismatch": (
        "Peržiūroje nepavyko palyginti kreditinės sąskaitos su sąskaita faktūra {invoice}. Valiutos skiriasi."
    ),
    "message.credit_earlier": "Sąskaitai faktūrai {invoice} jau išrašytos kreditinės sąskaitos: {history}.",
    "message.credit_history": (
        "Neapmokėta sąskaitos faktūros {invoice} suma yra {open}. Ankstesnės kreditinės sąskaitos: {history}."
    ),
    "message.credit_history_empty": (
        "Neapmokėta sąskaitos faktūros {invoice} suma yra {open}. Ankstesnių kreditinių sąskaitų nėra."
    ),
    "message.credit_history_limited": (
        "Neapmokėta sąskaitos faktūros {invoice} suma yra {open}. Tarp ankstesnių kreditinių sąskaitų yra "
        "{history}. Peržiūroje nepavyko palyginti kreditinės sąskaitos su sąskaita faktūra {invoice}. Įrašų "
        "su nuoroda į šią sąskaitą faktūrą yra bent {limit}."
    ),
    "message.credit_history_limited_empty": (
        "Neapmokėta sąskaitos faktūros {invoice} suma yra {open}. Peržiūroje nepavyko palyginti kreditinės "
        "sąskaitos su sąskaita faktūra {invoice}. Įrašų su nuoroda į šią sąskaitą faktūrą yra bent {limit}."
    ),
    "message.credit_missing_invoice": (
        "Peržiūroje nepavyko palyginti kreditinės sąskaitos, nes nenurodyta kredituojama sąskaita faktūra."
    ),
    "message.credit_nothing": "Books nesukūrė kreditinės sąskaitos.",
    "message.credit_price": (
        "Prekės {item} kaina kreditinėje sąskaitoje yra {price}. Ji viršija didžiausią šios prekės kainą "
        "{highest} sąskaitoje faktūroje {invoice}."
    ),
    "message.credit_quantity": (
        "Prekės {item} kiekis kreditinėje sąskaitoje yra {quantity}. Šis kiekis viršija sąskaitoje faktūroje "
        "{invoice} likusį kiekį {remaining}."
    ),
    "message.credit_total": (
        "Kreditinės sąskaitos suma {total} prieš taikant PVM ir nuolaidas viršija neapmokėtą sąskaitos "
        "faktūros {invoice} sumą {open}."
    ),
    "message.credit_unavailable": (
        "Peržiūroje nepavyko palyginti kreditinės sąskaitos su sąskaita faktūra {invoice}."
    ),
    "message.document_approval": (
        "Dokumentas bus patvirtintas (OK). Padariniai bus tokie patys kaip patvirtinus programoje Excellent "
        "Books. Sąskaita faktūra bus užregistruota didžiojoje knygoje, siuntimas sumažins atsargų likutį, o "
        "užsakymas pakeis užsakytus kiekius. Per šią jungtį patvirtinimo atšaukti negalima. Pataisyti gali "
        "tik vartotojas programoje Excellent Books."
    ),
    "message.expense_account_missing": (
        "Eilutėje {line} nenurodyta sąnaudų sąskaita. Įveskite ją šioje eilutėje. Be jos Excellent Books gali "
        "atsisakyti išsaugoti įrašą."
    ),
    "message.expense_approval": (
        "Avanso apyskaita bus patvirtinta (OK). Excellent Books ją užregistruos didžiojoje knygoje. Sąnaudos "
        "bus priskirtos atitinkamoms sąnaudų sąskaitoms, o suma liks kaip skola darbuotojui. Per šią jungtį "
        "patvirtinimo atšaukti negalima. Pataisyti gali tik vartotojas programoje Excellent Books."
    ),
    "message.expense_vat_missing": (
        "Eilutėje {line} nėra PVM kodo. Excellent Books jį parinks automatiškai, todėl tarifas gali skirtis "
        "nuo nurodyto kvite. Naudokite kvite nurodytą PVM kodą."
    ),
    "message.hosted_apply_note": "Kol kas nieko neišsaugota.",
    "message.hosted_items_note": "Kol kas nieko neišsaugota. Sąnaudų sąskaitą lemia prekės grupė.",
    "message.invoice_approval": (
        "Sąskaita faktūra bus patvirtinta (OK). Excellent Books ją užregistruos didžiojoje knygoje. "
        "Per šią jungtį patvirtinimo atšaukti negalima. Patvirtinta sąskaita faktūra atšaukiama "
        "kreditine sąskaita, kurią galite parengti čia."
    ),
    "message.invoice_missing_price": (
        "Kainą, PVM ir bendrą sumą Excellent Books nustato išsaugodama sąskaitą faktūrą. Čia jų nematote. Jei "
        "norite juos pirmiausia patikrinti, sukurkite sąskaitą faktūrą jos nepatvirtindami."
    ),
    "message.item_control": (
        "Šiuose laukuose yra nepalaikomų ženklų: {fields}. Reikšmę įrašykite vienoje eilutėje naudodami "
        "įprastus tarpus."
    ),
    "message.item_duplicate_code": (
        "Kitos prekės lauko „{field}“ reikšmė jau yra tokia pati. Prekių gavimo eilutė su šia reikšme "
        "atitiktų abi prekes ir būtų atmesta."
    ),
    "message.item_exists": "Prekė su šiuo kodu jau yra.",
    "message.item_missing": "Prekei būtinas ir kodas, ir pavadinimas.",
    "message.item_repeated": "Šis kodas sąraše kartojasi. Į planą jis įtrauktas tik kartą.",
    "message.item_too_long": "{fields}. Ši prekė nebus sukurta.",
    "message.items_note": "Kol kas nieko neišsaugota. Sąnaudų sąskaitą lemia prekės grupė.",
    "message.journal_saved": "Apskaitos operacija patenka į didžiąją knygą iškart ją išsaugojus.",
    "message.own_register": (
        "{register} yra Jūsų įmonės nuosavas registras. Jis privalo turėti duomenų įvedimo langą programoje "
        "Excellent Books. Jei tokio lango nėra, išsaugant įrašą Excellent Books visiems vartotojams pasileis "
        "iš naujo."
    ),
    "message.payment_already_paid": (
        "Programoje Excellent Books sąskaitai faktūrai {invoice} neliko mokėtinos sumos. Ji jau apmokėta arba "
        "nepatvirtinta. Šią įplauką galima priskirti ir apmokėtai sąskaitai faktūrai. Tuomet pirkėjo "
        "kreditinis likutis bus {excess}. Patikrinkite, ar įplauka neįvesta du kartus."
    ),
    "message.payment_approval": (
        "Įplauka bus patvirtinta. Neapmokėta pirkėjo sąskaitos faktūros suma iškart sumažės sumokėta suma. "
        "Avansinis mokėjimas liks kaip pirkėjo kreditinis likutis. Per šią jungtį patvirtinimo atšaukti "
        "negalima. Pataisyti gali tik vartotojas programoje Excellent Books."
    ),
    "message.payment_draft": (
        "Bus išsaugotas mokėjimo juodraštis. Bankui nieko nebus siunčiama. Pateikite mokėjimo nurodymą "
        "programoje Excellent Books."
    ),
    "message.payment_end": (
        "Per šią jungtį šio veiksmo atšaukti negalima. Pataisyti gali tik vartotojas programoje Excellent Books."
    ),
    "message.payment_overpaid": (
        "Pagal sąskaitą faktūrą {invoice} dar reikia sumokėti {open}. Ši įplauka yra {payment}, taigi {excess} "
        "didesnė už likutį. Books priima įplauką, o pirkėjo kreditinis likutis tampa {excess}."
    ),
    "message.price_list_edit": (
        "Tai prekės kaina kainoraštyje {list}. Jei pirkėjui nustatyta individuali šios prekės kaina, ji lieka "
        "galioti."
    ),
    "message.price_list_mismatch": (
        "Pirkėjui {customer} priskirtas kainoraštis {own_list}, o ne {proposed_list}. Excellent Books "
        "individualią kainą taiko tik pirkėjui priskirtame kainoraštyje. Ši kaina įsigalios tik tada, kai "
        "pirkėjui {customer} priskirsite kainoraštį {proposed_list}."
    ),
    "message.price_list_missing": (
        "Pirkėjui {customer} nepriskirtas joks kainoraštis, taigi ir ne {proposed_list}. Excellent "
        "Books individualią kainą taiko tik pirkėjui priskirtame kainoraštyje. Ši kaina įsigalios tik "
        "tada, kai pirkėjui {customer} priskirsite kainoraštį {proposed_list}."
    ),
    "message.quotation_date_blank": "Palikti tuščią",
    "message.quotation_date_no_retry": (
        "{date}. Jei Books atmes šią datą, pasiūlymas bus išsaugotas be jos. Per jungtį įvestą datą Books "
        "išsaugo kaip tekstą formatu 2027-01-31 ir daugiau nepriima šio pasiūlymo pakeitimų per jungtį. "
        "Keiskite pasiūlymą programoje Excellent Books."
    ),
    "message.quotation_date_omitted": (
        "Datos laukas paliktas tuščias. Įveskite datą programoje Excellent Books. Jei ją įvestumėte čia, "
        "vėliau per jungtį šio pasiūlymo keisti negalėtumėte."
    ),
    "message.quotation_date_retry": (
        "{date}. Jei Books atmes šią datą, jungtis dar kartą bandys ją išsaugoti kitu formatu. Jei ir tai "
        "nepavyks, datos laukas liks tuščias. Per jungtį įvestą datą Books išsaugo kaip tekstą formatu "
        "2027-01-31 ir daugiau nepriima šio pasiūlymo pakeitimų per jungtį. Keiskite pasiūlymą programoje "
        "Excellent Books."
    ),
    "message.receipt_closed": (
        "Programoje Books uždarytos prekės: {codes}. Šių prekių kortelėse pažymėta „Uždaryta“, tačiau šis "
        "prekių gavimas padidins ir jų likutį sandėlyje. Prieš tvirtindami patikrinkite, ar to norite."
    ),
    "message.receipt_confirm": (
        "Kol kas nieko neišsaugota. Prekių gavimo dokumentas bus sukurtas jau patvirtintas, todėl atsargų "
        "likutis padidės iškart."
    ),
    "message.receipt_lookup_failed": (
        "Jungčiai nepavyko patikrinti, ar programoje Excellent Books jau yra prekių gavimo dokumentas su šio "
        "tiekėjo sąskaitos faktūros numeriu {invoice}. Patikrinkite programoje Books, ar ši siunta dar negauta."
    ),
    "message.receipt_seen": (
        "Programoje Excellent Books jau yra prekių gavimo dokumentas su šio tiekėjo sąskaitos faktūros "
        "numeriu {invoice}: {receipts}. Prieš tvirtindami patikrinkite, ar tai ne ta pati siunta. Patvirtinus "
        "prekės bus dar kartą užpajamuotos sandėlyje."
    ),
    "message.row_without_price": (
        "Eilutėje nenurodyta kaina. Išsaugant dokumentą Excellent Books ją įrašys iš kainoraščio arba prekės "
        "kortelės."
    ),
    "message.unknown_item_code": (
        "Programoje Excellent Books nėra prekės, kurios kodas {code}. Prieš tvirtindami patikrinkite kodą."
    ),
    "message.unknown_item_codes": (
        "Programoje Excellent Books nėra prekių su šiais kodais: {codes}. Prieš tvirtindami patikrinkite kodus."
    ),

    "note.balances": "Likučiai bazine valiuta pagal {date} duomenis. Įtrauktos tik patvirtintos operacijos.",
    "note.base": "Visos sumos nurodytos bazine valiuta.",
    "note.confirmed": "Skaičiuojant įtraukti tik patvirtinti įrašai.",
    "note.confirmed_invoices": (
        "Į bendras sumas įtrauktos patvirtintos sąskaitos faktūros, grynųjų pinigų sąskaitos faktūros ir "
        "kreditinės sąskaitos."
    ),
    "note.credit": "Kreditinių sąskaitų sumos atimtos.",
    "note.currency.many": (
        "{noun}: iš viso {total}, iš jų kita valiuta – {other}. Bendros sumos nurodytos bazine valiuta."
    ),
    "note.currency.one": (
        "{noun}: iš viso {total}, iš jų kita valiuta – {other}. Bendros sumos nurodytos bazine valiuta."
    ),
    "note.defaults": "Nepritaikyti numatytieji filtrai",
    "note.details": (
        "Į failą neįtrauktų eilučių su išsamiais kontaktų ir veiklos duomenimis skaičius: {details}."
    ),
    "note.invalidated.many": "Neįtrauktų anuliuotų įrašų skaičius: {n}.",
    "note.invalidated.one": "Neįtrauktas {n} anuliuotas įrašas.",
    "note.invoices": (
        "Į bendras sumas įtrauktos sąskaitos faktūros, grynųjų pinigų sąskaitos faktūros ir kreditinės "
        "sąskaitos."
    ),
    "note.join": (
        "Atrinkti tik registro {register} įrašai, kuriuose {field} = {value} (iš viso {count}). Atitiko "
        "eilučių: {kept} iš {total}."
    ),
    "note.join_limit": (
        " Pasiekta paieškos įrašų skaičiaus riba ({limit}), todėl filtras gali būti neišsamus. Prieš "
        "pasikliaudami bendra suma susiaurinkite paiešką."
    ),
    "note.language": "Jei ši kalba neįdiegta Books serveryje, antraštės gali būti anglų kalba.",
    "note.language_unavailable": (
        "Prašyta kalba nepritaikyta. Jai reikia Books 8.5.56.1381 arba naujesnės versijos."
    ),
    "note.ledger": (
        "Mokėjimai ir kreditinės sąskaitos rodomi atskirose eilutėse. Jei po sąskaita faktūra pateikti "
        "mokėjimai, likutis rodomas po kiekvienos operacijos. Nesumuokite likučių paskutiniame sumų stulpelyje."
    ),
    "note.log": (
        "Šiame žurnale pateikiami viso Books serverio ir visų jame esančių įmonių duomenys. Jame matomi kitų "
        "vartotojų prisijungimai, IP adresai ir dalis naudojimo statistikos. Books leidžia jį skaityti "
        "kiekvienam vartotojui, turinčiam teisę suformuoti šią ataskaitą."
    ),
    "note.none": "Pritaikius skaičiavimo taisyklę neatmestas nė vienas įrašas.",
    "note.of another kind.many": "Neįtrauktų kito tipo įrašų skaičius: {n}.",
    "note.of another kind.one": "Neįtrauktas {n} kito tipo įrašas.",
    "note.payments": "Skaičiuojant įtraukti tik patvirtinti mokėjimai.",
    "note.subtotal_warning": (
        "Šioje ataskaitoje pateikiamos tarpinių sumų eilutės įtrauktos ir į šią sumą. Žiūrėkite ataskaitos "
        "bendros sumos eilutę arba atrinkite tik eilutes su sąskaitos numeriu."
    ),
    "note.subtotals": "Tarpinės sumos ir galutinė suma apima visą išspausdintą ataskaitą.",
    "note.title_only": (
        "Panašu, kad čia pateikta tik ataskaitos antraštės dalis be duomenų. Neužpildytoje ataskaitoje būna "
        "nedaug stulpelių ir vos kelios eilutės."
    ),
    "note.unconfirmed.many": "Neįtrauktų nepatvirtintų įrašų skaičius: {n}.",
    "note.unconfirmed.one": "Neįtrauktas {n} nepatvirtintas įrašas.",
    "note.unknown": "Nepavyko gauti šių sąskaitų likučių: {names}. Jie neįtraukti į bendrą sumą.",

    "outcome.access": (
        "Excellent Books atmetė pakeitimą, nes Jūsų vartotojui trūksta prieigos teisių. Tokiu atveju Books "
        "paprastai nieko neišsaugo, bet jungtis negalėjo to patvirtinti. Prieš bandydami dar kartą "
        "patikrinkite duomenis programoje Excellent Books."
    ),
    "outcome.changed": (
        "Išsaugojus įrašą Books arba kitas vartotojas pakeitė šiuos laukus: {fields}. Patikrinkite juos "
        "programoje Books."
    ),
    "outcome.quotation": (
        "Excellent Books atmetė pakeitimą dėl klaidos 1142. Ji susijusi su QTVc lauke ValidUntilDate "
        "jau esančia data. Books ją nuskaito formatu, kuris keičiasi kasdien. Tokiu atveju Books "
        "paprastai nieko neišsaugo, bet jungtis negalėjo to patvirtinti. Prieš bandydami dar kartą "
        "patikrinkite duomenis programoje Excellent Books. Šį pakeitimą reikia atlikti pačioje "
        "programoje Excellent Books."
    ),

    "page.ack": "Suprantu patvirtinimo pasekmes ir tai, kad čia patvirtinimo atšaukti negalima",
    "page.ack_payment": "Suprantu, kad mokėjimas pasikeis ir čia pakeitimo atšaukti negalėsiu",
    "page.ack_required": "Prieš tvirtindami pažymėkite, kad suprantate įspėjimą.",
    "page.ack_required_payment": "Prieš tvirtindami pažymėkite, kad suprantate įspėjimą dėl mokėjimo.",
    "page.already_used": "Ši peržiūra jau patvirtinta. Vykdymo eigą galite stebėti pokalbyje.",
    "page.approval_unavailable": (
        "Ši patvirtinimo nuoroda jau panaudota arba nebegalioja. Grįžkite į pokalbį. Jei jau paspaudėte "
        "„Patvirtinti“, prieš prašydami naujos peržiūros patikrinkite duomenis programoje Excellent Books."
    ),
    "page.approve": "Patvirtinti",
    "page.approved": "Patvirtinta. Pakeitimas išsaugomas...",
    "page.attachments_busy": "Excellent Books šiuo metu užimta. Bandykite vėliau.",
    "page.attachments_duplicate": (
        "Dviejų failų pavadinimai ir dydžiai kilobaitais sutampa. Pervadinkite vieną iš jų."
    ),
    "page.attachments_ended": "Jūsų Excellent Books seansas baigėsi. Prisijunkite iš naujo.",
    "page.attachments_limit": (
        "Prie vieno plano galite pridėti ne daugiau kaip 10 failų, kurių bendras dydis neviršija 50 MB."
    ),
    "page.attachments_missing": "Patvirtinimo puslapyje kiekvienam priedui pasirinkite failą.",
    "page.books_user": "Books vartotojas",
    "page.chat_code": "Patvirtinimo kodas",
    "page.chat_new_record": "naujas įrašas",
    "page.chat_record": "Įrašas",
    "page.chat_warning": "Čia negalėsite atšaukti šio pakeitimo patvirtinimo.",
    "page.chat_warning_payment": "Patvirtinus mokėjimas pasikeis. Čia pakeitimo atšaukti negalėsite.",
    "page.col_after": "Po",
    "page.col_before": "Prieš",
    "page.col_field": "Laukas",
    "page.col_value": "Reikšmė",
    "page.company": "Įmonė",
    "page.connection_changed": (
        "Ši peržiūra priklauso kitai Books jungčiai nei dabar išsaugota. Nieko neišsaugota. Paprašykite "
        "dirbtinio intelekto asistento dar kartą parengti peržiūrą."
    ),
    "page.connection_changed_result": (
        "Šis pakeitimas priklauso kitai Books jungčiai nei dabar išsaugota. Rezultatą rasite pokalbyje."
    ),
    "page.consent_needed": (
        "Šios Books jungties nuostatose sutikimas dalytis duomenimis išjungtas, todėl išsami informacija "
        "nerodoma. Įjunkite sutikimą jungties nuostatose ir iš naujo įkelkite šį puslapį."
    ),
    "page.decline": "Atmesti",
    "page.decline_all": "Atmesti viską",
    "page.declined": "Atmesta. Peržiūroje parodytas pakeitimas nebus atliktas.",
    "page.details": "Kita informacija",
    "page.document_now": "Dabartinis dokumentas (atverkite, kad matytumėte visus laukus ir eilutes)",
    "page.done": "Atlikta. Rezultatas pateiktas toliau.",
    "page.error": "Nepavyko priimti užklausos.",
    "page.executing": "Atliekamas peržiūroje parodytas pakeitimas. Rezultatą rasite pokalbyje.",
    "page.expired": "Peržiūra nebegalioja. Prieš tvirtindami parenkite naują peržiūrą.",
    "page.fields": "Laukai ir dokumento peržiūra",
    "page.ledger": "Įspėjimas dėl patvirtinimo",
    "page.ledger_payment": "Įspėjimas dėl mokėjimo",
    "page.line": "Eilutė",
    "page.line_now": "Visa dabartinė eilutė",
    "page.lines": "Eilutės",
    "page.new_line": "nauja eilutė",
    "page.note": "Pastaba",
    "page.operation": "Veiksmas",
    "page.other_browser": (
        "Šis puslapis atsidaro tik naršyklėje, kurioje jį atvėrėte pirmą kartą. Naudokite tą naršyklę arba "
        "pokalbyje paprašykite dirbtinio intelekto asistento dar kartą parengti pakeitimą."
    ),
    "page.queued": "Peržiūros eilėje",
    "page.race_gap": (
        "Jei kas nors programoje Books keičia tą patį dokumentą būtent tuo metu, kai jis išsaugomas, to "
        "išvengti neįmanoma. Apie tai Jums pranešime išsaugoję dokumentą."
    ),
    "page.record_type": "Įrašo tipas",
    "page.result": "Rezultatas",
    "page.server": "Serveris",
    "page.settings_unreadable": (
        "Šiuo metu nepavyko nuskaityti jungties nuostatų, todėl išsami informacija nerodoma ir nauji veiksmai "
        "nepradedami. Netrukus iš naujo įkelkite šį puslapį."
    ),
    "page.signin_address": "Excellent Books serverio adresas",
    "page.signin_address_hint": (
        "Pavyzdžiui, https://jusuimone.excellent.ee:1234 – jei abejojate, kreipkitės į savo Books "
        "administratorių."
    ),
    "page.signin_address_refused": (
        "Šio adreso nėra Excellent Books serverių sąraše. Patikrinkite adresą ir prievadą arba kreipkitės į "
        "savo Excellent konsultantą."
    ),
    "page.signin_busy": "Prisijungimo paslauga šiuo metu užimta. Bandykite vėliau.",
    "page.signin_chat_help": (
        "Jei įjungsite tvirtinimą pokalbyje, pakeitimas bus išsaugotas, kai pokalbyje atsakysite „taip“. Jei "
        "dėl pakeitimo atsiras įrašas didžiojoje knygoje, vyks atsargų judėjimas ar pasikeis mokėjimas, tai "
        "matysite prieš atsakydami. Jūsų dirbtinio intelekto asistentas perduoda atsakymą „taip“, o jungtis "
        "negali patikrinti, ar atsakėte būtent Jūs."
    ),
    "page.signin_chat_tick": "Leidžiu tvirtinti pakeitimus pokalbyje",
    "page.signin_client": "Prisijungti prašo {client}.",
    "page.signin_client_unnamed": "dirbtinio intelekto programėlė",
    "page.signin_company_add": "+ Pridėti įmonę",
    "page.signin_company_from_address": (
        "Įklijuotame adrese nurodyta kita įmonė nei formoje. Dabar žemiau matote įmonės kodą iš adreso. "
        "Patikrinkite jį ir prisijunkite dar kartą."
    ),
    "page.signin_company_hint": (
        "Įveskite kodą iš Books įmonių sąrašo stulpelio „Kodas“, pavyzdžiui, 1 arba MED. Visoms įmonėms "
        "naudojamas tas pats prisijungimas per MyStandard."
    ),
    "page.signin_company_invalid": (
        "Kiekvienos įmonės kodą įveskite tik kartą ir be tarpų, pavyzdžiui, 1 arba MED."
    ),
    "page.signin_company_named": (
        "Naudojantis šiuo prisijungimu nepavyko atverti įmonės {company}. Pašalinkite ją iš sąrašo arba "
        "paprašykite savo Books administratoriaus suteikti prieigą."
    ),
    "page.signin_company_remove": "Pašalinti įmonę",
    "page.signin_done_back": "Grąžiname Jus į Jūsų dirbtinio intelekto paslaugą.",
    "page.signin_done_companies": "Prijungtos įmonės: {companies}.",
    "page.signin_done_continue": "Tęsti",
    "page.signin_done_title": "Jūs prisijungėte",
    "page.signin_gdpr_required": "Pažymėkite sutikimo dalytis asmens duomenimis langelį.",
    "page.signin_gdpr_scroll": "Kad perskaitytumėte visą tekstą, slinkite langelio turinį.",
    "page.signin_gdpr_tick": "Sutinku dalytis asmens duomenimis su savo naudojama dirbtinio intelekto paslauga",
    "page.signin_in_progress": "Prisijungimas jau vyksta.",
    "page.signin_intro": (
        "Prijunkite savo dirbtinio intelekto paslaugą prie Excellent Books. Prisijunkite per MyStandard. "
        "Šiame puslapyje niekada neprašoma Books slaptažodžio."
    ),
    "page.signin_invalid": "Pradėkite prisijungimą iš naujo savo dirbtinio intelekto paslaugoje.",
    "page.signin_limited": "Per daug bandymų prisijungti. Bandykite vėliau.",
    "page.signin_link_expired": (
        "Ši prisijungimo nuoroda jau panaudota arba nebegalioja. Grįžkite į dirbtinio intelekto programėlę ir "
        "vėl prijunkite Excellent Books."
    ),
    "page.signin_mystandard_cancelled": "Prisijungimas per MyStandard nebaigtas. Bandykite dar kartą.",
    "page.signin_mystandard_refused": (
        "Excellent Books neleido prisijungti per MyStandard. Jūsų Books vartotojo prisijungimo elektroninio "
        "pašto adresas turi sutapti su MyStandard paskyros adresu. Kreipkitės į savo Books administratorių."
    ),
    "page.signin_mystandard_unavailable": "MyStandard neatsakė. Po minutės bandykite dar kartą.",
    "page.signin_rest_api_refused": (
        "Jūsų Books vartotojui neleidžiama naudoti REST API. Paprašykite Books administratoriaus įjungti Jūsų "
        "vartotojui veiksmą „Rest API“ ir prisijunkite dar kartą."
    ),
    "page.signin_stay": (
        "Jūsų seansas liks aktyvus, kol atsijungsite. Jei norite atsijungti, pasakykite savo dirbtinio "
        "intelekto asistentui: „Atjunk mane nuo Excellent Books.“"
    ),
    "page.signin_submit": "Prisijungti per MyStandard",
    "page.signin_title": "Prisijungimas prie Excellent Books",
    "page.signin_unavailable": "Šiuo metu prisijungti negalima. Bandykite vėliau.",
    "page.signin_unreachable": "Nepavyksta prisijungti prie Excellent Books serverio.",
    "page.signin_writes_tick": (
        "Leidžiu dirbtinio intelekto asistentui parengti pakeitimus. Kiekvienas pakeitimas laukia mano "
        "patvirtinimo"
    ),
    "page.target": "Pakeitimo objektas",
    "page.title": "Prieš išsaugodami peržiūrėkite pakeitimą",
    "page.unfinished_checked": "Patikrinau duomenis programoje Excellent Books",
    "page.unfinished_description_contacts_many": "kontaktų įrašų paketas, išsaugojimų skaičius: {count}",
    "page.unfinished_description_contacts_one": "kontaktų įrašų paketas, {count} išsaugojimas",
    "page.unfinished_description_goods_receipt_many": "prekių gavimas, eilučių skaičius: {count}",
    "page.unfinished_description_goods_receipt_one": "prekių gavimas, {count} eilutė",
    "page.unfinished_description_items_many": "prekių įrašų paketas, išsaugojimų skaičius: {count}",
    "page.unfinished_description_items_one": "prekių įrašų paketas, {count} išsaugojimas",
    "page.unfinished_description_record_change_many": "įrašo pakeitimas, išsaugojimų skaičius: {count}",
    "page.unfinished_description_record_change_one": "įrašo pakeitimas, {count} išsaugojimas",
    "page.unfinished_description_unknown": "nežinomas pakeitimas",
    "page.unfinished_register_unknown": "nežinomas",
    "page.unfinished_required": (
        "Prieš tvirtindami patikrinkite duomenis programoje Excellent Books ir pažymėkite langelį."
    ),
    "page.unfinished_time_unknown": "nežinomas",
    "page.unfinished_unavailable": (
        "Nepavyko pašalinti įspėjimo. Jei ankstesnis pakeitimas dar išsaugomas, palaukite, kol išsaugojimas "
        "bus baigtas."
    ),
    "page.unfinished_write": (
        "Ankstesnis išsaugojimas galėjo likti nebaigtas ({description}, registras: {register}, laikas: "
        "{time}). Prieš tvirtindami patikrinkite tai programoje Excellent Books."
    ),
    "page.warning": "Įspėjimas",

    "preview.already_attached": "Jau pridėta",
    "preview.approved": "patvirtinta",
    "preview.attachments": "Priedai",
    "preview.blank": "(tuščia)",
    "preview.choose": "Pasirinkite failą patvirtinimo puslapyje",
    "preview.draft": "juodraštis",
    "preview.item_length": (
        "{key} ({field}): ženklų skaičius yra {length}, o prekės lauke {field} programoje Excellent Books "
        "leidžiama iki {limit}"
    ),
    "preview.line": "Eilutė ",
    "preview.more": " ir dar {more}",
    "preview.no": "Ne",
    "preview.not_attempted": "Neišsiųsta",
    "preview.registration": "registracijos numeris",
    "preview.saved": "Išsaugota",
    "preview.total": "iš viso",
    "preview.unverified": "Nepatikrinta",
    "preview.vat": "PVM registracijos numeris",
    "preview.yes": "Taip",

    "reason.field.1007.AccNumber": "Books neatpažįsta šioje eilutėje nurodytos sąskaitos.",
    "reason.field.1010.AccNumber": "Eilutėje nenurodyta sąskaita.",
    "reason.field.1028.MainPersons": "Books neatpažįsta šio asmens kortelės kodo.",
    "reason.field.1028.Person": (
        "Books neatpažįsta šio asmens kortelės kodo. Nurodykite programoje Books įrašytą asmens kortelės kodą, "
        "pavyzdžiui, iš ankstesnės avanso apyskaitos."
    ),
    "reason.field.1043.Objects": "Books neatpažįsta šioje eilutėje nurodyto objekto.",
    "reason.field.1053.PayDate": "Books reikia mokėjimo datos. Įveskite mokėjimo datą.",
    "reason.field.1058.EndDate": (
        "Books reikalauja, kad pabaigos data (EndDate) sutaptų su pradžios data (TransDate) arba būtų "
        "vėlesnė. Šis pranešimas rodomas, kai pabaigos data ankstesnė už pradžios datą."
    ),
    "reason.field.1058.PLReplCode": (
        "Kainoraštis su nurodytomis datomis tuo laikotarpiu pakeičia kitą kainoraštį. Lauke PLReplCode "
        "įveskite keičiamo kainoraščio kodą."
    ),
    "reason.field.1058.VATCode": (
        "Šioje eilutėje Books reikia PVM kodo (VATCode). Avansiniam mokėjimui nurodykite pardavimo, už kurį "
        "gautas šis avansinis mokėjimas, PVM kodą."
    ),
    "reason.field.1075.Number": (
        "Books neregistruoja įrašų už finansinių metų ribų. Data nepatenka į jokius šios įmonės finansinius "
        "metus (Didžioji knyga, Finansiniai metai). Pasirinkite datą iš esamų finansinių metų arba pirmiausia "
        "pridėkite metus programoje Excellent Books."
    ),
    "reason.field.1075.SerNr": (
        "Books neregistruoja įrašų už finansinių metų ribų. Data nepatenka į jokius šios įmonės finansinius "
        "metus (Didžioji knyga, Finansiniai metai). Pasirinkite datą iš esamų finansinių metų arba pirmiausia "
        "pridėkite metus programoje Excellent Books."
    ),
    "reason.field.1102.OKFlag": (
        "Books neleido atšaukti patvirtinimo. Patikrinkite programoje Books, kaip pataisyti įrašą."
    ),
    "reason.field.1119.CredInv": (
        "Books nerado kredituojamos sąskaitos faktūros. Lauke CredInv įveskite jos numerį."
    ),
    "reason.field.1119.OrdRow": (
        "Books nerado kredituojamos sąskaitos faktūros. Lauke CredInv įveskite jos numerį."
    ),
    "reason.field.1120.ArtCode": "Books neatpažįsta šioje eilutėje nurodyto prekės kodo.",
    "reason.field.1120.CountryCode": (
        "Books neatpažįsta šio šalies kodo. Naudokite kodą iš Books šalių sąrašo, pavyzdžiui, EE, LV arba FI."
    ),
    "reason.field.1120.CustCode": (
        "Books nerado šios įplaukos eilutės pirkėjo. Jei tai avansinis mokėjimas, patikrinkite pirkėjo kodą."
    ),
    "reason.field.1120.Group": "Books neatpažįsta šio grupės kodo.",
    "reason.field.1120.PLCode": "Books neatpažįsta šio kainoraščio kodo.",
    "reason.field.1120.VATCode": (
        "Books neatpažįsta šioje eilutėje nurodyto PVM kodo. Naudokite šios įmonės PVM kodą iš ankstesnių "
        "dokumentų. Prekės eilutėje nenurodykite VATCode, tada Books naudos pačios prekės PVM kodą."
    ),
    "reason.field.1120.VECode": "Books neatpažįsta šio tiekėjo kodo.",
    "reason.field.1142.ValidUntilDate": (
        "Books nepriėmė pasiūlymo galiojimo pabaigos datos. Jei ši data nustatyta per API (rodoma, "
        "pavyzdžiui, 2027-01-31), pasiūlymo per API keisti nebegalima. Atlikite pakeitimą arba nustatykite "
        "datą pačioje programoje Excellent Books."
    ),
    "reason.field.1218.CredInv": (
        "Lauke CredInv nurodyta sąskaita faktūra priklauso kitam pirkėjui. Naudokite tą pačią CustCode "
        "reikšmę kaip sąskaitoje faktūroje."
    ),
    "reason.field.1218.OrdRow": (
        "Lauke CredInv nurodyta sąskaita faktūra priklauso kitam pirkėjui. Naudokite tą pačią CustCode "
        "reikšmę kaip sąskaitoje faktūroje."
    ),
    "reason.field.1252.CUPNr": (
        "Ši įmonė kaip avansinių mokėjimų numerius naudoja pardavimo užsakymų numerius. Vietoj avansinio "
        "mokėjimo numerio lauke OrderNr nurodykite esamo pardavimo užsakymo numerį."
    ),
    "reason.field.1256.PayDeal": "Nurodykite programoje Books nustatytą mokėjimo sąlygą.",
    "reason.field.1290.PLReplCode": "Books neatpažįsta lauke PLReplCode nurodyto kainoraščio.",
    "reason.field.1501432.RegNr1": (
        "Šioje įmonėje kontaktui, kurio tipas „Įmonė“, būtinas registracijos numeris (RegNr1). Įveskite "
        "įmonės registracijos numerį. Fiziniam asmeniui jo nereikia."
    ),
    "reason.field.1545.Code": (
        "Books praneša, kad šis kodas jau naudojamas. Vienas kodas priklauso tik vienam kainoraščiui, "
        "neatsižvelgiant į jo galiojimo datas. Naudokite kitą kodą arba pakeiskite esamą."
    ),
    "reason.field.1574.Quant": (
        "Books šioje eilutėje nepriima neigiamo kiekio. Kreditinėje sąskaitoje nurodykite teigiamus kiekius. "
        "Parenkite ją registre IVVc, lauke InvType nurodykite 3, o lauke CredInv – sąskaitos faktūros numerį. "
        "Taip pat pradinėje sąskaitoje faktūroje galite pasirinkti komandą „Sukurti kreditinę sąskaitą“."
    ),
    "reason.field.1582.CurncyCode": (
        "Books neatpažįsta šio valiutos kodo. Naudokite šios įmonės valiutą iš ankstesnių dokumentų, "
        "pavyzdžiui, EUR arba USD."
    ),
    "reason.field.1931.SalesAcc": "Books neatpažįsta šios pardavimo pajamų sąskaitos.",
    "reason.field.1951.VATCode": (
        "Books praneša, kad PVM kodas nenurodytas arba neatpažintas. Naudokite šios įmonės PVM kodą iš "
        "ankstesnių dokumentų arba prekių kortelių."
    ),
    "reason.field.1969.ActType": "Books neatpažįsta šios veiklos rūšies.",
    "reason.field.2072.CredInv": (
        "Prieš kredituojant lauke CredInv nurodytą sąskaitą faktūrą būtina patvirtinti programoje Excellent "
        "Books."
    ),
    "reason.field.2072.OrdRow": (
        "Prieš kredituojant lauke CredInv nurodytą sąskaitą faktūrą būtina patvirtinti programoje Excellent "
        "Books."
    ),
    "reason.field.20852.InvoiceNr": (
        "Įplaukos data ankstesnė už sąskaitos faktūros datą. Nurodykite pinigų gavimo datą (TransDate). Ji "
        "negali būti ankstesnė už sąskaitos faktūros datą."
    ),
    "reason.field.2130.SerNr": (
        "Books negali patvirtinti įrašo, nes asmens kortelėje nėra reikiamos sąskaitos. Avanso apyskaitai "
        "reikia atsiskaitymų su atskaitingais asmenimis sąskaitos. Nurodykite ją asmens kortelėje programoje "
        "Excellent Books ir tvirtinkite dar kartą."
    ),
    "reason.field.2210.ArtCode": (
        "Šioje įmonėje kiekvienoje eilutėje su kiekiu arba kaina būtinas prekės kodas. Jei eilutėje yra tik "
        "tekstas (Spec), prekės nurodyti nereikia."
    ),
    "reason.field.2242.EndTime": (
        "Pabaigos laikas ankstesnis už pradžios laiką. Nurodykite vėlesnį pabaigos laiką nei StartTime arba "
        "jo nenurodykite."
    ),
    "reason.field.25601.CustCode": "Books neatpažįsta šio pirkėjo kodo.",
    "reason.field.30229.eMail": (
        "Books nepriėmė elektroninio pašto adreso. Nurodykite vieną adresą, pavyzdžiui, name@example.com."
    ),
    "reason.field.43020.StartDate": "Pradžios data vėlesnė už pabaigos datą. Nurodykite datas eilės tvarka.",
    "reason.general.1010": "Books praneša, kad nenurodyta sąskaita.",
    "reason.general.1011": "Books atmetė operaciją, nes debeto ir kredito sumos nesutampa.",
    "reason.general.1053": "Trūksta privalomos datos. Įveskite datą, kurios prašo Books.",
    "reason.general.1102": (
        "Books atmetė šį patvirtinto įrašo pakeitimą. Patikrinkite programoje Books, kaip pataisyti įrašą."
    ),
    "reason.general.1125": "Books reikia pirkėjo kodo.",
    "reason.general.1142": "Books nepriėmė datos. Patikrinkite šio dokumento datas.",
    "reason.general.1202": (
        "Kad galėtumėte suderinti mokėjimą, Books reikalauja pateikti mokėjimo nurodymą. Pirmiausia "
        "padarykite tai programoje Excellent Books."
    ),
    "reason.general.1252": "Books nerado nurodyto užsakymo. Patikrinkite užsakymo numerį.",
    "reason.general.1256": "Books reikia mokėjimo sąlygos.",
    "reason.general.1289": (
        "Įplaukos eilutė be sąskaitos faktūros yra avansinis mokėjimas. Nurodykite atitinkamo pardavimo "
        "užsakymo numerį (OrderNr) arba avansinio mokėjimo numerį (CUPNr) kartu su PVM kodu (VATCode)."
    ),
    "reason.general.1547": (
        "Books praneša apie pasikartojantį įrašą, pavyzdžiui, anksčiau įvestą tiekėjo sąskaitos faktūros "
        "numerį. Patikrinkite, ar šie duomenys jau įvesti."
    ),
    "reason.general.1557": (
        "Books reikia dokumento numerio iš serijos, galiojančios nurodytą dieną. Patikrinkite seriją "
        "programoje Books ir pasirinkite numerį iš jos."
    ),
    "reason.general.1985": (
        "Books apskaito atsargų judėjimą pagal datų eilę. Ankstesni prekių gavimo dokumentai laukia "
        "patvirtinimo (OK). Patikrinkite ir patvirtinkite juos programoje Excellent Books. Gali būti, kad dar "
        "laukiama kainų arba sąskaitos faktūros. Per šią jungtį patvirtinimo (OK) atšaukti negalima."
    ),
    "reason.general.20852": (
        "Books nepriėmė datos, nes ji ankstesnė už dokumento, į kurį pateikta nuoroda, datą."
    ),
    "reason.header.1120.ArtCode": "Books neatpažįsta šio prekės kodo.",
    "reason.header.1120.CustCode": "Books neatpažįsta šio pirkėjo kodo.",
    "reason.named.1010": "Books reikia sąskaitos lauke {field}.",
    "reason.named.1053": "Books reikia datos lauke {field}. Įveskite ją.",
    "reason.named.1142": "Books nepriėmė lauke {field} nurodytos datos. Patikrinkite ją.",

    "record.actvc": "Veikla",
    "record.cuvc": "Kontaktas",
    "record.expvc": "Avanso apyskaita",
    "record.invc": "Prekė",
    "record.ipvc": "Įplauka",
    "record.ivvc": "Pardavimo sąskaita faktūra",
    "record.opvc": "Išeinantis mokėjimas",
    "record.orvc": "Pardavimo užsakymas",
    "record.pldefvc": "Kainoraštis",
    "record.plvc": "Kaina",
    "record.povc": "Pirkimų užsakymas",
    "record.puvc": "Prekių gavimas",
    "record.qtvc": "Pasiūlymas",
    "record.shvc": "Siuntimas",
    "record.trvc": "Operacija",
    "record.vivc": "Pirkimo sąskaita faktūra",

    "signin.company": "Įmonės programoje Books",
    "signin.company_invalid": (
        "Kiekvienos įmonės kodą įveskite tik kartą ir be tarpų, pavyzdžiui, 1 arba MED. Įmonių pavadinimuose "
        "negali būti kablelių ar kabliataškių."
    ),
    "signin.company_name": "Įmonės pavadinimas (nebūtina)",
    "signin.company_name_heading": "Pavadinimas (nebūtina)",
    "signin.company_number": "Įmonės kodas",
    "signin.company_number_heading": "Kodas",
    "signin.writes_help": (
        "Vienas jungiklis taikomas visų rūšių pakeitimams. Mokėjimas tiekėjui išsaugomas tik kaip juodraštis. "
        "Dirbtinio intelekto asistentas negali pateikti mokėjimo nurodymo ar išsiųsti mokėjimo bankui."
    ),

    "summary.already": "Duomenys jau aktualūs.",
    "summary.approved": "Patvirtinta. Laukiama išsaugojimo.",
    "summary.awaiting_approval": "Laukiama patvirtinimo.",
    "summary.check": "Patikrinkite programoje Excellent Books.",
    "summary.confirmed": "Patvirtinta.",
    "summary.executing": "Pakeitimas išsaugomas.",
    "summary.partial": "Dalis pakeitimų neišsaugota.",
    "summary.receipt_unapproved": "Išsaugota. Patvirtinkite prekių gavimą programoje Excellent Books.",
    "summary.saved": "Išsaugota.",
    "summary.uncertain": (
        "Nepavyko patvirtinti, ar pakeitimas išsaugotas. Prieš bandydami dar kartą patikrinkite programoje "
        "Excellent Books."
    ),
    "summary.unconfirmed": "Išsaugota, bet nepatvirtinta.",
    "summary.unsaved": "Neišsaugota.",

    "value.*.action.approve": "tvirtinimas",
    "value.*.action.batch": "keli įrašai",
    "value.*.action.create": "naujas įrašas",
    "value.*.action.update": "pakeitimas",
    "value.cuvc.role.customer": "pirkėjas",
    "value.cuvc.role.supplier": "tiekėjas",
    "value.cuvc.type.company": "įmonė",
    "value.cuvc.type.person": "fizinis asmuo",
    "value.invc.group.set by Excellent Books": "nustato Excellent Books",
    "value.invc.item_type.stocked": "sandėlyje apskaitoma prekė",
    "value.invc.unit.set by Excellent Books": "nustato Excellent Books",
}
