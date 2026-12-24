"""Person-facing text (sv). Run py -m tools.language_catalogue for the source pairs.

Fill TEXTS with "catalogue.key": "translated text" entries. Keep the English placeholders,
HTML tags and links. Preserve significant spaces, line breaks and GDPR list structure.
"""

TEXTS: dict[str, str] = {
    "balance.account": "Konto",
    "balance.balance": "Saldo",
    "balance.names": "Namn",
    "balance.payment_modes": "Betalningssätt",
    "books.ivvc.invtype.3": "Kreditfaktura",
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
