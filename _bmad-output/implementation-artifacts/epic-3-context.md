# Epic 3 Context: Change the settings and see every product update at once

<!-- Compiled from planning artifacts. Edit freely. Regenerate with compile-epic-context if planning docs change. -->

## Goal

Let the purchasing manager change the forecasting method, the window, the smoothing factor, the scenario percentage, the safety margin and the handling of unusual weeks, from a settings page and from the product screen. Every product of the company updates at once, the screen confirms the affected value before and after, and the settings stay after logging out and after a restart. This completes the Must scope's core flow (milestone M3, gate SM-3).

## Stories

- Story 3.1: Change the company settings on the settings page
- Story 3.2: Confirm a settings change with the old and the new value
- Story 3.3: Switch unusual weeks on the product screen

## Requirements & Constraints

- **Settings:** one set per company with fixed defaults and ranges (method moving average or exponential smoothing; window 2 to 12 whole weeks; smoothing factor 0.1 to 0.9 with one decimal; scenario percentage 0 to 50 and safety margin 0 to 100, whole percents; unusual weeks included or excluded). A value outside its range is refused with a Norwegian message and the previous value stays. The setting that does not apply to the chosen method is shown as not in use.
- **Scope note:** every place where settings can change says «Endringen gjelder alle produkter i bedriften.»
- **Immediate effect:** a change applies to every product at once; results are computed on the next request and never stored. After a change the screen confirms it in Norwegian with the previous and the new affected value, «–» for a missing forecast, «(uendret)» for no difference.
- **Persistence:** settings are saved per company and survive logout and restart (FR-22, SM-5).
- **Robustness:** number fields accept a decimal comma or point; empty or non-numeric input is refused and the previous value stays; submitting twice, reloading or going back gives the same result without errors.
- **Answer key:** the effect of each setting is tested against reference examples read from the spreadsheet (E1 to E4, E8); no expected value in code or tests.
- **Every story:** own branch; tests, Ruff and `makemigrations --check` pass; status table, QA log, AI steering log, work log and session log updated; every page checked at 320 px, 390 × 844 and 820 × 1180; BMAD Code Review before the merge, with each review fix as its own commit after the build commit (Story 3.2 makes this a criterion: Stories 1.7 to 2.9, 2.12 and 3.1 put build and fixes in one commit, AI steering log entry 56).

## Technical Decisions

- **AD-9:** the FR-20 defaults and ranges live once in `forecasting/settings.py`; the model, the form and `load_seed` read them.
- **AD-10:** every change is an HTML form POST with CSRF protection followed by a redirect; no fetch or XHR; the way back is a path in the app, anything else gives the product overview.
- **AD-7:** every read or write of company data goes through `web/queries.py` with the company first; the two-account test covers every route.
- **AD-4:** result-dependent Norwegian text comes from `explanation/`, numbers from `forecasting/display.py` (AD-3); `describe_settings_change(before, after)` in the core compares two results (Story 3.2).
- **AD-11 and D-4:** `app.js` may enable, on Innstillinger, the setting the chosen method uses so the method and its setting change in one save; without it a second save is needed.

## UX & Interaction Patterns

- Innstillinger is a page of its own, never a modal, reached by the button «Endre innstillinger» in the settings bar; «Lagre» (primary) and «Avbryt» (secondary).
- Errors stand above their field in a red-tint row with the «!» ring, `role="alert"`, linked by `aria-describedby`. Touch targets are at least 44 × 44 px and fields use 16 px text.
- The unusual-weeks switch below the chart (Story 3.3) posts to its own address and uses a real checkbox with `role="switch"`.

## Cross-Story Dependencies

- 3.2 needs 3.1's saving and the redirect to the origin page; 3.3 reuses 3.1's saving and validation for the unusual-weeks setting.
- The settings bar and `load_company_data` already read the saved row (Stories 2.8, 2.7), so a saved change shows everywhere without further work.
