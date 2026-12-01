---
title: 'Story 4.2: Check the confidence label with real readers and review the finished design'
type: 'feature'
created: '2026-12-01'
baseline_commit: 'e2e46b87d3bac6101b5fbe6ca9108923edfdacb9'
status: 'in-progress'
route: 'dispatch'
review_loop_iteration: 0
context: ['{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md']
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The Must build has never been checked as a whole against the approved design and the accessibility floor. SM-10 (two outside readers explain «lav») is not run. The Impeccable finish review, the manual checklist for NFR-6, NFR-7, NFR-11 and every UX-DR45 state, and nine deferred points (VoiceOver on the confirmation and the switch, focus after the switch's reload, silent enable/disable of fields on Innstillinger, `list-style: none` lists, the misleading «Last siden på nytt» text, the optional match count) are routed here, with no screen reader or finish review run so far.

**Approach:** Build the standards-based accessibility fixes and the two approved text changes, add automated accessibility and state-coverage tests, measure the screens in headless Chrome at the UX-DR7 test sizes, run the finish review (read-only) and fix every material finding. Then one manual round (Safari, iPhone 13, VoiceOver, keyboard) and, on 3 and 4 December 2026, SM-10 with two outside readers. The story is `done` and merged only after SM-10 has passed.

## Boundaries & Constraints

**Always:**
- Sources read 2026-12-01: epics.md Story 4.2, Epic 4 and the rules for every story; `epic-4-context.md`; PRD (SM-10, R-16, FR-19, FR-25, NFR-4, NFR-6, NFR-7, NFR-11); EXPERIENCE.md (State Patterns, Accessibility Floor, Responsive, Message Catalogue, Flow 3); UX-DR7, UX-DR25, UX-DR37, UX-DR38, UX-DR45; `issues.md`; `deferred-work.md`; QA log; sprint plan; the examiner guideline PDF (read in full, 7 pages). **Not available:** the overall guideline («den overordnede sensorveiledningen») and the guideline for part 2 (the reflection report, 30 % of the grade) are not in the repository and were not read; the teacher's feedback exists only as the files in the repository.
- Accessibility fixes, each tested: (a) after a saved settings change, `app.js` gives the `role="status"` confirmation `tabindex="-1"` and moves focus to it, so it is read and focus is not on `<body>` (WCAG 2.2 SC 2.4.3, 4.1.3); it works the same after the switch's reload; without the script nothing moves. (b) The switch keeps `role="switch"` and the checkbox; its accessible name becomes the static label «Uvanlige uker» (new text in `explanation/unusual_switch.py`, contained in the visible text, SC 2.5.3), and the state sentence, the action and the scope stay as its description, so the name cannot contradict the checked state. (c) On Innstillinger a `role="status"` region that is empty on load is filled by `app.js` when the method changes, with the label and the existing note or hint of the two fields that switch; no Norwegian text is added to the script. (d) `role="list"` on the five `list-style: none` lists (`.confirmation ul`, `.path`, `.key`, `.warnings`, `.legend`).
- Two text changes, approved in principle by the user on 2026-12-01 and fixed here: **Expired form** reads «Skjemaet er utløpt. Gå til produktoversikten og prøv igjen.» and the page shows the link «Til produktoversikten» (a reload after a POST sends the old form again); **match count**: while the search field holds text and at least one product matches, the existing `role="status"` region says «[3] produkter passer søket.» or «1 produkt passer søket.», rendered by the server for `?sok=` and by `app.js` from a template the server renders (the script holds no Norwegian text); no match keeps «Ingen produkter passer søket.»; an empty search leaves the region empty. Message Catalogue rows and a UX change log row (with the build commit hash) are added, and `epics.md` gets the same wording in its Story 1.4 criterion with a change log row.
- Tests: every new test names its FR-n/NFR-n/UX-DR-n; `tests/test_accessibility.py` (stdlib HTML parsing, both test companies) checks on every page kind: `lang="nb"`, one `h1`, a title, a label for every field, existing targets of every `aria-labelledby`/`aria-describedby`, unique ids, names on links and buttons, no positive `tabindex`, the skip link first on the overview and the product screen, status/alert roles, the lists' roles, the switch's name and description, the chart's text alternative. A UX-DR45 coverage table maps each state to its existing test (named in Implementation Notes); a test is added only for a state that has none; Should states not built are listed as not built. No assertion of a short string against a whole page (read pages through `tests/page_text.py`), no clock, no random input.
- Measurement (headless Chrome over the DevTools protocol, outside the repository, a separate database `prognose_s42` that is dropped afterwards, never the working database): at 320 (width), 360 × 800, 390 × 844, 820 × 1180, 1180 × 820 and 1366 × 768, on the login page, the overview, products 10040 (lav), 10012, 10025 (E8), Innstillinger (also refused) and a not-found address: no horizontal page scrolling and nothing cut off; one-column order below 901 px; touch targets of at least 44 × 44 px and field text of at least 16 px under touch emulation; chart labels of at least 12 and 13 px; FR-25 at 1366 × 768; computed contrast of every text and graphic pair against the WCAG 2.2 AA limits; the accessibility tree names of the switch, the confirmation and the chart; the keyboard order and the place of focus after a saved change. Raw numbers go into Implementation Notes; they are not committed as a script.
- Finish review: read-only `impeccable-finish-reviewer` agent, given the captures (outside the repository, in the scratchpad, named in its brief), `docs/DESIGN.md` read through its real path, EXPERIENCE.md, and the deferred design points (chart baseline 2,35:1, grid and «Siste 12 uker» 1,36:1, two neighbouring unusual-week triangles that overlap by 8 px at 12 px spacing). Checks of the comp-led build (state file, diff report) that do not apply are reported as not applicable. Each material finding is fixed in this story (one commit per root cause) or recorded in the QA log with its reason. No Impeccable command writes `DESIGN.md` through the link; any change of DESIGN.md or EXPERIENCE.md needs the user's approval and a change log row.
- Build by a subagent (BMAD step 3), build commit first, then one commit per review fix; the main session commits after reading the diff. No push before the user approves.
- SM-10 protocol (prepared in the QA log, run by the user): product 10040 «Snøskuffe aluminium» in Testbedrift A, two people outside the group who have not read the README or the reason; each is shown the product screen and asked in neutral words why the label is «lav»; passes when both name the deciding condition (R-16: no forecast, fewer than 3 valid weeks); recorded with date and result and without names (NFR-4). A failure revises the reason texts (Message Catalogue row, UX change log row, `explanation/`), and the check is repeated.
- The manual checklist (one round, user): Safari 18.6 on macOS 15.6.1 (versions unchanged since 2026-12-01), the real iPhone 13 (iOS 27.0.1) over the local network, VoiceOver, keyboard only; it covers NFR-6 at the test sizes, NFR-7, NFR-11, every UX-DR45 state, and the nine points above. The QA log records date, OS, browser, size, real device or responsive view, and result apart; a defect is fixed or recorded. Nothing is listed as tested that was not.
- Records: QA log, work log, AI steering log, session log, README (tested screens), status table, `issues.md`, `deferred-work.md`, sprint status, change logs of EXPERIENCE.md and `epics.md`. The 30 % part of the grade is the reflection report of part 2; the guideline for it is missing, so the QA log records the requirement as unverified and `issues.md` gets an open point; Story 4.2 does not build it.
- BMAD deviation from Story 4.1 resolved: `bmad-code-review` has no `workflow.md` by design (its `SKILL.md` holds the workflow and loads `steps/`); only `bmad-build` and `bmad-build-auto` are rendered by `render_skill.py`. The 4.1 HALT came from running the renderer on it by hand. The review of this story runs through the Skill tool, with its layers as read-only subagents.

**Never:**
- No change to the forecasting core, the models, the migrations, the dependencies or the workflows. No change of DESIGN.md. No error summary for the radio groups on Innstillinger (a browser never sends a refused radio value; recorded as not built, with the reason). No second Message Catalogue change beyond the two above, and no change of the Strøsand example in EXPERIENCE.md and `epics.md` (the user did not take it into this story; the point stays open). No committed browser script or Chrome dependency. No result of a manual test, SM-10 or VoiceOver is written before the user reports it.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Settings saved (script on) | Any save, or the switch toggled | Page loads with the confirmation focused; it is read; Tab goes on from it | Without script: confirmation present, nothing moves |
| Reload after the save | Reload or Back | No confirmation (shown once), no focus move | Same result, no error (NFR-10) |
| Switch name | Included or excluded | Name «Uvanlige uker», checked state native, description holds the state sentence | Test fails if the name equals the state sentence |
| Method changes | Radio choice on Innstillinger | Status region names the field now used and the one not used | Empty on load; without script nothing |
| Search with matches | «ski» with 3 or 1 matches | «3 produkter passer søket.» / «1 produkt passer søket.» in the region | Same text from the server for `?sok=` |
| Search without match, empty search | «zzz»; empty field | No-match sentence and link; empty region | Whitespace counts as empty |
| Expired form | Failed CSRF check | 403 page with the new sentence and the link | Link leads to login when logged out |
| Narrow screens | 320 to 900 px | No sideways page scroll, product area first | Defect fixed or recorded |
| SM-10 | Reader shown 10040 | Names the condition | Texts revised, check repeated |

</frozen-after-approval>

## Code Map

- `src/web/static/web/app.js` -- focus to the confirmation; status region for method change; match-count template; the search filter
- `src/web/templates/web/_confirmation.html`, `_unusual_switch.html`, `settings.html`, `_product_list.html`, `_no_match.html`, `_week.html`, `_chart.html`, `product.html`, `products.html`, `src/web/templates/403_csrf.html` -- roles, name, description, status regions, link
- `src/explanation/unusual_switch.py`, `settings_form.py`, `product_list.py`, `week.py` -- texts (AD-4); `src/web/views.py` (`no_match`, `search_texts`) and `src/web/search.py` -- match count
- `src/web/static/web/app.css` -- focus style of the confirmation; list rules; findings of the finish review
- `tests/page_text.py`, `tests/test_unusual_weeks_switch.py`, `test_settings_confirmation.py`, `test_settings_page.py`, `test_product_list.py`, `test_error_pages.py`, `test_app_shell.py` (runs `app.js` in `node`) -- patterns to follow and tests to extend
- EXPERIENCE.md Message Catalogue (rows «Expired form», «No search match») and change log; `epics.md` Story 1.4 line 886 and change log
- Do not edit: `docs/DESIGN.md`, `src/forecasting/`, workflows, `docs/qa-logg.md` and the other records (the main session writes them)

## Tasks & Acceptance

**Execution:**
- [ ] `src/web/` templates, `app.js`, `app.css`, `src/explanation/` -- fixes (a) to (d), the two text changes -- NFR-11, UX-DR25, UX-DR37, UX-DR19, NFR-10
- [ ] `tests/test_accessibility.py` and extensions of the tests named above -- the I/O matrix and the page checks -- NFR-11, UX-DR45
- [ ] UX-DR45 coverage table in Implementation Notes -- each of the 22 states to a test, or a new test, or «not built (Should)» -- UX-DR45
- [ ] Measurement in headless Chrome at the test sizes, raw numbers in Implementation Notes -- NFR-6, NFR-7, NFR-11, UX-DR7
- [ ] Finish review, then one commit per material finding -- UX-DR7, DR-9
- [ ] EXPERIENCE.md and `epics.md` rows for the two texts (user-approved wording above) -- DR-5
- [ ] Records, SM-10 protocol and checklist in the QA log -- DR-9, NFR-4

**Acceptance Criteria:**
- Given a settings change or the switch, when the page opens with the confirmation, then it has focus and a screen reader reads it, and the switch's name is the static label.
- Given the Must build at the test sizes, when it is measured, then no page scrolls sideways or cuts text, touch targets and field text meet UX-DR7, and each defect is fixed or recorded.
- Given the finish review, when it returns, then every material finding is fixed or recorded with its reason, and DESIGN.md is unchanged.
- Given the manual round and SM-10, when the user reports, then the QA log holds each result apart for real device and responsive view, and the story is `done` only after both readers named the condition.

## Implementation Notes

Planning notes for the build (2026-12-01, main session; the dispatch stays bare):

- **Scope of the build:** code, templates, CSS, texts, tests, EXPERIENCE.md and `epics.md` rows. Raw measurement numbers and the coverage table go under «Build measurements» below. Do not edit the records the main session writes. No commit, no push, no remote operation.
- **Environment:** macOS, zsh; `docker` is not on PATH: `export PATH="$HOME/.docker/bin:$PATH"`. The working database is the container `g40-lyamouri-db-1` on 127.0.0.1:15432: never `down -v`, `load_seed --reset` or any delete against it. For measurement create the database `prognose_s42` on the same server (`docker exec g40-lyamouri-db-1 psql -U prognose -d postgres -c "create database prognose_s42"`), point `DATABASE_URL` at it for `migrate`, `load_seed` and `runserver` on a free local port, and drop it when done. Chrome is `/Applications/Google Chrome.app`; node is on PATH. Temp files go in the scratchpad directory of this session, not in `/tmp` and not in the repository; read nothing outside the project.
- **Tests:** follow `tests/test_unusual_weeks_switch.py` and `tests/page_text.py`; expected values come from the answer key or from `explanation/`; run the new tests five times; at the end run `uv run pytest`, `uv run ruff check`, `uv run ruff format --check` and `uv run python src/manage.py makemigrations --check`.
- **Captures for the finish review:** save PNGs of the login page, the overview, 10040, 10012 and 10025 (with the switch) at 390 × 844, 820 × 1180 and 1366 × 768 in the scratchpad, and report their paths.

### Build measurements

## Spec Change Log

## Review Triage Log

## Design Notes

Why focus and not only a live region: a `role="status"` block that is already in the HTML when the page loads is often not announced, and after the switch's reload focus sits on `<body>`; focusing the confirmation fixes both with one pattern and costs one Shift+Tab to reach the header. Why a static switch name: with `role="switch"` the state is the checked state; a name that is the state sentence can contradict it between the toggle and the reload and in a browser without the script. The user checks both with VoiceOver in the manual round; a fix that fails there is revised, not dropped.

## Verification

**Commands:**
- `uv run pytest` -- expected: all pass, none skipped when `docker` is on PATH
- `uv run ruff check` and `uv run ruff format --check` -- expected: clean
- `uv run python src/manage.py makemigrations --check` -- expected: no changes

**Manual checks:**
- The round of Safari, iPhone 13 and VoiceOver (QA log), and SM-10 on 3 and 4 December 2026.
