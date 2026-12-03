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
- BMAD Code Review: 24 rader i Review Triage Log (6 rettet, 3 utsatt, 14 avvist); sjekksum før og etter lik. `workflow.md`-avviket er avklart: ingen feil i skillen, renderen gjelder bare `bmad-build` og `bmad-build-auto`.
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
