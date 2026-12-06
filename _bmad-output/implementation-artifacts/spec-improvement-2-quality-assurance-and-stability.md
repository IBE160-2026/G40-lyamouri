---
title: 'Improvement phase 2: forecast verification, stability and final functional checks'
type: 'chore'
created: '2026-12-06'
baseline_commit: '01827f628ff8aa481baf5980dc56e37e80051e23'
status: 'in-progress'
route: 'dispatch'
review_loop_iteration: 0
context: ['{project-root}/_bmad-output/implementation-artifacts/epic-2-context.md', '{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md']
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The review of 2026-12-05 found no calculation defect, but an examiner (criteria 2 and 3: working, stable, tested) can still meet: no independently hand-computed answer for alpha 0.1, alpha 0.9 and window 2; an independent control script that exists only in chat and the workbook log; NFR-8 stated as «not measured» in the status table while the QA log holds a 50-product server measurement; a query that stalls after connecting has no time limit; login fields without a length limit; a chart with no visible scroll hint; documentation links and epic status guarded by no test.

**Approach:** Verify first and change code only where a confirmed defect or a stated requirement justifies it. Four build groups (G1–G4), each by a fresh build subagent with its own build commit, one branch, one PR. Every finding is recorded as verified, confirmed defect, required fix or optional improvement; a rejected or deferred item keeps its reason.

## Boundaries & Constraints

**Always:**
- Baseline: main `01827f628ff8aa481baf5980dc56e37e80051e23`, clean; local `uv run pytest` 1954 passed, 1 skipped (compose test without `docker`), CI 1955; Ruff check and format clean (read 2026-12-06). Existing tests are never weakened; a changed expectation needs a stated reason.
- «The teacher's rules»: the two teacher feedback files contain no period length, no «first three periods» rule and no 2 × median threshold. They ask that the outlier rule and the scenarios be defined and that results match hand calculation (brief feedback lines 22 and 86; PRD feedback line 16). The rules checked are therefore PRD R-1 to R-17, FR-5 to FR-8, FR-16 and FR-24. The user has no further teacher source (decision 2026-12-06): the PRD is the requirement basis, and every document keeps the teacher's documented feedback and the rules defined in the PRD visibly apart.
- Expected values come from the workbook and from hand derivation shown in the workbook, never from running the core. The new control script imports nothing from `forecasting`; it is independent in code, not in interpretation of the PRD, and the docs say so.
- Never write to or reset the development database. A measurement database has its own name and the script refuses to run against the default name.
- Automated checks (pytest, server timings through the test client) are reported separately from checks in a real browser (Safari, by the user). No claim for Windows, other browsers or VoiceOver without evidence. No SM-2, clone, offline, restart check or submission tag in this phase. No reflection report.
- Full 40-character commit hashes in every permalink, PR text and log from the start; change-log rows only after the build commits exist; no `not committed yet`. Quoted heredocs only; no personal data, local path or secret in any file (NFR-4).
- BMAD: started skills `bmad-build` and `bmad-code-review`; review agents read-only, step 1 held, tree checksum before and after; one fix commit per root cause; deviations written down.

- Decisions of 2026-12-06 (user): (1) build `statement_timeout` of 30 seconds with regression tests and controlled error handling; (2) keep `CompanySettings` as a documented limitation, no migration now, plus a test that pins today's behavior; (3) build the chart scroll hint, shown only when the frame can actually scroll; (4) keep the accepted grid-contrast exception; (5) the Safari check concerns the temporary sideways movement in responsive mode (`issues.md` line 239, NFR-6), run on another website to find out whether Safari or the app causes it, and is not the NFR-8 measurement; (6) one spec, four build groups, separate build commits.

**Never:** Epic 5–8, FR-9, FR-36, seasonal adjustment, refactoring, redesign, new features, a login attempt limit (no requirement in the PRD; listed as accepted limitation), a change to R-12, R-10 or R-11, changes to `.github/workflows`, DESIGN.md tokens, history rewrite, deleting process evidence.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Stalled query | A query runs longer than the limit | Database cancels it; the request gives the existing 503 page | `QueryCanceled` is an `OperationalError`; a test with `pg_sleep` |
| Normal query | Product screen with 50 × 104 | Unchanged result and time | No new error |
| Long login input | Customer number over 20 characters or password over the limit | The same one login message, number kept, nobody logged in | No 500, no hashing of a huge value |
| Alpha 0.1, alpha 0.9, window 2 | Workbook rows with hand-derived values | Core and independent script give the workbook value | A mismatch is a finding, not a test edit |

</frozen-after-approval>

## Code Map

- `src/forecasting/forecast.py:179-249`, `weeks.py:48-76`, `rounding.py:22-42` -- R-3/R-4/R-6/R-8/R-9/R-10/R-11; audited against the PRD, no defect; do not change.
- `src/forecasting/overview.py:66-74` -- R-12 sort `(weeks_of_cover, number)`; matches PRD `:622-625`; product number sorts as text (`tests/test_overview.py:169-176`); no change.
- `reference/reference-examples.xlsx`, `reference/README.md`, `reference/answer_key_reader.py`, `tests/test_reference_spreadsheet.py`, `tests/test_reference_examples.py`, `tests/settings_variants.py` -- answer key; 52 cases; alpha 0.1, alpha 0.9 and window 2 are not pinned; the README claim «no expected value in the test code» is false for `tests/test_forecast.py:148-158` and `:205-216`. Edit the workbook only with openpyxl, append `checks` rows, add a `check_log` row.
- `src/prognose/env.py:25,161`, `tests/test_settings.py:307-345`, `src/web/middleware.py:15-62`, `tests/test_error_pages.py:142-166` -- connect timeout, 503 mapping.
- `src/web/forms.py:13-21`, `tests/test_login.py:150-196`, `src/web/models.py:26` (customer number max 20) -- login fields have no `max_length`.
- `src/web/models.py:~100`, `src/forecasting/settings.py`, `src/web/company_data.py:46-58` -- settings row; `check_settings` raises `ValueError`.
- `src/web/templates/web/_chart.html:10`, `src/web/static/web/app.js:28-48`, `app.css:1242-1255`, `tests/test_app_shell.py` (node test of `app.js`) -- chart frame and grid.
- `docs/statustabell.md:23-26`, `docs/qa-logg.md:1259-1290,3205,3326` -- NFR-8 records disagree; `README.md:354-355` limitations; `deferred-work.md` phase 1 section; `sprint-plan.md` Windows PC line; `tests/test_readme.py:171` link helper.

## Tasks & Acceptance

**Execution:** each group is dispatched alone, leaves changes uncommitted, runs `uv run pytest`, `uv run ruff check`, `uv run ruff format --check`, never pushes; the main session verifies the diff and commits.
- [ ] G1 `reference/independent_check.py`, `tests/test_independent_check.py`, `reference/reference-examples.xlsx`, `reference/README.md`, `tests/test_reference_spreadsheet.py` -- stdlib oracle for R-3/R-4/R-6/R-9/R-10/R-11; seeded differential test of at least 2000 series against the core, with alpha 0.1, 0.5, 0.9 and windows 2, 3, 12; every workbook case through the oracle; three or more new hand-derived workbook cases (alpha 0.1, alpha 0.9, window 2) with visible `checks` formulas and a `check_log` row that does not claim an Excel result before the user opens the file; correct the README claim and state the script's independence limit.
- [ ] G2 `src/prognose/env.py`, `src/web/forms.py`, `tests/test_settings.py`, `tests/test_login.py`, `tests/test_error_pages.py`, `tests/test_company_data.py` -- `statement_timeout` of 30 000 ms in the connection options with a test of the option and a `pg_sleep` test that gives the 503 page and a working next request (existing assertions are extended, not loosened); login `max_length` (number 20, password 1024; one message, number kept); a test that pins today's behavior for an out-of-range settings row (decision 2: no migration).
- [ ] G3 `src/web/static/web/app.js`, `src/web/templates/web/_chart.html`, `src/web/static/web/app.css`, `tests/test_app_shell.py` (node test), `EXPERIENCE.md` Message Catalogue row -- the sentence «Rull sidelengs for å se eldre uker.» appears only when the frame overflows (shown by the script, hidden otherwise and without a script), is tied to the frame with `aria-describedby`, and the grid stays as it is (decision 4); the Message Catalogue row and the `EXPERIENCE.md` change-log row follow in the final commit with full hashes.
- [ ] G4 `data/measure_nfr8.py`, `tests/test_links_and_status.py`, `docs/statustabell.md`, `README.md`, `sprint-plan.md` -- script that builds 50 × 104 in a separately named database and reports test-client medians for the overview, the product screen and a settings save plus reload; tests that resolve links and anchors of `docs/README.md`, `docs/bmad-gjennomforing.md`, `.logs/mounia-03/issues.md` and that every `done` epic has only `done` stories; reconcile the NFR-8 row with the 2.8 record; fix the sprint-plan Windows line.

**Acceptance Criteria:**
- Given alpha 0.1, alpha 0.9 and window 2 cases in the workbook, when the core and the oracle run, then both equal the hand-derived value and 2000+ random series show 0 differences.
- Given the final branch, when `uv run pytest`, Ruff check and format check run, then each exits 0, the counts are recorded, and CI is green on the PR and after merge.
- Given a login with a customer number over 20 characters or a password over 1024, when posted, then the one login message shows and no session starts.
- Given a query that exceeds 30 seconds, when it runs, then the 503 page shows and the next request works.
- Given NFR-8, when read in the status table, QA log and README, then they agree, name server and browser measurements separately, and say what is not measured.
- Given the manual round, when finished, then it is one list for Safari on the Mac: the sideways-movement control (the app against another website, same responsive size, same gesture, with and without history; `issues.md` line 239), the NFR-8 timing of 50 products, the scroll hint in a frame that scrolls and one that does not, and the Excel summary of the changed workbook; passed checks are cited, not repeated, and nothing is claimed for Windows, other browsers or VoiceOver.
- Given the chart scroll hint, when the frame overflows, then the sentence shows and is linked to the frame; when it does not overflow, or the script is off, then no sentence shows.
- Given the documents, when read, then the teacher's documented feedback and the PRD rules are named separately.

## Implementation Notes

## Spec Change Log

## Review Triage Log

## Design Notes

**Verified in the investigation (2026-12-06, read-only agents, file:line in the Code Map):** R-3, R-4, R-6, R-9, R-10 (strict > 2 × median, baseline 0 not flagged, fewer than 3 baseline weeks not checked), R-11 and R-12 match the PRD; no confirmed calculation defect. The earlier ad hoc check (20,000 series, 0 differences) is not reproducible from the repository. The NFR-8 evidence: 50 × 104 server timings of 26–48 ms and a Safari figure of 123 ms reported by the user (`qa-logg.md:1259-1290`); the 4.4 table says 50 products and browser time are not measured. `reference/README.md:134` says the oracle script is not committed.

**Choices already made by the main session:** the oracle and its differential test are committed (reproducibility); product numbers keep sorting as text, because the PRD does not say and all seed numbers have equal length; no login attempt limit; the permalink check is not repeated.

## Verification

**Commands:**
- `uv run pytest` -- expected: exit 0, only `passed` (1 skipped without `docker`)
- `uv run ruff check` and `uv run ruff format --check` -- expected: exit 0
- `git ls-files -z -co --exclude-standard | xargs -0 shasum -a 256 | shasum -a 256` -- expected: identical before and after each review
- `git diff --stat 01827f628ff8aa481baf5980dc56e37e80051e23..HEAD` -- expected: only the files named in the groups

**Manual checks (if no CLI):**
- One Safari round by the user, after the last build commit: sideways-movement control against another website, NFR-8 timing, scroll hint, workbook summary in Excel.
