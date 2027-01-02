# Excellent Books MCP: kasutusjuhend

Küsige oma Excellent Booksi andmete kohta tavaliste sõnadega. Ühendada saab nelja viisil, kõik algavad lehelt https://booksmcp.excellent.ee/start:

- **Claude veebis ja telefonis**: midagi ei paigaldata. Logite sisse MyStandardiga. See on lihtsaim viis.
- **ChatGPT veebis, arvutis ja telefonis**: midagi ei paigaldata. Avage Excellent Books ChatGPT kataloogis, vajutage **Connect** ja logige sisse MyStandardiga.
- **Microsoft Copilot (Copilot Studio)**: midagi ei paigaldata. Keegi Teie ettevõttest lisab Excellent Booksi Copilot Studio agendile ühe korra ja iga kolleeg logib sisse MyStandardiga.
- **Claude Desktop** (Windows, macOS): laiendus, mille paigaldate Claude Desktopis.

Ükskõik millisel viisil ühendate, ühendus logib Excellent Booksi sisse Teie enda Excellent Booksi kasutajana ja annab vastused edasi Teie tehisintellektile.

## claude.ai ja Teie telefon: midagi ei paigaldata

### Enne sisselogimist: milline brauser

Kinnitusleht töötab selles brauseris, kus Te ühenduse lõite, kuni teenus taaskäivitub. Pärast taaskäivitust, näiteks uuenduse tõttu, looge ühendus uuesti, et kinnituslehte jälle kasutada. Kui lülitasite vestluses kinnitamise sisse, töötab see ka pärast taaskäivitust.

Enne sisselogimist:

- Kasutage oma brauseriprofiili või privaatset akent, mille sulgete, kui lahkute.
- Jagatud arvutis kasutage ainult privaatset akent. Kinnitusligipääsu lõpetamiseks kohe sulgege selle seansi kõik privaatsed aknad (need jagavad küpsiseid, seega üks lahtiseks jäänud aken hoiab ligipääsu alles) või kustutage selle brauseri küpsised aadressi booksmcp.excellent.ee jaoks.
- Igaüks, kes kasutab sama brauseriprofiili, kuni ligipääs kestab, saab Teie muudatusi kinnitada.

### Sisselogimine

1. Avage [Excellent Books Claude'i kataloogis](https://claude.ai/plugins/id/plugin_01UMBMszCMV1WeBRVoaWiHXV) ja lisage see. Seda tuleb teha üks kord. Seejärel töötab see kõikjal, kus kasutate sama kontoga Claude'i: claude.ai, Claude Desktopi rakendus, Claude'i telefonirakendused ja Claude Code. Kui kasutate Claude'i Team- või Enterprise-paketti, lisab Excellent Booksi üks kord organisatsiooni omanik. Seejärel saavad liikmed ühenduse luua. Kui kataloogist lisamine ei õnnestu, lisage `https://booksmcp.excellent.ee/mcp` käsitsi [claude.ai](https://claude.ai) lehel **Plugins → Add → Add custom connector**. Team- või Enterprise-paketis teeb seda omanik menüüs **Organization settings → Connectors → Add connector → Add a custom connector**.
2. Sisestage lehel **Logige Excellent Booksi sisse** Booksi serveri aadress ja nende ettevõtete koodid, mida soovite kasutada. Logige sisse MyStandardiga. Teie Booksi kasutaja sisselogimise e-posti aadress peab olema sama mis MyStandardis. Saate kasutada selle serveri ettevõtteid, millele Teie Booksi kasutajal on ligipääs. Ühendus töötab ainult nende Excellent Booksi serveritega, mille Excellent on selle jaoks lubanud; kui Teie aadress lükatakse tagasi, küsige oma Excellenti konsultandilt. Kui Teie Booksi server lubab REST API päringuid ainult kindlatelt IP-aadressidelt (seadistus „Ligipääs funktsioonidele veebist“, lahter „Lubatud IP-d“), lisage sinna booksmcp.excellent.ee aadress 80.79.120.239.
3. Märkige isikuandmete ruut (kohustuslik). Kui Excellent on lubanud salvestamise veebiühenduse kaudu, näete ka salvestamise ruutu. Märkige see ruut, kui soovite muudatusi salvestada. Üks lüliti hõlmab kõiki muudatusi. Tarnijale tehtav tasumine salvestatakse ainult mustandina: tehisintellekt ei saa märkida ruutu „Tellitud“ ega saata tasumist panka.
4. Isikuandmete teksti uuesti lugemiseks või salvestamise või vestluses kinnitamise valiku muutmiseks kirjutage kõigepealt oma tehisintellektile: „Logi mind Excellent Booksist välja.“ Seejärel eemaldage ühendus oma tehisintellekti rakendusest ja looge see uuesti: sisselogimise leht küsib uuesti. Uus sisselogimine teeb uue ühenduse ning vana hoiab oma valikuid, kuni see välja logitakse. Kui olete ühenduse juba eemaldanud, tühistage ligipääs MyStandardis.

Tehisintellekt näeb 8 tööriista, kui salvestamine veebiühenduse kaudu on välja lülitatud, ja 13, kui see on sisse lülitatud. Kui Te ei märgi salvestamise ruutu, ei saa tehisintellekt salvestamise tööriistu kasutada. Mõned aruanded sellel ühendusel ei tööta, mõnel Booksi versioonil ei tööta ükski: siis ütleb tehisintellekt seda ja võib proovida vastata Teie registrite põhjal.

Kasutage arvutis Claude Desktopi laiendust ja telefonis majutatud ühendust. Kui Claude Desktopis on mõlemad saadaval, lülitage vestluses välja see, mida Te parajasti ei kasuta.

### Mis Teie arvutist välja läheb

#### Sisse- ja väljalogimine

- Te logite sisse MyStandardiga. Excellent ei näe kunagi Teie Booksi parooli.
- Excellent hoiab Teie sisselogimistõendit krüptitult, et Te ei peaks iga kord uuesti sisse logima.
- Väljalogimiseks kirjutage oma tehisintellektile: „Logi mind Excellent Booksist välja.“
- Kui eemaldate ühenduse ainult tehisintellekti rakendusest, jääte sisse logituks.
- Kui Te ühendust 30 päeva ei kasuta, logib see Teid välja.

#### Kuidas andmed liiguvad

- Päringud ja vastused liiguvad läbi Excellenti serverite Eestis (EL).
- Tooteabi küsimuse koostab Teie tehisintellekt ja saadab selle Excellenti abiserverisse. Küsimuses võib olla Teie Booksi andmeid. Server küsimust ei salvesta.
- Kui lisate ka Excellent Knowledge'i ühenduse, võib tehisintellekt saata Excellentile otsinguteksti. Selles võib olla Teie Booksi andmeid. Server hoiab mälus viimast 1000 otsingut koos aja ja võrguaadressiga. Taaskäivitus kustutab need.

#### Mida Excellent salvestab

- Iga päringu kohta: aeg, tööriist, tulemus, kestus, versioon, tehisintellekti rakenduse liik, Teie Booksi server ja ettevõtte kood, ühenduse nimetus, aruanne, register või abileht, otsimisel, filtreerimisel, järjestamisel, rühmitamisel ja liitmisel kasutatud väljade nimed, antud väärtuste arv, Booksi tehtud päringute arv ja kestus ning kirjete arv, vastuse ridade arv ja maht.
- Iga kinnitatud muudatuse kohta: aeg, ühenduse nimetus, register, toiming, kinnitusviide, ooteaeg, sisselogimise viis, tulemus, kestus, kirjete ja ridade arv, laoseisu muutumine ja dokumendi number.
- Iga sisselogimise kohta: aeg, ühenduse nimetus, Teie valikud ning tehisintellekti rakenduse nimi ja tagasisuunamisaadress.
- Iga veebipäringu kohta: aeg, võrguaadress, leht ja enamasti ka brauseri või rakenduse nimi.
- Peale dokumendi numbri ei ole päringute ja muudatuste kirjetes väljade väärtusi, eelvaateid ega küsimusi. Excellent kustutab need umbes 90 päeva pärast või varem.
- Päevaseid kokkuvõtteid ettevõtte kohta hoiab Excellent alles kauem, et arvutada teenuse hinda.

Mida Excellenti server Teie kasutuse kohta salvestab (kasutusread, sisselogimiskirjed, salvestamise auditijälg), on loetletud sisselogimislehe isikuandmete tekstis ja [privaatsuspoliitikas](https://booksmcp.excellent.ee/privacy/); [kasutustingimused](https://booksmcp.excellent.ee/terms/) on eraldi. Väljalogimise kohta vaadake ka [väljalogimise abilehte](https://booksmcp.excellent.ee/signout).

### Muudatuse kinnitamine

Vestluses kinnitamine on vaikimisi väljas, seega kinnitate muudatused kinnituslehel, kui Te just ei lülita seda sisselogimisel sisse ega ütle vestluses „jah“.

Kinnituslehe kasutamisel:

1. Tehisintellekt koostab muudatuse ja näitab Teile eelvaadet koos lingiga selle muudatuse kinnituslehele. Midagi ei salvestata.
2. Avage kinnitusleht. **Kontrollige kõigepealt aadressi: see peab algama sõnadega `https://booksmcp.excellent.ee/approve`.**
3. Leht näitab salvestatud eelvaadet: kuhu see läheb (server, ettevõte, Teie Booksi kasutaja), milline tehisintellekti rakendus seda palus ja iga välja, mis määratakse või muudetakse. Muudatus, mis kannab pearaamatusse, liigutab laoseisu või muudab makset, palub enne kinnitamist märkida, et Te sellest aru saate.
4. Vajutage **Kinnita** või **Loobu**. Seejärel minge tagasi vestlusse. Pärast Teie kinnitust salvestab tehisintellekt muudatuse ja kontrollib tulemust. Kui tehisintellekt on ootamise lõpetanud, paluge tal jätkata.

Kui sellel brauseril on kinnitusligipääs, lisage järjehoidjatesse `https://booksmcp.excellent.ee/approve`: see näitab kõiki selles brauseris Teie kinnitust ootavaid muudatusi, seega saate lingi asemel kasutada järjehoidjat. Kui vajutate **Loobu kõigist**, loobute kõigist selles brauseris veel ootavatest muudatustest. See ei mõjuta juba kinnitatud muudatusi. Et anda kinnitusligipääs teisele brauserile, eemaldage oma tehisintellekti rakendusest majutatud ühendus ja logige selles brauseris uuesti MyStandardiga sisse.

Brauseris kinnitamisel ei salvestata midagi enne, kui kinnitusaknas on vajutatud Kinnita. Igaüks, kes kasutab brauseriprofiili, kus kinnitusaken on, saab seda vajutada, seega kinnitage ainult oma profiilis. Ainult vestlust võimaldav tehisintellekti klient, millel ei ole tööriista Teie brauseri, ekraani ega selle arvuti käsurea juhtimiseks, ei saa seda vajutada. Tehisintellekt, millel selline tööriist on (brauserilaiendus, arvuti kasutamine või käsurida nagu Claude Code'is), tegutseb Teie nimel ja võiks samuti Kinnita vajutada; ühendus ei erista tema klõpsu Teie omast.

Kui lülitate sisse vestluses kinnitamise, salvestatakse muudatus pärast seda, kui ütlete vestluses „jah“. Kui muudatus mõjutab pearaamatut, laoseisu või makset, on see kokkuvõttes kirjas enne, kui vastate. Teie tehisintellekt edastab selle vastuse ja ühendus ei saa kontrollida, kas vastus tuli Teilt. Lisage oma jah-le eelvaates olev kinnituskood. Mõnda muudatust, näiteks väga pikka, ei saa vestluses kinnitada; tehisintellekt ütleb siis seda.

Piirangud:

- Eelvaadet saab kinnitada kuni 15 minutit pärast seda, kui tehisintellekt selle koostas. Pärast Teie kinnitust peab tehisintellekt hakkama muudatust läbi viima viie minuti jooksul Teie klõpsust ja enne nende 15 minuti lõppu; muidu kinnitus aegub ja midagi ei salvestata. Kui salvestamine on alanud, need piirangud seda enam ei peata. Kui teenus vahepeal peatub (uuendus või taaskäivitus), annab see enne peatumist parajasti saadetavale kirjele aega salvestuda, partii ülejäänud kirjeid enam ei saadeta ja tehisintellektile öeldakse võimaluse korral, millised kirjed jäid saatmata; kui tulemus puudub või on ebaselge, kontrollige Excellent Booksis, enne kui uuesti palute.
- Tehisintellekt ootab korraga ühe ühenduse kuni kolme muudatust. Kinnitusleht loetleb kõik Teie kinnitust ootavad muudatused, neid võib olla rohkem kui kolm. Üks klõps kinnitab ühe muudatuse; nuppu „kinnita kõik“ ei ole.
- Kinnitusleht vajab brauserit, millega sisse logisite. Tehisintellekti kliendi ligipääs ühendusele ei anna talle ligipääsu sellele lehele.
- Kui Te ei ole kindel, kas muudatus salvestati, kontrollige Excellent Booksis, enne kui uuesti palute.

### Ühendus lakkas mõne nädala pärast töötamast

Kui Te ühendust 30 päeva ei kasuta, logib see Teid välja.

1. Avage tehisintellekti rakenduses **Plugins** (vanemas versioonis **Connectors**).
2. Eemaldage Excellent Booksi ühendus.
3. Looge ühendus uuesti.
4. Logige sisse MyStandardiga.

## ChatGPT veebis, arvutis ja telefonis: midagi ei paigaldata

Töötab veebis, telefonis ning arvutirakenduses nii Windowsis kui ka Macis.

### Lisage Excellent Books ChatGPT kataloogist

1. Avage [Excellent Books ChatGPT kataloogis](https://chatgpt.com/plugins/plugin_asdk_app_6b0dc5b85ed88191a04d370e7103e8df) ja vajutage **Connect**.
2. Sisestage Excellent Booksi sisselogimislehel Booksi serveri aadress ja nende ettevõtete koodid, mida soovite kasutada. Seejärel logige sisse MyStandardiga.
3. Alustage uut vestlust ja küsige midagi oma Booksi andmete kohta.

ChatGPT Businessis ja Enterprise'is otsustab ChatGPT administraator, millised pluginad on saadaval. Kui Te ei saa Excellent Booksi lisada, saatke administraatorile ülalolev link. Igaüks logib sisse oma Booksi andmetega ja näeb ainult seda, mida tema enda Booksi kasutaja tohib näha.

Kas lisasite Excellent Booksi varem käsitsi? See töötab edasi ja Te ei pea midagi muutma.

### Käsitsi: ChatGPT Business või Enterprise

Kasutage neid samme ainult siis, kui kataloogist lisamine ei õnnestu. ChatGPT administraator lisab Excellent Booksi kogu tööruumile ühe korra:

1. Avage admin.openai.com-is **Plugins**, vajutage **Add** ja valige **Create MCP plugin**.
2. Name: `Excellent Books`. Server URL: `https://booksmcp.excellent.ee/mcp`. Authentication: OAuth.
3. Märkige „I understand and want to continue“ ja vajutage **Create**.
4. Avaneb **Excellent Booksi sisselogimisleht**. Administraator logib sisse oma Booksi andmetega; see ühendab ainult tema enda konto.
5. Valige **Availability** väärtuseks **Available**.

Seejärel lülitab igaüks ChatGPT-s jaotises **Plugins** Excellent Booksi sisse ja logib esimesel korral sisse oma Booksi andmetega. Igaüks näeb ainult seda, mida tema enda Booksi kasutaja tohib näha.

### Käsitsi: Teie oma ChatGPT (Plus või Pro)

1. Avage **Plugins**, vahekaart **MCPs**, vajutage **Add** ja valige **Add MCP server**.
2. Name: `Excellent Books`. Type: **Streamable HTTP**. URL: `https://booksmcp.excellent.ee/mcp`. Vajutage **Save**.
3. Vajutage **excellent_books** kõrval **Authenticate**. **Excellent Booksi sisselogimislehel** sisestage Booksi serveri aadress ja ettevõtete koodid ning logige sisse MyStandardiga.

Arvutirakenduses töötab see režiimis **Work**.

Sisselogimine, see, mis Teie arvutist välja läheb, ja muudatuse kinnitamine käivad nii, nagu on kirjeldatud selle juhendi esimeses jaotises. Booksis ei muutu midagi ilma Teie kinnituseta. Väljalogimiseks kirjutage ChatGPT-le: „Logi mind Excellent Booksist välja.“

### Plugin Teie enda arvutis (Codexi rakendus Windowsis, erijuhud)

1. Laadige leheküljelt https://booksmcp.excellent.ee/start alla pakett (zip).
2. Paremklõpsake allalaaditud failil, valige **Extract All…** ja pakkige see kausta, mida hoiate alles, näiteks `Dokumendid\Excellent Books for Codex`.
3. Avage Codex: **Settings › Plugins › Add** ja valige see kaust. Vajutage **Excellent Books** juures **+**.
4. Alustage uut vestlust ja esitage küsimus Booksi kohta. Esimene käivitus võtab minuti või paar. Brauseris avaneb leht **Excellent Booksi ühendamine**: sisestage andmed, märkige isikuandmete ruut ja vajutage **Kontrolli ühendust ja salvesta**.
5. Kui leht ütleb **Ühendatud**, minge tagasi Codexisse ja kirjutage „jätka“.

Plugin töötab Teie enda arvutis. Paluge Codexis Excellent Booksi kasutusjuhendit: pluginal on oma juhend, kus on kirjas, mis Teie arvutist välja läheb ja kuidas salvestamine seal töötab.

#### Kuidas andmed liiguvad

- Kui tooteabi küsimused välja arvata, saadab ühendus Teie Booksi andmeid ainult OpenAI-le ja Teie enda Booksi serverisse. Kui Excellent majutab Teie Booksi serverit, haldab seda serverit Excellent.
- Ühendus küsib Excellentilt aruannete kataloogi ja väikest kontrollfaili. Nendes päringutes ei ole Teie Booksi andmeid. Excellenti server näeb võrguaadressi.
- Tooteabi küsimuse koostab Teie tehisintellekt ja saadab selle Excellenti abiserverisse. Küsimuses võib olla Teie Booksi andmeid. Server küsimust ei salvesta.
- Kui lisate ka Excellent Knowledge'i ühenduse, võib tehisintellekt saata Excellentile otsinguteksti. Selles võib olla Teie Booksi andmeid. Server hoiab mälus viimast 1000 otsingut koos aja ja võrguaadressiga. Taaskäivitus kustutab need.
- Booksis on aruanne, mis loeb Teie Booksi serveri logi. Kasutaja, kellel on Booksis õigus seda aruannet käivitada, saab logi lugeda ka selle ühenduse kaudu. Logis on näha teiste kasutajate nimed, e-posti aadressid ja IP-aadressid.

#### Mida ühendus salvestab

- Ühendus peab selles arvutis kaht logi. Kasutuslogis on tööriist, aeg, kestus, tulemus, versioonid ja tehisintellekti rakenduse liik. Muudatuste logis on iga muudatuse aeg, register, toiming, tulemus ja mõne muudatuse puhul ka dokumendi number.
- Ühendus ei saada neid logisid Excellentile.

## Microsoft Copilot (Copilot Studio): midagi ei paigaldata

Keegi Teie ettevõttest, kes loob Microsoft Copilot Studios agente, lisab Excellent Booksi agendile ühe korra. Juhised on lehel https://booksmcp.excellent.ee/start/?lang=et#copilot. Seejärel kasutavad kolleegid seda agenti ja igaüks logib esimesel korral Excellent Booksi sisse MyStandardiga.

Jätke tööriista **Authentication** väärtuseks **End user**. Siis loeb igaüks Booksi oma Booksi kasutajaga. Kui tööriist kasutab agendi looja sisselogimist, loevad kõik kolleegid Booksi looja õigustega.

Sisselogimine ja muudatuse kinnitamine käivad nii, nagu on kirjeldatud selle juhendi esimeses jaotises. Booksis ei muutu midagi ilma Teie kinnituseta.

## Claude Desktop (Windows, macOS)

Laiendus töötab Teie enda arvutis, logib Excellent Booksi sisse Teie enda Excellent Booksi kasutajana ja annab vastused edasi Claude'ile.

### Alustamine Claude Desktopis

1. Laadige laiendus alla leheküljelt https://booksmcp.excellent.ee/start ja lohistage fail Claude Desktopis aknasse **Settings → Desktop app → Extensions**. Vajutage **Install**.
2. Alustage uut vestlust ja esitage küsimus Booksi kohta. Brauseris avaneb leht **Excellent Booksi ühendamine** (inglise keeles **Connect Excellent Books**).
3. Sisestage serveri aadress, iga ettevõtte kood eraldi reale ning oma Booksi kasutaja ja parool. Lugege isikuandmete kohta käivat teksti ja märkige ruut, kui olete nõus. Vajutage **Kontrolli ühendust ja salvesta**.
4. Kui lehel on teade **Ühendatud**, minge tagasi Claude'i ja kirjutage „jätka“.

### Kelle õigused Claude Desktopis kehtivad

Ühendus töötab selle Excellent Booksi kasutajana, mis on salvestatud lehel **Excellent Booksi ühendamine**. See näeb ja muudab ainult seda, mida see kasutaja tohib näha ja muuta, ning Excellent Books kontrollib neid õigusi igal päringul.

- Iga inimene kasutab oma Excellent Booksi kasutajat. Ärge jagage ühte sisselogimist inimeste vahel.
- Mida Teie kasutaja Excellent Booksis avada ei saa, seda ei saa ka ühendus avada.
- Serveri aadressi, ettevõtete ja kasutaja kontrollimiseks paluge Claude'il avada Excellent Booksi seaded. Kinnitusaken nimetab samuti serveri, ettevõtte ja Booksi kasutaja, kuhu muudatus läheb.

### Mis Teie arvutist välja läheb

#### Kuidas andmed liiguvad

- Kui tooteabi küsimused välja arvata, saadab ühendus Teie Booksi andmeid ainult Claude'ile ja Teie enda Booksi serverisse. Kui Excellent majutab Teie Booksi serverit, haldab seda serverit Excellent.
- Ühendus küsib Excellentilt aruannete kataloogi ja väikest kontrollfaili. Nendes päringutes ei ole Teie Booksi andmeid. Excellenti server näeb võrguaadressi.
- Tooteabi küsimuse koostab Teie tehisintellekt ja saadab selle Excellenti abiserverisse. Küsimuses võib olla Teie Booksi andmeid. Server küsimust ei salvesta.
- Kui lisate ka Excellent Knowledge'i ühenduse, võib tehisintellekt saata Excellentile otsinguteksti. Selles võib olla Teie Booksi andmeid. Server hoiab mälus viimast 1000 otsingut koos aja ja võrguaadressiga. Taaskäivitus kustutab need.
- Booksis on aruanne, mis loeb Teie Booksi serveri logi. Kasutaja, kellel on Booksis õigus seda aruannet käivitada, saab logi lugeda ka selle ühenduse kaudu. Logis on näha teiste kasutajate nimed, e-posti aadressid ja IP-aadressid.

#### Mida ühendus salvestab

- Ühendus peab selles arvutis kaht logi. Kasutuslogis on tööriist, aeg, kestus, tulemus, versioonid ja tehisintellekti rakenduse liik. Muudatuste logis on iga muudatuse aeg, register, toiming, tulemus ja mõne muudatuse puhul ka dokumendi number.
- Ühendus ei saada neid logisid Excellentile.

Kui küsimus ei tohi Excellentini jõuda, ärge kasutage tooteabi ega Excellent Knowledge'i ühendust. Fail, mille lisate vestlusele, näiteks tarnija saatelehe, läheb Claude'ile olenemata sellest, kas salvestamine on sees või väljas.

### Salvestamine Excellent Booksi Claude Desktopist

Paluge Claude'il avada Excellent Booksi seaded. Avage lehel **Excellent Booksi ühendamine** **Muud seaded**, valige **Luba muudatuste salvestamine** ja vajutage **Salvesta need valikud**. Salvestamise sisselülitamiseks sulgege Claude Desktop ja avage see uuesti. Väljalülitamine hakkab kehtima kohe pärast valiku salvestamist. Kui salvestamine on väljas, ühendus ainult loeb. Üks erand on müügiarve PDF: selle loomisel märgib Books arve trükituks.

Kui salvestamine on sees:

- Tehisintellekt võib koostada uusi kirjeid ja muudatusi toetatud registrites ja väljades, Teie Excellent Booksi õiguste piires: pakkumisi, tellimusi, müügiarveid, tarneid, ostutellimusi, ostuarveid, makseid, kontakte, artikleid ja muud. Üks lüliti hõlmab kõiki muudatusi. Tarnijale tehtav tasumine salvestatakse ainult mustandina: tehisintellekt ei saa märkida ruutu „Tellitud“ ega saata tasumist panka.
- Vaikimisi avab ühendus Teie arvutis brauseris kinnitusakna. Aken näitab, mis salvestatakse. Kui vajutate **Loobu**, ei salvestata seda muudatust. Mis sai enne seda kinnitatud, näiteks tarne jaoks tehtud uus tarnija või artikkel, jääb Excellent Booksi.
- Brauseris kinnitamisel ei salvestata midagi enne, kui kinnitusaknas on vajutatud Kinnita. Igaüks, kes kasutab brauseriprofiili, kus kinnitusaken on, saab seda vajutada, seega kinnitage ainult oma profiilis. Ainult vestlust võimaldav tehisintellekti klient, millel ei ole tööriista Teie brauseri, ekraani ega selle arvuti käsurea juhtimiseks, ei saa seda vajutada.
- Kui lülitate sisse vestluses kinnitamise, salvestatakse muudatus pärast seda, kui ütlete vestluses „jah“. Kui muudatus mõjutab pearaamatut, laoseisu või makset, on see kokkuvõttes kirjas enne, kui vastate. Teie tehisintellekt edastab selle vastuse ja ühendus ei saa kontrollida, kas vastus tuli Teilt. Lisage oma jah-le eelvaates olev kinnituskood. Selle valiku sisselülitamiseks valige lehel Excellent Booksi ühendamine jaotises **Muud seaded** **Kinnita vestluses**. Vajutage **Salvesta need valikud**, seejärel sulgege Claude Desktop ja avage see uuesti. Väljalülitamine hakkab kehtima kohe pärast valiku salvestamist. Pikad eelvaated ja muudatused, mille puhul tuleb kontrollida pooleli jäänud salvestamist, avavad endiselt kinnitusakna.
- Tehisintellekt, millel selline tööriist on (brauserilaiendus, arvuti kasutamine või käsurida nagu Claude Code'is), tegutseb Teie nimel ja võiks samuti Kinnita vajutada; ühendus ei erista tema klõpsu Teie omast. Ärge laske sellisel tehisintellektil Excellent Booksiga töötada, kui salvestamine on sees.
- Claude Code võib sellel arvutil käske käivitada, seega jätke Claude Code'i puhul salvestamine välja.
- Eelvaade jääb avatuks 15 minutiks. Kui Te ei ole umbes kahe minuti pärast Kinnita vajutanud, öeldakse tehisintellektile, et aken ootab veel. Kui olete selle vajutanud, paluge tehisintellektil jätkata. Kui salvestamine ei ole alanud viie minuti jooksul Teie kinnitusest ja nende 15 minuti jooksul, kinnitus aegub ja midagi ei salvestata. Alanud salvestus lõpetatakse.
- Kui Te ei ole kindel, kas muudatus salvestati, kontrollige Excellent Booksis, enne kui uuesti palute. Kui ühendus katkes salvestamise ajal, kontrollige kõigepealt tulemust. Seejärel taaskäivitage Claude Desktop.
- Jätke Claude Desktopis salvestamise tööriista kasutamiseks kinnituse küsimine sisse. See on teine kontroll, mitte see, millele ühendus tugineb.

### Isikuandmed Claude Desktopis

Ühendus loeb Excellent Booksi alles pärast seda, kui olete lehel **Excellent Booksi ühendamine** praeguse isikuandmete teksti vastu võtnud. Kui sõnastus muutub, palub leht Teil uuesti otsustada. Nõusoleku tagasivõtmiseks paluge Claude'il avada Excellent Booksi seaded. Märkige lehel **Jah, eemalda salvestatud sisselogimine** ja vajutage **Eemalda salvestatud sisselogimine**. See eemaldab sisselogimise sellest arvutist ja võtab tagasi selle ühenduse nõusoleku. Juba saadetud vastused jäävad Claude'ile Teie ja Anthropicu vaheliste lepingute alusel.

Salvestatud sisselogimise muutmiseks paluge Claude'il avada Excellent Booksi seaded ja sisestage andmed lehel **Excellent Booksi ühendamine**.

## Mida küsida

Lehel https://booksmcp.excellent.ee/questions?lang=et on näidisküsimused teemade kaupa, seitsmes keeles. Võite ka oma AI-lt küsida: „Mida ma saan meie Booksi kohta küsida?“

Näiteid:

- Kui palju kliendid meile praegu võlgu on?
- Millised ostuarved on maksmata?
- Milliste töötajate kulutused on veel hüvitamata?
- Millistel klientidel on veel kasutamata ettemakseid?
- Millised tarnijatele tehtud ettemaksed on kasutamata? Näita jääki tarnijate kaupa baasvaluutas.
- Millised pakkumised sel kvartalil aktsepteeriti?
- Näita projektide nimekirja koos klientide ja alguskuupäevadega.
- Näita osakonna KONTOR tulemusi kuude kaupa septembrist novembrini.
- Näita kannet TAS.86. Ingliskeelses programmis on selle number PAYMT.86.
- Mis hinnaga ostame artiklit 2006 eri tarnijatelt? Näita ka selle artikli hindu kõigis hinnakirjades.
- Milliste artiklite loendatud kogus erines viimasel inventuuril dokumendile salvestatud laokogusest?
- Mida kliendid sel kvartalil tagastasid? Näita koguseid artiklite ja klientide kaupa.
- Näita mulle eelmise kuu saldoandmikku.
- Millised kanded on kontol 5110 novembris?
- Leia kanded, kus „üür“ on kanderea tekstis või kande kommentaaris. Näita kanderea täisteksti ja ütle, kust sõna leidsid.
- Kuidas läks osakonnal KONTOR novembris? Näita tulusid ja kulusid. Võrdle tulemust eelmise aasta novembriga.
- Millised objektitüübid meil on? Mitu objekti on igast tüübist?
- Mis on meie laoseisu väärtus?
- Kui palju me septembris sellele kliendile müüsime?
- Näita klientide 10003, 10009 ja 10012 müüki, tasumata arveid ja tellimusi.
- Anna mulle sellest kliendist ülevaade: kui palju ta võlgu on ning viimased arved, tellimused ja tegevused.
- Võrdle tarnijaid 50 ja 60. Näita oste, tasumata ostuarveid ja avatud ostutellimusi.
- Kui palju me sellele tarnijale võlgu oleme? Näita mulle ka viimaseid ostuarveid ja ostutellimusi.
- Näita mulle artikli 2007 müügihinda ja laoseisu ladude kaupa.
- Näita mulle kannet ARVE.286.
- Kas 2025. aasta lõpetamise kanne on tehtud? Kui palju kasumist tuleb veel eelmiste perioodide kasumisse kanda?
- Tee kandele 2025.17 tagasikanne kuupäevaga 1. jaanuar.
- Salvesta müügiarve nr 728 PDF-failina.
- Mida on tarnija 50 märkmetes kirjas tarneaegade ja miinimumtellimuse kohta?
- Salvesta kõik tasumata müügiarved Exceli failina.
- Millised tagastused on krediteerimata? Näita viimase 12 kuu tagastuste koguseid ja summasid ilma käibemaksuta.
- Kuu lõpu kontroll detsembri kohta: näita kinnitamata müügiarveid, ostuarveid, lähetusi, laosissetulekuid, laekumisi, tasumisi ja kuluaruandeid. Näita ka tellimusi, mis on lähetatud, aga arveldamata, ning kaupa, mis on saabunud ostuarveta.

Exceli failis on kõik päringule vastavad read või rühmad, isegi kui vestluses näete ainult kolme esimest rida. Kui ridu on liiga palju, ütleb ühendus seda ja faili ei tee: küsige lühema perioodi kohta.

Saate küsida korraga üht dokumenti PDF-failina või üht dokumendile lisatud faili nime järgi. Faili suurus võib olla kuni 25 MB. Kui vajate Booksi uuemat versiooni, annab ühendus sellest teada. PDF-failina saate küsida müügiarvet, müügitellimust, pakkumist ja ostuarvet. **Kui Books loob müügiarvest PDF-faili, märgib ta arve trükituks.** Teie tehisintellekti rakendus võib enne faili allalaadimist Teilt kinnitust küsida. Ühendus ise kinnitust ei küsi. Faili sisu vestlusse ei saadeta.

Tehisintellekt loeb ka kontakti vahelehte **Märkmed** ning kontakti, artikli või dokumendi kirjaklambri all olevaid märkmeid ja failinimesid. Märkmeid kirjutada ta ei saa.

Kui kasutate majutatud ühendust, avage vestluses saadud link ja valige **Laadi alla**. **Igaüks, kellel on link, saab faili kuni 10 minuti jooksul alla laadida.** Ärge jagage linki teistega. Server hoiab mälus iga ühenduse kohta kuni viis faili. Uutele failidele ruumi tegemiseks võivad vanemad lingid aeguda varem. Kui logite välja, kaotavad kõik selle ühenduse lingid kehtivuse.

Kui ühendus töötab Teie arvutis, salvestab see faili kausta **Downloads/Excellent Books**. Kui kausta **Downloads** pole, kasutab ühendus selle asemel Teie kodukausta. Vestluses näete faili asukohta.

Küsige mis tahes keeles. Ühendus leiab õige aruande või registri ise. Kui vastus näib tulevat valest aruandest, küsige uuesti ja nimetage, mida soovite.

Mitme ettevõtte puhul nimetab tehisintellekt igas vastuses ettevõtte või, kui Teie küsimus jätab selle lahtiseks, loetleb seadistatud nimed ja küsib, millist Te mõtlete.

## Kelle õigused kehtivad

Ühendus töötab Teie enda Excellent Booksi kasutajana: selle, kellena logisite MyStandardiga sisse, või selle, mis on salvestatud lehel **Excellent Booksi ühendamine**. See näeb ja muudab ainult seda, mida see kasutaja tohib näha ja muuta, ning Excellent Books kontrollib neid õigusi igal päringul. Iga inimene kasutab oma Excellent Booksi kasutajat.

## Teie ettevõtte kooskõlastusreeglid

Kooskõlastamiseks vajate Excellent Booksi versiooni 8.5.56.1381 või uuemat.

Küsige „Mis ootab minu kooskõlastust?“ Neid ülesandeid näete ka siis, kui küsite, mis vajab täna tähelepanu. Ühe dokumendi kohta võite küsida „Kes peab kooskõlastama ostuarve 482?“ Vastuses näete kooskõlastajaid ning võimaluse korral ka nende otsuseid ja kuupäevi.

Kui dokument vajab kooskõlastust, salvestage see esmalt kinnitamata. Võite paluda AI-l saata müügiarve, ostuarve, müügitellimuse või pakkumise kooskõlastamiseks. Vaadake saatmise eelvaade üle kinnituslehel või vestluses, kui olete vestluses kinnitamise sisse lülitanud. Kui Books kooskõlastab dokumendi kohe, sest saatjal on õigus seda kooskõlastada, saate selle saata ainult kinnituslehel. Kui Books palub valida kooskõlastajad, pole dokumenti veel saadetud. Valige kooskõlastajad Booksi pakutud nimekirjast ja vaadake uus eelvaade üle.

Kui dokument ootab teie kooskõlastust, paluge AI-l avada see kooskõlastamiseks. Siin ei saa ostutellimusi ega laosissetulekuid kooskõlastamiseks saata. Kui ülesanne on määratud teile, saate need kooskõlastada või tagasi lükata. Makseid ega personalidokumente ei saa siin kunagi kooskõlastada ega tagasi lükata. Tarnijale tehtavad tasumised jäävad mustandiks.

1. Kontrollige kinnituslehel dokumenti, selle ridu ja kogusummat, lisatud failide nimesid ning teisi kooskõlastajaid. Failide sisu kontrollimiseks avage need Booksis.
2. Kui Books võib ettevõtte reegli alusel dokumendi ka kinnitada, lugege hoiatust ja märkige vastav ruut. Kinnitamisel võib tekkida finantskanne.
3. Valige **Kooskõlasta** või **Lükka tagasi**. Kui soovite jätta ülesande Booksis avatuks, valige **Sulge otsustamata**. Vestluses ei saa dokumenti kooskõlastada ega tagasi lükata.
4. Naaske vestlusse. Kui AI lõpetas ootamise, paluge tal jätkata. Kontrollige tulemust. Dokument võib veel oodata teise inimese kooskõlastust.

Kui müügiarve, ostuarve või müügitellimus on kooskõlastamiseks saatmata, ootab kooskõlastust või on tagasi lükatud, ei saa seda ühenduse kaudu kinnitada. Kui ühendus hoiatab, et kooskõlastust ei saanud kontrollida, kontrollige dokumenti enne jätkamist Booksis. Kui otsuse salvestamine jäi ebaselgeks, kontrollige tulemust Booksis enne uut katset.

Kui müügitellimus vajab veel kooskõlastust või on tagasi lükatud, ei saa ühenduse kaudu sellest arvet ega lähetust koostada. Sama kehtib müügitellimuse või arve koostamisel pakkumisest, mis vajab veel kooskõlastust või on tagasi lükatud. Ka Books keeldub sellisel juhul uut dokumenti koostamast.

## Mida kinnitamine teeb

Kinnitamine võib teha rohkem kui kirje salvestamine. Dokumendi kinnitamine (OK) teeb sedasama, mis selle kinnitamine Excellent Booksis: arve kantakse pearaamatusse, tarne võtab laost kauba välja ja tellimus muudab tellitud koguseid. Laosissetulek salvestatakse juba kinnitatuna, seega laoseis muutub kohe. Laekumise kinnitamine (OK) vähendab müügiarve avatud summat. Eelvaade hoiatab iga sellise tegevuse eest ja ühtegi neist ei saa ühenduse kaudu tagasi võtta. Tarnijale tehtav tasumine salvestatakse ainult mustandina. Ruudu „Tellitud“ märgite Excellent Booksis ise.

- Dokumendi või laekumise kinnitamine (OK) ja laosissetuleku salvestamine eeldavad, et annate teada, et mõistate eelvaates näidatud hoiatust. Selleks märkige kinnitusaknas ruut. Kui olete vestluses kinnitamise sisse lülitanud, vastake vestluses „jah“. Ühendus ei võta dokumendilt kinnitust ära ega märgi dokumenti kehtetuks.
- See ei kustuta midagi. Kustutage Excellent Booksis.
- See ei muuda seadeplokke, ligipääsuõigusi, sisselogimisi, litsentse, ajastatud töid, järjekordi, serveriregistreid, ajalugusid ega registreid, mida Books ise peab (avatud arved, ettemaksed, laoseis).
- Kannetest loob ühendus käsitsi kandeid ja muudab ainult neid, mis on endiselt käsitsi tehtud; dokumendist tekkinud kannet see ei muuda. Käsitsi tehtud kandele saab ühendus teha tagasikande: uue kande Teie nimetatud kuupäevaga, kus deebet ja kreedit on vahetatud.
- See ei sea ega eemalda postitamise ja oleku märkeid peale kinnituse, näiteks laoliikumise saadetud märget või tootmise valmis märget. Määrake need Excellent Booksis.
- Teine kasutaja võib dokumenti muuta lõppkontrolli ja kinnituse salvestamise vahel. Pärast salvestamist kontrollib ühendus dokumendi uuesti üle. Kui ühendus annab muudatusest teada, avage dokument Excellent Booksis ja parandage see seal.
- Tarnijale tehtava tasumise mustandile saab ühendus salvestada makseviisi, kuupäeva, kommentaari, arve ja summa. Ruudud „Tellitud“ ja „Kinnita“ märgite Excellent Booksis ise.
- Müügiarve läheb ainult kontaktile, mis on märgitud kliendiks.
- Ostuarvete salvestamine nõuab kontrollitud Booksi versiooni. Kui ühendus ei saa versiooni kontrollida, sisestage arve Excellent Booksis.

## Igapäevased muudatused

- „Koosta pakkumise nr 322 põhjal müügitellimus.“ Kui kiidate eelvaate heaks, koostab Books kinnitamata müügitellimuse ja seob selle pakkumisega.
- „Koosta pakkumisest 353 müügiarve.“ Selleks vajate Excellent Booksi versiooni 8.5.56.1381 või uuemat. Books koostab kogu pakkumise kohta kinnitamata arve. Kui pakkumisest on juba koostatud tellimus, aga arvet veel pole, paluge arve koostada sellest tellimusest. Kui pakkumisega on seotud arve, mida pole tühistatud, ei saa uut arvet koostada.
- „Võta ostutellimuse nr 86 ülejäänud kaup lattu PL.“ Enne laosissetuleku kinnitamist kontrollige koguseid ja hindu.
- „Kinnita tänased laosissetulekud.“ Eelvaates on iga laosissetulek koos ridadega. Ühe kinnitusega saab kinnitada kuni 10 laosissetulekut, vanemad enne, ja kaup läheb lattu.
- **Kreeditarve**: paluge kreeditarvet mõnele arvele. Tehisintellekt koostab selle arve numbriga ning positiivsete koguste ja hindadega. Ühendus kontrollib, et arve on kinnitatud ja kuulub samale kliendile, ning hoiatab, kui krediteeritakse rohkem, kui arvel oli või on veel tasumata. Kinnitatud kreeditarvet parandatakse Excellent Booksis.
- **Kinnitatud müügiarve kontaktisik**: „Pane arvele 818 kontaktisikuks Mari Maasikas.“ Muud kinnitatud arvel muuta ei saa. Selleks on vaja Excellent Booksi versiooni 8.5.56.1381 või uuemat ja kasutajagrupi õigust „Excellent Portal - näita arveid“.
- **Laekumine pangatasuga**: andke summa, mille klient tegelikult maksis, ja pangatasu, mitte kontole jõudnud netosumma. Books kirjendab tasu pangakuludesse.
- **Kulutus tšekkide järgi**: andke tehisintellektile tšekkide fotod või PDF-failid. Ta koostab ühe kulutuse, kus iga tšekk on eraldi real: käibemaksuga summa, käibemaks, kuupäev, tarnija ja dokumendi number. Konto ja käibemaksukoodi võtab ühendus varasematest kinnitatud kulutustest, töötaja aga MyStandardi sisselogimisest. Eelvaade näitab, kust iga väärtus pärineb. Kui töötaja jääb selgusetuks, küsib tehisintellekt tema nime. Kui varasematest kulutustest ei selgu, mida valida, küsib tehisintellekt Teilt. Valige algdokumentide failid kinnituslehel; need lisatakse kulutusele. Eri valuutas tšekkide jaoks on vaja eraldi kulutusi. Kui tšeki asemel on ettevõtte nimele esitatud arve, küsib tehisintellekt, kes selle maksis. Kinnitatud kulutust ühenduse kaudu ei muudeta.
- **Tegevus (kõne, kohtumine, ülesanne)**: andke tegevuse tüüp, klient ja kellaaeg 24-tunnisena, näiteks 14:30. Tegevuse tehtuks märkimine on lõplik: Books ei luba tehtud tegevust muuta ega uuesti avada.
- **Fail kirjele, valitud kinnituslehel**: paluge tehisintellektil lisada fail kirjele, näiteks müügitellimusele, pakkumisele, arvele, ostuarvele, artiklile, kontaktile, tegevusele või tarnijale tehtava tasumise mustandile. Kinnituslehel on kirje näha; valige fail seal ja vajutage siis Kinnita. Fail liigub Teie brauserist otse ühendusse, mitte vestluse kaudu. Pärast salvestamist kontrollib ühendus, et Excellent Books näitab faili kirje juures. Faili, mis on seal juba sama nime ja suurusega olemas, teist korda ei lisata. Kulutuste, laosissetulekute ja kannete failid avage Excellent Booksis. Hindadele nii faile lisada ei saa.
- **Väike fail vestlusest**: kuni 5 MB faili saab tehisintellekt ise kaasa saata, nii et kui vestluses kinnitamine on sisse lülitatud, saate selle kinnitada vestluses. Paljud tehisintellekti rakendused saavad nii saata ainult väikseid faile. Fotod, skannitud dokumendid ja suuremad failid valige kinnituslehel.
- **Fail Teie enda arvutis**: kui ühendus töötab Teie enda arvutis, andke tehisintellektile faili täielik asukoht. Kinnitusaknas on näha faili nimi ja suurus. Salvestamisel loeb ühendus faili uuesti ja peatub, kui fail on vahepeal muutunud. Veebis töötav ühendus Teie arvutis olevaid faile lugeda ei saa.

## Mida see ei tee, kes iganes palub

- See ei käivita aruandeid, mis võiksid andmeid muuta või serveri taaskäivitada.
- Paroolid, API tõendid ja privaatvõtmed on peidetud seal, kus Excellent Books neid hoiab: neid hoidvad registrid on keelatud, parooli, tõendi või võtmega sarnaselt nimetatud väljad jäetakse välja ja tuntav privaatvõtme tekst maskeeritakse igas vastuses. Märkmetes peidetakse väärtus, mis järgneb sõnale nagu parool või PIN, kuid mõni võib jääda märkamata. Kommentaari või sõnumisse sisestatud parooli võidakse näidata.
- See ei loe ega muuda personali- ja palgaandmeid.

## Isikuandmed ja isikuandmete kaitse üldmäärus

Vastustes võib olla isikuandmeid, näiteks nimesid, isikukoode, e-posti aadresse, telefoninumbreid ja sõnumeid. Teie ettevõte on nende andmete vastutav töötleja ja otsustab isikuandmete kaitse üldmääruse ning oma lepingute alusel, kas tehisintellekti teenusepakkuja tohib neid saada. Kui Te ei tea, kas Teie ettevõte on selle otsustanud, küsige enne nõustumist selle käest, kes seal andmekaitsega tegeleb. Isikuandmete teksti võtate vastu sisselogimislehel (claude.ai ja telefon) või paigaldatud ühenduse puhul lehel **Excellent Booksi ühendamine**.

## Personali- ja palgaandmed

Personali- ja palgaandmed ei ole selle ühenduse kaudu kättesaadavad ja keegi ei saa neid siin sisse lülitada. See kehtib töötajate, töölepingute, palgasedelite, palgaarvestuste ja palga väljamaksete, puudumiste, töögraafikute ja TSD vormi kohta. Vaadake neid andmeid Excellent Booksis.

Palgakanded pearaamatus on tavalised kanded ja need jäävad loetavaks.

## Tehisintellekt võib eksida

Nagu iga keelemudel, võib tehisintellekt küsimusest või aruandest valesti aru saada. Küsige temalt, millisest aruandest või registrist vastus tuli, ja kontrollige olulisi numbreid Excellent Booksis, enne kui nende põhjal tegutsete, neid edasi saadate või midagi otsustate.

## Ärge kunagi kleepige parooli vestlusse

Majutatud ühendus ei küsi kunagi Teie Booksi parooli. Paigaldatud ühendus küsib seda ainult oma seadetes, mitte kunagi vestluses. Kui parool jõuab vestlusse, vahetage parool Excellent Booksis välja.

## Arendajatele

Arendaja ZIP aadressilt https://booksmcp.excellent.ee/download käivitab ühenduse Pythoniga Teie enda arvutis, Claude Code'i jaoks. Selle INSTALL.md-s on iga samm, seaded ja veateadete tabel.

## Abi

- Kui soovite teada, kuidas Excellent Booksis midagi teha, paluge tehisintellektil kasutada tooteabi. Soovi korral saate lisada Excellent Knowledge'i ühenduse, https://knowledge.excellent.ee/mcp.
- Küsimused ja probleemid: info@excellent.ee
