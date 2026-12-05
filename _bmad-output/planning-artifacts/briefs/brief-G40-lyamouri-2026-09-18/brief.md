---
title: Product Brief — Prognose (G40-lyamouri)
status: final
created: 2026-09-18
updated: 2026-12-05
---

# Product Brief: Prognose (G40-lyamouri)

## 1. Project Description

Prognose is a website for small businesses that want to estimate future demand for their products. The project covers module 4.1, "Prognoser og Demand Management" (Forecasting and Demand Management), in IBE160 at Høgskolen i Molde.

Businesses log in with a customer number and password and get access to their own historical sales data. The website calculates forecasts with established statistical methods and shows three scenarios: optimistic, normal, and pessimistic.

AI is used to explain the forecasts and to support development through BMAD and Claude Code. AI must not make up forecast numbers.

## 2. The Problem

Small businesses can run out of products or hold too much inventory because sales are hard to predict. Manual calculations can make it hard to understand sales trends and to handle unusual sales figures.

The goal is to make forecasting simpler, easier to understand, and easier to keep track of.

## 3. The Solution

The website offers:

- Login, with access only to the business's own data.
- A database of historical sales data.
- Charts of sales history and forecasts.
- Forecast calculation with moving average and exponential smoothing.
- Three scenarios: optimistic, normal, and pessimistic.
- Adjustable forecasting method, safety margin, and handling of unusual sales figures.
- AI-based explanations of the forecasts.

## 4. Calculation Rules

Proposed rules, to be validated during BMAD planning:

- **Moving average:** average of the last 3 periods, with an adjustable window from 2 to 12 periods.
- **Exponential smoothing:** adjustable factor from 0.1 to 0.9, default 0.3.
- **Forecast horizon:** 3 future periods.
- **Normal scenario:** the calculated base forecast.
- **Optimistic demand:** base forecast plus an adjustable percentage, default 10%.
- **Pessimistic demand:** base forecast minus the same percentage, never below zero.
- **Safety margin:** a separate adjustable percentage, added to the selected forecast when calculating a suggested planning quantity.
- **Unusual sales figures:** values above twice the median of the three preceding periods are flagged. The user can choose whether to include or exclude them.

The calculations must be deterministic and possible to check by hand. AI must not generate the numerical forecasts.

## 5. What Makes This Different

Prognose is meant to be simple and clear. The user can see which calculation method is used, adjust the assumptions, and understand why the forecast changes.

The solution prioritizes transparency and ease of use over advanced enterprise features.

## 6. Target Group

The main user is a purchasing manager or inventory planner at a small business with about 10–50 products. The user reviews the forecasts every week.

The project uses synthetic business accounts and sales data.

## 7. Success Criteria

- Businesses can log in and see only their own data.
- Sales data is stored between sessions.
- Forecasts can be calculated for individual products and periods.
- The three scenarios are shown clearly.
- Adjusting the settings produces visible changes in the results.
- Forecast calculations match independently checked examples.
- AI explanations are clearly separated from calculated results.
- The website can run locally with documented instructions and synthetic data.
- The use of AI during development is documented.

## 8. Scope

**In scope:** login, database, synthetic historical sales data, two statistical forecasting methods, three scenarios, adjustable settings, charts, simple historical trend and seasonal patterns in the test data, and AI explanations with an alternative that needs no paid API.

**Out of scope:** bill of materials (BOM) structures, production planning, other MRP II modules, supplier integrations, actual orders, real-time market and campaign data, incoming customer orders, advanced machine learning, and enterprise-level security solutions.

## 9. Vision

In the longer term, Prognose aims to make forecasting more accessible and easier to understand for small businesses. Any future integration with other planning functions is outside this project version.

## 10. Technical Approach and Testing

Choose a simple, documented technical solution with a local database. The forecast calculations must be testable on their own.

Use synthetic datasets with known results. The teacher must be able to run the website with a test account and a README, without paid services or private API keys.

## 11. Open Questions

- Confirm the final submission deadline.
- Choose a simple technology stack during the BMAD architecture work.
- Validate the calculation rules before implementation.
- Clarify how the AI explanations and the alternative without an API will work.

## 12. Changes after approval

Sections 1 to 11 above are the text approved on 2026-10-14. They are left unchanged so that the Git history shows how the plan developed; the teacher's feedback of 2026-10-06 (`tilbakemelding-product-brief.md`) asked for exactly this. The changes that BMAD planning made to the brief's plan are listed below in the order of PRD addendum §7 (`prds/prd-G40-lyamouri-2026-11-02/addendum.md`), which is the source of each sentence. The PRD was finalised on 2026-11-03 (commit `d938baa`; its first draft was `4ada86d`), so every change except the deadline carries that date and commit; the deadline moved on 2026-11-19 (commit `67694f7`). The brief itself was last changed on 2026-12-05, when a deadline row was added to this section (the section itself was added on 2026-12-04); the change dates of the plan are in PRD §12.

| Date | Change | Why | Where it is recorded | Commit |
|---|---|---|---|---|
| 2026-11-03 | **Period and horizon.** The period is a week (orders are placed weekly), and the forecast horizon is the three weeks after the latest data week. | Orders are placed weekly (addendum §7). | PRD §5 and §12; addendum §7 | `d938baa` |
| 2026-11-03 | **Order quantity.** The "suggested planning quantity" is the suggested order quantity for next week: week-1 normal forecast plus safety margin minus stock on hand, never below 0, rounded up. Stock on hand was added to the data. | The rule is a simplified version of the standard order-up-to policy (addendum §6, R-8). | PRD §5 (R-8, R-9) and §12; addendum §6 | `d938baa` |
| 2026-11-03 | **Data quality.** Stockout weeks, valid weeks and calculation weeks were added; stockout weeks are left out of the calculation. | When stock runs out, recorded sales understate true demand (addendum §6, R-1). | Addendum §6 (R-1); PRD §5 | `d938baa` |
| 2026-11-03 | **Outlier rule.** "Twice the median of the three preceding periods" is kept but made precise (baseline without unusual weeks, single forward pass, zero-baseline guard, first weeks not checked), and the level shift was added. | Without a defined processing order, the same data could give a base forecast of 51.0 or 70.333 (addendum §6, R-10 and R-11). | Addendum §6; PRD §5 and §12; `docs/ki-styringslogg.md` | `d938baa` |
| 2026-11-03 | **Trust.** The old-data warning, warnings and notes, the recent period, the confidence label, order-soon status and weeks of cover were added. | The brief had no rules for trusting a forecast; the PRD adds them as R-12, R-15 and R-16 (addendum §6). | Addendum §6 (R-12, R-16); PRD §5 and §12 | `d938baa` |
| 2026-11-03 | **Settings.** Settings are company-wide and saved; the safety margin has a default of 10% and a range of 0% to 100%, the scenario percentage a range of 0% to 50%, and unusual weeks are included by default. | Until settings per product (FR-23) are built, one company-wide set of settings applies to every product (addendum §6, priority decisions). | PRD FR-20 to FR-22 and §12; addendum §6 | `d938baa` |
| 2026-11-03 | **Exponential smoothing.** The start value and the rounding rule were defined. | The first observation is one of the start values listed in the NIST/SEMATECH handbook, and it can be checked by hand (addendum §6, R-4). | Addendum §6 (R-4); PRD §5 (R-4, R-9) | `d938baa` |
| 2026-11-03 | **Season.** Seasonal adjustment was specified as a simple index with stated limitations and made Should, and a seasonal-pattern warning was added. | It was moved to Should to protect the core flow before the deadline, because R-14 is the most demanding rule (addendum §6). | Addendum §6 (R-14, priority decisions); PRD §8.2 and §12 | `d938baa` |
| 2026-11-03 | **AI role.** A template explanation in Norwegian is Must; an optional local language model is Should; hosted AI is excluded. | Sprint planning put the optional language model last among the Should items (addendum §6, priority decisions). | PRD FR-26 to FR-28, §8.2 and §12; addendum §3 and §6; `docs/ki-styringslogg.md` | `d938baa` |
| 2026-11-03 | **Purchase planning.** Adjusting order quantities and the combined order overview were added as Should; saving adjustments, approval and CSV export as Could. | Should and Could items start only after the Must scope passes SM-1 and SM-3 (addendum §6, priority decisions). | PRD §8.2 and FR-29 to FR-32; addendum §6 | `d938baa` |
| 2026-11-03 | **Data.** The data is read-only in the app; only settings and adjusted order quantities change. | Addendum §7 states the change without a separate reason; the requirements are PRD FR-1, FR-3 and FR-4. | PRD FR-1, FR-3 and FR-4; addendum §7 | `d938baa` |
| 2026-11-03 | **User interface.** Norwegian, with the visible forecast calculation and order calculation line. | Addendum §7 states the change without a separate reason; the requirements are PRD FR-12, FR-25 and FR-35. | PRD FR-12, FR-25 and FR-35; addendum §7 | `d938baa` |
| 2026-11-19 | **Deadline.** 8 December 2026 at 23:59 (earlier 1 December 2026). | The new date is the user's report during sprint planning on 2026-11-19; it was not checked on Canvas (PRD §12). | PRD DR-6 and §12; addendum §7 | `67694f7` |
| 2026-12-05 | **Deadline note.** The official deadline is 15 December 2026 at 23:59 (15. desember 2026 kl. 23.59) and the planned submission is 13 December 2026; 8 December 2026 was the working deadline. | The user's statement of 2026-12-05; it has not been checked against Canvas by the AI, so the deadline stays unverified (PRD §12). | PRD §12 (row of 2026-12-05); `docs/statustabell.md` | `6eab1c1208df9e64ce57992efd78b81c5bf0eddb` |

The four open questions of section 11 are answered by reference, not by rewriting them:

- **The final submission deadline:** 8 December 2026 at 23:59 (PRD DR-6). The date comes from the user's report during sprint planning and was not checked on Canvas.
- **The technology stack:** Django 5.2 LTS with PostgreSQL, decided in the architecture spine (`architecture/architecture-G40-lyamouri-2026-11-17/ARCHITECTURE-SPINE.md`).
- **The calculation rules:** written in PRD §5 and checked against the reference spreadsheet in `reference/` (DR-3).
- **The AI explanations and the alternative without an API:** a template explanation in Norwegian (FR-26) is built; the optional local language model (FR-28) is not built.
