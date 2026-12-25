"""Person-facing text (lt). Run py -m tools.language_catalogue for the source pairs.

Fill TEXTS with "catalogue.key": "translated text" entries. Keep the English placeholders,
HTML tags and links. Preserve significant spaces, line breaks and GDPR list structure.
"""

TEXTS: dict[str, str] = {
    "ask.title": "Ko galite klausti",
    "ask.lead": "Nukopijuokite klausimą, įrašykite savo pavadinimus bei numerius ir nusiųskite jį savo DI asistentui. Galite klausti savais žodžiais ir savo kalba.",
    "ask.rights": "Atsakymuose rodoma tik tai, ką galite matyti naudodamiesi savo „Excellent Books“ paskyra.",
    "ask.group.month": "Kaip sekasi įmonei",
    "ask.month": "Kaip sekėsi praėjusį mėnesį?",
    "ask.sales": "Palygink šių ir praėjusių metų pardavimus pagal mėnesius.",
    "ask.sales_customers": "Kurie pirkėjai pirko mažiau nei praėjusiais metais?",
    "ask.profit": "Koks mūsų šių metų bendrasis pelnas pagal prekių grupes?",
    "ask.suppliers": "Už kiek šiemet pirkome iš kiekvieno tiekėjo?",
    "ask.group.customers": "Pirkėjai ir pardavimai",
    "ask.owes": "Kurie pirkėjai turi pradelstų faktūrų?",
    "ask.customer": "Pateik pirkėjo 1010 apžvalgą: skola, naujausios faktūros ir užsakymai.",
    "ask.not_invoiced": "Kuriems pirkėjams šiemet neišrašyta nė viena faktūra?",
    "ask.quotations": "Dėl kurių pasiūlymų turėčiau susisiekti su pirkėju?",
    "ask.won": "Kiek pasiūlymų šiemet tapo užsakymais?",
    "ask.contracts": "Pagal kurias sutartis reikia išrašyti faktūrą?",
    "ask.group.stock": "Užsakymai ir sandėlis",
    "ask.order": "Kuriame etape įstrigo pardavimo užsakymas 301?",
    "ask.late": "Kurie pardavimo užsakymai vėluoja?",
    "ask.free": "Kiek prekės 2007 vienetų dar galima parduoti?",
    "ask.buy": "Ką turime nupirkti atviriems pardavimo užsakymams?",
    "ask.unsold": "Kurios sandėlio prekės šiemet nebuvo parduotos?",
    "ask.documents": "Kurie siuntimai ir prekių gavimai nepatvirtinti?",
    "ask.deliver": "Ką galiu išsiųsti šiandien?",
    "ask.twice": "Ar prekės nurašytos iš sandėlio du kartus?",
    "ask.confirm": "Kodėl negaliu patvirtinti siuntimo 176?",
    "ask.settings": "Ką daro mūsų sandėlio nustatymai?",
    "ask.below_cost": "Kurių prekių kaina mažesnė už savikainą?",
    "ask.group.purchases": "Pirkimai ir mokėjimai",
    "ask.pay": "Kurių pirkimo faktūrų apmokėjimo terminas yra kitą savaitę?",
    "ask.einvoices": "Iš kurių gautų e. sąskaitų faktūrų dar nesukurtos pirkimo faktūros?",
    "ask.payments": "Kurios neapmokėtos faktūros jau įtrauktos į nepatvirtintą įplauką arba mokėjimą?",
    "ask.group.books": "Apskaita",
    "ask.trial": "Parodyk praėjusio mėnesio bandomąjį balansą.",
    "ask.ledger": "Kodėl pardavimų knyga nesutampa su balanso sąskaita?",
    "ask.after_vat": "Kokie lapkričio įrašai padaryti po PVM deklaracijos pateikimo?",
    "ask.accruals": "Kurie periodizavimai dar neužregistruoti, nors terminas jau suėjo?",
    "ask.locked": "Kodėl negaliu pakeisti faktūros 1023?",
    "ask.year": "Ar esame pasirengę naujiems metams?",
    "ask.group.cards": "Prekės ir kontaktai",
    "ask.items": "Kuriose prekių kortelėse trūksta duomenų arba kartojasi brūkšninis kodas?",
    "ask.contacts": "Kurių pirkėjų PVM registracijos numeris nenurodytas arba kartojasi?",
    "ask.group.files": "Failai",
    "ask.excel": "Pateik visas neapmokėtas pardavimo faktūras „Excel“ faile.",
    "ask.pdf": "Išsaugok pardavimo faktūrą 728 PDF formatu.",
    "ask.group.changes": "Pakeitimai programoje „Excellent Books“",
    "ask.changes_note": "Pirmiausia matysite peržiūrą. Niekas neįrašoma, kol jos nepatvirtinate. Ar pakeitimai leidžiami, pasirenka tas, kas prijungė „Excellent Books“.",
    "ask.order_from_quotation": "Sukurk pardavimo užsakymą iš pasiūlymo 322.",
    "ask.invoice": "Sukurk pirkėjui 1010 pardavimo faktūrą: 3 valandos konsultacijų po 80 eurų.",
    "ask.receive": "Priimk į sandėlį likusias pirkimų užsakymo 86 prekes.",
    "ask.price": "Pakeisk prekės 2007 kainą į 12,90.",
    "ask.group.help": "Kaip naudotis „Excellent Books“",
    "ask.credit": "Kaip sukurti kreditinę sąskaitą?",
    "ask.vat": "Kaip uždaryti PVM laikotarpį?",
    "message.bill_exists": "Šiam tiekėjui programoje Books jau įvesta pirkimo faktūra {invoice}, kurios numeris {number}. Jei įmonės nustatymai draudžia kartoti numerį, Books antros faktūros nepriims.",
    "message.bill_contact": "Pirkimo faktūra {invoice}, kurios numeris {number}, jau yra prie tos pačios įmonės kontakto {contact}.",
    "message.also_receipt": "Faktūra {invoice} jau įtraukta į nepatvirtintą įplauką {document}. Suma – {amount}.",
    "message.also_draft": "Pirkimo faktūra {invoice} jau įtraukta į mokėjimo juodraštį {document}. Suma – {amount}.",
    "message.also_more": "Tokių eilučių yra dar {n}.",
    "message.also_ordered": "Pirkimo faktūra {invoice} jau įtraukta į bankui paruoštą mokėjimą {document}. Suma – {amount}. Mokėjimas laukia patvirtinimo.",
    "message.debt_closed": "Pirkėjas {customer} programoje Books uždarytas. Books šio dokumento nepriims.",
    "message.payer_for": "Už pirkėją {customer} moka {payer}.",
    "message.payer_direct": "Už pirkėją {customer} moka {payer}, bet ši faktūra lieka pirkėjui {customer}. Books jos neperkelia mokėtojui.",
    "message.payer_invoice": "Faktūros gavėjas – {payer}. Jis moka už pirkėją {customer}.",
    "message.hold_order": "Kontaktui {contact} programoje Books pažymėta „Sustabdyta“. Books užsakymą išsaugos, bet nekurs iš jo faktūros, kol žyma nebus pašalinta.",
    "message.hold_quotation": "Kontaktui {contact} programoje Books pažymėta „Sustabdyta“. Books pasiūlymą išsaugos, bet kai pagal jį bus sukurtas užsakymas, faktūros iš užsakymo nekurs, kol žyma nebus pašalinta.",
    "message.hold_invoice": "Kontaktui {contact} programoje Books pažymėta „Sustabdyta“. Books faktūrą išsaugos, bet neleis jos patvirtinti, kol žyma nebus pašalinta.",
    "message.hold_confirm": "Kontaktui {contact} programoje Books pažymėta „Sustabdyta“. Books neleis patvirtinti faktūros, kol žyma nebus pašalinta.",
    "message.hold_from_order": "Kontaktui {contact} programoje Books pažymėta „Sustabdyta“. Books nekurs faktūros iš užsakymo, kol žyma nebus pašalinta, ir nenurodys priežasties.",
    "message.hold_payer": "Už šį pirkėją moka {contact}. Šiam mokėtojui programoje Books pažymėta „Sustabdyta“. Patikrinkite tai prieš patvirtindami faktūrą.",
    "message.debt_overdue_one": "Pirkėjas {customer}: 1 pradelsta faktūra, suma – {amount}, mokėjimo terminas buvo {day}.",
    "message.debt_overdue": "Pirkėjas {customer}: pradelstų faktūrų – {count}, suma – {amount}, ankstyviausias mokėjimo terminas buvo {day}.",
    "message.debt_overdue_one_receipts": "Pirkėjas {customer}: 1 pradelsta faktūra, suma – {amount}, mokėjimo terminas buvo {day}. Iš šios sumos {receipts} yra įplaukose, kurių niekas nepatvirtino.",
    "message.debt_overdue_receipts": "Pirkėjas {customer}: pradelstų faktūrų – {count}, suma – {amount}, ankstyviausias mokėjimo terminas buvo {day}. Iš šios sumos {receipts} yra įplaukose, kurių niekas nepatvirtino.",
    "message.debt_credits": "Nepanaudoti pirkėjo {customer} kred. įrašai: {amount}.",
    "message.debt_limit": "Pirkėjas {customer}: kredito limitas – {limit}, likutis – {balance}.",
    "message.debt_limit_with": "Pirkėjas {customer}: kredito limitas – {limit}, likutis – {balance}, su šiuo dokumentu – {after}.",
    "message.debt_limit_order": "Pirkėjas {customer}: kredito limitas – {limit}, likutis – {balance}, su visu užsakymu – {after}.",
    "message.debt_limit_overdue": "Pirkėjas {customer}: kredito limitas – {limit}, pradelstas likutis – {balance}.",
    "message.debt_orders_in": "Į likutį įtraukta ir užsakymų, kuriems dar neišrašytos faktūros, suma – {amount}.",
    "message.debt_orders_out": "Atviri užsakymai į likutį neįtraukti.",
    "message.debt_orders_part": "Iš dalies į faktūras įtrauktų užsakymų, kurie neįskaičiuoti į likutį: {n}.",
    "message.debt_limit_card": "Šis limitas paimtas iš kontakto kortelės. Limitai su datomis nepatikrinti.",
    "message.debt_limit_refuse": "Pagal jūsų įmonės nustatymą Books nepriima dokumento, kuris viršija kredito limitą.",
    "message.debt_limit_warn": "Pagal jūsų įmonės nustatymą Books įspėja apie dokumentą, kuris viršija kredito limitą.",
    "message.debt_limit_any": "Pagal jūsų įmonės taisyklę kreditas stabdomas, jei yra bent viena pradelsta faktūra.",
    "message.debt_note": "Pardavimo įspėjimas pirkėjo {customer} kortelėje: „{note}“",
    "message.conversion_hold": "Books faktūros nesukūrė. Kontaktui {contact} pažymėta „Sustabdyta“, ir Books nekurs faktūros iš užsakymo, kol žyma nebus pašalinta.",
    "message.year_after": "Data {day} nepatenka į jokius ūkinius metus (paskutiniai baigiasi {end}). Kol nepridėsite ūkinių metų, Books atmes šį veiksmą.",
    "message.year_before": "Data {day} nepatenka į jokius ūkinius metus (pirmieji prasideda {start}). Kol nepridėsite ūkinių metų, Books atmes šį veiksmą.",
    "message.year_gap": "Data {day} nepatenka į jokius ūkinius metus. Kol nepridėsite ūkinių metų, Books atmes šį veiksmą.",
    "message.year_after_draft": "Data {day} nepatenka į jokius ūkinius metus (paskutiniai baigiasi {end}). Books išsaugos dokumentą, bet neleis jo patvirtinti, kol nepridėsite ūkinių metų.",
    "message.year_before_draft": "Data {day} nepatenka į jokius ūkinius metus (pirmieji prasideda {start}). Books išsaugos dokumentą, bet neleis jo patvirtinti, kol nepridėsite ūkinių metų.",
    "message.year_gap_draft": "Data {day} nepatenka į jokius ūkinius metus. Books išsaugos dokumentą, bet neleis jo patvirtinti, kol nepridėsite ūkinių metų.",
    "message.invoice_send": "Jei jūsų įmonė e. sąskaitas faktūras siunčia automatiškai, Books išsiųs pirkėjui ir šią faktūrą, kai ją patvirtinsite. Siuntimo atšaukti negalėsite.",
    "message.date_locked": "Programoje Books laikotarpis užrakintas iki {day} imtinai. Books gali nepriimti nurodytos datos.",
    "message.last_year": "Jūsų paskutiniai ūkiniai metai baigiasi {day}.",
    "message.series_end": "{name} numerių serijos baigiasi {day}: {ranges}.",
    "message.receipt_delivery": "Patvirtinus šį prekių gavimą, 1 nepatvirtintame siuntime gali pasikeisti prekių kiekiai. Tai taikoma ir kitoms prekėms.",
    "message.receipt_deliveries": "Patvirtinus šį prekių gavimą, nepatvirtintuose siuntimuose gali pasikeisti prekių kiekiai. Tai taikoma ir kitoms prekėms. Nepatvirtintų siuntimų skaičius: {count}.",
    "message.receipt_many": "Patvirtinus šį prekių gavimą, nepatvirtintuose siuntimuose gali pasikeisti prekių kiekiai. Tai taikoma ir kitoms prekėms. Nepatvirtintų siuntimų skaičius: daugiau kaip 1 000.",
    "series.IV": "Pardavimo sąskaitų",
    "series.IVCash": "POS faktūrų",
    "series.IP": "Įplaukų",
    "series.VI": "Pirkimo faktūrų",
    "series.OP": "Mokėjimų",
    "series.TR": "Operacijų",
    "series.OR": "Pardavimo užsakymų",
    "series.QT": "Pasiūlymų",
    "series.PO": "Pirkimų užsakymų",
    "series.PU": "Prekių gavimų",
    "series.SH": "Siuntimų",
    "series.SD": "Nurašymų",
    "series.StockMov": "Perkėlimų",
    "series.Ret": "Grąžinimų",
    "series.RetPU": "Prekių grąžinimų tiekėjams",
    "series.StockTake": "Inventorizacijų",
    "series.Exp": "Avansinių apyskaitų",
    "series.CO": "Sutarčių",
    "series.CLIn": "Kasos pajamų",
    "series.CLOut": "Išlaidų",
    "series.Prod": "Gaminių",
    "series.SVO": "Paslaugų užsakymų",
    "series.WO": "Darbų užsakymų",
    "series.PR": "Projektų",
    "cmp.order.title": "Pardavimo užsakymo būklė",
    "cmp.order.question": "Kuriame etape užsakymas įstrigo? Kurie užsakymai vėluoja? Kuriame etape yra atviri užsakymai?",
    "cmp.order.spec.order": "Vieno pardavimo užsakymo numeris be kitų parinkčių",
    "cmp.order.spec.customer": "Pirkėjo kodas apžvalgai",
    "cmp.order.spec.late": "Apžvalgoje rodyti tik vėluojančius užsakymus",
    "cmp.order.combine": "Nurodykite tik užsakymo numerį. Parametrus customer ir late naudokite tik apžvalgai.",
    "cmp.order.number": "Nurodykite vieno pardavimo užsakymo numerį.",
    "cmp.order.code": "Nurodykite vieno pirkėjo kodą.",
    "cmp.order.boolean": "Lauke late nurodykite yes arba no.",
    "cmp.order.no_sum": "Čia negalima sudėti skirtingų prekių kiekių.",
    "cmp.order.missing": "Pardavimo užsakymas {n} nerastas.",
    "cmp.order.narrow": "Paprašykite vieno pirkėjo užsakymų.",
    "cmp.order.unread": "Nepavyko nuskaityti: {reg}.",
    "cmp.order.item": "Prekė",
    "cmp.order.name": "Pavadinimas",
    "cmp.order.ordered": "Užsakyta",
    "cmp.order.on": "Siuntimuose",
    "cmp.order.delivered": "Išsiųsta",
    "cmp.order.invoiced": "Įtraukta į faktūras",
    "cmp.order.left": "Liko išsiųsti",
    "cmp.order.order": "Pardavimo užsakymas",
    "cmp.order.customer": "Pirkėjas",
    "cmp.order.date": "Užsakymo data",
    "cmp.order.plan": "Planuojama siuntimo data",
    "cmp.order.stage": "Etapas",
    "cmp.order.days": "Vėlavimas (dienomis)",
    "cmp.order.closed": "Uždarytas",
    "cmp.order.empty": "Nėra eilučių su teigiamu kiekiu",
    "cmp.order.none": "Siuntimas nesukurtas",
    "cmp.order.pending": "Siuntimas nepatvirtintas",
    "cmp.order.partial": "Išsiųsta dalis",
    "cmp.order.full": "Siųsti nieko neliko",
    "cmp.order.unbilled.one": "Siųsti nieko neliko, bet į faktūras įtrauktas ne visas kiekis (užsakymų skaičius: {count})",
    "cmp.order.unbilled.few": "Siųsti nieko neliko, bet į faktūras įtrauktas ne visas kiekis (užsakymų skaičius: {count})",
    "cmp.order.unbilled.many": "Siųsti nieko neliko, bet į faktūras įtrauktas ne visas kiekis (užsakymų skaičius: {count})",
    "cmp.order.done": "Baigtas",
    "cmp.order.unknown": "Siuntimo etapas nežinomas",
    "cmp.order.zero": "Į faktūras nieko neįtraukta",
    "cmp.order.zero_quantity": "Į faktūras įtrauktas kiekis – 0",
    "cmp.order.credit_possible": "Kred. įrašas galėjo sumažinti į faktūras įtrauktą kiekį.",
    "cmp.order.open_one": "Jei norite sužinoti priežastį, atverkite vieną užsakymą.",
    "cmp.order.some": "Į faktūras įtraukta dalis kiekio",
    "cmp.order.all": "Į faktūras įtrauktas visas kiekis",
    "cmp.order.start.closed": "Pardavimo užsakymas {n} uždarytas. Pagal uždarytą užsakymą Books siuntimo nekuria.",
    "cmp.order.group": "Mokėtojo kontakto kortelėje pažymėta „Tik grupinis fakt.“. Pagal šį užsakymą Books faktūros nekuria ir priežasties nenurodo. Naudokite apdorojimo funkciją „Suvestinis faktūravimas“.",
    "cmp.order.project": "Užsakymas priklauso projektui {code}. Pagal užsakymą Books faktūros nekuria. Sukurkite faktūrą iš projekto.",
    "cmp.order.onhold": "Pirkėjas arba mokėtojas sustabdytas. Pagal šį užsakymą Books faktūros nekuria ir priežasties nenurodo.",
    "cmp.order.still": "Faktūrą pagal jį vis dar galima sukurti.",
    "cmp.order.start.empty": "Užsakyme {n} nėra nė vienos eilutės, kurioje kiekis būtų didesnis už 0.",
    "cmp.order.start.none": "Pagal užsakymą {n} siuntimas nesukurtas. Liko išsiųsti: {left} ({rows}).",
    "cmp.order.waiting": "Užsakymas {n}. Liko išsiųsti: {left} ({rows}).",
    "cmp.order.start.partial": "Užsakyta: {q}. Išsiųsta: {done}. Liko išsiųsti: {left} ({rows}).",
    "cmp.order.back": "Pagal grąžinimo dokumentą {numbers} grąžinta {qty}. Užsakyta: {q}. Išsiųsta: {done}. Liko išsiųsti: {left} ({rows}).",
    "cmp.order.returns": "Pagal grąžinimo dokumentus {numbers} grąžinta {qty}. Užsakyta: {q}. Išsiųsta: {done}. Liko išsiųsti: {left} ({rows}).",
    "cmp.order.start.zero": "Siųsti nieko neliko. Faktūra neišrašyta.",
    "cmp.order.start.some": "Siųsti nieko neliko. Užsakyta: {q}. Į faktūras įtraukta: {inv}.",
    "cmp.order.start.all": "Pagal užsakymą {n} nieko neliko nei išsiųsti, nei įtraukti į faktūrą.",
    "cmp.order.start.confirm": "Nieko neliko nei išsiųsti, nei įtraukti į faktūrą. {invoices}",
    "cmp.order.hold": "Šio užsakymo kiekis nepatvirtintuose siuntimuose: {held}.",
    "cmp.order.step.none": "Toliau sukurkite siuntimą.",
    "cmp.order.step.pending": "Kitas žingsnis – siuntimų tvirtinimas.",
    "cmp.order.step.partial": "Toliau sukurkite siuntimą likusiam kiekiui.",
    "cmp.order.step.zero": "Toliau išrašykite faktūrą.",
    "cmp.order.step.some": "Toliau išrašykite faktūrą už likusį kiekį.",
    "cmp.order.step.confirm": "Kitas žingsnis – faktūrų tvirtinimas.",
    "cmp.order.check_returns": "Šiame sąraše prekių grąžinimai netikrinami. Jei norite juos matyti, atverkite vieną užsakymą.",
    "cmp.order.ahead.one": "Į faktūras įtraukta, bet dar neišsiųsta: {qty}.",
    "cmp.order.ahead.few": "Į faktūras įtraukta, bet dar neišsiųsta: {qty}.",
    "cmp.order.ahead.many": "Į faktūras įtraukta, bet dar neišsiųsta: {qty}.",
    "cmp.order.link": "Siuntimas {n} susietas su užsakymu. Į jį neįtraukti kiekiai iš eilučių, kuriose dar yra neišsiųstų prekių.",
    "cmp.order.links": "Siuntimai {n} susieti su užsakymu. Į juos neįtraukti kiekiai iš eilučių, kuriose dar yra neišsiųstų prekių.",
    "cmp.order.advance": "Avansinė faktūra {n} susieta su užsakymu. Ji neįskaičiuojama į faktūrose nurodytą kiekį.",
    "cmp.order.collective": "Faktūra {n} yra grupinė. Į ją įtrauktas ir užsakymas {others}.",
    "cmp.order.collective_many": "Į grupinę faktūrą {n} įtraukti ir užsakymai {others}.",
    "cmp.order.credited": "Faktūra {n} (kred. įrašas {credit}). Užsakyme į faktūras įtrauktas kiekis rodomas neatsižvelgiant į kred. įrašą.",
    "cmp.order.credit_link": "Faktūra {n} (kred. įrašas {credit}).",
    "cmp.order.absent": "Užsakyme nurodytas į faktūras įtrauktas kiekis: {qty}. Faktūros su šio užsakymo numeriu nerasta.",
    "cmp.order.planned_text": "Planuojamas siuntimas: {text}.",
    "cmp.order.no_late": "Čia Books planuojamas siuntimo datas saugo kaip tekstą, todėl negalima pateikti vėluojančių užsakymų sąrašo.",
    "cmp.order.drift": "Užsakymo kiekiai nesutampa su dokumentų kiekiais. Pirmiau nurodytas etapas nustatytas pagal užsakymo kiekius. Patikrinkite eilutes ({rows}) ir funkciją „Perskaičiuoti užsakymus“.",
    "cmp.order.delivery": "Siuntimas",
    "cmp.order.invoice": "Faktūra",
    "cmp.order.cash": "Grynųjų pinigų sąskaita faktūra",
    "cmp.order.prepay": "Avansinė faktūra",
    "cmp.order.credit": "Kred. įrašas",
    "cmp.order.interest": "Delspinigių sąskaita faktūra",
    "cmp.order.other": "Dokumentas",
    "cmp.order.return": "Grąžinimas",
    "cmp.order.ok": "patvirtinta",
    "cmp.order.draft": "nepatvirtinta",
    "cmp.order.document": "{kind} {number}. Būsena: {state}",
    "cmp.order.rows.one": "{count} eilutė",
    "cmp.order.rows.few": "{count} eilutės",
    "cmp.order.rows.many": "{count} eilučių",
    "cmp.order.hold.one": "Nepatvirtintų siuntimų sąrašas: {numbers}. Siųsti skirtas kiekis: {held}.",
    "cmp.order.hold.few": "Sukurti, bet dar nepatvirtinti siuntimai: {numbers}. Siųsti skirtas kiekis: {held}.",
    "cmp.order.hold.many": "Sukurti, bet dar nepatvirtinti siuntimai: {numbers}. Siųsti skirtas kiekis: {held}.",
    "cmp.order.draft.one": "Nepatvirtintos faktūros: {numbers}.",
    "cmp.order.draft.few": "Nepatvirtintos faktūros: {numbers}.",
    "cmp.order.draft.many": "Nepatvirtintos faktūros: {numbers}.",
    "cmp.order.over.one": "{count} eilutėje išsiųsta arba į faktūras įtraukta daugiau, nei užsakyta.",
    "cmp.order.over.few": "{count} eilutėse išsiųsta arba į faktūras įtraukta daugiau, nei užsakyta.",
    "cmp.order.over.many": "Eilučių, kuriose išsiųsta arba į faktūras įtraukta daugiau, nei užsakyta, skaičius: {count}.",
    "cmp.order.late.one": "Planuota siuntimo data – {day}. Vėluojama {count} dieną.",
    "cmp.order.late.few": "Planuota siuntimo data – {day}. Vėluojama {count} dienas.",
    "cmp.order.late.many": "Planuota siuntimo data – {day}. Vėluojama {count} dienų.",
    "cmp.order.excluded.one": "Neįtrauktas dar {count} dokumentas su šio užsakymo numeriu, nes jis anuliuotas arba neatitinka užsakymo.",
    "cmp.order.excluded.few": "Neįtraukti dar {count} dokumentai su šio užsakymo numeriu, nes jie anuliuoti arba neatitinka užsakymo.",
    "cmp.order.excluded.many": "Neįtraukta dar {count} dokumentų su šio užsakymo numeriu, nes jie anuliuoti arba neatitinka užsakymo.",
    "cmp.order.more.one": "ir dar {count}",
    "cmp.order.more.few": "ir dar {count}",
    "cmp.order.more.many": "ir dar {count}",
    "cmp.order.open.one": "Programoje Books kaip atviras pažymėtas {count} pardavimo užsakymas.",
    "cmp.order.open.few": "Programoje Books kaip atviri pažymėti {count} pardavimo užsakymai.",
    "cmp.order.open.many": "Pardavimo užsakymai, kuriuos Books žymi kaip atvirus: {count}.",
    "cmp.order.past.one": "{count} užsakymo planuota siuntimo data jau praėjo",
    "cmp.order.past.few": "{count} užsakymų planuota siuntimo data jau praėjo",
    "cmp.order.past.many": "{count} užsakymų planuota siuntimo data jau praėjo",
    "cmp.order.undated.one": "{count} užsakymo planuojama siuntimo data nenurodyta",
    "cmp.order.undated.few": "{count} užsakymų planuojama siuntimo data nenurodyta",
    "cmp.order.undated.many": "{count} užsakymų planuojama siuntimo data nenurodyta",
    "cmp.order.old.one": "Senesni nei 30 dienų užsakymai be planuojamos siuntimo datos: {count}.",
    "cmp.order.old.few": "Senesni nei 30 dienų užsakymai be planuojamos siuntimo datos: {count}.",
    "cmp.order.old.many": "Senesni nei 30 dienų užsakymai be planuojamos siuntimo datos: {count}.",
    "cmp.order.text.one": "{count} užsakyme planuojamas siuntimas nurodytas tekstu.",
    "cmp.order.text.few": "{count} užsakymuose planuojamas siuntimas nurodytas tekstu.",
    "cmp.order.text.many": "Užsakymų, kuriuose planuojamas siuntimas nurodytas tekstu, skaičius: {count}.",
    "cmp.settings.name": "Ką daro mūsų sandėlio nustatymai",
    "cmp.settings.question": "Ką daro mūsų sandėlio nustatymai? Kokį savikainos modelį naudojame? Ar mūsų likutis gali tapti neigiamas?",
    "cmp.settings.title": "Sandėlio nustatymai",
    "cmp.settings.spec.setting": "Žodis iš vieno nustatymo pavadinimo (neprivaloma)",
    "cmp.settings.bad": "Nurodykite vieną žodį arba nustatymo pavadinimo dalį, bent 2 simbolius.",
    "cmp.settings.setting": "Nustatymas",
    "cmp.settings.now": "Dabar",
    "cmp.settings.means": "Ką tai reiškia",
    "cmp.settings.on": "Įjungta",
    "cmp.settings.off": "Išjungta",
    "cmp.settings.when_on": "Dabar išjungta. Kai įjungta: {meaning}",
    "cmp.settings.empty": "Nenustatyta",
    "cmp.settings.unknown": "Šios reikšmės nežinau. Žiūrėkite nustatymą programoje Excellent Books.",
    "cmp.settings.below_zero": "Jūsų savikainos modelis yra {model}, o likutis gali tapti neigiamas. Kai likutis neigiamas, prekių savikaina yra neteisinga. Nustatymas „{setting}“ turėtų būti „{value}“.",
    "cmp.settings.no_order": "Jūsų savikainos modelis yra {model}, bet Books netikrina datų eilės. Dėl dokumento su senesne data prekių savikaina gali tapti neteisinga. Žr. „{setting}“.",
    "cmp.settings.queue": "„{queue}“ ir „{setting}“ nedera tarpusavyje. Savikainos eilė ir datų eilė turėtų būti arba abi pagal sandėlį, arba abi visiems sandėliams.",
    "cmp.settings.future": "Vienas dokumentas su klaidinga ateities data blokuoja prekę iki tos dienos. Tam užkerta kelią nustatymas „{setting}“, kuris dabar išjungtas. Jį rasite skiltyje „{card}“.",
    "cmp.settings.consultant": "Nekeiskite savikainos modelio ar savikainos eilės patys, kai sandėlis jau naudojamas. Pirmiausia klauskite „Excellent“ konsultanto.",
    "cmp.settings.fits": "Neradau nustatymų, kurie prieštarautų vienas kitam.",
    "cmp.settings.more": "Tai {n} svarbiausi nustatymai. Apie kitą klauskite žodžiu iš jo pavadinimo.",
    "cmp.settings.none": "Negaliu paaiškinti nustatymo, kurio pavadinime yra „{word}“. Ieškokite jo programoje Excellent Books skiltyse „{stock}“ ir „{cost}“.",
    "cmp.settings.unread": "Šių nustatymų nepavyko perskaityti: {names}. Atsakyme jų nėra.",
    "cmp.settings.own_model": "Prekė arba prekių grupė gali turėti savo savikainos modelį.",
    "cmp.settings.MainStockBlock": "Sandėlio nustatymai",
    "cmp.settings.CostAccBlock": "Savikainos skaičiavimas",
    "cmp.settings.DBLockBlock": "Užrakinimas",
    "cmp.settings.m.Chronology.0": "Books netikrina datų eilės.",
    "cmp.settings.m.Chronology.1": "Books patvirtina sandėlio dokumentą tik tada, kai tame pačiame sandėlyje nėra patvirtinto vėlesnio.",
    "cmp.settings.m.Chronology.2": "Books patvirtina sandėlio dokumentą tik tada, kai nė viename sandėlyje nėra patvirtinto vėlesnio.",
    "cmp.settings.m.ChronologyPerItem": "Datų eilė tikrinama kiekvienai prekei atskirai. Kitos prekės vėlesnis dokumentas netrukdo.",
    "cmp.settings.m.ChronologyOkOnly": "Senesni nepatvirtinti dokumentai netrukdo patvirtinti naujesnio.",
    "cmp.settings.m.dontAllowOvership.0": "Likutis gali tapti neigiamas. Iš užsakymo sukurtas siuntimas siūlo tik tiek, kiek yra sandėlyje.",
    "cmp.settings.m.dontAllowOvership.1": "Books neleidžia išsiųsti daugiau, nei yra sandėlyje.",
    "cmp.settings.m.dontAllowOvership.2": "Likutis gali tapti neigiamas. Iš užsakymo sukurtas siuntimas siūlo visą užsakytą kiekį.",
    "cmp.settings.m.AllowInvBeforeShip": "Sąskaitą pagal užsakymą galima išrašyti prieš išsiunčiant prekes.",
    "cmp.settings.m.DelivPlainItems": "Paprastos prekės ir paslaugos laikomos išsiųstomis, kai užsakymas įrašomas. Siuntimuose jų nėra.",
    "cmp.settings.m.requireLocation": "Kiekviename sandėlio dokumente turi būti nurodytas sandėlis.",
    "cmp.settings.m.MainStock": "Sandėlis, kurį Books naudoja, kai dokumente sandėlis nenurodytas.",
    "cmp.settings.m.PrimaryCostModel.0": "Books nedaro savikainos įrašų, kai prekės išeina iš sandėlio.",
    "cmp.settings.m.PrimaryCostModel.1": "Prekės iš sandėlio išeina prekės kortelėje nurodyta savikaina.",
    "cmp.settings.m.PrimaryCostModel.2": "Prekės iš sandėlio išeina kaina, kuri yra bazinės kainos procentas.",
    "cmp.settings.m.PrimaryCostModel.3": "Prekės iš sandėlio nurašomos vidutine prekių gavimo kaina.",
    "cmp.settings.m.PrimaryCostModel.4": "Prekės iš sandėlio nurašomos prekių gavimo kainomis pagal eilę: FIFO pirmiausia naudoja seniausią įrašą, LIFO – naujausią.",
    "cmp.settings.m.NoSerOnPU": "Prekes galima gauti be serijos ar partijos numerio. Siuntime jo vis tiek reikia.",
    "cmp.settings.m.SetDelDateToCurrent": "Siuntimas ar sandėlio judėjimas gauna patvirtinimo dienos datą. Prekių gavimo data nesikeičia.",
    "cmp.settings.m.BKSHUpdOnPU": "Patvirtinus prekių gavimą, Books perskaičiuoja kiekius visuose nepatvirtintuose siuntimuose.",
    "cmp.settings.m.DelOrdQty": "Siuntime gali būti daugiau, nei klientas užsakė.",
    "cmp.settings.m.dontAllowOverreceive.0": "Prekių gavime gali būti daugiau, nei liko pagal pirkimų užsakymą.",
    "cmp.settings.m.dontAllowOverreceive.1": "Books neleidžia gauti daugiau, nei liko pagal pirkimų užsakymą.",
    "cmp.settings.m.NoNLCostOnShip.0": "Prekių savikaina į didžiąją knygą įrašoma pagal siuntimą, o ne pagal sąskaitą.",
    "cmp.settings.m.NoNLCostOnShip.1": "Prekių savikaina į didžiąją knygą įrašoma pagal sąskaitą. Siuntimas įrašo nedaro.",
    "cmp.settings.m.NoNLCostOnShip.2": "Prekių savikaina įrašoma pagal sąskaitą. Iki tol siuntimas ją laiko kaupimo sąskaitoje.",
    "cmp.settings.m.QueuedCostModel": "Kurios prekės iš savikainos eilės išeina pirmos: seniausios (FIFO) ar naujausios (LIFO).",
    "cmp.settings.m.FIFOPerLocation": "Kiekvienas sandėlis turi savo savikainos eilę. Nekeiskite to, kai sandėlis jau naudojamas.",
    "cmp.settings.m.WAPerLocation": "Vidutinė savikaina skaičiuojama kiekvienam sandėliui atskirai.",
    "cmp.settings.m.FIFOPerSerialNr": "Prekė su serijos ar partijos numeriu iš sandėlio išeina kaina, sumokėta už tą numerį.",
    "cmp.settings.m.ItemGroupCostModel": "Prekių grupė gali turėti savo savikainos modelį.",
    "cmp.settings.m.ItemGroupAccounts": "Atsargų ir savikainos sąskaitos imamos iš prekių grupės.",
    "cmp.settings.m.RetCostPriceFromSH": "Kliento grąžintos prekės grįžta ta pačia savikaina, kuria išėjo.",
    "cmp.settings.m.RetFIFOQue": "Kur savikainos eilėje atsiduria grąžintos prekės: kaip naujas įrašas ar savo senoje vietoje.",
    "cmp.settings.m.UpdateInv": "Kokią savikainą bendrajam pelnui gauna pagal užsakymą išrašyta sąskaita. Didžiosios knygos tai nekeičia.",
    "cmp.settings.m.CostAccForNonStocked": "Books savikainos įrašus daro ir paprastoms prekėms bei paslaugoms.",
    "cmp.settings.m.CompCostAccounts": "Sąskaita įrašo ir struktūrinės prekės dalių savikainą.",
    "cmp.settings.m.CorespondingAccounts": "Operacijoje kiekvienai prekei yra atskiros eilutės, o ne viena bendra suma.",
    "cmp.settings.m.ObjOnStock": "Objektas įrašomas ir atsargų sąskaitos eilutėje.",
    "cmp.settings.m.UpdWeightAvFromRet": "Klientų grąžinimai keičia vidutinę savikainą.",
    "cmp.settings.m.UpdWeightAvFromRetPU": "Grąžinimai tiekėjams keičia vidutinę savikainą.",
    "cmp.settings.m.BookInPriceVariance": "Skirtumas tarp prekių gavimo kainos ir prekės kortelėje nurodytos savikainos įrašomas į didžiąją knygą. Tai veikia tik su modeliu „Cost Price“.",
    "cmp.settings.m.CostPerc": "Procentas savikainos modeliui „% of Base Price“.",
    "cmp.settings.m.WABase2": "Vidutinė savikaina skaičiuojama ir antrąja bazine valiuta.",
    "cmp.settings.m.AllowInvBeforePU": "Pagal pirkimų užsakymą pirkimo sąskaitą galima sukurti prieš gaunant prekes.",
    "cmp.settings.m.RecevPlainItems": "Kaip gaunamos paprastos prekės ir paslaugos pagal pirkimų užsakymą: prekių gavimu, automatiškai ar įrašant užsakyme.",
    "cmp.settings.m.UpdateAvailable": "Kada siuntimas sumažina laisvą kiekį: patvirtinus ar jau sukūrus. Pats likutis pasikeičia tik patvirtinus.",
    "cmp.settings.m.DelivSetBatch": "Books pats įrašo partijų numerius naujame siuntime. Serijos numerius visada reikia įvesti.",
    "cmp.settings.m.SortBatchOnBestBefore": "Kai Books įrašo partijų numerius, pirma imama partija, kurios galiojimas baigiasi anksčiausiai.",
    "cmp.settings.m.ExtraCostsCalculation": "Kaip transporto ir kitos papildomos išlaidos paskirstomos prekių gavimo eilutėms: pagal vertę ar svorį.",
    "cmp.settings.m.BKUnderShipWarn": "Books rodo pranešimą, kai siuntime yra mažiau, nei užsakyta. Darbo tai nestabdo.",
    "cmp.settings.m.BKSerialAlert": "Books rodo pranešimą, kai įvedate serijos numerį prekei, kuriai jo nereikia.",
    "cmp.settings.m.NoSerOnNoneItems": "Books neleidžia serijos numerio prekei, kurios serijos numeriai nesekami.",
    "cmp.settings.m.NoBBOnNoneItems": "Books neleidžia tinkamumo datos prekei, kurios serijos numeriai nesekami.",
    "cmp.settings.m.ForceReason": "Grąžinimams ir nurašymams reikia nurodyti priežastį.",
    "cmp.settings.m.PONoOnPURowsOnly": "Pagal pirkimų užsakymą sukurtame prekių gavime užsakymo numeris yra eilutėse, o ne antraštėje.",
    "cmp.settings.m.UnitConvCalc": "Kaip ataskaitos apskaičiuoja kiekį antruoju matavimo vienetu: dauginant iš koeficiento ar dalijant iš jo.",
    "cmp.settings.m.DefServiceLoc": "Sandėlis prekėms, kurios atvežamos remontuoti.",
    "cmp.settings.m.updateSVGM": "Books saugo parduotų prekių serijos numerius garantijai tikrinti.",
    "cmp.settings.m.MoreRowsOnStockTake": "Inventorizacijoje gali būti iki 10 000 eilučių.",
    "cmp.settings.m.NoWarnOnBarcodeScan": "Books nerodo įspėjimų, kai skenuojate brūkšninius kodus.",
    "cmp.settings.m.NoShowSerNrOnATile": "Serijos numerio stulpelio nėra pirmoje siuntimo kortelėje.",
    "cmp.goods.title": "Vienos prekės likutis sandėlyje",
    "cmp.goods.question": "Kiek šios prekės yra sandėlyje, kiek laisva ir kiek užsakyta? Kur dingo atsargos?",
    "cmp.goods.waiting": "Nepatvirtinti sandėlio dokumentai",
    "cmp.goods.held": "Kurie sandėlio dokumentai nepatvirtinti ir kokie kiekiai juose nurodyti?",
    "cmp.goods.item": "Prekės kodas",
    "cmp.goods.warehouse": "Patalpa",
    "cmp.goods.history": "Rodyti istoriją (yes/no)",
    "cmp.goods.kind": "Dokumento tipas",
    "cmp.goods.bad": "Lauke „{field}“ įveskite kodą.",
    "cmp.goods.choose": "Lauke {field} pasirinkite vieną iš šių reikšmių: {choices}.",
    "cmp.goods.unknown": "Prekė nerasta. Naudodami find_records registre INVc raskite kodą pagal pavadinimą.",
    "cmp.goods.stock": "Sandėlyje",
    "cmp.goods.deliveries": "Nepatvirtintuose siuntimuose",
    "cmp.goods.reserved": "Rezervuota",
    "cmp.goods.free": "Laisva",
    "cmp.goods.sales": "Pardavimo užsakymuose",
    "cmp.goods.purchases": "Pirkimų užsakymuose",
    "cmp.goods.total": "Iš viso",
    "cmp.goods.date": "Data",
    "cmp.goods.document": "Dokumentas",
    "cmp.goods.number": "Numeris",
    "cmp.goods.in": "Į sandėlį",
    "cmp.goods.out": "Iš sandėlio",
    "cmp.goods.days": "Dienos",
    "cmp.goods.rows": "Eilutės",
    "cmp.goods.contents": "Prekės ir kiekiai",
    "cmp.goods.effect": "Poveikis",
    "cmp.goods.no_sum": "Patalpų lentelėje kiekiai jau susumuoti. Naudokite stulpelyje „Laisva“ nurodytą kiekį.",
    "cmp.goods.unread": "Nepavyko nuskaityti duomenų: {name} ({reg}).",
    "cmp.goods.none": "Programoje Books nėra prekės {code} sandėlio įrašų.",
    "cmp.goods.empty": "Patalpoje {wh} nėra atsargų apskaitos įrašų.",
    "cmp.goods.0": "paprasta prekė",
    "cmp.goods.2": "struktūrinė prekė",
    "cmp.goods.3": "paslauga",
    "cmp.goods.nonstock": "{code} – {kind}. Books šios prekės atsargų neapskaito.",
    "cmp.goods.single": "patalpoje {wh} yra {q}",
    "cmp.goods.multiple": "iš viso sandėlyje yra {q}.",
    "cmp.goods.place": "{wh}: sandėlyje yra {q}",
    "cmp.goods.all": ", visas kiekis įtrauktas į nepatvirtintus siuntimus, todėl laisvas kiekis yra 0",
    "cmp.goods.on_delivery": ", nepatvirtintuose siuntimuose {q}",
    "cmp.goods.set_aside": ", rezervuota {q}",
    "cmp.goods.available": ", laisvas kiekis {q}",
    "cmp.goods.short": "Patalpoje {wh} trūksta {q}.",
    "cmp.goods.formula": "Iš likučio sandėlyje atimamas nepatvirtintuose siuntimuose nurodytas kiekis ir rezervuotas kiekis. Jei rezervuotas kiekis jau įtrauktas į siuntimą, jis atimamas tik kartą. Taip jungtis apskaičiuoja laisvą kiekį. Programoje Books tokio rodiklio nėra.",
    "cmp.goods.shipments": "Nepatvirtinti siuntimai: {items}.",
    "cmp.goods.delivery": "{n} ({date}kiekis: {q})",
    "cmp.goods.zero": "Siuntime {n} šios prekės kiekis dabar yra 0.",
    "cmp.goods.orders": "Liko išsiųsti pagal pardavimo užsakymus: {items}.",
    "cmp.goods.sale": "{n} ({date}{left} iš {q}{detail})",
    "cmp.goods.on_draft": ", nepatvirtintame siuntime {q}",
    "cmp.goods.purchase": "Pirkimų užsakymas {n}{date}: dar negauta {q}",
    "cmp.goods.list_date": "{day}, ",
    "cmp.goods.dated": " ({day})",
    "cmp.goods.planned": ", planuojama: {day}",
    "cmp.goods.unconfirmed": ", užsakymas nepatvirtintas",
    "cmp.goods.undated": ". Planuojama data nenurodyta, todėl iš Books duomenų neaišku, kada prekės bus gautos",
    "cmp.goods.reservation": "Rezervacija {n} patalpoje {wh}: {q}",
    "cmp.goods.pending": "Dar nepatvirtinta: {items}.",
    "cmp.goods.transfer": "{q} iš patalpos {wh} į patalpą {to}",
    "cmp.goods.more": "(neparodyta: {n})",
    "cmp.goods.negative": "Patalpoje {wh} likutis neigiamas: {q}.",
    "cmp.goods.closed.one": "Prekės kortelė uždaryta, bet likutis sandėlyje tebėra {q}.",
    "cmp.goods.closed.few": "Prekės kortelė uždaryta, bet likutis sandėlyje tebėra {q}.",
    "cmp.goods.closed.many": "Prekės kortelė uždaryta, bet likutis sandėlyje tebėra {q}.",
    "cmp.goods.varieties": "Ši prekė turi variantų. Į šiuos kiekius neįtraukti prekės variantų užsakymuose ir siuntimuose nurodyti kiekiai.",
    "cmp.goods.rewrite": "Patvirtinus prekių gavimą, Books perskaičiuoja nepatvirtintų siuntimų kiekius. Siuntime kiekis mažesnis nei užsakymo eilutėje.",
    "cmp.goods.numbers": "Sandėlyje esančių prekių serijos arba partijos numeriai",
    "cmp.goods.second": "Antruoju matavimo vienetu Books rodo {b} {unit2}",
    "cmp.goods.history_name": "Prekės istorija",
    "cmp.goods.long": "Prekės istorija ilga. Rodomi tik paskutinių {months} mėnesių duomenys. Likutis sandėlyje nelygintas su istorijos duomenimis.",
    "cmp.goods.mismatch": "Patalpoje {wh} Books rodo likutį {a}, o pagal atsargų judėjimą likutis yra {h}. Iš duomenų neaišku, kuris likutis teisingas. Paprašykite konsultanto patikrinti.",
    "cmp.goods.no_receipt": "Prekės istorijoje nėra patvirtinto prekių gavimo.",
    "cmp.goods.invoice": "Likutį sandėlyje sumažino pati faktūra {n}. Išduotas kiekis: {q}.",
    "cmp.goods.invoice_in": "Faktūra {n} padidino likutį sandėlyje. Gautas kiekis: {q}.",
    "cmp.goods.counted": "Per inventorizaciją suskaičiuota: {q}",
    "cmp.goods.stocktake": "inventorizacija {n}, suskaičiuota {q}",
    "cmp.goods.count": "Per inventorizaciją prekės suskaičiuojamos. Pats inventorizacijos dokumentas likučio nekeičia.",
    "cmp.goods.movements": "Atsargų judėjimas iki šiol: {items}.",
    "cmp.goods.window": "Atsargų judėjimas per paskutinius {months} mėnesius: {items}.",
    "cmp.goods.latest": "Naujausi įrašai: {items}.",
    "cmp.goods.both": "{a} į sandėlį ir {b} iš sandėlio",
    "cmp.goods.SHVc.plural": "siuntimai",
    "cmp.goods.PUVc.plural": "prekių gavimai",
    "cmp.goods.StockMovVc.plural": "perkėlimai",
    "cmp.goods.SDVc.plural": "nurašymai",
    "cmp.goods.RetVc.short": "pirkėjo grąžinimo dokumentas",
    "cmp.goods.RetPUVc.short": "prekių grąžinimo tiekėjui dokumentas",
    "cmp.goods.RetVc.plural": "grąžinimai iš pirkėjų",
    "cmp.goods.RetPUVc.plural": "grąžinimai tiekėjams",
    "cmp.goods.IVVc.plural": "faktūros",
    "cmp.goods.SRVc.plural": "atsargų perkainojimai",
    "cmp.goods.ProdVc.plural": "gaminiai",
    "cmp.goods.ProdOperationVc.plural": "gamybos operacijos",
    "cmp.goods.IVCashVc.plural": "POS faktūros",
    "cmp.goods.SHVc": "Siuntimas",
    "cmp.goods.PUVc": "Prekių gavimas",
    "cmp.goods.StockMovVc": "Perkėlimas",
    "cmp.goods.SDVc": "Nurašymas",
    "cmp.goods.RetVc": "Prekių grąžinimas iš pirkėjo",
    "cmp.goods.RetPUVc": "Prekių grąžinimas tiekėjui",
    "cmp.goods.StockTakeVc": "Inventorizacija",
    "cmp.goods.IVVc": "Faktūra",
    "cmp.goods.SRVc": "Atsargų perkainojimas",
    "cmp.goods.ProdVc": "Gaminys",
    "cmp.goods.ProdOperationVc": "Gamybos operacija",
    "cmp.goods.IVCashVc": "POS faktūra",
    "cmp.goods.hold.SHVc": "patvirtinus atimama iš sandėlio likučio",
    "cmp.goods.hold.PUVc": "dar neužpajamuota sandėlyje",
    "cmp.goods.hold.StockMovVc": "dar negauta",
    "cmp.goods.hold.SDVc": "dar nenurašyta",
    "cmp.goods.hold.RetVc": "dar nepriimta atgal į sandėlį",
    "cmp.goods.hold.RetPUVc": "dar neišduota iš sandėlio",
    "cmp.goods.hold.StockTakeVc": "prekės skaičiuojamos, likutis nesikeičia",
    "cmp.goods.header.one": "Nepatvirtintas {count} sandėlio dokumentas",
    "cmp.goods.header.few": "Nepatvirtinti {count} sandėlio dokumentai",
    "cmp.goods.header.many": "Nepatvirtintų sandėlio dokumentų skaičius – {count}",
    "cmp.goods.SHVc.one": "{count} siuntimas",
    "cmp.goods.SHVc.few": "{count} siuntimai",
    "cmp.goods.SHVc.many": "{count} siuntimų",
    "cmp.goods.PUVc.one": "{count} prekių gavimas",
    "cmp.goods.PUVc.few": "{count} prekių gavimai",
    "cmp.goods.PUVc.many": "{count} prekių gavimų",
    "cmp.goods.StockMovVc.one": "{count} perkėlimas",
    "cmp.goods.StockMovVc.few": "{count} perkėlimai",
    "cmp.goods.StockMovVc.many": "{count} perkėlimų",
    "cmp.goods.SDVc.one": "{count} nurašymas",
    "cmp.goods.SDVc.few": "{count} nurašymai",
    "cmp.goods.SDVc.many": "{count} nurašymų",
    "cmp.goods.RetVc.one": "{count} grąžinimas iš pirkėjo",
    "cmp.goods.RetVc.few": "{count} grąžinimai iš pirkėjų",
    "cmp.goods.RetVc.many": "{count} grąžinimų iš pirkėjų",
    "cmp.goods.RetPUVc.one": "{count} grąžinimas tiekėjui",
    "cmp.goods.RetPUVc.few": "{count} grąžinimai tiekėjams",
    "cmp.goods.RetPUVc.many": "{count} grąžinimų tiekėjams",
    "cmp.goods.StockTakeVc.one": "{count} inventorizacija",
    "cmp.goods.StockTakeVc.few": "{count} inventorizacijos",
    "cmp.goods.StockTakeVc.many": "{count} inventorizacijų",
    "cmp.goods.promised": "Siuntimuose nurodyti kiekiai nėra laisvi: {items}. Patvirtinus siuntimą, Books sumažina kiekvienos sandėlyje apskaitomos prekės likutį siuntime nurodytu kiekiu.",
    "cmp.goods.oldest": "seniausias dokumentas: {day}",
    "cmp.goods.partial": "Dalinis sąrašas.",
    "cmp.goods.wait": "Dokumentą galima sąmoningai palikti nepatvirtintą, pavyzdžiui, kol paaiškės kainos.",
    "cmp.year.menu.maintenance": "Atkurti nustatymus įmonėse!",
    "cmp.year.menu.years": "Ūkiniai metai",
    "cmp.year.menu.locking": "Užrakinimas",
    "cmp.year.menu.series": "Numeravimas -",
    "cmp.year.title": "Pasirengimas naujiems metams",
    "cmp.year.question": "Ar esame pasirengę naujiems metams?",
    "cmp.year.date": "Data",
    "cmp.year.bad_date": "Įveskite naujų ūkinių metų datą formatu YYYY-MM-DD.",
    "cmp.year.what": "Kas tikrinta",
    "cmp.year.state": "Būsena",
    "cmp.year.detail": "Paaiškinimas",
    "cmp.year.action": "Ką daryti",
    "cmp.year.missing": "trūksta",
    "cmp.year.overlaps": "persidengia",
    "cmp.year.ends": "baigiasi",
    "cmp.year.partly": "iš dalies",
    "cmp.year.blocks": "blokuoja",
    "cmp.year.check": "patikrinkite",
    "cmp.year.ok": "viskas gerai",
    "cmp.year.info": "informacija",
    "cmp.year.ready": "Kiek pavyko patikrinti, metams nuo {day} pasirengta.",
    "cmp.year.partial": "Patikrintoje dalyje datai {day} nieko netrūksta. Nepatikrinta: {number}.",
    "cmp.year.todo.one": "Metams nuo {day} dar nepasirengta. Liko {count} užduotis.",
    "cmp.year.todo.few": "Metams nuo {day} dar nepasirengta. Liko {count} užduotys.",
    "cmp.year.todo.many": "Metams nuo {day} dar nepasirengta. Liko {count} užduočių.",
    "cmp.year.unknown": "Nepavyko rasti ūkinių metų pradžios datos.",
    "cmp.year.unread": "Nepavyko patikrinti: {name} ({reg}).",
    "cmp.year.manual": "Patikrinkite programoje Books.",
    "cmp.year.fiscal": "Ūkiniai metai",
    "cmp.year.absent": "Datai {day} nėra ūkinių metų.",
    "cmp.year.current": "Ūkiniai metai prasidėjo {day}, bet jų nėra programoje Books.",
    "cmp.year.none_set": "Programoje Books nenustatyti jokie ūkiniai metai.",
    "cmp.year.gap": "Tarp ūkinių metų yra tarpas.",
    "cmp.year.overlap": "Ūkiniai metai persidengia.",
    "cmp.year.confirm": "Programoje Books negalima patvirtinti šių metų dokumentų.",
    "cmp.year.dates": "Patikrinkite datas nustatyme {years}.",
    "cmp.year.add": "Pridėkite metus nustatyme {years}.",
    "cmp.year.series": "Numeravimas",
    "cmp.year.none": "Nė viena numerių serija nesibaigia. Nieko pridėti nereikia.",
    "cmp.year.continue": "Galiojančių numerių serijų skaičius {before}: {old}, {day}: {new}.",
    "cmp.year.until": "Galiojimas baigiasi {day}: {ranges}.",
    "cmp.year.extend": "Pridėkite naujų metų numerių seriją.",
    "cmp.year.extend_many": "Trūkstamas numerių serijas pridėkite rankiniu būdu.",
    "cmp.year.vat": "PVM kodai",
    "cmp.year.valid.one": "Patikrintas {count} PVM kodas. Galiojimas nesibaigia.",
    "cmp.year.valid.few": "Patikrinti {count} PVM kodai. Nė vieno galiojimas nesibaigia.",
    "cmp.year.valid.many": "Patikrinta {count} PVM kodų. Nė vieno galiojimas nesibaigia.",
    "cmp.year.successor": "Patikrinkite, kuriuos kodus naudoti toliau.",
    "cmp.year.lock": "Užrakinta iki {day} imtinai.",
    "cmp.year.blocked": "Books nepriima dokumentų, kurių data yra {day} ar ankstesnė.",
    "cmp.year.forward": "Pasitarkite su buhalteriu. Datą galima keisti tik į vėlesnę.",
    "cmp.year.unlocked": "Nė vienas mėnuo neužrakintas.",
    "cmp.year.documents": "Patvirtinta: {yes}, nepatvirtinta: {no}. {samples}",
    "cmp.year.wait": "Laukiama, kol bus pridėti ūkiniai metai.",
    "cmp.year.steps": "Sistema > Funkcijos > Apdorojimai > “{maintenance}” prideda metus ir numerių serijas. Jei metus pridedate rankiniu būdu, atverkite Didžioji knyga > Nustatymai > {years}. Jei registre yra kelios numerių serijos, pridėkite jas rankiniu būdu. Per šią jungtį nustatymų keisti negalima.",
    "cmp.year.bank": "Jei naudojate banko sąsają, e. sąskaitas faktūras ar kitą prijungtą sistemą, pridėkite naujus metus prieš pasibaigiant seniesiems.",
    "cmp.year.scope": "Netikrinau numerių serijų asmens kortelėje, nustatymo „Numeravimas nenurodžius kitaip“, avansinio mokėjimo nustatymo, ataskaitų periodų, rezultato sąskaitos ir darbo užmokesčio nustatymų bei numerių serijų. Žr. vadovą estų kalba – {link}",
    "cmp.year.IVCash": "POS faktūros",
    "cmp.year.SD": "Nurašymai",
    "cmp.year.StockMov": "Perkėlimai",
    "cmp.year.Ret": "Grąžinimai",
    "cmp.year.RetPU": "Prekių grąžinimai tiekėjams",
    "cmp.year.StockTake": "Inventorizacija",
    "cmp.year.CO": "Sutartys",
    "cmp.year.CLIn": "Kasos pajamos",
    "cmp.year.CLOut": "Išlaidos",
    "cmp.year.Prod": "Gaminiai",
    "cmp.year.SVO": "Paslaugų užsakymai",
    "cmp.year.WO": "Darbų užsakymai",
    "cmp.year.PR": "Projektai",
    "cmp.year.rate": "Valiutos kursas {day}, {code}",
    "cmp.year.rate_ok": "OK",
    "cmp.year.rate_count": "Valiutų kursai {day}: įvesta {n} iš {total}.",
    "cmp.year.not_yet": "dar neįvestas",
    "cmp.year.rate_action": "Įveskite kursus pasirinkę Sistema > Registrai > Valiutų kursai.",
    "cmp.year.rate_note": "Jei tos dienos kurso nėra, Books naudoja paskutinį ankstesnį kursą ir paprastai apie tai neįspėja. Tikrinu datas ir kursų pokyčius. Tiekėjų avansinių mokėjimų ir sąskaitų, kurių kortelėse valiuta nenurodyta, netikrinu. {link}",
    "cmp.year.rate_unread": "Nepavyko patikrinti: {name}.",
    "cmp.year.sales": "Neapmokėtos pardavimo faktūros",
    "cmp.year.purchases": "Neapmokėtos pirkimo faktūros",
    "cmp.year.prepayments": "Pirkėjų avansiniai mokėjimai",
    "cmp.year.accounts": "Valiutinės sąskaitos",
    "cmp.year.base": "bazinės valiutos",
    "cmp.year.base_rates": "Bazinių valiutų kursai",
    "cmp.year.rates": "valiutų kursai",
    "cmp.year.base_action": "Patikrinkite bazinių valiutų tarpusavio kursą programoje Books.",
    "cmp.year.age.one": "iki metų pabaigos likus {count} dienai",
    "cmp.year.age.few": "iki metų pabaigos likus {count} dienoms",
    "cmp.year.age.many": "iki metų pabaigos likus {count} dienų",
    "cmp.year.no_rate": "Iki šios datos neradau jokio kurso",
    "cmp.year.jump": "Kursas pasikeitė daugiau kaip 8 %",
    "cmp.year.old": "Metų pabaigoje kursas buvo senesnis nei savaitės",
    "cmp.accrual.title": "Laiku neužregistruotos periodizavimo operacijos",
    "cmp.accrual.question": "Kurios periodizavimo eilutės dar neužregistruotos, nors terminas jau suėjo?",
    "cmp.accrual.spec.date": "Terminas iki šios datos imtinai (jei nenurodyta kitaip – vakar)",
    "cmp.accrual.spec.from": "Simuliacijų pradžios data",
    "cmp.accrual.simulation": "Simuliacija",
    "cmp.accrual.origin": "Pirminis dokumentas",
    "cmp.accrual.due": "Terminas",
    "cmp.accrual.amount": "Suma",
    "cmp.accrual.note": "Pastaba",
    "cmp.accrual.as_of": "Iki {day} neužregistruotos periodizavimo operacijos",
    "cmp.accrual.bad": "Naudokite formatą YYYY-MM-DD. Pradžios data negali būti vėlesnė nei šiandien arba terminas, jei jis ankstesnis.",
    "cmp.accrual.years": "Neradau praėjusių ūkinių metų. Nurodykite simuliacijų pradžios datą.",
    "cmp.accrual.unread": "Nepavyko patikrinti: {name}.",
    "cmp.accrual.simulations": "simuliacijų operacijos (galima nuskaityti iki 5 000 simuliacijų)",
    "cmp.accrual.older": "ankstesnių simuliacijų skaičius",
    "cmp.accrual.locks": "operacijų užrakinimas",
    "cmp.accrual.purchase": "Pirkimo faktūra",
    "cmp.accrual.sales": "Pardavimo faktūra",
    "cmp.accrual.missing": "Faktūra nerasta",
    "cmp.accrual.unchecked": "Faktūra nepatikrinta",
    "cmp.accrual.invalid": "Anuliuota faktūra",
    "cmp.accrual.credit": "Kred. įrašas",
    "cmp.accrual.stage": "Metų pabaigos koregavimas, {n} etapas",
    "cmp.accrual.difference": "Debeto ir kredito skirtumas: {amount}",
    "cmp.accrual.locked": "Mėnuo užrakintas",
    "cmp.accrual.outside": "Data nepatenka į programoje Books nustatytus ūkinius metus",
    "cmp.accrual.due_count.one": "Laiku neužregistruota {count} periodizavimo operacija ({total}). Pagal pirkimo faktūras: {p} ({purchase}). Pagal pardavimo faktūras: {s} ({sales}). Ankstyviausias terminas – {oldest}.",
    "cmp.accrual.due_count.few": "Laiku neužregistruotos {count} periodizavimo operacijos ({total}). Pagal pirkimo faktūras: {p} ({purchase}). Pagal pardavimo faktūras: {s} ({sales}). Ankstyviausias terminas – {oldest}.",
    "cmp.accrual.due_count.many": "Laiku neužregistruotų periodizavimo operacijų: {count} ({total}). Pagal pirkimo faktūras: {p} ({purchase}). Pagal pardavimo faktūras: {s} ({sales}). Ankstyviausias terminas – {oldest}.",
    "cmp.accrual.none": "Patikrintose simuliacijose neradau laiku neužregistruotų periodizavimo operacijų pagal faktūras.",
    "cmp.accrual.drafts.one": "{count} operacija ({total}) nesusieta su faktūra. Ankstyviausias terminas – {oldest}. Prieš registruodami patikrinkite, ar tai nėra juodraštis arba planas.",
    "cmp.accrual.drafts.few": "Dar {count} operacijos ({total}) yra simuliacijose be faktūros (simuliacijų: {sims}). Ankstyviausias terminas – {oldest}. Tai gali būti juodraščiai ar planai. Prieš registruodami patikrinkite.",
    "cmp.accrual.drafts.many": "Simuliacijose be faktūros yra dar {count} operacijų ({total}). Simuliacijų: {sims}. Ankstyviausias terminas – {oldest}. Tai gali būti juodraščiai ar planai. Prieš registruodami patikrinkite.",
    "cmp.accrual.uneven.one": "Books negali subalansuoti {count} operacijos. Debetas ir kreditas nesutampa.",
    "cmp.accrual.uneven.few": "Books negali subalansuoti {count} operacijų. Debetas ir kreditas nesutampa.",
    "cmp.accrual.uneven.many": "Books negali subalansuoti {count} operacijų. Debetas ir kreditas nesutampa.",
    "cmp.accrual.stages.one": "Atskirai parodyta metų pabaigos koregavimų: {count}.",
    "cmp.accrual.stages.few": "Atskirai parodyta metų pabaigos koregavimų: {count}.",
    "cmp.accrual.stages.many": "Atskirai parodyta metų pabaigos koregavimų: {count}.",
    "cmp.accrual.range": "Patikrinau simuliacijas nuo {day}. Jei norite įtraukti ankstesnes simuliacijas, nurodykite ankstesnę pradžios datą.",
    "cmp.accrual.older_count.one": "Programoje Books yra {count} ankstesnė simuliacija.",
    "cmp.accrual.older_count.few": "Programoje Books yra {count} ankstesnės simuliacijos.",
    "cmp.accrual.older_count.many": "Ankstesnių simuliacijų programoje Books: {count}.",
    "cmp.accrual.menu": "Operacijas sukurkite pasirinkę Didžioji knyga > Registrai > Simuliacijos > Sukurti > Sukurti operaciją arba Didžioji knyga > Funkcijos > Apdorojimai > Sukurti operacijas iš simuliacijų.",
    "cmp.late.title": "Operacijos po PVM deklaracijos pateikimo ir operacijos, sukurtos ne iš dokumento",
    "cmp.late.question": "Kokios operacijos įvestos pateikus PVM deklaraciją? Kurios operacijos sukurtos ne iš dokumento?",
    "cmp.late.spec.month": "Mėnuo (YYYY-MM)",
    "cmp.late.spec.filed": "PVM deklaracijos pateikimo data",
    "cmp.late.spec.kind": "Dokumento rūšis atskiroms operacijoms peržiūrėti",
    "cmp.late.spec.year": "Auditoriaus sąrašui nurodykite tik ūkinius metus",
    "cmp.late.bad_month": "Nurodykite mėnesį formatu YYYY-MM.",
    "cmp.late.bad_year": "Nurodykite tik keturženklį ūkinių metų numerį.",
    "cmp.late.bad_filed": "Pasirinkite pateikimo datą nuo {end} iki šiandien.",
    "cmp.late.bad_kind": "Pasirinkite vieną dokumento rūšį iš sąrašo: {kinds}.",
    "cmp.late.group": "Grupė",
    "cmp.late.kind": "Rūšis",
    "cmp.late.count": "Skaičius",
    "cmp.late.debit_total": "Debetas iš viso",
    "cmp.late.first": "Pirmas įvedimas",
    "cmp.late.last": "Paskutinis įvedimas",
    "cmp.late.number": "Numeris",
    "cmp.late.date": "Data",
    "cmp.late.entered": "Įvesta",
    "cmp.late.changed": "Pakeista",
    "cmp.late.text": "Tekstas",
    "cmp.late.debit": "Debetas",
    "cmp.late.sales_invoice": "Pardavimo faktūra",
    "cmp.late.purchase_invoice": "Pirkimo faktūra",
    "cmp.late.customer_receipt": "Įplauka",
    "cmp.late.supplier_payment": "Mokėjimas",
    "cmp.late.goods_receipt": "Prekių gavimas",
    "cmp.late.delivery": "Siuntimas",
    "cmp.late.expense_claim": "Avansinė apyskaita",
    "cmp.late.stock_write_off": "Prekių nurašymas",
    "cmp.late.customer_return": "Pirkėjo grąžintos prekės",
    "cmp.late.supplier_return": "Tiekėjui grąžintos prekės",
    "cmp.late.pos_balance": "POS balansas",
    "cmp.late.non_document": "Operacijos, sukurtos ne iš dokumento",
    "cmp.late.other": "Kitas dokumentas (kodas {code})",
    "cmp.late.after": "Įvesta vėliau",
    "cmp.late.later": "Pakeista vėliau",
    "cmp.late.month": "{month} · Įvesta po {day}",
    "cmp.late.after_note": "Po {day} įvesta ataskaitinio mėnesio operacijų: {n} iš {size}. Jų debetas iš viso – {total}.",
    "cmp.late.most": "Didžioji sumos dalis: {kind} ({total}).",
    "cmp.late.later_note": "Iki {day} įvestų ir vėliau pakeistų operacijų: {n}. Jų debetas iš viso – {total}.",
    "cmp.late.none": "Tarp ataskaitinio mėnesio operacijų ({size}) nematau nė vienos, įvestos po {day}.",
    "cmp.late.unread": "Nepavyko patikrinti: {name}.",
    "cmp.late.no_kind": "Nematau vėliau įvestų ar pakeistų šios rūšies operacijų ({kind}).",
    "cmp.late.years": "ūkinių metų kodai",
    "cmp.late.no_year": "Nepavyko vienareikšmiškai nustatyti {year} ūkinių metų.",
    "cmp.late.transactions": "Nepavyko patikrinti Didžiosios knygos operacijų. Vienu kartu galima nuskaityti iki 5 000 operacijų.",
    "cmp.late.open.one": "Matau {count} nepatvirtintą ataskaitinio mėnesio dokumentą — {detail}. Patvirtinus dokumentą Books sukurs operaciją.",
    "cmp.late.open.few": "Matau {count} nepatvirtintus ataskaitinio mėnesio dokumentus — {detail}. Patvirtinus dokumentus Books sukurs operacijas.",
    "cmp.late.open.many": "Nepatvirtintų ataskaitinio mėnesio dokumentų: {count} — {detail}. Patvirtinus dokumentus Books sukurs operacijas.",
    "cmp.late.none_open": "Nematau nepatvirtintų dokumentų su ataskaitinio mėnesio data.",
    "cmp.late.filing": "Naudojau datą {day}. Estijoje numatytoji pateikimo data yra kito mėnesio 20 diena. Galite nurodyti kitą datą.",
    "cmp.late.limits": "Remiuosi programoje Books išsaugotomis datomis. Nematau ištrintų, į kitą mėnesį perkeltų ar ankstesne data importuotų operacijų. Dokumento pakeitimai matomi tik tada, kai pasikeičia operacija.",
    "cmp.late.entries.one": "{count} operacija, debetas iš viso {total}, {users}.",
    "cmp.late.entries.few": "{count} operacijos, debetas iš viso {total}, {users}.",
    "cmp.late.entries.many": "Operacijų: {count}, debetas iš viso {total}, {users}.",
    "cmp.late.users.one": "{count} naudotojas",
    "cmp.late.unsigned": "(operacijos be naudotojo — {n})",
    "cmp.late.users.few": "{count} naudotojai",
    "cmp.late.users.many": "{count} naudotojų",
    "cmp.late.marked.one": "{count} operacija pažymėta kaip sukurta iš simuliacijos.",
    "cmp.late.marked.few": "{count} operacijos pažymėtos kaip sukurtos iš simuliacijos.",
    "cmp.late.marked.many": "Operacijų, pažymėtų kaip sukurtų iš simuliacijos: {count}.",
    "cmp.late.automatic": "Sąraše gali būti ir Books automatiškai sukurtų operacijų. Nustatyti, kaip sukurta operacija, pavyksta ne visada.",
    "cmp.wait.IPVc": "Įplaukos",
    "cmp.wait.OPVc": "Mokėjimai",
    "cmp.wait.ARVc": "neapmokėtos pardavimo faktūros",
    "cmp.wait.APVc": "neapmokėtos pirkimo faktūros",
    "cmp.wait.IVVc": "Pardavimo sąskaitos",
    "cmp.wait.VIVc": "Pirkimo faktūros",
    "cmp.wait.CUVc": "Kontaktai",
    "cmp.wait.VEIVVc": "tiekėjų e. sąskaitos faktūros",
    "cmp.wait.unread": "Nepavyko nuskaityti duomenų ({source}).",
    "cmp.wait.cap": "Nepavyko patikrinti visų duomenų ({source}). Galima nuskaityti iki 5 000 įrašų.",
    "cmp.wait.time": "Patikrai pritrūko laiko ({source}).",
    "cmp.wait.no_sum": "Norėdami sudėti sumas, pasirinkite vieną valiutą.",
    "cmp.wait.read": "Duomenys nuskaityti {day} {time}.",
    "cmp.wait.customers": "Pirkėjai",
    "cmp.wait.suppliers": "Tiekėjai",
    "cmp.deliver.name": "Ką galima išsiųsti šiandien",
    "cmp.deliver.question": "Ką galiu išsiųsti šiandien? Kuriuos užsakymus galime išsiųsti dabar?",
    "cmp.deliver.spec.item": "Prekės kodas: rodyti tik užsakymus su šia preke",
    "cmp.deliver.spec.customer": "Pirkėjo kodas: rodyti tik šio pirkėjo užsakymus",
    "cmp.deliver.answer": "Ar galima išsiųsti šiandien",
    "cmp.deliver.missing": "Ko trūksta",
    "cmp.deliver.full": "visas",
    "cmp.deliver.part": "iš dalies",
    "cmp.deliver.none": "negalima",
    "cmp.deliver.confirm": "tik patvirtinti siuntimą",
    "cmp.deliver.stopped": "sustabdyta",
    "cmp.deliver.unchecked": "nepatikrinta",
    "cmp.deliver.sum": "Užsakymai šiandien: visą kiekį galima išsiųsti – {full}, iš dalies – {part}, negalima išsiųsti – {none}.",
    "cmp.deliver.sum_confirm": "Reikia tik patvirtinti siuntimą: {n}.",
    "cmp.deliver.sum_stopped": "Sustabdyta, nes pirkėjas sustabdytas arba uždarytas: {n}.",
    "cmp.deliver.sum_unchecked": "Nepatikrinta, nes eilutėje yra struktūrinė prekė arba variantas arba nėra prekės kortelės: {n}.",
    "cmp.deliver.shared": "Books ataskaita „Galimų siuntimų sąrašas“ gali rodyti daugiau užsakymų, nes tą patį likutį priskiria kiekvienam užsakymui. Čia kiekvienas vienetas skirtas tik vienam užsakymui.",
    "cmp.deliver.scarce": "{item}: reikia {wanted}, laisva {free}",
    "cmp.deliver.order": "Tų pačių prekių reikia keliems užsakymams: {items}. Pirmiausia prekės skiriamos rezervuotam užsakymui, paskui pagal anksčiausią planuojamą datą. Jei jos nėra, pagal užsakymo datą.",
    "cmp.deliver.elsewhere": "kitose patalpose yra {q}",
    "cmp.deliver.wait": "siuntimas {n} nepatvirtintas",
    "cmp.deliver.day": "Books neleidžia naudoti šios dienos datos: vėlesnis sandėlio įrašas {day}",
    "cmp.deliver.later": "Books neleidžia šioms prekėms naudoti šios dienos datos, nes yra vėlesnis sandėlio įrašas: {items}.",
    "cmp.deliver.serial": "Prieš patvirtindami siuntimą įrašykite serijos arba partijos numerį. Užsakymų: {orders}.",
    "cmp.deliver.main": "Užsakymų be patalpos: {n}. Jiems pritaikiau pagrindinę patalpą {main}.",
    "cmp.deliver.basis": "Įtrauktos sandėlyje apskaitomos prekės iš užsakymų, kuriuos Books laiko atvirais. Įtraukti ir nepatvirtinti užsakymai.",
    "cmp.deliver.no_orders": "Neradau atviro užsakymo, pagal kurį dar reikia išsiųsti prekių.",
    "cmp.deliver.unreadable": "Negaliu pasakyti, ką galima išsiųsti, nes nepavyko perskaityti: {names}.",
    "cmp.deliver.unread": "Nepavyko patikrinti: {names}. Dėl to atsakymas gali pasikeisti.",
    "cmp.deliver.read_orders": "atviri pardavimo užsakymai",
    "cmp.deliver.read_deliveries": "nepatvirtinti siuntimai",
    "cmp.deliver.read_plans": "planuojamų datų nustatymas",
    "cmp.deliver.read_reservations": "prekių rezervacijos",
    "cmp.twice.name": "Ar prekės iš sandėlio nurašytos du kartus arba visai nenurašytos",
    "cmp.twice.question": "Ar prekės nurašytos iš sandėlio du kartus? Kurios prekės, už kurias išrašytos sąskaitos faktūros, dar nenurašytos iš sandėlio?",
    "cmp.twice.spec.sStartDate": "Faktūros data nuo (numatyta prieš tris mėnesius)",
    "cmp.twice.spec.sEndDate": "Faktūros data iki (numatyta šiandien)",
    "cmp.twice.bad": "Nurodykite datas formatu MMMM-mm-dd. Pradžia negali būti vėlesnė už šiandieną ar pabaigą.",
    "cmp.twice.title": "Du kartus nurašytos arba visai nenurašytos prekės, sąskaitos faktūros {start} – {end}",
    "cmp.twice.quantity": "Kiekis",
    "cmp.twice.pair": "faktūra {invoice} ir siuntimas {delivery}",
    "cmp.twice.sum_twice": "Ta pati prekė nurašyta iš sandėlio du kartus: {items}.",
    "cmp.twice.sum_none": "Neradau prekių, kurios būtų nurašytos iš sandėlio du kartus.",
    "cmp.twice.sum_unsure": "Negaliu pasakyti, ar prekės nurašytos du kartus, nes ne viską pavyko patikrinti.",
    "cmp.twice.sum_check": "Galbūt du kartus, patikrinkite: {items}.",
    "cmp.twice.sum_ahead": "Faktūra išrašyta, bet prekės dar sandėlyje: {items}.",
    "cmp.twice.no_delivery": "siuntimo nėra",
    "cmp.twice.twice": "Du kartus: iš sandėlio nurašė ir siuntimas, ir faktūra",
    "cmp.twice.twice_do": "Patikrinkite rankiniu būdu į faktūrą įrašytą eilutę. Jei prekės išsiųstos vieną kartą, likutis per mažas.",
    "cmp.twice.check": "Patikrinkite: to paties pirkėjo siuntimas be užsakymo nurašė tokį patį kiekį",
    "cmp.twice.check_do": "Patikrinkite, ar tai vienas pardavimas. Jei taip, likutis per mažas.",
    "cmp.twice.wait": "Dar sandėlyje: siuntimas nepatvirtintas",
    "cmp.twice.wait_do": "Patvirtinkite siuntimą, kai prekės išsiunčiamos.",
    "cmp.twice.none": "Dar sandėlyje: užsakymas neturi šių prekių siuntimo",
    "cmp.twice.none_do": "Sukurkite siuntimą iš užsakymo, kai prekės išsiunčiamos.",
    "cmp.twice.still": "Faktūrų be užsakymo, kurios nepakeitė likučio: {n}. Tai teisinga, jei prekės išsiunčiamos siuntimu. Jei jas turi nurašyti faktūra, nebuvo pažymėta „Atnaujinti atsargas“.",
    "cmp.twice.old": "Faktūrų, kurių nevertinau, nes jų nėra prekės istorijoje: {n}, naujausia {day}.",
    "cmp.twice.rule": "Įrodymu laikiau prekės istoriją, o ne faktūros žymą „Atnaujinti atsargas“. Net ir su žyma iš užsakymo sukurta eilutė nieko nenurašo, o rankiniu būdu įrašyta eilutė nurašo.",
    "cmp.twice.unreadable": "Negaliu atsakyti, nes nepavyko perskaityti: {names}. Pabandykite trumpesnį laikotarpį.",
    "cmp.twice.unread": "Nepavyko patikrinti: {names}. Atvejų gali būti daugiau.",
    "cmp.twice.read_invoices": "pardavimo faktūros",
    "cmp.twice.read_deliveries": "siuntimai",
    "cmp.twice.read_returns": "prekių grąžinimai iš pirkėjų",
    "cmp.twice.read_orders": "atviri pardavimo užsakymai",
    "cmp.confirm.name": "Kodėl šio sandėlio dokumento negalima patvirtinti",
    "cmp.confirm.question": "Kodėl negaliu patvirtinti siuntimo 176? Kokia data jį galima patvirtinti?",
    "cmp.confirm.spec.document": "delivery (siuntimas), receipt (prekių gavimas) arba movement (perkėlimas)",
    "cmp.confirm.spec.number": "Dokumento numeris",
    "cmp.confirm.bad": "Nurodykite document = delivery, receipt arba movement ir vieno dokumento numerį.",
    "cmp.confirm.title": "{document}: kodėl negalima patvirtinti",
    "cmp.confirm.cause": "Priežastis",
    "cmp.confirm.where": "Kur",
    "cmp.confirm.missing": "Tokio dokumento neradau: {document}.",
    "cmp.confirm.unreadable": "Šio dokumento nepavyko nuskaityti: {document}.",
    "cmp.confirm.confirmed": "{document} jau patvirtintas.",
    "cmp.confirm.stopped": "{document}: Books dabar nepatvirtina. Priežastis: {reason}.",
    "cmp.confirm.setting": "{document}: jūsų nustatymai dabar neleidžia patvirtinti. Priežastis: {reason}.",
    "cmp.confirm.more": "Lentelėje yra ir kitų priežasčių. Books rodo po vieną, todėl pašalinkite visas.",
    "cmp.confirm.unsure": "{document}: negaliu pasakyti, kodėl negalima patvirtinti. Nepavyko patikrinti: {names}.",
    "cmp.confirm.nothing": "{document}: neradau priežasties, kuri trukdytų patvirtinti. Patikrinau: {names}.",
    "cmp.confirm.checked_delivery": "pirkėjas, patalpos, serijos ir partijos numeriai, kiekiai, data",
    "cmp.confirm.checked_receipt": "tiekėjas, prekės, pirkimų užsakymas, patalpos, serijos ir partijos numeriai, kiekiai, data",
    "cmp.confirm.checked_movement": "ar prekės išsiųstos, kiekiai, data",
    "cmp.confirm.earliest": "Anksčiausia tinkama data yra {day}.",
    "cmp.confirm.today": "Tvirtinant Books šiam dokumentui įrašo šios dienos datą. Įjungtas nustatymas „Pakeisti siuntimo ir perkėlimo datą į patvirtinimo datą“.",
    "cmp.confirm.earlier": "Nustatymas „Praleisti nepatvirtintus įrašus“ išjungtas. Tada patvirtinti gali trukdyti ir ankstesnis nepatvirtintas sandėlio dokumentas. Paklauskite manęs, kurie sandėlio dokumentai nepatvirtinti.",
    "cmp.confirm.rights": "Nematau vartotojų teisių ir to, kas trukdo sukurti operaciją didžiojoje knygoje. Jei Books rodo pranešimą, nukopijuokite jo tekstą čia.",
    "cmp.confirm.check_settings": "sandėlio nustatymai",
    "cmp.confirm.check_contact": "kontakto kortelė",
    "cmp.confirm.check_items": "prekių kortelės",
    "cmp.confirm.check_order": "užsakymas",
    "cmp.confirm.check_history": "prekės istorija",
    "cmp.confirm.check_location": "patalpos kortelė",
    "cmp.confirm.check_stock": "likutis sandėlyje",
    "cmp.confirm.check_earlier": "ankstesni nepatvirtinti sandėlio dokumentai",
    "cmp.confirm.sales_order": "Pardavimo užsakymas {number}",
    "cmp.confirm.purchase_order": "Pirkimų užsakymas {number}",
    "cmp.confirm.all_items": "visos prekės",
    "cmp.confirm.closed": "Kontaktas uždarytas",
    "cmp.confirm.closed_do": "Išsiaiškinkite, kodėl kontaktas uždarytas. Jei jis turi būti atidarytas, kontakto kortelėje nuimkite žymą „Uždaryta“.",
    "cmp.confirm.hold": "Kontaktas sustabdytas",
    "cmp.confirm.hold_receipt": "Kontaktas sustabdytas. Books pranešime rašoma, kad jis uždarytas",
    "cmp.confirm.hold_do": "Išsiaiškinkite, kas sustabdė kontaktą. Tada kontakto kortelėje nuimkite žymą „Sustabdyta“.",
    "cmp.confirm.item": "Prekė uždaryta",
    "cmp.confirm.item_do": "Prekės kortelėje nuimkite žymą „Uždarytas“. Po prekių gavimo prekę galėsite vėl uždaryti.",
    "cmp.confirm.order_date": "Data {date} yra ankstesnė už pirkimų užsakymo datą {day}",
    "cmp.confirm.date_do": "Nurodykite {day} arba vėlesnę datą.",
    "cmp.confirm.place": "Eilutės patalpa yra {row}, dokumento patalpa – {head}",
    "cmp.confirm.place_do": "Viename dokumente naudokite vieną patalpą. Kitai patalpai sukurkite atskirą dokumentą.",
    "cmp.confirm.serial": "Trūksta serijos arba partijos numerio",
    "cmp.confirm.serial_do": "Įrašykite numerį eilutėje.",
    "cmp.confirm.later": "Yra vėlesnis sandėlio įrašas: {document}, {day}",
    "cmp.confirm.future": "Sandėlio įrašo data yra ateityje, tikriausiai per klaidą: {document}, {day}",
    "cmp.confirm.future_do": "Patikrinkite to dokumento datą. Iki {day} dėl jo negalima patvirtinti: {place}.",
    "cmp.confirm.unsent": "Prekės nepažymėtos kaip išsiųstos",
    "cmp.confirm.unsent_do": "Pirmiausia pažymėkite „Išsiųsta“. Tada patvirtinkite perkėlimą.",
    "cmp.confirm.location": "Nenurodyta patalpa. Įjungtas nustatymas „Būtina nurodyti patalpą“",
    "cmp.confirm.location_do": "Nurodykite dokumente patalpą.",
    "cmp.confirm.stock": "Nustatymas „Išsiųsti per daug“ neleidžia paimti iš sandėlio daugiau, negu jame yra. Sandėlyje: {have}. Dokumente: {need}",
    "cmp.confirm.stock_do": "Pirmiausia užpajamuokite prekes arba sumažinkite kiekį.",
    "cmp.confirm.over_delivery": "Nustatymas „Leisti siuntimo kiekį didesnį negų Užsakyta“ išjungtas. Pagal užsakymą liko išsiųsti: {have}. Dokumente: {need}",
    "cmp.confirm.over_receipt": "Nustatymas „Gauti per daug“ to neleidžia. Pagal užsakymą liko gauti: {have}. Dokumente: {need}",
    "cmp.confirm.over_do": "Sumažinkite kiekį arba pataisykite užsakymą.",
    "cmp.change.name": "Kodėl šios faktūros negalima pakeisti",
    "cmp.change.question": "Kodėl negaliu pakeisti faktūros 1023? Ar galima atšaukti jos patvirtinimą?",
    "cmp.change.spec.invoice": "Faktūros numeris",
    "cmp.change.spec.side": "sales (pardavimo faktūra, numatytoji parinktis) arba purchases (pirkimo faktūra)",
    "cmp.change.sales": "Pardavimo faktūra",
    "cmp.change.purchases": "Pirkimo faktūra",
    "cmp.change.bad": "Nurodykite vieną faktūros numerį. Jei tai pirkimo faktūra, taip pat nurodykite side = purchases.",
    "cmp.change.title_sale": "Ar pardavimo faktūrą {number} galima pakeisti?",
    "cmp.change.title_purchase": "Ar pirkimo faktūrą {number} galima pakeisti?",
    "cmp.change.finding": "Nustatyta",
    "cmp.change.document": "Dokumentas",
    "cmp.change.means": "Ką tai reiškia",
    "cmp.change.do": "Ką daryti",
    "cmp.change.missing_sale": "Pardavimo faktūros {number} neradau. Jei tai pirkimo faktūra, nurodykite side = purchases.",
    "cmp.change.missing_purchase": "Pirkimo faktūros {number} neradau. Jei tai pardavimo faktūra, lauko side nenurodykite.",
    "cmp.change.unread_sale": "Nepavyko nuskaityti pardavimo faktūros {number}.",
    "cmp.change.unread_purchase": "Nepavyko nuskaityti pirkimo faktūros {number}.",
    "cmp.change.open": "Faktūra {number} nepatvirtinta, todėl ją galima pakeisti. Jei Books pakeitimą atmeta, jūsų vartotojų grupei gali trūkti teisės. Grupės teisių nematau.",
    "cmp.change.confirmed": "Faktūra {number} patvirtinta. Jos negalima pakeisti nei per šią jungtį, nei per žiniatinklio API.",
    "cmp.change.free": "Programoje Books kitų kliūčių neradau, bet jūsų vartotojų grupei reikia teisės atšaukti patvirtinimą. Netikrinau, ar šios faktūros periodizavimo operacijos jau užregistruotos.",
    "cmp.change.unsure": "Negaliu pasakyti, ar programoje Books galima atšaukti jos patvirtinimą. Nepavyko patikrinti: {names}. Patikrinkite tai programoje Books arba paklauskite manęs dar kartą.",
    "cmp.change.sure": "Programoje Books jos patvirtinimo atšaukti negalima. Priežastis: {reasons}.",
    "cmp.change.probable": "Programoje Books jos patvirtinimo tikriausiai negalima atšaukti. Priežastis: {reasons}.",
    "cmp.change.cancelled_note": "Faktūra {number} anuliuota. Books neleidžia keisti anuliuotos faktūros. Padarykite faktūros kopiją ir pataisykite kopiją.",
    "cmp.change.still_open": "Books lange patvirtintoje faktūroje vis dar galima keisti kai kuriuos laukus, pavyzdžiui: mokėjimo terminas, pirkėjo pavadinimas ir adresas, pristatymo adresas, PVM registracijos numeris, kontaktinis asmuo, telefonas, el. paštas, kalba, komentaras, palūkanų kodas, bankas, numatoma apmokėjimo data, siuntimo sąlygos. Negalima keisti: pirkėjas, kitos datos, mokėjimo sąlyga, objektai, valiuta, eilutės, kaina, sąskaita, PVM kodas.",
    "cmp.change.rights": "Jūsų vartotojų grupės teisių nematau. Teisė atšaukti patvirtinimą vadinasi „Panaikinti visų įrašų patvirtinimus“. Pagal numatytuosius nustatymus ji nesuteikta.",
    "cmp.change.way_free": "Jei pirkėjas faktūros dar negavo, programoje Books pasirinkite Įrašas > Anuliuoti, padarykite faktūros kopiją ir pataisykite kopiją. Jei pirkėjas faktūrą jau gavo, sukurkite kred. įrašą ir naują faktūrą. Kred. įrašą galiu parengti aš. Prieš išsaugant jį patvirtinsite jūs.",
    "cmp.change.way_credit": "Išeitis – kred. įrašas ir nauja faktūra. Kred. įrašą galiu parengti aš. Prieš išsaugant jį patvirtinsite jūs.",
    "cmp.change.way_stock": "Sukurkite kred. įrašą. Tada programos Books registre „Grąžinimai“ įveskite prekių grąžinimą ir išrašykite naują faktūrą. Galiu parengti kred. įrašo planą. Prieš išsaugant kred. įrašą jį patvirtinsite jūs.",
    "cmp.change.way_credited": "Faktūra jau turi kred. įrašą. Prieš kurdami dar vieną patikrinkite, ką jis apima.",
    "cmp.change.way_credit_open": "Šiai faktūrai jau sukurtas nepatvirtintas kred. įrašas. Patikrinkite jį prieš kurdami dar vieną.",
    "cmp.change.way_is_credit": "Tai kred. įrašas, todėl kitu kred. įrašu jo pataisyti negalima. Pataisykite jį programoje Books.",
    "cmp.change.way_buy": "Išeitis – pirkimo faktūros kred. įrašas, o po jo teisinga faktūra.",
    "cmp.change.way_buy_free": "Programoje Books pasirinkite Įrašas > Anuliuoti, padarykite faktūros kopiją ir pataisykite kopiją.",
    "cmp.change.unread": "Nepavyko patikrinti: {names}. Ten dar gali būti kliūčių.",
    "cmp.change.check_receipts": "patvirtintos įplaukos ir operacijos",
    "cmp.change.check_payments": "mokėjimai ir operacijos",
    "cmp.change.check_credits": "kred. įrašai",
    "cmp.change.check_waiting": "nepatvirtintos įplaukos",
    "cmp.change.check_lock": "užrakintas laikotarpis",
    "cmp.change.check_items": "sandėlyje apskaitomos prekės",
    "cmp.change.check_queue": "e. sąskaitų faktūrų siuntimo eilė",
    "cmp.change.cancelled": "Anuliuota",
    "cmp.change.cancelled_means": "Books neleidžia keisti anuliuotos faktūros.",
    "cmp.change.cancelled_do": "Padarykite faktūros kopiją ir pataisykite kopiją.",
    "cmp.change.receipt": "Įtraukta į patvirtintą įplauką",
    "cmp.change.receipt_means": "Kol įplauka patvirtinta, Books neleidžia atšaukti faktūros patvirtinimo.",
    "cmp.change.receipt_do": "Pirmiausia atšaukite įplaukos patvirtinimą arba anuliuokite įplauką. Arba sukurkite kred. įrašą.",
    "cmp.change.payment": "Įtraukta į bankui paruoštą arba patvirtintą mokėjimą",
    "cmp.change.payment_means": "Kol mokėjimas paruoštas bankui arba patvirtintas, Books neleidžia atšaukti faktūros patvirtinimo.",
    "cmp.change.payment_do": "Pirmiausia programoje Books pataisykite arba anuliuokite mokėjimą. Arba įveskite kred. įrašą.",
    "cmp.change.credited": "Faktūra turi patvirtintą kred. įrašą",
    "cmp.change.credited_means": "Kol kred. įrašas galioja, Books neleidžia atšaukti faktūros patvirtinimo.",
    "cmp.change.credited_do": "Patikrinkite, ką kred. įrašas apima. Pirmiausia jį anuliuokite tik tada, jei jis neteisingas.",
    "cmp.change.locked": "Laikotarpis užrakintas",
    "cmp.change.locked_means": "Programoje Books laikotarpis užrakintas iki {day}. Faktūros operacijos data – {date}.",
    "cmp.change.locked_do": "Sukurkite kred. įrašą, kurio data būtų neužrakintame mėnesyje.",
    "cmp.change.ledger": "Įtraukta į Didžiosios knygos operaciją",
    "cmp.change.ledger_means": "Šia operacija tikriausiai įskaityta faktūros suma. Tokiu atveju Books neleidžia atšaukti faktūros patvirtinimo.",
    "cmp.change.ledger_do": "Patikrinkite šią operaciją ir pirmiausia pataisykite ją.",
    "cmp.change.stock": "Pakeitė likutį sandėlyje",
    "cmp.change.stock_means": "Jei faktūra pakeitė likutį sandėlyje, Books tikriausiai neleidžia atšaukti jos patvirtinimo.",
    "cmp.change.stock_do": "Sukurkite kred. įrašą, o po to prekių grąžinimą.",
    "cmp.change.sent": "Išsiųsta kaip e. sąskaita faktūra",
    "cmp.change.sent_means": "Verta žinoti: pirkėjas jau turi seną faktūrą. Pakeitimas programoje Books pirkėjo nepasiekia.",
    "cmp.change.sent_do": "Išsiųskite kred. įrašą ir naują faktūrą.",
    "cmp.change.receipt_open": "Įtraukta į nepatvirtintą įplauką",
    "cmp.change.receipt_open_means": "Verta žinoti: tai netrukdo keisti faktūros, bet įplaukos eilutė lieka tokia pati.",
    "cmp.change.receipt_open_do": "Pataisykite ir įplaukos eilutę.",
    "cmp.change.payment_open": "Įtraukta į mokėjimo juodraštį",
    "cmp.change.payment_open_means": "Verta žinoti: tai netrukdo keisti faktūros, bet mokėjimo eilutė lieka tokia pati.",
    "cmp.change.payment_open_do": "Pataisykite ir mokėjimo eilutę.",
    "cmp.change.credit_open": "Faktūra turi nepatvirtintą kred. įrašą",
    "cmp.change.credit_open_means": "Verta žinoti: kažkas jau pradėjo kurti kred. įrašą.",
    "cmp.change.credit_open_do": "Patikrinkite jį prieš kurdami dar vieną.",
    "cmp.change.is_credit": "Tai kred. įrašas",
    "cmp.change.is_credit_means": "Verta žinoti: jis kredituoja čia nurodytą faktūrą.",
    "cmp.change.is_credit_do": "Patikrinkite ir nurodytą faktūrą.",
    "cmp.change.made_from": "Sukurta iš kito įrašo",
    "cmp.change.made_from_means": "Verta žinoti: tai netrukdo keisti faktūros.",
    "cmp.change.made_from_do": "Jei klaida yra ir ten, pataisykite ją ir ten.",
    "cmp.change.from_order": "užsakymas {number}",
    "cmp.change.from_quotation": "pasiūlymas {number}",
    "cmp.change.from_service": "paslaugų užsakymas {number}",
    "cmp.change.from_project": "projektas {number}",
    "cmp.change.from_contract": "sutartis {number}",
    "cmp.cards.title": "Prekių ir pirkėjų kortelių trūkumai",
    "cmp.cards.question": "Kuriose prekių kortelėse trūksta duomenų arba kartojasi brūkšninis kodas? Kurių pirkėjų registracijos numeris arba PVM registracijos numeris nenurodytas arba kartojasi?",
    "cmp.cards.spec.kind": "Tikrinamos kortelės: all (visos), items (prekės) arba customers (pirkėjai)",
    "cmp.cards.spec.months": "Tikrinamų mėnesių skaičius (numatyta 12)",
    "cmp.cards.kind.all": "Visos",
    "cmp.cards.kind.items": "Prekės",
    "cmp.cards.kind.customers": "Pirkėjai",
    "cmp.cards.bad_kind": "Lauke kind nurodykite all, items arba customers.",
    "cmp.cards.bad_months": "Mėnesių skaičių nurodykite teigiamu sveikuoju skaičiumi.",
    "cmp.cards.gap": "Trūkumas",
    "cmp.cards.code": "Kodas",
    "cmp.cards.card_name": "Pavadinimas",
    "cmp.cards.why": "Kodėl tai svarbu",
    "cmp.cards.documents": "Dokumentų skaičius",
    "cmp.cards.commodity": "Nėra ECN kodo",
    "cmp.cards.why.commodity": "Intrastato ataskaitoje šiai prekei nenurodytas kombinuotosios nomenklatūros (ECN) kodas.",
    "cmp.cards.weight": "Nėra svorio",
    "cmp.cards.why.weight": "Intrastato ataskaitoje šios prekės neto masė lygi nuliui.",
    "cmp.cards.barcode": "Kartojasi brūkšninis kodas",
    "cmp.cards.why.barcode": "Nuskaičius kodą randama tik viena iš šių prekių.",
    "cmp.cards.same_as": "Sutampa su: {codes}.",
    "cmp.cards.shared.barcode": "Brūkšninis kodas {value} yra ir čia: {codes}.",
    "cmp.cards.shared.double_registration": "Registracijos numeris {value} yra ir čia: {codes}.",
    "cmp.cards.shared.double_vat": "PVM registracijos numeris {value} yra ir čia: {codes}.",
    "cmp.cards.cost": "Nėra savikainos",
    "cmp.cards.why.cost": "Skaičiuojant bendrąjį pelną visa pardavimo kaina laikoma pelnu.",
    "cmp.cards.group": "Nėra prekės grupės",
    "cmp.cards.why.group": "Pagal jūsų Books nustatymus prekės grupė privaloma.",
    "cmp.cards.registration": "Nėra registracijos numerio",
    "cmp.cards.why.registration": "Pagal šį numerį pirkėjas atpažįstamas PVM deklaracijos faktūrų sąraše ir e. sąskaitose faktūrose.",
    "cmp.cards.vat": "Nėra PVM registracijos numerio",
    "cmp.cards.why.vat": "ES faktūroje su nuliniu PVM turi būti nurodytas pirkėjo PVM registracijos numeris.",
    "cmp.cards.term": "Nėra mokėjimo sąlygos",
    "cmp.cards.why.term": "Books reikalauja faktūroje nurodyti mokėjimo sąlygą.",
    "cmp.cards.address": "Nėra adreso",
    "cmp.cards.why.address": "Faktūroje turi būti nurodytas pirkėjo adresas. Gali būti, kad jis įvestas pačioje faktūroje.",
    "cmp.cards.double_registration": "Kartojasi registracijos numeris",
    "cmp.cards.double_vat": "Kartojasi PVM registracijos numeris",
    "cmp.cards.why.double_registration": "Skola, kredito limitas ir istorija gali būti padalyti tarp šių kortelių.",
    "cmp.cards.why.double_vat": "Skola, kredito limitas ir istorija gali būti padalyti tarp šių kortelių.",
    "cmp.cards.name": "Kortelės vienodu pavadinimu",
    "cmp.cards.why.name": "Patikrinkite, ar likutis sandėlyje ir pardavimai nepadalyti tarp šių kortelių.",
    "cmp.cards.summary": "Patikrinta kortelių: {cards} (iš dokumentų, kurių data nuo {start} iki {end}). Rasta trūkumų: {gaps}.",
    "cmp.cards.partial": "Patikrinta kortelių: {cards} (laikotarpis nuo {start} iki {end}). Kol kas rasta trūkumų: {gaps}. Kai kurios patikros nebaigtos.",
    "cmp.cards.omit_items": "Sąraše nenurodyta, jei trūksta prekės grupės, PVM kodo, vieneto arba brūkšninio kodo{email}, nes tai retai sukelia problemų.",
    "cmp.cards.omit_items_with_group": "Sąraše nenurodyta, jei trūksta PVM kodo, vieneto arba brūkšninio kodo{email}, nes tai retai sukelia problemų.",
    "cmp.cards.omit_email_part": ", taip pat el. pašto adreso",
    "cmp.cards.omit_email": "Pateikiamas tik bendras trūkstamų el. pašto adresų skaičius.",
    "cmp.cards.email_count": "Pirkėjų be el. pašto adreso: {emails}.",
    "cmp.cards.intrastat": "Jei teikiate Intrastato ataskaitas, patikrinkite ECN kodus ir svorį. Intrastato ataskaitas reikia teikti, kai viršijama metinė prekybos riba.",
    "cmp.cards.books_report": "Pirkėjų registracijos numerius ir PVM registracijos numerius programoje Books galite patikrinti naudodami ataskaitą Didžioji knyga → Kontaktų PVM duomenų tikrinimas.",
    "cmp.cards.shorter": "Prašomu laikotarpiu yra per daug dokumentų arba eilučių (riba – 30 000 dokumentų arba 150 000 eilučių). Naudotas trumpesnis laikotarpis: {months} mėn.",
    "cmp.cards.too_many": "Vien paskutinį mėnesį yra per daug dokumentų arba eilučių (riba – 30 000 dokumentų arba 150 000 eilučių). Kortelių patikros užbaigti nepavyko.",
    "cmp.cards.unread": "Nepavyko nuskaityti visų patikrai reikalingų duomenų ({source}).",
    "cmp.cards.time": "Patikrai pritrūko laiko. Ji sustojo nuskaitant duomenis ({source}).",
    "cmp.cards.IVVc": "Pardavimo sąskaitos",
    "cmp.cards.PUVc": "Prekių gavimai",
    "cmp.cards.VIVc": "Pirkimo faktūros",
    "cmp.cards.INVc": "Prekės",
    "cmp.cards.CUVc": "Kontaktai",
    "cmp.cards.ItemSettingBlock": "Prekių nustatymai",
    "cmp.quote.title.follow": "Pasiūlymai, dėl kurių reikia susisiekti su pirkėju",
    "cmp.quote.title.results": "Pasiūlymų rezultatai",
    "cmp.quote.question.follow": "Dėl kurių atvirų pasiūlymų reikia susisiekti su pirkėju?",
    "cmp.quote.question.results": "Kiek mūsų pasiūlymų tapo užsakymais?",
    "cmp.quote.examples.follow": "Kurių pasiūlymų galiojimas baigiasi šią savaitę?\nKurių pasiūlymų galiojimas jau pasibaigė?\nAtviri pasiūlymai pagal pardavėją",
    "cmp.quote.examples.results": "Kokia šiemet mūsų sėkmingų pasiūlymų dalis?\nSėkmingų pasiūlymų dalis pagal pardavėją",
    "cmp.quote.spec.days": "Dienų skaičius iki galiojimo pabaigos (numatyta 7)",
    "cmp.quote.spec.old": "Pasiūlymų be galiojimo datos senumas dienomis (numatyta 30)",
    "cmp.quote.spec.salesperson": "Pardavėjo kodas",
    "cmp.quote.spec.customer": "Pirkėjo kodas",
    "cmp.quote.spec.from": "Pirmoji pasiūlymo data (numatyta paskutinės datos metų pradžia)",
    "cmp.quote.spec.to": "Paskutinė pasiūlymo data (numatyta šiandiena)",
    "cmp.quote.spec.by": "Grupuoti pagal: none (negrupuoti, numatytoji parinktis), month (mėnuo), salesperson (pardavėjas) arba customer (pirkėjas)",
    "cmp.quote.quotation": "Pasiūlymas",
    "cmp.quote.quotations": "Pasiūlymų skaičius",
    "cmp.quote.date": "Data",
    "cmp.quote.customer": "Pirkėjas",
    "cmp.quote.salesperson": "Pardavėjas",
    "cmp.quote.until": "Galioja iki",
    "cmp.quote.net": "Suma be PVM",
    "cmp.quote.currency": "Valiuta",
    "cmp.quote.reason": "Priežastis",
    "cmp.quote.group": "Grupė",
    "cmp.quote.all": "Visi",
    "cmp.quote.none": "Negrupuoti",
    "cmp.quote.month": "Mėnuo",
    "cmp.quote.ordered": "Tapo užsakymu",
    "cmp.quote.share": "Dalis",
    "cmp.quote.accepted": "Priimti arba įtraukti į faktūrą be užsakymo",
    "cmp.quote.rejected": "Atmesti",
    "cmp.quote.closed": "Uždaryti",
    "cmp.quote.undecided": "Neapsispręsta",
    "cmp.quote.quoted_value": "Pasiūlymų suma be PVM",
    "cmp.quote.ordered_value": "Užsakymais tapusių pasiūlymų suma be PVM",
    "cmp.quote.contact": "Atėjo data susisiekti",
    "cmp.quote.contact_field": "Susisiekimo data",
    "cmp.quote.expires": "Iki galiojimo pabaigos liko ne daugiau kaip {days} d.",
    "cmp.quote.expired": "Galiojimas pasibaigė",
    "cmp.quote.old": "Be galiojimo datos ir senesnis nei {days} d.",
    "cmp.quote.no_salesperson": "Be pardavėjo",
    "cmp.quote.no_customer": "Be pirkėjo",
    "cmp.quote.base_currency": "bazinė valiuta",
    "cmp.quote.open_summary": "Atvirų pasiūlymų: {n}, iš viso {total} be PVM ({currency}). Tolesniam susisiekimui į sąrašą įtraukta pasiūlymų: {listed}.",
    "cmp.quote.reason_count": "{reason}: {n}.",
    "cmp.quote.salespeople": "Atviri pasiūlymai pagal pardavėją: {detail}.",
    "cmp.quote.zero_value": "Atvirų pasiūlymų, kurių suma be PVM nulinė arba neigiama: {n}.",
    "cmp.quote.partial": "Atvirų pasiūlymų, kurie galbūt jau iš dalies įtraukti į faktūras: {n}.",
    "cmp.quote.bad_date": "Neperskaitomų datų, kurios laikomos tuščiomis ({field}): {n}.",
    "cmp.quote.results_summary": "Pasiūlymų nuo {start} iki {end}: {n}. Tapo užsakymais: {ordered} ({share} %).",
    "cmp.quote.none_in_period": "Nuo {start} iki {end} pasiūlymų nėra.",
    "cmp.quote.states": "Priimta arba įtraukta į faktūrą be užsakymo: {accepted}. Atmesta: {rejected}. Uždaryta: {closed}. Neapsispręsta: {undecided}, iš jų pasibaigusio galiojimo: {past}.",
    "cmp.quote.base": "Sumos nurodytos be PVM bazine valiuta ({currency}).",
    "cmp.quote.base_unknown": "Sumos nurodytos be PVM bazine valiuta.",
    "cmp.quote.missing_base": "Pasiūlymų be sumos bazine valiuta: {n}. Jie neįtraukti į bendras sumas bazine valiuta.",
    "cmp.quote.win_rate": "Sėkmingų pasiūlymų dalis tarp pasiūlymų, dėl kurių apsispręsta: {share} %.",
    "cmp.quote.too_few_rejected": "Atmestais pažymėta mažiau nei 10 pasiūlymų. Jei prarasti pasiūlymai nežymimi, sėkmingų pasiūlymų dalis būtų per didelė, todėl jos nepateikiu.",
    "cmp.quote.recent": "Tai dabartinis rezultatas. Dar neapsispręsta: {n}, todėl dalis gali padidėti.",
    "cmp.quote.cap": "Nuskaitant registrą {register} viršyta 30 000 pasiūlymų riba. Prašykite trumpesnio laikotarpio.",
    "cmp.quote.narrow_results": "Naudokite laukus from ir to.",
    "cmp.quote.unread": "Nepavyko nuskaityti tinkamų duomenų iš registro {register}.",
    "cmp.quote.bad_days": "Lauke {field} nurodykite neneigiamą sveikąjį skaičių.",
    "cmp.quote.bad_code": "Lauke {field} nurodykite kodą.",
    "cmp.quote.bad_by": "Lauke by nurodykite none, month, salesperson arba customer.",
    "cmp.quote.bad_period": "Naudokite formatą YYYY-MM-DD. Pradžios data negali būti vėlesnė už pabaigos datą.",
    "cmp.contract.title": "Sutartys, pagal kurias reikia išrašyti faktūrą",
    "cmp.contract.question": "Pagal kurias sutartis reikia išrašyti faktūrą?",
    "cmp.contract.examples": "Kurias sutartis faktūrų kūrimo funkcija praleis ir kodėl?\nPagal kurias sutartis faktūra niekada neišrašyta?",
    "cmp.contract.spec.date": "Faktūros data iki (imtinai, numatyta šiandiena)",
    "cmp.contract.spec.customer": "Pirkėjo kodas",
    "cmp.contract.contract": "Sutartis",
    "cmp.contract.customer": "Pirkėjas",
    "cmp.contract.state": "Būsena",
    "cmp.contract.periods": "Laikotarpiai be faktūros",
    "cmp.contract.first": "Ankstyviausia apskaičiuota faktūros data",
    "cmp.contract.last": "Vėliausia apskaičiuota faktūros data",
    "cmp.contract.net_period": "Laikotarpio suma be PVM",
    "cmp.contract.net_waiting": "Neišrašytų faktūrų suma be PVM",
    "cmp.contract.currency": "Valiuta",
    "cmp.contract.invoiced": "Paskutinės faktūros data",
    "cmp.contract.reason": "Priežastis",
    "cmp.contract.due": "Reikia išrašyti faktūrą",
    "cmp.contract.skipped": "Bus praleista",
    "cmp.contract.nothing": "Nėra ko įtraukti į faktūrą",
    "cmp.contract.check": "Patikrinkite programoje Books",
    "cmp.contract.unconfirmed": "Sutartis nepatvirtinta",
    "cmp.contract.no_start": "Nėra pradžios datos",
    "cmp.contract.zero_period": "Laikotarpio trukmė lygi nuliui",
    "cmp.contract.on_hold": "Pirkėjui pažymėta „Sustabdyta“",
    "cmp.contract.blocked": "Pirkėjas uždarytas",
    "cmp.contract.zero_value": "Sutarties suma lygi nuliui",
    "cmp.contract.row_period": "Eilutės turi savo faktūrų išrašymo laikotarpį. Patikrinkite Books ataskaitą „Faktūruotinos sutartys“.",
    "cmp.contract.calendar_month": "Įmonė faktūras išrašo pagal kalendorinius mėnesius. Patikrinkite Books ataskaitą „Faktūruotinos sutartys“.",
    "cmp.contract.customer_unchecked": "Patikrinkite pirkėjo būseną programoje Books.",
    "cmp.contract.settings_unchecked": "Patikrinkite sutarčių nustatymus programoje Books.",
    "cmp.contract.bad_data": "Patikrinkite sutarties datas, faktūrų išrašymo nustatymus ir sumas programoje Books.",
    "cmp.contract.bad_date": "Nurodykite tinkamą datą formatu YYYY-MM-DD.",
    "cmp.contract.bad_customer": "Nurodykite vieno pirkėjo kodą.",
    "cmp.contract.no_sum": "Apytiksles sumas be PVM pagal valiutą rasite pirmoje pastaboje.",
    "cmp.contract.no_contracts": "Sutarčių nerasta.",
    "cmp.contract.no_contracts_customer": "Pirkėjo {code} sutarčių nerasta.",
    "cmp.contract.none_due": "Iki šios datos nėra sutarčių, pagal kurias reikėtų išrašyti faktūrą.",
    "cmp.contract.none_checked": "Sutartyse, kurias galėjau patikrinti, neradau laikotarpių, už kuriuos reikia išrašyti faktūrą.",
    "cmp.contract.base_currency": "Bazinė valiuta",
    "cmp.contract.unread": "Programoje Books nepavyko nuskaityti registro {register}.",
    "cmp.contract.contract_cap": "Nuskaitant registrą COVc pasiekta 5 000 įrašų riba. Jei sutarčių yra daugiau, likusios nenuskaitytos.",
    "cmp.contract.customer_missing": "Registre CUVc trūko kai kurių pirkėjų įrašų arba būsenų.",
    "cmp.contract.due_count.one": "Sutartys, pagal kurias reikia išrašyti faktūras: {count} ({periods}). Apytikslė suma be PVM: {amounts}.",
    "cmp.contract.due_count.few": "Faktūras reikia išrašyti pagal {count} sutartis ({periods}). Apytikslė suma be PVM: {amounts}.",
    "cmp.contract.due_count.many": "Faktūras reikia išrašyti pagal {count} sutarčių ({periods}). Apytikslė suma be PVM: {amounts}.",
    "cmp.contract.period_count.one": "{count} laikotarpis",
    "cmp.contract.period_count.few": "{count} laikotarpiai",
    "cmp.contract.period_count.many": "{count} laikotarpių",
    "cmp.contract.skip_count": "Sutarčių, kurias Books praleis: {n}. Priežastys: {reasons}.",
    "cmp.contract.nothing_count": "Sutarčių, kurių suma lygi nuliui: {n}.",
    "cmp.contract.current.one": "{count} sutartis neturi laikotarpių, už kuriuos reikia išrašyti faktūrą.",
    "cmp.contract.current.few": "{count} sutartys neturi laikotarpių, už kuriuos reikia išrašyti faktūrą.",
    "cmp.contract.current.many": "{count} sutarčių neturi laikotarpių, už kuriuos reikia išrašyti faktūrą.",
    "cmp.contract.never": "Sutarčių, pagal kurias reikia išrašyti faktūrą, bet nei sutartyje, nei jos eilutėse nėra paskutinės faktūros datos: {n}. Gali būti, kad pagal tokias sutartis faktūra niekada neišrašyta.",
    "cmp.contract.old_gaps": "Už ankstesnius laikotarpius įmonė galėjo išrašyti faktūras kitu būdu. Kurdama faktūras, Books gali perskaičiuoti kainas.",
    "cmp.contract.preview": "Sutarčių, kurias reikia patikrinti Books ataskaitoje „Faktūruotinos sutartys“: {n}. Ataskaitos datos gali skirtis nuo tikrųjų faktūrų datų.",
    "cmp.contract.menu": "Programoje Books atverkite Sutartys > Funkcijos > Apdorojimai > Sukurti sutarties faktūras. Kaip faktūros datos laikotarpio pabaigą nurodykite {day}. Per šią jungtį šios funkcijos paleisti negalima.",
    "cmp.pay.title": "Faktūros nepatvirtintose įplaukose arba mokėjimuose",
    "cmp.pay.question": "Kurios neapmokėtos faktūros nurodytos nepatvirtintose įplaukose, mokėjimų juodraščiuose arba bankui paruoštuose mokėjimuose?",
    "cmp.pay.spec.side": "Pirkėjai (customers, numatytoji parinktis) arba tiekėjai (suppliers)",
    "cmp.pay.spec.invoice": "Mūsų faktūros numeris",
    "cmp.pay.spec.customer": "Pirkėjo kodas",
    "cmp.pay.spec.supplier": "Tiekėjo kodas",
    "cmp.pay.bad": "Pasirinkite customers (pirkėjai) arba suppliers (tiekėjai). Jei reikia, nurodykite tik atitinkamą kodą ir teigiamą faktūros numerį.",
    "cmp.pay.invoice": "Faktūra",
    "cmp.pay.supplier": "Tiekėjas",
    "cmp.pay.number": "Tiekėjo faktūros numeris",
    "cmp.pay.due": "Mokėjimo terminas",
    "cmp.pay.open": "Neapmokėta suma",
    "cmp.pay.on_pay": "Suma mokėjimuose",
    "cmp.pay.currency": "Valiuta",
    "cmp.pay.payments": "Mokėjimai",
    "cmp.pay.note": "Pastaba",
    "cmp.pay.customer": "Pirkėjas",
    "cmp.pay.on_rec": "Suma įplaukose",
    "cmp.pay.receipts": "Įplaukos",
    "cmp.pay.absent": "Faktūra {n} nenurodyta nė vienoje nepatvirtintoje įplaukoje. Neapmokėta suma – {amount}.",
    "cmp.pay.absent_buy": "Pirkimo faktūra {n} nenurodyta nė viename nepatvirtintame mokėjime. Neapmokėta suma – {amount}.",
    "cmp.pay.not_listed": "Faktūros {n} neradau nei pasirinktuose dokumentuose, nei neapmokėtų faktūrų sąraše.",
    "cmp.pay.more": " ir dar {n}",
    "cmp.pay.conflict": "Faktūrai {n} nurodytos skirtingos valiutos. Patikrinkite sumas programoje Books.",
    "cmp.pay.draft": "juodraštis",
    "cmp.pay.part": "dalis sumos",
    "cmp.pay.over": "daugiau nei neapmokėta suma, galimas dvigubas įvedimas",
    "cmp.pay.odd": "Faktūra {n}: įvesta {on}, neapmokėta {due} ({kind}).",
    "cmp.pay.ordered": "mokėjimas paruoštas bankui, dar neatliktas (dalis sumos)",
    "cmp.pay.hidden": "mokėjimas paruoštas bankui, dar neatliktas (visa suma, faktūros nebėra neapmokėtų faktūrų sąraše)",
    "cmp.pay.owed": "Faktūra {n} nurodyta bankui paruoštame mokėjime. Books rodo, kad neapmokėta suma yra {open}. Iki patvirtinimo skola tiekėjui yra {owed}.",
    "cmp.pay.drafts": "Neapmokėtos pirkimo faktūros mokėjimų juodraščiuose: {n} iš {total}. Dokumentai: {docs}. Dengiama skolos suma – {debt}.",
    "cmp.pay.one_draft": "Dokumentai, į kuriuos įtraukta pirkimo faktūra {n}: {docs}. Dengiama skolos suma – {debt}.",
    "cmp.pay.sales": "Neapmokėtos faktūros nepatvirtintose įplaukose: {n} iš {total}. Dokumentai: {docs}. Dengiama skolos suma – {debt}.",
    "cmp.pay.one_sale": "Dokumentai, į kuriuos įtraukta faktūra {n}: {docs}. Dengiama skolos suma – {debt}. Kol įplauka nepatvirtinta, Books faktūrą laiko neapmokėta.",
    "cmp.pay.orders": "Nepatvirtintų bankui paruoštų mokėjimų: {docs}. Juose nurodyta pirkimo faktūrų: {n} ({amount}). Iš jų pradelstų: {late}.",
    "cmp.pay.late": "Pradelstų faktūrų: {n}.",
    "cmp.pay.remind": "Pradelstų faktūrų: {n}. Kol įplauka nepatvirtinta, Books faktūrą rodo pradelstų faktūrų sąraše. Prieš siųsdami priminimus patikrinkite ir patvirtinkite įplaukas.",
    "cmp.pay.none": "Neradau nepatvirtintų įplaukų su neapmokėtomis faktūromis.",
    "cmp.pay.no_pay": "Neradau nepatvirtintų mokėjimų su šiomis faktūromis.",
    "cmp.pay.stale": "Pagal šias faktūras mokėti nebereikia (faktūra – dokumentas): {rows}. Patikrinkite prieš patvirtindami, nes jau apmokėta faktūra būtų permokėta.",
    "cmp.pay.age": "Įplaukų senumas: {days} d. Senesnių nei 30 dienų: {old}.",
    "cmp.pay.draft_age": "Mokėjimų juodraščių senumas: {days} d. Senesnių nei 30 dienų: {old}.",
    "cmp.pay.order_age": "Bankui paruoštų mokėjimų senumas: {days} d. Senesnių nei 30 dienų: {old}.",
    "cmp.pay.advance": "Neįskaičiuotos avansinių mokėjimų eilutės be faktūros: {n} ({amount}).",
    "cmp.pay.account": "Neįskaičiuotos eilutės be faktūros: {n}.",
    "cmp.ein.title": "Gautos e. sąskaitos faktūros, kurioms dar nesukurtos pirkimo faktūros",
    "cmp.ein.question": "Kurios gautos tiekėjų e. sąskaitos faktūros dar neapdorotos arba gautos du kartus?",
    "cmp.ein.spec.supplier": "Tiekėjo kodas arba pavadinimo dalis",
    "cmp.ein.spec.since": "Faktūros data nuo",
    "cmp.ein.bad": "Nurodykite tiekėjo kodą arba pavadinimą. Faktūros datą įveskite formatu YYYY-MM-DD.",
    "cmp.ein.date": "Data",
    "cmp.ein.supplier": "Tiekėjas",
    "cmp.ein.number": "Tiekėjo faktūros numeris",
    "cmp.ein.total": "Iš viso",
    "cmp.ein.currency": "Valiuta",
    "cmp.ein.due": "Mokėjimo terminas",
    "cmp.ein.state": "Būsena",
    "cmp.ein.empty": "Ši įmonė programoje Books neturi tiekėjų e. sąskaitų faktūrų.",
    "cmp.ein.none": "Pagal šią atranką neradau neapdorotų tiekėjų e. sąskaitų faktūrų.",
    "cmp.ein.link": "netinkamas susiejimas",
    "cmp.ein.waiting": "laukia apdorojimo",
    "cmp.ein.twice": "gauta du kartus",
    "cmp.ein.copies": "kopijų: {n}",
    "cmp.ein.credit": "kred. įrašas",
    "cmp.ein.summary": "Laukia apdorojimo: {invoices} ({records}). Iš viso – {amount}. Daugiau nei kartą gautų faktūrų: {repeated}.",
    "cmp.ein.credits": "Iš bendros sumos atėmiau {amount} ({credits}).",
    "cmp.ein.credit_count.one": "{count} kred. įrašas",
    "cmp.ein.credit_count.few": "{count} kred. įrašai",
    "cmp.ein.credit_count.many": "{count} kred. įrašų",
    "cmp.ein.late": "Pradelstų faktūrų: {n}. Seniausios faktūros data – {day} (prieš {days} d.).",
    "cmp.ein.manual": "Jau įvesta rankiniu būdu (skliaustuose – pirkimo faktūrų numeriai): {numbers}. Books nepažymi, kad e. sąskaitos faktūros apdorotos.",
    "cmp.ein.bad_links": "Pažymėta kaip apdorota, bet susieta netinkamai ({n}): {numbers}. Patikrinkite programoje Books.",
    "cmp.ein.handled": "Jau apdorota ({n}): {numbers}.",
    "cmp.ein.rejected": "Books pažymėjo kaip atmestas ({n}): {numbers}.",
    "cmp.ein.others": "Tas pats numeris nurodytas kito tiekėjo faktūroje: {numbers}.",
    "cmp.ein.unmatched": "Šis numeris jau nurodytas pirkimo faktūroje, bet nepavyko rasti atitinkančio tiekėjo ({n}): {numbers}. Patikrinkite programoje Books.",
    "cmp.ein.unchecked": "Šių faktūrų numerių patikrinti negaliu: {numbers}.",
    "cmp.ein.blank": "Praleidau tuščius įrašus be tiekėjo, numerio ir bendros sumos. Įrašų skaičius – {n}.",
    "cmp.pay.pay.one": "{count} mokėjimas",
    "cmp.pay.pay.few": "{count} mokėjimai",
    "cmp.pay.pay.many": "{count} mokėjimų",
    "cmp.pay.rec.one": "{count} įplauka",
    "cmp.pay.rec.few": "{count} įplaukos",
    "cmp.pay.rec.many": "{count} įplaukų",
    "cmp.pay.receipts_doc.one": "{count} nepatvirtinta įplauka",
    "cmp.pay.receipts_doc.few": "{count} nepatvirtintos įplaukos",
    "cmp.pay.receipts_doc.many": "{count} nepatvirtintų įplaukų",
    "cmp.pay.drafts_doc.one": "{count} mokėjimo juodraštis",
    "cmp.pay.drafts_doc.few": "{count} mokėjimų juodraščiai",
    "cmp.pay.drafts_doc.many": "{count} mokėjimų juodraščių",
    "cmp.ein.invoices.one": "{count} tiekėjo faktūra",
    "cmp.ein.invoices.few": "{count} tiekėjų faktūros",
    "cmp.ein.invoices.many": "{count} tiekėjų faktūrų",
    "cmp.ein.records.one": "{count} įrašas",
    "cmp.ein.records.few": "{count} įrašai",
    "cmp.ein.records.many": "{count} įrašų",
    "cmp.ledger.title": "Knygos ir balanso sąskaitos palyginimas",
    "cmp.ledger.side": "Knyga",
    "cmp.ledger.customers": "Pardavimų knyga",
    "cmp.ledger.suppliers": "Pirkimų knyga",
    "cmp.ledger.account": "Kontrolinė sąskaita",
    "cmp.ledger.cause": "Priežastis",
    "cmp.ledger.document": "Dokumentas",
    "cmp.ledger.date": "Data",
    "cmp.ledger.contact": "Kontaktas",
    "cmp.ledger.name": "Pavadinimas",
    "cmp.ledger.normal": "Ar įprasta?",
    "cmp.ledger.on_account": "Sąskaitoje",
    "cmp.ledger.in_ledger": "Knygoje",
    "cmp.ledger.difference": "Skirtumas",
    "cmp.ledger.yes": "taip",
    "cmp.ledger.can_be": "gali būti",
    "cmp.ledger.no": "ne",
    "cmp.ledger.not_known": "nežinoma",
    "cmp.ledger.action": "Ką daryti",
    "cmp.ledger.bad_side": "Lauke side pasirinkite customers arba suppliers.",
    "cmp.ledger.bad_account": "Įveskite vienos sąskaitos kodą.",
    "cmp.ledger.bad_date": "Įveskite šiandienos arba ankstesnę datą formatu YYYY-MM-DD.",
    "cmp.ledger.no_report": "Šiame ataskaitų sąraše balanso nėra.",
    "cmp.ledger.invalid": "Nepavyko nuskaityti iš Books gautos sumos.",
    "cmp.ledger.no_account": "Įveskite vieną kontrolinę sąskaitą. Nei nustatymuose, nei faktūrose nerasta jokios sąskaitos.",
    "cmp.ledger.sign": "Pagal operacijas nepavyko patikrinti įsipareigojimo likučio ženklo. Palyginimui naudojamas balanse nurodytas ženklas.",
    "cmp.ledger.absent": "Balanse nebuvo kontrolinės sąskaitos ({codes}). Patikrinkite balanso aprašą.",
    "cmp.ledger.calendar": "Ūkinių metų duomenys nepasiekiami. Lyginama pagal kalendorinius metus.",
    "cmp.ledger.whole": "Sąskaitos likutis apima tik nurodytą sąskaitą. Knygos suma apima visą knygą.",
    "cmp.ledger.fallback": "Nustatymuose nerasta kontrolinių sąskaitų. Lyginama pagal faktūrose nurodytas sąskaitas.",
    "cmp.ledger.changed": "Operacijų skaičius vėl pasikeitė per antrą patikrą. Pakartokite palyginimą.",
    "cmp.ledger.count_limit": "Operacijų skaičius pasiekė nuskaitymo ribą. Kai kurios naujos operacijos galėjo likti nepastebėtos.",
    "cmp.ledger.limit": "Net paskutinio mėnesio įrašų skaičius viršijo nuskaitymo ribą. Dokumentai nepalyginti. Rodomos tik bendros sumos.",
    "cmp.ledger.shorter": "Viso laikotarpio įrašų skaičius viršijo nuskaitymo ribą. Dokumentai palyginti nuo {start}.",
    "cmp.ledger.unread": "Palyginimas neišsamus, nes Books nepateikė visų dokumentų.",
    "cmp.ledger.no_years": "Books nepateikė ūkinių metų, todėl negalima palyginti ankstesnės datos duomenų. Paprašykite palyginti šiandienos duomenis.",
    "cmp.ledger.earlier": "Ankstesnėje metų dalyje buvo per daug operacijų, kad būtų galima visas nuskaityti. Mokėjimų be faktūros suma gali būti neišsami.",
    "cmp.ledger.unknown": "Nepavyko apskaičiuoti vėlesnių įrašų vertės. Šios datos knygos suma ir skirtumas nežinomi.",
    "cmp.ledger.currency": "Kurso skirtumai, perkainojimai, nurašymai ir sumos antrąja bazine valiuta gali būti rodomi kaip operacijos arba likti nepaaiškinti.",
    "cmp.ledger.equal": "{day} sąskaitos {account} ({name}) likutis sutampa su neapmokėtų faktūrų suma. Abi sumos yra {account_total}.",
    "cmp.ledger.summary": "{day} sąskaitos {account} ({name}) likutis: {account_total}. Neapmokėtų faktūrų suma: {open_invoices}. Skirtumas: {difference}. Rasta dokumentuose: {found_in_documents}. Laikinas skirtumas, taisyti nereikia: {normal_timing}. Žinoma, kur atsirado skirtumas, bet priežastis neaiški: {cause_unknown}. Nerasta: {not_located}.",
    "cmp.ledger.timing": "Nieko taisyti nereikia. Skirtumas laikinas.",
    "cmp.ledger.only_prepayments": "Nieko taisyti nereikia. Skirtumas atsirado tik dėl avansinių mokėjimų arba mokėjimų be faktūros.",
    "cmp.ledger.report_difference": "Knygos ataskaitoje iš neapmokėtų faktūrų sumos atimami avansiniai mokėjimai ir mokėjimai be faktūros.",
    "cmp.ledger.account_line": "Sąskaitos {code} ({name}) likutis: {amount}. Neapmokėtų faktūrų suma: {opened}. Skirtumas: {difference}.",
    "cmp.ledger.sales_report": "Pardavimų knyga",
    "cmp.ledger.purchase_report": "Pirkimų knyga",
    "cmp.ledger.report": "Nepanaudoti avansai: {prepayments}, mokėjimai be faktūros: {on_account}. Ataskaitos „{report}“ bendra suma: {report_total}.",
    "cmp.ledger.no_prepayments": "Nepavyko nuskaityti nepanaudotų avansų. Ataskaitos „{report}“ bendra suma nežinoma.",
    "cmp.ledger.dated": "Jei pasirinkta ankstesnė data, čia pateikta ataskaitos suma yra apytikslė. Ją gali pakeisti vėliau panaudoti avansai, kred. įrašai ir valiutų kursai.",
    "cmp.ledger.ai": "Nurodymas dirbtiniam intelektui: likučiui nėra operacijos. Neieškokite priežasties kitose ataskaitose.",
    "cmp.ledger.sales_credit": "Pardavimo kred. įrašas",
    "cmp.ledger.purchase_credit": "Pirkimo kred. įrašas",
    "cmp.ledger.201": "Pardavimo sąskaita faktūra",
    "cmp.ledger.202": "Įplauka",
    "cmp.ledger.203": "Pirkimo faktūra",
    "cmp.ledger.204": "Mokėjimas tiekėjui",
    "cmp.ledger.FBVc": "Pradinis likutis",
    "cmp.ledger.journal": "Operacija",
    "cmp.ledger.other": "Dokumentas",
    "cmp.ledger.journal_no_contact": "Sąskaitos operacija be kontakto",
    "cmp.ledger.journal_no_invoice": "Operacija su kontaktu, bet be faktūros",
    "cmp.ledger.payment_ordered": "Pateiktas mokėjimo tiekėjui nurodymas, bet mokėjimas nepatvirtintas",
    "cmp.ledger.other_account": "Faktūra užregistruota kitoje sąskaitoje",
    "cmp.ledger.changed_transaction": "Operacija skiriasi nuo dokumento",
    "cmp.ledger.no_transaction": "Patvirtintam dokumentui tikriausiai nesukurta operacija",
    "cmp.ledger.different_dates": "Skirtingos datos",
    "cmp.ledger.credit_missing_invoice": "Kred. įraše nurodytos faktūros nėra",
    "cmp.ledger.credit_unconfirmed_invoice": "Kred. įraše nurodyta faktūra nepatvirtinta",
    "cmp.ledger.credit_other_contact": "Kred. įrašas susietas su kito pirkėjo faktūra",
    "cmp.ledger.opening": "Pradinio likučio įrašas",
    "cmp.ledger.balance_without_transaction": "Balanse be operacijos",
    "cmp.ledger.before_window": "Prieš {date}",
    "cmp.ledger.prepayment": "Sąskaitoje yra įplaukos eilutė be faktūros (avansas)",
    "cmp.ledger.other_document": "Operacija tikriausiai sukurta pagal kitos rūšies dokumentą",
    "cmp.ledger.no_effect": "Operacija tikriausiai neturi atitinkamo įrašo knygoje",
    "cmp.ledger.supplier_prepayment": "Sąskaitoje yra mokėjimo eilutė be faktūros (avansas)",
    "cmp.ledger.supplier_credit": "Kred. įrašas susietas su kito tiekėjo faktūra",
    "cmp.ledger.do.journal_no_contact": "Jei operacija susijusi su faktūra, vietoj operacijos įveskite įplauką arba kred. įrašą ir stornuokite operaciją (Didžioji knyga > Operacijos).",
    "cmp.ledger.do.supplier_journal_no_contact": "Jei operacija susijusi su faktūra, vietoj operacijos įveskite mokėjimą arba kred. įrašą ir stornuokite operaciją (Didžioji knyga > Operacijos).",
    "cmp.ledger.do.journal_no_invoice": "Ataskaitoje Pardavimų knyga ši suma rodoma kaip įplauka be faktūros. Jei taip ir numatyta, nieko nekeiskite.",
    "cmp.ledger.do.supplier_journal_no_invoice": "Ataskaitoje Pirkimų knyga ši suma rodoma kaip mokėjimas be faktūros. Jei taip ir numatyta, nieko nekeiskite.",
    "cmp.ledger.do.payment_ordered": "Kai bankas atliks mokėjimą, mokėjimo įraše pažymėkite „Tvirtinti“ (Pirkimų knyga > Mokėjimai).",
    "cmp.ledger.do.other_account": "Jei neketinote naudoti sąskaitos {other_account}, kredituokite faktūrą ir sukurkite naują.",
    "cmp.ledger.do.changed_transaction": "Atverkite dokumento operaciją ir patikrinkite, kuri suma teisinga (operacijoje {posted}, dokumente {document}).",
    "cmp.ledger.do.no_transaction": "Jei dokumentas nėra pradinio likučio faktūra, kurios data ankstesnė už nustatyme „Operacijų sukūrimo kontrolė“ nurodytą pradžios datą, sukurkite dokumento operaciją pasirinkę Apdorojimai > Sukurti DK operacijas.",
    "cmp.ledger.do.different_dates": "Skirtumas yra tik tarp dokumento datos ir operacijos datos. Jei taip ir numatyta, nieko taisyti nereikia.",
    "cmp.ledger.do.credit_missing_invoice": "Kred. įraše patikrinkite kredituojamos faktūros numerį ({invoice}) ir pataisykite jį nauju kred. įrašu.",
    "cmp.ledger.do.credit_unconfirmed_invoice": "Patvirtinkite faktūrą {invoice} arba pataisykite kred. įrašą.",
    "cmp.ledger.do.credit_other_contact": "Bendra suma teisinga, bet abiejų pirkėjų likučiai neteisingi. Taisykite tik tuo atveju, jei taip nebuvo numatyta.",
    "cmp.ledger.do.supplier_credit_other_contact": "Bendra suma teisinga, bet abiejų tiekėjų likučiai neteisingi. Taisykite tik tuo atveju, jei taip nebuvo numatyta.",
    "cmp.ledger.do.opening": "Palyginkite pradinį sąskaitos likutį (Didžioji knyga > Nustatymai > Pradiniai likučiai) su pradžioje įvestomis neapmokėtomis faktūromis.",
    "cmp.ledger.do.balance_without_transaction": "Čia priežasties nustatyti nepavyksta. Kreipkitės į Books pagalbos tarnybą.",
    "cmp.ledger.do.before_window": "Jei norite matyti tų metų dokumentus, paprašykite tokio pat palyginimo ir nurodykite datą {previous}.",
    "cmp.ledger.do.prepayment": "Nieko taisyti nereikia. Skirtumas išliks, kol avansas bus susietas su faktūra.",
    "cmp.ledger.do.other_document": "Atverkite operaciją ir pažiūrėkite, pagal kurį dokumentą ji sukurta.",
    "cmp.column.measure": "Rodiklis",
    "cmp.excel.month": "Mėnuo",
    "cmp.month.title": "Mėnesio apžvalga",
    "cmp.month.question": "Kaip sekėsi praėjusį mėnesį? Kaip įmonei sekasi šį mėnesį? Santrauka savininkui.",
    "cmp.month.setting": "Mėnuo formatu YYYY-MM (pagal numatytąją nuostatą – paskutinis pasibaigęs mėnuo)",
    "cmp.month.invalid": "Įveskite mėnesį formatu YYYY-MM. Palyginimui reikia ir ankstesnių metų.",
    "cmp.month.future": "Pasirinkite šį arba ankstesnį mėnesį.",
    "cmp.month.no_sum": "Šių rodiklių negalima sudėti, nes skiriasi jų matavimo vienetai.",
    "cmp.month.no_group": "Šių rodiklių negalima grupuoti, nes skiriasi jų matavimo vienetai.",
    "cmp.month.warning": "Ši lentelė nėra pelno ir nuostolių ataskaita. Iš pardavimo sumos negalima atimti pirkimo faktūrų sumos.",
    "cmp.month.unfinished": "Duomenys iki {end} imtinai. Palyginimo laikotarpiai: nuo {before_start} iki {before} ir nuo {last_start} iki {last}.",
    "cmp.month.change": "Pokytis rodo, kuo mėnuo {month} skiriasi nuo to paties praėjusių metų mėnesio.",
    "cmp.month.points": "Bendrojo pelningumo pokytis nurodytas procentiniais punktais.",
    "cmp.month.sales": "Pardavimai be PVM",
    "cmp.month.customers": "Pirkėjai, kuriems išrašytos faktūros",
    "cmp.month.margin": "Bendrasis pelningumas %",
    "cmp.month.undefined": "Bendrojo pelningumo negalima apskaičiuoti, nes visais trimis laikotarpiais pardavimo suma be PVM buvo nulinė arba neigiama.",
    "cmp.month.purchases": "Pirkimo faktūros be PVM (prekės ir sąnaudos)",
    "cmp.month.now": "Dabar",
    "cmp.month.as_of": "Rodomi dabartiniai likučiai, o ne mėnesio pabaigos likučiai.",
    "cmp.month.ar": "Pirkėjų skolos",
    "cmp.month.ar_overdue": "Pradelstos pirkėjų skolos",
    "cmp.month.ap": "Skolos tiekėjams",
    "cmp.month.ap_overdue": "Pradelstos skolos tiekėjams",
    "cmp.month.money": "Pinigai banke ir kasoje",
    "cmp.month.accounts": "Likutis apskaičiuotas pagal apskaitos duomenis ir apima sąskaitas {accounts}. Dar neįvestos įplaukos ir mokėjimai neįtraukti.",
    "cmp.month.no_balance": "Books nepateikė šių sąskaitų likučių: {accounts}. Paprastai tai reiškia, kad jose nėra įrašų.",
    "cmp.month.stock": "Atsargų vertė",
    "cmp.month.base": "Bazinė valiuta",
    "cmp.month.no_cost": "Bendrasis pelnas ir bendrasis pelningumas nerodomi, nes nė vienoje faktūroje ar kred. įraše nebuvo nurodyta savikaina.",
    "cmp.month.blank_cost": "Dėl trūkstamų savikainos duomenų bendrojo pelno ir pelningumo langeliai tušti ({months}).",
    "cmp.month.partial_cost.one": "{month} (faktūrų be sąnaudų: {count} iš {total}, suma be PVM: {net})",
    "cmp.month.partial_cost.few": "{month} (faktūrų be sąnaudų: {count} iš {total}, suma be PVM: {net})",
    "cmp.month.partial_cost.many": "{month} (faktūrų be sąnaudų: {count} iš {total}, suma be PVM: {net})",
    "cmp.month.no_field": "Bendrasis pelnas ir bendrasis pelningumas nepasiekiami, nes Books nepavyko patikrinti faktūros bendrojo pelno (TotGP).",
    "cmp.month.draft_rate": "Nepatvirtintų pirkimo faktūrų suma be PVM nežinoma, nes trūksta valiutos kurso.",
    "cmp.month.zero": "{part}: reikšmė lygi nuliui, todėl eilutė praleista.",
    "cmp.month.skip": "{part}: ši dalis praleista. {why}",
    "cmp.month.timeout": "Pritrūko laiko šiai daliai užbaigti.",
    "cmp.month.access": "Šis naudotojas neturi prieigos teisės.",
    "cmp.month.unavailable": "Books nepateikė tinkamo rezultato.",
    "cmp.month.fields": "Books nepavyko patikrinti reikiamų laukų.",
    "cmp.month.report": "Šis naudotojas negali paleisti šios ataskaitos.",
    "cmp.month.sales_count": "{month} mėnesio pardavimai: {invoices} ir {credits}{customers}.",
    "cmp.month.purchase_count": "{month} mėnesio pirkimo faktūrų sumos nurodytos be PVM. Patvirtintos faktūros įtrauktos pagal operacijos datą. {drafts}",
    "cmp.month.next": "Pardavimus pagal pirkėją ar prekę rodo MCP/sales-by-month. Pirkimus pagal tiekėją rodo MCP/purchases-by-month. Mėnesio rezultatą rodo NL/profit-loss. Jei norite sužinoti, kas vėluoja mokėti, peržiūrėkite registrą ARVc pagal mokėjimo terminą.",
    "cmp.month.invoices.one": "{count} faktūra",
    "cmp.month.invoices.few": "{count} faktūros",
    "cmp.month.invoices.many": "{count} faktūrų",
    "cmp.month.credits.one": "{count} kred. įrašas",
    "cmp.month.credits.few": "{count} kred. įrašai",
    "cmp.month.credits.many": "{count} kred. įrašų",
    "cmp.month.clients.one": " (pirkėjų skaičius: {count})",
    "cmp.month.clients.few": " (pirkėjų skaičius: {count})",
    "cmp.month.clients.many": " (pirkėjų skaičius: {count})",
    "cmp.gp.title": "Bendrasis pelnas pagal mėnesius",
    "cmp.gp.question": "Palyginkite bendrąjį pelną ir bendrąjį pelningumą su praėjusių metų rodikliais pagal mėnesį, pirkėją, prekių grupę, prekę ar pardavėją.",
    "cmp.column.gp_cost": "Sąnaudos",
    "cmp.column.profit": "Bendrasis pelnas",
    "cmp.column.margin": "Pelningumas %",
    "cmp.column.last_profit": "Pernykštis bendrasis pelnas",
    "cmp.column.last_margin": "Pelningumas % pernai",
    "cmp.column.profit_change": "Bendrojo pelno pokytis",
    "cmp.month.negative": "Jei praėjusių metų reikšmė buvo neigiama, stulpelio Pokytis % langelis lieka tuščias.",
    "cmp.gp.no_sum": "Procentų sudėti negalima.",
    "cmp.gp.unverified": "Books nepateikė nei laukų sąrašo, nei lauko {field} reikšmių. Negaliu nustatyti, ar bendrasis pelnas lygus nuliui, ar laukas nepasiekiamas.",
    "cmp.gp.basis": "Sąnaudoms skaičiuoti naudojama faktūros dieną prekės kortelėje galiojusi savikaina. Apskaitoje registruota atsargų savikaina pagal FIFO nenaudojama. Kad Books ataskaitoje „BP, faktūros“ gautumėte tas pačias sumas, pasirinkite tik patvirtintus dokumentus. Įtraukite įprastas faktūras, faktūras už pardavimą grynaisiais ir kred. įrašus. Sąnaudoms skaičiuoti pasirinkite „Savikaina“.",
    "cmp.gp.cost": "Gabenimo mokestis ir eilutės be prekės įtraukiami į pardavimus, bet nedidina bendrojo pelno. Todėl pelningumas mažėja. Jei prekės savikaina nenurodyta, rodomas 100 % pelningumas.",
    "cmp.gp.summary.one": "Neįtraukta {count} nepatvirtinta šio laikotarpio faktūra. Suma be PVM: {net}.",
    "cmp.gp.summary.few": "Neįtrauktos {count} nepatvirtintos šio laikotarpio faktūros. Bendra suma be PVM: {net}.",
    "cmp.gp.summary.many": "Neįtraukta {count} nepatvirtintų šio laikotarpio faktūrų. Bendra suma be PVM: {net}.",
    "cmp.gp.shared": "Kiekvienas pardavimas, kuriame šis pardavėjas dalyvavo kartu su kitais pardavėjais, įtraukiamas visa suma.",
    "cmp.gp.no_cost.single": "Faktūrų be sąnaudų: 1 iš 1. Suma be PVM: {net}.",
    "cmp.gp.no_cost.one": "Faktūrų be sąnaudų: {count} iš {total}. Suma be PVM: {net}.",
    "cmp.gp.no_cost.few": "Faktūrų be sąnaudų: {count} iš {total}. Bendra suma be PVM: {net}.",
    "cmp.gp.no_cost.many": "Faktūrų be sąnaudų: {count} iš {total}. Bendra suma be PVM: {net}.",
    "cmp.gp.all_no_cost": "Pelningumo negalima įvertinti.",
    "cmp.gp.missing.one": "Šiuo laikotarpiu yra {count} eilutė be savikainos. Bendra eilučių be savikainos pardavimo suma be PVM yra {net}.",
    "cmp.gp.missing.few": "Šiuo laikotarpiu yra {count} eilutės be savikainos. Bendra pardavimo suma be PVM šiose eilutėse yra {net}.",
    "cmp.gp.missing.many": "Šiuo laikotarpiu yra {count} eilučių be savikainos. Bendra pardavimo suma be PVM šiose eilutėse yra {net}.",
    "cmp.gp.split": "Kai struktūrinė prekė išskaidyta į komponentus, rodomas 100 % pelningumas. Jos sąnaudos komponentų eilutėse rodomos kaip neigiamas bendrasis pelnas. Vertinkite šias eilutes kartu.",
    "cmp.gp.fifo": "FIFO sąnaudos pagal faktūrą (parinktis \"Queued Cost\"). Jei prekės išsiųstos vieną mėnesį, o faktūra išrašyta kitą, mėnesio sąnaudos skiriasi nuo sumos sąnaudų sąskaitoje. Laikotarpiui nuo {start} iki {end} vykdykite run_report(id=\"SL/gp-invoices\", spec) po vieną mėnesį. Pradėkite nuo nustatymų sStartDate={start}, sEndDate={first_end}, flags[11]=1, flags[1]=0, flags[5]=1. Paslaugoms ir faktūroms už dar neišsiųstas prekes ši ataskaita rodo 100 % pelningumą.",
    "balance.account": "Sąskaita",
    "balance.balance": "Likutis",
    "balance.names": "Pavadinimai",
    "balance.payment_modes": "Mokėjimo būdai",

    "books.ivvc.invtype.3": "Kreditinė sąskaita",

    "cmp.sales.title": "Pardavimai pagal mėnesius",
    "cmp.purchases.title": "Pirkimai pagal mėnesius",
    "cmp.stock.title": "Per laikotarpį neparduotos prekės sandėlyje",
    "cmp.orders.title": "Atviri pardavimo užsakymai ir prekių likučiai",
    "cmp.prices.title": "Kainoraščių kainos, mažesnės už savikainą",
    "cmp.customers.title": "Pirkėjai be sąskaitų faktūrų",
    "cmp.column.item": "Prekė",
    "cmp.column.name": "Pavadinimas",
    "cmp.column.unit": "Vienetas",
    "cmp.column.stock": "Sandėlyje",
    "cmp.column.value": "Vertė",
    "cmp.column.closed": "Uždaryta",
    "cmp.column.month": "Mėnuo",
    "cmp.column.sales": "Pardavimai",
    "cmp.column.purchases": "Pirkimai",
    "cmp.column.code": "Kodas",
    "cmp.column.total": "Iš viso",
    "cmp.column.last_month": "Tas pats mėnuo pernai",
    "cmp.column.last_period": "Tas pats laikotarpis pernai",
    "cmp.column.change": "Pokytis",
    "cmp.column.change_percent": "Pokytis %",
    "cmp.column.deliver": "Reikia išsiųsti",
    "cmp.column.unconfirmed": "Iš jų pagal nepatvirtintus pardavimo užsakymus",
    "cmp.column.short": "Dabar trūksta",
    "cmp.column.on_order": "Pirkimų užsakymuose",
    "cmp.column.planned": "Iš jų nepatvirtintuose pirkimų užsakymuose",
    "cmp.column.buy": "Reikia pirkti",
    "cmp.column.orders": "Užsakymai, kuriems trūksta prekių",
    "cmp.column.warehouse": "Patalpa",
    "cmp.column.free": "Laisva kitose patalpose",
    "cmp.column.price_list": "Kainoraštis",
    "cmp.column.customer": "Pirkėjas",
    "cmp.column.price": "Kaina",
    "cmp.column.cost": "Savikaina",
    "cmp.column.difference": "Skirtumas",
    "cmp.column.includes_vat": "Ar į kainą įtrauktas PVM?",
    "cmp.column.customer_name": "Pavadinimas",
    "cmp.column.created": "Sukurta",
    "cmp.column.unconfirmed_invoice": "Nepatvirtinta faktūra",
    "cmp.yes": "taip",
    "cmp.no": "ne",
    "cmp.no_item": "(be prekės)",
    "cmp.none": "(nėra)",
    "cmp.spec.per_warehouse": "Lauke per_warehouse nurodykite yes arba no.",
    "cmp.spec.warehouse": "Nurodykite vienos patalpos kodą.",
    "cmp.spec.date": "Lauke {name} įveskite datą formatu YYYY-MM-DD.",
    "cmp.spec.invalid": "Lauke {name} nurodyta netinkama data.",
    "cmp.spec.order": "Data lauke sStartDate negali būti vėlesnė už datą lauke sEndDate.",
    "cmp.spec.months": "Pasirinkite ne daugiau kaip 12 kalendorinių mėnesių.",
    "cmp.spec.by": "Lauke by pasirinkite vieną iš šių reikšmių: {choices}.",
    "cmp.spec.previous": "Lauke previous_year nurodykite yes arba no.",
    "cmp.spec.year": "Šiai pradžios datai nėra ankstesnių metų.",
    "cmp.purchases.spec.date": "Lauke {name} įveskite datą formatu YYYY-MM-DD.",
    "cmp.purchases.spec.invalid": "Lauke {name} nurodyta netinkama data.",
    "cmp.purchases.spec.order": "Data lauke sStartDate negali būti vėlesnė už datą lauke sEndDate.",
    "cmp.purchases.spec.months": "Pasirinkite ne daugiau kaip 12 kalendorinių mėnesių.",
    "cmp.purchases.spec.by": "Lauke by pasirinkite vieną iš šių reikšmių: {choices}.",
    "cmp.purchases.spec.previous": "Lauke previous_year nurodykite yes arba no.",
    "cmp.purchases.spec.year": "Šiai pradžios datai nėra ankstesnių metų.",
    "cmp.advice.omit": "Neįtraukite praėjusių metų (previous_year: no).",
    "cmp.advice.shorten_or_omit": "Pasirinkite trumpesnį laikotarpį arba neįtraukite praėjusių metų (previous_year: no).",
    "cmp.advice.shorten": "Pasirinkite trumpesnį laikotarpį.",
    "cmp.advice.month": "Palyginkite duomenis pagal mėnesius (by: month).",
    "cmp.advice.item": "Pasirinkite vieną prekę (f1).",
    "cmp.advice.price_list": "Pasirinkite vieną kainoraštį (f1).",
    "cmp.limit.lines.one": "Registre {reg}{at} yra daugiau nei {count} eilutė. Nekartokite šios užklausos.",
    "cmp.limit.lines.few": "Registre {reg}{at} yra daugiau nei {count} eilutės. Nekartokite šios užklausos.",
    "cmp.limit.lines.many": "Registre {reg}{at} yra daugiau nei {count} eilučių. Nekartokite šios užklausos.",
    "cmp.limit.records.one": "Registre {reg}{at} yra daugiau nei {count} įrašas. Nekartokite šios užklausos.",
    "cmp.limit.records.few": "Registre {reg}{at} yra daugiau nei {count} įrašai. Nekartokite šios užklausos.",
    "cmp.limit.records.many": "Registre {reg}{at} yra daugiau nei {count} įrašų. Nekartokite šios užklausos.",
    "cmp.timeout": "Baigėsi registrui {reg} nuskaityti skirtas laikas. Vienam atsakymui duomenų per daug.",
    "cmp.slow": "Šį kartą „Books“ atsakė per lėtai. Vėliau bandykite dar kartą.",
    "cmp.incomplete.one": "Nepavyko iki galo nuskaityti registro {reg}{at}. Nuskaitytas {count} įrašas.",
    "cmp.incomplete.few": "Nepavyko iki galo nuskaityti registro {reg}{at}. Nuskaityti {count} įrašai.",
    "cmp.incomplete.many": "Nepavyko iki galo nuskaityti registro {reg}{at}. Nuskaityta {count} įrašų.",
    "cmp.no_rows": "Nė viena eilutė neatitinka filtro sąlygų.",
    "cmp.groups.one": "Rodoma {count} grupė iš {total}. Jei norite matyti daugiau, susiaurinkite atranką.",
    "cmp.groups.few": "Rodomos {count} grupės iš {total}. Jei norite matyti daugiau, susiaurinkite atranką.",
    "cmp.groups.many": "Rodoma {count} grupių iš {total}. Jei norite matyti daugiau, susiaurinkite atranką.",
    "cmp.groups.total.one": "{count} grupės",
    "cmp.groups.total.few": "{count} grupių",
    "cmp.groups.total.many": "{count} grupių",
    "cmp.budget.one": "Rodoma {count} eilutė iš {total}. Vieno atsakymo DI programai riba – apie {limit}. Daugiau eilučių viename atsakyme netilptų. Sumos ir grupės apima visas atrinktas eilutes. Jei norite matyti likusias, susiaurinkite atranką naudodami where arba select.",
    "cmp.budget.few": "Rodomos {count} eilutės iš {total}. Vieno atsakymo DI programai riba – apie {limit}. Daugiau eilučių viename atsakyme netilptų. Sumos ir grupės apima visas atrinktas eilutes. Jei norite matyti likusias, susiaurinkite atranką naudodami where arba select.",
    "cmp.budget.many": "Rodoma {count} eilučių iš {total}. Vieno atsakymo DI programai riba – apie {limit}. Daugiau eilučių viename atsakyme netilptų. Sumos ir grupės apima visas atrinktas eilutes. Jei norite matyti likusias, susiaurinkite atranką naudodami where arba select.",
    "cmp.budget.limit.one": "{count} ženklą",
    "cmp.budget.limit.few": "{count} ženklus",
    "cmp.budget.limit.many": "{count} ženklų",
    "cmp.budget.total.one": "{count} atrinktos eilutės",
    "cmp.budget.total.few": "{count} atrinktų eilučių",
    "cmp.budget.total.many": "{count} atrinktų eilučių",
    "cmp.stock.unavailable": "Nepavyko gauti atsargų likučių ataskaitos. Rodomi tik kiekiai be atsargų vertės.",
    "cmp.stock.unknown.one": "Nepavyko nustatyti {count} prekės atsargų vertės. Ji neįtraukta į bendrą sumą.",
    "cmp.stock.unknown.few": "Nepavyko nustatyti {count} prekių atsargų vertės. Ji neįtraukta į bendrą sumą.",
    "cmp.stock.unknown.many": "Nepavyko nustatyti {count} prekių atsargų vertės. Ji neįtraukta į bendrą sumą.",
    "cmp.stock.empty": "Sandėlyje nėra prekių su teigiamu likučiu, kurių per šį laikotarpį neparduota.",
    "cmp.stock.current": "Rodomi dabartiniai atsargų likučiai ir jų vertė.",
    "cmp.stock.currency": "Bazinė valiuta – {currency}.",
    "cmp.stock.excluded.one": "Įtrauktos ir uždarytos prekės. Neįtrauktos prekės su neigiamu likučiu ({count}) ir {sold}.",
    "cmp.stock.excluded.few": "Įtrauktos ir uždarytos prekės. Neįtrauktos prekės su neigiamu likučiu ({count}) ir {sold}.",
    "cmp.stock.excluded.many": "Įtrauktos ir uždarytos prekės. Neįtrauktos prekės su neigiamu likučiu ({count}) ir {sold}.",
    "cmp.stock.sold.one": "{count} parduota prekė",
    "cmp.stock.sold.few": "{count} parduotos prekės",
    "cmp.stock.sold.many": "{count} parduotų prekių",
    "cmp.stock.sale": "Prekė laikoma parduota, jei jos kiekis šio laikotarpio patvirtintoje ir neanuliuotoje faktūroje yra teigiamas. Kreditinė sąskaita nelaikoma pardavimu ir nepanaikina ankstesnio pardavimo.",
    "cmp.sales.cutoff": "Laikotarpis dar nesibaigė. Praėjusių metų pardavimai įtraukti tik iki {cutoff} imtinai.",
    "cmp.purchases.cutoff": "Laikotarpis dar nesibaigė. Praėjusių metų pirkimai įtraukti tik iki {cutoff} imtinai.",
    "cmp.sales.empty": "Atrankos sąlygų neatitiko nė vienas pardavimas.",
    "cmp.purchases.empty": "Atrankos sąlygų neatitiko nė vienas pirkimas.",
    "cmp.sales.basis": "Pardavimo sumos nurodytos be PVM bazine valiuta{label}. Pagal faktūros datą įtrauktos patvirtintos ir neanuliuotos pardavimo sąskaitos bei grynųjų pinigų sąskaitos faktūros. Kreditinių sąskaitų sumos atimtos.",
    "cmp.sales.summary.one": "Neįtraukta {count} nepatvirtinta šio laikotarpio faktūra.",
    "cmp.sales.summary.few": "Neįtrauktos {count} nepatvirtintos šio laikotarpio faktūros.",
    "cmp.sales.summary.many": "Neįtraukta {count} nepatvirtintų šio laikotarpio faktūrų.",
    "cmp.sales.shared": "Kai pardavimą vykdo keli pardavėjai, jis rodomas atskiroje eilutėje su visų pardavėjų kodais.",
    "cmp.purchases.currency": "Sumos nurodytos bazine valiuta ({base}).",
    "cmp.purchases.unknown": "Bazinė valiuta nežinoma.",
    "cmp.purchases.basis": "Pirkimo sumos nurodytos be PVM. {currency} Pagal registravimo apskaitoje datą įtrauktos patvirtintos ir neanuliuotos pirkimo faktūros. Kreditinių sąskaitų sumos atimtos.",
    "cmp.purchases.summary.one": "Neįtraukta {count} nepatvirtinta šio laikotarpio pirkimo faktūra.",
    "cmp.purchases.summary.few": "Neįtrauktos {count} nepatvirtintos šio laikotarpio pirkimo faktūros.",
    "cmp.purchases.summary.many": "Neįtraukta {count} nepatvirtintų šio laikotarpio pirkimo faktūrų.",
    "cmp.purchases.excluded": "Neįtrauktos gautos prekės, už kurias dar neišrašyta faktūra, ir sąnaudos be pirkimo faktūros.",
    "cmp.purchases.rates": "Jei faktūroje nurodyta valiuta ir jos kursas, suma perskaičiuota. Jei kurso nėra, suma nepakeista.",
    "cmp.purchases.missing.one": "Dėl trūkstamo valiutos kurso neįtraukta {count} pirkimo faktūra.",
    "cmp.purchases.missing.few": "Dėl trūkstamo valiutos kurso neįtrauktos {count} pirkimo faktūros.",
    "cmp.purchases.missing.many": "Dėl trūkstamo valiutos kurso neįtraukta {count} pirkimo faktūrų.",
    "cmp.purchases.other.one": "Neįtraukta {count} kito tipo eilutė.",
    "cmp.purchases.other.few": "Neįtrauktos {count} kitų tipų eilutės.",
    "cmp.purchases.other.many": "Neįtraukta {count} kitų tipų eilučių.",
    "cmp.orders.more.one": "{numbers} ir dar {count}",
    "cmp.orders.more.few": "{numbers} ir dar {count}",
    "cmp.orders.more.many": "{numbers} ir dar {count}",
    "cmp.orders.checked.one": "Patikrinta {count} prekė. {orders}.",
    "cmp.orders.checked.few": "Patikrintos {count} prekės. {orders}.",
    "cmp.orders.checked.many": "Patikrinta {count} prekių. {orders}.",
    "cmp.orders.open.one": "Atrinktas {count} atviras pardavimo užsakymas",
    "cmp.orders.open.few": "Atrinkti {count} atviri pardavimo užsakymai",
    "cmp.orders.open.many": "Atrinkta {count} atvirų pardavimo užsakymų",
    "cmp.orders.covered": "Atsargų pakanka visiems atviriems pardavimo užsakymams.",
    "cmp.orders.covered_item": "Prekės {code} pakanka visiems atviriems pardavimo užsakymams.",
    "cmp.orders.covered_warehouse": "Patalpoje {warehouse} nė vienam atviram pardavimo užsakymui prekių netrūksta.",
    "cmp.orders.covered_both": "Patalpoje {warehouse} nė vienam atviram pardavimo užsakymui prekės {code} netrūksta.",
    "cmp.orders.enough.one": "Neįtraukta {count} prekė, kurios atsargų pakanka. {excluded}.",
    "cmp.orders.enough.few": "Neįtrauktos {count} prekės, kurių atsargų pakanka. {excluded}.",
    "cmp.orders.enough.many": "Neįtraukta {count} prekių, kurių atsargų pakanka. {excluded}.",
    "cmp.orders.enough_split.one": "Atsargų pakanka, todėl neįtraukta {count} eilutė (prekė ir patalpa). {excluded}.",
    "cmp.orders.enough_split.few": "Atsargų pakanka, todėl neįtrauktos {count} eilutės (prekė ir patalpa). {excluded}.",
    "cmp.orders.enough_split.many": "Atsargų pakanka, todėl neįtraukta {count} eilučių (prekė ir patalpa). {excluded}.",
    "cmp.orders.excluded.one": "Taip pat neįtraukta {count} sandėlyje neapskaitoma prekė",
    "cmp.orders.excluded.few": "Taip pat neįtrauktos {count} sandėlyje neapskaitomos prekės",
    "cmp.orders.excluded.many": "Taip pat neįtraukta {count} sandėlyje neapskaitomų prekių",
    "cmp.orders.priority": "Įtraukti ir nepatvirtinti pardavimo užsakymai. Atsargos pirmiausia skiriamos seniausiam užsakymui. Iš kiekio, kurį reikia pirkti, atimtas dar negautas kiekis pagal atvirus pirkimų užsakymus.",
    "cmp.orders.main.one": "Jei patalpa nenurodyta nei užsakyme, nei eilutėje, priskirta pagrindinė patalpa {main}. Tokių eilučių pardavimo užsakymuose: {count}, {purchases}.",
    "cmp.orders.main.few": "Jei patalpa nenurodyta nei užsakyme, nei eilutėje, priskirta pagrindinė patalpa {main}. Tokių eilučių pardavimo užsakymuose: {count}, {purchases}.",
    "cmp.orders.main.many": "Jei patalpa nenurodyta nei užsakyme, nei eilutėje, priskirta pagrindinė patalpa {main}. Tokių eilučių pardavimo užsakymuose: {count}, {purchases}.",
    "cmp.orders.no_main.one": "Pagrindinė patalpa nenurodyta. Eilučių be patalpos pardavimo užsakymuose: {count}, {purchases}. Šių eilučių atsargų likutis laikomas lygiu nuliui.",
    "cmp.orders.no_main.few": "Pagrindinė patalpa nenurodyta. Eilučių be patalpos pardavimo užsakymuose: {count}, {purchases}. Šių eilučių atsargų likutis laikomas lygiu nuliui.",
    "cmp.orders.no_main.many": "Pagrindinė patalpa nenurodyta. Eilučių be patalpos pardavimo užsakymuose: {count}, {purchases}. Šių eilučių atsargų likutis laikomas lygiu nuliui.",
    "cmp.orders.purchase_lines.one": "pirkimų užsakymuose: {count}",
    "cmp.orders.purchase_lines.few": "pirkimų užsakymuose: {count}",
    "cmp.orders.purchase_lines.many": "pirkimų užsakymuose: {count}",
    "cmp.orders.move": "Trūkumui padengti gali pakakti perkelti prekes iš kitos patalpos.",
    "cmp.orders.no_sum": "Nesumuokite laisvų atsargų likučių. Tos pačios prekės gali būti rodomos keliose eilutėse.",
    "cmp.orders.varieties": "Kai kuriose užsakymų eilutėse nurodytas prekės variantas. Likutis apima visus tos prekės variantus.",
    "cmp.prices.basis": "Kainos, įskaitant atskiriems pirkėjams taikomas kainas, palygintos su prekės kortelėje nurodyta savikaina.",
    "cmp.prices.excluded": "Neįtrauktos kainų eilutės: {reasons}.",
    "cmp.prices.separator": "; ",
    "cmp.prices.higher.one": "{count} (kaina lygi savikainai arba ją viršija)",
    "cmp.prices.higher.few": "{count} (kaina lygi savikainai arba ją viršija)",
    "cmp.prices.higher.many": "{count} (kaina lygi savikainai arba ją viršija)",
    "cmp.prices.zero.one": "{count} (kaina nenurodyta, lygi nuliui arba neigiama)",
    "cmp.prices.zero.few": "{count} (kaina nenurodyta, lygi nuliui arba neigiama)",
    "cmp.prices.zero.many": "{count} (kaina nenurodyta, lygi nuliui arba neigiama)",
    "cmp.prices.cost.one": "{count} (nenurodyta prekės savikaina)",
    "cmp.prices.cost.few": "{count} (nenurodyta prekės savikaina)",
    "cmp.prices.cost.many": "{count} (nenurodyta prekės savikaina)",
    "cmp.prices.inactive.one": "{count} (kainoraštis nebegalioja arba dar neįsigaliojo)",
    "cmp.prices.inactive.few": "{count} (kainoraštis nebegalioja arba dar neįsigaliojo)",
    "cmp.prices.inactive.many": "{count} (kainoraštis nebegalioja arba dar neįsigaliojo)",
    "cmp.prices.unknown.one": "{count} (kainoraštis nerastas)",
    "cmp.prices.unknown.few": "{count} (kainoraštis nerastas)",
    "cmp.prices.unknown.many": "{count} (kainoraštis nerastas)",
    "cmp.prices.vat.one": "{count} kaina su PVM nėra mažesnė už savikainą, bet be PVM gali būti mažesnė ({names}).",
    "cmp.prices.vat.few": "{count} kainos su PVM nėra mažesnės už savikainą, bet be PVM gali būti mažesnės ({names}).",
    "cmp.prices.vat.many": "Kaina su PVM nėra mažesnė už savikainą, bet be PVM gali būti mažesnė. Tokių kainų skaičius: {count} ({names}).",
    "cmp.prices.foreign.one": "Neįtraukta {count} eilutė kita valiuta ({names}).",
    "cmp.prices.foreign.few": "Neįtrauktos {count} eilutės kita valiuta ({names}).",
    "cmp.prices.foreign.many": "Neįtraukta {count} eilučių kita valiuta ({names}).",
    "cmp.prices.no_base.one": "Nepavyko nuskaityti bazinės valiutos. Neįtraukta {count} eilutė iš kainoraščių, kuriuose nurodyta valiuta ({names}).",
    "cmp.prices.no_base.few": "Nepavyko nuskaityti bazinės valiutos. Neįtrauktos {count} eilutės iš kainoraščių, kuriuose nurodyta valiuta ({names}).",
    "cmp.prices.no_base.many": "Nepavyko nuskaityti bazinės valiutos. Neįtraukta {count} eilučių iš kainoraščių, kuriuose nurodyta valiuta ({names}).",
    "cmp.prices.empty": "Nė viena iš palygintų kainų nėra mažesnė už savikainą.",
    "cmp.customers.checked.one": "Patikrintas {count} aktyvus pirkėjas.",
    "cmp.customers.checked.few": "Patikrinti {count} aktyvūs pirkėjai.",
    "cmp.customers.checked.many": "Patikrinta {count} aktyvių pirkėjų.",
    "cmp.customers.confirmed.one": "Neįtrauktas {count} pirkėjas, kuriam šiuo laikotarpiu išrašyta patvirtinta ir neanuliuota faktūra.",
    "cmp.customers.confirmed.few": "Neįtraukti {count} pirkėjai, kuriems šiuo laikotarpiu išrašyta patvirtinta ir neanuliuota faktūra.",
    "cmp.customers.confirmed.many": "Neįtraukta {count} pirkėjų, kuriems šiuo laikotarpiu išrašyta patvirtinta ir neanuliuota faktūra.",
    "cmp.customers.removed.one": "Neįtrauktas {count} pirkėjas, kuriam šiuo laikotarpiu užregistruota veiklų.",
    "cmp.customers.removed.few": "Neįtraukti {count} pirkėjai, kuriems šiuo laikotarpiu užregistruota veiklų.",
    "cmp.customers.removed.many": "Neįtraukta {count} pirkėjų, kuriems šiuo laikotarpiu užregistruota veiklų.",
    "cmp.customers.blank.one": "Pirkėjo kodas nenurodytas {count} veikloje.",
    "cmp.customers.blank.few": "Pirkėjo kodas nenurodytas {count} veiklose.",
    "cmp.customers.blank.many": "Veiklų be pirkėjo kodo skaičius: {count}.",
    "cmp.customers.empty": "Nė vienas aktyvus pirkėjas neatitinka sąlygų.",
    "cmp.customers.listed.one": "Sąraše yra {count} pirkėjas. {unconfirmed}. {none}.",
    "cmp.customers.listed.few": "Sąraše yra {count} pirkėjai. {unconfirmed}. {none}.",
    "cmp.customers.listed.many": "Sąraše yra {count} pirkėjų. {unconfirmed}. {none}.",
    "cmp.customers.unconfirmed.one": "Šiuo laikotarpiu nepatvirtintą faktūrą turi {count} pirkėjas",
    "cmp.customers.unconfirmed.few": "Šiuo laikotarpiu nepatvirtintą faktūrą turi {count} pirkėjai",
    "cmp.customers.unconfirmed.many": "Šiuo laikotarpiu nepatvirtintą faktūrą turi {count} pirkėjų",
    "cmp.customers.none.one": "Šiuo laikotarpiu nė vienos faktūros neturi {count} pirkėjas",
    "cmp.customers.none.few": "Šiuo laikotarpiu nė vienos faktūros neturi {count} pirkėjai",
    "cmp.customers.none.many": "Šiuo laikotarpiu nė vienos faktūros neturi {count} pirkėjų",
    "cmp.excel.by": "Grupuoti pagal",
    "cmp.excel.previous_year": "Palyginti su praėjusiais metais (numatyta taip)",
    "cmp.excel.f1": "Vienas kodas pagal pasirinktą grupavimo kriterijų",
    "cmp.excel.item_code": "Prekės kodas",
    "cmp.excel.price_list": "Kainoraščio kodas",
    "cmp.excel.per_warehouse": "Pagal patalpas (numatyta ne)",
    "cmp.excel.warehouse": "Vienos patalpos kodas (įjungia per_warehouse)",
    "cmp.excel.activities": "Neįtraukti ir pirkėjų, kuriems užregistruota veiklų",
    "cmp.excel.supplier": "Tiekėjas",
    "cmp.excel.item_group": "Prekės grupė",
    "cmp.excel.account": "Sąnaudų sąskaita",
    "cmp.excel.salesperson": "Pardavėjas",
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
    "message.credit_stock": (
        "Sąskaita faktūra {invoice} nurašė prekes iš sandėlio: {codes}. Jos grįžta į sandėlį tik tada, kai kreditinėje sąskaitoje yra žyma „Atnaujinti atsargas“. Jei prekės buvo grąžintos, uždėkite šią žymą programoje „Excellent Books“ prieš patvirtindami kreditinę sąskaitą."),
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
    "message.receipt_later": (
        "Excellent Books nepatvirtins šio prekių gavimo. Yra vėlesnis sandėlio įrašas: {document}, {day} ({where}). Nurodykite {day} arba vėlesnę datą."),
    "message.receipt_later_many": (
        "Excellent Books nepatvirtins šio prekių gavimo. Yra vėlesnių sandėlio įrašų, pavyzdžiui, {document}, {day} ({where}). Nurodykite vėlesnę datą."),
    "message.receipt_later_future": (
        "Excellent Books nepatvirtins šio prekių gavimo. Sandėlio įrašo data yra ateityje: {document}, {day}. Iki tos dienos dėl jo negalima patvirtinti: {where}. Pirmiausia pataisykite tą dokumentą."),
    "message.receipt_later_unchecked": (
        "Datų eilės tvarkos nepavyko iki galo patikrinti, nes vėlesnių sandėlio įrašų yra daugiau nei 1000."),
    "message.receipt_before_order": (
        "Excellent Books nepriims šio prekių gavimo. Jo data {day} yra ankstesnė už pirkimų užsakymo {number} datą {order_day}."),
    "message.receipt_closed": (
        "Excellent Books nepatvirtins šio prekių gavimo. Uždarytos prekės: {codes}. Pirmiausia prekės kortelėje nuimkite žymą „Uždarytas“ arba pašalinkite eilutę."),
    "message.receipt_structured": (
        "Excellent Books nepatvirtins šio prekių gavimo. Struktūrinių prekių negalima užpajamuoti: {codes}. Užpajamuokite jų dalis."),
    "message.receipt_not_stocked": (
        "Tai ne sandėlio prekės: {codes}. Dėl jų Excellent Books gali nepatvirtinti šio prekių gavimo. Jei patvirtins, jų likutis nepasikeis."),
    "message.receipt_supplier": (
        "Excellent Books nepatvirtins šio prekių gavimo. Tiekėjas {supplier} yra uždarytas arba sustabdytas."),
    "message.receipt_serial": (
        "Excellent Books gali nepatvirtinti šio prekių gavimo. Serijos arba partijos numerio reikia šioms prekėms: {codes}. Įveskite šį prekių gavimą programoje Excellent Books."),
    "message.receipt_over": (
        "Šiuo prekių gavimu priimama daugiau, nei liko gauti pagal pirkimų užsakymą {number}: {items}."),
    "message.receipt_over_item": (
        "{code} (liko {left}, čia {now})"),
    "message.receipt_same": (
        "Šio tiekėjo prekių gavime {number} ({day}) yra tos pačios prekės ir kiekiai. Ar tai ta pati siunta?"),
    "message.receipt_price_card": (
        "Patikrinkite kainą. Ji labai skiriasi nuo savikainos prekės kortelėje: {items}."),
    "message.receipt_price_card_item": (
        "{code} (čia {price}, kortelėje {cost})"),
    "message.receipt_price_order": (
        "Kaina skiriasi nuo kainos pirkimų užsakyme {number}: {items}."),
    "message.receipt_price_order_item": (
        "{code} (čia {price}, užsakyme {cost})"),
    "message.receipt_price_zero": (
        "Kaina yra 0: {codes}. Prekės į sandėlį patenka be vertės, o savikaina prekės kortelėje gali tapti 0."),
    "message.receipt_price_none": (
        "Kaina nenurodyta, o prekės kortelėje nėra savikainos: {codes}. Excellent Books gali užpajamuoti prekes su kaina 0."),
    "message.receipt_future": (
        "Prekių gavimo data {day} yra ateityje."),
    "message.receipt_future_order": (
        "Prekių gavimo data {day} yra ateityje. Po to Excellent Books iki tos dienos gali nepatvirtinti šių prekių sandėlio dokumentų su ankstesne data."),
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
