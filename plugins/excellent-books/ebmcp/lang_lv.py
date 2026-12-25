"""Person-facing text (lv). Run py -m tools.language_catalogue for the source pairs.

Fill TEXTS with "catalogue.key": "translated text" entries. Keep the English placeholders,
HTML tags and links. Preserve significant spaces, line breaks and GDPR list structure.
"""

TEXTS: dict[str, str] = {
    "ask.title": "Ko varat jautāt",
    "ask.lead": "Nokopējiet jautājumu, ierakstiet savus nosaukumus un numurus un nosūtiet to savam MI asistentam. Varat jautāt saviem vārdiem un savā valodā.",
    "ask.rights": "Atbildēs redzams tikai tas, ko drīkst redzēt jūsu Excellent Books lietotājs.",
    "ask.group.month": "Kā uzņēmumam klājas",
    "ask.month": "Kā pagāja iepriekšējais mēnesis?",
    "ask.sales": "Salīdzini šī gada pārdošanas apjomus ar pagājušā gada apjomiem pa mēnešiem.",
    "ask.sales_customers": "Kuri klienti nopirka mazāk nekā pagājušajā gadā?",
    "ask.profit": "Kāda ir mūsu šī gada bruto peļņa pa artikulu grupām?",
    "ask.suppliers": "Par kādu summu šogad iepirkām no katra piegādātāja?",
    "ask.group.customers": "Klienti un pārdošana",
    "ask.owes": "Kuriem klientiem ir neapmaksāti rēķini ar nokavētu apmaksas termiņu?",
    "ask.customer": "Sniedz pārskatu par klientu 1010: parāds, pēdējie rēķini un pasūtījumi.",
    "ask.not_invoiced": "Kuriem klientiem šogad nav izrakstīts neviens rēķins?",
    "ask.quotations": "Par kuriem piedāvājumiem man vajadzētu sazināties ar klientu?",
    "ask.won": "Cik piedāvājumu šogad kļuva par pasūtījumiem?",
    "ask.contracts": "Par kuriem līgumiem jāizraksta rēķins?",
    "ask.group.stock": "Pasūtījumi un noliktava",
    "ask.order": "Kurā posmā iestrēdzis klienta pasūtījums 301?",
    "ask.late": "Kuri klientu pasūtījumi kavējas?",
    "ask.free": "Kāds artikula 2007 daudzums ir pieejams pārdošanai?",
    "ask.buy": "Kas mums jāiepērk atvērtajiem klientu pasūtījumiem?",
    "ask.unsold": "Kuras noliktavas preces šogad nav pārdotas?",
    "ask.documents": "Kuri nosūtīšanas dokumenti un saņemto preču dokumenti nav apstiprināti?",
    "ask.confirm": "Kāpēc nevaru apstiprināt nosūtīšanas dokumentu 176?",
    "ask.below_cost": "Kuriem artikuliem cena ir zemāka par pašizmaksu?",
    "ask.group.purchases": "Iepirkumi un maksājumi",
    "ask.pay": "Kuriem ienākošajiem rēķiniem apmaksas termiņš ir nākamnedēļ?",
    "ask.einvoices": "No kuriem saņemtajiem e-rēķiniem vēl nav izveidoti ienākošie rēķini?",
    "ask.payments": "Kuri neapmaksātie rēķini jau ir iekļauti neapstiprinātā ienākošajā vai izejošajā maksājumā?",
    "ask.group.books": "Grāmatvedība",
    "ask.trial": "Parādi iepriekšējā mēneša apgrozījuma bilanci.",
    "ask.ledger": "Kāpēc Neapmaksāto rēķinu žurnāla kopsumma nesakrīt ar kontroles konta atlikumu?",
    "ask.after_vat": "Kādi grāmatojumi attiecas uz novembri, bet ir veikti pēc PVN deklarācijas iesniegšanas?",
    "ask.accruals": "Kuras periodizācijas vēl nav iegrāmatotas, lai gan termiņš jau pienācis?",
    "ask.locked": "Kāpēc nevaru mainīt rēķinu 1023?",
    "ask.year": "Vai esam gatavi jaunajam gadam?",
    "ask.group.cards": "Artikuli un kontakti",
    "ask.items": "Kurās artikulu kartītēs trūkst datu vai atkārtojas svītru kods?",
    "ask.contacts": "Kuriem klientiem nav PVN reģistrācijas numura vai tas sakrīt ar cita klienta numuru?",
    "ask.group.files": "Faili",
    "ask.excel": "Iedod visus neapmaksātos pārdošanas rēķinus Excel failā.",
    "ask.pdf": "Saglabā pārdošanas rēķinu 728 kā PDF.",
    "ask.group.changes": "Izmaiņas programmā Excellent Books",
    "ask.changes_note": "Vispirms redzēsiet priekšskatījumu. Nekas netiek saglabāts, kamēr to neapstiprināt. To, vai izmaiņas ir atļautas, izvēlas persona, kas pievienoja Excellent Books.",
    "ask.order_from_quotation": "Izveido klienta pasūtījumu no piedāvājuma 322.",
    "ask.invoice": "Izveido klientam 1010 pārdošanas rēķinu: 3 stundas konsultāciju, 80 eiro stundā.",
    "ask.receive": "Pieņem noliktavā atlikušās preces no pasūtījuma piegādātājam 86.",
    "ask.price": "Nomaini artikula 2007 cenu uz 12,90.",
    "ask.group.help": "Kā lietot Excellent Books",
    "ask.credit": "Kā izveidot kredītrēķinu?",
    "ask.vat": "Kā slēgt PVN periodu?",
    "message.bill_exists": "Šim piegādātājam programmā Books jau ir ienākošais rēķins {invoice} ar numuru {number}. Ja uzņēmuma iestatījums nepieļauj numura atkārtošanos, Books otru rēķinu noraidīs.",
    "message.bill_contact": "Ienākošais rēķins {invoice} ar numuru {number} jau ir reģistrēts pie tā paša uzņēmuma kontakta {contact}.",
    "message.also_receipt": "Rēķins {invoice} jau ir iekļauts neapstiprinātā maksājumā {document} par summu {amount}.",
    "message.also_draft": "Ienākošais rēķins {invoice} jau ir iekļauts maksājuma uzdevuma melnrakstā {document} par summu {amount}.",
    "message.also_more": "Vēl šādu rindu: {n}.",
    "message.also_ordered": "Ienākošais rēķins {invoice} jau ir iekļauts bankai sagatavotā maksājuma uzdevumā {document} par summu {amount}. Maksājuma uzdevums vēl jāapstiprina.",
    "message.debt_closed": "Klients {customer} programmā Books ir slēgts. Books šo dokumentu noraidīs.",
    "message.payer_for": "Par klientu {customer} maksā {payer}.",
    "message.payer_direct": "Par klientu {customer} maksā {payer}, bet šis rēķins paliek klientam {customer}. Books to nepārnes uz maksātāju.",
    "message.payer_invoice": "Rēķina saņēmējs ir {payer}, kas maksā par klientu {customer}.",
    "message.hold_order": "Kontaktam {contact} programmā Books ir atzīme „Darījumi apturēti”. Books klienta pasūtījumu saglabās, bet neveidos no tā rēķinu, kamēr atzīme nebūs noņemta.",
    "message.hold_quotation": "Kontaktam {contact} programmā Books ir atzīme „Darījumi apturēti”. Books saglabās piedāvājumu. Ja no tā izveidos klienta pasūtījumu, Books neveidos no tā rēķinu, kamēr atzīme nebūs noņemta.",
    "message.hold_invoice": "Kontaktam {contact} programmā Books ir atzīme „Darījumi apturēti”. Books rēķinu saglabās, bet neļaus to apstiprināt, kamēr atzīme nebūs noņemta.",
    "message.hold_confirm": "Kontaktam {contact} programmā Books ir atzīme „Darījumi apturēti”. Books neļaus apstiprināt rēķinu, kamēr atzīme nebūs noņemta.",
    "message.hold_from_order": "Kontaktam {contact} programmā Books ir atzīme „Darījumi apturēti”. Books neveidos rēķinu no klienta pasūtījuma, kamēr atzīme nebūs noņemta, un nepaziņos iemeslu.",
    "message.hold_payer": "Par šo klientu maksā {contact}. Šim maksātājam programmā Books ir atzīme „Darījumi apturēti”. Pārbaudiet to, pirms apstiprināt rēķinu.",
    "message.debt_overdue_one": "Klients {customer}: 1 kavēts rēķins, {amount}, apmaksas termiņš bija {day}.",
    "message.debt_overdue": "Klients {customer}: kavēto rēķinu skaits – {count}, summa – {amount}, agrākais apmaksas termiņš bija {day}.",
    "message.debt_overdue_one_receipts": "Klients {customer}: 1 kavēts rēķins, {amount}, apmaksas termiņš bija {day}. No šīs summas {receipts} ir maksājumos, kurus neviens nav apstiprinājis.",
    "message.debt_overdue_receipts": "Klients {customer}: kavēto rēķinu skaits – {count}, summa – {amount}, agrākais apmaksas termiņš bija {day}. No šīs summas {receipts} ir maksājumos, kurus neviens nav apstiprinājis.",
    "message.debt_credits": "Klienta {customer} neizmantotie kredītrēķini: {amount}.",
    "message.debt_limit": "Klients {customer}: kredītlimits {limit}, saldo {balance}.",
    "message.debt_limit_with": "Klients {customer}: kredītlimits {limit}, saldo {balance}, kopā ar šo dokumentu {after}.",
    "message.debt_limit_order": "Klients {customer}: kredītlimits {limit}, saldo {balance}, kopā ar visu pasūtījumu {after}.",
    "message.debt_limit_overdue": "Klients {customer}: kredītlimits {limit}, kavētais saldo {balance}.",
    "message.debt_orders_in": "Saldo ietver arī vēl rēķinos neiekļautus pasūtījumus par summu {amount}.",
    "message.debt_orders_out": "Saldo neietver atvērtos pasūtījumus.",
    "message.debt_orders_part": "Daļēji rēķinos iekļautie pasūtījumi, kas nav ieskaitīti saldo: {n}.",
    "message.debt_limit_card": "Šis limits ir no kontakta kartītes. Limiti ar datumiem nav pārbaudīti.",
    "message.debt_limit_refuse": "Jūsu uzņēmuma iestatījuma dēļ Books noraida dokumentu, kas pārsniedz kredītlimitu.",
    "message.debt_limit_warn": "Jūsu uzņēmuma iestatījuma dēļ Books brīdina par dokumentu, kas pārsniedz kredītlimitu.",
    "message.debt_limit_any": "Saskaņā ar jūsu uzņēmuma noteikumu kredīts tiek apturēts, ja ir kaut viens kavēts rēķins.",
    "message.debt_note": "Pārdošanas brīdinājums klienta {customer} kartītē: „{note}”",
    "message.conversion_hold": "Books neizveidoja rēķinu. Kontaktam {contact} ir atzīme „Darījumi apturēti”. Books neveidos rēķinu no klienta pasūtījuma, kamēr atzīme nebūs noņemta.",
    "message.year_after": "Datumam {day} nav iestatīts finanšu gads (pēdējais beidzas {end}). Kamēr nepievienosiet finanšu gadu, Books šo darbību noraidīs.",
    "message.year_before": "Datumam {day} nav iestatīts finanšu gads (pirmais sākas {start}). Kamēr nepievienosiet finanšu gadu, Books šo darbību noraidīs.",
    "message.year_gap": "Datumam {day} nav iestatīts finanšu gads. Kamēr nepievienosiet finanšu gadu, Books šo darbību noraidīs.",
    "message.year_after_draft": "Datumam {day} nav iestatīts finanšu gads (pēdējais beidzas {end}). Books saglabās dokumentu, bet neļaus to apstiprināt, kamēr nepievienosiet finanšu gadu.",
    "message.year_before_draft": "Datumam {day} nav iestatīts finanšu gads (pirmais sākas {start}). Books saglabās dokumentu, bet neļaus to apstiprināt, kamēr nepievienosiet finanšu gadu.",
    "message.year_gap_draft": "Datumam {day} nav iestatīts finanšu gads. Books saglabās dokumentu, bet neļaus to apstiprināt, kamēr nepievienosiet finanšu gadu.",
    "message.invoice_send": "Ja jūsu uzņēmums e-rēķinus sūta automātiski, pēc apstiprināšanas Books nosūtīs klientam arī šo rēķinu. Nosūtīšanu nevar atsaukt.",
    "message.date_locked": "Programmā Books periods ir slēgts līdz {day} ieskaitot. Books var nepieņemt norādīto datumu.",
    "message.last_year": "Jūsu pēdējais finanšu gads beidzas {day}.",
    "message.series_end": "{name} numuru sērijas beidzas {day}: {ranges}.",
    "message.receipt_delivery": "Apstiprinot šo saņemto preču dokumentu, vienā neapstiprinātā nosūtīšanas dokumentā var mainīties arī citu artikulu daudzumi.",
    "message.receipt_deliveries": "Neapstiprināto nosūtīšanas dokumentu skaits ir {count}. Apstiprinot šo saņemto preču dokumentu, tajos var mainīties arī citu artikulu daudzumi.",
    "message.receipt_many": "Ir vairāk nekā 1 000 neapstiprinātu nosūtīšanas dokumentu. Apstiprinot šo saņemto preču dokumentu, tajos var mainīties arī citu artikulu daudzumi.",
    "series.IV": "Realizācijas rēķinu",
    "series.IVCash": "POS rēķinu",
    "series.IP": "Maksājumu",
    "series.VI": "Ienākošo rēķinu",
    "series.OP": "Maksājumu uzdevumu",
    "series.TR": "Grāmatojumu",
    "series.OR": "Klientu pasūtījumu",
    "series.QT": "Piedāvājumu",
    "series.PO": "Pasūtījumu",
    "series.PU": "Saņemto preču",
    "series.SH": "Nosūtīto preču",
    "series.SD": "Preču norakstīšanas",
    "series.StockMov": "Noliktavas kustības",
    "series.Ret": "Atgriezto preču",
    "series.RetPU": "Saņemto preču atgriešanas",
    "series.StockTake": "Inventarizācijas",
    "series.Exp": "Avansa norēķinu",
    "series.CO": "Līgumu",
    "series.CLIn": "Kases ieņēmumu",
    "series.CLOut": "Kases izdevumu",
    "series.Prod": "Ražojumu",
    "series.SVO": "Servisa pasūtījumu",
    "series.WO": "Darba uzdevumu",
    "series.PR": "Projektu",
    "cmp.order.title": "Klienta pasūtījuma statuss",
    "cmp.order.question": "Kurā posmā pasūtījums ir iestrēdzis? Kuri pasūtījumi kavējas? Kāds ir atvērto pasūtījumu statuss?",
    "cmp.order.spec.order": "Viena klienta pasūtījuma numurs bez citām izvēlēm",
    "cmp.order.spec.customer": "Klienta kods pārskatam",
    "cmp.order.spec.late": "Pārskatā rādīt tikai kavētos pasūtījumus",
    "cmp.order.combine": "Norādiet tikai pasūtījuma numuru. Parametrus customer un late lietojiet tikai pārskatam.",
    "cmp.order.number": "Norādiet viena klienta pasūtījuma numuru.",
    "cmp.order.code": "Norādiet viena klienta kodu.",
    "cmp.order.boolean": "Laukā late norādiet yes vai no.",
    "cmp.order.no_sum": "Šeit nevar saskaitīt dažādu artikulu daudzumus.",
    "cmp.order.missing": "Klienta pasūtījums {n} nav atrasts.",
    "cmp.order.narrow": "Pieprasiet viena klienta pasūtījumus.",
    "cmp.order.unread": "Neizdevās nolasīt: {reg}.",
    "cmp.order.item": "Artikuls",
    "cmp.order.name": "Nosaukums",
    "cmp.order.ordered": "Pasūtīts",
    "cmp.order.on": "Nosūtīšanas dokumentos",
    "cmp.order.delivered": "Nosūtīts",
    "cmp.order.invoiced": "Iekļauts rēķinos",
    "cmp.order.left": "Vēl jānosūta",
    "cmp.order.order": "Klienta pasūtījums",
    "cmp.order.customer": "Klients",
    "cmp.order.date": "Pasūtījuma datums",
    "cmp.order.plan": "Plānotais nosūtīšanas datums",
    "cmp.order.stage": "Statuss",
    "cmp.order.days": "Kavējums (dienās)",
    "cmp.order.closed": "Slēgts",
    "cmp.order.empty": "Nav rindu ar pozitīvu daudzumu",
    "cmp.order.none": "Nav izveidots nosūtīšanas dokuments",
    "cmp.order.pending": "Nosūtīšanas dokuments nav apstiprināts",
    "cmp.order.partial": "Nosūtīts daļēji",
    "cmp.order.full": "Vairs nekas nav jānosūta",
    "cmp.order.unbilled.one": "Vairs nekas nav jānosūta, bet rēķinos nav iekļauts viss daudzums (pasūtījumu skaits: {count})",
    "cmp.order.unbilled.few": "Vairs nekas nav jānosūta, bet rēķinos nav iekļauts viss daudzums (pasūtījumu skaits: {count})",
    "cmp.order.unbilled.many": "Vairs nekas nav jānosūta, bet rēķinos nav iekļauts viss daudzums (pasūtījumu skaits: {count})",
    "cmp.order.done": "Pabeigts",
    "cmp.order.unknown": "Nosūtīšanas statuss nav zināms",
    "cmp.order.zero": "Rēķinos nekas nav iekļauts",
    "cmp.order.zero_quantity": "Rēķinos iekļautais daudzums ir 0",
    "cmp.order.credit_possible": "Kredītrēķins, iespējams, ir samazinājis rēķinos iekļauto daudzumu.",
    "cmp.order.open_one": "Lai noskaidrotu iemeslu, atveriet vienu pasūtījumu.",
    "cmp.order.some": "Rēķinos iekļauta daļa daudzuma",
    "cmp.order.all": "Rēķinos iekļauts viss daudzums",
    "cmp.order.start.closed": "Klienta pasūtījums {n} ir slēgts. No slēgta pasūtījuma Books neveido nosūtīšanas dokumentu.",
    "cmp.order.group": "Maksātāja kontakta kartītē ir atzīme „Tikai apvien. rēķ.”. Books no šī pasūtījuma rēķinu neveido un iemeslu nenorāda. Izmantojiet apkalpošanas funkciju „Veidot apvienoto rēķinu”.",
    "cmp.order.project": "Pasūtījums pieder projektam {code}. Books no pasūtījuma rēķinu neveido. Izveidojiet rēķinu no projekta.",
    "cmp.order.onhold": "Darījumi ar klientu vai maksātāju ir apturēti. Books no šī pasūtījuma rēķinu neveido un iemeslu nenorāda.",
    "cmp.order.still": "Rēķinu no tā joprojām var izveidot.",
    "cmp.order.start.empty": "Pasūtījumā {n} nav nevienas rindas, kurā daudzums būtu lielāks par 0.",
    "cmp.order.start.none": "Pasūtījumam {n} nav izveidots nosūtīšanas dokuments. Vēl jānosūta: {left} ({rows}).",
    "cmp.order.waiting": "Pasūtījums {n}. Vēl jānosūta: {left} ({rows}).",
    "cmp.order.start.partial": "Pasūtīts: {q}. Nosūtīts: {done}. Vēl jānosūta: {left} ({rows}).",
    "cmp.order.back": "Atgriezto preču dokuments {numbers}: atgriezts {qty}. Pasūtīts: {q}. Nosūtīts: {done}. Vēl jānosūta: {left} ({rows}).",
    "cmp.order.returns": "Atgriezto preču dokumenti {numbers}: atgriezts {qty}. Pasūtīts: {q}. Nosūtīts: {done}. Vēl jānosūta: {left} ({rows}).",
    "cmp.order.start.zero": "Vairs nekas nav jānosūta. Rēķins nav izveidots.",
    "cmp.order.start.some": "Vairs nekas nav jānosūta. Pasūtīts: {q}. Rēķinos iekļauts: {inv}.",
    "cmp.order.start.all": "Pasūtījumam {n} vairs nekas nav ne jānosūta, ne jāiekļauj rēķinā.",
    "cmp.order.start.confirm": "Vairs nekas nav ne jānosūta, ne jāiekļauj rēķinā. {invoices}",
    "cmp.order.hold": "Šī pasūtījuma daudzums neapstiprinātajos nosūtīšanas dokumentos: {held}.",
    "cmp.order.step.none": "Nākamais solis: izveidojiet nosūtīšanas dokumentu.",
    "cmp.order.step.pending": "Nākamais solis: nosūtīšanas dokumentu apstiprināšana.",
    "cmp.order.step.partial": "Nākamais solis: izveidojiet nosūtīšanas dokumentu atlikušajam daudzumam.",
    "cmp.order.step.zero": "Nākamais solis: izrakstiet rēķinu.",
    "cmp.order.step.some": "Nākamais solis: izrakstiet rēķinu par atlikušo daudzumu.",
    "cmp.order.step.confirm": "Nākamais solis: rēķinu apstiprināšana.",
    "cmp.order.check_returns": "Šajā sarakstā netiek pārbaudīti atgriezto preču dokumenti. Lai tos skatītu, atveriet vienu klienta pasūtījumu.",
    "cmp.order.ahead.one": "Rēķinos iekļauts, bet vēl nav nosūtīts: {qty}.",
    "cmp.order.ahead.few": "Rēķinos iekļauts, bet vēl nav nosūtīts: {qty}.",
    "cmp.order.ahead.many": "Rēķinos iekļauts, bet vēl nav nosūtīts: {qty}.",
    "cmp.order.link": "Nosūtīšanas dokuments {n} ir saistīts ar pasūtījumu. Tajā nav iekļauts daudzums no pasūtījuma rindām, kurās vēl ir nenosūtītas preces.",
    "cmp.order.links": "Nosūtīšanas dokumenti {n} ir saistīti ar pasūtījumu. Tajos nav iekļauts daudzums no pasūtījuma rindām, kurās vēl ir nenosūtītas preces.",
    "cmp.order.advance": "Priekšapmaksas rēķins {n} ir saistīts ar pasūtījumu. To neņem vērā, aprēķinot rēķinos iekļauto daudzumu.",
    "cmp.order.collective": "Rēķins {n} ir apvienotais rēķins. Tajā iekļauts arī pasūtījums {others}.",
    "cmp.order.collective_many": "Apvienotajā rēķinā {n} iekļauti arī pasūtījumi {others}.",
    "cmp.order.credited": "Rēķins {n} (kredītrēķins {credit}). Pasūtījumā redzams rēķinos iekļautais daudzums, neņemot vērā kredītrēķinu.",
    "cmp.order.credit_link": "Rēķins {n} (kredītrēķins {credit}).",
    "cmp.order.absent": "Pasūtījumā norādīts, ka rēķinos iekļauts daudzums {qty}. Rēķins ar šī pasūtījuma numuru nav atrasts.",
    "cmp.order.planned_text": "Plānotā nosūtīšana: {text}.",
    "cmp.order.no_late": "Books šeit glabā plānotos nosūtīšanas datumus kā tekstu, tāpēc nevar parādīt kavēto pasūtījumu sarakstu.",
    "cmp.order.drift": "Pasūtījuma daudzumi nesakrīt ar daudzumiem dokumentos. Iepriekš norādītais statuss balstās uz pasūtījuma daudzumiem. Pārbaudiet rindas ({rows}) un apkalpošanas funkciju “Atjaunināt klientu pasūtījumus”.",
    "cmp.order.delivery": "Nosūtītās preces",
    "cmp.order.invoice": "Rēķins",
    "cmp.order.cash": "Skaidras naudas rēķins",
    "cmp.order.prepay": "Priekšapmaksas rēķins",
    "cmp.order.credit": "Kredītrēķins",
    "cmp.order.interest": "Soda naudas rēķins",
    "cmp.order.other": "Dokuments",
    "cmp.order.return": "Atgrieztās preces",
    "cmp.order.ok": "apstiprināts",
    "cmp.order.draft": "nav apstiprināts",
    "cmp.order.document": "{kind} {number}, dokuments {state}",
    "cmp.order.rows.one": "{count} rinda",
    "cmp.order.rows.few": "{count} rindas",
    "cmp.order.rows.many": "rindu skaits: {count}",
    "cmp.order.hold.one": "Apstiprinājumu gaidošie nosūtīšanas dokumenti: {numbers}. Nosūtīšanai paredzētais daudzums: {held}.",
    "cmp.order.hold.few": "Apstiprinājumu gaidošie nosūtīšanas dokumenti: {numbers}. Nosūtīšanai paredzētais daudzums: {held}.",
    "cmp.order.hold.many": "Apstiprinājumu gaidošie nosūtīšanas dokumenti: {numbers}. Nosūtīšanai paredzētais daudzums: {held}.",
    "cmp.order.draft.one": "Neapstiprinātie rēķini: {numbers}.",
    "cmp.order.draft.few": "Neapstiprinātie rēķini: {numbers}.",
    "cmp.order.draft.many": "Neapstiprinātie rēķini: {numbers}.",
    "cmp.order.over.one": "{count} rindā nosūtīts vai rēķinos iekļauts vairāk, nekā pasūtīts.",
    "cmp.order.over.few": "{count} rindās nosūtīts vai rēķinos iekļauts vairāk, nekā pasūtīts.",
    "cmp.order.over.many": "To rindu skaits, kurās nosūtīts vai rēķinos iekļauts vairāk, nekā pasūtīts: {count}.",
    "cmp.order.late.one": "Plānotais nosūtīšanas datums bija {day}. Kavējums: {count} diena.",
    "cmp.order.late.few": "Plānotais nosūtīšanas datums bija {day}. Kavējums: {count} dienas.",
    "cmp.order.late.many": "Plānotais nosūtīšanas datums bija {day}. Kavēto dienu skaits: {count}.",
    "cmp.order.excluded.one": "Vēl {count} dokuments ar šo pasūtījuma numuru nav ieskaitīts, jo tas ir anulēts vai neatbilst pasūtījumam.",
    "cmp.order.excluded.few": "Vēl {count} dokumenti ar šo pasūtījuma numuru nav ieskaitīti, jo tie ir anulēti vai neatbilst pasūtījumam.",
    "cmp.order.excluded.many": "Citi dokumenti ar šo pasūtījuma numuru, kas nav ieskaitīti, jo ir anulēti vai neatbilst pasūtījumam: {count}.",
    "cmp.order.more.one": "un vēl {count}",
    "cmp.order.more.few": "un vēl {count}",
    "cmp.order.more.many": "un vēl {count}",
    "cmp.order.open.one": "Programmā Books kā atvērts atzīmēts {count} klienta pasūtījums.",
    "cmp.order.open.few": "Programmā Books kā atvērti atzīmēti {count} klientu pasūtījumi.",
    "cmp.order.open.many": "Klientu pasūtījumi, kurus Books atzīmē kā atvērtus: {count}.",
    "cmp.order.past.one": "{count} pasūtījumam plānotais nosūtīšanas datums ir pagājis",
    "cmp.order.past.few": "{count} pasūtījumiem plānotais nosūtīšanas datums ir pagājis",
    "cmp.order.past.many": "to pasūtījumu skaits, kuriem plānotais nosūtīšanas datums ir pagājis: {count}",
    "cmp.order.undated.one": "{count} pasūtījumam nav plānotā nosūtīšanas datuma",
    "cmp.order.undated.few": "{count} pasūtījumiem nav plānotā nosūtīšanas datuma",
    "cmp.order.undated.many": "pasūtījumu skaits bez plānotā nosūtīšanas datuma: {count}",
    "cmp.order.old.one": "Vairāk nekā 30 dienas veci pasūtījumi bez plānotā nosūtīšanas datuma: {count}.",
    "cmp.order.old.few": "Vairāk nekā 30 dienas veci pasūtījumi bez plānotā nosūtīšanas datuma: {count}.",
    "cmp.order.old.many": "Vairāk nekā 30 dienas veci pasūtījumi bez plānotā nosūtīšanas datuma: {count}.",
    "cmp.order.text.one": "{count} pasūtījumā plānotā nosūtīšana norādīta kā teksts.",
    "cmp.order.text.few": "{count} pasūtījumos plānotā nosūtīšana norādīta kā teksts.",
    "cmp.order.text.many": "To pasūtījumu skaits, kuros plānotā nosūtīšana norādīta kā teksts: {count}.",
    "cmp.goods.title": "Viena artikula atlikums noliktavā",
    "cmp.goods.question": "Kāds ir šī artikula atlikums noliktavā? Kāds daudzums ir brīvs un cik ir pasūtīts? Kur palika krājumi?",
    "cmp.goods.waiting": "Neapstiprinātie noliktavas dokumenti",
    "cmp.goods.held": "Kuri noliktavas dokumenti nav apstiprināti, un kādi daudzumi tajos norādīti?",
    "cmp.goods.item": "Artikula kods",
    "cmp.goods.warehouse": "Noliktava",
    "cmp.goods.history": "Rādīt vēsturi (yes/no)",
    "cmp.goods.kind": "Dokumenta veids",
    "cmp.goods.bad": "Laukā “{field}” ievadiet kodu.",
    "cmp.goods.choose": "Laukā {field} izvēlieties vienu no šīm vērtībām: {choices}.",
    "cmp.goods.unknown": "Artikuls nav atrasts. Ar rīku find_records reģistrā INVc atrodiet kodu pēc nosaukuma.",
    "cmp.goods.stock": "Atlikums noliktavā",
    "cmp.goods.deliveries": "Neapstiprinātos nosūtīšanas dokumentos",
    "cmp.goods.reserved": "Rezervēts",
    "cmp.goods.free": "Brīvs",
    "cmp.goods.sales": "Klientu pasūtījumos",
    "cmp.goods.purchases": "Pasūtījumos piegādātājiem",
    "cmp.goods.total": "Kopā",
    "cmp.goods.date": "Datums",
    "cmp.goods.document": "Dokuments",
    "cmp.goods.number": "Numurs",
    "cmp.goods.in": "Uz noliktavu",
    "cmp.goods.out": "No noliktavas",
    "cmp.goods.days": "Dienas",
    "cmp.goods.rows": "Rindas",
    "cmp.goods.contents": "Artikuli un daudzumi",
    "cmp.goods.effect": "Ietekme",
    "cmp.goods.no_sum": "Noliktavu tabulā jau ir kopsummas. Izmantojiet daudzumu ailē “Brīvs”.",
    "cmp.goods.unread": "Neizdevās nolasīt datus: {name} ({reg}).",
    "cmp.goods.none": "Programmā Books nav noliktavas ierakstu par artikulu {code}.",
    "cmp.goods.empty": "Noliktavā {wh} nav krājumu uzskaites ierakstu.",
    "cmp.goods.0": "vienkāršs artikuls",
    "cmp.goods.2": "strukturētais artikuls",
    "cmp.goods.3": "pakalpojums",
    "cmp.goods.nonstock": "{code} ir {kind}. Books šim artikulam neveic krājumu uzskaiti.",
    "cmp.goods.single": "noliktavā {wh} ir {q}",
    "cmp.goods.multiple": "kopā noliktavās ir {q}.",
    "cmp.goods.place": "{wh}: noliktavā ir {q}",
    "cmp.goods.all": ", viss daudzums ir iekļauts neapstiprinātos nosūtīšanas dokumentos, tāpēc brīvais daudzums ir 0",
    "cmp.goods.on_delivery": ", neapstiprinātos nosūtīšanas dokumentos {q}",
    "cmp.goods.set_aside": ", rezervēts {q}",
    "cmp.goods.available": ", brīvais daudzums {q}",
    "cmp.goods.short": "Noliktavā {wh} trūkst {q}.",
    "cmp.goods.formula": "Lai iegūtu brīvo daudzumu, no atlikuma noliktavā atskaita neapstiprinātajos nosūtīšanas dokumentos norādīto daudzumu un rezervēto daudzumu. Ja rezervētais daudzums jau ir iekļauts nosūtīšanas dokumentā, to atskaita tikai vienreiz. Brīvo daudzumu aprēķina savienojums. Programmā Books šāda rādītāja nav.",
    "cmp.goods.shipments": "Neapstiprinātie nosūtīšanas dokumenti: {items}.",
    "cmp.goods.delivery": "{n} ({date}daudzums: {q})",
    "cmp.goods.zero": "Nosūtīšanas dokumentā {n} šī artikula daudzums pašlaik ir 0.",
    "cmp.goods.orders": "Vēl jānosūta pēc klientu pasūtījumiem: {items}.",
    "cmp.goods.sale": "{n} ({date}{left} no {q}{detail})",
    "cmp.goods.on_draft": ", neapstiprinātā nosūtīšanas dokumentā {q}",
    "cmp.goods.purchase": "Pasūtījums piegādātājam Nr. {n}{date}: vēl jāsaņem {q}",
    "cmp.goods.list_date": "{day}, ",
    "cmp.goods.dated": " ({day})",
    "cmp.goods.planned": ", plānots: {day}",
    "cmp.goods.unconfirmed": ", pasūtījums nav apstiprināts",
    "cmp.goods.undated": ". Plānotais datums nav norādīts, tāpēc no Books datiem nevar noteikt, kad preces pienāks",
    "cmp.goods.reservation": "Rezervācija {n} noliktavā {wh}: {q}",
    "cmp.goods.pending": "Neapstiprinātie dokumenti: {items}.",
    "cmp.goods.transfer": "{q} no noliktavas {wh} uz noliktavu {to}",
    "cmp.goods.more": "(nav parādīts: {n})",
    "cmp.goods.negative": "Noliktavā {wh} atlikums ir negatīvs: {q}.",
    "cmp.goods.closed.one": "Artikula kartīte ir slēgta, bet atlikums noliktavā joprojām ir {q}.",
    "cmp.goods.closed.few": "Artikula kartīte ir slēgta, bet atlikums noliktavā joprojām ir {q}.",
    "cmp.goods.closed.many": "Artikula kartīte ir slēgta, bet atlikums noliktavā joprojām ir {q}.",
    "cmp.goods.varieties": "Šim artikulam ir varianti. Šajos daudzumos nav iekļauti artikula variantu pasūtījumos un nosūtīšanas dokumentos norādītie daudzumi.",
    "cmp.goods.rewrite": "Apstiprinot saņemto preču dokumentu, Books pārrēķina daudzumus neapstiprinātajos nosūtīšanas dokumentos. Nosūtīšanas dokumentā daudzums ir mazāks nekā attiecīgajā pasūtījuma rindā.",
    "cmp.goods.numbers": "Noliktavā esošo preču sērijas vai partijas numuri",
    "cmp.goods.second": "Otrajā mērvienībā Books rāda {b} {unit2}",
    "cmp.goods.history_name": "Artikula vēsture",
    "cmp.goods.long": "Artikula vēsture ir gara. Parādīti tikai pēdējie {months} mēneši. Atlikums noliktavā nav salīdzināts ar vēstures datiem.",
    "cmp.goods.mismatch": "Noliktavā {wh} Books rāda atlikumu {a}, bet pēc krājumu kustības datiem atlikums ir {h}. No datiem nevar noteikt, kurš atlikums ir pareizs. Lūdziet konsultantu to pārbaudīt.",
    "cmp.goods.no_receipt": "Artikula vēsturē nav neviena apstiprināta saņemto preču dokumenta.",
    "cmp.goods.invoice": "Pats rēķins {n} samazināja atlikumu noliktavā par {q}.",
    "cmp.goods.invoice_in": "Rēķins {n} palielināja atlikumu noliktavā par {q}.",
    "cmp.goods.counted": "Inventarizācijā saskaitīts: {q}",
    "cmp.goods.stocktake": "inventarizācija {n}, saskaitīts {q}",
    "cmp.goods.count": "Inventarizācijā preces saskaita. Pats inventarizācijas dokuments atlikumu noliktavā nemaina.",
    "cmp.goods.movements": "Krājumu kustība līdz šim: {items}.",
    "cmp.goods.window": "Krājumu kustība pēdējos {months} mēnešos: {items}.",
    "cmp.goods.latest": "Jaunākie ieraksti: {items}.",
    "cmp.goods.both": "{a} uz noliktavu un {b} no noliktavas",
    "cmp.goods.SHVc.plural": "nosūtīšanas dokumenti",
    "cmp.goods.PUVc.plural": "saņemto preču dokumenti",
    "cmp.goods.StockMovVc.plural": "noliktavas kustības dokumenti",
    "cmp.goods.SDVc.plural": "preču norakstīšanas dokumenti",
    "cmp.goods.RetVc.short": "klienta atgriezto preču dokuments",
    "cmp.goods.RetPUVc.short": "saņemto preču atgriešanas dokuments",
    "cmp.goods.RetVc.plural": "klientu atgriezto preču dokumenti",
    "cmp.goods.RetPUVc.plural": "saņemto preču atgriešanas dokumenti",
    "cmp.goods.IVVc.plural": "rēķini",
    "cmp.goods.SRVc.plural": "preču pārvērtēšanas dokumenti",
    "cmp.goods.ProdVc.plural": "ražojumi",
    "cmp.goods.ProdOperationVc.plural": "ražošanas darbības",
    "cmp.goods.IVCashVc.plural": "POS rēķini",
    "cmp.goods.SHVc": "Nosūtīšanas dokuments",
    "cmp.goods.PUVc": "Saņemto preču dokuments",
    "cmp.goods.StockMovVc": "Noliktavas kustība",
    "cmp.goods.SDVc": "Preču norakstīšana",
    "cmp.goods.RetVc": "Klienta atgrieztās preces",
    "cmp.goods.RetPUVc": "Saņemto preču atgriešana piegādātājam",
    "cmp.goods.StockTakeVc": "Inventarizācija",
    "cmp.goods.IVVc": "Rēķins",
    "cmp.goods.SRVc": "Preču pārvērtēšana",
    "cmp.goods.ProdVc": "Ražojums",
    "cmp.goods.ProdOperationVc": "Ražošanas darbība",
    "cmp.goods.IVCashVc": "POS rēķins",
    "cmp.goods.hold.SHVc": "pēc apstiprināšanas daudzumu atskaita no atlikuma noliktavā",
    "cmp.goods.hold.PUVc": "preces vēl nav pieņemtas noliktavā",
    "cmp.goods.hold.StockMovVc": "preces vēl nav saņemtas",
    "cmp.goods.hold.SDVc": "preces vēl nav norakstītas",
    "cmp.goods.hold.RetVc": "preces vēl nav pieņemtas atpakaļ noliktavā",
    "cmp.goods.hold.RetPUVc": "preces vēl nav izsniegtas no noliktavas",
    "cmp.goods.hold.StockTakeVc": "preču skaitīšana, atlikums nemainās",
    "cmp.goods.header.one": "Nav apstiprināts {count} noliktavas dokuments",
    "cmp.goods.header.few": "Nav apstiprināti {count} noliktavas dokumenti",
    "cmp.goods.header.many": "Neapstiprinātie noliktavas dokumenti – {count}",
    "cmp.goods.SHVc.one": "{count} nosūtīšanas dokuments",
    "cmp.goods.SHVc.few": "{count} nosūtīšanas dokumenti",
    "cmp.goods.SHVc.many": "nosūtīšanas dokumenti – {count}",
    "cmp.goods.PUVc.one": "{count} saņemto preču dokuments",
    "cmp.goods.PUVc.few": "{count} saņemto preču dokumenti",
    "cmp.goods.PUVc.many": "saņemto preču dokumenti – {count}",
    "cmp.goods.StockMovVc.one": "{count} noliktavas kustības dokuments",
    "cmp.goods.StockMovVc.few": "{count} noliktavas kustības dokumenti",
    "cmp.goods.StockMovVc.many": "noliktavas kustības dokumenti – {count}",
    "cmp.goods.SDVc.one": "{count} preču norakstīšanas dokuments",
    "cmp.goods.SDVc.few": "{count} preču norakstīšanas dokumenti",
    "cmp.goods.SDVc.many": "preču norakstīšanas dokumenti – {count}",
    "cmp.goods.RetVc.one": "{count} klienta atgriezto preču dokuments",
    "cmp.goods.RetVc.few": "{count} klientu atgriezto preču dokumenti",
    "cmp.goods.RetVc.many": "klientu atgriezto preču dokumenti – {count}",
    "cmp.goods.RetPUVc.one": "{count} saņemto preču atgriešanas dokuments",
    "cmp.goods.RetPUVc.few": "{count} saņemto preču atgriešanas dokumenti",
    "cmp.goods.RetPUVc.many": "saņemto preču atgriešanas dokumenti – {count}",
    "cmp.goods.StockTakeVc.one": "{count} inventarizācijas dokuments",
    "cmp.goods.StockTakeVc.few": "{count} inventarizācijas dokumenti",
    "cmp.goods.StockTakeVc.many": "inventarizācijas dokumenti – {count}",
    "cmp.goods.promised": "Nosūtīšanas dokumentos norādītie daudzumi nav brīvi: {items}. Apstiprinot nosūtīšanas dokumentu, Books no atlikuma noliktavā atskaita tajā norādītos noliktavas artikulu daudzumus.",
    "cmp.goods.oldest": "senākais dokuments: {day}",
    "cmp.goods.partial": "Nepilns saraksts.",
    "cmp.goods.wait": "Dokumentu var apzināti atstāt neapstiprinātu, piemēram, līdz būs zināmas cenas.",
    "cmp.year.menu.maintenance": "Atjaunot iestatījumus kompānijās",
    "cmp.year.menu.years": "Finanšu gadi",
    "cmp.year.menu.locking": "Slēgšana",
    "cmp.year.menu.series": "Numuru sērijas -",
    "cmp.year.title": "Gatavība jaunajam gadam",
    "cmp.year.question": "Vai esam gatavi jaunajam gadam?",
    "cmp.year.date": "Datums",
    "cmp.year.bad_date": "Ievadiet jaunā finanšu gada datumu formātā YYYY-MM-DD.",
    "cmp.year.what": "Pārbaudes objekts",
    "cmp.year.state": "Statuss",
    "cmp.year.detail": "Skaidrojums",
    "cmp.year.action": "Kas jādara",
    "cmp.year.missing": "trūkst",
    "cmp.year.overlaps": "pārklājas",
    "cmp.year.ends": "beidzas",
    "cmp.year.partly": "daļēji",
    "cmp.year.blocks": "bloķē",
    "cmp.year.check": "pārbaudiet",
    "cmp.year.ok": "kārtībā",
    "cmp.year.info": "informācijai",
    "cmp.year.ready": "Pēc pārbaudes rezultātiem viss ir gatavs jaunajam gadam, kas sākas {day}.",
    "cmp.year.partial": "Pārbaudītajā daļā datumam {day} nekas netrūkst. Nepārbaudīto skaits: {number}.",
    "cmp.year.todo.one": "Gadam, kas sākas {day}, vēl neesam gatavi. Atlicis {count} uzdevums.",
    "cmp.year.todo.few": "Gadam, kas sākas {day}, vēl neesam gatavi. Atlikuši {count} uzdevumi.",
    "cmp.year.todo.many": "Gadam, kas sākas {day}, vēl neesam gatavi. Atlikušo uzdevumu skaits: {count}.",
    "cmp.year.unknown": "Neizdevās atrast finanšu gada sākuma datumu.",
    "cmp.year.unread": "Neizdevās pārbaudīt: {name} ({reg}).",
    "cmp.year.manual": "Pārbaudiet programmā Books.",
    "cmp.year.fiscal": "Finanšu gads",
    "cmp.year.absent": "Datumam {day} nav finanšu gada.",
    "cmp.year.current": "Finanšu gads sākās {day}, bet programmā Books tā nav.",
    "cmp.year.none_set": "Programmā Books nav iestatīts neviens finanšu gads.",
    "cmp.year.gap": "Starp finanšu gadiem ir pārtraukums.",
    "cmp.year.overlap": "Finanšu gadi pārklājas.",
    "cmp.year.confirm": "Programmā Books nevar apstiprināt šī gada dokumentus.",
    "cmp.year.dates": "Pārbaudiet datumus iestatījumā {years}.",
    "cmp.year.add": "Pievienojiet gadu iestatījumā {years}.",
    "cmp.year.series": "Numuru sērijas",
    "cmp.year.none": "Neviena numuru sērija nebeidzas. Nekas nav jāpievieno.",
    "cmp.year.continue": "Spēkā esošo numuru sēriju skaits {before}: {old}, {day}: {new}.",
    "cmp.year.until": "Derīguma termiņš beidzas {day}: {ranges}.",
    "cmp.year.extend": "Pievienojiet jaunā gada numuru sēriju.",
    "cmp.year.extend_many": "Pievienojiet trūkstošās numuru sērijas manuāli.",
    "cmp.year.vat": "PVN kodi",
    "cmp.year.valid.one": "Pārbaudīts {count} PVN kods. Derīguma termiņš nebeidzas.",
    "cmp.year.valid.few": "Pārbaudīti {count} PVN kodi. Nevienam derīguma termiņš nebeidzas.",
    "cmp.year.valid.many": "Pārbaudīto PVN kodu skaits: {count}. Nevienam derīguma termiņš nebeidzas.",
    "cmp.year.successor": "Pārbaudiet, kurus kodus lietot turpmāk.",
    "cmp.year.lock": "Slēgts līdz {day} ieskaitot.",
    "cmp.year.blocked": "Books nepieņem dokumentus, kuru datums ir {day} vai agrāks.",
    "cmp.year.forward": "Konsultējieties ar grāmatvedi. Datumu var mainīt tikai uz vēlāku.",
    "cmp.year.unlocked": "Neviens mēnesis nav slēgts.",
    "cmp.year.documents": "Apstiprināti: {yes}, neapstiprināti: {no}. {samples}",
    "cmp.year.wait": "Jāgaida, līdz tiks pievienots finanšu gads.",
    "cmp.year.steps": "Sistēma > Funkcijas > Apkalpošana > “{maintenance}” pievieno gadu un numuru sērijas. Lai gadu pievienotu manuāli, atveriet Finanses > Iestatījumi > {years}. Ja reģistrā ir vairākas numuru sērijas, pievienojiet tās manuāli. Ar šo savienojumu nevar mainīt iestatījumus.",
    "cmp.year.bank": "Ja izmantojat savienojumu ar banku, e-rēķinus vai citu pieslēgtu sistēmu, pievienojiet jauno gadu, pirms beidzas vecais.",
    "cmp.year.scope": "Nepārbaudīju numuru sērijas personas kartītē, iestatījumu „Numuru sērijas pēc noklusējuma”, priekšapmaksas iestatījumu, atskaišu periodus, peļņas vai zaudējumu kontu, kā arī algu uzskaites iestatījumus un numuru sērijas. Skatiet pamācību igauņu valodā – {link}",
    "cmp.year.IVCash": "POS rēķini",
    "cmp.year.SD": "preču norakstīšana",
    "cmp.year.StockMov": "nolikt. kustība",
    "cmp.year.Ret": "atgrieztās preces",
    "cmp.year.RetPU": "saņemto preču atgr.",
    "cmp.year.StockTake": "inventarizācija",
    "cmp.year.CO": "līgumi",
    "cmp.year.CLIn": "kases ieņēmumi",
    "cmp.year.CLOut": "kases izdevumi",
    "cmp.year.Prod": "ražojumi",
    "cmp.year.SVO": "servisa pasūtījumi",
    "cmp.year.WO": "darba uzdevumi",
    "cmp.year.PR": "projekti",
    "cmp.year.rate": "Valūtas kurss {day}, {code}",
    "cmp.year.rate_ok": "OK",
    "cmp.year.rate_count": "Ievadīto valūtu kursu skaits ({day}): {n} no {total}.",
    "cmp.year.not_yet": "vēl nav ievadīts",
    "cmp.year.rate_action": "Ievadiet kursus sadaļā Sistēma > Reģistri > Valūtu kursi.",
    "cmp.year.rate_note": "Ja šim datumam kursa nav, Books izmanto pēdējo iepriekšējo kursu un parasti par to nebrīdina. Pārbaudu datumus un kursu izmaiņas. Pārbaudē neiekļauju piegādātāju priekšapmaksas un kontus, kuru kartītē nav norādīta valūta. {link}",
    "cmp.year.rate_unread": "Neizdevās pārbaudīt: {name}.",
    "cmp.year.sales": "Neapmaksātie pārdošanas rēķini",
    "cmp.year.purchases": "Neapmaksātie ienākošie rēķini",
    "cmp.year.prepayments": "Klientu priekšapmaksas",
    "cmp.year.accounts": "Valūtu konti",
    "cmp.year.base": "bāzes valūtas",
    "cmp.year.base_rates": "Bāzes valūtu kursi",
    "cmp.year.rates": "valūtu kursi",
    "cmp.year.base_action": "Pārbaudiet bāzes valūtu savstarpējo kursu programmā Books.",
    "cmp.year.age.one": "{count} dienu agrāk",
    "cmp.year.age.few": "{count} dienas agrāk",
    "cmp.year.age.many": "{count} dienas agrāk",
    "cmp.year.no_rate": "Līdz šim datumam neatradu nevienu kursu",
    "cmp.year.jump": "Kurss mainījās vairāk nekā par 8%",
    "cmp.year.old": "Gada beigās kurss bija vairāk nekā nedēļu vecs",
    "cmp.accrual.title": "Termiņā neiegrāmatotās periodizācijas",
    "cmp.accrual.question": "Kuras periodizācijas rindas vēl nav iegrāmatotas, lai gan termiņš jau pienācis?",
    "cmp.accrual.spec.date": "Termiņš līdz šim datumam ieskaitot (pēc noklusējuma vakar)",
    "cmp.accrual.spec.from": "Simulāciju sākuma datums",
    "cmp.accrual.simulation": "Simulācija",
    "cmp.accrual.origin": "Attaisnojuma dokuments",
    "cmp.accrual.due": "Termiņš",
    "cmp.accrual.amount": "Summa",
    "cmp.accrual.note": "Piezīme",
    "cmp.accrual.as_of": "Līdz {day} neiegrāmatotās periodizācijas",
    "cmp.accrual.bad": "Izmantojiet formātu YYYY-MM-DD. Sākuma datums nedrīkst būt vēlāks par šodienu vai termiņu, ja tas ir agrāks.",
    "cmp.accrual.years": "Neatradu iepriekšējo finanšu gadu. Norādiet simulāciju sākuma datumu.",
    "cmp.accrual.unread": "Neizdevās pārbaudīt: {name}.",
    "cmp.accrual.simulations": "simulāciju grāmatojumi (var nolasīt ne vairāk kā 5000 simulāciju)",
    "cmp.accrual.older": "agrāko simulāciju skaits",
    "cmp.accrual.locks": "grāmatojumu slēgšana",
    "cmp.accrual.purchase": "Ienākošais rēķins",
    "cmp.accrual.sales": "Pārdošanas rēķins",
    "cmp.accrual.missing": "Rēķins nav atrasts",
    "cmp.accrual.unchecked": "Rēķins nav pārbaudīts",
    "cmp.accrual.invalid": "Anulēts rēķins",
    "cmp.accrual.credit": "Kredītrēķins",
    "cmp.accrual.stage": "Gada beigu korekcija, {n}. posms",
    "cmp.accrual.difference": "Debeta un kredīta starpība ir {amount}",
    "cmp.accrual.locked": "Mēnesis ir slēgts",
    "cmp.accrual.outside": "Datums neietilpst nevienā Books finanšu gadā",
    "cmp.accrual.due_count.one": "Termiņā nav veikts {count} periodizācijas grāmatojums ({total}). No ienākošajiem rēķiniem: {p} ({purchase}). No pārdošanas rēķiniem: {s} ({sales}). Agrākais termiņš: {oldest}.",
    "cmp.accrual.due_count.few": "Termiņā nav veikti {count} periodizācijas grāmatojumi ({total}). No ienākošajiem rēķiniem: {p} ({purchase}). No pārdošanas rēķiniem: {s} ({sales}). Agrākais termiņš: {oldest}.",
    "cmp.accrual.due_count.many": "Termiņā neveikto periodizācijas grāmatojumu skaits: {count} ({total}). No ienākošajiem rēķiniem: {p} ({purchase}). No pārdošanas rēķiniem: {s} ({sales}). Agrākais termiņš: {oldest}.",
    "cmp.accrual.none": "Pārbaudītajās simulācijās nav termiņā neveiktu periodizācijas grāmatojumu no rēķiniem.",
    "cmp.accrual.drafts.one": "{count} grāmatojums ({total}) nav saistīts ar rēķinu. Agrākais termiņš: {oldest}. Pirms grāmatošanas pārbaudiet, vai simulācija nav melnraksts vai plāns.",
    "cmp.accrual.drafts.few": "Vēl {count} grāmatojumi ({total}) ir simulācijās bez rēķina ({sims}). Agrākais termiņš: {oldest}. Tie var būt melnraksti vai plāni. Pārbaudiet pirms grāmatošanas.",
    "cmp.accrual.drafts.many": "Papildu grāmatojumu skaits simulācijās bez rēķina: {count} ({total}). Simulāciju skaits: {sims}. Agrākais termiņš: {oldest}. Tie var būt melnraksti vai plāni. Pārbaudiet pirms grāmatošanas.",
    "cmp.accrual.uneven.one": "Books nevar izveidot {count} līdzsvarotu grāmatojumu. Debets un kredīts nesakrīt.",
    "cmp.accrual.uneven.few": "Books nevar izveidot {count} līdzsvarotus grāmatojumus. Debets un kredīts nesakrīt.",
    "cmp.accrual.uneven.many": "Grāmatojumu skaits, ko Books nevar izveidot ar vienādu debetu un kredītu: {count}.",
    "cmp.accrual.stages.one": "Atsevišķi parādīto gada beigu korekciju skaits: {count}.",
    "cmp.accrual.stages.few": "Atsevišķi parādītas {count} gada beigu korekcijas.",
    "cmp.accrual.stages.many": "Atsevišķi parādīto gada beigu korekciju skaits: {count}.",
    "cmp.accrual.range": "Pārbaudīju simulācijas no {day}. Lai iekļautu agrākas simulācijas, norādiet agrāku sākuma datumu.",
    "cmp.accrual.older_count.one": "Programmā Books ir {count} agrāka simulācija.",
    "cmp.accrual.older_count.few": "Programmā Books ir {count} agrākas simulācijas.",
    "cmp.accrual.older_count.many": "Agrāko simulāciju skaits programmā Books: {count}.",
    "cmp.accrual.menu": "Lai iegrāmatotu, izvēlieties Finanses > Reģistri > Simulācijas > Veidot > Veidot grāmatojumu vai Finanses > Funkcijas > Apkalpošana > Veidot simulāciju grāmatojumus.",
    "cmp.late.title": "Grāmatojumi pēc PVN deklarācijas iesniegšanas un grāmatojumi, kas nav izveidoti no dokumenta",
    "cmp.late.question": "Ko iegrāmatoja pēc PVN deklarācijas iesniegšanas? Kuri grāmatojumi nav izveidoti no dokumenta?",
    "cmp.late.spec.month": "Mēnesis (YYYY-MM)",
    "cmp.late.spec.filed": "PVN deklarācijas iesniegšanas datums",
    "cmp.late.spec.kind": "Dokumenta veids, lai skatītu atsevišķus grāmatojumus",
    "cmp.late.spec.year": "Revidenta sarakstam norādiet tikai finanšu gadu",
    "cmp.late.bad_month": "Norādiet mēnesi formātā YYYY-MM.",
    "cmp.late.bad_year": "Norādiet tikai finanšu gadu ar četriem cipariem.",
    "cmp.late.bad_filed": "Izvēlieties iesniegšanas datumu no {end} līdz šodienai.",
    "cmp.late.bad_kind": "Izvēlieties vienu dokumenta veidu no saraksta: {kinds}.",
    "cmp.late.group": "Grupa",
    "cmp.late.kind": "Veids",
    "cmp.late.count": "Skaits",
    "cmp.late.debit_total": "Debets kopā",
    "cmp.late.first": "Pirmā ievade",
    "cmp.late.last": "Pēdējā ievade",
    "cmp.late.number": "Numurs",
    "cmp.late.date": "Datums",
    "cmp.late.entered": "Ievadīts",
    "cmp.late.changed": "Mainīts",
    "cmp.late.text": "Teksts",
    "cmp.late.debit": "Debets",
    "cmp.late.sales_invoice": "Pārdošanas rēķins",
    "cmp.late.purchase_invoice": "Ienākošais rēķins",
    "cmp.late.customer_receipt": "Maksājums",
    "cmp.late.supplier_payment": "Maksājuma uzdevums",
    "cmp.late.goods_receipt": "Saņemtās preces",
    "cmp.late.delivery": "Nosūtītās preces",
    "cmp.late.expense_claim": "Avansa norēķins",
    "cmp.late.stock_write_off": "Preču norakstīšana",
    "cmp.late.customer_return": "Klienta atgrieztās preces",
    "cmp.late.supplier_return": "Piegādātājam atgrieztās preces",
    "cmp.late.pos_balance": "POS bilance",
    "cmp.late.non_document": "Grāmatojumi, kas nav izveidoti no dokumenta",
    "cmp.late.other": "Cits dokuments (kods {code})",
    "cmp.late.after": "Ievadīti vēlāk",
    "cmp.late.later": "Mainīti vēlāk",
    "cmp.late.month": "{month} · Ievadīti pēc {day}",
    "cmp.late.after_note": "Pēc {day} ievadīto pārskata mēneša grāmatojumu skaits: {n} no {size}. To debets kopā: {total}.",
    "cmp.late.most": "Lielākā daļa summas: {kind} ({total}).",
    "cmp.late.later_note": "Līdz {day} ievadīto un vēlāk mainīto grāmatojumu skaits: {n}. Debets kopā: {total}.",
    "cmp.late.none": "Starp pārskata mēneša grāmatojumiem ({size}) neredzu nevienu, kas ievadīts pēc {day}.",
    "cmp.late.unread": "Neizdevās pārbaudīt: {name}.",
    "cmp.late.no_kind": "Šim dokumentu veidam neredzu vēlākus grāmatojumus vai izmaiņas ({kind}).",
    "cmp.late.years": "finanšu gadu kodi",
    "cmp.late.no_year": "Neizdevās viennozīmīgi noteikt finanšu gadu {year}.",
    "cmp.late.transactions": "Neizdevās pārbaudīt finanšu grāmatojumus. Vienā reizē var nolasīt ne vairāk kā 5000 grāmatojumu.",
    "cmp.late.open.one": "Redzu {count} neapstiprinātu dokumentu ar pārskata mēneša datumu — {detail}. Kad dokumentu apstiprina, Books izveido grāmatojumu.",
    "cmp.late.open.few": "Redzu {count} neapstiprinātus dokumentus ar pārskata mēneša datumu — {detail}. Kad dokumentus apstiprina, Books izveido grāmatojumus.",
    "cmp.late.open.many": "Neapstiprināto dokumentu skaits ar pārskata mēneša datumu: {count} — {detail}. Kad dokumentus apstiprina, Books izveido grāmatojumus.",
    "cmp.late.none_open": "Neredzu neapstiprinātus dokumentus ar pārskata mēneša datumu.",
    "cmp.late.filing": "Izmantoju datumu {day}. Igaunijā noklusējuma termiņš ir nākamā mēneša 20. datums. Varat norādīt citu datumu.",
    "cmp.late.limits": "Izmantoju Books saglabātos datumus. Neredzu grāmatojumus, kas dzēsti, pārcelti uz citu mēnesi vai importēti ar agrāku datumu. Dokumenta izmaiņas redzamas tikai tad, ja mainījies grāmatojums.",
    "cmp.late.entries.one": "{count} grāmatojums, debets kopā {total}, {users}.",
    "cmp.late.entries.few": "{count} grāmatojumi, debets kopā {total}, {users}.",
    "cmp.late.entries.many": "Grāmatojumu skaits: {count}, debets kopā: {total}, {users}.",
    "cmp.late.users.one": "{count} lietotājs",
    "cmp.late.unsigned": "(grāmatojumi bez lietotāja — {n})",
    "cmp.late.users.few": "{count} lietotāji",
    "cmp.late.users.many": "{count} lietotāju",
    "cmp.late.marked.one": "{count} grāmatojums ir atzīmēts kā izveidots no simulācijas.",
    "cmp.late.marked.few": "{count} grāmatojumi ir atzīmēti kā izveidoti no simulācijas.",
    "cmp.late.marked.many": "Grāmatojumi, kas atzīmēti kā izveidoti no simulācijas: {count}.",
    "cmp.late.automatic": "Sarakstā var būt arī grāmatojumi, ko Books izveidojis automātiski. Grāmatojuma izveides veidu ne vienmēr var noteikt.",
    "cmp.wait.IPVc": "Maksājumi",
    "cmp.wait.OPVc": "Maksājumu uzdevumi",
    "cmp.wait.ARVc": "neapmaksātie pārdošanas rēķini",
    "cmp.wait.APVc": "neapmaksātie ienākošie rēķini",
    "cmp.wait.IVVc": "Realizācijas rēķini",
    "cmp.wait.VIVc": "Ienākošie rēķini",
    "cmp.wait.CUVc": "Kontakti",
    "cmp.wait.VEIVVc": "piegādātāju e-rēķini",
    "cmp.wait.unread": "Neizdevās nolasīt datus ({source}).",
    "cmp.wait.cap": "Neizdevās pārbaudīt visus datus ({source}). Ierobežojums ir 5000 ierakstu.",
    "cmp.wait.time": "Pārbaudei nepietika laika ({source}).",
    "cmp.wait.no_sum": "Lai saskaitītu summas, izvēlieties vienu valūtu.",
    "cmp.wait.read": "Dati nolasīti {day} {time}.",
    "cmp.wait.customers": "Klienti",
    "cmp.wait.suppliers": "Piegādātāji",
    "cmp.confirm.name": "Kāpēc šo noliktavas dokumentu nevar apstiprināt",
    "cmp.confirm.question": "Kāpēc nevaru apstiprināt nosūtīšanas dokumentu 176? Ar kādu datumu to var apstiprināt?",
    "cmp.confirm.spec.document": "delivery (nosūtīšanas dokuments), receipt (saņemto preču dokuments) vai movement (noliktavas kustība)",
    "cmp.confirm.spec.number": "Dokumenta numurs",
    "cmp.confirm.bad": "Norādiet document = delivery, receipt vai movement un viena dokumenta numuru.",
    "cmp.confirm.title": "{document}: kāpēc nevar apstiprināt",
    "cmp.confirm.cause": "Iemesls",
    "cmp.confirm.where": "Kur",
    "cmp.confirm.missing": "Šāds dokuments nav atrasts: {document}.",
    "cmp.confirm.unreadable": "Šo dokumentu neizdevās nolasīt: {document}.",
    "cmp.confirm.confirmed": "{document}: dokuments jau ir apstiprināts.",
    "cmp.confirm.stopped": "{document}: Books pašlaik neapstiprina. Iemesls: {reason}.",
    "cmp.confirm.setting": "{document}: jūsu iestatījumi pašlaik neļauj apstiprināt. Iemesls: {reason}.",
    "cmp.confirm.more": "Tabulā ir arī citi iemesli. Books rāda pa vienam, tāpēc novērsiet visus.",
    "cmp.confirm.unsure": "{document}: nevaru pateikt, kāpēc nevar apstiprināt. Neizdevās pārbaudīt: {names}.",
    "cmp.confirm.nothing": "{document}: neatradu iemeslu, kas kavē apstiprināšanu. Pārbaudīju: {names}.",
    "cmp.confirm.checked_delivery": "klients, noliktavas, sērijas un partijas numuri, daudzumi, datums",
    "cmp.confirm.checked_receipt": "piegādātājs, artikuli, pirkuma pasūtījums, noliktavas, sērijas un partijas numuri, daudzumi, datums",
    "cmp.confirm.checked_movement": "vai preces ir nosūtītas, daudzumi, datums",
    "cmp.confirm.earliest": "Agrākais derīgais datums ir {day}.",
    "cmp.confirm.today": "Apstiprināšanas brīdī Books šajā dokumentā ieraksta šodienas datumu. Ir ieslēgts iestatījums „Uzstādīt nosūtīšanas un noliktavas kustības datumu uz apstiprināšanas datumu”.",
    "cmp.confirm.earlier": "Iestatījums „Izlaist neapst. ierakstus” ir izslēgts. Tad apstiprināšanu var kavēt arī agrāks neapstiprināts noliktavas dokuments. Pajautājiet man, kuri noliktavas dokumenti nav apstiprināti.",
    "cmp.confirm.rights": "Es neredzu lietotāju tiesības un to, kas kavē grāmatojuma izveidi. Ja Books rāda paziņojumu, iekopējiet tā tekstu šeit.",
    "cmp.confirm.check_settings": "noliktavas parametri",
    "cmp.confirm.check_contact": "kontakta kartīte",
    "cmp.confirm.check_items": "artikulu kartītes",
    "cmp.confirm.check_order": "pasūtījums",
    "cmp.confirm.check_history": "artikula vēsture",
    "cmp.confirm.check_location": "noliktavas kartīte",
    "cmp.confirm.check_stock": "atlikums noliktavā",
    "cmp.confirm.check_earlier": "agrāki neapstiprināti noliktavas dokumenti",
    "cmp.confirm.sales_order": "Pārdošanas pasūtījums {number}",
    "cmp.confirm.purchase_order": "Pirkuma pasūtījums {number}",
    "cmp.confirm.all_items": "visi artikuli",
    "cmp.confirm.closed": "Kontakts ir slēgts",
    "cmp.confirm.closed_do": "Noskaidrojiet, kāpēc kontakts ir slēgts. Ja tam jābūt atvērtam, noņemiet kontakta kartītē atzīmi „Slēgts”.",
    "cmp.confirm.hold": "Darījumi ar kontaktu ir apturēti",
    "cmp.confirm.hold_receipt": "Darījumi ar kontaktu ir apturēti. Books paziņojumā teikts, ka kontakts ir slēgts",
    "cmp.confirm.hold_do": "Noskaidrojiet, kas apturēja darījumus ar kontaktu. Pēc tam noņemiet kontakta kartītē atzīmi „Darījumi apturēti”.",
    "cmp.confirm.item": "Artikuls ir slēgts",
    "cmp.confirm.item_do": "Noņemiet artikula kartītē atzīmi „Slēgts”. Pēc preču saņemšanas artikulu var atkal slēgt.",
    "cmp.confirm.order_date": "Datums {date} ir agrāks par pirkuma pasūtījuma datumu {day}",
    "cmp.confirm.date_do": "Norādiet datumu {day} vai vēlāku.",
    "cmp.confirm.place": "Rindā norādīta noliktava {row}, dokumentā {head}",
    "cmp.confirm.place_do": "Vienā dokumentā izmantojiet vienu noliktavu. Otrai noliktavai izveidojiet atsevišķu dokumentu.",
    "cmp.confirm.serial": "Trūkst sērijas vai partijas numura",
    "cmp.confirm.serial_do": "Ierakstiet numuru rindā.",
    "cmp.confirm.later": "Ir vēlāks noliktavas ieraksts: {document}, {day}",
    "cmp.confirm.future": "Noliktavas ierakstam ir datums nākotnē, visticamāk, kļūdas dēļ: {document}, {day}",
    "cmp.confirm.future_do": "Pārbaudiet šī dokumenta datumu. Līdz {day} tas kavē apstiprināšanu šeit: {place}.",
    "cmp.confirm.unsent": "Preces nav atzīmētas kā nosūtītas",
    "cmp.confirm.unsent_do": "Vispirms atzīmējiet „Nosūtīts”. Pēc tam apstipriniet noliktavas kustību.",
    "cmp.confirm.location": "Nav norādīta noliktava. Ir ieslēgts iestatījums „Pieprasīt noliktavu”",
    "cmp.confirm.location_do": "Norādiet dokumentā noliktavu.",
    "cmp.confirm.stock": "Iestatījums „Nosūtīt vairāk” neļauj izņemt no noliktavas vairāk, nekā tajā ir. Noliktavā: {have}. Dokumentā: {need}",
    "cmp.confirm.stock_do": "Vispirms pieņemiet preces noliktavā vai samaziniet daudzumu.",
    "cmp.confirm.over_delivery": "Iestatījums „Atļaut nosūtīto daudzumu lielāku par pasūtīto” ir izslēgts. Pasūtījumā vēl nav nosūtīts: {have}. Dokumentā: {need}",
    "cmp.confirm.over_receipt": "Iestatījums „Saņemt vairāk” to neļauj. Pasūtījumā vēl nav saņemts: {have}. Dokumentā: {need}",
    "cmp.confirm.over_do": "Samaziniet daudzumu vai izlabojiet pasūtījumu.",
    "cmp.change.name": "Kāpēc šo rēķinu nevar mainīt",
    "cmp.change.question": "Kāpēc es nevaru mainīt rēķinu 1023? Vai var atsaukt tā apstiprinājumu?",
    "cmp.change.spec.invoice": "Rēķina numurs",
    "cmp.change.spec.side": "sales (realizācijas rēķins, pēc noklusējuma) vai purchases (ienākošais rēķins)",
    "cmp.change.sales": "Realizācijas rēķins",
    "cmp.change.purchases": "Ienākošais rēķins",
    "cmp.change.bad": "Norādiet vienu rēķina numuru. Ienākošajam rēķinam norādiet arī side = purchases.",
    "cmp.change.title_sale": "Vai realizācijas rēķinu {number} var mainīt?",
    "cmp.change.title_purchase": "Vai ienākošo rēķinu {number} var mainīt?",
    "cmp.change.finding": "Konstatēts",
    "cmp.change.document": "Dokuments",
    "cmp.change.means": "Ko tas nozīmē",
    "cmp.change.do": "Ko darīt",
    "cmp.change.missing_sale": "Neatradu realizācijas rēķinu {number}. Ja tas ir ienākošais rēķins, norādiet side = purchases.",
    "cmp.change.missing_purchase": "Neatradu ienākošo rēķinu {number}. Ja tas ir realizācijas rēķins, lauku side nenorādiet.",
    "cmp.change.unread_sale": "Neizdevās nolasīt realizācijas rēķinu {number}.",
    "cmp.change.unread_purchase": "Neizdevās nolasīt ienākošo rēķinu {number}.",
    "cmp.change.open": "Rēķins {number} nav apstiprināts, tāpēc to var mainīt. Ja Books izmaiņas noraida, jūsu personu grupai, iespējams, nav vajadzīgo tiesību. Grupas tiesības es neredzu.",
    "cmp.change.confirmed": "Rēķins {number} ir apstiprināts. To nevar mainīt ne ar šo savienojumu, ne ar tīmekļa API.",
    "cmp.change.free": "Programmā Books citus šķēršļus neatradu, taču jūsu personu grupai ir vajadzīgas tiesības atsaukt apstiprinājumu. Nepārbaudīju, vai šī rēķina periodizācijas jau ir iegrāmatotas.",
    "cmp.change.unsure": "Nevaru pateikt, vai programmā Books var atsaukt tā apstiprinājumu. Neizdevās pārbaudīt: {names}. Pārbaudiet to programmā Books vai pajautājiet man vēlreiz.",
    "cmp.change.sure": "Programmā Books tā apstiprinājumu nevar atsaukt. Iemesls: {reasons}.",
    "cmp.change.probable": "Programmā Books tā apstiprinājumu, visticamāk, nevar atsaukt. Iemesls: {reasons}.",
    "cmp.change.cancelled_note": "Rēķins {number} ir anulēts. Books neļauj mainīt anulētu rēķinu. Izveidojiet rēķina kopiju un veiciet labojumus kopijā.",
    "cmp.change.still_open": "Apstiprināta rēķina logā programmā Books joprojām var mainīt dažus laukus, piemēram, apmaksas termiņa datumu, klienta nosaukumu un adresi, piegādes adresi, PVN reģistrācijas numuru, kontaktpersonu, tālruni, e-pastu, valodu, komentāru, soda procentu likmi („Soda % likme”), banku, paredzamo apmaksas datumu un piegādes nosacījumus. Nevar mainīt klientu, pārējos datumus, samaksas termiņa kodu, objektus, valūtu, rindas, cenu, kontu un PVN kodu.",
    "cmp.change.rights": "Jūsu personu grupas tiesības es neredzu. Tiesības atsaukt apstiprinājumu sauc „Atgrāmatot visus ierakstus”. Pēc noklusējuma tās nav piešķirtas.",
    "cmp.change.way_free": "Ja klients rēķinu vēl nav saņēmis, programmā Books izvēlieties Ieraksts > Izsvītrot, izveidojiet rēķina kopiju un veiciet labojumus kopijā. Ja klients rēķinu jau ir saņēmis, izveidojiet kredītrēķinu un jaunu rēķinu. Kredītrēķinu varu sagatavot es. Pirms saglabāšanas jūs to apstiprināsiet.",
    "cmp.change.way_credit": "Risinājums ir kredītrēķins un jauns rēķins. Kredītrēķinu varu sagatavot es. Pirms saglabāšanas jūs to apstiprināsiet.",
    "cmp.change.way_stock": "Risinājums ir kredītrēķins, pēc tam atgriezto preču dokuments programmā Books un tad jauns rēķins. Kredītrēķinu varu sagatavot es. Pirms saglabāšanas jūs to apstiprināsiet.",
    "cmp.change.way_credited": "Rēķinam jau ir kredītrēķins. Pirms veidojat vēl vienu, pārbaudiet, ko tas sedz.",
    "cmp.change.way_credit_open": "Šim rēķinam jau ir neapstiprināts kredītrēķins. Pārbaudiet to, pirms veidojat vēl vienu.",
    "cmp.change.way_is_credit": "Šis ir kredītrēķins, tāpēc ar vēl vienu kredītrēķinu to nevar izlabot. Izlabojiet to programmā Books.",
    "cmp.change.way_buy": "Risinājums ir ienākošā rēķina kredītrēķins un pēc tam pareizais rēķins.",
    "cmp.change.way_buy_free": "Programmā Books izvēlieties Ieraksts > Izsvītrot, izveidojiet rēķina kopiju un veiciet labojumus kopijā.",
    "cmp.change.unread": "Neizdevās pārbaudīt: {names}. Tur vēl var būt kāds šķērslis.",
    "cmp.change.check_receipts": "apstiprinātie maksājumi un grāmatojumi",
    "cmp.change.check_payments": "maksājumu uzdevumi un grāmatojumi",
    "cmp.change.check_credits": "kredītrēķini",
    "cmp.change.check_waiting": "neapstiprinātie maksājumi",
    "cmp.change.check_lock": "slēgtais periods",
    "cmp.change.check_items": "noliktavas artikuli",
    "cmp.change.check_queue": "e-rēķinu sūtīšanas rinda",
    "cmp.change.cancelled": "Ir anulēts",
    "cmp.change.cancelled_means": "Books neļauj mainīt anulētu rēķinu.",
    "cmp.change.cancelled_do": "Izveidojiet rēķina kopiju un veiciet labojumus kopijā.",
    "cmp.change.receipt": "Ir iekļauts apstiprinātā maksājumā",
    "cmp.change.receipt_means": "Kamēr maksājums ir apstiprināts, Books neļauj atsaukt rēķina apstiprinājumu.",
    "cmp.change.receipt_do": "Vispirms atsauciet maksājuma apstiprinājumu vai anulējiet maksājumu. Vai arī izveidojiet kredītrēķinu.",
    "cmp.change.payment": "Ir iekļauts bankai sagatavotā vai apstiprinātā maksājuma uzdevumā",
    "cmp.change.payment_means": "Kamēr maksājuma uzdevums ir sagatavots bankai vai apstiprināts, Books neļauj atsaukt rēķina apstiprinājumu.",
    "cmp.change.payment_do": "Vispirms programmā Books izlabojiet vai anulējiet maksājuma uzdevumu. Vai arī ievadiet kredītrēķinu.",
    "cmp.change.credited": "Rēķinam ir apstiprināts kredītrēķins",
    "cmp.change.credited_means": "Kamēr kredītrēķins ir spēkā, Books neļauj atsaukt rēķina apstiprinājumu.",
    "cmp.change.credited_do": "Pārbaudiet, ko kredītrēķins sedz. Vispirms to anulējiet tikai tad, ja tas ir nepareizs.",
    "cmp.change.locked": "Periods ir slēgts",
    "cmp.change.locked_means": "Programmā Books periods ir slēgts līdz {day}. Rēķina grāmatojuma datums ir {date}.",
    "cmp.change.locked_do": "Izveidojiet kredītrēķinu ar datumu atvērtā mēnesī.",
    "cmp.change.ledger": "Ir iekļauts finanšu grāmatojumā",
    "cmp.change.ledger_means": "Ar šo grāmatojumu, visticamāk, veikts rēķina ieskaits. Tādā gadījumā Books neļauj atsaukt rēķina apstiprinājumu.",
    "cmp.change.ledger_do": "Pārbaudiet šo grāmatojumu un vispirms izlabojiet to.",
    "cmp.change.stock": "Ir mainījis atlikumu noliktavā",
    "cmp.change.stock_means": "Ja rēķins ir mainījis atlikumu noliktavā, Books, visticamāk, neļauj atsaukt tā apstiprinājumu.",
    "cmp.change.stock_do": "Izveidojiet kredītrēķinu un pēc tam atgriezto preču dokumentu.",
    "cmp.change.sent": "Ir nosūtīts kā e-rēķins",
    "cmp.change.sent_means": "Zināšanai: klientam jau ir vecais rēķins. Izmaiņas programmā Books līdz klientam nenonāk.",
    "cmp.change.sent_do": "Nosūtiet kredītrēķinu un jaunu rēķinu.",
    "cmp.change.receipt_open": "Ir iekļauts neapstiprinātā maksājumā",
    "cmp.change.receipt_open_means": "Zināšanai: tas netraucē mainīt rēķinu, bet maksājuma rinda paliek nemainīta.",
    "cmp.change.receipt_open_do": "Izlabojiet arī maksājuma rindu.",
    "cmp.change.payment_open": "Ir iekļauts maksājuma uzdevuma melnrakstā",
    "cmp.change.payment_open_means": "Zināšanai: tas netraucē mainīt rēķinu, bet maksājuma uzdevuma rinda paliek nemainīta.",
    "cmp.change.payment_open_do": "Izlabojiet arī maksājuma uzdevuma rindu.",
    "cmp.change.credit_open": "Rēķinam ir neapstiprināts kredītrēķins",
    "cmp.change.credit_open_means": "Zināšanai: kāds jau ir sācis veidot kredītrēķinu.",
    "cmp.change.credit_open_do": "Pārbaudiet to, pirms veidojat vēl vienu.",
    "cmp.change.is_credit": "Šis ir kredītrēķins",
    "cmp.change.is_credit_means": "Zināšanai: tas kreditē šeit norādīto rēķinu.",
    "cmp.change.is_credit_do": "Pārbaudiet arī norādīto rēķinu.",
    "cmp.change.made_from": "Ir izveidots no cita ieraksta",
    "cmp.change.made_from_means": "Zināšanai: tas netraucē mainīt rēķinu.",
    "cmp.change.made_from_do": "Ja kļūda ir arī tur, izlabojiet to arī tur.",
    "cmp.change.from_order": "klienta pasūtījums {number}",
    "cmp.change.from_quotation": "piedāvājums {number}",
    "cmp.change.from_service": "servisa pasūtījums {number}",
    "cmp.change.from_project": "projekts {number}",
    "cmp.change.from_contract": "līgums {number}",
    "cmp.cards.title": "Nepilnības artikulu un klientu kartītēs",
    "cmp.cards.question": "Kurās artikulu kartītēs trūkst datu vai atkārtojas svītru kods? Kuriem klientiem trūkst vai atkārtojas reģistrācijas numurs vai PVN reģistrācijas numurs?",
    "cmp.cards.spec.kind": "Pārbaudāmās kartītes: all (visas), items (artikuli) vai customers (klienti)",
    "cmp.cards.spec.months": "Pārbaudāmo mēnešu skaits (pēc noklusējuma 12)",
    "cmp.cards.kind.all": "Visas",
    "cmp.cards.kind.items": "Artikuli",
    "cmp.cards.kind.customers": "Klienti",
    "cmp.cards.bad_kind": "Laukā kind norādiet all, items vai customers.",
    "cmp.cards.bad_months": "Mēnešu skaitu norādiet kā pozitīvu veselu skaitli.",
    "cmp.cards.gap": "Nepilnība",
    "cmp.cards.code": "Kods",
    "cmp.cards.card_name": "Nosaukums",
    "cmp.cards.why": "Kāpēc tas ir svarīgi",
    "cmp.cards.documents": "Dokumentu skaits",
    "cmp.cards.commodity": "Nav EKN koda",
    "cmp.cards.why.commodity": "Intrastat atskaitē šim artikulam nav EKN koda.",
    "cmp.cards.weight": "Nav svara",
    "cmp.cards.why.weight": "Intrastat atskaitē šī artikula neto masa ir nulle.",
    "cmp.cards.barcode": "Atkārtojas svītru kods",
    "cmp.cards.why.barcode": "Skenējot kodu, var atrast tikai vienu no šiem artikuliem.",
    "cmp.cards.same_as": "Sakrīt ar: {codes}.",
    "cmp.cards.shared.barcode": "Svītru kods {value} ir arī šeit: {codes}.",
    "cmp.cards.shared.double_registration": "Reģistrācijas numurs {value} ir arī šeit: {codes}.",
    "cmp.cards.shared.double_vat": "PVN reģistrācijas numurs {value} ir arī šeit: {codes}.",
    "cmp.cards.cost": "Nav pašizmaksas",
    "cmp.cards.why.cost": "Bruto peļņas aprēķinā par peļņu tiek uzskatīta visa pārdošanas cena.",
    "cmp.cards.group": "Nav artikulu grupas",
    "cmp.cards.why.group": "Jūsu Books iestatījumos artikulu grupa ir obligāta.",
    "cmp.cards.registration": "Nav reģistrācijas numura",
    "cmp.cards.why.registration": "Pēc šī numura klientu identificē PVN deklarācijas rēķinu sarakstā un e-rēķinos.",
    "cmp.cards.vat": "Nav PVN reģistrācijas numura",
    "cmp.cards.why.vat": "ES rēķinā ar nulles PVN jānorāda pircēja PVN reģistrācijas numurs.",
    "cmp.cards.term": "Nav samaksas termiņa",
    "cmp.cards.why.term": "Books pieprasa rēķinā norādīt samaksas termiņu.",
    "cmp.cards.address": "Nav adreses",
    "cmp.cards.why.address": "Rēķinā jānorāda pircēja adrese. Iespējams, tā jau ir ievadīta rēķinā.",
    "cmp.cards.double_registration": "Atkārtojas reģistrācijas numurs",
    "cmp.cards.double_vat": "Atkārtojas PVN reģistrācijas numurs",
    "cmp.cards.why.double_registration": "Parāds, kredītlimits un vēsture var būt sadalīti starp šīm kartītēm.",
    "cmp.cards.why.double_vat": "Parāds, kredītlimits un vēsture var būt sadalīti starp šīm kartītēm.",
    "cmp.cards.name": "Kartītes ar vienādu nosaukumu",
    "cmp.cards.why.name": "Pārbaudiet, vai atlikums noliktavā un pārdošana nav sadalīti starp šīm kartītēm.",
    "cmp.cards.summary": "Pārbaudīto kartīšu skaits: {cards} (no dokumentiem, kuru datums ir no {start} līdz {end}). Atrasto nepilnību skaits: {gaps}.",
    "cmp.cards.partial": "Pārbaudīto kartīšu skaits: {cards} (periods no {start} līdz {end}). Līdz šim atrasto nepilnību skaits: {gaps}. Dažas pārbaudes nav pabeigtas.",
    "cmp.cards.omit_items": "Sarakstā nav norādīts, ja trūkst artikulu grupas, PVN koda, mērvienības vai svītru koda{email}, jo tas reti rada problēmas.",
    "cmp.cards.omit_items_with_group": "Sarakstā nav norādīts, ja trūkst PVN koda, mērvienības vai svītru koda{email}, jo tas reti rada problēmas.",
    "cmp.cards.omit_email_part": ", kā arī e-pasta adreses",
    "cmp.cards.omit_email": "Trūkstošajām e-pasta adresēm ir norādīts tikai kopskaits.",
    "cmp.cards.email_count": "Klienti bez e-pasta adreses: {emails}.",
    "cmp.cards.intrastat": "Ja iesniedzat Intrastat atskaites, pārbaudiet EKN kodus un svaru. Intrastat atskaites jāiesniedz, ja ir pārsniegts gada tirdzniecības apjoma slieksnis.",
    "cmp.cards.books_report": "Klientu reģistrācijas numurus un PVN reģistrācijas numurus programmā Books varat pārbaudīt ar atskaiti Finanses → Kontaktu PVN datu pārbaude.",
    "cmp.cards.shorter": "Pieprasītajā periodā ir pārāk daudz dokumentu vai rindu (ierobežojums ir 30 000 dokumentu vai 150 000 rindu). Izmantots īsāks periods: {months} mēn.",
    "cmp.cards.too_many": "Pēdējā mēnesī vien ir pārāk daudz dokumentu vai rindu (ierobežojums ir 30 000 dokumentu vai 150 000 rindu). Kartīšu pārbaudi neizdevās pabeigt.",
    "cmp.cards.unread": "Neizdevās nolasīt visus pārbaudei vajadzīgos datus ({source}).",
    "cmp.cards.time": "Pārbaudei nepietika laika. Tā apstājās, nolasot datus ({source}).",
    "cmp.cards.IVVc": "Realizācijas rēķini",
    "cmp.cards.PUVc": "Saņemtās preces",
    "cmp.cards.VIVc": "Ienākošie rēķini",
    "cmp.cards.INVc": "Artikuli",
    "cmp.cards.CUVc": "Kontakti",
    "cmp.cards.ItemSettingBlock": "Artikulu parametri",
    "cmp.quote.title.follow": "Piedāvājumi, par kuriem jāsazinās ar klientu",
    "cmp.quote.title.results": "Piedāvājumu rezultāti",
    "cmp.quote.question.follow": "Par kuriem atvērtajiem piedāvājumiem jāsazinās ar klientu?",
    "cmp.quote.question.results": "Cik no mūsu piedāvājumiem kļuva par pasūtījumiem?",
    "cmp.quote.examples.follow": "Kuriem piedāvājumiem šonedēļ beidzas derīguma termiņš?\nKuriem piedāvājumiem derīguma termiņš jau ir beidzies?\nAtvērtie piedāvājumi pa pārdevējiem",
    "cmp.quote.examples.results": "Kāds šogad ir mūsu veiksmīgo piedāvājumu īpatsvars?\nVeiksmīgo piedāvājumu īpatsvars pa pārdevējiem",
    "cmp.quote.spec.days": "Dienu skaits līdz derīguma termiņa beigām (pēc noklusējuma 7)",
    "cmp.quote.spec.old": "Vecums dienās piedāvājumiem bez derīguma termiņa (pēc noklusējuma 30)",
    "cmp.quote.spec.salesperson": "Pārdevēja kods",
    "cmp.quote.spec.customer": "Klienta kods",
    "cmp.quote.spec.from": "Pirmais piedāvājuma datums (pēc noklusējuma pēdējā datuma gada sākums)",
    "cmp.quote.spec.to": "Pēdējais piedāvājuma datums (pēc noklusējuma šodiena)",
    "cmp.quote.spec.by": "Grupēt pēc: none (bez grupēšanas, pēc noklusējuma), month (mēnesis), salesperson (pārdevējs) vai customer (klients)",
    "cmp.quote.quotation": "Piedāvājums",
    "cmp.quote.quotations": "Piedāvājumu skaits",
    "cmp.quote.date": "Datums",
    "cmp.quote.customer": "Klients",
    "cmp.quote.salesperson": "Pārdevējs",
    "cmp.quote.until": "Derīgs līdz",
    "cmp.quote.net": "Summa bez PVN",
    "cmp.quote.currency": "Valūta",
    "cmp.quote.reason": "Iemesls",
    "cmp.quote.group": "Grupa",
    "cmp.quote.all": "Visi",
    "cmp.quote.none": "Bez grupēšanas",
    "cmp.quote.month": "Mēnesis",
    "cmp.quote.ordered": "Kļuva par pasūtījumu",
    "cmp.quote.share": "Īpatsvars",
    "cmp.quote.accepted": "Pieņemti vai iekļauti rēķinā bez klienta pasūtījuma",
    "cmp.quote.rejected": "Noraidīti",
    "cmp.quote.closed": "Slēgti",
    "cmp.quote.undecided": "Bez lēmuma",
    "cmp.quote.quoted_value": "Piedāvājumu summa bez PVN",
    "cmp.quote.ordered_value": "Par pasūtījumiem kļuvušo piedāvājumu summa bez PVN",
    "cmp.quote.contact": "Pienācis saziņas datums",
    "cmp.quote.contact_field": "Saziņas datums",
    "cmp.quote.expires": "Līdz derīguma termiņa beigām atlikušas ne vairāk kā {days} d.",
    "cmp.quote.expired": "Derīguma termiņš ir beidzies",
    "cmp.quote.old": "Bez derīguma termiņa un vecāks par {days} d.",
    "cmp.quote.no_salesperson": "Bez pārdevēja",
    "cmp.quote.no_customer": "Bez klienta",
    "cmp.quote.base_currency": "bāzes valūta",
    "cmp.quote.open_summary": "Atvērtie piedāvājumi: {n}, kopā {total} bez PVN ({currency}). Turpmākai saziņai sarakstā iekļauto piedāvājumu skaits: {listed}.",
    "cmp.quote.reason_count": "{reason}: {n}.",
    "cmp.quote.salespeople": "Atvērtie piedāvājumi pa pārdevējiem: {detail}.",
    "cmp.quote.zero_value": "Atvērtie piedāvājumi, kuru summa bez PVN ir nulle vai negatīva: {n}.",
    "cmp.quote.partial": "Atvērtie piedāvājumi, kas, iespējams, jau daļēji iekļauti rēķinos: {n}.",
    "cmp.quote.bad_date": "Nenolasāmi datumi, kas uzskatīti par tukšiem ({field}): {n}.",
    "cmp.quote.results_summary": "Piedāvājumi no {start} līdz {end}: {n}. Par pasūtījumiem kļuva: {ordered} ({share}%).",
    "cmp.quote.none_in_period": "Laikā no {start} līdz {end} piedāvājumu nav.",
    "cmp.quote.states": "Pieņemti vai iekļauti rēķinā bez klienta pasūtījuma: {accepted}. Noraidīti: {rejected}. Slēgti: {closed}. Bez lēmuma: {undecided}, tostarp ar beigušos derīguma termiņu: {past}.",
    "cmp.quote.base": "Summas norādītas bez PVN bāzes valūtā ({currency}).",
    "cmp.quote.base_unknown": "Summas norādītas bez PVN bāzes valūtā.",
    "cmp.quote.missing_base": "Piedāvājumi bez summas bāzes valūtā: {n}. Tie nav iekļauti kopsummās bāzes valūtā.",
    "cmp.quote.win_rate": "Veiksmīgo piedāvājumu īpatsvars starp piedāvājumiem, par kuriem ir pieņemts lēmums: {share}%.",
    "cmp.quote.too_few_rejected": "Par noraidītiem atzīmēto piedāvājumu ir mazāk nekā 10. Ja zaudētie piedāvājumi netiek atzīmēti, veiksmīgo piedāvājumu īpatsvars būtu pārāk augsts, tāpēc to nenorādu.",
    "cmp.quote.recent": "Šis ir pašreizējais rezultāts. Vēl bez lēmuma: {n}, tāpēc īpatsvars var pieaugt.",
    "cmp.quote.cap": "Nolasot reģistru {register}, pārsniegts 30 000 piedāvājumu ierobežojums. Pieprasiet īsāku periodu.",
    "cmp.quote.narrow_results": "Izmantojiet laukus from un to.",
    "cmp.quote.unread": "Neizdevās nolasīt izmantojamus datus no reģistra {register}.",
    "cmp.quote.bad_days": "Laukā {field} norādiet veselu skaitli, kas nav negatīvs.",
    "cmp.quote.bad_code": "Laukā {field} norādiet kodu.",
    "cmp.quote.bad_by": "Laukā by norādiet none, month, salesperson vai customer.",
    "cmp.quote.bad_period": "Izmantojiet formātu YYYY-MM-DD. Sākuma datums nedrīkst būt vēlāks par beigu datumu.",
    "cmp.contract.title": "Līgumi, par kuriem jāizraksta rēķins",
    "cmp.contract.question": "Par kuriem līgumiem jāizraksta rēķins?",
    "cmp.contract.examples": "Kurus līgumus rēķinu veidošanas funkcija izlaidīs un kāpēc?\nPar kuriem līgumiem rēķins nekad nav izrakstīts?",
    "cmp.contract.spec.date": "Rēķina datums līdz (ieskaitot, pēc noklusējuma šodiena)",
    "cmp.contract.spec.customer": "Klienta kods",
    "cmp.contract.contract": "Līgums",
    "cmp.contract.customer": "Klients",
    "cmp.contract.state": "Statuss",
    "cmp.contract.periods": "Periodi bez rēķina",
    "cmp.contract.first": "Agrākais aprēķinātais rēķina datums",
    "cmp.contract.last": "Vēlākais aprēķinātais rēķina datums",
    "cmp.contract.net_period": "Summa bez PVN par periodu",
    "cmp.contract.net_waiting": "Neizrakstīto rēķinu summa bez PVN",
    "cmp.contract.currency": "Valūta",
    "cmp.contract.invoiced": "Pēdējā rēķina datums",
    "cmp.contract.reason": "Iemesls",
    "cmp.contract.due": "Jāizraksta rēķins",
    "cmp.contract.skipped": "Tiks izlaists",
    "cmp.contract.nothing": "Nav ko iekļaut rēķinā",
    "cmp.contract.check": "Pārbaudiet programmā Books",
    "cmp.contract.unconfirmed": "Līgums nav apstiprināts",
    "cmp.contract.no_start": "Nav sākuma datuma",
    "cmp.contract.zero_period": "Perioda garums ir nulle",
    "cmp.contract.on_hold": "Klientam ir atzīme „Darījumi apturēti”",
    "cmp.contract.blocked": "Klients ir slēgts",
    "cmp.contract.zero_value": "Līguma summa ir nulle",
    "cmp.contract.row_period": "Rindām ir savs rēķinu periods. Pārbaudiet Books atskaiti „Pēc līgumiem izrakstāmie rēķini”.",
    "cmp.contract.calendar_month": "Uzņēmums izraksta rēķinus pa kalendārajiem mēnešiem. Pārbaudiet Books atskaiti „Pēc līgumiem izrakstāmie rēķini”.",
    "cmp.contract.customer_unchecked": "Pārbaudiet klienta statusu programmā Books.",
    "cmp.contract.settings_unchecked": "Pārbaudiet līgumu iestatījumus programmā Books.",
    "cmp.contract.bad_data": "Pārbaudiet līguma datumus, rēķinu izrakstīšanas iestatījumus un summas programmā Books.",
    "cmp.contract.bad_date": "Norādiet derīgu datumu formātā YYYY-MM-DD.",
    "cmp.contract.bad_customer": "Norādiet viena klienta kodu.",
    "cmp.contract.no_sum": "Aptuvenās summas bez PVN pa valūtām skatiet pirmajā piezīmē.",
    "cmp.contract.no_contracts": "Līgumi nav atrasti.",
    "cmp.contract.no_contracts_customer": "Klientam {code} līgumi nav atrasti.",
    "cmp.contract.none_due": "Līdz šim datumam nav līgumu, par kuriem jāizraksta rēķins.",
    "cmp.contract.none_checked": "Līgumos, kurus varēju pārbaudīt, neatradu periodus, par kuriem jāizraksta rēķins.",
    "cmp.contract.base_currency": "Bāzes valūta",
    "cmp.contract.unread": "Programmā Books neizdevās nolasīt reģistru {register}.",
    "cmp.contract.contract_cap": "Nolasot reģistru COVc, sasniegts 5000 ierakstu ierobežojums. Ja līgumu ir vairāk, pārējie nav nolasīti.",
    "cmp.contract.customer_missing": "Reģistrā CUVc trūka dažu klientu ierakstu vai statusu.",
    "cmp.contract.due_count.one": "Līgumi, par kuriem jāizraksta rēķini: {count} ({periods}). Aptuvenā summa bez PVN: {amounts}.",
    "cmp.contract.due_count.few": "Līgumi, par kuriem jāizraksta rēķini: {count} ({periods}). Aptuvenā summa bez PVN: {amounts}.",
    "cmp.contract.due_count.many": "Līgumi, par kuriem jāizraksta rēķini: {count} ({periods}). Aptuvenā summa bez PVN: {amounts}.",
    "cmp.contract.period_count.one": "{count} periods",
    "cmp.contract.period_count.few": "{count} periodi",
    "cmp.contract.period_count.many": "{count} periodu",
    "cmp.contract.skip_count": "Līgumi, kurus Books izlaidīs: {n}. Iemesli: {reasons}.",
    "cmp.contract.nothing_count": "Līgumi ar nulles summu: {n}.",
    "cmp.contract.current.one": "{count} līgumam nav periodu, par kuriem jāizraksta rēķins.",
    "cmp.contract.current.few": "{count} līgumiem nav periodu, par kuriem jāizraksta rēķins.",
    "cmp.contract.current.many": "{count} līgumiem nav periodu, par kuriem jāizraksta rēķins.",
    "cmp.contract.never": "Līgumi, par kuriem jāizraksta rēķins, bet ne līgumā, ne tā rindās nav pēdējā rēķina datuma: {n}. Iespējams, par šādiem līgumiem rēķins nekad nav izrakstīts.",
    "cmp.contract.old_gaps": "Par vecākiem periodiem uzņēmums, iespējams, ir izrakstījis rēķinus citā veidā. Veidojot rēķinus, Books var pārrēķināt cenas.",
    "cmp.contract.preview": "Līgumi, kas jāpārbauda Books atskaitē „Pēc līgumiem izrakstāmie rēķini”: {n}. Atskaites datumi var atšķirties no faktiskajiem rēķinu datumiem.",
    "cmp.contract.menu": "Programmā Books atveriet Norēķini pēc līgumiem > Funkcijas > Apkalpošana > Veidot līgumu rēķinus. Kā rēķina datuma perioda beigas norādiet {day}. Ar šo savienojumu šo funkciju nevar palaist.",
    "cmp.pay.title": "Rēķini neapstiprinātos maksājumos vai maksājumu uzdevumos",
    "cmp.pay.question": "Kuri neapmaksātie rēķini ir norādīti neapstiprinātos maksājumos, maksājumu uzdevumu melnrakstos vai bankai sagatavotos maksājumu uzdevumos?",
    "cmp.pay.spec.side": "Klienti (customers, pēc noklusējuma) vai piegādātāji (suppliers)",
    "cmp.pay.spec.invoice": "Mūsu rēķina numurs",
    "cmp.pay.spec.customer": "Klienta kods",
    "cmp.pay.spec.supplier": "Piegādātāja kods",
    "cmp.pay.bad": "Izvēlieties customers (klienti) vai suppliers (piegādātāji). Ja vajadzīgs, norādiet tikai atbilstošo kodu un pozitīvu rēķina numuru.",
    "cmp.pay.invoice": "Rēķins",
    "cmp.pay.supplier": "Piegādātājs",
    "cmp.pay.number": "Piegādātāja rēķina numurs",
    "cmp.pay.due": "Apmaksas termiņš",
    "cmp.pay.open": "Neapmaksātā summa",
    "cmp.pay.on_pay": "Summa maksājumu uzdevumos",
    "cmp.pay.currency": "Valūta",
    "cmp.pay.payments": "Maksājumu uzdevumi",
    "cmp.pay.note": "Piezīme",
    "cmp.pay.customer": "Klients",
    "cmp.pay.on_rec": "Summa maksājumos",
    "cmp.pay.receipts": "Maksājumi",
    "cmp.pay.absent": "Rēķins {n} nav norādīts nevienā neapstiprinātā maksājumā. Neapmaksātā summa: {amount}.",
    "cmp.pay.absent_buy": "Ienākošais rēķins {n} nav norādīts nevienā neapstiprinātā maksājuma uzdevumā. Neapmaksātā summa: {amount}.",
    "cmp.pay.not_listed": "Rēķinu {n} neatradu ne atlasītajos dokumentos, ne neapmaksāto rēķinu sarakstā.",
    "cmp.pay.more": " un vēl {n}",
    "cmp.pay.conflict": "Rēķinam {n} norādītas dažādas valūtas. Pārbaudiet summas programmā Books.",
    "cmp.pay.draft": "melnraksts",
    "cmp.pay.part": "daļēji",
    "cmp.pay.over": "vairāk nekā neapmaksātā summa, iespējama dubulta ievade",
    "cmp.pay.odd": "Rēķins {n}: ievadītā summa {on}, neapmaksātā summa {due} ({kind}).",
    "cmp.pay.ordered": "maksājuma uzdevums sagatavots bankai, vēl nav izpildīts (daļa summas)",
    "cmp.pay.hidden": "maksājuma uzdevums sagatavots bankai, vēl nav izpildīts (visa summa, rēķins vairs nav neapmaksāto rēķinu sarakstā)",
    "cmp.pay.owed": "Rēķins {n} ir iekļauts bankai sagatavotā maksājuma uzdevumā. Books rāda neapmaksāto summu {open}. Līdz apstiprināšanai parāds piegādātājam ir {owed}.",
    "cmp.pay.drafts": "Neapmaksātie ienākošie rēķini maksājumu uzdevumu melnrakstos: {n} no {total}. Dokumenti: {docs}. Segšanai paredzētā summa: {debt}.",
    "cmp.pay.one_draft": "Dokumenti, kuros iekļauts ienākošais rēķins {n}: {docs}. Segšanai paredzētā summa: {debt}.",
    "cmp.pay.sales": "Neapmaksātie rēķini neapstiprinātos maksājumos: {n} no {total}. Dokumenti: {docs}. Segšanai paredzētā summa: {debt}.",
    "cmp.pay.one_sale": "Dokumenti, kuros iekļauts rēķins {n}: {docs}. Segšanai paredzētā summa: {debt}. Books uzskata rēķinu par neapmaksātu līdz maksājuma apstiprināšanai.",
    "cmp.pay.orders": "Neapstiprināto bankai sagatavoto maksājumu uzdevumu skaits: {docs}. Tajos norādītie ienākošie rēķini: {n} ({amount}). Ar nokavētu termiņu: {late}.",
    "cmp.pay.late": "Ar nokavētu termiņu: {n}.",
    "cmp.pay.remind": "Ar nokavētu termiņu: {n}. Līdz maksājuma apstiprināšanai kavēts rēķins paliek kavēto rēķinu sarakstā. Pirms sūtāt atgādinājumus, pārbaudiet un apstipriniet maksājumus.",
    "cmp.pay.none": "Neatradu neapstiprinātus maksājumus, kuros būtu norādīti neapmaksāti rēķini.",
    "cmp.pay.no_pay": "Neatradu neapstiprinātus maksājumu uzdevumus ar šiem rēķiniem.",
    "cmp.pay.stale": "Par šiem rēķiniem nekas vairs nav jāmaksā (rēķins – dokuments): {rows}. Pārbaudiet pirms apstiprināšanas, citādi jau apmaksāts rēķins tiks pārmaksāts.",
    "cmp.pay.age": "Maksājumu vecums: {days} d. Vecāki par 30 dienām: {old}.",
    "cmp.pay.draft_age": "Maksājumu uzdevumu melnrakstu vecums: {days} d. Vecāki par 30 dienām: {old}.",
    "cmp.pay.order_age": "Bankai sagatavoto maksājumu uzdevumu vecums: {days} d. Vecāki par 30 dienām: {old}.",
    "cmp.pay.advance": "Aprēķinā neiekļautās priekšapmaksas rindas bez rēķina: {n} ({amount}).",
    "cmp.pay.account": "Aprēķinā neiekļautās rindas bez rēķina: {n}.",
    "cmp.ein.title": "Saņemtie e-rēķini, kuriem vēl nav izveidots ienākošais rēķins",
    "cmp.ein.question": "Kuri saņemtie piegādātāju e-rēķini vēl nav apstrādāti vai ir saņemti divreiz?",
    "cmp.ein.spec.supplier": "Piegādātāja kods vai nosaukuma daļa",
    "cmp.ein.spec.since": "Rēķina datums no",
    "cmp.ein.bad": "Norādiet piegādātāja kodu vai nosaukumu. Rēķina datumu ievadiet formātā YYYY-MM-DD.",
    "cmp.ein.date": "Datums",
    "cmp.ein.supplier": "Piegādātājs",
    "cmp.ein.number": "Piegādātāja rēķina numurs",
    "cmp.ein.total": "Kopā",
    "cmp.ein.currency": "Valūta",
    "cmp.ein.due": "Apmaksas termiņš",
    "cmp.ein.state": "Statuss",
    "cmp.ein.empty": "Šim uzņēmumam programmā Books nav piegādātāju e-rēķinu.",
    "cmp.ein.none": "Atlasē neatradu neapstrādātus piegādātāju e-rēķinus.",
    "cmp.ein.link": "neatbilstoša sasaiste",
    "cmp.ein.waiting": "gaida apstrādi",
    "cmp.ein.twice": "saņemts divreiz",
    "cmp.ein.copies": "kopiju skaits: {n}",
    "cmp.ein.credit": "kredītrēķins",
    "cmp.ein.summary": "Gaida apstrādi: {invoices} ({records}). Kopā: {amount}. Vairākkārt saņemtie rēķini: {repeated}.",
    "cmp.ein.credits": "No kopsummas atņēmu {amount} ({credits}).",
    "cmp.ein.credit_count.one": "{count} kredītrēķins",
    "cmp.ein.credit_count.few": "{count} kredītrēķini",
    "cmp.ein.credit_count.many": "{count} kredītrēķinu",
    "cmp.ein.late": "Ar nokavētu termiņu: {n}. Senākā rēķina datums ir {day} (pirms {days} d.).",
    "cmp.ein.manual": "Jau ievadīti manuāli (iekavās ienākošo rēķinu numuri): {numbers}. Books šos e-rēķinus neatzīmē kā apstrādātus.",
    "cmp.ein.bad_links": "Atzīmēti kā apstrādāti, bet sasaiste neatbilst ({n}): {numbers}. Pārbaudiet programmā Books.",
    "cmp.ein.handled": "Jau apstrādāti ({n}): {numbers}.",
    "cmp.ein.rejected": "Books atzīmēja kā noraidītus ({n}): {numbers}.",
    "cmp.ein.others": "Tāds pats numurs citam piegādātājam: {numbers}.",
    "cmp.ein.unmatched": "Numurs jau ir izmantots ienākošajā rēķinā, bet neizdevās atrast atbilstošo piegādātāju ({n}): {numbers}. Pārbaudiet programmā Books.",
    "cmp.ein.unchecked": "Šos rēķinu numurus nevaru pārbaudīt: {numbers}.",
    "cmp.ein.blank": "Izlaidu tukšos ierakstus bez piegādātāja, numura un kopsummas. Ierakstu skaits: {n}.",
    "cmp.pay.pay.one": "{count} maksājuma uzdevums",
    "cmp.pay.pay.few": "{count} maksājumu uzdevumi",
    "cmp.pay.pay.many": "{count} maksājumu uzdevumu",
    "cmp.pay.rec.one": "{count} maksājums",
    "cmp.pay.rec.few": "{count} maksājumi",
    "cmp.pay.rec.many": "{count} maksājumu",
    "cmp.pay.receipts_doc.one": "{count} neapstiprināts maksājums",
    "cmp.pay.receipts_doc.few": "{count} neapstiprināti maksājumi",
    "cmp.pay.receipts_doc.many": "{count} neapstiprinātu maksājumu",
    "cmp.pay.drafts_doc.one": "{count} maksājuma uzdevuma melnraksts",
    "cmp.pay.drafts_doc.few": "{count} maksājumu uzdevumu melnraksti",
    "cmp.pay.drafts_doc.many": "{count} maksājumu uzdevumu melnrakstu",
    "cmp.ein.invoices.one": "{count} piegādātāja rēķins",
    "cmp.ein.invoices.few": "{count} piegādātāju rēķini",
    "cmp.ein.invoices.many": "{count} piegādātāju rēķinu",
    "cmp.ein.records.one": "{count} ieraksts",
    "cmp.ein.records.few": "{count} ieraksti",
    "cmp.ein.records.many": "{count} ierakstu",
    "cmp.ledger.title": "Rēķinu žurnāla un bilances konta salīdzinājums",
    "cmp.ledger.side": "Rēķinu žurnāls",
    "cmp.ledger.customers": "Neapmaksāto rēķinu žurnāls",
    "cmp.ledger.suppliers": "Neapmaksāto ienākošo rēķinu žurnāls",
    "cmp.ledger.account": "Kontroles konts",
    "cmp.ledger.cause": "Iemesls",
    "cmp.ledger.document": "Dokuments",
    "cmp.ledger.date": "Datums",
    "cmp.ledger.contact": "Kontakts",
    "cmp.ledger.name": "Nosaukums",
    "cmp.ledger.normal": "Vai tas ir normāli?",
    "cmp.ledger.on_account": "Kontā",
    "cmp.ledger.in_ledger": "Žurnālā",
    "cmp.ledger.difference": "Starpība",
    "cmp.ledger.yes": "jā",
    "cmp.ledger.can_be": "var būt",
    "cmp.ledger.no": "nē",
    "cmp.ledger.not_known": "nav zināms",
    "cmp.ledger.action": "Kas jādara",
    "cmp.ledger.bad_side": "Laukā side izvēlieties customers vai suppliers.",
    "cmp.ledger.bad_account": "Ievadiet viena konta kodu.",
    "cmp.ledger.bad_date": "Ievadiet šodienas vai agrāku datumu formātā YYYY-MM-DD.",
    "cmp.ledger.no_report": "Šajā atskaišu sarakstā bilance nav pieejama.",
    "cmp.ledger.invalid": "Neizdevās nolasīt no Books saņemto summu.",
    "cmp.ledger.no_account": "Ievadiet vienu kontroles kontu. Konts nebija norādīts ne iestatījumos, ne rēķinos.",
    "cmp.ledger.sign": "Pēc grāmatojumiem nevarēja pārbaudīt saistību atlikuma zīmi. Salīdzinājumā izmantota bilancē redzamā zīme.",
    "cmp.ledger.absent": "Bilancē nebija redzams kontroles konts ({codes}). Pārbaudiet bilances definīciju.",
    "cmp.ledger.calendar": "Finanšu gada dati nebija pieejami. Salīdzinājumā izmantots kalendārais gads.",
    "cmp.ledger.whole": "Konta atlikums attiecas tikai uz norādīto kontu. Žurnāla kopsumma aptver visu žurnālu.",
    "cmp.ledger.fallback": "Iestatījumos nebija norādīti kontroles konti. Salīdzinājumā izmantoti rēķinos norādītie konti.",
    "cmp.ledger.changed": "Grāmatojumu skaits mainījās arī otrās pārbaudes laikā. Atkārtojiet salīdzinājumu.",
    "cmp.ledger.count_limit": "Grāmatojumu skaits sasniedza nolasīšanas limitu. Jauni grāmatojumi varēja palikt nepamanīti.",
    "cmp.ledger.limit": "Pat pēdējā mēneša ierakstu skaits pārsniedza nolasīšanas limitu. Dokumenti netika salīdzināti. Redzamas tikai kopsummas.",
    "cmp.ledger.shorter": "Visa perioda ierakstu skaits pārsniedza nolasīšanas limitu. Dokumenti salīdzināti no {start}.",
    "cmp.ledger.unread": "Salīdzinājums ir nepilnīgs, jo Books neatgrieza visus dokumentus.",
    "cmp.ledger.no_years": "Books neatgrieza finanšu gadus, tāpēc salīdzinājumu par agrāku datumu nevar veikt. Pieprasiet salīdzinājumu uz šodienu.",
    "cmp.ledger.earlier": "Iepriekš šajā finanšu gadā veikto grāmatojumu bija pārāk daudz, lai tos visus nolasītu. Maksājumu bez rēķina kopsumma var būt nepilnīga.",
    "cmp.ledger.unknown": "Neizdevās aprēķināt vēlāko ierakstu summu. Žurnāla kopsumma un starpība šajā datumā nav zināmas.",
    "cmp.ledger.currency": "Valūtas kursa starpības, pārvērtēšanas, norakstījumi un summas otrajā bāzes valūtā var parādīties kā grāmatojumi vai palikt neizskaidroti.",
    "cmp.ledger.equal": "Uz {day} konta {account} ({name}) atlikums sakrīt ar neapmaksāto rēķinu kopsummu. Abas summas ir {account_total}.",
    "cmp.ledger.summary": "Konta {account} ({name}) atlikums uz {day}: {account_total}. Neapmaksātie rēķini kopā: {open_invoices}. Starpība: {difference}. Atrasts dokumentos: {found_in_documents}. Pārejoša starpība, nekas nav jālabo: {normal_timing}. Zināms, kur starpība radās, bet nav zināms iemesls: {cause_unknown}. Nav atrasts: {not_located}.",
    "cmp.ledger.timing": "Nekas nav jālabo. Starpība ir pārejoša.",
    "cmp.ledger.only_prepayments": "Nekas nav jālabo. Starpību rada tikai priekšapmaksas vai maksājumi bez rēķina.",
    "cmp.ledger.report_difference": "Žurnāla atskaitē no neapmaksāto rēķinu kopsummas atskaita priekšapmaksas un maksājumus bez rēķina.",
    "cmp.ledger.account_line": "Konta {code} ({name}) atlikums: {amount}. Neapmaksātie rēķini kopā: {opened}. Starpība: {difference}.",
    "cmp.ledger.sales_report": "Neapmaksāto rēķinu žurnāls",
    "cmp.ledger.purchase_report": "Neapmaksāto ienākošo rēķinu žurnāls",
    "cmp.ledger.report": "Neizmantotās priekšapmaksas: {prepayments}, maksājumi bez rēķina: {on_account}. Atskaites „{report}” kopsumma: {report_total}.",
    "cmp.ledger.no_prepayments": "Neizdevās nolasīt neizmantotās priekšapmaksas. Atskaites „{report}” kopsumma nav zināma.",
    "cmp.ledger.dated": "Ja izvēlēts agrāks datums, atskaites kopsumma šeit ir aptuvena. To var mainīt vēlāk izmantotās priekšapmaksas, kredītrēķini un valūtas kursi.",
    "cmp.ledger.ai": "Norāde mākslīgajam intelektam: atlikumam nav grāmatojuma. Nemeklējiet iemeslu citās atskaitēs.",
    "cmp.ledger.sales_credit": "Realizācijas kredītrēķins",
    "cmp.ledger.purchase_credit": "Ienākošais kredītrēķins",
    "cmp.ledger.201": "Realizācijas rēķins",
    "cmp.ledger.202": "Maksājums",
    "cmp.ledger.203": "Ienākošais rēķins",
    "cmp.ledger.204": "Maksājuma uzdevums",
    "cmp.ledger.FBVc": "Sākuma saldo",
    "cmp.ledger.journal": "Grāmatojums",
    "cmp.ledger.other": "Dokuments",
    "cmp.ledger.journal_no_contact": "Grāmatojums kontā bez kontakta",
    "cmp.ledger.journal_no_invoice": "Grāmatojums ar kontaktu, bet bez rēķina",
    "cmp.ledger.payment_ordered": "Maksājuma uzdevums piegādātājam ir dots, bet nav apstiprināts",
    "cmp.ledger.other_account": "Rēķins iegrāmatots citā kontā",
    "cmp.ledger.changed_transaction": "Grāmatojums atšķiras no dokumenta",
    "cmp.ledger.no_transaction": "Apstiprinātam dokumentam, visticamāk, nav grāmatojuma",
    "cmp.ledger.different_dates": "Atšķirīgi datumi",
    "cmp.ledger.credit_missing_invoice": "Kredītrēķinā norādītais rēķins neeksistē",
    "cmp.ledger.credit_unconfirmed_invoice": "Kredītrēķinā norādītais rēķins nav apstiprināts",
    "cmp.ledger.credit_other_contact": "Kredītrēķins attiecas uz cita klienta rēķinu",
    "cmp.ledger.opening": "Sākuma saldo grāmatojums",
    "cmp.ledger.balance_without_transaction": "Bilancē bez grāmatojuma",
    "cmp.ledger.before_window": "Pirms {date}",
    "cmp.ledger.prepayment": "Kontā ir ienākošā maksājuma rinda bez rēķina (priekšapmaksa)",
    "cmp.ledger.other_document": "Grāmatojums, visticamāk, izveidots no cita veida dokumenta",
    "cmp.ledger.no_effect": "Grāmatojumam, visticamāk, nav atbilstoša ieraksta žurnālā",
    "cmp.ledger.supplier_prepayment": "Kontā ir maksājuma uzdevuma rinda bez rēķina (priekšapmaksa)",
    "cmp.ledger.supplier_credit": "Kredītrēķins attiecas uz cita piegādātāja rēķinu",
    "cmp.ledger.do.journal_no_contact": "Ja grāmatojums attiecas uz rēķinu, tā vietā ievadiet maksājumu vai kredītrēķinu un stornējiet grāmatojumu (Finanses > Grāmatojumi).",
    "cmp.ledger.do.supplier_journal_no_contact": "Ja grāmatojums attiecas uz rēķinu, tā vietā ievadiet maksājuma uzdevumu vai kredītrēķinu un stornējiet grāmatojumu (Finanses > Grāmatojumi).",
    "cmp.ledger.do.journal_no_invoice": "Atskaitē Neapmaksāto rēķinu žurnāls šī summa parādās kā saņemts maksājums bez rēķina. Ja tā bija paredzēts, neko nemainiet.",
    "cmp.ledger.do.supplier_journal_no_invoice": "Atskaitē Neapmaksāto ienākošo rēķinu žurnāls šī summa parādās kā veikts maksājums bez rēķina. Ja tā bija paredzēts, neko nemainiet.",
    "cmp.ledger.do.payment_ordered": "Kad banka ir izpildījusi maksājumu, maksājuma uzdevumā atzīmējiet Apstiprināts (Piegādātāji > Maksājumu uzdevumi).",
    "cmp.ledger.do.other_account": "Ja konts {other_account} nebija paredzēts, izrakstiet kredītrēķinu un izveidojiet jaunu rēķinu.",
    "cmp.ledger.do.changed_transaction": "Atveriet dokumenta grāmatojumu un pārbaudiet, kura summa ir pareiza (grāmatojumā {posted}, dokumentā {document}).",
    "cmp.ledger.do.no_transaction": "Ja dokuments nav sākuma saldo rēķins ar datumu pirms iestatījumā Grāmatojumi no apakšsistēmām norādītā sākuma datuma, izveidojiet grāmatojumu ar apkalpošanas funkciju Veidot Finanšu grāmatojumus.",
    "cmp.ledger.do.different_dates": "Starpība pastāv tikai starp dokumenta datumu un grāmatojuma datumu. Ja tā bija paredzēts, nekas nav jālabo.",
    "cmp.ledger.do.credit_missing_invoice": "Pārbaudiet kredītrēķinā norādīto kreditējamā rēķina numuru ({invoice}) un izlabojiet to ar jaunu kredītrēķinu.",
    "cmp.ledger.do.credit_unconfirmed_invoice": "Apstipriniet rēķinu {invoice} vai izlabojiet kredītrēķinu.",
    "cmp.ledger.do.credit_other_contact": "Kopsumma ir pareiza, bet abu klientu atlikumi nav pareizi. Labojiet tos tikai tad, ja tā nebija paredzēts.",
    "cmp.ledger.do.supplier_credit_other_contact": "Kopsumma ir pareiza, bet abu piegādātāju atlikumi nav pareizi. Labojiet tos tikai tad, ja tā nebija paredzēts.",
    "cmp.ledger.do.opening": "Salīdziniet konta sākuma saldo (Finanses > Iestatījumi > Sākuma saldo) ar sākumā ievadītajiem neapmaksātajiem rēķiniem.",
    "cmp.ledger.do.balance_without_transaction": "Šeit iemeslu nevar noteikt. Sazinieties ar Books atbalsta dienestu.",
    "cmp.ledger.do.before_window": "Lai redzētu attiecīgā gada dokumentus, pieprasiet to pašu salīdzinājumu uz {previous}.",
    "cmp.ledger.do.prepayment": "Nekas nav jālabo. Starpība saglabājas, līdz priekšapmaksu piesaista rēķinam.",
    "cmp.ledger.do.other_document": "Atveriet grāmatojumu un pārbaudiet, no kura dokumenta tas izveidots.",
    "cmp.column.measure": "Rādītājs",
    "cmp.excel.month": "Mēnesis",
    "cmp.month.title": "Mēneša pārskats",
    "cmp.month.question": "Kā pagāja iepriekšējais mēnesis? Kā uzņēmumam klājas šomēnes? Kopsavilkums īpašniekam.",
    "cmp.month.setting": "Mēnesis formātā YYYY-MM (pēc noklusējuma pēdējais pilnais mēnesis)",
    "cmp.month.invalid": "Ievadiet mēnesi formātā YYYY-MM. Salīdzinājumam jābūt pieejamam arī iepriekšējam gadam.",
    "cmp.month.future": "Izvēlieties šo vai agrāku mēnesi.",
    "cmp.month.no_sum": "Šos rādītājus nevar summēt, jo tiem ir dažādas mērvienības.",
    "cmp.month.no_group": "Šos rādītājus nevar grupēt, jo tiem ir dažādas mērvienības.",
    "cmp.month.warning": "Šī tabula nav peļņas vai zaudējumu aprēķins. Ienākošo rēķinu summu nevar atņemt no realizācijas summas.",
    "cmp.month.unfinished": "Dati līdz {end} ieskaitot. Salīdzinājuma periodi: no {before_start} līdz {before} un no {last_start} līdz {last}.",
    "cmp.month.change": "Izmaiņas rāda, kā mēnesis {month} atšķiras no tā paša mēneša pērn.",
    "cmp.month.points": "Bruto peļņas maržas izmaiņas norādītas procentpunktos.",
    "cmp.month.sales": "Realizācija bez PVN",
    "cmp.month.customers": "Klienti, kuriem izrakstīti rēķini",
    "cmp.month.margin": "Bruto peļņas marža %",
    "cmp.month.undefined": "Bruto peļņas maržu nevar aprēķināt, jo visos trīs periodos neto realizācija bija nulle vai negatīva.",
    "cmp.month.purchases": "Ienākošie rēķini bez PVN (preces un izmaksas)",
    "cmp.month.now": "Patlaban",
    "cmp.month.as_of": "Atlikumi norādīti uz šo brīdi, nevis uz mēneša beigām.",
    "cmp.month.ar": "Klientu parādi",
    "cmp.month.ar_overdue": "Kavētie klientu parādi",
    "cmp.month.ap": "Parādi piegādātājiem",
    "cmp.month.ap_overdue": "Kavētie parādi piegādātājiem",
    "cmp.month.money": "Nauda bankā un kasē",
    "cmp.month.accounts": "Atlikums aprēķināts pēc grāmatvedības datiem par kontiem {accounts}. Vēl neievadītie maksājumi un maksājumu uzdevumi nav iekļauti.",
    "cmp.month.no_balance": "Books nesniedza atlikumu šādiem kontiem: {accounts}. Parasti tas nozīmē, ka tajos nav grāmatojumu.",
    "cmp.month.stock": "Krājumu vērtība",
    "cmp.month.base": "Bāzes valūta",
    "cmp.month.no_cost": "Bruto peļņa un tās marža nav parādītas, jo nevienā rēķinā vai kredītrēķinā nebija norādīta pašizmaksa.",
    "cmp.month.blank_cost": "Trūkst pašizmaksas datu, tāpēc bruto peļņas un maržas ailes ir tukšas ({months}).",
    "cmp.month.partial_cost.one": "{month} (rēķini bez izmaksām: {count} no {total}, summa bez PVN: {net})",
    "cmp.month.partial_cost.few": "{month} (rēķini bez izmaksām: {count} no {total}, summa bez PVN: {net})",
    "cmp.month.partial_cost.many": "{month} (rēķini bez izmaksām: {count} no {total}, summa bez PVN: {net})",
    "cmp.month.no_field": "Bruto peļņa un tās marža nav pieejamas, jo Books nevarēja pārbaudīt rēķina bruto peļņu (TotGP).",
    "cmp.month.draft_rate": "Neapstiprināto ienākošo rēķinu summa bez PVN nav zināma, jo trūkst valūtas kursa.",
    "cmp.month.zero": "{part}: vērtība bija nulle, tāpēc rinda nav iekļauta.",
    "cmp.month.skip": "{part}: šī daļa nav iekļauta. {why}",
    "cmp.month.timeout": "Nepietika laika, lai pabeigtu šo daļu.",
    "cmp.month.access": "Šim lietotājam nav piekļuves tiesību.",
    "cmp.month.unavailable": "No Books neizdevās iegūt izmantojamu rezultātu.",
    "cmp.month.fields": "Books nevarēja pārbaudīt nepieciešamos laukus.",
    "cmp.month.report": "Ar šo lietotāja kontu nevar izveidot šo atskaiti.",
    "cmp.month.sales_count": "Realizācija par {month}. {invoices}, {credits}{customers}.",
    "cmp.month.purchase_count": "Mēneša {month} ienākošo rēķinu summas ir bez PVN. Iekļauti apstiprinātie rēķini pēc grāmatojuma datuma. {drafts}",
    "cmp.month.next": "Realizāciju pa klientiem vai artikuliem rāda MCP/sales-by-month. Iepirkumus pa piegādātājiem rāda MCP/purchases-by-month. Mēneša rezultātu rāda NL/profit-loss. Lai redzētu, kuri klienti kavē maksājumus, skatiet reģistru ARVc pēc samaksas termiņa.",
    "cmp.month.invoices.one": "Rēķinu skaits: {count}",
    "cmp.month.invoices.few": "Rēķinu skaits: {count}",
    "cmp.month.invoices.many": "Rēķinu skaits: {count}",
    "cmp.month.credits.one": "kredītrēķinu skaits: {count}",
    "cmp.month.credits.few": "kredītrēķinu skaits: {count}",
    "cmp.month.credits.many": "kredītrēķinu skaits: {count}",
    "cmp.month.clients.one": " (klientu skaits: {count})",
    "cmp.month.clients.few": " (klientu skaits: {count})",
    "cmp.month.clients.many": " (klientu skaits: {count})",
    "cmp.gp.title": "Bruto peļņa pa mēnešiem",
    "cmp.gp.question": "Salīdziniet bruto peļņu un tās maržu ar iepriekšējo gadu pa mēnešiem, klientiem, artikulu grupām, artikuliem vai pārdevējiem.",
    "cmp.column.gp_cost": "Izmaksas",
    "cmp.column.profit": "Bruto peļņa",
    "cmp.column.margin": "Marža %",
    "cmp.column.last_profit": "Bruto peļņa pērn",
    "cmp.column.last_margin": "Marža % pērn",
    "cmp.column.profit_change": "Bruto peļņas izmaiņas",
    "cmp.month.negative": "Ja iepriekšējā gada vērtība bija negatīva, aile Izmaiņas % paliek tukša.",
    "cmp.gp.no_sum": "Procentus nevar summēt.",
    "cmp.gp.unverified": "Books neatgrieza ne lauku sarakstu, ne lauka {field} vērtības. Nevaru noteikt, vai bruto peļņa ir nulle vai lauks nav pieejams.",
    "cmp.gp.basis": "Izmaksu pamatā ir pašizmaksa, kas artikula kartītē bija spēkā rēķina datumā. Aprēķinā neizmanto grāmatvedībā uzskaitītās krājumu izmaksas pēc FIFO metodes. Lai iegūtu tās pašas summas Books atskaitē BP pārskats pa rēķiniem, izvēlieties tikai apstiprinātos rēķinus. Iekļaujiet parastos rēķinus, skaidras naudas rēķinus un kredītrēķinus. Izmaksu aprēķinam izvēlieties Pašizmaksa.",
    "cmp.gp.cost": "Maksa par pārvadājumiem un rindas bez artikula ietilpst realizācijā, bet nepalielina bruto peļņu. Tāpēc tās samazina maržu. Artikulam bez pašizmaksas marža ir 100 %.",
    "cmp.gp.summary.one": "Nav iekļauts {count} neapstiprināts perioda rēķins. Summa bez PVN: {net}.",
    "cmp.gp.summary.few": "Nav iekļauti {count} neapstiprināti perioda rēķini. Kopsumma bez PVN: {net}.",
    "cmp.gp.summary.many": "Neiekļauto neapstiprināto perioda rēķinu skaits: {count}. Kopsumma bez PVN: {net}.",
    "cmp.gp.shared": "Katrs darījums, kurā šis pārdevējs piedalās kopā ar citiem pārdevējiem, ir iekļauts pilnā apmērā.",
    "cmp.gp.no_cost.single": "Rēķini bez izmaksām: 1 no 1. Summa bez PVN: {net}.",
    "cmp.gp.no_cost.one": "Rēķini bez izmaksām: {count} no {total}. Summa bez PVN: {net}.",
    "cmp.gp.no_cost.few": "Rēķini bez izmaksām: {count} no {total}. Kopsumma bez PVN: {net}.",
    "cmp.gp.no_cost.many": "Rēķini bez izmaksām: {count} no {total}. Kopsumma bez PVN: {net}.",
    "cmp.gp.all_no_cost": "Maržu nevar novērtēt.",
    "cmp.gp.missing.one": "Šajā periodā ir {count} rinda bez pašizmaksas. Kopējā realizācijas summa bez PVN rindām bez pašizmaksas ir {net}.",
    "cmp.gp.missing.few": "Šajā periodā ir {count} rindas bez pašizmaksas. Realizācijas kopsumma bez PVN šajās rindās ir {net}.",
    "cmp.gp.missing.many": "Rindu skaits bez pašizmaksas šajā periodā: {count}. Realizācijas kopsumma bez PVN šajās rindās: {net}.",
    "cmp.gp.split": "Ja strukturētais artikuls ir sadalīts sastāvdaļās, tā marža ir 100 %. Izmaksas sastāvdaļu rindās redzamas kā negatīva bruto peļņa. Skatiet šīs rindas kopā.",
    "cmp.gp.fifo": "FIFO izmaksas katram rēķinam (izvēle \"Queued Cost\"). Ja preču nosūtīšana un rēķins ir dažādos mēnešos, mēneša izmaksas atšķiras no summas izmaksu kontā. Periodam no {start} līdz {end} izpildiet run_report(id=\"SL/gp-invoices\", spec) katram mēnesim atsevišķi. Sāciet ar iestatījumiem sStartDate={start}, sEndDate={first_end}, flags[11]=1, flags[1]=0, flags[5]=1. Pakalpojumiem un rēķiniem par vēl nenosūtītām precēm šī atskaite rāda 100 % maržu.",
    "balance.account": "Konts",
    "balance.balance": "Saldo",
    "balance.names": "Nosaukumi",
    "balance.payment_modes": "Maksājumu veidi",

    "books.ivvc.invtype.3": "Kredītrēķins",

    "cmp.sales.title": "Realizācija pa mēnešiem",
    "cmp.purchases.title": "Iepirkumi pa mēnešiem",
    "cmp.stock.title": "Noliktavā esošie artikuli, kas nav pārdoti",
    "cmp.orders.title": "Atvērtie klientu pasūtījumi un atlikumi noliktavā",
    "cmp.prices.title": "Cenu lapu cenas zem pašizmaksas",
    "cmp.customers.title": "Klienti bez rēķiniem",
    "cmp.column.item": "Artikuls",
    "cmp.column.name": "Nosaukums",
    "cmp.column.unit": "Mērvienība",
    "cmp.column.stock": "Noliktavā",
    "cmp.column.value": "Vērtība",
    "cmp.column.closed": "Slēgts",
    "cmp.column.month": "Mēnesis",
    "cmp.column.sales": "Realizācija",
    "cmp.column.purchases": "Iepirkumi",
    "cmp.column.code": "Kods",
    "cmp.column.total": "Kopā",
    "cmp.column.last_month": "Tas pats mēnesis pērn",
    "cmp.column.last_period": "Tas pats periods pērn",
    "cmp.column.change": "Izmaiņas",
    "cmp.column.change_percent": "Izmaiņas %",
    "cmp.column.deliver": "Jānosūta",
    "cmp.column.unconfirmed": "T. sk. neapstiprinātajos klientu pasūtījumos",
    "cmp.column.short": "Pašlaik trūkst",
    "cmp.column.on_order": "Pasūtīts piegādātājiem",
    "cmp.column.planned": "T. sk. neapstiprinātajos pasūtījumos piegādātājiem",
    "cmp.column.buy": "Jāiepērk",
    "cmp.column.orders": "Pasūtījumi ar iztrūkumu",
    "cmp.column.warehouse": "Noliktava",
    "cmp.column.free": "Brīvs citās noliktavās",
    "cmp.column.price_list": "Cenu lapa",
    "cmp.column.customer": "Klients",
    "cmp.column.price": "Cena",
    "cmp.column.cost": "Pašizmaksa",
    "cmp.column.difference": "Starpība",
    "cmp.column.includes_vat": "Cenā iekļauts PVN",
    "cmp.column.customer_name": "Nosaukums",
    "cmp.column.created": "Izveidots",
    "cmp.column.unconfirmed_invoice": "Neapstiprināts rēķins",
    "cmp.yes": "jā",
    "cmp.no": "nē",
    "cmp.no_item": "(bez artikula)",
    "cmp.none": "(nav)",
    "cmp.spec.per_warehouse": "Laukā per_warehouse norādiet yes vai no.",
    "cmp.spec.warehouse": "Norādiet vienas noliktavas kodu.",
    "cmp.spec.date": "Laukā {name} ievadiet datumu formātā YYYY-MM-DD.",
    "cmp.spec.invalid": "Laukā {name} norādīts nederīgs datums.",
    "cmp.spec.order": "Datums laukā sStartDate nedrīkst būt vēlāks par datumu laukā sEndDate.",
    "cmp.spec.months": "Izvēlieties ne vairāk kā 12 kalendāros mēnešus.",
    "cmp.spec.by": "Laukā by izvēlieties vienu no šīm vērtībām: {choices}.",
    "cmp.spec.previous": "Laukā previous_year norādiet yes vai no.",
    "cmp.spec.year": "Šim sākuma datumam nav pieejams iepriekšējais gads.",
    "cmp.purchases.spec.date": "Laukā {name} ievadiet datumu formātā YYYY-MM-DD.",
    "cmp.purchases.spec.invalid": "Laukā {name} norādīts nederīgs datums.",
    "cmp.purchases.spec.order": "Datums laukā sStartDate nedrīkst būt vēlāks par datumu laukā sEndDate.",
    "cmp.purchases.spec.months": "Izvēlieties ne vairāk kā 12 kalendāros mēnešus.",
    "cmp.purchases.spec.by": "Laukā by izvēlieties vienu no šīm vērtībām: {choices}.",
    "cmp.purchases.spec.previous": "Laukā previous_year norādiet yes vai no.",
    "cmp.purchases.spec.year": "Šim sākuma datumam nav pieejams iepriekšējais gads.",
    "cmp.advice.omit": "Neiekļaujiet iepriekšējo gadu (previous_year: no).",
    "cmp.advice.shorten_or_omit": "Izvēlieties īsāku periodu vai neiekļaujiet iepriekšējo gadu (previous_year: no).",
    "cmp.advice.shorten": "Izvēlieties īsāku periodu.",
    "cmp.advice.month": "Salīdziniet datus pa mēnešiem (by: month).",
    "cmp.advice.item": "Izvēlieties vienu artikulu (f1).",
    "cmp.advice.price_list": "Izvēlieties vienu cenu lapu (f1).",
    "cmp.limit.lines.one": "Reģistrā {reg}{at} ir vairāk nekā {count} rinda. Neatkārtojiet šo pieprasījumu.",
    "cmp.limit.lines.few": "Reģistrā {reg}{at} ir vairāk nekā {count} rindas. Neatkārtojiet šo pieprasījumu.",
    "cmp.limit.lines.many": "Rindu skaits reģistrā {reg}{at} pārsniedz {count}. Neatkārtojiet šo pieprasījumu.",
    "cmp.limit.records.one": "Reģistrā {reg}{at} ir vairāk nekā {count} ieraksts. Neatkārtojiet šo pieprasījumu.",
    "cmp.limit.records.few": "Reģistrā {reg}{at} ir vairāk nekā {count} ieraksti. Neatkārtojiet šo pieprasījumu.",
    "cmp.limit.records.many": "Ierakstu skaits reģistrā {reg}{at} pārsniedz {count}. Neatkārtojiet šo pieprasījumu.",
    "cmp.timeout": "Beidzās reģistra {reg} nolasīšanai atvēlētais laiks. Vienai atbildei datu ir par daudz.",
    "cmp.slow": "Šoreiz Books atbildēja pārāk lēni. Vēlāk mēģiniet vēlreiz.",
    "cmp.incomplete.one": "Reģistru {reg} neizdevās nolasīt līdz galam{at}. Nolasīts {count} ieraksts.",
    "cmp.incomplete.few": "Reģistru {reg} neizdevās nolasīt līdz galam{at}. Nolasīti {count} ieraksti.",
    "cmp.incomplete.many": "Reģistru {reg} neizdevās nolasīt līdz galam{at}. Nolasīto ierakstu skaits: {count}.",
    "cmp.no_rows": "Neviena rinda neatbilst filtra nosacījumiem.",
    "cmp.groups.one": "Parādīto grupu skaits: {count}. {total}. Lai redzētu vairāk, precizējiet atlasi.",
    "cmp.groups.few": "Parādīto grupu skaits: {count}. {total}. Lai redzētu vairāk, precizējiet atlasi.",
    "cmp.groups.many": "Parādīto grupu skaits: {count}. {total}. Lai redzētu vairāk, precizējiet atlasi.",
    "cmp.groups.total.one": "Kopā {count} grupa",
    "cmp.groups.total.few": "Kopā {count} grupas",
    "cmp.groups.total.many": "Grupu kopskaits: {count}",
    "cmp.budget.one": "Parādīto rindu skaits: {count}. {total}. {limit}. Vairāk rindu neietilptu vienā atbildē. Kopsummās un grupās iekļautas visas atlasītās rindas. Lai redzētu pārējās, precizējiet atlasi ar where vai select.",
    "cmp.budget.few": "Parādīto rindu skaits: {count}. {total}. {limit}. Vairāk rindu neietilptu vienā atbildē. Kopsummās un grupās iekļautas visas atlasītās rindas. Lai redzētu pārējās, precizējiet atlasi ar where vai select.",
    "cmp.budget.many": "Parādīto rindu skaits: {count}. {total}. {limit}. Vairāk rindu neietilptu vienā atbildē. Kopsummās un grupās iekļautas visas atlasītās rindas. Lai redzētu pārējās, precizējiet atlasi ar where vai select.",
    "cmp.budget.limit.one": "Aptuvenais rakstzīmju ierobežojums vienai atbildei MI lietotnē: {count}",
    "cmp.budget.limit.few": "Aptuvenais rakstzīmju ierobežojums vienai atbildei MI lietotnē: {count}",
    "cmp.budget.limit.many": "Aptuvenais rakstzīmju ierobežojums vienai atbildei MI lietotnē: {count}",
    "cmp.budget.total.one": "Atlasei atbilst {count} rinda",
    "cmp.budget.total.few": "Atlasei atbilst {count} rindas",
    "cmp.budget.total.many": "Atlasei atbilstošo rindu skaits: {count}",
    "cmp.stock.unavailable": "Noliktavas atlikumu atskaite nebija pieejama. Parādīts tikai daudzums bez krājumu vērtības.",
    "cmp.stock.unknown.one": "Kopējā vērtībā nav iekļauts {count} artikuls, kura krājumu vērtība nav zināma.",
    "cmp.stock.unknown.few": "Kopējā vērtībā nav iekļauti {count} artikuli, kuru krājumu vērtība nav zināma.",
    "cmp.stock.unknown.many": "Artikuli ar nezināmu krājumu vērtību nav iekļauti kopsummā. Šādu artikulu skaits: {count}.",
    "cmp.stock.empty": "Noliktavā nav artikulu ar pozitīvu atlikumu, kas šajā periodā nebūtu pārdoti.",
    "cmp.stock.current": "Norādīts pašreizējais krājumu daudzums un to vērtība.",
    "cmp.stock.currency": "Bāzes valūta ir {currency}.",
    "cmp.stock.excluded.one": "Iekļauti arī slēgtie artikuli. Nav iekļauts {count} artikuls ar negatīvu atlikumu. {sold}.",
    "cmp.stock.excluded.few": "Iekļauti arī slēgtie artikuli. Nav iekļauti {count} artikuli ar negatīvu atlikumu. {sold}.",
    "cmp.stock.excluded.many": "Iekļauti arī slēgtie artikuli. Negatīva atlikuma dēļ neiekļauto artikulu skaits: {count}. {sold}.",
    "cmp.stock.sold.one": "Nav iekļauts arī {count} pārdots artikuls",
    "cmp.stock.sold.few": "Nav iekļauti arī {count} pārdoti artikuli",
    "cmp.stock.sold.many": "Neiekļauto pārdoto artikulu skaits: {count}",
    "cmp.stock.sale": "Artikuls uzskatāms par pārdotu, ja tā daudzums perioda apstiprinātā un neanulētā rēķinā ir pozitīvs. Kredītrēķins nav pārdošana un neatceļ iepriekšēju pārdošanu.",
    "cmp.sales.cutoff": "Periods vēl nav beidzies. Iepriekšējā gada realizācija iekļauta tikai līdz {cutoff} ieskaitot.",
    "cmp.purchases.cutoff": "Periods vēl nav beidzies. Iepriekšējā gada iepirkumi iekļauti tikai līdz {cutoff} ieskaitot.",
    "cmp.sales.empty": "Atlasē nav realizācijas darījumu.",
    "cmp.purchases.empty": "Atlasē nav iepirkumu.",
    "cmp.sales.basis": "Realizācijas summas norādītas bez PVN bāzes valūtā{label}. Pēc rēķina datuma iekļauti apstiprinātie un neanulētie realizācijas un skaidras naudas rēķini. Kredītrēķinu summas ir atskaitītas.",
    "cmp.sales.summary.one": "Nav iekļauts {count} neapstiprināts perioda rēķins.",
    "cmp.sales.summary.few": "Nav iekļauti {count} neapstiprināti perioda rēķini.",
    "cmp.sales.summary.many": "Neiekļauto neapstiprināto perioda rēķinu skaits: {count}.",
    "cmp.sales.shared": "Ja darījumā piedalījās vairāki pārdevēji, tas parādīts atsevišķā rindā ar visu pārdevēju kodiem.",
    "cmp.purchases.currency": "Summas norādītas bāzes valūtā ({base}).",
    "cmp.purchases.unknown": "Bāzes valūta nav zināma.",
    "cmp.purchases.basis": "Iepirkumu summas norādītas bez PVN. {currency} Pēc grāmatojuma datuma iekļauti apstiprinātie un neanulētie ienākošie rēķini. Kredītrēķinu summas ir atskaitītas.",
    "cmp.purchases.summary.one": "Nav iekļauts {count} neapstiprināts perioda ienākošais rēķins.",
    "cmp.purchases.summary.few": "Nav iekļauti {count} neapstiprināti perioda ienākošie rēķini.",
    "cmp.purchases.summary.many": "Neiekļauto neapstiprināto perioda ienākošo rēķinu skaits: {count}.",
    "cmp.purchases.excluded": "Nav iekļautas saņemtās preces, par kurām vēl nav rēķina, un izmaksas bez ienākošā rēķina.",
    "cmp.purchases.rates": "Ja rēķinā bija norādīta gan valūta, gan tās kurss, summa tika pārrēķināta. Ja kursa nebija, summa palika nemainīta.",
    "cmp.purchases.missing.one": "Trūkst valūtas kursa, tāpēc nav iekļauts {count} ienākošais rēķins.",
    "cmp.purchases.missing.few": "Trūkst valūtas kursa, tāpēc nav iekļauti {count} ienākošie rēķini.",
    "cmp.purchases.missing.many": "Valūtas kursa trūkuma dēļ neiekļauto ienākošo rēķinu skaits: {count}.",
    "cmp.purchases.other.one": "Nav iekļauta {count} cita veida rinda.",
    "cmp.purchases.other.few": "Nav iekļautas {count} cita veida rindas.",
    "cmp.purchases.other.many": "Neiekļauto citu veidu rindu skaits: {count}.",
    "cmp.orders.more.one": "{numbers} un vēl {count}",
    "cmp.orders.more.few": "{numbers} un vēl {count}",
    "cmp.orders.more.many": "{numbers} un vēl {count}",
    "cmp.orders.checked.one": "Pārbaudīts {count} artikuls. {orders}.",
    "cmp.orders.checked.few": "Pārbaudīti {count} artikuli. {orders}.",
    "cmp.orders.checked.many": "Pārbaudīto artikulu skaits: {count}. {orders}.",
    "cmp.orders.open.one": "Atlasē ir {count} atvērts klienta pasūtījums",
    "cmp.orders.open.few": "Atlasē ir {count} atvērti klientu pasūtījumi",
    "cmp.orders.open.many": "Atvērto klientu pasūtījumu skaits: {count}",
    "cmp.orders.covered": "Krājumu pietiek visiem atvērtajiem klientu pasūtījumiem.",
    "cmp.orders.covered_item": "Artikula {code} pietiek visiem atvērtajiem klientu pasūtījumiem.",
    "cmp.orders.covered_warehouse": "Noliktavā {warehouse} nevienam atvērtajam klienta pasūtījumam preču netrūkst.",
    "cmp.orders.covered_both": "Noliktavā {warehouse} nevienam atvērtajam klienta pasūtījumam artikula {code} netrūkst.",
    "cmp.orders.enough.one": "Krājumu pietiek, tāpēc nav iekļauts {count} artikuls. {excluded}.",
    "cmp.orders.enough.few": "Krājumu pietiek, tāpēc nav iekļauti {count} artikuli. {excluded}.",
    "cmp.orders.enough.many": "Pietiekama atlikuma dēļ neiekļauto artikulu skaits: {count}. {excluded}.",
    "cmp.orders.enough_split.one": "Krājumu pietiek, tāpēc nav iekļauta {count} artikula un noliktavas kombinācija. {excluded}.",
    "cmp.orders.enough_split.few": "Krājumu pietiek, tāpēc nav iekļautas {count} artikula un noliktavas kombinācijas. {excluded}.",
    "cmp.orders.enough_split.many": "Pietiekama atlikuma dēļ neiekļauto rindu skaits pa artikuliem un noliktavām: {count}. {excluded}.",
    "cmp.orders.excluded.one": "Nav iekļauts arī {count} artikuls, kas nav noliktavas artikuls",
    "cmp.orders.excluded.few": "Nav iekļauti arī {count} artikuli, kas nav noliktavas artikuli",
    "cmp.orders.excluded.many": "Neiekļauto artikulu skaits, kuri nav noliktavas artikuli: {count}",
    "cmp.orders.priority": "Iekļauti arī neapstiprinātie klientu pasūtījumi. Krājumus vispirms piešķir vecākajam pasūtījumam. No iepērkamā daudzuma atskaitīts vēl nesaņemtais daudzums atvērtajos pasūtījumos piegādātājiem.",
    "cmp.orders.main.one": "Ja noliktava nebija norādīta ne pasūtījumā, ne rindā, izmantota galvenā noliktava {main}. Šādu rindu skaits klientu pasūtījumos: {count}, {purchases}.",
    "cmp.orders.main.few": "Ja noliktava nebija norādīta ne pasūtījumā, ne rindā, izmantota galvenā noliktava {main}. Šādu rindu skaits klientu pasūtījumos: {count}, {purchases}.",
    "cmp.orders.main.many": "Ja noliktava nebija norādīta ne pasūtījumā, ne rindā, izmantota galvenā noliktava {main}. Šādu rindu skaits klientu pasūtījumos: {count}, {purchases}.",
    "cmp.orders.no_main.one": "Galvenā noliktava nav norādīta. Rindu skaits bez noliktavas klientu pasūtījumos: {count}, {purchases}. Šajās rindās atlikums pieņemts par nulli.",
    "cmp.orders.no_main.few": "Galvenā noliktava nav norādīta. Rindu skaits bez noliktavas klientu pasūtījumos: {count}, {purchases}. Šajās rindās atlikums pieņemts par nulli.",
    "cmp.orders.no_main.many": "Galvenā noliktava nav norādīta. Rindu skaits bez noliktavas klientu pasūtījumos: {count}, {purchases}. Šajās rindās atlikums pieņemts par nulli.",
    "cmp.orders.purchase_lines.one": "pasūtījumos piegādātājiem: {count}",
    "cmp.orders.purchase_lines.few": "pasūtījumos piegādātājiem: {count}",
    "cmp.orders.purchase_lines.many": "pasūtījumos piegādātājiem: {count}",
    "cmp.orders.move": "Lai segtu iztrūkumu, var pietikt ar preču pārvietošanu no citas noliktavas.",
    "cmp.orders.no_sum": "Nesummējiet brīvos atlikumus. Vienas un tās pašas preces var būt norādītas vairākās rindās.",
    "cmp.orders.varieties": "Dažās pasūtījumu rindās norādīts artikula variants. Atlikumā iekļauti visi attiecīgā artikula varianti.",
    "cmp.prices.basis": "Cenas, arī individuālās klientu cenas, salīdzinātas ar artikula kartītē norādīto pašizmaksu.",
    "cmp.prices.excluded": "Neiekļautās cenu rindas: {reasons}.",
    "cmp.prices.separator": "; ",
    "cmp.prices.higher.one": "{count} (cena ir vienāda ar pašizmaksu vai augstāka)",
    "cmp.prices.higher.few": "{count} (cena ir vienāda ar pašizmaksu vai augstāka)",
    "cmp.prices.higher.many": "{count} (cena ir vienāda ar pašizmaksu vai augstāka)",
    "cmp.prices.zero.one": "{count} (cena nav norādīta, ir nulle vai ir negatīva)",
    "cmp.prices.zero.few": "{count} (cena nav norādīta, ir nulle vai ir negatīva)",
    "cmp.prices.zero.many": "{count} (cena nav norādīta, ir nulle vai ir negatīva)",
    "cmp.prices.cost.one": "{count} (artikulam nav norādīta pašizmaksa)",
    "cmp.prices.cost.few": "{count} (artikulam nav norādīta pašizmaksa)",
    "cmp.prices.cost.many": "{count} (artikulam nav norādīta pašizmaksa)",
    "cmp.prices.inactive.one": "{count} (cenu lapas derīguma termiņš ir beidzies vai vēl nav sācies)",
    "cmp.prices.inactive.few": "{count} (cenu lapas derīguma termiņš ir beidzies vai vēl nav sācies)",
    "cmp.prices.inactive.many": "{count} (cenu lapas derīguma termiņš ir beidzies vai vēl nav sācies)",
    "cmp.prices.unknown.one": "{count} (cenu lapa nav atrasta)",
    "cmp.prices.unknown.few": "{count} (cenu lapa nav atrasta)",
    "cmp.prices.unknown.many": "{count} (cenu lapa nav atrasta)",
    "cmp.prices.vat.one": "{count} cena ar PVN nav zemāka par pašizmaksu, bet bez PVN tā var būt zemāka ({names}).",
    "cmp.prices.vat.few": "{count} cenas ar PVN nav zemākas par pašizmaksu, bet bez PVN tās var būt zemākas ({names}).",
    "cmp.prices.vat.many": "Ar PVN cena nav zemāka par pašizmaksu, bet bez PVN tā var būt zemāka. Šādu cenu skaits: {count} ({names}).",
    "cmp.prices.foreign.one": "Nav iekļauta {count} rinda citā valūtā ({names}).",
    "cmp.prices.foreign.few": "Nav iekļautas {count} rindas citā valūtā ({names}).",
    "cmp.prices.foreign.many": "Neiekļauto rindu skaits citā valūtā: {count} ({names}).",
    "cmp.prices.no_base.one": "Neizdevās nolasīt bāzes valūtu. Nav iekļauta {count} rinda no cenu lapām ar norādītu valūtu ({names}).",
    "cmp.prices.no_base.few": "Neizdevās nolasīt bāzes valūtu. Nav iekļautas {count} rindas no cenu lapām ar norādītu valūtu ({names}).",
    "cmp.prices.no_base.many": "Neizdevās nolasīt bāzes valūtu. Neiekļauto rindu skaits no cenu lapām ar norādītu valūtu: {count} ({names}).",
    "cmp.prices.empty": "Neviena no salīdzināmajām cenām nav zemāka par pašizmaksu.",
    "cmp.customers.checked.one": "Pārbaudīts {count} aktīvs klients.",
    "cmp.customers.checked.few": "Pārbaudīti {count} aktīvi klienti.",
    "cmp.customers.checked.many": "Pārbaudīto aktīvo klientu skaits: {count}.",
    "cmp.customers.confirmed.one": "Nav iekļauts {count} klients, kuram šajā periodā ir apstiprināts un neanulēts rēķins.",
    "cmp.customers.confirmed.few": "Nav iekļauti {count} klienti, kuriem šajā periodā ir apstiprināts un neanulēts rēķins.",
    "cmp.customers.confirmed.many": "Klienti ar apstiprinātu un neanulētu rēķinu šajā periodā nav iekļauti. Šādu klientu skaits: {count}.",
    "cmp.customers.removed.one": "Nav iekļauts {count} klients, kuram šajā periodā bija aktivitātes.",
    "cmp.customers.removed.few": "Nav iekļauti {count} klienti, kuriem šajā periodā bija aktivitātes.",
    "cmp.customers.removed.many": "Klienti ar aktivitātēm šajā periodā nav iekļauti. Šādu klientu skaits: {count}.",
    "cmp.customers.blank.one": "Klienta koda nebija {count} aktivitātei.",
    "cmp.customers.blank.few": "Klienta koda nebija {count} aktivitātēm.",
    "cmp.customers.blank.many": "Aktivitāšu skaits bez klienta koda: {count}.",
    "cmp.customers.empty": "Neviens aktīvs klients neatbilst nosacījumiem.",
    "cmp.customers.listed.one": "Sarakstā ir {count} klients. {unconfirmed}. {none}.",
    "cmp.customers.listed.few": "Sarakstā ir {count} klienti. {unconfirmed}. {none}.",
    "cmp.customers.listed.many": "Klientu skaits sarakstā: {count}. {unconfirmed}. {none}.",
    "cmp.customers.unconfirmed.one": "Šajā periodā {count} klientam ir neapstiprināts rēķins",
    "cmp.customers.unconfirmed.few": "Šajā periodā {count} klientiem ir neapstiprināts rēķins",
    "cmp.customers.unconfirmed.many": "Klientu skaits ar neapstiprinātu rēķinu šajā periodā: {count}",
    "cmp.customers.none.one": "Šajā periodā {count} klientam nav neviena rēķina",
    "cmp.customers.none.few": "Šajā periodā {count} klientiem nav neviena rēķina",
    "cmp.customers.none.many": "Klientu skaits bez rēķiniem šajā periodā: {count}",
    "cmp.excel.by": "Grupēt pēc",
    "cmp.excel.previous_year": "Salīdzināt ar iepriekšējo gadu (noklusējums: jā)",
    "cmp.excel.f1": "Viens kods atbilstoši izvēlētajam grupēšanas veidam",
    "cmp.excel.item_code": "Artikula kods",
    "cmp.excel.price_list": "Cenu lapas kods",
    "cmp.excel.per_warehouse": "Pa noliktavām (noklusējums: nē)",
    "cmp.excel.warehouse": "Vienas noliktavas kods (ieslēdz per_warehouse)",
    "cmp.excel.activities": "Neiekļaut arī klientus ar aktivitātēm",
    "cmp.excel.supplier": "Piegādātājs",
    "cmp.excel.item_group": "Artikulu grupa",
    "cmp.excel.account": "Izmaksu konts",
    "cmp.excel.salesperson": "Pārdevējs",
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
