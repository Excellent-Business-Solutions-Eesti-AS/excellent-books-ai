"""Person-facing text (lv). Run py -m tools.language_catalogue for the source pairs.

Fill TEXTS with "catalogue.key": "translated text" entries. Keep the English placeholders,
HTML tags and links. Preserve significant spaces, line breaks and GDPR list structure.
"""

TEXTS: dict[str, str] = {
    "balance.account": "Konts",
    "balance.balance": "Saldo",
    "balance.names": "Nosaukumi",
    "balance.payment_modes": "Maksājumu veidi",

    "books.ivvc.invtype.3": "Kredītrēķins",

    "column.code": "Kods",
    "column.name": "Nosaukums",
    "column.other": "Cits",

    "excel.(blank)": "(tukšs)",
    "excel.Company": "Uzņēmums",
    "excel.Currency split": "Pēc valūtas",
    "excel.Full report footer": "Pilnas atskaites beigu rindas",
    "excel.Group by": "Grupēts pēc",
    "excel.Match": "Precīza atbilstība",
    "excel.Note": "Piezīme",
    "excel.Notice": "Paziņojums",
    "excel.Period": "Periods",
    "excel.Range": "Diapazons",
    "excel.Register": "Reģistrs",
    "excel.Report": "Atskaite",
    "excel.Rows": "Rindas",
    "excel.Sort": "Kārtots pēc",
    "excel.Spec": "Atskaites filtrs",
    "excel.Time": "Laiks",
    "excel.Total": "Kopā",
    "excel.Where": "Filtrs",
    "excel.base_currency": "Bāzes valūta",
    "excel.gdpr": (
        "Ja kopīgojat personas datus ar mākslīgo intelektu, Jūs atbildat par Vispārīgās datu aizsardzības "
        "regulas (VDAR) ievērošanu."
    ),
    "excel.invoices": "Rēķini",
    "excel.orders": "Pārdošanas pasūtījumi",
    "excel.other_currencies": "Citas valūtas",
    "excel.rows": "Rindas",
    "excel.serials": "Dokumentu numuri",
    "excel.service orders": "Servisa pasūtījumi",
    "excel.totals": "Kopsummas",
    "excel.totals_in_base_currency": "Kopsummas bāzes valūtā",

    "field.accnumber": "Konta numurs",
    "field.action": "Darbība",
    "field.acttype": "Aktivitātes veids",
    "field.actvc.contact": "Kontaktpersona",
    "field.actvc.cucode": "Kontakta kods",
    "field.actvc.cuname": "Kontakta nosaukums",
    "field.actvc.okflag": "Izpildīts",
    "field.actvc.transdate": "Aktivitātes datums",
    "field.alternativecode": "Alternatīvais kods",
    "field.apvc.bookrval": "Nesamaksātā summa bāzes valūtā",
    "field.apvc.invoicenr": "Piegādātāja rēķina numurs",
    "field.apvc.rval": "Nesamaksātā summa",
    "field.apvc.sernr": "Dokumenta numurs",
    "field.arcurncycode": "Valūta",
    "field.artcode": "Artikula kods",
    "field.arvc.bookrval": "Nesamaksātā summa bāzes valūtā",
    "field.arvc.invoicenr": "Rēķina numurs",
    "field.arvc.rval": "Nesamaksātā summa",
    "field.bankcurncy": "Bankas valūta",
    "field.bankfeeval": "Bankas komisija",
    "field.bankval": "Summa bankas valūtā",
    "field.barcode": "Svītru kods",
    "field.basesum4": "Kopā bāzes valūtā",
    "field.closed": "Slēgts",
    "field.code": "Kods",
    "field.comment": "Komentārs",
    "field.contact_name": "Kontakta nosaukums",
    "field.credinv": "Kreditējamais rēķins",
    "field.curncycode": "Valūta",
    "field.curpayval": "Maksājuma kopsumma valūtā",
    "field.custcode": "Klienta kods",
    "field.custcontact": "Klienta kontaktpersona",
    "field.custname": "Klienta nosaukums",
    "field.custordnr": "Klienta pasūtījuma numurs",
    "field.cuvc.already": "Jau piešķirtās lomas",
    "field.cuvc.code": "Kontakta kods",
    "field.cuvc.contacts": "Kontakti",
    "field.cuvc.countrycode": "Valsts kods",
    "field.cuvc.custtype": "Kontakta veids",
    "field.cuvc.cutype": "Klients",
    "field.cuvc.email": "E-pasta adrese",
    "field.cuvc.invaddr0": "Adrese",
    "field.cuvc.invaddr1": "Adreses otrā rinda",
    "field.cuvc.invaddr2": "Pilsēta",
    "field.cuvc.invaddr3": "Pasta indekss",
    "field.cuvc.mobile": "Mobilais tālrunis",
    "field.cuvc.person": "Kontaktpersona",
    "field.cuvc.phone": "Tālrunis",
    "field.cuvc.region": "Reģions",
    "field.cuvc.role": "Kontakta loma",
    "field.cuvc.vetype": "Piegādātājs",
    "field.cuvc.wwwaddr": "Tīmekļvietne",
    "field.deadlinedate": "Termiņa datums",
    "field.deadlinetime": "Termiņa laiks",
    "field.doneflag": "Pabeigts",
    "field.duedate": "Apmaksas termiņš",
    "field.enddate": "Beigu datums",
    "field.endtime": "Beigu laiks",
    "field.excveinvoicenr": "Piegādātāja rēķina numurs",
    "field.expvc.docnr": "Dokumenta numurs",
    "field.expvc.expdate": "Čeka datums",
    "field.expvc.name": "Darbinieka vārds un uzvārds",
    "field.expvc.payval": "Avansa norēķina kopsumma",
    "field.expvc.person": "Darbinieks",
    "field.expvc.ppoknr": "Saistītā izmaksājuma numurs",
    "field.expvc.sum": "Summa ar PVN",
    "field.expvc.transdate": "Avansa norēķina datums",
    "field.exvatprice": "Cena bez PVN",
    "field.field": "Lauks",
    "field.invalid": "Nederīgs",
    "field.invc.also_on": "Izmanto arī šādi artikuli",
    "field.invc.code": "Artikula kods",
    "field.invc.group": "Artikulu grupa",
    "field.invc.items": "Artikuli",
    "field.invc.name": "Artikula nosaukums",
    "field.invc.terminated": "Slēgts",
    "field.invc.unittext": "Mērvienība",
    "field.invc.uprice1": "Pārdošanas cena",
    "field.invdate": "Rēķina datums",
    "field.invtype": "Rēķina veids",
    "field.ipvc.cupnr": "Priekšapmaksas numurs",
    "field.ipvc.invoicenr": "Pārdošanas rēķina numurs",
    "field.ipvc.paydate": "Maksājuma saņemšanas datums",
    "field.ipvc.recval": "Saņemtā summa",
    "field.ipvc.transdate": "Maksājuma saņemšanas datums",
    "field.item_name": "Artikula nosaukums",
    "field.itemtype": "Artikula veids",
    "field.ivvc.addr0": "Klienta nosaukums dokumentā",
    "field.ivvc.invcomment": "Rēķina komentārs",
    "field.ivvc.paydate": "Apmaksas termiņš",
    "field.ivvc.sernr": "Rēķina numurs",
    "field.ivvc.sum1": "Kopā bez PVN",
    "field.ivvc.sum3": "PVN",
    "field.ivvc.transdate": "Grāmatojuma datums",
    "field.location": "Noliktava",
    "field.mainpersons": "Atbildīgās personas",
    "field.name": "Nosaukums",
    "field.objects": "Objekti",
    "field.objstr": "Objekti",
    "field.officialsernr": "Oficiālais sērijas numurs",
    "field.okby": "Apstiprināja",
    "field.okflag": "Apstiprināts",
    "field.okmark": "Apstiprinājuma atzīme",
    "field.operation": "Darbība",
    "field.opvc.orderedflag": "Dots maksājuma uzdevums",
    "field.opvc.paydate": "Maksājuma datums",
    "field.opvc.recval": "Maksājamā summa",
    "field.opvc.transdate": "Grāmatojuma datums",
    "field.opvc.visernr": "Ienākošā rēķina numurs programmā Books",
    "field.orddate": "Pasūtījuma datums",
    "field.ordernr": "Pasūtījuma numurs",
    "field.orvc.addr0": "Klienta nosaukums dokumentā",
    "field.orvc.quotenr": "Piedāvājuma numurs",
    "field.orvc.sernr": "Pasūtījuma numurs",
    "field.ourcontact": "Mūsu pārstāvis",
    "field.paydeal": "Samaksas termiņš",
    "field.paymode": "Maksājuma veids",
    "field.payval": "Maksājuma kopsumma",
    "field.plcode": "Cenu lapa",
    "field.pldefvc.code": "Cenu lapas kods",
    "field.plvc.custcode": "Klients, kuram piemēro šo cenu",
    "field.ponr": "Pirkuma pasūtījuma numurs",
    "field.price": "Vienības cena",
    "field.projnr": "Projekta numurs",
    "field.puvc.already_received": "Iepriekšējie saņemto preču dokumenti",
    "field.puvc.closed_in_books": "Slēgts programmā Books",
    "field.puvc.comment_in_books": "Komentārs programmā Books",
    "field.puvc.document": "Dokumenta numurs",
    "field.puvc.left_after": "Pēc šīs saņemšanas vēl jāsaņem",
    "field.puvc.name": "Artikula nosaukums",
    "field.puvc.order_discount": "Pasūtījuma atlaide",
    "field.puvc.order_price": "Vienības cena pasūtījumā",
    "field.puvc.order_sum": "Pasūtījuma rindas summa vienības cenas aprēķinam",
    "field.puvc.ordered": "Pasūtīts",
    "field.puvc.ordrow": "Pasūtījuma rinda (no 0)",
    "field.puvc.price_set_by": "Vienības cenu nosaka",
    "field.puvc.received": "Jau saņemts",
    "field.puvc.receiving_now": "Tagad saņemamais daudzums",
    "field.puvc.total": "Kopā",
    "field.puvc.total_set_by": "Kopsummu nosaka",
    "field.puvc.transdate": "Saņemto preču dokumenta datums",
    "field.puvc.will_change_stock_by": "Krājumu pieaugums pa artikuliem",
    "field.qtdate": "Piedāvājuma datums",
    "field.qtvc.addr0": "Klienta nosaukums dokumentā",
    "field.qtvc.sernr": "Piedāvājuma numurs",
    "field.quant": "Daudzums",
    "field.rate": "Valūtas kurss",
    "field.record_id": "Ieraksta identifikators",
    "field.refstr": "Atsauces numurs",
    "field.refused": "Noraidīts",
    "field.regdate": "Reģistrācijas datums",
    "field.register": "Reģistrs",
    "field.regnr1": "Reģistrācijas numurs",
    "field.regnr2": "Otrais reģistrācijas numurs",
    "field.regtime": "Reģistrācijas laiks",
    "field.rows_total": "Rindu kopsumma (daudzums × cena)",
    "field.salesman": "Pārdevējs",
    "field.sernr": "Dokumenta numurs",
    "field.shipdate": "Piegādes datums",
    "field.shvc.addr0": "Klienta nosaukums dokumentā",
    "field.shvc.ship": "Piegādātais daudzums",
    "field.spec": "Apraksts",
    "field.startdate": "Sākuma datums",
    "field.starttime": "Sākuma laiks",
    "field.sum": "Summa",
    "field.sum4": "Kopā ar PVN",
    "field.text": "Teksts",
    "field.trvc.credval": "Kredīts",
    "field.trvc.curcredval": "Kredīts valūtā",
    "field.trvc.curdebval": "Debets valūtā",
    "field.trvc.curncy": "Valūta",
    "field.trvc.debval": "Debets",
    "field.trvc.intyc": "Apakšsistēma",
    "field.trvc.number": "Grāmatojuma numurs",
    "field.trvc.transdate": "Grāmatojuma datums",
    "field.unitcode": "Mērvienība",
    "field.uprice": "Vienības cena",
    "field.validuntildate": "Derīgs līdz",
    "field.value": "Vērtība",
    "field.vatcode": "PVN kods",
    "field.vatnr": "PVN reģistrācijas numurs",
    "field.vatval": "PVN summa",
    "field.vecode": "Piegādātāja kods",
    "field.veitemcode": "Piegādātāja artikula kods",
    "field.vename": "Piegādātāja nosaukums",
    "field.vivc.invoicenr": "Piegādātāja rēķina numurs",
    "field.vivc.transdate": "Grāmatojuma datums",
    "field.vrebate": "Atlaide %",
    "field.why": "Iemesls",

    "file.amounts": (
        "Dokumentu skaits ar cenām, kurās iekļauts PVN: {inclusive}. Aprēķinot kopsummu, šo dokumentu PVN "
        "atskaitīts no Sum1."
    ),
    "file.credit": " Rēķinu skaits ar negatīvu atlikumu: {negative}. Tas ir kredīta saldo, nevis parāds.",
    "file.download": "Lejupielādēt",
    "file.due_all": (
        "Nevienam rēķinam nav norādīts apmaksas termiņš (kopā {count}).{credit} Visi rēķini ir failā."
    ),
    "file.due_single": "Vienīgajam rēķinam nav norādīts apmaksas termiņš.{credit} Rēķins ir failā.",
    "file.due_some_many": "Rēķini bez apmaksas termiņa: {count} no {total}.{credit} Šie rēķini ir failā.",
    "file.due_some_one": "Rēķini bez apmaksas termiņa: {count} no {total}.{credit} Šis rēķins ir failā.",
    "file.empty": "Nevienā ierakstā nav aizpildīts: {fields}.",
    "file.lines_header_many": (
        "{fields} ir reģistra {register} rindu lauki. find_records nolasa tikai reģistra {register} ierakstu "
        "galvenes, tāpēc atbildē šo kolonnu nav. Lai skatītu rindas, izveidojiet atskaiti (find_report) vai "
        "atveriet vienu dokumentu ar show_documents."
    ),
    "file.lines_header_one": (
        "{fields} ir reģistra {register} rindas lauks. find_records nolasa tikai reģistra {register} ierakstu "
        "galvenes, tāpēc atbildē šīs kolonnas nav. Lai skatītu rindas, izveidojiet atskaiti (find_report) vai "
        "atveriet vienu dokumentu ar show_documents."
    ),
    "file.lines_invoice_many": (
        "find_records nenolasa rēķina rindu laukus {fields}. Reģistrā {register} tas nolasa šādus rindu "
        "laukus: {available}. Lai skatītu pārdošanas apjomu un bruto peļņu pa artikuliem, izmantojiet "
        "find_report."
    ),
    "file.lines_invoice_one": (
        "find_records nenolasa rēķina rindas lauku {fields}. Reģistrā {register} tas nolasa šādus rindu "
        "laukus: {available}. Lai skatītu pārdošanas apjomu un bruto peļņu pa artikuliem, izmantojiet "
        "find_report."
    ),
    "file.lines_other_many": (
        "find_records nenolasa rindu laukus {fields}. Reģistrā {register} tas nolasa šādus rindu laukus: "
        "{available}. Lai skatītu rindas, izveidojiet atskaiti (find_report) vai atveriet vienu dokumentu ar "
        "show_documents."
    ),
    "file.lines_other_one": (
        "find_records nenolasa rindas lauku {fields}. Reģistrā {register} tas nolasa šādus rindu laukus: "
        "{available}. Lai skatītu rindas, izveidojiet atskaiti (find_report) vai atveriet vienu dokumentu ar "
        "show_documents."
    ),
    "file.missing": (
        "Šeit reģistrā {register} nav lauka {names}, tāpēc atbildē nav šīs kolonnas. Tas nenozīmē, ka vērtība "
        "ir tukša."
    ),
    "file.missing_many": (
        "Šeit reģistrā {register} nav lauku {names}, tāpēc atbildē nav šo kolonnu. Tas nenozīmē, ka vērtības "
        "ir tukšas."
    ),
    "file.no_date": "Failā nav iekļauti ieraksti, kuriem trūkst šāda datuma: {fields}.",
    "file.period": "Excellent Books neapstiprināja, kādu periodu vai diapazonu izmantoja.",
    "file.rows": "Ja dokumentā cenas norādītas ar PVN, parādītajās rindās Sum1 ietver PVN.",
    "file.secret": "Paroles, atslēgas un maksājumu karšu dati nav iekļauti.",
    "file.title": "Lejupielādēt failu",
    "file.unavailable": "Fails nav pieejams.",
    "file.vat_many": (
        "Summās ir iekļauts PVN tiem pasūtījumiem, kuros InclVAT ir 1 (kopā {inclusive}). Pārējās summas ir "
        "bez PVN."
    ),
    "file.vat_none": "Summas ir bez PVN.",
    "file.vat_one": (
        "Summās ir iekļauts PVN tam pasūtījumam, kurā InclVAT ir 1 (kopā {inclusive}). Pārējās summas ir bez "
        "PVN."
    ),

    "group.count": "Skaits",
    "group.currency": "Valūta",
    "group.key": "Grupa",
    "group.name": "Nosaukums",
    "group.records": "Ieraksti",


    "hosted.approval_many": "Apstiprinājums vēl derīgs {minutes} min.",
    "hosted.approval_one": "Apstiprinājums vēl derīgs 1 minūti",
    "hosted.gdpr": (
        "## Jūsu dati un Jūsu lēmums\n\nAtbildēs var būt personas dati no Jūsu Excellent Books. "
        "Piemēram, vārdi un uzvārdi, personas kodi, e-pasta adreses, tālruņa numuri un ziņojumi. "
        "Personas dati var būt arī darba samaksas grāmatojumos virsgrāmatā. Izmantojot šo "
        "savienojumu, nav pieejami personāla un darba samaksas uzskaites reģistri un atskaites.\n\n"
        "Savienojums nosūta atbildes Jūsu mākslīgā intelekta pakalpojuma sniedzējam. Šis pakalpojuma "
        "sniedzējs var glabāt datus ārpus Eiropas Savienības.\n\nJūsu uzņēmums ir šo datu pārzinis. "
        "Jūsu uzņēmums izlemj, vai mākslīgā intelekta pakalpojuma sniedzējs drīkst saņemt šos datus "
        "saskaņā ar Vispārīgo datu aizsardzības regulu (VDAR) un Jūsu līgumu ar pakalpojuma "
        "sniedzēju. Excellent nevar pieņemt šo lēmumu Jūsu vietā.\n\n## Pieslēgšanās un atslēgšanās\n\n- "
        "Jūs pieslēdzaties ar MyStandard. Excellent nekad neredz Jūsu Books paroli.\n- Excellent glabā "
        "Jūsu pieslēgšanās marķieri šifrētā veidā, lai Jūsu sesija paliktu aktīva.\n- Lai atslēgtos, "
        "rakstiet savam mākslīgā intelekta asistentam: “Atslēdz mani no Excellent Books.”\n- Ja tikai "
        "noņemat savienojumu no mākslīgā intelekta lietotnes, Jūsu sesija paliek aktīva.\n- Ja 30 "
        "dienas neizmantojat savienojumu, tas Jūs atslēdz.\n\n## Kā notiek datu apmaiņa\n\n- Pieprasījumi "
        "un atbildes tiek pārsūtīti caur Excellent serveriem Igaunijā (ES).\n- Ja lūdzat palīdzību "
        "produkta lietošanā, Jūsu mākslīgā intelekta asistents formulē jautājumu un nosūta to uz "
        "Excellent palīdzības serveri. Jautājumā var būt dati no Jūsu Books. Serveris jautājumu "
        "nesaglabā.\n- Ja pievienojat arī Excellent Knowledge savienojumu, Jūsu mākslīgā intelekta "
        "asistents var nosūtīt meklēšanas tekstu uzņēmumam Excellent. Šajā tekstā var būt dati no "
        "Jūsu Books. Serveris atmiņā glabā pēdējos 1000 meklēšanas pieprasījumus kopā ar laiku un "
        "tīkla adresi. Restartējot serveri, šie dati tiek dzēsti.\n\n## Izmaiņas programmā Excellent "
        "Books\n\n- Savienojums neko nesaglabā, kamēr Jūs neapstiprināt izmaiņas.\n- Pirms "
        "apstiprināšanas Jūs redzat priekšskatījumu. To redz arī Jūsu mākslīgā intelekta asistents.\n- "
        "Ja izmaiņas ietekmē virsgrāmatu, krājumus vai maksājumu, tas ir norādīts priekšskatījumā.\n- "
        "Jūs apstiprināt izmaiņas apstiprināšanas lapā. Ja ieslēdzat apstiprināšanu tērzēšanā, "
        "lielāko daļu izmaiņu varat apstiprināt, tērzēšanā atbildot “jā”. Savienojums nevar "
        "pārbaudīt, vai šo atbildi “jā” sniedzāt Jūs.\n- Izmaiņas, kas gaida apstiprinājumu, glabājas "
        "tikai servera atmiņā. Restartējot serveri, tās tiek dzēstas.\n- Books saglabā izmaiņas ar "
        "Jūsu lietotāja kontu.\n\n## Ko reģistrē Excellent\n\n- Par katru pieprasījumu: laiku, rīku, "
        "rezultātu, ilgumu, versiju, mākslīgā intelekta lietotnes veidu, Jūsu Books serveri un "
        "uzņēmuma kodu, savienojuma apzīmējumu, atskaiti, reģistru vai palīdzības lapu, no programmas "
        "Books veikto datu nolasīšanas reižu skaitu un ilgumu, kā arī ierakstu skaitu.\n- Par katru "
        "apstiprināto izmaiņu: laiku, savienojuma apzīmējumu, reģistru, darbību, atsauci uz "
        "apstiprinājumu, gaidīšanas laiku, pieslēgšanās veidu, rezultātu, ilgumu, ierakstu un rindu "
        "skaitu, to, vai notikusi krājumu kustība, un dokumenta numuru.\n- Par katru pieslēgšanos: "
        "laiku, savienojuma apzīmējumu, Jūsu izvēles, kā arī mākslīgā intelekta lietotnes nosaukumu "
        "un atgriešanās adresi.\n- Par katru tīmekļa pieprasījumu: laiku, tīkla adresi, lapu un "
        "parasti arī pārlūkprogrammas vai lietotnes nosaukumu.\n- Izņemot dokumenta numuru, "
        "pieprasījumu un izmaiņu ierakstos nav lauku vērtību, priekšskatījumu vai jautājumu. "
        "Excellent dzēš šos ierakstus aptuveni pēc 90 dienām vai agrāk.\n- Lai aprēķinātu pakalpojuma "
        "cenu, Excellent ilgāk glabā katra uzņēmuma dienas kopsummas."
    ),
    "hosted.gone": (
        "Šīs izmaiņas vairs negaida apstiprinājumu. Iespējams, beidzies to derīguma termiņš, tās ir "
        "noraidītas vai zudušas, restartējot pakalpojumu. Ja nospiedāt “Apstiprināt”, pirms lūdzat asistentam "
        "vēlreiz sagatavot izmaiņas, pārbaudiet programmā Excellent Books, vai tās jau nav saglabātas."
    ),
    "hosted.hosted_approval_expired": (
        "Apstiprinājuma termiņš ir beidzies. Nekas nav saglabāts. Izveidojiet jaunu priekšskatījumu."
    ),
    "hosted.hosted_approval_until": "Apstiprinājums derīgs līdz",
    "hosted.hosted_approved": "Apstiprināts. Lai turpinātu, atgriezieties tērzēšanā.",
    "hosted.hosted_audit_notice": (
        "Excellent aptuveni 90 dienas glabā veikto izmaiņu audita žurnālu, tostarp dokumenta numuru. "
        "Priekšskatījums paliek atmiņā."
    ),
    "hosted.hosted_audit_unavailable": (
        "Izmaiņu audita žurnāls nav pieejams. Pirms apstiprināšanas lūdziet asistentam vēlreiz sagatavot šīs "
        "izmaiņas."
    ),
    "hosted.hosted_client": "Mākslīgā intelekta lietotne (pašas lietotnes norādītais nosaukums)",
    "hosted.hosted_client_unknown": "Lietotnes nosaukums nav norādīts",
    "hosted.hosted_draining": (
        "Pakalpojums tiek restartēts. Ja jau apstiprinājāt šīs izmaiņas, vispirms pārbaudiet tās programmā "
        "Excellent Books. Kad pakalpojums atkal būs pieejams, pieslēdzieties no jauna un lūdziet asistentam "
        "vēlreiz sagatavot izmaiņas."
    ),
    "hosted.hosted_empty": "Neviens priekšskatījums negaida Jūsu apstiprinājumu.",
    "hosted.hosted_inbox": "Izmaiņas, kas gaida Jūsu pārskatīšanu",
    "hosted.hosted_open_where_connected": (
        "Atveriet šo saiti pārlūkprogrammā, kurā izveidojāt savienojumu ar Excellent Books. Saite tur "
        "darbosies līdz pakalpojuma restartēšanai. Ja pakalpojums ir restartēts vai vēlaties apstiprināt "
        "izmaiņas citā pārlūkprogrammā, noņemiet savienojumu savā mākslīgā intelekta pakalpojumā un "
        "izveidojiet to no jauna. Ja jau nospiedāt “Apstiprināt”, vispirms pārbaudiet datus programmā "
        "Excellent Books. Iespējams, izmaiņas jau ir saglabātas. Pēc savienojuma atjaunošanas lūdziet "
        "asistentam vēlreiz sagatavot izmaiņas. Ja ieslēdzāt apstiprināšanu tērzēšanā, tā darbojas arī pēc "
        "restartēšanas."
    ),
    "hosted.hosted_open_where_connected_title": "Atveriet saiti tur, kur izveidojāt savienojumu",
    "hosted.hosted_preview_until": "Priekšskatījums derīgs līdz",
    "hosted.hosted_signin_time": "Pieslēgšanās laiks",
    "hosted.preview_many": "Priekšskatījums vēl derīgs {minutes} min.",
    "hosted.preview_one": "Priekšskatījums vēl derīgs 1 minūti",
    "hosted.signed_in_many": "Pirms {minutes} min.",
    "hosted.signed_in_now": "Tikko",
    "hosted.signed_in_one": "Pirms 1 minūtes",
    "hosted.signin_changes": "Izmaiņas",
    "hosted.signin_done_signout": (
        "Lai atslēgtos, sakiet savam mākslīgā intelekta asistentam: “Atslēdz mani no Excellent Books.”"
    ),
    "hosted.signin_personal_data": "Personas dati",
    "hosted.signout_help": (
        "Sakiet savam mākslīgā intelekta asistentam: “Atslēdz mani no Excellent Books.” Atslēgšana "
        "notiek uzreiz. Ja tikai noņemsiet savienojumu no mākslīgā intelekta lietotnes, Jūsu sesija "
        "paliks aktīva. Piekļuvi varat atsaukt arī MyStandard. Atsaukšana stāsies spēkā stundas "
        "laikā."
    ),
    "hosted.signout_title": "Kā atslēgties",

    "invoice.1": "Rēķins",
    "invoice.2": "Skaidras naudas rēķins",
    "invoice.3": "Kredītrēķins",

    "message.activity_done": (
        "Aktivitāte tiks atzīmēta kā izpildīta (OK). Pēc tam Books noraidīs jebkādas tās izmaiņas, un ar šo "
        "savienojumu to nevarēs atvērt no jauna. Labojumus varēs veikt tikai lietotājs programmā Excellent "
        "Books."
    ),
    "message.apply_note": "Vēl nekas nav saglabāts.",
    "message.attach_access": (
        "Šis Excellent Books serveris neļauj izmantot savienojuma failu pārsūtīšanas ceļu. Lūdziet "
        "administratoram atļaut šim lietotājam izmantot WebExcellentAPI."
    ),
    "message.attach_duplicate": (
        "Diviem failiem ir vienāds nosaukums un lielums kilobaitos. Pārdēvējiet vienu no tiem."
    ),
    "message.attach_uncertain": (
        "Pārbaudiet ierakstu programmā Excellent Books. Ja faila nav, mēģiniet vēlreiz pēc {time}."
    ),
    "message.attach_unsupported": (
        "Ar šo savienojumu Books nevar saglabāt failus pie šāda veida ierakstiem. Pievienojiet failu "
        "programmā Excellent Books."
    ),
    "message.bank_fee_invoice": (
        "Bankas komisija par rēķinu {invoice} ir {fee}. Excellent Books saņemto summu grāmato kā "
        "rēķina apmaksu vai priekšapmaksu. Komisiju grāmato atsevišķi: no bankas konta uz bankas "
        "pakalpojumu izmaksu kontu. Ja banka pirms maksājuma ieskaitīšanas ieturēja komisiju, saņemtā "
        "summa ir visa klienta samaksātā summa."
    ),
    "message.bank_fee_line": (
        "Bankas komisija šajā rindā ir {fee}. Excellent Books saņemto summu grāmato kā rēķina apmaksu "
        "vai priekšapmaksu. Komisiju grāmato atsevišķi: no bankas konta uz bankas pakalpojumu izmaksu "
        "kontu. Ja banka pirms maksājuma ieskaitīšanas ieturēja komisiju, saņemtā summa ir visa "
        "klienta samaksātā summa."
    ),
    "message.contact_default": (
        "Jaunam kontaktam Excellent Books atzīmē izvēles rūtiņu “Klients”. Ja tas ir piegādātājs, norādiet to "
        "tērzēšanā."
    ),
    "message.contact_duplicate_number": (
        "Kontaktiem {other} un {code} sakrīt lauka “{number_kind}” vērtība. Iespējams, tas ir viens uzņēmums. "
        "Pārbaudiet pirms apstiprināšanas, jo Excellent Books saglabās kontaktu arī tad, ja numurs sakrīt."
    ),
    "message.contact_exists": "Kontakts ar šādu kodu jau ir.",
    "message.contacts_all_roles_present": (
        "Nav ko plānot vai saglabāt. Visas pieprasītās lomas jau ir atzīmētas."
    ),
    "message.contacts_nothing_to_plan": (
        "Nav ko plānot vai saglabāt. Skatiet noraidītās izmaiņas un jau piešķirtās lomas."
    ),
    "message.conversion": (
        "Norādītais klients, rindas un kopsumma ir no sākotnējā dokumenta. Excellent Books izvēlas rindas un "
        "daudzumus un izveido neapstiprinātu dokumentu. Lai to pārbaudītu, savienojums vēlreiz nolasa jauno "
        "dokumentu."
    ),
    "message.conversion_credit": (
        "Excellent Books izveido neapstiprinātu kredītrēķinu par visu rēķina summu ar šodienas datumu. Vēlāk "
        "apstiprinot kredītrēķinu, klienta saldo samazināsies."
    ),
    "message.conversion_found": (
        "Pēc priekšskatījuma sākotnējam dokumentam pievienots: {numbers}. Tas var būt arī cita lietotāja "
        "dokuments."
    ),
    "message.conversion_links": (
        "Esošie preču nosūtīšanas dokumenti: {deliveries}. Esošie rēķini: {invoices}. Pirms jaunā dokumenta "
        "apstiprināšanas pārbaudiet tajā norādītos daudzumus."
    ),
    "message.conversion_nothing": (
        "Books neizveidoja dokumentu. Parasti tas nozīmē, ka viss pasūtījums jau ir piegādāts vai par to jau "
        "izrakstīts rēķins."
    ),
    "message.credit_currency_mismatch": (
        "Priekšskatījumā neizdevās salīdzināt kredītrēķinu ar rēķinu {invoice}. Valūtas atšķiras."
    ),
    "message.credit_earlier": "Rēķinam {invoice} jau ir kredītrēķini: {history}.",
    "message.credit_history": (
        "Rēķina {invoice} nesamaksātā summa ir {open}. Iepriekšējie kredītrēķini: {history}."
    ),
    "message.credit_history_empty": (
        "Rēķina {invoice} nesamaksātā summa ir {open}. Iepriekšēju kredītrēķinu nav."
    ),
    "message.credit_history_limited": (
        "Rēķina {invoice} nesamaksātā summa ir {open}. Iepriekšējo kredītrēķinu vidū ir {history}. "
        "Priekšskatījumā neizdevās salīdzināt kredītrēķinu ar rēķinu {invoice}. Ierakstu skaits ar atsauci uz "
        "šo rēķinu ir vismaz {limit}."
    ),
    "message.credit_history_limited_empty": (
        "Rēķina {invoice} nesamaksātā summa ir {open}. Priekšskatījumā neizdevās salīdzināt kredītrēķinu ar "
        "rēķinu {invoice}. Ierakstu skaits ar atsauci uz šo rēķinu ir vismaz {limit}."
    ),
    "message.credit_missing_invoice": (
        "Priekšskatījumā neizdevās salīdzināt kredītrēķinu, jo nav norādīts kreditējamais rēķins."
    ),
    "message.credit_nothing": "Books neizveidoja kredītrēķinu.",
    "message.credit_price": (
        "Artikula {item} cena kredītrēķinā ir {price}. Tā pārsniedz šī artikula augstāko cenu {highest} "
        "rēķinā {invoice}."
    ),
    "message.credit_quantity": (
        "Artikula {item} daudzums kredītrēķinā ir {quantity}. Šis daudzums pārsniedz rēķinā {invoice} atlikušo "
        "daudzumu {remaining}."
    ),
    "message.credit_total": (
        "Kredītrēķina kopsumma {total} pirms PVN un atlaižu piemērošanas pārsniedz rēķina {invoice} "
        "nesamaksāto summu {open}."
    ),
    "message.credit_unavailable": "Priekšskatījumā neizdevās salīdzināt kredītrēķinu ar rēķinu {invoice}.",
    "message.document_approval": (
        "Dokuments tiks apstiprināts (OK). Sekas būs tādas pašas kā tad, ja to apstiprinātu programmā "
        "Excellent Books. Rēķinu iegrāmatos virsgrāmatā, preču nosūtīšanas dokuments samazinās "
        "krājumu atlikumu, un pasūtījums mainīs pasūtītos daudzumus. Ar šo savienojumu apstiprinājumu "
        "nevar atsaukt. Labojumus var veikt tikai lietotājs programmā Excellent Books."
    ),
    "message.expense_account_missing": (
        "Rindā {line} nav norādīts izmaksu konts. Ievadiet šajā rindā izmaksu kontu. Bez tā Excellent Books "
        "var atteikties saglabāt ierakstu."
    ),
    "message.expense_approval": (
        "Avansa norēķins tiks apstiprināts (OK). Excellent Books to iegrāmatos virsgrāmatā. Izmaksas "
        "iegrāmatos attiecīgajos izmaksu kontos, un summa paliks kā parāds darbiniekam. Ar šo savienojumu "
        "apstiprinājumu nevar atsaukt. Labojumus var veikt tikai lietotājs programmā Excellent Books."
    ),
    "message.expense_vat_missing": (
        "Rindā {line} nav PVN koda. Excellent Books to izvēlēsies automātiski, un likme var atšķirties no čekā "
        "norādītās. Izmantojiet čekā norādīto PVN kodu."
    ),
    "message.hosted_apply_note": "Vēl nekas nav saglabāts.",
    "message.hosted_items_note": "Vēl nekas nav saglabāts. Izmaksu kontu nosaka artikulu grupa.",
    "message.invoice_approval": (
        "Rēķins tiks apstiprināts (OK). Excellent Books to iegrāmatos virsgrāmatā. Ar šo savienojumu "
        "apstiprinājumu nevar atsaukt. Apstiprināta rēķina grāmatojumu reversē ar kredītrēķinu, kuru varat "
        "sagatavot šeit."
    ),
    "message.invoice_missing_price": (
        "Cenu, PVN un kopsummu Excellent Books nosaka saglabājot. Šeit tie nav redzami. Ja vēlaties tos "
        "vispirms pārbaudīt, izveidojiet rēķinu, to neapstiprinot."
    ),
    "message.item_control": (
        "Šajos laukos ir neatbalstītas rakstzīmes: {fields}. Rakstiet vērtību vienā rindā un izmantojiet "
        "parastas atstarpes."
    ),
    "message.item_duplicate_code": (
        "Citam artikulam jau ir tāda pati lauka “{field}” vērtība. Saņemto preču dokumenta rinda ar šo vērtību "
        "atbilstu abiem artikuliem un tiktu noraidīta."
    ),
    "message.item_exists": "Artikuls ar šādu kodu jau ir.",
    "message.item_missing": "Artikulam nepieciešams gan kods, gan nosaukums.",
    "message.item_repeated": "Šis kods sarakstā atkārtojas. Plānā tas iekļauts tikai vienreiz.",
    "message.item_too_long": "{fields}. Šis artikuls netiks izveidots.",
    "message.items_note": "Vēl nekas nav saglabāts. Izmaksu kontu nosaka artikulu grupa.",
    "message.journal_saved": "Grāmatojums nonāk virsgrāmatā uzreiz pēc saglabāšanas.",
    "message.own_register": (
        "{register} ir Jūsu uzņēmuma paša reģistrs. Tam programmā Excellent Books jābūt datu ievades logam. Ja "
        "šāda loga nav, saglabājot ierakstu, Excellent Books tiks restartēts visiem lietotājiem."
    ),
    "message.payment_already_paid": (
        "Programmā Excellent Books rēķinam {invoice} nav nesamaksātas summas. Tas jau ir apmaksāts vai nav "
        "apstiprināts. Arī apmaksātam rēķinam var pievienot šo maksājumu. Tad klientam paliks kredīta saldo "
        "{excess} apmērā. Pārbaudiet, vai maksājums nav ievadīts divreiz."
    ),
    "message.payment_approval": (
        "Ienākošais maksājums tiks apstiprināts. Klienta rēķina nesamaksātā summa uzreiz samazināsies par "
        "samaksāto summu. Priekšapmaksa paliks kā klienta kredīta saldo. Ar šo savienojumu apstiprinājumu "
        "nevar atsaukt. Labojumus var veikt tikai lietotājs programmā Excellent Books."
    ),
    "message.payment_draft": (
        "Tiks saglabāts maksājuma melnraksts. Bankai nekas netiks nosūtīts. Dodiet maksājuma uzdevumu "
        "programmā Excellent Books."
    ),
    "message.payment_end": (
        "Ar šo savienojumu šo darbību nevar atsaukt. Labojumus var veikt tikai lietotājs programmā Excellent "
        "Books."
    ),
    "message.payment_overpaid": (
        "Par rēķinu {invoice} vēl jāmaksā {open}. Šis maksājums ir {payment}, tātad par {excess} vairāk. Books "
        "pieņem maksājumu, un klientam paliek kredīta saldo {excess} apmērā."
    ),
    "message.price_list_edit": (
        "Šī ir artikula cena cenu lapā {list}. Ja klientam šim artikulam ir noteikta individuāla cena, tā "
        "paliek spēkā."
    ),
    "message.price_list_mismatch": (
        "Klients {customer} izmanto cenu lapu {own_list}, nevis {proposed_list}. Excellent Books piemēro "
        "individuālo cenu tikai klientam piešķirtajā cenu lapā. Šī cena būs spēkā tikai tad, kad klientam "
        "{customer} piešķirsiet cenu lapu {proposed_list}."
    ),
    "message.price_list_missing": (
        "Klientam {customer} nav piešķirta neviena cenu lapa, arī {proposed_list} ne. Excellent Books piemēro "
        "individuālo cenu tikai klientam piešķirtajā cenu lapā. Šī cena būs spēkā tikai tad, kad klientam "
        "{customer} piešķirsiet cenu lapu {proposed_list}."
    ),
    "message.quotation_date_blank": "Atstāt tukšu",
    "message.quotation_date_no_retry": (
        "{date}. Ja Books šo datumu noraidīs, piedāvājums tiks saglabāts bez šī datuma. Ja datumu norādāt ar "
        "savienojuma starpniecību, Books to saglabā kā tekstu formātā 2027-01-31 un vairs nepieņem šī "
        "piedāvājuma izmaiņas caur savienojumu. Veiciet izmaiņas programmā Excellent Books."
    ),
    "message.quotation_date_omitted": (
        "Datuma lauks atstāts tukšs. Ievadiet datumu programmā Excellent Books. Ja to ievadītu šeit, vēlāk ar "
        "šo savienojumu piedāvājumu nevarētu mainīt."
    ),
    "message.quotation_date_retry": (
        "{date}. Ja Books šo datumu noraidīs, savienojums vēlreiz mēģinās to saglabāt citā formātā. Ja arī "
        "tas neizdosies, datuma lauks paliks tukšs. Ja datumu norādāt ar savienojuma starpniecību, Books to "
        "saglabā kā tekstu formātā 2027-01-31 un vairs nepieņem šī piedāvājuma izmaiņas caur savienojumu. "
        "Veiciet izmaiņas programmā Excellent Books."
    ),
    "message.receipt_closed": (
        "Programmā Books slēgtie artikuli: {codes}. Šo artikulu kartītēs ir atzīmēts “Slēgts”, tomēr šis "
        "saņemto preču dokuments palielinās arī šo artikulu atlikumu noliktavā. Pirms apstiprināšanas "
        "pārbaudiet, vai tā ir paredzēts."
    ),
    "message.receipt_confirm": (
        "Vēl nekas nav saglabāts. Saņemto preču dokuments tiks izveidots jau apstiprināts, tāpēc krājumu "
        "atlikums palielināsies uzreiz."
    ),
    "message.receipt_lookup_failed": (
        "Savienojumam neizdevās pārbaudīt, vai programmā Excellent Books jau ir saņemto preču dokuments ar šī "
        "piegādātāja rēķina numuru {invoice}. Pārbaudiet programmā Books, vai šīs preces nav jau saņemtas."
    ),
    "message.receipt_seen": (
        "Programmā Excellent Books jau ir saņemto preču dokuments ar šī piegādātāja rēķina numuru {invoice}: "
        "{receipts}. Pirms apstiprināšanas pārbaudiet, vai tā nav tā pati piegāde. Apstiprinot preces tiks "
        "pieņemtas noliktavā vēlreiz."
    ),
    "message.row_without_price": (
        "Rindā nav norādīta cena. Saglabājot dokumentu, Excellent Books to aizpildīs no cenu lapas vai "
        "artikula kartītes."
    ),
    "message.unknown_item_code": (
        "Programmā Excellent Books nav artikula ar kodu {code}. Pirms apstiprināšanas pārbaudiet kodu."
    ),
    "message.unknown_item_codes": (
        "Programmā Excellent Books nav artikulu ar šādiem kodiem: {codes}. Pirms apstiprināšanas pārbaudiet "
        "kodus."
    ),

    "note.balances": "Saldo uz {date} bāzes valūtā. Iekļauti tikai apstiprināti grāmatojumi.",
    "note.base": "Visas summas norādītas bāzes valūtā.",
    "note.confirmed": "Aprēķinā iekļauti tikai apstiprināti ieraksti.",
    "note.confirmed_invoices": (
        "Kopsummās iekļauti apstiprinātie rēķini, skaidras naudas rēķini un kredītrēķini."
    ),
    "note.credit": "Kredītrēķinu summas ir atskaitītas.",
    "note.currency.many": (
        "{noun}: kopā {total}, no tiem citā valūtā – {other}. Kopsummas norādītas bāzes valūtā."
    ),
    "note.currency.one": (
        "{noun}: kopā {total}, no tiem citā valūtā – {other}. Kopsummas norādītas bāzes valūtā."
    ),
    "note.defaults": "Nepiemērotie noklusējuma filtri",
    "note.details": (
        "Failā neiekļauto rindu skaits ar detalizētu informāciju par kontaktiem un aktivitātēm: {details}."
    ),
    "note.invalidated.many": "Neiekļauto anulēto ierakstu skaits: {n}.",
    "note.invalidated.one": "Nav iekļauts {n} anulēts ieraksts.",
    "note.invoices": "Kopsummās iekļauti rēķini, skaidras naudas rēķini un kredītrēķini.",
    "note.join": (
        "Atlasīti tikai reģistra {register} ieraksti, kuros {field} = {value} (kopā {count}). Atbilstošās "
        "rindas: {kept} no {total}."
    ),
    "note.join_limit": (
        " Meklēšanā sasniegts ierakstu skaita ierobežojums ({limit}), tāpēc filtrs var būt nepilnīgs. Pirms "
        "paļaujaties uz kopsummu, sašauriniet atlasi."
    ),
    "note.language": "Ja šī valoda nav instalēta Books serverī, virsraksti var būt angļu valodā.",
    "note.language_unavailable": (
        "Pieprasītā valoda netika lietota. Tai nepieciešama Books versija 8.5.56.1381 vai jaunāka."
    ),
    "note.ledger": (
        "Maksājumiem un kredītrēķiniem ir atsevišķas rindas. Ja zem rēķina ir norādīti maksājumi, saldo rāda "
        "atlikumu pēc katras darbības. Nesummējiet saldo vērtības pēdējā summu kolonnā."
    ),
    "note.log": (
        "Šis žurnāls aptver visu Books serveri un visus tajā esošos uzņēmumus. Tajā redzama citu lietotāju "
        "pieslēgšanās, IP adreses un daļa lietošanas statistikas. Books ļauj to lasīt ikvienam lietotājam, "
        "kurš drīkst izveidot šo atskaiti."
    ),
    "note.none": "Pēc aprēķina nosacījuma netika izslēgts neviens ieraksts.",
    "note.of another kind.many": "Neiekļauto cita veida ierakstu skaits: {n}.",
    "note.of another kind.one": "Nav iekļauts {n} cita veida ieraksts.",
    "note.payments": "Aprēķinā iekļauti tikai apstiprināti izejošie maksājumi.",
    "note.subtotal_warning": (
        "Šajā atskaitē ir starpsummu rindas, kas iekļautas arī šajā summā. Izmantojiet atskaitē norādīto "
        "kopsummas rindu vai atlasiet tikai rindas ar konta numuru."
    ),
    "note.subtotals": "Starpsummas un galasumma attiecas uz visu izdrukāto atskaiti.",
    "note.title_only": (
        "Šķiet, ka šeit ir tikai atskaites virsraksta daļa bez datiem. Ja atskaite nav aizpildīta, tajā ir "
        "maz kolonnu un tikai dažas rindas."
    ),
    "note.unconfirmed.many": "Neiekļauto neapstiprināto ierakstu skaits: {n}.",
    "note.unconfirmed.one": "Nav iekļauts {n} neapstiprināts ieraksts.",
    "note.unknown": "Nebija pieejams šādu kontu saldo: {names}. Tie nav iekļauti kopsummā.",

    "outcome.access": (
        "Excellent Books noraidīja izmaiņas, jo Jūsu lietotājam nav vajadzīgo piekļuves tiesību. Šādā "
        "gadījumā Books parasti neko nesaglabā, taču savienojumam neizdevās par to pārliecināties. "
        "Pirms mēģināt vēlreiz, pārbaudiet datus programmā Excellent Books."
    ),
    "outcome.changed": (
        "Pēc saglabāšanas Books vai cits lietotājs mainīja šādus laukus: {fields}. Pārbaudiet tos programmā "
        "Books."
    ),
    "outcome.quotation": (
        "Excellent Books noraidīja izmaiņas ar kļūdu 1142, kas attiecas uz piedāvājumā jau esošo "
        "derīguma termiņa datumu (Books to nolasa formātā, kas mainās ik dienu). Šādā gadījumā Books "
        "parasti neko nesaglabā, taču savienojumam neizdevās par to pārliecināties. Pirms mēģināt "
        "vēlreiz, pārbaudiet datus programmā Excellent Books. Šīs izmaiņas jāveic pašā programmā "
        "Excellent Books."
    ),

    "page.ack": "Es saprotu apstiprināšanas sekas un to, ka šeit apstiprinājumu nevar atsaukt",
    "page.ack_payment": "Es saprotu, ka maksājums mainīsies un šeit izmaiņas nevarēs atsaukt",
    "page.ack_required": "Pirms apstiprināšanas atzīmējiet, ka saprotat brīdinājumu.",
    "page.ack_required_payment": "Pirms apstiprināšanas atzīmējiet, ka saprotat brīdinājumu par maksājumu.",
    "page.already_used": "Šis priekšskatījums jau ir apstiprināts. Izpildes gaitu skatiet tērzēšanā.",
    "page.approval_unavailable": (
        "Šī apstiprināšanas saite jau ir izmantota vai vairs nav derīga. Atgriezieties tērzēšanā. Ja jau "
        "nospiedāt “Apstiprināt”, pirms pieprasāt jaunu priekšskatījumu, pārbaudiet datus programmā Excellent "
        "Books."
    ),
    "page.approve": "Apstiprināt",
    "page.approved": "Apstiprināts. Izmaiņas tiek saglabātas...",
    "page.attachments_busy": "Excellent Books pašlaik ir aizņemts. Mēģiniet vēlāk.",
    "page.attachments_duplicate": (
        "Diviem failiem ir vienāds nosaukums un lielums kilobaitos. Pārdēvējiet vienu no tiem."
    ),
    "page.attachments_ended": "Jūsu Excellent Books sesija ir beigusies. Izveidojiet savienojumu no jauna.",
    "page.attachments_limit": (
        "Vienam plānam varat pievienot ne vairāk kā 10 failus, kuru kopējais lielums nepārsniedz 50 MB."
    ),
    "page.attachments_missing": "Apstiprināšanas lapā katram pielikumam izvēlieties failu.",
    "page.books_user": "Books lietotājs",
    "page.chat_code": "Apstiprinājuma kods",
    "page.chat_new_record": "jauns ieraksts",
    "page.chat_record": "Ieraksts",
    "page.chat_warning": "Šo izmaiņu apstiprinājumu šeit nevar atsaukt.",
    "page.chat_warning_payment": "Apstiprinot tiks mainīts maksājums. Šeit izmaiņas nevarēs atsaukt.",
    "page.col_after": "Pēc",
    "page.col_before": "Pirms",
    "page.col_field": "Lauks",
    "page.col_value": "Vērtība",
    "page.company": "Uzņēmums",
    "page.connection_changed": (
        "Šis priekšskatījums attiecas uz citu Books savienojumu, nevis pašlaik saglabāto. Nekas netika "
        "saglabāts. Lūdziet mākslīgā intelekta asistentam vēlreiz sagatavot priekšskatījumu."
    ),
    "page.connection_changed_result": (
        "Šīs izmaiņas attiecas uz citu Books savienojumu, nevis pašlaik saglabāto. Rezultātu skatiet tērzēšanā."
    ),
    "page.consent_needed": (
        "Šim Books savienojumam piekrišana datu kopīgošanai ir izslēgta, tāpēc detalizēta informācija nav "
        "redzama. Ieslēdziet piekrišanu savienojuma iestatījumos un pārlādējiet šo lapu."
    ),
    "page.decline": "Noraidīt",
    "page.decline_all": "Noraidīt visu",
    "page.declined": "Noraidīts. Priekšskatījumā redzamās izmaiņas netiks veiktas.",
    "page.details": "Cita informācija",
    "page.document_now": "Dokuments pašlaik (atveriet, lai skatītu visus laukus un rindas)",
    "page.done": "Gatavs. Rezultāts redzams zemāk.",
    "page.error": "Neizdevās pieņemt pieprasījumu.",
    "page.executing": "Priekšskatījumā redzamās izmaiņas tiek veiktas. Rezultātu skatiet tērzēšanā.",
    "page.expired": "Priekšskatījums vairs nav derīgs. Pirms apstiprināšanas izveidojiet jaunu priekšskatījumu.",
    "page.fields": "Lauki un dokumenta priekšskatījums",
    "page.ledger": "Apliecinājums par apstiprināšanu",
    "page.ledger_payment": "Apliecinājums par maksājumu",
    "page.line": "Rinda",
    "page.line_now": "Visa rinda pašlaik",
    "page.lines": "Rindas",
    "page.new_line": "jauna rinda",
    "page.note": "Piezīme",
    "page.operation": "Darbība",
    "page.other_browser": (
        "Šī lapa atveras tikai tajā pārlūkprogrammā, kurā to atvērāt pirmo reizi. Izmantojiet šo "
        "pārlūkprogrammu vai tērzēšanā lūdziet mākslīgā intelekta asistentam vēlreiz sagatavot izmaiņas."
    ),
    "page.queued": "Priekšskatījumi gaidīšanas rindā",
    "page.race_gap": (
        "Ja kāds programmā Books maina to pašu dokumentu tieši saglabāšanas brīdī, to nevar novērst. Pēc "
        "saglabāšanas Jūs par to informēsim."
    ),
    "page.record_type": "Ieraksta veids",
    "page.result": "Rezultāts",
    "page.server": "Serveris",
    "page.settings_unreadable": (
        "Pašlaik neizdevās nolasīt savienojuma iestatījumus, tāpēc detalizēta informācija nav redzama un "
        "jaunas darbības netiek sāktas. Pēc brīža pārlādējiet šo lapu."
    ),
    "page.signin_address": "Excellent Books servera adrese",
    "page.signin_address_hint": (
        "Piemēram, https://jusuuznemums.excellent.ee:1234 — ja neesat pārliecināti, jautājiet savam "
        "Books administratoram."
    ),
    "page.signin_address_refused": (
        "Šīs adreses nav Excellent Books serveru sarakstā. Pārbaudiet adresi un portu vai vērsieties pie sava "
        "Excellent konsultanta."
    ),
    "page.signin_busy": "Pieslēgšanās pakalpojums pašlaik ir aizņemts. Mēģiniet vēlāk.",
    "page.signin_chat_help": (
        "Ja ieslēgsiet apstiprināšanu tērzēšanā, izmaiņas tiks saglabātas pēc tam, kad tērzēšanā atbildēsiet "
        "“jā”. Ja izmaiņas rada grāmatojumu virsgrāmatā, izraisa krājumu kustību vai maina maksājumu, Jūs to "
        "redzēsiet pirms atbildes sniegšanas. Jūsu mākslīgā intelekta asistents pārsūta šo atbildi “jā”, un "
        "savienojums nevar pārbaudīt, vai atbildējāt tieši Jūs."
    ),
    "page.signin_chat_tick": "Atļauju apstiprināt izmaiņas tērzēšanā",
    "page.signin_client": "Pieslēgšanos pieprasīja {client}.",
    "page.signin_client_unnamed": "mākslīgā intelekta lietotne",
    "page.signin_company_add": "+ Pievienot uzņēmumu",
    "page.signin_company_from_address": (
        "Ielīmētajā adresē norādīts cits uzņēmums nekā veidlapā. Tagad zemāk redzams uzņēmuma kods no "
        "adreses. Pārbaudiet to un pieslēdzieties vēlreiz."
    ),
    "page.signin_company_hint": (
        "Ievadiet kodu no Books uzņēmumu saraksta kolonnas “Kods”, piemēram, 1 vai MED. Visiem uzņēmumiem "
        "izmanto vienu un to pašu pieslēgšanos ar MyStandard."
    ),
    "page.signin_company_invalid": (
        "Katra uzņēmuma kodu ievadiet tikai vienreiz un bez atstarpēm, piemēram, 1 vai MED."
    ),
    "page.signin_company_named": (
        "Ar šo pieslēgšanos neizdevās atvērt uzņēmumu {company}. Noņemiet to no saraksta vai lūdziet savam "
        "Books administratoram piešķirt piekļuvi."
    ),
    "page.signin_company_remove": "Noņemt uzņēmumu",
    "page.signin_done_back": "Novirzām Jūs atpakaļ uz Jūsu mākslīgā intelekta pakalpojumu.",
    "page.signin_done_companies": "Pievienotie uzņēmumi: {companies}.",
    "page.signin_done_continue": "Turpināt",
    "page.signin_done_title": "Pieslēgšanās izdevusies",
    "page.signin_gdpr_required": "Atzīmējiet izvēles rūtiņu par personas datu kopīgošanu.",
    "page.signin_gdpr_scroll": "Lai izlasītu visu tekstu, ritiniet lodziņa saturu.",
    "page.signin_gdpr_tick": "Piekrītu kopīgot personas datus ar savu mākslīgā intelekta pakalpojumu",
    "page.signin_in_progress": "Pieslēgšanās jau notiek.",
    "page.signin_intro": (
        "Savienojiet savu mākslīgā intelekta pakalpojumu ar Excellent Books. Pieslēdzieties ar MyStandard. "
        "Šajā lapā nekad netiek prasīta Books parole."
    ),
    "page.signin_invalid": "Sāciet pieslēgšanos no jauna savā mākslīgā intelekta pakalpojumā.",
    "page.signin_limited": "Pārāk daudz pieslēgšanās mēģinājumu. Mēģiniet vēlāk.",
    "page.signin_link_expired": (
        "Šī pieslēgšanās saite jau ir izmantota vai vairs nav derīga. Atgriezieties savā mākslīgā intelekta "
        "lietotnē un vēlreiz izveidojiet savienojumu ar Excellent Books."
    ),
    "page.signin_mystandard_cancelled": "Pieslēgšanās ar MyStandard netika pabeigta. Mēģiniet vēlreiz.",
    "page.signin_mystandard_refused": (
        "Excellent Books noraidīja pieslēgšanos ar MyStandard. Jūsu Books lietotāja pieslēgšanās e-pasta "
        "adresei jāsakrīt ar MyStandard konta e-pasta adresi. Vērsieties pie sava Books administratora."
    ),
    "page.signin_mystandard_unavailable": "MyStandard neatbildēja. Mēģiniet vēlreiz pēc minūtes.",
    "page.signin_rest_api_refused": (
        "Jūsu Books lietotājam nav atļauts izmantot REST API. Lūdziet Books administratoram atļaut Jūsu "
        "lietotājam darbību “Rest API” un pēc tam pieslēdzieties vēlreiz."
    ),
    "page.signin_stay": (
        "Jūsu sesija paliks aktīva, līdz atslēgsieties. Lai atslēgtos, sakiet savam mākslīgā intelekta "
        "asistentam: “Atslēdz mani no Excellent Books.”"
    ),
    "page.signin_submit": "Pieslēgties ar MyStandard",
    "page.signin_title": "Pieslēgšanās programmai Excellent Books",
    "page.signin_unavailable": "Pašlaik nevar pieslēgties. Mēģiniet vēlāk.",
    "page.signin_unreachable": "Neizdodas izveidot savienojumu ar Excellent Books serveri.",
    "page.signin_writes_tick": (
        "Atļauju mākslīgā intelekta asistentam sagatavot izmaiņas. Katrai izmaiņai vajadzīgs mans apstiprinājums"
    ),
    "page.target": "Maināmais ieraksts",
    "page.title": "Pirms saglabāšanas pārskatiet izmaiņas",
    "page.unfinished_checked": "Pārbaudīju datus programmā Excellent Books",
    "page.unfinished_description_contacts_many": "kontaktu kopa, saglabāšanas darbību skaits: {count}",
    "page.unfinished_description_contacts_one": "kontaktu kopa, {count} saglabāšanas darbība",
    "page.unfinished_description_goods_receipt_many": "saņemto preču dokuments, rindu skaits: {count}",
    "page.unfinished_description_goods_receipt_one": "saņemto preču dokuments, {count} rinda",
    "page.unfinished_description_items_many": "artikulu kopa, saglabāšanas darbību skaits: {count}",
    "page.unfinished_description_items_one": "artikulu kopa, {count} saglabāšanas darbība",
    "page.unfinished_description_record_change_many": "izmaiņas ierakstā, saglabāšanas darbību skaits: {count}",
    "page.unfinished_description_record_change_one": "izmaiņas ierakstā, {count} saglabāšanas darbība",
    "page.unfinished_description_unknown": "nezināmas izmaiņas",
    "page.unfinished_register_unknown": "nezināms reģistrs",
    "page.unfinished_required": (
        "Pirms apstiprināšanas pārbaudiet datus programmā Excellent Books un atzīmējiet izvēles rūtiņu."
    ),
    "page.unfinished_time_unknown": "nezināms laiks",
    "page.unfinished_unavailable": (
        "Neizdevās noņemt brīdinājumu. Ja iepriekšējās izmaiņas vēl tiek saglabātas, pagaidiet, līdz "
        "saglabāšana beidzas."
    ),
    "page.unfinished_write": (
        "Iespējams, iepriekšējā saglabāšana netika pabeigta ({description}, reģistrs: {register}, laiks: "
        "{time}). Pirms apstiprināšanas pārbaudiet to programmā Excellent Books."
    ),
    "page.warning": "Brīdinājums",

    "preview.already_attached": "Jau pievienots",
    "preview.approved": "apstiprināts",
    "preview.attachments": "Pielikumi",
    "preview.blank": "(tukšs)",
    "preview.choose": "Izvēlieties failu apstiprināšanas lapā",
    "preview.draft": "melnraksts",
    "preview.item_length": (
        "{key} ({field}): rakstzīmju skaits ir {length}, bet artikula laukā {field} programmā Excellent Books "
        "atļautais skaits ir {limit}"
    ),
    "preview.line": "Rinda ",
    "preview.more": " un vēl {more}",
    "preview.no": "Nē",
    "preview.not_attempted": "Nav nosūtīts",
    "preview.registration": "reģistrācijas numurs",
    "preview.saved": "Saglabāts",
    "preview.total": "kopā",
    "preview.unverified": "Nav pārbaudīts",
    "preview.vat": "PVN reģistrācijas numurs",
    "preview.yes": "Jā",

    "reason.field.1007.AccNumber": "Books neatpazīst šajā rindā norādīto kontu.",
    "reason.field.1010.AccNumber": "Rindā nav norādīts konts.",
    "reason.field.1028.MainPersons": "Books neatpazīst šo personas kartītes kodu.",
    "reason.field.1028.Person": (
        "Books neatpazīst šo personas kartītes kodu. Norādiet personas kartītes kodu no Books, piemēram, no "
        "iepriekšēja avansa norēķina."
    ),
    "reason.field.1043.Objects": "Books neatpazīst šajā rindā norādīto objektu.",
    "reason.field.1053.PayDate": "Books nepieciešams maksājuma datums. Ievadiet maksājuma datumu.",
    "reason.field.1058.EndDate": (
        "Books pieprasa, lai beigu datums (EndDate) sakristu ar sākuma datumu (TransDate) vai būtu vēlāks. "
        "Šis paziņojums parādās, ja beigu datums ir agrāks par sākuma datumu."
    ),
    "reason.field.1058.PLReplCode": (
        "Cenu lapa ar norādītu derīguma periodu šajā periodā aizstāj citu cenu lapu. Laukā PLReplCode "
        "ievadiet aizstājamās cenu lapas kodu."
    ),
    "reason.field.1058.VATCode": (
        "Books šajā rindā nepieciešams PVN kods (VATCode). Priekšapmaksai norādiet tā pārdošanas darījuma PVN "
        "kodu, par kuru saņemta priekšapmaksa."
    ),
    "reason.field.1075.Number": (
        "Books neveido grāmatojumus ārpus finanšu gadiem. Datums neietilpst nevienā šim uzņēmumam norādītajā "
        "finanšu gadā (Finanses, Finanšu gadi). Izmantojiet datumu no esoša finanšu gada vai vispirms "
        "pievienojiet finanšu gadu programmā Excellent Books."
    ),
    "reason.field.1075.SerNr": (
        "Books neveido grāmatojumus ārpus finanšu gadiem. Datums neietilpst nevienā šim uzņēmumam norādītajā "
        "finanšu gadā (Finanses, Finanšu gadi). Izmantojiet datumu no esoša finanšu gada vai vispirms "
        "pievienojiet finanšu gadu programmā Excellent Books."
    ),
    "reason.field.1102.OKFlag": (
        "Books neļāva atsaukt apstiprinājumu. Pārbaudiet programmā Books, kā labot ierakstu."
    ),
    "reason.field.1119.CredInv": "Books neatrada kreditējamo rēķinu. Laukā CredInv ievadiet tā numuru.",
    "reason.field.1119.OrdRow": "Books neatrada kreditējamo rēķinu. Laukā CredInv ievadiet tā numuru.",
    "reason.field.1120.ArtCode": "Books neatpazīst šajā rindā norādīto artikula kodu.",
    "reason.field.1120.CountryCode": (
        "Books neatpazīst šo valsts kodu. Izmantojiet kodu no Books valstu saraksta, piemēram, EE, LV vai FI."
    ),
    "reason.field.1120.CustCode": (
        "Books neatrada šīs maksājuma rindas klientu. Ja tā ir priekšapmaksa, pārbaudiet klienta kodu."
    ),
    "reason.field.1120.Group": "Books neatpazīst šo grupas kodu.",
    "reason.field.1120.PLCode": "Books neatpazīst šo cenu lapas kodu.",
    "reason.field.1120.VATCode": (
        "Books neatpazīst šajā rindā norādīto PVN kodu. Izmantojiet šī uzņēmuma PVN kodu no iepriekšējiem "
        "dokumentiem. Artikula rindā nenorādiet VATCode, un Books izmantos artikula PVN kodu."
    ),
    "reason.field.1120.VECode": "Books neatpazīst šo piegādātāja kodu.",
    "reason.field.1142.ValidUntilDate": (
        "Books nepieņēma piedāvājuma derīguma beigu datumu. Ja šis datums ievadīts ar API (piemēram, "
        "2027-01-31), piedāvājumu vairs nevar mainīt ar API. Veiciet izmaiņas vai ievadiet datumu pašā "
        "programmā Excellent Books."
    ),
    "reason.field.1218.CredInv": (
        "Laukā CredInv norādītais rēķins ir cita klienta rēķins. Izmantojiet tādu pašu CustCode kā rēķinā."
    ),
    "reason.field.1218.OrdRow": (
        "Laukā CredInv norādītais rēķins ir cita klienta rēķins. Izmantojiet tādu pašu CustCode kā rēķinā."
    ),
    "reason.field.1252.CUPNr": (
        "Šis uzņēmums kā priekšapmaksas numurus izmanto pārdošanas pasūtījumu numurus. Priekšapmaksas numura "
        "vietā laukā OrderNr norādiet esoša pārdošanas pasūtījuma numuru."
    ),
    "reason.field.1256.PayDeal": "Norādiet programmā Books definētu samaksas termiņu.",
    "reason.field.1290.PLReplCode": "Books neatpazīst laukā PLReplCode norādīto cenu lapu.",
    "reason.field.1501432.RegNr1": (
        "Šajā uzņēmumā kontaktam, kura veids ir “Uzņēmums”, nepieciešams reģistrācijas numurs (RegNr1). "
        "Pievienojiet uzņēmuma reģistrācijas numuru. Privātpersonai tas nav vajadzīgs."
    ),
    "reason.field.1545.Code": (
        "Books ziņo, ka kods jau tiek izmantots. Vienam kodam atbilst tikai viena cenu lapa neatkarīgi no tās "
        "derīguma perioda. Izmantojiet citu kodu vai mainiet esošo."
    ),
    "reason.field.1574.Quant": (
        "Books šajā rindā nepieņem negatīvu daudzumu. Kredītrēķinā norādiet pozitīvus daudzumus. Sagatavojiet "
        "to reģistrā IVVc, laukā InvType norādot 3 un laukā CredInv – rēķina numuru. Varat arī sākotnējā "
        "rēķinā izmantot komandu “Izveidot kredītrēķinu”."
    ),
    "reason.field.1582.CurncyCode": (
        "Books neatpazīst šo valūtas kodu. Izmantojiet šī uzņēmuma valūtu no iepriekšējiem dokumentiem, "
        "piemēram, EUR vai USD."
    ),
    "reason.field.1931.SalesAcc": "Books neatpazīst šo pārdošanas ieņēmumu kontu.",
    "reason.field.1951.VATCode": (
        "Books ziņo, ka PVN kods nav norādīts vai nav atpazīstams. Izmantojiet šī uzņēmuma PVN kodu no "
        "iepriekšējiem dokumentiem vai artikulu kartītēm."
    ),
    "reason.field.1969.ActType": "Books neatpazīst šo aktivitātes veidu.",
    "reason.field.2072.CredInv": (
        "Pirms kreditēšanas laukā CredInv norādītais rēķins jāapstiprina programmā Excellent Books."
    ),
    "reason.field.2072.OrdRow": (
        "Pirms kreditēšanas laukā CredInv norādītais rēķins jāapstiprina programmā Excellent Books."
    ),
    "reason.field.20852.InvoiceNr": (
        "Maksājuma datums ir agrāks par rēķina datumu. Norādiet naudas saņemšanas datumu (TransDate). Tas "
        "nedrīkst būt agrāks par rēķina datumu."
    ),
    "reason.field.2130.SerNr": (
        "Books nevar apstiprināt ierakstu, jo personas kartītē nav vajadzīgā konta. Avansa norēķinam "
        "vajadzīgs avansa norēķinu konts. Norādiet to personas kartītē programmā Excellent Books un "
        "apstipriniet vēlreiz."
    ),
    "reason.field.2210.ArtCode": (
        "Šajā uzņēmumā katrā rindā ar daudzumu vai cenu jānorāda artikula kods. Ja rindā ir tikai teksts "
        "(Spec), artikuls nav jānorāda."
    ),
    "reason.field.2242.EndTime": (
        "Beigu laiks ir agrāks par sākuma laiku. Norādiet beigu laiku, kas ir vēlāks par StartTime, vai "
        "nenorādiet beigu laiku."
    ),
    "reason.field.25601.CustCode": "Books neatpazīst šo klienta kodu.",
    "reason.field.30229.eMail": (
        "Books nepieņēma e-pasta adresi. Norādiet vienu adresi, piemēram, name@example.com."
    ),
    "reason.field.43020.StartDate": "Sākuma datums ir vēlāks par beigu datumu. Norādiet datumus pareizā secībā.",
    "reason.general.1010": "Books ziņo, ka nav norādīts konts.",
    "reason.general.1011": "Books noraidīja grāmatojumu, jo debeta un kredīta summas nesakrīt.",
    "reason.general.1053": "Trūkst obligātā datuma. Ievadiet Books pieprasīto datumu.",
    "reason.general.1102": (
        "Books noraidīja šīs izmaiņas apstiprinātā ierakstā. Pārbaudiet programmā Books, kā ierakstu labot."
    ),
    "reason.general.1125": "Books nepieciešams klienta kods.",
    "reason.general.1142": "Books nepieņēma datumu. Pārbaudiet šī dokumenta datumus.",
    "reason.general.1202": (
        "Pirms maksājuma saskaņošanas Books pieprasa dot maksājuma uzdevumu. Vispirms izdariet to programmā "
        "Excellent Books."
    ),
    "reason.general.1252": "Books neatrada norādīto pasūtījumu. Pārbaudiet pasūtījuma numuru.",
    "reason.general.1256": "Books nepieciešams samaksas termiņš.",
    "reason.general.1289": (
        "Maksājuma rinda bez rēķina ir priekšapmaksa. Norādiet attiecīgā pārdošanas pasūtījuma numuru "
        "(OrderNr) vai priekšapmaksas numuru (CUPNr) kopā ar PVN kodu (VATCode)."
    ),
    "reason.general.1547": (
        "Books ziņo par dublikātu. Piemēram, šāds piegādātāja rēķina numurs jau ir reģistrēts. Pārbaudiet, "
        "vai šie dati jau nav ievadīti."
    ),
    "reason.general.1557": (
        "Books nepieciešams dokumenta numurs no sērijas, kas ir spēkā norādītajā datumā. Pārbaudiet sēriju "
        "programmā Books un izvēlieties no tās numuru."
    ),
    "reason.general.1985": (
        "Books uzskaita krājumu kustību datumu secībā. Iepriekšējie saņemto preču dokumenti gaida "
        "apstiprinājumu (OK). Pārbaudiet un apstipriniet tos programmā Excellent Books. Iespējams, vēl jāsaņem "
        "cenas vai rēķins. Ar šo savienojumu apstiprinājumu (OK) nevar atsaukt."
    ),
    "reason.general.20852": "Books nepieņēma datumu, jo tas ir agrāks par saistītā dokumenta datumu.",
    "reason.header.1120.ArtCode": "Books neatpazīst šo artikula kodu.",
    "reason.header.1120.CustCode": "Books neatpazīst šo klienta kodu.",
    "reason.named.1010": "Books laukā {field} jānorāda konts.",
    "reason.named.1053": "Books laukā {field} nepieciešams datums. Ievadiet šo datumu.",
    "reason.named.1142": "Books nepieņēma laukā {field} norādīto datumu. Pārbaudiet to.",

    "record.actvc": "Aktivitāte",
    "record.cuvc": "Kontakts",
    "record.expvc": "Avansa norēķins",
    "record.invc": "Artikuls",
    "record.ipvc": "Ienākošais maksājums",
    "record.ivvc": "Pārdošanas rēķins",
    "record.opvc": "Izejošais maksājums",
    "record.orvc": "Pārdošanas pasūtījums",
    "record.pldefvc": "Cenu lapa",
    "record.plvc": "Cena",
    "record.povc": "Pirkuma pasūtījums",
    "record.puvc": "Saņemto preču dokuments",
    "record.qtvc": "Piedāvājums",
    "record.shvc": "Preču nosūtīšanas dokuments",
    "record.trvc": "Grāmatojums",
    "record.vivc": "Ienākošais rēķins",

    "signin.company": "Uzņēmumi programmā Books",
    "signin.company_invalid": (
        "Katra uzņēmuma kodu ievadiet tikai vienreiz un bez atstarpēm, piemēram, 1 vai MED. Uzņēmumu "
        "nosaukumos nedrīkst būt komati vai semikoli."
    ),
    "signin.company_name": "Uzņēmuma nosaukums (nav obligāts)",
    "signin.company_name_heading": "Nosaukums (nav obligāts)",
    "signin.company_number": "Uzņēmuma kods",
    "signin.company_number_heading": "Kods",
    "signin.writes_help": (
        "Viens slēdzis attiecas uz visu veidu izmaiņām. Maksājumu piegādātājam var saglabāt tikai kā "
        "melnrakstu. Mākslīgā intelekta asistents nevar dot maksājuma uzdevumu vai nosūtīt maksājumu bankai."
    ),

    "summary.already": "Dati jau ir aktuāli.",
    "summary.approved": "Apstiprināts. Gaida saglabāšanu.",
    "summary.awaiting_approval": "Gaida apstiprinājumu.",
    "summary.check": "Pārbaudiet programmā Excellent Books.",
    "summary.confirmed": "Apstiprināts.",
    "summary.executing": "Izmaiņas tiek saglabātas.",
    "summary.partial": "Daļa izmaiņu netika saglabāta.",
    "summary.receipt_unapproved": "Saglabāts. Apstipriniet saņemto preču dokumentu programmā Excellent Books.",
    "summary.saved": "Saglabāts.",
    "summary.uncertain": (
        "Neizdevās pārliecināties, vai izmaiņas ir saglabātas. Pirms mēģināt vēlreiz, pārbaudiet to programmā "
        "Excellent Books."
    ),
    "summary.unconfirmed": "Saglabāts, bet nav apstiprināts.",
    "summary.unsaved": "Nav saglabāts.",

    "value.*.action.approve": "apstiprināšana",
    "value.*.action.batch": "vairāki ieraksti",
    "value.*.action.create": "jauns ieraksts",
    "value.*.action.update": "izmaiņas",
    "value.cuvc.role.customer": "klients",
    "value.cuvc.role.supplier": "piegādātājs",
    "value.cuvc.type.company": "uzņēmums",
    "value.cuvc.type.person": "privātpersona",
    "value.invc.group.set by Excellent Books": "nosaka Excellent Books",
    "value.invc.item_type.stocked": "noliktavas artikuls",
    "value.invc.unit.set by Excellent Books": "nosaka Excellent Books",
}
