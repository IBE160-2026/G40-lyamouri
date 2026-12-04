# Story 2.3: avrunding og felles tallformat

## 2026-11-24 kl. 14:18 — Mounia-03

### Oppgave
Starte BMAD-arbeidet med story 2.3 («Round and format every number the same way») etter sprintplanen, sensorveiledningen og prosjektets rutiner: bygge avrundingen og det norske tallformatet slik AD-3 og referanseregnearket krever, teste det med mutasjoner, kjøre BMAD Code Review med alle fire uavhengige, skrivebeskyttede granskere og legge fram samlet resultat før noe committes eller pushes.

### Plan
- `bmad-build` med epic 2-konteksten (gyldig) og story 2.2 som kontinuitet. Spesifikasjonen ble lagt fram med beslutningene, og brukeren godkjente den.
- Bygge `src/forecasting/rounding.py`, utvide `src/forecasting/display.py`, lage tallfiltrene og la `products.html` bruke dem. Tester som leser de oppgitte verdiene fra regnearket.
- Mutasjonstester, BMAD Code Review (fire lag), triage, rettinger og dokumentene.
- Spesifikasjon: [spec-2-3-round-and-format-every-number-the-same-way.md](../../_bmad-output/implementation-artifacts/spec-2-3-round-and-format-every-number-the-same-way.md).

### Resultat
- Grenen `story/2-3-round-and-format-every-number-the-same-way` fra `1e213d4`. Brukeren ba om å få godkjenne før noe ble committet. Etter godkjenningen: koden og testene i `92da6bf`, spesifikasjonen og dokumentene i neste commit, denne loggen i den siste, alle i PR #31.
- Nye filer: `src/forecasting/rounding.py`, `src/web/templatetags/prognose.py`, `tests/test_rounding.py`, `tests/test_number_filters.py`, `tests/test_no_formatting_outside_the_core.py`. Endret: `src/forecasting/display.py`, `src/web/templates/web/products.html`, `tests/test_forecasting_display.py`, `sprint-status.yaml` (story 2.3 `review`) og dokumentene (statustabell, QA-logg, KI-styringslogg tilfelle 40, arbeidslogg).
- Avrundingen følger AD-3: først 6 desimaler, så opp til hele enheter eller halvt bort fra null, med `decimal`. E5 gir 70, E20 «10,3», E21 «0,07» og 1, og alle viste verdier i regnearket stemmer.
- 641 tester består, 1 hoppes over (Docker), `ruff check`, `ruff format --check` og `makemigrations --check` er rene.
- 54 mutasjoner før reviewen og 11 etter: alle fanget.
- BMAD Code Review: 34 funn fra Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. 7 grupper rettet (inndatakontroll i avrundingen, bredere vakttest, sterkere filtertester og dokumentene), 7 avvist, ingen utsatt. Hashene av prosjektfilene var identiske før og etter, så granskerne endret ingenting.
- Lukket punkt: lageret i `products.html` via filteret (fra story 1.8).
- Pushet over SSH og opprettet PR #31 med en kommentar med alle funnene. CI-kjøring nr. 56 og Windows-kjøring nr. 18 passerte på `df49c5e`, og PR #31 ble flettet lokalt med `--no-ff` kl. 14.30 (`df04f10`, foreldre `1e213d4` og `df49c5e`). CI-kjøring nr. 57 på `main` passerte. Fletteloggen og `sprint-status.yaml` (story 2.3 `done`) kom i PR #32 (CI-kjøring nr. 58 grønn, flettet kl. 14.36 som `3df7682`, og CI-kjøring nr. 59 på `main` grønn).
- Brukeren kjørte `/export`. Eksporten ble maskert (fem hjemmestier ble `<home>`, to av dem brutt over linjeskift), kontrollert før og etter med skanning etter stier, brukernavn, e-poster, nøkler, passord, telefonnumre, maskinnavn og midlertidige mapper, og lagt i `.logs/mounia-03/sessions/2-3-2026-11-24.txt`. Den kommer sammen med de siste loggoppdateringene i PR #33.

### Åpne punkter
- Story 2.4: gulvet på 0 i koden, erstatte den lånte formelen i testen, og «–» og kolonneetiketten «Uke 1 · uke 46» i `display.py`.
- Story 2.7 til 2.9: avgjøre om malene trenger filtre for ukeetiketter, og hvem som setter `with_year`.

## Tillegg fra story 4.4 (4. desember 2026)

- Sesjonseksporten av story 2.3 er [2-3-2026-11-24.txt](https://github.com/IBE160-2026/G40-lyamouri/blob/4cbc618ca94057c00a2164e91b8766b6da25f1ad/.logs/mounia-03/sessions/2-3-2026-11-24.txt). Loggen nevnte eksportfila som kode og ikke som lenke; lenken er lagt til 4. desember 2026 (story 4.4, AG-6) som permalenke til commit `4cbc618ca94057c00a2164e91b8766b6da25f1ad`, så den virker også etter at en gren er slettet. Ingenting annet i loggen er endret.
