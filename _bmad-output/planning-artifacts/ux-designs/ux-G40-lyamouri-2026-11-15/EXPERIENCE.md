---
name: 'Prognose'
status: final
created: '2026-11-15'
updated: '2026-12-05'
sources:
  - '_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/prd.md'
  - '_bmad-output/planning-artifacts/prds/prd-G40-lyamouri-2026-11-02/tilbakemelding-prd.md'
  - 'DESIGN.md'
---

# Prognose — Experience Spine

> Responsive web for one purchasing manager per company: made for the office PC, and usable on an iPad and a phone. [DESIGN.md](DESIGN.md) owns how Prognose looks; this spine owns how it works. The approved mockup is [mockups/konsept-d-kombinert.html](mockups/konsept-d-kombinert.html): Produktoversikt with «Denne uken», Produktside, and a product without a forecast, all in the desktop layout; the narrower and touch layouts are fixed only in the spines (Responsive & Platform). Innlogging and Samlet bestillingsoversikt have wireframes below. The spines win on any conflict with a mockup, and the known differences are listed under Open Questions and Assumptions.

## Foundation

- **Surface:** a current browser on a PC or laptop, an iPad or a phone, with one responsive layout and the same functions everywhere (NFR-6). The office PC stays the main case (UJ-1). Dark mode and print are not required and not designed.
- **Users:** one role per company (PRD §2.2). Prognose recommends and the user decides: nothing in the interface places an order (PRD §7).
- **Language:** Norwegian bokmål throughout, with the glossary labels from PRD §3 used verbatim and no synonyms (NFR-5).
- **Technology posture:** plain semantic HTML and CSS with the tokens in DESIGN.md, no UI library. Every function works through links and forms; scripts may only enhance (arrow keys in the list, keeping scroll positions, sending the unusual-weeks switch, scrolling a long chart to its newest weeks, and enabling on Innstillinger the setting that the chosen method uses); the chart is SVG rendered on the server (AD-11). Everything is served locally, with no web fonts and no CDN (NFR-1). The architecture fixes the framework, how the chart is rendered and the URLs; the mockup's addresses (`/produkter/`, `/produkter/10012/`) only illustrate.
- **Accessibility target:** WCAG 2.2 AA (NFR-11); see Accessibility Floor.

## Information Architecture

| Surface | Reached from | Purpose | Visual reference |
|---|---|---|---|
| Innlogging | the app root, and every page when logged out (FR-1) | log in with customer number and password | wireframe below (spine-only) |
| Produktoversikt | after login; «Produktoversikt» in the app header | «Denne uken» beside the product list: what to order soon, in R-12 order (FR-24) | [mockup](mockups/konsept-d-kombinert.html), screen 1 |
| Produktside | a card or row in the list; «Start med …»; previous and next | decide one product: suggestion, trust, chart, calculations, explanation (FR-25, FR-35, FR-21, FR-26, FR-27) | [mockup](mockups/konsept-d-kombinert.html), screen 2 and the no-forecast state |
| Innstillinger | «Endre innstillinger» in the settings bar | change the company settings (FR-20 to FR-22) | spine-only (table below) |
| Samlet bestillingsoversikt | «Samlet bestillingsoversikt» in the app header; step 3 of the week path | every product's suggested or adjusted quantity for the meeting (FR-30, Should) | wireframe below (spine-only) |
| Ikke funnet | an unknown address, or another company's product (FR-2, NFR-10) | say that the page does not exist and link back | spine-only |
| Feilside | a database or server error, or an expired form (NFR-10) | say what went wrong and what to do next | spine-only |

- **App header** on every page: the company and the latest data week, then «Produktoversikt», «Samlet bestillingsoversikt» (only when FR-30 is built) and «Logg ut». When logged out it shows only the wordmark.
- **Settings bar** on every page after login.
- **List and product together:** on Produktoversikt and Produktside the product list stays on the left. Selecting a product changes the right side and the address, so each product has its own link, and Back works (NFR-10).
- **No modals.** Innstillinger is a page of its own and returns to the page you came from.

### Wireframe: Innlogging (spine-only)

```
┌─ App header: «Prognose» (no navigation when logged out) ─────────────────────┐
│                                                                              │
│             ┌─ Login panel (max 420 px) ─────────────────────┐               │
│             │ Logg inn                                       │               │
│             │ Prognose foreslår hvor mye du bør bestille     │               │
│             │ neste uke, og viser hvordan tallene er regnet. │               │
│             │                                                │               │
│             │ ! Feil kundenummer eller passord.              │ ← after a     │
│             │                                                │   failed try  │
│             │ Kundenummer                                    │               │
│             │ [__________________________]                   │               │
│             │ Passord                                        │               │
│             │ [__________________________]                   │               │
│             │                                                │               │
│             │ [ Logg inn ]                                   │               │
│             │                                                │               │
│             │ Innloggingen for testbedriftene står i README. │               │
│             └────────────────────────────────────────────────┘               │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Wireframe: Samlet bestillingsoversikt (spine-only, FR-30, Should)

```
┌─ App header ── Produktoversikt · [Samlet bestillingsoversikt] · Logg ut ──────┐
├─ Settings bar ───────────────────────────────────────────────────────────────┤
│ Samlet bestillingsoversikt                                                   │
│ Bestillingene for neste uke, uke 46. Prognose bestiller ingenting: ta        │
│ listen med til innkjøpsmøtet.                                                │
│                                                                              │
│ (1) Se hva som haster  (2) Gå gjennom produktene  (●3) Ta med den samlede    │
│  done                   done                        bestillingsoversikten    │
│                                                                              │
│ ┌─ Combined order table ───────────────────────────────────────────────────┐ │
│ │ Varenr.  Produkt                   Bestillingsmengde   Merking           │ │
│ │ 10007    Isskrape                                  7   Foreslått         │ │
│ │ 10012    Strøsand 25 kg            13 (foreslått 11)   [Justert av deg]  │ │
│ │ 10031    Lyspære LED E27 9 W                       9   Foreslått         │ │
│ │ 10004    Skruer 4×40 mm, 200 stk.                  4   Foreslått         │ │
│ │ 10040    Snøskuffe aluminium                       –   Uten prognose     │ │
│ │ 10001    Malertape 25 mm                           0   Foreslått         │ │
│ │ … 24 produkter til                                                       │ │
│ │ Totalt                                            33                     │ │
│ └──────────────────────────────────────────────────────────────────────────┘ │
│ [ Tilbake til produktoversikten ]                                            │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Innstillinger (spine-only)

The page starts with «Endringen gjelder alle produkter i bedriften.» (FR-21) and has one field per setting (FR-20):

| Setting | Control | Values | Notes |
|---|---|---|---|
| Prognosemetode | radio buttons «Glidende gjennomsnitt» and «Eksponentiell glatting» | default glidende gjennomsnitt | |
| Vindu | number field, unit «uker» | 2–12, default 3 | with exponential smoothing: disabled, «Ikke i bruk med eksponentiell glatting.»; with the script, enabled as soon as «Glidende gjennomsnitt» is chosen, before saving |
| Glattingsfaktor | number field | 0,1–0,9, default 0,3 | with the moving average: disabled, «Ikke i bruk med glidende gjennomsnitt.»; with the script, enabled as soon as «Eksponentiell glatting» is chosen, before saving |
| Scenarioprosent | number field, unit «%» | 0–50, default 10 | |
| Sikkerhetsmargin | number field, unit «%» | 0–100, default 10 | |
| Uvanlige uker | radio buttons «Tas med» and «Holdes utenfor» | default tas med | also the switch below the chart |
| Sesongjustering | checkbox | off by default | only when FR-9 is built |

«Lagre» applies the change to every product at once and returns to the page you came from with the confirmation message. «Avbryt» returns without changes. Number fields accept a decimal comma or a decimal point (NFR-10), and a value whose extra decimals are all zero counts as that number: 10,0 is 10 and 0,30 is 0,3. The method and the setting it uses are saved together; without the script, a field that is disabled for the saved method is changed in a second save. With the script, a status region (`role="status"`) that is empty when the page loads and out of sight says, when the method changes, which two fields the choice switches: the label of each with the note or hint that the page already shows for it, so that enabling and disabling a field is not silent to a screen reader.

## Voice and Tone

Microcopy. The aesthetic posture is in DESIGN.md (Brand & Style).

| Do | Don't |
|---|---|
| «Foreslått bestillingsmengde for neste uke, uke 46» | «Smart anbefaling!» |
| «Prognose foreslår ingen mengde for dette produktet. Du bestemmer bestillingen selv.» | «Feil: prognose kunne ikke beregnes» |
| «Uke 38 og 39: utsolgt, holdt utenfor beregningen.» | «Datakvalitetsproblem oppdaget» |
| Glossary labels verbatim: «Lagerbeholdning», «Uker dekning», «Tillitsmerke», «Grunnprognose» | Synonyms: «beholdning», «dekningsgrad», «score», «basisprognose» |
| «10 %», «14,3», «−40,00» | «10%», «14.3», «-40» |
| Prognose speaks in the third person («Prognose foreslår …») and calls the user «du» | «Vi», «systemet», «KI-en» |
| Short, complete sentences that end with a full stop | Exclamation marks, emojis, urgency words beyond «Se hva som haster» |

## Message Catalogue

The copy source for every warning, note, confirmation and error (FR-25 checks each one "with its Norwegian text"). Texts in square brackets are filled from the calculation result; everything else is fixed. «PRD» means the text is fixed there, and «UX» that this spine fixes it.

| Message | When | Norwegian text | Source |
|---|---|---|---|
| Login error | wrong customer number or password | «Feil kundenummer eller passord.» | PRD FR-1 |
| Stockout weeks (warning) | stockout weeks in the recent period | «Uke [38 og 39]: utsolgt, holdt utenfor beregningen.» | UX, FR-15 |
| Unusual weeks (warning) | unusual weeks in the recent period | «Uke [42]: uvanlig høyt salg ([31]), tatt med i beregningen.» When excluded: «… holdt utenfor beregningen.» Several: «Uke [40 og 42]: uvanlig høyt salg ([29 og 31]), …» | UX, FR-16 |
| Level shift | a level-shift week in the recent period | In the reason (Must): «Middels: nytt nivå de siste 12 ukene.» Warning (Should): «Etterspørselen ser ut til å ha endret nivå.» | PRD FR-17, FR-17b |
| Old data (warning) | latest valid week more than 8 weeks before the latest data week | «Det har gått [9] uker siden siste gyldige uke, så prognosen bygger på gamle data.» | UX, FR-18 |
| Insufficient data, few weeks | fewer than 3 valid weeks | List: «Ingen prognose: færre enn 3 gyldige uker». Warning: «Produktet har bare [2] gyldige salgsuker. Prognose trenger minst 3 for å lage en prognose.»; with one valid week «Produktet har bare [1] gyldig salgsuke. Prognose trenger minst 3 for å lage en prognose.», and with none «Produktet har [0] gyldige salgsuker. Prognose trenger minst 3 for å lage en prognose.» (no «bare» with none; SM-10 round 1, 2026-12-03) | PRD FR-24; UX, FR-8 |
| Insufficient data, window | moving average with fewer calculation weeks than the window | List: «Ingen prognose: færre uker enn vinduet». Warning: «Glidende gjennomsnitt over [12] uker trenger [12] uker brukt i beregningen. Produktet har [10].» | UX, FR-8 |
| Seasonal pattern (warning, Should) | R-17 pattern not used | «Produktet har tydelig sesongvariasjon som prognosen ikke tar hensyn til.» | PRD FR-36 |
| Flat weeks 2 and 3 (note) | no seasonal adjustment | «Uke 2 og 3 viser samme tall som uke 1 fordi metoden ikke tar hensyn til trend eller sesong.» | PRD FR-7 |
| Seasonal adjustment not possible (note, Should) | R-14 step 4 | «Sesongjustering kunne ikke brukes for dette produktet, så ukeprognosene er regnet uten.» | UX, FR-9 |
| Overstock (note, Should) | suggestion 0 and stock above 0 | «Lagerbeholdningen dekker forventet behov neste uke.» | PRD FR-14 |
| Stock not lasting (note, Could) | FR-33 | «Lageret og bestillingen dekker ikke uke 2 og 3.» | UX, FR-33 |
| Scenario text | next to the scenarios | «Scenarioene viser hva som skjer hvis salget blir [10] % høyere eller lavere. De er ikke sannsynligheter.» | PRD FR-10 |
| Order calculation line | always, with a forecast | «Prognose [14,3] + sikkerhetsmargin [10] % ([1,4]) − lager [5] = [10,77] → foreslått bestillingsmengde [11]». When the suggested quantity is 0 and the stock on hand is above 0 (the stock covers the need): «… → foreslått bestillingsmengde 0 (lageret dekker behovet)»; with no stock and no expected sales the line ends «… foreslått bestillingsmengde 0» (E23). Then «Tallene er avrundet for visning.» | PRD FR-12 |
| Safety-margin text | below the order calculation line | «Sikkerhetsmarginen er en enkel tommelfingerregel. Leveringstid og varer som allerede er bestilt, er ikke tatt med.» | PRD FR-12 |
| Forecast calculation | always, with a forecast | «Glidende gjennomsnitt, [3] uker: ([16] + [12] + [15]) / [3] = [14,3]» or «Eksponentiell glatting, faktor [0,3]: [0,3] × [15] + [0,7] × [13,3] = [13,8]» | PRD FR-35 |
| Status tag sentence | below the sales table | Explains the tags that are on the table, in this order: ««Brukt» viser de [3] ukene i glidende gjennomsnitt.» (exponential smoothing: ««Brukt» viser alle beregningsukene i eksponentiell glatting.»); «Uke [38 og 39] er utsolgte uker og er holdt utenfor beregningen.» (singular: «Uke [38] er en utsolgt uke …»); «Uke [42] er en uvanlig uke og er tatt med, fordi innstillingen er «tas med».» (plural «uvanlige uker»; with the setting off: «… er holdt utenfor, fordi innstillingen er «holdes utenfor».»); «Uke [43, 44 og 45] er nytt nivå og er alltid tatt med i beregningen.» Only the tags on the table are explained, so «Brukt» is left out when no used week is shown. Without a forecast the calculation is not mentioned: «Uke [42] er en uvanlig uke.», «Uke [43, 44 og 45] er nytt nivå.» | UX, FR-15 to FR-17 |
| Weeks left out (text) | «Prognoseutregning», when a week is left out | «Holdt utenfor: uke [38 og 39] (utsolgt).» Several kinds in one sentence, stockout weeks first and each kind in time order: «Holdt utenfor: uke [42 og 43] (utsolgt), uke [44] (uvanlig).» A list that holds a week before the last 12 weeks writes the year on every week («uke 10/2025 og 11/2025»); the first week of a new year always has it. With unusual weeks excluded and at least one unusual week left out: «[3] uker brukt i beregningen.» | UX, FR-15, FR-16, UX-DR42 |
| No sales weeks | product without a sales week | In place of the sales table and of the chart: «Produktet har ingen salgsuker.» | UX, FR-8 |
| Chart subtitle | below the heading «Hva skjer med salget?» | «Salgshistorikk for alle [104] ukene og prognose for de neste tre ukene». Without a forecast: «Salgshistorikk for alle [8] ukene». One week: «Salgshistorikk for den ene uken». | UX, FR-25 |
| Chart title | the chart's accessible name | «Salg per uke og prognose for [Strøsand 25 kg]»; without a forecast: «Salg per uke for [Snøskuffe aluminium]» | UX, NFR-11 |
| Chart summary | the chart's accessible description | Each sentence only when it applies, in this order: «Linjediagram over salg per uke, [104] uker, fra uke [10/2025] til uke [45/2026].» (one week: «Linjediagram over salg for uke [45].»; a history of more than 12 weeks writes the year on both ends); «Utsolgt: uke [38 og 39].»; «Uvanlig høyt salg: uke [42] ([31]), tatt med i beregningen.» (several: «uke [42 og 50] ([31 og 28])»; left out: «… holdt utenfor beregningen.»); «Nytt nivå: uke [43, 44 og 45].»; when none of the three: «Ingen uker er utsolgte, uvanlige eller nytt nivå.»; «Prognose for uke [46, 47 og 48]: [14,3] per uke, med scenarioer fra [12,9] til [15,8].» or «Ingen prognose for dette produktet.» | UX, FR-15 to FR-17, NFR-11 |
| Chart note | below the chart | «Tallene i diagrammet står i tabellene under «Slik er tallene regnet ut».» | EP Story 2.10, NFR-11 |
| Chart scroll hint | between the chart and its legend, only while the chart frame is wider than its content area | «Rull sidelengs for å se eldre uker.» It is in the page hidden; the script shows it only while the frame can scroll sideways and ties it to the frame with `aria-describedby` only then. Without the script, or when the chart fits, no sentence shows. | Improvement 2, NFR-6 |
| Chart table | the disclosure under the note | The disclosure «Tabell med alle ukene i grafen» holds one table with the columns «Uke», «Solgt» and «Status», one row per week of the chart, oldest first, with the status words of the sales table without «brukt». A history of more than 12 weeks writes the year on every week. | UX, NFR-11 |
| Chart legend | below the chart | Always all six, with or without such weeks: «Solgt», «Utsolgt uke, ikke brukt», «Uvanlig uke, tatt med» (with the setting «holdes utenfor»: «Uvanlig uke, holdt utenfor», a hollow triangle), «Nytt nivå», «Prognose», «Optimistisk og pessimistisk scenario». | UX, FR-15 to FR-17, NFR-7 |
| Chart labels | inside the chart | «De neste tre ukene», «Siste 12 uker», «Optimistisk [15,8]», «Normal [14,3]», «Pessimistisk [12,9]», «Enheter per uke» (at the left, and repeated at the right edge with the scale), «Uke». The two scroll frames are named «Diagram over salg og prognose» and «Alle ukene i diagrammet med salg og status». | UX, FR-25, NFR-6 |
| Confidence label reason | always | «[Høy, Middels or Lav]: [deciding condition].», then any other active warnings. Examples: «Høy: minst 104 uker salgshistorikk, minst 100 gyldige uker og ingen varsler.» «Middels: 2 utsolgte uker og 1 uvanlig uke de siste 12 ukene.» «Middels: kortere salgshistorikk enn 104 uker.» «Middels: færre enn 100 gyldige uker.» «Lav: ingen prognose, fordi produktet har for få gyldige salgsuker (2 av minst 3).» (the first number is the product's valid weeks) «Lav: ingen prognose, færre uker enn vinduet.» «Lav: færre enn 12 gyldige uker. 1 utsolgt uke de siste 12 ukene.» «Middels: gamle data, 9 uker siden siste gyldige uke.» (guard case: it cannot occur under R-15 and R-16 today, because old data means at least 9 sold-out weeks among the last 12 and the stockout phrase then comes first; the wording is fixed here so that it holds if the rules change). When several conditions for the same label apply, the first in R-16 order decides: an active warning, then a sales history shorter than 104 weeks, then fewer than 100 valid weeks. The stockout, unusual-week and level-shift warnings of the recent period are one phrase before «de siste 12 ukene», in R-15 order («2 utsolgte uker, 1 uvanlig uke og nytt nivå de siste 12 ukene»); old data is its own phrase, «gamle data, [9] uker siden siste gyldige uke», and after another warning the sentence «Gamle data, [9] uker siden siste gyldige uke.» The warning that a condition names is not repeated (insufficient data after «Lav: ingen prognose …»). | PRD FR-19 format; UX texts, R-16 |
| No decision | product without a forecast | «Prognose foreslår ingen mengde for dette produktet. Du bestemmer bestillingen selv.» | UX, FR-8 |
| Settings area | wherever settings can change | «Endringen gjelder alle produkter i bedriften.» | PRD FR-21 |
| Settings confirmation | after a change | «Innstillingen er endret: [sikkerhetsmargin] er nå [50] %.», then one line per affected value: «[Foreslått bestillingsmengde]: [11] → [17]». No difference: «[Grunnprognose]: [14,3] → [14,3] (uendret)». A change that removes or gives a forecast shows «–» for the missing value: «[Grunnprognose]: [14,3] → –» | PRD FR-21 format; UX for «(uendret)» and «–» |
| Settings confirmation, several settings | one save changes more than one setting | «Innstillingene er endret: [vindu er nå 4 uker], [sikkerhetsmargin er nå 50 %] og [uvanlige uker holdes nå utenfor].», then the affected values of all of them once each, in the order «Grunnprognose», «Optimistisk scenario, uke 1», «Pessimistisk scenario, uke 1», «Foreslått bestillingsmengde». The clauses are «prognosemetode er nå [glidende gjennomsnitt]», «vindu er nå [4] uker», «glattingsfaktor er nå [0,5]», «scenarioprosent er nå [20] %», «sikkerhetsmargin er nå [50] %», «uvanlige uker tas nå med» and «uvanlige uker holdes nå utenfor». | EP Story 3.2, PRD FR-21 |
| Settings confirmation, nothing changed | a save that changes no setting | «Ingen innstillinger er endret.» alone. | EP Story 3.2, NFR-10 |
| Value out of range | FR-20 | «[Sikkerhetsmargin] må være mellom [0] og [100] %. Den forrige verdien er beholdt.» | UX, FR-20 |
| Not a number | empty or non-numeric input | «Skriv et tall, for eksempel 10 eller 0,3. Den forrige verdien er beholdt.» | UX, NFR-10 |
| Setting not in use | FR-20 | «Ikke i bruk med eksponentiell glatting.» / «Ikke i bruk med glidende gjennomsnitt.» | UX, FR-20 |
| Decimal in a whole-number setting | FR-20, NFR-10 (Story 3.1) | «[Vindu] må være et helt antall uker, for eksempel [3]. Den forrige verdien er beholdt.» / «[Scenarioprosent] må være et helt tall, for eksempel [10]. Den forrige verdien er beholdt.» (the same for Sikkerhetsmargin) | UX, written by Story 3.1 under the copy rules because this catalogue had none |
| Second decimal in the smoothing factor | FR-20, NFR-10 (Story 3.1) | «[Glattingsfaktor] kan ha én desimal, for eksempel [0,3]. Den forrige verdien er beholdt.» | UX, written by Story 3.1 |
| Unknown choice | a radio group that is missing or holds another value (not what a browser sends) | «Velg ett av alternativene. Den forrige verdien er beholdt.» | UX, written by Story 3.1 |
| Adjusted quantity invalid (Should) | FR-29 | «Skriv et helt tall fra 0 og oppover.» | UX, FR-29 |
| Markings (Should) | combined order overview, cards | «Foreslått» / «Justert av deg»; «Uten prognose» for a product without a forecast and without an adjusted quantity | PRD FR-30 |
| No products | the company has no products | «Ingen data er lastet inn. Kjør [lastekommandoen] som står i README.» with the exact command filled in | UX, FR-24 |
| No search match | search finds nothing | «Ingen produkter passer søket.» and the link «Vis alle produkter», in a status region (`role="status"`) that is always in the page and never hidden, so a screen reader announces it when the script fills it (WCAG 2.2 SC 4.1.3) | UX |
| Search match count | the search field holds text and at least one product matches | «[3] produkter passer søket.» / «1 produkt passer søket.», in the same status region (`role="status"`) as «No search match»; rendered by the server for `?sok=` and by the script from a template the server renders, so the script holds no Norwegian text; an empty search (also one of only blanks) leaves the region empty | UX, Story 4.2 |
| Skip link, overview | first focusable element on Produktoversikt | «Gå til Denne uken», which leads to the `main` that holds «Denne uken», as «Gå til produktet» does on Produktside; not shown for a company without products | UX, UX-DR44 |
| Overview line | below «Denne uken» | «Bestillingsforslag for neste uke, uke [46]. Tallene bygger på salget til og med uke [45].» A company with no sales week has no line. | UX, FR-24 |
| Week figure labels | «Denne uken» | Singular for 1, plural for every other count, 0 included: «[4] produkter bør bestilles snart» / «[1] produkt bør bestilles snart»; «[31] enheter foreslått totalt» / «[1] enhet foreslått totalt»; «[2] produkter uten prognose» / «[1] produkt uten prognose»; «[4] produkter med varsel» / «[1] produkt med varsel». | UX, FR-24 |
| Review button | «Denne uken» | «Start med [Isskrape]»: the first product of «Bestill snart», or of «Uten prognose» when nothing is to be ordered soon, or, when both groups are empty, the first product in R-12 order. | UX, UX-DR9 |
| Progress text | product header, «Bestill snart» and «Uten prognose» | «Gå gjennom produktene: produkt [2] av [4] som bør bestilles snart» and «Gå gjennom produktene: produkt [1] av [1] uten prognose»; the place counts within the group. | UX, UX-DR34 |
| Not found | NFR-10, FR-2 | «Siden finnes ikke.» and the link «Til produktoversikten» | UX |
| Database unavailable | the database does not answer (NFR-10) | «Prognose får ikke kontakt med databasen. Prøv igjen om litt. Kjører du Prognose på din egen maskin, må databasen være startet slik README beskriver.» | UX |
| Server error | any other error, including a request the app cannot use (NFR-10) | «Noe gikk galt, og siden kunne ikke vises. Prøv igjen, eller gå til produktoversikten.» and the link «Til produktoversikten» | UX |
| Expired form | a form's security check fails (NFR-10) | «Skjemaet er utløpt. Gå til produktoversikten og prøv igjen.» and the link «Til produktoversikten» (a reload after a POST sends the old form again, so the page does not tell the reader to reload; the link leads to the login page when the reader is logged out) | UX, Story 4.2 |
| AI label (Should) | FR-28 rephrased text | «KI-omformulert forklaring» | PRD FR-27 |

## Component Patterns

Behavioral rules. Visual specs are in DESIGN.md (Components), with the same names.

| Component | Where | Behavioral rules |
|---|---|---|
| App header | every page | Marks the current page. «Logg ut» ends the session and opens Innlogging (FR-1). |
| Settings bar | every page after login | Shows the settings in use: the method with its window or factor, the scenario percentage, the safety margin, unusual weeks, and seasonal adjustment once FR-9 is built. «Endre innstillinger» opens Innstillinger. |
| Product list | Produktoversikt, Produktside | All products in R-12 order: «Bestill snart» (weeks of cover, lowest first; ties by product number), «Uten prognose» (by product number), «Øvrige produkter» (by product number). Every card and row shows every FR-24 field. The list keeps its scroll position when a product is selected. In the one-column layout it follows the product area, with no scroll frame of its own (Responsive & Platform). |
| Group heading | product list | Names the group and sums it up: «4 produkter · 31 enheter foreslått», «1 produkt · du bestemmer selv», «25 · etter varenummer». An empty group is not shown. |
| Product card | «Bestill snart», «Uten prognose» | The whole card is one link. It shows the reason unless the label is «høy». Without a forecast, the reason replaces the week-1 forecast, and the quantity and weeks of cover show «–» (FR-24). With FR-29, an adjusted quantity is shown with «Justert av deg» in place of «Foreslått». |
| Product row | «Øvrige produkter» | The same fields as a card, on two lines; the whole row is one link. Shows the FR-14 note once it is built. |
| Search field | top of the list | Filters the list by product number or name, ignoring case; the text is trimmed and a blank one filters nothing; the groups keep their order, and the group summaries, the product count and the week figures keep describing the whole company. The page holds every product of the company; the server marks the ones that do not match `hidden`, so the script can narrow and broaden the list while typing, and a reader without the script sees only the matches. A plain form that works on Enter and always goes to Produktoversikt, also from Produktside; filtering while typing is an enhancement. The previous and next links ignore the filter. |
| Trust label | cards, rows, product header, trust panel | The word is always text and the shape is decoration. Its reason follows the Message Catalogue. |
| Panel | every surface | Holds one question or one task under one heading. A panel never contains another panel; inside it, structure comes from headings, tables and hairlines. |
| Decision panel | Produktside | Shows the suggested order quantity for week 1 (FR-11). With FR-29: «Behold [11] og gå videre» keeps the suggestion and opens the next product in the review sequence. «Juster mengden» opens a whole-number field labeled «Justert bestillingsmengde», with «Lagre» and «Tilbake til forslaget», and the suggestion stays visible next to the adjusted quantity. For a product outside the review sequence, «Behold … og gå videre» opens the next product in R-12 order. Without a forecast, «Sett mengden selv» opens the same field. Without FR-29 there are no buttons, and the previous and next links do the job. With FR-14, the overstock note stands below the suggested order quantity when it is 0 and the stock on hand is above 0. |
| Trust panel | Produktside | The label, its reason, and every active warning (R-15) whose FR is built, in R-15 order, and nothing that does not apply (FR-25). Together with the decision panel it is visible without scrolling at 1366 × 768 (FR-25). |
| Warning list | trust panel | One row per active warning, worded as in the Message Catalogue. Stockout and unusual weeks before the recent period are not warnings; the forecast calculation lists them (R-15). |
| Unusual-weeks switch | below the chart legend | Changes the company setting «Uvanlige uker» between «tas med» and «holdes utenfor» in one step (UJ-1 step 4). The page reloads with the confirmation message, and the change applies to every product (FR-21). It is a real checkbox with `role="switch"`, so Space toggles it. Its accessible name is the static label «Uvanlige uker» (contained in the visible text), and the action and the scope are its description, so the name cannot contradict the checked state; the state sentence stays on screen but is not part of the description, because it begins with the name and a screen reader would say it twice. After the page reloads with the confirmation, the script moves focus to the confirmation (focusable by script only), so it is read. Without the script, the small secondary button «Lagre» next to it sends the change; the script hides the button and sends the change on toggle. |
| Unusual-weeks switch, excluded state | below the chart legend, unusual weeks left out | Mirrors the included state: «**Uvanlige uker holdes utenfor.** Slå på for å ta dem med.», then «Endringen gjelder alle produkter i bedriften.» on its own line. The box is clear, the track is `field` gray with the knob on the left. | EP Story 3.3 |
| Forecast chart | Produktside, right below the two panels | Shows the whole sales history (up to 104 weeks) and the three forecast weeks with the scenario band, so every stockout, unusual and level-shift week has its own marker (FR-15 to FR-17, FR-25). The last 12 weeks are marked «Siste 12 uker», with no mark when the whole history lies in them. The legend explains every marker type, whether or not this product has one. Text alternative: see Accessibility Floor. The weeks are at least 12 px apart and the labels never shrink, so the chart keeps the width it needs (about 840 px up to 49 weeks, about 1500 px for 104) inside its own frame, which scrolls sideways when the panel is narrower and, with the script, opens at the newest weeks and the forecast (without it, at the oldest weeks); the legend wraps below it, and the text alternative gives the same values without scrolling (NFR-6). An unusual week that the setting leaves out is a hollow triangle, and the line passes through every unusual week. The value axis is repeated at the right edge, so the scale is in view when the frame opens at the newest weeks. The mockup shows only the last 12 weeks. |
| Calculation worksheet | Produktside, below the chart | In order: «Salgshistorikk, siste 12 uker» (week, units sold, status), or «Salgshistorikk, alle ukene» for a history of 12 weeks or fewer; «Prognoseutregning» (FR-35, with the weeks used and every week left out, with its reason); «Ukeprognoser og scenarioer» (weeks 1–3, three scenarios, the FR-13 column once built, the FR-10 text and the FR-7 note, or the FR-9 note when seasonal adjustment could not be used); «Utregning av bestillingsmengde» (FR-12). A table wider than the panel scrolls inside its own frame, and calculation lines wrap between terms (NFR-6). |
| Calculation line | worksheet | The exact FR-12 or FR-35 format, the rounding note inside the box, and the FR-12 safety-margin text below. |
| Status tag | sales table | One tag per kind of flag on a week: «utsolgt», «uvanlig» (an unusual week that is taken into the calculation), «uvanlig, holdt utenfor» (one that the setting leaves out; hollow triangle and dashed border, so it differs from «uvanlig» by words and shape and not only by colour), «nytt nivå», or «brukt» for a week used in the forecast (the last N calculation weeks for the moving average; every calculation week for exponential smoothing). A week can have «brukt» beside «uvanlig» or «nytt nivå». |
| Explanation panel | last on Produktside | The template explanation (FR-26), with only the numbers FR-27 allows (see Explanation). |
| Button | everywhere | The label says what happens. At most one primary button per panel. |
| Week path | «Denne uken» | Step 1 is current on Produktoversikt. Step 2 is a link that opens the first product in the review sequence (with nothing to review, the first product in R-12 order). Step 3 opens Samlet bestillingsoversikt; without FR-30 the path has two steps. |
| Week figures | «Denne uken» | Products with order-soon status; units suggested in total (the sum of the suggested order quantities); products without a forecast; products with at least one active warning. Plain figures, not links. |
| Trust legend | «Denne uken» | «Slik leser du tillitsmerket»: each trust label with its conditions, as fixed text. «Høy»: «Minst 104 uker salgshistorikk, minst 100 gyldige uker og ingen varsler.» «Middels»: «Minst ett varsel, kortere salgshistorikk enn 104 uker eller færre enn 100 gyldige uker.» «Lav»: «Ingen prognose, eller færre enn 12 gyldige uker.» The labels use the trust label component. |
| Progress bar | Produktside header | The place in the review sequence, written as in the Progress text row. Not shown for «Øvrige produkter». One segment per product up to 8; a longer group has exactly 8, the current one at floor((place − 1) × 8 / count) and the ones before it done. The segments are decoration (`aria-hidden`), and the text gives the exact place. |
| Previous and next links | Produktside header | The previous and next product in R-12 order, across all groups. |
| Keyboard key | end of the list | Shows «↑ ↓ forrige og neste produkt · Enter åpner produktet». Hidden on touch screens, which have no keyboard to use it with (NFR-6). |
| Confirmation message | top of the product area | After a settings change: the new setting, and the old → new value of what it affects, as in the FR-21 table. Shown once, with `role="status"`. |
| Error message | above the field or form it concerns | `role="alert"`, and the previous value stays (FR-20, NFR-10). |
| Settings form | Innstillinger | See Information Architecture. |
| Login panel | Innlogging | Customer number and password with visible labels; Enter submits. After an error the customer number is kept and the password is cleared, and the message does not say which one was wrong (FR-1). |
| Combined order table | Samlet bestillingsoversikt (FR-30, Should) | Every product in R-12 order with its suggested or adjusted quantity and its marking; an adjusted row shows the suggestion in brackets; a product without a forecast and without an adjusted quantity shows «–» and «Uten prognose» (FR-30); a total row; each product name links to its Produktside. |
| Not-found panel | unknown addresses, other companies' products, error pages | Shows no data from another company (FR-2) and links to Produktoversikt. The error pages (database unavailable, server error, expired form) use the same panel, with the first sentence of their message as the page title. |

## State Patterns

| State | Surface | Treatment |
|---|---|---|
| Logged out | any page | Innlogging (FR-1). |
| Login failed | Innlogging | Error message above the fields, customer number kept, password cleared. |
| No products loaded | Produktoversikt | The list shows the «No products» message; «Denne uken» is not shown (FR-24). |
| No search match | product list | «Ingen produkter passer søket.» and «Vis alle produkter». |
| Nothing to order soon | Produktoversikt | No «Bestill snart» group; the first week figure shows 0. |
| Nothing to review | Produktoversikt | Both «Bestill snart» and «Uten prognose» are empty: «Start med» names the first product in R-12 order and step 2 opens it; that product has no progress bar, because it is in «Øvrige produkter». |
| Product selected | product list | The card or row has `aria-current="page"` and the selected style. |
| No forecast: fewer than 3 valid weeks | card, row, Produktside | FR-24 in the list. On Produktside: «–» and «Ingen foreslått bestillingsmengde», the «No decision» sentence, «Lav» with its reason and warning. The chart shows the weeks that exist without a forecast region; the worksheet shows only the sales table. See the mockup's third frame. |
| No forecast: window longer than the calculation weeks | card, row, Produktside | As above, with the window texts (FR-8, E11 b). |
| Suggested order quantity 0 | card, row, Produktside | «Foreslått 0» in ink; the order calculation line ends «(lageret dekker behovet)» when stock covers the need; the FR-14 note once built, in the decision panel on Produktside and on the row in the list. |
| Week-1 forecast 0 | card, row | Weeks of cover «–», no order-soon status, no overstock note (R-12, E23). |
| Unusual weeks excluded | Produktside | The switch is off; the chart still marks them (FR-16); the warning says «holdt utenfor»; «Prognoseutregning» lists each excluded week and the number of weeks used (FR-16). |
| Level shift in the recent period | Produktside | The reason names it (FR-17); diamond markers and «nytt nivå» tags; the FR-17b warning once built. |
| Old data | Produktside | The old-data warning; the label is at most «middels» (R-16). |
| Seasonal adjustment on (Should) | Produktside | Week forecasts differ and the FR-7 note goes; the worksheet shows the indices and adjusted values (FR-35). When it cannot be used: the FR-9 note, in «Ukeprognoser og scenarioer» where the FR-7 note stands. |
| Seasonal pattern not used (Should) | Produktside | The FR-36 warning. |
| Settings changed | page you came from | Confirmation message with old → new; «(uendret)» when nothing changed. With the script, focus moves to the confirmation (focusable by script only, not a tab stop), so it is read and Tab goes on from it; after a reload or Back there is no confirmation and nothing moves; without the script nothing moves. |
| Invalid setting | Innstillinger | Error message at the field; the previous value stays. |
| Quantity adjusted (Should) | card, decision panel, combined table | «Justert av deg» with the adjusted quantity; the suggestion stays visible; «Tilbake til forslaget» resets it (FR-29). The adjustment lasts for the session (FR-31 is Could). |
| Last product reviewed | Produktside | On the last product of the review sequence, and on the last product in R-12 order, the primary button becomes «Gå til samlet bestillingsoversikt» (FR-30), or «Tilbake til produktoversikten» without it. |
| Language model on (Should) | explanation panel | «KI-omformulert forklaring» above the text; on any FR-28 failure the template text, without an error message. |
| Not found | any address | Not-found panel (FR-2, NFR-10). |
| Error | any page | The not-found panel with the Database unavailable, Server error or Expired form text; no data and no technical details (NFR-10). |
| Reload, Back, double submit | any page | The same result and no error (NFR-10). |
| Focus | every control | A 3 px outline in `{colors.blue}`, 2 px outside the element; in the app header the outline is `{colors.on-header}` (DESIGN.md, Elevation & Depth). |

## Interaction Primitives

- **Links and forms.** Every action is a link or a form submission, so everything works without scripts (Foundation).
- **Keyboard.** Tab follows the order of the page: header, settings bar, list, product, also in the one-column layout, where the product area is shown above the list; on Produktside the skip link «Gå til produktet» comes first (Accessibility Floor). In the list, ↑ and ↓ move between products and Enter opens one (an enhancement; Tab and Enter always work). Space toggles the switch. There are no shortcuts without a visible hint.
- **Mouse and touch.** Click or tap anywhere on a card or row. Nothing depends on hover, nothing is dragged, and a swipe only scrolls the page or a scroll frame. On touch screens every control has a target of at least 44 × 44 px, and form fields use 16 px text so that the phone does not zoom in when a field is selected (NFR-6).
- **Review sequence.** «Bestill snart», then «Uten prognose» (R-12 groups 1 and 2). «Behold … og gå videre» moves through it; previous and next cover every product.
- **Settings.** The switch below the chart changes unusual weeks in one step; Innstillinger changes the rest. Every change applies to every product at once and ends with the confirmation message (FR-21); with the script, focus moves to that message after any saved settings change, the switch included, whose reload would otherwise leave focus on the page itself.
- **Banned:** modals, popovers, tooltips as the only home of information, auto-refresh, animation, infinite scroll, drag, hover-only controls, and color-only signals.

## Calculation Display Rules

| What | Rule |
|---|---|
| Rounding | As R-9 (display rounding). |
| Number format | Decimal comma; «%» after a space («10 %»); the minus sign «−»; no thousands grouping. |
| Rounding note | «Tallene er avrundet for visning.» inside the order calculation line (FR-12), and also below the exponential-smoothing line and the seasonal values (FR-35). |
| Moving average | The FR-35 line, then «Uker brukt: uke 43, 44 og 45.» and «Holdt utenfor: uke 38 og 39 (utsolgt).». With unusual weeks excluded, each excluded week is listed, as «Holdt utenfor: uke 38 og 39 (utsolgt), uke 42 (uvanlig).», and «[3] uker brukt i beregningen.» is stated (FR-16). |
| Exponential smoothing | The FR-35 line for the last update, and a table of every calculation week with its sales and level in its own scroll frame (FR-35). |
| Seasonal adjustment (Should) | The indices (four decimals) and adjusted values (one decimal) for the weeks used and for weeks 1–3, and the week forecasts (FR-35, E14); the decimals follow R-9. |
| Week labels | Horizon columns read «Uke 1 · uke 46». Chart axes use week numbers; the first week of a new year carries its year («1/2027»), and lists that reach before the recent period show the year («uke 10/2025»). The explanation may name these years (FR-27). |
| Weeks left out | Every stockout week and excluded unusual week in the history, with its reason, in «Prognoseutregning»; the recent ones are also warnings (R-15). |
| Missing values | «–» for the suggested order quantity and weeks of cover without a forecast (FR-24), and for weeks of cover when the week-1 forecast is 0 (E23). |
| Order quantity per scenario (Should) | A «Bestillingsmengde» column in the scenario table, calculated from week 1 (FR-13, E22). |

## Explanation

- **Place:** its own panel titled «Forklaring», last on Produktside, below every calculated number (FR-27).
- **Content, in order (FR-26):** the method and settings; the number of calculation weeks and the week forecasts; the weeks left out and why; every active warning and note; the order calculation; the weeks of cover; the confidence label and its reason; the scenarios.
- **Numbers:** only the ones FR-27 allows. Templates therefore leave out sales figures and the week numbers of calculation weeks, included unusual weeks and level-shift weeks. A year appears only next to a week left out or a horizon week that lies in another year than the latest data week (FR-27). Example for Strøsand 25 kg, as in the mockup: «Prognosen bruker glidende gjennomsnitt over de 3 siste ukene brukt i beregningen. Det gir 14,3 per uke for uke 46, 47 og 48. Uke 38 og 39 er holdt utenfor fordi varen var utsolgt. Det er 1 uvanlig uke de siste 12 ukene, og uvanlige uker tas med i beregningen. Uke 2 og 3 viser samme tall som uke 1 fordi metoden ikke tar hensyn til trend eller sesong. Med 10 % sikkerhetsmargin (1,4) og 5 på lager blir utregningen 10,77, og Prognose foreslår å bestille 11. Lageret dekker 0,3 uker. Tillitsmerket er middels fordi det er 2 utsolgte uker og 1 uvanlig uke de siste 12 ukene. Scenarioene viser 15,8 hvis salget blir 10 % høyere, og 12,9 hvis det blir 10 % lavere.»
- **Templates (Story 2.12):** one paragraph in the panel, one template per sentence, in the order above; the example above is the templates filled for Strøsand 25 kg. A stockout week is explained once, in «Uke 38 og 39 er holdt utenfor fordi varen var utsolgt.»; an excluded unusual week in «Uke 42 er holdt utenfor fordi salget var uvanlig høyt.»; with nothing left out: «Ingen uker er holdt utenfor beregningen.». The recent unusual weeks end «…, og uvanlige uker tas med i beregningen.» or «…, og uvanlige uker holdes utenfor beregningen.»; old data places the warning text of the trust panel. Exponential smoothing: «Prognosen bruker eksponentiell glatting med faktor 0,3 over de 102 ukene brukt i beregningen.» A quantity of 0: «…, og Prognose foreslår ikke å bestille noe.»; no weeks of cover: «Hvor mange uker lageret dekker, kan ikke regnes ut, fordi prognosen ikke venter noe salg.» The confidence sentence is «Tillitsmerket er [lavt, middels, høyt] fordi [the reason of R-16]», and other active warnings follow as «Merket tar også hensyn til […].». Without a forecast: «Det finnes ingen prognose for dette produktet.» and the insufficient-data warning text, the weeks left out, the other warnings, «Prognose foreslår ingen mengde for dette produktet. Du bestemmer bestillingen selv.», and the confidence sentence. A year stands only next to a week of another year than the latest data week, week 1 of that year included («uke 53, 1/2027 og 2/2027»).
- **Language model (FR-28, Should):** rephrased text carries «KI-omformulert forklaring». On any failure the template text is shown without an error.
## Accessibility Floor

Behavioral; visual contrast is in DESIGN.md (Colors).

- WCAG 2.2 AA on every surface, and pages declare `lang="nb"` (NFR-11).
- Every function works with the keyboard alone, with the visible focus ring (NFR-11). On Produktside the first focusable element is a skip link «Gå til produktet». The product list and the product area are labeled regions («Produkter», «Valgt produkt»); where they scroll on their own, keyboard users can scroll them. In the one-column layout the product area is shown above the list while the HTML order stays the same, so the skip link stays the first focusable element on Produktside.
- Every field has a visible label, the search field included (NFR-11).
- Headings: one `h1` per page (the product name, «Denne uken», the page title); panels use `h2`, worksheet subsections and list groups use `h3`.
- The selected product has `aria-current="page"`. Trust labels are text; their shapes are hidden from screen readers.
- **Chart text alternative (NFR-11):** the chart has a title and a short summary (weeks shown, stockout, unusual and level-shift weeks, forecast and scenario range). Its plotted values are in the worksheet's tables, plus a disclosure «Tabell med alle ukene i grafen» with every plotted week. Markers differ by shape, and the legend names each one (NFR-7).
- Confirmations use `role="status"`, errors `role="alert"`, and field errors are linked to their field with `aria-describedby`.
- A list whose markers the stylesheet removes (`list-style: none`) has `role="list"`, so that VoiceOver in Safari still calls it a list (NFR-11).
- The unusual-weeks switch has a static accessible name, «Uvanlige uker», the same in both states and contained in its visible text; the action and the scope are its description (the state sentence is shown but not described, since it begins with the name), so the name cannot contradict the checked state and is not said twice (WCAG 2.2 SC 2.5.3 and 4.1.2).
- No timing, no motion, and no content that appears only on hover.
- From 320 px wide, the page does not scroll sideways, no text overlaps or is cut off, and every control is reachable with the keyboard and by touch (NFR-6). Only wide tables and the chart scroll sideways, inside their own frame.

## Responsive & Platform

| Width | Behavior |
|---|---|
| ≥ 1181 px | The list (`{spacing.list-width}`) beside the product; the decision panel and the trust panel side by side, with the chart below them. |
| 901–1180 px | The list narrows to `{spacing.list-width-narrow}`; the two panels stack, decision first. |
| ≤ 900 px | One column, also on an iPad held upright and on a phone: the product area first (the product on Produktside, «Denne uken» on Produktoversikt), then the product list. Neither has a scroll frame of its own; the page scrolls, and the previous and next links move between products. |
| 320 px and wider | No horizontal page scrolling, nothing overlaps or is cut off, and every control is reachable with the keyboard and by touch (NFR-6). Only wide tables and the chart scroll sideways, inside their own frame, and the chart keeps its label sizes; calculation lines wrap between terms. The app header and the settings bar wrap onto more lines. |
| 1366 × 768 | The suggested order quantity, the confidence label and the active warnings are visible without scrolling (FR-25); the chart starts right below them. |
| Smaller screens | The suggested order quantity, the confidence label and the active warnings come first in the product area, right after the product header (NFR-6). |
| Touch screens | Every control has a target of at least 44 × 44 px, form fields use 16 px text, and the keyboard hint is hidden (NFR-6). |
| Test sizes | 1366 × 768 (PC); 820 × 1180 and 1180 × 820 (iPad); 390 × 844 (iPhone 13); 360 × 800 (Android); and 320 px wide. 1366 × 768 is tested in the desktop browsers. The iPhone 13 is also tested on the real phone over the local network; the iPad and Android sizes and 320 px only in the browser's responsive view. The QA log and the README keep the two kinds of test apart (NFR-6). |

## Inspiration & Anti-patterns

- **From concept C «Instrumentpanelet»:** the list and the selected product on one screen, the settings bar, the large chart with shape markers, and arrow-key stepping.
- **From concept B «Innkjøpsmøtet»:** product cards with the quantity in large type, the plain-language panel questions, the three-step week path, «Behold og gå videre», and the switch for unusual weeks.
- **From concept A «Arket»:** the worksheet that reads like a hand calculation, the weekly sales table with status tags, monospace formulas and the explanation.
- **Not picked (left out):** sparklines in the list and key-figure tiles (C); filter chips and letter-box labels (A); numbered question circles (B).
- **Rejected by the PRD:** excluding unusual weeks by default (FR-16), color-only markers (NFR-7), numbers produced by AI (AG-1), and placing orders (PRD §7).
- **Rejected for this register:** shadows, gradients, cream backgrounds, side stripes on cards, and celebratory feedback.

## Key Flows

### Flow 1 — UJ-1. Mounia plans next week's purchases before the Monday meeting

Mounia, purchasing manager at a small hardware store with about 30 products, has 20 minutes before the meeting, at the office PC.

1. Mounia opens Prognose and logs in with the company's customer number and password (Innlogging).
2. Produktoversikt opens with «Denne uken»: 4 products to order soon, 31 units suggested, 1 product without a forecast, 4 with warnings (Strøsand 25 kg, Skruer, Snøskuffe aluminium and the E8 demo product). The list shows «Bestill snart» first, lowest weeks of cover first (UJ-1 step 1).
3. She selects «Start med Isskrape», keeps the suggested 7 and moves on to Strøsand 25 kg.
4. Without scrolling she sees «11», «Middels» and the two warnings; the chart right below shows the gap in weeks 38–39 and the peak in week 42 (UJ-1 steps 2–3).
5. She scrolls to «Slik er tallene regnet ut»: (16 + 12 + 15) / 3 = 14,3, and the order calculation line ends at 11. She reads «Forklaring» (UJ-1 step 3).
6. To see how much unusual weeks matter, she opens the demo product built from E8 (DR-1), whose two unusual weeks are among the 3 weeks used, and switches unusual weeks off below the chart. The confirmation shows «Grunnprognose: 41,0 → 21,3» and says the change applies to all products. She switches back (UJ-1 step 4). On Strøsand 25 kg the same switch would show «Grunnprognose: 14,3 → 14,3 (uendret)», because week 42 lies outside the 3-week window.
7. She chooses «Behold 11 og gå videre», or «Juster mengden» and 13 (FR-29), and continues through the list (UJ-1 step 5).
8. After the last product she opens Samlet bestillingsoversikt, where every product is marked «Foreslått» or «Justert av deg», and the product without a forecast «Uten prognose» (UJ-1 step 6, FR-30).
9. **Climax:** for every product she has one number for next week, how it was calculated, and whether to trust it, on one list she takes to the meeting.

Failure paths: a wrong login shows «Feil kundenummer eller passord.». A product without a forecast shows «Du bestemmer bestillingen selv», and with FR-29 she sets the quantity herself. When the stock covers the need, the line ends «(lageret dekker behovet)». In a Must-only build, steps 7–8 use the previous and next links, and the meeting list stays outside Prognose.

### Flow 2 — The examiner checks a forecast by hand

Ingrid, the course examiner, on her own laptop, with the README and the reference spreadsheet open.

1. Ingrid follows «Prøv selv» in the README (DR-1) and opens the local app. She logs in as Testbedrift A.
2. In Produktoversikt she picks a rule test product named in the README table, for example Strøsand 25 kg (E1, E4).
3. On Produktside she compares «Slik er tallene regnet ut» with the spreadsheet: the weekly sales, «Glidende gjennomsnitt, 3 uker: (16 + 12 + 15) / 3 = 14,3» and the order calculation line «… = 10,77 → foreslått bestillingsmengde 11».
4. She opens «Endre innstillinger», sets the safety margin to 50 % and saves. Back on the product, the confirmation shows «Foreslått bestillingsmengde: 11 → 17» (SM-3).
5. **Climax:** the screen matches her hand calculation and the spreadsheet, and the change shows its previous and new value.
6. She sets the safety margin back to 10 %.

Failure paths: a value outside the range, for example 150, shows «Sikkerhetsmargin må være mellom 0 og 100 %. Den forrige verdien er beholdt.». If the local database is not started, every page shows the database message, and the README says how to start it.

### Flow 3 — SM-10. Someone outside the group explains «lav»

Jonas, a fellow student outside the group, is shown Prognose for the first time.

1. Jonas sees Produktside for Snøskuffe aluminium: «Lav» and «Ingen foreslått bestillingsmengde».
2. The trust panel says «Lav: ingen prognose, fordi produktet har for få gyldige salgsuker (2 av minst 3).» and «Produktet har bare 2 gyldige salgsuker. Prognose trenger minst 3 for å lage en prognose.».
3. **Climax:** asked why the label is «lav», Jonas answers without reading aloud: "it has too few weeks of sales to make a forecast". He explains why the label follows from the data, which is what SM-10 checks (R-16; clarified 2026-12-03: other words, such as «not enough information» or «it cannot say how much to order», pass as well).
4. The check is recorded in the QA log (DR-9).

Failure path: if Jonas cannot explain the label, the reason texts in the Message Catalogue are revised and the check is repeated, while there is still time to fix it (SM-10).

## Open Questions and Assumptions

No open questions remain. On 2026-11-16 the user approved the five assumptions that stood here, and the PRD was updated the same day:
- «Uten prognose» is sorted by product number (R-12).
- A settings change that does not alter a value is confirmed with «(uendret)» (Message Catalogue).
- In Samlet bestillingsoversikt, a product without a forecast and without an adjusted quantity shows «–» and «Uten prognose», in R-12 order (FR-30).
- The rounding note also appears below the exponential-smoothing line and the seasonal values; seasonal indices have four decimals and adjusted values one (FR-35, R-9).
- Weeks show their year at New Year and in lists that reach before the recent period, and the explanation may name these years (FR-27).

The user also decided that the demo for UJ-1 step 4 uses the rule test product built from E8 (DR-1, Flow 1), and that the chart shows the whole sales history.

**Mockup differences (the spine wins):** the approved mockup still shows the old sentences for product 10040, «Lav: ingen prognose, færre enn 3 gyldige uker.» and «Produktet har 2 gyldige uker. Prognose regner ut en prognose når produktet har minst 3 gyldige uker.»; the Message Catalogue has the sentences of SM-10 round 1. The mockup's chart shows only the last 12 weeks, while the chart shows the whole sales history. The legend icons in the mockup may render larger than 14 and 24 px, because the chart's `width: 100%` rule also matches them. Two mockup values cannot occur under the rules: Skruer's week-1 forecast of 21,5, because a 3-week moving average of whole units gives 21,3 or 21,7 (the seed uses 21,3, and the suggestion 4 and the weeks of cover 0,9 stay), and Kabelstrips' weeks of cover of 3,7, because 25 ÷ 6,667 gives 3,8 under R-9. The mockup's «Denne uken» counts 3 products with warnings; with the E8 demo product in Testbedrift A it is 4 (Flow 1).

## Version 1 scope (note of 2026-12-05)

This spine describes the whole experience, including parts that version 1 does not contain. The status per requirement is in `docs/statustabell.md` (23 of 38 rows «bygd» at submission; FR-2 «delvis bygd»; 14 «ikke bygd»); the reasons are there. No flow, message or rule above was changed by this note.

- **Built:** Flow 1 (UJ-1) up to and including the unusual-weeks demo of step 4 (E8), Flow 2 (the examiner checks a forecast by hand) and Flow 3 (SM-10, the confidence label explained by people outside the group; the result and its two readings are in `docs/qa-logg.md`), the login, the product list and the review sequence, the product screen, the settings form and the confirmation, and the error pages.
- **Described, not built:** the wireframe «Samlet bestillingsoversikt» (FR-30) with adjusted quantities (FR-29, FR-31), the seasonal parts of the calculation display and the warnings (FR-9, FR-36), the level-shift warning text (FR-17b), the order quantity per scenario and the overstock note (FR-13, FR-14), and the optional language model for the explanation (FR-28). The Message Catalogue holds rows for some of these; a row without a built screen is not evidence that the feature exists.
- **Known limitations of what is built** are in `docs/statustabell.md` and the README, among them Shift+Tab after a saved change and the unverified VoiceOver checks.

## Change Log

The spine pair (DESIGN.md and EXPERIENCE.md) was set to `final` on 2026-11-16. Every later change to either file is recorded here with the date, the reason and the commit, as PRD §12 and DR-5 require.

| Date | Change | Reason | Commit |
|---|---|---|---|
| 2026-11-16 | The five assumptions became decisions. «Uten prognose» added to the markings and the combined order table. Flow 1 uses the E8 demo product for unusual weeks. The explanation may name years (FR-27). DESIGN.md: the «Uten prognose» marking in red. | The user's decisions before the architecture; the PRD was updated the same day (R-9, R-12, FR-27, FR-30, FR-35, DR-1). | `5373e7b` |
| 2026-11-17 | Error pages for an unavailable database, a server error and an expired form: a Feilside surface in the Information Architecture, three Message Catalogue rows, the not-found panel for every error page, an Error state, and a failure path in Flow 2. DESIGN.md: the not-found panel also serves the error pages. | PostgreSQL now runs locally as a server, so a stopped database is a new failure, and NFR-10 needs Norwegian error pages (architecture step; PRD §12, 2026-11-17). | `1441c40` |
| 2026-11-18 | Innstillinger: with the script, the setting that the chosen method uses is enabled before saving; without it, a field disabled for the saved method is changed in a second save. The unusual-weeks switch gets the small secondary button «Lagre» when scripts are off, and the script hides it. The Foundation line names both enhancements. DESIGN.md is unchanged, because the button is its small secondary button. | The user's decisions when approving Epic 3 in `epics.md` (D-4 and D-5), with AD-11 in the architecture spine amended the same day. | `9dee8b1` |
| 2026-11-18 | Produktside: the FR-14 overstock note stands in the decision panel, below the suggested order quantity (the Decision panel row and the state «Suggested order quantity 0»). | The spines did not say where the note stands on Produktside; the user approved the placement when approving Epic 6 in `epics.md` (D-6). | `9dee8b1` |
| 2026-11-18 | Fixes from the BMAD review: the Foundation line follows AD-11 (the chart is rendered on the server, with no chart library); the Trust legend for «Slik leser du tillitsmerket»; the field label «Justert bestillingsmengde» and «Behold … og gå videre» outside the review sequence; search always goes to Produktoversikt, ignores case and leaves the previous and next links alone; the reason when the window prevents a forecast, and which condition comes first; «–» in the confirmation when a forecast is removed or given; where the FR-9 note stands; short histories in the sales table and the chart; zero decimals in number fields; Flow 1 counts 4 products with warnings; three more mockup differences. DESIGN.md: a suggested order quantity of 0 is ink in the decision panel. | The review of `epics.md`, the architecture spine and this spine found contradictions and gaps; the user approved fixing all 29 findings (A1–A14 and E1–E15). | `9dee8b1` |
| 2026-11-18 | Responsive design for PC, iPad and phone (NFR-6): the intro and the Surface line; one column at 900 px and below, with the product area first and the list below it and no scroll frames of their own; no horizontal page scrolling from 320 px; touch targets of at least 44 × 44 px, 16 px text in form fields and the keyboard hint hidden on touch screens; the chart keeps its label sizes and scrolls inside its own frame, and calculation lines wrap between terms; the keyboard order and the skip link; the test sizes, with tests on a real device kept apart from the browser's responsive view. DESIGN.md follows in Layout & Spacing, the app header, the settings bar, the search field, the forecast chart, the calculation line, the button, the keyboard key and Do's and Don'ts. No function added. | The user's decision of 2026-11-18 and the updated NFR-6 in the PRD; the user has an iPhone 13 for tests on a real device. | `9dee8b1` |
| 2026-11-19 | Publishing removed from version 1: the Explanation section no longer names a published version, the iPhone 13 is tested on the real phone over the local network (Responsive & Platform), and Flow 2 uses only the local app. DESIGN.md needs no change. | The teacher's clarification on Canvas on 2026-11-19, as reported by the user, and the updated DR-10 in the PRD. | `ea06f01` (PR #5) |
| 2026-11-23 | The focus ring in the app header is white (`{colors.on-header}`), 3 px and 2 px outside the element, like the blue one elsewhere. DESIGN.md: the Elevation & Depth rule names the exception. | Story 1.8 puts «Produktoversikt» and «Logg ut» in the navy header, and the blue ring there gives about 2.4:1, under the 3:1 of WCAG 2.2 1.4.11 (BH-12 of the code review of Story 1.4). The user chose the white ring on 2026-11-23. | `a078c90` (Story 1.8) |
| 2026-11-27 | Confidence label reason: the phrase for old data («gamle data, [9] uker siden siste gyldige uke», and as a sentence after another warning), and how several recent-period warnings are joined before «de siste 12 ukene». | Story 2.5 writes the reasons, and the catalogue had a phrase for a level shift but none for old data. The user chose option A on 2026-11-27 and approved changing the catalogue. | `e74a814` (Story 2.5) |
| 2026-11-27 | The old-data phrase in the confidence reason is marked as a guard case that cannot occur under today's rules. Insufficient data, few weeks: the singular «Produktet har [1] gyldig uke.» and the zero case. | The BMAD Code Review of Story 2.5 found that the stand-alone old-data phrase is unreachable (BH-1) and that the singular is not in the catalogue (AA-5). The user decided on 2026-11-27 to mark the phrase as a guard case and to add the singular. | `e74a814` (Story 2.5) |
| 2026-11-28 | Message Catalogue: the status tag «uvanlig, holdt utenfor» beside «uvanlig»; the sentence below the sales table; the list of weeks left out with several kinds and the year rule; «[3] uker brukt i beregningen.»; the empty sales table; and «(lageret dekker behovet)» only when the stock is above 0. The Moving average row names the combined list. | Story 2.9 shows the worksheet and the catalogue fixed only the stockout example. The user approved the wording of the list and the count, the year rule and the six clarifications on 2026-11-28, and asked that an unusual week that is used be clearly told from one that is held out. | `019114c` (Story 2.9) |
| 2026-11-28 | Message Catalogue: the chart subtitle, title, summary, note, table and legend, and the chart labels; «No sales weeks» also stands in place of the chart. The Forecast chart row: the width the chart needs and the hollow triangle for an unusual week that is left out. DESIGN.md: the same two rules under Forecast chart. The Technology posture line and the Forecast chart row: a script scrolls a long chart to its newest weeks (AD-11). | Story 2.10 builds the chart, and the catalogue fixed only the summary's content and a few strings. The user approved the wording, the hollow triangle for a week that is left out and at least 12 px between the weeks on 2026-11-28, and chose the script that opens a long chart at the newest weeks (option A) the same day. The chart's width (840 up to 49 weeks, about 1500 for 104, because 900 was wider than the 884 px laptop panel) and the title without a forecast departed from the approved spec and were approved on 2026-11-28 in the BMAD Code Review (AA-1 and AA-4, option A). After the manual test in Safari the same day, the units of an unusual week stay visible (to the right of the triangle or on the first side where they cover no other marker), and the script scrolls the frame when it runs and when the page has loaded (AD-11). | `4be47a7` (Story 2.10) |
| 2026-11-28 | The Forecast chart row and DESIGN.md: the value axis is repeated at the right edge of the chart, and the 20 px triangle and 14 px diamond can overlap neighbouring markers by up to 8 px at 12 px between the weeks. The Message Catalogue row for the chart labels names the repeated «Enheter per uke». | The second BMAD Code Review of Story 2.10 found that the scale is out of view when the frame opens at the newest weeks. The user chose option A (repeat the axis at the right edge) on 2026-11-28. | `6562cd2` (second pass, Story 2.10) |
| 2026-11-28 | DESIGN.md, the Forecast chart: the right margin of the chart grows when the labels at the right edge have three digits or more, so they never cover the last point; nothing else in the chart changes. | The user asked before the push that the possible overlap between a three-digit axis value and the last forecast point be corrected without changing the rest. | the local commit after `ad9c88b` (Story 2.10) |
| 2026-11-28 | Message Catalogue: the overview line, the labels of the week figures in singular and plural, the review button and the progress text with its start «Gå gjennom produktene: » in both groups; Component Patterns: the progress bar has one segment per product up to 8 and exactly 8 for a longer group, the search is trimmed and leaves the group summaries and the product count unchanged, and step 2 of the week path is a link; State Patterns: «Nothing to review». | Story 2.11 leaves three choices to the build: the button with both groups empty, the segments of a long group and the wording of the progress text. The user approved them at the spec checkpoint on 2026-11-28. | `5d36dcf` (Story 2.11) |
| 2026-11-28 | Message Catalogue: the skip link «Gå til Denne uken» on Produktoversikt, and the message for no match in a status region that is always in the page; Component Patterns: the search keeps every product in the page and hides the non-matching ones on the server. | The first BMAD Code Review of Story 2.11: a status message that a screen reader may not announce (WCAG 2.2 SC 4.1.3, UX-DR44), a list that the script could not broaden after a search, and about 30 tab stops before «Start med …» on the primary path. The user decided on 2026-11-28 (option A for both) and asked that all patches be applied. | the local commit after `9de41a4` (Story 2.11, code review) |
| 2026-11-29 | Explanation: the templates of the sentences, the stockout week explained once in the weeks-left-out sentence, the forms for an excluded unusual week, nothing left out, a quantity of 0, no weeks of cover and old data without a forecast, the confidence sentence with «lavt», «middels» and «høyt», and the year rule for the weeks of another year. The example for Strøsand 25 kg is unchanged. | Story 2.12 builds the panel «Forklaring», and the catalogue fixed only the example for one product. The decisions are the build's (2026-11-29) and stand until the user changes them. | the commit of Story 2.12 |
| 2026-11-30 | Message Catalogue: three rows written by Story 3.1 for what the catalogue lacked, a decimal in a whole-number setting, a second decimal in the smoothing factor and an unknown choice. Innstillinger: the button «Endre innstillinger» is left out on Innstillinger itself; the page it was pressed on travels in the address (`fra`) and the form (`next`) and only a product overview or product page is followed; the form is shown again with what was typed after a refusal, and which of the window and the smoothing factor is disabled follows the selected method. | Story 3.1 (the user's decision to let the build take these choices; listed in the spec's Design Notes). | `f4d057a`, `fc5d56f` (PR #61) |
| 2026-11-30 | Message Catalogue: two rows written by Story 3.2 for what the catalogue lacked, the sentence for several changed settings with the clause of each setting and the order of the lines, and «Ingen innstillinger er endret.» for a save that changes nothing. The scenario lines say «uke 1», because weeks 2 and 3 repeat week 1 until FR-9. Settings confirmation: «(uendret)» means the same as displayed; only the affected value of each setting in the FR-21 table is listed. | Story 3.2 (the user approved the spec with these choices at its checkpoint on 2026-11-30; listed in the spec's Design Notes). | `8acea7d` and the review fixes (Story 3.2) |
| 2026-12-01 | Message Catalogue: one row written by Story 3.3 for what the catalogue lacked, the two sentences of the excluded state of the unusual-weeks switch («Uvanlige uker holdes utenfor.» and «Slå på for å ta dem med.»), which the Unusual-weeks switch row only said «mirror» the included state. The switch always sends the state it wants and is shown also for a product without sales weeks. | Story 3.3 (the user approved the spec with these choices at its checkpoint on 2026-12-01; listed in the spec's Design Notes). | `8d76125` and the review fix (Story 3.3) |
| 2026-12-01 | Message Catalogue: «Expired form» now reads «Skjemaet er utløpt. Gå til produktoversikten og prøv igjen.» with the link «Til produktoversikten», and the row «Search match count» is new («[3] produkter passer søket.» / «1 produkt passer søket.» in the status region of the search). The Unusual-weeks switch row: its accessible name is the static label «Uvanlige uker» and the state sentence, the action and the scope are its description; after a saved change the script moves focus to the confirmation; on Innstillinger a status region says which two fields a change of method switches. | Story 4.2. The user approved the two texts in principle on 2026-12-01 (a reload after a POST sends the old form again, so «Last siden på nytt» misled; the match count was a deferred point); the accessibility changes follow from the VoiceOver points deferred from Stories 3.2, 3.3 and 3.1. | `daf654a` (Story 4.2) |
| 2026-12-01 | DESIGN.md (Colors, Forecast chart): the `axis` token is `#738699` (was `#9AABBD`, 2.35:1) and the dashed line «Siste 12 uker» is drawn in `axis` instead of `border`, so both are 3.8:1 against white. The sentence that said `axis` met 3:1 now says what is true: the gridlines in `border` (1.36:1) are an accepted exception, because every value is also a label and a table. Nothing else in DESIGN.md changes. The halo of the chart texts (in the colour of their ground) and the right margin of 32 (was 24), which keeps the labels at the right edge 8 px from the last forecast dot, are implementation in `web/chart.py` and `app.css`, not DESIGN.md text; no label size changes. | Story 4.2, finish review (findings 1 to 3 and the deferred points). The user approved the axis colour on 2026-12-01. | `7184b53`, `d3a3443` and `e6f5177` (Story 4.2) |
| 2026-12-02 | Unusual-weeks switch row and Accessibility Floor: the description of the switch is the action and the scope only; the state sentence stays on screen and is not part of the description. | Story 4.2 manual test with VoiceOver: the state sentence began with the name and VoiceOver said «Uvanlige uker» twice in both states. | the commit of this fix `87905e2` (Story 4.2) |
| 2026-12-03 | Message Catalogue: «Confidence label reason» for too few valid weeks is «Lav: ingen prognose, fordi produktet har for få gyldige salgsuker (2 av minst 3).», and the warning «Insufficient data, few weeks» is «Produktet har bare [2] gyldige salgsuker. Prognose trenger minst 3 for å lage en prognose.» (with one: «bare [1] gyldig salgsuke», with none: «[0] gyldige salgsuker» without «bare»). Flow 3 step 2 quotes the new sentences, and Mockup differences says that the approved mockup still has the old ones. The list text «Ingen prognose: færre enn 3 gyldige uker», the «Forklaring» paragraph, the window variants and the legend are unchanged. | SM-10 round 1: one of the two readers of 10040 explained «Lav» as «no data basis» and did not name too few valid sales weeks. The user approved wording A on 2026-12-03. | `22328f0` (Story 4.2) |
| 2026-12-03 | Flow 3, step 3: Jonas «explains why the label follows from the data», instead of «names the deciding condition». The Message Catalogue is unchanged. | SM-10 clarified in PRD §12 of the same date after the first two rounds, on the teacher's original requirement (point 4.5), approved by the user on 2026-12-03. | `3589d73` |
| 2026-12-05 | A dated note «Version 1 scope (note of 2026-12-05)» is added at the end of DESIGN.md and before this change log in EXPERIENCE.md. Each lists what version 1 has built against what is described and not built, and refers to `docs/statustabell.md`; `updated` in both files is 2026-12-05. No token, component, flow, message or rule changes. | The independent quality review of 2026-12-05 found that the design and the experience describe parts that version 1 does not contain (the combined order table, adjusted quantities, seasonal values, the language model) without saying so. This log also covers DESIGN.md, which has no change log of its own. | `6eab1c1208df9e64ce57992efd78b81c5bf0eddb` (improvement phase 1, G3) |
| 2026-12-06 | Message Catalogue: new row «Chart scroll hint» with the sentence «Rull sidelengs for å se eldre uker.», shown under the chart only while the chart frame can scroll sideways, tied to the frame with `aria-describedby` only then. No token, component, flow or other message changes; the grid keeps its accepted exception. | Improvement phase 2 (the user's decision of 2026-12-06 on the scroll hint; the review of 2026-12-05, UX-DR26). | `6f513f5c7172a66fa89b248d7d65514daec4e5cb` |
