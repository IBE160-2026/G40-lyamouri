---
title: 'Story 3.3: Switch unusual weeks on the product screen'
type: 'feature'
created: '2026-12-01'
baseline_commit: 'c19102304f3b1b0102db79f15ad115bf648ad950'
status: 'done'
route: 'dispatch'
review_loop_iteration: 0
context: ['{project-root}/_bmad-output/implementation-artifacts/epic-3-context.md']
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Unusual weeks can be switched in or out only on Innstillinger, a page of its own. The brief's core flow («juster metode, margin og avvik → se at prognosen endres», FR-21, SM-3) says the change can be made from the product screen, and UJ-1 step 4 shows how much the unusual weeks matter in one step. Until this story the Must scope has no way to do that, and the gate for Should work (SM-1 and SM-3, SM-C2) is not passed.

**Approach:** A switch below the chart legend on the product screen posts the setting «Uvanlige uker» to `/innstillinger/uvanlige-uker/` and returns to the same product with Story 3.2's confirmation. It reuses Story 3.1's saving, validation and return path, so the change applies to every product at once, and `app.js` only submits it on toggle while the button «Lagre» does the same without scripts (AD-10, AD-11, D-5). An automated test runs the whole SM-3 flow through the web application.

## Boundaries & Constraints

**Always:**
- Sources checked 2026-12-01: epics.md Story 3.3 and Epic 3, `epic-3-context.md`, PRD FR-2, FR-16, FR-21, FR-25, SM-3, NFR-6, NFR-10, NFR-11, DR-6, SM-C2, the architecture spine (AD-7, AD-10, AD-11, URL map), EXPERIENCE.md (UX-DR25, Message Catalogue «Unusual-weeks switch», UJ-1 step 6, Accessibility), DESIGN.md (unusual-weeks-switch, touch screens), the mockup `konsept-d-kombinert.html` (`.switchrow`), `reference/reference-examples.xlsx` (E1, E2, E4, E8, FR-21 d), the examiner guidelines (PDF read in full 2026-12-01, hash `a0069856…`; criteria 1, 2, 3, 4, 6), the teacher's feedback on the brief (core flow) and the PRD as quoted in the repository, `deferred-work.md`, `issues.md`, AI steering log 54 to 58, the Story 3.2 spec and logs. Not verified: the teacher's feedback as files (only the extract and the quotations in the PRD and the logs are in the repository); the PDF is local only and not versioned.
- The switch stands in the chart panel after the legend and before the note, after a hairline with 12 px above (UX-DR25), also for a product without sales weeks (the setting applies to the company, FR-21). It is a POST form with CSRF protection and a hidden `next` with the page's own path and query (AD-10).
- The control is a real `<input type="checkbox" role="switch">` with `autocomplete="off"`, inside a `<label>` that holds the track (40 × 22 px, blue and knob right when included; `field` gray and knob left when excluded) and the text: the state in bold, what switching does, and «Endringen gjelder alle produkter i bedriften.». Included: «Uvanlige uker tas med.» and «Slå av for å holde dem utenfor.»; excluded: «Uvanlige uker holdes utenfor.» and «Slå på for å ta dem med.» The text comes from `explanation/` (AD-4); the two excluded sentences are new and are added to EXPERIENCE.md with a change-log row.
- The form always sends an explicit value, `unusual_weeks=included` or `excluded` (a hidden field before the checkbox, so the last value wins), so a repeated submit sets the same state and does not toggle (NFR-10). Validation and the saving are Story 3.1's: the same two choices, the same `INCLUDED` and `EXCLUDED`, a row made with the FR-20 defaults when the company has none.
- A valid POST saves only the company's `unusual_weeks_included`, remembers the settings from before (Story 3.2's note, for the page in `next`) and redirects to `return_path(next)`; the page then shows the confirmation of 3.2, for example «Innstillingen er endret: uvanlige uker holdes nå utenfor.» and «Grunnprognose: 41,0 → 21,3» for the product built from E8. A value that is neither choice, or missing, changes nothing, keeps the previous value and gives «Ingen innstillinger er endret.» on the page it returns to.
- Without a script the small secondary button «Lagre» (the `button-small` variant) sits next to the switch and sends the change. `app.js` hides it and submits the form when the switch is toggled by mouse, touch or Space. The script is only an enhancement (AD-11); no fetch or XHR.
- On touch screens the label and the button each have a target of at least 44 × 44 px, and the track keeps 40 × 22 px (NFR-6, UX-DR7). The switch has a visible 3 px focus ring on the track, a name from its label, a state that a screen reader reads (checked or not), and remains visible in forced-colors mode (NFR-11).
- The switch changes nothing but the setting: the chart still marks every unusual week, the warning text follows the setting («holdt utenfor»), «Prognoseutregning» lists the excluded weeks and the number of weeks used, and switching never adds or removes the unusual-weeks warning (FR-16).
- The route is reached only by POST and only by a logged-in company; it reads and writes only that company's row (AD-7). A GET gives the 405 page; a failed CSRF check gives Story 1.8's answer. The two-account test covers `/innstillinger/uvanlige-uker/`.
- The SM-3 test logs in through the web application, opens a product, checks the sales history, the forecast calculation and the scenarios, changes the forecasting method, the safety margin and the unusual-weeks setting, and sees each affected value change, each read from the workbook (AD-17).
- The suggested order quantity, the label and the active warnings stay visible without scrolling at 1366 × 768 (FR-25); the switch is below them and the confirmation at the top stays as measured in Story 3.2.
- Included from `deferred-work.md` and `issues.md`: the Safari check of FR-25 at 1366 × 768 with the confirmation and of the overview that shows only the sentence (Story 3.2's open point) goes in this story's one manual batch. The QA log's entry for Story 3.2 is corrected with the start and end values of the four-change test that the user confirmed on 2026-12-01 (moving average, window 3, inactive smoothing factor 0,3, scenario 15 %, unusual weeks «Tas med», margin 15 % → exponential smoothing, factor 0,5, scenario 20 %, «Holdes utenfor», margin 15 %); the other unverified points stay unverified.
- Each review fix is its own commit after the build commit; a group shares a commit only for one root cause (DR-7, DR-9, AI steering log 56).

**Never:**
- No change to Innstillinger, `SettingsForm`, `return_path`, the confirmation or the core, except what the shared validation needs; no new setting, model, migration or dependency; no seasonal adjustment; no stored result; no formatting outside `forecasting/display.py`; no expected value from the spreadsheet in code or tests (AD-17).
- No fetch, XHR, client-side state or toggle that depends on the page's old state (AD-10); no switch outside the product screen.
- VoiceOver, the screen-reader announcement of the confirmation and of the switch's new state are not built here: they are Story 4.2's NFR-11 check (deferred-work.md).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Switch off | E8 product, included; toggle | Setting «holdes utenfor»; page reloads with «Innstillingen er endret: uvanlige uker holdes nå utenfor.» and «Grunnprognose: 41,0 → 21,3» | N/A |
| Switch on again | Same product, excluded; toggle | «uvanlige uker tas nå med.», «Grunnprognose: 21,3 → 41,0»; the warning count is unchanged | N/A |
| No script | Button «Lagre» | Same result as the toggle; button visible | N/A |
| With script | Toggle by mouse, touch or Space | Button hidden, form submitted once | N/A |
| Product not affected | Strøsand 25 kg, week 42 outside the window | «Grunnprognose: 14,3 → 14,3 (uendret)» | N/A |
| Same state sent again | Double submit, reload, Back | Same state, no error; a second identical POST says «Ingen innstillinger er endret.» | N/A |
| Missing or unknown value | `unusual_weeks` absent or «x» | Nothing saved, previous value kept, «Ingen innstillinger er endret.» | Refused |
| Product without sales weeks | No chart, no legend | Switch still below the chart panel's text | N/A |
| Other company | A switches, B opens a page | B's setting and pages unchanged | N/A |
| GET | `/innstillinger/uvanlige-uker/` | 405 page | Norwegian page |
| Outside address in `next` | `next=https://…` | Product overview | N/A |
| No login | POST without session | Login page | Redirect |
| Other settings | Margin 15 %, method exponential | Untouched by the switch | N/A |

</frozen-after-approval>

## Code Map

- `src/web/views.py` -- `product_screen` adds `unusual_switch`; new `unusual_weeks_switch` (`require_POST`) validates, saves, calls `pending_change.remember` and redirects through `return_path`; reuses `settings_page`'s way of remembering the settings from before.
- `src/web/urls.py` -- route `innstillinger/uvanlige-uker/`, name `unusual_weeks`.
- `src/web/forms.py` -- `UnusualWeeksForm` (one field) and the choice check that `SettingsForm.clean_unusual_weeks` already makes, shared.
- `src/web/queries.py` -- `save_unusual_weeks(company, included)`: AD-7 module, company first, only that column.
- `src/explanation/unusual_switch.py` (new) -- the texts of the two states (AD-4); the scope sentence is `settings_bar.SCOPE_NOTE`.
- `src/web/templates/web/_unusual_switch.html` (new), `_chart.html` -- includes the switch after the legend and in the no-sales case; the legend and the note stay.
- `src/web/static/web/app.css`, `app.js` -- the track, the knob, the focus ring, forced-colors, the 44 px targets; hide the button and submit on `change`; `tests/test_app_shell.py` runs the real script in `node`.
- Tests: `tests/test_unusual_weeks_switch.py` (route, markup, matrix, isolation, CSRF, idempotency, E8 round trip), `tests/test_core_flow.py` (SM-3), `tests/test_app_shell.py`, `tests/test_settings_confirmation.py` (the scope sentence in a third place), `tests/test_isolation.py`.
- Documents: EXPERIENCE.md (catalogue row and change log), README, `docs/statustabell.md`, `docs/qa-logg.md` (also the Story 3.2 correction), `docs/arbeidslogg.md`, `docs/ki-styringslogg.md`, `.logs/mounia-03/` and `issues.md`, `deferred-work.md`, `sprint-status.yaml`.

## Tasks & Acceptance

**Execution:**
- [x] `src/explanation/unusual_switch.py`, `forms.py`, `queries.py` -- texts, validation and saving of the one setting -- FR-21, AD-4, AD-7, AD-9
- [x] `views.py`, `urls.py` -- the POST route with the confirmation and the return path -- FR-21, AD-10, NFR-10
- [x] `_unusual_switch.html`, `_chart.html`, `app.css`, `app.js` -- the switch, its states, the button, the script -- UX-DR25, UX-DR7, NFR-6, NFR-11, D-5
- [x] tests: every matrix row; the E8 round trip with the values and the warning from the workbook and the core; the SM-3 flow; two-account and CSRF; the script in `node`; a mutation check of the central rules
- [x] layout and accessibility checks (headless Chrome at 320, 390, 820 and 1366 px; accessibility tree; contrast), privacy scan, then documents, logs and one manual batch

**Acceptance Criteria:**
- Given epics.md Story 3.3, when the tests run, then each of its criteria has a test that names FR-16, FR-21, FR-25, SM-3, NFR-6, NFR-10, AD-7, AD-10 or AD-11.
- Given the build commit, when review fixes are made, then each fix, or each group with one root cause, is its own commit after its triage, none is the build commit, and the Review Triage Log and the pull request comment name every hash.
- Given the Story 3.2 QA entry, when the documents are updated, then the four-change test's start and end values are stated as the user confirmed them and the other unverified points still say unverified.

## Implementation Notes

- Built inline from the spec on branch `story/3-3-switch-unusual-weeks-on-the-product-screen` (baseline `c19102304f3b1b0102db79f15ad115bf648ad950`), committed first as `8d76125edfc8a7fdc96c7cd3c77986f5734d525d` (code and tests only; the documents follow in their own commit). New: `explanation/unusual_switch.py`, `_unusual_switch.html`, `tests/test_unusual_weeks_switch.py`, `tests/test_core_flow.py`. Changed: `views.py`, `prognose/urls.py`, `forms.py`, `queries.py`, `_chart.html`, `app.css`, `app.js`, `tests/test_app_shell.py`, `tests/test_week_screen.py` (the hook test knows the switch hooks, and the touch-target test the `.switch` selector). The route is in `src/prognose/urls.py`, not `src/web/urls.py` as the Code Map said.
- The core, the confirmation, `SettingsForm`, `return_path` and the model are unchanged; `clean_unusual_choice` in `forms.py` is the one choice check that Innstillinger and the switch share.
- Baseline 1806 passing tests and 1 skipped (the Docker test); after the build 1855 passed and 1 skipped (42 of the 49 more are in the new and changed test files, the rest are extra cases of existing parametrized tests, not checked one by one); Ruff, format and `makemigrations --check` clean. Mutation check of 20 rules (wrong state saved, no note, no return path, no POST-only, unknown choice read as «excluded», a query that writes every company or resets other settings, hidden field after the box, no `role="switch"`, no `autocomplete="off"`, button hidden in the HTML, no CSRF token, switch before the legend, the script leaving the button, sending on `click`, no `submit` fallback, a 41 px track, no touch target, no scope sentence, an unmirrored text): 20 killed. The first run left one survivor (an unknown choice read as «excluded»), because the test started from a state that was already «excluded»; the test now runs from both states.
- Layout and accessibility, measured in headless Chrome 120 (old headless, through the DevTools protocol) against the local server with a separate database `prognose_s33` (the normal database was not touched), on 10025 (E8): the track is 40 × 22 px at 320, 390, 820 and 1366 px; the label is at least 44 px high under touch emulation (`pointer: coarse`) and the button is hidden with the script; no sideways scrolling at the four sizes (document width equals the viewport width); with the confirmation at 1366 × 768 the order quantity ends at 423 px and the warning at 530 px of 768 (FR-25); the accessibility tree gives one `switch` with the name «Uvanlige uker tas med.», the description «Slå av for å holde dem utenfor. Endringen gjelder alle produkter i bedriften.» and its checked state; the focus ring is `3px solid` blue; a mouse click gives «Grunnprognose: 41,0 → 21,3» and Space «21,3 → 41,0»; with scripts disabled the button «Lagre» is visible and sends both changes. Contrast: track off 3.75:1 and on 6.60:1 against white, the white knob 3.75:1 on gray, the scope text 6.97:1 (all above the 3:1 and 4.5:1 that apply). The first measurement found a defect that no test had: the global `label` rule made the whole text bold and `switch-scope` was an id, not a class; fixed in the build and pinned by `test_the_switch_text_is_body_text_with_only_the_state_in_bold`.
- Review fix, its own commit after the build commit (Review Triage Log): `30f1c583dad2c6252d3b7fa493c398861db297b8` (the hooks of the script in the test of a product without sales weeks). After the review: 1855 passed, 1 skipped. One more commit came from the author's own check before the pull request, not from the review: `85994ef8f5ad4db36914a6b59c4962d50985befc` (the SM-3 test read the sales history with substrings against the whole page; it now reads the row «Solgt» week by week). The requirement and deviation check is in the QA log (`5d6a56b`).
- Manual checks by the user 2026-12-01 (Safari 18.6 on macOS 15.6.1 and a physical iPhone 13 with iOS 27.0.1): all passed (mouse, Tab and Space, 10012 unchanged, reload and Back, scripts off with the button, FR-25 at 1366 × 768 with the confirmation, the overview showing only the sentence, the iPhone), except test 7: at 820 × 820 in Safari's responsive mode the product overview could be pushed to the right, and not to the left. Investigation: headless Chrome shows no overflow at 320, 390, 820, 900 and 901 px; the overview's HTML is byte-identical between the baseline and the branch and the CSS of this story only adds rules for classes that the overview does not have, so the story did not cause it; a plain control page in Safari does not move, and the console after the movement gave `[820, 820, 820, 0]` (no overflow, `scrollX` 0). The explanation that fits is Safari's swipe-back gesture (the control page had no history to go back to, the Prognose pages do, and there is no forward history), but it is **not confirmed**. No code was changed, because no cause in the application was found; recorded in the QA log and `issues.md`.
- Merged 2026-12-01 as PR #68 (merge commit `aac9509790087ecb7a95bf29b161ff2f2c051824`) after the user's approval; CI on the pull request (run 46662102433, 1856 passed; the Windows setup also passed) and on `main` (run 46663272562, 1856 passed) is green. Commits on the branch: `8d76125` (build), `30f1c58` (review fix), `143844a` (spec, catalogue, README, status table, logs), `85994ef` (own check of a test), `5d6a56b` (requirement and deviation check) and `ee32a45` (this note).
- Source note: the examiner guidelines' PDF was read in full with PDFKit through a small Swift program, because `pdftoppm` and `pdftotext` are missing; the hash `a0069856…` matches the QA log.

## Spec Change Log

## Review Triage Log

BMAD Code Review run 2026-12-01 with three read-only subagents (Blind Hunter, Edge Case Hunter, Verification Gap), launched together on the diff of the build commit `8d76125edfc8a7fdc96c7cd3c77986f5734d525d` against the baseline (code and tests only; the spec went to the Edge Case Hunter alone as its claims file). The project tree (`src/`, `tests/`, `_bmad-output/`, `docs/`, `data/`, `reference/`) was checksummed before and after and was identical (`59d768b2d311c67c`). Rows: B = Blind Hunter (11 points), E = Edge Case Hunter (11 entries, three of them claims), V = Verification Gap (none: «No verification gaps found»).

| # | Layer | Finding | Verdict | Route and outcome |
|---|---|---|---|---|
| 1 | B1, E3 | Focus and scroll position are lost after every toggle: the page reloads and lands at the top, so a keyboard or screen-reader user must find the switch again | low (real; the reload with the confirmation at the top is what UX-DR25 and FR-21 prescribe) | deferred (`deferred-work.md`): Design Note 5 and the Never list keep announcements and VoiceOver out of this story; a fragment in `next` would hide the confirmation and `return_path` drops fragments (AD-10); the user's manual check (focus after the reload not verified) and Story 4.2's NFR-11 check decide, with WCAG 2.2 SC 2.4.3 and 3.2.2 |
| 2 | B2, E1, E11 (claim) | No guard against a second toggle before the first submit finishes, so two POSTs go out; the node test counts two submits for two toggles | false | each POST carries the state the box was in, the last one wins (explicit state, NFR-10), and Story 3.2 keeps the first «before», so the confirmation still names the whole change (`test_a_double_submit_before_the_page_is_read_still_confirms_the_whole_change`); the matrix says one toggle gives one submit, which the node test checks; a guard would let the box and the saved state disagree |
| 3 | E2 | A page restored by Back or from the back/forward cache can show a box that disagrees with its text | false | `autocomplete="off"` stops form restoration, and `app.js` reloads any page restored from the cache (`pageshow` with `persisted`, since Story 1.8); pages are `no-store`; Back and reload passed in Safari 18.6 by hand (QA log) |
| 4 | E4 | A page address with a query over 2000 characters makes `return_path` give the overview | low | rejected: `return_path` has had the limit since Story 3.1, no page of the app makes such an address, and the fix adds a branch for an address nobody reaches |
| 5 | B3, E5 | `return_path` accepts a product path that does not exist; the user could land on a 404 and the note stays | low | rejected: `next` is the page that shows the switch, so it exists; only a forged form differs, and Story 3.2's triage row 6 already has any later page drop the note unseen |
| 6 | E6 | A refused POST refreshes the path and age of an earlier unconfirmed note | low | rejected: a refused POST needs a forged request (the form always sends a state), and a valid POST does the same by design (Story 3.2, «the age counts from the last save») |
| 7 | B5, E7 | The «before» is read before the write with no lock, so a change from another tab between them gives a wrong old value | low | rejected, as Story 3.2's rows 10 and 11: one user per company and machine (README), and a lock on the settings row is more complexity than the risk |
| 8 | B4 | A refused request is silent and unlogged; «Ingen innstillinger er endret.» is indistinguishable from a repeat | low | rejected: the matrix row fixes this behaviour (the form always sends a state, so only a tampered request is refused), and a new message would be new copy outside the intent |
| 9 | E8 | The accessible name «Uvanlige uker tas med.» can contradict the switch's state between the toggle and the reload (or before «Lagre» without a script) | low | deferred with 1 (`deferred-work.md`): the wording is the epic's (UX-DR25) and announcements are Story 4.2's |
| 10 | E9 (claim) | The Code Map says the view «reuses settings_page's way of remembering», but `settings_page` remembers only after a valid save | low | rejected: the fix edits this build's spec; the matrix rows «same state sent again» and «missing or unknown value» need the note after a refused POST, and the Implementation Notes say so |
| 11 | E10 (claim) | The switch uses its own `save_unusual_weeks`, so a later change to `save_settings` would not reach it | low | rejected: the Code Map names `save_unusual_weeks`, validation and the return path are shared, and the first change that adds a second writer is Story 8.1 (the existing deferred entry on model validation) |
| 12 | B6 | The docstring of `unusual_switch.py` says the sentences were added to EXPERIENCE.md, but the diff has no such change | false | the catalogue row and the change-log row are written in this story's documentation commit (Tasks and Code Map), which comes after the review as in Story 3.2 |
| 13 | B7 | The test modules import helpers from each other (`test_core_flow` from `test_unusual_weeks_switch`, which imports from `test_app_shell` and `test_settings_confirmation`) | low | rejected: the practice is older than this story (`test_settings_confirmation` imports from `test_company_data`), and a shared helper module is a refactor of other stories' tests |
| 14 | B8 | The markup tests parse HTML with regular expressions | low | rejected: the same method as `confirmation_of` (Story 3.2) and the tests of Stories 2.10 to 3.1; the attribute order is the template's own |
| 15 | B9 | The script is tested with a fake DOM; nothing proves that a `hidden` button is invisible or that the `change` event fires on the invisible box in Safari | false | `[hidden] { display: none !important }` is pinned by `tests/test_app_shell.py` and the button was `display: none` in the real browser measurement; Safari 18.6 and iPhone 13 passed the toggle, Space and the hidden button by hand (QA log) |
| 16 | B10 | The core-flow test hard-codes the login password and leaves out a wrong-password login, the other company and the settings bar's full wording | false | the password is the seed's public test password in the README table (like every login test); the wrong password is `tests/test_login.py`, the other company `test_company_a_switches_only_its_own_setting`, and the bar's wording `test_every_product_of_the_company_follows_the_one_switch` |
| 17 | B11 (part 1) | No `prefers-reduced-motion` rule, so the knob jumps | false | the switch has no transition (DESIGN.md gives none), so there is no motion to reduce |
| 18 | B11 (part 2) | The `no_sales` variant is not checked for `data-switch-box` and `data-switch-save`, which the script needs | low | patch: `30f1c583dad2c6252d3b7fa493c398861db297b8` (tests only; both includes use one template, so the assertion pins the contract) |
| 19 | V | No verification gaps | none | no action |

Mapping of the reports to the rows: B1 to row 1, B2 to 2, B3 to 5, B4 to 8, B5 to 7, B6 to 12, B7 to 13, B8 to 14, B9 to 15, B10 to 16, B11 to 17 and 18; E1 to row 2, E2 to 3, E3 to 1, E4 to 4, E5 to 5, E6 to 6, E7 to 7, E8 to 9, E9 to 10, E10 to 11, E11 to 2.

## Design Notes

1. **Why an explicit value, not a toggle.** A toggle would flip on every repeated POST, so a double click, a reload of the POST or Back would undo the change (NFR-10). The form sends the state it wants, so a repeat is a no-op that Story 3.2 words as «Ingen innstillinger er endret.».
2. **Hidden field plus checkbox.** A browser sends nothing for an unchecked box. A hidden `unusual_weeks=excluded` before the box makes the last value win: `included` when checked, `excluded` when not. A request without the field is refused, so a blank POST never excludes the weeks.
3. **Wording of the excluded state** is not in the catalogue, which says the excluded state «mirrors» the included one. «Uvanlige uker holdes utenfor.» and «Slå på for å ta dem med.» use the vocabulary of Innstillinger («Tas med», «Holdes utenfor») and the confirmation clauses; they are added to EXPERIENCE.md.
4. **Always in the chart panel.** The setting is the company's, so a product without sales weeks still shows the switch below the text that replaces the chart. Hiding it there would remove a way to change a setting from the product screen.
5. **Not built here:** announcing the switch's new state or the confirmation by a live region. After the toggle the page reloads, and where VoiceOver lands is Story 4.2's check; the existing deferred entry covers the confirmation.

## Verification

**Commands:**
- `uv run pytest` -- expected: all pass (baseline 1806 passed, 1 skipped, the Docker test)
- `uv run ruff check . && uv run ruff format --check .` -- expected: clean
- `uv run python src/manage.py makemigrations --check --dry-run` -- expected: no changes

**Manual checks (one batch, Safari on Mac and iPhone 13; the user reports in chat):**
- The switch on 10025 (E8): off and on with the mouse, touch and Space, the confirmation text, the warning, «Prognoseutregning», 320, 390, 820 and 1366 px.
- Script off: the button «Lagre»; Back and reload after a switch; Story 3.2's open Safari checks (FR-25 at 1366 × 768 with the confirmation; the overview shows only the sentence); the iOS version.
