"""Person-facing text (nb). Run py -m tools.language_catalogue for the source pairs.

Fill TEXTS with "catalogue.key": "translated text" entries. Keep the English placeholders,
HTML tags and links. Preserve significant spaces, line breaks and GDPR list structure.
"""

TEXTS: dict[str, str] = {
    "message.year_after": "{day} ligger utenfor regnskapsårene i Books. Det siste slutter {end}. Books avviser forespørselen til du har lagt til regnskapsåret.",
    "message.year_before": "{day} ligger utenfor regnskapsårene i Books. Det første starter {start}. Books avviser forespørselen til du har lagt til regnskapsåret.",
    "message.year_gap": "{day} ligger utenfor regnskapsårene i Books. Books avviser forespørselen til du har lagt til regnskapsåret.",
    "message.year_after_draft": "{day} ligger utenfor regnskapsårene i Books. Det siste slutter {end}. Books lagrer dokumentet, men du kan ikke godkjenne det før du har lagt til regnskapsåret.",
    "message.year_before_draft": "{day} ligger utenfor regnskapsårene i Books. Det første starter {start}. Books lagrer dokumentet, men du kan ikke godkjenne det før du har lagt til regnskapsåret.",
    "message.year_gap_draft": "{day} ligger utenfor regnskapsårene i Books. Books lagrer dokumentet, men du kan ikke godkjenne det før du har lagt til regnskapsåret.",
    "message.invoice_send": "Hvis bedriften sender e-fakturaer automatisk, sender Books også denne fakturaen til kunden når du godkjenner den. Du kan ikke trekke sendingen tilbake.",
    "message.date_locked": "Books er låst til og med {day}. Books kan avvise datoen på dokumentet.",
    "message.last_year": "Det siste regnskapsåret i Books slutter {day}.",
    "message.series_end": "Nummerseriene for {name} utløper {day}: {ranges}.",
    "message.receipt_delivery": "Når du godkjenner denne innleveransen, kan mengdene på én ikke godkjent utleveranse endre seg. Det gjelder også andre artikler.",
    "message.receipt_deliveries": "Når du godkjenner denne innleveransen, kan mengdene på {count} ikke godkjente utleveranser endre seg. Det gjelder også andre artikler.",
    "message.receipt_many": "Når du godkjenner denne innleveransen, kan mengdene på over 1 000 ikke godkjente utleveranser endre seg. Det gjelder også andre artikler.",
    "message.bill_exists": "Leverandørfaktura {invoice} bruker allerede nummer {number} for denne leverandøren. Hvis bedriftens innstilling forbyr samme nummer, avviser Books den nye fakturaen.",
    "message.bill_contact": "Leverandørfaktura {invoice} med nummer {number} ligger allerede på kontakt {contact}, som tilhører samme bedrift.",
    "message.also_receipt": "Faktura {invoice} ligger allerede på innbetaling {document} med beløpet {amount}. Innbetalingen er ikke godkjent.",
    "message.also_draft": "Leverandørfaktura {invoice} ligger allerede på utkast til utbetaling {document} med beløpet {amount}.",
    "message.also_more": "Flere slike linjer: {n}.",
    "message.also_ordered": "Leverandørfaktura {invoice} ligger allerede på bestilt utbetaling {document} med beløpet {amount}. Utbetalingen venter på godkjenning.",
    "message.debt_closed": "Kunde {customer} er stengt i Books. Books avviser dette dokumentet.",
    "message.payer_for": "{payer} betaler for {customer}.",
    "message.payer_direct": "{payer} betaler for {customer}, men denne fakturaen blir stående på {customer}. Books flytter den ikke til betaleren.",
    "message.payer_invoice": "Fakturaen går til {payer}, som betaler for {customer}.",
    "message.hold_order": "Kontakt {contact} er satt på vent i Books. Books lagrer ordren, men lager ingen faktura fra den før avmerkingen «På vent» er fjernet.",
    "message.hold_quotation": "Kontakt {contact} er satt på vent i Books. Books lagrer tilbudet. Hvis det opprettes en salgsordre fra tilbudet, lager Books ingen faktura fra salgsordren før avmerkingen «På vent» er fjernet.",
    "message.hold_invoice": "Kontakt {contact} er satt på vent i Books. Books lagrer fakturaen, men den kan ikke godkjennes før avmerkingen «På vent» er fjernet.",
    "message.hold_confirm": "Kontakt {contact} er satt på vent i Books. Fakturaen kan ikke godkjennes i Books før avmerkingen «På vent» er fjernet.",
    "message.hold_from_order": "Kontakt {contact} er satt på vent i Books. Books lager ingen faktura fra en ordre før avmerkingen «På vent» er fjernet, og oppgir ingen årsak.",
    "message.hold_payer": "{contact} betaler for denne kunden og er satt på vent i Books. Sjekk dette før du godkjenner fakturaen.",
    "message.debt_overdue_one": "Kunde {customer}: 1 forfalt faktura, {amount}, forfallsdato {day}.",
    "message.debt_overdue": "Kunde {customer}: {count} forfalte fakturaer, {amount}, eldste forfallsdato {day}.",
    "message.debt_overdue_one_receipts": "Kunde {customer}: 1 forfalt faktura, {amount}, forfallsdato {day}. Av beløpet ligger {receipts} på innbetalinger som ingen har godkjent.",
    "message.debt_overdue_receipts": "Kunde {customer}: {count} forfalte fakturaer, {amount}, eldste forfallsdato {day}. Av beløpet ligger {receipts} på innbetalinger som ingen har godkjent.",
    "message.debt_credits": "Ubrukte kreditnotaer for kunde {customer}: {amount}.",
    "message.debt_limit": "Kunde {customer}: kredittgrense {limit}, saldo {balance}.",
    "message.debt_limit_with": "Kunde {customer}: kredittgrense {limit}, saldo {balance}, med dette dokumentet {after}.",
    "message.debt_limit_order": "Kunde {customer}: kredittgrense {limit}, saldo {balance}, med hele ordren {after}.",
    "message.debt_limit_overdue": "Kunde {customer}: kredittgrense {limit}, forfalt saldo {balance}.",
    "message.debt_orders_in": "Saldoen omfatter også ordrer som ikke er fakturert ennå: {amount}.",
    "message.debt_orders_out": "Åpne ordrer er ikke med i saldoen.",
    "message.debt_orders_part": "Delvis fakturerte ordrer som ikke er med i saldoen: {n}.",
    "message.debt_limit_card": "Denne grensen er hentet fra kontaktkortet. Datobestemte grenser er ikke kontrollert.",
    "message.debt_limit_refuse": "På grunn av firmaets innstilling avviser Books et dokument som overskrider kredittgrensen.",
    "message.debt_limit_warn": "På grunn av firmaets innstilling varsler Books om et dokument som overskrider kredittgrensen.",
    "message.debt_limit_any": "Etter firmaets regel stoppes kreditten så snart én faktura er forfalt.",
    "message.debt_note": "Varsel ved salg på kortet til {customer}: «{note}»",
    "series.IV": "salgsfakturaer",
    "series.IVCash": "POS-fakturaer",
    "series.IP": "innbetalinger",
    "series.VI": "leverandørfakturaer",
    "series.OP": "utbetalinger",
    "series.TR": "bilag",
    "series.OR": "salgsordrer",
    "series.QT": "tilbud",
    "series.PO": "innkjøpsordrer",
    "series.PU": "innleveranser",
    "series.SH": "utleveranser",
    "series.SD": "varelageruttak",
    "series.StockMov": "lagerbevegelser",
    "series.Ret": "returordrer",
    "series.RetPU": "returer til leverandører",
    "series.StockTake": "varelagertellinger",
    "series.Exp": "utleggsrapporter",
    "series.CO": "avtaler",
    "series.CLIn": "kontant-inn",
    "series.CLOut": "kontant-ut",
    "series.Prod": "produksjoner",
    "series.SVO": "serviceordrer",
    "series.WO": "arbeidsordrer",
    "series.PR": "prosjekter",
    "cmp.order.title": "Status for salgsordrer",
    "cmp.order.question": "Hvor har ordren stoppet opp? Hvilke ordrer er forsinket? Hvor langt har de åpne ordrene kommet?",
    "cmp.order.spec.order": "Ett salgsordrenummer uten andre valg",
    "cmp.order.spec.customer": "Kundekode for oversikten",
    "cmp.order.spec.late": "Vis bare forsinkede ordrer i oversikten",
    "cmp.order.combine": "Angi bare ordrenummeret. Bruk customer og late bare i oversikten.",
    "cmp.order.number": "Angi nummeret på én salgsordre.",
    "cmp.order.code": "Angi én kundekode.",
    "cmp.order.boolean": "Sett late til yes eller no.",
    "cmp.order.no_sum": "Her kan du ikke summere antall for ulike artikler.",
    "cmp.order.missing": "Fant ikke ordre {n}.",
    "cmp.order.narrow": "Be om ordrer for én kunde.",
    "cmp.order.unread": "Kunne ikke lese {reg}.",
    "cmp.order.item": "Artikkel",
    "cmp.order.name": "Navn",
    "cmp.order.ordered": "Bestilt",
    "cmp.order.on": "På utleveranser",
    "cmp.order.delivered": "Levert",
    "cmp.order.invoiced": "Fakturert",
    "cmp.order.left": "Gjenstår å levere",
    "cmp.order.order": "Salgsordre",
    "cmp.order.customer": "Kunde",
    "cmp.order.date": "Ordredato",
    "cmp.order.plan": "Planlagt leveringsdato",
    "cmp.order.stage": "Status",
    "cmp.order.days": "Forsinkelse (dager)",
    "cmp.order.closed": "Lukket",
    "cmp.order.empty": "Ingen linjer med positivt antall",
    "cmp.order.none": "Ingen utleveranse",
    "cmp.order.pending": "Utleveranse ikke godkjent",
    "cmp.order.partial": "Delvis levert",
    "cmp.order.full": "Ingenting igjen å levere",
    "cmp.order.unbilled.one": "Ingenting igjen å levere, ikke ferdig fakturert: {count}",
    "cmp.order.unbilled.few": "Ingenting igjen å levere, ikke ferdig fakturert: {count}",
    "cmp.order.unbilled.many": "Ingenting igjen å levere, ikke ferdig fakturert: {count}",
    "cmp.order.done": "Ferdig",
    "cmp.order.unknown": "Ukjent leveringsstatus",
    "cmp.order.zero": "Ingenting fakturert",
    "cmp.order.zero_quantity": "Fakturert antall 0",
    "cmp.order.credit_possible": "En kreditnota kan ha redusert det fakturerte antallet.",
    "cmp.order.open_one": "Åpne én ordre for å se hvorfor.",
    "cmp.order.some": "Delvis fakturert",
    "cmp.order.all": "Fullt fakturert",
    "cmp.order.start.closed": "Ordre {n} er lukket. Books oppretter ingen utleveranse fra en lukket ordre.",
    "cmp.order.start.empty": "Ordre {n} har ingen linjer med antall over 0.",
    "cmp.order.start.none": "Det er ikke opprettet noen utleveranse for ordre {n}. Gjenstår å levere: {left} ({rows}).",
    "cmp.order.waiting": "Ordre {n}. Gjenstår å levere: {left} ({rows}).",
    "cmp.order.start.partial": "Levert {done} av {q}. Gjenstår å levere: {left} ({rows}).",
    "cmp.order.back": "Levert {done} av {q}. I retur: {qty} (returordre {numbers}). Gjenstår å levere: {left} ({rows}).",
    "cmp.order.returns": "Returordrer {numbers}: totalt {qty} i retur. Levert {done} av {q}. Gjenstår å levere: {left} ({rows}).",
    "cmp.order.start.zero": "Det er ingenting igjen å levere. Det er ikke opprettet noen faktura.",
    "cmp.order.start.some": "Det er ingenting igjen å levere. Fakturert {inv} av {q}.",
    "cmp.order.start.all": "Det er ingenting igjen å levere eller fakturere på ordre {n}.",
    "cmp.order.start.confirm": "Det er ingenting igjen å levere eller fakturere. {invoices}",
    "cmp.order.hold": "Mengde på ikke godkjente utleveranser ifølge ordren: {held}.",
    "cmp.order.step.none": "Neste steg er å opprette utleveransen.",
    "cmp.order.step.pending": "Neste steg er å godkjenne utleveransen.",
    "cmp.order.step.partial": "Neste steg er å opprette en utleveranse for resten.",
    "cmp.order.step.zero": "Neste steg er å opprette fakturaen.",
    "cmp.order.step.some": "Neste steg er å fakturere resten.",
    "cmp.order.step.confirm": "Neste steg er å godkjenne fakturaen.",
    "cmp.order.check_returns": "Returer kontrolleres ikke i denne listen. Åpne én ordre for å se returene.",
    "cmp.order.ahead.one": "Fakturert, men ikke levert: {qty}.",
    "cmp.order.ahead.few": "Fakturert, men ikke levert: {qty}.",
    "cmp.order.ahead.many": "Fakturert, men ikke levert: {qty}.",
    "cmp.order.link": "Utleveranse {n} er knyttet til ordren, men har ingen mengde for linjene som venter på levering.",
    "cmp.order.links": "Utleveransene {n} er knyttet til ordren, men har ingen mengde for linjene som venter på levering.",
    "cmp.order.advance": "Forskuddsfaktura {n} er knyttet til ordren. Den er ikke med i fakturert antall.",
    "cmp.order.collective": "Faktura {n} er en samlefaktura som også omfatter ordre {others}.",
    "cmp.order.collective_many": "Samlefaktura {n} omfatter også ordrene {others}.",
    "cmp.order.credited": "Faktura {n} (kreditnota {credit}). Det fakturerte antallet på ordren gjenspeiler ikke kreditnotaen.",
    "cmp.order.credit_link": "Faktura {n} (kreditnota {credit}).",
    "cmp.order.absent": "Ordren viser et fakturert antall på {qty}. Fant ingen faktura med dette ordrenummeret.",
    "cmp.order.planned_text": "Planlagt levering: {text}.",
    "cmp.order.no_late": "Her lagrer Books planlagte leveringsdatoer som tekst. Derfor kan ikke forsinkede ordrer listes opp.",
    "cmp.order.drift": "Mengdene på ordren stemmer ikke med mengdene på dokumentene. Statusen ovenfor bygger på tallene på ordren. Ordrelinjer som må kontrolleres: {rows}. Kontroller også funksjonen «Rekalkuler ordre».",
    "cmp.order.delivery": "Utleveranse",
    "cmp.order.invoice": "Faktura",
    "cmp.order.cash": "Kontantfaktura",
    "cmp.order.prepay": "Forskuddsfaktura",
    "cmp.order.credit": "Kreditnota",
    "cmp.order.interest": "Rentefaktura",
    "cmp.order.other": "Dokument",
    "cmp.order.return": "Returordre",
    "cmp.order.ok": "godkjent",
    "cmp.order.draft": "ikke godkjent",
    "cmp.order.document": "{kind} {number}, {state}",
    "cmp.order.rows.one": "{count} linje",
    "cmp.order.rows.few": "{count} linjer",
    "cmp.order.rows.many": "{count} linjer",
    "cmp.order.hold.one": "Utleveranse {numbers} er opprettet, men ikke godkjent. Den binder {held}.",
    "cmp.order.hold.few": "Utleveransene {numbers} er opprettet, men ikke godkjent. De binder til sammen {held}.",
    "cmp.order.hold.many": "Utleveransene {numbers} er opprettet, men ikke godkjent. De binder til sammen {held}.",
    "cmp.order.draft.one": "Faktura {numbers} er ikke godkjent.",
    "cmp.order.draft.few": "Fakturaene {numbers} er ikke godkjent.",
    "cmp.order.draft.many": "Fakturaene {numbers} er ikke godkjent.",
    "cmp.order.over.one": "På {count} linje er det levert eller fakturert mer enn bestilt.",
    "cmp.order.over.few": "På {count} linjer er det levert eller fakturert mer enn bestilt.",
    "cmp.order.over.many": "På {count} linjer er det levert eller fakturert mer enn bestilt.",
    "cmp.order.late.one": "Planlagt leveringsdato var {day}, for {count} dag siden.",
    "cmp.order.late.few": "Planlagt leveringsdato var {day}, for {count} dager siden.",
    "cmp.order.late.many": "Planlagt leveringsdato var {day}, for {count} dager siden.",
    "cmp.order.excluded.one": "{count} annet dokument har samme ordrenummer, men er ugyldig eller stemmer ikke med ordren. Det er ikke tatt med.",
    "cmp.order.excluded.few": "{count} andre dokumenter har samme ordrenummer, men er ugyldige eller stemmer ikke med ordren. De er ikke tatt med.",
    "cmp.order.excluded.many": "{count} andre dokumenter har samme ordrenummer, men er ugyldige eller stemmer ikke med ordren. De er ikke tatt med.",
    "cmp.order.more.one": "og {count} til",
    "cmp.order.more.few": "og {count} til",
    "cmp.order.more.many": "og {count} til",
    "cmp.order.open.one": "Books har merket {count} ordre som åpen.",
    "cmp.order.open.few": "Books har merket {count} ordrer som åpne.",
    "cmp.order.open.many": "Books har merket {count} ordrer som åpne.",
    "cmp.order.past.one": "Planlagt leveringsdato er passert for {count} ordre",
    "cmp.order.past.few": "Planlagt leveringsdato er passert for {count} ordrer",
    "cmp.order.past.many": "Planlagt leveringsdato er passert for {count} ordrer",
    "cmp.order.undated.one": "{count} ordre mangler planlagt leveringsdato",
    "cmp.order.undated.few": "{count} ordrer mangler planlagt leveringsdato",
    "cmp.order.undated.many": "{count} ordrer mangler planlagt leveringsdato",
    "cmp.order.old.one": "{count} ordre uten planlagt leveringsdato er eldre enn 30 dager.",
    "cmp.order.old.few": "{count} ordrer uten planlagt leveringsdato er eldre enn 30 dager.",
    "cmp.order.old.many": "{count} ordrer uten planlagt leveringsdato er eldre enn 30 dager.",
    "cmp.order.text.one": "På {count} ordre er planlagt levering angitt som tekst.",
    "cmp.order.text.few": "På {count} ordrer er planlagt levering angitt som tekst.",
    "cmp.order.text.many": "På {count} ordrer er planlagt levering angitt som tekst.",
    "cmp.goods.title": "Lagerbeholdning for én artikkel",
    "cmp.goods.question": "Hvor mye av artikkelen har vi på lager? Hvor mye er ledig, og hvor mye er bestilt? Hvor ble det av varene?",
    "cmp.goods.waiting": "Ikke godkjente lagerdokumenter",
    "cmp.goods.held": "Hvilke lagerdokumenter er ikke godkjent, og hva binder de?",
    "cmp.goods.item": "Artikkelkode",
    "cmp.goods.warehouse": "Lagersted",
    "cmp.goods.history": "Vis historikk (yes/no)",
    "cmp.goods.kind": "Dokumenttype",
    "cmp.goods.bad": "Angi en kode i feltet «{field}».",
    "cmp.goods.choose": "Velg en av disse verdiene for «{field}»: {choices}.",
    "cmp.goods.unknown": "Fant ikke artikkelen. Bruk find_records i registeret INVc for å finne koden ut fra navnet.",
    "cmp.goods.stock": "På lager",
    "cmp.goods.deliveries": "På ikke godkjente utleveranser",
    "cmp.goods.reserved": "Reservert",
    "cmp.goods.free": "Ledig",
    "cmp.goods.sales": "På salgsordrer",
    "cmp.goods.purchases": "På innkjøpsordrer",
    "cmp.goods.total": "Total",
    "cmp.goods.date": "Dato",
    "cmp.goods.document": "Dokument",
    "cmp.goods.number": "Nummer",
    "cmp.goods.in": "Inn",
    "cmp.goods.out": "Ut",
    "cmp.goods.days": "Dager",
    "cmp.goods.rows": "Linjer",
    "cmp.goods.contents": "Hva dokumentet binder",
    "cmp.goods.effect": "Virkning",
    "cmp.goods.no_sum": "Lagertabellen viser allerede totalene. Bruk tallet i kolonnen «Ledig».",
    "cmp.goods.unread": "Kunne ikke lese data for «{name}» ({reg}).",
    "cmp.goods.none": "Books har ingen lagerposter for artikkel {code}.",
    "cmp.goods.empty": "Ingen lagerposter på lagersted {wh}.",
    "cmp.goods.0": "en normal artikkel",
    "cmp.goods.2": "en strukturartikkel",
    "cmp.goods.3": "en tjeneste",
    "cmp.goods.nonstock": "{code} er {kind}. Books lagerfører ikke denne artikkelen.",
    "cmp.goods.single": "{q} på lager ({wh})",
    "cmp.goods.multiple": "totalt {q} på lager.",
    "cmp.goods.place": "{wh}: {q} på lager",
    "cmp.goods.all": ", og alt står på ikke godkjente utleveranser, så den ledige beholdningen er 0",
    "cmp.goods.on_delivery": ", {q} på ikke godkjente utleveranser",
    "cmp.goods.set_aside": ", reservert: {q}",
    "cmp.goods.available": ", ledig: {q}",
    "cmp.goods.short": "Det mangler {q} på lagersted {wh}.",
    "cmp.goods.formula": "Ledig beholdning er lagerbeholdningen minus mengdene på ikke godkjente utleveranser og minus reserverte mengder. En reservert mengde som allerede står på en utleveranse, trekkes fra bare én gang. Tilkoblingen beregner ledig beholdning. Books har ikke dette tallet.",
    "cmp.goods.shipments": "Ikke godkjente utleveranser: {items}.",
    "cmp.goods.delivery": "{n} ({date}antall {q})",
    "cmp.goods.zero": "På utleveranse {n} er antallet for denne artikkelen nå 0.",
    "cmp.goods.orders": "Gjenstår å levere på salgsordrer: {items}.",
    "cmp.goods.sale": "{n} ({date}{left} av {q}{detail})",
    "cmp.goods.on_draft": ", {q} på en ikke godkjent utleveranse",
    "cmp.goods.purchase": "Innkjøpsordre {n}{date}: gjenstår å motta {q}",
    "cmp.goods.list_date": "{day}, ",
    "cmp.goods.dated": " ({day})",
    "cmp.goods.planned": ", planlagt levering {day}",
    "cmp.goods.unconfirmed": ", ikke godkjent",
    "cmp.goods.undated": ". Planlagt leveringsdato mangler, så Books viser ikke når varene kommer",
    "cmp.goods.reservation": "Reservasjon {n} på lagersted {wh}: {q}",
    "cmp.goods.pending": "Ennå ikke godkjent: {items}.",
    "cmp.goods.transfer": "{q} fra {wh} til {to}",
    "cmp.goods.more": "(ikke vist: {n})",
    "cmp.goods.negative": "Beholdningen på lagersted {wh} er negativ: {q}.",
    "cmp.goods.closed.one": "Artikkelkortet er lukket, men det er fortsatt {q} på lager.",
    "cmp.goods.closed.few": "Artikkelkortet er lukket, men det er fortsatt {q} på lager.",
    "cmp.goods.closed.many": "Artikkelkortet er lukket, men det er fortsatt {q} på lager.",
    "cmp.goods.varieties": "Artikkelen har varianter. Ordrer og utleveranser for artikkelvariantene er ikke med i tallene.",
    "cmp.goods.rewrite": "Når en innleveranse godkjennes, beregner Books mengdene på ikke godkjente utleveranser på nytt. En utleveranse viser et lavere antall enn den tilhørende ordrelinjen.",
    "cmp.goods.numbers": "Serie- eller batchnumre på lager",
    "cmp.goods.second": "Books viser {b} {unit2} i den andre enheten",
    "cmp.goods.history_name": "Artikkelhistorikk",
    "cmp.goods.long": "Historikken er lang. Bare de siste {months} månedene vises. Beholdningen ble ikke kontrollert mot historikken.",
    "cmp.goods.mismatch": "Books viser {a} på lagersted {wh}, men lagerpostene gir til sammen {h}. Opplysningene viser ikke hvilket tall som er riktig. Be konsulenten din sjekke dette.",
    "cmp.goods.no_receipt": "Artikkelhistorikken viser ingen godkjent innleveranse.",
    "cmp.goods.invoice": "Faktura {n} trakk {q} direkte fra lagerbeholdningen.",
    "cmp.goods.invoice_in": "Faktura {n} la {q} til lagerbeholdningen.",
    "cmp.goods.counted": "Varelagertelling: telt {q}",
    "cmp.goods.stocktake": "varelagertelling {n}, telt {q}",
    "cmp.goods.count": "En varelagertelling viser hvor mye som er telt. Den endrer ikke beholdningen i seg selv.",
    "cmp.goods.movements": "Lagerhistorikk hittil: {items}.",
    "cmp.goods.window": "Lagerhistorikk for de siste {months} månedene: {items}.",
    "cmp.goods.latest": "Siste endringer i lagerbeholdningen: {items}.",
    "cmp.goods.both": "{a} inn og {b} ut",
    "cmp.goods.SHVc.plural": "utleveranser",
    "cmp.goods.PUVc.plural": "innleveranser",
    "cmp.goods.StockMovVc.plural": "lagerbevegelser",
    "cmp.goods.SDVc.plural": "varelageruttak",
    "cmp.goods.RetVc.short": "retur fra kunde",
    "cmp.goods.RetPUVc.short": "retur til leverandør",
    "cmp.goods.RetVc.plural": "returer fra kunder",
    "cmp.goods.RetPUVc.plural": "returer til leverandører",
    "cmp.goods.IVVc.plural": "fakturaer",
    "cmp.goods.SRVc.plural": "omvurderinger av varelageret",
    "cmp.goods.ProdVc.plural": "produksjoner",
    "cmp.goods.ProdOperationVc.plural": "produksjonsoperasjoner",
    "cmp.goods.IVCashVc.plural": "POS-fakturaer",
    "cmp.goods.SHVc": "Utleveranse",
    "cmp.goods.PUVc": "Innleveranse",
    "cmp.goods.StockMovVc": "Lagerbevegelse",
    "cmp.goods.SDVc": "Varelageruttak",
    "cmp.goods.RetVc": "Returordre",
    "cmp.goods.RetPUVc": "Retur til leverandør",
    "cmp.goods.StockTakeVc": "Varelagertelling",
    "cmp.goods.IVVc": "Faktura",
    "cmp.goods.SRVc": "Omvurdering av varelageret",
    "cmp.goods.ProdVc": "Produksjon",
    "cmp.goods.ProdOperationVc": "Produksjonsoperasjon",
    "cmp.goods.IVCashVc": "POS-faktura",
    "cmp.goods.hold.SHVc": "går ut av lageret ved godkjenning",
    "cmp.goods.hold.PUVc": "ennå ikke på lager",
    "cmp.goods.hold.StockMovVc": "ennå ikke mottatt",
    "cmp.goods.hold.SDVc": "ennå ikke ført som varelageruttak",
    "cmp.goods.hold.RetVc": "ennå ikke tatt tilbake på lager",
    "cmp.goods.hold.RetPUVc": "ennå ikke tatt ut av lageret",
    "cmp.goods.hold.StockTakeVc": "en telling som ikke endrer beholdningen",
    "cmp.goods.header.one": "{count} lagerdokument er ikke godkjent",
    "cmp.goods.header.few": "{count} lagerdokumenter er ikke godkjent",
    "cmp.goods.header.many": "{count} lagerdokumenter er ikke godkjent",
    "cmp.goods.SHVc.one": "{count} utleveranse",
    "cmp.goods.SHVc.few": "{count} utleveranser",
    "cmp.goods.SHVc.many": "{count} utleveranser",
    "cmp.goods.PUVc.one": "{count} innleveranse",
    "cmp.goods.PUVc.few": "{count} innleveranser",
    "cmp.goods.PUVc.many": "{count} innleveranser",
    "cmp.goods.StockMovVc.one": "{count} lagerbevegelse",
    "cmp.goods.StockMovVc.few": "{count} lagerbevegelser",
    "cmp.goods.StockMovVc.many": "{count} lagerbevegelser",
    "cmp.goods.SDVc.one": "{count} varelageruttak",
    "cmp.goods.SDVc.few": "{count} varelageruttak",
    "cmp.goods.SDVc.many": "{count} varelageruttak",
    "cmp.goods.RetVc.one": "{count} retur fra kunde",
    "cmp.goods.RetVc.few": "{count} returer fra kunder",
    "cmp.goods.RetVc.many": "{count} returer fra kunder",
    "cmp.goods.RetPUVc.one": "{count} retur til leverandør",
    "cmp.goods.RetPUVc.few": "{count} returer til leverandører",
    "cmp.goods.RetPUVc.many": "{count} returer til leverandører",
    "cmp.goods.StockTakeVc.one": "{count} varelagertelling",
    "cmp.goods.StockTakeVc.few": "{count} varelagertellinger",
    "cmp.goods.StockTakeVc.many": "{count} varelagertellinger",
    "cmp.goods.promised": "Utleveransene binder følgende mengder: {items}. Når en utleveranse godkjennes, reduserer Books lagerbeholdningen for hver lagerført artikkel med antallet på utleveransen.",
    "cmp.goods.oldest": "eldste {day}",
    "cmp.goods.partial": "Listen er ufullstendig.",
    "cmp.goods.wait": "Noen ganger venter man med å godkjenne et dokument, for eksempel til prisene er kjent.",
    "cmp.year.menu.maintenance": "Godt nytt år!",
    "cmp.year.menu.years": "Regnskapsår",
    "cmp.year.menu.locking": "Låsinger",
    "cmp.year.menu.series": "Nummerserier -",
    "cmp.year.title": "Klar for det nye året",
    "cmp.year.question": "Er vi klare for det nye året?",
    "cmp.year.date": "Dato",
    "cmp.year.bad_date": "Angi en dato i det nye regnskapsåret i formatet YYYY-MM-DD.",
    "cmp.year.what": "Kontrollpunkt",
    "cmp.year.state": "Status",
    "cmp.year.detail": "Detaljer",
    "cmp.year.action": "Hva du bør gjøre",
    "cmp.year.missing": "mangler",
    "cmp.year.overlaps": "overlapper",
    "cmp.year.ends": "utløper",
    "cmp.year.partly": "delvis",
    "cmp.year.blocks": "sperrer",
    "cmp.year.check": "kontroller",
    "cmp.year.ok": "i orden",
    "cmp.year.info": "til informasjon",
    "cmp.year.ready": "Så langt jeg kan se, er alt klart til {day}.",
    "cmp.year.partial": "Av det jeg kunne kontrollere, mangler det ingenting for {day}. Ikke kontrollert: {number}.",
    "cmp.year.todo.one": "Ikke klar til {day}. Det gjenstår {count} oppgave.",
    "cmp.year.todo.few": "Ikke klar til {day}. Det gjenstår {count} oppgaver.",
    "cmp.year.todo.many": "Ikke klar til {day}. Det gjenstår {count} oppgaver.",
    "cmp.year.unknown": "Jeg fant ikke startdatoen for regnskapsåret.",
    "cmp.year.unread": "Jeg kunne ikke kontrollere {name} ({reg}).",
    "cmp.year.manual": "Kontroller i Books.",
    "cmp.year.fiscal": "Regnskapsår",
    "cmp.year.absent": "Det finnes ikke noe regnskapsår for {day}.",
    "cmp.year.current": "Regnskapsåret startet {day}, men mangler i Books.",
    "cmp.year.none_set": "Ingen regnskapsår er lagt inn i Books.",
    "cmp.year.gap": "Det er et opphold mellom regnskapsårene.",
    "cmp.year.overlap": "Regnskapsårene overlapper.",
    "cmp.year.confirm": "Books kan ikke godkjenne dokumenter for dette året.",
    "cmp.year.dates": "Kontroller datoene under {years}.",
    "cmp.year.add": "Legg til året under {years}.",
    "cmp.year.series": "Nummerserier",
    "cmp.year.none": "Ingen nummerserier utløper. Du trenger ikke å legge til noe.",
    "cmp.year.continue": "Nummerserier i bruk {before}: {old}, {day}: {new}.",
    "cmp.year.until": "Utløper {day}: {ranges}.",
    "cmp.year.extend": "Legg til en nummerserie for det nye året.",
    "cmp.year.extend_many": "Legg til de manglende nummerseriene manuelt.",
    "cmp.year.vat": "MVA-koder",
    "cmp.year.valid.one": "Jeg kontrollerte {count} MVA-kode. Den gjelder også i det nye året.",
    "cmp.year.valid.few": "Jeg kontrollerte {count} MVA-koder. Ingen utløper.",
    "cmp.year.valid.many": "Jeg kontrollerte {count} MVA-koder. Ingen utløper.",
    "cmp.year.successor": "Kontroller hvilke koder du skal bruke videre.",
    "cmp.year.lock": "Låst til og med {day}.",
    "cmp.year.blocked": "Books avviser dokumenter datert {day} eller tidligere.",
    "cmp.year.forward": "Rådfør deg med regnskapsføreren. Datoen kan bare flyttes frem i tid.",
    "cmp.year.unlocked": "Ingen måneder er låst.",
    "cmp.year.documents": "Godkjent: {yes}, ikke godkjent: {no}. {samples}",
    "cmp.year.wait": "Venter på at regnskapsåret legges til.",
    "cmp.year.steps": "System > Funksjoner > Vedlikehold > “{maintenance}” legger til året og nummerseriene. Hvis du vil legge til året manuelt, åpner du Regnskap > Innstillinger > {years}. Har et register flere nummerserier, må du legge dem til manuelt. Tilkoblingen kan ikke endre innstillingene.",
    "cmp.year.bank": "Hvis du bruker bankintegrasjon, e-faktura eller et annet tilkoblet system, må du legge til det nye året før det gamle er omme.",
    "cmp.year.scope": "Jeg kontrollerte ikke nummerserier på personkortet, innstillingen «Løpenummerstandard», innstillingen for forskuddsbetaling, rapportperioder, resultatkonto eller innstillinger og nummerserier for lønn. Se veiledningen på estisk – {link}",
    "cmp.year.IVCash": "POS-fakturaer",
    "cmp.year.SD": "Varelageruttak",
    "cmp.year.StockMov": "Lagerbevegelse",
    "cmp.year.Ret": "returordre",
    "cmp.year.RetPU": "retur til leverandør",
    "cmp.year.StockTake": "Varelagertelling",
    "cmp.year.CO": "avtaler",
    "cmp.year.CLIn": "kontant-inn",
    "cmp.year.CLOut": "kontant-ut",
    "cmp.year.Prod": "produksjoner",
    "cmp.year.SVO": "serviceordre",
    "cmp.year.WO": "arbeidsordre",
    "cmp.year.PR": "prosjekter",
    "cmp.year.rate": "Valutakurs {day}, {code}",
    "cmp.year.rate_ok": "OK",
    "cmp.year.rate_count": "Registrerte valutakurser for {day}: {n} av {total}.",
    "cmp.year.not_yet": "ikke lagt inn ennå",
    "cmp.year.rate_action": "Legg inn kursene under System > Registre > Valutakurser.",
    "cmp.year.rate_note": "Hvis kursen for den dagen mangler, bruker Books siste kurs fra før den dagen, vanligvis uten varsel. Jeg sjekker kursdatoer og kursendringer. Sjekken utelater forskudd til leverandører og kontoer uten valuta på kontokortet. {link}",
    "cmp.year.rate_unread": "Kunne ikke kontrollere følgende: {name}.",
    "cmp.year.sales": "Åpne salgsfakturaer",
    "cmp.year.purchases": "Åpne leverandørfakturaer",
    "cmp.year.prepayments": "Forskudd fra kunder",
    "cmp.year.accounts": "Valutakontoer",
    "cmp.year.base": "basisvalutaer",
    "cmp.year.base_rates": "Kurser for basisvalutaene",
    "cmp.year.rates": "valutakurser",
    "cmp.year.base_action": "Kontroller kursen mellom basisvalutaene i Books.",
    "cmp.year.age.one": "{count} dag tidligere",
    "cmp.year.age.few": "{count} dager tidligere",
    "cmp.year.age.many": "{count} dager tidligere",
    "cmp.year.no_rate": "Jeg fant ingen kurs til og med denne datoen",
    "cmp.year.jump": "Kursen endret seg med over 8 %",
    "cmp.year.old": "Over én uke gammel ved årsslutt",
    "cmp.accrual.title": "Periodiseringer som skulle vært bokført",
    "cmp.accrual.question": "Hvilke periodiseringsrader skulle vært bokført?",
    "cmp.accrual.spec.date": "Bokføringsdato til og med (standard: i går)",
    "cmp.accrual.spec.from": "Startdato for simuleringer",
    "cmp.accrual.simulation": "Simulering",
    "cmp.accrual.origin": "Grunnlag",
    "cmp.accrual.due": "Bokføringsdato",
    "cmp.accrual.amount": "Beløp",
    "cmp.accrual.note": "Merknad",
    "cmp.accrual.as_of": "Periodiseringer som skulle vært bokført til og med {day}",
    "cmp.accrual.bad": "Bruk formatet YYYY-MM-DD. Startdatoen kan ikke være senere enn i dag eller valgt sluttdato, avhengig av hvilken som kommer først.",
    "cmp.accrual.years": "Jeg fant ikke forrige regnskapsår. Angi startdato for simuleringene.",
    "cmp.accrual.unread": "Kunne ikke kontrollere {name}.",
    "cmp.accrual.simulations": "posteringene i simuleringene (grense på 5 000 simuleringer)",
    "cmp.accrual.older": "antallet eldre simuleringer",
    "cmp.accrual.locks": "bilagssperren",
    "cmp.accrual.purchase": "Leverandørfaktura",
    "cmp.accrual.sales": "Faktura",
    "cmp.accrual.missing": "Fant ikke fakturaen",
    "cmp.accrual.unchecked": "Fakturaen er ikke kontrollert",
    "cmp.accrual.invalid": "Annullert faktura",
    "cmp.accrual.credit": "Kreditnota",
    "cmp.accrual.stage": "Årsavslutningsjustering, trinn {n}",
    "cmp.accrual.difference": "Forskjellen mellom debet og kredit er {amount}",
    "cmp.accrual.locked": "Låst måned",
    "cmp.accrual.outside": "Datoen ligger utenfor regnskapsårene i Books",
    "cmp.accrual.due_count.one": "{count} periodisering skulle vært bokført ({total}). Fra leverandørfakturaer: {p} ({purchase}). Fra salgsfakturaer: {s} ({sales}). Bokføringsdatoen var {oldest}.",
    "cmp.accrual.due_count.few": "{count} periodiseringer skulle vært bokført ({total}). Fra leverandørfakturaer: {p} ({purchase}). Fra salgsfakturaer: {s} ({sales}). Tidligste bokføringsdato var {oldest}.",
    "cmp.accrual.due_count.many": "{count} periodiseringer skulle vært bokført ({total}). Fra leverandørfakturaer: {p} ({purchase}). Fra salgsfakturaer: {s} ({sales}). Tidligste bokføringsdato var {oldest}.",
    "cmp.accrual.none": "I simuleringene jeg sjekket, er det ingen fakturabaserte periodiseringer som skulle vært bokført.",
    "cmp.accrual.drafts.one": "{count} postering ({total}) mangler faktura. Bokføringsdatoen var {oldest}. Sjekk før bokføring. Det kan være et utkast eller en plan.",
    "cmp.accrual.drafts.few": "Ytterligere {count} posteringer ({total}) ligger i simuleringer uten fakturagrunnlag ({sims}). Tidligste bokføringsdato var {oldest}. Sjekk før bokføring. Det kan være utkast eller planer.",
    "cmp.accrual.drafts.many": "Ytterligere {count} posteringer ({total}) ligger i simuleringer uten fakturagrunnlag ({sims}). Tidligste bokføringsdato var {oldest}. Sjekk før bokføring. Det kan være utkast eller planer.",
    "cmp.accrual.uneven.one": "Books kan ikke lage et bilag i balanse for {count} postering. Debet og kredit er ulike.",
    "cmp.accrual.uneven.few": "Books kan ikke lage bilag i balanse for {count} posteringer. Debet og kredit er ulike.",
    "cmp.accrual.uneven.many": "Books kan ikke lage bilag i balanse for {count} posteringer. Debet og kredit er ulike.",
    "cmp.accrual.stages.one": "Listen viser {count} årsavslutningsjustering separat.",
    "cmp.accrual.stages.few": "Listen viser {count} årsavslutningsjusteringer separat.",
    "cmp.accrual.stages.many": "Listen viser {count} årsavslutningsjusteringer separat.",
    "cmp.accrual.range": "Jeg sjekket simuleringer datert fra {day}. Angi en tidligere startdato for å ta med eldre simuleringer.",
    "cmp.accrual.older_count.one": "Det finnes {count} eldre simulering i Books.",
    "cmp.accrual.older_count.few": "Eldre simuleringer i Books: {count}.",
    "cmp.accrual.older_count.many": "Eldre simuleringer i Books: {count}.",
    "cmp.accrual.menu": "For å bokføre, velg Regnskap > Registre > Simuleringer > Opprett > Lag bilag eller Regnskap > Funksjoner > Vedlikehold > Lag periodiseringsbilag.",
    "cmp.change.name": "Hvorfor kan ikke denne fakturaen endres",
    "cmp.change.question": "Hvorfor kan jeg ikke endre faktura 1023? Kan godkjenningen fjernes?",
    "cmp.change.spec.invoice": "Fakturanummer",
    "cmp.change.spec.side": "sales = salgsfaktura (standard), purchases = leverandørfaktura",
    "cmp.change.sales": "Salgsfaktura",
    "cmp.change.purchases": "Leverandørfaktura",
    "cmp.change.bad": "Angi ett fakturanummer. For en leverandørfaktura må du også angi side = purchases.",
    "cmp.change.title_sale": "Kan salgsfaktura {number} endres?",
    "cmp.change.title_purchase": "Kan leverandørfaktura {number} endres?",
    "cmp.change.finding": "Funn",
    "cmp.change.document": "Dokument",
    "cmp.change.means": "Hva det betyr",
    "cmp.change.do": "Hva du kan gjøre",
    "cmp.change.missing_sale": "Jeg fant ikke salgsfaktura {number}. For en leverandørfaktura angir du side = purchases.",
    "cmp.change.missing_purchase": "Jeg fant ikke leverandørfaktura {number}. For en salgsfaktura utelater du side.",
    "cmp.change.unread_sale": "Jeg kunne ikke lese salgsfaktura {number}.",
    "cmp.change.unread_purchase": "Jeg kunne ikke lese leverandørfaktura {number}.",
    "cmp.change.open": "Faktura {number} er ikke godkjent, så den kan endres. Hvis Books avviser endringen, kan det hende at brukergruppen din mangler rettigheten. Jeg kan ikke se gruppens rettigheter.",
    "cmp.change.confirmed": "Faktura {number} er godkjent. Den kan ikke endres via denne tilkoblingen eller web-API-et.",
    "cmp.change.free": "I Books fant jeg ikke noe annet som står i veien, men brukergruppen din må ha rettighet til å fjerne godkjenningen. Jeg kontrollerte ikke om periodiseringer for fakturaen allerede er bokført.",
    "cmp.change.unsure": "Jeg kan ikke si om godkjenningen kan fjernes i Books. Jeg kunne ikke kontrollere følgende: {names}. Sjekk dette i Books, eller spør meg igjen.",
    "cmp.change.sure": "Godkjenningen kan ikke fjernes i Books. Årsak: {reasons}.",
    "cmp.change.probable": "Godkjenningen kan sannsynligvis ikke fjernes i Books. Årsak: {reasons}.",
    "cmp.change.cancelled_note": "Faktura {number} er annullert. Books lar ingen endre en annullert faktura. Lag en kopi og rett kopien.",
    "cmp.change.still_open": "I Books-vinduet kan du fortsatt endre noen felter på en godkjent faktura, for eksempel forfallsdato, kundens navn og adresse, leveringsadresse, MVA-nummer, kontaktperson, telefon, e-post, språk, kommentar, rentekode, bank, forventet betalingsdato og leveringsvilkår. Disse kan du ikke endre: kunde, andre datoer, betalingsvilkår, objekter, valuta, linjer, pris, konto og MVA-kode.",
    "cmp.change.rights": "Jeg kan ikke se rettighetene til brukergruppen din. Rettigheten til å fjerne en godkjenning heter «UnOK all records 2». Den er slått av som standard.",
    "cmp.change.way_free": "Hvis kunden ikke har fått fakturaen ennå: Velg Post > Invalider i Books, kopier fakturaen og rett kopien. Hvis kunden har fått den: Lag en kreditnota og en ny faktura. Jeg kan forberede kreditnotaen. Du godkjenner den før den lagres.",
    "cmp.change.way_credit": "Løsningen er en kreditnota og en ny faktura. Jeg kan forberede kreditnotaen. Du godkjenner den før den lagres.",
    "cmp.change.way_stock": "Løsningen er først en kreditnota, så en returordre i Books og til slutt en ny faktura. Jeg kan forberede kreditnotaen. Du godkjenner den før den lagres.",
    "cmp.change.way_credited": "Fakturaen har allerede en kreditnota. Sjekk hva den dekker, før du lager en ny.",
    "cmp.change.way_credit_open": "Det finnes allerede en ikke godkjent kreditnota for denne fakturaen. Sjekk kreditnotaen før du lager en ny.",
    "cmp.change.way_is_credit": "Dette er en kreditnota, så den kan ikke rettes med en ny kreditnota. Rett den i Books.",
    "cmp.change.way_buy": "Løsningen er en kreditnota for leverandørfakturaen og deretter riktig faktura.",
    "cmp.change.way_buy_free": "Velg Post > Invalider i Books, kopier fakturaen og rett kopien.",
    "cmp.change.unread": "Jeg kunne ikke kontrollere følgende: {names}. Der kan det fortsatt være noe som står i veien.",
    "cmp.change.check_receipts": "godkjente innbetalinger og hovedboksbilag",
    "cmp.change.check_payments": "utbetalinger og hovedboksbilag",
    "cmp.change.check_credits": "kreditnotaer",
    "cmp.change.check_waiting": "ikke godkjente innbetalinger",
    "cmp.change.check_lock": "låst periode",
    "cmp.change.check_items": "lagerførte artikler",
    "cmp.change.check_queue": "e-fakturakøen",
    "cmp.change.cancelled": "Fakturaen er annullert",
    "cmp.change.cancelled_means": "Books lar ingen endre en annullert faktura.",
    "cmp.change.cancelled_do": "Lag en kopi og rett kopien.",
    "cmp.change.receipt": "Fakturaen ligger på en godkjent innbetaling",
    "cmp.change.receipt_means": "Så lenge innbetalingen er godkjent, kan ikke godkjenningen av fakturaen fjernes.",
    "cmp.change.receipt_do": "Fjern først godkjenningen av innbetalingen, eller annuller den. Eller lag en kreditnota.",
    "cmp.change.payment": "Fakturaen ligger på en bestilt eller godkjent utbetaling",
    "cmp.change.payment_means": "Så lenge utbetalingen er bestilt eller godkjent, kan ikke godkjenningen av fakturaen fjernes.",
    "cmp.change.payment_do": "Rett eller annuller først utbetalingen i Books. Eller registrer en kreditnota.",
    "cmp.change.credited": "Fakturaen har en godkjent kreditnota",
    "cmp.change.credited_means": "Så lenge kreditnotaen gjelder, kan ikke godkjenningen av fakturaen fjernes.",
    "cmp.change.credited_do": "Sjekk hva kreditnotaen dekker. Annuller den først bare hvis den er feil.",
    "cmp.change.locked": "Perioden er låst",
    "cmp.change.locked_means": "Books er låst til og med {day}. Fakturaens bokføringsdato er {date}.",
    "cmp.change.locked_do": "Lag en kreditnota i en åpen måned.",
    "cmp.change.ledger": "Fakturaen ligger på et hovedboksbilag",
    "cmp.change.ledger_means": "Bilaget utligner sannsynligvis fakturaen. Da kan ikke godkjenningen av fakturaen fjernes.",
    "cmp.change.ledger_do": "Kontroller bilaget og rett det først.",
    "cmp.change.stock": "Fakturaen har endret lagerbeholdningen",
    "cmp.change.stock_means": "Books tillater sannsynligvis ikke at godkjenningen fjernes etter at lagerbeholdningen er endret.",
    "cmp.change.stock_do": "Lag en kreditnota og deretter en vareretur.",
    "cmp.change.sent": "Fakturaen er sendt som e-faktura",
    "cmp.change.sent_means": "Godt å vite: Kunden har allerede den gamle fakturaen. En endring i Books når ikke fram til kunden.",
    "cmp.change.sent_do": "Send en kreditnota og en ny faktura.",
    "cmp.change.receipt_open": "Fakturaen ligger på en innbetaling som ikke er godkjent",
    "cmp.change.receipt_open_means": "Godt å vite: Dette hindrer ikke en endring, men linjen på innbetalingen forblir som den er.",
    "cmp.change.receipt_open_do": "Rett også linjen på innbetalingen.",
    "cmp.change.payment_open": "Fakturaen ligger på et utkast til utbetaling",
    "cmp.change.payment_open_means": "Godt å vite: Dette hindrer ikke en endring, men linjen på utbetalingen forblir som den er.",
    "cmp.change.payment_open_do": "Rett også linjen på utbetalingen.",
    "cmp.change.credit_open": "Fakturaen har en kreditnota som ikke er godkjent",
    "cmp.change.credit_open_means": "Godt å vite: Noen har allerede begynt på en kreditnota.",
    "cmp.change.credit_open_do": "Sjekk den før du lager en ny.",
    "cmp.change.is_credit": "Fakturaen er en kreditnota",
    "cmp.change.is_credit_means": "Godt å vite: Den krediterer fakturaen som er nevnt her.",
    "cmp.change.is_credit_do": "Sjekk også den fakturaen.",
    "cmp.change.made_from": "Fakturaen er opprettet fra en annen post",
    "cmp.change.made_from_means": "Godt å vite: Dette hindrer ikke en endring.",
    "cmp.change.made_from_do": "Hvis feilen også finnes der, må du rette den der også.",
    "cmp.change.from_order": "ordre {number}",
    "cmp.change.from_quotation": "tilbud {number}",
    "cmp.change.from_service": "serviceordre {number}",
    "cmp.change.from_project": "prosjekt {number}",
    "cmp.change.from_contract": "avtale {number}",
    "cmp.cards.title": "Mangler på artikkel- og kundekort",
    "cmp.cards.question": "Hvilke artikkelkort mangler opplysninger eller har samme strekkode som et annet? Hvilke kunder mangler registreringsnummer eller MVA-nummer, eller har samme nummer som en annen kunde?",
    "cmp.cards.spec.kind": "Kort som skal kontrolleres (alle, artikler eller kunder)",
    "cmp.cards.spec.months": "Antall måneder som skal kontrolleres (standard: 12)",
    "cmp.cards.kind.all": "Alle",
    "cmp.cards.kind.items": "Artikler",
    "cmp.cards.kind.customers": "Kunder",
    "cmp.cards.bad_kind": "Sett kind til all, items eller customers.",
    "cmp.cards.bad_months": "Angi antall måneder som et positivt heltall.",
    "cmp.cards.gap": "Mangel",
    "cmp.cards.code": "Kode",
    "cmp.cards.card_name": "Navn",
    "cmp.cards.why": "Hvorfor det er viktig",
    "cmp.cards.documents": "Antall dokumenter",
    "cmp.cards.commodity": "EKN-kode mangler",
    "cmp.cards.why.commodity": "Intrastat-rapporten har ingen varekode for denne artikkelen.",
    "cmp.cards.weight": "Vekt mangler",
    "cmp.cards.why.weight": "Intrastat-rapporten viser null i nettovekt for denne artikkelen.",
    "cmp.cards.barcode": "Samme strekkode på flere artikler",
    "cmp.cards.why.barcode": "Ved skanning finner Books bare én av dem.",
    "cmp.cards.same_as": "Samme som: {codes}.",
    "cmp.cards.shared.barcode": "Strekkoden {value} finnes også på: {codes}.",
    "cmp.cards.shared.double_registration": "Registreringsnummeret {value} finnes også på: {codes}.",
    "cmp.cards.shared.double_vat": "MVA-nummeret {value} finnes også på: {codes}.",
    "cmp.cards.cost": "Kostpris mangler",
    "cmp.cards.why.cost": "Hele salgsprisen vises som dekningsbidrag.",
    "cmp.cards.group": "Artikkelgruppe mangler",
    "cmp.cards.why.group": "Innstillingene dine i Books krever en artikkelgruppe.",
    "cmp.cards.registration": "Registreringsnummer mangler",
    "cmp.cards.why.registration": "Fakturalisten i MVA-meldingen og e-fakturaer bruker nummeret til å identifisere kunden.",
    "cmp.cards.vat": "MVA-nummer mangler",
    "cmp.cards.why.vat": "En EU-faktura med null i MVA må vise kjøperens MVA-nummer.",
    "cmp.cards.term": "Betalingsvilkår mangler",
    "cmp.cards.why.term": "Books krever betalingsvilkår på fakturaen.",
    "cmp.cards.address": "Adresse mangler",
    "cmp.cards.why.address": "Fakturaen må vise kjøperens adresse. Den kan være skrevet inn på selve fakturaen.",
    "cmp.cards.double_registration": "Samme registreringsnummer på flere kort",
    "cmp.cards.double_vat": "Samme MVA-nummer på flere kort",
    "cmp.cards.why.double_registration": "Gjeld, kredittgrense og historikk kan bli delt mellom kortene.",
    "cmp.cards.why.double_vat": "Gjeld, kredittgrense og historikk kan bli delt mellom kortene.",
    "cmp.cards.name": "Kontroller artikkelkort med samme navn",
    "cmp.cards.why.name": "Kontroller om lagerbeholdning og salg er delt mellom disse kortene.",
    "cmp.cards.summary": "Jeg kontrollerte kortene på dokumenter datert {start} til {end}. Antall kort: {cards}. Mangler: {gaps}.",
    "cmp.cards.partial": "Jeg kontrollerte kort fra perioden {start} til {end}. Antall kort så langt: {cards}. Mangler: {gaps}. Noen kontroller er ikke fullført.",
    "cmp.cards.omit_items": "Dette er ikke med i listen, fordi det sjelden gjør skade: manglende artikkelgrupper, MVA-koder, enheter og strekkoder{email}.",
    "cmp.cards.omit_items_with_group": "Dette er ikke med i listen, fordi det sjelden gjør skade: manglende MVA-koder, enheter og strekkoder{email}.",
    "cmp.cards.omit_email_part": ", samt manglende e-postadresser",
    "cmp.cards.omit_email": "Manglende e-postadresser vises bare som et samlet antall.",
    "cmp.cards.email_count": "Kunder uten e-postadresse: {emails}.",
    "cmp.cards.intrastat": "Kontroller EKN-koder og vekt hvis du leverer Intrastat-rapporter. Intrastat gjelder når den årlige handelen er over terskelverdien.",
    "cmp.cards.books_report": "Bruk rapporten «MVA-datasjekk, kontakter» under Regnskap i Books for å kontrollere kundenes registreringsnumre og MVA-numre.",
    "cmp.cards.shorter": "Perioden du ba om, har for mange dokumenter eller linjer (grensen er 30 000 dokumenter eller 150 000 linjer). Jeg brukte en kortere periode ({months} md.).",
    "cmp.cards.too_many": "Den siste måneden alene har for mange dokumenter eller linjer (grensen er 30 000 dokumenter eller 150 000 linjer). Kontrollen av kortene kunne ikke fullføres.",
    "cmp.cards.unread": "Jeg kunne ikke lese alle dataene som trengs til kontrollen ({source}).",
    "cmp.cards.time": "Tiden gikk ut under lesingen ({source}).",
    "cmp.cards.IVVc": "salgsfakturaer",
    "cmp.cards.PUVc": "innleveranser",
    "cmp.cards.VIVc": "leverandørfakturaer",
    "cmp.cards.INVc": "artikkelkort",
    "cmp.cards.CUVc": "kontaktkort",
    "cmp.cards.ItemSettingBlock": "artikkelinnstillinger",
    "cmp.quote.title.follow": "Tilbud som bør følges opp",
    "cmp.quote.title.results": "Resultater av tilbudene",
    "cmp.quote.question.follow": "Hvilke åpne tilbud bør vi følge opp?",
    "cmp.quote.question.results": "Hvor mange av tilbudene våre ble til ordrer?",
    "cmp.quote.examples.follow": "Hvilke tilbud utløper denne uken?\nHvilke tilbud har passert gyldighetsdatoen?\nÅpne tilbud per selger",
    "cmp.quote.examples.results": "Hva er tilslagsprosenten vår i år?\nTilslagsprosent per selger",
    "cmp.quote.spec.days": "Dager til tilbudet utløper (standard: 7)",
    "cmp.quote.spec.old": "Alder i dager for tilbud uten gyldighetsdato (standard: 30)",
    "cmp.quote.spec.salesperson": "Selgerkode",
    "cmp.quote.spec.customer": "Kundekode",
    "cmp.quote.spec.from": "Første tilbudsdato (standard: starten av året for siste dato)",
    "cmp.quote.spec.to": "Siste tilbudsdato (standard: i dag)",
    "cmp.quote.spec.by": "Grupper etter none (ingen gruppering, standard), month (måned), salesperson (selger) eller customer (kunde)",
    "cmp.quote.quotation": "Tilbud",
    "cmp.quote.quotations": "Antall tilbud",
    "cmp.quote.date": "Dato",
    "cmp.quote.customer": "Kunde",
    "cmp.quote.salesperson": "Selger",
    "cmp.quote.until": "Gyldig til",
    "cmp.quote.net": "Beløp uten MVA",
    "cmp.quote.currency": "Valuta",
    "cmp.quote.reason": "Årsak",
    "cmp.quote.group": "Gruppe",
    "cmp.quote.all": "Alle",
    "cmp.quote.none": "Ingen gruppering",
    "cmp.quote.month": "Måned",
    "cmp.quote.ordered": "Ble til ordre",
    "cmp.quote.share": "Andel",
    "cmp.quote.accepted": "Akseptert eller fakturert uten ordre",
    "cmp.quote.rejected": "Avvist",
    "cmp.quote.closed": "Stengt",
    "cmp.quote.undecided": "Ikke avgjort",
    "cmp.quote.quoted_value": "Tilbudt beløp uten MVA",
    "cmp.quote.ordered_value": "Tilbudt beløp som ble ordre, uten MVA",
    "cmp.quote.contact": "Kontaktdatoen er nådd",
    "cmp.quote.contact_field": "Kontaktdato",
    "cmp.quote.expires": "Utløper innen {days} døgn",
    "cmp.quote.expired": "Gyldighetsdatoen er passert",
    "cmp.quote.old": "Uten utløpsdato og eldre enn {days} døgn",
    "cmp.quote.no_salesperson": "Ingen selger",
    "cmp.quote.no_customer": "Ingen kunde",
    "cmp.quote.base_currency": "basisvaluta",
    "cmp.quote.open_summary": "Åpne tilbud: {n}. Samlet beløp uten MVA: {total} ({currency}). Bør følges opp: {listed}.",
    "cmp.quote.reason_count": "{reason}: {n}.",
    "cmp.quote.salespeople": "Åpne tilbud per selger: {detail}.",
    "cmp.quote.zero_value": "Åpne tilbud der beløpet uten MVA er null eller negativt: {n}.",
    "cmp.quote.partial": "Åpne tilbud som kan være delvis fakturert: {n}.",
    "cmp.quote.bad_date": "Datoer som ikke kunne leses, og som ble behandlet som tomme ({field}): {n}.",
    "cmp.quote.results_summary": "Tilbud datert {start} til {end}: {n}. Ble til ordre: {ordered} ({share} %).",
    "cmp.quote.none_in_period": "Det finnes ingen tilbud datert {start} til {end}.",
    "cmp.quote.states": "Akseptert eller fakturert uten ordre: {accepted}. Avvist: {rejected}. Stengt: {closed}. Ikke avgjort: {undecided}, herav med passert gyldighetsdato: {past}.",
    "cmp.quote.base": "Beløpene er uten MVA i basisvaluta ({currency}).",
    "cmp.quote.base_unknown": "Beløpene er uten MVA i basisvaluta.",
    "cmp.quote.missing_base": "Tilbud uten beløp i basisvaluta: {n}. De er ikke med i totalsummene i basisvaluta.",
    "cmp.quote.win_rate": "Tilslagsprosenten for avgjorte tilbud er {share} %.",
    "cmp.quote.too_few_rejected": "Færre enn 10 tilbud er merket som avvist. Hvis tapte tilbud ikke merkes, blir tilslagsprosenten for høy. Derfor oppgir jeg den ikke.",
    "cmp.quote.recent": "Dette er resultatet så langt. Fortsatt ikke avgjort: {n}. Andelen kan derfor øke.",
    "cmp.quote.cap": "Lesingen av {register} overskred grensen på 30 000 tilbud. Be om en kortere periode.",
    "cmp.quote.narrow_results": "Bruk feltene from og to.",
    "cmp.quote.unread": "Jeg kunne ikke lese brukbare data fra {register}.",
    "cmp.quote.bad_days": "Angi et heltall som er null eller større, i feltet {field}.",
    "cmp.quote.bad_code": "Angi en kode i feltet {field}.",
    "cmp.quote.bad_by": "Sett by til none, month, salesperson eller customer.",
    "cmp.quote.bad_period": "Bruk formatet YYYY-MM-DD. Startdatoen kan ikke være senere enn sluttdatoen.",
    "cmp.contract.title": "Avtaler som skal faktureres",
    "cmp.contract.question": "Hvilke avtaler skal faktureres nå?",
    "cmp.contract.examples": "Hvilke avtaler hopper faktureringsfunksjonen over, og hvorfor?\nHvilke avtaler er aldri fakturert?",
    "cmp.contract.spec.date": "Fakturadato til og med (standard: i dag)",
    "cmp.contract.spec.customer": "Kundekode",
    "cmp.contract.contract": "Avtale",
    "cmp.contract.customer": "Kunde",
    "cmp.contract.state": "Status",
    "cmp.contract.periods": "Antall ufakturerte perioder",
    "cmp.contract.first": "Første ventende fakturadato",
    "cmp.contract.last": "Siste ventende fakturadato",
    "cmp.contract.net_period": "Nettobeløp per periode",
    "cmp.contract.net_waiting": "Ufakturert nettobeløp",
    "cmp.contract.currency": "Valuta",
    "cmp.contract.invoiced": "Sist fakturert",
    "cmp.contract.reason": "Årsak",
    "cmp.contract.due": "Skal faktureres",
    "cmp.contract.skipped": "Hoppes over",
    "cmp.contract.nothing": "Ingenting å fakturere",
    "cmp.contract.check": "Sjekk i Books",
    "cmp.contract.unconfirmed": "Avtalen er ikke godkjent",
    "cmp.contract.no_start": "Startdato mangler",
    "cmp.contract.zero_period": "Periodens lengde er null",
    "cmp.contract.on_hold": "Kunden er på vent",
    "cmp.contract.blocked": "Kunden er stengt",
    "cmp.contract.zero_value": "Avtalebeløpet er null",
    "cmp.contract.row_period": "Linjene har egen faktureringsperiode. Sjekk rapporten «Fakturerbare avtaler» i Books.",
    "cmp.contract.calendar_month": "Firmaet fakturerer per kalendermåned. Sjekk rapporten «Fakturerbare avtaler» i Books.",
    "cmp.contract.customer_unchecked": "Sjekk kundens status i Books.",
    "cmp.contract.settings_unchecked": "Sjekk avtaleinnstillingene i Books.",
    "cmp.contract.bad_data": "Sjekk avtalens datoer, faktureringsinnstillinger og beløp i Books.",
    "cmp.contract.bad_date": "Angi en gyldig dato i formatet YYYY-MM-DD.",
    "cmp.contract.bad_customer": "Angi én kundekode.",
    "cmp.contract.no_sum": "Du finner anslåtte nettobeløp per valuta i den første merknaden.",
    "cmp.contract.no_contracts": "Fant ingen avtaler.",
    "cmp.contract.no_contracts_customer": "Fant ingen avtaler for kunde {code}.",
    "cmp.contract.none_due": "Ingen avtaler skal faktureres til og med denne datoen.",
    "cmp.contract.none_checked": "Jeg fant ingen ufakturerte perioder i avtalene jeg kunne kontrollere.",
    "cmp.contract.base_currency": "Basisvaluta",
    "cmp.contract.unread": "Kunne ikke lese {register} i Books.",
    "cmp.contract.contract_cap": "Lesingen av COVc nådde grensen på 5 000 poster. Avtaler utover denne grensen ble ikke lest.",
    "cmp.contract.customer_missing": "Noen kundekort eller statuser manglet i CUVc.",
    "cmp.contract.due_count.one": "{count} avtale skal faktureres for {periods}. Anslått nettobeløp: {amounts}.",
    "cmp.contract.due_count.few": "{count} avtaler skal faktureres for {periods}. Anslått nettobeløp: {amounts}.",
    "cmp.contract.due_count.many": "{count} avtaler skal faktureres for {periods}. Anslått nettobeløp: {amounts}.",
    "cmp.contract.period_count.one": "{count} periode",
    "cmp.contract.period_count.few": "{count} perioder",
    "cmp.contract.period_count.many": "{count} perioder",
    "cmp.contract.skip_count": "Avtaler som Books hopper over: {n}. Årsaker: {reasons}.",
    "cmp.contract.nothing_count": "Avtaler med beløp null: {n}.",
    "cmp.contract.current.one": "{count} avtale er à jour.",
    "cmp.contract.current.few": "{count} avtaler er à jour.",
    "cmp.contract.current.many": "{count} avtaler er à jour.",
    "cmp.contract.never": "Avtaler som skal faktureres, og som mangler siste fakturadato både på avtalen og på linjene: {n}. En slik avtale er kanskje aldri fakturert.",
    "cmp.contract.old_gaps": "Firmaet kan ha fakturert eldre perioder på en annen måte. Books kan beregne prisene på nytt når fakturaene opprettes.",
    "cmp.contract.preview": "Avtaler som må sjekkes i rapporten «Fakturerbare avtaler» i Books: {n}. Datoene i rapporten kan avvike fra de faktiske fakturadatoene.",
    "cmp.contract.menu": "Velg Avtale > Funksjoner > Vedlikehold > Lag avtalefakturaer/ordre i Books. Sett slutten av fakturadatointervallet til {day}. Tilkoblingen kan ikke kjøre denne funksjonen.",
    "cmp.late.title": "Bilag registrert etter innsending av MVA-meldingen og bilag som ikke er opprettet fra et dokument",
    "cmp.late.question": "Hva ble registrert etter at MVA-meldingen ble sendt inn? Hvilke bilag ble ikke opprettet fra et dokument?",
    "cmp.late.spec.month": "Måned (YYYY-MM)",
    "cmp.late.spec.filed": "Dato for innsending av MVA-meldingen",
    "cmp.late.spec.kind": "Dokumenttype for detaljvisning",
    "cmp.late.spec.year": "Kun regnskapsår for listen til revisor",
    "cmp.late.bad_month": "Angi måneden som YYYY-MM.",
    "cmp.late.bad_year": "Angi bare regnskapsåret med fire sifre.",
    "cmp.late.bad_filed": "Velg en innsendingsdato fra {end} til i dag.",
    "cmp.late.bad_kind": "Velg én dokumenttype fra listen: {kinds}.",
    "cmp.late.group": "Gruppe",
    "cmp.late.kind": "Type",
    "cmp.late.count": "Antall",
    "cmp.late.debit_total": "Debet totalt",
    "cmp.late.first": "Først registrert",
    "cmp.late.last": "Sist registrert",
    "cmp.late.number": "Bilagsnummer",
    "cmp.late.date": "Bokføringsdato",
    "cmp.late.entered": "Registrert",
    "cmp.late.changed": "Endret",
    "cmp.late.text": "Tekst",
    "cmp.late.debit": "Debet",
    "cmp.late.sales_invoice": "Faktura",
    "cmp.late.purchase_invoice": "Leverandørfaktura",
    "cmp.late.customer_receipt": "Innbetaling",
    "cmp.late.supplier_payment": "Utbetaling",
    "cmp.late.goods_receipt": "Innleveranse",
    "cmp.late.delivery": "Utleveranse",
    "cmp.late.expense_claim": "Utleggsrapport",
    "cmp.late.stock_write_off": "Varelageruttak",
    "cmp.late.customer_return": "Returordre fra kunde",
    "cmp.late.supplier_return": "Retur til leverandør",
    "cmp.late.pos_balance": "POS-balanse",
    "cmp.late.non_document": "Bilag som ikke er opprettet fra et dokument",
    "cmp.late.other": "Annet dokument (kode {code})",
    "cmp.late.after": "Registrert senere",
    "cmp.late.later": "Endret senere",
    "cmp.late.month": "{month} · Registrert etter {day}",
    "cmp.late.after_note": "{n} av månedens {size} bilag ble registrert etter {day}. Samlet debetbeløp er {total}.",
    "cmp.late.most": "Størstedelen av beløpet: {kind} ({total}).",
    "cmp.late.later_note": "Registrert senest {day} og endret senere: {n}. Samlet debetbeløp: {total}.",
    "cmp.late.none": "Jeg ser ingen bilag registrert etter {day} blant månedens bilag ({size}).",
    "cmp.late.unread": "Kunne ikke kontrollere følgende: {name}.",
    "cmp.late.no_kind": "Jeg ser ingen senere registreringer eller endringer for denne typen ({kind}).",
    "cmp.late.years": "regnskapsårskodene",
    "cmp.late.no_year": "Jeg kunne ikke identifisere regnskapsåret {year}.",
    "cmp.late.transactions": "Jeg kunne ikke kontrollere bilagene i hovedboken. Lesegrensen er 5 000 bilag.",
    "cmp.late.open.one": "Jeg ser {count} ikke godkjent dokument datert i måneden ({detail}). Det blir bokført i hovedboken ved godkjenning.",
    "cmp.late.open.few": "Jeg ser {count} ikke godkjente dokumenter datert i måneden ({detail}). De blir bokført i hovedboken ved godkjenning.",
    "cmp.late.open.many": "Jeg ser {count} ikke godkjente dokumenter datert i måneden ({detail}). De blir bokført i hovedboken ved godkjenning.",
    "cmp.late.none_open": "Blant dokumentene datert i måneden ser jeg ingen som ikke er godkjent.",
    "cmp.late.filing": "Jeg brukte {day} som innsendingsdato. I Estland er standarddatoen den 20. i måneden etter MVA-perioden. Du kan angi en annen dato.",
    "cmp.late.limits": "Jeg bruker datoene Books lagrer. Jeg kan ikke se slettede bilag, bilag flyttet til en annen måned eller bilag importert med gamle datoer. Dokumentendringer vises bare hvis bilaget er endret.",
    "cmp.late.entries.one": "{count} bilag, totalt debetbeløp {total}, {users}.",
    "cmp.late.entries.few": "{count} bilag, totalt debetbeløp {total}, {users}.",
    "cmp.late.entries.many": "{count} bilag, totalt debetbeløp {total}, {users}.",
    "cmp.late.users.one": "{count} bruker",
    "cmp.late.unsigned": "(bilag uten bruker: {n})",
    "cmp.late.users.few": "{count} brukere",
    "cmp.late.users.many": "{count} brukere",
    "cmp.late.marked.one": "{count} bilag er merket som opprettet fra en simulering.",
    "cmp.late.marked.few": "Bilag merket som opprettet fra en simulering: {count}.",
    "cmp.late.marked.many": "Bilag merket som opprettet fra en simulering: {count}.",
    "cmp.late.automatic": "Listen kan inneholde bilag som Books har opprettet selv. Jeg kan ikke alltid se hvordan et bilag ble opprettet.",
    "cmp.wait.IPVc": "innbetalinger",
    "cmp.wait.OPVc": "utbetalinger",
    "cmp.wait.ARVc": "åpne salgsfakturaer",
    "cmp.wait.APVc": "åpne leverandørfakturaer",
    "cmp.wait.IVVc": "salgsfakturaer",
    "cmp.wait.VIVc": "leverandørfakturaer",
    "cmp.wait.CUVc": "kontakter",
    "cmp.wait.VEIVVc": "e-fakturaer fra leverandører",
    "cmp.wait.unread": "Jeg kunne ikke lese følgende: {source}.",
    "cmp.wait.cap": "Jeg kunne ikke kontrollere alle dataene ({source}). Grensen er 5 000 poster.",
    "cmp.wait.time": "Tiden gikk ut under kontrollen ({source}).",
    "cmp.wait.no_sum": "Velg én valuta før du summerer beløpene.",
    "cmp.wait.read": "Lest {day} kl. {time}.",
    "cmp.wait.customers": "Kunder",
    "cmp.wait.suppliers": "Leverandører",
    "cmp.pay.title": "Fakturaer på ikke godkjente innbetalinger eller utbetalinger",
    "cmp.pay.question": "Hvilke ubetalte fakturaer ligger på ikke godkjente innbetalinger, utkast til utbetalinger eller bestilte utbetalinger?",
    "cmp.pay.spec.side": "Kunder (standard) eller leverandører",
    "cmp.pay.spec.invoice": "Vårt fakturanummer",
    "cmp.pay.spec.customer": "Kundekode",
    "cmp.pay.spec.supplier": "Leverandørkode",
    "cmp.pay.bad": "Velg customers (kunder) eller suppliers (leverandører). Oppgi ved behov bare koden for valgt type og et positivt fakturanummer.",
    "cmp.pay.invoice": "Faktura",
    "cmp.pay.supplier": "Leverandør",
    "cmp.pay.number": "Leverandørens fakturanummer",
    "cmp.pay.due": "Forfallsdato",
    "cmp.pay.open": "Ubetalt beløp",
    "cmp.pay.on_pay": "Beløp på utbetalinger",
    "cmp.pay.currency": "Valuta",
    "cmp.pay.payments": "Utbetalinger",
    "cmp.pay.note": "Merknad",
    "cmp.pay.customer": "Kunde",
    "cmp.pay.on_rec": "Beløp på innbetalinger",
    "cmp.pay.receipts": "Innbetalinger",
    "cmp.pay.absent": "Faktura {n} ligger ikke på noen innbetaling som mangler godkjenning. Ubetalt: {amount}.",
    "cmp.pay.absent_buy": "Leverandørfaktura {n} ligger ikke på noen utbetaling som mangler godkjenning. Ubetalt: {amount}.",
    "cmp.pay.not_listed": "Jeg fant ikke faktura {n} på de valgte dokumentene eller i listen over åpne fakturaer.",
    "cmp.pay.more": " og {n} til",
    "cmp.pay.conflict": "Faktura {n} har ulike valutaer. Kontroller beløpene i Books.",
    "cmp.pay.draft": "utkast",
    "cmp.pay.part": "del av ubetalt beløp",
    "cmp.pay.over": "mer enn ubetalt beløp, mulig dobbelregistrering",
    "cmp.pay.odd": "Faktura {n}: registrert {on}, ubetalt {due} ({kind}).",
    "cmp.pay.ordered": "bestilt, ikke utført (delbeløp)",
    "cmp.pay.hidden": "bestilt, ikke utført (hele beløpet, fakturaen vises ikke i listen over åpne fakturaer)",
    "cmp.pay.owed": "Faktura {n} ligger på en bestilt utbetaling. Books viser {open} som ubetalt. Du skylder leverandøren {owed} til utbetalingen er godkjent.",
    "cmp.pay.drafts": "{n} av {total} åpne leverandørfakturaer ligger på {docs}. Beløp som dekkes: {debt}.",
    "cmp.pay.one_draft": "Leverandørfaktura {n} ligger på {docs}. Beløp som dekkes: {debt}.",
    "cmp.pay.sales": "{n} av {total} åpne fakturaer ligger på {docs}. Beløp som dekkes: {debt}.",
    "cmp.pay.one_sale": "Faktura {n} ligger på {docs}. Beløp som dekkes: {debt}. Books regner en faktura som ubetalt til innbetalingen er godkjent.",
    "cmp.pay.orders": "Bestilte utbetalinger som ikke er godkjent: {docs}. Leverandørfakturaer på disse: {n} ({amount}). Forfalt: {late}.",
    "cmp.pay.late": "Forfalt: {n}.",
    "cmp.pay.remind": "Forfalt: {n}. Books beholder fakturaene på listen over forfalte fakturaer til innbetalingene er godkjent. Kontroller og godkjenn innbetalingene før du sender betalingspåminnelser.",
    "cmp.pay.none": "Jeg fant ingen åpne fakturaer på innbetalinger som mangler godkjenning.",
    "cmp.pay.no_pay": "Jeg fant ikke disse fakturaene på noen utbetaling som mangler godkjenning.",
    "cmp.pay.stale": "Disse fakturaene har ikke noe ubetalt beløp (faktura – dokument): {rows}. Kontroller før du godkjenner. En allerede betalt faktura vil ellers bli overbetalt.",
    "cmp.pay.age": "Alder på innbetalingene i dager: {days}. Eldre enn 30 dager: {old}.",
    "cmp.pay.draft_age": "Alder på utkastene til utbetaling i dager: {days}. Eldre enn 30 dager: {old}.",
    "cmp.pay.order_age": "Alder på de bestilte utbetalingene i dager: {days}. Eldre enn 30 dager: {old}.",
    "cmp.pay.advance": "Forskuddsrader uten faktura, utelatt fra opptellingen: {n} ({amount}).",
    "cmp.pay.account": "Rader uten faktura, utelatt fra opptellingen: {n}.",
    "cmp.ein.title": "Mottatte e-fakturaer som ennå ikke er registrert som leverandørfakturaer",
    "cmp.ein.question": "Hvilke mottatte e-fakturaer fra leverandører venter på behandling eller kom inn to ganger?",
    "cmp.ein.spec.supplier": "Leverandørkode eller del av navnet",
    "cmp.ein.spec.since": "Tidligste fakturadato",
    "cmp.ein.bad": "Angi leverandørkode eller navn. Bruk formatet YYYY-MM-DD for fakturadatoen.",
    "cmp.ein.date": "Fakturadato",
    "cmp.ein.supplier": "Leverandør",
    "cmp.ein.number": "Leverandørens fakturanummer",
    "cmp.ein.total": "Sum",
    "cmp.ein.currency": "Valuta",
    "cmp.ein.due": "Forfallsdato",
    "cmp.ein.state": "Status",
    "cmp.ein.empty": "Bedriften har ingen e-fakturaer fra leverandører i Books.",
    "cmp.ein.none": "Jeg fant ingen e-fakturaer fra leverandører som venter på behandling i dette utvalget.",
    "cmp.ein.link": "koblingen stemmer ikke",
    "cmp.ein.waiting": "venter på behandling",
    "cmp.ein.twice": "mottatt to ganger",
    "cmp.ein.copies": "kopier: {n}",
    "cmp.ein.credit": "kreditnota",
    "cmp.ein.summary": "Venter på behandling: {invoices} ({records}). Totalt: {amount}. Fakturaer mottatt flere ganger: {repeated}.",
    "cmp.ein.credits": "Jeg trakk fra {amount} for {credits}.",
    "cmp.ein.credit_count.one": "{count} kreditnota",
    "cmp.ein.credit_count.few": "{count} kreditnotaer",
    "cmp.ein.credit_count.many": "{count} kreditnotaer",
    "cmp.ein.late": "Forfalt: {n}. Den eldste fakturaen er datert {day}. Alder i dager: {days}.",
    "cmp.ein.manual": "Allerede registrert manuelt (leverandørfakturanumre i parentes): {numbers}. Books merker ikke e-fakturaen som behandlet.",
    "cmp.ein.bad_links": "Merket som behandlet, men koblingen stemmer ikke ({n}): {numbers}. Kontroller i Books.",
    "cmp.ein.handled": "Allerede behandlet ({n}): {numbers}.",
    "cmp.ein.rejected": "Books har merket disse som avvist ({n}): {numbers}.",
    "cmp.ein.others": "Samme fakturanummer hos en annen leverandør: {numbers}.",
    "cmp.ein.unmatched": "Nummeret finnes på en leverandørfaktura, men jeg kunne ikke bekrefte at leverandøren er den samme ({n}): {numbers}. Kontroller i Books.",
    "cmp.ein.unchecked": "Jeg kan ikke kontrollere disse fakturanumrene: {numbers}.",
    "cmp.ein.blank": "Jeg utelot tomme poster uten leverandør, fakturanummer eller beløp: {n}.",
    "cmp.pay.pay.one": "{count} utbetaling",
    "cmp.pay.pay.few": "{count} utbetalinger",
    "cmp.pay.pay.many": "{count} utbetalinger",
    "cmp.pay.rec.one": "{count} innbetaling",
    "cmp.pay.rec.few": "{count} innbetalinger",
    "cmp.pay.rec.many": "{count} innbetalinger",
    "cmp.pay.receipts_doc.one": "{count} ikke godkjent innbetaling",
    "cmp.pay.receipts_doc.few": "{count} ikke godkjente innbetalinger",
    "cmp.pay.receipts_doc.many": "{count} ikke godkjente innbetalinger",
    "cmp.pay.drafts_doc.one": "{count} utkast til utbetaling",
    "cmp.pay.drafts_doc.few": "{count} utkast til utbetaling",
    "cmp.pay.drafts_doc.many": "{count} utkast til utbetaling",
    "cmp.ein.invoices.one": "{count} faktura fra en leverandør",
    "cmp.ein.invoices.few": "{count} fakturaer fra leverandører",
    "cmp.ein.invoices.many": "{count} fakturaer fra leverandører",
    "cmp.ein.records.one": "{count} post",
    "cmp.ein.records.few": "{count} poster",
    "cmp.ein.records.many": "{count} poster",
    "cmp.ledger.title": "Avstemming av reskontro mot konto",
    "cmp.ledger.side": "Reskontro",
    "cmp.ledger.customers": "Kundereskontro",
    "cmp.ledger.suppliers": "Leverandørreskontro",
    "cmp.ledger.account": "Reskontrokonto",
    "cmp.ledger.cause": "Årsak",
    "cmp.ledger.document": "Dokument",
    "cmp.ledger.date": "Dato",
    "cmp.ledger.contact": "Kontakt",
    "cmp.ledger.name": "Navn",
    "cmp.ledger.normal": "Normalt?",
    "cmp.ledger.on_account": "På konto",
    "cmp.ledger.in_ledger": "I reskontroen",
    "cmp.ledger.difference": "Differanse",
    "cmp.ledger.yes": "ja",
    "cmp.ledger.can_be": "kan være",
    "cmp.ledger.no": "nei",
    "cmp.ledger.not_known": "ukjent",
    "cmp.ledger.action": "Hva du bør gjøre",
    "cmp.ledger.bad_side": "Velg customers eller suppliers for side.",
    "cmp.ledger.bad_account": "Angi én kontokode.",
    "cmp.ledger.bad_date": "Angi dagens dato eller en tidligere dato i formatet YYYY-MM-DD.",
    "cmp.ledger.no_report": "Balansen er ikke tilgjengelig i denne rapportkatalogen.",
    "cmp.ledger.invalid": "Beløpet fra Books kunne ikke leses.",
    "cmp.ledger.no_account": "Angi én reskontrokonto. Jeg fant ingen konto i innstillingene eller på fakturaene.",
    "cmp.ledger.sign": "Bilagene ga ikke nok informasjon til å bekrefte fortegnet på gjelden. Sammenligningen bruker fortegnet i balansen.",
    "cmp.ledger.absent": "Reskontrokontoen ({codes}) manglet i balansen. Kontroller balansedefinisjonen.",
    "cmp.ledger.calendar": "Regnskapsåret var ikke tilgjengelig. Sammenligningen bruker kalenderåret.",
    "cmp.ledger.whole": "Kontosaldoen gjelder bare den angitte kontoen. Reskontrosaldoen gjelder hele reskontroen.",
    "cmp.ledger.fallback": "Jeg fant ingen reskontrokontoer i innstillingene. Sammenligningen bruker kontoene på fakturaene.",
    "cmp.ledger.changed": "Antall bilag endret seg også under den andre kontrollen. Kjør sammenligningen på nytt.",
    "cmp.ledger.count_limit": "Antall bilag nådde lesegrensen. Nye posteringer kan ha gått ubemerket hen.",
    "cmp.ledger.limit": "Selv den siste måneden hadde flere poster enn det var mulig å lese. Dokumentene ble ikke sammenlignet. Bare totalene vises.",
    "cmp.ledger.shorter": "Hele perioden hadde flere poster enn det var mulig å lese. Dokumentene ble sammenlignet fra og med {start}.",
    "cmp.ledger.unread": "Sammenligningen er ufullstendig fordi Books ikke returnerte alle dokumentene.",
    "cmp.ledger.no_years": "Books oppga ikke regnskapsårene. Derfor kan jeg ikke sammenligne på en tidligere dato. Be om en sammenligning for i dag.",
    "cmp.ledger.earlier": "Det var for mange bilag fra tidligere i året til å lese alle. Summen av betalinger uten faktura kan være ufullstendig.",
    "cmp.ledger.unknown": "Verdien av senere poster kunne ikke beregnes. Reskontrosaldoen og differansen på denne datoen er ukjente.",
    "cmp.ledger.currency": "Kursdifferanser, omvurderinger, avskrivninger av fordringer og gjeld og beløp i den andre basisvalutaen kan vises som bilag eller forbli uforklart.",
    "cmp.ledger.equal": "Per {day} er saldoen på konto {account} ({name}) lik summen av åpne fakturaer. Begge er på {account_total}.",
    "cmp.ledger.summary": "Saldo på konto {account} ({name}) per {day}: {account_total}. Åpne fakturaer i alt: {open_invoices}. Differanse: {difference}. Funnet i dokumentene: {found_in_documents}. Midlertidig differanse som ikke trenger å rettes: {normal_timing}. Vi vet hvor differansen oppsto, men ikke hvorfor: {cause_unknown}. Ikke funnet: {not_located}.",
    "cmp.ledger.timing": "Ingenting trenger å rettes. Differansen er midlertidig.",
    "cmp.ledger.only_prepayments": "Ingenting trenger å rettes. Differansen skyldes bare forskuddsbetalinger eller betalinger uten faktura.",
    "cmp.ledger.report_difference": "Reskontrorapporten trekker forskuddsbetalinger og betalinger uten faktura fra summen av åpne fakturaer.",
    "cmp.ledger.account_line": "Saldo på konto {code} ({name}): {amount}. Åpne fakturaer i alt: {opened}. Differanse: {difference}.",
    "cmp.ledger.sales_report": "Kundereskontro",
    "cmp.ledger.purchase_report": "Leverandørreskontro",
    "cmp.ledger.report": "Ubrukte forskudd: {prepayments}, betalinger uten faktura: {on_account}. Totalt i rapporten {report}: {report_total}.",
    "cmp.ledger.no_prepayments": "Ubrukte forskudd kunne ikke leses. Totalen i rapporten {report} er ukjent.",
    "cmp.ledger.dated": "For en tidligere dato er rapportens totalsum her et anslag. Forskudd brukt senere, kreditnotaer og valutakurser kan endre summen.",
    "cmp.ledger.ai": "Til KI: Saldoen mangler bilag. Ikke let etter årsaken i andre rapporter.",
    "cmp.ledger.sales_credit": "Kreditnota til kunde",
    "cmp.ledger.purchase_credit": "Kreditnota fra leverandør",
    "cmp.ledger.201": "Salgsfaktura",
    "cmp.ledger.202": "Innbetaling",
    "cmp.ledger.203": "Leverandørfaktura",
    "cmp.ledger.204": "Utbetaling til leverandør",
    "cmp.ledger.FBVc": "Inngående saldo",
    "cmp.ledger.journal": "Bilag",
    "cmp.ledger.other": "Dokument",
    "cmp.ledger.journal_no_contact": "Bilag på kontoen uten kontakt",
    "cmp.ledger.journal_no_invoice": "Bilag med kontakt, men uten faktura",
    "cmp.ledger.payment_ordered": "Utbetaling til leverandør er bestilt, men ikke godkjent",
    "cmp.ledger.other_account": "Fakturaen er bokført på en annen konto",
    "cmp.ledger.changed_transaction": "Bilaget avviker fra dokumentet",
    "cmp.ledger.no_transaction": "Det godkjente dokumentet mangler trolig bilag",
    "cmp.ledger.different_dates": "Ulike datoer",
    "cmp.ledger.credit_missing_invoice": "Kreditnotaen viser til en faktura som ikke finnes",
    "cmp.ledger.credit_unconfirmed_invoice": "Kreditnotaen viser til en faktura som ikke er godkjent",
    "cmp.ledger.credit_other_contact": "Kreditnotaen gjelder en annen kundes faktura",
    "cmp.ledger.opening": "Postering av inngående saldo",
    "cmp.ledger.balance_without_transaction": "I balansen uten bilag",
    "cmp.ledger.before_window": "Før {date}",
    "cmp.ledger.prepayment": "På kontoen er det en innbetalingsrad uten faktura (forskudd)",
    "cmp.ledger.other_document": "Bilaget kommer trolig fra en annen type dokument",
    "cmp.ledger.no_effect": "Posteringen mangler trolig en tilsvarende post i reskontroen",
    "cmp.ledger.supplier_prepayment": "På kontoen er det en utbetalingsrad uten faktura (forskudd)",
    "cmp.ledger.supplier_credit": "Kreditnotaen gjelder en annen leverandørs faktura",
    "cmp.ledger.do.journal_no_contact": "Hvis bilaget gjelder en faktura, registrer en innbetaling eller kreditnota i stedet og reverser bilaget (Regnskap > Bilag).",
    "cmp.ledger.do.supplier_journal_no_contact": "Hvis bilaget gjelder en faktura, registrer en utbetaling eller kreditnota i stedet og reverser bilaget (Regnskap > Bilag).",
    "cmp.ledger.do.journal_no_invoice": "Rapporten Kundereskontro viser beløpet som en innbetaling uten faktura. Hvis det var meningen, la det stå.",
    "cmp.ledger.do.supplier_journal_no_invoice": "Rapporten Leverandørreskontro viser beløpet som en utbetaling uten faktura. Hvis det var meningen, la det stå.",
    "cmp.ledger.do.payment_ordered": "Når banken har betalt, huk av for OK på utbetalingen (Leverandør > Utbetaling).",
    "cmp.ledger.do.other_account": "Hvis du ikke mente å bruke konto {other_account}, krediter fakturaen og lag en ny.",
    "cmp.ledger.do.changed_transaction": "Åpne bilaget for dokumentet og kontroller hvilket beløp som er riktig ({posted} på bilaget, {document} på dokumentet).",
    "cmp.ledger.do.no_transaction": "Hvis dokumentet ikke er en faktura i inngående saldo datert før startdatoen i Forsystem, opprett bilaget med vedlikeholdsfunksjonen Lag hovedboksbilag.",
    "cmp.ledger.do.different_dates": "Differansen finnes bare i tiden mellom dokumentdatoen og bilagsdatoen. Hvis det var meningen, trenger du ikke rette noe.",
    "cmp.ledger.do.credit_missing_invoice": "Se på kreditnotaen og kontroller nummeret på fakturaen som krediteres ({invoice}). Rett nummeret med en ny kreditnota.",
    "cmp.ledger.do.credit_unconfirmed_invoice": "Godkjenn faktura {invoice} eller rett kreditnotaen.",
    "cmp.ledger.do.credit_other_contact": "Totalsummen er riktig, men saldoene til de to kundene er feil. Rett dem bare hvis dette ikke var meningen.",
    "cmp.ledger.do.supplier_credit_other_contact": "Totalsummen er riktig, men saldoene til de to leverandørene er feil. Rett dem bare hvis dette ikke var meningen.",
    "cmp.ledger.do.opening": "Sammenlign inngående saldo på kontoen (Regnskap > Innstillinger > Inngående saldo) med de åpne fakturaene som ble registrert ved oppstart.",
    "cmp.ledger.do.balance_without_transaction": "Årsaken kan ikke leses her. Kontakt brukerstøtten for Books.",
    "cmp.ledger.do.before_window": "Be om samme sammenligning for {previous} for å se dokumentene fra det året.",
    "cmp.ledger.do.prepayment": "Ingenting trenger å rettes. Differansen består til forskuddet knyttes til en faktura.",
    "cmp.ledger.do.other_document": "Åpne bilaget og se hvilket dokument det kommer fra.",
    "cmp.column.measure": "Nøkkeltall",
    "cmp.excel.month": "Måned",
    "cmp.month.title": "Månedsoversikt",
    "cmp.month.question": "Hvordan gikk det forrige måned? Hvordan går det med bedriften denne måneden? En oversikt for eieren.",
    "cmp.month.setting": "Måned i formatet YYYY-MM (som standard siste avsluttede måned)",
    "cmp.month.invalid": "Angi en måned i formatet YYYY-MM. Det må finnes et foregående år å sammenligne med.",
    "cmp.month.future": "Velg inneværende måned eller en tidligere måned.",
    "cmp.month.no_sum": "Nøkkeltallene har ulike enheter og kan ikke summeres.",
    "cmp.month.no_group": "Nøkkeltallene har ulike enheter og kan ikke grupperes.",
    "cmp.month.warning": "Denne tabellen er ikke et resultatregnskap. Du kan ikke trekke leverandørfakturaene fra salget.",
    "cmp.month.unfinished": "Til og med {end}. Sammenlignet med periodene {before_start}–{before} og {last_start}–{last}.",
    "cmp.month.change": "Endring viser forskjellen mellom {month} og samme måned i fjor.",
    "cmp.month.points": "Endringen i dekningsgrad er oppgitt i prosentpoeng.",
    "cmp.month.sales": "Salg uten MVA",
    "cmp.month.customers": "Kunder som er fakturert",
    "cmp.month.margin": "Dekningsgrad %",
    "cmp.month.undefined": "Dekningsgraden kan ikke beregnes fordi nettosalget var null eller negativt i alle tre periodene.",
    "cmp.month.purchases": "Leverandørfakturaer uten MVA (varer og kostnader)",
    "cmp.month.now": "Nå",
    "cmp.month.as_of": "Saldoene gjelder nå, ikke ved månedsslutt.",
    "cmp.month.ar": "Kundefordringer",
    "cmp.month.ar_overdue": "Forfalte kundefordringer",
    "cmp.month.ap": "Leverandørgjeld",
    "cmp.month.ap_overdue": "Forfalt leverandørgjeld",
    "cmp.month.money": "Penger i bank og kasse",
    "cmp.month.accounts": "Saldoen er hentet fra regnskapet og omfatter kontoene {accounts}. Inn- og utbetalinger som ennå ikke er registrert, er ikke med.",
    "cmp.month.no_balance": "Books oppga ingen saldo for {accounts}. Vanligvis er det ikke bokført noe der.",
    "cmp.month.stock": "Lagerverdi",
    "cmp.month.base": "Basisvaluta",
    "cmp.month.no_cost": "Dekningsbidrag og dekningsgrad er utelatt fordi ingen fakturaer eller kreditnotaer hadde kostpris.",
    "cmp.month.blank_cost": "Feltene for dekningsbidrag og dekningsgrad er tomme for {months} fordi kostpriser mangler.",
    "cmp.month.partial_cost.one": "{month} ({count} av {total} fakturaer mangler kostnad, netto {net})",
    "cmp.month.partial_cost.few": "{month} ({count} av {total} fakturaer mangler kostnad, netto {net})",
    "cmp.month.partial_cost.many": "{month} ({count} av {total} fakturaer mangler kostnad, netto {net})",
    "cmp.month.no_field": "Dekningsbidrag og dekningsgrad er ikke tilgjengelige fordi Books ikke kunne kontrollere fakturaens dekningsbidrag (TotGP).",
    "cmp.month.draft_rate": "Nettobeløpet for leverandørfakturaer som ikke er godkjent, er ukjent fordi en valutakurs mangler.",
    "cmp.month.zero": "{part}: Verdien var null, så raden er utelatt.",
    "cmp.month.skip": "{part} er utelatt. {why}",
    "cmp.month.timeout": "Det var ikke tid til å fullføre denne delen.",
    "cmp.month.access": "Denne brukeren har ikke tilgang.",
    "cmp.month.unavailable": "Books returnerte ikke et brukbart resultat.",
    "cmp.month.fields": "Books kunne ikke kontrollere de nødvendige feltene.",
    "cmp.month.report": "Denne brukeren kan ikke kjøre rapporten.",
    "cmp.month.sales_count": "Salget i {month} omfattet {invoices} og {credits}{customers}.",
    "cmp.month.purchase_count": "Leverandørfakturaer for {month} vises uten MVA. Godkjente fakturaer er tatt med etter bokføringsdato. {drafts}",
    "cmp.month.next": "Se MCP/sales-by-month for salg per kunde eller artikkel. Se MCP/purchases-by-month for innkjøp per leverandør. NL/profit-loss viser månedens resultat. Sjekk ARVc etter forfallsdato for å se hvem som er på etterskudd.",
    "cmp.month.invoices.one": "{count} faktura",
    "cmp.month.invoices.few": "{count} fakturaer",
    "cmp.month.invoices.many": "{count} fakturaer",
    "cmp.month.credits.one": "{count} kreditnota",
    "cmp.month.credits.few": "{count} kreditnotaer",
    "cmp.month.credits.many": "{count} kreditnotaer",
    "cmp.month.clients.one": " til {count} kunde",
    "cmp.month.clients.few": " til {count} kunder",
    "cmp.month.clients.many": " til {count} kunder",
    "cmp.gp.title": "Dekningsbidrag per måned",
    "cmp.gp.question": "Sammenlign dekningsbidrag og dekningsgrad med fjorårets tall per måned, kunde, artikkelgruppe, artikkel eller selger.",
    "cmp.column.gp_cost": "Kostnad",
    "cmp.column.profit": "Dekningsbidrag",
    "cmp.column.margin": "Dekningsgrad %",
    "cmp.column.last_profit": "Dekningsbidrag i fjor",
    "cmp.column.last_margin": "Dekningsgrad % i fjor",
    "cmp.column.profit_change": "Endring i dekningsbidrag",
    "cmp.month.negative": "Endring % står tom hvis fjorårets verdi var negativ.",
    "cmp.gp.no_sum": "Prosenter kan ikke summeres.",
    "cmp.gp.unverified": "Books returnerte verken feltliste eller verdier for {field}. Jeg kan ikke avgjøre om dekningsbidraget er null eller om feltet er utilgjengelig.",
    "cmp.gp.basis": "Kostnaden bygger på kostprisen som gjaldt på artikkelkortet på fakturadatoen. Lagerkostnaden i regnskapet (FIFO) brukes ikke. For å få samme tall i Books-rapporten Dekningsbidrag fakturaer velger du bare godkjente dokumenter. Ta med vanlige fakturaer, kontantfakturaer og kreditnotaer. Velg Kostpris som kostnadsgrunnlag.",
    "cmp.gp.cost": "Frakt og rader uten artikkel inngår i salget uten å øke dekningsbidraget. Derfor senker de dekningsgraden. En artikkel uten kostpris vises med 100 % dekningsgrad.",
    "cmp.gp.summary.one": "{count} faktura i perioden er utelatt fordi den ikke er godkjent. Beløp uten MVA: {net}.",
    "cmp.gp.summary.few": "{count} fakturaer i perioden er utelatt fordi de ikke er godkjent. Samlet beløp uten MVA: {net}.",
    "cmp.gp.summary.many": "{count} fakturaer i perioden er utelatt fordi de ikke er godkjent. Samlet beløp uten MVA: {net}.",
    "cmp.gp.shared": "Når denne selgeren deler et salg med andre, regnes hele salget med.",
    "cmp.gp.no_cost.single": "1 av 1 faktura mangler kostnad. Beløp uten MVA: {net}.",
    "cmp.gp.no_cost.one": "{count} av {total} fakturaer mangler kostnad. Beløp uten MVA: {net}.",
    "cmp.gp.no_cost.few": "{count} av {total} fakturaer mangler kostnad. Samlet beløp uten MVA: {net}.",
    "cmp.gp.no_cost.many": "{count} av {total} fakturaer mangler kostnad. Samlet beløp uten MVA: {net}.",
    "cmp.gp.all_no_cost": "Dekningsgraden kan ikke vurderes.",
    "cmp.gp.missing.one": "I denne perioden mangler {count} rad kostpris. Salget uten MVA på raden er {net}.",
    "cmp.gp.missing.few": "I denne perioden mangler {count} rader kostpris. Samlet salg uten MVA på disse radene er {net}.",
    "cmp.gp.missing.many": "I denne perioden mangler {count} rader kostpris. Samlet salg uten MVA på disse radene er {net}.",
    "cmp.gp.split": "En strukturartikkel som er delt opp i komponenter, vises med 100 % dekningsgrad. Kostnaden vises som negativt dekningsbidrag på komponentradene. Les disse radene samlet.",
    "cmp.gp.fifo": "FIFO-kostnad per faktura (valget \"Queued Cost\"). Når utleveransen og fakturaen faller i ulike måneder, avviker månedens kostnad fra beløpet på kostnadskontoen. For perioden {start}–{end} kjører du run_report(id=\"SL/gp-invoices\", spec) for én måned om gangen. Start med sStartDate={start}, sEndDate={first_end}, flags[11]=1, flags[1]=0, flags[5]=1. For tjenester og fakturaer for varer som ennå ikke er levert, viser rapporten 100 % dekningsgrad.",
    "balance.account": "Konto",
    "balance.balance": "Saldo",
    "balance.names": "Navn",
    "balance.payment_modes": "Betalingsmåter",
    "books.ivvc.invtype.3": "Kreditnota",
    "cmp.sales.title": "Salg per måned",
    "cmp.purchases.title": "Innkjøp per måned",
    "cmp.stock.title": "Artikler på lager uten salg",
    "cmp.orders.title": "Åpne salgsordrer og lagerbeholdning",
    "cmp.prices.title": "Prislistepriser under kostpris",
    "cmp.customers.title": "Kunder uten fakturaer",
    "cmp.column.item": "Artikkel",
    "cmp.column.name": "Navn",
    "cmp.column.unit": "Enhet",
    "cmp.column.stock": "På lager",
    "cmp.column.value": "Verdi",
    "cmp.column.closed": "Lukket",
    "cmp.column.month": "Måned",
    "cmp.column.sales": "Salg",
    "cmp.column.purchases": "Innkjøp",
    "cmp.column.code": "Kode",
    "cmp.column.total": "Totalt",
    "cmp.column.last_month": "Samme måned i fjor",
    "cmp.column.last_period": "Samme periode i fjor",
    "cmp.column.change": "Endring",
    "cmp.column.change_percent": "Endring %",
    "cmp.column.deliver": "Til levering",
    "cmp.column.unconfirmed": "Herav på ikke godkjente salgsordrer",
    "cmp.column.short": "Mangler nå",
    "cmp.column.on_order": "På innkjøpsordrer",
    "cmp.column.planned": "Herav på ikke godkjente innkjøpsordrer",
    "cmp.column.buy": "Må kjøpes inn",
    "cmp.column.orders": "Ordrer med manko",
    "cmp.column.warehouse": "Lagersted",
    "cmp.column.free": "Ledig på andre lagersteder",
    "cmp.column.price_list": "Prisliste",
    "cmp.column.customer": "Kunde",
    "cmp.column.price": "Pris",
    "cmp.column.cost": "Kostpris",
    "cmp.column.difference": "Differanse",
    "cmp.column.includes_vat": "Inkluderer prisen MVA?",
    "cmp.column.customer_name": "Navn",
    "cmp.column.created": "Opprettet",
    "cmp.column.unconfirmed_invoice": "Ikke godkjent faktura",
    "cmp.yes": "ja",
    "cmp.no": "nei",
    "cmp.no_item": "(uten artikkel)",
    "cmp.none": "(ingen)",
    "cmp.spec.per_warehouse": "Sett per_warehouse til yes eller no.",
    "cmp.spec.warehouse": "Angi koden for ett lagersted.",
    "cmp.spec.date": "Angi {name} i formatet YYYY-MM-DD.",
    "cmp.spec.invalid": "Ugyldig dato i feltet {name}.",
    "cmp.spec.order": "Datoen i sStartDate kan ikke være senere enn datoen i sEndDate.",
    "cmp.spec.months": "Velg høyst 12 kalendermåneder.",
    "cmp.spec.by": "Velg en av disse verdiene for by: {choices}.",
    "cmp.spec.previous": "Sett previous_year til yes eller no.",
    "cmp.spec.year": "Det finnes ikke noe foregående år for denne startdatoen.",
    "cmp.purchases.spec.date": "Angi {name} i formatet YYYY-MM-DD.",
    "cmp.purchases.spec.invalid": "Ugyldig dato i feltet {name}.",
    "cmp.purchases.spec.order": "Datoen i sStartDate kan ikke være senere enn datoen i sEndDate.",
    "cmp.purchases.spec.months": "Velg høyst 12 kalendermåneder.",
    "cmp.purchases.spec.by": "Velg en av disse verdiene for by: {choices}.",
    "cmp.purchases.spec.previous": "Sett previous_year til yes eller no.",
    "cmp.purchases.spec.year": "Det finnes ikke noe foregående år for denne startdatoen.",
    "cmp.advice.omit": "Utelat fjoråret (previous_year: no).",
    "cmp.advice.shorten_or_omit": "Velg en kortere periode eller utelat fjoråret (previous_year: no).",
    "cmp.advice.shorten": "Velg en kortere periode.",
    "cmp.advice.month": "Sammenlign per måned (by: month).",
    "cmp.advice.item": "Velg én artikkel (f1).",
    "cmp.advice.price_list": "Velg én prisliste (f1).",
    "cmp.limit.lines.one": "Registeret {reg}{at} har flere enn {count} linje. Ikke gjenta forespørselen.",
    "cmp.limit.lines.few": "Registeret {reg}{at} har flere enn {count} linjer. Ikke gjenta forespørselen.",
    "cmp.limit.lines.many": "Registeret {reg}{at} har flere enn {count} linjer. Ikke gjenta forespørselen.",
    "cmp.limit.records.one": "Registeret {reg}{at} har flere enn {count} post. Ikke gjenta forespørselen.",
    "cmp.limit.records.few": "Registeret {reg}{at} har flere enn {count} poster. Ikke gjenta forespørselen.",
    "cmp.limit.records.many": "Registeret {reg}{at} har flere enn {count} poster. Ikke gjenta forespørselen.",
    "cmp.timeout": "Tiden løp ut under lesing av registeret {reg}. Det er for mye data til ett svar.",
    "cmp.slow": "Books svarte for sent denne gangen. Prøv én gang til senere.",
    "cmp.incomplete.one": "Lesingen av registeret {reg} ble avbrutt{at}. {count} post ble lest.",
    "cmp.incomplete.few": "Lesingen av registeret {reg} ble avbrutt{at}. {count} poster ble lest.",
    "cmp.incomplete.many": "Lesingen av registeret {reg} ble avbrutt{at}. {count} poster ble lest.",
    "cmp.no_rows": "Ingen rader samsvarer med filteret.",
    "cmp.groups.one": "Viser {count} av {total}. Avgrens utvalget for å se flere.",
    "cmp.groups.few": "Viser {count} av {total}. Avgrens utvalget for å se flere.",
    "cmp.groups.many": "Viser {count} av {total}. Avgrens utvalget for å se flere.",
    "cmp.groups.total.one": "{count} gruppe",
    "cmp.groups.total.few": "{count} grupper",
    "cmp.groups.total.many": "{count} grupper",
    "cmp.budget.one": "Viser {count} av {total}. KI-programmet kan ta imot omtrent {limit} per svar. Flere rader får ikke plass i ett svar. Summer og grupper omfatter alle radene som samsvarer med filteret. Avgrens utvalget med where eller select for å se resten.",
    "cmp.budget.few": "Viser {count} av {total}. KI-programmet kan ta imot omtrent {limit} per svar. Flere rader får ikke plass i ett svar. Summer og grupper omfatter alle radene som samsvarer med filteret. Avgrens utvalget med where eller select for å se resten.",
    "cmp.budget.many": "Viser {count} av {total}. KI-programmet kan ta imot omtrent {limit} per svar. Flere rader får ikke plass i ett svar. Summer og grupper omfatter alle radene som samsvarer med filteret. Avgrens utvalget med where eller select for å se resten.",
    "cmp.budget.limit.one": "{count} tegn",
    "cmp.budget.limit.few": "{count} tegn",
    "cmp.budget.limit.many": "{count} tegn",
    "cmp.budget.total.one": "{count} rad som samsvarer med filteret",
    "cmp.budget.total.few": "{count} rader som samsvarer med filteret",
    "cmp.budget.total.many": "{count} rader som samsvarer med filteret",
    "cmp.stock.unavailable": "Lagerlisten var ikke tilgjengelig. Bare antall vises, uten lagerverdi.",
    "cmp.stock.unknown.one": "Lagerverdien er ukjent for {count} artikkel og er derfor utelatt fra totalsummen.",
    "cmp.stock.unknown.few": "Lagerverdien er ukjent for {count} artikler og er derfor utelatt fra totalsummen.",
    "cmp.stock.unknown.many": "Lagerverdien er ukjent for {count} artikler og er derfor utelatt fra totalsummen.",
    "cmp.stock.empty": "Ingen artikler med positiv beholdning var uten salg i perioden.",
    "cmp.stock.current": "Antall og lagerverdi viser beholdningen akkurat nå.",
    "cmp.stock.currency": "Basisvalutaen er {currency}.",
    "cmp.stock.excluded.one": "Lukkede artikler er også med. Utelatt: {count} artikkel med negativ beholdning og {sold}.",
    "cmp.stock.excluded.few": "Lukkede artikler er også med. Utelatt: {count} artikler med negativ beholdning og {sold}.",
    "cmp.stock.excluded.many": "Lukkede artikler er også med. Utelatt: {count} artikler med negativ beholdning og {sold}.",
    "cmp.stock.sold.one": "{count} solgt artikkel",
    "cmp.stock.sold.few": "{count} solgte artikler",
    "cmp.stock.sold.many": "{count} solgte artikler",
    "cmp.stock.sale": "Et positivt antall på en godkjent, gyldig faktura i perioden regnes som salg. En kreditnota teller ikke som salg og opphever heller ikke et tidligere salg.",
    "cmp.sales.cutoff": "Perioden er ikke avsluttet. Salget i fjor er bare tatt med til og med {cutoff}.",
    "cmp.purchases.cutoff": "Perioden er ikke avsluttet. Innkjøpene i fjor er bare tatt med til og med {cutoff}.",
    "cmp.sales.empty": "Ingen salg samsvarte med utvalget.",
    "cmp.purchases.empty": "Ingen innkjøp samsvarte med utvalget.",
    "cmp.sales.basis": "Salget vises uten MVA i basisvaluta{label}. Godkjente fakturaer og kontantfakturaer som ikke er annullert, er tatt med etter fakturadato. Kreditnotaer er trukket fra.",
    "cmp.sales.summary.one": "{count} ikke godkjent faktura i perioden er utelatt.",
    "cmp.sales.summary.few": "{count} ikke godkjente fakturaer i perioden er utelatt.",
    "cmp.sales.summary.many": "{count} ikke godkjente fakturaer i perioden er utelatt.",
    "cmp.sales.shared": "Salg som deles av flere selgere, vises på en egen rad med alle selgerkodene.",
    "cmp.purchases.currency": "Beløpene er i basisvaluta ({base}).",
    "cmp.purchases.unknown": "Basisvalutaen er ukjent.",
    "cmp.purchases.basis": "Innkjøpene vises uten MVA. {currency} Godkjente leverandørfakturaer som ikke er annullert, er tatt med etter bokføringsdato. Kreditnotaer er trukket fra.",
    "cmp.purchases.summary.one": "{count} ikke godkjent leverandørfaktura i perioden er utelatt.",
    "cmp.purchases.summary.few": "{count} ikke godkjente leverandørfakturaer i perioden er utelatt.",
    "cmp.purchases.summary.many": "{count} ikke godkjente leverandørfakturaer i perioden er utelatt.",
    "cmp.purchases.excluded": "Mottatte varer som ennå ikke er fakturert, og kostnader uten leverandørfaktura er utelatt.",
    "cmp.purchases.rates": "Beløpene er omregnet når fakturaen har både valuta og valutakurs. Beløp uten kurs er beholdt uendret.",
    "cmp.purchases.missing.one": "{count} leverandørfaktura er utelatt fordi valutakursen mangler.",
    "cmp.purchases.missing.few": "{count} leverandørfakturaer er utelatt fordi valutakursen mangler.",
    "cmp.purchases.missing.many": "{count} leverandørfakturaer er utelatt fordi valutakursen mangler.",
    "cmp.purchases.other.one": "{count} rad av en annen type er utelatt.",
    "cmp.purchases.other.few": "{count} rader av andre typer er utelatt.",
    "cmp.purchases.other.many": "{count} rader av andre typer er utelatt.",
    "cmp.orders.more.one": "{numbers} og {count} til",
    "cmp.orders.more.few": "{numbers} og {count} til",
    "cmp.orders.more.many": "{numbers} og {count} til",
    "cmp.orders.checked.one": "Kontrollerte {count} artikkel på {orders}.",
    "cmp.orders.checked.few": "Kontrollerte {count} artikler på {orders}.",
    "cmp.orders.checked.many": "Kontrollerte {count} artikler på {orders}.",
    "cmp.orders.open.one": "{count} åpen salgsordre",
    "cmp.orders.open.few": "{count} åpne salgsordrer",
    "cmp.orders.open.many": "{count} åpne salgsordrer",
    "cmp.orders.covered": "Beholdningen dekker alle åpne salgsordrer.",
    "cmp.orders.covered_item": "Det er nok av artikkel {code} til alle åpne salgsordrer.",
    "cmp.orders.covered_warehouse": "Ingen åpen salgsordre mangler varer på lagersted {warehouse}.",
    "cmp.orders.covered_both": "Ingen åpen salgsordre mangler artikkel {code} på lagersted {warehouse}.",
    "cmp.orders.enough.one": "Utelatt: {count} artikkel med tilstrekkelig beholdning og {excluded}.",
    "cmp.orders.enough.few": "Utelatt: {count} artikler med tilstrekkelig beholdning og {excluded}.",
    "cmp.orders.enough.many": "Utelatt: {count} artikler med tilstrekkelig beholdning og {excluded}.",
    "cmp.orders.enough_split.one": "Utelatt: {count} kombinasjon av artikkel og lagersted med tilstrekkelig beholdning og {excluded}.",
    "cmp.orders.enough_split.few": "Utelatt: {count} kombinasjoner av artikkel og lagersted med tilstrekkelig beholdning og {excluded}.",
    "cmp.orders.enough_split.many": "Utelatt: {count} kombinasjoner av artikkel og lagersted med tilstrekkelig beholdning og {excluded}.",
    "cmp.orders.excluded.one": "{count} artikkel som ikke lagerføres",
    "cmp.orders.excluded.few": "{count} artikler som ikke lagerføres",
    "cmp.orders.excluded.many": "{count} artikler som ikke lagerføres",
    "cmp.orders.priority": "Ikke godkjente salgsordrer er også med. Varene fordeles først til den eldste ordren. Antall som gjenstår å motta på åpne innkjøpsordrer, er trukket fra innkjøpsbehovet.",
    "cmp.orders.main.one": "Hovedlagersted {main} ble brukt for {count} salgsordrelinje og {purchases} uten angitt lagersted.",
    "cmp.orders.main.few": "Hovedlagersted {main} ble brukt for {count} salgsordrelinjer og {purchases} uten angitt lagersted.",
    "cmp.orders.main.many": "Hovedlagersted {main} ble brukt for {count} salgsordrelinjer og {purchases} uten angitt lagersted.",
    "cmp.orders.no_main.one": "Det er ikke angitt noe hovedlagersted. {count} salgsordrelinje og {purchases} mangler lagersted. Beholdningen er satt til null i beregningen for disse linjene.",
    "cmp.orders.no_main.few": "Det er ikke angitt noe hovedlagersted. {count} salgsordrelinjer og {purchases} mangler lagersted. Beholdningen er satt til null i beregningen for disse linjene.",
    "cmp.orders.no_main.many": "Det er ikke angitt noe hovedlagersted. {count} salgsordrelinjer og {purchases} mangler lagersted. Beholdningen er satt til null i beregningen for disse linjene.",
    "cmp.orders.purchase_lines.one": "{count} innkjøpsordrelinje",
    "cmp.orders.purchase_lines.few": "{count} innkjøpsordrelinjer",
    "cmp.orders.purchase_lines.many": "{count} innkjøpsordrelinjer",
    "cmp.orders.move": "En overføring fra et annet lagersted kan dekke det som mangler.",
    "cmp.orders.no_sum": "Ikke summer ledig beholdning. De samme varene kan stå på flere rader.",
    "cmp.orders.varieties": "Noen ordrelinjer angir en artikkelvariant. Beholdningen omfatter alle variantene av hver artikkel.",
    "cmp.prices.basis": "Prisene, også kundespesifikke priser, er sammenlignet med kostprisen på artikkelkortet.",
    "cmp.prices.excluded": "Utelatte prisrader: {reasons}.",
    "cmp.prices.separator": "; ",
    "cmp.prices.higher.one": "{count} (prisen er lik eller høyere enn kostprisen)",
    "cmp.prices.higher.few": "{count} (prisen er lik eller høyere enn kostprisen)",
    "cmp.prices.higher.many": "{count} (prisen er lik eller høyere enn kostprisen)",
    "cmp.prices.zero.one": "{count} (prisen mangler, er null eller er negativ)",
    "cmp.prices.zero.few": "{count} (prisen mangler, er null eller er negativ)",
    "cmp.prices.zero.many": "{count} (prisen mangler, er null eller er negativ)",
    "cmp.prices.cost.one": "{count} (artikkelen mangler kostpris)",
    "cmp.prices.cost.few": "{count} (artikkelen mangler kostpris)",
    "cmp.prices.cost.many": "{count} (artikkelen mangler kostpris)",
    "cmp.prices.inactive.one": "{count} (prislisten er utløpt eller gjelder ikke ennå)",
    "cmp.prices.inactive.few": "{count} (prislisten er utløpt eller gjelder ikke ennå)",
    "cmp.prices.inactive.many": "{count} (prislisten er utløpt eller gjelder ikke ennå)",
    "cmp.prices.unknown.one": "{count} (ukjent prisliste)",
    "cmp.prices.unknown.few": "{count} (ukjent prisliste)",
    "cmp.prices.unknown.many": "{count} (ukjent prisliste)",
    "cmp.prices.vat.one": "{count} pris med MVA ligger ikke under kostpris, men kan gjøre det uten MVA ({names}).",
    "cmp.prices.vat.few": "{count} priser med MVA ligger ikke under kostpris, men kan gjøre det uten MVA ({names}).",
    "cmp.prices.vat.many": "{count} priser med MVA ligger ikke under kostpris, men kan gjøre det uten MVA ({names}).",
    "cmp.prices.foreign.one": "{count} rad i en annen valuta er utelatt ({names}).",
    "cmp.prices.foreign.few": "{count} rader i en annen valuta er utelatt ({names}).",
    "cmp.prices.foreign.many": "{count} rader i en annen valuta er utelatt ({names}).",
    "cmp.prices.no_base.one": "Kunne ikke lese basisvalutaen. {count} rad fra prislister med angitt valuta er utelatt ({names}).",
    "cmp.prices.no_base.few": "Kunne ikke lese basisvalutaen. {count} rader fra prislister med angitt valuta er utelatt ({names}).",
    "cmp.prices.no_base.many": "Kunne ikke lese basisvalutaen. {count} rader fra prislister med angitt valuta er utelatt ({names}).",
    "cmp.prices.empty": "Ingen sammenlignbare priser er lavere enn kostprisen.",
    "cmp.customers.checked.one": "Kontrollerte {count} aktiv kunde.",
    "cmp.customers.checked.few": "Kontrollerte {count} aktive kunder.",
    "cmp.customers.checked.many": "Kontrollerte {count} aktive kunder.",
    "cmp.customers.confirmed.one": "{count} kunde er utelatt fordi kunden har en godkjent, gyldig faktura i perioden.",
    "cmp.customers.confirmed.few": "{count} kunder er utelatt fordi de har en godkjent, gyldig faktura i perioden.",
    "cmp.customers.confirmed.many": "{count} kunder er utelatt fordi de har en godkjent, gyldig faktura i perioden.",
    "cmp.customers.removed.one": "{count} kunde med aktiviteter i perioden er utelatt.",
    "cmp.customers.removed.few": "{count} kunder med aktiviteter i perioden er utelatt.",
    "cmp.customers.removed.many": "{count} kunder med aktiviteter i perioden er utelatt.",
    "cmp.customers.blank.one": "{count} aktivitet manglet kundekode.",
    "cmp.customers.blank.few": "{count} aktiviteter manglet kundekode.",
    "cmp.customers.blank.many": "{count} aktiviteter manglet kundekode.",
    "cmp.customers.empty": "Ingen aktive kunder oppfyller vilkårene.",
    "cmp.customers.listed.one": "Listen har {count} kunde. {unconfirmed}. {none}.",
    "cmp.customers.listed.few": "Listen har {count} kunder. {unconfirmed}. {none}.",
    "cmp.customers.listed.many": "Listen har {count} kunder. {unconfirmed}. {none}.",
    "cmp.customers.unconfirmed.one": "{count} kunde har en ikke godkjent faktura i perioden",
    "cmp.customers.unconfirmed.few": "{count} kunder har en ikke godkjent faktura i perioden",
    "cmp.customers.unconfirmed.many": "{count} kunder har en ikke godkjent faktura i perioden",
    "cmp.customers.none.one": "{count} kunde har ingen fakturaer i perioden",
    "cmp.customers.none.few": "{count} kunder har ingen fakturaer i perioden",
    "cmp.customers.none.many": "{count} kunder har ingen fakturaer i perioden",
    "cmp.excel.by": "Grupper etter",
    "cmp.excel.previous_year": "Sammenlign med fjoråret (standardverdi ja)",
    "cmp.excel.f1": "Én kode for valgt gruppering",
    "cmp.excel.item_code": "Artikkelkode",
    "cmp.excel.price_list": "Prislistekode",
    "cmp.excel.per_warehouse": "Per lagersted (standardverdi nei)",
    "cmp.excel.warehouse": "Kode for ett lagersted (aktiverer per_warehouse)",
    "cmp.excel.activities": "Utelat også kunder med aktiviteter",
    "cmp.excel.supplier": "Leverandør",
    "cmp.excel.item_group": "Artikkelgruppe",
    "cmp.excel.account": "Kostnadskonto",
    "cmp.excel.salesperson": "Selger",
    "column.code": "Kode",
    "column.name": "Navn",
    "column.other": "Annet",
    "excel.(blank)": "(tomt)",
    "excel.Company": "Firma",
    "excel.Currency split": "Etter valuta",
    "excel.Full report footer": "Sluttrader fra hele rapporten",
    "excel.Group by": "Gruppert etter",
    "excel.Match": "Nøyaktig treff",
    "excel.Note": "Merknad",
    "excel.Notice": "Melding",
    "excel.Period": "Periode",
    "excel.Range": "Intervall",
    "excel.Register": "Register",
    "excel.Report": "Rapport",
    "excel.Rows": "Rader",
    "excel.Sort": "Sortert etter",
    "excel.Spec": "Rapportfilter",
    "excel.Time": "Tid",
    "excel.Total": "Totalt",
    "excel.Where": "Filter",
    "excel.base_currency": "Basisvaluta",
    "excel.gdpr": (
        "Hvis du deler personopplysninger med en KI-tjeneste, har du ansvar for å følge "
        "personvernforordningen (GDPR)."
    ),
    "excel.invoices": "Fakturaer",
    "excel.orders": "Salgsordrer",
    "excel.other_currencies": "Andre valutaer",
    "excel.rows": "Rader",
    "excel.serials": "Dokumentnumre",
    "excel.service orders": "Serviceordrer",
    "excel.totals": "Totalsummer",
    "excel.totals_in_base_currency": "Totalsummer i basisvaluta",
    "field.accnumber": "Kontonummer",
    "field.action": "Handling",
    "field.acttype": "Aktivitetstype",
    "field.actvc.contact": "Kontaktperson",
    "field.actvc.cucode": "Kontaktkode",
    "field.actvc.cuname": "Kontaktnavn",
    "field.actvc.okflag": "Utført",
    "field.actvc.transdate": "Aktivitetsdato",
    "field.alternativecode": "Alternativ kode",
    "field.apvc.bookrval": "Utestående beløp i basisvaluta",
    "field.apvc.invoicenr": "Leverandørens fakturanummer",
    "field.apvc.rval": "Utestående beløp",
    "field.apvc.sernr": "Dokumentnummer",
    "field.arcurncycode": "Valuta",
    "field.artcode": "Artikkelkode",
    "field.arvc.bookrval": "Utestående beløp i basisvaluta",
    "field.arvc.invoicenr": "Fakturanummer",
    "field.arvc.rval": "Utestående beløp",
    "field.bankcurncy": "Bankvaluta",
    "field.bankfeeval": "Bankgebyr",
    "field.bankval": "Bankbeløp",
    "field.barcode": "Strekkode",
    "field.basesum4": "Totalt i basisvaluta",
    "field.closed": "Lukket",
    "field.code": "Kode",
    "field.comment": "Kommentar",
    "field.contact_name": "Kontaktnavn",
    "field.credinv": "Faktura som krediteres",
    "field.curncycode": "Valuta",
    "field.curpayval": "Samlet betaling i valuta",
    "field.custcode": "Kundekode",
    "field.custcontact": "Kontaktperson hos kunden",
    "field.custname": "Kundenavn",
    "field.custordnr": "Kundens ordrenummer",
    "field.cuvc.already": "Roller som allerede er valgt",
    "field.cuvc.code": "Kontaktkode",
    "field.cuvc.contacts": "Kontakter",
    "field.cuvc.countrycode": "Landskode",
    "field.cuvc.custtype": "Kontakttype",
    "field.cuvc.cutype": "Kunde",
    "field.cuvc.email": "E-post",
    "field.cuvc.invaddr0": "Adresse",
    "field.cuvc.invaddr1": "Adresselinje 2",
    "field.cuvc.invaddr2": "By",
    "field.cuvc.invaddr3": "Postnummer",
    "field.cuvc.mobile": "Mobiltelefon",
    "field.cuvc.person": "Kontaktperson",
    "field.cuvc.phone": "Telefon",
    "field.cuvc.region": "Region",
    "field.cuvc.role": "Kontaktrolle",
    "field.cuvc.vetype": "Leverandør",
    "field.cuvc.wwwaddr": "Nettsted",
    "field.deadlinedate": "Dato for fristen",
    "field.deadlinetime": "Klokkeslett for fristen",
    "field.doneflag": "Fullført",
    "field.duedate": "Forfallsdato",
    "field.enddate": "Sluttdato",
    "field.endtime": "Sluttid",
    "field.excveinvoicenr": "Leverandørens fakturanummer",
    "field.expvc.docnr": "Dokumentnummer",
    "field.expvc.expdate": "Kvitteringsdato",
    "field.expvc.name": "Den ansattes navn",
    "field.expvc.payval": "Utleggsrapportens totalsum",
    "field.expvc.person": "Ansatt",
    "field.expvc.ppoknr": "Nummer på tilknyttet utbetaling",
    "field.expvc.sum": "Beløp med MVA",
    "field.expvc.transdate": "Dato for utleggsrapport",
    "field.exvatprice": "Pris uten MVA",
    "field.field": "Felt",
    "field.invalid": "Ugyldig",
    "field.invc.also_on": "Brukes også av artiklene",
    "field.invc.code": "Artikkelkode",
    "field.invc.group": "Artikkelgruppe",
    "field.invc.items": "Artikler",
    "field.invc.name": "Artikkelnavn",
    "field.invc.terminated": "Lukket",
    "field.invc.unittext": "Enhet",
    "field.invc.uprice1": "Salgspris",
    "field.invdate": "Fakturadato",
    "field.invtype": "Fakturatype",
    "field.ipvc.cupnr": "Nummer på forhåndsbetaling",
    "field.ipvc.invoicenr": "Nummer på salgsfaktura",
    "field.ipvc.paydate": "Innbetalingsdato",
    "field.ipvc.recval": "Mottatt beløp",
    "field.ipvc.transdate": "Innbetalingsdato",
    "field.item_name": "Artikkelnavn",
    "field.itemtype": "Artikkeltype",
    "field.ivvc.addr0": "Kundens navn på dokumentet",
    "field.ivvc.invcomment": "Fakturakommentar",
    "field.ivvc.paydate": "Forfallsdato for betaling",
    "field.ivvc.sernr": "Fakturanummer",
    "field.ivvc.sum1": "Totalt uten MVA",
    "field.ivvc.sum3": "MVA",
    "field.ivvc.transdate": "Bokføringsdato",
    "field.location": "Lagersted",
    "field.mainpersons": "Ansvarlige",
    "field.name": "Navn",
    "field.objects": "Objekter",
    "field.objstr": "Objekter",
    "field.officialsernr": "Offisielt serienummer",
    "field.okby": "Godkjent av",
    "field.okflag": "Godkjent",
    "field.okmark": "Godkjenningsmerke",
    "field.operation": "Operasjon",
    "field.opvc.orderedflag": "Bestilt",
    "field.opvc.paydate": "Betalingsdato",
    "field.opvc.recval": "Beløp å betale",
    "field.opvc.transdate": "Bokføringsdato",
    "field.opvc.visernr": "Leverandørfakturaens nummer i Books",
    "field.orddate": "Ordredato",
    "field.ordernr": "Ordrenummer",
    "field.orvc.addr0": "Kundens navn på dokumentet",
    "field.orvc.quotenr": "Tilbudsnummer",
    "field.orvc.sernr": "Ordrenummer",
    "field.ourcontact": "Vår representant",
    "field.paydeal": "Betalingsvilkår",
    "field.paymode": "Betalingsmåte",
    "field.payval": "Samlet betalingsbeløp",
    "field.plcode": "Prisliste",
    "field.pldefvc.code": "Prislistekode",
    "field.plvc.custcode": "Kunden prisen gjelder for",
    "field.ponr": "Innkjøpsordrenummer",
    "field.price": "Enhetspris",
    "field.projnr": "Prosjektnummer",
    "field.puvc.already_received": "Tidligere innleveranser",
    "field.puvc.closed_in_books": "Lukket i Books",
    "field.puvc.comment_in_books": "Kommentar i Books",
    "field.puvc.document": "Dokumentnummer",
    "field.puvc.left_after": "Gjenstår å motta etter denne innleveransen",
    "field.puvc.name": "Artikkelnavn",
    "field.puvc.order_discount": "Ordrerabatt",
    "field.puvc.order_price": "Enhetspris på ordren",
    "field.puvc.order_sum": "Sum på ordrelinjen som enhetsprisen beregnes fra",
    "field.puvc.ordered": "Bestilt",
    "field.puvc.ordrow": "Ordrelinje (fra 0)",
    "field.puvc.price_set_by": "Enhetspris fastsatt av",
    "field.puvc.received": "Allerede mottatt",
    "field.puvc.receiving_now": "Mottas nå",
    "field.puvc.total": "Totalt",
    "field.puvc.total_set_by": "Totalsum fastsatt av",
    "field.puvc.transdate": "Dato for innleveranse",
    "field.puvc.will_change_stock_by": "Økning i lagerbeholdning per artikkel",
    "field.qtdate": "Tilbudsdato",
    "field.qtvc.addr0": "Kundens navn på dokumentet",
    "field.qtvc.sernr": "Tilbudsnummer",
    "field.quant": "Antall",
    "field.rate": "Valutakurs",
    "field.record_id": "Postens identifikator",
    "field.refstr": "Referansenummer",
    "field.refused": "Avvist",
    "field.regdate": "Registrert den",
    "field.register": "Register",
    "field.regnr1": "Registreringsnummer",
    "field.regnr2": "Registreringsnummer 2",
    "field.regtime": "Registreringstidspunkt",
    "field.rows_total": "Sum for alle linjer (antall × pris)",
    "field.salesman": "Selger",
    "field.sernr": "Dokumentnummer",
    "field.shipdate": "Leveringsdato",
    "field.shvc.addr0": "Kundens navn på dokumentet",
    "field.shvc.ship": "Levert antall",
    "field.spec": "Beskrivelse",
    "field.startdate": "Startdato",
    "field.starttime": "Starttid",
    "field.sum": "Beløp",
    "field.sum4": "Totalt med MVA",
    "field.text": "Tekst",
    "field.trvc.credval": "Kredit",
    "field.trvc.curcredval": "Kredit i valuta",
    "field.trvc.curdebval": "Debet i valuta",
    "field.trvc.curncy": "Valuta",
    "field.trvc.debval": "Debet",
    "field.trvc.intyc": "Delsystem",
    "field.trvc.number": "Bilagsnummer",
    "field.trvc.transdate": "Bokføringsdato",
    "field.unitcode": "Enhet",
    "field.uprice": "Enhetspris",
    "field.validuntildate": "Gyldig til",
    "field.value": "Verdi",
    "field.vatcode": "MVA-kode",
    "field.vatnr": "MVA-nummer",
    "field.vatval": "MVA-beløp",
    "field.vecode": "Leverandørkode",
    "field.veitemcode": "Leverandørens artikkelkode",
    "field.vename": "Leverandørnavn",
    "field.vivc.invoicenr": "Leverandørens fakturanummer",
    "field.vivc.transdate": "Bokføringsdato",
    "field.vrebate": "Rabatt %",
    "field.why": "Årsak",
    "file.amounts": (
        "Antall dokumenter med priser inkludert MVA: {inclusive}. I totalsummen er MVA trukket fra Sum1 for "
        "disse dokumentene."
    ),
    "file.credit": " Antall fakturaer med negativt beløp: {negative}. Dette er kreditbeløp, ikke gjeld.",
    "file.download": "Last ned",
    "file.due_all": "Alle {count} fakturaene mangler forfallsdato.{credit} De er med i filen.",
    "file.due_single": "Den eneste fakturaen mangler forfallsdato.{credit} Den er med i filen.",
    "file.due_some_many": "{count} av {total} fakturaer mangler forfallsdato.{credit} De er med i filen.",
    "file.due_some_one": "{count} av {total} fakturaer mangler forfallsdato.{credit} Den er med i filen.",
    "file.empty": "Ingen poster har verdi i følgende felt: {fields}.",
    "file.lines_header_many": (
        "{fields} er linjefelt i {register}. find_records leser bare dokumenthodet i {register}. Derfor "
        "mangler disse kolonnene i svaret. Kjør en rapport (find_report) eller åpne ett dokument med "
        "show_documents for å se linjene."
    ),
    "file.lines_header_one": (
        "{fields} er et linjefelt i {register}. find_records leser bare dokumenthodet i {register}. Derfor "
        "mangler denne kolonnen i svaret. Kjør en rapport (find_report) eller åpne ett dokument med "
        "show_documents for å se linjene."
    ),
    "file.lines_invoice_many": (
        "find_records leser ikke feltene {fields} på fakturalinjene. I {register} leser funksjonen disse "
        "linjefeltene: {available}. Bruk find_report for å se salg og bruttofortjeneste per artikkel."
    ),
    "file.lines_invoice_one": (
        "find_records leser ikke feltet {fields} på fakturalinjene. I {register} leser funksjonen disse "
        "linjefeltene: {available}. Bruk find_report for å se salg og bruttofortjeneste per artikkel."
    ),
    "file.lines_other_many": (
        "find_records leser ikke linjefeltene {fields}. I {register} leser funksjonen disse linjefeltene: "
        "{available}. Kjør en rapport (find_report) eller åpne ett dokument med show_documents for å se "
        "linjene."
    ),
    "file.lines_other_one": (
        "find_records leser ikke linjefeltet {fields}. I {register} leser funksjonen disse linjefeltene: "
        "{available}. Kjør en rapport (find_report) eller åpne ett dokument med show_documents for å se "
        "linjene."
    ),
    "file.missing": (
        "Her har ikke {register} feltet {names}. Derfor mangler kolonnen i svaret. Det betyr ikke at feltet "
        "er tomt."
    ),
    "file.missing_many": (
        "Her har ikke {register} feltene {names}. Derfor mangler kolonnene i svaret. Det betyr ikke at "
        "feltene er tomme."
    ),
    "file.no_date": "Poster uten denne datoen er utelatt fra filen: {fields}.",
    "file.period": "Excellent Books bekreftet ikke hvilken periode eller hvilket intervall som ble brukt.",
    "file.rows": "På radene som vises, inkluderer Sum1 MVA hvis dokumentet har priser med MVA.",
    "file.secret": "Passord, nøkler og betalingskortopplysninger er utelatt.",
    "file.title": "Last ned fil",
    "file.unavailable": "Filen er ikke tilgjengelig.",
    "file.vat_many": "Beløpene er med MVA for {inclusive} ordrer med InclVAT 1. Andre beløp er uten MVA.",
    "file.vat_none": "Beløpene er uten MVA.",
    "file.vat_one": "Beløpene er med MVA for {inclusive} ordre med InclVAT 1. Andre beløp er uten MVA.",
    "group.count": "Antall",
    "group.currency": "Valuta",
    "group.key": "Gruppe",
    "group.name": "Navn",
    "group.records": "Poster",
    "hosted.approval_many": "Godkjenningen gjelder i {minutes} minutter til",
    "hosted.approval_one": "Godkjenningen gjelder i 1 minutt til",
    "hosted.gdpr": (
        "## Dine data og din beslutning\n\nSvarene kan inneholde personopplysninger fra ditt Excellent "
        "Books. Eksempler er navn, fødselsnumre og andre nasjonale ID-numre, e-postadresser, "
        "telefonnumre og meldinger. Lønnsbilag i hovedboken kan også inneholde personopplysninger. "
        "Registre og rapporter for personal og lønn er ikke tilgjengelige via denne tilkoblingen.\n\n"
        "Tilkoblingen sender svarene til leverandøren av KI-tjenesten din. Leverandøren kan lagre "
        "dataene utenfor EU.\n\nFirmaet ditt er behandlingsansvarlig for disse opplysningene. Firmaet "
        "ditt avgjør om leverandøren av KI-tjenesten kan motta dem i henhold til "
        "personvernforordningen (GDPR) og avtalen din med leverandøren. Excellent kan ikke ta denne "
        "beslutningen for deg.\n\n## Innlogging og utlogging\n\n- Du logger inn med MyStandard. Excellent "
        "ser aldri Books-passordet ditt.\n- Excellent lagrer innloggingstokenet ditt kryptert slik at "
        "du forblir innlogget.\n- For å logge ut skriver du til KI-tjenesten: «Logg meg ut av "
        "Excellent Books.»\n- Hvis du bare fjerner tilkoblingen fra KI-appen, er du fortsatt "
        "innlogget.\n- Hvis du ikke bruker tilkoblingen på 30 dager, logger den deg ut.\n\n## Slik "
        "overføres dataene\n\n- Forespørsler og svar går via Excellents servere i Estland (EU).\n- Hvis "
        "du ber om hjelp med produktet, formulerer KI-tjenesten et spørsmål og sender det til "
        "Excellents hjelpeserver. Spørsmålet kan inneholde data fra Books-systemet ditt. Serveren "
        "lagrer ikke spørsmålet.\n- Hvis du også legger til tilkoblingen til Excellent Knowledge, kan "
        "KI-tjenesten sende søketekst til Excellent. Teksten kan inneholde data fra Books-systemet "
        "ditt. Serveren lagrer de siste 1 000 søkene i minnet sammen med tidspunkt og "
        "nettverksadresse. Søkene slettes når serveren starter på nytt.\n\n## Endringer i Excellent "
        "Books\n\n- Tilkoblingen lagrer ingenting før du godkjenner endringen.\n- Du ser en "
        "forhåndsvisning før du godkjenner. KI-tjenesten ser den også.\n- Hvis en endring påvirker "
        "hovedboken, lagerbeholdningen eller en betaling, står det i forhåndsvisningen.\n- Du "
        "godkjenner på godkjenningssiden. Hvis du slår på godkjenning i chatten, kan du godkjenne de "
        "fleste endringer med et ja i chatten. Tilkoblingen kan ikke kontrollere at det var du som "
        "svarte ja.\n- En endring som venter på godkjenning, ligger bare i serverens minne. Den "
        "slettes når serveren starter på nytt.\n- Books lagrer endringen på brukeren din.\n\n## Dette "
        "registrerer Excellent\n\n- For hver forespørsel: tidspunkt, verktøy, resultat, varighet, "
        "versjon, type KI-app, Books-serveren og firmakoden din, en betegnelse på tilkoblingen, "
        "rapporten, registeret eller hjelpesiden, antall lesinger fra Books og hvor lenge de varte, "
        "og antall poster.\n- For hver godkjent endring: tidspunkt, en betegnelse på tilkoblingen, "
        "register, handling, en referanse til godkjenningen, ventetid, hvordan du logget inn, "
        "resultat, varighet, antall poster og linjer, om det var en lagerbevegelse, og "
        "dokumentnummer.\n- For hver innlogging: tidspunkt, en betegnelse på tilkoblingen, valgene "
        "dine og KI-appens navn og returadresse.\n- For hver nettforespørsel: tidspunkt, "
        "nettverksadresse, side og vanligvis navnet på nettleseren eller appen.\n- Bortsett fra "
        "dokumentnummeret inneholder loggene over forespørsler og endringer ingen feltverdier, "
        "forhåndsvisninger eller spørsmål. Excellent sletter loggoppføringene etter omtrent 90 dager "
        "eller tidligere.\n- Excellent beholder dagssummene for hvert firma lenger for å beregne "
        "prisen på tjenesten."
    ),
    "hosted.gone": (
        "Denne endringen venter ikke lenger på godkjenning. Den kan ha utløpt, blitt avvist eller gått tapt "
        "da tjenesten startet på nytt. Hvis du trykket på «Godkjenn», må du sjekke i Excellent Books før du "
        "ber KI-tjenesten forberede endringen på nytt."
    ),
    "hosted.hosted_approval_expired": (
        "Godkjenningen har utløpt. Ingenting ble lagret. Lag en ny forhåndsvisning."
    ),
    "hosted.hosted_approval_until": "Godkjenningen gjelder til",
    "hosted.hosted_approved": "Godkjent. Gå tilbake til chatten for å fortsette.",
    "hosted.hosted_audit_notice": (
        "Excellent beholder revisjonsloggen for skriveoperasjoner i omtrent 90 dager. Loggen inneholder også "
        "dokumentnummeret. Forhåndsvisningen ligger i minnet."
    ),
    "hosted.hosted_audit_unavailable": (
        "Revisjonsloggen for skriveoperasjoner er ikke tilgjengelig. Be KI-tjenesten forberede endringen på "
        "nytt før du godkjenner den."
    ),
    "hosted.hosted_client": "KI-app (navnet appen selv oppgir)",
    "hosted.hosted_client_unknown": "Appen oppga ikke noe navn",
    "hosted.hosted_draining": (
        "Tjenesten starter på nytt. Hvis du allerede har godkjent endringen, må du først sjekke i Excellent "
        "Books. Når tjenesten er tilbake, logger du inn igjen og ber KI-tjenesten forberede endringen på "
        "nytt."
    ),
    "hosted.hosted_empty": "Ingen forhåndsvisninger venter på din godkjenning.",
    "hosted.hosted_inbox": "Endringer som venter på din gjennomgang",
    "hosted.hosted_open_where_connected": (
        "Åpne lenken i nettleseren der du koblet til Excellent Books. Lenken fungerer der til tjenesten "
        "starter på nytt. Hvis tjenesten har startet på nytt eller du vil godkjenne i en annen nettleser, må "
        "du koble fra Excellent Books i KI-tjenesten og koble til igjen. Hvis du allerede har trykket på "
        "«Godkjenn», må du først sjekke i Excellent Books. Endringen kan allerede være lagret. Når du har "
        "koblet til igjen, ber du KI-tjenesten forberede endringen på nytt. Hvis du har slått på godkjenning "
        "i chatten, fungerer den også etter omstart."
    ),
    "hosted.hosted_open_where_connected_title": "Åpne lenken der du koblet til",
    "hosted.hosted_preview_until": "Forhåndsvisningen gjelder til",
    "hosted.hosted_signin_time": "Innlogget",
    "hosted.preview_many": "Forhåndsvisningen gjelder i {minutes} minutter til",
    "hosted.preview_one": "Forhåndsvisningen gjelder i 1 minutt til",
    "hosted.signed_in_many": "for {minutes} minutter siden",
    "hosted.signed_in_now": "Akkurat nå",
    "hosted.signed_in_one": "for 1 minutt siden",
    "hosted.signin_changes": "Endringer",
    "hosted.signin_done_signout": (
        "For å logge ut skriver du til KI-tjenesten: «Logg meg ut av Excellent Books.»"
    ),
    "hosted.signin_personal_data": "Personopplysninger",
    "hosted.signout_help": (
        "Skriv til KI-tjenesten: «Logg meg ut av Excellent Books.» Du blir logget ut med en gang. Hvis du "
        "bare fjerner tilkoblingen fra KI-appen, er du fortsatt innlogget. Du kan også trekke tilbake "
        "tilgangen i MyStandard. Det trer i kraft innen en time."
    ),
    "hosted.signout_title": "Slik logger du ut",
    "invoice.1": "Faktura",
    "invoice.2": "Kontantfaktura",
    "invoice.3": "Kreditnota",
    "message.activity_done": (
        "Aktiviteten merkes som utført (OK). Da avviser Books alle endringer i aktiviteten. Du kan ikke åpne "
        "den igjen via denne tilkoblingen. Bare en person i Excellent Books kan rette den."
    ),
    "message.apply_note": "Ingenting er lagret ennå.",
    "message.attach_access": (
        "Denne Excellent Books-serveren tillater ikke filoverføring via tilkoblingen. Be administratoren "
        "tillate WebExcellentAPI for denne brukeren."
    ),
    "message.attach_duplicate": (
        "To filer har samme navn og størrelse i kilobyte. Gi den ene filen et nytt navn."
    ),
    "message.attach_uncertain": (
        "Sjekk posten i Excellent Books. Hvis filen mangler, prøv igjen etter {time}."
    ),
    "message.attach_unsupported": (
        "Books kan ikke lagre filer på denne typen post via tilkoblingen. Legg ved filen i Excellent Books."
    ),
    "message.bank_fee_invoice": (
        "Bankgebyret for faktura {invoice} er {fee}. Excellent Books bokfører mottatt beløp mot "
        "fakturaen eller forhåndsbetalingen og fører gebyret for seg, fra bankkontoen til kontoen for "
        "banktjenester. Hvis banken trakk fra gebyret før den godskrev kontoen, er mottatt beløp hele "
        "beløpet kunden betalte."
    ),
    "message.bank_fee_line": (
        "Bankgebyret på denne linjen er {fee}. Excellent Books bokfører mottatt beløp mot fakturaen "
        "eller forhåndsbetalingen og fører gebyret for seg, fra bankkontoen til kontoen for "
        "banktjenester. Hvis banken trakk fra gebyret før den godskrev kontoen, er mottatt beløp hele "
        "beløpet kunden betalte."
    ),
    "message.contact_default": (
        "Excellent Books merker av for «Kunde» på nye kontakter. Hvis dette er en leverandør, si fra i "
        "chatten."
    ),
    "message.contact_duplicate_number": (
        "Kontaktene {other} og {code} har samme {number_kind}. Det kan være samme firma. Sjekk før du "
        "godkjenner. Excellent Books lagrer kontakten uansett."
    ),
    "message.contact_exists": "Det finnes allerede en kontakt med denne koden.",
    "message.contacts_all_roles_present": (
        "Ingenting å planlegge eller lagre. Alle ønskede roller er allerede merket av."
    ),
    "message.contacts_nothing_to_plan": (
        "Ingenting å planlegge eller lagre. Se «Avvist» og «Roller som allerede er valgt»."
    ),
    "message.conversion": (
        "Kunden, linjene og totalsummen du ser, kommer fra kildedokumentet. Excellent Books velger linjer og "
        "antall og oppretter et dokument som ikke er godkjent. Tilkoblingen leser det nye dokumentet på nytt "
        "for å kontrollere det."
    ),
    "message.conversion_credit": (
        "Excellent Books oppretter en kreditnota for hele fakturaen med dagens dato. Kreditnotaen er ikke "
        "godkjent. Når kreditnotaen godkjennes senere, reduseres kundens saldo."
    ),
    "message.conversion_found": (
        "Nytt på kildedokumentet siden forhåndsvisningen: {numbers}. Dokumentet kan også tilhøre en annen "
        "bruker."
    ),
    "message.conversion_hold": "Books opprettet ingen faktura. Kontakt {contact} er satt på vent, og Books lager ingen faktura fra en ordre før avmerkingen «På vent» er fjernet.",
    "message.conversion_links": (
        "Eksisterende utleveranser: {deliveries}. Eksisterende fakturaer: {invoices}. Sjekk antallet på hver "
        "linje i det nye dokumentet før du godkjenner det."
    ),
    "message.conversion_nothing": (
        "Books opprettet ikke noe dokument. Vanligvis er hele ordren allerede levert eller fakturert."
    ),
    "message.credit_currency_mismatch": (
        "Det var ikke mulig å sammenligne kreditnotaen med faktura {invoice} i forhåndsvisningen. Valutaene "
        "er forskjellige."
    ),
    "message.credit_earlier": "Faktura {invoice} har allerede kreditnotaer: {history}.",
    "message.credit_history": (
        "Utestående beløp på faktura {invoice} er {open}. Tidligere kreditnotaer: {history}."
    ),
    "message.credit_history_empty": (
        "Utestående beløp på faktura {invoice} er {open}. Det finnes ingen tidligere kreditnotaer."
    ),
    "message.credit_history_limited": (
        "Utestående beløp på faktura {invoice} er {open}. Blant tidligere kreditnotaer finner du {history}. "
        "Det var ikke mulig å sammenligne kreditnotaen med faktura {invoice} i forhåndsvisningen. Minst "
        "{limit} poster viser til denne fakturaen."
    ),
    "message.credit_history_limited_empty": (
        "Utestående beløp på faktura {invoice} er {open}. Det var ikke mulig å sammenligne kreditnotaen med "
        "faktura {invoice} i forhåndsvisningen. Minst {limit} poster viser til denne fakturaen."
    ),
    "message.credit_missing_invoice": (
        "Det var ikke mulig å sammenligne kreditnotaen i forhåndsvisningen. Det er ikke oppgitt hvilken "
        "faktura som skal krediteres."
    ),
    "message.credit_nothing": "Books opprettet ingen kreditnota.",
    "message.credit_price": (
        "Prisen på artikkel {item} på kreditnotaen er {price}. Det er mer enn {highest}, den høyeste prisen "
        "på artikkelen på faktura {invoice}."
    ),
    "message.credit_quantity": (
        "Antallet for artikkel {item} på kreditnotaen er {quantity}. På faktura {invoice} gjenstår det bare "
        "{remaining} å kreditere."
    ),
    "message.credit_total": (
        "Kreditnotaens totalsum før MVA og rabatter er {total}. Den overstiger det utestående beløpet på "
        "{open} på faktura {invoice}."
    ),
    "message.credit_unavailable": (
        "Det var ikke mulig å sammenligne kreditnotaen med faktura {invoice} i forhåndsvisningen."
    ),
    "message.document_approval": (
        "Du godkjenner dokumentet (OK). Det har samme virkning som å godkjenne det i Excellent Books. En "
        "faktura bokføres i hovedboken, en utleveranse reduserer lagerbeholdningen og en ordre endrer hvor "
        "mange enheter som er i bestilling. Du kan ikke angre dette via tilkoblingen. Bare en person i "
        "Excellent Books kan rette det."
    ),
    "message.expense_account_missing": (
        "Linje {line} mangler kostnadskonto. Angi en kostnadskonto på linjen. Ellers kan Excellent Books "
        "nekte å lagre den."
    ),
    "message.expense_approval": (
        "Du godkjenner utleggsrapporten (OK). Excellent Books bokfører den i hovedboken. Kostnadene føres på "
        "de respektive kostnadskontoene og beløpet føres som gjeld til den ansatte. Du kan ikke angre dette "
        "via tilkoblingen. Bare en person i Excellent Books kan rette det."
    ),
    "message.expense_vat_missing": (
        "Linje {line} mangler MVA-kode. Excellent Books velger selv en kode som kan gi en annen sats enn den "
        "på kvitteringen. Bruk MVA-koden fra kvitteringen."
    ),
    "message.hosted_apply_note": "Ingenting er lagret ennå.",
    "message.hosted_items_note": "Ingenting er lagret ennå. Artikkelgruppen bestemmer kostnadskontoen.",
    "message.invoice_approval": (
        "Du godkjenner fakturaen (OK). Excellent Books bokfører den i hovedboken. Du kan ikke angre dette "
        "via tilkoblingen. En godkjent faktura reverseres med en kreditnota, som du kan forberede her."
    ),
    "message.invoice_missing_price": (
        "Excellent Books fastsetter pris, MVA og totalsum ved lagring. De vises ikke her. Hvis du vil se dem "
        "først, oppretter du fakturaen uten å godkjenne den."
    ),
    "message.item_control": (
        "Disse feltene inneholder tegn som ikke støttes: {fields}. Skriv verdien på én linje med vanlige "
        "mellomrom."
    ),
    "message.item_duplicate_code": (
        "En annen artikkel har allerede samme verdi i feltet «{field}». En linje med denne verdien på en "
        "innleveranse ville passe til begge artiklene og bli avvist."
    ),
    "message.item_exists": "Det finnes allerede en artikkel med denne koden.",
    "message.item_missing": "En artikkel må ha både kode og navn.",
    "message.item_repeated": "Koden står flere ganger i listen. Den tas bare med én gang i planen.",
    "message.item_too_long": "{fields}. Artikkelen blir ikke opprettet.",
    "message.items_note": "Ingenting er lagret ennå. Artikkelgruppen bestemmer kostnadskontoen.",
    "message.journal_saved": "Et bilag føres i hovedboken så snart det lagres.",
    "message.own_register": (
        "{register} er firmaets eget register. Det må ha et registreringsvindu i Excellent Books. Uten dette "
        "vinduet starter Excellent Books på nytt for alle brukere når du lagrer."
    ),
    "message.payment_already_paid": (
        "Det er ingenting igjen å betale på faktura {invoice} i Excellent Books. Fakturaen er allerede "
        "betalt eller ikke godkjent. Books godtar likevel innbetalingen på en betalt faktura. Da får kunden "
        "{excess} til gode. Sjekk at innbetalingen ikke er registrert to ganger."
    ),
    "message.payment_approval": (
        "Du godkjenner en innbetaling. Det utestående beløpet på kundens faktura reduseres straks med det "
        "innbetalte beløpet. Ved forhåndsbetaling får kunden beløpet til gode. Du kan ikke angre dette via "
        "tilkoblingen. Bare en person i Excellent Books kan rette det."
    ),
    "message.payment_draft": (
        "Utbetalingen lagres som utkast. Ingenting sendes til banken. Bestill utbetalingen i Excellent Books."
    ),
    "message.payment_end": (
        "Du kan ikke angre dette via tilkoblingen. Bare en person i Excellent Books kan rette det."
    ),
    "message.payment_overpaid": (
        "På faktura {invoice} gjenstår det {open} å betale. Innbetalingen er på {payment}, altså {excess} "
        "mer. Books godtar innbetalingen og kunden får {excess} til gode."
    ),
    "message.price_list_edit": (
        "Dette er prisen på artikkelen i prisliste {list}. En kunde som har en egen pris på artikkelen, "
        "beholder den."
    ),
    "message.price_list_mismatch": (
        "Kunde {customer} bruker prisliste {own_list}, ikke prisliste {proposed_list}. Excellent Books "
        "bruker en kundes egen pris bare i kundens egen prisliste. Prisen tas derfor ikke i bruk før kunde "
        "{customer} flyttes til prisliste {proposed_list}."
    ),
    "message.price_list_missing": (
        "Kunde {customer} har ingen prisliste og bruker derfor ikke prisliste {proposed_list}. "
        "Excellent Books bruker en kundes egen pris bare i kundens egen prisliste. Prisen tas derfor "
        "ikke i bruk før kunde {customer} flyttes til prisliste {proposed_list}."
    ),
    "message.quotation_date_blank": "La feltet stå tomt",
    "message.quotation_date_no_retry": (
        "{date}. Hvis Books avviser datoen, lagres tilbudet uten denne datoen. Når datoen angis via "
        "tilkoblingen, lagrer Books den som tekst på formen 2027-01-31. Deretter avviser Books alle "
        "endringer i tilbudet via tilkoblingen. Gjør endringene i Excellent Books."
    ),
    "message.quotation_date_omitted": (
        "Feltet blir stående tomt. Angi datoen i Excellent Books. Hvis du angir den via tilkoblingen, kan du "
        "ikke endre tilbudet her senere."
    ),
    "message.quotation_date_retry": (
        "{date}. Hvis Books avviser datoen, prøver tilkoblingen én gang til med et annet datoformat. Hvis "
        "også det mislykkes, lagres tilbudet uten denne datoen. Når datoen angis via tilkoblingen, lagrer "
        "Books den som tekst på formen 2027-01-31. Deretter avviser Books alle endringer i tilbudet via "
        "tilkoblingen. Gjør endringene i Excellent Books."
    ),
    "message.receipt_closed": (
        "Lukket i Books: {codes}. Disse artiklene er merket som «Lukket» på artikkelkortet. Innleveransen "
        "vil likevel øke lagerbeholdningen for dem. Sjekk at dette er meningen før du godkjenner."
    ),
    "message.receipt_confirm": (
        "Ingenting er lagret ennå. Innleveransen opprettes som godkjent, så lagerbeholdningen øker med en "
        "gang."
    ),
    "message.receipt_lookup_failed": (
        "Tilkoblingen kunne ikke sjekke om det allerede finnes en innleveranse fra denne leverandøren med "
        "fakturanummer {invoice} i Excellent Books. Sjekk i Books at leveransen ikke allerede er mottatt."
    ),
    "message.receipt_seen": (
        "Excellent Books har allerede registrert en innleveranse fra denne leverandøren med fakturanummer "
        "{invoice}: {receipts}. Sjekk at det ikke er samme leveranse før du godkjenner. Ved godkjenning "
        "legges varene på lager en gang til."
    ),
    "message.row_without_price": (
        "En linje mangler pris. Når du lagrer, henter Excellent Books prisen fra prislisten eller artikkelen."
    ),
    "message.unknown_item_code": (
        "Excellent Books har ingen artikkel med koden {code}. Sjekk koden før du godkjenner."
    ),
    "message.unknown_item_codes": (
        "Excellent Books har ingen artikler med kodene {codes}. Sjekk kodene før du godkjenner."
    ),
    "note.balances": "Saldoer per {date} i basisvaluta. Bare godkjente bilag er med.",
    "note.base": "Alle beløp er i basisvaluta.",
    "note.confirmed": "Bare godkjente poster er telt med.",
    "note.confirmed_invoices": (
        "Totalsummene inkluderer godkjente fakturaer, kontantfakturaer og kreditnotaer."
    ),
    "note.credit": "Kreditnotaene er trukket fra.",
    "note.currency.many": "{noun}: {other} av {total} er i en annen valuta. Totalsummene er i basisvaluta.",
    "note.currency.one": "{noun}: {other} av {total} er i en annen valuta. Totalsummene er i basisvaluta.",
    "note.defaults": "Standardfiltre som ikke ble brukt",
    "note.details": "Antall detaljlinjer om kontakter og aktiviteter som er utelatt fra filen: {details}.",
    "note.invalidated.many": "{n} annullerte poster er utelatt.",
    "note.invalidated.one": "{n} annullert post er utelatt.",
    "note.invoices": "Totalsummene inkluderer fakturaer, kontantfakturaer og kreditnotaer.",
    "note.join": (
        "Utvalget er begrenset til poster i {register} der {field} = {value} (antall poster: {count}). "
        "{kept} av {total} rader samsvarte."
    ),
    "note.join_limit": (
        " Oppslaget nådde grensen på {limit} poster. Filteret kan derfor være ufullstendig. Begrens søket "
        "før du stoler på totalsummen."
    ),
    "note.language": "Hvis språket ikke er installert på Books-serveren, kan overskriftene være på engelsk.",
    "note.language_unavailable": (
        "Det valgte språket ble ikke brukt. Det krever Books 8.5.56.1381 eller nyere."
    ),
    "note.ledger": (
        "Betalinger og kreditnotaer har egne rader. Når betalinger står under en faktura, vises løpende "
        "saldo. Ikke summer saldoene i den siste beløpskolonnen."
    ),
    "note.log": (
        "Loggen gjelder hele Books-serveren og alle firmaene på den. Den viser andre brukeres innlogginger, "
        "IP-adresser og noe bruksstatistikk. Books lar alle som har rett til å kjøre rapporten, lese loggen."
    ),
    "note.none": "Telleregelen utelot ingen poster.",
    "note.of another kind.many": "{n} poster av en annen type er utelatt.",
    "note.of another kind.one": "{n} post av en annen type er utelatt.",
    "note.payments": "Bare utbetalinger som er merket som fullført, er tatt med.",
    "note.subtotal_warning": (
        "Rapporten skriver ut egne rader med delsummer. Disse er med i summen her. Les totalraden i "
        "rapporten eller filtrer slik at du bare får rader med kontonummer."
    ),
    "note.subtotals": "Delsummene og totalsummen gjelder hele den utskrevne rapporten.",
    "note.title_only": (
        "Dette ser ut til å være rapportens tittelfelt og ikke rapportdata. En tom rapport gir et smalt "
        "resultat med svært få rader."
    ),
    "note.unconfirmed.many": "{n} poster som ikke er godkjent, er utelatt.",
    "note.unconfirmed.one": "{n} post som ikke er godkjent, er utelatt.",
    "note.unknown": "Saldoen var ikke tilgjengelig for {names}. Disse kontoene er utelatt fra totalsummen.",
    "outcome.access": (
        "Excellent Books avviste endringen fordi brukeren din mangler nødvendige rettigheter. Vanligvis "
        "lagrer ikke Books noe i slike tilfeller, men tilkoblingen kunne ikke bekrefte det. Sjekk i "
        "Excellent Books før du prøver igjen."
    ),
    "outcome.changed": (
        "Books eller en annen bruker endret disse feltene etter lagring: {fields}. Sjekk dem i Books."
    ),
    "outcome.quotation": (
        "Excellent Books avviste endringen med feil 1142 på datoen som allerede står i ValidUntilDate "
        "i QTVc. Books leser datoen i et format som endrer seg fra dag til dag. Vanligvis lagrer ikke "
        "Books noe i slike tilfeller, men tilkoblingen kunne ikke bekrefte det. Sjekk i Excellent "
        "Books før du prøver igjen. Endringen må gjøres direkte i Excellent Books."
    ),
    "page.ack": "Jeg forstår hva godkjenningen innebærer, og at den ikke kan angres her",
    "page.ack_payment": "Jeg forstår at dette endrer en betaling, og at jeg ikke kan angre endringen her",
    "page.ack_required": "Bekreft at du forstår advarselen før du godkjenner.",
    "page.ack_required_payment": "Bekreft at du forstår advarselen om betalingen før du godkjenner.",
    "page.already_used": (
        "Denne forhåndsvisningen er allerede godkjent. Følg med i chatten for å se hvordan det går."
    ),
    "page.approval_unavailable": (
        "Godkjenningslenken er allerede brukt eller har utløpt. Gå tilbake til chatten. Hvis du allerede har "
        "trykket på «Godkjenn», må du sjekke i Excellent Books før du ber om en ny forhåndsvisning."
    ),
    "page.approve": "Godkjenn",
    "page.approved": "Godkjent. Lagrer endringen …",
    "page.attachments_busy": "Excellent Books er opptatt. Prøv igjen senere.",
    "page.attachments_duplicate": (
        "To filer har samme navn og størrelse i kilobyte. Gi den ene filen et nytt navn."
    ),
    "page.attachments_ended": "Økten i Excellent Books er avsluttet. Koble til på nytt.",
    "page.attachments_limit": (
        "Du kan legge ved opptil 10 filer per plan. Samlet størrelse må ikke overstige 50 MB."
    ),
    "page.attachments_missing": "Velg en fil for hvert vedlegg på godkjenningssiden.",
    "page.books_user": "Books-bruker",
    "page.chat_code": "Godkjenningskode",
    "page.chat_new_record": "ny post",
    "page.chat_record": "Post",
    "page.chat_warning": "Du kan ikke angre godkjenningen her.",
    "page.chat_warning_payment": "Godkjenningen endrer betalingen. Du kan ikke angre det her.",
    "page.col_after": "Etter",
    "page.col_before": "Før",
    "page.col_field": "Felt",
    "page.col_value": "Verdi",
    "page.company": "Firma",
    "page.connection_changed": (
        "Forhåndsvisningen tilhører en annen Books-tilkobling enn den som er lagret nå. Ingenting ble "
        "lagret. Be KI-tjenesten lage forhåndsvisningen på nytt."
    ),
    "page.connection_changed_result": (
        "Endringen tilhører en annen Books-tilkobling enn den som er lagret nå. Se resultatet i chatten."
    ),
    "page.consent_needed": (
        "Samtykke til deling av disse dataene er slått av for denne Books-tilkoblingen. Derfor vises ingen "
        "detaljer. Slå på samtykket i tilkoblingsinnstillingene og last inn siden på nytt."
    ),
    "page.decline": "Avvis",
    "page.decline_all": "Avvis alle",
    "page.declined": "Avvist. Endringen i forhåndsvisningen blir ikke gjennomført.",
    "page.details": "Andre opplysninger",
    "page.document_now": "Dokumentet slik det er nå (åpne for å se alle felt og linjer)",
    "page.done": "Ferdig. Du ser resultatet nedenfor.",
    "page.error": "Forespørselen kunne ikke godtas.",
    "page.executing": "Endringen i forhåndsvisningen lagres nå. Se resultatet i chatten.",
    "page.expired": "Forhåndsvisningen har utløpt. Lag en ny forhåndsvisning før du godkjenner.",
    "page.fields": "Felt og forhåndsvisning av dokumentet",
    "page.ledger": "Bekreft at du forstår hva godkjenningen innebærer",
    "page.ledger_payment": "Bekreft at du forstår hva som skjer med betalingen",
    "page.line": "Linje",
    "page.line_now": "Hele linjen slik den er nå",
    "page.lines": "Linjer",
    "page.new_line": "ny linje",
    "page.note": "Merknad",
    "page.operation": "Operasjon",
    "page.other_browser": (
        "Siden kan bare åpnes i nettleseren der den ble åpnet første gang. Bruk den nettleseren eller be "
        "KI-tjenesten i chatten om å forberede endringen på nytt."
    ),
    "page.queued": "Forhåndsvisninger i kø",
    "page.race_gap": (
        "Det er ikke mulig å hindre at noen endrer det samme dokumentet i Books akkurat når det lagres. Du "
        "får beskjed om det etter lagring."
    ),
    "page.record_type": "Posttype",
    "page.result": "Resultat",
    "page.server": "Server",
    "page.settings_unreadable": (
        "Tilkoblingsinnstillingene kunne ikke leses nå. Derfor vises ingen detaljer og ingenting nytt "
        "startes. Last inn siden på nytt om et øyeblikk."
    ),
    "page.signin_address": "Serveradresse for Excellent Books",
    "page.signin_address_hint": (
        "For eksempel https://dittfirma.excellent.ee:1234 — spør Books-administratoren hvis du er "
        "usikker."
    ),
    "page.signin_address_refused": (
        "Serveradressen står ikke i listen over Excellent Books-servere. Sjekk adressen og porten eller spør "
        "Excellent-konsulenten din."
    ),
    "page.signin_busy": "Innloggingstjenesten er opptatt. Prøv igjen senere.",
    "page.signin_chat_help": (
        "Hvis du slår på godkjenning i chatten, lagres endringen når du svarer ja i chatten. Hvis endringen "
        "fører til en postering i hovedboken, medfører en lagerbevegelse eller endrer en betaling, får du "
        "beskjed før du svarer. KI-tjenesten videresender svaret, og tilkoblingen kan ikke kontrollere at "
        "det var du som svarte ja."
    ),
    "page.signin_chat_tick": "Godkjenn endringer i chatten",
    "page.signin_client": "Forespørselen om innlogging kom fra {client}.",
    "page.signin_client_unnamed": "en KI-app",
    "page.signin_company_add": "+ Legg til firma",
    "page.signin_company_from_address": (
        "Adressen du limte inn, viser til et annet firma enn det som sto i skjemaet. Firmakoden nedenfor er "
        "nå hentet fra adressen. Sjekk koden og logg inn på nytt."
    ),
    "page.signin_company_hint": (
        "Skriv inn koden fra kolonnen «Kode» i firmalisten i Books, for eksempel 1 eller MED. Samme "
        "MyStandard-innlogging brukes for alle firmaene."
    ),
    "page.signin_company_invalid": (
        "Skriv inn hver firmakode én gang, uten mellomrom, for eksempel 1 eller MED."
    ),
    "page.signin_company_named": (
        "Du fikk ikke åpnet firma {company} med denne innloggingen. Fjern firmaet fra listen eller be "
        "Books-administratoren om tilgang."
    ),
    "page.signin_company_remove": "Fjern firma",
    "page.signin_done_back": "Du sendes tilbake til KI-tjenesten din.",
    "page.signin_done_companies": "Tilkoblede firmaer: {companies}.",
    "page.signin_done_continue": "Fortsett",
    "page.signin_done_title": "Du er innlogget",
    "page.signin_gdpr_required": "Merk av i boksen for personopplysninger.",
    "page.signin_gdpr_scroll": "Rull i boksen for å lese hele teksten.",
    "page.signin_gdpr_tick": "Jeg samtykker til å dele personopplysninger med KI-tjenesten min",
    "page.signin_in_progress": "Innloggingen er allerede i gang.",
    "page.signin_intro": (
        "Koble KI-tjenesten din til Excellent Books. Du logger inn med MyStandard. Denne siden ber aldri om "
        "Books-passordet ditt."
    ),
    "page.signin_invalid": "Start innloggingen på nytt fra KI-tjenesten din.",
    "page.signin_limited": "Det har vært for mange innloggingsforsøk. Prøv igjen senere.",
    "page.signin_link_expired": (
        "Innloggingslenken er allerede brukt eller har utløpt. Gå tilbake til KI-appen og koble til "
        "Excellent Books på nytt."
    ),
    "page.signin_mystandard_cancelled": "Innloggingen med MyStandard ble ikke fullført. Prøv igjen.",
    "page.signin_mystandard_refused": (
        "Excellent Books godtok ikke denne innloggingen med MyStandard. Books-brukeren din må ha samme "
        "e-postadresse for innlogging som du bruker i MyStandard. Kontakt Books-administratoren."
    ),
    "page.signin_mystandard_unavailable": "MyStandard svarte ikke. Prøv igjen om et minutt.",
    "page.signin_rest_api_refused": (
        "Books-brukeren din har ikke tilgang til REST API. Be Books-administratoren tillate handlingen «Rest "
        "API» for brukeren din. Logg deretter inn på nytt."
    ),
    "page.signin_stay": (
        "Du forblir innlogget til du logger ut. For å logge ut skriver du til KI-tjenesten: «Logg meg ut av "
        "Excellent Books.»"
    ),
    "page.signin_submit": "Logg inn med MyStandard",
    "page.signin_title": "Logg inn i Excellent Books",
    "page.signin_unavailable": "Innlogging er ikke tilgjengelig nå. Prøv igjen senere.",
    "page.signin_unreachable": "Vi får ikke kontakt med Excellent Books-serveren.",
    "page.signin_writes_tick": "KI-tjenesten får forberede endringer. Hver endring venter på min godkjenning",
    "page.target": "Gjelder",
    "page.title": "Se gjennom endringen før du lagrer",
    "page.unfinished_checked": "Jeg har sjekket i Excellent Books",
    "page.unfinished_description_contacts_many": "en gruppe kontakter, {count} lagringer",
    "page.unfinished_description_contacts_one": "en gruppe kontakter, {count} lagring",
    "page.unfinished_description_goods_receipt_many": "en innleveranse, {count} linjer",
    "page.unfinished_description_goods_receipt_one": "en innleveranse, {count} linje",
    "page.unfinished_description_items_many": "en gruppe artikler, {count} lagringer",
    "page.unfinished_description_items_one": "en gruppe artikler, {count} lagring",
    "page.unfinished_description_record_change_many": "en endring i en post, {count} lagringer",
    "page.unfinished_description_record_change_one": "en endring i en post, {count} lagring",
    "page.unfinished_description_unknown": "en ukjent endring",
    "page.unfinished_register_unknown": "ukjent",
    "page.unfinished_required": "Sjekk i Excellent Books og merk av i boksen før du godkjenner.",
    "page.unfinished_time_unknown": "ukjent",
    "page.unfinished_unavailable": (
        "Advarselen kunne ikke fjernes. Hvis den tidligere endringen fortsatt lagres, må du vente til "
        "lagringen er ferdig."
    ),
    "page.unfinished_write": (
        "En tidligere lagring er kanskje ikke fullført ({description}, register: {register}, tidspunkt: "
        "{time}). Sjekk i Excellent Books før du godkjenner."
    ),
    "page.warning": "Advarsel",
    "preview.already_attached": "Finnes allerede",
    "preview.approved": "godkjent",
    "preview.attachments": "Vedlegg",
    "preview.blank": "(tomt)",
    "preview.choose": "Velg filen på godkjenningssiden",
    "preview.draft": "utkast",
    "preview.item_length": (
        "{key} ({field}) har {length} tegn. På en artikkel i Excellent Books har feltet {field} plass til "
        "{limit} tegn"
    ),
    "preview.line": "Linje ",
    "preview.more": " og {more} til",
    "preview.no": "Nei",
    "preview.not_attempted": "Ikke sendt",
    "preview.registration": "registreringsnummer",
    "preview.saved": "Lagret",
    "preview.total": "totalt",
    "preview.unverified": "Ikke bekreftet",
    "preview.vat": "MVA-nummer",
    "preview.yes": "Ja",
    "reason.field.1007.AccNumber": "Books kjenner ikke igjen kontoen på denne linjen.",
    "reason.field.1010.AccNumber": "En linje mangler konto.",
    "reason.field.1028.MainPersons": "Books kjenner ikke igjen denne personkoden.",
    "reason.field.1028.Person": (
        "Books kjenner ikke igjen denne personkoden. Angi personkoden slik den står i Books, for eksempel på "
        "en tidligere utleggsrapport."
    ),
    "reason.field.1043.Objects": "Books kjenner ikke igjen dette objektet på linjen.",
    "reason.field.1053.PayDate": "Books krever en betalingsdato. Angi datoen for betalingen.",
    "reason.field.1058.EndDate": (
        "Books krever at sluttdatoen (EndDate) er lik eller senere enn startdatoen (TransDate). Du får denne "
        "meldingen når sluttdatoen er før startdatoen."
    ),
    "reason.field.1058.PLReplCode": (
        "En prisliste med angitte datoer erstatter en annen prisliste i denne perioden. Angi koden til "
        "prislisten som erstattes, i PLReplCode."
    ),
    "reason.field.1058.VATCode": (
        "Books krever en MVA-kode (VATCode) på denne linjen. Ved forhåndsbetaling bruker du MVA-koden for "
        "salget som forhåndsbetalingen gjelder."
    ),
    "reason.field.1075.Number": (
        "Books bokfører ikke bilag utenfor regnskapsårene. Datoen ligger utenfor alle regnskapsårene til "
        "firmaet (Hovedbok, Regnskapsår). Bruk en dato innenfor et av dem eller legg først til året i "
        "Excellent Books."
    ),
    "reason.field.1075.SerNr": (
        "Books bokfører ikke bilag utenfor regnskapsårene. Datoen ligger utenfor alle regnskapsårene til "
        "firmaet (Hovedbok, Regnskapsår). Bruk en dato innenfor et av dem eller legg først til året i "
        "Excellent Books."
    ),
    "reason.field.1102.OKFlag": (
        "Books avviste forsøket på å oppheve godkjenningen. Sjekk i Books hvordan du kan rette posten."
    ),
    "reason.field.1119.CredInv": (
        "Books fant ikke fakturaen som skal krediteres. Angi fakturanummeret i CredInv."
    ),
    "reason.field.1119.OrdRow": (
        "Books fant ikke fakturaen som skal krediteres. Angi fakturanummeret i CredInv."
    ),
    "reason.field.1120.ArtCode": "Books kjenner ikke igjen artikkelkoden på denne linjen.",
    "reason.field.1120.CountryCode": (
        "Books kjenner ikke igjen denne landskoden. Bruk en kode fra landlisten i Books, for eksempel EE, LV "
        "eller FI."
    ),
    "reason.field.1120.CustCode": (
        "Books fant ikke kunden på denne betalingslinjen. Hvis det er en forhåndsbetaling, må du sjekke "
        "kundekoden."
    ),
    "reason.field.1120.Group": "Books kjenner ikke igjen denne gruppekoden.",
    "reason.field.1120.PLCode": "Books kjenner ikke igjen denne prislistekoden.",
    "reason.field.1120.VATCode": (
        "Books kjenner ikke igjen MVA-koden på denne linjen. Bruk en MVA-kode som finnes i firmaet, for "
        "eksempel fra tidligere dokumenter. Utelat VATCode på en artikkellinje. Da bruker Books artikkelens "
        "egen kode."
    ),
    "reason.field.1120.VECode": "Books kjenner ikke igjen denne leverandørkoden.",
    "reason.field.1142.ValidUntilDate": (
        "Books godtok ikke datoen tilbudet er gyldig til. Hvis denne datoen ble angitt via API-et (vises som "
        "2027-01-31), kan tilbudet ikke endres via API-et. Gjør endringen eller angi datoen direkte i "
        "Excellent Books."
    ),
    "reason.field.1218.CredInv": (
        "Fakturaen i CredInv tilhører en annen kunde. Bruk samme CustCode som på fakturaen."
    ),
    "reason.field.1218.OrdRow": (
        "Fakturaen i CredInv tilhører en annen kunde. Bruk samme CustCode som på fakturaen."
    ),
    "reason.field.1252.CUPNr": (
        "Dette firmaet bruker salgsordrenumre som numre på forhåndsbetalinger. Angi i stedet nummeret på en "
        "eksisterende salgsordre i OrderNr."
    ),
    "reason.field.1256.PayDeal": "Bruk et betalingsvilkår som er registrert i Books.",
    "reason.field.1290.PLReplCode": "Books kjenner ikke igjen prislisten som er angitt i PLReplCode.",
    "reason.field.1501432.RegNr1": (
        "Dette firmaet krever registreringsnummer (RegNr1) for kontakter som er firmaer. Angi firmaets "
        "registreringsnummer. Privatpersoner trenger ikke registreringsnummer."
    ),
    "reason.field.1545.Code": (
        "Ifølge Books er koden allerede i bruk. En prislistekode kan bare gjelde én liste, uansett datoer. "
        "Bruk en annen kode eller endre den eksisterende."
    ),
    "reason.field.1574.Quant": (
        "Books godtar ikke et negativt antall på denne linjen. På en kreditnota må antallet være positivt. "
        "Forbered kreditnotaen i IVVc med InvType 3 og fakturanummeret i CredInv, eller velg «Opprett "
        "kreditnota» fra den opprinnelige fakturaen."
    ),
    "reason.field.1582.CurncyCode": (
        "Books kjenner ikke igjen denne valutakoden. Bruk en valuta som firmaet har, slik som på tidligere "
        "dokumenter (for eksempel EUR eller USD)."
    ),
    "reason.field.1931.SalesAcc": "Books kjenner ikke igjen denne salgskontoen.",
    "reason.field.1951.VATCode": (
        "Ifølge Books mangler MVA-koden eller er ukjent. Bruk en MVA-kode som finnes i firmaet, for eksempel "
        "på tidligere dokumenter eller artikler."
    ),
    "reason.field.1969.ActType": "Books kjenner ikke igjen denne aktivitetstypen.",
    "reason.field.2072.CredInv": (
        "Fakturaen i CredInv må godkjennes i Excellent Books før den kan krediteres."
    ),
    "reason.field.2072.OrdRow": "Fakturaen i CredInv må godkjennes i Excellent Books før den kan krediteres.",
    "reason.field.20852.InvoiceNr": (
        "Innbetalingsdatoen er før fakturadatoen. Bruk datoen pengene kom inn (TransDate). Den kan ikke være "
        "før fakturadatoen."
    ),
    "reason.field.2130.SerNr": (
        "Books kan ikke godkjenne dette fordi personkortet mangler en nødvendig konto. For en utleggsrapport "
        "gjelder det kontoen for den ansattes utleggskrav. Angi kontoen på personkortet i Excellent Books og "
        "prøv å godkjenne på nytt."
    ),
    "reason.field.2210.ArtCode": (
        "Dette firmaet krever artikkelkode på alle linjer med antall eller pris. En linje med bare tekst "
        "(Spec) trenger ingen artikkel."
    ),
    "reason.field.2242.EndTime": (
        "Sluttiden er før starttiden. Angi en sluttid etter StartTime eller utelat sluttiden."
    ),
    "reason.field.25601.CustCode": "Books kjenner ikke igjen denne kundekoden.",
    "reason.field.30229.eMail": (
        "Books godtok ikke e-postadressen. Angi én adresse, for eksempel name@example.com."
    ),
    "reason.field.43020.StartDate": "Startdatoen er etter sluttdatoen. Angi datoene i riktig rekkefølge.",
    "reason.general.1010": "Ifølge Books mangler det en konto.",
    "reason.general.1011": "Books avviste bilaget fordi debet og kredit ikke er i balanse.",
    "reason.general.1053": "En dato som Books krever, mangler. Angi datoen Books ber om.",
    "reason.general.1102": (
        "Books avviste endringen av en godkjent post. Sjekk i Books hvordan du kan rette den."
    ),
    "reason.general.1125": "Books krever en kundekode.",
    "reason.general.1142": "Books godtok ikke en dato. Sjekk datoene på dokumentet.",
    "reason.general.1202": (
        "Books krever at utbetalingen er bestilt før den kan avstemmes. Bestill først utbetalingen i "
        "Excellent Books."
    ),
    "reason.general.1252": "Books fant ikke ordren det vises til. Sjekk ordrenummeret.",
    "reason.general.1256": "Books krever et betalingsvilkår.",
    "reason.general.1289": (
        "En betalingslinje uten faktura er en forhåndsbetaling. Angi salgsordren den gjelder (OrderNr), "
        "eller nummeret på forhåndsbetalingen (CUPNr) med tilhørende MVA-kode (VATCode)."
    ),
    "reason.general.1547": (
        "Ifølge Books er dette allerede registrert. En ny registrering ville gitt et duplikat. Det kan for "
        "eksempel være leverandørens fakturanummer. Sjekk om opplysningene allerede er registrert."
    ),
    "reason.general.1557": (
        "Books krever et dokumentnummer fra en nummerserie som dekker denne datoen. Sjekk nummerserien i "
        "Books og velg et nummer fra den."
    ),
    "reason.general.1985": (
        "Books oppdaterer lagerbeholdningen i datorekkefølge. Tidligere innleveranser venter på godkjenning "
        "(OK). Sjekk og godkjenn dem i Excellent Books. De kan vente på priser eller en faktura, og du kan "
        "ikke angre en godkjenning (OK) via denne tilkoblingen."
    ),
    "reason.general.20852": (
        "Books godtok ikke datoen fordi den er tidligere enn datoen på dokumentet den viser til."
    ),
    "reason.header.1120.ArtCode": "Books kjenner ikke igjen denne artikkelkoden.",
    "reason.header.1120.CustCode": "Books kjenner ikke igjen denne kundekoden.",
    "reason.named.1010": "Books krever en konto i {field}.",
    "reason.named.1053": "Books krever en dato i {field}. Angi datoen.",
    "reason.named.1142": "Books godtok ikke datoen i {field}. Sjekk datoen.",
    "record.actvc": "Aktivitet",
    "record.cuvc": "Kontakt",
    "record.expvc": "Utleggsrapport",
    "record.invc": "Artikkel",
    "record.ipvc": "Innbetaling",
    "record.ivvc": "Salgsfaktura",
    "record.opvc": "Utbetaling",
    "record.orvc": "Salgsordre",
    "record.pldefvc": "Prisliste",
    "record.plvc": "Pris",
    "record.povc": "Innkjøpsordre",
    "record.puvc": "Innleveranse",
    "record.qtvc": "Tilbud",
    "record.shvc": "Utleveranse",
    "record.trvc": "Bilag",
    "record.vivc": "Leverandørfaktura",
    "signin.company": "Firmaer i Books",
    "signin.company_invalid": (
        "Skriv inn hver firmakode én gang, uten mellomrom, for eksempel 1 eller MED. Firmanavn kan ikke "
        "inneholde komma eller semikolon."
    ),
    "signin.company_name": "Firmanavn (valgfritt)",
    "signin.company_name_heading": "Navn (valgfritt)",
    "signin.company_number": "Firmakode",
    "signin.company_number_heading": "Kode",
    "signin.writes_help": (
        "Én innstilling gjelder for alle typer endringer. En utbetaling til en leverandør lagres bare som "
        "utkast. KI-tjenesten kan verken bestille utbetalingen eller sende den til banken."
    ),
    "summary.already": "Allerede oppdatert.",
    "summary.approved": "Godkjent. Venter på lagring.",
    "summary.awaiting_approval": "Venter på godkjenning.",
    "summary.check": "Sjekk i Excellent Books.",
    "summary.confirmed": "Godkjent (OK).",
    "summary.executing": "Lagrer endringen.",
    "summary.partial": "Enkelte endringer ble ikke lagret.",
    "summary.receipt_unapproved": "Lagret. Godkjenn innleveransen i Excellent Books.",
    "summary.saved": "Lagret.",
    "summary.uncertain": (
        "Tilkoblingen kunne ikke bekrefte at endringen ble lagret. Sjekk i Excellent Books før du prøver "
        "igjen."
    ),
    "summary.unconfirmed": "Lagret, men ikke godkjent (OK).",
    "summary.unsaved": "Ikke lagret.",
    "value.*.action.approve": "godkjenning",
    "value.*.action.batch": "flere poster",
    "value.*.action.create": "ny post",
    "value.*.action.update": "endring",
    "value.cuvc.role.customer": "kunde",
    "value.cuvc.role.supplier": "leverandør",
    "value.cuvc.type.company": "firma",
    "value.cuvc.type.person": "privatperson",
    "value.invc.group.set by Excellent Books": "fastsatt av Excellent Books",
    "value.invc.item_type.stocked": "lagerført artikkel",
    "value.invc.unit.set by Excellent Books": "fastsatt av Excellent Books",
}
