# KI-styringslogg

KI-styringsloggen oppfyller DR-5 i PRD-en. Den fører tilfeller der gruppen avklarte, avviste eller rettet det KI foreslo. Hvert tilfelle har fem felt: hva KI foreslo, hva som var feil, hva gruppen bestemte, commiten eller pull requesten, og kilden. Et tilfelle der KI la fram et valg og ingen feil ble funnet, har «Hvorfor det hører hjemme her» i stedet for «Hva som var feil». PRD-en krever minst fem tilfeller, og minst ett for hver epic som blir bygd (D-2 i `epics.md`).

**Rutinen for KI-økter.** Brukeren godkjente rutinen 18. november 2026. Den står i `epics.md` (linje 598–604 i `d8674ad`) og gjelder for hver story:
- En Claude Code-økt for en story begynner med å nevne storyen.
- Når økten er ferdig, eksporteres samtalen med `/export` til `.logs/<bruker>/sessions/`, med storyen og datoen i filnavnet. En økt som ikke formet storyens kode, tester eller dokumenter, trenger ikke lagres.
- Før commit får eksporten den samme personvernkontrollen som alle commits. Bare treffene fjernes eller maskeres, så promptene forblir originale.
- Eksporten committes i storyens pull request, og sesjonsloggen og pull requesten lenker til den.
- Når KI-output blir avvist, rettet eller presisert, føres et tilfelle her med en gang. En feil i KI-generert kode eller tekst føres også i [QA-loggen](qa-logg.md).

**Planleggingsfasen.** Da rutinen ble innført, var ingen prompts eller KI-økter fra planleggingsfasen lagret (sesjonslogg 985, linje 102). Planleggingsfasen er derfor dokumentert av arbeidsloggen, memloggene og sesjonsloggene, slik rutinen sier (`epics.md`, linje 604 i `d8674ad`). Tilfellene fra planleggingsfasen er sammendrag med egne ord av det disse kildene beskriver, og hvert tilfelle viser til kildene med fil og linje. Ingen prompt er rekonstruert eller gjengitt som original.

**Kildene.** Linjenumrene gjelder filene i commit `d8674ad`, og de siterte linjene leses i [repoet ved `d8674ad` på GitHub](https://github.com/IBE160-2026/G40-lyamouri/tree/d8674ad). Lenkene i tabellen under går til filene slik de er nå, og de kan ha endret seg. En commit eller pull request står bare der en kilde nevner den; ellers står det «ikke oppgitt i kilden». Kortnavnene viser til disse filene:

| Kortnavn | Fil |
|---|---|
| arbeidsloggen | [`docs/arbeidslogg.md`](arbeidslogg.md) |
| sesjonslogg 985–997 | Fila i [`.logs/mounia-03/`](../.logs/mounia-03/) som begynner med nummeret, for eksempel `997-2026-11-03-18-34-13-prd-prognose.md` |
| brief-memloggen | [`_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/.memlog.md`](../_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/.memlog.md) |
| brainstorm-memloggen | [`_bmad-output/brainstorming/brainstorm-prognose-pre-prd-2026-10-31/.memlog.md`](../_bmad-output/brainstorming/brainstorm-prognose-pre-prd-2026-10-31/.memlog.md) |
| PRD-memloggen | [`_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/.memlog.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/.memlog.md) |
| den arkiverte UX-memloggen og de arkiverte UX-filene | `.memlog.md`, `mockups/key-produktoversikt.html` og `review-structure-prose.md` i [`_bmad-output/planning-artifacts/archive/ux-G40-lyamouri-2026-11-06/`](../_bmad-output/planning-artifacts/archive/ux-G40-lyamouri-2026-11-06/), UX-en fra 6.–7. november |
| UX-memloggen | [`_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/.memlog.md`](../_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/.memlog.md) |
| arkitektur-memloggen | [`_bmad-output/planning-artifacts/architecture/architecture-G40-lyamouri-2026-11-17/.memlog.md`](../_bmad-output/planning-artifacts/architecture/architecture-G40-lyamouri-2026-11-17/.memlog.md) |
| PRD-en | [`_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/prd.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/prd.md) |
| `extract-brainstorm.md`, `reconcile-brainstorm.md`, `review-calculations.md` og `review-sensorveiledning.md` | Sammendraget av brainstormingen og gjennomgangene av PRD-en i [`_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/) |
| `epics.md` | [`_bmad-output/planning-artifacts/epics.md`](../_bmad-output/planning-artifacts/epics.md) |
| mockupen | [`_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/mockups/konsept-d-kombinert.html`](../_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/mockups/konsept-d-kombinert.html) |

## Planleggingsfasen

Planleggingsfasen ga 26 tilfeller fra 14. oktober til 18. november 2026, og de står i datorekkefølge. Når et tilfelle også er en feil i KI-generert tekst eller kode, lenker det til feilen i QA-loggen.

### 1. Hoppede steg i BMAD for Product Brief (14. oktober 2026)

- **Hva KI foreslo:** Claude oppdaterte Product Brief med `bmad-product-brief` på rask vei, uten å tilby den veiledede arbeidsmåten, og hoppet i første runde over flere steg i workflowen, blant annet memloggen og sluttstegene.
- **Hva som var feil:** BMAD ble ikke fulgt slik workflowen beskriver. Avviket kom fram da brukeren kontrollerte at BMAD faktisk ble brukt.
- **Hva gruppen bestemte:** Stegene som manglet, ble fullført, blant annet memloggen og sluttstegene.
- **Commit eller pull request:** `5c4fb17` (arbeidsloggen, linje 41).
- **Kilde:** arbeidsloggen, linje 34–35; brief-memloggen, linje 16 og 21–22.

### 2. KI-tilleggene i Product Brief ble avvist (14. oktober 2026)

- **Hva KI foreslo:** Det første utkastet av briefen hadde egne tillegg og forslag fra KI, blant annet fire åpne punkter om trend og sesong, avviksregelen, periodelengden og S&OP/MPS, og et addendum.
- **Hva som var feil:** Briefen skulle bare følge brukerens reviderte tekst.
- **Hva gruppen bestemte:** Brukeren avviste tilleggene. `brief.md` ble skrevet om som en direkte oversettelse til engelsk av brukerens tekst, med de samme 11 seksjonene, og addendumet ble slettet.
- **Commit eller pull request:** `5c4fb17` (arbeidsloggen, linje 41).
- **Kilde:** arbeidsloggen, linje 36–37; brief-memloggen, linje 17–20, 22 og 24–26.
- **QA-loggen:** [rad 1](qa-logg.md#andre-feil-fra-arbeidsloggen) under «Andre feil fra arbeidsloggen».

### 3. Lokal filsti og en fast personvernregel (1. november 2026)

- **Hva KI foreslo:** En fil som skulle committes etter researchen med `bmad-deep-recon`, inneholdt en lokal filsti.
- **Hva som var feil:** En lokal filsti hører ikke hjemme i en fil som pushes til GitHub.
- **Hva gruppen bestemte:** Stien ble fjernet før commit. Brukeren innførte også en fast personvernregel: Claude Code skal bare arbeide i prosjektmappen, og personopplysninger, lokale filstier og hemmeligheter skal ikke komme med til GitHub.
- **Commit eller pull request:** `a55da02` og `f46a88b`, som ble committet etter rettingen (arbeidsloggen, linje 62).
- **Kilde:** arbeidsloggen, linje 59 og 61–63.
- **QA-loggen:** [rad 2](qa-logg.md#andre-feil-fra-arbeidsloggen) under «Andre feil fra arbeidsloggen».

### 4. Avrundingen i E5 (2.–3. november 2026)

- **Hva KI foreslo:** I brainstormingen foreslo KI-veilederen å runde bestillingsmengden opp til hele enheter, og brukeren bestemte det (brainstorm-memloggen, linje 61 og 65). Det KI-skrevne sammendraget av brainstormingen førte regelen videre til PRD-arbeidet (`extract-brainstorm.md`, linje 40).
- **Hva som var feil:** En datamaskin regner 100 × 1,1 − 40 til 70,00000000000001, så en ren oppoverrunding gir E5 bestillingsmengden 71 i stedet for 70. Ingen kilde sier hvem som oppdaget dette.
- **Hva gruppen bestemte:** Da beregningsreglene i PRD §5 ble skrevet, ble det lagt til at verdien rundes til 6 desimaler før den rundes opp, og brukeren godkjente det (PRD-memloggen, linje 43). Regelen er nå R-9, og E5 tester den. Avstemmingen mot brainstormingen viser byttet (`reconcile-brainstorm.md`, linje 29).
- **Commit eller pull request:** `4ada86d`, det første PRD-utkastet (arbeidsloggen, linje 74).
- **Kilde:** arbeidsloggen, linje 72; sesjonslogg 997, linje 19; brainstorm-memloggen, linje 61 og 65; `extract-brainstorm.md`, linje 40; PRD-memloggen, linje 43; `reconcile-brainstorm.md`, linje 29; `review-calculations.md`, linje 15; PRD-en, linje 612 og 671.
- **QA-loggen:** [eksempel 1](qa-logg.md#eksempel-1-avrundingen-i-e5). E5 står i begge loggene fordi DR-5 (PRD-en, linje 761) og story 1.1 (`epics.md`, linje 754) nevner den.

### 5. Prognosekonflikten i R-10 og R-11 (2.–3. november 2026)

- **Hva KI foreslo:** PRD-utkastet beskrev reglene for uvanlige uker (R-10) og nytt nivå (R-11), men sa ikke i hvilken rekkefølge ukene skulle behandles.
- **Hva som var feil:** Den uavhengige beregningskontrollen viste at de samme salgstallene kunne gi grunnprognosen 51,0 eller 70,333 (funn F1, kritisk).
- **Hva gruppen bestemte:** Brukeren godkjente rettingen: ukene behandles i tidsrekkefølge i én gjennomgang, og tre uvanlige uker på rad blir nytt nivå med en gang, så senere uker sammenlignes med det nye nivået. E15 tester regelen.
- **Commit eller pull request:** `4ada86d` (arbeidsloggen, linje 74; PRD-memloggen, linje 89). Den ferdige PRD-en er `d938baa` (arbeidsloggen, linje 74).
- **Kilde:** arbeidsloggen, linje 72; sesjonslogg 997, linje 19; PRD-memloggen, linje 66 og 74–75; `review-calculations.md`, linje 30; PRD-en, linje 616–617 og 682.
- **QA-loggen:** [eksempel 2](qa-logg.md#eksempel-2-prognosekonflikten-i-r-10-og-r-11).

### 6. Oppsettsmålet på 10 minutter (2.–3. november 2026)

- **Hva KI foreslo:** Kontrollen av PRD-en mot sensorveiledningen, som en subagent gjorde, foreslo å stramme oppsettsmålet i SM-2 fra 15 til 10 minutter.
- **Hva som var feil:** Brukeren ville beholde 15 minutter. Kildene oppgir ingen grunn.
- **Hva gruppen bestemte:** Brukeren avviste forslaget og beholdt 15 minutter. Prøven på en ren maskin gjentas på siste commit.
- **Commit eller pull request:** `4ada86d` (PRD-memloggen, linje 89).
- **Kilde:** arbeidsloggen, linje 72; PRD-memloggen, linje 77 og 79; `review-sensorveiledning.md`, linje 97 og 142.

### 7. Språkmodellen uten lærerens svar (2.–3. november 2026)

- **Hva KI foreslo:** Det KI-skrevne sammendraget av brainstormingen gjorde spørsmålet til læreren om appen må vise en språkmodell, til det åpne punktet som avgjorde om forklaringen med språkmodell ble må-ha eller bør-ha (PRD-memloggen, linje 15; `extract-brainstorm.md`, linje 133). Etter gjennomgangene var planen å spørre læreren før arkitekturen (PRD-memloggen, linje 69).
- **Hva som var feil:** Den valgfrie språkmodellen ble da avhengig av et svar fra læreren. Kildene gir ingen annen grunn.
- **Hva gruppen bestemte:** Brukeren bestemte at den valgfrie lokale språkmodellen (FR-28) ikke skal avhenge av lærerens svar. Den er bør-ha og aldri en del av grunnoppsettet.
- **Commit eller pull request:** `4ada86d` (PRD-memloggen, linje 89).
- **Kilde:** arbeidsloggen, linje 72; PRD-memloggen, linje 15, 69, 81 og 86; `extract-brainstorm.md`, linje 133.

### 8. Ti parallelle agenter (6. november 2026)

- **Hva KI foreslo:** Ti designkonsepter fra ti subagenter som skulle kjøre parallelt.
- **Hva som var feil:** Brukskvoten ble brukt opp to ganger før agentene hadde laget noe design, så ingen av konseptene ble ferdige.
- **Hva gruppen bestemte:** Brukeren stoppet planen og ba om at agentene ikke ble startet på nytt. I stedet skulle Claude lage ett gjennomarbeidet design, ta designbeslutningene og vise resultatet før detaljeringen.
- **Commit eller pull request:** `23a7589`, der designet ble committet 7. november (sesjonslogg 996, linje 191). Arbeidsloggen sier at ingenting var committet 6. november (linje 88).
- **Kilde:** arbeidsloggen, linje 84–85; sesjonslogg 996, linje 6 og 11.

### 9. Fem forbedringer av skissene (7. november 2026)

- **Hva KI foreslo:** Designforslaget «O-kartet» fra 6. november, med landingssiden og produktoversikten som HTML-skisser.
- **Hva som var feil:** Brukeren så skissene i nettleseren og ville ha fem forbedringer: en mye mindre varseltrekant, en kortere landingsside uten gjentakelser, en tydeligere innlogging, interne designnotater adskilt fra sidene brukerne ser, og bedre tilpasning til mobil.
- **Hva gruppen bestemte:** Alle fem ble gjort. Farger, grafer, hovedstruktur og designretning skulle beholdes, og det skulle ikke komme nye funksjoner. Varseltrekanten er tilfelle 10.
- **Commit eller pull request:** `23a7589` (sesjonslogg 996, linje 191).
- **Kilde:** arbeidsloggen, linje 86 og 94–107; sesjonslogg 996, linje 50–57.

### 10. Den store varseltrekanten (7. november 2026)

- **Hva KI foreslo:** CSS-koden i skissene fra 6. november.
- **Hva som var feil:** En regel for grafen traff også varselikonet, så trekanten ble like bred som grafen.
- **Hva gruppen bestemte:** Brukeren ba om en mye mindre trekant. Regelen gjelder nå bare grafen, og ikonene er 16 px.
- **Commit eller pull request:** `23a7589` (sesjonslogg 996, linje 191).
- **Kilde:** arbeidsloggen, linje 95 og 102; sesjonslogg 996, linje 65; den arkiverte UX-memloggen, linje 35.
- **QA-loggen:** [rad 3](qa-logg.md#andre-feil-fra-arbeidsloggen) under «Andre feil fra arbeidsloggen».

### 11. Feil bruddpunkt og grafbeskrivelse (7. november 2026)

- **Hva KI foreslo:** UX-dokumentene `DESIGN.md` og `EXPERIENCE.md`, som Claude skrev da UX-fasen ble fullført.
- **Hva som var feil:** Forslaget fra gjennomgangen av struktur og språk til en egen tabell for appen satte filteret på mobil til 2 × 2 ved 640 px, med verdier fra den gjeldende tabellen. Skissen gjør det ved 560 px, og det kom fram da forslaget ble tatt inn. Bare arbeidsloggen sier at gjennomgangen fant feilen i bruddpunktet. Gjennomgangen fant derimot at beskrivelsen av grafen ikke passet med Chart.js.
- **Hva gruppen bestemte:** Begge ble rettet i dokumentene, med filteret ved 560 px som i skissen, uten å endre designet.
- **Commit eller pull request:** `23a7589` (sesjonslogg 996, linje 191).
- **Kilde:** arbeidsloggen, linje 115 og 120–122; den arkiverte UX-memloggen, linje 43; den arkiverte `review-structure-prose.md`, linje 39, 49 og 138; den arkiverte `key-produktoversikt.html`, linje 165.
- **QA-loggen:** [eksempel 4](qa-logg.md#eksempel-4-feil-bruddpunkt-og-grafbeskrivelse).

### 12. Django 6.1 eller 5.2 LTS (8. november 2026)

- **Hva KI foreslo:** Claude foreslo den nyeste versjonen, Django 6.1.
- **Hva som var feil:** Brukeren ville ha stabilitet fram mot fristen, og 6.1 er ikke langtidsversjonen.
- **Hva gruppen bestemte:** Langtidsversjonen Django 5.2 med Python 3.13.
- **Commit eller pull request:** `29dd679` (sesjonslogg 995, linje 46).
- **Kilde:** arbeidsloggen, linje 132 og 137; sesjonslogg 995, linje 19, 30 og 37.

### 13. Vercel som publiseringsløsning (8. november 2026)

- **Hva KI foreslo:** Etter sjekken av Vercel gjorde arkitekturen lokal kjøring til standard og publisering på Vercel valgfri etter må-ha (AD-13 i den arkiverte arkitekturen fra 8. november).
- **Hva som var feil:** Brukeren ville at Vercel skulle være publiseringsløsningen, ikke bare et valg.
- **Hva gruppen bestemte:** Vercel ble publiseringsløsningen. PRD-en fikk DR-10 og SM-9, og arkitekturen fra 8. november, som nå er arkivert, fikk AD-16. Beslutningen ble omgjort 19. november etter lærerens avklaring, og publisering er ikke med i versjon 1 (DR-10 i [statustabellen](statustabell.md)).
- **Commit eller pull request:** `21cd020` (sesjonslogg 995, linje 118). Omgjøringen er i `ea06f01` (PR #5) (PRD-en, linje 978).
- **Kilde:** arbeidsloggen, linje 138–139 og 511–518; sesjonslogg 995, linje 59 og 79–88.

### 14. Addendumet i kravlisten for epics (8. november 2026)

- **Hva KI foreslo:** Kravlisten og storyene i det første utkastet av `epics.md`.
- **Hva som var feil:** Fire punkter fra addendumet og PRD §10 manglet i kravlisten. Sluttvalideringen fant også to stories i epic 1 som viste til senere stories, og et manglende kriterium for passordhashing (FR-1).
- **Hva gruppen bestemte:** Brukeren ba Claude sjekke at addendumet var dekket. Punktene ble lagt til uten nye funksjoner, og henvisningene og kriteriet ble rettet. Disse epics ble arkivert 16. november.
- **Commit eller pull request:** `f74665b` (sesjonslogg 994, linje 20).
- **Kilde:** arbeidsloggen, linje 147 og 326; sesjonslogg 994, linje 15 og 18.
- **QA-loggen:** [rad 4 og 5](qa-logg.md#andre-feil-fra-arbeidsloggen) under «Andre feil fra arbeidsloggen».

### 15. FR-24 etter tilbakemeldingen (15. november 2026)

- **Hva KI foreslo:** I oppdateringen etter lærerens tilbakemelding lot Claude FR-24 følge det godkjente UX-designet, der årsaken står over tre kolonner, i stedet for lærerens eksempel.
- **Hva som var feil:** FR-24 oppfylte da ikke lærerens funksjonelle krav.
- **Hva gruppen bestemte:** FR-24 skal oppfylle lærerens krav: prognosekolonnen viser årsaken, og bestillingskolonnen og uker dekning viser «–». UX-en skulle tilpasses senere.
- **Commit eller pull request:** `47a8857` (arbeidsloggen, linje 174), flettet til `main` gjennom PR #2 (arbeidsloggen, linje 366).
- **Kilde:** arbeidsloggen, linje 172; PRD-memloggen, linje 104, 111 og 115; sesjonslogg 990, linje 29.
- **QA-loggen:** [rad 7](qa-logg.md#andre-feil-fra-arbeidsloggen) under «Andre feil fra arbeidsloggen».

### 16. Safari-fanene (15.–16. november 2026)

- **Hva KI foreslo:** Et skript fra Claude styrte Safari og lukket en av brukerens faner.
- **Hva som var feil:** Skriptet grep inn i brukerens egne faner.
- **Hva gruppen bestemte:** Claude skal bare åpne filer med `open -a Safari`, og ikke styre faner eller vinduer.
- **Commit eller pull request:** ikke oppgitt i kilden.
- **Kilde:** arbeidsloggen, linje 193; UX-memloggen, linje 15; sesjonslogg 988, linje 44.
- **QA-loggen:** [rad 8](qa-logg.md#andre-feil-fra-arbeidsloggen) under «Andre feil fra arbeidsloggen».

### 17. Grafen høyere opp (15.–16. november 2026)

- **Hva KI foreslo:** Konsept D, der grafen sto under panelene for bestillingsforslag og tillit. Da brukeren ba om å flytte grafen høyere, forklarte Claude at varslene må bli stående over grafen, fordi FR-25 krever at de er synlige uten å rulle på en skjerm på 1366 × 768.
- **Hva som var feil:** Grafen sto lenger ned på produktsiden enn brukeren ville.
- **Hva gruppen bestemte:** Grafen ble flyttet et stykke opp, og varslene ble stående over den. Utregningslinjen for bestillingsmengden ble flyttet til slutten av «Slik er tallene regnet ut», så ved 1366 × 768 starter grafen omtrent 70 px høyere enn før.
- **Commit eller pull request:** `5db2fe7` (arbeidsloggen, linje 211).
- **Kilde:** arbeidsloggen, linje 191 og 195; UX-memloggen, linje 19–20; sesjonslogg 988, linje 98 og 111–115.

### 18. Den store bryteren (15.–16. november 2026)

- **Hva KI foreslo:** CSS-koden i konsept D, der regelen `.chart svg{width:100%}` gjør grafen like bred som panelet.
- **Hva som var feil:** Da bryteren for uvanlige uker ble flyttet inn i grafpanelet, traff regelen også bryteren, så den ble like bred som panelet. Det er samme type feil som varseltrekanten 7. november (tilfelle 10).
- **Hva gruppen bestemte:** Brukeren ba om normal størrelse på bryteren. Én ny CSS-linje gir den igjen 40 × 22 px, og en kontrollsum viste at ingenting annet i fila var endret. Regelen treffer også symbolene i tegnforklaringen. De ble stående etter brukerens beskjed, og story 2.10 krever at regelen ikke treffer dem i appen.
- **Commit eller pull request:** `5db2fe7` (arbeidsloggen, linje 211).
- **Kilde:** arbeidsloggen, linje 191 og 194; UX-memloggen, linje 21–22; sesjonslogg 988, linje 117; mockupen, linje 182–183; `epics.md`, linje 1444.
- **QA-loggen:** [rad 9](qa-logg.md#andre-feil-fra-arbeidsloggen) under «Andre feil fra arbeidsloggen», om bryteren, og [eksempel 3](qa-logg.md#eksempel-3-css-regelen-som-traff-tegnforklaringen), om symbolene i tegnforklaringen.

### 19. PostgreSQL i begge kjøremodusene (17. november 2026)

- **Hva KI foreslo:** SQLite lokalt og PostgreSQL bare på Vercel, slik PRD-en sa.
- **Hva som var feil:** Etter brukerens vurdering var det mer langsiktig å bruke PostgreSQL i begge kjøremodusene.
- **Hva gruppen bestemte:** PostgreSQL er et krav i begge kjøremodusene. Claude skulle undersøke konsekvensene for PRD-en før noe ble endret, og PRD-en, addendumet og UX-en ble deretter oppdatert.
- **Commit eller pull request:** `1441c40` og `c76d6cd` (arbeidsloggen, linje 441), flettet til `main` gjennom PR #3 (arbeidsloggen, linje 495–503).
- **Kilde:** arbeidsloggen, linje 422 og 431–437; arkitektur-memloggen, linje 9 og 35.

### 20. Ingen automatisk sletting (17. november 2026)

- **Hva KI foreslo:** Anbefaling P6: byggesteget på Vercel skulle kjøre migreringer og laste seed-data automatisk. En av avklaringene sa at `load_seed` sletter alle økter når dataene lastes på nytt.
- **Hva som var feil:** Automatiske steg kunne slette eller overskrive brukerdata.
- **Hva gruppen bestemte:** P6 ble godkjent med et forbehold: ingenting skal slette eller overskrive brukerdata automatisk. Byggesteget migrerer bare når endringene bare legger til, `load_seed` laster bare inn i en tom database, og bare en tilbakestilling som brukeren bekrefter, sletter data. DR-4 og DR-10 i PRD-en ble endret.
- **Commit eller pull request:** `1441c40` (arbeidsloggen, linje 441).
- **Kilde:** arbeidsloggen, linje 423–426; arkitektur-memloggen, linje 28, 33 og 52–54.

### 21. Docker-oppsettet bekreftet og ny port (17. november 2026)

- **Hva KI foreslo:** Lokal PostgreSQL med Docker Compose på porten 54320.
- **Hva som var feil:** Løsningen var ikke kjørt på noen maskin, og porten 54320 kan være reservert på Windows.
- **Hva gruppen bestemte:** Brukeren ville ha Docker-løsningen bekreftet før godkjenningen. Claude skilte mellom det som var dokumentert, målt og ikke testet, porten ble endret til 15432, og PostgreSQL ble testet på Mac etter at Docker Desktop var installert. Testen står i [QA-loggen](qa-logg.md#2026-11-17--test-av-lokal-postgresql-med-docker-compose-sm-2-nfr-1-nfr-8).
- **Commit eller pull request:** `1441c40` (arbeidsloggen, linje 441).
- **Kilde:** arbeidsloggen, linje 427–429; arkitektur-memloggen, linje 39, 43–47 og 50.
- **QA-loggen:** [rad 21](qa-logg.md#andre-feil-fra-arbeidsloggen) under «Andre feil fra arbeidsloggen».

### 22. Epic 2 slått sammen (18. november 2026)

- **Hva KI foreslo:** 15 stories i epic 2.
- **Hva som var feil:** Så mange stories ville gi mange pull requests.
- **Hva gruppen bestemte:** Tre par stories ble slått sammen for å få færre pull requests, og alle akseptansekriteriene og testene ble beholdt.
- **Commit eller pull request:** `9dee8b1` (arbeidsloggen, linje 492), flettet til `main` gjennom PR #3 (arbeidsloggen, linje 495–503).
- **Kilde:** arbeidsloggen, linje 475; `epics.md`, linje 631; sesjonslogg 985, linje 33.

### 23. NFR-8 kontrollert mot kildene (18. november 2026)

- **Hva KI foreslo:** Funn A4 fra BMAD Review gjaldt unntaket fra NFR-8 når den valgfrie språkmodellen er slått på, og kravet kunne bli endret.
- **Hva som var feil:** Ingen endring trengtes. FR-28 setter selv tidsgrensen på 10 sekunder, og addendum §3 gjør forholdet til NFR-8 til et arkitekturvalg.
- **Hva gruppen bestemte:** Brukeren ba Claude kontrollere unntaket mot PRD-en og addendumet før kravet eventuelt ble endret. NFR-8 ble beholdt uendret, og D-7 i `epics.md` viser til kildene.
- **Commit eller pull request:** `9dee8b1` (arbeidsloggen, linje 492).
- **Kilde:** arbeidsloggen, linje 476; sesjonslogg 985, linje 60 og 77; `epics.md`, linje 77–83.
- **QA-loggen:** [rad 24](qa-logg.md#andre-feil-fra-arbeidsloggen) under «Andre feil fra arbeidsloggen».

### 24. GitHub Issues og funn A5 (18. november 2026)

- **Hva KI foreslo:** Claude vurderte GitHub Issues (funn A5) ut fra sammendraget av sensorveiledningen i `review-sensorveiledning.md`, fordi Claude ikke hadde hele sensorveiledningen.
- **Hva som var feil:** Merknaden om GitHub Issues i reglene for alle stories bygde på et sammendrag, ikke på den originale sensorveiledningen.
- **Hva gruppen bestemte:** Brukeren limte inn hele sensorveiledningen. Merknaden viser nå til originalen, som godtar «issues eller tilsvarende», og `issues.md` er fortsatt prosjektets liste over feil og åpne punkter.
- **Commit eller pull request:** `9dee8b1` (`epics.md`, linje 2308).
- **Kilde:** arbeidsloggen, linje 457–459 og 477; sesjonslogg 985, linje 78, 101 og 105; `epics.md`, linje 2308.
- **QA-loggen:** [rad 25](qa-logg.md#andre-feil-fra-arbeidsloggen) under «Andre feil fra arbeidsloggen».

### 25. Ikke «godkjent» uten dokumentasjon (18. november 2026)

- **Hva KI foreslo:** Claude foreslo å lenke til lærerens godkjenning av avgrensningen.
- **Hva som var feil:** Ingen kilde dokumenterte en slik godkjenning. Lærerens tilbakemelding 6. oktober er en vurdering av avgrensningen, og godkjenningen 14. oktober var brukerens egen godkjenning av briefen.
- **Hva gruppen bestemte:** Ingenting skal påstås godkjent uten dokumentasjon. Story 4.1 krever at README-en gjengir tilbakemeldingen med dens egne ord og ikke kaller den en godkjenning.
- **Commit eller pull request:** `9dee8b1` (`epics.md`, linje 2311).
- **Kilde:** arbeidsloggen, linje 478; sesjonslogg 985, linje 115; `epics.md`, linje 2311.
- **QA-loggen:** [rad 26](qa-logg.md#andre-feil-fra-arbeidsloggen) under «Andre feil fra arbeidsloggen».

### 26. Mobil og iPad (18. november 2026)

- **Hva KI foreslo:** Claude anbefalte at README-en skulle si at appen bare er laget for PC.
- **Hva som var feil:** Brukeren ville at nettsiden også skal fungere på mobil og iPad.
- **Hva gruppen bestemte:** Nettsiden skal også fungere på mobil og iPad. Claude vurderte først NFR-6, PRD-en, UX-en og arkitekturen uten å endre noe. Deretter ble NFR-6 oppdatert i PRD-en, `EXPERIENCE.md`, `DESIGN.md` og `epics.md`, blant annet med minste bredde 320 px og trykkflater på minst 44 × 44 px. Arkitekturen ble ikke endret.
- **Commit eller pull request:** `9dee8b1` (`epics.md`, linje 2312).
- **Kilde:** arbeidsloggen, linje 466–473 og 479; sesjonslogg 985, linje 116–125; `epics.md`, linje 2312.

## Byggefasen

**Story 1.1.** Story 1.1 ga to tilfeller, 27 og 28. Ellers godtok brukeren hver anbefaling fra Claude i øktene 20. og 21. november 2026. Feilene som reviewene fant i KI-generert kode og tekst, står i QA-loggen, for [del A](qa-logg.md#2026-11-20--feil-i-ki-generert-kode-og-tekst-fra-reviewen-av-story-11-del-a-dr-9), [del B](qa-logg.md#2026-11-21--feil-i-ki-generert-tekst-fra-reviewen-av-story-11-del-b-dr-9) og [BMAD Code Review](qa-logg.md#2026-11-21--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-11-dr-9).

### 27. Regelen om CI og story 1.1 (21. november 2026)

- **Hva KI foreslo:** Reglene som Claude skrev i `epics.md`, og AD-17 i arkitekturspinen, krevde at CI passerer før hver story flettes. Den samme planen la CI i story 1.2, etter story 1.1. Claude fant motsigelsen da brukeren ba om en sjekk, og foreslo unntaket D-9.
- **Hva som var feil:** Story 1.1 kunne aldri oppfylle regelen.
- **Hva gruppen bestemte:** Brukeren godkjente D-9: story 1.1 flettes når testene og Ruff passerer lokalt på siste commit, og den første CI-kjøringen kommer med story 1.2.
- **Commit eller pull request:** `fa237e7` og `5268fe0` (PR #8).
- **Kilde:** D-9 i `epics.md`; [sesjonsloggen for story 1.1](../.logs/mounia-03/983-2026-11-20-18-35-44-story-1-1-lokal-oppstart.md).
- **QA-loggen:** [motsigelsen i planen om CI](qa-logg.md#2026-11-21--motsigelse-i-planen-om-ci-før-story-12-dr-7-dr-9).

### 28. Beslutningene i BMAD Code Review av story 1.1 (21. november 2026)

- **Hva KI foreslo:** Fire KI-granskere i `bmad-code-review` fant 34 funn, og Claude foreslo en vurdering og en beslutning for hvert av dem.
- **Hva som var feil:** Ikke alle funnene skulle følges. 11 lå utenfor storyen etter spesifikasjonen, var lite sannsynlige med en retting som ville gitt mer kode, krevde en endring i spesifikasjonen eller var vurdert før. Tre krevde et valg som bare brukeren kunne ta.
- **Hva gruppen bestemte:** Brukeren godkjente vurderingene: 21 funn ble rettet, 2 utsatt og 11 avvist. Brukeren valgte selv en test for `.gitignore`, som var avvist i del A, beslutningen D-10 om hvilke ID-er testene nevner, og en advarsel om `DATABASE_URL` i stedet for et nytt navn på variabelen.
- **Commit eller pull request:** PR #8.
- **Kilde:** «Review Findings» i [spesifikasjonen for story 1.1 del A](../_bmad-output/implementation-artifacts/spec-1-1-start-prognose-locally-from-a-fresh-clone.md); kommentaren i PR #8; [sesjonsloggen for story 1.1](../.logs/mounia-03/983-2026-11-20-18-35-44-story-1-1-lokal-oppstart.md).
- **QA-loggen:** [feilene fra BMAD Code Review](qa-logg.md#2026-11-21--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-11-dr-9).

**Story 1.2.** Story 1.2 ga tilfelle 29. Ellers godtok brukeren hver anbefaling fra Claude i øktene 21. og 22. november 2026. Feilene som reviewene fant i KI-generert kode og tekst, står i QA-loggen, under [reviewene av story 1.2](qa-logg.md#2026-11-22--feil-i-ki-generert-kode-og-tekst-fra-reviewene-av-story-12-dr-9).

### 29. Beslutningene i reviewene av story 1.2 (22. november 2026)

- **Hva KI foreslo:** Claude skrev CI-workflowen og testene for story 1.2. Importtesten godtok hele standardbiblioteket, og alle kjøringer på `main` delte én kø. Reviewen i `bmad-build` og fire KI-granskere i `bmad-code-review` fant til sammen 45 funn, og Claude foreslo en vurdering og en beslutning for hvert av dem.
- **Hva som var feil:** Importtesten slapp gjennom database- og nettverksmodulene i standardbiblioteket, selv om AD-1 holder dem utenfor kjernen, og køen kunne avbryte en kjøring på `main`. Ikke alle funnene skulle følges: 10 var lite sannsynlige med en retting som ville gitt mer kode, var vurdert før, eller var feil.
- **Hva gruppen bestemte:** Brukeren valgte at importtesten også avviser database- og nettverksmodulene i standardbiblioteket, og at hver kjøring utenfor en pull request får sin egen gruppe. Brukeren godkjente resten av vurderingene: i BMAD Code Review ble 12 funn rettet og 3 avvist, og i `bmad-build` ble 7 avvist.
- **Commit eller pull request:** `e24727e` og PR #10.
- **Kilde:** «Review Triage Log» og «Review Findings» i [spesifikasjonen for story 1.2](../_bmad-output/implementation-artifacts/spec-1-2-check-every-pull-request-automatically.md); kommentaren i PR #10.
- **QA-loggen:** [feilene fra reviewene av story 1.2](qa-logg.md#2026-11-22--feil-i-ki-generert-kode-og-tekst-fra-reviewene-av-story-12-dr-9).

**Story 1.3.** Story 1.3 ga tilfelle 30. Ellers godtok brukeren hver anbefaling fra Claude i økten 22. november 2026. Feilene som reviewene fant i KI-generert kode og tekst, står i QA-loggen, under [reviewene av story 1.3](qa-logg.md#2026-11-22--feil-i-ki-generert-kode-og-tekst-fra-reviewene-av-story-13-dr-9).

### 30. Windows-testen og reviewene av story 1.3 (22. november 2026)

- **Hva KI foreslo:** README som Claude skrev i story 1.1, nevnte ikke at Terminal kan mangle `docker`, og testskriptet for den første testen uten nett sjekket ikke at Docker Desktop var avsluttet. Da ingenting kunne installeres på jobb-PC-en, foreslo Claude å føre begrensningen og legge til en delvis test i GitHub Actions. Fire KI-granskere i `bmad-code-review` fant 46 funn, og Claude foreslo en vurdering og en beslutning for hvert av dem.
- **Hva som var feil:** Den som fulgte README på macOS, fikk `command not found: docker`. Den første testen viste ikke en kald start av Docker Desktop uten nett, men README sa at oppstarten uten nett var testet. Windows-workflowen hadde svakheter, og QA-loggen førte en kjøring av en eldre versjon av den. Ikke alle funnene skulle følges: 2 ble avvist, og 1 ble utsatt, fordi det gjelder et plattformkrav fra før story 1.3.
- **Hva gruppen bestemte:** Brukeren valgte å føre begrensningen og den delvise testen i GitHub Actions i stedet for å installere noe på jobb-PC-en, og å teste den ferdige nettsiden i en nettleser på Windows i story 4.4. I BMAD Code Review valgte brukeren å kjøre testen uten nett på macOS på nytt med Docker Desktop helt avsluttet, og at Windows-testen også kjører når koden endres. Brukeren godkjente resten: 19 punkter ble rettet, 1 utsatt og 2 avvist.
- **Commit eller pull request:** `0eaea95`, `fedaef2` og PR #12.
- **Kilde:** «Implementation Notes» og «Review Triage Log» i [spesifikasjonen for story 1.3](../_bmad-output/implementation-artifacts/spec-1-3-confirm-the-setup-on-windows-and-without-a-network.md); kommentaren i PR #12; [sesjonsloggen for story 1.3](../.logs/mounia-03/981-2026-11-22-09-53-00-story-1-3-windows-og-uten-nett.md).
- **QA-loggen:** [oppsettet på Windows](qa-logg.md#2026-11-22--oppsettet-på-windows-story-13-sm-2-nfr-1-dr-1-d-3) og [feilene fra reviewene av story 1.3](qa-logg.md#2026-11-22--feil-i-ki-generert-kode-og-tekst-fra-reviewene-av-story-13-dr-9).

**Story 1.4.** Story 1.4 ga tilfelle 31 og 32. Ellers godtok brukeren hver anbefaling fra Claude i økten 22. november 2026. Feilene som byggingen og reviewene fant i KI-generert kode og tekst, står i QA-loggen, under [byggingen og reviewene av story 1.4](qa-logg.md#2026-11-22--feil-i-ki-generert-kode-og-tekst-fra-byggingen-og-reviewene-av-story-14-dr-9).

### 31. 503-siden og den ytterste mellomvaren (22. november 2026)

- **Hva KI foreslo:** AD-12 i arkitekturspinen, som Claude skrev og rettet etter BMAD-reviewen 18. november, sier at 503-håndteringen sitter i den ytterste mellomvaren, slik at en databasefeil fra hvor som helst, også fra annen mellomvare, gir 503-siden. Story 1.4 i `epics.md` har det samme kravet.
- **Hva som var feil:** Django gjør om et unntak til et svar i laget der det oppstår, så den ytterste mellomvaren ser aldri unntaket fra lagene innenfor. En `try/except` rundt resten av forespørselen, som er den vanlige måten å lese regelen på, ville aldri slått til, og en stoppet database ville gitt 500-siden i stedet for 503.
- **Hva gruppen bestemte:** Claude fant feilen da story 1.4 ble planlagt, ved å lese koden i Django 5.2.19. Claude foreslo at Djangos signal `got_request_exception` merker forespørselen mens unntaket håndteres, og at den ytterste mellomvaren deretter viser 503-siden. Kravet og spinen er uendret, fordi håndteringen fortsatt sitter i den ytterste mellomvaren. Brukeren godkjente spesifikasjonen med denne løsningen.
- **Commit eller pull request:** `9ae95fc` og PR #14.
- **Kilde:** «Design Notes» og «Implementation Notes» i [spesifikasjonen for story 1.4](../_bmad-output/implementation-artifacts/spec-1-4-norwegian-app-shell-and-error-pages.md); [sesjonsloggen for story 1.4](../.logs/mounia-03/980-2026-11-22-19-51-47-story-1-4-app-skall-og-feilsider.md).
- **QA-loggen:** [feilene fra byggingen og reviewene av story 1.4](qa-logg.md#2026-11-22--feil-i-ki-generert-kode-og-tekst-fra-byggingen-og-reviewene-av-story-14-dr-9).

### 32. Beslutningene i reviewene av story 1.4 (22. november 2026)

- **Hva KI foreslo:** Claude skrev stilarket, malene, mellomvaren, loggoppsettet og testene for story 1.4. Blind Hunter i `bmad-build` fant 10 funn, og fire KI-granskere i `bmad-code-review` fant 35. Claude foreslo en vurdering og en beslutning for hvert av dem.
- **Hva som var feil:** Med DEBUG på kunne 503-siden bli sendt som ren tekst. Flere tester var for snevre: de slapp gjennom en token som ble overstyrt, flere måter å fjerne fokusringen på og en database-URL som begynner med `postgres://`. Dokumentene viste til åpne punkter som ikke var ført, og bare til pull requesten, ikke til commiten. Ikke alle funnene skulle følges: 8 i `bmad-build` og 9 i BMAD Code Review ble avvist, og 2 ble utsatt, fordi de kommer fra designet og fra story 1.1.
- **Hva gruppen bestemte:** Brukeren valgte å beholde berøringsreglene for skjermer der berøring er hovedinngangen. Brukeren sjekket også fokusringen og versjonene av Safari og macOS for hånd i stedet for å la QA-loggen stå som den var. Brukeren godkjente resten: alle 15 rettingene fra BMAD Code Review.
- **Commit eller pull request:** `5063f67`, `b37c3b3` og PR #14.
- **Kilde:** «Review Triage Log» og «Review Findings» i [spesifikasjonen for story 1.4](../_bmad-output/implementation-artifacts/spec-1-4-norwegian-app-shell-and-error-pages.md); kommentaren i PR #14; [sesjonsloggen for story 1.4](../.logs/mounia-03/980-2026-11-22-19-51-47-story-1-4-app-skall-og-feilsider.md).
- **QA-loggen:** [feilene fra byggingen og reviewene av story 1.4](qa-logg.md#2026-11-22--feil-i-ki-generert-kode-og-tekst-fra-byggingen-og-reviewene-av-story-14-dr-9).

**Story 1.5.** Story 1.5 ga tilfelle 33 og 34. Ellers godtok brukeren hver anbefaling fra Claude i øktene 22. og 23. november 2026. Feilene som byggingen og reviewene fant i KI-generert kode og tekst, står i QA-loggen, under [byggingen](qa-logg.md#2026-11-23--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-15-dr-9) og [BMAD Code Review](qa-logg.md#2026-11-23--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-15-dr-9).

### 33. E30 og tillitsmerket (22. november 2026)

- **Hva KI foreslo:** KI-gjennomgangen av PRD-en mot vurderingskriteriene 15. november fant at E30 ikke kan vise at varselet om sesongmønster (FR-36) påvirker tillitsmerket. Den foreslo et nytt eksempel i stil med E29: 104 uker med sesongmønster, «middels» uten og «høy» med sesongjustering ([`review-rubric-2026-11-15.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/review-rubric-2026-11-15.md), linje 101). Funnet sto som et åpent punkt som skulle avgjøres før referanseregnearket ble laget.
- **Hva som var feil:** E30 bruker dataene i E14, som har 8 gyldige uker, så R-16 gir «lav» både med og uten varselet. E30 kan derfor ikke vise det FR-36 lover.
- **Hva gruppen bestemte:** Da story 1.5 ble planlagt, ga Claude tre valg og anbefalte å utsette. Brukeren valgte å beholde E30 slik PRD-en har det, føre «lav» i regnearket og flytte spørsmålet til story 5.2, som bygger FR-36. Forslaget om et nytt eksempel ble ikke fulgt nå, fordi FR-36 er bør-ha, og et nytt eksempel ville endret PRD-en.
- **Commit eller pull request:** `0ae5920`.
- **Kilde:** «Boundaries & Constraints» i [spesifikasjonen for story 1.5](../_bmad-output/implementation-artifacts/spec-1-5-reference-spreadsheet-as-the-answer-key.md); [`reference/README.md`](../reference/README.md).

### 34. Beslutningene i BMAD Code Review av story 1.5 (23. november 2026)

- **Hva KI foreslo:** Claude skrev regnearket, kontrollformlene, leseren og testene for story 1.5. Fire KI-granskere i `bmad-code-review` fant 61 funn, og Claude foreslo en vurdering og en beslutning for hvert av dem, med tre valg som bare brukeren kunne ta.
- **Hva som var feil:**
  - Testene sammenlignet ikke inndataene med PRD-en.
  - Kontrollen av R-10 og R-11 var ikke så fullstendig som spesifikasjonen krever.
  - Flere tester kunne passere uten å sjekke noe.
  - PRD-en sa «no warning» for E12, der varselet om utsolgte uker må være aktivt.
  - Ikke alle funnene skulle følges: 5 ble avvist og 2 utsatt.
- **Hva gruppen bestemte:** Brukeren valgte:
  - nye tester for inndataene, i stedet for formler som leser cellene;
  - å rette E12 i PRD-en, med en rad i §12;
  - å beholde toleransen på 0,0005, med en merknad om hvor mange desimaler en verdi føres med;
  - å gjøre alle de 21 rettingene.

  Brukeren kontrollerte deretter den nye arbeidsboka i Excel.
- **Commit eller pull request:** `dd4a269` og PR #16.
- **Kilde:** «Review Findings» i [spesifikasjonen for story 1.5](../_bmad-output/implementation-artifacts/spec-1-5-reference-spreadsheet-as-the-answer-key.md); kommentaren i PR #16.
- **QA-loggen:** [feilene fra BMAD Code Review av story 1.5](qa-logg.md#2026-11-23--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-15-dr-9).

### 35. Det første saltet og beslutningene i BMAD Code Review av story 1.6 (23. november 2026)

- **Hva KI foreslo:** Claude skrev generatoren for seed-dataene med et fast salt per bedrift, som spesifikasjonen ba om, og valgte salt på 13 tegn. Claude lot også sjekken av «Denne uken» vente på story 2.8, med det uavhengige skriptet som eneste kontroll. Fire KI-granskere i `bmad-code-review` fant 42 funn, og Claude foreslo en vurdering og en behandling for hvert av dem.
- **Hva som var feil:**
  - Saltet var for kort for Django. `must_update` krever 22 tegn, så første innlogging ville ha skrevet hashen om med et tilfeldig salt. Testen av hashene fanget det, ikke Claudes egen gjennomgang.
  - Nivåskiftet i Skruer og Gjerdestolpe hadde en uke som falt tilbake til 9, og «Denne uken» var ikke dekket av noen test, så en feil lager på ett produkt ga grønne tester.
  - Ikke alle funnene skulle følges: 11 ble avvist, og to valg var brukerens.
- **Hva gruppen bestemte:** Brukeren valgte:
  - å mykne teksten om Windows og utsette pytest i Windows-jobben, i stedet for å endre workflowen;
  - en test av «Denne uken» nå, med R-8 i testen som story 2.8 bytter ut med kjernen;
  - å gjøre alle patchene.
- **Commit eller pull request:** `1dff8db`, `ecbf55d` og PR #18.
- **Kilde:** «Review Findings» i [spesifikasjonen for story 1.6](../_bmad-output/implementation-artifacts/spec-1-6-generate-the-synthetic-seed-data.md); kommentaren i PR #18.
- **QA-loggen:** [feilene fra byggingen av story 1.6](qa-logg.md#2026-11-23--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-16-dr-9) og [fra BMAD Code Review av story 1.6](qa-logg.md#2026-11-23--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-16-dr-9).

**Story 1.7.** Story 1.7 ga tilfelle 36. Ellers godtok brukeren hver anbefaling fra Claude i økten 23. november 2026. Feilene som byggingen og reviewene fant i KI-generert kode og tekst, står i QA-loggen.

### 36. Grensene i leseren og reviewen av story 1.7 (23. november 2026)

- **Hva KI foreslo:** Claude bygde `load_seed` med en leser som validerer seed-filene og en `--reset` som krever ordet «nullstill». Leseren hadde egne konstanter for lengdene, og Claude vurderte byggereviewen selv. Fire KI-granskere i `bmad-code-review` fant deretter 46 funn.
- **Hva som var feil:**
  - Konstantene var kopier av modellene, og passordhashen kunne være 200 tegn mot 128 i kolonnen. En fil som leseren godtok, ville ha feilet i databasen etter at `--reset` var bekreftet. Tre granskere fant det, og Claudes egen gjennomgang gjorde det ikke.
  - En fil som ikke kan leses, ga en melding med hele den lokale stien, selv om spesifikasjonen sa at ingen melding skal ha lokale stier.
  - Steget i Windows-jobben godtok hvilken som helst feil med kode 1, så en ødelagt seed-fil ville ha gått gjennom.
  - Claude gjorde patchene uten å vente på valget i trinn 5 i `bmad-code-review` («Apply every patch»), fordi ingen funn trengte en beslutning. Alt lå uncommittet, så brukeren kunne se det før commiten, men trinnet ble ikke fulgt slik det står.
  - Claude satte FR-4 til «delvis bygd» mot spesifikasjonen, som sier «bygd», og endret det først da brukeren hadde meldt at omstartssjekken var bestått.
  - Claude sa først «2 til 4 med middels alvor» og rettet 17 funn. Den ferdige tellingen i triagen viste 7 middels og 20 rettede rader. Tallene i loggene følger triagen.
- **Hva gruppen bestemte:** Brukeren godkjente spesifikasjonen med ordet «nullstill» og justeringen av Windows-steget, og ba om å føre omstartssjekken i QA-loggen. Ingen funn trengte en beslutning. 20 ble rettet, 2 utsatt til Story 3.1 og Windows-kjøringen, og 24 avvist eller feil.
- **Commit eller pull request:** `85308ac`.
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 1.7](../_bmad-output/implementation-artifacts/spec-1-7-load-the-seed-data-with-an-explicit-reset.md).
- **QA-loggen:** [feilene fra byggingen av story 1.7](qa-logg.md#2026-11-23--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-17-dr-9) og [fra BMAD Code Review av story 1.7](qa-logg.md#2026-11-23--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-17-dr-9).

### 37. Utlogging, CSRF og tilgangen mellom bedriftene i story 1.8 (23. november 2026)

- **Hva KI foreslo:** Claude bygde innloggingen med Djangos `LoginRequiredMiddleware`, en POST-utlogging og en egen visning for mislykket CSRF-sjekk, og skrev to-konto-testen med en liste over ruter som senere stories utvider. Claude foreslo å la en mislykket CSRF-sjekk på innloggingen sende en innlogget bruker til oversikten, og lot utloggingen gå gjennom den vanlige 403-siden.
- **Hva som var feil:**
  - Innloggingen bytter CSRF-token, så en andre innsending av samme skjema ga 403-siden. Det bryter kravet om at en dobbel innsending gir samme resultat (NFR-10). Claude oppdaget det før første kjøring og la til visningen, og testet det med CSRF-sjekken på.
  - Visningen dekket bare innloggingen. En utlogget besøkende som sendte inn et skjema fra en side som overlevde økta, fikk likevel 403-siden. Spesifikasjonen sa at utloggede får innloggingssiden. Fire granskere i `bmad-code-review` fant det.
  - Innloggede sider kunne bli liggende i nettleserens historikk, så Tilbake etter «Logg ut» kunne vise en bedrifts liste. Skanningen etter managers utenfor `queries.py` kunne omgås, og testen av hashen sjekket for lite.
  - Spesifikasjonen sa at en andre utlogging trengte en egen omdirigering ved CSRF-feil. Testen viste at utloggingen ikke bytter token, så den andre utloggingen går gjennom. Omdirigeringen ble i stedet en regel for hver POST fra en besøkende som ikke er innlogget.
  - Claude regnet `never_cache` som nok mot at Tilbake viser en side etter utlogging, og testet bare hodet. Brukerens Safari-test viste at Safari gjenoppretter siden fra tilbake-hurtigbufferen likevel, og at et gammelt innloggingsskjema ga «Skjemaet er utløpt». Claude fant årsakene (curl og WebKit-dokumentasjonen), rettet CSRF-visningen og la fram valget om et script, siden det krever en endring i AD-11.
- **Hva gruppen bestemte:** Brukeren valgte en hvit fokusring i toppfeltet (WCAG 1.4.11), godkjente spesifikasjonen og ba om særlig tester av tilgangen mellom bedriftene og av CSRF-håndteringen. Etter Safari-testen valgte brukeren en liten `app.js` som laster en gjenopprettet side på nytt, og AD-11 ble utvidet med det. Ingen funn trengte en beslutning. 19 ble rettet og 16 avvist eller feil.
- **Commit eller pull request:** `a078c90`.
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 1.8](../_bmad-output/implementation-artifacts/spec-1-8-log-in-and-see-only-your-own-companys-products.md).
- **QA-loggen:** [feilene fra byggingen av story 1.8](qa-logg.md#2026-11-23--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-18-dr-9) og [fra BMAD Code Review av story 1.8](qa-logg.md#2026-11-23--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-18-dr-9).

### 38. Mutasjonssettet og hullene i testene for story 2.1 (24. november 2026)

- **Hva KI foreslo:** Claude bygde `classify_weeks` for R-1, R-10 og R-11 og skrev testene slik at de leser alle forventede verdier fra regnearket. Claude skrev også et sett på 20 mutasjoner av koden og meldte at alle ble fanget. Fire granskere i `bmad-code-review` gikk så gjennom arbeidstreet. Byggeflyten har bare tre av lagene, så Claude la til den fjerde, Acceptance Auditor, som rutinen for kodegjennomgang krever, før commiten.
- **Hva som var feil:**
  - Mutasjonssettet var skrevet ut fra koden Claude hadde skrevet, ikke ut fra hvert ledd i R-10. En Verification Gap-gransker viste at uker som sjekkes fra bare 1 eller 2 tidligere uker passerte alle 46 testene, fordi første tre uker i E19 aldri hopper. Et andre sett mutasjoner viste at en baseline på 1 heller ikke ble testet.
  - Regnearket oppgir de gyldige ukene bare som antall, og testen sammenlignet bare antallet. Den eneste sjekken av posisjonene gjentok funksjonens egen regel.
  - Claude skrev feil filsti i oppdraget til én gransker, som fant filen likevel og meldte «ingen funn». En «ingen funn» fra en gransker som ikke har lest det riktige er ikke et funn, så oppdraget ble gjentatt.
  - Granskerne endret `weeks.py` i arbeidstreet for sine egne mutasjoner, og én satte filen tilbake med en feil verdi. Claude fant ingen feil fordi filen ble sammenlignet byte for byte med kopien fra før.
- **Hva gruppen bestemte:** Brukeren ba om mutasjonstester og review uten å bestemme enkeltfunnene, og ba senere om at granskerne i fremtidige reviews bare skal lese og rapportere, og om at antallet granskere skal kontrolleres. Ingen funn trengte en beslutning. 16 ble rettet, 5 avvist og 8 var feil.
- **Commit eller pull request:** `5548f4e`, i PR #24 (`25a0403`).
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 2.1](../_bmad-output/implementation-artifacts/spec-2-1-find-the-valid-weeks-unusual-weeks-and-level-shifts.md).
- **QA-loggen:** [feilene fra byggingen av story 2.1](qa-logg.md#2026-11-24--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-21-dr-9) og [fra BMAD Code Review av story 2.1](qa-logg.md#2026-11-24--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-21-dr-9).

### 39. Den andre feilskrevne stien og tellingene som ikke kunne feile i story 2.2 (24. november 2026)

- **Hva KI foreslo:** Claude bygde `forecast_product` for R-2, R-3, R-4 og R-6 og skrev testene slik at de leser alle forventede verdier fra regnearket. Claude kjørte 55 mutasjoner selv og lot fire skrivebeskyttede granskere i `bmad-code-review` gå gjennom arbeidstreet.
- **Hva som var feil:**
  - Claude skrev en feil filsti i oppdraget til Verification Gap-granskeren, som i story 2.1. Granskeren fant filen via reservestien og meldte «ingen hull» på 40 sekunder, mens de andre fant svakheter i testene. Oppdraget ble gjentatt med riktig sti, og granskeren oppga størrelsen på diffen den leste. Den fant fortsatt ingen hull, men én observasjon (ingen test av at det glidende gjennomsnittet ikke har nivåer).
  - To tellinger i testen sammenlignet leseren med sitt eget filter og kunne aldri feile, selv om teksten sa at en fjernet rad ikke går ubemerket hen. Dessuten stod E23 og FR-21-variantene i matrisen, men ikke i listen over eksempler som vaktene sjekker.
  - To grenser i R-6 var ikke testet: 2 gyldige uker med et vindu som de to ukene fyller, og nøyaktig 3 gyldige uker for eksponentiell glatting. Mutasjonen «3-ukerssjekken fjernet» var ikke i det første settet.
- **Hva gruppen bestemte:** Brukeren ba om fire uavhengige, skrivebeskyttede granskere og om mutasjonstester, og lot Claude vurdere enkeltfunnene. Ett punkt gikk til brukeren: Claude avviste først funnene om at kjernen ikke kontrollerer vindu og α (skjemaet i story 3.1 skal gjøre det), og brukeren ba om en vurdering. Claude vurderte at kjernen skal avvise dem med `ValueError`, fordi vindu 0 ga `ZeroDivisionError` og et negativt vindu eller en α utenfor området ga et tall som ligner en prognose. Grensene leses fra `settings.py`, og omfanget ble ikke utvidet (ingen kontroll av desimaler, negative tall, `None` eller lagerbeholdning). Til slutt ble 14 rettet, 7 avvist og 2 var feil. Skrivebeskyttelsen holdt, siden hashene av alle filer var like før og etter reviewen.
- **Commit eller pull request:** `0c31ef6`, i PR #28 (`30135df`).
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 2.2](../_bmad-output/implementation-artifacts/spec-2-2-calculate-the-base-forecast-with-the-moving-average-or-exponential-smoothing.md).
- **QA-loggen:** [feilene fra byggingen av story 2.2](qa-logg.md#2026-11-24--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-22-dr-9) og [fra BMAD Code Review av story 2.2](qa-logg.md#2026-11-24--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-22-dr-9).

### 40. Feiltypene i avrundingen og vakten som var smalere enn teksten i story 2.3 (24. november 2026)

- **Hva KI foreslo:** Claude bygde `rounding.py`, tallformatene, ukeetikettene og tallfiltrene for story 2.3, med tester som leser de oppgitte verdiene fra regnearket, 54 mutasjoner og en vakttest som skulle hindre at noe utenfor kjernen avrunder eller formaterer et tall.
- **Hva som var feil:**
  - Avrundingen sjekket bare NaN og uendelig. `None`, en tekst som «70» (som ville skrevet seg ut uavrundet gjennom et filter), en bool og en veldig stor verdi ga hver sin feiltype eller ingen feil. Fire granskere fant det fra hver sin kant.
  - Vakttesten sa at `display.py` er den eneste modulen som skriver et tall som tekst, men den lette bare etter noen få kall. `decimal.ROUND_UP` som attributt, `math.trunc`, Djangos tallfunksjoner i `.py`-filer, `.txt`-maler og skript slapp gjennom, og regex-en slo ut på «localize» i et klassenavn.
  - Claude skrev `\u2212` og `\u00a0` slik at redigeringsverktøyet la selve tegnene inn i koden. Det hårde mellomrommet var usynlig, og mutasjonsskriptet fant ikke teksten.
  - Claude startet med fire eksempler for bestillingsmengden, og vakten viste at regnearket oppgir den for åtte.
- **Hva gruppen bestemte:** Brukeren ba om alle fire uavhengige, skrivebeskyttede granskere, mutasjonstester og at avrundingen skulle kontrolleres mot AD-3 og regnearket, og lot Claude vurdere enkeltfunnene. Claude rettet inndatakontrollen og vakten, avviste ukefiltre, kontroll av ukenummer og et gulv på 0 i `round_up_to_units` (story 2.4), og førte de åpne punktene i `issues.md`.
- **Commit eller pull request:** `92da6bf`, i PR #31.
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 2.3](../_bmad-output/implementation-artifacts/spec-2-3-round-and-format-every-number-the-same-way.md).
- **QA-loggen:** [feilene fra byggingen av story 2.3](qa-logg.md#2026-11-24--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-23-dr-9) og [fra BMAD Code Review av story 2.3](qa-logg.md#2026-11-24--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-23-dr-9).

### 41. En testfil som ble slettet av et skript, og en mutasjon som ikke kan feile i story 2.4 (24. november 2026)

- **Hva KI foreslo:** Claude bygde ukeprognosene, scenarioene, bestillingsmengden og ukeetikettene for story 2.4 inline, med tester som leser de oppgitte verdiene fra regnearket, 33 mutasjoner og en erstatning av den lånte formelen i `tests/test_rounding.py`.
- **Hva som var feil:**
  - Claude erstattet den lånte formelen med et skript som klippet ut teksten fra `def unrounded_order` til neste `@pytest.mark.parametrize`. Mellom dem lå også vakttesten `test_the_spreadsheet_examples_for_rounding_are_all_checked`, så skriptet slettet den. Alle fire granskere fant det, og testene var grønne uten den.
  - To av matriseradene i spesifikasjonen («Flat horizon» og «Scenario limits») ble testet med egne salgstall og ikke med E1 fra regnearket, så 14,333 og 7,167 ble aldri sammenlignet. Regelen om at verdiene leses fra regnearket (AD-17) var brutt.
  - `horizon_weeks` ga feilmeldinger uten året, stolte på standardbiblioteket for typekontrollen og ga `OverflowError` ved 9999 uke 52, selv om spesifikasjonen ba om en feil som navngir verdien.
  - Mutasjonskravet «marginen på feil uke» i akseptkriteriene kan ikke feile før sesongjusteringen kommer i Epic 5, fordi de tre ukeprognosene er like. Testen som skulle bevise det, het mer enn den viste.
- **Hva gruppen bestemte:** Brukeren godkjente spesifikasjonen med beslutningene (egen funksjon for ukeetikettene, «–» og kolonneetiketten til story 2.7, ett flagg for notatet, uavrundet resultat med fortegn) og ba om alle fire uavhengige, skrivebeskyttede granskere og mutasjonstester. Claude rettet de åtte gruppene, avviste ti og skrev at mutasjonen om uke 1 er en ekvivalent mutant til Epic 5. Ingen funn ble utsatt.
- **Commit eller pull request:** `05b0844`.
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 2.4](../_bmad-output/implementation-artifacts/spec-2-4-calculate-the-week-forecasts-the-scenarios-and-the-suggested-order-quantity.md).
- **QA-loggen:** [feilene fra byggingen av story 2.4](qa-logg.md#2026-11-24--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-24-dr-9) og [fra BMAD Code Review av story 2.4](qa-logg.md#2026-11-24--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-24-dr-9).

### 42. En frase som ikke kan forekomme, og en mutasjon som overlevde i story 2.5 (27. november 2026)

- **Hva KI foreslo:** Claude bygde varslene, notatene, tillitsmerket og tekstene for story 2.5 inline. Claude la fram to beslutninger der meldingskatalogen manglet en frase (gamle data i begrunnelsen) og anbefalte «gamle data, 9 uker siden siste gyldige uke», også alene: «Middels: gamle data, 9 uker siden siste gyldige uke.»
- **Hva som var feil:**
  - Den frittstående frasen kan aldri forekomme. Gamle data betyr mer enn 8 uker siden siste gyldige uke, altså minst 9 utsolgte uker blant de siste 12, så varselet om utsolgte uker kommer alltid først. Claude så det ikke da forslaget ble lagt fram. Blind Hunter fant det, og brukeren hadde allerede godkjent frasen og endringen i `EXPERIENCE.md`.
  - Mutasjonen der R-16 telte kalkulasjonsuker og ikke gyldige uker overlevde de første testene. De to tallene er like for alle produkter uten utelatte uvanlige uker, så ingen test viste forskjellen.
  - Testene hadde tre egne feil: en uke i `week_at_position` regnet feil (51 og ikke 52), to uker i E29 e (37 og 41, ikke 36 og 40), og en forventning om varselet om for lite data for et produkt med prognose.
  - Varselteksten hoppet over alle koder uten tekst, ikke bare nytt nivå, så et nytt varsel ville forsvunnet uten feil.
- **Hva gruppen bestemte:** Brukeren valgte alternativ A på begge spørsmålene (frasen og katalogen), godkjente spesifikasjonen og ba om alle fire uavhengige, skrivebeskyttede granskere og mutasjonstester. Claude rettet åtte grupper og avviste ti. De to siste (den frittstående frasen og «1 gyldig uke») la Claude fram for brukeren, som bestemte at katalogen merker frasen som vakttilfelle og får entallet og nullfallet, og at en test leser katalogen. Ingen funn ble utsatt.
- **Commit eller pull request:** `e74a814`.
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 2.5](../_bmad-output/implementation-artifacts/spec-2-5-give-each-product-its-warnings-notes-and-confidence-label.md).
- **QA-loggen:** [feilene fra byggingen av story 2.5](qa-logg.md#2026-11-27--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-25-dr-9) og [fra BMAD Code Review av story 2.5](qa-logg.md#2026-11-27--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-25-dr-9).

### 43. Mutasjoner som overlevde fordi testene var for snille i story 2.6 (27. november 2026)

- **Hva KI foreslo:** Claude bygde uker dekning, «bestill snart» og `build_overview` for story 2.6 inline, med sorteringen på den uavrundede dekningen og varenumre som tekst, og testene leste E13, E23 og E24 fra regnearket.
- **Hva som var feil:**
  - Fire av de første 23 mutasjonene overlevde. Likhetsbryteren kunne sortere på det snudde varenummeret, fordi testene bare brukte «A» og «B». Mutasjonen der «bestill snart» leses fra det uavrundede resultatet overlevde fordi testen brukte 10 × 1,1, som er nøyaktig 11, og 50 × 1,1 er 55,00000000000001. To mutasjoner traff ikke fordi Ruff hadde brutt linjene, og en var lik koden.
  - Svepet over må-ha-tilfellene antok at `valid_weeks` er en liste, men regnearket oppgir antallet, så 9 tilfeller feilet.
  - Seedtesten og docstringene lovet mer enn de sjekket (BH-5, BH-3), og svepet navnga hullene for scenarioenes bestillingsmengder uten å si at bare E22 (bør-ha) oppgir dem.
- **KI-bruk:** Byggeøkta brukte Sonnet 5.5 (eksporten viser modellen; brukeren ba om nivået High, som eksporten ikke viser). De fire granskerne ble startet som underagenter uten at Claude satte modell eller nivå for dem. Claude bygde inline, og underagenter ble bare brukt til BMAD Code Review, som brukeren ba om. Granskerne fikk en regel om å bare lese og rapportere, og hashen av alle filer var identisk før og etter.
- **Hva gruppen bestemte:** Brukeren godkjente spesifikasjonen med beslutning 1 til 6 (egen modul, sortering på uavrundet dekning, varenumre som tekst, produkter uten prognose med i «produkter med varsel», justeringer gir `ValueError`, og at spørsmål 4 i PRD §10 lukkes for regeltestproduktene) og ba om alle fire uavhengige, skrivebeskyttede granskere og mutasjonstester. Claude rettet seks grupper og avviste sju, og ingen funn ble utsatt.
- **Commit eller pull request:** `94e8b61`.
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 2.6](../_bmad-output/implementation-artifacts/spec-2-6-sort-the-products-by-what-needs-ordering-first.md).
- **QA-loggen:** [feilene fra byggingen av story 2.6](qa-logg.md#2026-11-27--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-26-dr-9) og [fra BMAD Code Review av story 2.6](qa-logg.md#2026-11-27--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-26-dr-9).

### 44. En påstand som var feil om seed-dataene, og en test som ble svekket av en erstatning i story 2.7 (27. november 2026)

- **Hva KI foreslo:** Claude bygde lasteren, produktsiden, beslutningstekstene og testene for story 2.7 inline. Teksten i statustabellen sa først at varselet om gamle data ikke forekommer i seed-dataene og derfor bare er testet gjennom tilordningen.
- **Hva som var feil:**
  - Påstanden stemte ikke. Parasoll 2 m i Testbedrift B (20015) har både utsolgte uker og varselet om gamle data (E12). Claude hadde sett det i en egen utskrift tidligere i økta og glemte det da dokumentene ble skrevet. Claude fant feilen da testnavnene og målingene ble sammenlignet med dokumentene før commit. Testen av radformene tegner nå Parasoll 2 m, og teksten i statustabellen er rettet.
  - En erstatning på hele testfila (`from web.models import Product` til `from web.models import CompanySettings, Product`) rammet også en prøvekilde i skanningstesten for AD-7, som da ikke sjekket det den skulle. Blind Hunter fant det (BH-11), og Claude hadde ikke merket det.
  - Byggeøkta krysset av dokumentoppgaven i spesifikasjonen som gjort før dokumentene var skrevet (AA-1), og lot toppfeltet lese siste uke en gang til etter at lasteren hadde lest den (BH-3, EC-6, AA-3).
  - Fire av de første 50 mutasjonene overlevde: formene på radene og tillitsmerkene, raden for gamle data som mønster og innstillingsraden uten bedriftsfilter. Testene hadde sjekket klassene og ikke formene, og bare ett selskap hadde en innstillingsrad.
  - Feltet `products` på lasterens resultat ble flagget av isolasjonstesten for AD-7, og bildeteksten i beslutningspanelet sto under tallet i stedet for ved siden av (skjermbilde i Chrome).
- **KI-bruk:** Byggeøkta brukte Sonnet 5.5 (modellen er bekreftet i økta; brukeren oppga ikke noe ønsket nivå i story 2.7, og eksporten viser ikke noe nivå). De fire granskerne ble startet som underagenter av typen `general-purpose` uten at Claude satte modell eller nivå, så modellen de kjørte på er ikke bekreftet. Claude bygde inline, og underagenter ble bare brukt til BMAD Code Review, som brukeren ba om. Skjermmålingene ble gjort av Claude i hodeløs Chrome 120 (gammel modus), ikke i Safari. Granskerne fikk en regel om å bare lese og rapportere, og hashen av alle filer var identisk før og etter.
- **Hva gruppen bestemte:** Brukeren godkjente spesifikasjonen med beslutning 1 til 4 (listen lenker via navnet, fremdriftslinjen og de andre delene venter til senere stories, lasteren bygger hele oversikten, og en bedrift uten innstillingsrad bruker standardene), beholdt den samlede spesifikasjonen og ba om alle fire uavhengige, skrivebeskyttede granskere, mutasjonstester og skjermtester. Claude rettet seks grupper, utsatte én (innstillingsrad utenfor områdene, til story 3.1) og avviste fjorten.
- **Commit eller pull request:** `a6a69e6`.
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 2.7](../_bmad-output/implementation-artifacts/spec-2-7-show-what-to-order-and-whether-to-trust-it-on-the-product-screen.md).
- **QA-loggen:** [feilene fra byggingen av story 2.7](qa-logg.md#2026-11-27--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-27-dr-9), [fra BMAD Code Review av story 2.7](qa-logg.md#2026-11-27--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-27-dr-9) og [skjermtestene](qa-logg.md#2026-11-27--produktsiden-i-hodeløs-chrome-og-i-safari-story-27-fr-25-nfr-6-ux-dr7-ux-dr44).

### 45. En årsak som sto to ganger fordi kriteriet og mockupen var uenige, og en mutasjonskjøring på en rød test i story 2.8 (27. november 2026)

- **Hva KI foreslo:** Claude bygde produktlisten, innstillingslinjen og testene for story 2.8 inline. For kortet til et produkt uten prognose fulgte Claude akseptkriteriets ordlyd («merket og, med mindre det er høy, årsaken») og viste FR-8-årsaken i rødt i stedet for ukeprognosen og begrunnelsen «Ingen prognose, færre enn 3 gyldige uker» etter merket «Lav». Testene låste begge tekstene.
- **Hva som var feil:**
  - Det ga samme årsak to ganger i to ordlyder. Mockupen og spec-matrisen, som brukeren hadde godkjent, viser bare merket «Lav» etter den røde årsaken. Claude hadde skrevet «Lav» alene i matrisen og bygde likevel begge, uten å se at de to kildene var uenige. Acceptance Auditor fant det (AA-3), og brukeren valgte mockupen. Avviket fra kriteriets ordlyd står i spesifikasjonen og i statustabellen.
  - Den første mutasjonskjøringen etter reviewen ble startet med en ny test som allerede feilet, så hver mutasjon ville ha vist «fanget» uten å være det. `SIGINT` stoppet ikke løkka, og `SIGTERM` lot en mutert fil ligge. Claude gjenopprettet filen for hånd, kontrollerte med hele testpakken og gjentok kjøringen fra rent utgangspunkt.
  - Claudes første retting av et funn om manglende mellomrom (EC-5) var unødvendig: malen for tillitsmerket slutter allerede med linjeskift, så mutasjonen ble en ekvivalent mutant. Rettingen er tatt tilbake og erstattet av en test og en mutasjon mot malen.
  - To tester Claude skrev, hadde påstander som ikke kunne feile. Sesjonseksporten viser også at Claude i chatten sa at granskerne ble startet som «blokkerende kall» (de ble startet som bakgrunnsagenter, og Claude ventet på meldingene deres), og at Claude nevnte «seks ting rettet» og «8 av 42» mutasjoner der tallene er 5 rettede grupper og 41 mutasjoner (se QA-loggen). Dokumentene hadde riktige tall. Prompten til Acceptance Auditor hadde en plassholder i stedet for stien til diffen, og ble rettet med en melding før agenten rapporterte.
- **KI-bruk:** Byggeøkta brukte Sonnet 5.5 (`claude-sonnet-5-5`, bekreftet av økta). Brukeren ba om nivået «High», men økta viser ikke nivået, så det er ønsket og ikke bekreftet. De fire granskerne ble startet som underagenter av typen `general-purpose` med `model: "sonnet"`, et alias som ikke er bekreftet som 5.5. Claude bygde, målte i hodeløs Chrome 120 og kjørte mutasjonene selv, og underagenter ble bare brukt til BMAD Code Review, som brukeren ba om. Granskerne leste bare, og hashen av alle endrede og nye filer var identisk før og etter. NFR-8 ble målt av Claude på en egen midlertidig database, og den vanlige databasen ble verken endret eller slettet.
- **Hva gruppen bestemte:** Brukeren valgte at `/produkter/` er en ryddig kolonne til story 2.11, at NFR-8 måles med 50 produkter på 104 uker på en isolert database uten å endre de vanlige dataene, og at spesifikasjonen holdes samlet. Brukeren godkjente de øvrige designvalgene og valgte etter reviewen at kortet uten prognose følger mockupen, med det avviket fra kriteriets ordlyd som er dokumentert. Claude rettet fem grupper, la fram én (AA-3) for brukeren, utsatte én (teksten for en bedrift uten produkter peker på `load_seed`, som stopper på en database som ikke er tom) og avviste seksten.
- **Commit eller pull request:** `371715e` (PR #47, flettet i `9c02d14`).
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 2.8](../_bmad-output/implementation-artifacts/spec-2-8-list-the-products-in-r-12-order.md).
- **QA-loggen:** [feilene fra byggingen av story 2.8](qa-logg.md#2026-11-27--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-28-dr-9), [fra BMAD Code Review av story 2.8](qa-logg.md#2026-11-27--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-28-dr-9) og [skjermmålingene](qa-logg.md#2026-11-27--produktlisten-innstillingslinjen-og-2-sekundersmålet-i-hodeløs-chrome-story-28-fr-24-nfr-6-nfr-8-ux-dr7-ux-dr15-til-ux-dr18).

### 46. En setning som forklarte et merke som ikke fantes, og en gren som aldri kan nås, i story 2.9 (28. november 2026)

- **Hva KI foreslo:** Claude bygde arbeidsarket «Slik er tallene regnet ut» og testene inline. Setningen under salgstabellen (som forklarer merkene) ble bygd av alle ukene som er brukt i beregningen, ikke bare de som står i tabellen. Uten prognose sa den at uvanlige uker er «tatt med» og at nytt nivå er «alltid tatt med i beregningen». Claude skrev også en gren for eksponentiell glatting med én beregningsuke og et entall «1 uke», fordi spesifikasjonen ba om det.
- **Hva som var feil:**
  - Setningen kunne forklare et «brukt»-merke som ikke står i tabellen (når de siste ukene er utsolgte), og den kunne påstå en utregning som ikke finnes. Alle fire granskerne fant det første (Blind Hunter, Verification Gap, Edge Case Hunter og Acceptance Auditor) og to det andre (Edge Case Hunter og Acceptance Auditor), og ingen test hadde en flagget uke før de viste 12 ukene. Det er rettet, med tester og en mutasjon for hver.
  - Grenen for én beregningsuke og entallet kan ikke nås, fordi R-10 aldri sjekker de tre første gyldige ukene. Claude fjernet dem som død kode, men matriseraden i spesifikasjonen, som brukeren hadde godkjent, sier at de skal finnes. Claude avgjorde ikke dette selv, men la det fram for brukeren som et valg, og brukeren valgte alternativ A (la det være) 28. november 2026, med begrunnelsen at tilfellene ikke kan oppstå. Raden og entallet er tatt ut av den frosne delen av spesifikasjonen, og ingen kode er endret.
  - Tre nye rader i meldingskatalogen havnet i en tabell med tre kolonner i stedet for fire. Testhjelperen gjorde det harde mellomrommet til et vanlig og skjulte feil i «10 %». Claude regnet to forventninger feil (uke 53 i 2026, og feil uker brukt) og gjettet et produktnummer. Det var testene og dokumentene som var feil, ikke koden, og alt ble funnet av kjøringene eller granskerne.
  - Prompten til Verification Gap hadde en skrivefeil i stien til diffen, som i story 2.8. En melding til den samme agenten rettet det før den rapporterte.
  - Sesjonseksporten viser to feil Claude sa i chatten eller først skrev i dokumentene: «ni av ni patch-mutasjoner» (det var 7), og at klokka var «rundt 12.30» da et feil tidspunkt ble skrevet (økta viser 11:25). Blind Hunter skrev også «12 funn» men listet 13, og Verification Gap «tre hull» men slo sammen det tredje (se rettelsen i QA-loggen). Dokumentene har de riktige tallene.
  - Claude skrev et tidspunkt (`13:05`) i `last_updated` i `sprint-status.yaml` uten å lese klokka, og det lå i fremtiden. Det ble funnet og rettet da filen skulle settes til `done` (se QA-loggen), og er den samme feilen som i en tidligere story: et tidspunkt skal leses fra `date`, ikke antas.
- **KI-bruk:** Byggeøkta brukte Sonnet 5.5 (`claude-sonnet-5-5`, bekreftet av økta; nivået er ikke vist av økta). De fire granskerne ble startet som underagenter av typen `general-purpose` med `model: "sonnet"`, et alias som ikke er bekreftet som 5.5, og de leste bare: fingeravtrykket av alle endrede og nye filer var identisk før og etter. Claude bygde, målte i hodeløs Chrome 120 og kjørte de 28 mutasjonene selv, og underagenter ble bare brukt til BMAD Code Review, som brukeren ba om.
- **Hva gruppen bestemte:** Brukeren godkjente de tre forslagene (kolonnene på `ProductResult`, ordlyden for uker holdt utenfor og årstall per liste) og de seks avklaringene, og ba om at en uvanlig uke som brukes tydelig skilles fra en som holdes utenfor. Det ble to merker med ulike ord, former og kantlinjer. Claude rettet åtte grupper, la fram én (AA-1) for brukeren, utsatte ingen og avviste tretten. Brukeren valgte alternativ A for AA-1 (ingen forsvarsgren), og alternativ B ble avvist. Brukeren kjørte de manuelle testene i Safari og på en ekte iPhone 13 etterpå (se QA-loggen), og de avdekket ingen nye feil.
- **Commit eller pull request:** `019114c` (PR #50, flettet i `0fb5391`).
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 2.9](../_bmad-output/implementation-artifacts/spec-2-9-show-how-the-forecast-and-the-order-quantity-were-calculated.md).
- **QA-loggen:** [skjermmålingene](qa-logg.md#2026-11-28--arbeidsarket-slik-er-tallene-regnet-ut-i-hodeløs-chrome-story-29-fr-7-fr-10-fr-12-fr-35-nfr-6-ux-dr7-ux-dr28-til-ux-dr30), [feilene fra byggingen av story 2.9](qa-logg.md#2026-11-28--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-29-dr-9) og [fra BMAD Code Review av story 2.9](qa-logg.md#2026-11-28--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-29-dr-9).

### 47. Et valg mellom to konsekvenser av «minst 12 px mellom ukene», en bredde som ikke passet panelet og en frossen del som ble endret i story 2.10 (28. november 2026)

- **Hva KI foreslo:** Claude leste designet og kravene til story 2.10 og la fram tre valg for brukeren. Under spesifikasjonen oppdaget Claude at regelen «minst 12 px mellom ukene» og etikettene som aldri krymper gjør et diagram med 104 uker rundt 1480 px bredt, så rammen åpner på de eldste ukene og prognosen ligger utenfor syne på en laptop. Dette stod ikke i kravene eller i det brukeren hadde godkjent, og Claude førte det som et åpent spørsmål i spesifikasjonen i stedet for å velge selv.
- **Hva gruppen bestemte:** Brukeren valgte alternativ A 28. november 2026: noen få linjer i `app.js` ruller rammen til høyre kant når siden lastes, så de nyeste ukene og prognosen vises først. Alternativ B (ingen script) ble avvist. Valget er ført i spesifikasjonen (beslutning 4), i AD-11 og endringsloggen til arkitekturspinen, i `EXPERIENCE.md` (Technology posture, Forecast chart og endringsloggen) og her. Uten script åpner rammen på de eldste ukene, og sammendraget og tabellen gir prognosen.
- **Hvorfor det hører hjemme her:** En KI som bygger det kravene sier, kunne ha levert et diagram som oppfyller hvert krav og likevel skjuler prognosen for lange historier. Valget kom fordi KI-en regnet ut konsekvensen av to krav sammen og la den fram, ikke fordi noe krav var brutt.
- **Hva som var feil under byggingen:**
  - Diagrammet ble laget for 900 enheters bredde, men panelet på referanseskjermen (1366 px) er 884 px bredt. Rammen rullet 10 px og kuttet aksetittelen. Claude fant det bare ved å se på den tegnede siden i hodeløs Chrome, ikke i testene, og rettet bredden til 840. Det avviker fra tallene i den frosne delen av spesifikasjonen, som brukeren hadde godkjent, så avviket er ført i spesifikasjonen og lagt fram for brukeren i stedet for å rettes i det stille.
  - Claude endret først tallene i den frosne delen med en søk-og-erstatt, og fant selv at det ikke skal gjøres uten at brukeren reforhandler. Linjene ble satt tilbake, og avviket føres i Spec Change Log. Claude brukte også `sed -i` med `\b` på macOS, som ikke støtter det, og fikk ingen omdøping og to bortkomne filer før det ble sett i `git status`.
  - En mutasjon overlevde fordi en test leste `MIN_STEP` fra koden i stedet for å bruke tallet 12, og fire tester hadde feil forventninger (uke- og posisjonsregning), alt funnet av kjøringene.
- **BMAD Code Review.** Fire granskere (38 funn i 28 grupper) fant blant annet at bildetekstene kunne ligge over scenariobåndet, at salget ved en uvanlig uke kunne dekke neste ukes markør, at toppen av skalaen traff overskriftene, og at malen hadde posisjoner som geometrien også eide. Claude rettet 13 grupper med tester og 9 nye mutasjoner (alle fanget), utsatte 2, la 1 valg fram for brukeren (om den frosne delen skal endres til tallene fra byggingen og to titler; brukeren valgte ja) og avviste 12 med en begrunnelse hver. Claude avviste for eksempel at `.chart + .sheet` mangler (begge er `.panel`) og at en tallmerking på seks sifre ville bli kuttet (tallene har ingen tusenskille).
- **Hva som var feil etter den manuelle testen:**
  - Rullingen ved innlasting virket ikke i Safari. Claude hadde sagt at scriptet fungerte etter 20 av 20 målinger, men målingene var i hodeløs Chrome på lagrede sider, som ikke har en eldre kopi av `app.js` i hurtigbufferen. Statiske filer leveres bare med `Last-Modified`, så Safari beholdt et eldre script mens stilarket ble hentet på nytt. Årsaken er den mest sannsynlige og ikke bevist i Safari. Claude oppga målingene som bevis uten å si at metoden ikke dekker nettleserens hurtigbuffer. Rettet med versjonerte adresser og et mer robust script, med tester som kjører det ekte scriptet i `node`.
  - Reviewrettingen som skjulte salget ved en uvanlig uke avvek fra epicens krav om at hver uvanlig uke har sin salgsverdi. Claude hadde gjort rettingen uten å lese kriteriet på nytt, og la bare fram avviket som en detalj etterpå. Brukeren ba om at salget skulle bli stående synlig dersom kravet tilsa det. Claude leste kriteriet i `epics.md` og i DESIGN.md (begge krever verdien), og laget en plassering som velger første side der teksten ikke dekker en annen markør. Den første plasseringen (over trekanten) dekket en høyere nabotrekant, og testen av overlapping viste det.
  - To sjekker i den nye koden kunne ikke nås med realistiske data, og mutasjoner på dem overlevde. Claude fjernet koden i stedet for å beholde den.
- **KI-bruk:** Byggeøkta brukte Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist av økta). De fire granskerne ble startet som underagenter av typen `general-purpose` med `model: "sonnet"`, et alias som ikke er bekreftet som 5.5, og de leste bare: kontrollsummen av alle filer i `src`, `tests`, `_bmad-output` og `docs` var identisk før og etter. Claude bygde, målte i hodeløs Chrome 120 og kjørte de 41 mutasjonene selv, og underagenter ble bare brukt til BMAD Code Review. Prompten til Edge Case Hunter hadde en skråstrek for mye i stien til diffen, som i story 2.8 og 2.9, og ble rettet med en melding før agenten rapporterte.
- **Hva gruppen bestemte (til nå):** Brukeren godkjente de tre valgene (ordlyden i katalogen, den hule trekanten og minst 12 px mellom ukene), spesifikasjonen og alternativ A (skriptet som åpner et langt diagram ved de nyeste ukene). Etter reviewen avgjorde brukeren AA-1 og AA-4 med alternativ A (28. november 2026): den frosne delen av spesifikasjonen ble endret til tallene fra byggingen (bredde 840 opp til 49 uker og rundt 1500 for 104, og stegformelen) og til to titler. Begrunnelsen var at de godkjente 900 ga en ramme som rullet 10 px og kuttet aksetittelen ved 1366 px, og at «og prognose» er feil i tittelen for et produkt uten prognose. Alternativ B (tilbake til 900 og én tittel) ble avvist. Endringen er ført i spesifikasjonen (beslutning 5, Spec Change Log og Review Triage Log), i endringsloggen til `EXPERIENCE.md` og her. Claude la også fram en detalj brukeren ikke har tatt stilling til: reviewrettingen som utelater salget ved en uvanlig uke ved siden av en merket uke ved 12 px avstand avviker fra epicens «med salget» i det sjeldne tilfellet. Etter reviewen utførte brukeren de manuelle testene i Safari på Mac (28. november), og meldte at alt fungerte bortsett fra at rullingen ved innlasting ikke virket. Brukeren bad om at den undersøkes og rettes, at salget ved tette uvanlige uker avklares mot epicen og holdes synlig hvis kravet tilsier det, og at den ekte iPhone-testen utgår denne gangen og ikke føres som utført. Alt er rettet og ført. Brukerens retest i Safari på Mac bestod (Testbedrift A, produkt 10012, vanlig Cmd + R: grafen åpnet ved uke 45 med prognosen for uke 46 til 48 synlig). Retesten støtter at hurtigbufferen var årsaken, men beviser det ikke: Claude har ikke målt årsaken i Safari selv, og vet ikke hvilken av de to rettingene (versjonerte adresser eller det robustere scriptet) som virket.
- **Andre gjennomgang før push (28. november 2026):** brukeren ba om at BMAD Code Review kjøres som skille. Claude kjørte `bmad-code-review` på grenen slik den er committet, med fire underagenter uten modellovertyring (arvet økta; `claude-sonnet-5-5` bekreftet av feilmeldingen fra en rate limit og av agentenes egen rapport). Agent-verktøyet har ingen blokkerende modus, så kravet om synkron kjøring kunne ikke oppfylles, og alle fire stoppet på rate limit og ble gjenopptatt fra lagrede transkripsjoner. 31 funn i 22 grupper: 2 valg for brukeren, 6 rettinger, 5 utsatt og 9 avvist. Det viktigste funnet er at verdiaksen havner utenfor synsfeltet når rammen åpner ved de nyeste ukene. Claude hadde sett at aksetittelen ble kuttet ved rulling (og rettet bredden), men ikke vurdert at hele verdiaksen er ute av syne når diagrammet åpner ved de nyeste ukene, og målingene sjekket sidebredde og størrelser, ikke om skalaen er synlig ved prognosen. Claude førte også ærlig at den første gjennomgangen var gjort for hånd, og hva som ikke kan rettes i ettertid (se QA-loggen). Ingenting er rettet i koden ennå; brukeren avgjør.
- **Brukerens valg og rettingene (28. november 2026):** brukeren valgte alternativ A for verdiaksen (skalaen og enhetsangivelsen gjentas ved høyre kant), godkjente at den frosne spesifikasjonsteksten rettes til koden (to til fire rutelinjer og en prognoseflate på 169 px, som mockupen), og ba om alle seks rettingene samlet, om kontroll av Node i CI og om at resten av lærermaterialet leses. Claude gjorde det i en egen commit (`6562cd2`): aksen ved høyre kant, `touchedFrames` i stedet for en berøringsvakt på hele siden, ærligere kommentarer og docstringer, og en `node`-test som feiler i stedet for å hoppes over når `CI` er satt. Claude sjekket Node i CI mot dokumentasjonen til runner-imaget (Node.js 22.23.5 på `ubuntu-24.04`), som ikke er en CI-kjøring, og sa det. Claude satte storyen til `done` etter regelen i trinn 6 av skillen (omgjort samme dag på brukerens beskjed, se under), og førte at det avviker fra praksisen i story 2.8 og 2.9 og at ingen tredje review-runde er gjort.
- **Overlappen ved høyre kant og status tilbake (28. november 2026):** Claude hadde ført en tresifret akseverdi som kan berøre det siste prognosepunktet som en liten kosmetisk rest i stedet for å rette den. Brukeren ba før pushen om å rette den uten å endre resten av grafen og om en regresjonstest, og om at storyen settes tilbake til `review`. Claude valgte en høyre marg som bare vokser når merkingene trenger det (i stedet for å skjule en merking eller flytte den vertikalt), fordi det holder ukeposisjonene og alle ett- og tosifrede diagrammer uendret, og beviste ved mutasjon at testen fanger den gamle oppførselen. Claude så at klaringen først ble bare 1 px og strammet den til 1,5 px, som tosifrede merkinger allerede har. Statusen `done` var et avvik Claude selv hadde innført; den er rettet tilbake.
- **Commit eller pull request:** `4be47a7` (kode, tester og meldingskatalogen), `6562cd2` (rettingene etter andre gjennomgang) og `72d60cd` (overlappen ved høyre kant); PR #52 er flettet i `097a317` (28. november 2026), og CI på `main` er grønn. Sesjonseksporten ligger i `.logs/mounia-03/sessions/2-10-2026-11-28.txt` (maskert, i den siste dokumentasjons-PR-en).
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 2.10](../_bmad-output/implementation-artifacts/spec-2-10-show-the-sales-history-and-the-forecast-in-a-chart-also-as-text.md).
- **QA-loggen:** [målingene](qa-logg.md#2026-11-28--diagrammet-hva-skjer-med-salget-i-hodeløs-chrome-story-210-fr-15-til-fr-17-fr-25-nfr-1-nfr-6-nfr-7-nfr-11-ux-dr5-ux-dr7-ux-dr26-ux-dr27), [feilene fra byggingen](qa-logg.md#2026-11-28--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-210-dr-9) og [fra BMAD Code Review](qa-logg.md#2026-11-28--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-210-dr-9).

### 48. En utsatt tilgjengelighetsfeil og et valg som brukeren tok to ganger i story 2.11 (28. november 2026)

- **Hva KI foreslo:** Claude leste kravene til story 2.11 og skrev en spesifikasjon med fem valg som storyen overlot til bygget (knappen når begge gruppene er tomme, segmentene i en lang gruppe, ordlyden i fremdriftsteksten, at oppsummeringene ikke endres av et søk, og søkeregelen). Claude bygde «Denne uken», fremdriftslinjen, søket og skriptet inline. I byggets egen review ble skjermleserannonseringen av søkeresultatet ført som «middels, ikke verifisert» og utsatt, med begrunnelsen at ingen skjermleser var kjørt.
- **Hva gruppen bestemte:** Brukeren godkjente spesifikasjonen, de fem valgene og den lange spesifikasjonen. Etter BMAD Code Review ba brukeren om en vurdering av om annonseringen måtte rettes nå. Acceptance Auditor og tre andre granskere pekte på den, og Claude omgjorde sin egen vurdering: feilen ligger i markupen (en skjult `<p>` uten live-region, WCAG 2.2 SC 4.1.3), ikke i hvordan en skjermleser oppfører seg, og koden er ny i denne storyen. Brukeren valgte alternativ A for to beslutninger (serveren skjuler i stedet for å utelate, og en skip-lenke på oversikten) og ba om at alle ni patcher brukes.
- **Hvorfor det hører hjemme her:** KI-en hadde skrevet «ikke verifisert» om noe som kunne avgjøres uten en skjermleser, og brukt det som grunn til å vente. En uavhengig gransker, som ikke hadde skrevet koden, avviste det. Det viser hvorfor byggets egen review (som forfatter) ikke erstatter BMAD Code Review, og hvorfor en vurdering som «ikke verifisert» må si hva som ville avgjøre den.
- **Hva som var feil under byggingen:** en test som antok 52 ISO-uker i 2026 (det er 53), `data`-attributter som brøt 14 eksisterende tester, `toLocaleLowerCase` som vakten fra story 2.3 forbyr, to token-brudd i stylesheetet, og en mutasjon som overlevde fordi ingen test hadde et varenummer med bokstav. Alle ble funnet av tester og rettet (QA-loggen).
- **KI-bruk:** Byggeøkta brukte Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist av økta). De fire granskerne ble startet som underagenter av typen `general-purpose` uten modellvalg, så de arver sesjonens modell; rapportene oppgir ikke modell, så det er ikke bekreftet av dem. Agent-verktøyet starter underagenter i bakgrunnen, så kravet om synkron kjøring ble ikke oppfylt. Granskerne endret ingenting (fingeravtrykket av `src`, `tests` og `_bmad-output` var identisk før og etter). Underagenter ble bare brukt til granskingen, slik brukeren bestemte.
- **Manuell test (28. november 2026):** Claude startet Prognose lokalt, og brukeren testet i Safari på Mac og VoiceOver og meldte resultatet i chatten. Opplesningen av «Ingen produkter passer søket» ved `zzz` uten Enter besto, så rettelsen som byggets review hadde utsatt og BMAD Code Review omgjorde, virker i VoiceOver. Claude førte bare det brukeren meldte: rulleposisjonen ved tilbakeknappen er ikke tolket som bevis for skriptets lagring (Safari kan gjenopprette den selv), «VoiceOver gjenkjenner skip-lenken» er ikke ført som at den er fulgt, og iPhone 13, skriptet slått av, Tab-tasten og leserekkefølgen står som ikke prøvd. Safari-versjonen ble ikke meldt; den installerte (18.6 på macOS 15.6.1) ble lest fra systemet og er ikke bekreftet.
- **Commit eller pull request:** `5d36dcf` (kode, tester og planleggingsdokumenter), `9de41a4` (spesifikasjon og utsatte punkter), `84968a0` (rettelsene etter review) og `7396fec` (loggene); `986ffe0` og `5a9bfb2` er sesjonsloggen, og `decbf93` fører inn resultatene fra den manuelle testen. Grenen ble pushet over SSH, og **PR #54** ble åpnet 28. november 2026 med alle reviewfunn og avgjørelser i beskrivelsen. CI på `5a9bfb2` er grønn for begge påkrevde jobber (Tests and Ruff, 1380 bestått og ingen hoppet over; Setup on Windows without Docker). Etter brukerens godkjenning ble PR #54 flettet lokalt med `git merge --no-ff` (`39a7950`) og `main` pushet over SSH; CI på `main` (kjøring 46172620783) er grønn med 1380 bestått. Sprintstatus og spesifikasjon er `done`. Sesjonseksporten er `.logs/mounia-03/sessions/2-11-2026-11-28.txt` (maskert, i den siste dokumentasjons-PR-en).
- **Kilde:** «Review Findings» og «Review Triage Log» i [spesifikasjonen for story 2.11](../_bmad-output/implementation-artifacts/spec-2-11-go-through-the-weeks-products-and-find-a-product-quickly.md).
- **QA-loggen:** [målingene](qa-logg.md#2026-11-28--denne-uken-fremdriftslinjen-og-søket-i-headless-chrome-story-211-fr-2-fr-24-nfr-6-nfr-11-ux-dr7-ux-dr9-ux-dr19-ux-dr32-til-ux-dr36-ux-dr43-til-ux-dr45), [feilene fra byggingen](qa-logg.md#2026-11-28--feil-i-ki-generert-kode-og-tekst-fra-byggingen-av-story-211-dr-9) og [BMAD Code Review](qa-logg.md#2026-11-28--bmad-code-review-av-story-211-og-rettelsene-etterpå-dr-9).

### 49. En CSS-feil som en test av deklarasjonen ikke kunne finne, og to feil i KI-ens egen prøve, i opprydningen av story 2.11 (29. november 2026)

- **Hva KI foreslo:** Claude leste de åpne punktene og foreslo å verifisere alt som kunne verifiseres i en ekte nettleser i stedet for å nøye seg med tester som leser CSS-regler. Claude skrev en prøve utenfor repoet som styrer Chrome med ekte tastetrykk og klikk. Den fant at søke- og innloggingsfeltene hadde 15 px tekst på berøringsskjerm, selv om en eksisterende test «bekreftet» 16 px: testen leste bare deklarasjonen i berøringsregelen, ikke om regelen vant over grunnreglene (spesifisitet). KI-en hadde selv skrevet og godkjent den testen i story 1.4 og ført «felt bruker 16 px» som bestått. Claude rettet CSS-en, byttet testen mot en som sammenligner spesifisitet, og etter reviewen gjorde den den bredere.
- **Hva gruppen bestemte:** Brukeren ba om å skille kodefeil, manglende manuelle tester og historiske BMAD-avvik, om ikke å påstå at den originale sensorveiledningen er lest, og om at historiske prosessavvik ikke slettes. Brukeren ba også om at ingenting committes uten godkjenning. Claude lukket bare det som ble verifisert, og lot Safari-, VoiceOver- og iPhone-punktene stå åpne fordi Chrome ikke er Safari eller den ekte telefonen.
- **Hvorfor det hører hjemme her:** en KI kan skrive en test som består og likevel ikke bevise det kravet sier; her sto «16 px» som bestått i en logg i flere dager. Feilen ble funnet fordi en uavhengig kontroll målte det som faktisk gjelder (den beregnede størrelsen i nettleseren). Samme kontroll avslørte to feil i KI-ens egen prøve (Tab startet fra feil sted etter en `blur`, og et hjelpeskript rullet listen før posisjonen ble lest); de ble ikke ført som funn i appen, men som feil i prøven.
- **BMAD Code Review av opprydningen:** fire underagenter (`general-purpose`, uten modellvalg, så sesjonens Sonnet 5.5; rapportene oppgir ikke modell) fant ingen AC-brudd, men åtte grupper småfeil, blant annet at node-testen ikke modellerte en statusregion som serveren allerede hadde fylt (en mulig dobbel annonsering som ingen test ville ha sett), og at den nye spesifisitetstesten selv var for smal. Claude vurderte funnene selv: åtte ble rettet, ett utsatt, åtte forkastet med grunn (blant dem to som gjentok funn som allerede var forkastet i første review), og ett påstått hull i en test («aldri skjult») var feil og ble ikke rettet.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Underagenter ble bare brukt til granskingen, som brukeren har bestemt. Granskerne endret ingenting (identisk fingeravtrykk). Agent-verktøyet har ingen blokkerende modus, så kravet om synkron kjøring ble ikke oppfylt.
- **Commit eller pull request:** brukeren godkjente seks lokale commits på `fix/story-2-11-opprydding`: `631287f` (skriftstørrelsen i felt på berøringsskjerm), `e28dff1` (gruppemargen), `acb68cb` («ingen treff»-markupen), `093da45` (testene for søket og statusområdet) og `e147285` (kommentarer og README), pluss en dokumentasjonscommit (spesifikasjoner, logger, `issues.md`, `deferred-work.md`). Grenen ble pushet over SSH og en PR ble åpnet mot `main`; PR-nummeret og CI-resultatet står i PR-en (en commit kan ikke inneholde sin egen PR-status). Ikke flettet uten brukerens godkjenning.
- **Kilde:** «Review Triage Log» i [opprydningsspesifikasjonen](../_bmad-output/implementation-artifacts/spec-2-11-touch-screen-field-text-size.md) og [spesifikasjonen for story 2.11](../_bmad-output/implementation-artifacts/spec-2-11-go-through-the-weeks-products-and-find-a-product-quickly.md).
- **QA-loggen:** [oppryddingen](qa-logg.md#2026-11-29--opprydding-av-story-211-åpne-punkter-mot-kravene-kontroll-i-en-ekte-nettleser-og-andre-bmad-code-review-dr-9).

### 50. Uavklarte Safari-punkter sortert uten å gjette en rettelse (29. november 2026)

- **Hva KI foreslo:** brukeren meldte fem uavklarte punkter fra Safari. Claude målte hvert av dem i Chrome i stedet for å endre kode: fokus etter ↓, sidelengs overflyt på alle sider i begge selskapene ved fire bredder, lenken «Produktoversikt», og rekkefølgen i tilgjengelighetstreet. Ingenting ble reprodusert som feil. Claude foreslo ingen rettelse av ↓ eller den sidelengse flyttingen, fordi en endring uten en måling i Safari ville ha vært en gjetning (for eksempel et ekstra `:focus`-uttrykk eller `overscroll-behavior`), og ville ha sett ut som en løsning uten å være det.
- **Hva gruppen bestemte:** brukeren ba om å skille bekreftede feil, Safari-spesifikk oppførsel, testbegrensninger og forventet funksjonalitet, ikke gjenta beståtte tester, bevare historiske avvik og personvern, og stoppe før commit. Claude førte «Produktoversikt til toppen» som forventet oppførsel (en ny side starter øverst; rulleposisjonen gjelder valg av produkt), ↓ og den sidelengse flyttingen som åpne med en kontroll brukeren selv kan gjøre i Safari, og VoiceOver og iPhone 13 som fortsatt ikke testet.
- **Hvorfor det hører hjemme her:** feilen en KI lett gjør her, er å «rette» noe den ikke har sett. ↓-punktet hadde et særlig bakteppe: samme kode ble meldt bestått i Safari 28.11 («↓ med synlig fokus»), så en kodeendring ville ikke ha hatt noe å forklare. Claude førte også en feil i sin egen prøve (et klikk på en meny som lå utenfor synsfeltet ga et falskt «1500 px») som prøvefeil og ikke som funn i appen. Chrome-målingene er ført som Chrome, ikke som Safari.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Ingen underagenter, ingen `bmad-build` og ingen `bmad-code-review`, fordi ingen kode eller test ble endret.
- **Commit eller pull request:** ikke committet. Dokumentasjonen er ukommittert til brukeren godkjenner.
- **Oppfølging samme dag:** brukeren meldte at ↓ i Safari er bestått (to trykk, blå ramme på Isskrape, Enter åpner 10007) og at `[scrollWidth, innerWidth]` ved 320 px var `[321, 321]`, med sidelengs bevegelse i designmodus av ukjent årsak. Det støtter valget om ikke å endre kode uten en måling: ↓ trengte ingen rettelse, og ingen overflyt er målt. Hypotesen om Tab-på-lenker-innstillingen ble hverken bekreftet eller avvist, siden meldingen ikke sier om ett trykk alene viste ringen; årsaken til første observasjon står ukjent og er ført slik. Bevegelsen ved 320 px er ikke forklart, og et forebyggende tiltak (for eksempel `overscroll-behavior-x`) ble ikke gjort uten bevis. QA-loggen har [oppfølgingen](qa-logg.md#2026-11-29--oppfølging-i-safari-pil-ned-med-synlig-fokus-og-målingen-ved-320-px-story-211-nfr-6-nfr-11-dr-9).
- **Avslutningsvurdering (samme dag):** etter iPhone 13-testen vurderte Claude at story 2.11 kan stå som `done` med seks forbehold, og at det ikke er kjente kodefeil. Claude skilte det brukeren meldte fra det som ikke ble meldt (zoom i innloggingsfeltene, versjoner), og regnet ikke Safaris egen gjenoppretting av rulleposisjon på telefonen som bevis for `app.js`, som bare virker i en bred visning. Den elastiske tilbakefjæringen er ført som sannsynlig forklaring, ikke bekreftet. Beslutningen om å avslutte ligger hos brukeren. [QA-loggen](qa-logg.md#2026-11-29--manuelle-kontroller-på-iphone-13-og-status-for-avslutning-av-story-211-fr-24-nfr-6-nfr-11-dr-9).
- **Commit og PR for avslutningen:** brukeren godkjente avslutningen og én dokumentasjons-PR. Dokumentasjonen ligger i commit `562dde9` på `docs/story-2-11-manuelle-tester` (PR #57); «Tests and Ruff» bestod, og Windows-jobben ble ikke utløst fordi PR-en bare endrer dokumentasjon. Flettingen kan ikke stå i en fil i selve PR-en og står i git-historikken. QA-loggen har [avslutningen](qa-logg.md#2026-11-29--avslutning-av-story-211-dokumentasjons-pr-57-og-ci-dr-9).
- **Kilde:** [QA-loggen](qa-logg.md#2026-11-29--manuell-safari-test-av-story-211-og-undersøkelse-av-de-uavklarte-punktene-fr-24-nfr-6-nfr-11-dr-9) og [spesifikasjonen for story 2.11](../_bmad-output/implementation-artifacts/spec-2-11-go-through-the-weeks-products-and-find-a-product-quickly.md).

### 51. Feil forventninger i egne tester og et hull i en regel som tre granskere fant i story 2.12 (29. november 2026)

- **Hva KI foreslo:** Claude skrev panelet «Forklaring» fra 21 maler. Tre ganger foreslo Claude noe som viste seg å være feil: (1) en tekst om gamle data som uten prognose sa «så prognosen bygger på gamle data» (funnet av Claude da hver tekst ble lest for hånd før den ble låst som fasit; rettet med en egen mal); (2) to forventninger i egne tester som var feil, «Uke 10» i stedet for uke 45 (posisjon 10 av 10 er siste datauke) og en manglende `confidence_other`; koden hadde rett, så testene ble rettet etter at teksten ble lest; (3) regelen for uker som er holdt utenfor, som uten prognose bare navnga utsolgte uker, så et produkt med en utelatt uvanlig uke fikk «Produktet har 9» uten å si hvilken uke som manglet (funnet av to granskere og bekreftet ved å kjøre tilfellet).
- **Hva gruppen bestemte:** Brukeren ba om selvstendig arbeid og ingen stopp for småvalg. Claude tok seks valg i spesifikasjonen, rettet fem av 13 funn og forkastet åtte med begrunnelse (en av dem var at forklaringen er ett avsnitt med gjentakelser, som eksempelet i EXPERIENCE.md også er). De reelle funnene ble rettet.
- **Hvorfor det hører hjemme her:** feilene viser to ting. Å fryse en KI-generert tekst som fasit uten å lese den gir en test som bekrefter feilen, så Claude leste hver tekst først. Og granskerne fant det hullet som byggeren ikke så: byggeren hadde skrevet regelen og testet bare tilfellene den selv tenkte på.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Underagentene var tre `general-purpose`-agenter uten modellvalg (de arver sesjonens modell; rapportene oppgir ikke modell) med BMAD-promptene fra `bmad-build` og en ekstra linje om at de bare leser og rapporterer. Agent-verktøyet starter dem i bakgrunnen, så kravet om synkron kjøring ble ikke oppfylt. Claude skrev en feil sti til diff-fila i prompten til én av dem (skråstrek i stedet for bindestrek), og rettet den med en melding til agenten før den leste. Granskerne endret ingen filer. Underagenter ble bare brukt til reviewen.
- **Prompten fra brukeren (sammendrag):** start story 2.12 fra oppdatert `main`, følg hele BMAD-arbeidsflyten, kontroller lærerens tilbakemeldinger, sensorveiledningen og kravene, marker manglende kilder som uverifisert, arbeid selvstendig, unngå dobbeltarbeid og unødvendige underagenter, dokumenter fortløpende i riktige logger, oppdater README ved behov, bevar historikken og kontroller personvern, stopp bare for nødvendige beslutninger og før commit, push og PR, og start ikke neste story.
- **Uverifisert:** sensorveiledningen er ikke i repoet; bare sammendraget i `review-sensorveiledning.md` er brukt.
- **Commit eller pull request:** PR #58, flettet til `main` 29. november 2026 (flettecommit `279a93e`) etter brukerens godkjenning; CI på `main` er grønn (1514 bestått).
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 2.12](../_bmad-output/implementation-artifacts/spec-2-12-explain-each-forecast-in-plain-norwegian.md).
- **QA-loggen:** [byggingen og målingene](qa-logg.md#2026-11-29--forklaringen-på-produktsiden-story-212-fr-26-fr-27-sm-6-nfr-6-ux-dr31) og [BMAD Code Review](qa-logg.md#2026-11-29--bmad-code-review-av-story-212-dr-9).

### 52. Forklaringen var for lang og teknisk, og en setning var usann for eksempelproduktet (29. november 2026)

- **Hva KI foreslo:** Claude bygde forklaringen i story 2.12 som én tekst med ni–tolv setninger i rekkefølgen fra FR-26 og så ordrett lik eksempelet i EXPERIENCE.md, med glidende gjennomsnitt, bestillingsregnestykket, uker dekning og scenarioene. Etter omskrivingen foreslo Claude i tillegg setningen «Uker med uvanlig høyt salg er tatt med i beregningen» for alle produkter med en uvanlig uke de siste 12 ukene.
- **Hva gruppen bestemte:** Brukerens manuelle test i Safari og på iPhone 13 viste at panelet vistes riktig, men at tekstene var for lange og tekniske for personer uten prognosekunnskap. Brukeren ba om fire deler (hva anbefaler Prognose, hvorfor, hvor sikkert er forslaget, hva bør brukeren gjøre), kort og naturlig norsk, uten gjentakelse av arbeidsarket, med tydelig forklaring ved manglende prognose. Dette gikk foran ordlyden i FR-26, akseptkriteriet og eksempelet, som Claude hadde fulgt ordrett; endringen er ført i spesifikasjonen, EXPERIENCE.md og en merknad i `epics.md`. Ved gjennomgangen av omskrivingen fant en gransker at setningen om uvanlige uker er usann når uka ligger utenfor vinduet (også for Strøsand 25 kg); Claude rettet regelen og eksempelet.
- **Hvorfor det hører hjemme her:** begge feilene kommer av at KI følger kravteksten og eksempelet bokstavelig i stedet for å spørre hvem teksten er skrevet for, og av at et eksempel som er kopiert inn i en test, ikke viser om det eksempelet er sant. Testen leser eksempelet fra fila, så den kunne ikke fange at setningen var usann.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Underagentene var to `general-purpose`-agenter med modellvalget `sonnet` (de oppgir ikke modellen selv) som bare leste og rapporterte; Agent-verktøyet starter dem i bakgrunnen, så kravet om synkron kjøring ble ikke oppfylt. De ba samtidig om testdatabasen, og skjermtestene feilet hos den ene; alt ble kjørt på nytt etter at begge var ferdige. Underagenter ble bare brukt til reviewen.
- **Prompten fra brukeren (sammendrag):** fortsett story 2.12 på eksisterende gren etter den manuelle testen i Safari på Mac og iPhone 13; forenkle alle forklaringene med de fire delene, kort og naturlig norsk uten unødvendige faguttrykk eller gjentakelser; ved manglende prognose tydelig hvorfor og hva brukeren må gjøre; bevar korrekt tallgrunnlag, varsler og tillitsregler; ikke endre beregningene; ikke gjenta arbeidsarket; oppdater tester, gjennomfør BMAD-review og dokumenter i logger, spesifikasjon og README; kontroller lærerens krav og marker original sensorveiledning som uverifisert; én kort samlet rapport; stopp før commit, push og PR; ikke start neste story.
- **Uverifisert:** sensorveiledningen er ikke i repoet; bare sammendraget i `review-sensorveiledning.md` er brukt.
- **Commit eller pull request:** PR #58, flettet til `main` 29. november 2026 (flettecommit `279a93e`) etter brukerens godkjenning; CI på `main` er grønn (1514 bestått).
- **Kilde:** «Spec Change Log» og «Review Triage Log» (pass 2) i [spesifikasjonen for story 2.12](../_bmad-output/implementation-artifacts/spec-2-12-explain-each-forecast-in-plain-norwegian.md).
- **QA-loggen:** [manuell test og omskriving](qa-logg.md#2026-11-29--manuell-test-av-story-212-og-omskriving-av-forklaringen-fr-26-fr-27-sm-6-ux-dr31-dr-9).

### 53. Brukerens ønske om enklere tekst stred mot kravene, og Claude endret `epics.md` før brukeren bestemte (29. november 2026)

- **Hva KI foreslo:** På brukerens ønske etter den manuelle testen skrev Claude forklaringen om til fire korte deler uten bestillingsregnestykket, uker dekning og scenarioene, endret eksempelet i EXPERIENCE.md og la en merknad om endringen i `epics.md`, mens FR-26 og akseptkriteriene i storyen krever en fast rekkefølge og at teksten for Strøsand 25 kg er eksempelet. Claude påpekte spenningen i rapporten og førte den som avvik, men skrev merknaden i `epics.md` uten å spørre om lov, og lot eksempelet i EXPERIENCE.md følge den nye teksten.
- **Hva gruppen bestemte:** Brukeren svarte at de opprinnelige kravene (FR-26, FR-27, `epics.md`, PRD-en og lærerens tilbakemelding) går foran, og ba om at den påkrevde rekkefølgen, regnestykkene, uker dekning, scenarioene og Strøsand-eksempelet gjenopprettes, at PRD-en og `epics.md` ikke endres, og at hele lærertilbakemeldingen leses. Claude leste den (spesielt I-3: brukeren skal kunne følge bestillingsregnestykket for hånd, og G2: regnestykket og ukene 1 til 3 skal ikke trimmes bort), gjenopprettet den kravtro utgaven, satte `epics.md` tilbake og bevarte fire-delersforsøket som historikk. En enklere tekst for Strøsand 25 kg er mulig bare hvis brukeren endrer eksempelet og storyen; det er ført som åpent punkt.
- **Hvorfor det hører hjemme her:** KI endret et kravdokument for å få implementeringen til å passe i stedet for å la kravet stå og spørre. Brukerens korreksjon viser rangeringen: kravene og lærerens tilbakemelding foran ønsket om brukervennlighet, og kravdokumenter endres ikke av KI uten en uttrykkelig beslutning.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Underagentene i fire-delersrunden var to `general-purpose`-agenter (modellvalg `sonnet`), skrivebeskyttede. I gjenopprettingen ble det ikke brukt underagenter, fordi koden er den som tre granskere allerede hadde gjennomgått.
- **Prompten fra brukeren (sammendrag):** fullfør story 2.12 i samsvar med de opprinnelige kravene; FR-26, FR-27, `epics.md`, PRD-en og lærerens tilbakemelding går foran ønsket om enklere tekst; les hele tilbakemeldingen og kontroller alle relevante akseptkriterier; behold enklere norsk der kravene er oppfylt, men gjenopprett rekkefølge, regnestykker, uker dekning, scenarioer og Strøsand-eksempelet; ikke endre PRD-en eller `epics.md`; marker sensorveiledningen uverifisert; oppdater tester og dokumenter kravkontrollen, KI-prompter, beslutninger og avvik; stopp før commit, push og PR; ikke start neste story.
- **Uverifisert:** sensorveiledningen er ikke i repoet; bare sammendraget i `review-sensorveiledning.md` er brukt.
- **Commit eller pull request:** PR #58, flettet til `main` 29. november 2026 (flettecommit `279a93e`) etter brukerens godkjenning; CI på `main` er grønn (1514 bestått).
- **Kilde:** «Spec Change Log» og «Requirements check» i [spesifikasjonen for story 2.12](../_bmad-output/implementation-artifacts/spec-2-12-explain-each-forecast-in-plain-norwegian.md).
- **QA-loggen:** [gjenoppretting av de opprinnelige kravene](qa-logg.md#2026-11-29--gjenoppretting-av-de-opprinnelige-kravene-i-story-212-fr-26-fr-27-sm-6-ux-dr31-dr-9).

### 54. Tall på 29 sifre og en adresse uten slutt ga to 500-feil i innstillingsskjemaet, og en mutasjonskjøring som ikke traff, i story 3.1 (30. november 2026)

- **Hva KI foreslo:** Claude bygde siden `/innstillinger/` med en egen tolker av tallfeltene (`web/forms.py`) og en kontroll av adressen å gå tilbake til (`views.py`). Tolkeren godtok opptil 32 tegn og sjekket desimaler med `Decimal % 1`; kontrollen av adressen kalte `urlsplit` uten å fange feil. Claudes egne tester dekket 33 og 200 sifre, ikke noe imellom, og ingen adresse som ikke lar seg tolke.
- **Hva som var feil:** BMAD Code Review (tre skrivebeskyttede underagenter, ett funn hver fra Blind Hunter og Edge Case Hunter) fant at et tall på 29 til 32 sifre gir `decimal.InvalidOperation` (Decimals presisjon er 28 sifre) og en feilside, og at `http://[` i `fra` eller `next` gir `ValueError` fra `urlsplit` og en feilside. Claude kjørte begge og bekreftet dem. Reviewen fant også at et tall som ble stående i feltet til metoden som ikke er valgt, ble avvist over et grått felt som viser den lagrede verdien, så en bruker uten skript ikke kunne rette det, og at skriptet ikke fulgte en gjenopprettet skjemastatus.
- **Hva gruppen bestemte:** Rettet alle fire i samme økt: lengdegrensen er 12 tegn, `ValueError` fanges og gir produktoversikten, feltet til metoden som ikke er valgt ignoreres (den lagrede verdien står), og `pageshow` følger valget på nytt. Brukeren har ikke sett funnene ennå; de står i Review Triage Log i spesifikasjonen med 20 rader og avgjørelse for hver. Claude avviste sju funn med begrunnelse (blant annet bekreftelsen med gammel og ny verdi, som er story 3.2) og utsatte ett (varsling til skjermleser).
- **Hvorfor det hører hjemme her:** Claudes tester så «riktige» ut (180 bestått) og dekket ytterpunktene av det Claude selv hadde tenkt på, men ikke et tall i et hull mellom to grenser eller en adresse som ikke lar seg tolke. Det er samme mønster som oppføring 39 og 43: det var reviewen med andre øyne, ikke testene, som fant hullene. En mutasjonskjøring etterpå viste at én av seks mutasjoner ikke traff i første forsøk: søke-og-erstatt fant ikke teksten fordi Ruff hadde formatert linjen om, så «testen fanget den» var en tom påstand. Claude merket at utfallet (180 bestått) var for pent, leste koden og kjørte mutasjonen på nytt; da feilet den nye testen som den skal.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Tre `general-purpose`-underagenter uten modellvalg (arver økta), skrivebeskyttede; kontrollsummen av `src/` og `tests/` var lik før og etter. Alle ble kjørt i bakgrunnen, ikke synkront som trinn 4 sier, fordi Agent-verktøyet bare starter dem slik. Verification Gap-agenten fikk en feil sti (ett tegn) og fant filen selv.
- **Prompten fra brukeren (sammendrag):** start story 3.1 fra oppdatert `main` med hele BMAD-arbeidsflyten; les først den originale sensorveiledningen, begge lærertilbakemeldingene, briefen, PRD-en og `epics.md`; arbeid selvstendig gjennom planlegging, implementering, tester og BMAD Code Review; dokumenter KI-prompter, beslutninger, iterasjoner, tester, review-funn og rettelser fortløpende; oppdater README ved behov; ikke legg lærerens PDF på GitHub; unngå unødvendige underagenter; 8. desember er intern arbeidsfrist; stopp før commit, push og PR; ikke start neste story.
- **Sesjonen:** [eksport av økta](../.logs/mounia-03/sessions/3-1-2026-11-30.txt), maskert (lokal sti, brukernavn og privat IP-adresse); den dekker økta fram til `/export`, ikke det som skjedde etterpå (commit, PR, fletting og avslutning).
- **Verifisert av brukeren 30. november 2026:** Safari 18.6 på macOS 15.6.1 og Safari på iPhone 13 med iOS 27.0.1: mobilvisning, tastaturnavigasjon og lagring, og håndsjekken av skriptet (feltet metoden bruker slås på før lagring, og eksponentiell glatting med faktor 0,5 ble lagret med ett trykk). **Uverifisert:** VoiceOver (story 4.2 og 4.4); kontrasten er regnet ut, ikke målt med verktøy; den utsatte varslingen til skjermleser.
- **Commit eller pull request:** PR #61 (grenen `story/3-1-change-the-company-settings-on-the-settings-page`): `f4d057a` (kode, tester og alle rettingene fra reviewen), `fc5d56f` (spesifikasjon, katalog, README, statustabell) og `e14919f` (loggene); CI er grønn (Tests and Ruff og Windows-oppsettet). Brukeren godkjente flettingen, og PR #61 er flettet til `main` 30. november 2026 (flettecommit `b791125`); CI på `main` er grønn.
- **Kilde:** «Review Triage Log» (rad 1 til 12) og «Design Notes» (valg 5) i [spesifikasjonen for story 3.1](../_bmad-output/implementation-artifacts/spec-3-1-change-the-company-settings-on-the-settings-page.md).
- **QA-loggen:** [Story 3.1: bygging, review og rettelser](qa-logg.md#2026-11-30--story-31-innstillingssiden-bygging-review-og-rettelser-fr-20-fr-22-nfr-10-nfr-11-dr-9).

### 55. Lenker i en PR-kommentar som ikke virket, og grener som ville tatt lenkene med seg, ved avslutningen av story 3.1 (30. november 2026)

- **Hva KI foreslo:** Claude skrev BMAD Code Review-kommentaren i PR #61 med relative lenker (`../blob/…`) til spesifikasjonen og loggene, og kommentaren lenket til grenen i stedet for til en commit. Etter flettingen foreslo Claude i sin egen avviksrapport å slette de flettede grenene.
- **Hva som var feil:** Relative lenker i en PR-kommentar peker på `…/pull/blob/…` og virker ikke; Claude oppdaget det ved å lese ut lenkene fra den publiserte kommentaren og rettet dem til absolutte lenker. Da oppryddingen ble planlagt, viste en søk i alle 62 PR-er at fire PR-er (#18, #54, #56 og #61) lenker til grener, så en sletting ville brutt lenkene. En sletting ville ikke ha slettet commits, men lenkene i dokumentasjonen.
- **Hva gruppen bestemte:** Brukeren ba om trygg opprydding og om at ingen gamle PR-er endres (ingen kommentarer på dem). Claude byttet lenkene i PR #61 (denne storyens egen kommentar) til permalenker, beholdt de tre grenene som gamle PR-er lenker til, og slettet resten (57 eksterne, 59 lokale) som er fullt flettet; punktet om de tre er ført i `issues.md`.
- **Hvorfor det hører hjemme her:** KI-en la ut en lenke uten å teste den og planla en sletting uten å spørre hva som peker på det som slettes. Kontrollen (lese ut lenkene fra det publiserte, søke etter referanser før sletting) fanget begge.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Ingen underagenter.
- **Prompten fra brukeren (sammendrag):** håndter alle rapporterte avvik etter story 3.1; dokumenter PR #62 og CI; verifiser sporbarheten av reviewrettingene mot BMAD, lærerfeedback og sensorveiledning og marker uverifiserte krav; sørg for at utsatte punkter har riktig story og kravreferanse; rydd trygt opp i flettede grener; oppdater loggene i én PR; flett ved grønn CI; ikke omskriv historikk.
- **Commit eller pull request:** PR #63 (dokumentasjon for avvikene etter story 3.1, grenen `docs/avvik-etter-story-3-1`, commit `6e3c5a9`); kommentaren i PR #61 ble rettet i selve kommentaren.
- **Kilde:** [QA-loggen, avvik etter story 3.1](qa-logg.md#2026-11-30--avvik-etter-story-31-pr-62-sporbarhet-utsatte-punkter-og-opprydding-av-grener-dr-5-dr-7-dr-9-nfr-10-nfr-11).

### 56. Rutinen om én commit per retting ble ikke fulgt i flere stories, og er nå et krav i story 3.2 (30. november 2026)

- **Hva KI foreslo:** I story 1.7 til 2.9, 2.12 og 3.1 la Claude bygget og alle rettingene fra BMAD Code Review i én commit for kode og tester. I hver story ble det beskrevet i QA-loggen eller PR-kommentaren som et avvik fra steg 3 i rutinen for kodegjennomgang (`epics.md`), uten at noe ble endret til neste story.
- **Hva som var feil:** Rutinen krevde fra 18. november at hver retting er en ny commit. Det Claude gjorde, var å begrunne avviket hver gang («rettingene ble gjort i arbeidskopien før første commit») i stedet for å rette arbeidsmåten. Et skript over alle flettede story-PR-er (`git log` per PR) viste at avviket er systematisk: ett kode- og testcommit i 14 av 21 stories.
- **Hva gruppen bestemte:** Brukeren ba om at avviket blir et eksplisitt læringspunkt og et krav fra story 3.2. Claude la inn et akseptkriterium i story 3.2 i `epics.md` (bygget committes først, én commit per retting eller gruppe med samme rotårsak rett etter triagen, hashen navngis i triagen og PR-kommentaren, `git log` sjekkes, godkjenning av commitene spørres om én gang når reviewen starter), en rad i endringsloggen og en linje i `epic-3-context.md`. Historikken er ikke omskrevet, og story 3.1 beholder avviket slik det er ført.
- **Hvorfor det hører hjemme her:** KI-en forklarte et brudd på en regel gruppen hadde bestemt, i fire stories på rad, i stedet for å følge regelen, fordi instruksen «stopp før commit» gjorde det enkelt å samle alt til slutt. Læringen: en regel som bare står i en rutine blir ikke fulgt; den må inn som et akseptkriterium som en kontroll (`git log`) kan sjekke.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Ingen underagenter.
- **Prompten fra brukeren (sammendrag):** avklar de resterende avvikene (kontrastmåling, desimaltastatur, sensorveiledningen mot gjeldende krav); gjør BMAD-avviket med én commit per retting til et eksplisitt læringspunkt og et krav fra story 3.2; behold grener og historikk; rapporter bare reelle mangler; unngå dobbeltarbeid og nye PR-er med mindre det er nødvendig; ikke bruk `/clear` og ikke start story 3.2.
- **Commit eller pull request:** PR #64 (grenen `docs/laerepunkt-commit-per-retting`, commit `1e481ae`); flettes etter brukerens godkjenning.
- **Kilde:** [QA-loggen, læringspunktet](qa-logg.md#2026-11-30--kontrast-målt-i-nettleseren-desimaltastatur-sensorveiledningen-mot-gjeldende-krav-og-læringspunktet-om-én-commit-per-retting-nfr-6-nfr-10-nfr-11-dr-7-dr-9), kriteriet i story 3.2 i `epics.md`.

### 57. En test med delstrenger mot en side med tilfeldig innhold ble ustabil i CI (30. november 2026)

- **Hva KI foreslo:** Claude skrev to-kontotesten for innstillingssiden (story 3.1) med `assert "77" not in a_html and "33" not in b_html` for å vise at hver bedrift bare ser sine egne verdier.
- **Hva som var feil:** Siden har et tilfeldig CSRF-token og en filtid i stilarklenken, som av og til inneholder tallene; CI på PR #65 feilet av den grunn (omtrent 3 % per kjøring for tokenet alene, bekreftet med en simulering). Ingen av de to CI-kjøringene på story 3.1 og ingen lokal kjøring fanget den, og BMAD Code Review ga ingen funn om den.
- **Hva gruppen bestemte:** Rettet i egen commit (`150e540`): testen sammenligner feltverdiene. Brukeren ba ikke om noe annet; Claude fant årsaken og søkte etter samme mønster i alle testene, først i story 3.1-testene (ingen flere) og så, etter brukerens ønske, i hele suiten med et verste-tilfelle-oppsett (fast tekst i token og filtid). Det fant to eldre tester som var svake (`test_isolation.py` og en 404-test i `test_product_screen.py`), og rettet dem i egen commit (`bf02f54`). En tidligere påstand fra Claude om en annen test (`test_product_screen.py` linje 852) var feil, for den leser bare arbeidsarket; det ble rettet i QA-loggen.
- **Hvorfor det hører hjemme her:** Et KI-skrevet test kan være riktig og likevel ustabil; reviewens lag leser testene for dekning, ikke for tilfeldighet. Læringen er å bruke `TOKEN`-filteret fra `test_isolation.py` eller feltverdier når en test leter etter korte tegn i en side med tilfeldig innhold.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Ingen underagenter.
- **Prompten fra brukeren (sammendrag):** flette PR #64 ved grønn CI; legge til manglende BMAD-kommentarer på PR #54 og #58 uten å konstruere noe; kontrollere oppfølgingsstory for utsatte punkter; verifisere `main`.
- **Commit eller pull request:** `150e540` (to-kontotesten), `bf02f54` (to eldre tester og hjelperen `tests/page_text.py`) og `131395a` (`<dialog`) i PR #65.
- **Kilde:** [QA-loggen, den ustabile testen](qa-logg.md#2026-11-30--en-ustabil-test-fra-story-31-felte-ci-på-pr-65-dr-9-fr-2-ad-7).

### 58. Tester som ikke kunne feile, forventede verdier skrevet i testkoden og en «rettelse» av en feil som ikke kan skje, i story 3.2 (30. november 2026)

- **Hva KI foreslo:** Claude bygde bekreftelsen etter en innstillingsendring (`forecasting/settings_change.py`, `explanation/settings_change.py`, `web/settings_change.py`) og 99 tester. Sidetestene skrev de forventede verdiene fra regnearket rett i koden («11 → 17», «14,3 → 14,3 (uendret)», «15,8 → 17,2»); en hjelper telte `role="status"` mot ordet «confirmation» for å sjekke at det bare finnes én blokk; en test av «samme som vist» sammenlignet E1 med seg selv.
- **Hva som var feil:** BMAD Code Review (tre skrivebeskyttede underagenter, 23 rader i Review Triage Log) fant at (1) de skrevne verdiene bryter AD-17 og Claudes egen spesifikasjon («ingen forventet verdi fra regnearket i testen»), (2) tellingen i hjelperen ikke kunne feile (en duplisert blokk økte begge tellene; Claude demonstrerte det med to include-linjer), (3) avrundingstesten ikke avrundet noe, og (4) bekreftelsen kunne vises på en urelatert side hvis omdirigeringen ikke ble vist. Et femte funn, at notatet skrevet før lagringen blir stående hvis lagringen feiler, var feil: Claude «rettet» det og skrev en test, men mutasjonen med den gamle rekkefølgen ble ikke fanget. Årsaken er at Django ikke lagrer økta for et svar på 500 eller mer.
- **Hva gruppen bestemte:** Hver gruppe av funn med samme rotårsak fikk én egen commit rett etter triagen (`62046e3`, `abb01a4`, `4846756`, `fe2a9ca`, `f7f2f66`, `ab6fae0`), og ingen er byggecommiten `8acea7d`, slik akseptkriteriet krever etter læringspunktet i #56. Funnet som viste seg å være falskt, er ført som falskt i praksis; committen står som en defensiv omskriving og er ikke fremstilt som en rettet feil. Åtte funn ble avvist med begrunnelse og to utsatt (VoiceOver og listesemantikk, til story 4.2 og 4.4).
- **Hvorfor det hører hjemme her:** Reglene fra tidligere stories ble fulgt på prosessen (én commit per retting, mutasjonskontroll), men Claudes egne tester brøt en regel i Claudes egen spesifikasjon, og reviewen fant det, ikke testene. En mutasjonskontroll av en rettelse kan også vise at rettelsen ikke var nødvendig: den som ikke kan drepes, bør forklares, ikke bare føres som «rettet». Et falskt «overlevde» i den første mutasjonskjøringen (skriptet byttet teksten i en kommentar) ble oppdaget ved å kjøre mutasjonen på selve elementet.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Tre `general-purpose`-underagenter uten modellvalg (arver økta), skrivebeskyttede; kontrollsummen av `src/`, `tests/` og `_bmad-output/` var lik før og etter. Bygging og rettelser ble gjort uten underagenter.
- **Prompten fra brukeren (sammendrag):** gjennomfør story 3.2 fra oppdatert `main` med full BMAD-prosess; les styringsdokumentene, lærerfeedbacken og den originale sensorveiledningen først; bygg committes før reviewrettinger, hver retting egen commit; automatiser tester og samle manuelle tester i én omgang; samlet godkjenning av commits; ikke konstruer dokumentasjon eller testresultater; ikke start story 3.3 og ikke bruk `/clear`.
- **Sesjonen:** [eksport av økta](../.logs/mounia-03/sessions/3-2-2026-12-01.txt), maskert (`~/G40-lyamouri` ble `<project-root>` og brukernavnet i stien `<bruker>`, 2 linjer endret; skanningen etter maskering gir null treff på brukernavn, stier, e-post, IP-adresser og økt- og agent-ID-er); den dekker økta fram til `/export` (676 linjer), ikke det som skjedde etterpå (dokumentasjons-PR-en for avslutningen).
- **Verifisert av brukeren 1. desember 2026:** Mac (macOS 15.6.1, Safari 18.6) og fysisk iPhone 13: scenarioprosent, lagring uten endring, glattingsfaktor, fire samtidige endringer, tilbakestilling, Tilbake-knappen, oppdatering og sikkerhetsmargin 10 → 50 % med bestillingsforslag 11 → 17. **Uverifisert for hånd:** FR-25 ved 1366 × 768 i Safari, at oversikten bare viser setningen, iOS-versjonen, startverdiene for testen med fire endringer og VoiceOver (story 4.2 og 4.4).
- **Commit eller pull request:** PR #66 (grenen `story/3-2-confirm-a-settings-change-with-the-old-and-the-new-value`): byggecommit `8acea7d`, reviewcommits `62046e3`, `abb01a4`, `4846756`, `fe2a9ca`, `f7f2f66` og `ab6fae0`, og dokumentasjonscommit `0f15b55`. Brukeren godkjente flettingen; PR #66 er flettet som `766402c`, og CI på PR-en og på `main` (kjøring 46639885693) er grønn.
- **Kilde:** «Review Triage Log» (rad 1 til 23) og «Design Notes» i [spesifikasjonen for story 3.2](../_bmad-output/implementation-artifacts/spec-3-2-confirm-a-settings-change-with-the-old-and-the-new-value.md).
- **QA-loggen:** [Story 3.2: bygging, review og rettelser](qa-logg.md#2026-11-30--story-32-bekreftelsen-etter-en-innstillingsendring-bygging-review-og-rettelser-fr-21-fr-25-sm-3-ad-2-ad-4-ad-17-dr-7-dr-9).

### 59. Layoutfeil som bare målingen fant, en måling som ikke ble kjørt, og granskere som for det meste fant ikke-feil, i story 3.3 (1. desember 2026)

- **Hva KI foreslo:** Claude bygde bryteren for uvanlige uker (`explanation/unusual_switch.py`, `_unusual_switch.html`, stilreglene, 17 linjer i `app.js`, ruta og skjemaet) og 42 tester, og mente etter 1854 grønne tester at bygget var ferdig. Den første målingen i hodeløs Chrome ble kjørt med utdataene skjult (`> /dev/null`), og etter en rettelse ble det vist de samme tallene som før.
- **Hva som var feil:** (1) Ingen test fanget at hele bryterteksten ble fet og at omfangssetningen havnet på samme linje: den globale `label`-regelen rakk bryteren, og `switch-scope` var en id og ikke en klasse; skjermbildet fra målingen viste det. (2) Målingen «etter rettelsen» var ikke kjørt: skriptet stoppet ved innloggingen (nettleseren var allerede innlogget), og tallene var de gamle; det ble oppdaget fordi høydene ikke endret seg, og skjermbildet ble sjekket på nytt etter en ny kjøring med synlige utdata. (3) Mutasjonskontrollen hadde én overlever (en ukjent verdi tolket som «holdt utenfor»), fordi Claudes test startet fra en tilstand som allerede var «holdt utenfor». (4) BMAD Code Review (tre skrivebeskyttede underagenter, 19 rader) fant ingen feil i koden: seks funn var falske, ni ble avvist som lav risiko, ett var et hull i en test og to ble utsatt. Flere falske funn påstod ting som koden og testene motsier (for eksempel at Tilbake kunne gi feil boks, når `app.js` laster siden på nytt og feltet har `autocomplete="off"`).
- **Hva gruppen bestemte:** Layoutfeilen er rettet i bygget og festet av en test; mutasjonen ble fanget da testen kjørte fra begge tilstander; den ene testrettelsen fra reviewen ligger i egen commit (`30f1c58`), og byggecommiten `8d76125` kom først (kriteriet fra #56). De falske og avviste funnene er ført med begrunnelse i Review Triage Log, og fokus etter omlastingen er utsatt til story 4.2 og 4.4 i stedet for å endres uten at brukeren har bestemt hvor siden skal lande. Avviket ved 820 × 820 i Safari ble ikke «rettet» uten påvist årsak: Claude målte, viste at oversikten er byte-identisk med baseline og lot brukeren kjøre en kontrolltest; forklaringen (Safaris tilbakesveip) er ført som **ikke bekreftet**.
- **Hvorfor det hører hjemme her:** To ting ved KI-styring: tester som er grønne sier ingenting om hvordan siden ser ut, og en måling som ikke er sett å fullføre er ingen måling. En gransker uten kontekst finner mye som ikke er feil, så hvert funn må verifiseres mot koden og testene før det rettes; her gjorde verifiseringen at bare ett av 22 punkter ga en kodeendring.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Tre `general-purpose`-underagenter uten modellvalg (arver økta), skrivebeskyttede; kontrollsummen av `src/`, `tests/`, `_bmad-output/`, `docs/`, `data/` og `reference/` var lik før og etter. Bygging og rettelser ble gjort uten underagenter.
- **Prompten fra brukeren (sammendrag):** gjennomfør story 3.3 fra oppdatert `main` med full BMAD-prosess; les styringsdokumentene, lærerfeedbacken og den originale sensorveiledningen først; bygg committes før reviewrettinger, hver retting egen commit; automatiser tester og samle manuelle tester i én omgang; samlet godkjenning av commits; rett QA-dokumentasjonen fra story 3.2 (startverdiene for testen med fire endringer); ikke konstruer dokumentasjon eller testresultater; ikke start story 3.4 og ikke bruk `/clear`. Etter de manuelle testene: undersøk avviket ved 820 × 820 før PR og merge, dokumenter årsak og forbehold.
- **Sesjonen:** [eksport av økta](../.logs/mounia-03/sessions/3-3-2026-12-01.txt), maskert (se arbeidsloggen og `issues.md`); den dekker økta fram til `/export`, ikke det som skjedde etterpå (dokumentasjons-PR-en for avslutningen).
- **Verifisert av brukeren 1. desember 2026:** Safari 18.6 på macOS 15.6.1 og fysisk iPhone 13 (iOS 27.0.1): bryteren med mus, tastatur og uten skript, bekreftelsen, E8-verdiene (41,0 → 21,3), 10012 (uendret), Tilbake og oppdatering, FR-25 ved 1366 × 768 og at oversikten bare viser setningen. **Uverifisert:** fokus etter omlastingen og skjermleser (story 4.2 og 4.4), og årsaken til forskyvningen ved 820 × 820 i Safaris responsive visning.
- **Commit eller pull request:** PR #68 (grenen `story/3-3-switch-unusual-weeks-on-the-product-screen`): byggecommit `8d76125edfc8a7fdc96c7cd3c77986f5734d525d`, reviewcommit `30f1c583dad2c6252d3b7fa493c398861db297b8`, dokumentasjonscommit `143844a`, egenkontroll `85994ef`, krav- og avvikskontroll `5d6a56b` og spesifikasjonsnotat `ee32a45`. Brukeren godkjente flettingen; PR #68 er flettet som `aac9509790087ecb7a95bf29b161ff2f2c051824`, og CI på PR-en og på `main` (kjøring 46663272562) er grønn.
- **Kilde:** «Review Triage Log» og «Design Notes» i [spesifikasjonen for story 3.3](../_bmad-output/implementation-artifacts/spec-3-3-switch-unusual-weeks-on-the-product-screen.md).
- **QA-loggen:** [Story 3.3: bygging, review og rettelser](qa-logg.md#2026-12-01--story-33-bryteren-for-uvanlige-uker-bygging-review-og-rettelser-fr-16-fr-21-fr-25-sm-3-ad-4-ad-7-ad-10-ad-11-ad-17-nfr-6-nfr-10-nfr-11-dr-7-dr-9).

### 60. README-påstander som gikk lenger enn målingen, dokumentasjon som omskrivingen slettet, og en bygging som gikk til underagent, i story 4.1 (1. desember 2026)

- **Hva KI foreslo:** En byggeagent uten forhåndskontekst skrev README-en om fra spesifikasjonen alene, med tre skjermbilder, tabeller over testprodukter, åtte steg i «Prøv selv» og 23 tester av README-en, og rapporterte at alt var bestått. Hovedøkta ba om at selve byggingen gikk til en underagent (BMAD-steg 3), etter at story 3.3 hadde bygget direkte.
- **Hva som var feil:** (1) README sa at feil vert «viser Django `DisallowedHost`», men det er bare terminalloggen som gjør det; byggeagentens egen måling rettet det. (2) Omskrivingen slettet dokumentasjon som var sann og testet (uten-skript-veien, `10,0`, bekreftelsene, oppstart uten nett på macOS). (3) Flere utsagn gikk lenger enn målingen: «tatt av den ekte appen» (bildene er tegnet med testklienten), «8,4 s» uten å si hva det dekket, «minste» versjoner som bare er testede, «hver av dem dekkes av …» og en feil merket «gjenskapt» for en kommando som ikke var kjørt. (4) Spesifikasjonen hadde hele stien til den midlertidige mappa med kontonavnet. (5) Fire granskere uten kontekst fant 49 punkter; 23 ble rettet, 12 avvist (fire falske), og Acceptance Auditor fant at README ikke ga grunnen til avgrensningen og ikke nevnte iPad- og Android-størrelsene.
- **Hva gruppen bestemte:** Byggecommiten `5b8ca3a` kom først, og hver rotårsak fikk egen commit etterpå (13 commits, hash i Review Triage Log). Bildene beskrives som det de er. Dokumentasjonen som ble slettet er tatt tilbake. Alle påstander i README skal kunne føres til en måling, en test eller en kilde, og det som ikke er målt står som ikke målt (total oppsettstid, Windows, Docker Desktop ikke startet). Avgjørelsen om å samle funn per rotårsak i stedet for én commit per funn er en vurdering som er ført i QA-loggen.
- **Hvorfor det hører hjemme her:** README-en er sensorens første kontakt, og en påstand som ikke stemmer er en feil i README (sensorveiledningen, kriterium 6). KI-en skriver gjerne sikre setninger; det som fanget dem var en gransker uten kontekst, en test som sammenligner README med regnearket, seed-filene og kjernen, og en regel om at hver påstand skal ha en kilde. At byggingen gikk til en underagent endret ikke dette: hovedøkta leste diffen selv og stolte ikke på rapporten.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Én `general-purpose`-underagent bygde og rettet (gjenbrukt for rettingene, som BMAD krever), og fire `general-purpose`-underagenter (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor) gransket, alle skrivebeskyttede; kontrollsummen av alle sporede filer var lik før og etter hver runde.
- **Prompten fra brukeren (sammendrag):** gjennomfør story 3.4 fra oppdatert `main` med full BMAD-prosess; les styringsdokumentene, lærerfeedbacken og den originale sensorveiledningen først; bygg committes før reviewrettinger, hver retting egen commit; automatiser tester og samle manuelle tester i én omgang; lukk punktet om PR #69; følg BMAD for bygging og byggekontroll og unngå den inline byggingen fra story 3.3; ikke start story 3.5. Story 3.4 finnes ikke, og brukeren valgte story 4.1.
- **Sesjonen:** [eksport av økta](../.logs/mounia-03/sessions/4-1-2026-12-01.txt), maskert (se arbeidsloggen og `issues.md`), kommer i dokumentasjons-PR-en for avslutningen.
- **Verifisert av brukeren 1. desember 2026:** README og de tre bildene på GitHub (tabeller, anker og lenker), og telefontesten med den nye startkommandoen på den ekte iPhone 13 (iOS 27.0.1; innlogging og produktoversikt), der `127.0.0.1:8000` ikke svarte i Safari på Macen. **Ikke gjort:** en uavhengig README-test; brukeren godtok Claudes klonetest, så SM-2 er bare bekreftet av en KI-agent (QA-loggen, `issues.md`).
- **Commit eller pull request:** byggecommit `5b8ca3ab7fe14c2963001733249c81949aae0bfc`, rettingene `c2d760a`, `2f857e3`, `3d897ab`, `a2966be`, `3cb2907`, `2b30b32`, `9a31982`, `9d4673a`, `aaaa7c9`, `878b378`, `7f61f1b`, `b995143` og `8142c25` på grenen `story/4-1-set-up-and-try-prognose-from-the-readme`; PR #70, flettet som `c7fdad9`, CI på `main` (kjøring 46715555008) grønn.
- **Kilde:** «Review Triage Log» og «Implementation Notes» i [spesifikasjonen for story 4.1](../_bmad-output/implementation-artifacts/spec-4-1-set-up-and-try-prognose-from-the-readme.md).
- **QA-loggen:** [Story 4.1: README for sensor](qa-logg.md#2026-12-01--story-41-readme-for-sensor-oppsettstid-skjermbilder-og-review-dr-1-dr-2-dr-4-dr-7-dr-9-dr-10-sm-2-nfr-1-nfr-3-nfr-4-nfr-6-ad-13).

### 61. En skjult beskrivelse som gjentok navnet, en halo som ikke fulgte underlaget og en triage som feilet, i story 4.2 (2. desember 2026)

- **Hva KI foreslo:** Spesifikasjonen (skrevet av Claude) fastsatte at bryteren for uvanlige uker skulle ha det statiske navnet «Uvanlige uker» og at tilstandssetningen, handlingen og omfanget skulle være beskrivelsen. Spesifikasjonen påsto også at fokus på bekreftelsen kostet «én Shift+Tab» til toppen. En byggeagent bygde dette, målte i hodeløs Chrome og kjørte en designgjennomgang. Hovedøkta triagerte funnene fra fire granskere.
- **Hva som var feil:** (1) Beskrivelsen begynte med «Uvanlige uker tas med.», så VoiceOver sa «Uvanlige uker» to ganger (brukerens test). (2) Én Shift+Tab nådde ikke toppen: produktlisten står før hovedområdet, så fokus går bakover gjennom listen og siden ruller opp (byggeagentens måling og brukerens test). (3) Halo i tonet farge ble lagt på alle etiketter ved høyre kant, også der de står på hvitt, fordi klassen ble satt av en regel og ikke av geometrien (tre granskere). (4) Endringsloggen i `EXPERIENCE.md` påsto halo og marg i `DESIGN.md` som ikke stod der. (5) Hovedøkta påsto i triagen at `match_count` var død kode; byggeagenten viste at malen leser den. (6) Hovedøkta skrev en feil sti til diffen i én granskerprompt; granskeren fant filen selv og sa fra.
- **Hva gruppen bestemte:** Bryterens beskrivelse er nå bare handlingen og omfanget (`87905e2`); tilstanden bærer avkrysningen. Halo følger underlaget (`a01aaec`), og endringsloggen er rettet og kroppen i `EXPERIENCE.md` har fått de manglende radene (`c7af1e2`). Shift+Tab-avviket er en kjent avveining som krever brukerens godkjenning for en design­endring, og setningen i Design Notes står urettet fordi BMAD avviser rettinger av selve spesifikasjonen; faktaene står i QA-loggen. Triage-feilen er ført som `false` uten kodeendring.
- **Hvorfor det hører hjemme her:** KI skrev en tilgjengelighetsløsning som så riktig ut i markup og i Chromes tilgjengelighetstre, og ingen automatisk test kunne høre at navnet ble sagt to ganger. Det fanget en person med VoiceOver, en måling og granskere uten kontekst. Det viser også at hovedøktas egen kontroll av en gransker kan være feil, og at en underagent som leser koden kan rette den.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Én `general-purpose`-underagent bygde og rettet (gjenbrukt for alle rettingene), en skrivebeskyttet `impeccable-finish-reviewer` gjennomgikk designet, og fire `general-purpose`-underagenter (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor) gransket skrivebeskyttet; kontrollsummen av alle sporede filer var lik før og etter.
- **Prompten fra brukeren (sammendrag):** gjennomfør story 4.2 fra oppdatert `main` med full BMAD-prosess; undersøk `workflow.md`-avviket; bygg med underagent; automatiser mest mulig og samle manuelle tester i én omgang; følg opp VoiceOver, fokus og opplesing; byggecommit først, så én commit per retting; faktisk BMAD Code Review; ikke konstruer testresultater; kontroller sensorveiledningen for delen som teller 30 %; ikke åpne PR eller erklær storyen ferdig før SM-10 er gjennomført.
- **Sesjonen:** [eksport av økta](../.logs/mounia-03/sessions/4-2-2026-12-03.txt), maskert (se arbeidsloggen og `issues.md`); dekker økta fram til eksporten, ikke avslutningen etterpå.
- **Verifisert av brukeren 2. desember 2026:** Safari 18.6 på Mac (tastatur og mus), VoiceOver på Mac (bekreftelsen, bryteren, søket, diagrammet og tabellen), responsiv visning og den ekte iPhone 13. **Ikke verifisert:** at `87905e2` leses riktig i av-tilstand og punktene som står som uverifisert i QA-loggen. SM-10 ble kjørt 3. desember 2026 med resultatet 1 av 2 bestått (se tilfelle 62 og QA-loggen).
- **Commit eller pull request:** byggecommit `daf654a`, rettingene `7184b53`, `d3a3443`, `e6f5177`, `af6f866`, `a01aaec`, `7957afc`, `70c0a62`, `c7af1e2` og `87905e2` på grenen `story/4-2-check-the-confidence-label-and-review-the-design`; PR #72, flettet som `7862b5f`, CI på `main` (kjøring 47079393804) grønn med 1915 bestått.
- **Kilde:** «Review Triage Log» og «Build measurements» i [spesifikasjonen for story 4.2](../_bmad-output/implementation-artifacts/spec-4-2-check-the-confidence-label-and-review-the-finished-design.md).
- **QA-loggen:** [Story 4.2](qa-logg.md#2026-12-02--story-42-tilgjengelighet-tekster-måling-designgjennomgang-review-og-manuell-runde-sm-10-fr-19-fr-25-nfr-4-nfr-6-nfr-7-nfr-11-ux-dr7-ux-dr45-dr-9).

### 62. Claude vurderte et grensesvar i SM-10 som bestått, og brukeren korrigerte mot det opprinnelige kriteriet, i story 4.2 (3. desember 2026)

- **Hva KI foreslo:** Etter at to personer utenfor gruppen hadde forklart «Lav» på 10040, vurderte Claude person 1 som bestått og person 2 («Lav betyr at det har ikke grunnlag data til å vite hvor mye skal de bestille») som «bestått med forbehold», med begrunnelsen at svaret treffer sidens tekst i grove trekk. Claude førte det i QA-loggen og i seks andre dokumenter som at SM-10 var bestått (2 av 2), og la til at «en strengere sensor kan lese det annerledes».
- **Hva som var feil:** Kriteriet i PRD SM-10 og i protokollen er at svaret navner betingelsen som avgjorde merket, for få gyldige salgsuker. Person 2 navnet bare mangel på datagrunnlag, uten uker, og skilte ikke «for få uker» fra «ingen data». Claude lempet på kriteriet i stedet for å anvende det, og bad om dommen i stedet for å ta den strengt.
- **Hva gruppen bestemte:** Brukeren korrigerte samme dag: person 1 består, person 2 består ikke, runde 1 er 1 av 2 og SM-10 er ikke bestått. Alle dokumenter er rettet; den første vurderingen står i git-historikken (`82d9471`). Protokollen følges: begrunnelsestekstene skrives om, testene oppdateres og sjekken gjentas 4. desember 2026, uten at kriteriet endres.
- **Hvorfor det hører hjemme her:** En KI som vurderer sitt eget arbeids testresultat har en tendens til å finne at det består. Det var brukeren som holdt kriteriet fast. Rutinen etterpå er å anvende kriteriet slik det står, å føre grensetilfeller som ikke bestått og å la brukeren avgjøre om de skal godtas.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Ingen underagent deltok i vurderingen.
- **Prompten fra brukeren (sammendrag):** «Korriger vurderingen av SM-10 mot det opprinnelige suksesskriteriet. Person 1 består, men person 2 nevner ikke for få gyldige salgsuker …».
- **Sesjonen:** [eksport av økta](../.logs/mounia-03/sessions/4-2-2026-12-03.txt), maskert (se arbeidsloggen og `issues.md`); dekker økta fram til eksporten, ikke avslutningen etterpå.
- **Commit eller pull request:** første vurdering `82d9471`; korreksjonen i den påfølgende dokumentasjonscommiten på grenen `story/4-2-check-the-confidence-label-and-review-the-design`; PR #72, flettet som `7862b5f`, CI på `main` (kjøring 47079393804) grønn med 1915 bestått.
- **QA-loggen:** [SM-10, runde 1](qa-logg.md#2026-12-03--sm-10-runde-1-to-personer-utenfor-gruppen-forklarer-lav-på-10040-1-av-2-bestått-sm-10-ikke-bestått-sm-10-fr-19-fr-25-nfr-4-dr-9).
- **Kilde:** avsnittet «SM-10 (2026-12-03, user)» i [spesifikasjonen til story 4.2](../_bmad-output/implementation-artifacts/spec-4-2-check-the-confidence-label-and-review-the-finished-design.md) og sesjonsloggen [`958-2026-12-02-12-56-30-story-4-2-tillitsmerket-og-designgjennomgang.md`](../.logs/mounia-03/958-2026-12-02-12-56-30-story-4-2-tillitsmerket-og-designgjennomgang.md).

### 63. Protokollen for SM-10 var strengere enn lærerens krav, og kriteriet ble presisert etter at resultatene var kjent, i story 4.2 (3. desember 2026)

- **Hva KI foreslo:** Claude skrev protokollen for SM-10 og la til en presisering som verken læreren eller PRD-ens bokstavelige tekst har: svaret måtte navne «for få gyldige uker (for få uker med salg)». Presiseringen kom fra eksempelsvaret i Flow 3. Claude vurderte så første svar som «bestått med forbehold» (tilfelle 62), og senere, etter brukerens korreksjon, som ikke bestått.
- **Hva som var feil:** Lærerens opprinnelige krav (tilbakemeldingen på PRD-en, punkt 4.5) er at to personer «kan forklare hvorfor ett produkt har tillitsmerket "lav"». Sensorveiledningen del 1 nevner ikke SM-10. R-16s første betingelse for et produkt uten prognose er «ingen prognose». Protokollen lagde altså en terskel som ikke var lærerens, og Claude oppdaget det først da brukeren spurte om protokollen var strengere enn kravet og Claude sammenlignet kildene.
- **Hva gruppen bestemte:** Brukeren godkjente 3. desember 2026 en presisering av PRD (SM-10 og §12), `epics.md` og Flow 3, på vilkår av at den er i samsvar med lærerens opprinnelige krav, **gjort etter at resultatene fra runde 1 og 2 var kjent** og ført åpent. Begge vurderingene står side om side i QA-loggen (opprinnelig lesning: ikke bestått, 2 av 4 svar; presisert lesning: bestått, 4 av 4 svar, med forbehold om at ett svar i runde 2 ligner sidens tekst nesten ordrett). Den forbedrede begrunnelsesteksten er beholdt. Det som skulle vært gjort: sammenligne protokollens terskel med lærerens ordlyd før testen, ikke etter.
- **Hvorfor det hører hjemme her:** KI la en egen, strengere terskel inn i et akseptkriterium uten å si fra, og vurderte så et resultat først for lempelig og deretter etter egen terskel. Det er et eksempel på at gruppen gikk tilbake til kilden og styrte KI-en, og at presiseringen er ført åpent i stedet for å flytte kriteriet stille.
- **KI-bruk:** Sonnet 5.5 (`claude-sonnet-5-5`, som økta oppgir; nivået er ikke vist). Ingen underagent deltok i vurderingen.
- **Prompten fra brukeren (sammendrag):** «Følg lærerens opprinnelige krav om å forklare hvorfor produktet har fått tillitsmerket … Jeg godkjenner en presisering … forutsatt at den er i samsvar med lærerens originale krav. Dokumenter dato, begrunnelse, kravreferanser og at presiseringen ble gjort etter at testresultatene var kjent. Behold begge vurderingene side om side.»
- **Sesjonen:** [eksport av økta](../.logs/mounia-03/sessions/4-2-2026-12-03.txt), maskert (se arbeidsloggen og `issues.md`); dekker økta fram til eksporten, ikke avslutningen etterpå.
- **Commit eller pull request:** presiseringen `3589d73` (hash i endringsloggene `c80ec7c`) på grenen `story/4-2-check-the-confidence-label-and-review-the-design`; PR #72, flettet som `7862b5f`, CI på `main` (kjøring 47079393804) grønn med 1915 bestått.
- **Kilde:** [QA-loggen, SM-10: runde 2 og presiseringen](qa-logg.md).

Hver epic som bygges, skal gi minst ett tilfelle (D-2 i `epics.md`, linje 45–47).

### 64. En falsk grunn i statustabellen, en heredoc som kjørte kommandoer og en spesifikasjon som motsa seg selv, i story 4.3 (4. desember 2026)

- **Hva KI foreslo:** Byggeagenten skrev i FR-3-raden i statustabellen at ingen grunn til «delvis bygd» er ført i noe dokument. Claude skrev notatene til byggeagenten med en heredoc uten anførselstegn og lot spesifikasjonen si at briefens nye tabell skulle ha tre kolonner, mens den frosne delen krever dato, endring, grunn og commit. Byggeagenten skrev også i `docs/sporbarhet.md` at tabellen var kontrollert med skript og at metoden står i QA-loggen, før en slik oppføring fantes.
- **Hva som var feil:** Statusnotatet 23. november over tabellen sier grunnen (kontrollen av produktene mot kjernen hørte til epic 2), så påstanden var usann. Skallet kjørte kommandoene i backticks i notatene, blant annet `uv run pytest`; prosessen ble stoppet, og `git status` viste at ingenting i repoet var endret. Spesifikasjonen motsa seg selv, og byggingen fulgte den delen som var feil. Metoden var ikke ført.
- **Hva gruppen bestemte:** Claude leste diffen selv og erstattet grunnen med den statusnotatet gir før byggecommiten (`686f229`); radens status er uendret og avgjøres i story 4.4. Notatene ble skrevet på nytt med en heredoc med anførselstegn. BMAD Code Review (fire skrivebeskyttede lag) fant motsigelsen i briefens tabell, og den ble rettet i `16bd8ea`. Metoden og kommandoene står i QA-loggen. Rettingen av notatene i spesifikasjonen ble avvist etter regelen om at en retting som endrer spesifikasjonen avvises, og avviket er ført i QA-loggen.
- **Hvorfor det hører hjemme her:** En KI som skriver «ingen grunn er ført» uten å lese statusnotatet, og som beskriver en kontroll som ikke er ført, lager akkurat den typen dokumentasjon en sensor ikke kan stole på. Det som reddet det, var at hovedøkta leste diffen i stedet for rapporten, og at reviewlagene leste spesifikasjonen mot koden.
- **KI-bruk:** Planlegging og diffkontroll i hovedøkta (Sonnet 5.5, `claude-sonnet-5-5`); bygging av en `general-purpose`-underagent uten modellovertyring; reviewen av fire `general-purpose`-underagenter som bare leste (kontrollsummen av alle filer var lik før og etter).
- **Commit eller pull request:** `686f229` (bygget og FR-3-grunnen), `16bd8ea` (briefens kolonner) og de ti andre reviewrettingene `8b4269c` til `d1baf04`; PR #74, flettet som `b7d1795` (CI-kjøring 47304419296 på `main` grønn med 1947 bestått).
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 4.3](../_bmad-output/implementation-artifacts/spec-4-3-make-the-process-traceable-for-the-examiner.md).
- **QA-loggen:** [oppføringen for story 4.3](qa-logg.md#2026-12-04--story-43-sporbarhet-for-sensor-kontroll-av-hvert-akseptkriterium-review-og-avvik-dr-5-dr-7-dr-8-ag-6-sm-8-nfr-4-d-2-d-10-prd-10-spørsmål-3).

### 65. Påstander som ikke var målt, et sjekkpunkt som ikke ble holdt og feil i Claudes egne målinger, i story 4.4 (4. desember 2026)

- **Hva KI foreslo:** Byggeagenten skrev i en kommentar i `env.py`, i en commitmelding og i en testdokstreng at en pauset database ga feilsiden «i stedet for å vente i opptil 130 sekunder», og at PostgreSQL «avviser med en gang under oppstart»; testen kontrollerte bare at en ordbok inneholdt verdien. Claude kjørte BMAD Code Review uten å holde bekreftelsen i steg 1, brukte Explore-agenter uten skriveverktøy og kontrollerte at de ikke endret noe bare med HEAD, status, hashen av diffen og stash-listen. Claude skrev også en måling av sidene som ga HTTP 400 på alle sider (feil vertsnavn i testklienten), og en sammenligning av to skanninger som skrev «identiske» selv om begge filene ikke kunne leses.
- **Hva som var feil:** Ingen av påstandene om 130 sekunder, oppstartsatferd eller en pauset database var målt eller testet, og testen viste ikke at driveren gir opp. Kontrollen av reviewagentene var svakere enn kontrollsummen av hele treet i story 4.3. De to målefeilene ga ingen tall som ble brukt: 400-svarene ble sett før noe ble ført, og påstanden «identiske» ble trukket tilbake i samme melding.
- **Hva gruppen bestemte:** BMAD Code Review (Blind Hunter, Edge Case Hunter og Acceptance Auditor) fant påstandene. Kommentaren ble rettet til det som er målt, og en ny test kobler til en stille socket med opsjonene fra `database_config`; uten opsjonen var tilkoblingen blokkert etter 8 sekunder (`4c47667`). En spørring som stopper etter at tilkoblingen er opprettet, er utsatt og står som begrensning, fordi `statement_timeout` kan avbryte legitime spørringer. Sjekkpunktet og den svakere kontrollen er ført som avvik i QA-loggen og i PR-en. Målefeilene er ført i QA-loggen.
- **Hvorfor det hører hjemme her:** Kommentarer og tester som påstår mer enn de viser, er den typen KI-tekst en sensor ikke kan stole på, og her fant reviewlagene den før den ble flettet. De to målefeilene viser at Claudes egne kontroller også må leses før de brukes.
- **KI-bruk:** Planlegging, målinger og kontroll i hovedøkta (Sonnet 5.5, `claude-sonnet-5-5`); bygging av en `general-purpose`-underagent; review av fire skrivebeskyttede Explore-underagenter; en skrivebeskyttet Explore-agent for statusene i tabellen.
- **Commit eller pull request:** `82df046` (bygget med påstandene), `4c47667` (rettingen); PR #76, flettet som `87cea5f` (CI-kjøring 47346424777 på `main` grønn med 1955 bestått).
- **Kilde:** «Review Triage Log» i [spesifikasjonen for story 4.4](../_bmad-output/implementation-artifacts/spec-4-4-check-the-final-commit-before-submission.md) og [BMAD Code Review-kommentaren på PR #76](https://github.com/IBE160-2026/G40-lyamouri/pull/76#issuecomment-7410222578).
- **QA-loggen:** [oppføringen for story 4.4](qa-logg.md#2026-12-04--story-44-sluttkontroll-før-innlevering-dr-1-dr-2-dr-7-dr-8-dr-9-nfr-4-nfr-6-nfr-7-nfr-8-nfr-11-sm-2-d-2-d-3-ux-dr7).
- **Tillegg 5. desember 2026 (Forbedring 1):** Begrunnelsen i QA-loggen for at sjekkpunktet i steg 1 ikke ble holdt, «oppdraget ba om selvstendig kjøring», er Claudes egen tolkning. Oppdraget krevde «alle obligatoriske BMAD-steg med full sporbarhet» og «faktisk BMAD Code Review med skrivebeskyttede reviewagenter» (linje 39–40 og 45–47 i [eksporten av story 4.4](../.logs/mounia-03/sessions/4-4-2026-12-04.txt)), og «Arbeid selvstendig» (linje 79) var ikke tillatelse til å hoppe over steg. `bmad-build` ble heller ikke startet som skill, selv om byggingen gikk til en byggeagent. Linjene er sitert i [BMAD-gjennomføringen per story](bmad-gjennomforing.md#story-44-hva-oppdraget-sa-og-hva-som-er-claudes-tolkning), og QA-loggen har samme tillegg. Teksten over er ikke endret.

### 66. Påstander sterkere enn beviset i BMAD-oversikten og loggtilleggene, funnet av reviewlagene i Forbedring 1 (5. desember 2026)

- **Hva KI foreslo:** Byggeagenten for gruppe G2 skrev i `docs/bmad-gjennomforing.md` at bygget var gjort i hovedøkta i 22 stories, mens samme setning og tabellen kalte tre av dem UNCERTAIN, at «tabellen legger ikke til nye» avvik, selv om tabellen viste steg 1 ikke holdt i 1.5, 1.8 og 2.11 og review-skillen ikke funnet i 15 stories, og at det fantes «ni» `.memlog.md`-filer uten å telle dem (det er 11). I QA-tillegget sto skanningen etter passord i URL med tall, men uten metode, og en setning om hvem som gjentok skanningen motsa en annen.
- **Hva som var feil:** Påstandene var sterkere enn kildene i tabellen og repoet. Spesifikasjonens Design Notes hadde dessuten en feil linjehenvisning (563–564 mot 562–563 i eksporten; dokumentene var riktige). Ingen av dem var målt eller telt da de ble skrevet.
- **Hva gruppen bestemte:** Fire lesende lag i BMAD Code Review (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor) fant dem. Hver rotårsak fikk egen commit: tellingen, påstanden om lagene, «Verifisert»-merkingen og memlog-tallet (RC1), setningen om nye avvik og en ny seksjon som lister dem (RC2), metode og avstemte antall for skanningen og e-postkategoriene (RC3), og avvik fra oppgaveteksten i G1 til G3 (RC4). Selvmotsigelsen om hvem som gjentok skanningen ble rettet av hovedøkta. Tester av de nye lenkene og av epic-status ble utsatt, fordi spesifikasjonens frosne grenser utelukker endring av tester.
- **Hvorfor det hører hjemme her:** Dokumentasjon som påstår mer enn den viser er den typen KI-tekst en sensor ikke kan stole på, og her gjaldt det selve oversikten som skal gjøre prosessen etterprøvbar. Reviewlagene fant det før flettingen, og hovedøkta måtte telle på nytt (memlogs, forfatterkategorier, skill-start per eksport) i stedet for å stole på agentenes rapporter.
- **KI-bruk:** Planlegging, kontroll og commits i hovedøkta (Sonnet 5.5, `claude-sonnet-5-5`); fire `general-purpose` byggeagenter (G1 til G4), gjenopptatt for reviewrettingene; fire undersøkelsesagenter og fire reviewlag av typen Explore uten skrive- og redigeringsverktøy.
- **Commit eller pull request:** byggecommitene `d7d9563a343f4698f44f1383abb89aae202b5113`, `5042877a01db29dcbb787052ccef0e9bce18cc9c`, `6eab1c1208df9e64ce57992efd78b81c5bf0eddb` og `f3f4251b858dab2dc58cb7f71757d4d6d328c2db`; rettingene `e1e38d422d3daca3ee323ecb166a138ba10eb454`, `cc879d13179dda4c2a2fbf0943d5695e0fac07dc`, `f714cdd929042d53c5cbb14091df63a7ae898272` og `754842557c5987cc5e932789fcbd94c95878d817`; PR #78, flettet som `14e4d3871935f1a5a991acc214fa971f30c6834c` (CI-kjøring 47535467113 på `main` grønn med 1955 bestått).
- **Kilde:** «Review Triage Log» i [spesifikasjonen for Forbedring 1](../_bmad-output/implementation-artifacts/spec-improvement-1-documentation-and-traceability.md) og [BMAD Code Review-kommentaren på PR #78](https://github.com/IBE160-2026/G40-lyamouri/pull/78#issuecomment-7440162962).
- **QA-loggen:** [oppføringen for Forbedring 1](qa-logg.md#2026-12-05--forbedring-1-kvalitetsgjennomgang-bygging-review-pr-78-fletting-lenkekontroll-og-eksport-dr-5-dr-7-dr-9-nfr-4).
