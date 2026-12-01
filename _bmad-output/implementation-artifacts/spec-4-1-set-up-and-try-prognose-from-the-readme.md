---
title: 'Story 4.1: Set up and try Prognose from the README'
type: 'feature'
created: '2026-12-01'
baseline_commit: '04387b51c4bd06120640aeb125213b2aa63f3c96'
status: 'done'
route: 'dispatch'
review_loop_iteration: 0
context: ['{project-root}/_bmad-output/implementation-artifacts/epic-4-context.md']
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The README explains the local start, the logins, the settings and the tests, but not what Prognose is for, what it leaves out and why, how long the setup takes, what can go wrong, how to try it (UJ-1), which products show which rule, which screens were tested, what the folders and `issues.md` are, or what the limitations are. It has no screenshots. The examiner guidelines (criteria 1, 2 and 6) and the PRD (DR-1, DR-2, DR-4, DR-7, DR-9, DR-10, SM-2) require all of this, and a README gap is a README defect.

**Approach:** Rewrite the README in the order DR-1 gives: start commands, logins and «not published» at the top, then purpose with three screenshots, scope, keys and secrets, prerequisites with the measured time, setup with fixes, «Prøv selv», the test product table, tests, tested screens, folders and documents, issue list, limitations. Every claim is taken from a source or measured in this story, and a new test (`tests/test_readme.py`) keeps links, commands, logins, the product table and the folder list in step with the repository.

## Boundaries & Constraints

**Always:**
- Sources read 2026-12-01: epics.md Story 4.1 and Epic 4, `epic-4-context.md`, PRD (DR-1, DR-2, DR-4, DR-9, DR-10, SM-2, NFR-1 to NFR-3, FR-7, R-8, §11), the architecture spine (AD-13, AD-14, Platforms), EXPERIENCE.md (UJ-1), the Product Brief and the teacher's feedback on it, `avklaring-publisering-2026-11-19.md`, `sensorveiledning` findings in the QA log (2026-11-30), `issues.md`, `deferred-work.md`, Docker's Windows requirements page (fetched 2026-12-01). Not verified: the teacher's feedback on the brief exists only as the file in the repository; the examiner guidelines are the PDF in `docs/`, not re-read word for word here.
- The README is Norwegian; this spec and the code comments are English. Existing README text that tests read (the five commands, the «Tester» block, the passwords, the `load_seed` sentence of the empty product list) keeps its meaning.
- Top of the README, right under the title: what the app is in one sentence, the five commands from the clone to a logged-in company (or a link to them), a link to the logins, and that version 1 is not published because the teacher's clarification of 2026-11-19 says the app may run locally (D-1, DR-10).
- Purpose and scope: what Prognose does and for whom; three screenshots (login page, product overview, product screen of Strøsand 25 kg) made from the real app with the seed data and the default settings, in `docs/skjermbilder/`, with alt text; no recording (optional, not made). Scope: only module 4.1 «Prognoser og Demand Management» of «KI-støttet MRP II»; bills of materials, production planning, other modules and supplier integrations are out; link to `brief.md` §1 and §8, and the teacher's own words «Avgrensningen er klok» from `tilbakemelding-product-brief.md`, called the teacher's assessment, not an approval. Proposal: the README says the Product Brief is the basis, because the group's proposal is not in the repository (decided 2026-12-01).
- Prerequisites: Git, uv and Docker Desktop with the minimum and the tested version of each (uv 0.12.13, Docker Desktop 4.99.0 with Compose v5.7.0, read from this machine), uv installs Python 3.13 and Compose runs PostgreSQL 18.7; platforms as the spine says; Windows adds WSL 2.1.5 or later, 8 GB RAM, hardware virtualization and the editions Docker names (Pro, Enterprise, Education), with the fix when Docker Desktop does not start. The README notes that Docker supports only Windows versions in Microsoft's servicing, and that Windows 10 22H2 is past it; the spine's platform row is not changed here (a proposal in `issues.md`, the user decides).
- Setup time: measured from a fresh `git clone` on macOS 15.6.1 (Apple M1) and written with its date. Time to install uv and Docker Desktop and Docker Desktop's download size were not measured (Story 1.3); the README says so. The first start downloads the PostgreSQL image (167 MB, 17 s when measured 2026-11-17) and needs a network. The 15-minute target is stated as «once the prerequisites are installed». Windows with Docker Desktop is untested (D-3); the README and the QA log say so.
- Setup section: install links, the commands (same in Terminal and PowerShell), start and stop of the app and the database (`docker compose stop`, `down`, `down -v`), how the secret is created, fixes for Docker not started, port 15432 in use, port 8000 in use, `DisallowedHost`. A short part «Har du allerede PostgreSQL 18?» sets `DATABASE_URL` and says that path is tested only by the Windows job in GitHub Actions (decided 2026-12-01). Each fix is reproduced or marked not reproduced.
- Test companies: both logins in one table, the generator and load commands, `--reset` and what it resets (settings and adjustments). «Nøkler og hemmeligheter» comes before the setup and says no API key, paid service or account, every `.env.example` variable optional, `.secret_key` made by `load_seed` and ignored by Git, database without password on 127.0.0.1, the optional language model needs no key.
- «Prøv selv» has 5 to 10 steps that follow UJ-1; step 1 checks the settings bar against the defaults and says how to set them back; the E8 product (10025) shows «Grunnprognose: 41,0 → 21,3» when unusual weeks are switched off. A table lists the test products with the rule, warning or confidence label and the E-n of each, taken from the workbook and `data/README.md`. Each value is checked by the new test against the answer key or the rendered page.
- Tests section: the three commands, the expected result, the CI link. Tested screens: only what the QA log records, each marked real device or responsive view, with the OS and browser versions it gives; untested things are listed as untested. The phone test is an optional step for a private network.
- Phone test (AD-13, user approved 2026-12-01): start with `runserver --insecure <PROGNOSE_LAN_HOST>:8000`, not `0.0.0.0`; `.env.example`, the README and AD-13 say the same, and the spine's change log gets a row (reason, hash). The `DisallowedHost` explanation stays.
- Folders and documents: every top-level directory and file (`_bmad`, `_bmad-output`, `.claude`, `.github`, `.impeccable`, `.logs`, `data`, `docs`, `reference`, `src`, `tests`, `compose.yaml`, `pyproject.toml`, `uv.lock`, `.env.example`, `CLAUDE.md`, `.python-version`, `.gitattributes`, `.gitignore`) has a line; links to the PRD, spine, `epics.md`, the logs, the AI steering log, the QA log and the status table. `docs/DESIGN.md` is a symbolic link, so the README links the real path under `_bmad-output/`. The repository has no license file; the README says so (the root rule limits what may stand there, it does not require a license).
- Issue list: a section links `.logs/mounia-03/issues.md` and explains the line format, the link to the session log, `[x]` with date and fix, never deleting lines, and that defects in AI-generated code or text are also in the QA log; GitHub Issues is not used because the guidelines accept issues or an equivalent.
- Limitations: the trend lag (weeks 2 and 3 equal week 1, FR-7), R-8's assumptions, the project-defined rules (PRD §11), the Should items not built so far (FR-9 seasonal adjustment and the rest of Epics 5 to 8 stay unbuilt until built; Story 4.4 lists them finally), and the untested platforms.
- The QA log records the setup run: date, OS, uv and Docker versions, times per command, and the checks of the README (links, commands, fixes). Each review fix is its own commit after the build commit (DR-7, AI steering log 56). No test asserts a short substring against a whole page or depends on the clock (AI steering log 57, 59).
- Included from `issues.md` and `deferred-work.md`: the AD-13 amendment; README explains `load_seed` and `--reset` for a company without products (the Message Catalogue sentence is not changed); the table of test products; the real `DESIGN.md` link; Windows version proposal recorded; the open point on PR #69 is closed with `04387b5` and green CI on `main` (1856 passed).

**Never:**
- No change to the app code, the core, the templates, the migrations, the dependencies or the workflows. No claim that was not read, measured or tested; no invented timing, size or version. No recording, no license file, no GitHub Issues. No platform change in the spine. No `docker compose down -v`, `load_seed --reset` or other deletion on the working database: screenshots and the setup run use a separate database or a fresh clone.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|----------|--------------|---------------------------|----------------|
| Fresh clone | The five README commands on macOS | Logged in as 1001 within 15 minutes, time written with date | Not run = not claimed |
| Docker not started | `docker compose up -d --wait` | README names the message and the fix (start Docker Desktop, then the command again) | Marked not reproduced if not run |
| Port in use | 15432 or 8000 taken | README gives the message and the fix | Reproduced for 8000 |
| README link | Any relative link or anchor | Resolves to a file or heading in the repository | Test fails |
| Product table | A row's product, label or E-n | Matches the workbook and the seed files | Test fails |
| Personal data | README, screenshots' text, `.env.example` | No e-mail, local path or secret | Test fails |
| Existing tests | Commands, passwords, `load_seed` sentence | Still found by their tests | Test fails |

</frozen-after-approval>

## Code Map

- `README.md` -- the whole story; existing blocks read by `tests/test_ci_workflow.py` («Tester» code block, Windows commands), `tests/test_seed_data.py` (passwords), `tests/test_product_list.py` (the `load_seed` command)
- `.env.example` -- phone-test start command (AD-13)
- `_bmad-output/planning-artifacts/architecture/architecture-G40-lyamouri-2026-11-17/ARCHITECTURE-SPINE.md` -- AD-13 line 169 and the change log (row after 2026-11-23)
- `data/README.md` -- product tables the README links; `reference/reference-examples.xlsx` sheet `products`, read by `reference/answer_key_reader.py`
- `docs/statustabell.md` -- DR-10 row says 4.1 puts it in the README
- `docs/qa-logg.md`, `docs/arbeidslogg.md`, `docs/ki-styringslogg.md`, `.logs/mounia-03/issues.md`, `deferred-work.md`, `sprint-status.yaml` -- records
- `.github/workflows/windows-setup.yml` -- the `DATABASE_URL` path without Docker; not changed

## Tasks & Acceptance

**Execution:**
- [x] `docs/skjermbilder/` -- three PNG screenshots from a separate database, with headless Chrome -- DR-1
- [x] `README.md` -- rewrite in DR-1 order with the content above -- DR-1, DR-2, DR-4, DR-10, SM-2, NFR-1, NFR-3
- [x] `.env.example`, ARCHITECTURE-SPINE.md -- AD-13 start command and change log row -- approved deferred point
- [x] `tests/test_readme.py` -- links and anchors, folder list, product table against the workbook, «Prøv selv» values, no personal data or local paths, phone-test command -- DR-1, DR-2, NFR-2, NFR-4
- [ ] `docs/qa-logg.md` and the other records -- setup run, README checks, deviations, review triage -- DR-9

**Acceptance Criteria:**
- Given the README, when it is opened, then the top has the commands, the login link and «not published» with its reason, and the sections of DR-1 follow in the order above.
- Given a fresh clone on macOS, when only the README is followed, then a test company is logged in within 15 minutes and the QA log holds the measured time, versions and date.
- Given the README links, when `tests/test_readme.py` runs, then every link, anchor, folder and product row resolves.
- Given the whole story, when it ends, then no unmeasured or untested thing is stated as measured or tested.

## Implementation Notes

Planning notes for the build (2026-12-01, main session; the dispatch stays bare, so everything the build needs is here):

- **Scope of the build:** the files in Tasks above, plus the three records the measurements feed: write raw numbers (times, versions, messages, what was reproduced and what not) under «Build measurements» below. The main session writes the QA log, work log, AI steering log, session log, `issues.md`, `deferred-work.md`, the status table and the sprint status from your report, so do not edit those. No commit, no push, no remote operation; the main session commits after reading your diff.
- **Environment:** macOS, zsh. `docker` is not on PATH in this shell: run `export PATH="$HOME/.docker/bin:$PATH"` first (the README's own fix). The working database is the container `g40-lyamouri-db-1` on 127.0.0.1:15432 with the user's test data: never run `down -v`, `load_seed --reset` or any delete against it. The user approved `docker compose stop` of it for the fresh-clone run, and that you start it again with `docker compose up -d --wait` afterwards; check that it is healthy at the end.
- **Temp files** go in the scratchpad directory of this session (outside the repository), not in `/tmp` and not in the repository. Read nothing outside the project except tool output and the scratchpad.
- **Fresh-clone run:** `git clone https://github.com/IBE160-2026/G40-lyamouri.git` of `main` into a scratchpad folder whose name is not `G40-lyamouri` (so Compose makes its own project), stop the working database first, time each of the five README commands and the total from the start of `git clone` to a logged-in `1001` (log in with `curl` and the CSRF token), then `docker compose down -v` in the clone only, delete the clone and restart the working database. `main` has the same five commands as this branch, and the final run on the pushed branch is the main session's. Record uv, Docker Desktop, Compose and macOS versions from the tools. The image was already local, so do not claim a download time: the download figure comes from the QA log (167 MB, 17 s, 2026-11-17).
- **Fixes to reproduce when it is safe:** port 8000 in use (start something on 8000, then `runserver`), the database not started (with the clone's database stopped: the app's own 503 page and the `migrate` error), port 15432 in use (the clone's start while the working database runs: Compose's message). Docker Desktop not running cannot be reproduced without quitting it: write the fix from Docker's documentation and mark it not reproduced in the measurements.
- **Screenshots:** make a separate database on the same server (`docker exec g40-lyamouri-db-1 psql -U prognose -d postgres -c "create database prognose_shots"`), point `DATABASE_URL` at it for `migrate` and `load_seed`, render the three pages with Django's test client logged in as 1001 (login page logged out), inline the real `app.css` into the saved HTML, and capture with headless Chrome from `/Applications/Google Chrome.app` (`--headless=old --screenshot`, 1366 px wide for the overview and the product screen, 820 px for the login page if 1366 leaves it mostly empty). The product screen is Strøsand 25 kg (10012). Default settings. Drop the database afterwards. Keep each PNG small (under 300 KB) and look at each one before you keep it.
- **Tests:** `tests/test_readme.py` follows the style of `tests/test_ci_workflow.py`. Read the answer key through `reference/answer_key_reader.py`; no expected number is typed into the test. No assertion of a short string against a whole page, none that depends on the clock or on random tokens. Run `uv run pytest`, `uv run ruff check`, `uv run ruff format --check` and `uv run python src/manage.py makemigrations --check` at the end, and run the new tests five times.
- **README facts to get from the repository, not from memory:** tested screens and devices from `docs/qa-logg.md`, versions from tool output, product labels from the workbook, E-numbers from `data/README.md`, the links' targets from the file system. Where a source is missing, say so in the README instead of filling the gap.

### Manual tests (2026-12-01, user)

README and the three screenshots render on GitHub (tables, anchors, links); the phone test with `runserver --insecure <PROGNOSE_LAN_HOST>:8000` logged in and showed the overview on the real iPhone 13 (iOS 27.0.1), and Safari on the Mac could not open `127.0.0.1:8000`. The optional independent README test was not done: the user accepted the clone test that Claude Code ran, so SM-2 is confirmed by that run only (QA log, `issues.md`, README). CI run 46707435086 on `c409328`: 1881 passed.

### Build measurements

Raw numbers from the build (2026-12-01, macOS 15.6.1 24G90, Apple M1; uv 0.12.13; Docker Desktop 4.99.0, Docker 29.9.3, Compose v5.7.0; Git 2.39.5 Apple Git-154; Chrome 120.0.6099.234). Working database stopped for the run with `docker compose stop` and started again with `docker compose up -d --wait` (healthy; the volume `g40-lyamouri_pgdata` untouched, 2 companies still there).

- **Fresh-clone run** (`git clone` of `main` at `04387b5` into a scratchpad folder `prognose-fresh`, so Compose made its own project; image `postgres:18.7` already local; `UV_CACHE_DIR` pointed at an empty folder so uv fetched the packages; Python 3.13.15 already on the machine from python.org, so no Python download): `git clone` 1.274 s; `docker compose up -d --wait` 2.911 s (fresh volume, first-start setup); `uv sync --locked` 0.898 s; `migrate` 2.887 s; `load_seed` 0.410 s (message: «Lagde .secret_key med en ny hemmelig nøkkel.», «Lastet 2 bedrifter med 62 produkter og 5016 salgsuker.»); `runserver --insecure` answered within 4 s. Login as 1001 with `curl` and the CSRF token: POST `/` gave 302 to `/produkter/`, then 200 with the title «Produktoversikt – Prognose». Wall clock from the start of `git clone` to the login: 30 s (commands alone 8.38 s; the rest is the pauses between tool calls). The image download is not measured (QA log: 167 MB, 17 s on 2026-11-17). Time to install uv and Docker Desktop and Docker Desktop's download size: not measured.
- **Reproduced:** port 15432 in use (a copy of `compose.yaml` in another folder while the working database ran): `Bind for 127.0.0.1:15432 failed: port is already allocated`. Port 8000 in use (second `runserver` while one ran): `Error: That port is already in use.`, exit 1; `runserver --insecure 8001` then answers 200. Database stopped: the app answered 503 with «Prognose får ikke kontakt med databasen» and `migrate` ended with `django.db.utils.OperationalError: connection failed: connection to server at "127.0.0.1", port 15432 failed: could not receive data from server: Connection refused`; after `docker compose up -d --wait` the same page answered 200 again. `DisallowedHost` (a request with `Host: 192.168.1.20:8000`, DEBUG off): status 400 with the Norwegian page «Noe gikk galt, og siden kunne ikke vises»; the terminal log holds `DisallowedHost: Invalid HTTP_HOST header`. So the old README sentence «viser Django `DisallowedHost`» was only true of the log. `docker` not on PATH (`env -i … zsh -c 'docker compose up -d --wait'`): `zsh:1: command not found: docker`.
- **Not reproduced:** Docker Desktop not running (needs quitting it). With `DOCKER_HOST` set to a missing socket Compose said `failed to connect to the docker API at unix:///nonexistent/docker.sock; check if the path is correct and if the daemon is running: dial unix …: connect: no such file or directory`; the README quotes the start of that message and says it was not made with Docker Desktop quit. Windows fixes (WSL update, virtualization) come from Docker's page (fetched 2026-12-01) and were not run.
- **Phone-test command** (AD-13): with `PROGNOSE_LAN_HOST` set to this machine's private address and `runserver --insecure <that address>:8000`, `http://<address>:8000/` answered 200 and `http://127.0.0.1:8000/` got no answer (the server listens only on that address). No address is written in any file.
- **Docker's Windows page** (fetched 2026-12-01): Windows 10 22H2 (build 19045) or Windows 11 23H2 (build 22631) or higher, Enterprise, Pro or Education (Home not listed); WSL 2.1.5 or later; 8 GB RAM; hardware virtualization in BIOS/UEFI; Docker supports Docker Desktop only on Windows versions still in Microsoft's servicing.
- **Screenshots:** separate database `prognose_shots` on the working server (dropped afterwards; the working database untouched), `migrate` and `load_seed` with `DATABASE_URL`, pages rendered with Django's test client (login page logged out; overview and 10012 logged in as 1001), stylesheet and script inlined (the script at the end of `<body>`, because an inline script without `defer` ran before the page existed and left «Lagre» visible), Chrome 120 `--headless=old --virtual-time-budget=3000`: `innlogging.png` 820 × 700, 29 151 bytes; `produktoversikt.png` 1366 × 900, 188 426 bytes; `produktskjerm-strosand-25-kg.png` 1366 × 1100, 274 111 bytes. Each was looked at: no personal data, only «Testbedrift A» and the seed products; the chart opens at the newest weeks and the forecast.
- **Cleanup:** scratchpad clone, uv cache and the portcheck folder deleted; clone's volume removed with `down -v` in the clone only; `.secret_key` of the working folder untouched.

## Spec Change Log

## Review Triage Log

Review pass 1, 2026-12-01, on the diff `04387b5..5b8ca3a` (build commit `5b8ca3a`). Three read-only subagents, no skill, no children: Blind Hunter (BH, 20 findings; floor N = 10), Edge Case Hunter (EC, 18 findings) and Verification Gap (VG, no gap findings, 5 other notes). The checksum of all tracked files was `4b3b55b9df7339c5` before and after, and `git status` was unchanged. No finding was `intent_gap` or `bad_spec`, so there was no loopback (`review_loop_iteration` stays 0). Patches went to the build subagent in one message of ten groups, one commit per group; every fix commit follows the build commit. Test result after the fixes: 1881 passed, Ruff clean, `makemigrations --check` clean, `tests/test_readme.py` 5 of 5 runs passed.

Review pass 2, 2026-12-01, on the diff `04387b5..878b378`: Acceptance Auditor (AA, 6 findings; the fourth layer of `bmad-code-review`, which the build flow lacks, run on the user's wish to follow BMAD) with the same read-only rule (checksum `251dbc0d4a06d465` before and after). Rows 30 to 35. Test result after these fixes: see the QA log.

| # | Layer | Finding | Verdict and evidence | Route | Commit |
|---|---|---|---|---|---|
| 1 | BH-1 | The spec holds the full scratchpad path with the account name | medium: `git grep` for an absolute home or temp path found one file, this one (NFR-4). The fix edits Implementation Notes only; it is the one finding whose fix edits this spec, accepted because it removes a privacy leak, not because the code differs | patch | `c2d760a` |
| 2 | BH-2, EC-15, EC-18 | README cites QA log entries and an `issues.md` proposal that do not exist at the build commit | medium at that commit: the records were the last open task; closed by the records commit | patch (records) | records commit (see QA log) |
| 3 | BH-3 | README no longer says the Windows job runs on Windows Server 2025 | low: the old text had it (`git show 04387b5:README.md`) | patch | `3d897ab` |
| 4 | BH-4 | README calls Windows 10 22H2 supported and past servicing | low: two statements without a verdict | patch | `3d897ab` |
| 5 | BH-5 | «Docker lister ikke Windows Home» is thin | low: a second fetch of Docker's page shows the edition lists name Pro, Enterprise and Education while the same page says Home runs Linux containers | patch | `3d897ab` |
| 6 | BH-6, EC-10 | «8,4 s» does not say what it covers; one run | low: 1,274 + 2,911 + 0,898 + 2,887 + 0,410 = 8,38 s, which is `git clone` plus four commands | patch | `a2966be` |
| 7 | BH-7 | Screenshots called «tatt av den ekte appen» | low-medium: they are rendered with Django's test client and captured in headless Chrome (build measurements) | patch | `a2966be` |
| 8 | BH-8, VG-4 | Alt texts hold figures no test ties to the app | medium: stale after a seed change | patch | `9a31982` |
| 9 | BH-9, EC-12 | The rewrite deleted tested behaviour text (no-script fallback, leftover value, `10,0`, confirmation variants, ten-minute session, «ikke bytt») | medium: present in `04387b5:README.md`, no reason to drop it | patch | `2f857e3` |
| 10 | BH-10, EC-13 | The macOS offline-start statement was deleted | medium: a tested result (QA log 2026-11-22) dropped | patch | `2f857e3` |
| 11 | BH-11 | «Minimum» versions equal the tested versions | low: the old README had the same figures | patch | `a2966be` |
| 12 | BH-12, EC-7 | The fix table has macOS messages while the setup is described for Windows too | low-medium | patch | `3d897ab` |
| 13 | BH-13, EC-9 | «Appen svarer bare på 127.0.0.1» contradicts the phone test | low: a true contradiction in two README places | patch | `3cb2907` |
| 14 | BH-14 | The 820 × 820 Safari shift sits only in a table cell | low: it is open in `issues.md` | patch | `2b30b32` |
| 15 | BH-15 | «Hver av dem dekkes av … (PRD §11)» is a blanket claim | low-medium: PRD §11 lists the rules, it does not show test coverage for each | patch | `a2966be` |
| 16 | BH-16 (part) | `len(expected) == 11`, `>= 3` and «seks av dem» type numbers the sources give | low: the spec says no expected number typed | patch | `aaaa7c9` |
| 17 | BH-16 (rest), EC-2, EC-3, EC-4, EC-6 | Coupled imports, regex on HTML, singular wording, `IndexError`, `StopIteration`, `KeyError` instead of a message | false/low: the same imports and HTML reads are the project pattern, and these tests fail loudly on a changed README, which is their purpose | reject | – |
| 18 | BH-17 | The issue-list test pins one folder and one line format | low: the format is the README's own rule (DR-7), and the README names one member | reject | – |
| 19 | BH-18 | No substitute for the missing proposal; the teacher's quote is published | false: the user decided on 2026-12-01 that the brief is the basis, and the acceptance criterion asks for the quote | reject | – |
| 20 | BH-19, VG-1, VG-2, EC-14 | Placeholder hashes in two change logs; the `epics.md` row is out of order | medium: the placeholders were to be filled, and the row sat between 2026-11-21 and 2026-11-23 rows | patch | `878b378` |
| 21 | BH-20 | No licence terms; no cleanup after «Prøv selv»; DB state for pytest | false: the licence was decided (none; PRD DR-2 limits what may stand in the root), and «Tester» says to start the database first | reject | – |
| 22 | EC-1 | The screenshot-folder test fails when `.DS_Store` appears | medium: Finder creates it on this user's Mac | patch | `9d4673a` |
| 23 | EC-5 | The link check misses `..`, reference links, HTML images | low: the README uses none, and adding branches for them is more than a direct correction | reject | – |
| 24 | EC-8 | Firewall step for the phone test | low: advice the group has not tested; the README adds no untested claim | reject | – |
| 25 | EC-11 | Stopping «Prøv selv» midway leaves other numbers | low: step 1 already says how to reset | reject | – |
| 26 | EC-16 | Versions credited to tests that did not report them | false: QA log line 2207 records macOS 15.6.1, Safari 18.6 and iOS 27.0.1 for Story 3.1, and the README row does not name Story 3.2 for iOS | reject | – |
| 27 | EC-17 | The iPhone row understates what the QA log records | low: iOS 27.0.1 is recorded for Stories 1.8 and 2.9 (lines 957 and 1368; the section of line 1368 is Story 2.9, not 2.7) | patch | `2b30b32` |
| 28 | VG-3 | The `epics.md` AD-13 summary is read by no test | low: static text in one place | reject | – |
| 29 | VG-5 | «Svarer ikke lenger på 127.0.0.1» has no automated check | low: runtime socket behaviour, measured by hand in the build (curl, both addresses) | reject | – |
| 30 | AA-1 | The reason for the narrow scope is only a quote («Avgrensningen er klok.») | medium: acceptance criterion 2 asks for the reason in the teacher's own words, and the feedback file continues «Det gjør et vanskelig forslag mulig å gjennomføre for én person.» | patch | `7f61f1b` |
| 31 | AA-2 | The tested-screens table names neither the iPad nor the Android size | medium: the criterion asks for them; the QA log records 820 × 1180, 390 × 844, 360 × 800 and 320 × 640 (lines 1187, 1275). The «Android» label for 360 × 800 comes from the project's own test-size plan (`EXPERIENCE.md`, `epics.md`), not from the QA log | patch | `b995143` |
| 32 | AA-3 | «Databasen er ikke startet» is marked reproduced for `load_seed`, which was not run | low-medium: build measurements hold only the app's 503 page and `migrate` | patch | `8142c25` |
| 33 | AA-4 | Step 8 says every product in the table below has a workbook example; the second table has none | low: the README contradicts itself | patch | `8142c25` |
| 34 | AA-5 | Several fix commits bundle findings, so they are not «one commit per fix» | false as a deviation, judged: each bundle has one root cause (README wording stronger than the evidence; Windows statements; content deleted by the rewrite), the project rule and the user's instruction allow one commit for one root cause, and history is not rewritten. Reported to the user as a judgment call | reject | – |
| 35 | AA-6 | The PNG privacy test greps compressed bytes and cannot see rendered text | low: text in an image cannot be tested without OCR; the three screenshots were looked at by hand (build and main session) and show only synthetic data | reject | – |

## Design Notes

- **Spec length:** about 3 400 tokens, above the 1 600 limit, as with Stories 3.1 to 3.3. The goal is one (the README); the length is the 12 README parts of DR-1 and the sources each part is checked against. Splitting the README across stories would leave a README that fails the guidelines in between.
- **Defaults taken without asking:** no recording; no license file (the PRD limits what may stand in the root); the Message Catalogue sentence for a company without products stays; Windows minimum versions are a proposal only.

## Verification

**Commands:**
- `uv run pytest` -- expected: all pass, none skipped
- `uv run ruff check` and `uv run ruff format --check` -- expected: clean
- `uv run python src/manage.py makemigrations --check` -- expected: no changes

**Manual checks:**
- The README rendered on GitHub (links, images); the fresh-clone run on macOS; the screenshots contain no personal data.
