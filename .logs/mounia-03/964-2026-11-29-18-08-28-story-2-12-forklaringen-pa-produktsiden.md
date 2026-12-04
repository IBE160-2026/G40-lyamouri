# Story 2.12: forklaringen på produktsiden

## 2026-11-29 kl. 18:08 — Mounia-03

### Oppgave
Starte story 2.12 («Forklar hver prognose på enkelt norsk») fra oppdatert `main`, med hele BMAD-arbeidsflyten: kontrollere lærerens tilbakemeldinger, sensorveiledningen og de eksisterende kravene før implementeringen, markere manglende kilder som uverifisert, arbeide selvstendig uten unødvendige underagenter, dokumentere fortløpende, og stoppe bare for nødvendige beslutninger og før commit, push og PR. Neste story skulle ikke startes.

### Plan
- Lese story 2.12, FR-26, FR-27, AG-1, AG-2, SM-6, «Explanation» i EXPERIENCE.md, AD-4, AD-5 og lærerens PRD-tilbakemelding 4.2; skrive spesifikasjonen `_bmad-output/implementation-artifacts/spec-2-12-explain-each-forecast-in-plain-norwegian.md`.
- Bygge inline (underagenter bare til BMAD Code Review): `explanation/explanation.py` med maler og plassholdere, panelet «Forklaring» sist på produktsiden, tester, EXPERIENCE.md, README og loggene.
- Kjøre BMAD Code Review med tre skrivebeskyttede underagenter, sortere funnene og rette de reelle.

### Resultat
- Gren `story/2-12-explain-each-forecast-in-plain-norwegian` fra `45cdd21`; ingenting er committet, pushet eller åpnet som PR.
- Nytt: `src/explanation/explanation.py` (21 maler, `explanation_values`, `explain`, `explanation_text`), `_explanation.html`, `tests/test_explanation.py`. Endret: `explanation/trust.py` (`reason_phrases`), `forecasting/display.py` (`week_list_marking_year`), `web/views.py`, `product.html`, `app.css`, to testfiler, EXPERIENCE.md, README.md, statustabellen (FR-26 og FR-27 bygd), QA-loggen, KI-styringsloggen, arbeidsloggen og sprintstatus (`review`). Ingen endring i `forecasting/`-beregningene, modellene, migreringene eller seed.
- Teksten for Strøsand 25 kg er lik eksempelet i EXPERIENCE.md (lest fra fila i testen). Tallkontrollen (FR-27) bruker en mengde tillatte tall som testen lager fra resultatet, for 47 regnearkeksempler, regnearkets produkter og alle 62 seed-produkter.
- Lokalt: 1507 bestått og 1 hoppet over (Docker); Ruff og `makemigrations --check` rene. Layouten er målt i hodeløs Chrome ved 320, 390, 820 og 1366 px uten sidelengs rulling.
- BMAD Code Review (Blind Hunter, Edge Case Hunter, Verification Gap): 13 funn, fem rettet, åtte forkastet med begrunnelse, ingen utsatt (se «Review Triage Log» i spesifikasjonen).
- Uverifisert: sensorveiledningen ligger ikke i repoet; bare `review-sensorveiledning.md` er lest. Spesifikasjonens Checkpoint 1 ble ikke stoppet på, etter brukerens instruks om ingen småstopp.

### Åpne punkter
- Safari på Mac og iPhone 13 er ikke kontrollert for panelet «Forklaring» (brukerens kontroll; versjonene skal meldes).
- De seks valgene i spesifikasjonen (utsolgte uker forklares én gang, «ingenting holdt utenfor», bestillingsmengde 0, uten uker dekning, uten prognose, og testens tillatte tall) er ikke godkjent av brukeren, fordi Checkpoint 1 ble hoppet over; de står i spesifikasjonen og kan endres.
- Sensorveiledningen er uverifisert mot originalen (ikke i repoet).

## 2026-11-29 kl. 19:35 — Mounia-03

### Oppgave
Fortsette story 2.12 på eksisterende gren etter brukerens manuelle test i Safari på Mac og iPhone 13 (panelet vistes riktig; Strøsand 25 kg viste 11; Snøskuffe aluminium forklarte hvorfor prognose mangler). Forbedring: forklaringene var for lange og tekniske. Skrive dem om til fire deler (hva anbefaler Prognose, hvorfor, hvor sikkert er forslaget, hva bør brukeren gjøre), kort og naturlig norsk, tydelig hvorfor og hva brukeren må gjøre uten prognose, tallgrunnlag, varsler og tillitsregler beholdt, ingen gjentakelse av arbeidsarket, beregningene uendret. Oppdatere tester, gjennomføre BMAD-review, dokumentere, og stoppe før commit, push og PR. Ikke starte neste story.

### Plan
- Lese kravene på nytt (FR-26, FR-27, lærerens punkt 4.2, akseptkriteriene) og finne hva som kolliderer med ønsket; føre avviket i spesifikasjonen i stedet for å skjule det.
- Skrive om `explanation/explanation.py`, panelet og testene; oppdatere eksempelet i EXPERIENCE.md.
- Ny BMAD Code Review med to skrivebeskyttede underagenter; sortere og rette; kjøre alt og måle layouten på nytt.
- Oppdatere loggene, spesifikasjonen, README og statustabellen.

### Resultat
- Fortsatt gren `story/2-12-explain-each-forecast-in-plain-norwegian` fra `45cdd21`; ingenting er committet, pushet eller åpnet som PR.
- `explanation/explanation.py`: 25 maler i fire deler, `sections` for siden; `_explanation.html` har fire `h3` og avsnitt; kort CSS. Strøsand 25 kg: 95 ord mot 125. Uten prognose står det at ingen bestilling kan foreslås, hvorfor, tillitsmerket lavt og at brukeren bestemmer selv, med når en prognose kommer. Beregningene i `forecasting/` er uendret.
- Avvik fra kravteksten, ført i spesifikasjonen (Spec Change Log), EXPERIENCE.md og en merknad i `epics.md` (PRD-en uendret): rekkefølgen i FR-26 og akseptkriteriet er erstattet av de fire delene, og bestillingsregnestykket, uker dekning, scenarioene og ukeprognosene står bare i arbeidsarket.
- Tester omskrevet; tallkontrollen er snevrere enn FR-27 og fanger også tall som bare arbeidsarket viser. Lokalt: 1604 bestått og 1 hoppet over; Ruff og `makemigrations --check` rene. Layout målt på nytt i Chrome ved 320, 390, 820 og 1366 px, ingen sidelengs rulling.
- BMAD Code Review (to skrivebeskyttede underagenter): 14 funn, sju rettet (blant annet en usann setning om uvanlige uker utenfor vinduet, også i eksempelet, og lister uten grense), to dokumentert, fem forkastet med begrunnelse.
- Oppdatert: spesifikasjonen, sprintstatus (`review`), EXPERIENCE.md, `epics.md`, README, statustabellen, arbeidslogg, KI-styringslogg (#52) og QA-logg. Mockupen `konsept-d-kombinert.html` har fortsatt den gamle teksten og er ikke endret.
- Uverifisert: sensorveiledningen ligger ikke i repoet; bare `review-sensorveiledning.md` er brukt.

### Åpne punkter
- Den omskrevne teksten er ikke sett i Safari på Mac og iPhone 13 (brukerens kontroll; versjonene skal meldes i chatten).
- Brukeren må godkjenne avviket fra FR-26 og akseptkriteriet (fire deler i stedet for den faste rekkefølgen, uten bestillingsregnestykket, uker dekning og scenarioene i teksten), og velge om PRD-en og mockupen `konsept-d-kombinert.html` skal oppdateres eller ikke.
- Sensorveiledningen er uverifisert mot originalen (ikke i repoet).

## 2026-11-29 kl. 20:30 — Mounia-03

### Oppgave
Fullføre story 2.12 i samsvar med de opprinnelige kravene: FR-26, FR-27, `epics.md`, PRD-en og lærerens tilbakemelding går foran ønsket om enklere tekst. Lese hele lærertilbakemeldingen, kontrollere alle relevante akseptkriterier, gjenopprette påkrevd rekkefølge, regnestykker, uker dekning, scenarioer og Strøsand-eksempelet, beholde enklere norsk der kravene er oppfylt, ikke endre PRD-en eller `epics.md`, markere sensorveiledningen uverifisert, dokumentere kravkontrollen, og stoppe før commit, push og PR. Ikke starte neste story.

### Plan
- Lese `tilbakemelding-prd.md` og `reconcile-tilbakemelding-prd.md` i sin helhet, FR-26, FR-27, AG-1, AG-2, SM-6 og storyens akseptkriterier; finne ut hva som gjelder forklaringen.
- Sette `epics.md` tilbake til `main` og gjenopprette den kravtro utgaven (kode, panel, CSS, tester, EXPERIENCE.md); bevare fire-delersforsøket som historikk i loggene.
- Kjøre alle kontroller, måle layouten, sjekke mutasjon; sortere funnene fra runde to på nytt mot den gjenopprettede teksten; ingen ny underagent-review, fordi koden er den som tre granskere gjennomgikk.
- Oppdatere spesifikasjonen (frossen blokk, Spec Change Log, kravkontrolltabell), README, statustabellen og loggene.

### Resultat
- Gren `story/2-12-explain-each-forecast-in-plain-norwegian` fra `45cdd21`; ingenting er committet, pushet eller åpnet som PR. `epics.md` og PRD-en er uendret (som på `main`).
- Gjenopprettet: `explanation/explanation.py` (21 maler, FR-26-rekkefølgen, eksempelet for Strøsand 25 kg), ett avsnitt i panelet, CSS, tester (35 snapshots, to nye tester), EXPERIENCE.md (originalt eksempel; bare malavsnittet og endringsloggraden er lagt til). Lærertilbakemeldingen er lest i sin helhet; I-3 og G2 støtter at regnestykket, uker dekning og scenarioene står i teksten.
- Lokalt: 1513 bestått og 1 hoppet over; Ruff og `makemigrations --check` rene; layout målt ved 320, 390, 820 og 1366 px uten sidelengs rulling; mutasjonssjekk fanget to ulovlige tall.
- Kravkontrolltabellen står i spesifikasjonen. Fire-delersversjonen, den andre reviewen og loggene fra den er bevart som historikk.
- Uverifisert: sensorveiledningen ligger ikke i repoet; bare `review-sensorveiledning.md` er lest.

### Åpne punkter
- Den gjenopprettede teksten er ikke sett i Safari på Mac og iPhone 13 (brukerens kontroll; versjonene skal meldes i chatten).
- En enklere tekst for Strøsand 25 kg krever at brukeren endrer eksempelet i EXPERIENCE.md og storyens akseptkriterium; ikke gjort, brukerens beslutning.
- Sensorveiledningen er uverifisert mot originalen (ikke i repoet).

## 2026-11-29 kl. 20:00 — Mounia-03

### Oppgave
Etter brukerens godkjenning: committe story 2.12 (kode, tester og dokumentasjon, og sesjonsloggen med `issues.md` separat), pushe, åpne PR, kontrollere CI, flette PR #58 etter ny godkjenning, kontrollere CI på `main`, sette sprintstatus til `done`, fullføre loggene, synkronisere lokal `main` og bekrefte ren arbeidskopi. Ikke starte neste story, og ikke avslutte økten før sesjonseksporten er sikret.

### Plan
- Kontrollere (Ruff, format, `makemigrations --check`, `pytest`, personvern), committe i to omganger, pushe over HTTPS, åpne PR #58 med kravkontroll og forbehold.
- Etter godkjenning: kontrollere `MERGEABLE`/`CLEAN` og grønn CI, flette, vente på CI på `main`, `git pull --ff-only`.
- Dokumentasjonsgren `docs/story-2-12-avslutning` med sprintstatus `done`, arbeidslogg, QA-logg, KI-styringslogg, sesjonslogg; egen PR.

### Resultat
- Commits `1886120` (kode, tester, dokumentasjon) og `a527769` (sesjonslogg og `issues.md`). PR #58: «Tests and Ruff» bestått (1514 bestått) og «Setup on Windows without Docker» bestått; `MERGEABLE`, `CLEAN`.
- PR #58 flettet (flettecommit `279a93e`). CI på `main` (kjøring 46297969163) grønn: 1514 bestått, Ruff ren. Lokal `main` er lik `origin/main`; arbeidskopien var ren.
- Sprintstatus 2-12 er `done`; arbeidsloggen, QA-loggen og KI-styringslogg (commit-linjene i #51 til #53) er oppdatert. Klokkeslettene i sesjonsloggens tidligere overskrifter var anslag; rettet i QA-loggen.
- Forbehold er bevart: sensorveiledningen er uverifisert; Safari og iPhone 13 er ikke kontrollert for den gjenopprettede teksten; en enklere tekst for Strøsand krever en endring av eksempelet og storyen.

### Sesjonseksport
- Maskert sesjonseksport (kjørt av brukeren): `.logs/mounia-03/sessions/2-12-2026-11-29.txt`, kontrollert uten hjemmemappe, e-post, nøkler eller tokens; den starter ved `/clear` og viser kontekstkomprimeringen (linje 670); originalen ligger utenfor repoet. Flettingen av PR #59 og sluttkontrollen kan ikke stå i denne filen (en commit kan ikke inneholde sin egen hash) og er rapportert i chatten.

### Åpne punkter
- De to åpne punktene fra tidligere i denne loggen står fortsatt i `issues.md` (Safari/iPhone 13 og beslutningen om en enklere tekst for Strøsand).

## Tillegg fra story 4.4 (4. desember 2026)

- Sesjonseksporten av story 2.12 er [2-12-2026-11-29.txt](https://github.com/IBE160-2026/G40-lyamouri/blob/4cbc618ca94057c00a2164e91b8766b6da25f1ad/.logs/mounia-03/sessions/2-12-2026-11-29.txt). Loggen nevnte eksportfila som kode og ikke som lenke; lenken er lagt til 4. desember 2026 (story 4.4, AG-6) som permalenke til commit `4cbc618ca94057c00a2164e91b8766b6da25f1ad`, så den virker også etter at en gren er slettet. Ingenting annet i loggen er endret.
