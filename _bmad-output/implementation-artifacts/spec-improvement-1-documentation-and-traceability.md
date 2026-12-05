---
title: 'Improvement phase 1: documentation and traceability package'
type: 'chore'
created: '2026-12-05'
baseline_commit: '37df4ad151a0a3157df24e2ce1f0259dd83b5e50'
status: 'in-progress'
route: 'dispatch'
review_loop_iteration: 0
context: ['{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md']
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The independent quality review of 2026-12-05 (main `37df4ad`) found no blocking defect but several documentation and traceability gaps an examiner (guideline part 1, criteria 1, 3, 6, 7) would meet: the submission deadline is stated only as «8 desember» (the user has confirmed 15 desember 2026 23:59, planned submission 13 desember; not checked in Canvas by the AI); the permalink check of Story 4.4 has no result in the repo; the README names a PDF a clone does not contain; BMAD deviations are scattered; 51 open points read as unfinished work; epics 1–4 show `in-progress`; DESIGN, EXPERIENCE and the architecture spine describe unbuilt parts without saying so; there is no navigation for README and the three large logs.

**Approach:** Documentation and traceability only. Add dated notes, one BMAD-per-story overview, a docs index, a README table of contents and a classified issue list, keep every historical text, and record each result as verified, partly met, unverified or deferred. The one source edit is a comment.

## Boundaries & Constraints

**Always:**
- Deadline: official 15 desember 2026 23:59 and planned submission 13 desember are **stated by the user**, not checked by the AI in Canvas. Living documents get a dated note; historical rows stay.
- Permalink check of Story 4.4 (source: the final report of 2026-12-04 given in chat, which is not stored in the repo; the 4-4 export ends before it): 40 unique permalinks checked before and after the branch deletion, zero errors, identical result, full commit hashes in the links. Write only these facts and say the source is not in the repo.
- BMAD overview: every claim cites an export or log line. Where the exports cannot settle it (they collapse tool calls) write UNCERTAIN. State that the Story 4.4 prompt required «alle obligatoriske BMAD-steg» and that «Arbeid selvstendig» was not permission to skip them; the reason «oppdraget ba om selvstendig kjøring» in the 4.4 logs is the agent's interpretation. Keep PR #54 and #58 (review comment after merge) as documented historical deviations.
- Issues: keep each original line; append a dated classification in parentheses; close only documented done, obsolete or duplicate points; gather manual checks into one later round; do not close points only to lower the count.
- Privacy (NFR-4): counts and categories only. No e-mail address, local path, token or password value in any file. Commits with a local e-mail address: 53 on main, 61 on all refs; 7 commits have institutional addresses (a separate category). No history rewrite.
- Decisions of 2026-12-05 (user): keep the whole spec, built as three dispatches (G1–G3) with separate build commits and one PR; the investigation decisions (permalink record, issue classification, BMAD deviations, change logs, privacy scan) are approved.
- Manual round: the 21 manual checks in `issues.md` become one prioritized list in three groups: **necessary** (needed to support a claim the examiner can test: SM-2 with an independent person, the 4.4 omitted checks that are still unverified, restart check on the final commit), **already passed, not repeated** (where `qa-logg.md` already records a result; cite the line and give no new test), **optional** (VoiceOver variants, Windows, extra browsers; documented limitations if skipped). Each entry names the `issues.md` line, why it matters and the evidence line.
- Keep SM-10 results and wording (including «gyldige uker» / «gyldige salgsuker»). No untested install commands. No deletion of BMAD files, memlogs, patch files or other process evidence. No submission tag. No requirement invented for part 2 (reflection report; guidance not received, expected Monday 2026-12-07).
- Single-person group (decision 2026-12-05: facts only): state that the group has one member and quote the teacher's «for én person» from the brief feedback; do not claim approval and do not present it as a process weakness.
- Missing planning-phase prompts cannot be reconstructed; state what exists (session logs 985–990 and 993–999, memlogs, archive) and that no prompt text is reconstructed.
- Never touch `.github/workflows`, DESIGN.md tokens (YAML front matter), tests, or any code except the one comment in `src/web/company_data.py`.

**Never:** features, UI changes, redesign, refactoring, `statement_timeout`, scroll hint, numeric answer-key tests, Epic 5–8, FR-9, FR-36, repeating passed manual tests without reason, rewriting history, `not committed yet` in any change-log row.

</frozen-after-approval>

## Code Map

- `README.md` -- 333 lines; `##` order is test-guarded (`tests/test_readme.py:258`, 14 sections). ToC must be a bold label plus bullets, **not** a `##`/new heading; slug rule: lowercase, drop non-word chars, spaces to `-`, Norwegian letters kept (`:76`). Links checked at `:171`. PDF claim at line 288; «Medlemmer» at 331; «Testede skjermer og nettlesere» at 244–275 (not test-guarded); «Tester» at 226 already says the compose test skips without `docker` (line 236). Intro lines 1–25 and the 3 images must not change.
- `docs/` -- no allowlist except `docs/skjermbilder/`; a new `docs/README.md` and `docs/bmad-gjennomforing.md` are allowed but scanned for e-mail and local paths (`tests/test_traceability.py:937`). `docs/DESIGN.md` is a symlink: never link through it.
- `docs/sporbarhet.md` -- rows `| E.S |` are parsed (`test_traceability.py:758`), so a new table must not start rows with `E.S`; sections `Fra story til commit` 7, `Kjente avvik` 41, `Ikke verifisert` 75; deadline text at 78.
- `docs/statustabell.md` -- status line 15 (23/1/14, 1955), deadline 27, history 28.
- `docs/qa-logg.md` (dated `##`, results at `### Testresultater` ~3154, history scan ~3238, deferred-item row ~3361, 4.4 deviations ~3296–3306/3345), `docs/ki-styringslogg.md` (`### N.` cases, #65, ≥5 cases and fields test-guarded), `docs/arbeidslogg.md` (`### D. måned 2026`).
- `.logs/mounia-03/issues.md` -- line format enforced at `tests/test_readme.py:380` (`- [ ]|[x] date [text](x.md) — `); lines not starting `- [` are free; privacy scan covers `.logs`.
- `_bmad-output/implementation-artifacts/sprint-status.yaml` -- `epic-1..4` at lines 38, 49, 64, 70 are `in-progress`; all stories done; retrospectives `optional`; no test pins epic lines.
- `_bmad-output/implementation-artifacts/{sprint-plan.md,deferred-work.md,epic-4-context.md}`; PRD `prd.md` §12 table (ends ~982), `brief.md` §12 (ends ~116), `epics.md` change log (~2345), spine `## Deferred` 300 and Change Log 313, `EXPERIENCE.md` Change Log 375–405, `DESIGN.md` (no change log; the EXPERIENCE log also records DESIGN changes). Tests: no `not committed yet` row in PRD, spine, EXPERIENCE, epics (`test_traceability.py:1041`); `## Explanation` and `## Message Catalogue` of EXPERIENCE.md are parsed to the end; DESIGN front matter is parsed (`test_app_shell.py:62`).
- `src/web/company_data.py:81` -- comment says «FR-29 (Epic 8)»; `epics.md:584,676` and `statustabell.md:113` put FR-29 in Epic 6.

## Tasks & Acceptance

**Execution:** when the dispatch names a group (G1, G2 or G3), implement only that group, leave the changes uncommitted in the working tree (the main session verifies the diff and commits), run `uv run pytest`, `uv run ruff check` and `uv run ruff format --check`, never push, and report what you changed and the exit status of each command. Never write a literal e-mail address, local home path or secret. Three build dispatches by a fresh subagent each (BMAD step 3), one build commit each, tests run after each; change-log rows only in a final fourth commit that names the first build commit's full hash.
- [ ] G1 `README.md`, `docs/README.md` -- (a) clickable **Innhold** list after the intro; (b) fix line 288: the PDF is held locally and is not versioned (`qa-logg.md:2073`); examiner guideline part 1 is not in the repo; (c) «Medlemmer»: one-member group, facts only (frozen decision); (d) condense the «Testede skjermer» table by environment type (real device, real browser, responsive view) keeping versions, the «Ikke testet» list and the SM-10 bullet unchanged, with links to the QA-log sections that hold the full results; (e) one sentence: without `docker` on PATH the compose test is skipped (1954 passed, 1 skipped locally; 1955 passed in CI); (f) `docs/README.md`: «Les dette først», links to the five documents and, for each of the seven criteria, 3–6 evidence links from the verified anchors in Design Notes, no duplicated content.
- [ ] G2 `docs/bmad-gjennomforing.md`, `docs/sporbarhet.md`, `docs/qa-logg.md`, `docs/ki-styringslogg.md`, `docs/statustabell.md` -- overview table per story (build skill, builder, review skill, review step 1, read-only check, documented where) from Design Notes; dated addenda (never edits of old text): 4.4 prompt clarification and agent-interpretation note (QA 4.4 section and KI #65), permalink-check record, history scan with method and counts, 53/61/7 commit note (statustabell 28 and QA ~3248), CI-vs-local test counts, commit-distribution note citing `qa-logg.md:2092` and the ISO-week counts, planning-prompt note, single-person-group fact, link from `sporbarhet.md` «Kjente avvik» to the overview.
- [ ] G3 deadline, issues, status, design -- (a) dated deadline notes in `statustabell.md:27`, `sporbarhet.md:78`, `sprint-plan.md`, `prd.md` §12 row, `brief.md` §12 row, `epics.md` change log, `issues.md:215`; historical rows unchanged; (b) `issues.md`: classification suffix on all 51 lines per Design Notes, close line 254 as duplicate of 239, **keep 234 open** with a dated note, and add a plain `## Manuell runde` list in the three priority groups of Boundaries (necessary / already passed / optional); (c) `deferred-work.md`: dated «resolved» marks only where the evidence line in Design Notes is re-verified, plus one section for new findings not in issues.md; (d) `sprint-status.yaml`: epics 1–4 `done`, `last_updated`, retrospectives stay `optional`; (e) one dated «Version 1 scope» note each in `DESIGN.md` (end), `EXPERIENCE.md` (before `## Change Log`) and the spine (`## Deferred`), listing built against not built, and `updated:` bumped; (f) `src/web/company_data.py:81` «Epic 8» to «Epic 6»; (g) `docs/README.md`: link `docs/bmad-gjennomforing.md` under criterion 1 and in «De fem dokumentene» (G1 could not, the file did not exist), and link the new «Manuell runde» of `issues.md`; (h) deadline wording: «Den offisielle fristen er 15. desember 2026 kl. 23.59 og planlagt innlevering er 13. desember (oppgitt av brukeren 2026-12-05, ikke kontrollert mot Canvas av KI). 8. desember var arbeidsfristen.» in the living notes, and keep «uverifisert» wording.
- [ ] G4 `PRD`, spine and `EXPERIENCE.md` change logs, `epics.md`, `brief.md` -- rows with the full hash of the G1–G3 commit(s); no placeholders.

**Acceptance Criteria:**
- Given the final branch, when `uv run pytest`, `uv run ruff check` and `uv run ruff format --check` run, then each exits 0 and the counts are recorded (CI green on the PR and on main).
- Given README, when read, then the ToC links resolve, the section order test passes, and no PDF claim remains.
- Given `docs/README.md`, when an examiner opens it, then all seven criteria have working evidence links and no log text is duplicated.
- Given `docs/bmad-gjennomforing.md`, when compared with the exports, then each cell is cited or marked UNCERTAIN, and the 4.4 prompt statement is quoted with line numbers.
- Given `issues.md`, when counted, then 214 closed plus 1 closed (254) and 50 open remain, every original line is intact, every point is classified, and the manual round lists only manual checks.
- Given the deadline notes, when grepped, then each living statement shows 15 desember (user-stated, unchecked) and history is unchanged.
- Given `git diff --stat main..HEAD`, when read, then the only non-documentation file is the comment in `company_data.py`, with no functional change.
- Given the privacy tests, when run, then they pass with no e-mail, local path or secret in new text.

## Implementation Notes

## Spec Change Log

## Review Triage Log

## Design Notes

**Issue classes (line numbers of `issues.md`, from the investigation).** Deferred future work (Epic 5–8): 22, 112, 118, 119, 120, 146, 152, 154, 174, 175, 181, 230 (also limitation). Standing rule: 61, 102, 130. Real limitation or defect: 123, 184, 239, 253, 266, 267 (123 also points to `deferred-work.md` 18–20, 40; 217 merges into 21). Unverified, manual round: 21, 104, 105, 106, 108, 127, 129, 176, 177, 179, 182, 201, 206, 213, 224, 231, 237, 238, 240, 245, 251; user-only: 30, 69, 214, 215, 232, 255. Merge notes: 104 and 108 to 106; 182 to 176; 224, 231, 238, 240 to 251. Duplicate to close: 254 (of 239). 234 stays open: README and a comment change after `87cea5f`, so the final-commit check must be repeated after the last improvement phase.

**Deferred-work resolved marks (re-verify before writing):** header focus ring `app.css:260–262`; shared reader `generate_seed.py:274–282`; connect timeout `env.py:161`; Windows clone step `statustabell.md:74`; Story 1.1 part B (`d2b887d`, `c8da9ff`).

**BMAD per story, findings from the exports (UNCERTAIN where the export collapses tool calls).** Build skill not started: 2.9, 2.10, 4.2 (builder was a subagent, `arbeidslogg.md:1208` correct), 4.4. Inline build: 1.2–1.8, 2.1–2.12 (2.9 correct at `arbeidslogg.md:957`), 3.1–3.3; subagent build: 1.1, 4.1, 4.2, 4.3, 4.4. Code Review skill not found in export: 1.6, 2.1–2.9, 2.12, 3.1–3.3, 4.1 (skill would not render, `qa-logg.md:2544`). Review step 1 omitted: 1.5, 1.8, 2.10 (documented `qa-logg.md:1616`), 2.11 (both runs), 4.4 (`S4-4:563–564`). Reviewers edited a file: 2.1 (documented `qa-logg.md:991`). Read-only checks by checksum or fingerprint: 2.2–2.8, 2.9–2.11, 3.x, 4.1–4.3; 4.4 used HEAD, status and diff hash, weaker (`qa-logg.md:3301–3302`). 4.4 prompt lines (`4-4-2026-12-04.txt`): 39–40, 44–45, 58, 79–81, 296–299.

**Verified anchors for `docs/README.md`.** Criterion 1: `brief.md` §12 (98), `prd.md` §12 (957), `sporbarhet.md`, `ki-styringslogg.md` cases 24, 56, 62, 65, `arbeidslogg.md` `## 3. Arbeidslogg`, `.logs/mounia-03/issues.md`. 2: README «Avgrensning», «Prøv selv», «Begrensninger», `statustabell.md`. 3: README «Tester», `qa-logg.md` «Testresultater», 1.5 workbook check (708), 2026-11-30 guideline check (2067), `reference/README.md`, `.github/workflows/ci.yml`. 4: README «Testede skjermer og nettlesere», `qa-logg.md` 2.11 Safari and VoiceOver (1772), VoiceOver retest (2743), SM-10 (2761, 2973), DESIGN.md, `docs/PRODUCT.md`. 5: spine, `tests/test_core_imports.py`, `pyproject.toml`. 6: README «Dette trenger du», «Oppsett», «Når noe går galt», `qa-logg.md` clone test (304), offline start (494), 4.1 (2479). 7: `.gitignore`, `tests/test_gitignore.py`, README «Nøkler og hemmeligheter», `qa-logg.md` identities (12), history scan (3238). Check each heading exists before linking.

**History scan (done 2026-12-05, counts only).** 461 revisions and 1 tag scanned with a password-in-URL pattern over all schemes: 7 unique matches, all invented examples (user and host placeholders) in `tests/test_settings.py`, two specs, `prognose/tests.py` (older branch) and two Story 1.1 exports; no real connection address. Other patterns (keys, tokens, `.env`, `.secret_key`) were scanned earlier over all revisions with no findings. Record the method, not values.

**Commit distribution (ISO weeks, main):** W37 1, W38 1, W41 2, W42 3, W44 6, W45 22, W46 9, W47 111, W48 144, W49 154; none in W39, W40, W43. Document only what existing documents say (`qa-logg.md:2092`); if nothing explains W39, W40 and W43, write «ikke dokumentert», do not invent.

## Verification

**Commands:**
- `uv run pytest` -- expected: exit 0, only `passed` (1 skipped without `docker` on PATH is expected locally)
- `uv run ruff check` and `uv run ruff format --check` -- expected: exit 0
- `git diff --stat 37df4ad..HEAD` -- expected: only `docs/`, `.logs/`, `_bmad-output/`, `README.md` and the comment in `src/web/company_data.py`
- Read-only review check: `git ls-files -z -co --exclude-standard | xargs -0 shasum -a 256 | shasum -a 256` before and after each review; the two values must be identical.

**Manual checks (if no CLI):**
- Open `docs/README.md` and README ToC links in the rendered view; every link opens.
