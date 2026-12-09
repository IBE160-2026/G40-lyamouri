# Arbeidslogg – IBE160 Programmering med KI

**Prosjekt:** AI-støttet prognoseverktøy for Demand Management
**Repository:** G40-lyamouri
**Oppstart for denne arbeidsloggen:** 13. oktober 2026

## 1. Formål

Arbeidsloggen dokumenterer fremdriften i prosjektet fra 13. oktober 2026. Den skal vise planlegging, beslutninger, bruk av KI, utvikling, testing og kvalitetssikring underveis.

## 2. Arbeidsprinsipper

* Arbeide steg for steg og dokumentere faktisk fremgang.
* Bruke lærerens tilbakemelding som grunnlag for videre arbeid.
* Bestemme og godkjenne innholdet før KI-verktøy utfører endringer.
* Kontrollere forslag og endringer fra KI før de godkjennes.
* Dokumentere viktige beslutninger og begrunnelser.
* Bruke Git og GitHub til å følge prosjektets utvikling.

## 3. Arbeidslogg

### 13. oktober 2026 – Rydding og klargjøring

* Lukket de åpne terminaløktene i VS Code for å få en ryddigere arbeidsflate.
* Fjernet den tidligere filen `docs/product-brief-updated.md`, som ikke skal brukes videre.
* Fjernet den tidligere arbeidsloggen for å starte dokumentasjonen på nytt.
* Beholdt den opprinnelige Product Brief-en og lærerens tilbakemelding som grunnlag for videre arbeid.

**Status:** Oppryddingen er påbegynt. Neste steg er å gjennomgå den opprinnelige Product Brief-en opp mot lærerens tilbakemelding og bestemme nødvendige endringer før BMAD brukes til å oppdatere dokumentet.

### 14. oktober 2026 – Revisjon og godkjenning av Product Brief

* Skrev en revidert Product Brief på norsk ut fra lærerens tilbakemelding og ga den til Claude Code som grunnlag.
* Brukte BMAD-workflowen `bmad-product-brief` i oppdateringsmodus til å oppdatere `brief.md`.
* Kontrollerte at BMAD faktisk ble brukt. Claude Code bekreftet at flere steg i workflowen var hoppet over i første runde, blant annet memlog og sluttstegene. Disse stegene ble deretter fullført.
* Første utkast fra KI inneholdt egne tillegg og forslag, blant annet fire åpne punkter om trend og sesong, avviksregelen, periodelengde og S&OP/MPS. Jeg avviste disse og bestemte at briefen bare skal følge min reviderte tekst.
* `brief.md` ble skrevet om som en direkte oversettelse til engelsk av min tekst, med samme 11 seksjoner. Den er på engelsk fordi BMAD-oppsettet bruker engelsk for dokumenter. Et addendum med de avviste forslagene ble opprettet og deretter slettet.
* Sammenlignet `brief.md` med min reviderte tekst. Innholdet er det samme. Forskjellene gjelder bare språk, formatering og noen ordvalg i oversettelsen.
* Godkjente briefen og fikk status satt til `final`. Beslutningene er logget i `.memlog.md`.
* Anbefalt neste steg fra BMAD (`bmad-help`) er PRD. Det er ikke startet.
* Kontrollerte at bare relevante filer ble tatt med, og committet og pushet `brief.md` og `.memlog.md` til GitHub (commit `5c4fb17`).
* Kontrollerte at arbeidsloggen bare inneholdt arbeid fra 13. oktober, og committet og pushet den (commit `cf05373`).

**Status:** Product Brief er ferdig og godkjent. Neste steg er PRD, som ikke er startet.

### 31. oktober 2026 – Brainstorming før PRD

* Kontrollerte at prosjektmappen og BMAD var på plass, og hentet siste versjon fra GitHub.
* Ba Claude Code foreslå research- og brainstormingtemaer ut fra Product Brief og lærerens tilbakemelding.
* Kjørte `bmad-brainstorming` om planleggerflyten, periodeenhet og kantfall i beregningene, og prioriterte med MoSCoW.
* Viktigste beslutninger: uke som periode og tre ukers prognose, 104 uker syntetiske data, lagerbeholdning og utsolgt-flagg i dataene, utsolgte uker holdes utenfor beregningen, og bestillingsforslaget gjelder neste uke (prognose + sikkerhetsmargin − lager). Sesongjustering ble flyttet til bør-ha for å nå fristen.
* Godtok noen av KI-forslagene, endret andre, og lot forslag jeg ikke hadde bekreftet stå som åpne punkter.
* Committet og pushet brainstormingen og BMAD-rammeverket i to separate commits (`7a185ac` og `7e200ca`).

**Status:** Brainstormingen er ferdig. Neste steg er research før PRD.

### 1. november 2026 – Research før PRD

* Brukte `bmad-deep-recon` med parallelle subagenter til fire research-rapporter: prognosemetoder og datarensing, sikkerhetsmargin og bestillingsmengde, teknologistakk, og KI-forklaring uten betalt API.
* Godkjente kravene og vektene for valgrapportene (teknologistakk og KI-forklaring) før de ble kjørt.
* Kontrollerte at kildene er dokumentert, og at svake eller ubekreftede påstander er merket. Fjernet en lokal filsti fra en fil før commit.
* Committet og pushet researchen og sesjonsloggen (`a55da02` og `f46a88b`).
* Innførte en fast personvernregel: Claude Code skal bare arbeide i prosjektmappen, og personopplysninger, lokale filstier og hemmeligheter skal ikke komme med til GitHub.

**Status:** Researchen er ferdig. Neste steg er PRD.

### 2.–3. november 2026 – PRD

* Brukte `bmad-prd` i veiledet arbeidsmåte. Subagenter leste Product Brief, lærerens tilbakemelding, brainstormingen og research-rapportene, og jeg tok beslutningene underveis.
* Viktigste beslutninger: Prognose anbefaler og innkjøpsansvarlig bestemmer, brukergrensesnittet er på norsk, felles innstillinger for hele bedriften, tillitsmerke med faste regler, synlig utregning av både prognose og bestillingsmengde, malbasert forklaring som må-ha og valgfri lokal språkmodell som bør-ha, og innleveringsfrist 1. desember 2026.
* Gjennomgikk PRD-en med avstemming mot alle kildene, kvalitetsrubrikk, uavhengig beregningskontroll, konsistenssjekk, kontroll mot sensorveiledningen, og struktur- og språkpolering.
* Eksempler på styring av KI: Beregningskontrollen viste at reglene for uvanlige uker og nytt nivå kunne gi to ulike prognoser (51,0 eller 70,333), og dette ble rettet med én gjennomgang i tidsrekkefølge. En avrundingsfeil der 70 ble 71 ble funnet og rettet med en egen regel. Jeg avviste forslaget om å stramme oppsettsmålet til 10 minutter og beholdt 15 minutter, og bestemte at språkmodellen ikke skal avhenge av svar fra læreren.
* Kjørte en automatisk kontroll før ferdigstilling: alle ID-er, regler, terskler og referanseeksempler var uendret etter poleringen, og filene inneholdt ingen personopplysninger, lokale filstier eller hemmeligheter.
* Committet PRD-utkastet (`4ada86d`) og den ferdige PRD-en med status `final` (`d938baa`), og pushet til GitHub.

**Status:** PRD er ferdig og godkjent. Neste steg er å oppdatere Product Brief med endringene, og deretter UX-design (`bmad-ux`) og arkitektur (`bmad-architecture`).

### 6. november 2026 – UX-design med BMAD UX og Impeccable

* Leste den ferdige PRD-en, addendumet, beslutningsloggen, siste sesjonslogg og de åpne punktene før UX-steget startet.
* Fant den offisielle installasjonsmetoden for designskillen Impeccable og installerte versjon 4.8.0 i prosjektet med `npx impeccable install`. Telemetrien ble slått av, og npm-cachen ble holdt inne i prosjektmappen.
* Startet `bmad-ux` og opprettet arbeidsområdet `_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-06/` med beslutningslogg. Impeccable skrev `PRODUCT.md` ut fra PRD-en.
* Utledet åtte designretninger fra brukernes norske hverdag, blant annet ukeplanleggeren, lagerkortet, værmeldingen og orienteringskartet. Impeccable trakk retningen som skulle bygges: orienteringskartet («O-kartet»).
* Startet ti subagenter parallelt for å lage ti designkonsepter. Kvoten for bruk ble brukt opp to ganger før agentene hadde laget noe design, så ingen av konseptene ble ferdige.
* Eksempel på styring av KI: Jeg stoppet planen med ti parallelle agenter, ba om at de ikke ble startet på nytt, og ba om ett gjennomarbeidet design i stedet, der Claude tar designbeslutningene og presenterer resultatet før detaljering.
* Laget designforslaget «O-kartet» som to HTML-skisser: en landingsside med innlogging, utregning, tillitsmerker og «Prøv selv», og en produktoversikt (dashboard) med alle 30 testprodukter sortert etter reglene i PRD-en. Fargene, skriften (Albert Sans) og symbolene for utsolgte uker, uvanlige uker og nytt nivå er beskrevet i `visual-design.md`.
* Kontrollerte skissene med Impeccable-detektoren og et eget kontrollskript: alle faste tekster fra PRD-en er med, all tekst har kontrast etter WCAG AA, og det er ingen JavaScript. Skissene er ikke kontrollert i nettleser, fordi en test med Chrome skrev utenfor prosjektmappen og derfor ble stoppet.
* Ingenting er committet eller pushet.

**Status:** Det visuelle designet er klart til min vurdering og er ikke godkjent ennå. Etter godkjenning kommer detaljeringen i BMAD (produktsiden, samlet bestillingsoversikt, `DESIGN.md` og `EXPERIENCE.md`), og deretter arkitekturen.

### 7. november 2026 – Forbedringer av designet

* Så på skissene i nettleseren og ba om fem forbedringer:
  * en mye mindre varseltrekant;
  * en kortere landingsside uten gjentakelser;
  * en tydeligere innlogging;
  * interne designnotater adskilt fra sidene brukerne ser;
  * bedre tilpasning til mobil.

  Farger, grafer, hovedstruktur og designretning skulle beholdes, og det skulle ikke komme nye funksjoner.
* Eksempel på styring av KI: Den store varseltrekanten var en feil i CSS-koden fra KI, der en regel for grafen også traff ikonet. Feilen ble funnet og rettet etter min tilbakemelding.
* Claude gjorde endringene med BMAD UX og Impeccable (`adapt` for mobil og `distill` for kortere tekst):
  * Forhåndsvisningen av produktoversikten og gjentatte utregninger er fjernet fra landingssiden.
  * Innloggingen har fått en egen knapp i toppen og en tydeligere boks.
  * Designnotatene ligger nå i en egen intern fil.
  * Grafer og tabeller har egne mobilversjoner.
* Impeccable-detektoren fant ingen feil på de to skjermene etter endringene. Ingen filer er slettet, og ingenting er committet eller pushet.

**Status:** Det oppdaterte designet er klart til min vurdering.

### 7. november 2026 – UX-fasen fullført

* Godkjente begge skjermene (landingssiden med innlogging og produktoversikten) og ba Claude fullføre UX-fasen med BMAD og Impeccable uten å endre det godkjente designet.
* Claude skrev UX-dokumentene `DESIGN.md` og `EXPERIENCE.md` og satte dem til `final`. De beskriver farger, skrift, komponenter, tilstander, tilgjengelighet og tilpasning til skjermstørrelser. De har også enkle skisser (wireframes) av produktsiden og samlet bestillingsoversikt, og hovedflyten UJ-1.
* De godkjente skissene ble kopiert til mappen `mockups/`.
* Kontroller:
  * BMAD sin dekningskontroll;
  * avstemming mot PRD-en, der ingen krav falt bort;
  * en uavhengig gjennomgang av struktur og språk, der alle rettingene ble tatt inn;
  * Impeccable-detektoren, som ikke fant noe på skissene.
* Eksempel på styring av KI: Gjennomgangen fant at mobilfilteret var beskrevet med feil bruddpunkt (640 px i stedet for 560 px), og at grafbeskrivelsen ikke passet med Chart.js. Begge ble rettet i dokumentene, uten å endre designet.
* Claude foreslo hvilke filer som kan slettes. Etter min godkjenning og en kontroll av at kopiene var identiske, ble verktøycachen, de uferdige agentfilene og de doble kopiene slettet. Ingenting er committet eller pushet.

**Status:** UX-fasen er ferdig. Neste steg er arkitektur (`bmad-architecture`).

### 8. november 2026 – Arkitektur

* Kjørte `bmad-architecture` på rask vei med den godkjente PRD-en og UX-designet som grunnlag. Leveransen er én arkitekturspine som byggeunderlag.
* Mine valg:
  * Django + SQLite;
  * Django 5.2 LTS med Python 3.13 i stedet for nyeste Django 6.1;
  * `runserver` brukes bare lokalt;
  * justeringer lagres i økten, og alle produkter beregnes ved hver visning;
  * en enkel arkitektur som kan videreutvikles, og fristen prioriteres.
* Spinen har 14 arkitekturbeslutninger. Beregningsreglene ligger i en ren Python-kjerne uten Django, all bedriftsisolasjon går gjennom én spørremodul, og det er én testkommando og én fasit. Versjonene ble sjekket mot primærkildene.
* Eksempel på styring av KI: Claude foreslo nyeste Django 6.1. Jeg valgte heller langtidsversjonen 5.2 for stabilitet frem mot fristen.
* Etterpå ba jeg Claude sjekke om Django 5.2 kan publiseres på Vercel. Ifølge dokumentasjonen til Vercel går det, men det er ikke testet med en faktisk publisering ennå. SQLite beholdes lokalt, og PostgreSQL (Neon sin gratisplan) er planlagt for valgfri publisering etter må-ha. Arkitekturen fikk en ny beslutning (AD-15): miljøvariabelen `DATABASE_URL` bestemmer hvilken database som brukes.
* Så bestemte jeg at Vercel skal være publiseringsløsningen, ikke bare et valg. PRD-en fikk et nytt leveransekrav (DR-10) og et nytt suksessmål (SM-9). Arkitekturen fikk en ny beslutning (AD-16): bare `main` publiseres, og databaseendringer kjøres av eieren fra egen PC. Den første storyen publiserer et prosjektskjelett, slik at publiseringen blir prøvd ut tidlig.

**Status:** Arkitekturen er ferdig (`final`). Neste steg er epics og stories (`bmad-create-epics-and-stories`).

### 8. november 2026 – Epics og stories

* Kjørte `bmad-create-epics-and-stories` med godkjent PRD, UX og arkitektur som grunnlag, med må-ha og fristen først.
* Resultatet er 7 epics og 29 stories i `_bmad-output/planning-artifacts/epics.md`. Epic 1–4 er må-ha, og epic 5–7 er bør-ha, med kan-ha sist. Den første storyen publiserer prosjektskjelettet på Vercel.
* Eksempel på styring av KI: jeg ba Claude sjekke at addendumet var dekket. Kontrollen fant fire punkter fra addendumet og PRD §10 som manglet i kravlisten, og de ble lagt til uten nye funksjoner. Sluttkontrollen fant også to stories som viste til senere stories, og de ble rettet.

**Status:** Epics og stories er ferdige. Neste steg er sprintplanlegging (`bmad-sprint-planning`).

### 8. november 2026 – Sprintplanlegging

* Kjørte `bmad-sprint-planning`. Klarhetskontrollen fant at story 1.1 manglet en kilde for den lokale sesjonshemmeligheten. Jeg valgte å rette storyen før sprintplanen ble laget, og endringen står i endringsloggen i `epics.md`.
* Sprintplanen ligger i `_bmad-output/implementation-artifacts/sprint-status.yaml`. Milepæler: epic 1 innen 11. november, epic 2 innen 18. november, epic 3 innen 21. november, bør-ha 22.–27. november, sluttkontroll 28.–30. november og innlevering 1. desember.

**Status:** Sprintplanen er klar. Neste steg er story 1.1 med `bmad-build`.

### 15. november 2026 – PRD etter lærerens tilbakemelding

* Hentet lærerens formative tilbakemelding på PRD-en (12. november) fra `main` med `git pull`. Læreren kalte PRD-en uvanlig sterk. Før videre arbeid ba læreren om:
  * en kutt-linje for publiseringen;
  * en avgrenset mengde tillatte tall i forklaringen;
  * én prioritet per FR.
* Kjørte `bmad-prd` i oppdateringsmodus på en egen gren, `prd/teacher-feedback`, og gikk gjennom alle punktene:
  * kutt-linje for publiseringen og gruppering av leveransekravene;
  * tillatte tall i forklaringen og plassholdere for språkmodellen;
  * FR-17 delt i FR-17 og FR-17b, og en tabell over prioritet og suksessmål per FR;
  * testbare konsekvenser i FR-24, FR-25 og NFR-6;
  * rekkefølgen på bør-ha-delene og et nytt suksessmål, SM-10, for at brukere forstår tillitsmerket;
  * presiseringer i ordlisten, R-16, SM-1 og SM-7.
* Kvalitetssikring: tre uavhengige agenter avstemte endringene mot tilbakemeldingen, vurderte PRD-en mot BMAD-rubrikken og sjekket konsistensen. 10 avvik ble rettet, og en struktur- og prosarunde ble lagt inn. Alle 30 referanseeksemplene stemmer fortsatt.
* Eksempel på styring av KI: Claude lot FR-24 følge det godkjente UX-designet, der årsaken står over tre kolonner, i stedet for lærerens eksempel. Jeg bestemte at FR-24 skal oppfylle lærerens funksjonelle krav: prognosekolonnen viser årsaken, og bestillingskolonnen viser «–». UX-en oppdateres senere.
* Jeg godkjente kutt-linjen, som er knyttet til datoen i sprintplanen for ferdig må-ha. Jeg godkjente også grupperingen av leveransekravene, begrunnelsen for rekkefølgen på bør-ha-delene, SM-10 og plassholderregelen.
* PRD-en er satt til `final` igjen og committet (`47a8857`).

**Status:** PRD-en er oppdatert. Neste steg er å oppdatere epics, arkitektur og UX etter endringene med `bmad-correct-course`.

### 15.–16. november 2026 – Nytt UX-design etter PRD-oppdateringen

* Bestemte at det gamle UX-designet og den gamle arkitekturen ikke skulle rettes, men lages på nytt fra den oppdaterte PRD-en. Laget grenen `design/after-prd-feedback` fra `main` og flyttet de gamle mappene til `_bmad-output/planning-artifacts/archive/` med en README, uten å slette historikken (`f28ca71`).
* Startet `bmad-ux` på nytt med PRD-en som eneste grunnlag og ba om tre tydelig ulike designkonsepter før noe endelig design:
  * A «Arket»: en tett tabell og et regneark;
  * B «Innkjøpsmøtet»: en guidet ukeflyt med kort;
  * C «Instrumentpanelet»: liste og detalj på én skjerm med en stor graf.
* Vurderte konseptene og valgte et fjerde, kombinert konsept D med en moderne palett i blått, turkis og grønt:
  * fra C: hovedoppsettet, produktlisten til venstre og den store prognosegrafen;
  * fra B: produktkort, tydelige bestillingsforslag og en enkel arbeidsflyt;
  * fra A: detaljerte beregninger, salgsdata og forklaringer.

  A, B og C beholdes uendret som dokumentasjon.
* Så D i Safari og ba om to forbedringer: grafen skulle stå rett under bestillingsforslaget og tillitsmerket, og bryteren under grafen skulle få normal størrelse.
* Eksempler på styring av KI:
  * Et skript fra Claude lukket en av mine faner i Safari. Jeg bestemte at Claude bare skal åpne filer med `open -a Safari`, og ikke styre faner eller vinduer.
  * Den enorme bryteren var en feil i CSS-koden fra KI: regelen som gjør grafen like bred som panelet, traff også bryteren da den ble flyttet inn i grafpanelet. Det er samme type feil som varseltrekanten 7. november. Den ble rettet med én CSS-linje etter min tilbakemelding, og en kontrollsum viste at ingenting annet var endret.
  * Jeg ba om at grafen skulle flyttes høyere. Claude forklarte at varslene må stå over grafen fordi FR-25 krever at de er synlige uten å rulle på en skjerm på 1366 × 768, så grafen kunne bare flyttes et stykke opp.
* Claude fant at forklaringsteksten i A, B og C bruker ukenummer som FR-27 ikke tillater, og at flere tekster avviker fra PRD-en. D bruker de nøyaktige tekstene fra PRD-en.
* Godkjente D og ba Claude fullføre BMAD UX uten nye designendringer uten behov og uten subagenter. Claude skrev `DESIGN.md` og `EXPERIENCE.md` og satte dem til `final`:
  * `DESIGN.md`: farger med målt kontrast, skrift, avstander, former og komponenter.
  * `EXPERIENCE.md`: skjermkart, enkle skisser av innloggingen og samlet bestillingsoversikt (PRD §0), norske tekster for alle varsler og merknader, atferd, tilstander, regler for beregninger og forklaring, tilgjengelighet og tre brukerflyter. Én av flytene viser at en person utenfor gruppen kan forklare tillitsmerket «lav» (SM-10).
  * D ble kopiert til `mockups/`.
* Ett avvik fra mockupen: PRD-en krever en markør i grafen for hver utsolgte uke, uvanlige uke og uke med nytt nivå (FR-15–FR-17). `EXPERIENCE.md` sier derfor at grafen viser hele salgshistorikken, mens mockupen bare viser de siste 12 ukene. Spinene gjelder ved avvik.
* Kontroller:
  * BMAD sin dekningskontroll (`review-coverage.md`);
  * en gjennomgang av struktur og språk med åtte rettinger;
  * maskinelle kontroller av token-henvisninger, lenker og komponentnavn;
  * Impeccable-detektoren;
  * et søk etter personopplysninger, lokale stier og hemmeligheter i alle filene som ble committet.

  BMAD sin gjennomgang med subagenter (Reviewer Gate) ble ikke kjørt, fordi jeg ba om at subagenter ikke skulle brukes.
* Oppdaterte henvisningene i endringsloggen i PRD-en (§12) og i README-en i arkivet. `epics.md` og `.impeccable/config.json` oppdateres når den nye arkitekturen finnes.
* Committet konseptene, UX-dokumentene og beslutningsloggen (`5db2fe7`) og pushet til `design/after-prd-feedback`. Ingenting er flettet til `main`.

**Status:** UX-designet er ferdig (`final`). Neste steg er en ny arkitektur (`bmad-architecture`), som ikke er startet.

### 16. november 2026 – Beslutninger før arkitekturen

* Godkjente de fem antakelsene i UX-designet:
  * produkter uten prognose sorteres etter varenummer;
  * en bekreftelse sier «(uendret)» når en innstilling ikke endrer verdien;
  * samlet bestillingsoversikt viser «–» og «Uten prognose» for et produkt uten prognose, i samme rekkefølge som produktoversikten;
  * avrundingsnotat og faste desimaler ved eksponentiell glatting og sesongjustering;
  * årstall i ukelister.
* Bestemte at demoen skal vise effekten av uvanlige uker. Referanseeksempel E8 ble valgt, fordi det allerede står i PRD-en. Når uvanlige uker holdes utenfor, går grunnprognosen fra 41,0 til 21,3.
* Ønsket hele salgshistorikken i grafen hvis det er enkelt og innenfor PRD-en. Det er det: FR-25 sier allerede at grafen viser salgshistorikken, så PRD-en trengte ingen endring for dette.
* Tillot uke og år i PRD-en bare hvis det ikke påvirker andre krav. Kontrollen viste at bare FR-27 (tillatte tall i forklaringen) måtte endres. FR-28, SM-6, FR-15 og FR-16 virker som før, og ordlisten definerer allerede en uke med år og ukenummer.
* PRD-en ble oppdatert med `bmad-prd` i oppdateringsmodus. Endringene gjelder R-9, R-12, FR-27, FR-30, FR-35, DR-1 og ordlisten, og endringsloggen (§12) har fått fire nye rader. Statusen er fortsatt `final`.
* UX-dokumentene ble oppdatert med `bmad-ux` i oppdateringsmodus. Antakelsene er nå beslutninger med henvisning til PRD-reglene, flyt 1 bruker E8-demoen, og forklaringen kan nevne årstall. Mockupen er ikke endret.
* Filhenvisninger: `.impeccable/config.json` peker nå på de arkiverte mockupene. `epics.md` viser fortsatt til den arkiverte UX-en og arkitekturen og oppdateres etter den nye arkitekturen.
* Kontroller:
  * alle 17 faste norske tekster fra PRD-en står ordrett i UX-en;
  * de sju nye PRD-reglene stemmer med UX-en;
  * ingen antakelser står igjen;
  * YAML, token-henvisninger, lenker og JSON er gyldige;
  * det er ingen personopplysninger, lokale stier eller hemmeligheter i filene.
* Kvalitetssikring: Ett kontrollskript fra Claude meldte først «ingen funn» uten å ha lest filene, fordi skallet ikke delte opp fillisten. Claude oppdaget feilen før commit og kjørte kontrollen på nytt med riktig filliste.
* Committet og pushet til `design/after-prd-feedback`: endringene (`5373e7b`) og commit-hashen i endringsloggene (`220bd3b`). Ingenting er flettet til `main`.

**Status:** PRD-en og UX-designet er oppdatert og `final`. Neste steg er arkitekturen (`bmad-architecture`), som ikke er startet.

### 16. november 2026 – PRODUCT.md etter det nye UX-designet

* Oppdaterte `PRODUCT.md` i rotmappen etter den godkjente PRD-en og det nye UX-designet. Fila er produktkonteksten som Impeccable leser, og den beskrev fortsatt det arkiverte designet fra 6. november. Bare denne fila ble endret, og ingen nye krav eller funksjoner ble lagt til.
* Det som er nytt i fila:
  * kildene er PRD-en og de endelige `DESIGN.md` og `EXPERIENCE.md`, ikke arkivet;
  * appen kjører lokalt og som publisert versjon på Vercel med PostgreSQL, med kutt-linjen i PRD §8.1;
  * innloggingssiden er inngangen, så spørsmålet om en egen offentlig side er lukket;
  * må-, bør- og kan-ha følger PRD §8.1–8.3, også rekkefølgen på bør-ha-delene;
  * «Uten prognose», tallformat og avrunding (R-9), årstall i uker (FR-27), hele salgshistorikken i grafen og E8-demoen i «Prøv selv»;
  * språktonen fra `EXPERIENCE.md`. Farger og skrift står i `DESIGN.md` og gjentas ikke.
* Kontroller:
  * alle 18 siterte norske tekster står ordrett i PRD-en eller UX-dokumentene;
  * alle 55 krav-ID-er, seksjonene, ordlisteordene og stiene finnes;
  * listene over må-, bør- og kan-ha er like PRD §8.1–8.3;
  * Impeccable leser fila uten feil;
  * det er ingen personopplysninger, lokale stier eller hemmeligheter i endringen.
* Kvalitetssikring: Claude skrev først «för» i stedet for «for» i den faste teksten «Tallene er avrundet for visning.», og rettet det før kontrollen.
* Funn: Impeccable finner ikke den nye `DESIGN.md`, fordi den leter i rotmappen, mens fila ligger i UX-mappen. Det må løses før Impeccable brukes i byggingen.
* Committet (`e549c78`) og pushet til `design/after-prd-feedback`. Ingenting er flettet til `main`.

**Status:** `PRODUCT.md` samsvarer med PRD-en og UX-designet. Neste steg er arkitekturen (`bmad-architecture`), som ikke er startet.

### 16. november 2026 – Impeccable og DR-2 før arkitekturen

* Rettet to punkter før arkitekturen, uten å endre PRD-en eller det godkjente designet:
  1. **Impeccable fant ikke den godkjente `DESIGN.md`** og ville derfor lage et nytt visuelt design. Impeccable leter bare i rotmappen og i `docs/`, mens fila ligger i UX-mappen. Forsøk i en egen testmappe viste at `.impeccable/`-mappen ikke virker, og at Impeccable ikke har noen innstilling for stien. `docs/DESIGN.md` er nå en symbolsk lenke til den godkjente fila. Impeccable leser dermed originalen, og det finnes ingen kopi som kan bli ulik.
  2. **`PRODUCT.md` lå løst i rotmappen**, og det tillater ikke DR-2. Fila er flyttet til `docs/` med `git mv`, så historikken følger med. Rotmappen har nå bare filene `README.md`, `.gitignore` og `CLAUDE.md`.
* Kontroller:
  * `impeccable context` finner `docs/PRODUCT.md` og `docs/DESIGN.md` og ber ikke lenger om et nytt design;
  * Impeccable leste 28 986 tegn, som er den godkjente `DESIGN.md` uten det siste linjeskiftet;
  * `impeccable doctor` fant ingen avvik;
  * en ny klon av grenen ga samme resultat;
  * kontrollsummene viser at alle 38 filene i PRD- og UX-mappene er uendret;
  * innholdskontrollen av `PRODUCT.md` og personvernsøket fant ingen feil.
* Vær oppmerksom på:
  * Impeccable-kommandoer som skriver `DESIGN.md`, for eksempel `document` eller avslutningen av en bygging, vil enten skrive gjennom lenken til den godkjente fila eller erstatte lenken med en egen fil. Begge deler må godkjennes først og føres i endringsloggen til UX-en.
  * På Windows uten støtte for symbolske lenker i git blir `docs/DESIGN.md` en tekstfil med stien. Det påvirker bare Impeccable, ikke appen.
  * Story 4.1 i `epics.md` nevner `PRODUCT.md` som toppnivåfil, og README-en må forklare `docs/` (DR-2). Det rettes når `epics.md` oppdateres etter arkitekturen.
* Committet (`505d131`) og pushet til `design/after-prd-feedback`. Ingenting er flettet til `main`.

**Status:** Impeccable finner det godkjente designet, og rotmappen følger DR-2. Neste steg er arkitekturen (`bmad-architecture`), som ikke er startet.

### 16. november 2026 – Opprydding før arkitekturen

* Gikk gjennom prosjektmappa og foreslo hva som skulle beholdes, arkiveres eller slettes. Etter min beslutning ble bare trygge rettelser gjort: ingen filer er slettet, ingen grener er flettet, og historikken er ikke skrevet om. Designkonseptene A–D og all dokumentasjon er beholdt.
* Secret key (DR-2, NFR-3):
  * Ingen gren har noen gang committet `.secret_key`, databasen eller `.env`. Koden på story-grenen har ingen innebygd nøkkel.
  * `.gitignore` på denne grenen manglet `.secret_key` og `db.sqlite3`. Fila har nå samme blokk som story-grenen (PR #1), byte for byte, så den gir ingen konflikt når grenene flettes.
  * Alle DR-2-punktene for `.gitignore` er kontrollert med eksempelstier, og seed-dataene blir fortsatt versjonert.
* Rettet datoen i arkivets README. PRD-en ble sist oppdatert 16. november, og bare oppdateringen fra 15. november er i `main`.
* Prøvefletting av grenene i en isolert kopi:
  * `design/after-prd-feedback` kan flettes inn i `main` uten konflikt.
  * PR #1 (story 1.1) har allerede konflikt med `main` i `.logs/mounia-tech03/issues.md` og `docs/arbeidslogg.md`. Begge sider har lagt til oppføringer på samme sted. Det kan forebygges ved å oppdatere PR #1 med `main`, men det er en fletting og krever godkjenning.
* Kontroller:
  * Filhenvisninger: bare `epics.md` har brutte henvisninger, og den venter på arkitekturen.
  * Personvern: ingen lokale stier, brukernavn, e-postadresser, nøkler eller tokens i noen fil på noen gren eller i historikken. To database-adresser på story-grenen er falske testverdier.
  * 58 commits har en automatisk forfatter med brukernavn og maskinnavn. Det kan bare rettes ved å skrive om historikken, og det er ikke gjort.
* Committet (`d67211c`) og pushet til `design/after-prd-feedback`. Ingenting er flettet til `main`.

**Status:** De trygge rettelsene er gjort. Det som gjenstår, krever godkjenning eller arkitekturen. Neste steg er arkitekturen (`bmad-architecture`), som ikke er startet.

### 16. november 2026 – Personvern, Git-identitet og flytting av sesjonsloggene

* Kontrollerte personvern og Git-identitet, og skilte mellom tillatte navn i dokumentasjonen og personopplysninger som bryter NFR-4:
  * **Tillatt:**
    * «Mounia» som persona i PRD-en og UX-en. Det er en oppdiktet rolle, og navnet valgte jeg selv.
    * Fullt navn i medlemslisten i README.
    * GitHub-navnet «Mounia-03» i BMAD-konfigurasjonen.
    * Lærerens navn i lærerens egne commits.
  * **Gråsone:** det gamle brukernavnet i loggene, som er første del av en privat e-postadresse, sto i navnet på loggmappa og i 12 overskrifter i sesjonsloggene.
  * **Bryter NFR-4:** 61 gamle commits har fullt navn, macOS-brukernavn og maskinnavn, og flettecommiten som GitHub laget for PR #2, har skoleadressen min. Dette står bare i Git-historikken, ikke i filene.
* Satte Git-identiteten for nye commits i dette repoet: `Mounia-03` med GitHubs noreply-adresse. Claude spurte meg først, og jeg valgte navnet og adressen. Gamle commits er ikke endret. Det ville krevd force-push og gjort alle commit-hashene i PRD-en, UX-en og loggene ugyldige. De gamle identitetene skal i stedet beskrives i QA-loggen ved innlevering (NFR-4, DR-9).
* Flyttet sesjonsloggene fra `.logs/mounia-tech03/` til `.logs/mounia-03/` med `git mv`. Sesjonslogg-skillen bruker git-navnet, så nye logger havner i samme mappe som de gamle. Det gamle brukernavnet er byttet til «Mounia-03» i de 12 overskriftene.
* Kontroller:
  * alle 12 filene er omdøpt, ingen er slettet, og bare de 12 overskriftslinjene er endret;
  * `git log --follow` viser hele historikken;
  * det gamle brukernavnet finnes ikke lenger i overskriftene eller i noen annen fil.
* Prøvefletting i en isolert kopi: designgrenen kan fortsatt flettes inn i `main` uten konflikt. Flettes PR #1 etterpå, legger git loggene 991 og 992 fra story-grenen i den nye mappa, men ber om bekreftelse. Det kommer i tillegg til de to konfliktene som fantes fra før.
* Henvisningen til den gamle mappa i oppføringen om oppryddingen er beholdt. Den beskriver PR #1 mot `main`, der mappa fortsatt har det gamle navnet.
* Committet (`6245a0a`) og pushet til `design/after-prd-feedback`. Ingenting er flettet eller slettet.

**Status:** Nye commits har en identitet uten privat e-post, og sesjonsloggene ligger i én mappe. Neste steg er arkitekturen (`bmad-architecture`), som ikke er startet.

### 16. november 2026 – Arkivering av gamle epics, sprintplan og kode

* Arkiverte den gamle planen og koden før den nye arkitekturen, uten å slette noe, flette grener eller skrive om historikken:
  * `epics.md` og `sprint-status.yaml` er flyttet med `git mv` til `archive/epics-G40-lyamouri-2026-11-08/`. De bygger på den arkiverte UX-en og arkitekturen og på PRD-en før lærerens tilbakemelding, og den første milepælen i sprintplanen (11. november) er passert. Nye epics og ny sprintplan lages etter den nye arkitekturen.
  * Den gamle koden fra story 1.1 ligger ikke på designgrenen. Det er Django-skjelettet som ble bygget 10.–11. november på den arkiverte arkitekturen. Det er bevart uendret i grenen `story/1-1-project-skeleton` (PR #1) og i den nye taggen `archive/story-1-1-project-skeleton`. Der ligger også story-dokumentene, sesjonsloggene 991–992 og arbeidsloggoppføringene for 10. og 11. november.
  * Arkivets README forklarer hva som er arkivert og hvor koden ligger. Den sier også at koden ikke er grunnlag for den nye arkitekturen.
* Kontroller:
  * 404 sporede filer før og etter, de to filene er flyttet uendret, og ingen er slettet;
  * `git log --follow` viser historikken til de flyttede filene;
  * taggen har nøyaktig samme 417 filer som story-grenen, også koden og story-dokumentene;
  * ingen dokumenter som er i bruk, peker på de gamle stiene;
  * designgrenen kan fortsatt flettes inn i `main` uten konflikt.
* Fem åpne punkter fantes bare på story-grenen. Ett er løst (noreply-adressen), og de som kan gjelde den nye byggingen, er ført inn i `issues.md`.
* Kvalitetssikring: Claude skrev først i arkivets README at sprintplanens datoer var passert. Bare den første milepælen var det, og setningen er rettet.
* Committet (`8f58dfb` og `652f747`) og pushet grenen og taggen til GitHub. PR #1 og story-grenen er ikke endret.

**Status:** Den gamle planen og koden er arkivert. Neste steg er arkitekturen (`bmad-architecture`), som ikke er startet.

### 16. november 2026 – PR #1 lukket, arbeidslogg arkivert og lokale rester slettet

* Godkjente de tre forslagene fra arkiveringen:
  1. **PR #1 er lukket uten fletting.** Kommentaren sier at den gamle koden er arkivert i taggen `archive/story-1-1-project-skeleton` og ikke brukes i den nye arkitekturen. Grenen `story/1-1-project-skeleton` er beholdt.
  2. **Arbeidsloggoppføringene fra 10. og 11. november** (story 1.1 og GitHub CLI) er kopiert ordrett fra taggen til `archive/story-1-1-G40-lyamouri-2026-11-10/arbeidslogg.md`. Arkivets README viser til dem.
  3. **De gamle lokale filene er slettet etter kontroll:** `__pycache__` i fem gamle appmapper (19 `.pyc`-filer, og mappene som ble tomme), `.venv` (93 MB) og `db.sqlite3`.
* Kontroller før slettingen:
  * alle 19 `.pyc`-filene har kildekoden sin i taggen, og ingen av filene har noen gang vært committet;
  * `.venv` har de samme pakkene som `requirements.txt` i taggen og kan lages på nytt;
  * `db.sqlite3` hadde bare Djangos skjema og ingen data, og kan lages på nytt med `migrate`;
  * ingenting på denne grenen bruker `.venv` eller databasen.
* Kontroller etter slettingen: git er uendret (404 sporede filer), og BMAD-skriptene virker fortsatt uten `.venv`. `.secret_key`, `.ruff_cache`, `_bmad/render` og `.DS_Store` er beholdt, fordi de ikke var med i forslaget.
* Kvalitetssikring: én kontrollkommando fra Claude feilet, fordi macOS-versjonen av `sed` ikke godtok skrivemåten. Ingenting ble committet da, og kontrollen ble gjort på nytt med Python.
* Committet (`1a0709e`) og pushet til `design/after-prd-feedback`. Ingen grener er flettet.

**Status:** Den gamle planen og koden er arkivert, og PR #1 er lukket. Neste steg er arkitekturen (`bmad-architecture`), som ikke er startet.

### 16. november 2026 – Oppryddingen fullført

* De første delene av oppryddingen samme dag står i de fire oppføringene over. Her står bare den siste delen.
* Undersøkte de siste lokale filene og grenen `prd/teacher-feedback` før noe ble slettet:
  * `.secret_key` ble laget av `load_seed` i story 1.1, og bare den arkiverte koden bruker den. Ny kode lager en ny nøkkel automatisk (NFR-3).
  * `.ruff_cache/` og de to `.DS_Store`-filene er mellomlager og Finder-innstillinger som lages på nytt.
  * `_bmad/render/bmad-build/` er BMADs mellomlager for skillen fra story 1.1.
  * `_bmad/render/bmad-review/` hadde de eneste kopiene av to mellomutkast av PRD-en fra 15. november.
  * `prd/teacher-feedback` er flettet gjennom PR #2, og alle commitene ligger i `main`.
* Arkiverte de to PRD-utkastene før slettingen. De er flyttet uendret til `archive/prd-drafts-G40-lyamouri-2026-11-15/`, committet og pushet (`d2bfad2`). Kontrollen viste:
  * samme kontrollsum som før flyttingen, og identiske filer på GitHub;
  * at begge diffene gir nøyaktig de opprinnelige utkastene når de brukes på PRD-versjonen de bygger på.
* Slettet etter min godkjenning:
  * `.secret_key`, `.ruff_cache/` og de to `.DS_Store`-filene;
  * `_bmad/render/bmad-build/` og den tomme `bmad-review`-mappa;
  * grenen `prd/teacher-feedback`, lokalt og på GitHub. Den kan gjenopprettes fra PR #2-siden.
* Beholdt:
  * BMAD-konfigurasjonen og BMAD-mappene;
  * `.claude/settings.local.json`;
  * Impeccable-motoren og mellomlageret dens;
  * story-grenen med arkivtaggen.
* Kontroll av BMAD og Impeccable etter oppryddingen:
  * BMAD-skriptene virker, også oppsettet for `bmad-architecture`;
  * `impeccable context` finner `docs/PRODUCT.md` og den godkjente `docs/DESIGN.md` uten å be om nytt design;
  * git sporer 407 filer, og arbeidsmappa er ren;
  * GitHub har bare grenene `design/after-prd-feedback`, `main` og `story/1-1-project-skeleton`.
* Kvalitetssikring: den første slettekommandoen fra Claude stoppet før noe ble slettet, fordi sikkerhetssjekken var feil skrevet. Claude kontrollerte at alt fortsatt fantes, og kjørte kommandoen på nytt med riktig sjekk.
* Committet (`d2bfad2`) og pushet til `design/after-prd-feedback`. Ingen grener er flettet.

**Status:** Oppryddingen før arkitekturen er fullført. Disse punktene gjenstår:
* beskrive de gamle commit-identitetene i QA-loggen;
* slå på e-postinnstillingen på GitHub;
* vurdere punktene fra story 1.1 i arkitekturen.

Neste steg er arkitekturen (`bmad-architecture`), som ikke er startet.

### 17. november 2026 – QA-logg for Git-identitetene

* Undersøkte hvor QA-loggen (DR-9) skal ligge. Det fantes ingen QA-logg fra før. PRD-en lar arkitektursteget fastsette mappene (DR-2), og den arkiverte arkitekturen la QA-loggen i `docs/` sammen med de andre prosessdokumentene.
* Opprettet `docs/qa-logg.md` som eneste nye fil. Den første oppføringen beskriver de gamle Git-forfatteridentitetene og hvorfor commit-historikken er bevart (NFR-4). Detaljene står bare i QA-loggen.
* Kontroll: fila har ingen adresser, brukernavn eller maskinnavn. Alle krav-ID-er, stier, taggen og commitene den viser til, finnes.
* Committet (`99796e5`) og pushet til `design/after-prd-feedback`.

**Status:** QA-loggen har sin første oppføring, og den nye arkitekturen må bekrefte plasseringen. Neste steg er arkitekturen (`bmad-architecture`), som ikke er startet.

### 17. november 2026 – Ny arkitektur med PostgreSQL

* Startet `bmad-architecture` på designgrenen. Grunnlaget var den godkjente PRD-en, UX-designet og lærerens `technology.md`. Claude leste også `issues.md` og den arkiverte arkitekturen, men gjenbrukte den ikke ukritisk. Flere deler av den var utdatert:
  * skrifttypen Albert Sans;
  * grafbiblioteket Chart.js;
  * den gamle tallkontrollen i forklaringen.

  I tillegg la den nettverkskode i en modul som den selv forbød nettverkskode i.
* Godkjente anbefalingene P1–P10:
  * Django 5.2 LTS med en ren beregningskjerne;
  * uv og pytest;
  * grafen som SVG laget på serveren;
  * Neon for publisering og GitHub Actions for testene;
  * koden i `src/`;
  * regnearket som eneste fasit;
  * PostgreSQL lokalt med Docker Compose.

  P6, om migrering og seed-data i byggesteget på Vercel, ble godkjent med et forbehold.
* Eksempler på styring av KI:
  * Claude foreslo først SQLite lokalt og PostgreSQL bare på Vercel, slik PRD-en sa. Jeg bestemte at PostgreSQL er et krav i begge kjøremodusene, fordi det er mer langsiktig. Claude skulle undersøke konsekvensene for PRD-en før noe ble endret.
  * Jeg godkjente automatisk migrering og seed-data på Vercel bare med et forbehold: ingenting skal slette eller overskrive brukerdata automatisk. Derfor ble arkitekturen og PRD-en (DR-4 og DR-10) endret:
    * byggesteget migrerer bare når endringene bare legger til;
    * `load_seed` laster bare inn i en tom database;
    * bare en tilbakestilling som brukeren bekrefter, sletter data.
  * Jeg ville ha Docker-løsningen bekreftet før godkjenningen. Claude skilte mellom det som var dokumentert, målt og ikke testet. Claude fant også at porten 54320 kan være reservert på Windows, så porten ble endret til 15432.
* Installerte Docker Desktop 4.99.0 fra Dockers offisielle kilde etter godkjenning. Claude kontrollerte signaturen og notariseringen før installasjonen.
* Testet PostgreSQL 18.7 med en midlertidig `compose.yaml` utenfor prosjektet. Resultatet står i `docs/qa-logg.md`. Oppstart uten nett og oppsett på Windows er ikke testet.
* Kvalitetssikring: Claude prøvde å teste PostgreSQL fra en Python-pakke uten Docker. Tillatelsessystemet stoppet det, og Claude prøvde ikke å omgå det.
* Oppdaterte dokumentene:
  * PRD-en: FR-4, NFR-1–3, NFR-9, DR-1, DR-2, DR-4, DR-10, SM-2, SM-5 og §10, med tre nye rader i §12;
  * addendum §2;
  * `EXPERIENCE.md`, med feilsidene og en rad i endringsloggen;
  * én linje i `DESIGN.md`;
  * `docs/PRODUCT.md`;
  * arkivets README, der tre utsagn var blitt utdatert. Det ble oppdaget i sluttkontrollen før commit.
* Claude skrev arkitekturspinen med 17 beslutninger (AD-1–AD-17) og et kort notat til læreren om hvordan `technology.md` er tilpasset.
* Kontroll: Claude gjorde gjennomgangen selv, uten subagenter, slik jeg ba om. Kontrollskriptet fant ingen feil, og 12 hull og mangler i spinen ble lukket.
* Sluttkontroll før commit: Claude viste de åpne punktene og endringene i DR-4 og DR-10. Claude kontrollerte også samsvaret og personvernet i de 14 filene og fant ingen private opplysninger.
* Godkjente arkitekturen og dokumentendringene. Committet de 14 kontrollerte filene (`1441c40`) og commit-hashen i endringsloggene (`c76d6cd`), og pushet til `design/after-prd-feedback`. Ingenting er flettet til `main`.

**Status:** Arkitekturspinen er `final` og committet. Neste steg er nye epics og stories (`bmad-create-epics-and-stories`), som ikke er startet.

### 18. november 2026 – Nye epics og stories og kontroll mot sensorveiledningen

* Kjørte `bmad-create-epics-and-stories` på designgrenen. Grunnlaget var PRD-en med addendumet og lærerens tilbakemelding, arkitekturspinen med teknologinotatet, `DESIGN.md`, `EXPERIENCE.md` og `issues.md`. Jeg godkjente hvert steg og hver epic med presiseringer.
* Resultatet er `epics.md` med status `draft`: 8 epics og 39 stories (28 må-ha, 6 bør-ha og 5 kan-ha), og avklaringene D-1 til D-8. Arkitekturspinen, `EXPERIENCE.md` og `DESIGN.md` ble justert der storyene og gjennomgangen krevde det.
* Viktigste beslutninger:
  * publiseringen på Vercel er story 1.9, rett etter story 1.8 og før epic 2, slik at sensor får en fungerende nettside; kutt-linjen er bare reserven;
  * Windows- og offline-testen er story 1.3 på jobb-PC-en, og ingen av dem blokkerer annen utvikling;
  * story 4.1–4.3 kommer før bør-ha, og story 4.4 sist;
  * forventede resultater hardkodes aldri i tester eller beregningskode;
  * hver bør-ha-story kan bygges alene, og justerte mengder endrer aldri prognosene eller R-12-sorteringen;
  * språkmodellen er valgfri og lokal, og NFR-8 er uendret (D-7).
* BMAD Review, med linsene adversarial og edge case i hovedtråden uten subagenter, fant 29 feil og mangler (A1–A14 og E1–E15) i `epics.md`, arkitekturspinen og `EXPERIENCE.md`. Jeg godkjente at alle ble rettet.
* Kontrollerte planen mot hele sensorveiledningen for del 1, som jeg limte inn. Kontrollen fant åtte mangler som kunne påvirke karakteren. Seks av dem ble lagt inn i `epics.md`, uten nye stories eller funksjoner:
  * en rutine for å eksportere relevante Claude Code-økter per story med `/export`, med personvernsjekk, og for å føre KI-feil og rettelser i KI-styringsloggen og QA-loggen; planleggingsfasen dokumenteres fra arbeidsloggen, memloggene og sesjonsloggene, uten rekonstruerte prompts;
  * `issues.md` er prosjektets oversikt over feil og åpne punkter, og README-en skal lenke til den og forklare bruken;
  * hver ferdige story gjennomgås med BMAD Code Review, og funn, beslutninger og rettelser dokumenteres i pull requesten med commits; ingen ekstra person kreves (D-8);
  * README-en skal ha den publiserte adressen øverst, programmene med versjoner, installasjonen, testkommandoene og forventet oppsettstid med Docker;
  * README-en skal forklare avgrensningen til modul 4.1 med lenke til Product Brief og lærerens tilbakemelding;
  * README-en skal vise hvilke skjermstørrelser og nettlesere som faktisk er testet.

  Punkt 2, at planarbeidet ikke er flettet inn i `main`, venter på at jeg godkjenner commit. Punkt 5, commits spredt over tid, dekkes av regelen om små commits som pushes underveis.
* Bestemte at nettsiden også skal fungere på mobil og iPad. Claude vurderte først NFR-6, PRD-en, UX og arkitekturen uten å endre noe. Deretter ble NFR-6 i PRD-en, `EXPERIENCE.md`, `DESIGN.md` og `epics.md` oppdatert:
  * minste bredde 320 px, uten sidelengs rulling;
  * én kolonne fra 900 px og nedover, med produktet øverst og produktlisten under;
  * grafen og brede tabeller ruller i egen ramme, og utregningslinjene brytes mellom leddene;
  * trykkflater på minst 44 × 44 px og 16 px tekst i skjemafelt på berøringsskjerm;
  * iPhone 13 testes på ekte telefon på den publiserte adressen, mens iPad og Android testes i nettleserens responsive visning, og de to typene test føres hver for seg.

  Arkitekturen er uendret.
* Eksempler på styring av KI:
  * Claude foreslo 15 stories i epic 2. Jeg ba om å slå sammen tre par for å få færre pull requests, og om å beholde alle akseptansekriteriene og testene.
  * Jeg ba Claude kontrollere unntaket fra NFR-8 mot PRD-en og addendumet før kravet eventuelt ble endret. NFR-8 ble beholdt uendret.
  * Claude vurderte først GitHub Issues (A5) ut fra sammendraget av sensorveiledningen. Etter at jeg limte inn hele sensorveiledningen, ble merknaden rettet: den godtar «issues eller tilsvarende».
  * Claude foreslo å lenke til «lærerens godkjenning av avgrensningen». Jeg ba om at ingenting skulle påstås godkjent uten dokumentasjon. Kontrollen viste at lærerens tilbakemelding fra 6. oktober er en vurdering («Avgrensningen er klok»), og at godkjenningen 14. oktober var min egen godkjenning av briefen.
  * Claude anbefalte at README-en skulle si at appen bare er laget for PC. Jeg bestemte i stedet at nettsiden også skal fungere på mobil og iPad.
* Sluttkontroll før commit:
  * alle 39 stories er beholdt, og alle krav er dekket av minst én story;
  * de 29 rettingene står fortsatt;
  * henvisningene, tabellene og mobilkravene stemmer i de fire dokumentene;
  * `lint_spine.py` fant 0 feil, og personvernskanningen fant ingenting.

  Kontrollen fant to avvik: teststørrelsen 1366 × 768 i `EXPERIENCE.md`, og NFR-2 i «Also covers» for epic 2. Jeg godkjente forslagene:
  * PC-størrelsen testes i nettlesere på PC;
  * NFR-2 er lagt til i story 2.6;
  * NFR-6 og UX-DR7 er lagt til i «Also covers» for epic 1, 3 og 4.

  `issues.md` er oppdatert med de åpne punktene.
* Godkjente de åtte filene etter sluttkontrollen. Claude kontrollerte filene som ble staget, og personvernskanningen av linjene som ble lagt til, fant bare to falske treff. Committet de åtte filene (`9dee8b1`) på `design/after-prd-feedback`. Fylte deretter inn commit-hashen i endringsloggene i `epics.md`, PRD-en, arkitekturspinen og `EXPERIENCE.md` i en egen commit (`7d7c970`).
* Godkjente `epics.md` som `final`. Status og innledningen til endringsloggen ble oppdatert, sammen med arbeidsloggen, sesjonsloggen og `issues.md`, i en egen liten commit (`cfdefff`).
* Godkjente push. Claude kontrollerte remoten, forfatterne og linjene som ble pushet, og personvernskanningen fant 0 treff. Pushet `design/after-prd-feedback` med `9dee8b1`, `7d7c970` og `cfdefff` til GitHub, som har samme commit som lokalt.
* Opprettet PR #3 mot `main`:
  * den hadde 43 commits og 65 filer, og kunne flettes uten konflikter;
  * den har ingen automatiske tester, fordi GitHub Actions først kommer i story 1.2;
  * 18 eldre commits har den gamle Git-identiteten, og flettingen tok dem med inn i `main` (QA-loggen, NFR-4).
* Loggene med pushen og PR #3 ble committet (`22e32d9`) og pushet til samme gren. PR #3 fikk dermed 44 commits og kunne fortsatt flettes uten konflikter.
* Godkjente flettingen av PR #3. Claude flettet lokalt med «Create a merge commit» (`git merge --no-ff`), uten squash eller rebase, og med noreply-adressen som forfatter:
  * merge-commiten `8f0bb14` har den gamle `main` (`87d9abc`) og PR-hodet (`22e32d9`) som foreldre;
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * etter pushen av `main` viser GitHub PR #3 som flettet 18. november kl. 22.12, med `8f0bb14` som merge-commit;
  * grenen `design/after-prd-feedback` er beholdt.

**Status:** Planarbeidet er flettet inn i `main` (`8f0bb14`), og `epics.md` er `final`. Neste steg er sprintplanlegging (`bmad-sprint-planning`).

### 19. november 2026 – Publisering tatt ut av v1

* Godkjente flettingen av PR #4, som inneholdt loggene for flettingen av PR #3. Claude flettet lokalt med «Create a merge commit» og noreply-adressen (`fd422d0`) og pushet `main`.
* Læreren avklarte på Canvas 19. november 2026 at publisering ikke er obligatorisk. Applikasjonen kan kjøres lokalt, men README.md må forklare hvordan den startes og hvilke API-nøkler som trengs. Beskjeden er gjengitt med egne ord, uten personopplysninger og ikke som ordrett sitat, i `_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/avklaring-publisering-2026-11-19.md`.
* Claude undersøkte, uten å endre filer, hvilke krav, stories og dokumenter som ble berørt. Publiseringen var nevnt i ni filer, mest i `epics.md`, arkitekturspinen og PRD-en. NFR-1, SM-2 og FR-28 sa allerede at ingen API-nøkler trengs, men ingen story krevde at README-en sier det rett ut.
* Godkjente anbefalingen:
  * Vercel og Neon tas ut av v1, og story 1.9 fjernes, så epic 1 har 8 stories og planen 38;
  * Prognose har bare lokal kjøremodus, og testen på ekte iPhone 13 gjøres over det lokale nettverket med den valgfrie variabelen `PROGNOSE_LAN_HOST`, første gang i story 1.8;
  * README-en skal øverst forklare hvordan Prognose startes lokalt, og ha en egen del «Nøkler og hemmeligheter» om at ingen API-nøkler, betalte tjenester eller kontoer trengs.
* Oppdaterte PRD-en, addendumet, arkitekturspinen, teknologinotatet, `EXPERIENCE.md`, `docs/PRODUCT.md`, `epics.md` og `issues.md`, med rader i endringsloggene:
  * DR-10, SM-9, AD-16 og D-1 står igjen som historikk, merket som ikke i v1;
  * alle dokumentene er fortsatt `final`;
  * i `docs/PRODUCT.md` ble også linja om miljøet rettet, fordi den fortsatt sa at appen bare er for PC.
* Kontroll:
  * 38 stories, og alle krav er dekket, unntatt SM-9, som ikke er i v1;
  * rettingene fra BMAD Review står, unntatt A14, som gjaldt tilbakestillingen av den publiserte databasen i story 1.9;
  * «Also covers» stemmer for alle epicene, `lint_spine.py` fant 0 feil, og personvernskanningen fant ingenting.
* Godkjente dokumentendringene og de to små tilleggene: README-en kan beskrive mobiltesten over lokalt nett som et valgfritt steg, og linja om miljøet i `docs/PRODUCT.md` er rettet. Endringene committes samlet på en egen gren og sendes som pull request mot `main`, som først flettes når jeg godkjenner det.

**Status:** Publiseringen er tatt ut av v1, og planleggingsdokumentene er oppdatert. Neste steg er å flette pull requesten når jeg godkjenner den, og deretter sprintplanlegging (`bmad-sprint-planning`).

### 19. november 2026 – Implementation Readiness og sprintplan

* PR #5 er flettet inn i `main` med merge-commiten `5445a2f`, og GitHub viser den som flettet 19. november kl. 19.23.
* Kjørte `bmad-help`. Planleggingen er ferdig, og neste påkrevde steg var sprintplanlegging.
* Kjørte kontrollen av Implementation Readiness i `bmad-sprint-planning`. Claude endret ingen filer under kontrollen, og resultatet ble CONCERNS:
  * alle 37 FR og alle NFR, AG, DR, SM og UX-DR er dekket av minst én story, unntatt SM-9, som ikke er med i v1, og ingen story avhenger av en senere story;
  * milepælene manglet et sted å stå, fordi `sprint-status.yaml` bare har statuser;
  * det sto igjen tekst fra publiseringen i `epics.md` og addendumet, blant annet AD-16 i story 5.1 og 8.2;
  * arkitekturspinen sa både `uv sync` og `uv sync --locked`;
  * story 1.8 bruker `forecasting/display.py` før story 2.3 lager den.
* Godkjente sprintplanen med milepælene M0–M6, testdatoer, rekkefølge og reserverekkefølge:
  * innleveringsfristen er 8. desember 2026 kl. 23.59, ikke 1. desember;
  * jeg jobber 5–6 timer hver dag, også i helgene;
  * Windows-PC-en er tilgjengelig 25. november og 7. desember;
  * SM-10 gjennomføres 3.–4. desember, etter at SM-3 har bestått, uten unntak fra PRD-en;
  * alle må-ha-stories prioriteres, reserverekkefølgen gjelder ved forsinkelse, og story 4.4 kommer sist;
  * rettinger etter sluttkontrollen 7. desember gir en ny endelig versjon, som kontrolleres på nytt.
* Claude laget `sprint-plan.md`, og med sprintskriptet `sprint-status.yaml` med 8 epics og 38 stories, i `_bmad-output/implementation-artifacts/`.
* Claude førte den nye fristen inn i PRD-en, `epics.md`, addendumet og teknologinotatet, og rettet funnene fra kontrollen, med rader i endringsloggene. AD-15 ble kontrollert som riktig henvisning i story 5.1 og 8.2.
* Kontroll:
  * `lint_spine.py` fant 0 feil, og `sprint_plan.py validate` godkjente `sprint-status.yaml`;
  * kontrollskriptet viste samme dekning som før, og personvernskanningen av de nye linjene fant ingenting;
  * addendum §2 sa fortsatt at versjonene skal kontrolleres på nytt innen 2026-12-01. Etter min godkjenning ble datoen rettet til 2026-12-08, og PRD §12 nevner rettingen. Kontrollene ble kjørt på nytt uten funn.
* Godkjente commit, push og pull request mot `main` fra grenen `plan/sprint-planning`, uten fletting. Endringene er committet i `67694f7` og sendt som [PR #6](https://github.com/IBE160-2026/G40-lyamouri/pull/6). Commit-hashen og PR-nummeret er ført inn i endringsloggene i en egen commit.
* Godkjente flettingen av PR #6. Claude flettet lokalt med «Create a merge commit» (`git merge --no-ff`), uten squash eller rebase, og med noreply-adressen som forfatter:
  * merge-commiten `41fe0cf` har den gamle `main` (`5445a2f`) og PR-hodet (`03c3630`) som foreldre;
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * etter pushen av `main` viser GitHub PR #6 som flettet 19. november kl. 21.23, med `41fe0cf` som merge-commit;
  * lokal `main` og GitHub ble synkronisert og sto på samme commit, og arbeidskopien var ren;
  * grenen `plan/sprint-planning` er beholdt.

**Status:** Sprintplanen er flettet inn i `main` (`41fe0cf`), og M0 i sprintplanen er nådd. Neste steg er story 1.1 med `bmad-build`.

### 20. november 2026 – Story 1.1 del A: lokal oppstart

* Startet story 1.1 med `bmad-build` på grenen `story/1-1-start-prognose-locally`, laget fra `main` (`ae7b72c`), etter sprintplanen og arkitekturspinen. Godkjente subagenter for hele kjøringen, og at storyen deles i del A, den lokale oppstarten, og del B, prosessdokumentene fra planleggingsfasen, med én pull request for begge.
* Godkjente spesifikasjonen for del A. Claude bygde skjelettet med en implementeringsagent: Django 5.2.19 i `src/` med `web.Company` i første migrering, PostgreSQL 18.7 i `compose.yaml` på 127.0.0.1 uten passord, innstillinger fra miljøvariabler og en valgfri `.env`, `load_seed` som lager `.secret_key`, siden `/`, testene og Ruff, og oppsettet i README og `.env.example`.
* Tre KI-granskere gikk gjennom del A og fant 35 funn: 20 ble rettet, 2 utsatt og 13 avvist med begrunnelse i spesifikasjonen. Feilene i KI-generert kode og tekst står i `docs/qa-logg.md`.
* Kontroll: 75 tester og Ruff passerte, og de fem kommandoene i README virket tre ganger fra en ren kopi, på 7,2–7,8 sekunder.
* Godkjente commit og push av del A (`25e04ea`, `93c9147` og `258dccd`) og sesjonsloggen (`d8674ad`).
* Testet `/` i responsiv visning i Safari ved 320 px, 390 × 844 og 820 × 1180, uten avkuttet tekst eller sidelengs rulling. Resultatet ble ført i QA-loggen 21. november.
* Eksporterte økten med `/export`, og Claude maskerte stier og brukernavn i fila.

**Status:** Del A er pushet. Del B, klonetesten fra GitHub og BMAD Code Review gjenstår før flettingen.

### 21. november 2026 – Story 1.1 del B, D-9 og BMAD Code Review

* Claude bygde del B med `bmad-build`: `docs/statustabell.md`, `docs/ki-styringslogg.md` med 26 tilfeller fra planleggingsfasen, og feilene fra planleggingsfasen i `docs/qa-logg.md`. Tre KI-granskere fant 20 funn, og alle ble rettet. Godkjente commit og push (`d2b887d`, `79c9154`, `c8da9ff`, `477a687` og `3edf54b`).
* Godkjente klonetesten: grenen ble klonet fra GitHub, og de fem kommandoene i README virket uten feil på 7,1 sekunder (`936f364`).
* Gjentok Safari-sjekken etter del B ved 320 × 844, 390 × 844 og 820 × 1180, uten avkuttet tekst eller sidelengs rulling (`2791949`).
* Claude fant at reglene krevde CI før flettingen, mens CI først bygges i story 1.2. Godkjente unntaket D-9: story 1.1 flettes når testene og Ruff passerer lokalt på grenens siste commit (`fa237e7` og `5268fe0`).
* Opprettet PR #8 og kjørte `bmad-code-review` med fire KI-granskere på hele grenen:
  * 34 funn: 21 ble rettet, 2 utsatt og 11 avvist, og funn som var vurdert i del A eller del B, beholdt vurderingen sin;
  * avgjorde selv at `.gitignore` skal ha en test, at en test som ikke kontrollerer noen FR, nevner NFR-, DR- eller AD-ID-ene sine (D-10), og at README og `.env.example` skal advare mot en eksportert `DATABASE_URL`;
  * rettingene ligger i `e36043a`, `bcd8223` og `c2a70a6`, og funnene med beslutningene står i kommentaren i PR #8.
* Kontroll: `uv run pytest` med 82 tester, `uv run ruff check` og `uv run ruff format --check` passerte i en ny klone av `c2a70a6` fra GitHub (`5ba7016`). De passerte på nytt i en ny klone av grenens siste commit, `9c8a5dd`, og resultatet står i PR #8.
* Story 1.1 står som `done` i `sprint-status.yaml`. Eksporterte hele økten på nytt, og Claude maskerte den (`77f1960`). Sesjonsloggen og `issues.md` er oppdatert (`b689ad2`).
* Godkjente at arbeidsloggen fikk oppføringene for 20. og 21. november, som manglet (`9c8a5dd`).
* Godkjente flettingen av PR #8. Claude flettet lokalt med «Create a merge commit» (`git merge --no-ff`), uten squash eller rebase, og med noreply-adressen som forfatter:
  * merge-commiten `e8b82c0` har den gamle `main` (`ae7b72c`) og PR-hodet (`9c8a5dd`) som foreldre;
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * etter pushen av `main` viser GitHub PR #8 som flettet 21. november kl. 19.32, med `e8b82c0` som merge-commit;
  * lokal `main` og GitHub ble synkronisert og sto på samme commit, og arbeidskopien var ren;
  * grenen `story/1-1-start-prognose-locally` er beholdt.

**Status:** Story 1.1 er flettet inn i `main` (`e8b82c0`). Neste steg er story 1.2, som ikke er startet.

### 21.–22. november 2026 – Story 1.2: CI for hver pull request

* Startet story 1.2 med `bmad-build` på grenen `story/1-2-check-every-pull-request`, laget fra `main` (`374db81`). Godkjente subagenter bare der reglene krever det: én til å kompilere epic-1-konteksten på nytt med D-9 og D-10, og fire i BMAD Code Review.
* Godkjente spesifikasjonen og bestemte at den første grønne kjøringen er organisasjonssjekken (D-1), fordi API-et for reglene for Actions krever admin-rettigheter i IBE160-2026.
* Claude bygde `.github/workflows/ci.yml`, importtesten for AD-1, compose-testen for VG-4 og en test av workflowen, og gjenbrukte `makemigrations --check` fra story 1.1. Reviewen i `bmad-build` ga 11 funn: 4 ble rettet og 7 avvist. Tre mutasjoner viste at testene feiler når de skal.
* Godkjente commit, push og PR #10 (`668808b` og `b2dd344`). Tokenet i nøkkelringen manglet `workflow`-rettigheten, og `gh auth refresh` lyktes ikke. Jeg laget derfor en SSH-nøkkel og registrerte den på GitHub, og grenen ble pushet via SSH.
* Den første CI-kjøringen passerte på Linux på 36 sekunder, med 99 tester, også de 82 fra story 1.1 (D-9).
* Kjørte BMAD Code Review med fire KI-granskere: 34 funn, 31 rettet i 12 rettinger og 3 avvist. Bestemte at importtesten også avviser database- og nettverksmodulene i standardbiblioteket, og at hver push til `main` får sin egen kjøring. Rettingene ligger i `e24727e` og `5297ed0`, og den andre CI-kjøringen passerte med 103 tester.
* Eksporterte økten med `/export`. Claude maskerte den og fjernet delen som allerede står i eksporten for story 1.1. Sesjonsloggen, `issues.md` og sprintstatusen er oppdatert.
* Godkjente commit og push av eksporten, sesjonsloggen og arbeidsloggen (`147a6c8`, `86a5db9` og `e864d02`). CI-kjøring nr. 3 på `e864d02` passerte med 103 tester, og kommentaren med alle 34 funnene ble lagt inn i PR #10.
* Godkjente flettingen av PR #10. Claude flettet lokalt med «Create a merge commit» (`git merge --no-ff`), uten squash eller rebase, og med noreply-adressen som forfatter:
  * merge-commiten `674c8fd` har den gamle `main` (`374db81`) og PR-hodet (`e864d02`) som foreldre;
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet via SSH, fordi `ci.yml` kom inn i `main`, og GitHub viser PR #10 som flettet 22. november kl. 00.48, med `674c8fd` som merge-commit;
  * CI-kjøring nr. 4, den første på `main`, passerte med 103 tester;
  * lokal `main` og GitHub ble synkronisert og sto på samme commit, og arbeidskopien var ren;
  * grenen `story/1-2-check-every-pull-request` er beholdt.

**Status:** Story 1.2 er flettet inn i `main` (`674c8fd`), og CI sjekker nå hver pull request. Neste story følger rekkefølgen i sprintplanen, og story 1.3 er ikke startet.

### 22. november 2026 – Story 1.3: oppsettet på Windows og uten nett

* Startet story 1.3 med `bmad-build` på grenen `story/1-3-windows-and-offline-setup`, laget fra `main` (`850250d`). Storyen fulgte den korte «oneshot»-ruten, og ingen subagent trengtes, fordi epic-1-konteksten var gyldig.
* Planen var Windows-testen på jobb-PC-en 25. november, fordi PC-en bare er tilgjengelig da og 7. desember.
* Kjørte testen uten nett på macOS i Terminal med et skript som Claude skrev, og slo selv nettet av og på. Databasen var klar etter 5 sekunder, og Prognose svarte etter 1 sekund. Docker Desktop var trolig ikke helt avsluttet.
* Testen viste at Terminal ikke fant `docker`, fordi verktøyene lå i `~/.docker/bin`. Claude rettet README. Godkjente commit og push av rettingen, testen og loggene (`3363596`, `683e13f`, `5f0f8c3` og `f772c42`).
* Fant ut at ingenting kan installeres på jobb-PC-en, og gruppen har ingen annen Windows x64-PC. Valgte å føre begrensningen i QA-loggen, README og statustabellen (D-3) og å la GitHub Actions teste oppsettet uten Docker på en Windows-maskin. Den ferdige nettsiden testes i en nettleser på Windows i story 4.4.
* Claude skrev `.github/workflows/windows-setup.yml`. Den første kjøringen passerte på 40 sekunder og viste at alle lokale brukere kunne lese `.secret_key` i arbeidsmappa, så README råder den som deler PC-en, til å klone i brukermappa. Godkjente commit, push og PR #12 med workflowen og resultatet (`0eaea95` og `739d3bd`).
* Kjørte BMAD Code Review med fire KI-granskere: 46 funn, samlet i 24 punkter. Bestemte at testen uten nett på macOS kjøres på nytt med Docker Desktop helt avsluttet, og at Windows-testen også kjører når koden endres. 19 punkter ble rettet, 1 utsatt og 2 avvist. Rettingene i workflowen, testene og README ligger i `fedaef2`, og Windows-kjøring nr. 3 passerte på den.
* Kjørte testen uten nett på macOS på nytt med et nytt skript. Et nytt Terminal-vindu fant `docker`, og med Docker Desktop helt avsluttet og nettet av startet Docker Desktop på 6 sekunder. Databasen var klar etter 4 sekunder, og Prognose svarte etter 2 sekunder.
* Godkjente commit og push av rettingene og resultatene (`edc48af`). CI-kjøring nr. 10 og Windows-testen nr. 4 passerte, og kommentaren med alle 24 punktene ble lagt inn i PR #12.
* Eksporterte økten med `/export`. Claude maskerte den og beholdt bare delen etter eksporten for story 1.2. Sesjonsloggen og `issues.md` er oppdatert.
* Godkjente commit og push av eksporten, sesjonsloggen og arbeidsloggen (`7c81a15`, `ace8f5b` og `68603a5`). CI-kjøring nr. 11 og Windows-testen nr. 5 på `68603a5` passerte.
* Godkjente flettingen av PR #12. Claude flettet lokalt med «Create a merge commit» (`git merge --no-ff`), uten squash eller rebase, og med noreply-adressen som forfatter:
  * merge-commiten `36e4035` har den gamle `main` (`850250d`) og PR-hodet (`68603a5`) som foreldre;
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet via SSH, fordi `windows-setup.yml` kom inn i `main`, og GitHub viser PR #12 som flettet 22. november kl. 15.33, med `36e4035` som merge-commit;
  * CI-kjøring nr. 12 på `main` passerte med 104 tester;
  * lokal `main` og GitHub ble synkronisert og sto på samme commit, og arbeidskopien var ren;
  * grenen `story/1-3-windows-and-offline-setup` er beholdt.

**Status:** Story 1.3 er flettet inn i `main` (`36e4035`). Oppsettet på Windows er bare testet uten Docker, og de åpne punktene står i `issues.md`. Neste story følger rekkefølgen i sprintplanen, og story 1.4 er ikke startet.

### 22. november 2026 – Story 1.4: app-skall og norske feilsider

* Startet story 1.4 med `bmad-build` på grenen `story/1-4-app-shell-and-error-pages`, laget fra `main` (`dc7673e`). Epic-1-konteksten var formelt utdatert etter en endring i spinen i story 1.3, men endringen gjaldt bare Windows-testen, så jeg valgte å bruke konteksten som den var. Godkjente subagenter bare til gjennomgangene.
* Godkjente spesifikasjonen, også størrelsen på om lag 2 400 tokens, som er over den anbefalte grensen på 1 600.
* Claude fant at AD-12 ikke kan bygges slik regelen vanligvis leses: Django gjør om et unntak til et svar i laget der det oppstår, så den ytterste mellomvaren ser bare svaret. Løsningen er et signal som merker forespørselen, og kravet og spinen er uendret ([tilfelle 31](ki-styringslogg.md#31-503-siden-og-den-ytterste-mellomvaren-22-november-2026)).
* Claude bygde stilarket med alle tokenene fra `DESIGN.md`, basismalen med toppfeltet, de norske feilsidene, mellomvaren for 503 og 405, loggingen til konsollen og 26 nye tester. Testene leser tokenene fra `DESIGN.md` og tekstene fra meldingskatalogen i `EXPERIENCE.md`. Åtte mutasjoner viste at testene feiler når de skal.
* `curl` mot runserver viste at 405-siden ble sendt med `Content-Length: 0`, så nettleseren ville vist en blank side. Claude rettet mellomvaren og la til en sjekk i testene.
* Reviewen i `bmad-build` (Blind Hunter) ga 10 funn: 2 ble rettet og 8 avvist. Jeg valgte å beholde berøringsreglene for skjermer der berøring er hovedinngangen (`pointer: coarse`).
* Sjekket `/` og `/finnes-ikke/` i den responsive visningen i Safari ved 320 px, 390 × 844 og 820 × 1180, uten avkuttet tekst, overlapp eller sidelengs rulling.
* Godkjente commit, push og PR #14 (`9ae95fc` og `f3a10dd`). CI-kjøring nr. 15 og Windows-testen nr. 6 passerte på `f3a10dd`.
* Kjørte BMAD Code Review med fire KI-granskere. Bruksgrensen stoppet alle fire én gang, og de fortsatte fra arbeidet som var lagret da grensen var tilbakestilt. De fant 35 funn: 23 ble rettet i 15 punkter, 2 utsatt og 9 avvist. Den viktigste rettingen gjør at 503-siden også er HTML med DEBUG på, og resten strammer inn testene og dokumentene. Seks nye mutasjoner viste at rettingene virker, og 132 tester og Ruff passerte.
* Bestemte å sjekke fokusringen for hånd. Den blå ringen rundt lenken på `/finnes-ikke/` var i orden, og versjonene var Safari 18.6 og macOS 15.6.
* Godkjente commit og push av rettingene (`5063f67`) og dokumentene (`b37c3b3`), og kommentaren med alle funnene i PR #14. CI-kjøring nr. 16 og Windows-testen nr. 7 passerte på `b37c3b3`.
* Eksporterte økten med `/export`. Claude maskerte den: 27 stier til prosjektmappa ble `<repo>`, og 1 sti til den midlertidige mappa ble `<tmp>`. Sesjonsloggen og sju nye åpne punkter i `issues.md` er ført, og story 1.4 står som `done` i sprintstatusen.

* Godkjente commit og push av eksporten, sesjonsloggen og dokumentene (`a5b82cd`, `fde748f` og `990ee9d`). CI-kjøring nr. 17 og Windows-testen nr. 8 på `990ee9d` passerte.
* Godkjente flettingen av PR #14. Claude flettet lokalt med «Create a merge commit» (`git merge --no-ff`), uten squash eller rebase, og med noreply-adressen som forfatter:
  * merge-commiten `c5bd9cc` har den gamle `main` (`dc7673e`) og PR-hodet (`990ee9d`) som foreldre;
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet over HTTPS, fordi ingen workflow-filer var endret, og GitHub viser PR #14 som flettet 22. november kl. 19.57, med `c5bd9cc` som merge-commit;
  * CI-kjøring nr. 18 på `main` passerte;
  * lokal `main` og GitHub ble synkronisert og sto på samme commit, og arbeidskopien var ren;
  * grenen `story/1-4-app-shell-and-error-pages` er beholdt.

**Status:** Story 1.4 er flettet inn i `main` (`c5bd9cc`), og de åpne punktene står i `issues.md`. Neste story følger rekkefølgen i sprintplanen, og story 1.5 er ikke startet.

### 22.–23. november 2026 – Story 1.5: referanseregnearket som fasit

* Startet story 1.5 med `bmad-build` på grenen `story/1-5-reference-spreadsheet-as-the-answer-key`, laget fra `main` (`da87fd7`). Epic-1-konteksten var formelt utdatert av samme grunn som i story 1.4, så Claude brukte den som den var. Subagenter brukes bare til gjennomgangene.
* Bestemte at E30 står som i PRD-en, at regnearket fører «lav», og at spørsmålet om et eksempel som viser hvordan varselet om sesongmønster påvirker tillitsmerket, flyttes til story 5.2 ([tilfelle 33](ki-styringslogg.md#33-e30-og-tillitsmerket-22-november-2026)). Godkjente spesifikasjonen, også størrelsen på om lag 2 700 tokens.
* Claude lagde `reference/reference-examples.xlsx` med 52 tilfeller, 11 regeltestprodukter, kontrollarket `checks` og `check_log`. Tilfellene er E1–E30 fra PRD §5.7, med én rad per variant, og de fire FR-21-variantene. Claude dokumenterte arkene og notasjonen i `reference/README.md`. Verdiene fra PRD §5.7 er ført med samme presisjon, og FR-21-variantene og regeltestproduktene er regnet ut for hånd.
* Claude regnet ut hvert tilfelle på nytt med et uavhengig skript og regnet ut de 376 kontrollformlene med avrundingen i Excel. Ingen verdi avvek fra PRD §5.7. Sammenligningen fant én feil i Claudes egne formler for varslene, og den ble rettet før fila ble skrevet ([QA-loggen](qa-logg.md#2026-11-23--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-15-dr-9)).
* Claude skrev leseren `tests/answer_key.py` og 10 nye tester i `tests/test_reference_spreadsheet.py`. Testene leser listen over eksemplene og FR-21-tabellen fra PRD-en. 21 feil som ble lagt inn i regnearket og PRD-en én om gangen, ble alle fanget, og 142 tester og Ruff passerte.
* Reviewen i `bmad-build` (Blind Hunter) ga 13 funn: 4 ble rettet i `reference/README.md` og testen, og 9 ble avvist. Ett av dem, grensene for innstillingene i FR-20, er et åpent punkt for story 1.7.
* Kontrollerte regnearket i Excel for Mac 16.78 (23100802): sammendraget i `checks` viste at alle 376 kontrollene stemmer (K1 = 376, K2 = 376, K3 = SANN). Lukket regnearket uten å lagre, og kontrollen står i `check_log`.
* Godkjente commit, push og PR #16 (`0ae5920` og `99b73bc`), men ikke flettingen. CI-kjøring nr. 21 passerte på `99b73bc`.
* Kjørte BMAD Code Review med fire KI-granskere: 61 funn, samlet i 3 beslutninger, 21 rettinger, 2 utsatte punkter og 5 avviste funn. Bestemte:
  * nye tester for inndataene, i stedet for formler som leser cellene;
  * å rette E12 i PRD §5.7 til «no old-data warning», med en rad i §12, fordi varselet om utsolgte uker må være aktivt der;
  * å beholde toleransen på 0,0005;
  * å gjøre alle rettingene.
* Claude rettet testene, leseren og arket `checks` med radene «other» og formlene for R-11, og skrev arbeidsboka på nytt. Alle 401 kontrollene stemmer i den uavhengige utregningen. 50 feil som ble lagt inn én om gangen, ble alle fanget, og 151 tester og Ruff passerte.
* Kontrollerte den nye arbeidsboka i Excel for Mac 16.78: K1 = 401, K2 = 401 og K3 = SANN. Lukket den uten å lagre, og kontrollen står i `check_log`.
* Godkjente to commits, én med rettingene (`dd4a269`) og én med dokumentene, push og en kommentar i PR #16 med alle funnene og beslutningene, men ikke flettingen.

* Claude la inn kommentaren med alle 61 funnene og beslutningene i PR #16. CI-kjøring nr. 22 passerte på `7e62aa3`.
* Eksporterte økten med `/export`. Claude maskerte den: 25 stier til prosjektmappa ble `<repo>`, og 2 stier til den midlertidige mappa ble `<tmp>`, også der stiene var brutt over to linjer. Kontrollen etterpå fant ingen lokale stier, brukernavn, e-poster, nøkler eller tokens.
* Sesjonsloggen og fem nye åpne punkter i `issues.md` er ført, og punktene om regnearket og E30 er løst. Story 1.5 står som `done` i sprintstatusen.
* Godkjente commit og push av eksporten (`024b204`), sesjonsloggen med `issues.md` (`df5ebbd`) og dokumentene (`c0959b2`). CI-kjøring nr. 23 passerte på `c0959b2`.
* Godkjente flettingen av PR #16 på vilkår av grønn CI og grønn Windows-test på siste commit. Windows-testen startet ikke av seg selv, fordi PR-en ikke endret koden eller avhengighetene, så Claude startet den for hånd, og kjøring nr. 9 passerte på `c0959b2`. Claude flettet lokalt med «Create a merge commit» (`git merge --no-ff`), uten squash eller rebase, og med noreply-adressen som forfatter:
  * merge-commiten `4dc963a` har den gamle `main` (`da87fd7`) og PR-hodet (`c0959b2`) som foreldre;
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet over HTTPS, fordi ingen workflow-filer var endret, og GitHub viser PR #16 som flettet 23. november kl. 16.48, med `4dc963a` som merge-commit;
  * CI-kjøring nr. 24 på `main` passerte;
  * lokal `main` og GitHub ble synkronisert og sto på samme commit, og arbeidskopien var ren;
  * grenen `story/1-5-reference-spreadsheet-as-the-answer-key` er beholdt.

**Status:** Story 1.5 er flettet inn i `main` (`4dc963a`), og de åpne punktene for story 1.6, 1.7, 5.1 og 5.2 står i `issues.md`. Neste story følger rekkefølgen i sprintplanen, og story 1.6 er ikke startet.

### 23. november 2026 – Story 1.6: de syntetiske seed-dataene

* Startet story 1.6 med `bmad-build` på grenen `story/1-6-generate-the-synthetic-seed-data`, laget fra `main` (`1610325`). Epic-1-konteksten var formelt utdatert, men endringene gjelder ikke seed-data, så Claude brukte den som den var. Subagenter brukes bare til gjennomgangene.
* Brukeren bestemte at den felles leseren av regnearket ligger i `reference/answer_key_reader.py` (BH-31). Godkjente spesifikasjonen, også størrelsen på om lag 2 700 tokens. Claude valgte selv kundenumre (1001 og 1002) og passord (de står i README-en), og at Testbedrift B slutter i uke 44 mens A slutter i uke 45.
* Claude skrev generatoren `data/generate_seed.py`, de to seed-filene (30 og 32 produkter), `data/README.md`, 17 nye tester i `tests/test_seed_data.py` og flyttet leseren. Et uavhengig skript for R-1 til R-16 (ikke committet) ga 4 produkter å bestille snart (7, 11, 9 og 4, til sammen 31), 1 uten prognose og 4 med varsel for Testbedrift A, og alle 11 regnearkprodukter fikk de forventede verdiene. Ni feil som ble lagt inn én om gangen, ble alle fanget.
* Testene fant at det første saltet var for kort for Django, og at testen av nytt nivå oversåg Skruer ([QA-loggen](qa-logg.md#2026-11-23--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-16-dr-9)). Blind Hunter i byggeøkten ga 10 funn: 6 rettet og 4 avvist.
* Godkjente commit, push og PR #18 (`1dff8db`). CI og Windows-testen passerte på `1dff8db`.
* Kjørte BMAD Code Review med fire KI-granskere: 42 funn, 26 rettet, 5 beslutninger og 11 avvist ([tilfelle 35](ki-styringslogg.md#35-det-første-saltet-og-beslutningene-i-bmad-code-review-av-story-16-23-november-2026)). Brukeren bestemte å mykne teksten om Windows og utsette pytest i Windows-jobben, å legge til en test av «Denne uken» med R-8 i testen til story 2.8, og å gjøre alle patchene.
* Claude rettet generatoren, testene og dokumentene, og kjørte det uavhengige skriptet på nytt med samme resultat. 173 tester og Ruff passerte. Fire feil som ble lagt inn i «Denne uken»-testen, ble alle fanget.
* Godkjente commit og push av rettingene (`ecbf55d`) og dokumentene (`5bfc29e`), og la inn kommentaren i PR #18 med alle 42 funnene og beslutningene. CI-kjøring og Windows-testen passerte på `ecbf55d` og på `5bfc29e`.
* Eksporterte økten med `/export`. Claude maskerte den: 4 stier til prosjektmappa ble `<repo>`, også der en sti var brutt over to linjer. Kontrollen etterpå fant ingen lokale stier, brukernavn, e-poster, nøkler eller tokens. De to testpassordene fra README-en er syntetiske og står i teksten.
* Sesjonsloggen `978-2026-11-23-18-09-42-story-1-6-seed-dataene.md` og fem nye åpne punkter i `issues.md` er ført, og BH-31 er løst. Story 1.6 står som `done` i sprintstatusen.
* Godkjente commit og push av eksporten (`ac8288b`), sesjonsloggen med `issues.md` (`882b9a4`) og dokumentene (`7550f26`). CI-kjøring nr. 30 og Windows-kjøring nr. 13 passerte på `7550f26`.
* Godkjente flettingen av PR #18 på vilkår av grønn CI og grønn Windows-test på siste commit. Claude flettet lokalt med «Create a merge commit» (`git merge --no-ff`), uten squash eller rebase, og med noreply-adressen som forfatter:
  * merge-commiten `62b9434` har den gamle `main` (`1610325`) og PR-hodet (`7550f26`) som foreldre;
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet over HTTPS, fordi ingen workflow-filer var endret, og GitHub viser PR #18 som flettet 23. november kl. 18.12, med `62b9434` som merge-commit;
  * CI-kjøring nr. 31 på `main` passerte;
  * grenen `story/1-6-generate-the-synthetic-seed-data` er beholdt.

**Status:** Story 1.6 er flettet inn i `main` (`62b9434`), og de åpne punktene for story 1.7, 1.8, 2.8 og 4.1 og for pytest i Windows-jobben står i `issues.md`. Neste story følger rekkefølgen i sprintplanen, og story 1.7 er ikke startet.

### 23. november 2026 – Story 1.7: seed-dataene inn i databasen, med en eksplisitt nullstilling

* Startet story 1.7 med `bmad-build` etter prosjektreglene, BMAD og sensorveiledningen. `main` var ren og synkronisert med `origin/main` (`16d93b7`). Claude leste bare sprintplanen, storyen i `epics.md`, de relevante punktene i `issues.md` (linje 95, 117 og 122) og forrige story, og laget grenen `story/1-7-load-the-seed-data-with-an-explicit-reset`. Epic-1-konteksten var formelt utdatert, men endringene gjelder ikke story 1.7, så Claude brukte den som den var. Subagenter brukes bare til gjennomgangene.
* Claude skrev spesifikasjonen. Den er om lag 2 600 tokens, og brukeren godkjente den slik den var, med ordet «nullstill» som bekreftelse og en justering av klonesteget i Windows-jobben. Claude valgte selv at en avvist bekreftelse gir en feil (som `flush` i Django) og at lesingen av filene ligger i `web/seed.py`.
* Claude bygde `forecasting/settings.py`, modellene `Product`, `SalesWeek` og `CompanySettings` med migrasjon `0002`, leseren, `load_seed --reset`, 66 nye tester og dokumentene. Ruff og testene fant tre feil under byggingen, og Blind Hunter i byggeøkten ga 10 funn: 3 rettet, 6 avvist og 1 utsatt ([QA-loggen](qa-logg.md#2026-11-23--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-17-dr-9)). 11 feil som ble lagt inn én om gangen, ble alle fanget. Claude kjørte `migrate` og `load_seed` mot den lokale databasen: 2 bedrifter, 62 produkter og 5 016 salgsuker, og en ny kjøring stoppet med den norske meldingen.
* Kjørte BMAD Code Review med fire uavhengige KI-granskere på arbeidstreet før noe var committet: 46 funn, 20 rettet, 2 utsatt, 4 feil og 20 avvist, og ingen trengte en beslutning ([tilfelle 36](ki-styringslogg.md#36-grensene-i-leseren-og-reviewen-av-story-17-23-november-2026)). Claude gjorde patchene uten å vente på valget i trinn 5, og sa fra om det. 238 tester og Ruff passerte etterpå.
* Brukeren kjørte omstartssjekken på macOS: 2 bedrifter, 62 produkter, 5 016 salgsuker og 2 innstillinger var uendret etter at Docker ble stoppet og startet, `window=5` ble bevart, og `load_seed --reset` med «nullstill» satte den tilbake til 3, mens «nei» ikke endret noe ([QA-loggen](qa-logg.md#2026-11-23--omstartssjekken-av-dataene-story-17-fr-4-sm-5)). FR-4 står som bygd i statustabellen.
* Godkjente de to commitene, SSH-push, opprettelse av PR og fletting når alle kontroller var grønne. Claude maskerte eksporten (stien til prosjektmappa ble `<repo>` og stien til den midlertidige mappa `<scratchpad>`), og kontrollen etterpå fant ingen lokale stier, brukernavn, e-poster, nøkler eller tokens. Commitene er `85308ac` (koden) og `b3b5157` (loggene, eksporten og dokumentene). Loggene ligger i én commit, ikke tre som for story 1.6, fordi brukeren godkjente to. Branchen ble pushet til `git@github.com` fordi `windows-setup.yml` er endret, og Claude opprettet PR #20 med en kommentar med alle 46 funnene.
* CI-kjøring nr. 34 og Windows-kjøring nr. 14 passerte på `b3b5157`. Windows-jobben lastet seed-dataene (62 produkter og 5 016 salgsuker), og klonesteget fikk meldingen «Databasen har allerede data», så det utsatte punktet om Windows-steget er verifisert.
* Godkjente flettingen av PR #20. Claude flettet lokalt med «Create a merge commit» (`git merge --no-ff`), uten squash eller rebase, og med noreply-adressen som forfatter. Det første forsøket feilet på et flagg som `git merge` ikke har, før noe var flettet, og `main` var uendret. Deretter:
  * merge-commiten `10b048a` har den gamle `main` (`16d93b7`) og PR-hodet (`b3b5157`) som foreldre;
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet over SSH, fordi en workflow-fil er endret, og GitHub viser PR #20 som flettet 23. november kl. 19.29, med `10b048a` som merge-commit;
  * CI-kjøring nr. 35 på `main` passerte;
  * grenen `story/1-7-load-the-seed-data-with-an-explicit-reset` er beholdt.

**Status:** Story 1.7 er flettet inn i `main` (`10b048a`), og story 1.8 er ikke startet. Åpne punkter for story 3.1 og 4.4 står i `issues.md`.

### 23. november 2026 – Story 1.8: innlogging og isolasjon mellom bedriftene

* Startet story 1.8 med `bmad-build` etter prosjektreglene, BMAD og sensorveiledningen. `main` var ren og synkronisert med `origin/main` (`7aeb0a7`), og CI på `main` var grønn. Claude leste bare sprintplanen, storyen i `epics.md`, de relevante punktene i `issues.md` (linje 87, 96, 109 til 111 og 124), forrige story og koden storyen bygger på, og laget grenen `story/1-8-log-in-and-see-only-your-own-companys-products`.
* Claude skrev spesifikasjonen. Brukeren valgte en hvit fokusring i toppfeltet og godkjente den. Claude valgte selv å ikke bygge en advarsel for manglende `.secret_key`, og at feilsidene bare har ordmerket.
* Claude bygde innloggingen, utloggingen med POST, `LoginRequiredMiddleware`, `web/queries.py`, produktlisten, toppfeltet og `forecasting/display.py`, og skrev testene med to kontoer og CSRF-sjekken på. 15 mutasjoner ble alle fanget.
* Kjørte BMAD Code Review med fire uavhengige KI-granskere på arbeidstreet før noe var committet: 35 funn, 19 rettet, 13 avvist og 3 feil, og ingen trengte en beslutning ([tilfelle 37](ki-styringslogg.md#37-utlogging-csrf-og-tilgangen-mellom-bedriftene-i-story-18-23-november-2026)). Blant de rettede: en CSRF-feil fra en utlogget besøkende ga 403, innloggede sider kunne bli stående i historikken, og skanningen etter direkte tilgang til bedriftsdata kunne omgås. 308 tester og Ruff passerte etterpå.
* Brukeren testet i Safari og fant to feil: Tilbake etter utlogging viste oversikten (Safaris tilbake-hurtigbuffer, som `no-store` ikke stopper), og et gammelt innloggingsskjema ga «Skjemaet er utløpt» (innloggingen bytter CSRF-token). Claude fant årsakene med curl, rettet CSRF-visningen og la fram valget om en `app.js`, siden den krever en endring i AD-11. Brukeren valgte scriptet, og AD-11 ble utvidet med en rad i endringsloggene ([QA-loggen](qa-logg.md#2026-11-23--funn-i-safari-testen-av-story-18-fr-1-nfr-10-dr-9)). 312 tester og Ruff passerer.
* Brukeren gjennomførte retesten i Safari ved 320, 390 og 820 px og på den ekte iPhone 13 over lokalnettet: alt bestått, bortsett fra at automatisk zoom ved inntasting ikke er sikkert bekreftet ([QA-loggen](qa-logg.md#2026-11-23--manuelle-tester-av-innlogging-og-isolasjon-story-18-fr-1-fr-2-nfr-6-nfr-10-sm-4)). Personvernskanningen av de 32 filene fant ingenting.

* Brukeren oppga iOS 27.0.1 for iPhone-testen, bekreftet at `PROGNOSE_LAN_HOST` bare var satt på startkommandoen og at serveren var stoppet med Ctrl+C, og eksporterte økta. Claude maskerte eksporten (stien til den midlertidige mappa ble `<scratchpad>`), og kontrollen etterpå fant ingen lokale stier, brukernavn, e-poster, nøkler eller tokens.
* Brukeren godkjente commit, SSH-push, PR og fletting. Koden, testene, README og planleggingsdokumentene ligger i `a078c90`. Hashen er fylt inn i endringsloggene og i QA- og KI-loggene.

* Pushet grenen over SSH og opprettet PR #22 med en kommentar med alle 35 funnene og beslutningene (`a078c90` er rettings-commiten). CI-kjøring nr. 38 og Windows-kjøring nr. 15 passerte på siste commit `5b681c5`. CI kjørte 313 tester, med Docker-testen, og Ruff. Windows-jobben (Windows Server 2025 x64, uten Docker) kjørte oppsettet, og klonesteget fikk meldingen «Databasen har allerede data». Innloggingen på Windows testes på PC-en 25. november (story 1.3).
* Godkjente flettingen av PR #22. Claude flettet lokalt med `git merge --no-ff`, uten squash eller rebase, og med noreply-adressen som forfatter:
  * merge-commiten `d147241` har den gamle `main` (`7aeb0a7`) og PR-hodet (`5b681c5`) som foreldre;
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet over SSH, og GitHub viser PR #22 som flettet 23. november kl. 23.00, med `d147241` som merge-commit;
  * CI-kjøring nr. 39 på `main` passerte;
  * grenen `story/1-8-log-in-and-see-only-your-own-companys-products` er beholdt.

**Status:** Story 1.8 er flettet inn i `main` (`d147241`), og milepæl M1 er nådd bortsett fra story 1.3, som kjører 25. november. Story 1.9 er fjernet fra planen, og story 2.1 er ikke startet. Åpne punkter for story 2.3, 2.7 og 4.4 står i `issues.md`.

### 24. november 2026 – Story 2.1: de gyldige ukene, de uvanlige ukene og nytt nivå

* Startet story 2.1 med `bmad-build` etter sprintplanen, BMAD og prosjektreglene. `main` var ren (`1b8927d`). Epic 2-konteksten fantes ikke, så Claude kompilerte `epic-2-context.md` selv, og laget grenen `story/2-1-find-the-valid-weeks-unusual-weeks-and-level-shifts`. Claude skrev spesifikasjonen uten åpne spørsmål, og brukeren godkjente den og ba om at subagenter bare brukes til BMAD Code Review.
* Claude bygde `src/forecasting/weeks.py` (`Week`, `WeekClassification`, `classify_weeks`) etter R-1, R-10 og R-11, og `tests/test_week_classification.py`, som leser alle forventede verdier fra `reference/reference-examples.xlsx` for E7, E8, E9, E10, E15, E16, E18 a og b og E19, og for de 11 regeltestproduktene. Ingen side, modell eller migrasjon er endret.
* Mutasjonstest: 20 mutasjoner ble fanget, men et andre sett og reviewen viste tre hull i testene. Alle 29 mutasjoner fanges nå.
* Kjørte BMAD Code Review med fire uavhengige granskere (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor, den siste lagt til fordi byggeflyten bare har tre lag) på arbeidstreet før noe var committet: 29 funn, 16 rettet, 5 avvist og 8 feil, og ingen trengte en beslutning ([tilfelle 38](ki-styringslogg.md#38-mutasjonssettet-og-hullene-i-testene-for-story-21-24-november-2026)). 362 tester og Ruff passerer, og `makemigrations --check` finner ingen endring.
* Ingen manuell test, siden ingen side er endret.
* Brukeren ba om at granskerne i fremtidige reviews bare skal lese og rapportere, og om å kontrollere antallet granskere. Byggeflyten har bare tre lag, mens rutinen og story 1.1 til 1.8 bruker fire, så Claude kjørte Acceptance Auditor på hele diffen før commiten, skrivebeskyttet. Den ga 4 nye funn (ett rettet, ett avvist, to feil), så reviewen endte på 29 funn, 16 rettet, 5 avvist og 8 feil.
* Personvernskanningen av alle tilføyde linjer og nye filer (stier, e-postadresser, nøkler, passord og telefonnumre) fant ingenting.
* Brukeren godkjente tre commits, SSH-push, PR og fletting når alle kontroller var grønne. Commitene er `5548f4e` (koden og testene, med alle rettingene), `338ff87` (spesifikasjonen, epic-konteksten og dokumentene) og `1c3924b` (sesjonsloggen og åpne punkter).
* Pushet grenen over SSH og opprettet PR #24 med en kommentar med alle 29 funnene og beslutningene (`5548f4e` er rettings-commiten). CI-kjøring nr. 42 (363 tester, med Docker-testen, og Ruff) og Windows-kjøring nr. 16 passerte på siste commit `1c3924b`. Windows-jobben (Windows Server 2025 x64, uten Docker) kjørte oppsettet uten Docker.
* Godkjente flettingen av PR #24. Claude flettet lokalt med `git merge --no-ff`, uten squash eller rebase, og med noreply-adressen som forfatter:
  * merge-commiten `25a0403` har den gamle `main` (`1b8927d`) og PR-hodet (`1c3924b`) som foreldre;
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet over SSH, og GitHub viser PR #24 som flettet 24. november kl. 12.29, med `25a0403` som merge-commit;
  * CI-kjøring nr. 43 på `main` passerte;
  * grenen `story/2-1-find-the-valid-weeks-unusual-weeks-and-level-shifts` er beholdt.
* Brukeren eksporterte økta med `/export` etter flettingen. Claude maskerte eksporten (stien til prosjektmappa ble `<repo>` og stien til den midlertidige mappa ble `<scratchpad>`), og kontrollen etterpå fant ingen lokale stier, brukernavn, e-poster, nøkler, tokens eller passord. Eksporten ligger i `.logs/mounia-03/sessions/2-1-2026-11-24.txt` og ble committet i en egen pull request, siden PR #24 allerede var flettet.

* Opprettet PR #25 med fletteloggen for PR #24 (CI-kjøring nr. 44 passerte) og flettet den lokalt med `git merge --no-ff` (`49b63c7`, flettet kl. 12.32). CI-kjøring nr. 45 på `main` passerte.
* Opprettet PR #26 med den maskerte sesjonseksporten (CI-kjøring nr. 46 passerte) og flettet den på samme måte (`04b7a41`, flettet kl. 12.44, foreldre `49b63c7` og `6592527`). `main` ble pushet over SSH, og CI-kjøring nr. 47 på `main` passerte. `main` er ren og lik `origin/main`.
* Oppdaterte loggene med PR #26 i PR #27, som bare endrer loggene. Den får ikke en egen fletteloggs-PR, ellers ville kjeden aldri tatt slutt.
* Avslutningen er kontrollert: spesifikasjonen står som `done`, `sprint-status.yaml` har story 2.1 som `done` og epic 2 som `in-progress`, statustabellen har FR-15 til FR-17 som «delvis bygd», QA-loggen og KI-styringsloggen (tilfelle 38) har hashen `5548f4e`, og eksporten, PR-kommentaren med alle 29 funn og de åpne punktene i `issues.md` finnes.

**Status:** Story 2.1 er flettet inn i `main` (`25a0403`), og sesjonseksporten og fletteloggene er flettet (`49b63c7`, `04b7a41`). Story 2.2 er ikke startet.

### 24. november 2026 – Story 2.2: grunnprognosen med glidende gjennomsnitt eller eksponentiell glatting

* Startet story 2.2 med `bmad-build` etter sprintplanen, BMAD og prosjektreglene. `main` var ren (`a66efb4`), og Claude laget grenen `story/2-2-calculate-the-base-forecast-with-the-moving-average-or-exponential-smoothing`. Epic 2-konteksten og story 2.1 fantes fra før. Claude skrev spesifikasjonen uten åpne spørsmål og anslo den til omtrent 1 700 tokens, litt over målet på 1 600. Brukeren valgte å beholde spesifikasjonen samlet og godkjente den, og ba om at subagenter bare brukes til BMAD Code Review.
* Claude bygde `ForecastSettings` i `src/forecasting/settings.py`, `src/forecasting/forecast.py` (`ProductResult`, `forecast_product`) og `tests/test_forecast.py`, som leser alle forventede verdier fra `reference/reference-examples.xlsx`: 24 tilfeller (E14 er utelatt, siden den har sesongjustering) og de 11 regeltestproduktene. `weeks.py` og regnearket er ikke endret, og ingen side, modell eller migrasjon er endret.
* Mutasjonstest: Claude kjørte 55 mutasjoner av `forecast.py`, selv og ikke gjennom granskerne. 54 ble fanget. Den siste er en ekvivalent mutant: sjekken av 3 gyldige uker gjort på kalkulasjonsukene, som ikke kan skilles fra den ekte, siden 3 gyldige uker alltid gir minst 3 kalkulasjonsuker.
* Kjørte BMAD Code Review med fire uavhengige, skrivebeskyttede granskere (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor) på arbeidstreet før noe var committet: 23 funn, 14 rettet, 7 avvist og 2 feil. Ett punkt gikk til brukeren, som ba om en vurdering av om kjernen skal avvise ugyldig vindu og α (se under) ([tilfelle 39](ki-styringslogg.md#39-den-andre-feilskrevne-stien-og-tellingene-som-ikke-kunne-feile-i-story-22-24-november-2026)). Hashene av `src`, `tests`, `reference`, `docs` og implementasjonsfilene var like før og etter reviewen, så ingen gransker endret en fil. 443 tester og Ruff passerer, og `makemigrations --check` finner ingen endring.
* Beslutning om kjernen: brukeren ba om en vurdering av om `forecast_product` skal avvise vindu 0 og ugyldig α selv om skjemaet i story 3.1 skal kontrollere dem. Claude vurderte at den skal det: uten kontroll ga vindu 0 `ZeroDivisionError`, og et negativt vindu eller en α utenfor området ga et tall som ligner en prognose. `check_settings` leser grensene fra `settings.py` (AD-9), kontrollerer metode, vindu og α før noe beregnes, og omfanget ble ikke utvidet. 28 nye tester og 19 nye mutasjoner, og de fire granskerne ble ikke kjørt på nytt. Skjemaet i story 3.1 gir fortsatt brukeren en norsk melding.
* Ingen manuell test, siden ingen side er endret.
* Brukeren godkjente tre commits, SSH-push, PR og fletting når CI og Windows-kontrollene var grønne på siste commit. Commitene er `0c31ef6` (koden og testene, med alle rettingene), `fbd5805` (spesifikasjonen og dokumentene) og `ac70f3f` (sesjonsloggen). Personvernskanningen av alle tilføyde linjer og nye filer (stier, e-postadresser, nøkler, passord og telefonnumre) fant ingenting.
* Pushet grenen over SSH og opprettet PR #28 med en kommentar med alle 23 funnene og beslutningene (`0c31ef6` er rettings-commiten). CI-kjøring nr. 50 (443 tester og Ruff) og Windows-kjøring nr. 17 passerte på `ac70f3f`.
* Flettet PR #28 etter at begge kontrollene var grønne på siste commit. Claude flettet lokalt med `git merge --no-ff`, uten squash eller rebase, og med noreply-adressen som forfatter:
  * merge-commiten `30135df` har den gamle `main` (`a66efb4`) og PR-hodet (`ac70f3f`) som foreldre;
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet over SSH, og GitHub viser PR #28 som flettet 24. november kl. 13.36, med `30135df` som merge-commit;
  * CI-kjøring nr. 51 på `main` passerte;
  * grenen `story/2-2-calculate-the-base-forecast-with-the-moving-average-or-exponential-smoothing` er beholdt.
* Avslutningen er kontrollert: spesifikasjonen står som `done`, `sprint-status.yaml` har story 2.2 som `done` og epic 2 som `in-progress`, statustabellen har FR-5 og FR-6 som «bygd» og FR-8, FR-16 og FR-17 som «delvis bygd», QA-loggen og KI-styringsloggen (tilfelle 39) har commit-hashene, og åpne punkter står i `issues.md`.

* Oppdaterte loggene med flettingen i PR #29, som bare endrer loggene og `sprint-status.yaml` (story 2.2 `done`). CI-kjøring nr. 52 passerte på PR-en. Claude flettet den på samme måte (`10b1e04`, flettet kl. 13.39, foreldre `30135df` og `e168af1`), og CI-kjøring nr. 53 på `main` passerte. Windows-jobben kjører ikke på ren loggendring.
* Brukeren eksporterte økta med `/export` etter flettingen. Claude maskerte eksporten (stien til den midlertidige mappa i en gransker-rapport ble `<scratchpad>`), og kontrollen etter maskeringen (stier, brukernavn, e-poster, nøkler, passord og telefonnumre) fant ingenting mer. Eksporten `sessions/2-2-2026-11-24.txt` er med i PR #30, sammen med denne oppdateringen, som er den eneste pull requesten i tillegg for å unngå en kjede av loggpull requests.

**Status:** Story 2.2 er flettet inn i `main` (`30135df`), og fletteloggen er flettet (`10b1e04`). Eksporten og denne loggoppdateringen kommer i PR #30. Story 2.3 er ikke startet.

### 24. november 2026 – Story 2.3: avrunding og felles tallformat

* Startet story 2.3 med `bmad-build` etter sprintplanen, BMAD og prosjektreglene. `main` var ren (`1e213d4`), og Claude laget grenen `story/2-3-round-and-format-every-number-the-same-way`. Epic 2-konteksten var gyldig, og Claude skrev spesifikasjonen uten å spørre brukeren om noe underveis. Beslutningene (6-desimalstegget også for visning, året på uke 1 også i lister, «–» og kolonneetiketten til story 2.4 til 2.7, filtre uten ukeargumenter) ble lagt fram, og brukeren godkjente spesifikasjonen uten endringer.
* Claude bygde `src/forecasting/rounding.py`, tallformatene og ukeetikettene i `src/forecasting/display.py`, tallfiltrene i `src/web/templatetags/prognose.py` og lageret i `products.html` gjennom filteret. Testene leser de oppgitte verdiene fra regnearket: åtte tilfeller med bestillingsmengde (E4, E5, E6, E21, E23, E24 A og B, FR-21 d) og alle viste verdier (E1, E2, E13, E20, E21, E27). E5 gir 70 og ikke 71, E20 gir «10,3» og E21 «0,07».
* Mutasjonstest: Claude kjørte 54 mutasjoner av den nye koden før reviewen og 11 etter den. Alle ble fanget, og filene ble sammenlignet byte for byte med kopiene.
* BMAD Code Review med fire uavhengige, skrivebeskyttede granskere (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor). 34 funn: 7 grupper rettet og 7 avvist, ingen utsatt. Hashene av filene var identiske før og etter.
* Kontroll: 641 tester består og 1 hoppes over (Docker), `ruff check` og `ruff format --check` er rene, og `makemigrations --check` finner ingen endring. Brukeren ba om å få godkjenne før noe ble committet eller pushet.

* Brukeren godkjente commit, SSH-push og pull request. Privatlivsskanningen av alle tilføyde linjer og nye filer (lokale stier, e-postadresser, nøkler, passord og telefonnumre) fant ingenting. Claude committet i tre deler, som i story 2.2: koden og testene i `92da6bf`, spesifikasjonen og dokumentene i `7c017b8` og sesjonsloggen i `df49c5e`. Commit-hashene er ført inn i QA-loggen og KI-styringsloggen (tilfelle 40).
* Pushet grenen over SSH og opprettet PR #31 med en kommentar med alle 34 funnene fra BMAD Code Review, gruppert i 14, med beslutningene og rettings-commiten (`92da6bf`). CI-kjøring nr. 56 (641 tester og Ruff) og Windows-kjøring nr. 18 passerte på `df49c5e`.
* Flettet PR #31 etter at begge kontrollene var grønne på siste commit. Claude flettet lokalt med `git merge --no-ff`, uten squash eller rebase, og med noreply-adressen som forfatter:
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet over SSH, og GitHub viser PR #31 som flettet 24. november kl. 14.30, med `df04f10` som merge-commit (foreldre `1e213d4` og `df49c5e`);
  * CI-kjøring nr. 57 på `main` passerte;
  * grenen `story/2-3-round-and-format-every-number-the-same-way` er beholdt.
* Avslutningen er kontrollert: spesifikasjonen står som `done`, `sprint-status.yaml` har story 2.3 som `done` og epic 2 som `in-progress`, statustabellen har et avsnitt for story 2.3 uten endrede rader (R-9 og NFR-5 er ikke FR), QA-loggen og KI-styringsloggen har commit-hashene, og åpne punkter står i `issues.md`.
* Oppdaterte loggene med flettingen i PR #32, som bare endrer loggene og `sprint-status.yaml` (story 2.3 `done`). CI-kjøring nr. 58 passerte på PR-en. Claude flettet den på samme måte (`3df7682`, flettet kl. 14.36, foreldre `df04f10` og `b9c0a48`), og CI-kjøring nr. 59 på `main` passerte. Windows-jobben kjører ikke på ren loggendring.
* Brukeren eksporterte økta med `/export` etter flettingen. Claude maskerte eksporten (fem hjemmestier i rapporter fra granskerne, to av dem brutt over linjeskift, ble `<home>`; alt annet er uendret, kontrollert mot kopien), og kontrollen før og etter maskeringen (stier, brukernavn, e-poster, nøkler, passord, telefonnumre, maskinnavn og midlertidige mapper) fant ingenting mer. Eksporten `sessions/2-3-2026-11-24.txt` er med i PR #33, sammen med denne oppdateringen, som er den eneste pull requesten i tillegg for å unngå en kjede av loggpull requests.

**Status:** Story 2.3 er flettet inn i `main` (`df04f10`), og fletteloggen er flettet (`3df7682`). Eksporten og denne loggoppdateringen kommer i PR #33. Story 2.4 er ikke startet.

### 24. november 2026 – Story 2.4: ukeprognoser, scenarioer og foreslått bestillingsmengde

* Startet story 2.4 med `bmad-build` etter sprintplanen, BMAD og prosjektreglene. `main` var ren (`f30fc3c`). Epic 2-konteksten var gyldig, og Claude skrev spesifikasjonen uten å spørre om noe underveis. Beslutningene (ukeetikettene som egen funksjon i stedet for en ny parameter i `forecast_product`, «–» og kolonneetiketten flyttet fra story 2.4 til story 2.7, ett flagg for notatet i FR-7, det uavrundede resultatet med fortegn, og `None` uten prognose) ble lagt fram, og brukeren godkjente spesifikasjonen og ba om at den ble holdt samlet og at flyttingen av skjermpunktene ble dokumentert.
* Claude laget grenen `story/2-4-calculate-the-week-forecasts-the-scenarios-and-the-suggested-order-quantity` og bygde utvidelsen av `ProductResult` i `src/forecasting/forecast.py`, de to prosentinnstillingene i `settings.py` og `src/forecasting/horizon.py`. Testene leser verdiene fra regnearket: E3, E4, E5, E6, E21, E23, E24 A og B, FR-21 c og d, og E1 og E28 for horisonten, grensene og trendetterslepet. E5 gir 70 og ikke 71, og E6 gir 0 med resultatet −40.
* Mutasjonstest: 33 mutasjoner før reviewen og 36 etter den, alle fanget, og filene ble sammenlignet byte for byte med kopiene. Mutasjonen «marginen på feil uke» er en ekvivalent mutant til Epic 5.
* BMAD Code Review med fire uavhengige, skrivebeskyttede granskere (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor). 36 funn: 8 grupper rettet og 10 avvist, ingen utsatt. De fant at et skript hadde slettet en vakttest i `test_rounding.py`. Hashene av filene var identiske før og etter.
* Dokumentene er oppdatert: spesifikasjonen, statustabellen (FR-7, FR-10, FR-11 og FR-12 er delvis bygd), QA-loggen, KI-styringsloggen (tilfelle 41) og `sprint-status.yaml` (story 2.4 `review`). Flyttingen av «–» og kolonneetiketten «Uke 1 · uke 46» til story 2.7 står i `issues.md`.
* Kontroll: 714 tester består og 1 hoppes over (Docker), `ruff check` og `ruff format --check` er rene, og `makemigrations --check` finner ingen endring. Brukeren ba om å få godkjenne før noe ble committet eller pushet.
* Brukeren godkjente tre commiter, SSH-push og pull request. Privatlivsskanningen av alle tilføyde linjer og nye filer (lokale stier, e-postadresser, nøkler, passord og telefonnumre) fant ingenting, og den gjenopprettede vakttesten `test_the_spreadsheet_examples_for_rounding_are_all_checked` var med i den siste kjøringen (714 bestått, 1 hoppet over). Claude committet i tre deler, som i story 2.3: koden og testene i `05b0844`, spesifikasjonen og dokumentene i neste commit og sesjonsloggen i den siste. Commit-hashene er ført inn i QA-loggen og KI-styringsloggen (tilfelle 41).

* Pushet grenen over SSH og opprettet PR #34 med en kommentar med alle 36 funnene fra BMAD Code Review, gruppert i 18, med beslutningene og rettings-commiten (`05b0844`). CI-kjøring nr. 62 (714 tester og Ruff) og Windows-kjøring nr. 19 passerte på `5325444`.
* Flettet PR #34 etter at begge kontrollene var grønne på siste commit. Claude flettet lokalt med `git merge --no-ff`, uten squash eller rebase, og med noreply-adressen som forfatter:
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet over SSH, og GitHub viser PR #34 som flettet 27. november kl. 09.45, med `0a17607` som merge-commit (foreldre `f30fc3c` og `5325444`);
  * CI-kjøring nr. 63 på `main` passerte;
  * grenen `story/2-4-calculate-the-week-forecasts-the-scenarios-and-the-suggested-order-quantity` er beholdt.
* Avslutningen er kontrollert: spesifikasjonen står som `done`, `sprint-status.yaml` har story 2.4 som `done` og epic 2 som `in-progress`, statustabellen har et avsnitt for story 2.4 med FR-7, FR-10, FR-11 og FR-12 som delvis bygd, QA-loggen og KI-styringsloggen har commit-hashene, og åpne punkter står i `issues.md`.

* Oppdaterte loggene med flettingen i PR #35, som bare endrer loggene og `sprint-status.yaml` (story 2.4 `done`). CI-kjøring nr. 64 passerte på PR-en. Claude flettet den på samme måte (`cbfba74`, flettet 27. november kl. 09.47, foreldre `0a17607` og `de3cf3a`), og CI-kjøring nr. 65 på `main` passerte. Windows-jobben kjører ikke på ren loggendring.
* Brukeren eksporterte økta med `/export` etter flettingen. Claude maskerte eksporten (den eneste hjemmestien, `~/G40-lyamouri` i toppteksten, ble `<project-root>`; alt annet er uendret, kontrollert mot kopien), og kontrollen før og etter maskeringen (stier, brukernavn, e-poster, nøkler, passord, telefonnumre, maskinnavn og midlertidige mapper) fant ingenting mer. Eksporten `sessions/2-4-2026-11-27.txt` er med i PR #36, sammen med denne oppdateringen, som er den eneste pull requesten i tillegg for å unngå en kjede av loggpull requests.

**Status:** Story 2.4 er flettet inn i `main` (`0a17607`), og fletteloggen er flettet (`cbfba74`). Eksporten og denne loggoppdateringen kommer i PR #36. Story 2.5 er startet (se under).

### 27. november 2026 – Story 2.5: varsler, notater og tillitsmerke

* Startet story 2.5 med `bmad-build` etter sprintplanen, BMAD og prosjektreglene. `main` var ren (`b27a277`) og Epic 2-konteksten gyldig. Claude la fram spesifikasjonen med to beslutninger som brukeren måtte ta: frasen for gamle data i begrunnelsen (katalogen har bare en frase for nytt nivå) og om meldingskatalogen skulle få den. Brukeren valgte alternativ A på begge: frasen «gamle data, [9] uker siden siste gyldige uke», og en rad i begrunnelsesraden og endringsloggen i `EXPERIENCE.md`. Epic 2-konteksten ble kompilert på nytt, og brukeren godkjente implementeringen.
* Claude laget grenen `story/2-5-give-each-product-its-warnings-notes-and-confidence-label` og bygde `src/forecasting/trust.py` (varslene etter R-15, notatene og tillitsmerket etter R-16 med betingelsen som avgjorde det), utvidelsen av `ProductResult` (flagget `weeks_repeat_week_1` er erstattet av `notes`), `week_at_position` i `horizon.py` og `src/explanation/trust.py` med tekstene fra katalogen. Testene leser E11, E12, E28, E29 a til g og de 11 regeltestproduktene fra regnearket, og kjører alle seed-produktene: hvert varsel og hvert tillitsmerke, «høy» inkludert, utløses av minst ett produkt (SM-7), og Snøskuffe aluminium er «lav» med for få gyldige uker (SM-10). Seed-filene er uendret.
* Mutasjonstest: 42 mutasjoner før reviewen og 45 etter, alle fanget. Én overlevde først (R-16 telte kalkulasjonsuker), og en ny test fanger den.
* BMAD Code Review med fire uavhengige, skrivebeskyttede granskere (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor). 26 funn: 8 grupper rettet, 2 avgjort av brukeren og 10 avvist, ingen utsatt. Hashene av alle filer var identiske før og etter. To funn la Claude fram for brukeren, som bestemte 27. november: den frittstående frasen om gamle data kan aldri forekomme (gamle data betyr minst 9 utsolgte uker, som kommer først), så katalogen merker den som vakttilfelle, og «Produktet har 1 gyldig uke.» (og nullfallet) er lagt inn i katalogen. En ny test leser katalogen.
* Dokumentene er oppdatert: spesifikasjonen, statustabellen (FR-18 og FR-19 delvis bygd, og varslene og notatet i FR-7, FR-8 og FR-15 til FR-17), QA-loggen, KI-styringsloggen (tilfelle 42), `EXPERIENCE.md` og `sprint-status.yaml` (story 2.5 `review`).
* Kontroll: 877 tester består og 1 hoppes over (Docker), `ruff check` og `ruff format --check` er rene, og `makemigrations --check` finner ingen endring. Brukeren ba om å få godkjenne før noe ble committet eller pushet.
* Brukeren avgjorde de to funnene som ble lagt fram (frasen om gamle data er merket som vakttilfelle, og entallet «Produktet har 1 gyldig uke.» er lagt inn i katalogen) og godkjente tre commiter, SSH-push og pull request, med sluttkontroller og personvernskanning først. Skanningen av alle tilføyde linjer og nye filer (lokale stier, e-postadresser, nøkler, passord og telefonnumre) fant ingenting, og 877 tester besto lokalt. Claude committet i tre deler: koden, testene og katalogen i `e74a814`, spesifikasjonen og dokumentene i neste commit og sesjonsloggen i den siste, som i story 2.4.

* Pushet grenen over SSH og opprettet PR #37 med en kommentar med alle 26 funnene fra BMAD Code Review, gruppert i 20, med beslutningene og rettings-commiten (`e74a814`). CI-kjøring nr. 68 (878 tester og Ruff, siden Docker-sjekken kjører i CI; lokalt var det 877 og 1 hoppet over) og Windows-kjøring nr. 20 passerte på `c50e400`.
* Flettet PR #37 etter at begge kontrollene var grønne på siste commit. Claude flettet lokalt med `git merge --no-ff`, uten squash eller rebase, og med noreply-adressen som forfatter:
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet over SSH, og GitHub viser PR #37 som flettet 27. november kl. 10.45, med `747244a` som merge-commit (foreldre `b27a277` og `c50e400`);
  * CI-kjøring nr. 69 på `main` passerte;
  * grenen `story/2-5-give-each-product-its-warnings-notes-and-confidence-label` er beholdt.
* Avslutningen er kontrollert: spesifikasjonen står som `done`, `sprint-status.yaml` har story 2.5 som `done` og epic 2 som `in-progress`, statustabellen har et avsnitt for story 2.5 med FR-18 og FR-19 som delvis bygd og varslene og notatet ført i FR-7, FR-8 og FR-15 til FR-17, QA-loggen og KI-styringsloggen har commit-hashen (`e74a814`), og åpne punkter står i `issues.md`.

* Oppdaterte loggene med flettingen i PR #37, som bare endrer loggene og `sprint-status.yaml` (story 2.5 `done`). CI-kjøring nr. 70 passerte på PR-en. Claude flettet den på samme måte (`4e602c0`, flettet 27. november kl. 10.49, foreldre `747244a` og `daa3ecf`), og CI-kjøring nr. 71 på `main` passerte. Windows-jobben kjører ikke på ren loggendring.
* Brukeren eksporterte økta med `/export` etter flettingen. Claude maskerte eksporten (den eneste lokale stien, `~/G40-lyamouri` i toppteksten, ble `<project-root>`; alt annet er uendret, kontrollert mot kopien med `diff`), og skanningen før og etter maskeringen (stier, brukernavn, e-poster, nøkler, passord, telefonnumre, maskinnavn og midlertidige mapper) fant ingenting mer. Eksporten `sessions/2-5-2026-11-27.txt` er med i PR #39, sammen med denne oppdateringen, som er den eneste pull requesten i tillegg for å unngå en kjede av loggpull requests.

**Status:** Story 2.5 er flettet inn i `main` (`747244a`), og fletteloggen er flettet (`4e602c0`). Eksporten og denne loggoppdateringen kommer i PR #39. Story 2.6 er ikke startet.

### 27. november 2026 – Story 2.6: sorter produktene etter hva som må bestilles først

* Brukerens instrukser (sammendrag; originalene står i sesjonseksporten): starte story 2.6 med Sonnet 5.5 High etter prosjektets krav, arkitektur og sensorveiledning; arbeide selvstendig med kvalitet først; bruke alle fire uavhengige, skrivebeskyttede granskere i BMAD Code Review; legge fram nødvendige beslutninger før implementeringen; ikke committe eller pushe uten godkjenning. Byggingen ble gjort inline, og underagenter ble bare brukt til de fire granskerne.
* Startet story 2.6 med `bmad-build` (Sonnet 5.5; brukeren ba om nivået High, som eksporten ikke viser) etter sprintplanen, BMAD og prosjektreglene. `main` var ren (`3671eba`). Epic 2-konteksten ble brukt som gyldig: filen var eldre enn `EXPERIENCE.md` etter endringstid, men begge ble committet sammen i `0dac0f7`, og konteksten har allerede frasene fra endringen i katalogen (vakttilfellet og entallet). Claude la fram spesifikasjonen med seks beslutninger (egen modul `forecasting/overview.py`, sortering på uavrundet dekning, varenumre som tekst, produkter uten prognose med i «produkter med varsel», justeringer som gir `ValueError`, og at spørsmål 4 i PRD §10 lukkes for regeltestproduktene) og størrelsen (omtrent 2 150 tokens, over rettesnoren på 1 600). Brukeren godkjente beslutning 1 til 6 og beholdt den samlede spesifikasjonen.
* Claude laget grenen `story/2-6-sort-the-products-by-what-needs-ordering-first` og bygde uker dekning og «bestill snart»-status på `ProductResult`, `build_overview` (tre grupper i R-12-rekkefølge, fire ukefigurer, gjennomgangsrekkefølge og forrige og neste produkt) og to testfiler: `tests/test_overview.py` og `tests/test_reference_examples.py`, som kjører alle 45 må-ha-tilfellene i regnearket og de 11 regeltestproduktene fra seed-filene gjennom kjernen (SM-1). Testbedrift A gir 4, 31, 1 og 4, som mockupen og UX-DR46. Seed-filene, modellene og meldingskatalogen er uendret.
* Mutasjonstest: 23 mutasjoner, alle fanget etter at fire som overlevde (to svake tester, én ekvivalent mutant og to som ikke traff) var rettet.
* BMAD Code Review med fire uavhengige, skrivebeskyttede granskere (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor, alle som underagenter på samme modell). Byggearbeidsflyten har bare tre granskerlag, så Claude startet Acceptance Auditor fra laget i `bmad-code-review`, som i story 2.5. 19 funn i 13 grupper: 6 rettet og 7 avvist, ingen utsatt, og ingen trengte en avgjørelse fra brukeren. Hashene av alle filer var identiske før og etter.
* Dokumentene er oppdatert: spesifikasjonen, statustabellen (FR-24 delvis bygd, og FR-3), QA-loggen, KI-styringsloggen (tilfelle 43) og `sprint-status.yaml` (story 2.6 `review`).
* Kontroll: 960 tester består og 1 hoppes over (Docker), `ruff check` og `ruff format --check` er rene, og `makemigrations --check` finner ingen endring. Brukeren har bedt om å få godkjenne før noe committes eller pushes.
* Brukeren godkjente personvernskanning (alle tilføyde linjer og nye filer, ingen treff på lokale stier, e-postadresser, nøkler, passord eller telefonnumre) og tre commits: koden og testene i `94e8b61`, spesifikasjonen og dokumentene i `5c12ccd` og sesjonsloggen i `6e835e8`. Hashene er fylt inn i QA-loggen og KI-styringsloggen. Brukeren godkjente deretter SSH-push og pull request, med fletting først når CI og Windows-testene var grønne på siste kodecommit.
* Pushet grenen over SSH og opprettet PR #40 med en kommentar med alle 19 funnene fra BMAD Code Review, gruppert i 13, med beslutningene og rettings-commiten (`94e8b61`). CI-kjøring nr. 74 (961 tester og Ruff, siden Docker-sjekken kjører i CI) og Windows-kjøring nr. 21 passerte på `6e835e8`.
* Flettet PR #40 etter at begge kontrollene var grønne. Claude flettet lokalt med `git merge --no-ff`, uten squash eller rebase, og med noreply-adressen som forfatter:
  * innholdet i `main` er identisk med PR-hodet, så bare de godkjente endringene ble flettet inn;
  * `main` ble pushet over SSH, og GitHub viser PR #40 som flettet 27. november kl. 11.39, med `93bd2d1` som merge-commit (foreldre `3671eba` og `6e835e8`);
  * CI-kjøring nr. 75 på `main` passerte;
  * grenen `story/2-6-sort-the-products-by-what-needs-ordering-first` er beholdt.
* Avslutningen er kontrollert: spesifikasjonen står som `done`, `sprint-status.yaml` har story 2.6 som `done` og epic 2 som `in-progress`, statustabellen har et avsnitt for story 2.6 med FR-24 som delvis bygd, QA-loggen og KI-styringsloggen har commit-hashen (`94e8b61`), og åpne punkter står i `issues.md`.

* Oppdaterte loggene med flettingen i PR #40, som bare endrer loggene og `sprint-status.yaml` (story 2.6 `done`). CI-kjøring nr. 76 passerte på PR-en. Claude flettet den på samme måte (`7a662b6`, flettet 27. november kl. 11.42, foreldre `93bd2d1` og `735de89`), og CI-kjøring nr. 77 på `main` passerte.
* Brukeren eksporterte økta med `/export` etter flettingen. Claude maskerte eksporten (den eneste lokale stien, `~/G40-lyamouri` i toppteksten, ble `<project-root>`; alt annet er uendret, kontrollert mot kopien med `diff`), og skanningen før og etter maskeringen (stier, e-poster, nøkler, passord, brukernavn, maskinnavn og midlertidige mapper) fant ingenting mer. Eksporten `sessions/2-6-2026-11-27.txt` er med i PR #42, sammen med denne oppdateringen, som er den siste dokumentasjons-PR-en.
* Claude kontrollerte dokumentasjonen mot eksporten: promptene (start, godkjenning av beslutning 1–6, godkjenning av tre commits, SSH-push og pull request, og denne siste), beslutningene, KI-bruken, de 19 funnene, testresultatene og godkjenningene var ført. Tre rettelser: CI-kjøringene har 961 tester og ikke 960 (Docker-sjekken kjører i CI), nivået «High» står i brukerens instruks, mens eksporten bare viser modellen Sonnet 5.5, og en uttalelse midt i økta om hvor mange mutanter som overlevde er rettet i QA-loggen. Det samme tellefeilmønsteret gjaldt story 2.5 (CI-kjøring nr. 68 hadde 878 tester, ikke 877), og det er rettet i PR #43.

* Eksporten og loggoppdateringen ble flettet i PR #42 (`40c4f5c`, foreldre `7a662b6` og `013ede9`), etter at CI på PR-en var grønn. CI-kjøring nr. 79 på `main` passerte, og lokal `main` var ren og lik `origin/main`.
* Rettet testtallet i story 2.5 etter brukerens godkjenning, som en ren dokumentasjonsrettelse i PR #43: arbeidsloggen sa at CI-kjøring nr. 68 hadde 877 tester, men den hadde 878, siden Docker-sjekken kjører i CI. De lokale tallene (877 tester og 1 hoppet over) er riktige og står uendret, og linjen om skanningen sier nå «lokalt». PR #37-teksten sa «877 tester og Ruff passerer lokalt», som er riktig, og QA-loggen, KI-styringsloggen og sesjonsloggen for story 2.5 har ikke noe CI-tall, så de er uendret. Punktet i `issues.md` er lukket.

**Status:** Story 2.6 er flettet inn i `main` (`93bd2d1`), fletteloggen er flettet (`7a662b6`), og eksporten og loggoppdateringen er flettet (`40c4f5c`). Rettelsen av testtallet i story 2.5 kommer i PR #43. Story 2.7 er ikke startet.

### 27. november 2026 – Story 2.7: vis hva som bør bestilles og om prognosen kan stoles på, på produktsiden

* Brukerens instrukser (sammendrag; originalene står i sesjonseksporten når den er eksportert): starte story 2.7 etter prosjektets krav, arkitektur, sensorveiledning og rutinene fra Opus; arbeide selvstendig og effektivt med kvalitet først; skille mellom bekreftet modellbruk og ønskede innstillinger; bruke alle fire uavhengige, skrivebeskyttede granskere i BMAD Code Review, mutasjonstesting og kontroll av dokumentasjon og testtall før commit; bare legge fram nødvendige beslutninger før implementeringen; ikke committe eller pushe uten godkjenning. Etter spesifikasjonen: «Approve and continue», godkjenning av beslutning 1 til 4, samlet spesifikasjon, selvstendig bygging og testing, alle fire granskere, mutasjonstesting og planlagte skjermtester, korte instruksjoner når Safari-testen må gjøres for hånd, og fortløpende dokumentasjon av prompter, beslutninger, modellbruk, KI-arbeid, tester og funn.
* Startet story 2.7 med `bmad-build` (Sonnet 5.5, bekreftet av økta; brukeren oppga ikke noe ønsket nivå i story 2.7, og eksporten viser ikke noe nivå) etter sprintplanen og BMAD. `main` var ren (`0116aaf`). Epic 2-konteksten ble brukt som gyldig, som i story 2.6. Claude undersøkte koden (modeller, kjerne, maler, stilark, tester) og UX-kravene (UX-DR6, 7, 10, 20, 22, 24 og 44, mockupen og meldingskatalogen) og la fram spesifikasjonen med fire beslutninger (listen lenker via produktnavnet; fremdriftslinjen, forrige og neste og innstillingslinjen venter til story 2.11 og Epic 3, og kolonneetiketten «Uke 1 · uke 46» til story 2.9; lasteren bygger hele oversikten; en bedrift uten innstillingsrad bruker FR-20-standardene) og størrelsen (omtrent 2 100 tokens, over rettesnoren på 1 600). Brukeren godkjente beslutning 1 til 4 og beholdt den samlede spesifikasjonen.
* Claude laget grenen `story/2-7-show-what-to-order-and-whether-to-trust-it-on-the-product-screen` og bygde inline: lasteren `web/company_data.py` med to nye spørringer i `web/queries.py`, `explanation/decision.py`, «–» i `display.py` og filtrene, `product_screen` med malene `product.html`, `_product_list.html` og `_trust_label.html`, og stilarket for to kolonner, én kolonne og panelene. Seed-filene, modellene, migreringene, meldingskatalogen og skriptet er uendret. Tre nye testfiler (`test_company_data.py`, `test_decision_text.py` og `test_product_screen.py`), og de eksisterende testene for listen, berøringsmålene, eksempeladressen og to-konto-testen er utvidet. Forventede verdier leses fra regnearket og mockupen: alle 11 regeltestprodukter viser mengden, merket og varslene fra regnearket.
* Skjermtester: Claude tegnet seks seed-produkter til statisk HTML og målte dem i hodeløs Chrome 120 (gammel modus, fordi den nye krasjet) ved åtte størrelser, 48 målinger uten sidelengs rulling. Ved 1366 × 640 er mengden, merket og begge radene synlige uten rulling (tillitspanelet slutter høyest ved 431 px av 640). Etter første skjermbilde ble bildeteksten rettet, slik at den står ved siden av tallet. Dette er ikke Safari og ikke en ekte telefon.
* Mutasjonstest: 50 mutasjoner før reviewen. Fire overlevde, én traff ikke og én er en ekvivalent mutant, og alle ble fanget etter rettingene unntatt den ekvivalente. 54 etter reviewen, alle fanget unntatt den ekvivalente.
* BMAD Code Review med fire uavhengige, skrivebeskyttede granskere (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor, som underagenter av typen `general-purpose` uten at Claude satte modell eller nivå). Byggearbeidsflyten har bare tre granskerlag, så Claude startet Acceptance Auditor fra laget i `bmad-code-review`. 29 funn i 21 grupper: 6 rettet, 1 utsatt (innstillingsrad utenfor områdene, til story 3.1) og 14 avvist, og ingen trengte en avgjørelse fra brukeren. Hashene av alle filer var identiske før og etter.
* Dokumentene er oppdatert: spesifikasjonen, statustabellen (FR-25 delvis bygd, og FR-2, FR-8, FR-11, FR-18, FR-19 og FR-24), QA-loggen (skjermtestene og feilene fra byggingen og reviewen), KI-styringsloggen (tilfelle 44), `deferred-work.md`, `.logs/mounia-03/issues.md` og `sprint-status.yaml` (story 2.7 `review`).
* Claude kontrollerte dokumentasjonen mot de faktiske kjøringene før commit. Én påstand var feil og er rettet: statustabellen sa at varselet om gamle data ikke forekommer i seed-dataene, men Parasoll 2 m (20015) har det. Tallene er hentet fra den siste kjøringen: 1058 tester består og 1 hoppes over (Docker) lokalt, `ruff check` og `ruff format --check` er rene, og `makemigrations --check` finner ingen endring. CI-kjøringen har én test mer (Docker-sjekken kjører i CI), så CI-tallet føres etter kjøringen og ikke før.
* Brukerens tester ble meldt i chatten og er ført i QA-loggen slik brukeren meldte dem. Først fikk iPhonen `DisallowedHost` for en privat adresse i 172.16.0.0/12. Claude fant at `ALLOWED_HOSTS` bare har `127.0.0.1` og `localhost` uten `PROGNOSE_LAN_HOST` (AD-13), kontrollerte at innstillingene lastes med en privat adresse i variabelen, og ga en kommando som setter variabelen bare for én oppstart, uten kodeendring. Safari på Mac: 10012, 10040 og 20015, mobilvisning ved 390 og 320 px, hoppelenken «Gå til produktet», fokusringen og 404 mellom bedriftene er bekreftet. I en senere melding bekreftet brukeren også 10012, 10040 og 20015 ved 820 × 1180 og 404 som Testbedrift B (1002) mot A-produktet 10012. Ekte iPhone 13 over lokalnettet: innlogging som Testbedrift A, 10012 likt som på Mac, 10040 med «Lav» og uten mengde, og 404 for 20015. Serveren er stoppet.
* Ikke meldt, og derfor ikke ført som bestått: Safari-, macOS- og iOS-versjonene, Testbedrift B på iPhonen og berøringsmålene. (Safari ved 1366 × 768 kom senere, se under.) Brukeren ba så om å maskere Wi-Fi-adressen til `172.20.10.x` i dokumentasjonen og å legge en kort forklaring av `PROGNOSE_LAN_HOST` og `DisallowedHost` i README (gjort), uten å teste på nytt. README nevner ikke `DisallowedHost`-feilen. Claude kontrollerte tallene på nytt etter testene: 1058 tester består og 1 hoppes over, `ruff check` og `ruff format --check` er rene, og `makemigrations --check` finner ingen endring.
* Brukeren godkjente personvernskanning (alle tilføyde linjer og nye filer, ingen treff på lokale stier, e-postadresser, nøkler, passord eller telefonnumre; bare maskerte og private adresseområder) og tre commits: koden og testene i `a6a69e6`, spesifikasjonen og dokumentene, og sesjonsloggen med `issues.md`. Commit-hashen til koden er ført i QA-loggen og KI-styringsloggen. Ingenting var pushet da.
* Brukeren godkjente push og pull request, med fletting først når CI og Windows var grønne på siste commit, og ba om at story 2.8 ikke startes og at sesjonseksporten og den siste dokumentasjons-PR-en fullføres før story 2.7 avsluttes. Claude pushet grenen over SSH (ingen workflow-filer er endret, men SSH er den etablerte rutinen) og opprettet PR #44. En kommentar har alle 29 funnene fra BMAD Code Review i 21 grupper med beslutning og fix-commit: 6 rettet (`a6a69e6`, og avkrysningen AA-1 i `9297674`), 1 utsatt (EC-1, `deferred-work.md`) og 14 avvist. CI-kjøring nr. 82 (1059 tester og Ruff, siden Docker-sjekken kjører i CI) og Windows-kjøring nr. 22 passerte på `ded99bb`.
* Flettet PR #44 etter at begge kontrollene var grønne, på samme måte som PR #40: `git merge --no-ff` lokalt, uten squash eller rebase, og med noreply-adressen som forfatter. Innholdet i `main` er identisk med PR-hodet. `main` ble pushet over SSH, og GitHub viser PR #44 som flettet 27. november kl. 14.38 med `5844e51` som merge-commit (foreldre `0116aaf` og `ded99bb`). CI-kjøring nr. 83 på `main` passerte (1059 tester og Ruff). Grenen `story/2-7-show-what-to-order-and-whether-to-trust-it-on-the-product-screen` er beholdt.
* Avslutningen er kontrollert: spesifikasjonen står som `done`, `sprint-status.yaml` har story 2.7 som `done` og epic 2 som `in-progress`, statustabellen har et avsnitt for story 2.7 med FR-25 som delvis bygd, QA-loggen og KI-styringsloggen har commit-hashen til koden (`a6a69e6`), og åpne punkter står i `issues.md`. CI-testtallet for story 2.7 er 1059 (lokalt 1058 og 1 hoppet over).
* Etter flettingen kontrollerte Claude de ikke-verifiserte punktene mot akseptkriteriene til story 2.7, UX-DR7, NFR-6, DR-9 og reglene for hver story. Eneste obligatoriske manuelle test som manglet, var Safari ved 1366 × 768, siden akseptkriteriet krever at mengden, merket og varslene er synlige uten rulling. Brukeren gjennomførte den i Safaris responsive visning: 10012 hos Testbedrift A (11 enheter, «Middels», begge varselrader synlige uten rulling) og 20015 hos Testbedrift B (12 enheter, «Middels», begge varselrader synlige uten rulling), med like høye paneler og uten sidelengs rulling. Claude kontrollerte tallene mot dataene i dev-databasen (11 og 12, begge «middels»). Testen ble meldt ved 768 px høyde, ikke 640 px innhold, og det er ført som en mindre svakhet i QA-loggen. Safari-, macOS- og iOS-versjonene er fortsatt ikke meldt, og er ikke et krav for å avslutte storyen. Ingen obligatoriske manuelle tester gjenstår.
* Oppdaterte loggene med flettingen i PR #44 og avslutningen av story 2.7 i PR #45, som bare endrer loggene og `sprint-status.yaml` (story 2.7 `done`). CI-kjøring nr. 84 passerte på PR-en. Claude flettet den på samme måte (`3a3319a`, flettet 27. november kl. 14.42, foreldre `5844e51` og `cfdcc84`), og CI-kjøring nr. 85 på `main` passerte (1059 tester). Windows-jobben kjører ikke for PR-er som bare endrer dokumenter.
* Brukerens øvrige prompter i økta (fra eksporten): spørsmålet om `DisallowedHost` på iPhonen med ønsket om en trygg, midlertidig løsning uten permanente kodeendringer og dokumentasjon av hindringen i QA-loggen; meldingen om at de manuelle testene var gjennomført, med kravet om å ikke oppgi ubekreftede versjoner eller skjermtester som bestått; ønsket om å føre inn Safari ved 820 × 1180 og 404 som Testbedrift B mot 10012, maskere IP-adressen og forklare `PROGNOSE_LAN_HOST` i README, med godkjenning av personvernskanning og tre commits; godkjenningen av push og PR med alle 29 funn og kontroll av CI og Windows før fletting; kravet om å kontrollere de ikke-verifiserte punktene mot akseptkriteriene og skille obligatoriske fra valgfrie kontroller; meldingen om at Safari ved 1366 × 768 var bestått; og kommandoen `/export` med godkjenning av commit, push og fletting av den siste dokumentasjons-PR-en etter beståtte kontroller. Brukeren ba om at story 2.8 ikke startes.
* Sesjonseksporten `sessions/2-7-2026-11-27.txt` ble maskert (`~/G40-lyamouri` i toppteksten og de absolutte stiene til prosjektmappen ble `<project-root>`, og Wi-Fi-adressen ble `172.20.10.x`; alt annet er uendret, kontrollert mot en kopi med `diff`: 19 linjer er endret). Skanningen før og etter maskeringen (stier, e-poster, nøkler, passord, brukernavn, maskinnavn, midlertidige mapper, IP-adresser og telefonnumre) fant ingenting mer etter maskeringen. Linjen om innloggingens utløp i toppen er uendret, som i de andre eksportene.
* Claude kontrollerte dokumentasjonen mot eksporten: promptene, beslutning 1 til 4, KI-bruken, de 29 funnene i 21 grupper (eksporten viser at Blind Hunter meldte 11 funn og at Verification Gap ikke fant noe; tallene fra Edge Case Hunter og Acceptance Auditor står i spesifikasjonen, ikke i eksporten), 50 og 54 mutasjoner (fra sluttrapporten i eksporten), testtallene (1058 lokalt og 1059 i CI), modellen (Sonnet 5.5 i toppteksten) og godkjenningene var ført. To rettelser: midt i økta sa Claude at «fire funn er triagert og rettet», men 6 er rettet, og dokumentene sa at «nivået brukeren ba om» ikke var bekreftet, mens prompten ikke oppgir noe nivå. Granskerne var underagenter av typen `general-purpose` uten satt modell eller nivå. Skjermtestene i Safari er ført som utført i Safaris responsive visning (ikke en ekte enhet), og bare iPhone 13-testen er en test på en ekte enhet. Eksporten og denne oppdateringen er den siste dokumentasjons-PR-en for story 2.7. Story 2.8 er ikke startet.

**Status:** Story 2.7 er bygd, testet og gjennomgått på grenen `story/2-7-show-what-to-order-and-whether-to-trust-it-on-the-product-screen`, og er kontrollert av brukeren i Safari på Mac og på en ekte iPhone 13 (med de manglene som står i QA-loggen). Story 2.7 er flettet i `main` (`5844e51`), og sesjonseksporten og den siste dokumentasjons-PR-en gjenstår.

### 27. november 2026 – Story 2.8: produktlisten i R-12-rekkefølge og innstillingslinjen

* Brukerens instrukser (sammendrag; originalene står i sesjonseksporten når den er eksportert): starte BMAD story 2.8 med Sonnet 5.5 på nivået High etter prosjektkravene, arkitekturen, sensorveiledningen og rutinene fra Opus; arbeide selvstendig og effektivt med kvalitet først; dokumentere prompter, beslutninger, faktisk modellbruk, KI-arbeid, tester og godkjenninger fortløpende; bruke alle fire uavhengige, skrivebeskyttede granskere i BMAD Code Review og gjennomføre mutasjonstesting; kontrollere akseptkriteriene og hvilke manuelle tester som er obligatoriske, slik at de gjøres før avslutning; kontrollere dokumentasjon og testtall mot faktiske resultater før commit; unngå gjentesting, unødvendige endringer og dobbeltarbeid; legge fram nødvendige beslutninger før implementeringen; ingen commit eller push uten godkjenning. Etter spesifikasjonen: svar på tre spørsmål (1 A: en ryddig kolonne på `/produkter/` til story 2.11; 2 A: måle NFR-8 med 50 produkter på 104 uker, helst på en isolert testdatabase i stedet for å opprette og slette en bedrift i den vanlige databasen, og ikke endre eksisterende data; 3: behold spesifikasjonen samlet), godkjenning av de øvrige designvalgene og beskjed om å fortsette med implementeringen. Etter reviewen: valg A for kortet uten prognose («Følg mockupen: vis den røde årsaken og tillitsmerket «Lav» uten å gjenta forklaringen»), med krav om å dokumentere beslutningen og avviket fra akseptkriteriets ordlyd og oppdatere testene.
* Startet story 2.8 med `bmad-build` (Sonnet 5.5, bekreftet av økta; nivået «High» som brukeren ba om, vises ikke av økta og er ikke bekreftet). `main` var ren (`aa9a900`). Epic 2-konteksten ble brukt som gyldig, som i story 2.6 og 2.7. Claude undersøkte koden (loaderen, `build_overview`, malene, stilarket, testene) og UX-kravene (UX-DR7, 15 til 18 og 44, mockupen og meldingskatalogen) og la fram spesifikasjonen med tre åpne spørsmål (utseendet på `/produkter/` til story 2.11, hvordan NFR-8 måles, og størrelsen på omtrent 2 000 tokens). Seed-filene, modellene, migreringene og skriptet er uendret.
* Claude laget grenen `story/2-8-list-the-products-in-r-12-order` og bygde inline: `explanation/product_list.py` og `explanation/settings_bar.py`, `card_reason` i `explanation/trust.py`, `settings` i lasteren, `list_context`, `label_context` og `header_context` med innstillingslinjen i `web/views.py`, og malene `_product_list.html` (kort og rader), `_settings_bar.html`, `products.html`, `product.html` og `base.html`, og stilarket (tabellreglene er borte). Stand-in-regningen av R-8 i `tests/test_seed_data.py` er erstattet av en test mot kjernen i `tests/test_trust_seed.py` (restpunktet fra story 1.6). To nye testfiler (`test_product_list.py` med 24 tester og `test_settings_bar.py` med 11), og testene av listen, berøringsmålene og to-konto-testen er tilpasset.
* Skjermtester og NFR-8: Claude tegnet seks seed-sider til statisk HTML og målte dem i hodeløs Chrome 120 (gammel modus) ved åtte størrelser, 48 målinger uten sidelengs rulling, med innstillingslinjen som brytes (38, 62, 112 og 162 px). Ved 1366 × 640 slutter tillitspanelene ved 381 til 469 px av 640. Med 50 produkter på 104 uker bruker oversikten 6 spørringer, som med 3 produkter. Testklienten brukte 26 ms median, og over HTTP mot en midlertidig database `prognose_nfr8` ved siden av den vanlige brukte siden 32 til 43 ms. Den vanlige databasen var uendret (2 bedrifter, 62 produkter, 5 016 uker før og etter), og `prognose_nfr8` ble slettet. Dette er ikke Safari og ikke en ekte telefon, og NFR-8-håndsjekken er brukerens.
* Mutasjonstest: 41 mutasjoner før reviewen, alle fanget. Etter rettingene 45 mutasjoner i siste kjøring: 43 fanget, én som ikke lenger passet koden og én ekvivalent mutant, og begge ble skrevet om mot den endrede koden og fanget. En kjøring ble stoppet fordi en ny test feilet fra start, og en fil ble gjenopprettet for hånd før kjøringen ble gjentatt fra rent utgangspunkt.
* BMAD Code Review med fire uavhengige, skrivebeskyttede granskere (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor, som underagenter av typen `general-purpose` med `model: "sonnet"`). 30 funn i 23 grupper: 5 rettet, 1 avgjort av brukeren (AA-3, kortet uten prognose), 1 utsatt (teksten for en bedrift uten produkter peker på `load_seed`, til `deferred-work.md`) og 16 avvist. Hashene av alle endrede og nye filer var identiske før og etter. Prompten til Acceptance Auditor hadde en plassholder i stedet for stien til diffen, og ble rettet med en melding før agenten rapporterte.
* Dokumentene er oppdatert: spesifikasjonen (avgjørelsene, avviket fra kriteriets ordlyd, notatene og triage-loggen), statustabellen (FR-24 delvis bygd, og FR-2, FR-8, FR-19 og FR-20; en gammel feil i et testnavn fra story 2.6 er rettet), QA-loggen (skjermmålingene og feilene fra byggingen og reviewen), KI-styringsloggen (tilfelle 45), `deferred-work.md` og `sprint-status.yaml` (story 2.8 `review`).
* Claude kontrollerte dokumentasjonen mot de faktiske kjøringene før commit. Tallene er hentet fra de siste kjøringene: 1099 tester består og 1 hoppes over (Docker) lokalt, mot 1058 og 1 før storyen; `ruff check` og `ruff format --check` er rene, og `makemigrations --check` finner ingen endring. CI-kjøringen har én test mer (Docker-sjekken kjører i CI), så CI-tallet føres etter kjøringen og ikke før.
* Før de manuelle testene ba brukeren Claude kontrollere at NFR-8-skriptet fortsatt fantes, at det bare oppretter og sletter den isolerte databasen, og at den vanlige databasen ikke berøres, og få én trygg kommando uten at kode, commit eller push ble endret. Claude leste skriptene på nytt (bare `DROP` og `CREATE` av `prognose_nfr8`, `DATABASE_URL` satt bare for `start`, og en `assert` på databasenavnet før noen skriving) og kontrollerte med bare lesing at `prognose` hadde 2 bedrifter, 62 produkter og 5 016 uker og at ingen server kjørte. Kommandoen var `bash <sti>/nfr8.sh start` i et eget terminalvindu.
* Brukeren meldte de manuelle testene som bestått (ført nøyaktig i QA-loggen): Safari i responsiv visning ved 1366 × 768, 820 × 1180, 390 × 844 og 320 × 844 for Testbedrift A og B, ekte iPhone 13 (Testbedrift A: kortene for 10012 og 10040 og raden for Malertape 25 mm åpnet riktig produktside), og NFR-8 på den isolerte databasen (Safari viste 123 ms for `/produkter/` og 142 ms totalt; serveren stoppet og `prognose_nfr8` slettet). Claude kontrollerte etterpå, bare ved lesing, at databasene er `postgres` og `prognose`, at `prognose` er uendret og at ingen server kjører. Versjonene av Safari, macOS og iOS, produktnumrene i Safari, Testbedrift B på iPhonen og Tab-rekkefølgen er ikke meldt og står ikke som bestått.
* Claude kontrollerte reviewfunn (30 i 23 grupper: 5 rettet, 1 avgjort av brukeren, 1 utsatt, 16 avvist), mutasjoner (41 før reviewen og 45 i siste kjøring, alle fanget eller forklart), testtall (1099 og 1 hoppet over) og personvern (se QA-loggen og commit-forslaget) mot de faktiske kjøringene før commit-forslaget. Brukeren ba om samlet status og commit-forslag og at story 2.9 ikke startes.
* Brukeren godkjente de tre commitene i foreslått rekkefølge, med krav om å føre kodehashen inn i QA-loggen og KI-styringsloggen, kontrollere at de endelige mutasjonsresultatene og alle 30 funn var dokumentert (inkludert den ekvivalente mutanten og det utsatte funnet), og ikke pushe eller lage PR før neste godkjenning. Claude kontrollerte med et skript at alle 30 funn-ID-ene står i triage-loggen (23 grupper: 5 rettet, 1 intent_gap, 1 utsatt, 16 avvist) og at mutasjonstallene (41 og 45, med den ekvivalente mutanten) står i spesifikasjonen, QA-loggen, KI-styringsloggen og arbeidsloggen. Koden og testene er committet i `371715e`; hashen er ført i QA-loggen og KI-styringsloggen.

* Brukeren godkjente SSH-push og PR og ba om at alle tre commits var med, at alle 30 funn kom med beslutninger og commit-hasher i PR-en, at flettingen kom først når CI og Windows var grønne på siste commit, og at flettelogg, sprintstatus, arbeidslogg og de faktiske CI-testtallene ble ført etterpå. Claude pushet grenen over SSH (ingen workflow-filer er endret, men SSH er den etablerte rutinen) og kontrollerte at hodet på remote var `4c11e8a`, med alle tre commitene. PR #47 ble opprettet, og en kommentar har alle 30 funnene i 23 grupper med beslutning og commit: 5 rettet (`371715e`), 1 avgjort av brukeren (AA-3, `371715e` og `f39da2c`), 1 utsatt (BH-1, `f39da2c`) og 16 avvist uten kodeendring. CI-kjøring nr. 88 (1100 tester og Ruff, siden Docker-sjekken kjører i CI) og Windows-kjøring nr. 23 passerte på `4c11e8a`.
* Flettet PR #47 etter at begge kontrollene var grønne, på samme måte som PR #44: `git merge --no-ff` lokalt, uten squash eller rebase, og med noreply-adressen som forfatter. Innholdet i `main` er identisk med PR-hodet. `main` ble pushet over SSH, og GitHub viser PR #47 som flettet 27. november kl. 20.36 med `9c02d14` som merge-commit (foreldre `aa9a900` og `4c11e8a`). CI-kjøring nr. 89 på `main` passerte (1100 tester og Ruff). Grenen `story/2-8-list-the-products-in-r-12-order` er beholdt.
* Oppdaterte loggene med flettingen i PR #47 og avslutningen av story 2.8 i PR #48, som bare endret loggene og `sprint-status.yaml` (story 2.8 `done`). CI-kjøring nr. 90 passerte på PR-en (`2174fd5`). Claude flettet den på samme måte (`06a8b3d`, flettet 27. november kl. 20.40, foreldre `9c02d14` og `2174fd5`), og CI-kjøring nr. 91 på `main` passerte (1100 tester). Windows-jobben kjører ikke for PR-er som bare endrer dokumenter.
* Brukeren kjørte `/export` til `.logs/mounia-03/sessions/2-8-2026-11-27.txt` og ba Claude maskere eksporten, gjøre personvernkontroll før og etter, sammenligne eksporten med arbeidsloggen, QA-loggen, KI-styringsloggen, spesifikasjonen og sesjonsloggen, rette bare dokumenterte avvik, føre inn PR #48 og CI nr. 90 og 91, samle eksporten og de siste oppdateringene i én PR, og godkjente commit, SSH-push og fletting etter beståtte kontroller, med bekreftelse av grønn CI på `main` og at lokal `main` er ren og synkronisert. Brukeren ba om at story 2.9 ikke startes og at det ikke lages ekstra PR-er bare for å føre den siste flettingen.
* Eksporten er maskert: toppteksten (`~/G40-lyamouri`), fem absolutte stier til prosjektmappen og to stier til arbeidsmappen for midlertidige filer (de ble `<project-root>` og `<scratchpad>`, og et linjeskift midt i den siste stien ble rettet slik at en del av økt-ID-en ikke står igjen). Ti linjer er endret, og alt annet er uendret (kontrollert mot en kopi av råeksporten). Skanningen før maskering fant 8 linjer med stier, 7 med brukernavnet og økt-ID-en i dem og `noreply@anthropic.com` og `127.0.0.1` (greit); etter maskering er det null treff på stier, brukernavn, økt-ID, nøkler, e-postadresser (bortsett fra `noreply@anthropic.com`), IP-adresser (bortsett fra `127.0.0.1`) og telefonnumre. Passordene i eksporten er `nfr8-test`, engangspassordet til den slettede NFR-8-databasen, og seed-bedriftenes offentlige testpassord fra README (`testbedrift-a` og `testbedrift-b`, som i eksporten fra story 2.7); ingen av dem er hemmelige.
* Claude kontrollerte dokumentasjonen mot eksporten: promptene (alle brukerens meldinger fra oppstarten til godkjenningen av flettingen), avgjørelsene (de tre spørsmålene, de øvrige designvalgene og valg A), modellbruken (toppteksten viser Sonnet 5.5, og nivået «High» er ønsket og ikke bekreftet), alle 30 funn (Blind Hunter 12, Edge Case Hunter 11, Verification Gap 0 hull og 2 andre, Acceptance Auditor 5, som rapportene i eksporten viser fullt ut), mutasjonsresultatene (41, 45 og 43 av 45 med den ekvivalente mutanten), de manuelle testene (ordrett som brukeren meldte dem), CI-tallene og godkjenningene. Fem avvik mellom det som ble sagt i chatten og dokumentene er ført som en rettelse i QA-loggen (41 mutasjoner og ikke 42, fem rettede grupper og ikke «seks ting», granskerne startet som bakgrunnsagenter og ikke «blokkerende», modellen bekreftet men nivået ikke, og at økta ble komprimert slik at verktøykallene vises sammenslåtte). Ingen annen dokumentert påstand var feil.
* Eksporten og denne oppdateringen er den siste dokumentasjons-PR-en for story 2.8. Flettingen og CI-kjøringen på `main` for denne PR-en føres ikke i repoet, for å unngå en ekstra PR; de meldes bare i chatten. Story 2.9 er ikke startet.

**Status:** Story 2.8 er bygd, testet, mutasjonstestet, gjennomgått og kontrollert av brukeren i Safari og på en ekte iPhone 13 (med de manglene som står i QA-loggen). Den er flettet i `main` (`9c02d14`), CI på `main` er grønn med 1100 tester, og flettingen er ført (PR #48, `06a8b3d`). Sesjonseksporten er maskert og ført inn, og story 2.8 er avsluttet.

### 28. november 2026 – Story 2.9: arbeidsarket «Slik er tallene regnet ut»

* Brukerens instrukser (sammendrag; originalene står i sesjonseksporten når den er eksportert): kontrollere at lokal `main` er ren og synkronisert, lese sprintstatus, Epic 2-konteksten og kravene til story 2.9 og legge fram storyen, nødvendige valg og planen før filer endres; godkjenne de tre forslagene og planen; opprette grenen, oppdatere sprintstatus og skrive en samlet BMAD-spesifikasjon; godkjenne de seks avklaringene og spesifikasjonen, og kreve at statusmerkene tydelig skiller mellom uvanlige uker som brukes og uker som holdes utenfor; sette spesifikasjonen til `ready-for-dev`, gjennomføre implementeringen og de automatiske testene, oppdatere dokumentasjonen, gjennomføre Code Review med fire skrivebeskyttede granskere og stoppe før manuell testing; ingen commit eller push uten godkjenning; bruke SSH ved senere push, som i story 2.8.
* Startet story 2.9 med Sonnet 5.5 (bekreftet av økta). `main` var ren og identisk med `origin/main` (`9aec086`). Claude leste sprintstatus, Epic 2-konteksten, kravene i `epics.md` (FR-7, FR-10, FR-12, FR-15, FR-16, FR-35 og UX-DR28 til UX-DR30 og 42), regnearket (E1 til E4, E6 og E21 og produktene), mockupen og koden, og la fram valg og plan. Brukeren godkjente de tre forslagene (kolonnene `sales` og `stockout_weeks` på `ProductResult`, ordlyden «Holdt utenfor: uke 38 og 39 (utsolgt), uke 42 (uvanlig).» med «[3] uker brukt i beregningen», og årstall på hele listen når den når før de siste 12 ukene).
* Claude laget grenen `story/2-9-show-how-the-forecast-and-the-order-quantity-were-calculated` fra ren `main`, satte story 2.9 til `ready-for-dev` i `sprint-status.yaml` og skrev spesifikasjonen med seks avklaringer (blant dem at «(lageret dekker behovet)» bare står når mengden er 0 og lageret er over 0, og at tallet i «uker brukt i beregningen» er antall uker brukt i prognosen). Brukeren godkjente dem alle, og la til at merkene skal skille en uvanlig uke som brukes fra en som holdes utenfor. Spesifikasjonen ble endret med brukerens godkjenning (to merker: «uvanlig» og «uvanlig, holdt utenfor», med ulike ord, former og kantlinjer; se Spec Change Log).
* Claude bygde inline: `sales` og `stockout_weeks` på `ProductResult`, `horizon_column_label`, `week_item`, `week_list` og `factor` i `display.py`, `explanation/worksheet.py`, `_worksheet.html`, kontekst i `views.py`, stilarket (tokens bare), og meldingskatalogen og endringsloggen i `EXPERIENCE.md`. Tre eksisterende tester ble endret fordi arbeidsarket er nytt (overskriftene, de to nye tabulatorstoppene og at resultatet nå viser salget i utsolgte uker). 92 nye tester (`test_worksheet.py` med 51), og alle forventede verdier leses fra regnearket via `answer_key` og `answer_key_reader`.
* Sjekker: 1191 tester består og 1 hoppes over (Docker) lokalt, mot 1099 og 1 etter story 2.8; `ruff check` og `ruff format --check` er rene, og `makemigrations --check` finner ingen endring. Mutasjonstest: 21 mutasjoner før reviewen og 7 etter rettingene, alle fanget, og filene ble sammenlignet med hash. Hodeløs Chrome 120: 36 målinger (seks sider, seks størrelser), ingen sidelengs rulling.
* BMAD Code Review med fire uavhengige, skrivebeskyttede granskere (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor, som underagenter av typen `general-purpose` med `model: "sonnet"`). 37 funn i 22 grupper: 8 rettet, 1 avgjort av brukeren (AA-1: matriseraden «One calculation week» og entallet, som R-10 gjør umulige; brukeren valgte alternativ A, ingen forsvarsgren), ingen utsatt og 13 avvist. Fingeravtrykket av arbeidstreet var identisk før og etter. Prompten til Verification Gap hadde en skrivefeil i stien til diffen og ble rettet med en melding før agenten rapporterte.
* Dokumentene er oppdatert: spesifikasjonen (notater, endringslogg og triage-logg), statustabellen (FR-7, FR-10 og FR-12 bygd, FR-35 delvis bygd, og FR-15, FR-16, FR-17 og FR-25), QA-loggen (skjermmålingene og feilene fra byggingen og reviewen), KI-styringsloggen (tilfelle 46), `EXPERIENCE.md` og `sprint-status.yaml` (story 2.9 `review`). `deferred-work.md` er uendret, fordi ingenting ble utsatt. Kodehashen `019114c` er ført i QA-loggen, KI-styringsloggen og endringsloggen til `EXPERIENCE.md` etter den første commiten.
* Brukeren valgte alternativ A for AA-1 (ingen død kode). Claude førte beslutningen og begrunnelsen i spesifikasjonen (endringsloggen, triageloggen, den frosne matrisen og notatene), QA-loggen, KI-styringsloggen og denne loggen; ingen kode er endret. Claude sjekket at databasen `prognose` var uendret (2 bedrifter, 62 produkter, 5 016 uker, standardinnstillinger) og startet utviklingsserveren på `http://127.0.0.1:8000/` for brukerens manuelle test i Safari. Claude gjorde ikke testene selv og åpnet ikke Safari.
* Brukeren gjennomførte de manuelle testene 28. november (ført nøyaktig i QA-loggen): Safari på Mac for Strøsand 25 kg ved fire bredder og for 10025, 10040, 20005 og 20002, og den ekte iPhone 13 (iOS 27.0.1, oppgitt av brukeren) for alle fem produktene. Claude flyttet serveren fra `127.0.0.1` til nettverksadressen for telefonen (`PROGNOSE_LAN_HOST` og `0.0.0.0:8000`; adressen er ikke ført i dokumentene), og stoppet den etterpå. Claude leste macOS 15.6.1 og den installerte Safari 18.6 fra systemet; Safari-versjonen som kjørte testene, er ikke oppgitt av brukeren. Det som ikke er meldt (visningstype, bredder for fire av produktene, rulling av scenariotabellen, Tab-rekkefølgen og skjermbildene) står som «Ikke bekreftet» i QA-loggen. Testdataene ble ikke endret.
* Brukeren godkjente tre commiter i foreslått rekkefølge, med krav om at kodehashen føres inn i dokumentene, at sesjonsloggen og `issues.md` fullføres i den tredje commiten, og at alle 37 funn, AA-1-beslutningen, de faktiske testresultatene og personvernkontrollen er dokumentert. Koden, testene og meldingskatalogen er committet i `019114c`, og hashen er ført i QA-loggen, KI-styringsloggen og endringsloggen til `EXPERIENCE.md`. Før commitene skannet Claude de tilføyde linjene etter stier, brukernavn, e-postadresser, IP-adresser, økt-ID-er og nøkler uten treff (nettverksadressen til telefonen er ikke ført i dokumentene), og kontrollerte at alle 37 funn-ID-ene (13 fra Blind Hunter, 13 fra Edge Case Hunter, 2 fra Verification Gap og 7 fra Acceptance Auditor) står i triage-loggen i 22 grupper: 8 rettet, 1 avgjort av brukeren (AA-1), ingen utsatt og 13 avvist.
* Brukeren godkjente SSH-push og PR. Claude pushet grenen over SSH (ingen workflow-filer er endret, men SSH er den etablerte rutinen) og kontrollerte at hodet på remote var `8ffa2af`, med alle tre commitene. PR #50 ble opprettet, og en kommentar har alle 37 funnene i 22 grupper med beslutning og commit: 8 rettet (`019114c`), 1 avgjort av brukeren (AA-1, alternativ A, ført i spesifikasjonen i `f4485d7`) og 13 avvist uten kodeendring. CI-kjøring nr. 94 (1192 tester og Ruff, siden Docker-sjekken kjører i CI) og Windows-kjøring nr. 24 passerte på `8ffa2af`.
* Brukeren godkjente fletting. Claude flettet PR #50 på samme måte som PR #47: `git merge --no-ff` lokalt, uten squash eller rebase, og med noreply-adressen som forfatter. Innholdet i `main` er identisk med PR-hodet. `main` ble pushet over SSH, og GitHub viser PR #50 som flettet 28. november kl. 12.40 med `0fb5391` som merge-commit (foreldre `9aec086` og `8ffa2af`). CI-kjøring nr. 95 på `main` passerte (1192 tester). Lokal `main` er ren og identisk med `origin/main`. Grenen `story/2-9-show-how-the-forecast-and-the-order-quantity-were-calculated` er beholdt.
* Dokumentasjonen er oppdatert med flettehashen, CI-resultatene og story 2.9 `done` i `sprint-status.yaml` (spesifikasjonen `done`), og samlet i den siste dokumentasjons-PR-en sammen med sesjonseksporten, som venter på at brukeren kjører `/export` og at Claude maskerer den. Flettingen og CI-kjøringen på `main` for den PR-en føres ikke i repoet, for å unngå en ekstra PR. Story 2.10 er ikke startet.
* Brukeren kjørte `/export` til `.logs/mounia-03/sessions/2-9-2026-11-28.txt` og ba Claude maskere eksporten, gjøre personvernkontroll før og etter, sammenligne den med spesifikasjonen, QA-loggen, arbeidsloggen, KI-styringsloggen og sesjonsloggen, rette bare dokumenterte avvik, samle eksporten og de siste dokumentoppdateringene i én commit og én PR, bruke SSH ved push og vente på godkjenning før fletting. Eksporten er maskert: ti linjer er endret (toppteksten, to stier til prosjektmappen, den midlertidige arbeidsmappen som var brutt over to linjer, og fem steder med nettverksadressen til Mac-en under iPhone-testen); skanningen etter maskering gir null treff på stier, brukernavn, økt-ID-er, private IP-adresser og nøkler. De offentlige testpassordene fra README står i eksporten, som i story 2.7 og 2.8.
* Claude sammenlignet dokumentene med eksporten: de 10 av brukerens meldinger fra oppstarten til godkjenningen av flettingen, avgjørelsene (de tre forslagene, de seks avklaringene, AA-1 alternativ A og kravet om to merker for uvanlige uker), modellbruken (Sonnet 5.5 bekreftet av toppteksten, granskerne kjørt som `sonnet`-alias), alle 37 funn, mutasjonene (21 og 7), testtallene (1191 og 1 hoppet over lokalt, 1192 i CI), de manuelle testene (ordrett som brukeren meldte dem), PR #50, flettehashen `0fb5391`, CI nr. 94 og 95 og Windows nr. 24. Fem avvik ble ført som rettelse i QA-loggen (ni av ni mutasjoner mot 7 av 7, Blind Hunter som skrev 12 men listet 13, Verification Gap som skrev tre hull men slo sammen det tredje, tidspunktet på `last_updated` som lå nesten to timer fram i tid og ikke «rundt 12.30», og at eksporten viser verktøykallene som sammendrag). Ingen annen dokumentert påstand var feil.

**Status:** Story 2.9 er bygd, testet, mutasjonstestet og gjennomgått på grenen, og kontrollert av brukeren i Safari og på en ekte iPhone 13 (med de manglene som står i QA-loggen). Den er flettet i `main` (`0fb5391`) via PR #50, CI på `main` er grønn med 1192 tester, og AA-1 er avgjort (alternativ A). Sesjonseksporten og den siste dokumentasjons-PR-en gjenstår.

### 28. november 2026 – Story 2.10: diagrammet «Hva skjer med salget?» og tekstalternativet

* Brukeren ba Claude starte story 2.10 etter 2.9: kontrollere at `main` var ren og lik `origin/main` (`bd4de17`), lese sprintstatus, Epic 2, kravene til 2.10, designfilene og tidligere beslutninger, og presentere storyen, valgene og en plan uten å endre filer. Claude la fram tre valg: ordlyden til sammendraget og tegnforklaringen i meldingskatalogen, formen på en uvanlig uke som holdes utenfor, og bredden og aksetettheten for 104 uker.
* Brukeren godkjente de tre valgene slik Claude anbefalte dem (ordlyden i katalogen med endringslogg, hul rav trekant for en uvanlig uke som holdes utenfor, og minst 12 px mellom ukene) og planen, og ba om grenen fra ren main, sprintstatus `in-progress` og én samlet BMAD-spesifikasjon. Subagenter brukes bare til de fire skrivebeskyttede BMAD-granskerne, og bare ny og berørt funksjonalitet testes. Commit og SSH-push skjer først etter godkjenning, og story 2.11 starter ikke før 2.10 er helt avsluttet.
* Claude laget grenen `story/2-10-show-the-sales-history-and-the-forecast-in-a-chart-also-as-text` fra `bd4de17`, satte story 2.10 til `in-progress` i `sprint-status.yaml` (`epic-2` var allerede `in-progress`) og skrev spesifikasjonen `spec-2-10-show-the-sales-history-and-the-forecast-in-a-chart-also-as-text.md` med status `draft`. Meldingskatalogen i `EXPERIENCE.md` fikk radene for undertittel, tittel, sammendrag, merknad, tabell, tegnforklaring og etiketter i diagrammet, og endringsloggen fikk en rad (hash følger). `DESIGN.md` fikk to setninger om den hule trekanten og bredden. Det finnes ett åpent spørsmål i spesifikasjonen: om `app.js` skal rulle diagramrammen til høyre kant, slik at prognosen vises først for lange historier (anbefalt: ja). Ingen kode, test, commit eller push er gjort.

* Brukeren godkjente spesifikasjonen og valgte alternativ A: skriptet som åpner et langt diagram ved de nyeste ukene. Claude førte valget inn i spesifikasjonen (beslutning 4), i AD-11 og endringsloggen til arkitekturspinen, i `EXPERIENCE.md` og i KI-styringsloggen, og satte spesifikasjonen til `ready-for-dev`. Brukeren ba om bygging, automatiske tester, mutasjoner og BMAD Code Review med fire skrivebeskyttede granskere, uten commit, push eller neste story, og om å stoppe før den manuelle testingen.
* Claude bygde inline, uten subagent: `src/web/chart.py` (geometrien, en ren funksjon), `src/explanation/chart.py` (tekstene), `web/_chart.html`, CSS og `app.js`, og gjorde fire hjelpefunksjoner i `explanation/worksheet.py` og `explanation/trust.py` offentlige ved omdøping, uten endret oppførsel. Tre eksisterende tester ble tilpasset (overskriftslisten, tabulatorstoppene og bold-vekten i tokentesten), og `test_chart.py`, `test_chart_text.py` og tillegg i `test_product_screen.py` kom til. Testene gikk fra 1192 (og 1 hoppet over) til 1274 (og 1 hoppet over), Ruff og `makemigrations --check` er rene.
* Claude tegnet sidene i hodeløs Chrome og så at diagrammet var 10 px bredere enn panelet ved 1366 px, slik at skriptet kuttet aksetittelen. Minstebredden ble satt til 840 (avviket fra den frosne delen er ført i spesifikasjonen og lagt fram for brukeren). 20 målinger ved fire størrelser: siden ruller aldri sidelengs, etikettene er 12 og 13 px, ikonene 14 og 24 px, og rammen åpner ved høyre kant.
* 25 mutasjoner, alle fanget. Fire granskere leste diffen (Blind Hunter 18 funn, Edge Case Hunter 9, Verification Gap 3 og Acceptance Auditor 8): 38 funn i 28 grupper, 13 rettet, 2 utsatt, 1 valg for brukeren og 12 avvist. Kontrollsummen av treet var identisk før og etter. Rettingene fikk 9 nye mutasjoner, alle fanget, og siden ble tegnet og målt på nytt.
* Dokumentasjonen er oppdatert (spesifikasjonen med Review Triage Log, QA-loggen, KI-styringsloggen, statustabellen, `sprint-status.yaml` til `review`, `deferred-work.md` og de åpne punktene). Ingenting er commitet eller pushet.

* Brukeren godkjente alternativ A for AA-1 og AA-4. Claude endret den frosne delen av spesifikasjonen (beslutning 5, geometritallene, tittelen uten prognose og to rader i matrisen) og førte begrunnelsen og godkjenningen i Review Triage Log, Spec Change Log, endringsloggen til `EXPERIENCE.md`, KI-styringsloggen og QA-loggen. Claude pekte også på at reviewrettingen som utelater salget ved en uvanlig uke ved siden av en merket uke ved 12 px avstand avviker fra epicens «med salget» i det sjeldne tilfellet; brukeren har ikke tatt stilling til den ennå.
* Claude kontrollerte arbeidet mot Definition of Done, lærerens tilbakemelding på PRD-en og sensorveiledningens kriterier slik repoet gjengir dem, og førte faktisk etterlevelse og det som ikke er verifisert i QA-loggen. Kontrollen fant 16 tester som bare navnga kravet i modulens docstring (rettet), og at `HEADER_BOTTOM` ikke ble brukt i koden (nå brukt av `VALUE_TOP`). Ikke verifisert: den originale sensorveiledningen (ligger ikke i repoet), CI, den synlige fokusringen, skjermleser og kontrast med verktøy. Etter de to siste små endringene ble bare de to chart-testfilene (63 tester) og Ruff kjørt på nytt.
* Claude gjorde appen klar for den manuelle testen: databasen er seedet (Testbedrift A 30 produkter og B 32), og `runserver --insecure 127.0.0.1:8000` kjører. En røyktest over HTTP logget inn som begge bedrifter og hentet sju produktsider med diagrammet (riktig antall markører og seks tegnforklaringer), og de statiske filene og `app.js` ble levert.

* Brukeren utførte de manuelle testene i Safari på Mac 28. november og meldte at 10012 (320, 390, 820 og 1366 px), 10004, 10025, 10040, 20006 og 20018 fungerte, med bekreftet fokusring på tabellkontrollen og diagramrammen, bortsett fra at 10012 ved innlasting viste eldre uker i stedet for prognosen (manuell rulling virket). Den ekte iPhone-testen utgikk denne gangen og er ikke ført som utført. Resultatene og avvikene er ført i QA-loggen, spesifikasjonen (Review Triage Log, MT-1 og MT-2) og KI-styringsloggen.
* Claude undersøkte rullingen: den kjørende serveren leverer `app.js` og `app.css` bare med `Last-Modified`, uten `Cache-Control` eller `ETag`, og `app.js` var sist endret for dager siden mens stilarket var endret minutter før. Det forklarer at Safari viste det nye diagrammet med et eldre script. Årsaken er den mest sannsynlige og ikke bevist i Safari. Rettelsen: en `asset`-tagg gir stilarket og scriptet filens endringstid som versjon i adressen, scriptet ruller både ved kjøring og når siden er lastet (og lar en leser som har rørt siden være i fred), og en atferdstest kjører det ekte scriptet i `node`.
* Claude avklarte salget ved tette uvanlige uker mot epicen: kriteriet i `epics.md` og DESIGN.md krever «med salget», så reviewrettingen som skjulte tallet ble erstattet. Tallet står nå alltid synlig, på første side der det ikke dekker en annen markør (kollisjonskontroll), med tester og mutasjoner. De to nabotrekantene overlapper fortsatt med 8 px ved 12 px steg, som designets 20 px brede trekant gjør uunngåelig.
* Spesifikasjonen, AD-11 (med endringslogg), DESIGN.md, `EXPERIENCE.md`, statustabellen, `deferred-work.md` og QA-loggen er oppdatert. Hele testpakken ble kjørt én gang etter de siste kodeendringene (1276 bestod og 1 hoppet over), Ruff og `makemigrations --check` er rene, personvernskanningen av 2521 tilføyde linjer ga null treff, og sidene ble målt på nytt i hodeløs Chrome (24 målinger). Serveren kjører på 127.0.0.1:8000 for brukerens nye kontroll.

* Brukerens retest i Safari bestod: Testbedrift A, produkt 10012, vanlig Cmd + R, grafen åpnet ved uke 45 med prognosen for uke 46 til 48 synlig uten manuell rulling. Resultatet er ført i QA-loggen, spesifikasjonen (MT-1 lukket), KI-styringsloggen og statustabellen. Retesten støtter, men beviser ikke, at hurtigbufferen var årsaken.
* Claude lukket reviewpunktene: alle funn har en lukket rute (13 rettet, 2 utsatt, AA-1 og AA-4 avgjort, 12 avvist, MT-1 og MT-2 rettet og kontrollert), også FR-16 (salget ved hver uvanlig uke, som epicen krever). Claude kontrollerte faktisk BMAD-bruk mot lærerens tilbakemelding og sensorgrunnlaget og førte det i QA-loggen: `bmad-build` og `bmad-code-review` ble ikke startet som skiller, men fulgt for hånd i innhold og artefakter, underagentene var `sonnet`-alias og kjørte i bakgrunnen, og rettingene ligger i én commit i stedet for én per funn. Den originale sensorveiledningen ligger ikke i repoet.
* Brukeren godkjente de tre lokale commitene i rekkefølgen kode og tester (`4be47a7`), spesifikasjon og dokumenter, og sesjonslogg. Serveren er stoppet. Ingen SSH-push, pull request eller ny story uten ny godkjenning.

* Før SSH-push ba brukeren om at BMAD-arbeidsflyten og lærerkravene sikres. Claude kjørte `bmad-code-review` som skille på grenen slik den er committet (19 filer, 2677 linjer, claims-fil fra commit-meldingene), med fire underagenter som arvet øktas modell (`claude-sonnet-5-5`). De stoppet på en rate limit og ble gjenopptatt; treet var uendret. 31 funn i 22 grupper: 2 valg for brukeren, 6 rettinger, 5 utsatt og 9 avvist. Triagen står i spesifikasjonen («Review Triage Log, second pass») og de utsatte funnene i `deferred-work.md`.
* Claude leste lærertilbakemeldingene (PRD-en og briefen i sin helhet, de avledede dokumentene delvis) og sjekket de forventningene som gjelder story 2.10. Den originale sensorveiledningen ligger ikke i repoet og er ikke påstått kontrollert. QA-loggen har en tabell over hva som ble gjort manuelt og hva som nå er gjort som skille, og en liste over avvik som ikke kan rettes i ettertid uten å skrive om historikken (én kodecommit i stedet for én per funn, første gjennomgang for hånd, ikke synkron kjøring, sesjonseksport mangler).
* Diagrammets overskrift og øvre kant ble kontrollert over bretten ved 1366 × 640 (FR-25) i hodeløs Chrome.
* Ingenting er rettet i koden, og ingen commit er gjort for denne dokumentasjonen: brukeren avgjør først de to valgene og de seks rettingene, og godkjenner en lokal dokumentasjonscommit.

* Brukeren valgte alternativ A for verdiaksen og godkjente at den frosne teksten rettes til koden, og ba om alle seks rettingene samlet. Claude gjentok verdiaksen ved høyre kant, lot bare berøring inne i diagramrammen stoppe den sene rullingen, rettet kommentarer og docstringer (også fem testdocstringer), og gjorde `node`-testen til en feil i CI i stedet for et hopp. Spesifikasjonen er rettet (frossen tekst, beslutning 7, Code Map, oppgaver, triage med utfall). Alt ligger i `6562cd2` (kode, tester, DESIGN.md og `EXPERIENCE.md`) og i de to neste commitene (spesifikasjon og dokumenter, og sesjonslogg).
* Node i CI: jobben kjører på `ubuntu-24.04`, og runner-imagets dokumentasjon oppgir Node.js 22.23.5. Det er dokumentasjon og ikke en faktisk CI-kjøring. Resten av lærermaterialet er lest (lærerens egne tekster i sin helhet, gruppens analyser delvis) uten nye krav for story 2.10. Hele testpakken ble kjørt én gang på den endelige koden (1278 bestod og 1 hoppet over), Ruff og `makemigrations --check` er rene, 45 mutasjoner er fanget, og personvernskanningen ga null treff.
* (Omgjort samme dag, se under: storyen står på `review` igjen.) Storyen er satt til `done` etter regelen i trinn 6 av BMAD Code Review, men uten pull request, CI og fletting, og uten en tredje review-runde av rettingene. Det avviker fra story 2.8 og 2.9 og er ført i QA-loggen.

* Før SSH-push ba brukeren om at den mulige overlappingen mellom en tresifret akseverdi og det siste prognosepunktet rettes uten å endre resten av grafen, om en målrettet regresjonstest, og om at storyen settes tilbake til `review` til pull requesten er flettet, CI er grønn og avslutningsloggen er ferdig. Claude lot høyre marg vokse bare når merkingene har tre sifre eller mer (31 enheter for tre, 38,5 for fire, 24 som før for ett og to), med to tester og fire mutasjoner (49 til sammen), og så på det tegnede resultatet. Sprintstatusen står på `review` og spesifikasjonen på `in-review`; spesifikasjonen har beslutning 8, og DESIGN.md og `EXPERIENCE.md` har en rad i endringsloggen.
* Hele testpakken ble kjørt én gang etter rettingen (1280 bestod og 1 ble hoppet over, mot 1278), Ruff og `makemigrations --check` er rene, og personvernskanningen av de stagede linjene ga null treff. Rettingen og dokumentasjonen ligger i én lokal commit etter `ad9c88b` (brukeren ba om én commit), og hashen kan ikke stå i dokumentene som er med i den; den står i git-loggen og i sluttmeldingen.

* Brukeren godkjente SSH-push og pull request. Claude kontrollerte at grenen var ren, pushet de sju commitene og opprettet PR #52 mot `main` med sporbarhet til rettingene i `4be47a7`, `6562cd2` og `72d60cd`, en kommentar med alle funn og commit, og en kommentar med CI-resultatet. CI på `72d60cd` er grønn: Tests and Ruff (kjøring 46158878170) med 1281 bestått og ingen hoppet over, og Windows-jobben (46158878072). Node-testen kjørte: `tests/test_app_shell.py` viste 25 bestått (25 samles lokalt), og testen kan ikke hoppes over når `CI` er satt. Gjennomgangen av PR-en fant ingen feil eller vesentlige mangler (28 filer, ingen uvedkommende filer).
* Brukeren valgte å oppdatere dokumentasjonen før fletting. `issues.md`, `deferred-work.md`, QA-loggen, spesifikasjonen og denne loggen er oppdatert med CI-resultatet, og PR-beskrivelsen er oppdatert. Dokumentasjonen ligger i én lokal commit etter `72d60cd`, pushet til samme PR; hashen står i git-loggen og i PR-beskrivelsen.

* Brukeren godkjente fletting av PR #52 dersom alle påkrevde CI-kontroller var grønne på siste commit `0439928`. Claude kontrollerte at begge jobbene (Tests and Ruff og Setup on Windows without Docker) var grønne på `0439928` og at PR-en var `MERGEABLE` og `CLEAN` (det finnes ingen branch protection), og flettet lokalt med `git merge --no-ff` og noreply-adressen, som for PR #50. Flettecommiten er `097a317` (foreldre `bd4de17` og `0439928`; treet er identisk med PR-hodet). `main` ble pushet over SSH, GitHub viser PR #52 som flettet 28. november kl. 16.25, og lokal `main` er lik `origin/main` med ren arbeidskopi. CI på `main` (kjøring 46159775051 på `097a317`) passerte med 1281 bestått og ingen hoppet over, og `tests/test_app_shell.py` viste 25 bestått.
* Storyen er fullført: sprintstatusen og spesifikasjonen er satt til `done` etter flettingen, med grønn CI og avslutningslogg, slik brukeren la til som vilkår. Kjente begrensninger og prosessavvik er bevart i QA-loggen og spesifikasjonen (første gjennomgang for hånd, rettinger i tre commits og ikke én per funn, `bmad-build` ikke kjørt som skille, ikke synkron kjøring av underagenter, den originale sensorveiledningen ikke i repoet, iPhone 13 og VoiceOver ikke testet). Dokumentasjonen og den maskerte sesjonseksporten ligger i en egen dokumentasjons-PR, som for story 2.9. Story 2.11 er ikke startet.

* Brukeren kjørte `/export`, og Claude maskerte og kontrollerte eksporten. Eksporten er `.logs/mounia-03/sessions/2-10-2026-11-28.txt` (3912 linjer). Den ble først lagret med et filnavn som inneholdt skråstreker og havnet i en dyp mappestruktur i prosjektroten; filen ble flyttet til riktig sted og de tomme mappene slettet. Maskeringen endret 13 linjer: toppteksten (`~/G40-lyamouri` ble `<project-root>`), seks absolutte stier til prosjektmappen (`<project-root>`), den midlertidige arbeidsmappen som eksporten har brutt over to linjer (`<scratchpad>`, som også fjernet økt-ID-en), og fem steder med interne agent-ID-er (`<agent-id>`). Skanningen etter maskering gir null treff på stier, brukernavn, økt-ID-er, e-postadresser, private IP-adresser og nøkler. De offentlige testpassordene fra README står i eksporten, som i tidligere eksporter, og utførernavnet `Mounia-03` står der også (tillatt). En kopi av råeksporten er bare lagret utenfor repoet, i den midlertidige arbeidsmappen. Claude sammenlignet den med dokumentasjonen: brukerens 12 meldinger etter `/clear`, alle hasher som står i eksporten finnes i git, testtallene (1276, 1278, 1280 og 1281), funntallene (38 og 31), PR #52 og modellen (`Sonnet 5.5` i toppteksten og `claude-sonnet-5-5` i feilmeldingene fra rate limit). Eksporten viser bare det som står i terminalen, så verktøyresultater er avkortet. Ingen dokumentert påstand var feil.

**Status:** Story 2.10 er `done`: bygd, testet, gjennomgått to ganger, rettet, kontrollert av brukeren i Safari på Mac (iPhone 13 er ikke testet), flettet (PR #52, `097a317`) og CI på `main` er grønn. Den maskerte sesjonseksporten og oppdateringene ligger i den siste dokumentasjons-PR-en.

### 28. november 2026 – Story 2.11: «Denne uken», fremdriftslinjen og søket i produktlisten

* Brukeren ba Claude starte story 2.11 fra ren, synkronisert main (`15399f4`): lese Epic 2, storyen, PRD, arkitekturen, `DESIGN.md`, `EXPERIENCE.md`, lærerens tilbakemeldinger, sensorkriteriene og loggene, kjøre den faktiske `bmad-build`-skillen, og stoppe før commit og push. Claude bekreftet storyen, workflowen og blokkeringene i en første rapport. Brukeren godkjente at underagenter bare brukes til de fire BMAD Code Review-gjennomgangerne, på sesjonens egen modell (Sonnet 5.5) og skrivebeskyttet.
* `epic-2-context.md` var utdatert etter skillens regel (tre planleggingsdokumenter var nyere) og ble oppdatert i hovedsesjonen. Claude skrev spesifikasjonen (omtrent 3 000 tokens, over grensen på 1 600) med fem valg som storyen overlot til bygget: knappen når begge gruppene er tomme, antall segmenter i fremdriftslinjen for en lang gruppe, ordlyden i fremdriftsteksten, at gruppeoppsummeringene og tellingen ikke endres av et søk, og søkeregelen. Brukeren godkjente spesifikasjonen, de fem valgene og den hele størrelsen.
* Claude laget grenen `story/2-11-go-through-the-weeks-products-and-find-a-product-quickly` fra `15399f4` og bygde inline: `explanation/week.py` (ordlyden), `web/search.py`, «Denne uken» og tokolonne-skallet på `/produkter/`, fremdriftslinjen og forrige/neste på produktsiden, søkeskjemaet, tastaturhintet og `app.js` (filtrering mens du skriver, ↑ og ↓, rulleposisjon). `forecasting/`, modellene, migreringene og seed er uendret. Basislinjen var 1280 bestått og 1 hoppet over; bygget endte på 1372. 31 mutasjoner av den nye koden ble alle fanget. Sidene ble tegnet i headless Chrome ved fire størrelser.
* To eksisterende tester ble endret fordi atferden de låste, er erstattet (forbudet mot `sessionStorage` i skriptet og overskriftstesten for enkolonne-siden), og begge er ført i spesifikasjonen og i AD-11.
* Byggets egen review ble kjørt inline som Blind Hunter (sju funn, ett utsatt). Brukeren godkjente to lokale commits (`5d36dcf` kode, tester og planleggingsdokumenter; `9de41a4` spesifikasjon og utsatte punkter).
* BMAD Code Review ble kjørt som skillen `bmad-code-review` med fire uavhengige skrivebeskyttede underagenter (Blind Hunter 14 funn, Edge Case Hunter 10, Verification Gap 3, Acceptance Auditor 7 egne pluss kontrollene brukeren ba om). Resultat: 2 beslutninger, 9 patcher, 0 utsatt, 13 forkastet. Det utsatte funnet fra byggets review (skjermleserannonsering) ble omgjort til en patch: det er et brudd på WCAG 4.1.3 i markupen, ikke et spørsmål om hvordan en skjermleser oppfører seg.
* Brukeren valgte alternativ A for begge beslutningene (serveren beholder alle produktene i siden og skjuler de som ikke treffer, og oversikten får skip-lenken «Gå til Denne uken») og ba om at alle patchene brukes. Claude rettet alt i arbeidskopien: statusområdet med `role="status"`, `hidden` fra serveren, skip-lenken, `pagehide`, det doble landemerket, den døde CSS-regelen, `maxlength`, kommentarene om forskjellene mellom filtrene, hashene i endringsloggene og en test for krokene som skriptet leter etter. 1379 bestått og 1 hoppet over; 17 nye mutasjoner fanget og én likeverdig.

* Rettelsene og loggene ble committet lokalt (`84968a0`, `7396fec`, og sesjonsloggen i `986ffe0`). Claude startet Prognose lokalt mot den eksisterende databasen (Testbedrift A, 1001) for den manuelle testen. Brukeren testet i Safari på Mac og VoiceOver og meldte at «Denne uken»-tallene, søket uten Enter, piltast og Enter, fremdriftslinjen, forrige/neste, rulleposisjonen ved tilbakeknappen, VoiceOver på skip-lenken og søkefeltet, og den automatiske opplesningen av «Ingen produkter passer søket» ved `zzz` besto. Serveren ble stoppet etterpå. Resultatene og det som ikke er prøvd, står i QA-loggen.

* Brukeren godkjente flettingen dersom siste CI var grønn og PR-en `MERGEABLE` og `CLEAN`. PR #54 ble flettet lokalt med `git merge --no-ff` og noreply-adressen (flettecommit `39a7950`, foreldre `15399f4` og `8a6de9e`, treet identisk med PR-hodet) og `main` ble pushet over SSH; lokal `main` er lik `origin/main` med ren arbeidskopi. CI på `main` (kjøring 46172620783) er grønn med 1380 bestått og ingen hoppet over. Et første flettingsforsøk med `git merge -F -` feilet uten å endre noe, og ble gjentatt med en meldingsfil. Sprintstatus og spesifikasjon er satt til `done` etter flettingen, som for story 2.10. Kjente begrensninger og prosessavvik er bevart i QA-loggen og spesifikasjonen (se over). Dokumentasjonen og den maskerte sesjonseksporten ligger i en egen dokumentasjons-PR. Story 2.12 er ikke startet.

* Brukeren kjørte `/export 2-11-2026-11-28.txt`, og Claude maskerte og kontrollerte eksporten. Eksporten er `.logs/mounia-03/sessions/2-11-2026-11-28.txt` (1732 linjer). Maskeringen endret 15 linjer (`~/G40-lyamouri` og 14 absolutte stier ble `<project-root>`), og skanningen etter maskering gir null treff på brukernavn, stier, midlertidige mapper, økt-ID-er, agent-ID-er, nøkler og private IP-adresser. Hasher, modell og PR-nummer i eksporten stemmer med dokumentasjonen, og eksporten viser bare det som står i terminalen (verktøyresultater er avkortet).

**Status:** Story 2.11 er `done`: bygd, testet, gjennomgått av fire uavhengige granskere, rettet, kontrollert av brukeren i Safari på Mac med VoiceOver for det som er meldt (iPhone 13, skriptet slått av, Tab-tasten og VoiceOvers leserekkefølge er ikke testet), flettet (PR #54, `39a7950`), og CI på `main` er grønn. Den maskerte sesjonseksporten og oppdateringene ligger i den siste dokumentasjons-PR-en.

### 29. november 2026 – Opprydding av story 2.11

* Brukeren ba om å fortsette oppryddingen i story 2.11 fra gjeldende `main` (`e939313`): lese åpne punkter i `issues.md`, `deferred-work.md` og QA-loggen, kontrollere dem mot kravene, rette reelle feil, lukke det som kan verifiseres, skille kodefeil, manglende manuelle tester og historiske BMAD-avvik, og ikke commit, pushe, åpne PR, flette, `/clear` eller starte story 2.12 uten godkjenning.
* Claude laget grenen `fix/story-2-11-opprydding`, sorterte punktene og kjørte en kontroll i en ekte nettleser (Chrome 120 over DevTools-protokollen med ekte tastetrykk og klikk, skriptet av og på, 390 × 844 med berøring, tilgjengelighetstreet, Testbedrift A og B). Den fant en reell feil: søke- og innloggingsfeltene hadde 15 px tekst på berøringsskjerm. Claude rettet den med `bmad-build` (oneshot, egen spesifikasjon) og en test som sammenligner spesifisitet.
* Diffen siden `5d36dcf` (patchene fra første review og opprydningen) gikk gjennom `bmad-code-review` med fire skrivebeskyttede underagenter på sesjonens modell. Ingen AC-brudd; åtte grupper småfeil ble rettet (gruppemargen med skjult første gruppe, server-fylt statusregion i node-testen, spesifisitetstesten, ett sted for «ingen treff»-markupen, kommentarer og README som sa for mye, noen testhull), ett forslag ble utsatt (antall treff som statusmelding), og åtte funn ble forkastet med grunn.
* De fire ødelagte ankrene i KI-styringsloggen er rettet. README beskriver nå oversikten og hva som virker uten scriptet. Kontrastene for fargene i story 2.11 er regnet ut.
* `issues.md`: punktet om Tab og rulleposisjon og punktet om andre review-runde er lukket; Safari-, VoiceOver- og iPhone-punktene står åpne fordi Chrome ikke er Safari eller telefonen. Historiske avvik (én commit for alle rettelser, underagenter ikke synkrone og modell ikke bekreftet, original sensorveiledning mangler) er bevart.

**Status:** Story 2.11 er `done` (uendret). Opprydningen er committet lokalt på `fix/story-2-11-opprydding` i seks commits (se KI-styringsloggen), pushet og åpnet som PR mot `main`; den er ikke flettet. Safari, VoiceOver og iPhone 13 gjenstår.

### 29. november 2026 – Manuell Safari-test av story 2.11 og de uavklarte punktene

* Brukeren meldte resultatene av manuell testing i Safari 29.11.2026: skriptet av, «Start med …» og trinn 2, skip-lenken, produkt 10040, Testbedrift B og listen ved 390 og 320 px var bestått; ↓ uten synlig fokus, sidelengs flytting av siden ved 320 px i designmodus, «Produktoversikt» som går til toppen, VoiceOvers leserekkefølge, iPhone 13 og sidelengs rulling ved alle bredder var uavklart. Brukeren ba om en målrettet undersøkelse, oppdatert dokumentasjon og stopp før commit.
* Claude målte i Chrome 120 (ikke Safari) og fant ingen bekreftet feil i appen: fokus og ring etter ↓ virker ved 1280 og 390 px, ingen sidelengs overflyt på noen av 68 sider i begge selskapene ved 320, 390, 820 og 1280 px, «Produktoversikt» åpner en ny side øverst som forventet, og tilgjengelighetstreet følger rekkefølgen i EXPERIENCE.md. Ved 240 px flyter fremdriftslinjen over (under kravet på 320 px).
* Ingen kode eller test ble endret, og ingen BMAD-workflow ble kjørt. ↓ i Safari, sidelengs flytting ved 320 px, VoiceOvers opplesning og iPhone 13 står åpne; for de to første er det gitt to kontroller i Safaris konsoll.

**Status:** Story 2.11 er `done` (uendret). Ukommittert dokumentasjon; ingen push, PR eller fletting.

### 29. november 2026 – Oppfølging i Safari: ↓ og 320 px

* Brukeren meldte fra Safari at tastaturnavigasjonen er bestått (søk på «iss», ↓ to ganger gir blå fokusramme på Isskrape, Enter åpner produkt 10007) og at konsollen ved 320 px viste `[321, 321]` for `scrollWidth` og `innerWidth`. Sidelengs bevegelse ble likevel sett i responsiv designmodus, og årsaken er ikke bekreftet.
* Claude oppdaterte logger og spesifikasjon med resultatene og forbeholdene. Ingen kode eller test ble endret, fordi ingen overflyt er målt og ingen feil er bekreftet. Sidelengs bevegelse, Tab-punktene, rulleposisjon etter klikk, VoiceOver og iPhone 13 står åpne.

**Status:** Story 2.11 er `done` (uendret). Ukommittert dokumentasjon; ingen push, PR eller fletting.

### 29. november 2026 – iPhone 13 og status for avslutning av story 2.11

* Brukeren meldte at iPhone 13 er bestått for innlogging på Testbedrift A, søk etter «iss», ingen synlig zoom i søkefeltet, åpning av Isskrape uten avkuttet innhold, at sidelengs bevegelse går tilbake når fingrene slippes, og at Safaris tilbakepil bevarer rulleposisjonen. VoiceOver-leserekkefølgen og enkelte tastaturkontroller med skriptet av er fortsatt ikke fullt verifisert.
* Claude førte resultatene i QA-logg, KI-styringslogg, sesjonslogg, `issues.md`, spesifikasjonen og statustabellen, og vurderte at story 2.11 kan stå som `done` med seks dokumenterte forbehold. Ingen kode eller test ble endret.

**Status:** Story 2.11 er `done` (uendret). Ukommittert dokumentasjon; ingen push, PR eller fletting.

### 29. november 2026 – Avslutning av story 2.11

* Brukeren godkjente avslutningen av story 2.11 med de dokumenterte forbeholdene og ba om én dokumentasjons-PR, kontroller og fletting når CI er grønn, samt en kontrollert sesjonseksport og sikker avslutning av økten.
* Claude committet dokumentasjonen (`562dde9`) på `docs/story-2-11-manuelle-tester`, pushet over SSH og åpnet PR #57; «Tests and Ruff» bestod. Windows-jobben ble ikke utløst, siden PR-en bare endrer dokumentasjon. Den maskerte eksporten kommer i en siste commit i samme PR før fletting.

**Status:** Story 2.11 er `done`. Forbeholdene og de historiske avvikene er uendret.

### 29. november 2026 – Story 2.12: forklaringen på produktsiden

* Brukeren ba Claude starte story 2.12 fra oppdatert `main` (`45cdd21`), følge hele BMAD-arbeidsflyten, kontrollere lærerens tilbakemeldinger, sensorveiledningen og de eksisterende kravene før implementeringen, markere manglende kilder som uverifisert, arbeide selvstendig og uten unødvendige underagenter, dokumentere fortløpende, og bare stoppe for nødvendige beslutninger og før commit, push og PR. Neste story ble ikke startet.
* Claude leste storyen i `epics.md`, FR-26, FR-27, AG-1, AG-2 og SM-6 i PRD-en, «Explanation» i EXPERIENCE.md (UX-DR31) med eksempelet for Strøsand 25 kg, AD-4 og AD-5, lærerens PRD-tilbakemelding punkt 4.2 (tallkontrollen i forklaringen) med uttrekket og avstemmingen av lærerens tilbakemelding, og gjennomgangen av PRD-en mot sensorveiledningen. **Uverifisert:** selve sensorveiledningen ligger ikke i repoet (gjennomgangen sier det selv), så bare sammendraget i `review-sensorveiledning.md` er brukt; lærerens ord på Canvas er bare kjent slik PRD-ens endringslogg gjengir dem. Tilbakemeldingsfila til PRD-en er lest for punktene om forklaringen, ikke hele.
* Claude laget grenen `story/2-12-explain-each-forecast-in-plain-norwegian` fra `45cdd21` og skrev spesifikasjonen. Alle fakta lot seg avgjøre av kildene, så ingen åpne spørsmål gikk til brukeren. Seks valg som storyen overlot til bygget er ført i spesifikasjonen (utsolgte uker forklares én gang, formuleringene for «ingenting holdt utenfor», bestillingsmengde 0, uten uker dekning og uten prognose, og at testen lager de tillatte tallene fra resultatet). Spesifikasjonen er over 1 600 tokens (omtrent 2 100 før reviewen); Claude beholdt hele fordi storyen er ett mål. Brukeren ba om ingen stopp for småvalg, så Checkpoint 1 ble ikke stoppet på; valgene står i spesifikasjonen og kan endres.
* Claude bygde inline: `explanation/explanation.py` (21 maler med navngitte plassholdere, `explanation_values`, `explain`, `explanation_text`), `reason_phrases` i `explanation/trust.py`, `week_list_marking_year` i `forecasting/display.py` (årsregelen i FR-27), panelet «Forklaring» (`_explanation.html`, `product.html`, `views.py`, én CSS-regel for linjelengden). Teksten for Strøsand 25 kg er lik eksempelet i EXPERIENCE.md. `forecasting/`-beregningene, modellene, migreringene og seed er uendret.
* Tester: `test_explanation.py` (33 snapshots, hver av de 21 malene, rekkefølge, determinisme, eksempelet lest fra fila, og tallkontrollen mot en mengde tillatte tall som testen lager på egen hånd, for alle eksemplene i regnearket, produktene i regnearket og alle 62 seed-produkter), to skjermtester og to visningstester. Lokalt: 1507 bestått og 1 hoppet over (Docker), mot 1380 bestått i CI ved start; Ruff og `makemigrations --check` rene. Én mutasjon (et tall som ikke er tillatt, lagt i en mal) ble fanget av tallkontrollen; det er ikke kjørt noen full mutasjonskjøring. Layouten er målt i hodeløs Chrome ved 320, 390, 820 og 1366 px uten sidelengs rulling.
* BMAD Code Review ble kjørt med tre uavhengige, skrivebeskyttede underagenter (Blind Hunter, Edge Case Hunter, Verification Gap), de eneste underagentene i økta. Etter sammenslåing ble det 13 funn. Fem ble rettet (uvanlige uker som er holdt utenfor navngis også uten prognose; et notat uten mal er en `KeyError` og ikke utelatt; to manglende snapshots for «færre enn 12» og «færre enn 100 gyldige uker»; rekkefølgetester; en sjekk av plassholdernavnene og en skjermtest uten prognose), åtte forkastet med begrunnelse, ingen utsatt. Alt står i «Review Triage Log» i spesifikasjonen og i QA-loggen. Etter rettelsene: 1507 bestått og 1 hoppet over.
* EXPERIENCE.md, README.md, statustabellen (FR-26 og FR-27 er bygd), QA-loggen og KI-styringslogg er oppdatert. Sprintstatus er `review`, spesifikasjonen `done`; sprintstatus går til `done` etter flettingen, som for 2.10 og 2.11.

**Omskriving etter brukerens manuelle test (samme dag).**

* Brukeren meldte at den manuelle testen i Safari på Mac og iPhone 13 var gjennomført: panelet «Forklaring» vistes riktig uten avkuttet innhold, Strøsand 25 kg viste bestillingsforslaget 11, og Snøskuffe aluminium forklarte hvorfor prognosen mangler. Forbedring: forklaringene var for lange og tekniske for personer uten prognosekunnskap. Brukeren ba om fire deler (hva anbefaler Prognose, hvorfor, hvor sikkert er forslaget, hva bør brukeren gjøre), kort og naturlig norsk, tydelig hvorfor og hva brukeren må gjøre uten prognose, riktig tallgrunnlag, varsler og tillitsregler beholdt, uendrede beregninger og ingen gjentakelse av arbeidsarket. Stopp før commit, push og PR; ikke start neste story.
* Claude kontrollerte kravene på nytt (FR-26, FR-27, lærerens punkt 4.2, storyens akseptkriterier) og fant en reell spenning: FR-26 og akseptkriteriet sier at teksten dekker bestillingsregnestykket, uker dekning og scenarioene i en fast rekkefølge, og at teksten for Strøsand 25 kg er eksempelet. Brukerens ønske går foran, så spenningen er ført som en endring i spesifikasjonen («Spec Change Log», den frosne blokka er reforhandlet av brukeren), i EXPERIENCE.md og som en merknad i `epics.md`; PRD-en er uendret fordi FR-26 fortsatt er oppfylt i hovedsak. **Uverifisert:** sensorveiledningen ligger fortsatt ikke i repoet.
* Claude skrev `explanation/explanation.py` om til 25 maler i de fire delene, med `sections` for siden (`_explanation.html` har nå fire `h3` og avsnitt). Teksten for Strøsand 25 kg gikk fra 125 til 95 ord. Uten prognose står det at ingen bestilling kan foreslås, hvorfor (for få uker uten utsolgt vare, eller for få uker å regne ut fra), uker som er holdt utenfor, tillitsmerket og at brukeren bestemmer selv og når en prognose kommer. Gamle data og nytt nivå står bare i årsaken til tillitsmerket, slik at ingenting sies to ganger.
* Tester: `test_explanation.py` ble skrevet om (snapshot for hver av de 25 malene, de fire delene i rekkefølge for alle produkter, hver varsel og notat er navngitt, kort og enkelt, ingen gjentakelse av arbeidsarket, handlingen følger tillitsmerket, lange lister, uvanlig uke utenfor vinduet) og tallkontrollen ble gjort snevrere enn FR-27, slik at den også fanger tall som bare arbeidsarket viser. Lokalt: 1604 bestått og 1 hoppet over; Ruff og `makemigrations --check` rene. Layouten er målt på nytt i Chrome ved 320, 390, 820 og 1366 px uten sidelengs rulling.
* Ny BMAD Code Review med to skrivebeskyttede underagenter (feil og kanttilfeller, og krav og testhull), de eneste underagentene i omskrivingen: 14 funn, sju rettet, to dokumentert, fem forkastet (se «Review Triage Log», pass 2). De viktigste var at en setning om uvanlige uker kunne være usann når uka ligger utenfor vinduet (også i eksempelet), og at lister over utsolgte uker var uten grense (143 ord ved 59 uker).
* EXPERIENCE.md (innhold, eksempel, maler og endringslogg), README.md, statustabellen, spesifikasjonen, QA-loggen, KI-styringslogg (#52), sesjonsloggen og `issues.md` er oppdatert. Mockupen `konsept-d-kombinert.html` har fortsatt den gamle teksten og er ikke endret.

*Status etter dette avsnittet (erstattet av det neste): fire-delersteksten var skrevet om, testet og gjennomgått.*

**Gjenoppretting av de opprinnelige kravene (samme dag, ny instruks).**

* Brukeren ba Claude fullføre story 2.12 i samsvar med de opprinnelige kravene: FR-26, FR-27, `epics.md`, PRD-en og lærerens tilbakemelding skal gå foran ønsket om enklere tekst; hele lærertilbakemeldingen skal leses og alle relevante akseptkriterier kontrolleres; enklere norsk beholdes der kravene er oppfylt; påkrevd rekkefølge, regnestykker, uker dekning, scenarioer og Strøsand-eksempelet gjenopprettes; PRD-en og `epics.md` skal ikke endres; sensorveiledningen markeres uverifisert; stopp før commit, push og PR; ikke start neste story.
* Claude leste lærertilbakemeldingen i sin helhet (`tilbakemelding-prd.md`: 4.1 til 4.5, mekaniske funn og refleksjonsspørsmål) og avstemmingen `reconcile-tilbakemelding-prd.md` (G2, G3, I-2, I-3), pluss FR-26, FR-27, AG-1, AG-2 og SM-6 i PRD-en og storyens seks akseptkriterier. Det som gjelder forklaringen: punkt 4.2 (tillatte tall og plassholdere), G2 (regnestykket og ukene 1 til 3 skal ikke trimmes bort for å bestå FR-27-testen) og I-3 (brukeren skal kunne følge bestillingsregnestykket for hånd). Det støtter gjenopprettingen. **Uverifisert:** sensorveiledningen ligger ikke i repoet; bare `review-sensorveiledning.md` er lest.
* Claude gjenopprettet `explanation/explanation.py` (21 maler, én tekst i FR-26-rekkefølgen), panelet (ett avsnitt), CSS, `display.py`-kommentaren, testene (35 snapshots, rekkefølge, eksempelet lest fra fila, tallkontrollen mot de tillatte tallene i FR-27) og EXPERIENCE.md (originalt eksempel; bare malavsnittet og endringsloggraden fra første bygg er lagt til). `epics.md` er satt tilbake til `main`, så merknaden fra fire-delersrunden er fjernet; PRD-en ble aldri endret. To tester er nye: at regnestykket, uker dekning og scenarioene står i teksten (og at lager 0 leses riktig), og entall for «1 gyldig uke». Fire-delersversjonen, den andre reviewen og loggene fra den er bevart som historikk i spesifikasjonen og loggene.
* Den enklere norsken er bare mulig der eksempelet ikke fastsetter ordlyden: teksten uten prognose (ingen prognose, hvorfor og at brukeren bestemmer selv), mengde 0 og manglende uker dekning. Eksempelet for Strøsand 25 kg og storyens akseptkriterium fastsetter resten ordrett, så en enklere tekst der krever at brukeren endrer eksempelet og storyen. Ført som åpent punkt.
* Lokalt: 1513 bestått og 1 hoppet over; Ruff og `makemigrations --check` rene; layouten målt på nytt ved 320, 390, 820 og 1366 px uten sidelengs rulling; en mutasjonssjekk (et salgstall og en beregningsuke lagt i en mal) fanget av tallkontrollen. Koden er den som tre skrivebeskyttede underagenter gjennomgikk i første runde (13 funn, fem rettet), så det ble ikke kjørt en ny review; funnene fra runde to er sortert på nytt mot den gjenopprettede teksten i spesifikasjonen. En kravkontrolltabell står i spesifikasjonen.

**Status:** Story 2.12 følger de opprinnelige kravene, er testet og gjennomgått, ukommittert på grenen `story/2-12-explain-each-forecast-in-plain-norwegian`. Ingen commit, push, PR eller fletting uten brukerens godkjenning. Den gjenopprettede teksten er ikke sett i Safari på Mac og iPhone 13 (brukerens).

**Commit, pull request og fletting (samme dag).**

* Brukeren godkjente commit, push og PR. Claude kontrollerte på nytt (Ruff, formatering, `makemigrations --check` og 1513 bestått, 1 hoppet over; ingen lokale stier eller personopplysninger i endringene) og committet i to omganger: kode, tester og dokumentasjon (`1886120`), og sesjonsloggen med `issues.md` separat (`a527769`). Grenen ble pushet over HTTPS (ingenting i `.github/workflows` er berørt), og PR #58 ble åpnet med kravkontroll, forbehold og historikk i teksten. CI på PR-en: «Tests and Ruff» bestått (1514 bestått, Ruff ren) og «Setup on Windows without Docker» bestått; PR-en var `MERGEABLE` og `CLEAN`.
* Brukeren godkjente flettingen av PR #58. Claude kontrollerte at siste CI var grønn og at PR-en kunne flettes uten konflikter, og flettet med `gh pr merge --merge` (flettecommit `279a93e`, foreldre `a527769` og `45cdd21`). CI på `main` (kjøring 46297969163) er grønn med 1514 bestått og Ruff ren. Lokal `main` er synkronisert med `origin/main` med ren arbeidskopi. Sprintstatus for 2-12 er satt til `done`, som for 2.10 og 2.11.
* Forbehold og avvik er bevart: original sensorveiledning ligger ikke i repoet og er uverifisert; Safari på Mac og iPhone 13 er ikke kontrollert for den gjenopprettede teksten (brukerens kontroll); en enklere tekst for Strøsand 25 kg krever at brukeren endrer eksempelet i EXPERIENCE.md og storyens akseptkriterium; fire-delersforsøket, den andre reviewen og gjenopprettingen står som historikk. Dokumentasjonen om flettingen og sesjonsloggen ligger i en egen dokumentasjons-PR, og den maskerte sesjonseksporten (`/export`) er ikke laget ennå (brukerens). Story 2.13 er ikke startet.

### 30. november 2026 – Kravkontroll mot den originale sensorveiledningen

* Brukeren la den originale sensorveiledningen (PDF, 7 sider) i `docs/` og ba om en kontroll før neste story: lese hele veiledningen og lærertilbakemeldingene, sammenligne med dokumentasjon og loggene, skille det som er dokumentert fra det som må verifiseres, og ikke gjenta godt dokumentert arbeid.
* Claude leste hele veiledningen (tekst hentet ut med macOS PDFKit), begge lærertilbakemeldingene i sin helhet, DR-1 til DR-10, Epic 4, sprintplanen, README, statustabellen, KI-styringsloggen og `issues.md`. Kriteriene, vektene og tidsrammen i `review-sensorveiledning.md` stemte med originalen.
* Beslutning: PDF-en versjoneres ikke (offentlig repo uten lisens, lærerens dokument, ingen ekstra sporbarhet). Referansen er tittel, sidetall, størrelse og SHA-256 i QA-loggen; filen er ekskludert lokalt i `.git/info/exclude`.
* Funn og prioritering står i [QA-loggen, 2026-11-30](qa-logg.md#2026-11-30--kravkontroll-mot-den-originale-sensorveiledningen-og-begge-lærertilbakemeldingene-dr-5-dr-9-nfr-4): Epic 3 er ikke bygd (kjerneflyten i briefen), oppsettstiden med Docker mot veiledningens 15–20 minutter, skjermbilder og opptak mangler, fristen 8. desember er ikke bekreftet mot et dokument (brukt som intern arbeidsfrist), briefen er ikke oppdatert, og PR #54 og #58 mangler BMAD Code Review-kommentar.
* En rask skanning av `HEAD` og alle tilføyde linjer i historikken fant ingen lokale stier, private e-postadresser, nøkler eller tokens. Ingen tester ble kjørt på nytt; CI på `main` er grønn. Ingen kode, krav eller README er endret, og ingenting er committet, pushet eller åpnet som PR.

### 30. november 2026 – Story 3.1: innstillingssiden

* Brukeren ba Claude starte story 3.1 fra oppdatert `main` (`7a5da87`) med hele BMAD-arbeidsflyten, lese sensorveiledningen, lærertilbakemeldingene og kravene først, arbeide selvstendig til koden er testet og gjennomgått, og stoppe før commit, push og PR. 8. desember er intern arbeidsfrist.
* Claude leste kravene (FR-20 til FR-22, NFR-10, AD-7, AD-9 til AD-11, D-4, UX-DR7, UX-DR11, UX-DR15, UX-DR38, UX-DR40, meldingskatalogen), skrev spesifikasjonen `spec-3-1-…` og `epic-3-context.md`, og tok de valgene brukeren ikke ville merke som egne beslutninger (listet i «Design Notes»). Checkpoint 1 ble ikke stoppet på, etter brukerens instruks om selvstendig arbeid uten små avbrudd.
* Bygd: siden `/innstillinger/` (ett felt per FR-20-innstilling, grenser fra `forecasting/settings.py`, komma eller punktum, melding over feltet, lagring gjennom `web/queries.py` med POST og videresending bare til oversikten eller en produktside), knappen «Endre innstillinger» i innstillingslinjen, `app.js` som slår på feltet metoden bruker før lagring, nye rader i meldingskatalogen (EXPERIENCE.md), README og statustabellen (FR-20 og FR-22 bygd, FR-21 delvis).
* Tester: 1514 før, 1659 etter bygging, 1701 etter review; Ruff og `makemigrations --check` rene. Layout målt i hodeløs Chrome ved fire størrelser uten sidelengs rulling (den avviste siden med `autofocus` lot seg ikke måle i det gamle hodeløse oppsettet).
* BMAD Code Review med tre skrivebeskyttede underagenter (kontrollsum før og etter lik): 20 funn, 12 rettet (blant annet tall på 29 til 32 sifre og `http://[`, som begge ga feilside), 7 avvist med begrunnelse, 1 utsatt. Se «Review Triage Log» i spesifikasjonen, QA-loggen og KI-styringsloggen (#54).
* Manuelle tester (30. november): brukeren meldte bestått i Safari 18.6 på macOS 15.6.1 og på iPhone 13 med iOS 27.0.1 (tastaturnavigasjon, mobilvisning, lagring), og håndsjekken av skriptet (feltet metoden bruker slås på før lagring; eksponentiell glatting med faktor 0,5 lagret med ett trykk). Claude kjørte de automatiske kontrollene som gjensto (600 tilfeldige skjemaer, kontrast, FR-25, berøringsmål; ny test, 1702 bestått) og stoppet serveren på port 8001.
* Commit, PR og CI (30. november): brukeren godkjente. Tre commits (`f4d057a` kode og tester, `fc5d56f` spesifikasjon og dokumenter, `e14919f` logger), PR #61 med kommentaren «BMAD Code Review» (20 funn med beslutning og commit), CI grønn (Tests and Ruff og Windows-oppsettet). Brukeren godkjente flettingen. Kommentaren ble først skrevet med relative lenker som ikke virker i en PR-kommentar, og rettet til absolutte.
* Fletting (30. november): Claude kontrollerte at CI på PR-ens siste commit (`74dedfd`) var grønn og at PR-en var `CLEAN` uten konflikter, og flettet med `gh pr merge --merge` (flettecommit `b791125`, foreldre `74dedfd` og `7a5da87`). CI på `main` (kjøring 46487886986) er grønn. Spesifikasjonen og sprintstatusen står på `done`; Epic 3 står på `in-progress`.
* Sesjonseksport og avslutning: brukeren kjørte `/export 3-1-2026-11-30.txt`, Claude maskerte lokal sti, brukernavn og privat IP-adresse (null treff etterpå) og la den i `.logs/mounia-03/sessions/` i dokumentasjons-PR-en for avslutningen, sammen med spesifikasjon, sprintstatus og logger (`bb74dc0`). Eksporten dekker økta fram til eksporten.
* Ikke gjort: VoiceOver hører til story 4.2 og 4.4. Sesjonseksporten gjenstår. Story 3.2 er ikke startet.

### 30. november 2026 – Avvik etter story 3.1

* Brukeren ba Claude håndtere alle avvik som ble rapportert etter story 3.1: dokumentere PR #62 og CI, kontrollere sporbarheten av reviewrettingene mot BMAD, lærerfeedback og sensorveiledning og merke det som er uverifisert, gi de utsatte punktene riktig story og kravreferanse, rydde i flettede grener og samle dokumentasjonen i én PR.
* PR #62 (avslutning og maskert eksport) ble flettet (`2366c38`) etter grønn CI, og CI på `main` (kjøring 46489542303) er grønn med 1702 bestått. Reviewrettingene er sporet med et skript mot koden i `f4d057a`, testene og de 20 radene i Review Triage Log; BMAD-steg 3 (én commit per retting) er ikke fulgt og er ført som avvik.
* Funn: tre åpne punkter i `issues.md` og to i `deferred-work.md` som eksplisitt ba story 3.1 om noe, var ikke lukket: valideringen av grensene (gjort i skjemaet), avgjørelsen om modellvalidering (avgjort: ikke nå, restrisiko til story 8.1 og 4.4), knappen i innstillingslinjen og målene på 44 px for radioknappene. De er lukket eller ført med riktig story og krav; den utsatte skjermleservarslingen er rutet til story 4.2 og 4.4.
* Opprydding: 57 eksterne og 59 lokale flettede grener slettet uten å røre historikken; fire grener ble beholdt fordi de er ikke flettet eller fordi gamle PR-kommentarer lenker til dem. Kommentaren i PR #61 hadde lenker som ikke virket og lenker til grenen; de er rettet til permalenker.
* Dokumentasjonen er samlet i PR #63 (`6e3c5a9`).
* Ikke gjort: ingen tester gjentatt lokalt (bare dokumentasjon er endret), `/clear` ikke brukt, story 3.2 ikke startet.

### 30. november 2026 – Kontrast, desimaltastatur, sensorveiledning og commit per retting

* Brukeren ba Claude avklare kontrastmåling, desimaltastatur og sensorveiledningen mot gjeldende krav, gjøre BMAD-avviket med én commit per retting til et læringspunkt og et krav fra story 3.2, og beholde grener og historikk.
* Kontrasten er målt i nettleseren på beregnede stiler (191 unike tekst- og fargepar på fem sider, ingen under kravet; svakeste 3,75:1 for feltkanten mot 3:1). Desimaltastaturet er ikke et krav (NFR-10 krever bare at komma og punktum godtas, og det er testet), så ingen ny manuell test trengs. README-delen stemmer med siden (sjekket med et skript). Sensorveiledningen strider ikke mot noe krav; ett nytt punkt for story 4.4 er ført (loggene etter den endelige kontrollen).
* Et skript over alle flettede story-PR-er viste at én commit for kode og tester per story er normen fra story 1.7 (unntatt 2.10 og 2.11), så steg 3 i rutinen for kodegjennomgang har ikke vært fulgt. Rettet ved kilden: et akseptkriterium i story 3.2 (`epics.md`, endringslogg og `epic-3-context.md`), KI-styringsloggen #56. Historikken er ikke omskrevet.
* Ikke gjort: ingen tester kjørt på nytt (bare dokumentasjon er endret), grener urørt, story 3.2 ikke startet, `/clear` ikke brukt.

### 30. november 2026 – BMAD-kommentarer for PR #54 og #58, og oppfølgingsstory for utsatte punkter

* PR #64 (læringspunktet) ble flettet (`2684c78`) etter grønn CI, og CI på `main` (kjøring 46493972036) er grønn.
* Brukeren opphevet begrensningen om gamle PR-er for #54 og #58. Claude skrev en BMAD Code Review-kommentar for hver, ut fra spesifikasjonene, PR-beskrivelsene og `git log` (hashene kontrollert), uten å legge til noe som ikke er dokumentert. Tallene i dokumentene stemmer ikke helt innbyrdes (36 mot 34 funn for 2.11; 2 mot 1+1 for runde 2 av 2.12), og det står slik i kommentarene og QA-loggen.
* Oppfølging: 23 av 70 åpne punkter i `issues.md` manglet story; alle har nå story og krav, to er lukket, og fem oppføringer i `deferred-work.md` fikk rute. Ruten for tidsavbrudd i databasen er foreslått og trenger brukerens godkjenning.
* CI på PR #65 feilet på en ustabil test fra story 3.1 (delstreng «77» mot en side med tilfeldig CSRF-token, omtrent 3 % per kjøring). Rettet i egen commit (`150e540`) på samme gren; ført i QA-loggen og KI-styringsloggen (#57).
* Brukeren godkjente rutene (AD-13 til story 4.1 og tidsavbruddet i databasen til story 4.4) og ba om å rette den eldre ustabile testen og søke etter samme mønster. Claude telte påstander med et AST-søk og kjørte hele suiten med verste-tilfelle-oppsett (fast tekst i CSRF-tokenet og i filtiden i `?v=…`). Det viste at to eldre tester (`test_isolation.py`, 4 varianter, og en 404-test i `test_product_screen.py`) feiler når filtiden inneholder lagertallene; de er rettet i `bf02f54` med en felles hjelper, og `131395a` er en liten tilsvarende retting. En tidligere påstand om linje 852 i `test_product_screen.py` var feil og er rettet i QA-loggen. Målrettet kontroll: de fem testene feilet før og består etter; vanlig kjøring 1702 bestått.
* Ikke gjort: historikken er ikke omskrevet, `/clear` er ikke brukt, story 3.2 er ikke startet.

### 30. november 2026 – Story 3.2: bekreftelsen etter en innstillingsendring (spesifikasjon, bygging og review)

* Brukeren ba Claude gjennomføre story 3.2 fra oppdatert `main` med hele BMAD-prosessen: les styringsdokumentene, lærerfeedbacken og den originale sensorveiledningen først, lag spesifikasjonen, bygg, kjør BMAD Code Review med én commit per retting, og dokumenter alt fortløpende uten å konstruere resultater.
* `main` var ren og lik `origin/main` (`5629d36`); grenen `story/3-2-confirm-a-settings-change-with-the-old-and-the-new-value` ble laget derfra. Sensorveiledningen ble lest med PDFKit (`pdftoppm` mangler). Lærerens tilbakemelding på briefen finnes ikke som fil og er uverifisert; PRD-tilbakemeldingen ble lest.
* Spesifikasjonen (ca. 2 700 tokens) ble godkjent hel av brukeren, med seks valg i Design Notes. Bygget ble gjort uten underagenter (bare reviewen bruker dem): kjernen `describe_settings_change`, ordlyden, notatet i økta (bare innstillingene før lagringen, aldri et resultat), malen og stilen. 1797 tester bestått etter bygget; 15 av 15 mutasjoner fanget; layout målt i hodeløs Chrome (FR-25: alt innenfor 643 px ved 1366 × 768 med den lengste bekreftelsen).
* Brukeren godkjente samlet byggecommit, én commit per reviewretting og dokumentasjonscommits, og push og PR (ikke fletting). Byggecommiten er `8acea7d`.
* BMAD Code Review med tre skrivebeskyttede underagenter ga 23 rader i triagen: 7 rettet i seks commits (`62046e3`, `abb01a4`, `4846756`, `fe2a9ca`, `f7f2f66`, `ab6fae0`), 6 falske, 8 avvist og 2 utsatt (VoiceOver og listesemantikk, til story 4.2 og 4.4). Ett av funnene (notat skrevet før lagring) viste seg å være falskt i praksis, fordi Django ikke lagrer økta ved en 500-feil; det er ført slik, ikke som en rettet feil.
* Ikke gjort ennå: manuelle tester, push, PR og fletting.

### 1. desember 2026 – Manuelle tester av story 3.2 og krav- og avvikskontroll

* Brukeren meldte alle gjennomgåtte manuelle tester bestått på Mac (macOS 15.6.1, Safari 18.6) og en fysisk iPhone 13. Mobiltilgang ga først `DisallowedHost`; løst med `PROGNOSE_LAN_HOST` ved oppstart, uten kodeendring. Startverdiene for testen med fire endringer, iOS-versjonen, FR-25 ved 1366 × 768 i Safari og «bare setningen fra oversikten» er ikke meldt og står som uverifisert for hånd i QA-loggen.
* Claude sammenholdt resultatene med testplanen og akseptkriteriene, kontrollerte mot BMAD, PRD-tilbakemeldingen og sensorveiledningen (kriterium 1 til 7 som berøres), og førte avvik og utsettelser i QA-loggen. De nye testene ble kjørt fem ganger på rad (stabile), og skanningen etter delstrenger mot hele sider ga ingen treff.
* README, statustabell (FR-21 og FR-25), meldingskatalogen (to rader og endringslogg), spesifikasjonen, `deferred-work.md`, `issues.md`, QA-loggen og KI-styringsloggen (#58) er oppdatert.
* Brukeren godkjente dokumentasjonscommit, push og PR. PR #66 ble åpnet med en BMAD Review-kommentar der alle 23 funn har beslutning og commit; de 11 permalenkene ble kontrollert mot den publiserte kommentaren (alle svarte 200). CI på PR-en var grønn (1807 bestått, Windows-oppsettet bestod).
* Brukeren godkjente flettingen; PR #66 er flettet som `766402c`, og CI på `main` (kjøring 46639885693) er grønn med 1807 bestått. Lokal `main` er synkronisert.
* Sesjonseksport: brukeren kjørte `/export 3-2-2026-12-01.txt`; Claude maskerte stien til prosjektet og brukernavnet (2 linjer endret, null treff i skanningen etterpå), slettet den umaskerte kopien i prosjektroten og la den maskerte i `.logs/mounia-03/sessions/3-2-2026-12-01.txt`. Eksporten dekker økta fram til eksporten.
* Avslutning: sesjonsloggen (`961-…`), `issues.md` (punktet om én commit per retting lukket, tre nye punkter), QA-loggen, KI-styringsloggen og denne loggen føres i en dokumentasjons-PR sammen med den maskerte sesjonseksporten. Story 3.3 er ikke startet, og `/clear` er ikke brukt.

### 1. desember 2026 – Story 3.3: bryteren for uvanlige uker (spesifikasjon, bygging, review og manuelle tester)

* Claude leste først sensorveiledningen (teksten hentet med PDFKit; hashen stemmer med QA-loggen), PRD, arkitektur, EXPERIENCE.md, DESIGN.md, `epics.md`, `epic-3-context.md`, `deferred-work.md`, `issues.md` og story 3.2-loggene. Lærerens briefstilbakemelding finnes ikke som fil, bare som utdrag og sitater (uverifisert kilde). `main` var ren og synkron (`c191023`); grenen `story/3-3-switch-unusual-weeks-on-the-product-screen` ble opprettet.
* Spesifikasjonen (ca. 3 000 tokens, beholdt hel) ble godkjent av brukeren ved sjekkpunkt 1 sammen med commits på story-grenen og push og PR. Seks valg står i Design Notes: eksplisitt tilstand i skjemaet (ikke «bytt»), nye tekster for «holdes utenfor», bryteren alltid i diagrampanelet, en ukjent verdi endrer ingenting, de utsatte Safari-punktene fra story 3.2 i én manuell runde, og rettelsen i QA-loggen fra story 3.2.
* Claude bygde inline: ruta, skjemaet, spørringen, teksten, malen, stilen og skriptet, 42 nye og endrede tester og SM-3-flyten som test (`tests/test_core_flow.py`). Mutasjonskontroll: 20 av 20 fanget (første kjøring hadde én overlever, fordi testen startet fra en tilstand som allerede var «holdt utenfor»). Målingen i hodeløs Chrome fant en layoutfeil som ingen test hadde (all bryterteksten fet og omfangssetningen på samme linje), som ble rettet og festet av en test. Byggecommit `8d76125`, før reviewrettelsene.
* BMAD Code Review med tre skrivebeskyttede underagenter (kontrollsummen av prosjektet lik før og etter): 19 rader i Review Triage Log, én rettelse i egen commit (`30f1c58`), seks falske, ni avvist, to utsatt til story 4.2 og 4.4 (fokus etter omlastingen og det tilgjengelige navnet). Verification Gap fant ingenting.
* Manuelle tester i én omgang 1. desember (Safari 18.6 på macOS 15.6.1, iPhone 13 med iOS 27.0.1): alt bestått bortsett fra at oversikten ved 820 × 820 i Safaris responsive visning kunne forskyves mot høyre. Claude målte i Chrome (ingen overflyt), viste at oversikten er byte-identisk med baseline, og brukeren kjørte en kontrolltest i Safari (en vanlig side beveger seg ikke; konsollen viste `[820, 820, 820, 0]`). Vurdering: ikke horisontal overflyt og ikke fra story 3.3; mest sannsynlig Safaris tilbakesveip; **ikke bekreftet**. Ingen kode endret. Rettelsen i QA-loggen for story 3.2 (startverdier og sluttverdier for testen med fire endringer, bekreftet av brukeren) er ført.
* README, meldingskatalogen (en rad og endringslogg), statustabellen (FR-16 «bygd», FR-21 og FR-25 oppdatert), spesifikasjonen, `deferred-work.md`, QA-loggen og KI-styringsloggen (#59) er oppdatert. Krav- og avvikskontrollen mot BMAD, lærerfeedbacken og sensorveiledningen (kriterium 1 til 7) er ført i QA-loggen, og én test som kunne bestå ved en tilfeldighet er styrket i egen commit (`85994ef`). Brukeren godkjente push, PR og kommentar ved sjekkpunkt 1: grenen er pushet over HTTPS (ingen workflow-filer endret), PR #68 er åpnet med en BMAD Review-kommentar med fungerende permalenker, CI er grønn (1856 bestått; Windows-oppsettet bestod), og brukeren godkjente flettingen: PR #68 er flettet som `aac9509`, CI på `main` (kjøring 46663272562) er grønn med 1856 bestått, og lokal `main` er synkronisert. Spesifikasjon og sprintstatus står på `done`.
* Sesjonseksport: brukeren kjørte `/export` (filnavnet ble skrevet `3-32026-12-01.txt`); Claude maskerte stien til prosjektet og brukernavnet i en midlertidig sti, bruker-ID-en og økt-ID-en i `/private/tmp` (2 linjer endret, null treff i skanningen etterpå på stier, brukernavn, e-post, IP-adresser og ID-er), slettet den umaskerte kopien i prosjektroten og la den maskerte i `.logs/mounia-03/sessions/3-3-2026-12-01.txt`. Eksporten dekker økta fram til eksporten (729 linjer).
* Avslutning: sesjonsloggen (`960-…`), `issues.md`, QA-loggen og denne loggen føres i en dokumentasjons-PR sammen med den maskerte sesjonseksporten. Brukeren godkjente push og PR, men ikke fletting av denne PR-en. Epic 3 har tre stories og er ferdig; Story 3.4 finnes ikke, og `/clear` er ikke brukt.

### 1. desember 2026 – Story 4.1: README for sensor (spesifikasjon, bygging og review)

* Brukeren ba om story 3.4 med hele BMAD-prosessen. Claude leste først styringsdokumentene, `epic-3-context.md`, `sprint-status.yaml`, `issues.md`, `deferred-work.md`, den originale sensorveiledningen (teksten hentet med PDFKit; hashen `a0069856…` stemmer med QA-loggen) og lærerens tilbakemeldinger på briefen og PRD-en. `main` var ren og lik `origin/main` (`04387b5`), og CI på `main` (kjøring 46666890361) var grønn. Story 3.4 finnes ikke i planen: Epic 3 har tre stories. Brukeren valgte story 4.1, og grenen `story/4-1-set-up-and-try-prognose-from-the-readme` ble laget fra `main`.
* Epic 4 hadde ingen kontekstfil; Claude kompilerte `epic-4-context.md` direkte. Spesifikasjonen (ca. 3 500 tokens, over BMADs grense) ble godkjent hel av brukeren, med tre valg: en kort del om `DATABASE_URL` uten Docker (merket som testet bare i CI), AD-13 endret til `<PROGNOSE_LAN_HOST>:8000`, og briefen som grunnlag fordi proposalen ikke ligger i repoet. Brukeren godkjente commits på story-grenen, push og PR (ikke fletting), og at den lokale databasen stoppes midlertidig for klonetesten.
* Bygget gikk til en underagent uten forhåndskontekst (BMAD-steg 3), etter brukerens påpekning av at story 3.3 ble bygd direkte. Claude leste diffen selv og kjørte hele suiten (1879, så 1881 etter rettingene). Byggecommit `5b8ca3a`; planlegging i `9910011` og `3906311`.
* Fire skrivebeskyttede granskere (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor) ga 35 rader i Review Triage Log: 23 rettet i 13 commits, 12 avvist. Rettingene gikk til den samme byggeagenten; hver rotårsak fikk egen commit etter byggecommiten. `bmad-code-review`-skillen lot seg ikke rendre (`workflow.md` mangler), så reviewen ble kjørt som steg 4 i `bmad-build` pluss Acceptance Auditor-prompten fra skillens innstillinger; ført som åpent punkt.
* Målt: tiden fra `git clone` av `main` til innlogget som 1001 var 30 sekunder på macOS (kommandoene alene 8,4 sekunder; én kjøring, imaget og Python lå på maskinen fra før). Ikke målt: installasjon av uv og Docker Desktop, og en person som følger README. Feilene README peker på er gjenskapt der det var trygt; Docker Desktop ikke startet og Windows-meldingene er det ikke.
* Oppdatert: README, `.env.example`, AD-13 i spinen og `epics.md` (med rader i endringsloggene), statustabellen (DR-10), spesifikasjonen, `deferred-work.md`, `issues.md` (PR #69-punktet lukket, flere punkter fra story 4.1 lukket eller merket, fire nye), QA-loggen og KI-styringsloggen (#60). Krav- og avvikskontrollen mot BMAD, lærerfeedbacken og sensorveiledningen er ført i QA-loggen.
* Brukeren godkjente push og PR. PR #70 ble åpnet med en BMAD Review-kommentar der alle 35 funn har beslutning og commit; de 20 permalenkene ble kontrollert mot den publiserte kommentaren (alle svarte 200). CI på PR-en (kjøring 46707435086 på `c409328`) bestod med 1881 tester.
* Manuelle tester 1. desember 2026, meldt av brukeren: README og de tre bildene vises riktig på GitHub (tabeller, anker og lenker fungerer); telefontesten med den nye startkommandoen på privat adresse ga innlogging og produktoversikt på den ekte iPhone 13 (iOS 27.0.1), og Safari på Macen kunne ikke åpne `127.0.0.1:8000`, som forventet. Brukeren gjennomfører ikke den valgfrie uavhengige README-testen og godtar Claudes klonetest; forskjellen er ført i QA-loggen, i README og i `issues.md` (SM-2 er bare bekreftet av en KI-agent; en person gjentar i story 4.4).
* Brukeren godkjente flettingen etter grønn CI (kjøring 46714841383 på `5031cfd`, 1881 bestått). PR #70 er flettet som `c7fdad9`, og CI på `main` (kjøring 46715555008) er grønn med 1881 bestått. Lokal `main` er synkronisert, og den lokale story-grenen er slettet; den eksterne grenen er beholdt til brukeren godkjenner sletting. Spesifikasjonen ble satt til `done` før flettingen og sprintstatusen etter.
* Sesjonseksport: brukeren kjørte `/export 4-1-2026-12-01.txt`; Claude maskerte stien til prosjektet, brukernavnet, bruker-ID-en og økt-ID-ene (7 linjer endret, null treff i skanningen etterpå), slettet den umaskerte kopien i prosjektroten og la den maskerte i `.logs/mounia-03/sessions/4-1-2026-12-01.txt`. Eksporten dekker økta fram til eksporten.
* Avslutning: sesjonsloggen (`959-…`), `issues.md`, QA-loggen, KI-styringsloggen og denne loggen føres i en dokumentasjons-PR (grenen `docs/avslutning-story-4-1`) sammen med den maskerte sesjonseksporten. Ikke gjort: en uavhengig README-test, total oppsettstid med installasjon, Docker Desktop ikke startet og Windows. Story 4.2 og 3.5 er ikke startet, og `/clear` er ikke brukt.

### 1.–2. desember 2026 – Story 4.2: tillitsmerket og designgjennomgang (spesifikasjon, bygging, review og manuell runde)

* Brukeren ba om story 4.2 fra oppdatert `main` med full BMAD-prosess. Claude leste styringsdokumentene, sprintstatus, `epics.md` (story 4.2), `epic-4-context.md`, `issues.md`, `deferred-work.md`, `EXPERIENCE.md`, PRD (SM-10, R-16, NFR-6, NFR-7, NFR-11) og hele del 1-sensorveiledningen (PDF-teksten hentet med `pypdf` i et frittstående miljø). `main` var ren og synkron (`e2e46b8`); baseline var 1880 bestått og 1 hoppet over. **Delen som teller 30 % av samlet karakter er refleksjonsrapporten (del 2)**; veiledningen for den og den overordnede veiledningen ligger ikke i repoet og er ikke lest (ført som uverifisert og som åpent punkt, ingenting bygd).
* `workflow.md`-avviket fra story 4.1 ble undersøkt før bygging: `render_skill.py` gjelder bare `bmad-build` og `bmad-build-auto`; `bmad-code-review` har arbeidsflyten i `SKILL.md` og lastet uten feil via Skill-verktøyet. Ikke en feil i skillen.
* Spesifikasjonen (ca. 4 000 tokens, over BMADs grense; begrunnelse: ett mål, fire akseptkriterier, ni utsatte punkter) ble godkjent av brukeren etter tre valg: bygg tilgjengelighetsrettingene nå (fokus til bekreftelsen, statisk bryternavn, statusregion ved metodebytte, `role="list"`), SM-10 3.–4. desember, og to tekstendringer (nytt «Skjemaet er utløpt»-sitat og antall treff i søket; eksempelet Strøsand ble ikke tatt med). Commit `f7530e8`.
* Bygget gikk til en underagent (BMAD-steg 3); byggecommit `daf654a`. Claude leste diffen og kjørte suiten selv (1907 bestått). Byggeagenten målte i hodeløs Chrome og lot den skrivebeskyttede `impeccable-finish-reviewer` gå over skjermbildene; fem funn. Brukeren godkjente fargen `#738699` for aksen (endring av `DESIGN.md` på den virkelige stien), at rullehintet ikke bygges, og alle commits i review-fasen. Rettinger: `7184b53`, `d3a3443`, `e6f5177`, `af6f866`.
* BMAD Code Review via Skill-verktøyet: fire skrivebeskyttede lag (Blind Hunter 14, Edge Case Hunter 7, Verification Gap 1 og en merknad, Acceptance Auditor 7); sjekksum før og etter lik. 24 rader i Review Triage Log: 7 rettet i fire commits (`a01aaec`, `7957afc`, `70c0a62`, `c7af1e2`), 1 verifisert uten funn (ingen commit), 2 utsatt til den manuelle runden og 14 avvist (summen er 24; en tidligere versjon av denne linjen sa 6, 3 og 14, som ikke stemte). Hovedøktas påstand om et dødt felt viste seg feil og er ført som `false`.
* Manuell runde 2. desember 2026 (brukeren meldte i chatten): Safari på Mac, VoiceOver, responsiv visning og den ekte iPhone 13. Funn: bryterens beskrivelse gjentok navnet (rettet i `87905e2`), Shift+Tab etter en lagring går bakover gjennom listen (kjent avveining, ikke rettet), og flere punkter er ikke verifisert (første Tab, metodestatus og hel feilmelding i VoiceOver, varsellisten, leserekkefølgen, forskyvningen ved 320 px).
* Claude kjørte ved en feil `git stash` i en kontrollkommando, som skjulte den ukommitterte QA-loggen; den ble gjenopprettet med `git stash pop` umiddelbart, ingenting gikk tapt.
* Oppdatert: QA-loggen (oppføring og protokoll for SM-10), README (testede skjermer og begrensninger), spesifikasjonen, `deferred-work.md`, `issues.md` (18 punkter oppdatert, seks nye), statustabellen, KI-styringsloggen (#61) og sesjonsloggen. Hele suiten etter siste retting: 1913 bestått og 1 hoppet over.
* **SM-10 er ikke kjørt.** Spesifikasjonen står på `in-review` og sprintstatusen på `review`. Ingen PR er åpnet, ingenting er pushet, og story 4.2 er ikke erklært ferdig. Story 4.3 er ikke startet, og `/clear` er ikke brukt.
* 3. desember 2026: brukeren gjennomførte SM-10 med to personer utenfor gruppen (MacBook Air, Safari, 10040, standardinnstillinger; Claude klargjorde en frisk testdatabase og testserver og åpnet siden i Safari). Svarene er ført ordrett og anonymt i QA-loggen. Etter brukerens korreksjon mot det opprinnelige kriteriet: **1 av 2 bestått og SM-10 ikke bestått** (person 1 består; person 2 navner ikke for få gyldige salgsuker). Min første vurdering («bestått med forbehold») er trukket tilbake. Protokollen følges: begrunnelsestekstene skrives om, testene oppdateres og sjekken gjentas 4. desember 2026. Spesifikasjonen står på `in-review`; ingen PR er åpnet.
* 3. desember 2026, etter korreksjonen: brukeren godkjente ordlyd A. Byggeagenten skrev om begrunnelsen og varselet for for få gyldige uker (`22328f0`; 1915 tester bestått med `docker` i PATH), og målte i Chrome at FR-25 holder med den lengre teksten, at ingenting flyter ut ved 320 px, og at bryteren, listene, rekkefølgen og Innstillinger har riktig tilgjengelighetstre (ikke tale). Hovedøkta klassifiserte de gjenstående punktene som obligatoriske, valgfrie og dokumenterte begrensninger (QA-loggen) og forberedte én kort manuell runde 4. desember: SM-10 runde 2, en kontroll av forskyvningen ved 320 px, og valgfritt skip-lenken og VoiceOver. Testserveren kjører mot en testdatabase; arbeidsdatabasen er urørt; ingen push og ingen PR.
* 3. desember 2026, senere: undersøkelsen viste at protokollens terskel («for få gyldige salgsuker») var strengere enn lærerens krav (tilbakemeldingen på PRD-en, punkt 4.5: «kan forklare hvorfor ett produkt har tillitsmerket lav») og enn PRD-ens bokstavelige tekst; sensorveiledningen del 1 nevner ikke SM-10. Brukeren godkjente en presisering av PRD (SM-10 og §12), `epics.md` og Flow 3 (`3589d73`), gjort etter at resultatene var kjent og ført åpent. Runde 2 var da tatt av brukeren 3. desember med den forbedrede teksten; alle fire svar er ført ordrett og anonymt, og begge vurderingene står side om side (opprinnelig lesning: ikke bestått; presisert: bestått, med forbehold om at ett svar ligner sidens tekst nesten ordrett). Claude gjennomførte samlet krav- og avvikskontroll mot BMAD, lærerfeedback og sensorveiledningen (QA-loggen); én kort manuell kontroll (320 px i Safari) gjenstår før `done`, PR og avslutning. KI-styringstilfelle 63.
* 3. desember 2026, avslutning før PR: brukeren gjennomførte den siste manuelle kontrollen (Safari, responsiv visning, 320 × 800: midlertidig bevegelse mot høyre som går tilbake av seg selv, også i en ny fane uten historikk; ingen vedvarende forskyvning; årsaken ikke bekreftet), meldte at begge personene i SM-10 runde 2 var nye og svarte med egne ord uten å lese teksten høyt, godkjente SM-10 som bestått etter den presiserte vurderingen (den opprinnelige, strengere er beholdt) og ba om at valgfrie retester står som uverifisert. Claude førte det i QA-loggen, README, statustabellen og `issues.md`, gjorde endelig krav- og avvikskontroll mot BMAD, lærerfeedbacken og sensorveiledningen, og ryddet testmiljøet (serveren stoppet, `prognose_s42` slettet, arbeidsdatabasen urørt). Spesifikasjonen settes til `done` før flettingen; push, PR og fletting venter på brukerens godkjenning.
* Brukeren godkjente push og PR (ikke fletting), og deretter flettingen etter grønn CI. [PR #72](https://github.com/IBE160-2026/G40-lyamouri/pull/72) ble åpnet med en BMAD Review-kommentar der alle 24 funn har beslutning og commit (18 permalenker kontrollert, alle svarte), CI på PR-en (kjøring 47078787862 på `0516e0f`) bestod med 1915 tester, og PR-en er flettet som `7862b5f`; CI på `main` (kjøring 47079393804) er grønn med 1915 bestått. Lokal `main` er synkronisert; den lokale story-grenen er slettet, og den eksterne er beholdt til brukeren godkjenner sletting. En feil i mine egne logger (tellingen av reviewfunn) ble funnet og rettet før PR-en (`22be1f5`). Spesifikasjonen var `done` før flettingen og sprintstatusen settes til `done` i avslutnings-PR-en (grenen `docs/avslutning-story-4-2`). Story 4.3 er ikke startet, og `/clear` er ikke brukt.
* Sesjonseksport: brukeren kjørte `/export 4-2-2026-12-03.txt` (første forsøk havnet utenfor prosjektmappen og ble ikke lest; andre forsøk lå i prosjektroten). Claude maskerte stien til prosjektet, de midlertidige mappene og brukernavnet (8 treff, null treff i skanningen etterpå), slettet den umaskerte kopien og la den maskerte i `.logs/mounia-03/sessions/4-2-2026-12-03.txt`. Avslutningen: sesjonsloggen (`958-…`), `issues.md`, QA-loggen, KI-styringsloggen (#61 til #63), statustabellen, sprintstatusen og denne loggen føres i en dokumentasjons-PR (grenen `docs/avslutning-story-4-2`) sammen med den maskerte eksporten. Ikke gjort: valgfrie retester (uverifisert), sletting av den eksterne story-grenen (venter på godkjenning), story 4.3 og `/clear`.

### 4. desember 2026 – Story 4.3: sporbarhet for sensor (spesifikasjon, bygging, review og kontroll)

* Brukeren ba om story 4.3 fra oppdatert `main` med full BMAD-prosess. Claude kontrollerte at `main` var ren og synkronisert på `fad7103`, leste styringsdokumentene (epics, spesifikasjonene til 4.1 og 4.2, `issues.md`, `deferred-work.md`, PRD §10 og addendum §7, briefen og lærerens tilbakemelding på den, hele del 1-sensorveiledningen, statustabellen og KI-loggen) og målte sporbarhetshullene med skript: 13 commits siden 20. november uten story i emnet, to tester uten krav-ID i funksjonen, fem sesjonslogger som ikke nevnte eksporten, ingen epic-markering i statustabellen, FR-3 uten grunn, briefen uten endringene i addendum §7 og story-PR-er som ikke lenker eksporten. Den overordnede sensorveiledningen og veiledningen for del 2 er fortsatt ikke lest, og ingenting er bygd for refleksjonsrapporten.
* Spesifikasjonen (ca. 3 600 tokens) ble godkjent av brukeren etter fire valg: underagenter for bygging og review, én setning i AD-12, en rad i PRD §12 om kilden til fristen, og kommentarer på story-PR-ene med lenker til eksportene (siste godkjenning før postingen). Brukeren godkjente også lokale commits på story-grenen.
* Bygget gikk til en underagent (BMAD-steg 3); byggecommit `686f229`. Claude leste diffen og erstattet en usann FR-3-grunn før commit. Claude kjørte ved en feil `uv run pytest` gjennom en heredoc uten anførselstegn (stoppet; repoet var uendret).
* Kildesøk: MIT ESD.260 forelesning 12 (Caplice, 2006) er lest i sin helhet og viser (R,S)-policyen; Silver, Pyke og Thomas er funnet, ikke lest; ingen kilde for en prosentmargin ble funnet. Mangelen er ført, ikke tettet.
* BMAD Code Review via Skill-verktøyet: fire skrivebeskyttede lag (Blind Hunter 14, Edge Case Hunter 22, Verification Gap 3 og 6 merknader, Acceptance Auditor 11); sjekksum før og etter lik. 24 rader i Review Triage Log: 13 rettet i elleve commits (`8b4269c` til `d1baf04`), 10 avvist, én bekreftelse. PRD-raden om fristen er `8a2e753`.
* Oppdatert: QA-loggen, KI-loggen (#64), statustabellen, `issues.md` (sju punkter), `deferred-work.md`, spesifikasjonen og sprintstatusen. Hele suiten etter siste retting: 1947 bestått.
* Brukeren godkjente push og PR, og deretter kommentarene på story-PR-ene. [PR #74](https://github.com/IBE160-2026/G40-lyamouri/pull/74) ble åpnet med en BMAD Review-kommentar der alle 24 funn har dom og commit (14 permalenker kontrollert); CI-kjøring 47302714948 på `e4243f4`: 1947 bestått, Ruff grønn. Claude postet 23 kommentarer (87 permalenker kontrollert) på story-PR-ene som ikke lenket eksporten.
* Brukeren godkjente flettingen. PR #74 er flettet som `b7d1795` (merge commit, noreply-adressen), og CI på `main` (kjøring 47304419296) er grønn med 1947 bestått. Lokal `main` er synkronisert, og den lokale story-grenen er slettet; den eksterne story-grenen er slettet etter brukerens godkjenning (103 permalenker kontrollert på nytt). De gamle grenene fra tidligere stories er urørt.
* Avslutning: sesjonsloggen, `issues.md`, QA-loggen, KI-styringsloggen, statustabellen, sporbarhetsindeksen (rad 4.3) og denne loggen føres i en dokumentasjons-PR (grenen `docs/avslutning-story-4-3`) sammen med den maskerte sesjonseksporten. Story 4.4 er ikke startet, og `/clear` er ikke brukt. Story 4.4 er ikke startet, og `/clear` er ikke brukt.

### 4. desember 2026 – Story 4.4: sluttkontroll før innlevering (spesifikasjon, bygging, review, manuell runde og klonekontroll)

* Brukeren ba Claude gjennomføre story 4.4 fra `main` (`4cbc618`) med full BMAD-prosess, lære av lærerens arbeidsmåte og tidligere stories, lese styringsdokumentene først og markere kilder som ikke er tilgjengelige, be om godkjenning av spesifikasjonen før bygging, bruke byggeagent, committe bygget før reviewrettinger (én commit per retting, gruppert bare ved samme rotårsak), bruke skrivebeskyttede reviewagenter, bruke permalenker med full commit-hash, ikke omskrive historikken, og be om separat godkjenning til push, PR, fletting og grenopprydding.
* Kilder: styringsdokumentene, `epics.md` (story 4.4), `epic-4-context.md`, `deferred-work.md`, de åpne punktene i `issues.md`, `sporbarhet.md`, sensorveiledningen del 1 (teksten hentet ut av PDF-en med PDFKit), lærerens tilbakemelding på PRD-en (første delen) og deler av PRD-en. **Ikke lest i denne økta:** Product Brief, tilbakemeldingen på den, `DESIGN.md`, `EXPERIENCE.md` og arkitekturspinen. **Ikke tilgjengelige:** den overordnede sensorveiledningen og veiledningen for del 2 (refleksjonsrapporten).
* Spesifikasjonen ble godkjent av brukeren med fire valg: ordlyden «gyldige uker» og «gyldige salgsuker» beholdes, de 14 sesjonsloggene får et datert tillegg, tidsavbruddet bygges hvis det er trygt, og Windows-kravet beholdes. Brukeren endret også rekkefølgen: manuell testing før fletting av story-PR-en, endelig klonekontroll på flettet kode, og personvernskanning av hele prosjektets Git-historikk, ikke private filer utenfor prosjektet. VoiceOver gjentas ikke.
* Byggeagenten laget tidsavbruddet (`connect_timeout` 10 sekunder), sju tester, målingene i headless Chrome, historikkskanningen og tilleggene i sesjonsloggene (byggecommitene `82df046` og `95abb70`). Claude leste diffen, kjørte suiten med exit-status (1953 bestått) og committet.
* BMAD Code Review med fire skrivebeskyttede lag (Explore-agenter uten skriveverktøy; HEAD, status og diff uendret etterpå): 16 funn, 3 rettet i tre commits (`29c517a`, `4c47667`, `2e43716`), 1 utsatt, 1 håndtert i planen, 11 avvist. Sjekkpunktet i steg 1 ble ikke holdt, fordi oppdraget ba om selvstendig kjøring (ført som avvik).
* Brukeren godkjente push og PR etter at Claude hadde kjørt bare personvernstestene (2 bestått). [PR #76](https://github.com/IBE160-2026/G40-lyamouri/pull/76) ble åpnet med BMAD Review-kommentaren (permalenker med full hash). CI på `be281c4` og `41fb16a`: 1955 bestått, Ruff grønn, Windows-jobben grønn.
* Brukeren gjennomførte den manuelle runden på grenen (Mac Safari 18.6, responsiv visning ved fire størrelser, kontroll ved 320 px, iPhone 13 med iOS 27.0.1) og meldte resultatene i chat; de er ført slik de ble meldt, med det uverifiserte holdt adskilt. Claude oppdaterte README (tre nye rader og tre nye begrensninger, `41fb16a`) og målte NFR-8 (under 0,07 s for 30 og 32 produkter).
* Brukeren godkjente flettingen etter grønn CI. PR #76 er flettet som `87cea5f` (merge commit), og CI på `main` (kjøring 47346424777) er grønn med 1955 bestått.
* Klonekontroll på flettet kode: ny klone av `87cea5f`, de fem README-kommandoene, innlogget som `1001` med 30 produkter på 11 sekunder, og 1955 bestått i klonen. Historikkskanning av 455 commits og 1841 blober: ingen hemmeligheter og ingen forbudte filer; funnene er commit-metadata og én sti i eldre versjoner, ikke rettet.
* Statusene ved innlevering ble avgjort mot PRD-ens konsekvenser (en skrivebeskyttet agent kontrollerte hver av de tolv «delvis bygd»-radene, og Claude førte dem): 23 «bygd», 1 «delvis bygd» (FR-2) og 14 «ikke bygd». FR-3 er «bygd».
* Avslutning: sesjonsloggen, `issues.md`, `deferred-work.md`, sprintstatusen, QA-loggen, KI-styringsloggen (#65), statustabellen, sporbarhetsindeksen (rad 4.4) og denne loggen føres i en dokumentasjons-PR (grenen `docs/avslutning-story-4-4`) sammen med den maskerte sesjonseksporten. Story 4.4 er ikke erklært ferdig før den PR-en er flettet og CI er grønn. `/clear` er ikke brukt, og neste story er ikke startet.

### 5. desember 2026 – Forbedring 1: dokumentasjon og sporbarhet etter kvalitetsgjennomgangen (gjennomgang, spesifikasjon, bygging, review, PR og fletting)

* Brukeren ba først om en grundig, uavhengig og skrivebeskyttet kvalitetsgjennomgang av `main` (`37df4ad`) mot de sju sensorkriteriene, og så om en første forbedringsfase for dokumentasjon og sporbarhet. Fristen 15. desember 2026 kl. 23.59 og planlagt innlevering 13. desember er brukerens opplysning, ikke kontrollert mot Canvas av KI. Refleksjonsrapporten (del 2) er ikke mottatt, og ingen krav til den er laget.
* Gjennomgangen: fem skrivebeskyttede underagenter (prosess og KI-styring, funksjon og prognosefaglighet, design og tilgjengelighet, kode, sikkerhet og repo, README og åpne punkter) og Claudes egne kontroller (51 åpne og 214 lukkede punkter, 453 commits, forfatterkategoriene, passord-i-URL-skanning). Ingen P0. Rapporten ligger bare i chatten og i økteksporten. Én agentrapport ble flagget av auto-modus for mulig lekkasje av sensitiv informasjon; innholdet ble lest og hadde ingen hemmeligheter.
* Forbedring 1 ble kjørt som BMAD-build med `bmad-build` startet som skill. Fire skrivebeskyttede undersøkelsesagenter leste kildene (lærerens tilbakemeldinger, EXPERIENCE, spinen, åpne punkter, loggstrukturen, eksportene per story) før spesifikasjonen ble skrevet. Brukeren godkjente den hele (ca. 4 500 tokens, over BMADs 1 600) med tre byggeoppdrag og separate byggecommits i én PR, enpersonsgruppen som «bare fakta», og de øvrige beslutningene fra undersøkelsen.
* Bygging: fire `general-purpose` byggeagenter uten forhåndskontekst, hver med bare spesifikasjonen og én gruppe (G1 `d7d9563`, G2 `5042877`, G3 `6eab1c1`, G4 `f3f4251`). Claude leste diffen, kjørte suiten med exit-status (1954 bestått og 1 hoppet over), skannet tilføyd tekst og committet. Byggecommitene kom før reviewrettingene.
* BMAD Code Review: `bmad-code-review` startet som skill, steg 1 holdt og bekreftet av brukeren, fire skrivebeskyttede lag med identisk kontrollsum av treet før og etter. 35 funn ble til 4 patchgrupper (RC1 til RC4, hver egen commit av de gjenopptatte byggeagentene), 3 utsatte funn i `deferred-work.md` og resten avvist (tilfelle 66 i KI-styringsloggen). Kontrollen av G4 fant én utdatert setning i briefen (`6a81f4f`).
* Brukeren godkjente push og PR. [PR #78](https://github.com/IBE160-2026/G40-lyamouri/pull/78) ble åpnet med [BMAD Review-kommentaren](https://github.com/IBE160-2026/G40-lyamouri/pull/78#issuecomment-7440162962) (permalenker med full hash). CI på `2dba362`: 1955 bestått, Ruff grønn, Windows-jobben grønn. Brukeren godkjente flettingen; PR #78 er flettet som `14e4d3871935f1a5a991acc214fa971f30c6834c`, og CI på `main` (kjøring 47535467113) er grønn med 1955 bestått.
* Brukeren godkjente grenoppryddingen: grenen `docs/forbedring-1-dokumentasjon-og-sporbarhet` er slettet lokalt og på GitHub. De fire gamle story-grenene og historikken er urørt. 14 permalenker i PR #78 ble kontrollert før og etter slettingen: 0 feil begge ganger, samme resultat.
* Hva som er endret: fristen er ført som datert tillegg i levende dokumenter og endringslogger, README har innholdsliste og samlet skjermtabell og peker ikke lenger på en PDF som ikke finnes, `docs/README.md` og `docs/bmad-gjennomforing.md` er nye, alle 51 åpne punkter er klassifisert (50 åpne og 215 lukkede), epic 1 til 4 er `done`, og DESIGN, EXPERIENCE og spinen har versjon 1-notater. Den eneste kodeendringen er kommentaren «Epic 8» til «Epic 6» i `src/web/company_data.py`.
* Avslutning: den maskerte sesjonseksporten, sesjonsloggen, `issues.md`, QA-loggen, KI-styringsloggen (#66), sporbarhetsindeksen og denne loggen føres i en dokumentasjons-PR (grenen `docs/avslutning-forbedring-1`). Forbedring 1 er ikke erklært ferdig før den PR-en er flettet og CI er grønn. `/clear` er ikke brukt, og neste forbedringsfase er ikke startet.

### 6. desember 2026 – Forbedring 2: kvalitetssikring av prognoseberegninger, stabilitet og siste funksjonelle kontroller (undersøkelse, spesifikasjon, bygging, review, manuell runde, PR og fletting)

* Brukerens oppdrag: kvalitetssikre beregningene, funksjonaliteten og stabiliteten før innlevering, uten omfattende refaktorering og uten Epic 5 til 8, FR-9 eller FR-36. Utgangspunktet ble bekreftet: `main` `01827f628ff8aa481baf5980dc56e37e80051e23`, ren og synkronisert, 1954 bestått og 1 hoppet over lokalt, Ruff grønn. Fristen 15. desember 2026 og planlagt innlevering 13. desember er brukerens opplysning, ikke kontrollert mot Canvas av KI.
* `bmad-build` ble startet som skill. Tre skrivebeskyttede undersøkelsesagenter leste koden mot PRD-en, driftsspørsmålene (NFR-8, timeout, innlogging, `CompanySettings`, rullehint, kontrast) og lærerens kilder, sensorveiledningen og kvalitetsgjennomgangen. Funn: ingen beregningsfeil, men verdiene for alfa 0,1, alfa 0,9 og vindu 2 var ikke låst, kontrollskriptet var aldri committet, NFR-8-postene sa ulikt, og lærerens to tilbakemeldingsfiler inneholder ikke periodelengde, regelen om de tre første periodene eller 2 × median (de er PRD-regler).
* Spesifikasjonen ble lagt frem ved godkjenningspunktet med seks åpne spørsmål. Brukeren svarte: 30 s `statement_timeout`, `CompanySettings` som dokumentert begrensning uten migrasjon, rullehint bare når rammen kan rulles, kontrastunntaket beholdes, Safari-kontrollen gjelder sidelengs bevegelse (ikke NFR-8), og PRD-en er kravgrunnlaget siden det ikke finnes noen ytterligere lærerkilde. Én spesifikasjon med fire byggegrupper (ca. 1 830 ord, over BMADs grense) ble godkjent og committet `fd039ed5cf027209f2f895ebd4434a52e955cf00`.
* Bygging: fire `general-purpose` byggeagenter, G1 `0fb0fa9`, G2 `6d96d15`, G3 `6f513f5` og G4 `4216288`. Claude leste hver diff og kjørte suiten med exit-status før hver commit.
* BMAD Code Review: `bmad-code-review` som skill, steg 1 holdt og bekreftet av brukeren, fire skrivebeskyttede lag med identisk kontrollsum av treet før og etter. 29 rader i triageloggen ga fem rettingsgrupper (RC1 til RC5, hver egen commit) og én praktisk kontroll; resten ble avvist med begrunnelse (tilfelle 67 i KI-styringsloggen).
* NFR-8-skriptet ble kjørt av Claude etter reviewen fordi byggeagenten ikke fikk opprette databasen (50 produkter à 104 uker på serveren: 27, 29 og 34 ms). Brukerens manuelle runde 6. desember i Safari på Mac og Excel ga: rullehintet bestått, sidelengs bevegelse lik i appen og på en referanseside ved 820 × 1180, NFR-8 i Safari 86, 199 og 130 ms (navigasjonstid) og 483 av 483 kontroller i Excel. Testserverne ble stoppet og bare `prognose_manual` slettet; utviklingsdatabasen er urørt.
* Brukeren godkjente push og PR. [PR #80](https://github.com/IBE160-2026/G40-lyamouri/pull/80) ble åpnet med [BMAD Review-kommentaren](https://github.com/IBE160-2026/G40-lyamouri/pull/80#issuecomment-7456596105). CI på PR-en: 2094 bestått, Ruff og Windows-jobben grønne. Flettet av brukerens godkjenning som `ba2dcf2467133290da3b47ea9d24d92ebaaefeb9`; CI på `main` (kjøring 47644284762) grønn med 2094 bestått.
* Grenen `forbedring/2-kvalitetssikring-og-stabilitet` er slettet lokalt og på GitHub etter godkjenning. 8 permalenker i PR #80 ble kontrollert før og etter slettingen: 0 feil begge ganger, samme resultat.
* Hva som er endret: kontrollskript og differensialtest, seks håndregnede regnearkrader (483 av 483 i Excel), `statement_timeout`, lengdegrenser ved innlogging, rullehint, måleskript for NFR-8 og tester av lenker og epic-status. README og statustabellen er rettet til dagens tilstand, med daterte tillegg som spor.
* Avslutning: den maskerte sesjonseksporten, sesjonsloggen, `issues.md`, QA-loggen, KI-styringsloggen (#67), BMAD-oversikten, sporbarhetsindeksen og denne loggen føres i en dokumentasjons-PR (grenen `docs/avslutning-forbedring-2`). Forbedring 2 er ikke erklært ferdig før den PR-en er flettet og CI er grønn. Sluttkontrollen på siste commit, SM-2 med en uavhengig person, innleveringstaggen og refleksjonsrapporten (del 2) er ikke gjort. `/clear` er ikke brukt, og neste forbedringsfase er ikke startet.

### 6. desember 2026 – Leveransekontroll før innlevering (skrivebeskyttet gjennomgang) og dokumentasjons-PR

* Brukerens oppdrag: en skrivebeskyttet leveransekontroll og forberedelse til sluttkontrollen før planlagt innlevering 13. desember 2026, uten endringer i filer, kode, tester eller Git-historikk, uten servere, databaser, installasjon eller full testpakke. Utgangspunktet ble bekreftet: `main` `ca3b4f21d0ea64a81cfb09044357df2fabf35c2c`, arbeidstreet rent, lokal og ekstern `main` identiske, ingen åpne PR-er, CI-kjøring 47646677032 grønn med 2094 bestått. Fristen 15. desember og planlagt innlevering 13. desember er brukerens opplysning, ikke kontrollert mot Canvas av KI.
* Kildene ble lest av hovedøkta alene, uten underagenter: sensorveiledningen (lokal PDF, teksten hentet ut med PDFKit), lærerens to tilbakemeldinger, PRD, README, veiviseren, statustabellen, sporbarheten, alle 51 åpne punkter, `deferred-work.md` og QA-loggen. Lærerkrav, PRD-krav og Claudes anbefalinger ble holdt adskilt.
* Funn: README mangler tre ting en sensor kan trenge (Node.js for seks testbetingede hopp, Linux, og at `runserver` holder terminalen opptatt); total oppsettstid med installasjon og SM-2 med en uavhengig person er ikke gjort; Windows er uprøvd; fristen, innleveringsmåten og veiledningen for del 2 er ikke avklart. Ingen funn tilsa nye kodeendringer. Gjenbrukte testbevis (2094 bestått, 28 800 sammenligninger, 483 av 483 i Excel, Safari-runden) ble ikke kjørt på nytt.
* Resultatet (vurdering av de sju kriteriene som bevis og ikke karakter, risikovurdering, SM-2-testplan, spørsmål til forelesningen 7. desember og en prioritert innleveringsplan) står i sesjonsloggen [`953-2026-12-06-17-32-52-leveransekontroll-og-sluttkontrollforberedelse.md`](../.logs/mounia-03/953-2026-12-06-17-32-52-leveransekontroll-og-sluttkontrollforberedelse.md), med merkelappene verifisert, gjenbrukt, uverifisert og anbefaling. SM-2 er ikke gjennomført og ikke erklært bestått.
* Avvik som er dokumentert: midlertidige filer ble skrevet utenfor prosjektmappa uten å spørre, et gammelt tall ble brukt uten dato, og en ren dokumentasjons-PR ble gjort uten BMAD-spesifikasjon og Code Review (tilfelle 68 i KI-styringsloggen).
* Avslutning: den maskerte sesjonseksporten, sesjonsloggen, `issues.md`, QA-loggen, KI-styringsloggen (#68) og denne loggen føres i en dokumentasjons-PR (grenen `docs/avslutning-leveransekontroll`). Leveransekontrollen er ikke erklært avsluttet før den PR-en er flettet og CI er grønn. Ingen programkode, ingen README-endring og ingen nye manuelle tester. `/clear` er ikke brukt.

### 7. desember 2026 – Forbedring 3: SM-2 test 1 (mislyktes), README-rettingen og dokumentasjonen

* Brukerens oppdrag: en uavhengig, ikke-teknisk testperson gjennomførte en selvstendig SM-2-test (fersk klone i `~/Desktop/sm2-test-2026-12-07/`). Klonen gikk uten feil, men testpersonen hoppet over alle de fem oppstartskommandoene i README fordi hun ikke forsto at kodeblokken skulle kjøres i et terminalvindu, og åpnet nettadressen direkte i Safari. Testen ble avsluttet uten hjelp på under ett minutt. **SM-2 er ikke bestått.** Brukeren ba om at det faktiske resultatet dokumenteres, at README gjøres tydeligere for lesere uten teknisk erfaring etter full BMAD-prosess, og at SM-2 ikke erklæres bestått av denne byggingen.
* Rotårsaken ble lest i README.md: «i Terminal» stod som en bisats midt i en løpende setning, ingenting forklarte hva et terminalvindu er, Docker Desktop-oppstart var bare nevnt i en tabell, og ingen setning sa når det er trygt å åpne nettleseren — i tillegg til de tre README-hullene fra leveransekontrollen 6. desember (Node.js, Linux, at `runserver` holder terminalen opptatt).
* `bmad-build` ble startet som skill. Spesifikasjonen ([spec-improvement-3-readme-for-ikke-tekniske-lesere.md](../_bmad-output/implementation-artifacts/spec-improvement-3-readme-for-ikke-tekniske-lesere.md)) ble lagt frem og godkjent av brukeren med seks bindende presiseringer, deretter justert og godkjent uendret i sin helhet («Alternativ 1»).
* Bygging og review: tre runder, alle med tre skrivebeskyttede, kontekstfrie reviewlag (Blind Hunter, Edge Case Hunter, Verification Gap). Runde 0 og runde 1 endte i `bad_spec`-tilbakeløp (Linux-selvmotsigelse, selvmotsigende nummereringskrav, udefinert jargon og en ikke-etterprøvbar påstand i runde 0; en Markdown-listestruktur som ville brutt i stykker på GitHub i runde 1, verifisert mot GitHubs eget Markdown-API). Runde 2 ble rettet med en direkte patch til samme byggeagent (tapte «hvor finner jeg appen»-detaljer og en svak testkontroll, delvis funnet via et sent ankommet reviewresultat fra forrige runde). Full detalj i spesifikasjonens Review Triage Log og Spec Change Log; tilfelle 69 i KI-styringsloggen.
* Claude verifiserte selv etter hver runde og etter patchen, ikke bare agentrapportene: full `uv run pytest` (2096 bestått, 0 hoppet over), `uv run ruff check` og `format --check` (grønne), personvern- og hemmelighetssøk i hver diff (ingen treff), og README-toppens struktur gjenrendret mot GitHubs Markdown-API (ingen brutte lister). Ingen applikasjonskode er endret.
* Lokal build-commit (ikke pushet): `ab194c38de755c5518f18ee019ee89baf2c9d6cf`, fire filer (`README.md`, `tests/test_readme.py`, ett nytt utsatt funn i `deferred-work.md`, den nye spesifikasjonsfilen).
* På brukerens forespørsel: Docker Desktop kjørte fordi databasecontaineren `g40-lyamouri-db-1` allerede var oppe (ikke startet av noen kommando i denne økta); prosessvisningen viste Docker Desktops egen, generelle VirtioFS-fildeling til `/Users`, `/Volumes`, `/private`, `/tmp` og `/var/folders` — standard appoppsett, ikke noe prosjektspesifikt. Skrivebeskyttet kontroll, ingenting endret eller slettet.
* Prosessavvik, dokumentert uten å rekonstruere historikken: (1) hele byggingen, begge tilbakeløpene og rettepatchen skjedde i samme uncommitted arbeidstre, med én samlet build-commit til slutt i stedet for separate build- og reviewcommits som i Forbedring 1/2; (2) Edge Case Hunter sitt resultat for reviewrunde 1 kom tilbake etter at runde 2 allerede var startet basert på bare to av tre lag.
* Dokumentasjon ført i samme byggesyklus, med den faktiske commit-hashen: QA-loggen (oppføringen 2026-12-07), statustabellen (tillegg 7. desember, SM-2-punktet skjerpet, ikke lettet), `.logs/mounia-03/issues.md` (SM-2-linjen fått en datert merknad, ikke lukket), KI-styringsloggen (#69), denne loggen, og en ny seksjon i sesjonsloggen [`953-2026-12-06-17-32-52-leveransekontroll-og-sluttkontrollforberedelse.md`](../.logs/mounia-03/953-2026-12-06-17-32-52-leveransekontroll-og-sluttkontrollforberedelse.md).
* **SM-2 er ikke erklært bestått.** Testmappa fra 7. desember er urørt og beholdes til en ny, uavhengig oppfølgingstest med en fersk, egen klone. Maskert sesjonseksport, push og PR er ikke gjort; venter på brukerens godkjenning. `/clear` er ikke brukt.

### 8. desember 2026 – SM-2 test 2 (bestått) og oppfølgingen etter Forbedring 3

* Brukerens oppdrag: klargjøre en ny, isolert testmappe for en fersk klone av `main` etter PR #83 (`~/Desktop/sm2-test-2026-12-08/`), kontrollere Docker/database/porter uten å påvirke hovedprosjektet, og la en ny, uavhengig testperson selv følge den rettede README-en uten hjelp fra brukeren eller KI.
* Claude fant at hovedprosjektets database allerede holdt host-port 15432 (hardkodet i `compose.yaml`, AD-14), som ville kollidert med testklonens egen `docker compose up`. Brukeren godkjente et midlertidig `docker compose stop` av hovedprosjektets container (container og volum beholdt); portene 15432 og 8000 ble kontrollert fri etterpå.
* Testen 8. desember: ny, uavhengig testperson, fersk klone, ingen hjelp. **Selvstendig kloning, oppstart, innlogging innen cirka 6 minutter (mål: høyst 15 minutter, SM-2) og funksjonskontrollene er bestått på macOS.** «Prøv selv»-steg 3–7 ga riktige resultater, omstart med bevaring av innstillinger fungerte (FR-4, SM-5), og feil innlogging ga en forståelig feilmelding. **Installasjon med en ny, tom database er ikke verifisert**, av grunnen under.
* Presisert etter brukerens instruks: testet på **macOS**, med `uv`, Docker Desktop og `git` forhåndsinstallert — **ikke Windows**, og **ikke installasjon på en helt ren maskin**; begge er fortsatt ikke testet (D-3 uendret).
* Prosessavvik (skrivebeskyttet kontroll av hovedøkta): fordi alle tre mappene heter likt («G40-lyamouri»), ga Docker Compose samme standard prosjektnavn, og testklonens `docker compose up` overtok stilltiende hovedprosjektets eksisterende database-volum (opprettet 2026-11-20) i stedet for å lage et eget. En skrivebeskyttet kontroll av data og innstillinger (ikke bare antall bedrifter og produkter, men også innstillingsverdiene, 5016 salgsuker totalt og de navngitte referanseproduktene) bekreftet at ingen data gikk tapt, ble endret eller duplisert — kontrollert både rett etter testen og igjen etter opprydding. Testens database var likevel ikke en tom/fersk database.
* Opprydding utført med brukerens godkjenning og sikkerhetskrav: volumet (`g40-lyamouri_pgdata`) identifisert og bekreftet før noe ble gjort; testklonens container stoppet og fjernet (`docker compose down`, uten `-v`); hovedprosjektets container gjenopprettet fra hovedprosjektmappa (`docker compose up -d --wait`, samme volum); data og innstillinger kontrollert på nytt og funnet uendret; full `uv run pytest` grønn (2096 bestått) både før og etter. Testmappene (`~/Desktop/sm2-test-2026-12-07/` og `~/Desktop/sm2-test-2026-12-08/`) er senere slettet (8. desember 2026) med brukerens godkjenning, etter at de nøyaktige stiene var kontrollert; hovedprosjektets databasevolum er uberørt.
* Avgrenset, teknisk oppfølgingskontroll (godkjent av brukeren, utført av KI — ikke av en uavhengig person): en tredje, engangsklone i scratchpad-mappa med et unikt `COMPOSE_PROJECT_NAME` og en lokal `compose.override.yaml` (ikke committet, bare port 15433 med `!override` for å unngå at Compose slo sammen portlistene — det første forsøket uten `!override` gjorde nettopp det og feilet mot hovedprosjektets port). Eget volum, bekreftet tomt før migrering; `migrate` (17 migreringer), `load_seed` («2 bedrifter med 62 produkter og 5016 salgsuker», kommandoens egen utskrift), og et ekte HTTP-innloggingsforsøk med `curl` (CSRF-token og cookie hentet først, så POST, `302` til `/produkter/`, riktig side vist). Ryddet opp fullt etterpå (`docker compose down -v` i engangsmappa, trygt siden volumet var eget og uten delt historikk); hovedprosjektets container og volum uberørt gjennom hele kontrollen (bekreftet før og etter); full `uv run pytest` fortsatt grønn.
* Skillet er ført tydelig i dokumentasjonen: den uavhengige brukertesten dekker SM-2 sitt krav om en person utenfor gruppen; den tekniske oppfølgingskontrollen (KI) dekker bare migrering/seeding/innlogging mot en fersk database, og erstatter ikke kravet om en person.
* Dokumentasjon: QA-loggen (oppføringen 2026-12-08), statustabellen (tillegg 8. desember), `.logs/mounia-03/issues.md` (SM-2-linjen fikk en datert merknad; Windows-delen og installasjon mot en ny, tom database står fortsatt åpne), denne loggen og en ny seksjon i sesjonsloggen [`953-2026-12-06-17-32-52-leveransekontroll-og-sluttkontrollforberedelse.md`](../.logs/mounia-03/953-2026-12-06-17-32-52-leveransekontroll-og-sluttkontrollforberedelse.md).
* Ingen commit, push, PR eller `/clear` er gjort; venter på brukerens godkjenning.

### 8. desember 2026 – Manuell sluttkontroll etter PR #84, avviket i rulleposisjonen og rotårsaken

* Etter at dokumentasjons-PR #84 (Forbedring 3-oppfølgingen) var flettet, gjennomførte brukeren selv de seks resterende nødvendige manuelle testene fra «Manuell runde» i `issues.md`, i et nytt isolert testmiljø (unikt Compose-prosjekt `prognose-manual-test`, eget volum og nettverk, port 15434/8010, siden midlertidig bundet til Mac-ens lokalnettsadresse for iPhone-testen med den dokumenterte `PROGNOSE_LAN_HOST`-variabelen, AD-13, ingen fil endret). Klonet fra `main` på `ddca850`, bekreftet identisk `src/`-, test- og README-tilstand som `4420105` (`git diff --stat`), slik at tidligere SM-2-testbevis og denne runden dekker samme endelige kodeversjon.
* Fem av seks tester bestått: omstart med en innstilling endret i skjemaet (FR-4, FR-22, SM-5, Sikkerhetsmargin 10 → 50 %, «11 → 17» bevart etter omstart); «Forklaring»-teksten i Safari på Mac (FR-26, SM-6); eksponentiell glatting og «holdt utenfor»-tilstanden (FR-6, FR-16, FR-35, med forbehold om at det viste tallet 21,0 ikke er uavhengig kontrollert mot regnearket for denne ad hoc-kombinasjonen); ingen automatisk zoom på ekte iPhone 13 (NFR-6); søk med tastatur og uten script (NFR-6, NFR-11); arbeidsark og diagram for fire produkter (10012, 10025, 10004, 10040) ved flere bredder og på ekte iPhone 13 (NFR-6, NFR-11).
* Den sjette testen fant et ekte avvik: produktlisten mister rulleposisjonen etter Safaris tilbakeknapp ved skrivebordsbredde (1366 × 768). En første hypotese (et gjenværende søkeord i søkefeltet fra en tidligere deltest) ble forkastet ved en kontrollert gjentakelse i en ny fane med helt tomt søkefelt, som reproduserte avviket likt.
* Rotårsak identifisert av Claude ved kodelesing (ingen endring): `src/web/static/web/app.js` bruker én delt `sessionStorage`-nøkkel for produktlisten, som finnes både på oversikten og på produktsiden (samme delvisning, `_product_list.html`). Når produktsiden forlates, overskriver dens egen `pagehide`-lytter oversiktens korrekt lagrede posisjon med produktsidens egen, urelaterte sidelinje-verdi (som regel 0), før oversikten laster på nytt og finner ingenting å gjenopprette.
* En minimal retting (bare `app.js` og dens testfil, ingen konsekvens for NFR-10, isolasjon eller annen funksjonalitet) ble spesifisert og lagt fram for godkjenning. **Brukeren godkjente ikke rettingen (Forbedring 4):** UX-DR36 er ikke et må-ha-krav, og avviket beholdes som en kjent, akseptert UX-begrensning. Rettingen er ført som et åpent, fremtidig forbedringspunkt i `issues.md`, ikke forkastet.
  **Korrigering (2026-12-09):** denne vurderingen var upresis — se seksjonen under.
* Dokumentasjon: QA-loggen (ny oppføring 2026-12-08 med full testtabell og rotårsaksanalysen), statustabellen (nytt tillegg 8. desember), `issues.md` (de seks testpunktene lukket med resultat, pluss ett nytt, åpent forbedringspunkt for rettingen), `docs/sporbarhet.md` (ny linje under Forbedring 3) og denne loggen.
* Testmiljøet avsluttet trygt: `docker compose -p prognose-manual-test stop` (container og volum bevart, ikke slettet) og serverprosessene avsluttet. Hovedprosjektets database (`g40-lyamouri-db-1`, port 15432) og Git-status kontrollert uendret under og etter hele runden.
* Ingen kodeendringer, commit, push, PR eller `/clear` er gjort; venter på brukerens godkjenning.

### 9. desember 2026 – Forbedring 4 bygget, reviewet og verifisert: produktlisten lagrer ikke lenger rulleposisjon fra produktsiden

* Etter en uavhengig kildekontroll (sensorveiledningen, begge lærertilbakemeldingene, PRD, `epics.md`) omgjorde brukeren utsettelsesbeslutningen fra 8. desember: UX-DR36 er en delklausul i et Must-prioritert akseptansekriterium (Story 2.11), ikke en fritt flytende bør-ha-detalj.
* Bygging, tre iterasjoner. Iterasjon 1 (signal `chartFrames.length === 0`) ble reversert etter at alle tre reviewlag fant det upålitelig for produkter uten salgshistorikk (`intent_gap`). Iterasjon 2 (signal `#valgt-produkt`) fikk et reviewfunn om at listens klikk-håndtak manglet samme vakt som `pagehide`-registreringen (`patch`, rettet direkte). Committet som `62f892a` (kode) og `bea6eb5` (spesifikasjon med reviewfunn) — direkte på lokal `main`, se prosessavviket under.
* Manuell test i isolert miljø (Safari, 1366 × 768, tomt søkefelt): **ikke bestått**, til tross for at serveren bekreftet å levere den oppdaterte koden. Undersøkelse (med godkjent, midlertidig diagnostikk-logging i en isolert testklone, aldri i hovedprosjektet) fant to separate mekanismer: en forkastet hypotese («mekanisme A», en antatt opptegningsrace, i virkeligheten en forurenset test — et gjenværende søk i nettleserhistorikken filtrerte listen server-side) og en bekreftet, reell feil («mekanisme B»: den eksisterende tilbakehurtigbuffer-sikkerhetsmekanismen, AD-6/NFR-10, kan nullstille listens rulleposisjon før noe skript kjører, og oversiktens egen lagring kan da lagre denne falske nullverdien under en tvungen omlasting).
* Iterasjon 3 rettet mekanisme B med et undertrykkingsflagg. BMAD Code Review (instruert til å lese hele `app.js`, ikke bare diffen) fant at flagget opprinnelig også kunne undertrykke det eksplisitte klikk-til-valg-lagringen — rettet ved å flytte vakten til kun `pagehide`-registreringen (`patch`). 2103 automatiske tester bestått, Ruff grønn.
* Avsluttende manuell Safari-kontroll: første forsøk ikke bestått (en sannsynlig, ikke endelig bevist årsak: en gammel, hurtigbufret `app.js` i samme nettleserfane fra tidligere diagnostikkrunder), andre forsøk bestått etter å ha tømt Safaris buffer, bekreftet visuelt. Fire scenarioer i tillegg bekreftet i en ekte WebKit-motor (Playwright, installert isolert utenfor prosjektet) — denne automatiserte evidensen erstatter ikke den manuelle Safari-kontrollen, men er gjenbrukt for scenario 2–4 i stedet for å gjenta alle fire for hånd.
* **Prosessavvik, dokumentert ærlig:** byggingen skjedde direkte på lokal `main`, ikke på en dedikert forbedringsgren som i Forbedring 1–3. Rettet opp før push ved å opprette grenen `forbedring/4-rulleposisjon-i-produktlisten` fra nåværende `main`-posisjon (`bea6eb5`), uten å miste noen lokale commits.
* Iterasjon 3s commits (lokale, ikke pushet): kode `cff0b4785532227a301791353781b112fcebfc72`, spesifikasjon med reviewfunn `7c0c53f99057cbf6b7d5a1bcda4d8c23785ffe6b`.
* **Oppdatering (2026-12-09):** pushet, flettet via [PR #85](https://github.com/IBE160-2026/G40-lyamouri/pull/85) som `d7112cfeb551bd5672ab571a95c3500a3f215a99`; se avslutningsseksjonen under for full detalj.
* Dokumentasjon: QA-loggen (ny oppføring 9. desember, med dateret korrigering av 8. desember-oppføringens «ikke et må-ha-krav»-vurdering), statustabellen, `docs/sporbarhet.md` (ny «Forbedring 4»-seksjon), `issues.md`, denne loggen og en ny sesjonsloggseksjon.
* Verifisert: Safari ved 1366 × 768 (ekte, manuell). Uverifisert: Chrome, Firefox, Edge, andre skjermbredder.
* Dokumentasjons-PR #86 flettet som `0816357264f6ddc5d75ace6a497d9aee2ef29e7d`, CI grønn på `main` (kjøring 48321138785). Lokal `main` fast-forwardet `d7112cf` → `0816357`. Forbedring 4 er avsluttet.

### 9. desember 2026 – Endelig leveransekontroll av Del 1 (alle sju vurderingskriterier)

* Oppdrag: etter at Forbedring 1–4 var avsluttet, en endelig leveransekontroll av hele Del 1 mot gjeldende krav, sensorveiledningen og begge lærertilbakemeldingene — systematisk per vurderingskriterium, med dokumentert evidens og ærlig markering av det som ikke er verifisert.
* Metode: tre uavhengige, skrivebeskyttede undersøkelser (teknisk i to ferske, isolerte kloner med eget Compose-prosjektnavn og egen database hver, aldri i hovedprosjektets database; kravmatching mot sensorveiledning og lærertilbakemeldinger).
* Resultat per kriterium, med evidens og gjenstående punkter, står i [QA-loggens oppføring 9. desember](qa-logg.md#2026-12-09--endelig-leveransekontroll-av-del-1-alle-sju-vurderingskriterier-tre-uavhengige-undersøkelser-ingen-reelle-leveransehindringer-funnet). **Konklusjon: ingen reelle leveransehindringer funnet.**
* README fulgt ordrett fra en fersk klone i begge isolerte miljøene: oppsett, testinnlogging, kjerneflyten, omstart med bevart innstilling, og bekreftelse på at ingen Claude-tilgang eller API-nøkkel trengs — alt bestått. De 2103 testene fra Forbedring 4 gjenbrukt og uavhengig reverifisert i begge miljøene (2103 bestått, Ruff grønn).
* Lærerens tilbakemeldinger kontrollert på nytt: ingen uadresserte punkter funnet i PRD- eller brief-tilbakemeldingen.
* To mindre funn rettet, godkjent av brukeren: (1) tre historiske qa-logg-oppføringer (story 3.2 og 3.3) som feilaktig påsto at `tilbakemelding-product-brief.md` ikke lå i repoet, har fått daterte korrigeringsnotater — historikken er bevart uendret, ikke omskrevet; (2) tre allerede flettede grener (`fix/story-2-11-opprydding`, `story/1-6-generate-the-synthetic-seed-data`, `story/2-11-go-through-the-weeks-products-and-find-a-product-quickly`) slettet etter lenkekontroll før og etter; den uflettede grenen `story/1-1-project-skeleton` beholdt.
* Prosessavvik dokumentert ærlig: to av de tre undersøkelsene kjørte hver sin fulle test- og Ruff-pakke uavhengig av hverandre, noe som ikke var strengt nødvendig siden resultatet allerede var kjent fra CI.
* Fortsatt uavklart, ikke antatt løst: innleveringstaggen er ikke laget, Canvas-fristen er ikke bekreftet av Claude, og Del 2 (refleksjonsrapporten) er ikke startet.
* Testmiljøene revet ned (`docker compose down -v`); hovedprosjektets database og Git-status kontrollert uendret under og etter.

### 9. desember 2026 – Lærerens offisielle avklaring, dokumentasjonsoppdatering og README-regresjonstest

* Oppdrag: brukeren meldte en offisiell avklaring fra læreren (frist, tag, WISEflow, 70/30-fordeling, publisering, API-nøkler, PRD-vurdering) og ba om at dokumentasjon og åpne punkter oppdateres tilsvarende, og at de tidligere anbefalte README-rettingene (Node.js, Linux, `runserver`) godkjennes og gjennomføres.
* Avklaringens innhold (oppgitt av brukeren, ikke selv kontrollert av Claude mot Canvas eller WISEflow): frist 15. desember 2026; kodebasen kun på GitHub; **læreren oppretter innleveringstaggen selv**; refleksjonsrapporten leveres som Markdown i WISEflow, personlig, egne ord; 70/30-fordelingen er brukerens egen tolkning av meldingen; publisering bekreftet unødvendig (DR-10); API-nøkler skal ikke lastes opp, bare dokumenteres; appen vurderes særlig mot PRD-kravene.
* Dokumentasjon oppdatert: `docs/statustabell.md`, `docs/sporbarhet.md`, `.logs/mounia-03/issues.md` (README-gapet og innleveringstaggen lukket med `[x]`; forelesningsspørsmålene delvis besvart — sensors operativsystem/Docker og «proposal» fortsatt ubesvart).
* README-funnet: en kildekontroll (`git log -S` mot README.md) viste at alle tre anbefalte faktaene allerede var skrevet inn 7. desember 2026 i commit `ab194c3`, som et sideeffekt av Forbedring 3s README-omskriving — ett døgn etter at gapet ble funnet 6. desember. Ingen ny README-tekst var nødvendig. Lagt til én regresjonstest, `tests/test_readme.py::test_the_readme_names_node_linux_and_that_runserver_keeps_the_terminal_busy`, bygget direkte (ikke via underagent eller full `bmad-build`-spesifikasjon — begrunnet avvik, siden ingen designbeslutning var nødvendig). `uv run pytest tests/test_readme.py` ga 28 bestått; `tests/test_traceability.py` og `tests/test_links_and_status.py` kjørt på nytt etter dokumentasjonsendringene (72 bestått samlet). Ingen påstand om manuell verifisering av Windows eller andre nettlesere/skjermbredder er gjort.
* Ført som [tilfelle 76 i KI-styringsloggen](ki-styringslogg.md#76-et-åpent-punkt-som-ba-om-en-retting-som-allerede-var-gjort-tre-dager-tidligere-funnet-ved-en-kildekontroll-9-desember-2026).
* Gjenstående, uendret: forelesningsspørsmålene (sensors OS/Docker, «proposal») fortsatt ubesvart; refleksjonsrapporten (del 2) ikke startet; ingenting committet, pushet eller åpnet som PR ennå — venter på brukerens godkjenning.

## 4. Videre dokumentasjon

Nye arbeidsøkter skal føres inn med dato. Hver oppføring skal beskrive hva som faktisk ble gjort, hvilke beslutninger som ble tatt, og hva som gjenstår. Arbeid skal ikke føres som fullført før det er kontrollert.
