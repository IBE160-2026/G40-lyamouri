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
- Ett utsatt funn fra reviewrunde 0 er ført i `deferred-work.md`: ingen instruks noe sted om hvordan en fullstendig nybegynner fysisk åpner et terminalvindu i utgangspunktet.
