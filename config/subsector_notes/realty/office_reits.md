# Realty: office rent-owners (office REITs and the office-campus owner)

Cycle 2026Q4 setup note. A lasting "how to read" guide, not this quarter's verdict. No weights, no buy/sell. Content from `realty_tracker/LEARN_realty_analysis.md` (LEARN) and `realty_tracker/CLAUDE.md` (RT) is cited; new judgement is marked **(proposed)**.

Members (holdings with approved profiles): EMBASSY, MINDSPACE, BIRET, KRT, BAGMANE (a listed office REIT, here treated with this group; the profile business type is `rent_owner`).

## 1. What it is and how it makes money
- Owns leased Grade-A office parks and collects rent: leasable area x occupancy x rent per sq ft = rental revenue; less property costs = NOI; less interest, fees and tax = NDCF; at least 90% paid out = DPU (LEARN s5.1).
- Offices are most of the value in each profile; hotels and solar are small and sit outside the rent template (e.g. Embassy offices 93% of GAV, deck p.35, per its profile; Bagmane about 96% office by market value, deck market-value table, per its profile).

## 2. The KPIs that matter, and why
1. **NOI growth YoY, and like-for-like where disclosed.** The core growth number; REIT PAT is distorted (LEARN s5.1; RT REIT mark table). Profile id: `noi`.
2. **DPU growth and distribution yield.** What holders are paid (LEARN s5.2). Profile id: `distribution_per_unit` (Embassy, Bagmane).
3. **Committed occupancy and leasing.** Occupancy trend, area leased, re-leasing spread or MTM (LEARN s5.1). Profile ids: `occupancy_by_area`, `committed_occupancy`, `reletting_mtm`, `mtm_potential`.
4. **Balance sheet: LTV (net debt / GAV) and cost of debt, and floating share.** Profile ids: `net_debt_to_gav`, `ltv`, `avg_debt_cost`, `cost_of_debt`.
5. **NAV per unit** (independent valuer, half-yearly) for the price-vs-NAV check. Profile id: `nav_per_unit`.

## 3. The cycle: drivers, how to read the phase, current reading
- **Drivers:** office demand (global capability centres and tenant hiring) (proposed); supply in each city; interest rates, because REIT prices react to rates more than to the property cycle (LEARN s4.2, s5.2); the rental reversion gap (MTM) on expiring leases.
- **Reading the phase:** occupancy up or down YoY, spread positive or negative, DPU rising, share of floating-rate debt against the rate direction (RT REIT mark table; LEARN s5.1).
- **Current reading:** not set: to be read from the sub-sector workbook.

## 4. Valuation
- **Main method:** NAV and distribution yield (`rent_owner` default in `config/business_types.yaml`, status: proposed). Distribution yield = annual DPU / unit price, compared with the 10-year government yield on the same day (LEARN s5.2). NAV per unit comes from the deck.
- **Adjustment for this sub-sector (proposed):** use the REIT's own declared DPU from the deck, not the screener yield, because the screener figure is only the dividend part of the distribution.
- **Cross-check:** cap rate on NOI (EV/EBITDA stand-in); P/B; net debt to value (`business_types.yaml`).
- **Not used and why:** P/E, because depreciation and fair-value items distort earnings (BIRET PAT +464% in Q3 FY26 meant little; LEARN s5.1).
- **Normal range: none built.** In `valuation_metrics.csv` (market cap 2-Dec-26 or screener 9-Dec-26), EMBASSY, MINDSPACE, BIRET and KRT, and also BAGMANE, have no net debt and no EV (no `rebal_data_bank` row; REITs are not in the data bank, RT "Known data gaps"). Their dividend yield (screener, 9-Dec-26) is a proxy that counts only the dividend part of the distribution and likely understates the real distribution. The file shows 0.11% for EMBASSY, 4.73% MINDSPACE, 4.21% BIRET, 3.05% KRT, 2.86% BAGMANE; these are not comparable with deck DPU yields, so no range is built from them. P/B (screener basis) is shown for reference only: EMBASSY 1.97, MINDSPACE 2.12, BIRET 1.42, KRT 1.11, BAGMANE 1.06. No history yet. Use deck DPU, NAV per unit and LTV on cards.

## 5. Ranking and filters
- **Rank on fundamentals (2-4):** (1) NOI growth (like-for-like if given), (2) DPU growth, (3) committed occupancy plus re-leasing spread, (4) LTV and cost of debt. Thresholds are in the RT REIT mark table.
- **Valuation is shown beside the ranking** (distribution yield from deck DPU, price vs NAV), never as a mark. RT already says yield, liquidity, QS and brokers are context and do not on their own move a REIT to review.
- **Filters:** compare REITs with each other ("vs REIT sleeve"), not with Nifty Realty, a developer-heavy index (RT benchmark caveat); market-cap rank <= 1000 once REIT rows exist in the data bank; model eligibility checks, where "nan" means missing data, not a fail (RT); liquidity (ADTV) shown.

## 6. Red flags and traps
- Reading REIT PAT instead of NOI and DPU (LEARN s5.1, s8).
- Judging on price alone; add back distributions (LEARN s8 item 6).
- Floating-rate debt: Embassy 42% floating per LEARN s5.1; Bagmane's debt is 100% floating per its profile (concall p.6, p.a.p.m. basis).
- Stale quarter: some Q2 FY27 numbers are from investor-day decks, not results decks (KRT, NXST); real Q2 numbers come from filings (RT "Known data gaps"). Bagmane's Q2 deck is a Q2 FY27 deck per its profile.
- Pledge flags for BIRET and NXST are unverified (RT, DQ-96).
- Sponsor or manager governance events (RT REIT action rule: EXIT trigger).
- **Occupancy basis differs:** Embassy reports occupancy by area 90% and by value 93% (Sep-26, deck p.19); compare like with like (proposed).

## 7. Hypothesis template (stock card)
"[REIT] earns [x%] NOI growth ([like-for-like if given]) on committed occupancy of [y%] with a re-leasing spread / MTM of [z%]. DPU is [up / down x%] YoY and LTV is [x%] at a cost of debt of [y%]. It holds up if [leasing of named vacant area] closes by [date]. It breaks if [occupancy falls more than 3 pp YoY / DPU is cut / LTV passes 40%] (RT action rule). Valuation beside it: distribution yield [from deck DPU] against the 10-year yield, price vs NAV [deck, page]."

## 8. Macro to watch, with sources (no values unless sourced)
- 10-year government bond yield (RBI / CCIL daily series) and the RBI repo rate (RBI MPC statements).
- Office leasing and market rents by city: quarterly reports from property consultants, for example Cushman & Wakefield (Embassy's profile uses a C&W market-rent basis, deck p.6, p.20), JLL, CBRE. (accepted by manager 2026-12-12)
- Valuer NAV updates published in each REIT's half-yearly results.
- REIT results and databooks on each REIT's investor-relations page and on NSE/BSE.

## 9. What changed this quarter
Dec-26 is the setup quarter, so this lists only sourced items.
- Embassy Q2 FY27: occupancy by area 90% and by value 93% (Sep-26), H1 DPU Rs 13.38, NAV Rs 524.74 per unit, net debt / GAV 30%, average debt cost 7.33% (profile, deck p.19, p.32, p.35, p.33).
- Bagmane Q2 FY27: committed occupancy 99.0% (30-Sep-26), DPU Rs 1.55, NAV Rs 113.6 per unit, LTV 4% (profile, deck p.5, p.9-11).
- Real Q2 FY27 REIT filings were frozen in `realty_tracker/rebalance_2026Q4/data/filings/` and extracted to `reit_q2_trend_guidance_{A,B}_2026-12-04.csv` (RT).
- Bagmane (added 16-Sep-26) still needs a written rationale in Dec26 (RT).
