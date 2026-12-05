# Veiviser for sensor

Denne siden peker bare videre. Den gjentar ikke noe fra loggene, og den påstår ikke at et krav er oppfylt: hver lenke går til stedet i repoet som har beviset, og der står også det som ikke er verifisert. Hovedfilen for å starte og prøve appen er [README.md](../README.md) i rota.

## Les dette først

1. [README.md](../README.md): de fem kommandoene for å starte Prognose lokalt øverst, og at versjon 1 ikke er publisert, med grunnen.
2. [Statustabellen](statustabell.md): hvert funksjonskrav med statusen ved innlevering, og hva som ikke er bygd, med grunn. Over tabellen står «Kjente begrensninger og det som er uverifisert ved innlevering».
3. [Begrensninger](../README.md#begrensninger) og [Ikke testet](../README.md#testede-skjermer-og-nettlesere) i README: det gruppen ikke har prøvd.
4. [Ikke verifisert](sporbarhet.md#ikke-verifisert) og [Kjente avvik](sporbarhet.md#kjente-avvik) i sporbarhetsfila.
5. [`issues.md`](../.logs/mounia-03/issues.md): listen over åpne og lukkede punkter, som gruppen bruker i stedet for GitHub Issues (se [Åpne punkter](../README.md#åpne-punkter) i README). Hvert åpent punkt har en klassifisering, og den manuelle kontrollen som gjenstår, står samlet og prioritert i [Manuell runde](../.logs/mounia-03/issues.md#manuell-runde).

Sensorveiledningen for del 1 ligger ikke i repoet. Gruppen har bare en lokal kopi som ikke er versjonert, og [QA-loggen](qa-logg.md#2026-11-30--kravkontroll-mot-den-originale-sensorveiledningen-og-begge-lærertilbakemeldingene-dr-5-dr-9-nfr-4) forklarer hvorfor og gir tittel, sidetall, størrelse og SHA-256. Kriterienavnene og vektene under står i [`review-sensorveiledning.md`](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/review-sensorveiledning.md), som QA-loggen kontrollerte mot originalen 30. november 2026.

Gruppen har ett medlem (se [Medlemmer](../README.md#medlemmer)).

## De fem dokumentene

- [Arbeidsloggen](arbeidslogg.md): fremdriften i prosjektet fra 13. oktober 2026, med beslutninger og bruk av KI.
- [KI-styringsloggen](ki-styringslogg.md): tilfeller der gruppen avklarte, avviste eller rettet det KI foreslo.
- [QA-loggen](qa-logg.md): hver kontroll, hver testkjøring og feilene i KI-generert kode og tekst, med dato, versjoner og utfall.
- [Statustabellen](statustabell.md): status per krav ved innlevering.
- [Sporbarhet](sporbarhet.md): fra hver story til kravene, spesifikasjonen, pull requesten, flettecommiten og den lagrede økta.
- I tillegg: [BMAD-gjennomføringen per story](bmad-gjennomforing.md): om `bmad-build` og `bmad-code-review` ble startet som skills, hvem som bygde, og hvordan reviewene ble kontrollert, med kilde eller UNCERTAIN for hver celle.

## De sju kriteriene

Rekkefølgen og vektene er de i sensorveiledningen for del 1.

### 1. Prosess og KI-styring (30 %)

- Endringslogger etter godkjenning: [briefens §12](../_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/brief.md#12-changes-after-approval) og [PRD-ens §12](../_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/prd.md#12-change-log).
- [Sporbarhet](sporbarhet.md): story, pull request, BMAD Code Review-kommentar, flettecommit og lagret økt, og [de kjente avvikene](sporbarhet.md#kjente-avvik).
- [BMAD-gjennomføringen per story](bmad-gjennomforing.md): hvilke BMAD-steg som ble gjennomført for hver story, og hvilke som ikke ble det.
- KI-styringsloggen, fire tilfeller: [24, GitHub Issues og funn A5](ki-styringslogg.md#24-github-issues-og-funn-a5-18-november-2026), [56, rutinen om én commit per retting](ki-styringslogg.md#56-rutinen-om-én-commit-per-retting-ble-ikke-fulgt-i-flere-stories-og-er-nå-et-krav-i-story-32-30-november-2026), [62, SM-10](ki-styringslogg.md#62-claude-vurderte-et-grensesvar-i-sm-10-som-bestått-og-brukeren-korrigerte-mot-det-opprinnelige-kriteriet-i-story-42-3-desember-2026) og [65, story 4.4](ki-styringslogg.md#65-påstander-som-ikke-var-målt-et-sjekkpunkt-som-ikke-ble-holdt-og-feil-i-claudes-egne-målinger-i-story-44-4-desember-2026).
- [Arbeidsloggen](arbeidslogg.md#3-arbeidslogg), datert per dag.
- [`issues.md`](../.logs/mounia-03/issues.md): den tilsvarende issue-listen, med en klassifisering av hvert åpent punkt og [den manuelle runden](../.logs/mounia-03/issues.md#manuell-runde).

### 2. Funksjonalitet og omfang (20 %)

- [Avgrensning](../README.md#avgrensning): hva Prognose er og ikke er, med lærerens vurdering av avgrensningen.
- [Prøv selv](../README.md#prøv-selv): åtte steg som følger brukerreisen og sammenligner med referanseregnearket.
- [Begrensninger](../README.md#begrensninger): det som ikke er bygd og det som er kjent.
- [Statustabellen](statustabell.md): status per funksjonskrav, med grunn for hvert avvik.

### 3. Kvalitetssikring og testing (15 %)

- [Tester](../README.md#tester): kommandoene, det forventede resultatet og CI.
- [Testresultater](qa-logg.md#testresultater-dr-2-dr-7) for story 4.4: lokale kjøringer og CI.
- [Kontrollen av referanseregnearket](qa-logg.md#2026-11-23--kontrollen-av-referanseregnearket-story-15-dr-3-ad-17-dr-9) (story 1.5).
- [Kravkontrollen mot sensorveiledningen](qa-logg.md#2026-11-30--kravkontroll-mot-den-originale-sensorveiledningen-og-begge-lærertilbakemeldingene-dr-5-dr-9-nfr-4) (30. november 2026).
- [Referanseregnearket](../reference/README.md): fasiten testene leser.
- [`ci.yml`](../.github/workflows/ci.yml): kommandoene CI kjører.

### 4. Design og brukeropplevelse (10 %)

- [Testede skjermer og nettlesere](../README.md#testede-skjermer-og-nettlesere): hva som er prøvd på ekte enheter og nettlesere, og hva som ikke er det.
- [Safari og VoiceOver, story 2.11](qa-logg.md#2026-11-28--manuelle-kontroller-av-story-211-i-safari-og-voiceover-fr-24-nfr-6-nfr-11-ux-dr9-ux-dr19-ux-dr34-til-ux-dr36-ux-dr44-dr-9).
- [VoiceOver-retesten av bryteren](qa-logg.md#2026-12-02--story-42-voiceover-retest-av-bryteren-etter-rettingen-87905e2-nfr-11-dr-9) (2. desember 2026).
- Tillitsmerket med personer utenfor gruppen (SM-10): [runde 1](qa-logg.md#2026-12-03--sm-10-runde-1-to-personer-utenfor-gruppen-forklarer-lav-på-10040-1-av-2-bestått-sm-10-ikke-bestått-sm-10-fr-19-fr-25-nfr-4-dr-9) og [runde 2 med den endelige vurderingen](qa-logg.md#2026-12-03--story-42-siste-manuelle-kontroll-sm-10-godkjent-endelig-krav--og-avvikskontroll-og-opprydding-sm-10-fr-19-fr-25-nfr-4-nfr-6-nfr-11-ux-dr7-ux-dr45-dr-5-dr-7-dr-9).
- [DESIGN.md](../_bmad-output/planning-artifacts/ux-designs/ux-G40-lyamouri-2026-11-15/DESIGN.md) og [`PRODUCT.md`](PRODUCT.md).

### 5. Kodekvalitet og arkitektur (10 %)

- [Arkitekturspinen](../_bmad-output/planning-artifacts/architecture/architecture-G40-lyamouri-2026-11-17/ARCHITECTURE-SPINE.md): beslutningene AD-1 til AD-17.
- [`tests/test_core_imports.py`](../tests/test_core_imports.py): testen av at kjernen bare importerer standardbiblioteket og egne moduler.
- [`pyproject.toml`](../pyproject.toml): avhengighetene og innstillingene for pytest og Ruff.

### 6. README og kjørbarhet (10 %)

- [Dette trenger du](../README.md#dette-trenger-du): programmene med minste versjon og testet versjon.
- [Oppsett](../README.md#oppsett) og [Når noe går galt](../README.md#når-noe-går-galt).
- [Klonetesten fra GitHub](qa-logg.md#2026-11-21--klonetest-fra-github-story-11-nfr-1-nfr-3-sm-2) (story 1.1).
- [Oppstart uten nett på macOS](qa-logg.md#2026-11-22--oppstart-uten-nett-på-macos-story-13-nfr-1-sm-2-dr-9) (story 1.3).
- [Story 4.1](qa-logg.md#2026-12-01--story-41-readme-for-sensor-oppsettstid-skjermbilder-og-review-dr-1-dr-2-dr-4-dr-7-dr-9-dr-10-sm-2-nfr-1-nfr-3-nfr-4-nfr-6-ad-13): README, oppsettstid og skjermbilder.

### 7. Ryddighet i repoet (5 %)

- [`.gitignore`](../.gitignore) og [`tests/test_gitignore.py`](../tests/test_gitignore.py).
- [Nøkler og hemmeligheter](../README.md#nøkler-og-hemmeligheter) og [Mapper og dokumenter](../README.md#mapper-og-dokumenter).
- [Git-forfatteridentiteter i historikken](qa-logg.md#2026-11-16--git-forfatteridentiteter-i-historikken-nfr-4) (16. november 2026).
- [Historikkskanningen](qa-logg.md#historikkskanning-nfr-4-ac-4) (story 4.4).
