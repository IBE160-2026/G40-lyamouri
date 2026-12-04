---
title: 'Story 4.4: Check the final commit before submission'
type: 'chore'
created: '2026-12-04'
baseline_commit: '4cbc618ca94057c00a2164e91b8766b6da25f1ad'
status: 'in-progress'
route: 'dispatch'
review_loop_iteration: 0
context: ['{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md']
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Story 4.4 («Check the final commit before submission», `epics.md`) has never run. The examiner checks out the last commit before the deadline, follows only the README, runs the tests, reads the history and the process documents (examiner guideline, part 1, steps 2 to 7). Nothing yet proves that the final commit does this, the status table has no status at submission, and 26 open points are routed to this story (`deferred-work.md`, `issues.md`).

**Approach:** Run every Story 4.4 criterion on the final commit, automate what a script can settle, collect the checks that need a person or a device in one manual round, fix only defects that break a mandatory requirement, and record each result as verified, partly met, unverified or deferred, with date, system, browser and commit (DR-9). Do not rewrite history, do not repeat completed tests without a reason, and keep both documented SM-10 readings and their original results.

## Boundaries & Constraints

**Always:**
- **Sources.** *Read in full this session:* `CLAUDE.md`, the memory index, Story 4.4 and the change log of `epics.md` (partly), `epic-4-context.md`, `deferred-work.md`, the open points of `issues.md`, the head, deviations and «Ikke verifisert» of `sporbarhet.md`, the examiner guideline part 1 (text extracted from the PDF with PDFKit on 2026-12-04), the teacher's feedback on the PRD (first 60 lines). *Read in part (grep or head):* `statustabell.md`, `qa-logg.md`, `arbeidslogg.md`, `ki-styringslogg.md`, `sprint-plan.md`, `sprint-status.yaml`, the PRD (FR-3, NFR-3, NFR-7, NFR-8, NFR-10, NFR-11, DR-9). *Not read this session:* Product Brief, the teacher's feedback on it, `DESIGN.md`, `EXPERIENCE.md`, the architecture spine, `PRODUCT.md`; the build reads the parts it needs and the QA log says which. *Not available:* the overall examiner guideline and the guideline for part 2 (the reflection report, 30 % of the grade); no requirement is invented for the report. *Not verified:* the deadline 8 December 2026 23:59 against Canvas (it comes from the user's message and the work log); the teacher's feedback on the PRD says 1 December.
- No history is rewritten. Old branches of earlier stories stay. The 13 commits without a story in the subject stay documented in `docs/sporbarhet.md`, and the check is repeated, not corrected.
- Both SM-10 assessments and their results (1 of 2 and 1 of 2 under the first reading, four of four under the teacher's original requirement) are kept. No completed manual test is repeated without a stated reason.
- The final-commit rule: the examiner checks out the last commit, so a check cannot sit in a later commit. The checks run on the last commit that changes code or README; the commits after it change only `docs/`, `.logs/` and `_bmad-output/`, and `git diff --stat` between the two proves it (recorded in the QA log). Any later code change makes a new final commit and the setup run repeats on it (`sprint-plan.md`, M6).
- A fix needs a requirement it breaks. Design changes (grid, triangles, scroll hint, wording) need the user's approval first.
- Privacy (NFR-4): no personal data, local path or secret in any file, log or export; the history scan reports counts and categories, never the values.
- Commits: the build commit comes before review fixes; each review fix has its own commit, grouped only for one documented root cause (the teacher's criterion). Push, PR, merge and branch cleanup each need separate approval. Permalinks use the full commit hash from the start.
- Language: code identifiers and this spec in English; the UI, README, logs and status table in Norwegian.

**Ask First:** a change to UI text, the design, the platform requirement, or a requirement; a push that touches `.github/workflows` (SSH, see memory).

**Never:** weaken security, read outside the project folder, state an unrun test as run, record a manual result the user did not report, delete the branches of earlier stories.

</frozen-after-approval>

## Requirements

DR-1, DR-2, DR-7, DR-8, DR-9, NFR-4, NFR-6, NFR-7, NFR-8, NFR-11, SM-2; D-2, D-3; UX-DR7. Also routed here: NFR-1, NFR-2, NFR-10, AD-12, FR-3, FR-20, DR-5, SM-8, AG-6, WCAG 2.2 SC 2.4.3, 4.1.3, 1.4.11.

## Acceptance Criteria

**AC-1 Final commit passes.** `uv run pytest`, `uv run ruff check` and `uv run ruff format --check` pass locally with exit status 0, and CI on the PR and on `main` is green, with the counts recorded (DR-2, DR-7). A PR is not offered for merge before CI is green.

**AC-2 Manual checklist (DR-9).** One list covers NFR-6, NFR-7, NFR-8, NFR-11 and SM-2 with the offline start. The QA log records each result with date, operating system, browser or device, version and result, and records real device and responsive view apart. Sizes: real iPhone 13 in Safari over the local network (AD-13); responsive view for 320 px, the iPad sizes and the Android sizes (UX-DR7). Results the user did not report stay «uverifisert».

**AC-3 Fresh clone, README only (SM-2, D-3).** On the last commit, a fresh clone follows only the README: a test company is logged in within 15 minutes, and Prognose starts again with the network switched off after installation. The setup time in the README matches the measurement. A person other than Claude is asked to follow the README (Windows x64 where D-3 allows it); if not done, the status table says that SM-2 is confirmed only by an AI agent.

**AC-4 History scan (NFR-4).** The whole history, all refs and tags, is scanned for secrets, personal data and local paths. The QA log records the method, the counts per category and the result, without values. Findings are reported to the user, not rewritten.

**AC-5 Docker Desktop terms.** The current terms are read from Docker's own pages, and the QA log records date, source and result.

**AC-6 Status table and README.** Every FR has its status at submission; every «delvis bygd», «endret» and «ikke bygd» has a reason; every Should item not built is listed in the table and in the README; every epic not built is marked. FR-3 is decided against its seven testable consequences (each verified by a named test or measurement, or left «delvis bygd» with the missing one named). The AI steering log has at least one case for each implemented epic (DR-5, D-2).

**AC-7 Follow-ups from Story 4.2 and 4.3.** Each is closed with evidence, listed as a limitation with a requirement reference, or deferred with a reference and a next step:
- Tab and Shift+Tab: measure the order on the product list, the settings confirmation and the switch; Shift+Tab after a save stays a known limitation (decision 2026-12-02), in the status table (SC 2.4.3, 2.4.1).
- Horizontal scroll hint on the chart (UX-DR26, NFR-6), grid contrast and adjacent unusual-week triangles (UX-DR26, UX-DR27, NFR-7, SC 1.4.11): measured with computed values and recorded; nothing is redesigned without approval.
- «gyldige uker» against «gyldige salgsuker»: the places are listed from a search of the code and the README; the wording is aligned only if the user approves, otherwise listed as a limitation (FR-19, FR-26, UX-DR31).
- The sideways movement at 320 px in Safari: one control test in the manual round, with the cause unassumed (issue of 2026-12-01, `issues.md`); recorded as observed, not explained.
- VoiceOver: the checks that were never reported are in the manual round; what is not reported stays «uverifisert» in the status table, with the requirement (NFR-11).
- FR-3: see AC-6.
- The 15 session logs that name their export as code: a dated addendum with the link is appended to each, and the original text is left unchanged (AG-6); if the user prefers, no log is touched and the index stays the only link.
- The deadline and the missing guidelines: stated openly in the status table and the QA log; no requirement is built for the reflection report.
- The other open points of `issues.md` and `deferred-work.md` routed to 4.4: handled inside scope or kept open with a reference. Concretely: the database connect timeout in `env.database_config` (NFR-10, AD-12) is built with a test, or listed as a limitation; the three test gaps of Story 2.10 (the `asset` fallback, `ABOVE_RIGHT` and `ABOVE`, the marker paths against `MARKER_RISE`) get tests, or are listed; the Windows minimum versions follow the user's decision; the Windows messages and Docker Desktop not started stay «not reproduced» unless a Windows PC is used.

**AC-8 Traceability (DR-5, DR-7, SM-8).** The script checks run again on the final commit (story PR comments, merge commits, commit subjects, links to the export). `docs/sporbarhet.md` gets the row for 4.4, and `tests/test_traceability.py` passes with Story 4.4 `done`. Permalinks work before and after branch deletion.

**AC-9 Records.** Work log, AI steering log (a case for each real deviation, including my own), QA log, session log, README, this spec, sprint status, `issues.md`, `deferred-work.md` and the status table are updated as the work goes, with the actual prompts, decisions, tests, findings, approvals and results.

## Test Plan

| Area | Method | Who |
|---|---|---|
| pytest, ruff check, ruff format | local run, exit status read before every push; CI on PR and `main` | build agent, Claude |
| New tests (connect timeout, the 2.10 gaps, FR-3 consequences if a test is missing) | pytest, named with FR-n or NFR-n (DR-5, D-10) | build agent |
| Privacy of docs and logs | `tests/test_traceability.py` privacy test, plus a history scan script kept outside the repo | Claude |
| Fresh clone, README only, offline start | clone of the final commit into a new folder, the README commands, network switched off, timing | Claude on macOS; one person on Windows if available |
| Keyboard order, contrast, triangle overlap, overflow at 320 px | headless Chrome measurement and computed WCAG ratios | build agent |
| Safari, iPhone 13, responsive sizes, VoiceOver, 320 px control test, Windows | **one manual round**: a numbered checklist, the user reports each result in chat | the user |
| Docker Desktop terms | Docker's own pages, date recorded | Claude |
| Code review | BMAD Code Review with read-only agents; a before and after `git status` and `git diff` proves no file changed | review agents, Claude |

## Dependencies and Order

1. Spec approved 2026-12-04 (decisions below). 2. Build by subagent from this spec; the build commit comes first. 3. Read-only BMAD Code Review, triage, one commit per fix. 4. Local commit approvals gathered once; then separate approval for push and PR. 5. **Manual round on the story branch's head, before the story PR is merged** (decision 2026-12-04); CI green, then approval to merge. 6. **The final fresh-clone run, offline start and history scan run on the merged code** on `main`, on the last commit that changes code or README. 7. Documentation branch and PR with the results, the export, row 4.4 in `docs/sporbarhet.md` and the status at submission; CI green before and after the merge. 8. Local `main` clean and synced; cleanup of the Story 4.4 branches only after approval; old story branches untouched. 9. Permalinks checked again after the cleanup.

## Decisions (user, 2026-12-04)

- **Wording:** keep «gyldige uker» and «gyldige salgsuker» as they are; list the difference as a known limitation in the status table (FR-19, FR-26, UX-DR31). No UI text changes.
- **15 session logs:** append a dated addendum «Tillegg fra story 4.4» with the permalink to each; the original text stays unchanged (AG-6).
- **Connect timeout:** build it in `env.database_config` with a test if it can be done safely (NFR-10, AD-12); otherwise list it as a limitation in the status table (DR-8).
- **Windows minimum versions:** keep the existing requirement; the Windows versions stay unverified in the status table. No change to README, spine or platform row.
- **Manual testing** happens before the story PR is merged; the final fresh-clone check happens on the merged code.
- **History scan scope:** the whole Git history of this project (all refs and tags). Private files outside the project folder are never read.

## Spec Change Log

| 2026-12-04 | Approved with the decisions above. The order of manual round and merge changed: the manual round runs before the story PR is merged, and the final clone run on the merged code. History scan limited to this project's Git history. | The user's decision after the approval request. |

## Review Triage Log

Review of the build commits `82df046` and `95abb70` (diff `4cbc618..95abb70`, 538 lines), run on 2026-12-04 with four read-only subagents (Explore type, which has no edit tools): Blind Hunter, Edge Case Hunter, Verification Gap and Acceptance Auditor. **Read-only check:** HEAD, `git status --porcelain`, the hash of `git diff HEAD` and the stash list were taken before the launch and compared after all four had reported; all were identical, and the review diff file was unchanged. **Deviation noted:** step 1 of the skill halts for a confirmation of the review scope; the user's prompt asked for the review to run independently, so the checkpoint was not held. The Verification Gap layer reported no gaps. Verdicts follow the skill: `false` and rejected `low` findings are listed with their reason.

| # | Source | Finding | Verdict | Decision | Commit |
|---|---|---|---|---|---|
| 1 | BH, AA | The spec says «15 session logs», but 14 files change: log 965 (story 2.11) names two exports | low | Rejected: the fix edits the spec. The QA log says «14 logs, 15 exports» | – |
| 2 | BH | The new absolute links differ from the relative links of logs 966 and 968, and no test shows that the traceability test accepts them | false | `tests/test_traceability.py` passes with the 14 addenda (1953, then 1954 passed); the permalinks are the user's instruction | – |
| 3 | BH | Permalinks depend on a host and a fixed commit, and break offline or if the repository moves | false | By design (the user's instruction: permalinks with the full commit hash); the builder checked with `gh api` that all 15 resolve; SM-2's offline start concerns the running app, not links | – |
| 4 | BH, AA | A double blank line before the addendum in logs 958 and 965 (MD012); the addendum text is pasted 14 times | low | Fixed (the blank line). The repeated wording is intended: each log says the same thing | `29c517a` |
| 5 | BH | The Spec Change Log table has no header row | low | Rejected: the fix edits the spec | – |
| 6 | BH | AC-6 asks for the README to list the unbuilt Should items, and AC-3 for the README setup time, but the README would change in the documentation PR after the clone run | medium (process) | Handled in the plan, not in the code: README changes go into the story PR before the manual round, so that the clone run on the merged code covers them; the documentation PR changes only `docs/`, `.logs/` and `_bmad-output/` | – |
| 7 | BH | The history-scan script stays outside the repository, the deadline conflict (1 or 8 December) has no task, and design documents were not read | low | Rejected: the QA log records the method and the categories; the deadline is the user's Canvas check (`issues.md`); the build changed no design | – |
| 8 | BH, EC, AA | The comment in `env.py` («130 seconds», «PostgreSQL refuses at once while it starts») and the test docstring were not backed by a measurement or a test; the test checked only the dict | medium (developer) | Fixed: the comment states only what was measured; a new test connects to a silent socket with the options of `database_config` and shows the driver gives up. A check without the option left the connection blocked after 8 s | `4c47667` |
| 9 | EC | A query that stalls after the connection is made is not bounded | medium | Deferred: not caused by this change, and a `statement_timeout` could cut a legitimate query short, so it needs a decision. Listed as a known limitation in the status table (NFR-10, DR-8) | – |
| 10 | EC | `DATABASE_URL` cannot override the timeout | low | Rejected: `database_config` ignores query parameters by design, and an override adds a branch | – |
| 11 | BH, EC | The marker-drawing test fails with `AttributeError` on a changed template, an empty radius set reads as a mismatch, and the `LABEL_PLACES[:-1]` slice assumes `ABOVE` is last | low | Fixed: every search has an assertion with a message, and the order is asserted | `2e43716` |
| 12 | BH, EC, AA | `test_trust_seed.py` imports `pattern_table` from another test module | false | Nine other test modules already import from test modules (for example `test_accessibility.py`, `test_core_flow.py`); the project's convention | – |
| 13 | EC | A bare `KeyError` in `test_trust_seed.py` when the README names a product missing from the results | false | A loud failure when the README and the seed data disagree is the right behaviour | – |
| 14 | EC | The message of `82df046` reads as nine tests, and the QA log could copy that | low | Rejected: the fix is to amend a commit. The count is seven tests in `82df046` (one timeout, four for the Story 2.10 gaps, two for FR-3) and one more in `4c47667`; the QA log gives the counts | – |
| 15 | BH, AA | The FR-3 tests cover two of the seven consequences, and no mapping exists | false at this stage | The mapping is the status-table stage (AC-6); the builder's table shows all seven consequences verified by named tests | – |
| 16 | BH | The spec says «my own» (AC-9), and the Verification section gives no expected test count | low | Rejected: the fix edits the spec | – |
| 17 | VG | No verification gaps | – | – | – |

After the fixes: `uv run pytest` 1954 passed and 1 skipped (exit 0; the skip is `tests/test_compose.py` because `docker` is not on PATH on this machine), `uv run ruff check` and `uv run ruff format --check` exit 0. Findings: 16 reviewed, 3 fixed in 3 commits (three different root causes, so no grouping), 1 deferred, 1 handled in the plan, 11 rejected with a reason.


## Verification

`uv run pytest` (the baseline is 1947 passed on `4cbc618`), `uv run ruff check`, `uv run ruff format --check`, CI on the PR and on `main`, the fresh-clone run and the manual round recorded in `docs/qa-logg.md`.
