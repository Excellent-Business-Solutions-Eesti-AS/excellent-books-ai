"""Person-facing text (sv). Run py -m tools.language_catalogue for the source pairs.

Fill TEXTS with "catalogue.key": "translated text" entries. Keep the English placeholders,
HTML tags and links. Preserve significant spaces, line breaks and GDPR list structure.
"""

TEXTS: dict[str, str] = {
    "message.year_after": "{day} ligger utanför räkenskapsåren i Books. Det sista slutar {end}. Books avvisar begäran tills du har lagt till räkenskapsåret.",
    "message.year_before": "{day} ligger utanför räkenskapsåren i Books. Det första börjar {start}. Books avvisar begäran tills du har lagt till räkenskapsåret.",
    "message.year_gap": "{day} ligger utanför räkenskapsåren i Books. Books avvisar begäran tills du har lagt till räkenskapsåret.",
    "message.year_after_draft": "{day} ligger utanför räkenskapsåren i Books. Det sista slutar {end}. Books sparar dokumentet, men du kan inte godkänna det förrän du har lagt till räkenskapsåret.",
    "message.year_before_draft": "{day} ligger utanför räkenskapsåren i Books. Det första börjar {start}. Books sparar dokumentet, men du kan inte godkänna det förrän du har lagt till räkenskapsåret.",
    "message.year_gap_draft": "{day} ligger utanför räkenskapsåren i Books. Books sparar dokumentet, men du kan inte godkänna det förrän du har lagt till räkenskapsåret.",
    "message.invoice_send": "Om företaget skickar e-fakturor automatiskt skickar Books även den här fakturan till kunden när du godkänner den. Det går inte att ångra utskicket.",
    "message.date_locked": "Books är låst till och med {day}. Books kan avvisa datumet på dokumentet.",
    "message.last_year": "Det sista räkenskapsåret i Books slutar {day}.",
    "message.series_end": "Nummerserierna för {name} gäller till och med {day}: {ranges}.",
    "message.receipt_delivery": "När du godkänner den här inleveransen kan kvantiteterna på en ej godkänd utleverans ändras. Det kan även påverka andra artiklar.",
    "message.receipt_deliveries": "När du godkänner den här inleveransen kan kvantiteterna på {count} ej godkända utleveranser ändras. Det kan även påverka andra artiklar.",
    "message.receipt_many": "När du godkänner den här inleveransen kan kvantiteterna på över 1 000 ej godkända utleveranser ändras. Det kan även påverka andra artiklar.",
    "message.bill_exists": "Leverantörsfaktura {invoice} har redan nummer {number} för den här leverantören. Om företagets inställning förbjuder samma nummer avvisar Books den nya fakturan.",
    "message.bill_contact": "Leverantörsfaktura {invoice} med nummer {number} finns redan på kontakt {contact}, som tillhör samma företag.",
    "message.also_receipt": "Faktura {invoice} finns redan på ej godkänd inbetalning {document} med beloppet {amount}.",
    "message.also_draft": "Leverantörsfaktura {invoice} finns redan på betalningsutkast {document} med beloppet {amount}.",
    "message.also_more": "Fler sådana rader: {n}.",
    "message.also_ordered": "Leverantörsfaktura {invoice} finns redan på beställd utbetalning {document} med beloppet {amount}. Utbetalningen väntar på godkännande.",
    "message.debt_closed": "Kund {customer} är stängd i Books. Books avvisar det här dokumentet.",
    "message.payer_for": "{payer} betalar för {customer}.",
    "message.payer_direct": "{payer} betalar för {customer}, men den här fakturan ligger kvar på {customer}. Books flyttar den inte till betalaren.",
    "message.payer_invoice": "Fakturan går till {payer}, som betalar för {customer}.",
    "message.hold_order": "Kontakt {contact} är markerad som ”Spärrad” i Books. Books sparar ordern men skapar ingen faktura från den förrän markeringen har tagits bort.",
    "message.hold_quotation": "Kontakt {contact} är markerad som ”Spärrad” i Books. Books sparar offerten. Om en order skapas från offerten skapar Books ingen faktura från ordern förrän markeringen har tagits bort.",
    "message.hold_invoice": "Kontakt {contact} är markerad som ”Spärrad” i Books. Books sparar fakturan, men den kan inte godkännas förrän markeringen har tagits bort.",
    "message.hold_confirm": "Kontakt {contact} är markerad som ”Spärrad” i Books. Fakturan kan inte godkännas i Books förrän markeringen har tagits bort.",
    "message.hold_from_order": "Kontakt {contact} är markerad som ”Spärrad” i Books. Books skapar ingen faktura från en order förrän markeringen har tagits bort och anger ingen orsak.",
    "message.hold_payer": "{contact} betalar för den här kunden och är markerad som ”Spärrad” i Books. Kontrollera det innan du godkänner fakturan.",
    "message.debt_overdue_one": "Kund {customer}: 1 förfallen faktura, {amount}, förfallodatum {day}.",
    "message.debt_overdue": "Kund {customer}: {count} förfallna fakturor, {amount}, äldsta förfallodatum {day}.",
    "message.debt_overdue_one_receipts": "Kund {customer}: 1 förfallen faktura, {amount}, förfallodatum {day}. Av beloppet finns {receipts} på inbetalningar som ingen har godkänt.",
    "message.debt_overdue_receipts": "Kund {customer}: {count} förfallna fakturor, {amount}, äldsta förfallodatum {day}. Av beloppet finns {receipts} på inbetalningar som ingen har godkänt.",
    "message.debt_credits": "Outnyttjade kreditfakturor för kund {customer}: {amount}.",
    "message.debt_limit": "Kund {customer}: kreditgräns {limit}, saldo {balance}.",
    "message.debt_limit_with": "Kund {customer}: kreditgräns {limit}, saldo {balance}, med det här dokumentet {after}.",
    "message.debt_limit_order": "Kund {customer}: kreditgräns {limit}, saldo {balance}, med hela ordern {after}.",
    "message.debt_limit_overdue": "Kund {customer}: kreditgräns {limit}, förfallet saldo {balance}.",
    "message.debt_orders_in": "I saldot ingår även order som ännu inte har fakturerats: {amount}.",
    "message.debt_orders_out": "Öppna order ingår inte i saldot.",
    "message.debt_orders_part": "Delvis fakturerade order som inte ingår i saldot: {n}.",
    "message.debt_limit_card": "Den här gränsen kommer från kontaktkortet. Datumstyrda gränser har inte kontrollerats.",
    "message.debt_limit_refuse": "På grund av företagets inställning avvisar Books ett dokument som överskrider kreditgränsen.",
    "message.debt_limit_warn": "På grund av företagets inställning varnar Books för ett dokument som överskrider kreditgränsen.",
    "message.debt_limit_any": "Enligt företagets regel stoppas krediten så snart en enda faktura är förfallen.",
    "message.debt_note": "Varning vid försäljning på kortet för {customer}: ”{note}”",
    "series.IV": "försäljningsfakturor",
    "series.IVCash": "kassafakturor",
    "series.IP": "inbetalningar",
    "series.VI": "leverantörsfakturor",
    "series.OP": "utbetalningar",
    "series.TR": "verifikat",
    "series.OR": "försäljningsorder",
    "series.QT": "offerter",
    "series.PO": "inköpsorder",
    "series.PU": "inleveranser",
    "series.SH": "utleveranser",
    "series.SD": "lageruttag",
    "series.StockMov": "”Lagertrans”",
    "series.Ret": "returnerade varor",
    "series.RetPU": "”Returnerade varor leverantör”",
    "series.StockTake": "lagerinventeringar",
    "series.Exp": "utläggsrapporter",
    "series.CO": "avtal",
    "series.CLIn": "kontant in",
    "series.CLOut": "kontant ut",
    "series.Prod": "produktioner",
    "series.SVO": "serviceorder",
    "series.WO": "arbetsorder",
    "series.PR": "projekt",
    "cmp.order.title": "Status för försäljningsorder",
    "cmp.order.question": "Var har ordern fastnat? Vilka order är försenade? Hur långt har vi kommit med våra öppna order?",
    "cmp.order.spec.order": "Ett försäljningsordernummer utan andra val",
    "cmp.order.spec.customer": "Kundkod för översikten",
    "cmp.order.spec.late": "Visa bara försenade order i översikten",
    "cmp.order.combine": "Ange bara ordernumret. Använd customer och late bara i översikten.",
    "cmp.order.number": "Ange numret på en försäljningsorder.",
    "cmp.order.code": "Ange en kundkod.",
    "cmp.order.boolean": "Ange yes eller no för late.",
    "cmp.order.no_sum": "Här går det inte att summera antal för olika artiklar.",
    "cmp.order.missing": "Det gick inte att hitta order {n}.",
    "cmp.order.narrow": "Be om order för en kund.",
    "cmp.order.unread": "Det gick inte att läsa {reg}.",
    "cmp.order.item": "Artikel",
    "cmp.order.name": "Namn",
    "cmp.order.ordered": "Beställt",
    "cmp.order.on": "På utleveranser",
    "cmp.order.delivered": "Levererat",
    "cmp.order.invoiced": "Fakturerat",
    "cmp.order.left": "Kvar att leverera",
    "cmp.order.order": "Order",
    "cmp.order.customer": "Kund",
    "cmp.order.date": "Orderdatum",
    "cmp.order.plan": "Planerat leveransdatum",
    "cmp.order.stage": "Status",
    "cmp.order.days": "Försening (dagar)",
    "cmp.order.closed": "Stängd",
    "cmp.order.empty": "Inga rader med positivt antal",
    "cmp.order.none": "Ingen utleverans",
    "cmp.order.pending": "Utleverans ej godkänd",
    "cmp.order.partial": "Delvis levererad",
    "cmp.order.full": "Inget kvar att leverera",
    "cmp.order.unbilled.one": "Inget kvar att leverera, inte slutfakturerad: {count}",
    "cmp.order.unbilled.few": "Inget kvar att leverera, inte slutfakturerade: {count}",
    "cmp.order.unbilled.many": "Inget kvar att leverera, inte slutfakturerade: {count}",
    "cmp.order.done": "Klar",
    "cmp.order.unknown": "Okänd leveransstatus",
    "cmp.order.zero": "Inget fakturerat",
    "cmp.order.zero_quantity": "Fakturerat antal 0",
    "cmp.order.credit_possible": "En kreditfaktura kan ha minskat det fakturerade antalet.",
    "cmp.order.open_one": "Öppna en order för att se varför.",
    "cmp.order.some": "Delvis fakturerad",
    "cmp.order.all": "Helt fakturerad",
    "cmp.order.start.closed": "Order {n} är stängd. Books skapar ingen utleverans från en stängd order.",
    "cmp.order.start.empty": "Order {n} har inga rader med ett antal över 0.",
    "cmp.order.start.none": "Ingen utleverans har skapats för order {n}. Kvar att leverera: {left} ({rows}).",
    "cmp.order.waiting": "Order {n}. Kvar att leverera: {left} ({rows}).",
    "cmp.order.start.partial": "Levererat {done} av {q}. Kvar att leverera: {left} ({rows}).",
    "cmp.order.back": "Levererat {done} av {q}. Returnerat: {qty} (retur {numbers}). Kvar att leverera: {left} ({rows}).",
    "cmp.order.returns": "Returer {numbers}: totalt {qty} i retur. Levererat {done} av {q}. Kvar att leverera: {left} ({rows}).",
    "cmp.order.start.zero": "Det finns inget kvar att leverera. Ingen faktura har skapats.",
    "cmp.order.start.some": "Det finns inget kvar att leverera. Fakturerat {inv} av {q}.",
    "cmp.order.start.all": "Det finns inget kvar att leverera eller fakturera på order {n}.",
    "cmp.order.start.confirm": "Det finns inget kvar att leverera eller fakturera. {invoices}",
    "cmp.order.hold": "Antal på ej godkända utleveranser enligt ordern: {held}.",
    "cmp.order.step.none": "Nästa steg är att skapa utleveransen.",
    "cmp.order.step.pending": "Nästa steg är att godkänna utleveransen.",
    "cmp.order.step.partial": "Nästa steg är att skapa en utleverans för resten.",
    "cmp.order.step.zero": "Nästa steg är att skapa fakturan.",
    "cmp.order.step.some": "Nästa steg är att fakturera resten.",
    "cmp.order.step.confirm": "Nästa steg är att godkänna fakturan.",
    "cmp.order.check_returns": "I den här listan kontrolleras inga returer. Öppna en order för att se returerna.",
    "cmp.order.ahead.one": "Fakturerat men inte levererat: {qty}.",
    "cmp.order.ahead.few": "Fakturerat men inte levererat: {qty}.",
    "cmp.order.ahead.many": "Fakturerat men inte levererat: {qty}.",
    "cmp.order.link": "Utleverans {n} är kopplad till ordern men saknar antal för de rader som väntar på leverans.",
    "cmp.order.links": "Utleveranserna {n} är kopplade till ordern men saknar antal för de rader som väntar på leverans.",
    "cmp.order.advance": "Förskottsfaktura {n} är kopplad till ordern. Den ingår inte i det fakturerade antalet.",
    "cmp.order.collective": "Faktura {n} är en samlingsfaktura som även omfattar order {others}.",
    "cmp.order.collective_many": "Samlingsfaktura {n} omfattar även följande order: {others}.",
    "cmp.order.credited": "Faktura {n} (kreditfaktura {credit}). Kreditfakturan syns inte i det fakturerade antalet på ordern.",
    "cmp.order.credit_link": "Faktura {n} (kreditfaktura {credit}).",
    "cmp.order.absent": "Ordern visar ett fakturerat antal på {qty}. Ingen faktura med det här ordernumret hittades.",
    "cmp.order.planned_text": "Planerad leverans: {text}.",
    "cmp.order.no_late": "Här sparar Books planerade leveransdatum som text. Därför går det inte att lista försenade order.",
    "cmp.order.drift": "Antalen på ordern stämmer inte med motsvarande antal på dokumenten. Statusen ovan bygger på orderns siffror. Orderrader att kontrollera: {rows}. Kontrollera även funktionen ”Räkna om ordrar”.",
    "cmp.order.delivery": "Utleverans",
    "cmp.order.invoice": "Faktura",
    "cmp.order.cash": "Kontantfaktura",
    "cmp.order.prepay": "Förskottsfaktura",
    "cmp.order.credit": "Kreditfaktura",
    "cmp.order.interest": "Räntefaktura",
    "cmp.order.other": "Dokument",
    "cmp.order.return": "Returnerade varor",
    "cmp.order.ok": "godkänd: ja",
    "cmp.order.draft": "godkänd: nej",
    "cmp.order.document": "{kind} {number}, {state}",
    "cmp.order.rows.one": "{count} rad",
    "cmp.order.rows.few": "{count} rader",
    "cmp.order.rows.many": "{count} rader",
    "cmp.order.hold.one": "Utleverans {numbers} har skapats men är inte godkänd. Den binder {held}.",
    "cmp.order.hold.few": "Utleveranserna {numbers} har skapats men är inte godkända. De binder sammanlagt {held}.",
    "cmp.order.hold.many": "Utleveranserna {numbers} har skapats men är inte godkända. De binder sammanlagt {held}.",
    "cmp.order.draft.one": "Faktura {numbers} är inte godkänd.",
    "cmp.order.draft.few": "Fakturorna {numbers} är inte godkända.",
    "cmp.order.draft.many": "Fakturorna {numbers} är inte godkända.",
    "cmp.order.over.one": "På {count} rad har mer levererats eller fakturerats än vad som beställts.",
    "cmp.order.over.few": "På {count} rader har mer levererats eller fakturerats än vad som beställts.",
    "cmp.order.over.many": "På {count} rader har mer levererats eller fakturerats än vad som beställts.",
    "cmp.order.late.one": "Planerat leveransdatum var {day}, för {count} dag sedan.",
    "cmp.order.late.few": "Planerat leveransdatum var {day}, för {count} dagar sedan.",
    "cmp.order.late.many": "Planerat leveransdatum var {day}, för {count} dagar sedan.",
    "cmp.order.excluded.one": "Ytterligare {count} dokument har samma ordernummer men är ogiltigt eller stämmer inte med ordern. Det räknas inte med.",
    "cmp.order.excluded.few": "Ytterligare {count} dokument har samma ordernummer men är ogiltiga eller stämmer inte med ordern. De räknas inte med.",
    "cmp.order.excluded.many": "Ytterligare {count} dokument har samma ordernummer men är ogiltiga eller stämmer inte med ordern. De räknas inte med.",
    "cmp.order.more.one": "och ytterligare {count}",
    "cmp.order.more.few": "och ytterligare {count}",
    "cmp.order.more.many": "och ytterligare {count}",
    "cmp.order.open.one": "Books har markerat {count} order som öppen.",
    "cmp.order.open.few": "Books har markerat {count} order som öppna.",
    "cmp.order.open.many": "Books har markerat {count} order som öppna.",
    "cmp.order.past.one": "Planerat leveransdatum har passerat för {count} order",
    "cmp.order.past.few": "Planerat leveransdatum har passerat för {count} order",
    "cmp.order.past.many": "Planerat leveransdatum har passerat för {count} order",
    "cmp.order.undated.one": "{count} order saknar planerat leveransdatum",
    "cmp.order.undated.few": "{count} order saknar planerat leveransdatum",
    "cmp.order.undated.many": "{count} order saknar planerat leveransdatum",
    "cmp.order.old.one": "{count} order utan planerat leveransdatum är äldre än 30 dagar.",
    "cmp.order.old.few": "{count} order utan planerat leveransdatum är äldre än 30 dagar.",
    "cmp.order.old.many": "{count} order utan planerat leveransdatum är äldre än 30 dagar.",
    "cmp.order.text.one": "På {count} order anges planerad leverans som text.",
    "cmp.order.text.few": "På {count} order anges planerad leverans som text.",
    "cmp.order.text.many": "På {count} order anges planerad leverans som text.",
    "cmp.goods.title": "Lagersaldo för en artikel",
    "cmp.goods.question": "Hur mycket av artikeln finns i lager? Hur mycket är ledigt och hur mycket är beställt? Vart tog varorna vägen?",
    "cmp.goods.waiting": "Ej godkända lagerdokument",
    "cmp.goods.held": "Vilka lagerdokument är inte godkända och vad binder de?",
    "cmp.goods.item": "Artikelkod",
    "cmp.goods.warehouse": "Lagerställe",
    "cmp.goods.history": "Visa historik (yes/no)",
    "cmp.goods.kind": "Dokumenttyp",
    "cmp.goods.bad": "Ange en kod i fältet ”{field}”.",
    "cmp.goods.choose": "Välj ett av följande värden för ”{field}”: {choices}.",
    "cmp.goods.unknown": "Artikeln hittades inte. Använd find_records i registret INVc för att hitta koden med hjälp av namnet.",
    "cmp.goods.stock": "I lager",
    "cmp.goods.deliveries": "På ej godkända utleveranser",
    "cmp.goods.reserved": "Reserverat",
    "cmp.goods.free": "Ledigt",
    "cmp.goods.sales": "På försäljningsorder",
    "cmp.goods.purchases": "På inköpsorder",
    "cmp.goods.total": "Totalt",
    "cmp.goods.date": "Datum",
    "cmp.goods.document": "Dokument",
    "cmp.goods.number": "Nummer",
    "cmp.goods.in": "In",
    "cmp.goods.out": "Ut",
    "cmp.goods.days": "Dagar",
    "cmp.goods.rows": "Rader",
    "cmp.goods.contents": "Vad dokumentet binder",
    "cmp.goods.effect": "Effekt",
    "cmp.goods.no_sum": "Lagertabellen visar redan totalsummorna. Använd värdet i kolumnen ”Ledigt”.",
    "cmp.goods.unread": "Det gick inte att läsa uppgifter för ”{name}” ({reg}).",
    "cmp.goods.none": "Books har inga lagerposter för artikel {code}.",
    "cmp.goods.empty": "Inga lagerposter på lagerställe {wh}.",
    "cmp.goods.0": "en normal artikel",
    "cmp.goods.2": "en strukturartikel",
    "cmp.goods.3": "en tjänst",
    "cmp.goods.nonstock": "{code} är {kind}. Books lagerför inte den här artikeln.",
    "cmp.goods.single": "{q} i lager på {wh}",
    "cmp.goods.multiple": "totalt {q} i lager.",
    "cmp.goods.place": "{wh}: {q} i lager",
    "cmp.goods.all": ", och allt finns på ej godkända utleveranser, så det lediga saldot är 0",
    "cmp.goods.on_delivery": ", {q} på ej godkända utleveranser",
    "cmp.goods.set_aside": ", reserverat: {q}",
    "cmp.goods.available": ", ledigt: {q}",
    "cmp.goods.short": "Det saknas {q} på lagerställe {wh}.",
    "cmp.goods.formula": "Det lediga saldot är lagersaldot minus antalet på ej godkända utleveranser och minus det reserverade antalet. Om en reservation redan ingår i en utleverans dras den bara av en gång. Anslutningen beräknar det lediga saldot. Books har inte den uppgiften.",
    "cmp.goods.shipments": "Ej godkända utleveranser: {items}.",
    "cmp.goods.delivery": "{n} ({date}antal {q})",
    "cmp.goods.zero": "På utleverans {n} är antalet för den här artikeln nu 0.",
    "cmp.goods.orders": "Kvar att leverera på försäljningsorder: {items}.",
    "cmp.goods.sale": "{n} ({date}{left} av {q}{detail})",
    "cmp.goods.on_draft": ", {q} på en ej godkänd utleverans",
    "cmp.goods.purchase": "Inköpsorder {n}{date}: återstår att ta emot {q}",
    "cmp.goods.list_date": "{day}, ",
    "cmp.goods.dated": " ({day})",
    "cmp.goods.planned": ", planerad leverans {day}",
    "cmp.goods.unconfirmed": ", ej godkänd",
    "cmp.goods.undated": ". Planerat leveransdatum saknas, så Books visar inte när varorna kommer",
    "cmp.goods.reservation": "Reservation {n} på lagerställe {wh}: {q}",
    "cmp.goods.pending": "Väntar på godkännande: {items}.",
    "cmp.goods.transfer": "{q} från {wh} till {to}",
    "cmp.goods.more": "(visas inte: {n})",
    "cmp.goods.negative": "Saldot på lagerställe {wh} är negativt: {q}.",
    "cmp.goods.closed.one": "Artikelkortet är stängt, men det finns fortfarande {q} i lager.",
    "cmp.goods.closed.few": "Artikelkortet är stängt, men det finns fortfarande {q} i lager.",
    "cmp.goods.closed.many": "Artikelkortet är stängt, men det finns fortfarande {q} i lager.",
    "cmp.goods.varieties": "Artikeln har varianter. Order och utleveranser för artikelvarianterna ingår inte i siffrorna.",
    "cmp.goods.rewrite": "När en inleverans godkänns räknar Books om kvantiteterna på ej godkända utleveranser. En utleverans visar ett lägre antal än motsvarande orderrad.",
    "cmp.goods.numbers": "Serie- eller batchnummer i lager",
    "cmp.goods.second": "Books visar {b} {unit2} i den andra enheten",
    "cmp.goods.history_name": "Artikelhistorik",
    "cmp.goods.long": "Historiken är lång. Bara de senaste {months} månaderna visas. Lagersaldot har inte jämförts med historiken.",
    "cmp.goods.mismatch": "Books visar {a} på lagerställe {wh}, men lagerposterna ger totalt {h}. Uppgifterna visar inte vilket tal som stämmer. Be din konsult kontrollera det.",
    "cmp.goods.no_receipt": "Artikelhistoriken visar ingen godkänd inleverans.",
    "cmp.goods.invoice": "Faktura {n} drog av {q} direkt från lagersaldot.",
    "cmp.goods.invoice_in": "Faktura {n} lade till {q} i lagret.",
    "cmp.goods.counted": "Lagerinventering: räknat antal {q}",
    "cmp.goods.stocktake": "lagerinventering {n}, räknat antal {q}",
    "cmp.goods.count": "En lagerinventering visar hur mycket som räknats. Den ändrar inte lagersaldot i sig.",
    "cmp.goods.movements": "Lagerrörelser hittills: {items}.",
    "cmp.goods.window": "Lagerrörelser de senaste {months} månaderna: {items}.",
    "cmp.goods.latest": "Senaste lagerrörelserna: {items}.",
    "cmp.goods.both": "{a} in och {b} ut",
    "cmp.goods.SHVc.plural": "utleveranser",
    "cmp.goods.PUVc.plural": "inleveranser",
    "cmp.goods.StockMovVc.plural": "lagertrans",
    "cmp.goods.SDVc.plural": "lageruttag",
    "cmp.goods.RetVc.short": "retur från kund",
    "cmp.goods.RetPUVc.short": "retur till leverantör",
    "cmp.goods.RetVc.plural": "returer från kunder",
    "cmp.goods.RetPUVc.plural": "returer till leverantörer",
    "cmp.goods.IVVc.plural": "fakturor",
    "cmp.goods.SRVc.plural": "lageromvärderingar",
    "cmp.goods.ProdVc.plural": "produktioner",
    "cmp.goods.ProdOperationVc.plural": "produktionsoperationer",
    "cmp.goods.IVCashVc.plural": "kassafakturor",
    "cmp.goods.SHVc": "Utleverans",
    "cmp.goods.PUVc": "Inleverans",
    "cmp.goods.StockMovVc": "Lagertrans",
    "cmp.goods.SDVc": "Lageruttag",
    "cmp.goods.RetVc": "Returnerade varor",
    "cmp.goods.RetPUVc": "Returnerade varor leverantör",
    "cmp.goods.StockTakeVc": "Lagerinventering",
    "cmp.goods.IVVc": "Faktura",
    "cmp.goods.SRVc": "Lageromvärdering",
    "cmp.goods.ProdVc": "Produktion",
    "cmp.goods.ProdOperationVc": "Produktionsoperation",
    "cmp.goods.IVCashVc": "Kassafaktura",
    "cmp.goods.hold.SHVc": "tas ut ur lagret vid godkännande",
    "cmp.goods.hold.PUVc": "ännu inte i lager",
    "cmp.goods.hold.StockMovVc": "ännu inte mottaget",
    "cmp.goods.hold.SDVc": "ännu inte bokfört som lageruttag",
    "cmp.goods.hold.RetVc": "ännu inte återfört till lagret",
    "cmp.goods.hold.RetPUVc": "ännu inte uttaget ur lagret",
    "cmp.goods.hold.StockTakeVc": "visar räknat antal utan att ändra lagersaldot",
    "cmp.goods.header.one": "{count} lagerdokument är inte godkänt",
    "cmp.goods.header.few": "{count} lagerdokument är inte godkända",
    "cmp.goods.header.many": "{count} lagerdokument är inte godkända",
    "cmp.goods.SHVc.one": "{count} utleverans",
    "cmp.goods.SHVc.few": "{count} utleveranser",
    "cmp.goods.SHVc.many": "{count} utleveranser",
    "cmp.goods.PUVc.one": "{count} inleverans",
    "cmp.goods.PUVc.few": "{count} inleveranser",
    "cmp.goods.PUVc.many": "{count} inleveranser",
    "cmp.goods.StockMovVc.one": "{count} dokument i ”Lagertrans”",
    "cmp.goods.StockMovVc.few": "{count} dokument i ”Lagertrans”",
    "cmp.goods.StockMovVc.many": "{count} dokument i ”Lagertrans”",
    "cmp.goods.SDVc.one": "{count} lageruttag",
    "cmp.goods.SDVc.few": "{count} lageruttag",
    "cmp.goods.SDVc.many": "{count} lageruttag",
    "cmp.goods.RetVc.one": "{count} retur från kund",
    "cmp.goods.RetVc.few": "{count} returer från kunder",
    "cmp.goods.RetVc.many": "{count} returer från kunder",
    "cmp.goods.RetPUVc.one": "{count} retur till leverantör",
    "cmp.goods.RetPUVc.few": "{count} returer till leverantörer",
    "cmp.goods.RetPUVc.many": "{count} returer till leverantörer",
    "cmp.goods.StockTakeVc.one": "{count} lagerinventering",
    "cmp.goods.StockTakeVc.few": "{count} lagerinventeringar",
    "cmp.goods.StockTakeVc.many": "{count} lagerinventeringar",
    "cmp.goods.promised": "Utleveranserna binder följande antal: {items}. När en utleverans godkänns minskar Books lagersaldot för varje lagerförd artikel med det antal som anges på utleveransen.",
    "cmp.goods.oldest": "äldsta {day}",
    "cmp.goods.partial": "Listan är ofullständig.",
    "cmp.goods.wait": "Ibland väntar man med att godkänna ett dokument, till exempel tills priserna är kända.",
    "cmp.year.menu.maintenance": "Gott nytt år!",
    "cmp.year.menu.years": "Räkenskapsår",
    "cmp.year.menu.locking": "Låsningar",
    "cmp.year.menu.series": "Nummerserier -",
    "cmp.year.title": "Redo för det nya året",
    "cmp.year.question": "Är vi redo för det nya året?",
    "cmp.year.date": "Datum",
    "cmp.year.bad_date": "Ange ett datum i det nya räkenskapsåret i formatet YYYY-MM-DD.",
    "cmp.year.what": "Kontrollpunkt",
    "cmp.year.state": "Status",
    "cmp.year.detail": "Förklaring",
    "cmp.year.action": "Vad du behöver göra",
    "cmp.year.missing": "saknas",
    "cmp.year.overlaps": "överlappar",
    "cmp.year.ends": "löper ut",
    "cmp.year.partly": "delvis",
    "cmp.year.blocks": "spärrar",
    "cmp.year.check": "kontrollera",
    "cmp.year.ok": "i ordning",
    "cmp.year.info": "för kännedom",
    "cmp.year.ready": "Såvitt jag kan se är allt klart till {day}.",
    "cmp.year.partial": "Av det jag kunde kontrollera saknas inget för {day}. Inte kontrollerat: {number}.",
    "cmp.year.todo.one": "Allt är inte klart till {day}. Det återstår {count} uppgift.",
    "cmp.year.todo.few": "Allt är inte klart till {day}. Det återstår {count} uppgifter.",
    "cmp.year.todo.many": "Allt är inte klart till {day}. Det återstår {count} uppgifter.",
    "cmp.year.unknown": "Jag hittade inte räkenskapsårets startdatum.",
    "cmp.year.unread": "Jag kunde inte kontrollera {name} ({reg}).",
    "cmp.year.manual": "Kontrollera i Books.",
    "cmp.year.fiscal": "Räkenskapsår",
    "cmp.year.absent": "Det finns inget räkenskapsår för {day}.",
    "cmp.year.current": "Räkenskapsåret började {day} men saknas i Books.",
    "cmp.year.none_set": "Inga räkenskapsår har lagts in i Books.",
    "cmp.year.gap": "Det finns ett glapp mellan räkenskapsåren.",
    "cmp.year.overlap": "Räkenskapsåren överlappar varandra.",
    "cmp.year.confirm": "Books kan inte godkänna dokument för det här året.",
    "cmp.year.dates": "Kontrollera datumen under {years}.",
    "cmp.year.add": "Lägg till året under {years}.",
    "cmp.year.series": "Nummerserier",
    "cmp.year.none": "Ingen nummerserie löper ut. Du behöver inte lägga till något.",
    "cmp.year.continue": "Nummerserier i bruk {before}: {old}, {day}: {new}.",
    "cmp.year.until": "Löper ut {day}: {ranges}.",
    "cmp.year.extend": "Lägg till en nummerserie för det nya året.",
    "cmp.year.extend_many": "Lägg till de nummerserier som saknas manuellt.",
    "cmp.year.vat": "Momskoder",
    "cmp.year.valid.one": "Jag kontrollerade {count} momskod. Den fortsätter att gälla.",
    "cmp.year.valid.few": "Jag kontrollerade {count} momskoder. Ingen löper ut.",
    "cmp.year.valid.many": "Jag kontrollerade {count} momskoder. Ingen löper ut.",
    "cmp.year.successor": "Kontrollera vilka koder du ska använda framöver.",
    "cmp.year.lock": "Låst till och med {day}.",
    "cmp.year.blocked": "Books avvisar dokument med datum {day} eller tidigare.",
    "cmp.year.forward": "Rådgör med den som sköter bokföringen. Datumet kan bara flyttas framåt.",
    "cmp.year.unlocked": "Ingen månad är låst.",
    "cmp.year.documents": "Godkända: {yes}, ej godkända: {no}. {samples}",
    "cmp.year.wait": "Väntar på att räkenskapsåret läggs till.",
    "cmp.year.steps": "System > Funktioner > Underhåll > “{maintenance}” lägger till året och nummerserierna. Om du vill lägga till året manuellt öppnar du Redovisning > Inställningar > {years}. Om ett register har flera nummerserier lägger du till dem manuellt. Anslutningen kan inte ändra inställningarna.",
    "cmp.year.bank": "Om du använder bankkoppling, e-fakturor eller ett annat anslutet system behöver du lägga till det nya året innan det gamla tar slut.",
    "cmp.year.scope": "Jag kontrollerade inte nummerserier på personkortet, inställningen ”Löpnummerstandard”, inställningen för förskott, inställningen ”Perioder”, resultatkontot eller inställningar och nummerserier för löner. Se guiden på estniska – {link}",
    "cmp.year.IVCash": "kassafakturor",
    "cmp.year.SD": "lageruttag",
    "cmp.year.StockMov": "lagertrans",
    "cmp.year.Ret": "returnerade varor",
    "cmp.year.RetPU": "returnerade varor leverantör",
    "cmp.year.StockTake": "lagerinventering",
    "cmp.year.CO": "avtal",
    "cmp.year.CLIn": "kontant in",
    "cmp.year.CLOut": "kontant ut",
    "cmp.year.Prod": "produktion",
    "cmp.year.SVO": "serviceorder",
    "cmp.year.WO": "arbetsorder",
    "cmp.year.PR": "projekt",
    "cmp.year.rate": "Växelkurs {day}, {code}",
    "cmp.year.rate_ok": "OK",
    "cmp.year.rate_count": "Registrerade växelkurser för {day}: {n} av {total}.",
    "cmp.year.not_yet": "ännu ej registrerad",
    "cmp.year.rate_action": "Registrera kurserna under System > Register > Växelkurser.",
    "cmp.year.rate_note": "Om kursen för det datumet saknas använder Books den senaste kursen före det datumet, oftast utan att varna. Jag kontrollerar kursdatum och kursändringar. Kontrollen omfattar inte förskott till leverantörer eller konton som saknar valuta på kontokortet. {link}",
    "cmp.year.rate_unread": "Det gick inte att kontrollera följande: {name}.",
    "cmp.year.sales": "Obetalda försäljningsfakturor",
    "cmp.year.purchases": "Obetalda leverantörsfakturor",
    "cmp.year.prepayments": "Förskott från kunder",
    "cmp.year.accounts": "Valutakonton",
    "cmp.year.base": "basvalutor",
    "cmp.year.base_rates": "Basvalutakurser",
    "cmp.year.rates": "växelkurser",
    "cmp.year.base_action": "Kontrollera kursen mellan basvalutorna i Books.",
    "cmp.year.age.one": "{count} dag tidigare",
    "cmp.year.age.few": "{count} dagar tidigare",
    "cmp.year.age.many": "{count} dagar tidigare",
    "cmp.year.no_rate": "Jag hittade ingen kurs fram till och med det här datumet",
    "cmp.year.jump": "Kursen ändrades med mer än 8 %",
    "cmp.year.old": "Över en vecka gammal vid årets slut",
    "cmp.accrual.title": "Periodiseringar som skulle ha bokförts",
    "cmp.accrual.question": "Vilka periodiseringsrader skulle redan ha bokförts?",
    "cmp.accrual.spec.date": "Bokföringsdatum till och med (standard: i går)",
    "cmp.accrual.spec.from": "Startdatum för simuleringar",
    "cmp.accrual.simulation": "Simulering",
    "cmp.accrual.origin": "Underlag",
    "cmp.accrual.due": "Bokföringsdatum",
    "cmp.accrual.amount": "Belopp",
    "cmp.accrual.note": "Anmärkning",
    "cmp.accrual.as_of": "Periodiseringar som skulle ha bokförts till och med {day}",
    "cmp.accrual.bad": "Ange datum som YYYY-MM-DD. Startdatumet får inte vara senare än dagens datum eller det valda slutdatumet.",
    "cmp.accrual.years": "Jag hittade inte föregående räkenskapsår. Ange startdatum för simuleringarna.",
    "cmp.accrual.unread": "Det gick inte att kontrollera {name}.",
    "cmp.accrual.simulations": "posterna i simuleringarna (läsgräns 5 000 simuleringar)",
    "cmp.accrual.older": "antalet äldre simuleringar",
    "cmp.accrual.locks": "verifikatlåsningen",
    "cmp.accrual.purchase": "Leverantörsfaktura",
    "cmp.accrual.sales": "Faktura",
    "cmp.accrual.missing": "Fakturan hittades inte",
    "cmp.accrual.unchecked": "Fakturan har inte kontrollerats",
    "cmp.accrual.invalid": "Makulerad faktura",
    "cmp.accrual.credit": "Kreditfaktura",
    "cmp.accrual.stage": "Bokslutsjustering, steg {n}",
    "cmp.accrual.difference": "Debet och kredit skiljer sig med {amount}",
    "cmp.accrual.locked": "Låst månad",
    "cmp.accrual.outside": "Datumet ligger utanför räkenskapsåren i Books",
    "cmp.accrual.due_count.one": "{count} periodisering skulle ha bokförts ({total}). Från leverantörsfakturor: {p} ({purchase}). Från försäljningsfakturor: {s} ({sales}). Bokföringsdatumet var {oldest}.",
    "cmp.accrual.due_count.few": "{count} periodiseringar skulle ha bokförts ({total}). Från leverantörsfakturor: {p} ({purchase}). Från försäljningsfakturor: {s} ({sales}). Tidigaste bokföringsdatum var {oldest}.",
    "cmp.accrual.due_count.many": "{count} periodiseringar skulle ha bokförts ({total}). Från leverantörsfakturor: {p} ({purchase}). Från försäljningsfakturor: {s} ({sales}). Tidigaste bokföringsdatum var {oldest}.",
    "cmp.accrual.none": "I de simuleringar jag kontrollerade finns inga fakturabaserade periodiseringar som skulle ha bokförts.",
    "cmp.accrual.drafts.one": "{count} post ({total}) saknar faktura. Bokföringsdatumet var {oldest}. Kontrollera före bokföring. Det kan vara ett utkast eller en plan.",
    "cmp.accrual.drafts.few": "Ytterligare {count} poster ({total}) finns i simuleringar utan fakturaunderlag ({sims}). Tidigaste bokföringsdatum var {oldest}. Kontrollera före bokföring. Det kan vara utkast eller planer.",
    "cmp.accrual.drafts.many": "Ytterligare {count} poster ({total}) finns i simuleringar utan fakturaunderlag ({sims}). Tidigaste bokföringsdatum var {oldest}. Kontrollera före bokföring. Det kan vara utkast eller planer.",
    "cmp.accrual.uneven.one": "Books kan inte skapa ett balanserat verifikat för {count} post. Debet och kredit skiljer sig åt.",
    "cmp.accrual.uneven.few": "Books kan inte skapa balanserade verifikat för {count} poster. Debet och kredit skiljer sig åt.",
    "cmp.accrual.uneven.many": "Books kan inte skapa balanserade verifikat för {count} poster. Debet och kredit skiljer sig åt.",
    "cmp.accrual.stages.one": "Listan visar {count} bokslutsjustering separat.",
    "cmp.accrual.stages.few": "Listan visar {count} bokslutsjusteringar separat.",
    "cmp.accrual.stages.many": "Listan visar {count} bokslutsjusteringar separat.",
    "cmp.accrual.range": "Jag kontrollerade simuleringar daterade från {day}. Ange ett tidigare startdatum för att ta med äldre simuleringar.",
    "cmp.accrual.older_count.one": "Det finns {count} äldre simulering i Books.",
    "cmp.accrual.older_count.few": "Äldre simuleringar i Books: {count}.",
    "cmp.accrual.older_count.many": "Äldre simuleringar i Books: {count}.",
    "cmp.accrual.menu": "Bokför via Redovisning > Register > Simuleringar > Skapa > Skapa transaktion eller Redovisning > Funktioner > Underhåll > Skapa periodiseringsverifikat.",
    "cmp.change.name": "Varför kan den här fakturan inte ändras",
    "cmp.change.question": "Varför kan jag inte ändra faktura 1023? Kan godkännandet tas bort?",
    "cmp.change.spec.invoice": "Fakturanummer",
    "cmp.change.spec.side": "sales = försäljningsfaktura (standard), purchases = leverantörsfaktura",
    "cmp.change.sales": "Försäljningsfaktura",
    "cmp.change.purchases": "Leverantörsfaktura",
    "cmp.change.bad": "Ange ett fakturanummer. För en leverantörsfaktura anger du även side = purchases.",
    "cmp.change.title_sale": "Kan försäljningsfaktura {number} ändras?",
    "cmp.change.title_purchase": "Kan leverantörsfaktura {number} ändras?",
    "cmp.change.finding": "Iakttagelse",
    "cmp.change.document": "Dokument",
    "cmp.change.means": "Vad det betyder",
    "cmp.change.do": "Vad du kan göra",
    "cmp.change.missing_sale": "Jag hittade inte försäljningsfaktura {number}. För en leverantörsfaktura anger du side = purchases.",
    "cmp.change.missing_purchase": "Jag hittade inte leverantörsfaktura {number}. För en försäljningsfaktura utelämnar du side.",
    "cmp.change.unread_sale": "Jag kunde inte läsa försäljningsfaktura {number}.",
    "cmp.change.unread_purchase": "Jag kunde inte läsa leverantörsfaktura {number}.",
    "cmp.change.open": "Faktura {number} är inte godkänd, så den kan ändras. Om Books avvisar ändringen kan det bero på att din användargrupp saknar behörighet. Jag kan inte se gruppens behörigheter.",
    "cmp.change.confirmed": "Faktura {number} är godkänd. Den kan inte ändras via den här anslutningen eller webb-API:et.",
    "cmp.change.free": "I Books hittade jag inget annat som hindrar, men din användargrupp måste ha behörighet att ta bort godkännandet. Jag kontrollerade inte om periodiseringar för fakturan redan har bokförts.",
    "cmp.change.unsure": "Jag kan inte säga om godkännandet kan tas bort i Books. Jag kunde inte kontrollera följande: {names}. Kontrollera det i Books eller fråga mig igen.",
    "cmp.change.sure": "Godkännandet kan inte tas bort i Books. Orsak: {reasons}.",
    "cmp.change.probable": "Godkännandet kan troligen inte tas bort i Books. Orsak: {reasons}.",
    "cmp.change.cancelled_note": "Faktura {number} är makulerad. Books låter ingen ändra en makulerad faktura. Gör en kopia och rätta kopian.",
    "cmp.change.still_open": "I Books-fönstret kan du fortfarande ändra vissa fält på en godkänd faktura, till exempel förfallodatum, kundens namn och adress, leveransadress, momsregistreringsnummer, kontaktperson, telefon, e-post, språk, kommentar, räntekod, bank, förväntat betalningsdatum och leveransvillkor. De här kan du inte ändra: kund, övriga datum, betalningsvillkor, objekt, valuta, rader, pris, konto och momskod.",
    "cmp.change.rights": "Jag kan inte se din användargrupps behörigheter. Behörigheten att ta bort ett godkännande heter ”UnOK all records 2”. Den är avstängd som standard.",
    "cmp.change.way_free": "Om kunden inte har fått fakturan än: Välj Post > Annullera i Books, kopiera fakturan och rätta kopian. Om kunden har fått den: Gör en kreditfaktura och en ny faktura. Jag kan förbereda kreditfakturan. Du godkänner den innan den sparas.",
    "cmp.change.way_credit": "Lösningen är en kreditfaktura och en ny faktura. Jag kan förbereda kreditfakturan. Du godkänner den innan den sparas.",
    "cmp.change.way_stock": "Lösningen är först en kreditfaktura, sedan en varuretur i Books (Returnerade varor) och till sist en ny faktura. Jag kan förbereda kreditfakturan. Du godkänner den innan den sparas.",
    "cmp.change.way_credited": "Fakturan har redan en kreditfaktura. Kontrollera vad den täcker innan du gör en ny.",
    "cmp.change.way_credit_open": "Det finns redan en ej godkänd kreditfaktura för den här fakturan. Kontrollera den innan du gör en ny.",
    "cmp.change.way_is_credit": "Det här är en kreditfaktura, så den kan inte rättas med en ny kreditfaktura. Rätta den i Books.",
    "cmp.change.way_buy": "Lösningen är en kreditfaktura för leverantörsfakturan och därefter rätt faktura.",
    "cmp.change.way_buy_free": "Välj Post > Annullera i Books, kopiera fakturan och rätta kopian.",
    "cmp.change.unread": "Jag kunde inte kontrollera följande: {names}. Där kan det fortfarande finnas hinder.",
    "cmp.change.check_receipts": "godkända inbetalningar och verifikat i huvudboken",
    "cmp.change.check_payments": "utbetalningar och verifikat i huvudboken",
    "cmp.change.check_credits": "kreditfakturor",
    "cmp.change.check_waiting": "ej godkända inbetalningar",
    "cmp.change.check_lock": "låst period",
    "cmp.change.check_items": "lagerförda artiklar",
    "cmp.change.check_queue": "e-fakturakön",
    "cmp.change.cancelled": "Fakturan är makulerad",
    "cmp.change.cancelled_means": "Books låter ingen ändra en makulerad faktura.",
    "cmp.change.cancelled_do": "Gör en kopia och rätta kopian.",
    "cmp.change.receipt": "Fakturan finns på en godkänd inbetalning",
    "cmp.change.receipt_means": "Så länge inbetalningen är godkänd kan fakturans godkännande inte tas bort.",
    "cmp.change.receipt_do": "Ta först bort godkännandet av inbetalningen eller makulera den. Eller gör en kreditfaktura.",
    "cmp.change.payment": "Fakturan finns på en beställd eller godkänd utbetalning",
    "cmp.change.payment_means": "Så länge utbetalningen är beställd eller godkänd kan fakturans godkännande inte tas bort.",
    "cmp.change.payment_do": "Rätta eller makulera först utbetalningen i Books. Eller registrera en kreditfaktura.",
    "cmp.change.credited": "Fakturan har en godkänd kreditfaktura",
    "cmp.change.credited_means": "Så länge kreditfakturan gäller kan fakturans godkännande inte tas bort.",
    "cmp.change.credited_do": "Kontrollera vad kreditfakturan täcker. Makulera den först bara om den är fel.",
    "cmp.change.locked": "Perioden är låst",
    "cmp.change.locked_means": "Books är låst till och med {day}. Fakturans bokföringsdatum är {date}.",
    "cmp.change.locked_do": "Gör en kreditfaktura i en öppen månad.",
    "cmp.change.ledger": "Fakturan finns på ett verifikat i huvudboken",
    "cmp.change.ledger_means": "Verifikatet kvittar troligen fakturan. Då kan fakturans godkännande inte tas bort.",
    "cmp.change.ledger_do": "Kontrollera verifikatet och rätta det först.",
    "cmp.change.stock": "Fakturan har ändrat lagersaldot",
    "cmp.change.stock_means": "Books tillåter troligen inte att godkännandet tas bort efter att lagersaldot har ändrats.",
    "cmp.change.stock_do": "Gör en kreditfaktura och därefter en varuretur.",
    "cmp.change.sent": "Fakturan har skickats som e-faktura",
    "cmp.change.sent_means": "Bra att veta: Kunden har redan den gamla fakturan. En ändring i Books når inte kunden.",
    "cmp.change.sent_do": "Skicka en kreditfaktura och en ny faktura.",
    "cmp.change.receipt_open": "Fakturan finns på en ej godkänd inbetalning",
    "cmp.change.receipt_open_means": "Bra att veta: Det här hindrar inte en ändring, men raden på inbetalningen förblir oförändrad.",
    "cmp.change.receipt_open_do": "Rätta även raden på inbetalningen.",
    "cmp.change.payment_open": "Fakturan finns på ett betalningsutkast",
    "cmp.change.payment_open_means": "Bra att veta: Det här hindrar inte en ändring, men raden på utbetalningen förblir oförändrad.",
    "cmp.change.payment_open_do": "Rätta även raden på utbetalningen.",
    "cmp.change.credit_open": "Fakturan har en ej godkänd kreditfaktura",
    "cmp.change.credit_open_means": "Bra att veta: Någon har redan påbörjat en kreditfaktura.",
    "cmp.change.credit_open_do": "Kontrollera den innan du gör en ny.",
    "cmp.change.is_credit": "Fakturan är en kreditfaktura",
    "cmp.change.is_credit_means": "Bra att veta: Den krediterar fakturan som anges här.",
    "cmp.change.is_credit_do": "Kontrollera även den fakturan.",
    "cmp.change.made_from": "Fakturan har skapats från en annan post",
    "cmp.change.made_from_means": "Bra att veta: Det här hindrar inte en ändring.",
    "cmp.change.made_from_do": "Om felet även finns där rättar du det där också.",
    "cmp.change.from_order": "order {number}",
    "cmp.change.from_quotation": "offert {number}",
    "cmp.change.from_service": "serviceorder {number}",
    "cmp.change.from_project": "projekt {number}",
    "cmp.change.from_contract": "avtal {number}",
    "cmp.cards.title": "Brister på artikel- och kundkort",
    "cmp.cards.question": "Vilka artikelkort saknar uppgifter eller har samma streckkod som ett annat? Vilka kunder saknar registreringsnummer eller momsregistreringsnummer, eller har samma nummer som en annan kund?",
    "cmp.cards.spec.kind": "Kort att kontrollera (alla, artiklar eller kunder)",
    "cmp.cards.spec.months": "Antal månader att kontrollera (standard: 12)",
    "cmp.cards.kind.all": "Alla",
    "cmp.cards.kind.items": "Artiklar",
    "cmp.cards.kind.customers": "Kunder",
    "cmp.cards.bad_kind": "Ange all, items eller customers för kind.",
    "cmp.cards.bad_months": "Ange antalet månader som ett positivt heltal.",
    "cmp.cards.gap": "Brist",
    "cmp.cards.code": "Kod",
    "cmp.cards.card_name": "Namn",
    "cmp.cards.why": "Varför det är viktigt",
    "cmp.cards.documents": "Antal dokument",
    "cmp.cards.commodity": "ECN-kod saknas",
    "cmp.cards.why.commodity": "Intrastatrapporten har ingen varukod för den här artikeln.",
    "cmp.cards.weight": "Vikt saknas",
    "cmp.cards.why.weight": "Intrastatrapporten visar noll i nettovikt för den här artikeln.",
    "cmp.cards.barcode": "Samma streckkod på flera artiklar",
    "cmp.cards.why.barcode": "Vid skanning hittar Books bara en av dem.",
    "cmp.cards.same_as": "Samma som: {codes}.",
    "cmp.cards.shared.barcode": "Streckkoden {value} finns även på: {codes}.",
    "cmp.cards.shared.double_registration": "Registreringsnumret {value} finns även på: {codes}.",
    "cmp.cards.shared.double_vat": "Momsregistreringsnumret {value} finns även på: {codes}.",
    "cmp.cards.cost": "Kostnadspris saknas",
    "cmp.cards.why.cost": "Hela försäljningspriset visas som täckningsbidrag.",
    "cmp.cards.group": "Artikelgrupp saknas",
    "cmp.cards.why.group": "Dina inställningar i Books kräver en artikelgrupp.",
    "cmp.cards.registration": "Registreringsnummer saknas",
    "cmp.cards.why.registration": "Momsdeklarationens fakturalista och e-fakturor använder numret för att identifiera kunden.",
    "cmp.cards.vat": "Momsregistreringsnummer saknas",
    "cmp.cards.why.vat": "En EU-faktura med noll i moms måste visa köparens momsregistreringsnummer.",
    "cmp.cards.term": "Betalningsvillkor saknas",
    "cmp.cards.why.term": "Books kräver betalningsvillkor på fakturan.",
    "cmp.cards.address": "Adress saknas",
    "cmp.cards.why.address": "Fakturan måste visa köparens adress. Den kan ha angetts direkt på fakturan.",
    "cmp.cards.double_registration": "Samma registreringsnummer på flera kort",
    "cmp.cards.double_vat": "Samma momsregistreringsnummer på flera kort",
    "cmp.cards.why.double_registration": "Skuld, kreditgräns och historik kan delas upp mellan korten.",
    "cmp.cards.why.double_vat": "Skuld, kreditgräns och historik kan delas upp mellan korten.",
    "cmp.cards.name": "Kontrollera artikelkort med samma namn",
    "cmp.cards.why.name": "Kontrollera om lagersaldo och försäljning är uppdelade mellan de här korten.",
    "cmp.cards.summary": "Jag kontrollerade korten på dokument daterade {start} till {end}. Antal kort: {cards}. Brister: {gaps}.",
    "cmp.cards.partial": "Jag kontrollerade kort från perioden {start} till {end}. Antal kort hittills: {cards}. Brister: {gaps}. Vissa kontroller är inte slutförda.",
    "cmp.cards.omit_items": "Det här finns inte med i listan eftersom det sällan ställer till problem: saknade artikelgrupper, momskoder, enheter och streckkoder{email}.",
    "cmp.cards.omit_items_with_group": "Det här finns inte med i listan eftersom det sällan ställer till problem: saknade momskoder, enheter och streckkoder{email}.",
    "cmp.cards.omit_email_part": ", liksom saknade e-postadresser",
    "cmp.cards.omit_email": "Saknade e-postadresser visas bara som ett totalt antal.",
    "cmp.cards.email_count": "Kunder utan e-postadress: {emails}.",
    "cmp.cards.intrastat": "Kontrollera ECN-koder och vikter om du lämnar Intrastatrapporter. Intrastat gäller när den årliga handeln överstiger tröskelvärdet.",
    "cmp.cards.books_report": "Använd rapporten ”Kontakt momsdatakontroll” under Redovisning i Books för att kontrollera kundernas registreringsnummer och momsregistreringsnummer.",
    "cmp.cards.shorter": "Den begärda perioden har för många dokument eller rader (gränsen är 30 000 dokument eller 150 000 rader). Jag använde en kortare period ({months} mån.).",
    "cmp.cards.too_many": "Enbart den senaste månaden har för många dokument eller rader (gränsen är 30 000 dokument eller 150 000 rader). Kontrollen av korten kunde inte slutföras.",
    "cmp.cards.unread": "Jag kunde inte läsa in alla uppgifter som behövs för kontrollen ({source}).",
    "cmp.cards.time": "Tiden tog slut under inläsningen ({source}).",
    "cmp.cards.IVVc": "försäljningsfakturor",
    "cmp.cards.PUVc": "inleveranser",
    "cmp.cards.VIVc": "leverantörsfakturor",
    "cmp.cards.INVc": "artikelkort",
    "cmp.cards.CUVc": "kontaktkort",
    "cmp.cards.ItemSettingBlock": "artikelinställningar",
    "cmp.quote.title.follow": "Offerter att följa upp",
    "cmp.quote.title.results": "Offerternas resultat",
    "cmp.quote.question.follow": "Vilka öppna offerter bör vi följa upp?",
    "cmp.quote.question.results": "Hur många av våra offerter blev order?",
    "cmp.quote.examples.follow": "Vilka offerter går ut den här veckan?\nVilka offerter har passerat sin sista giltighetsdag?\nÖppna offerter per försäljare",
    "cmp.quote.examples.results": "Vad är vår träffprocent för offerter i år?\nTräffprocent per försäljare",
    "cmp.quote.spec.days": "Dagar tills offerten går ut (standard: 7)",
    "cmp.quote.spec.old": "Ålder i dagar för offerter utan sista giltighetsdag (standard: 30)",
    "cmp.quote.spec.salesperson": "Försäljarkod",
    "cmp.quote.spec.customer": "Kundkod",
    "cmp.quote.spec.from": "Första offertdatum (standard: början av det sista datumets år)",
    "cmp.quote.spec.to": "Sista offertdatum (standard: i dag)",
    "cmp.quote.spec.by": "Gruppera efter none (ingen gruppering, standard), month (månad), salesperson (försäljare) eller customer (kund)",
    "cmp.quote.quotation": "Offert",
    "cmp.quote.quotations": "Antal offerter",
    "cmp.quote.date": "Datum",
    "cmp.quote.customer": "Kund",
    "cmp.quote.salesperson": "Försäljare",
    "cmp.quote.until": "Giltig till",
    "cmp.quote.net": "Belopp exklusive moms",
    "cmp.quote.currency": "Valuta",
    "cmp.quote.reason": "Orsak",
    "cmp.quote.group": "Grupp",
    "cmp.quote.all": "Alla",
    "cmp.quote.none": "Ingen gruppering",
    "cmp.quote.month": "Månad",
    "cmp.quote.ordered": "Blev order",
    "cmp.quote.share": "Andel",
    "cmp.quote.accepted": "Accepterade eller fakturerade utan order",
    "cmp.quote.rejected": "Avvisade",
    "cmp.quote.closed": "Stängda",
    "cmp.quote.undecided": "Ej avgjorda",
    "cmp.quote.quoted_value": "Offererat belopp exklusive moms",
    "cmp.quote.ordered_value": "Offererat belopp som blev order, exklusive moms",
    "cmp.quote.contact": "Kontaktdatumet har nåtts",
    "cmp.quote.contact_field": "Kontaktdatum",
    "cmp.quote.expires": "Går ut inom {days} dygn",
    "cmp.quote.expired": "Sista giltighetsdagen har passerat",
    "cmp.quote.old": "Utan sista giltighetsdag och äldre än {days} dygn",
    "cmp.quote.no_salesperson": "Ingen försäljare",
    "cmp.quote.no_customer": "Ingen kund",
    "cmp.quote.base_currency": "basvaluta",
    "cmp.quote.open_summary": "Öppna offerter: {n}. Totalt belopp exklusive moms: {total} ({currency}). Att följa upp: {listed}.",
    "cmp.quote.reason_count": "{reason}: {n}.",
    "cmp.quote.salespeople": "Öppna offerter per försäljare: {detail}.",
    "cmp.quote.zero_value": "Öppna offerter där beloppet exklusive moms är noll eller negativt: {n}.",
    "cmp.quote.partial": "Öppna offerter som kan vara delvis fakturerade: {n}.",
    "cmp.quote.bad_date": "Datum som inte kunde läsas och som behandlades som tomma ({field}): {n}.",
    "cmp.quote.results_summary": "Offerter daterade {start} till {end}: {n}. Blev order: {ordered} ({share} %).",
    "cmp.quote.none_in_period": "Det finns inga offerter daterade {start} till {end}.",
    "cmp.quote.states": "Accepterade eller fakturerade utan order: {accepted}. Avvisade: {rejected}. Stängda: {closed}. Ej avgjorda: {undecided}, varav med passerad sista giltighetsdag: {past}.",
    "cmp.quote.base": "Beloppen är exklusive moms i basvaluta ({currency}).",
    "cmp.quote.base_unknown": "Beloppen är exklusive moms i basvaluta.",
    "cmp.quote.missing_base": "Offerter utan belopp i basvaluta: {n}. De ingår inte i totalsummorna i basvaluta.",
    "cmp.quote.win_rate": "Träffprocenten för avgjorda offerter är {share} %.",
    "cmp.quote.too_few_rejected": "Färre än 10 offerter är markerade som avvisade. Om förlorade offerter inte markeras blir träffprocenten för hög. Därför anger jag den inte.",
    "cmp.quote.recent": "Det här är resultatet hittills. Fortfarande ej avgjorda: {n}. Andelen kan därför öka.",
    "cmp.quote.cap": "Läsningen av {register} överskred gränsen på 30 000 offerter. Be om en kortare period.",
    "cmp.quote.narrow_results": "Använd fälten from och to.",
    "cmp.quote.unread": "Jag kunde inte läsa in användbara uppgifter från {register}.",
    "cmp.quote.bad_days": "Ange ett heltal som är noll eller större i fältet {field}.",
    "cmp.quote.bad_code": "Ange en kod i fältet {field}.",
    "cmp.quote.bad_by": "Ange none, month, salesperson eller customer för by.",
    "cmp.quote.bad_period": "Använd formatet YYYY-MM-DD. Startdatumet får inte vara senare än slutdatumet.",
    "cmp.contract.title": "Avtal att fakturera",
    "cmp.contract.question": "Vilka avtal ska faktureras nu?",
    "cmp.contract.examples": "Vilka avtal hoppar faktureringsfunktionen över, och varför?\nVilka avtal har aldrig fakturerats?",
    "cmp.contract.spec.date": "Fakturadatum till och med (standard: i dag)",
    "cmp.contract.spec.customer": "Kundkod",
    "cmp.contract.contract": "Avtal",
    "cmp.contract.customer": "Kund",
    "cmp.contract.state": "Status",
    "cmp.contract.periods": "Antal ofakturerade perioder",
    "cmp.contract.first": "Första väntande fakturadatum",
    "cmp.contract.last": "Sista väntande fakturadatum",
    "cmp.contract.net_period": "Nettobelopp per period",
    "cmp.contract.net_waiting": "Ofakturerat nettobelopp",
    "cmp.contract.currency": "Valuta",
    "cmp.contract.invoiced": "Senast fakturerat",
    "cmp.contract.reason": "Orsak",
    "cmp.contract.due": "Ska faktureras",
    "cmp.contract.skipped": "Hoppas över",
    "cmp.contract.nothing": "Inget att fakturera",
    "cmp.contract.check": "Kontrollera i Books",
    "cmp.contract.unconfirmed": "Avtalet är inte godkänt",
    "cmp.contract.no_start": "Startdatum saknas",
    "cmp.contract.zero_period": "Periodens längd är noll",
    "cmp.contract.on_hold": "Kunden är spärrad",
    "cmp.contract.blocked": "Kunden är stängd",
    "cmp.contract.zero_value": "Avtalsbeloppet är noll",
    "cmp.contract.row_period": "Raderna har en egen faktureringsperiod. Kontrollera rapporten ”Avtal, faktureringsunderlag” i Books.",
    "cmp.contract.calendar_month": "Företaget fakturerar per kalendermånad. Kontrollera rapporten ”Avtal, faktureringsunderlag” i Books.",
    "cmp.contract.customer_unchecked": "Kontrollera kundens status i Books.",
    "cmp.contract.settings_unchecked": "Kontrollera avtalsinställningarna i Books.",
    "cmp.contract.bad_data": "Kontrollera avtalets datum, faktureringsinställningar och belopp i Books.",
    "cmp.contract.bad_date": "Ange ett giltigt datum i formatet YYYY-MM-DD.",
    "cmp.contract.bad_customer": "Ange en enda kundkod.",
    "cmp.contract.no_sum": "Uppskattade nettobelopp per valuta finns i den första anmärkningen.",
    "cmp.contract.no_contracts": "Inga avtal hittades.",
    "cmp.contract.no_contracts_customer": "Inga avtal hittades för kund {code}.",
    "cmp.contract.none_due": "Inga avtal ska faktureras till och med det här datumet.",
    "cmp.contract.none_checked": "Jag hittade inga ofakturerade perioder i de avtal som jag kunde kontrollera.",
    "cmp.contract.base_currency": "Basvaluta",
    "cmp.contract.unread": "Det gick inte att läsa {register} i Books.",
    "cmp.contract.contract_cap": "Läsningen av COVc nådde gränsen på 5 000 poster. Avtal utöver den gränsen lästes inte in.",
    "cmp.contract.customer_missing": "Vissa kundkort eller statusuppgifter saknades i CUVc.",
    "cmp.contract.due_count.one": "{count} avtal ska faktureras för {periods}. Uppskattat nettobelopp: {amounts}.",
    "cmp.contract.due_count.few": "{count} avtal ska faktureras för {periods}. Uppskattat nettobelopp: {amounts}.",
    "cmp.contract.due_count.many": "{count} avtal ska faktureras för {periods}. Uppskattat nettobelopp: {amounts}.",
    "cmp.contract.period_count.one": "{count} period",
    "cmp.contract.period_count.few": "{count} perioder",
    "cmp.contract.period_count.many": "{count} perioder",
    "cmp.contract.skip_count": "Avtal som Books hoppar över: {n}. Orsaker: {reasons}.",
    "cmp.contract.nothing_count": "Avtal med nollbelopp: {n}.",
    "cmp.contract.current.one": "{count} avtal är à jour.",
    "cmp.contract.current.few": "{count} avtal är à jour.",
    "cmp.contract.current.many": "{count} avtal är à jour.",
    "cmp.contract.never": "Avtal att fakturera som saknar senaste fakturadatum både på avtalet och på raderna: {n}. Ett sådant avtal har kanske aldrig fakturerats.",
    "cmp.contract.old_gaps": "Företaget kan ha fakturerat äldre perioder på annat sätt. Books kan räkna om priserna när fakturorna skapas.",
    "cmp.contract.preview": "Avtal att kontrollera i rapporten ”Avtal, faktureringsunderlag” i Books: {n}. Datumen i rapporten kan skilja sig från de faktiska fakturadatumen.",
    "cmp.contract.menu": "Välj Avtal > Funktioner > Underhåll > Skapa avtalsfakturor i Books. Ange {day} som slutdatum i intervallet för fakturadatum. Anslutningen kan inte köra den här funktionen.",
    "cmp.late.title": "Verifikat registrerade efter inlämning av momsdeklarationen och verifikat som inte har skapats från ett dokument",
    "cmp.late.question": "Vad registrerades efter att momsdeklarationen lämnades in? Vilka verifikat har inte skapats från ett dokument?",
    "cmp.late.spec.month": "Månad (YYYY-MM)",
    "cmp.late.spec.filed": "Datum då momsdeklarationen lämnades in",
    "cmp.late.spec.kind": "Dokumenttyp för detaljvisning",
    "cmp.late.spec.year": "Endast räkenskapsår för revisorns lista",
    "cmp.late.bad_month": "Ange månaden som YYYY-MM.",
    "cmp.late.bad_year": "Ange bara räkenskapsåret med fyra siffror.",
    "cmp.late.bad_filed": "Välj ett inlämningsdatum från {end} till i dag.",
    "cmp.late.bad_kind": "Välj en dokumenttyp i listan: {kinds}.",
    "cmp.late.group": "Grupp",
    "cmp.late.kind": "Typ",
    "cmp.late.count": "Antal",
    "cmp.late.debit_total": "Debet totalt",
    "cmp.late.first": "Först registrerat",
    "cmp.late.last": "Senast registrerat",
    "cmp.late.number": "Verifikationsnummer",
    "cmp.late.date": "Bokföringsdatum",
    "cmp.late.entered": "Registrerat",
    "cmp.late.changed": "Ändrat",
    "cmp.late.text": "Text",
    "cmp.late.debit": "Debet",
    "cmp.late.sales_invoice": "Faktura",
    "cmp.late.purchase_invoice": "Leverantörsfaktura",
    "cmp.late.customer_receipt": "Inbetalning",
    "cmp.late.supplier_payment": "Utbetalning",
    "cmp.late.goods_receipt": "Inleverans",
    "cmp.late.delivery": "Utleverans",
    "cmp.late.expense_claim": "Utläggsrapport",
    "cmp.late.stock_write_off": "Lageruttag",
    "cmp.late.customer_return": "Returnerade varor från kund",
    "cmp.late.supplier_return": "Returnerade varor leverantör",
    "cmp.late.pos_balance": "Z-balans",
    "cmp.late.non_document": "Verifikat som inte har skapats från ett dokument",
    "cmp.late.other": "Annat dokument (kod {code})",
    "cmp.late.after": "Registrerat senare",
    "cmp.late.later": "Ändrat senare",
    "cmp.late.month": "{month} · Registrerat efter {day}",
    "cmp.late.after_note": "{n} av månadens {size} verifikat registrerades efter {day}. Debet för dessa är totalt {total}.",
    "cmp.late.most": "Största delen av beloppet: {kind} ({total}).",
    "cmp.late.later_note": "Registrerade senast {day} och ändrade senare: {n}. Totalt i debet: {total}.",
    "cmp.late.none": "Jag ser inga verifikat registrerade efter {day} bland månadens verifikat ({size}).",
    "cmp.late.unread": "Det gick inte att kontrollera följande: {name}.",
    "cmp.late.no_kind": "Jag ser inga senare registreringar eller ändringar för den här typen ({kind}).",
    "cmp.late.years": "räkenskapsårens koder",
    "cmp.late.no_year": "Jag kunde inte identifiera räkenskapsåret {year}.",
    "cmp.late.transactions": "Jag kunde inte kontrollera verifikaten i huvudboken. Läsgränsen är 5 000 verifikat.",
    "cmp.late.open.one": "Jag ser {count} ej godkänt dokument daterat i månaden ({detail}). Det bokförs i huvudboken när det godkänns.",
    "cmp.late.open.few": "Jag ser {count} ej godkända dokument daterade i månaden ({detail}). De bokförs i huvudboken när de godkänns.",
    "cmp.late.open.many": "Jag ser {count} ej godkända dokument daterade i månaden ({detail}). De bokförs i huvudboken när de godkänns.",
    "cmp.late.none_open": "Jag ser inga ej godkända dokument daterade i månaden.",
    "cmp.late.filing": "Jag använde {day} som inlämningsdatum. I Estland är standarddatumet den 20:e i månaden efter momsperioden. Du kan ange ett annat datum.",
    "cmp.late.limits": "Jag använder datumen som Books sparar. Jag kan inte se verifikat som har raderats, flyttats till en annan månad eller importerats med gamla datum. Ändringar i dokument syns bara om verifikatet har ändrats.",
    "cmp.late.entries.one": "{count} verifikat, totalt i debet {total}, {users}.",
    "cmp.late.entries.few": "{count} verifikat, totalt i debet {total}, {users}.",
    "cmp.late.entries.many": "{count} verifikat, totalt i debet {total}, {users}.",
    "cmp.late.users.one": "{count} användare",
    "cmp.late.unsigned": "(verifikat utan användare: {n})",
    "cmp.late.users.few": "{count} användare",
    "cmp.late.users.many": "{count} användare",
    "cmp.late.marked.one": "{count} verifikat är markerat som skapat från en simulering.",
    "cmp.late.marked.few": "Verifikat markerade som skapade från en simulering: {count}.",
    "cmp.late.marked.many": "Verifikat markerade som skapade från en simulering: {count}.",
    "cmp.late.automatic": "Listan kan innehålla verifikat som Books har skapat. Jag kan inte alltid avgöra hur ett verifikat skapades.",
    "cmp.wait.IPVc": "inbetalningar",
    "cmp.wait.OPVc": "utbetalningar",
    "cmp.wait.ARVc": "obetalda försäljningsfakturor",
    "cmp.wait.APVc": "obetalda leverantörsfakturor",
    "cmp.wait.IVVc": "försäljningsfakturor",
    "cmp.wait.VIVc": "leverantörsfakturor",
    "cmp.wait.CUVc": "kontakter",
    "cmp.wait.VEIVVc": "e-fakturor från leverantörer",
    "cmp.wait.unread": "Det gick inte att läsa in följande: {source}.",
    "cmp.wait.cap": "Jag kunde inte kontrollera alla uppgifter ({source}). Gränsen är 5 000 poster.",
    "cmp.wait.time": "Tiden tog slut under kontrollen ({source}).",
    "cmp.wait.no_sum": "Välj en valuta innan du summerar beloppen.",
    "cmp.wait.read": "Uppgifterna lästes in {day} kl. {time}.",
    "cmp.wait.customers": "Kunder",
    "cmp.wait.suppliers": "Leverantörer",
    "cmp.pay.title": "Fakturor på ej godkända inbetalningar eller utbetalningar",
    "cmp.pay.question": "Vilka obetalda fakturor finns på ej godkända inbetalningar, betalningsutkast eller beställda utbetalningar?",
    "cmp.pay.spec.side": "Kunder (standard) eller leverantörer",
    "cmp.pay.spec.invoice": "Vårt fakturanummer",
    "cmp.pay.spec.customer": "Kundkod",
    "cmp.pay.spec.supplier": "Leverantörskod",
    "cmp.pay.bad": "Välj customers (kunder) eller suppliers (leverantörer). Ange vid behov endast koden för vald typ och ett positivt fakturanummer.",
    "cmp.pay.invoice": "Faktura",
    "cmp.pay.supplier": "Leverantör",
    "cmp.pay.number": "Leverantörens fakturanummer",
    "cmp.pay.due": "Förfallodatum",
    "cmp.pay.open": "Obetalt belopp",
    "cmp.pay.on_pay": "Belopp på utbetalningar",
    "cmp.pay.currency": "Valuta",
    "cmp.pay.payments": "Utbetalningar",
    "cmp.pay.note": "Anmärkning",
    "cmp.pay.customer": "Kund",
    "cmp.pay.on_rec": "Belopp på inbetalningar",
    "cmp.pay.receipts": "Inbetalningar",
    "cmp.pay.absent": "Faktura {n} finns inte på någon ej godkänd inbetalning. Obetalt: {amount}.",
    "cmp.pay.absent_buy": "Leverantörsfaktura {n} finns inte på någon ej godkänd utbetalning. Obetalt: {amount}.",
    "cmp.pay.not_listed": "Jag hittade inte faktura {n} på de valda dokumenten eller i listan över obetalda fakturor.",
    "cmp.pay.more": " och {n} till",
    "cmp.pay.conflict": "Faktura {n} har olika valutor. Kontrollera beloppen i Books.",
    "cmp.pay.draft": "utkast",
    "cmp.pay.part": "del av obetalt belopp",
    "cmp.pay.over": "mer än obetalt belopp, kan vara dubbelregistrerat",
    "cmp.pay.odd": "Faktura {n}: registrerat {on}, obetalt {due} ({kind}).",
    "cmp.pay.ordered": "beställd, ej utförd (delbelopp)",
    "cmp.pay.hidden": "beställd, ej utförd (hela beloppet, fakturan visas inte i listan över obetalda fakturor)",
    "cmp.pay.owed": "Faktura {n} ingår i en beställd utbetalning. Books visar {open} som obetalt. Skulden till leverantören är {owed} tills utbetalningen godkänns.",
    "cmp.pay.drafts": "{n} av {total} obetalda leverantörsfakturor finns på {docs}. Belopp som täcks: {debt}.",
    "cmp.pay.one_draft": "Leverantörsfaktura {n} finns på {docs}. Belopp som täcks: {debt}.",
    "cmp.pay.sales": "{n} av {total} obetalda fakturor finns på {docs}. Belopp som täcks: {debt}.",
    "cmp.pay.one_sale": "Faktura {n} finns på {docs}. Belopp som täcks: {debt}. Books räknar en faktura som obetald tills inbetalningen godkänns.",
    "cmp.pay.orders": "Beställda utbetalningar som ännu inte har godkänts: {docs}. Leverantörsfakturor på dessa: {n} ({amount}). Förfallna: {late}.",
    "cmp.pay.late": "Förfallna: {n}.",
    "cmp.pay.remind": "Förfallna: {n}. Books behåller fakturorna i listan över förfallna fakturor tills inbetalningarna godkänns. Kontrollera och godkänn inbetalningarna innan du skickar påminnelser.",
    "cmp.pay.none": "Jag hittade inga obetalda fakturor på ej godkända inbetalningar.",
    "cmp.pay.no_pay": "Jag hittade inte de här fakturorna på någon ej godkänd utbetalning.",
    "cmp.pay.stale": "Inget återstår att betala på de här fakturorna (faktura – dokument): {rows}. Kontrollera före godkännande. En redan betald faktura skulle annars bli överbetald.",
    "cmp.pay.age": "Inbetalningarnas ålder i dagar: {days}. Äldre än 30 dagar: {old}.",
    "cmp.pay.draft_age": "Betalningsutkastens ålder i dagar: {days}. Äldre än 30 dagar: {old}.",
    "cmp.pay.order_age": "De beställda utbetalningarnas ålder i dagar: {days}. Äldre än 30 dagar: {old}.",
    "cmp.pay.advance": "Förskottsrader utan faktura som inte räknades med: {n} ({amount}).",
    "cmp.pay.account": "Rader utan faktura som inte räknades med: {n}.",
    "cmp.ein.title": "Mottagna e-fakturor som ännu inte registrerats som leverantörsfakturor",
    "cmp.ein.question": "Vilka mottagna e-fakturor från leverantörer väntar på behandling eller har kommit in två gånger?",
    "cmp.ein.spec.supplier": "Leverantörskod eller del av namnet",
    "cmp.ein.spec.since": "Tidigaste fakturadatum",
    "cmp.ein.bad": "Ange leverantörskod eller namn. Ange fakturadatum som YYYY-MM-DD.",
    "cmp.ein.date": "Fakturadatum",
    "cmp.ein.supplier": "Leverantör",
    "cmp.ein.number": "Leverantörens fakturanummer",
    "cmp.ein.total": "Totalt",
    "cmp.ein.currency": "Valuta",
    "cmp.ein.due": "Förfallodatum",
    "cmp.ein.state": "Status",
    "cmp.ein.empty": "Företaget har inga e-fakturor från leverantörer i Books.",
    "cmp.ein.none": "Jag hittade inga e-fakturor från leverantörer som väntar på behandling i det här urvalet.",
    "cmp.ein.link": "kopplingen stämmer inte",
    "cmp.ein.waiting": "väntar på behandling",
    "cmp.ein.twice": "mottagen två gånger",
    "cmp.ein.copies": "kopior: {n}",
    "cmp.ein.credit": "kreditfaktura",
    "cmp.ein.summary": "Väntar på behandling: {invoices} ({records}). Totalt: {amount}. Fakturor som kommit in flera gånger: {repeated}.",
    "cmp.ein.credits": "Jag drog av {amount} för {credits}.",
    "cmp.ein.credit_count.one": "{count} kreditfaktura",
    "cmp.ein.credit_count.few": "{count} kreditfakturor",
    "cmp.ein.credit_count.many": "{count} kreditfakturor",
    "cmp.ein.late": "Förfallna: {n}. Den äldsta fakturan är daterad {day}. Ålder i dagar: {days}.",
    "cmp.ein.manual": "Redan registrerade manuellt (leverantörsfakturornas nummer inom parentes): {numbers}. Books markerar inte e-fakturan som behandlad.",
    "cmp.ein.bad_links": "Markerade som behandlade, men kopplingen stämmer inte ({n}): {numbers}. Kontrollera i Books.",
    "cmp.ein.handled": "Redan behandlade ({n}): {numbers}.",
    "cmp.ein.rejected": "Books har markerat de här som avvisade ({n}): {numbers}.",
    "cmp.ein.others": "Samma fakturanummer hos en annan leverantör: {numbers}.",
    "cmp.ein.unmatched": "Numret finns redan på en leverantörsfaktura, men jag kunde inte bekräfta att leverantören är densamma ({n}): {numbers}. Kontrollera i Books.",
    "cmp.ein.unchecked": "Jag kan inte kontrollera de här fakturanumren: {numbers}.",
    "cmp.ein.blank": "Jag hoppade över tomma poster utan leverantör, fakturanummer eller belopp: {n}.",
    "cmp.pay.pay.one": "{count} utbetalning",
    "cmp.pay.pay.few": "{count} utbetalningar",
    "cmp.pay.pay.many": "{count} utbetalningar",
    "cmp.pay.rec.one": "{count} inbetalning",
    "cmp.pay.rec.few": "{count} inbetalningar",
    "cmp.pay.rec.many": "{count} inbetalningar",
    "cmp.pay.receipts_doc.one": "{count} ej godkänd inbetalning",
    "cmp.pay.receipts_doc.few": "{count} ej godkända inbetalningar",
    "cmp.pay.receipts_doc.many": "{count} ej godkända inbetalningar",
    "cmp.pay.drafts_doc.one": "{count} betalningsutkast",
    "cmp.pay.drafts_doc.few": "{count} betalningsutkast",
    "cmp.pay.drafts_doc.many": "{count} betalningsutkast",
    "cmp.ein.invoices.one": "{count} faktura från en leverantör",
    "cmp.ein.invoices.few": "{count} fakturor från leverantörer",
    "cmp.ein.invoices.many": "{count} fakturor från leverantörer",
    "cmp.ein.records.one": "{count} post",
    "cmp.ein.records.few": "{count} poster",
    "cmp.ein.records.many": "{count} poster",
    "cmp.ledger.title": "Avstämning av reskontra mot konto",
    "cmp.ledger.side": "Reskontra",
    "cmp.ledger.customers": "Kundreskontra",
    "cmp.ledger.suppliers": "Leverantörsreskontra",
    "cmp.ledger.account": "Reskontrakonto",
    "cmp.ledger.cause": "Orsak",
    "cmp.ledger.document": "Dokument",
    "cmp.ledger.date": "Datum",
    "cmp.ledger.contact": "Kontakt",
    "cmp.ledger.name": "Namn",
    "cmp.ledger.normal": "Normalt?",
    "cmp.ledger.on_account": "På kontot",
    "cmp.ledger.in_ledger": "I reskontran",
    "cmp.ledger.difference": "Differens",
    "cmp.ledger.yes": "ja",
    "cmp.ledger.can_be": "kan vara",
    "cmp.ledger.no": "nej",
    "cmp.ledger.not_known": "okänt",
    "cmp.ledger.action": "Vad du behöver göra",
    "cmp.ledger.bad_side": "Välj customers eller suppliers för side.",
    "cmp.ledger.bad_account": "Ange en enda kontokod.",
    "cmp.ledger.bad_date": "Ange dagens datum eller ett tidigare datum i formatet YYYY-MM-DD.",
    "cmp.ledger.no_report": "Balansräkningen är inte tillgänglig i den här rapportkatalogen.",
    "cmp.ledger.invalid": "Det gick inte att läsa beloppet från Books.",
    "cmp.ledger.no_account": "Ange ett reskontrakonto. Jag hittade inget konto i inställningarna eller på fakturorna.",
    "cmp.ledger.sign": "Det gick inte att bekräfta skuldens tecken utifrån verifikaten. Jämförelsen använder tecknet i balansräkningen.",
    "cmp.ledger.absent": "Reskontrakontot ({codes}) saknades i balansräkningen. Kontrollera balansräkningens definition.",
    "cmp.ledger.calendar": "Räkenskapsåret var inte tillgängligt. Jämförelsen utgår från kalenderåret.",
    "cmp.ledger.whole": "Kontosaldot gäller bara det angivna kontot. Reskontrasaldot gäller hela reskontran.",
    "cmp.ledger.fallback": "Jag hittade inga reskontrakonton i inställningarna. Jämförelsen använder kontona på fakturorna.",
    "cmp.ledger.changed": "Antalet verifikat ändrades även vid den andra kontrollen. Kör jämförelsen igen.",
    "cmp.ledger.count_limit": "Antalet verifikat nådde gränsen för inläsning. Nya bokföringsposter kan ha förbisetts.",
    "cmp.ledger.limit": "Även den senaste månaden hade fler poster än det gick att läsa in. Dokumenten jämfördes inte. Bara totalsummor visas.",
    "cmp.ledger.shorter": "Hela perioden hade fler poster än det gick att läsa in. Dokumenten jämfördes från och med {start}.",
    "cmp.ledger.unread": "Jämförelsen är ofullständig eftersom Books inte lämnade ut alla dokument.",
    "cmp.ledger.no_years": "Books lämnade inga uppgifter om räkenskapsåren. Därför går det inte att jämföra för ett tidigare datum. Be om en jämförelse för i dag.",
    "cmp.ledger.earlier": "Det fanns för många verifikat från tidigare under året för att läsa in alla. Summan av betalningar utan faktura kan vara ofullständig.",
    "cmp.ledger.unknown": "Det gick inte att beräkna värdet av senare poster. Reskontrasaldot och differensen för det här datumet är okända.",
    "cmp.ledger.currency": "Kursdifferenser, omvärderingar, avskrivningar och belopp i en andra basvaluta kan visas som verifikat eller förbli oförklarade.",
    "cmp.ledger.equal": "Den {day} är saldot på konto {account} ({name}) och summan av öppna fakturor lika stora. Båda är {account_total}.",
    "cmp.ledger.summary": "Saldo på konto {account} ({name}) den {day}: {account_total}. Öppna fakturor totalt: {open_invoices}. Differens: {difference}. Hittat i dokumenten: {found_in_documents}. Tillfällig differens som inte behöver rättas: {normal_timing}. Vi vet var differensen uppstod men inte varför: {cause_unknown}. Inte lokaliserat: {not_located}.",
    "cmp.ledger.timing": "Inget behöver rättas. Differensen är tillfällig.",
    "cmp.ledger.only_prepayments": "Inget behöver rättas. Differensen beror bara på förskottsbetalningar eller betalningar utan faktura.",
    "cmp.ledger.report_difference": "Reskontrarapporten drar av förskottsbetalningar och betalningar utan faktura från summan av öppna fakturor.",
    "cmp.ledger.account_line": "Saldo på konto {code} ({name}): {amount}. Öppna fakturor totalt: {opened}. Differens: {difference}.",
    "cmp.ledger.sales_report": "Kundreskontra",
    "cmp.ledger.purchase_report": "Leverantörsreskontra",
    "cmp.ledger.report": "Outnyttjade förskott: {prepayments}, betalningar utan faktura: {on_account}. Totalt i rapporten {report}: {report_total}.",
    "cmp.ledger.no_prepayments": "Det gick inte att läsa in outnyttjade förskott. Totalsumman i rapporten {report} är okänd.",
    "cmp.ledger.dated": "För ett tidigare datum är rapportens totalsumma här en uppskattning. Förskott som använts senare, kreditfakturor och växelkurser kan ändra summan.",
    "cmp.ledger.ai": "Till AI: Saldot saknar verifikat. Leta inte efter orsaken i andra rapporter.",
    "cmp.ledger.sales_credit": "Kreditfaktura till kund",
    "cmp.ledger.purchase_credit": "Kreditfaktura från leverantör",
    "cmp.ledger.201": "Kundfaktura",
    "cmp.ledger.202": "Inbetalning",
    "cmp.ledger.203": "Leverantörsfaktura",
    "cmp.ledger.204": "Utbetalning till leverantör",
    "cmp.ledger.FBVc": "Ingående saldo",
    "cmp.ledger.journal": "Verifikat",
    "cmp.ledger.other": "Dokument",
    "cmp.ledger.journal_no_contact": "Verifikat på kontot utan kontakt",
    "cmp.ledger.journal_no_invoice": "Verifikat med kontakt men utan faktura",
    "cmp.ledger.payment_ordered": "Utbetalning till leverantör är beställd men inte godkänd",
    "cmp.ledger.other_account": "Fakturan har bokförts på ett annat konto",
    "cmp.ledger.changed_transaction": "Verifikatet skiljer sig från dokumentet",
    "cmp.ledger.no_transaction": "Det godkända dokumentet saknar troligen verifikat",
    "cmp.ledger.different_dates": "Olika datum",
    "cmp.ledger.credit_missing_invoice": "Kreditfakturan avser en faktura som inte finns",
    "cmp.ledger.credit_unconfirmed_invoice": "Kreditfakturan avser en faktura som inte är godkänd",
    "cmp.ledger.credit_other_contact": "Kreditfakturan avser en annan kunds faktura",
    "cmp.ledger.opening": "Bokföring av ingående saldo",
    "cmp.ledger.balance_without_transaction": "I balansräkningen utan verifikat",
    "cmp.ledger.before_window": "Före {date}",
    "cmp.ledger.prepayment": "På kontot finns en inbetalningsrad utan faktura (förskott)",
    "cmp.ledger.other_document": "Verifikatet kommer troligen från en annan typ av dokument",
    "cmp.ledger.no_effect": "Bokföringsposten saknar troligen en motsvarande post i reskontran",
    "cmp.ledger.supplier_prepayment": "På kontot finns en utbetalningsrad utan faktura (förskott)",
    "cmp.ledger.supplier_credit": "Kreditfakturan avser en annan leverantörs faktura",
    "cmp.ledger.do.journal_no_contact": "Om verifikatet gäller en faktura, registrera en inbetalning eller kreditfaktura i stället och vänd verifikatet (Redovisning > Verifikat).",
    "cmp.ledger.do.supplier_journal_no_contact": "Om verifikatet gäller en faktura, registrera en utbetalning eller kreditfaktura i stället och vänd verifikatet (Redovisning > Verifikat).",
    "cmp.ledger.do.journal_no_invoice": "Rapporten Kundreskontra visar beloppet som en inbetalning utan faktura. Om det var avsikten, låt det stå kvar.",
    "cmp.ledger.do.supplier_journal_no_invoice": "Rapporten Leverantörsreskontra visar beloppet som en utbetalning utan faktura. Om det var avsikten, låt det stå kvar.",
    "cmp.ledger.do.payment_ordered": "När banken har genomfört betalningen, markera OK på betalningen (Leverantör > Betalningar).",
    "cmp.ledger.do.other_account": "Om du inte avsåg att använda konto {other_account}, kreditera fakturan och skapa en ny.",
    "cmp.ledger.do.changed_transaction": "Öppna dokumentets verifikat och kontrollera vilket belopp som är rätt ({posted} på verifikatet, {document} på dokumentet).",
    "cmp.ledger.do.no_transaction": "Om dokumentet inte är en faktura i ingående saldo med datum före startdatumet i Försystem, skapa verifikatet med underhållsfunktionen Skapa verifikat.",
    "cmp.ledger.do.different_dates": "Differensen finns bara under tiden mellan dokumentdatumet och verifikationsdatumet. Om det var avsikten behöver inget rättas.",
    "cmp.ledger.do.credit_missing_invoice": "Kontrollera numret på den faktura som krediteras ({invoice}) på kreditfakturan. Rätta numret med en ny kreditfaktura.",
    "cmp.ledger.do.credit_unconfirmed_invoice": "Godkänn faktura {invoice} eller rätta kreditfakturan.",
    "cmp.ledger.do.credit_other_contact": "Totalsumman är rätt, men de två kundernas saldon är fel. Rätta dem bara om det inte var avsikten.",
    "cmp.ledger.do.supplier_credit_other_contact": "Totalsumman är rätt, men de två leverantörernas saldon är fel. Rätta dem bara om det inte var avsikten.",
    "cmp.ledger.do.opening": "Jämför kontots ingående saldo (Redovisning > Inställningar > Ingående saldon) med de öppna fakturor som registrerades vid starten.",
    "cmp.ledger.do.balance_without_transaction": "Orsaken framgår inte här. Kontakta supporten för Books.",
    "cmp.ledger.do.before_window": "Begär samma jämförelse för {previous} för att se dokumenten från det året.",
    "cmp.ledger.do.prepayment": "Inget behöver rättas. Differensen kvarstår tills förskottet kopplas till en faktura.",
    "cmp.ledger.do.other_document": "Öppna verifikatet och se vilket dokument det kommer från.",
    "cmp.column.measure": "Nyckeltal",
    "cmp.excel.month": "Månad",
    "cmp.month.title": "Månadsöversikt",
    "cmp.month.question": "Hur gick det förra månaden? Hur går det för företaget den här månaden? En översikt för ägaren.",
    "cmp.month.setting": "Månad i formatet YYYY-MM (senast avslutade månad är förvald)",
    "cmp.month.invalid": "Ange en månad i formatet YYYY-MM. Det måste finnas ett föregående år att jämföra med.",
    "cmp.month.future": "Välj den här månaden eller en tidigare månad.",
    "cmp.month.no_sum": "Nyckeltalen har olika enheter och kan inte summeras.",
    "cmp.month.no_group": "Nyckeltalen har olika enheter och kan inte grupperas.",
    "cmp.month.warning": "Tabellen är ingen resultaträkning. Du kan inte dra av leverantörsfakturorna från försäljningen.",
    "cmp.month.unfinished": "Till och med {end}. Jämförelseperioderna är {before_start}–{before} och {last_start}–{last}.",
    "cmp.month.change": "Förändring visar skillnaden mellan {month} och samma månad förra året.",
    "cmp.month.points": "Förändringen i täckningsgrad anges i procentenheter.",
    "cmp.month.sales": "Försäljning exklusive moms",
    "cmp.month.customers": "Fakturerade kunder",
    "cmp.month.margin": "Täckningsgrad %",
    "cmp.month.undefined": "Täckningsgraden kan inte beräknas eftersom nettoförsäljningen var noll eller negativ under alla tre perioderna.",
    "cmp.month.purchases": "Leverantörsfakturor exklusive moms (varor och kostnader)",
    "cmp.month.now": "Nu",
    "cmp.month.as_of": "Saldona gäller just nu, inte vid månadens slut.",
    "cmp.month.ar": "Kundfordringar",
    "cmp.month.ar_overdue": "Förfallna kundfordringar",
    "cmp.month.ap": "Leverantörsskulder",
    "cmp.month.ap_overdue": "Förfallna leverantörsskulder",
    "cmp.month.money": "Pengar på banken och i kassan",
    "cmp.month.accounts": "Saldot kommer från bokföringen och omfattar kontona {accounts}. In- och utbetalningar som ännu inte registrerats saknas.",
    "cmp.month.no_balance": "Books gav inget saldo för {accounts}. Vanligtvis har inget bokförts där.",
    "cmp.month.stock": "Lagervärde",
    "cmp.month.base": "Basvaluta",
    "cmp.month.no_cost": "Täckningsbidrag och täckningsgrad har utelämnats eftersom kostnadspris saknades på alla fakturor och kreditfakturor.",
    "cmp.month.blank_cost": "Fälten för täckningsbidrag och täckningsgrad är tomma för {months} eftersom kostnadspriser saknas.",
    "cmp.month.partial_cost.one": "{month} ({count} av {total} fakturor saknar kostnad, netto {net})",
    "cmp.month.partial_cost.few": "{month} ({count} av {total} fakturor saknar kostnad, netto {net})",
    "cmp.month.partial_cost.many": "{month} ({count} av {total} fakturor saknar kostnad, netto {net})",
    "cmp.month.no_field": "Täckningsbidrag och täckningsgrad är inte tillgängliga eftersom Books inte kunde kontrollera fakturans täckningsbidrag (TotGP).",
    "cmp.month.draft_rate": "Nettobeloppet för ej godkända leverantörsfakturor är okänt eftersom en växelkurs saknas.",
    "cmp.month.zero": "{part}: Värdet var noll, så raden har utelämnats.",
    "cmp.month.skip": "{part} har utelämnats. {why}",
    "cmp.month.timeout": "Tiden räckte inte för att slutföra den här delen.",
    "cmp.month.access": "Den här användaren saknar behörighet.",
    "cmp.month.unavailable": "Books gav inget användbart resultat.",
    "cmp.month.fields": "Books kunde inte kontrollera de fält som behövs.",
    "cmp.month.report": "Den här användaren kan inte köra rapporten.",
    "cmp.month.sales_count": "Försäljningen för {month} omfattade {invoices} och {credits}{customers}.",
    "cmp.month.purchase_count": "Leverantörsfakturor för {month} visas exklusive moms. Godkända fakturor räknas med efter bokföringsdatum. {drafts}",
    "cmp.month.next": "Se MCP/sales-by-month för försäljning per kund eller artikel. Se MCP/purchases-by-month för inköp per leverantör. NL/profit-loss visar månadens resultat. Kontrollera ARVc efter förfallodatum för att se vilka som är sena med betalningen.",
    "cmp.month.invoices.one": "{count} faktura",
    "cmp.month.invoices.few": "{count} fakturor",
    "cmp.month.invoices.many": "{count} fakturor",
    "cmp.month.credits.one": "{count} kreditfaktura",
    "cmp.month.credits.few": "{count} kreditfakturor",
    "cmp.month.credits.many": "{count} kreditfakturor",
    "cmp.month.clients.one": " till {count} kund",
    "cmp.month.clients.few": " till {count} kunder",
    "cmp.month.clients.many": " till {count} kunder",
    "cmp.gp.title": "Täckningsbidrag per månad",
    "cmp.gp.question": "Jämför täckningsbidrag och täckningsgrad med förra årets siffror per månad, kund, artikelgrupp, artikel eller försäljare.",
    "cmp.column.gp_cost": "Kostnad",
    "cmp.column.profit": "Täckningsbidrag",
    "cmp.column.margin": "Täckningsgrad %",
    "cmp.column.last_profit": "Täckningsbidrag förra året",
    "cmp.column.last_margin": "Täckningsgrad % förra året",
    "cmp.column.profit_change": "Förändring i täckningsbidrag",
    "cmp.month.negative": "Förändring % lämnas tom om förra årets värde var negativt.",
    "cmp.gp.no_sum": "Procenttal kan inte summeras.",
    "cmp.gp.unverified": "Books gav varken en fältlista eller värden för {field}. Jag kan inte avgöra om täckningsbidraget är noll eller om fältet inte är tillgängligt.",
    "cmp.gp.basis": "Kostnaden bygger på det kostnadspris som gällde på artikelkortet på fakturadagen. Lagerkostnaden i bokföringen (FIFO) används inte. För att få samma siffror i Books-rapporten ”TB, fakturor” väljer du enbart godkända dokument. Ta med vanliga fakturor, kontantfakturor och kreditfakturor. Välj Kostnadspris som grund för kostnadsberäkningen.",
    "cmp.gp.cost": "Frakt och rader utan artikel ingår i försäljningen utan att öka täckningsbidraget. Därför sänker de täckningsgraden. En artikel utan kostnadspris visas med 100 % täckningsgrad.",
    "cmp.gp.summary.one": "{count} ej godkänd faktura under perioden har utelämnats. Belopp exklusive moms: {net}.",
    "cmp.gp.summary.few": "{count} ej godkända fakturor under perioden har utelämnats. Totalt exklusive moms: {net}.",
    "cmp.gp.summary.many": "{count} ej godkända fakturor under perioden har utelämnats. Totalt exklusive moms: {net}.",
    "cmp.gp.shared": "När den här försäljaren delar en försäljning med andra räknas hela beloppet med.",
    "cmp.gp.no_cost.single": "1 av 1 faktura saknar kostnad. Belopp exklusive moms: {net}.",
    "cmp.gp.no_cost.one": "{count} av {total} fakturor saknar kostnad. Belopp exklusive moms: {net}.",
    "cmp.gp.no_cost.few": "{count} av {total} fakturor saknar kostnad. Totalt exklusive moms: {net}.",
    "cmp.gp.no_cost.many": "{count} av {total} fakturor saknar kostnad. Totalt exklusive moms: {net}.",
    "cmp.gp.all_no_cost": "Täckningsgraden kan inte bedömas.",
    "cmp.gp.missing.one": "Under perioden saknar {count} rad kostnadspris. Försäljningen exklusive moms på raden är {net}.",
    "cmp.gp.missing.few": "Under perioden saknar {count} rader kostnadspris. Försäljningen exklusive moms på dessa rader är totalt {net}.",
    "cmp.gp.missing.many": "Under perioden saknar {count} rader kostnadspris. Försäljningen exklusive moms på dessa rader är totalt {net}.",
    "cmp.gp.split": "En strukturartikel som delats upp i komponenter visas med 100 % täckningsgrad. Kostnaden visas som negativt täckningsbidrag på komponentraderna. Läs raderna tillsammans.",
    "cmp.gp.fifo": "FIFO-kostnad per faktura (valet \"Queued Cost\"). Om utleverans och faktura infaller under olika månader skiljer sig månadens kostnad från beloppet på kostnadskontot. Kör run_report(id=\"SL/gp-invoices\", spec) en månad i taget för perioden {start}–{end}. Börja med sStartDate={start}, sEndDate={first_end}, flags[11]=1, flags[1]=0, flags[5]=1. För tjänster och fakturor för varor som ännu inte levererats visar rapporten 100 % täckningsgrad.",
    "balance.account": "Konto",
    "balance.balance": "Saldo",
    "balance.names": "Namn",
    "balance.payment_modes": "Betalningssätt",
    "books.ivvc.invtype.3": "Kreditfaktura",
    "cmp.sales.title": "Försäljning per månad",
    "cmp.purchases.title": "Inköp per månad",
    "cmp.stock.title": "Artiklar i lager utan försäljning",
    "cmp.orders.title": "Öppna försäljningsorder och lagersaldo",
    "cmp.prices.title": "Priser under kostpris i prislistorna",
    "cmp.customers.title": "Kunder utan fakturor",
    "cmp.column.item": "Artikel",
    "cmp.column.name": "Namn",
    "cmp.column.unit": "Enhet",
    "cmp.column.stock": "I lager",
    "cmp.column.value": "Värde",
    "cmp.column.closed": "Stängd",
    "cmp.column.month": "Månad",
    "cmp.column.sales": "Försäljning",
    "cmp.column.purchases": "Inköp",
    "cmp.column.code": "Kod",
    "cmp.column.total": "Totalt",
    "cmp.column.last_month": "Samma månad i fjol",
    "cmp.column.last_period": "Samma period i fjol",
    "cmp.column.change": "Förändring",
    "cmp.column.change_percent": "Förändring %",
    "cmp.column.deliver": "Att leverera",
    "cmp.column.unconfirmed": "Varav på ej godkända order",
    "cmp.column.short": "Saknas nu",
    "cmp.column.on_order": "På inköpsorder",
    "cmp.column.planned": "Varav på ej godkända inköpsorder",
    "cmp.column.buy": "Att köpa in",
    "cmp.column.orders": "Order med brist",
    "cmp.column.warehouse": "Lagerställe",
    "cmp.column.free": "Ledigt på andra lagerställen",
    "cmp.column.price_list": "Prislista",
    "cmp.column.customer": "Kund",
    "cmp.column.price": "Pris",
    "cmp.column.cost": "Kostpris",
    "cmp.column.difference": "Skillnad",
    "cmp.column.includes_vat": "Ingår moms i priset?",
    "cmp.column.customer_name": "Namn",
    "cmp.column.created": "Skapad",
    "cmp.column.unconfirmed_invoice": "Ej godkänd faktura",
    "cmp.yes": "ja",
    "cmp.no": "nej",
    "cmp.no_item": "(utan artikel)",
    "cmp.none": "(saknas)",
    "cmp.spec.per_warehouse": "Ange yes eller no för per_warehouse.",
    "cmp.spec.warehouse": "Ange koden för ett lagerställe.",
    "cmp.spec.date": "Ange {name} i formatet YYYY-MM-DD.",
    "cmp.spec.invalid": "Ogiltigt datum i fältet {name}.",
    "cmp.spec.order": "Datumet i sStartDate får inte vara senare än datumet i sEndDate.",
    "cmp.spec.months": "Välj högst 12 kalendermånader.",
    "cmp.spec.by": "Välj ett av följande värden för by: {choices}.",
    "cmp.spec.previous": "Ange yes eller no för previous_year.",
    "cmp.spec.year": "Det finns inget föregående år för det här startdatumet.",
    "cmp.purchases.spec.date": "Ange {name} i formatet YYYY-MM-DD.",
    "cmp.purchases.spec.invalid": "Ogiltigt datum i fältet {name}.",
    "cmp.purchases.spec.order": "Datumet i sStartDate får inte vara senare än datumet i sEndDate.",
    "cmp.purchases.spec.months": "Välj högst 12 kalendermånader.",
    "cmp.purchases.spec.by": "Välj ett av följande värden för by: {choices}.",
    "cmp.purchases.spec.previous": "Ange yes eller no för previous_year.",
    "cmp.purchases.spec.year": "Det finns inget föregående år för det här startdatumet.",
    "cmp.advice.omit": "Ta bort föregående år från jämförelsen (previous_year: no).",
    "cmp.advice.shorten_or_omit": "Välj en kortare period eller utelämna föregående år (previous_year: no).",
    "cmp.advice.shorten": "Välj en kortare period.",
    "cmp.advice.month": "Jämför per månad (by: month).",
    "cmp.advice.item": "Välj en artikel (f1).",
    "cmp.advice.price_list": "Välj en prislista (f1).",
    "cmp.limit.lines.one": "Registret {reg}{at} innehåller fler än {count} rad. Upprepa inte samma förfrågan.",
    "cmp.limit.lines.few": "Registret {reg}{at} innehåller fler än {count} rader. Upprepa inte samma förfrågan.",
    "cmp.limit.lines.many": "Registret {reg}{at} innehåller fler än {count} rader. Upprepa inte samma förfrågan.",
    "cmp.limit.records.one": "Registret {reg}{at} innehåller fler än {count} post. Upprepa inte samma förfrågan.",
    "cmp.limit.records.few": "Registret {reg}{at} innehåller fler än {count} poster. Upprepa inte samma förfrågan.",
    "cmp.limit.records.many": "Registret {reg}{at} innehåller fler än {count} poster. Upprepa inte samma förfrågan.",
    "cmp.timeout": "Tiden tog slut när registret {reg} lästes in. Det är för mycket data för ett enda svar.",
    "cmp.slow": "Books svarade för långsamt den här gången. Försök en gång till senare.",
    "cmp.incomplete.one": "Inläsningen av registret {reg} avbröts{at}. {count} post lästes in.",
    "cmp.incomplete.few": "Inläsningen av registret {reg} avbröts{at}. {count} poster lästes in.",
    "cmp.incomplete.many": "Inläsningen av registret {reg} avbröts{at}. {count} poster lästes in.",
    "cmp.no_rows": "Inga rader matchar filtret.",
    "cmp.groups.one": "Visar {count} av {total}. Begränsa urvalet för att se fler.",
    "cmp.groups.few": "Visar {count} av {total}. Begränsa urvalet för att se fler.",
    "cmp.groups.many": "Visar {count} av {total}. Begränsa urvalet för att se fler.",
    "cmp.groups.total.one": "{count} grupp",
    "cmp.groups.total.few": "{count} grupper",
    "cmp.groups.total.many": "{count} grupper",
    "cmp.budget.one": "Visar {count} av {total}. AI-programmet kan ta emot ungefär {limit} per svar. Fler rader får inte plats i ett svar. Summor och grupper omfattar alla rader som matchar filtret. Begränsa urvalet med where eller select för att se resten.",
    "cmp.budget.few": "Visar {count} av {total}. AI-programmet kan ta emot ungefär {limit} per svar. Fler rader får inte plats i ett svar. Summor och grupper omfattar alla rader som matchar filtret. Begränsa urvalet med where eller select för att se resten.",
    "cmp.budget.many": "Visar {count} av {total}. AI-programmet kan ta emot ungefär {limit} per svar. Fler rader får inte plats i ett svar. Summor och grupper omfattar alla rader som matchar filtret. Begränsa urvalet med where eller select för att se resten.",
    "cmp.budget.limit.one": "{count} tecken",
    "cmp.budget.limit.few": "{count} tecken",
    "cmp.budget.limit.many": "{count} tecken",
    "cmp.budget.total.one": "{count} rad som matchar filtret",
    "cmp.budget.total.few": "{count} rader som matchar filtret",
    "cmp.budget.total.many": "{count} rader som matchar filtret",
    "cmp.stock.unavailable": "Lagerlistan var inte tillgänglig. Endast antal visas, utan lagervärde.",
    "cmp.stock.unknown.one": "Lagervärdet är okänt för {count} artikel och ingår därför inte i totalsumman.",
    "cmp.stock.unknown.few": "Lagervärdet är okänt för {count} artiklar och ingår därför inte i totalsumman.",
    "cmp.stock.unknown.many": "Lagervärdet är okänt för {count} artiklar och ingår därför inte i totalsumman.",
    "cmp.stock.empty": "Det finns inga artiklar med positivt lagersaldo som saknar försäljning under perioden.",
    "cmp.stock.current": "Antal och lagervärde avser det aktuella lagersaldot.",
    "cmp.stock.currency": "Basvalutan är {currency}.",
    "cmp.stock.excluded.one": "Även stängda artiklar ingår. Följande har utelämnats: {count} artikel med negativt lagersaldo och {sold}.",
    "cmp.stock.excluded.few": "Även stängda artiklar ingår. Följande har utelämnats: {count} artiklar med negativt lagersaldo och {sold}.",
    "cmp.stock.excluded.many": "Även stängda artiklar ingår. Följande har utelämnats: {count} artiklar med negativt lagersaldo och {sold}.",
    "cmp.stock.sold.one": "{count} såld artikel",
    "cmp.stock.sold.few": "{count} sålda artiklar",
    "cmp.stock.sold.many": "{count} sålda artiklar",
    "cmp.stock.sale": "Ett positivt antal på en godkänd, giltig faktura under perioden räknas som försäljning. En kreditfaktura räknas inte som försäljning och upphäver inte heller en tidigare försäljning.",
    "cmp.sales.cutoff": "Perioden pågår fortfarande. Förra årets försäljning ingår bara till och med {cutoff}.",
    "cmp.purchases.cutoff": "Perioden pågår fortfarande. Förra årets inköp ingår bara till och med {cutoff}.",
    "cmp.sales.empty": "Ingen försäljning matchade urvalet.",
    "cmp.purchases.empty": "Inga inköp matchade urvalet.",
    "cmp.sales.basis": "Försäljningen visas exklusive moms i basvaluta{label}. Godkända fakturor och kontantfakturor som inte har makulerats räknas med efter fakturadatum. Kreditfakturor har dragits av.",
    "cmp.sales.summary.one": "{count} ej godkänd faktura under perioden har utelämnats.",
    "cmp.sales.summary.few": "{count} ej godkända fakturor under perioden har utelämnats.",
    "cmp.sales.summary.many": "{count} ej godkända fakturor under perioden har utelämnats.",
    "cmp.sales.shared": "När flera försäljare delar på en försäljning visas den på en egen rad med alla försäljarkoder.",
    "cmp.purchases.currency": "Beloppen anges i basvaluta ({base}).",
    "cmp.purchases.unknown": "Basvalutan är okänd.",
    "cmp.purchases.basis": "Inköpen visas exklusive moms. {currency} Godkända leverantörsfakturor som inte har makulerats räknas med efter bokföringsdatum. Kreditfakturor har dragits av.",
    "cmp.purchases.summary.one": "{count} ej godkänd leverantörsfaktura under perioden har utelämnats.",
    "cmp.purchases.summary.few": "{count} ej godkända leverantörsfakturor under perioden har utelämnats.",
    "cmp.purchases.summary.many": "{count} ej godkända leverantörsfakturor under perioden har utelämnats.",
    "cmp.purchases.excluded": "Mottagna varor som ännu inte har fakturerats och kostnader utan leverantörsfaktura ingår inte.",
    "cmp.purchases.rates": "Beloppen har räknats om när både valuta och växelkurs angetts på fakturan. Belopp utan växelkurs har behållits oförändrade.",
    "cmp.purchases.missing.one": "{count} leverantörsfaktura har utelämnats eftersom växelkurs saknas.",
    "cmp.purchases.missing.few": "{count} leverantörsfakturor har utelämnats eftersom växelkurs saknas.",
    "cmp.purchases.missing.many": "{count} leverantörsfakturor har utelämnats eftersom växelkurs saknas.",
    "cmp.purchases.other.one": "{count} rad av en annan typ har utelämnats.",
    "cmp.purchases.other.few": "{count} rader av andra typer har utelämnats.",
    "cmp.purchases.other.many": "{count} rader av andra typer har utelämnats.",
    "cmp.orders.more.one": "{numbers} och ytterligare {count}",
    "cmp.orders.more.few": "{numbers} och ytterligare {count}",
    "cmp.orders.more.many": "{numbers} och ytterligare {count}",
    "cmp.orders.checked.one": "Kontrollerade {count} artikel på {orders}.",
    "cmp.orders.checked.few": "Kontrollerade {count} artiklar på {orders}.",
    "cmp.orders.checked.many": "Kontrollerade {count} artiklar på {orders}.",
    "cmp.orders.open.one": "{count} öppen försäljningsorder",
    "cmp.orders.open.few": "{count} öppna försäljningsorder",
    "cmp.orders.open.many": "{count} öppna försäljningsorder",
    "cmp.orders.covered": "Lagret räcker till alla öppna försäljningsorder.",
    "cmp.orders.covered_item": "Det finns tillräckligt av artikel {code} för alla öppna försäljningsorder.",
    "cmp.orders.covered_warehouse": "Ingen öppen försäljningsorder saknar varor på lagerställe {warehouse}.",
    "cmp.orders.covered_both": "Ingen öppen försäljningsorder saknar artikel {code} på lagerställe {warehouse}.",
    "cmp.orders.enough.one": "Följande har utelämnats: {count} artikel med tillräckligt lagersaldo och {excluded}.",
    "cmp.orders.enough.few": "Följande har utelämnats: {count} artiklar med tillräckligt lagersaldo och {excluded}.",
    "cmp.orders.enough.many": "Följande har utelämnats: {count} artiklar med tillräckligt lagersaldo och {excluded}.",
    "cmp.orders.enough_split.one": "Följande har utelämnats: {count} kombination av artikel och lagerställe med tillräckligt lagersaldo och {excluded}.",
    "cmp.orders.enough_split.few": "Följande har utelämnats: {count} kombinationer av artikel och lagerställe med tillräckligt lagersaldo och {excluded}.",
    "cmp.orders.enough_split.many": "Följande har utelämnats: {count} kombinationer av artikel och lagerställe med tillräckligt lagersaldo och {excluded}.",
    "cmp.orders.excluded.one": "{count} artikel som inte lagerförs",
    "cmp.orders.excluded.few": "{count} artiklar som inte lagerförs",
    "cmp.orders.excluded.many": "{count} artiklar som inte lagerförs",
    "cmp.orders.priority": "Även ej godkända försäljningsorder ingår. Varorna tilldelas den äldsta ordern först. Antalet som återstår att ta emot på öppna inköpsorder har dragits av från inköpsbehovet.",
    "cmp.orders.main.one": "Huvudlagerstället {main} användes för {count} försäljningsorderrad och {purchases} utan angivet lagerställe.",
    "cmp.orders.main.few": "Huvudlagerstället {main} användes för {count} försäljningsorderrader och {purchases} utan angivet lagerställe.",
    "cmp.orders.main.many": "Huvudlagerstället {main} användes för {count} försäljningsorderrader och {purchases} utan angivet lagerställe.",
    "cmp.orders.no_main.one": "Inget huvudlagerställe har angetts. {count} försäljningsorderrad och {purchases} saknar lagerställe. För dessa rader räknas lagersaldot som noll.",
    "cmp.orders.no_main.few": "Inget huvudlagerställe har angetts. {count} försäljningsorderrader och {purchases} saknar lagerställe. För dessa rader räknas lagersaldot som noll.",
    "cmp.orders.no_main.many": "Inget huvudlagerställe har angetts. {count} försäljningsorderrader och {purchases} saknar lagerställe. För dessa rader räknas lagersaldot som noll.",
    "cmp.orders.purchase_lines.one": "{count} inköpsorderrad",
    "cmp.orders.purchase_lines.few": "{count} inköpsorderrader",
    "cmp.orders.purchase_lines.many": "{count} inköpsorderrader",
    "cmp.orders.move": "En överföring från ett annat lagerställe kan täcka bristen.",
    "cmp.orders.no_sum": "Summera inte det lediga lagersaldot. Samma varor kan visas på flera rader.",
    "cmp.orders.varieties": "På vissa orderrader anges en artikelvariant. Lagersaldot omfattar alla varianter av varje artikel.",
    "cmp.prices.basis": "Priserna, även kundspecifika priser, har jämförts med kostpriset på artikelkortet.",
    "cmp.prices.excluded": "Utelämnade prisrader: {reasons}.",
    "cmp.prices.separator": "; ",
    "cmp.prices.higher.one": "{count} (priset är lika med eller högre än kostpriset)",
    "cmp.prices.higher.few": "{count} (priset är lika med eller högre än kostpriset)",
    "cmp.prices.higher.many": "{count} (priset är lika med eller högre än kostpriset)",
    "cmp.prices.zero.one": "{count} (priset saknas, är noll eller är negativt)",
    "cmp.prices.zero.few": "{count} (priset saknas, är noll eller är negativt)",
    "cmp.prices.zero.many": "{count} (priset saknas, är noll eller är negativt)",
    "cmp.prices.cost.one": "{count} (artikeln saknar kostpris)",
    "cmp.prices.cost.few": "{count} (artikeln saknar kostpris)",
    "cmp.prices.cost.many": "{count} (artikeln saknar kostpris)",
    "cmp.prices.inactive.one": "{count} (prislistan har gått ut eller har ännu inte börjat gälla)",
    "cmp.prices.inactive.few": "{count} (prislistan har gått ut eller har ännu inte börjat gälla)",
    "cmp.prices.inactive.many": "{count} (prislistan har gått ut eller har ännu inte börjat gälla)",
    "cmp.prices.unknown.one": "{count} (okänd prislista)",
    "cmp.prices.unknown.few": "{count} (okänd prislista)",
    "cmp.prices.unknown.many": "{count} (okänd prislista)",
    "cmp.prices.vat.one": "{count} pris inklusive moms ligger inte under kostpriset men kan göra det exklusive moms ({names}).",
    "cmp.prices.vat.few": "{count} priser inklusive moms ligger inte under kostpriset men kan göra det exklusive moms ({names}).",
    "cmp.prices.vat.many": "{count} priser inklusive moms ligger inte under kostpriset men kan göra det exklusive moms ({names}).",
    "cmp.prices.foreign.one": "{count} rad i en annan valuta har utelämnats ({names}).",
    "cmp.prices.foreign.few": "{count} rader i en annan valuta har utelämnats ({names}).",
    "cmp.prices.foreign.many": "{count} rader i en annan valuta har utelämnats ({names}).",
    "cmp.prices.no_base.one": "Det gick inte att läsa in basvalutan. {count} rad från prislistor med angiven valuta har utelämnats ({names}).",
    "cmp.prices.no_base.few": "Det gick inte att läsa in basvalutan. {count} rader från prislistor med angiven valuta har utelämnats ({names}).",
    "cmp.prices.no_base.many": "Det gick inte att läsa in basvalutan. {count} rader från prislistor med angiven valuta har utelämnats ({names}).",
    "cmp.prices.empty": "Inget jämförbart pris är lägre än kostpriset.",
    "cmp.customers.checked.one": "Kontrollerade {count} aktiv kund.",
    "cmp.customers.checked.few": "Kontrollerade {count} aktiva kunder.",
    "cmp.customers.checked.many": "Kontrollerade {count} aktiva kunder.",
    "cmp.customers.confirmed.one": "{count} kund med en godkänd, giltig faktura under perioden har utelämnats.",
    "cmp.customers.confirmed.few": "{count} kunder med en godkänd, giltig faktura under perioden har utelämnats.",
    "cmp.customers.confirmed.many": "{count} kunder med en godkänd, giltig faktura under perioden har utelämnats.",
    "cmp.customers.removed.one": "{count} kund med aktiviteter under perioden har utelämnats.",
    "cmp.customers.removed.few": "{count} kunder med aktiviteter under perioden har utelämnats.",
    "cmp.customers.removed.many": "{count} kunder med aktiviteter under perioden har utelämnats.",
    "cmp.customers.blank.one": "{count} aktivitet saknade kundkod.",
    "cmp.customers.blank.few": "{count} aktiviteter saknade kundkod.",
    "cmp.customers.blank.many": "{count} aktiviteter saknade kundkod.",
    "cmp.customers.empty": "Ingen aktiv kund uppfyller villkoren.",
    "cmp.customers.listed.one": "Listan innehåller {count} kund. {unconfirmed}. {none}.",
    "cmp.customers.listed.few": "Listan innehåller {count} kunder. {unconfirmed}. {none}.",
    "cmp.customers.listed.many": "Listan innehåller {count} kunder. {unconfirmed}. {none}.",
    "cmp.customers.unconfirmed.one": "{count} kund har en ej godkänd faktura under perioden",
    "cmp.customers.unconfirmed.few": "{count} kunder har en ej godkänd faktura under perioden",
    "cmp.customers.unconfirmed.many": "{count} kunder har en ej godkänd faktura under perioden",
    "cmp.customers.none.one": "{count} kund saknar helt fakturor under perioden",
    "cmp.customers.none.few": "{count} kunder saknar helt fakturor under perioden",
    "cmp.customers.none.many": "{count} kunder saknar helt fakturor under perioden",
    "cmp.excel.by": "Gruppera efter",
    "cmp.excel.previous_year": "Jämför med föregående år (standardvärde ja)",
    "cmp.excel.f1": "En kod för vald gruppering",
    "cmp.excel.item_code": "Artikelkod",
    "cmp.excel.price_list": "Prislistekod",
    "cmp.excel.per_warehouse": "Per lagerställe (standardvärde nej)",
    "cmp.excel.warehouse": "Kod för ett lagerställe (aktiverar per_warehouse)",
    "cmp.excel.activities": "Uteslut även kunder med aktiviteter",
    "cmp.excel.supplier": "Leverantör",
    "cmp.excel.item_group": "Artikelgrupp",
    "cmp.excel.account": "Kostnadskonto",
    "cmp.excel.salesperson": "Försäljare",
    "column.code": "Kod",
    "column.name": "Namn",
    "column.other": "Övrigt",
    "excel.(blank)": "(tomt)",
    "excel.Company": "Företag",
    "excel.Currency split": "Per valuta",
    "excel.Full report footer": "Slutrader från hela rapporten",
    "excel.Group by": "Grupperat efter",
    "excel.Match": "Exakt träff",
    "excel.Note": "Anmärkning",
    "excel.Notice": "Meddelande",
    "excel.Period": "Period",
    "excel.Range": "Intervall",
    "excel.Register": "Register",
    "excel.Report": "Rapport",
    "excel.Rows": "Rader",
    "excel.Sort": "Sorterat efter",
    "excel.Spec": "Rapportfilter",
    "excel.Time": "Tid",
    "excel.Total": "Totalt",
    "excel.Where": "Filter",
    "excel.base_currency": "Basvaluta",
    "excel.gdpr": (
        "Om du delar personuppgifter med en AI-tjänst ansvarar du för att följa dataskyddsförordningen "
        "(GDPR)."
    ),
    "excel.invoices": "Fakturor",
    "excel.orders": "Kundorder",
    "excel.other_currencies": "Andra valutor",
    "excel.rows": "Rader",
    "excel.serials": "Dokumentnummer",
    "excel.service orders": "Serviceorder",
    "excel.totals": "Totalsummor",
    "excel.totals_in_base_currency": "Totalsummor i basvaluta",
    "field.accnumber": "Kontonummer",
    "field.action": "Åtgärd",
    "field.acttype": "Aktivitetstyp",
    "field.actvc.contact": "Kontaktperson",
    "field.actvc.cucode": "Kontaktkod",
    "field.actvc.cuname": "Kontaktnamn",
    "field.actvc.okflag": "Klar",
    "field.actvc.transdate": "Aktivitetsdatum",
    "field.alternativecode": "Alternativ kod",
    "field.apvc.bookrval": "Utestående belopp i basvaluta",
    "field.apvc.invoicenr": "Leverantörens fakturanummer",
    "field.apvc.rval": "Utestående belopp",
    "field.apvc.sernr": "Dokumentnummer",
    "field.arcurncycode": "Valuta",
    "field.artcode": "Artikelkod",
    "field.arvc.bookrval": "Utestående belopp i basvaluta",
    "field.arvc.invoicenr": "Fakturanummer",
    "field.arvc.rval": "Utestående belopp",
    "field.bankcurncy": "Bankvaluta",
    "field.bankfeeval": "Bankavgift",
    "field.bankval": "Bankbelopp",
    "field.barcode": "Streckkod",
    "field.basesum4": "Totalt i basvaluta",
    "field.closed": "Stängd",
    "field.code": "Kod",
    "field.comment": "Kommentar",
    "field.contact_name": "Kontaktnamn",
    "field.credinv": "Faktura som krediteras",
    "field.curncycode": "Valuta",
    "field.curpayval": "Totalt betalningsbelopp i valuta",
    "field.custcode": "Kundkod",
    "field.custcontact": "Kontaktperson hos kunden",
    "field.custname": "Kundnamn",
    "field.custordnr": "Kundens ordernummer",
    "field.cuvc.already": "Redan markerade roller",
    "field.cuvc.code": "Kontaktkod",
    "field.cuvc.contacts": "Kontakter",
    "field.cuvc.countrycode": "Landskod",
    "field.cuvc.custtype": "Kontakttyp",
    "field.cuvc.cutype": "Kund",
    "field.cuvc.email": "E-post",
    "field.cuvc.invaddr0": "Adress",
    "field.cuvc.invaddr1": "Adressrad 2",
    "field.cuvc.invaddr2": "Ort",
    "field.cuvc.invaddr3": "Postnummer",
    "field.cuvc.mobile": "Mobiltelefon",
    "field.cuvc.person": "Kontaktperson",
    "field.cuvc.phone": "Telefon",
    "field.cuvc.region": "Region",
    "field.cuvc.role": "Kontaktroll",
    "field.cuvc.vetype": "Leverantör",
    "field.cuvc.wwwaddr": "Webbplats",
    "field.deadlinedate": "Datum för tidsfristen",
    "field.deadlinetime": "Klockslag för tidsfristen",
    "field.doneflag": "Slutförd",
    "field.duedate": "Förfallodatum",
    "field.enddate": "Slutdatum",
    "field.endtime": "Sluttid",
    "field.excveinvoicenr": "Leverantörens fakturanummer",
    "field.expvc.docnr": "Dokumentnummer",
    "field.expvc.expdate": "Kvittodatum",
    "field.expvc.name": "Den anställdes namn",
    "field.expvc.payval": "Utläggsrapportens totalsumma",
    "field.expvc.person": "Anställd",
    "field.expvc.ppoknr": "Nummer på kopplad utbetalning",
    "field.expvc.sum": "Belopp inklusive moms",
    "field.expvc.transdate": "Datum för utläggsrapport",
    "field.exvatprice": "Pris exklusive moms",
    "field.field": "Fält",
    "field.invalid": "Makulerad",
    "field.invc.also_on": "Används även av artiklarna",
    "field.invc.code": "Artikelkod",
    "field.invc.group": "Artikelgrupp",
    "field.invc.items": "Artiklar",
    "field.invc.name": "Artikelnamn",
    "field.invc.terminated": "Stängd",
    "field.invc.unittext": "Enhet",
    "field.invc.uprice1": "Försäljningspris",
    "field.invdate": "Fakturadatum",
    "field.invtype": "Fakturatyp",
    "field.ipvc.cupnr": "Förskottsbetalningens nummer",
    "field.ipvc.invoicenr": "Kundfakturans nummer",
    "field.ipvc.paydate": "Inbetalningsdatum",
    "field.ipvc.recval": "Mottaget belopp",
    "field.ipvc.transdate": "Inbetalningsdatum",
    "field.item_name": "Artikelnamn",
    "field.itemtype": "Artikeltyp",
    "field.ivvc.addr0": "Kundens namn på dokumentet",
    "field.ivvc.invcomment": "Fakturakommentar",
    "field.ivvc.paydate": "Förfallodatum för betalning",
    "field.ivvc.sernr": "Fakturanummer",
    "field.ivvc.sum1": "Totalt exklusive moms",
    "field.ivvc.sum3": "Moms",
    "field.ivvc.transdate": "Bokföringsdatum",
    "field.location": "Lagerställe",
    "field.mainpersons": "Ansvariga",
    "field.name": "Namn",
    "field.objects": "Objekt",
    "field.objstr": "Objekt",
    "field.officialsernr": "Officiellt serienummer",
    "field.okby": "Godkänd av",
    "field.okflag": "Godkänd",
    "field.okmark": "Markering för godkännande",
    "field.operation": "Åtgärd",
    "field.opvc.orderedflag": "Beställd",
    "field.opvc.paydate": "Betalningsdatum",
    "field.opvc.recval": "Belopp att betala",
    "field.opvc.transdate": "Bokföringsdatum",
    "field.opvc.visernr": "Leverantörsfakturans nummer i Books",
    "field.orddate": "Orderdatum",
    "field.ordernr": "Ordernummer",
    "field.orvc.addr0": "Kundens namn på dokumentet",
    "field.orvc.quotenr": "Offertnummer",
    "field.orvc.sernr": "Ordernummer",
    "field.ourcontact": "Vår representant",
    "field.paydeal": "Betalningsvillkor",
    "field.paymode": "Betalningssätt",
    "field.payval": "Totalt betalningsbelopp",
    "field.plcode": "Prislista",
    "field.pldefvc.code": "Prislistans kod",
    "field.plvc.custcode": "Kund som priset gäller för",
    "field.ponr": "Inköpsorderns nummer",
    "field.price": "Enhetspris",
    "field.projnr": "Projektnummer",
    "field.puvc.already_received": "Tidigare inleveranser",
    "field.puvc.closed_in_books": "Stängd i Books",
    "field.puvc.comment_in_books": "Kommentar i Books",
    "field.puvc.document": "Dokumentnummer",
    "field.puvc.left_after": "Kvar att ta emot efter denna inleverans",
    "field.puvc.name": "Artikelnamn",
    "field.puvc.order_discount": "Orderrabatt",
    "field.puvc.order_price": "Enhetspris på ordern",
    "field.puvc.order_sum": "Orderradens summa som enhetspriset beräknas på",
    "field.puvc.ordered": "Beställt",
    "field.puvc.ordrow": "Orderrad (från 0)",
    "field.puvc.price_set_by": "Enhetspris fastställt av",
    "field.puvc.received": "Redan mottaget",
    "field.puvc.receiving_now": "Tas emot nu",
    "field.puvc.total": "Totalt",
    "field.puvc.total_set_by": "Totalsumma fastställd av",
    "field.puvc.transdate": "Inleveransdatum",
    "field.puvc.will_change_stock_by": "Ökning av lagersaldot per artikel",
    "field.qtdate": "Offertdatum",
    "field.qtvc.addr0": "Kundens namn på dokumentet",
    "field.qtvc.sernr": "Offertnummer",
    "field.quant": "Antal",
    "field.rate": "Växelkurs",
    "field.record_id": "Postens identifierare",
    "field.refstr": "Referensnummer",
    "field.refused": "Avvisad",
    "field.regdate": "Registrerad den",
    "field.register": "Register",
    "field.regnr1": "Registreringsnummer",
    "field.regnr2": "Registreringsnummer 2",
    "field.regtime": "Registreringstid",
    "field.rows_total": "Summa för alla rader (antal × pris)",
    "field.salesman": "Försäljare",
    "field.sernr": "Dokumentnummer",
    "field.shipdate": "Leveransdatum",
    "field.shvc.addr0": "Kundens namn på dokumentet",
    "field.shvc.ship": "Levererat antal",
    "field.spec": "Beskrivning",
    "field.startdate": "Startdatum",
    "field.starttime": "Starttid",
    "field.sum": "Belopp",
    "field.sum4": "Totalt inklusive moms",
    "field.text": "Text",
    "field.trvc.credval": "Kredit",
    "field.trvc.curcredval": "Kredit i valuta",
    "field.trvc.curdebval": "Debet i valuta",
    "field.trvc.curncy": "Valuta",
    "field.trvc.debval": "Debet",
    "field.trvc.intyc": "Delsystem",
    "field.trvc.number": "Verifikationsnummer",
    "field.trvc.transdate": "Bokföringsdatum",
    "field.unitcode": "Enhet",
    "field.uprice": "Enhetspris",
    "field.validuntildate": "Giltig till",
    "field.value": "Värde",
    "field.vatcode": "Momskod",
    "field.vatnr": "Momsregistreringsnummer",
    "field.vatval": "Momsbelopp",
    "field.vecode": "Leverantörskod",
    "field.veitemcode": "Leverantörens artikelkod",
    "field.vename": "Leverantörsnamn",
    "field.vivc.invoicenr": "Leverantörens fakturanummer",
    "field.vivc.transdate": "Bokföringsdatum",
    "field.vrebate": "Rabatt %",
    "field.why": "Orsak",
    "file.amounts": (
        "På {inclusive} dokument ingår moms i priserna. I totalsumman har momsen dragits av från Sum1 för "
        "dessa dokument."
    ),
    "file.credit": " {negative} av dem har negativt belopp (tillgodohavande), inte skuld.",
    "file.download": "Ladda ned",
    "file.due_all": "Alla {count} fakturor saknar förfallodatum.{credit} De finns med i filen.",
    "file.due_single": "Den enda fakturan saknar förfallodatum.{credit} Den finns med i filen.",
    "file.due_some_many": "{count} av {total} fakturor saknar förfallodatum.{credit} De finns med i filen.",
    "file.due_some_one": "{count} av {total} fakturor saknar förfallodatum.{credit} Den finns med i filen.",
    "file.empty": "Inga poster har värden i följande fält: {fields}.",
    "file.lines_header_many": (
        "{fields} är radfält i {register}. find_records läser bara dokumenthuvudet i {register}. Därför "
        "saknas dessa kolumner i svaret. Kör en rapport (find_report) eller öppna ett dokument med "
        "show_documents för att se raderna."
    ),
    "file.lines_header_one": (
        "{fields} är ett radfält i {register}. find_records läser bara dokumenthuvudet i {register}. Därför "
        "saknas denna kolumn i svaret. Kör en rapport (find_report) eller öppna ett dokument med "
        "show_documents för att se raderna."
    ),
    "file.lines_invoice_many": (
        "find_records läser inte fälten {fields} på fakturaraderna. I {register} läser funktionen följande "
        "radfält: {available}. Använd find_report för att se försäljning och bruttovinst per artikel."
    ),
    "file.lines_invoice_one": (
        "find_records läser inte fältet {fields} på fakturaraderna. I {register} läser funktionen följande "
        "radfält: {available}. Använd find_report för att se försäljning och bruttovinst per artikel."
    ),
    "file.lines_other_many": (
        "find_records läser inte radfälten {fields}. I {register} läser funktionen följande radfält: "
        "{available}. Kör en rapport (find_report) eller öppna ett dokument med show_documents för att se "
        "raderna."
    ),
    "file.lines_other_one": (
        "find_records läser inte radfältet {fields}. I {register} läser funktionen följande radfält: "
        "{available}. Kör en rapport (find_report) eller öppna ett dokument med show_documents för att se "
        "raderna."
    ),
    "file.missing": (
        "Här saknar {register} fältet {names}. Därför saknas kolumnen i svaret. Det betyder inte att fältet "
        "är tomt."
    ),
    "file.missing_many": (
        "Här saknar {register} fälten {names}. Därför saknas kolumnerna i svaret. Det betyder inte att "
        "fälten är tomma."
    ),
    "file.no_date": "Poster som saknar detta datum finns inte med i filen: {fields}.",
    "file.period": "Excellent Books bekräftade inte vilken period eller vilket intervall som användes.",
    "file.rows": "På de rader som visas ingår moms i Sum1 om dokumentet har priser inklusive moms.",
    "file.secret": "Lösenord, nycklar och kortuppgifter har utelämnats.",
    "file.title": "Ladda ned fil",
    "file.unavailable": "Filen är inte tillgänglig.",
    "file.vat_many": (
        "Beloppen är inklusive moms för {inclusive} order med InclVAT 1. Övriga belopp är exklusive moms."
    ),
    "file.vat_none": "Beloppen är exklusive moms.",
    "file.vat_one": (
        "Beloppen är inklusive moms för {inclusive} order med InclVAT 1. Övriga belopp är exklusive moms."
    ),
    "group.count": "Antal",
    "group.currency": "Valuta",
    "group.key": "Grupp",
    "group.name": "Namn",
    "group.records": "Poster",
    "hosted.approval_many": "Godkännandet gäller i ytterligare {minutes} minuter",
    "hosted.approval_one": "Godkännandet gäller i ytterligare 1 minut",
    "hosted.gdpr": (
        "## Dina uppgifter och ditt beslut\n\nSvaren kan innehålla personuppgifter från ditt Excellent "
        "Books. Exempel är namn, personnummer, e-postadresser, telefonnummer och meddelanden. Även "
        "löneverifikat i huvudboken kan innehålla personuppgifter. Register och rapporter för "
        "personal och löner är inte tillgängliga via den här anslutningen.\n\nAnslutningen skickar "
        "svaren till leverantören av din AI-tjänst. Leverantören kan lagra uppgifterna utanför EU.\n\n"
        "Ditt företag är personuppgiftsansvarigt för dessa uppgifter. Ditt företag avgör om "
        "leverantören av AI-tjänsten får ta emot dem enligt dataskyddsförordningen (GDPR) och ditt "
        "avtal med leverantören. Excellent kan inte fatta beslutet åt dig.\n\n## Inloggning och "
        "utloggning\n\n- Du loggar in med MyStandard. Excellent ser aldrig ditt lösenord till Books.\n- "
        "Excellent lagrar din inloggningstoken i krypterad form så att du förblir inloggad.\n- För att "
        "logga ut skriver du till AI-tjänsten: ”Logga ut mig från Excellent Books.”\n- Om du bara tar "
        "bort anslutningen från AI-appen är du fortfarande inloggad.\n- Om du inte använder "
        "anslutningen på 30 dagar loggar den ut dig.\n\n## Så överförs uppgifterna\n\n- Förfrågningar och "
        "svar går via Excellents servrar i Estland (EU).\n- Om du ber om hjälp med produkten "
        "formulerar AI-tjänsten en fråga och skickar den till Excellents hjälpserver. Frågan kan "
        "innehålla uppgifter från ditt Books-system. Servern sparar inte frågan.\n- Om du även lägger "
        "till Excellent Knowledge-anslutningen kan AI-tjänsten skicka söktext till Excellent. Texten "
        "kan innehålla uppgifter från ditt Books-system. Servern sparar de senaste 1 000 sökningarna "
        "i minnet tillsammans med tidpunkt och nätverksadress. Sökningarna raderas när servern "
        "startar om.\n\n## Ändringar i Excellent Books\n\n- Anslutningen sparar ingenting förrän du "
        "godkänner ändringen.\n- Du ser en förhandsvisning innan du godkänner. AI-tjänsten ser den "
        "också.\n- Om en ändring påverkar huvudboken, lagersaldot eller en betalning framgår det av "
        "förhandsvisningen.\n- Du godkänner på godkännandesidan. Om du aktiverar godkännande i chatten "
        "kan du godkänna de flesta ändringar med ett ja i chatten. Anslutningen kan inte kontrollera "
        "att det var du som svarade ja.\n- En ändring som väntar på godkännande finns bara i serverns "
        "minne. Den raderas när servern startar om.\n- Books sparar ändringen under ditt användarnamn.\n\n"
        "## Det här registrerar Excellent\n\n- För varje förfrågan: tidpunkt, verktyg, resultat, "
        "varaktighet, version, typ av AI-app, din Books-server och företagskod, en beteckning för "
        "anslutningen, rapporten, registret eller hjälpsidan, antalet läsningar från Books och hur "
        "lång tid de tog samt antalet poster.\n- För varje godkänd ändring: tidpunkt, en beteckning "
        "för anslutningen, register, åtgärd, en referens till godkännandet, väntetid, hur du loggade "
        "in, resultat, varaktighet, antalet poster och rader, om en lagerrörelse skedde samt "
        "dokumentnummer.\n- För varje inloggning: tidpunkt, en beteckning för anslutningen, dina val "
        "samt AI-appens namn och returadress.\n- För varje webbförfrågan: tidpunkt, nätverksadress, "
        "sida och vanligtvis namnet på webbläsaren eller appen.\n- Förutom dokumentnumret innehåller "
        "loggarna över förfrågningar och ändringar inga fältvärden, förhandsvisningar eller frågor. "
        "Excellent raderar loggposterna efter cirka 90 dagar eller tidigare.\n- Excellent sparar "
        "dagssummorna för varje företag längre för att beräkna priset på tjänsten."
    ),
    "hosted.gone": (
        "Ändringen väntar inte längre på godkännande. Tiden kan ha gått ut, ändringen kan ha avvisats eller "
        "så kan den ha försvunnit när tjänsten startade om. Om du klickade på ”Godkänn” ska du kontrollera i "
        "Excellent Books innan du ber AI-tjänsten förbereda ändringen igen."
    ),
    "hosted.hosted_approval_expired": (
        "Godkännandet har gått ut. Inget sparades. Skapa en ny förhandsvisning."
    ),
    "hosted.hosted_approval_until": "Godkännandet gäller till",
    "hosted.hosted_approved": "Godkänt. Gå tillbaka till chatten för att fortsätta.",
    "hosted.hosted_audit_notice": (
        "Excellent sparar granskningsloggen för skrivoperationer i cirka 90 dagar. Loggen innehåller även "
        "dokumentnumret. Förhandsvisningen finns kvar i minnet."
    ),
    "hosted.hosted_audit_unavailable": (
        "Granskningsloggen för skrivoperationer är inte tillgänglig. Be AI-tjänsten förbereda ändringen igen "
        "innan du godkänner den."
    ),
    "hosted.hosted_client": "AI-app (namnet som appen själv anger)",
    "hosted.hosted_client_unknown": "Appen angav inget namn",
    "hosted.hosted_draining": (
        "Tjänsten startar om. Om du redan har godkänt ändringen ska du först kontrollera i Excellent Books. "
        "När tjänsten är igång igen loggar du in på nytt och ber AI-tjänsten förbereda ändringen igen."
    ),
    "hosted.hosted_empty": "Inga förhandsvisningar väntar på ditt godkännande.",
    "hosted.hosted_inbox": "Ändringar som väntar på din granskning",
    "hosted.hosted_open_where_connected": (
        "Öppna länken i webbläsaren där du anslöt till Excellent Books. Länken fungerar där tills tjänsten "
        "startar om. Om tjänsten har startat om eller du vill godkänna i en annan webbläsare kopplar du från "
        "Excellent Books i AI-tjänsten och ansluter igen. Om du redan har klickat på ”Godkänn” ska du först "
        "kontrollera i Excellent Books. Ändringen kan redan ha sparats. När du har anslutit igen ber du "
        "AI-tjänsten förbereda ändringen på nytt. Om du har aktiverat godkännande i chatten fungerar det "
        "även efter omstart."
    ),
    "hosted.hosted_open_where_connected_title": "Öppna länken där du anslöt",
    "hosted.hosted_preview_until": "Förhandsvisningen gäller till",
    "hosted.hosted_signin_time": "Inloggad",
    "hosted.preview_many": "Förhandsvisningen gäller i ytterligare {minutes} minuter",
    "hosted.preview_one": "Förhandsvisningen gäller i ytterligare 1 minut",
    "hosted.signed_in_many": "för {minutes} minuter sedan",
    "hosted.signed_in_now": "Nyss",
    "hosted.signed_in_one": "för 1 minut sedan",
    "hosted.signin_changes": "Ändringar",
    "hosted.signin_done_signout": (
        "För att logga ut skriver du till AI-tjänsten: ”Logga ut mig från Excellent Books.”"
    ),
    "hosted.signin_personal_data": "Personuppgifter",
    "hosted.signout_help": (
        "Skriv till AI-tjänsten: ”Logga ut mig från Excellent Books.” Du loggas ut direkt. Om du bara tar "
        "bort anslutningen från AI-appen är du fortfarande inloggad. Du kan också återkalla åtkomsten i "
        "MyStandard. Det får effekt inom en timme."
    ),
    "hosted.signout_title": "Så loggar du ut",
    "invoice.1": "Faktura",
    "invoice.2": "Kontantfaktura",
    "invoice.3": "Kreditfaktura",
    "message.activity_done": (
        "Aktiviteten markeras som klar (OK). Därefter avvisar Books alla ändringar av aktiviteten. Du kan "
        "inte öppna den igen via den här anslutningen. Bara en person i Excellent Books kan rätta den."
    ),
    "message.apply_note": "Inget har sparats ännu.",
    "message.attach_access": (
        "Den här Excellent Books-servern tillåter inte filöverföring via anslutningen. Be administratören "
        "tillåta WebExcellentAPI för den här användaren."
    ),
    "message.attach_duplicate": "Två filer har samma namn och storlek i kilobyte. Byt namn på en av dem.",
    "message.attach_uncertain": (
        "Kontrollera posten i Excellent Books. Om filen saknas, försök igen efter {time}."
    ),
    "message.attach_unsupported": (
        "Books kan inte spara filer på den här typen av post via anslutningen. Bifoga filen i Excellent "
        "Books."
    ),
    "message.bank_fee_invoice": (
        "Bankavgiften för faktura {invoice} är {fee}. Excellent Books bokför det mottagna beloppet "
        "mot fakturan eller förskottsbetalningen och bokför avgiften för sig, från bankkontot till "
        "kontot för banktjänster. Om banken drog av avgiften före insättningen är det mottagna "
        "beloppet hela det belopp som kunden betalade."
    ),
    "message.bank_fee_line": (
        "Bankavgiften på den här raden är {fee}. Excellent Books bokför det mottagna beloppet mot "
        "fakturan eller förskottsbetalningen och bokför avgiften för sig, från bankkontot till kontot "
        "för banktjänster. Om banken drog av avgiften före insättningen är det mottagna beloppet hela "
        "det belopp som kunden betalade."
    ),
    "message.contact_default": (
        "Excellent Books markerar ”Kund” för nya kontakter. Om det här är en leverantör, säg till i chatten."
    ),
    "message.contact_duplicate_number": (
        "Kontakterna {other} och {code} har samma {number_kind}. Det kan vara samma företag. Kontrollera "
        "innan du godkänner. Excellent Books sparar kontakten ändå."
    ),
    "message.contact_exists": "Det finns redan en kontakt med den här koden.",
    "message.contacts_all_roles_present": (
        "Inget att planera eller spara. Alla begärda roller är redan markerade."
    ),
    "message.contacts_nothing_to_plan": (
        "Inget att planera eller spara. Se ”Avvisad” och ”Redan markerade roller”."
    ),
    "message.conversion": (
        "Kunden, raderna och totalsumman som visas kommer från källdokumentet. Excellent Books väljer rader "
        "och antal och skapar ett dokument som inte är godkänt. Anslutningen läser det nya dokumentet igen "
        "för att kontrollera det."
    ),
    "message.conversion_credit": (
        "Excellent Books skapar en kreditfaktura för hela fakturan med dagens datum. Kreditfakturan är inte "
        "godkänd. När kreditfakturan senare godkänns minskar kundens saldo."
    ),
    "message.conversion_found": (
        "Nytt på källdokumentet sedan förhandsvisningen: {numbers}. Dokumentet kan också tillhöra en annan "
        "användare."
    ),
    "message.conversion_hold": "Books skapade ingen faktura. Kontakt {contact} är markerad som ”Spärrad”, och Books skapar ingen faktura från en order förrän markeringen har tagits bort.",
    "message.conversion_links": (
        "Befintliga utleveranser: {deliveries}. Befintliga fakturor: {invoices}. Kontrollera antalet på "
        "varje rad i det nya dokumentet innan du godkänner det."
    ),
    "message.conversion_nothing": (
        "Books skapade inget dokument. Vanligtvis har hela ordern redan levererats eller fakturerats."
    ),
    "message.credit_currency_mismatch": (
        "Det gick inte att jämföra kreditfakturan med faktura {invoice} i förhandsvisningen. Valutorna "
        "skiljer sig åt."
    ),
    "message.credit_earlier": "Faktura {invoice} har redan kreditfakturor: {history}.",
    "message.credit_history": (
        "Utestående belopp på faktura {invoice} är {open}. Tidigare kreditfakturor: {history}."
    ),
    "message.credit_history_empty": (
        "Utestående belopp på faktura {invoice} är {open}. Det finns inga tidigare kreditfakturor."
    ),
    "message.credit_history_limited": (
        "Utestående belopp på faktura {invoice} är {open}. Bland tidigare kreditfakturor finns {history}. "
        "Det gick inte att jämföra kreditfakturan med faktura {invoice} i förhandsvisningen. Minst {limit} "
        "poster hänvisar till denna faktura."
    ),
    "message.credit_history_limited_empty": (
        "Utestående belopp på faktura {invoice} är {open}. Det gick inte att jämföra kreditfakturan med "
        "faktura {invoice} i förhandsvisningen. Minst {limit} poster hänvisar till denna faktura."
    ),
    "message.credit_missing_invoice": (
        "Det gick inte att jämföra kreditfakturan i förhandsvisningen. Det saknas uppgift om vilken faktura "
        "som ska krediteras."
    ),
    "message.credit_nothing": "Books skapade ingen kreditfaktura.",
    "message.credit_price": (
        "Priset för artikel {item} på kreditfakturan är {price}. Det är högre än {highest}, det högsta "
        "priset för artikeln på faktura {invoice}."
    ),
    "message.credit_quantity": (
        "Antalet för artikel {item} på kreditfakturan är {quantity}. På faktura {invoice} återstår bara "
        "{remaining} att kreditera."
    ),
    "message.credit_total": (
        "Kreditfakturans totalsumma före moms och rabatter är {total}. Den överstiger det utestående "
        "beloppet på {open} på faktura {invoice}."
    ),
    "message.credit_unavailable": (
        "Det gick inte att jämföra kreditfakturan med faktura {invoice} i förhandsvisningen."
    ),
    "message.document_approval": (
        "Du godkänner dokumentet (OK). Det får samma effekt som att godkänna det i Excellent Books. En "
        "faktura bokförs i huvudboken, en utleverans minskar lagersaldot och en order ändrar hur många "
        "enheter som är beställda totalt. Du kan inte ångra detta via anslutningen. Bara en person i "
        "Excellent Books kan rätta det."
    ),
    "message.expense_account_missing": (
        "Rad {line} saknar kostnadskonto. Ange ett kostnadskonto på raden. Annars kan Excellent Books vägra "
        "att spara den."
    ),
    "message.expense_approval": (
        "Du godkänner utläggsrapporten (OK). Excellent Books bokför den i huvudboken. Kostnaderna bokförs på "
        "respektive kostnadskonto och beloppet bokförs som en skuld till den anställde. Du kan inte ångra "
        "detta via anslutningen. Bara en person i Excellent Books kan rätta det."
    ),
    "message.expense_vat_missing": (
        "Rad {line} saknar momskod. Excellent Books väljer själv en kod som kan ge en annan momssats än den "
        "på kvittot. Använd momskoden från kvittot."
    ),
    "message.hosted_apply_note": "Inget har sparats ännu.",
    "message.hosted_items_note": (
        "Inget har sparats ännu. Artikelgruppen avgör vilket kostnadskonto som används."
    ),
    "message.invoice_approval": (
        "Du godkänner fakturan (OK). Excellent Books bokför den i huvudboken. Du kan inte ångra detta via "
        "anslutningen. En godkänd faktura återförs med en kreditfaktura som du kan förbereda här."
    ),
    "message.invoice_missing_price": (
        "Excellent Books fastställer pris, moms och totalsumma när fakturan sparas. De visas inte här. Om du "
        "vill se dem först skapar du fakturan utan att godkänna den."
    ),
    "message.item_control": (
        "Följande fält innehåller tecken som inte stöds: {fields}. Skriv värdet på en rad med vanliga "
        "mellanslag."
    ),
    "message.item_duplicate_code": (
        "En annan artikel har redan samma värde i fältet ”{field}”. En rad med detta värde på en inleverans "
        "skulle matcha båda artiklarna och avvisas."
    ),
    "message.item_exists": "Det finns redan en artikel med den här koden.",
    "message.item_missing": "En artikel måste ha både kod och namn.",
    "message.item_repeated": "Koden finns flera gånger i listan. Den tas bara med en gång.",
    "message.item_too_long": "{fields}. Artikeln skapas inte.",
    "message.items_note": "Inget har sparats ännu. Artikelgruppen avgör vilket kostnadskonto som används.",
    "message.journal_saved": "Ett verifikat bokförs i huvudboken så snart det sparas.",
    "message.own_register": (
        "{register} är företagets eget register. Det måste ha ett inmatningsfönster i Excellent Books. Utan "
        "det fönstret startar Excellent Books om för alla användare när du sparar."
    ),
    "message.payment_already_paid": (
        "Det finns inget kvar att betala på faktura {invoice} i Excellent Books. Fakturan är redan betald "
        "eller inte godkänd. Books godtar ändå inbetalningen på en betald faktura. Då får kunden {excess} "
        "till godo. Kontrollera att inbetalningen inte har registrerats två gånger."
    ),
    "message.payment_approval": (
        "Du godkänner en inbetalning. Det utestående beloppet på kundfakturan minskar direkt med det "
        "inbetalda beloppet. Vid förskottsbetalning får kunden beloppet till godo. Du kan inte ångra detta "
        "via anslutningen. Bara en person i Excellent Books kan rätta det."
    ),
    "message.payment_draft": (
        "Utbetalningen sparas som utkast. Inget skickas till banken. Markera den som ”Beställd” i "
        "Excellent Books."
    ),
    "message.payment_end": (
        "Du kan inte ångra detta via anslutningen. Bara en person i Excellent Books kan rätta det."
    ),
    "message.payment_overpaid": (
        "På faktura {invoice} återstår {open} att betala. Inbetalningen är på {payment}, alltså {excess} "
        "mer. Books godtar inbetalningen och kunden får {excess} till godo."
    ),
    "message.price_list_edit": (
        "Det här är artikelns pris i prislista {list}. En kund med ett eget pris på artikeln behåller det "
        "priset."
    ),
    "message.price_list_mismatch": (
        "Kund {customer} använder prislista {own_list}, inte prislista {proposed_list}. Excellent Books "
        "använder kundens eget pris bara i kundens egen prislista. Priset används därför först när kund "
        "{customer} flyttas till prislista {proposed_list}."
    ),
    "message.price_list_missing": (
        "Kund {customer} använder ingen prislista, inte heller prislista {proposed_list}. Excellent Books "
        "använder kundens eget pris bara i kundens egen prislista. Priset används därför först när kund "
        "{customer} flyttas till prislista {proposed_list}."
    ),
    "message.quotation_date_blank": "Lämnas tomt",
    "message.quotation_date_no_retry": (
        "{date}. Om Books avvisar datumet sparas offerten utan det datumet. När datumet anges via "
        "anslutningen sparar Books det som text i formatet 2027-01-31. Därefter avvisar Books alla ändringar "
        "av offerten via anslutningen. Gör ändringarna i Excellent Books."
    ),
    "message.quotation_date_omitted": (
        "Fältet lämnas tomt. Ange datumet i Excellent Books. Om du anger det via anslutningen kan du inte "
        "ändra offerten här senare."
    ),
    "message.quotation_date_retry": (
        "{date}. Om Books avvisar datumet försöker anslutningen en gång till med ett annat datumformat. Om "
        "även det misslyckas sparas offerten utan det datumet. När datumet anges via anslutningen sparar "
        "Books det som text i formatet 2027-01-31. Därefter avvisar Books alla ändringar av offerten via "
        "anslutningen. Gör ändringarna i Excellent Books."
    ),
    "message.receipt_closed": (
        "Stängda i Books: {codes}. Dessa artiklar är markerade som ”Stängd” på artikelkortet. Inleveransen "
        "kommer ändå att öka lagersaldot för dem. Kontrollera att det är avsikten innan du godkänner."
    ),
    "message.receipt_confirm": (
        "Inget har sparats ännu. Inleveransen skapas som godkänd, så lagersaldot ökar direkt."
    ),
    "message.receipt_lookup_failed": (
        "Anslutningen kunde inte kontrollera om det redan finns en inleverans från den här leverantören med "
        "fakturanummer {invoice} i Excellent Books. Kontrollera i Books att leveransen inte redan har tagits "
        "emot."
    ),
    "message.receipt_seen": (
        "Excellent Books har redan registrerat en inleverans från den här leverantören med fakturanummer "
        "{invoice}: {receipts}. Kontrollera att det inte är samma leverans innan du godkänner. När du "
        "godkänner läggs varorna in i lagret en gång till."
    ),
    "message.row_without_price": (
        "En rad saknar pris. När du sparar hämtar Excellent Books priset från prislistan eller artikeln."
    ),
    "message.unknown_item_code": (
        "Excellent Books har ingen artikel med koden {code}. Kontrollera koden innan du godkänner."
    ),
    "message.unknown_item_codes": (
        "Excellent Books har inga artiklar med koderna {codes}. Kontrollera koderna innan du godkänner."
    ),
    "note.balances": "Saldon per {date} i basvaluta. Endast godkända verifikat ingår.",
    "note.base": "Alla belopp är i basvaluta.",
    "note.confirmed": "Endast godkända poster har räknats med.",
    "note.confirmed_invoices": "I totalsummorna ingår godkända fakturor, kontantfakturor och kreditfakturor.",
    "note.credit": "Kreditfakturorna har dragits av.",
    "note.currency.many": "{noun}: {other} av {total} är i en annan valuta. Totalsummorna är i basvaluta.",
    "note.currency.one": "{noun}: {other} av {total} är i en annan valuta. Totalsummorna är i basvaluta.",
    "note.defaults": "Standardfilter som inte tillämpades",
    "note.details": "Antal detaljrader om kontakter och aktiviteter som utelämnats ur filen: {details}.",
    "note.invalidated.many": "{n} makulerade poster har utelämnats.",
    "note.invalidated.one": "{n} makulerad post har utelämnats.",
    "note.invoices": "I totalsummorna ingår fakturor, kontantfakturor och kreditfakturor.",
    "note.join": (
        "Urvalet är begränsat till poster i {register} där {field} = {value} (antal poster: {count}). {kept} "
        "av {total} rader matchade."
    ),
    "note.join_limit": (
        " Sökningen nådde gränsen på {limit} poster. Filtret kan därför vara ofullständigt. Begränsa "
        "sökningen innan du litar på totalsumman."
    ),
    "note.language": "Om språket inte är installerat på Books-servern kan rubrikerna vara på engelska.",
    "note.language_unavailable": (
        "Det valda språket användes inte. Det kräver Books 8.5.56.1381 eller senare."
    ),
    "note.ledger": (
        "Betalningar och kreditfakturor har egna rader. När betalningar visas under en faktura är saldot "
        "löpande. Summera inte saldona i den sista beloppskolumnen."
    ),
    "note.log": (
        "Loggen omfattar hela Books-servern och alla företag på den. Den visar andra användares "
        "inloggningar, IP-adresser och viss användningsstatistik. Books låter alla som får köra rapporten "
        "läsa loggen."
    ),
    "note.none": "Räkneregeln uteslöt inga poster.",
    "note.of another kind.many": "{n} poster av en annan typ har utelämnats.",
    "note.of another kind.one": "{n} post av en annan typ har utelämnats.",
    "note.payments": "Endast godkända utbetalningar har räknats med.",
    "note.subtotal_warning": (
        "Rapporten skriver ut egna rader med delsummor. De ingår i summan här. Läs totalraden i rapporten "
        "eller filtrera så att bara rader med kontonummer visas."
    ),
    "note.subtotals": "Delsummorna och totalsumman gäller hela den utskrivna rapporten.",
    "note.title_only": (
        "Det här ser ut att vara rapportens rubrikfält och inte rapportdata. En tom rapport ger ett smalt "
        "resultat med mycket få rader."
    ),
    "note.unconfirmed.many": "{n} poster som inte är godkända har utelämnats.",
    "note.unconfirmed.one": "{n} post som inte är godkänd har utelämnats.",
    "note.unknown": "Saldo saknades för {names}. Dessa konton ingår inte i totalsumman.",
    "outcome.access": (
        "Excellent Books avvisade ändringen eftersom ditt användarkonto saknar behörighet. Normalt sparar "
        "Books ingenting i sådana fall, men anslutningen kunde inte bekräfta det. Kontrollera i Excellent "
        "Books innan du försöker igen."
    ),
    "outcome.changed": (
        "Books eller en annan användare ändrade följande fält efter att ändringen sparades: {fields}. "
        "Kontrollera dem i Books."
    ),
    "outcome.quotation": (
        "Excellent Books avvisade ändringen med fel 1142 för det datum som redan står i "
        "ValidUntilDate i QTVc. Books läser datumet i ett format som varierar från dag till dag. "
        "Normalt sparar Books ingenting i sådana fall, men anslutningen kunde inte bekräfta det. "
        "Kontrollera i Excellent Books innan du försöker igen. Gör ändringen direkt i Excellent "
        "Books."
    ),
    "page.ack": "Jag förstår vad godkännandet innebär och att det inte kan ångras här",
    "page.ack_payment": "Jag förstår att detta ändrar en betalning och att jag inte kan ångra ändringen här",
    "page.ack_required": "Bekräfta att du förstår varningen innan du godkänner.",
    "page.ack_required_payment": "Bekräfta att du förstår varningen om betalningen innan du godkänner.",
    "page.already_used": "Den här förhandsvisningen har redan godkänts. Följ förloppet i chatten.",
    "page.approval_unavailable": (
        "Länken för godkännande har redan använts eller gått ut. Gå tillbaka till chatten. Om du redan har "
        "klickat på ”Godkänn” ska du kontrollera i Excellent Books innan du ber om en ny förhandsvisning."
    ),
    "page.approve": "Godkänn",
    "page.approved": "Godkänt. Sparar ändringen …",
    "page.attachments_busy": "Excellent Books är upptaget. Försök igen senare.",
    "page.attachments_duplicate": "Två filer har samma namn och storlek i kilobyte. Byt namn på en av dem.",
    "page.attachments_ended": "Din session i Excellent Books har avslutats. Anslut igen.",
    "page.attachments_limit": (
        "Du kan bifoga upp till 10 filer per ändring. Den totala storleken får inte överstiga 50 MB."
    ),
    "page.attachments_missing": "Välj en fil för varje bilaga på godkännandesidan.",
    "page.books_user": "Books-användare",
    "page.chat_code": "Godkännandekod",
    "page.chat_new_record": "ny post",
    "page.chat_record": "Post",
    "page.chat_warning": "Du kan inte ångra godkännandet här.",
    "page.chat_warning_payment": "Godkännandet ändrar betalningen och kan inte ångras här.",
    "page.col_after": "Efter",
    "page.col_before": "Före",
    "page.col_field": "Fält",
    "page.col_value": "Värde",
    "page.company": "Företag",
    "page.connection_changed": (
        "Förhandsvisningen hör till en annan Books-anslutning än den som är sparad nu. Inget sparades. Be "
        "AI-tjänsten skapa förhandsvisningen igen."
    ),
    "page.connection_changed_result": (
        "Ändringen hör till en annan Books-anslutning än den som är sparad nu. Se resultatet i chatten."
    ),
    "page.consent_needed": (
        "Samtycke till att dela dessa uppgifter är avstängt för den här Books-anslutningen. Därför visas "
        "inga detaljer. Aktivera samtycket i anslutningsinställningarna och läs sedan in sidan igen."
    ),
    "page.decline": "Avvisa",
    "page.decline_all": "Avvisa alla",
    "page.declined": "Avvisat. Ändringen i förhandsvisningen genomförs inte.",
    "page.details": "Övriga uppgifter",
    "page.document_now": "Dokumentet som det ser ut nu (öppna för att se alla fält och rader)",
    "page.done": "Klart. Du ser resultatet nedan.",
    "page.error": "Förfrågan kunde inte godtas.",
    "page.executing": "Ändringen i förhandsvisningen sparas nu. Se resultatet i chatten.",
    "page.expired": "Förhandsvisningen har gått ut. Skapa en ny förhandsvisning innan du godkänner.",
    "page.fields": "Fält och förhandsvisning av dokumentet",
    "page.ledger": "Bekräfta att du förstår vad godkännandet innebär",
    "page.ledger_payment": "Bekräfta att du förstår vad som händer med betalningen",
    "page.line": "Rad",
    "page.line_now": "Hela raden som den ser ut nu",
    "page.lines": "Rader",
    "page.new_line": "ny rad",
    "page.note": "Anmärkning",
    "page.operation": "Åtgärd",
    "page.other_browser": (
        "Sidan kan bara öppnas i den webbläsare där den först öppnades. Använd den webbläsaren eller be "
        "AI-tjänsten i chatten att förbereda ändringen igen."
    ),
    "page.queued": "Förhandsvisningar i kö",
    "page.race_gap": (
        "Det går inte att förhindra att någon ändrar samma dokument i Books precis när det sparas. Du får i "
        "så fall besked efter att dokumentet har sparats."
    ),
    "page.record_type": "Posttyp",
    "page.result": "Resultat",
    "page.server": "Server",
    "page.settings_unreadable": (
        "Det gick inte att läsa anslutningsinställningarna just nu. Därför visas inga detaljer och inget "
        "nytt startas. Läs in sidan igen om en stund."
    ),
    "page.signin_address": "Serveradress för Excellent Books",
    "page.signin_address_hint": (
        "Till exempel https://dittforetag.excellent.ee:1234 — fråga din Books-administratör om du är "
        "osäker."
    ),
    "page.signin_address_refused": (
        "Serveradressen finns inte i listan över Excellent Books-servrar. Kontrollera adressen och porten "
        "eller fråga din konsult på Excellent."
    ),
    "page.signin_busy": "Inloggningstjänsten är upptagen. Försök igen senare.",
    "page.signin_chat_help": (
        "Om du aktiverar godkännande i chatten sparas ändringen när du svarar ja i chatten. Om "
        "ändringen bokförs i huvudboken, ändrar lagersaldot eller ändrar en betalning får du veta det "
        "innan du svarar. AI-tjänsten vidarebefordrar svaret och anslutningen kan inte kontrollera "
        "att det var du som svarade ja."
    ),
    "page.signin_chat_tick": "Tillåt godkännande av ändringar i chatten",
    "page.signin_client": "Begäran om inloggning kom från {client}.",
    "page.signin_client_unnamed": "en AI-app",
    "page.signin_company_add": "+ Lägg till företag",
    "page.signin_company_from_address": (
        "Adressen du klistrade in anger ett annat företag än det som stod i formuläret. Företagskoden nedan "
        "är nu hämtad från adressen. Kontrollera koden och logga in igen."
    ),
    "page.signin_company_hint": (
        "Ange koden från kolumnen ”Kod” i företagslistan i Books, till exempel 1 eller MED. Samma "
        "MyStandard-inloggning används för alla företag."
    ),
    "page.signin_company_invalid": (
        "Ange varje företagskod en gång utan mellanslag, till exempel 1 eller MED."
    ),
    "page.signin_company_named": (
        "Det gick inte att öppna företaget {company} med den här inloggningen. Ta bort företaget från listan "
        "eller be din Books-administratör om åtkomst."
    ),
    "page.signin_company_remove": "Ta bort företag",
    "page.signin_done_back": "Du skickas tillbaka till din AI-tjänst.",
    "page.signin_done_companies": "Anslutna företag: {companies}.",
    "page.signin_done_continue": "Fortsätt",
    "page.signin_done_title": "Du är inloggad",
    "page.signin_gdpr_required": "Markera rutan för personuppgifter.",
    "page.signin_gdpr_scroll": "Rulla i rutan för att läsa hela texten.",
    "page.signin_gdpr_tick": "Jag samtycker till att dela personuppgifter med min AI-tjänst",
    "page.signin_in_progress": "Inloggning pågår redan.",
    "page.signin_intro": (
        "Anslut din AI-tjänst till Excellent Books. Du loggar in med MyStandard. Den här sidan ber aldrig om "
        "ditt lösenord till Books."
    ),
    "page.signin_invalid": "Starta om inloggningen från din AI-tjänst.",
    "page.signin_limited": "För många inloggningsförsök har gjorts. Försök igen senare.",
    "page.signin_link_expired": (
        "Inloggningslänken har redan använts eller gått ut. Gå tillbaka till AI-appen och anslut till "
        "Excellent Books igen."
    ),
    "page.signin_mystandard_cancelled": "Inloggningen med MyStandard slutfördes inte. Försök igen.",
    "page.signin_mystandard_refused": (
        "Excellent Books godtog inte den här inloggningen med MyStandard. Din Books-användare måste ha samma "
        "e-postadress för inloggning som du använder i MyStandard. Kontakta din Books-administratör."
    ),
    "page.signin_mystandard_unavailable": "MyStandard svarade inte. Försök igen om en minut.",
    "page.signin_rest_api_refused": (
        "Din Books-användare har inte behörighet att använda REST API. Be din Books-administratör tillåta "
        "åtgärden ”Rest API” för din användare. Logga sedan in igen."
    ),
    "page.signin_stay": (
        "Du förblir inloggad tills du loggar ut. För att logga ut skriver du till AI-tjänsten: ”Logga ut mig "
        "från Excellent Books.”"
    ),
    "page.signin_submit": "Logga in med MyStandard",
    "page.signin_title": "Logga in i Excellent Books",
    "page.signin_unavailable": "Inloggning är inte tillgänglig just nu. Försök igen senare.",
    "page.signin_unreachable": "Vi kan inte nå Excellent Books-servern.",
    "page.signin_writes_tick": (
        "AI-tjänsten får förbereda ändringar. Varje ändring väntar på mitt godkännande"
    ),
    "page.target": "Gäller",
    "page.title": "Granska ändringen innan du sparar",
    "page.unfinished_checked": "Jag har kontrollerat i Excellent Books",
    "page.unfinished_description_contacts_many": "en grupp kontakter, {count} sparningar",
    "page.unfinished_description_contacts_one": "en grupp kontakter, {count} sparning",
    "page.unfinished_description_goods_receipt_many": "en inleverans, {count} rader",
    "page.unfinished_description_goods_receipt_one": "en inleverans, {count} rad",
    "page.unfinished_description_items_many": "en grupp artiklar, {count} sparningar",
    "page.unfinished_description_items_one": "en grupp artiklar, {count} sparning",
    "page.unfinished_description_record_change_many": "en ändring i en post, {count} sparningar",
    "page.unfinished_description_record_change_one": "en ändring i en post, {count} sparning",
    "page.unfinished_description_unknown": "en okänd ändring",
    "page.unfinished_register_unknown": "okänt",
    "page.unfinished_required": "Kontrollera i Excellent Books och markera rutan innan du godkänner.",
    "page.unfinished_time_unknown": "okänd",
    "page.unfinished_unavailable": (
        "Det gick inte att ta bort varningen. Om den tidigare ändringen fortfarande sparas måste du vänta "
        "tills den har sparats klart."
    ),
    "page.unfinished_write": (
        "En tidigare sparning kanske inte slutfördes ({description}, register: {register}, tidpunkt: "
        "{time}). Kontrollera i Excellent Books innan du godkänner."
    ),
    "page.warning": "Varning",
    "preview.already_attached": "Finns redan",
    "preview.approved": "godkänd",
    "preview.attachments": "Bilagor",
    "preview.blank": "(tomt)",
    "preview.choose": "Välj filen på godkännandesidan",
    "preview.draft": "utkast",
    "preview.item_length": (
        "{key} ({field}) har {length} tecken. I Excellent Books rymmer fältet {field} på en artikel högst "
        "{limit} tecken"
    ),
    "preview.line": "Rad ",
    "preview.more": " och ytterligare {more}",
    "preview.no": "Nej",
    "preview.not_attempted": "Inte skickat",
    "preview.registration": "registreringsnummer",
    "preview.saved": "Sparat",
    "preview.total": "totalt",
    "preview.unverified": "Inte bekräftat",
    "preview.vat": "momsregistreringsnummer",
    "preview.yes": "Ja",
    "reason.field.1007.AccNumber": "Books känner inte igen kontot på den här raden.",
    "reason.field.1010.AccNumber": "En rad saknar konto.",
    "reason.field.1028.MainPersons": "Books känner inte igen den här personkoden.",
    "reason.field.1028.Person": (
        "Books känner inte igen den här personkoden. Ange personkoden som den står i Books, till exempel på "
        "en tidigare utläggsrapport."
    ),
    "reason.field.1043.Objects": "Books känner inte igen det här objektet på raden.",
    "reason.field.1053.PayDate": "Books kräver ett betalningsdatum. Ange datumet för betalningen.",
    "reason.field.1058.EndDate": (
        "Books kräver att slutdatumet (EndDate) är samma som eller senare än startdatumet (TransDate). Du "
        "får det här meddelandet när slutdatumet ligger före startdatumet."
    ),
    "reason.field.1058.PLReplCode": (
        "En prislista med angivna datum ersätter en annan prislista under den perioden. Ange koden för den "
        "prislista som ersätts i PLReplCode."
    ),
    "reason.field.1058.VATCode": (
        "Books kräver en momskod (VATCode) på den här raden. Vid förskottsbetalning använder du momskoden "
        "för den försäljning som förskottsbetalningen gäller."
    ),
    "reason.field.1075.Number": (
        "Books bokför inte verifikat utanför räkenskapsåren. Datumet ligger utanför företagets samtliga "
        "räkenskapsår (Redovisning, Räkenskapsår). Använd ett datum inom något av dem eller lägg först till "
        "året i Excellent Books."
    ),
    "reason.field.1075.SerNr": (
        "Books bokför inte verifikat utanför räkenskapsåren. Datumet ligger utanför företagets samtliga "
        "räkenskapsår (Redovisning, Räkenskapsår). Använd ett datum inom något av dem eller lägg först till "
        "året i Excellent Books."
    ),
    "reason.field.1102.OKFlag": (
        "Books avvisade försöket att upphäva godkännandet. Kontrollera i Books hur du kan rätta posten."
    ),
    "reason.field.1119.CredInv": (
        "Books hittade inte fakturan som ska krediteras. Ange fakturanumret i CredInv."
    ),
    "reason.field.1119.OrdRow": (
        "Books hittade inte fakturan som ska krediteras. Ange fakturanumret i CredInv."
    ),
    "reason.field.1120.ArtCode": "Books känner inte igen artikelkoden på den här raden.",
    "reason.field.1120.CountryCode": (
        "Books känner inte igen den här landskoden. Använd en kod från landslistan i Books, till exempel EE, "
        "LV eller FI."
    ),
    "reason.field.1120.CustCode": (
        "Books hittade inte kunden på den här betalningsraden. Om det gäller en förskottsbetalning ska du "
        "kontrollera kundkoden."
    ),
    "reason.field.1120.Group": "Books känner inte igen den här gruppkoden.",
    "reason.field.1120.PLCode": "Books känner inte igen den här koden för prislistan.",
    "reason.field.1120.VATCode": (
        "Books känner inte igen momskoden på den här raden. Använd en momskod som finns i företaget, till "
        "exempel på tidigare dokument. Utelämna VATCode på en artikelrad. Då använder Books artikelns egen "
        "kod."
    ),
    "reason.field.1120.VECode": "Books känner inte igen den här leverantörskoden.",
    "reason.field.1142.ValidUntilDate": (
        "Books godtog inte offertens sista giltighetsdag. Om datumet angavs via API:et (visas som "
        "2027-01-31) kan offerten inte ändras via API:et. Gör ändringen eller ange datumet direkt i "
        "Excellent Books."
    ),
    "reason.field.1218.CredInv": (
        "Fakturan i CredInv tillhör en annan kund. Använd samma CustCode som på fakturan."
    ),
    "reason.field.1218.OrdRow": (
        "Fakturan i CredInv tillhör en annan kund. Använd samma CustCode som på fakturan."
    ),
    "reason.field.1252.CUPNr": (
        "Det här företaget använder kundordernummer som nummer på förskottsbetalningar. Ange i stället "
        "numret på en befintlig kundorder i OrderNr."
    ),
    "reason.field.1256.PayDeal": "Använd ett betalningsvillkor som är registrerat i Books.",
    "reason.field.1290.PLReplCode": "Books känner inte igen prislistan som anges i PLReplCode.",
    "reason.field.1501432.RegNr1": (
        "Det här företaget kräver registreringsnummer (RegNr1) för kontakter som är företag. Ange företagets "
        "registreringsnummer. Privatpersoner behöver inget registreringsnummer."
    ),
    "reason.field.1545.Code": (
        "Enligt Books används koden redan. En kod kan bara gälla en prislista, oavsett datum. Använd en "
        "annan kod eller ändra den befintliga."
    ),
    "reason.field.1574.Quant": (
        "Books godtar inte ett negativt antal på den här raden. På en kreditfaktura ska antalet vara "
        "positivt. Förbered kreditfakturan i IVVc med InvType 3 och fakturanumret i CredInv eller välj "
        "”Skapa kreditfaktura” från ursprungsfakturan."
    ),
    "reason.field.1582.CurncyCode": (
        "Books känner inte igen den här valutakoden. Använd en valuta som finns i företaget, som på tidigare "
        "dokument (till exempel EUR eller USD)."
    ),
    "reason.field.1931.SalesAcc": "Books känner inte igen det här försäljningskontot.",
    "reason.field.1951.VATCode": (
        "Enligt Books saknas momskoden eller så är den okänd. Använd en momskod som finns i företaget, till "
        "exempel på tidigare dokument eller artiklar."
    ),
    "reason.field.1969.ActType": "Books känner inte igen den här aktivitetstypen.",
    "reason.field.2072.CredInv": (
        "Fakturan i CredInv måste godkännas i Excellent Books innan den kan krediteras."
    ),
    "reason.field.2072.OrdRow": (
        "Fakturan i CredInv måste godkännas i Excellent Books innan den kan krediteras."
    ),
    "reason.field.20852.InvoiceNr": (
        "Inbetalningsdatumet ligger före fakturadatumet. Använd den dag då pengarna kom in (TransDate). Den "
        "kan inte ligga före fakturadatumet."
    ),
    "reason.field.2130.SerNr": (
        "Books kan inte godkänna detta eftersom ett obligatoriskt konto saknas på personkortet. För en "
        "utläggsrapport gäller det kontot för den anställdes ersättningsanspråk. Ange kontot på personkortet "
        "i Excellent Books och försök godkänna igen."
    ),
    "reason.field.2210.ArtCode": (
        "Det här företaget kräver artikelkod på alla rader med antal eller pris. En rad med enbart text "
        "(Spec) behöver ingen artikel."
    ),
    "reason.field.2242.EndTime": (
        "Sluttiden ligger före starttiden. Ange en sluttid efter StartTime eller utelämna sluttiden."
    ),
    "reason.field.25601.CustCode": "Books känner inte igen den här kundkoden.",
    "reason.field.30229.eMail": (
        "Books godtog inte e-postadressen. Ange en adress, till exempel name@example.com."
    ),
    "reason.field.43020.StartDate": "Startdatumet ligger efter slutdatumet. Ange datumen i rätt ordning.",
    "reason.general.1010": "Enligt Books saknas ett konto.",
    "reason.general.1011": "Books avvisade verifikatet eftersom debet och kredit inte balanserar.",
    "reason.general.1053": "Ett datum som Books kräver saknas. Ange det datum som Books frågar efter.",
    "reason.general.1102": (
        "Books avvisade ändringen av en godkänd post. Kontrollera i Books hur du kan rätta den."
    ),
    "reason.general.1125": "Books kräver en kundkod.",
    "reason.general.1142": "Books godtog inte ett datum. Kontrollera datumen på dokumentet.",
    "reason.general.1202": (
        "Books kräver att utbetalningen är markerad som ”Beställd” innan den kan stämmas av. Markera "
        "den först i Excellent Books."
    ),
    "reason.general.1252": "Books hittade inte ordern som avses. Kontrollera ordernumret.",
    "reason.general.1256": "Books kräver ett betalningsvillkor.",
    "reason.general.1289": (
        "En betalningsrad utan faktura är en förskottsbetalning. Ange vilken kundorder den gäller (OrderNr) "
        "eller förskottsbetalningens nummer (CUPNr) med tillhörande momskod (VATCode)."
    ),
    "reason.general.1547": (
        "Enligt Books är detta en dubblett. Det kan till exempel vara en leverantörs fakturanummer som har "
        "registrerats tidigare. Kontrollera om uppgifterna redan är registrerade."
    ),
    "reason.general.1557": (
        "Books kräver ett dokumentnummer från en nummerserie som omfattar det här datumet. Kontrollera "
        "nummerserien i Books och välj ett nummer ur den."
    ),
    "reason.general.1985": (
        "Books uppdaterar lagersaldot i datumordning. Tidigare inleveranser väntar på godkännande (OK). "
        "Kontrollera och godkänn dem i Excellent Books. De kan vänta på priser eller en faktura, och du kan "
        "inte ångra ett godkännande (OK) via den här anslutningen."
    ),
    "reason.general.20852": (
        "Books godtog inte datumet eftersom det ligger före datumet på det dokument som det hänvisar till."
    ),
    "reason.header.1120.ArtCode": "Books känner inte igen den här artikelkoden.",
    "reason.header.1120.CustCode": "Books känner inte igen den här kundkoden.",
    "reason.named.1010": "Books kräver ett konto i {field}.",
    "reason.named.1053": "Books kräver ett datum i {field}. Ange datumet.",
    "reason.named.1142": "Books godtog inte datumet i {field}. Kontrollera datumet.",
    "record.actvc": "Aktivitet",
    "record.cuvc": "Kontakt",
    "record.expvc": "Utläggsrapport",
    "record.invc": "Artikel",
    "record.ipvc": "Inbetalning",
    "record.ivvc": "Kundfaktura",
    "record.opvc": "Utbetalning",
    "record.orvc": "Kundorder",
    "record.pldefvc": "Prislista",
    "record.plvc": "Pris",
    "record.povc": "Inköpsorder",
    "record.puvc": "Inleverans",
    "record.qtvc": "Offert",
    "record.shvc": "Utleverans",
    "record.trvc": "Verifikat",
    "record.vivc": "Leverantörsfaktura",
    "signin.company": "Företag i Books",
    "signin.company_invalid": (
        "Ange varje företagskod en gång utan mellanslag, till exempel 1 eller MED. Företagsnamn får inte "
        "innehålla kommatecken eller semikolon."
    ),
    "signin.company_name": "Företagsnamn (valfritt)",
    "signin.company_name_heading": "Namn (valfritt)",
    "signin.company_number": "Företagskod",
    "signin.company_number_heading": "Kod",
    "signin.writes_help": (
        "En inställning gäller för alla typer av ändringar. En utbetalning till en leverantör sparas "
        "bara som utkast. AI-tjänsten kan varken markera utbetalningen som ”Beställd” eller skicka "
        "den till banken."
    ),
    "summary.already": "Redan uppdaterat.",
    "summary.approved": "Godkänt. Väntar på att sparas.",
    "summary.awaiting_approval": "Väntar på godkännande.",
    "summary.check": "Kontrollera i Excellent Books.",
    "summary.confirmed": "Godkänt.",
    "summary.executing": "Sparar ändringen.",
    "summary.partial": "Vissa ändringar sparades inte.",
    "summary.receipt_unapproved": "Sparat. Godkänn inleveransen i Excellent Books.",
    "summary.saved": "Sparat.",
    "summary.uncertain": (
        "Anslutningen kunde inte bekräfta att ändringen sparades. Kontrollera i Excellent Books innan du "
        "försöker igen."
    ),
    "summary.unconfirmed": "Sparat men inte godkänt.",
    "summary.unsaved": "Inte sparat.",
    "value.*.action.approve": "godkännande",
    "value.*.action.batch": "flera poster",
    "value.*.action.create": "ny post",
    "value.*.action.update": "ändring",
    "value.cuvc.role.customer": "kund",
    "value.cuvc.role.supplier": "leverantör",
    "value.cuvc.type.company": "företag",
    "value.cuvc.type.person": "privatperson",
    "value.invc.group.set by Excellent Books": "fastställs av Excellent Books",
    "value.invc.item_type.stocked": "lagerförd artikel",
    "value.invc.unit.set by Excellent Books": "fastställs av Excellent Books",
}
