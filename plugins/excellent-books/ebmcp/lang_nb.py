"""Person-facing text (nb). Run py -m tools.language_catalogue for the source pairs.

Fill TEXTS with "catalogue.key": "translated text" entries. Keep the English placeholders,
HTML tags and links. Preserve significant spaces, line breaks and GDPR list structure.
"""

TEXTS: dict[str, str] = {
    "balance.account": "Konto",
    "balance.balance": "Saldo",
    "balance.names": "Navn",
    "balance.payment_modes": "Betalingsmåter",
    "books.ivvc.invtype.3": "Kreditnota",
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
