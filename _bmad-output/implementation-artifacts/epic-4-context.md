# Epic 4 Context: Ready for the examiner

<!-- Compiled from planning artifacts. Edit freely. Regenerate with compile-epic-context if planning docs change. -->

## Goal

Let the examiner install Prognose from the README on macOS or Windows within 15 minutes once the prerequisites are installed, follow «Prøv selv», compare the results with the reference spreadsheet and trace every requirement to its stories and tests. The final commit passes every check. The epic runs after Epic 3 and before any Should work (M4); its stories 4.1 to 4.3 are Must.

## Stories

- Story 4.1: Set up and try Prognose from the README
- Story 4.2: Check the confidence label with real readers and review the finished design
- Story 4.3: Make the process traceable for the examiner
- Story 4.4: Check the final commit before submission

## Requirements & Constraints

- **README (DR-1):** right under the title, how to start Prognose locally with the commands from the clone to a logged-in test company, and that version 1 is not published, with the reason. It also covers what Prognose does and for whom (screenshots of the login page, the product overview and the product screen are Must; a recording of at most 2 minutes is optional), the prerequisites with minimum versions, setup on macOS and Windows with fixes for the likeliest errors, the test companies' logins, the data commands and the reset, «Nøkler og hemmeligheter», «Prøv selv» (5 to 10 steps following UJ-1, E8 for step 4), a table of the test products, the test commands with the expected result, the tested screens and browsers (real device or responsive view), the folder overview, the limitations and any Should item not built.
- **Repository (DR-2):** every top-level folder is explained, including the BMAD and Claude Code folders; the root holds only the README, a license and configuration files; `.env.example` lists only optional variables; one formatter and one linter pass on the submitted commit.
- **Seed and reset (DR-4):** `load_seed` never deletes or overwrites on its own; only the confirmed `--reset` does, and it also resets the settings and adjustments.
- **No publishing (DR-10, D-1):** the teacher's clarification of 2026-11-19 says the app may run locally, but the README must say how to start it and which API keys are needed (none).
- **Setup time (SM-2, D-3):** at most 15 minutes from the clone to a logged-in test company once the prerequisites are installed, confirmed by a run on macOS; Windows with Docker Desktop cannot be tested (no PC), and the README and the status table say so.
- **QA log (DR-9):** every run is recorded with the date, the operating system, the tool versions and the time taken. Nothing is listed as tested that was not.
- **Examiner guidelines:** criterion 1 (workflow, `issues.md` as the issue list), criterion 2 (scope against the proposal and the chosen task) and criterion 6 (README and runnability) are read in the original guideline, which the repository holds only as a PDF in `docs/`.
- **Privacy (NFR-4):** no personal data, local paths or secrets in any file, screenshot or log.

## Technical Decisions

- **AD-13:** one local run mode; configuration is environment variables only, with an optional `.env`; the phone test needs `PROGNOSE_LAN_HOST`. Changing the phone-test start command needs the user's approval and a row in the spine's change log.
- **Commands:** the same five commands on macOS Terminal and Windows PowerShell, run through `uv run`, with `uv sync --locked`.
- **DESIGN.md:** `docs/DESIGN.md` is a symbolic link, so the README links the real path under `_bmad-output/`.

## Cross-Story Dependencies

- Story 4.1 follows Epic 3, so «Prøv selv» can use the settings page and the unusual-weeks switch (E8: 41,0 → 21,3).
- Story 4.2 (readers, finish review, manual checklist) and Story 4.3 (logs, status table, brief changes) come next; Story 4.4 checks the final state, including the setup run on the last commit.
- Several deferred points are routed here: the AD-13 phone-test start command, the Windows minimum versions, the `load_seed --reset` hint for a company without products, the link to the test product table in `data/README.md`, and the link from the README to the real `DESIGN.md` path.
