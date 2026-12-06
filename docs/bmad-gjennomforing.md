# BMAD-gjennomføringen per story

Denne filen samler på ett sted hvordan BMAD-stegene ble gjennomført for hver story: om `bmad-build` og `bmad-code-review` ble startet som skills, hvem som bygde, om sjekkpunktet i steg 1 av reviewen ble holdt, og hvordan det ble kontrollert at reviewagentene ikke endret filer. Den er laget 5. desember 2026 (Forbedring 1) fra de lagrede øktene i [`.logs/mounia-03/sessions/`](../.logs/mounia-03/sessions/) og fra loggene. Ingen eldre tekst er endret, og tabellen rettferdiggjør ingen avvik: den viser hva eksportene og loggene viser.

**Slik er kildene brukt.** Hver celle har en kilde eller står som UNCERTAIN. Eksportene viser terminalen slik den så ut, og de skjuler verktøykall («ctrl+o to expand»), så de kan vise at en skill ble lastet eller at en agent ble startet, men ikke alltid hva som skjedde inne i et kall. Der eksportene ikke kan avgjøre noe, står UNCERTAIN, og ikke en gjetning. Der bare fraværet av en linje er beviset, står det slik.

- `1-2:1077` betyr linje 1077 i eksporten `1-2-2026-11-22.txt`. Navnene på eksportene står i [sporbarhetsfila](sporbarhet.md). Story 2.11 har to eksporter: `2-11a` er `2-11-2026-11-28.txt` og `2-11b` er `2-11-2026-11-29.txt`.
- `qa-logg.md:761` og `arbeidslogg.md:957` betyr linje i den filen slik den var 5. desember 2026. QA-loggen får bare tillegg, så de eldre linjenumrene endres ikke.
- «ja (1-5:34)» betyr at linjen `Skill(bmad-build)` eller `Skill(bmad-code-review)` står i eksporten på den linjen. «Ikke startet» og «ikke funnet» betyr at ingen slik linje står i eksporten (søkt 5. desember 2026 ved å telle `Skill(bmad-build` og `Skill(bmad-code-review` i hver eksport); da kan skillen ha vært brukt uten at eksporten viser det, og det er sagt der det er kjent.
- **Steg 1** er sjekkpunktet i `bmad-code-review` der omfanget bekreftes før de fire lagene starter. «Holdt» betyr at Claude stilte brukeren spørsmålet og ventet på svaret. «Ikke holdt» betyr at lagene ble startet uten det spørsmålet.
- **Skrivebeskyttet** er kontrollen av at reviewagentene ikke endret filer: kontrollsum eller fingeravtrykk av filene før og etter, eller en svakere kontroll.

## Tabellen

| Story | `bmad-build` som skill | Hvem bygde | `bmad-code-review` som skill | Steg 1 i reviewen | Skrivebeskyttet-kontroll | Review dokumentert i |
|---|---|---|---|---|---|---|
| 1.1 | ja (1-1:12, 2600) | underagent: del A (1-1:740), del B (1-1:3288) | ja (1-1:6820) | holdt (1-1:6850) | UNCERTAIN: en rapport sier «git status» var uendret (1-1:1413), metoden vises ikke | `qa-logg.md:377` |
| 1.2 | ja (1-2:1077) | inline (1-2:1112–1113, 1679); bare epic-konteksten kom fra en underagent (1-2:1116) | ja (1-2:2817) | holdt (1-2:2833) | UNCERTAIN: ikke funnet i eksporten | `qa-logg.md:462` |
| 1.3 | ja (1-3:433) | inline (1-3:426–428) | ja (1-3:1401) | holdt (1-3:1410) | UNCERTAIN: ikke funnet i eksporten | `qa-logg.md:598` |
| 1.4 | ja (1-4:24) | inline (1-4:287–288) | ja (1-4:1566) | holdt (1-4:1585) | UNCERTAIN: ikke funnet i eksporten | `qa-logg.md:666` |
| 1.5 | ja (1-5:34) | inline (1-5:452, 868) | ja (1-5:1552) | ikke holdt: ingen bekreftelse mellom 1-5:1552 og 1-5:1588; Claude gikk «rett videre til første steg» (1-5:1557–1558) | UNCERTAIN: ikke funnet i eksporten | `qa-logg.md:761` |
| 1.6 | ja (1-6:32) | inline (1-6:148, 277) | ikke funnet (fire lag startet uten Skill-linje, 1-6:314) | ikke aktuelt | UNCERTAIN: ikke funnet i eksporten | `qa-logg.md:815` |
| 1.7 | ja (1-7:31) | inline (1-7:129) | ja (1-7:478) | holdt (1-7:488) | UNCERTAIN: ikke funnet i eksporten | `qa-logg.md:873` |
| 1.8 | ja (1-8:43) | inline (1-8:146, 171) | ja (1-8:227) | ikke holdt: lagene startet rett etter «Granskingsmålet er identifisert» (1-8:232–234) | UNCERTAIN: ikke funnet i eksporten | `qa-logg.md:913` |
| 2.1 | ja (2-1:13) | inline (2-1:105–108) | ikke funnet (tre lag, 2-1:178) | ikke aktuelt | en gransker endret en fil og satte den tilbake; Claude sammenlignet med kopien fra før (`qa-logg.md:991`) | `qa-logg.md:973` |
| 2.2 | ja (2-2:14) | inline (2-2:97–100) | ikke funnet (fire lag, 2-2:148–151) | ikke aktuelt | hasher av alle filer, identiske (2-2:582, `qa-logg.md:1024`) | `qa-logg.md:1006` |
| 2.3 | ja (2-3:14) | inline (2-3:88, 96) | ikke funnet (fire lag, 2-3:245) | ikke aktuelt | hasher, identiske (`qa-logg.md:1058`; 2-3:649) | `qa-logg.md:1040` |
| 2.4 | ja (2-4:15) | inline (2-4:96, 123) | ikke funnet (fire lag, 2-4:128) | ikke aktuelt | hasher, identiske (2-4:548, `qa-logg.md:1093`) | `qa-logg.md:1073` |
| 2.5 | ja (2-5:15) | inline (2-5:213) | ikke funnet (fire lag, 2-5:371) | ikke aktuelt | hasher, identiske (2-5:673, `qa-logg.md:1132`) | `qa-logg.md:1113` |
| 2.6 | ja (2-6:15) | inline (2-6:107) | ikke funnet (fire lag, 2-6:193) | ikke aktuelt | hasher, identiske (2-6:548, `qa-logg.md:1170`) | `qa-logg.md:1152` |
| 2.7 | ja (2-7:18) | inline (2-7:123) | ikke funnet (fire lag, 2-7:227) | ikke aktuelt | hasher, identiske (2-7:576, `qa-logg.md:1255`) | `qa-logg.md:1237` |
| 2.8 | ja (2-8:26) | inline (2-8:184) | ikke funnet (fire lag, 2-8:310) | ikke aktuelt | hash av alle filer, identisk (2-8:668–675) | `qa-logg.md:1318` |
| 2.9 | ikke startet | inline (2-9:122; riktig ført i `arbeidslogg.md:957`) | ikke funnet (fire lag, 2-9:465) | ikke aktuelt | fingeravtrykk av arbeidstreet, identisk (2-9:462, 1004) | `qa-logg.md:1402` |
| 2.10 | ikke startet (bare `sesjonslogg`, 2-10:2540) | inline (2-10:1428) | ja (2-10:2646); den første gjennomgangen var manuell, uten skillen (2-10:1524, `qa-logg.md:1591`) | ikke holdt: sjekkpunktet ble ikke stoppet for en egen bekreftelse (`qa-logg.md:1616`) | kontrollsum av treet, identisk (2-10:2002) | `qa-logg.md:1467`, `1582`–`1617` |
| 2.11 | ja (2-11a:25); igjen for rettingen (2-11b:1945) | inline (2-11a:91, 286) | ja, to kjøringer (2-11a:384; 2-11b:1994) | ikke holdt i noen av dem (2-11a:389–394; 2-11b:1997–1998, «uten å stoppe for ny bekreftelse») | fingeravtrykk av filene, identisk (2-11a:989, 1119) | `qa-logg.md:1747`, `1826` |
| 2.12 | ja (2-12:24) | inline (2-12:89–90) | ikke funnet (tre lag, 2-12:263–269) | ikke aktuelt | UNCERTAIN: ikke funnet i eksporten | `qa-logg.md:1979` |
| 3.1 | ja (3-1:226) | UNCERTAIN: eksporten viser at implementeringen startet i hovedøkta (3-1:248), men ingen byggeagent og intet utsagn om at bygget var inline | ikke funnet (tre lag, 3-1:262) | ikke aktuelt | en rapport sier at reviewerne ikke rørte filene (3-1:608); metoden vises ikke: UNCERTAIN | `qa-logg.md:2122` |
| 3.2 | ja (3-2:45) | UNCERTAIN: ingen byggeagent og intet utsagn i eksporten | ikke funnet (tre lag, 3-2:242) | ikke aktuelt | «prosjekttreet er uendret» (3-2:517); metoden vises ikke: UNCERTAIN | `qa-logg.md:2313` |
| 3.3 | ja (3-3:53) | UNCERTAIN: ingen byggeagent og intet utsagn i eksporten | ikke funnet (tre lag, 3-3:234) | ikke aktuelt | treet byte-identisk før og etter (3-3:508, 527) | `qa-logg.md:2390` |
| 4.1 | ja (4-1:75) | underagent (4-1:271) | ikke funnet (tre lag, 4-1:670); skillen lot seg ikke rendre (`qa-logg.md:2544`) | ikke aktuelt | kontrollsum før og etter (4-1:668, 1268, 1517) | `qa-logg.md:2479` |
| 4.2 | ikke startet | underagent (4-2:177; riktig ført i `arbeidslogg.md:1208`) | ja (4-2:99 lastet; selve reviewen startet først 4-2:410–445, etter at brukeren spurte om den, 4-2:419–428) | holdt (4-2:432–433) | kontrollsum, uendret (4-2:898) | `qa-logg.md:2588`, `2643` |
| 4.3 | ja (4-3:96) | underagent (4-3:204) | ja (4-3:338) | holdt (4-3:347) | kontrollsum, identisk før og etter (4-3:939) | `qa-logg.md:3030`, `3072` |
| 4.4 | ikke startet | underagent (4-4:303) | ja (4-4:557) | ikke holdt (4-4:562–563) | svakere: HEAD, `git status`, hashen av `git diff HEAD` og stash-listen, ikke en kontrollsum av treet (`qa-logg.md:3302`) | `qa-logg.md:3148`, `3297`–`3302` |

**Tellingen fra tabellen (27 stories).** `bmad-build` ble startet som skill i 23 og ikke i 4 (2.9, 2.10, 4.2 og 4.4). Bygget gikk til en underagent i 5 (1.1, 4.1, 4.2, 4.3 og 4.4) og ble gjort i hovedøkta i 19 (1.2 til 1.8 og 2.1 til 2.12); for 3.1, 3.2 og 3.3 er det UNCERTAIN i 3, fordi eksportene bare viser at ingen byggeagent ble startet. 5 + 19 + 3 = 27. `bmad-code-review` ble startet som skill i 12 (1.1 til 1.5, 1.7, 1.8, 2.10, 2.11, 4.2, 4.3 og 4.4) og er ikke funnet i 15 (1.6, 2.1 til 2.9, 2.12, 3.1 til 3.3 og 4.1). I de 15 viser tabellen at lagene ble startet som underagenter i hver rad som har en linje for dem (1.6, 2.1 til 2.9, 2.12, 3.1 til 3.3 og 4.1, alle med «fire lag» eller «tre lag» og en linje); «ikke funnet» betyr at eksporten ikke viser skillen, ikke at den ikke ble brukt. Av de 12 ble steg 1 holdt i 7 og ikke holdt i 5 (1.5, 1.8, 2.10, 2.11 og 4.4).

## Avvik som allerede var ført

Dette er avvikene som loggene hadde ført før tabellen ble laget. Avvikene som tabellen viser og som ikke var samlet, står i neste seksjon.

- **BMAD Code Review-kommentarene på [PR #54](https://github.com/IBE160-2026/G40-lyamouri/pull/54) (story 2.11) og [PR #58](https://github.com/IBE160-2026/G40-lyamouri/pull/58) (story 2.12)** kom to dager etter flettingen. Dette er ført som et dokumentert historisk avvik i [«Kjente avvik» i sporbarhetsfila](sporbarhet.md#kjente-avvik) og i QA-loggen (oppføringen «BMAD-kommentarer for PR #54 og #58», `qa-logg.md:2274`). Ingenting er endret.
- **Story 2.1:** en gransker endret en fil i arbeidstreet (`qa-logg.md:991`).
- **Story 2.10:** den første gjennomgangen var manuell, og steg 1 ble ikke stoppet (`qa-logg.md:1591`, `1616`).
- **Story 4.1:** `bmad-code-review` lot seg ikke rendre (`qa-logg.md:2544`); i 4.2 er feilen forklart med at `render_skill.py` ble kjørt manuelt på en skill uten `workflow.md` (4-2:102–104).
- **Story 4.4:** `bmad-build` ble ikke startet som skill, steg 1 ble ikke holdt, og kontrollen av reviewagentene var svakere enn i story 4.3 (`qa-logg.md:3301`–`3302`, `3345`).
- **Opprydningen i story 2.11 ([PR #56](https://github.com/IBE160-2026/G40-lyamouri/pull/56))** har ingen BMAD Code Review-kommentar (sporbarhetsfila, «Kontrollene gjentatt på siste commit»).

## Avvik som tabellen viser og som ikke var samlet før

Disse er bygd bare fra cellene i tabellen over, med de samme kildene. Det som allerede var ført, er sagt for hvert punkt.

- **(a) Steg 1 i reviewen ble ikke holdt** i 1.5 (1-5:1552–1588), 1.8 (1-8:232–234) og 2.11, begge kjøringer (2-11a:389–394; 2-11b:1997–1998). Det står ikke noe notat om det i loggene. For 2.10 (`qa-logg.md:1616`) og 4.4 (`qa-logg.md:3301`) var det ført.
- **(b) `bmad-build` ble ikke startet som skill** i 2.9 og 4.2. Arbeidsloggen har byggeren riktig (`arbeidslogg.md:957` og `1208`), men sier ikke at skillen mangler. For 2.10 og 4.4 var det ført.
- **(c) `bmad-code-review` er ikke funnet som skill** i 15 stories: 1.6, 2.1 til 2.9, 2.12, 3.1 til 3.3 og 4.1. Eksportene skjuler verktøykall, så «ikke funnet» beviser ikke at skillen ikke ble brukt. For 4.1 var det ført (skillen lot seg ikke rendre, `qa-logg.md:2544`).
- **(d) Tre review-lag i stedet for fire** i 2.1, 2.12, 3.1, 3.2, 3.3 og 4.1, slik cellene i tabellen viser («tre lag»).
- **(e) Metoden for den skrivebeskyttede kontrollen er UNCERTAIN** for 1.1 til 1.8, 2.12, 3.1 og 3.2: eksportene viser ingen kontrollsum eller et fingeravtrykk, eller bare et utsagn uten metode.

Dette er funn fra tabellen 5. desember 2026, ikke en vurdering av kvaliteten på reviewene. Der tabellen viser reviewagenter og sporbarhetsfila har en BMAD Code Review-kommentar på story-PR-en, ble den uavhengige reviewen likevel gjennomført.

## Story 4.4: hva oppdraget sa, og hva som er Claudes tolkning

Oppdraget til story 4.4 står først i eksporten [`4-4-2026-12-04.txt`](../.logs/mounia-03/sessions/4-4-2026-12-04.txt). Linjenumrene under er fra den filen.

- Linje 8–9: «Gjennomfør Story 4.4 fra oppdatert main med full BMAD-prosess fra start til avslutning.»
- Linje 39–40: «Gjennomfør alle obligatoriske BMAD-steg med full sporbarhet.» og «Bruk byggeagent basert på godkjent storyspesifikasjon.»
- Linje 45–47: «Gjennomfør faktisk BMAD Code Review med skrivebeskyttede reviewagenter. Verifiser at reviewagentene ikke endrer filer.»
- Linje 58: «Identifiser og håndter avvik selvstendig.» (om lenkene og permalenkene)
- Linje 79–81: «Arbeid selvstendig, effektivt og grundig. Identifiser og håndter nødvendige krav og avvik proaktivt. Samle spørsmål og godkjenninger. Unngå unødvendige kontroller, gjentakelser, dobbeltarbeid og tokenbruk.»
- Linje 82–84: «Ikke erklær Story 4.4 ferdig før alle obligatoriske krav er verifisert og eventuelle avvik er håndtert eller begrunnet.»
- Linje 293–299, etter at brukeren hadde godkjent spesifikasjonen: «… start byggeagenten uten ny godkjenningsrunde. Følg alle kravene i den opprinnelige prompten.»

**Sitatene er verifisert mot eksporten (linjeskift og punktmarkører er normalisert); presiseringen er brukerens instruksjon 5. desember 2026.** Oppdraget krevde «alle obligatoriske BMAD-steg» (linje 39), og «Arbeid selvstendig» (linje 79) var ikke tillatelse til å hoppe over noe av dem. Setningene om selvstendighet gjelder å samle spørsmål og godkjenninger og å unngå unødvendige kontroller; kravet om å ikke erklære storyen ferdig før alle obligatoriske krav er verifisert (linje 82–84) står i samme avsnitt. Den motsatte lesingen finnes også: linje 79–81 («Unngå unødvendige kontroller, gjentakelser, dobbeltarbeid og tokenbruk») handler om unødvendige kontroller og gjentakelser, og det kan leses som støtte for å korte ned et sjekkpunkt; linje 82–84 sier at storyen ikke skal erklæres ferdig før alle obligatoriske krav er verifisert. Brukerens beslutningsmelding (linje 293–299) gjentar at alle kravene i den opprinnelige prompten gjelder.

**Det som er Claudes tolkning.** Begrunnelsen «oppdraget ba om selvstendig kjøring» for at sjekkpunktet i steg 1 ikke ble holdt (`qa-logg.md:3301`) og setningen «siden du ba meg gjøre reviewen selv» i eksporten (4-4:562–563) er Claudes egen tolkning. De tre meldingene fra brukeren før reviewen (4-4:8, 144 og 293) inneholder ingen setning som ber Claude gjøre reviewen selv eller hoppe over steg 1. Byggingen gikk til en byggeagent (4-4:303), som oppdraget ba om, men `bmad-build` ble ikke startet som skill (ingen `Skill(bmad-build)` i eksporten). UNCERTAIN: om Claude leste stegfilene til skillene gjennom skallkommandoer som eksporten skjuler.

## Gruppen har ett medlem

Gruppen har ett medlem. Læreren skrev i [tilbakemeldingen på briefen](../_bmad-output/planning-artifacts/briefs/brief-G40-lyamouri-2026-09-18/tilbakemelding-product-brief.md) (linje 16) at avgrensningen «gjør et vanskelig forslag mulig å gjennomføre for én person». Det er lærerens vurdering av avgrensningen, ikke en godkjenning av gruppens sammensetning.

## Planleggingsfasen: hva som finnes og hva som ikke finnes

De lagrede øktene i `sessions/` dekker bare story 1.1 til 4.4. Planleggingsfasen (brainstorming, research, PRD, UX, arkitektur, epics, sprintplan) har ikke lagrede eksporter av øktene, så ordlyden i promptene derfra finnes ikke i repoet, og **ingen promptekst er rekonstruert her**. Det som finnes:

- Sesjonslogger i [`.logs/mounia-03/`](../.logs/mounia-03/) med numrene 985 til 990 og 993 til 999 (fra 31. oktober til 18. november 2026). Numrene 991 og 992 finnes ikke i mappen, og grunnen er ikke dokumentert.
- 11 `.memlog.md`-filer under [`_bmad-output/`](../_bmad-output/) (talt med `git ls-files` 5. desember 2026): brainstorming 1, brief 1, PRD 1, research 4, UX 2 (én i arkivet) og arkitektur 2 (én i arkivet).
- Arkivet [`_bmad-output/planning-artifacts/archive/`](../_bmad-output/planning-artifacts/archive/) med de forrige versjonene av arkitekturen, epics, PRD-utkastene, story 1.1 og UX-designet.
- [Arbeidsloggen](arbeidslogg.md) og [KI-styringsloggen](ki-styringslogg.md) for beslutningene underveis.

## Forbedring 2: BMAD-gjennomføringen

Forbedring 2 er ikke en story og har ingen rad i tabellen over. Kildene er eksporten [`forbedring-2-2026-12-06.txt`](../.logs/mounia-03/sessions/forbedring-2-2026-12-06.txt) (linjenumrene er fra den maskerte filen) og [spesifikasjonen](../_bmad-output/implementation-artifacts/spec-improvement-2-quality-assurance-and-stability.md).

| Steg | Hva som ble gjort | Kilde |
|---|---|---|
| `bmad-build` som skill | Ja | forbedring-2:96 |
| Bygging | Fire `general-purpose` byggeagenter uten forhåndskontekst (G1 til G4), hver med spesifikasjonen og én gruppe; byggecommitene kom før reviewen | forbedring-2:912 (godkjenning), spesifikasjonens Implementation Notes |
| `bmad-code-review` som skill | Ja | forbedring-2:1270 |
| Steg 1 i Code Review | Holdt: omfanget og kontrollsummen ble lagt frem, og brukeren bekreftet før lagene startet | forbedring-2:1303 og 1321 |
| Reviewlag | Fire skrivebeskyttede Explore-lag uten skrive- og redigeringsverktøy | triageloggen i spesifikasjonen |
| Skrivebeskyttet | Kontrollsum av alle filer i arbeidstreet identisk før og etter (`ea8eaf120ccb90eb9441fa4ceca9c8f7e24da878981ea42d552899d82ced421d`) | forbedring-2:1303 |
| Rettinger | Fem commits, én per rotårsak, av de gjenopptatte byggeagentene | KI-styringsloggen, tilfelle 67 |

**Avvik fra den obligatoriske prosessen, ført rett ut.** (1) G4-byggeagenten fikk ikke opprette måledatabasen, og hovedøkta kjørte skriptet etter reviewrettelsene, så skriptets database-kode var ikke kjørt da reviewlagene leste det. (2) Byggets eget steg 4 og 5 ble ikke kjørt; reviewen ble gjort med `bmad-code-review`-skillen på brukerens oppdrag, slik som i Forbedring 1. (3) Diffen mot grunnlinjen ble ikke skrevet til en egen fil i steg 3; hver gruppes diff ble lest før commit. (4) Reviewrettelsene ble gjort av byggeagentene og ikke av en ny agent per rettelse. Det er ikke funnet andre avvik. Eksporten viser terminalen og skjuler verktøykall, så det er ikke utelukket at den utelater detaljer.
