---
title: 'Story 2.12: Explain each forecast in plain Norwegian'
type: 'feature'
created: '2026-11-29'
baseline_commit: '45cdd21c86a7a94e5292927d6ac366fa6971c644'
status: 'done'
route: 'dispatch'
review_loop_iteration: 0
context: ['{project-root}/_bmad-output/implementation-artifacts/epic-2-context.md']
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The product screen shows the numbers, the warnings and the worksheet, but no short plain-Norwegian account of how the forecast and the order quantity came about, so the purchasing manager cannot explain a decision without reading every number (FR-26, SM-6).

**Approach:** Add the last panel «Forklaring», below the worksheet, with a template explanation written by a new `explanation/explanation.py` from named placeholders that are filled from `ProductResult` through `forecasting/display.py` (AD-4, AD-5). Nothing in `forecasting/` is calculated or changed, and no language model takes part (AG-1, AG-2).

## Boundaries & Constraints

**Always:**
- Sources checked 2026-11-29: epics.md Story 2.12, PRD FR-26, FR-27, AG-1, AG-2, SM-6, EXPERIENCE.md «Explanation» (UX-DR31) and its Strøsand 25 kg example, AD-4, AD-5, the teacher's PRD feedback point 4.2 (the allowed numbers, placeholders; `tilbakemelding-prd.md`), and the review of the PRD against the examiner guidelines. **Unverified:** the examiner guidelines themselves are not stored in the repository, only the summary in `review-sensorveiledning.md`; the teacher's feedback is read from the PRD folder's files, not from Canvas.
- Order of the sentences (FR-26, UX-DR31): the method and settings; the calculation weeks and the week forecasts; the weeks left out and why; every active warning and note; the order calculation; the weeks of cover; the confidence label and its reason; the scenarios. The text of the demo product «Strøsand 25 kg» equals the example in EXPERIENCE.md, no-break spaces read as spaces.
- Numbers (FR-27): only the allowed ones. No sales figures, no week numbers of calculation weeks, included unusual weeks or level-shift weeks. A year stands only next to a week left out, or a horizon week, that lies in another year than the latest data week. Every number is written through `display.py` (AD-3) and every count phrase comes in singular or plural.
- Templates are named-placeholder strings in one dict; `explanation_values` fills them from the result. The same result gives the same text. The panel holds the text only (FR-27: kept apart, below every calculated number); no language-model label, because FR-28 is not built.
- Decisions this build takes (2026-11-29; the user may change them): (1) a stockout week is explained in the «weeks left out» sentence, as the example does, and not again as a warning; the recent unusual weeks, old data and insufficient data have their own sentences; a level shift has none, because its warning (FR-17b) is Should, and it appears in the confidence reason only. (2) With nothing left out the text says «Ingen uker er holdt utenfor beregningen.». (3) The explanation lists the stockout weeks and the excluded unusual weeks of the whole history, as the worksheet does. (4) Quantity 0: «Prognose foreslår ikke å bestille noe.»; no weeks of cover (week-1 forecast 0): a sentence without a number. (5) Without a forecast the text has the no-forecast sentence with the insufficient-data warning text placed as it is, the weeks left out, the other active warnings, the decision sentence (the existing `NO_DECISION`) and the confidence sentence. (6) The core returns numbers, not strings (AD-3), so «ProductResult exposes the allowed numbers as display strings» is read as: `explanation_values` makes them from the result through `display.py`, and the test builds its allowed set from the result on its own.

**Never:**
- No «KI-omformulert forklaring», no `web/rephrase.py`, no network call (FR-28, Should). No seasonal text (FR-9), no per-scenario order quantity (FR-13), no settings form (Epic 3), no step 3 of the path. No model, migration, seed, dependency or `forecasting/` calculation change; no expected value copied into code (AD-17); no number formatted outside `display.py` (AD-3).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Demo product | Strøsand 25 kg, defaults, latest week 45/2026 | text equals the EXPERIENCE.md example | N/A |
| Exponential smoothing | method ES, factor 0.3 | method sentence names the factor and the number of calculation weeks | N/A |
| Unusual weeks out | setting excludes them | warning sentence ends «holdes utenfor beregningen»; the weeks are also in «holdt utenfor» with the reason uvanlig | N/A |
| Nothing left out, no warning | clean 104-week product | «Ingen uker er holdt utenfor beregningen.»; label «høyt», reason all clear | N/A |
| Other year | stockout week from 2025, or horizon crossing New Year | the year only on those weeks («uke 50/2025», «uke 53, 1/2027 og 2/2027») | N/A |
| Old data | more than 8 weeks since the latest valid week | sentence with the weeks since, the label's reason says so | N/A |
| Quantity 0 | stock covers the forecast | «Prognose foreslår ikke å bestille noe.»; cover sentence kept | N/A |
| Forecast 0 | week-1 forecast 0 | no weeks-of-cover number, a sentence says why | N/A |
| No forecast | too few valid or calculation weeks, or no sales week | no-forecast sentence and its warning text, no method, week forecast, order, cover or scenario sentence | no ISO week needed without a sales week |
| Every product | both seed companies | text exists and every number is allowed (FR-27) | N/A |

</frozen-after-approval>

## Code Map

- `src/explanation/explanation.py` (new) -- `TEMPLATES`, `explanation_values(result, iso_year, iso_week)`, `explain(result, ...)` (key and text per sentence) and `explanation_text`. Reuses `explanation/trust.py` (warning and note texts, the reason phrases), `explanation/decision.py` (`NO_DECISION`), `forecasting/display.py`, `forecasting/horizon.py`, `forecasting/trust.py` codes and `worksheet.used_weeks`; imports `forecasting` and `explanation` only (AD-1).
- `src/explanation/trust.py` -- a public `reason_phrases(result)` (deciding condition and other phrases, unformatted) that `_reason_parts` now uses; no wording changes.
- `src/forecasting/display.py` -- `week_list_marking_year(weeks, current_year)`: «uke 53, 1/2027 og 2/2027», the year only on weeks outside `current_year`.
- `src/web/views.py`, `templates/web/product.html`, `_explanation.html` (new), `static/web/app.css` -- the panel after the worksheet, with the existing `.panel` look.
- `tests/test_explanation.py` (new) -- snapshots, determinism, the EXPERIENCE.md example read from the file, the allowed-number test over both seed companies and the reference products, the template coverage test; `tests/test_product_screen.py` -- the panel is last and has its heading; `tests/test_forecasting_display.py` -- the new display function.
- Documents: EXPERIENCE.md (catalogue rows, change log), `docs/` logs and status table (FR-26, FR-27), `README.md` if it lists the product screen, `sprint-status.yaml`, `.logs/mounia-03/`.

## Tasks & Acceptance

**Execution:**
- [x] `src/forecasting/display.py` -- add `week_list_marking_year` -- one rule for the year of a week left out or of a horizon week
- [x] `src/explanation/trust.py` -- expose `reason_phrases` -- the explanation places the same phrases as the trust panel
- [x] `src/explanation/explanation.py` -- the templates, the values and `explain` -- FR-26, FR-27, AD-4, AD-5
- [x] `src/web/views.py`, `product.html`, `_explanation.html`, `app.css` -- the last panel «Forklaring»
- [x] `tests/` -- as in the Code Map, including every row of the matrix
- [x] Documents and logs -- as in the Code Map
- [x] Revision 2026-11-29 (the user's manual test): the explanation rewritten into four plain parts, a second review (pass 2) -- **reverted the same day** by the user's later instruction that the original requirements go first
- [x] Restoration 2026-11-29: the sentence order, the order calculation, the weeks of cover, the scenarios and the example of EXPERIENCE.md restored (FR-26, FR-27, the story's acceptance criteria, the teacher's I-3); PRD and `epics.md` unchanged; the requirements check below

**Acceptance Criteria:**
- Given any product screen, when it renders, then «Forklaring» is the last `h2` panel, below the worksheet, and a product of another company still gives «not found».
- Given the same result twice, when the explanation is written, then the text is equal and each template has a snapshot.
- Given every product of the seed companies, when every number is taken from its text, then each is an allowed number for that product, and the page has no new query, script or request.

## Implementation Notes

Built inline in one session (2026-11-29); reviewers were the only subagents. **Current state: the restored, requirement-first version** (see the Spec Change Log); the paragraph below is the history. First build: three reviewers, 13 findings. After the user's manual test (Safari on the Mac and the iPhone 13: the panel shows right, but the text was too long and technical) the explanation was rewritten into four parts, with a second review by two reviewers (Review Triage Log, pass 2). Verified after the restoration: `uv run pytest` 1513 passed and 1 skipped (the Docker test; it was 1604 with the four-part rewrite), Ruff and `makemigrations --check` clean; the layout of the panel measured again for the restored text in headless Chrome at 320, 390, 820 and 1366 px for a product with and one without a forecast, with no sideways scroll. A mutation check: a sales figure («31») and a calculation week («uke 43») added to a template were both caught by the number test (repeated on the restored version). Files: `src/explanation/explanation.py` (new), `explanation/trust.py` (public `reason_phrases`), `forecasting/display.py` (`week_list_marking_year`), `web/views.py`, `_explanation.html`, `product.html`, `app.css`, tests, EXPERIENCE.md (the templates bullet and a change-log row only; the example is the original). `epics.md` and the PRD are unchanged. Safari and the real iPhone 13 have not seen the restored text; they belong to the user.

## Spec Change Log

**2026-11-29, first renegotiation by the user (after the manual test in Safari on the Mac and on the iPhone 13) -- SUPERSEDED.** The first version passed the checks of the screen, but the user found the explanations too long and too technical, and asked for four parts: what Prognose recommends, why, how certain the suggestion is, what the user should do. The frozen block was changed to four parts, without the order calculation line, the weeks of cover, the scenarios or the week forecasts, with the example rewritten, and `epics.md` got a note. A second review followed (pass 2).

**2026-11-29, second instruction by the user -- CURRENT; it overrules the first.** The original requirements (FR-26, FR-27, the acceptance criteria of the story in `epics.md`, the PRD and the teacher's feedback) go before the wish for a simpler text. The user asked to restore the required order, the order calculation, the weeks of cover, the scenarios and the Strøsand example where the criteria demand them, to keep the plainer Norwegian only where it meets the requirements, and not to change the PRD or `epics.md`.
- **Restored:** the frozen block (order of the sentences, the example for Strøsand 25 kg, the decisions and the matrix) as it was before the first renegotiation; `explanation/explanation.py` with 21 templates, one paragraph in the panel; the EXPERIENCE.md example and bullets; `epics.md` (the note is removed, the file is as on `main`).
- **Why:** FR-26 and the acceptance criteria of the story fix the order and the example word for word. The teacher's feedback, read in full (`tilbakemelding-prd.md`, and the reconciliation `reconcile-tilbakemelding-prd.md`), says in I-3 that the explanation must let the user follow the order calculation by hand, and in G2 that the unrounded result and the horizon weeks 1 to 3 must not be trimmed away just to pass the FR-27 test.
- **Plainer Norwegian that is kept:** where the example does not fix the wording: the missing-forecast text states that there is no forecast, why, and that the user decides (`NO_DECISION`), a quantity of 0 and a missing weeks of cover have their own sentences, and the reason for the label is in words. The example for Strøsand 25 kg fixes the rest, so a simpler text there needs a change of EXPERIENCE.md and of the story, which is the user's decision (open item).
- **Kept from the four-part work:** nothing in the code; the history, the review (pass 2) and the logs. Findings of pass 2 are re-triaged against the restored version in the table below.

## Review Triage Log

Pass 1 (2026-11-29; Blind Hunter, Edge Case Hunter, Verification Gap, all read-only subagents). Routes: patch = fixed in this story; rejected = no change.

| # | Layer | Finding | Verdict | Evidence and route |
|---|-------|---------|---------|--------------------|
| 1 | Blind | Singular forms missing for counts | false | «Gamle data» needs more than 8 weeks, the window is at least 2 and exponential smoothing has at least 3 calculation weeks, so the plural is always right; `recent_unusual` has both forms. Rejected. |
| 2 | Blind | Scenario sentence names no unit or week | low | The wording is the EXPERIENCE.md example, which the story requires word for word; weeks 2 and 3 repeat week 1 without seasonal adjustment. Rejected. |
| 3 | Blind | `no_forecast` could raise `KeyError` | false | `INSUFFICIENT_DATA` is active whenever there is no forecast (`forecasting/trust.py`), and the product screen test renders a product without a forecast. Rejected. |
| 4 | Blind | Reason text for the two no-forecast conditions lives in `explanation.py`; the reason phrases are computed twice | low | The module is `explanation/`; the drift risk is two short phrases and a loud `KeyError`. The module docstring was made exact. Rejected. |
| 5 | Blind | Repeated information, one long paragraph | false | The example of EXPERIENCE.md is one paragraph with the same repeats, and the story requires equality. Rejected. |
| 6 | Blind, Edge | No-forecast products with excluded unusual weeks do not name them; the case is untested | medium | Confirmed: a 10-week product with an excluded unusual week gave «Produktet har 9» without the week left out. Patch: `left_out_unusual` for every product with excluded unusual weeks, and a snapshot and an order test. |
| 7 | Blind | The FR-27 number check is a set check | false | The story defines the check as a set of allowed numbers per product; a value cannot tell a sales figure from an equal allowed number. Settings are whole percents (`_check_percentage`). Rejected. |
| 8 | Blind | `test_product_screen.py` imports a helper from `test_explanation.py` | low | The same idiom is used for `test_company_data` and `test_error_pages`. Rejected. |
| 9 | Blind | Thin integration coverage; placeholders not fully checked | medium | Patch: a page test for a product without a forecast, and a test that every placeholder is a named identifier that `explanation_values` makes. |
| 10 | Blind | `week_list_marking_year` repeats `week_list` | low | The year rule differs, and merging adds a parameter to a shared function. Rejected. |
| 11 | Gap | The leads for «færre enn 12» and «færre enn 100 gyldige uker» are not pinned | medium | Confirmed by the reviewer's demonstration. Patch: two builders and two snapshots. |
| 12 | Gap | The order of the sentences is asserted for the demo product only | medium | Patch: order tests for a product with every part, and for two products without a forecast. |
| 13 | Edge | A note other than FR-7 is left out silently | medium | The trust texts raise `KeyError` for such a note. Patch: `NOTE_KEYS`, a `KeyError` test. |

Pass 2 (2026-11-29, after the rewrite; an edge-case reviewer and an acceptance reviewer, read-only subagents). 14 findings after merging: 7 fixed, 2 documented, 5 rejected.

| # | Finding | Verdict | Evidence and route |
|---|---------|---------|--------------------|
| 1 | The weeks left out are listed without a limit (143 words with 59 stockout weeks) | medium | Confirmed. Patch: more than `MAX_WEEKS_NAMED` (6) weeks of one kind give «Flere uker er ikke regnet med … Arbeidsarket viser hvilke.»; two templates, two snapshots, a length test. |
| 2 | The test that nothing is repeated from the worksheet runs on the demo product only, and the allowed set still holds the worksheet figures | medium | Confirmed. Patch: the allowed set of the number test no longer has the margin amount, the unrounded order, the weeks of cover, the week forecasts, the scenarios or the horizon weeks, so every product is checked. |
| 3 | «Uker med uvanlig høyt salg er tatt med» is false when the unusual week lies outside the window (the demo product) | medium | Confirmed. Patch: the sentence only when an unusual week is among the weeks used; the example in EXPERIENCE.md lost the sentence; two builders and a test. |
| 4 | «dekker de 0 på lager» and «og 0 på lager trengs det 2 til» read badly | low | Confirmed. Patch: «et lager på N», «mangler det N for neste uke»; stock 0 snapshots. |
| 5 | «Prognose regner ut en prognose» is clumsy | low | Patch: «Når produktet har …, kan Prognose regne ut en prognose.» |
| 6 | No test of stock 0, an unusual week outside the window or a long list | low | Patch: builders `stock_zero`, `stock_zero_no_sales`, `unusual_in_window`, `unusual_outside_window`, `many_stockouts`, `many_unusual_excluded`. |
| 7 | EXPERIENCE.md says «as in the mockup», but the mockup file still has the old text | low | Patch: the sentence names the mockup as not updated; the test marker follows. The mockup file is left as it was. |
| 8 | PRD and epics still say the old order | withdrawn | Moot after the second instruction: the PRD and `epics.md` are unchanged and the code follows them. |
| 9 | FR-26 partly dropped: the method is not named, the number of calculation weeks only for smoothing, the order calculation line is one sentence | documented | The user's request; told in the report. |
| 10 | «gyldige uker», «salgshistorikk», «nytt nivå» and «faktor» are still in the text | rejected | They come from the R-16 reason that the trust panel shares; changing them in one place only gives two wordings. Low. |
| 11 | The reason repeats the stockout and unusual counts that «Hvorfor?» names, and the order basis repeats the margin and the stock | rejected | The reason of R-16 is required, and the order basis is the one sentence of FR-26 that is kept. |
| 12 | The no-forecast advice does not name the setting that would help (the window, unusual weeks) | rejected | The settings form is Epic 3; naming a setting the user cannot yet change would mislead. |
| 13 | The warning test uses loose substrings | rejected | The key lists and snapshots pin each sentence. Low. |
| 14 | The `ValueError` in `_no_forecast_key` is unreachable | rejected | A defensive, loud failure for a new no-forecast reason. |

The reviewers could not run the page tests together, because the test database was in use by the other reviewer; all tests were run once after both had finished.

**Pass 2 re-triaged against the restored version (second instruction, 2026-11-29).** Pass 2 reviewed the four-part text, which is no longer in the code, so no new review round was run: the restored code is the reviewed code of pass 1 (three reviewers, 13 findings, five patched) plus three tests. What carries over:
- No limit on the number of weeks listed (pass 2, #1): not capped, because FR-26 asks for «which weeks were left out and why»; a product with stockouts in 59 weeks gets a long sentence (known limitation, the worksheet lists the same weeks).
- «Det er 1 uvanlig uke de siste 12 ukene, og uvanlige uker tas med i beregningen» (pass 2, #3): the sentence is the example wording and the trust panel's warning; it states the setting («tas med»), not that the week lies in the window. Kept, because the example fixes it.
- Stock 0 and one valid week (pass 2, #4, #6): read right in the restored templates («og 0 på lager blir utregningen 11,00», «1 gyldig uke»); two snapshots and a test added.
- The narrower allowed set and the «does not repeat the worksheet» tests (pass 2, #2) are dropped on purpose: FR-27 allows the safety margin amount, the unrounded result, the weeks of cover, the scenarios and the horizon weeks, and FR-26 requires them.

## Requirements check (2026-11-29, restored version)

| Source | Requirement | Met by | Test |
|---|---|---|---|
| Story AC 1, UX-DR31, FR-27 | Last panel «Forklaring», below every calculated number, sentences in the order of FR-26 | `explanation.py`, `_explanation.html`, `product.html` | `test_the_explanation_is_the_last_panel_and_has_the_text_of_the_example`, `test_the_sentences_come_in_the_order_of_fr_26`, `test_the_sentences_keep_their_order_when_every_part_is_there` |
| Story AC 2 | Strøsand 25 kg equals the example in EXPERIENCE.md | the 21 templates | `test_the_demo_product_has_the_example_of_the_catalogue` (example read from the file; the file is the original, restored from `main`) |
| Story AC 3, FR-26 | Same result, same text; a snapshot for each template | pure functions | `test_the_same_result_gives_the_same_text`, `test_each_template_has_a_snapshot`, `test_every_template_has_a_snapshot` |
| Story AC 4, FR-27, SM-6, teacher 4.2a | Every number is an allowed number, for the examples, the reference products and all 62 seed products | allowed set built in the test from the result | `test_every_number_of_...` (4 tests) |
| Story AC 5, AD-5, teacher 4.2b | Named placeholders, filled from `ProductResult` through `display.py` | `explanation_values` | `test_every_template_is_filled_from_named_placeholders` |
| FR-27 | No sales figures, no calculation weeks, year only on a week of another year | `week_list_marking_year` | `test_the_text_leaves_out_...`, `test_the_year_stands_only_...` |
| Story AC 6, FR-26 | Product without a forecast: no forecast and why, the warning, the label, only allowed numbers; no model | no-forecast templates | `test_a_product_without_a_forecast_says_why_and_has_no_forecast_sentences`, the page test for 10040 |
| FR-26, teacher I-3, G2 | The user can follow the order calculation by hand: the unrounded result, the weeks of cover, the scenarios | `order`, `weeks_of_cover`, `scenarios` | `test_the_order_calculation_and_the_scenarios_stay_in_the_text` |
| AG-1, AG-2 | No language model, no network | none imported | import boundary (AD-1) |
| FR-28 (Should), FR-9, FR-17b | Not built, as the story says | – | – |

**Unverified:** the examiner guide itself is not in the repository; only `review-sensorveiledning.md` was read.

## Verification

**Commands:**
- `uv run pytest -q` -- expected: all pass
- `uv run ruff check . && uv run ruff format --check .` -- expected: clean
- `uv run python src/manage.py makemigrations --check --dry-run` -- expected: no changes
