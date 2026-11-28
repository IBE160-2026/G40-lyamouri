---
title: 'Story 2.11: Go through the week''s products and find a product quickly'
type: 'feature'
created: '2026-11-28'
baseline_commit: '15399f4884fe704fee2561d10c4fb7aee44ea29e'
status: 'in-review'
route: 'dispatch'
review_loop_iteration: 0
context: ['{project-root}/_bmad-output/implementation-artifacts/epic-2-context.md']
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** `/produkter/` is a bare one-column list. It has no «Denne uken», no way into the review, no search, no progress or previous and next links on the product screen, and no keyboard movement, so the purchasing manager cannot finish the review in the 20 minutes before the meeting.

**Approach:** Put the list and «Denne uken» in the two-column shell (UX-DR9), add the search form and the progress bar with previous and next links, and add the keyboard and scroll enhancements to `app.js`. The numbers come from `build_overview` (AD-2) and the wording from a new `explanation/week.py` (AD-4); nothing in `forecasting/` changes.

## Boundaries & Constraints

**Always:**
- Decisions the story leaves to this build (2026-11-28; the user may change them at Checkpoint 1): (1) with both groups empty the primary button reads «Start med [first product in R-12 order]» (the first of «Øvrige produkter»), step 2 of the path opens the same product, and that product shows no progress bar; no new text. (2) The progress bar has one segment per product up to 8; a longer group has exactly 8, the current one at floor((place − 1) × 8 / count), those before it done. The bar is `aria-hidden` and the text always gives the exact place. (3) The progress text starts «Gå gjennom produktene: » in both groups. (4) The group summaries and the product count describe the whole company and do not change with a search, like the week figures. (5) A search is trimmed; empty means no filter; a product matches when its number or its name contains the text, compared with `casefold`.
- Overview page (UX-DR9, UX-DR32, UX-DR33): list left, «Denne uken» right in `main`: `h1` «Denne uken», «Bestillingsforslag for neste uke, uke [46]. Tallene bygger på salget til og med uke [45].» (the weeks through `display.week_label`; no sales week: the line is left out), the path with two steps (1 current, 2 a link to the first product of the review sequence), the four figures as plain text in a `dl`, the primary link «Start med [name]», and «Slik leser du tillitsmerket» with the three labels as the trust label component and their fixed conditions. A company without products keeps the one-column page with the «No products» message and no «Denne uken».
- Counts (AD-4): the figure labels, the progress text and the button come ready from `explanation/week.py` in singular and plural («1 produkt bør bestilles snart», «1 enhet foreslått totalt», 0 in the plural); templates only place them.
- Product screen (UX-DR34, UX-DR35): the progress bar and its text for a product in «Bestill snart» («produkt [2] av [4] som bør bestilles snart») or «Uten prognose» («produkt [1] av [1] uten prognose»), the place counted within the group, none for «Øvrige produkter»; and the `nav` «Forrige og neste produkt» with «← [name]» and «[name] →» to the previous and next product in R-12 order across all groups, from `overview.neighbours`, a link left out at the ends, the `nav` left out when neither exists, the search never applied.
- Search (UX-DR19, FR-2, AD-2): a GET form with the visible label «Søk i produktene», `name="sok"`, to `/produkter/` from both pages, on the overview with the typed text kept. The filter runs over the products the loader already scoped to the company, after grouping, so groups and order stay and no calculated value changes. No match: «Ingen produkter passer søket.» and the link «Vis alle produkter» to `/produkter/`.
- `app.js` (AD-11, UX-DR36), each part without effect when the script is off: filters while typing by the same rule and shows the no-match message and hides a group with no match; ↑ and ↓ move focus between the visible product links, also from the search field; Enter opens the focused link as a link does; the list's scroll position is kept in `sessionStorage` (every access in try/catch) when a product is selected. The new duties go into AD-11 and its change log.
- The list ends with «↑ ↓ forrige og neste produkt · Enter åpner produktet» with `kbd`, hidden under `(pointer: coarse)`. Tab follows the HTML order: header, settings bar, list, product, also in one column; no positive `tabindex`. Up to 900 px the product area comes first and the list below it (UX-DR7).
- The loader's query count is unchanged (NFR-8); another company's product still gives the not-found page. EXPERIENCE.md gets the catalogue rows, a state row for the empty review sequence and a change-log row; the decisions above go there too.

**Never:**
- No step 3 of the path or «Samlet bestillingsoversikt» (FR-30), no «Behold … og gå videre» or «Juster mengden» (Epic 8), no settings button or form (Story 3.1, Epic 3), no «Forklaring» panel (2.12), no search over other fields or a server-side filter in `queries.py`. No model, migration, seed, dependency or `forecasting/` change; no expected value copied into code (AD-17); no number formatted outside `display.py` (AD-3).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Overview, seed company | `/produkter/` as Testbedrift A | «Denne uken» with the four figures of `overview.figures`, «Start med» the first order-soon product, list left | N/A |
| Nothing to order soon | no order-soon product, one without forecast | no «Bestill snart» group, first figure 0, button names the first product «Uten prognose» | N/A |
| Both groups empty | only «Øvrige produkter» | button names the first product in R-12 order, no progress bar there | N/A |
| No products | company without products | one column, «No products» message, no «Denne uken», no search results | N/A |
| One product, one unit | singular counts | «1 produkt bør bestilles snart», «1 enhet foreslått totalt» | N/A |
| Progress, order soon | 2nd of 4 | text «produkt 2 av 4 som bør bestilles snart», segments 1 done, 2 current, 2 rest | N/A |
| Progress, long group | 25th of 30 | 8 segments, current at floor(24 × 8 / 30) = 6 | N/A |
| Previous and next | first, middle, last in R-12 | no previous at the first, no next at the last, both across group borders | N/A |
| Search | `?sok=ISS` and `?sok=10012` | only matching products in their groups, figures and summaries unchanged | N/A |
| Search with no match | `?sok=zzz` | «Ingen produkter passer søket.» and «Vis alle produkter» | N/A |
| Search, blank or spaces | `?sok=%20` | the whole list | N/A |
| Search, other company | a number or name of company B as company A | no product of B is shown | N/A |
| Search from a product screen | form on `/produkter/10012/` | goes to `/produkter/?sok=`; the previous and next links ignore it | N/A |
| Script on | type, ↑ ↓, Enter, select a product | list filters, focus moves, product opens, list scroll kept | storage unavailable: nothing is kept, nothing throws |
| Script off | same | the form, Tab and Enter do everything | N/A |
| Touch screen | `(pointer: coarse)` | keyboard hint hidden, controls 44 px, field 16 px | N/A |

</frozen-after-approval>

## Code Map

- `src/explanation/week.py` (new) -- the «Denne uken» texts, the figure labels in singular and plural, the progress text and segments, the previous and next labels, the trust legend, the no-match texts; imports `forecasting` only (AD-1).
- `src/explanation/product_list.py`, `explanation/trust.py` -- reuse `HEADINGS`, `group_summary`, `LABEL_WORDS`; the legend conditions are fixed text in `week.py`.
- `src/forecasting/overview.py` -- reuse `figures`, `review_sequence`, `neighbours`, the three groups; unchanged.
- `src/web/views.py` -- `product_overview` gets `week` and `search`; `list_context(data, selected, search)` filters the items; `product_screen` gets `progress` and `neighbour_links`. `web/company_data.py` unchanged.
- `src/web/search.py` (new) -- `search_text` and `matches`, the one rule of the search, which `app.js` repeats.
- `src/web/templates/web/products.html` (two-column shell, `has-shell`), `product.html` (header), `_product_list.html` (search form, no-match, hint), `_week.html` (new, «Denne uken»), `_review.html` (new, progress and neighbours).
- `src/web/static/web/app.css` -- `.shell` on the overview, the path, figures, segments, hint, search; replaces the `.list-column` rules; `app.js` -- filter, arrows, scroll memory.
- `tests/test_week_text.py` and `test_week_screen.py` (new), `test_product_list.py` (the heading test and a test for no products) and `test_app_shell.py` (the CSS rules and the list script in `node`, as for the chart scroll); `test_product_overview.py`, `test_product_screen.py` and `test_isolation.py` are not extended: the search isolation is in `test_week_screen.py`; `test_core_imports.py` already scans `explanation/`.
- Documents: `EXPERIENCE.md` (catalogue, state row, change log), `DESIGN.md` (segment rule), the architecture spine (AD-11 and its change log), `docs/` logs and status table, `sprint-status.yaml`, `deferred-work.md`, `.logs/mounia-03/issues.md` (the two open points of 2.7 and 2.8).

## Tasks & Acceptance

**Execution:**
- [x] `src/explanation/week.py` and `tests/test_week_text.py` -- texts, plurals, progress segments, the 8-segment rule -- FR-24, UX-DR9, UX-DR32 to UX-DR34, AD-4
- [x] `src/web/views.py`, `products.html`, `_week.html` -- the overview with «Denne uken», the button and the empty cases -- FR-24, UX-DR9, UX-DR45
- [x] `src/web/views.py`, `product.html`, `_review.html` -- progress bar and previous and next -- UX-DR34, UX-DR35
- [x] `src/web/views.py`, `_product_list.html` -- the search form, the filter, the no-match state, the hint -- FR-2, UX-DR19, UX-DR36, AD-2
- [x] `src/web/static/web/app.css`, `app.js` -- layout, responsive rules, touch rule, the script -- NFR-6, NFR-11, UX-DR7, UX-DR43, AD-11
- [x] tests -- every matrix row, both companies, the query count, the script in `node`, mutations of the new code
- [x] `EXPERIENCE.md`, `DESIGN.md`, AD-11, the logs, `sprint-status.yaml` to `review` -- DR-5, DR-7, DR-9

**Acceptance Criteria:**
- Given `uv run pytest`, `uv run ruff check`, `uv run ruff format --check` and `makemigrations --check`, when they run, then they pass.
- Given mutations of the new code (a wrong plural, the wrong group in the progress, the segments off by one, the previous and next swapped, the search ignoring case or matching the wrong field, the filter before grouping, the company filter dropped, the figures changed by the search, the hint shown on touch screens), when the tests run, then each fails at least one test.
- Given Testbedrift A and B, when the pages open at 1366 × 768, 820 × 1180, 390 × 844 and 320 px, then nothing scrolls sideways, the product area comes first up to 900 px, and the focus order is header, settings bar, list, product (checked by hand, QA log).

### Review Findings

BMAD Code Review, first independent pass (2026-11-28). The user decided option A for both decisions and asked on 2026-11-28 that every patch be applied; all are done in the working tree and not committed (see the Implementation Notes).

- [x] [Review][Decision] (decided 2026-11-28: option A, applied) The list after a search cannot be broadened by typing: the server leaves the non-matching products out, so `app.js` has nothing to bring back, and typing a new text wrongly shows «Ingen produkter passer søket.» [`src/web/views.py:96`, `src/web/static/web/app.js:598`] — options: A (recommended) the server keeps every product of the company in the page and marks the non-matching ones `hidden`, so the script always filters the whole list; B the script does not filter on a page that was loaded with a search, and Enter does it.
- [x] [Review][Decision] (decided 2026-11-28: option A, applied) The overview has no skip link and a test pins its absence; on a phone «Denne uken» is shown first while Tab starts in the header and the list, so «Start med …» is about 30 tab stops away [`src/web/templates/web/products.html`, `tests/test_week_screen.py`] — options: A (recommended) a skip link «Gå til Denne uken» as on the product screen, with a catalogue row and a test; B none, as EXPERIENCE.md says (the skip link is «On Produktside»), and the landmarks give the bypass.
- [x] [Review][Patch] Announce the search result to screen readers: a `role="status"` container that is always in the page and never `hidden`, whose content the script sets (the sentence and the link, from `explanation/week.py`) and empties [`src/web/templates/web/_product_list.html:11`, `src/web/static/web/app.js:615`] (overrides BH-1 of the build review, which deferred it)
- [x] [Review][Patch] No test asserts the hooks that `app.js` finds on the rendered page (`data-product-search`, `data-product-list`, `a.pcard, a.prow`, `.nm`, `.group`, `.no-match`), so the script can stop working and no test fails [`tests/test_week_screen.py`, `tests/test_app_shell.py`]
- [x] [Review][Patch] The list's scroll position is saved only on a click on a card or row, so a product opened by the previous and next links, step 2, «Start med …» or a middle click loses it; save it on `pagehide` as well [`src/web/static/web/app.js:668`]
- [x] [Review][Patch] Two regions have the same name: `<main aria-labelledby="t-week">` wraps `<section aria-labelledby="t-week">` [`src/web/templates/web/_week.html:5`]
- [x] [Review][Patch] `.group:first-child .grp` matches nothing now that the heading, the form and the message come before the first group, so the first group keeps its top margin below the search field [`src/web/static/web/app.css`]
- [x] [Review][Patch] The server cuts a search at 100 characters, the script does not, and the field has no `maxlength`; give the field `maxlength` from `MAX_LENGTH` [`src/web/templates/web/_product_list.html:8`, `src/web/search.py`]
- [x] [Review][Patch] The comments and the AD-11 row say the script filters by «the same rule» as the server; they must name the known differences (ß and other letters where `toLowerCase` and `casefold` differ, no Unicode normalisation, a number read from its address) [`src/web/search.py:1`, `src/web/static/web/app.js:595`]
- [x] [Review][Patch] The change-log rows of EXPERIENCE.md and the architecture spine say «the hash is in the git log»; the commit is `5d36dcf` [`EXPERIENCE.md`, `ARCHITECTURE-SPINE.md`]
- [x] [Review][Patch] Process: the task that covers the logs is ticked, but `docs/arbeidslogg.md`, `statustabell.md`, `qa-logg.md`, `ki-styringslogg.md` and `issues.md` have no entry for 2.11 (DR-5, DR-7, DR-9), the task «tests» is still `[ ]`, and the Tasks name `_progress.html` for `_review.html`; write the logs with this review's findings, then correct the ticks and the file name

**Rejected** (one line each; the reasons are in the table below): the IME guard on ↑/↓ (EC2-6), ß, normalisation and encoded numbers in the live filter (BH2-1, BH2-2, BH2-3, EC2-1, EC2-9, VG2-2), the stale offset on a short filtered list (EC2-4, BH2-8), the breakpoints between 901 and 1100 px (EC2-7), the hint text (BH2-9), the unchanged summaries and count during a search (BH2-5), the scroll restore on narrow screens (BH2-7), the tests and the Safari check (BH2-11, VG2-3), the repeated wording in the design documents (BH2-13), the token and style details (BH2-14), the commit message's count of changed tests (EC2-10), the heading order (AA2-4), the nav that wraps a form and `main` with `tabindex` (BH2-10, part), and BH-2 to BH-7 of the build review (confirmed).

## Implementation Notes

- 2026-11-28: built in the build session, not by a subagent, because the user approved subagents for the reviews only (the question was asked once for the run, with the reviewers on the session's own model as the recommended option). Model: Sonnet 5.5 (`claude-sonnet-5-5`, as the session states; the effort level is not shown by the session). Branch `story/2-11-go-through-the-weeks-products-and-find-a-product-quickly` from `15399f4`. The user approved the spec, the five decisions and the full size (about 3 000 tokens, over the 1 600 limit) at Checkpoint 1.
- New: `src/explanation/week.py` (the wording), `src/web/search.py`, `_week.html`, `_review.html`, `tests/test_week_text.py`, `tests/test_week_screen.py`. Changed: `web/views.py` (`list_context` with the search, `week_context`, `review_context`), `products.html` (the two-column shell, or the one column without products), `product.html`, `_product_list.html`, `app.css`, `app.js`, `EXPERIENCE.md`, `DESIGN.md` and AD-11 with its change log. `forecasting/`, the models, the migrations, the seed and `queries.py` are unchanged.
- Interpretations: (1) the week figures are a `dl` with the label first and the number second, set in reverse with CSS as the mockup does, so a screen reader reads «produkter bør bestilles snart: 4». (2) The list's `h2` and the groups' `h3` follow the product screen's levels; the overview's one `h1` is «Denne uken». (3) The script reads a product's number from its address and its name from `.nm`, so the cards and rows need no extra attributes, and the existing tests of the list stay as they were. (4) The script lowercases with `toLowerCase`, because the guard test of Story 2.3 forbids every `toLocale…` call in a script; the server compares with `casefold`, which differs only for letters such as ß that no product holds. (5) «Gå gjennom produktene» (step 2) is a link inside the step title; the primary button is the second link to the same product.
- Deviations from existing tests, none from the frozen block: (a) `test_script_reloads_a_page_…` forbade `sessionStorage`; the scroll position needs it (a product is a page of its own), so the word was removed there and a new test pins the one use (one key, two accesses, each in a `try`); AD-11 and its change log record it. (b) `test_the_list_has_the_headings_of_its_page` described the one-column page that Story 2.8 made until this story; it now describes the shell, and a new test keeps the one-column page for a company without products. (c) The fake document of the chart-scroll test in `node` got a `querySelector`.
- Checks run: `uv run pytest` 1372 passed and 1 skipped (Docker), against 1280 and 1 before (1373 collected, 92 more than the 1281 before: 39 in `test_week_text.py`, 42 in `test_week_screen.py`, 5 in `test_app_shell.py`, 1 in `test_product_list.py`, and 5 that the guard tests of Stories 1.2 and 2.3 add by scanning the new files). `ruff check` and `ruff format --check` clean; `makemigrations --check` no changes. 31 mutations of the new code (the list in the acceptance criteria and more), all caught; the first run left two survivors: an empty mutation of mine (equivalent code, dropped) and the case of a number in the script, which got a test with a number that holds a letter. The files were restored and compared by hash.
- Layout in headless Chrome 120 (old mode), five saved pages (the overview, a search with a match, one without, a product to order soon, a product among the others) at 1366 × 640, 820 × 1180, 390 × 844 and 320 × 640: 20 measurements; the page's scroll width equals the window's in every one, and the overview and a product were looked at in screenshots at 1366, 390 and 320 px. Not measured: the order of Tab in a browser (tested by the HTML order), Safari, the iPhone 13 and VoiceOver.
- Code review patches (2026-11-28, not committed): both decisions are option A and the nine patches are done. The server keeps every product of the company in the page and marks the ones that do not match a search `hidden` (and a group with no match), so `app.js` filters the whole list and can broaden it; the search status is a `role="status"` region that is always in the page, filled by the script from a server-rendered `<template>` (the wording stays in `explanation/week.py`); the overview has the skip link «Gå til Denne uken» to `id="denne-uken"`; the list's scroll position is saved on `pagehide` too; `main` alone is named by the h1; `.list > .group:first-of-type .grp` replaces the dead rule; the field has `maxlength` from `MAX_LENGTH`; the comments of `web/search.py` name the differences from the script; the two change-log rows carry `5d36dcf`; a test asserts every hook the script finds on the rendered overview and product screen; the logs of DR-5, DR-7 and DR-9 are written. EXPERIENCE.md and AD-11 got a change-log row each. Tests: `uv run pytest` 1379 passed and 1 skipped (1380 collected, against 1373 at the commit), Ruff and `makemigrations --check` clean, run once on the final code; 17 mutations of the patches, 16 caught and one equivalent (`needle !== ""` cannot change a result); the pages were drawn and measured again (16 measurements, no sideways scroll). Checked in a real browser afterwards (the real `app.js` in headless Chrome 120 against three saved pages; no test rerun): the status region keeps `role="status"`, is never `hidden` and holds the sentence exactly when nothing matches; typing `str` on a page that the server had searched brings the products back; the skip link is the first focusable element and its target exists; ↑ and ↓ move between the visible products and skip hidden ones; one `h1`, one element named by `t-week`. Not done: Safari, the iPhone 13, VoiceOver (the announcement must be heard there), the Tab key itself, the scroll position in a browser, and a second review pass of these patches. The deferred entry about the announcement in `deferred-work.md` is closed by the patch. The two existing tests changed in the build and the third (the fake `document`) are unchanged by the review, which found them justified.

## Spec Change Log

## Review Triage Log

Build review (2026-11-28), run inline as Blind Hunter by the build session on `git diff 15399f4` (20 files, 2 372 lines, 124 kB), as the user's rule says (the independent reviewers are BMAD Code Review, run later with subagents). The reviewer is the author, so this is not blind and does not replace that review; it is recorded as it is.

| ID | Finding | Verdict | Route |
|---|---|---|---|
| BH-1 | The message «Ingen produkter passer søket.» is shown by the script by removing `hidden`, so a screen reader that is not told about the change hears nothing when the filter finds no product (WCAG 4.1.3) | medium, unverified (no screen reader was run) | defer: a live region that stays in the page and is filled by the script, with a check in VoiceOver; recorded in `deferred-work.md` |
| BH-2 | The script lowercases with `toLowerCase` and the server with `casefold`, so a letter such as ß matches differently | low | reject: no product number or name holds such a letter, and the guard test of Story 2.3 forbids every `toLocale…` call in a script; the difference is written in the Implementation Notes |
| BH-3 | The saved scroll position stays in `sessionStorage` for the tab, so the overview also opens at the old position when the reader comes back from another page | low | reject: that is what «keeps the list's scroll position» asks for, it goes with the tab, and up to 900 px the list is not a scroll frame so the value is 0 |
| BH-4 | When the script hides the first group, the next group's heading keeps its top margin | low | reject: cosmetic, and the fix needs more CSS or script than the harm is worth |
| BH-5 | The filter rule exists twice, in `web/search.py` and in `app.js` | low | reject: a script cannot import Python, and both sides are tested against the same cases (`test_week_text.py` and the `node` test) |
| BH-6 | `autocomplete="off"` and `type="search"` give a browser-made clear button in some browsers | none | no finding: the button is a native control that works with the keyboard and the script's `input` event |
| BH-7 | `test_script_reloads_a_page_…` no longer forbids `sessionStorage` | low | reject: the one use is pinned by `test_the_script_keeps_only_the_scroll_position_of_the_list`, and AD-11 records the duty |

## Review Triage Log, BMAD Code Review (2026-11-28)

BMAD Code Review run as the skill `bmad-code-review` (activation, then the step files 1 to 3 and the start of 4), on the branch as committed: `git diff main...HEAD` for `src`, `tests` and the three planning documents (17 files, +1 864 −28, 2 223 diff lines, 105 kB, under the 3 000-line limit), against `15399f4`, in review mode `full` with this spec and `epic-2-context.md`, and the two commit messages as the claims file. Four context-free subagents (`general-purpose`, no model override, so they inherit the session's model, Sonnet 5.5, `claude-sonnet-5-5`; their reports do not state a model, so this is not confirmed by them): Blind Hunter (14 findings), Edge Case Hunter (10, two of them claims), Verification Gap (1 gap and 2 other findings) and Acceptance Auditor (the epic's criteria, NFR-11, the teacher feedback and the examiner criteria, the three changed tests, BH-1 to BH-7, and 7 findings of its own). The prompts said read-only; the fingerprint of every file under `src`, `tests` and `_bmad-output` was identical before and after (`b0cad74c…`), and `git status` was clean. The Agent tool starts subagents in the background and has no blocking mode, so the skill's rule of synchronous runs could not be met; the four reports arrived as hand-backs, with no rate limit. 36 findings in 22 groups: 2 decisions for the user, 9 patches, 0 deferred, 13 rejected (the seven findings of the build review are in the last row).

| ID | Finding | Verdict | Route |
|---|---|---|---|
| BH2-4, EC2-8, AA2-1, (BH-1) | The search result is not announced: the script removes `hidden` from a `<p>` with no live region (WCAG 2.2 SC 4.1.3, UX-DR44, NFR-11) | medium | patch. The build review deferred it as «unverified», which was wrong: the failure is in the markup (no role), not in how a screen reader behaves, and the story that added the script owns the fix. A `role="status"` container that is always in the page (a `display: none` live region is removed from the accessibility tree, and VoiceOver may not announce its return) and whose content the script sets and empties; the sentence stays in `explanation/week.py`. Tests: the container is present, not `hidden` and empty when something matches; it holds the sentence and the link on `?sok=zzzz`; the `node` test sets and empties it and never sets `hidden` on it; the existing «no wording in the templates» test also covers `app.js`; a mutation that removes the role fails. VoiceOver stays a manual check for the quality of the announcement, not for the verdict |
| EC2-2, BH2-8 (part) | A page opened with `?sok=iss` holds only the matching products; typing `str` shows «Ingen produkter passer søket.» although Strøsand exists, and clearing the field leaves the list short (`app.js` can hide, not bring back) | medium | decision_needed: A (recommended) the server keeps all of the company's products in the page and marks the non-matching ones `hidden`, so the script filters the whole list (the page tests then read only the visible items; another company's product is still never in the page); B the script does not filter on a page that was loaded with a search |
| AA2-2 | No skip link on the overview, and a test pins the absence | low to medium | decision_needed: A (recommended) «Gå til Denne uken» as on the product screen; B none (EXPERIENCE.md: «On Produktside»). WCAG 2.4.1 is met formally by the landmarks; the cost is about 30 tab stops before «Start med …» on the primary path |
| VG2-1, BH2-11 (part) | `data-product-search` and the other hooks of `app.js` are asserted on no rendered page; the `node` test supplies them from a fake DOM | medium | patch: a test on the rendered overview and product screen for every hook the script uses |
| EC2-5, BH2-6 | The scroll position is saved on a click only; the previous and next links, step 2, «Start med …» and a middle click lose it | low | patch: also save on `pagehide`; a `node` case |
| AA2-3, BH2-10 (part) | `main` and the `section` inside it have the same name | low | patch: the section is no region of its own |
| AA2-5, BH-4 | `.group:first-child .grp` matches nothing | low | patch: a selector that matches the first group of the list |
| BH2-14 (part), EC2-3, AA2-6 | The server cuts the text at 100 characters, the script and the field do not | low | patch: `maxlength` from `MAX_LENGTH` |
| BH2-1 (part), EC2-9 | The comments claim the script filters «the same way» | low | patch: the comments name the known differences |
| BH2-12, AA2-7 | The change-log rows say «the hash is in the git log» | low | patch: `5d36dcf` |
| AA2-8, AA2-9 | The logs of DR-5, DR-7 and DR-9 are not written and the task that names them is ticked; the task «tests» is `[ ]`; `_progress.html` in the Tasks | medium | patch (process): the logs come after this review, as for Stories 2.9 and 2.10; the ticks and the name are corrected then |
| BH2-1, BH2-2, BH2-3, EC2-1, VG2-2 | The live filter differs from the server for ß, has no Unicode normalisation, and reads a number from its percent-encoded address | low | reject: a product number is at most 5 characters (`max_length=5`) and the seed holds digits only, no name holds ß, and a typed «å» is precomposed; the fix adds code on both sides. The differences go into the comments (above) |
| EC2-4, BH2-8 (rest) | A saved offset applies to a short filtered list, and the typed text is lost on navigation | low | reject: the browser clamps `scrollTop` to the list's height, so a short list cannot scroll; the filter is a query string by design (UX-DR19), and the position is the reader's own |
| EC2-6 | ↑ and ↓ during IME composition move focus | low | reject: Norwegian input has no IME composition, and the fix adds a guard |
| EC2-7 | From 901 to 1100 px the figures and steps are squeezed because the breakpoints follow the window | false | reject: the page was drawn at 901 × 900 and 1000 × 800 (screenshot looked at): the four figures stand in a row with their labels wrapped, the two steps side by side, nothing cut off or overlapping |
| BH2-9 | «Enter åpner produktet» is untrue in the search field | low | reject: the text is fixed by the epic and the catalogue, and Enter in the field submits the search as UX-DR19 says |
| BH2-5, AA2 (obs.) | The count and the group summaries do not say that a search is on | low | reject: decision 4, approved by the user at Checkpoint 1 on 2026-11-28 and recorded in the spec and in EXPERIENCE.md |
| BH2-7 | The scroll restore works only where the list is a scroll frame | low | reject: up to 900 px the page scrolls and the stored value is 0 (BH-3 of the build review) |
| BH2-11 (rest), VG2-3 | The tests do not run a browser, the CSS tests read declarations, a test reads the source text, the `node` test may be skipped without `CI` | low | reject: the rules are tested by a parser as in Stories 2.2 to 2.10, the runtime behaviour by the `node` test, Safari is a manual check the user reports, and a CI run fails instead of skipping (Story 2.10) |
| BH2-13 | The progress rule is written in three documents | low | reject: DESIGN.md owns how it looks, EXPERIENCE.md how it behaves, and the wording has one source in code |
| BH2-14 (rest) | The `.dot` weight token, `.progress-text` style, the rebuilt `names` dict, a DOM query per key | low | reject: the token has the value the design asks for, the dict has three callers of 30 products, and the query is cheap |
| EC2-10 | The commit message says two tests changed; three did | low | reject: the commit is immutable; the third (the fake `document` of the chart-scroll test) is in the Implementation Notes (c) |
| AA2-4, BH2-10 (rest) | The list's `h2` comes before the `h1`; `main` has `tabindex="0"`; a `nav` wraps a search form | none | reject: the same as the product screen since Story 2.7 |
| BH-2 to BH-7 | The six other findings of the build review | confirmed | the Acceptance Auditor agrees with each route; BH-3 and BH-4 get the two patches above |

**Two changed tests (Acceptance Auditor, confirmed by the build session):** `test_script_reloads_a_page_…` lost only the word `sessionStorage` from its list of forbidden words, because the epic's «keeps the list's scroll position when a product is selected» and UX-DR36 need it, and `test_the_script_keeps_only_the_scroll_position_of_the_list` pins the one use (one key, two accesses, no `localStorage`, cookie or request) with the `node` test for a refusing storage. `test_the_list_has_the_headings_of_its_page` follows UX-DR9 and UX-DR44 (the `h1` «Denne uken», the groups at `h3`), and a new test keeps the old one-column page for a company without products. No test was weakened to make code pass.

**Teacher and examiner points (Acceptance Auditor):** every acceptance criterion of Story 2.11 in `epics.md` holds. NFR-6 at narrow widths and feedback 4.4 hold (measured in headless Chrome at 1366, 820, 390 and 320 px; Safari, the iPhone 13 and VoiceOver are not done). Criterion 3 (testing) is strong, with the gaps above; criterion 4 (design and user experience) holds except the announcement (patch) and the skip link (decision); criterion 1 (process) needs the logs (patch). The original examiner guidelines are not in the repository, so only the summary of the criteria was checked.

## Verification

**Commands:**
- `uv run pytest` -- expected: all pass
- `uv run ruff check && uv run ruff format --check` -- expected: clean
- `uv run python src/manage.py makemigrations --check` -- expected: no changes

**Manual checks:**
- Headless Chrome first at 1366 × 640, 820 × 1180, 390 × 844 and 320 × 640: sideways scroll, focus order, the hint, the segments.
- Then Safari on the Mac, opened with `open -a Safari` only (no scripting of tabs); the user reports the result in chat: the overview, «Start med …», the search with and without the script, ↑ ↓ Enter, the list's scroll position after selecting a product, and the previous and next links.
