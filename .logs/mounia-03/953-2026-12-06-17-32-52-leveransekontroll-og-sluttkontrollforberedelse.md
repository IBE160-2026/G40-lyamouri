# Leveransekontroll og forberedelse til sluttkontroll

## 2026-12-06 kl. 17:35 — Mounia-03

### Oppgave
Brukeren ba om en skrivebeskyttet leveransekontroll av Prognose før planlagt innlevering 13. desember 2026 (README sett fra en sensor, SM-2-testplan, de sju kriteriene, de 51 åpne punktene, en prioritert sjekkliste for sluttkontrollen og spørsmål til forelesningen 7. desember), og deretter om å dokumentere den faktiske gjennomgangen i en egen dokumentasjons-PR. Utgangspunktet var `main` `ca3b4f21d0ea64a81cfb09044357df2fabf35c2c`. Fristen 15. desember 2026 og planlagt innlevering 13. desember er brukerens opplysning og er ikke kontrollert mot Canvas av KI. Ingen kode, README eller tester er endret, og ingen nye tester er kjørt (unntatt kontrollene av denne dokumentasjons-PR-en, se under).

### Plan
- Del 1, skrivebeskyttet: bekrefte Git-status, lese sensorveiledningen (lokal PDF, tekst hentet ut med macOS PDFKit fordi `pdftoppm` og `pdftotext` mangler), lærerens to tilbakemeldinger, PRD, README, veiviseren, statustabellen, sporbarheten, `issues.md`, `deferred-work.md` og QA-loggen, og levere én samlet rapport. Ingen filer i prosjektet endret, ingen servere, ingen installasjon, ingen full testpakke.
- Del 2: egen dokumentasjons-PR fra grenen `docs/avslutning-leveransekontroll` med denne sesjonsloggen, `issues.md`, arbeidsloggen, KI-styringsloggen (tilfelle 68), en kort QA-loggoppføring og den maskerte sesjonseksporten. Godkjenning fra brukeren før commit, push, PR og fletting; grønn CI og ren, synkronisert `main` etter fletting; permalenker kontrolleres før og etter at grenen slettes. Ingen BMAD-spesifikasjon og ingen Code Review for en ren dokumentasjons-PR (som PR #81), se prosessavvik.

### Resultat

Hvert punkt har én av fire merkelapper: **Verifisert** (kontrollert i denne økten), **Gjenbrukt** (testbevis fra loggene, ikke kjørt på nytt), **Uverifisert** (krav eller påstand uten bevis) og **Anbefaling** (Claudes forslag, ikke godkjent og ikke gjort).

#### Verifisert i denne økten (skrivebeskyttet)
- `main` er `ca3b4f21d0ea64a81cfb09044357df2fabf35c2c`, arbeidstreet var rent, og lokal og ekstern `main` er identiske (`git ls-remote`). Ingen åpne PR-er. GitHub Issues er slått på og tom.
- CI-kjøring 47646677032 på `ca3b4f21d0ea64a81cfb09044357df2fabf35c2c`: «2094 passed», «All checks passed!» og «109 files already formatted» (lest i kjøringens logg).
- Repoet er offentlig, uten lisensfil. Den eneste taggen er `archive/story-1-1-project-skeleton`; det finnes ingen innleveringstag.
- `issues.md` har 51 åpne og 218 lukkede punkter (telt). Etter klassifiseringen fra 5. desember: 21 manuelle kontroller, 6 bare for brukeren, 12 utsatt fremtidig arbeid (Epic 5 til 8), 3 stående regler, 4 med etiketten «kjent begrensning eller avvik» (linje 123, 184, 239 og 267), linje 217 (sammenslått) og linje 234 (sluttkontroll), og tre uklassifiserte nye punkter (310, 311 og 312). Teksten under «Manuell runde» sier 6 kjente begrensninger; forskjellen forklares trolig av to punkter som ble lagt til samme dag, men det er ikke bekreftet.
- Commit-statistikk på `main`: 487 commits, 450 av dem fra og med 15. november 2026 (92 %), første 7. september og siste 6. desember. Dette erstatter tallet 88 % fra kontrollen 30. november som sto uten dato i rapporten i chatten.
- README og testene: README nevner ikke Node.js eller Linux. Seks `skipif`-dekoratorer (fem i `tests/test_app_shell.py` og én i `tests/test_settings_page.py`) hopper over testene når `node` mangler og miljøvariabelen `CI` ikke er satt, men README forklarer bare at compose-, git- og klonetestene kan hoppes over. README sier heller ikke at kommando 5 (`runserver`) holder terminalen opptatt.
- PRD DR-6 sier i brødteksten fortsatt 8. desember; endringsloggen (rad 2026-12-05) har 15. desember som offisiell frist og 13. desember som planlagt innlevering.
- Sensorveiledningens sju kriterier, vekter, 15–20 minutter og stegene «klon, følg README, kjør testene» stemmer med `review-sensorveiledning.md` (kontrollert mot originalen i QA-loggen 30. november).

#### Gjenbrukt testbevis (ikke kjørt på nytt)
- 2094 bestått i CI på PR #80 og på `main` (QA-loggen og `docs/sporbarhet.md`). 28 800 numeriske sammenligninger uten avvik og 483 av 483 Excel-kontroller (QA-loggen 6. desember). Manuell runde i Safari 6. desember (rullehint bestått, sidelengs bevegelse lik i appen og på en referanseside, NFR-8 86, 199 og 130 ms navigasjonstid). SM-2: 11 sekunder fra klone til innlogget på macOS, målt av Claude 4. desember; 30 sekunder 1. desember. SM-10 godkjent av brukeren etter presisert kriterium. Kontrollene på `87cea5f` (klone, oppstart uten nett, omstart) er ikke gjentatt på siste commit.

#### Uverifisert
- Fristen 15. desember og planlagt innlevering 13. desember mot Canvas.
- Den overordnede sensorveiledningen og veiledningen for del 2 (refleksjonsrapporten, 30 %): ikke lest, ingen krav funnet på. Innleveringsmåte, WISEflow og eventuelle øvrige leveranser: ukjent.
- SM-2 med en uavhengig person, installasjon av uv og Docker Desktop, Windows x64, meldingen for Docker Desktop ikke startet, VoiceOver-variantene, andre nettlesere og en ekte telefon utover det som står i QA-loggen.
- Lærerens canvas-avklaring 19. november finnes bare som gruppens gjengivelse, ikke som sitat.
- Gruppens egen «proposal» ligger ikke i repoet (README sier at briefen er grunnlaget).

#### De sju kriteriene (del 1): eksisterende bevis og reelle mangler
Dette er en vurdering av bevis, ikke en karakter. Veiledningens vekter står i parentes.

| # | Kriterium | Bevis i repoet | Reelle mangler eller risiko |
|---|---|---|---|
| 1 | Prosess og KI-styring (30 %) | `docs/sporbarhet.md`, `docs/ki-styringslogg.md` (67 tilfeller før denne økten), `docs/bmad-gjennomforing.md`, 30 lagrede økter i `.logs/mounia-03/sessions/` (før denne), PRD §12, briefens §12, PR-ene #1 til #81 | Planleggingsfasens prompts er ikke lagret (ingen rekonstruert). ISO-ukene 39, 40 og 43 har ingen commits og ingen forklaring. Retrospektivene er ikke kjørt. 92 % av commitene er fra og med 15. november. Gruppen har ett medlem, og veiledningen trekker ikke for ujevn fordeling alene. |
| 2 | Funksjonalitet og omfang (20 %) | `docs/statustabell.md` (23 bygd, 1 delvis bygd, 14 ikke bygd), README «Begrensninger» og «Prøv selv» | Sesongjustering (FR-9) var lærerens eget forslag til briefen, er nå bør-ha og er ikke bygd; begrunnelsen står i PRD og statustabell. Det er det mest synlige gapet mot briefen. |
| 3 | Kvalitetssikring og testing (15 %) | 2094 tester, CI, `reference/reference-examples.xlsx`, `docs/qa-logg.md`, reviewrader per PR | Windows-jobben kjører ikke pytest. Noen skjermleserkontroller er uverifisert og merket slik. |
| 4 | Design og brukeropplevelse (10 %) | `DESIGN.md`, `EXPERIENCE.md`, `docs/skjermbilder/`, tilgjengelighetsmålinger, SM-10 | Rutenettets kontrast (1,36:1) er et godkjent unntak. VoiceOver er bare delvis kontrollert. |
| 5 | Kodekvalitet og arkitektur (10 %) | `ARCHITECTURE-SPINE.md`, ruff i CI, `tests/test_core_imports.py` | Duplisering er ikke målt med verktøy. |
| 6 | README og kjørbarhet (10 %) | `README.md`, `.env.example`, `compose.yaml`, `docs/README.md` | Node.js, Linux og terminalen som holdes opptatt står ikke i README; total oppsettstid med installasjon er ikke målt; Windows er uprøvd. |
| 7 | Ryddighet i repoet (5 %) | `.gitignore` og testen av den, historikkskanning i QA-loggen, 676 sporede filer | Ingen lisens. Mye prosessmateriale; sensor finner veien via `docs/README.md`. 61 commits har navn og lokal maskinadresse i metadata og repoet er offentlig (rapportert, ikke omskrevet). |

#### De 51 åpne punktene: hva som faktisk gjenstår
- **Obligatorisk eller nødvendig sluttkontroll:** linje 234 (siste commit: fersk klone, bare README, fem kommandoer, omstart, og oppstart uten nett) og linje 21 med 217 (SM-2). Fristen mot Canvas (linje 215) og del 2 (linje 255 og 311) er avklaringer som bare brukeren kan gjøre.
- **Manuelle kontroller en sensor kan prøve selv (anbefalt):** linje 127, 213, 176 med 182, 129, 206 og 177.
- **Dokumenterte begrensninger (valgfrie hvis de hoppes over):** Windows (104, 105, 106, 108, 245), VoiceOver (201, 224, 231, 238, 240, 251), rutenettets kontrast (267), sidelengs bevegelse i Safari (239), tidsgrenser og tester (123, 184).
- **Fremtidig funksjonalitet utenfor Epic 1 til 4:** 22, 112, 118, 119, 120, 146, 152, 154, 174, 175, 181 og 230.
- **Stående regler:** 61, 102 og 130. **Bare brukeren:** 30, 69, 214, 215, 232 og 255.
- **Anbefaling:** ingen nye kodeendringer. De fire README-hullene over er dokumentasjon, og hvert krever full BMAD-prosess og brukerens godkjenning.

#### Risikovurdering
| Risiko | Sannsynlighet | Konsekvens | Tiltak (anbefaling) |
|---|---|---|---|
| Del 2 er ikke avklart | høy | høy (30 % av karakteren) | Avklar 7. desember; ikke start før svar |
| Frist og leveringsmåte er ikke bekreftet | middels | høy | Bekreft mot Canvas 7. desember |
| Sensor bruker Windows | ukjent | høy | Spør om OS; Windows er uprøvd |
| Docker eller installasjon tar lengre enn 15–20 minutter | middels | middels | SM-2 med en uavhengig person; veien uten Docker er beskrevet |
| Ingen innleveringstag, eller commit etter kontrollen | lav | middels | Frys `main` etter siste kontroll, lag tag |
| Dokumentasjon etter siste kontroll gir en ukontrollert commit | middels | middels | Ferdigstill loggene før sluttkontrollen |
| Sesongjustering mangler | sikker | middels (kriterium 2) | Ingen kodeendring; begrunnelsen står allerede |
| Historikk med navn og maskinadresse i et offentlig repo | sikker | lav til middels | Brukerens beslutning står; gjenta skanningen |

#### SM-2: testplan for en uavhengig person (planlagt, ikke gjennomført)
- **Forutsetninger:** personen har aldri sett prosjektet, har bare README og en nettleser, bruker ikke Claude Code eller annen KI, og følger bare README. Hovedløp på macOS (det som er testet); Windows er et valgfritt andre løp. Git, uv og Docker Desktop er installert eller installasjonen tas med som egen tid.
- **Handlinger og forventet resultat:** (1) `git clone` og de fem kommandoene uten feil og med `runserver` som lytter; (2) innlogging som `1001` og `testbedrift-a` gir «Denne uken» med 4 bør bestilles, 31 enheter, 1 uten prognose og 4 med varsel; (3) «Prøv selv» steg 3 til 6 (Strøsand: 11, 41,0 → 21,3 på 10025, sikkerhetsmargin 11 → 17); (4) utlogging og innlogging som `1002` viser bare produkter fra 20001; (5) Ctrl+C, `docker compose stop` og ny start beholder dataene og innstillingene; (6) feil input (feil passord, sikkerhetsmargin 150) gir forståelige meldinger.
- **Tidsmåling:** (a) fra start av `git clone` til innlogget (målet er høyst 15 minutter, SM-2); (b) installasjon av uv og Docker Desktop, hvis den er med; (c) fra innlogget til steg 3 til 6 er gjort. Notér om Docker-imaget måtte lastes ned.
- **Dokumentasjon av problemer:** ett skjema per steg med steg, ordrett kommando, ordrett feilmelding, hva personen gjorde, om README hjalp og tid tapt. Ingen hjelp underveis; ga personen opp etter 5 minutter på ett steg, noteres «ga opp».
- **Føring:** resultatet føres i QA-loggen med dato, OS, nettleser og versjoner (DR-9) og er ikke «bestått» før testen er gjort.

#### Spørsmål til siste forelesning 7. desember (ingen krav er funnet på)
- **Del 2 og refleksjonsrapporten:** krav til innhold, lengde, format og språk; hvor og når den leveres, og om fristen er den samme som for del 1; hva som forventes av en gruppe med ett medlem; om rapporten kan vise til loggene i repoet som kilder.
- **Innlevering:** hvordan innleveringen skjer (lenke til repoet, ZIP, WISEflow), hvilken frist som gjelder (15. desember kl. 23.59) og om commit-tidspunktet er avgjørende; hvilken commit sensor sjekker ut og om en tag er ønsket; om et offentlig repo under `IBE160-2026` er greit.
- **Kjørbarhet:** hvilket OS sensor bruker og om Windows-kravet gjelder i praksis; om Docker Desktop er forventet eller en egen PostgreSQL er nok; om installasjon av uv og Docker Desktop teller med i 15–20 minutter; om video eller skjermopptak forventes.
- **Innhold:** om det er akseptabelt at sesongjustering er bør-ha og ikke bygd; hvor «proposal» ligger og om briefen er nok; om `issues.md` godtas som «issues eller tilsvarende».

#### Prioritert innleveringsplan (anbefaling, ikke gjort)
1. **7. desember:** avklar del 2, frist, leveringsmåte, OS, GitHub og WISEflow (spørsmålene over).
2. **7. til 9. desember:** SM-2 med en uavhengig person. Rett eventuelt README-hullene (Node.js, Linux, terminalen, forventet `skipped`); det krever brukerens godkjenning og full BMAD-prosess.
3. **10. til 11. desember:** refleksjonsrapporten, hvis veiledningen er avklart og den hører med.
4. **12. desember:** frys `main`, ferdigstill loggene, og kjør sluttkontrollen på siste commit (fersk klone, bare README, fem kommandoer, innlogging, kjerneflyt, omstart, oppstart uten nett, grønn CI, personvernskanning, lenker og permalenker).
5. **13. desember:** innleveringstag, push og levering. Resultater fra `ca3b4f2` (CI, 483 av 483, Safari-runden) kan gjenbrukes hvis koden ikke endres; klone og SM-2 må gjøres på siste commit.

#### Kontroller av denne dokumentasjons-PR-en (lokalt, før commit)
- Verifisert: `uv run pytest` på de fire testfilene som leser dokumentasjon (`test_links_and_status.py`, `test_readme.py`, `test_traceability.py`, `test_gitignore.py`): exit 0, 72 bestått, ingen hoppet over. `uv run ruff check` og `uv run ruff format --check`: exit 0. 17 relative lenker og anker i de tilføyde linjene: 0 feil. Personvernskanning av alle tilføyde linjer: 0 treff.
- Ikke kjørt lokalt: hele testpakken (ingen Python-fil er endret; CI kjører den på PR-en).
- Eksport: `/export` ga 1206 linjer; ett personopplysningstreff (en sti med brukernavnet i Claudes egen tekst) er maskert; eksporten inneholdt ingen veiledningstekst; den rå filen er slettet. Se QA-loggen for tellingene.
- Detaljene, også avviket med en `/tmp`-fil under skanningen, står i [QA-loggen](../../docs/qa-logg.md#2026-12-06--leveransekontroll-før-innlevering-og-dokumentasjons-pr-dr-5-dr-9-nfr-4).

#### Prosessavvik
1. **Midlertidige filer utenfor prosjektet.** Under del 1 opprettet Claude uten å spørre en mappe i sesjonens midlertidige område og skrev tre filer dit (et Swift-skript for å hente tekst ut av PDF-en, en uttrekksfil med hele teksten i sensorveiledningen og en feilfil). Brukerens lagrede regel er å spørre før noe utenfor prosjektmappa røres, også midlertidige mapper. Filene er ikke committet og ligger utenfor repoet. De slettes først etter brukerens godkjenning.
2. **Sensorveiledningens tekst og eksporten.** Hele uttrekket ble lest i sesjonen, og Claude antok at den lagrede eksporten ville inneholde det. QA-loggen 30. november bestemte at PDF-en ikke versjoneres (repoet er offentlig, uten lisens, og gruppen har ikke rett til å spre den), så Claude ba om en ekstra maskering, og brukeren godkjente den. Kontrollen av den rå eksporten viste at antakelsen var feil: `/export` tar bare med den synlige samtalen (prompter, svartekst og korte verktøylinjer), ikke verktøyresultatene. Tolv kjennetegn fra veiledningen ble søkt etter, også med tekst brutt over linjer, uten treff; de fire treffene på «Nivå» er Claudes egne overskrifter i sjekklisten. Ingen veiledningstekst er fjernet fordi ingen fantes. Den ekstra maskeringen var altså ikke nødvendig, og antakelsen i første utkast til loggene er rettet.
3. **Dato uten kilde i rapporten.** Rapporten i chatten brukte «88 % av commitene etter 15. november» fra kontrollen 30. november uten å si at tallet var gammelt, og skrev «2095 hvis nye tester kommer til», som ikke har noe grunnlag. Tallet er rettet til 92 % (450 av 487), og det andre er ikke tatt med her.
4. **Verktøyfeil uten følger.** Første forsøk på å lete etter hoppede tester (`grep --include=*.py` i zsh) ga en feil fordi mønsteret ikke var i anførselstegn, og et `cd` til loggmappa fikk to kommandoer til å lete etter filer på feil sted. Begge ble rettet ved ny kjøring; ingen filer ble endret.
5. **Sesjonsloggen etter første oppgave.** `CLAUDE.md` ber om sesjonslogg når en oppgave avsluttes. Under del 1 forbød brukeren filendringer og commit, så loggen er skrevet nå, i den samme økta, sammen med del 2.
6. **Ingen BMAD-spesifikasjon og ingen Code Review** for dokumentasjons-PR-en, som for PR #81. Innholdet er faktakontrollert av hovedøkta mot kildene, ikke av skrivebeskyttede lag.
7. **En fil i `/tmp` under personvernskanningen.** Claude skrev de tilføyde linjene til en fil i systemets midlertidige mappe og slettet den i samme kommando, uten at skanningen trengte den og uten brukerens godkjenning. Filen er slettet; treffene ble talt uten å skrives ut.
8. **Antakelsen om eksporten** (punkt 2) var feil og er rettet i loggene; sesjonsloggen sa først at eksporten ville inneholde veiledningsteksten.

### Åpne punkter
- README-hull funnet i leveransekontrollen: Node.js nevnes ikke (seks node-tester hoppes over uten `node`), Linux nevnes ikke, README sier ikke at `runserver` holder terminalen opptatt. Anbefaling, ikke godkjent; krever full BMAD-prosess og brukerens godkjenning.
- Spørsmålene til forelesningen 7. desember er ikke besvart (del 2, innleveringsmåte og WISEflow, fristen mot Canvas, OS og Docker, proposal, offentlig repo, tag).
- Innleveringstag er ikke laget og navnet er ikke bestemt (brukerens handling etter sluttkontrollen).
- SM-2-testplanen er skrevet og ikke gjennomført (nytt notat på punktet om SM-2). Sluttkontrollen på siste commit er ikke gjort (nytt notat på punktet om sluttkontrollen).
- De midlertidige filene fra del 1 er ikke slettet (venter på godkjenning).

## 2026-12-07 kl. 20:19 — Mounia-03

### Oppgave
SM-2-testplanen fra 6. desember ble faktisk gjennomført 7. desember: en uavhengig, ikke-teknisk testperson klonet repoet uten feil, men hoppet over alle de fem oppstartskommandoene i README (forsto ikke at kodeblokken skulle kjøres i et terminalvindu) og åpnet nettadressen direkte i Safari i stedet. Testen ble avsluttet uten hjelp på under ett minutt. **SM-2 er ikke bestått.** Brukeren ba om at det faktiske resultatet dokumenteres, at README gjøres tydeligere for lesere uten teknisk erfaring etter full BMAD-prosess, og at SM-2 ikke erklæres bestått av denne rettingen. Resultatet fra test 1 beholdes uendret; en ny, uavhengig oppfølgingstest med en fersk klone er det som eventuelt kan erklære SM-2 bestått senere.

### Plan
- Spesifikasjon ([spec-improvement-3-readme-for-ikke-tekniske-lesere.md](../../_bmad-output/implementation-artifacts/spec-improvement-3-readme-for-ikke-tekniske-lesere.md)) skrevet med `bmad-build` som skill, lagt frem og godkjent av brukeren med seks bindende presiseringer, deretter godkjent uendret i sin helhet («Alternativ 1»).
- Bygging og review i samme økt: tre runder, hver med tre skrivebeskyttede, kontekstfrie reviewlag (Blind Hunter, Edge Case Hunter, Verification Gap). To `bad_spec`-tilbakeløp (runde 0: Linux-selvmotsigelse, selvmotsigende nummereringskrav, udefinert jargong, en ikke-etterprøvbar påstand; runde 1: en Markdown-listestruktur som ville brutt i stykker på GitHub, verifisert direkte mot GitHubs eget Markdown-API) og en rettepatch i runde 2 (tapte «hvor finner jeg appen»-detaljer og en svak testkontroll, delvis funnet via et sent ankommet reviewresultat fra forrige runde). Full detalj i spesifikasjonens Review Triage Log og Spec Change Log.
- Ingen applikasjonskode endret — bare `README.md` og `tests/test_readme.py`.

### Resultat
Lokal build-commit, ikke pushet: `ab194c38de755c5518f18ee019ee89baf2c9d6cf` («docs: gjør README-toppen tydelig for lesere uten teknisk erfaring»), 4 filer (`README.md`, `tests/test_readme.py`, ett nytt utsatt funn i `deferred-work.md`, den nye spesifikasjonsfilen). Uavhengig verifisert av hovedøkta etter hver runde og etter patchen, ikke bare agentrapportene: full `uv run pytest` (2096 bestått, 0 hoppet over), `uv run ruff check` og `format --check` (grønne), personvern- og hemmelighetssøk i hver diff (ingen treff), og README-toppens struktur gjenrendret mot GitHubs Markdown-API (ingen brutte lister, bekreftet både etter runde 2 og etter patchen).

På brukerens forespørsel ble det også kontrollert, skrivebeskyttet, hvorfor Docker Desktop kjørte og hvilken container som var aktiv: databasecontaineren `g40-lyamouri-db-1` var allerede oppe og «healthy» før denne økta rørte den (ingen `docker compose up` ble kjørt av Claude i denne økta); prosessvisningen viste Docker Desktops egen, generelle VirtioFS-fildeling til `/Users`, `/Volumes`, `/private`, `/tmp` og `/var/folders` — appens standard macOS-oppsett, ikke noe prosjektspesifikt. Ingenting ble endret eller slettet.

Dokumentasjon ført i samme byggesyklus, med den faktiske commit-hashen: [QA-loggen](../../docs/qa-logg.md#2026-12-07--forbedring-3-sm-2-test-1-ikke-bestått-og-rettingen-av-readme-toppen-sm-2-dr-1-dr-9), [statustabellen](../../docs/statustabell.md) (tillegg 7. desember, SM-2-punktet skjerpet, ikke lettet), `issues.md` (SM-2-linjen fikk en datert merknad, ikke lukket), [KI-styringsloggen](../../docs/ki-styringslogg.md) (tilfelle 69) og [arbeidsloggen](../../docs/arbeidslogg.md) (ny seksjon 7. desember).

**Prosessavvik, dokumentert uten å rekonstruere historikken:**
1. Spesifikasjonens egen plan forutsatte samme mønster som Forbedring 1/2: en egen build-commit, etterfulgt av BMAD Code Review og eventuelle separate review-commits. I praksis skjedde hele byggingen, begge tilbakeløpene og rettepatchen i samme uncommitted arbeidstre; først da hele reviewsyklusen var ren, ble én samlet lokal build-commit opprettet. Det finnes derfor ingen separate commits for de tre rundene i git-historikken.
2. Edge Case Hunter sitt resultat for reviewrunde 1 kom tilbake fra bakgrunnskøen etter at runde 2 allerede var startet, basert på bare to av tre reviewlag. Funnene ble kontrollert mot runde 2s faktiske tekst i en etterfølgende, fullstendig reviewrunde i stedet for å settes inn i den allerede avsluttede runde-1-loggen.

### Åpne punkter
- SM-2 er fortsatt ikke bestått og ikke erklært bestått. Venter på en ny, uavhengig oppfølgingstest med en fersk, egen klone (se `issues.md`, linje 21).
- Testmappa fra 7. desember (`~/Desktop/sm2-test-2026-12-07/`) er bevisst urørt og beholdes til oppfølgingstesten.
- Maskert sesjonseksport, push og pull request er ikke gjort; venter på brukerens godkjenning.

## 2026-12-08 kl. 12:58 — Mounia-03

### Oppgave
Brukeren ba om en ny, isolert testmappe for en fersk klone av `main` etter PR #83, med Docker/database/porter kontrollert uten å påvirke hovedprosjektet, slik at en ny, uavhengig testperson selv kunne følge den rettede README-en uten hjelp fra brukeren eller KI (gjenbruk av testplanen fra 7. desember). Etter at testen var gjennomført og meldt bestått, ba brukeren om å dokumentere begge testrundene og forbedringen mellom dem, presisere at testen gjaldt macOS med forhåndsinstallerte verktøy og Docker allerede startet (ikke Windows, ikke en helt ren maskin), oppdatere SM-2-status og loggene, og legge fram et samlet oppryddingsforslag — uten å slette, committe, pushe eller opprette PR før godkjenning.

### Plan
- Opprettet `~/Desktop/sm2-test-2026-12-08/` (tom; klonen gjorde testpersonen selv, siden selve klone- og oppstartstrinnet er det README-en testes på).
- Kontrollerte Docker/porter: hovedprosjektets egen databasecontainer holdt host-port 15432 (`compose.yaml`, AD-14), som ville kollidert med testklonens `docker compose up`. Brukeren godkjente et midlertidig `docker compose stop` av hovedprosjektets container (container og volum beholdt, ingen fjerning); portene 15432 og 8000 ble kontrollert fri etterpå.
- Etter testens positive resultat: skrivebeskyttet kontroll av Docker-tilstanden (`docker ps`, `docker compose ls`, containerens etiketter, `docker volume inspect`) og en skrivebeskyttet `psql`-telling i databasen for å bekrefte at ingen data var tapt eller duplisert.
- Dokumentasjon etter etablert rutine: QA-loggen, statustabellen, `issues.md`, arbeidsloggen og denne sesjonsloggen. Ingen commit ennå (brukerens uttrykkelige instruks denne runden).

### Resultat
**SM-2 test 2, 8. desember 2026.** Ny, uavhengig testperson, fersk klone, ingen hjelp. **Selvstendig kloning, oppstart, innlogging innen cirka 6 minutter (mål: høyst 15 minutter) og funksjonskontrollene er bestått på macOS.** «Prøv selv»-steg 3–7 ga riktige resultater (Strøsand 25 kg-utregningen, bryteren for uvanlige uker, sikkerhetsmarginen, bedriftsskillet med produkt 20001). Omstart med bevaring av innstillinger fungerte (FR-4, SM-5). Feil innlogging ga en forståelig feilmelding. Gjelder macOS, med `uv`, Docker Desktop og `git` forhåndsinstallert — ikke Windows, og ikke installasjon på en helt ren maskin (begge fortsatt uverifisert, D-3 uendret), slik brukeren presiserte. **Installasjon med en ny, tom database er ikke verifisert**, av grunnen under.

**Prosessavvik, ikke skjult:** fordi alle tre mappene heter likt («G40-lyamouri»), beregner Docker Compose samme standard prosjektnavn («g40-lyamouri») uansett full sti. Testklonens `docker compose up` overtok derfor stilltiende hovedprosjektets eksisterende, navngitte volum (`g40-lyamouri_pgdata`, opprettet 2026-11-20) og erstattet hovedprosjektets opprinnelige container (bekreftet med `docker compose ls` og containerens `com.docker.compose.replace: db-1`-etikett). Dette ble ikke forutsett i planleggingen av testmappa; det er en konsekvens av at Compose sitt prosjektnavn bare avledes av mappenavnet.

**Opprydding utført (brukerens godkjenning, punkt 1–3, med sikkerhetskrav).**
1. Volumet identifisert og bekreftet før noe ble gjort: `g40-lyamouri_pgdata`, opprettet 2026-11-20.
2. `docker compose down` (uten `-v`) kjørt fra testklonen (`~/Desktop/sm2-test-2026-12-08/G40-lyamouri/`) — fjernet bare testens container og nettverk, rørte ikke volumet.
3. `docker compose up -d --wait` kjørt fra hovedprosjektmappa — gjenopprettet hovedprosjektets container på samme volum, nå korrekt merket med hovedprosjektets `working_dir`.

**Kontroll av data og innstillinger, ikke bare antall — gjort både rett etter testen og igjen etter opprydding, med identisk resultat begge ganger:** 2 bedrifter (`1001` Testbedrift A, `1002` Testbedrift B), 62 produkter (30 + 32), **5016 salgsuker totalt**, innstillingene for begge bedrifter (glidende gjennomsnitt, vindu 3, scenario 10 %, sikkerhetsmargin 10 %, uvanlige uker tatt med, sesongjustering av), og de navngitte referanseproduktene (`10012` Strøsand 25 kg, `10025` Impregnert planke, `20001` Plantejord 20 l). **Ingen data gikk tapt, ble endret eller duplisert.** Full `uv run pytest` grønn (2096 bestått, exit 0) både før og etter oppryddingen.

**Avgrenset, teknisk oppfølgingskontroll, godkjent og utført (av KI, ikke av en uavhengig person).** Tredje, engangsklone i scratchpad-mappa (`main` på samme `4420105`), med et unikt `COMPOSE_PROJECT_NAME=prognose-sm2-followup` og en lokal `compose.override.yaml` (ikke committet) for en egen host-port (15433). Første forsøk uten `!override`-nøkkelen på `ports` fikk Compose til å slå sammen portlistene fra begge filene og forsøke å binde hovedprosjektets port 15432 på nytt — feilet som forventet, ingen skade, ryddet opp og rettet. Med `!override` ga kontrollen et helt eget volum, bekreftet tomt (`\dt` → ingen tabeller) før `uv run python src/manage.py migrate` (17 migreringer) og `load_seed` (kommandoens egen utskrift: «Lastet 2 bedrifter med 62 produkter og 5016 salgsuker.», identisk med den kjente grunnlinjen, nå bevist produsert av seedingen selv). Et ekte HTTP-innloggingsforsøk (`curl`, CSRF-token og cookie hentet fra GET, så POST med `customer_number=1001`/`password=testbedrift-a` på en egen port 8010) ga `302` til `/produkter/` med ny sesjonskapsel, og den innloggede siden viste «Testbedrift A», «Denne uken» og «Strøsand». Ryddet opp fullt etterpå: serveren stoppet, `docker compose down -v` i engangsmappa (trygt, eget engangsvolum), hovedprosjektets container og volum bekreftet uberørt gjennom hele kontrollen, portene 15433 og 8010 fri igjen, full `uv run pytest` grønn (2096 bestått).

**Skillet mellom testrundene, slik brukeren ba om:** den **uavhengige brukertesten** (8. desember, over) dekker SM-2 sitt krav om en person utenfor gruppen — hun klonet, startet og logget inn selv, uten hjelp — men kjørte mot hovedprosjektets eksisterende database på grunn av navnekollisjonen. Den **tekniske oppfølgingskontrollen** (dette avsnittet) er utført av KI, dekker bare migrering, seeding og innlogging mot en fersk database, og erstatter ikke kravet om en uavhengig person.

Dokumentasjon ført med disse funnene og den presise ordlyden: [QA-loggen](../../docs/qa-logg.md#2026-12-08--sm-2-test-2-bestått-med-en-uavhengig-testperson-etter-readme-rettingen-i-forbedring-3-sm-2-fr-4-sm-5-dr-1), [statustabellen](../../docs/statustabell.md) (tillegg 8. desember), `issues.md` (linje 21 fikk en datert merknad; bare Windows-delen står fortsatt åpen) og [arbeidsloggen](../../docs/arbeidslogg.md) (ny seksjon 8. desember). Ingen av disse endringene er committet.

Engangsklonen i scratchpad-mappa for den tekniske kontrollen er ryddet for sitt Docker-volum og -container, men selve klone-mappa (en vanlig klone av `main`, ingen unike data) ligger fortsatt i scratchpad-mappa, som tømmes av systemet uavhengig av denne økta.

## 2026-12-08 kl. 13:40 — Mounia-03

### Oppgave
Brukeren godkjente testresultatet og dokumentasjonen, godkjente sletting av bare de to avtalte testmappene på Desktop (etter kontroll av de nøyaktige stiene, uten å røre hovedprosjektets databasevolum), ba om kontroll av at dokumentasjonen tydelig skiller den uavhengige brukertesten fra den KI-utførte databasekontrollen (inkludert Compose-overstyringen, forhåndsinstallerte verktøy og alle prosessavvik), ba om at alle relevante logger ferdigstilles (inkludert KI-styringsloggen), om forberedelse av en maskert sesjonseksport, og om at dokumentasjonen føres på en egen gren — ikke direkte på `main` — med en samlet statusrapport lagt fram før godkjenning til commit. Ingen push, PR eller `/clear`.

### Plan
- Kontrollere de nøyaktige Desktop-stiene (ingen symlenker, bare en klone i hver) før sletting, og bekrefte hovedprosjektets volum uberørt etterpå.
- Lese gjennom qa-logg.md, statustabell.md, issues.md og arbeidsloggen for å bekrefte at skillet mellom brukertest og KI-kontroll, Compose-overstyringen og alle prosessavvik faktisk står der — og legge til en samlet, nummerert prosessavvik-liste og en opprydningsnotis der det manglet.
- Legge til et nytt tilfelle i KI-styringsloggen for compose-overstyringsfeilen (tilfelle 70).
- Opprette en dokumentasjonsgren (`docs/avslutning-forbedring-3`) i stedet for å committe på `main`.
- Legge fram samlet status i chatten før commit.

### Resultat
Testmappene `~/Desktop/sm2-test-2026-12-07/` og `~/Desktop/sm2-test-2026-12-08/` er slettet, etter at de nøyaktige stiene ble kontrollert (`ls -la` på hver, ingen symlenker, bare én `G40-lyamouri`-klone i hver). Hovedprosjektets databasevolum (`g40-lyamouri_pgdata`) og container (`g40-lyamouri-db-1`) bekreftet uberørt umiddelbart etter slettingen.

Dokumentasjonen er kontrollert og utvidet: qa-logg.md fikk en samlet, nummerert «Prosessavvik»-liste (navnekollisjonen og compose-overstyringsfeilen) og en opprydningsnotis med de nøyaktige stiene; issues.md og arbeidsloggen er rettet fra «venter på godkjenning» til at slettingen faktisk er utført; KI-styringsloggen fikk tilfelle 70 (den feilaktige antakelsen om at `compose.override.yaml` erstatter i stedet for å slå sammen `ports`-lister, funnet av Claude selv ved at kommandoen faktisk ble kjørt og feilmeldingen lest, ingen skade på hovedprosjektet); `docs/sporbarhet.md` fikk en ny seksjon «Forbedring 3» (spesifikasjon, PR #83, CI, begge lagrede øktene, sesjonsloggen, KI-styringstilfellene 69 og 70, og SM-2-statusen), etter samme mal som Forbedring 1 og 2.

Brukeren kjørte `/export sm2-2026-12-08.txt`; filen havnet i prosjektroten (8619 linjer). Claude telte treffene før maskeringen uten å skrive ut verdiene: 10 forekomster av full prosjektmappe-sti, 17 av bart brukernavn, 14 av den midlertidige scratchpad-stien (tre av dem brutt over linjeskift, to ulike UUID-er — én fra en tidligere `compact`, én fra bakgrunnsoppgaver denne økta), og ingen UUID-er på egen linje, e-postadresser, private IPv4-adresser eller nøkkelblokker. Kontrollert spesifikt at sensorveiledningens fulltekst ikke følger med: 0 treff på mønstre som ville indikert et kopiert utdrag (f.eks. «Kriterium N»); ett avsnitt nevner at en tidligere, nå slettet temp-fil («sensor.txt») en gang inneholdt hele veiledningsteksten (kjent fra KI-styringstilfelle 68), men selve teksten står ikke i eksporten. Stiene ble maskert til `<prosjektmappe>`, `<midlertidig-mappe>` og `<bruker>`; de brutte stiene ble satt sammen før maskering, så filen har 5 færre linjer (8614). `/home/`- og `C:\Users\`-forekomster i filen er bare Claudes egen beskrivelse av søkemønsteret, som i tidligere eksporter, og er ikke maskert.

**Samme kjente feil som i forbedring-3-2026-12-07.txt, gjenfunnet fordi denne eksporten siterer den tidligere samtalen om feilen:** den automatiserte personvernstesten feilet først med 4 treff på den samme Windows-stiforklaringen med tre løse punktum der et personnavn ville stått (se qa-loggens forklaring for 2026-12-07), som selv matcher regelen for et personnavn. Rettet til samme `<navn>`-plassholderord som før, på alle fire stedene. `uv run pytest tests/test_traceability.py` ga deretter 32 bestått, exit 0. Den maskerte filen ligger i [`.logs/mounia-03/sessions/sm2-2026-12-08.txt`](../.logs/mounia-03/sessions/sm2-2026-12-08.txt); den rå filen er slettet og bekreftet borte. Gjenbrukte allerede beståtte resultater (full `uv run pytest`, Ruff) fra tidligere i denne seksjonen i stedet for å kjøre dem på nytt, slik brukeren ba om.

### Åpne punkter
- Dokumentasjonsgrenen (`docs/avslutning-forbedring-3`) er opprettet; commit gjenstår og venter på brukerens godkjenning (se den samlede statusrapporten i chatten).
- Push og pull request for Forbedring 3-oppfølgingen er fortsatt ikke gjort; venter på egen godkjenning.
- Windows-delen av SM-2 (D-3) er fortsatt ikke testet.
- Windows-delen av SM-2 (D-3) er fortsatt ikke testet.
- Ett utsatt funn fra reviewrunde 0 er ført i `deferred-work.md`: ingen instruks noe sted om hvordan en fullstendig nybegynner fysisk åpner et terminalvindu i utgangspunktet.

## 2026-12-08 kl. 19:30 — Mounia-03

### Oppgave
Etter at dokumentasjons-PR #84 var flettet, ba brukeren om å gjennomføre de seks resterende nødvendige manuelle testene fra «Manuell runde» i `issues.md`, i et nytt isolert testmiljø uten å påvirke hovedprosjektet.

### Plan
- Klonet `main` fra `ddca850` inn i en scratchpad-mappe (`prognose-manual-test`), med unikt `COMPOSE_PROJECT_NAME`, eget volum og port 15434; bekreftet med `git diff --stat` at `src/`, `tests/`, `README.md`, `reference/`, `data/`, `compose.yaml`, `pyproject.toml` og `uv.lock` er uendret siden `4420105` (SM-2 test 2s commit).
- Migrert (17 migreringer) og seedet («2 bedrifter med 62 produkter og 5016 salgsuker»), startet `runserver` på `127.0.0.1:8010`, senere midlertidig bundet til Mac-ens lokalnettsadresse (`PROGNOSE_LAN_HOST=192.168.10.137`, den dokumenterte AD-13-mekanismen, ingen fil endret) for iPhone-testen.
- Brukeren utførte selv testene 1–6 i nettleseren (test 1 krevde en omstart av testmiljøets database og server mellom to steg, utført av Claude på brukerens signal) og rapporterte resultatene.
- Da test 5 viste et avvik, undersøkte Claude rotårsaken ved kodelesing (ingen kodeendring) og la fram en vurdering, en minimal rettingsplan og et spesifikasjonsutkast for godkjenning.
- Etter brukerens avgjørelse: dokumenterte alle seks testpunktene, testdekningen, avviket, rotårsaken, den foreslåtte rettingen og brukerens begrunnelse for å utsette den, i QA-loggen, statustabellen, sporbarheten og `issues.md`, og avsluttet testmiljøet trygt.

### Resultat
- Fem av seks tester bestått: omstart med en innstilling endret i skjemaet (FR-4, FR-22, SM-5 — Sikkerhetsmargin 10 → 50 %, «11 → 17» bevart etter omstart, tilbakestilt); «Forklaring»-teksten i Safari på Mac (FR-26, SM-6); eksponentiell glatting og «holdt utenfor»-tilstanden på 10025 (FR-6, FR-16, FR-35, med forbehold om at tallet 21,0 for denne ad hoc-kombinasjonen ikke er uavhengig kontrollert mot regnearket); ingen automatisk zoom på ekte iPhone 13 (NFR-6); søk med tastatur og uten script (NFR-6, NFR-11); arbeidsark og diagram for fire produkter — 10012, 10025, 10004, 10040 — ved flere bredder og på ekte iPhone 13 (NFR-6, NFR-11).
- Test 5b (rulleposisjon i produktlisten etter Safaris tilbakeknapp ved 1366 × 768) ble reprodusert som et ekte avvik. En første hypotese (et gjenværende søkeord fra en tidligere deltest) ble forkastet ved en kontrollert gjentakelse i en ny Safari-fane med helt tomt søkefelt, som reproduserte avviket likt.
- Rotårsak identifisert av Claude ved kodelesing: `src/web/static/web/app.js` bruker én delt `sessionStorage`-nøkkel (`SCROLL_KEY`) for produktlisten, som finnes på to sider (`products.html` og `product.html`, samme delvisning `_product_list.html`). Når produktsiden forlates, kaller dens egen `pagehide`-lytter `rememberScroll()` på nytt og overskriver oversiktens korrekt lagrede posisjon med produktsidens egen, urelaterte sidelinje-verdi (som regel 0); oversikten finner deretter ingenting å gjenopprette.
- En minimal retting (bare `app.js` og dens testfil — erstatt den generelle `pagehide`-lagringen med målrettede klikk-lyttere på «forrige/neste produkt»- og «Start med …»-lenkene; ingen konsekvens for NFR-10, isolasjon eller annen funksjonalitet) ble spesifisert som et forslag til «Forbedring 4» og lagt fram for godkjenning.
- **Brukeren godkjente ikke Forbedring 4.** Avviket beholdes som en kjent, akseptert UX-begrensning under UX-DR36, fordi det ikke er et må-ha-krav i PRD-en. Rettingen er ført som et åpent, fremtidig forbedringspunkt i `issues.md` — ikke lukket, ikke forkastet.
  **Korrigering (2026-12-09):** denne klassifiseringen var upresis — se seksjonen for 9. desember under.
- Dokumentert i [`docs/qa-logg.md`](../../docs/qa-logg.md#2026-12-08--manuell-sluttkontroll-etter-pr-84-seks-nødvendige-tester-avviket-i-rulleposisjonen-rotårsak-og-utsatt-retting-nfr-6-nfr-11-ux-dr36-fr-4-fr-22-fr-6-fr-16-fr-26-fr-35-sm-5-sm-6-dr-9) (full testtabell og rotårsaksanalyse), [`docs/statustabell.md`](../../docs/statustabell.md) (nytt tillegg 8. desember, ingen status i tabellen endret), [`docs/sporbarhet.md`](../../docs/sporbarhet.md) (ny linje under Forbedring 3) og [`docs/arbeidslogg.md`](../../docs/arbeidslogg.md) (ny datert seksjon). I `issues.md` er seks testpunkter lukket med resultat (linjene 127, 129, 176, 177, 182, 206 og 213) og ett nytt, åpent forbedringspunkt lagt til for den utsatte rettingen.
- Testmiljøet avsluttet trygt: `docker compose -p prognose-manual-test stop` (container og volum bevart, ikke slettet) og `runserver`-prosessene avsluttet. Hovedprosjektets database (`g40-lyamouri-db-1`, port 15432) og Git-status (`main`, `ddca850`) kontrollert uendret under og etter hele runden.
- Ingen kodeendringer, commit, push, PR eller `/clear` er gjort i denne delen; venter på brukerens godkjenning, inkludert for commit av denne sesjonsloggen selv (gruppens egen regel om godkjenning per steg går foran skillens vanlige automatiske commit, se `CLAUDE.md`).

### Åpne punkter
- Det nye forbedringspunktet (rulleposisjonsrettingen i `app.js`, UX-DR36) venter på eventuell fremtidig godkjenning; ingen dato er lovet.
- Windows-delen av SM-2 (D-3) er fortsatt ikke testet.
- Dokumentasjonen fra denne runden (QA-logg, statustabell, sporbarhet, arbeidslogg, `issues.md` og denne sesjonsloggen) er ikke committet ennå og venter på brukerens godkjenning.

## 2026-12-09 kl. 16:45 — Mounia-03

### Oppgave
En uavhengig kildekontroll (sensorveiledningen, begge lærertilbakemeldingene, PRD, `epics.md`) viste at 8. desember-beslutningen om å utsette rulleposisjonsrettingen var basert på en upresis kravklassifisering (UX-DR36 er en delklausul i et Must-prioritert akseptansekriterium, Story 2.11 — ikke en fri bør-ha-detalj). Brukeren omgjorde utsettelsen og ba om å bygge, reviewe og verifisere rettingen («Forbedring 4») etter full BMAD-prosess, og deretter avslutte med dokumentasjon, separate commits, maskert sesjonseksport, personvernkontroll og forberedelse til push/PR.

### Plan
- `bmad-build`: spesifikasjon (`spec-improvement-4-rulleposisjon-i-produktlisten.md`) lagt fram og godkjent, deretter bygget i tre iterasjoner med tre reviewrunder (blind-hunter, edge-case-hunter, verification-gap) mellom hver, alle skrivebeskyttet, tregrunnlag-kontrollsum før/etter.
- Da brukerens eget manuelle regresjonstest av den ferdige iterasjon 2-koden avdekket et nytt, reelt avvik (listen hoppet likevel til toppen på 10025), ble det undersøkt med brukerens godkjenning av midlertidig, test-klone-bare diagnostikklogging (aldri i hovedprosjektet, aldri committet): to mekanismer ble funnet, én forkastet (en forurenset test — en gjenværende `?sok=`-adresse i nettleserhistorikken), én bekreftet og rettet (et samspill mellom den eksisterende bfcache-sikkerhetsmekanismen, AD-6/NFR-10, og listens egen lagring).
- Iterasjon 3 bygget, reviewet igjen (reviewerne instruert til å lese hele den berørte logikken i `app.js`, ikke bare diffen) og patchet etter et reviewfunn om at vakten også kunne undertrykke et eksplisitt klikk-til-valg.
- Et isolert testmiljø med den endelige, rene koden ble klargjort for brukerens manuelle sluttkontroll; CSS/JS-levering bekreftet med `curl`.
- Brukerens første manuelle sluttkontroll feilet på to produkter til tross for bekreftet korrekt serverlevering; undersøkt og forklart (sannsynligvis en gammel, hurtigbufret skriptfil i samme nettleserfane fra tidligere diagnostikkrunder — ikke endelig bevist).
- Brukeren ba Claude selv gjennomføre automatiserte nettlesertester med en ekte motor (WebKit via Playwright), uten å bruke eller lese brukerens private Safari-faner. Playwright ble installert isolert i en scratchpad-mappe (godkjent), og alle fire regresjonsscenarioene ble reprodusert — inkludert en direkte utsendt ekte `pageshow`-hendelse med `persisted: true`, siden Playwrights `goBack()` ikke utløser dette i dette miljøet.
- Brukerens andre manuelle sluttkontroll, etter å ha tømt Safaris buffer, besto. Spesifikasjonen ble lukket (`status: 'done'`).
- Dokumentasjonen (QA-logg, statustabell, sporbarhet, `issues.md`, arbeidslogg og denne sesjonsloggen) oppdatert for iterasjon 3, inkludert daterte korrigeringer (ikke omskriving) av de seks stedene som tidligere sa «ikke et må-ha-krav».

### Resultat
- Spesifikasjon: `_bmad-output/implementation-artifacts/spec-improvement-4-rulleposisjon-i-produktlisten.md`, `status: 'done'`, tre iterasjoner, fullt Review Triage Log og Spec Change Log.
- Kode: `src/web/static/web/app.js` (et deteksjonssignal for produktsiden, `#valgt-produkt`, og et undertrykkingsflagg for bfcache-samspillet, plassert kun ved `pagehide`-registreringen etter reviewpatchen) og `tests/test_app_shell.py` (48 tester, opp fra 45). 2103 i full pakke bestått, Ruff grønn — kjørt uavhengig av byggesubagenten flere ganger.
- Manuell verifisering: Safari, 1366 × 768, ekte, bestått (produkt 10025, ny fane, tomt søkefelt, bekreftet adresse uten `?sok=`, bekreftet visuelt med skjermbilder). Ingen andre nettlesere eller skjermbredder er verifisert for denne rettingen.
- Automatisert verifisering: fire scenarioer bestått i en ekte WebKit-motor (Playwright, installert i `/private/tmp/claude-501/s/747035291973/scratchpad/playwright-forbedring4/`, ikke en del av prosjektets avhengigheter), inkludert en faktisk utløst bfcache-hendelse mot `app.js`s egen, urørte kode. Denne evidensen er ikke identisk med ekte Safari, men gjenbrukt for scenario 2–4 i stedet for å gjenta alt manuelt.
- Dokumentasjon: ny, datert QA-logg-oppføring 9. desember (full hendelseskjede, forkastede hypoteser, reviewfunn, prosessavvik, begrensninger), tillegg i statustabellen, ny «Forbedring 4»-seksjon i `docs/sporbarhet.md`, ny datert seksjon i arbeidsloggen, `issues.md`-forbedringspunktet lukket med `[x]`, og daterte korrigeringer (ikke sletting) av de seks tidligere «ikke et må-ha-krav»-setningene.
- **Prosessavvik, dokumentert ærlig:** byggingen (commits `62f892a` og `bea6eb5`) skjedde direkte på lokal `main`, ikke på en dedikert forbedringsgren som i Forbedring 1–3. Rettet opp før push ved å opprette grenen `forbedring/4-rulleposisjon-i-produktlisten` fra nåværende `main`-posisjon (`bea6eb5`), uten å miste noen lokale commits.
- Iterasjon 3 committet separat på den nye grenen: kode `cff0b4785532227a301791353781b112fcebfc72`, spesifikasjon med reviewfunn `7c0c53f99057cbf6b7d5a1bcda4d8c23785ffe6b`, dokumentasjon `6a7344410a4614feeee74accd246454fc9ec3d53`.
- Sesjonseksport: brukeren kjørte `/export forbedring-4-2026-12-09.txt` (18 545 linjer, i prosjektroten). Personvernkontroll gjennomført (telling før maskering, ingen verdier skrevet ut): prosjektmappe-sti, bart brukernavn og to midlertidige scratchpad-stier (fem brutte linjeskift, to UUID-er, satt sammen før maskering) — maskert til `<prosjektmappe>`, `<bruker>` og `<midlertidig-mappe>`. 0 e-poster, 0 frittstående UUID-er, 0 nøkkelblokker. «Kriterium N»-forekomster kontrollert og bekreftet å være Claudes egen omskrevne vurdering, ikke sensorveiledningens ordlyd. Lagret som [`.logs/mounia-03/sessions/forbedring-4-2026-12-09.txt`](sessions/forbedring-4-2026-12-09.txt); ingen umaskert kopi finnes (maskert i filen direkte, så flyttet). Detaljert tellelogg i QA-loggens «Sesjonseksport og personvernkontroll»-avsnitt (9. desember).
- Ingen push, PR eller `/clear` utover det brukeren uttrykkelig har godkjent for hvert steg.
- **Push og PR (godkjent).** Grenen pushet, PR [#85](https://github.com/IBE160-2026/G40-lyamouri/pull/85) opprettet med fullstendige commit-hash-permalenker. CIs «Tests and Ruff» feilet først på samme kjente, selvoppfyllende `C:\Users\<navn>`-bug (med tre løse punktum i stedet for plassholderen) som i to tidligere eksporter (DR-9, se QA-loggen) — rettet i sesjonseksporten, `uv run pytest` (32 i `test_traceability.py`, 2103 i full pakke) og Ruff bekreftet grønt på nytt, pushet som en ny commit. Rettingens egen beskrivelse gjeninnførte samme mønster i ny dokumentasjonstekst — rettet på nytt i en andre commit, samme kontrollrutine kjørt igjen. CI grønn på begge jobber etterpå.
- **Fletting og avslutning (godkjent).** PR #85 flettet med en vanlig merge-commit: `d7112cfeb551bd5672ab571a95c3500a3f215a99`. CI grønn på PR-en og på `main` etter fletting. Lokal `main` synkronisert med et rent fast-forward (`bea6eb5` → `d7112cf`), ingen commits eller historikk tapt, bekreftet 0/0 mot `origin/main`. Alle 11 rapporterte permalenker (åtte commit-hasher, PR-lenken, to CI-kjøringslenker) kontrollert på nytt og ga HTTP 200 både før og etter at `forbedring/4-rulleposisjon-i-produktlisten` ble slettet lokalt og på `origin` — kun denne grenen, bekreftet fraværende etterpå. Hovedprosjektets database kontrollert uendret («healthy») gjennom hele avslutningen. Læringspunktet om den tilbakevendende personvern-falske positiven er ført som et nytt, datert tilfelle (74) i KI-styringsloggen, med en konkret rutineendring for fremtidige eksporter.

### Åpne punkter
- Chrome, Firefox, Edge og alle skjermbredder utenom 1366 × 768 er ikke verifisert for denne rettingen (ført i `issues.md`).

## 2026-12-09 kl. 18:44 — Mounia-03

### Oppgave
Brukeren godkjente fletting av dokumentasjons-PR #86 etter den etablerte avslutningsrutinen, og ba deretter om en endelig leveransekontroll av hele Del 1 — alle sju sensorkriteriene, systematisk, med dokumentert evidens og ærlig markering av det som ikke er verifisert — før brukeren selv tar stilling til innlevering. Ingen funksjonsendringer, ingen nye prosjektfiler utover de to konkrete rettelsene brukeren godkjente, ingen `/clear`, og Del 2 skal ikke startes.

### Plan
- Bekrefte grønn CI på `main` og verifisere permalenkene for PR #86s fletting, før og etter sletting av arbeidsgrenen `docs/avslutning-forbedring-4`.
- Starte tre uavhengige, skrivebeskyttede underagenter: (A) teknisk leveransekontroll i en fersk, isolert klone; (B) kryssbekreftelse av det samme pluss dokumentasjon/prosess/personvern; (C) kravmatching mot sensorveiledning og lærertilbakemeldinger.
- Samle og syntetisere alle tre rapportene til én samlet status per kriterium.
- Med brukerens godkjenning: korrigere de tre historiske qa-logg-oppføringene om `tilbakemelding-product-brief.md`, og slette de tre allerede flettede grenene (behold den uflettede).
- Oppdatere QA-logg, sporbarhet, statustabell, `issues.md` og denne loggen.

### Resultat
- **PR #86 flettet og bekreftet (Forbedring 4 avsluttet).** Flettecommit `0816357264f6ddc5d75ace6a497d9aee2ef29e7d`. CI grønn på PR-en (kjøring 48319911828) og på `main` (kjøring 48321138785). Lokal `main` fast-forwardet rent, `d7112cf` → `0816357`.
- **Tre uavhengige undersøkelser gjennomført** (to i isolerte kloner — `prognose-leveransekontroll-del1` på port 15436 og `sensorsjekk-g40-lyamouri` på port 15999, begge revet ned etterpå; én kravmatching mot kildene). Fulgte README ordrett fra bunnen i begge klonene: oppsett, innlogging, kjerneflyten, omstart med bevart innstilling, bekreftelse på at ingen Claude-tilgang eller API-nøkkel trengs — alt bestått. 2103 tester gjenbrukt og uavhengig reverifisert i begge miljøene (2103 bestått, Ruff grønn).
- **Full rapport per kriterium** (prosess og KI-styring 30 %, funksjonalitet og omfang 20 %, kvalitetssikring 15 %, design og brukeropplevelse 10 %, kodekvalitet og arkitektur 10 %, README og kjørbarhet 10 %, ryddighet 5 %) står i [QA-loggens oppføring 9. desember](../../docs/qa-logg.md#2026-12-09--endelig-leveransekontroll-av-del-1-alle-sju-vurderingskriterier-tre-uavhengige-undersøkelser-ingen-reelle-leveransehindringer-funnet). **Konklusjon: ingen reelle leveransehindringer funnet.**
- **Lærerens tilbakemeldinger kontrollert på nytt:** ingen uadresserte punkter funnet i PRD- eller brief-tilbakemeldingen.
- **To mindre funn rettet, godkjent av brukeren:**
  1. Alle ti qa-logg-oppføringene for **story 3.1** (30. november) er kontrollert på nytt, ord for ord, for samme type kildepåstand om briefen: **ingen feil funnet der** — story 3.1s egne setninger om briefen gjelder innholdsdekning, ikke filens eksistens. Feilen fantes bare i oppføringene for **story 3.2** (nær linje 2315) og **story 3.3** (nær linje 2394 og 2448), som påsto feilaktig at `tilbakemelding-product-brief.md` «ikke finnes som fil i repoet». Filen har ligget i repoet siden commit `f93187b783c39ef5c9bbb4b6d4f97a20397d094d` (6. oktober 2026). Alle tre fikk et datert korrigeringsnotat; den opprinnelige teksten er bevart uendret. Ført som [tilfelle 75](../../docs/ki-styringslogg.md#75-en-kildepåstand-om-at-en-lærertilbakemelding-ikke-finnes-som-fil-i-repoet-gjentatt-tre-ganger-og-aldri-sann-funnet-av-en-uavhengig-undersøkelse-i-den-endelige-leveransekontrollen-9-desember-2026) i KI-styringsloggen.
  2. Tre allerede flettede grener slettet på `origin` (`fix/story-2-11-opprydding` `3f64bbdcb7bbb1eb9a76576d6c6f216567521e4e`, `story/1-6-generate-the-synthetic-seed-data` `7550f26ee12d324e6abe6f59843bcd356f775e24`, `story/2-11-go-through-the-weeks-products-and-find-a-product-quickly` `8a6de9ea746101348ace2664da17b141630580cf`): alle tre commit-permalenkene ga HTTP 200 før og etter sletting. Den uflettede grenen `story/1-1-project-skeleton` (`ffc934c849d188591b92c18ee092b83b1115cc27`) er beholdt uendret.
- KI-styringsloggen: nytt, datert tilfelle 75 (kildepåstanden om briefen, se over). Sesjonsloggen: denne seksjonen.
- `uv run pytest tests/test_traceability.py tests/test_links_and_status.py -q` ga 44 bestått etter alle dokumentasjonsendringene.
- Dokumentasjon oppdatert: ny QA-logg-oppføring (9. desember, «Endelig leveransekontroll»), nytt avsnitt i `docs/sporbarhet.md`, nytt tillegg i `docs/statustabell.md`, ny seksjon i `.logs/mounia-03/issues.md`, ny datert seksjon i `docs/arbeidslogg.md`, og denne loggseksjonen.
- **Prosessavvik dokumentert ærlig:** to av de tre undersøkelsene kjørte hver sin fulle test- og Ruff-pakke uavhengig av hverandre — ikke strengt nødvendig siden resultatet allerede var kjent fra CI, men ikke skjult.
- Ingen funksjonsendring, ingen commit, push eller PR er gjort for selve leveransekontrollens funn i denne delen av økten — brukeren ba om samlet status før det.

### Åpne punkter
- Innleveringstaggen er ikke laget, og navnet er ikke bestemt (`issues.md`, uendret).
- Den offisielle fristen på Canvas er ikke bekreftet av Claude (`issues.md`, `docs/sporbarhet.md`, uendret).
- README-hullene fra tidligere leveransekontroll (Node.js, Linux, at `runserver` holder terminalen opptatt) er fortsatt bare en anbefaling, ikke godkjent og ikke gjort.
- Refleksjonsrapporten (Del 2, 30 % av karakteren) er ikke startet og skal ikke startes uten en egen, separat instruks.
- Chrome, Firefox, Edge og alle skjermbredder utenom 1366 × 768 er fortsatt ikke verifisert for Forbedring 4s retting (uendret fra forrige seksjon).

## 2026-12-09 kl. 19:18 — Mounia-03

### Oppgave
Fortsettelse av forrige seksjon. Brukeren ba om å gjennomføre den avtalte maskerte sesjonseksporten (etter at `/export endelig-leveransekontroll-2026-12-09.txt` var kjørt), med maskering, personvernkontroll, testing, flytting og sletting av råfilen, og rapport av resultatet og gjenstående punkter — med godkjenning til commit, push og PR fortsatt avventet. Deretter meldte brukeren en offisiell avklaring fra læreren (frist, innleveringstag, WISEflow, 70/30-fordeling, publisering, API-nøkler, PRD-vurdering) og ba om at dokumentasjon og åpne punkter oppdateres, at de tidligere anbefalte README-rettingene (Node.js, Linux, `runserver`) godkjennes og gjennomføres etter etablert BMAD-rutine, og at ingen påstand om manuell verifisering av Windows eller andre nettlesere/skjermbredder gjøres. Ingen `/clear`, ingen start av Del 2, fortsatt venting på godkjenning før commit, push og PR.

### Plan
- Maskere den rå eksporten i prosjektroten direkte, telle personvernstreff før maskering uten å skrive ut verdiene, ta en sikkerhetskopi av den allerede maskerte filen, kopiere til `.logs/mounia-03/sessions/`, kjøre `tests/test_traceability.py` på den maskerte filen før noe ble skrevet om funnet (tilfelle 74s rutine), rette eventuelle treff, slette råfilen og sikkerhetskopien etter verifisering.
- Dokumentere eksportrunden i QA-loggen; rette en ny, selvoppfyllende forekomst av samme Windows-sti-mønster som oppsto i selve dokumentasjonsteksten om funnet.
- Oppdatere `docs/statustabell.md`, `docs/sporbarhet.md` og `.logs/mounia-03/issues.md` med lærerens avklaring; lukke de åpne punktene den faktisk løser (innleveringstaggen, README-gapet) og dele opp det som bare er delvis besvart (forelesningsspørsmålene).
- Kontrollere README-gapet mot kildekoden før bygging; bygge bare det som faktisk mangler.

### Resultat
- **Sesjonseksport ferdigstilt.** Råeksporten (21 390 linjer) maskert direkte i prosjektroten til `<prosjektmappe>`, `<bruker>` og `<midlertidig-mappe>` (inkludert to brutte UUID-mønstre over linjeskift, og seks spredte fragmenter av samme sesjons-ID som den første literal-streng-maskeringen ikke fanget — løst med et globalt søk på selve 12-tegns sesjons-ID-en). `tests/test_traceability.py` på den maskerte filen fanget en fjerde forekomst av det kjente, selvoppfyllende `C:\Users\`-mønsteret (tilfelle 74), denne gangen før commit og før noe ble skrevet om funnet — rettet med navn-plassholderen, 32 bestått. Filen ligger som [`.logs/mounia-03/sessions/endelig-leveransekontroll-2026-12-09.txt`](sessions/endelig-leveransekontroll-2026-12-09.txt) (21 379 linjer); råfilen og den midlertidige sikkerhetskopien i scratchpad-mappen er slettet, bekreftet med `ls`. Dokumentert i QA-loggens «Sesjonseksport og personvernkontroll»-avsnitt (9. desember).
- **Samme mønster gjenoppstod en femte gang, i selve dokumentasjonsteksten om funnet** (qa-logg.md beskrev det kjente Windows-stimønsteret — `Users\` fulgt direkte av tre løse punktumtegn i stedet for et navn — ved å skrive det ut i sin egen triggende form) — fanget av `tests/test_traceability.py` på selve qa-logg.md etter skriving, rettet ved å beskrive mønsteret i ord i stedet for å skrive det ut. `uv run pytest tests/test_traceability.py tests/test_links_and_status.py -q` ga 44 bestått etterpå.
- **Lærerens offisielle avklaring dokumentert** (oppgitt av brukeren, ikke selv kontrollert av Claude mot Canvas eller WISEflow): frist 15. desember 2026; kodebasen kun på GitHub; **læreren oppretter innleveringstaggen selv**; refleksjonsrapporten leveres som Markdown i WISEflow, personlig, egne ord; 70/30-fordelingen er brukerens egen tolkning; publisering bekreftet unødvendig (DR-10); API-nøkler skal ikke lastes opp, bare dokumenteres; appen vurderes særlig mot PRD-kravene. Ført i `docs/statustabell.md`, `docs/sporbarhet.md` og `docs/qa-logg.md` (ny oppføring, 9. desember).
- **Tre punkter i `issues.md` oppdatert:** README-gapet og innleveringstaggen lukket med `[x]`; forelesningsspørsmålene delvis besvart (sensors operativsystem/Docker og «proposal» fortsatt ubesvart).
- **README-funnet (tilfelle 76):** en kildekontroll (`git log -S` mot README.md) viste at alle tre anbefalte faktaene (Node.js, Linux, `runserver` holder terminalen opptatt) allerede var skrevet inn 7. desember 2026 i commit `ab194c3`, som et sideeffekt av Forbedring 3s README-omskriving — ett døgn etter at gapet ble funnet 6. desember. Ingen ny README-tekst var nødvendig. Lagt til én regresjonstest, `tests/test_readme.py::test_the_readme_names_node_linux_and_that_runserver_keeps_the_terminal_busy`, bygget direkte av hovedøkta — et begrunnet avvik fra bygging-via-underagent, siden ingen designbeslutning var nødvendig, bare en test som låser allerede godkjent, allerede committet innhold. `uv run pytest tests/test_readme.py` ga 28 bestått (opp fra 27). Ført som [tilfelle 76](../../docs/ki-styringslogg.md#76-et-åpent-punkt-som-ba-om-en-retting-som-allerede-var-gjort-tre-dager-tidligere-funnet-ved-en-kildekontroll-9-desember-2026) i KI-styringsloggen.
- Ingen påstand om manuell verifisering av Windows eller andre nettlesere/skjermbredder er gjort, som instruert.
- `git status --short` viser nøyaktig de forventede endrede filene (sju dokumentasjons-/loggfiler og en testfil), pluss den nye, maskerte eksportfilen; ingen uventede endringer.
- Ingen commit, push eller PR er gjort i denne delen av økten — venter fortsatt på brukerens godkjenning.

### Åpne punkter
- Forelesningsspørsmålene om sensors operativsystem/Docker og «proposal» er fortsatt ubesvart (`issues.md`, uendret).
- Refleksjonsrapporten (Del 2, 30 % av karakteren) er ikke startet og skal ikke startes uten en egen, separat instruks.
- Chrome, Firefox, Edge og alle skjermbredder utenom 1366 × 768 er fortsatt ikke verifisert for Forbedring 4s retting (uendret).
- Windows er fortsatt ikke testet (uendret).
- Innleveringstaggen opprettes av læreren, ikke av gruppen — ingen handling for gruppen på dette punktet.
