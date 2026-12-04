# Story 3.3: bryteren for uvanlige uker

## 2026-12-01 kl. 15:06 — Mounia-03

### Oppgave
Gjennomføre Story 3.3 fra oppdatert `main` med full BMAD-prosess: lese styringsdokumentene, lærerfeedbacken og den originale sensorveiledningen, lage spesifikasjonen, bygge, kjøre BMAD Code Review med én commit per retting (bygget først), samle de manuelle testene i én omgang, undersøke avviket fra testen ved 820 × 820, kontrollere krav og avvik, og fullføre PR, fletting, grønn CI, sesjonseksport og synkronisering av lokal `main`. I tillegg rette QA-dokumentasjonen fra Story 3.2 (startverdiene for testen med fire endringer). Ikke starte Story 3.4 og ikke bruke `/clear`.

### Plan
- Spesifikasjon: [spec-3-3-switch-unusual-weeks-on-the-product-screen.md](../../_bmad-output/implementation-artifacts/spec-3-3-switch-unusual-weeks-on-the-product-screen.md) (godkjent av brukeren ved sjekkpunkt 1, ca. 3 000 tokens beholdt hel, seks valg i Design Notes).
- Bygge inline (bare reviewen bruker underagenter), mutasjonskontrollere, måle layout og tilgjengelighet i hodeløs Chrome mot en egen database, committe bygget først.
- BMAD Code Review med tre skrivebeskyttede underagenter, triage av alle funn, én commit per rettet gruppe.
- Én samlet omgang manuelle tester (Safari på Mac og iPhone 13), undersøke avviket, krav- og avvikskontroll, PR med BMAD-kommentar, fletting etter godkjenning, avslutningsdokumentasjon.

### Resultat
- **Bygget** (`8d76125`): ruta `/innstillinger/uvanlige-uker/`, `UnusualWeeksForm` med felles valgsjekk, `save_unusual_weeks`, `explanation/unusual_switch.py`, `_unusual_switch.html`, stilreglene og 17 linjer i `app.js`. Skjemaet sender alltid en eksplisitt tilstand, så dobbel innsending, oppdatering og Tilbake gir samme resultat. 1855 tester bestått etter bygget (1806 før), 20 av 20 mutasjoner fanget, SM-3-flyten kjøres av `tests/test_core_flow.py`. Målingen i hodeløs Chrome fant en layoutfeil som ingen test hadde (all tekst fet, omfangssetningen på samme linje); rettet og festet av en test.
- **Review:** 19 rader i Review Triage Log; én rettelse i egen commit (`30f1c58`), seks falske, ni avvist, to utsatt (fokus etter omlastingen og det tilgjengelige navnet, til story 4.2 og 4.4). Verification Gap fant ingenting. Kontrollsummen av prosjektet var lik før og etter reviewen.
- **Manuelle tester (1. desember):** Safari 18.6 på macOS 15.6.1 og fysisk iPhone 13 (iOS 27.0.1): alt bestått, inkludert FR-25 ved 1366 × 768 og at oversikten bare viser setningen (de to utsatte punktene fra story 3.2). Ett delvis punkt: ved 820 × 820 i Safaris responsive visning kunne oversikten forskyves mot høyre. Undersøkt: ingen overflyt i Chrome, oversiktens HTML er byte-identisk med baseline, en vanlig kontrollside i Safari beveger seg ikke, og konsollen viste `[820, 820, 820, 0]`. Mest sannsynlig Safaris tilbakesveip, men **ikke bekreftet**; ingen kodeendring.
- **QA-rettelsen fra story 3.2:** startverdiene og sluttverdiene for testen med fire endringer (bekreftet av brukeren) er ført i QA-loggen med kilde og dato; de øvrige uverifiserte punktene står som uverifisert.
- **PR og CI:** dokumentasjonscommit `143844a`, egenkontroll `85994ef`, krav- og avvikskontroll `5d6a56b`, spesifikasjonsnotat `ee32a45`; PR #68 med BMAD Review-kommentar (sju permalenker kontrollert), CI grønn (1856 bestått; Windows-oppsettet bestod), flettet etter brukerens godkjenning som `aac9509`; CI på `main` (kjøring 46663272562) grønn med 1856 bestått.
- **Dokumenter:** spesifikasjonen, EXPERIENCE.md (en rad og endringslogg), README, statustabellen (FR-16 bygd; FR-21 og FR-25 oppdatert), QA-loggen, arbeidsloggen, KI-styringsloggen (#59), `deferred-work.md`, `sprint-status.yaml`. Personvernskanning av kode og dokumenter uten treff. Måledatabasen `prognose_s33`, serveren på port 8033 og Chrome-instansen på port 9333 er slettet og stoppet; iPhone-serveren var brukerens og er stoppet.
- Lærerens briefstilbakemelding finnes ikke som fil (bare utdrag og sitater). PDF-en til sensorveiledningen er ikke versjonert.

### Åpne punkter
- Fokus og rulleposisjon etter at bryteren har lastet siden på nytt, og det tilgjengelige navnet på bryteren: ikke verifisert; avgjøres med VoiceOver og tastatur i story 4.2 og 4.4 (NFR-11, WCAG 2.2 SC 2.4.3, 3.2.2 og 4.1.3; `deferred-work.md`).
- Årsaken til at oversikten kan forskyves mot høyre ved 820 × 820 i Safaris responsive visning er ikke bekreftet (Safaris tilbakesveip er arbeidshypotesen). Kontrolltest til story 4.4s sjekkliste: åpne kontrollsiden etter en annen side (med historikk), og en Prognose-side i en ny fane uten historikk. Brukeren har ikke bekreftet uttrykkelig at 320 × 820 og 390 × 820 er uten sidelengs rulling i Safari, bare at bryteren er lesbar.
- iOS-versjonen for story 3.2-testen er ikke meldt (iOS 27.0.1 er meldt for story 3.3-testen).
- VoiceOver på bekreftelsen og på bryteren (story 4.2 og 4.4).

## 2026-12-04 — Tillegg fra story 4.3

- Sesjonseksporten av story 3.3 er [3-3-2026-12-01.txt](sessions/3-3-2026-12-01.txt). Loggen lenket ikke eksportfila før; lenken er lagt til 4. desember 2026 fordi sporbarhetskontrollen (`tests/test_traceability.py`, AG-6) krever at loggen til hver ferdige story lenker eksporten. Ingenting annet i loggen er endret.
