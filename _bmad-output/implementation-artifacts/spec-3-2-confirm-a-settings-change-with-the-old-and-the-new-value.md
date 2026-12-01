---
title: 'Story 3.2: Confirm a settings change with the old and the new value'
type: 'feature'
created: '2026-11-30'
baseline_commit: '5629d36402ffba4dfeab3cd27f31b988c4ae9e2c'
status: 'done'
route: 'dispatch'
review_loop_iteration: 0
context: ['{project-root}/_bmad-output/implementation-artifacts/epic-3-context.md']
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Story 3.1 saves a settings change, but the screen says nothing about it. The brief's core flow («juster metode, margin og avvik → se at prognosen endres», FR-21, SM-3) is only half there: the purchasing manager cannot see what the change did.

**Approach:** After a saved change, the page the user came from shows a confirmation at the top of its product area: one sentence naming each new setting, then one line per affected value with the old and the new value (FR-21 table). The core's `describe_settings_change(before, after)` compares the product's two results, `explanation/` words the lines, and nothing is stored but the settings before the save: the results are computed again on the next request (AD-2, AD-4).

## Boundaries & Constraints

**Always:**
- Sources checked 2026-11-30: epics.md Story 3.2 and Epic 3, UX-DR37, EXPERIENCE.md (Message Catalogue «Settings confirmation», UJ-1 step 4), DESIGN.md (confirmation-message), PRD FR-21, FR-25, SM-3, AD-2, AD-4, AD-10, AD-17, `reference/reference-examples.xlsx` (E1 to E4, E8, FR-21 a to d), the original examiner guidelines (read in full 2026-11-30; criteria 1, 2, 3, 4 and 6), the teacher's feedback on the brief (core flow) and on the PRD (4.4: consequences, not adjectives), AI steering log 54 to 57 and `issues.md`. The guidelines' PDF is local only and is not versioned. Not verified: the teacher's feedback on the brief as a file (only its quotation in the PRD and the logs is in the repository).
- The affected value of each setting is the FR-21 table's: method, window, smoothing factor and unusual weeks → «Grunnprognose»; scenario percentage → «Optimistisk scenario, uke 1» and «Pessimistisk scenario, uke 1»; safety margin → «Foreslått bestillingsmengde». Several changed settings give the union of their values, in that order, once each.
- A line is «Etikett: gammel → ny», with «–» for a missing value, and ends with «(uendret)» when the two values are the same as displayed (14,3 → 14,3, even if the unrounded values differ). Numbers come from `forecasting/display.py` (AD-3).
- First line: «Innstillingen er endret: sikkerhetsmargin er nå 50 %.» For several changes the sentence reads «Innstillingene er endret: …», the clauses joined by commas and «og». Nothing changed (a second «Lagre», NFR-10): «Ingen innstillinger er endret.» alone. Texts the catalogue lacks are written here and added to EXPERIENCE.md with a change-log row.
- The confirmation is a `role="status"` block at the top of the product area (blue-tint, blue-ink text, radius md, 8 × 12 px, UX-DR37) on the product overview and on a product screen, shown once. It compares the product the user came from; from the overview, or for a company without products, only the sentence is shown.
- The session holds only the settings from before the save (inputs, never a result). The first save since the last display is kept when a second save follows, so a double submit still shows the whole change; a note older than 10 minutes, or one that cannot be read, is dropped without an error.
- A change applies at once to every product, and the results are computed again on the next request, never stored (AD-2). Every place where settings can change says «Endringen gjelder alle produkter i bedriften.» (the bar and the page already do; a test names both).
- Company A's confirmation is never shown to company B (AD-7). No JavaScript, no fetch or XHR (AD-10).
- The suggested order quantity, the confidence label and the active warnings of the product screen stay visible without scrolling at 1366 × 768 with the longest confirmation (FR-25).

**Never:**
- No change of the settings form, its validation or its redirect (Story 3.1); no unusual-weeks switch (Story 3.3); no seasonal adjustment; no model, migration or dependency; no stored result; no expected value from the spreadsheet in code or tests (AD-17); no formatting outside `display.py`.
- No lines for values that follow indirectly (the order quantity after a method change): the page itself shows them.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Safety margin | From E4's product: 10 → 50 | «Innstillingen er endret: sikkerhetsmargin er nå 50 %.», «Foreslått bestillingsmengde: 11 → 17» | N/A |
| Method | E1 → exponential smoothing | «Grunnprognose: 14,3 → 13,8» | N/A |
| Window, factor, scenario, unusual weeks | E1 window 4; E2 factor 0,5; E3 20 %; E8 excluded | «14,3 → 14,0»; «13,8 → 14,1»; optimistic and pessimistic lines; «41,0 → 21,3» | N/A |
| Same as displayed | Unusual weeks off for a product with none | «Grunnprognose: 14,3 → 14,3 (uendret)» | N/A |
| Forecast removed or given | Window 12 on a product with 8 weeks; and back | «Grunnprognose: 14,3 → –»; «– → 14,3» | N/A |
| Several settings | Margin and scenario in one save | «Innstillingene er endret: …» and the union of the lines | N/A |
| No product | Saved from the overview | Only the sentence | N/A |
| Nothing changed | Second «Lagre» with the same values | «Ingen innstillinger er endret.» | N/A |
| Shown once | Reload, or another page | No confirmation | N/A |
| Double submit | Two saves in a row | The change from the first before to the last | N/A |
| Stale or damaged note | Older than 10 minutes; not readable | No confirmation, no error | Dropped |
| Other company | A saves, B opens a page | B sees nothing | N/A |

</frozen-after-approval>

## Code Map

- `src/forecasting/settings_change.py` (new) -- `changed_settings(before, after)` and `describe_settings_change(before, after)` over two `ProductResult`s: frozen dataclasses with the changed settings and the affected values (before, after, unchanged); numbers only (AD-2, AD-3). Imports `forecasting/` only.
- `src/explanation/settings_change.py` (new) -- the sentence, the lines and the labels (AD-4); numbers through `forecasting/display.py`, the names of the settings from `explanation/settings_form.py`; imports `forecasting/` and `explanation/` only.
- `src/web/settings_change.py` (new) -- keeps the settings before a save, with the page they are for, in the session and takes them out once (age limit, damaged data).
- `src/web/company_data.py` -- `CompanyData` also holds each product's weeks, and `result_with(data, product_number, settings)` calculates the before result through the core; `src/web/queries.py` unchanged.
- `src/web/views.py` -- `settings_page` remembers the before settings after a valid save; `product_overview` and `product_screen` build `confirmation_context`.
- `src/web/templates/web/_confirmation.html` (new), `products.html`, `product.html`; `src/web/static/web/app.css` -- the block and its style.
- `tests/settings_variants.py` (new; the six FR-21 variants and the values read from the workbook), `tests/test_settings_change.py` (core, new), `tests/test_settings_change_text.py` (new), `tests/test_settings_change_note.py` (the session note, new), `tests/test_settings_confirmation.py` (page flow, new, including the SM-3 flow and the two-account check), `tests/test_company_data.py`, `tests/test_core_imports.py` (picks the new modules up by itself).
- Documents: EXPERIENCE.md (catalogue rows, change log), README, status table, QA log, AI steering log, work log, `sprint-status.yaml`, `deferred-work.md`, `issues.md`, `.logs/mounia-03/`.

## Tasks & Acceptance

**Execution:**
- [x] `src/forecasting/settings_change.py` -- changed settings and the affected values, unchanged by displayed value -- FR-21, AD-2
- [x] `src/explanation/settings_change.py` -- sentence, lines, labels -- FR-21, AD-4, UX-DR37
- [x] `src/web/settings_change.py`, `company_data.py`, `views.py` -- remember, take once, compare before and after -- FR-21, AD-2, AD-7
- [x] `_confirmation.html`, templates, `app.css` -- the block at the top of the product area -- UX-DR37, FR-25
- [x] tests: the six FR-21 variants read from the spreadsheet through the web flow, both directions of «–», every matrix row, the session holds no result, mutation check of the central rules
- [x] documents, README, status table, logs; manual checks in one batch

**Acceptance Criteria:**
- Given the FR-21 table, when each setting is changed for the product it affects, then the confirmation shows the old and the new value read from the spreadsheet (E1 → E2, E1 window 4, E2 factor 0,5, E3 20 %, E4 50 %, E8), and no expected value stands in the code or the tests.
- Given the build commit, when the review fixes are made, then each fix, or each group with one root cause, is its own commit made right after its triage, none is the build commit, the Review Triage Log and the pull request comment name every hash, and `git log` on the branch shows it (DR-7, DR-9).
- Given the epics.md Story 3.2 criteria, when the tests run, then each has a test that names FR-21, FR-25, SM-3, AD-2 or AD-4.

## Implementation Notes

- Built inline from the spec on branch `story/3-2-confirm-a-settings-change-with-the-old-and-the-new-value` (baseline `5629d36402ffba4dfeab3cd27f31b988c4ae9e2c`), committed first as `8acea7d3ae973eb4e09e9186a093eb1736271b71` (code and tests only; the documents follow in their own commit). New: `forecasting/settings_change.py`, `explanation/settings_change.py`, `web/settings_change.py`, `_confirmation.html`, `tests/settings_variants.py` and four test files. Changed: `company_data.py`, `views.py`, two templates, `app.css`, `test_company_data.py`.
- The core module holds two functions: `changed_settings(before, after)` over two `ForecastSettings` (used from a page without a product) and `describe_settings_change(before, after)` over two `ProductResult`s, as AD-2 names it.
- Baseline 1701 passing tests (Story 3.1 end); after the build 1797 passed and 1 skipped (the Docker test). Mutation check of 15 rules: 15 killed (the one first-run «survivor» was the script replacing the text in a template comment; the mutation on the real element was killed).
- Layout measured in headless Chrome 120 (old headless) on pages rendered with Django's test client from a separate database `prognose_s32` (the normal database was not touched): the longest confirmation (four settings, four lines, product 10012 of test company A with two warnings) at 1366 × 768 ends at 290 px, and the order quantity (464 to 513 px), the label (464 to 493 px) and both warnings (bottoms 577 and 643 px) are inside the 768 px; no sideways scrolling at 1366, 820, 390 and 320 px (document width equals viewport width); the chart's SVG, which scrolls inside its frame by design, is the only element past the right edge. Not tested by touch or in Safari: that is the user's batch.
- Review fixes, each its own commit after the build commit (Review Triage Log): `62046e3caac6d2e33502ad92fc96e8213ffef97d` (two tests that could not fail), `abb01a43ec873d1d1b17c616b04a8763285866df` (spreadsheet values read, not written, in the tests), `4846756d23d7fd6048edfe0482fb7e1232e7f33e` (module docstring), `fe2a9cabb0ec0dc735aecb26529df91ab97dbcef` (the note holds the page it is for; this changed the note to `{at, path, settings}`), `f7f2f663538d235a9a991c36c5e7925a1d8cca6d` (note written after the save; defensive, because the session is not saved on a 500) and `ab6fae002e0e0e669ade437b550feb513f639496` (the age counts from the last save). After the review: 1806 passed, 1 skipped; Ruff, format and `makemigrations --check` clean.
- Manual checks by the user 2026-12-01: Safari 18.6 on macOS 15.6.1 and a physical iPhone 13 (iOS version not given): all tests that were run passed (scenario percentage 15 → 20 %, a save without changes, smoothing factor 0,5 → 0,3, four changes at once, reset and Safari's back button, a reload, safety margin 10 → 50 % with the suggested quantity 11 → 17 on the phone). Not reported, so unverified by hand: FR-25 at 1366 × 768 in Safari and the overview showing only the sentence; the start values of the four-change test are not given. Recorded in `docs/qa-logg.md`.
- Merged 2026-12-01 as PR #66 (merge commit `766402c7395c65d971f715b4468fee2740206b43`) after the user's approval; CI on the pull request (run 46639449444, 1807 passed; the Windows setup also passed) and on `main` (run 46639885693, 1807 passed) is green. Commits: `8acea7d` (build), `62046e3`, `abb01a4`, `4846756`, `fe2a9ca`, `f7f2f66`, `ab6fae0` (one per review fix group) and `0f15b55` (spec, catalogue, README, status table, logs).

## Spec Change Log

## Review Triage Log

BMAD Code Review run 2026-11-30 with three read-only subagents (Blind Hunter, Edge Case Hunter, Verification Gap), launched together on the diff of the build commit `8acea7d3ae973eb4e09e9186a093eb1736271b71` and the spec; the project tree (`src/`, `tests/`, `_bmad-output/`) was checksummed before and after and was identical. Each fix is its own commit on the story branch, made right after the triage of its group; none is the build commit. Rows: B = Blind Hunter, E = Edge Case Hunter, V = Verification Gap (its «Other findings» included); «claim» rows are the Edge Case Hunter's spec-claim findings.

| # | Layer | Finding | Verdict | Route and outcome |
|---|---|---|---|---|
| 1 | V1, B12 | `confirmation_of` counts `role="status"` against the word «confirmation», so a second block raises both counts and the assertion holds | medium (reproduced: two includes left every test green) | patch, group 1: `62046e3caac6d2e33502ad92fc96e8213ffef97d`; the count is now `class="confirmation"` at most once; mutation (two includes) fails |
| 2 | B13 | The «same as displayed» test compares E1 with itself, so nothing is rounded; only the private function proves the claim | medium | patch, group 1 (same root cause as 1: a test that cannot fail): `62046e3`; the weeks 14, 14, 14, 15 give 14.333 and 14.25 for windows 3 and 4; mutation (raw equality) fails |
| 3 | B1, E11 (claim) | Page and core tests write spreadsheet values («11 → 17», «14,3 → 14,3», «15,8 → 17,2», 14.3333) although AD-17 and the AC say no expected value stands in a test | medium | patch, group 2: `abb01a43ec873d1d1b17c616b04a8763285866df`; the values are read from E1, E3, E4, FR-21 c and d through `tests/settings_variants.py`. The wording tests keep the catalogue examples as the formatter's own inputs: they test the wording, not a result |
| 4 | B2 | The module docstring and the Code Map say `explanation/settings_change.py` imports only `forecasting/`, but it imports `explanation/settings_form.py` | low | patch, group 3: `4846756d23d7fd6048edfe0482fb7e1232e7f33e` (docstring; AD-1 allows it); the Code Map is corrected in the documentation commit |
| 5 | B3 | The Code Map omits `tests/test_settings_change_note.py` and `tests/settings_variants.py` | low | patch, group 3 (stale description): Code Map corrected in the documentation commit |
| 6 | B6, E4, E13 (claim) | The note is taken by any later overview or product page, so a redirect that is not shown (an unknown product's 404, a prefetch, another tab) leaves it for up to 10 minutes and a later, unrelated page shows it, against the matrix row «another page: no confirmation» | medium (reproduced by reading `take`) | patch, group 4: `fe2a9cabb0ec0dc735aecb26529df91ab97dbcef`; the note holds the page it is for and any other page drops it unseen; mutation (no path check) fails |
| 7 | B15 (first part), E1 | The note is written before `save_settings`; if the save raises, a later page confirms a change that never happened | false in practice | Django's `SessionMiddleware` saves the session only for a response below 500 (`process_response`), so a raising save never keeps the note. Still reordered as a defensive change in `f7f2f663538d235a9a991c36c5e7925a1d8cca6d` (group 5) with a test of the failing save; this test does not kill the reverse mutation, for the reason above, and the log says so |
| 8 | E3, E14 (claim) | The note's age counts from the first save, so a second save at 599 s is read as too old at 601 s | low | patch, group 6: `ab6fae002e0e0e669ade437b550feb513f639496` (direct one-line correction); mutation (no renewal) fails |
| 9 | B7 | Two deliberate saves within ten minutes combine into one confirmation if the first was never shown | low | rejected: with finding 6 fixed the first note is dropped by the first overview or product page, so the combination needs a save without any page being read; the double submit that the design is for is the case it must keep (NFR-10) |
| 10 | B8 | The «after» side is read when the page is shown, so another session of the same company that saves in between would change the confirmation | low | rejected: one user per company and machine (README), and the confirmation then describes the current settings against the settings before this save; a stored «after» would be a result stored (AD-2) |
| 11 | E2 | Two overlapping POSTs (a double click) can both read the old settings and the second session write can drop the first note, so «Ingen innstillinger er endret.» shows | low | rejected: needs two requests that run at the same time on a threaded server for one user; the fix needs a transaction and a lock on the settings row, which is more complexity than the risk. Sequential double submits are covered by a test |
| 12 | B9 | For a product without a forecast, or a setting that does not affect it, the lines read «– → – (uendret)» and give no reason | low | rejected: UX-DR37 and the matrix prescribe «–» and «(uendret)»; a reason would be new copy outside the intent |
| 13 | B10 (part 1) | A `role="status"` block that is already in the page on load is often not announced by a screen reader | low–medium | deferred (`deferred-work.md`): the spec's Design Note 7 and Story 4.2's VoiceOver check decide whether it needs a live region |
| 14 | B10 (part 2) | `list-style: none` on the confirmation's `ul` can drop the list semantics in Safari and VoiceOver | low | deferred with 13: the same pattern is in `.warnings` and `.key`, so it is pre-existing and is checked in Story 4.2 |
| 15 | B11, V4, E12 (claim) | The 1366 × 768 visibility (FR-25) is measured by hand in one browser and no test checks it | low | rejected: the AC asks for a hand check recorded in the QA log; the project has no browser-layout tests, and the measurement is in Implementation Notes and the QA log; Safari is the user's batch |
| 16 | B14 (part 1), E9 | `changed_settings` builds two dictionaries (the float comparison and the new values); a new setting needs both | low | rejected: a new setting must also be added to `SETTINGS`, `AFFECTS` and the texts, and `test_every_setting_has_an_affected_value_and_every_value_a_decimal_count` fails when one is missing; the factor has one decimal, so a float comparison loses nothing |
| 17 | B14 (part 2) | `_value_of` is called twice per value, and `result_with` raises `StopIteration` for an unknown product | low | rejected: the double call is negligible, and `confirmation_context` only calls `result_with` for a product that `data.results` holds |
| 18 | E5 | The note is taken before the page is rendered, so a failure in rendering loses the confirmation | low | rejected: a rendering failure shows the error page, not a page without confirmation, and a reload then has no note to show |
| 19 | E6 | `result.scenarios` could be an empty tuple and `scenarios[0]` would raise | false | `forecast_product` gives `None` or a tuple of three (`HORIZON_WEEKS`); no path gives an empty tuple |
| 20 | E7 | The changed settings are read from the results' `settings`, not from the inputs, so a stale result gives a wrong sentence | false | each `ProductResult` carries the settings it was calculated with (`settings=settings` in `forecast_product`), so they cannot differ; the page test of the variants compares both |
| 21 | E8 | A changed window under exponential smoothing names a setting that does not apply | false | the form ignores the field of the method that is not selected (Story 3.1), so the note can never hold such a change |
| 22 | B4, V3 | The spec status says `in-review` while the sprint status says `in-progress`, the last task is open, the logs are empty and the catalogue rows are not in the diff | false | the documents, the catalogue rows, the logs and the status come in the documentation commit after the review (the build commit holds code and tests only, by the routine); the sprint status is set to `review` by step 5 |
| 23 | B5, E10, V2 | `last_updated` in `sprint-status.yaml` went from 21:40 to 21:06 | false | the old value was ahead of the clock (the file was last committed at 19:57 and the machine's time was 21:06 when it was written); the new value is the real time |

## Design Notes

Open choices decided here, not by the user (they would see them in the result; change them if they do not fit): (1) the confirmation lists only the FR-21 table's affected value per setting, not the order quantity after a method change; (2) «(uendret)» means the same as displayed; (3) the scenario lines say «uke 1», because weeks 2 and 3 repeat week 1 until FR-9 (Story 5.1 words them per week, as the deferred chart entry says); (4) nothing is stored but the settings before the save, so the results are never stored (AD-2); (5) a second save keeps the first before, so a double submit does not erase the confirmation; (6) «Ingen innstillinger er endret.» is shown when a save changes nothing, so «Lagre» never ends in silence; (7) the page is not told to a screen reader beyond `role="status"` (VoiceOver is checked in Story 4.2).

## Verification

**Commands:**
- `uv run pytest` -- expected: all pass, none skipped except the Docker test
- `uv run ruff check` and `uv run ruff format --check` -- expected: clean
- `uv run python src/manage.py makemigrations --check --dry-run` -- expected: no changes

**Manual checks (if no CLI):**
- The confirmation at 320, 390 × 844, 820 × 1180 and 1366 × 768 in headless Chrome: no sideways scroll, and at 1366 × 768 the suggested order quantity, the label and the warnings are visible without scrolling; Safari and iPhone 13 by the user, in one batch.
