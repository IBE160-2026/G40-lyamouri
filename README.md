# G40 — Mounia

Gruppeprosjekt i **IBE160 Programmering med KI** ved Høgskolen i Molde, høsten 2026 (15 studiepoeng).

Repoet inneholder gruppens applikasjon og dokumentasjon av utvikling, testing og kvalitetssikring med KI.

## Kom i gang

Prognose kjører på din egen maskin: appen med uv, og databasen PostgreSQL i Docker. Kommandoene er de samme i Terminal på macOS og i PowerShell på Windows. Ingen av dem krever at du aktiverer et virtuelt miljø, lager en `.env`-fil, skaffer en nøkkel eller redigerer en fil.

### Dette trenger du

- **uv** 0.12.13 eller nyere ([installasjon](https://docs.astral.sh/uv/getting-started/installation/)). uv installerer selv Python 3.13 for prosjektet hvis maskinen mangler det.
- **Docker Desktop** 4.99.0 eller nyere ([nedlasting](https://www.docker.com/products/docker-desktop/)), og det må være startet. Docker Desktop er gratis for personlig bruk og utdanning. Versjon 4.99.0 krever macOS 14 eller nyere. På Windows trenger det WSL 2 og maskinvarevirtualisering slått på. På macOS må Terminal finne `docker`. Svarer den `command not found: docker`, ligger verktøyene i `~/.docker/bin`. Velg da **System** under Docker Desktop → Settings → Advanced, eller legg mappa til i PATH med `echo 'export PATH="$HOME/.docker/bin:$PATH"' >> ~/.zprofile` (bruker du bash, `~/.bash_profile`) og åpne et nytt Terminal-vindu. På Windows åpner du et nytt PowerShell-vindu etter installasjonen, og starter maskinen på nytt hvis Docker Desktop ber om det, så PowerShell finner `uv` og `docker`.
- **Git**, for å klone repoet.

Prognose støtter macOS på Apple silicon eller Intel, og Windows 10 22H2 eller Windows 11 23H2 på x64. Windows på ARM støttes ikke i versjon 1, fordi databasedriveren psycopg ikke har en ferdig pakke for det. Hele oppsettet er testet på macOS med Apple M1, også oppstart uten nett med Docker Desktop helt avsluttet (se [QA-loggen](docs/qa-logg.md)). På macOS trenger Prognose derfor ikke nett etter første oppsett, fordi Docker-imaget, Python og pakkene da ligger på maskinen. På Windows er oppsettet med Docker Desktop og oppstart uten nett ikke testet, fordi gruppen ikke har en Windows x64-PC der uv og Docker Desktop kan installeres. Delen uten Docker, altså `uv sync --locked`, `migrate`, `load_seed` og `runserver`, testes automatisk på Windows Server 2025 x64 i GitHub Actions for hver pull request som endrer koden eller avhengighetene.

### Start Prognose

Klon repoet og gå inn i mappa:

```
git clone https://github.com/IBE160-2026/G40-lyamouri.git
cd G40-lyamouri
```

Kjør så disse fem kommandoene, én om gangen:

```
docker compose up -d --wait
uv sync --locked
uv run python src/manage.py migrate
uv run python src/manage.py load_seed
uv run python src/manage.py runserver --insecure
```

1. `docker compose up -d --wait` starter databasen og venter til den er klar. Første gang laster Docker ned PostgreSQL-imaget.
2. `uv sync --locked` installerer Python 3.13 hvis det mangler, og de nøyaktige pakkeversjonene i `uv.lock`.
3. `migrate` lager tabellene i databasen.
4. `load_seed` lager nøkkelen som signerer øktene (se [Nøkler og hemmeligheter](#nøkler-og-hemmeligheter)) og laster de to testbedriftene inn i den tomme databasen (se [Testbedrifter](#testbedrifter)).
5. `runserver --insecure` starter Prognose. Åpne http://127.0.0.1:8000/ i nettleseren og logg inn som en av testbedriftene (se [Testbedrifter](#testbedrifter)). `--insecure` lar utviklingsserveren levere appens statiske filer, som stilark, selv om feilsøkingsmodus er av. Det åpner ikke appen for andre maskiner.

Både appen og databasen svarer bare på din egen maskin (127.0.0.1).

Er en `DATABASE_URL` eksportert i terminalen, for eksempel for et annet prosjekt, bruker Prognose og testene den databasen i stedet for databasen fra `compose.yaml`, og pytest lager og sletter da testdatabasen sin der. Fjern variabelen først, med `unset DATABASE_URL` i Terminal på macOS eller `Remove-Item Env:DATABASE_URL` i PowerShell.

## Testbedrifter

Prognose har to syntetiske testbedrifter, uten virkelige data. Dataene lages av en generator som gir de samme filene hver gang, og ligger i [`data/seed/`](data/seed/). [`data/README.md`](data/README.md) forklarer skjemaet, produktene og mønstrene. Filene har bare passordhasher, så passordene står her. De gjelder bare for disse testdataene på din egen maskin, og skal ikke brukes noe annet sted:

| Bedrift | Kundenummer | Passord |
|---|---|---|
| Testbedrift A | 1001 | `testbedrift-a` |
| Testbedrift B | 1002 | `testbedrift-b` |

Generatoren kjøres med `uv run python data/generate_seed.py`, og den skriver de samme filene hver gang. Dataene lastes inn i databasen med `uv run python src/manage.py load_seed`.

`load_seed` sjekker først alle filene i `data/seed/`: skjemaversjonen, at hver uke har et helt tall på 0 eller mer, at alle produktene i en bedrift slutter samme uke, og at passordfeltet er en hash og ikke et passord. Er en fil feil, laster og sletter kommandoen ingenting og sier hva som er galt. Deretter lager den bedriftene med produkter, salgsuker og innstillinger, med standardverdiene fra FR-20.

- **Ikke tom database:** `load_seed` stopper med en melding og endrer ingenting. Den sletter og overskriver aldri data på egen hånd. Dataene og innstillingene ligger igjen når appen og databasen stoppes og startes på nytt, for eksempel med `docker compose down` og `docker compose up -d --wait`. Bruker du `docker compose down -v`, slettes volumet med databasen, og du må kjøre `migrate` og `load_seed` på nytt.
- **Tilbake til testdataene:** `uv run python src/manage.py load_seed --reset` sletter alle bedrifter med produkter, salgsuker og innstillinger og alle økter, og laster testdataene på nytt, uten duplikater. Et `--reset` nullstiller derfor også innstillingene og de justerte mengdene, som ligger i øktene. Kommandoen ber deg skrive `nullstill`. Skriver du noe annet, endres ingenting. Ingen annen kommando eller bygging kjører `--reset`, og `.secret_key` beholdes.

### Logg inn og logg ut

Åpne http://127.0.0.1:8000/ og skriv inn kundenummeret og passordet fra tabellen over, for eksempel `1001` og `testbedrift-a`. Du kommer til produktoversikten med bare den bedriftens produkter. På en bred skjerm står listen til venstre og «Denne uken» til høyre, og på en smal skjerm kommer «Denne uken» først. «Denne uken» har tallene for uka, «Start med …» og en forklaring av tillitsmerket. Feltet «Søk i produktene» søker på varenummer eller del av navnet (Enter sender søket). Et produkt åpner produktsiden med bestillingsforslaget, tillitsmerket, diagrammet, utregningen og nederst «Forklaring», en kort tekst på norsk om hvordan prognosen og bestillingsmengden ble til: metoden, ukeprognosene, uker som er holdt utenfor, varsler, bestillingsregnestykket, uker dekning, tillitsmerket og scenarioene, i den rekkefølgen kravet fastsetter. Uten prognose sier den at det ikke finnes noen, hvorfor, og at du bestemmer bestillingen selv. Teksten skrives av maler fra tallene i beregningen, uten språkmodell. Toppfeltet viser bedriften og den siste registrerte uka, og «Logg ut» avslutter økten. Feil kundenummer eller passord gir den samme meldingen, uten å si hvilket av dem som er feil. Alle andre sider krever innlogging. Trykker du Tilbake etter utloggingen, laster Safari siden på nytt (et lite script, `app.js`), og du ender på innloggingen. Uten script kan Tilbake vise den gamle siden, men et klikk eller en oppdatering gir innloggingen. Samme script lar produktlisten filtrere mens du skriver, flytte mellom produktene med ↑ og ↓ og huske rulleposisjonen, og det åpner et langt diagram ved de nyeste ukene. Det sender også bryteren for uvanlige uker når du slår den på eller av (uten skriptet står knappen «Lagre» ved siden av den). Uten scriptet virker alle sider og funksjoner (søkeskjemaet, Tab, Enter, «Start med …» og forrige/neste), men listen filtreres bare når du sender søket, piltastene og rulleposisjonen mangler, og diagrammet åpner ved de eldste ukene.

Innloggingen bruker en økt som ligger i databasen. Nøkkelen i `.secret_key` signerer økten, så fila må finnes før du starter appen (`load_seed` lager den). Mangler den, får hver start av serveren en ny nøkkel, og du må logge inn på nytt.

### Endre innstillinger

Knappen «Endre innstillinger» i innstillingslinjen, øverst på alle sidene etter innloggingen, åpner `/innstillinger/`. Siden har ett felt for hver innstilling med dens tillatte verdier: «Prognosemetode» (glidende gjennomsnitt eller eksponentiell glatting), «Vindu» (2–12 uker), «Glattingsfaktor» (0,1–0,9), «Scenarioprosent» (0–50 %), «Sikkerhetsmargin» (0–100 %) og «Uvanlige uker» (tas med eller holdes utenfor). Endringen gjelder alle bedriftens produkter. «Lagre» lagrer innstillingene for den innloggede bedriften og går tilbake til siden du kom fra, og «Avbryt» går tilbake uten å endre noe. Innstillingene ligger igjen etter at du logger ut og inn, og etter at databasen er stoppet og startet. Etter lagringen viser siden du kom tilbake til en bekreftelse øverst i produktområdet, én gang: «Innstillingen er endret: sikkerhetsmargin er nå 50 %.» (flere endringer i én lagring gir «Innstillingene er endret: …», og en lagring uten endring gir «Ingen innstillinger er endret.»). På produktsiden følger én linje med den gamle og den nye verdien, for eksempel «Foreslått bestillingsmengde: 11 → 17». Linjen står med verdien innstillingen påvirker: grunnprognosen for metoden, vinduet, glattingsfaktoren og uvanlige uker, optimistisk og pessimistisk scenario for scenarioprosenten og foreslått bestillingsmengde for sikkerhetsmargin. «(uendret)» står når verdien er lik slik den vises, og «–» står der produktet mangler en prognose. Fra oversikten, som ikke har noe produkt, står bare setningen. Bekreftelsen regnes ut på nytt fra dataene og lagres ikke: bare innstillingene fra før lagringen ligger en kort tid i økta (høyst ti minutter).

- Tallfeltene tar både desimalkomma og desimalpunktum (`0,3` og `0.3`), og `10,0` regnes som `10`. En verdi utenfor grensene, et felt som er tomt eller ikke er et tall, og en desimal som innstillingen ikke kan ha (for eksempel `3,5` uker), avvises med en melding over feltet. Da lagres ingenting, og de forrige innstillingene gjelder fortsatt.
- Vinduet brukes bare med glidende gjennomsnitt, og glattingsfaktoren bare med eksponentiell glatting. Feltet som ikke brukes, er grått og har teksten «Ikke i bruk med …», og det beholder verdien sin; en verdi som står igjen i det, blir ignorert og ikke avvist. Når nettleseren kjører skriptet, slås feltet som den valgte metoden bruker, på med en gang, så metoden og innstillingen lagres sammen. Er skriptet slått av, må metoden lagres først og feltet endres i en ny lagring.

**Bryteren for uvanlige uker.** På produktsiden står en bryter under diagrammets forklaring («Uvanlige uker tas med.» eller «Uvanlige uker holdes utenfor.»), med teksten «Endringen gjelder alle produkter i bedriften.». Den setter samme innstilling som «Uvanlige uker» på `/innstillinger/`, men bare den, og går tilbake til samme produkt med bekreftelsen over: for demoproduktet 10025 (Impregnert planke, bygget fra E8) står «Grunnprognose: 41,0 → 21,3» når uvanlige uker holdes utenfor, og «21,3 → 41,0» når de tas med igjen. Diagrammet merker de uvanlige ukene uansett, varselet endrer ordlyd («holdt utenfor») men kommer ikke og forsvinner ikke, og «Prognoseutregning» lister de utelatte ukene og antall uker brukt. Bryteren sender alltid tilstanden den står i, ikke «bytt», så en dobbel innsending, en oppdatering eller Tilbake gir samme resultat. Med skriptet sender bryteren endringen med en gang og knappen «Lagre» er skjult; uten skriptet står «Lagre» ved siden av bryteren og sender den.

- Bekreftelsen med gammel og ny verdi (story 3.2) og bryteren for uvanlige uker under diagrammet (story 3.3) er bygd. Hele kjerneflyten (logg inn, åpne et produkt, endre metode, sikkerhetsmargin og uvanlige uker og se hver berørte verdi endre seg, SM-3) kjøres av `tests/test_core_flow.py`.

### Test på en ekte telefon over lokalnettet

Dette er bare for den manuelle testen av telefonvisningen (NFR-6), og trengs ikke for å bruke Prognose. Maskinen og telefonen må være på samme private nettverk som du stoler på: appen bruker vanlig HTTP, så passordet og øktinformasjonskapselen går ukryptert over nettverket. Testpassordene er offentlige og gjelder bare testdataene. Telefonen og maskinen får hver sin økt, siden adressen er en annen enn 127.0.0.1.

`PROGNOSE_LAN_HOST` er maskinens egen IPv4-adresse på det private nettverket. Uten den godtar Prognose bare `127.0.0.1` og `localhost` (Djangos `ALLOWED_HOSTS`, AD-13). Variabelen legger til akkurat den ene adressen, og den må være satt når serveren starter. En adresse som ikke er privat (10.x.x.x, 172.16.x.x til 172.31.x.x eller 192.168.x.x), og `*`, avvises med en feilmelding. Åpner du `http://<adressen>:8000/` på telefonen uten at variabelen var satt ved oppstart, viser Django `DisallowedHost`. Stopp da serveren og start den på nytt som i steg 2. Adressen kan endre seg når maskinen kobler til nettverket på nytt, så sjekk den hver gang.

1. Finn maskinens IPv4-adresse på det private nettverket, for eksempel `192.168.1.20`.
2. Start appen i et nytt terminalvindu: `PROGNOSE_LAN_HOST=192.168.1.20 uv run python src/manage.py runserver --insecure 0.0.0.0:8000` (i PowerShell: `$env:PROGNOSE_LAN_HOST = "192.168.1.20"` og så `uv run python src/manage.py runserver --insecure 0.0.0.0:8000`). Feilsøkingsmodus er av, og databasen svarer fortsatt bare på 127.0.0.1.
3. Åpne `http://192.168.1.20:8000/` i Safari på telefonen og logg inn som hver testbedrift.
4. Stopp appen med Ctrl+C og fjern variabelen etterpå (`Remove-Item Env:PROGNOSE_LAN_HOST` i PowerShell, eller lukk terminalvinduet på macOS).

## Nøkler og hemmeligheter

- Prognose trenger ingen API-nøkkel, betalt tjeneste eller tredjepartskonto.
- `load_seed` lager nøkkelen som signerer øktene, i fila `.secret_key` i prosjektmappa, når fila mangler. En nøkkel som finnes, endres aldri. Git ignorerer fila, så nøkkelen kommer aldri inn i repoet. Er fila tom, stopper `load_seed` og ber deg slette den og kjøre kommandoen på nytt. På macOS kan bare du lese fila. På Windows avhenger det av mappa hvem som kan lese den, så bruker flere samme PC, bør du klone repoet i din egen brukermappe, `C:\Users\<navn>`. Da kan bare du, SYSTEM og administratorene lese den, og `icacls .secret_key` viser hvem som har tilgang.
- Den lokale databasen har ikke passord. Den tar bare imot tilkoblinger fra din egen maskin, på 127.0.0.1:15432, men der kan alle brukere av maskinen koble seg til. Prognose er derfor laget for én bruker per maskin.
- Alle variablene i [`.env.example`](.env.example) er valgfrie, og ingen av dem trengs for oppsettet over. Fila forklarer hver av dem.

## Tester

Testene bruker den lokale PostgreSQL-serveren, så start den først med `docker compose up -d --wait`. pytest lager sin egen testdatabase, `test_prognose`, på den samme serveren og sletter den etterpå, så appens data blir ikke rørt. Databasebrukeren må derfor ha rett til å lage databaser, og det har brukeren `prognose` fra `compose.yaml`. Kjør så:

```
uv run pytest
uv run ruff check
uv run ruff format --check
```

- `uv run pytest` kjører alle testene. Forventet resultat er at siste linje bare melder `passed`, uten `failed`, `error` eller `skipped`. En test hoppes bare over når den mangler et verktøy: testen av `compose.yaml` hvis `docker` ikke finnes i PATH, og testene av `.gitignore` utenfor en git-klone. Da melder siste linje også `skipped`, og den sjekken er ikke gjort på den maskinen.
- `uv run ruff check` sjekker kodestilen i alle Python-filene i repoet, unntatt de genererte migreringene og skriptene som BMAD (`_bmad/`) og Claude Code (`.claude/`) har med seg, og skal svare `All checks passed!`.
- `uv run ruff format --check` sjekker formateringen av de samme filene og skal svare at alle er formatert (`files already formatted`).

Fasiten for testene er referanseregnearket [`reference/reference-examples.xlsx`](reference/reference-examples.xlsx), med referanseeksemplene fra PRD-en og de forventede verdiene for regeltestproduktene. [`reference/README.md`](reference/README.md) forklarer arkene og hvordan verdiene er kontrollert.

GitHub Actions kjører de samme kommandoene på Linux for hver pull request og hver push til `main`, etter `uv sync --locked` og med databasen fra `compose.yaml` ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)). Gruppen fletter en pull request først når kjøringen på dens siste commit har bestått, og kjører den på nytt hvis `main` har endret seg siden. Det er gruppens rutine. GitHub håndhever den ikke, fordi gruppen ikke har admin-rettigheter i organisasjonen.

## Medlemmer

- Flesche Mounia Lyamouri
