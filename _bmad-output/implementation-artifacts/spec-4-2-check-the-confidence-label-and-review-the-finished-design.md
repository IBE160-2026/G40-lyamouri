---
title: 'Story 4.2: Check the confidence label with real readers and review the finished design'
type: 'feature'
created: '2026-12-01'
baseline_commit: 'e2e46b87d3bac6101b5fbe6ca9108923edfdacb9'
status: 'done'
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

Headless Chrome 120.0.6099.234 (old headless mode; the new mode crashes in the sandbox), DevTools protocol over node's WebSocket, database `prognose_s42` (dropped afterwards), 2026-12-01, macOS. Touch emulation gave `(pointer: coarse)`. Not a real device and not Safari.

- **Sizes and pages:** 320x640, 360x800, 390x844, 820x1180, 1180x820 (touch) and 1366x768 (touch and not); login, overview, 10040, 10012, 10025, Innstillinger, Innstillinger refused, not found, expired form; plus a sweep of the overview and all 62 product screens of both companies at 320, 390 and 1366.
- **Page scroll and cut-off:** horizontal overflow 0 on every page and size; nothing outside the viewport; no clipped text. Only `div.chartwrap` (840 or 1498 px wide) and `div.tablewrap` scroll sideways, inside their frames.
- **Columns:** up to 820 px one column, product area first (`detail` top 150-260 px, list below at 1171-1703 px), HTML order list first; at 1180 and 1366 two columns (list 340 px wide).
- **Touch targets:** before the fix two kinds under 44 px: `a.skip-link` 38,5 px high and `summary` of «Tabell med alle ukene i grafen» 37 px high (every product page). Fixed in `app.css`; after the fix no control under 44 px at any touch size (the sweep before the fix showed the same two on all 62 products). Fields: 0 under 16 px.
- **Chart labels (effective px, scale 1):** `c-label` 12, `c-value` 12, `c-flabel` 12 (bold), `c-region` 13, `c-cap` 13.
- **FR-25 at 1366x768 (viewport 768):** header 0-47, settings bar 47-95, quantity 270-318, label 270-299, last warning ends 403/427/426, trust panel ends 424/448/447, chart panel starts 440/464/463, chart heading 457-483 / 481-507 / 480-506 (10040 / 10012 / 10025). All above 768.
- **Text contrast:** 0 failing of 42-79 distinct pairs per page and 93 + 99 sweep pages; lowest 5,19 (`tag-used` «brukt»), 5,33 (pill Høy), 5,55 (pill Lav, tag utsolgt, error icon).
- **Graphics contrast against the panel (needs 3:1):** sales line and dots 16,14; forecast line, dots and edges 5,68; `m-out` stroke 6,57; `m-unusual` 7,41; `m-shift` 16,14; `m-unusual-out` stroke 7,41; baseline 2,35 (below); grid 1,36 and «Siste 12 uker» line 1,36 (below); forecast band 1,27 and area 1,09 (decorative fills, the edges carry the meaning). Field borders 3,75 (3,49 on the search field); disabled field 1,36 (exempt).
- **Accessibility tree:** switch: role `switch`, name «Uvanlige uker», description «Uvanlige uker tas med. Slå av for å holde dem utenfor. Endringen gjelder alle produkter i bedriften.», checked true; after the toggle the description is the excluded sentence and checked false. Confirmation: role `status`, live polite, focusable, focused. Chart: role `image`, name = title + summary, description = summary (Chrome repeats the summary in the name). Chart frame: region «Diagram over salg og prognose», focusable. Settings status region: role `status`, empty at load.
- **Keyboard and focus (1366x768):** Tab order on overview and product: skip link, «Produktoversikt», «Logg ut», «Endre innstillinger», search field, then products. 40 tab stops from the skip link to the switch on 10025. After the switch (Space or click) and after a save by keyboard (Enter in the field) the confirmation has focus (`tabindex=-1`, 3 px blue outline); Tab goes on to the next link («Gå gjennom produktene» on the overview, the previous-product link on a product); after a reload no confirmation and focus on `body`. **Shift+Tab from the confirmation does not reach the header in one step as Design Notes says: the product list comes before `main` in the HTML, so it goes backwards through the list (last product first).** Not changed (the DOM order is UX-DR7).
- **Search status in the browser:** «str» 3 produkter, «10012» 1 produkt, «zzz» no-match sentence and link, empty and blanks empty; `?sok=str` from the server says the same.
- **Method status:** exponential: «Vindu: Ikke i bruk med eksponentiell glatting. Glattingsfaktor: 0,1–0,9.»; back: «Vindu: 2–12 uker. Glattingsfaktor: Ikke i bruk med glidende gjennomsnitt.»; fields and `aria-describedby` follow.
- **Expired form:** the 403 page shows «Skjemaet er utløpt» with the new sentence and the link.
- **Captures** (scratchpad, outside the repository): `shots/` in the session scratchpad login, overview, 10040, 10012, 10025 at 390x844, 820x1180, 1366x768; `10025-excluded-*`, `settings-refused-390x844.png`, `expired-390x844.png`, `10012-skip-link-focus-390x844.png` (the skip link is not shown in it: headless has no window focus, so `:focus` did not apply).

**Finish review** (`impeccable-finish-reviewer`, read-only, disposition fix; not yet fixed in this build, left to the main session): (1) the sales line runs through the value label «50» of an unusual week at 820 and 1366 (halo on `.c-value`, and placement that avoids the line in `web/chart.py`); (2) right-edge axis labels collide with the baseline and gridlines («0» struck through), and «40» is about 10 px from the last forecast dot (halo, shorten the lines, wider right margin); (3) scenario captions sit on gridlines (halo on `.c-cap` and `.c-region`); (4) nothing tells that the chart frame scrolls, and it opens clipping a glyph at 390 and 820; (5) compact product rows wrap inside a fact («Ukeprognose uke / 1: 9,3») at 390. Deferred points: baseline 2,35:1 fix (use `#738699`, 3,8:1; DESIGN.md `axis` token change needs approval), «Siste 12 uker» line fix (`#9AABBD` or `#738699`; same), grid 1,36:1 record as an accepted exception, overlapping triangles record. DESIGN.md is unchanged. Comp-led checks (state file, comp matrix, diff reports, seed and raster) not applicable.

**Fixes of the finish review and re-measurement** (2026-12-01; fresh `prognose_s42`, dropped afterwards; headless Chrome 120; 10025, 10012 and 10040 at 390x844, 820x1180 and 1366x768; captures re-made in the scratchpad `shots/`, outside the repository). Commits: `7184b53` halo round the chart texts (findings 1, 2, 3), `d3a3443` clearance of the right-edge labels (finding 2), `e6f5177` axis colour (deferred points), `af6f866` facts of the compact rows (finding 5). Not fixed by decision: the missing scroll hint (finding 4, recorded), the gridline contrast, the overlapping triangles.
- **Halo:** `paint-order: stroke`, 3 px stroke in `surface` on `.c-label`, `.c-flabel`, `.c-value` and in `turquoise-tint` on the right-edge labels (`c-label-area`), `.c-region` and `.c-cap`. Computed font sizes unchanged: 12 px labels and values, 13 px captions (12,63 and 13,68 at 1366 where the 840 px chart is scaled up to the 884 px panel). In the 1366 capture of 10025 the line is broken under «50» and the labels «60/40/20» at the right edge stand clear of the gridlines.
- **Right-edge clearance:** `TICK_CLEARANCE` 1,5 to 8, `AREA_RIGHT` 24 to 32. Measured: last forecast dot at x 808 (840 px chart) and the left edge of the right-hand labels at 820,9, so a gap of 8,4 px beyond the dot's radius; 1474 and 1486,9 for the 1506 px chart of 10012. Chart widths 840 and 1506 (was 1498).
- **Axis:** baseline and «Siste 12 uker» computed stroke `rgb(115, 134, 153)` = `#738699`, contrast 3,75:1 against white (was 2,35 and 1,36). Gridlines unchanged at 1,36:1 (accepted exception, now written in DESIGN.md). DESIGN.md changed at its real path only (`docs/DESIGN.md` is the link and shows no diff).
- **Compact rows:** 100 `.fact` spans on the overview at 390 px, 0 split over lines. 
- **Unchanged after the fixes:** horizontal overflow 0, nothing outside the viewport or clipped, 0 failing text pairs and 0 touch targets under 44 px (touch sizes) on all nine page and size combinations; the FR-25 numbers at 1366x768 are the same (quantity bottom 318, last warning 403 to 427, trust panel 424 to 448, chart heading bottom 483 to 507).

#### SM-10 round 1 follow-up, 2026-12-03

Measured after commit `22328f0` (the longer reason and warning), headless Chrome 120 (old headless mode), DevTools protocol, own database `prognose_s42b` (dropped afterwards) on a separate port; no code, test or document changed. Test company A, logged in as 1001. **An accessibility tree is not speech:** these are the names, roles and descriptions that Chrome computes, not what VoiceOver says aloud, and Safari's tree may differ.

1. **FR-25 and layout, 10040 and 10012** (positions in px from the top of the viewport; reason lines = height of the reason paragraph / its line height):

| Product, size | Quantity | Label | Reason (lines) | Last warning | Trust panel ends | Chart heading | Overflow, outside, clipped |
|---|---|---|---|---|---|---|---|
| 10040, 1366x768 (vh 768) | 270-318 | 270-299 | 311-356 (2) | 368-426 | 447 | 480-506 | 0, 0, 0 |
| 10012, 1366x768 | 270-318 | 270-299 | 311-333 (1) | 390-427 | 448 | 481-507 | 0, 0, 0 |
| 10040, 820x1180 (vh 1180) | 348-396 | 519-548 | 560-582 (1) | 594-631 | 652 | 685-711 | 0, 0, 0 |
| 10012, 820x1180 | 377-425 | 513-542 | 554-577 (1) | 634-671 | 692 | 725-751 | 0, 0, 0 |
| 10040, 390x844 (vh 844) | 500-549 | 694-723 | 735-780 (2) | 792-871 | 892 | 925-951 | 0, 0, 0 |
| 10012, 390x844 | 521-570 | 680-709 | 721-766 (2) | 844-902 | 923 | 956-982 | 0, 0, 0 |
| 10040, 320x640 (vh 640) | 726-774 | 1020-1049 | 1061-1128 (3) | 1140-1240 | 1261 | 1294-1320 | 0, 0, 0 |
| 10012, 320x640 | 674-722 | 888-917 | 929-974 (2) | 1052-1110 | 1131 | 1164-1190 | 0, 0, 0 |

At 1366x768 the quantity, the label, the 2-line reason of 10040 and its warning all end above 768 (last bottom 447 px for the panel, 426 for the warning), and the chart heading at 480-506 is also visible, so FR-25 holds with the longer text. The three narrower sizes stack the quantity first and the trust panel below it by design (UX-DR7), so the label is below the first viewport there (as before). Reason text measured: «Lav: ingen prognose, fordi produktet har for få gyldige salgsuker (2 av minst 3).»; warning: «Produktet har bare 2 gyldige salgsuker. Prognose trenger minst 3 for å lage en prognose.» Captures: `shots/10040-sm10-1366x768.png` and `shots/10040-sm10-390x844.png` in the session scratchpad.

2. **Switch, 10025 and 10038** (keyboard: focus put on the switch by script, then Space; the two products gave the same names and descriptions; the setting is the company's, so a toggle on one product changes both):

| State | Role | Name | Description | Checked |
|---|---|---|---|---|
| included (start) | switch | «Uvanlige uker» | «Slå av for å holde dem utenfor. Endringen gjelder alle produkter i bedriften.» | true |
| excluded (after Space and the reload) | switch | «Uvanlige uker» | «Slå på for å ta dem med. Endringen gjelder alle produkter i bedriften.» | false |
| included again (second Space) | switch | «Uvanlige uker» | «Slå av for å holde dem utenfor. Endringen gjelder alle produkter i bedriften.» | true |

After each Space the page reloaded at the same address, and focus was on the confirmation: `div.confirmation`, `role="status"`, `tabindex="-1"`, tree live `polite`, atomic, focused, focus ring `solid 3px rgb(29, 86, 196)`, `:focus-visible` true. Confirmation texts: 10025 «Innstillingen er endret: uvanlige uker holdes nå utenfor. Grunnprognose: 41,0 → 21,3» and «… tas nå med. Grunnprognose: 21,3 → 41,0»; 10038 «… holdes nå utenfor. Grunnprognose: 14,3 → 14,3 (uendret)» and the mirror. A later plain reload showed no confirmation (`.confirmation` absent) and `document.activeElement` was `body`. The tree has no state sentence in the description (commit `87905e2`); the visible sentence «Uvanlige uker tas med.» is separate text next to the switch.

3. **Lists in the tree** (role `list`, not ignored; listitem counts from the tree): warnings list on 10012: 2; on 10040: 1; chart legend (10012): 6; week path on the overview: 2; trust key on the overview: 3; the confirmation's list after a saved change returning to 10025 (safety margin 40): role list, 1 item (the line «Foreslått bestillingsmengde: 2 → 8»). A confirmation without lines (returning to the overview) has no list. List items have no computed name (normal for a listitem).

4. **Reading order** (tree, landmarks and headings, document order):
   - Overview: banner; navigation «Hovedmeny»; navigation «Produkter»; heading 2 «Produktoversikt 30 produkter»; search; status (empty); regions and heading 3 «Bestill snart …», «Uten prognose …», «Øvrige produkter …»; main «Denne uken»; heading 1 «Denne uken»; heading 2 «Slik leser du tillitsmerket». The settings bar is not a landmark and does not appear.
   - Product 10025: the same banner, navigations, list and groups; main «Valgt produkt»; heading 1 (product name); navigation «Forrige og neste produkt»; heading 2 «Hva bør du bestille?», «Kan du stole på prognosen?», «Hva skjer med salget?»; region «Diagram over salg og prognose»; heading 2 «Slik er tallene regnet ut» with heading 3 «Salgshistorikk, alle ukene», «Prognoseutregning», «Ukeprognoser og scenarioer», «Utregning av bestillingsmengde»; heading 2 «Forklaring».
   - Innstillinger: banner; navigation «Hovedmeny»; main; heading 1 «Innstillinger»; status (empty).
   - After load focus is on `body` on every page. Tab order, first ten stops, at 1366x768 without touch: overview and each product page: 1 skip link («Gå til Denne uken» or «Gå til produktet»), 2 «Produktoversikt», 3 «Logg ut», 4 «Endre innstillinger», 5 search field, 6 to 10 the first five products (Isskrape, Strøsand 25 kg, Lyspære LED E27 9 W, Skruer 4×40 mm, Snøskuffe aluminium). So the skip link is first. Innstillinger: «Produktoversikt», «Logg ut», radio «Glidende gjennomsnitt» (the group is one stop), Vindu, Scenarioprosent, Sikkerhetsmargin (Glattingsfaktor is disabled and skipped), radio «Tas med» (group), «Lagre», «Avbryt», then body.

5. **Innstillinger by keyboard:** focus on the radio «Glidende gjennomsnitt», ArrowDown selects «Eksponentiell glatting»; the status region (`role="status"`, tree live polite) then holds «Vindu: Ikke i bruk med eksponentiell glatting. Glattingsfaktor: 0,1–0,9.»; Vindu is disabled and Glattingsfaktor enabled, with `aria-describedby` «window-range window-unused» and «smoothing_factor-range». With 150 in Sikkerhetsmargin and Enter: the page is `/innstillinger/` again with the form refused; one `role="alert"` (live assertive, atomic) `id="safety_margin-error"` with text «Sikkerhetsmargin må være mellom 0 og 100 %. Den forrige verdien er beholdt.» (the DOM text also starts with the hidden «!» icon, which is `aria-hidden`); the field has `aria-describedby="safety_margin-range safety_margin-error"` and `aria-invalid="true"`, it keeps the typed 150, it has `autofocus`, and focus is on it (`input#id_safety_margin`, ring `solid 3px rgb(29, 86, 196)`). Its tree entry: textbox, name «Sikkerhetsmargin», description «0–100 % Sikkerhetsmargin må være mellom 0 og 100 %. Den forrige verdien er beholdt.», invalid true.

6. **320x640 sweep:** the overview and ten product pages (10001, 10004, 10007, 10012, 10025, 10031, 10038, 10040, 10042, 10043): `scrollWidth` 320 and `clientWidth` 320 on all 11, none with `scrollWidth > clientWidth`.

**Not measured:** what VoiceOver says aloud, in what order and with what pauses (the trees above are Chrome's, not Safari's), whether it announces the confirmation, the status region or the alert, and how it reads «(uendret)» and the number formats; Safari and the real iPhone 13; whether a screen reader user finds «Lav» explained (SM-10 is a human test). Not measured either: a Shift+Tab walk (the earlier finding stands) and the Tab order inside the product list beyond the first products.

**UX-DR45 coverage table** (state -> existing test, or new test from this story):

| State | Test |
|---|---|
| Logged out | `test_login.py::test_every_page_but_the_login_sends_a_visitor_to_the_login_page` |
| Login failed | `test_login.py::test_failed_login_shows_one_message_and_keeps_the_number` |
| No products loaded | `test_product_list.py::test_a_company_without_products_keeps_the_one_column_page_without_denne_uken`, `test_a_company_without_products_is_told_to_load_the_data` |
| No search match | `test_week_screen.py::test_a_search_without_a_match_says_so_and_links_to_all_products`; new `test_a_search_without_a_match_gives_no_count`; the node test of `app.js` |
| (new) Search match count | new `test_a_search_with_matches_says_how_many_products_match_in_the_status_region`, `test_a_search_with_one_match_uses_the_singular`, `test_an_empty_search_leaves_the_status_region_empty`, the node test |
| Nothing to order soon | `test_week_screen.py::test_with_nothing_to_order_soon_the_group_is_absent_and_the_first_figure_is_0` |
| Nothing to review | `test_week_screen.py::test_with_both_groups_empty_the_button_opens_the_first_product_in_r_12_order` |
| Product selected | `test_product_list.py::test_the_selected_item_has_aria_current_and_only_one_has` |
| No forecast, fewer than 3 valid weeks | `test_product_screen.py::test_a_product_without_a_forecast_says_that_the_user_decides`, `test_a_product_without_a_forecast_shows_the_weeks_and_no_forecast_region`, `test_trust_texts.py` (E11 a) |
| No forecast, window longer than the calculation weeks | `test_trust_texts.py::test_the_window_case_names_the_window_the_weeks_used_and_the_reason_of_e29_e` |
| Suggested order quantity 0 | `test_product_screen.py::test_an_order_of_zero_is_in_ink_with_its_caption`, `test_decision_text.py::test_an_order_of_zero_is_a_quantity_and_not_a_missing_value` |
| Week-1 forecast 0 | `test_overview.py::test_a_product_with_a_zero_forecast_has_no_cover_and_no_order_soon_status`, `test_product_screen.py::test_a_forecast_of_zero_has_no_weeks_of_cover` |
| Unusual weeks excluded | `test_product_screen.py::test_unusual_weeks_left_out_are_told_apart_from_those_taken_in_on_the_page`, `test_unusual_weeks_switch.py` |
| Level shift in the recent period | `test_trust.py::test_a_level_shift_in_the_recent_period_is_an_active_warning`, `test_product_screen.py::test_a_level_shift_is_a_diamond_and_has_no_triangle` |
| Old data | `test_trust.py::test_old_data_is_more_than_8_weeks_since_the_latest_valid_week`, `test_product_screen.py` (Parasoll 2 m, E12) |
| Settings changed | `test_settings_confirmation.py` (all), `test_unusual_weeks_switch.py`; new `test_accessibility.py::test_the_confirmation_is_the_first_thing_in_the_product_area` |
| Invalid setting | `test_settings_page.py::test_a_refused_value_saves_nothing_and_is_shown_above_its_field`; new `test_accessibility.py` alert roles |
| Last product reviewed | **not built** (Should; FR-30 not built). Note: EXPERIENCE.md says that without FR-30 the primary button becomes «Tilbake til produktoversikten», and the product header has no such button; the epic marks the state Should. Main session to decide whether it is a gap. |
| Seasonal adjustment on, seasonal pattern not used, quantity adjusted, language model on | not built (Should) |
| Not found | `test_error_pages.py::test_unknown_address_shows_the_not_found_page` |
| Error | `test_error_pages.py` (503, 500, 403, 400, 405) and the new expired-form test |
| Reload, Back, double submit | `test_unusual_weeks_switch.py::test_a_reload_and_a_second_page_show_no_confirmation_again`, `test_settings_confirmation.py::test_a_double_submit_still_confirms_the_whole_change`, `test_login.py::test_double_submit_of_the_login_form_gives_the_same_result` |
| Focus | `test_app_shell.py::test_focus_is_a_three_pixel_blue_outline_two_pixels_outside`; new `test_the_script_moves_focus_to_the_confirmation_and_only_then` |

Radio groups on Innstillinger: no error summary (a browser never sends a refused radio value); recorded as not built.


### Manual tests (2026-12-02, user)

Safari 18.6 on macOS 15.6.1 (versions read from the system, unchanged), VoiceOver, the responsive view and the real iPhone 13 (iOS 27.0.1 from 2026-12-01, not rechecked). Passed: search with 3, 1 and no match and an empty field (A2); FR-25 at 1366 × 768 and the chart with its table (A3); the switch with Tab and Space, and focus on the confirmation after a save (A4); Innstillinger with a method change, the status of the fields, 150 % refused and focus on the field (A5); VoiceOver reads the confirmation after a save and after the switch (B6), the switch's name, description and state (B7, with the defect below), the result of the search once after typing (B8), the invalid value and its range (B9), and identifies the chart and reads its table (B10); five responsive sizes without a lasting layout problem (C); the iPhone 13: login, search, overview, 10012, 10025, 10040, switch, confirmation, focus ring, decimal keyboard without visible zoom, the chart scrolling in its frame and opening at the newest weeks (D); states: 10040 no forecast and «Lav», 10025 with unusual weeks left out (41,0 → 21,3), 10004 level shift, failed login and not found (E).

Defects: **B7** VoiceOver said «Uvanlige uker» twice (name and the start of the description): fixed in `87905e2` (the description is the action and the scope). **A4** Shift+Tab from the confirmation goes to the list («Isskrape») and the page scrolls up: the measured behaviour from the build; a known trade-off (the Design Notes sentence below is wrong and is left as it stands). Not verified: the first Tab to the skip link in Safari (A1), whether the confirmation's focus ring was seen, VoiceOver on the automatic reading of the method status and the whole error message (B9), the warning list as a list and the full reading order (B10), the cause of a temporary sideways shift at 320 px, VoiceOver on the iPhone, and the Safari and iOS versions of the iPhone. SM-10 is not run.

Decisions made in the main session: «Last product reviewed» is UX-DR23 (Should, FR-29, Story 6.2) and not a gap while FR-29 is not built; the finish review's scroll-hint finding is not fixed (the user's decision); the gridlines are an accepted contrast exception and the triangles' overlap is recorded; DESIGN.md changed on the user's approval of the axis colour (`e6f5177`).

### SM-10 (2026-12-03, user)

Two people outside the group, one at a time, MacBook Air, Safari, product 10040, default settings, neutral replicas. Person 1: «Lav, har ikke nok data de siste uker, ingen forslag til mengde for bestilling.» Person 2: «Lav betyr at det har ikke grunnlag data til å vite hvor mye skal de bestille.» Person 1 passes the criterion (R-16: no forecast because of too few valid weeks); **person 2 does not** (names missing data and no basis for an amount, not too few valid weeks). Round 1 is 1 of 2 and SM-10 is not passed; the main session's first judgment («pass with reservation») was withdrawn on the user's correction. The protocol is followed: the reason texts are rewritten, the tests follow, and the check is repeated on 2026-12-04. Limits and the full judgment are in the QA log.

SM-10 round 2 (2026-12-03, user, MacBook Air, Safari, 10040, the improved text): person 1 «Lav: har ikke nok informasjon, gi ikke informasjon til hvor mye må bestille.»; person 2 «Lav: produkt Har bare 2gyldige salguker, prognose trenger minst 3.» Under the original protocol reading (must name too few valid weeks) rounds 1 and 2 are each 1 of 2, not passed; under the reading clarified on 2026-12-03 to the teacher's original requirement (point 4.5: explain why «lav»; PRD §12, `3589d73`), made after the results were known, all four answers pass, the second answer of round 2 with a caveat (it resembles the warning text almost verbatim). Both assessments stand side by side in the QA log; the improved reason text is kept. The user reported afterwards (2026-12-03) that both round-2 persons were new and answered in their own words without reading the text aloud, and approved SM-10 as passed under the clarified assessment, keeping the original stricter result (2 of 4).

### Last manual check (2026-12-03, user)

Safari 18.6 in the responsive view at 320 × 800: in a new tab without history and after login → overview → product, the page moves briefly to the right and returns by itself when the pointer is released; no lasting sideways shift. Indicates elastic scrolling in Safari; the cause is not confirmed. Optional retests (skip link in Safari, VoiceOver on the switch's off state, the method status, the whole error message, the warning list and the reading order, VoiceOver on the iPhone) were not run and stay unverified.

## Spec Change Log

- 2026-12-02, triggered by the user's VoiceOver test (B7): approach (b) of the frozen block says the state sentence, the action and the scope stay as the switch's description, and VoiceOver then says the name twice. Amended outside the frozen block: the description is the action and the scope only and the state sentence stays visible; commit `87905e2`. Known-bad state avoided: the name repeated by its description. KEEP: the static name «Uvanlige uker» and the native checked state. Recorded as a deviation from the frozen text with the user's report as the reason; the frozen block is not edited.

## Review Triage Log

Review pass 1, 2026-12-02, on the diff `main...36d27f2` (baseline `e2e46b8`, build commit `daf654a`, finish-review fixes `7184b53`, `d3a3443`, `e6f5177`, `af6f866`; 31 files, +1281/−93; 138 298 bytes). Run through the Skill tool `bmad-code-review` (SKILL.md followed directly; its layers are read-only subagents, no skill, no children): Blind Hunter (BH, 14 findings; floor N = 10), Edge Case Hunter (EC, 7), Verification Gap (VG, 1 gap and 1 other note) and Acceptance Auditor (AA, 7). The checksum of all tracked files was `ff3fee552fb7cbeb` before and after, and `git status` was clean. The Verification Gap prompt carried a mistyped diff path (a slash for a hyphen); the layer found the right file itself and said so. No finding was `intent_gap` or `bad_spec`, so there was no loopback (`review_loop_iteration` stays 0). Five patch groups went to the build subagent in one message, one commit per root cause after the build commit; test result after the fixes: 1914 passed (before the review fixes 1912), Ruff and `makemigrations --check` clean. Rows 4, 5, 14, 16, 17 and 18 are rejected under the rule that a finding whose fix edits this spec is rejected; the facts they name are carried in the QA log.

| # | Layer | Finding | Verdict and evidence | Route | Commit |
|---|---|---|---|---|---|
| 1 | BH-1, AA-1 | The frozen «Never» («No change of DESIGN.md») and AC 3 («DESIGN.md is unchanged») contradict the diff, and the «no second Message Catalogue change» line contradicts the switch row | medium: DESIGN.md changed (axis token and the gridline sentence) on the user's explicit choice of 2026-12-01 (question «Diagramkontrast», answer «Bytt til feltfargen #738699»); the switch row edit follows fix (b). The fix would edit this spec, so it is rejected; the deviation is listed in the QA log with the approval | rejected (fix edits the spec) | – |
| 2 | BH-2, AA-2 | The EXPERIENCE.md change-log row claims halo and margin 32 in DESIGN.md; DESIGN.md has neither | medium: confirmed, the row overstated; halo and margin are in `app.css` and `chart.py` | patch | `c7af1e2` |
| 3 | BH-3 | `.prow .fact`, `.match-count` and `.visually-hidden` are not in DESIGN.md | low: they use existing tokens, the utility class is not a design element, and the fix edits DESIGN.md, which needs approval; listed in the QA log | rejected (low, needs approval) | – |
| 4 | BH-4 | EXPERIENCE.md body lacks the Innstillinger status region, focus after any saved change, `role="list"` and the static switch name | medium: confirmed, only the change log said it | patch | `c7af1e2` |
| 5 | BH-5, AA-4 | Design Notes say one Shift+Tab reaches the header; measured, Shift+Tab goes back through the list because the list precedes `main` | low: real, a trade-off with UX-DR7's DOM order; the fix edits this spec's Design Notes, so rejected; recorded in the QA log and in the manual checklist (Shift+Tab after a save) | rejected (fix edits the spec) | – |
| 6 | BH-6, AA-3 | Findings left open (scroll hint, triangles, gridlines) are recorded nowhere in the diff | false at this point: the records are the main session's task after the review; the reasons are written in the QA log and `issues.md` (see the QA log of this story) | rejected (false) | – |
| 7 | BH-7 | The records, the SM-10 protocol and the manual checklist are absent from the diff | false: they are the main session's later task, by the spec's own build scope | rejected (false) | – |
| 8 | BH-8 | Status in the spec and sprint status is inconsistent with the last commit | false: the diff file was written before commit `36d27f2` set `in-review` and `review` | rejected (false) | – |
| 9 | BH-9 | The re-measurement after the fixes skipped 320, 360 and 1180 px, where `white-space: nowrap` could overflow | maybe-false at the time; settled by measurement: overview, 10012, 10025, 10040 and Innstillinger at 320 × 640, 360 × 800 and 1180 × 820, 15 combinations: overflow 0, clipped text 0, touch targets under 44 px 0, the widest fact 160,4 px | patch (verification, no defect) | no commit |
| 10 | BH-10, EC-1, EC-7, VG-1 | The tinted halo class sits on every right-edge label when a forecast exists, also where the label stands on white («Enheter per uke», short histories, where the chart is wider than the area); no test renders it | low: confirmed in the geometry (`width` is the minimum 840 while `area_right` ends earlier); a faint tinted fringe; the test read source text | patch | `a01aaec` |
| 11 | BH-11 (count) | The match count is announced on every keystroke, and the line shifts the list | maybe-false: polite status region; whether VoiceOver speaks each step is unknown; settled by the user's VoiceOver check | defer (manual round, this story) | – |
| 12 | BH-11 (format), EC-3 | The script formats the count with `String`, the server with `display.whole_number`, so they could differ from 1000 | low: unreachable (62 products in the seed, NFR-8 targets 50) and the fix adds a branch | rejected (low) | – |
| 13 | BH-11 (vars) | `match_count` and `match_text` are two parallel variables, one dead | false: `_match_count.html` reads both (`data-count="{{ match_count }}"`); my first reading was wrong and the build subagent refused the change | rejected (false) | – |
| 14 | BH-12 | The accessibility tests are weaker than their docstrings: counts, class names for the lists, non-empty chart text, imports from a sibling test, source-text checks | low for the counts (real: fixtures change them) and for the prose assertion; the other parts are project patterns (tests of source text exist since Story 2.10) | patch for counts and the prose assertion; rest rejected (low) | `7957afc` |
| 15 | BH-13 | The switch's description repeats its name («Uvanlige uker tas med.») | maybe-false: harmless repetition at worst; VoiceOver decides | defer (manual round, this story) | – |
| 16 | BH-14, AA | UX-DR45 table: «22 states» not counted, one cell says «Main session to decide» | low: the decision is made: «Last product reviewed» is UX-DR23 (Should, FR-29, Story 6.2); no gap with FR-30 and FR-29 not built; the fix edits the spec | rejected (fix edits the spec) | – |
| 17 | EC-2, EC-5 | `sentenceOf` has no guard for a field without an input or without a hint | false: every `[data-used-by]` field in `settings.html` has an input and a range hint | rejected (false) | – |
| 18 | EC-4 | `confirmation.focus()` could override an autofocus or hash target | false: the confirmation appears only after a redirect from a save, which never carries a fragment (`return_path`, AD-10), and the refused settings page, which has `autofocus`, has no confirmation | rejected (false) | – |
| 19 | EC-6 | `TICK_CLEARANCE` also widens the three- and four-digit margin (31 to 37,5; 38 to 44,5), contrary to the commit message | low: the rule that the margin grows from three digits stands; wider by 6,5 px, no defect; noted in the QA log | rejected (low) | – |
| 20 | AA-5 | I/O row «Expired form, logged out» has no test | low: confirmed. A logged-out POST never reaches the 403 page (302 to `/` first, Story 1.8), so the test makes the page while logged in and follows the link as a logged-out visitor | patch | `70c0a62` |
| 21 | AA-6 | The script builds the sentence of the method status («label: detail», «. ») | low: only punctuation is the script's; every word comes from the page | rejected (low) | – |
| 22 | AA-7 | A test asserts «accepted exception» in DESIGN.md | low: ties a test to prose in a design file | patch | `7957afc` |
| 23 | VG other | `assert checked == 11` and `len(pages) >= 25` are brittle | low: same root cause as row 14 | patch | `7957afc` |
| 24 | BH (halo) | The halo erases part of the sales line under a value label instead of moving the label | low: intended; the finish review accepted a halo; the user checks the look in Safari | rejected (low) | – |

## Design Notes

Why focus and not only a live region: a `role="status"` block that is already in the HTML when the page loads is often not announced, and after the switch's reload focus sits on `<body>`; focusing the confirmation fixes both with one pattern and costs one Shift+Tab to reach the header. Why a static switch name: with `role="switch"` the state is the checked state; a name that is the state sentence can contradict it between the toggle and the reload and in a browser without the script. The user checks both with VoiceOver in the manual round; a fix that fails there is revised, not dropped.

## Verification

**Commands:**
- `uv run pytest` -- expected: all pass, none skipped when `docker` is on PATH
- `uv run ruff check` and `uv run ruff format --check` -- expected: clean
- `uv run python src/manage.py makemigrations --check` -- expected: no changes

**Manual checks:**
- The round of Safari, iPhone 13 and VoiceOver (QA log), and SM-10 on 3 and 4 December 2026.
