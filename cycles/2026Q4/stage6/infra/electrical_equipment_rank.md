# infra / electrical_equipment: ranking, weakest holding, shortlist (Q2FY27, cycle 2026Q4, written 2026-12-12)

Inputs: pack `cycles/2026Q4/review/packs/infra/electrical_equipment.md`; numbers and sources as in `electrical_equipment_view.md` (A1, A2, B1). No weights. Valuation sits beside the rank and never moves it.

## 1. Ranking on fundamentals

### heavy_electrical (note section 5 rule, **proposed**, not approved)
Rule used: criteria (1) inflow vs revenue (book-to-bill), (2) order book / TTM revenue, (3) EBITDA margin trend (YoY pp; deck year-ago figure where the row note gives it, else the pack's screener P&L), (4) working-capital days. Each criterion ranks the names that have it (1 = best); the final rank is the mean of the criterion ranks over criteria (1)-(3). Ties broken by criterion (1), then (2), then (3). Criterion (4) is not used: only ATLANTAELE (64 days, FY26, definition_changed) and TARIL (154 days, concall) print a number, on different periods. Criterion (3) uses margin trend, not level; gross margin is not in the pack. A name with fewer than 2 of the 3 criteria is not ranked.
Caveats: BHEL's Q2 inflow (~Rs 4,000 cr) is lumpy (H1 1.77x (d)); inflow / revenue and book / TTM revenue are (d) from the view's tables; ranks are over different pool sizes per criterion (9, 14 and 15 names), so the mean is a rough guide, not a score.

| fundamentals rank | ticker (status) | crit (1) rank | crit (2) rank | crit (3) rank | mean | P/E on 5y avg EPS (main) | EV/EBITDA TTM (cross-check) | note |
|---|---|---|---|---|---|---|---|---|
| 1 | TARIL ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.12 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. | n/a (growth +97% only) | 4 (2.56x) | 1 (+6.2 pp) | 2.5 (2 of 3 criteria) | 76.13x | 24.49x | WC days 154 (concall) unranked |
| 2 | ENRIN (held) | 5 (1.31x) | 6 (1.99x) | 2 (+5.7) | 4.33 | n/m | 48.25x | |
| 3 | POWERINDIA | 4 (1.38x) | 2 (3.23x) | 8 (+0.6, deck) | 4.67 | 377.46x | 125.57x | wins tie vs BHEL on crit (1) |
| 4 | BHEL | 9 (0.43x, Q2 only) | 1 (6.82x) | 4 (+3.3) | 4.67 | 217.21x | 92.30x | |
| 5 | GVT&D | 6 (1.20x) | 3 (2.98x) | 6 (+1.4) | 5.00 | 288.74x | 58.57x | |
| 6 | QPOWER | n/a | 7 (1.88x) | 3 (+5.6) | 5.00 (2 of 3) | 224.45x | 77.38x | loses tie vs GVT&D (no crit (1)) |
| 7 | CGPOWER (held) | 1 (2.23x) | 8 (1.73x) | 7 (+1.3) | 5.33 | 147.20x | 69.61x | |
| 8 | SIEMENS (held) | 7 (1.09x) | 5 (2.49x) | 10 (-1.8) | 7.33 | n/m | 66.09x | |
| 9 | TDPOWERSYS | 8 (0.98x) | 12 (0.92x) | 5 (+2.3) | 8.33 | 146.88x | 43.93x | |
| 10 | TRITURBINE | 3 (1.56x) | 10 (1.10x) | 14 (-8.8) | 9.00 | 56.14x | 33.54x | |
| 11 | SCHNEIDER | 2 (1.62x) | 13 (0.89x) | 13 (-5.2) | 9.33 | 164.84x | 83.98x | |
| 12 | ATLANTAELE | n/a (ND) | 9 (1.54x) | 11 (-2.0) | 10.0 (2 of 3) | 116.28x | 37.97x | wins tie vs ABB on crit (2) |
| 13 | ABB | n/a (growth +56% only) | 11 (0.93x) | 9 (-0.7) | 10.0 (2 of 3) | n/m | n/m | |
| 14 | SHILCTECH ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.10 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. | n/a (ND) | 14 (0.85x, a floor) | 15 (-10.9) | 14.5 (2 of 3) | 40.69x | 18.48x | |
| not ranked | VOLTAMP | ND | ND | 12 (-4.0) | 1 of 3 criteria | 38.87x | 28.52x | order book and inflow ND (broker only) |
| left out | KANOHAR BLOCKED: fails liquidity_check_pass (liq_perc_days 76.27 vs cut-off 90) | | | | | 161.8x | 44.66x | blocked, no peer-table row |

Valuation context only (pack workbook 3, mcap date 2026-12-02): sub-sector median P/E on 5y avg EPS 147.2x, EV/EBITDA 48.25x (n/m = not meaningful or out of range). Not a mark and not a rank input.

### capital_goods (note section 5 rule, **proposed**)
Rule used: criteria (1) infra/power share vs the 40% gate, (2) sales or order growth in those end-markets, (3) operating margin trend, (4) export mix. Criterion (1): only KIRLOSENG prints a comparable number (48% powergen share, standalone), the other four are ND or `definition_changed`: **not used**, and the 40% gate is not confirmed for any name. Criterion (4): no data, not used. Criterion (2) is proxied by total revenue growth YoY (the pack has no end-market growth); ELECON and THERMAX order intake / revenue are 1.17x and 1.18x (d), not used for rank because the other three print none. Criterion (3) is the YoY pp change in the pack P&L. Final rank = mean of (2) and (3); ties broken by criterion (3).
| fundamentals rank | ticker | crit (2) rank (revenue YoY) | crit (3) rank (margin pp) | mean | P/E on 5y avg EPS (main) | EV/EBITDA TTM (cross-check) |
|---|---|---|---|---|---|---|
| 1 | ELECON | 3 (+10.6%) | 1 (+1.4) | 2.0 | 32.60x | 29.28x |
| 2 | THERMAX | 2 (+11.4%) | 2 (0.0) | 2.0 | 54.51x | 34.36x |
| 3 | KIRLOSENG | 1 (+17.1%) | 4 (-4.8) | 2.5 | 62.48x | 24.38x |
| 4 | POWERICA | 5 (+1.9%) | 3 (-0.6) | 4.0 | 40.31x | 19.78x |
| 5 | CUMMINSIND | 4 (+4.1%) | 5 (-6.6) | 4.5 | 72.37x | 47.88x |
Valuation context (pack workbook 3): median P/E on 5y avg EPS 54.51x, EV/EBITDA 29.28x. No peer left out; none is blocked or overridden. THERMAX EBITDA margin is ND in the peer table but printed in the pack P&L (7.0%), which is used for criterion (3).

## 2. Weakest holding per sub-sector (card marks, not price)
- **heavy_electrical: SIEMENS.** One core KPI R (`ebitda_margin` 11.0% vs 12.8% a year ago, worse YoY two quarters running; infra HOLD-REVIEW) and an A on `order_inflow`; CGPOWER has no R or A on a shared KPI, ENRIN has one A (`order_inflow`) and no R. SIEMENS is also eighth of 14 in the ranking above (CGPOWER seventh, ENRIN second).
- **capital_goods: no holding.** Candidates here are measured against the group's weakest holding, SIEMENS.

## 3. Shortlist for wave-2 cards (max 3 per group, max 2 per sub-sector)
Funnel defaults: heavy_electrical TDPOWERSYS, GVT&D; capital_goods POWERICA, ELECON. Top half = ranks 1-7 of 14 (heavy_electrical), ranks 1-3 of 5 (capital_goods).

| ticker | sub-sector | status | own fundamentals rank | decision | vs_weakest |
|---|---|---|---|---|---|
| GVT&D | heavy_electrical | eligible | 5 of 14 | keep (funnel default, in top half) | SIEMENS |
| TARIL ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.12 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. | heavy_electrical | override | 1 of 14 (2 of 3 criteria) | swap in for TDPOWERSYS: best-ranked eligible or override name not yet shortlisted | SIEMENS |
| ELECON | capital_goods | eligible | 1 of 5 | keep (funnel default, in top half) | SIEMENS (no holding in capital_goods) |

Dropped:
- TDPOWERSYS (funnel default): rank 9 of 14, not top half (crit (2) order book / TTM revenue 0.92x, rank 12).
- POWERICA (funnel default): rank 4 of 5, not top half (revenue +1.9%, margin -0.6 pp; no inflow figure, book not inflow). Best-ranked replacement would be THERMAX (rank 2 of 5), but the group cap of 3 is reached: THERMAX is the next name if the manager wants a fourth. THERMAX caution: its 3% power share is of the order book, so the 40% gate is not shown (view B1).
- Others (POWERINDIA, BHEL, QPOWER ranks 3-6 in heavy_electrical): not shortlisted; TARIL already takes the swap slot and the sub-sector cap is 2.
- KANOHAR: BLOCKED (liq_perc_days 76.27 vs cut-off 90), never shortlisted.

Caution on TARIL (⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.12 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.): the rank 1 rests on 2 of 3 criteria (no absolute inflow; +97% YoY only); margin and revenue are standalone; working-capital days 154 (concall) are the one weak figure; peer P/E on 5y avg EPS 76.13x is below the 147.2x median (context only).

## 4. D-items
**None.** The only R on a shared KPI is SIEMENS `ebitda_margin`, labelled `mixed` (7 of 14 other names fell YoY, 7 rose); SIEMENS `order_inflow` A and ENRIN `order_inflow` A are `cannot label`. Only `sector-wide` labels make D-items, so none are written. The labels are listed as notes in `electrical_equipment_view.md` section A3. SIEMENS's HOLD-REVIEW rests on one core R (`ebitda_margin`) with a mixed label.
