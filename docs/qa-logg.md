# QA-logg

QA-loggen oppfyller DR-9 og NFR-4 i PRD-en:
- Hver feil i KI-generert kode eller tekst som en test, referanseregnearket, en gjennomgang eller en manuell test finner, føres med hvordan den ble funnet, rettingen og commiten eller pull requesten.
- Personvernkontrollen av hele Git-historikken føres her, og den gjentas på siste commit før innlevering.
- Den manuelle sjekklisten på siste commit føres her.

**Plassering.** PRD-en lar arkitektursteget fastsette mappene (DR-2). Fila ligger i `docs/` sammen med de andre prosessdokumentene, slik den arkiverte arkitekturen fra 8. november bestemte. Arkitekturspinen fra 17. november bekrefter plasseringen.

**Tidligere funn.** Feilene i KI-generert tekst og kode fra planleggingsfasen står i oppføringen [2026-11-20 – Feil i KI-generert tekst og kode fra planleggingsfasen](#2026-11-20--feil-i-ki-generert-tekst-og-kode-fra-planleggingsfasen-dr-9), hver med kilden sin. [Innledningen til KI-styringsloggen](ki-styringslogg.md) forklarer hvordan planleggingsfasen er dokumentert.

## 2026-11-16 – Git-forfatteridentiteter i historikken (NFR-4)

**Hvordan det ble funnet.** Mangelen ble først oppdaget i UX-arbeidet 15.–16. november: Git hadde ikke navn og e-post satt i skallet Claude brukte, så commitene fikk identiteten macOS lager automatisk. 16. november kartla Claude forfatteridentitetene på alle grener, `main` og taggen `archive/story-1-1-project-skeleton`.

**Funn.** Forfatteridentitetene i historikken 16. november 2026:

| Identitet | Commits | Vurdering |
|---|---|---|
| Automatisk fra macOS: fullt navn, macOS-brukernavn og maskinnavn. Ett av de to maskinnavnene inneholder fornavnet. | 61 | Bryter NFR-4: fullt navn og lokale maskindata |
| Flettingen av PR #2 på GitHub: GitHub-navnet og skoleadressen | 1 | Bryter NFR-4: e-postadresse |
| Lærerens egne commits, med lærerens navn og skoleadresse | 6 | Tillatt: lærerens egen identitet |
| `Mounia-03` med GitHubs noreply-adresse | alle fra `6245a0a` | I orden |

Adressene og maskinnavnene står ikke her, fordi filene ikke skal ha personopplysninger (NFR-4).

Filene på alle grener og i hele historikken har ingen lokale stier, e-postadresser, nøkler eller tokens. Navnet i medlemslisten i README, personaen «Mounia» og «Mounia-03» i BMAD-konfigurasjonen er vurdert som tillatt. Det gamle brukernavnet i sesjonsloggene, som er første del av en privat e-postadresse, er fjernet fra filene. Det står fortsatt i eldre versjoner av loggene og i commit-meldingen til `6245a0a`.

**Retting.**
- Git-identiteten er satt lokalt i repoet til `Mounia-03` med GitHubs noreply-adresse. Alle commits fra og med `6245a0a` har den.
- Sesjonsloggene er flyttet til `.logs/mounia-03/`, og det gamle brukernavnet er fjernet fra overskriftene (`6245a0a`).

**Beslutning: historikken bevares.** Gamle commits er ikke endret, av fire grunner:
1. Omskriving krever force-push av `main` og de andre grenene, også av flettingen av PR #2 og lærerens commits.
2. Alle commit-hashene som PRD-en, UX-en, arkivet, arbeidsloggen og sesjonsloggene viser til, ville slutte å virke. Det bryter sporbarheten som DR-5 og DR-8 krever.
3. Taggen `archive/story-1-1-project-skeleton` og pull requestene #1 og #2 på GitHub viser til de gamle commitene.
4. Opplysningene er lite sensitive. Navnet står allerede i medlemslisten i README, og ingen passord, nøkler eller tokens er eksponert.

Beslutningen ble tatt 16. november 2026, etter Claudes anbefaling.

**Gjenstår.**
- Slå på «Keep my email addresses private» på GitHub, så flettinger på GitHub ikke bruker skoleadressen igjen.
- Sette samme Git-identitet i andre kloner av repoet.
- Gjenta personvernkontrollen av hele historikken på siste commit før innlevering, og føre resultatet her (NFR-4).

## 2026-11-17 – Test av lokal PostgreSQL med Docker Compose (SM-2, NFR-1, NFR-8)

**Hvorfor.** Brukeren bestemte i arkitektursteget at Prognose skal bruke PostgreSQL både lokalt og publisert. Løsningen med Docker Compose skulle testes før arkitekturen ble godkjent (FR-4, AD-14 i arkitekturspinen).

**Oppsett.**
- macOS 15.6.1 på Apple M1 med 8 GB minne. Ingen nettleser var med, fordi bare databasen og tilkoblingen ble testet.
- Docker Desktop 4.99.0, lastet ned fra Dockers offisielle kilde. Fila var hel, appen er signert av Docker Inc og notarisert av Apple, og den krever macOS 14.0 eller nyere.
- Docker-motor 29.9.3 og Docker Compose v5.7.0.
- En midlertidig `compose.yaml` utenfor prosjektet med de samme innstillingene som arkitekturen: `postgres:18.7`, porten `127.0.0.1:15432`, ingen passord, et navngitt volum og en helsesjekk.
- Python 3.13 med Django 5.2.19 og psycopg 3.3.9, installert med uv.

**Resultat.**

| Kontroll | Resultat |
|---|---|
| `docker compose up -d --wait` første gang, med nedlasting av imaget (167 MB) | klar etter 17 sekunder |
| Omstart uten nedlasting (`--pull never`) | klar etter 3 sekunder |
| Tilkobling fra Python | virker uten passord; porten lytter bare på `127.0.0.1` |
| Database og tegnsett | PostgreSQL 18.7 med UTF-8; æ, ø og å kom riktig tilbake |
| Django 5.2.19, `migrate` | 15 migreringer på 0,15 sekunder |
| 10 400 salgsuker (2 bedrifter × 50 produkter × 104 uker) | lagret på 0,17 sekunder; 5 200 lest på 0,01 sekunder |
| Data etter omstart | alt fantes fortsatt |
| Minne | PostgreSQL 30 MB; Docker og den virtuelle maskinen rundt 550 MB; grensen er 4 GB, og Mac-en hadde 33 % ledig minne |
| `uv sync --locked` på en tom maskin: Python 3.13 og alle pakkene | 3,7 sekunder |
| uv uten nett (`UV_OFFLINE=1`) | `uv run` og `uv sync --locked` virket |

Testcontaineren, volumet og de midlertidige filene ble slettet etterpå. Imaget `postgres:18.7` (701 MB) ligger fortsatt i Docker.

**Ikke gjennomført.**
- **Oppstart uten nett med Docker Desktop:** ikke testet. Claude Code trenger nett, så testen kunne ikke kjøres mens Claude arbeidet. Omstarten viste at Docker ikke trengte å laste ned noe, men Docker Desktop selv ble ikke startet uten nett.
- **Oppsett på Windows (x64) med Docker Desktop:** ikke testet, fordi økten ikke hadde noen Windows-maskin.

**Gjenstår.** Begge testene kjøres i første story og på nytt på siste commit (DR-9, SM-2). (Merknad 21. november: testene på Windows og uten nett er nå story 1.3.) (Merknad 22. november: oppstarten uten nett med Docker Desktop passerte på macOS, og oppsettet på Windows er bare testet uten Docker; se [oppstart uten nett på macOS](#2026-11-22--oppstart-uten-nett-på-macos-story-13-nfr-1-sm-2-dr-9) og [oppsettet på Windows](#2026-11-22--oppsettet-på-windows-story-13-sm-2-nfr-1-dr-1-d-3).)

## 2026-11-20 – Første oppsett på macOS fra en ren kopi (Story 1.1; NFR-1, NFR-3, SM-2)

**Hvorfor.** Story 1.1 krever at det første oppsettet på macOS føres med dato, Docker Desktop-versjon, resultat og tid. Oppsettet fulgte de fem kommandoene under «Kom i gang» i README.

**Oppsett.**
- Claude Code kjørte oppsettet tre ganger samme dag, med de samme kontrollene: to ganger før rettingene fra kodegjennomgangen, og én gang etter, på de endelige filene. Ingen person kjørte det.
- macOS 15.6.1 på Apple M1 med 8 GB minne.
- Docker Desktop 4.99.0 med Docker-motor 29.9.3 og Docker Compose v5.7.0. Imaget `postgres:18.7` lå allerede i Docker etter testen 17. november, så det ble ikke lastet ned.
- uv 0.12.13. Python 3.13.15 var installert fra før, og pakkene lå i uv sin lokale hurtigbuffer.
- En midlertidig kopi utenfor repoet med bare filene som skal committes, altså uten `.venv`, `.env` og `.secret_key`. Kopien fikk sitt eget Compose-prosjekt og volum, og begge ble slettet etterpå. Databasen til repoet var stoppet mens kopien kjørte, fordi begge bruker porten 15432.
- Klient: `curl` 8.7.1 mot `http://127.0.0.1:8000/`, og `lsof` for adressene appen og databasen lyttet på. Ingen nettleser var med.

**Resultat.**

| Kommando | Resultat | Kjøring 1 (sekunder) | Kjøring 2 (sekunder) | Kjøring 3 (sekunder) |
|---|---|---|---|---|
| `docker compose up -d --wait` | databasen var klar («healthy») | 3,1 | 2,8 | 2,8 |
| `uv sync --locked` | lagde `.venv` og installerte de 14 låste pakkene; `uv.lock` var uendret | 0,2 | 0,2 | 0,2 |
| `uv run python src/manage.py migrate` | 16 migreringer, den siste `web.0001_initial` | 3,0 | 2,7 | 2,6 |
| `uv run python src/manage.py load_seed` | «Lagde .secret_key med en ny hemmelig nøkkel.»; fila kan bare leses av eieren (modus 600) | 0,2 | 0,2 | 0,3 |
| `uv run python src/manage.py runserver --insecure` | systemsjekken fant ingen feil, og appen svarte på første forespørsel | 1,0 | 1,1 | 1,1 |
| Totalt, fra første kommando til første svar | | 7,8 | 7,2 | 7,2 |

Alle tre kjøringene ga de samme resultatene. Totalen er litt større enn summen av stegene (7,5, 7,0 og 7,0 sekunder), fordi den også tar med tiden mellom kommandoene.

| Kontroll | Resultat |
|---|---|
| `curl http://127.0.0.1:8000/` | status 200, med `<html lang="nb">` og ordmerket «Prognose» |
| `lsof` på porten 8000 | appen lyttet bare på `127.0.0.1:8000` |
| `lsof` på porten 15432 | Docker Desktop lyttet bare på `127.0.0.1:15432` |
| Passord i databasen | rollen `prognose` har ikke lagret passord |
| Virtuelt miljø, `.env`, nøkkel og redigering av filer | ingen av stegene trengte noe av dette |

Tidene er lavere enn ved et første oppsett på en ny maskin, fordi imaget, Python og pakkene allerede lå lokalt. Testen 17. november målte 17 sekunder for `docker compose up -d --wait` med nedlasting av imaget.

**Gjenstår.**
- Brukeren sjekker `/` i Safari i responsiv visning ved 320 px, 390 × 844 og 820 × 1180 før pull requesten. (Gjort 20. november og på nytt 21. november, se [responsiv visning i Safari](#2026-11-20-og-2026-11-21--responsiv-visning-av-startsiden-i-safari-story-11-nfr-6-ux-dr7).)
- De fem kommandoene kjøres på nytt fra en `git clone` av den pushede grenen før pull requesten flettes. (Gjort 21. november, se [klonetesten fra GitHub](#2026-11-21--klonetest-fra-github-story-11-nfr-1-nfr-3-sm-2).)
- Tidtakingen av hele oppsettet fra klonen, utført av en person (SM-2), hører til Story 4.1 og 4.4.
- Oppsett på Windows x64 og oppstart uten nett hører til Story 1.3. (Oppstarten uten nett på macOS er gjort 22. november, med Docker Desktop helt avsluttet i kjøring 2, se [oppstart uten nett på macOS](#2026-11-22--oppstart-uten-nett-på-macos-story-13-nfr-1-sm-2-dr-9). Oppsettet på Windows er bare testet uten Docker, se [oppsettet på Windows](#2026-11-22--oppsettet-på-windows-story-13-sm-2-nfr-1-dr-1-d-3).)

## 2026-11-20 – Feil i KI-generert kode og tekst fra reviewen av story 1.1 del A (DR-9)

**Hvordan det ble funnet.** Claude Code skrev koden, testene og tekstene i story 1.1 del A med `bmad-build`. Før første commit gikk tre uavhengige KI-granskere gjennom diffen: Blind Hunter, Edge Case Hunter og Verification Gap. Claude kontrollerte hvert funn mot koden og gjenskapte de som kunne testes. Ruff fant i tillegg én feil under implementeringen. Alle 35 funnene står med vurdering og begrunnelse under «Review Triage Log» i `_bmad-output/implementation-artifacts/spec-1-1-start-prognose-locally-from-a-fresh-clone.md`. Av dem ble 20 rettet, 2 utsatt og 13 avvist.

**Feilene som ble rettet.** Alle ble rettet før første commit og ligger i `93c9147`.

| Feil | Funnet av | Retting |
|---|---|---|
| En kommentar etter en tom verdi i `.env`, for eksempel `PROGNOSE_LAN_HOST=   # fylles ut`, ble lest som verdien, så innstillingene stoppet | Blind Hunter og Edge Case Hunter; gjenskapt | En verdi uten anførselstegn som starter med `#`, teller som tom |
| `export PROGNOSE_DEBUG=1` i `.env` ble lagret under et annet navn og oversett uten melding | Blind Hunter og Edge Case Hunter; gjenskapt | `export` foran navnet fjernes |
| En `.env` eller `.secret_key` som ikke kan leses som fil, for eksempel en mappe, ga en engelsk traceback i stedet for en norsk melding | Blind Hunter og Edge Case Hunter; gjenskapt | En norsk `ImproperlyConfigured` som sier hva som må rettes |
| Et `#` i passordet i `DATABASE_URL` ga den villedende meldingen «ugyldig vert eller port», og ingenting sa at parametere etter `?` ikke brukes | Blind Hunter og Edge Case Hunter; gjenskapt | Feilmeldingen og `.env.example` forklarer prosentkoding, og `.env.example` sier at parametere ikke brukes |
| En `DJANGO_SETTINGS_MODULE` som var eksportert for et annet prosjekt, vant over `prognose.settings` i `manage.py` og pytest | Edge Case Hunter; gjenskapt | `manage.py` og pytest bruker alltid `prognose.settings` |
| `requires-python` tillot nyere Python enn 3.13, og ingenting håndhevet minsteversjonen av uv som README oppgir | Blind Hunter | `requires-python = "==3.13.*"` og `required-version = ">=0.12.13"`; `uv.lock` er låst på nytt |
| Tre testhull: et passord kunne lekke gjennom en kjedet feil, dekodingen av bruker og databasenavn var ikke testet, og README-kommandoen `runserver --insecure` var ikke testet | Verification Gap, med mutasjonstester | Nye testtilfeller og `tests/test_start_command.py` |
| BOM-testen kunne ikke oppdage en feil, og BOM-tegnet var usynlig i kildekoden | Blind Hunter; bekreftet | En `KEY=VALUE`-linje rett etter BOM, og BOM skrevet som `"\ufeff"` |
| To tester lovet mer enn de sjekket, eller viste til feil beslutning (AD-11 for svaret 405) | Blind Hunter | Navnene og docstringene beskriver det testene sjekker |
| README og QA-loggen sa ikke hva som er testet, hvilken database testene bruker eller hva Ruff sjekker, og QA-loggen manglet én kjøring | Blind Hunter | Tekstene er rettet |
| `REQUIRED_FIELDS` i `web.Company` var en liste, som Ruff flagget (RUF012) | Ruff under implementeringen | Endret til en tuppel |

**Kjente feil som ikke ble rettet.** Reviewen bekreftet også disse feilene, men de ble avvist, fordi de er lite sannsynlige i vanlig bruk og rettingen ville gitt mer kode, eller fordi en senere story eier dem. Begrunnelsene står under «Review Triage Log» i spesifikasjonen, og BMAD Code Review 21. november beholdt vurderingene.

| Feil | Funnet av | Hvorfor den ikke ble rettet |
|---|---|---|
| Mangler `.secret_key`, får hver prosess en tilfeldig nøkkel uten advarsel, så en innlogging ville ikke overlevd en omstart før `load_seed` har kjørt | Blind Hunter | Ufarlig til innloggingen kommer i story 1.8, som skal vurdere en advarsel (`issues.md`) |
| `create_user` godtar et tomt navn | Blind Hunter og Edge Case Hunter | Bare seed-dataene i story 1.7 lager bedrifter, og de har navn |
| Et anførselstegn som ikke lukkes i `.env`, blir stående i verdien, så `PROGNOSE_DEBUG='1` gir DEBUG av | Edge Case Hunter; gjenskapt | Krever en skrivefeil, og rettingen gir en ny gren |
| To samtidige kjøringer av `load_seed` kan se en tom `.secret_key` | Edge Case Hunter | Krever to kjøringer i samme øyeblikk |
| `createsuperuser` stopper med `AttributeError` | Edge Case Hunter | Superbrukere er utenfor storyen etter spesifikasjonen |
| Et kundenummer med mellomrom foran eller bak, eller bare mellomrom, godtas | Edge Case Hunter | Bare seed-dataene lager bedrifter, og innloggingen kommer i story 1.8 |
| Porten 15432 kan være opptatt av en annen klone | Edge Case Hunter | Docker sier selv hvilken port som er opptatt, og hjelpen for en opptatt port i README er story 4.1 |

Testen av at git ignorerer `.secret_key` og `.env`, som også ble avvist i del A, ble lagt til i BMAD Code Review 21. november.

**Utsatt.** Telefontesten starter appen på `0.0.0.0`, slik AD-13 sier. Det er ett punkt som to granskere fant. Forslaget om å binde den til den private adressen står i `deferred-work.md`, fordi det krever en endring i arkitekturen som brukeren må godkjenne.

## 2026-11-20 – Feil i KI-generert tekst og kode fra planleggingsfasen (DR-9)

**Hvorfor.** Story 1.1 krever at QA-loggen fører feilene i KI-generert tekst og kode fra planleggingsfasen, med hvordan de ble funnet, rettingen og commiten der kilden nevner den (DR-9). Planleggingsfasen gikk fra Product Brief 14. oktober til sprintplanen 19. november 2026, og feilene ble ikke ført i QA-loggen underveis.

**Kildene.** Feilene er hentet fra arbeidsloggen, memloggene, sesjonsloggene og gjennomgangsfilene, og hver feil viser til kildene med fil og linje. Ingen prompt er rekonstruert, og [innledningen til KI-styringsloggen](ki-styringslogg.md) forklarer hvordan planleggingsfasen er dokumentert. Linjenumrene gjelder filene i commit `d8674ad`, og de siterte linjene leses i [repoet ved `d8674ad` på GitHub](https://github.com/IBE160-2026/G40-lyamouri/tree/d8674ad). Lenkene i tabellen under går til filene slik de er nå, og de kan ha endret seg. En commit eller pull request står bare der en kilde nevner den; ellers står det «ikke oppgitt i kilden». Der gruppen styrte KI i saken, lenker feilen til tilfellet i KI-styringsloggen, og tilfellet lenker hit. Kortnavnene viser til disse filene:

| Kortnavn | Fil |
|---|---|
| arbeidsloggen | [`docs/arbeidslogg.md`](arbeidslogg.md) |
| brief-memloggen | [`_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/.memlog.md`](../_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/.memlog.md) |
| brainstorm-memloggen | [`_bmad-output/brainstorming/brainstorm-prognose-pre-prd-2026-10-31/.memlog.md`](../_bmad-output/brainstorming/brainstorm-prognose-pre-prd-2026-10-31/.memlog.md) |
| sesjonslogg 984–997 | Fila i [`.logs/mounia-03/`](../.logs/mounia-03/) som begynner med nummeret, for eksempel `996-2026-11-06-23-23-12-ux-design-prognose.md` |
| `issues.md` | [`.logs/mounia-03/issues.md`](../.logs/mounia-03/issues.md) |
| PRD-memloggen | [`_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/.memlog.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/.memlog.md) |
| PRD-en, addendumet, sammendraget av brainstormingen og gjennomgangene av PRD-en | `prd.md`, `addendum.md`, `extract-brainstorm.md`, `reconcile-brainstorm.md` og `review-*.md` i [`_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/) |
| UX-memloggen | [`_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/.memlog.md`](../_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/.memlog.md) |
| mockupen, `DESIGN.md`, `EXPERIENCE.md` og UX-dekningskontrollen | `mockups/konsept-d-kombinert.html`, `DESIGN.md`, `EXPERIENCE.md` og `review-coverage.md` i [`_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/`](../_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/) |
| den arkiverte UX-memloggen og de arkiverte UX-filene | `.memlog.md`, `EXPERIENCE.md`, `mockups/key-produktoversikt.html`, `review-coverage.md` og `review-structure-prose.md` i [`_bmad-output/planning-artifacts/archive/ux-G40-lyamouri-2026-11-06/`](../_bmad-output/planning-artifacts/archive/ux-G40-lyamouri-2026-11-06/), UX-en fra 6.–7. november |
| arkitektur-memloggen | [`_bmad-output/planning-artifacts/architecture/architecture-G40-lyamouri-2026-11-17/.memlog.md`](../_bmad-output/planning-artifacts/architecture/architecture-G40-lyamouri-2026-11-17/.memlog.md) |
| `epics.md` | [`_bmad-output/planning-artifacts/epics.md`](../_bmad-output/planning-artifacts/epics.md) |

**Utvalget.** Bare feil i tekst og kode er tatt med, ikke atferd under arbeidet. Det gamle brukernavnet i loggene og i commit-meldingen til `6245a0a` står i [oppføringen om Git-identitetene](#2026-11-16--git-forfatteridentiteter-i-historikken-nfr-4) og gjentas ikke.

### Eksempel 1: Avrundingen i E5

- **Feil:** I brainstormingen bestemte brukeren, etter et forslag fra KI-veilederen, at bestillingsmengden rundes opp til hele enheter, og det KI-skrevne sammendraget av brainstormingen førte regelen videre til PRD-arbeidet. En datamaskin regner 100 × 1,1 − 40 til 70,00000000000001, så en ren oppoverrunding gir 71 i E5 i stedet for 70.
- **Hvordan det ble funnet:** Da beregningsreglene i PRD §5 ble skrevet, før gjennomgangene. Ingen kilde sier hvem som oppdaget problemet. Den uavhengige beregningskontrollen bekreftet senere at R-9 gir 70.
- **Retting:** Regelen om å runde verdien til 6 desimaler før den rundes opp ble lagt til, og brukeren godkjente den. Den er nå R-9, og E5 tester den.
- **Commit eller pull request:** `4ada86d`, det første PRD-utkastet (arbeidsloggen, linje 74).
- **Kilde:** arbeidsloggen, linje 72; sesjonslogg 997, linje 19; brainstorm-memloggen, linje 61 og 65; `extract-brainstorm.md`, linje 40; PRD-memloggen, linje 43; `reconcile-brainstorm.md`, linje 29; `review-calculations.md`, linje 15; PRD-en, linje 612 og 671.
- **KI-styringsloggen:** [tilfelle 4](ki-styringslogg.md#4-avrundingen-i-e5-23-november-2026). E5 står i begge loggene fordi DR-5 (PRD-en, linje 761) og story 1.1 (`epics.md`, linje 754) nevner den.

### Eksempel 2: Prognosekonflikten i R-10 og R-11

- **Feil:** PRD-utkastet sa ikke i hvilken rekkefølge reglene for uvanlige uker (R-10) og nytt nivå (R-11) behandler ukene. De samme salgstallene kunne derfor gi grunnprognosen 51,0 eller 70,333. Kvalitetsrubrikken fant den samme tvetydigheten med en kortere serie, der den andre tolkningen ga 71,0.
- **Hvordan det ble funnet:** Den uavhengige beregningskontrollen av PRD-utkastet (funn F1, kritisk, med det foreslåtte eksempelet M1) og kvalitetsrubrikken.
- **Retting:** Brukeren godkjente én gjennomgang i tidsrekkefølge. Tre uvanlige uker på rad blir nytt nivå med en gang, og senere uker sammenlignes med det nye nivået. Addendumet forklarer valget, og E15 tester regelen.
- **Commit eller pull request:** `4ada86d` (PRD-memloggen, linje 89; arbeidsloggen, linje 74).
- **Kilde:** arbeidsloggen, linje 72; sesjonslogg 997, linje 19; PRD-memloggen, linje 66 og 74–75; `review-calculations.md`, linje 30 og 74; `review-rubric.md`, linje 101–105; addendumet, linje 189; PRD-en, linje 616–617 og 682.
- **KI-styringsloggen:** [tilfelle 5](ki-styringslogg.md#5-prognosekonflikten-i-r-10-og-r-11-23-november-2026).

### Eksempel 3: CSS-regelen som traff tegnforklaringen

- **Feil:** I mockupen for konsept D gjør regelen `.chart svg{width:100%}` grafen like bred som panelet. Regelen treffer også symbolene i tegnforklaringen under grafen, så de kan bli vist større enn 14 og 24 px. Den samme regelen gjorde bryteren for uvanlige uker like bred som panelet, og en lignende regel gjorde varseltrekanten for stor 7. november (rad 9 og 3 under [Andre feil fra arbeidsloggen](#andre-feil-fra-arbeidsloggen)).
- **Hvordan det ble funnet:** Claude så det da bryteren ble rettet 16. november, og tok det opp med brukeren. Arbeidsloggen nevner bare bryteren og varseltrekanten.
- **Retting:** Ikke rettet i mockupen. Etter brukerens beskjed ble symbolene stående som de var. Spinene gir de riktige størrelsene og sier at regelen for grafen ikke skal treffe andre SVG-er, og UX-dekningskontrollen fører det som et kjent avvik fra mockupen. Story 2.10 krever at regelen ikke treffer symbolene i tegnforklaringen eller andre SVG-er.
- **Status:** ikke rettet i mockupen; overlatt til story 2.10.
- **Commit eller pull request:** `5db2fe7` for spinene (arbeidsloggen, linje 211) og `9dee8b1` for story 2.10 (arbeidsloggen, linje 492).
- **Kilde:** mockupen, linje 182; sesjonslogg 988, linje 117 og 193; UX-memloggen, linje 22 og 29; `DESIGN.md`, linje 476; `EXPERIENCE.md`, linje 347; UX-dekningskontrollen, linje 49 og 98; `epics.md`, linje 492 og 1444; arbeidsloggen, linje 102 og 194.
- **KI-styringsloggen:** [tilfelle 18](ki-styringslogg.md#18-den-store-bryteren-1516-november-2026), om bryteren.

### Eksempel 4: Feil bruddpunkt og grafbeskrivelse

- **Feil:** Forslaget fra gjennomgangen av struktur og språk til en egen tabell for appen satte filteret på mobil til et rutenett på 2 × 2 ved 640 px, med verdier fra den gjeldende tabellen i UX-dokumentene. Skissen gjør det ved 560 px. Dokumentene ga også grafene `<title>` og `<desc>`, som er SVG-elementer, mens grafene skulle tegnes med Chart.js på et lerret (canvas).
- **Hvordan det ble funnet:** Bruddpunktet kom fram da forslaget ble tatt inn og bruddpunktene ble hentet fra skissen, som bytter filteret ved 560 px. Bare arbeidsloggen sier at gjennomgangen fant feilen i bruddpunktet (linje 122). Gjennomgangen påpekte selv at grafbeskrivelsen ikke passet med Chart.js.
- **Retting:** Dokumentene fikk de faktiske bruddpunktene, med filteret på 2 × 2 ved 560 px, og en tekstoppsummering for grafene med Chart.js. Designet ble ikke endret. UX-en fra 6.–7. november ble arkivert 15. november.
- **Commit eller pull request:** `23a7589` (sesjonslogg 996, linje 191).
- **Kilde:** arbeidsloggen, linje 120–122 og 180; den arkiverte UX-memloggen, linje 43; den arkiverte `review-structure-prose.md`, linje 39, 49 og 138; den arkiverte `key-produktoversikt.html`, linje 165; den arkiverte `EXPERIENCE.md`, linje 207.
- **KI-styringsloggen:** [tilfelle 11](ki-styringslogg.md#11-feil-bruddpunkt-og-grafbeskrivelse-7-november-2026).

### Andre feil fra arbeidsloggen

Hver feil som arbeidsloggen beskriver, og som ikke står i eksemplene over, har sin egen rad. Rad 23 bygger bare på sesjonsloggen. Feil som en gjennomgangsfil beskriver i detalj, står under [Gjennomgangsfilene](#gjennomgangsfilene), med arbeidsloggen som tilleggskilde. Epics, sprintplanen og arkitekturen fra 8. november og UX-en fra 6.–7. november er arkivert. Story-numrene og AD-numrene i rad 4–6 gjelder derfor de arkiverte dokumentene, og et AD-nummer der betyr en annen beslutning i dagens arkitekturspine.

| Nr. | Dato | Feil | Hvordan det ble funnet | Retting | Commit eller pull request | Kilde |
|---|---|---|---|---|---|---|
| 1 | 14. oktober | Det første utkastet av Product Brief hadde egne tillegg og forslag fra KI, blant annet fire åpne punkter og et addendum, i stedet for bare brukerens reviderte tekst | Brukeren, som leste utkastet | Tilleggene ble avvist, `brief.md` ble skrevet om som en direkte oversettelse av brukerens tekst, og addendumet ble slettet | `5c4fb17` (arbeidsloggen, linje 41) | arbeidsloggen, linje 36–37; brief-memloggen, linje 17–20, 22 og 24–26; [KI-tilfelle 2](ki-styringslogg.md#2-ki-tilleggene-i-product-brief-ble-avvist-14-oktober-2026) |
| 2 | 1. november | En fil som skulle committes etter researchen, inneholdt en lokal filsti | Kontrollen før commit | Stien ble fjernet før commit, og brukeren innførte en fast personvernregel | `a55da02` og `f46a88b`, etter rettingen (arbeidsloggen, linje 62) | arbeidsloggen, linje 61–63; [KI-tilfelle 3](ki-styringslogg.md#3-lokal-filsti-og-en-fast-personvernregel-1-november-2026) |
| 3 | 7. november | En CSS-regel for grafen i skissene fra 6. november traff også varselikonet, så trekanten ble like bred som grafen | Brukeren så skissene i nettleseren og ba om en mye mindre trekant | Regelen gjelder bare grafen, og ikonene er 16 px | `23a7589` (sesjonslogg 996, linje 191) | arbeidsloggen, linje 94–95 og 102; sesjonslogg 996, linje 65; den arkiverte UX-memloggen, linje 35; [KI-tilfelle 10](ki-styringslogg.md#10-den-store-varseltrekanten-7-november-2026) |
| 4 | 8. november | Fire punkter fra addendumet og PRD §10 manglet i kravlisten i `epics.md` | Kontrollen av addendumet, som brukeren ba om | Punktene ble lagt til uten nye funksjoner | `f74665b` (sesjonslogg 994, linje 20) | arbeidsloggen, linje 147; sesjonslogg 994, linje 15; [KI-tilfelle 14](ki-styringslogg.md#14-addendumet-i-kravlisten-for-epics-8-november-2026) |
| 5 | 8. november | To stories i epic 1 viste til senere stories, og et kriterium for passordhashing (FR-1) manglet | Sluttvalideringen av epics og stories | Henvisningene og kriteriet ble rettet | `f74665b` (sesjonslogg 994, linje 20) | arbeidsloggen, linje 147; sesjonslogg 994, linje 18; [KI-tilfelle 14](ki-styringslogg.md#14-addendumet-i-kravlisten-for-epics-8-november-2026) |
| 6 | 8. november | Story 1.1 hadde ingen kilde for den lokale sesjonshemmeligheten (NFR-3, og AD-12 i den arkiverte arkitekturen) | Klarhetskontrollen i `bmad-sprint-planning` | Etter brukerens valg lager den første versjonen av `load_seed` bare hemmelighetsfila, og story 1.2 legger til dataene | `425d818` (sesjonslogg 993, linje 22) | arbeidsloggen, linje 153; sesjonslogg 993, linje 13 |
| 7 | 15. november | FR-24 fulgte det godkjente UX-designet, der årsaken står over tre kolonner, i stedet for lærerens funksjonelle krav | Brukeren | Prognosekolonnen viser årsaken, og bestillingskolonnen og uker dekning viser «–» | `47a8857` (arbeidsloggen, linje 174) | arbeidsloggen, linje 172; PRD-memloggen, linje 104 og 115; [KI-tilfelle 15](ki-styringslogg.md#15-fr-24-etter-tilbakemeldingen-15-november-2026) |
| 8 | 15.–16. november | Et skript fra Claude som styrte Safari, lukket en av brukerens faner | Brukeren | Claude åpner bare filer med `open -a Safari` og styrer ikke faner eller vinduer | ikke oppgitt i kilden | arbeidsloggen, linje 193; UX-memloggen, linje 15; sesjonslogg 988, linje 44; [KI-tilfelle 16](ki-styringslogg.md#16-safari-fanene-1516-november-2026) |
| 9 | 15.–16. november | Regelen `.chart svg{width:100%}` i konsept D traff også bryteren for uvanlige uker da den ble flyttet inn i grafpanelet, så bryteren ble like bred som panelet | Brukeren, i Safari | Én ny CSS-linje gir bryteren 40 × 22 px igjen, og en kontrollsum viste at ingenting annet var endret | `5db2fe7` (arbeidsloggen, linje 211) | arbeidsloggen, linje 191 og 194; UX-memloggen, linje 21; mockupen, linje 183; [KI-tilfelle 18](ki-styringslogg.md#18-den-store-bryteren-1516-november-2026) |
| 10 | 15.–16. november | Forklaringsteksten i konsept A–C brukte ukenummer som FR-27 ikke tillater | Claude, da konsept D ble laget | Konsept D og spinene følger FR-27; A–C er beholdt uendret som dokumentasjon | `5db2fe7` (arbeidsloggen, linje 211) | arbeidsloggen, linje 190 og 196; sesjonslogg 988, linje 106; UX-memloggen, linje 18 |
| 11 | 15.–16. november | Flere tekster i konsept A–C avvek fra ordlyden som FR-7, FR-10, FR-12 og FR-21 krever, og søkefeltet i A og C manglet en synlig etikett (NFR-11) | Claude, da konsept D ble laget | Konsept D og spinene følger PRD-en; A–C er beholdt uendret som dokumentasjon | `5db2fe7` (arbeidsloggen, linje 211) | arbeidsloggen, linje 190 og 196; sesjonslogg 988, linje 107–110; UX-memloggen, linje 18 |
| 12 | 15.–16. november | Mockupen for konsept D viser bare de siste 12 ukene, mens FR-15–FR-17 krever en markør for hver utsolgte uke, uvanlige uke og uke med nytt nivå | Da spinene ble skrevet; kildene sier ikke hvem som fant det | `EXPERIENCE.md` sier at grafen viser hele salgshistorikken, og spinene gjelder ved avvik. Mockupen er ikke endret, og brukeren bekreftet valget | `5db2fe7` (arbeidsloggen, linje 211) | arbeidsloggen, linje 201; UX-memloggen, linje 26; sesjonslogg 988, linje 123 |
| 13 | 16. november | Et kontrollskript fra Claude meldte «ingen funn» uten å ha lest filene, fordi skallet ikke delte opp fillisten | Claude, før commit | Kontrollen ble kjørt på nytt med riktig filliste | `5373e7b`, etter den nye kontrollen (arbeidsloggen, linje 236) | arbeidsloggen, linje 235; sesjonslogg 988, linje 152 |
| 14 | 16. november | Claude skrev «för» i stedet for «for» i den faste teksten «Tallene er avrundet for visning.» i `PRODUCT.md` | Claude, før kontrollen | Rettet | `e549c78` (arbeidsloggen, linje 258) | arbeidsloggen, linje 256; sesjonslogg 988, linje 173 |
| 15 | 16. november | `.gitignore` på designgrenen manglet `.secret_key` og `db.sqlite3` | Gjennomgangen av prosjektmappa, som brukeren ba om | Fila fikk samme blokk som story-grenen, byte for byte | `d67211c` (arbeidsloggen, linje 297) | arbeidsloggen, linje 284–288; sesjonslogg 987, linje 84–89 |
| 16 | 16. november | Arkivets README hadde feil dato for når PRD-en sist ble oppdatert | Den samme gjennomgangen | Datoen ble rettet til 16. november | `d67211c` (arbeidsloggen, linje 297) | arbeidsloggen, linje 289; sesjonslogg 987, linje 13 og 90 |
| 17 | 16. november | Claude skrev i arkivets README at sprintplanens datoer var passert, men bare den første milepælen var det | Kildene sier ikke hvordan | Setningen ble rettet | `652f747` (arbeidsloggen, linje 337; sesjonslogg 987, linje 130) | arbeidsloggen, linje 336; sesjonslogg 987, linje 130 |
| 18 | 16. november | En kontrollkommando fra Claude brukte en skrivemåte som macOS-versjonen av `sed` ikke godtar | Kommandoen feilet | Kontrollen ble gjort på nytt med Python, og ingenting ble committet før den var gjort | `1a0709e`, etter den nye kontrollen (arbeidsloggen, linje 354) | arbeidsloggen, linje 353; sesjonslogg 987, linje 152–153 |
| 19 | 16. november | Sikkerhetssjekken i den første slettekommandoen fra Claude var feil skrevet og ga feil returkode for filer som git ikke sporet | Kommandoen stoppet før noe ble slettet | Claude kontrollerte at alt fortsatt fantes, og kjørte kommandoen på nytt med riktig sjekk | ikke oppgitt i kilden | arbeidsloggen, linje 384; sesjonslogg 987, linje 179 |
| 20 | 17. november | Den arkiverte arkitekturen fra 8. november la nettverkskode i en modul som den selv forbød nettverkskode i, og skrifttypen, grafbiblioteket og tallkontrollen i forklaringen var blitt utdatert | Claude, som leste den arkiverte arkitekturen kritisk i arkitektursteget | En ny arkitekturspine; den arkiverte ble ikke gjenbrukt ukritisk | `1441c40` (arbeidsloggen, linje 441) | arbeidsloggen, linje 405–410; arkitektur-memloggen, linje 21 |
| 21 | 17. november | Den foreslåtte porten 54320 kan være reservert på Windows | Claude, da brukeren ville ha Docker-løsningen bekreftet før godkjenningen | Porten ble endret til 15432 | `1441c40` (arbeidsloggen, linje 441) | arbeidsloggen, linje 427; arkitektur-memloggen, linje 39, 44 og 46; [KI-tilfelle 21](ki-styringslogg.md#21-docker-oppsettet-bekreftet-og-ny-port-17-november-2026) |
| 22 | 17. november | Tre utsagn i arkivets README var blitt utdatert, og addendum §2 beskrev databasen som en lokal fil | Sluttkontrollen før commit | Rettet | `1441c40` (arbeidsloggen, linje 441) | arbeidsloggen, linje 437; sesjonslogg 986, linje 77–79 |
| 23 | 18. november | Tre hull i `epics.md`: E20 manglet i story 2.2, story 2.6 manglet kontrollen av regeltestproduktene mot regnearket (PRD §10 spørsmål 4), og R-14 og R-17 manglet for sesongtestproduktet i story 5.1 og 5.2 | Sluttvalideringen i `bmad-create-epics-and-stories` | Alle tre ble rettet | `9dee8b1` (sesjonslogg 985, linje 84) | sesjonslogg 985, linje 51–58 |
| 24 | 18. november | 29 feil og mangler (A1–A14 og E1–E15) i `epics.md`, arkitekturspinen og `EXPERIENCE.md`. De viktigste: demoverdiene, der mockupen hadde to verdier som reglene ikke kan gi (Skruer 21,5 og Kabelstrips 3,7, som demoverdiene nå setter til 21,3 og 3,8), og fordelingen mellom testbedriftene, så testbedrift A har 4 produkter med varsel; manglende akseptansekriterier for svaret 405 og veien til 503-siden; nulldesimaler (funn E14: «10,0» regnes som 10); og at AD-12 skal gi 405 og 503 fra den ytterste mellomvaren | BMAD Review med linsene adversarial og edge case, kjørt i hovedtråden | Brukeren godkjente at alle ble rettet, og funnene A4 og E14 ble kontrollert mot kildene først | `9dee8b1` (arbeidsloggen, linje 492; `epics.md`, linje 2305) | arbeidsloggen, linje 456; sesjonslogg 985, linje 59–74; `epics.md`, linje 2305; `EXPERIENCE.md`, linje 347; [KI-tilfelle 23](ki-styringslogg.md#23-nfr-8-kontrollert-mot-kildene-18-november-2026) |
| 25 | 18. november | Merknaden om GitHub Issues (A5) bygde på sammendraget av sensorveiledningen, ikke på originalen | Brukeren limte inn hele sensorveiledningen | Merknaden viser til den originale sensorveiledningen, som godtar «issues eller tilsvarende» | `9dee8b1` (`epics.md`, linje 2308) | arbeidsloggen, linje 477; sesjonslogg 985, linje 101 og 105; [KI-tilfelle 24](ki-styringslogg.md#24-github-issues-og-funn-a5-18-november-2026) |
| 26 | 18. november | Claude foreslo å lenke til lærerens godkjenning av avgrensningen, men ingen kilde dokumenterte en godkjenning | Brukeren ba om at ingenting skulle påstås godkjent uten dokumentasjon, og kontrollen viste at det ikke fantes noen | Story 4.1 krever at README-en gjengir lærerens tilbakemelding med dens egne ord og ikke kaller den en godkjenning | `9dee8b1` (`epics.md`, linje 2311) | arbeidsloggen, linje 478; sesjonslogg 985, linje 115; [KI-tilfelle 25](ki-styringslogg.md#25-ikke-godkjent-uten-dokumentasjon-18-november-2026) |
| 27 | 18. november | Raden «Test sizes» i `EXPERIENCE.md` sa at også 1366 × 768 bare testes i responsiv visning, mens story 4.1 og 4.4 tester PC-størrelsen i nettlesere på PC | Sluttkontrollen før commit | Raden og UX-DR7 sier nå hvilke størrelser som testes i nettlesere på PC, i responsiv visning og på ekte iPhone 13 | `9dee8b1` (`epics.md`, linje 2313) | arbeidsloggen, linje 486–487; sesjonslogg 985, linje 133 |
| 28 | 18. november | NFR-2 sto i «Also covers» for epic 2, men ingen story i epic 2 nevnte NFR-2 | Sluttkontrollen før commit | NFR-2 ble lagt til i story 2.6, og NFR-6 og UX-DR7 i «Also covers» for epic 1, 3 og 4 | `9dee8b1` (`epics.md`, linje 2313) | arbeidsloggen, linje 486 og 488–489; sesjonslogg 985, linje 134–135 |
| 29 | 19. november | `docs/PRODUCT.md` sa fortsatt at appen bare er for PC, selv om NFR-6 var utvidet til PC, iPad og mobil 18. november | Under oppdateringen etter lærerens avklaring; kilden sier ikke hvem som fant det | Linja om miljøet nevner nå PC, iPad og telefon | `ea06f01` (PR #5), commiten for endringene 19. november (PRD-en, linje 978; arbeidsloggen, linje 525 og 531) | arbeidsloggen, linje 520; sesjonslogg 985, linje 179 |
| 30 | 19. november | Tekst fra publiseringen sto igjen i `epics.md` og addendumet, blant annet AD-16 i story 5.1 og 8.2 | Kontrollen av Implementation Readiness | Teksten ble rettet, og story 5.1 og 8.2 viser til AD-15 | `67694f7` (PR #6) (arbeidsloggen, linje 552; `epics.md`, linje 2316) | arbeidsloggen, linje 536 og 547; sesjonslogg 984, linje 20 |
| 31 | 19. november | Arkitekturspinen sa både `uv sync` og `uv sync --locked` | Kontrollen av Implementation Readiness | Spinen og story 1.1 bruker `uv sync --locked` | `67694f7` (PR #6) (arbeidsloggen, linje 552; `epics.md`, linje 2316) | arbeidsloggen, linje 537; sesjonslogg 984, linje 21 og 37 |
| 32 | 19. november | Story 1.8 bruker `forecasting/display.py` før story 2.3 lager den | Kontrollen av Implementation Readiness | Ikke rettet i planen. Det står som åpent punkt i `issues.md`: story 1.8 lager ukeetiketten selv, med test | ikke oppgitt i kilden | arbeidsloggen, linje 538; sesjonslogg 984, linje 22, 56 og 60; `issues.md`, linje 87 |
| 33 | 19. november | Addendum §2 sa fortsatt at versjonene skal kontrolleres på nytt innen 2026-12-01, mens §5 sa 2026-12-08 | Kontrollene etter endringene | Datoen ble rettet til 2026-12-08 etter brukerens godkjenning, og PRD §12 nevner rettingen | `67694f7` (PR #6) (arbeidsloggen, linje 552) | arbeidsloggen, linje 551; sesjonslogg 984, linje 52 |

### Gjennomgangsfilene

Hver gjennomgangsfil har én rad med antall funn, de viktigste feilene og en lenke. Filene er den detaljerte oversikten over funnene. Ingen av dem nevner en commit; commitene står i kildene som er oppgitt i raden.

| Fil | Gjennomgang | Funn | De viktigste feilene | Retting og commit |
|---|---|---|---|---|
| [`review-calculations.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/review-calculations.md) | Uavhengig beregningskontroll av PRD-utkastet, 3. november | 19 funn (1 kritisk, 4 høye, 8 middels og 6 lave) og 16 manglende referanseeksempler | F1: rekkefølgen i R-10 og R-11 (eksempel 2); F2: et produkt kunne være både «lav» og «middels»; F4: sesongjusteringen i R-14 kunne dele 0 på 0 | Fila fører ikke rettingene. Brukeren godkjente dem, og PRD-memloggen fører dem (linje 66–68 og 74–75). Commit `4ada86d` (PRD-memloggen, linje 89) |
| [`review-rubric.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/review-rubric.md) | Kvalitetsrubrikken for PRD-utkastet, 2. november | 21 funn (3 høye, 11 middels og 7 lave) | Må-grensen i SM-1 tok med E14, som tester en bør-ha-regel; regelen for nytt nivå hadde to tolkninger (51,0 eller 71,0); tallene på utregningslinjen i FR-12 kunne gi 20, mens bestillingsmengden var 21 | Fila fører ikke rettingene. PRD-memloggen fører dem (linje 66 og 74–75). Commit `4ada86d` (PRD-memloggen, linje 89) |
| [`review-consistency.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/review-consistency.md) | Konsistenssjekk av PRD-utkastet og addendumet, 2. november | 38 funn (1 høy, 12 middels og 25 lave) | PR-1: må-grensen tok med en bør-ha-test (E14); IC-3: reglene for tillitsmerket motsa hverandre; IC-2: utregningslinjen i FR-12 viste andre tall enn beregningen brukte | Fila fører ikke rettingene. PRD-memloggen fører dem (linje 74–75). Commit `4ada86d` (PRD-memloggen, linje 89) |
| [`review-sensorveiledning.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/review-sensorveiledning.md) | Kontroll av PRD-en mot sensorveiledningen for del 1, 3. november | 29 funn (8 høye, 16 middels og 5 lave); de fleste er mangler, ikke feil | 1.7: addendumet viste til feil spørsmål i PRD §10 og sa at E3–E14 bygde på håndregning, mens fasiten gikk til E30 | Delen «Outcome» i fila fører rettingene (linje 139–146), og PRD-memloggen fører beslutningene (linje 78 og 86). Commit `4ada86d` (PRD-memloggen, linje 89) |
| [`review-structure-prd.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/review-structure-prd.md) | Strukturgjennomgang av PRD-en med `bmad-review`, 3. november | 15 funn og 13 små rettinger | S5: listen over varsler i FR-26 hadde glidd fra R-15; S15: en utdatert henvisning til spørsmål 4 i PRD §10 fra addendum §5 | Brukeren godkjente alle forslagene, og de ble tatt inn (PRD-memloggen, linje 92–93). Commit `d938baa` (arbeidsloggen, linje 74) |
| [`review-prose-prd.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/review-prose-prd.md) | Språkgjennomgang av PRD-en med `bmad-review`, 3. november | 22 funn og 22 små rettinger | P3: tallene i E3 sto i en annen rekkefølge enn etikettene; P8: FR-15 sa at utsolgte uker ikke telles i noen terskel, mens de teller i lengden på salgshistorikken; P11: «fast tekst» i FR-10 passet ikke med en prosent som kan endres | Brukeren godkjente alle forslagene (PRD-memloggen, linje 92–93). Commit `d938baa` (arbeidsloggen, linje 74) |
| [`review-structure-addendum.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/review-structure-addendum.md) | Strukturgjennomgang av addendumet, 3. november | 9 funn og 2 små rettinger | A1: kildenøklene viste til §6 i stedet for §8; A6: en henvisning til et spørsmål i PRD §10 som hadde fått nytt nummer | Brukeren godkjente alle forslagene (PRD-memloggen, linje 92–93). Commit `d938baa` (arbeidsloggen, linje 74) |
| [`review-prose-addendum.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/review-prose-addendum.md) | Språkgjennomgang av addendumet, 3. november | 23 funn og 14 små rettinger | P1: en setning gjenga kilden feil (eksempelet med linjegrafen); P19: regelen fra Product Brief var gjengitt med andre ord enn briefen | Brukeren godkjente alle forslagene (PRD-memloggen, linje 92–93). Commit `d938baa` (arbeidsloggen, linje 74) |
| [`review-consistency-2026-11-15.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/review-consistency-2026-11-15.md) | Konsistenssjekk av PRD-oppdateringen etter lærerens tilbakemelding, 15. november | 10 funn (3 middels og 7 lave) og 11 avvik i dokumentene etter PRD-en | C-1: FR-25 trakk bør-ha- og kan-ha-tekster inn i et må-ha-krav; C-2: de tillatte tallene i FR-27 utelot tall som FR-26 krever; C-3: kutt-linjen for publisering var ikke ført inn i DR-8, FR-4 og DR-1 | De 10 funnene ble rettet (arbeidsloggen, linje 171; PRD-memloggen, linje 110). De 11 avvikene ble ikke rettet, fordi dokumentene ble arkivert og laget på nytt fra den oppdaterte PRD-en (arbeidsloggen, linje 180 og 326). Commit `47a8857` (arbeidsloggen, linje 174) |
| [`review-rubric-2026-11-15.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/review-rubric-2026-11-15.md) | Kvalitetsrubrikken for PRD-oppdateringen, 15. november | 12 funn (1 høy, 5 middels og 6 lave) | Oppdateringen sa ikke hvilke dokumenter etter PRD-en den endret, og de motsa den (høy); de tillatte tallene i FR-27 utelot tall som FR-26 og UX-en har i forklaringen; plassholderkontrollen i FR-28 godtok en tekst der en plassholder var flyttet til feil setning | Funnene innenfor lærerens punkter ble rettet (PRD-memloggen, linje 110), i commit `47a8857` (arbeidsloggen, linje 174). Fire funn utenfor ble utsatt (PRD-memloggen, linje 111). Av dem ble kontrollen av FR-35 og årstallene i ukelister lukket 16. november (PRD-memloggen, linje 117), i `5373e7b` (PRD-en, linje 971–972). Sluttvalideringen 18. november knyttet §10 spørsmål 4 til regeltestproduktene i story 2.6 (rad 23), men ingen kilde lukker funnet (linje 35). Funnet om E30 (linje 101) har ingen registrert lukking. Begge står under «Gjenstår» |
| [`review-coverage.md`](../_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/review-coverage.md) for UX-en | Dekningskontroll av UX-spinene, 16. november | Ingen nummererte funn | Komponenten «Panel» manglet en rad for atferd; to kjente avvik fra mockupen: grafen viser bare 12 uker, og symbolene i tegnforklaringen kan bli for store | «Panel» fikk en rad (linje 27). Avvikene er ikke rettet i mockupen, og spinene gjelder (linje 47–49 og 98; rad 12 og eksempel 3). `EXPERIENCE.md` (linje 347) fører nå fire avvik fra mockupen: disse to, to verdier som reglene ikke kan gi, og 3 i stedet for 4 produkter med varsel (rad 24; «Gjenstår»). Fila nevner åtte rettinger fra struktur- og språkgjennomgangen (linje 3), men lister dem ikke. Commit `5db2fe7` (arbeidsloggen, linje 211) |
| [`review-inline.md`](../_bmad-output/planning-artifacts/architecture/architecture-G40-lyamouri-2026-11-17/reviews/review-inline.md) for arkitekturen | Gjennomgang av arkitekturspinen i hovedtråden, uten subagenter, 17. november | 12 funn: 8 hull og 4 mangler | Hull 6: `load_seed` kunne skrive en hemmelig fil inn i publiseringen; hull 7: veien tilbake fra Innstillinger kunne bli en åpen videresending (open redirect); hull 3: innlesingen kunne lese data uten bedriftsfilteret | Alle 12 ble rettet i spinen før den ble satt til `final`, og fila viser rettingen for hvert funn (linje 5 og 41–72; arbeidsloggen, linje 439). Commit `1441c40` (arbeidsloggen, linje 441) |
| [`review-coverage.md`](../_bmad-output/planning-artifacts/archive/ux-G40-lyamouri-2026-11-06/review-coverage.md) i arkivet | Dekningskontroll av UX-spinene fra 7. november | 2 lave funn | Samlet bestillingsoversikt manglet en tilstand for når ingen data er lastet, og statussetningen i skissen hadde 3 «Justert av deg», mens demodataene har 2 | Begge ble rettet (den arkiverte UX-memloggen, linje 41; sesjonslogg 996, linje 119). Commit `23a7589` (sesjonslogg 996, linje 191) |
| [`review-structure-prose.md`](../_bmad-output/planning-artifacts/archive/ux-G40-lyamouri-2026-11-06/review-structure-prose.md) i arkivet | Struktur- og språkgjennomgang av UX-spinene, 7. november | 7 strukturfunn, 22 språkfunn og 13 små rettinger | En grafbeskrivelse som ikke passet med Chart.js (linje 138). Forslaget til en egen tabell for appen hadde selv filteret på mobil ved 640 px (linje 49); 560 px kom fra skissen da forslaget ble tatt inn (eksempel 4) | Alle forslagene ble tatt inn (den arkiverte UX-memloggen, linje 43; sesjonslogg 996, linje 121). Commit `23a7589` (sesjonslogg 996, linje 191) |

**Gjenstår.**
- Mockupen for konsept D er ikke rettet. `EXPERIENCE.md` (linje 347) fører fire avvik fra mockupen, og spinene gjelder for alle fire: grafen viser bare de siste 12 ukene (rad 12); symbolene i tegnforklaringen kan bli for store (eksempel 3); to verdier kan ikke oppstå etter reglene, Skruer 21,5 og Kabelstrips 3,7 (rad 24); og «Denne uken» teller 3 produkter med varsel, mens testbedrift A med demoproduktet fra E8 har 4 (rad 24). Story 2.10 krever at regelen for grafen ikke treffer symbolene i tegnforklaringen.
- Story 1.8 må selv lage ukeetiketten i `forecasting/display.py`, med test, fordi toppfeltet viser den før story 2.3 bygger ut modulen (rad 32; åpent punkt i `issues.md`).
- Spørsmål 4 i PRD §10: sluttvalideringen 18. november knyttet det til regeltestproduktene i story 2.6 (rad 23), men ingen kilde lukker funnet om det i `review-rubric-2026-11-15.md` (linje 35).
- E30: funnet i `review-rubric-2026-11-15.md` om at E30 ikke kan vise at varselet om sesongmønster påvirker tillitsmerket (linje 101), har ingen registrert lukking.

## 2026-11-21 – Feil i KI-generert tekst fra reviewen av story 1.1 del B (DR-9)

**Hvordan det ble funnet.** Claude Code skrev statustabellen, KI-styringsloggen og oppføringen over om planleggingsfasen i story 1.1 del B med `bmad-build`. Før første commit gikk tre uavhengige KI-granskere gjennom diffen: Blind Hunter, Edge Case Hunter og Verification Gap. Claude kontrollerte hvert funn mot kildene. Alle 20 funnene står med vurdering og begrunnelse under «Review Triage Log» i `_bmad-output/implementation-artifacts/spec-1-1-planning-phase-process-documents.md`, og alle ble rettet. Selve plassen for epics som ikke blir bygd i statustabellen, hører til story 4.3, og innledningen viser nå til den.

**Feilene som ble rettet.** Alle ble rettet før første commit og ligger i `79c9154`.

| Feil | Funnet av | Retting |
|---|---|---|
| Eksempel 1 og tilfellene 4 og 7 sa feil om hvem som foreslo hva: regelen om å runde opp var brukerens beslutning i brainstormingen, og det KI-skrevne sammendraget gjorde lærerens svar avgjørende for språkmodellen | Blind Hunter; bekreftet mot memloggene | Tekstene følger kildene og sier hvorfor E5 står i begge loggene |
| Eksempel 4 og tilfelle 11 sa at gjennomgangen fant bruddpunktet, men forslaget i gjennomgangen hadde selv 640 px, og 560 px kom fra skissen | Blind Hunter; bekreftet mot den arkiverte gjennomgangen og skissen | Tekstene følger gjennomgangsfila og memloggen |
| Raden for de 29 feilene 18. november nevnte ingen av dem, så de to verdiene i mockupen som ikke kan oppstå etter reglene, sto ingen steder | Blind Hunter; bekreftet mot sesjonslogg 985 | Raden nevner de viktigste feilene |
| «Gjenstår» nevnte bare symbolene i tegnforklaringen, mens `EXPERIENCE.md` fører fire avvik fra mockupen | Blind Hunter | Alle fire står i «Gjenstår» |
| To utsatte funn fra rubrikken 15. november, spørsmål 4 i PRD §10 og E30, var verken ført som lukket eller som åpne | Blind Hunter og Edge Case Hunter | Raden og «Gjenstår» sier hva kildene viser |
| AD-numre fra den arkiverte arkitekturen fra 8. november var ikke merket | Blind Hunter | Merket som den arkiverte arkitekturens |
| Statustabellen lovet en grunn bare for må-ha- og bør-ha-krav som ikke er bygd, og nevnte ikke epics som ikke blir bygd (D-2) eller et oppsett som ikke kunne testes på Windows (D-3) | Edge Case Hunter og Blind Hunter | Innledningen dekker hvert avvik og de to pliktene |
| KI-styringsloggen sa ikke at story 1.1 ga ingen tilfeller | Blind Hunter | En del om byggefasen |
| Lenkene fra KI-styringsloggen til QA-loggen landet på en tabell med 30 rader, og linjenumrene viste til filer som endres | Blind Hunter og Edge Case Hunter | En kolonne med radnummer, og lenker til repoet i `d8674ad` |
| Tre feil manglet i QA-loggen: tilleggene i Product Brief, Safari-skriptet og tre hull fra sluttvalideringen 18. november, og to tilfeller manglet lenker begge veier | Blind Hunter og Edge Case Hunter | Tre nye rader og lenker begge veier |
| FR-1-raden viste ingen tester, selv om tre tester i `tests/test_company.py` nevner FR-1 | Verification Gap | Cellen viser de tre testene |

## 2026-11-21 – Klonetest fra GitHub (Story 1.1; NFR-1, NFR-3, SM-2)

**Hvorfor.** Story 1.1 krever at Prognose starter fra en ny klone (`epics.md`, linje 707–710 i `2791949`). Det første oppsettet 20. november brukte en ren kopi av filene, så QA-loggen og `issues.md` krevde en kjøring fra en ekte `git clone` av den pushede grenen før pull requesten flettes.

**Oppsett.**
- Claude Code kjørte testen 21. november 2026 etter brukerens godkjenning. Ingen person kjørte den.
- Samme maskin og programvare som 20. november: macOS 15.6.1 på Apple M1, Docker Desktop 4.99.0 med Docker Compose v5.7.0, og uv 0.12.13. Imaget `postgres:18.7`, Python 3.13 og pakkene lå allerede lokalt.
- Grenen ble klonet fra GitHub med `git clone --branch story/1-1-start-prognose-locally https://github.com/IBE160-2026/G40-lyamouri.git` til en midlertidig mappe utenfor repoet. README kloner `main`, som ennå ikke har story 1.1, så testen klonet grenen.
- Mappa med klonen fikk et annet navn enn `G40-lyamouri`, slik at Docker Compose ikke brukte repoets database og volum. Repoets database var stoppet mens testen kjørte, fordi begge bruker porten 15432. Klonen, databasen og volumet til klonen ble slettet etterpå.
- Klient: `curl` mot `http://127.0.0.1:8000/`, og `lsof` for adressene appen og databasen lyttet på. Ingen nettleser var med.

**Resultat.**

| Steg | Resultat | Tid (sekunder) |
|---|---|---|
| `git clone --branch story/1-1-start-prognose-locally` | HEAD var `3edf54b`, den samme commiten som grenen på GitHub | 1,3 |
| `docker compose up -d --wait` | databasen var klar («healthy») | 2,8 |
| `uv sync --locked` | fullførte uten feil | 0,2 |
| `uv run python src/manage.py migrate` | fullførte uten feil | 2,6 |
| `uv run python src/manage.py load_seed` | «Lagde .secret_key med en ny hemmelig nøkkel.»; fila kan bare leses av eieren (modus 600) | 0,2 |
| `uv run python src/manage.py runserver --insecure` | appen svarte på første forespørsel | 1,0 |
| Totalt for de fem kommandoene | | 7,1 |

| Kontroll | Resultat |
|---|---|
| Endrede filer rett etter utsjekkingen | ingen |
| Filer i klonen | alle 458 sporede filer, blant dem `uv.lock`, `.python-version`, `compose.yaml`, `.env.example` og `src/web/migrations/0001_initial.py` |
| `docs/DESIGN.md` | en symbolsk lenke, og målet finnes |
| `curl http://127.0.0.1:8000/` | status 200, med `<html lang="nb">` og «Prognose» |
| `lsof` på porten 8000 og 15432 | appen lyttet bare på `127.0.0.1:8000`, og databasen bare på `127.0.0.1:15432` |
| Passord i databasen | rollen `prognose` har ikke lagret passord |
| `.env`, nøkkel og redigering av filer | ingen av stegene trengte noe av dette |

Tidene er lave, fordi imaget, Python og pakkene allerede lå lokalt.

**Gjenstår.** Det samme som etter det første oppsettet 20. november; se «Gjenstår» i den oppføringen.

## 2026-11-20 og 2026-11-21 – Responsiv visning av startsiden i Safari (Story 1.1; NFR-6, UX-DR7)

**Hvorfor.** Hver side en story legger til, skal sjekkes i nettleserens responsive visning minst ved 320 px, 390 × 844 (iPhone 13) og 820 × 1180 (iPad), og pull requesten skal nevne sjekkene (reglene for hver story i `epics.md`, linje 594 i `2791949`; NFR-6, UX-DR7). Story 1.1 la til siden `/`.

**Oppsett.**
- Brukeren testet selv i den responsive visningen i Safari, først 20. november 2026 og på nytt 21. november etter del B. Begge resultatene ble ført 21. november etter brukerens bekreftelse.
- Safari 18.6 på macOS 15.6.1, på Mac-en der Prognose kjører, fordi appen bare svarer på 127.0.0.1. Versjonen er lest fra programmet 21. november.
- Siden `/` fra `93c9147`. Malen, viewet og URL-en er ikke endret siden, fordi del B bare endret dokumenter.

**Resultat.** Begge dagene viste alle tre størrelsene «Prognose» og teksten.

| Tilsvarer | 20. november | 21. november, etter del B |
|---|---|---|
| Den minste bredden i NFR-6 | 320 px bred: ingen sidelengs rulling eller avkuttet tekst | 320 × 844: ingen avkuttet tekst eller synlig sidelengs rulling |
| iPhone 13 | 390 × 844: ingen sidelengs rulling eller avkuttet tekst | 390 × 844: ingen avkuttet tekst eller synlig sidelengs rulling |
| iPad | 820 × 1180: ingen sidelengs rulling eller avkuttet tekst | 820 × 1180: ingen avkuttet tekst eller synlig sidelengs rulling |

**Gjenstår.**
- Pull requesten for story 1.1 skal nevne de tre størrelsene som sjekker i responsiv visning.
- Testen på en ekte iPhone 13 over det lokale nettet hører til story 1.8 (NFR-6).

## 2026-11-21 – Motsigelse i planen om CI før story 1.2 (DR-7, DR-9)

**Hvordan det ble funnet.** Claude fant motsigelsen 21. november 2026, da brukeren ba om å få sjekket om story 1.1 kan flettes før CI finnes. Kontrollen av Implementation Readiness 19. november fant den ikke. Linjenumrene under gjelder filene i commit `2791949`.

**Feil.** Reglene for alle stories i `epics.md` (linje 589) og punkt 5 i rutinen for code review (linje 611) krever at testene og Ruff passerer lokalt og i CI før en story flettes. AD-17 i arkitekturspinen fletter en pull request bare når GitHub Actions passerer (linje 207 og 222). Den samme planen legger CI i story 1.2, etter story 1.1 (`epics.md`, linje 357 og 620), så story 1.1 kunne aldri oppfylle regelen. Begge dokumentene er skrevet av Claude med BMAD og godkjent av brukeren. PRD-en krever ikke CI i DR-7.

**Retting.** Brukeren godkjente unntaket D-9 21. november:
- Story 1.1 kan flettes når `uv run pytest`, `uv run ruff check` og `uv run ruff format --check` passerer lokalt på grenens siste commit, og pull requesten nevner beslutningen og resultatene med commiten.
- Den første CI-kjøringen kommer med pull requesten for story 1.2 og kjører alle testene, også testene fra story 1.1. Alle senere stories følger regelen slik den står.
- `epics.md` har fått D-9 og henvisninger i regelen for alle stories, i punkt 5 i rutinen og i sammendraget av «Checks before a pull request». Arkitekturspinen har fått en merknad i AD-17 og i raden «Checks before a pull request». Begge endringsloggene har fått en rad.

**Commit eller pull request:** `fa237e7`.

**KI-styringsloggen:** [tilfelle 27](ki-styringslogg.md#27-regelen-om-ci-og-story-11-21-november-2026).

## 2026-11-21 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 1.1 (DR-9)

**Hvordan det ble funnet.** Brukeren kjørte BMAD Code Review (`bmad-code-review`) på hele grenen for story 1.1 21. november, etter rutinen for code review, med fire uavhengige KI-granskere: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Claude kontrollerte hvert funn mot koden og kildene, og funn som allerede var vurdert i reviewene av del A og del B, beholdt vurderingen sin. Alle 34 funnene står med vurdering under «Review Findings» i `_bmad-output/implementation-artifacts/spec-1-1-start-prognose-locally-from-a-fresh-clone.md`, og beslutningene står i kommentaren i PR #8. Brukeren bestemte selv tre funn. 21 ble rettet, 2 utsatt og 11 avvist.

**Feilene som ble rettet.** Rettingene i kode og tester ligger i `e36043a`. Rettingene i dokumentene ligger i `bcd8223`.

| Feil | Funnet av | Retting |
|---|---|---|
| Testen av svaret på POST til `/` brukte en testklient uten CSRF-sjekk, så den viste 405, mens en nettleser eller curl får Djangos engelske CSRF-side med 403 | Acceptance Auditor og Blind Hunter; gjenskapt | Testen bruker en klient med CSRF-sjekk og forventer 403 for POST og 405 for OPTIONS. Den norske siden for 403 kommer i story 1.4 |
| Ingen test sikret at `manage.py` og pytest alltid bruker `prognose.settings`, og `wsgi.py` brukte fortsatt `setdefault` | Verification Gap, Blind Hunter og Edge Case Hunter | Tre tester, og `wsgi.py` setter alltid `prognose.settings` |
| Testen av at `.env` ikke endrer `os.environ`, kjørte ikke den ekte leseren | Verification Gap | Testen av den ekte leseren sammenligner `os.environ` før og etter |
| Ingen test sikret at `runserver` som standard bare lytter på 127.0.0.1, port 8000 | Blind Hunter | En ny test |
| Ingen test sikret at git ignorerer `.secret_key` og `.env`, selv om `.gitignore` på designgrenen manglet `.secret_key` 16. november | Verification Gap | Tester med `git check-ignore`, som hoppes over utenfor et git-repo, etter brukerens beslutning |
| Kommentaren i `load_seed` lovet at bare eieren kan lese `.secret_key`, også på Windows, der modusen bare setter skrivebeskyttelse | Edge Case Hunter og Blind Hunter | Kommentaren gjelder macOS og Linux, og story 1.3 sjekker tilgangen på Windows (`issues.md`) |
| En `DATABASE_URL` som er eksportert for et annet prosjekt, går foran uten at noe advarer om det | Blind Hunter | En advarsel i README og `.env.example`, etter brukerens beslutning |
| DR-5 sier at hver test nevner FR-n eller E-n, men de fleste testene i story 1.1 kontrollerer ingen FR | Acceptance Auditor | D-10 i `epics.md`, etter brukerens beslutning |
| QA-loggen hadde et usynlig BOM-tegn i en tabellrad, sa «første story» om testene på Windows, hadde linjenumre som D-9 flyttet, og manglet de bekreftede feilene som ble avvist i del A | Edge Case Hunter, Acceptance Auditor og Blind Hunter | Rettet, og linjenumrene viser nå til en commit |
| KI-styringsloggen sa at story 1.1 ga ingen tilfeller, selv om D-9 retter regler som Claude skrev | Blind Hunter | [Tilfelle 27](ki-styringslogg.md#27-regelen-om-ci-og-story-11-21-november-2026) og [tilfelle 28](ki-styringslogg.md#28-beslutningene-i-bmad-code-review-av-story-11-21-november-2026) i KI-styringsloggen |
| Teksten i PR #8 sa «fire `uv run`-kommandoer», mens README kjører `uv sync --locked` og tre `uv run`, og to commits nevner ikke storyen | Edge Case Hunter og Acceptance Auditor | Teksten er rettet, og kommentaren i PR #8 nevner de to commitene |
| Ingen resultater av testene og Ruff for siste commit var ført | Blind Hunter | De tre kontrollene passerte i en ny klone av `c2a70a6` ([oppføringen om kontrollene](#2026-11-21--testene-og-ruff-i-en-ny-klone-av-story-11-d-9-dr-7)), og de kjøres på nytt på grenens siste commit før flettingen, med resultatet i PR #8 |

**Utsatt.** At databaseporten bare publiseres på 127.0.0.1, sjekkes bare for hånd med `lsof`. En automatisk sjekk av `docker compose config` hører til CI i story 1.2 (`deferred-work.md`). (Løst 21. november i story 1.2: compose-testen sjekker det, og CI kjører den. Se [den første CI-kjøringen](#2026-11-21--første-ci-kjøring-på-linux-story-12-ad-17-ad-1-nfr-2-dr-7-d-1-d-9).)

**Avvist.** 11 funn, med begrunnelse under «Review Findings» i spesifikasjonen og i KI-styringsloggen ([tilfelle 28](ki-styringslogg.md#28-beslutningene-i-bmad-code-review-av-story-11-21-november-2026)).

## 2026-11-21 – Testene og Ruff i en ny klone av story 1.1 (D-9, DR-7)

**Hvorfor.** Etter D-9 kan story 1.1 flettes før CI finnes, når `uv run pytest`, `uv run ruff check` og `uv run ruff format --check` passerer lokalt på grenens siste commit. BMAD Code Review fant at ingen resultater for siste commit var ført (BH-11).

**Oppsett.**
- Claude Code kjørte kontrollene 21. november 2026, etter at brukeren hadde godkjent rettingene fra BMAD Code Review. Ingen person kjørte dem.
- Grenen ble klonet fra GitHub med `git clone --branch story/1-1-start-prognose-locally https://github.com/IBE160-2026/G40-lyamouri.git` til en midlertidig mappe utenfor repoet, og klonen ble slettet etterpå.
- Samme maskin som ved klonetesten: macOS 15.6.1 på Apple M1, med uv 0.12.13 og Python 3.13.15. Testene brukte repoets PostgreSQL 18.7 fra `compose.yaml`, som allerede kjørte, så klonen startet ingen egen database.
- Ingen `DATABASE_URL`, `DJANGO_SETTINGS_MODULE` eller `PROGNOSE_`-variabel var satt i terminalen.

**Resultat.**

| Steg | Resultat | Tid (sekunder) |
|---|---|---|
| `git clone --branch story/1-1-start-prognose-locally` | HEAD var `c2a70a6`, den samme commiten som grenen på GitHub. Koden og testene er de samme som i `e36043a` | 1,1 |
| `uv sync --locked` | fullførte uten feil | 0,2 |
| `uv run pytest` | 82 beståtte tester, ingen hoppet over | 4,9 |
| `uv run ruff check` | «All checks passed!» | 0,4 |
| `uv run ruff format --check` | «22 files already formatted» | under 0,1 |

| Kontroll | Resultat |
|---|---|
| Endrede eller usporede filer rett etter kloningen | ingen |
| Endrede eller usporede filer etter kontrollene | ingen, så det kontrollene lager, for eksempel `.venv`, ignoreres av git |

**Gjenstår.** Senere commits i PR #8 endrer bare dokumenter og logger. Etter D-9 kjøres de tre kontrollene på nytt på grenens siste commit rett før flettingen, og resultatet med den commiten står i PR #8. (Gjort 21. november: kontrollene passerte i en ny klone av `9c8a5dd`, og resultatet står i PR #8. Den første CI-kjøringen kom med PR #10. Se [den første CI-kjøringen](#2026-11-21--første-ci-kjøring-på-linux-story-12-ad-17-ad-1-nfr-2-dr-7-d-1-d-9).)

## 2026-11-21 – Første CI-kjøring på Linux (Story 1.2; AD-17, AD-1, NFR-2, DR-7, D-1, D-9)

**Hvorfor.** Story 1.2 bygger CI med GitHub Actions. Etter D-9 skulle den første CI-kjøringen komme med pull requesten for story 1.2 og kjøre alle testene på Linux, også dem fra story 1.1. Kjøringen er også organisasjonssjekken i D-1. Den skulle dessuten vise at compose-testen kjører i CI. Testen kom fra funnet VG-4 i [BMAD Code Review av story 1.1](#2026-11-21--feil-i-ki-generert-kode-og-tekst-fra-bmad-code-review-av-story-11-dr-9): bare en manuell `lsof` sjekket at databaseporten publiseres på 127.0.0.1.

**Oppsett.**
- Workflowen `.github/workflows/ci.yml` startet på `pull_request` for PR #10, på commit `b2dd344`, 21. november 2026 kl. 22.34 norsk tid (21.34 UTC). Det var kjøring nr. 1 av workflowen, med ID 44952275264: <https://github.com/IBE160-2026/G40-lyamouri/actions/runs/44952275264>. GitHub sletter loggene etter 90 dager som standard, så resultatene står her.
- Runneren var `ubuntu-24.04` med runner 2.338.2. `actions/checkout` v7.0.1 og `astral-sh/setup-uv` v10.3.3 er låst til commit-hash, setup-uv installerte uv 0.12.13, og uv brukte CPython 3.13.15, samme versjon som lokalt.
- Pushen: tokenet i nøkkelringen mangler rettigheten `workflow`, som GitHub krever for filer i `.github/workflows/`, og to forsøk på å gi `gh`-tokenet den med `gh auth refresh` endte med «context deadline exceeded». Brukeren laget derfor en SSH-nøkkel og registrerte den på GitHub, og grenen ble pushet én gang via SSH. Remoten er fortsatt HTTPS.

**Organisasjonssjekken (D-1).** Endepunktene `repos/IBE160-2026/G40-lyamouri/actions/permissions` og `orgs/IBE160-2026/actions/permissions` svarte 403, fordi de krever admin-rettigheter. Etter brukerens beslutning er den første grønne kjøringen bekreftelsen. Kjøringen startet og passerte, så GitHub Actions er slått på for repoet i IBE160-2026, og begge actions er tillatt med disse commit-hashene. Andre actions er ikke prøvd.

**Resultat.**

| Steg | Resultat | Tid (sekunder) |
|---|---|---|
| `actions/checkout` og `astral-sh/setup-uv` | uv 0.12.13 installert | 5 |
| `uv sync --locked` | CPython 3.13.15 og 14 pakker | 1 |
| `docker compose up -d --wait` | `postgres:18.7` hentet, og databasen var klar («Healthy») | 15 |
| `uv run pytest` | 99 tester samlet og bestått på Linux, ingen hoppet over | 3 |
| `uv run ruff check` | «All checks passed!» | under 1 |
| `uv run ruff format --check` | «25 files already formatted» | under 1 |
| Hele kjøringen, med oppsett og opprydding | bestått | 36 |

De 99 testene er de 82 fra story 1.1 og de 17 nye. Ingen ble hoppet over, så compose-testen kjørte og viste at oppsettet i `compose.yaml` bare publiserer databaseporten på 127.0.0.1. Testen leser oppsettet, ikke porten mens databasen kjører.

**Mutasjonsbevis.** Lokalt på macOS, før commit, fikk hver av disse endringene sin test til å feile, og alle ble tilbakestilt:
- `import django` i `src/forecasting/__init__.py`: importtesten (AD-1);
- et nytt felt på `web.Company` uten migrering: `test_migrations_match_the_models` (AD-17);
- `"15432:5432"` i `compose.yaml`: compose-testen (NFR-3, AD-14);
- `if: false` på pytest-steget i workflowen: workflow-testen, som etter BMAD Code Review heter `test_no_check_can_be_skipped_or_ignored` (DR-7).

**Gjenstår.** Tokenet i nøkkelringen mangler fortsatt `workflow`-rettigheten. Derfor må hver push som endrer `.github/workflows/`, også flettingen av PR #10 til `main`, gå via SSH, helt til tokenet får rettigheten (`issues.md`). CI kjører på nytt for hver ny commit på PR #10 og etter flettingen til `main`.

## 2026-11-22 – Feil i KI-generert kode og tekst fra reviewene av story 1.2 (DR-9)

**Hvordan det ble funnet.** Claude Code skrev koden, testene og tekstene i story 1.2 med `bmad-build`. Før første commit gikk byggeøkten selv gjennom diffen med Blind Hunter, Edge Case Hunter og Verification Gap, uten subagenter etter brukerens valg. Matrise-revisjonen i `bmad-build` sjekket i tillegg at hver rad i I/O-matrisen hadde en test som kjørte. 22. november kjørte BMAD Code Review med fire uavhengige KI-granskere på PR #10: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Claude kontrollerte hvert funn mot koden og gjenskapte feilene der tabellen sier det. Alle funnene står med vurdering under «Review Triage Log» og «Review Findings» i `_bmad-output/implementation-artifacts/spec-1-2-check-every-pull-request-automatically.md`.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Compose-testen leste fila som `COMPOSE_FILE` pekte på, ikke nødvendigvis `compose.yaml` | Blind Hunter og Edge Case Hunter i `bmad-build`; gjenskapt | Testen leste `compose.yaml` med `--file`, og BMAD Code Review endret det igjen (se nedenfor) | `b2dd344` |
| Med `if: false` på pytest-steget passerte alle workflow-testene | Blind Hunter i `bmad-build`; gjenskapt | Testen sjekket `if` og `continue-on-error` på stegene for installasjon, database og pytest | `b2dd344` |
| To rader i I/O-matrisen hadde ingen test som kjørte: compose-testen uten `docker`, og en pytest-feil i CI | Matrise-revisjonen i `bmad-build` | `test_compose_test_is_skipped_without_docker` og `tests/test_ci_workflow.py` | `b2dd344` |
| Compose-testen så ikke oppsettet som `docker compose up` laster: en `compose.override.yaml` som publiserte 5432 på alle adresser, passerte. Testen kjørte også `docker` ved navn etter å ha funnet den med `shutil.which` | Edge Case Hunter og Blind Hunter i BMAD Code Review; gjenskapt | Testen leser oppsettet uten `--file` og uten `COMPOSE_FILE`, slik `up` gjør, og kjører den `docker` den fant | `e24727e` |
| Workflow-testen så bare innstillinger på stegnivå. Disse endringene passerte alle tre testene: `if` eller `continue-on-error` på jobben, en fjernet `pull_request`-trigger, en annen runner, skriverettigheter, `persist-credentials: true`, `env` med `PYTEST_ADDOPTS`, en ekstra action og en ny kommando bare i README | Alle fire granskerne i BMAD Code Review; gjenskapt med mutasjoner | Testen sjekker hele workflow-fila: triggere, runner, rettigheter, actions, `if`, `continue-on-error`, `env` og README «Tester» begge veier | `e24727e` |
| Importtesten godtok database- og nettverksmodulene i standardbiblioteket, som `sqlite3`, `urllib` og `socket` | Verification Gap, Edge Case Hunter og Blind Hunter i BMAD Code Review | Etter brukerens valg avvises modulene i kjernen, med eksempelrader i testen | `e24727e` |
| Alle push til `main` delte én kø, så GitHub kunne avbryte en ventende kjøring | Acceptance Auditor, Edge Case Hunter og Blind Hunter i BMAD Code Review | Etter brukerens valg får hver kjøring utenfor en pull request sin egen gruppe | `e24727e` |
| README lovet bare `passed` selv om en test kan hoppes over, og omtalte fletteregelen som om GitHub håndhevet den | Acceptance Auditor, Blind Hunter og Edge Case Hunter i BMAD Code Review | Teksten er rettet | `e24727e` |
| QA-loggen manglet denne oppføringen og push-begrensningen, forklarte ikke VG-4, viste to oppføringer fra story 1.1 som åpne og hadde en upresis kjøringspost | Acceptance Auditor og Blind Hunter i BMAD Code Review | Rettet i QA-loggen, og push-begrensningen står i `issues.md` | PR #10 |
| PR-teksten sa ikke hvorfor statustabellen er uendret | Acceptance Auditor i BMAD Code Review | PR-teksten er rettet | PR #10 |

**Kjente feil som ikke ble rettet.**

| Feil | Funnet av | Hvorfor den ikke ble rettet |
|---|---|---|
| Dynamiske importer, `importlib.import_module` og `__import__`, passerer importtesten | Blind Hunter i `bmad-build` og Edge Case Hunter i BMAD Code Review | Lite sannsynlig i kjernen, og en sjekk av kall gir en ny gren |
| `docker compose config` kjører uten tidsgrense | Edge Case Hunter i begge reviewene | Kommandoen leser bare filer, og CI stopper jobben etter 15 minutter |
| `network_mode: host` ville gått forbi sjekken av porten | Edge Case Hunter i BMAD Code Review | Lite sannsynlig i dette oppsettet, og rettingen gir en ny sjekk |
| Workflow-testen leser YAML som tekst, så en konstruksjon den ikke ser, for eksempel et anker, kan slippe gjennom | Claude, etter Blind Hunters funn | Ingen avhengighet leser YAML, og review fanger slike endringer |

**Avvist.** De andre funnene fra `bmad-build` er avvist med begrunnelse i spesifikasjonen.

**KI-styringsloggen:** [tilfelle 29](ki-styringslogg.md#29-beslutningene-i-reviewene-av-story-12-22-november-2026).

## 2026-11-22 – Oppstart uten nett på macOS (Story 1.3; NFR-1, SM-2, DR-9)

**Hvorfor.** Story 1.3 skal vise at Prognose starter uten nett etter at det er startet én gang, på macOS og på Windows. Dette er macOS-delen.

**Oppsett.**
- Brukeren kjørte testen to ganger 22. november 2026 i Terminal-appen, med skript som Claude skrev, og slo selv nettet av og på. Skriptene er ikke committet. De registrerte versjonene, stegene og tidene, målte tiden med `date +%s` og gjorde dette:
  - sjekket nettet med `curl` mot github.com, der `000` betyr ingen forbindelse;
  - startet Docker Desktop med `open -a Docker` og spurte `docker info` hvert 2. sekund til det svarte;
  - kjørte `docker compose up -d --wait`;
  - startet `uv run python src/manage.py runserver --insecure`, spurte `http://127.0.0.1:8000/` med `curl` hvert sekund til siden svarte 200, og sjekket at den viste «Prognose».
- Maskinen var macOS 15.6.1 på Apple M1 (arm64), med uv 0.12.13 og Docker Desktop 4.99.0 med Docker Engine 29.9.3. Prognose var startet før, så imaget `postgres:18.7`, Python og pakkene lå lokalt.
- Før nettet ble slått av, ble databasen stoppet med `docker compose down`, som fjerner containeren og beholder volumet. Appen kjørte ikke.

**Kjøring 1, kl. 09.34–09.44 på commit `850250d`.** Brukeren skulle avslutte Docker Desktop og slå av Wi-Fi, men skriptet sjekket ikke at Docker Desktop var avsluttet.

| Steg | Resultat | Tid (sekunder) |
|---|---|---|
| Nettprøve mot github.com | ingen forbindelse (`000`) | under 5 |
| Docker Desktop startet med `open -a Docker` | svarte på `docker info` | 1 |
| `docker compose up -d --wait` | databasen var klar («Healthy») | 5 |
| `uv run python src/manage.py runserver --insecure` | `http://127.0.0.1:8000/` svarte 200 med «Prognose» | 1 |

Docker Desktop svarte så raskt at det trolig ikke var helt avsluttet. Kjøring 1 viser at databasen og appen starter uten nett, men ikke at Docker Desktop selv starter uten nett fra avsluttet tilstand.

**Kjøring 2, kl. 14.56–14.58 på commit `fedaef2`.** Etter BMAD Code Review valgte brukeren å kjøre testen på nytt. Skriptet sjekket først at Terminal finner `docker`, og fortsatte bare når ingen prosess fra Docker Desktop kjørte, `docker info` feilet og nettet ikke svarte. To forsøk stoppet før testen: kl. 11.19 kjørte Docker Desktop fortsatt, og kl. 14.51 fant ikke Terminal-vinduet `docker`.

| Steg | Resultat | Tid (sekunder) |
|---|---|---|
| `command -v docker` i et nytt Terminal-vindu | fant `~/.docker/bin/docker`, slik PATH-rettingen i README gir | – |
| Sjekk av at Docker Desktop var avsluttet | ingen prosess fra Docker Desktop, og `docker info` feilet | – |
| Nettprøve mot github.com | ingen forbindelse (`000`) | under 5 |
| Kald start av Docker Desktop med `open -a Docker` | svarte på `docker info` | 6 |
| `docker compose up -d --wait` | containeren ble laget fra det lokale imaget, og databasen var klar («Healthy») | 4 |
| `uv run python src/manage.py runserver --insecure` | `http://127.0.0.1:8000/` svarte 200 med «Prognose» | 2 |

Kjøring 2 viser at Docker Desktop, databasen og appen starter uten nett på macOS, også når Docker Desktop er helt avsluttet. Valget **System** i Docker Desktop, den andre rettingen for `docker` i README, er ikke prøvd.

**Feil som ble funnet og rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Terminal-appen fant ikke `docker`, fordi Docker Desktop hadde lagt verktøyene i `~/.docker/bin`, som ikke var i PATH. Den som følger README, får da `command not found: docker` allerede ved første kommando, og README nevnte det ikke | Testskriptet i kjøring 1, som brukte `~/.docker/bin/docker` og skrev det i loggen | README forklarer hvordan Terminal finner `docker`: valget **System** i Docker Desktop, eller `~/.docker/bin` i PATH og et nytt Terminal-vindu. Etter BMAD Code Review nevner den også bash. Kjøring 2 fant `docker` på den andre måten | `3363596`, `fedaef2` |

**De tidligere kjøringene på macOS.** Oppsettet 20. november og klonetesten 21. november kjørte Claude Code i sitt eget skall, ikke en person i Terminal-appen (se de oppføringene). De viser derfor ikke om Terminal-appen finner `docker`. Kjøring 1 her ble kjørt av en person i Terminal-appen, og der viste feilen seg ved første kommando.

**Gjenstår.** Ingenting for macOS i story 1.3. Tidtakingen av hele oppsettet, utført av en person, hører til story 4.1 og 4.4. For Windows, se [oppsettet på Windows](#2026-11-22--oppsettet-på-windows-story-13-sm-2-nfr-1-dr-1-d-3).

## 2026-11-22 – Oppsettet på Windows (Story 1.3; SM-2, NFR-1, DR-1, D-3)

**Begrensningen (D-3).** Brukeren opplyste 22. november at ingen programmer kan installeres på Windows x64-PC-en på jobben, og gruppen har ingen annen Windows x64-PC. Om en lånt PC, en PC på skolen eller en virtuell Windows-maskin i skyen kunne vært brukt, er ikke undersøkt (`issues.md`). Etter første akseptkriterium i story 1.3 er oppsettet med Docker Desktop og WSL 2 og oppstarten uten nett derfor ikke testet på Windows, og README og statustabellen sier det.

**Delvis test i GitHub Actions.** Etter brukerens valg kjører `.github/workflows/windows-setup.yml` README-oppsettet uten Docker på GitHubs egen Windows-maskin, i Windows PowerShell. GitHubs Windows-maskiner kan ikke kjøre Linux-containeren fra `compose.yaml`, så testen bruker maskinens egen PostgreSQL i stedet for Docker. Etter BMAD Code Review kjører workflowen for hver pull request som endrer koden (`src/**`), avhengighetene, `.python-version` eller workflowen, og manuelt med `workflow_dispatch`. GitHub sletter loggene etter 90 dager som standard, så resultatene står her.
- Kjøring nr. 1, med ID 45006768015, startet for PR #12 på commit `0eaea95`, 22. november 2026 kl. 10.16 norsk tid (09.16 UTC), og passerte på 40 sekunder: <https://github.com/IBE160-2026/G40-lyamouri/actions/runs/45006768015>. uv brukte da CPython 3.13.17, som allerede lå på maskinen. Kjøring nr. 2 (45007112153, `739d3bd`) hadde samme workflow og passerte på 36 sekunder.
- Kjøring nr. 3, med ID 45009667642, kjørte workflowen slik den ble rettet etter BMAD Code Review, på commit `fedaef2`, kl. 10.52 norsk tid (09.52 UTC): <https://github.com/IBE160-2026/G40-lyamouri/actions/runs/45009667642>. Tabellen gjelder den.
- Maskinen var Microsoft Windows Server 2025 Datacenter 10.0.26100, 64-bit, med runner-imaget `win25-vs2026` 20261116.315.1, Windows PowerShell 5.1.26100.33822, uv 0.12.13 og PostgreSQL 17.12. Workflowen setter `UV_PYTHON_PREFERENCE: only-managed`, så uv lastet ned Python selv, slik README lover for en PC uten Python.

| Steg | Resultat | Tid (sekunder) |
|---|---|---|
| PostgreSQL-tjenesten startet, etter en sjekk av at det finnes nøyaktig én | «accepting connections» | 5 |
| `uv sync --locked` | lastet ned CPython 3.13.15 og installerte 16 pakker | 5 |
| `uv run python src/manage.py migrate` | alle migreringene, også `web.0001_initial` | 4 |
| `uv run python src/manage.py load_seed` | lagde `.secret_key` | 1 |
| `icacls .secret_key` i arbeidsmappa | se under | under 1 |
| En ny klone i brukermappa, `C:\Users\runneradmin\prognose`, med `load_seed` og `icacls .secret_key` | se under; steget feiler hvis `BUILTIN\Users`, `Everyone` eller `Authenticated Users` har tilgang | 18 |
| `uv run python src/manage.py runserver --insecure` | `http://127.0.0.1:8000/` svarte 200 med «Prognose» etter 1 sekund | 2 |
| Hele jobben, med oppsett og opprydding | bestått | 57 |

`icacls` viste dette, med maskinnavnet byttet ut med `<maskin>`. I arbeidsmappa arver fila mappas regler, merket `(I)`, og alle lokale brukere (`BUILTIN\Users`) kan lese den:

```
.secret_key BUILTIN\Administrators:(I)(F)
            NT AUTHORITY\SYSTEM:(I)(F)
            BUILTIN\Users:(I)(RX)
```

I klonen i brukermappa kan bare SYSTEM, administratorene og brukeren lese den. Reglene der er ikke merket `(I)`, altså ikke arvet. Brukeren `runneradmin` er administrator, og brukermappa på GitHubs maskin er ikke nødvendigvis lik den på en vanlig PC:

```
.secret_key NT AUTHORITY\SYSTEM:(F)
            BUILTIN\Administrators:(F)
            <maskin>\runneradmin:(F)
```

Testen viser at uv med nedlastingen av Python, pakkene med `psycopg[binary]`, migreringene, `load_seed` og `runserver` virker på Windows x64, og hvem som kan lese `.secret_key` i en klone i brukermappa. Den viser ikke:
- Docker Desktop med WSL 2, databasen fra `compose.yaml` eller oppstart uten nett;
- oppsettet uten variabler fra README: workflowen setter `DATABASE_URL` til maskinens PostgreSQL 17.12 på port 5432, med brukeren `postgres` og passordet fra `PGPASSWORD`, mens README bruker standardverdien, brukeren `prognose` uten passord på port 15432, med PostgreSQL 18.7 fra `compose.yaml`;
- hvilken adresse `runserver` lytter på (på macOS sjekket med `lsof`);
- testene fra «Tester» i README, `uv run pytest` (`deferred-work.md`);
- tiden for installasjonen av uv og Docker Desktop med WSL 2, eller en person som følger README i et vanlig PowerShell-vindu på en vanlig PC.

**Kjent feil som ikke ble rettet i koden.**

| Feil | Funnet av | Hvorfor den ikke ble rettet |
|---|---|---|
| `load_seed` ber om modusen 600 for `.secret_key`, men på Windows setter modusen bare skrivebeskyttelsen. I arbeidsmappa på GitHubs maskin kunne derfor alle lokale brukere lese nøkkelen | Windows-testen med `icacls` (punktet fra BMAD Code Review av story 1.1, EC-5 og BH-7) | Databasen uten passord er uansett åpen for alle brukere av maskinen, så README sier at Prognose er laget for én bruker per maskin. Den som deler en PC, kloner i brukermappa, der bare SYSTEM, administratorene og brukeren kunne lese nøkkelen i kjøring 3, og `icacls .secret_key` viser hvem som har tilgang (`739d3bd`, `fedaef2`) |

**Observasjon.** I meldingen fra `load_seed` vises «nøkkel» som «n�kkel» i loggen fra GitHub, i kjøring 1 og 3. Der går utdataene gjennom en pipe, og Python skriver da med Windows' tegnsett, mens GitHub leser UTF-8. I et vanlig PowerShell-vindu skriver Python rett til konsollen, og etter Pythons dokumentasjon skal «ø» da vises riktig. Det er ikke prøvd. Sendes utdataene videre i Windows PowerShell 5.1, for eksempel med `> logg.txt`, kan «ø» bli feil også der (`issues.md`).

**Gjenstår.**
- Oppsettet med Docker Desktop og oppstarten uten nett på Windows kan bare testes på en Windows x64-PC der uv og Docker Desktop kan installeres (`issues.md`).
- Tiden for installasjonen av uv og Docker Desktop er ikke målt i story 1.3, verken på macOS eller Windows, så story 4.1 må si i README at den ikke er målt (`issues.md`).
- Story 4.4 kjører Windows-testen med `workflow_dispatch` på siste commit og fører resultatet her (`issues.md`).
- README og arkitekturspinen nevner Windows 10 22H2 og Windows 11 23H2, som Microsoft ikke lenger gir vanlige oppdateringer for. Story 4.1 sjekker hvilke versjoner Docker Desktop 4.99.0 krever (`issues.md`, `deferred-work.md`).

## 2026-11-22 – Feil i KI-generert kode og tekst fra reviewene av story 1.3 (DR-9)

**Hvordan det ble funnet.** Claude Code skrev Windows-workflowen, testskriptene og tekstene i story 1.3 med `bmad-build`. Før reviewen gikk byggeøkten selv gjennom diffen med Blind Hunter, uten subagenter, og fant 3 funn (BH-1 til BH-3 under «Review Triage Log» i `_bmad-output/implementation-artifacts/spec-1-3-confirm-the-setup-on-windows-and-without-a-network.md`). 22. november kjørte BMAD Code Review med fire uavhengige KI-granskere på PR #12: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. De fant 46 funn. Claude kontrollerte hvert funn mot koden, loggene og kjøringene og samlet dem etter felles årsak i 24 punkter: brukeren bestemte 2, 19 ble rettet, 1 utsatt og 2 avvist. Spesifikasjonen har ingen oppgaveliste, så alle funnene og beslutningene står i kommentaren i PR #12.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Workflowen startet PostgreSQL-tjenesten med navnet `postgresql-x64-17`, som endres med neste PostgreSQL i GitHubs image, og med null eller flere tjenester ville starten feilet med en uklar melding | Blind Hunter i `bmad-build` (BH-1), og Blind Hunter og Edge Case Hunter i BMAD Code Review | Workflowen finner tjenesten med `Get-Service postgresql*` og krever nøyaktig én | `fedaef2` |
| Workflowen kjørte bare når den selv endret seg, så en endring i avhengighetene eller koden som bryter oppsettet på Windows, kunne flettes uten test, mens README sa at delen uten Docker er testet automatisk | Blind Hunter i `bmad-build` (BH-2) og alle fire granskerne i BMAD Code Review | Den kjører også for `pyproject.toml` og `uv.lock`, og etter brukerens valg for `src/**` og `.python-version` | `fedaef2` |
| `runserver`-steget prøvde på nytt ved alle feil, så et svar med 500 eller en server som stoppet, ble meldt som manglende svar etter 60 sekunder, og avslutningskoden fra `taskkill` kunne felle et steg som hadde passert | Blind Hunter, Edge Case Hunter og Verification Gap i BMAD Code Review | Steget melder HTTP-statusen eller avslutningskoden til serveren med en gang og nullstiller `$LASTEXITCODE` etter `taskkill` | `fedaef2` |
| Kjøring 1 viste ikke at uv laster ned Python, slik README lover, fordi uv brukte en CPython som lå på maskinen | Blind Hunter i BMAD Code Review | `UV_PYTHON_PREFERENCE: only-managed`, og i kjøring 3 lastet uv ned CPython 3.13.15 | `fedaef2` |
| Ingen test knyttet Windows-workflowen til README, så den kunne fortsette å teste gamle kommandoer | Blind Hunter i BMAD Code Review | `test_the_windows_workflow_runs_the_readme_setup_without_docker` | `fedaef2` |
| `icacls` skrev bare ut tilgangen, og rådet i README om brukermappa var aldri sjekket | Alle fire granskerne i BMAD Code Review | Workflowen kloner i brukermappa og feiler hvis andre brukere kan lese `.secret_key`, og kjøring 3 passerte | `fedaef2` |
| README lovet at bare brukeren, SYSTEM og administratorene kan lese nøkkelen i brukermappa, men databasen uten passord er åpen for alle brukere av maskinen. README nevnte heller ikke bash, et nytt PowerShell-vindu etter installasjonen eller hvor brukermappa er | Blind Hunter og Edge Case Hunter i BMAD Code Review | README sier at Prognose er laget for én bruker per maskin, og nevner resten | `fedaef2` |
| README og QA-loggen sa at oppstarten uten nett var testet, men Docker Desktop var trolig ikke avsluttet, og PATH-rettingen for `docker` var ikke prøvd | Blind Hunter, Edge Case Hunter og Acceptance Auditor i BMAD Code Review | Etter brukerens valg ble testen kjørt på nytt med Docker Desktop helt avsluttet, og README sier hva som er testet på hver plattform | PR #12 |
| QA-loggen førte en kjøring av en eldre workflow og manglet runner-imaget, utskriften fra `icacls`, forskjellene fra README-oppsettet og at GitHub sletter loggene. Den viste til Windows-testen 25. november, sa ikke at tiden for installasjonen ikke er målt, og omtalte «ø» i PowerShell som om det var prøvd | Alle fire granskerne i BMAD Code Review | Kjøring 3 av den rettede workflowen er ført med det som manglet, og resten er rettet her og i arbeidsloggen. De åpne punktene står i `issues.md` | PR #12 |
| Arkitekturspinen og statustabellen var ikke oppdatert for den nye workflowen og begrensningen på Windows, QA-loggen sa ikke hva som ble vurdert som en annen Windows-PC, og KI-styringsloggen manglet et tilfelle for story 1.3 | Acceptance Auditor og Blind Hunter i BMAD Code Review | Rettet, med en rad i endringsloggen til spinen og [tilfelle 30](ki-styringslogg.md#30-windows-testen-og-reviewene-av-story-13-22-november-2026) | PR #12 |

**Kjente feil som ikke ble rettet.**

| Feil | Funnet av | Hvorfor den ikke ble rettet |
|---|---|---|
| Testene i «Tester», `uv run pytest`, kjører ikke på Windows | Blind Hunter i `bmad-build` (BH-3) | Utenfor kriteriene i story 1.3, som gjelder oppsettet og oppstarten (`deferred-work.md`) |
| README og arkitekturspinen nevner Windows 10 22H2 og Windows 11 23H2, som Microsoft ikke lenger gir vanlige oppdateringer for | Blind Hunter i BMAD Code Review | Versjonene kom fra PRD-en og spinen før story 1.3, og en endring av plattformkravet trenger godkjenning. Story 4.1 sjekker kravene til Docker Desktop 4.99.0 (`deferred-work.md`, `issues.md`) |
| `load_seed` begrenser ikke hvem som kan lese `.secret_key` på Windows | Windows-testen | Se [oppsettet på Windows](#2026-11-22--oppsettet-på-windows-story-13-sm-2-nfr-1-dr-1-d-3) |

**Avvist.** En klone som flyttes inn i brukermappa, kan beholde de gamle tilgangsreglene, men README ber deg klone der, og det er sjeldent. At README ikke lenger sier at Intel-Mac er utestet, stemmer ikke: README nevner bare Apple M1 som testet.

**KI-styringsloggen:** [tilfelle 30](ki-styringslogg.md#30-windows-testen-og-reviewene-av-story-13-22-november-2026).

## 2026-11-22 – App-skallet og feilsidene i runserver og Safari (Story 1.4; NFR-6, NFR-10, AD-12, UX-DR7)

**Hvorfor.** Hver side en story endrer eller legger til, skal sjekkes i nettleserens responsive visning ved 320 px, 390 × 844 (iPhone 13) og 820 × 1180 (iPad), og pull requesten skal nevne sjekkene (reglene for hver story i `epics.md`; NFR-6, UX-DR7). Story 1.4 ga startsiden app-skallet og la til feilsidene, som alle bruker det samme panelet. Testklienten i Django viser ikke alt en ekte server sender, så Claude sjekket også svarene gjennom runserver.

**Oppsett.**
- Claude startet appen med `uv run python src/manage.py runserver --insecure` på grenen `story/1-4-app-shell-and-error-pages`, med DEBUG av, og spurte med `curl`. Koden er den samme som i den første commiten i PR #14.
- Brukeren sjekket selv `/` og `/finnes-ikke/` i den responsive visningen i Safari 22. november 2026, på samme Mac som i story 1.1, og etter BMAD Code Review også fokusringen. Brukeren leste versjonene for hånd samme dag: Safari 18.6 og macOS 15.6.

**Resultat med runserver.**

| Forespørsel | Svar |
|---|---|
| `GET /` | 200 med app-skallet |
| `GET /finnes-ikke/` | 404 med «Siden finnes ikke» og lenken «Til produktoversikten»; `Content-Length` stemmer med innholdet |
| `GET /static/web/app.css` | 200 med `text/css`, også med DEBUG av |
| En statisk fil som ikke finnes | 404 med den norske siden |
| `OPTIONS /` | 405 med Server error-siden. Først var `Content-Length` 0 og siden tom (se feilene under); etter rettingen 717 byte med riktig lengde |
| `DELETE /` | 403 med siden for utløpt skjema, fordi CSRF-sjekken kommer før sjekken av metoden |
| Konsollen | Forespørselslinjene fra runserver som før, og nå også advarslene «Not Found» og «Forbidden (CSRF cookie not set.)» med DEBUG av |

**Resultat i Safari.** Begge sidene var i orden ved alle tre størrelsene.

| Tilsvarer | Størrelse | `/` og `/finnes-ikke/` |
|---|---|---|
| Den minste bredden i NFR-6 | 320 px bred | ingen avkuttet tekst, overlapp eller sidelengs rulling |
| iPhone 13 | 390 × 844 | ingen avkuttet tekst, overlapp eller sidelengs rulling |
| iPad | 820 × 1180 | ingen avkuttet tekst, overlapp eller sidelengs rulling |

Safari ba også selv om `/apple-touch-icon.png` og `/apple-touch-icon-precomposed.png`. Begge ga 404 og en linje «Not Found» i konsollen, men det påvirker ikke sidene.

**Fokusringen.** Den første sjekken nevnte ikke fokusringen, og BMAD Code Review påpekte det (BH-20). Brukeren åpnet derfor `/finnes-ikke/` på nytt, trykket ⌥Tab og godkjente den blå ringen rundt lenken «Til produktoversikten». I Safari flytter Tab bare til lenker med ⌥Tab eller med innstillingen «Press Tab to highlight each item on a webpage».

**Gjenstår.**
- Pull requesten for story 1.4 skal nevne de tre størrelsene. (Gjort i PR #14.)
- 503-siden kan ikke sjekkes for hånd før story 1.8, fordi ingen side leser databasen ennå. Testene dekker den, og story 1.8 tester den med en innlogget bruker.
- Berøringsreglene og testen på en ekte iPhone 13 hører til story 1.8 (NFR-6).

## 2026-11-22 – Feil i KI-generert kode og tekst fra byggingen og reviewene av story 1.4 (DR-9)

**Hvordan det ble funnet.** Claude Code skrev stilarket, malene, mellomvaren, loggoppsettet og testene i story 1.4 med `bmad-build`. Claude fant den første feilen da storyen ble planlagt, ved å lese koden i Django 5.2.19. To feil fant Claude under byggingen: én ved å lese hvordan Python setter opp loggingen, og én med `curl` mot runserver da oppgavene ble kontrollert. Testklienten i Django sjekker ikke `Content-Length`, så ingen test fanget den. Deretter gikk byggeøkten selv gjennom diffen med Blind Hunter, uten subagenter, og fant 10 funn (BH-1 til BH-10 under «Review Triage Log» i `_bmad-output/implementation-artifacts/spec-1-4-norwegian-app-shell-and-error-pages.md`): 2 ble rettet og 8 avvist. 22. november kjørte BMAD Code Review med fire uavhengige KI-granskere på PR #14: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Bruksgrensen stoppet alle fire én gang, og hver fortsatte fra arbeidet som var lagret. De fant 35 funn. Claude kontrollerte hvert funn mot koden og kildekoden til Django og samlet dem etter felles årsak: brukeren bestemte 1, 23 funn ble rettet i 15 punkter, 2 ble utsatt og 9 avvist. Alle står under «Review Findings» i spesifikasjonen og i kommentaren i PR #14.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| AD-12 i arkitekturspinen sier at 503-håndteringen sitter i den ytterste mellomvaren, men Django gjør om et unntak til et svar i laget der det oppstår, så en `try/except` der ville aldri sett databasefeilen, og en stoppet database ville gitt 500-siden | Claude, da storyen ble planlagt | Signalet `got_request_exception` merker forespørselen, og `ErrorPageMiddleware`, den første i `MIDDLEWARE`, viser 503-siden. Kravet og spinen er uendret ([tilfelle 31](ki-styringslogg.md#31-503-siden-og-den-ytterste-mellomvaren-22-november-2026)) | `9ae95fc` |
| Spesifikasjonen ba om å sette opp loggeren `django`, men da nullstiller Python barneloggeren `django.server`, og runserver ville sluttet å skrive forespørslene | Claude, under byggingen | `LOGGING` setter opp `django.request` og `django.security` i stedet, og runserver skriver forespørslene som før | `9ae95fc` |
| 405-svaret hadde `Content-Length: 0` etter at mellomvaren hadde lagt inn feilsiden, fordi `CommonMiddleware` hadde satt lengden for det tomme svaret, så nettleseren ville vist en blank side | Claude, med `curl` mot runserver | Mellomvaren setter lengden etter den nye siden og beholder de andre hodene, også på 503-siden. Testene sjekker at `Content-Length` stemmer | `9ae95fc` |
| Raden «Server error» i I/O-matrisen var delt mellom to tester | Claude, i kontrollen av matrisen | Én test dekker både siden og loggen | `9ae95fc` |
| Testen for `var()` sjekket ikke kortformen `font` | Blind Hunter i `bmad-build` (BH-4) | `font` er med blant egenskapene som sjekkes | `9ae95fc` |
| En test sjekket den ytterste mellomvaren etter at innstillingene var endret, så den så ut til å sjekke feil liste | Blind Hunter i `bmad-build` (BH-8) | Sjekken står før endringen | `9ae95fc` |
| Med DEBUG på ble 503-siden sendt som ren tekst til en forespørsel som ikke godtar HTML, fordi mellomvaren beholdt `Content-Type` fra feilsøkingssiden i Django | Blind Hunter og Edge Case Hunter i BMAD Code Review (BH-13, EC-2) | Mellomvaren setter `Content-Type: text/html; charset=utf-8`, og en ny test sjekker 503-siden med DEBUG på | `5063f67` |
| Testene av stilarket slapp gjennom en token som ble gitt en annen verdi i en annen regel eller i `@media`, `var()` med reserveverdi, radier skrevet som enkeltegenskaper, `outline: 0px` og andre måter å fjerne fokusringen på, `URL(` og `@IMPORT` med store bokstaver og en ny egenskap i en typografirolle | Blind Hunter, Edge Case Hunter og Acceptance Auditor i BMAD Code Review (BH-16, EC-9 til EC-14, AA-7) | Testene sjekker alt dette, og seks nye mutasjoner viser at rettingene virker | `5063f67` |
| Testen av loggen så bare etter `postgresql://`, ikke etter `postgres://`, innholdet i forespørselen eller passordet til databasen | Blind Hunter, Edge Case Hunter og Acceptance Auditor i BMAD Code Review (BH-15, EC-15, AA-6) | Testen ser etter alt dette | `5063f67` |
| Ingen test sjekket at `django.server` beholder handleren sin, at de to loggerne ikke sender postene videre, eller at en advarsel som «Not Found» når konsollen | Verification Gap i BMAD Code Review (VG-1, VG-2) | To tester sjekker det | `5063f67` |
| Testene nevnte ikke alle krav-ID-ene de sjekker: UX-DR13, NFR-5 og UX-DR41 for feilsidene, og UX-DR2, UX-DR3 og UX-DR7 for app-skallet | Blind Hunter og Acceptance Auditor i BMAD Code Review (BH-19, AA-1, AA-4) | ID-ene står i testene | `5063f67` |
| Kommentaren om berøringsreglene nevnte bare radioknapper og bryteren, mens regelen unntar alle avkrysningsbokser | Acceptance Auditor i BMAD Code Review (AA-5) | Kommentaren nevner avkrysningsboksene, og storyene som legger dem til, får et åpent punkt | `5063f67` |
| Fokusringen var ikke sjekket for hånd, og versjonene av Safari og macOS var overført fra story 1.1 | Blind Hunter i BMAD Code Review (BH-20) | Brukeren sjekket ringen og leste versjonene, se oppføringen om runserver og Safari over | `b37c3b3` |
| Loggene viste bare til PR #14, ikke til commiten, og arbeidsloggen sa at storyen ventet på sin første commit | Blind Hunter i BMAD Code Review (BH-17) | Commitene står i loggene, og statusen er rettet | `b37c3b3` |

**Kjente feil som ikke ble rettet.**

| Feil | Funnet av | Hvorfor den ikke ble rettet |
|---|---|---|
| Berøringsreglene gjelder bare når berøring er hovedinngangen (`pointer: coarse`), så en PC med berøringsskjerm der musen er hovedinngangen, beholder PC-størrelsene | Blind Hunter i `bmad-build` (BH-1) | Brukeren valgte å beholde `pointer: coarse`: telefonene og iPad-ene i NFR-6 får reglene, og PC-er beholder den kompakte visningen som FR-25 trenger ved 1366 × 768 |
| En økt som er lest og endret, og som ikke kan lagres etter visningen, gir Server error-siden (400) i stedet for 503 | Blind Hunter i `bmad-build` (BH-3) | Det skjer bare hvis databasen stopper mellom lesingen og lagringen i samme forespørsel, og Django gjør om feilen før noen krok kan se den |
| Lenken «Til produktoversikten» gir 404-siden til story 1.8 lager `/produkter/` | Blind Hunter i `bmad-build` (BH-6) | Adressen kommer fra URL-kartet i AD-11, som spesifikasjonen bestemmer. Story 1.8 bytter til `{% url %}` (`issues.md`) |
| «Last siden på nytt og prøv igjen.» etter en POST: å laste siden på nytt sender det gamle skjemaet på nytt | Blind Hunter i `bmad-build` (BH-10) | Teksten er ordrett fra meldingskatalogen, slik storyen krever. Story 4.2 kan endre den (`issues.md`) |
| Den blå fokusringen får om lag 2,4:1 mot det marineblå toppfeltet, under 3:1 i WCAG 1.4.11 | Blind Hunter i BMAD Code Review (BH-12) | Toppfeltet har ingenting som kan få fokus før story 1.8, og fargen krever en designbeslutning, fordi `DESIGN.md` ikke har noen fokusfarge for toppfeltet (`deferred-work.md`, `issues.md`) |
| Databasen har ikke noe tidsavbrudd ved tilkobling, så en database som tar imot tilkoblingen uten å svare, holder forespørselen i opptil 130 sekunder | Edge Case Hunter i BMAD Code Review (EC-6) | Innstillingen kommer fra story 1.1 og står i `env.py`, som story 1.4 ikke endrer (`deferred-work.md`) |
| En vranglås eller en avbrutt spørring gir også 503-siden, selv om databasen kjører | Edge Case Hunter i BMAD Code Review (EC-4) | Det er lite sannsynlig med én lokal bruker, og å skille feilene fra hverandre krever SQLSTATE-koder |
| Konsollen skriver «Internal Server Error» for en databasefeil som gir 503 | Edge Case Hunter og Verification Gap i BMAD Code Review (EC-5, VG-3) | Tracebacken viser databasefeilen, og en retting krever et privat flagg i Django eller en ekstra logglinje |

**Avvist.** Ingen visning sender andre tomme feilsvar enn 405 (BH-2). Fargesjekken fanger heksverdiene, som er den reelle risikoen, men av fargenavnene bare `white` og `black` (BH-5). At 503-siden også vises med DEBUG på, er med vilje, fordi tracebacken står i konsollen (BH-7). Stien til UX-mappa står i begge testfilene, men flyttes mappa, feiler begge (BH-9). I BMAD Code Review ble også disse avvist: ingen 405 eller merket svar strømmes (EC-1), AD-12 gir alle 405-svar den norske siden (EC-3), designet bruker bare h1 til h3 (EC-7), spinen knytter loggreglene til NFR-4 (AA-3), og en review endrer ikke spesifikasjonen den gjennomgår (BH-18, EC-8).

**Åpne punkter.** De åpne punktene som denne oppføringen viser til, står i `issues.md` fra [sesjonsloggen for story 1.4](../.logs/mounia-03/980-2026-11-22-19-51-47-story-1-4-app-skall-og-feilsider.md), og den maskerte eksporten av økten ligger i `.logs/mounia-03/sessions/1-4-2026-11-22.txt` (BH-11, AA-2).

**KI-styringsloggen:** [tilfelle 31](ki-styringslogg.md#31-503-siden-og-den-ytterste-mellomvaren-22-november-2026).

## 2026-11-23 – Kontrollen av referanseregnearket (Story 1.5; DR-3, AD-17, DR-9)

**Hvorfor.** Story 1.5 krever at hvert forventet resultat i referanseregnearket regnes ut på nytt, for hånd eller med synlige formler, og at regnearket fører kontrollen med dato. Et avvik fra PRD §5.7 skal regnes ut på nytt for hånd, og den siden som var feil, skal rettes og føres her (AD-17, DR-9).

**Oppsett.**
- Claude Code tastet inn de forventede verdiene fra PRD §5.7 og regnet ut FR-21-variantene og regeltestproduktene for hånd. Regnearket [`reference/reference-examples.xlsx`](../reference/reference-examples.xlsx) ble skrevet med openpyxl fra et skript i den midlertidige mappa. Skriptet er ikke committet, fordi regnearket er den eneste fasiten (AD-17).
- Det samme skriptet regnet ut hvert tilfelle og hvert produkt på nytt med en egen utregning av R-1 til R-17, uavhengig av verdiene fra PRD-en. Det regnet også ut de 376 kontrollformlene i arket `checks` med avrundingen i Excel.
- Skriptet sjekket at Strøsand 25 kg får de utsolgte ukene 38 og 39 og den uvanlige uka 42 når siste registrerte uke er uke 45 i 2026, som i mockupen.
- Brukeren åpnet regnearket i Excel for Mac 16.78 (23100802) 23. november 2026, leste sammendraget i arket `checks` (cellene K1 til K3) og lukket det uten å lagre. Excel regnet da ut alle formlene selv. Kontrollen står i arket `check_log`.

**Resultat.**

| Kontroll | Resultat |
|---|---|
| Verdiene fra PRD §5.7 mot den uavhengige utregningen | ingen avvik i de 48 tilfellene fra §5.7 (E12 ble først ført som avvik i BMAD Code Review, se under) |
| FR-21-variantene og regeltestproduktene mot den uavhengige utregningen | ingen avvik |
| Kontrollformlene i `checks`, regnet ut med avrundingen i Excel | 376 av 376 stemmer |
| Brukerens kontroll i Excel for Mac 16.78 | K1 = 376 kontroller som stemmer, K2 = 376 kontroller, K3 = SANN |
| 21 feil lagt inn i regnearket og PRD-en, én om gangen | testene fanget alle |

Etter kontrollen ble regnearket skrevet på nytt med brukerens rad i `check_log`. Fila brukeren kontrollerte, hadde SHA-1 `c019e309f3a84b4564822beeeeadecb32fe4e7ab` både før og etter at den var åpen i Excel. Claude sammenlignet den med den nye fila celle for celle med openpyxl: arkene `about`, `cases`, `products` og `checks` var identiske, og `check_log` hadde fått én rad. Regnearket, leseren og testene er committet i `0ae5920`.

**Etter BMAD Code Review.** Rettingene endret arket `checks`: hver liste med uker fikk en rad «other», R-11 fikk egne formler, og varslene viser til radene. PRD-en fikk også rettet E12 (se under). Claude regnet ut alle 401 kontrollene på nytt med det uavhengige skriptet og avrundingen i Excel: alle stemmer, og ingen verdi avviker fra PRD §5.7. 50 feil som ble lagt inn i regnearket og PRD-en én om gangen, ble alle fanget av testene: de 21 fra byggingen og 29 nye fra reviewen.

**Brukerens andre kontroll.** Brukeren åpnet den nye versjonen i Excel for Mac 16.78 (23100802) 23. november 2026 og lukket den uten å lagre. Versjonen hadde SHA-1 `fa2e7b57076836b360aae3eb216c17bd2af18f98`, både før og etter at den var åpen. Sammendraget i `checks` viste K1 = 401 kontroller som stemmer, K2 = 401 kontroller og K3 = SANN. Etter kontrollen ble regnearket skrevet på nytt med brukerens rad i `check_log`. Claude sammenlignet celle for celle med openpyxl: de fire andre arkene var identiske med versjonen brukeren kontrollerte.

**Funn som ikke er en feil.** R-17 (bør-ha) gir Strøsand 25 kg indeksen 1,5735 for ukenummer 42 på grunn av den uvanlige uka. Når FR-36 bygges, får produktet derfor et varsel om sesongmønster som mockupen ikke viser. Story 5.2 avgjør det (`issues.md`).

## 2026-11-23 – Feil i KI-generert kode og tekst fra byggingen av story 1.5 (DR-9)

**Hvordan det ble funnet.** Claude Code skrev regnearket, kontrollformlene, leseren og testene i story 1.5 med `bmad-build`. Skriptet som skrev regnearket, sammenlignet hver kontrollformel med verdien i fasiten før fila ble skrevet. Deretter gikk byggeøkten selv gjennom diffen med Blind Hunter, uten subagenter, og fant 13 funn (BH-1 til BH-13): 4 ble rettet i 3 punkter og 9 avvist.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Kontrollformlene for varslene om utsolgte uker, uvanlige uker og nytt nivå de siste 12 ukene sammenlignet den siste slike uka med «N − 12». Var historikken kortere enn 12 uker og produktet hadde ingen slik uke, ble formelen sann, og 33 kontroller ga feil svar | Sammenligningen i skriptet, før regnearket ble skrevet | Formlene sammenligner med den første uka i perioden, `MAX(1; N − 11)`, og alle 376 kontrollene stemmer | `0ae5920` |
| `reference/README.md` sa ikke at openpyxl ikke flytter referansene i formlene når rader settes inn eller slettes, og at testene ikke regner ut formlene. En senere endring kunne dermed gitt formler som viser til feil rad, uten at noen test feilet | Blind Hunter i `bmad-build` (BH-1) | README-en sier at nye rader legges til slutt i `checks`, og at sammendraget leses i Excel eller Numbers etter hver endring | `0ae5920` |
| README-en forklarte ikke hva `recorded` er for visningstekst og for uker og varsler, og sa uten å ha sjekket det at Numbers viser funksjonsnavnene på programmets språk | Blind Hunter i `bmad-build` (BH-6, BH-13) | README-en forklarer begge, og setningen nevner bare Excel | `0ae5920` |
| Testen for lokale stier så ikke etter `/home/` | Blind Hunter i `bmad-build` (BH-4) | `/home/` er med i mønsteret | `0ae5920` |

**Avvist.** Blind Hunter fant 13 funn, og 9 ble avvist:
- **BH-2:** Testene regner ikke ut formlene, men skriptet regnet dem ut før fila ble skrevet, og kontrollen i Excel leser resultatet.
- **BH-3:** Grensene for innstillingene i FR-20 defineres én gang i `forecasting/settings.py` i story 1.7, og testen bør sjekke dem derfra. Det er et åpent punkt for story 1.7.
- **BH-5:** gir en høylytt feil som stopper testene.
- **BH-7:** handler om tall som beskriver tilstanden da kontrollen ble gjort.
- **BH-8 og BH-9:** stemte ikke.
- **BH-10:** ville bare endret spesifikasjonen.
- **BH-11:** gjelder standardverdiene, som kommer fra PRD-en.
- **BH-12:** gjelder et importvalg som prosjektet ikke bruker.

Alle funnene står under «Review Triage Log» i [spesifikasjonen for story 1.5](../_bmad-output/implementation-artifacts/spec-1-5-reference-spreadsheet-as-the-answer-key.md).

## 2026-11-23 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 1.5 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige KI-granskere i `bmad-code-review` gikk gjennom PR #16: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. De så diffen fra `da87fd7` til `99b73bc` og en tekstutgave av regnearket. De fant 61 funn, og funn med samme årsak ble samlet i punkter:
- 3 beslutninger, som brukeren tok;
- 21 rettinger;
- 2 utsatte punkter;
- 5 avviste funn.

Alle står under «Review Findings» i spesifikasjonen. Rettingene i regnearket, testene, leseren og PRD-en er committet i `dd4a269`.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting |
|---|---|---|
| Ingen test sammenlignet seriene, innstillingene og lagerbeholdningen med PRD-en, og formlene i `checks` bruker innskrevne tall. For eksempel passerte både testene og Excel-kontrollen hvis E20 fikk serien «10, 10, 10, 12» eller E8-produktet lager 40 i stedet for 50 | AA-1, VG-1, BH-17, BH-18 og EC-26 | Brukeren valgte nye tester uten å endre formlene. Testene sammenligner hver serie og innstillingene og lageret som PRD-teksten oppgir, med PRD §5.7. De sammenligner også produktene med alle tilfellene i eksempelet sitt, Strøsand 25 kg med tabellen i mockupen og tallene i kontrollformlene med inndataene |
| E12 (96) hadde varselet om utsolgte uker, mens PRD §5.7 sa «8 weeks: no warning». Uke 97–104 må være utsolgte, så det var PRD-en som var upresis: eksempelet tester bare varselet om gamle data | AA-2 | Brukeren godkjente å rette PRD-en til «no old-data warning», med en rad i PRD §12. Regnearket siterer den nye teksten |
| Ikke alle beslutningene etter R-10 og R-11 hadde en kontrollert formel. Uka etter de uvanlige ukene i E8, E15 og E19 hadde ingen sjekk, så en uvanlig uke som manglet i lista, slapp gjennom. Radene som holdt en uke uvanlig, kopierte bare R-10-flagget, og varslene brukte innskrevne uker | AA-5, BH-19, EC-23, EC-27 og VG-5 | Hver liste med uker har en rad «other», R-11 har egne formler, og varslene viser til radene. Arbeidsboka ble skrevet på nytt og kontrollert igjen |
| En innstilling kunne mangle eller stå som «none», og et må-ha-tilfelle kunne ha varselet om sesongmønster | AA-4, VG-2, BH-21, EC-1, EC-13 og EC-16 | Alle ni innstillingene må stå i hvert tilfelle, «none» avvises for inndata, og `seasonal_pattern` står bare i bør-ha-tilfeller |
| Testen sjekket ikke innstillingen som en FR-21-variant endrer, og godtok varianter som PRD-en ikke har | VG-2, EC-9 og EC-10 | Variantene må være nøyaktig dem PRD-en har. Hver variant har den nye verdien, og ellers samme serie og innstillinger som eksempelet |
| En variant, E18 b-produktet eller Strøsand 25 kg kunne forsvinne uten at noen test feilet | BH-20, EC-8, EC-11 og EC-12 | Testene krever begge variantene av hvert eksempel, hvert bokstavtilfelle i FR-3 og demoproduktet |
| Lista i FR-3 kunne bli tom hvis PRD-en skrev den annerledes | VG-4, BH-22 og EC-7 | Lista leses strengt og kan ikke være tom |
| Ingen test knyttet `match` og sammendraget K1–K3 til raden sin, så `=TRUE` eller en slettet rad kunne blinde Excel-kontrollen | VG-3, BH-28 og EC-22 | Testene sjekker formelen i hver match-celle og de tre formlene i sammendraget |
| Feil i skjemaet sa ikke hvilken celle det gjaldt, og leseren så ikke etter formler utenfor kolonnene i overskriften | AA-3, AA-7, BH-26, EC-4 og EC-5 | Feilen nevner arket og cellen, og hele raden sjekkes for formler |
| Testen for NFR-4 sjekket ikke navnet på den som sist lagret fila | BH-27 og EC-25 | Testen krever `G40-lyamouri` som oppretter og ingen `lastModifiedBy` |
| Mindre hull i testene: uker i feil rekkefølge, gjentatte uker, uker som er utsolgte, gjentatte varsler, visningstekst som «14.3», en siste rad i `check_log` som ikke dekker kontrollene, en periode ført som FALSE, en fast sti i leseren, prioriteten «(Could)» og én test for to rader i matrisen | EC-2, EC-6, EC-14, EC-15, EC-20, EC-21, EC-24, BH-24 og AA-10 | Hver er rettet i testene eller leseren |
| Dokumentene hadde tre feil: «52 tilfellene» for raden om §5.7, grunnene for BH-10 til BH-12 og «Rad 1 i hvert ark». I tillegg manglet kolonnene `note` og `check_log` i README-en, arbeidsloggen manglet statuslinjen, og det var ikke skrevet ned at fila som ble committet, er den som ble kontrollert | BH-15, BH-16, AA-8, AA-9 og BH-29 | Rettet i QA-loggen, README-en og arbeidsloggen |
| `issues.md` manglet de åpne punktene som loggene viser til | AA-6 og BH-14 | Føres med sesjonsloggen før flettingen |

**Utsatt.**
- **Story 1.6 (BH-31):** den eneste leseren av notasjonen ligger i `tests/`, og story 1.6 bestemmer hvor den felles leseren skal ligge.
- **Story 5.1 (BH-23):** ukeprognosene for E14 uten sesongjustering er ikke ført, og story 5.1 fører dem.

Begge står i `deferred-work.md`.

**Avvist.**
- **BH-30:** ankeret uke 45 i 2026 står i README-en.
- **EC-17:** «none» i en tall-liste gir en høylytt feil.
- **EC-3, EC-18 og EC-19:** overskrifter og kontrollrader endres ikke for hånd, og Excel-kontrollen viser en 1 i stedet for TRUE.

## 2026-11-23 – Feil i KI-generert kode og tekst fra byggingen av story 1.6 (DR-9)

**Hvordan det ble funnet.** Claude Code skrev generatoren, testene og dokumentene i story 1.6 med `bmad-build`. Et uavhengig skript for R-1 til R-16 (ikke committet) regnet ut begge seed-filene før de ble committet, og testene i `tests/test_seed_data.py` ble kjørt mot dem. Deretter gikk byggeøkten selv gjennom diffen med Blind Hunter, uten subagenter, og fant 10 funn (BH-1 til BH-10): 6 ble rettet og 4 avvist.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Saltet «prognoseSeedA» hadde 13 tegn. Django godtar et salt først fra 22 tegn, så første innlogging ville ha skrevet hashen om med et tilfeldig salt, og det faste saltet ville ikke holdt | `must_update` i testen av hashene | Saltene har 24 tegn («prognoseSeedTestbedriftA» og «…B») | `1dff8db` |
| Testen for nytt nivå sammenlignet hver uke med de tre foregående ukene, også de uvanlige, så den overså Skruer | Testen av mønstrene | Testen bruker grunnlinjen før den første av de tre ukene | `1dff8db` |
| Windows med `core.autocrlf` ville ha sjekket seed-filene ut med CRLF, så testen som sammenligner byte for byte feilet hos en sensor på Windows | Blind Hunter i `bmad-build` (BH-3) | `.gitattributes` holder JSON-filene med LF, og en test leser den | `1dff8db` |
| `patches` og `tail` kunne treffe feil uke med en negativ indeks, `validate` godtok negativt lager, en konstant var ubrukt, feilmeldingen brukte ordet «frø», og importen av leseren var uten forklaring | Blind Hunter i `bmad-build` (BH-1, BH-2, BH-4 til BH-6) | Begge gir feil, lageret sjekkes, konstanten er slettet, og meldingen og kommentaren er rettet | `1dff8db` |

**Avvist.** BH-7 til BH-10: hash-testen er varsellampen når Django endrer standarden, mønstertestene er med vilje enklere enn reglene, parserne feiler høylytt, og `data` på stien skygger ingen moduler. De står under «Review Triage Log» i [spesifikasjonen for story 1.6](../_bmad-output/implementation-artifacts/spec-1-6-generate-the-synthetic-seed-data.md).

## 2026-11-23 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 1.6 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige KI-granskere i `bmad-code-review` gikk gjennom PR #18: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. De så diffen fra `main` til `1dff8db`, uten seed-filene og spesifikasjonen. De fant 42 funn: 9 med middels alvor og 33 med lavt, ingen høye. 26 ble rettet, 5 ble beslutninger som brukeren tok, og 11 ble avvist. CI og Windows-testen passerte på `1dff8db` før reviewen.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Skruer (10004) og Gjerdestolpe (20014) hadde en uke på 9 midt i det nye nivået (21, 22, 21, 9, 22, 21, 21). Reglene ble ikke brutt, men serien så feil ut for den som leste grafen | VG-3 og AA-6 | Uka er satt til 22. Halen og dermed prognosene og forslagene er uendret | `ecbf55d` |
| Generatoren hoppet stille over regnearkprodukter som ingen bedrift plasserer, og beholdt den siste av to rader med samme produkt. En rad uten bedrift, salg eller lager ga en rå `KeyError` | BH-3, EC-2 og EC-3 | Alle tre gir en feil med navnet på produktet, og ingenting skrives | `ecbf55d` |
| `validate` sammenlignet ikke siste uke med den konfigurerte, og sjekket ikke tomme eller gjentatte navn, kundenumre eller tom serie | BH-4, EC-4 og AA-4 | Alle er med, og testene dekker grenene i `validate` og `series_of` (VG-6) | `ecbf55d` |
| Testen for personvern skannet også base64-hashen, så `+47` eller åtte sifre kunne treffe ved en tilfeldighet etter en ny generering | BH-6, EC-11 og AA-8 | Hashen hoppes over i skanningen | `ecbf55d` |
| De to filene ble skrevet én og én, så en feil på den andre kunne etterlate et halvt par | BH-14 og EC-6 | Begge tekstene lages før noen fil åpnes | `ecbf55d` |
| Ingen committet test dekket «Denne uken» for Testbedrift A: forslagene, summen på 31, produktet uten prognose, de fire varslene og de 21 rolige produktene. Lager 25→5 på Kabelstrips ga fortsatt grønne tester | EC-13, VG-2, AA-2 og BH-7 | Ny test som regner R-8 på de tre siste gyldige ukene og sammenligner med mockupen. Fire feil som ble lagt inn, ble fanget | `ecbf55d` |
| Teksten sa at sesongen har toppen i uke 26 og bunnen i uke 52, men formelen gir uke 27 og uke 1 | BH-2 | Teksten er rettet | `ecbf55d` |
| `data/README.md` lister ikke alle produktene, terskelen for «lager dekker» var ikke definert, og trend og sesong bare i B var uten forklaring | AA-3, BH-9 og BH-10 | De 21+11 stabile produktene og B-mønsterproduktene er listet, terskelen er definert, og forklaringen står der | `ecbf55d` |
| Testene av skjemaet og LF-linjeslutt var for svake: ingen test sjekket nøklene i skjemaet, og LF-testen leste bare teksten i `.gitattributes`. `pattern_table` leste forbi neste overskrift, og «lager dekker»-mønsteret godtok et produkt uten gyldige uker | BH-4, BH-12, EC-9 og EC-10 | Nøklene testes, `git check-attr` brukes, tabellen kuttes ved neste overskrift, og mønsteret krever 3 gyldige uker | `ecbf55d` |
| Statustabellen nevnte 7 av testene, kommentaren om saltet sa «128 bit entropi», innloggingene manglet «bare for demo», og notatene hadde feil testtall | BH-11, BH-5, BH-15 og AA-5 | Rettet | `ecbf55d` |

**Brukerens beslutninger.** Windows (EC-12, VG-1): teksten i `data/README.md` sier at testene bare er kjørt på macOS og Linux, og det utsatte punktet om pytest i Windows-jobben er utvidet. «Denne uken»: testen over, og story 2.8 sjekker det med kjernen. Alle patchene ble gjort.

**Utsatt.**
- **Story 2.8:** «Denne uken», tillitsmerkene og de 21 rolige produktene sjekkes mot kjernen, og R-8-regningen i testen byttes ut med kjernen.
- **Windows:** pytest med seed-testene i Windows-jobben, og stifiltrene i `windows-setup.yml`.

**Avvist.** 11 funn: blant annet at `main()` bare fanger `ValueError`, at iterasjonene ikke er festet, at mockup-parseren er skjør, at `.gitattributes` ligger utenfor spesifikasjonen og at seed-filene lå utenfor diffen. Alle står under «Review Findings» i [spesifikasjonen](../_bmad-output/implementation-artifacts/spec-1-6-generate-the-synthetic-seed-data.md).

## 2026-11-23 – Omstartssjekken av dataene (Story 1.7; FR-4, SM-5)

**Hva som ble testet.** At produktene, salgsukene og innstillingene er uendret når appen og databasen stoppes og startes på nytt, og at `load_seed --reset` bare gjør noe etter den skrevne bekreftelsen (FR-4, SM-5, DR-4).

**Hvordan.** Brukeren kjørte sjekken på macOS 23. november 2026, på arbeidstreet til story 1.7, mot Docker Compose-databasen etter `migrate` og `load_seed`. Resultatet står her slik brukeren meldte det i chatten. Claude kjørte ikke Docker selv.

**Resultat: bestått.**
- Før og etter omstarten av Docker (`docker compose down`, så `docker compose up -d --wait`) var tallene de samme: 2 bedrifter, 62 produkter, 5 016 salgsuker og 2 innstillinger.
- `window=5` for en bedrift, satt før omstarten, var fortsatt 5 etterpå.
- `load_seed --reset` med svaret `nullstill` lastet testdataene på nytt, og `window` var tilbake til 3.
- Et annet svar, «nei», ble avvist uten endringer.

**Ikke testet.** Omstarten på Windows (testmaskinen er bare tilgjengelig 25. november og 7. desember, og Windows-jobben i GitHub Actions har ingen Docker). Omstarten gjentas på siste commit (story 4.4).

## 2026-11-23 – Feil i KI-generert kode og tekst fra byggingen av story 1.7 (DR-9)

**Hvordan det ble funnet.** Claude Code skrev modellene, leseren, kommandoen, testene og dokumentene i story 1.7 med `bmad-build`, uten subagenter. Testene, Ruff og `makemigrations --check` fant tre feil. Deretter gikk byggeøkten selv gjennom diffen med Blind Hunter og fant 10 funn (BH-1 til BH-10): 3 ble rettet, 6 avvist og 1 utsatt som uverifisert.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| `Meta` i modellene brukte lister, som Ruff avviser (RUF012), og `ordering` som tuppel ga en annen modelltilstand enn migrasjonen | Ruff og `test_migrations_match_the_models` | Tupler i `Meta`, og `ordering` er tatt bort, fordi spørringene sorterer på `position` selv. Migrasjonen er laget på nytt | `85308ac` |
| Regelen som leser grensene i FR-20 fra PRD-en krevde enheten «weeks» eller «%» bak tallene, så raden for glattingsfaktoren («0.1 to 0.9») ga en `KeyError` | `test_the_ranges_are_the_ones_in_the_prd` | Enheten er valgfri | `85308ac` |
| `schema_version` 1.0 ble godtatt som versjon 1, fordi 1.0 == 1 i Python | Blind Hunter i `bmad-build` (BH-1) | Typen må være `int`, og testen har et tilfelle for 1.0 | `85308ac` |
| Ingen test leste teksten som `--reset` viser før bekreftelsen, og testen som skulle sjekke at bare kommandoen nevner `--reset`, het noe annet enn den gjorde | Blind Hunter i `bmad-build` (BH-2 og BH-3) | Testen sjekker at teksten nevner selskapene, innstillingene, de justerte mengdene og ordet, og navnet er rettet | `85308ac` |

**Utsatt.** Klonesteget i `windows-setup.yml` kan bare verifiseres av Windows-kjøringen i pull requesten (BH-8), se [Deferred from: code review of spec-1-7](../_bmad-output/implementation-artifacts/deferred-work.md).

**Avvist.** BH-4 til BH-7, BH-9 og BH-10: antall spørringer, grenene i modellene (Story 3.1), hasher som ikke er PBKDF2, at generatoren og leseren sjekker det samme to ganger, meldingen uten input og slettingen som leser radene. De står under «Review Triage Log» i [spesifikasjonen for story 1.7](../_bmad-output/implementation-artifacts/spec-1-7-load-the-seed-data-with-an-explicit-reset.md).

## 2026-11-23 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 1.7 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige KI-granskere i `bmad-code-review` gikk gjennom arbeidstreet til story 1.7 mot `main` (`16d93b7`), før noe var committet: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Diffen var uten spesifikasjonen, som bare Edge Case Hunter og Acceptance Auditor fikk. De fant 46 funn: 7 med middels alvor og 39 med lavt. 20 ble rettet, 2 utsatt, 4 var feil funn og 20 ble avvist. Ingen trengte en beslutning av brukeren.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| En fil som ikke kan leses, ga en melding med hele den lokale stien fra operativsystemets feiltekst. Det bryter regelen om at ingen melding har lokale stier | AA-4 | Feilteksten vises ikke, og en test bruker en mappe med navnet `mappe.json` | `85308ac` |
| Leseren godtok 200 tegn i passordhashen, men kolonnen tar 128, og tall over 2 147 483 647. Feilen ville kommet som en rå databasefeil midt i lastingen, etter at `--reset` var bekreftet | BH-4, BH-5, EC-1, EC-2 og VG-1 | Grensene leses fra modellene, tallgrensen er med, og en test sjekker verdiene nøyaktig på grensen | `85308ac` |
| Steget i Windows-jobben godtok hvilken som helst feil med kode 1, også en ødelagt seed-fil | BH-12, EC-13 og VG-3 | Steget krever teksten «Databasen har allerede data» (verifiseres av Windows-kjøringen) | `85308ac` |
| Meldinger om gjentatte kunde- eller varenumre nevnte ikke filen, og meldingen om ulike sluttuker nevnte ikke produktene | EC-17 og AA-3 | Filene og produktene er nevnt, og testene sjekker teksten | `85308ac` |
| Kunde- og bedriftsnavn med mellomrom først eller sist ble godtatt, så et kundenummer som « 1001» ikke kunne skrives inn | EC-5 | Avvises | `85308ac` |
| Testen av at bare kommandoen kjører `--reset`, leste en kort liste filer | BH-10, EC-15 og AA-6 | Alle filer som git sporer, leses, unntatt kommandoen, dokumentene og testene. En `--reset` lagt i `pyproject.toml` ble fanget | `85308ac` |
| Suksessmeldingen kom før transaksjonen var avsluttet, og meldingene sa «ingenting er endret», selv om nøkkelfila kan være laget | BH-1 og BH-11 | Meldingen skrives etter commit, og tekstene sier «ingen data» | `85308ac` |
| README nevnte ikke at `docker compose down -v` sletter databasen, og en setning i statustabellen var utdatert | BH-13 | Begge er rettet | `85308ac` |
| Statustabellen sa «delvis bygd» for FR-4, mens spesifikasjonen sier «bygd» | EC-19 og AA-1 | Står som «bygd» etter omstartssjekken over | `85308ac` |

**Utsatt.**
- **Story 3.1:** modellen for innstillingene har ingen validering av grensene i FR-20 (BH-6 og EC-10).
- **Windows:** klonesteget kan bare verifiseres av pull requestens Windows-kjøring.

**Avvist.** 20 funn, og 4 var feil. Blant dem: et valg som hopper over den skrevne bekreftelsen (`--noinput`), at to kjøringer samtidig kan passere sjekken, at databasen ikke er migrert, `OverflowError` for uke 9999, og at `--reset` kan forkortes til `--res`. Alle står under «Review Triage Log» i [spesifikasjonen](../_bmad-output/implementation-artifacts/spec-1-7-load-the-seed-data-with-an-explicit-reset.md).

## 2026-11-23 – Feil i KI-generert kode og tekst fra byggingen av story 1.8 (DR-9)

**Hvordan det ble funnet.** Av testene, Ruff og en ny lesing av koden før første kjøring, under byggingen av story 1.8 på grenen `story/1-8-log-in-and-see-only-your-own-companys-products` (baseline `7aeb0a7`). Claude bygde innloggingen, utloggingen, produktoversikten og toppfeltet inline, uten subagent.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Første utkast av `login` kalte en metode som ikke finnes (`form.cleaned_data_for_login()`), og `csrf_failure` brukte et attributt som ikke finnes (`request.resolver_match_path`). Begge var plassholdere skrevet før koden var koblet sammen | Ny lesing av koden før første kjøring | `authenticate()` får verdiene fra `cleaned_data`, og stien sammenlignes med `reverse("login")` | `a078c90` |
| CSS-en brukte `font-weight: 600` og `700` og `line-height: 1` direkte, mot regelen i story 1.4 om at skrifter bare kommer fra designtokens | `test_rules_take_colors_fonts_and_radii_only_from_the_tokens` | Reglene bruker `var(--font-label-weight)`, `var(--font-page-title-weight)` og ingen egen linjehøyde | `a078c90` |
| Testhjelperen `session_ids` brukte klientens `session`-egenskap, som lager og lagrer en økt når det ikke finnes noen. Testen av at en mislykket CSRF-sjekk ikke lager økter, så en økt som ikke var der | `test_login_without_a_valid_csrf_token_is_refused` (`Session.objects.count()` var 1) | Hjelperen leser den lagrede økta fra informasjonskapselen | `a078c90` |
| To sider med hvert sitt maskerte CSRF-token er aldri like byte for byte, så testen av at en ny innlasting gir samme side feilet | `test_logged_in_user_is_sent_from_the_login_page_to_the_overview` | Testen fjerner tokenene før sammenligningen | `a078c90` |
| `error.html` hadde en fast lenke til `/produkter/` (BH-6 i story 1.4), som nå er en rute | Åpent punkt i `issues.md` | Lenken bruker `{% url 'products' %}` | `a078c90` |

**Mutasjoner.** Koden ble brutt på 9 steder og satt tilbake, og testene fanget alle: produktene eller uka uten filter på bedriften, innloggingskravet fjernet, CSRF-feilvisningen fjernet, utloggingen som tar GET, innloggingen uten CSRF-sjekk, en melding som nevner feltet og `next` som følges.

## 2026-11-23 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 1.8 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige KI-granskere i `bmad-code-review` gikk gjennom arbeidstreet til story 1.8 mot `main` (`7aeb0a7`), før noe var committet: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Diffen var på 73,5 kB. Spesifikasjonen gikk bare til Edge Case Hunter og Acceptance Auditor. De fant 35 funn: 7 med middels alvor (som grupper) og resten lave eller feil. 19 ble rettet, 13 avvist og 3 var feil funn. Ingen trengte en beslutning av brukeren. Brukeren ba om særlig tester av tilgangen mellom bedriftene og av CSRF-håndteringen.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| En mislykket CSRF-sjekk på en side som ikke er innloggingen, ga 403 også når ingen var logget inn. En utlogging fra et skjema som overlevde økta og CSRF-kapselen, ga «Skjemaet er utløpt». Spesifikasjonen sier at utloggede besøkende får innloggingssiden | EC-1, AA-1 og AA-2 | `csrf_failure` sender en POST fra en besøkende uten innlogging til innloggingssiden, og testen av «ikke innlogget» kjører nå også med CSRF-sjekken på | `a078c90` |
| Innloggede sider ble ikke merket som ikke-lagringsverdige, så Tilbake etter «Logg ut» kunne vise en annen bedrifts liste fra nettleserens historikk | BH-3 | `@never_cache` på oversikten, og en test av `Cache-Control` for hver rute i `ROUTES` | `a078c90` |
| Testen av utloggingen leste bare informasjonskapselen, så den viste ikke at økta var slettet på tjeneren | BH-4 | Testen krever at økt-raden er borte og at den gamle kapselen ikke lenger gir innlogging | `a078c90` |
| Kildeskanningen etter managers utenfor `queries.py` kunne omgås med `models.Product.objects`, en importert alias, `get_model` og en related manager i en mal | BH-7, EC-9 og VG-2 | Alle `.objects`, import av en bedriftsmodell og `get_model` teller, malene skannes, og en test viser at skanningen finner de fire omgåelsene | `a078c90` |
| Testen av at innloggingen ikke skriver om hashen sjekket bare `startswith` og at `last_login` var satt, så en omskriving av hashen ville ikke blitt fanget | AA-3 | Hashen før og etter sammenlignes. En mutasjon som skrev om hashen, ble fanget | `a078c90` |
| Siste registrerte uke over et årsskifte var ikke testet, selv om seed-dataene krysser nyttår. Sorteringen på bare uke ville gitt «uke 52, 2025» | VG-1 | `test_latest_data_week_crosses_the_new_year`. En mutasjon på sorteringen ble fanget | `a078c90` |
| Kundenummeret ble ikke beholdt etter et mislykket forsøk med et NUL-tegn, mot matrisen i spesifikasjonen, og testen hoppet over det tilfellet | EC-6 og AA-4 | Det innskrevne nummeret vises igjen (malen escaper det), og testen har ikke lenger unntaket | `a078c90` |
| Siden for produktoversikten var ikke under skall-testen, og testen av tilgangen brukte bare to små bedrifter | BH-5, VG-3 og AA-7 | `test_logged_in_page_has_the_shell_and_the_app_header`, og `test_the_seed_companies_see_only_their_own_products` med de ekte seed-dataene og passordene | `a078c90` |
| Isolasjonstesten kunne feile tilfeldig på sifre i et maskert CSRF-token, og `test_manage` samlet hele innloggingssuiten med en feil innstillingsmodul | BH-8 og BH-9 | Tokenene fjernes før sjekken, og `test_manage` samler `tests/test_company.py` | `a078c90` |
| Feltene hadde ikke `aria-invalid` etter en feil, og README nevnte ikke at telefontesten sender passordet over vanlig HTTP | BH-12 og BH-15 | `aria-invalid="true"` på begge feltene, og en setning i README | `a078c90` |

**Utsatt.** Ingen funn ble utsatt. Hashen i endringslogg-radene («hash følger») ble fylt inn etter commiten (`a078c90`).

**Avvist.** 13 funn, og 3 var feil. Blant dem: ingen begrensning av antall forsøk eller lengden på feltene (én bruker per maskin, passordene er offentlige), ingen tom-tilstand eller tabelltekst for en bedrift uten produkter (katalogen har ingen tekst, og Epic 2 erstatter listen), at en utdatert innloggingsskjema fra en innlogget bruker bare sender brukeren til oversikten (spesifikasjonen, og en mislykket sjekk skal aldri bytte bedrift), ingen `next` etter innlogging, og at CSS-reglene for felt gjelder alle skjemaer. De står under «Review Triage Log» i [spesifikasjonen](../_bmad-output/implementation-artifacts/spec-1-8-log-in-and-see-only-your-own-companys-products.md).

## 2026-11-23 – Funn i Safari-testen av story 1.8 (FR-1, NFR-10, DR-9)

**Hvordan det ble funnet.** Brukeren testet innloggingen i Safari på macOS 23. november 2026, på arbeidstreet til story 1.8 etter BMAD Code Review. Resultatet står her slik brukeren meldte det i chatten. Claude kjørte ikke Safari selv.

**Feilene.**

| Feil | Årsak | Retting | Commit |
|---|---|---|---|
| Etter utlogging fra A og B viste Tilbake-knappen produktoversikten igjen. En oppdatering av siden sendte til innloggingen | Serveren var riktig: `Cache-Control: no-store` ble sendt (sjekket med curl), og en forespørsel uten økt ble sendt til innloggingen. Safari viser siden fra tilbake-hurtigbufferen, og WebKit overlater det til `pageshow`. Claudes rettelse i reviewen (`never_cache`) var derfor ikke nok i Safari | `app.js` laster en gjenopprettet side på nytt (`pageshow` med `persisted`), bare på innloggede sider. Brukeren valgte det, og AD-11 er utvidet med en rad i endringsloggene. Testene sjekker script-taggen, innholdet og at utloggede sider ikke har script. Verifisert i node og med en ekte server | `a078c90` |
| Et gammelt innloggingsskjema sendt på nytt etter innlogging og utlogging ga «Skjemaet er utløpt» | Innloggingen bytter CSRF-token, så skjemaet fra Tilbake-historikken feiler sjekken. Visningen fra reviewen omdirigerte bare innloggede brukere. Gjenskapt med curl | `csrf_failure` sender hver POST fra en besøkende uten innlogging til en ny innloggingsside (ingen innlogging skjer), og logger avslaget selv, siden Django bare logger en 403. Siden «Skjemaet er utløpt» er igjen for en innlogget brukers andre skjemaer. Tre tester og to mutasjoner | `a078c90` |

**Ikke en feil.** At en oppdatering etter utlogging sender til innloggingen er riktig oppførsel.

## 2026-11-23 – Manuelle tester av innlogging og isolasjon (Story 1.8; FR-1, FR-2, NFR-6, NFR-10, SM-4)

**Hva som ble testet.** At hver testbedrift logger inn og ser bare egne produkter og egen siste uke, at utloggingen og Tilbake-knappen virker, at et gammelt innloggingsskjema ikke gir en feilside, og at sidene ser riktige ut ved 320 px, 390 × 844 og 820 × 1180 og på en ekte telefon.

**Hvordan.** Brukeren testet 23. november 2026, på arbeidstreet til story 1.8, først etter BMAD Code Review ([funnene fra Safari](#2026-11-23--funn-i-safari-testen-av-story-18-fr-1-nfr-10-dr-9)) og så på nytt etter rettingene. Resultatet står her slik brukeren meldte det i chatten. Claude kjørte ikke Safari selv.

**Resultat av retesten: bestått.**
- **Safari på Mac (responsiv visning):** Tilbake etter utlogging virker for Testbedrift A og B, og produktoversikten vises ikke. Et gammelt innloggingsskjema sendt på nytt gir et nytt, tomt skjema uten CSRF-melding. Innloggingen og produktoversikten ser riktige ut ved 320, 390 og 820 px. Den hvite fokusringen er bekreftet på «Produktoversikt» og «Logg ut» ved 320 px.
- **Ekte iPhone 13 i Safari over lokalnettet (NFR-6), iOS 27.0.1:** innloggingen virker for begge testbedriftene. A viser egne produkter og uke 45, 2026, og B egne produkter og uke 44, 2026. Layout, tekst og berøringsknapper fungerer visuelt bra. Etter utlogging og Tilbake vises innloggingssiden. Appen ble stoppet med Ctrl+C etter testen, og `PROGNOSE_LAN_HOST` var bare satt på startkommandoen.

**Ikke bekreftet.** At iPhone ikke zoomer inn ved inntasting i feltene (16 px tekst). Det sjekkes på nytt på den ekte telefonen i story 4.4 (`issues.md`). Windows er ikke testet (testmaskinen er tilgjengelig 25. november og 7. desember).

## 2026-11-24 – Feil i KI-generert kode og tekst fra byggingen av story 2.1 (DR-9)

**Hvordan det ble funnet.** Av mutasjonstestene og testene under byggingen av story 2.1 på grenen `story/2-1-find-the-valid-weeks-unusual-weeks-and-level-shifts` (baseline `1b8927d`). Claude bygde `src/forecasting/weeks.py` og testene inline, uten subagent. Reglene R-1, R-10 og R-11 ga riktig svar for alle tilfellene i regnearket ved første kjøring.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Det første settet med 20 mutasjoner av `weeks.py` fanget alle, men testene hadde tre hull som det ikke dekket: uker som sjekkes fra 1 eller 2 tidligere uker (E19), en baseline på 1 som aldri flagges, og at funksjonen bare virker for en liste. Mutasjonssettet var skrevet ut fra koden og ikke ut fra hvert ledd i R-10 | Verification Gap-granskeren og et andre sett mutasjoner (se neste del) | Tester for hvert ledd: `test_a_week_with_fewer_than_three_earlier_valid_weeks_is_not_checked`, en baseline på 1 i `test_the_baseline_uses_the_three_most_recent_earlier_weeks_only` og en generator i `test_the_classification_does_not_change_its_input_and_takes_any_iterable`. Alle 29 mutasjoner fanges nå | `5548f4e` |

**Mutasjoner.** `weeks.py` ble brutt på 29 steder og satt tilbake etter hvert sett, og filen ble sammenlignet byte for byte med kopien: `>=` for `>`, faktoren 3, baseline på 2 eller 4 uker eller over alle tidligere uker, gjennomsnitt, største eller minste verdi i stedet for medianen, null-baseline tillatt, utsolgte uker regnet som gyldige, nytt nivå av 2 eller 4 uker, et brutt løp, og uker som sjekkes fra 1 eller 2 tidligere uker.

## 2026-11-24 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 2.1 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige KI-granskere i `bmad-code-review` gikk gjennom arbeidstreet til story 2.1 mot `main` (`1b8927d`), før noe var committet: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Diffen var på 24,8 kB (55,3 kB med dokumentene for Acceptance Auditor). Spesifikasjonen gikk til Edge Case Hunter og Acceptance Auditor. Byggeflyten har bare de tre første lagene, så Acceptance Auditor, som rutinen for kodegjennomgang og story 1.1 til 1.8 bruker, ble lagt til før commiten. Den første Verification Gap-kjøringen fikk en feilskrevet filsti i oppdraget fra Claude, fant filen likevel og meldte ingen funn, så den ble gjentatt med riktig sti. De fant 29 funn: 3 med middels alvor (som grupper), og resten lave eller feil. 16 ble rettet, 5 avvist og 8 var feil funn. Ingen trengte en beslutning av brukeren.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Regelen «færre enn 3 tidligere uker sjekkes ikke» var ikke testet: en endring til `>= 1` eller `>= 2` tidligere uker passerte alle 46 testene, fordi første tre uker i E19 aldri hopper | VG-1 | `test_a_week_with_fewer_than_three_earlier_valid_weeks_is_not_checked` | `5548f4e` |
| Regnearket oppgir de gyldige ukene bare som antall, og testen sammenlignet bare antallet. Feil uker med riktig antall ville passert, og den eneste sjekken av posisjoner gjentok funksjonens egen regel | BH-6 og EC-5 | Hvert tilfelle og produkt sammenligner også posisjonene med R-1, og E7 oppgir 1, 2, 5 og 6 | `5548f4e` |
| Ingen direkte test av en baseline på 0, av et nytt nivå etter det første, eller av en funksjon som tar en generator, selv om testnavnet sa «any sequence» | BH-8, EC-4, BH-5, EC-1 og VG-2 | Tre nye tester, og `tuple(weeks)` først i funksjonen | `5548f4e` |
| Testen av produktene kunne bli tom uten feil, og importtesten krevde nøyaktig samme mengde og gjentok AD-1-testen uten å si hvorfor den er nødvendig | BH-7, EC-6, BH-10 og EC-7 | Antallet kontrollerte produkter må være lik antallet i regnearket, og importtesten sjekker en delmengde og sier at den holder klokken ute | `5548f4e` |
| Testene for håndlagde historier bar E-n-navn som om de var rader i regnearket, en sjekk som ikke kunne feile (`len(run) == 3`) og et tidspunkt i `sprint-status.yaml` som Claude hadde funnet på | BH-9, VG-3, BH-12 og AA-1 | Teksten sier «som i E8» og så videre, sjekken er fjernet, og tidspunktet er klokka da filen ble endret | `5548f4e` |

**Utsatt.** Ingen funn ble utsatt.

**Avvist.** 5 funn, og 8 var feil. Blant dem: ingen kontroll av flyttall, `None` eller negative tall (tallene kommer fra heltallskolonner og den kontrollerte seed-dataen), at `Week` er en `NamedTuple` i stedet for en dataklasse, at basislisten bygges på nytt for hver uke (høyst 104 uker), og at dokumentene og statusen ikke var med i diffen (de er siste oppgave, etter reviewen). De står under «Review Triage Log» i [spesifikasjonen](../_bmad-output/implementation-artifacts/spec-2-1-find-the-valid-weeks-unusual-weeks-and-level-shifts.md).

**Merknad om prosessen.** Granskerne endret `weeks.py` selv for å teste mutasjoner i arbeidstreet, og én av dem satte filen tilbake feil én gang (`OUTLIER_FACTOR = 3`) og rettet det. Claude sammenlignet filen med kopien fra før reviewen, og den var identisk. Neste gang bør oppdraget si at granskerne ikke skal endre filer i arbeidstreet.

## 2026-11-24 – Feil i KI-generert kode og tekst fra byggingen av story 2.2 (DR-9)

**Hvordan det ble funnet.** Av testene og mutasjonstestene under byggingen av story 2.2 på grenen `story/2-2-calculate-the-base-forecast-with-the-moving-average-or-exponential-smoothing` (baseline `a66efb4`). Claude bygde `src/forecasting/forecast.py` og testene inline, uten subagent. Reglene R-2, R-3, R-4 og R-6 ga riktig svar for alle 24 tilfellene og alle 11 produktene i regnearket ved første kjøring.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Ruff (B008) avviste testens hjelpefunksjon, som hadde `ForecastSettings()` som standardverdi for et argument | `uv run ruff check` | En felles `DEFAULT_SETTINGS` utenfor funksjonen | `0c31ef6` |
| Testen av vinduet brukte en feil rekkevidde (`range(14, 36, 2)` i stedet for `range(14, 38, 2)`), så den beregnede forventningen manglet siste uke | Claude, ved gjennomlesing av testen før første kjøring | Rekkevidden er rettet | `0c31ef6` |

**Mutasjoner.** `forecast.py` ble brutt på 55 steder og satt tilbake, og filen ble sammenlignet byte for byte med kopien: innstillingen snudd, uvanlige uker alltid eller aldri utelatt, nytt nivå utelatt, alle uker brukt, vinduet én for lite eller for mye, de første i stedet for de siste ukene, byttet α, startnivå 0, første uke brukt to ganger, første nivå som prognose, utsolgte uker som salg, grensen på 3 gyldige uker satt til 2, til 4, med `<=` eller fjernet, vindussjekken med `<=` eller fjernet, eksponentiell glatting som krever 2 uker eller vinduet, årsakene byttet, ukjent metode tatt for eksponentiell glatting, avrunding, heltallsdivisjon, `Decimal` uten omgjøring, lagerbeholdningen brukt, ukene ikke gjort om til en tuple, posisjoner fra 0, tomme felt for uvanlige uker, nytt nivå, innstillinger og antall uker, nivåer for det glidende gjennomsnittet, og 19 på kontrollen av innstillinger (ikke kalt, kalt for sent, metoden, vindustypen, hver ende av vinduet eller α flyttet eller gjort streng, `Decimal` mot flyttall, og vinduet ikke kontrollert for eksponentiell glatting). 54 ble fanget. Mellom to runder overlevde to: en kontroll av `bool` som aldri kan slå inn (0 og 1 er under det minste vinduet), som er fjernet, og vinduet for eksponentiell glatting, som fikk en test. Den siste er en ekvivalent mutant: sjekken av 3 gyldige uker gjort på kalkulasjonsukene, som ikke kan skilles fra den ekte, fordi 3 gyldige uker alltid gir minst 3 kalkulasjonsuker (R-10 sjekker aldri de tre første ukene).

## 2026-11-24 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 2.2 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige, skrivebeskyttede KI-granskere i `bmad-code-review` gikk gjennom arbeidstreet til story 2.2 mot `main` (`a66efb4`), før noe var committet: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Diffen var på 18,4 kB. Spesifikasjonen gikk til Edge Case Hunter og Acceptance Auditor. Claude skrev igjen en feil filsti i oppdraget til Verification Gap, som meldte «ingen hull» på 40 sekunder, så oppdraget ble gjentatt med riktig sti og med krav om at granskeren oppgir hvilken diff den leste. De fant 23 funn: 2 med middels alvor (som grupper), og resten lave eller feil. 14 ble rettet, 7 avvist og 2 var feil funn. Ett punkt gikk til brukeren, som ba om en vurdering av om kjernen skal avvise et ugyldig vindu og en ugyldig α (se under).

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| To tellinger i `test_the_listed_examples_are_all_checked` sammenlignet leseren med sitt eget filter og kunne aldri feile, selv om teksten sa at en fjernet rad ikke går ubemerket hen | BH-2, EC-7, EC-8 og EC-10 | Eneste tilfelle som er utelatt må være E14, og alle regeltestprodukter må kontrolleres | `0c31ef6` |
| E23 og FR-21-variantene stod i matrisen, men ikke i listen over eksempler | BH-3 og AA-2 | E23, FR-21 a og FR-21 b er lagt til | `0c31ef6` |
| R-6 var ikke testet med 2 gyldige uker og et vindu på 2, eller med nøyaktig 3 gyldige uker for eksponentiell glatting | BH-6 | Vindu 2 i testen av 2 gyldige uker, og en test av 3 gyldige uker for begge metoder | `0c31ef6` |
| Ingen test sa at det glidende gjennomsnittet ikke har nivåer, og fem tester nevnte bare en av E-n og FR-n | VG-1 og AA-1 | `levels == ()` i testen, og E-n og FR-n i teksten til testene | `0c31ef6` |
| Kjernen kontrollerte bare metoden: vindu 0 ga `ZeroDivisionError`, og et negativt vindu eller en α utenfor 0,1 til 0,9 ga et tall som ligner en prognose. Funnet ble først avvist, siden skjemaet i story 3.1 skal kontrollere verdiene | BH-1 og EC-1 til EC-4, og brukerens spørsmål | `check_settings` avviser metode, vindu og α utenfor definisjonene i `settings.py` med `ValueError`, før noe beregnes, for begge metodene og også uten prognose. Grensene leses fra `settings.py`. 28 nye tester og 19 mutasjoner | `0c31ef6` |

**Utsatt.** Ingen funn ble utsatt.

**Avvist.** 7 funn, og 2 var feil. Blant dem: negative tall og `None` (verdiene kommer fra heltallskolonner og den kontrollerte seed-dataen), at årsaken er en tekststreng og ikke en `Enum` (som metodene og varslene), og at kalkulasjonsukene bare sammenlignes som antall (verdien av prognosen og nivåene viser hvilke uker som er brukt). De står under «Review Triage Log» i [spesifikasjonen](../_bmad-output/implementation-artifacts/spec-2-2-calculate-the-base-forecast-with-the-moving-average-or-exponential-smoothing.md).

**Merknad om prosessen.** Granskerne leste og rapporterte bare. Claude sammenlignet hashene av alle filer i `src`, `tests`, `reference`, `docs` og implementasjonsfilene før og etter reviewen, og de var identiske.

## 2026-11-24 – Feil i KI-generert kode og tekst fra byggingen av story 2.3 (DR-9)

**Hvordan det ble funnet.** Av testene og mutasjonstestene under byggingen av story 2.3 på grenen `story/2-3-round-and-format-every-number-the-same-way` (baseline `1e213d4`). Claude bygde `rounding.py`, formatene i `display.py`, tallfiltrene og testene inline, uten subagent. Avrundingen ga riktig svar for E5 (70, ikke 71), E20 («10,3») og E21 («0,07», 1) og for alle viste verdier i regnearket ved første kjøring.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Testen forventet at flyttallet 0,1234565 ble avrundet opp til 0,123457 med 6 desimaler, men flyttallets eksakte verdi er 0,12345649…, så riktig svar er 0,123456 | `uv run pytest`, første kjøring | Forventningen bruker `Decimal("0.1234565")`, der 7. desimal er en ekte 5-er | `92da6bf` |
| Testens liste over eksempler med en oppgitt bestillingsmengde hadde fire (E4, E5, E6, E21), men regnearket oppgir den også for E23, E24 A og B og FR-21 d. Vakten feilet, og alle åtte består | `test_the_spreadsheet_examples_for_rounding_are_all_checked` | Listen har alle åtte | `92da6bf` |
| `\u2212` og `\u00a0` ble skrevet inn i `display.py` som selve tegnene, så det hårde mellomrommet var usynlig i koden | Mutasjonsskriptet fant ikke teksten | Konstantene er skrevet som escape-sekvenser | `92da6bf` |

**Mutasjoner.** Koden ble brutt på 54 steder og satt tilbake, og filene ble sammenlignet byte for byte med kopiene: det første trinnet til 6 desimaler fjernet, endret til 5, 3 eller 7, `ROUND_HALF_EVEN` eller `ROUND_CEILING` i stedet for `ROUND_HALF_UP`, avrunding opp byttet med `math.ceil` eller gjort før de 6 desimalene, `round()` i stedet for `decimal`, minustegn og null, kontrollen av NaN, uendelig og antall desimaler, desimaler på feil sted, bindestrek i stedet for U+2212, punktum i stedet for komma, vanlig mellomrom eller ingen før «%», tusenskille, feil antall desimaler for prognose, utregning og hele tall, året utelatt eller satt på feil uke, feil tegn mellom uke og år, filtre byttet eller fjernet og `|whole_number` fjernet fra `products.html`. Alle 54 ble fanget.

## 2026-11-24 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 2.3 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige, skrivebeskyttede KI-granskere i `bmad-code-review` gikk gjennom arbeidstreet til story 2.3 mot `1e213d4`, før noe var committet: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Spesifikasjonen gikk bare til Edge Case Hunter og Acceptance Auditor. De ga 34 funn.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Avrundingen feilet ujevnt på feil inndata: `None` ga `TypeError`, en tekst som «70» ble avrundet uten feil (og ville skrevet seg ut uavrundet gjennom et filter), en bool ble tatt som 0 eller 1, og en verdi over omtrent 1e22 ga `InvalidOperation` i stedet for `ValueError` som NaN | BH-5, EC-1, EC-2, EC-17, VG-2, VG-3 og AA-5 | Det som ikke er et tall (`None`, tekst, bool) gir `TypeError`, og det som ikke er endelig eller er for stort gir `ValueError`, med tester for hvert tilfelle og for de fire filtrene | `92da6bf` |
| Vakten mot avrunding og formatering utenfor kjernen var smalere enn teksten sa: `decimal.ROUND_UP` som attributt, andre avrundingsmoduser, `math.trunc`, Djangos tallfunksjoner i `.py`-filer, `.txt`-maler og skript ble ikke sett, regex-en slo ut på «localize» i et klassenavn, og Djangos tusenskille var ikke kontrollert | BH-1, BH-2, BH-3, EC-8, EC-9, EC-10, VG-1 og AA-2 | Vakten leter etter alle `ROUND_`-navn, `trunc`, Djangos formateringsnavn og -moduler, `.txt`-maler og `toFixed` og lignende i skript, har en strammere regex med egne tester og kontrollerer at `USE_THOUSAND_SEPARATOR` er av. Seks injiserte brudd ble fanget | `92da6bf` |
| Testen av filtrene godtok enhver `Exception` og prøvde bare `None`, og testen av forbudte tegn sjekket ikke at U+2212 og U+00A0 faktisk står der | BH-6, BH-8, EC-13 og EC-15 | Hvert filter mot `None`, tom tekst, «70», bool, NaN og uendelig med navngitt feil, og flere verdier med tegnene sjekket | `92da6bf` |
| E21-testen gjentok «0,07» og 1 ved siden av regnearkverdiene, og den lånte formelen for bestillingsmengden ble ikke sammenlignet med `order_unrounded` | AA-4, EC-12 og EC-16 | Literalene er fjernet, og formelen sammenlignes med den oppgitte verdien innenfor `TOLERANCE` | `92da6bf` |
| `display.py` sa at bare standardbiblioteket importeres, men filen importerer også `forecasting/rounding.py` | EC-18 | Teksten nevner begge | `92da6bf` |

**Utsatt.** Ingen funn ble utsatt.

**Avvist.** 7 grupper, blant dem: at lageret i `products.html` bare sjekkes mot kildeteksten (et heltall skrives likt med og uten filteret, og en mutasjon som fjerner filteret fanges), at ukeetikettene mangler filtre og kontroll av ukenummeret (valgt i spesifikasjonen, og ukene kommer fra kontrollerte heltallskolonner), at `round_up_to_units` ikke avrunder negative verdier til 0 i koden (gulvet på 0 er bestillingsberegningen i story 2.4), og en vakt mot alle f-strengformater (`models.py` og `seed.py` bruker `:02d` for uke-identifikatorer).

**Merknad om prosessen.** Granskerne leste og rapporterte bare. Claude sammenlignet hashene av alle filer i `src`, `tests`, `reference`, `docs`, `.logs` og implementasjonsfilene før og etter reviewen, og de var identiske. Mutasjonene på rettingene (5 på inndatakontrollen og 6 injiserte brudd på vakten) ble kjørt av byggeøkta, ikke av granskerne, og alle ble fanget.

## 2026-11-24 – Feil i KI-generert kode og tekst fra byggingen av story 2.4 (DR-9)

**Hvordan det ble funnet.** Av testene og mutasjonstestene under byggingen av story 2.4 på grenen `story/2-4-calculate-the-week-forecasts-the-scenarios-and-the-suggested-order-quantity` (baseline `f30fc3c`). Claude bygde ukeprognosene, scenarioene, bestillingsmengden, `horizon.py` og testene inline, uten subagent. E3, E4, E5 (70, ikke 71), E6, E21, E23, E24, E28 og FR-21 c og d ga riktig svar ved første kjøring.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Testen fra story 2.2 `test_the_stock_on_hand_does_not_change_the_base_forecast` sammenlignet hele resultater, og de er nå ulike fordi lageret og bestillingen ligger i resultatet | `uv run pytest`, første kjøring | Testen sammenligner grunnprognosen, ukeprognosene og scenarioene, og viser at bare bestillingsmengden endres | `05b0844` |
| Testen av ukeetikettene forventet «uke 2/2027» for uke 2, men bare uke 1 har året i en liste (story 2.3) | `uv run pytest` | Forventningen er «uke 2» | `05b0844` |

**Mutasjoner.** Koden ble brutt på 33 steder og satt tilbake, og filene ble sammenlignet byte for byte med kopiene: gulvet på 0 fjernet, `1 − m` i stedet for `1 + m`, plusstegn på lageret, avrunding med `int() + 1`, `1 − s` og `1 + s` byttet, gulvet i det pessimistiske scenarioet fjernet, ukeprognosene med to uker i stedet for tre, flagget for notatet satt til alltid sant og alltid usant, marginbeløpet med feil faktor, scenarioprosenten byttet med marginen, prosent delt på 10, lageret satt til 0 i resultatet, kontrollene av prosentene og lageret fjernet eller løsnet (grensene, bool, type, `< -1`), og i `horizon.py` forskjøvet uke, året fra startåret, ukene fra 0, tre uker byttet med fire, typekontrollen fjernet og kalenderen byttet med en egen regning, og to standardverdier endret. Alle ble fanget.

## 2026-11-24 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 2.4 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige, skrivebeskyttede KI-granskere i `bmad-code-review` gikk gjennom arbeidstreet til story 2.4 mot `f30fc3c`, før noe var committet: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Spesifikasjonen gikk bare til Edge Case Hunter og Acceptance Auditor. De ga 36 funn.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Vakttesten `test_the_spreadsheet_examples_for_rounding_are_all_checked` var slettet av et skript som skulle bytte ut den lånte formelen, og ingenting vaktet lenger de viste verdiene (E1, E2, E13, E20, E27) | BH-1, EC-9, VG-1 og AA-1 | Testen er gjenopprettet | `05b0844` |
| `horizon_weeks` ga feilmeldinger uten året, stolte på standardbiblioteket for typekontrollen og ga `OverflowError` ved 9999 uke 52 | BH-8, EC-6, EC-7 og AA-5 | Eksplisitt typekontroll og én `ValueError` som navngir året og uka, med tester | `05b0844` |
| «Flat horizon» og «Scenario limits» ble testet med egne salgstall, ikke med E1 og dens 14,333 og 7,167 | EC-12, AA-3 og AA-4 | Begge testene leser E1 fra regnearket | `05b0844` |
| Den andre veien til ingen prognose (for få kalkulasjonsuker), en ugyldig prosent for et produkt uten prognose og en urelatert påstand i kontrollen av klokka manglet eller var feil | AA-6 og BH-9 | To nye tester, og påstanden er fjernet | `05b0844` |
| Teksten om lageret sa «positivt heltall» selv om 0 godtas, og meldingen sa «not below 0» | BH-7 | «At least 0» | `05b0844` |
| Testen `test_only_week_1_feeds_the_order...` beviste bare en nullprognose, og mutasjonen «marginen på feil uke» kan ikke feile før Epic 5 | EC-11, AA-2 og VG | Testen har fått et navn som viser det den viser, og mutasjonen er ført som ekvivalent i spesifikasjonen | `05b0844` |
| To kjedede sammenligninger var vanskelige å lese | BH-10 | Vanlige påstander | `05b0844` |

**Utsatt.** Ingen funn ble utsatt.

**Avvist.** 10 grupper, blant dem: at bestillingstesten i `test_rounding.py` bruker kjernens egen formel (story 2.3 overlot det til denne storyen), at prosentene gir `ValueError` og lageret `TypeError` (hver følger sin egen konvensjon, og begge navngir verdien), at `Decimal` avvises (modellen har heltallskolonner), at negative salg, et lager over 2**53 og uendelig bestilling er utenfor rekkevidde, og at `week_forecasts` ikke sammenlignes (regnearket oppgir den bare for de sesongjusterte tilfellene, som er Epic 5).

**Merknad om prosessen.** Granskerne leste og rapporterte bare. Claude sammenlignet hashene av alle filer i `src`, `tests`, `reference`, `docs`, `.logs` og implementasjonsfilene før og etter reviewen, og de var identiske. Mutasjonene på rettingene (36 i alt etter reviewen) ble kjørt av byggeøkta, ikke av granskerne, og alle ble fanget. Før reviewen oppdaget Claude selv at en av fire rapporter hadde en skrivefeil i stien til diff-filen, og rettet den med en melding til granskeren før den hadde rapportert.


## 2026-11-27 – Feil i KI-generert kode og tekst fra byggingen av story 2.5 (DR-9)

**Hvordan det ble funnet.** Av testene og mutasjonstestene under byggingen av story 2.5 på grenen `story/2-5-give-each-product-its-warnings-notes-and-confidence-label` (baseline `b27a277`). Claude bygde varslene, notatene, tillitsmerket, begrunnelsene og `week_at_position` inline, uten subagent. E11 a og b, E12 (9 og 8 uker), E28, E29 a til g og de 11 regeltestproduktene ga riktig svar ved første kjøring av kjernen.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Testen av `week_at_position` forventet uke 52 i 2025 for posisjon 1 av 3 som ender i uke 1 i 2026, men det er uke 51 | `uv run pytest` | Forventningen er uke 51, og posisjon 2 er uke 52 | `e74a814` |
| Testen av E29 e forventet ukene 36 og 40 for de uvanlige ukene, men posisjon 4 og 8 av 12 som ender i uke 45 er uke 37 og 41 | Claude, ved å regne ukene tilbake før kjøringen | Forventningen er uke 37 og 41 | `e74a814` |
| En test av en kort historikk forventet varselet om for lite data, men 4 gyldige uker gir en prognose | `uv run pytest` | Forventningen er bare varselet om utsolgte uker | `e74a814` |
| Ruff ISC004 på tre strenger som ble satt sammen uten parenteser i testene og i `explanation/trust.py` | `ruff check` | Konstanter og en lokal variabel | `e74a814` |
| Frasen «Middels: gamle data, 9 uker siden siste gyldige uke.» kan aldri forekomme alene, og entallet «Produktet har 1 gyldig uke.» manglet i meldingskatalogen | BH-1 og AA-5 | Brukeren bestemte 27. november: katalogen merker frasen som vakttilfelle og har entallet og nullfallet, og en test leser katalogen | `e74a814` |
| Mutasjonsskriptet ga foreldet bytekode: mutasjonen som byttet to varselnavn (samme lengde) og tilbakestillingen kom i samme sekund, så Python brukte den muterte `.pyc`, og en vanlig testkjøring etterpå feilet. Mutasjonene etter den kunne ha gått mot feil kode | `uv run pytest` etter loggføringen | `PYTHONDONTWRITEBYTECODE=1` og tømt `__pycache__` før hver mutasjon; alle 45 mutasjoner ble kjørt på nytt og fanget, og suiten består | `e74a814` |

**Mutasjoner.** Koden ble brutt på 42 steder og satt tilbake, og filene ble sammenlignet byte for byte med kopiene: perioden på 11 og 13 uker, gamle data ved 7, 8 og 10, grensene 12, 104 og 100 med `<` byttet med `<=` og med ±1, rekkefølgen av betingelsene i R-16 byttet to ganger og den uten prognose fjernet, perioden forskjøvet, uker siden siste gyldige uke forskjøvet, de fem varslene snudd, byttet eller fjernet, varselet om uvanlige uker som leser innstillingen, enhetene fra feil posisjon, notatet alltid eller aldri, `week_at_position` forskjøvet og med feil grense, og i tekstene flertall, «og», «tatt med», rekkefølgen av setninger og tallet 12. Én overlevde: R-16 telte kalkulasjonsuker og ikke gyldige uker. Testen `test_excluded_unusual_weeks_still_count_as_valid_weeks_for_the_label` fanger den nå.

## 2026-11-27 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 2.5 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige, skrivebeskyttede KI-granskere i `bmad-code-review` gikk gjennom arbeidstreet til story 2.5 mot `b27a277`, før noe var committet: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Spesifikasjonen gikk bare til Edge Case Hunter og Acceptance Auditor. De ga 26 funn (Verification Gap fant ingen hull).

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| `warning_texts` og `note_texts` hoppet over en kode uten tekst, så et nytt varsel eller notat ville blitt utelatt uten feil | BH-3 og EC-4 | Bare nytt nivå hoppes over (FR-17b), alt annet gir `KeyError`, med tester | `e74a814` |
| `_condition_phrase` falt gjennom til teksten for «høy» for en ukjent betingelse, og `_insufficient_data_text` til teksten for glidende gjennomsnitt for en ukjent årsak | BH-4, BH-6, EC-1 og EC-3 | Eksplisitte grener og `ValueError`, med tester | `e74a814` |
| Seedtesten sa at hver betingelse i R-16 er dekket, men sjekket fem av sju | BH-7 og AA-8 | Beskrivelsen sier hvilke to regnearket dekker (E11 b og E29 g) | `e74a814` |
| E7 ble lest som «E29 a» med 22,0 og 25 skrevet i testen, og ukene i E8 var skrevet inn | BH-8 og AA-4 | Testene leser E7 og E8 fra regnearket og sammenligner bestillingen med samme historikk uten de utsolgte ukene | `e74a814` |
| Testen av en kort historikk viste ikke et varsel i en historikk på under 12 uker, og to hull (0 uker siden siste gyldige uke, setningen «Nytt nivå …» etter en annen betingelse) var utestet | BH-9 og BH-10 | Tre tester | `e74a814` |
| To lange docstring-linjer og et avsnitt med feil linjebryting | BH-12 | Omskrevet | `e74a814` |

**Utsatt.** Ingen funn ble utsatt.

**Avvist.** 10 grupper, blant dem: plassholderen for hashen i endringsloggen (fylles ut etter commiten), konstantnavnene i Code Map og at dokumentene ikke var oppdatert før reviewen.

**Merknad om prosessen.** Granskerne leste og rapporterte bare. Claude sammenlignet hashene av alle sporede og usporede filer før og etter reviewen, og de var identiske. Mutasjonene på rettingene (45 i alt etter reviewen) ble kjørt av byggeøkta, ikke av granskerne, og alle ble fanget. Claude skrev en feil sti til diff-filen i prompten til Acceptance Auditor og rettet den med en melding før granskeren hadde rapportert.


## 2026-11-27 – Feil i KI-generert kode og tekst fra byggingen av story 2.6 (DR-9)

**Hvordan det ble funnet.** Av testene og mutasjonstestene under byggingen av story 2.6 på grenen `story/2-6-sort-the-products-by-what-needs-ordering-first` (baseline `3671eba`). Claude bygde uker dekning, «bestill snart»-statusen og `build_overview` inline, uten subagent. E13, E23, E24 og Testbedrift A (4 produkter å bestille snart, 31 enheter, 1 uten prognose) ga riktig svar ved første kjøring.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Svepet forventet lister over uker i `valid_weeks` og `calculation_weeks`, men regnearket oppgir antallet (9 av 45 tilfeller feilet) | `uv run pytest` | Svepet sammenligner antall | `94e8b61` |
| Mutasjonen som snudde produktnummeret i likhetsbryteren overlevde, fordi testene bare hadde «A» og «B», som er like baklengs | mutasjonsskriptet | En test med numrene «10021», «10012», «10005», «2» og «10», som også viser at de sorteres som tekst | `94e8b61` |
| Mutasjonen «uten prognose» ble skrevet slik at den ble lik koden (en ekvivalent mutant), og to mutasjoner traff ikke fordi Ruff hadde brutt linjene | mutasjonsskriptet | Mutasjonen «et produkt med prognose 0 er uten prognose» og en test av `steady(0, 0)` i gruppene; mønstrene ble rettet | `94e8b61` |
| Mutasjonen der «bestill snart» leses fra det uavrundede resultatet overlevde: testen brukte 10 × 1,1, som er nøyaktig 11 | mutasjonsskriptet | `steady(50, 55)`: 50 × 1,1 er 55,00000000000001, men mengden er 0 etter R-9, så produktet er ikke «bestill snart» | `94e8b61` |

**Rettelse fra eksporten.** Midt i byggeøkta sa Claude at tre mutanter overlevde (to for svake tester og en ekvivalent) og to ikke traff. Skriptet viste noe annet: i første kjøring overlevde to (likhetsbryteren med snudd nummer, og den ekvivalente mutanten) og to traff ikke fordi Ruff hadde brutt linjene. «Bestill snart» fra det uavrundede resultatet overlevde først i andre kjøring, etter at mønsteret var rettet, og ble fanget av `steady(50, 55)`. Tabellen over er riktig. Loggene sa også først at CI-kjøringene hadde 960 tester; de hadde 961, fordi Docker-sjekken kjører i CI, og 960 er det lokale tallet.

**Mutasjoner.** Koden ble brutt på 23 steder og satt tilbake, og filene ble sammenlignet med hash før og etter: sorteringen på vist verdi, likhetsbryteren fjernet og snudd, høyeste dekning først, gruppe 2 og 3 byttet, «bestill snart» ved `>= 0` og fra det uavrundede resultatet, dekning ved prognose 0 (`True` og `>= 0`), dekning snudd og med marginen, feil mengde som «uten prognose», forrige og neste forskjøvet eller rundt, hvert av de fire tallene feil, gjennomgangsrekkefølgen med alle produkter og snudd, justeringer ignorert og de andre produktene usortert. Alle ble fanget etter rettingene. Skriptet kjørte med bytekode av og tømt `__pycache__` før hver mutasjon.

## 2026-11-27 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 2.6 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige, skrivebeskyttede KI-granskere gikk gjennom arbeidstreet til story 2.6 mot `3671eba`, før noe var committet: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Spesifikasjonen gikk bare til Edge Case Hunter og Acceptance Auditor. De ga 19 funn (Verification Gap fant ingen hull), i 13 grupper.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Testen av Testbedrift A skrev 4 varsler som en konstant, mens docstringen sa at ingen forventet verdi er kopiert | BH-3 og EC-6 | Docstringen sier at de tre første tallene er mockupens og at 4 er tallet i UX-DR46 | `94e8b61` |
| Svepet sjekket ikke at E23 sier «ingen merknad om for mye lager», og navnga bare hullet | BH-4 og AA-2 | `overstock_note` sjekkes som fraværende. Scenarioenes bestillingsmengder står bare i E22 (bør-ha, FR-13) og er ikke et hull | `94e8b61` |
| Seedtesten sjekket ikke likhetsbryteren, ukefigurene, gjennomgangsrekkefølgen og nabolinkene, og docstringen lovet mer enn den sjekket | BH-5 | Testen sjekker at gruppene er disjunkte og lik rekkefølgen, bryteren, figurene, rekkefølgen og naboene | `94e8b61` |
| Ingen test viste at et varsel ikke avgjør gruppen, bare statusen | BH-9 | `test_a_warning_does_not_decide_the_group_the_status_does` | `94e8b61` |
| Svepet ville gitt `TypeError` for et tilfelle som oppgir `week_forecasts` som ingen, og overvisningstesten mistet en duplisert produktnummer uten feil | EC-4 og EC-5 | `same_numbers` sammenligner ingen med ingen, og testen krever ett produktnummer per tilfelle | `94e8b61` |

**Utsatt.** Ingen funn ble utsatt.

**Avvist.** 7 grupper, blant dem: flyttallsstøy i likhetsbryteren (like brøker av nøyaktige tall gir samme flyttall, og en toleranse gjør sorteringen ikke-transitiv), en `TypeError` for en dekning som mangler hos et «bestill snart»-produkt (kan ikke forekomme, fordi lageret ikke kan være negativt, og feilen ville vært høylytt), validering av nøkler og `adjustments=None`, en `dict` i den frosne oversikten, to nye påkrevde felter på `ProductResult` (bare `forecast_product` bygger den), negativ prognose i uke 1 og at dokumentene ikke var oppdatert før reviewen.

**Merknad om prosessen.** Granskerne leste og rapporterte bare. Claude sammenlignet hashene av alle sporede og usporede filer før og etter reviewen, og de var identiske. Mutasjonene på rettingene (23 i alt etter reviewen) ble kjørt av byggeøkta, ikke av granskerne, og alle ble fanget. Byggearbeidsflyten har bare tre granskerlag, så Claude startet Acceptance Auditor fra laget i `bmad-code-review` slik brukeren ba om.

## 2026-11-27 – Produktsiden i hodeløs Chrome og i Safari (Story 2.7; FR-25, NFR-6, UX-DR7, UX-DR44)

**Hvorfor.** Hver side en story legger til, skal sjekkes ved 320 px, 390 × 844 (iPhone 13) og 820 × 1180 (iPad), og story 2.7 skal vise mengden, tillitsmerket og varslene uten rulling ved 1366 × 768 (1366 × 640 px innhold) også for produktet med flest varselrader i seed-dataene (FR-25, NFR-6). Brukeren ba om at Claude kjører skjermtestene som kan kjøres uten Safari, og at Safari og den ekte telefonen står som brukerens tester.

**Oppsett.**
- Claude tegnet sidene til seks seed-produkter med Djangos testklient mot en testdatabase fylt med `load_seed` (dev-databasen ble ikke rørt) og lagret dem som statisk HTML med appens eget stilark: Strøsand 25 kg (10012), Snøskuffe aluminium (10040) og Impregnert planke (10025) hos Testbedrift A, og Solcellelykt (20018), Parasoll 2 m (20015) og Kompostbeholder (20009) hos Testbedrift B. De har to varselrader, én rad eller ingen prognose, og den lengste begrunnelsen.
- Sidene ble målt i Chrome 120 i den gamle hodeløse modusen (`--headless=old`), fordi den nye modusen krasjet på denne Macen. En liten kontrollerende JavaScript-bit (bare i de lagrede kopiene, aldri i appen) leste sidebredden, plasseringen av panelene og de elementene som stikker utenfor skjermbredden. Claude leste også skjermbilder av 10012 ved 1366 (også etter rettingen under), 20018 ved 390 og 10040 ved 320.
- Dette er en test i en nettlesermotor, ikke i Safari og ikke på en ekte telefon, og det er ikke den responsive visningen i Safari som NFR-6 og UX-DR7 nevner. De målingene hører brukeren til (se under).

**Resultat i hodeløs Chrome.** 8 størrelser × 6 produkter = 48 målinger, ingen med sidelengs rulling og ingen med et element som stikker utenfor skjermbredden.

| Størrelse | Oppsett | Det som ble målt |
|---|---|---|
| 1366 × 640 | to kolonner (392 px liste), panelene side om side | panelene er like høye, og tillitspanelet slutter høyest ved 431 px (Parasoll 2 m) av 640, så mengden, merket og begge radene er synlige uten rulling; listen ruller for seg |
| 1180 × 820 og 901 × 900 | to kolonner (340 px liste), panelene over hverandre med beslutningen først | ingen sidelengs rulling; siden ruller ikke, bare kolonnene |
| 900 × 900, 820 × 1180, 390 × 844, 360 × 800 og 320 × 640 | én kolonne: produktet, så listen | produktet kommer før listen på skjermen, ingen egen rulleramme, ingen sidelengs rulling; ved 390 × 844 slutter tillitspanelet ved 707 px av 844 |

**En rettelse etter første skjermbilde.** Bildeteksten «Foreslått bestillingsmengde for neste uke, uke 46» sto under tallet 11 ved 1366 px, ikke ved siden av det på samme grunnlinje (UX-DR22). Etiketten fikk `flex: 1 1 14rem`, så den bryter innenfor raden når det er plass, og under tallet når det ikke er det (320 px).

**Det som ikke er sjekket i hodeløs Chrome.** Rekkefølgen med Tab (hoppelenken først, så toppfeltet, listen og produktet), fokusringen på hoppelenken og på produktområdet, tastaturrulling og berøringsmål er bare testet i koden (HTML-rekkefølgen og CSS-reglene). Brukeren har bekreftet hoppelenken og fokusringen i Safari på Mac (se under). Tab-rekkefølgen etter hoppelenken, tastaturrulling og berøringsmål er ikke meldt.

**Brukerens tester 27. november 2026: bestått for alle obligatoriske kontroller i story 2.7, med de manglene som står under «Ikke bekreftet».** Resultatet står her slik brukeren meldte det i chatten. Claude kjørte ikke Safari og ikke telefonen selv.
- **Safari på Mac, alle skjermstørrelser i Safaris responsive visning (ikke en ekte enhet):** produktene 10012, 10040 og 20015 er kontrollert. Mobilvisningen ved 390 og 320 px fungerer. Ved 820 × 1180 er 10012, 10040 og 20015 kontrollert og bekreftet (brukeren meldte det i en senere melding, uten flere detaljer). Hoppelenken «Gå til produktet» og fokusringen er bekreftet. Tilgangskontrollen mellom bedriftene gir riktig 404-side, og som Testbedrift B (1002) gir A-produktet 10012 den samme 404-siden.
- **Safari på Mac, 1366 × 768 i Safaris responsive visning (ikke et vindu på en ekte skjerm), meldt av brukeren i en senere melding:** Testbedrift A, produkt 10012 (Strøsand): 11 enheter, «Middels» og begge varselrader synlige uten rulling. Testbedrift B, produkt 20015 (Parasoll 2 m): 12 enheter, «Middels» og begge varselrader synlige uten rulling. Panelene har samme høyde, og det er ingen synlig sidelengs rulling. Serveren er stoppet. Mengdene og merkene stemmer med dataene (11 og 12, begge «middels», med varslene utsolgte uker og uvanlig uke for 10012 og utsolgte uker og gamle data for 20015).
- **Ekte iPhone 13 i Safari over lokalnettet (NFR-6):** innloggingen som Testbedrift A virker. Produkt 10012 viser det samme som på Mac. Produkt 10040 viser merket «Lav» og ingen foreslått bestillingsmengde. Produkt 20015 (Testbedrift Bs produkt) gir riktig 404-side for A. Testen ble gjort via lokal Wi-Fi-deling med `PROGNOSE_LAN_HOST` (se hindringen under), og serveren er stoppet.

**Ikke bekreftet, og derfor ikke ført som bestått.**
- Safari-versjon, macOS-versjon og iOS-versjon: brukeren har ikke oppgitt dem.
- Høyden på 640 px innhold: akseptkriteriet gjelder en skjerm på 1366 × 768 med 1366 × 640 px innhold. Safari-testen ble meldt ved 1366 × 768 i den responsive visningen, så den viser at innholdet er synlig ved en høyde på 768 px, ikke at det er det ved 640 px. 640 px er bare målt i hodeløs Chrome (høyest 431 px). Dette er en mindre svakhet, ikke et krav som gjenstår.
- Ved 390 × 844 meldte brukeren «390 px», så høyden 844 er ikke bekreftet.
- Andre 404-kontroller på Mac enn B (1002) mot 10012: brukeren meldte bare at tilgangskontrollen ga riktig side, uten å si hvilke numre og innlogginger.
- Innlogging som Testbedrift B på iPhonen: ikke meldt.
- Tab-rekkefølgen og fokusringen på iPhonen: ikke meldt, og ikke relevant uten tastatur.
- Berøringsmålene i produktlisten og lenkene på iPhonen er bare testet i koden (CSS-regelen), og brukeren meldte ikke noe om dem.

**Testhindring under iPhone-testen: DisallowedHost.** Brukeren meldte i chatten at iPhonen fikk Djangos feil `DisallowedHost` for `172.20.10.x:8000`. Feilen betyr at serveren nådde Macen over lokalnettet, men at adressen ikke sto i `ALLOWED_HOSTS`. Claude undersøkte oppsettet og fant dette:
- `src/prognose/settings.py` setter `ALLOWED_HOSTS` med `env.allowed_hosts(PROGNOSE_LAN_HOST)` (AD-13, NFR-6). Uten variabelen er listen bare `127.0.0.1` og `localhost`. Variabelen kan stå i terminalen eller i `.env`, og den må være satt når serveren starter.
- Med variabelen godtar `src/prognose/env.py` bare én IPv4-adresse i et privat nettverk (10.0.0.0/8, 172.16.0.0/12 eller 192.168.0.0/16) og legger den til listen. Alt annet, for eksempel `*` eller en offentlig adresse, avvises med en feilmelding. `172.20.10.x` ligger i 172.16.0.0/12, så den godtas. Dette er samme mekanisme som README beskriver under «Test på en ekte telefon over lokalnettet».
- Claude kontrollerte at innstillingene lastes med `PROGNOSE_LAN_HOST=172.20.10.x` og gir `['127.0.0.1', 'localhost', '172.20.10.x']` med `DEBUG` av. Claude startet ikke serveren og testet ikke på telefonen.

**Midlertidig løsning uten kodeendring.** Stopp serveren som kjører, og start den på nytt med variabelen satt for den ene kommandoen:

`PROGNOSE_LAN_HOST=172.20.10.x uv run python src/manage.py runserver --insecure 0.0.0.0:8000`, der `172.20.10.x` er Macens adresse (adressen er maskert i loggen)

Deretter åpner iPhonen `http://172.20.10.x:8000/`. Variabelen gjelder bare for denne kommandoen og blir ikke lagret i noen fil. Adressen kan endre seg når Macen kobler til nettverket på nytt, og da må kommandoen bruke den nye adressen (`ifconfig | grep "inet "` viser den). Stopp serveren med Ctrl+C etter testen. Appen bruker vanlig HTTP, så testen bør gjøres på et nettverk brukeren stoler på, med bare de offentlige testpassordene. Ingen kode, innstilling eller `.env`-fil er endret, og `ALLOWED_HOSTS` er ikke utvidet.

**Utfall.** Brukeren meldte etterpå at iPhone-testen ble gjennomført med `PROGNOSE_LAN_HOST` satt og at serveren er stoppet (se resultatet over). Claude vet ikke hvilken adresse eller kommando brukeren endte med, bare det brukeren meldte. README beskriver allerede stegene, men nevner ikke `DisallowedHost`-feilen, så en som starter uten variabelen får den uten å se hvorfor. Claude har ikke endret README, siden det ville være en dokumentasjonsendring som ikke er bestilt.

## 2026-11-27 – Feil i KI-generert kode og tekst fra byggingen av story 2.7 (DR-9)

**Hvordan det ble funnet.** Av testene, Ruff, mutasjonstestene og målingene i Chrome under byggingen av story 2.7 på grenen `story/2-7-show-what-to-order-and-whether-to-trust-it-on-the-product-screen` (baseline `0116aaf`). Claude bygde lasteren, produktsiden, tekstene og testene inline, uten subagent.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Feltet `products` på lasterens resultat ble flagget av skanningen som sier at ingenting utenfor `queries.py` bruker en relatert manager (navnet står i `MANAGER_NAMES`) | `test_no_view_or_form_uses_a_model_manager_for_company_data` | Feltet heter `product_list` | `a6a69e6` |
| Testhjelperen regnet uker som `siste uke − antall + posisjon`, som gir negative ukenummer for 104 uker | `uv run pytest` (`IntegrityError` på kontrollen av ISO-uka) | Ukene regnes med `date.fromisocalendar` og `timedelta` | `a6a69e6` |
| Testen av en visningsfunksjon forventet `TypeError` for `NaN`, men avrundingen gir `ValueError` | `uv run pytest` | Forventningen følger avrundingen (`TypeError` for tekst og bool, `ValueError` for `NaN`) | `a6a69e6` |
| 404-testen brukte teksten «Siden finnes ikke.» som nøkkel i meldingskatalogen, men raden heter «Not found» | `uv run pytest` | Nøkkelen er «Not found» | `a6a69e6` |
| Beslutningsteksten sto under tallet 11 i stedet for ved siden av, som UX-DR22 sier | skjermbilde i Chrome | `flex: 1 1 14rem` på etiketten | `a6a69e6` |
| Fire mutasjoner overlevde: raden for gamle data som mønster, formen på raden for for lite data, formene på tillitsmerkene og innstillingsraden uten bedriftsfilter. Én traff ikke, fordi uttrykket står to ganger i `queries.py`, og én er en ekvivalent mutant (hoppelenken først inne i toppfeltet er fortsatt det første fokuserbare elementet) | mutasjonsskriptet | `test_each_warning_has_the_kind_and_shape_of_the_design`, `test_the_rows_draw_their_shapes`, `test_the_trust_label_draws_its_shape_beside_the_word`, `test_a_company_gets_its_own_settings_and_never_another_companys` og `test_the_sales_week_and_settings_queries_return_only_the_given_companys_rows`; mønsteret ble gjort entydig | `a6a69e6` |

**Mutasjoner.** Koden ble brutt på 50 steder før reviewen og satt tilbake, og filene ble sammenlignet med hash før og etter: rekkefølgen og slaget på varselradene, formene, nullen i blått, manglende verdi som 0 og med bindestrek, null behandlet som uten prognose, feil uke i teksten og uten året, hver av de seks innstillingene som ikke leses, feil standard, en spørring inne i løkka, produkt uten uker, uker i feil rekkefølge, hvert av bedriftsfiltrene i `queries.py`, hoppelenken med feil mål, regionene og `h1`, `aria-current`, `never_cache`, bare GET, og fem CSS-regler for kolonnene, fargen på nullen og hoppelenken. Alle ble fanget etter rettingene, unntatt den ekvivalente mutanten. Skriptet kjørte med bytekode av og tømt `__pycache__` før hver mutasjon.

## 2026-11-27 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 2.7 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige, skrivebeskyttede KI-granskere gikk gjennom arbeidstreet til story 2.7 mot `0116aaf`, før noe var committet: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Spesifikasjonen gikk bare til Edge Case Hunter og Acceptance Auditor. De ga 29 funn (Blind Hunter 11, Edge Case Hunter 11, Acceptance Auditor 7, og Verification Gap fant ingen hull), i 21 grupper.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Toppfeltet leste siste uke på nytt etter at lasteren hadde lest den (en spørring for mye), og testen låste antallet til 7 | BH-3, EC-6, AA-3, EC-8 | `header_context` tar uka fra lasteren, og testen krever like mange spørringer for 3 og 50 produkter og høyst 6 (målt: 6) | `a6a69e6` |
| «Produktoversikt» var ikke merket som gjeldende side på produktsiden, som mockupens skjerm 2 gjør | AA-4 | Produktsiden gir `products`, og en test sjekker merket og uka | `a6a69e6` |
| Listen og produktet hadde begge `tabindex="0"`, så to stopp uten noe å rulle opp til 900 px | BH-6, EC-7, AA-6 | Listen mistet den (den ruller gjennom lenkene), og produktet beholder den som mål for hoppelenken | `a6a69e6` |
| Byggeøkta byttet ut alle forekomstene av en import, også en prøvekilde i skanningstesten for AD-7, så testen sjekket noe annet enn før | BH-11 | Prøvekilden er `from web.models import Product as P` igjen | `a6a69e6` |
| Byggeøkta merket dokumentoppgaven i spesifikasjonen som gjort før dokumentene var skrevet | AA-1 | Avkrysningen er åpen til dokumentene er ført | rettet før første commit, så feilen står ikke i historikken |

**Utsatt.** Én gruppe (EC-1): en innstillingsrad utenfor FR-20-områdene gir 500 på alle produktsider i bedriften. Ingenting i appen skriver en slik rad ennå, og story 3.1 bygger skjemaet som stopper den (`deferred-work.md`).

**Avvist.** 14 grupper, blant dem: at hver side regner alle produktene og oversikten (AD-2 og beslutning 3 krever det), `StopIteration` fra oppslaget (resultatene og listen bygges av de samme produktene), at tillitsmerket står to ganger (UX-DR20 har det to steder), kontrasten som bare er sjekket etter tokennavn (parene er DESIGN.mds målte), pikselverdier uten token (DESIGN.md har ingen, og stilarket har dem fra før), en varenummer som ikke kan snus (`load_seed` krever 5 sifre), og en produktuke eldre enn bedriftens siste (AD-8).

**Merknad om prosessen.** Granskerne leste og rapporterte bare. Claude sammenlignet hashene av alle sporede og usporede filer før og etter reviewen, og de var identiske. Mutasjonene på rettingene (54 i alt etter reviewen, med de fire nye for toppfeltet og tabulatorstoppet) ble kjørt av byggeøkta, ikke av granskerne, og alle ble fanget unntatt den ekvivalente mutanten. Byggearbeidsflyten har bare tre granskerlag, så Claude startet Acceptance Auditor fra laget i `bmad-code-review` slik brukeren ba om.

**Rettelse fra eksporten.** Sesjonseksporten (`.logs/mounia-03/sessions/2-7-2026-11-27.txt`) viser to avvik fra dokumentene, og begge er rettet. (1) Midt i økta, rett etter at granskerne var ferdige, sa Claude at «fire funn er triagert og rettet». Triagelogg og sluttrapport har 29 funn i 21 grupper med 6 rettet, og 6 er tallet som gjelder. (2) Dokumentene sa at «nivået brukeren ba om» ikke var bekreftet. Brukerens prompter i story 2.7 oppgir ikke noe nivå, bare at bekreftet modellbruk skal skilles fra ønskede innstillinger, og eksporten viser ikke noe nivå, så dokumentene sier nå at ingen ønsket verdi er oppgitt. Eksporten viser også at granskerne var underagenter av typen `general-purpose`, uten at modell eller nivå ble satt, og at økta ble komprimert midt i arbeidet, slik at eksporten viser sammendraget av byggefasen og ikke alle verktøykall.

## 2026-11-27 – Produktlisten, innstillingslinjen og 2-sekundersmålet i hodeløs Chrome (Story 2.8; FR-24, NFR-6, NFR-8, UX-DR7, UX-DR15 til UX-DR18)

**Hvorfor.** Hver side en story endrer, skal sjekkes ved 320 px, 390 × 844 og 820 × 1180 (NFR-6, UX-DR7), innstillingslinjen skal brytes i stedet for å bli kuttet, og oversikten skal åpnes på under 2 sekunder med 50 produkter på 104 uker (NFR-8). Brukeren ba om at målingen gjøres på en isolert testdatabase, uten å endre de vanlige dataene.

**Oppsett.**
- Claude tegnet seks sider med Djangos testklient mot pytests egen testdatabase fylt med `load_seed` (dev-databasen ble ikke rørt): oversikten og produktene 10012, 10040 og 10025 hos Testbedrift A, og oversikten og produkt 20015 hos Testbedrift B. Sidene ble lagret som statisk HTML med appens eget stilark og målt i Chrome 120 i den gamle hodeløse modusen (`--headless=old`). En liten kontrollerende JavaScript-bit, bare i de lagrede kopiene, leste sidebredden, plasseringen av linjen, listen og produktet, og de elementene som stikker utenfor skjermbredden. Claude leste også skjermbilder av 10012 ved 1366 og av oversikten ved 390.
- NFR-8 ble målt på to måter. Med testklienten på pytests testdatabase: en bedrift med 50 produkter på 104 uker (noen med utsolgte uker), 12 forespørsler til oversikten og til en produktside, med spørringene talt. Over HTTP: en egen database `prognose_nfr8` ved siden av den vanlige i samme Docker-database, med `migrate` og samme 50 produkter, utviklingsserveren på port 8765 og `curl` med innlogging, 8 forespørsler til hver side. Claude telte radene i den vanlige databasen før og etter (2 bedrifter, 62 produkter og 5 016 uker begge ganger), og slettet `prognose_nfr8` etterpå.
- Dette er en test i en nettlesermotor, ikke i Safari og ikke på en ekte telefon, og NFR-8-tallene er Claudes egne. Håndsjekken på brukerens maskin og Safari-testene hører brukeren til (se under).

**Resultat i hodeløs Chrome.** 8 størrelser × 6 sider = 48 målinger, ingen med sidelengs rulling og ingen med et element som stikker utenfor skjermbredden.

| Størrelse | Oppsett | Det som ble målt |
|---|---|---|
| 1366 × 640 | to kolonner (392 px liste), innstillingslinjen på én linje (38 px) | tillitspanelene slutter ved 405 px (10012), 403 (10025), 381 (10040) og 469 (20015) av 640, så mengden, merket og radene er synlige uten rulling også med linjen; oversikten er en kolonne på 640 px |
| 1180 × 820 og 901 × 900 | to kolonner (340 px liste); linjen 38 px og 62 px | ingen sidelengs rulling |
| 900 × 900, 820 × 1180 | én kolonne: produktet, så listen; linjen 62 og 63 px | listen følger produktet og har ingen egen rulleramme; oversikten er én kolonne |
| 390 × 844, 360 × 800 og 320 × 640 | én kolonne; linjen brytes til 112 px (390) og 162 px (360 og 320) | linjen er ikke kuttet, ingen sidelengs rulling, og ingen element stikker utenfor skjermbredden |

**NFR-8.**
- Med 50 produkter på 104 uker bruker oversikten og en produktside 6 spørringer (innloggingens 2 og lasterens 4), som med 3 produkter.
- Testklienten brukte en median på 26 ms for begge sidene (høyest 48 ms, 12 forespørsler hver), og siden er 26 og 27 kB.
- Over HTTP mot utviklingsserveren brukte oversikten 32 til 43 ms og produktsiden 32 til 34 ms (8 forespørsler hver). Det er tid for serveren og lasteren, ikke for tegningen i nettleseren.
- Det er langt under målet på 2 sekunder. Akseptkriteriet krever en håndsjekk på en vanlig laptop, og den er brukerens.

**Det som ikke er sjekket i hodeløs Chrome.** Rekkefølgen med Tab (toppfeltet, innstillingslinjen, listen, produktet), fokusringen på kort og rader, tastaturrulling og berøringsmål er bare testet i koden (HTML-rekkefølgen og CSS-reglene).

**Brukerens tester 27. november 2026: bestått for alle tre obligatoriske kontroller i story 2.8, med de manglene som står under «Ikke bekreftet».** Resultatet står her slik brukeren meldte det i chatten. Claude kjørte ikke Safari og ikke telefonen selv.
- **Safari i responsiv visning (ikke en ekte enhet), 1366 × 768, 820 × 1180, 390 × 844 og 320 × 844, med Testbedrift A og B:** gruppering, produktkort, kompakte rader, tillitsmerker, innstillingslinjens linjebryting og plassering av produktlisten er kontrollert uten synlig sidelengs rulling.
- **Ekte iPhone 13, Testbedrift A:** produktkortene for 10012 og 10040 og den kompakte raden for Malertape 25 mm åpnet riktig produktside ved trykk på kortflaten.
- **NFR-8, isolert testdatabase med 50 produkter × 104 uker:** Safari viste 123 ms for `/produkter/` og 142 ms totalt. Testserveren er stoppet, og `prognose_nfr8` er slettet. Den vanlige databasen er uendret.
- **Claudes kontroll etter meldingen (bare lesing):** databasene på serveren er `postgres` og `prognose`, `prognose` har 2 bedrifter, 62 produkter og 5 016 uker (som før), ingen `runserver` kjører, og arbeidstreet har de samme 28 endrede og nye filene som før testene.
- **Til sammenligning** med Claudes egne målinger over (serveren og lasteren, 26 ms med testklienten og 32 til 43 ms over HTTP): brukerens 123 og 142 ms er målt i Safari og omfatter nettleseren. Begge er langt under målet på 2 sekunder. Hvilken Safari-måling tallene kommer fra (for eksempel fanen Nettverk), er ikke oppgitt.

**Ikke bekreftet, og derfor ikke ført som bestått.**
- Safari-versjon, macOS-versjon og iOS-versjon: brukeren har ikke oppgitt dem.
- Hvilke produkter og hvilke sider (oversikten og/eller en produktside) som ble åpnet i Safari: brukeren meldte «Testbedrift A og B» og de fire størrelsene, men ikke produktnumrene.
- Høyden ved 320 px: brukeren testet 320 × 844, mens målingene i hodeløs Chrome er 320 × 640. Akseptkriteriet sier bare «320 px».
- Testbedrift B på iPhonen: ikke meldt.
- Tab-rekkefølgen (toppfeltet, innstillingslinjen, listen, produktet), fokusringen på kort og rader og tastaturrulling: ikke meldt, og bare testet i koden.
- Berøringsmålene er bare bekreftet ved at tre flater (to kort og én rad) åpnet riktig side på iPhonen. Brukeren meldte ikke at hele flaten er trykkbar for alle kort og rader.

## 2026-11-27 – Feil i KI-generert kode og tekst fra byggingen av story 2.8 (DR-9)

**Hvordan det ble funnet.** Av testene, Ruff, mutasjonstestene og målingene i Chrome under byggingen av story 2.8 på grenen `story/2-8-list-the-products-in-r-12-order` (baseline `aa9a900`). Claude bygde inline, uten subagent.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Stilarket hadde en linjehøyde som tall (`1.3`) og en `box-shadow` på den valgte raden, og begge er forbudt av designtestene (alt skal være tokens, og utseendet er flatt uten skygge) | `test_rules_take_colors_fonts_and_radii_only_from_the_tokens` og `test_look_is_flat_without_motion_letter_spacing_or_uppercase` | Linjehøyden er et token, og den valgte raden har en 2 px blå kant med en pikselmindre padding | `371715e` |
| Rader med runde hjørner fikk `border-radius` med fire verdier, som testen om tokens avviser | samme test | Hjørnene settes hver for seg med `var(--radius-lg)` | `371715e` |
| Mengden i kortet fikk klassen `quantity-ink`, som kolliderte med regexen til beslutningspanelet (`quantity([^"]*)`) og ga feil mengde på produktsiden | `test_a_product_with_an_order_shows_the_decision_and_the_trust` og flere | Klassen heter `qty-ink` | `371715e` |
| To av testene Claude skrev, hadde påstander som ikke kunne feile: en `or` som gjorde listesammenligningen tom, og en sjekk av `confidence_label == "high"` (verdiene er «høy», «middels» og «lav») | Claudes egen gjennomgang før reviewen | Sammenligningen er skrevet om, og den tilfeldige sjekken er fjernet | `371715e` |
| De gamle testene leste listen som `<td>`-celler, og regexen for lenkene fant ingenting i det nye markupet | `uv run pytest` | Testene leser kort og rader (`a.pcard`, `a.prow`) | `371715e` |
| Første mutasjonskjøring etter reviewen ble startet med en ny test som allerede feilet, så hver mutasjon ville ha vist «fanget» uten å være det. `SIGINT` stoppet ikke løkka | Claude så at testen feilet og at kjøringen gikk videre | Kjøringen ble stoppet med `SIGTERM`, filen som var mutert ble gjenopprettet for hånd, hele testpakken var grønn før kjøringen ble gjentatt fra rent utgangspunkt | `371715e` |
| Claude hadde antatt at `timeout` fantes i terminalen, og de første Chrome-kjøringene ga ingen målinger | tom utdata | Chrome kjøres uten `timeout` (macOS har ikke kommandoen) | `371715e` |

**Mutasjoner.** Koden ble brutt på 41 steder før reviewen og satt tilbake, og alle ble fanget: gruppene og rekkefølgen, kort og rader byttet om, tom gruppe vist, valgt-markeringen borte, hele årsaken på kortet, enhetene ikke summert, innstillingene i lasteren byttet med standardene, og en spørring inne i løkka, entall og flertall, overskriftene, lastekommandoen, hver av de fire innstillingstekstene, `aria-current`, den stiplede klassen, dekningen og mengden uten filter, og tre CSS-regler (stiplet kant, linjen uten brytning og valgt kort over stiplet kant). Filene ble sammenlignet med hash før og etter.

## 2026-11-27 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 2.8 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige, skrivebeskyttede KI-granskere gikk gjennom arbeidstreet til story 2.8 mot `aa9a900`, før noe var committet: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor, som underagenter av typen `general-purpose` med `model: "sonnet"` (et alias, ikke bekreftet som 5.5). De ga 30 funn (Blind Hunter 12, Edge Case Hunter 11, Acceptance Auditor 5, og Verification Gap fant ingen hull og to andre funn), i 23 grupper: 5 rettet, 1 avgjort av brukeren, 1 utsatt og 16 avvist.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Kortet uten prognose viste FR-8-årsaken to ganger, i rødt i stedet for prognosen og i en annen ordlyd etter merket. Akseptkriteriet sier ordrett «årsaken» for alle merker unntatt «høy», mens mockupen og spec-matrisen viser bare merket «Lav» | AA-3 | Brukeren valgte alternativ A (mockupen): `card_reason` gir ingen årsak uten prognose, og testene og spesifikasjonen er endret. Tillitspanelet på produktsiden beholder hele årsaken | `371715e` |
| Testen av raden sjekket `"quantity" not in inner`, som aldri kan feile | BH-3 | Testen sjekker at mengden er `0` uten `qty-ink` | `371715e` |
| Verdiene i innstillingslinjen sto som tilstøtende `<b>` uten mellomrom, så teksten løp sammen for verktøy som leser teksten | BH-8, EC-4 | Et linjeskift mellom verdiene, og en test som leser teksten uten tagger | `371715e` |
| Produktsiden ga malen `selected`, som ikke lenger leses | BH-10 | Feltet er fjernet | `371715e` |
| Docstringen sa 21 produkter, men testen sjekker de 26 uten varsel; to kommentarer var upresise | EC-8, AA-4, BH-12 | Teksten sier 26, og kommentarene er rettet | `371715e` |
| Claudes første retting av EC-5 la et mellomrom mellom merket og årsaken, men malen for merket slutter allerede med linjeskift, så mutasjonen ble en ekvivalent mutant | mutasjonen «merket og årsaken limt sammen» overlevde | Mellomrommet er fjernet igjen, og testen og en omskrevet mutasjon mot malen for merket sikrer linjeskiftet | `371715e` |
| Prompten til Acceptance Auditor hadde en plassholder i stedet for stien til diffen | Claude så det rett etter oppstarten | En melding til den samme agenten ga riktig sti før den rapporterte, og rapporten stemmer med diffen | ikke relevant (ingen filendring) |

**Utsatt.** Én gruppe (BH-1): teksten for en bedrift uten produkter peker på `load_seed`, som stopper på en database som ikke er tom. Meldingskatalogen og kriteriet låser setningen, og ingenting i appen lager en slik bedrift ennå (`deferred-work.md`).

**Avvist.** 16 grupper, blant dem: at den uavhengige kontrollen av seed-dataene er erstattet av en mot kjernen (restpunktet fra story 1.6 ba om det, og mønstertabellen kontrollerer dataformene fortsatt), piksel- og paddingverdier uten token (DESIGN.md har ingen, som i story 2.7), at hele kortet er én lenke (UX-DR17 krever det), at første gruppe har 24 px topp på produktsiden (som mockupen), en innstillingsrad med ukjent metode (kjernen stopper allerede, og story 3.1 validerer raden), at mengden i kortet er i blekk for 0 (et kort har bare mengder over 0 eller «–»), og at dokumentene ikke var skrevet (de følger reviewen).

**Merknad om prosessen.** Granskerne leste og rapporterte bare. Claude sammenlignet hashen av alle endrede og nye filer før og etter reviewen, og den var identisk. Blind Hunter og Verification Gap så aldri spesifikasjonen. Mutasjonene etter rettingene: 45 i siste kjøring, 43 fanget, én som ikke lenger passet koden og én ekvivalent mutant, og begge ble skrevet om mot den endrede koden og fanget.

**Rettelse av en eldre feil.** Statustabellen nevnte testen `test_the_products_with_the_same_cover_are_sorted_by_the_product_number` for FR-24 fra story 2.6, men testen heter `test_the_products_with_the_same_cover_are_sorted_by_product_number`. Navnet er rettet da raden ble oppdatert.

**Rettelse fra eksporten.** Sesjonseksporten (`.logs/mounia-03/sessions/2-8-2026-11-27.txt`) viser fem avvik mellom det som ble sagt i chatten og det som står i dokumentene. Dokumentene er riktige, og avvikene er ført her. (1) Mens mutasjonskjøringen pågikk, sa Claude «8 av 42 var fanget», men settet hadde 41 mutasjoner, som dokumentene sier. (2) Etter reviewen sa Claude at «seks ting» var rettet og listet sju endringer, men triagen har 5 rettede grupper, og én av endringene (mellomrommet mellom merket og årsaken, EC-5) ble senere tatt tilbake fordi malen for merket allerede slutter med linjeskift. (3) Claude sa at granskerne ble startet som «blokkerende kall», men eksporten viser «4 background agents launched»: verktøyet startet dem i bakgrunnen, og Claude ventet på meldingene deres før noe ble triagert, mens arbeidsflyten ber om synkrone kall. Resultatet er det samme, og dokumentene sier bare at de ble startet samtidig. (4) Toppteksten i eksporten viser «Sonnet 5.5», som bekrefter modellen, og ingen nivå; nivået «High» fra prompten er fortsatt ønsket og ikke bekreftet. (5) Økta ble komprimert omtrent ti ganger (markert «· summary»), og verktøykallene vises sammenslåtte, så eksporten har ikke alle verktøykall, for eksempel promptene til granskerne. Rapportene fra alle fire granskerne står derimot fullt ut i eksporten (Blind Hunter 12 funn, Edge Case Hunter 11, Verification Gap ingen hull og to andre funn, og Acceptance Auditor 5, i alt 30), og tallene stemmer med triage-loggen i spesifikasjonen og kommentaren på PR #47.

## 2026-11-28 – Arbeidsarket «Slik er tallene regnet ut» i hodeløs Chrome (Story 2.9; FR-7, FR-10, FR-12, FR-35, NFR-6, UX-DR7, UX-DR28 til UX-DR30)

**Hvorfor.** Hver side en story endrer, skal sjekkes ved 320 px, 390 × 844 og 820 × 1180 (NFR-6, UX-DR7). Arbeidsarket har tabeller som er bredere enn panelet, og utregningslinjer som skal brytes mellom ledd og aldri inne i et tall.

**Oppsett.** Claude tegnet seks sider med Djangos testklient mot pytests egen testdatabase fylt med `load_seed` (dev-databasen ble ikke rørt): Strøsand 25 kg (10012), 10040 uten prognose og produkt 10025 (E8) hos Testbedrift A, og 20002 (E7) og 20005 (E15) hos Testbedrift B, og i tillegg 10012 med eksponentiell glatting og «uvanlige uker holdt utenfor» (innstillingene ble satt på testdatabasen, fordi appen ikke kan endre dem før Epic 3). Sidene ble lagret som statisk HTML med appens eget stilark og målt i Chrome 120 i den gamle hodeløse modusen (`--headless=old`). Et lite skript som bare ligger i arbeidsmappen for midlertidige filer, målte `scrollWidth`, hvert element utenfor rullerammene, rullerammenes bredde og høyden på utregningslinjene.

**Resultat.** 6 sider × 6 størrelser = 36 målinger (1366 × 640, 1180 × 820, 901 × 900, 820 × 1180, 390 × 844 og 320 × 640). Ingen side rullet sidelengs (`scrollWidth` lik skjermbredden), og ingen element utenfor en rulleramme stakk ut.

| Størrelse | Det som ble målt |
|---|---|
| 1366, 1180 og 820 | Begge tabellene passer i panelet (rammer på 884, 750 og 746 px); utregningslinjene er 36 og 80 px høye |
| 901 | Salgstabellen for 10012 (705 px) ruller i sin ramme på 471 px |
| 390 | Salgstabellen (inntil 705 px) og scenariotabellen (418 px) ruller i rammer på 316 px; linjene brytes (57 til 121 px) |
| 320 | Rammene er 246 px, tabellene ruller i dem, og linjene brytes (77 til 141 px); arbeidsarket er 1 094 til 1 139 px høyt for produktene med prognose og 209 px for 10040 |
| ES med uvanlige uker utenfor, 1366 | Salgstabellen er 962 px (merket «uvanlig, holdt utenfor» er bredt) i en ramme på 884 px og ruller; tabellen med nivåer ruller i en egen ramme med høyde høyst 18 rem |

**Det som ikke er sjekket i hodeløs Chrome.** Safari, en ekte telefon, Tab-rekkefølgen og fokusringen på rullerammene (bare testet i koden: rolle, `tabindex` og navn), og at et tall aldri brytes midt i (CSS-en bruker vanlig brytning og tallene har ingen mellomrom, men det er ikke målt linje for linje).

**Brukerens tester 28. november 2026: gjennomført for de fem planlagte produktene, med de manglene som står under «Ikke bekreftet».** Resultatet står her slik brukeren meldte det i chatten. Claude kjørte ikke Safari og ikke telefonen selv, og har ikke sett skjermbildene.
- **Safari på Mac, Testbedrift A, produkt 10012 (Strøsand 25 kg):** kontrollert ved 1366 × 768, 820 × 1180, 390 × 844 og 320 × 844. Salgshistorikk, statusmerker, formelen (16 + 12 + 15) / 3 = 14,3, scenarioene og bestillingsmengden 11 stemmer. Tabellens egen vannrette rulling er kontrollert.
- **Produkt 10025:** de uvanlige ukene 43 og 44 brukes; prognose 41,0 og bestillingsmengde 0, med riktig forklaring om lageret.
- **Produkt 10040:** bare salgshistorikken for uke 44 og 45, ingen prognose.
- **Testbedrift B, produkt 20005:** nytt nivå, uvanlig uke 43, prognose 70,3 og bestillingsmengde 78.
- **Produkt 20002:** de utsolgte ukene 41 og 42 holdes utenfor; prognose 22,0 og bestillingsmengde 25.
- **Ekte iPhone 13, iOS 27.0.1 (som brukeren oppga):** alle fem produktene er åpnet og kontrollert med skjermbilder. Beregningene, forklaringene og statusmerkene stemmer med Safari. For 10012 er vannrett rulling i salgstabellen bekreftet uten at hele siden flytter seg. Ingen synlige layoutfeil i områdene som ble kontrollert.
- **Versjoner, lest av Claude fra Mac-en etter testene:** macOS 15.6.1 (build 24G90) og Safari 18.6 (build 20621.3.11.11.3), lest fra den installerte appen (`sw_vers` og `Info.plist` i `Safari.app`). Brukeren oppga ikke Safari-versjonen, så den er installert versjon og ikke bevist som den som kjørte testene. iOS-versjonen er brukerens egen opplysning, og Claude kan ikke kontrollere den. Safari-versjonen på iPhonen er ikke oppgitt.
- **Det automatiske og det manuelle er holdt fra hverandre.** Regnearket sammenlignes av testene (`tests/test_worksheet.py` og `tests/test_product_screen.py`) for E1 til E4, E5, E6, E21 og E23 (linjer, scenarioer og bestillinger), E2 og E17 (nivåene), E1, E2 og E20 (den viste grunnprognosen på linjen, de tre tilfellene som har en i regnearket) og grunnprognosen og bestillingsmengden til de 11 regeltestproduktene (E1, E7 til E10, E15, E16, E18 a og b og E19 og Strøsand 25 kg), og statusraden til Strøsand 25 kg sammenlignes med mockupen. Brukerens kontroll er en visuell kontroll av de fem produktene i Safari og på telefonen, og er ikke ført som en fullstendig sammenligning av hvert tall på hver side med regnearket.

**Ikke bekreftet, og derfor ikke ført som bestått.**
- Hvilken Safari-visning som ble brukt (et vanlig vindu eller responsiv visning); i story 2.8 var det responsiv visning, og her er det ikke oppgitt.
- Bredder utenom 1366 × 768, 820 × 1180, 390 × 844 og 320 × 844 er bare meldt for produkt 10012; for de fire andre produktene er ikke bredden i Safari oppgitt.
- Scenariotabellens egen rulling ved 390 og 320 px, og rullingen av tabellene på telefonen utenom salgstabellen til 10012: ikke meldt.
- Tab-rekkefølgen og fokusringen på rullerammene (tastaturet): ikke meldt, og bare testet i koden (rolle, `tabindex` og navn).
- Skjermbildene fra iPhonen er ikke lagt ved dokumentene og ikke sett av Claude.
- Eksponentiell glatting, merket «uvanlig, holdt utenfor», tabellen med nivåer og lange lister over utelatte uker: kan ikke prøves i appen før Epic 3 og er bare sjekket av de automatiske testene og i hodeløs Chrome.
- At tall aldri brytes midt i på en linje: ikke meldt, og bare dekket av CSS-regelen og de automatiske målingene.

## 2026-11-28 – Feil i KI-generert kode og tekst fra byggingen av story 2.9 (DR-9)

**Hvordan det ble funnet.** Av testene, Ruff, mutasjonstestene og målingene i Chrome under byggingen av story 2.9 på grenen `story/2-9-show-how-the-forecast-and-the-order-quantity-were-calculated` (baseline `9aec086`). Claude bygde inline, uten subagent.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Stilarket hadde `font-weight: 700` og `400` som tall, som designtestene avviser (alt skal være tokens) | `test_rules_take_colors_fonts_and_radii_only_from_the_tokens` | `var(--font-subsection-title-weight)` og `var(--font-body-weight)` | `019114c` |
| Testhjelperen samlet mellomrom med `str.split()`, som gjør et hardt mellomrom (U+00A0) til et vanlig, så «10 %» ikke kunne kontrolleres | tester som feilet på «10 %» | `squash()` beholder det harde mellomrommet, og testene som sammenligner med mockupen bruker bevisst vanlig normalisering | `019114c` |
| To forventede verdier i testene var regnet feil av Claude: uke 52 i stedet for uke 53 i 2026 (2026 har 53 ISO-uker), og feil uker brukt i en historikk på 20 uker | de to testene | forventningene er rettet, ikke koden | `019114c` |
| Claude gjettet produktnummeret til E15 (20009, som er E19) i en sidetest | testen som ikke fant «nytt nivå» | 20005, hentet fra `RULE_PRODUCTS` | `019114c` |
| Testen av mockupens arbeidsark hadde en `or` som gjorde sammenligningen av statusraden tom (som i story 2.8) | Claudes egen gjennomgang | sammenligningen er skrevet om til lik (hele tabellen, celle for celle, mot mockupen) | `019114c` |
| Testen av overskriftene leste også gruppeoverskriftene i produktlisten, så den feilet på `h3` | testen | `Screen` leser bare arbeidsarket | `019114c` |
| Claude skrev en gren for eksponentiell glatting med én beregningsuke og et entall «1 uke», selv om R-10 gjør begge umulige (de tre første gyldige ukene sjekkes aldri) | Claudes egen gjennomgang, og senere Acceptance Auditor (AA-1) | grenene er fjernet, en kommentar forklarer hvorfor, og brukeren valgte alternativ A 28. november 2026, så matriseraden og entallet er tatt ut av spesifikasjonen | `019114c` |
| Tidspunktet `last_updated: 11-28-2026 13:05` i `sprint-status.yaml` (satt da story 2.9 gikk til `review`) var ikke lest fra klokka: eksporten viser at runden var ferdig 11:25, så tidspunktet lå nesten to timer fram i tid. Det er samme type feil som i en tidligere story (et tidspunkt Claude hadde funnet på) | Claudes egen kontroll da `sprint-status.yaml` skulle settes til `done` | Tidspunktet er rettet til det som klokka viste da filen ble endret (`12:41`), og i tillegg står alle senere tidspunkter i dokumentene lest fra `date` | den siste dokumentasjons-PR-en |
| `sed -i` uten tom streng feilet på macOS da Claude satte statusene, og kjeden stoppet uten å endre filen | meldingen fra `sed` | kommandoen ble kjørt på nytt med `-i ''` | ikke relevant (ingen filendring) |
| Tre eksisterende tester måtte endres av gode grunner: panelets overskrift, de to nye tabulatorstoppene for rullerammene, og testen av at utsolgte ukers salg aldri brukes (resultatet har nå `sales`, som viser dem) | `uv run pytest` | testene sier nå hva som er nytt, og sammenligner resten av resultatet | `019114c` |

**Mutasjoner før reviewen.** 21 steder i koden ble brutt og satt tilbake, og alle ble fanget: en utsolgt uke regnet som brukt, siste oppdatering på feil nivå, marginlinjen med scenarioprosenten, «(lageret dekker behovet)» uten vilkår, årsregelen borte, et tall rundet utenfor `display.py`, «uvanlig» og «uvanlig, holdt utenfor» med samme merke, glidende gjennomsnitt som bruker alle beregningsukene, utsolgte og uvanlige uker byttet i listen, normalraden uten uthevet, optimistisk og pessimistisk byttet, uvanlige uker som alltid holdt utenfor, «Merknad:» borte, første uke i et nytt år uten år, nivåtabellen med salg i stedet for nivå, salgstabellen én uke for kort, rullerammen uten tabulatorstopp, formen i merket borte, avrundingsnotatet borte i bestillingsboksen, selskapsfilteret borte, og en spørring i produktløkka. Filene ble sammenlignet med hash før og etter og var identiske.

## 2026-11-28 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 2.9 (DR-9)

**Hvordan det ble funnet.** Fire uavhengige, skrivebeskyttede KI-granskere gikk gjennom arbeidstreet til story 2.9 mot `9aec086`, før noe var committet: Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor, som underagenter av typen `general-purpose` med `model: "sonnet"` (et alias, ikke bekreftet som 5.5). De ga 37 funn i 22 grupper (Blind Hunter 13, Edge Case Hunter 13, Verification Gap 2 hull og 2 andre funn, Acceptance Auditor 7). Resultatet: 8 grupper rettet, 1 avgjort av brukeren (AA-1, alternativ A), ingen utsatt og 13 avvist (se «Review Triage Log» i spesifikasjonen).

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Setningen under salgstabellen forklarte «brukt» ut fra alle ukene som er brukt, også når ingen av dem står i tabellen (de siste ukene er utsolgte), og ingen test hadde en flagget uke før de viste 12 ukene | BH-1, VG-1, AA-2, EC-1, EC-13 | «Brukt» står bare når en brukt uke er i tabellen, og testene dekker en utsolgt uke før de viste ukene og ingen brukt uke i tabellen | `019114c` |
| Uten prognose sa setningen at uvanlige uker er «tatt med» og at nytt nivå er «alltid tatt med i beregningen», om en utregning som ikke finnes | EC-2, AA-3 | Uten prognose nevnes ikke utregningen; katalogen og to tester er oppdatert | `019114c` |
| `week_list([])` ga «uke » uten tall | BH-6, EC-7 | `ValueError`, med en test | `019114c` |
| Docstringen til `used_weeks` sa «None», men koden gir `()`, og `shown` ble regnet ut før den tidlige returen | BH-7, EC-6 | docstringen er rettet og `shown` er flyttet | `019114c` |
| Tre nye rader med fire celler sto i komponenttabellen (tre celler) i `EXPERIENCE.md`, ikke i meldingskatalogen | BH-2 | radene er flyttet til meldingskatalogen, og én heter «Weeks left out (text)» fordi det finnes en rad med navnet i visningsreglene | `019114c` |
| Katalogen sa «at least one left out», men koden krever en uvanlig uke | BH-4 | «at least one unusual week left out» | `019114c` |
| En testbeskrivelse nevnte uke 38 og 39 mens testen sjekker 42 og 43, og en test sto både i `test_forecast.py` og i `test_worksheet.py` | BH-11 | beskrivelsen er rettet og dubletten fjernet | `019114c` |
| Tabellen med nivåer og rammen på siden var ikke testet med en lang historikk, og testen av rammene kjørte bare på en side med glidende gjennomsnitt | VG-2 | tester for årsregelen i tabellen, for eksponentiell glatting med uvanlige uker utenfor, og for rammens rolle, tabulatorstopp og navn på en side med eksponentiell glatting | `019114c` |
| Prompten til Verification Gap hadde en skrivefeil i stien til diffen (en skråstrek i stedet for en bindestrek) | Claude så det rett etter oppstarten | En melding til den samme agenten ga riktig sti før den rapporterte, og rapporten stemmer med diffen | ikke relevant (ingen filendring) |

**Avgjort av brukeren (28. november 2026): alternativ A.** AA-1 og tre like funn (EC-3, EC-4, EC-11): matriseraden «One calculation week» (en «startnivå»-linje) og entallet «1 uke» har ingen kode, fordi R-10 gjør tilfellene umulige (minst tre beregningsuker, og minst to med glidende gjennomsnitt). Brukeren valgte å la det være: ingen død kode, en kommentar i `_formula` som nevner R-10, og raden og entallet er tatt ut av den frosne delen av spesifikasjonen og ført i Spec Change Log. Begrunnelsen er at tilfellene ikke kan oppstå, og at en gren for dem bare kunne testes med et `ProductResult` laget for hånd, som ingen mulig inndata gir. Alternativ B (en forsvarsgren med en slik test) ble avvist. Ingen kode er endret av beslutningen.

**Utsatt.** Ingen.

**Avvist.** 13 grupper, blant dem: at en kombinasjon ikke kan forekomme (en utsolgt uke er aldri uvanlig), at listen over utelatte uker ikke har tak (kriteriet krever hver uke), at tabellen ikke har en fast første kolonne (UX-DR28 og mockupen har ingen), kontrasten i merkene (regnet ut til 5,19 til 14,33, over 4,5), at en linje kan brytes mellom «lager» og «5» (kriteriet krever bare at et tall aldri brytes), at `test_isolation.py` og `test_core_imports.py` ikke er endret (de dekker allerede siden og alle filene i `explanation/`), at dokumentene og kodehashen mangler (de føres etter reviewen), og mutanten «marginen på uke 2», som er ekvivalent så lenge ukene gjentar uke 1.

**Merknad om prosessen.** Granskerne leste og rapporterte bare. Claude sammenlignet fingeravtrykket av alle endrede og nye filer før og etter reviewen, og det var identisk. Blind Hunter og Verification Gap så aldri spesifikasjonen. Mutasjonene på rettingene: 7 i en egen kjøring, alle fanget (brukt-setning for uker utenfor tabellen, uker utenfor tabellen i setningen, påstand om utregning uten prognose, nytt nivå uten prognose, tom ukeliste tillatt, årsregelen i nivåtabellen borte, og rullerammen uten tabulatorstopp). Byggearbeidsflyten har bare tre granskerlag, så Claude startet Acceptance Auditor fra `bmad-code-review` etter brukerens ønske.

**Rettelse fra eksporten.** Sesjonseksporten (`.logs/mounia-03/sessions/2-9-2026-11-28.txt`) viser fem avvik mellom det som ble sagt i chatten eller først skrevet i dokumentene og det som er riktig. Dokumentene er rettet, og avvikene er ført her. (1) Etter mutasjonskjøringen på rettingene sa Claude «ni av ni patch-mutasjoner fanget», men kjøringen hadde 7 mutasjoner, som dokumentene sier (7 av 7). (2) Blind Hunter skrev «I found 12 findings», men listet 13, og dokumentene teller 13 (BH-1 til BH-13). (3) Verification Gap skrev «I found three gaps», men det tredje (løkka over uker før den siste perioden i nivåtabellen) er slått sammen med det andre i selve rapporten, så dokumentene har 2 hull (VG-1 og VG-2) og 2 andre funn. (4) QA-loggen sa at klokka var «rundt 12.30» da feiltidspunktet `13:05` ble skrevet, men eksporten viser at runden var ferdig 11:25, så tidspunktet lå nesten to timer fram i tid (rettet over). (5) Eksporten viser verktøykallene som korte sammendrag og ikke full utdata, så tallene fra kjøringene (1191 og 1192 tester, 21 og 7 mutasjoner, CI-kjøring nr. 94 og 95, Windows nr. 24 og `0fb5391`) er kontrollert mot det eksporten viser av dem og mot GitHub, ikke bare mot eksporten. Alle andre tall i dokumentene stemmer med eksporten: 37 funn i 22 grupper (8 rettet, 1 avgjort av brukeren, ingen utsatt, 13 avvist), de tre commitene (`019114c`, `f4485d7` og `8ffa2af`), PR #50 og CI nr. 94, Windows nr. 24 og CI nr. 95 på `main`.

**Eksporten er maskert.** Ti linjer er endret og alt annet er uendret (kontrollert mot en kopi av råeksporten): toppteksten (`~/G40-lyamouri` ble `<project-root>`), to stier til prosjektmappen (`<project-root>`), den midlertidige arbeidsmappen som eksporten har brutt over to linjer (`<scratchpad>`), og fem steder der nettverksadressen til Mac-en under iPhone-testen stod (`<lan-ip>`). Skanningen før maskering fant 2 linjer med stier til prosjektmappen, 1 med arbeidsmappen, 5 med nettverksadressen, `git@github.com` og `noreply@anthropic.com` (greit) og de to offentlige testpassordene fra README (`testbedrift-a` og `testbedrift-b`, som i eksportene fra story 2.7 og 2.8). Etter maskering er det null treff på stier, brukernavn, økt-ID-er, private IP-adresser, nøkler og e-postadresser (bortsett fra `noreply@anthropic.com` og `git@github.com`).


## 2026-11-28 – Diagrammet «Hva skjer med salget?» i hodeløs Chrome (Story 2.10; FR-15 til FR-17, FR-25, NFR-1, NFR-6, NFR-7, NFR-11, UX-DR5, UX-DR7, UX-DR26, UX-DR27)

**Hvorfor.** Hver side en story endrer, skal sjekkes ved 320 px, 390 × 844 og 820 × 1180 (NFR-6, UX-DR7). Diagrammet er bredere enn panelet for lange historier og skal ligge i en egen rulleramme, med etiketter og bildetekster som aldri blir mindre enn 12 og 13 px og tegnforklaringsikoner på 14 og 24 px.

**Oppsett.** Claude tegnet sidene med Djangos testklient mot pytests egen testdatabase fylt med `load_seed` (dev-databasen ble ikke rørt): Strøsand 25 kg (10012, 104 uker med to utsolgte uker og en uvanlig uke), 10004 (nytt nivå), 10040 og 20018 uten prognose, og 20006 (tre utsolgte uker og nytt nivå). Sidene ble lagret som statisk HTML med appens eget stilark og det ekte `app.js` lagt inn, og målt i Chrome 120 i den gamle hodeløse modusen (`--headless=old`) med et lite måleskript som bare finnes i de lagrede kopiene. Den første målingen ble gjort før granskerne, den andre etter rettingene fra reviewen.

**Resultat.** 5 sider × 4 størrelser (1366 × 640, 820 × 1180, 390 × 844 og 320 × 640) = 20 målinger, gjentatt etter reviewen med samme resultat:
- Siden rullet aldri sidelengs, heller ikke med tabellen «Tabell med alle ukene i grafen» åpnet, og ingen element utenfor en rulleramme stakk ut.
- Etikettene var 12 px og bildetekstene 13 px ved målestokk 1 (12,6 og 13,7 ved 1366 px, der et kort diagram fyller panelet), og tegnforklaringsikonene 14 × 14 og 24 × 14. Tegnforklaringen lå inne i panelet ved alle bredder.
- Diagrammet er 1498 enheter bredt for 104 uker og 840 for korte historier, og rammen åpnet ved høyre kant med det ekte `app.js` i alle 20 tilfeller (for eksempel 1252 av 1498 ved 320 px).
- Skjermbildene ved 1366 og 390 px ble sett på: markørene, broen over de utsolgte ukene, «Siste 12 uker», årstallet «1/2026», prognoseområdet med båndet og bildetekstene.

**Funn.** Den første målingen ved 1366 px viste at panelet er 884 px bredt, mindre enn de 900 enhetene diagrammet var laget for. Rammen rullet 10 px da skriptet scrollet til høyre, og «Enheter per uke» ble kuttet i venstre kant. Minstebredden ble satt til 840 (se feillisten). Etter reviewen ble toppen av skalaen senket (`VALUE_TOP` 60) slik at en topp ikke møter etikettene «Siste 12 uker» og «De neste tre ukene», og siden ble sett på og målt på nytt.

**Ikke gjort.** Safari på Mac er kontrollert av brukeren etterpå (se oppføringen om de manuelle kontrollene under). Den ekte iPhone 13 utgikk denne gangen og er ikke utført. Eksponentiell glatting og «uvanlige uker holdt utenfor» er bare sjekket med tester på en `CompanySettings`-rad og med `forecast_product`, fordi ingen skjerm kan endre innstillingene før Epic 3.

## 2026-11-28 – Feil i KI-generert kode og tekst fra byggingen av story 2.10 (DR-9)

**Hvordan det ble funnet.** Av testene, Ruff, mutasjonstestene og målingene i Chrome under byggingen av story 2.10 på grenen `story/2-10-show-the-sales-history-and-the-forecast-in-a-chart-also-as-text` (baseline `bd4de17`). Claude bygde inline, uten subagent.

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Diagrammet fikk minstebredden 900, men panelet er 884 px ved 1366 px. Skriptet rullet 10 px og kuttet y-aksens tittel | Skjermbildet i hodeløs Chrome | Minstebredde 840, og tallene rettet i `EXPERIENCE.md` og `DESIGN.md`; avviket fra den frosne delen er ført i spesifikasjonen og lagt fram for brukeren (AA-1) | `4be47a7` |
| Claude brukte `sed -i` med `\b` på macOS. Den støtter ikke `\b`, så omdøpingen av de fem hjelpefunksjonene ble ikke gjort, og `-i` laget to bortkomne `-E`-filer i `src/explanation/` | `git diff --stat` (ingen endring) og `git status` | Omdøpingen ble gjort med `perl`, og de to filene ble slettet | `4be47a7` |
| Claude endret tall i den frosne delen av spesifikasjonen (900 til 840) med en søk-og-erstatt, i strid med at den bare endres når brukeren reforhandler | Claude selv, da linjen ble lest | De to linjene ble satt tilbake til godkjent ordlyd, og avviket føres i Spec Change Log | `4be47a7` |
| Testene regnet uker og posisjoner feil: utsolgte uker ga 0-baserte posisjoner, uke 47/2024 i stedet for 46/2024, og en prognose som ikke stemte med serien | Testene | Forventningene regnet ut på nytt fra serien og fra `week_at_position` | `4be47a7` |
| En test leste `MIN_STEP` fra koden, så en mutasjon som satte steget til 6 ble bare fanget av en sidetest | Mutasjonstestene | Testene bruker tallet 12 | `4be47a7` |
| Sidetesten for bildetekstene ble ikke satt inn, fordi Ruff hadde brutt signaturen til testen jeg søkte etter | Ruff (`web.chart` importert, ikke brukt) | Testen ble satt inn og kjørt | `4be47a7` |
| Prompten til Edge Case Hunter hadde en skråstrek for mye i stien til diffen, som i story 2.8 og 2.9 | Claude selv, rett etter oppstart | En melding til den samme agenten rettet det før den rapporterte | (ikke i koden) |

**Mutasjoner.** 25 mutasjoner under byggingen (en strokket linje, en manglende bro, en uvanlig uke tegnet fylt, «Siste 12 uker» på feil uke og ved 12 uker, årsmerket borte, etiketter som overlapper, båndet byttet om, prognosen koblet til feil uke, steget under 12, en prikk på en merket uke, salget borte fra merket, bildetekstregelen borte, for mange rutelinjer, en markør som mangler i tegnforklaringen, et tall formatert utenfor `display.py`, «brukt» i tabellen, samme tittel uten prognose, årstallet borte, en CSS-regel som treffer andre SVG-er, rammen uten tabulatorstopp, skriptet som ikke ruller, diagrammet foran tillitspanelet, og koordinater med komma), og 9 til på rettingene fra reviewen. Alle ble fanget av minst én test, og filene ble gjenopprettet og sammenlignet med kontrollsum.

## 2026-11-28 – Feil i KI-generert kode og tekst fra BMAD Code Review av story 2.10 (DR-9)

**Hvordan det ble funnet.** Av BMAD Code Review med fire uavhengige skrivebeskyttede granskere (Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor) på diffen mot `bd4de17` (104 kB). 38 funn i 28 grupper: 13 rettet, 2 utsatt, 1 valg for brukeren og 12 avvist (se «Review Triage Log» i spesifikasjonen).

**Feilene som ble rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Bildetekstene til scenarioene ble plassert etter bare den nedre kanten av båndet, så et bredt scenario la dem oppå båndet | Blind Hunter og Edge Case Hunter | Begge kantene sjekkes med 6 px luft, og de nedre radene brukes når båndet når inn i begge | `4be47a7` |
| Salget ved en uvanlig uke kunne dekke neste ukes markør når ukene ligger 12 px fra hverandre | Blind Hunter og Edge Case Hunter | Teksten utelates når neste uke har markør og steget er kortere enn teksten; tabellen og sammendraget har salget | `4be47a7` |
| Toppen av skalaen lå på y 34, der en topp møtte «Siste 12 uker» og «De neste tre ukene» | Edge Case Hunter | `VALUE_TOP` 60, og en test | `4be47a7` |
| Malen hadde posisjonene 276, 46, 56, 8, 18, 42, 40 og 16 som geometrien også definerer | Blind Hunter | `Frame` i `web/chart.py` | `4be47a7` |
| Et diagram uten prognose ga plass til et prognoseområde som var tomt | Blind Hunter | Bredden følger siste uke og høyre marg uten prognose | `4be47a7` |
| Ingen sidetest viste at diagrampanelet har setningen og ingen figur, tegnforklaring eller tabell for et produkt uten salgsuker, og ingen viste rekkefølgen og den fete «Normal» | Verification Gap, Acceptance Auditor og Blind Hunter | To sidetester | `4be47a7` |
| `.legend svg` navnga en SVG med elementnavn, i strid med kravet, og testen av CSS leste kommentarer som velgere | Acceptance Auditor og Blind Hunter | `.legend-icon`, og testen fjerner kommentarer og forbyr velgere med `svg` under `.chart` og `.legend` | `4be47a7` |
| `line-height` på SVG-tekst har ingen virkning; kommentarene sa «1:1» der SVG-en også kan skaleres opp; malens kommentar sa at all tekst kommer fra `explanation/`; markørtypene har ikke en kommentar om at de er adskilte | Blind Hunter | Linjene og kommentarene rettet | `4be47a7` |

**Avgjort av brukeren (28. november 2026): alternativ A.** AA-1 og AA-4: den frosne delen av spesifikasjonen er endret til tallene fra byggingen (840 opp til 49 uker, rundt 1500 for 104, og stegformelen) og til to titler. Alternativ B (tilbake til 900 og én tittel) ble avvist, fordi 900 ga en ramme som rullet 10 px og kuttet aksetittelen ved 1366 px.

**Utsatt.** To: at sammendraget og bildetekstene leser bare uke 1 mens bildet tegner hver ukes eget scenario (må endres sammen med båndet i story 5.1), og at skriptet som åpner rammen ved høyre kant bare er testet som kildetekst (det finnes ingen JavaScript-test; hodeløs Chrome kjørte det i 20 av 20 målinger, og Safari-kontrollen er i testplanen).

**Avvist.** 12 grupper, blant dem: at `.chart + .sheet` mangler (begge er `.panel`, så `.panel + .panel` gir luften), at en tallmerking på seks sifre ville bli kuttet (tallene har ingen tusenskille), at et innebygd `style` ville bli blokkert av en policy (prosjektet har ingen), at rulleregionene mangler en fokusstil (den globale regelen dekker dem, som i story 2.9), at `coordinate` kan skrive «-0.0» (en posisjon er aldri negativ), at en historikk uten siste datauke gir en `TypeError` (den finnes alltid når det finnes uker), og at skalaen kan ha to rutelinjer i stedet for tre eller fire.

**Merknad om prosessen.** Granskerne leste og rapporterte bare. Claude sammenlignet kontrollsummen av alle filer i `src`, `tests`, `_bmad-output` og `docs` før og etter reviewen, og den var identisk. Bare Acceptance Auditor fikk spesifikasjonen, slik skillen sier. Blind Hunter skrev «17 funn» men listet 18, som i story 2.9 sa den 12 og listet 13; tallene her er av det som ble listet.

## 2026-11-28 – Kontroll av story 2.10 mot Definition of Done, lærerens tilbakemeldinger og sensorveiledningen

**Hva som ble kontrollert mot hva.** Claude leste `Rules for every story` og rutinene for KI-økter og kodegjennomgang i `epics.md`, DR-5, DR-7, DR-8, DR-9, NFR-1, NFR-4, NFR-6, NFR-7 og NFR-11 i PRD-en, lærerens tilbakemelding på PRD-en (`tilbakemelding-prd.md`, lest i sin helhet) og kriteriene fra sensorveiledningen slik `review-sensorveiledning.md` gjengir dem. **Ikke verifisert mot originalen:** den originale sensorveiledningen og lærerens tilbakemelding på briefen ligger ikke i repoet som fulltekst (veiledningen er bare gjengitt i et sammendrag, og briefens tilbakemelding ble bare lest i begynnelsen). Kontrollen under bygger derfor på repoets egne gjengivelser og kan ikke vise at originalteksten er fulgt.

**Definition of Done og reglene for hver story.**

| Krav | Status | Bevis eller merknad |
|---|---|---|
| Egen gren | Oppfylt | `story/2-10-show-the-sales-history-and-the-forecast-in-a-chart-also-as-text` fra `bd4de17` |
| Tester, Ruff og `makemigrations --check` lokalt | Oppfylt | 1276 tester bestod og 1 ble hoppet over (Docker), Ruff og `makemigrations --check` er rene. Hele suiten ble kjørt én gang etter de siste kodeendringene (rettingene etter den manuelle testen), etter at en tidligere kjøring med 1274 hadde gått før de små endringene i `VALUE_TOP` og docstringene |
| Tester og Ruff i CI | **Ikke verifisert** | CI kjører først på pull requesten, som ikke finnes ennå |
| Ingen utkommentert, ubrukt eller duplisert kode | Oppfylt, med forbehold | Ruff (F401, F841) er ren, en kontroll av alle navn på modulnivå i de to nye modulene fant ingen ubrukte, og en søk fant ingen utkommentert kode. Ingen verktøy for duplisert kode er kjørt |
| Statustabell og berørte dokumenter oppdatert | Oppfylt | `statustabell.md`, `qa-logg.md`, `ki-styringslogg.md`, `arbeidslogg.md`, `sprint-status.yaml`, spesifikasjonen, `EXPERIENCE.md`, `DESIGN.md`, arkitekturspinen og `deferred-work.md`. `issues.md` følger med `sesjonslogg` ved avslutningen |
| Pull request med story, FR-n, hva som er testet og BMAD Code Review | **Delvis** | Reviewen er gjort og ført (38 funn, avgjørelser i Review Triage Log), og alle rettingene ligger i kodecommiten. Pull requesten og kommentaren finnes ikke ennå (venter på brukerens godkjenning av push) |
| Små commits som pushes underveis (DR-7) | **Delvis** | Tre lokale commits på én dag (kode og tester, spesifikasjon og dokumenter, sesjonslogg), godkjent av brukeren. Ikke pushet, og ikke små commits underveis |
| Feil i KI-generert kode og tekst i QA-loggen (DR-9) | Oppfylt | To oppføringer for story 2.10; commit-hashen `4be47a7` er ført i alle rader (alle rettingene ligger i én kodecommit) |
| Hver test navngir FR-n, E-n eller NFR, DR og AD (DR-5, D-10) | Oppfylt | Alle 47 testene i `test_chart.py` og `test_chart_text.py` og alle de nye sidetestene har det i docstringen (kontrollert med et skript; 16 hadde det bare i modulens docstring og ble rettet) |
| Ingen forventet verdi hardkodet (AD-17) | **Delvis** | Posisjonene og verdiene for E1, E3, E8, E15, E16 og E19 leses fra regnearket. Sidetestene for Strøsand 25 kg har tallene fra den godkjente mockupen (15,8, 14,3 og 12,9) og et sammendrag skrevet ut; avviket er avvist som AA-7 med begrunnelse |
| Ny rute eller liste utvider tokontotesten (FR-2) | Oppfylt | Ingen ny rute; `test_the_chart_is_built_from_each_companys_own_product` |
| Sider sjekket ved 320 px, 390 × 844 og 820 × 1180 | Oppfylt i nettleserens responsive visning, ikke på enhet | Hodeløs Chrome: 20 målinger, gjentatt etter reviewen og en tredje gang (24 målinger) etter rettingene etter den manuelle testen. Safari på Mac er kontrollert av brukeren 28. november ved 320, 390, 820 og 1366 px for 10012. Den ekte iPhone 13 utgikk denne gangen og er **ikke utført** |
| Tekst fra `explanation/` og tall fra `display.py` (AD-3, AD-4) | Oppfylt | Vaktene i `test_no_formatting_outside_the_core.py` og `test_core_imports.py` består. Faste etiketter i malen står i meldingskatalogen |
| Prompter og KI-økter lagret (DR-5, NFR-4) | **Ikke gjort ennå** | Brukeren kjører `/export` etter økta, og Claude maskerer den og fører den inn. Økta ble startet ved å navngi storyen |
| Personvern i det som skal committes (NFR-4) | Oppfylt for endringene | En skanning av de 2220 tilføyde linjene og de nye filene fant null treff på stier, e-postadresser, private IP-adresser, nøkler og brukernavn. Skanningen av hele historikken er story 4.4 |

**Kravene til diagrammet.**

| Krav | Status | Bevis eller merknad |
|---|---|---|
| NFR-1: ingen CDN, bibliotek, script eller bilde i diagrammet | Oppfylt | `test_the_chart_needs_no_script_library_address_or_image` |
| NFR-7: markørene skilles på form, ikke bare farge, og en tegnforklaring | Oppfylt | Firkant, to trekanter og rombe i tester og tegnforklaringen; hul og fylt trekant er forskjellige tegninger |
| NFR-11: tekstalternativ, tastatur og kontrast | Delvis verifisert | Tittel, sammendrag og tabell er testet. Rulleregionene har tabulatorstopp (testet). Fokusringen er bekreftet av brukeren i Safari på tabellkontrollen og på diagramrammen. **Ikke verifisert:** skjermleser er ikke prøvd eller meldt |
| Kontrast, WCAG 2.2 AA | Regnet ut, ikke målt med verktøy | Tekst: blekk 16,1:1, dempet 6,97:1 og turkis 5,68:1 på hvitt, blekk 14,75:1 og turkis 5,19:1 på prognoseflaten. Grafikk (3:1): rød 6,57:1, rav 7,41:1, prognoselinjen på båndet 4,46:1. **Under 3:1 etter designet (DESIGN.md):** grunnlinjen (2,35:1) og rutenettet og linjen «Siste 12 uker» (1,36:1). De er dekor, og verdiene står i tekst, men om sensor godtar det er ikke verifisert |
| NFR-6: ingen sidelengs rulling, tastatur | Oppfylt automatisk | Målingene; Safari og iPhone er ikke gjort |
| NFR-8: antall spørringer | Oppfylt | Den eksisterende testen for 50 produkter × 104 uker består uendret |

**Lærerens tilbakemelding på PRD-en (`tilbakemelding-prd.md`).**
- **4.4 (konsekvenser, ikke adjektiver) og NFR-6:** diagrammets konsekvens er målt: siden ruller ikke sidelengs, etikettene er 12 og 13 px og alle kontroller nås med tastatur. At «ingen tekst overlapper» er verifisert for aksetikettene med en breddeanslag (7 enheter per tegn) og ved at tre sider ble sett på, ikke ved en måling av alle tekstene.
- **4.2 (tallene i forklaringen er mekaniske):** sammendraget og bildetekstene bygger bare på tall fra `ProductResult` gjennom `display.py` (tester av hele sammendraget). Selve malforklaringen er story 2.12.
- **7.2 (hvem har rett når appen og regnearket er uenige):** posisjonene og verdiene for E-eksemplene leses fra regnearket og sammenlignes med diagrammet (innen 0,05 px, fordi regnearket har tre desimaler). Ved avvik er regelen å regne for hånd og føre det her, og ingen avvik oppstod.
- **7.1 (hva får dere til å forkaste KI-forslag):** KI-styringsloggen, oppføring 47, og Review Triage Log med 12 avviste funn med begrunnelse.
- **Punktene 4.1 og 4.3 (omfang og prioriteter)** gjelder ikke denne storyen. Tilbakemeldingen på briefen ble ikke lest i sin helhet.

**Sensorveiledningens kriterier (slik repoet gjengir dem), for story 2.10.**

| Kriterium (vekt) | Hva story 2.10 bidrar med | Ikke gjort eller ikke verifisert |
|---|---|---|
| 1 Prosess og KI-styring (30 %) | Spesifikasjon, beslutninger, Review Triage Log, KI-styringslogg (oppføring 47), QA-logg og arbeidslogg | Commits, pull request og kommentar per funn, sesjonseksport og `issues.md` mangler til etter godkjenning |
| 2 Funksjonalitet og omfang (20 %) | FR-15 til FR-17 og FR-25 har markørene og diagrammet; hele Must-delen av story 2.10 er bygd | Statusene står som «delvis bygd» til Safari- og iPhone-kontrollene er meldt og resten av Epic 2 og 3 er bygd |
| 3 Kvalitetssikring og testing (15 %) | 82 nye tester, 34 mutasjoner (alle fanget), BMAD Code Review med fire granskere | CI på pull requesten, og de manuelle testene |
| 4 Design og brukeropplevelse (10 %) | Form, tilgjengelighet og responsivitet er testet og målt | Safari, iPhone, synlig fokusring og skjermleser |
| 5 Kodekvalitet og arkitektur (10 %) | Ren funksjon for geometrien, tekster i `explanation/`, delte hjelpefunksjoner, Ruff | Ingen verktøy for duplisert kode |
| 6 README og kjørbarhet (10 %) | README er ikke endret; appen startes som før | README oppdateres i story 4.1, og skal da nevne diagrammet bare om den beskriver skjermene |
| 7 Ryddighet i repoet (5 %) | Bare kildefiler og dokumenter er nye; de to bortkomne `-E`-filene er slettet; ingen byggeartefakter eller hemmeligheter i endringene | Hele historikken skannes i story 4.4 |

## 2026-11-28 – Manuelle kontroller av diagrammet i Safari (Story 2.10; FR-15 til FR-17, FR-25, NFR-6, NFR-7, NFR-11; DR-9)

**Oppsett.** Claude startet appen lokalt (`runserver --insecure` på 127.0.0.1:8000) mot den seedede databasen og oppga adressen, innloggingene og produktene. Brukeren utførte kontrollene i Safari på Macen og meldte resultatene i chat. Safari-versjonen og macOS-versjonen ble ikke oppgitt av brukeren. Claude leste de installerte versjonene fra systemet (Safari 18.6 på macOS 15.6.1); det er ikke bekreftet at det var disse som kjørte testene. **Den ekte iPhone 13 utgikk denne gangen og er ikke utført.**

**Resultat, slik brukeren meldte det.**

| Produkt | Kontrollert | Resultat |
|---|---|---|
| 10012 Strøsand 25 kg (A) | 320, 390, 820 og 1366 px | Markørene, scenarioene, tegnforklaringen og vannrett rulling fungerer. Tabellen kan åpnes. Fokusringen er bekreftet på både tabellkontrollen og diagramrammen. **Avvik:** ved innlasting viste diagrammet eldre uker i stedet for prognosen; manuell rulling fungerte |
| 10004 (A) | markørene | Tre markører for nytt nivå |
| 10025 (A) | uvanlige uker | Uke 43 og 44 med salgstallene 50 og 52 synlige |
| 10040 (A) | uten prognose | Bare salgshistorikk, ingen prognoseflate |
| 20006 (B) | utsolgte uker og nytt nivå | Fungerer |
| 20018 (B) | utsolgt i siste uke | Fungerer, uten prognose |

**Ikke meldt:** skjermleser (VoiceOver), og Tab-rekkefølgen utover fokusringen på de to kontrollene.

**Retest etter rettingen (28. november 2026), meldt av brukeren: bestått.** Testbedrift A, produkt 10012, med vanlig Cmd + R (ikke hard reload): grafen åpnet automatisk ved uke 45 med prognosen for uke 46 til 48 synlig, uten manuell sidelengs rulling. Det bekrefter at de versjonerte adressene (og det mer robuste scriptet) virker i Safari, og gjør årsaken om en eldre `app.js` i hurtigbufferen sannsynlig, men viser ikke hvilken av de to rettingene som virket, og at årsaken var hurtigbufferen er fortsatt en slutning og ikke en måling. Retesten omfattet bare 10012 i Safari på Mac; ingen annen bredde, og ikke iPhone 13, som utgikk.

## 2026-11-28 – Feil funnet av den manuelle testen og rettelsene av story 2.10 (DR-9)

**Hvordan det ble funnet.** Av brukerens manuelle test i Safari (se over), og av å sammenligne en reviewretting med epicens krav etter brukerens spørsmål.

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Den automatiske rullingen ved innlasting virket ikke i Safari: 10012 viste eldre uker. Mest sannsynlig årsak (ikke bevist i Safari): `app.js` og `app.css` leveres bare med `Last-Modified`, uten `Cache-Control` eller `ETag`, så nettleseren beholder en kopi i en tiendedel av filens alder uten å spørre. `app.js` var sist endret for dager siden (story 1.8) og stilarket for få minutter siden, så Safari hentet det nye stilarket og beholdt det gamle scriptet uten diagramrullingen. Claude hadde målt scriptet bare i hodeløs Chrome på lagrede sider (20 av 20 målinger), som ikke har noen hurtigbuffer av en eldre fil, og hadde derfor ikke sett feilen | Brukerens manuelle test | `asset`-taggen legger filens endringstid på adressen (`app.js?v=…`) for både stilarket og scriptet, scriptet ruller også når siden er lastet og lar en leser som har rørt siden være i fred, og tester kjører det ekte scriptet i `node` (tre atferder), sjekker taggen og at siden lenker til versjonen på disken. Verifisert over HTTP mot den kjørende serveren (versjonen er filens endringstid, og adressen leverer det nye scriptet), i hodeløs Chrome (24 målinger) og **i Safari av brukeren (retest bestått: 10012, Cmd + R, åpnet ved uke 45 med prognosen synlig)** | `4be47a7` |
| Reviewrettingen som skjulte salget ved en uvanlig uke ved siden av en merket uke (ved 12 px) avvek fra epicens «hver uvanlig uke en rav trekant med salgsverdien» (FR-16) og DESIGN.md | Brukerens spørsmål, og en sammenligning med `epics.md` | Salget står alltid synlig, på første side der det ikke dekker en annen markør (høyre, venstre, over til venstre, over til høyre, over), funnet med en kollisjonskontroll på markørenes bokser. Tre tester (to naboer, en utsolgt-firkant på én og begge sider, E8) og mutasjoner. De to nabotrekantene overlapper hverandre fortsatt med 8 px ved 12 px steg, fordi trekanten er 20 px bred etter designet | `4be47a7` |
| Etikettplasseringen «over» kolliderte med en høyere nabotrekant i den første versjonen | Testen av at etiketten ikke dekker noen markør | Kollisjonskontrollen i stedet for en fast regel | `4be47a7` |
| To sjekker i kollisjonskoden (etikett mot etikett, og grensene til venstre og oppe) var ikke nåbare med realistiske data, og mutasjoner på dem overlevde | Mutasjonstestene | Koden ble fjernet i stedet for beholdt | `4be47a7` |
| En test sjekket at den versjonerte adressen leverer filen, men testklienten serverer ikke statiske filer | Testkjøringen | Den delen ble tatt ut og verifisert mot den kjørende serveren | `4be47a7` |
| Vakten som lar leseren være i fred etter en berøring ble bare testet som kildetekst, og en mutasjon overlevde | Mutasjonstestene | Atferdstesten i `node` | `4be47a7` |

**Mutasjoner.** 7 nye på rettingene (etiketten alltid til høyre, uten kontroll mot markører, skjult, adressen uten versjon, med en fast versjon, scriptet uten rulling ved lasting og uten vakten etter en berøring), alle fanget til slutt. Til sammen 41 fanget, og 2 som overlevde ble fjernet sammen med koden de gjaldt.

**Avgjort av brukeren (28. november 2026).** At salget ved en uvanlig uke skal bli stående synlig hvis epicen krever det, uten overlapping: epicen krever det, så det ble gjort. Se spesifikasjonen (beslutning 6).

## 2026-11-28 – Faktisk BMAD-bruk, lærerens tilbakemelding og sensorgrunnlaget ved avslutningen av story 2.10

**Retesten og de åpne reviewpunktene.** Brukerens retest i Safari bestod (10012, vanlig Cmd + R: grafen åpnet ved uke 45 med prognosen synlig). Alle funn fra BMAD Code Review har en lukket rute: 13 grupper rettet, 2 utsatt (sammendraget som leser bare uke 1, til story 5.1 i `deferred-work.md`, og scriptet som nå testes i `node`), AA-1 og AA-4 avgjort av brukeren (alternativ A), 12 avvist med begrunnelse, og MT-1 og MT-2 rettet og kontrollert av brukeren. FR-16 (salget ved hver uvanlig uke): epicen krever verdien, den første reviewrettingen som skjulte den er erstattet, og verdien står synlig (brukeren så 50 og 52 ved 10025 i Safari). Sprintstatusen står på `review` og spesifikasjonen på `in-review` til pull requesten er flettet og CI er grønn, som for story 2.8 og 2.9.

**Hva som faktisk er brukt av BMAD.**

| Del av arbeidsflyten | Faktisk bruk | Begrensning |
|---|---|---|
| `bmad-build` (spesifikasjon, godkjenning, bygging, sprintsynk) | Spesifikasjonen følger malen til `bmad-build` (frossen intensjon, grenser, matrise, Code Map, oppgaver, Implementation Notes, Spec Change Log, Review Triage Log), brukeren godkjente den og alle valg før bygging, og sprintstatusen ble satt etter `sync-sprint-status.md` (`in-progress` og `review`) | **Skillen ble ikke startet** (verken med Skill-verktøyet eller med ruteporten og trinnfilene). Arbeidsflyten ble fulgt for hånd i innhold og artefakter |
| `bmad-code-review` (fire lag) | Diffen (104 kB, 2188 linjer) ble skrevet til fil, lagene ble hentet med `resolve_customization.py`, promptene er skillens, fire underagenter leste bare (kontrollsummen av treet var identisk før og etter), og triagen ga verdikt, gruppering og ruting som i trinn 3, med `deferred-work.md` for utsatte funn | **Skillen ble ikke startet.** Underagentene var `general-purpose` med `model: "sonnet"`, et alias som ikke er bekreftet som 5.5, mens trinn 2 krever samme modellnivå som økta. De ble kjørt som bakgrunnsagenter og ikke synkront. Trinn 1 og 4 stopper for brukerens valg; her gjaldt brukerens forhåndsgodkjenning («Apply every patch» i praksis). Funnene står i spesifikasjonens Review Triage Log (prosjektets format) og ikke i en egen `### Review Findings`-del. Ingen claims-fil, fordi det ikke fantes commits å lese |
| Rutinen for kodegjennomgang i `epics.md` | Steg 1 (reviewen er kjørt før flettingen), steg 4 (QA-logg og KI-styringslogg) | Steg 2 (kommentar i pull requesten) gjenstår, fordi pull requesten ikke finnes. Steg 3 («hver retting er en ny commit») er **ikke fulgt**: alle rettingene ligger i én kodecommit, og kommentaren vil navngi den for hvert funn. Steg 5 (fletting når CI er grønn) gjenstår |
| Rutinen for KI-økter | Økta ble startet ved å navngi storyen, KI-styringsloggen og QA-loggen er ført fortløpende | Eksporten med `/export`, maskeringen og innføringen av den gjenstår (brukerens `/export`) |

**Lærerens tilbakemelding og sensorgrunnlaget.** Lærerens tilbakemelding på PRD-en (`tilbakemelding-prd.md`) er lest i sin helhet, og tilbakemeldingen på briefen bare i begynnelsen. Begge er formative og gjelder planleggingsdokumentene, ikke koden. Punktene som gjelder story 2.10 er kontrollert i oppføringen over (konsekvenser som kan testes for NFR-6, tall i teksten fra resultatet, regnearket som fasit og KI-styringsloggen). **Den originale sensorveiledningen ligger ikke i repoet**; bare kriteriene slik `review-sensorveiledning.md` gjengir dem er brukt. Kontrollen mot dem kan derfor ikke vise at originalen er fulgt.

**Begrensninger som gjelder ved avslutningen.**
- CI er ikke kjørt (den kjører på pull requesten), og pull requesten finnes ikke.
- Ingenting er pushet. Historikken for story 2.10 er tre lokale commits på én dag, ikke små commits underveis (DR-7).
- Den ekte iPhone 13 og VoiceOver er ikke testet. Retesten i Safari gjelder bare 10012, og Safari-versjonen er ikke oppgitt av brukeren.
- At hurtigbufferen var årsaken til feilen i Safari er en slutning som retesten støtter, ikke en måling.
- BMAD-skillene `bmad-build` og `bmad-code-review` ble ikke kjørt som skiller (se tabellen).
- Kontrasten er regnet ut og ikke målt med verktøy, og grunnlinjen og rutenettet ligger under 3:1 etter DESIGN.md.
- Eksponentiell glatting og «uvanlige uker holdt utenfor» (den hule trekanten) er bare testet automatisk, til Epic 3 lar innstillingene endres.
- Sesjonseksporten gjenstår.

## 2026-11-28 – BMAD Code Review som skille, andre gjennomgang av story 2.10, og samsvar med lærerkravene (DR-9)

**Hvorfor.** Før SSH-push ba brukeren om at BMAD-arbeidsflyten og lærerkravene skal være sikret. Den første gjennomgangen ble gjort for hånd (se «Faktisk BMAD-bruk» over), og rettingene etter den (plasseringen av salget, `asset`-taggen og scriptet) ble aldri gjennomgått av noen uavhengig. Claude kjørte derfor `bmad-code-review` som skille på grenen slik den er committet. Ingen eksisterende commit er endret, og ingen historikk er skrevet om.

**Hva som opprinnelig ble gjort manuelt, og hva som nå er gjort som skille.**

| Steg | Første gjennomgang (manuelt, tidligere i økta) | Andre gjennomgang (skillen, nå) |
|---|---|---|
| Aktivering (løs workflow-blokken, last konfigurasjon, hils) | Ikke gjort; lagene ble hentet med `resolve_customization.py` | Gjort: blokken løst (ingen prepend- eller append-steg, ingen persistente fakta), `_bmad/bmm/config.yaml` lastet (norsk, dokumentspråk engelsk), brukeren hilst |
| Trinn 1: mål, diff, claims, spesifikasjon, størrelse, sjekkpunkt | Diffen av arbeidskopien mot `bd4de17` (104 kB, ikke committet, ingen claims-fil), spesifikasjonen gitt til Acceptance Auditor | Gjort: `git diff main...HEAD` for `src`, `tests` og planleggingsdokumentene (19 filer, 2677 linjer, 124,6 kB), claims-filen er de tre commit-meldingene, spesifikasjonen med `epic-2-context.md`, kontrollsum av 279 filer. **Avvik:** diffen er avgrenset til kode, tester og de tre planleggingsdokumentene (ikke hele grenen), og sjekkpunktet ble ikke stoppet for en egen bekreftelse, fordi brukerens melding ble regnet som svaret |
| Trinn 2: fire lag, samme modellnivå, synkront | Fire `general-purpose`-agenter med `model: "sonnet"` (et alias, ikke bekreftet som 5.5), i bakgrunnen | Fire agenter uten modellovertyring (arver økta). Feilmeldingen fra rate limit viser `claude-sonnet-5-5` som modellen som ble sendt til API-et, og alle fire rapporterte `claude-sonnet-5-5` selv. **Ikke synkront:** Agent-verktøyet starter underagenter i bakgrunnen og har ingen blokkerende modus. Alle fire stoppet på en rate limit (429) og ble gjenopptatt fra lagrede transkripsjoner med `SendMessage`; innholdet var uendret (kontrollsummen identisk) |
| Trinn 3: triage (verdikt, gruppering, ruting) | Gjort for hånd for 38 funn | Gjort for 31 funn i 22 grupper, med verifikasjon av de avgjørende påstandene (skalaen gir to rutelinjer ved maks 9 og 10, prognoseflaten er 169 px, testoppgaven er `[ ]`, fem testdocstringer mangler beskrivelse, CI har ingen `setup-node`) |
| Trinn 4: skriv funn til spesifikasjonen, utsatte til `deferred-work.md`, la brukeren avgjøre | Funnene i «Review Triage Log» (prosjektets format) | Gjort: «Review Triage Log, second pass», fem utsatte funn i `deferred-work.md`. **Ikke ferdig:** to valg og seks rettinger venter på brukerens beslutning (trinn 4.4 og 4.5) |
| Trinn 6: statussynk | `review` | Ikke endret. Skillen ville satt storyen til `in-progress` mens valg og rettinger er åpne; sprintstatusen står på `review` til brukeren har valgt, som for story 2.8 og 2.9 til flettingen |

**Resultat av andre gjennomgang.** 31 funn (Blind Hunter 12, Edge Case Hunter 9 med to krav, Verification Gap 3, Acceptance Auditor 7) i 22 grupper: 2 valg for brukeren, 6 rettinger, 5 utsatt og 9 avvist. Ingen funn er høyt. Det viktigste: (1) verdiaksen og enhetsangivelsen ligger inne i den rullede SVG-en og er ute av syne når rammen åpner ved de nyeste ukene (valg: gjenta aksen ved høyre kant, en fast akse utenfor rammen, eller beholde det); (2) den frosne teksten sier «tre eller fire rutelinjer» og «174 bred» der koden gir to til fire og 169 (som mockupen), og skal rettes til koden eller omvendt; (3) `node`-testen av scriptet hoppes over uten `node`, og CI har ingen `setup-node` (utsatt, og en endring i en workflow krever SSH-push); (4) en retting av `pageTouched` (bare berøring inne i diagramrammen skal stoppe den sene rullingen). Ingenting er rettet i koden ennå.

**Avvik som ikke kan rettes i ettertid (uten å skrive om historikken, som ikke er tillatt).**
1. Den første gjennomgangen ble gjort for hånd og på en ikke-committet arbeidskopi, og kan ikke gjøres om til en skillekjøring. Rettingene etter den er først gjennomgått nå.
2. Modellnivået til underagentene i den første gjennomgangen (`sonnet`-alias) er ikke bekreftet og kan ikke bekreftes nå. Den andre gjennomgangen er bekreftet som `claude-sonnet-5-5` ut fra feilmeldingen og agentenes egen rapport.
3. Alle rettingene fra den første gjennomgangen og fra den manuelle testen ligger i én kodecommit, `4be47a7`, ikke én commit per funn (rutinen i `epics.md`, steg 3). Pull request-kommentaren navngir `4be47a7` for hvert funn. Historikken for story 2.10 er tre commits på én dag (DR-7), ikke små commits underveis.
4. `bmad-build` er ikke kjørt for denne storyen; spesifikasjonen følger malen, men ruteporten og trinnfilene er ikke utført.
5. Commit-meldingen til `4be47a7` sier at salget står «på første side der det ikke dekker en annen markør». Det stemmer, bortsett fra når alle fem plasseringer er blokkert (reserven «over» sjekkes ikke). Meldingen kan ikke endres.
6. Skillens krav om synkron kjøring kan ikke oppfylles med Agent-verktøyet i denne økta (begge gjennomgangene).
7. Sesjonseksporten av story 2.10 (`/export`) er ikke gjort.

**Lærerens tilbakemeldinger.** Lest i sin helhet: tilbakemeldingen på PRD-en (`tilbakemelding-prd.md`), tilbakemeldingen på briefen (`tilbakemelding-product-brief.md`) og avklaringen om publisering (`avklaring-publisering-2026-11-19.md`, som er gjengitt med gruppens egne ord og ikke et sitat). Lest, men med linjer avkortet til 300 til 420 tegn og for `reconcile-tilbakemelding-prd.md` bare de første 140 linjene: de avledede dokumentene `extract-teacher-feedback.md`, `reconcile-teacher-feedback.md` og `reconcile-tilbakemelding-prd.md`. Ikke lest: sesjonsloggen om PRD-tilbakemeldingen (`990-…`). Tilbakemeldingene gjelder briefen og PRD-en, ikke koden, så de kan bare sjekkes mot forventningene de ga:
- **#12 (hva planleggeren ser: et diagram med historikk og tre scenarioer):** bygget (diagrammet), og FR-25 sin overskrift og øvre kant ligger over bretten ved 1366 × 640 (kontrollert nå i hodeløs Chrome).
- **#7 og #8 (fasit mot håndregning):** posisjonene og verdiene for E1, E3, E8, E15, E16 og E19 leses fra regnearket i testene.
- **#1 (tall fra kode, ikke fra en språkmodell):** sammendraget og bildetekstene bygger bare på `ProductResult` gjennom `display.py`; ingen språkmodell er med.
- **#28 (sporbarhet):** hver test navngir FR, E, NFR eller AD; statustabellen, spesifikasjonen og loggene sporer FR til story og test.
- **PRD-tilbakemeldingens 4.4 (konsekvenser, ikke adjektiver):** målt ved fire bredder; skjermleser er ikke prøvd.
- **7.2 (hvem har rett når appen og regnearket er uenige):** regnearket er fasit; ingen avvik oppstod.
Resten av forventningene (metoder, regler, KI-rolle, stack, README, depot) gjelder planleggingsfasen eller andre stories.

**Sensorgrunnlaget.** Den originale sensorveiledningen ligger ikke i repoet, og denne kontrollen **påstår ikke** at den er sjekket. Bare kriteriene og vektene slik `review-sensorveiledning.md` og lærerens brief-tilbakemelding gjengir dem er brukt. For story 2.10: prosess og KI-styring (30 %) har spesifikasjon, to review-runder, KI-styringslogg og QA-logg, men svak commit-rytme (DR-7, advarselen «mesteparten av koden i få commits»); kvalitetssikring (15 %) har tester, mutasjoner, to reviewer og manuelle kontroller med dato og skjermstørrelser, men Safari-versjonen er ikke oppgitt og skjermleser og iPhone 13 er ikke testet; design (10 %) har form som ikke bare er farge, tekstalternativ, fokusring bekreftet i Safari og FR-25 over bretten, men kontrast er regnet ut og ikke målt med verktøy; kodekvalitet (10 %) har en ren funksjon for geometrien, tester som navngir kravet og Ruff, men utsatte punkter (malen dupliserer geometri); README (10 %) og ryddighet (5 %) er upåvirket eller uten funn.

## 2026-11-28 – Rettelser etter andre BMAD Code Review, kontroll av Node i CI og resten av lærermaterialet (Story 2.10; DR-9)

**Brukerens valg.** Alternativ A for verdiaksen (skalaen og «Enheter per uke» gjentas ved høyre kant), og at den frosne spesifikasjonsteksten rettes til koden (to til fire rutelinjer, prognoseflate 169 px). Brukeren ba om alle seks rettingene samlet.

**Feilene fra den andre gjennomgangen som er rettet.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| Verdiaksen og enhetsangivelsen lå inne i den rullede SVG-en og var ute av syne når rammen åpnet ved de nyeste ukene. Claude hadde sett at aksetittelen ble kuttet, men ikke vurdert at hele skalaen forsvinner ved prognosen | Blind Hunter (andre gjennomgang) | Aksen gjentas ved høyre kant (`right_tick_x`, 4 enheter fra kanten); geometritest, sidetest og to mutasjoner, begge fanget; siden tegnet og sett på | `6562cd2` |
| `pageTouched` ble satt av enhver hjul-, tast- eller pekerhendelse på vinduet, så en vertikal rulling av siden avbrøt den sene rullingen | Edge Case Hunter | Bare hendelser på en diagramramme teller (`touchedFrames`); `node`-testen har fire tilfeller (uten berøring, ramme som vokser, berørt ramme, bare sidescroll) og to mutasjoner, begge fanget | `6562cd2` |
| Kommentaren sa at markørene ved 12 px «holdes fra hverandre», men trekanten (20 px) og rombene (14 px) kan overlappe en nabo med opptil 8 px | Blind Hunter | Kommentaren og DESIGN.md rettet | `6562cd2` |
| Modul-docstringen sa at geometrien «ikke leser noen innstilling», men den leser `unusual_weeks_included` fra `result.settings` | Blind Hunter og Edge Case Hunter | «Ingen Django-innstilling» | `6562cd2` |
| Fem testdocstringer hadde et krav og ingen beskrivelse (Claudes egen retting av DR-5 hadde bare satt inn kravet), og en hadde samme setning to ganger | Blind Hunter | Beskrivelser | `6562cd2` |
| Spesifikasjonen hadde testoppgaven som `[ ]`, `review_loop_iteration` 0 og en Code Map som nevnte tre testfiler som ikke er utvidet | Acceptance Auditor | Rettet i spesifikasjonen (ikke i koden) | neste commit |
| Den frosne teksten sa «tre eller fire rutelinjer» og «174 bred» | Acceptance Auditor | Rettet til koden og mockupen (brukerens godkjenning) | neste commit |

**Node i CI (kontrollert).** CI-jobben kjører på `ubuntu-24.04` (`.github/workflows/ci.yml`), og `windows-setup.yml` kjører ikke `pytest`. Runner-imagets dokumentasjon (`actions/runner-images`, `Ubuntu2404-Readme.md`) oppgir Node.js 22.23.5 (image 20261122.23.1; hentet med WebFetch, som oppsummerer siden). Det er dokumentasjon og **ikke en faktisk CI-kjøring**, og den første CI-kjøringen for story 2.10 gjenstår. Testen av scriptet feiler nå i stedet for å hoppes over når `CI` er satt og `node` mangler (kontrollert lokalt: `CI=true` uten `node` på stien gir `FileNotFoundError`, uten `CI` gir hopp). Ingen workflow er endret, så `setup-node` er ikke lagt til.

**Resten av lærermaterialet.** Lærerens egne tekster er lest i sin helhet: `tilbakemelding-prd.md` (12. november), `tilbakemelding-product-brief.md` (6. oktober) og `avklaring-publisering-2026-11-19.md` (gruppens gjengivelse av beskjeden på Canvas, ikke et sitat). De tre analysene gruppen har laget av dem er lest, men med avkortede linjer i `extract-teacher-feedback.md` og `reconcile-teacher-feedback.md` (300 til 420 tegn per linje); `reconcile-tilbakemelding-prd.md` er nå lest til slutten (linje 140 til 209 med 900 tegn per linje), og sesjonsloggen om PRD-tilbakemeldingen (`990-…`) er lest (linjer avkortet til 700 tegn). Det ga ingen nye krav for story 2.10. Det som gjelder er uendret: NFR-6 (ved 800 px ingen overlapping eller avkuttet tekst, og brede tabeller kan rulle i egen ramme, som diagramrammen gjør), tall i tekst fra resultatet, og fasit fra regnearket. FR-25 sin «alle aktive varsler» og SM-10 (to personer utenfor gruppen skal kunne forklare «lav») hører til andre stories (2.5, 2.7 og 4.2).

**Sensorgrunnlaget.** Uendret: den originale sensorveiledningen ligger ikke i repoet og er ikke påstått kontrollert; bare kriteriene slik repoets gjengivelser viser dem er brukt.

**Kontroller etter rettingene.** Hele testpakken kjørt én gang på den endelige koden: 1278 bestod og 1 ble hoppet over (Docker), Ruff og `makemigrations --check` er rene. 4 nye mutasjoner, alle fanget (45 til sammen). Personvernskanning av de stagede linjene: null treff.

**Prosessavvik, ærlig.**
- De seks rettingene og den gjentatte aksen er ikke gjennomgått av en tredje review-runde. De er dekket av tester, mutasjoner, en tegnet side og dokumentasjonen over.
- (Omgjort samme dag, se oppføringen under: storyen står på `review` igjen.) Sprintstatusen og spesifikasjonen er satt til `done` etter regelen i trinn 6 av skillen (alle valg og rettinger er løst, ingen uløste høye eller middels funn). Det avviker fra praksisen i story 2.8 og 2.9, der `done` kom etter flettingen. Pull request, CI og fletting har ikke skjedd, og hvis CI feiler går statusen tilbake til `in-progress`.
- De tidligere avvikene gjelder fortsatt og kan ikke rettes uten å skrive om historikken: den første gjennomgangen ble gjort for hånd, rettingene fra den første gjennomgangen og fra den manuelle testen ligger i én commit (`4be47a7`), commit-meldingen til `4be47a7` er upresis i ett tilfelle, og kravet om synkron kjøring av underagenter kan ikke oppfylles med Agent-verktøyet. Rettingene etter den andre gjennomgangen ligger i en egen commit (`6562cd2`), slik at de kan spores.
- Sesjonseksporten av story 2.10 er ikke gjort.

## 2026-11-28 – Overlapp mellom tresifret akseverdi og siste punkt, og storyen tilbake til review (Story 2.10; DR-9)

**Hvorfor.** Før SSH-push ba brukeren om at den mulige overlappingen mellom en tresifret akseverdi ved høyre kant og det siste prognosepunktet rettes, uten å endre grafens øvrige utforming, med en målrettet regresjonstest. Feilen var kjent som en liten kosmetisk rest etter at aksen ble gjentatt ved høyre kant (andre review, alternativ A), men ikke rettet.

**Feilen og rettingen.**

| Feil | Funnet av | Retting | Commit |
|---|---|---|---|
| En merking på tre sifre (21 px) ved høyre kant rakk inn over det siste prognosepunktet (radius 4,5) når prognosen lå på en rutelinje, for eksempel prognose 100 mot rutelinjen 100. To sifre (14 px) passet akkurat i marginen på 24, tre eller fire gjorde det ikke. Det samme gjaldt det siste salgspunktet uten prognose | Claude selv, ved å se på det tegnede resultatet av alternativ A; omtalt som en kjent rest i den andre gjennomgangen | Høyre marg er 24 som før og vokser bare når merkingene trenger det (4,5 + 1,5 + 7 per siffer + 4, altså 31 for tre sifre), og prognoseflaten slutter ved bredden. Ukeposisjonene og alle diagrammer med ett eller to sifre er uendret | den lokale commiten etter `ad9c88b` |

**Regresjonstest og kontroller.**
- `test_a_three_digit_value_at_the_right_edge_never_covers_the_last_point`: en prognose på 100 som ligger nøyaktig på rutelinjen 100, og et siste salgspunkt på den uten prognose; boksene til merkingene ved høyre kant overlapper ikke prikken.
- `test_the_right_margin_grows_only_for_labels_of_three_digits_or_more`: marginen er 24 for to sifre og 31 og 38,5 for tre og fire; flaten slutter ved bredden, og ukene står der de stod. Det er kontrollen av at ingenting annet endres.
- Fire mutasjoner, alle fanget (49 til sammen): den gamle faste marginen (overlappen kommer tilbake), flaten som slutter før bredden, en alltid bred marg (endrer tosifrede diagrammer), og ingen klaring.
- Siden ble tegnet og sett på for prognose 100 på rutelinjen 100: merkingen «100» står til høyre for prikken uten å dekke den. Klaringen er 1,5 px, den samme som tosifrede merkinger allerede har, så gapet er knapt.
- Hele testpakken kjørt én gang etter rettingen: 1280 bestod og 1 ble hoppet over (Docker), mot 1278 før; Ruff og `makemigrations --check` er rene; personvernskanning av de stagede linjene: se under.

**Status tilbake til review.** Brukeren ba om at storyen settes tilbake til `review` til pull requesten er flettet, CI er grønn og avslutningsloggen er ferdig. Sprintstatusen står på `review` og spesifikasjonen på `in-review`. Den tidligere `done`-statusen var satt etter regelen i trinn 6 av BMAD Code Review og var et avvik fra praksisen i story 2.8 og 2.9; det er nå rettet tilbake.

**Begrensninger.** Rettingen er ikke gjennomgått av en tredje review-runde (tester, mutasjoner og en tegnet side dekker den). Commit-hashen til rettingen kan ikke stå i dokumentene som er med i den samme commiten; den står i git-loggen og i sluttmeldingen. Den første CI-kjøringen, iPhone 13, VoiceOver og sesjonseksporten gjenstår som før.

## 2026-11-28 – Push, pull request #52 og første CI-kjøring for story 2.10 (DR-9)

**Hva som er gjort.** De sju lokale commitene (`4be47a7`, `55e18de`, `0d9d57e`, `6562cd2`, `fa20511`, `ad9c88b` og `72d60cd`) ble pushet over SSH til grenen `story/2-10-show-the-sales-history-and-the-forecast-in-a-chart-also-as-text` med brukerens godkjenning, og pull request #52 ble opprettet mot `main`. PR-teksten navngir `4be47a7`, `6562cd2` og `72d60cd` for de rettede funnene, og en kommentar viser alle funnene fra begge gjennomgangene med beslutning og commit.

**CI-status (kontrollert mot GitHub, ikke antatt).**

| Jobb | Kjøring | Resultat |
|---|---|---|
| Tests and Ruff (`ubuntu-24.04`) | 46158878170 på `72d60cd` | grønn på 1 minutt. `uv run pytest`: 1281 bestod og ingen ble hoppet over (1280 lokalt pluss Docker-testen, som kjører i CI). `ruff check` og `ruff format --check` er rene |
| Setup on Windows without Docker | 46158878072 på `72d60cd` | grønn på 49 sekunder |

PR-en er `MERGEABLE` og `CLEAN`, og 28 filer er endret uten uvedkommende filer. Det er første faktiske CI-kjøring for story 2.10.

**Node-testen kjørte.** `tests/test_app_shell.py` viser 25 prikker uten hopp i loggen, og lokalt samles akkurat 25 tester i filen. Testen av scriptet er én av dem, og den kan ikke hoppes over når `CI` er satt (en manglende `node` ville gitt en rød jobb). Loggen viser prikker og ikke testnavn, så beviset er antallet, fraværet av hopp og at testen ikke kan hoppes over under CI; det er ikke et utskrevet testnavn. Det bekrefter dokumentasjonen om at runner-imaget har Node (Node.js 22 på `ubuntu-24.04`), som tidligere bare var dokumentasjon.

**Rettelse av tidligere oppføringer.** Oppføringene over som sier at den første CI-kjøringen gjenstår (kontrollen mot Definition of Done, «Node i CI (kontrollert)» og begrensningene etter rettingene) var riktige da de ble skrevet og er ikke skrevet om; denne oppføringen erstatter dem. `issues.md`, `deferred-work.md` og spesifikasjonen er oppdatert.

**Fortsatt gjenstår.** Flettingen (brukerens godkjenning), at storyen settes til `done` først etter flettingen, grønn CI og ferdig avslutningslogg, sesjonseksporten (`/export`), iPhone 13 og VoiceOver. Kontrasten er regnet ut og ikke målt med verktøy, og den originale sensorveiledningen ligger ikke i repoet. De tidligere prosessavvikene gjelder fortsatt.

## 2026-11-28 – Fletting av PR #52 og avslutning av story 2.10 (DR-9)

**Fletting.** Brukeren godkjente flettingen dersom alle påkrevde CI-kontroller var grønne på siste commit `0439928`. Begge jobbene (Tests and Ruff, kjøring 46159443099, og Setup on Windows without Docker, kjøring 46159443060) var grønne på `0439928`, PR #52 var `MERGEABLE` og `CLEAN`, og repoet har ingen branch protection. PR-en ble flettet lokalt med `git merge --no-ff` og noreply-adressen (flettecommit `097a317`, foreldre `bd4de17` og `0439928`, treet identisk med PR-hodet), `main` ble pushet over SSH, og lokal `main` er lik `origin/main` med ren arbeidskopi. CI på `main` (kjøring 46159775051 på `097a317`) er grønn med 1281 bestått og ingen hoppet over; `tests/test_app_shell.py` viste 25 bestått, så Node-testen kjørte også der.

**Status.** Sprintstatusen og spesifikasjonen er satt til `done` etter flettingen, med grønn CI og avslutningslogg (BMAD-regelen i trinn 6 av kodegjennomgangen, og brukerens vilkår). Det rettet den tidlige `done`-statusen fra den andre gjennomgangen.

**Bevart uendret.** Kjente begrensninger og prosessavvik står som de er i oppføringene over og i spesifikasjonen: den første gjennomgangen ble gjort for hånd, rettingene ligger i tre commits og ikke én per funn, `bmad-build` er ikke kjørt som skille, underagenter kunne ikke kjøres synkront, den originale sensorveiledningen ligger ikke i repoet, kontrasten er regnet ut og ikke målt, og iPhone 13 og VoiceOver er ikke testet. Det som gjenstår etter flettingen er sesjonseksporten (maskert, i den siste dokumentasjons-PR-en) og at story 2.11 ikke er startet.

**Sesjonseksport (DR-5, NFR-4).** Eksporten er `.logs/mounia-03/sessions/2-10-2026-11-28.txt` (3912 linjer). Den ble først lagret med et filnavn som inneholdt skråstreker og havnet i en dyp mappestruktur i prosjektroten; filen ble flyttet til riktig sted og de tomme mappene slettet. Maskeringen endret 13 linjer: toppteksten (`~/G40-lyamouri` ble `<project-root>`), seks absolutte stier til prosjektmappen (`<project-root>`), den midlertidige arbeidsmappen som eksporten har brutt over to linjer (`<scratchpad>`, som også fjernet økt-ID-en), og fem steder med interne agent-ID-er (`<agent-id>`). Skanningen etter maskering gir null treff på stier, brukernavn, økt-ID-er, e-postadresser, private IP-adresser og nøkler. De offentlige testpassordene fra README står i eksporten, som i tidligere eksporter, og utførernavnet `Mounia-03` står der også (tillatt). En kopi av råeksporten er bare lagret utenfor repoet, i den midlertidige arbeidsmappen. Kontrollen mot dokumentasjonen fant ingen avvik. Et avvik i prosessen: `/export` fikk et filnavn med skråstreker og laget en mappestruktur i prosjektroten, som måtte ryddes; det ga ingen innhold utenfor eksportfilen.


## 2026-11-28 – «Denne uken», fremdriftslinjen og søket i headless Chrome (Story 2.11; FR-2, FR-24, NFR-6, NFR-11; UX-DR7, UX-DR9, UX-DR19, UX-DR32 til UX-DR36, UX-DR43 til UX-DR45)

**Hva som ble målt.** Fem sider fra Testbedrift A ble lagret fra testklienten og åpnet i headless Chrome 120 (gammel modus) med det ekte stylesheetet og det ekte `app.js`: oversikten, et søk med ett treff (`?sok=iss`), et søk uten treff, en produktside med fremdriftslinje og en produktside blant «Øvrige produkter». De ble målt ved 1366 × 640, 820 × 1180, 390 × 844 og 320 × 640. Etter rettelsene ble oversikten, søket, søket uten treff og produktsiden målt på nytt ved de samme fire størrelsene (16 målinger).

**Resultat.** Sidens rullebredde er lik vinduets i alle målingene, og ingen side ruller sidelengs. Skriptet viste riktig antall synlige produkter (30, 1 og 0). Skjermbildene av oversikten ved 1366, 901 og 320 px og av produktsiden ved 1366 og 390 px ble sett på: de fire tallene står på en rad fra 901 px, stiene står side ved side og under hverandre (under 600 px), fremdriftslinjen og forrige/neste ligger i produktoverskriften, og den første gruppeoverskriften ligger rett under søkefeltet.

**Ikke målt (føres som åpent).** Safari på Mac (brukeren melder resultatet i chatten, og versjonen skal oppgis), den ekte iPhone 13, VoiceOver (både annonseringen av «Ingen produkter passer søket.» og leserekkefølgen), Tab-rekkefølgen i en ekte nettleser (bare HTML-rekkefølgen er testet), og rulleposisjonen i en nettleser (bare `node`-testen med en falsk lagring er kjørt).

## 2026-11-28 – Feil i KI-generert kode og tekst fra byggingen av story 2.11 (DR-9)

| Funnet av | Feil | Rettelse |
|---|---|---|
| Testen `test_the_line_gives_the_year_to_the_first_week_of_a_new_year` | Claude antok at 2026 har 52 ISO-uker, men 2026 har 53. Testen forventet «uke 1/2027» etter uke 52. Koden var riktig, testen feil | Testen bruker 2025 (52 uker) og 2026 (53 uker) |
| 14 eksisterende tester av listen | `data-number` og `data-name` på hvert kort og hver rad brøt regexene som leser `<a class="pcard" href=…>` | Attributtene ble fjernet, og skriptet leser nummeret fra adressen og navnet fra `.nm` |
| `test_no_script_formats_a_number` (vakten fra story 2.3) | `toLocaleLowerCase` i skriptet regnes som tallformatering av vakten | `toLowerCase`, og forskjellen fra `casefold` er ført i kommentarene |
| `test_rules_take_colors_fonts_and_radii_only_from_the_tokens` | `kbd` med `font: inherit` og `.dot` med `font-weight: 700` brøt token-vakten | `font-family` og `font-size` fra tokens, og `.dot` bruker tokenet for sidetittelen |
| `test_script_reloads_a_page_…` og overskriftstesten | To eksisterende tester låste atferd som storyen med vilje erstatter (ingen `sessionStorage`, enkolonne-oversikten) | Begge er endret med begrunnelse (spesifikasjonen, AD-11), og nye tester fastlåser det som gjelder nå |
| `node`-testen for kartrullingen | Den falske `document` hadde ingen `querySelector`, som skriptet nå kaller når det kjører | `querySelector` lagt til i den falske `document`; testen forventer det samme som før |
| Mutasjonskjøringen | Én mutasjon overlevde fordi ingen test hadde et varenummer med bokstav i skriptet (nummeret ble sammenlignet uten små bokstaver); en annen var en tom mutasjon fra Claude | En test med nummeret `H10001`, og den tomme mutasjonen ble droppet |

**Resultat av byggekontrollene.** `uv run pytest` 1372 bestått og 1 hoppet over (Docker), mot 1280 og 1 før. 31 mutasjoner av den nye koden fanget. Ruff og `makemigrations --check` rene.

## 2026-11-28 – BMAD Code Review av story 2.11 og rettelsene etterpå (DR-9)

**Hvordan.** Skillen `bmad-code-review` ble kjørt på grenen slik den var committet (`git diff main...HEAD` for `src`, `tests` og de tre planleggingsdokumentene: 17 filer, +1864 −28, 2 223 linjer), mot `15399f4`, i modus `full` med spesifikasjonen og `epic-2-context.md`, og de to commit-meldingene som claims-fil. Fire kontekstfrie underagenter av typen `general-purpose` uten modellvalg (de arver sesjonens Sonnet 5.5; rapportene oppgir ikke modell, så det er ikke bekreftet av dem): Blind Hunter, Edge Case Hunter, Verification Gap og Acceptance Auditor. Prompten sa skrivebeskyttet, og fingeravtrykket av alle filer under `src`, `tests` og `_bmad-output` var identisk før og etter. Agent-verktøyet har ingen blokkerende modus, så skillens krav om synkron kjøring ble ikke oppfylt; rapportene kom som tilbakemeldinger, og ingen stoppet på rate limit. Acceptance Auditor fikk i tillegg i oppdrag å kontrollere hvert akseptansekriterium, NFR-11 og UX-DR44, lærerens tilbakemelding (4.4), sensorkriteriene (3, 4 og 1), de to endrede testene og de sju funnene fra byggets review.

**Funn.** 34 funn i 22 grupper: 2 beslutninger for brukeren, 9 patcher, 0 utsatt og 13 forkastet (alle med grunn i spesifikasjonen). De viktigste:

| Funn | Alvorlighet | Utfall |
|---|---|---|
| Søkeresultatet («Ingen produkter passer søket.») ble vist ved å fjerne `hidden` fra et avsnitt uten live-region, så en skjermleser får ingen beskjed (WCAG 2.2 SC 4.1.3, UX-DR44, NFR-11). Byggets review hadde utsatt det som «ikke verifisert», og det var feil vurdert | middels | Rettet: et `role="status"`-område som alltid står i siden og aldri skjules, som skriptet fyller fra en `<template>` fra serveren; tester for at området finnes og er tomt, for at skriptet aldri setter `hidden` på det, og for at ordlyden ikke står i malene eller skriptet |
| På en side som allerede var søkt, kunne ikke skriptet hente tilbake produkter serveren hadde utelatt, så en ny tekst ga et falskt «ingen treff» | middels | Brukerens valg A: serveren beholder alle produktene i siden og skjuler de som ikke treffer, så skriptet filtrerer hele listen |
| Oversikten hadde ingen skip-lenke, og en test låste fraværet; «Start med …» lå rundt 30 tabulatorstopp unna | lav til middels | Brukerens valg A: «Gå til Denne uken» som første fokuserbare element |
| Ingen test viste at krokene skriptet leter etter (`data-product-search`, `data-product-list`, kortene og radene, `.nm`, gruppene, statusområdet) finnes i den ekte siden | middels | En test på oversikten og produktsiden |
| Rulleposisjonen ble bare lagret ved klikk, så forrige/neste, «Start med …» og midtklikk mistet den | lav | Lagres også ved `pagehide` |
| `main` og `section` hadde samme navn; `.group:first-child` traff ingenting; søkeregelen ble kuttet ved 100 tegn bare på serveren | lav | Rettet (navnet på `main`, `.list > .group:first-of-type`, `maxlength`) |
| Loggene for DR-5, DR-7 og DR-9 var avkrysset men ikke skrevet; endringsloggene hadde «hashen står i git-loggen» | middels / lav | Loggene er skrevet; hashen `5d36dcf` er ført |

**Rettelsene.** `uv run pytest` 1379 bestått og 1 hoppet over (1380 samlet), kjørt én gang etter siste kodeendring; de berørte testfilene ble kjørt for seg underveis. Ruff og `makemigrations --check` rene. 17 nye mutasjoner av rettelsene fanget, og én overlevde fordi koden er likeverdig (`needle !== ""` kan ikke endre noe, siden en tom tekst alltid gir synlige produkter). Sidene ble tegnet og målt på nytt (16 målinger).

**Målrettet kontroll av rettelsene i en ekte nettleser (28. november 2026).** `node`-testen bruker en falsk DOM, så det ekte `app.js` ble i tillegg kjørt i headless Chrome 120 (gammel modus) mot tre lagrede sider: oversikten, `?sok=iss` og et søk uten treff. Skriptet skrev tekst i søkefeltet og leste av siden (ingen tester ble kjørt på nytt). Resultat: statusområdet har `role="status"`, er aldri `hidden` og har `display: block` i alle tilstander; det er tomt ved last, fylles med «Ingen produkter passer søket. Vis alle produkter» når teksten ikke treffer (`zzz`, `zzzz`) og tømmes igjen når den treffer eller slettes. På siden som serveren allerede hadde søkt (`?sok=iss`, ett synlig produkt) henter `str` tilbake tre produkter, og en tom tekst alle 30; på siden uten treff fra serveren (statusområdet fylt ved last) gjør `str` det samme. Skip-lenken «Gå til Denne uken» er det første fokuserbare elementet og peker på et `main` som finnes. ↓ fra søkefeltet fokuserer første synlige produkt, ↓ og ↑ flytter mellom produktene, ↑ fra det første går til søkefeltet, og etter filtreringen hoppes skjulte produkter over. Landemerkene er `nav` «Hovedmeny», `nav` «Produkter», søkeskjemaet, statusområdet og `main` navngitt av `h1`, og bare ett element har `aria-labelledby="t-week"`. Det er altså ett `h1`, ingen doble navn og ingen skjult live-region.

**Fortsatt ikke verifisert.** Hva en skjermleser faktisk sier (VoiceOver i Safari), Tab-tasten i en ekte nettleser (første fokuserbare element og piltastene er målt, ikke Tab selv), at rulleposisjonen holdes og gjenopprettes i en nettleser (`sessionStorage` i en `file://`-side ble ikke prøvd), Safari på Mac og iPhone 13.

**Det som ikke var verifisert da (se den manuelle testen under).** Safari, iPhone 13 og VoiceOver var ikke testet; spesielt skal annonseringen av søkeresultatet høres i VoiceOver. Den originale sensorveiledningen ligger ikke i repoet, så bare sammendraget av kriteriene er kontrollert. Det er ikke gjort en tredje review-runde av rettelsene etter review. (Tilstanden etter denne seksjonen: rettelsene ligger i `84968a0`, Safari og VoiceOver er testet av brukeren for det som er meldt, og PR #54 er åpnet; se seksjonene under.)


## 2026-11-28 – Manuelle kontroller av story 2.11 i Safari og VoiceOver (FR-24, NFR-6, NFR-11; UX-DR9, UX-DR19, UX-DR34 til UX-DR36, UX-DR44; DR-9)

**Oppsett.** Prognose ble startet lokalt på grenen `story/2-11-go-through-the-weeks-products-and-find-a-product-quickly` (HEAD `986ffe0`, ren arbeidskopi) med `runserver --insecure` mot den eksisterende Docker-databasen med testdataene (ingen ny innlasting, ingen kodeendring, ingen nye tester). Brukeren testet i Safari på Mac og med VoiceOver, innlogget som Testbedrift A (kundenummer 1001), åpnet med `open -a Safari`. Ingen fanger, faner eller vinduer ble styrt av skript, og Claude leste ingen fanetitler. Serveren ble stoppet etterpå (porten 8000 er fri); databasen i Docker ble stående.

**Versjon.** Brukeren meldte ikke Safari-, macOS- eller VoiceOver-versjonen. Den installerte Safari 18.6 på macOS 15.6.1 ble lest fra systemet (`CFBundleShortVersionString` i Safari-appen og `sw_vers`), og det er ikke bekreftet at det var den som kjørte. VoiceOver er den som følger macOS.

**Resultater, slik brukeren meldte dem (28. november 2026).**

| Kontroll | Kilde | Resultat |
|---|---|---|
| «Denne uken» viser 4 produkter, 31 enheter, 1 uten prognose og 4 med varsel | FR-24, UX-DR9, UX-DR33 | Bestått |
| Søk med `iss`, `zzz` og `10012` virker uten Enter | UX-DR19, UX-DR36 | Bestått |
| Pil ned gir synlig fokus, og Enter åpner riktig produkt | UX-DR36, UX-DR43 | Bestått |
| Fremdriftslinjen viser riktig produktnummer, og forrige/neste virker | UX-DR34, UX-DR35 | Bestått |
| Safari husker rulleposisjonen ved tilbakeknappen | UX-DR36 | Bestått, men det er ikke avgjort om det er skriptets lagring eller Safaris egen gjenoppretting som gjør det (se under) |
| VoiceOver gjenkjenner skip-lenken og søkefeltet | NFR-11, UX-DR44 | Bestått |
| VoiceOver leste automatisk opp «Ingen produkter passer søket» ved `zzz`, uten Enter | NFR-11, WCAG 2.2 SC 4.1.3 | Bestått: `role="status"`-området fra rettelsen etter BMAD Code Review blir annonsert |

Det siste punktet er det byggets egen review hadde utsatt som «ikke verifisert» og den uavhengige reviewen omgjorde til en patch. Brukerens test viser at patchen virker i VoiceOver i Safari for dette tilfellet.

**Ikke meldt eller ikke prøvd (føres som åpent, ikke som testet).**
- iPhone 13, og alle smale bredder i Safari (320 px, 390 × 844 og 820 × 1180 er bare målt i headless Chrome).
- Skriptet slått av: søkeskjemaet, Tab og Enter alene.
- Knappen «Start med Isskrape» og trinn 2 i ukestien; at skip-lenken ble aktivert (VoiceOver gjenkjente den, men det er ikke meldt at den ble fulgt).
- Tab-tasten gjennom hele siden, og pil opp (også fra første produkt til søkefeltet).
- Rulleposisjonen etter at et produkt velges med klikk i listen. Tilbakeknappen kan gjenopprettes av Safari uten skriptet, så testen skiller ikke skriptets `sessionStorage` fra nettleserens egen gjenoppretting; en kontroll uten tilbakeknappen, for eksempel via forrige/neste, gjenstår.
- VoiceOvers leserekkefølge og hva som leses på oversikten og produktsiden utover skip-lenken, søkefeltet og søkeresultatet.
- Testbedrift B og produktene uten prognose (`/produkter/10040/`).

**Avvik.** Ingen avvik ble meldt. Spesifikasjonens manuelle kontroller (Safari og iPhone 13) er dermed delvis utført: Safari og VoiceOver for det som står i tabellen, iPhone 13 ikke.


## 2026-11-28 – Pull request #54 og CI for story 2.11 (DR-9)

**Push og PR.** Grenen `story/2-11-go-through-the-weeks-products-and-find-a-product-quickly` ble pushet over SSH (`git@github.com`) etter at `main` på GitHub var kontrollert uendret (`15399f4`). PR #54 ble åpnet mot `main` og er `MERGEABLE` og `CLEAN`. CI på `5a9bfb2` (hodet til PR-en) er grønn for begge påkrevde jobber. **Tests and Ruff** (kjøring 46171522266, 1 min 5 s): `uv run pytest` ga 1380 bestått og ingen hoppet over (lokalt 1379 bestått og 1 hoppet over; Docker-testen kjørte i CI, og `makemigrations --check` dekkes av `tests/test_company.py`), `uv run ruff check` og `uv run ruff format --check` er rene. **Setup on Windows without Docker** (kjøring 46171522497, 43 s): alle trinn bestått (PostgreSQL på runneren, `uv sync --locked`, `migrate`, `load_seed`, tilgangen til `.secret_key` og `runserver --insecure`); jobben kjører ingen pytest og har ingen testtellere i loggen.

**Hva CI viser og ikke viser.** CI bekrefter testpakken, Ruff og Windows-oppsettet på `5a9bfb2`. Den bekrefter ikke noe som bare en nettleser eller en skjermleser kan avgjøre: Safari, VoiceOver og iPhone 13 er dokumentert i seksjonen over (manuell test) og i `issues.md`. Skriptets `node`-test kjørte i CI (testen feiler i stedet for å hoppes over når `CI` er satt).

**Ikke gjort da.** PR #54 var ikke flettet, spesifikasjonen og sprintstatus var ikke satt til `done`, og sesjonseksporten var ikke laget (flettingen og avslutningen står i seksjonen under). CI på denne dokumentasjonscommiten er kontrollert etterpå og står i PR-en, ikke her (en commit kan ikke inneholde sin egen CI-status).


## 2026-11-28 – Fletting av PR #54 og avslutning av story 2.11 (DR-9)

**Fletting.** Brukeren godkjente flettingen dersom siste CI fortsatt var grønn og PR-en var `MERGEABLE` og `CLEAN`. Begge påkrevde jobber (Tests and Ruff, kjøring 46172025489, og Setup on Windows without Docker, kjøring 46172025430) var grønne på siste commit `8a6de9e`, og lokal `main` var lik `origin/main` (`15399f4`). PR #54 ble flettet lokalt med `git merge --no-ff` og noreply-adressen (flettecommit `39a7950`, foreldre `15399f4` og `8a6de9e`, treet identisk med PR-hodet), og `main` ble pushet over SSH. GitHub viser PR-en som flettet (17:50:30 UTC). Lokal `main` er lik `origin/main` med ren arbeidskopi. Første forsøk med `git merge -F -` feilet fordi `-F` ikke leser fra standard inn; det endret ingenting og ingenting ble pushet, og flettingen ble gjentatt med en meldingsfil.

**CI på `main`.** Kjøring 46172620783 på `39a7950` (jobben Tests and Ruff) er grønn med 1380 bestått og ingen hoppet over; `ruff check` og `ruff format --check` er rene. Windows-jobben kjører bare på pull requests, så det finnes ingen Windows-kjøring på `main` (som for story 2.10).

**Status.** Sprintstatusen og spesifikasjonen er satt til `done` etter flettingen, med grønn CI og avslutningslogg (BMAD-regelen i trinn 6 av kodegjennomgangen, og praksisen fra story 2.8 til 2.10). `epic-2` står fortsatt som `in-progress` (story 2.12 gjenstår).

**Bevart uendret.** Kjente begrensninger og prosessavvik står som de er i oppføringene over og i spesifikasjonen: iPhone 13, smale bredder i Safari, skriptet slått av, «Start med …», Tab-tasten, rulleposisjonen etter klikk i listen og VoiceOvers leserekkefølge er ikke testet; rettelsene etter BMAD Code Review er ikke gransket i en andre runde; granskerne kunne ikke kjøres synkront og modellen deres er ikke bekreftet av rapportene; rettelsene ligger i én commit og ikke én per funn; den originale sensorveiledningen ligger ikke i repoet. De er ført i `issues.md`.

**Sesjonseksport (DR-5, NFR-4).** Brukeren kjørte `/export 2-11-2026-11-28.txt`, og filen havnet først i prosjektroten (denne gangen uten dyp mappestruktur, siden navnet var uten skråstreker). Claude flyttet den til `.logs/mounia-03/sessions/2-11-2026-11-28.txt` (1732 linjer) og slettet kopien i roten. Maskeringen endret 15 linjer: toppteksten (`~/G40-lyamouri` ble `<project-root>`) og 14 absolutte stier til prosjektmappen i en liste fra en gransker (`<project-root>`). Skanningen etter maskering gir null treff på brukernavn, absolutte stier, midlertidige mapper, økt-ID-er, interne agent-ID-er, nøkler, tokens og private IP-adresser. Igjen står `git@github.com` (SSH-adressen), `noreply@anthropic.com` (attribusjonslinjen), de offentlige testpassordene fra README og utførernavnet `Mounia-03` (tillatt). En kopi av råeksporten er bare lagret utenfor repoet, i den midlertidige arbeidsmappen. Claude sammenlignet eksporten med dokumentasjonen: toppteksten viser `Sonnet 5.5`, alle commit-hasher i eksporten finnes i git (blant dem `5d36dcf`, `84968a0`, `5a9bfb2`, `8a6de9e` og flettecommiten `39a7950`), kjøringen 46172620783 og PR #54 står der, og eksporten har 9 prompt-linjer fra brukeren (blant dem `/clear` og `/export`). Eksporten viser bare det som står i terminalen, så verktøyresultater er avkortet og testtallene (1372, 1379 og 1380) står i dokumentasjonen og CI-loggene, ikke i eksporten. Ingen dokumentert påstand var feil.


## 2026-11-29 – Opprydding av story 2.11: åpne punkter mot kravene, kontroll i en ekte nettleser og andre BMAD Code Review (DR-9)

**Hva som ble gjort.** Åpne punkter i `issues.md`, `deferred-work.md` og QA-loggen ble lest mot storyens akseptansekriterier, PRD, DESIGN.md, EXPERIENCE.md, arkitekturspinen, BMAD-sporbarheten, lærerens tilbakemelding og sammendraget av sensorkriteriene. Grenen `fix/story-2-11-opprydding` ble laget fra `main` (`e939313`). Rettelsene er senere committet i fem kodecommits (`631287f`, `e28dff1`, `acb68cb`, `093da45`, `e147285`) og en dokumentasjonscommit etter brukerens godkjenning; hver kodecommit ble prøvd med de berørte testene før commit.

**Sortering av de åpne punktene (ikke blandet sammen).**
- **Kodefeil (rettet i dag):** (1) søkefeltet og innloggingsfeltene hadde 15 px tekst på berøringsskjerm, fordi berøringsregelen `input, select, textarea` (0, 0, 1) tapte mot `input[type="search"]` (0, 1, 1); årsaken er fra story 1.4, og den forklarer punktet fra story 1.8 om at feltene ikke ble bekreftet uten zoom; (2) første synlige gruppeoverskrift beholdt 24 px toppmarg når et søk skjulte første gruppe; (3) meldingen «Ingen produkter passer søket.» sto to ganger i malen; (4) kommentarer og README sa mer enn de kunne stå inne for; (5) hull i testene (en server-fylt statusregion ble ikke modellert, en konstant «testet» ingenting, spesifisitetstesten var for smal).
- **Manglende manuelle tester (ikke kodefeil, fortsatt åpne):** Safari for punktene som ikke er meldt, VoiceOvers leserekkefølge, iPhone 13 og smale bredder i Safari. Punkter som kunne verifiseres automatisk er verifisert i Chrome (se under), men Chrome er ikke Safari og ikke den ekte telefonen, så Safari-punktene lukkes ikke.
- **Historiske BMAD-avvik (bevart, ikke slettet):** rettelsene fra første review ligger i én commit (`84968a0`) og ikke én per funn; granskerne kunne ikke kjøres synkront (Agent-verktøyet har ingen blokkerende modus) og modellen deres er ikke bekreftet av rapportene; byggets egen review ble gjort inline av forfatteren; den originale sensorveiledningen ligger ikke i repoet, så bare sammendraget av kriteriene er kontrollert; avvikene fra story 2.8 til 2.10 står som de er. De er ikke løst av opprydningen og skal ikke regnes som løst.

**Kontroll i en ekte nettleser (Chrome 120 over DevTools-protokollen, utenfor repoet; ekte tastetrykk og musklikk, ekte `sessionStorage`, lokal server mot databasen med testdataene).** 46 kontroller, alle bestått etter rettelsene (to feil ble funnet underveis og rettet, og to feil i selve prøven ble rettet: Tab-startpunktet etter en `blur`, og et hjelpeskript som rullet listen før posisjonen ble lest):
- **Tab og skip-lenke:** første Tab er «Gå til Denne uken», så toppmenyen, søkefeltet og første produkt; Enter på skip-lenken gir `#denne-uken`, og neste Tab går inn i «Denne uken» og ikke i listen.
- **«Start med …»** åpner første produkt som bør bestilles snart (med og uten script).
- **Søk med script:** `iss` gir ett synlig produkt uten Enter, `zzz` fyller statusområdet (`role="status"`, aldri skjult), tom tekst gir alle 30 og tømmer området; ↓ og ↑ flytter mellom feltet og produktene, og Enter åpner produktet; på en side som serveren allerede har søkt (`?sok=iss`) henter `str` produkter tilbake; på en server-fylt «ingen treff»-side står meldingen nøyaktig én gang etter at skriptet har kjørt.
- **Rulleposisjon:** listens posisjon (700 og 500) er den samme på neste side etter klikk på et produkt og etter forrige/neste-lenken.
- **Produktsider:** «produkt 2 av 4 som bør bestilles snart» med ← Isskrape og Lyspære LED E27 9 W →, «produkt 1 av 1 uten prognose» for produkt 10040, og ingen fremdriftstekst for «Øvrige produkter».
- **Tilgjengelighetstreet:** `main` «Denne uken», `navigation` «Produkter» og «Hovedmeny», `search`, og `status` med `live: polite`, `atomic` og `relevant: additions text`; søkefeltet har navnet «Søk i produktene».
- **Skriptet slått av:** Enter i søkefeltet gir `?sok=iss` med ett synlig treff (resten skjult av serveren), Tab fra feltet går rett til treffet, Enter åpner det, «Start med …» virker, og et søk uten treff viser meldingen og «Vis alle produkter».
- **390 × 844 med berøring (`pointer: coarse`) og 320 px:** ingen sidelengs rulling, tastaturhintet er skjult, felt, knapp, trinnlenke, kort og forrige/neste-lenker er minst 44 px, og «Denne uken» står over listen. **Feilen:** søkefeltet hadde 15 px; etter rettelsen er søke- og innloggingsfeltene 16 px (og 15 px med en finpeker).
- **Testbedrift B:** egen topptekst og uke 44, og søk etter navn som bare finnes hos A (Isskrape, Strøsand 25 kg, Lyspære LED E27 9 W, Skruer 4×40 mm og Snøskuffe aluminium) gir ingen treff og ingen produkter i siden.
- **Gruppeoverskrifter:** med første gruppe skjult har første synlige overskrift 0 px toppmarg, og med alle grupper synlige er det 0 px og 24 px.
- **Søkeparameteren** ble også prøvd direkte med uvanlige verdier (prosent, NUL, liste, to verdier, 5 000 tegn, HTML, store bokstaver, SQL-lignende tekst og emoji): alle ga 200, HTML ble escapet, og ingen annen bedrifts data kom med.

**Kontrast (NFR-11; regnet ut fra tokens, ikke målt med verktøy).** Tekst: muted på hvit 6,97:1, på panel 6,48:1 og på lerret 6,19:1; blå lenke 5,86:1 til 6,60:1; hvit på blå 6,60:1; ink på lerret 14,33:1. Ikke-tekst: feltkanten 3,49:1 til 3,75:1 (minst 3:1). Alle er over kravene i WCAG 2.2 AA.

**Rettelsene og testene.** Berøringsregelen i `app.css` har nå en selektor med samme spesifisitet som grunnreglene; testen som bare leste deklarasjonen er byttet mot en som sammenligner spesifisitet for alle regler utenfor berøringsblokken (etter reviewen: alle selektorformer, pseudoklasser, andre media queries, `!important` og `font`), med tester av hjelpefunksjonen. `uv run pytest` ga 1382 bestått og 1 hoppet over (1383 samlet, mot 1380 i CI på `main`), kjørt én gang på ferdig kode; Ruff og `makemigrations --check` er rene. Mutasjoner: 3 på berøringsregelen og 8 på rettelsene fra reviewen (statusområdet skrives ved last, gruppemargen tre ganger, en nedarvet grunnregel som slår berøringsregelen, `maxlength` og malen for «ingen treff»), alle fanget. Skriptfeilene i mutasjonsskriptet mitt (to mutasjoner kjørte mot feil testfil) ble funnet og kjørt på nytt.

**BMAD.** Rettelsen av skriftstørrelsen gikk gjennom `bmad-build` (oneshot, `spec-2-11-touch-screen-field-text-size.md`, byggets review inline som Blind Hunter), og diffen siden `5d36dcf` (patchene fra første review `84968a0` og opprydningen) gikk gjennom `bmad-code-review` med fire skrivebeskyttede underagenter på sesjonens modell (fingeravtrykket av `src`, `tests`, `_bmad-output`, `README.md`, `docs` og `.logs` var identisk før og etter). Resultat: ingen AC-brudd og ingen svekkede tester; begge beslutningene og alle ni patcher fra første review holder. 17 grupper: 8 patcher, 1 utsatt (antall treff som statusmelding), 8 forkastet (se triagen i den nye spesifikasjonen). Dette lukker punktet om at rettelsene etter første review ikke var gransket i en andre runde; reviewen gransket bare koden i `src`, `tests` og README, ikke loggene.

**Kobling til lærerens tilbakemelding og sensorkriteriene (opprydningen).** Den originale sensorveiledningen ligger ikke i repoet; bare sammendraget i `review-sensorveiledning.md` og lærerens tilbakemelding på PRD-en er brukt, og det er sagt her i stedet for å påstå at veiledningen er lest. Lærerens punkt 4.4 og NFR-6 (tekst overlapper ikke og alle kontroller nås med tastatur ved smale bredder) er kontrollert i Chrome med ekte Tab og berøringsemulering ved 390 og 320 px, og feltene har nå 16 px på berøringsskjerm. Sensorkriterium 4 (design og brukeropplevelse, med NFR-11): kontroll av tilgjengelighetstreet, `role="status"`, skip-lenke, Tab-rekkefølge, 44 px-mål og kontrastene over; VoiceOver og Safari er ikke dekket av dette. Sensorkriterium 3 (kvalitetssikring og testing): en test som faktisk måler det kravet sier, mutasjoner, en uavhengig andre review og en kontroll i en ekte nettleser, med feilene i KI-ens egen prøve åpent ført. Sensorkriterium 1 (prosess og KI-styring): spesifikasjon, tilfelle 49 i KI-styringsloggen, arbeidslogg, sesjonslogg og de historiske avvikene bevart.

**Fortsatt åpent.** Safari på Mac for det som ikke er meldt (skriptet slått av, «Start med …», å følge skip-lenken, Tab og pil opp, rulleposisjon etter klikk, Testbedrift B og produkter uten prognose), VoiceOvers leserekkefølge, iPhone 13 (også at feltene ikke zoomer etter rettelsen; punktet fra story 1.8 er dermed ikke lukket, bare forklart), og smale bredder i Safari.

**Lenker.** De fire ødelagte ankrene i `ki-styringslogg.md` (overskriftene sier «hodeløs», lenkene «hodelos») er rettet; alle 206 lenker i de fire loggene er kontrollert.


## 2026-11-29 – Manuell Safari-test av story 2.11 og undersøkelse av de uavklarte punktene (FR-24, NFR-6, NFR-11; DR-9)

**Hva brukeren meldte (Safari på Mac, 29.11.2026; Safari-versjonen ble ikke meldt i denne meldingen, og avlesningen fra før, Safari 18.6 på macOS 15.6.1, er hentet fra systemet og ikke bekreftet av brukeren).**
- **Bestått:** skriptet slått av (søk etter «iss» viser Isskrape, «zzzz» gir meldingen om ingen treff; skriptet er slått på igjen), «Start med Isskrape» og «Gå gjennom produktene» åpner riktig produktside, skip-lenken «Gå til Denne uken» vises med Tab, Enter flytter til seksjonen og neste Tab fokuserer «Gå gjennom produktene» (Safaris innstilling for Tab på lenker måtte slås på), produkt 10040 viser «produkt 1 av 1 uten prognose», Testbedrift B viser uke 44 og gir ingen treff på Isskrape og Strøsand, og produktlisten ser riktig ut ved 390 og 320 px uten synlig avklipping i kortene.
- **Uavklart:** (1) ↓ fra søkefeltet flyttet ikke synlig fokus til Isskrape, heller ikke ved «iss»; ↑ førte fokus tilbake til søkefeltet. (2) Ved 320 px kunne hele siden flyttes sidelengs i Safaris responsive designmodus, særlig produktsiden. (3) «Produktoversikt» i toppmenyen fra en produktside åpnet oversikten øverst. (4) VoiceOver leste topptekst og navigasjon, men ikke hele leserekkefølgen gjennom «Denne uken», listen og produktsiden. (5) Den ekte iPhone 13 er ikke prøvd, heller ikke zoom i felt. (6) Sidelengs rulling er ikke verifisert separat ved alle bredder.
- **Ikke meldt og derfor fortsatt ikke testet i Safari:** at Tab fra søkefeltet med skriptet av går rett til treffet og at Enter åpner det, Tab gjennom toppmeny, søkefelt og produkter, og rulleposisjonen i listen etter et klikk (ikke tilbakeknappen).

**Hva som ble undersøkt (Chrome 120 over DevTools-protokollen, utenfor repoet, lokal server mot databasen med testdataene; Chrome er ikke Safari, ikke WebKit og ikke den ekte telefonen). Ingen kode eller tester ble endret.**

| # | Punkt | Undersøkelse | Klassifisering | Status |
|---|---|---|---|---|
| 1 | ↓ flytter ikke synlig fokus | Mus i feltet, «iss», ↓ med ekte tastetrykk ved 1280 px og 390 × 844 med berøring: fokus står på Isskrape (`/produkter/10007/`), `:focus-visible` gjelder, 3 px blå ring (skjermbilde sett), ↑ går tilbake til feltet. `app.js`, malene og fokusstilen er uendret siden `84968a0`, og i første Safari-test (28.11) ble «↓ med synlig fokus og Enter» meldt bestått. | Ikke en bekreftet feil. Ikke reprodusert i Chrome. Mulig Safari-spesifikk: forskjellen mellom de to Safari-rundene er innstillingen for Tab på lenker, som nå måtte slås på. Dette er en hypotese, ikke en målt årsak. | Åpen. Trenger ny kontroll i Safari. |
| 2 | Siden kan flyttes sidelengs ved 320 px | Ved 320, 390, 820 og 1280 px ble alle sidene målt: oversikten, `?sok=zzzz`, `?sok=iss` og alle produktsidene (A 33 sider, B 35 sider) og innloggingssiden. `scrollWidth` er lik visningsbredden overalt, og ingen element ligger utenfor synsfeltet uten en rulleramme rundt seg (0 funn av 12 kjøringer). Også 280 px er uten overflyt. Ved 240 px flyter fremdriftslinjen på produktsidene til Testbedrift B over (8 segmenter à 28 px, siden 268 px), og ved 200 px flyter toppteksten over; begge er under de 320 px kravet gjelder. | Ikke bekreftet i appen. Kan ikke skilles fra Safaris designmodus eller WebKit uten Safari. Diagrammet har en egen vannrett rulleramme (bevisst, AD-11; bredde fra `min-width` på `svg`), og å dra i den flytter diagrammet, ikke siden. Det kan ligne, men er en hypotese. | Åpen: ikke verifisert i Safari. Ingen rettelse uten en måling. |
| 3 | «Produktoversikt» går til toppen | Å følge en lenke åpner en ny side som starter øverst. Rulleposisjonen i `app.js` gjelder bare listens egen ramme (fra 901 px), og målt i Chrome ved 1280 px er posisjonen i listen den samme (700 → 700 → 700) etter klikk på et produkt og etter toppmenyen. Opp til 900 px har listen ingen ramme, siden ruller, og den lagrede verdien er 0 (BH-3 i byggereviewen og BH2-7 i andre review, begge forkastet). Akseptansekriteriet krever rulleposisjonen «når et produkt velges», ikke ved toppmenyen. | Forventet oppførsel, ikke feil. Ikke ført som feil. | Avklart. En «husk plassen på smal skjerm» ville være en ny funksjon, ikke et krav. |
| 4 | VoiceOvers leserekkefølge | Tilgjengelighetstreet i Chrome ved 390 × 844 viser rekkefølgen i HTML, som er rekkefølgen VoiceOver følger: oversikt: skip-lenke, `banner` med `navigation` «Hovedmeny», `navigation` «Produkter» (overskrift 2, `search`, `status`, tre grupper med overskrift 3 og kort som lenker), så `main` «Denne uken» (overskrift 1, trinn, «Start med Isskrape», «Slik leser du tillitsmerket»); produktside: skip-lenke «Gå til produktet», topptekst, listen, så `main` «Valgt produkt» (overskrift 1, `navigation` «Forrige og neste produkt», fire paneler som regioner med overskrifter). Dette er den rekkefølgen akseptansekriteriet og EXPERIENCE.md krever (topptekst, innstillingslinje, liste, produkt). Opp til 900 px vises produktområdet først mens HTML-rekkefølgen er listen først; det er en beslutning i EXPERIENCE.md (rad om tastatur og tilgjengelighet) og DESIGN.md, og skip-lenken er avbøtingen. Det er en kjent spenning mot WCAG 1.3.2 og 2.4.3 som er bevisst valgt, ikke en ny feil. Overskriftsnivået (liste h2 før `main` h1) ble forkastet som AA2-4 i andre review. | Strukturen er kontrollert og følger spesifikasjonen. Hva VoiceOver faktisk leser opp, er ikke kontrollert. | Åpen: VoiceOver på oversikt og produktside. |
| 5 | iPhone 13 og zoom i felt | Uendret. 16 px i søke- og innloggingsfeltene med berøring er målt i Chrome (opprydningen 29.11), ikke på telefonen. En ekte telefon krever LAN-modus (README, `PROGNOSE_LAN_HOST`), som åpner serveren på nettverket og ikke er gjort. | Testbegrensning. | Åpen. |
| 6 | Sidelengs rulling ved alle bredder | Se 2: målt i Chrome ved 320, 390, 820 og 1280 px for alle sider i begge selskapene; ikke i Safari. | Verifisert i Chrome, ikke i Safari. | Chrome-delen lukket, Safari-delen åpen. |

**Feil i min egen prøve (ikke i appen).** En første prøve av punkt 3 ved 390 px rullet produktsiden til 1500 px og klikket på toppmenyen, som ikke ligger fast og dermed lå utenfor synsfeltet; klikket traff ingenting, og siden sto igjen på 1500 px. Det ble ikke ført som funn. Brukerens egen observasjon (toppen) stemmer med at menyen står øverst og at en ny side starter øverst.

**Kontroller for å skille hypotesene i Safari (for brukeren, ikke utført av meg).**
- Punkt 1: skriv `iss` i søkefeltet, trykk ↓, og skriv `document.activeElement` i konsollen i Web Inspector (Utvikle → Vis Web Inspector); er den lenken til Isskrape, flyttet skriptet fokus og det er bare ringen som ikke vises. Gjenta med Safaris innstilling for Tab på lenker slått på og av, og i et vanlig vindu i stedet for responsiv designmodus.
- Punkt 2: ved 320 px skriv `[document.documentElement.scrollWidth, innerWidth]` i konsollen; er tallene like, er det ikke siden som er bredere enn skjermen, og flyttingen er diagrammet eller designmodusen.

**BMAD.** Ingen kode, test eller spesifikasjon ble endret, så verken `bmad-build` eller `bmad-code-review` ble kjørt i denne runden; ingen underagenter ble brukt. Den originale sensorveiledningen ligger fortsatt ikke i repoet; bare sammendraget i `review-sensorveiledning.md` og lærerens tilbakemelding på PRD-en (4.4 og NFR-6: ingenting overlapper og alt nås med tastatur ved smale bredder) er brukt som grunnlag.

**Fortsatt åpent (manuelt).** Safari: ↓ med synlig fokus (punkt 1), sidelengs flytting ved 320 px (punkt 2), Tab fra søkefeltet med skriptet av, Tab gjennom topptekst, søkefelt og produkter, og rulleposisjonen etter klikk i listen; VoiceOvers opplesning på oversikten og produktsiden; iPhone 13 (zoom i felt). Historiske avvik er bevart som før.


## 2026-11-29 – Oppfølging i Safari: pil ned med synlig fokus og målingen ved 320 px (Story 2.11; NFR-6, NFR-11; DR-9)

**Hva brukeren meldte (Safari på Mac; versjon og om innstillingen for Tab på lenker var på eller av ble ikke meldt).**
- **Tastaturnavigasjon: bestått.** Søk på «iss», ↓ to ganger gir blå fokusramme på Isskrape, og Enter åpner riktig produkt (10007).
- **320 px:** konsollen viste `[321, 321]` for `scrollWidth` og `innerWidth`, altså ingen overflyt i dokumentbredden på måletidspunktet. Sidelengs bevegelse ble likevel observert i responsiv designmodus, og årsaken er ikke bekreftet.

**Vurdering.**
- **↓:** punktet «ikke synlig fokus» fra samme dag er ikke lenger observert, og koden er uendret, så det finnes ingen kodefeil å rette. Det er ikke avklart hvorfor første runde ikke viste fokus: meldingen sier at ↓ ble trykket to ganger, og sier ikke om ett trykk alene viste ringen eller om noen innstilling ble endret. Hypotesen om Tab-på-lenker-innstillingen er derfor hverken bekreftet eller avvist. Én ↓ med ett synlig treff flytter fokus til treffet, og en ↓ til flytter ingenting, siden det ikke finnes et neste produkt (kontrollert i koden og i Chrome); det forklarer ikke noen forskjell mellom ett og to trykk, så årsaken til den første observasjonen står ukjent. Punktet regnes som bestått i Safari for tastaturnavigasjonen, med dette forbeholdet.
- **320 px:** `[321, 321]` stemmer med målingene i Chrome (ingen dokumentoverflyt ved 320, 390, 820 og 1280 px, og 0 elementer utenfor synsfeltet uten rulleramme). Målingen sier at siden ikke var bredere enn visningen da den ble tatt, men den utelukker ikke en bevegelse som skyldes designmodusen (som viste 321 og ikke 320 px), diagrammets egen vannrette rulleramme eller en kort bevegelse under en dra-handling som ikke gir noen vedvarende bredde. Ingen kodeendring er begrunnet, siden ingen overflyt er målt, verken i Chrome eller i Safari. En mulig tiltaksendring (for eksempel `overscroll-behavior-x` på diagrammets ramme) er ikke gjort og ville ikke vært verifisert.
- **Ikke endret:** kode, tester, README. Ingen `bmad-build` eller `bmad-code-review` ble kjørt, og ingen underagenter ble brukt.

**Fortsatt åpent.** Sidelengs bevegelse i Safaris designmodus ved 320 px (årsak ukjent; en ny måling mens bevegelsen skjer, eller en prøve i et smalt vanlig vindu og på den ekte iPhonen, ville skille designmodusen fra appen); Tab fra søkefeltet med skriptet av og Tab gjennom topptekst, søkefelt og produkter; rulleposisjonen etter klikk i listen; VoiceOvers opplesning gjennom «Denne uken», listen og produktsiden; iPhone 13 (zoom i felt). Safari-versjonen er ikke meldt. Historiske avvik er bevart som før.


## 2026-11-29 – Manuelle kontroller på iPhone 13 og status for avslutning av story 2.11 (FR-24, NFR-6, NFR-11; DR-9)

**Hva brukeren meldte.**
- **iPhone 13: bestått.** Innlogging på Testbedrift A; søk etter «iss» viser Isskrape; ingen synlig automatisk zoom i søkefeltet; Isskrape åpnes riktig og produktsiden vises uten avkuttet innhold; sidelengs bevegelse går tilbake av seg selv når fingrene slippes; Safaris tilbakepil bevarer rulleposisjonen i produktlisten.
- **Safari på Mac, allerede ført (ikke gjentatt):** tastaturnavigasjon med ↓ to ganger og Enter, og bredden `[321, 321]` uten dokumentoverflyt på måletidspunktet.
- **Brukeren oppgir som fortsatt ikke fullt verifisert:** hele VoiceOver-leserekkefølgen og enkelte tastaturkontroller med JavaScript deaktivert.
- **Ikke meldt:** iOS-versjonen og Safari-versjonen, og hvordan telefonen nådde serveren.

**Hva dette lukker, og hva det ikke lukker.**
- **Zoom i felt (punktet fra story 1.8 og rettelsen av 15 px):** ingen synlig automatisk zoom i søkefeltet på den ekte telefonen, i tråd med at feltet nå er 16 px på berøringsskjerm (målt i Chrome 29.11). Det er en observasjon uten måling; innloggingsfeltene er ikke meldt særskilt (brukeren logget inn, men zoom der er ikke nevnt), så punktet fra story 1.8 står åpent for dem.
- **Sidelengs bevegelse ved 320 px:** på telefonen går bevegelsen tilbake av seg selv når fingrene slippes, og på Mac er `scrollWidth` lik `innerWidth` (321). Det passer med at siden ikke er bredere enn visningen og at bevegelsen er den elastiske tilbakefjæringen, men det er ikke bevist hvorfor designmodusen viste bevegelse, så årsaken står som sannsynlig og ikke bekreftet. Ingen feil er målt, og ingen kodeendring er begrunnet.
- **Rulleposisjon i listen:** Safaris tilbakepil bevarer posisjonen på telefonen. Under 901 px har listen ingen egen ramme og `app.js` lagrer 0, så dette er Safaris egen gjenoppretting av siden og ikke `app.js`. Rulleposisjonen etter et *klikk* i listen i en bred Safari-visning (der `app.js` gjør jobben) er fortsatt ikke meldt og er kontrollert bare i Chrome.
- **Produktsiden uten avkuttet innhold** på telefonen støtter NFR-6 og lærerens punkt 4.4 for én side på én enhet; de andre produktsidene og enhetene er målt bare i Chrome.

**Vurdering av om story 2.11 kan avsluttes (statusen er allerede `done` etter fletting av PR #54, #55 og #56).** Ja, med forbehold, og statusen står uendret. Grunnlaget: alle akseptansekriterier er dekket av tester og kontroll i en ekte nettleser; to uavhengige BMAD Code Review; NFR-11 for søkeresultatet er hørt i VoiceOver; og Safari på Mac og iPhone 13 har bestått de meldte kontrollene. Det er ingen kjent kodefeil som er åpen. Forbehold som følger storyen og ikke er lukket:
1. VoiceOvers opplesning gjennom «Denne uken», listen og produktsiden (strukturen er kontrollert i tilgjengelighetstreet i Chrome og følger EXPERIENCE.md; opplesningen er ikke hørt).
2. Tastaturkontroller med skriptet slått av i Safari: Tab fra søkefeltet rett til treffet og Enter, og Tab gjennom topptekst, søkefelt og produkter (kontrollert bare i Chrome).
3. Rulleposisjonen etter klikk i listen i en bred Safari-visning (`app.js`).
4. Zoom i innloggingsfeltene på telefonen (punktet fra story 1.8).
5. Safari- og iOS-versjonene er ikke meldt; årsaken til den sidelengse bevegelsen i designmodusen er ikke bekreftet.
6. De historiske avvikene er uendret: én commit for rettelsene fra første review, underagenter som ikke kunne kjøres synkront og med ubekreftet modell, byggets første review inline, og den originale sensorveiledningen som ikke ligger i repoet (bare sammendraget er brukt).
Dette er manuelle verifikasjoner som gjenstår, ikke kjente feil; de bør ikke regnes som bestått før de er meldt.

**Ikke endret:** kode, tester og README. Ingen `bmad-build` eller `bmad-code-review` ble kjørt, og ingen underagenter ble brukt.


## 2026-11-29 – Avslutning av story 2.11: dokumentasjons-PR #57 og CI (DR-9)

**Brukerens beslutning.** Brukeren godkjente avslutningen av story 2.11 med forbeholdene over og ba om én dokumentasjons-PR med commit, push, kontroller og fletting når CI er grønn. Story 2.11 var allerede `done` (PR #54 til #56); avslutningen endrer ikke statusen og lukker ingen av forbeholdene.

**Commit, PR og CI.**
- Grenen `docs/story-2-11-manuelle-tester` fra `main` (`c5ab858`) fikk én dokumentasjonscommit, `562dde9`, med syv filer (QA-logg, arbeidslogg, KI-styringslogg, statustabell, spesifikasjonen, sesjonsloggen og `issues.md`). Personvernskanning av diffen: ingen lokale stier, e-postadresser, nøkler eller nettverksadresser. Pushet over SSH.
- PR #57 (`Dokumentasjon: manuelle tester og avslutning av story 2.11`) mot `main`. Jobben «Tests and Ruff» (kjøring 46279465366) bestod på `562dde9` på 1 min 10 s, og PR-en var `MERGEABLE` og `CLEAN`. Jobben «Setup on Windows without Docker» ble ikke kjørt, fordi arbeidsflyten bare utløses av PR-er som endrer `src/**`, arbeidsflyten selv, `pyproject.toml`, `uv.lock` eller `.python-version`, og denne PR-en endrer bare dokumentasjon; Windows-kjøringen er derfor ikke «bestått», men ikke aktuell.
- Etter denne commiten kommer én commit til med den maskerte sesjonseksporten. CI kjøres på nytt på siste commit før fletting. Flettingen (lokalt med `--no-ff` og noreply-adressen, push av `main` over SSH) og flettecommitens hash kan ikke stå i en fil i selve PR-en; de står i git-historikken og på GitHub, og sluttkontrollen (lokal `main` lik `origin/main`, rent arbeidsområde) er rapportert i chatten og ikke i en commit.

**Sesjonseksport.** Brukeren kjørte `/export` kl. 17:38 (filnavnet var `2-11-2026-29.txt`); filen er flyttet ut av prosjektroten, maskert og lagt som `.logs/mounia-03/sessions/2-11-2026-11-29.txt` (navnet følger mønsteret til de tidligere eksportene). Maskert: prosjektmappen (`<project-root>`), stier i arbeidsmappen for midlertidige filer (`<scratchpad>`), noreply-adressen (`<noreply-adresse>`) og brukernavnet i stier. Kontrollert etter maskeringen uten treff på hjemmemappe, e-postadresser, nøkler, tokens eller andre IP-adresser enn `127.0.0.1`. Testpassordene fra README (seed-data, offentlige i README) står som i de tidligere eksportene. Originalen ligger utenfor repoet og er ikke committet. Eksporten dekker økten til eksporttidspunktet og dermed ikke flettingen av PR #57 eller sluttkontrollen.

**Fortsatt åpent (uendret).** VoiceOvers leserekkefølge og opplesning; tastaturkontroller med skriptet av i Safari; rulleposisjon etter klikk i en bred Safari-visning; zoom i innloggingsfeltene på iPhone (story 1.8-punktet); Safari- og iOS-versjon ikke meldt og årsaken til bevegelsen i designmodusen ubekreftet. Historiske avvik er bevart som før.

## 2026-11-29 – Forklaringen på produktsiden (Story 2.12; FR-26, FR-27, SM-6, NFR-6, UX-DR31)

*Første bygg. Teksten ble skrevet om etter brukerens manuelle test; se «Omskriving etter manuell test» under. Testnavnene og tallene her gjelder første bygg og er bevart som historikk.*

**Kontrollene.** `uv run pytest`: 1507 bestått og 1 hoppet over (Docker-testen), mot 1380 bestått i CI ved start (127 nye tester). `ruff check`, `ruff format --check` og `makemigrations --check` er rene. Testene som dekker kravene:

| Krav | Test | Hva den viser |
|---|---|---|
| FR-26, UX-DR31 | `test_the_demo_product_has_the_example_of_the_catalogue` | Teksten for Strøsand 25 kg er eksempelet i EXPERIENCE.md, lest fra fila, med no-break space lest som mellomrom |
| FR-26 | `test_each_template_has_a_snapshot` (33), `test_every_template_has_a_snapshot` | Hver av de 21 malene har minst én eksakt tekst; en mal uten snapshot feiler |
| FR-26 | `test_the_same_result_gives_the_same_text`, `test_the_sentences_come_in_the_order_of_fr_26`, `test_the_sentences_keep_their_order_when_every_part_is_there` | Samme resultat gir samme tekst, og rekkefølgen holder med alle delene til stede og uten prognose |
| FR-27, SM-6 | `test_every_number_of_a_snapshot_case_is_allowed`, `..._a_reference_example_is_allowed` (47 eksempler, tre innstillingssett hver), `..._every_reference_product_is_allowed`, `..._every_seed_product_is_allowed` (62) | Hvert tall i teksten er et tillatt tall for produktet; den tillatte mengden lages i testen fra resultatet, ikke fra forklaringens egne verdier |
| FR-27 | `test_the_text_leaves_out_sales_figures_and_the_weeks_of_the_calculation`, `test_the_year_stands_only_next_to_a_week_of_another_year`, `test_the_explanation_names_a_year_only_on_a_week_of_another_year` | Ingen salgstall og ingen ukenummer fra beregningsukene; årstall bare ved uker i et annet år enn siste datauke, uke 1 inkludert |
| AD-5 | `test_every_template_is_filled_from_named_placeholders` | Ingen sifre i malene, bare navngitte plassholdere som `explanation_values` lager |
| FR-27, NFR-11 | `test_the_explanation_is_the_last_panel_and_has_the_text_of_the_example`, `test_a_product_without_a_forecast_has_the_explanation_of_the_missing_forecast` | Panelet «Forklaring» er det siste, under arbeidsarket, med én `h2` og ett avsnitt |

Spørringene per side er uendret (`test_the_page_makes_the_same_number_of_queries_for_50_products_of_104_weeks` består), og en annen bedrifts produkt gir fortsatt «Siden finnes ikke».

**Mutasjon.** Ett ulovlig tall («Salget var 31 i uke 42») ble lagt i malen for ukeprognosene, og tallkontrollen feilet både for demoproduktet og for et rent produkt. Det er ikke kjørt noen full mutasjonskjøring som i story 2.9 til 2.11.

**Layout.** To sider fra Testbedrift A (10012 med prognose og 10040 uten) ble lagret fra testklienten med det ekte stylesheetet og åpnet i Chrome (gammel hodeløs modus). Sidens rullebredde er lik vinduets, og panelet ligger innenfor skjermen ved 320 × 640, 390 × 844, 820 × 1180 og 1366 × 768 (8 målinger, ingen sidelengs rulling). Panelet er høyest ved 320 px (522 px for 10012). Skjermbildene er ikke sett på; det er bare bredder målt.

**Ikke gjort (føres som åpent).** Safari på Mac, den ekte iPhone 13 og VoiceOver er ikke kontrollert; de er brukerens. Sensorveiledningen ligger ikke i repoet og er ikke lest; bare `review-sensorveiledning.md` er brukt, og det er uverifisert mot originalen. Lærerens tilbakemeldinger på Canvas er bare kjent gjennom PRD-ens endringslogg og filene `extract-teacher-feedback.md`, `reconcile-teacher-feedback.md` og `tilbakemelding-prd.md` (punkt 4.2 og punktene om forklaringen).

## 2026-11-29 – Feil i KI-generert kode og tekst fra byggingen av story 2.12 (DR-9)

| Funnet av | Feil | Rettelse |
|---|---|---|
| Claude ved gjennomlesing av hver tekst | Uten prognose sa teksten om gamle data «så prognosen bygger på gamle data», som er selvmotsigende | Egen mal `old_data_no_forecast` uten den leddsetningen |
| `test_every_number_of_every_seed_product_is_allowed` og fire andre | Tallregexen leser «89,00» uten minustegn, men den tillatte mengden hadde «−89,00» (negativt regnestykke) | Testen fjerner minustegnet fra den tillatte mengden |
| `test_every_template_has_a_snapshot` | Malen for uvanlige uker uten prognose hadde ingen snapshot | Et eget tilfelle (10 uker, vindu 12) og et snapshot |
| Ruff (`ISC004`, 15 steder) | Sammensatte strenger uten parenteser i snapshot-listen | Parenteser rundt hver sammensatt streng |
| Claude, målingen i Chrome | `timeout` finnes ikke på macOS, så første måling ga ingen svar; ingen feil i appen | Målingen kjørt uten `timeout` |
| Claude, første test av rekkefølgen | To forventninger i testen var feil (uke 10 i stedet for uke 45, og en manglende `confidence_other`); koden hadde rett | Teksten ble lest for hånd, og testen rettet |
| Claude, prompten til en gransker | Feil sti til diff-fila (skråstrek i stedet for bindestrek) | Rettet med en melding til granskeren før den leste |

## 2026-11-29 – BMAD Code Review av story 2.12 (DR-9)

Tre uavhengige, skrivebeskyttede underagenter (Blind Hunter, Edge Case Hunter, Verification Gap) leste diffen av `src` og `tests` (41 kB). Etter sammenslåing ble det 13 funn: fem rettet, åtte forkastet med begrunnelse, ingen utsatt. Hele tabellen med dom og bevis står i «Review Triage Log» i [spesifikasjonen](../_bmad-output/implementation-artifacts/spec-2-12-explain-each-forecast-in-plain-norwegian.md).

| Funn | Dom | Rettelse |
|---|---|---|
| Uten prognose navngis ikke uvanlige uker som innstillingen holder utenfor (Blind og Edge) | medium | `left_out_unusual` for alle produkter med utelatte uvanlige uker; snapshot og rekkefølgetest |
| Et notat uten mal kan utelates uten feil | medium | `NOTE_KEYS` gir `KeyError`, som tekstene til notatene; test |
| Åpninger for «færre enn 12» og «færre enn 100 gyldige uker» er ikke låst | medium | to tilfeller og to snapshots |
| Rekkefølgen er bare testet for demoproduktet | medium | tester for et produkt med alle delene og to uten prognose |
| Tynn dekning av siden og av plassholdernavnene | medium | skjermtest for produkt uten prognose og test av plassholderfeltene |

De forkastede er blant annet at forklaringen er ett avsnitt med gjentakelser (som eksempelet i EXPERIENCE.md), at scenariosetningen ikke nevner uker (ordlyden er eksempelet), og at tallkontrollen er en mengdekontroll (slik storyen definerer den). Etter rettelsene: 1507 bestått og 1 hoppet over.

## 2026-11-29 – Manuell test av story 2.12 og omskriving av forklaringen (FR-26, FR-27, SM-6, UX-DR31; DR-9)

*Erstattet samme dag: brukeren ba etterpå om at de opprinnelige kravene går foran, og den kravtro teksten er gjenopprettet (se «Gjenoppretting av de opprinnelige kravene» nederst). Dette avsnittet er bevart som historikk; testnavnene og tallene gjelder fire-delersversjonen.*

**Brukerens manuelle test (Safari på Mac og iPhone 13, meldt av brukeren).** Bestått: panelet «Forklaring» vistes riktig uten avkuttet innhold, Strøsand 25 kg viste bestillingsforslaget 11, og Snøskuffe aluminium forklarte riktig hvorfor prognosen mangler. Forbedring: forklaringene var for lange og tekniske for personer uten prognosekunnskap. Versjonene av Safari og iOS er ikke oppgitt i meldingen og er ikke ført her.

**Omskrivingen.** Fire deler («Hva anbefaler Prognose?», «Hvorfor?», «Hvor sikkert er forslaget?», «Hva bør du gjøre?»), 25 maler, kortere og uten det arbeidsarket viser. Strøsand 25 kg: 95 ord mot 125 i første bygg; ingen tekst blant testtilfellene er over 125 ord (testen har den grensen).

**Kontrollene.** `uv run pytest`: 1604 bestått og 1 hoppet over (Docker-testen); `ruff check`, `ruff format --check` og `makemigrations --check` er rene.

| Krav eller ønske | Test | Hva den viser |
|---|---|---|
| FR-26, UX-DR31 | `test_the_demo_product_has_the_example_of_the_catalogue` | De fire delene for Strøsand 25 kg er eksempelet i EXPERIENCE.md (lest fra fila; det er en konsistenskontroll, ikke et uavhengig bevis) |
| Ønsket 29. nov. | `test_every_product_has_the_four_parts_in_order`, `test_the_sentences_come_in_the_four_parts`, `test_the_sentences_keep_their_order_when_every_part_is_there`, `test_the_action_follows_the_label` | De fire spørsmålene i rekkefølge for alle tilfeller; handlingen følger tillitsmerket (høyt, middels, lavt) |
| Ønsket 29. nov., FR-8 | `test_a_product_without_a_forecast_says_why_and_what_to_do` (3), skjermtest for 10040 | Uten prognose: ingen bestilling kan foreslås, hvorfor, tillitsmerket lavt, brukeren bestemmer, og når en prognose kommer |
| FR-26 | `test_every_active_warning_and_note_is_in_the_text` (alle tilfeller) | Hvert aktivt varsel og notat er navngitt |
| FR-26 | `test_each_template_has_a_snapshot` (37), `test_every_template_has_a_snapshot` | Hver av de 25 malene har en eksakt tekst |
| Ønsket 29. nov. | `test_the_text_is_short_and_plain`, `test_the_text_does_not_repeat_the_worksheet`, `test_many_weeks_left_out_are_not_listed_so_the_text_stays_short` | Setninger på høyst 22 ord, ingen gjentatt setning, ingen faguttrykk fra en liste, ingen tall som bare arbeidsarket viser, og lange lister over uker er forkortet |
| FR-27, SM-6 | `test_every_number_of_a_snapshot_case_is_allowed` (27), `..._a_reference_example_is_allowed`, `..._every_reference_product_is_allowed`, `..._every_seed_product_is_allowed` (62) | Hvert tall er et tillatt tall; mengden lages i testen fra resultatet og er snevrere enn FR-27 |
| Kanttilfelle | `test_the_unusual_weeks_sentence_is_true_only_when_a_used_week_is_unusual` | Setningen om uvanlige uker som er tatt med, står bare når uka er brukt i prognosen |

**Mutasjon.** To ulovlige tall («Salget var 31» og «I uke 43») lagt i malen for bestillingsgrunnlaget ble begge fanget av tallkontrollen. Ingen full mutasjonskjøring.

**Layout.** To sider (10012 med prognose og 10040 uten) ble målt på nytt i Chrome (gammel hodeløs modus) med det nye stylesheetet ved 320, 390, 820 og 1366 px: rullebredden er lik vinduets og panelet ligger innenfor skjermen (8 målinger, ingen sidelengs rulling). Skjermbilder er ikke sett.

**BMAD Code Review av omskrivingen.** To skrivebeskyttede underagenter (feil og kanttilfeller; krav, lærerens tilbakemelding og testhull). 14 funn etter sammenslåing: sju rettet, to dokumentert, fem forkastet med begrunnelse (hele tabellen i «Review Triage Log», pass 2, i [spesifikasjonen](../_bmad-output/implementation-artifacts/spec-2-12-explain-each-forecast-in-plain-norwegian.md)). De viktigste rettelsene: en usann setning om uvanlige uker utenfor vinduet (også i eksempelet), lister over utsolgte uker uten grense, svake tester mot gjentakelse og klønete tekst ved lager 0. Granskerne kunne ikke kjøre skjermtestene samtidig fordi testdatabasen var i bruk; alt ble kjørt etter at begge var ferdige.

**KI-feil i omskrivingen (DR-9).**

| Funnet av | Feil | Rettelse |
|---|---|---|
| Granskeren for kanttilfeller | Claude lot setningen «Uker med uvanlig høyt salg er tatt med» stå for alle produkter med en uvanlig uke de siste 12 ukene, også når uka ligger utenfor vinduet i glidende gjennomsnitt (Strøsand 25 kg, eksempelet) | Setningen bare når en brukt uke er uvanlig; eksempelet rettet |
| Begge granskerne | Listene over utsolgte og utelatte uker var uten grense, og testen mot gjentakelse av arbeidsarket gjaldt bare demoproduktet | `MAX_WEEKS_NAMED`; snevrere tillatt mengde i tallkontrollen for alle produkter |
| Granskeren for kanttilfeller | «dekker de 0 på lager» og «trengs det 2 til» ved lager 0 | Nye ordlyder og snapshots for lager 0 |

**Avvik fra kravene (ført, ikke skjult).** Rekkefølgen i FR-26 og akseptkriteriet er erstattet av de fire delene etter brukerens ønske; bestillingsregnestykket er én setning, og uker dekning, scenarioer og ukeprognoser er bare i arbeidsarket. PRD-en er uendret; `epics.md` har en merknad. Mockupen `konsept-d-kombinert.html` har fortsatt den gamle teksten. «gyldige uker», «salgshistorikk», «nytt nivå» og «faktor» er igjen i teksten fordi de kommer fra årsaken til tillitsmerket som tillitspanelet deler.

**Ikke gjort.** Den nye teksten er ikke sett i Safari på Mac og iPhone 13 (brukerens kontroll). Sensorveiledningen ligger ikke i repoet og er ikke lest; bare `review-sensorveiledning.md` er brukt, og det er uverifisert mot originalen. Lærerens tilbakemelding er lest for punkt 4.2 og punktene om forklaringen og gjennom avstemmingen `reconcile-tilbakemelding-prd.md`, ikke i sin helhet.

## 2026-11-29 – Gjenoppretting av de opprinnelige kravene i story 2.12 (FR-26, FR-27, SM-6, UX-DR31; DR-9)

**Instruksen.** Brukeren ba om at FR-26, FR-27, `epics.md`, PRD-en og lærerens tilbakemelding går foran ønsket om enklere tekst, at hele lærertilbakemeldingen leses, at påkrevd rekkefølge, regnestykker, uker dekning, scenarioer og Strøsand-eksempelet gjenopprettes, og at PRD-en og `epics.md` ikke endres.

**Kravkontroll.** Lærerens tilbakemelding er lest i sin helhet (`tilbakemelding-prd.md`) sammen med avstemmingen `reconcile-tilbakemelding-prd.md`. Relevant for forklaringen: 4.2a og 4.2b (tillatte tall og plassholdere, oppfylt: tallkontrollen og de navngitte plassholdere er testet), G2 (regnestykket og ukene 1 til 3 er tillatt i FR-27 og ikke trimmet bort) og I-3 (brukeren kan følge bestillingsregnestykket for hånd). Tabellen med hvert akseptkriterium og testen som dekker det står i «Requirements check» i [spesifikasjonen](../_bmad-output/implementation-artifacts/spec-2-12-explain-each-forecast-in-plain-norwegian.md). FR-28, FR-9 og FR-17b er ikke bygd, som storyen sier. **Uverifisert:** sensorveiledningen ligger ikke i repoet; bare `review-sensorveiledning.md` er lest.

**Kontrollene.** `uv run pytest`: 1513 bestått og 1 hoppet over (Docker-testen); `ruff check`, `ruff format --check` og `makemigrations --check` rene. Tester som dekker kravene: `test_the_demo_product_has_the_example_of_the_catalogue` (eksempelet lest fra den originale fila), `test_the_sentences_come_in_the_order_of_fr_26` og `..._keep_their_order_when_every_part_is_there`, `test_each_template_has_a_snapshot` (35) og `test_every_template_has_a_snapshot` (21 maler), `test_every_number_of_...` (snapshot-tilfellene, 47 regnearkeksempler i tre innstillingssett, produktene i regnearket og alle 62 seed-produkter), `test_every_template_is_filled_from_named_placeholders`, `test_the_order_calculation_and_the_scenarios_stay_in_the_text` (ny), `test_a_product_with_one_valid_week_reads_in_the_singular` (ny), og to skjermtester.

**Mutasjon.** To ulovlige tall («Salget var 31» og «I uke 43») lagt i malen for uker dekning ble begge fanget av tallkontrollen på den gjenopprettede koden.

**Layout.** To sider (10012 og 10040) målt på nytt for den gjenopprettede teksten i Chrome (gammel hodeløs modus) ved 320, 390, 820 og 1366 px: rullebredden er lik vinduets og panelet ligger innenfor skjermen (8 målinger, ingen sidelengs rulling). Panelet er høyest ved 320 px (522 px for 10012). Skjermbilder er ikke sett.

**Review.** Ingen ny runde med underagenter: koden er den som tre skrivebeskyttede granskere gjennomgikk (13 funn, fem rettet, åtte forkastet), pluss to tester. Funnene fra runde to (fire-delersteksten) er sortert på nytt i spesifikasjonen: begrensningen på listen over uker og setningen om uvanlige uker gjelder ikke, fordi FR-26 ber om hvilke uker som er utelatt og eksempelet fastsetter setningen; lager 0 og entall er dekket av nye tester.

**Kjente begrensninger (ført, ikke skjult).** Teksten er lang for et produkt med mange utsolgte uker (143 ord ved 59 uker), fordi FR-26 krever at hver utelatt uke navngis; arbeidsarket lister de samme ukene. Teksten for Strøsand 25 kg er 125 ord og mer teknisk enn brukeren ønsker (glidende gjennomsnitt, sikkerhetsmargin, uker dekning), fordi eksempelet i EXPERIENCE.md og storyens akseptkriterium fastsetter ordlyden. En enklere tekst der krever at brukeren endrer eksempelet og storyen; det er ikke gjort.

**KI-feil (DR-9).** Fire-delersversjonen ble bygd på en instruks som stred mot FR-26, akseptkriteriene og lærerens I-3; Claude påpekte spenningen og førte den som avvik, men la en merknad i `epics.md` uten å spørre først. Merknaden er fjernet etter den nye instruksen (`epics.md` er som på `main`).

**Ikke gjort.** Safari på Mac og iPhone 13 er ikke kontrollert for den gjenopprettede teksten (brukerens kontroll). Sensorveiledningen er uverifisert.

## 2026-11-29 – Pull request #58, CI og fletting av story 2.12 (DR-9)

**PR #58.** Åpnet fra `story/2-12-explain-each-forecast-in-plain-norwegian` etter brukerens godkjenning; to commits (kode, tester og dokumentasjon; sesjonslogg og `issues.md`). Før commit: `ruff check`, `ruff format --check` og `makemigrations --check` rene, 1513 bestått og 1 hoppet over lokalt, og en gjennomgang av endringene etter lokale stier og personopplysninger uten treff.

**CI på PR-en.** «Tests and Ruff» bestått (1514 bestått, `ruff check` og `ruff format --check` rene) og «Setup on Windows without Docker» bestått. GitHub: `MERGEABLE`, `CLEAN`. Én test mer enn lokalt, fordi Docker-testen kjører i CI.

**Fletting.** Etter brukerens godkjenning ble det kontrollert at siste CI var grønn og at PR-en kunne flettes uten konflikter; PR #58 ble flettet med `gh pr merge --merge` (flettecommit `279a93e`). CI på `main` (kjøring 46297969163): «Tests and Ruff» bestått, 1514 bestått og Ruff ren. Lokal `main` er lik `origin/main`, og arbeidskopien var ren. Sprintstatus for 2-12 er `done`.

**Avvik og forbehold (bevart).**
- Klokkeslettene «19:35» og «20:30» i overskriftene til sesjonsloggen og `last_updated` i sprintstatus (19:40 og 20:30) var anslag og stemte ikke med klokka; faktisk klokkeslett var omtrent 19:20 til 19:58. `last_updated` er rettet til 19:58; sesjonsloggens overskrifter er ikke endret etter commit, og feilen står her.
- Original sensorveiledning ligger ikke i repoet og er uverifisert; bare `review-sensorveiledning.md` er brukt. Lærerens tilbakemelding er lest i sin helhet.
- Safari på Mac og iPhone 13 er ikke kontrollert for den gjenopprettede teksten (brukerens kontroll). Teksten for Strøsand 25 kg er teknisk fordi eksempelet og akseptkriteriet fastsetter den; en enklere tekst krever en endring av eksempelet og storyen (brukerens beslutning). Lange lister over utsolgte uker gir en lang setning.
- Sesjonseksporten er laget av brukeren (`/export`, filnavnet `2-12-2026-11-29.txt`) og er flyttet ut av prosjektroten, maskert og lagt som `.logs/mounia-03/sessions/2-12-2026-11-29.txt` i en egen commit. Maskert: prosjektmappen (`<project-root>`), arbeidsmappen for midlertidige filer (`<scratchpad>`, `<scratchpad-root>`) og brukernavnet i stier (`<user>`, `<home>`). Kontrollert etter maskeringen uten treff på hjemmemappe, e-postadresser, nøkler, tokens eller IP-adresser. Eksporten har 2 437 linjer, starter ved `/clear` og viser at konteksten ble komprimert underveis (linje 670); det er terminalvisningen slik `/export` gir den. Originalen ligger utenfor repoet og er ikke committet.


## 2026-11-30 – Kravkontroll mot den originale sensorveiledningen og begge lærertilbakemeldingene (DR-5, DR-9, NFR-4)

**Kilder og hva som ble lest.** Claude leste hele den originale veiledningen «Sensorveiledning IBE160 – Del 1 applikasjon og prosess» (høst 2026, 7 sider, 356 562 byte, SHA-256 `a0069856666a32e2e5c886fe1c46ade1d666a99bf800bc42b9e20113adc2e509`, tekst hentet ut med macOS PDFKit fordi `pdftotext` mangler), hele tilbakemeldingen på briefen (`tilbakemelding-product-brief.md`, 2026-10-06) og på PRD-en (`tilbakemelding-prd.md`, 2026-11-12), PRD-ens DR-1 til DR-10 og endringslogg, `epics.md` (Epic 4 og reglene for hver story), `sprint-plan.md`, README, `statustabellen`, KI-styringsloggen, `issues.md` og tidligere kontroller i denne loggen (2026-11-28, story 2.10). Hvor veiledningen ble mottatt fra (for eksempel Canvas) er ikke oppgitt av brukeren og er ikke gjettet.

**Er sammendraget i `review-sensorveiledning.md` troverdig?** Ja. De sju kriteriene, vektene (30/20/15/10/10/10/5), delingen 45/55, terskelverdiene og tidsrammen på 15–20 minutter stemmer med originalen. Ingen retting trengs der. «Minst fem tilfeller i KI-styringsloggen» er gruppens eget krav (DR-5); originalen sier «flere tydelige eksempler». De tidligere forbeholdene om at originalen ikke var lest, er med dette løst for kriteriene, men ikke for det som veiledningen ikke sier (fristen, proposalen).

**Beslutning: PDF-en versjoneres ikke.** Repoet er offentlig og har ingen lisens. Veiledningen er lærerens dokument for sensor, og gruppen har ikke rett til å spre den; sensor har originalen, så en kopi i repoet gir ingen ekstra sporbarhet. En sporbar referanse er bedre: tittel, sidetall, størrelse og SHA-256 over, og denne kontrollen. Filen ligger lokalt i `docs/` og er ekskludert i `.git/info/exclude` (ikke i `.gitignore`, så den ikke ser ut som rot i repoet), slik at `git add docs` ikke tar den med. Kriterienavn og vekter står allerede i `review-sensorveiledning.md`.

### Dokumentert og ikke gjentatt

| Veiledningens krav | Hvor det er dokumentert | Vurdering |
|---|---|---|
| 1. Planlegging brukt og oppdatert | Endringslogger i PRD (12), `epics.md`, arkitektur, UX; sprintplan | Oppfylt, med spor i flere filer |
| 1. Beslutninger og KI-styring | KI-styringsloggen: 53 tilfeller, 26 i planleggingen og 27 i byggingen (epic 1 og 2); D-1 til D-10 i `epics.md` | Oppfylt for epic 1 og 2 |
| 1. Lagrede prompts og KI-økter | 21 maskerte eksporter i `.logs/mounia-03/sessions/` (story 1.1 til 2.12) | Oppfylt for byggefasen. Planleggingsfasen har ingen lagrede prompts, og loggen sier åpent at ingen er rekonstruert |
| 1. Branches og pull requests | 59 PR-er, 58 flettet; hver story på egen gren | Oppfylt |
| 3. Tester, CI, feil i KI-kode | 1514 tester bestått i CI på `main` (kjøring etter flettingen av PR #59 er `success`); QA-loggen har egne oppføringer for byggefeil og reviewfeil per story; mutasjonssjekker | Oppfylt. Ikke kjørt på nytt i dag |
| 4. Designspor | `DESIGN.md`, `EXPERIENCE.md`, mockuper, arkivert UX | Oppfylt |
| 5. Kode og arkitektur | Arkitekturspinen, Ruff i CI, vakttester for kjernen | Oppfylt, duplisert kode er ikke målt med verktøy (som før) |
| 6. README: forutsetninger med versjoner, kopierbare kommandoer, `.env.example`, testdata, hvordan testene kjøres | README «Kom i gang», «Testbedrifter», «Nøkler og hemmeligheter», «Tester» | Oppfylt |
| 7. Hemmeligheter og artefakter | `.gitignore` dekker `.venv`, cacher, `.env`, `.secret_key`, `.DS_Store`; ingen `.env` i historikken (bare `.env.example`) | Oppfylt |

### Funn som er verifisert i dag

- **Personvern, rask kontroll (ikke den formelle i story 4.4).** Søk i alle spor i `HEAD` og i alle tilføyde linjer i hele historikken (170 613 linjer fra `git log --all -p`) fant null treff på lokale stier med brukernavn, private e-postadresser, skoleadresser, API-nøkler, tokens og private nøkler. Treffene i `HEAD` er forklaringstekst («`C:\Users\<navn>`», `runneradmin`) og en testfixtur (`hemmelig-passord`). Forfatteridentitetene i commit-metadata er allerede vurdert 2026-11-16 og er ikke endret. Den formelle skanningen på siste commit gjenstår (story 4.4).
- **Commit-historikk.** 299 commits på 25 dager fra 7. september til 29. november; 262 av dem (88 %) fra 15. november, etter planleggingen. Det er ikke «alt rett før fristen», men tyngdepunktet er i bygging og fordelingen er ujevn. Én bidragsyter dominerer; veiledningen sier at ujevn fordeling alene ikke gir trekk.
- **Kodegjennomgang synlig i pull requestene.** 19 av 59 PR-er har kommentar. Alle story-PR-ene fra #8 (1.1) til #52 (2.10) har en kommentar, men **#54 (story 2.11) og #58 (story 2.12) har ingen**, selv om rutinen (`epics.md`, steg 2) og story 4.3 krever BMAD Code Review-kommentar for hver story. Funnene står i spesifikasjonenes Review Triage Log og her, men sensor ser dem ikke i PR-en.
- **GitHub Issues er tom** (0). Veiledningen godtar «issues eller tilsvarende», og `issues.md` er den tilsvarende lista (KI-styringsloggen, tilfelle 24), men sensor vil se «Issues: 0» først. README må derfor lenke til `issues.md` (story 4.1 krever det).
- **Bilder og video.** Det finnes ingen skjermbilder eller opptak i repoet (søk etter png, jpg, mp4, mov og webm). Veiledningen bruker dem som reservegrunnlag hvis appen ikke lar seg kjøre.

### Mangler og motstridende krav

| # | Funn | Alvorlighet | Handling |
|---|---|---|---|
| 1 | **Epic 3 er ikke bygd.** Briefens kjerneflyt (lærerens tilbakemelding: «juster metode, margin og avvik → se at prognosen endres») kan ikke gjøres i appen ennå, og det er suksesskriteriet «changing them visibly changes the output». Rammer kriterium 2 (20 %) og 3 | Høy | Epic 3 først, M3 er 2. desember. Ingen annen story før den er ferdig |
| 2 | **Oppsettstid.** SM-2 teller 15 minutter fra klonen når forutsetningene er installert. Veiledningen sier at sensor starter på «en ren maskin» og bruker inntil 15–20 minutter, og at hull en vanlig bruker ikke kan løse, er README-feil. Docker Desktop (og WSL 2 på Windows) kan alene bruke mer enn dette. README har ingen vei uten Docker | Høy for kriterium 6 | Story 4.1 må oppgi total tid inkludert forutsetningene (kan måles på macOS), og brukeren bestemmer om README skal beskrive en vei med egen PostgreSQL via `DATABASE_URL`. Arkitekturen (tilfelle 19) tas ikke opp igjen |
| 3 | **Skjermbilder og opptak.** Story 4.1 sier at opptaket er «optional»; veiledningen nevner skjermbilder og video som reserve. Ingenting finnes | Middels | Gjør skjermbildene (login, oversikt, produktside) og et kort opptak til krav i story 4.1, uten personopplysninger (NFR-4) |
| 4 | **Frist.** 8. desember kl. 23.59 kommer fra brukerens melding under sprintplanleggingen (arbeidslogg, 2026-11-19), ikke fra et dokument i repoet. Brukeren har bestemt 2026-11-30 at datoen brukes som **intern arbeidsfrist**, ikke som bekreftet offisiell frist. Lærerens PRD-tilbakemelding (2026-11-12) sier 1. desember, og briefen har ingen dato. Veiledningen oppgir ingen dato | Høy hvis feil | Planlegg etter 8. desember som intern frist. Brukeren bekrefter den offisielle fristen mot Canvas, og kilden føres i PRD-ens endringslogg |
| 5 | **Briefen er ikke oppdatert.** Læreren ber om å oppdatere briefen i repoet, og at fristen settes inn; briefen sier fortsatt «Confirm the final submission deadline». Story 4.3 dekker det, og punktet står åpent i `issues.md` siden 31. oktober | Middels | Behold i story 4.3 (M4, 4. desember) |
| 6 | **Proposal.** Veiledningen ber sensor lese gruppens godkjente proposal. Repoet har briefen, men ingen egen proposal | Lav–middels | Brukeren sier hvor proposalen ligger (Canvas?); README lenker til den eller sier at briefen er grunnlaget |
| 7 | **Kodegjennomgang i PR-ene** for story 2.11 og 2.12 (se over) | Middels | Legg inn BMAD Code Review-kommentar på #54 og #58 etter brukerens godkjenning (utadrettet handling) |
| 8 | **Skippede Should-krav.** Sesongjustering (tredje metode som læreren foreslo) er Should i Epic 5 og bygges bare etter M4. Veiledningen krever at det utelatte er beskrevet og begrunnet | Middels | Statustabellen og README må si det med grunn (story 4.4 har det i akseptkriteriene) |
| 9 | **Lisens.** Story 4.1 forutsetter «a license» i roten; det finnes ingen, og veiledningen krever ingen | Lav | Rett ordlyden i story 4.1, eller legg til lisens etter brukerens valg |
| 10 | **`docs/DESIGN.md` er en symbolsk lenke** som på Windows uten støtte blir en tekstfil (allerede kjent: arbeidsloggen og denne loggen, 2026-11-21) | Lav | README lenker til den virkelige stien under `_bmad-output/` |
| 11 | **Små commits (DR-7)** er bare delvis oppfylt for story 2.x (flere commits samme dag, ikke fortløpende) | Lav, kan ikke rettes bakover | Forbeholdet står i denne loggen; for epic 3 og 4 foreslås flere små commits, med brukerens godkjenning |

### Må verifiseres senere (ikke gjort nå)

- Hele klonetesten på siste commit på macOS og Windows, og oppsettstiden (story 4.1 og 4.4).
- Den formelle skanningen av hele historikken og Docker Desktops vilkår (story 4.4).
- Skjermleser (VoiceOver), den ekte iPhone 13 for de nyeste sidene, og kontrasten målt med verktøy (åpne punkter i `issues.md`).
- SM-10 med to personer utenfor gruppen (3.–4. desember).

**Det som ikke ble gjort.** Ingen tester ble kjørt på nytt, fordi CI på `main` er grønn og tidligere kjøringer er dokumentert. Ingen kode, PRD, `epics.md` eller README er endret. Ingen commit, push eller PR.

## 2026-11-30 – Story 3.1: innstillingssiden, bygging, review og rettelser (FR-20, FR-22, NFR-10, NFR-11; DR-9)

**Hva ble bygd og kontrollert mot hva.** Claude leste først den originale sensorveiledningen (lokalt), begge lærertilbakemeldingene, FR-20 til FR-22, NFR-10, AD-7, AD-9 til AD-11, D-4, UX-DR7, UX-DR11, UX-DR15, UX-DR38, UX-DR40 og meldingskatalogen, og bygde `/innstillinger/` etter spesifikasjonen (`spec-3-1-…`). Kravene ble ikke kontrollert på nytt mot veiledningen utover kriterium 2 (kjerneflyten), 3 (testing), 4 (tilgjengelighet) og 6 (README), siden resten er dokumentert 2026-11-30.

**Automatiske kontroller.** Før storyen: 1514 bestått. Etter bygging: 1659. Etter review og rettelser: 1701 bestått, ingen hoppet over. `ruff check`, `ruff format --check` og `makemigrations --check` er rene. Hver rad i spesifikasjonens I/O-matrise har en test. Mutasjonskontroll av seks rettelser fra reviewen (grensen for lengde, feltet til metoden som ikke er valgt, `ValueError`, `autofocus`, `pageshow` og `request.path` i knappen): alle ble fanget. Den første kjøringen av én mutasjon ga et falskt «bestått», fordi søk-og-erstatt ikke traff den omformaterte koden; det ble oppdaget, mutasjonen kjørt riktig på nytt, og testen feilet som den skal.

**Responsiv visning i hodeløs Chrome 120.** Sidene er tegnet med Djangos testklient mot en egen database `prognose_s31` (den vanlige databasen er ikke rørt) og målt ved 1366 × 768, 820 × 1180, 390 × 844 og 320 × 640: skjemaet, skjemaet under eksponentiell glatting og oversikten med den nye knappen. Ingen sidelengs rulling og ingen element utenfor bredden. Innstillingslinjen på oversikten er 49 px høy ved 1366 px (var 38 px) på grunn av knappen; tillitspanelene på produktsidene sluttet 150 px eller mer før kanten ved 640 px (QA-loggen 2026-11-27), så FR-25 gjelder fortsatt, men høyden ble ikke målt på nytt. **Ikke målt:** den avviste skjemasiden med `autofocus` gir ikke noe resultat i den gamle hodeløse modusen (også ved gjentakelse); den samme siden uten attributtet er målt rent ved 390 og 320 px, så det er et målefeil i verktøyet, ikke i oppsettet. Berøringsmålene er sjekket i CSS-reglene (test), ikke målt på berøring.

**Feil i KI-generert kode funnet av BMAD Code Review (DR-9).** Review: tre skrivebeskyttede underagenter, 20 rader i Review Triage Log, 12 rettet, 3 avvist som feil eller ikke-feil, 3 avvist av andre grunner, 1 utsatt (i `deferred-work.md`), 1 avvist som utenfor intensjonen (bekreftelsen er story 3.2). Alle rettelsene ligger i `f4d057a` (kode og tester) og `fc5d56f` (Code Map og utsettelsen) i PR #61; rutinens steg 3 (én commit per retting) er ikke fulgt, fordi rettingene ble gjort i arbeidskopien før første commit, og kommentaren i PR-en navngir commiten for hvert funn.

| Funn | Hvordan funnet | Retting |
|---|---|---|
| Tall på 29–32 sifre ga `InvalidOperation` og feilside | Review (Blind Hunter og Edge Case Hunter), bekreftet med `Decimal('9'*29) % 1` | Grense på 12 tegn; tester for 13, 28, 29, 32 og 200 tegn |
| `http://[` i `fra` eller `next` ga `ValueError` og feilside | Review (Edge Case Hunter), bekreftet med `urlsplit` | `ValueError` fanges og gir produktoversikten; tester for GET og POST |
| Verdi i feltet til metoden som ikke er valgt, ble avvist over et grått felt | Review (begge) | Feltet ignoreres, den lagrede verdien står |
| Fragment i adressen å gå tilbake til | Review (Edge Case Hunter) | Bare sti og søk beholdes |
| Skriptet fulgte ikke en gjenopprettet skjemastatus, og krasjet hvis et attributt manglet | Review | `pageshow` og vern i `app.js`; node-test |
| Ingen fokus på første feil | Review (Blind Hunter) | `autofocus` på første avviste tallfelt |
| Hodet og linjen på siden, `fra` med søk og skriptets avtale med malen var ikke testet | Review (Verification Gap) | Fem tester |
| Testens kommentar nevnte en menypost som ikke finnes | Review (Blind Hunter) | Rettet |

**Fra byggingen (ikke review).** Fem eksisterende tester feilet etter byggingen, alle ventet: «linjen uten knappen», teksten i linjen, hook-testen for skriptet og kravet om berøringsmål i CSS-testen; de ble oppdatert til det nye kravet, ikke svekket. Vakten `test_no_formatting_outside_the_core` forbyr `quantize` og `to_integral_value` utenfor `rounding.py`, så tolkeren sjekker hele tall med `% 1` og `int()`.

**Ikke gjort, ikke verifisert (brukerens kontroll).**
- Safari på Mac og iPhone 13: siden og knappen i linjen ved 320, 390, 820 og 1366 px, berøringsmål, ingen zoom i tallfeltene, desimalkomma på iOS-tastaturet (`inputmode="decimal"` kan mangle komma på noen tastaturer: ikke prøvd).
- Skriptet i en ekte nettleser (håndsjekk som `epics.md` krever): valg av metode slår på riktig felt før lagring, og uten skript tar det to lagringer; testen kjører kun mot en falsk side.
- VoiceOver: opplesing av feilen, det grå feltet og «Ikke i bruk …»; kontrasten er ikke målt med verktøy.
- Sesjonseksporten (`/export`) av denne økta er ikke laget.
- Selve flyten «endre og se prognosen endre seg» i nettleseren og bekreftelsen med gammel og ny verdi er story 3.2 og 3.3.

## 2026-11-30 – Manuelle tester av story 3.1 i Safari og på iPhone 13, og kontroll mot kravene (FR-20, FR-22, NFR-6, NFR-11; DR-9)

**Oppsett.** Claude startet utviklingsserveren på `192.168.10.137:8001` med `PROGNOSE_LAN_HOST` satt for den ene kjøringen (ingen kodeendring, bundet til den ene adressen, ukjent vert ga 400, `/innstillinger/` uten innlogging ble sendt til innloggingen). Port 8000 var tatt av en annen server uten `PROGNOSE_LAN_HOST` (svarte 400), som Claude ikke fikk stoppe og lot stå. Serveren på 8001 er stoppet etter testen (ingen lyttere igjen). Testen brukte den vanlige lokale databasen.

**Resultat meldt av brukeren (30. november 2026).** Bestått i Safari på Mac og på iPhone 13, inkludert tastaturnavigasjon på Mac, mobilvisning og lagring av innstillingene. Brukeren oppga ikke Safari-, macOS- eller iOS-versjonene, og ikke hver delkontroll hver for seg. **Ikke oppgitt:** versjonene; om feltene ikke zoomer inn på iPhonen; om desimalkomma virker på iOS-tastaturet; en egen håndsjekk av skriptet (valg av metode slår på riktig felt før lagring, og to lagringer uten skript); VoiceOver. De er ikke ført som bestått.

**Kontroll av story 3.1 mot kravene (uten å gjenta beståtte tester).**

| Krav | Status | Bevis |
|---|---|---|
| `/innstillinger/` er en egen side med «Endringen gjelder alle produkter i bedriften.» først; knappen i linjen åpner den | Oppfylt | `test_the_page_opens_on_its_own_and_starts_with_the_scope_note`, `test_both_pages_show_the_bar_with_the_button`; brukerens Safari-test |
| Ett felt per FR-20-innstilling med synlig etikett og lagret verdi; ingen sesongjustering | Oppfylt | `test_every_setting_has_a_visible_label_and_the_default_value`, `test_the_page_shows_the_companys_saved_values` |
| Berøringsmål på 44 px, 16 px tekst og ingen sidelengs rulling fra 320 px | Oppfylt | CSS-testen `test_touch_screens_get_44_pixel_targets_and_16_pixel_fields`, målt i hodeløs Chrome ved fire størrelser, og brukerens mobilvisning på iPhone 13 |
| Feltet som ikke gjelder, er grått, har «Ikke i bruk …» og beholder verdien | Oppfylt | `test_the_setting_the_saved_method_does_not_use_is_disabled_and_keeps_its_value`, `test_the_field_the_selected_method_does_not_use_is_ignored_not_refused` |
| Skriptet slår på feltet metoden bruker før lagring, og metode og innstilling går i én POST | Oppfylt i kode og test; håndsjekk ikke ført separat | `test_the_script_enables_the_setting_the_chosen_method_uses_before_saving` (mot en falsk side), `test_the_method_and_its_setting_are_saved_in_one_post`, `test_the_script_finds_what_it_needs_inside_each_method_field` |
| Komma og punktum; `10,0` er 10; ugyldig og tomt avvises med katalogteksten over feltet (`role="alert"`, `aria-describedby`); forrige verdi står | Oppfylt | `tests/test_settings_form.py` (66+ tilfeller), `test_a_refused_value_saves_nothing_and_is_shown_above_its_field` |
| Lagre med POST og videresending bare til en side i appen; Avbryt endrer ikke | Oppfylt | `test_a_saved_form_goes_back_only_to_a_page_in_the_app`, `test_avbryt_changes_nothing` |
| Grenser leses fra `forecasting/settings.py` | Oppfylt | `test_the_form_reads_its_ranges_from_the_core` |
| Innstillingene består etter utlogging og omstart; bedrift A leser og endrer bare A | Oppfylt | `test_the_settings_are_the_same_after_logging_out_and_in_again`, `test_a_company_reads_and_changes_only_its_own_settings`; databasen er den samme etter omstart (SM-5, story 1.7) |
| Samme skjema to ganger, omlasting og tilbake gir samme resultat | Oppfylt | `test_the_same_form_twice_gives_the_same_result_without_an_error` |

**Reglene for hver story (epics.md, DR-7) og lærer- og sensorkrav.**
- Oppfylt: egen gren; tester, Ruff og `makemigrations --check` lokalt (1701 bestått); hver test navngir FR-, NFR-, AD- eller UX-DR-ID (kontrollert med skript for de to nye filene); ingen utkommentert eller ubrukt kode (Ruff); statustabell, QA-logg, KI-styringslogg (#54), arbeidslogg og spesifikasjon oppdatert; tolv review-funn rettet, feil i KI-kode ført (DR-9); sider sjekket i responsiv visning ved 320, 390, 820 og 1366 px; personvernskanning av endringene uten treff; lærerens PDF ikke i Git.
- Lærerens tilbakemelding: briefens kjerneflyt «juster metode, margin og avvik» er nå mulig i appen; at prognosen synlig endres og bekreftes er story 3.2 og 3.3, og PRD-tilbakemeldingens punkt 4.4 (konsekvenser som kan testes) er fulgt av testene over. Sensorveiledningen (kriterium 2, 3, 4 og 6) er dekket i det Claude kan kontrollere: funksjon, tester og dokumenterte feil, tilgjengelighet i kode og test, README med egen del om siden.
- **Gjenstår før avslutning:** CI og pull request finnes ikke ennå (commit, push og PR venter på brukerens godkjenning), og BMAD Code Review-kommentaren i PR-en med funn, avgjørelser og commit for hver rettelse; sesjonseksporten (`/export`) og dens maskering; Safari-, macOS- og iOS-versjonene; VoiceOver; kontrasten målt med verktøy og FR-25 målt på nytt ved 1366 × 768 etter at innstillingslinjen ble 49 px høy; story 3.2 og 3.3 for bekreftelsen og bryteren (FR-21).

## 2026-11-30 – Obligatoriske og automatiserte kontroller før avslutning av story 3.1 (NFR-6, NFR-10, NFR-11, FR-25; DR-9)

**Hva som er obligatorisk for story 3.1 og hvorfra.** `epics.md` (akseptkriteriene og «Rules for every story»), DR-7 og DR-9 i PRD-en, lærerens PRD-tilbakemelding (punkt 4.4: konsekvenser som kan testes, og refleksjonsspørsmål 7.2) og sensorveiledningen (kriterium 2, 3, 4 og 6; «kvalitetssikringen er systematisk og dokumentert»). Skillet:
- **Må gjøres for storyen:** automatiske tester, Ruff og `makemigrations --check` (gjort); to-kontotesten; sider sjekket ved 320, 390 × 844 og 820 × 1180 med bruker-test på den ekte iPhone 13 ført for seg (gjort, versjoner mangler); håndsjekk av skriptet ført i QA-loggen (akseptkriteriet krever det); BMAD Code Review med kommentar i PR-en og CI grønn før fletting (venter på commit, push og PR).
- **Hører til andre stories, ikke obligatorisk her:** VoiceOver og skjermleser (NFR-11-sjekklisten er story 4.2 og 4.4 på den ferdige bygningen), zoom på iPhonen i feltene (punktet fra story 1.8 ligger i story 4.4), og bekreftelsen og bryteren i story 3.2 og 3.3.

**Automatiske kontroller utført nå (alle bestått).**
- **Full kjøring:** 1702 bestått (1701 + en ny test, se under), Ruff, `ruff format --check` og `makemigrations --check` rene.
- **Tilfeldig input mot skjemaet (NFR-10):** ny test `test_no_input_gives_a_server_error` sender 600 skjemaer med tilfeldig tekst, fortegn, skilletegn, ikke-ASCII-sifre, kontrolltegn, ukjente valg, utelatte felt og rare adresser. Ingen ga feilside (bare 200 og 302, begge forekom), og raden som ble lagret hadde alltid verdier innenfor grensene i kjernen. Fast frø, så kjøringen er lik hver gang.
- **Kontrast (WCAG 2.2 AA), regnet ut fra fargene i stilarket og ikke målt med verktøy, som tidligere:** blekk på feilraden 13,6:1; muted på hvitt 7,0:1 (enhet, hint), på lerretet 6,2:1 (ingress) og på det grå feltet 6,4:1; blått på hvitt 6,6:1 (Avbryt og «Endre innstillinger»); hvitt på blått 6,6:1 (Lagre); feltkanten på hvitt 3,8:1 og radioknappen 6,6:1 (3:1 for grafikk); fokusringen 5,9:1; det røde «!» på feilraden 5,6:1. Alle over kravene.
- **FR-25 ved 1366 × 768 etter at innstillingslinjen ble 49 px høy (hodeløs Chrome 120):** beslutnings- og tillitspanelene, der mengden, merket og varslene står, slutter ved 448, 447, 424 og 542 px av 768 (produktene 10012, 10025, 10040 og 20015), med header og linje på til sammen 117 px. De er synlige uten rulling, og siden ruller ikke sidelengs.
- **Berøringsmål og skriftstørrelse (NFR-6, UX-DR7):** stilarkets `@media (pointer: coarse)` ble tvunget på i en kopi og målt ved 390 og 320 px for skjemaet, det avviste skjemaet og oversikten: alle knapper, lenker, tallfelt og valglabler er minst 44 px, tallfeltene har 16 px tekst, radioknappene er 20 px og målet er labelen (44 px), og ingen side ruller sidelengs. Den avviste siden ble målt uten `autofocus` (attributtet stopper målingen i den gamle hodeløse modusen, som før).
- **Personvern og lenker:** søk i alle endringer og nye filer: ingen lokale stier, e-postadresser, nøkler eller tokens. Alle lenker og anker i de oppdaterte loggene og spesifikasjonen går til noe som finnes. Lærerens PDF er ikke i endringene.

**Obligatoriske manuelle tester som gjenstår for story 3.1.**
1. **Håndsjekk av skriptet i Safari** (akseptkriteriet «the QA log records a hand check of the script»): på `/innstillinger/` velger du den andre prognosemetoden og ser at feltet metoden bruker blir slått på og det andre grått, før du lagrer; lagre så metoden og feltet i én lagring og se at begge gjelder. Brukeren har meldt bestått for lagring, men ikke særskilt dette.
2. **Føre testen på den ekte iPhone 13 og Safari på Mac:** meld Safari-, macOS- og iOS-versjonene i chatten (kravet er at testen på en ekte enhet føres for seg).

Utenom disse venter bare det som krever commit: pull request, CI og BMAD Code Review-kommentaren.

## 2026-11-30 – Håndsjekk av skriptet og testmiljøet for story 3.1 (FR-20, AD-11, D-4, NFR-6; DR-9)

**Meldt av brukeren (30. november 2026).** Siste manuelle Safari-test er bestått: på `/innstillinger/` ble «Glattingsfaktor» slått på og «Vindu» slått av før lagring da den andre prognosemetoden ble valgt, og eksponentiell glatting med faktor 0,5 ble lagret med ett trykk på «Lagre». Dette er håndsjekken av skriptet som akseptkriteriet krever (AD-11, D-4), og den bekrefter i en ekte nettleser det `test_the_script_enables_the_setting_the_chosen_method_uses_before_saving` bare prøver mot en falsk side.

**Testmiljø (oppgitt av brukeren).**

| Enhet | System | Nettleser | Type test |
|---|---|---|---|
| Mac | macOS 15.6.1 (24G90) | Safari 18.6 | ekte nettleser, tastaturnavigasjon, lagring og håndsjekken av skriptet |
| iPhone 13 | iOS 27.0.1 | Safari | ekte enhet over lokalnettet (`192.168.10.137:8001`, `PROGNOSE_LAN_HOST` for én kjøring): mobilvisning og lagring |

Testen på den ekte telefonen og testene i hodeløs Chrome (responsiv visning, ikke enhet) er ført hver for seg, som NFR-6 krever. Brukeren oppga ikke iPhonens Safari-versjon utover iOS-versjonen, og ikke særskilt om feltene ikke zoomer inn eller om desimalkomma virker på iOS-tastaturet; disse er ikke ført som bestått, og zoompunktet er et bruker-punkt for story 4.4 (som fra story 1.8).

**Status for story 3.1.** Alle obligatoriske kontroller for storyen er gjort: automatiske tester, kontrastberegning, berøringsmål og FR-25, review med rettelser, og manuelle tester i Safari på Mac og på iPhone 13 med versjoner og skriptet. Det som gjenstår, krever commit eller hører til andre stories: pull request, CI og BMAD Code Review-kommentaren i PR-en; sesjonseksporten; VoiceOver (story 4.2 og 4.4); bekreftelsen og bryteren (story 3.2 og 3.3).

## 2026-11-30 – Commit, pull request #61 og første CI-kjøring for story 3.1 (DR-7, DR-9)

Brukeren godkjente commit, push og PR. Tre commits på grenen `story/3-1-change-the-company-settings-on-the-settings-page` fra `7a5da87`: `f4d057a` (siden, skjemaet, skriptet, testene og alle rettingene fra reviewen), `fc5d56f` (spesifikasjon, meldingskatalog, README og statustabell) og `e14919f` (loggene). Det er ikke små commits underveis (DR-7), men tre commits på samme dag, som for story 2.10 til 2.12. PR #61 navngir storyen, FR-ene, hva som er testet og de responsive kontrollene, og kommentaren «BMAD Code Review» lister alle 20 funn med beslutning og commit (rutinens steg 2). CI på PR-en: **Tests and Ruff** bestått (1 min 28 s) og **Setup on Windows without Docker** bestått (55 s) på `e14919f`. Pytest ble ikke kjørt på nytt lokalt etter de 1702 bestått. Flettingen venter på brukerens godkjenning.

## 2026-11-30 – Fletting av PR #61 og avslutning av story 3.1 (DR-7, DR-9)

Brukeren godkjente flettingen. Claude kontrollerte at CI på PR-ens siste commit `74dedfd` var grønn (Tests and Ruff, Windows-oppsettet) og at PR-en var `CLEAN` og kunne flettes uten konflikter, og flettet med `gh pr merge --merge`: flettecommit `b791125`, foreldre `74dedfd` og `7a5da87`. **CI på `main`:** kjøring 46487886986 på `b791125` er bestått. Lokal `main` er synkronisert. Spesifikasjonen og sprintstatusen for story 3.1 står på `done`. Resultatet gjelder de samme 1702 testene som før; ingen tester ble kjørt på nytt lokalt. **Gjenstår etter flettingen:** sesjonseksporten av økta (`/export`, maskert) i en dokumentasjons-PR; VoiceOver og zoom i feltene (story 4.2 og 4.4); story 3.2 og 3.3 for bekreftelsen og bryteren (FR-21). Story 3.2 er ikke startet.

**Sesjonseksport for story 3.1 (NFR-4, DR-5).** Brukeren kjørte `/export 3-1-2026-11-30.txt` (973 linjer). Før committen søkte Claude etter lokale stier, brukernavn, e-postadresser, nøkler, passord og private IP-adresser. Treff: den lokale stien og brukernavnet (3 + 5 steder, også i en midlertidig sti), bruker-ID-en i `/private/tmp` (1) og den private LAN-adressen fra iPhone-testen (15). De er maskert til `<bruker>`, `claude-<uid>` og `192.168.x.x`; nøyaktig de linjene er endret og resten er original tekst. Etter maskeringen: null treff. Eksporten ligger i `.logs/mounia-03/sessions/3-1-2026-11-30.txt` og dekker økta fram til eksporten, ikke commit, PR og fletting etterpå.

## 2026-11-30 – Avvik etter story 3.1: PR #62, sporbarhet, utsatte punkter og opprydding av grener (DR-5, DR-7, DR-9; NFR-10, NFR-11)

**PR #62 og CI.** Dokumentasjons-PR-en for avslutningen av story 3.1 (`bb74dc0`, eksporten `8682e60`) ble åpnet etter at PR #61 var flettet. CI på PR-en (kjøring 46489232991, Tests and Ruff) bestod på 1 min 22 s på `8682e60`, og PR-en var `CLEAN`. Claude flettet den med `gh pr merge --merge` etter brukerens godkjenning; flettecommit `2366c38`. CI på `main` (kjøring 46489542303) bestod: 1702 bestått, ingen hoppet over (også `node`-testen av skriptet kjørte, for CI feiler uten `node`), og Ruff var ren. Lokal `main` ble synkronisert uten konflikter.

**Sporbarhet av reviewrettingene, kontrollert mot kilden (ikke bare mot loggene).** Claude kontrollerte med et skript at hver av testene som kommentaren i PR #61 og Review Triage Log nevner finnes (`def`-linjen), at hver kodeendring står i `f4d057a` (lengdegrensen på 12, `except ValueError`, fanging av feltet til metoden som ikke er valgt, kutting av fragmentet, `pageshow`, vernet i `app.js` og `autofocus` i malen), at testkommentaren om menyposten er rettet, at Code Map i spesifikasjonen har den nye `save_settings`-signaturen i `fc5d56f`, og at Review Triage Log har 20 rader som i PR-kommentaren (12 rettet, 7 avvist, 1 utsatt). Alle punktene stemte.

| Kilde | Hva den krever | Dekket av |
|---|---|---|
| BMAD `bmad-build` og reglene i `epics.md` | Review før flettingen (steg 1), kommentar i PR-en med funn og beslutninger (steg 2), hver retting en ny commit (steg 3), QA-logg og KI-styringslogg (steg 4), fletting ved grønn CI (steg 5); Review Triage Log i spesifikasjonen | Steg 1, 2, 4 og 5 oppfylt. **Steg 3 er ikke fulgt** (alle rettingene i `f4d057a`, fordi de ble gjort før første commit); avviket er ført åpent i kommentaren og her |
| Lærerens PRD-tilbakemelding 4.4 (konsekvenser, ikke adjektiver), NFR-10 | Testbare konsekvenser og robusthet mot feil input | De eksakte katalogtekstene i `tests/test_settings_form.py` og `tests/test_settings_page.py`; to feilsider funnet av reviewen og rettet; 600 tilfeldige skjemaer |
| Lærerens refleksjonsspørsmål 7.1 («hva får dere til å forkaste KI-forslag?») og briefens «kontroll på KI-ens arbeid» | At gruppen vurderer og forkaster | 7 avviste funn med begrunnelse i Review Triage Log; KI-styringsloggen #54 og #55 |
| Sensorveiledningen, kriterium 3 («konkrete eksempler på feil som ble avdekket og rettet», validering av input), 1 («avvist, rettet eller forbedret KI-forslag») og 4 (tilgjengelighet) | Dokumentert, systematisk kvalitetssikring | De samme postene, og `autofocus`, etiketter og `role="alert"` for feltfeil |

**Utsatte punkter og riktig story og krav.**

| Punkt | Hører til | Krav |
|---|---|---|
| Varsling til skjermleser og feilsammendrag på `/innstillinger/` | Story 4.2 og 4.4 (NFR-11-sjekklisten, VoiceOver) | NFR-11, UX-DR38, UX-DR45, WCAG SC 3.3.1 og 4.1.3 |
| Validering av `CompanySettings` i modellen eller databasen (fra story 1.7 og 2.7, som ba story 3.1 avgjøre det) | Avgjort i story 3.1: ikke nå; restrisikoen til story 8.1 (FR-23, ny skriver) og, hvis den ikke bygges, story 4.4 som kjent begrensning | FR-20, AD-9, NFR-10 |
| Mål på 44 px for radioknapper, bryteren og avkrysningsboksen | Radioknappene løst i story 3.1; bryteren story 3.3; avkrysningsboksen story 5.1 | NFR-6, UX-DR7 |
| Manuell sjekk av eksponentiell glatting og «holdt utenfor» i nettleseren | Kan gjøres nå; story 3.3 (E8) og 4.2 | FR-16, FR-21 |
| Bekreftelsen med gammel og ny verdi, og bryteren under diagrammet | Story 3.2 og 3.3 | FR-21, UX-DR37 |

`deferred-work.md` fikk løsningsnotater under de to gamle oppføringene som pekte på story 3.1 og en rutingnotat under oppføringen fra story 3.1; `issues.md` er oppdatert tilsvarende (fire punkter lukket eller avgjort, fire fått notat, tre nye åpne).

**Dokumentasjons-PR for avvikene:** PR #63 (grenen `docs/avvik-etter-story-3-1`, commit `6e3c5a9`), flettet etter grønn CI og brukerens godkjenning; flettingen av PR #63 og CI på `main` for den er rapportert i chatten og ikke ført i en ny PR, for å unngå en uendelig kjede.

**Uverifisert (merket som det).**
- **Sensorveiledningen:** originalen er lest fra den lokale PDF-en (SHA-256 `a0069856…2e509`, uendret i dag), ikke fra repoet; kriteriene er brukt slik jeg leste dem 2026-11-30.
- **VoiceOver** og skjermlesere: aldri prøvd for siden.
- **iPhone:** zoom i feltene og desimaltastaturet er ikke oppgitt (story 4.4).
- **Kontrast:** regnet ut fra fargene, ikke målt med verktøy.
- **Berøringsmål:** målt i hodeløs Chrome med `pointer: coarse` tvunget på og i en ekte iPhone 13 (brukerens mobilvisning), men ikke med et eget mål-verktøy på enheten.
- **Lærerens tilbakemelding** har ingen tekst som gjelder story 3.1 særskilt utover briefens kjerneflyt; kravene er kontrollert mot de punktene som finnes.

**Opprydding av grener (ingen historikk er omskrevet).** Bare grener som er fullt flettet inn i `main` (kontrollert med `git branch --merged`, og alle commits er nåbare fra `main`; GitHub beholder hodene til de flettede PR-ene) er slettet: 57 eksterne grener (`origin`) og 59 lokale. Beholdt eksternt: `main`, `story/1-1-project-skeleton` (ikke flettet; PR #1 og taggen `archive/story-1-1-project-skeleton`) og tre grener som gamle PR-kommentarer lenker til (`story/1-6-generate-the-synthetic-seed-data` i PR #18, `story/2-11-go-through-the-weeks-products-and-find-a-product-quickly` i PR #54, `fix/story-2-11-opprydding` i PR #56). Beholdt lokalt: `main` og `story/1-1-project-skeleton`. Ingen gamle PR-er er endret; lenkene i kommentaren til PR #61, som peket på grenen til story 3.1, er byttet til permalenker (`b791125`) før grenen ble slettet. Ingen tagger er slettet.

## 2026-11-30 – Kontrast målt i nettleseren, desimaltastatur, sensorveiledningen mot gjeldende krav og læringspunktet om én commit per retting (NFR-6, NFR-10, NFR-11; DR-7, DR-9)

**Kontrast, målt i nettleseren (ikke bare regnet ut).** Claude kjørte et skript i hodeløs Chrome 120 på sidene (innstillingssiden, den avviste siden, oversikten og to produktsider) som leser den beregnede teksten og bakgrunnsfargen i hvert element, legger gjennomsiktige lag oppå hverandre og regner WCAG-forholdet (4,5:1 for tekst, 3:1 for stor tekst og for feltkanten). Resultat: 22, 24, 36, 56 og 53 unike tekst- og fargepar, **ingen under kravet** (deaktiverte felt er unntatt og holdt likevel 6,4:1). Svakeste par per side: feltkanten 3,75:1 (krav 3:1) på innstillingssiden, det røde «!» 5,55:1, «Høy»-merket 5,33:1 og «brukt»-merket 5,19:1. Tallene stemmer med beregningen tidligere samme dag. Det er en måling av de beregnede stilene i en nettlesermotor, ikke en måling med et eget tilgjengelighetsverktøy (axe er ikke installert) og ikke av pikslene på en skjerm. Punktet er avklart.

**Desimaltastatur.** Ingen kilde krever et bestemt tastatur: NFR-10 krever at både komma og punktum **godtas**, og det er testet på tjeneren (`tests/test_settings_form.py`, 66+ tilfeller) og for hele skjemaet (`test_a_decimal_comma_or_point_saves_the_same_factor`). Feltene er tekstfelt med `inputmode="decimal"` (testet i `test_every_setting_has_a_visible_label_and_the_default_value`). iOS viser da talltastaturet med skilletegnet for brukerens region (komma for norsk), og et tastatur uten komma har punktum, som tjeneren også godtar. Begge veier gir samme verdi, så det er ingen mangel som en test eller en kontroll kan finne, og punktet er avklart uten ny manuell test. (Brukerens test på iPhone 13 bestod for lagring.)

**Sensorveiledningen mot gjeldende krav.** PDF-en er uendret (SHA-256 `a0069856…2e509`). Claude sammenlignet den med epics, PRD og sprintplanen på det som er endret siden kravkontrollen samme dag: README-delen «Endre innstillinger» stemmer med siden (grensene, etikettene og knappene er sjekket mot koden med et skript), repoets rot har ingen løse filer, og kriteriene 2, 3, 4 og 6 for story 3.1 er dekket. Ingen krav i veiledningen strider mot et krav i prosjektet; det som mangler er planlagt og ikke bygd: skjermbilder, mappeoversikt og lenker til prosessdokumentene i README (story 4.1), briefen (story 4.3), og hele kjerneflyten med bekreftelsen (story 3.2 og 3.3). Ett nytt, reelt punkt: veiledningen sjekker ut siste commit før fristen, og story 4.4 sjekker «den endelige committen», men loggene som sesjonsloggen krever etter 4.4 vil være commits etter den kontrollerte; ført i `issues.md` for story 4.4.

**Læringspunkt: én commit per retting (BMAD-steg 3).** Claude telte kode- og testcommits per story-PR med `git log` på alle flettede PR-er: story 1.7 til 2.9, 2.12 og 3.1 har hver én commit for kode og tester (bygget og alle reviewrettingene sammen); story 2.10 har tre og 2.11 to på grunn av rettinger etter manuelle tester; story 1.1 til 1.6 har en eller to. Rutinen i `epics.md` har krevd én commit per retting siden 2026-11-18, så avviket er systematisk, ikke bare story 3.1. Rettet ved kilden: story 3.2 har fått et eget akseptkriterium (bygget committes først, hver retting eller gruppe med samme rotårsak får egen commit rett etter triagen, commit-hashen navngis i Review Triage Log og PR-kommentaren, `git log` sjekkes og føres her, og godkjenning av commitene spørres om én gang når reviewen starter, siden hver commit trenger brukerens godkjenning), med en rad i endringsloggen i `epics.md` og en linje i `epic-3-context.md`. Historikken er ikke omskrevet. KI-styringsloggen har tilfelle 56.

**Pull request:** PR #64 (grenen `docs/laerepunkt-commit-per-retting`, commit `1e481ae`), CI og fletting etter brukerens godkjenning.

**Gjenstår (reelle mangler).** Ingen mangel fra kontrastmålingen eller desimaltastaturet. Det som gjenstår, er allerede planlagt og ført: VoiceOver (story 4.2 og 4.4), zoom i feltene på den ekte iPhonen (story 4.4), skjermbilder og README-oversikten (story 4.1), briefen (story 4.3), bekreftelsen og bryteren (story 3.2 og 3.3), kommentarene i PR #54 og #58 (utelatt etter brukerens beslutning om gamle PR-er), og commit-regelen i story 3.2.

## 2026-11-30 – BMAD-kommentarer for PR #54 og #58, og oppfølgingsstory for alle åpne og utsatte punkter (DR-5, DR-7, DR-9)

**Kommentarene.** Brukeren opphevet begrensningen om gamle PR-er for #54 (story 2.11) og #58 (story 2.12). Claude la inn en BMAD Code Review-kommentar på hver (rutinens steg 2), skrevet bare ut fra det som er dokumentert: Review Triage Log og Spec Change Log i spesifikasjonene, PR-beskrivelsene og `git log` (alle hashene er kontrollert mot loggen, og begge spesifikasjonene er lest ved flettecommitene `39a7950` og `279a93e`, som kommentarene lenker til). Ingenting er konstruert.
- **PR #54:** de fire gjennomgangene (byggets inline-review og fire skrivebeskyttede underagenter), funnene med avgjørelse og commit (`84968a0` for alle patcher og de to valgene, `7396fec` for loggene), 0 utsatt, og at rettingene ligger i én commit atskilt fra bygget, ikke én per funn.
- **PR #58:** runde 1 (13 funn: 5 rettet og 8 forkastet, alle rettingene i `1886120`), runde 2 på fire-delersversjonen (14 funn) som aldri ble committet og er triagert på nytt mot den gjenopprettede koden, og at bygget og alle rettingene ligger i én commit.
- **Avvik som er funnet og stilt åpent fram i stedet for å jevnes ut:** spesifikasjonen for 2.11 oppgir 36 funn i 22 grupper, PR-beskrivelsen 34 funn, og triagetabellen har 24 rader (9 patcher, 2 beslutninger, 12 forkastet og 1 bekreftelse), så tallene stemmer ikke helt; for 2.12 oppgir spesifikasjonen 2 dokumenterte funn i runde 2, tabellen har 1 dokumentert og 1 trukket tilbake. Begge er skrevet slik i kommentarene. En første versjon av kommentaren på #58 sa at brukerens Safari-test gjaldt «den omskrevne teksten»; den gjaldt den første versjonen, og kommentaren ble rettet (KI-styringsloggen er ikke utvidet, siden det ble rettet før noen leste den).

**Oppfølgingsstory for utsatte og åpne punkter, kontrollert med skript.** `issues.md` hadde 70 åpne punkter. 23 av dem nevnte ingen story eller epic; alle har nå en oppføring `(oppfølging 2026-11-30: …)` med story og krav (story 4.1 for README, `load_seed` og AD-13; 4.2 for den manuelle sjekklisten og designgjennomgangen; 4.3 for endringsloggene og fristen; 4.4 for Windows, versjonene, oppryddingen og testhullene; 7.1 for enklere tekst). Ett punkt er lukket som ikke en feil (240 px er under kravet på 320 px), og ett er lukket som løst (ordene i forklaringspanelet og arbeidsarket er de samme i koden). Etter dette har 69 åpne punkter en rute og 0 mangler den; et andre skript fant ingen åpne punkter som peker på en story som allerede er ferdig, bortsett fra de to over. I `deferred-work.md` fikk fem oppføringer uten rute en `Routed 2026-11-30`-linje (AD-13 og forklaringen av `load_seed`: story 4.1; tidsavbrudd i databasen og testhullene i diagrammet: story 4.4; antall treff i søket: story 4.2). Ruten for tidsavbrudd i databasen er en foreslått ruting uten brukerens godkjenning (rettes bare hvis brukeren vil, ellers føres den som kjent begrensning i statustabellen).

**Det som er uløst.** Ingen mangel i kommentarene. Uløst er det som er planlagt og avhenger av brukeren: godkjenningen av AD-13-endringen og av tidsavbruddet (story 4.1 og 4.4), den offisielle fristen, proposalen, versjonene i gamle Safari-tester og VoiceOver (story 4.2 og 4.4).

## 2026-11-30 – En ustabil test fra story 3.1 felte CI på PR #65 (DR-9; FR-2, AD-7)

**Hvordan funnet.** CI på PR #65 (bare dokumentasjon) ga ett rødt resultat: `tests/test_settings_page.py::test_a_company_reads_and_changes_only_its_own_settings` feilet på `assert "77" not in a_html` (1 feilet, 1701 bestått, kjøring 46494714022). Ingen kode var endret i PR-en, så feilen kom fra en test som var flettet til `main` med story 3.1 og hadde bestått til da.

**Årsak.** Claude (KI) skrev testen med to delstreng-sjekker mot hele siden, «77» og «33», for å vise at bedrift B sin innstilling ikke vises hos A og omvendt. Siden har et tilfeldig CSRF-token på 64 tegn og en filtid i lenken til stilarket, som av og til inneholder disse sifrene; en simulering med 20 000 tilfeldige tokens ga «77» i 1,6 %, og det samme gjelder «33», altså omtrent 3 % per kjøring. Testen ble ikke fanget av noen av de lokale kjøringene, reviewen (Verification Gap leste testene, men ikke som en kilde til tilfeldighet) eller de to CI-kjøringene på story 3.1, fordi sannsynligheten er lav. `tests/test_isolation.py` har et eget filter for tokenet av nettopp denne grunnen (`TOKEN`), som ikke ble gjenbrukt.

**Retting (`150e540`).** Testen sammenligner nå verdiene slik feltene har dem (`field_of`), ikke delstrenger av siden. Kontrollert at den nye testen består, og at ingen andre tester i story 3.1 bruker korte tall som delstreng mot hele siden (søkt med `grep`). `main` har fortsatt den ustabile testen til PR #65 er flettet. **Rettelse (samme dag, se oppføringen under):** påstanden i en tidligere versjon av denne oppføringen om at `test_product_screen.py` linje 852 har samme mønster var feil, for den leser bare arbeidsarket (`sheet_html`), ikke hele siden; de svake testene var andre, og de er funnet og rettet under.

## 2026-11-30 – Søk etter samme testmønster og rettelse av ustabile tester (DR-9; FR-2, AD-7)

**Hvordan funnet.** Etter feilen på PR #65 ba brukeren om at den eldre ustabile testen rettes og at samme mønster sjekkes i de øvrige testene. Claude telte først `not in`-påstander i alle testene med et AST-søk (132; 16 med korte tegn), og fant at to av mine tidligere påstander var feil: `test_product_screen.py` linje 852 leser bare arbeidsarket (`sheet_html`), så den er ikke ustabil, og flere av treffene leser små utdrag, ikke hele siden. For å finne de som virkelig er svake lagde Claude to hjelpemoduler utenfor repoet (pytest-utvidelser i den midlertidige mappen) som setter inn **det verste tilfellet** i stedet for å vente på tilfeldigheten: en fast tekst i hvert CSRF-token (sifre, bokstaver, og tallene i testene), og en fast filtid i adressen til stilark og skript (`?v=…`). Hele testsuiten ble kjørt med hver variant.

| Variant | Før rettelsene | Etter rettelsene |
|---|---|---|
| Token med sifre eller bokstaver, 64 tegn | de samme 6 feilene som med et nøytralt token (tester av selve CSRF-flyten), ingen nye | ikke gjentatt |
| Filtid `1773718481` (inneholder lagertallene 7371 og 8481) | 7 feilet: de 4 variantene av `test_each_company_sees_only_its_own_data`, `test_another_companys_product_gives_the_page_of_an_unknown_address` og to tester som sjekker filtiden selv | **bare** de to testene av filtiden selv (de skal feile, for de sjekker nettopp filtiden); resten består |
| Filtid `1744334477` (77, 33, 44) og `1731183118` (31, 18) | bare de to filtid-testene | – |
| Den gamle versjonen av to-kontotesten fra story 3.1 (`1f63d93`) mot filtid `1744334477` | feilet (`assert "77" not in a_html`) | den nåværende (`150e540`) består i alle variantene |

**Funn.** (1) `tests/test_isolation.py::test_each_company_sees_only_its_own_data` (4 varianter) fjernet CSRF-tokenet, men ikke filtiden i `?v=…`, og leter etter firesifrede lagertall i hele siden; (2) `tests/test_product_screen.py::test_another_companys_product_gives_the_page_of_an_unknown_address` leter etter «8481» og «8482» i hele 404-siden. Sannsynligheten for et treff i en vanlig kjøring er lav (størrelsesorden en prosent eller mindre for hver), men feilen er reproduserbar med en fast filtid. Ingen andre tester leser hele siden etter korte tegn (de øvrige 14 `not in`-treffene leser utdrag eller kode).

**Rettelser og commits (BMAD, én commit per retting).**
- `150e540`: to-kontotesten av innstillingssiden (story 3.1) sammenligner feltverdier (allerede ført over).
- `bf02f54`: ny `tests/page_text.py` med `without_random_text` (fjerner CSRF-token og `?v=…`), brukt av `test_isolation.py` (`page()`) og `test_product_screen.py` (404-testen).
- `131395a`: `<dialog` i stedet for `dialog` i en av testene for innstillingssiden.
Målrettet kontroll: de fem berørte testene feilet med filtiden `1773718481` før rettelsen og består etter den; hele suiten med den filtiden feiler nå bare i de to testene som tester filtiden selv; vanlig kjøring 1702 bestått, Ruff og format rene. Ny læring: en test som leter etter tall eller korte ord i en hel side, skal lese siden gjennom `without_random_text`.


## 2026-11-30 – Story 3.2: bekreftelsen etter en innstillingsendring, bygging, review og rettelser (FR-21, FR-25, SM-3; AD-2, AD-4, AD-17; DR-7, DR-9)

**Hva ble bygd og kontrollert mot hva.** Claude leste først de originale sensorveiledningene (lokalt; teksten er lest med PDFKit, siden `pdftoppm` mangler), lærerens tilbakemelding på PRD-en (`tilbakemelding-prd.md`), `epics.md` (story 3.2 og Epic 3), `epic-3-context.md`, FR-21, FR-25, SM-3, AD-2, AD-4, AD-17, UX-DR37, meldingskatalogen og DESIGN.md, regnearket (E1 til E4, E8, FR-21 a til d), spesifikasjonen for story 3.1, `deferred-work.md`, `issues.md` og KI-styringsloggen #54 til #57. **Uverifisert kilde:** lærerens tilbakemelding på briefen finnes ikke som fil i repoet; bare sitatet i PRD-en og i loggene er lest. Brukeren godkjente spesifikasjonen (ca. 2 700 tokens, beholdt hel) ved sjekkpunkt 1 med seks valg som står i Design Notes.

**Korrigering (2026-12-09):** denne kildepåstanden var feil. `_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/tilbakemelding-product-brief.md` har ligget i repoet siden commit `f93187b783c39ef5c9bbb4b6d4f97a20397d094d` (2026-10-06), altså også 30. november da denne oppføringen ble skrevet. Funnet i den endelige leveransekontrollen av Del 1, 2026-12-09. Den opprinnelige teksten over er bevart uendret, ikke omskrevet.

**Bygd (commit `8acea7d3ae973eb4e09e9186a093eb1736271b71`, bare kode og tester).** Kjernen `forecasting/settings_change.py` (`changed_settings` og `describe_settings_change`, bare tall), ordlyden i `explanation/settings_change.py`, `web/settings_change.py` (bare innstillingene fra før lagringen ligger i økta, aldri et resultat), `result_with` i `company_data.py`, malen `_confirmation.html` og stilen (`role="status"`, blå tint, UX-DR37). Bekreftelsen står først i produktområdet på oversikten og på produktsiden, og vises én gang.

**Automatiske kontroller.** Bygget: 1797 bestått, 1 hoppet over (Docker-testen). Etter reviewrettingene: 1806 bestått, 1 hoppet over; `ruff check`, `ruff format --check` og `makemigrations --check` er rene. 99 nye testtilfeller (98 i fire nye filer og 1 i `test_company_data.py`); alle 54 testfunksjoner i de nye filene navngir en ID (kontrollert med skript). Grunnlinjen er ikke målt på startcommiten (CI på `main` ga 1702 etter PR #62, og PR #65 endret tester), så økningen er ikke regnet ut. De seks FR-21-variantene kjøres gjennom nettsiden (logg inn, endre på `/innstillinger/`, tilbake til produktsiden) med gammel og ny verdi lest fra regnearket (E1 → E2, E1 med vindu 4, E2 med faktor 0,5, E3 med 20 %, E4 med 50 %, E8); begge retninger for «–» er testet (vindu 12 på 8 uker og tilbake); to-kontotesten, «vises én gang», dobbel innsending, gammelt og skadet notat og SM-3 fra innloggingen er testet. Hver rad i I/O-matrisen har en test som er kjørt og bestått. **Mutasjonskontroll:** 15 regler (visningslikhet, hver verdi per innstilling, Decimal mot float, første «før» beholdes, notatet tas ut, aldersgrensen, kjernens sjekk av innstillingene, HEAD bruker det ikke opp, «etter» mot «etter», notatet skrives, «(uendret)», flertallssetningen, `role="status"`, malen på produktsiden): 15 fanget. Den første kjøringen ga ett falskt «overlevde» (`role="status"`), fordi skriptet byttet teksten i en kommentar i malen; mutasjonen på selve elementet ble fanget. Etter reviewen ble ytterligere fire mutasjoner fanget (to include-linjer, rå likhet i stedet for visningslikhet, stikontrollen, fornyet alder). **Ustabile testmønstre:** søk i de nye testene etter delstrenger mot hele sider: ingen (blokken leses med en regex som er forankret i `<div class="confirmation"`, tallene med `class="quantity…">`, og `role="status"`-tellingen som kunne ikke feile er rettet); de fire nye filene er kjørt fem ganger på rad, 98 bestått hver gang.

**Responsiv visning og FR-25 i hodeløs Chrome 120.** Sidene er tegnet med Djangos testklient mot en egen database `prognose_s32` (den vanlige databasen er ikke rørt; databasen er slettet etter målingen) og målt ved 1366 × 768, 820 × 1180, 390 × 844 og 320 × 640. Den lengste bekreftelsen (fire innstillinger i én lagring, fire linjer; produkt 10012 i Testbedrift A, som har to varsler) ender 290 px fra toppen ved 1366 × 768; bestillingsmengden (464 til 513 px), tillitsmerket (464 til 493 px) og begge varslene (underkant 577 og 643 px) ligger innenfor 768 px. Uten bekreftelsen ligger de 171 px høyere (underkant for varslene 472 px). Ingen sidelengs rulling ved noen av de fire breddene (dokumentbredden er lik visningsbredden); bare diagrammets SVG, som ruller i sin egen ramme etter designet, går forbi høyre kant. På oversikten uten produkt er bekreftelsen 61 px høy ved 1366 px. Berøringsmål gjelder ikke boksen (den har ingen kontroller); kontrasten blå-ink på blå-tint er 8,6:1 etter DESIGN.md (regnet ut der, ikke målt på nytt her).

**BMAD Code Review.** Tre skrivebeskyttede underagenter (Blind Hunter, Edge Case Hunter, Verification Gap) ble startet sammen på diffen mot `5629d36` og spesifikasjonen; kontrollsummen av `src/`, `tests/` og `_bmad-output/` var lik før og etter. 23 rader i Review Triage Log: 7 rettet (seks commits, hver rett etter triagen og ingen er byggecommiten), 6 falske eller ikke-feil (en av dem ført med en forsvarlig omskriving), 8 avvist med begrunnelse, 2 utsatt (VoiceOver og listesemantikk, `deferred-work.md`, Story 4.2 og 4.4).

| Gruppe (rotårsak) | Commit | Funn (rad i triagen) |
|---|---|---|
| Tester som ikke kunne feile | `62046e3caac6d2e33502ad92fc96e8213ffef97d` | 1, 2 |
| Forventede verdier fra regnearket skrevet i testkoden (AD-17) | `abb01a43ec873d1d1b17c616b04a8763285866df` | 3 |
| Feil beskrivelse av importene (modulbeskrivelse og Code Map) | `4846756d23d7fd6048edfe0482fb7e1232e7f33e` (Code Map i dokumentasjonscommiten) | 4, 5 |
| Bekreftelsen var ikke knyttet til siden den gjelder | `fe2a9cabb0ec0dc735aecb26529df91ab97dbcef` | 6 |
| Notatet skrevet før lagringen | `f7f2f663538d235a9a991c36c5e7925a1d8cca6d` | 7 (se under) |
| Alderen telte fra første lagring | `ab6fae002e0e0e669ade437b550feb513f639496` | 8 |

**Kontroll av commitkriteriet (epics.md, story 3.2).** `git log --oneline 5629d36..HEAD` viser byggecommiten `8acea7d` først og deretter seks reviewcommits (`62046e3`, `abb01a4`, `4846756`, `fe2a9ca`, `f7f2f66`, `ab6fae0`); hver rettet gruppe har minst én egen commit, og ingen av dem er byggecommiten. Godkjenningen ble spurt én gang, før bygget ble committet (brukeren godkjente byggecommit, reviewcommits og dokumentasjonscommits samlet).

**Feil i KI-generert kode og tester funnet av reviewen (DR-9).** (1) Claudes tester skrev forventede verdier fra regnearket i koden («11 → 17», «14,3 → 14,3», 14.3333), i strid med Claudes egen spesifikasjon og AD-17; rettet. (2) En hjelper telte `role="status"` mot ordet «confirmation», så en duplisert blokk ikke kunne feile testen (demonstrert med to include-linjer); rettet, og mutasjonen fanges nå. (3) En test av avrunding sammenlignet E1 med seg selv, så ingenting ble avrundet; rettet med vinduene 3 og 4 (14,333 og 14,25, begge 14,3). (4) Bekreftelsen kunne dukke opp på en urelatert side hvis omdirigeringen ikke ble vist; notatet har nå sidens sti. (5) Alderen på notatet telte fra første lagring. **Uriktig funn rettet likevel (ført ærlig):** reviewen sa at et notat skrevet før `save_settings` blir stående hvis lagringen feiler. Claude flyttet skrivingen etter lagringen og skrev en test, men mutasjonen med den gamle rekkefølgen ble ikke fanget. Årsaken, kontrollert i Djangos `SessionMiddleware.process_response`: økta lagres ikke for et svar på 500 eller mer, så en kastet feil kan aldri etterlate notatet. Funnet er derfor ført som «falskt i praksis», og committen `f7f2f66` står som en defensiv omskriving der testen dokumenterer atferden uten å kunne drepe mutasjonen.

## 2026-12-01 – Manuelle tester av story 3.2 i Safari og på iPhone 13, og sammenligning med testplanen (FR-21, FR-25, NFR-6; DR-9)

**Oppsett.** Brukeren kjørte utviklingsserveren mot den vanlige lokale databasen (Testbedrift A, kunde 1001). Mobiltilgang ga først `DisallowedHost`; det ble løst med `PROGNOSE_LAN_HOST` satt midlertidig ved oppstart, uten kodeendring, slik README beskriver for iPhone-testen (NFR-3), og serveren er stoppet etter testen. **Startverdier:** brukerens melding oppgir at testene startet fra scenarioprosent 15 % og glattingsfaktor 0,5 (testene «15 → 20 %» og «0,5 → 0,3»). Hvordan disse startverdiene ble satt er ikke oppgitt og er ikke gjettet her. **Rettet 1. desember 2026 (story 3.3-økta, på brukerens opplysning):** startverdiene for testen med fire samtidige endringer på produkt 10012 var glidende gjennomsnitt med vindu 3 uker, inaktiv glattingsfaktor 0,3, scenarioprosent 15 %, uvanlige uker «Tas med» og sikkerhetsmargin 15 %; sluttverdiene var eksponentiell glatting med faktor 0,5, scenarioprosent 20 %, uvanlige uker «Holdes utenfor» og uendret sikkerhetsmargin 15 %. Brukeren bekreftet dette gjennom den manuelle testingen 1. desember 2026 og meldte det i chatten; det er ikke målt av Claude. Den opprinnelige formuleringen sa at startverdiene ikke var oppgitt, og er beholdt i git-historikken. Etter testene ble standardinnstillingene gjenopprettet (sikkerhetsmargin 10 %, bestillingsforslag 11).

**Resultat meldt av brukeren (1. desember 2026).** Mac (macOS 15.6.1, Safari 18.6) og en fysisk iPhone 13: alle gjennomgåtte manuelle tester bestått. Meldt: scenarioprosent 15 → 20 % (riktig bekreftelse og scenarioverdier), lagring uten endringer (riktig melding), glattingsfaktor 0,5 → 0,3 (riktig bekreftelse og grunnprognose), fire samtidige endringer (riktig samlet bekreftelse og før/etter-verdier), tilbakestilling og Safari-tilbakeknappen (bestått), oppdatering i Safari (meldingen forsvinner, lagrede verdier beholdes), iPhone: sikkerhetsmargin 10 → 50 % og bestillingsforslag 11 → 17 (meldingen er tydelig og tilpasset mobilskjermen) og standardinnstillingene gjenopprettet.

| Punkt i testplanen (Claudes plan, 30. november) | Meldt | Merknad |
|---|---|---|
| 1. Sikkerhetsmargin 10 → 50 på 10012: boksen og «11 → 17», stort tall 17 | Ja, på iPhone (11 → 17) | Ikke meldt særskilt på Mac |
| 2. Oppdatering fjerner boksen | Ja | |
| 3. FR-25: bestillingsmengde, tillitsmerke og varsler synlige uten rulling ved 1366 × 768 i Safari | **Nei, ikke meldt** | **Uverifisert for hånd.** Målt i hodeløs Chrome 120: alt innenfor 643 px |
| 4. Fra oversikten: bare setningen | **Nei, ikke meldt** | **Uverifisert for hånd**; dekket av `test_from_the_overview_only_the_sentence_is_shown` |
| 5. Lagre uten endring: «Ingen innstillinger er endret.» | Ja | |
| 6. Flere endringer i én lagring: samlet setning og linjer | Ja (fire samtidige endringer) | Start- og sluttverdiene er rettet 1. desember 2026 (se «Oppsett» over). **Fortsatt uverifisert:** de enkelte verdiene i bekreftelsens linjer er ikke gjengitt, så de er ikke sammenlignet med mine forventede tall (15,8 → 17,1 og 12,9 → 11,4); brukeren melder «riktige» |
| 7. Tilbake til standard og Tilbake-knappen | Ja | |
| iPhone: lesbar boks, ingen sidelengs rulling | Ja («tydelig og tilpasset mobilskjermen») | Ingen sidelengs rulling er ikke nevnt uttrykkelig |

**Ikke oppgitt:** iOS-versjonen for story 3.2-testen (iOS 27.0.1 er meldt for story 3.3-testen 1. desember, ikke for denne); VoiceOver (utsatt til Story 4.2 og 4.4); FR-25 ved 1366 × 768 i Safari; at oversikten bare viser setningen.

## 2026-12-01 – Samlet krav- og avvikskontroll for story 3.2 mot BMAD, lærerfeedback og sensorveiledningen (FR-21, FR-25, SM-3; DR-5, DR-7, DR-9)

| Krav | Status | Bevis |
|---|---|---|
| Bekreftelsen øverst i produktområdet etter en lagret endring, «Innstillingen er endret: sikkerhetsmargin er nå 50 %.» og en linje per berørt verdi, `role="status"`, vises én gang (FR-21, UX-DR37) | Oppfylt | `test_the_confirmation_says_what_the_catalogue_says`, `test_it_is_shown_once`, `test_another_page_shows_nothing_and_takes_the_confirmation_with_it`; brukerens test (reload fjerner meldingen) |
| «(uendret)» når verdien er lik; «–» for en manglende prognose, begge retninger | Oppfylt | `test_a_value_that_is_the_same_as_displayed_…`, `test_a_change_that_removes_or_gives_a_forecast_shows_a_dash` |
| `describe_settings_change(before, after)` i kjernen sammenligner produktet før og etter, `explanation/` skriver linjene; fra en side uten produkt bare setningen (AD-2, AD-4) | Oppfylt | `tests/test_settings_change.py`, `tests/test_settings_change_text.py`, `test_from_the_overview_only_the_sentence_is_shown`; importreglene (`test_core_imports.py`) |
| Hver innstilling endrer den berørte verdien, lest fra regnearket (E1 → E2, E1 med vindu 4, E2 med faktor 0,5, E3 med 20 %, E4 med 50 %, E8) (AD-17) | Oppfylt | `test_each_fr_21_variant_confirms_the_old_and_the_new_value_of_the_spreadsheet` (6) og kjernens og tekstens variant-tester |
| Endringen gjelder alle produkter, regnes ut på nytt og lagres aldri; stedene sier «Endringen gjelder alle produkter i bedriften.» | Oppfylt | `test_only_the_settings_before_the_save_are_kept_and_no_result`, `test_every_place_where_settings_change_says_…`; ingen migrasjon |
| Bestillingsmengde, tillitsmerke og varsler synlige uten rulling ved 1366 × 768 med bekreftelsen (FR-25) | Oppfylt i hodeløs Chrome; **ikke bekreftet for hånd** | Målt: innenfor 643 px; brukeren har ikke meldt punktet (se over) |
| Commitkriteriet: bygg først, én commit per retting, hashene i triagen og PR-kommentaren, `git log` kontrollert | Oppfylt lokalt; PR-kommentaren gjenstår | Seks reviewcommits etter `8acea7d`; hashene i spesifikasjonens Review Triage Log og tabellen over |
| SM-3: kjerneflyten gjennom nettapplikasjonen | Oppfylt | `test_the_whole_core_flow_from_the_login` |
| README, statustabell, meldingskatalog, spesifikasjon, QA-logg, arbeidslogg, KI-styringslogg og sesjonslogg oppdatert | Oppfylt for alle unntatt sesjonslogg og eksport, som føres ved avslutningen | `README.md` (del «Endre innstillinger»), `docs/statustabell.md` (FR-21 og FR-25), EXPERIENCE.md (to rader og endringslogg) |
| Personvern og hemmeligheter | Oppfylt | Skanning av de tilføyde linjene i koden og testene før byggecommiten (stier, e-post, passord, nøkler, IP-er): bare testpassordet `testbedrift-a` som allerede står i README og seed-filene; skanning av dokumentene gjøres før dokumentasjonscommiten |

**Lærerens tilbakemelding.** Briefens kjerneflyt «juster metode, margin og avvik og se at prognosen endres» er nå mulig og bekreftes på skjermen med gammel og ny verdi (FR-21), og en test kjører flyten gjennom nettapplikasjonen (SM-3). Bryteren under diagrammet (story 3.3) gjenstår for hele FR-21 og for gate M3. PRD-tilbakemeldingens punkt 4.4 (konsekvenser, ikke adjektiver) følges: hvert krav har en test med regnearkets tall.

**Sensorveiledningen (kriteriene som berøres).** 1 Prosess og KI-styring: spesifikasjonen, triagen med 23 rader, én commit per retting med hash, KI-styringsloggen (#58) og QA-loggen kobler plan, kode og beslutning; sesjonseksporten kommer ved avslutningen. 2 Funksjonalitet: kjerneflyten og stabiliteten (dobbel innsending, gammelt og skadet notat, feil input) er testet. 3 Testing: 99 nye testtilfeller, mutasjonskontroll, tre uavhengige granskere og rettelser med bevis. 4 Design og brukeropplevelse: en tydelig bekreftelse etter DESIGN.md, målt ved fire bredder; VoiceOver er ikke testet (utsatt, Story 4.2). 5 Kodekvalitet: Ruff og format rene, importreglene holdt. 6 README: delen «Endre innstillinger» beskriver bekreftelsen. 7 Ryddighet: ingen hemmeligheter, lærerens PDF er ikke i Git.

**Avvik og begrunnet utsettelse.** (a) FR-25 ved 1366 × 768 og «bare setningen fra oversikten» er ikke meldt for hånd; det er ikke utsatt, men markert som uverifisert for hånd og dekket av målingen i Chrome og av testen. Brukeren kan melde det i Story 3.3-testen, som bruker samme side. (b) VoiceOver og listesemantikk: utsatt til Story 4.2 og 4.4 (NFR-11, WCAG 2.2 SC 4.1.3 og 1.3.1), `deferred-work.md`. (c) Hele FR-21 og gate M3: bryteren er Story 3.3. (d) Gjenstår før avslutningen: BMAD Review-kommentar i PR-en, grønn CI før og etter fletting, sesjonseksport og logger etter fletting.

## 2026-12-01 – Pull request #66, CI og fletting av story 3.2 (DR-7, DR-9)

**Pull request.** PR #66 ble åpnet etter brukerens godkjenning av commit, push og PR (fletting ble spurt om separat). BMAD Code Review-kommentaren navngir commiten til hvert rettet funn; alle 11 permalenker (spesifikasjonen, QA-loggen, KI-styringsloggen og de åtte commitene) ble hentet fra den publiserte kommentaren og svarte 200. **CI på PR-en** (commit `0f15b55`): «Tests and Ruff» bestått (1807 bestått, Ruff og format rene; Docker-testen kjører i CI, så antallet er ett høyere enn lokalt) og «Setup on Windows without Docker» bestått. PR-en var `MERGEABLE` og `CLEAN`.

**Fletting.** Brukeren godkjente flettingen; PR #66 er flettet som `766402c7395c65d971f715b4468fee2740206b43`. **CI på `main`** (kjøring 46639885693): bestått, 1807 bestått. Lokal `main` er hentet og lik `origin/main` (`766402c`).

**Kontroll mot kriteriet om commits.** `git log --oneline 5629d36..0f15b55` på grenen: `8acea7d` (bygg), `62046e3`, `abb01a4`, `4846756`, `fe2a9ca`, `f7f2f66`, `ab6fae0` (reviewrettinger) og `0f15b55` (dokumentasjon). Ingen reviewcommit er byggecommiten.

**Ikke gjort / uverifisert.** Story 3.3 er ikke startet. VoiceOver, FR-25 ved 1366 × 768 i Safari og «bare setningen fra oversikten» er ikke bekreftet for hånd (se tidligere seksjoner og `issues.md`).

**Sesjonseksport og personvernkontroll (DR-5, NFR-4).** Brukeren kjørte `/export 3-2-2026-12-01.txt`. Claude maskerte stien til prosjektet og brukernavnet (2 linjer endret), skannet den maskerte filen etter brukernavn, absolutte stier, midlertidige mapper, e-post, IP-adresser og økt- og agent-ID-er (null treff), slettet den umaskerte kopien og la den maskerte i `.logs/mounia-03/sessions/3-2-2026-12-01.txt` (676 linjer). Dokumentene og kodens tilføyde linjer er skannet før hver commit uten treff (bare testpassordet `testbedrift-a` fra seed-filene og README). Eksporten dekker økta fram til eksporten, ikke avslutningen etterpå.

## 2026-12-01 – Story 3.3: bryteren for uvanlige uker, bygging, review og rettelser (FR-16, FR-21, FR-25, SM-3; AD-4, AD-7, AD-10, AD-11, AD-17; NFR-6, NFR-10, NFR-11; DR-7, DR-9)

**Hva ble bygd og kontrollert mot hva.** Claude leste først den originale sensorveiledningen (lokalt; teksten er hentet med PDFKit gjennom et lite Swift-program, siden `pdftotext` og `pdftoppm` mangler; hashen `a0069856…` stemmer med kravkontrollen 30. november), `epics.md` (story 3.3 og Epic 3), `epic-3-context.md`, PRD (FR-2, FR-16, FR-21, FR-25, SM-3, NFR-6, NFR-10, NFR-11, DR-6, SM-C2), arkitekturen (AD-7, AD-10, AD-11), EXPERIENCE.md (UX-DR25, UX-DR37, meldingskatalogen), DESIGN.md, mockupen, regnearket (E1, E2, E4, E8, FR-21 d), spesifikasjonen og loggene for story 3.2, `deferred-work.md` og `issues.md`. **Uverifisert kilde:** lærerens tilbakemelding på briefen finnes ikke som fil i repoet; bare utdraget `extract-teacher-feedback.md`, PRD-tilbakemeldingen og sitatene i loggene er lest. Brukeren godkjente spesifikasjonen (ca. 3 000 tokens, over BMADs 1 600, beholdt hel) ved sjekkpunkt 1, sammen med commits på story-grenen og push og PR.

**Korrigering (2026-12-09):** denne kildepåstanden var feil. `_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/tilbakemelding-product-brief.md` har ligget i repoet siden commit `f93187b783c39ef5c9bbb4b6d4f97a20397d094d` (2026-10-06), altså også 1. desember da denne oppføringen ble skrevet. Funnet i den endelige leveransekontrollen av Del 1, 2026-12-09. Den opprinnelige teksten over er bevart uendret, ikke omskrevet.

**Bygget** (byggecommit `8d76125edfc8a7fdc96c7cd3c77986f5734d525d`): ruta `/innstillinger/uvanlige-uker/` (bare POST, innlogget, tilbake via `return_path`, bare bedriftens egen rad), `UnusualWeeksForm` som deler valgsjekken med innstillingsskjemaet, `save_unusual_weeks`, teksten for begge tilstander (`explanation/unusual_switch.py`), malen `_unusual_switch.html` i `_chart.html` etter forklaringen, stilen og de 17 linjene i `app.js`. Skjemaet sender alltid en eksplisitt tilstand, så dobbel innsending, oppdatering og Tilbake gir samme resultat (NFR-10).

**Automatiske tester.** Baseline 1806 bestått og 1 hoppet over (Docker-testen); etter bygget 1855 bestått og 1 hoppet over (49 flere: 42 i de nye og endrede testfilene; resten er ekstra tilfeller i eksisterende parametriserte tester, som ikke er kontrollert enkeltvis). `tests/test_unusual_weeks_switch.py` (39 tester) dekker hver rad i I/O-matrisen: fra og til for E8-produktet med verdiene lest fra regnearket (AD-17), at varselet verken kommer eller forsvinner, at diagrammet fortsatt merker ukene og at arbeidsarket lister de utelatte ukene og antall uker brukt, «(uendret)» for Strøsand 25 kg, uten skript (knappen er der og ikke skjult), manglende og ukjent verdi fra begge tilstander, produkt uten salgsuker, to bedrifter, CSRF, GET gir 405, ingen innlogging, returadressen (åtte tilfeller) og stilreglene. `tests/test_core_flow.py` kjører hele SM-3-flyten fra innloggingen med det ekte passordet (åpne produkt, salgshistorikk, utregning og scenarioer, så uvanlige uker, sikkerhetsmargin og metode, hver verdi fra regnearket). Skriptet kjøres i `node` mot en liten falsk side (knappen skjules, skjemaet sendes ved endring, `submit` der `requestSubmit` mangler). **Mutasjonskontroll:** 20 regler, 20 fanget. Første kjøring hadde én overlever (en ukjent verdi tolket som «holdt utenfor»), fordi testen startet fra en tilstand som allerede var «holdt utenfor»; testen kjøres nå fra begge tilstander og mutasjonen ble fanget.

**Feil funnet ved måling, ikke av testene (DR-9).** Layoutmålingen i hodeløs Chrome 120 (gammel modus; den nye krasjet ved oppstart) mot en lokal server med en egen database `prognose_s33` viste at hele bryterteksten var halvfet og at omfangssetningen havnet på samme linje som resten: den globale `label`-regelen (13 px, halvfet) rakk bryteren, og `switch-scope` var en id, ikke en klasse. Rettet i bygget og festet av `test_the_switch_text_is_body_text_with_only_the_state_in_bold`. Den første målekjøringen etter rettelsen ga samme tall som før, fordi Claude hadde skjult utdataene og skriptet stoppet ved innloggingen (Chrome var allerede innlogget); det ble oppdaget fordi høydene ikke endret seg, og målingen ble kjørt på nytt med synlige utdata. Resultatet står bare her for den kjøringen som faktisk fullførte.

| Måling i hodeløs Chrome 120 (10025, E8) | Resultat |
|---|---|
| Sporet | 40 × 22 px ved 320, 390, 820 og 1366 px |
| Etiketten under berøringsemulering | minst 44 px høy; knappen skjult med skriptet |
| Sidelengs rulling | ingen ved 320, 390, 820 og 1366 px (dokumentbredden er lik visningsbredden) |
| FR-25 ved 1366 × 768 med bekreftelsen | bestillingsmengden slutter på 423 px og varselet på 530 px av 768 |
| Tilgjengelighetstreet | én `switch` med navnet «Uvanlige uker tas med.», beskrivelsen «Slå av for å holde dem utenfor. Endringen gjelder alle produkter i bedriften.» og tilstanden valgt |
| Fokusring | `3px solid` blå |
| Museklikk og mellomrom | «41,0 → 21,3» og «21,3 → 41,0» |
| Skript av | knappen «Lagre» vises og sender begge endringene |

**Kontrast regnet ut fra tokenene:** sporet av 3,75:1 og på 6,60:1 mot hvitt, den hvite knotten 3,75:1 på grått spor, omfangsteksten 6,97:1, bekreftelsen 8,64:1; alle over 3:1 for ikke-tekst og 4,5:1 for tekst.

**Feil i KI-generert kode funnet av BMAD Code Review (DR-9).** Tre skrivebeskyttede `general-purpose`-underagenter (Blind Hunter, Edge Case Hunter, Verification Gap); kontrollsummen av `src/`, `tests/`, `_bmad-output/`, `docs/`, `data/` og `reference/` var lik før og etter (`59d768b2d311c67c`). 19 rader i Review Triage Log i spesifikasjonen (22 punkter fra granskerne, noen slått sammen): 1 rettet i egen commit (`30f1c583dad2c6252d3b7fa493c398861db297b8`: testen av produkt uten salgsuker sjekket ikke krokene som skriptet trenger), 6 falske (blant dem «ingen vern mot to veksler» og «Tilbake kan gi feil boks», som begge motsies av koden og testene), 9 avvist som lav risiko eller utenfor det som er rimelig, 2 utsatt (fokus og rulleposisjon etter omlastingen, og det tilgjengelige navnet; til story 4.2 og 4.4 i `deferred-work.md`), 1 uten funn (Verification Gap). Reviewen fant ingen feil i selve koden; funnene er hull i tester eller tilgjengelighetsvalg.

**Kontroll av commitkriteriet.** `git log` på grenen viser byggecommiten `8d76125` først og deretter reviewcommiten `30f1c58`; ingen reviewrettelse er byggecommiten. Godkjenningen av commitene ble spurt én gang, ved sjekkpunkt 1.

**Uverifisert.** VoiceOver og skjermleser (story 4.2 og 4.4); fokus etter omlastingen (se «Manuelle tester» under); Safari, iPhone og layoutmålinger i andre nettlesere enn Chrome 120 er brukerens (se under).

## 2026-12-01 – Manuelle tester av story 3.3 i Safari og på iPhone 13, og avviket ved 820 × 820 (FR-16, FR-21, FR-25, NFR-6, NFR-10; DR-9)

**Oppsett.** Claude startet en utviklingsserver på 127.0.0.1:8033 mot en egen testdatabase (`prognose_s33`, lastet med seed-dataene; den vanlige databasen ble ikke rørt) og åpnet innloggingen med `open -a Safari`; ingen Safari-faner eller vinduer ble styrt av Claude. For iPhonen startet brukeren en egen server med `PROGNOSE_LAN_HOST` satt midlertidig, uten kodeendring (NFR-3), og stoppet den etter testen.

**Resultat meldt av brukeren (1. desember 2026).** macOS 15.6.1, Safari 18.6 og en fysisk iPhone 13 med iOS 27.0.1. Bryteren er satt tilbake til «tas med» på Mac og iPhone; scenarioprosenten ble gjenopprettet til 10 %.

| Punkt i testplanen | Meldt | Merknad |
|---|---|---|
| 1. 10025 (E8): museklikk på bryteren | Bestått | «Grunnprognose: 41,0 → 21,3»; bekreftelse, diagrammarkeringer og varsler stemmer; uke 43 og 44 holdes utenfor, uke 41, 42 og 45 brukes, tre uker brukt i beregningen |
| 2. Tastatur: Tab og mellomrom | Bestått funksjonelt | Synlig blå fokusramme; «21,3 → 41,0»; varselet beholdt; siden rullet til toppen etter omlastingen. **Fokus etter omlastingen er ikke verifisert** (utsatt, story 4.2) |
| 3. 10012 (Strøsand 25 kg) | Bestått | «14,3 → 14,3 (uendret)»; bestillingsforslaget fortsatt 11; bryteren satt tilbake |
| 4. Oppdatering og Tilbake | Bestått | Bekreftelsen forsvinner, innstillingen beholdes, bryteren samsvarer med teksten |
| 5. Skript av (Safari → Innstillinger → Sikkerhet) | Bestått | «Lagre» vises og endringen virker; med skriptet på igjen er knappen skjult |
| 6. FR-25 ved 1366 × 768 i Safari (story 3.2-punktet) | Bestått | Bestillingsmengde, tillitsmerke og begge varsler synlige uten rulling med bekreftelsen. Fra oversikten ble scenarioprosenten endret 10 → 20 %, og bare setningen ble vist (story 3.2-punktet «bare setningen» er dermed verifisert for hånd) |
| 7. Smale bredder (320 × 820, 390 × 820, 820 × 820) | **Delvis bestått** | Bryteren og teksten er lesbare. Ved 820 × 820 i Safari kunne oversikten forskyves sidelengs (se under) |
| 8. iPhone 13 | Bestått | Bryteren virker, bekreftelsen er lesbar, «Lagre» er skjult, ingen automatisk zoom, «14,3 → 14,3 (uendret)» |

**Avviket i punkt 7: undersøkelse.** *Målt av Claude i hodeløs Chrome 120* (mobilemulering og skrivebord, 320, 390, 820, 900 og 901 px, oversikten og produktsiden): dokumentbredden er lik visningsbredden, ingen element stikker utenfor skjermbredden (diagrammets egen rulleramme på produktsiden er unntatt, og oversikten har ingen), og det er ingen `fixed`- eller `sticky`-elementer; bare skip-lenken er absolutt plassert, og den flyttes vertikalt. *Endringen kan ikke være årsaken:* HTML-en til `/produkter/` fra baseline `c191023` og fra grenen er byte-identisk, og CSS-en til story 3.3 er bare tilføyd (ingen linje fjernet) for klasser som ikke finnes på oversikten. *Kontrolltest av brukeren i Safari ved 820 × 820:* en vanlig HTML-side uten noe fra Prognose beveger seg ikke sidelengs; oversikten og produktsiden Isskrape (10007) kan forskyves mot høyre, men ikke mot venstre; konsollen viser `[document.documentElement.scrollWidth, clientWidth, innerWidth, scrollX]` = `[820, 820, 820, 0]` etter bevegelsen, altså ingen horisontal overflyt og `scrollX` 0.

**Vurdering.** Målingene viser at det ikke er horisontal overflyt, og at bevegelsen ikke kommer fra story 3.3. At bare Prognose-sidene beveger seg, og bare mot høyre, passer best med Safaris sveipebevegelse for «tilbake» (to-fingers sveip mot høyre flytter siden og viser et tomt område til venstre): kontrollsiden ble åpnet som første side i en ny fane og har ingen historikk å gå tilbake til, mens Prognose-sidene har det (innlogging, oversikt, produkt), og det finnes ingen historikk framover, som forklarer at venstre ikke virker. Det samme mønsteret er ført 29. november for story 2.11 (320 px, bevegelsen gikk tilbake av seg selv). **Forbehold:** forklaringen er ikke bekreftet. Den ville vært bekreftet av at kontrollsiden også beveger seg mot høyre når den er åpnet etter en annen side, eller at Prognose-oversikten ikke beveger seg i en ny fane uten historikk; ingen av delene er kjørt (brukeren ba om å ikke gjenta tester uten relevant grunn). Ingen kode er endret, fordi ingen årsak i appen er funnet; punktet er ført i `issues.md` som løst med forbehold, med kontrolltesten som gjenstår for story 4.4s sjekkliste.

**Uverifisert etter denne runden:** fokus etter omlastingen og skjermleser (story 4.2 og 4.4); kontroll av 320 × 820 og 390 × 820 for sidelengs rulling i Safari er ikke bekreftet uttrykkelig av brukeren (bare «lesbar»); iOS-versjonen for story 3.2-testen.

## 2026-12-01 – Samlet krav- og avvikskontroll for story 3.3 mot BMAD, lærerfeedback og sensorveiledningen (FR-16, FR-21, FR-25, SM-3; DR-5, DR-7, DR-9)

**Kilder.** Epics.md (story 3.3), PRD-kravene i spesifikasjonen, den originale sensorveiledningen (PDF, hash `a0069856…`, lest 1. desember), lærerens PRD-tilbakemelding (`tilbakemelding-prd.md`) og utdraget av briefstilbakemeldingen (`extract-teacher-feedback.md`). **Uverifisert kilde:** lærerens tilbakemelding på briefen som fil.

**Korrigering (2026-12-09):** denne kildepåstanden var feil. `_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/tilbakemelding-product-brief.md` har ligget i repoet siden commit `f93187b783c39ef5c9bbb4b6d4f97a20397d094d` (2026-10-06), altså også 1. desember da denne oppføringen ble skrevet. Funnet i den endelige leveransekontrollen av Del 1, 2026-12-09. Den opprinnelige teksten over er bevart uendret, ikke omskrevet.

**Akseptkriteriene i epics.md mot testene og målingene.**

| Kriterium (story 3.3) | Dekket av | Status |
|---|---|---|
| Bryteren under forklaringen etter en strek, ekte avkrysningsboks med `role="switch"`, skjema til `/innstillinger/uvanlige-uker/`, 40 × 22 px, tilstanden i fet tekst, hva bryteren gjør og omfangssetningen; den utelatte tilstanden speiler | `test_the_switch_stands_after_the_legend_in_a_post_form_with_a_real_checkbox`, `test_the_excluded_state_mirrors_the_included_one`, stilreglene, Chrome-målingen | Oppfylt; teksten for «holdt utenfor» er ny og står i meldingskatalogen |
| Mus, berøring og mellomrom bytter innstillingen og siden lastes på nytt med bekreftelsen | HTTP-testene, Chrome (mus og mellomrom), Safari og iPhone (brukeren) | Oppfylt |
| Uten skript sender «Lagre»; `app.js` skjuler den og sender ved endring; 44 × 44 px mål, sporet 40 × 22 px | `test_without_the_script_the_button_lagre_is_there_and_not_hidden`, node-testen, `test_the_switch_and_the_button_have_44_pixel_targets_on_a_touch_screen`, Chrome uten skript, Safari uten skript (brukeren) | Oppfylt |
| E8-produktet: «Grunnprognose: 41,0 → 21,3», diagrammet merker ukene, varselet «holdt utenfor», «Prognoseutregning» lister utelatte uker og antall uker brukt; tilbake gir verdiene tilbake og varselet kommer og forsvinner ikke | `test_switching_off_the_demo_product_…`, `test_switching_back_…`, `test_the_chart_still_marks_…` (verdiene fra regnearket) og brukerens test av 10025 (uke 43 og 44 utelatt, uke 41, 42 og 45 brukt, tre uker) | Oppfylt |
| SM-3: en automatisk test logger inn, åpner et produkt, sjekker historikk, utregning og scenarioer og endrer metode, sikkerhetsmargin og uvanlige uker og ser hver verdi endres; sammen med SM-1 er Must-målet passert (DR-6, SM-C2) | `tests/test_core_flow.py` og `tests/test_reference_examples.py` (SM-1) | Oppfylt: begge består, så Should-arbeid kan starte etter denne storyen |
| To bedrifter; to-kontotesten dekker ruta; to ganger, oppdatering og tilbake gir samme resultat | `test_company_a_switches_only_its_own_setting`, `test_the_post_takes_the_company_from_the_login_and_not_from_the_form`, `test_the_same_state_sent_again_…`, `test_a_double_submit_before_…`, `test_a_reload_and_a_second_page_…`, Safari (oppdatering og Tilbake) | Oppfylt. `test_isolation.py`s liste ROUTES gjelder bare sider som viser data, og story 3.1s rute står heller ikke der; to-kontotesten for ruta ligger i den nye testfilen |

**Lærerens tilbakemelding.** Briefens kjerneflyt «juster metode, margin og avvik og se at prognosen endres» (suksesskriteriet som synlig endrer utdataene) er nå mulig i appen og kjøres av en automatisk test gjennom nettsiden (SM-3), med verdiene lest fra regnearket slik PRD-tilbakemeldingens punkt om konsekvenser som kan testes ber om. Beslutningene om metode, margin og uvanlige uker er dokumentert med begrunnelse (spesifikasjonens Design Notes, meldingskatalogen).

**Sensorveiledningen (kriterium 1 til 7).** (1) Prosess: byggecommit før reviewcommit, én rettelse per commit, branch, PR med BMAD Review-kommentar (kommer), KI-styringslogg #59, arbeidslogg, QA-logg og sesjonslogg; commit-fordelingen er jevn. (2) Funksjonalitet: kjerneflyten er komplett fra innlogging til endret verdi, stabil ved gjentatte handlinger og feil input. (3) Testing: 1855 tester, 20 mutasjoner fanget, manuelle tester dokumentert, spor av kodegjennomgang. (4) Design: tilgjengelighet i kode og målinger (fokusring, kontrast, berøringsmål, forced-colors), tilpasning til fire størrelser; VoiceOver er ikke kontrollert. (5) Kode: delt valgsjekk, ingen duplisering av innstillingsskjemaets logikk. (6) README: oppdatert for bryteren og testene; skjermbilder, kort opptak, mappeoversikt, lenker til prosessdokumentene og oppsettstiden mangler fortsatt (story 4.1). (7) Repoet: ingen løse filer, ingen hemmeligheter; målefiler og skjermbilder ligger utenfor repoet, og måledatabasen `prognose_s33` er ikke en del av det.

**Avvik og hvordan de er håndtert.**
1. *BMAD-steg 5 setter spesifikasjonen til `done`.* Spesifikasjonen står på `in-review` og sprintstatusen på `review` til flettingen, fordi brukeren ba om at storyen ikke erklæres ferdig før alle krav er verifisert. Settes `done` etter flettingen.
2. *BMAD-steg 3 lar en underagent bygge.* Bygget er gjort direkte; underagenter brukes bare til BMAD Code Review (brukerens faste regel).
3. *Spesifikasjonen er over BMADs 1 600 tokens.* Beholdt hel etter brukerens godkjenning ved sjekkpunkt 1.
4. *Code Map nevner `src/web/urls.py`.* Ruta ligger i `src/prognose/urls.py`; rettet i Implementation Notes.
5. *Fokus etter omlastingen og skjermleser* er ikke løst; utsatt til story 4.2 og 4.4 (NFR-11, WCAG 2.2 SC 2.4.3, 3.2.2 og 4.1.3) i `deferred-work.md`.
6. *Forskyvningen ved 820 × 820 i Safaris responsive visning* er ikke fra story 3.3 og er ikke horisontal overflyt, men årsaken er **ikke bekreftet** (forklaringen er Safaris tilbakesveip). Ingen kodeendring; kontrolltest til story 4.4s sjekkliste (se «Manuelle tester»).
7. *FR-21 og FR-25 er fortsatt «delvis bygd»*, med grunn og oppfølging i statustabellen (sesongjustering i story 5.1; skjermleser og siste FR-25-gjennomgang i story 4.2 og 4.4).
8. *SM-3 er bevist av en automatisk test*, men Must-målets endelige sjekk (SM-2 på siste commit, innleveringsfristen mot Canvas) hører til story 4.3 og 4.4.

**Ustabile testmønstre.** De nye testfilene og de berørte filene ble kjørt fem ganger på rad (155 tester, alle bestått hver gang). Absens-sjekkene mot hele sider bruker ord, ikke korte tall; én presensjonssjekk av tall mot hele siden (salgshistorikken i SM-3-testen) kunne bestå ved en tilfeldighet og er byttet ut med en lesing av raden «Solgt» (egen commit `85994ef`). Ingen test avhenger av klokken utover notatets ti minutter, som tidligere stories allerede dekker.

**Personvern og sikkerhet.** Skanning av diffen mot baseline og av den nye spesifikasjonen etter lokale stier, brukernavn, e-postadresser, IP-adresser, hemmeligheter og midlertidige stier: ingen treff (passordet i SM-3-testen er testbedriftens offentlige testpassord fra README). Ruta krever innlogging, bare POST, CSRF-beskyttelse, returadressen er en sti i appen, og bare den innloggede bedriftens rad skrives (testet, inkludert et falskt `company`-felt).

## 2026-12-01 – Pull request #68, CI og fletting av story 3.3 (DR-7, DR-9)

Brukeren godkjente push, PR og BMAD Review-kommentar ved sjekkpunkt 1, og godkjente flettingen etter grønn CI. PR #68 ble åpnet med en BMAD Review-kommentar der hvert av de 19 radene har beslutning og commit; de permanente lenkene (sju) ble kontrollert mot den publiserte kommentaren: seks svarte 200 med en gang og én (`docs/ki-styringslogg.md`) ga et midlertidig 503 fra GitHub og svarte 200 ved ny kontroll. **CI på PR-en:** «Tests and Ruff» bestått (kjøring 46662102433, 1856 bestått; én mer enn lokalt fordi Docker-testen kjører i CI) og «Setup on Windows without Docker» bestått (kjøring 46662102015). PR-en var `CLEAN` og kunne flettes uten konflikter, og ble flettet med `gh pr merge --merge`: flettecommit `aac9509790087ecb7a95bf29b161ff2f2c051824`, foreldre `c191023` og `ee32a45`. **CI på `main`:** kjøring 46663272562 på `aac9509` er bestått (1856 bestått). Lokal `main` er synkronisert (`git pull --ff-only`). Spesifikasjonen og sprintstatusen for story 3.3 står på `done`. Resultatet gjelder de samme testene som før flettingen; ingen tester ble kjørt på nytt lokalt etter den. **Gjenstår etter flettingen:** sesjonseksporten av økta (`/export`, maskert) og avslutningsloggene i en dokumentasjons-PR; fokus etter omlastingen og VoiceOver (story 4.2 og 4.4); kontrolltesten for forskyvningen ved 820 × 820 i Safari (story 4.4). Story 3.4 finnes ikke (Epic 3 har tre stories), og `/clear` er ikke brukt.

## 2026-12-01 – Story 4.1: README for sensor, oppsettstid, skjermbilder og review (DR-1, DR-2, DR-4, DR-7, DR-9, DR-10; SM-2; NFR-1, NFR-3, NFR-4, NFR-6; AD-13)

**Hvorfor.** Story 4.1 er README-en sensoren følger. Brukeren ba om Story 3.4, som ikke finnes (Epic 3 har tre stories), og valgte Story 4.1 i stedet. Spesifikasjonen er `spec-4-1-set-up-and-try-prognose-from-the-readme.md` (ca. 3 500 tokens, godkjent hel av brukeren). Bygget gjorde en underagent uten forhåndskontekst fra spesifikasjonen alene (BMAD-steg 3); hovedøkta verifiserte diffen selv.

**Oppsett for klonetesten.** Claude Code (byggeagenten) kjørte testen 1. desember 2026, ingen person. macOS 15.6.1 (24G90) på Apple M1, uv 0.12.13, Docker Desktop 4.99.0 med Docker 29.9.3 og Compose v5.7.0, Git 2.39.5. `git clone` av `main` (`04387b5`) til en mappe med et annet navn enn repoet, så Compose lagde sitt eget prosjekt; den lokale databasen ble stoppet med `docker compose stop` mens testen gikk og startet igjen etterpå (frisk, volumet urørt). Imaget `postgres:18.7` og Python 3.13.15 lå på maskinen fra før. uv fikk en tom pakkebuffer og hentet pakkene. Klonen, bufferen og klonens volum ble slettet.

| Steg | Tid (sekunder) |
|---|---|
| `git clone` | 1,274 |
| `docker compose up -d --wait` | 2,911 |
| `uv sync --locked` | 0,898 |
| `migrate` | 2,887 |
| `load_seed` | 0,410 («Lagde .secret_key …», «Lastet 2 bedrifter med 62 produkter og 5016 salgsuker.») |
| `runserver --insecure` til første svar | under 4 |
| Innlogging som 1001 med `curl` og CSRF-token | POST `/` ga 302 til `/produkter/`, så 200 «Produktoversikt – Prognose» |
| Fra start av `git clone` til innlogget (klokketid) | 30 |

`git clone` pluss de fire kommandoene før `runserver` tok 8,38 s; resten av de 30 s var pausene mellom verktøykallene. **Ikke målt:** nedlasting av PostgreSQL-imaget (167 MB og 17 s ved målingen 17. november 2026, ikke gjentatt), tiden for å installere uv og Docker Desktop og størrelsen på Docker Desktop-nedlastingen, nedlasting av Python, og en person som følger README. Én kjøring på én maskin. Kjøringen på den pushede grenen er ført i oppføringen om pull requesten.

**Feilene README peker på.** Meldingene er fra macOS.

| Feil | Gjenskapt | Melding |
|---|---|---|
| Port 15432 i bruk | ja (en kopi av `compose.yaml` mens den lokale databasen kjørte) | `Bind for 127.0.0.1:15432 failed: port is already allocated` |
| Port 8000 i bruk | ja | `Error: That port is already in use.`, avslutningskode 1; `runserver --insecure 8001` svarer 200 |
| Databasen stoppet | ja for appen og for `migrate`; **ikke** for `load_seed` | appen svarer 503 med «Prognose får ikke kontakt med databasen»; `migrate`: `OperationalError: connection failed: connection to server at "127.0.0.1", port 15432 failed: could not receive data from server: Connection refused`; siden svarer 200 igjen etter `docker compose up -d --wait` |
| `DisallowedHost` | ja (`Host: 192.168.1.20:8000`, feilsøking av) | nettleseren viser den norske siden «Noe gikk galt, og siden kunne ikke vises» (400), og bare terminalen viser `DisallowedHost: Invalid HTTP_HOST header` |
| `docker` finnes ikke i PATH | ja | `zsh:1: command not found: docker` |
| Docker Desktop ikke startet | **nei** | en lignende melding ble laget med en feil `DOCKER_HOST` (`failed to connect to the docker API at unix:///nonexistent/docker.sock; …`), ikke med Docker Desktop avsluttet; README sier det |
| Windows-rettingene (WSL, virtualisering) | **nei** | fra Dockers side (hentet 1. desember 2026); ingen Windows x64-PC |

**Telefontesten (AD-13).** Med `PROGNOSE_LAN_HOST` satt til maskinens private adresse og `runserver --insecure <samme adresse>:8000` svarte `http://<adressen>:8000/` med 200, og `http://127.0.0.1:8000/` fikk ikke svar. Ingen adresse står i noen fil. Ikke prøvd på den ekte iPhone 13 (se «Uverifisert»).

**Skjermbilder.** En egen database `prognose_shots` på samme server (slettet etterpå; den vanlige databasen urørt), `migrate` og `load_seed` med `DATABASE_URL`, sidene tegnet med Djangos testklient (innlogging uten økt, oversikten og 10012 innlogget som 1001) med stilarket og scriptet satt inn i HTML-en, og tatt i Chrome 120 uten vindu: `innlogging.png` 820 × 700 (29 151 byte), `produktoversikt.png` 1366 × 900 (188 426 byte) og `produktskjerm-strosand-25-kg.png` 1366 × 1100 (274 111 byte). Byggeagenten og hovedøkta så på bildene: bare «Testbedrift A» og seed-produktene, ingen personopplysninger. README sier hvordan de er laget, siden de ikke er tatt fra en kjørende server i en nettleser. Første forsøk viste «Lagre» fordi scriptet kjørte før siden fantes; scriptet ble flyttet til slutten av `<body>`.

**Automatiske tester.** 1856 bestått før (CI på `main`, kjøring 46666890361); 1881 bestått etter, ingen hoppet over når `docker` er i PATH (jeg kjørte én gang uten `docker` i PATH, og testen av `compose.yaml` ble da hoppet over, som README sier). `tests/test_readme.py` har 25 tester: lenker og anker, HTTPS, bildene, toppen og rekkefølgen, kommandoene, innloggingene, versjonene, telefonkommandoen, mappelisten, lisensen, formatet i `issues.md`, begge produkttabellene mot regnearket, seed-filene og kjernen, «Prøv selv» mot regnearket og de tegnede sidene, og personopplysninger og lokale stier. Ingen forventet tall er skrevet i testen. Byggeagenten kjørte fire bevisste README-mutasjoner, og hver ga en feilende test. Ruff, `ruff format --check` og `makemigrations --check` er rene. Testene i `tests/test_readme.py` ble kjørt fem ganger på rad, alle bestått, og igjen etter reviewrettingene.

**Review (BMAD, DR-7).** Tre skrivebeskyttede `general-purpose`-underagenter etter steg 4 i `bmad-build` (Blind Hunter 20 funn, Edge Case Hunter 18 funn, Verification Gap ingen funn og fem andre merknader) og et fjerde lag, Acceptance Auditor (6 funn), med prompten fra `bmad-code-review`. Kontrollsummen av alle sporede filer var lik før og etter (`4b3b55b9df7339c5` og `251dbc0d4a06d465`), og `git status` uendret. 35 rader i Review Triage Log i spesifikasjonen: 23 rettet i 13 commits (byggecommit `5b8ca3a` først, så `c2d760a`, `2f857e3`, `3d897ab`, `a2966be`, `3cb2907`, `2b30b32`, `9a31982`, `9d4673a`, `aaaa7c9`, `878b378`, `7f61f1b`, `b995143`, `8142c25`) og 12 avvist (fire av dem falske). Ingen intent_gap eller bad_spec, så ingen runde tilbake. Rettelsene gjorde byggeagenten, den samme som bygde (BMAD-steg 4), og hovedøkta leste diffene og kjørte hele suiten.

**Feil i KI-generert tekst og kode funnet (DR-9).**

| Feil | Funnet av | Rettelse |
|---|---|---|
| Gamle README sa at feil vert «viser Django `DisallowedHost`», men nettleseren viser en norsk feilside (400), og `DisallowedHost` står bare i terminalloggen | målingen under bygget | README sier det slik |
| Omskrivingen slettet dokumentasjon som var sann og testet (uten-skript-veien, `10,0`, bekreftelsene, ti minutter, «ikke bytt», oppstart uten nett på macOS) | Blind Hunter og Edge Case Hunter | tatt tilbake, `2f857e3` |
| README påsto mer enn det var målt eller testet: «tatt av den ekte appen», «8,4 s» uten forklaring, «minste» versjoner som var testede versjoner, «hver av dem dekkes av …», `load_seed` som gjenskapt uten å være kjørt, trinn 8 om eksempler som ikke fantes | Blind Hunter og Acceptance Auditor | `a2966be`, `8142c25` |
| Windows-teksten sa «støttet» og «forbi oppdateringsperioden» uten dom, nevnte ikke Windows Server-løperen og så bort fra at Home er uklart | Blind Hunter | `3d897ab` |
| Spesifikasjonen hadde hele stien til midlertidig mappe med kontonavnet (NFR-4) | Blind Hunter | `c2d760a`, og en test over alle sporede spesifikasjoner |
| Testen av skjermbildemappa feilet når `.DS_Store` dukket opp | Edge Case Hunter | `9d4673a` |
| README lot avgrensningen stå som bare et sitat og nevnte ikke iPad- og Android-størrelsene fra QA-loggen | Acceptance Auditor | `7f61f1b`, `b995143` |

**Krav- og avvikskontroll (før PR).**

| Kilde | Krav | Status |
|---|---|---|
| Sensorveiledningen, kriterium 6 (README) | beskrivelse og skjermbilde, forutsetninger med versjoner, eksakte kommandoer, `.env.example`, testbrukere og testkommandoer, mappeoversikt og lenker, tilpasset README | oppfylt; **ikke** oppfylt: total oppsettstid på en ren maskin og Windows med Docker Desktop (begge sagt i README) |
| Sensorveiledningen, kriterium 1 | sporbar plan–kode, commits, grener, PR, sporbar KI-bruk | byggecommit før rettingene, 13 rettingscommits med hash i triagen, KI-styringslogg #60, arbeidslogg, QA-logg og sesjonslogg; PR med BMAD Review-kommentar kommer |
| Sensorveiledningen, kriterium 2 | det utelatte er beskrevet og begrunnet | README har avgrensningen, begrunnelsen med lærerens ord, begrensningene og de ubygde bør-ha-kravene |
| Sensorveiledningen, kriterium 7 | ingen hemmeligheter, ingen løse filer i rota, ingen store binærfiler | tre PNG-filer på til sammen 0,5 MB i `docs/skjermbilder/`; skanning av diffen mot lokale stier, brukernavn, e-post, nøkler og IP-adresser ga ingen treff utenom eksempeladressen `192.168.1.20` i telefonteksten (et eksempel) |
| Lærerens tilbakemelding på briefen | avgrensningen kalles «klok» | README siterer begge setningene og kaller det lærerens vurdering, ikke en godkjenning |
| Lærerens tilbakemelding på PRD-en | ærlig scope, kjente begrensninger | begrensningene (trend, R-8, gruppens egne regler, ikke bygd) står i README; punktet om kutt-linje, FR-17b og SM-10 hører til andre stories |
| BMAD | steg 1 til 5, én retting per commit, bygg før rettinger | fulgt; avvikene under |

**Avvik og hvordan de er håndtert.**
1. *Spesifikasjonen er over BMADs 1 600 tokens.* Beholdt hel etter brukerens godkjenning ved sjekkpunkt 1, med begrunnelse (ett mål, tolv README-deler).
2. *`bmad-code-review`-skillen lot seg ikke rendre* («render entry is missing: …/workflow.md»). Reviewen ble kjørt etter steg 4 i `bmad-build` med tre lag, pluss Acceptance Auditor med prompten fra skillens `customize.toml`. Ført i `issues.md`; ikke løst.
3. *Én retting per commit:* byggeagenten samlet funn i commits per rotårsak (for eksempel alle utsagn i README som gikk lenger enn målingen). Acceptance Auditor mente tre av commitene burde vært delt; jeg vurderte dem som én rotårsak hver, og historikken er ikke skrevet om. Brukeren kan avvise vurderingen.
4. *Funnet BH-1 rettet en fil som er denne spesifikasjonen,* selv om BMAD sier at et funn som krever endring av spesifikasjonen avvises. Beholdt som unntak fordi det fjerner en personvernlekkasje (NFR-4), og bare Implementation Notes er endret.
5. *`epics.md` og spinen er endret* (AD-13) med rader i endringsloggene; brukeren godkjente endringen. Hashen i radene er `5b8ca3a`.
6. *Spesifikasjonen står på `in-review` og sprintstatusen på `review`* til de manuelle testene er ført og flettingen er godkjent.
7. *Story 3.4 finnes ikke*; brukeren valgte Story 4.1.

**Ustabile testmønstre.** De nye testene leser sider gjennom elementet som holder en verdi, ikke ved å søke etter korte tall i hele sider; det eneste kallet som henter en hel side (`client.get(path).content`) går inn i en funksjon som plukker ut elementer. Ingen test bruker klokka eller tilfeldige tall. CSRF-tokenet og filtiden i `?v=…` er ikke i noen sammenligning. Fem kjøringer på rad av `tests/test_readme.py` var stabile.

**Personvern og sikkerhet.** Skanning av diffen og av README, `.env.example` og bildenes bytes etter lokale stier, kontonavn, e-postadresser, private IP-adresser og hemmeligheter: ingen treff utenom eksempeladressen i telefonteksten. Skjermbildene viser bare testdata. Ingen app-kode, avhengighet eller workflow er endret. Telefontesten lytter nå bare på adressen som testes og ikke på alle nettverkskort (AD-13). Den lokale databasen og dens volum ble ikke slettet eller endret.

**Uverifisert.** (1) README, bildene og lenkene slik GitHub viser dem. (2) Telefontesten med den nye startkommandoen på den ekte iPhone 13. (3) En person som følger bare README og tar tiden (SM-2). (4) Docker Desktop ikke startet, og meldingene på Windows. (5) Tiden for å installere uv og Docker Desktop. (6) At Windows 10 22H2 er forbi Microsofts oppdateringsperiode er ikke kontrollert mot en Microsoft-side. (7) Windows med Docker Desktop. Punkt 1 til 3 gjøres av brukeren i én runde etter at pull requesten er åpnet; resultatet føres i en egen oppføring.

## 2026-12-01 – Manuelle tester av story 4.1 og forskjellen mellom Claudes klonetest og en uavhengig test (DR-1, DR-9; SM-2; NFR-6; AD-13)

**Oppsett.** Brukeren gjorde testene 1. desember 2026 etter at pull request #70 var åpnet, og meldte resultatene i chatten. Brukeren oppga iOS 27.0.1 for iPhone 13. macOS 15.6.1 og Safari 18.6 på Macen er lest av Claude fra maskinen (`sw_vers` og `Info.plist` i `Safari.app`) og er ikke meldt av brukeren. Nettleseren og versjonen som viste README på GitHub er ikke meldt. Serveren ble startet av brukeren og er stoppet.

**Resultat meldt av brukeren.**

| Test | Resultat | Merknad |
|---|---|---|
| README på GitHub (grenen) | Bestått | De tre skjermbildene vises riktig. Tabellene, innholdsfortegnelsens anker og lenkene til dokumentene fungerer |
| AD-13: ny startkommando med den private adressen, `PROGNOSE_LAN_HOST` og `runserver --insecure <adressen>:8000` | Bestått | Innlogging og produktoversikt på fysisk iPhone 13 (iOS 27.0.1, Safari) over lokalnettet fungerte |
| Safari på Mac mot `127.0.0.1:8000` mens serveren lyttet på den private adressen | Bestått (som forventet) | Safari kunne ikke åpne adressen, i samsvar med Claudes måling med `curl` under bygget |
| En uavhengig person følger bare README og tar tiden | **Ikke gjennomført** | Brukeren godtok Claudes klonetest 1. desember 2026 i stedet (se under) |

Ikke meldt: Safari-versjonen på iPhonen, adressen og tiden for telefontesten, hvilke deler av produktoversikten som ble åpnet, og om produktsiden ble åpnet. Telefontesten dekker derfor innlogging og oversikten, ikke et enkelt produkt.

**Forskjellen mellom Claudes klonetest og en uavhengig test.** Akseptkriteriet og SM-2 sier at et gruppemedlem følger bare README fra en ny klone og at tiden til innlogget måles. Det som er gjort er **Claudes klonetest**: Claude Code (byggeagenten) kjørte de fem kommandoene fra en ny `git clone` av `main` på macOS 15.6.1 og målte 30 sekunder fra start til innlogget (8,4 sekunder for kommandoene alene), som er ført i oppføringen om story 4.1 over. Den testen:
- er gjort av en KI-agent som kjenner prosjektet, ikke av en person som bare leser README og møter hullene en ukjent leser ville møtt;
- er én kjøring på én maskin, med Docker-imaget og Python lagret fra før, og uten installasjon av uv og Docker Desktop;
- ble gjort på `main` (`04387b5`), der de fem kommandoene er de samme som i README på grenen, og ikke på den pushede grenen;
- er ikke gjentatt av en person.

Brukeren godtok dette 1. desember 2026 i stedet for den valgfrie uavhengige testen. README sier det i avsnittet om oppsettstid. SM-2 er dermed **bekreftet bare av Claudes kjøring**, ikke av en uavhengig person; en person som følger README er ikke gjort og står som åpent punkt for story 4.4 (sluttkontrollen på siste commit, SM-2, D-3).

**CI.** Kjøring 46707435086 på `c409328` (PR #70) bestod med 1881 tester og Ruff.

**Det som er verifisert og ikke.** Verifisert for hånd: README og bilder på GitHub, telefonkommandoen på den ekte iPhone 13, og at 127.0.0.1 ikke svarer. Fortsatt ikke verifisert: en uavhengig README-test, Docker Desktop ikke startet, Windows, total oppsettstid med installasjon av uv og Docker Desktop (se oppføringen om story 4.1).

## 2026-12-01 – Pull request #70, CI og fletting av story 4.1 (DR-7, DR-9)

Brukeren godkjente push og PR (ikke fletting) ved sjekkpunkt 1, og godkjente flettingen etter grønn CI og ferdig kravkontroll. PR #70 ble åpnet med en BMAD Review-kommentar der alle 35 funn har beslutning og commit; de 20 permanente lenkene i den publiserte kommentaren ble kontrollert og svarte alle 200. CI på PR-en: kjøring 46707435086 på `c409328` og kjøring 46714841383 på `5031cfd` (siste commit på grenen), begge grønne med 1881 tester og Ruff. PR #70 er flettet med en flettecommit, `c7fdad9`, og CI på `main` (kjøring 46715555008 på `c7fdad9`) er grønn med 1881 bestått. Lokal `main` er synkronisert, og den lokale story-grenen er slettet etter at den var flettet. Den eksterne story-grenen er beholdt til brukeren har godkjent sletting. Spesifikasjonen var satt til `done` før flettingen (da kravkontrollen, den manuelle testen og CI var grønne), og sprintstatusen til `done` etter flettingen.

## 2026-12-02 – Story 4.2: tilgjengelighet, tekster, måling, designgjennomgang, review og manuell runde (SM-10, FR-19, FR-25; NFR-4, NFR-6, NFR-7, NFR-11; UX-DR7, UX-DR45; DR-9)

**Status.** Bygget, målt, gransket og manuelt testet. **SM-10 var ikke kjørt da denne oppføringen ble skrevet** (kjørt 3. desember 2026, runde 1: 1 av 2 bestått, ikke bestått; se oppføringen under), og storyen var derfor ikke `done`: spesifikasjonen står på `in-review` og sprintstatusen på `review`. Ingen PR er åpnet.

**Hva som er gjort.** Spesifikasjonen ([spec-4-2](../_bmad-output/implementation-artifacts/spec-4-2-check-the-confidence-label-and-review-the-finished-design.md)) ble godkjent av brukeren 1. desember 2026 (ca. 4 000 tokens mot BMADs 1 600; begrunnelse: ett mål, men fire akseptkriterier og ni utsatte punkter som verifiserer hverandre). Én `general-purpose`-underagent bygde (BMAD-steg 3). Byggecommit `daf654a`; rettingene fra designgjennomgangen `7184b53`, `d3a3443`, `e6f5177` og `af6f866`; rettingene fra BMAD Code Review `a01aaec`, `7957afc`, `70c0a62` og `c7af1e2`; rettingen etter den manuelle runden `87905e2`. Dokumentasjonscommits: `f7530e8`, `6b584f8`, `343ea59`, `36d27f2`, `316d561` og `3f8692f`.

**Kodeendringene (alle testet).**

| Endring | Krav |
|---|---|
| Fokus flyttes til bekreftelsen (`tabindex="-1"`, `.focus()`) etter en lagret endring og etter bryteren; uten script flyttes ingenting | NFR-11, WCAG 2.2 SC 2.4.3 og 4.1.3 |
| Bryteren har det statiske navnet «Uvanlige uker» (`aria-label`); tilstanden, handlingen og omfanget er beskrivelsen | NFR-11, SC 2.5.3 og 4.1.2 |
| Innstillinger har en tom `role="status"`-region som `app.js` fyller ved metodebytte med sidens egne etiketter, hint og merknader | NFR-11, SC 4.1.3 |
| `role="list"` på de fem listene med `list-style: none` | NFR-11, SC 1.3.1 |
| «Skjemaet er utløpt. Gå til produktoversikten og prøv igjen.» med lenken «Til produktoversikten» (brukerens ordlyd fra 1. desember) | NFR-10, AD-12 |
| «3 produkter passer søket.» / «1 produkt passer søket.» i søkets statusregion, fra serveren for `?sok=` og fra en mal for skriptet (brukerens ordlyd fra 1. desember) | UX-DR19, NFR-11 |
| Berøringsmål: skip-lenken (38,5 px) og «Tabell med alle ukene i grafen» (37 px) ble 44 px | NFR-6, UX-DR7 |
| Diagrammet: halo rundt tekstene, avstand fra høyre akse til siste punkt, grunnlinjen og «Siste 12 uker» i feltfargen `#738699` (3,75:1), faktalinjene i de kompakte radene brytes mellom fakta | NFR-6, NFR-7, UX-DR26, UX-DR27 |

Meldingskatalogen og endringsloggene i `EXPERIENCE.md` og `epics.md` har radene for de to tekstene; `DESIGN.md` er endret med brukerens godkjenning (se avviket under) og har en rad i endringsloggen til UX-en.

**Automatiske tester.** 1880 bestått og 1 hoppet over på `main` før storyen (`docker` var ikke i PATH i skallet, så testen av `compose.yaml` ble hoppet over). Etter bygget 1907 bestått (kjørt av hovedøkta), etter rettingene fra designgjennomgangen 1912 og etter rettingene fra reviewen 1914 (begge meldt av byggeagenten; sluttkjøringen står nederst i denne oppføringen). Ruff, `ruff format --check` og `makemigrations --check` er rene. Nytt: `tests/test_accessibility.py` (språk `nb`, én `h1`, tittel, etikett for hvert felt, mål for hver `aria-labelledby` og `aria-describedby`, unike id-er, navn på lenker og knapper, ingen positiv `tabindex`, skip-lenken først, status- og alarmroller, listeroller, bryterens navn og beskrivelse og diagrammets tekstalternativ, for begge testbedriftene), og utvidelser i `test_app_shell.py` (Node kjører den ekte `app.js`: fokus, antall treff og berøringsmål), `test_settings_page.py`, `test_unusual_weeks_switch.py`, `test_week_screen.py`, `test_product_screen.py`, `test_chart.py`, `test_product_list.py` og `test_error_pages.py`. Byggeagenten kontrollerte at testene feiler når `role="list"` eller bryterens navn fjernes.

**UX-DR45: hvilken test dekker hvilken tilstand.** Tabellen står i spesifikasjonen under «Build measurements». Av de 22 tilstandene har 17 en eksisterende test og én ny test (antall treff i søket er ny tilstand); «Last product reviewed» og fire Should-tilstander (sesongjustering på, sesongmønster ikke brukt, justert mengde, språkmodell på) er **ikke bygd** (Should; UX-DR23 og FR-29 er i epic 6). Ingen mangel: knappen «Tilbake til produktoversikten» hører til story 6.2.

**Måling i hodeløs Chrome 120** (DevTools-protokollen, utenfor repoet, egen database `prognose_s42` som er slettet, arbeidsdatabasen er urørt; gammel hodeløs modus, fordi den nye krasjer i sandkassen; berøringsemulering ga `(pointer: coarse)`). Størrelser: 320 × 640, 360 × 800, 390 × 844, 820 × 1180, 1180 × 820 og 1366 × 768; innloggingen, oversikten, 10040, 10012, 10025, Innstillinger (også avvist), en adresse som ikke finnes og utløpt skjema, pluss en gjennomgang av alle 62 produktsider ved 320, 390 og 1366. **Ikke Safari, ikke WebKit og ikke en ekte enhet.**

| Kontroll | Resultat |
|---|---|
| Sidelengs rulling og avkutting | 0 overløp på hver side og størrelse; bare `div.chartwrap` og `div.tablewrap` ruller, inne i egne rammer |
| Kolonner | én kolonne til og med 820 px med produktet først; to kolonner ved 1180 og 1366 |
| Berøringsmål og felttekst | før rettingen to typer under 44 px (se tabellen over); etter: ingen under 44 px, ingen felt under 16 px |
| Diagramtekster | 12 og 13 px |
| FR-25 ved 1366 × 768 | bestillingsmengde, tillitsmerke og varsler slutter før 450 px, diagrammets overskrift før 510 px, alt over 768 px |
| Tekstkontrast | ingen par under WCAG AA på noen side; lavest 5,19:1 («brukt»), 5,33:1 («Høy») og 5,55:1 («Lav», «utsolgt», feilikonet) |
| Grafikkontrast mot panelet (krav 3:1) | salgslinje 16,14; prognose 5,68; markørene 6,57 til 16,14; grunnlinje 2,35 og «Siste 12 uker» 1,36 (begge rettet til 3,75); rutenettet 1,36 (godkjent unntak, se under); feltkanter 3,75 (3,49 på søkefeltet) |
| Tilgjengelighetstreet | bryter: rolle `switch`, navn «Uvanlige uker»; bekreftelse: `status`, høflig, fokuserbar og fokusert; diagram: `image` med tittel og sammendrag (Chrome gjentar sammendraget i navnet) |
| Tastatur (1366 × 768) | etter bryteren og etter en lagring med Enter har bekreftelsen fokus (3 px blå ramme); etter omlasting er det ingen bekreftelse og fokus står på `body` |
| Målt på nytt etter rettingene (390, 820, 1366 og siden 320, 360 og 1180) | overløp 0, avkutting 0, berøringsmål under 44 px 0, 100 faktaspenn på oversikten uten linjeskift (bredeste 160,4 px) |

**Impeccable finish review** (skrivebeskyttet `impeccable-finish-reviewer`, disposition `fix`; skjermbildene lå utenfor repoet; kontrollene som gjelder en comp-styrt bygging (tilstandsfil, comp-matrise, differanserapporter) er ikke aktuelle). Fem funn og tre utsatte punkter fra før, alle med avgjørelse:

| Funn | Avgjørelse |
|---|---|
| Salgslinjen krysser verdietiketten «50» | Rettet: halo, `7184b53` |
| Etikettene ved høyre akse kolliderer med grunnlinjen og rutenettet, og «40» ligger 10 px fra siste punkt | Rettet: halo og avstand, `7184b53` og `d3a3443` |
| Scenariotekstene ligger på rutenettet | Rettet: halo, `7184b53` |
| Ingenting viser at diagramrammen kan rulles, og den åpner med et avkuttet tegn ved 390 og 820 | **Ikke rettet, brukerens beslutning 1. desember 2026:** rammen er et navngitt, tastaturfokuserbart område som åpner ved prognosen, og verdiene står i tabellen; et nytt visuelt hint er et designvalg utenfor `DESIGN.md`. Mulig oppfølging i et eget designarbeid. Åpent punkt i `issues.md` |
| Kompakte rader brytes midt i et faktum («Ukeprognose uke / 1: 9,3») ved 390 px | Rettet: `af6f866` |
| Grunnlinjen 2,35:1 og «Siste 12 uker» 1,36:1 mot 3:1 | Rettet med brukerens godkjenning: `axis` er `#738699`, `e6f5177` |
| Rutenettet 1,36:1 | **Godkjent unntak**, ført i `DESIGN.md`: linjene er dekor, og hver verdi står også som etikett og i tabellen (WCAG 1.4.11 gjelder grafikk som trengs for å forstå innholdet) |
| To nabotrekanter for uvanlige uker overlapper med 8 px ved 12 px mellom ukene | **Ført, ikke rettet:** markørene skilles fortsatt på form og tall, og en retting endrer den godkjente trekanten på 20 px; åpent punkt |

**Avvik fra spesifikasjonen (godkjent av brukeren i økta).** Spesifikasjonens «Never» sier at `DESIGN.md` ikke endres, og AC 3 sier at den er uendret. Brukeren valgte 1. desember 2026 «Bytt til feltfargen #738699», og `DESIGN.md` er endret på den virkelige stien (token, setningen som feilaktig sa at aksen holdt 3:1, og rutenettunntaket), ikke gjennom lenken `docs/DESIGN.md` (som er uendret), med en rad i endringsloggen i `EXPERIENCE.md`. Det frosne avsnittet er ikke omskrevet; avviket står her og i Review Triage Log (rad 1). Samme gjelder at endringen av bryterens navn berører en tekst i bryterraden i Meldingskatalogen.

**BMAD Code Review.** Fire skrivebeskyttede lag (Blind Hunter 14, Edge Case Hunter 7, Verification Gap 1 og en merknad, Acceptance Auditor 7) gjennom `bmad-code-review` via Skill-verktøyet. Kontrollsummen av alle sporede filer var lik før og etter (`ff3fee552fb7cbeb`). 24 rader i Review Triage Log: 7 rettet i 4 commits (`a01aaec`, `7957afc`, `70c0a62`, `c7af1e2`), 1 verifisert uten funn (ingen commit), 2 utsatt (til den manuelle runden; det tredje punktet i `deferred-work.md`, Shift+Tab, er et avvist funn som er ført som begrensning; `deferred-work.md`), 14 avvist (seks falske, åtte lave eller på grunn av regelen om at en retting av selve spesifikasjonen avvises). Ingen `intent_gap` eller `bad_spec`. Hovedøktas kontroll av funn 13 var feil (jeg påstod at `match_count` var død kode; byggeagenten viste at malen leser den), og raden er ført som `false`.

**Manuell runde 2. desember 2026 (brukeren meldte i chatten).** macOS 15.6.1 bekreftet av brukeren og lest av Claude fra systemet; Safari 18.6 er **lest av Claude** fra `Safari.app` og er ikke meldt av brukeren; iOS-versjonen på iPhonen og Safari-versjonen der er **ikke kontrollert på nytt** (bekreftet 1. desember 2026: iOS 27.0.1). Testserver: `127.0.0.1:8042` mot `prognose_s42` (slettet etterpå); telefonen brukte en egen server på det private nettet, som brukeren stopper.

| Punkt | Resultat | Merknad |
|---|---|---|
| A1 Første Tab til «Gå til Denne uken» | **Ikke sikkert verifisert** | Safari hopper over lenker med Tab hvis innstillingen «Trykk på Tab for å utheve hvert element» er av; ikke sjekket |
| A2 Søk «str», «10012», «zzz», tomt | Bestått | |
| A3 FR-25 ved 1366 × 768, diagram og tabell | Bestått | |
| A4 Bryteren med Tab og mellomrom | Bestått funksjonelt | Etter lagring var det ingen fokusramme på bryteren (fokus står på bekreftelsen; om bekreftelsens ramme var synlig er **ikke meldt**). **Shift+Tab flyttet fokus til «Isskrape», og siden rullet oppover** (se under) |
| A5 Innstillinger: metodebytte, feltstatus, 150 %, fokus på feilfeltet | Bestått | |
| B6 VoiceOver: bekreftelsen | Bestått: leses automatisk etter lagring og etter bryteren | |
| B7 VoiceOver: bryteren | Navn, beskrivelse og av/på leses riktig, men **«Uvanlige uker» sies to ganger** i begge tilstander | **Feil, rettet:** `87905e2` |
| B8 VoiceOver: søkeresultatet | Bestått: leses én gang etter ferdig inntasting | Lukker funnet om opplesing for hvert tegn |
| B9 VoiceOver: Innstillinger | Ugyldige data og gyldig verdiområde leses. **Automatisk opplesing av metodestatus og hele feilmeldingen er ikke verifisert** | Åpent |
| B10 VoiceOver: diagram, tabell, varsler | Diagrammet identifiseres, tabellen åpnes og leses. **Varsellistens struktur («liste, 2 elementer») og full leserekkefølge er ikke verifisert** | Åpent |
| C Responsiv visning: 320 × 800, 360 × 800, 390 × 844, 820 × 1180, 1180 × 820 | Ingen vedvarende layoutproblemer. **Midlertidig sidelengs forskyvning ved 320 px**, mulig elastisk rulling i Safari | Årsaken er **ikke verifisert**; samme mønster som 29. november og 1. desember (se oppføringen om story 3.3); målingen i Chrome ga 0 overløp |
| D Ekte iPhone 13 | Bestått: innlogging, søk, oversikt, produktsider (10040 i søk, 10012, 10025); bryter og bekreftelse; tydelig fokusramme; numerisk tastatur med komma; ingen synlig automatisk zoom; diagrammet ruller i egen ramme og åpner ved nyeste uker | VoiceOver på iPhone er **ikke gjort** (valgfritt) |
| E UX-DR45 sett for hånd | 10040 uten prognose og «Lav»; 10025 holdt utenfor (41,0 → 21,3); 10004 nytt nivå; feil innlogging; 404 | Resten av tilstandene er bare dekket av de automatiske testene |

Brukeren satte startinnstillingene tilbake. **Ikke meldt:** om 3 px-rammen rundt bekreftelsen var synlig, tiden for iPhone-testen, adressen (ingen adresse er skrevet i noen fil) og om «Tabell med alle ukene i grafen» ble åpnet på iPhone.

**Shift+Tab etter en lagring (A4).** Bekreftet av målingen i Chrome og av brukerens test: produktlisten står før `main` i HTML-en (UX-DR7 fastsetter rekkefølgen), så Shift+Tab fra bekreftelsen går bakover gjennom listen, og siden ruller opp. Det er en kjent avveining, ikke en retting i denne storyen; en løsning (skip-lenke til menyen eller bekreftelsen først i DOM) er et designvalg som trenger brukerens godkjenning (WCAG 2.2 SC 2.4.3). Ført i `deferred-work.md`, `issues.md` og i listen over begrensninger som story 4.4 tar inn i statustabellen. Setningen i spesifikasjonens Design Notes om «én Shift+Tab til toppen» er feil og står urettet (en retting av spesifikasjonen avvises av BMAD); målingen og denne oppføringen gjelder.

**Feil i KI-generert kode og tekst funnet (DR-9).**

| Feil | Funnet av | Rettelse |
|---|---|---|
| Skip-lenken (38,5 px) og «Tabell med alle ukene i grafen» (37 px) var under 44 px på berøringsskjerm på alle produktsider | målingen med berøringsemulering | `daf654a` |
| Halo i tonet farge på alle etiketter ved høyre kant, også der de står på hvitt | Edge Case Hunter, Blind Hunter og Verification Gap | `a01aaec` |
| Endringsloggen i `EXPERIENCE.md` påsto halo og marg i `DESIGN.md` som ikke stod der, og kroppen manglet de nye atferdene | Blind Hunter og Acceptance Auditor | `c7af1e2` |
| Tester med faste tall (11 sider, 25 sider) og en påstand om ordlyden i `DESIGN.md` | Verification Gap og Acceptance Auditor | `7957afc` |
| «Utløpt skjema, utlogget» var i matrisen uten test, og en utlogget POST når aldri 403-siden (302 først) | Acceptance Auditor | `70c0a62` (testen følger lenken som utlogget) |
| Bryterens beskrivelse gjentok navnet («Uvanlige uker» to ganger) | brukerens VoiceOver-test | `87905e2` |
| Spesifikasjonens Design Notes påsto at én Shift+Tab nådde toppen | byggeagentens måling, bekreftet av brukerens test | ikke rettet i spesifikasjonen (BMAD-regel); dokumentert her |
| Hovedøktas triage påsto at `match_count` var død kode | byggeagenten | ingen endring (funnet er `false`) |
| Hovedøkta skrev feil sti til diffen i prompten til Verification Gap | laget selv, som rettet stien | ingen følge |

**Ustabile testmønstre.** De nye testene leser sider gjennom parseren eller elementer, ikke gjennom korte delstrenger mot hele sider (`tests/page_text.py`); ingen bruker klokka eller tilfeldige tall. Testene med faste tall er byttet ut (`7957afc`). Node-testene av `app.js` er ikke hoppet over når `CI` er satt (regelen fra story 2.10). Testene i filene som er endret kjørte fem ganger på rad (246 tester, alle bestått).

**Personvern og sikkerhet.** Skanning av alle 1 449 tilføyde linjer i `main...HEAD` etter lokale stier, kontonavn, e-postadresser, private IP-adresser, passord, nøkler og «secret»: ingen treff. Målingene og skjermbildene ligger utenfor repoet. Telefonserverens adresse er ikke skrevet noe sted. Ingen avhengighet, migrasjon eller workflow er endret.

**Sensorveiledningen og læreren: hva som er sjekket.** Del 1-PDF-en er lest i sin helhet 2. desember 2026 (7 sider; SHA-256 ikke beregnet på nytt). **Delen som teller 30 % av samlet karakter er refleksjonsrapporten (del 2)**: del 1 sier at «delkarakteren for del 1 inngår deretter med 70 % i den samlede karakteren, sammen med refleksjonsrapporten (30 %)», og at «refleksjonen over prosessen vurderes i del 2» (side 3 og 7). **Navn og krav utover dette er ikke verifisert:** den overordnede sensorveiledningen og veiledningen for del 2 ligger ikke i repoet og er ikke lest, så lengde, format, innleveringssted og tidspunkt er ukjente. Merk at «30 %» også er vekten til kriterium 1 (Prosess og KI-styring) innenfor del 1; det er et annet tall. Planlagt plassering i leveransen er ikke fastsatt i noe dokument i repoet. Oppfølgingen er ført som åpent punkt i `issues.md` (hent veiledningen for del 2 fra brukeren, og avgjør hvor rapporten hører hjemme og om story 4.3 skal samle prosessmaterialet den trenger); **ingenting er bygd for den i story 4.2**. Dette endrer ikke omfanget til 4.2.

| Kilde | Krav | Status |
|---|---|---|
| Sensorveiledningen, kriterium 4 (design og brukeropplevelse) | konsistent uttrykk, tilgjengelighet (kontrast, tastatur, skjemaetiketter), skjermstørrelser, spor av designarbeid | målt og testet; VoiceOver delvis verifisert (se tabellen over); ikke verifisert: varsellisten, metodestatusen og hele leserekkefølgen |
| Sensorveiledningen, kriterium 3 (kvalitetssikring) | systematisk og dokumentert, konkrete feil som ble funnet og rettet | tabellen over, 24 rader i Review Triage Log, KI-styringsloggen |
| Sensorveiledningen, kriterium 1 (prosess) | sporbar KI-bruk, jevne små commits | byggecommit først, så én commit per rotårsak; 20 commits på grenen; KI-styringsloggen |
| PRD SM-10 og lærerens tilbakemelding | to personer utenfor gruppen forklarer «lav» | **ikke kjørt** (protokollen under) |
| BMAD | spesifikasjon med sjekkpunkt, bygging av underagent, review med fire lag, én commit per retting | fulgt; avvikene under |

**Avvik og hvordan de er håndtert.**
1. *Spesifikasjonen er over 1 600 tokens* (ca. 4 000): beholdt etter brukerens godkjenning ved sjekkpunkt 1.
2. *`workflow.md` mangler i `bmad-code-review` (avvik fra story 4.1): avklart, ikke en feil i skillen.* `bmad-code-review`, `bmad-review`, `bmad-walkthrough`, `bmad-sprint-planning` og `bmad-qa-generate-e2e-tests` har ingen `workflow.md`; deres `SKILL.md` inneholder arbeidsflyten og laster `steps/` selv. Bare `bmad-build` og `bmad-build-auto` rendres med `_bmad/scripts/render_skill.py`. HALT-meldingen i story 4.1 kom fordi renderen ble kjørt for hånd mot en skill som ikke ber om det; jeg gjenskapte den 2. desember 2026 med samme kommando. Skillen lastet uten feil via Skill-verktøyet, og reviewen i denne storyen kjørte etter dens egne steg 1 til 4 (ikke en omvei over `bmad-build`). Punktet i `issues.md` er lukket.
3. *BMAD sier at story settes til `done` etter reviewen* når alt er løst; den står på `in-review` fordi SM-10 og den manuelle verifiseringen ikke er ferdig (brukerens krav).
4. *Byggeagenten committet selv rettingene* (jeg ba om det, med brukerens godkjenning av alle commits i review-fasen); i story 4.1 committet hovedøkta etter å ha lest diffen. Hovedøkta leste byggediffen, og kjørte hele suiten etter byggingen.
5. *`DESIGN.md` er endret* (se avviket over).
6. *Design Notes er feil om Shift+Tab* og er ikke rettet (se over).

**Uverifisert etter denne runden.** (1) SM-10. (2) Første Tab til skip-lenken i Safari (A1). (3) Om bekreftelsens fokusramme er synlig i Safari. (4) VoiceOver: metodestatusen og hele feilmeldingen på Innstillinger (B9); varsellisten som liste og leserekkefølgen på oversikten og produktsiden (B10); at rettingen av bryterens beskrivelse leses riktig. (5) Årsaken til den midlertidige forskyvningen ved 320 px i Safari. (6) VoiceOver på iPhone. (7) Safari- og iOS-versjonen på iPhonen. (8) Utløpt skjema i en ekte nettleser (bare testet med testklienten og fanget i Chrome). (9) Kontrasten og målene er målt i Chrome, ikke i Safari eller på en skjerm.

### Protokoll for SM-10 (3. og 4. desember 2026)

**Hvem og hva.** To personer utenfor gruppen som ikke har lest README, produkttekstene eller dette dokumentet. Produktet er varenr. 10040 «Snøskuffe aluminium» i Testbedrift A (innlogget som `1001`, standardinnstillingene), produktsiden vist på Macen i Safari eller på iPhonen. Siden viser «Lav» og «Ingen foreslått bestillingsmengde» med forklaringen (R-16, FR-19, FR-25). Det er forventet at begge sier at produktet har for få uker med salg til å lage en prognose (færre enn 3 gyldige uker), uten å lese teksten høyt.

**Før hver person.** Start serveren mot en frisk testdatabase (ikke arbeidsdatabasen), logg inn som `1001`, åpne produktet og skjul innstillingene som ikke hører til. Sjekk at innstillingslinjen viser standardverdiene.

**Gjennomføring (nøytrale ord, ikke avvike).**
1. «Dette er en side i et program som foreslår hva en butikk bør bestille. Du trenger ikke kunne noe om temaet. Se på siden så lenge du vil.»
2. «Det står et merke ved produktnavnet. Hva betyr merket for dette produktet, og hvorfor har det fått det?» Si ingenting annet, og ikke pek på en tekst. Be personen **ikke** lese forklaringen høyt: «Si det med dine egne ord.»
3. Ikke hint, ikke korriger og ikke svar på spørsmål om hva som er riktig før personen har svart. Noter bare det personen sier, med egne ord, uten navn.

**Vurdering.** Bestått for personen hvis svaret navner betingelsen som avgjorde merket: **ingen prognose fordi produktet har færre enn 3 gyldige uker** (for få uker med salg). Svar som bare gjentar «lav» eller «ikke så sikker» uten grunnen består ikke. SM-10 er bestått når begge består. Én person som ikke består, gjør sjekken ikke bestått.

**Føring (NFR-4, DR-9).** I QA-loggen: dato, hvilken enhet og nettleser, antall personer, bestått eller ikke per person, og ett avsnitt om hva de sa med egne ord, **uten navn og uten noe som identifiserer dem**.

**Hvis sjekken ikke består.** Gruppen skriver om begrunnelsestekstene: ny rad i Meldingskatalogen («Confidence label reason», «Insufficient data, few weeks») og en rad i endringsloggen til UX-en; `explanation/` følger tekstene, testene oppdateres, og sjekken gjentas 4. desember 2026 med to personer (de samme eller nye). Resultatet av begge runder føres.

**Status.** Ikke kjørt da protokollen ble skrevet (2. desember 2026). **Kjørt 3. desember 2026: runde 1 ga 1 av 2 bestått og SM-10 er ikke bestått, se oppføringen om SM-10.**

**Sluttkjøring av testene i denne økten.** Etter rettingen av bryterens beskrivelse (`87905e2`) kjørte hovedøkta hele suiten: **1913 bestått og 1 hoppet over** (testen av `compose.yaml`, fordi `docker` ikke var i PATH i skallet; i CI hoppes den ikke over). Ruff, `ruff format --check` og `makemigrations --check` er rene. Byggeagenten meldte 1914 bestått etter reviewrettingene; hovedøktas kjøring ga 1913. Forskjellen er forklart i oppføringen under («Shift+Tab beholdes, forskjellen på 1913 og 1914 tester …»): 1914 tester samles inn, og byggeagentens skall hadde `docker` i PATH, så testen av `compose.yaml` ble ikke hoppet over. Ingen andre tester er kjørt på nytt etter den manuelle runden.

## 2026-12-02 – Story 4.2: Shift+Tab beholdes, forskjellen på 1913 og 1914 tester og forberedelse av VoiceOver-retesten (NFR-11; DR-9)

**Shift+Tab etter en lagring: beslutning og vurdering.** Brukeren bestemte 2. desember 2026 å beholde dagens løsning (fokus på bekreftelsen i `main`) dersom den oppfyller de obligatoriske tilgjengelighetskravene. Vurdering mot kildene, gjort på det som er målt og meldt (ikke en full WCAG-revisjon):
- **NFR-11** («hver funksjon virker med tastaturet alene, med synlig fokus»): oppfylt for dette punktet. Bekreftelsen har fokus med en 3 px blå ramme (målt i Chrome; om rammen var synlig i Safari er ikke meldt), Tab går videre fra den, og Shift+Tab når listen med synlig fokus (brukerens test A4: fokus til «Isskrape»). Overskriften og menyen nås med flere Shift+Tab, og skip-lenken «Gå til Denne uken» / «Gå til produktet» er første fokuserbare element etter omlasting.
- **EXPERIENCE.md, Interaction Primitives og UX-DR7:** Tab følger rekkefølgen på siden (topptekst, innstillingslinje, liste, produkt), også i én kolonne; Shift+Tab fra produktområdet går dermed bakover til listen. Løsningen bryter ingen av reglene; en annen rekkefølge ville brutt UX-DR7.
- **WCAG 2.2 SC 2.4.3 (fokusrekkefølge):** rekkefølgen følger DOM-en og bevarer meningen, og den er forutsigbar. Det jeg skrev tidligere i denne storyen om «et SC 2.4.3-problem» var for sterkt: det er en ulempe (omvei bakover og en rulling opp), ikke et brudd som er påvist. SC 2.4.1 (omgå blokker) er dekket av skip-lenken.
- **Begrensning for story 4.4** (føres i statustabellen og README, som allerede nevner den): «Etter en lagret endring får bekreftelsen fokus, og Shift+Tab derfra går bakover gjennom produktlisten (siden ruller opp), fordi listen står før hovedområdet i HTML-en (UX-DR7). Ingen krav er brutt; en annen løsning (skip-lenke til menyen eller bekreftelsen først i DOM) er et designvalg som krever godkjenning.» Verifisert i Chrome og Safari på Mac (A4); ikke hørt med VoiceOver.

**Forskjellen mellom 1913 og 1914 tester: forklart.** `uv run pytest --collect-only` samler **1914** tester. Hovedøktas kjøring ga 1913 bestått og 1 hoppet over, fordi `docker` ikke var i PATH i skallet, så testen av `compose.yaml` ble hoppet over. Byggeagentens skall hadde `docker` i PATH, så alle 1914 ble kjørt og bestått. Kontroll: `tests/test_compose.py` gir 1 bestått og 1 hoppet over uten `docker` i PATH og 2 bestått med. Ingen test er fjernet eller mistet; den tidligere setningen om at byggeagenten byttet ut én test er feil og rettes her. I CI er `docker` i PATH, så CI skal vise 1914 bestått.

**VoiceOver-retesten av bryteren (forberedt, ikke gjort).** Én målrettet kontroll av rettingen `87905e2`; ingenting annet gjentas. Testserver: `127.0.0.1:8042` mot en frisk `prognose_s42` (seed-data, standardinnstillinger, arbeidsdatabasen er urørt); Claude stopper den og sletter databasen når resultatet er meldt.
1. Åpne `http://127.0.0.1:8042/`, logg inn som `1001` / `testbedrift-a`, åpne 10025 (Impregnert planke) og rull til bryteren under diagrammet. VoiceOver på (Cmd+F5).
2. Flytt VoiceOver-markøren til bryteren (VO+piltaster eller Tab). **Forventet:** «Uvanlige uker», rolle bryter, status på, og beskrivelsen «Slå av for å holde dem utenfor. Endringen gjelder alle produkter i bedriften.». **Meld:** hva som faktisk leses opp og om «Uvanlige uker» nå sies bare én gang.
3. Slå bryteren av med VO+mellomrom. **Forventet:** bekreftelsen leses automatisk («Innstillingen er endret: uvanlige uker holdes nå utenfor.», så «Grunnprognose: 41,0 → 21,3» …). Flytt til bryteren igjen. **Forventet:** «Uvanlige uker», bryter, av, beskrivelsen «Slå på for å ta dem med. …». **Meld:** teksten og om navnet sies én gang.
4. Slå den på igjen og sett innstillingene tilbake. **Meld i samme rapport** (samme handling, ingen ekstra test): om en blå ramme rundt bekreftelsen var synlig etter at siden åpnet, og hvordan VoiceOver sa tilstanden.
Beståttkriterium: navnet sies én gang i begge tilstander, tilstanden (på/av) leses, og bekreftelsen leses automatisk. Resultatet føres uten å antydes på forhånd.

## 2026-12-02 – Story 4.2: VoiceOver-retest av bryteren etter rettingen `87905e2` (NFR-11; DR-9)

**Oppsett.** Brukeren kjørte den målrettede retesten 2. desember 2026 på Mac i Safari med VoiceOver mot testserveren `127.0.0.1:8042` (frisk `prognose_s42`). **Avvik fra planen:** brukeren testet produkt **10038**, ikke 10025 som planen sa; bryteren er den samme på alle produktsider, så retesten gjelder bryteren og ikke et bestemt produkt, men 10038 er ikke gått gjennom for hånd tidligere i denne storyen. Safari 18.6 og macOS 15.6.1 er uendret (lest fra systemet tidligere samme dag; ikke meldt på nytt).

**Resultat meldt av brukeren.**

| Punkt | Resultat | Merknad |
|---|---|---|
| Navnet i på-tilstand | Bestått: «Uvanlige uker» leses **bare én gang** | Rettingen virker for denne tilstanden |
| Navnet i av-tilstand | **Opplesingen er bekreftet, men ikke entydig dokumentert** | Ikke ført som bestått. Det er ikke meldt om navnet ble sagt én eller to ganger i av-tilstand, og heller ikke hva beskrivelsen sa |
| Bekreftelsen etter at bryteren ble slått | Bestått: leses automatisk | |
| Fokusramme rundt bekreftelsen | Bestått: en blå fokusramme er synlig (Safari 18.6) | Lukker det uverifiserte punktet om rammen |
| Tilbakestilling | Bryteren er satt tilbake til «tas med» | |

**Ikke meldt:** den eksakte teksten VoiceOver leste for beskrivelsen i begge tilstander («Slå av for å holde dem utenfor …» / «Slå på for å ta dem med …»), og om «på» og «av» ble sagt. Rettingen `87905e2` er derfor **verifisert for på-tilstand og for den automatiske opplesingen av bekreftelsen, men ikke entydig for av-tilstand**; punktet står åpent i `issues.md` for de gjenstående VoiceOver-punktene (story 4.2 og 4.4). Ingen andre tester er gjentatt.

**Oppryddingen.** Testserveren på port 8042 er stoppet (ingen `runserver`-prosess, porten svarer ikke), og databasen `prognose_s42` er slettet med `drop database`. Arbeidsdatabasen `prognose` er urørt (62 produkter), og serverne er avsluttet. Telefonserveren ble stoppet av brukeren. Ingen adresse er skrevet i noen fil.

## 2026-12-03 – SM-10, runde 1: to personer utenfor gruppen forklarer «Lav» på 10040: 1 av 2 bestått, SM-10 ikke bestått (SM-10, FR-19, FR-25; NFR-4; DR-9)

**Oppsett.** Brukeren gjennomførte SM-10 3. desember 2026 med **to personer utenfor prosjektgruppen**, én og én, på en MacBook Air i Safari, produkt 10040 «Snøskuffe aluminium» i Testbedrift A og standardinnstillingene, etter protokollen over. Testserveren var `127.0.0.1:8042` mot en frisk `prognose_s42` (arbeidsdatabasen urørt). Før testen kontrollerte Claude med `curl` at innstillingslinjen viste standardverdiene og at siden viser «Lav: ingen prognose, færre enn 3 gyldige uker.», «Produktet har 2 gyldige uker. …» og «Ingen foreslått bestillingsmengde». macOS 15.6.1 og Safari 18.6 er **lest av Claude** fra maskinen 3. desember 2026 og er ikke meldt av brukeren. Brukeren meldte at begge personene fikk de nøytrale replikkene fra protokollen.

**Svarene, ordrett slik brukeren meldte dem (uten navn og uten noe som identifiserer personene).**

| Person | Svar | Vurdering mot kriteriet |
|---|---|---|
| 1 | «Lav, har ikke nok data de siste uker, ingen forslag til mengde for bestilling.» | **Bestått** |
| 2 | «Lav betyr at det har ikke grunnlag data til å vite hvor mye skal de bestille.» | **Ikke bestått** (se under) |

**Vurdering mot det opprinnelige kriteriet (rettet etter brukerens instruksjon 3. desember 2026).** Kriteriet i PRD SM-10 og i protokollen er at begge navner betingelsen som avgjorde merket: «ingen prognose fordi produktet har færre enn 3 gyldige uker (for få uker med salg)». Et svar som bare gjentar «lav» eller «ikke så sikker» uten grunnen består ikke.
- **Person 1 består.** «ikke nok data de siste uker» navner for få uker med data, og «ingen forslag til mengde» navner at det ikke finnes noen prognose.
- **Person 2 består ikke.** «ikke grunnlag data til å vite hvor mye skal de bestille» sier at det mangler data, men navner ikke at produktet har for få gyldige salgsuker (ingen uker, ingen antall, ingen tidsdimensjon). «Ikke grunnlag data» skiller ikke «for få uker» fra «ingen data i det hele tatt», og betingelsen i R-16 er nettopp for få gyldige uker. Svaret gir en grunn, men ikke den som avgjorde merket.
- **Min første vurdering var for lempelig.** I første versjon av denne oppføringen (commit `82d9471`) førte jeg person 2 som «bestått med forbehold» fordi svaret treffer sidens tekst i grove trekk. Brukeren korrigerte det samme dag mot det opprinnelige kriteriet, som ikke er endret. Det er et tilfelle for KI-styringsloggen (#62).

**Resultat: runde 1 er 1 av 2 bestått, og SM-10 er ikke bestått.** Protokollen sier da at gruppen skriver om begrunnelsestekstene (rad i Meldingskatalogen for «Confidence label reason» og «Insufficient data, few weeks», og en rad i UX-endringsloggen), at `explanation/` følger tekstene, at testene oppdateres og at sjekken gjentas 4. desember 2026 med to personer (de samme eller nye). Det er gjort eller planlagt i oppføringen om runde 2 (se under og `issues.md`).

**Begrensninger ved sjekken (ikke skjult).**
- To personer, og det er brukeren (et gruppemedlem) som ledet testen og noterte svarene; ingen lydopptak, og svarene er gjengitt av brukeren, ikke hørt av Claude.
- **Ikke meldt:** at personene ikke hadde lest README eller begrunnelsestekstene (protokollens forutsetning; brukeren sa «utenfor prosjektgruppen»), at ingen fikk hint, hvor lenge hver person så på siden, om de rullet ned til «Forklaring» nederst, og hvilken enhet og nettleser som ble brukt utover «MacBook Air, Safari».
- Årsaken står på siden flere steder (tillitspanelet, kortet i listen og «Forklaring»); sjekken måler dermed om personen forstår og kan gjengi den synlige teksten med egne ord, slik protokollen og PRD SM-10 er formulert, ikke om de finner den.
- To personer gir ikke en statistisk slutning; SM-10 er en kvalitativ sjekk (PRD SM-10).

**Status.** Spesifikasjonen står på `in-review` og sprintstatusen på `review`; story 4.2 kan ikke settes til `done` og ingen PR åpnes før en ny runde er bestått. Ordrette svar og begrensningene over gjelder runde 1 uendret.

## 2026-12-03 – SM-10 etter runde 1: ny begrunnelse, målinger, klassifisering av de gjenstående punktene og én kort manuell runde 4. desember (SM-10, FR-19, FR-25; NFR-6, NFR-11; UX-DR45; DR-9)

**Ny ordlyd etter protokollen (brukerens valg A, 3. desember 2026).** Byggecommit `22328f0` (hash i UX-endringsloggen: `b7182e5`). Begrunnelsen for «Lav» uten prognose er «Lav: ingen prognose, fordi produktet har for få gyldige salgsuker (2 av minst 3).», og varselet er «Produktet har bare 2 gyldige salgsuker. Prognose trenger minst 3 for å lage en prognose.» (med én: «bare 1 gyldig salgsuke»; med ingen: «0 gyldige salgsuker» uten «bare»). Tallene er produktets gyldige uker og kjernens minimum (`MINIMUM_VALID_WEEKS`). Rad i Meldingskatalogen («Confidence label reason» og «Insufficient data, few weeks»), Flow 3, «Mockup differences» (mockupen viser fortsatt de gamle setningene, og spinen gjelder) og en rad i UX-endringsloggen. **Uendret etter avtale:** listeteksten «Ingen prognose: færre enn 3 gyldige uker» (PRD FR-24-eksempel), avsnittet «Forklaring», vindusvariantene, tegnforklaringen og de andre Lav-, Middels- og Høy-tekstene. **Kjent inkonsistens:** på siden til 10040 sier tillitspanelet nå «gyldige salgsuker», mens «Forklaring» og listekortet fortsatt sier «gyldige uker»; føres som begrensning, og brukeren kan velge å samkjøre tekstene etter SM-10. Alle andre dokumenter som siterer de gamle setningene er historikk (loggene, spesifikasjonen for story 2.12, mockupene).

**Automatiske tester.** 1915 bestått, ingen hoppet over (med `docker` i PATH; 1915 tester samles inn), Ruff, `ruff format --check` og `makemigrations --check` er rene; kjørt av hovedøkta etter byggingen. Nytt: 2, 1 og 0 gyldige uker for begrunnelsen og varselet (tallene leses fra kjernens resultat), at tillitspanelet til 10040 viser den nye begrunnelsen og det nye varselet (leser elementet, ikke hele siden), og at «gyldige salgsuker» og begge tallene står i begrunnelsen. E29-testene av merkene er uendret og grønne. Avsnittet «Forklaring» beholder sin setning gjennom en egen funksjon (`tests/test_explanation.py` er uendret).

**Målinger i hodeløs Chrome 120 etter endringen** (egen database og port, slettet; arbeidsdatabasen og testserveren urørt; gammel hodeløs modus; **et tilgjengelighetstre er ikke tale**).

| Kontroll | Resultat |
|---|---|
| FR-25 ved 1366 × 768 med den lengre begrunnelsen | 10040: bestillingsmengde 270–318, merke 270–299, begrunnelse 311–356 (2 linjer), siste varsel 368–426, tillitspanelet slutter 447, diagramoverskriften 480–506; alt over 768. 10012: tillitspanelet slutter 448 |
| Begrunnelsens linjer | 1 linje ved 820 × 1180, 2 ved 390 × 844, 3 på 10040 ved 320 × 640 |
| Sidelengs rulling, utenfor skjermen, avkutting | 0 på alle åtte kombinasjoner; og 0 av 11 sider (oversikten og ti produktsider) ved 320 × 640 |
| Bryteren (10025 og 10038) | på: rolle bryter, navn «Uvanlige uker», beskrivelse «Slå av for å holde dem utenfor. Endringen gjelder alle produkter i bedriften.», avkrysset; av: beskrivelse «Slå på for å ta dem med. Endringen gjelder alle produkter i bedriften.», ikke avkrysset; etter Mellomrom er fokus på bekreftelsen (`role="status"`, høflig, 3 px blå ramme); etter vanlig omlasting ingen bekreftelse og fokus på `body` |
| Lister i tilgjengelighetstreet | alle har rolle `list`: varsler (2 elementer på 10012, 1 på 10040), tegnforklaringen (6), ukestien (2), nøkkelen (3), bekreftelsens liste (1 etter en lagring) |
| Rekkefølge | landemerker: banner, «Hovedmeny», «Produkter», liste, søk, status, gruppene, `main` med `h1`, `h2`, `h3`; skip-lenken er første Tab-stopp på oversikten og på produktsidene; på Innstillinger: «Produktoversikt», «Logg ut», radiogruppen, Vindu, Scenarioprosent, Sikkerhetsmargin, radiogruppen for uvanlige uker, «Lagre», «Avbryt» |
| Innstillinger | piltast på radioknappen gir statusen «Vindu: Ikke i bruk med eksponentiell glatting. Glattingsfaktor: 0,1–0,9.»; 150 gir én `role="alert"` med «Sikkerhetsmargin må være mellom 0 og 100 %. Den forrige verdien er beholdt.», feltet har `aria-invalid` og `aria-describedby` til varselet og har fokus |

**Ikke målt** (kan ikke måles i Chrome): hva VoiceOver sier høyt og i hvilken rekkefølge, om statusregionen og varselet leses opp, Safaris eget tre, den ekte iPhonen, en Shift+Tab-gjennomgang og om en leser finner «Lav»-forklaringen klar (SM-10 er en menneskelig test).

### Klassifisering av de gjenstående uverifiserte punktene

Kildene: akseptkriteriene i storyen (epics.md, story 4.2), PRD (SM-10, NFR-6, NFR-7, NFR-11), BMAD (sjekklisten er obligatorisk; en retting hver rotårsak), sensorveiledningen (kriterium 4: lesbar kontrast, tastaturnavigasjon, alternativtekst, skjemaetiketter og skjermstørrelser; **skjermleser er ikke nevnt**) og lærerens tilbakemelding (SM-10 er knyttet til PRD-ens tese i sprintplanen). Akseptkriteriet for NFR-11 lister «keyboard only, visible focus, labels, contrast, `lang="nb"` og diagrammets tekstalternativ»; VoiceOver står der ikke, men er lagt inn som oppfølging av de utsatte punktene.

| Punkt | Type | Status og begrunnelse |
|---|---|---|
| SM-10, begge består | **Obligatorisk** (AC 1, PRD SM-10, læreren) | Runde 1: 1 av 2. Ny ordlyd bygd og testet. **Runde 2 4. desember** |
| Ingen sidelengs rulling fra 320 px (NFR-6) | **Obligatorisk** | Målt 0 overløp i Chrome på alle sider og størrelser, også etter ny tekst, og bestått i Safari/iPhone-testene. Den midlertidige forskyvningen ved 320 px i Safari er sett igjen og er ikke forklart: **én kort kontroll** (under). Står ellers som dokumentert begrensning |
| Tastatur alene, synlig fokus, etiketter, kontrast, språk, diagrammets alternativ (NFR-11) | **Obligatorisk** | Verifisert: automatiske tester, Chrome-målinger og brukerens tastaturtester i Safari (A2–A5). Bekreftelsens fokusramme er sett i Safari |
| UX-DR45, hver tilstand | **Obligatorisk** | Alle tilstander har en test (tabellen i spesifikasjonen) og fem er sett for hånd; Should-tilstandene er ikke bygd |
| NFR-7 (markører som skilles på form) | **Obligatorisk** | Verifisert: tester, tegnforklaringen og brukerens sjekk av diagrammet |
| Første Tab til skip-lenken i Safari (A1) | **Valgfri** | Skip-lenken er første fokuserbare element (parsertest) og første Tab-stopp i Chrome på alle sider. Safari hopper over lenker med Tab hvis innstillingen «Trykk på Tab for å utheve hvert element» er av; kontrolleres med Option+Tab på 1 minutt |
| VoiceOver: navnet i av-tilstand, metodestatus, hele feilmeldingen, varsellisten som liste, leserekkefølge | **Valgfri** (ikke i akseptkriteriene eller sensorveiledningen) | Semantikken er verifisert i Chrome-treet (se over); selve opplesingen kan bare høres. Kontrolleres i den korte runden hvis det er tid; avvik føres som begrensning |
| VoiceOver på iPhone 13, og Safari- og iOS-versjonen der | **Valgfri** | Ikke gjort; føres som ikke testet i README |
| Shift+Tab etter en lagring | **Dokumentert begrensning** (beslutning 2. desember) | Story 4.4 tar den inn i statustabellen |
| Ingen rullehint på diagrammet; rutenettets kontrast; nabotrekantene | **Dokumentert begrensning** (beslutninger 1. desember) | Story 4.4 |
| «Forklaring» og listekortet sier «gyldige uker» mens tillitspanelet sier «gyldige salgsuker» | **Dokumentert begrensning** (valgt omfang for ordlyd A) | Samkjøring krever en ny godkjenning etter SM-10; story 4.4 |
| Refleksjonsrapporten (del 2, 30 %) | **Uverifisert kilde**, utenfor story 4.2 | Veiledningen mangler i repoet; åpent punkt |

**Rettelser i denne runden.** Én rotårsak (begrunnelsen og varselet), én commit (`22328f0`). Ingen andre rettelser var nødvendige: de obligatoriske punktene er verifisert eller er en dokumentert begrensning. Ingen beståtte tester er gjentatt utenom den fulle suiten etter ordlydsendringen.

### Én kort manuell runde 4. desember 2026 (brukeren)

Serveren `http://127.0.0.1:8042/` kjører den nye koden mot en testdatabase med standardinnstillinger (kontrollert 3. desember; arbeidsdatabasen er urørt). Rekkefølgen er satt opp så alt kan gjøres på én sittende, ca. 15 minutter.
1. **SM-10, runde 2 (obligatorisk).** To personer utenfor gruppen, én og én, på MacBook Air i Safari, produkt 10040 og standardinnstillingene, de samme nøytrale replikkene som i runde 1 (ikke gi dem svarene fra runde 1). Bruk gjerne nye personer. Kriteriet er uendret: begge må navne at produktet har for få gyldige salgsuker (ingen prognose fordi færre enn 3 gyldige uker). Meld ordrett svar, uten navn.
2. **320 px i Safari (obligatorisk kontroll, 2 minutter).** Åpne `http://127.0.0.1:8042/produkter/` som første side i en ny fane uten historikk, i responsiv designmodus ved 320 bredde, og prøv å dra siden sidelengs. Gjør det samme etter at du har gått innlogging → oversikt → produkt. Meld om siden beveger seg og i hvilken retning, og om den går tilbake av seg selv.
3. **Skip-lenken i Safari (valgfritt, 1 minutt).** Trykk Option+Tab på oversikten: er «Gå til Denne uken» første stopp med synlig ramme?
4. **VoiceOver (valgfritt, 5 minutter).** På 10025: navnet i av-tilstand (sies «Uvanlige uker» én gang?). På Innstillinger: leses statusen når metoden byttes, og leses hele feilmeldingen for 150? På 10012: leses varslene som liste («liste, 2 elementer»), og er leserekkefølgen riktig?
Ingenting som ikke er meldt, føres som verifisert.

## 2026-12-03 – Undersøkelse: er vår SM-10-protokoll strengere enn lærerens krav? (SM-10; DR-5, DR-9)

**Bakgrunn.** Brukeren vurderer at begge testpersonene i runde 1 har forstått hovedbudskapet, og at formålet er å teste brukerforståelse og ikke evnen til å gjengi en bestemt formulering. Undersøkelsen er et tillegg: alle ordrette svar og alle tidligere vurderinger (inkludert «bestått med forbehold» i `82d9471`, korreksjonen til «1 av 2» i `d0da618` og SM-10 som «ikke bestått») står uendret, og verken kode, tester eller suksesskriterier er endret. Bare **runde 1** er gjennomført (to personer 3. desember 2026); runde 2 den 4. desember er ikke kjørt, så det finnes ikke resultater fra en andre runde.

**Hva hver kilde faktisk krever.**

| Kilde | Hva den sier om SM-10 |
|---|---|
| Sensorveiledningen, del 1 (7 sider; søkt på nytt 3. desember 2026 etter «SM-10», «testperson», «brukertest», «tillit», «tillitsmerke» og «forståelse»: 0 treff) | **Ingenting om SM-10, brukertest eller forståelse av et tillitsmerke.** Nærmeste: kriterium 4 («brukeren forstår hva som kan gjøres og hva som skjer», «forståelige tilbakemeldinger, feilmeldinger og tomtilstander»), uten terskel. SM-10 er altså ikke et krav i veiledningen. **Ikke lest:** den overordnede veiledningen og veiledningen for del 2 |
| Lærerens tilbakemelding på PRD-en, punkt 4.5 (alvorlighet lav) | SM-ene måler ikke «at brukeren faktisk forstår tillitsmerket, som er tesen». Forslag: «SM-10: to personer utenfor gruppen får se produktsiden og kan **forklare hvorfor** ett produkt har tillitsmerket "lav"». Et forslag med «for eksempel», uten krav om at en bestemt betingelse nevnes og uten terskel |
| PRD SM-10 (gruppens tekst, `47a8857`, kilde oppgitt som lærerens punkt 4.5) | «each explains in their own words, **without reading the reason aloud**, why it has that label. The check passes when both **name the condition that decided the label (R-16)**.» Setningen om å navne betingelsen står ikke i lærerens tekst; i avstemmingen er første utkast gjengitt som «kan forklare med egne ord hvorfor det har merket», og når setningen kom inn er ikke sporet i denne undersøkelsen |
| R-16 i PRD-en | Første betingelse: «The product has **no forecast**, or fewer than 12 valid weeks: lav.» For 10040 er betingelsen som avgjorde merket altså «ingen prognose» (E29 e: «the no-forecast condition is checked first»); «færre enn 3 gyldige uker» er grunnen til at det ikke finnes noen prognose (R-6). Begrunnelsesteksten nevner begge |
| EXPERIENCE.md, Flow 3 | Eksempelsvar: «it has too few weeks of sales to make a forecast», og «he names the deciding condition». Feilsituasjonen er: «if Jonas **cannot explain** the label» |
| Vår protokoll (QA-loggen, skrevet av Claude 2. desember) | Bestått hvis svaret navner «ingen prognose fordi produktet har **færre enn 3 gyldige uker (for få uker med salg)**»; svar som bare gjentar «lav» eller «ikke så sikker» består ikke. **Parentesen og kravet om uker er protokollens egen presisering** (hentet fra Flow 3-eksempelet), ikke fra PRD-en eller læreren |

**De to personene mot tre lesninger av kravet.**

| | Lærerens ordlyd: kan forklare hvorfor «lav» | PRD bokstavelig: navner betingelsen som avgjorde (R-16: ingen prognose) | Vår protokoll: også for få gyldige salgsuker |
|---|---|---|---|
| Person 1: «Lav, har ikke nok data de siste uker, ingen forslag til mengde for bestilling.» | Ja | Ja | Ja |
| Person 2: «Lav betyr at det har ikke grunnlag data til å vite hvor mye skal de bestille.» | Ja | Ja (kan ikke si hvor mye som skal bestilles, altså ingen prognose; nevner ikke grunnen, uker) | **Nei** (nevner ikke uker) |

**Forståelsen av hovedbudskapet.** Begge svarene viser at personen har forstått kjernen i tesen: «lav» betyr at det ikke finnes nok data til å gi et forslag til bestilling, og derfor bør tallet ikke brukes uten videre. Svarene er egne ord og ikke en gjengivelse av sidens tekst.

**Konklusjon (det som kan fastslås).**
1. **Protokollen er strengere enn lærerens krav**, og etter min lesning også strengere enn PRD-ens bokstavelige tekst («navner betingelsen som avgjorde merket (R-16)», der første betingelse for et produkt uten prognose er «ingen prognose»). Det ekstra kravet om «for få gyldige salgsuker» kom fra protokollens egen presisering (og fra Flow 3-eksempelet) og ble forsterket av korreksjonen 3. desember. Under lærerens ordlyd og PRD-ens bokstavelige lesning består begge personene; «1 av 2» gjelder bare under protokollens lesning.
2. **Sensorveiledningen stiller ikke noe krav til SM-10.** Den vurderer ikke om testpersoner kan gjengi en betingelse; den ser bare etter spor av designarbeid og forståelige tilbakemeldinger. SM-10 er et gruppesatt mål (PRD §8) med lærerens forslag som utgangspunkt.
3. **Det som ikke er avklart,** og som eieren av kravet (brukeren) må avgjøre: om «betingelsen som avgjorde merket» betyr «ingen prognose» (bokstavelig R-16), «for få gyldige uker» (protokollen og Flow 3) eller «en forklaring med egne ord av hvorfor» (lærerens ordlyd). Det er en uklarhet i PRD-ens SM-10, ikke et nytt krav.

**Forbehold som skal stå i loggen uansett valg.**
- Hvis lesningen endres etter at resultatet er kjent, må det føres som en **presisering med dato og grunn**, ikke som en stille endring, og begge vurderingene (under protokollen: 1 av 2; under den nye lesningen: 2 av 2) skal stå ved siden av hverandre. Ellers ser det ut som at kriteriet er flyttet etter resultatet.
- Den nye ordlyden («for få gyldige salgsuker (2 av minst 3)») er uansett en forbedring av begrunnelsen: person 2 sa ikke noe om uker, så «gyldige uker» kom ikke tydelig nok fram. Den står ved lag og endres ikke her.
- Runde 2 4. desember er billig tilleggsbevis (15 minutter). Hvis den kjøres, må kriteriet **avgjøres på forhånd** og føres før svarene kommer.

**Avklaring som trengs fra brukeren før noe endres.** (1) Hvilken lesning skal gjelde for SM-10: protokollens (for få gyldige salgsuker), PRD-ens bokstavelige («ingen prognose») eller lærerens («forklare hvorfor»)? (2) Hvis ikke protokollens: skal PRD-ens SM-10, epic-akseptkriteriet og protokollen få en presisering (krever godkjenning, rad i endringsloggene), og skal runde 1 da føres som 2 av 2 under den presiserte lesningen, med dagens vurdering stående ved siden av? (3) Skal runde 2 kjøres uansett?

## 2026-12-03 – SM-10: runde 2, alle fire svar og begge vurderingene side om side, presiseringen og samlet krav- og avvikskontroll (SM-10, FR-19, FR-25; NFR-4, NFR-6, NFR-11; UX-DR7, UX-DR45; DR-5, DR-7, DR-9)

### Runde 2 og alle fire svar (ordrett og anonymt)

**Runde 2** ble gjennomført av brukeren **3. desember 2026** (og ikke 4. desember, som planen sa) på en MacBook Air i Safari, produkt 10040 «Snøskuffe aluminium», med den forbedrede begrunnelsesteksten (`22328f0`; testserveren kjørte den nye koden). **Ikke meldt:** om de to personene var de samme som i runde 1 eller nye, hvilke replikker som ble brukt (planen sa de samme som i runde 1), om svarene ble sagt eller skrevet, om noen leste siden høyt, og Safari-versjonen (18.6 og macOS 15.6.1 er lest av Claude fra maskinen 3. desember).

| Runde | Person | Svar |
|---|---|---|
| 1 | 1 | «Lav, har ikke nok data de siste uker, ingen forslag til mengde for bestilling.» |
| 1 | 2 | «Lav betyr at det har ikke grunnlag data til å vite hvor mye skal de bestille.» |
| 2 | 1 | «Lav: har ikke nok informasjon, gi ikke informasjon til hvor mye må bestille.» |
| 2 | 2 | «Lav: produkt Har bare 2gyldige salguker, prognose trenger minst 3.» |

### Begge vurderingene side om side (ingen er overskrevet)

**Lesning A: den opprinnelige protokollen** (skrevet 2. desember; krever at svaret navner «ingen prognose fordi produktet har færre enn 3 gyldige uker (for få uker med salg)»). **Lesning B: den presiserte** (lærerens opprinnelige krav, punkt 4.5: kan forklare hvorfor produktet har merket «lav»; svaret viser at merket følger av dataene, for eksempel for lite data til en prognose og dermed ingen bestillingsmengde; ikke nødvendig å bruke begrunnelsens ordlyd eller antall uker; kriteriet i PRD, epics og Flow 3 etter presiseringen).

| Svar | Lesning A (opprinnelig) | Lesning B (presisert) | Merknad |
|---|---|---|---|
| Runde 1, person 1 | Bestått | Bestått | navner for lite data og at det ikke finnes noe bestillingsforslag |
| Runde 1, person 2 | **Ikke bestått** (vurderingen 3. desember, `d0da618`) | **Bestått** | forklarer at det ikke finnes noe grunnlag til å si hvor mye som skal bestilles; nevner ikke uker |
| Runde 2, person 1 | **Ikke bestått** | **Bestått** | «ikke nok informasjon» og at den ikke gir noe mengdeforslag; nevner ikke uker |
| Runde 2, person 2 | Bestått, med forbehold | Bestått, med forbehold | navner for få uker (2 av minst 3), men svaret ligner varselet på siden («Produktet har bare 2 gyldige salgsuker. Prognose trenger minst 3 for å lage en prognose.») nesten ordrett; **ikke meldt** om personen leste teksten høyt, og kriteriet krever egne ord |

**Resultat per runde og samlet.**

| | Lesning A | Lesning B |
|---|---|---|
| Runde 1 | 1 av 2: **ikke bestått** (uendret) | 2 av 2: bestått |
| Runde 2 | 1 av 2: **ikke bestått** | 2 av 2: bestått, med forbehold om person 2 |
| SM-10 samlet | **Ikke bestått** under den opprinnelige lesningen (to runder, 2 av 4 svar) | **Bestått** under den presiserte lesningen (4 av 4 svar), med forbeholdene under |

Den opprinnelige vurderingen («1 av 2», `d0da618`) og den første, for lempelige («bestått med forbehold», `82d9471`) står i historikken og er ikke slettet. Under lesning A er det eneste svaret som navner både for lite data og uker **runde 1, person 1 og runde 2, person 2**; under lesning B består alle fire fordi hver forklarer at merket følger av at det mangler data til å gi et bestillingsforslag.

**Forbehold som gjelder uansett.** (1) To runder med to personer er en kvalitativ sjekk, ikke et utvalg. (2) Testen ble ledet av et gruppemedlem, og svarene er gjengitt av brukeren; Claude har ikke hørt dem, og det finnes ikke opptak. (3) Begge svarene i runde 2 begynner med «Lav:», slik begrunnelsen på siden gjør, og person 2 i runde 2 ligner sidens tekst nesten ordrett; det er mulig at begrunnelsesteksten gjorde det lettere å svare, som den skal, men også mulig at den ble gjengitt. Det kan ikke avgjøres uten at brukeren melder hvordan personene svarte. (4) Det er ikke meldt om runde 2 hadde andre personer enn runde 1; er det de samme, har de sett siden før. (5) Runde 2 ble tatt med den forbedrede teksten etter at runde 1 viste at «gyldige uker» ikke kom tydelig nok fram; forbedringen er beholdt (`22328f0`).

### Presiseringen av kravet (dokumentert)

- **Dato:** 3. desember 2026. **Gjort etter at resultatene fra runde 1 og runde 2 var kjent.** Det betyr at kriteriet er presisert med kunnskap om svarene, og det er derfor ført åpent: begge vurderingene står side om side over, og endringsloggene i PRD (§12), `epics.md` og `EXPERIENCE.md` sier det samme.
- **Hva som er presisert:** PRD SM-10 og SM-10-linjen i inventaret i `epics.md`, det første akseptkriteriet i story 4.2 og Flow 3 i `EXPERIENCE.md`: «navner betingelsen som avgjorde merket (R-16)» er byttet med «kan forklare hvorfor produktet har merket, og forklaringen viser at merket følger av dataene (for eksempel for lite data til en prognose, R-16 trinn 1), uten å måtte bruke begrunnelsens ordlyd eller antall uker». «Med egne ord», «uten å lese begrunnelsen høyt» og at et svar som bare gjentar «lav» eller «usikker» ikke består, er uendret.
- **Begrunnelse:** lærerens opprinnelige krav er punkt 4.5 i tilbakemeldingen på PRD-en: «to personer utenfor gruppen … kan forklare hvorfor ett produkt har tillitsmerket "lav"», for å måle det som er tesen, at brukeren forstår tillitsmerket. Gruppens egen setning om å navne betingelsen var strengere enn det og tvetydig: første betingelse i R-16 er «ingen prognose», mens protokollen leste den som «for få gyldige uker». Brukeren godkjente presiseringen 3. desember 2026 på vilkår av at den er i samsvar med lærerens opprinnelige krav; jeg vurderer at den er det (hvorfor-forklaring, ingen bestemt ordlyd), og at det stemmer med at tesen er forståelse og ikke gjengivelse. **Merk:** brukeren viste til «den originale sensorveiledningen»; del 1 av den (7 sider) inneholder **ingenting** om SM-10, brukertest eller forståelse av et tillitsmerke (søkt 3. desember: 0 treff). Kravets opprinnelse er lærerens tilbakemelding på PRD-en (punkt 4.5), ikke sensorveiledningen; den overordnede veiledningen og del 2 er ikke lest.
- **Kravreferanser:** PRD SM-10 og §12 (`3589d73`), FR-19, FR-25, R-16, NFR-4 (ingen navn), DR-5 (endringsloggene), DR-9 (QA-loggen); `epics.md` story 4.2 og inventaret; UX Flow 3. Meldingskatalogen og testene er ikke endret av presiseringen.
- **Den opprinnelige protokollen** (2. desember) står uendret over i QA-loggen og er ikke skrevet om. For alle vurderinger etter presiseringen gjelder den **presiserte protokollen** under.

### Presisert protokoll (gjelder fra 3. desember 2026; erstatter bare vurderingsregelen)

Oppsett, replikkene og føringen er uendret (se protokollen over). **Vurdering:** bestått for en person hvis hen kan forklare hvorfor produktet har merket «lav» med egne ord, og forklaringen viser at merket følger av dataene (for eksempel «for lite data til å lage en prognose», «det kan ikke si hvor mye jeg skal bestille», «for få uker med salg»). Det er ikke nødvendig å bruke ordlyden «gyldige uker» eller å nevne tallet 3. Bestått gjelder ikke hvis svaret bare gjentar «lav» eller «usikker» uten grunn, hvis personen leser begrunnelsen høyt eller gjengir den ordrett uten å forklare, eller hvis forklaringen er feil (for eksempel at produktet selger dårlig). SM-10 er bestått når begge personene består. Når et svar ligner sidens tekst nesten ordrett, føres det med forbehold og spørsmålet om personen leste høyt.

### Samlet krav- og avvikskontroll for story 4.2

**Akseptkriteriene (epics.md, story 4.2).**

| Akseptkriterium | Status |
|---|---|
| 1. SM-10: to personer forklarer «lav» på 10040; QA-loggen har dato og resultat uten navn | Kjørt to ganger. **Bestått under den presiserte lesningen**, ikke bestått under den opprinnelige; begge ført; forbehold over |
| 2. Mislykket SM-10: begrunnelsestekstene skrives om (rad i Meldingskatalogen og i UX-endringsloggen), `explanation/` følger, sjekken gjentas | Gjort: ny ordlyd godkjent av brukeren, `22328f0`, rader i kataloget og endringsloggen, tester, og sjekken gjentatt (runde 2). Ordlyden beholdes |
| 3. Impeccable finish review mot `docs/DESIGN.md`; funn rettet eller ført; 390 × 844 og 820 × 1180 kontrollert; ingen Impeccable-kommando skriver `DESIGN.md` gjennom lenken | Gjort: fem funn og tre utsatte punkter, hvert rettet eller ført med begrunnelse; størrelsene målt; `DESIGN.md` er endret på den virkelige stien med brukerens godkjenning og lenken er uendret |
| 4. Manuell sjekkliste: NFR-6 ved UX-DR7-størrelsene, NFR-7, NFR-11, hver tilstand i UX-DR45; QA-loggen har dato, OS, nettleser, størrelse, ekte enhet eller responsiv visning, resultat; feil rettet eller ført | Gjort for alt unntatt **én obligatorisk kontroll: forskyvningen ved 320 px i Safari** (nedenfor). Feil: B7 rettet (`87905e2`); Shift+Tab, rullehint, rutenettets kontrast og nabotrekantene er dokumenterte begrensninger |

**BMAD.**

| Krav | Status |
|---|---|
| Spesifikasjon med sjekkpunkt, lengdeavvik begrunnet og godkjent | Ja (ca. 4 000 tokens mot 1 600, godkjent) |
| Bygging av underagent (steg 3), byggecommit først | Ja: `daf654a`; leste diffen og kjørte suiten selv |
| Faktisk BMAD Code Review med fire lag, triage og én commit per rotårsak | Ja: 24 rader, 7 rettet i fire commits (1 til verifisert uten funn, 2 utsatt, 14 avvist); `workflow.md`-avviket avklart |
| Statusoverganger | `in-progress` → `in-review` / `review`; **`done` settes først etter den korte runden under, rett før flettingen** |
| Avvik dokumentert | Se tabellen under |

**Lærerens tilbakemelding.**

| Krav | Status |
|---|---|
| 4.5 / SM-10: forklare hvorfor «lav» | Oppfylt under lærerens ordlyd (4 av 4 svar), med forbehold (runde 2, person 2); presisering ført |
| Commit-kriteriet: byggecommit først, deretter én commit per reviewrettelse, gruppert bare ved felles rotårsak | Fulgt: `daf654a`, så `7184b53`, `d3a3443`, `e6f5177`, `af6f866`, `a01aaec`, `7957afc`, `70c0a62`, `c7af1e2`, `87905e2`, `22328f0`. To commits samler funn med felles rotårsak og er begrunnet i triagen (`7957afc`: tester med faste tall og en tekstpåstand; `c7af1e2`: endringsloggen og kroppen i EXPERIENCE.md) |
| Ærlig om begrensninger | Dokumentert i README, statustabellen og her |

**Sensorveiledningen, del 1.**

| Kriterium | Status |
|---|---|
| 1 Prosess og KI-styring | Sporbar vei: spesifikasjon, byggecommit, rettinger med hash, Review Triage Log, KI-styringsloggen (tilfelle 61 til 63), QA-logg og sesjonslogg |
| 3 Kvalitetssikring og testing | 1915 tester, nye tilgjengelighetstester, målinger, review og feil som ble funnet og rettet (tabellene over) |
| 4 Design og brukeropplevelse | Kontrast, tastatur, etiketter, alternativtekst og skjermstørrelser er målt og testet; designgjennomgang gjort; forståelse av tillitsmerket sjekket (SM-10); **skjermleser er ikke nevnt i veiledningen** |
| 6 README og kjørbarhet | README er oppdatert med testede skjermer og begrensninger |
| 7 Ryddighet | Ingen hemmeligheter eller lokale stier i diffen (skannet); ingen løse filer; ingen kode, avhengighet eller workflow utover storyen |

**Avvik og hvordan de er håndtert.** (1) Spesifikasjonen er over 1 600 tokens: godkjent. (2) `DESIGN.md` endret mot «Never» i spesifikasjonen: brukerens godkjenning 1. desember, ført. (3) Bryterens beskrivelse endret mot den frosne teksten (B7): ført i Spec Change Log. (4) Spesifikasjonens Design Notes er feil om Shift+Tab og er ikke rettet (BMAD-regel); faktaene står i QA-loggen. (5) Byggeagenten committet rettingene selv (brukerens godkjenning). (6) SM-10 er presisert etter at resultatene var kjent: åpent ført (over). (7) Runde 2 ble tatt 3. desember og ikke 4. desember. (8) BMAD sier `done` etter reviewen; her etter den korte runden. (9) Min første SM-10-vurdering var for lempelig, og den neste for streng i forhold til lærerens krav: KI-styringstilfelle 62 og 63.

**Dokumenterte begrensninger for story 4.4 (ikke mangler i 4.2).** Shift+Tab etter en lagring (bekreftelsen får fokus og Shift+Tab går bakover gjennom listen); ingen synlig rullehint på diagrammet; rutenettets kontrast (1,36:1, godkjent unntak); nabotrekantene som overlapper med 8 px; «Forklaring» og listekortet sier «gyldige uker» mens tillitspanelet sier «gyldige salgsuker»; VoiceOver er ikke hørt på alt (valgfritt); iPhone-versjonene. **Uverifisert kilde:** refleksjonsrapportens veiledning (del 2).

### Den ene korte manuelle runden som gjenstår (brukeren; testserveren står)

SM-10 trenger ingen ny runde. Det som gjenstår, er den obligatoriske kontrollen og to valgfrie punkter, samlet på ca. 10 minutter:
1. **320 px i Safari (obligatorisk NFR-6-kontroll, 2 minutter).** Åpne `http://127.0.0.1:8042/produkter/` som første side i en ny fane uten historikk, i responsiv designmodus ved 320 bredde, og prøv å dra siden sidelengs. Gjør det samme etter innlogging → oversikt → produkt. Meld om siden beveger seg, i hvilken retning, og om den går tilbake av seg selv. Chrome måler 0 overløp på alle sider ved 320 px.
2. **Skip-lenken i Safari (valgfritt, 1 minutt).** Option+Tab på oversikten: er «Gå til Denne uken» første stopp med synlig ramme?
3. **VoiceOver (valgfritt, 5 minutter).** Navnet på bryteren i av-tilstand (10025), statusen ved metodebytte og hele feilmeldingen for 150 på Innstillinger, varsellisten på 10012 som liste, og leserekkefølgen.
4. **Meld også (spørsmålene fra SM-10, ett svar):** var personene i runde 2 de samme som i runde 1, og leste noen siden høyt?
Ingenting som ikke er meldt, føres som verifisert. Etter runden og etter at jeg har ført den: `done`, PR med BMAD Review-kommentar, grønn CI og separat flettegodkjenning.

## 2026-12-03 – Story 4.2: siste manuelle kontroll, SM-10 godkjent, endelig krav- og avvikskontroll og opprydding (SM-10, FR-19, FR-25; NFR-4, NFR-6, NFR-11; UX-DR7, UX-DR45; DR-5, DR-7, DR-9)

**Siste manuelle kontroll (brukeren, 3. desember 2026).** Safari 18.6 på macOS 15.6.1 (lest av Claude fra maskinen; ikke meldt av brukeren), responsiv designmodus ved **320 × 800 px** (responsiv visning, ikke en ekte enhet).

| Kontroll | Resultat |
|---|---|
| 320 px, `/produkter/` åpnet som første side i en ny fane uten historikk | Siden beveger seg **midlertidig mot høyre** og går **automatisk tilbake når styreflaten slippes**. Ingen vedvarende sidelengs forskyvning |
| 320 px, etter innlogging → oversikt → produkt | Samme: midlertidig forskyvning mot høyre, går tilbake av seg selv; ingen vedvarende forskyvning |
| Vurdering | Tyder på **elastisk rulling** i Safari, men **årsaken er ikke endelig bekreftet** (ingen test skiller den fra en annen årsak). NFR-6 krever ingen sidelengs rulling fra 320 px; målt overløp er 0 i Chrome på alle sider og størrelser (inkludert oversikten og ti produktsider ved 320 px), og det finnes ingen vedvarende forskyvning i Safari. Jeg vurderer NFR-6 som oppfylt for dette punktet og fører den midlertidige bevegelsen som **dokumentert begrensning med uforklart årsak**, ikke som løst |

Den forrige observasjonen (2. desember og tidligere stories) er dermed bekreftet som midlertidig, og at det skjer også uten historikk i fanen svekker forklaringen om Safaris tilbake-sveip (3. desember: en ny fane uten historikk ga samme bevegelse); den er derfor ikke lenger den mest sannsynlige forklaringen, og ingen forklaring er bekreftet.

**SM-10, runde 2: svar fra brukeren på spørsmålene fra forrige oppføring.** Begge personene i runde 2 var **nye** (ikke de samme som i runde 1), og begge svarte **med egne ord uten å lese teksten høyt**. Dermed er forbeholdet jeg førte for runde 2, person 2 (svaret ligner varselet på siden nesten ordrett) besvart av brukeren: ikke lest høyt, egne ord. Forbeholdet står i historikken; den nye opplysningen er meldt av brukeren og ikke hørt av Claude.

**Brukerens godkjenning (3. desember 2026): SM-10 er bestått etter den dokumenterte, presiserte vurderingen basert på lærerens krav.** Resultatene etter den **opprinnelige, strengere protokollen er beholdt** og står uendret i oppføringen over: runde 1 1 av 2 og runde 2 1 av 2 (person 1 uten uker; person 2 bestått), altså ikke bestått etter den opprinnelige lesningen. Endelig status for SM-10: **bestått etter den presiserte lesningen (4 av 4 svar, med nye personer i runde 2 og egne ord); ikke bestått etter den opprinnelige protokollens strengere lesning (2 av 4).** Presiseringen er gjort etter at resultatene var kjent og er ført åpent i PRD §12, `epics.md`, `EXPERIENCE.md` og over.

**De valgfrie punktene** (skip-lenken i Safari med Option+Tab, VoiceOver på bryterens av-tilstand, metodestatusen, hele feilmeldingen, varsellisten og leserekkefølgen, VoiceOver på iPhone, Safari- og iOS-versjonen på iPhonen) er **ikke gjennomført** etter brukerens beslutning og står som **uverifisert** i `issues.md`, README og her.

### Endelig krav- og avvikskontroll

**Akseptkriteriene (story 4.2).**

| Akseptkriterium | Status |
|---|---|
| 1. SM-10: to personer forklarer «lav» på 10040; dato og resultat uten navn | **Oppfylt** etter den presiserte lesningen (godkjent av brukeren); ikke oppfylt etter den opprinnelige, og begge er ført |
| 2. Mislykket sjekk: tekstene skrives om, kataloget og endringsloggen, `explanation/`, sjekken gjentas | **Oppfylt** (`22328f0`; runde 2 med nye personer) |
| 3. Finish review mot `docs/DESIGN.md`; funn rettet eller ført; 390 × 844 og 820 × 1180; ingen kommando skriver `DESIGN.md` gjennom lenken | **Oppfylt** |
| 4. Manuell sjekkliste: NFR-6, NFR-7, NFR-11, hver tilstand i UX-DR45; QA-loggen har dato, OS, nettleser, størrelse, enhet eller responsiv visning og resultat; feil rettet eller ført | **Oppfylt**: alle obligatoriske kontroller er gjort; 320 px-kontrollen er ført; B7 rettet; resten er dokumenterte begrensninger eller valgfrie og uverifiserte punkter |

**Obligatoriske krav, valgfrie tester og dokumenterte begrensninger (endelig).**

| Type | Punkter | Status |
|---|---|---|
| Obligatorisk (verifisert) | SM-10; NFR-6 (målt og testet, Safari/iPhone, 320 px-kontrollen); NFR-7; NFR-11 (tastatur, fokus, etiketter, kontrast, språk, alternativtekst); UX-DR45 (hver tilstand har en test, fem er sett for hånd); DR-9 | Oppfylt |
| Valgfrie, ikke gjennomført, **uverifisert** | Skip-lenken i Safari; VoiceOver på bryterens av-tilstand, metodestatus, hele feilmeldingen, varsellisten og leserekkefølgen; VoiceOver på iPhone; Safari- og iOS-versjonen på iPhonen | Åpne i `issues.md`; Chrome-treet viser riktig semantikk, men et tre er ikke tale |
| Dokumenterte begrensninger (story 4.4) | Shift+Tab etter en lagring; ingen rullehint på diagrammet; rutenettets kontrast (1,36:1); nabotrekantene som overlapper med 8 px; «gyldige uker» og «gyldige salgsuker» på samme side; **den midlertidige elastiske forskyvningen ved 320 px i Safari med uforklart årsak** | Føres i statustabellen og README i story 4.4 |
| Uverifisert kilde utenfor 4.2 | Refleksjonsrapportens veiledning (del 2, 30 %) og den overordnede veiledningen | Åpent punkt |

**BMAD.** Spesifikasjon godkjent ved sjekkpunkt 1 (lengdeavvik begrunnet); bygging av underagent (steg 3) med byggecommit først; BMAD Code Review gjennom `bmad-code-review` med fire skrivebeskyttede lag, triage og én commit per rotårsak (24 rader: 7 rettet i fire commits, 1 verifisert uten funn, 2 utsatt, 14 avvist); rettinger fra designgjennomgangen, den manuelle runden og SM-10 hver i egen commit; commit-hashene står i Review Triage Log, endringsloggene og her. Spesifikasjonen settes til `done` før flettingen (alle obligatoriske krav er oppfylt), og sprintstatusen til `done` etter flettingen, som i story 4.1. Ingen ukommitterte endringer.

**Lærerens tilbakemelding og sensorveiledningen.** Som i oppføringen om kravkontrollen tidligere 3. desember, uendret, med den ene forskjellen at SM-10 nå er oppfylt etter lærerens opprinnelige krav (punkt 4.5), og at sensorveiledningen del 1 ikke nevner SM-10.

**Avvik (endelig liste).** (1) Spesifikasjonen over 1 600 tokens: godkjent. (2) `DESIGN.md` endret mot «Never»: brukerens godkjenning 1. desember, ført. (3) Bryterens beskrivelse endret mot den frosne teksten: Spec Change Log. (4) Design Notes feil om Shift+Tab, ikke rettet (BMAD-regel); faktaene her. (5) Byggeagenten committet rettingene selv, med godkjenning. (6) **SM-10 presisert etter at resultatene var kjent**, godkjent på vilkår, ført åpent med begge vurderingene. (7) Runde 2 tatt 3. desember og ikke 4. desember, med nye personer. (8) KI-styringstilfelle 61 til 63 (rettinger fra VoiceOver, for lempelig og så for streng SM-10-vurdering, protokoll strengere enn læreren). (9) Én utilsiktet `git stash`, gjenopprettet uten tap. (10) Valgfrie retester ikke gjentatt; ført som uverifisert.

**Opprydding.** Testserveren på port 8042 er stoppet (ingen `runserver`-prosess, porten svarer ikke), og `prognose_s42` er slettet med `drop database`. Arbeidsdatabasen `prognose` er urørt (62 produkter). Ingen kode, test eller avhengighet er endret etter `22328f0`, hvor hele suiten ga 1915 bestått med `docker` i PATH; testene som leser PRD, epics og EXPERIENCE (349) er kjørt på nytt etter presiseringen og bestod. Ingen beståtte tester er gjentatt utover det.

## 2026-12-03 – Pull request #72, CI og fletting av story 4.2 (DR-7, DR-9)

Brukeren godkjente push og PR, og deretter flettingen etter grønn CI (to separate godkjenninger). Grenen `story/4-2-check-the-confidence-label-and-review-the-design` (39 commits, `0516e0f` som siste) ble pushet over HTTPS (ingen workflow-endring), og [PR #72](https://github.com/IBE160-2026/G40-lyamouri/pull/72) ble åpnet med en BMAD Review-kommentar der alle 24 funn har verdikt, beslutning og commit: 7 rettet i fire commits, 1 verifisert uten funn, 2 utsatt og 14 avvist. De 18 permanente lenkene i PR-beskrivelsen og kommentaren ble kontrollert mot GitHub (alle svarte). CI på PR-en: kjøring 47078787862 på `0516e0f`, **1915 bestått**, Ruff grønn, og Windows-jobben grønn; PR-en var `MERGEABLE` og `CLEAN`. PR #72 er flettet med en flettecommit, `7862b5f`, og **CI på `main` (kjøring 47079393804 på `7862b5f`) er grønn med 1915 bestått**. Lokal `main` er synkronisert (`main...origin/main`).

Spesifikasjonen var satt til `done` før flettingen (alle obligatoriske krav oppfylt og kontrollert), og sprintstatusen settes til `done` etter flettingen i avslutnings-PR-en. Den eksterne story-grenen er beholdt til brukeren godkjenner sletting; den lokale er slettet etter at den var flettet. Det som ikke er gjort: valgfrie retester (uverifisert), SM-10-resultatet etter den opprinnelige protokollen er 2 av 4 (beholdt), og de dokumenterte begrensningene tas inn i statustabellen i story 4.4.

**Opprydding av grener.** Brukeren godkjente 3. desember 2026 at den eksterne story-grenen `story/4-2-check-the-confidence-label-and-review-the-design` slettes; den er slettet fra GitHub etter at PR #72 var flettet (commit-ene er bevart i `main`), og den lokale ble slettet med `git branch -d`.

**Sesjonseksport og personvernkontroll (DR-5, NFR-4).** Brukeren kjørte `/export 4-2-2026-12-03.txt`; filen havnet i prosjektroten først etter at den første eksporten ikke fantes der (Claude leter bare i prosjektmappen). Claude maskerte stien til prosjektet (`<prosjektmappe>`), midlertidige mapper (`<midlertidig-mappe>`, en feilskrevet sti som `<feil-sti>`) og brukernavnet (`<bruker>`) i 8 treff (2 203 linjer etter at en brutt sti er slått sammen), skannet den maskerte filen etter brukernavn, absolutte stier, midlertidige mapper, e-postadresser, private IP-adresser, UUID-er, agent-ID-er, nøkler og token (null treff), slettet den umaskerte kopien i prosjektroten og la den maskerte i `.logs/mounia-03/sessions/4-2-2026-12-03.txt`. Eksporten dekker økta fram til eksporten, ikke avslutningen etterpå. Skanningen av alle tilføyde linjer i `main...HEAD` etter lokale stier, kontonavn, e-post, private IP-adresser og hemmeligheter ga ingen treff 3. desember 2026; dokumentene i avslutnings-PR-en er skannet på samme måte.


## 2026-12-04 – Story 4.3: sporbarhet for sensor, kontroll av hvert akseptkriterium, review og avvik (DR-5, DR-7, DR-8, AG-6, SM-8, NFR-4, D-2, D-10; PRD §10 spørsmål 3)

**Kilder.** Lest 3. og 4. desember 2026: `epics.md` (story 4.3, epic 4, reglene for hver story, D-2, D-8, D-10), `epic-4-context.md`, PRD (§10, §12, DR-5, DR-7, DR-8, AG-6, SM-8, NFR-4), addendum §7, Product Brief og lærerens tilbakemelding på den, sensorveiledningen del 1 (PDF, 7 sider, lest i sin helhet), `sprint-status.yaml`, `sprint-plan.md`, `issues.md`, `deferred-work.md`, spesifikasjonene til story 4.1 og 4.2, statustabellen, KI-styringsloggen og denne loggens overskrifter. **Ikke tilgjengelig og ikke lest:** den overordnede sensorveiledningen, veiledningen for del 2 (refleksjonsrapporten, 30 % av karakteren), den offisielle fristen på Canvas, og lærerens tilbakemelding utover filene i repoet. Ingenting om innholdet i disse er antatt, og ingenting er bygd for rapporten. `epic-4-context.md` er fra 1. desember og eldre enn flere planleggingsfiler (SM-10-presiseringen 3. desember er lest direkte fra `epics.md`); den ble ikke kompilert på nytt, som i story 4.2.

**Metode (kommandoene som ligger bak tallene; ingen av dem skriver noe).**
- Pull requester: `gh pr list --state merged --limit 100 --json number,headRefName,mergeCommit,comments,mergedAt,title`, filtrert på `story/`-grenene #8 til #72. Kommentar-id-ene, flettecommitene og om kommentaren inneholder «BMAD Code Review» kommer derfra.
- Commit-emner: `git log --no-merges --format='%h|%ad|%s' --date=short | grep -viE '[Ss]tory[ -][0-9]'`, og for hver treffer `git log --merges --ancestry-path <commit>..origin/main --reverse` for å finne pull requesten som flettet den.
- Sesjonseksporter: `git log --diff-filter=A --format=%h -- <eksport>` og samme `--ancestry-path` for å finne pull requesten som la eksporten til.
- Endringslogger: for hver commit som rørte PRD-en, spinen, `EXPERIENCE.md`, `DESIGN.md` og `epics.md` (`git log --follow`) ble det sjekket om hashen står i en av endringsloggene, og de som ikke sto der ble sammenlignet med radene etter dato og emne.
- Testnavn, spesifikasjoner, KI-logg, statustabell og personvern: `tests/test_traceability.py` (se under) og et skript med Python-modulen `ast` over `tests/` før testen fantes.
- Kildesøk: to nettsøk 4. desember 2026 (periodic review order-up-to, Silver/Pyke/Thomas), og hentingen av MIT ESD.260 forelesning 12 til en egen mappe utenfor repoet, lest som tekst.

### Resultat per akseptkriterium

| Kriterium | Funnet 4. desember (før rettingene) | Etter rettingene |
|---|---|---|
| KI-styringsloggen: minst fem tilfeller, minst ett per epic som er bygd, hvert med hva KI foreslo, hva som var feil, hva gruppen bestemte, commit eller PR | 63 tilfeller. Overskriftene nevner en story i epic 1: 9, epic 2: 13, epic 3: 5, epic 4: 4. Sju tilfeller (47 til 53) har «Hvorfor det hører hjemme her» i stedet for «Hva som var feil», fordi KI la fram et valg og ingen feil ble funnet; tilfelle 62 hadde ingen «Kilde»-linje | Innledningen forklarer de sju; «Kilde» er lagt til i tilfelle 62 (`686f229`); testen krever feltene og innhold i dem (`c0e104f`) |
| Statustabellen: hver FR og DR-10 har prioritet, status, stories, tester og grunn ved avvik; epic som ikke er bygd er markert; README lenker den | 38 rader (FR-1 til FR-36, FR-17b, DR-10), alle med prioritet, status, stories og tester der de er bygd. **FR-3** var «delvis bygd» med «–» som grunn. Ingen epic-markering. README lenket tabellen | FR-3 har nå grunnen fra statusnotatet 23. november (se avvik). Epic 5 til 8 står som «ikke bygd» (`686f229`). Testen sjekker at hvert testnavn finnes, at prioriteten er PRD-ens og at epic-linjene stemmer med FR-radene (`e73ebef`) |
| Sporet fra krav til kode: hver story nevner FR-n, hver test nevner FR-n, E-n eller NFR-, DR-, AD-n, hver commit nevner storyen, hver story er flettet gjennom en PR med BMAD Code Review-kommentar | 29 spesifikasjonsfiler, alle nevner et krav. 855 `test_`-funksjoner; to (`test_the_specificity_helper_counts_what_the_stylesheet_uses`, `test_a_list_of_weeks_for_the_explanation_needs_a_week`) nevner ingen ID i funksjonen. 25 story-PR-er (#8 til #72) er flettet, alle har en BMAD Code Review-kommentar (#52 har to); kommentarene på #54 og #58 ble lagt til 30. november, to dager etter flettingen. Av 251 commits siden 20. november (uten flettecommits) nevner **13** ingen story i emnet | De to testene har fått ID (`686f229`). De 13 commitene er **ikke rettet** (historikk skrives ikke om) og står i `docs/sporbarhet.md` med PR og grunn |
| Product Brief har endringene i addendum §7 | Briefen sa fortsatt «Confirm the final submission deadline» | Avsnitt 12 med de 13 punktene i §7, dato og commit for hvert, og de fire åpne spørsmålene besvart ved henvisning (`686f229`, `16bd8ea`). Godkjent tekst i avsnitt 1 til 11 er uendret |
| Lærebokkilder for ordre-opp-til-policyen og prosentmarginen, ellers at mangelen står i prosessdokumentasjonen | Forskningsrapport B sa at ingen lærebok var lest | Se «Kilder for lagerreglene» under |
| Beslutningsloggene, sesjonsloggene og de lagrede KI-øktene: viser BMAD og Claude Code, lenket fra README, ingen personopplysninger eller lokale stier; hver implementert story har eksport, lenket fra PR og sesjonslogg; hver endring etter godkjenning er i endringsloggene | 25 ferdige stories, 26 eksporter (story 2.11 har to), alle finnes. Fem sesjonslogger (2.8, 2.10, 3.2, 3.3, 4.1) nevnte ikke eksporten sin. README lenket ikke `sessions/`. Ingen **story-PR** lenker eksporten i selve PR-en bortsett fra #8 og #22 | Se «Eksporter og lenker» og «Personvern» under |

### Kilder for lagerreglene (PRD §10 spørsmål 3)

- **Lest i sin helhet:** MIT ESD.260/15.770/1.260 Logistics Systems, forelesningen «Inventory Management: More Probabilistic Demand» av Chris Caplice, oktober 2006 (7 sider), [`ocw.mit.edu`](https://ocw.mit.edu/courses/esd-260j-logistics-systems-fall-2006/bc18dd1b2543535a61f826d00a8c6e42_lect12.pdf). Side 5 viser omregningen fra `(s,Q)` til den periodiske policyen `(R,S)` (bestill opp til S hver R-te periode), og side 6 regner `S = x(R+L) + k·σ(R+L)` med sikkerhetslager `k·σ`. Det er en universitetsforelesning og ikke en lærebok, og sikkerhetslageret er en sikkerhetsfaktor ganger et standardavvik, ikke en prosent.
- **Funnet, ikke lest:** Silver, Pyke og Thomas, *Inventory and Production Management in Supply Chains* (fjerde utgave, Taylor & Francis, 2017), som en katalogpost i søket viser. Teksten er ikke lest, så den er et spor og ikke en kilde. Tre andre forelesningsnotater fra samme søk (MIT 15.762J, Stanford MS&E 262, MIT 15.761) er ikke lest; adressen til MIT 15.762J ga en nettside og ikke PDF-en ved henting.
- **Ikke funnet:** en kilde for en fast prosent som sikkerhetsmargin. R-8 beholder marginen som prosjektdefinert (PRD §11). Leverandørsidene i addendum §6 er fortsatt kildene til R-8 ellers.
- Kopien av PDF-en ligger ikke i repoet.

### Eksporter og lenker

26 eksportfiler for 25 ferdige stories finnes og er nevnt i sesjonsloggen til storyen etter at fem logger har fått et daterte tillegg («Tillegg fra story 4.3», `686f229`). **15 logger nevner eksporten som kode og ikke som en markdown-lenke** (1.6, 1.7, 1.8, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.9, 2.11 ×2, 2.12, 4.2); det er ikke rettet (review 7, EC-7, avvist: det ville ha endret 15 historiske logger), og `docs/sporbarhet.md` lenker alle eksportene.

**Kommentarer på story-PR-ene (4. desember 2026).** Brukeren godtok dette i prinsipp og ga en siste godkjenning etter at utkastene var vist (23 stykker, alle 87 lenker i dem kontrollert med `gh api` før postingen). Claude postet én kommentar på hver story-PR som ikke lenket eksporten, med permalenker til commit `e4243f4` (eksporten, sesjonsloggen, dokumentasjons-PR-en og indeksen): #10 (`7406884282`), #12 (`7406885065`), #14 (`7406885901`), #16 (`7406886786`), #18 (`7406887828`), #20 (`7406888897`), #24 (`7406889803`), #28 (`7406890661`), #31 (`7406891319`), #34 (`7406892142`), #37 (`7406893159`), #40 (`7406893786`), #44 (`7406894441`), #47 (`7406895399`), #50 (`7406896257`), #52 (`7406897078`), #54 (`7406897968`), #58 (`7406898753`), #61 (`7406899562`), #66 (`7406900488`), #68 (`7406901441`), #70 (`7406902144`), #72 (`7406902918`). #8 og #22 lenker eksporten i beskrivelsen og fikk ingen. Hver PR er telt på nytt med `gh pr view` etterpå (to kommentarer, #52 tre). Kriteriet «lenket fra pull requesten» er dermed oppfylt for alle story-PR-ene; kommentarene kan bare angres ved å slettes.

### Personvern (NFR-4)

`tests/test_traceability.py` skanner README, `docs/`, `.logs/` (også sesjonseksportene), `_bmad-output/` og `.env.example` etter lokale stier (`/Users/<navn>`, `/home/<navn>`, `X:\Users\<navn>`), e-postadresser og nøkkelblokker. Et manuelt søk 4. desember etter brukernavnet og `/Users/` ga ingen ekte treff (bare tekster som omtaler stien, og `<bruker>`). **To treff ble funnet av den utvidede skanningen:** `C:\Users\runneradmin\prognose` i `.logs/mounia-03/sessions/1-3-2026-11-22.txt` (linje 2815) og i denne loggen (Windows-testen i story 1.3). Det er hjemmemappen til GitHubs Windows-runner, ikke en person; unntaket `RUNNER_HOMES` i testen er bevisst og har en negativ test. `git@github.com` (SSH-adressen til GitHub) og `noreply@anthropic.com` (medforfatterlinja) er tillatt av samme grunn. **Skanningen av hele Git-historikken er ikke gjort her; den hører til story 4.4.**

### BMAD Code Review (4. desember 2026)

Fire skrivebeskyttede lag over `fad7103..686f229` (16 filer, +893/−10, 119 614 byte): Blind Hunter 14, Edge Case Hunter 22, Verification Gap 3 og 6 andre merknader, Acceptance Auditor 11. Kontrollsummen av alle filer var `eb9175e32ebea763` før og etter, og `git status` var ren. 24 rader i Review Triage Log i spesifikasjonen: 13 rettet i elleve commits (`8b4269c`, `e73ebef`, `b2434aa`, `6b7bf44`, `c0e104f`, `9581f25`, `064ac7c`, `27cf343`, `64d5876`, `16bd8ea`, `d1baf04`), 10 avvist (fem `false`, to `low` og tre der rettingen ville ha endret spesifikasjonen eller den godkjente teksten i briefen; i tillegg er EC-7 i rad 7 avvist fordi en lenkekrav ville ha endret 15 logger), én bekreftelse. Ingen `intent_gap`, `bad_spec` eller utsatt funn. Hovedfunnene: sporbarhetsindeksen koblet ikke en rad til sin egen story; statustabell-testen sjekket ikke at testnavnene finnes; personvernskanningen ville ha oversett stier uten avsluttende skråstrek og Windows-stier; briefens tabell manglet dato- og commit-kolonnene; Krav-kolonnen var en delmengde av storyenes Requirements-linjer; teksten om PR #22 motsa seg selv.

### AI-feil i denne storyen (DR-9)

1. Byggeagenten skrev i FR-3-raden at ingen grunn til «delvis bygd» er ført i noe dokument. Statusnotatet 23. november over tabellen sier grunnen (kontrollen mot kjernen hørte til epic 2). Hovedøkta erstattet teksten før commit (`686f229`); radens status er uendret og avgjøres i story 4.4.
2. Claude brukte en heredoc uten anførselstegn rundt notatene til byggeagenten, så skallet kjørte kommandoene i backticks, blant annet `uv run pytest`. Prosessen ble stoppet, `git status` viste at ingenting i repoet var endret, og notatene ble skrevet på nytt med Write-verktøyet og en heredoc med anførselstegn.
3. Spesifikasjonen sa i Implementation Notes at briefens tabell skulle ha tre kolonner, mens den frosne delen krever dato, endring, grunn og commit. Byggingen fulgte notatene; reviewen fant motsigelsen (rad 11), og tabellen er rettet i `16bd8ea`. Rettingen av notatene i spesifikasjonen er avvist etter regelen om at en retting som endrer spesifikasjonen avvises; avviket står her.
4. Byggeagenten skrev i `docs/sporbarhet.md` at tabellen var kontrollert med skript og at metoden står i QA-loggen, før en slik oppføring fantes. Metoden står nå her (se «Metode»), og setningen er riktig fra denne oppføringen.
5. Testene fra bygget var svakere enn det de påsto (se «BMAD Code Review»): rettet i elleve commits, hver med en negativ test.

### Avvik fra spesifikasjonen (ført åpent)

- **FR-3-raden i statustabellen er endret** selv om spesifikasjonen sier at ingen rad skal endres; kriteriet (DR-8) krever en grunn for hvert avvik, og testen krever den. Teksten er nå den som statusnotatet 23. november gir. Punktet om statusen er ført i `issues.md`.
- **Fem sesjonslogger er endret** (959, 960, 961, 966, 968) med et daterte tillegg som lenker eksporten; omfanget lister dem ikke, men AG-6-testen krever lenken.
- **README-linja om sesjonsloggene er skrevet om til to lenker** (ikke bare lagt til).
- **`RUNNER_HOMES`** tillater `C:\Users\runneradmin` og `/home/runner` (se «Personvern»).
- **Byggeagenten fikk rettegruppene i én melding med en kopi av filene etter hver gruppe** (en utvidelse av BMADs standardmelding) slik at hver gruppe kunne bli en egen commit.

### Testresultater

| Kjøring | Resultat |
|---|---|
| Byggets egen test (`tests/test_traceability.py`), fem kjøringer, 4. desember | 20 bestått hver gang |
| Hele suiten etter bygget (`686f229`), `docker` i PATH | 1935 bestått, ingen hoppet over (1915 før) |
| Testfilen etter reviewrettingene, fem kjøringer | 32 bestått hver gang |
| Hele suiten etter reviewrettingene (`2cd66c9`) | 1947 bestått, ingen hoppet over |
| `uv run ruff check`, `uv run ruff format --check`, `makemigrations --check` | rene, ingen endringer |

Testene bruker ikke Git, nettverk eller klokke. Sjekkene som trenger GitHub (commit-emner, review-kommentarer, flettecommiter) er kjørt som skript og står i `docs/sporbarhet.md`; story 4.4 gjentar dem på siste commit.

### Ikke verifisert

PR-numre, hasher og kommentar-id-er i `docs/sporbarhet.md` har ingen test (de krever GitHub); de ble hentet fra `gh` 4. desember. Hele Git-historikken er ikke skannet for personopplysninger (story 4.4). Frist og refleksjonsrapport: se «Kilder». Lenkene i BMAD Review-kommentaren på PR #74 (14) og i de 23 kommentarene (87) er kontrollert med `gh api` 4. desember; lenkene i PR-beskrivelsen er kontrollert på samme måte.

### Samlet krav- og avvikskontroll før PR (4. desember 2026)

**Akseptkriteriene (story 4.3).**

| Akseptkriterium | Status | Grunnlag |
|---|---|---|
| KI-styringsloggen: minst fem tilfeller, minst ett per epic som er bygd, hvert med de fire feltene (DR-5, SM-8, D-2) | **Oppfylt** | 64 tilfeller; epic 1 til 4 har 9, 13, 5 og 5 med story i overskriften (tilfelle 64 er nytt i denne storyen); `tests/test_traceability.py` krever feltene og innhold i dem |
| Statustabellen: hver FR og DR-10 med prioritet, status, stories, tester og grunn ved avvik; epic som ikke er bygd er markert; README lenker den (DR-8, D-2) | **Oppfylt** | 38 rader testet mot PRD §8.5; epic 5 til 8 markert; **FR-3-raden står fortsatt som «delvis bygd»**, nå med grunnen fra statusnotatet 23. november, og story 4.4 avgjør statusen ved innlevering |
| Sporet fra krav til kode: story → FR-n, test → ID, commit → story, story → PR med BMAD Code Review-kommentar (DR-5, DR-7, SM-8, D-8, D-10) | **Delvis oppfylt, avvik ført** | Alle 29 spesifikasjoner og 855 testfunksjoner nevner et krav; alle 25 story-PR-er har kommentaren. **13 commits siden 20. november nevner ingen story i emnet** (ikke rettet, historikk skrives ikke om; listet med PR og grunn i `docs/sporbarhet.md`), og kommentarene på #54 og #58 kom to dager etter flettingen |
| Product Brief har endringene i addendum §7 (DR-5) | **Oppfylt** | Avsnitt 12 (`686f229`, `16bd8ea`) |
| Lærebokkilder, ellers mangelen i prosessdokumentasjonen (PRD §10 spørsmål 3) | **Oppfylt som mangel** | Ingen lærebok er lest og ingen kilde for en prosentmargin er funnet; MIT-forelesningen er lest; alt står i `docs/sporbarhet.md` og her |
| Beslutningslogger, sesjonslogger og lagrede KI-økter: lenket fra README, ingen personopplysninger eller lokale stier, eksport per story lenket fra PR og sesjonslogg, endringslogger (AG-6, DR-5, NFR-4) | **Oppfylt** (15 sesjonslogger nevner eksporten som kode, ikke som lenke; ført som avvik) | README lenker alt; personvernskanningen er grønn; endringsloggene er sjekket (plassholdertest og manuell sammenligning); eksport finnes for alle 25 stories og er nevnt i sesjonsloggen; 23 story-PR-er fikk en kommentar med permalenker 4. desember (#8 og #22 lenket allerede) |

**BMAD og læreren.** Bygget er committet først (`686f229`) og hver retting har egen commit (`8b4269c` til `d1baf04`, elleve commits, grupper bare ved samme rotårsak); reviewen er kjørt av fire skrivebeskyttede lag og alle 24 funn har dom og begrunnelse i spesifikasjonen; spesifikasjonen er `done` og sprintstatusen `review`. Lærerens tilbakemelding på briefen («oppdater briefen i repoet slik at historikken viser hvordan planen utviklet seg») er oppfylt med avsnitt 12 og uendret godkjent tekst. Fristkilden (issues.md 2026-11-30) er ført i PRD §12; selve datoen er ikke kontrollert mot Canvas.

**Sensorveiledningen del 1.** Kriterium 1 (prosess og KI-styring): `docs/sporbarhet.md` knytter plan, spesifikasjon, PR, review, commit og lagret økt per story, og avvikene fra planen er listet; kriterium 6 og 7 er berørt bare gjennom README-lenkene og at ingenting er lagt i rota. Varseltegnet «dokumentasjonen av KI-bruk kan ikke knyttes til konkrete endringer» er møtt av KI-loggens commit- og PR-felt og av indeksen. Sensorveiledningen nevner ikke SM-10 (søkt 3. desember).

**Utsatt eller ikke gjort, med begrunnelse og oppfølging.**

| Punkt | Begrunnelse | Oppfølging |
|---|---|---|
| 13 commits uten story i emnet | Historikk skrives ikke om (brukerens regel) | Listet i `docs/sporbarhet.md`; story 4.4 gjentar kontrollen på siste commit |
| 15 sesjonslogger nevner eksporten som kode | Rettingen ville ha endret 15 historiske logger; indeksen lenker alle | Story 4.4 kan beslutte |
| FR-3 «delvis bygd» | Statusen ved innlevering settes i story 4.4 (D-2, DR-8) | `issues.md` (opprettes i sesjonsloggen), story 4.4 |
| Frist ikke kontrollert mot Canvas | Bare brukeren kan kontrollere | `issues.md` (åpent punkt fra 30. november) |
| Hele Git-historikken skannet for personopplysninger | Hører til story 4.4 (NFR-4) | Story 4.4 |
| Refleksjonsrapporten (del 2) og den overordnede veiledningen | Ikke i repoet, ikke lest, ingenting antatt | `issues.md` (åpent punkt fra 2. desember) |
| PR-kommentarer med lenker til eksportene | Skriver til GitHub; krevde brukerens siste godkjenning | **Gjort 4. desember** (23 kommentarer, se «Kommentarer på story-PR-ene») |
| Punktene fra story 4.2 som er rutet til 4.4 (SM-10 i to lesninger, Shift+Tab, uverifiserte manuelle kontroller, «gyldige uker»/«gyldige salgsuker», Windows, SM-2 med en person) | Ikke obligatoriske for 4.3 | Uendret i story 4.4 |

## 2026-12-04 – Pull request #74, CI og fletting av story 4.3 (DR-7, DR-9)

Brukeren godkjente push og PR, deretter kommentarene på story-PR-ene (etter å ha sett utkastene), og til slutt flettingen etter grønn CI (tre separate godkjenninger). Grenen `story/4-3-make-the-process-traceable-for-the-examiner` (18 commits, `b20f17b` som siste) ble pushet over HTTPS (ingen workflow-endring), og [PR #74](https://github.com/IBE160-2026/G40-lyamouri/pull/74) ble åpnet med en BMAD Code Review-kommentar der alle 24 funn har dom og commit (14 permalenker kontrollert med `gh api`, alle svarte). CI på PR-en: kjøring [47302714948](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/47302714948) på `e4243f4` og [47303895811](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/47303895811) på `b20f17b`, begge grønne med 1947 bestått, ingen hoppet over, og Ruff grønn. PR-en var `MERGEABLE`/`CLEAN`.

Brukeren godkjente flettingen med «Create a merge commit». PR #74 er flettet som [`b7d1795`](https://github.com/IBE160-2026/G40-lyamouri/commit/b7d17950ac7c14f6207fef8a340a4844fa48dcc6) (forfatter `Mounia-03` med noreply-adressen, som i tidligere flettinger). CI på `main` (kjøring [47304419296](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/47304419296) på `b7d1795`) er grønn med 1947 bestått. Lokal `main` er synkronisert på `b7d1795`.

Etter at den siste commiten var pushet, ble de 23 kommentarene på story-PR-ene postet (se oppføringen over). Spesifikasjonen er `done` og sprintstatusen settes til `done` i avslutnings-PR-en. Den lokale story-grenen er slettet med `git branch -d` (flettet); Brukeren godkjente deretter at den eksterne story-grenen slettes; den er slettet fra GitHub (`git push origin --delete`), commitene er bevart i `main`, og alle 103 unike permalenker i PR #74 og de 23 kommentarene er kontrollert på nytt med `gh api` etter slettingen (ingen feilet). De gamle grenene fra tidligere stories er urørt.

**Sesjonseksport og personvernkontroll (DR-5, NFR-4).** Brukeren kjørte `/export 4-3-2026-12-04.txt`; filen havnet i prosjektroten. Claude maskerte stien til prosjektet (`<prosjektmappe>`), den midlertidige mappen, brukernavnet (`<bruker>`), bruker-ID-en og økt-ID-en (10, 2 og 2 linjer; fragmenter av en sti som var brutt over to linjer ble funnet og maskert i en egen runde), og de tre eksempelstiene i reviewlagenes tekst (to Unix-stier og en Windows-sti med navnet «name» som mønstereksempel) ble gjort om til `<navn>`  fordi personvernstesten leser dem som stier. Resten av eksporten er uendret, så promptene er originale. Personvernstesten (`tests/test_traceability.py`) er grønn med den maskerte filen, den umaskerte kopien i prosjektroten er slettet, og den maskerte ligger i `.logs/mounia-03/sessions/4-3-2026-12-04.txt` (987 linjer). Eksporten dekker økta fram til eksporten, ikke avslutningen etterpå. Eksportene til story 1.1 til 4.2 er kontrollert mot kravet (finnes, nevnt i sesjonsloggen, skannet av testen) og ikke endret; ingen manglende eksport er konstruert. Hele suiten etter avslutningsendringene: 1947 bestått.

**Dokumentasjons-PR #75 og en rød CI-kjøring (4. desember 2026).** Avslutningen ble pushet på grenen `docs/avslutning-story-4-3` og [PR #75](https://github.com/IBE160-2026/G40-lyamouri/pull/75) ble åpnet etter brukerens godkjenning. Claude pushet én commit (`f705ecf`, om slettingen av den eksterne grenen) med en kjede som ikke stoppet på en feilet test: personvernstesten feilet lokalt fordi QA-loggens egen tekst nevnte to eksempelstier bokstavelig, og CI-kjøring [47306590469](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/47306590469) ble rød. Feilen er en AI-feil (en push uten å lese testresultatet). Teksten ble skrevet om (`ad82032`), hele suiten ga 1947 bestått lokalt, og CI-kjøring [47307203325](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/47307203325) på `ad82032` er grønn med 1947 bestått. Ingen kode er endret, og ingen rød kjøring ligger på `main`. Personvernstesten fanget altså en reell feil i en logg, som den skal.

## 2026-12-04 – Story 4.4: sluttkontroll før innlevering (DR-1, DR-2, DR-7, DR-8, DR-9, NFR-4, NFR-6, NFR-7, NFR-8, NFR-11, SM-2; D-2, D-3; UX-DR7)

**Hva som ble gjort.** Spesifikasjonen ([spec-4-4](../_bmad-output/implementation-artifacts/spec-4-4-check-the-final-commit-before-submission.md)) ble godkjent 4. desember 2026 med fire beslutninger (ordlyden «gyldige uker» beholdes, de 14 sesjonsloggene får et tillegg, tidsavbruddet bygges hvis det er trygt, Windows-kravet beholdes) og en endret rekkefølge (manuell runde før fletting, klonekontroll på flettet kode). En byggeagent laget tidsavbruddet, testene og målingene; BMAD Code Review ga 16 funn (se Review Triage Log i spesifikasjonen og kommentaren på [PR #76](https://github.com/IBE160-2026/G40-lyamouri/pull/76#issuecomment-7410222578)). PR #76 ble flettet som [`87cea5f`](https://github.com/IBE160-2026/G40-lyamouri/commit/87cea5ff7e8daeef6f48607ff1a18d4f76550543). Koden og README som sensoren sjekker ut, er den commiten; commitene etter den endrer bare `docs/`, `.logs/` og `_bmad-output/` (kontrollert med `git diff --stat` mot `87cea5f` før den siste flettingen).

**Commits.** Spesifikasjon [`b416967`](https://github.com/IBE160-2026/G40-lyamouri/commit/b4169670afe720fc306becbc4adcfe7000418955); bygg [`82df046`](https://github.com/IBE160-2026/G40-lyamouri/commit/82df046e810355abc7684acc48f3ebae759e2b48) (tidsavbrudd og sju tester) og [`95abb70`](https://github.com/IBE160-2026/G40-lyamouri/commit/95abb7080fd64cd721fb6f5a563d273370860414) (tillegg i 14 sesjonslogger); reviewrettinger [`29c517a`](https://github.com/IBE160-2026/G40-lyamouri/commit/29c517ad2dfd6de1de320a6497d22b5e003b0d58), [`4c47667`](https://github.com/IBE160-2026/G40-lyamouri/commit/4c4766710440f01fcea1c560e6870400bd8ecc33) og [`2e43716`](https://github.com/IBE160-2026/G40-lyamouri/commit/2e437166152a692d9d154065c23cada0376f1691); triage-logg [`be281c4`](https://github.com/IBE160-2026/G40-lyamouri/commit/be281c48b9238f63ce43d5b3840fa13dc858c6a6); README [`41fb16a`](https://github.com/IBE160-2026/G40-lyamouri/commit/41fb16a6bf02d43f9dcfe95bd83380815fd9081b).

### Testresultater (DR-2, DR-7)

| Kjøring | Resultat |
|---|---|
| Grunnlinje på `4cbc618` (byggeagenten, lokalt) | 1946 bestått og 1 hoppet over (`tests/test_compose.py`, fordi `docker` ikke lå i PATH). Exit-status ble ikke lest ved den første kjøringen, fordi utdataene gikk gjennom en pipe; oppsummeringen viste ingen feil. |
| Etter bygget (Claude, lokalt, exit-status lest) | 1953 bestått, 1 hoppet over, exit 0 |
| Etter reviewrettingene `2e43716` (Claude, lokalt) | 1954 bestått, 1 hoppet over, exit 0; `ruff check` og `ruff format --check` exit 0 (105 filer) |
| Personvernstestene etter `be281c4` og README-testene etter `41fb16a` | 2 og 25 bestått, exit 0 |
| CI på PR #76, `be281c4` ([47326022746](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/47326022746)) | 1955 bestått, ingen hoppet over; Windows-jobben ([47326023162](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/47326023162)) grønn |
| CI på PR #76, `41fb16a` ([47345510754](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/47345510754)) | 1955 bestått, `ruff check` og `ruff format --check` rene; Windows-jobben ([47345510783](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/47345510783)) grønn |
| CI på `main` etter flettingen, `87cea5f` ([47346424777](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/47346424777)) | grønn |
| Ny klone av `87cea5f`: `uv run pytest`, `ruff check`, `ruff format --check` | 1955 bestått, ingen hoppet over, exit 0; `ruff check` og `ruff format --check` exit 0; klonen uendret etterpå |

Åtte tester ble lagt til: tidsavbruddet (to, den ene mot en stille socket), `asset`-reserven, `ABOVE_RIGHT`, `ABOVE`, markørstiene mot `MARKER_RISE`, og to FR-3-konsekvenser. Commitmeldingen til `82df046` kan leses som ni; riktig antall er sju i den commiten (ett for tidsavbruddet, fire for hullene fra story 2.10, to for FR-3) og én til i `4c47667`.

**Tidsavbruddet (NFR-10, AD-12).** `connect_timeout` er 10 sekunder i `env.database_config`. Målt: en socket som tar imot tilkoblingen og ikke svarer ga `OperationalError` etter 10,0 s med verdien 10 (byggeagenten) og etter 2,0 s med verdien 1 (testen); uten opsjonen var tilkoblingen blokkert etter 8 s. Det begrenser selve tilkoblingen, ikke en spørring som stopper etterpå (utsatt, se «Begrensninger» under). Tallet 130 sekunder i den eldre oppføringen fra story 1.4 er ikke målt i denne storyen.

### Manuell runde (DR-9, NFR-6, NFR-7, NFR-11)

Kjørt av brukeren 4. desember 2026 på `be281c4` (koden er den samme som i `87cea5f`; README ble endret etterpå) og meldt i chat. Serveren kjørte fra grenen på maskinens private adresse (`runserver --insecure <PROGNOSE_LAN_HOST>:8000`), og `127.0.0.1` svarte ikke, som README beskriver. Ingen oppdateringer siden forrige test.

| Dato | System | Nettleser | Type | Størrelse eller enhet | Resultat |
|---|---|---|---|---|---|
| 4. des. 2026 | macOS 15.6.1 | Safari 18.6 | ekte nettleser | 1366 × 768 | **Bestått:** Tab går via skip-lenke, meny, søkefelt og produktkort med synlig fokusring |
| 4. des. 2026 | macOS 15.6.1 | Safari 18.6 | ekte nettleser | produkt 10012 | **Bestått (NFR-7):** trekant, firkanter og tegnforklaring vises riktig |
| 4. des. 2026 | macOS 15.6.1 | Safari 18.6 | ekte nettleser | produkt 10025 | **Bestått (NFR-7, FR-16):** trekantene ble hule da bryteren ble slått av, og grunnprognosen gikk fra 41,0 til 21,3 |
| 4. des. 2026 | macOS 15.6.1 | Safari 18.6 | responsiv visning, ikke enhet | 820 × 1180 og 1180 × 820 (iPad-størrelsene), 360 × 800 (Android-størrelsen), 320 × 800 | **Delvis:** innholdet er leselig; midlertidig sidelengs bevegelse er observert og siden går automatisk tilbake |
| 4. des. 2026 | macOS 15.6.1 | Safari 18.6 | responsiv visning, ikke enhet | 320 px, kontrollen | Bevegelsen skjer både i en ny fane uten historikk og etter navigasjon til 10012, og går automatisk tilbake. **Årsaken er ikke verifisert. Kontrollen på en annen nettside er ikke gjennomført**, så det er ikke vist om det er elastisk rulling i Safari |
| 4. des. 2026 | iOS 27.0.1 | Safari (versjon ikke kontrollert) | ekte enhet, iPhone 13, over lokalnettet | innlogging og oversikt, begge testbedrifter | **Bestått** |
| 4. des. 2026 | iOS 27.0.1 | Safari (versjon ikke kontrollert) | ekte enhet, iPhone 13 | produkt 10012, Testbedrift A | **Bestått:** diagrammet åpner ved nyeste uker og ruller i egen ramme uten at resten av siden beveger seg; bryteren og statusteksten fungerer; «Forklaring» er leselig uten zoom |

Ikke gjentatt, etter avtale: VoiceOver (de valgfrie kontrollene fra story 4.2 står som **uverifisert**) og Windows. En ekte iPad og en ekte Android-telefon er ikke brukt; de to størrelsene er bare sett i responsiv visning. Safari-versjonen på iPhone er ikke kontrollert.

### Målinger av byggeagenten (headless Chrome 120, ikke Safari)

Kjørt mot en midlertidig database (`prognose_measure`, slettet etterpå) med de to testbedriftene; utviklingsdatabasen ble ikke rørt. Chrome måtte startes i gammel headless-modus med `--no-sandbox`, fordi den nye krasjet i sandkassen.

| Mål | Resultat |
|---|---|
| Tab-rekkefølge på produktlisten (1366 px, Testbedrift A) | 39 Tab-stopp, så forlater fokus dokumentet: skip-lenke, Produktoversikt, Logg ut, Endre innstillinger, søk, 5 kort, 25 rader, `main`, to lenker i «Denne uken», så `BODY`. Shift+Tab fra toppen går til startlenken, så `main`, så radene nedenfra. |
| Etter en lagret innstilling | Fokus lander på `div.confirmation`. Shift+Tab går til `main` og så bakover gjennom produktradene fra bunnen: **den kjente begrensningen er bekreftet** (brukerens beslutning 2. desember 2026) |
| Bryteren for uvanlige uker (10012) | 40 Tab-trykk for å nå den; med skript er «Lagre» `display:none`; mellomrom veksler og laster siden på nytt med fokus på bekreftelsen |
| Sidelengs overflyt ved 320 og 390 px | **0 px** på alle sider (32 for Testbedrift A, 34 for B, og innloggingssiden). Safari er ikke målt. |
| Kontrast, rutenettet i diagrammet (WCAG 2.2 SC 1.4.11, krav 3:1) | **1,36:1 mot hvit og 1,25:1 mot prognosetonen: under kravet.** Rutenettet er støtte; verdiene står i tabellen under diagrammet |
| Kontrast, andre deler | grunnlinje og akse 3,75; linje for siste periode 3,75 (hvit) og 3,43 (tone); blekklinje, punkter og rombe 16,14; gul trekant 7,41 og 6,77; rød firkant 6,57; prognoselinje 5,68 og 5,19; kanten på prognosebåndet 4,46 |
| Kontrast, tekst (SC 1.4.3) | etiketter 6,97; ukeetiketter 5,68; enheter 16,14; bildetekster 14,75 (tone) og 12,68 (bånd) |
| To uvanlige uker ved siden av hverandre, 12 px mellom ukene | Ingen seed-produkt har det, så et syntetisk produkt ble lagt i den midlertidige databasen. Rammene overlapper med **8 px**; ved lik høyde overlapper formene 27,2 px² (16 % av én trekant). For paret 40 og 45 enheter er det omtrent 0,65 px mellom formene, men 2 px-streken på den hule trekanten når inn i den andre |
| Rullehint på diagrammet | Rammen gir ingen: ingen skygge, maske, gradient, kant eller tekst. Innholdet er 1506 px mot en ramme på 884, 746, 316 og 246 px ved 1366, 820, 390 og 320 px, og rammen åpner ved høyre kant (skjuler 41, 50, 79 og 84 % til venstre). Headless macOS viser bare overleggsrullefelt |

Ingenting av dette er endret i designet. Kontrasten og trekantene krever en designbeslutning (godkjent trekant på 20 px, brukerens beslutning 1. og 2. desember) og føres som begrensninger i README og statustabellen.

**NFR-8 (2 sekunder).** Målt med Djangos testklient mot den lokale databasen, fem målinger per side: oversikten og produktsidene rendres på 0,017 til 0,063 s (største enkeltmåling 0,063 s) og innstillingssiden på 0,004 til 0,006 s, for Testbedrift A (30 produkter) og B (32 produkter), hver med 104 uker. Spesifikasjonens 50 produkter er ikke målt, tiden i nettleseren er ikke målt, og oppdateringen etter en innstillingsendring er ikke målt separat.

### Ny klone av flettet kode, bare README (SM-2, D-3, DR-1)

Kjørt av Claude Code (ikke en person) 4. desember 2026 på macOS 15.6.1 (Apple M1) med uv 0.12.13 og Docker Desktop (Docker 29.9.3) etter flettingen, på `main` = [`87cea5f`](https://github.com/IBE160-2026/G40-lyamouri/commit/87cea5ff7e8daeef6f48607ff1a18d4f76550543). Klonen lå i en mappe med et annet navn enn `G40-lyamouri`, slik at Docker Compose ikke brukte utviklingsdatabasen og volumet; utviklingsdatabasen var stoppet mens testen kjørte, fordi begge bruker porten 15432. Imaget `postgres:18.7`, Python 3.13 og pakkene lå trolig allerede lokalt (`compose up` tok 3 s og `uv sync` under 1 s; det er ikke kontrollert separat). README-kommandoene ble kjørt i den rekkefølgen README gir; skriptet ligger utenfor repoet.

| Steg | Resultat | Tid (s) |
|---|---|---|
| `git clone` av `main` | HEAD `87cea5f`; 0 endrede filer rett etter utsjekkingen; 662 sporede filer | 2 |
| `docker compose up -d --wait` | exit 0, databasen klar | 3 |
| `uv sync --locked` | exit 0 | 0 |
| `uv run python src/manage.py migrate` | exit 0 | 3 |
| `uv run python src/manage.py load_seed` | exit 0 | 1 |
| `uv run python src/manage.py runserver --insecure` | første svar på `http://127.0.0.1:8000/` med HTTP 200, siden viser «Prognose» | 1 |
| Innlogging som `1001` / `testbedrift-a` med `curl` | `/produkter/` svarer HTTP 200, «Logg ut» finnes, 30 produkter | – |
| Totalt fra start til innlogget | | 11 |

SM-2 (høyst 15 minutter fra klonen når forhåndskravene er installert) er **oppfylt som måling med 11 sekunder**, og README-tiden (30 sekunder, målt i story 4.1 inkludert pauser mellom verktøykall) stemmer i størrelsesorden og er ikke endret. **Ikke målt:** installasjon av uv og Docker Desktop, nedlasting av PostgreSQL-imaget og Docker Desktops størrelse (sensorveiledningen gir 15 til 20 minutter på en ren maskin); en person som følger bare README (brukeren godtok 1. desember at Claudes klonetest teller for story 4.1). **SM-2 er derfor bekreftet bare av en KI-agent**, og det står i statustabellen. Windows: ikke gjort (D-3).

**Oppstart uten nett (SM-2, NFR-1).** Kjørt av **brukeren** 4. desember 2026 i Terminal-appen med et skript Claude skrev (det ligger utenfor repoet og er ikke committet), på klonen av `87cea5f` etter klonekontrollen over. Brukeren avsluttet Docker Desktop og slo av Wi-Fi selv, kjørte skriptet og slo Wi-Fi på igjen. Maskinen: macOS 15.6.1, uv 0.12.13, Docker 29.9.3. Skriptet tok først ned klonens container med `docker compose down` (containeren fjernes, volumet med dataene beholdes), startet Docker Desktop med `open -a Docker`, kjørte `docker compose up -d --wait` og `runserver --insecure`, og logget inn som `1001`.

| Steg | Resultat (meldt av brukeren) | Tid (s) |
|---|---|---|
| Nettprøve mot github.com | `000`, ingen forbindelse | – |
| Docker Desktop før start | avsluttet | – |
| Docker Desktop startet (`docker info` svarer) | ok | 6 |
| `docker compose up -d --wait` | exit 0 | 2 |
| `runserver --insecure`: første svar på `http://127.0.0.1:8000/` | HTTP 200 | 1 |
| Innlogget som `1001` / `testbedrift-a` | HTTP 200 på `/produkter/`, «Logg ut» finnes, 30 produkter | – |
| Totalt fra start til innlogget | | 10 |

Resultatet er **bestått** på macOS: Docker Desktop, databasen og appen starter uten nett fra en avsluttet Docker Desktop, på siste kode (`87cea5f`). Siden containeren var tatt ned og volumet beholdt, viser de 30 produktene og innloggingen også at dataene overlevde en omstart av databasen (FR-4, SM-5), men bare for seedingen; en innstilling endret i skjemaet er ikke prøvd på tvers av omstart. Ikke gjort: valget **System** i Docker Desktop, og alt på Windows (D-3). Klonen, containeren og volumet er slettet etterpå, og utviklingsdatabasen er startet igjen (2 bedrifter, 62 produkter).

### Historikkskanning (NFR-4, AC-4)

**Metode.** Et skript utenfor repoet gikk gjennom hver commit og hver blob som kan nås fra en ref (`git rev-list --all`, `--objects --all`), og kommitmeldingene, i kategoriene hemmeligheter (private nøkler, tokens, passordtilordninger, PBKDF2-hasher, lange base64- og heksverdier), personopplysninger (e-post, telefon, personnavn) og lokale stier (macOS, Windows, Linux, midlertidige mapper). Skriptet skriver bare antall, commit og filsti, aldri en treffverdi. Kjørt to ganger: av byggeagenten på `95abb70` (447 commits, 1814 blober) og av Claude på `87cea5f` (**455 commits, 1841 blober, 11 refs** inkludert alle eksterne grener og taggen `archive/story-1-1-project-skeleton`, hentet med `git fetch origin --prune --tags`). Ikke skannet: bildepiksler og komprimerte PDF-strømmer.

| Kategori | Resultat |
|---|---|
| Filer som aldri skulle vært committet (`.env`, `.secret_key`, `.DS_Store`, `node_modules`, virtuelle miljøer, byggemapper) | **0** |
| Hemmeligheter | **0 ekte funn.** De 9 treffene på private nøkler ligger alle i `tests/test_traceability.py` (fixturen til personvernstesten); de 5 PBKDF2-hashene er de dokumenterte testhashene i `data/seed/*.json` og `tests/seed_files.py`; passordtreffene (119) er variabelnavn og tilordninger i kode og tester (`src/web/views.py`, `src/web/forms.py`, `src/prognose/settings.py`, testfiler) og ikke verdier; de lange base64- og heksverdiene er kontrollsummer, commit- og handlings-id-er og testdata (ikke kontrollert enkeltvis) |
| Personopplysninger i filer | **0 reelle e-postadresser eller telefonnumre** (treffene er `git@github.com`, brukeren i `DATABASE_URL`, versjonsstrenger, dekoratorer og SVG-stier). Navnet til gruppemedlemmet står i README under «Medlemmer» og i en sesjonslogg som sitat: **tilsiktet**. |
| Lokale stier | **Ett ekte funn:** en tidligere versjon av `spec-4-1-set-up-and-try-prognose-from-the-readme.md` hadde en sti i den midlertidige mappen med hjemmemappenavnet, i tre versjoner (`9910011d`, `5b8ca3ab`, `3906311e`). Den ble fjernet i `c2d760a`, så `HEAD` er ren, men stien ligger i historikken. De andre stitreffene er testfixturer, GitHub-løperens hjemmemapper (`runneradmin`, `/home/runner`) og maskerte plassholdere. |
| Commit-metadata (kan ikke rettes uten å omskrive historikken) | **61 commits** (18. september til 16. november 2026) har forfatterens fulle navn med en e-postadresse fra den lokale maskinen (brukernavn pluss vertsnavn). **7 commits** har institusjonelle e-postadresser for to personer: seks (`d14b6e0`, `3029c71`, `f93187b`, `6976dc3`, `e340433`, `42cfae9`) som trolig kommer fra kursmalen (ikke verifisert), og én egen commit (`87d9abc`) gjort via GitHubs nettgrensesnitt. Nyere commits bruker GitHubs noreply-adresse. |

Skanningen skiller mellom mønstertreff og funn: «0 ekte funn» er min klassifisering (byggeagentens og min egen kontroll av filbanene), ikke et bevis for at ingen lang streng i et blob er en nøkkel. **Historikken er ikke omskrevet** (brukerens regel), og verdiene er ikke gjengitt her. Funnene er rapportert til brukeren.

### Docker Desktop (DR-1; utsatt punkt i spinen)

Vilkårene ble lest 4. desember 2026 på Dockers egen side «Docker Desktop license» (`docs.docker.com/subscription/desktop-license/`): gratis er små bedrifter (færre enn 250 ansatte og under 10 millioner dollar i årlig omsetning), personlig bruk, utdanning og ikke-kommersielle åpen kildekode-prosjekter. Prissiden `docker.com/pricing/` sier ikke noe om lisensen. Begge sidene mangler en oppdateringsdato, så «fortsatt gratis» gjelder datoen lesingen ble gjort. Prognose brukes i en utdanning og lokalt, så Docker Desktop er gratis for dette formålet.

### FR-3 (DR-8, D-2)

Byggeagenten kontrollerte hver av de sju testbare konsekvensene i PRD-ens FR-3, pluss innledningen (to bedrifter à 10 til 50 produkter), mot navngitte tester, og Claude kontrollerte at to av de nye testene finnes og består.

| # | Konsekvens | Bevis | Verifisert |
|---|---|---|---|
| 1 | Felter per produkt | `test_the_seed_files_have_the_documented_schema` | ja |
| 2 | Mest 104 uker; produkter med færre enn 3, 3 til 11 og 12 til 103 gyldige uker | `test_the_companies_have_the_documented_size_and_numbers`, `test_the_histories_cover_the_ranges_of_valid_weeks` | ja |
| 3 | Et produkt for hvert av de åtte mønstrene | `test_every_pattern_has_a_product_that_shows_it`, `test_every_warning_is_triggered_by_at_least_one_test_product`, `test_every_confidence_label_including_high_is_given_to_a_test_product`, og ny `test_the_products_named_for_two_patterns_get_those_results_from_the_core` | ja |
| 4 | Regeltestprodukter bygd fra §5.7-seriene | `test_the_rule_test_products_come_from_the_workbook`, `test_every_rule_test_product_has_its_series_stock_and_expected_results` og to tester i `test_reference_examples.py` | ja |
| 5 | Identiske data ved hver kjøring | `test_two_runs_write_identical_files`, `test_the_committed_files_equal_a_fresh_run` | ja |
| 6 | Skript og utdata på dokumenterte steder | `test_the_script_runs_as_the_readme_says`, og ny `test_the_script_and_its_output_are_in_the_places_that_the_readmes_document` | ja |
| 7 | Kundenummer og passord i README | `test_the_files_hold_hashes_that_accept_the_readme_passwords`, `test_the_logins_are_the_seed_companies` | ja |
| inn. | To bedrifter à 10 til 50 produkter | `test_the_companies_have_the_documented_size_and_numbers` (30 og 32 produkter) | ja |

Forbehold: testen definerer «en lang rekke utsolgte uker på slutten» som de siste 9 ukene; PRD-en gir ikke et tall. **Beslutning:** FR-3 settes til «bygd» ved innlevering, med dette forbeholdet i raden.

### Oppfølgingspunktene fra story 4.2 og 4.3 (AC-7)

| Punkt | Resultat |
|---|---|
| Tab og Shift+Tab | Målt (se over). Shift+Tab etter en lagring er en **kjent begrensning** (brukerens beslutning 2. desember 2026): fokus går bakover gjennom listen. Står i statustabellen og README. Brukeren meldte synlig fokusring på skip-lenken, menyen, søkefeltet og produktkortene i Safari 18.6 ved 1366 × 768 (4. desember) |
| Rullehint, rutenettets kontrast, nabotrekanter | Målt, **ikke endret**; begrensninger i README og statustabellen (UX-DR26, UX-DR27, NFR-7, NFR-11) |
| «gyldige uker» og «gyldige salgsuker» | Brukerens beslutning (2A): ordlyden beholdes. Byggeagenten listet stedene: «gyldige salgsuker» i `src/explanation/trust.py` (linje 104, 108, 194), «gyldige uker» i `trust.py` (98, 101, 148, 200, 206, 210), `explanation.py` (143) og `week.py` (39, 43, 45); ingen mal har noen av dem. Begrensning i README og statustabellen (FR-19, FR-26, UX-DR31) |
| Sidelengs bevegelse i Safari ved 320 px | Observert igjen; årsaken **ikke verifisert**; kontrollen på en annen nettside **ikke gjort** (se den manuelle runden). Utenfor kravet så lenge siden går tilbake av seg selv og Chrome måler 0 px overflyt |
| VoiceOver | **Uverifisert**, ikke gjentatt (brukerens beslutning 4. desember). NFR-11 krever lesbar kontrast, tastatur med synlig fokus, synlige etiketter, norsk språk og tekstalternativ for diagrammet, ikke skjermleser; det som er prøvd i story 4.2 står i README og statustabellen |
| FR-3 | «bygd» (se over) |
| De 15 sesjonsloggene som nevner eksporten som kode | 14 logger fikk et datert tillegg «Tillegg fra story 4.4» med permalenke (`95abb70`); loggen for story 2.11 nevner to eksporter, så det er 14 logger for 15 eksporter. Ingen eksisterende linje er endret (56 linjer lagt til, 0 fjernet). Alle 15 permalenker finnes lokalt og oppløses på GitHub (`gh api`) |
| Tidsavbrudd for databasetilkobling (NFR-10, AD-12) | Bygget og testet (se over). En spørring som stopper etter tilkoblingen er **ikke begrenset**: `statement_timeout` kan avbryte legitime spørringer og trenger en beslutning; begrensning i statustabellen |
| Testhullene fra story 2.10 | Lukket (fire tester) |
| Windows-minimumsversjoner | Brukerens beslutning: kravet beholdes; Windows-versjonene står som uverifisert |
| Windows-meldingene og Docker Desktop ikke startet | **Ikke gjenskapt** (ingen Windows x64-PC; Docker Desktop ble ikke avsluttet for denne sjekken) |
| `CompanySettings` skrevet på annen måte enn skjemaet (story 3.1, 8.1) | Story 8.1 er ikke bygd, så raden står som **kjent begrensning** i statustabellen (FR-20, AD-9, NFR-10) |
| Refleksjonsrapporten (del 2) og den overordnede sensorveiledningen | **Ikke tilgjengelige og ikke lest.** Ingenting er bygd eller antatt |
| Innleveringsfristen 8. desember kl. 23.59 | **Ikke kontrollert mot Canvas** (ingen tilgang); kommer fra brukerens melding og står slik i PRD-ens endringslogg, mens lærerens PRD-tilbakemelding sier 1. desember |
| Valgfritt: semantisk kildesjekk av research-rapportene; lærebok om (R,S)-policyen | **Utgår** (ikke gjort, valgfritt, ingen oppfølgingsstory), som `issues.md` sa ved story 4.4 |

### Skriptkontrollene på siste commit (DR-5, DR-7, SM-8)

Kjørt 4. desember 2026 mot `main` = `87cea5f` med `gh pr list --state merged` og `git log`: 75 flettede pull requests, 28 story- og fix-PR-er; alle flettecommitene ligger på `main`; alle story-PR-ene har en BMAD Code Review-kommentar **bortsett fra #56** (opprydningen i story 2.11, ikke en story-PR i seg selv); kommentarene med eksportlenke finnes på alle bortsett fra #8 og #22 (lenker eksporten i beskrivelsen, som dokumentert), #56 og #76 (eksporten legges til i dokumentasjons-PR-en). **13 commits** siden 20. november nevner ingen story i emnet (11 med `git log --since`, pluss `a20d31f` som er fra tidligere samme dag og `1f63d93` der ordet «story» står uten å være en storyreferanse); de er de samme 13 som i `docs/sporbarhet.md`, ingen nye er kommet til, og alle commitene i story 4.4 nevner «Story 4.4».

### Egne feil og avvik i story 4.4 (AG-6, DR-9)

| Avvik | Oppdaget av | Retting |
|---|---|---|
| Steg 1 i `bmad-code-review` stopper for en bekreftelse av omfanget; Claude holdt ikke sjekkpunktet fordi oppdraget ba om selvstendig kjøring | Claude | Ført i Review Triage Log og PR-kommentaren |
| Reviewagentene var av typen Explore (uten skriveverktøy), og at de ikke endret noe ble kontrollert med HEAD, `git status --porcelain`, hashen av `git diff HEAD` og stash-listen, ikke med en kontrollsum av hele treet (ignorerte filer er ikke dekket) | Claude | Ført i PR-en; svakere enn i story 4.3 |
| Byggeagenten skrev en kommentar og en testdokstreng med påstander som ikke var målt (130 sekunder, at PostgreSQL avviser under oppstart, atferd ved en pauset database) | BMAD Code Review (Blind Hunter, Edge Case Hunter, Acceptance Auditor) | `4c47667`: kommentaren sier bare det som er målt, og en test viser at driveren gir opp |
| Byggeagentens første `pytest`-kjøring ga ikke en lest exit-status (utdataene gikk gjennom en pipe) | Byggeagenten selv | Claude kjørte suiten på nytt med exit-status lest (1953 bestått, exit 0) |
| NFR-8-målingen ga først HTTP 400 på alle sider, fordi testklienten brukte vertsnavnet `testserver`, som Prognose med rette avviser (først en feil filsti, så feil URL og felt) | Claude | Rettet til `127.0.0.1` og de riktige adressene før tallene ble brukt; ingen tall fra de første kjøringene er ført |
| En kommando for å sammenligne to skanninger skrev «identiske» selv om begge JSON-ene ikke kunne leses (avbrutt pipe) | Claude | Påstanden ble trukket tilbake i samme melding og er ikke brukt; de to skanningene er sammenlignet på kategoriene og antallene, som stemmer |
| Commitmeldingen til `82df046` kan leses som ni tester | BMAD Code Review (Edge Case Hunter) | Ikke omskrevet (historikk); riktig antall står her |
| Tillegget i de 14 sesjonsloggene bruker overskriften «Tillegg fra story 4.4» uten «2026-12-04 —» foran, slik de fem fra story 4.3 har | Byggeagenten | Beholdt (instruksen ba om akkurat den overskriften); to formater i loggene |

### Begrensninger og det som er uverifisert ved innlevering

| Punkt | Status | Krav |
|---|---|---|
| Windows x64 med Docker Desktop, oppstart uten nett på Windows, Windows-meldingene i README | Ikke testet (D-3); CI kjører bare oppsettet uten Docker på Windows Server | SM-2, D-3 |
| SM-2 med en person som følger bare README | Ikke gjort; bekreftet bare av en KI-agent | SM-2 |
| Installasjon av uv og Docker Desktop, nedlasting av imaget | Ikke målt | SM-2 |
| VoiceOver (metodestatus, hele feilmeldingen, varsellisten som liste, leserekkefølge, av-tilstand på bryteren, iPhone) | Uverifisert | NFR-11 |
| Safari-versjonen på iPhone 13 | Ikke kontrollert | DR-9 |
| Ekte iPad og ekte Android-telefon; Chrome, Edge og Firefox som ekte nettlesere | Ikke brukt | NFR-6 |
| Sidelengs bevegelse i Safari ved 320 px | Årsaken ikke verifisert; kontrollen på en annen nettside ikke gjort | NFR-6 |
| Shift+Tab etter en lagring | Kjent begrensning (beslutning) | SC 2.4.3, UX-DR7 |
| Rutenettets kontrast (1,36:1), nabotrekantene (8 px), ingen rullehint | Kjent, ikke endret | SC 1.4.11, UX-DR26, UX-DR27 |
| «gyldige uker» og «gyldige salgsuker» | Kjent, beholdt | FR-19, FR-26, UX-DR31 |
| En spørring som stopper etter at tilkoblingen er opprettet | Ingen tidsgrense | NFR-10 |
| En innstilling skrevet utenfor skjemaet og `load_seed` | Kan gi 500 | FR-20, AD-9 |
| 50 produkter à 104 uker (NFR-8) og tid i nettleseren | Ikke målt | NFR-8 |
| Frist 8. desember mot Canvas; overordnet veiledning og veiledningen for del 2 | Ikke kontrollert og ikke lest | – |
| Historikken: 61 commits med navn og lokal e-postadresse, 7 med institusjonelle adresser, én sti i tre eldre versjoner | Rapportert, ikke rettet | NFR-4 |

### Samlet krav- og avvikskontroll før dokumentasjons-PR (4. desember 2026)

**Akseptkriteriene (story 4.4, `epics.md` og spesifikasjonen).**

| Akseptkriterium | Status | Grunnlag |
|---|---|---|
| Siste commit: `pytest`, `ruff check` og `ruff format --check` lokalt og i CI (DR-2, DR-7) | **Oppfylt** | 1955 bestått i CI på PR #76 (`41fb16a`), på `main` (`87cea5f`) og i en ny klone, ingen hoppet over; ruff-kontrollene exit 0 |
| Manuell sjekkliste for NFR-6, NFR-7, NFR-8, NFR-11 og SM-2 med oppstart uten nett, hvert resultat med dato, system, nettleser og utfall; NFR-6 på ekte iPhone 13 over lokalnettet og i responsiv visning ved 320 px og iPad- og Android-størrelsene, ført hver for seg (DR-9) | **Delvis oppfylt** | NFR-6: bestått på iPhone 13 og ved fire størrelser i Safari, men den midlertidige sidelengs bevegelsen ved 320 px er ikke forklart. NFR-7: bestått (Safari, 10012 og 10025). NFR-8: målt på serveren. NFR-11: tastatur, kontrast og tekstalternativ målt eller kontrollert; **VoiceOver uverifisert**. SM-2 uten nett: bestått på macOS. Ekte iPad og Android er ikke brukt |
| Ny klone, bare README: innlogget innen 15 minutter, oppstart uten nett etter installasjon, oppsettstiden i README stemmer (SM-2, D-3) | **Delvis oppfylt** | macOS: 11 s og 10 s uten nett, begge med exit 0. **Windows ikke testet (D-3). SM-2 er bekreftet bare av en KI-agent; en person som følger bare README er ikke gjort; installasjonen av uv og Docker Desktop er ikke målt** |
| Hele historikken skannet for hemmeligheter, personopplysninger og lokale stier; resultatet i QA-loggen (NFR-4) | **Oppfylt** | 455 commits, 1841 blober; ingen hemmeligheter eller forbudte filer; commit-metadata og én gammel sti rapportert, ikke rettet |
| Docker Desktops vilkår sjekket på nytt | **Oppfylt** | Lest 4. desember 2026 på Dockers egen side; gratis for personlig bruk og utdanning |
| Statustabell og README: status ved innlevering for hver FR, hver Should-FR som ikke er bygd med grunn begge steder, hver epic som ikke er bygd markert; KI-loggen har minst ett tilfelle per implementert epic (DR-1, DR-5, DR-8, D-2) | **Oppfylt** | 38 rader: 23 bygd, 1 delvis bygd (FR-2), 14 ikke bygd, hver avvikende med en grunn; epic 5 til 8 markert; KI-loggen har 65 tilfeller med minst fem per epic 1 til 4 (tilfelle 65 er nytt) |

**Oppfølgingspunktene og de andre kravene fra oppdraget.** Hvert punkt fra story 4.2 og 4.3 er lukket eller ført som begrensning med kravreferanse (tabellen over). `issues.md`: 68 åpne punkter gjennomgått, 19 lukket med bevis, 49 åpne med datert merknad, eier og kravreferanse, og to nye punkter fra denne storyen; `deferred-work.md` er oppdatert. De to SM-10-vurderingene og resultatene er beholdt uendret, og ingen fullført manuell test er gjentatt.

**BMAD og læreren.** Spesifikasjonen ble godkjent før bygging; bygget ble committet først (`82df046`, `95abb70`) og hver retting har egen commit (`29c517a`, `4c47667`, `2e43716`, tre ulike rotårsaker); reviewen er kjørt av fire skrivebeskyttede lag, og alle 16 funn har dom og begrunnelse. Permalenker med full commit-hash er brukt i PR-beskrivelsen og kommentaren. Push, PR og fletting ble godkjent hver for seg. **Avvik fra BMAD:** `bmad-build` ble ikke startet som skill (byggingen fulgte spesifikasjonen for hånd gjennom en underagent), og sjekkpunktet i steg 1 av `bmad-code-review` ble ikke holdt (se «Egne feil og avvik»).

**Sensorveiledningen del 1.** Kriterium 1 (prosess og KI-styring): sporbarhetsindeksen har rad for hver story, KI-loggen 65 tilfeller, hver story-PR en BMAD-kommentar bortsett fra opprydningen #56. Kriterium 3: 1955 tester og dokumentert review. Kriterium 6: README er kjørt fra en ny klone på 11 s, men en person har ikke fulgt den, og Windows er ikke prøvd. Kriterium 7: rota har bare README, `CLAUDE.md` og konfigurasjonsfiler, ingen byggeartefakter eller `.env` er sporet, største sporede fil er 1,1 MB (en hjelpefil i `.claude/skills/impeccable`). Varseltegnene i veiledningen (én stor commit, README som ikke virker, committede nøkler, feilende tester) er ikke funnet. **Ikke lest:** den overordnede sensorveiledningen og veiledningen for del 2 (refleksjonsrapporten, 30 % av karakteren); ingenting er antatt.

**Utsatt eller ikke gjort, med begrunnelse og oppfølging.**

| Punkt | Begrunnelse | Oppfølging |
|---|---|---|
| Windows x64 med Docker Desktop, oppstart uten nett på Windows | Ingen Windows x64-PC (D-3); kravet er uendret etter brukerens beslutning | Statustabell, README og `issues.md` |
| SM-2 med en person; total oppsettstid med installasjon | Ingen ren maskin og ingen testperson | Statustabell og README |
| VoiceOver | Brukerens beslutning 4. desember: ikke gjentatt | Uverifisert i statustabell og README (NFR-11) |
| Årsaken til den sidelengs bevegelsen i Safari | Kontrollen på en annen nettside er ikke gjort | `issues.md` (NFR-6) |
| Rutenettets kontrast, nabotrekantene, rullehint, Shift+Tab, ordlyden | Krever designbeslutninger eller er brukerens valg | Statustabell, README og `issues.md` |
| Spørringer uten tidsgrense etter tilkoblingen | `statement_timeout` kan avbryte legitime spørringer | `issues.md` (NFR-10) |
| Frist mot Canvas; overordnet veiledning og veiledningen for del 2 | Ikke tilgjengelig for Claude | `issues.md`; brukeren må hente veiledningen |
| Historikken: navn og lokal e-postadresse i 61 commits, institusjonelle adresser i 7 og en gammel sti | Historikk skrives ikke om (brukerens regel) | Rapportert; brukerens egen kontroll av GitHub-innstillingen (`issues.md`) |
| Lenkene i PR #76, kommentaren og indeksen etter grensletting | Grenen slettes først etter godkjenning | Kontrolleres før og etter slettingen |

### Sesjonseksport og personvernkontroll (DR-5, NFR-4)

Brukeren kjørte `/export 4-4-2026-12-04.txt`; filen havnet i prosjektroten. Claude telte treffene før maskeringen uten å skrive ut verdiene: tre stier til den midlertidige mappen (to av dem brutt over to linjer), én sti til prosjektmappen med brukernavnet og én privat IPv4-adresse fra telefontesten; ingen e-postadresser utenom `git@github.com`, ingen UUID-er, ingen agent-ID-er og ingen Windows-stier. De ble maskert som `<midlertidig-mappe>`, `<prosjektmappe>` og `<privat-adresse>` (5 treff; de brutte stiene er slått sammen, så filen har 2 381 linjer). Resten av eksporten er uendret, så promptene er originale. Den maskerte filen er skannet på nytt etter kontonavnet, hjemmemapper, kontoens ID i stier, midlertidige stier, private IP-adresser, e-postadresser, UUID-fragmenter og utdatafiler (null treff), den umaskerte kopien i prosjektroten er slettet, og den maskerte ligger i `.logs/mounia-03/sessions/4-4-2026-12-04.txt`. Eksporten dekker økta fram til eksporten, ikke dokumentasjons-PR-en, flettingen og oppryddingen etterpå. Eksportene til story 1.1 til 4.3 er ikke endret.

## 2026-12-05 – Tillegg til story 4.4 og til dokumentasjonen: presisering, permalenker, historikkskanning og tallene (Forbedring 1; DR-5, DR-9, NFR-4)

Dette er et datert tillegg til oppføringen for story 4.4 over. Ingen eldre tekst er endret. Tillegget er laget i Forbedring 1 ([spesifikasjonen](../_bmad-output/implementation-artifacts/spec-improvement-1-documentation-and-traceability.md)) etter den uavhengige kvalitetsgjennomgangen 5. desember 2026 av `main` (`37df4ad`). Hvert resultat står som verifisert, delvis oppfylt, uverifisert eller utsatt, og med kilde.

### Presisering av oppdraget til story 4.4 og av årsaken til avviket

**Sitatene er verifisert mot eksporten (linjeskift og punktmarkører er normalisert); presiseringen er brukerens instruksjon 5. desember 2026.** Eksporten er [`4-4-2026-12-04.txt`](../.logs/mounia-03/sessions/4-4-2026-12-04.txt). Tabellen «Egne feil og avvik i story 4.4» over begrunner at sjekkpunktet i steg 1 av `bmad-code-review` ikke ble holdt med at «oppdraget ba om selvstendig kjøring». Det er Claudes tolkning, ikke noe oppdraget sa. Oppdraget krevde «alle obligatoriske BMAD-steg med full sporbarhet» (linje 39–40) og «faktisk BMAD Code Review med skrivebeskyttede reviewagenter» (linje 45–47), og «Arbeid selvstendig» (linje 79) var ikke tillatelse til å hoppe over steg. Den motsatte lesingen: linje 79–81 («Unngå unødvendige kontroller, gjentakelser, dobbeltarbeid og tokenbruk») handler om unødvendige kontroller og gjentakelser, mens linje 82–84 sier at storyen ikke skal erklæres ferdig før alle obligatoriske krav er verifisert. Linjene 8–9, 58, 79–84 og 293–299 er sitert i [`bmad-gjennomforing.md`](bmad-gjennomforing.md#story-44-hva-oppdraget-sa-og-hva-som-er-claudes-tolkning). Det samme gjelder at `bmad-build` ikke ble startet som skill: byggingen gikk til en byggeagent, som oppdraget ba om (linje 40), men skillen ble ikke lastet. Tilfelle 65 i [KI-styringsloggen](ki-styringslogg.md) har samme tillegg.

### Permalenkekontrollen i story 4.4

**Uverifisert i repoet.** Kontrollen ble gjort 4. desember 2026, og resultatet ble gitt i sluttrapporten i chatten: 40 unike permalenker ble kontrollert før og etter slettingen av grenen, null feil, identisk resultat før og etter, og lenkene har full commit-hash. Kilden er sluttrapporten, som ikke er lagret i repoet, og eksporten av story 4.4 slutter før kontrollen (den slutter med forberedelsen til eksporten, før dokumentasjons-PR-en). Kontrollen er ikke gjentatt i Forbedring 1. Ingen lenke eller hash er gjengitt her.

### Historikkskanning: metode og antall (utfyller «Historikkskanning» over)

**Utført 5. desember 2026 av hovedøkta i Forbedring 1, med et skript utenfor repoet, og senere gjentatt av byggeagenten med samme resultat; bare antall.** 461 revisjoner og 1 tagg ble skannet med et mønster for passord i en URL, over alle skjemaer. Resultat: 7 unike treff, alle oppdiktede eksempler (plassholdere for bruker og vert) i `tests/test_settings.py`, to spesifikasjoner, `prognose/tests.py` (på en eldre gren) og to eksporter fra story 1.1. Ingen er en ekte tilkoblingsadresse. De andre mønstrene (nøkler, tokens, `.env` og `.secret_key`) ble skannet tidligere over alle revisjoner uten funn (se «Historikkskanning (NFR-4, AC-4)» over). Ingen treffverdi er gjengitt.

**Metoden.** Alle revisjoner fra `git rev-list --all` (461 revisjoner og 1 tagg). For hver revisjon ble `git grep -I -h -o -E` kjørt med mønsteret `[A-Za-z][A-Za-z0-9+.-]*://[^/[:space:]:@"']+:[^/[:space:]@"']+@`, det vil si hvilket som helst skjema, en bruker, et kolon, et passord og en krøllalfa. Teksten som traff, ble samlet og klassifisert ved å maskere passordet og lese bruker, vert og linjen rundt, aldri ved å skrive ut passordet. Skanningen ble gjort av hovedøkta 5. desember 2026 med et skript utenfor repoet, og den samme kommandolinjen kan gjentas av hvem som helst.

**Resultatet.** 7 unike treff. Alle er oppdiktede eksempler med brukernavnene `u` eller `min%40bruker` og verten `h` (eller ordet «password» som passord); ingen er en ekte tilkoblingsadresse. Filene som har dem (ingen verdier): tre på `main` (`tests/test_settings.py`, spesifikasjonen til story 1.1 «start-prognose-locally-from-a-fresh-clone» og eksporten `sessions/1-1-2026-11-21.txt`) og tre som bare finnes i eldre revisjoner (den eldre spesifikasjonen «project-skeleton-running-locally-and-on-vercel», `prognose/tests.py` og eksporten `sessions/1-1-2026-11-20.txt`). Byggeagenten gjentok skanningen med kommandolinjen over 5. desember 2026 og fikk samme tall: 461 revisjoner (`main` og de andre grenene og taggen, uten commitene som er lagt til på dokumentasjonsgrenen etterpå) og 7 unike treff.

**Antall revisjoner.** `main` har 453 commits, og alle refs har 461 (8 på andre grener eller taggen). De 455 commitene i skanningen 4. desember («Historikkskanning (NFR-4, AC-4)» over) er ikke avstemt mot 453 eller 461, fordi den oppføringen ikke sier hvilken ref og hvilken commit som ble talt.

### Commits med en lokal e-postadresse: 53, 61 og 7

**Verifisert 5. desember 2026, bare antall** (talt med `git log` på forfatteradressen, sortert etter domene; ingen adresse er skrevet ut). 53 commits på `main` og 61 på alle refs (alle grener og taggen) har forfatterens navn med en e-postadresse fra den lokale maskinen. Tallet 61 i «Historikkskanning» over gjelder derfor alle refs, og på `main` er det 53. 7 commits har institusjonelle adresser; det er en egen kategori og er ikke regnet med i 53 eller 61. Historikken er ikke omskrevet (NFR-4; brukerens regel).

**Metoden.** `git log <ref> --format=%ae` for `main` og for `--all`. Hver adresse ble sortert i tre kategorier etter domenet: GitHub noreply, institusjonell og den lokale maskinen. Kategoriene ble talt, og adressene ble aldri skrevet ut.

| Ref | Commits | GitHub noreply | Lokal maskin | Institusjonell |
|---|---|---|---|---|
| `main` | 453 | 393 | 53 | 7 |
| alle refs | 461 | 393 | 61 | 7 |

Byggeagenten talte på nytt 5. desember 2026, og hovedøkta kontrollerte tallene, med kommandoer som bare skriver tall. `main` ga de samme tallene som tabellen. For `--all` ga `git log --all` nå 468 commits (400 GitHub noreply, 61 lokal maskin, 7 institusjonell), fordi dokumentasjonsgrenen for Forbedring 1 har 7 commits som `main` ikke har, alle med GitHub noreply. Uten dem er det 461 = 393 + 61 + 7, som i tabellen; de 8 commitene på andre grener og taggen er de 8 lokale som skiller 53 fra 61.

### Antall tester: CI og lokalt

**Verifisert** mot «Testresultater (DR-2, DR-7)» over. 1955 bestått er tallet fra CI og fra en ny klone, der `docker` finnes og `tests/test_compose.py` kjører. Lokalt, uten `docker` i PATH, hoppes den testen over: 1954 bestått og 1 hoppet over, exit 0. Begge tallene er riktige for hvert sitt miljø, og det er samme suite.

### Fordelingen av commits over tid

**Verifisert 5. desember 2026** (`git log` på `main` ved `37df4ad`, 453 commits, talt etter ISO-uke på forfatterdatoen).

| ISO-uke | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 | 46 | 47 | 48 | 49 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Commits | 1 | 1 | 0 | 0 | 2 | 3 | 0 | 6 | 22 | 9 | 111 | 144 | 154 |

Det som allerede er dokumentert, står i oppføringen om sensorveiledningen (`qa-logg.md:2092`): 299 commits på 25 dager fra 7. september til 29. november, 262 av dem (88 %) fra 15. november, etter planleggingen, og at fordelingen er ujevn uten å være «alt rett før fristen». Gruppen har ett medlem (se under). Hvorfor uke 39, 40 og 43 ikke har noen commits, er **ikke dokumentert**: [arbeidsloggen](arbeidslogg.md) starter 13. oktober 2026 og har ingen oppføringer mellom 14. og 31. oktober, men sier ikke hvorfor. Ingen forklaring er lagt til.

### Planleggingsfasen: promptene

**Delvis oppfylt.** Eksportene av øktene dekker bare story 1.1 til 4.4. For planleggingsfasen finnes sesjonsloggene 985 til 990 og 993 til 999, 11 `.memlog.md`-filer (brainstorming 1, brief 1, PRD 1, research 4, UX 2 og arkitektur 2, hvorav én UX og én arkitektur i arkivet; talt med `git ls-files` 5. desember 2026) og arkivet i `_bmad-output/planning-artifacts/archive/`; ordlyden i promptene derfra er ikke lagret, og ingen promptekst er rekonstruert. Se [`bmad-gjennomforing.md`](bmad-gjennomforing.md#planleggingsfasen-hva-som-finnes-og-hva-som-ikke-finnes).

### Gruppens størrelse

Gruppen har ett medlem. Læreren skrev i tilbakemeldingen på briefen (linje 16) at avgrensningen «gjør et vanskelig forslag mulig å gjennomføre for én person». Det er lærerens vurdering av avgrensningen, ikke en godkjenning av gruppens sammensetning.

### BMAD per story

[`bmad-gjennomforing.md`](bmad-gjennomforing.md) viser for hver story om `bmad-build` og `bmad-code-review` ble startet som skills, hvem som bygde, om steg 1 ble holdt og hvordan reviewagentene ble kontrollert, med linje i en eksport eller en logg eller UNCERTAIN. PR #54 og #58 (kommentarene som kom etter flettingen) er beholdt som dokumenterte historiske avvik.

## 2026-12-05 – Forbedring 1: kvalitetsgjennomgang, bygging, review, PR #78, fletting, lenkekontroll og eksport (DR-5, DR-7, DR-9, NFR-4)

**Utgangspunkt.** `main` på `37df4ad`, ren og synkronisert, 1955 bestått i CI (kjøring 47354296188). Kvalitetsgjennomgangen av `main` ble gjort skrivebeskyttet i chatten med fem lesende underagenter (prosess og KI-styring, funksjon og prognosefaglighet, design og tilgjengelighet, kode, sikkerhet og repo, README og åpne punkter). Rapporten ligger bare i økteksporten, ikke som egen fil. Hovedøkta kontrollerte nøkkelpåstandene selv: 51 åpne og 214 lukkede punkter i `issues.md`, 453 commits på `main`, fordelingen av forfatteradresser (53, 61 og 7) og passord-i-URL-skanningen. Funnene var P1 og lavere, ingen P0.

**Test og lint, med exit-status lest.** Lokalt etter hver byggecommit og hver reviewretting (antallet kjøringer er ikke telt): `uv run pytest` exit 0 med 1954 bestått og 1 hoppet over (`tests/test_compose.py`, fordi `docker` ikke ligger i PATH), `uv run ruff check` og `uv run ruff format --check` exit 0, og personvernskanning av tilføyd tekst uten treff. CI på PR #78 (kjøring 47534429573, `2dba362`): 1955 bestått, Ruff grønn, 105 filer formatert; Windows-jobben (47534429533) grønn. CI på `main` etter flettingen (kjøring 47535467113, `14e4d38`): 1955 bestått, Ruff grønn, 105 filer formatert.

**BMAD Code Review ([kommentar på PR #78](https://github.com/IBE160-2026/G40-lyamouri/pull/78#issuecomment-7440162962)).** `bmad-code-review` startet som skill, steg 1 holdt og bekreftet av brukeren. Fire skrivebeskyttede Explore-lag; kontrollsummen av hele treet (`git ls-files -co --exclude-standard` med SHA-256) var identisk før og etter. 35 rå funn, 29 rader i triageloggen i [spesifikasjonen](../_bmad-output/implementation-artifacts/spec-improvement-1-documentation-and-traceability.md), 4 patchgrupper (hver egen commit), 3 utsatte funn i `deferred-work.md` og resten avvist med begrunnelse. G4 (endringslogg-radene) ble kontrollert etter bygging: seks rader, riktig antall celler, hele hasher på grenen, ingen plassholder; én utdatert setning i briefens §12 ble rettet. Det er feilene i KI-generert tekst som reviewen fant (tilfelle 66 i [KI-styringsloggen](ki-styringslogg.md)).

**Permalenkekontroll (DR-5).** Alle unike permalenker i beskrivelsen og BMAD Review-kommentaren på PR #78 ble kontrollert med `gh api` før og etter at grenen `docs/forbedring-1-dokumentasjon-og-sporbarhet` ble slettet lokalt og på GitHub (brukeren godkjente slettingen): 14 unike lenker (13 commit-lenker og 1 blob-lenke), alle med full commit-hash, 0 feil før og 0 feil etter, samme resultat per lenke. Metoden er et lite skript utenfor repoet som henter lenkene fra PR-en og slår dem opp mot commit- og innholds-API-et. Lenkekontrollen av dokumentasjons-PR-en ligger som kommentar på den PR-en, ikke i en ny commit. De gamle grenene fra tidligere stories er ikke slettet.

**Sesjonseksport og personvernkontroll (DR-5, NFR-4).** Brukeren kjørte `/export forbedring-1-2026-12-05.txt`; filen havnet i prosjektroten. Claude telte treffene før maskeringen uten å skrive ut verdiene: 22 stier til prosjektmappa med brukernavnet, 4 som allerede var plassholdere, tre eksempelsegmenter (som `/Users/<navn>`), én privat IPv4-adresse fra README-eksemplet, én omtale av en nøkkelblokk-overskrift i en reviewrapport, og to e-postadresser fra tillatte domener (`git@github.com` og `noreply@anthropic.com`); ingen midlertidige mapper, UUID-er eller agent-ID-er. De ble maskert som `<prosjektmappe>`, `<navn>`, `<privat-adresse>` og `<nøkkelblokk-overskrift>`. Den maskerte filen er skannet på nytt etter brukernavn, hjemmemapper, `/home`, Windows-stier, midlertidige stier, UUID-er, agent-ID-er, private IP-adresser, nøkkelmønstre og e-postadresser (null treff), personvern- og README-testene er grønne (57 bestått), den umaskerte kopien er slettet, og den maskerte ligger i `.logs/mounia-03/sessions/forbedring-1-2026-12-05.txt` (5 183 linjer). Eksporten dekker økta fram til flettingen og grenoppryddingen, ikke avslutningen etterpå.

**Verifisert, delvis oppfylt, uverifisert, utsatt.** Verifisert: tallene og lenkene over, testene og CI. Delvis oppfylt: manuelle kontroller (21 punkter samlet i `issues.md`, ingen gjort i denne fasen). Uverifisert: fristen 15. desember er brukerens opplysning og ikke kontrollert mot Canvas av KI; SM-2 med en uavhengig person; Windows; VoiceOver på iPhone. Utsatt: rullehint, `statement_timeout`, numeriske fasittester, NFR-8 med 50 produkter, tester av lenkene i de nye dokumentene og de andre punktene i `deferred-work.md` og `issues.md`.

## 2026-12-06 – Forbedring 2, G4: NFR-8 avstemt, måleskript, lenkekontroll og rettede utsagn (NFR-8, NFR-10, DR-5, DR-9)

**Hva gruppen gjør.** G4 i spesifikasjonen for Forbedring 2 samler dokumentene med bygget fra G1 til G3 og legger til et måleskript og to tester. Teksten i eldre oppføringer er ikke endret; utsagnene som ikke lenger stemmer, er rettet her som et dagsdatert tillegg, og de korte merknadene i README og statustabellen peker hit.

### NFR-8: de tre postene avstemt

Postene sa ulikt fordi de målte ulikt. Hver måling står her med det den faktisk er, og de skal leses hver for seg.

| Måling | Dato og kilde | Hva den måler | Resultat |
|---|---|---|---|
| Serveren, Djangos testklient, 50 produkter à 104 uker | 27. november 2026, [story 2.8](#2026-11-27--produktlisten-innstillingslinjen-og-2-sekundersmålet-i-hodeløs-chrome-story-28-fr-24-nfr-6-nfr-8-ux-dr7-ux-dr15-til-ux-dr18), Claudes egen måling på pytests testdatabase | Server og laster, 12 forespørsler til oversikten og til en produktside | Median 26 ms for begge, høyest 48 ms, 6 spørringer |
| Serveren over HTTP mot utviklingsserveren, samme 50 produkter, egen database `prognose_nfr8` (slettet etterpå) | 27. november 2026, samme oppføring, Claudes egen måling | Server og laster, 8 forespørsler til hver side | Oversikten 32 til 43 ms, en produktside 32 til 34 ms |
| Safari på Mac, samme 50 produkter à 104 uker, isolert testdatabase | 27. november 2026, samme oppføring, meldt av brukeren i chatten | Tid i nettleseren; hvilken måling i Safari tallet kommer fra, er ikke oppgitt | 123 ms for `/produkter/` og 142 ms totalt |
| Serveren, Djangos testklient, Testbedrift A (30 produkter) og B (32 produkter) à 104 uker, siste commit | 4. desember 2026, [story 4.4](#2026-12-04--story-44-sluttkontroll-før-innlevering-dr-1-dr-2-dr-7-dr-8-dr-9-nfr-4-nfr-6-nfr-7-nfr-8-nfr-11-sm-2-d-2-d-3-ux-dr7), fem målinger per side | Server og laster mot utviklingsdatabasen, bare lesing | 17 til 63 ms for oversikten og produktsidene, 4 til 6 ms for innstillingssiden |

**Hva som er sant samtidig.** Oppføringen for story 4.4 sier at «50 produkter er ikke målt» og at «50 produkter à 104 uker (NFR-8) og tid i nettleseren» står som «Ikke målt». Det gjelder siste commit: der er bare de to testbedriftene (30 og 32 produkter) målt. 50 produkter à 104 uker er målt 27. november, på serveren og i Safari (se tabellen), men ikke på siste commit. Begge utsagnene stemmer for hver sin commit. Tabellens tall er ikke slått sammen til ett tall.

**Ikke målt, og står uendret som ikke målt.**
- Tiden i nettleseren på siste commit, og Safari-målingen av 50 produkter etter Forbedring 2 (den hører til den manuelle runden som brukeren gjør).
- Andre nettlesere, Windows og en ekte telefon.
- Lagring av innstillinger og omlasting av siden i nettleseren. Serveren er ikke målt for dette før måleskriptet under er kjørt.
- En kald oppstart av serveren og flere samtidige brukere.

**Måleskriptet.** [`data/measure_nfr8.py`](../data/measure_nfr8.py) gjør 27. novembers måling gjentakbar. Det bygger én bedrift med 50 produkter à 104 uker fra heltallsregning (alltid de samme dataene) i en egen database, og skriver ut median, minste og største tid for Djangos testklient for oversikten, en produktside og en lagring av innstillinger med omlasting av siden den sender videre til, med antallet spørringer. Det nekter å kjøre når `DATABASE_URL` peker på standarddatabasen, eller på en database med et navn som ikke begynner med `prognose_nfr8`, og kontrollerer navnet en gang til rett før det sletter noe. Utviklingsdatabasen leses og skrives aldri. Det måler serveren, ikke nettleseren.
- **Verifisert:** at skriptet stopper på standarddatabasen før det kobler til, at dataene er 50 produkter à 104 uker uten hull og de samme hver gang, og at oversikten, produktsiden og lagringen med omlasting gir `200` og `302` mot disse dataene, kjørt på pytests egen database med én forespørsel per rad (`tests/test_links_and_status.py`).
- **Ikke gjort:** selve kjøringen mot en egen database. Å lage og slette en database på Docker-serveren ble ikke tillatt i byggeøkta, så skriptet er ikke kjørt ferdig, og det finnes ingen nye tall fra det. Kommandoen står øverst i skriptet; tallene føres her når kjøringen er gjort.

### Rettede utsagn

| Utsagn (kilden og stedet) | Status 6. desember 2026 |
|---|---|
| «En spørring som stopper etter at tilkoblingen er opprettet, har ingen tidsgrense» (README, «Begrensninger»; statustabellen, «Databasen» under kjente begrensninger; denne loggen, story 4.4: linje 3284, 3324 og 3358) | **Rettet i Forbedring 2, G2** (`6d96d1571321294a38a82126d8c2197d99536839`): `statement_timeout` på 30 000 ms står i `src/prognose/env.py`. En spørring over grensen avbrytes av databasen (`QueryCanceled` er en `OperationalError`), siden gir 503-siden, og neste forespørsel virker; en `pg_sleep`-test i `tests/test_error_pages.py` og en test av valget i `tests/test_settings.py` kontrollerer det. Beslutningen i linje 3284 om å vente med `statement_timeout` er byttet ut av brukerens beslutning 6. desember 2026 |
| «50 produkter à 104 uker (NFR-8) og tid i nettleseren: ikke målt» og «Spesifikasjonens 50 produkter er ikke målt» (denne loggen, story 4.4: linje 3205 og 3326; statustabellen, NFR-8) | **Avstemt over.** Gjelder siste commit. 50 produkter à 104 uker er målt 27. november 2026 på serveren og i Safari |
| «Utsatt: rullehint, `statement_timeout`, numeriske fasittester, NFR-8 med 50 produkter, tester av lenkene i de nye dokumentene» (denne loggen, Forbedring 1: linje 3440) | Rullehint bygd (G3, `6f513f5c7172a66fa89b248d7d65514daec4e5cb`), `statement_timeout` bygd (G2, `6d96d1571321294a38a82126d8c2197d99536839`), numeriske fasittester og uavhengig kontrollskript (G1, `0fb0fa95be02fb77feaf48c16f366d07dca0ab7e`), måleskript og lenketester (G4). NFR-8 med 50 produkter: skriptet finnes, kjøringen gjenstår |
| «Diagrammet gir ikke noe synlig hint om at rammen kan rulles sidelengs» (README, «Begrensninger»; statustabellen, «Diagrammet») | Rettet i G3: setningen vises bare når rammen kan rulles. Ikke kontrollert i Safari ennå |
| «Windows x64-PC-en er tilgjengelig 2026-11-25 og 2026-12-07» (sprint-planen, «Basis», «Test Dates») | Planen er uendret, men PC-en fantes aldri for gruppen: gruppen har ingen Windows x64-PC der Docker Desktop kan installeres (D-3, [oppsettet på Windows](#2026-11-22--oppsettet-på-windows-story-13-sm-2-nfr-1-dr-1-d-3)). Bare Windows-jobben i GitHub Actions er kjørt. Et dagsdatert avsnitt i planen sier det |

### Lenkekontroll og status

`tests/test_links_and_status.py` leser alle relative lenker og lenker med ankere i `docs/README.md`, `docs/bmad-gjennomforing.md` og `.logs/mounia-03/issues.md` og kontrollerer at filen, mappa og overskriften finnes (README har sin egen test). Alle tre filer bestod uten at noen lenke måtte rettes. Testen sjekker også at hver epic som står som `done` i `sprint-status.yaml`, bare har stories som er `done`, og at kontrollen selv finner en lenke til en manglende fil og et manglende anker.

## 2026-12-06 – Forbedring 2: manuell runde i Safari og Excel (NFR-6, NFR-8, DR-5, DR-9)

**Hva dette er.** Den ene manuelle runden for Forbedring 2, gjort av brukeren 6. desember 2026 i Safari på Mac og i Microsoft Excel mot en isolert testdatabase på grenen `forbedring/2-kvalitetssikring-og-stabilitet` (HEAD `dbafbdd6480eef73e5929ac6b4bded7ac32936d7`). Resultatene er meldt i chatten av brukeren; ingen skjermbilder eller loggfiler følger med. Safari-, macOS- og Excel-versjonene ble ikke oppgitt og står ikke som oppgitt. Kontroller som allerede var bestått tidligere er ikke gjentatt.

**Oppsett (av Claude Code).** En egen database `prognose_manual` på samme PostgreSQL-server som utviklingsdatabasen, med frølastet data (Testbedrift A og B, 62 produkter, 5016 salgsuker) og en tredje bedrift med 50 produkter à 104 uker (varenummer 10001 til 10050). En enkel referanseside utenfor repoet ble servert på en annen port. Etterpå ble begge serverne stoppet og bare `prognose_manual` slettet. Utviklingsdatabasen ble ikke åpnet av serveren; en skrivebeskyttet telling etterpå ga 2 bedrifter, 62 produkter og 5016 salgsuker, som frødataene.

| Kontroll | Resultat (meldt av brukeren) |
|---|---|
| Rullehint, Testbedrift A, produkt 10012 ved 320 × 800 | Hintet vises. **Bestått.** |
| Rullehint, produkt 10040 ved 320 × 800 | Diagrammet kan rulles og hintet vises. **Bestått.** |
| Rullehint, produkt 10040 ved 1366 × 800 | Diagrammet kan ikke rulles og hintet er borte. **Bestått.** |
| Rullehint, produkt 10025 ved 1366 × 800 | Hintet er borte. **Bestått.** |
| Sidelengs bevegelse i Safari (`issues.md` linje 239, NFR-6): produktoversikten og referanseside ved 820 × 1180 med samme gest | Begge beveger seg mot høyre og går automatisk tilbake når fingrene slippes. Ingen vedvarende forskyvning. **Tyder på atferd i Safari, ikke i appen.** |
| NFR-8 i Safari, 50 produkter à 104 uker: produktoversikt | 86 ms |
| NFR-8, produktside for produkt 10001 | 199 ms |
| NFR-8, scenarioprosent endret fra 10 til 20 prosent: lagring, bekreftelse og innlasting etterpå | Lagring og bekreftelse virket; innlasting etter lagring 130 ms |
| Excel, `reference/reference-examples.xlsx`, arket `checks`, lukket uten lagring | K1 483, K2 483, K3 SANN: 483 av 483 kontroller stemmer. **Bestått.** |

**Hvordan NFR-8 ble lest.** Tallene er lest med `performance.getEntriesByType('navigation')[0].loadEventEnd`, altså nettleserens navigasjonstid for innlastingen. De er ikke en måling av hele brukerinteraksjonen. Hver måling ble gjort én gang. Alle tre er under 2000 ms (kravet i NFR-8 er 2 s). Serverens tid for samme data er ført i oppføringen for G4 over (median 27, 29 og 34 ms).

**Begrensninger og det som ikke er kontrollert.**
- Sidelengs bevegelse er bare kontrollert ved 820 × 1180, og bare for produktoversikten og referansesiden. Ved 320 px og de andre størrelsene fra tidligere kontroller er den ikke gjentatt. Betingelsene med og uten historikk i Safari (punkt 239) er ikke kontrollert hver for seg. Årsaken er derfor ikke bekreftet; resultatet er en indikasjon.
- Rullehintet er ikke kontrollert med VoiceOver, i andre nettlesere eller på en ekte telefon.
- NFR-8 er målt i Safari på Mac, i én kjøring per side, uten kald oppstart og uten flere samtidige brukere. Andre nettlesere, Windows og en ekte telefon er ikke målt.
- Excel-sammendraget gjelder regnearket etter G1; `check_log` har fått en rad om det (brukeren, ikke Claude Code, åpnet fila). Versjonen av Excel ble ikke oppgitt.
- SM-2 med en uavhengig person, ny kloning, oppstart uten nett, omstartskontroll og innleveringstag er ikke gjort i denne runden.

## 2026-12-06 – Forbedring 2: bygging, review, PR 80, fletting, lenkekontroll og eksport (DR-5, DR-7, DR-9, NFR-4)

**Oppdrag og kilder.** Forbedringsfase 2 etter brukerens oppdrag 6. desember 2026: kvalitetssikring av prognoseberegninger, funksjonalitet og stabilitet. Spesifikasjonen ([spec-improvement-2-quality-assurance-and-stability.md](../_bmad-output/implementation-artifacts/spec-improvement-2-quality-assurance-and-stability.md)) ble godkjent av brukeren med seks beslutninger (timeout bygges, `CompanySettings` beholdes som dokumentert begrensning, rullehint bygges, kontrastunntaket beholdes, Safari-kontrollen gjelder sidelengs bevegelse og ikke NFR-8, fire byggegrupper i én spesifikasjon). **Lærerens regler.** Lærerens to dokumenterte tilbakemeldinger (på briefen og på PRD-en) inneholder ikke periodelengde, regelen om de tre første periodene uten avviksvurdering eller 2 × median; de ber om at avviksregelen defineres og at tallene stemmer med håndregning. Reglene er definert i PRD-en (R-1 til R-17, FR-5 til FR-8, FR-16, FR-24), og de er kontrollert mot koden. Brukeren hadde ingen ytterligere lærerkilde. Sensorveiledningen er lest lokalt (filen er ikke versjonert).

**Bygging.** Spesifikasjonen `fd039ed5cf027209f2f895ebd4434a52e955cf00`; byggegruppene G1 `0fb0fa95be02fb77feaf48c16f366d07dca0ab7e`, G2 `6d96d1571321294a38a82126d8c2197d99536839`, G3 `6f513f5c7172a66fa89b248d7d65514daec4e5cb` og G4 `42162886087de0ca0f92e40a4672611a3fa06ae9`, hver av en `general-purpose` byggeagent uten forhåndskontekst, med hovedøkta som leste diffen og kjørte suiten før hver commit.

| Etter | Lokalt (uten `docker` i PATH) |
|---|---|
| Grunnlinje `01827f628ff8aa481baf5980dc56e37e80051e23` | 1954 bestått, 1 hoppet over |
| G1 | 2063 bestått, 1 hoppet over |
| G2 | 2078 bestått, 1 hoppet over |
| G3 | 2080 bestått, 1 hoppet over |
| G4 | 2090 bestått, 1 hoppet over |
| Etter reviewrettelsene og den manuelle runden | 2093 bestått, 1 hoppet over (exit 0) |
| CI på PR-en og på `main` (docker finnes) | 2094 bestått |

Ruff check og format var grønne etter hver gruppe. **Funn i kjernen:** ingen. R-3, R-4, R-6, R-9, R-10, R-11 og R-12 stemmer med PRD-en. Differensialtesten av kjernen mot det uavhengige kontrollskriptet ga 0 avvik i 28 800 sammenligninger (2400 serier, 12 kjøringer per serie). Kontrollskriptet er uavhengig i kode, ikke i tolkningen av PRD-en. De seks nye håndregnede radene (H1 til H4) ble utledet for hånd og kontrollert av tre parter (byggeagenten, reviewlaget og hovedøkta).

**BMAD Code Review.** `bmad-code-review` startet som skill, steg 1 holdt og bekreftet av brukeren (eksporten `forbedring-2-2026-12-06.txt` linje 1270 og 1321), fire skrivebeskyttede Explore-lag, kontrollsum av hele arbeidstreet identisk før og etter (`ea8eaf120ccb90eb9441fa4ceca9c8f7e24da878981ea42d552899d82ced421d`, eksporten linje 1303). 29 rader i triageloggen i spesifikasjonen, 0 `decision-needed`, 5 patchgrupper i egne commits (RC3 `e60df26e0f79fc49d55fd1a1605174a55c2cc87a`, RC4 `ae8f6d8916f0ef505270d376276628eeb9f1aa95`, RC5 `c78382b1da76372be56146982d7cdbba024ada86`, RC2 `598fdede50e75cd9d5e022e831b4fe32a3af2b70`, RC1 `6f94bf4cfc739379cc0839b0dcf405532a759119`), 0 utsatt og resten avvist med begrunnelse. Den praktiske kontrollen (NFR-8-skriptet kjørt ende til ende) er `e36a7f1b28cd5e33fcf21e3d80323625fac5ad70`.

**Måleskriptet på serveren (testklienten).** Skriptet `data/measure_nfr8.py` ble kjørt 6. desember 2026 på `c78382b1da76372be56146982d7cdbba024ada86` mot en egen database som ble slettet etterpå: 50 produkter, 5200 salgsuker, 15 forespørsler etter én oppvarming. Oversikten median 27 ms (høyest 51 ms, 6 spørringer), produktsiden 29 ms (30 ms, 6 spørringer), lagring og omlasting 34 ms (39 ms, 20 spørringer). Dette er servertid, ikke nettlesertid. En enkel røyktest mot den ekte serveren ga 200 med innloggingsmeldingen (ikke 500) for et kundenummer på 5000 tegn og et passord på 100 000 tegn.

**Manuell runde.** Ført i oppføringen over («manuell runde i Safari og Excel»). Brukerens resultater: rullehintet bestått, sidelengs bevegelse lik på appen og en referanseside ved 820 × 1180, NFR-8 i Safari 86, 199 og 130 ms (navigasjonstid), Excel 483 av 483. Den isolerte databasen `prognose_manual` er slettet, og utviklingsdatabasen er urørt (2 bedrifter, 62 produkter og 5016 salgsuker, skrivebeskyttet telling).

**PR og fletting.** [PR #80](https://github.com/IBE160-2026/G40-lyamouri/pull/80) med [BMAD Review-kommentaren](https://github.com/IBE160-2026/G40-lyamouri/pull/80#issuecomment-7456596105) (permalenker med full hash). CI på PR-en (`8bfa9ebe790a78aac49146e8bd816964bb2c79ba`): «Tests and Ruff» 2094 bestått, Windows-oppsettet grønt. Flettet av brukerens godkjenning med vanlig merge-commit som `ba2dcf2467133290da3b47ea9d24d92ebaaefeb9`; CI på `main` (kjøring 47644284762) er grønn med 2094 bestått og Ruff grønn.

**Grenopprydding og permalenker.** Grenen `forbedring/2-kvalitetssikring-og-stabilitet` er slettet lokalt og på GitHub etter godkjenning. Gamle story-grener og historikken er urørt. Permalenkene i PR #80 ble kontrollert før og etter slettingen med GitHubs API (kontrollen er et engangsskript utenfor repoet): 8 av 8 blob- og commit-lenker ga 200 begge ganger, resultatet var identisk, kommentaren finnes, og alle 13 fulle hasher i PR-teksten ligger på `main`. Første kjøring av skriptet ga «links=0 errors=8» og tomme statuskoder fordi en skallvariabel hadde samme navn som PATH; det var en feil i kontrollskriptet og ikke i lenkene, og den ble rettet før resultatet over ble lest.

**Sesjonseksport og personvernkontroll (DR-5, NFR-4).** Brukeren kjørte `/export forbedring-2-2026-12-06.txt`; filen havnet i prosjektroten. Claude telte treffene før maskeringen uten å skrive ut verdiene: én sti til prosjektmappa med brukernavnet, tre stier til den midlertidige mappa (med bruker-ID og økt-ID, to av dem brutt over linjeskift), tre forekomster av brukernavnet, én økt-ID (UUID) og to brutt over linjer, én privat IPv4-adresse (et eksempel i tekst), ett kastbart testpassord for den slettede testdatabasen, og ingen e-postadresser, nøkkelblokker, tokens, Windows- eller `/home`-stier. De ble maskert som `<prosjektmappe>`, `<midlertidig-mappe>`, `<bruker>`, `<økt-id>`, `<bruker-id>`, `<privat-adresse>` og `<test-passord>`. Den maskerte filen er skannet på nytt (null treff), den umaskerte kopien er slettet, og den maskerte ligger i `.logs/mounia-03/sessions/forbedring-2-2026-12-06.txt` (2527 linjer; tre linjeskift inne i brutte stier er fjernet, så den har 3 færre linjer enn originalen). Eksporten dekker økta fram til grenoppryddingen, ikke avslutningen etterpå.

**Prosessavvik.**
1. G4-byggeagenten fikk ikke opprette måledatabasen (tillatelsen ble avslått), så den rapporterte skriptet som aldri kjørt. Hovedøkta kjørte det etter reviewrettelsene, på brukerens instruks om de nødvendige praktiske kontrollene. Skriptets opprettings- og slettekode var dermed ikke kjørt da reviewlagene leste det.
2. Reviewrettelsene ble gjort av de gjenopptatte byggeagentene som eide filene (G2 for RC3, G3 for RC4, G4 for RC1, RC2 og RC5), og hver diff ble lest av hovedøkta før commit. Hovedøkta har skrevet triageloggen og vurdert hvert funn selv.
3. `bmad-build` ble startet som skill og fulgte steg 1 til 3. Byggets eget steg 4 og 5 (review og presentasjon) ble ikke kjørt; reviewen ble gjort med `bmad-code-review`-skillen som brukeren ba om, slik som i Forbedring 1. Diffen mot grunnlinjen ble ikke skrevet til en egen fil i steg 3; hver gruppes diff ble lest før commit.
4. Det første forsøket på å kontrollere permalenkene ga en feil rapport (se over) til skriptet var rettet.

**Verifisert, delvis oppfylt, uverifisert, utsatt.** Verifisert: tallene og lenkene over, testene og CI, kjernen mot PRD-en og det uavhengige skriptet, serverens tid for 50 produkter, og de manuelle resultatene slik brukeren meldte dem. Delvis oppfylt: sidelengs bevegelse i Safari (bare ved 820 × 1180, uten historikkbetingelsene hver for seg, årsaken ikke bekreftet); NFR-8 i Safari (én måling per side, navigasjonstid, versjoner ikke oppgitt). Uverifisert: SM-2 med en uavhengig person, Windows, andre nettlesere, VoiceOver, en ekte telefon, sluttkontrollen på siste commit, fristen 15. desember (brukerens opplysning, ikke kontrollert mot Canvas av KI). Utsatt: grensekontroll av innloggingsforsøk (ingen krav i PRD-en), områdekontroll av `CompanySettings` i databasen (godtatt begrensning, ingen migrasjon), rutenettets kontrast (godkjent unntak), og testene for «Linje N» og tellingene i `issues.md`.

## 2026-12-06 – Leveransekontroll før innlevering og dokumentasjons-PR (DR-5, DR-9, NFR-4)

**Oppdrag og kilder.** Brukerens skrivebeskyttede leveransekontroll før planlagt innlevering 13. desember 2026, og deretter en dokumentasjons-PR. Utgangspunktet var `main` `ca3b4f21d0ea64a81cfb09044357df2fabf35c2c`. Fristen 15. desember og planlagt innlevering 13. desember er brukerens opplysning og er ikke kontrollert mot Canvas av KI. Selve gjennomgangen (vurdering av de sju kriteriene som bevis og ikke karakter, risikovurdering, SM-2-testplan, spørsmål til forelesningen 7. desember og prioritert innleveringsplan) står i [sesjonsloggen](../.logs/mounia-03/953-2026-12-06-17-32-52-leveransekontroll-og-sluttkontrollforberedelse.md) med merkelappene verifisert, gjenbrukt, uverifisert og anbefaling. Ingen programkode, README, tester eller statusrader er endret.

**Verifisert i økten (skrivebeskyttet).** `main` er identisk lokalt og på GitHub, arbeidstreet var rent, ingen åpne PR-er, repoet er offentlig, og det finnes ingen innleveringstag. CI-kjøring 47646677032 på `ca3b4f21d0ea64a81cfb09044357df2fabf35c2c` ga 2094 bestått, Ruff grønn og 109 filer formatert (lest i kjøringens logg). Telt: 51 åpne og 218 lukkede punkter i `issues.md`; 487 commits på `main`, 450 av dem fra og med 15. november (92 %). README nevner ikke Node.js eller Linux, og seks `skipif`-dekoratorer hopper over node-tester uten `node` utenfor CI.

**Gjenbrukt testbevis, ikke kjørt på nytt.** 2094 bestått i CI, 28 800 numeriske sammenligninger uten avvik, 483 av 483 Excel-kontroller og den manuelle runden i Safari 6. desember (se oppføringene over). Ingen server er startet, ingen database er opprettet og ingen installasjon er gjort.

**Feil i KI-generert tekst funnet av Claude selv (DR-9).**

| Funn | Hvordan funnet | Retting |
|---|---|---|
| Rapporten i chatten brukte «88 % av commitene etter 15. november» fra kontrollen 30. november uten dato, og «2095 hvis nye tester kommer til» uten grunnlag | Gjennomlesing av rapporten før dokumentasjonen ble skrevet | Tallet er målt på nytt (450 av 487, 92 %, 6. desember); 2095-utsagnet er ikke tatt med |
| Midlertidige filer ble skrevet utenfor prosjektmappa uten å spørre (tre filer, hvorav en med hele veiledningsteksten) | Gjennomlesing av den lagrede regelen om mappeomfang | Ført som prosessavvik; filene slettes etter brukerens godkjenning av de nøyaktige stiene |
| Claude antok at eksporten ville inneholde sensorveiledningens tekst og ba om ekstra maskering | Telling og søk i den rå eksporten | Antakelsen var feil: `/export` tar bare med den synlige samtalen; ingen veiledningstekst fantes, og ingenting ble fjernet |

**Sesjonseksport og personvernkontroll (DR-5, NFR-4).** Brukeren kjørte `/export leveransekontroll-2026-12-06.txt`, og filen havnet i prosjektroten (1206 linjer). Claude telte treffene før maskeringen uten å skrive ut verdiene, også med tekst brutt over linjer: én sti med brukernavnet (i Claudes egen rapporttekst, maskert som `/Users/<bruker>`), og ingen e-postadresser, økt-ID-er (UUID), private IPv4-adresser, nøkkelblokker, tokens, Windows- eller `/home`-stier eller stier til den midlertidige mappa. Skanningen av den maskerte filen ga null treff, bare én linje skiller seg fra originalen (1206 linjer i begge), og den rå filen er slettet. Den maskerte filen ligger i `.logs/mounia-03/sessions/leveransekontroll-2026-12-06.txt`. Eksporten dekker økta fram til dette punktet, ikke commit, push, PR og fletting etterpå, og promptene er originale.

**Kontroller av dokumentasjons-PR-en (lokalt, 6. desember 2026, før commit).** Ingen Python-fil er endret, så hele testpakken er ikke kjørt på nytt lokalt; CI kjører den på PR-en. De testene som leser dokumentasjon er kjørt:

| Kontroll | Forventet | Faktisk |
|---|---|---|
| `uv run pytest tests/test_links_and_status.py tests/test_readme.py tests/test_traceability.py tests/test_gitignore.py` | exit 0 | exit 0, 72 bestått, ingen hoppet over |
| `uv run ruff check` og `uv run ruff format --check` | exit 0 | exit 0 begge, «All checks passed!» og «109 files already formatted» |
| Relative lenker og anker i de tilføyde linjene | ingen mangler | 17 lenker sjekket, 0 feil |
| Personvernskanning av alle tilføyde linjer (brukernavn, stier med navn, e-post, UUID, private adresser, nøkler, midlertidige stier) | 0 treff | 0 treff |

**Prosessavvik.**
1. Midlertidige filer utenfor prosjektet ble skrevet uten å spørre (se tabellen). Navn, størrelse og stier ble vist til brukeren før sletting.
2. Ingen BMAD-spesifikasjon og ingen Code Review for en ren dokumentasjons-PR, som for PR #81. Innholdet er faktakontrollert av hovedøkta mot kildene.
3. Sesjonsloggen etter første oppgave ble ikke skrevet før brukeren ba om dokumentasjons-PR-en, fordi første oppgave forbød filendringer og commit. Den er skrevet sammen med del 2.
4. En `grep` med uciterte tegn og et `cd` til loggmappa ga to kommandoer som lette på feil sted; begge ble kjørt på nytt uten at noen fil ble endret.
5. Sporbarhetsindeksen og BMAD-oversikten er ikke oppdatert, fordi oppdraget bare nevnte sesjonsloggen, arbeidsloggen og KI-styringsloggen, og fordi denne PR-en ikke er en story.
6. Under personvernskanningen skrev Claude de tilføyde linjene til en fil i systemets midlertidige mappe (`/tmp`) og slettet den i samme kommando, selv om brukeren ikke har godkjent bruk av midlertidige mapper og skanningen ikke trengte filen. Filen fantes i under ett sekund og er slettet; Claude telte treffene uten å skrive ut verdiene. Dette er samme type avvik som punkt 1.

**Verifisert, uverifisert, anbefaling.** Verifisert: tallene og Git-tilstanden over, CI-lesingen, eksporten og skanningen. Gjenbrukt: testbevisene over. Uverifisert: fristen mot Canvas, veiledningen for del 2, innleveringsmåten, SM-2 med en uavhengig person, Windows, total oppsettstid. Anbefaling (ikke godkjent og ikke gjort): å rette README-hullene (Node.js, Linux, terminalen) etter full BMAD-prosess og brukerens godkjenning. SM-2 er ikke gjennomført og ikke erklært bestått.

## 2026-12-07 – Forbedring 3: SM-2 test 1 ikke bestått og rettingen av README-toppen (SM-2, DR-1, DR-9)

**Hva dette er.** 7. desember 2026 gjennomførte en uavhengig, ikke-teknisk testperson en selvstendig SM-2-test: hun klonet repoet uten feil (i en egen, isolert mappe, `~/Desktop/sm2-test-2026-12-07/`), men hoppet over alle de fem oppstartskommandoene i README fordi hun ikke forsto at kodeblokken skulle kjøres i et terminalvindu, og åpnet nettadressen direkte i Safari i stedet. Testen ble avsluttet uten hjelp på under ett minutt. **SM-2 er ikke bestått.** Ingenting annet ble testet. Testmappa er bevisst holdt urørt til en oppfølgingstest, som skal bruke en ny, separat klone (brukerens beslutning).

**Rotårsak (lest i README.md før rettingen).** «i Terminal» stod som en bisats midt i en løpende setning, ikke visuelt skilt ut; ingenting forklarte hva et terminalvindu er eller hvor det finnes; Docker Desktop-appens oppstart var bare nevnt som et krav i en tabell, uten noen instruks om å åpne appen og vente; ingen setning sa når det var trygt å åpne nettleseren. Dette er de samme README-hullene som leveransekontrollen 6. desember (PR #82) pekte på for Node.js og Linux, pluss selve årsaken til denne testens avbrudd.

**Spesifikasjon og godkjenning.** [spec-improvement-3-readme-for-ikke-tekniske-lesere.md](../_bmad-output/implementation-artifacts/spec-improvement-3-readme-for-ikke-tekniske-lesere.md), skrevet med `bmad-build` som skill og godkjent av brukeren med seks bindende presiseringer (nummererte steg med «lim inn én linje om gangen», macOS/Windows-CI/Linux-CI holdt tydelig adskilt, Node.js presisert som ikke nødvendig for å starte appen, to nye README-tester godkjent, testmappa urørt til oppfølgingstesten, SM-2 ikke erklært bestått av denne byggingen). Ingen applikasjonskode er endret — bare `README.md` og `tests/test_readme.py`.

**Bygging og review (tre runder, alle av skrivebeskyttede, kontekstfrie reviewagenter: Blind Hunter, Edge Case Hunter, Verification Gap).**
- **Runde 0 (første bygging):** fant README-toppens Linux-nevning i strid med Plattformer-avsnittet i samme diff, en selvmotsigende spesifikasjon om nummerering, udefinert «prompten»-jargong og en ikke-etterprøvbar «lim aldri inn flere linjer»-påstand. Klassifisert `bad_spec`; koden tilbakestilt (`git checkout --`) og spesifikasjonen rettet.
- **Runde 1 (ny bygging fra rettet spesifikasjon):** brukte ekte Markdown-nummerering (`1.`/`2.`/…) for de fem stegene, med de uendrede, ikke-innrykkede kommandoblokkene som listeinnhold. Verifisert mot GitHubs egen renderer (`gh api -X POST /markdown`, GFM-modus, på den faktiske teksten) at dette brekker lista i fire separate `<ol>`-elementer — tallene holdt seg bare tilfeldig sammenhengende på grunn av eksplisitt `start`-attributt på hvert fragment. Klassifisert `bad_spec` (høy alvorlighet); koden tilbakestilt igjen, og spesifikasjonen rettet til fete «Steg N.»-tekstmerker i stedet for listesyntaks (etterprøvd på samme måte: 0 `<ol>`-elementer, strukturen hel).
- **Runde 2 (ny bygging fra den rettede spesifikasjonen) og en etterfølgende rettepatch:** reviewen fant at Steg 1 og Steg 2 manglet konkret «hvor finner jeg appen»-informasjon (Launchpad/Programmer, Start-menyen) og en konkret kjøreindikator for Docker Desktop (et grønt ikon, ordet «Running»), som en tidligere runde hadde hatt men som forsvant i denne rebyggingen, samt at én av de to nye testenes posisjonskontroll (`top.index("Docker Desktop")`) utilsiktet traff en tidligere, generisk forekomst av ordene i stedet for selve Steg 1-instruksen, og kalte `.index()` uten en `in top`-vakt. Rettet direkte av den samme byggeagenten (patch, ikke ny spesifikasjonsrunde), uten å røre de frosne grensene i spesifikasjonen.

**Uavhengig verifisert av hovedøkta etter hver runde og etter patchen (ikke bare agentrapportene).** Full `uv run pytest`: 2096 bestått, 0 hoppet over (node finnes lokalt). `uv run ruff check` og `uv run ruff format --check`: begge grønne. Personvern- og hemmelighetssøk i hver diff: ingen treff. README-toppens struktur gjenrendret via GitHubs Markdown-API etter runde 2 og etter patchen: ingen brutte lister. `git diff --stat` mot grunnlinjen (`56f46565a997204497362eaa7d1e09e34966ed45`) bekreftet at bare `README.md` og `tests/test_readme.py` var endret før commit.

**Commit.** Lokal build-commit, ikke pushet: `ab194c38de755c5518f18ee019ee89baf2c9d6cf` («docs: gjør README-toppen tydelig for lesere uten teknisk erfaring»), 4 filer (`README.md`, `tests/test_readme.py`, `_bmad-output/implementation-artifacts/deferred-work.md` med ett nytt utsatt funn fra runde 0-reviewen, og den nye spesifikasjonsfilen).

**Docker Desktop- og tilgangskontroll (skrivebeskyttet, på brukerens forespørsel).** `docker ps` viste at Docker Desktop kjørte fordi containeren `g40-lyamouri-db-1` (`postgres:18.7`) allerede var oppe og «healthy» («Up About an hour» på kontrolltidspunktet) — den ble ikke startet av noen kommando i denne økta (hovedøkta kjørte aldri `docker compose up`, bare `uv run pytest` mot en database som allerede kjørte). Prosessvisningen viser Docker Desktops standard macOS-fildeling via VirtioFS til `/Users`, `/Volumes`, `/private`, `/tmp` og `/var/folders` — dette er appens egen, generelle standardoppsett for fildeling med den innebygde Linux-VM-en, ikke noe prosjektspesifikt, og forklarer eventuelle systemtillatelsesspørsmål fra Docker Desktop om private mapper. Den medfølgende demo-containeren «welcome-to-docker» (avsluttet for to uker siden) er Docker Desktops egen, ikke prosjektets. Ingenting ble endret eller slettet under denne kontrollen.

**Sesjonseksport og personvernkontroll (DR-5, NFR-4).** Brukeren kjørte `/export forbedring-3-2026-12-07.txt`; filen havnet i prosjektroten (5662 linjer). Claude telte treffene før maskeringen uten å skrive ut verdiene: 14 forekomster av brukernavnet i stier (prosjektmappa og den midlertidige scratchpad-mappa, tre av dem brutt over linjeskift), 12 fulle stier til den midlertidige mappa, og ingen e-postadresser, UUID-er på egen linje, private IPv4-adresser eller nøkkelblokker. To forekomster av `/home/` og én av `C:\Users\` var bare Claudes egen beskrivelse av søkemønsteret i prosessteksten, ikke virkelige stier, og er ikke maskert. Testbedriftenes kundenummer (`1001`, `1002`) er allerede offentlige i README og ikke persondata. Stiene ble maskert til `<prosjektmappe>`, `<midlertidig-mappe>` og `<bruker>`; den brutte UUID-en i den midlertidige stien ble satt sammen igjen før maskering, så den maskerte filen har 3 færre linjer enn originalen. Sensorveiledningens fulltekst er kontrollert og finnes ikke i eksporten (ingen PDF-tekst er lest i denne økta). Den maskerte filen er skannet på nytt (0 treff) og ligger i `.logs/mounia-03/sessions/forbedring-3-2026-12-07.txt`; den rå filen er slettet.

**Feil i Claudes egen maskering, funnet av prosjektets automatiserte test (DR-9).** I den maskerte filen skrev Claude først en Windows-stiforklaring med tre løse punktum der et personnavn ville stått, i stedet for et `<plassholder>`-ord. `uv run pytest` (kjørt for å dokumentere exit-status før push) feilet med 1 av 2096: `test_no_document_holds_personal_data_a_local_path_or_a_secret` i `tests/test_traceability.py` fanget opp at de tre punktumene selv matcher testens regel for et personnavn (tre eller flere tegn fra `[A-Za-z0-9._-]`, der punktum er et gyldig tegn), mens testens egen unntaksregel bare dekker `<plassholder>`-formen med vinkelparenteser. Rettet til et `<navn>`-plassholderord, slik tidligere eksporter (for eksempel `forbedring-1-2026-12-05.txt`) allerede gjør det. `uv run pytest` ga deretter 2096 bestått, exit 0.

**Prosessavvik.**
1. Spesifikasjonens egen plan og brukerens godkjenning forutsatte samme mønster som Forbedring 1/2: en egen build-commit, etterfulgt av BMAD Code Review og eventuelle separate review-commits. I praksis skjedde hele byggingen, begge `bad_spec`-tilbakeløpene og rettepatchen i samme uncommitted arbeidstre, uten mellomliggende commits; først da hele reviewsyklusen var ren, ble én samlet lokal build-commit opprettet. Det er ikke konstruert kunstige mellomliggende commits for å etterligne det opprinnelige mønsteret.
2. Edge Case Hunter sitt resultat for reviewrunde 1 kom tilbake fra bakgrunnskøen etter at runde 2s bygging allerede var startet, basert på bare to av tre reviewlag. Funnene (mangler lenke til feilsøkingstabellen hvis Docker Desktop ikke starter; testens svake posisjonskontroll) ble kontrollert mot runde 2s faktiske tekst i en etterfølgende, fullstendig reviewrunde i stedet for å settes inn i den allerede avsluttede runde-1-loggen.
3. Et forsøk på å dokumentere pytest sin exit-status skrev til en absolutt sti ved filsystemroten (`/tmp_test_out_unused`, utenfor både prosjektet og den tillatte midlertidige mappa) i stedet for en relativ scratchpad-sti. Brukeren avviste kommandoen før noe ble skrevet; ingen fil ble opprettet. Exit-status ble i stedet dokumentert ved å kjøre `uv run pytest` direkte uten omdirigering til fil.

**Lokale testresultater før push, med full commit-hash (kjørt direkte, ikke omdirigert til fil).** Etter sesjonseksportens masketing: `uv run pytest` → 2096 bestått, exit 0. `uv run ruff check` → «All checks passed!», exit 0. `uv run ruff format --check` → «109 files already formatted», exit 0. Alle tre kjørt på det committede treet, HEAD `dac7011317f59baf68187f947628cf46fd1d7559` (build-commit `ab194c38de755c5518f18ee019ee89baf2c9d6cf`, loggcommit `9bda18d770fead16e345b84d8d7e7987a7ea0c53`), før den maskerte sesjonseksportfilen ble lagt til i arbeidstreet. Ingen av disse commitene er pushet.

**Verifisert, uverifisert, utsatt.** Verifisert: testresultatet, rotårsaken, de tre byggerundenes reviewfunn og rettinger, alle tester og kodekontroller, Docker- og tilgangskontrollen, sesjonseksporten og personvernskanningen. Uverifisert: om README-rettingen faktisk løser problemet for en ny, ikke-teknisk leser — det kan bare en ny, uavhengig oppfølgingstest avgjøre. Utsatt: ingen instruks noe sted om hvordan en fullstendig nybegynner fysisk åpner et terminalvindu i utgangspunktet (ført i [deferred-work.md](../_bmad-output/implementation-artifacts/deferred-work.md)). **SM-2 er fortsatt ikke bestått og er ikke erklært bestått av denne byggingen** — bare README er rettet; resultatet fra test 1 står uendret til en ny, uavhengig test med en fersk klone er faktisk gjennomført.

## 2026-12-08 – SM-2 test 2: bestått med en uavhengig testperson, etter README-rettingen i Forbedring 3 (SM-2, FR-4, SM-5, DR-1)

**Hva dette er.** 8. desember 2026 gjennomførte en ny, uavhengig testperson en selvstendig SM-2-test med den rettede README-en fra Forbedring 3: en fersk klone av `main` på `4420105eb8f7a9c9c4207d0e5600d1b188b8a29b` (PR #83, flettet) i en egen, isolert mappe (`~/Desktop/sm2-test-2026-12-08/`), uten hjelp fra brukeren eller fra KI. **Presist resultat:** selvstendig kloning, oppstart og innlogging innen cirka 6 minutter, og funksjonskontrollene i README, **er bestått på macOS.** «Prøv selv»-steg 3–6 i README (Strøsand 25 kg-utregningen, bryteren for uvanlige uker, endring av sikkerhetsmarginen) ga riktige resultater. Steg 7 (logg ut, logg inn som `1002`, se at bare Testbedrift Bs produkter fra varenummer 20001 vises) fungerte. Omstart av appen og databasen med bevaring av innstillingene fungerte (FR-4, SM-5). Feil innlogging ga en forståelig feilmelding om feil passord eller kundenummer. **Installasjon med en ny, tom database er derimot ikke verifisert av denne testen**, på grunn av Docker-prosjektnavnkollisjonen beskrevet under. Ingenting av dette er gjentatt her i egen regi — resultatet er meldt av brukeren, som overvåket testen.

**Forbedringen mellom de to testrundene.** Test 1 (7. desember, [oppføringen over](#2026-12-07--forbedring-3-sm-2-test-1-ikke-bestått-og-rettingen-av-readme-toppen-sm-2-dr-1-dr-9)) mislyktes fordi testpersonen hoppet over de fem oppstartskommandoene og åpnet nettadressen direkte i Safari — hun forsto ikke at kodeblokken skulle kjøres i et terminalvindu. README-toppen ble siden rettet (commit `ab194c38de755c5518f18ee019ee89baf2c9d6cf`): tydelig nummererte steg med «lim inn én linje om gangen», en forklaring av hva et terminalvindu er, og en konkret kjøreindikator for Docker Desktop. Test 2 viser at testpersonen denne gangen fulgte README-toppen riktig fra første forsøk og kom helt til innlogging og videre bruk — direkte rettet mot rotårsaken test 1 fant.

**Hva dette IKKE verifiserer (brukerens presisering).** Testen er kjørt på **macOS**, med `uv`, Docker Desktop og `git` **forhåndsinstallert** (installasjonstiden for dem er ikke målt). **Windows er ikke testet** og er ikke erklært verifisert av denne runden (D-3 står uendret). **Installasjon på en helt ren maskin er ikke testet** — sensorveiledningens 15–20 minutter for det er fortsatt ikke målt. Oppstart uten nett (NFR-1) er allerede dokumentert separat (4. desember 2026, se [oppføringen over](#2026-12-04--story-44-sluttkontroll-før-innlevering)) og er ikke gjentatt i denne runden.

**Prosessavvik: Docker-prosjektnavnkollisjon ga testen en isolasjonsfeil (skrivebeskyttet kontroll av hovedøkta, ikke en del av testpersonens opplevelse).** Før testen stoppet hovedøkta hovedprosjektets egen databasecontainer med `docker compose stop` (containeren beholdt, ingen data rørt) for å frigjøre portene 15432 og 8000 til testklonen, på brukerens godkjenning. Fordi alle tre mappene heter likt («G40-lyamouri»), beregner Docker Compose samme standard prosjektnavn («g40-lyamouri») uansett full sti til mappa. Da testklonens `docker compose up -d --wait` kjørte, overtok den derfor stilltiende hovedprosjektets eksisterende, navngitte volum (`g40-lyamouri_pgdata`, opprettet 2026-11-20) og erstattet hovedprosjektets opprinnelige container — bekreftet med `docker compose ls` (prosjektets config-fil pekte nå på testklonens `compose.yaml`) og containerens egen `com.docker.compose.replace: db-1`-etikett. Dette var ikke forutsett eller styrt av noen kommando i denne økta; det er en direkte konsekvens av at Compose sitt standard prosjektnavn bare avledes av mappenavnet, ikke av full sti. Ingen kode eller konfigurasjon er endret for å rette dette i denne runden.

**Kontroll av data og innstillinger, før og etter opprydding (ikke bare antall).** En skrivebeskyttet `psql`-kontroll (`docker exec … psql -U prognose -d prognose`), gjort både rett etter testen og igjen etter at hovedprosjektets container var gjenopprettet (`docker compose down` uten `-v` i testklonen, deretter `docker compose up -d --wait` i hovedprosjektmappa): identiske i begge kontrollene og uendret fra tidligere tellinger i denne loggen — 2 bedrifter (`1001` Testbedrift A, `1002` Testbedrift B), 62 produkter (30 + 32), **5016 salgsuker totalt**, innstillingene for begge bedrifter («glidende gjennomsnitt», vindu 3, scenario 10 %, sikkerhetsmargin 10 %, uvanlige uker tatt med, sesongjustering av), og de navngitte referanseproduktene (`10012` Strøsand 25 kg hos 1001, `10025` Impregnert planke 48×98 mm hos 1001, `20001` Plantejord 20 l hos 1002). **Ingen data gikk tapt, ble endret eller duplisert.** Antallet bedrifter og produkter alene beviser ikke dette — kontrollen dekker derfor også innstillingsverdiene, totalt antall salgsuker og identiteten til navngitte produkter, ikke bare rad-antall.

Konsekvensen av navnekollisjonen er likevel at testens database **ikke var en tom, fersk database** — den var hovedprosjektets egen, flere uker gamle utviklingsdatabase, gjenbrukt via navnekollisjonen, ikke data skapt av testens egen migrering eller seeding. Innloggingen, «Prøv selv»-stegene og søket etter produkt 20001 er dermed reelle resultater av at testpersonen fulgte README riktig, men de kjørte mot eksisterende frødata, ikke en fersk installasjon.

**Utført teknisk oppfølgingskontroll (av KI, ikke av en uavhengig person — se skillet under).** Samme dag, 8. desember 2026, etter brukerens godkjenning: en fersk klone av `main` på samme commit (`4420105`) i en tredje, engangsmappe utenfor både hovedprosjektet og de to testmappene, med et unikt `COMPOSE_PROJECT_NAME=prognose-sm2-followup` og en lokal `compose.override.yaml` (ikke committet) som bare endrer host-porten til 15433 med `!override`-nøkkelen (uten den ville Compose slått sammen portlistene og forsøkt å binde 15432 på nytt, bekreftet ved første forsøk). Dette ga et helt eget, navngitt volum (`prognose-sm2-followup_pgdata`), uten noen tilknytning til hovedprosjektets `g40-lyamouri_pgdata`.

Rekkefølge og resultat, kommando for kommando: `docker compose up -d --wait` (frisk container og volum, bekreftet med `docker volume ls` og `docker inspect` at hovedprosjektets container og volum var uberørt gjennom hele kontrollen); databasen bekreftet tom (`\dt` → «Did not find any tables»); `uv sync --locked`; `uv run python src/manage.py migrate` (alle 17 migreringer, samme antall som hovedprosjektet); `uv run python src/manage.py load_seed` → kommandoens egen utskrift: «Lastet 2 bedrifter med 62 produkter og 5016 salgsuker.», identisk med den kjente grunnlinjen, nå bevist produsert av seedingen selv og ikke gjenbrukt fra en eksisterende database; `runserver --insecure` startet i bakgrunnen på en egen port (8010, for å ikke røre 8000); et ekte HTTP-innloggingsforsøk med `curl` (GET for CSRF-token og cookie, POST med `customer_number=1001` og `password=testbedrift-a`, slik formen faktisk krever) ga `302 Found` til `/produkter/` med en ny `sessionid`-informasjonskapsel; den påloggede produktoversikten viste «Testbedrift A», «Denne uken» og «Strøsand», som forventet. Deretter stoppet: serverprosessen avsluttet, og `docker compose down -v` i engangsmappa fjernet containeren, nettverket og det egne volumet (trygt, siden det var et eget engangsvolum uten delt historikk — ikke hovedprosjektets). Full `uv run pytest` i hovedprosjektmappa fortsatt grønn etterpå (2096 bestått). Portene 15433 og 8010 bekreftet frie igjen, og hovedprosjektets container (`g40-lyamouri-db-1`) kjørte uavbrutt gjennom hele kontrollen.

**Skillet mellom de to testrundene (brukerens presisering).** Den **uavhengige brukertesten** (8. desember, over) er den som teller for SM-2 sitt krav om en person utenfor gruppen: hun klonet, startet og logget inn selv, uten hjelp, og brukte appen videre — men kjørte mot hovedprosjektets eksisterende database, ikke en fersk installasjon, på grunn av navnekollisjonen. Den **tekniske oppfølgingskontrollen** (dette avsnittet) er utført av KI, ikke av en uavhengig person, og dekker bare den biten brukertesten ikke kunne bevise: at migrering og seeding fra en helt tom database, og innlogging mot den, faktisk fungerer på siste commit. Den erstatter ikke kravet om en uavhengig person — det kravet er allerede oppfylt av brukertesten — men fyller det tekniske hullet navnekollisjonen etterlot. Presedens: samme type kontroll (klone-til-innlogget, kjørt av Claude Code, ikke en person) er brukt før for selve oppsettstiden (1. desember 2026, 4. desember 2026), med samme skille holdt i statustabellen den gangen.

**SM-2-status etter dette.** Selvstendig kloning, oppstart, innlogging innen cirka 6 minutter og funksjonskontrollene er **bestått på macOS, med en uavhengig person**. Installasjon mot en ny, tom database (migrering og seeding) er **bekreftet av en teknisk oppfølgingskontroll utført av KI**, ikke av en uavhengig person. Windows er fortsatt ikke testet. Se [statustabellen](statustabell.md) (tillegg 8. desember) og `issues.md` for den oppdaterte statusen.

**Prosessavvik denne runden, samlet (ingen er forsøkt skjult).**
1. **Docker-prosjektnavnkollisjon.** Fordi hovedprosjektet og begge testmappene het likt («G40-lyamouri»), beregnet Docker Compose samme standard prosjektnavn. Testklonens `docker compose up` overtok derfor stilltiende hovedprosjektets eksisterende volum (`g40-lyamouri_pgdata`) i stedet for å lage et eget, slik at brukertesten kjørte mot en allerede seedet database, ikke en fersk installasjon. Rettet i etterhånd med en avgrenset, teknisk oppfølgingskontroll (se over), ikke med noen endring av `compose.yaml` eller testmappenes navn.
2. **Feil antakelse om hvordan Docker Compose slår sammen override-filer.** Første forsøk på et eget `compose.override.yaml` for den tekniske oppfølgingskontrollen brukte en vanlig liste under `ports`, i tillit til at override-filen erstatter grunnfilens verdi. Compose slo i stedet listene sammen, og `docker compose up` forsøkte å binde hovedprosjektets port 15432 på nytt og feilet («port is already allocated») — ingen skade, hovedprosjektets container ble aldri rørt. Rettet med YAML-nøkkelen `!override` på `ports`-feltet, bekreftet med `docker compose config` før ny kjøring. Ført som tilfelle 70 i [KI-styringsloggen](ki-styringslogg.md).

**Opprydding av testmappene (brukerens godkjenning, 8. desember 2026).** Nøyaktige stier kontrollert før sletting (ingen symlenker, bare en `G40-lyamouri`-klone i hver): `~/Desktop/sm2-test-2026-12-07/` og `~/Desktop/sm2-test-2026-12-08/`. Begge slettet. Hovedprosjektets databasevolum (`g40-lyamouri_pgdata`) og container (`g40-lyamouri-db-1`) kontrollert uberørt umiddelbart etterpå — ingen `docker volume`-kommando er kjørt mot hovedprosjektets volum i denne eller noen tidligere del av Forbedring 3.

**Sesjonseksport og personvernkontroll (DR-5, NFR-4).** Brukeren kjørte `/export sm2-2026-12-08.txt`; filen havnet i prosjektroten (8619 linjer). Claude telte treffene før maskeringen uten å skrive ut verdiene: 10 forekomster av full prosjektmappe-sti, 17 av bart brukernavn, 14 av den midlertidige scratchpad-stien (tre brutt over linjeskift, to ulike UUID-er), og ingen UUID-er på egen linje, e-postadresser, private IPv4-adresser eller nøkkelblokker. **Sensorveiledningens fulltekst er spesifikt kontrollert og finnes ikke i eksporten:** 0 treff på mønstre som ville indikert et kopiert utdrag (f.eks. «Kriterium N»); ett avsnitt nevner at en tidligere, allerede slettet temp-fil («sensor.txt», KI-styringstilfelle 68) en gang inneholdt hele veiledningsteksten, men selve teksten er ikke i eksporten. Stiene ble maskert til `<prosjektmappe>`, `<midlertidig-mappe>` og `<bruker>`; de brutte stiene ble satt sammen før maskering (filen har 5 færre linjer, 8614). `/home/`- og `C:\Users\`-forekomster er Claudes egen beskrivelse av søkemønsteret (som i tidligere eksporter) og er ikke maskert.

**Samme kjente feil som i `forbedring-3-2026-12-07.txt`, gjenfunnet fordi denne eksporten siterer den tidligere samtalen om feilen (DR-9).** `uv run pytest tests/test_traceability.py` feilet først med 4 av 32: fire forekomster av den samme Windows-stiforklaringen med tre løse punktum der et personnavn ville stått (se forklaringen i oppføringen for 2026-12-07 over), som selv matcher testens regel for et personnavn. Rettet til samme `<navn>`-plassholderord som før, på alle fire stedene. `uv run pytest tests/test_traceability.py` ga deretter 32 bestått, exit 0. Den maskerte filen ligger i [`.logs/mounia-03/sessions/sm2-2026-12-08.txt`](../.logs/mounia-03/sessions/sm2-2026-12-08.txt); den rå filen er slettet og bekreftet borte. Full `uv run pytest` og Ruff er ikke kjørt på nytt denne runden — bare den berørte testfilen, siden ingen annen kode eller test endret seg (brukerens instruks om å gjenbruke allerede beståtte resultater).

## 2026-12-08 – Manuell sluttkontroll etter PR #84: seks nødvendige tester, avviket i rulleposisjonen, rotårsak og utsatt retting (NFR-6, NFR-11, UX-DR36, FR-4, FR-22, FR-6, FR-16, FR-26, FR-35, SM-5, SM-6; DR-9)

**Oppdrag.** De seks nødvendige testene fra «Manuell runde» i [`issues.md`](../.logs/mounia-03/issues.md#manuell-runde) (punkt 2–7), kjørt av brukeren selv i et isolert testmiljø, etter at dokumentasjons-PR #84 var flettet. Ingen kodeendring i denne oppføringen.

**Testmiljøet.** Fersk klone av `main` fra `ddca850ef631f7d008bcbef057feaa70a61a88cf`, i et eget Compose-prosjekt `prognose-manual-test` (eget nettverk, eget volum `prognose-manual-test_pgdata`, egen container `prognose-manual-test-db-1` på port 15434, med `compose.override.yaml`s `!override`-mønster fra tilfelle 70). Bekreftet med `git diff --stat 4420105..ddca850 -- README.md src/ tests/ reference/ data/ compose.yaml pyproject.toml uv.lock`: ingen endring i noen av disse stiene, så testmiljøet gjenspeiler nøyaktig samme kode- og README-tilstand som SM-2 test 2 (8. desember) allerede dekket. `uv sync --locked`, migrering (17 migreringer) og `load_seed` («2 bedrifter med 62 produkter og 5016 salgsuker») kjørt mot den isolerte databasen; `runserver` startet på `127.0.0.1:8010`, senere midlertidig bundet til Mac-ens LAN-adresse (`PROGNOSE_LAN_HOST=192.168.10.137`, `src/prognose/env.py:118` — den dokumenterte AD-13-mekanismen, ingen fil endret) for iPhone-testen. Hovedprosjektets database (`g40-lyamouri-db-1`, port 15432) og Git-status kontrollert uendret ved hver overgang.

**Resultater.**

| # | Test | Krav | Resultat |
|---|---|---|---|
| 1 | Omstart med Sikkerhetsmargin endret fra 10 til 50 % i skjemaet på 10012 | FR-4, FR-22, SM-5 | **Bestått.** Bekreftelse «11 → 17». Database og server stoppet (`docker compose -p prognose-manual-test stop`) og startet igjen; verdi og mengde uendret etter ny innlogging. Tilbakestilt til 10 % / 11. |
| 2 | «Forklaring»-teksten på 10012 i Safari på Mac, 1366 × 768 | FR-26, FR-27, SM-6 | **Bestått.** Fullt synlig og lesbar, ingen sidelengs rulling. Den eksakte ordlyden er allerede låst av `tests/test_explanation.py::test_the_demo_product_has_the_example_of_the_catalogue`, som leser `EXPERIENCE.md` direkte — den manuelle kontrollen dekket det automatiske tester ikke kan: faktisk rendering i ekte Safari. |
| 3 | Eksponentiell glatting (faktor 0,5) + uvanlige uker holdt utenfor, 10025 | FR-6, FR-16, FR-35 | **Bestått**, med forbehold. Hule trekanter, riktig tegnforklaring, nivåtabell, siste prognoseutregning 21,0, uke 43 og 44 holdt utenfor. **Forbehold:** denne eksakte kombinasjonen (faktor 0,5, uke 43/44) er ikke et navngitt referanseeksempel i regnearket og er ikke uavhengig kontrollert mot fasiten i denne runden; det som er bestått er den visuelle mekanismen (markører, tabell, forklaring), ikke en uavhengig verifisering av tallet 21,0 selv. |
| 4 | Ingen automatisk zoom i innloggingsfeltene, ekte iPhone 13 | NFR-6 | **Bestått.** |
| 5a | Safari med JavaScript av: Tab/Enter fra søkefeltet | NFR-6, NFR-11 | **Bestått.** Første Enter filtrerer, Tab og Enter åpner riktig produkt. |
| 5b | Rulleposisjon i listen etter klikk på et produkt + Safaris tilbakeknapp, 1366 × 768 | NFR-6, NFR-11, UX-DR36 | **Avvik bekreftet**, se rotårsaksanalysen under. |
| 6 | Arbeidsark/diagram, fire produkter, flere bredder (10012, 10025, 10004, 10040) | NFR-6, NFR-11 | **Bestått.** 10012 ved 820 × 1180, 390 × 844, 320 × 844 og på ekte iPhone 13 (separat rulling, ingen sidelengs bevegelse av hele siden, synlig fokusring, tre skjermbilder). 10025 ved 320 × 844 (tabellrulling med eksponentiell glatting). 10004 ved 320 × 844 (nytt-nivå-diamantmarkører, tabellrulling, fokusring). 10040 (diagram med to salgsuker, synlig rulleindikator). |

Alle innstillinger tilbakestilt til glidende gjennomsnitt 3 uker, scenarioprosent 10 %, sikkerhetsmargin 10 %, uvanlige uker tas med.

**Rotårsaksanalyse av avvik 5b (lesing av kode, ingen endring).** Først ble en søkefelt-rest hypotisert og forkastet: en kontrollert gjentakelse i en ny Safari-fane, med JavaScript på og et helt tomt søkefelt, reproduserte avviket likt — listen hoppet til toppen etter tilbakeknappen.

Den faktiske årsaken ligger i `src/web/static/web/app.js`:
- `SCROLL_KEY = "prognose.list-scroll"` (linje 186) er **én delt** `sessionStorage`-nøkkel for produktlisten.
- Produktlisten (`_product_list.html`, `data-product-list`) rendres på **to** sider: oversikten (`src/web/templates/web/products.html:9`) og produktsiden (`src/web/templates/web/product.html:9`, en sidelinje-kopi, story 2.7).
- `window.addEventListener("pagehide", rememberScroll)` (linje 213) registreres uvilkårlig på begge sider, fordi betingelsen på linje 205 (`productList && searchField && …`) er sann på begge.
- Forløp: (1) klikk på et produkt på oversikten lagrer riktig rulleposisjon via klikk-håndteringen (linje 208–211). (2) Produktsidens egen sidelinje-liste har `scrollTop = 0` (ingen rulling der). (3) Tilbakeknappen trigger produktsidens `pagehide`, som kaller `rememberScroll()` på nytt — og overskriver oversiktens lagrede verdi med produktsidens egen, urelaterte 0. (4) Oversikten lastes på nytt (tvunget via `@never_cache` i `src/web/views.py` + bfcache-gjenkjenningen i `app.js:7-10`, bygd for NFR-10/AD-6), `restoreScroll()` finner 0 og gjør ingenting (`saved > 0`-vakten, linje 198).

**Hvorfor automatiske tester ikke fanget dette:** `tests/test_app_shell.py` tester `rememberScroll`/`restoreScroll` på én simulert side om gangen; testene kan derfor ikke se at to sider deler samme nøkkel.

**Vurdering mot kravene.** Ingen konsekvens for NFR-10 (ingen feilside, ingen datatap, ingen sikkerhetsbrudd) eller isolasjonen mellom bedrifter. Det eneste berørte kravet er UX-DR36 («listen holder rulleposisjonen når et produkt velges»), som er en bør-ha UX-detalj, ikke et må-ha-krav i PRD-en.

**Korrigering (2026-12-09):** denne klassifiseringen var upresis. `_bmad-output/planning-artifacts/epics.md:1484` viser at Story 2.11, som UX-DR36 er en delklausul av (`epics.md:1524-1527`), har `Priority: Must`. Se oppføringen «Forbedring 4» under, datert 2026-12-09, for den uavhengige kildekontrollen og brukerens reviderte beslutning. Den opprinnelige teksten over er bevart uendret, ikke omskrevet.

**Foreslått minimal retting (ikke bygget, ikke godkjent).** Erstatt den generelle `pagehide → rememberScroll()`-lytteren med målrettede klikk-lyttere på «forrige/neste produkt»- og «Start med …»-lenkene (samme mønster som listens eget klikk-håndtak), slik at en sides egen sidelinje-tilstand aldri kan overskrive en annen sides lagrede verdi. Omfang: bare `app.js` og en ny, utvidet test i `tests/test_app_shell.py` som simulerer sekvensen oversikt → produktside → tilbake. Ingen endring i `views.py`, maler eller `forecasting/`.

**Brukerens beslutning (2026-12-08).** Forbedring 4 (rettingen) er **ikke godkjent**. Rulleposisjonen etter tilbakeknappen ved skrivebordsbredde beholdes som en kjent, akseptert UX-begrensning under UX-DR36, fordi det ikke er et må-ha-krav. Rettingen er ført som et åpent, utsatt fremtidig forbedringspunkt i `issues.md`, ikke lukket og ikke forkastet.

**Korrigering (2026-12-09):** beslutningen ble omgjort etter en uavhengig kildekontroll som fant at UX-DR36 faktisk er en delklausul i et Must-prioritert akseptansekriterium (Story 2.11). Se «Forbedring 4»-oppføringen datert 2026-12-09 under for byggingen, reviewfunnene og den endelige verifiseringen. Teksten over står som den opprinnelig ble skrevet.

**Testmiljøet avsluttet.** `docker compose -p prognose-manual-test stop` (container og volum bevart, ikke slettet) og `runserver`-prosessene avsluttet. Hovedprosjektets database (`g40-lyamouri-db-1`, port 15432) og Git-status (`main`, `ddca850`) kontrollert uendret både under og etter hele testrunden.

## 2026-12-09 – Forbedring 4 bygget og reviewet: produktlisten lagrer ikke lenger rulleposisjon fra produktsiden (Story 2.11, UX-DR36)

**Oppdrag.** Etter en uavhengig kildekontroll (sensorveiledningen, begge lærertilbakemeldingene, PRD, `epics.md`) omgjorde brukeren utsettelsesbeslutningen fra 2026-12-08: UX-DR36 er en delklausul i et Must-prioritert akseptansekriterium (Story 2.11, `epics.md:1484`, `:1524-1527`), ikke en fritt flytende bør-ha-detalj, og rettingen er billig og presist avgrensbar. Spesifikasjonen er `_bmad-output/implementation-artifacts/spec-improvement-4-rulleposisjon-i-produktlisten.md`.

**Bygging, iterasjon 1 (forkastet).** Første forsøk brukte `chartFrames.length === 0` som signal for «dette er produktsiden». Alle tre reviewlag (blind-hunter, edge-case-hunter, verification-gap) fant uavhengig at signalet er upålitelig: et produkt uten salgsuker rendrer `_chart.html`s `{% if chart_text.no_sales %}`-gren, som ikke har `data-chart-frame` — samme som oversikten. Rutet `intent_gap` (feilen lå i selve den frosne Intent-teksten); koden ble reversert, spesifikasjonen omforhandlet. Korrigert signal, godkjent av brukeren: `document.querySelector("#valgt-produkt")`, som `product.html:13` rendrer ubetinget.

**Bygging, iterasjon 2.** `app.js`s `pagehide`-registrering ble beskyttet med `!document.querySelector("#valgt-produkt")`. Reviewen fant at samme vakt manglet på listens klikk-håndtak (produktsidens egen sidelinje kunne fortsatt overskrive oversiktens verdi ved klikk, ikke bare ved `pagehide`) — rutet `patch`, rettet direkte. 45 tester i `test_app_shell.py`, 76 i `test_overview.py`/`test_week_screen.py`, 2100 i full pakke, alle bestått. Committet som `62f892a` (kode) og `bea6eb5` (spesifikasjon med reviewfunn).

**Manuell test i isolert miljø (1366 × 768, Safari, tomt søkefelt): IKKE BESTÅTT.** Listen hoppet fortsatt til toppen etter å ha åpnet produkt 10025 og brukt tilbakeknappen, til tross for at serveren bekreftet å levere nøyaktig den oppdaterte, committede `app.js`-filen. Undersøkelsen fant, med brukerens godkjenning av midlertidig diagnostikk-logging i en isolert testklone (aldri i hovedprosjektet, aldri committet), to separate mekanismer:

- **Mekanisme A, undersøkt og forkastet.** Et første forsøk på en forklaring var at `restoreScroll()`s `scrollTop`-tilordning ikke «festet seg» etter en tvungen omlasting, og en `requestAnimationFrame`-basert gjentagelse ble testet. Dette var en feilslutning: testserverens egen tilgangslogg viste `GET /produkter/?sok=10025` sendt *før* produktsiden først ble åpnet i den sesjonen — et ekte søk var sendt til serveren, og selv om søkefeltet senere ble tømt visuelt (kun klientsidefiltrering, påvirker ikke adressen), stod nettleserens historikk-oppføring fortsatt på den filtrerte adressen. En filtrert liste med få rader kan ikke rulles til en firesifret lagret posisjon, uavhengig av tidspunkt. Bekreftet ved to rene gjentester (ny fane, bekreftet adresse uten `?sok=`) som begge besto uten noen gjentagelses-logikk. `requestAnimationFrame` er ikke en del av den endelige rettingen.
- **Mekanisme B, bekreftet og rettet.** Den eksisterende tilbakehurtigbuffer-mekanismen (`app.js`, bygd for AD-6/NFR-10: en gjenopprettet side tvinger en omlasting) kan selv utløses på oversikten. Safari kan nullstille den innebygde, rullbare listens `scrollTop` til 0 **før** noe skript kjører, som del av selve gjenopprettingen. Oversiktens egen `pagehide → rememberScroll()`-registrering (fra iterasjon 2) kjører da som del av den samme tvungne omlastings-syklusen, på en side hvis `scrollTop` nettleseren selv nettopp har nullstilt — og lagrer denne falske nullverdien, og overskriver den korrekte, allerede lagrede verdien, før selve omlastingen er fullført. Bekreftet direkte i diagnostikklogger fra to uavhengige gjentester i ekte Safari.

**Retting (iterasjon 3).** Et modul-nivå flagg (`suppressScrollSaveForReload`) settes `true` rett før den eksisterende `window.location.reload()`-kallet, og undertrykker ett skrivekall i `rememberScroll()`.

**BMAD Code Review av iterasjon 3 (lest hele `app.js`, ikke bare diffen — en uttrykkelig instruks, siden nettopp diff-avgrensningen i iterasjon 1–2 var hvorfor mekanisme B gikk upåaktet gjennom to tidligere reviewrunder).** Blind-hunter og edge-case-hunter fant uavhengig av hverandre, med statisk sporing og en faktisk gjenskapt reproduksjon mot ekte `app.js`, at flagget opprinnelig lå inni selve `rememberScroll()` — og dermed også kunne undertrykke det eksplisitte klikk-til-valg-lagringen, i strid med spesifikasjonens egen påstand om at klikk-lagringen var urørt. Rutet `patch` (ikke `intent_gap`): selve den godkjente tilnærmingen var uendret, bare vaktens plassering trengte korrigering. Rettet ved å flytte vakten fra `rememberScroll()` til kun `pagehide`-registreringen. To mindre funn (utdaterte linjehenvisninger i testkommentarer; en indirekte, men ikke direkte testet påstand om produktsiden) rettet med to nye tester. Ett funn (en sovende testriggsvakhet i en delt `window.addEventListener`-attrapp som overskriver i stedet for å akkumulere lyttere) dokumentert og bevisst utsatt — bekreftet uten reell påvirkning i dag. 48 tester i `test_app_shell.py`, 76 i `test_overview.py`/`test_week_screen.py`, 2103 i full pakke, Ruff grenn — alle kjørt uavhengig av hovedsesjonen, ikke bare rapportert av byggesubagenten. Feilfangingskontrollen (vakten midlertidig fjernet/flyttet tilbake) kjørt og bekreftet to ganger.

**Avsluttende manuell Safari-kontroll: første forsøk IKKE BESTÅTT, andre forsøk BESTÅTT.** Et første forsøk i en Safari-fane som var brukt til tidligere diagnostikkrunder samme sesjon, med den endelige, rene koden (ingen diagnostikk-logging), rapporterte avvik på to produkter (10025, 10040) til tross for at serveren bekreftet å levere nøyaktig den rene filen (byte-for-byte `curl`-sammenligning). **Den mest sannsynlige forklaringen — ikke en endelig bevist årsak** — er en gammel, hurtigbufret kopi av `app.js` i Safaris egen HTTP-buffer fra tidligere diagnostikkrunder i samme fane/sesjon (en ny fane deler buffer med resten av nettleseren og garanterer ikke en fersk henting). Til støtte for denne forklaringen, men uten en direkte, uavhengig bekreftelse av nettleserens interne buffertilstand: fire automatiserte gjentester i en ekte, bufferfri WebKit-motor (se under) besto konsekvent gjennom hele arbeidet, og brukerens andre manuelle forsøk — etter å ha tømt Safaris buffer eksplisitt (Utvikler → Tøm bufre) — besto, bekreftet visuelt med skjermbilder, for produkt 10025, ny fane, tomt søkefelt, bekreftet adresse uten `?sok=`.

**Automatisert verifisering med en ekte nettlesermotor (WebKit via Playwright), installert isolert i en scratchpad-mappe (aldri lagt til prosjektets egne avhengigheter).** Fire scenarioer kjørt i det isolerte testmiljøet, hver i en fersk, bufferfri nettleserkontekst: (1) rull, åpne 10025, tilbake — bestått; (2) tilbake, umiddelbart klikk et annet produkt — bestått, ingen feil; (3) rull, åpne 10025, følg «neste»-lenken to ganger, tilbake til oversikten — bestått; (4) rull, åpne 10040 (to salgsuker, ikke null), tilbake — bestått, etter å ha rettet en artefakt i selve testskriptet (Playwrights eget klikk ruller målet inn i synsfeltet før det klikker; siden 10040s egen lenke ligger nær toppen av listen, utenfor synsfeltet ved den brukte rulleposisjonen, endret dette den levende `scrollTop`-verdien før klikket — bekreftet ved å sammenligne med et rent DOM-klikk, som lot den tiltenkte verdien stå og besto likt). **Viktig presisering:** Playwrights `goBack()` utløser aldri en ekte `pageshow`-hendelse med `persisted: true` i dette automatiseringsmiljøet (bekreftet med en midlertidig diagnostikk-lytter) — den gjør alltid en vanlig, fersk sideinnlasting, og øver derfor ikke på selve AD-6/NFR-10-mekanismen. For å faktisk teste mekanisme B, ble en ekte `new PageTransitionEvent("pageshow", { persisted: true })` sendt direkte mot den levende siden, slik at `app.js`s egen, helt urørte `pageshow`-lytter og dens ekte `window.location.reload()`-kall kjørte fullt ut i en ekte nettlesermotor — bestått for både 10025 og 10040. **Denne automatiserte evidensen erstatter ikke den ene påkrevde manuelle Safari-kontrollen** (WebKit via Playwright er samme motorfamilie, men ikke bokstavelig talt Safari, og automatisering kan ikke fullt ut gjenskape hvordan en ekte, interaktiv brukerstyrt tilbake/fremover-buffer oppfører seg i tid); den er gjenbrukt som tilstrekkelig bevis for scenario 2–4 i stedet for å kreve at brukeren gjentar alle fire for hånd i Safari.

**Prosessavvik, dokumentert ærlig.** Byggingen av Forbedring 4 (begge kodecommits, `62f892a` og `bea6eb5`) skjedde direkte på den lokale `main`-grenen, ikke på en dedikert forbedringsgren (`forbedring/4-...`), i avvik fra mønsteret i Forbedring 1–3 (som brukte egne grener flettet via PR). Dette ble rettet opp før push: grenen `forbedring/4-rulleposisjon-i-produktlisten` ble opprettet fra nåværende `main`-posisjon (`bea6eb5`, bevarer alle lokale commits og historikk), og PR-en åpnes fra den.

**Commits for iterasjon 3 (lokale, ikke pushet, derfor ingen fungerende GitHub-lenke ennå).** Kode: `cff0b4785532227a301791353781b112fcebfc72` (`app.js` + `tests/test_app_shell.py`). Spesifikasjon med reviewfunn: `7c0c53f99057cbf6b7d5a1bcda4d8c23785ffe6b`. Dokumentasjonscommiten (denne oppføringen og de øvrige filene) følger separat.

**Oppdatering (2026-12-09): pushet og flettet.** Se den egne «Avslutning»-oppføringen under for PR-nummer, CI-resultater, merge-hash og lenkeverifisering.

**Verifisert, uverifisert, begrensninger.** Verifisert: alle tall og kommandoer over, kjørt uavhengig av hovedsesjonen, ikke bare rapportert av subagenter. Safari ved 1366 × 768 er den eneste nettleseren/bredden med en ekte, manuell bekreftelse. Chrome, Firefox, Edge og alle andre skjermbredder enn 1366 × 768 er **ikke** verifisert for denne rettingen og skal ikke erklæres bestått. WebKit-automatiseringen er en ekte nettlesermotor, men ikke Safari selv, og den syntetiske `pageshow`-hendelsen er en trofast, men ikke identisk erstatning for en ekte, interaktiv tilbakeknapp-trykking. Den opprinnelige manuelle testfeilen (stale buffer) er en sannsynlig, ikke en endelig bevist forklaring — nettleserens interne buffertilstand ble ikke direkte inspisert før tømming.

**Sesjonseksport og personvernkontroll (DR-5, NFR-4).** Brukeren kjørte `/export forbedring-4-2026-12-09.txt`; filen havnet i prosjektroten (18 545 linjer). Claude telte treffene før maskeringen uten å skrive ut verdiene: 23 forekomster av full prosjektmappe-sti, 30 av bart brukernavn (herav to som ikke var del av prosjektstien), 26 av den midlertidige scratchpad-stien for denne sesjonen, og 2 av en annen, eldre scratchpad-rot (sesjonens transkripsjonssti, som inneholder to forskjellige UUID-er, brutt over linjeskift på fem steder totalt — alle satt sammen før maskering). 0 e-postadresser, 0 frittstående UUID-er, 0 nøkkelblokker, 0 API-nøkkel-/tokenmønstre. 7 forekomster av «Kriterium N» kontrollert og bekreftet å være Claudes egen, omskrevne vurdering fra en tidligere runde i samtalen (med kildehenvisninger og egne funn), ikke et utdrag av sensorveiledningens faktiske ordlyd. Én omtale av den tidligere, allerede slettede temp-filen «sensor.txt» (KI-styringstilfelle 68) nevner at den en gang inneholdt hele veiledningsteksten, men selve teksten er ikke i eksporten — stien til filen er maskert. 8 forekomster av den samme, allerede dokumenterte private LAN-adressen (`192.168.10.137`, AD-13) er ikke maskert, i tråd med tidligere praksis, siden den samme adressen allerede står umaskert i committet dokumentasjon. 30 `/home/`- og `C:\Users\`-forekomster er Claudes egen beskrivelse av søkemønsteret eller sitater av tidligere maskeringstekst (som i tidligere eksporter) og er ikke maskert. 14 elleve-sifrede tall er GitHub Actions-kjøring-ID-er (offentlige, ikke personnummer). Stiene ble maskert til `<prosjektmappe>`, `<midlertidig-mappe>` og `<bruker>`; filen fikk 4 færre linjer (18 541) etter sammenslåingen av de brutte stiene. Den maskerte filen er lagret som [`.logs/mounia-03/sessions/forbedring-4-2026-12-09.txt`](../.logs/mounia-03/sessions/forbedring-4-2026-12-09.txt); råeksporten ble maskert i filen direkte (ikke kopiert) og deretter flyttet til denne mappen, så ingen separat, umaskert kopi finnes noe sted.

**Samme kjente feil som i `forbedring-3-2026-12-07.txt` og `sm2-2026-12-08.txt`, gjenfunnet av CI, ikke av Claudes egen gjennomlesing (DR-9).** PR #85s «Tests and Ruff»-kjøring feilet med `test_no_document_holds_personal_data_a_local_path_or_a_secret`: 6 treff i den maskerte sesjonseksporten. Hvert treff var Windows-stiforklaringen `C:\Users\` fulgt direkte av tre løse punktumtegn, brukt i stedet for navn-plassholderen — nøyaktig samme mønster som i de to tidligere eksportene, og av samme grunn: denne eksporten siterer en tidligere samtale som selv beskrev dette bugmønsteret, og sitatet gjenintroduserte dermed selve mønsteret det beskrev. `tests/test_traceability.py`s regel (`LOCAL_PATH`, linje 878-880) teller tre eller flere tegn fra tegnsettet bokstaver, tall, punktum, understrek og bindestrek rett etter `Users\`, og punktumtegnet er med i dette settet, mens `<` ikke er det (derfor er navn-plassholderen trygg). Rettet ved å sette inn navn-plassholderen der punktumtegnene stod, på alle seks stedene. `uv run pytest tests/test_traceability.py` ga deretter 32 bestått, og full `uv run pytest` ga 2103 bestått (var nødvendig denne gangen, siden den skannede filen faktisk endret seg); Ruff uendret, fortsatt grønn. **Denne forklaringen er selv skrevet for å unngå å gjenskape det samme mønsteret på nytt** (ingen direkte sitering av den triggende sekvensen) — se diffen for commit `24291c5` for de eksakte, rettede linjene.

**Avslutning: PR #85 flettet, CI grønn, gren slettet (9. desember 2026).** [PR #85](https://github.com/IBE160-2026/G40-lyamouri/pull/85) flettet med en vanlig merge-commit (samme mønster som PR #80-84): [`d7112cfeb551bd5672ab571a95c3500a3f215a99`](https://github.com/IBE160-2026/G40-lyamouri/commit/d7112cfeb551bd5672ab571a95c3500a3f215a99). CI grønn på PR-en ([kjøring 48316401625](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/48316401625), etter de to rettingene over) og på `main` etter fletting ([kjøring 48318049440](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/48318049440)). Lokal `main` synkronisert med `git fetch` + `git merge --ff-only` (rent fast-forward, `bea6eb5` → `d7112cf`, ingen commits eller historikk tapt, bekreftet 0/0 mot `origin/main` etterpå). Alle 11 permalenker fra forrige rapport (de åtte commit-hashene, PR-lenken og de to CI-kjøringslenkene) kontrollert på nytt og ga HTTP 200 både før og etter at arbeidsgrenen `forbedring/4-rulleposisjon-i-produktlisten` ble slettet lokalt og på `origin` (kun denne grenen; bekreftet fraværende med `git ls-remote --heads`). Hovedprosjektets database (`g40-lyamouri-db-1`) kontrollert uendret («Up», «healthy») under hele avslutningen.

**Læringspunkt for fremtidige sesjonseksporter (dokumentert for gjenbruk, ikke bare for denne saken).** Den samme personvern-falske positive (et kjent maskeringsmønster beskrevet i prosessteksten trigger testens eget regelverk når beskrivelsen selv inneholder den triggende tegnsekvensen) har nå oppstått tre ganger (`forbedring-3-2026-12-07.txt`, `sm2-2026-12-08.txt`, og to ganger i denne runden — først i selve eksporten, så i rettingens egen beskrivelse). Årsaken er strukturell, ikke tilfeldig: en sesjonseksport siterer ordrett tidligere samtaler, og enhver tidligere tekst som beskriver et maskeringsmønster ved å skrive det ut (i stedet for å omtale det abstrakt) vil bli sitert igjen i neste eksport, og kan da trigge testen på nytt. **Anbefalt rutine for senere eksporter:** (1) kjør alltid `uv run pytest tests/test_traceability.py -q` på den maskerte eksporten før den committes, ikke bare den manuelle personvernkontrollen — testen fanger nøyaktig dette mønsteret automatisk; (2) når man beskriver et tidligere funnet personvernmønster i ny dokumentasjonstekst, bruk aldri den eksakte, triggende tegnsekvensen selv (f.eks. unngå å skrive `Users\` rett fulgt av tre punktum) — omtal mønsteret i ord, eller sett inn et skilletegn som bryter sekvensen; (3) dette gjelder også selve rettingens commit-melding og dokumentasjonstekst, ikke bare den opprinnelige eksporten.

**Avslutning: dokumentasjons-PR #86 flettet (9. desember 2026).** [PR #86](https://github.com/IBE160-2026/G40-lyamouri/pull/86) (de to oppføringene over, pluss sporbarhet, statustabell, arbeidslogg, issues.md og sesjonsloggen) flettet med en vanlig merge-commit: [`0816357264f6ddc5d75ace6a497d9aee2ef29e7d`](https://github.com/IBE160-2026/G40-lyamouri/commit/0816357264f6ddc5d75ace6a497d9aee2ef29e7d). CI grønn på PR-en (kjøring 48319911828) og på `main` etter fletting (kjøring 48321138785). Lokal `main` synkronisert med rent fast-forward (`d7112cf` → `0816357`). Alle permalenker kontrollert med HTTP 200 både før og etter at arbeidsgrenen `docs/avslutning-forbedring-4` ble slettet lokalt og på `origin`. Forbedring 4 er dermed ferdig avsluttet.

## 2026-12-09 – Endelig leveransekontroll av Del 1: alle sju vurderingskriterier, tre uavhengige undersøkelser, ingen reelle leveransehindringer funnet

**Oppdrag.** Brukeren ba om en endelig leveransekontroll av Del 1 etter at Forbedring 1–4 var avsluttet (PR #78, #80, #83/#84, #85/#86, alle flettet og grønne på `main`). Kravet var å kontrollere alle sju sensorkriteriene systematisk, teste README og kjerneflyten i en ny, isolert klone med egen database og eget Compose-prosjektnavn uten å påvirke hovedprosjektet, gjenbruke tidligere verifiserte resultater der kodegrunnlaget er uendret, og rapportere samlet status med dokumentert evidens og gjenstående oppgaver, uten å gjøre funksjonsendringer eller starte Del 2.

**Metode.** Tre uavhengige, skrivebeskyttede undersøkelser ble kjørt som egne underagenter, hver med et eget, avgrenset oppdrag og uten å endre prosjektfiler: (A) en teknisk leveransekontroll i en fersk klone (`prognose-leveransekontroll-del1`, eget Compose-prosjektnavn, egen database på port 15436, eget volum/nettverk, aldri i hovedprosjektets database `g40-lyamouri-db-1`), som fulgte README ordrett fra `git clone` til innlogget bruk; (B) en uavhengig kryssbekreftelse av det samme i en annen isolert klone (`sensorsjekk-g40-lyamouri`, port 15999) kombinert med en gjennomgang av dokumentasjon, prosess og personvern; (C) en kravmatching av gjeldende krav, sensorveiledningen og begge lærertilbakemeldingene mot faktisk bygd funksjonalitet. To av de tre undersøkelsene ble omdirigert underveis (én hadde først misforstått sin egen rolle som koordinator i stedet for å gjøre sitt eget oppdrag; én hadde ikke kjørt den personvernkontrollen som var spesifikt bedt om) — begge rettet opp og leverte det faktiske, etterspurte resultatet etter en presisering.

**Kriterium 1 — Prosess og KI-styring (30 %).** Full BMAD-kjede (brief → PRD → arkitektur → epics → stories → spesifikasjoner) er på plass og oppdatert løpende. KI-styringsloggen har 74 dokumenterte tilfeller (opp til og med tilfelle 74, Forbedring 4s personvernfunn). `docs/sporbarhet.md` kobler hver story til krav, spesifikasjon, story-PR, flettecommit, BMAD Code Review-kommentar, dokumentasjons-PR, lagret økt og sesjonslogg, og fører selv to kjente avvik: 13 commits uten story i emnelinjen, og BMAD Code Review-kommentarene på PR #54 og #58 som kom to dager etter flettingen — begge allerede åpent dokumentert, ikke skjult i denne kontrollen.

**Kriterium 2 — Funksjonalitet og omfang (20 %).** 23 av 38 funksjonelle krav er bygd, 1 delvis, 14 ikke bygd — samtlige bør-ha eller kan-ha, med dokumentert begrunnelse i statustabellen. Kjerneflyten (innlogging → oversikt → søk → produktside → endre innstilling → verifisert endret foreslått bestillingsmengde → omstart → innstilling bevart) ble kjørt og bestått fra bunnen i to uavhengige, ferske kloner (undersøkelse A og B): innlogging som `1001`/`testbedrift-a`, migrering (17 migrasjoner) og seeding (`load_seed`: 2 bedrifter, 62 produkter, 5016 salgsuker) uten feil, sikkerhetsmargin endret og ny foreslått bestillingsmengde bekreftet på produktsiden, verdien bevart etter full omstart av både containere og innlogging. Ingen reell blokker funnet.

**Kriterium 3 — Kvalitetssikring og testing (15 %).** De 2103 testene fra Forbedring 4 (CI-kjøring [48316401625](https://github.com/IBE160-2026/G40-lyamouri/actions/runs/48316401625)) er gjenbrukt som grunnlag, ikke kjørt unødvendig på nytt i hovedøkta. To av de tre undersøkelsene reverifiserte dem likevel uavhengig i hver sin isolerte klone, som en del av sitt eget oppdrag — begge ga 2103 bestått, 0 feilet, og Ruff grønn. Siste CI-kjøring på `main` (etter fletting av dokumentasjons-PR #86) er bekreftet grønn (kjøring 48321138785). Referanseregnearket er fortsatt fasiten.

**Kriterium 4 — Design og brukeropplevelse (10 %).** NFR-11 (tastaturtilgjengelighet) er bygd og delvis VoiceOver-testet på Mac; reell manuell testing i Safari og på iPhone 13 er gjort gjennom hele prosjektet. SM-10 (to personer utenfor gruppen skal kunne forklare «lav») er bestått på en skjerpet gjentest. **Dokumentert begrensning, ikke skjult:** Chrome, Firefox, Edge, Android og iPad er ikke testet; Forbedring 4s retting (rulleposisjonen i produktlisten) er kun manuelt bekreftet i ekte Safari ved 1366 × 768 (se `issues.md`, linje 324).

**Kriterium 5 — Kodekvalitet og arkitektur (10 %).** `ARCHITECTURE-SPINE.md` finnes og er oppdatert; prognosekjernen (`forecasting/`) er isolert fra Django og databasen, og en test håndhever isolasjonen. Ruff og formatter kjører i CI og er grønne. Ingen hemmeligheter funnet i hele Git-historien (kontrollert på nytt denne runden med `git log --all`, i tillegg til den tidligere fullstendige historikkskanningen fra story 4.4).

**Kriterium 6 — README og kjørbarhet (10 %).** README ble fulgt ordrett, trinn for trinn, fra en helt fersk `git clone` i to uavhengige isolerte miljøer (undersøkelse A og B), nøyaktig som en sensor skal gjøre: oppsett, testinnlogging, sentrale brukeroppgaver, omstart, bevaring av innstillinger og kontroll av at ingen Claude-tilgang eller API-nøkkel er nødvendig (ingen `ANTHROPIC`/`API_KEY`/`OPENAI`-referanser i `settings.py`, `env.py` eller `.env.example`). Alt bestått i begge miljøene. **Dokumentert begrensning:** Windows-oppsettet er fortsatt ikke testet (ingen Windows x64-maskin tilgjengelig; D-3, `issues.md` linje 21).

**Kriterium 7 — Ryddighet i repoet (5 %).** `.gitignore` dekker avhengigheter, cacher og hemmeligheter. 20 stikkprøvede commit- og PR-permalenker, spredt over hele prosjektperioden, ga alle HTTP 200. Grenlisten er kontrollert direkte i denne økta (se under): fire eksterne grener fantes, tre allerede flettet inn i `main` og én (`story/1-1-project-skeleton`) ikke flettet, arkivert i taggen `archive/story-1-1-project-skeleton` siden 16. november.

**Lærerens tilbakemeldinger: ingen uadresserte punkter funnet.** Både PRD-tilbakemeldingens gjenstående «må avklares»-punkter (`tilbakemelding-prd.md`, `reconcile-tilbakemelding-prd.md`) og de tre «neste steg»-punktene i tilbakemeldingen på briefen (`tilbakemelding-product-brief.md`) er bekreftet lukket i gjeldende PRD, epics og brief (avsnitt 12, «Changes after approval»).

**Konklusjon: ingen reelle leveransehindringer funnet.** De eneste åpne punktene er dokumenterte, kjente begrensninger (se under) eller valgfritt fremtidig arbeid (FR-28/språkmodell, FR-9/FR-17b/FR-36 sesongvarsler) — ingen av dem blokkerer en innlevering av Del 1 i nåværende tilstand.

**Funn og rettelser gjort i denne runden, etter brukerens godkjenning.**

1. **Tre historiske qa-logg-oppføringer korrigert (ikke omskrevet), alle for story 3.2–3.3.** Alle ti qa-logg-oppføringene for **story 3.1** (30. november 2026) er kontrollert på nytt, ord for ord, for samme type kildepåstand; **ingen av dem** påstår at `tilbakemelding-product-brief.md` eller noen annen navngitt kilde ikke finnes i repoet — story 3.1s egne formuleringer om briefen gjelder innholdsdekning («lærerens tilbakemelding har ingen tekst som gjelder story 3.1 særskilt utover briefens kjerneflyt»), ikke filens eksistens, og er ikke feil. Feilen fantes bare i oppføringene for **story 3.2** (ca. linje 2315) og **story 3.3** (ca. linje 2394 og 2448), som påsto feilaktig at `tilbakemelding-product-brief.md` «ikke finnes som fil i repoet» eller «ikke finnes som fil». Filen har faktisk ligget i repoet siden commit [`f93187b783c39ef5c9bbb4b6d4f97a20397d094d`](https://github.com/IBE160-2026/G40-lyamouri/commit/f93187b783c39ef5c9bbb4b6d4f97a20397d094d) (6. oktober 2026), altså også 30. november og 1. desember da disse oppføringene ble skrevet. Alle tre har nå fått et datert korrigeringsnotat etter samme mønster som Forbedring 4s to korrigeringer (se over, 9. desember); den opprinnelige teksten står uendret. `uv run pytest tests/test_traceability.py -q` ga 32 bestått etter alle tre endringene. Ført som [tilfelle 75 i KI-styringsloggen](ki-styringslogg.md#75-en-kildepåstand-om-at-en-lærertilbakemelding-ikke-finnes-som-fil-i-repoet-gjentatt-tre-ganger-og-aldri-sann-funnet-av-en-uavhengig-undersøkelse-i-den-endelige-leveransekontrollen-9-desember-2026).
2. **Tre allerede flettede grener slettet, én beholdt.** `git branch -r --merged origin/main` viste at `fix/story-2-11-opprydding` ([`3f64bbdcb7bbb1eb9a76576d6c6f216567521e4e`](https://github.com/IBE160-2026/G40-lyamouri/commit/3f64bbdcb7bbb1eb9a76576d6c6f216567521e4e)), `story/1-6-generate-the-synthetic-seed-data` ([`7550f26ee12d324e6abe6f59843bcd356f775e24`](https://github.com/IBE160-2026/G40-lyamouri/commit/7550f26ee12d324e6abe6f59843bcd356f775e24)) og `story/2-11-go-through-the-weeks-products-and-find-a-product-quickly` ([`8a6de9ea746101348ace2664da17b141630580cf`](https://github.com/IBE160-2026/G40-lyamouri/commit/8a6de9ea746101348ace2664da17b141630580cf)) var fullt flettet inn i `main`. Alle tre commit-permalenkene ga HTTP 200 før sletting; grenene ble slettet på `origin` med `git push origin --delete`; alle tre permalenkene ga fortsatt HTTP 200 etter sletting (commitene er nåbare fra `main`, og GitHub beholder dem). Den uflettede grenen `story/1-1-project-skeleton` ([`ffc934c849d188591b92c18ee092b83b1115cc27`](https://github.com/IBE160-2026/G40-lyamouri/commit/ffc934c849d188591b92c18ee092b83b1115cc27)) er beholdt, uendret, slik PR #1 og taggen fortsatt lenker til.

**Innleveringstag og Canvas-frist: fortsatt uavklart, dokumentert som åpent, ikke antatt løst.** Ingen innleveringstag er laget; navnet er ikke bestemt (`issues.md`, linje 323, uendret). Den offisielle fristen på Canvas er ikke bekreftet av Claude i denne kontrollen (`issues.md`, linje 322, og `docs/sporbarhet.md`, «Ikke verifisert»); 8. desember var arbeidsfristen og 15. desember kl. 23.59 er den datoen brukeren tidligere har oppgitt, ikke en dato Claude har kontrollert mot Canvas selv. Refleksjonsrapporten (Del 2, 30 % av samlet karakter) er ikke startet og skal ikke startes før en egen, separat instruks.

**Prosessavvik dokumentert ærlig.** To av de tre undersøkelsene (A og B) kjørte hver sin fulle `uv run pytest`- og Ruff-kjøring uavhengig av hverandre i hver sin isolerte klone. Begge ga identisk resultat (2103 bestått, Ruff grønn), så ingen avvik ble funnet, men gjentakelsen var ikke strengt nødvendig siden resultatet allerede var bekreftet av CI-kjøringen på PR #85/main — ført her åpent i tråd med brukerens instruks om å dokumentere prosessavvik, ikke for å skjule det.

**Kilder lest, og hva som ikke er tilgjengelig.** Sensorveiledningen («Sensorveiledning IBE160 – Del 1 applikasjon og prosess», PDF, 7 sider) er lest i sin helhet lokalt i repoet (`docs/Sensorveiledning IBE160 - Del 1 applikasjon og prosess.pdf`) og er dermed tilgjengelig, i motsetning til tidligere oppføringers formulering om at bare et sammendrag var tilgjengelig — denne kontrollen bekrefter at selve PDF-en ligger i repoet og er lest direkte, ikke bare gjennom `review-sensorveiledning.md`. Begge lærertilbakemeldingene (`tilbakemelding-prd.md`, `tilbakemelding-product-brief.md`) er lest i sin helhet. **Fortsatt ikke tilgjengelig og ikke lest, som tidligere:** den overordnede sensorveiledningen (hvis den er en annen enn Del 1-dokumentet) og veiledningen for Del 2 (refleksjonsrapporten), og den offisielle Canvas-fristen.

**Testmiljøene avsluttet trygt.** Begge isolerte klonene (`prognose-leveransekontroll-del1` og `sensorsjekk-g40-lyamouri`) er fullstendig revet ned (`docker compose down -v`, mappene slettet). Hovedprosjektets database (`g40-lyamouri-db-1`, port 15432) og Git-status er kontrollert uendret under og etter hele kontrollen. Ingen funksjonsendringer, ingen endringer i prosjektfiler utover de to godkjente rettelsene over, ingen ny push eller PR i denne delen av økten.

**Sesjonseksport og personvernkontroll (DR-5, NFR-4).** Brukeren kjørte `/export endelig-leveransekontroll-2026-12-09.txt`; filen havnet i prosjektroten (21 390 linjer). Claude telte treffene før maskeringen uten å skrive ut verdiene: 24 forekomster av full prosjektmappe-sti, 34 av bart brukernavn, 20 av denne sesjonens scratchpad-sti, og åtte forekomster av to andre, eldre transkripsjonsstier med hver sin UUID (brutt over linjeskift på flere steder, satt sammen før maskering). 0 e-postadresser, 0 frittstående UUID-er, 0 nøkkelblokker, 0 API-nøkkel-/tokenmønstre skrevet ut som ekte verdier. 15 forekomster av den samme, allerede dokumenterte private LAN-adressen (`192.168.10.137`, AD-13) er ikke maskert, som i tidligere eksporter. Stiene ble maskert til `<prosjektmappe>`, `<bruker>` og `<midlertidig-mappe>`; filen fikk 11 færre linjer (21 379) etter sammenslåingen av de brutte stiene.

**Tilfelle 74s mønster gjenfunnet av testen selv, før commit — rutinen virket som tiltenkt (DR-9).** `uv run pytest tests/test_traceability.py -q` på den maskerte filen (kjørt før noe ble skrevet om funnet, slik tilfelle 74s anbefalte rutine sier) ga først 1 feilet: ni linjer siterte en tidligere samtale som selv beskrev den kjente Windows-stimønsteret (`C:\Users\` fulgt direkte av tre løse punktumtegn i stedet for et navn) i sin triggende form. Rettet ved å sette inn navn-plassholderen på alle stedene; `uv run pytest tests/test_traceability.py -q` ga deretter 32 bestått. Dette er fjerde gang samme mønster oppstår, men første gang det blir fanget av rutinen selv, før push, i stedet for av CI etterpå — bekrefter at læringspunktet fra tilfelle 74 fungerer. Ingen nytt KI-styringslogg-tilfelle er ført for dette; det er nøyaktig den anbefalte rutinen som gjorde jobben sin.

**Nøyaktig om stegene (ingen uriktig forenkling).** Råeksporten i prosjektroten ble først maskert i filen direkte (personvern-stiene over), ikke kopiert umaskert noe sted. En sikkerhetskopi av den *allerede maskerte* filen ble tatt i scratchpad-mappen før det videre arbeidet (aldri en umaskert kopi), kopiert til `.logs/mounia-03/sessions/endelig-leveransekontroll-2026-12-09.txt`, rettet der for det Windows-stimønsteret som er beskrevet over, og verifisert med testen. Deretter ble råeksporten i prosjektroten og sikkerhetskopien i scratchpad-mappen begge slettet, slik at kun den ferdig maskerte og testbekreftede filen i `.logs/mounia-03/sessions/` står igjen.

## 2026-12-09 – Lærerens offisielle avklaring, dokumentasjonsoppdatering og README-regresjonstest

**Oppdrag.** Brukeren meldte en offisiell avklaring fra læreren (kanalen er ikke oppgitt som Canvas eller WISEflow spesifikt) og ba om at relevant dokumentasjon, logger og åpne punkter oppdateres, at de tidligere anbefalte README-rettingene godkjennes, og at ingen påstand om manuell verifisering av Windows eller andre nettlesere/skjermbredder gjøres. Alt under er **oppgitt av brukeren**, ikke selv kontrollert av Claude mot Canvas, WISEflow eller en e-post/meldingstjeneste — ført som brukerens opplysning, i tråd med etablert praksis.

**Avklaringens innhold, ført ordrett i betydning.** Innleveringsfrist 15. desember 2026. Kodebasen skal kun ligge på GitHub (ingen publisering). **Læreren oppretter innleveringstaggen selv — gruppen skal ikke gjøre det.** Refleksjonsrapporten (del 2) leveres som Markdown i WISEflow, ikke Canvas, skal være personlig og skrevet med brukerens egne ord. Kodebasen teller 70 % og refleksjonsrapporten 30 % av karakteren, **etter brukerens egen tolkning** av lærerens melding — ikke hevdet som et direkte sitat. Publisering av applikasjonen er bekreftet unødvendig og gir ingen fordel (bekrefter DR-10, allerede besluttet 19. november 2026). API-nøkler skal ikke lastes opp; eventuelle nødvendige nøkler skal bare dokumenteres (appen trenger uansett ingen, se README «Nøkler og hemmeligheter»). Applikasjonen vurderes særlig mot PRD-kravene.

**Dokumentasjon oppdatert:** `docs/statustabell.md` («Innleveringsfristen», nytt tillegg 9. desember), `docs/sporbarhet.md` («Ikke verifisert», nytt tillegg 9. desember), `.logs/mounia-03/issues.md` (tre punkter oppdatert: README-gapet og innleveringstaggen lukket med `[x]`, forelesningsspørsmålene delvis besvart — sensors operativsystem/Docker og «proposal» er fortsatt ubesvart).

**README-rettingen: allerede gjort, funnet ved en kildekontroll, ikke bygget på nytt (tilfelle 76).** Før bygging startet, viste `git log -S` mot README.md at alle tre punktene fra det godkjente forbedringspunktet (Node.js bare nødvendig for seks tester, Linux ikke støttet lokalt, `runserver`-vinduet opptatt til Ctrl+C) allerede var skrevet inn i README 7. desember 2026, i commit `ab194c3` — et sideeffekt av Forbedring 3s README-omskriving for ikke-tekniske lesere, ett døgn etter at gapet ble funnet 6. desember. Ingen ny README-tekst var altså nødvendig. For å unngå at dette skjer upåaktet igjen, er det lagt til én regresjonstest, `tests/test_readme.py::test_the_readme_names_node_linux_and_that_runserver_keeps_the_terminal_busy`, som låser alle tre faktaene mot fremtidige utilsiktede fjerninger. Bygget direkte av hovedøkta, ikke via en underagent eller en full `bmad-build`-spesifikasjon — et bevisst, begrunnet avvik fra den vanlige bygge-via-underagent-rutinen, siden ingen designbeslutning var nødvendig: innholdet var allerede skrevet, godkjent og committet, bare uten en test som låste det. `uv run pytest tests/test_readme.py` ga 28 bestått (opp fra 27), Ruff grønn. Ført som [tilfelle 76 i KI-styringsloggen](ki-styringslogg.md#76-et-åpent-punkt-som-ba-om-en-retting-som-allerede-var-gjort-tre-dager-tidligere-funnet-ved-en-kildekontroll-9-desember-2026).

**Ingen påstand om manuell verifisering utover det som faktisk er gjort.** Som instruert: denne oppføringen og dokumentasjonsoppdateringene over påstår ikke at Windows, eller andre nettlesere eller skjermbredder enn de allerede dokumenterte, er manuelt verifisert. De kjente begrensningene i `docs/statustabell.md` og `issues.md` står uendret på dette punktet.

**Gjenbruk av tidligere testresultater.** Ingen full `uv run pytest`-kjøring var nødvendig for selve README-funnet (ingen produksjonskode endret); kun `tests/test_readme.py` ble kjørt direkte (28 bestått). `tests/test_traceability.py` og `tests/test_links_and_status.py` kjøres separat etter dokumentasjonsendringene, som i de foregående rundene.

**Gjenstående, uendret:** innleveringstaggen opprettes av læreren, ikke av gruppen (avklart, ikke en oppgave); forelesningsspørsmålene om sensors operativsystem/Docker og «proposal» er fortsatt ubesvart; refleksjonsrapporten (del 2) er ikke startet.
