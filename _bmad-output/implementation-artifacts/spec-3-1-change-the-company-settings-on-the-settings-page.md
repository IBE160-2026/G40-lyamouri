---
title: 'Story 3.1: Change the company settings on the settings page'
type: 'feature'
created: '2026-11-30'
baseline_commit: '7a5da87cb2d753a963b77ec1bf6860aa79af7e05'
status: 'done'
route: 'dispatch'
review_loop_iteration: 0
context: ['{project-root}/_bmad-output/implementation-artifacts/epic-3-context.md']
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The settings bar shows the settings in use, but nothing lets the purchasing manager change them. The brief's core flow (change method, margin or unusual weeks and see the forecast change, FR-20 to FR-22, SM-3) is not possible yet.

**Approach:** Add the page `/innstillinger/` with one form for the six FR-20 settings, validated from the ranges in `forecasting/settings.py` (AD-9), saved per company through `web/queries.py` (AD-7) with Post/Redirect/Get (AD-10), and opened by the button «Endre innstillinger» in the settings bar. `app.js` only enables the field the chosen method uses before saving (AD-11, D-4). Nothing in `forecasting/` is calculated or changed.

## Boundaries & Constraints

**Always:**
- Sources checked 2026-11-30: epics.md Story 3.1 and Epic 3, UX-DR7, UX-DR11, UX-DR15, UX-DR38, UX-DR40, EXPERIENCE.md (Innstillinger, Message Catalogue), PRD FR-20, FR-21, FR-22, NFR-10, AD-7, AD-9, AD-10, AD-11, D-4, the teacher's feedback on the brief (core flow «juster metode, margin og avvik → se at prognosen endres») and on the PRD (4.4: consequences, not adjectives), and the original examiner guidelines (read in full 2026-11-30; criteria 2, 3, 4 and 6). The guidelines' PDF is local only and is not versioned.
- The page starts with «Endringen gjelder alle produkter i bedriften.» and has one field per setting with a visible label and the saved value (company defaults from `forecasting/settings.py` when the company has no row). Sesongjustering is not shown (Epic 5).
- Number fields are text fields with `inputmode="decimal"`, so a decimal comma is accepted (NFR-10). Parsing: surrounding spaces ignored, one optional sign, ASCII digits, one `,` or `.`. A value whose extra decimals are all zero counts as that number. Refusals use the Message Catalogue texts; the three texts the catalogue lacks (a decimal in a whole-number setting, a second decimal in the smoothing factor, an unknown choice) are written here and added to EXPERIENCE.md with a change-log row.
- A field that is disabled for the saved method, and any field the POST does not send, keeps its saved value. All sent fields are validated; if any is refused, nothing is saved, every refusal shows above its own field (`role="alert"`, `aria-describedby`), and the form is shown again with what was typed.
- After a save the answer is a redirect to the page the user came from, only if it is a path in the app (`/produkter/` or a product page, with its query); anything else gives `/produkter/`. «Avbryt» goes to the same place without a change.
- Submitting twice, reloading or going back gives the same result without an error (NFR-10). Company A's page and POST read and write only A's row (AD-7).
- Touch screens: every field, radio button and button is at least 44 × 44 px, number fields use 16 px text, and nothing scrolls sideways from 320 px (NFR-6, UX-DR7).

**Never:**
- No confirmation message and no old → new values (Story 3.2), no unusual-weeks switch below the chart (Story 3.3), no seasonal adjustment, no per-product settings, no `forecasting/` calculation or model change, no migration, no dependency, no fetch or XHR (AD-10), no value copied from the reference spreadsheet into code.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Open the page | Logged in, saved method moving average | The six fields with saved values; «Vindu» enabled; «Glattingsfaktor» disabled with «Ikke i bruk med glidende gjennomsnitt.» and its saved value | A logged-out request goes to the login |
| Save valid values | `safety_margin` «50», `scenario_percentage` «20,0» | Saved as 50 and 20; redirect to `next`; the settings bar shows them | N/A |
| Decimal comma or point | smoothing factor «0,3», «0.3», «0,30» | All saved as 0,3 | N/A |
| Method and its setting together | `method` exponential smoothing, `smoothing_factor` «0,5»; `window` not sent | Both saved, the window keeps its value | N/A |
| Out of range | safety margin «101», «-1»; window «1», «13»; factor «0,0», «1,0»; scenario «51» | Nothing saved; «[Label] må være mellom [a] og [b] …. Den forrige verdien er beholdt.» above that field | The ends of each range are accepted |
| Not a number | empty, «abc», «1e2», «1,2,3», a NUL, a very long text | Nothing saved; «Skriv et tall, for eksempel 10 eller 0,3. Den forrige verdien er beholdt.» | N/A |
| Too many decimals | window «3,5», percentage «10,5», factor «0,35» | Nothing saved; a Norwegian message naming the allowed form | «3,0» and «0,30» are accepted |
| Unknown choice | `method` «x», or no method sent | Nothing saved; a message above the method | N/A |
| Where to go | `next` is `/produkter/10012/`, `https://x.example/`, `//x.example`, `/\x.example`, `/innstillinger/`, an unknown path, or missing | The first is followed; every other gives `/produkter/` | N/A |
| Other company | A posts; B has other settings | Only A's row changes; the page never shows B's values | N/A |

</frozen-after-approval>

## Code Map

- `src/forecasting/settings.py` -- the ranges and defaults (AD-9); read, not changed. `src/web/models.py` `CompanySettings` -- the row; unchanged.
- `src/web/queries.py` -- add `save_settings(company, method, unusual_weeks_included, **numbers)` (update or create the row, a number that is None keeps its value, never touching `seasonal_adjustment`); the only place that writes company data (AD-7).
- `src/web/forms.py` -- add `SettingsForm`: parsing, ranges from `forecasting.settings`, absent fields kept, messages from `explanation/`.
- `src/explanation/settings_form.py` (new) -- labels, units, the page text, the three refusals from the catalogue and the new ones, the not-in-use texts; numbers through `forecasting/display.py` (AD-3, AD-4). Imports only `forecasting/` and the standard library.
- `src/web/views.py`, `src/prognose/urls.py` -- the view `settings_page` at `/innstillinger/` (name `settings`), the `next` check, `header_context(..., "settings", ...)`.
- `src/web/templates/web/settings.html` (new), `_settings_bar.html` -- the page and the button «Endre innstillinger» beside the values (a link with `?fra=<current path>`).
- `src/web/static/web/app.css`, `app.js` -- the form, the secondary button, the 44 px rules; the method toggle.
- Tests: `tests/test_settings_page.py` (new; also the two-account check of `/innstillinger/` and the node test of the script), `tests/test_settings_form.py` (new, the parser), `tests/test_settings_bar.py` (the button), `tests/test_week_screen.py` (the settings hooks are not on the other pages), `tests/test_app_shell.py` (the touch rule). `tests/test_isolation.py` is not changed: its list shows product data that this page does not show.
- Documents: EXPERIENCE.md (three catalogue rows, change log), `epic-3-context.md`, status table, QA log, AI steering log, work log, README, `sprint-status.yaml`, `.logs/mounia-03/`.

## Tasks & Acceptance

**Execution:**
- [x] `src/explanation/settings_form.py` -- the wording -- AD-4, UX-DR40
- [x] `src/web/forms.py`, `src/web/queries.py` -- parsing, validation, saving -- AD-7, AD-9
- [x] `src/web/views.py`, `urls.py`, templates, CSS, `app.js` -- the page, the button, the toggle -- UX-DR7, UX-DR11, UX-DR15
- [x] tests for every row of the matrix, the two-account check of `/innstillinger/`, the script (node), the touch rules
- [x] documents, README, sprint status

**Acceptance Criteria:**
- Given any page after login, when «Endre innstillinger» is chosen, then `/innstillinger/` opens as a page of its own with the scope note first.
- Given saved settings, when the user logs out and in again, then the settings are unchanged (FR-22, SM-5).
- Given the epics.md Story 3.1 criteria, when the tests run, then each has a test that names FR-20, FR-22, NFR-10, AD-7 or AD-9.

## Implementation Notes

- Built inline from the spec on branch `story/3-1-change-the-company-settings-on-the-settings-page` (baseline `7a5da87`). New: `explanation/settings_form.py`, `settings.html`, `test_settings_form.py`, `test_settings_page.py`, `epic-3-context.md`. Changed: `forms.py`, `queries.py`, `views.py`, `company_data.py` (`load_header_data`, so the page needs no product calculation), `urls.py`, `_settings_bar.html`, `app.css`, `app.js`, three test files, EXPERIENCE.md (three catalogue rows, change log), the status table, the README (section «Endre innstillinger»).
- Parsing avoids `to_integral_value` and `quantize`, which the guard test `test_no_formatting_outside_the_core` forbids outside `rounding.py`; whole numbers are checked with `% 1` and `int()`.
- The button is left out on Innstillinger itself (decided here, in the change log of EXPERIENCE.md). The baseline was 1514 passing tests; after the build 1659; after the review fixes 1701.
- Manual checks by the user 2026-11-30: Safari 18.6 on macOS 15.6.1 (24G90) and Safari on an iPhone 13 with iOS 27.0.1: mobile view, keyboard navigation and saving passed; the hand check of the script passed (the smoothing factor enabled and the window disabled before saving, and exponential smoothing with factor 0,5 saved with one press). Recorded in `docs/qa-logg.md`.
- Merged 2026-11-30 as PR #61 (merge commit `b791125`) after the user's approval; CI on `main` (run 46487886986) passed. Commits: `f4d057a` (code, tests and every review fix), `fc5d56f` (spec, catalogue, README, status table), `e14919f` and `74dedfd` (logs).
- Layout measured in headless Chrome 120 (old headless) on pages rendered with Django's test client from a separate database `prognose_s31` (the normal database was not touched): the form, the refused form, the form under exponential smoothing and the overview at 1366 × 768, 820 × 1180, 390 × 844 and 320 × 640: no sideways scrolling and no element beyond the width. After the review fix the refused form with `autofocus` could not be measured in the old headless mode (no result, also on reruns); the same page without the attribute measured clean at 390 and 320, so this is a limit of the measuring tool, not of the layout.

## Spec Change Log

## Review Triage Log

BMAD Code Review run 2026-11-30 with three read-only subagents (Blind Hunter, Edge Case Hunter, Verification Gap), launched together; the project tree was checksummed before and after and was identical. The Verification Gap agent was given a path with one wrong character and found the file by itself.

| # | Layer | Finding | Verdict | Route and outcome |
|---|---|---|---|---|
| 1 | Blind, Edge | A number of 29 to 32 characters raises `decimal.InvalidOperation` in `% 1` (28-digit context) and gives a 500; the same limit lets a smoothing factor with a far digit pass as 0,3 | high (reproduced) | patch: `MAX_NUMBER_LENGTH` 12; tests for lengths 13, 28, 29, 32 and 200 and the far-digit factor |
| 2 | Edge | `urlsplit("http://[")` raises `ValueError` in `return_path`, so `fra` or `next` gives a 500 | high (reproduced) | patch: `try/except ValueError`; tests for GET and POST |
| 3 | Blind, Edge | A value left in the field of the other method is validated, and its error stands above a disabled field that shows the saved value, so a no-script user cannot fix it | medium | patch: a field the selected method does not use is ignored, the saved value stays; test, mutation-checked |
| 4 | Edge | `return_path` keeps a fragment and the raw string | low | patch: only path and query are kept (`#top` dropped); test |
| 5 | Edge | A restored form (back button, Firefox) can leave the checked choice and the disabled fields out of step | medium | patch: `pageshow` also applies the method; node test for a restore |
| 6 | Edge | The script throws if `data-describedby` or the input is missing | low | patch: guard and default; the page test (row 10) fixes the contract |
| 7 | Blind | No focus or summary after a refusal | low–medium | patch: the first refused number field gets `autofocus`; test. A summary and focus for the radio groups are not built (see row 17) |
| 8 | Verification | `data-describedby`, the note inside its wrapper and the hooks are checked only against a fake page | medium | patch: page test of the block of each method field |
| 9 | Verification | The header and the bar on `/innstillinger/` are not read by any test (GET, refused POST, no sales week) | medium | patch: two tests |
| 10 | Verification | The button's `fra` is tested only without a query | medium | patch: test with `?sok=hammer` and the round trip; mutation-checked (`request.path`) |
| 11 | Blind | The test docstring says «the menu item's name», but the page has no menu item | low | patch: docstring corrected |
| 12 | Edge | The Code Map names `save_settings(company, values)` and a change of `test_isolation.py` that the build did not make | low | patch of the Code Map (agent-owned); the isolation list shows product data this page does not show, so the two-account check is in `test_settings_page.py` |
| 13 | Edge | «Any field the POST does not send keeps its saved value» against a missing method being refused | low | false: the matrix row names the method and the unusual weeks as refused when missing; the sentence is about the number fields. A fix would edit the frozen spec |
| 14 | Edge | `return_path` accepts a product number that the company does not have, and the redirect gives a 404 | low | rejected: only a hand-made `next` reaches it, the 404 page is the same as for an unknown address (AD-7), and a check needs a query |
| 15 | Edge | Saved smoothing factor with more precision, or a method outside the options | low | false: the column has one decimal (`max_digits=2`) and the method has choices; the form cannot show anything else |
| 16 | Blind | The scope sentence stands twice (the bar and the page) | low | false: UX-DR15 and UX-DR11 each require it |
| 17 | Blind | No announcement when a field is enabled or disabled; `aria-invalid` is not cleared on a method change; no error summary | low–medium | deferred (`deferred-work.md`): needs a live region and a summary, and the user's VoiceOver check decides whether it is needed |
| 18 | Blind | Nothing confirms a save | medium | rejected as out of scope by intent: Story 3.2 builds the confirmation with the old and the new value |
| 19 | Blind | A no-script method change takes two saves and the page does not say so | low | rejected: decided in D-4 and documented in the README |
| 20 | Blind | `settings_form_context` repeats the choice rules of the form; `save_settings` has no transaction or model validator; the «Skriv et tall» example «0,3» does not suit the window | low | rejected: the catalogue text is verbatim (UX-DR40), `update_or_create` is one statement, and no other writer exists yet (AD-9) |

## Design Notes

Open choices decided here, not by the user (they would see them in the result; change them if they do not fit): (1) the form is shown again with what was typed, not the saved values, so a correction is easy, while the saved settings and the settings bar stay as they were; (2) the disabled state follows the method that is selected, so after a refusal a no-script user who chose the other method sees the field that method uses enabled; (3) number fields are text fields, because a browser's number field refuses a decimal comma in some locales; (4) the query name for the way back is `fra`; (5) after the code review, a value left in the field of the method that is not selected is ignored, not refused (the saved value stays), and «any field the POST does not send keeps its saved value» means the four number fields: a missing method or unusual-weeks choice is refused, as the matrix says.

## Verification

**Commands:**
- `uv run pytest` -- expected: all pass, none skipped except the Docker test
- `uv run ruff check` and `uv run ruff format --check` -- expected: clean
- `uv run python src/manage.py makemigrations --check --dry-run` -- expected: no changes

**Manual checks (if no CLI):**
- `/innstillinger/` at 320, 390 × 844, 820 × 1180 and 1366 px in headless Chrome: no sideways scroll, targets ≥ 44 px on touch; Safari and iPhone 13 by the user.
