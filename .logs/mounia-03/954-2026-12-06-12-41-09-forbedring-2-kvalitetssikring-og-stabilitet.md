# Forbedring 2: kvalitetssikring og stabilitet

## 2026-12-06 kl. 12:41 — Mounia-03

### Oppgave
Forbedringsfase 2 etter kvalitetsgjennomgangen: kvalitetssikre prognoseberegningene, funksjonaliteten og stabiliteten før innlevering, med BMAD (`bmad-build` og `bmad-code-review` som skills), uten Epic 5 til 8, FR-9 eller FR-36. Fristen 15. desember 2026 og planlagt innlevering 13. desember er brukerens opplysning og ikke kontrollert mot Canvas av KI. Refleksjonsrapporten (del 2) er ikke startet.

### Plan
- Bekrefte utgangspunktet (`main` `01827f628ff8aa481baf5980dc56e37e80051e23`), lese kildene med skrivebeskyttede agenter, skrive én spesifikasjon med fire byggegrupper og stoppe ved godkjenningspunktet ([spesifikasjonen](../../_bmad-output/implementation-artifacts/spec-improvement-2-quality-assurance-and-stability.md)).
- Bygge G1 til G4 med byggeagenter og separate byggecommits, deretter BMAD Code Review med skrivebeskyttede lag, én commit per rotårsak, én samlet manuell testrunde, push, PR, fletting, grenopprydding, maskert eksport og en egen dokumentasjons-PR.

### Resultat
- **Kontroll av beregningene:** ingen feil funnet i R-3, R-4, R-6, R-9, R-10, R-11 og R-12 mot PRD-en. Lærerens to tilbakemeldingsfiler inneholder ikke periodelengde, regelen om de tre første periodene eller 2 × median; disse reglene er PRD-ens, og dokumentene holder dem adskilt.
- **Bygget:** G1 `0fb0fa95be02fb77feaf48c16f366d07dca0ab7e` (uavhengig kontrollskript, differensialtest med 0 avvik, seks håndregnede regnearkrader), G2 `6d96d1571321294a38a82126d8c2197d99536839` (`statement_timeout` 30 s, lengdegrenser ved innlogging, test av `CompanySettings`-oppførselen), G3 `6f513f5c7172a66fa89b248d7d65514daec4e5cb` (rullehint) og G4 `42162886087de0ca0f92e40a4672611a3fa06ae9` (NFR-8-skript, lenke- og epictester, avstemte dokumenter); spesifikasjonen `fd039ed5cf027209f2f895ebd4434a52e955cf00`.
- **Review:** `bmad-code-review` som skill, steg 1 holdt, fire skrivebeskyttede lag, identisk kontrollsum før og etter. 29 rader i triageloggen ga fem rettingsgrupper (RC3 `e60df26e0f79fc49d55fd1a1605174a55c2cc87a`, RC4 `ae8f6d8916f0ef505270d376276628eeb9f1aa95`, RC5 `c78382b1da76372be56146982d7cdbba024ada86`, RC2 `598fdede50e75cd9d5e022e831b4fe32a3af2b70`, RC1 `6f94bf4cfc739379cc0839b0dcf405532a759119`), og resten ble avvist (tilfelle 67 i KI-styringsloggen).
- **Praktiske kontroller:** NFR-8-skriptet ble kjørt av Claude etter reviewen på en egen database (50 produkter à 104 uker, serveren 27, 29 og 34 ms), `e36a7f1b28cd5e33fcf21e3d80323625fac5ad70`. Brukerens manuelle runde (Safari på Mac og Excel): rullehintet bestått, sidelengs bevegelse lik i appen og på en referanseside ved 820 × 1180, NFR-8 i Safari 86, 199 og 130 ms (navigasjonstid) og 483 av 483 i Excel; commit `8bfa9ebe790a78aac49146e8bd816964bb2c79ba`. Testserverne er stoppet, databasen `prognose_manual` er slettet og utviklingsdatabasen er urørt.
- **PR og fletting:** [PR #80](https://github.com/IBE160-2026/G40-lyamouri/pull/80) med [BMAD Review-kommentaren](https://github.com/IBE160-2026/G40-lyamouri/pull/80#issuecomment-7456596105), flettet som `ba2dcf2467133290da3b47ea9d24d92ebaaefeb9`. CI på PR-en og på `main`: 2094 bestått, Ruff grønn, Windows-jobben grønn. Lokalt 2093 bestått og 1 hoppet over.
- **Grenopprydding og lenker:** grenen `forbedring/2-kvalitetssikring-og-stabilitet` er slettet lokalt og på GitHub etter godkjenning; gamle story-grener og historikken er urørt. 8 permalenker i PR #80 kontrollert før og etter slettingen: 0 feil begge ganger, samme resultat.
- **Eksport:** [`forbedring-2-2026-12-06.txt`](sessions/forbedring-2-2026-12-06.txt) er maskert og skannet (null treff), den umaskerte kopien er slettet.
- **Avslutningsdokumentasjonen** (QA-logg, KI-styringslogg tilfelle 67, arbeidslogg, sporbarhet, BMAD-oversikten, denne loggen, `issues.md` og `deferred-work.md`) føres i dokumentasjons-PR-en på grenen `docs/avslutning-forbedring-2`. Den er ikke pushet eller flettet ved skrivende stund. Ingen innleveringstag er laget, `/clear` er ikke brukt, og neste forbedringsfase er ikke startet.
- **Prosessavvik:** G4-byggeagenten fikk ikke opprette måledatabasen, så hovedøkta kjørte skriptet; byggets steg 4 og 5 ble ikke kjørt (reviewen er gjort med `bmad-code-review`-skillen); rettelsene ble gjort av de gjenopptatte byggeagentene. Se QA-loggen og BMAD-oversikten.

### Åpne punkter
- Sluttkontrollen på siste commit (`issues.md` linje 234), SM-2 med en uavhengig person, de andre punktene i den manuelle runden i `issues.md` (omstartssjekk, «Forklaring» i Safari, Windows, VoiceOver) og innleveringstaggen gjøres av brukeren etter siste forbedringsfase.
- Sidelengs bevegelse i Safari er bare kontrollert ved 820 × 1180; 320 px og historikkbetingelsene er ikke kontrollert hver for seg, og årsaken er ikke bekreftet (`issues.md` linje 239).
- Refleksjonsrapporten (del 2) er ikke startet; grunnlaget er ikke avklart.
- Tester av «Linje N» i den manuelle runden og av tellingene i `issues.md` er ikke bygd (`deferred-work.md`).
