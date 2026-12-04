# Story 4.2: tillitsmerket og designgjennomgang

## 2026-12-02 kl. 13:40 — Mounia-03

### Oppgave
Brukeren ba om Story 4.2 fra oppdatert `main` med full BMAD-prosess: lese styringsdokumentene, lærerfeedbacken og sensorveiledningen, undersøke `workflow.md`-avviket fra story 4.1, lage spesifikasjonen, bygge med underagent, automatisere tester og samle de manuelle i én runde, følge opp VoiceOver, fokus og opplesing, ha byggecommit først og én commit per retting, kjøre en faktisk BMAD Code Review og føre alle logger med faktiske resultater. Ikke åpne PR eller erklære storyen ferdig før SM-10 er kjørt, og ikke bruke `/clear` eller starte neste story.

### Plan
- Verifisere ren `main`, lage grenen `story/4-2-check-the-confidence-label-and-review-the-design`, undersøke `workflow.md` og lese del 1-sensorveiledningen (30 %-delen er refleksjonsrapporten, del 2).
- Spesifikasjonen [spec-4-2](../../_bmad-output/implementation-artifacts/spec-4-2-check-the-confidence-label-and-review-the-finished-design.md) (ca. 4 000 tokens, godkjent hel), med brukerens valg om rettinger, SM-10-tidspunkt og de to ordlydene.
- Bygging av en underagent; målinger i hodeløs Chrome; designgjennomgang; BMAD Code Review med fire skrivebeskyttede lag; én commit per rotårsak; én manuell runde; SM-10 3.–4. desember; så PR, CI, fletting og avslutning.

### Resultat
- Bygget og rettet på grenen: spesifikasjon `f7530e8`; byggecommit `daf654a`; designgjennomgangen `7184b53`, `d3a3443`, `e6f5177`, `af6f866`; reviewen `a01aaec`, `7957afc`, `70c0a62`, `c7af1e2`; den manuelle runden `87905e2`; dokumentasjon og hash-commits `6b584f8`, `343ea59`, `36d27f2`, `316d561`, `3f8692f` og `0fe366a`, pluss en commit med QA-logg, arbeidslogg, KI-styringslogg, statustabell, README og spesifikasjon. Hele suiten: 1913 bestått og 1 hoppet over (testen av `compose.yaml`, `docker` ikke i PATH i skallet); 1914 tester samles inn, og med `docker` i PATH består alle 1914 (forskjellen på 1913 og byggeagentens 1914 er forklart). Ruff og `makemigrations --check` er rene.
- BMAD Code Review: 24 rader i Review Triage Log (7 rettet, 1 verifisert uten funn, 2 utsatt, 14 avvist); sjekksum før og etter lik. `workflow.md`-avviket er avklart: ingen feil i skillen, renderen gjelder bare `bmad-build` og `bmad-build-auto`.
- Manuell runde (brukeren, 2. desember): Safari 18.6, VoiceOver, responsiv visning og iPhone 13 bestått på det meste; feil funnet og rettet: bryterens beskrivelse gjentok navnet (B7). Shift+Tab etter en lagring går bakover gjennom listen (kjent avveining, ikke rettet).
- Protokollen for SM-10 står i QA-loggen. Privatlivsskanning av diffen: ingen treff. Ingen push og ingen PR. `DESIGN.md` er endret på den virkelige stien med brukerens godkjenning.
- Ved en feil kjørte jeg `git stash` i en kontrollkommando; QA-loggen ble gjenopprettet med `git stash pop`, og ingenting gikk tapt.

### Åpne punkter
- SM-10 med to personer utenfor gruppen 3.–4. desember 2026 er ikke kjørt. Ingen PR og ingen `done` før den er bestått.
- Uverifisert fra den manuelle runden: første Tab til skip-lenken i Safari, VoiceOver på metodestatusen og hele feilmeldingen, varsellisten og leserekkefølgen, at `87905e2` leses riktig i av-tilstand (på-tilstand bekreftet), VoiceOver på iPhone, forskyvningen ved 320 px.
- Shift+Tab-avviket beholdes etter brukerens beslutning (ikke et kravbrudd; begrensning for story 4.4). Det manglende rullehintet i diagrammet er en kjent avveining (story 4.4).
- Refleksjonsrapporten (del 2, 30 %) mangler veiledning i repoet.
- VoiceOver-retesten av bryteren (`87905e2`) er gjort på 10038 (ikke 10025 som planlagt): navnet leses én gang i på-tilstand, bekreftelsen leses automatisk og fokusrammen er synlig; **av-tilstand er ikke entydig dokumentert** og står åpent. Testserveren er stoppet og `prognose_s42` slettet; arbeidsdatabasen er urørt. Telefonserveren er stoppet av brukeren.
- Etter SM-10: PR med BMAD Review-kommentar, grønn CI, separat fletteapprobasjon, sesjonseksport og avslutning.

## 2026-12-03 kl. 09:38 — Mounia-03

### Oppgave
Klargjøre testmiljøet for SM-10 etter protokollen i QA-loggen (frisk testdatabase, standardinnstillinger, testserver, 10040 i Safari, arbeidsdatabasen urørt), og deretter vurdere de to svarene brukeren meldte strengt mot kriteriene, føre dem anonymt og følge protokollen. Ikke endre suksesskriteriene og ikke åpne PR.

### Plan
- Opprette `prognose_s42` på nytt med seed-data, kontrollere standardinnstillingene og at 10040 viser årsaken, starte serveren på `127.0.0.1:8042` og åpne siden med `open -a Safari`.
- Vurdere svarene mot protokollens kriterium, føre resultatet i QA-loggen og de andre dokumentene, og la story 4.2 stå på `in-review`.

### Resultat
- Testmiljøet ble klargjort 3. desember 2026 (arbeidsdatabasen urørt, 62 produkter). SM-10 ble gjennomført av brukeren med to personer utenfor gruppen; etter brukerens korreksjon mot det opprinnelige kriteriet: **person 1 består, person 2 består ikke (nevner ikke for få gyldige salgsuker), SM-10 runde 1 er 1 av 2 og ikke bestått**. Min første vurdering («bestått med forbehold») er trukket tilbake. Svarene står ordrett og anonymt i QA-loggen sammen med begrensningene ved sjekken. Begrunnelsestekstene skal skrives om og sjekken gjentas 4. desember.
- Oppdatert: QA-loggen, README, statustabellen, arbeidslogg, KI-styringslogg, spesifikasjonen og `issues.md` (SM-10-punktet står åpent). Ingen kode, ingen test og ingen commit utenom dokumentasjon. Ingen push og ingen PR.

### Åpne punkter
- Testserveren på 127.0.0.1:8042 og `prognose_s42` står ennå; de stoppes og slettes når brukeren sier fra.
- Story 4.2 står på `in-review`: de øvrige uverifiserte punktene (første Tab til skip-lenken, VoiceOver på metodestatusen, hele feilmeldingen, varsellisten og leserekkefølgen, navnet i av-tilstand, VoiceOver på iPhone, forskyvningen ved 320 px) må avgjøres som akseptert og flyttet til story 4.4, eller verifiseres, før `done` og PR.
- Etter det: PR med BMAD Review-kommentar, grønn CI, separat flettegodkjenning, sesjonseksport og avslutning. Refleksjonsrapporten (del 2) mangler veiledning.

## 2026-12-03 kl. 14:30 — Mounia-03 (fortsettelse)

### Oppgave
Korrigere SM-10-vurderingen (runde 1 er 1 av 2 og SM-10 er ikke bestått), følge protokollen (ny begrunnelsestekst, tester, dokumentasjon, ny test 4. desember), klassifisere alle gjenstående uverifiserte punkter, automatisere det som kan automatiseres og samle de manuelle kontrollene i én kort runde, uten å endre kriteriene. Ingen push, PR, `/clear` eller story 4.3.

### Plan
- Rette dokumentene, skrive om begrunnelsen etter brukerens valg av ordlyd, måle i Chrome, klassifisere punktene (obligatorisk, valgfritt, dokumentert begrensning) og forberede runden 4. desember.

### Resultat
- Vurderingen er rettet i QA-loggen og seks andre dokumenter (`d0da618`); KI-styringstilfelle 62. Ordlyd A bygget og testet (`22328f0`, hash i endringsloggen `b7182e5`; 1915 tester bestått). Chrome-målinger etter endringen: FR-25 holder, 0 overløp ved 320 px, tilgjengelighetstreet for bryter, lister, rekkefølge, metodestatus og feilmelding. Klassifiseringen og planen for den korte runden står i QA-loggen. Testserveren på 8042 kjører den nye koden mot en testdatabase med standardinnstillinger; arbeidsdatabasen er urørt. Ingen push og ingen PR.

### Åpne punkter
- SM-10 runde 2 med to personer 4. desember 2026; ingen `done` og ingen PR før den er bestått.
- Den korte runden: kontrollen av forskyvningen ved 320 px i Safari (obligatorisk), skip-lenken med Option+Tab og VoiceOver (valgfritt).
- Testserveren og testdatabasen `prognose_s42` stoppes og slettes når runden er ferdig.
- «Gyldige uker» og «gyldige salgsuker» på samme side: samkjøring etter SM-10 krever godkjenning.
- Dokumenterte begrensninger for story 4.4: Shift+Tab, rullehint, rutenettets kontrast, nabotrekantene, ordlyden.
- Refleksjonsrapportens veiledning (del 2) mangler.
- Undersøkelse 3. desember (etter brukerens innvending): protokollens krav om «for få gyldige salgsuker» er strengere enn lærerens forslag og enn PRD-ens bokstavelige SM-10; sensorveiledningen del 1 nevner ikke SM-10. Ført som tillegg i QA-loggen uten å endre svar, vurderinger, kode eller kriterier; beslutning om hvilken lesning som gjelder trengs fra brukeren (`issues.md`).

## 2026-12-03 kl. 18:00 — Mounia-03 (fortsettelse 2)

### Oppgave
Følge lærerens opprinnelige krav om å forklare hvorfor produktet har merket «lav», presisere PRD, epic-akseptkriteriet og protokollen (godkjent av brukeren på vilkår av samsvar), dokumentere runde 1 og 2 med alle fire svar og begge vurderingene side om side, beholde den forbedrede teksten og gjennomføre samlet krav- og avvikskontroll. Ikke åpne PR, `/clear` eller story 4.3.

### Plan
- Sammenligne kildene (sensorveiledningen del 1, lærerens punkt 4.5, PRD SM-10, R-16, Flow 3, protokollen), presisere kriteriet åpent etter at resultatene var kjent, føre runde 2, vurdere mot begge lesninger og kontrollere kravene.

### Resultat
- Undersøkelsen: protokollen var strengere enn lærerens krav; sensorveiledningen del 1 nevner ikke SM-10. Presiseringen (`3589d73`, hash i endringsloggene `c80ec7c`) er gjort i PRD (SM-10 og §12), `epics.md` (inventar, story 4.2, endringslogg) og Flow 3 (med rad i UX-endringsloggen), med dato, begrunnelse, kravreferanser og at den er gjort etter at resultatene var kjent.
- QA-loggen har alle fire svar ordrett og anonymt, begge vurderingene side om side (opprinnelig lesning: ikke bestått, 2 av 4; presisert: bestått, 4 av 4, med forbehold om at ett svar i runde 2 ligner sidens tekst nesten ordrett), den presiserte protokollen og den samlede krav- og avvikskontrollen mot BMAD, lærerfeedback og sensorveiledningen. KI-styringstilfelle 63. Kode og den forbedrede begrunnelsesteksten er uendret. Ingen push og ingen PR.

### Åpne punkter
- Én kort manuell kontroll gjenstår før `done`: 320 px i Safari (obligatorisk NFR-6-kontroll); valgfritt skip-lenken og VoiceOver; og brukeren melder om personene i runde 2 var de samme som i runde 1 og om noen leste siden høyt.
- Etter runden: `done`, PR med BMAD Review-kommentar, grønn CI, separat flettegodkjenning, sesjonseksport og avslutning. Testserveren og `prognose_s42` står til kontrollene er ferdige.
- Dokumenterte begrensninger for story 4.4 og refleksjonsrapportens veiledning (del 2) er uendret åpne.

## 2026-12-03 kl. 19:30 — Mounia-03 (fortsettelse 3)

### Oppgave
Føre den siste manuelle kontrollen, godkjenningen av SM-10 og at de valgfrie retestene ikke gjøres, gjøre endelig krav- og avvikskontroll, rydde testmiljøet og fortsette avslutningen av story 4.2 etter BMAD. Be om godkjenning før push, PR og fletting.

### Plan
- Føre resultatene, kontrollere kravene en siste gang, stoppe serveren og slette testdatabasen, sette spesifikasjonen til `done` før flettingen og be om godkjenning av push og PR.

### Resultat
- 320 px i Safari: midlertidig bevegelse mot høyre som går tilbake av seg selv, også uten historikk; ingen vedvarende forskyvning; årsaken er ikke bekreftet (dokumentert begrensning). SM-10 er godkjent av brukeren som bestått etter den presiserte vurderingen; runde 2 hadde nye personer med egne ord uten å lese høyt; den opprinnelige, strengere vurderingen er beholdt (2 av 4). Valgfrie retester er ikke gjort og står som uverifisert.
- Endelig krav- og avvikskontroll står i QA-loggen. Testserveren er stoppet og `prognose_s42` slettet; arbeidsdatabasen er urørt (62 produkter). Spesifikasjonen er `done`; sprintstatusen står på `review` til etter flettingen. Ingen kode er endret etter `22328f0`. Ingen push og ingen PR ennå.

### Åpne punkter
- Brukerens godkjenning av push og PR (og senere fletting etter grønn CI).
- Valgfrie uverifiserte punkter og dokumentert begrensning for story 4.4 (blant annet den elastiske bevegelsen ved 320 px, Shift+Tab, rullehint, rutenettets kontrast, nabotrekantene, ordlyden «gyldige uker»); refleksjonsrapportens veiledning (del 2).
- Etter flettingen: CI på `main`, status og logger, maskert sesjonseksport og avslutningsdokumentasjon samlet, sprintstatus `done`, opprydding av grener, og avslutnings-PR med godkjenning.

## 2026-12-03 kl. 11:30 — Mounia-03 (avslutning)

### Oppgave
Fullføre avslutningen av story 4.2 etter BMAD: flettingen etter godkjenning, grønn CI på `main`, status og logger, maskert sesjonseksport og avslutningsdokumentasjon samlet, trygg opprydding og godkjenning før push og PR for avslutningen.

### Plan
- Pushe story-grenen og åpne PR #72 med BMAD Review-kommentar etter brukerens godkjenning, fletting etter grønn CI og separat godkjenning, deretter en dokumentasjons-PR for avslutningen.

### Resultat
- PR #72 er flettet som `7862b5f` etter brukerens godkjenning; CI på PR-en (kjøring 47078787862 på `0516e0f`) og på `main` (kjøring 47079393804 på `7862b5f`) er grønn med 1915 bestått; 18 permalenker kontrollert. Lokal `main` er synkronisert, den lokale story-grenen er slettet, den eksterne er beholdt.
- Sprintstatusen er `done` (`adc3159`). Sesjonseksporten er maskert og skannet uten treff og ligger i `.logs/mounia-03/sessions/4-2-2026-12-03.txt`. QA-logg, arbeidslogg, KI-styringslogg (#61 til #63), statustabell, `issues.md` og denne loggen er oppdatert på grenen `docs/avslutning-story-4-2`. Ingen kode er endret etter `22328f0`.

### Åpne punkter
- Brukerens godkjenning av push og PR for `docs/avslutning-story-4-2` og senere flettingen; deretter CI på `main`.
- Den eksterne story-grenen er slettet etter brukerens godkjenning (PR #72 var flettet).
- Valgfrie retester er uverifisert (skip-lenken i Safari, VoiceOver på bryterens av-tilstand, metodestatus, feilmelding, varselliste, leserekkefølge og iPhone). Dokumenterte begrensninger for story 4.4 (Shift+Tab, rullehint, rutenettets kontrast, nabotrekantene, ordlyden «gyldige uker», elastisk bevegelse ved 320 px i Safari). Refleksjonsrapportens veiledning (del 2) mangler.
- Story 4.3 er ikke startet, og `/clear` er ikke brukt.


## Tillegg fra story 4.4 (4. desember 2026)

- Sesjonseksporten av story 4.2 er [4-2-2026-12-03.txt](https://github.com/IBE160-2026/G40-lyamouri/blob/4cbc618ca94057c00a2164e91b8766b6da25f1ad/.logs/mounia-03/sessions/4-2-2026-12-03.txt). Loggen nevnte eksportfila som kode og ikke som lenke; lenken er lagt til 4. desember 2026 (story 4.4, AG-6) som permalenke til commit `4cbc618ca94057c00a2164e91b8766b6da25f1ad`, så den virker også etter at en gren er slettet. Ingenting annet i loggen er endret.
