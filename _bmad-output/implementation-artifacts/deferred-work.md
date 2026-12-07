# Deferred Work

- source_spec: none
  summary: Story 1.1, part B — record the planning phase in the process documents by starting `docs/statustabell.md` with every FR and DR-10, adding the planning-phase cases to `docs/ki-styringslogg.md` and adding the planning-phase AI defects to `docs/qa-logg.md`.
  evidence: The user split it from Story 1.1 in bmad-build's scope check on 2026-11-20, because these documents are compiled from the work log, the memlogs and the review files and can be reviewed and merged apart from the local start (part A); part B is built next on the branch `story/1-1-start-prognose-locally`, so Story 1.1 stays one pull request.
  - Resolved (marked 2026-12-05, re-verified): `docs/statustabell.md` and `docs/ki-styringslogg.md` were added in `79c9154`, and the planning-phase review defects were entered in `docs/qa-logg.md` in `c8da9ff`; the part B specification is `d2b887d`. All three are on `main`.

- source_spec: `_bmad-output/implementation-artifacts/spec-1-1-start-prognose-locally-from-a-fresh-clone.md`
  summary: Consider amending AD-13 so that the phone test starts the app with `runserver --insecure <PROGNOSE_LAN_HOST>:8000` instead of `0.0.0.0:8000`, which `.env.example` now documents.
  evidence: Review pass 1 of Story 1.1 (BH-8, EC-13): `0.0.0.0` listens on every network interface, and `ALLOWED_HOSTS` checks only the Host header, which any client can set, so it is not access control; binding to the private address limits the app to the network being tested (NFR-3). The command comes from AD-13, so changing it needs the user's approval and a row in the spine's change log.
  - Routed 2026-11-30: **Story 4.1** (README and the phone test: DR-1, NFR-3, AD-13); the user approved the route on 2026-11-30; the amendment itself still needs a row in the spine's change log when it is made.
  - Resolved 2026-12-01 in Story 4.1: the user approved the amendment; the phone test starts `runserver --insecure <PROGNOSE_LAN_HOST>:8000` in the README, `.env.example` and AD-13, with rows in the change logs of the spine and `epics.md` (build commit `5b8ca3a`). The server then answers on the private address and not on 127.0.0.1 (measured by hand with `curl`).

## Deferred from: code review of spec-1-1-start-prognose-locally-from-a-fresh-clone.md (2026-11-21)

- Only a manual `lsof` checks that `compose.yaml` publishes the database port on 127.0.0.1 (VG-4). A passwordless database with the image's superuser would accept connections from the network if the mapping lost its address, and no test would fail. A check of `docker compose config` fits the CI of Story 1.2, because `docker` may be missing from PATH when pytest runs.
  - Resolved 2026-11-21 in Story 1.2: `tests/test_compose.py` checks `docker compose --file compose.yaml config`, skips only without `docker` on PATH, and ran without a skip in the first CI run on PR #10 (`spec-1-2-check-every-pull-request-automatically.md`).

- source_spec: `_bmad-output/implementation-artifacts/spec-1-3-confirm-the-setup-on-windows-and-without-a-network.md`
  summary: Run `uv run pytest` in the Windows workflow too, so that the README's «Tester» section is checked on Windows x64.
  evidence: The Windows workflow from Story 1.3 checks only the setup; no test ran on Windows, and tests such as the mode-600 check of `.secret_key` may assume macOS or Linux. It is outside Story 1.3's criteria, which cover the setup and the start.

## Deferred from: code review of spec-1-3-confirm-the-setup-on-windows-and-without-a-network.md (2026-11-22)

- The README and the spine's Platforms row name Windows 10 22H2 and Windows 11 23H2, which are past the end of Microsoft's servicing, and Docker supports Docker Desktop only on Windows versions still in servicing. Story 4.1 checks Docker Desktop 4.99.0's requirements and proposes minimum versions; changing the platform requirement needs the user's approval. Deferred: pre-existing, because the versions come from the PRD and the spine, not from Story 1.3.

## Deferred from: code review of spec-1-4-norwegian-app-shell-and-error-pages.md (2026-11-22)

- The focus ring and the link color would fail on the navy app header (BH-12). DESIGN.md gives every focusable element a 3 px blue ring and the header no focus color, and blue on navy is about 2.4:1, under the 3:1 that WCAG 2.2 1.4.11 asks of a focus indicator. Nothing in the logged-out header can take focus yet. Story 1.8 adds «Produktoversikt» and «Logg ut» there and needs a design decision, for example a white ring in the header.
  - Resolved (marked 2026-12-05, re-verified): `src/web/static/web/app.css` lines 260 to 262 set `.app-header :focus-visible { outline-color: var(--color-on-header); }`, a white ring (`#FFFFFF`) on the header `#0E2236`, a contrast of about 16:1 (computed 2026-12-05), above the 3:1 of WCAG 2.2 1.4.11. The ring was not measured in a browser in this check.
- The database connection has no connect timeout (EC-6). `env.database_config` from Story 1.1 sets none, so psycopg waits up to 130 seconds when the port answers but PostgreSQL does not, for example while the container is paused. A stopped database refuses the connection at once and gives the 503 page. Story 1.4 does not change `env.py`.
  - Routed 2026-11-30: **Story 4.4** (NFR-10, AD-12): the user approved the route on 2026-11-30: add a connect timeout in `env.database_config` and test it, or, if it cannot be made safely, list it as a known limitation in the status table (DR-8). Not reachable in normal use: a stopped database refuses at once and gives the 503 page.
  - Resolved (marked 2026-12-05, re-verified): `env.py` line 25 sets `DATABASE_CONNECT_TIMEOUT = 10` and line 161 passes it as `connect_timeout` in the database options; `tests/test_settings.py` checks it. It limits the connection only, not a query after it (see `statement_timeout` in the status table).

## Deferred from: code review of spec-1-5-reference-spreadsheet-as-the-answer-key.md (2026-11-23)

- The only parser of the answer key's notation («S», «S2», «none», the lists and flags) is `tests/answer_key.py`, which pytest puts on `sys.path`, so `data/generate_seed.py` cannot import it cleanly (BH-31). AD-15 and AD-17 have the generator read the same workbook, so Story 1.6 decides where the shared reader lives instead of copying the parser.
  - Resolved (marked 2026-12-05, re-verified): the shared reader is `reference/answer_key_reader.py`; `data/generate_seed.py` lines 274 to 282 import it, and `tests/answer_key.py` imports it too (its header comment names it as shared with the seed generator).
- E14's week forecasts with seasonal adjustment off, the «flat» side of the last row in FR-21's table («E14: flat → seasonal»), are not in the answer key (BH-23). The story covers only the four FR-21 variants beyond PRD §5.7, so Story 5.1, which builds FR-9, records them, for example on E30 (off).

## Deferred from: code review of spec-1-6-generate-the-synthetic-seed-data.md (2026-11-23)

- The «Denne uken» figures of Testbedrift A (4 products to order soon, 31 units, 1 without a forecast, 4 with warnings), every product's confidence label and the claim that the 21 other products are quiet are checked only by a stand-in R-8 on the last three valid weeks in `tests/test_seed_data.py` (`suggested_quantity`, `warning_shapes`) and by an uncommitted script (VG-2, AA-2, EC-13). Story 2.8 checks them with the core and removes the stand-in.
- `uv run pytest`, including `tests/test_seed_data.py`, does not run in `.github/workflows/windows-setup.yml`, and its `paths:` filter omits `data/**`, `reference/**`, `tests/**` and `.gitattributes`, so the claim that the seed files are identical on Windows is untested (VG-1, EC-12). This extends the point of Story 1.3 above: run `uv run pytest` in the Windows workflow too. A change to a workflow needs an SSH push.

## Deferred from: code review of spec-1-7-load-the-seed-data-with-an-explicit-reset.md (2026-11-23)

- `CompanySettings` stores any window, factor, percentage or method name, because the FR-20 ranges in `src/forecasting/settings.py` are used only by the tests (BH-6, EC-10). Story 3.1 builds the form that reads the ranges, and should also decide whether the model gets validators or a check constraint, so a value outside the ranges can never reach the core.
  - Resolved 2026-11-30 in Story 3.1 (PR #61): the form reads the ranges from `forecasting/settings.py` and refuses a value outside them (`tests/test_settings_form.py`, `tests/test_settings_page.py`), and 600 random forms never wrote a value outside the ranges. Decision: no model validators or check constraint now, because the form and `load_seed` (which checks its files) are the only writers; a database-level guard needs a migration and is not a documentation change. Residual risk (a row written another way, such as a database edit) is deferred to **Story 8.1 (FR-23, Could)**, the first story that adds a second writer of settings, and listed as an accepted limitation in the status table by **Story 4.4** if no such story is built. Requirements: FR-20, AD-9, NFR-10.
- The clone step of `.github/workflows/windows-setup.yml` expects `load_seed` to create `.secret_key` and then stop with exit code 1 and the message «Databasen har allerede data». It cannot be run on macOS, so only the pull request's Windows run shows whether PowerShell passes the output through as the step expects (BH-12, EC-13, VG-3). If the run fails on that step, fix the step; the push needs SSH.
  - Resolved (marked 2026-12-05, re-verified): the step now requires the exact message «Databasen har allerede data» and exit code 1 (`.github/workflows/windows-setup.yml` line 85, `qa-logg.md:883`), and the Windows job was green on PR #76 (`qa-logg.md:3162` and `qa-logg.md:3163`). The first pass is described in `docs/statustabell.md` under «Oppsett på Windows (D-3)» (line 79 today; the line was 74 when this mark was prepared).

## Deferred from: code review of spec-2-7-show-what-to-order-and-whether-to-trust-it-on-the-product-screen.md (2026-11-27)

- A `CompanySettings` row with a window, a factor, a percentage or a method outside the FR-20 ranges makes `load_company_data` raise `ValueError` from the core's `check_settings`, so every product screen of that company gives a 500 (EC-1). Nothing in the app writes such a row today (`load_seed` writes the defaults), so it is not reachable yet. Story 3.1's form must stop the value first and keep the previous one, and decide whether the model also validates, as the Story 1.7 entry above says.
  - Resolved 2026-11-30 in Story 3.1 (PR #61): the form stops the value and keeps the previous one (FR-20, NFR-10), and the decision on the model is recorded under the Story 1.7 entry above.

## Deferred from: code review of spec-2-8-list-the-products-in-r-12-order.md (2026-11-27)

- The empty state of the product list says «Ingen data er lastet inn. Kjør uv run python src/manage.py load_seed som står i README.» for a company without products (BH-1). Message Catalogue row «No products» and the criterion fix the sentence and name the README's load command, but `load_seed` stops with a message on a database that is not empty, and a company without products is a row in a database that is not empty, so the command cannot help that user (`--reset` deletes all data and asks for a confirmation). Nothing in the app creates such a company today, so it is not reachable yet. Decide with the next change to the catalogue whether the sentence should name `--reset` or the README's section on a database that is not empty.
  - Routed 2026-11-30: **Story 4.1** (README explains `load_seed` and `--reset`: DR-1, DR-4); the Message Catalogue row changes then only if the user wants it.
  - Resolved 2026-12-01 in Story 4.1: the README names `load_seed --reset` for a company without products; the Message Catalogue is unchanged because the user did not ask for it.

## Deferred from: code review of spec-2-10-show-the-sales-history-and-the-forecast-in-a-chart-also-as-text.md (2026-11-28)

- The chart's summary («Prognose for uke … per uke, med scenarioer fra … til …») and the three scenario captions read `scenarios[0]` and `week_forecasts[0]`, while the picture draws each week's own values (BH-6, EC-6). Weeks 2 and 3 repeat week 1 until seasonal adjustment is built, so the text and the picture agree today. Story 5.1 (FR-9) must write the summary and the captions per week, or for the range of the three, in the same change that lets the weeks differ; `chart_texts` and `_captions` carry a comment that says so.
- The script that opens a long chart at its newest weeks (`app.js`, AD-11) is tested only as source text, because the project has no JavaScript runner (VG-1, BH-11, EC-9). It ran in headless Chrome in 20 of 20 measurements with the frame at its right edge. Checking it in Safari and on the iPhone 13 is in the manual test plan of Story 2.10; a JavaScript test belongs with the first story that needs one.
  - Resolved 2026-11-28 in Story 2.10: the manual test in Safari found the defect this entry feared (the chart did not open at its newest weeks), from a cache cause, and `tests/test_app_shell.py` now runs the real `app.js` in `node` against a minimal document (skipped when `node` is missing). Safari itself was checked by hand by the user, and the retest of the fix passed on 2026-11-28 (10012, plain Cmd + R).

## Deferred from: code review of spec-2-10-show-the-sales-history-and-the-forecast-in-a-chart-also-as-text.md, second pass (2026-11-28)

- The `node` test of `app.js` (`tests/test_app_shell.py`) is skipped when `node` is missing, and `.github/workflows/ci.yml` has no `setup-node` step (VG2-1). A regression of the chart scroll could pass where `node` is absent, such as the Windows work PC. Either add `actions/setup-node` with a pinned version (a workflow change, so the push goes over SSH) or make the skip a failure when `CI` is set.   - Partly resolved 2026-11-28 in Story 2.10 (`6562cd2`): the CI job runs on `ubuntu-24.04`, whose runner-image documentation lists Node.js 22.23.5 (a documentation check, not a CI run), and the test now fails instead of skipping when `CI` is set. Still open then: the first real CI run for Story 2.10, and `actions/setup-node` if a runner image ever drops node. Resolved 2026-11-28 (PR #52): the first real CI run, run 46158878170 on `72d60cd`, was green with 1281 passed and none skipped, and the 25 tests of `tests/test_app_shell.py` passed (25 are collected locally), so the node test ran. The log shows dots and not test names, so this is shown by the count and by the fact that the test cannot skip when `CI` is set. `actions/setup-node` stays a precaution if a runner image ever drops node.
- The `asset` template tag returns the unversioned URL when `finders.find` finds nothing, and no test covers that branch (BH2-6, EC2-7, VG2-3). That would bring the stale-cache problem back for one file. Add `asset("web/missing.css") == "/static/web/missing.css"` and decide whether a missing file should fail loudly. The tag also does a `stat` on every render, which only matters with many pages, and would version twice behind a hashed static storage, which the project does not use.
  - Routed 2026-11-30: **Story 4.4** (NFR-1, NFR-2): close the test gaps in this entry and the next two (`ABOVE_RIGHT`, the marker paths) or list them as known limitations in the status table (DR-8).
- `ABOVE_RIGHT` and the `ABOVE` fallback of the units of an unusual week are pinned by no test (VG2-2). Add two cases that block the other places.
- `_chart.html` holds the marker paths, `dy`, `dx`, `r` and «Siste 12 uker», on which `marker_box` also depends (BH2-4). A change of `MARKER_RISE` would move the drawing and not the collision box, and no test ties them.
- The summary and the captions of the chart read `scenarios[0]` while the picture draws each week (BH2-9). Already deferred above for Story 5.1.

- source_spec: `_bmad-output/implementation-artifacts/spec-2-11-go-through-the-weeks-products-and-find-a-product-quickly.md`
  summary: Announce the result of the search filter to screen readers (a live region that stays in the page and is filled by `app.js`), and check it in VoiceOver.
  evidence: BH-1 of the build review: the script shows «Ingen produkter passer søket.» by removing `hidden`, which a screen reader may not announce (WCAG 4.1.3); marked unverified because no screen reader was run. Closed on 2026-11-28: the code review of Story 2.11 judged it a markup defect (no `role`), and it was patched in the story (a `role="status"` region that the script fills).

## Deferred from: code review of story 2.11, second pass (2026-11-29)

- source_spec: `_bmad-output/implementation-artifacts/spec-2-11-touch-screen-field-text-size.md`
  summary: Consider announcing the number of matches while the list is filtered («3 produkter»), also visibly, as a status message.
  evidence: BH3-5: only the no-match case is announced. WCAG 2.2 SC 4.1.3 asks for a message only where one is shown, and none is shown to sighted readers, so this is an improvement and not a fault; it needs new text in the Message Catalogue and a decision on the wording and the place.
  routed: 2026-11-30 Story 4.2 (the design review may take it in; optional; needs new Message Catalogue text; NFR-11, WCAG 2.2 SC 4.1.3).

- source_spec: `_bmad-output/implementation-artifacts/spec-3-1-change-the-company-settings-on-the-settings-page.md`
  summary: Tell a screen reader that a field on Innstillinger was enabled or disabled when the method changes, and give a refused form an error summary with links and focus for the radio groups too.
  evidence: The script changes `disabled`, the note and `aria-describedby` without a live region, and only the first refused number field gets `autofocus`; whether VoiceOver needs more is decided by the user's manual check (NFR-11), which is not done yet.
  - Routed 2026-11-30: **Story 4.2** (the manual NFR-11 checklist on the Must build, with VoiceOver; UX-DR45 states) and **Story 4.4** (the final check). Requirements: NFR-11, WCAG 2.2 SC 4.1.3 and 3.3.1, UX-DR38. Not mandatory for Story 3.1, which gives the first refused number field focus and `role="alert"` as the criteria ask.

## Deferred from: code review of spec-3-2-confirm-a-settings-change-with-the-old-and-the-new-value.md (2026-11-30)

- source_spec: `_bmad-output/implementation-artifacts/spec-3-2-confirm-a-settings-change-with-the-old-and-the-new-value.md`
  summary: Check in VoiceOver whether the settings confirmation is read when a page opens with it, and whether the confirmation's list is still a list with `list-style: none`; add a live region that `app.js` fills, or `role="list"`, only if VoiceOver needs it.
  evidence: Review Triage Log rows 13 and 14 (Blind Hunter): a `role="status"` block that is already in the HTML on load is often not announced, and `list-style: none` can drop the list semantics in Safari (the same pattern is in `.warnings` and `.key`). Not verified, because no screen reader was run; Design Note 7 of the spec keeps it outside Story 3.2 (NFR-11, WCAG 2.2 SC 4.1.3 and 1.3.1, UX-DR37).
  - Routed 2026-11-30: **Story 4.2** (the manual NFR-11 checklist with VoiceOver; the confirmation is one of its states) and **Story 4.4** (the final check).

## Deferred from: code review of spec-3-3-switch-unusual-weeks-on-the-product-screen.md (2026-12-01)

- source_spec: `_bmad-output/implementation-artifacts/spec-3-3-switch-unusual-weeks-on-the-product-screen.md`
  summary: Decide where focus and scroll position go after the unusual-weeks switch has sent its change and the page has reloaded, and whether the switch's accessible name («Uvanlige uker tas med.») may stay as it is.
  evidence: Review Triage Log rows 1 and 9 (Blind Hunter, Edge Case Hunter): after a toggle `app.js` submits the form and the page reloads at the top with the confirmation, so keyboard focus is on `<body>` and the reader must find the switch again (WCAG 2.2 SC 2.4.3 and 3.2.2); the name is the state sentence and can contradict the checked state between the toggle and the reload, or before «Lagre» without a script. A fragment in `next` would scroll the confirmation out of view and `return_path` drops fragments (AD-10), so the fix is a design choice (for example moving focus to the confirmation or back to the switch with a script, or a static name), not a patch. The user's manual test of 2026-12-01 passed the toggle and Space, saw the page at the top after the reload and did not verify where focus is. Not verified with a screen reader (NFR-11).
  - Routed 2026-12-01: **Story 4.2** (the manual NFR-11 checklist with VoiceOver and the keyboard; the switch's reload is one of its states) and **Story 4.4** (the final check). Requirements: NFR-11, UX-DR25, WCAG 2.2 SC 2.4.3, 3.2.2 and 4.1.3.

## Deferred from: code review of spec-4-1-set-up-and-try-prognose-from-the-readme.md (2026-12-01)

- source_spec: `_bmad-output/implementation-artifacts/spec-4-1-set-up-and-try-prognose-from-the-readme.md`
  summary: Reproduce the message for Docker Desktop not started, and see the Windows messages that the README's «Når noe går galt» table points to, or keep them marked not reproduced in the final README.
  evidence: Build measurements and Review Triage Log rows 12 and 24: only a similar message with a wrong `DOCKER_HOST` was produced, because reproducing the real one means quitting Docker Desktop, and no Windows x64 PC with Docker Desktop is available (D-3). The README says so. Routed 2026-12-01: **Story 4.4** (the setup run on the final commit; DR-1, SM-2).

- source_spec: `_bmad-output/implementation-artifacts/spec-4-1-set-up-and-try-prognose-from-the-readme.md`
  summary: Measure the whole setup time on a clean machine, including the installation of uv and Docker Desktop and Docker Desktop's download size, or keep the README's statement that it was not measured.
  evidence: The README gives only the measured time from `git clone` to a logged-in test company (30 s on macOS, one run, image and Python already local). The sensorveiledning gives 15 to 20 minutes for a clean machine. Routed 2026-12-01: **Story 4.4** (SM-2, D-3); a clean machine is not available, so the statement «not measured» may stay.

- source_spec: `_bmad-output/implementation-artifacts/spec-4-1-set-up-and-try-prognose-from-the-readme.md`
  summary: Decide the Windows minimum versions: Docker's page lists Windows 10 22H2 and Windows 11 23H2 but supports only versions in Microsoft's servicing; the README advises Windows 11 and the spine's platform row is unchanged.
  evidence: Review Triage Log rows 3 to 5. A change of the platform requirement needs the user's approval and a row in the spine's change log; the proposal (minimum Windows 11 23H2 on x64) is recorded in `issues.md`. Routed 2026-12-01: the user's decision, and **Story 4.4** records the final state in the status table.

## Deferred from: code review of spec-4-2-check-the-confidence-label-and-review-the-finished-design.md (2026-12-02)

- source_spec: `_bmad-output/implementation-artifacts/spec-4-2-check-the-confidence-label-and-review-the-finished-design.md`
  summary: Check in VoiceOver whether the match count of the search («3 produkter passer søket.») is spoken on every keystroke and is too chatty; add a debounce or announce only when the region settles if it is.
  evidence: Review Triage Log row 11 (Blind Hunter), `maybe-false`: the region is a polite `role="status"`, and whether VoiceOver speaks «s», «st», «str» in turn is unknown (would be `medium` for a screen-reader user). It is in the manual round of Story 4.2 (NFR-11, WCAG 2.2 SC 4.1.3). Open until the user reports.

- source_spec: `_bmad-output/implementation-artifacts/spec-4-2-check-the-confidence-label-and-review-the-finished-design.md`
  summary: Check in VoiceOver whether the switch's description repeats its name («Uvanlige uker», then «Uvanlige uker tas med. …») in a way that bothers; drop the state sentence from the description if it does.
  evidence: Review Triage Log row 15 (Blind Hunter), `maybe-false`; harmless at worst, decided by the VoiceOver round of Story 4.2 (NFR-11, SC 4.1.2).

- source_spec: `_bmad-output/implementation-artifacts/spec-4-2-check-the-confidence-label-and-review-the-finished-design.md`
  summary: After a saved settings change, focus is on the confirmation inside `main`, and the product list comes before `main` in the HTML, so Shift+Tab from the confirmation goes back through the list (last product first) and not to the header.
  evidence: Measured in headless Chrome in the build of Story 4.2 (Review Triage Log row 5). The HTML and Tab order are fixed by UX-DR7, so it is a known trade-off, not a patch. The manual round checks how it feels with the keyboard and VoiceOver; if it is a problem, the fix is a design decision (a skip link or the confirmation first in the DOM) and needs the user's approval (SC 2.4.3).

## Updates 2026-12-02 (Story 4.2, manual round)

- The match-count announcement entry above is resolved: VoiceOver read the result once after the typing ended (user's report B8, 2026-12-02); no debounce was needed.
- The switch-description entry above is confirmed and fixed: VoiceOver said «Uvanlige uker» twice in both states (B7); the description is now the action and the scope only, `87905e2`. A VoiceOver retest of the fix is not done (`issues.md`).
- The Shift+Tab entry above is confirmed by the user (A4: focus went to «Isskrape» and the page scrolled up). It stays open as a known trade-off for Story 4.4's status table; a fix is a design decision.
- Earlier entries routed to Story 4.2: the match count («3 produkter») is built and heard; the confirmation is read automatically after a save and after the switch (B6), and focus moves to it, which resolves the Story 3.2 and Story 3.3 entries on the confirmation and on focus after the reload; the Innstillinger entry is partly resolved (the status region for a changed method is built and works for the eye, A5; its automatic reading and the whole error message are not verified).

- Decision 2026-12-02 on the Shift+Tab entry of 2026-12-02: the user keeps the current solution because it breaks no mandatory requirement as measured (NFR-11, UX-DR7, WCAG 2.2 SC 2.4.3 and 2.4.1); **Story 4.4** lists it in the status table as a known limitation (the README already names it). A different solution needs the user's approval. The test count of 1914 (not 1913) is explained in the QA log.
- Retest 2026-12-02 of the switch after `87905e2` (VoiceOver, Safari, product 10038): the name is read once in the on state, the confirmation is read automatically and its blue focus ring is visible; the off state is confirmed but not unambiguously documented and stays open (`issues.md`, QA log).

## Updates 2026-12-04 (Story 4.3)

- BMAD Code Review of Story 4.3 deferred nothing: 13 findings were fixed in eleven commits and 10 were rejected with their reasons (Review Triage Log in `spec-4-3-make-the-process-traceable-for-the-examiner.md`).
- Routed to **Story 4.4** (unchanged by Story 4.3): the status of FR-3 («delvis bygd» since 2026-11-23; its reason is now written in the table, and the tests the row names exist, so 4.4 decides whether it is «bygd»); the known deviations listed in `docs/sporbarhet.md` (13 commits without a story in the subject, the BMAD Code Review comments of PR #54 and #58 added after the merge, the story pull requests that do not link their export until the comments of Story 4.3 are posted); 15 session logs that name their export as code and not as a link; the repeat of the script checks (pull requests, merge commits, review comments) on the final commit; the privacy scan of the whole history (NFR-4). The points of Story 4.2 that were routed to 4.4 (Shift+Tab, the unverified manual checks, the wording «gyldige uker» against «gyldige salgsuker», SM-10 under both readings) stay there.
- Resolved in Story 4.3: the AD-12 sentence on `got_request_exception` (spine change log, `686f229`), the source of the deadline in PRD §12 (`8a2e753`), the Product Brief (section 12), the source note for the order-up-to policy and the percentage margin (`docs/sporbarhet.md`).

## Updates 2026-12-04 (Story 4.4)

- BMAD Code Review of Story 4.4 deferred one point: a query that stalls after the connection is made has no time limit (Edge Case Hunter, NFR-10). It is not caused by the change, and a `statement_timeout` could cut a legitimate query short, so it needs a decision. It is listed as a known limitation in `docs/statustabell.md` and the README. Three other findings were fixed in three commits and eleven were rejected with their reasons (Review Triage Log in `spec-4-4-check-the-final-commit-before-submission.md`).
- **Resolved in Story 4.4 (routed here before):**
  - The database connect timeout of Story 1.4 (EC-6): built as `connect_timeout` 10 seconds in `env.database_config`, with a test of the settings and a test against a socket that accepts and stays silent (`82df046`, `4c47667`). It limits the connection only, not a query after it.
  - The three test gaps of Story 2.10 (the `asset` fallback, `ABOVE_RIGHT` and the `ABOVE` fallback, the marker paths against `MARKER_RISE`): four tests (`82df046`, `2e43716`).
  - The residual risk of Story 3.1 (a settings row written outside the form): Story 8.1 is not built, so it is listed as a known limitation in the status table (FR-20, AD-9, NFR-10, DR-8).
- **Decided by the user on 2026-12-04:** the Windows minimum versions stay as they are (the Windows versions are listed as unverified in the status table); VoiceOver is not repeated (the optional checks of Stories 3.1, 3.2, 3.3 and 4.2 stay unverified, NFR-11); the wording «gyldige uker» against «gyldige salgsuker» stays (FR-19, FR-26, UX-DR31).
- **Not done, stays open with the reason:** the message for Docker Desktop not started and the Windows messages in the README's «Når noe går galt» table are not reproduced (D-3, no Windows x64 PC; Docker Desktop was not quit for this check); the whole setup time on a clean machine including the installation of uv and Docker Desktop is not measured (SM-2); SM-2 is confirmed only by an AI agent (11 seconds from the clone to logged in on macOS, 4 December 2026).
- **Known trade-offs, listed in the status table and the README:** Shift+Tab after a save (SC 2.4.3, decision of 2026-12-02), the grid contrast of 1.36:1 (SC 1.4.11), adjacent unusual-week triangles that overlap by 8 px and no visible scroll hint on the chart frame (UX-DR26, UX-DR27). None was changed, because each needs a design decision.

## Updates 2026-12-05 (Forbedring 1, group G3)

- Five entries above are marked resolved with a re-verified evidence line (Story 1.1 part B, the header focus ring, the connect timeout, the shared answer-key reader, the Windows clone step). No other entry is closed here, and every entry that was already marked stays as it was.
- **New findings, not entered in `issues.md`:**
  - The retrospectives of epics 1 to 4 were never run. `sprint-status.yaml` keeps all four as `optional` and `sprint-plan.md` says they are not planned; the epics are now marked `done` because every story in them is `done`. No retrospective is claimed.
  - Citations of the form `file:line` drift when a document gets an addendum: the line for the Windows clone step in `docs/statustabell.md` moved from 74 to 79 between the investigation and this check. `docs/bmad-gjennomforing.md` therefore says its `qa-logg.md` lines are those of 2026-12-05; a reader of a later version should search for the text and not trust the number.
  - Why ISO weeks 39, 40 and 43 have no commits is not documented anywhere in the repository (`qa-logg.md` addendum of 2026-12-05, «Fordelingen av commits over tid»). No reason is written.
  - The prompts of the planning phase were not stored; only the session logs 985 to 990 and 993 to 999, 11 memlogs (brainstorming 1, brief 1, PRD 1, research 4, UX 2 and architecture 2, one each of UX and architecture in the archive; counted with `git ls-files`) and the archive exist (`qa-logg.md` addendum of 2026-12-05). No prompt text is reconstructed.
  - The final report of Story 4.4 (permalink check of 40 links) was given in chat and is not stored in the repository; the record in the QA log of 2026-12-05 is the only trace and names that source.
  - The deadline notes of 2026-12-05 in the PRD §12, the Product Brief §12 and the `epics.md` change log, and rows for the «Version 1 scope» notes in the change logs of the spine and `EXPERIENCE.md`, wait for the final fourth commit of Forbedring 1 (group G4), because a row needs the full hash of the build commits and no row may carry a placeholder.

## Deferred from: code review of spec-improvement-1-documentation-and-traceability (2026-12-05)

- Tests that resolve every relative link and anchor in `docs/README.md`, `docs/bmad-gjennomforing.md` and `.logs/mounia-03/issues.md` (reuse `anchors_of` and the symlink guard of `tests/test_readme.py:171`), check that each «Linje N» of the manual round is an open line, and check the 215 and 50 counts. The frozen boundaries of the spec exclude changes to tests; next improvement phase. Severity medium.
- A test that an epic marked `done` in `sprint-status.yaml` has every story `done` (`tests/test_traceability.py` reads only story lines). Data is correct today. Severity low.
- `sprint-plan.md` says a Windows x64 PC is available on 2026-11-25 and 2026-12-07; README and `issues.md` say the group has none. Pre-existing difference, not caused by this change. Severity low.

## Updates 2026-12-06 (Forbedring 2)

- **Built:** the query that stalls after the connection is made (Story 4.4 point, Edge Case Hunter, NFR-10): `statement_timeout` of 30 000 ms in `DATABASE_STATEMENT_TIMEOUT_MS` and `database_config` in `src/prognose/env.py`, with a `pg_sleep` test in `tests/test_error_pages.py` and a test of the option in `tests/test_settings.py`.
- **Built:** the tests of the Forbedring 1 section that resolve the relative links and anchors of `docs/README.md`, `docs/bmad-gjennomforing.md` and `.logs/mounia-03/issues.md` (also `docs/statustabell.md`), and that an epic marked `done` has only `done` stories: `tests/test_links_and_status.py`. The checks of the «Linje N» lines of the manual round and of the 215 and 50 counts in that section are not built.
- **Still open:** `data/measure_nfr8.py` has not run end to end (no database was created or dropped, no new figures); `CompanySettings` has no range constraint at database level (accepted limitation, no migration, a test pins today's behavior); the Windows line of `sprint-plan.md` is only annotated with a dated note, its original dates are unchanged.
- **Update later 2026-12-06:** `data/measure_nfr8.py` was run end to end on commit `c78382b1da76372be56146982d7cdbba024ada86` (a separate database, dropped afterwards; the development database untouched): overview median 27 ms (max 51 ms), product screen 29 ms (30 ms), settings save and reload 34 ms (39 ms), 50 products of 104 weeks, server only. The point «has not run end to end» above is therefore closed; the browser time on the final commit is still not measured (manual round).
- **Update 2026-12-06, manual round (user, Safari on the Mac and Excel):** the scroll hint passed at 320 × 800 and 1366 × 800; the sideways movement was seen alike on the product overview and on a reference page at 820 × 1180, which points to Safari and not to the app, but the cause is not confirmed (320 px and the history conditions were not checked separately); NFR-8 in Safari with 50 products read 86, 199 and 130 ms (navigation time, one measurement each); the Excel summary read 483 of 483. Not done: the tests of the «Linje N» lines and of the 215/50 counts, a login attempt limit (no PRD requirement), a range constraint on `CompanySettings` (accepted, no migration), and the grid contrast (accepted exception).

## Deferred from: code review of spec-improvement-3-readme-for-ikke-tekniske-lesere.md (2026-12-07)

- source_spec: `_bmad-output/implementation-artifacts/spec-improvement-3-readme-for-ikke-tekniske-lesere.md`
  summary: Nowhere does the README explain how to physically open a Terminal window on macOS or a PowerShell window on Windows for a reader who has never done it; the top only explains what to do once one is open.
  evidence: Blind Hunter, review pass 2026-12-07 (Review Triage Log row 3), verified true both before and after this spec's rewrite. Pre-existing, not caused by this change: the spec's Intent scoped itself to "paste into Terminal" clarity (the recognition failure of SM-2 test 1), not to terminal discovery, which DR-1 and the sensor guide both treat as a baseline assumption like installing Git/uv/Docker Desktop. If true and built, this would be medium severity for the stated non-technical-reader goal.
