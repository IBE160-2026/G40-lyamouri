# Story 2.10: diagrammet «Hva skjer med salget?» og tekstalternativet

## 2026-11-28 kl. 14:48 — Mounia-03

### Oppgave
Starte BMAD story 2.10 («Show the sales history and the forecast in a chart, also as text») etter story 2.9: kontrollere at `main` var ren og synkronisert, lese sprintstatus, Epic 2, kravene og designfilene, legge fram valg og plan, og så bygge, teste, mutasjonsteste og gjennomgå storyen med BMAD Code Review (fire skrivebeskyttede granskere). Brukeren utførte de manuelle testene i Safari og ba om rettelser, dokumentasjon, kontroll mot BMAD-bruk, lærerens tilbakemelding og sensorgrunnlaget, og tre lokale commits. Ingen push, pull request eller story 2.11.

### Plan
- Spesifikasjon: [spec-2-10-…](../../_bmad-output/implementation-artifacts/spec-2-10-show-the-sales-history-and-the-forecast-in-a-chart-also-as-text.md). Brukeren godkjente de tre valgene (ordlyden i katalogen, hul trekant for uvanlig uke som holdes utenfor, minst 12 px mellom ukene), spesifikasjonen og alternativ A (scriptet som åpner et langt diagram ved de nyeste ukene), og senere alternativ A for AA-1 og AA-4 (den frosne delen endres til tallene og tittelen fra byggingen).
- Bygge inline (underagenter bare til de fire granskerne): `web/chart.py` (ren geometri), `explanation/chart.py` (tekster), mal, stilark, `app.js`, tester mot regnearket, katalograder i `EXPERIENCE.md`.
- Måle i hodeløs Chrome, mutasjonsteste, BMAD Code Review med triage, brukerens manuelle test i Safari, rettelser, retest, dokumentasjon, tre commits etter godkjenning.

### Resultat
- **Commits (lokale, ikke pushet):** `4be47a7` (kode, tester og meldingskatalogen: 19 filer) og `55e18de` (spesifikasjonen og dokumentene). Denne loggen er den tredje.
- **Bygget:** diagrammet mellom beslutnings- og tillitspanelene og arbeidsarket: hele historikken og de tre neste ukene med scenariobånd, markører for utsolgt (hul rød firkant med stiplet bro), uvanlig (rav trekant med salget, hul når holdt utenfor) og nytt nivå (rombe), «Siste 12 uker», årstall på uke 1, tegnforklaring, tittel og sammendrag, og «Tabell med alle ukene i grafen». Ukene ligger minst 12 px fra hverandre (bredde 840 opp til 49 uker, rundt 1500 for 104), og rammen åpnes ved de nyeste ukene av `app.js`. Salget ved en uvanlig uke står synlig på første side der det ikke dekker en annen markør.
- **Tester:** 1276 består og 1 hoppes over (Docker), mot 1192 og 1 før storyen. Ruff og `makemigrations --check` er rene. 41 mutasjoner, alle fanget (to overlevde og koden de gjaldt ble fjernet). Målt i hodeløs Chrome: tre runder (20, 20 og 24 målinger) ved 320, 390, 820 og 1366 px.
- **BMAD Code Review:** fire granskere (Blind Hunter 18, Edge Case Hunter 9, Verification Gap 3 og Acceptance Auditor 8 funn): 38 funn i 28 grupper, 13 rettet, 2 utsatt (`deferred-work.md`), AA-1 og AA-4 avgjort av brukeren, 12 avvist. Kontrollsummen av treet var identisk før og etter reviewen.
- **Manuell test i Safari (brukeren):** 10012 ved 320, 390, 820 og 1366 px, 10004, 10025, 10040, 20006 og 20018 fungerte, fokusringen er bekreftet. Avvik: rullingen ved innlasting virket ikke. Årsak (en slutning, ikke målt i Safari): `app.js` og `app.css` leveres uten `Cache-Control`, så Safari beholdt et eldre script. Rettet med versjonerte adresser (`asset`-taggen, AD-11) og et mer robust script, og testet med en atferdstest i `node`. **Retest bestått:** 10012, Cmd + R, grafen åpnet ved uke 45 med prognosen synlig. Den ekte iPhone 13 utgikk og er ikke utført.
- **Salget ved uvanlige uker (FR-16):** reviewrettingen som skjulte tallet ved tette uker avvek fra epicens «med salgsverdien» og er erstattet av en kollisjonskontroll.
- **Dokumentasjon:** spesifikasjonen (beslutninger, Spec Change Log, Review Triage Log med MT-1 og MT-2), QA-loggen (målinger, manuelle kontroller, feil fra bygging, review og manuell test, og kontroll mot DoD, BMAD-bruk og sensorgrunnlaget), KI-styringsloggen (oppføring 47), arbeidsloggen, statustabellen, `deferred-work.md`, AD-11 og endringslogger, DESIGN.md og `EXPERIENCE.md`. Sprintstatusen står på `review` og spesifikasjonen på `in-review` til flettingen og CI.
- **Kontroll mot BMAD, lærerens tilbakemelding og sensorgrunnlaget:** `bmad-build` og `bmad-code-review` ble ikke startet som skiller, men fulgt for hånd i innhold og artefakter; underagentene var `sonnet`-alias og kjørte i bakgrunnen; alle rettingene ligger i én kodecommit i stedet for én per funn. Lærerens PRD-tilbakemelding er lest i sin helhet, briefens bare i begynnelsen. Den originale sensorveiledningen ligger ikke i repoet. Alt er ført i QA-loggen med begrensninger.
- **Personvern:** skanning av alle tilføyde linjer og nye filer før hver commit ga null treff på stier, e-postadresser, private IP-adresser og nøkler. Commit-forfatteren er noreply-adressen.
- **Rydding:** serveren er stoppet; midlertidige tegnefiler lå utenfor repoet og i den midlertidige arbeidsmappen; ingen tmp-filer i repoet.
- **Lukket i `issues.md`:** UX-punktet om symbolene i tegnforklaringen (regelen `.chart svg{width:100%}`) og story 2.9-punktet om `.decide + .sheet` og felles ord for markørene.

### Åpne punkter
- iPhone 13 og VoiceOver for diagrammet er ikke testet (NFR-6, NFR-11); retesten i Safari gjaldt bare 10012, og Safari-versjonen er ikke oppgitt av brukeren (18.6 på macOS 15.6.1 er lest fra systemet, ikke bekreftet).
- Sesjonseksporten av story 2.10 (`/export`, kjøres av brukeren; Claude maskerer og fører den inn i en siste dokumentasjons-PR).
- Story 5.1: sammendraget og bildetekstene til diagrammet leser bare uke 1 og må skrives per uke, sammen med båndet, når sesongjustering gir ulike uker (`deferred-work.md`).
- Epic 3: prøve «Uvanlig uke, holdt utenfor» (hul trekant, tegnforklaringen og tabellen) manuelt i nettleseren når innstillingene kan endres; til da er det bare automatiske tester.
- Kontrast i diagrammet: grunnlinjen (2,35:1) og rutenettet og linjen «Siste 12 uker» (1,36:1) er under 3:1 etter DESIGN.md; kontrasten er regnet ut og ikke målt med verktøy, og om sensor godtar dekoren er ikke verifisert (vurder i story 4.2 og 4.4).
- To nabotrekanter for uvanlige uker overlapper hverandre med 8 px ved 12 px mellom ukene (designets 20 px brede trekant); bare tallene og de andre markørene holdes fra hverandre.
- Neste story: starte `bmad-build` og kjøre `bmad-code-review` som skiller (eller dokumentere at de følges for hånd), og la hver retting fra reviewen bli en egen commit, siden rutinen i `epics.md` krever det og story 2.10 brøt det.

## 2026-11-28 kl. 15:47 — Mounia-03

### Oppgave
Før SSH-push sikre etterlevelse av BMAD og lærerkravene: kjøre den faktiske BMAD Code Review-workflowen (modellnivå, synkron kjøring, dokumentasjon), kontrollere eksisterende kode og de 38 tidligere funnene uten unødvendig omarbeid, lese lærerens tilbakemeldinger og kontrollere mot sensorkriteriene uten å påstå at originalen er sjekket, og dokumentere hva som ble gjort manuelt, hva som nå er gjort som skille og hvilke avvik som ikke kan rettes i ettertid. Ikke endre commits eller historikk, og ikke pushe, lage PR eller starte story 2.11.

### Plan
- Kjøre `bmad-code-review` som skille (aktivering, trinn 1 til 4) på `git diff main...HEAD` for `src`, `tests` og planleggingsdokumentene, med fire underagenter som arver øktas modell.
- Verifisere de avgjørende påstandene mot koden, triagere mot de 38 tidligere funnene, og skrive resultatet i spesifikasjonens «Review Triage Log, second pass» og i `deferred-work.md`.
- Lese lærermaterialet og sensorkriteriene, kontrollere FR-25 over bretten, og føre alt i QA-loggen, KI-styringsloggen og arbeidsloggen. Stoppe for brukerens valg før noe rettes eller committes.

### Resultat
- **Review som skille:** 31 funn (BH 12, EC 9 med to krav, VG 3, AA 7) i 22 grupper: 2 valg for brukeren, 6 rettinger, 5 utsatt og 9 avvist. Ingen høye funn. Modellen er bekreftet som `claude-sonnet-5-5` (feilmeldingen fra en rate limit og agentenes egen rapport). Agent-verktøyet har ingen blokkerende modus, så synkron kjøring var ikke mulig; alle fire stoppet på en rate limit og ble gjenopptatt fra lagrede transkripsjoner, og kontrollsummen av 279 filer var identisk før og etter.
- **Viktigste funn:** verdiaksen ligger inne i den rullede SVG-en og er ute av syne når rammen åpner ved de nyeste ukene (valg); den frosne teksten sier «tre eller fire rutelinjer» og «174 bred» der koden gir to til fire og 169 (valg); `node`-testen av scriptet hoppes over uten `node`, og CI har ingen `setup-node` (utsatt, krever SSH-push av en workflow); `pageTouched` bør bare telle berøring i diagramrammen (retting).
- **Dokumentert:** spesifikasjonen (Review Triage Log, second pass), `deferred-work.md` (fem utsatte), QA-loggen (hva som ble gjort manuelt, hvilke trinn som nå er gjort, avvik som ikke kan rettes i ettertid, lærertilbakemeldinger og sensorgrunnlag), KI-styringsloggen og arbeidsloggen. Dokumentasjonen er ikke committet.
- **Lærermaterialet:** tilbakemeldingen på PRD-en og briefen og avklaringen om publisering er lest i sin helhet; de avledede dokumentene er lest delvis (avkortede linjer). Den originale sensorveiledningen ligger ikke i repoet og er ikke påstått kontrollert. FR-25: diagrammets overskrift og øvre kant ligger over bretten ved 1366 × 640.
- **Ikke gjort:** ingen kode er endret, ingen commit gjort for denne dokumentasjonen, og ingen push, pull request eller ny story. Eksisterende commits (`4be47a7`, `55e18de`, `0d9d57e`) er urørt.

### Åpne punkter
- Valg: skal verdiaksen gjentas ved høyre kant av prognoseflaten, være en fast akse utenfor rammen, eller beholdes som den er (verdiene står i bildetekstene, sammendraget og tabellen).
- Valg: skal den frosne teksten endres til koden og mockupen (rutelinjer to til fire, prognoseflate 169 px), eller skal koden endres.
- Seks rettinger venter på brukerens valg: ordlyden om at ukene «holdes fra hverandre» ved 12 px, `pageTouched` bare for berøring i diagramrammen, fem testdocstringer uten beskrivelse, docstringen om at geometrien «ikke leser noen innstilling», og to rettelser i spesifikasjonen (testoppgaven og Code Map).
- `node`-testen av scriptet hoppes over uten `node`, og CI har ingen `setup-node`: legg til `actions/setup-node` (en workflow-endring, så SSH-push) eller la hoppet bli en feil når `CI` er satt; ikke sjekket om kjøremiljøet allerede har node.
- Utsatt fra andre gjennomgang: tester for `asset`-taggens reserve når filen ikke finnes, for `ABOVE_RIGHT` og reserven `ABOVE`, og en test som knytter markørstiene i malen til konstantene (`deferred-work.md`).

## 2026-11-28 kl. 16:00 — Mounia-03

### Oppgave
Fullføre story 2.10 helt etter den andre BMAD Code Review: alternativ A for verdiaksen, den frosne spesifikasjonsteksten rettet til koden, alle seks rettinger samlet (inkludert `pageTouched`, testbeskrivelser og dokumentasjon), kontroll av Node i CI, resten av lærermaterialet lest, faktiske resultater og tidligere prosessavvik dokumentert ærlig, nødvendige tester og personvernkontroll, og lokale commits for rettingene og dokumentasjonen uten å endre tidligere commits. Ingen SSH-push, PR, fletting eller neste story.

### Plan
- Gjenta verdiaksen ved høyre kant (geometri, mal, tester), la bare berøring inne i diagramrammen stoppe den sene rullingen, rette kommentarer og docstringer, og gjøre `node`-testen til en feil når `CI` er satt.
- Kontrollere Node i CI mot workflowen og runner-imagets dokumentasjon, og lese resten av lærermaterialet.
- Oppdatere spesifikasjonen (frossen tekst, beslutning 7, triage med utfall), QA-loggen, KI-styringsloggen, arbeidsloggen og denne loggen; kjøre hele testpakken én gang på den endelige koden, Ruff, migreringssjekken, mutasjoner og personvernskanning; committe i tre nye commits.

### Resultat
- **Commits (lokale, ikke pushet, tidligere commits urørt):** `6562cd2` (kode, tester, DESIGN.md og `EXPERIENCE.md`) og `fa20511` (spesifikasjon og dokumenter). Denne loggen er den tredje. Fra før: `4be47a7`, `55e18de` og `0d9d57e`.
- **Rettet:** verdiaksen og «Enheter per uke» gjentas ved høyre kant (`right_tick_x`), `touchedFrames` i stedet for en berøringsvakt på hele siden, ordlyden om 12 px og om innstillinger, fem testdocstringer, og spesifikasjonen (frossen tekst rettet til to til fire rutelinjer og en prognoseflate på 169 px, Code Map, oppgaver, `review_loop_iteration` 2).
- **Tester:** hele pakken én gang på den endelige koden: 1278 bestod og 1 ble hoppet over (Docker); Ruff og `makemigrations --check` er rene; 4 nye mutasjoner, alle fanget (45 til sammen); siden ble tegnet og sett på; personvernskanning av stagede linjer ga null treff før begge commitene.
- **Node i CI:** jobben kjører på `ubuntu-24.04`, og runner-imagets dokumentasjon oppgir Node.js 22.23.5 (image 20261122.23.1). Det er dokumentasjon og ikke en CI-kjøring. Testen feiler nå i stedet for å hoppes over når `CI` er satt og `node` mangler (kontrollert lokalt). Ingen workflow er endret.
- **Lærermaterialet:** lærerens egne tekster er lest i sin helhet; gruppens analyser av dem er lest, men med avkortede linjer i to av dem. Ingen nye krav for story 2.10. Den originale sensorveiledningen ligger ikke i repoet og er ikke påstått kontrollert.
- **Status:** spesifikasjonen og sprintstatusen er satt til `done` etter regelen i trinn 6 av BMAD Code Review (alle valg og rettinger løst, ingen uløste høye eller middels funn). Det avviker fra story 2.8 og 2.9, der `done` kom etter flettingen, og ingen tredje review-runde er gjort av rettingene. Hvis CI feiler går statusen tilbake til `in-progress`.
- **Lukket i `issues.md`:** valget om verdiaksen, valget om den frosne teksten, de seks rettingene og punktet om at `node`-testen hoppes over.

### Åpne punkter
- Den første CI-kjøringen for story 2.10 gjenstår: bekrefte at `node`-testen kjører (ikke hoppes over) og at hele pakken er grønn; `actions/setup-node` bare hvis runner-imaget en gang mister node.
- iPhone 13 og VoiceOver for diagrammet er ikke testet (NFR-6, NFR-11); Safari-retesten gjaldt bare 10012.
- Sesjonseksporten av story 2.10 (`/export`, kjøres av brukeren; Claude maskerer og fører den inn i en siste dokumentasjons-PR).
- En tresifret verdimerking ved høyre kant kan berøre den siste prognoseprikken når prognosen ligger nøyaktig på den rutelinjen; ikke rettet.
- Utsatt fra andre review (uendret): tester for `asset`-taggens reserve, for `ABOVE_RIGHT` og `ABOVE`, og en test som knytter markørstiene i malen til konstantene; sammendraget og bildetekstene leser bare uke 1 (story 5.1).

## 2026-11-28 kl. 16:08 — Mounia-03

### Oppgave
Før SSH-push rette den mulige overlappingen mellom en tresifret akseverdi ved høyre kant og det siste prognosepunktet, uten å endre grafens øvrige utforming, med en målrettet regresjonstest. Sette story 2.10 tilbake til `review` til pull requesten er flettet, CI er grønn og avslutningsloggen er ferdig. Dokumentere, kjøre nødvendige kontroller og lage én lokal commit uten å endre tidligere commits. Ingen push eller PR.

### Plan
- Gjøre høyre marg avhengig av bredden til merkingene (bare tre sifre eller mer gir en bredere marg), og la prognoseflaten slutte ved bredden.
- Regresjonstester for prognose og siste salgspunkt på en rutelinje med tre sifre, og for at alt annet er uendret; mutasjoner; se på det tegnede resultatet.
- Sprintstatus og spesifikasjon tilbake til `review`; dokumentere i spesifikasjonen (beslutning 8), QA-loggen, KI-styringsloggen, arbeidsloggen, DESIGN.md og `EXPERIENCE.md`; hele testpakken, Ruff, migreringssjekken og personvernskanning før commit.

### Resultat
- **Rettet:** høyre marg er 24 som før og vokser bare når merkingene trenger det (31 for tre sifre, 38,5 for fire). Ukeposisjonene og alle diagrammer med ett eller to sifre er uendret. Klaringen til prikken er 1,5 px, den samme som tosifrede merkinger har.
- **Tester:** to nye regresjonstester, fire nye mutasjoner (alle fanget, 49 til sammen), siden tegnet og sett på. Hele pakken kjørt én gang etter rettingen: 1280 bestod og 1 ble hoppet over, Ruff og `makemigrations --check` er rene.
- **Status:** sprintstatus `review`, spesifikasjon `in-review`. Den tidligere `done`-statusen var satt etter regelen i trinn 6 av BMAD Code Review og er omgjort.
- **Commit:** én lokal commit etter `ad9c88b` med rettingen og dokumentasjonen, inkludert denne loggseksjonen og `issues.md` (brukeren ba om én commit); hashen står i git-loggen. Tidligere commits er urørt: `4be47a7`, `55e18de`, `0d9d57e`, `6562cd2`, `fa20511` og `ad9c88b`. Ikke pushet.
- **Lukket i `issues.md`:** punktet om tresifret verdimerking mot det siste prognosepunktet.

### Åpne punkter
- Sette story 2.10 til `done` når pull requesten er flettet, CI er grønn og avslutningsloggen er ferdig.
- Den første CI-kjøringen for story 2.10: bekrefte at `node`-testen kjører og at hele pakken er grønn.
- iPhone 13 og VoiceOver for diagrammet er ikke testet; sesjonseksporten av story 2.10 gjenstår.

## 2026-11-28 kl. 16:21 — Mounia-03

### Oppgave
Pushe story 2.10 og opprette PR med sporbarhet til rettelsene i `4be47a7`, `6562cd2` og `72d60cd`, kontrollere CI (også at Node-testen kjørte), gjennomgå PR-resultatet, og deretter oppdatere dokumentasjonen (`issues.md`, `deferred-work.md`, QA-loggen) og PR-beskrivelsen med resultatet i én lokal commit som pushes til samme PR. Ikke flette, ikke sette storyen til `done`, ikke starte story 2.11.

### Plan
- Kontrollere at grenen var ren, pushe de sju commitene over SSH og opprette PR #52 med PR-tekst og en kommentar med alle funn og fix-commit.
- Følge CI til den var ferdig og lese loggen for å bekrefte at Node-testen kjørte; gjennomgå filene i PR-en.
- Oppdatere dokumentasjonen og PR-beskrivelsen, committe én gang, pushe, og kontrollere at CI fortsatt er grønn.

### Resultat
- **Pushet og PR:** de sju commitene (`4be47a7`, `55e18de`, `0d9d57e`, `6562cd2`, `fa20511`, `ad9c88b`, `72d60cd`) er pushet over SSH; PR #52 er åpen mot `main` (`MERGEABLE`, `CLEAN`).
- **CI på `72d60cd`:** Tests and Ruff (kjøring 46158878170) er grønn med 1281 bestått og ingen hoppet over; Windows-jobben (46158878072) er grønn. `tests/test_app_shell.py` viste 25 bestått i loggen, og 25 tester samles lokalt, så Node-testen kjørte. Loggen viser prikker og ikke testnavn.
- **PR-gjennomgang:** 28 filer, ingen uvedkommende filer, ingen stier eller hemmeligheter i diffen; ingen feil eller vesentlige mangler funnet.
- **Dokumentasjon:** `issues.md` (punktet om første CI-kjøring er lukket), `deferred-work.md`, QA-loggen, spesifikasjonen, arbeidsloggen og denne loggen er oppdatert, og PR-beskrivelsen er oppdatert. Dokumentasjonen ligger i én lokal commit etter `72d60cd`, pushet til PR #52; hashen står i git-loggen og i PR-beskrivelsen.
- **Ikke gjort:** ikke flettet, storyen står på `review`, story 2.11 er ikke startet.

### Åpne punkter
- Fletting av PR #52 venter på brukerens godkjenning; deretter settes story 2.10 til `done` når avslutningsloggen er ferdig.
- iPhone 13 og VoiceOver for diagrammet er ikke testet; sesjonseksporten av story 2.10 gjenstår.
- Utsatt fra andre review (uendret): tester for `asset`-taggens reserve, for `ABOVE_RIGHT` og `ABOVE`, og en test som knytter markørstiene i malen til konstantene; sammendraget og bildetekstene leser bare uke 1 (story 5.1).

## 2026-11-28 kl. 16:27 — Mounia-03

### Oppgave
Flette PR #52 dersom alle påkrevde CI-kontroller var grønne på siste commit `0439928`, synkronisere lokal `main` med `origin/main` og bekrefte ren arbeidskopi, og deretter avslutte story 2.10 med korrekt BMAD-status, avslutningslogg og maskert sesjonseksport i en egen dokumentasjons-PR, med kjente begrensninger og prosessavvik bevart. Ikke starte story 2.11 eller kjøre `/clear` før story 2.10 er avsluttet.

### Plan
- Kontrollere CI og merge-tilstand, flette lokalt med `--no-ff` og noreply-adressen, pushe `main` over SSH, kontrollere CI på `main`.
- Lage en dokumentasjonsgren fra `main` med `done`-status og oppdaterte logger, be brukeren kjøre `/export`, maskere eksporten og pushe en dokumentasjons-PR.

### Resultat
- **Fletting:** begge påkrevde jobbene var grønne på `0439928`; PR #52 er flettet i `097a317` (foreldre `bd4de17` og `0439928`, treet identisk med PR-hodet) og `main` er pushet over SSH. Lokal `main` er lik `origin/main`, og arbeidskopien var ren.
- **CI på `main`:** kjøring 46159775051 på `097a317` er grønn med 1281 bestått og ingen hoppet over; `tests/test_app_shell.py` viste 25 bestått.
- **Status:** sprintstatus og spesifikasjon er `done`. Kjente begrensninger og prosessavvik er bevart i QA-loggen og spesifikasjonen.
- **Dokumentasjon:** `sprint-status.yaml`, spesifikasjonen, arbeidsloggen, KI-styringsloggen, QA-loggen, `issues.md` og denne loggen er oppdatert på grenen `docs/session-export-story-2-10`. Brukeren kjørte `/export`; eksporten ble flyttet til riktig sted, maskert og kontrollert mot dokumentasjonen, og ligger i dokumentasjons-PR-en sammen med oppdateringene.

### Åpne punkter
- Eksporten ble først lagret med et feil filnavn (skråstreker i navnet ga en dyp mappestruktur); det er rettet og beskrevet i QA-loggen.
- iPhone 13 og VoiceOver for diagrammet er ikke testet.
- Utsatt fra andre review (uendret): tester for `asset`-taggens reserve, for `ABOVE_RIGHT` og `ABOVE`, og en test som knytter markørstiene i malen til konstantene; sammendraget og bildetekstene leser bare uke 1 (story 5.1).

## 2026-12-04 — Tillegg fra story 4.3

- Sesjonseksporten av story 2.10 er [2-10-2026-11-28.txt](sessions/2-10-2026-11-28.txt). Loggen lenket ikke eksportfila før; lenken er lagt til 4. desember 2026 fordi sporbarhetskontrollen (`tests/test_traceability.py`, AG-6) krever at loggen til hver ferdige story lenker eksporten. Ingenting annet i loggen er endret.
