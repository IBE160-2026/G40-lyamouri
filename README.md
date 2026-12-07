# Prognose

Prognose er en lokal nettapplikasjon som foreslår hvor mye en liten bedrift bør bestille av hvert produkt neste uke, ut fra bedriftens egen salgshistorikk. Dette er gruppeprosjektet til G40 i **IBE160 Programmering med KI** ved Høgskolen i Molde, høsten 2026 (15 studiepoeng).

**Start Prognose lokalt.** Du trenger Git, uv og Docker Desktop (se [Dette trenger du](#dette-trenger-du)). Stegene under viser nøyaktig hva du skal gjøre, også om du ikke har brukt et terminalvindu før.

**Steg 1.** Åpne programmet Docker Desktop: på macOS fra Launchpad eller mappa Programmer, på Windows fra Start-menyen. Vent til det viser et grønt ikon og ordet «Running» i vinduet, før du går videre til neste steg.

**Steg 2.** Åpne et terminalvindu: på macOS appen Terminal, som du finner med Spotlight (forstørrelsesglasset øverst til høyre, eller Cmd+Mellomrom) eller i Launchpad; på Windows appen PowerShell, som du finner ved å søke etter den i Start-menyen. Et terminalvindu er et eget vindu der du skriver eller limer inn tekstkommandoer og trykker Enter, i stedet for å klikke på knapper. Lim inn linjene under i vinduet, én linje om gangen, og trykk Enter etter hver av dem. Vent til vinduet viser en ny, tom linje igjen før du limer inn den neste:

```
git clone https://github.com/IBE160-2026/G40-lyamouri.git
cd G40-lyamouri
```

**Steg 3.** Lim inn disse fem kommandoene i samme vindu, på samme måte: én linje om gangen, Enter etter hver, og vent til vinduet viser en ny, tom linje igjen før du limer inn den neste. Hva hver av dem gjør, og hva du gjør om noe går galt, står i [Oppsett](#oppsett):

```
docker compose up -d --wait
uv sync --locked
uv run python src/manage.py migrate
uv run python src/manage.py load_seed
uv run python src/manage.py runserver --insecure
```

**Steg 4.** Vent til terminalvinduet viser linjen «Starting development server at». Åpne ikke nettadressen i nettleseren før den linjen har kommet. Vinduet er opptatt av denne kommandoen til du stopper den (se [Stopp og start igjen](#stopp-og-start-igjen)).

**Steg 5.** Åpne http://127.0.0.1:8000/ og logg inn som en testbedrift. Kundenummer og passord står i [Testbedrifter](#testbedrifter): `1001` og `testbedrift-a` for Testbedrift A.

**Versjon 1 er ikke publisert på nett.** Læreren avklarte 19. november 2026 på Canvas at publisering ikke er obligatorisk og at applikasjonen kan kjøres lokalt, så lenge README forklarer hvordan den startes og hvilke API-nøkler som trengs ([avklaringen](_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/avklaring-publisering-2026-11-19.md) er et sammendrag av beskjeden, ikke et sitat). Publiseringen på Vercel ble derfor tatt ut av versjon 1 (DR-10). Appen trenger ingen API-nøkkel (se [Nøkler og hemmeligheter](#nøkler-og-hemmeligheter)).

**Innhold**

- [Hva Prognose er og hvem det er for](#hva-prognose-er-og-hvem-det-er-for)
- [Avgrensning](#avgrensning)
- [Nøkler og hemmeligheter](#nøkler-og-hemmeligheter)
- [Dette trenger du](#dette-trenger-du)
- [Oppsett](#oppsett)
- [Testbedrifter](#testbedrifter)
- [Prøv selv](#prøv-selv)
- [Testproduktene](#testproduktene)
- [Tester](#tester)
- [Testede skjermer og nettlesere](#testede-skjermer-og-nettlesere)
- [Mapper og dokumenter](#mapper-og-dokumenter)
- [Åpne punkter](#åpne-punkter)
- [Begrensninger](#begrensninger)
- [Medlemmer](#medlemmer)
- [Veiviser for sensor: bevis for hvert av de sju kriteriene](docs/README.md)

## Hva Prognose er og hvem det er for

Prognose er for innkjøpsansvarlig i en liten bedrift som skal bestemme hva som skal bestilles før ukemøtet på mandag. Etter innlogging med kundenummer og passord ser bedriften bare sine egne produkter. For hvert produkt regner Prognose ut en prognose for de neste tre ukene med glidende gjennomsnitt eller eksponentiell glatting, viser et optimistisk, et normalt og et pessimistisk scenario, og gjør den normale prognosen om til en foreslått bestillingsmengde: prognosen pluss sikkerhetsmargin minus lager. Prognose foreslår, og innkjøpsansvarlig bestemmer. Appen bestiller ingenting.

Prognose sier også når en prognose ikke bør stoles på. Utsolgte uker holdes utenfor, uvanlig høyt salg varsles, og hvert produkt har et tillitsmerke («lav», «middels» eller «høy») med en forklaring. Tallene kommer fra faste regler som du kan regne etter for hånd, og hvert produkt får en forklaring på norsk bygd av maler. Ingen språkmodell lager tallene.

Skjermbildene er appens egne sider, tegnet med Djangos testklient mot en egen database med testdataene og standardinnstillingene, med det ekte stilarket og scriptet, og tatt med Chrome uten vindu. De er ikke tatt fra en kjørende server i en nettleser.

![Innloggingssiden med feltene Kundenummer og Passord og knappen Logg inn.](docs/skjermbilder/innlogging.png)

![Produktoversikten for Testbedrift A, med «Denne uken»: 4 produkter bør bestilles snart, 31 enheter foreslått, 1 produkt uten prognose og 4 produkter med varsel, og produktlisten til venstre.](docs/skjermbilder/produktoversikt.png)

![Produktsiden for Strøsand 25 kg: foreslått bestillingsmengde 11, tillitsmerket Middels med to varsler, og diagrammet over salgshistorikken og prognosen for de neste tre ukene.](docs/skjermbilder/produktskjerm-strosand-25-kg.png)

Det finnes ingen skjermopptak. Det er valgfritt i kravene, og gruppen har ikke laget det.

## Avgrensning

Prognose er bare modul 4.1 «Prognoser og Demand Management» av forslaget «KI-støttet MRP II». Stykklister (BOM), produksjonsplanlegging, de andre MRP II-modulene og leverandørintegrasjon er utenfor, sammen med virkelige bestillinger, markeds- og kampanjedata i sanntid, innkommende kundeordrer, avansert maskinlæring og sikkerhetsløsninger på bedriftsnivå. Avgrensningen står i [Product Brief](_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/brief.md), [§1](_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/brief.md#1-project-description) og [§8](_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/brief.md#8-scope). Læreren skrev i [tilbakemeldingen på briefen](_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/tilbakemelding-product-brief.md): «Avgrensningen er klok.» og, om grunnen: «Det gjør et vanskelig forslag mulig å gjennomføre for én person.» Det er lærerens vurdering, ikke en godkjenning av prosjektet.

Gruppens eget forslag til oppgaven ligger ikke i repoet. Product Brief er derfor grunnlaget for avgrensningen her.

## Nøkler og hemmeligheter

- Prognose trenger ingen API-nøkkel, betalt tjeneste eller tredjepartskonto. Den valgfrie språkmodellen (FR-28) er ikke bygd, og trenger heller ingen nøkkel.
- Alle variablene i [`.env.example`](.env.example) er valgfrie, og ingen av dem trengs for oppsettet. Fila forklarer hver av dem.
- `load_seed` lager nøkkelen som signerer øktene, i fila `.secret_key` i prosjektmappa, når fila mangler. En nøkkel som finnes, endres aldri. Git ignorerer fila, så nøkkelen kommer aldri inn i repoet. Er fila tom, stopper `load_seed` og ber deg slette den og kjøre kommandoen på nytt. På macOS kan bare du lese fila. På Windows avhenger det av mappa hvem som kan lese den, så bruker flere samme PC, bør du klone repoet i din egen brukermappe, `C:\Users\<navn>`. Da kan bare du, SYSTEM og administratorene lese den, og `icacls .secret_key` viser hvem som har tilgang. Mangler fila når appen starter, får hver start av serveren en ny nøkkel, og du må logge inn på nytt.
- Den lokale databasen har ikke passord. Den tar bare imot tilkoblinger fra din egen maskin, på 127.0.0.1:15432, men der kan alle brukere av maskinen koble seg til. Prognose er derfor laget for én bruker per maskin. Appen svarer bare på 127.0.0.1, bortsett fra under den valgfrie [telefontesten](#test-på-en-ekte-telefon-over-lokalnettet), da den bare svarer på adressen som testes.
- Bruker du en egen database med passord (se [Har du allerede PostgreSQL 18?](#har-du-allerede-postgresql-18)), er adressen i `DATABASE_URL` hemmelig. Den skal ikke i repoet.

## Dette trenger du

| Program | Minste versjon | Testet med | Merknad |
|---|---|---|---|
| Git | ingen minstekrav satt | 2.39.5 | for å klone repoet |
| uv | 0.12.13 ([installasjon](https://docs.astral.sh/uv/getting-started/installation/)) | 0.12.13 | uv installerer selv Python 3.13 for prosjektet hvis maskinen mangler det |
| Docker Desktop | 4.99.0 ([nedlasting](https://www.docker.com/products/docker-desktop/)) | 4.99.0 med Compose v5.7.0 | må være startet. Gratis for personlig bruk og utdanning. Versjon 4.99.0 krever macOS 14 eller nyere |
| PostgreSQL 18 | 18 | 18.7 | kommer fra `compose.yaml` som en Docker-image, så du installerer den ikke selv |

De «minste» versjonene er de testede: uv og Docker Desktop er ikke testet med eldre versjoner enn 0.12.13 og 4.99.0. Git har ikke noe oppgitt minstekrav og er bare testet med 2.39.5.

**Plattformer.** Prognose støtter macOS på Apple silicon eller Intel, og Windows 10 22H2 eller Windows 11 23H2 på x64. Windows på ARM støttes ikke i versjon 1, fordi databasedriveren psycopg ikke har en ferdig pakke for det. Linux støttes ikke for lokal bruk i versjon 1: det kjører bare i CI (se [Tester](#tester)), og gruppen har aldri startet Prognose manuelt på Linux eller prøvd oppsettet over der.

Hele oppsettet er testet på macOS med Apple M1, også oppstart uten nett med Docker Desktop helt avsluttet (se [QA-loggen](docs/qa-logg.md)). På macOS trenger Prognose derfor ikke nett etter første oppsett, fordi Docker-imaget, Python og pakkene da ligger på maskinen. På Windows er oppsettet med Docker Desktop og oppstart uten nett ikke testet, fordi gruppen ikke har en Windows x64-PC der uv og Docker Desktop kan installeres.

**Windows.** Docker Desktop trenger i tillegg, etter [Dockers egne krav](https://docs.docker.com/desktop/setup/install/windows-install/) (lest 1. desember 2026):

- WSL 2, versjon 2.1.5 eller nyere (`wsl --version` viser versjonen, `wsl --update` oppdaterer),
- 8 GB RAM og maskinvarevirtualisering slått på i BIOS/UEFI,
- Windows 10 22H2 (build 19045) eller Windows 11 23H2 (build 22631) eller nyere, i utgavene Pro, Enterprise eller Education. Dockers kravliste nevner Pro, Enterprise og Education, mens samme side sier at Home bare kjører Linux-containere. Gruppen har ikke prøvd Home.
- Kravet over står som skrevet, men bare macOS er testet. Docker støtter Docker Desktop bare på Windows-versjoner som Microsoft fortsatt oppdaterer. Windows 10 22H2 er forbi den perioden, så Windows 11 er det trygge valget. Gruppen har ikke endret plattformkravet (forslaget er ført i [`.logs/mounia-03/issues.md`](.logs/mounia-03/issues.md)).
- Åpne et nytt PowerShell-vindu etter installasjonen, og start maskinen på nytt hvis Docker Desktop ber om det, så PowerShell finner `uv` og `docker`.
- Starter ikke Docker Desktop: sjekk at virtualisering er slått på i BIOS/UEFI, at `wsl --version` viser 2.1.5 eller nyere, og start maskinen på nytt. Dette er fra Dockers dokumentasjon og er **ikke prøvd**, fordi gruppen ikke har en Windows x64-PC der Docker Desktop kan installeres.

**macOS.** Svarer Terminal `command not found: docker`, ligger verktøyene i `~/.docker/bin`. Velg da **System** under Docker Desktop → Settings → Advanced, eller legg mappa til i PATH med `echo 'export PATH="$HOME/.docker/bin:$PATH"' >> ~/.zprofile` (bruker du bash, `~/.bash_profile`) og åpne et nytt Terminal-vindu. Meldingen er gjenskapt 1. desember 2026 (se [QA-loggen](docs/qa-logg.md)).

**Hvor lang tid tar oppsettet?** Kravet er at en testbedrift er innlogget innen 15 minutter fra `git clone`, når Git, uv og Docker Desktop er installert. Målt 1. desember 2026 fra en ny `git clone` av `main` på macOS 15.6.1 (Apple M1), med de fem kommandoene over:

| Kommando | Tid |
|---|---|
| `git clone` | 1,3 s |
| `docker compose up -d --wait` | 2,9 s |
| `uv sync --locked` | 0,9 s |
| `migrate` | 2,9 s |
| `load_seed` | 0,4 s |
| `runserver --insecure` til innlogging som 1001 | under 4 s |

Fra start av `git clone` til innlogget som 1001 gikk det 30 sekunder, og 8,4 sekunder av det er `git clone` pluss de fire kommandoene før `runserver` (1,3 + 2,9 + 0,9 + 2,9 + 0,4), uten `runserver`. Resten var pausene mellom kommandoene. Det er én kjøring på én maskin, målt på `main`, der kommandoene er de samme som i denne README. Kjøringen ble gjort av Claude Code (en KI-agent), ikke av en person som bare følger README. En uavhengig person har ikke gjort testen; brukeren godtok klonetesten i stedet 1. desember 2026. Målingen har tre forbehold:

- Docker-imaget lå på maskinen fra før. Første gang laster Docker ned PostgreSQL-imaget, og det trenger nett. Nedlastingen (167 MB) tok 17 sekunder da den ble målt 17. november 2026, så tiden avhenger av nettet ditt.
- uv brukte en tom pakkebuffer, så pakkene ble hentet fra nettet. Python 3.13 lå på maskinen fra før, så nedlasting av Python er ikke målt.
- Tiden for å installere uv og Docker Desktop, og størrelsen på nedlastingen av Docker Desktop, er ikke målt. Oppsettet på Windows med Docker Desktop er ikke testet (se [Begrensninger](#begrensninger)).

## Oppsett

De fem kommandoene står øverst i README. Kommandoene er de samme i Terminal på macOS og i PowerShell på Windows. Ingen av dem krever at du aktiverer et virtuelt miljø, lager en `.env`-fil, skaffer en nøkkel eller redigerer en fil.

1. `docker compose up -d --wait` starter databasen og venter til den er klar. Første gang laster Docker ned PostgreSQL-imaget.
2. `uv sync --locked` installerer Python 3.13 hvis det mangler, og de nøyaktige pakkeversjonene i `uv.lock`.
3. `migrate` lager tabellene i databasen.
4. `load_seed` lager nøkkelen som signerer øktene (se [Nøkler og hemmeligheter](#nøkler-og-hemmeligheter)) og laster de to testbedriftene inn i den tomme databasen (se [Testbedrifter](#testbedrifter)).
5. `runserver --insecure` starter Prognose. `--insecure` lar utviklingsserveren levere appens statiske filer, som stilark, selv om feilsøkingsmodus er av. Det åpner ikke appen for andre maskiner. Vinduet der kommandoen kjører, er opptatt av den til du trykker Ctrl+C (se [Stopp og start igjen](#stopp-og-start-igjen)); skal du gjøre noe annet i terminalen i mellomtiden, for eksempel kjøre en kommando til, åpner du et nytt terminalvindu.

### Stopp og start igjen

- **Stopp appen:** trykk Ctrl+C i vinduet der `runserver` kjører. Start den igjen med den femte kommandoen.
- **Stopp databasen:** `docker compose stop`. Dataene og innstillingene ligger igjen. Start databasen igjen med `docker compose up -d --wait`. Databasen starter også av seg selv når Docker Desktop starter, til du stopper den.
- `docker compose down` fjerner databasecontaineren, men dataene ligger igjen i volumet og er der etter neste `docker compose up -d --wait`.
- `docker compose down -v` sletter også volumet med databasen. Da må du kjøre `migrate` og `load_seed` på nytt.

Er en `DATABASE_URL` eksportert i terminalen, for eksempel for et annet prosjekt, bruker Prognose og testene den databasen i stedet for databasen fra `compose.yaml`, og pytest lager og sletter da testdatabasen sin der. Fjern variabelen først, med `unset DATABASE_URL` i Terminal på macOS eller `Remove-Item Env:DATABASE_URL` i PowerShell.

### Når noe går galt

Hver feil er merket med om gruppen har gjenskapt den. Meldingene er fra macOS 15.6.1 den 1. desember 2026. PowerShell ordlegger dem annerledes, rettingene er de samme, og gruppen har ikke sett meldingene på Windows.

| Problem | Hva du ser | Slik fikser du det | Gjenskapt |
|---|---|---|---|
| Docker Desktop er ikke startet | `docker compose up -d --wait` svarer `failed to connect to the docker API at …; check if the path is correct and if the daemon is running` | Start Docker Desktop, vent til den sier at den kjører, og kjør kommandoen på nytt | **Nei.** Meldingen er laget med en feil adresse til Docker, ikke med Docker Desktop avsluttet |
| Databasen er ikke startet | Appen viser siden «Prognose får ikke kontakt med databasen», og `migrate` slutter med `OperationalError: connection failed: connection to server at "127.0.0.1", port 15432 failed: could not receive data from server: Connection refused` | Kjør `docker compose up -d --wait`, og prøv igjen | Ja, for appens side og for `migrate`. `load_seed` er ikke kjørt med databasen stoppet |
| Port 15432 er i bruk | `docker compose up -d --wait` svarer `Bind for 127.0.0.1:15432 failed: port is already allocated` | Noe annet bruker porten, ofte databasen til en annen klon av Prognose. Stopp den med `docker compose stop` i den andre mappa, eller finn den med `docker ps` | Ja, med to databaser |
| Port 8000 er i bruk | `runserver` svarer `Error: That port is already in use.` | Stopp programmet som bruker porten (ofte en annen `runserver`, med Ctrl+C), eller start Prognose på en annen port, for eksempel `uv run python src/manage.py runserver --insecure 8001`, og åpne http://127.0.0.1:8001/ | Ja, begge delene |
| `DisallowedHost` | Nettleseren viser «Noe gikk galt, og siden kunne ikke vises», og terminalen viser `DisallowedHost: Invalid HTTP_HOST header` | Du åpnet appen med en annen adresse enn 127.0.0.1 eller localhost. Åpne http://127.0.0.1:8000/, eller sett `PROGNOSE_LAN_HOST` for telefontesten (se under) | Ja, med en annen adresse i vertsfeltet |
| `uv` eller `docker` finnes ikke | `command not found` | Installer programmet, og åpne et nytt terminalvindu (se [Dette trenger du](#dette-trenger-du)) | Ja, for `docker` på macOS |

### Har du allerede PostgreSQL 18?

Da kan du hoppe over Docker. Lag en tom database, og sett `DATABASE_URL` før de fire siste kommandoene: `export DATABASE_URL=postgresql://bruker@127.0.0.1:5432/prognose` i Terminal på macOS, eller `$env:DATABASE_URL = "postgresql://bruker@127.0.0.1:5432/prognose"` i PowerShell. Spesialtegn i brukernavnet, passordet og databasenavnet må prosentkodes (se [`.env.example`](.env.example)). Databasebrukeren må kunne lage databaser for å kjøre testene. Denne veien er bare testet av Windows-jobben i GitHub Actions ([`.github/workflows/windows-setup.yml`](.github/workflows/windows-setup.yml)), som bruker PostgreSQL på GitHubs egen Windows-maskin. Jobben kjører på GitHubs Windows Server 2025 x64-maskin for hver pull request som endrer koden eller avhengighetene, og ikke på Windows 10 eller 11. Gruppen har ikke prøvd den for hånd.

### Test på en ekte telefon over lokalnettet

Dette er bare for den manuelle testen av telefonvisningen (NFR-6), og trengs ikke for å bruke Prognose. Maskinen og telefonen må være på samme private nettverk som du stoler på: appen bruker vanlig HTTP, så passordet og øktinformasjonskapselen går ukryptert over nettverket. Testpassordene er offentlige og gjelder bare testdataene. Telefonen og maskinen får hver sin økt, siden adressen er en annen enn 127.0.0.1.

`PROGNOSE_LAN_HOST` er maskinens egen IPv4-adresse på det private nettverket. Uten den godtar Prognose bare `127.0.0.1` og `localhost` (Djangos `ALLOWED_HOSTS`, AD-13). Variabelen legger til akkurat den ene adressen, og den må være satt når serveren starter. En adresse som ikke er privat (10.x.x.x, 172.16.x.x til 172.31.x.x eller 192.168.x.x), og `*`, avvises med en feilmelding. Åpner du `http://<adressen>:8000/` på telefonen uten at variabelen var satt ved oppstart, får du `DisallowedHost` (se tabellen over). Stopp da serveren og start den på nytt som i steg 2. Adressen kan endre seg når maskinen kobler til nettverket på nytt, så sjekk den hver gang.

1. Finn maskinens IPv4-adresse på det private nettverket, for eksempel `192.168.1.20`.
2. Start appen i et nytt terminalvindu med adressen som vert: `PROGNOSE_LAN_HOST=192.168.1.20 uv run python src/manage.py runserver --insecure 192.168.1.20:8000` (i PowerShell: `$env:PROGNOSE_LAN_HOST = "192.168.1.20"` og så `uv run python src/manage.py runserver --insecure 192.168.1.20:8000`). Serveren lytter da bare på den adressen og ikke på alle nettverkskort (ikke `0.0.0.0`), og svarer ikke lenger på 127.0.0.1 på samme maskin. Feilsøkingsmodus er av, og databasen svarer fortsatt bare på 127.0.0.1.
3. Åpne `http://192.168.1.20:8000/` i Safari på telefonen og logg inn som hver testbedrift.
4. Stopp appen med Ctrl+C og fjern variabelen etterpå (`Remove-Item Env:PROGNOSE_LAN_HOST` i PowerShell, eller lukk terminalvinduet på macOS).

## Testbedrifter

Prognose har to syntetiske testbedrifter, uten virkelige data. Dataene lages av en generator som gir de samme filene hver gang, og ligger i [`data/seed/`](data/seed/). [`data/README.md`](data/README.md) forklarer skjemaet, produktene og mønstrene. Filene har bare passordhasher, så passordene står her. De gjelder bare for disse testdataene på din egen maskin, og skal ikke brukes noe annet sted:

| Bedrift | Kundenummer | Passord |
|---|---|---|
| Testbedrift A | 1001 | `testbedrift-a` |
| Testbedrift B | 1002 | `testbedrift-b` |

Generatoren kjøres med `uv run python data/generate_seed.py`, og den skriver de samme filene hver gang. Dataene lastes inn i databasen med `uv run python src/manage.py load_seed`.

`load_seed` sjekker først alle filene i `data/seed/`: skjemaversjonen, at hver uke har et helt tall på 0 eller mer, at alle produktene i en bedrift slutter samme uke, og at passordfeltet er en hash og ikke et passord. Er en fil feil, laster og sletter kommandoen ingenting og sier hva som er galt. Deretter lager den bedriftene med produkter, salgsuker og innstillinger, med standardverdiene fra FR-20.

- **Ikke tom database:** `load_seed` stopper med en melding og endrer ingenting. Den sletter og overskriver aldri data på egen hånd.
- **Tilbake til testdataene:** `uv run python src/manage.py load_seed --reset` sletter alle bedrifter med produkter, salgsuker og innstillinger og alle økter, og laster testdataene på nytt, uten duplikater. Et `--reset` nullstiller derfor også innstillingene og de justerte mengdene, som ligger i øktene. Kommandoen ber deg skrive `nullstill`. Skriver du noe annet, endres ingenting. Ingen annen kommando eller bygging kjører `--reset`, og `.secret_key` beholdes.
- **Ingen produkter i listen:** ser du «Ingen data er lastet inn. Kjør uv run python src/manage.py load_seed som står i README.», har bedriften ingen produkter. `load_seed` kan bare kjøres i en tom database, så er databasen ikke tom, er `load_seed --reset` veien tilbake til testdataene.

### Logg inn og logg ut

Åpne http://127.0.0.1:8000/ og skriv inn kundenummeret og passordet fra tabellen over, for eksempel `1001` og `testbedrift-a`. Du kommer til produktoversikten med bare den bedriftens produkter. På en bred skjerm står listen til venstre og «Denne uken» til høyre, og på en smal skjerm kommer «Denne uken» først. Feltet «Søk i produktene» søker på varenummer eller del av navnet. Et produkt åpner produktsiden med bestillingsforslaget, tillitsmerket, diagrammet, utregningen og nederst «Forklaring», en kort tekst på norsk om hvordan prognosen og bestillingsmengden ble til. Teksten skrives av maler fra tallene i beregningen, uten språkmodell. «Logg ut» avslutter økten. Feil kundenummer eller passord gir den samme meldingen, uten å si hvilket av dem som er feil. Alle andre sider krever innlogging.

Appen virker uten JavaScript. Et lite script (`app.js`) gjør den bare behageligere: listen filtreres mens du skriver, ↑ og ↓ flytter mellom produktene, rulleposisjonen i listen huskes, et langt diagram åpner ved de nyeste ukene, Tilbake etter utlogging laster siden på nytt i Safari, og bryteren for uvanlige uker sender endringen med en gang.

Innloggingen bruker en økt som ligger i databasen. Nøkkelen i `.secret_key` signerer økten, så fila må finnes før du starter appen (`load_seed` lager den).

### Endre innstillinger

Knappen «Endre innstillinger» i innstillingslinjen, øverst på alle sidene etter innloggingen, åpner `/innstillinger/`. Siden har ett felt for hver innstilling med dens tillatte verdier: «Prognosemetode» (glidende gjennomsnitt eller eksponentiell glatting), «Vindu» (2–12 uker), «Glattingsfaktor» (0,1–0,9), «Scenarioprosent» (0–50 %), «Sikkerhetsmargin» (0–100 %) og «Uvanlige uker» (tas med eller holdes utenfor). Endringen gjelder alle bedriftens produkter. «Lagre» lagrer innstillingene for den innloggede bedriften og går tilbake til siden du kom fra, og «Avbryt» går tilbake uten å endre noe. Innstillingene ligger igjen etter at du logger ut og inn, og etter at databasen er stoppet og startet.

Etter lagringen viser siden du kom tilbake til en bekreftelse øverst i produktområdet, én gang: «Innstillingen er endret: sikkerhetsmargin er nå 50 %.» (flere endringer i én lagring gir «Innstillingene er endret: …», og en lagring uten endring gir «Ingen innstillinger er endret.»). På produktsiden følger én linje med den gamle og den nye verdien, for eksempel «Foreslått bestillingsmengde: 11 → 17». Linjen står med verdien innstillingen påvirker: grunnprognosen for metoden, vinduet, glattingsfaktoren og uvanlige uker, optimistisk og pessimistisk scenario for scenarioprosenten og foreslått bestillingsmengde for sikkerhetsmargin. «(uendret)» står når verdien er lik slik den vises, og «–» står der produktet mangler en prognose. Fra oversikten, som ikke har noe produkt, står bare setningen. Bekreftelsen regnes ut på nytt fra dataene og lagres ikke: bare innstillingene fra før lagringen ligger en kort tid i økta (høyst ti minutter).

- Tallfeltene tar både desimalkomma og desimalpunktum (`0,3` og `0.3`), og `10,0` regnes som `10`. En verdi utenfor grensene, et felt som er tomt eller ikke er et tall, og en desimal som innstillingen ikke kan ha (for eksempel `3,5` uker), avvises med en melding over feltet. Da lagres ingenting, og de forrige innstillingene gjelder fortsatt.
- Vinduet brukes bare med glidende gjennomsnitt, og glattingsfaktoren bare med eksponentiell glatting. Feltet som ikke brukes, er grått og har teksten «Ikke i bruk med …», og det beholder verdien sin; en verdi som står igjen i det, blir ignorert og ikke avvist. Når nettleseren kjører skriptet, slås feltet som den valgte metoden bruker, på med en gang, så metoden og innstillingen lagres sammen. Er skriptet slått av, må metoden lagres først og feltet endres i en ny lagring.

**Bryteren for uvanlige uker.** På produktsiden står en bryter under diagrammets forklaring («Uvanlige uker tas med.» eller «Uvanlige uker holdes utenfor.»), med teksten «Endringen gjelder alle produkter i bedriften.». Den setter samme innstilling som «Uvanlige uker» på `/innstillinger/`, men bare den, og går tilbake til samme produkt med bekreftelsen over. Diagrammet merker de uvanlige ukene uansett, varselet endrer ordlyd («holdt utenfor») men kommer ikke og forsvinner ikke, og «Prognoseutregning» lister de utelatte ukene og antall uker brukt. Bryteren sender alltid tilstanden den står i, ikke «bytt», så en dobbel innsending, en oppdatering eller Tilbake gir samme resultat. Uten scriptet står «Lagre» ved siden av bryteren og sender den. Hele kjerneflyten (logg inn, åpne et produkt, endre metode, sikkerhetsmargin og uvanlige uker og se hver berørte verdi endre seg, SM-3) kjøres av `tests/test_core_flow.py`.

## Prøv selv

Disse åtte stegene følger brukerreisen UJ-1 i [EXPERIENCE.md](_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/EXPERIENCE.md) (Flow 1). Du trenger en kjørende app og en database med friske testdata.

1. **Logg inn og sjekk innstillingene.** Logg inn som `1001` med `testbedrift-a`. Innstillingslinjen øverst skal vise «Glidende gjennomsnitt, 3 uker», «Scenarioprosent 10 %», «Sikkerhetsmargin 10 %» og «Uvanlige uker: tas med». Vises noe annet, har noen endret innstillingene. Sett dem tilbake med «Endre innstillinger» (glidende gjennomsnitt, vindu 3, scenarioprosent 10, sikkerhetsmargin 10, uvanlige uker tas med), eller kjør `load_seed --reset` (se [Testbedrifter](#testbedrifter)). Tallene under gjelder standardinnstillingene.
2. **Se hva som haster.** Produktoversikten åpner med «Denne uken»: 4 produkter bør bestilles snart, 31 enheter er foreslått, 1 produkt er uten prognose og 4 produkter har varsel. Listen har «Bestill snart» øverst, med lavest uker dekning først (UJ-1, steg 1).
3. **Åpne Strøsand 25 kg.** Skriv «Strøsand» i søkefeltet og åpne produktet. Uten å rulle ser du foreslått bestillingsmengde 11, tillitsmerket «Middels» og to varsler: «Uke 38 og 39: utsolgt, holdt utenfor beregningen.» og «Uke 42: uvanlig høyt salg (31), tatt med i beregningen.» Diagrammet viser hullet i uke 38 og 39 og toppen i uke 42 (steg 2 og 3).
4. **Kontroller utregningen.** Under «Slik er tallene regnet ut» står «Glidende gjennomsnitt, 3 uker: (16 + 12 + 15) / 3 = 14,3», og bestillingsregnestykket ender på 11. Les «Forklaring» nederst (steg 3). Samme tall står i [referanseregnearket](reference/reference-examples.xlsx): Strøsand 25 kg har grunnprognose 14,333 og foreslått bestillingsmengde 11 i arket `products`.
5. **Slå uvanlige uker av.** Åpne «Impregnert planke 48×98 mm, 3 m» (10025, bygd fra eksempel E8) og slå av bryteren under diagrammet. Bekreftelsen viser «Grunnprognose: 41,0 → 21,3». Slå bryteren på igjen, så står det «21,3 → 41,0» (steg 4). Regnearket har 41 og 21,333 for E8 med uvanlige uker tatt med og holdt utenfor. På Strøsand 25 kg gir den samme bryteren «14,3 → 14,3 (uendret)», fordi uke 42 ligger utenfor de tre ukene prognosen bruker.
6. **Endre sikkerhetsmarginen.** Åpne «Endre innstillinger», sett «Sikkerhetsmargin» til 50 og lagre på Strøsand 25 kg. Bekreftelsen viser «Foreslått bestillingsmengde: 11 → 17». Sett den tilbake til 10.
7. **Se at bedriftene er adskilt.** Logg ut, logg inn som `1002` med `testbedrift-b`, og se at bare Testbedrift Bs produkter (varenummer fra 20001) vises.
8. **Sammenlign med resten av regnearket.** Hvert produkt i den første [tabellen under](#testproduktene) har sitt eksempel i regnearket, og prognosen og tillitsmerket på skjermen skal stemme med det.

UJ-1 har to steg til som ikke er bygd: å godta eller justere en bestillingsmengde (steg 5, FR-29) og den samlede bestillingsoversikten (steg 6, FR-30). Begge er bør-ha, og står i [Begrensninger](#begrensninger).

## Testproduktene

Produktene under er laget for å vise én regel, ett varsel eller ett tillitsmerke hver. De første 11 har serie og lager fra [referanseregnearket](reference/reference-examples.xlsx), og arket `products` har de forventede resultatene. Regelnumrene (R-n) står i [PRD-en](_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/prd.md) (§5), og eksemplene (E-n) i regnearket. Varselet «nytt nivå» vises som markør i diagrammet, men har ennå ingen egen varseltekst på produktsiden (FR-17b, ikke bygd).

| Varenr. | Produkt | Bedrift | Regler | Varsler | Tillitsmerke | Eksempler |
|---|---|---|---|---|---|---|
| 10012 | Strøsand 25 kg | A | R-3, R-7, R-8, R-9, R-12 | utsolgte uker, uvanlige uker | middels | E1, E3, E4, E13 |
| 10025 | Impregnert planke 48×98 mm, 3 m | A | R-2, R-10 | uvanlige uker | lav | E8 |
| 20001 | Plantejord 20 l | B | R-3, R-4, R-7, R-8, R-9 | ingen | lav | E1, E2, E3, E4 |
| 20002 | Plengjødsel 10 kg | B | R-1 til R-3, R-4, R-16 | utsolgte uker | lav | E7, E17, E29 a |
| 20003 | Hageslange 25 m | B | R-11 | nytt nivå | lav | E9 |
| 20004 | Frøpose gulrot | B | R-10 | ingen | lav | E10 |
| 20005 | Terrakottapotte 30 cm | B | R-10, R-11 | uvanlige uker, nytt nivå | lav | E15 |
| 20006 | Vannkanne 10 l | B | R-1, R-11 | utsolgte uker, nytt nivå | lav | E16 |
| 20007 | Sagblad 250 mm | B | R-10 | ingen | lav | E18 a |
| 20008 | Hagesaks | B | R-10 | uvanlige uker | lav | E18 b |
| 20009 | Kompostbeholder | B | R-10 | utsolgte uker, uvanlige uker | lav | E19 |

Generatoren lager resten av produktene, og produktene under viser tillitsmerkene «høy», «middels» og «lav» og noen mønstre ([`data/README.md`](data/README.md) har alle mønstrene). Disse har ikke noe eksempel i regnearket. Verdiene er regnet ut av kjernen.

| Varenr. | Produkt | Bedrift | Mønster | Varsler | Tillitsmerke |
|---|---|---|---|---|---|
| 10007 | Isskrape | A | Historikk for «høy» | ingen | høy |
| 10031 | Lyspære LED E27 9 W | A | Historikk for «høy» | ingen | høy |
| 10001 | Malertape 25 mm | A | Lager som dekker neste uke | ingen | høy |
| 10004 | Skruer 4×40 mm, 200 stk. | A | Nytt nivå | nytt nivå | middels |
| 10019 | Tetningslist 6 m | A | 12 til 103 gyldige uker | ingen | middels |
| 10040 | Snøskuffe aluminium | A | Færre enn 3 gyldige uker | for få data | lav |

## Tester

Testene bruker den lokale PostgreSQL-serveren, så start den først med `docker compose up -d --wait`. pytest lager sin egen testdatabase, `test_prognose`, på den samme serveren og sletter den etterpå, så appens data blir ikke rørt. Databasebrukeren må derfor ha rett til å lage databaser, og det har brukeren `prognose` fra `compose.yaml`. Kjør så:

```
uv run pytest
uv run ruff check
uv run ruff format --check
```

- `uv run pytest` kjører alle testene. Forventet resultat er at siste linje bare melder `passed`, uten `failed`, `error` eller `skipped`. En test hoppes bare over når den mangler et verktøy: testen av `compose.yaml` hvis `docker` ikke finnes i PATH, testene av `.gitignore` og av mappene i denne README utenfor en git-klone, og seks tester (fem i `test_app_shell.py`, én i `test_settings_page.py`) hvis `node` (Node.js) ikke finnes i PATH. Node.js trengs ikke for å starte eller bruke selve appen, bare for disse seks testene, som kjører appens script (`app.js`) med Node for å sjekke det uten en nettleser. Mangler `node` lokalt, hopper disse seks testene over i stedet for å feile; mangler `node` derimot i GitHub Actions' kjøring, feiler de i stedet for å hoppe over. Da melder siste linje også `skipped`, og den sjekken er ikke gjort på den maskinen. Uten `docker` i PATH hoppes altså testen av `compose.yaml` over: ved story 4.4 ga en lokal kjøring uten `docker` i PATH 1954 `passed` og 1 `skipped`, mens GitHub Actions ga 1955 `passed` og ingen `skipped` (se [Testresultater](docs/qa-logg.md#testresultater-dr-2-dr-7) i QA-loggen).
- `uv run ruff check` sjekker kodestilen i alle Python-filene i repoet, unntatt de genererte migreringene og skriptene som BMAD (`_bmad/`) og Claude Code (`.claude/`) har med seg, og skal svare `All checks passed!`.
- `uv run ruff format --check` sjekker formateringen av de samme filene og skal svare at alle er formatert (`files already formatted`).

Fasiten for testene er referanseregnearket [`reference/reference-examples.xlsx`](reference/reference-examples.xlsx), med referanseeksemplene fra PRD-en og de forventede verdiene for regeltestproduktene. [`reference/README.md`](reference/README.md) forklarer arkene og hvordan verdiene er kontrollert.

GitHub Actions kjører de samme kommandoene på Linux for hver pull request og hver push til `main`, etter `uv sync --locked` og med databasen fra `compose.yaml` ([`.github/workflows/ci.yml`](.github/workflows/ci.yml), kjøringene ligger under [Actions](https://github.com/IBE160-2026/G40-lyamouri/actions)). Gruppen fletter en pull request først når kjøringen på dens siste commit har bestått, og kjører den på nytt hvis `main` har endret seg siden. Det er gruppens rutine. GitHub håndhever den ikke, fordi gruppen ikke har admin-rettigheter i organisasjonen.

## Testede skjermer og nettlesere

Tabellene viser bare det [QA-loggen](docs/qa-logg.md) fører, samlet etter typen miljø (NFR-6): ekte enhet, ekte nettleser og nettleserens responsive visning, som ikke er en enhet. Versjonene er de brukeren oppga. Der en versjon står som ikke oppgitt eller ikke kontrollert, er den ikke kjent. Siste kolonne lenker til avsnittene i QA-loggen som har de fulle resultatene.

**Ekte enheter**

| Enhet og versjoner | Hva er sjekket | Fullt resultat |
|---|---|---|
| iPhone 13, iOS 27.0.1, Safari over lokalnettet (Safari-versjon ikke oppgitt) | story 1.8: innloggingen for begge testbedriftene med egne produkter og egen siste uke, og Tilbake etter utlogging. Story 2.9: de fem produktene 10012, 10025, 10040, 20005 og 20002 med arbeidsarket «Slik er tallene regnet ut». Story 3.1 og 3.3: innstillingssiden og bryteren. Story 4.1, med den nye startkommandoen på den private adressen: innlogging og produktoversikt | [1.8](docs/qa-logg.md#2026-11-23--manuelle-tester-av-innlogging-og-isolasjon-story-18-fr-1-fr-2-nfr-6-nfr-10-sm-4), [2.9](docs/qa-logg.md#2026-11-28--arbeidsarket-slik-er-tallene-regnet-ut-i-hodeløs-chrome-story-29-fr-7-fr-10-fr-12-fr-35-nfr-6-ux-dr7-ux-dr28-til-ux-dr30), [3.1](docs/qa-logg.md#2026-11-30--manuelle-tester-av-story-31-i-safari-og-på-iphone-13-og-kontroll-mot-kravene-fr-20-fr-22-nfr-6-nfr-11-dr-9), [3.3](docs/qa-logg.md#2026-12-01--manuelle-tester-av-story-33-i-safari-og-på-iphone-13-og-avviket-ved-820--820-fr-16-fr-21-fr-25-nfr-6-nfr-10-dr-9), [4.1](docs/qa-logg.md#2026-12-01--manuelle-tester-av-story-41-og-forskjellen-mellom-claudes-klonetest-og-en-uavhengig-test-dr-1-dr-9-sm-2-nfr-6-ad-13) |
| iPhone 13 (iOS- og Safari-versjon ikke oppgitt) | story 2.11: innlogging, søk og produktsiden. Story 3.2: bekreftelsen | [2.11](docs/qa-logg.md#2026-11-29--manuelle-kontroller-på-iphone-13-og-status-for-avslutning-av-story-211-fr-24-nfr-6-nfr-11-dr-9), [3.2](docs/qa-logg.md#2026-12-01--manuelle-tester-av-story-32-i-safari-og-på-iphone-13-og-sammenligning-med-testplanen-fr-21-fr-25-nfr-6-dr-9) |
| iPhone 13, iOS 27.0.1 (ikke kontrollert på nytt 2. desember 2026), Safari over lokalnettet | story 4.2: innlogging, søk, oversikt, 10012, 10025 og 10040, bryteren og bekreftelsen, fokusramme, desimaltastatur uten synlig zoom, diagrammet som ruller i egen ramme | [4.2](docs/qa-logg.md#2026-12-02--story-42-tilgjengelighet-tekster-måling-designgjennomgang-review-og-manuell-runde-sm-10-fr-19-fr-25-nfr-4-nfr-6-nfr-7-nfr-11-ux-dr7-ux-dr45-dr-9) |
| iPhone 13, iOS 27.0.1, Safari (Safari-versjon ikke kontrollert) over lokalnettet | story 4.4: innlogging og oversikt for begge testbedriftene. Produkt 10012 i Testbedrift A: diagrammet åpner ved nyeste uker og ruller i egen ramme uten at resten av siden beveger seg, bryteren og statusteksten, og «Forklaring» er leselig uten zoom | [4.4](docs/qa-logg.md#manuell-runde-dr-9-nfr-6-nfr-7-nfr-11) |

**Ekte nettlesere**

| Nettleser og versjoner | Hva er sjekket | Fullt resultat |
|---|---|---|
| Mac, macOS 15.6.1, Safari 18.6 | story 3.1 til 3.3: innstillingssiden, bekreftelsen og bryteren, tastaturnavigasjon, bryteren med skript slått av, FR-25 ved 1366 × 768. Story 4.1: `127.0.0.1:8000` svarte ikke mens serveren lyttet på den private adressen. Story 4.4 (4. desember 2026), over lokalnettet: tastaturnavigasjon ved 1366 × 768 med synlig fokusring på skip-lenke, meny, søkefelt og produktkort; diagrammet på 10012 (trekant, firkanter og tegnforklaring); bryteren på 10025 (hule trekanter, grunnprognosen 41,0 → 21,3) | [3.1](docs/qa-logg.md#2026-11-30--manuelle-tester-av-story-31-i-safari-og-på-iphone-13-og-kontroll-mot-kravene-fr-20-fr-22-nfr-6-nfr-11-dr-9), [3.2](docs/qa-logg.md#2026-12-01--manuelle-tester-av-story-32-i-safari-og-på-iphone-13-og-sammenligning-med-testplanen-fr-21-fr-25-nfr-6-dr-9), [3.3](docs/qa-logg.md#2026-12-01--manuelle-tester-av-story-33-i-safari-og-på-iphone-13-og-avviket-ved-820--820-fr-16-fr-21-fr-25-nfr-6-nfr-10-dr-9), [4.1](docs/qa-logg.md#2026-12-01--manuelle-tester-av-story-41-og-forskjellen-mellom-claudes-klonetest-og-en-uavhengig-test-dr-1-dr-9-sm-2-nfr-6-ad-13), [4.4](docs/qa-logg.md#manuell-runde-dr-9-nfr-6-nfr-7-nfr-11) |
| Mac, macOS 15.6.1, Safari 18.6, med VoiceOver | story 4.2 (2. desember 2026): søk med antall treff, bekreftelsen og bryteren (VoiceOver leser bekreftelsen, bryterens navn og tilstand, søkeresultatet og diagrammet; tabellen under diagrammet kan åpnes og leses), Innstillinger med metodebytte og avvist verdi, fokus etter lagring | [4.2](docs/qa-logg.md#2026-12-02--story-42-tilgjengelighet-tekster-måling-designgjennomgang-review-og-manuell-runde-sm-10-fr-19-fr-25-nfr-4-nfr-6-nfr-7-nfr-11-ux-dr7-ux-dr45-dr-9), [VoiceOver-retest](docs/qa-logg.md#2026-12-02--story-42-voiceover-retest-av-bryteren-etter-rettingen-87905e2-nfr-11-dr-9) |
| Mac, Safari (versjon ikke oppgitt) | story 2.10: diagrammet på produktsiden. Story 2.11: oversikt og søk | [2.10](docs/qa-logg.md#2026-11-28--manuelle-kontroller-av-diagrammet-i-safari-story-210-fr-15-til-fr-17-fr-25-nfr-6-nfr-7-nfr-11-dr-9), [2.11](docs/qa-logg.md#2026-11-28--manuelle-kontroller-av-story-211-i-safari-og-voiceover-fr-24-nfr-6-nfr-11-ux-dr9-ux-dr19-ux-dr34-til-ux-dr36-ux-dr44-dr-9) |
| Mac, Safari (versjon ikke oppgitt), responsiv visning | Forbedring 2 (6. desember 2026): rullehintet (320 × 800 og 1366 × 800), sidelengs bevegelse på produktoversikten og på en referanseside ved 820 × 1180, og navigasjonstiden for 50 produkter | [Forbedring 2](docs/qa-logg.md#2026-12-06--forbedring-2-manuell-runde-i-safari-og-excel-nfr-6-nfr-8-dr-5-dr-9) |

**Responsiv visning (ikke enhet)**

| Nettleser og bredder | Hva er sjekket | Fullt resultat |
|---|---|---|
| Safari på Mac ved 320, 390 og 820 px bredde | story 3.3: bryteren er lesbar. Ved 820 × 820 kunne oversikten forskyves sidelengs. Ingen horisontal overflyt er målt, og årsaken er ikke bekreftet | [3.3](docs/qa-logg.md#2026-12-01--manuelle-tester-av-story-33-i-safari-og-på-iphone-13-og-avviket-ved-820--820-fr-16-fr-21-fr-25-nfr-6-nfr-10-dr-9) |
| Safari på Mac ved 1366 × 768, 820 × 1180, 390 × 844 og 320 × 844 | story 2.8: oversikten og produktlisten. Story 2.9: arbeidsarket til produkt 10012 | [2.8](docs/qa-logg.md#2026-11-27--produktlisten-innstillingslinjen-og-2-sekundersmålet-i-hodeløs-chrome-story-28-fr-24-nfr-6-nfr-8-ux-dr7-ux-dr15-til-ux-dr18), [2.9](docs/qa-logg.md#2026-11-28--arbeidsarket-slik-er-tallene-regnet-ut-i-hodeløs-chrome-story-29-fr-7-fr-10-fr-12-fr-35-nfr-6-ux-dr7-ux-dr28-til-ux-dr30) |
| Safari på Mac ved 320 × 800, 360 × 800, 390 × 844, 820 × 1180 og 1180 × 820 | story 4.2: ingen vedvarende layoutproblemer. Ved 320 × 800 beveger siden seg midlertidig mot høyre og går tilbake av seg selv når styreflaten slippes (også i en ny fane uten historikk). Det tyder på elastisk rulling i Safari, men årsaken er ikke bekreftet | [4.2](docs/qa-logg.md#2026-12-02--story-42-tilgjengelighet-tekster-måling-designgjennomgang-review-og-manuell-runde-sm-10-fr-19-fr-25-nfr-4-nfr-6-nfr-7-nfr-11-ux-dr7-ux-dr45-dr-9) |
| Safari på Mac ved 820 × 1180, 1180 × 820, 360 × 800 og 320 × 800 | story 4.4: innholdet er leselig. Midlertidig sidelengs bevegelse er observert, og siden går automatisk tilbake; ved 320 px både i en ny fane uten historikk og etter navigasjon til 10012. Årsaken er ikke verifisert, og kontrollen på en annen nettside er ikke gjort | [4.4](docs/qa-logg.md#manuell-runde-dr-9-nfr-6-nfr-7-nfr-11) |
| Chrome 120 uten vindu, ved 1366 × 640 (innholdet på en skjerm på 1366 × 768), 1180 × 820, 901 × 900, 900 × 900, 820 × 1180 (iPad-størrelsen), 390 × 844 (iPhone 13-størrelsen), 360 × 800 (Android-størrelsen) og 320 × 640. Ikke en ekte iPad, iPhone eller Android-telefon | story 2.8 til 3.3: utseende og mål på sidene | [2.8](docs/qa-logg.md#2026-11-27--produktlisten-innstillingslinjen-og-2-sekundersmålet-i-hodeløs-chrome-story-28-fr-24-nfr-6-nfr-8-ux-dr7-ux-dr15-til-ux-dr18), [2.9](docs/qa-logg.md#2026-11-28--arbeidsarket-slik-er-tallene-regnet-ut-i-hodeløs-chrome-story-29-fr-7-fr-10-fr-12-fr-35-nfr-6-ux-dr7-ux-dr28-til-ux-dr30), [2.10](docs/qa-logg.md#2026-11-28--diagrammet-hva-skjer-med-salget-i-hodeløs-chrome-story-210-fr-15-til-fr-17-fr-25-nfr-1-nfr-6-nfr-7-nfr-11-ux-dr5-ux-dr7-ux-dr26-ux-dr27), [2.11](docs/qa-logg.md#2026-11-28--denne-uken-fremdriftslinjen-og-søket-i-headless-chrome-story-211-fr-2-fr-24-nfr-6-nfr-11-ux-dr7-ux-dr9-ux-dr19-ux-dr32-til-ux-dr36-ux-dr43-til-ux-dr45), [3.1](docs/qa-logg.md#2026-11-30--story-31-innstillingssiden-bygging-review-og-rettelser-fr-20-fr-22-nfr-10-nfr-11-dr-9), [3.2](docs/qa-logg.md#2026-11-30--story-32-bekreftelsen-etter-en-innstillingsendring-bygging-review-og-rettelser-fr-21-fr-25-sm-3-ad-2-ad-4-ad-17-dr-7-dr-9), [3.3](docs/qa-logg.md#2026-12-01--manuelle-tester-av-story-33-i-safari-og-på-iphone-13-og-avviket-ved-820--820-fr-16-fr-21-fr-25-nfr-6-nfr-10-dr-9) |
| Chrome 120 uten vindu, ved 320 × 640, 360 × 800, 390 × 844, 820 × 1180, 1180 × 820 og 1366 × 768 | story 4.2: måling av sidelengs rulling, berøringsmål, felttekst, diagramtekster, kontrast og FR-25 | [4.2](docs/qa-logg.md#2026-12-02--story-42-tilgjengelighet-tekster-måling-designgjennomgang-review-og-manuell-runde-sm-10-fr-19-fr-25-nfr-4-nfr-6-nfr-7-nfr-11-ux-dr7-ux-dr45-dr-9) |

**Ikke testet:**

- Windows med Docker Desktop, og alle nettlesere på Windows.
- Chrome, Edge og Firefox som ekte nettlesere. Ingen ekte iPad og ingen ekte Android-telefon er brukt: de to størrelsene over er bare målt i responsiv visning.
- Skjermleser: VoiceOver på Mac er prøvd for søkeresultatet, bekreftelsen, bryteren, diagrammet og tabellen (story 4.2). Etter rettingen av bryterens beskrivelse ble navnet hørt én gang i på-tilstand, og bekreftelsen leses automatisk. Ikke hørt entydig: navnet i av-tilstand etter rettingen, den automatiske opplesingen av metodestatusen og hele feilmeldingen på Innstillinger, varsellisten som liste og hele leserekkefølgen. VoiceOver på iPhone er ikke prøvd. Sjekken av tillitsmerket med to personer utenfor gruppen (SM-10) er kjørt to ganger 3. desember 2026 på en MacBook Air i Safari med to personer hver gang. Kravet er lærerens: kunne forklare hvorfor produktet har merket «lav». Etter kriteriet som ble presisert etter at resultatene var kjent, bestod alle fire svar (runde 2 med nye personer, som svarte med egne ord uten å lese teksten høyt), og brukeren har godkjent SM-10 som bestått; etter protokollens opprinnelige, strengere lesning bestod to av fire. Begge vurderingene og de ordrette, anonyme svarene står i QA-loggen.
- Oppstart uten nett er bare testet på macOS (se [QA-loggen](docs/qa-logg.md)). Den er ikke testet på Windows.
- Testene av testdataene på Windows. Windows-jobben i GitHub Actions kjører `uv sync --locked`, `migrate`, `load_seed` og `runserver`, men ikke `pytest`.

Telefontesten over lokalnettet er et valgfritt steg (se [Test på en ekte telefon over lokalnettet](#test-på-en-ekte-telefon-over-lokalnettet)).

## Mapper og dokumenter

Mapper og filer i rota:

- [`_bmad/`](_bmad/): BMAD-rammeverket gruppen bruker: agenter, arbeidsflyter og innstillinger.
- [`_bmad-output/`](_bmad-output/): det BMAD lager. `planning-artifacts/` har briefen, PRD-en, arkitekturen, UX-dokumentene og `epics.md`. `implementation-artifacts/` har storyspesifikasjonene, `sprint-status.yaml` og `deferred-work.md`.
- [`.claude/`](.claude/): Claude Code sine skills og agenter, blant annet BMAD-skillene og designverktøyet Impeccable.
- [`.github/`](.github/): GitHub Actions: [`ci.yml`](.github/workflows/ci.yml) kjører testene og Ruff, og [`windows-setup.yml`](.github/workflows/windows-setup.yml) kjører oppsettet uten Docker på Windows.
- [`.impeccable/`](.impeccable/): innstillingene til Impeccable.
- [`.logs/`](.logs/): sesjonslogger, de lagrede Claude Code-øktene og [`issues.md`](.logs/mounia-03/issues.md), åpne punkter per bruker.
- [`data/`](data/): generatoren for testdataene, testdataene i `data/seed/` og måleskriptet `measure_nfr8.py` (se «Hastighet (NFR-8)» under [Begrensninger](#begrensninger)).
- [`docs/`](docs/): [`docs/README.md`](docs/README.md) (veiviser for sensor), loggene, statustabellen, sporbarheten, skjermbildene (`docs/skjermbilder/`), `PRODUCT.md` og en lenke, `docs/DESIGN.md`, til [DESIGN.md](_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/DESIGN.md). Sensorveiledningen for del 1 ligger ikke i repoet. Gruppen har bare en lokal kopi som ikke er versjonert, og [QA-loggen](docs/qa-logg.md#2026-11-30--kravkontroll-mot-den-originale-sensorveiledningen-og-begge-lærertilbakemeldingene-dr-5-dr-9-nfr-4) forklarer hvorfor og gir tittel, sidetall, størrelse og SHA-256.
- [`reference/`](reference/): referanseregnearket og leseren som testene og generatoren bruker.
- [`src/`](src/): applikasjonen: `prognose/` (Django-prosjektet), `web/` (sider, modeller og kommandoer), `forecasting/` (beregningene) og `explanation/` (tekstene).
- [`tests/`](tests/): testene.
- [`compose.yaml`](compose.yaml): PostgreSQL i Docker.
- [`pyproject.toml`](pyproject.toml): prosjektet, avhengighetene og verktøyinnstillingene (pytest og Ruff).
- [`uv.lock`](uv.lock): de nøyaktige versjonene av alle pakkene.
- [`.env.example`](.env.example): de valgfrie innstillingene.
- [`CLAUDE.md`](CLAUDE.md): instruksjoner til Claude Code, blant annet sesjonsloggen.
- [`.python-version`](.python-version): Python-versjonen uv bruker.
- [`.gitattributes`](.gitattributes): holder testdatafilene med LF-linjeslutt.
- [`.gitignore`](.gitignore): filene Git ikke tar med, blant annet `.env` og `.secret_key`.

Repoet har ingen lisensfil. Rota har bare README, konfigurasjonsfiler og mappene over.

Dokumentene:

- [PRD-en](_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/prd.md) og [Product Brief](_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/brief.md); briefen har et avsnitt 12, «Changes after approval», med endringene etter godkjenningen
- [Arkitekturen](_bmad-output/planning-artifacts/architecture/architecture-G40-lyamouri-2026-11-17/ARCHITECTURE-SPINE.md) og [epics og stories](_bmad-output/planning-artifacts/epics.md)
- [Arbeidsloggen](docs/arbeidslogg.md), [KI-styringsloggen](docs/ki-styringslogg.md), [QA-loggen](docs/qa-logg.md) og [statustabellen](docs/statustabell.md)
- Sesjonsloggene i [`.logs/mounia-03/`](.logs/mounia-03/) og de lagrede KI-øktene i [`.logs/mounia-03/sessions/`](.logs/mounia-03/sessions/)
- [Sporbarhet](docs/sporbarhet.md): fra hver story til kravene, spesifikasjonen, pull requesten, BMAD Code Review-kommentaren, flettecommiten og den lagrede økta, avvikene som er kjent, og hva som er funnet og ikke funnet av kilder for lagerreglene

## Åpne punkter

Gruppen bruker ikke GitHub Issues. Åpne punkter og avvik føres i [`.logs/mounia-03/issues.md`](.logs/mounia-03/issues.md), som er en tilsvarende liste. Hver linje har dette formatet: `- [ ] dato [sesjonslogg](lenke) — punktet`, med en lenke til sesjonsloggen der punktet oppstod. Et punkt som er gjort, får `[x]`, og som regel et tillegg med datoen og rettingen, for eksempel `(løst 2026-11-23: …)`. Linjer slettes aldri. Feil i KI-generert kode eller tekst står i tillegg i [QA-loggen](docs/qa-logg.md).

## Begrensninger

- **Trenden henger etter.** Begge metodene ser ikke trend, så et produkt med jevn trend får en prognose som ligger etter (E28). Uten sesongjustering er prognosen for uke 2 og 3 lik uke 1 (FR-7), og produktsiden sier det.
- **Bestillingsforslaget er enkelt.** Det er en forenklet ukentlig bestilling opp til et nivå (R-8). Regelen antar ukentlig gjennomgang, ingen leveringstid, ingen bestillinger på vei og lager som eneste beholdning. Sikkerhetsmarginen er en tommelfingerregel som ikke tar hensyn til hvor mye salget svinger.
- **Noen regler er gruppens egne.** De er ikke hentet fra en kilde: å hoppe over uker som ikke brukes i beregningen, minst 3 gyldige uker for en prognose, scenarioene som fast prosent og sikkerhetsmarginen som prosent, avrundingen, regelen for uvanlige uker og nytt nivå, rekkefølgen i listen, grensene for tillitsmerket (12 gyldige uker for «middels», 104 ukers historikk med minst 100 gyldige for «høy») og standardverdiene. PRD §11 lister dem med grunnene.
- **Bør-ha og kan-ha som ikke er bygd.** Sesongjustering (FR-9) og varsel om sesongmønster (FR-36), epic 5, bestillingsmengde per scenario og merknad om overlager (FR-13, FR-14), justering av bestillingsmengder og samlet bestillingsoversikt (FR-29, FR-30), epic 6, varseltekst for nytt nivå (FR-17b), den valgfrie lokale språkmodellen (FR-28), epic 7, og epic 8. Det som ikke er bygd når versjon 1 leveres, står med grunn i [statustabellen](docs/statustabell.md).
- **Sidelengs forskyvning i Safari.** Ved 820 × 820 i Safaris responsive visning kunne oversikten forskyves sidelengs. Ingen horisontal overflyt er målt, og årsaken er ikke bekreftet. Punktet er ført i [`.logs/mounia-03/issues.md`](.logs/mounia-03/issues.md).
- **Ikke publisert.** Appen kjører bare lokalt (se øverst).
- **Plattformer som ikke er testet.** Windows med Docker Desktop, oppstart uten nett på Windows, og nettlesere og enheter som ikke står i [Testede skjermer og nettlesere](#testede-skjermer-og-nettlesere). Windows på ARM støttes ikke.
- **Ordlyden for for få uker.** Etter sjekken av tillitsmerket (SM-10, runde 1) sier tillitspanelet på et produkt med for få uker «gyldige salgsuker», mens listekortet og avsnittet «Forklaring» fortsatt sier «gyldige uker». Det er valgt og kan samkjøres senere (se [QA-loggen](docs/qa-logg.md)).
- **Midlertidig sidelengs bevegelse i Safari.** I Safaris responsive visning ved 320 px (og i den siste kontrollen også ved 360 px, 820 × 1180 og 1180 × 820) beveger siden seg midlertidig sidelengs og går tilbake av seg selv, også i en ny fane uten historikk. Ingen vedvarende forskyvning er funnet, og Chrome måler ingen sidelengs overflyt (0 px ved 320 og 390 px). Årsaken er ikke bekreftet, og kontrollen på en annen nettside er ikke gjort (se [QA-loggen](docs/qa-logg.md)). Kontroll 6. desember 2026 (Forbedring 2): produktoversikten og en vanlig referanseside utenfor appen ble prøvd ved 820 × 1180 med samme gest, og begge beveger seg mot høyre og går automatisk tilbake når fingrene slippes; det tyder på atferd i Safari, ikke i Prognose. Ingen vedvarende forskyvning ble sett. Kontrollen er bare gjort ved 820 × 1180, og betingelsene med og uten historikk ble ikke kontrollert hver for seg ([QA-loggen](docs/qa-logg.md#2026-12-06--forbedring-2-manuell-runde-i-safari-og-excel-nfr-6-nfr-8-dr-5-dr-9)).
- **Tastaturet etter en lagring.** Etter en lagret endring får bekreftelsen fokus, men produktlisten står før hovedområdet i HTML-en, så Shift+Tab derfra går bakover gjennom listen. Det er en kjent avveining (se [QA-loggen](docs/qa-logg.md)). Diagrammet viser setningen «Rull sidelengs for å se eldre uker.» under rammen, bare når rammen faktisk kan rulles og bare med skriptet på; hintet er testet automatisk og kontrollert av brukeren i Safari på Mac 6. desember 2026: ved 320 × 800 vises det for 10012 og 10040 (diagrammet kan rulles), og ved 1366 × 800 er det borte for 10040 og 10025 (diagrammet passer), se [QA-loggen](docs/qa-logg.md#2026-12-06--forbedring-2-manuell-runde-i-safari-og-excel-nfr-6-nfr-8-dr-5-dr-9).
  **Tillegg 6. desember 2026 (Forbedring 2).** Før denne datoen sa README at diagrammet ikke ga noe synlig rullehint; hintet er bygd (G3) og er knyttet til rammen med `aria-describedby`. Uten skript, eller når diagrammet passer i bredden, vises ingen setning. Rutenettets kontrast er uendret (se under).
- **Diagrammets rutenett og nabotrekanter.** Rutenettet har lav kontrast mot bakgrunnen (1,36:1 mot hvit, målt fra fargene i CSS-en), under de 3:1 som WCAG 2.2 SC 1.4.11 ber om av grafiske deler som trengs for å forstå innholdet. Rutenettet er støtte, og verdiene står i tabellen under diagrammet. To uvanlige uker ved siden av hverandre får trekanter som overlapper med 8 px når ukene ligger tettest (12 px); markørene skilles fortsatt på form og tall. Ingen av delene er endret (se [QA-loggen](docs/qa-logg.md)).
- **Tidsgrense for databasen.** Selve tilkoblingen til databasen gir opp etter 10 sekunder og viser feilsiden. Databasen avbryter også hver spørring som tar mer enn 30 sekunder (`statement_timeout` på 30 000 ms, satt i `src/prognose/env.py`), siden gir feilsiden 503, og neste forespørsel virker. Produktsiden med 50 produkter og 104 uker bruker 26 til 48 ms på serveren, så grensen avbryter bare en spørring som har stoppet. En test med `pg_sleep` kontrollerer avbruddet og den neste forespørselen.
  **Tillegg 6. desember 2026 (Forbedring 2).** Før denne datoen sa README at en spørring som stopper etter tilkoblingen ikke hadde noen tidsgrense; `statement_timeout` er bygd i G2.
- **Én bruker per maskin.** Databasen har ikke passord (se [Nøkler og hemmeligheter](#nøkler-og-hemmeligheter)).
- **Innstillingene har ingen grense i databasen (godtatt begrensning, Forbedring 2, 6. desember 2026).** Grensene for vindu, glattingsfaktor, scenarioprosent og sikkerhetsmargin (FR-20) kontrolleres av innstillingsskjemaet og av kjernen, men `CompanySettings` har ingen kontroll av området på databasenivå. En rad som er skrevet utenfor skjemaet, for eksempel i skallet, og ligger utenfor området, får kjernen til å stoppe med en feil på produktsidene i stedet for å bli rettet i det stille. Det er ikke gjort noe med det (ingen migrering nå), og en test låser dagens oppførsel.
- **Ingen grense for innloggingsforsøk.** Kundenummeret er begrenset til 20 tegn og passordet til 1024, men Prognose teller ikke feil forsøk og låser ingen konto. PRD-en har ikke noe krav om det, og appen kjører bare lokalt.
- **Hastighet (NFR-8).** Målet er at oversikten åpner på under 2 sekunder med 50 produkter à 104 uker. Serveren er målt i story 2.8 og i story 4.4, og nettleseren er målt én gang; målingene er ført hver for seg i [QA-loggen](docs/qa-logg.md#2026-12-06--forbedring-2-g4-nfr-8-avstemt-måleskript-lenkekontroll-og-rettede-utsagn-nfr-8-nfr-10-dr-5-dr-9). Serveren med Djangos testklient, 50 produkter à 104 uker (story 2.8, 27. november 2026): median 26 ms for oversikten og for en produktside, høyest 48 ms, og 32 til 43 ms mot utviklingsserveren over HTTP. Serveren, 30 og 32 produkter à 104 uker, siste commit i story 4.4 (4. desember 2026): 17 til 63 ms. Safari på Mac, 50 produkter à 104 uker, én måling brukeren meldte 27. november 2026: 123 ms for `/produkter/` og 142 ms totalt (hvilken måling i Safari tallet kommer fra, er ikke oppgitt). **Ikke målt:** tiden i nettleseren på siste commit, andre nettlesere, Windows, og en iPhone. Skriptet [`data/measure_nfr8.py`](data/measure_nfr8.py) bygger 50 produkter à 104 uker i en egen database og måler oversikten, en produktside og en lagring av innstillinger med omlasting av siden; det nekter å kjøre mot utviklingsdatabasen. **Skriptet er kjørt ferdig 6. desember 2026 på commit `c78382b1da76372be56146982d7cdbba024ada86`** (macOS, Python 3.13.15, Django 5.2.19, PostgreSQL i Docker på samme maskin; 50 produkter, 5200 salgsuker; 15 forespørsler per rad etter én oppvarming, Djangos testklient). Oversikten: median 27 ms, 25 til 51 ms, 6 spørringer. Produktsiden: median 29 ms, 28 til 30 ms, 6 spørringer. Lagring av innstillinger og omlasting av siden: median 34 ms, 32 til 39 ms, 20 spørringer. Det er tiden til serveren og lasteren, ikke tiden i nettleseren; Safari på siste commit er ikke målt (den manuelle runden). **Safari på Mac, 6. desember 2026, 50 produkter à 104 uker, én måling hver, lest med `performance.getEntriesByType('navigation')[0].loadEventEnd` (nettleserens navigasjonstid for innlastingen, ikke en måling av hele brukerinteraksjonen; Safari- og macOS-versjon ikke oppgitt):** oversikten 86 ms, produktsiden 10001 199 ms, siden etter lagring av scenarioprosenten fra 10 til 20 130 ms. Alle tre er under 2000 ms. Andre nettlesere, Windows og en ekte telefon er ikke målt.

## Medlemmer

- Flesche Mounia Lyamouri

Gruppen har ett medlem. Læreren skrev i [tilbakemeldingen på briefen](_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/tilbakemelding-product-brief.md) at avgrensningen «gjør et vanskelig forslag mulig å gjennomføre for én person». Det er lærerens vurdering av avgrensningen (se [Avgrensning](#avgrensning)), ikke en godkjenning av gruppens sammensetning.
