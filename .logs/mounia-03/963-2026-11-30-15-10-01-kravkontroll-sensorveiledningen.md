# Kravkontroll mot sensorveiledningen

## 2026-11-30 kl. 15:10 — Mounia-03

### Oppgave
Før neste story: lese hele den originale sensorveiledningen (PDF i `docs/`), hele lærertilbakemeldingen og relevante BMAD-, PRD- og prosjektkrav; sammenligne med dokumentasjonen, loggene og README; skille det dokumenterte fra det som må verifiseres; oppdatere loggene; avgjøre om PDF-en skal i Git. Ikke starte neste story, og ingen commit, push eller PR uten godkjenning.

### Plan
- Lese veiledningen (PDFKit, siden `pdftotext` mangler), begge lærertilbakemeldingene, DR-1 til DR-10, Epic 4, sprintplanen, README, statustabellen, KI-styringsloggen, QA-loggen og `issues.md`.
- Kontrollere det som kan kontrolleres raskt og billig (PR-kommentarer, commit-fordeling, personvernskanning av `HEAD` og historikk, CI på `main`, filer i repoet) uten å gjenta tester som allerede er dokumentert.
- Føre funn og beslutninger i QA-loggen og arbeidsloggen, og lukke og åpne punkter i `issues.md`.

### Resultat
- Ført: [QA-loggen, 2026-11-30](../../docs/qa-logg.md#2026-11-30--kravkontroll-mot-den-originale-sensorveiledningen-og-begge-lærertilbakemeldingene-dr-5-dr-9-nfr-4) (kilder, tabell over dokumentert og verifisert, funn, mangler og motsigelser) og [arbeidsloggen](../../docs/arbeidslogg.md). KI-styringsloggen er ikke endret, fordi ingen KI-feil ble rettet; sammendraget i `review-sensorveiledning.md` stemte med originalen.
- Beslutning: PDF-en (`a0069856…2e509`, 356 562 byte) versjoneres ikke. Repoet er offentlig uten lisens, dokumentet er lærerens, og sporbarheten dekkes av referansen med hash i QA-loggen. Filen er ekskludert lokalt i `.git/info/exclude`.
- Viktigste funn: Epic 3 er ikke bygd; oppsettstiden med Docker mot veiledningens 15–20 minutter; skjermbilder og opptak mangler i repoet; fristen 8. desember er bare brukerens opplysning; briefen er ikke oppdatert; PR #54 (story 2.11) og #58 (story 2.12) mangler BMAD Code Review-kommentar; ingen proposal i repoet.
- Verifisert nå: personvernskanning av `HEAD` og tilføyde linjer i hele historikken (null treff), 59 PR-er (58 flettet), 299 commits fordelt på 25 dager (88 % fra 15. november), CI på `main` grønn, GitHub Issues tom.
- Ingen kode, PRD, `epics.md` eller README endret. Ingen tester kjørt på nytt. Ingenting committet, pushet eller åpnet som PR (brukerens instruks overstyrer skillens commit-steg).

### Åpne punkter
- Brukeren bekrefter den offisielle innleveringsfristen mot Canvas (8. desember kl. 23.59 er bare meldt av brukeren; lærerens PRD-tilbakemelding sier 1. desember). Inntil videre er 8. desember intern arbeidsfrist, og kilden føres i PRD-ens endringslogg når den er bekreftet.
- Epic 3 (story 3.1 til 3.3) bygges før Epic 4 og alt annet; M3 er 2. desember.
- Story 4.1: oppgi total oppsettstid inkludert Docker Desktop, avgjør om README skal ha en vei uten Docker, og gjør skjermbilder og et kort opptak til krav (uten personopplysninger).
- Legg inn BMAD Code Review-kommentar på PR #54 og #58 (utadrettet; krever godkjenning).
- Si hvor gruppens godkjente proposal ligger, og lenk til den i README.
- Rett ordlyden «a license» i story 4.1, eller legg til lisens (brukerens valg).

## 2026-11-30 kl. 15:40 — Mounia-03

### Oppgave
Brukeren godkjente commit av de fire loggfilene fra kravkontrollen og én dokumentasjons-PR med kontroller og CI, med stopp før fletting. Ingen kommentarer på gamle PR-er, og Epic 3 startes ikke. 8. desember 2026 er intern arbeidsfrist, ikke bekreftet offisiell frist.

### Plan
- Rette fristformuleringene i loggene, ny gren fra `main`, personvernskanning og `ruff` av diffen, commit av nøyaktig de fire filene, push, PR og vente på CI.

### Resultat
- Se commit og PR i `git log` og på GitHub. PR-kommentarene på #54 og #58 legges ikke inn (brukerens beslutning); punktet står åpent i `issues.md`.

### Åpne punkter
- Flettingen av dokumentasjons-PR-en venter på brukerens godkjenning.
