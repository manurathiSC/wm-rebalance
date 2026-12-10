# Sub-sector note: Power transmission utilities and InvITs

Portfolio: Infra (SCTR_0005). Sub-sector id: `transmission`. Cycle: 2026Q4 (setup quarter). Business type: regulated_return (POWERGRID, Adani Energy Solutions); contracted_cash_flow (InvITs such as IndiGrid). Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (4): ADANIENSOL, INDIGRID, PGINVIT, POWERGRID. Held in Infra: INDIGRID, POWERGRID. Approved profiles: INDIGRID, POWERGRID.

## 1. What it is and how it makes money
Build and run high-voltage lines and substations. Old assets earn a cost-plus return (RTM). New ones are won by tariff-based competitive bidding (TBCB) and earn a fixed annual tariff for 35 years. InvITs own such assets and pay out cash as distribution per unit (DPU). Source: LEARN_infra_analysis.md 3.1; POWERGRID profile.

## 2. The KPIs that matter, and why
- Capex and capitalisation vs the FY guide (config; POWERGRID: FY27 capitalisation Rs 25,000-30,000 cr, deck p.7, 3-Nov-26).
- Project wins (TBCB): annual tariff won, works in hand and bid pipeline (config; profile ids `works_in_hand`, `bidding_pipeline`).
- System availability vs the incentive threshold (config; profile id `availability`).
- DPU vs guidance, for InvITs (config; IndiGrid id `dpu`).
- Leverage: net debt / EBITDA, or net debt / AUM for InvITs (config; IndiGrid `net_debt_to_aum`).

## 3. The cycle
- Drivers and phase reading: Transmission capex plans (CEA/MoP), TBCB award flow, right-of-way and clearances (named by POWERGRID management as the main bottleneck, Q2 FY27 call), and the 10-year G-sec yield for the yield vehicles. Phase read (proposed): build-out phase while works in hand exceed several years of capitalisation; slowdown when awards or capitalisation fall behind guide.
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: P/B against the regulated RoE for regulated utilities. For InvITs: distribution yield against the 10-year G-sec, and NAV per unit (business-type defaults).
- Cross-check: P/E on 5-year average EPS; EV/EBITDA; dividend yield (regulated default). InvIT: EV/EBITDA, remaining concession life.
- What not to use, and why: EV/EBITDA as the main measure for the regulated names (default). P/E for InvITs (depreciation distorts, cash is distributed).
- Adjustment from the default: Defaults kept; the sub-sector holds two business types and each stock follows its own (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - P/B: 2.59x to 6.39x, median 2.78x, n=3 (ADANIENSOL, INDIGRID, POWERGRID)
  - dividend yield: 3.32% to 6.85%, median 5.08%, n=2 (INDIGRID, POWERGRID)
  - P/E on 5-year average EPS: 17.01x to 92.07x, median 54.54x, n=2 (ADANIENSOL, POWERGRID)
  - EV/EBITDA (TTM): 11.19x to 33.54x, median 22.36x, n=2 (ADANIENSOL, POWERGRID)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Capitalisation vs FY guide; (2) Works in hand and TBCB wins; (3) System availability (or DPU vs guide for InvITs); (4) Leverage (net debt / EBITDA or LTV).
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; InvITs: numbers come from trust IR or the data bank, not the model workbook (config `trusts`). Do not rank an InvIT against a utility on the same table without saying so (proposed).

## 6. Red flags and traps
- Capex rising while the capitalisation guide is cut (LEARN 3.1).
- InvIT NAV falling on rates.
- Right-of-way delays.
- Only 2-3 names have values, so the peer range is thin.

## 7. Hypothesis template
> [Company] earns a fixed RoE on a regulated base growing about [x]% a year. The thesis holds if capitalisation reaches [FY guide] and works in hand stay near [Rs y]. It breaks if capitalisation runs below guide for two quarters or the 10-year G-sec rises sharply (lower fair P/B). (LEARN 3.1 frame)

## 8. Macro to watch
- CEA transmission lines (ckm) and substations (MVA) added (CEA monthly progress report)
- TBCB projects awarded (Ministry of Power / NCT)
- 10-year G-sec yield (RBI / CCIL)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- POWERGRID H1 FY27: TBCB wins with annual tariff Rs 8,107 cr; works in hand Rs 2.20 lakh cr at 30-Sep-26 (deck p.12-13, 3-Nov-26).
- POWERGRID FY27 capex guide Rs 37,000-40,000 cr (deck p.7).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
