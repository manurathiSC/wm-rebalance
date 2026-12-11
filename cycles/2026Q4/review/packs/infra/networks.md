# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `networks`, Q2FY27 (cycle 2026Q4)

Built 2026-12-11 by `rebal.py subsector-pack` from frozen files. Sub-sectors: transmission, telecom_towers. Holdings in this group: INDIGRID, POWERGRID. Universe names: 5.

Benchmark Nifty 500. Returns file for context: `infra_tracker/rebalance_2026Q4/data/returns_SCTR_0005.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| telecom_towers | 1 | INDUSTOWER | eligible | 54.9 | True |  |
| transmission | 1 | ADANIENSOL | eligible | 50.8 | True |  |
| transmission |  | PGINVIT | eligible |  | False |  |

## 2. Sub-sector `transmission`: Power transmission utilities and InvITs

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `capex_capitalisation` (shared): Capex and capitalisation: capex spent and assets capitalised vs the FY guide
- `project_wins_tbcb` (shared): Project wins (TBCB): projects won in the quarter (cost, count); bid pipeline
- `availability` (shared): System availability: availability % vs the incentive threshold
- `dpu` (shared): DPU (InvIT): distribution per unit vs guidance
- `leverage` (shared): Leverage: net debt / EBITDA (LTV for InvIT)

Nudge questions: Is the 'transmission super-cycle' showing up in their own wins and capitalisation, or only in sector talk? | InvIT: DPU sustainability and acquisition pipeline; 10-year G-sec moves drive the price.

Macro indicators listed: CEA transmission line (ckm) and substation (MVA) added; TBCB projects awarded (MoP/NCT); 10y G-sec yield

### Sub-sector note (`config/subsector_notes/infra/transmission.md`; lasting; items marked proposed are not yet approved)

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

### Workbook 1: members (4) and peer table of the shared KPIs (`transmission/peer_table.csv`, 20 rows)

Members: INDIGRID (held); POWERGRID (held); ADANIENSOL (eligible); PGINVIT (eligible)

**availability**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| INDIGRID | held | Q2 FY27 | 99.37% | % | not stated |  | INDIGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | ok | same figure as K11 (transmission revenue-basis availability) |
| POWERGRID | held | H1 FY27 | 99.81% | % | not stated |  | POWERGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-03 | ok | above 99.75% incentive level (p.8) |
| ADANIENSOL | eligible | Q2 FY27 | 99.75% | % | not stated |  | ADANIENSOL/screener/Q2FY27/ppt_Oct_2026.txt: p.27 | 2026-10-23 | ok | Revenue-weighted, provisional; p.9 text rounds to 99.8% |
| PGINVIT | eligible | Q2 FY27 | 99.75% | % | not stated |  | PGINVIT/screener/Q2FY27/transcript_Dec_2026.txt: p.4 | 2026-11-25 | definition_changed | Call: average across all SPVs exceeded 99.75 percent, provisional, awaiting RPC certificate; deck p. |

**capex_capitalisation**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| INDIGRID | held | Q2 FY27 |  |  |  |  |  | 2026-11 | not_disclosed | searched deck and concall |
| POWERGRID | held | Q2 FY27 | 9,099 | Rs cr | consolidated |  | POWERGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-03 | ok | Q2 FY27 capex from chart; Q2 FY27 capitalisation 4,023 |
| ADANIENSOL | eligible | Q2 FY27 | 4,353 | Rs cr | not stated |  | ADANIENSOL/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-23 | ok | Q2 capex; capitalisation not printed in deck |
| PGINVIT | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-25 | not_disclosed | Deck p.9 NDCF bridge has a CAPEX label but values do not map to labels reliably, so not used; no cap |

**dpu**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| INDIGRID | held | Q2 FY27 | 4.12 | Rs per unit | not stated |  | INDIGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11 | ok |  |
| POWERGRID | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-03 | not_disclosed | searched deck and concall; no InvIT distribution per unit in pack |
| ADANIENSOL | eligible | Q2 FY27 |  |  |  |  |  | 2026-10-23 | not_disclosed | searched deck and concall |
| PGINVIT | eligible | Q2 FY27 | 3.00 | Rs per unit | not stated |  | PGINVIT/screener/Q2FY27/ppt_Dec_2026.txt: p.12 | 2026-11-25 | ok | Q2 FY27 distribution; call p.4 also says Rs 3 per unit |

**leverage**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| INDIGRID | held | Q2 FY27 | 60.4% | % | not stated |  | INDIGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11 | ok | Net Debt/AUM as printed; no net debt/EBITDA printed |
| POWERGRID | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-03 | not_disclosed | searched deck and concall; net debt/EBITDA not printed (debt:equity is K15) |
| ADANIENSOL | eligible | 1HFY27 | 3.63x | x | consolidated |  | ADANIENSOL/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-23 | definition_changed | Printed for 1HFY27 not Q2 FY27 (Net Debt to EBITDA); net debt 41,067 Cr |
| PGINVIT | eligible | Q2 FY27 | 4.68% | % | not stated |  | PGINVIT/screener/Q2FY27/ppt_Dec_2026.txt: p.6 | 2026-11-25 | definition_changed | Printed as net borrowing ratio (InvIT basis), not net debt / EBITDA |

**project_wins_tbcb**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| INDIGRID | held | Q2 FY27 | 1,24,644 | Rs cr | not stated |  | INDIGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11 | ok | active bids worth (pipeline), not projects won in the quarter |
| POWERGRID | held | H1 FY27 | 8,107 | Rs cr | not stated |  | POWERGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11-03 | definition_changed | annual tariff; H1 FY27 wins (9 ISTS + 2 InSTS) to 31 Oct 2026, not Q2 only |
| ADANIENSOL | eligible | Q2 FY27 | two | projects | not stated |  | ADANIENSOL/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-23 | ok | Vizag Power Transmission and Satara Power Transmission; ~2,000 ckm; ~INR 1,474 Cr annual tariff |
| PGINVIT | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-25 | not_disclosed | No TBCB project win printed for Q2; consortium with POWERGRID for TBCB bids around Rs 500 crores und |

### Workbook 2: peer quarterly P&L (`transmission/peer_pnl.csv`, 32 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| INDIGRID | held | 827.0 | 862.0 | 2240.0 | 1087.0 | 1315.0 | +59.0% |
| POWERGRID | held | 11476.0 | 12395.0 | 11666.0 | 11497.0 | 11816.0 | +3.0% |
| ADANIENSOL | eligible | 6596.0 | 6730.0 | 7443.0 | 9711.0 | 10076.0 | +52.8% |
| PGINVIT | eligible | 317.0 | 317.0 | 311.0 | 311.0 | 314.0 | -0.9% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| INDIGRID | held | 86.3 | 88.5 | 39.7 | 80.0 | 61.9 | -24.4 |
| POWERGRID | held | 78.9 | 85.6 | 45.5 | 82.0 | 82.2 | +3.3 |
| ADANIENSOL | eligible | 29.6 | 29.6 | 28.8 | 31.0 | 30.8 | +1.2 |
| PGINVIT | eligible | 129.0 | 93.7 | 94.5 | 93.2 | 105.1 | -23.9 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| INDIGRID | held | 39.0 | 100.0 | 185.0 | 246.0 | 79.0 | +102.6% |
| POWERGRID | held | 3566.0 | 4185.0 | 4546.0 | 3598.0 | 3866.0 | +8.4% |
| ADANIENSOL | eligible | 557.0 | 574.0 | 723.0 | 1237.0 | 1364.0 | +144.9% |
| PGINVIT | eligible | 279.0 | 198.0 | 244.0 | 185.0 | 214.0 | -23.3% |

### Workbook 3: valuation (`transmission/valuation.csv`, 77 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INDIGRID | held | 18663.0 | n/m out | 31.2 | n/m out | n/m out | 2.78 | 6.85 | n/m out | n/m out | 3336.0 | n/m out |
| POWERGRID | held | 260184.4 | 11.19 | 16.0649 | 17.01 | 1.043 | 2.5891 | 3.32 | 131937.3 | 392121.7 | 35056.0 | 18.3366 |
| ADANIENSOL | eligible | 162518.4 | 33.54 | 43.8291 | 92.07 | 2.221 | 6.3914 | n/m out | 41467.2 | 203985.6 | 6082.6 | 18.3366 |
| PGINVIT | eligible | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out |
| **min** | | 18663.0 | 11.19 | 16.06 | 17.01 | 1.04 | 2.59 | 3.32 | 41467.2 | 203985.6 | 3336.0 | 18.34 |
| **median** | | 162518.4 | 22.36 | 31.2 | 54.54 | 1.63 | 2.78 | 5.08 | 86702.25 | 298053.65 | 6082.6 | 18.34 |
| **max** | | 260184.4 | 33.54 | 43.83 | 92.07 | 2.22 | 6.39 | 6.85 | 131937.3 | 392121.7 | 35056.0 | 18.34 |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: FY26 (fallback: no 4 consecutive quarter / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: FY26 (fallback: no 4 consecutive quarter / stock_master.csv operating_profit_2026 / 1e7 / 2026-03-31; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`transmission/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| CEA transmission line (ckm) and substation (MVA) added |  |  |  |  |  |  | to fetch |
| TBCB projects awarded (MoP/NCT) |  |  |  |  |  |  | to fetch |
| 10y G-sec yield |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`transmission/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/transmission.md secti |  | Transmission capex plans (CEA/MoP), TBCB award flow, right-of-way and clearances (named by POWERGRID management as the main bottleneck, Q2 FY27 call), and the 10-year G-sec yield for the yield vehicles. Phase read (proposed): build-out phase while works in hand exceed several years of capitalisation; slowdown when awards or capitalisation fall behind guide. |
| Current reading |  | config/subsector_notes/infra/transmission.md secti |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 72.0 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 82.6 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 27.9 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 55.5 % (n=4, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`transmission/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/transmission/transmission_workbook.xlsx` (do not read it; it is the same data).

## 3. Sub-sector `telecom_towers`: Telecom towers

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `tenancies_towers` (shared): Tenancies and towers: additions; tenancy ratio
- `receivable_days` (shared): Receivables: collections from weaker telcos

Nudge questions: none

Macro indicators listed: telecom capex (5G rollout)

### Sub-sector note (`config/subsector_notes/infra/telecom_towers.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Telecom towers (adjacent ring)

Portfolio: Infra (SCTR_0005). Sub-sector id: `telecom_towers`. Cycle: 2026Q4 (setup quarter). Business type: contracted_cash_flow. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (1): INDUSTOWER. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Own towers and lease space to mobile operators on long contracts. Revenue is tenancies x rent per tenant, so it is rental-like. Source: LEARN_infra_analysis.md 3.15.

## 2. The KPIs that matter, and why
- Tenancies, towers and tenancy ratio (config; LEARN 3.15: ratio 1.63x).
- Rent per tenant (LEARN 3.15).
- Receivables: collections from weaker telcos (config).
- Pre-Ind AS EBITDA (LEARN 3.15).

## 3. The cycle
- Drivers and phase reading: Telecom capex and 5G rollout, tenant exits and renewals, collections from weaker telcos. Phase read (proposed): from net tenancy additions and rent per tenant trend.
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA, pre-Ind AS where disclosed (default `contracted_cash_flow`).
- Cross-check: DCF of contracted rent; remaining contract life (default). Terminal value share of the DCF (LEARN 3.15: 43% of EV, (d)).
- What not to use, and why: P/E (depreciation and amortisation distort, default).
- Adjustment from the default: Default kept; yield is dropped as primary because the company is not an InvIT (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): one name only, 10.42x (INDUSTOWER); not a range
  - P/E (LTM): one name only, 14.07x (INDUSTOWER); not a range

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Net tenancy additions; (2) Rent per tenant; (3) Collections from weaker telcos.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; one-name sub-sector.

## 6. Red flags and traps
- Large tenant renewal discounts.
- Collections failing.
- Ind AS vs pre-Ind AS EBITDA mix-ups.

## 7. Hypothesis template
> [Towerco] adds tenancies at [x] a quarter with rent per tenant [stable/falling]; value is a DCF of contracted rent. It breaks if a telco's renewals come with large discounts or collections fall. (LEARN 3.15 frame)

## 8. Macro to watch
- Telecom capex and 5G rollout (TRAI quarterly performance indicators; operator filings)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Indus Towers: tenancy ratio 1.63x, rent per tenant Rs 41,036 a month, -1.6% YoY (LEARN 3.15; evidence file). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Workbook 1: members (1) and peer table of the shared KPIs (`telecom_towers/peer_table.csv`, 2 rows)

Members: INDUSTOWER (eligible)

**receivable_days**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| INDUSTOWER | eligible | Q2 FY27 | 47.9 | INR b | not stated |  | INDUSTOWER/broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac3: p.2 | 2026-10-28 | ok | receivables level, not days; receivable-days chart on p.11 not read as a number |

**tenancies_towers**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| INDUSTOWER | eligible | Q2 FY27 | 7,903 | count | not stated |  | INDUSTOWER/broker/Q2FY27/Main_INDUSTOWER_Q2FY27_3b9cac3: p.7 | 2026-10-28 | ok | net macro tenancy additions; net macro tower adds 2,869 on same page |

### Workbook 2: peer quarterly P&L (`telecom_towers/peer_pnl.csv`, 8 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| INDUSTOWER | eligible | 8188.0 | 8146.0 | 8101.0 | 8431.0 | 8516.0 | +4.0% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| INDUSTOWER | eligible | 55.8 | 54.8 | 54.6 | 53.1 | 53.9 | -1.9 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| INDUSTOWER | eligible | 1839.0 | 1776.0 | 1793.0 | 1746.0 | 1793.0 | -2.5% |

### Workbook 3: valuation (`telecom_towers/valuation.csv`, 44 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INDUSTOWER | eligible | 100032.1 | 10.42 | 14.0744 | 16.42 | 1.167 | 2.5232 | n/m out | 11188.4 | 111220.5 | 10672.4 | 21.0621 |
| **min** | | 100032.1 | 10.42 | 14.07 | 16.42 | 1.17 | 2.52 |  | 11188.4 | 111220.5 | 10672.4 | 21.06 |
| **median** | | 100032.1 | 10.42 | 14.07 | 16.42 | 1.17 | 2.52 |  | 11188.4 | 111220.5 | 10672.4 | 21.06 |
| **max** | | 100032.1 | 10.42 | 14.07 | 16.42 | 1.17 | 2.52 |  | 11188.4 | 111220.5 | 10672.4 | 21.06 |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: FY26 (fallback: no 4 consecutive quarter / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: FY26 (fallback: no 4 consecutive quarter / stock_master.csv operating_profit_2026 / 1e7 / 2026-03-31; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`telecom_towers/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| telecom capex (5G rollout) |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`telecom_towers/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/telecom_towers.md sec |  | Telecom capex and 5G rollout, tenant exits and renewals, collections from weaker telcos. Phase read (proposed): from net tenancy additions and rent per tenant trend. |
| Current reading |  | config/subsector_notes/infra/telecom_towers.md sec |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 53.9 % (n=1, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 55.8 % (n=1, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 4.0 % (n=1, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | -2.5 % (n=1, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`telecom_towers/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/telecom_towers/telecom_towers_workbook.xlsx` (do not read it; it is the same data).

## 4. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)

### INDIGRID (`cycles/2026Q4/cards/INDIGRID.md`, `INDIGRID.json`)

Checker verdict: **fail** (2 issues; `checks/INDIGRID.json`).

# IndiGrid Infrastructure Trust (INDIGRID): infra HOLD

**Thesis (one line):** Proposed (setup quarter): a listed transmission-led InvIT held for contracted, fixed-tariff cash flow paid out as DPU (FY27 guide Rs 16.48), with growth from the EnerGrid acquisition pipeline.
**Quarter in one line:** Distribution held on guidance (DPU Rs 4.12, +3.0% YoY, FY27 guide Rs 16.48 kept) while the trust paid out more than it generated (Rs 392 cr vs NDCF Rs 380 cr), NAV per unit fell 6.7% YoY on non-cash valuation inputs, and a substation fire at GPTL pulled availability just under the 99.5% target.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

All seven hard checks pass (pack s.1); no dedicated review. Values vs cut-off:
- Liquidity (pack s.1): % days 98.3051 vs >= 90; Rs 10 lakh as % of average daily value 0.7713 vs < 20; least-traded day 1.9102 vs < 50 (cut-offs from `config/review_triggers.yaml`); average Rs 12.965 cr/day.
- MF-SDP: MF shareholding 4.27% (pack s.1, 2026-11-20) vs cut-off 2.5% (mf_2_5 run). The pack's fail comment lists "sdp_gt100 [cutoff: 0.2, got: nan]" with no value: a missing value, not a fail; the flag column reads 1.
- Pledge: flag 1; pledge value not_found (B `code_pledged_pct`); promoter holding 1.1133% (B `code_promoter_holding_pct`, workbook 2026-11-20).
- PSU check (context): 1 (not PSU). The soft-check list in the fail comment is all "got: nan" (workbook has no score data for the trust); not a trigger.

### KPI marks (transmission / InvIT; against the company's own guidance and trend)
Marks use `mark_rule_default` (infra). Peer comparison is left to the sub-sector agent. "Not in pack" means the comparator is not in B or the pack tables.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source (row period, file, page) |
|---|---|---|---|---|---|
| DPU (`dpu`) | yes | G | Rs 4.12 per unit | Year ago Rs 4.00, +3.0%; FY27 guide Rs 16.48, "in-line with the annual DPU guidance" (kept). Last quarter not in pack. Mix: no dividend part this quarter (Q2 FY26 Rs 0.0907) | B `dpu` Q2 FY27, deck p.13, p.14; `guidance_dpu_fy27` deck p.18 |
| Capex and capitalisation (`capex_capitalisation`) | yes | n/d | not disclosed | Company gives no amount for augmentation / greenfield capex (`guidance_capex_plan_augmentation_and_greenfield`, deck p.18) | B `capex_capitalisation` Q2 FY27 (not_disclosed) |
| Project wins, TBCB (`project_wins_tbcb`) | yes | A | Active bids Rs 1,24,644 cr (pipeline, not wins in the quarter) | Row is a pipeline, so no win count or cost for the quarter; no prior value in pack. Acquisition guide: add about Rs 2,000 cr of EnerGrid assets in FY27 (deck p.18); Shongtong and Luhri signed (deck p.6). Mark is a judgement: pipeline large, wins not stated | B `project_wins_tbcb` Q2 FY27, deck p.10; `guidance_acquisitions_fy27` |
| System availability (`availability`) | yes | A | 99.37% (transmission, revenue-weighted) | Company target "sustain 99.5%+" (deck p.18): 0.13 pp below (d 99.5 - 99.37). Cause: GPTL fire on 8-Aug-26, full operations by May 2027 (deck p.11). Last quarter and year ago not in pack | B `availability` Q2 FY27, deck p.11; `guidance_availability_target` |
| Leverage (`leverage`) | yes | G | Net debt/AUM 60.4% | Inside the 70% cap (deck p.3); mgmt raises capital at 64-65% and has no plan now (call p.8). Last quarter and year ago not in pack, so direction unknown | B `leverage` Q2 FY27, deck p.6; `guidance_leverage_ceiling_and_capital_raising` |
| Reported revenue (`reported_revenue`) | no | A | Rs 1,315 cr | Year ago Rs 827 cr, +59.0%; last quarter Rs 1,087 cr (screener Jun 2026). Rs 443 cr is service concession accounting contribution (34% of the total, deck p.13); growth is from acquisitions (mgmt, call p.5-6). Helped by the accounting line, so A | B `reported_revenue` Q2 FY27, deck p.13; pack s.2 |
| Operational revenue (`operational_revenue`) | no | G | Rs 872 cr | Year ago +8.4% (deck p.6, p.13). Last quarter not in pack. No guidance | B `operational_revenue` Q2 FY27, deck p.6 |
| Operational EBITDA margin (`operational_ebitda_margin`) | no | A | 85.4% | Operational EBITDA Rs 782 cr (deck p.13). Year-ago margin not in pack. 782 / 872 = 89.7% (d), which does not match the printed 85.4%: see Data gaps | B `operational_ebitda_margin` Q2 FY27, deck p.6 |
| NDCF generated (`ndcf_generated`) | no | A | Rs 380 cr | Year ago Rs 363 cr, +4.7% (deck p.13). Per unit: 380 / 95.26 = Rs 3.99 vs 363 / 83.45 = Rs 4.35 (d), -8.3% on 14.2% more units (d 95.26 / 83.45). Total up, per unit down | B `ndcf_generated` Q2 FY27, deck p.13, p.14 |
| Net debt / AUM (`net_debt_to_aum`) | no | G | 60.4% | Same row as `leverage` | B `net_debt_to_aum` 30-Sep-26, deck p.6, p.16 |
| Average cost of debt (`avg_cost_of_debt`) | no | A | 7.46% | No guidance or comparator in pack; 86% of Rs 215 bn gross borrowing is fixed-rate (deck p.16) | B `avg_cost_of_debt` 30-Sep-26, deck p.16 |
| EBITDA / interest (`ebitda_to_interest`) | no | A | 1.99x | No guidance or comparator in pack | B `ebitda_to_interest` Q2 FY27, deck p.16 |
| NAV per unit (`nav_per_unit`) | no | A | Rs 138.5 | Year ago Rs 148.4, -6.7% (d 138.5 / 148.4 - 1). Mgmt: about 50% of the fall is the risk-free rate, 25-30% the SPV tax rate, "all of these are non-cash items" (call p.8). Last quarter not in pack | B `nav_per_unit` 30-Sep-26, deck p.14 |
| Units outstanding (`units_outstanding`) | no | A | 95.26 cr | Year ago 83.45 cr: +14.2% (d), after a fundraise this year (mgmt, call p.6). Dilution flag, not a performance mark | B `units_outstanding` Q2 FY27, deck p.14 |
| Transmission availability (`transmission_availability`) | no | A | 99.37% | Same figure as `availability`; p.6 prints 99.4% (rounded) | B `transmission_availability` Q2 FY27, deck p.11 |
| Solar CUF (`solar_cuf`) | no | G | 22% | Year ago 20.9% (deck p.11); generation 562.3 MU vs 533.3 MU | B `solar_cuf` Q2 FY27, deck p.11 |
| BESS round-trip efficiency (`bess_rte`) | no | G | 88.56% | Contractual requirement 85% (deck p.11) | B `bess_rte` Q2 FY27, deck p.11 |
| Collections, transmission (`collections_transmission`) | no | A | 103% | Year ago 108%; last quarter 95% (deck p.13 chart). DSO 37 days vs 35 days Sep-25. Above 100%, below the year-ago level | B `collections_transmission` Q2 FY27, deck p.13 |

**Balance sheet:** net debt/AUM 60.4% (30-Sep-26); gross borrowing about Rs 215 bn, cash Rs 15.68 bn (deck p.16). FY27 refinancing Rs 8.5 bn (deck p.16). Direction vs last quarter not in pack.
**Cash flow:** operating cash flow not in pack (workbook CFO blank; trusts are not covered). NDCF is the cash measure: row above.
**Profit (low weight):** A. Net profit Rs 79 cr (B `code_net_profit`, screener 2026-12-09) vs Rs 39 cr year ago (+Rs 40 cr, d) and Rs 246 cr last quarter (pack s.2). EPS Rs 0.79. Mgmt: "We do not track PAT as a number" (call p.12). Interest Rs 431 cr and depreciation Rs 306 cr in the quarter (B).

### Guidance and earnings quality
- **DPU guidance: kept.** Rs 16.48 for FY27 ("in line with the annual DPU guidance", deck p.14). FY28: "Yes, most likely it will remain at least INR16.48. Will it go up or not? That decision will come in the quarter four results" (call p.12). Misses or cuts in the last four quarters: none found in the pack; earlier-quarter guidance is not in the pack, so the count is not verified.
- **Other guidance:** acquisitions of about Rs 2,000 cr in FY27 (deck p.18); about Rs 12,000 cr of EnerGrid projects under agreement over 3-4 years (call p.11); GPTL full operations by May 2027 (deck p.11). No amount is guided for capex.
- **Payout vs generation:** distribution about Rs 392 cr vs NDCF generated Rs 380 cr, so about Rs 12 cr came from reserves, leaving about Rs 510 cr (deck p.15; call p.6, via profile). The distribution table prints about Rs 396 cr (deck p.14): two deck numbers, shown not resolved. Reserve of Rs 510 cr / 392 = 1.3 quarters of distribution (d); the profile says about 1.5 quarters on its own base.
- **DPU make-up:** interest Rs 3.1878 and capital repayment Rs 0.9322; dividend nil vs Rs 0.0907 and other income Rs 0.0644 a year ago (deck p.14). Mgmt says the split follows the tax law (call p.8).
- **Revenue and one-offs:** Rs 443 cr of reported revenue is service concession accounting contribution, which the deck does not explain (deck p.13). Other income Rs 70 cr (B `code_other_income`). Screener operating profit Rs 814 cr (B `code_operating_profit`) vs deck reported EBITDA Rs 858 cr (deck p.13): two sources, deck used.
- **Profit vs cash:** PAT fell sequentially while NDCF rose year on year: mgmt says acquisition interest comes before acquired EBITDA (call p.12-13). Tax: PBT Rs 146 cr less net profit Rs 79 cr = Rs 67 cr (d).
- **Net debt direction and working capital:** net debt/AUM 60.4%; prior value not in pack. Transmission DSO 37 days (35 a year ago); solar DSO 35 days (51 a year ago); government receivable detail not in pack (deck p.13).

### Return since the last rebalance
-6.1% (2026-09-16 to 2026-12-03), -12.8 pp vs benchmark (pack s.3, `returns_SCTR_0005.csv`). Contribution to the portfolio -0.32 pp. Split: sub-sector -9.2 pp, stock-specific -3.6 pp; the three sub-sector peers returned -2.5%. Dated cause of the stock-specific part: no cause found. The two news items in the window are positive or neutral (Rajasthan BESS COD 2026-10-27; SPV amalgamation withdrawn 2026-10-29), and the Q2 results and NAV fall came on the 2026-11-06 call; none can be tied to the move from the pack.

### The story
1. **Investment hypothesis.** Management (call p.12): "once we have increased the DPU, we have a fairly good confidence that we will be able to maintain it for a few years". Street: no broker report this quarter (pack s.6). What has to be true: NDCF per unit supports Rs 16.48 without reserve drawdown; acquisitions are financed without leverage past the 64-65% zone; availability returns to 99.5% as GPTL is restored.
2. **Catalysts.** DPU decision for FY28 at the Q4 FY27 board meeting (call p.12). GPTL full operations by May 2027 (deck p.11). About Rs 2,000 cr of EnerGrid assets in FY27 (deck p.18). Shongtong COD Q4 FY29 and Luhri COD Q3 FY30 (deck p.6). The Rajasthan BESS (250 MW / 500 MWh) is commissioned (COD 2026-10-27, news pack s.8).
3. **Risks, ranked.** (a) Distribution cover: NDCF Rs 380 cr vs distribution Rs 392 cr; watch NDCF per unit (Rs 3.99 now, d). (b) Leverage into acquisitions: net debt/AUM 60.4% vs the 64-65% raise zone; EBITDA/interest 1.99x. (c) NAV: Rs 138.5, sensitive to the risk-free rate (mgmt cites 6.8 to 7.2%). (d) GPTL availability: 99.37% vs 99.5% target until May 2027. (e) Collections: transmission 103% vs 108% a year ago. (f) BESS competition: mgmt has stopped bidding on aggressive utility-scale BESS (call p.9, p.14).
4. **QS vs marks.** QS 8.0 (previous 8.5, as of 2026-12-01), built on 2 of 6 dimensions (MGS, RSS, BOS, BRS are NA); news positive 8 (previous 7), news negative 8 (previous 10). Where QS and marks agree: no news-driven concern and no red mark. The QS says nothing on distribution cover or the NAV fall, since concall and broker scores are absent, so QS does not test the points in risks (a) and (c).
5. **Bear case not captured by marks.** Units rose 14.2% and NDCF per unit fell 8.3% (d) while DPU rose 3.0%: the payout is being held by drawing reserves, not by per-unit cash growth. Rs 443 cr of revenue (34%) is an accounting line without a deck explanation. Not in any source: the unit price on the date of the deck (needed for yield), the investment-manager fee terms, and the capex amount.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: distribution yield on DPU and price vs NAV per unit; cross-check: EV/EBITDA (TTM) and remaining concession life. Not used: P/E and P/B on workbook equity (profile).
- Market cap Rs 18,663 cr (screener, 2026-12-09, pack C). Implied unit price Rs 195.9 (d 18,663 / 95.26 units; unit price itself is not in the pack).
- Price vs NAV: 195.9 / 138.5 = 1.41x (d); NAV is dated 30-Sep-26, price 2026-12-09.
- Yield on the FY27 DPU guide: 16.48 / 195.9 = 8.4% (d). Screener dividend yield 6.85% (pack C) counts only the dividend part of the distribution; the two figures differ and are not reconciled. The 10-year G-sec reference yield is not in the pack, so no spread is shown.
- EV/EBITDA: not_found (no net debt in the DB for trusts). EBITDA TTM Rs 3,336 cr (screener, to 2026-09-30). P/E 31.2x and P/B 2.78x are screener figures, not used by the method. `pe_median`: not_found. Concession life: not in pack.
- What the numbers ask: at about 1.4x NAV, the price assumes the NAV falls no further and that DPU keeps rising with acquisitions. Is the FY28 DPU decision likely to be above Rs 16.48 when NDCF per unit fell in the quarter?
- Shareholding (2026-11-20 vs 2026-08-31, pack s.1): promoter 1.11% (0.00 pp), MF 4.27% (-0.23 pp), FII 23.92% (-2.69 pp). Street counts: none (no broker report).

### Data gaps
- Gaps this cycle (pack): S3 concall summary absent (screener transcript used); no broker report; S3 PPT absent (screener PPT text used).
- B: `capex_capitalisation` not_disclosed; `code_eps_ltm`, `code_net_income_ltm`, `code_pledged_pct` not_found.
- `project_wins_tbcb` holds the bid pipeline (Rs 1,24,644 cr), not wins in the quarter.
- Operational EBITDA margin 85.4% (deck p.6) does not equal 782 / 872 = 89.7% (d); printed number used, basis unclear.
- Solar CUF: B row is the Q2 FY27 column (22%); deck p.6 prints 20.9%, which is the Q2 FY26 column (B note).
- Prior-quarter values for DPU, availability, leverage, NAV, cost of debt and EBITDA/interest are not in the pack; trend marks rest on year-ago values and guidance.
- Net debt for EV/EBITDA, unit price, 10-year G-sec, concession life, investment-manager fees: not in pack.
- No `profile_may_be_stale` row in B.

## Lens: infra
**Role:** held (start weight 5.32%). **Sub-sector:** transmission (review group: networks).
**Theme fit:** Infra: passes the sub-sector inclusion test. Transmission is about 76% of operating AUM (d 245,635 / 324,959, Rs mn), solar about 20% and BESS about 4% (deck p.21, p.22; profile). Operating AUM is used as the share base because revenue is not split by segment in the deck.
**Rule result:** HOLD because none of the EXIT or HOLD-REVIEW lines fired: no red core KPI (DPU G, leverage G, availability A, project wins A, capex n/d), all hard checks pass, theme fit holds, no governance event in the pack, and this is the setup quarter with no last-quarter watch items. **Call: HOLD**
**Why:** DPU is on its FY27 guide with leverage inside its stated limits, and the assets are contracted.
**Main worry:** the Rs 392 cr payout above Rs 380 cr NDCF, with NDCF per unit down 8.3% (d) on 14.2% more units.
**Next-quarter triggers (from break_signals):**
1. Q3 FY27 NDCF generated below distribution again, reserve (about Rs 510 cr) falling further, or FY27 DPU below Rs 16.48: KPI `ndcf_generated` (shared: no) and `dpu` (shared: yes); Q3 FY27 results (date not in pack), and the Q4 FY27 board decision on FY28 DPU -> REVIEW.
2. Net debt/AUM at or above 64% (mgmt's raise zone, call p.8) or EBITDA/interest below 1.99x: KPI `leverage` (shared: yes), `ebitda_to_interest` (shared: no); Q3 FY27 results. Above the 70% cap (deck p.3) -> EXIT; the other two -> REVIEW. Because `leverage` is shared, an EXIT here would need a D-item at the portfolio stage.
3. Transmission availability below 99.5% at Q4 FY27 (GPTL full operations due May 2027), or transmission collections below 100%: KPI `availability` (shared: yes), `collections_transmission` (shared: no); Q4 FY27 results -> REVIEW.
**Thesis:** proposed. Drivers: (1) DPU held at or above Rs 16.48, KPI `dpu`; (2) NDCF covers distribution, KPI `ndcf_generated`; (3) leverage stays inside 64-65% with acquisitions added, KPI `leverage`; (4) availability back to 99.5% or more, KPI `availability`. Kill criteria: FY27 DPU cut below Rs 16.48; net debt/AUM above the 70% cap; transmission no longer the majority of operating AUM (76% now, d). Proposed new thesis: not needed.

### POWERGRID (`cycles/2026Q4/cards/POWERGRID.md`, `POWERGRID.json`)

Checker verdict: **fail** (5 issues; `checks/POWERGRID.json`).

# Power Grid Corporation of India Limited (POWERGRID): infra HOLD

**Thesis (one line):** Regulated transmission anchor of the infra portfolio: earns an allowed return on a growing asset base (works in hand Rs 2.20 lakh cr), so the thesis lives on capitalisation converting capex into earning assets, continued TBCB wins and availability above the incentive level. Status: proposed (setup quarter; no register row).
**Quarter in one line:** Numbers up modestly and in line with the company's own trend (consolidated PAT Rs 3,866 cr, +8.4% YoY (d)), capex guidance raised to a Rs 37,000-40,000 cr range, but only 31-37% (d) of the FY27 capitalisation guide is done in H1, so it is back-ended into H2.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

All seven hard checks pass (pack s.1). Liquidity: avg Rs 263.87 cr/day, 100% of days traded (pack s.1). Pledged % is `not_found` in the workbook (kpi `code_pledged_pct`); the pledge check itself passes. The workbook fail comment lists soft flags only, none a hard check: in_psu (PSU flag 0 = a PSU; Government of India holds 51.34%, pack s.1), quality_score (got 0.8592 vs cut-off 0.98185) and ltg_score (got 0.55131 vs cut-off 0.638753). No dedicated review needed. No override or HOLD-REVIEW banner in the pack.

### KPI marks (transmission; against the company's own guidance and trend)
Marks are G / A / R vs the company's own guidance and trend. Year-ago and last-quarter figures are screener.in `quarterly.csv` rows (consolidated, pulled 2026-12-09) unless stated.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source (row period, file, page) |
|---|---|---|---|---|---|
| Capex and capitalisation (capex_capitalisation) | yes | A | Q2 FY27 capex Rs 9,099 cr; capitalisation Rs 4,023 cr | FY27 guide: capex Rs 37,000-40,000 cr, capitalisation Rs 25,000-30,000 cr. H1 capitalisation Rs 9,300 cr = 5,277 (Q1) + 4,023 (Q2) (d); that is 31.0-37.2% of the guide (d 9,300/30,000, 9,300/25,000); H2 needs Rs 15,700-20,700 cr (d). H1 capex Rs 16,864 cr = 42.2-45.6% of the capex guide (d) | row capex_capitalisation, Q2 FY27, ppt_Nov_2026.txt p.7, 2026-11-03; H1 figures pack s.8 (2026-11-03); Q1 capitalisation pack s.4 (Q1FY27 summary) |
| Project wins, TBCB (project_wins_tbcb) | yes | G | H1 FY27 annual tariff Rs 8,107 cr (9 ISTS + 2 intra-state); definition_changed: H1 to 31-Oct-26, not Q2 only | Q1: won 6 of 19 bids (pack s.4). Bidding pipeline Rs 67,233 cr (31-Oct-26). No numeric guide | row project_wins_tbcb, H1 FY27, ppt p.12, 2026-11-03; deck p.14 |
| System availability (availability) | yes | G | 99.81% (H1 FY27) | Above 99.75% incentive level (deck p.8); Q1 99.8% (pack s.4) | row availability, H1 FY27, ppt p.5, p.8 |
| DPU (InvIT) (dpu) | yes | n/d | not disclosed | InvIT KPI; POWERGRID is not an InvIT. Company dividend: interim Rs 3/share (pack s.8, 2026-11-03) | row dpu, not_disclosed |
| Leverage, net debt / EBITDA (leverage) | yes | n/d | not printed in deck or concall | Debt:equity is printed (below) | row leverage, not_disclosed |
| Transmission charges (transmission_charges) | no | G | Rs 11,191 cr consolidated, +4% YoY, +3% QoQ (deck p.16) | Screener sales 11,816 vs 11,476 (Sep-25, +3.0% (d)) vs 11,497 (Jun-26, +2.8% (d)). Standalone H1 -1% YoY (deck p.16, p.18) | row transmission_charges, Q2 FY27, ppt p.16 |
| Total income (total_income) | no | G | Rs 12,055 cr | +3% YoY (pack s.8, 2026-11-02); screener sales above | row total_income, Q2 FY27, ppt p.16 |
| EBITDA - gross margin (ebitda_gross_margin) | no | G | Rs 10,166 cr (deck definition) | Screener operating profit (different definition) 9,716 vs 9,055 YoY (+7.3% (d)) vs 9,430 QoQ (+3.0% (d)); OPM 82 vs 79 YoY, 82 QoQ | row ebitda_gross_margin, Q2 FY27, ppt p.16; code_operating_profit |
| Commissioned lines (commissioned_ckm) | no | A | 981 ckm | Q1 1,635 ckm (d 2,616 - 981); H1 2,616 (pack s.4). Down QoQ; no year-ago in pack; no ckm guide | row commissioned_ckm, Q2 FY27, ppt p.6 |
| Commissioned transformation (commissioned_mva) | no | G | 14,600 MVA | Q1 10,500 MVA (d 25,100 - 14,600); H1 25,100 | row commissioned_mva, Q2 FY27, ppt p.6 |
| Receivable days (receivable_days) | no | G | 10.54 days | Q1 12 days (pack s.4); concall: dues beyond 45 days fell | row receivable_days, Q2 FY27, ppt p.15 |
| Realisation rate (realisation_rate) | no | A | 102.1% (H1 FY27) | H1 FY26 102.7% (row note); Q1 FY27 104% (pack s.4) | row realisation_rate, H1 FY27, ppt p.15 |
| Works in hand (works_in_hand) | no | G | Rs 2.20 lakh cr (30-Sep-26), incl CWIP Rs 55,419 cr | Up 45% YoY (QS broker note, pack s.5); excludes Pang-Kaithal HVDC | row works_in_hand, ppt p.13 |
| Bidding pipeline (bidding_pipeline) | no | n/d | Rs 67,233 cr (31-Oct-26) | No prior-period pipeline in pack, so no mark | row bidding_pipeline, ppt p.14 |
| **Balance sheet** | | | | | |
| Debt : equity (debt_equity_split) | no | A | 59:41 (30-Sep-26) | Debt Rs 1,51,207 cr vs Rs 1,35,923 cr YoY (+11.2% (d)) (deck p.18-19); FY-end total debt 1,48,071 (kpi code_total_debt, 2026-03-31) | row debt_equity_split, ppt p.19 |
| Net worth (net_worth) | no | G | Rs 1,06,748 cr consolidated | No prior in pack; context only | row net_worth, ppt p.19 |
| Return on net worth H1 (roe_h1) | no | A | 6.99% (not annualised) | Crude annualised 13.98% (d 6.99 x 2); FY26 derived ROE 16.5% (pack s.1) so lower | row roe_h1, ppt p.19 |
| **Cash flow** | | | | | |
| Operating cash flow | no | n/d | no H1 FY27 figure in pack | FY26 CFO Rs 40,800 cr, FCF Rs 3,521 cr vs FY25 FCF Rs 12,089 cr (pack s.1, workbook) | pack s.1; Data gaps |
| **Profit (low weight)** | | | | | |
| PAT consolidated (pat) | no | G | Rs 3,867 cr (deck); screener 3,866 | Sep-25 3,566 (+8.4% (d)); Jun-26 3,598 (+7.4% (d)) | row pat, Q2 FY27, ppt p.16 |
| PAT H1 (pat_h1) | no | G | Rs 7,465 cr | Q1 3,598 + Q2 3,866 = 7,464 (d), ties to deck within rounding | row pat_h1, ppt p.16 |
| PAT standalone (pat_standalone) | no | n/d | Rs 3,819 cr | No standalone comparator in pack | row pat_standalone, ppt p.18 |
| EPS H1 (eps_h1) | no | n/d | Rs 8.03 (not annualised) | Quarter EPS 4.16 vs 3.83 YoY (kpi code_eps_quarter; screener) | row eps_h1, ppt p.19 |
| CRISIL ESG (esg_crisil) | no | G | 66 (Sep-26) | 58 in 2025-26 (row note) | row esg_crisil, ppt p.23 |

Red marks: 0. Amber: 5 (capex_capitalisation, commissioned_ckm, realisation_rate, debt_equity_split, roe_h1).

### Guidance and earnings quality
- **Capex:** deck gives FY27 capex Rs 37,000-40,000 cr (p.7). Concall summary: "raised from Rs 37,000 crore to Rs 40,000 crore" (Plan, 2026-11-10). Read as: capex guide raised toward the top of the range; deck and concall word it differently, both shown.
- **Capitalisation:** Rs 25,000-30,000 cr, "remains intact" (concall Plan, 2026-11-10). Conflict in sources: both brokers say capitalisation guidance was "revised (lower)" (QS BRS, pack s.5; PL Capital 2026-11-03) and news says the guide was revised (pack s.8, 2026-11-05). Prior guide value is not in the pack, so the size of the cut is not known. Misses or cuts in the last four quarters: one possible (capitalisation), unquantified.
- **Beyond FY27:** "Future capex is expected to stay well above Rs 40,000 crore" (concall, no year given). Tariff / RoE outlook, dividend policy, borrowing plan: not given in deck or concall.
- **Regulatory timing:** Rs 354 cr regulatory impact and Rs 193 cr non-recurring items in the Q2 operating income bridge (deck p.17); net Rs 340 cr of the Rs 887 cr rise in operating income (profile, deck p.17). Management attributes reported growth restraint to timing, not operations. Q1 had about Rs 560 cr of regulatory mechanics (pack s.4). Two quarters running of regulatory drag: a pattern to watch, not yet a mark.
- **One-offs and other income:** consolidated other income Rs 333 cr vs 712 cr YoY and 202 cr QoQ (screener), i.e. 7.1% (d 333/4,663) of PBT. Standalone EBITDA includes other income Rs 1,851 cr, 18% (d) of standalone EBITDA, +37% YoY (deck p.18). Dividend income from subsidiaries Rs 345 cr; incentive income fell to Rs 98 cr (concall Exec). Consolidated depreciation Rs 3,196 cr, interest Rs 2,191 cr (screener).
- **Profit vs cash:** no H1 operating cash flow in the pack. FY26 CFO Rs 40,800 cr but FCF only Rs 3,521 cr (workbook), as capex absorbs cash. Capex running above capitalisation (H1 capex 16,864 vs capitalisation 9,300 (d)) means CWIP of Rs 55,419 cr (deck p.19) earns nothing until capitalised.
- **Net debt:** pack C uses FY-end Rs 131,937 cr (2026-03-31). Later figures: deck debt Rs 1,51,207 cr (30-Sep-26) and cash Rs 14,206 cr (2026-09-30, DB) give about Rs 1,37,001 cr (d 151,207 - 14,206; mixed sources), up Rs 5,064 cr (d) from FY-end. Direction: rising. Board approved FY27 borrowing up to Rs 45,000 cr of NCDs plus ECBs of $800 million (news 2026-11-30, 2026-12-01).
- **Receivables:** 10.54 days vs 12 in Q1; overdue above 45 days fell (concall). Counterparty risk contained.
- **Conflict shown:** news (2026-11-05) cites "adjusted net profit up 24% to Rs 3,800 crore"; the deck reports PAT +8%. Deck number used.
- **Profile staleness:** storage under the Section 62 RTM route and a first BESS tender (100 MW / 400 MWh, news 2026-11-17) are new adjacencies. BESS Rs 250 cr is in works in hand (deck p.13). It does not change the thesis today; it adds an optional growth line.

### Return since the last rebalance
+0.5% (2026-09-16 to 2026-12-03), vs benchmark -6.2 pp (pack s.3). Implied benchmark return 6.7% (d 0.5 + 6.2). Split: sub-sector -11.4 pp, stock-specific +5.1 pp (infra_tracker returns_SCTR_0005.csv). Stock-specific cause: no price-reaction data is in the pack, so no single cause is proven. Dated events in the window: Q2 results and Rs 3 interim dividend (2026-11-02/03), six project wins incl. Barmer-II HVDC (2026-11-02), two Buy reports (ICICI Securities 2026-11-04, PL Capital 2026-11-03). Cause: no cause found.

### The story
1. **Investment hypothesis.** Management: "entering the next phase of expansion with strong commissioning momentum, a deeper project pipeline, and a still-solid balance sheet" (concall summary, 2026-11-10). Street: ICICI Securities Buy, TP Rs 350 (previous 360), 2026-11-04; PL Capital Buy, TP Rs 321 (previous 317), 2026-11-03; Q1 Nuvama Hold TP 283 (pack s.6). 26 recommendations, buy ratio 0.69 vs 0.61 three months ago (pack s.1). What has to be true: H2 commissioning lifts capitalisation toward Rs 25,000-30,000 cr; wins keep converting works in hand; ROW and land-compensation costs stay manageable.
2. **Catalysts.** FY27 capitalisation delivery at Q3 / Q4 results; HVDC awards (some "by FY28", concall; Barmer HVDC already won); GEC-III about Rs 1.36 lakh cr and BESS about Rs 50,000 cr in the pipeline (concall); 7.5 GW renewable transmission scheme allotted under RTM, estimated Rs 314.28 bn (news 2026-12-09); Rs 4,000 cr+ HVDC contracts awarded to Tata Projects (news 2026-12-07); data centre commissioning expected FY2027 (deck p.22).
3. **Risks, ranked.** (a) Capitalisation slip: H2 must capitalise Rs 15,700-20,700 cr (d) vs Rs 9,300 cr in H1. (b) Land and ROW compensation: market-rate guidance may add capex, quantum unclear (concall Neg). (c) Regulatory timing drag: Rs 354 cr + Rs 193 cr this quarter. (d) Rising debt: +11.2% YoY (d), standalone finance cost +7% YoY (deck p.18). (e) Intra-state competition from new entrants (PL Capital).
4. **QS vs marks.** QS 7.7 (previous 7.2, 2026-12-01): MGS 8 (8), RSS 7 (8), BOS 8 (7), BRS 8 (6), NPS 8 (8), NNS 7 (6). Agree on execution and visibility. QS is more positive on the capitalisation item than our amber mark: BRS rose to 8 even though brokers flag a lower capitalisation guide. RSS fell to 7 for the regulatory and land risks, which our marks only capture indirectly through the amber capitalisation mark.
5. **Bear case not in the marks.** Reported growth is only about 3% (sales) while capex and debt rise faster; the stock-specific return is positive although the sub-sector is weak, so the market may already price delivery. ICICI cut its TP (360 to 350). Quality (0.86) and long-term-growth (0.55) percentiles are below the workbook's bottom-quintile cut-offs (soft flags). Ratings: international BBB / Baa3 (deck p.4), Fitch affirmed BBB- (news 2026-12-07). Not in any source: H1 operating cash flow, tariff or RoE outlook, dividend policy, and the prior capitalisation guide value.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: P/B against regulated RoE; cross-checks: P/E on 5-year average EPS, dividend yield. Allowed RoE and regulated equity are not in the pack, so code computes P/B only (profile needs_input).
- Market cap Rs 260,184 cr (2026-12-02, workbook); P/B 2.59x on FY26 equity (2026-12-02); P/E LTM 16.06x vs GICS Utilities group median 18.34x (a peer-group median, not own history); P/E on 5-year average EPS 17.01x (mean FY22-26 EPS 16.4474); LTM EPS 17.15 vs 5-year average ratio 1.043; dividend yield 3.32% (screener, 2026-12-09). EV/EBITDA TTM 11.19x (EV Rs 392,122 cr; mcap at 2026-12-02, net debt at 2026-03-31, EBITDA Dec-25 to Sep-26): shown for reference only; the profile says CWIP of Rs 55,419 cr is not earning, so this ratio understates the cost of the earning base. Forward P/E 15.5x (1y) and 14.5x (2y); close Rs 279.75; 13.9% below the 52-week high (pack s.1).
- Questions the numbers raise: H1 return on net worth is 6.99%, about 14% annualised (d); does that, together with a P/B of 2.59x, require the allowed return to stay at or above current levels as CWIP is capitalised? Is a 3.3% dividend yield safe with FCF of Rs 3,521 cr in FY26? Forward P/E of 14.5x two years out assumes EPS growth of 12.2% in FY2 (pack s.1): does that require capitalisation to land in H2?
- Shareholding (2026-11-20 vs 2026-08-31): promoter 51.34% (0.00 pp), MF 12.76% (-0.86 pp), FII 24.03% (-0.30 pp); pledge not available. Street: 26 recommendations, buy ratio 0.69.

### Data gaps
- No H1 FY27 operating cash flow; FY26 only (workbook).
- Prior capitalisation guidance value not in pack: the size of the reported "revised lower" cut cannot be checked.
- `code_pledged_pct` not_found; `dpu` and `leverage` not_disclosed (net debt / EBITDA not printed; debt:equity used instead).
- No comparator for pat_standalone, bidding_pipeline, net_worth; share count and broker price date mismatch (brokers' CMP Rs 260 vs close Rs 279.75 at 2026-12-02).
- Guidance not given: tariff or RoE outlook, dividend, net debt or borrowing plan (deck and concall).
- Market cap date on deck p.5 not stated; the workbook value (2026-12-02) is used.
- `project_wins_tbcb` is definition_changed: an H1 / to-31-Oct figure, marked as such.
- Net debt used here (Rs 137,001 cr) mixes a deck debt figure with a DB cash figure; pack C figure is FY-end Rs 131,937 cr.

## Lens: infra
**Role:** held (start weight 11.55%). **Sub-sector:** transmission (review group: networks).
**Theme fit:** Infra: passes the sub-sector inclusion test. Core transmission is 92.8% (d 11,191 / 12,055) of Q2 FY27 consolidated total income (deck p.16); ring core, on the sub-sector include list.
**Rule result:** HOLD because none of the EXIT or HOLD-REVIEW lines fired: no core KPI is R (capex_capitalisation A, project_wins_tbcb G, availability G, leverage and dpu n/d), all hard checks pass, theme fit holds, no governance event in the sources. **Call: HOLD**
**Why:** Operations and order book are on trend (availability 99.81%, wins Rs 8,107 cr annual tariff, works in hand Rs 2.20 lakh cr) and the PAT growth is in line with the company's own trend.
**Main worry:** H2 has to capitalise Rs 15,700-20,700 cr (d) against Rs 9,300 cr in H1, while debt rises +11.2% YoY (d).
**Next-quarter triggers (1-3, from break_signals):**
1. FY27 capitalisation guide cut below Rs 25,000 cr, or 9M FY27 capitalisation not materially above the H1 Rs 9,300 cr; KPI capex_capitalisation; shared yes; Q3 FY27 results (date not in pack) -> REVIEW. Because the KPI is shared, a sector-wide cause would be raised as a D-item only if it moved to EXIT.
2. Standalone transmission charges still below the prior year at 9M FY27 (H1 FY27 Rs 19,473 cr, -1% YoY), or Rs 354 cr-type regulatory impact repeating again; KPI transmission_charges; shared no; Q3 FY27 results -> REVIEW.
3. Realisation rate below 102.1% (H1 FY27) with receivable days above 10.54, or debt above Rs 1,51,207 cr growing faster than operating profit; KPIs realisation_rate and receivable_days; shared no; Q3 FY27 results -> REVIEW.
**Thesis:** status proposed (first cycle). Drivers: (1) capitalisation converts capex into earning assets (capex_capitalisation); (2) TBCB wins and works in hand sustain growth (project_wins_tbcb, works_in_hand); (3) availability above the 99.75% incentive threshold (availability); (4) collections stay strong (receivable_days, realisation_rate). Kill criteria: a core KPI R for a second quarter with capitalisation or capex guidance cut or withdrawn; availability below 99.75%; no new TBCB wins for two consecutive half-years; theme fit lost (core transmission share of income falling materially below the 92.8% base).

