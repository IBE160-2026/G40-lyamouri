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
