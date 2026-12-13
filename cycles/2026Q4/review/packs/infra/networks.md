# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `networks`, Q2FY27 (cycle 2026Q4)

Built 2026-12-12 by `rebal.py subsector-pack` from frozen files. Sub-sectors: transmission, telecom_towers. Holdings in this group: INDIGRID, POWERGRID. Universe names: 5.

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
| INDIGRID | held | Q2 FY27 | 99.37% | % | not stated |  | INDIGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.11 | 2026-11 | ok | same figure as K11 (transmission revenue-basis availability); Year-ago availability not printed |
| POWERGRID | held | H1 FY27 | 99.81% | % | not stated |  | POWERGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.5 | 2026-11-03 | ok | above 99.75% incentive level (p.8); H1 line: pq left empty |
| ADANIENSOL | eligible | Q2 FY27 | 99.75% | % | not stated |  | ADANIENSOL/screener/Q2FY27/ppt_Oct_2026.txt: p.27 | 2026-10-23 | ok | Revenue-weighted, provisional; p.9 text rounds to 99.8% |
| PGINVIT | eligible | Q2 FY27 | 99.75% | % | not stated |  | PGINVIT/screener/Q2FY27/transcript_Dec_2026.txt: p.4 | 2026-11-25 | definition_changed | Call: average across all SPVs exceeded 99.75 percent, provisional, awaiting RPC certificate; deck p. |

**capex_capitalisation**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| INDIGRID | held | Q2 FY27 |  |  |  |  |  | 2026-11 | not_disclosed | searched deck and concall |
| POWERGRID | held | Q2 FY27 | 9,099 | Rs cr | consolidated |  | POWERGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.7 | 2026-11-03 | ok | Q2 FY27 capex from chart; Q2 FY27 capitalisation 4,023; Chart p7 values read by label order (Q2 FY26 |
| ADANIENSOL | eligible | Q2 FY27 | 4,353 | Rs cr | not stated |  | ADANIENSOL/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-23 | ok | Q2 capex; capitalisation not printed in deck |
| PGINVIT | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-25 | not_disclosed | Deck p.9 NDCF bridge has a CAPEX label but values do not map to labels reliably, so not used; no cap |

**dpu**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| INDIGRID | held | Q2 FY27 | 4.12 | Rs per unit | not stated |  | INDIGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-11 | ok | Q1 FY27 DPU not printed in deck or concall |
| POWERGRID | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-03 | not_disclosed | searched deck and concall; no InvIT distribution per unit in pack |
| ADANIENSOL | eligible | Q2 FY27 |  |  |  |  |  | 2026-10-23 | not_disclosed | searched deck and concall |
| PGINVIT | eligible | Q2 FY27 | 3.00 | Rs per unit | not stated |  | PGINVIT/screener/Q2FY27/ppt_Dec_2026.txt: p.12 | 2026-11-25 | ok | Q2 FY27 distribution; call p.4 also says Rs 3 per unit |

**leverage**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| INDIGRID | held | Q2 FY27 | 60.4% | % | not stated |  | INDIGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-11 | ok | Net Debt/AUM as printed; no net debt/EBITDA printed; Only 30-Sep-26 printed; searched deck and conca |
| POWERGRID | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-03 | not_disclosed | searched deck and concall; net debt/EBITDA not printed (debt:equity is K15) |
| ADANIENSOL | eligible | 1HFY27 | 3.63x | x | consolidated |  | ADANIENSOL/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-23 | definition_changed | Printed for 1HFY27 not Q2 FY27 (Net Debt to EBITDA); net debt 41,067 Cr |
| PGINVIT | eligible | Q2 FY27 | 4.68% | % | not stated |  | PGINVIT/screener/Q2FY27/ppt_Dec_2026.txt: p.6 | 2026-11-25 | definition_changed | Printed as net borrowing ratio (InvIT basis), not net debt / EBITDA |

**project_wins_tbcb**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| INDIGRID | held | Q2 FY27 | 1,24,644 | Rs cr | not stated |  | INDIGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11 | ok | active bids worth (pipeline), not projects won in the quarter; Active bids shown for Q2 FY27 only; s |
| POWERGRID | held | H1 FY27 | 8,107 | Rs cr | not stated |  | POWERGRID/screener/Q2FY27/ppt_Nov_2026.txt: p.12 | 2026-11-03 | definition_changed | annual tariff; H1 FY27 wins (9 ISTS + 2 InSTS) to 31 Oct 2026, not Q2 only; H1 line: H1 FY26 TBCB wi |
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

### Workbook 3: valuation (`transmission/valuation.csv`, 110 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: PGINVIT.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INDIGRID | held | 18663.0 | n/m out | 31.2 | n/m out | n/m out | 2.78 | 6.85 | n/m out | n/m out | 3336.0 | n/m out |
| POWERGRID | held | 260184.4 | 11.19 | 16.0649 | 17.01 | 1.043 | 2.5891 | 3.32 | 131937.3 | 392121.7 | 35056.0 | 18.3366 |
| ADANIENSOL | eligible | 162518.4 | 33.54 | 43.8291 | 92.07 | 2.221 | 6.3914 | n/m out | 41467.2 | 203985.6 | 6082.6 | 18.3366 |
| PGINVIT | eligible | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out | n/m out |
| **median (all in range)** | | 162518.4 | 22.36 | 31.2 | 54.54 | 1.63 | 2.78 | 5.08 | 86702.25 | 298053.65 | 6082.6 | 18.34 |
| **trimmed min** | | too few peers (n=3) | too few peers (n=2) | too few peers (n=3) | too few peers (n=2) | too few peers (n=2) | too few peers (n=3) | too few peers (n=2) | too few peers (n=2) | too few peers (n=2) | too few peers (n=3) | too few peers (n=2) |
| **trimmed max** | | too few peers (n=3) | too few peers (n=2) | too few peers (n=3) | too few peers (n=2) | too few peers (n=2) | too few peers (n=3) | too few peers (n=2) | too few peers (n=2) | too few peers (n=2) | too few peers (n=3) | too few peers (n=2) |
| **full min** | | 18663.0 | 11.19 | 16.06 | 17.01 | 1.04 | 2.59 | 3.32 | 41467.2 | 203985.6 | 3336.0 | 18.34 |
| **full max** | | 260184.4 | 33.54 | 43.83 | 92.07 | 2.22 | 6.39 | 6.85 | 131937.3 | 392121.7 | 35056.0 | 18.34 |
| **outlier tickers** | | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) |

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

### Workbook 3: valuation (`telecom_towers/valuation.csv`, 77 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| INDUSTOWER | eligible | 100032.1 | 10.42 | 14.0744 | 16.42 | 1.167 | 2.5232 | n/m out | 11188.4 | 111220.5 | 10672.4 | 21.0621 |
| **median (all in range)** | | 100032.1 | 10.42 | 14.07 | 16.42 | 1.17 | 2.52 |  | 11188.4 | 111220.5 | 10672.4 | 21.06 |
| **trimmed min** | | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) |  | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) |
| **trimmed max** | | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) |  | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) | too few peers (n=1) |
| **full min** | | 100032.1 | 10.42 | 14.07 | 16.42 | 1.17 | 2.52 |  | 11188.4 | 111220.5 | 10672.4 | 21.06 |
| **full max** | | 100032.1 | 10.42 | 14.07 | 16.42 | 1.17 | 2.52 |  | 11188.4 | 111220.5 | 10672.4 | 21.06 |
| **outlier tickers** | | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) |  | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) |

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

Checker verdict: **pass** (0 issues; `checks/INDIGRID.json`).

# IndiGrid Infrastructure Trust (INDIGRID): infra HOLD

**Thesis (one line):** Proposed (setup quarter): a listed transmission-led InvIT held for contracted, fixed-tariff cash flow paid out as DPU (FY27 guide Rs 16.48), with growth from the EnerGrid acquisition pipeline.
**Quarter in one line:** DPU stayed on guidance (Rs 4.12, +3.0% YoY, FY27 guide Rs 16.48 kept) while the trust paid out more than it generated (Rs 392 cr vs NDCF Rs 380 cr), NAV per unit fell 6.7% YoY on non-cash valuation inputs, and a substation fire at GPTL pulled transmission availability just under the 99.5% target.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

All hard checks pass (pack s.1); no dedicated review. Value vs cut-off:
- trading on price date 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1.
- Liquidity: % of days Rs 10 lakh < 25% of traded value 98.3051 vs >= 90; Rs 10 lakh as % of average daily traded value 0.7713 vs < 20; as % of least-traded day 1.9102 vs < 50; overall 1 vs 1; average Rs 12.965 cr/day.
- Pledge: promoter pledge n/a vs < 39.4469; total pledged n/a vs < 17.1442; flag 1 (blank = none reported); B `code_pledged_pct` not_found; promoter holding 1.1133% (B `code_promoter_holding_pct`, 2026-11-20).
- MF holding 4.2723% vs >= 2.5 (2026-11-20). Default probability (SDP) n/a vs < 0.2: the fail comment shows "sdp_gt100 got: nan", a missing value for a trust, not a fail; flag column reads 1.
- PSU flag 1 (not PSU). The soft-check list in the fail comment is all "got: nan" (workbook has no score data for the trust); not a trigger.

### KPI marks (transmission / InvIT; against the company's own guidance and trend)
Marks use `mark_rule_default` (infra). Peer comparison is left to the sub-sector agent. py = year ago (Q2 FY26), pq = prior quarter (Q1 FY27), both from section B; "not disclosed" means the company does not print it.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| DPU (`dpu`) | yes | G | Rs 4.12 per unit | py Rs 4.00 (Q2 FY26), +3.0% (d 4.12 / 4.00 - 1); pq not disclosed. FY27 guide Rs 16.48 kept. Mix: no dividend part this quarter (Q2 FY26 Rs 0.0907) | B `dpu` Q2 FY27, deck p.13, p.14; `guidance_dpu_fy27` deck p.18 |
| Capex and capitalisation (`capex_capitalisation`) | yes | n/d | not disclosed | Row status not_disclosed (searched deck and concall); no capex amount guided (`guidance_capex_plan_augmentation_and_greenfield`, deck p.18) | B `capex_capitalisation` Q2 FY27 |
| Project wins, TBCB (`project_wins_tbcb`) | yes | n/d | Active bids Rs 1,24,644 cr (pipeline, not wins in the quarter) | py and pq not disclosed (active bids shown for Q2 FY27 only); no guidance on TBCB wins. No basis, no grade. Context only: the EnerGrid acquisition guide (about Rs 2,000 cr in FY27, `guidance_acquisitions_fy27`, deck p.18) and the signed Shongtong and Luhri deals (deck p.6) are acquisitions, not TBCB wins | B `project_wins_tbcb` Q2 FY27, deck p.10 |
| System availability (`availability`) | yes | A | 99.37% (transmission, revenue basis) | Company target "Sustain 99.5%+ availability across the operational portfolio" (deck p.18): 0.13 pp below (d 99.5 - 99.37). Cause: GPTL fire 8-Aug-26, full operations by May 2027 (deck p.11). py and pq not disclosed | B `availability` Q2 FY27, deck p.11 |
| Leverage (`leverage`) | yes | G | Net debt/AUM 60.4% (30-Sep-26) | Inside the 70% cap (deck p.3); mgmt raises capital at 64-65% and has no plan now (call p.8). py and pq not disclosed (only 30-Sep-26 printed) | B `leverage` Q2 FY27, deck p.6 |
| Reported revenue (`reported_revenue`) | no | A | Rs 1,315 cr | py Rs 827 cr (Q2 FY26), +59.0% (d); pq Rs 1,087 cr (Q1 FY27, B `code_sales`), +21.0% (d 1,315 / 1,087 - 1). Rs 443 cr is service concession accounting contribution (33.7% of total, d 443 / 1,315; deck p.13); growth from acquisitions (mgmt, call p.5-6). Helped by the accounting line | B `reported_revenue` Q2 FY27, deck p.13; `code_sales` |
| Operational revenue (`operational_revenue`) | no | G | Rs 872 cr | py Rs 805 cr (Q2 FY26), +8.4% (deck p.6, p.13); pq not disclosed. No guidance | B `operational_revenue` Q2 FY27, deck p.6 |
| Operational EBITDA margin (`operational_ebitda_margin`) | no | n/d | 85.4% | Operational EBITDA Rs 782 cr (deck p.13). No guidance; py and pq not disclosed, so no basis. 782 / 872 = 89.7% (d) does not match the printed 85.4%: see Data gaps | B `operational_ebitda_margin` Q2 FY27, deck p.6 |
| NDCF generated (`ndcf_generated`) | no | A | Rs 380 cr | py Rs 363 cr (Q2 FY26), +4.7% (deck p.13); pq not disclosed. Per unit (d): 380 / 95.26 = Rs 3.99 vs 363 / 83.45 = Rs 4.35, -8.3% on 14.2% more units. Total up, per unit down | B `ndcf_generated` Q2 FY27, deck p.13, p.14 |
| Net debt / AUM (`net_debt_to_aum`) | no | G | 60.4% | Same figure as `leverage`; py and pq not disclosed | B `net_debt_to_aum` 30-Sep-26, deck p.6, p.16 |
| Average cost of debt (`avg_cost_of_debt`) | no | n/d | 7.46% | No guidance; py, pq and pye not disclosed, so no basis. 86% of Rs 215 bn gross borrowing fixed-rate (deck p.16) | B `avg_cost_of_debt` 30-Sep-26, deck p.16 |
| EBITDA / interest (`ebitda_to_interest`) | no | n/d | 1.99x | No guidance; py and pq not disclosed, so no basis | B `ebitda_to_interest` Q2 FY27, deck p.16 |
| NAV per unit (`nav_per_unit`) | no | A | Rs 138.5 (30-Sep-26) | py about Rs 148.4 (Q2 FY26), -6.7% (d); pq not disclosed. Mgmt: about 50% of the fall is the risk-free rate, 25-30% the SPV tax rate, "all of these are non-cash items" (call p.8) | B `nav_per_unit` 30-Sep-26, deck p.14 |
| Units outstanding (`units_outstanding`) | no | n/d | 95.26 cr | py 83.45 cr (Q2 FY26), +14.2% (d), after a fundraise this year (mgmt, call p.6); pq not disclosed. Dilution flag, not graded (no guidance; unit count is not a performance KPI) | B `units_outstanding` Q2 FY27, deck p.14 |
| Transmission availability (`transmission_availability`) | no | A | 99.37% | Same figure as `availability`; p.6 prints 99.4% (rounded). py and pq not disclosed | B `transmission_availability` Q2 FY27, deck p.11 |
| Solar CUF (`solar_cuf`) | no | G | 22% | py 20.9% (Q2 FY26, deck p.11); pq not disclosed. Generation 562.3 MU vs 533.3 MU (deck p.11) | B `solar_cuf` Q2 FY27, deck p.11 |
| BESS round-trip efficiency (`bess_rte`) | no | n/d | 88.56% | No basis: no guidance, py, pq and pye all not disclosed. Context only: deck p.11 prints a contractual RTE requirement of 85% (a contract minimum, not guidance or trend) | B `bess_rte` Q2 FY27, deck p.11 |
| Collections, transmission (`collections_transmission`) | no | A | 103% | py 108% (Q2 FY26), pq 95% (Q1 FY27), both deck p.13. Above 100% and up on last quarter, below the year-ago level. DSO 37 days vs 35 (Sep-25) | B `collections_transmission` Q2 FY27, deck p.13 |

**Balance sheet:** net debt/AUM 60.4% (30-Sep-26); gross borrowing about Rs 215 bn, cash Rs 15.68 bn; FY27 refinancing Rs 8.5 bn (deck p.16). Prior values not disclosed, so direction is not known. Interest Rs 431 cr vs Rs 425 cr py and Rs 396 cr pq (B `code_interest`, screener 2026-12-09).
**Cash flow:** operating cash flow not in pack (workbook CFO blank; trusts are not covered). NDCF is the cash measure (row above).
**Profit (low weight):** A. Net profit Rs 79 cr (B `code_net_profit`, screener 2026-12-09) vs py Rs 39 cr and pq Rs 246 cr: up on the year, down 68% on the quarter (d 79 / 246 - 1). PBT Rs 146 cr vs py 35, pq 238 (B `code_pbt`). EPS Rs 0.79 vs py 0.52, pq 2.55. Mgmt: "We do not track PAT as a number" (call p.12). Screener operating profit Rs 814 cr vs py 714, pq 870 (B `code_operating_profit`); screener OPM 62% vs py 86%, pq 80% counts the Rs 443 cr accounting line in sales.

### Guidance and earnings quality
- **DPU guidance: kept.** Rs 16.48 for FY27 ("in-line with the annual DPU guidance of ₹16.48 for FY27", deck p.14). FY28: "Yes, most likely it will remain at least INR16.48. Will it go up or not? That decision will come in the quarter four results" (call p.12). Misses or cuts in the last four quarters: none found; earlier-quarter guidance is not in the pack, so the count is not verified.
- **Other guidance:** acquisitions of about Rs 2,000 cr in FY27 (deck p.18); about Rs 12,000 cr of EnerGrid projects under agreement over 3-4 years (call p.11); GPTL full operations by May 2027 (deck p.11). No amount is guided for capex.
- **Payout vs generation:** distribution about Rs 392 cr vs NDCF generated Rs 380 cr, so about Rs 12 cr came from reserves, leaving about Rs 510 cr (deck p.15; call p.6). The distribution table prints about Rs 396 cr (deck p.14): two deck numbers, shown not resolved. Reserve 510 / 392 = 1.3 quarters of distribution (d); the profile says about 1.5.
- **DPU make-up:** interest Rs 3.1878 and capital repayment Rs 0.9322; dividend nil vs Rs 0.0907 a year ago (deck p.14). Mgmt says the split follows the tax law (call p.8).
- **Revenue and one-offs:** Rs 443 cr of reported revenue is service concession accounting contribution, not explained in the deck (deck p.13). Other income Rs 70 cr vs py 37, pq 64 (B `code_other_income`). Screener operating profit Rs 814 cr vs deck reported EBITDA Rs 858 cr (deck p.13): two sources, deck used.
- **Profit vs cash:** PAT fell sequentially while NDCF rose on the year: mgmt says acquisition interest comes before acquired EBITDA (call p.12-13). PBT Rs 146 cr less net profit Rs 79 cr = Rs 67 cr tax (d).
- **Net debt direction and working capital:** net debt/AUM 60.4%, prior not disclosed. Transmission DSO 37 days (35 a year ago); solar DSO 35 days (51 a year ago); solar collections 94% vs 89% (deck p.13). Government receivable detail not in pack.

### Return since the last rebalance
-6.1% (2026-09-16 to 2026-12-03), -12.8 pp vs benchmark (pack s.3, `returns_SCTR_0005.csv`). Contribution to the portfolio -0.32 pp. Split: sub-sector -9.2 pp, stock-specific -3.6 pp. Dated cause of the stock-specific part: no cause found. The two news items in the window are positive or neutral (Rajasthan BESS COD 2026-10-27; SPV amalgamation withdrawn 2026-10-29); the Q2 results and NAV fall came on the 2026-11-06 call, but the pack does not tie them to the move.

### The story
1. **Investment hypothesis.** Management (Harsh Shah, Managing Director, call p.12): "But once we have increased the DPU, we have a fairly good confidence that we will be able to maintain it for a few years, otherwise we do not increase". Street: no broker report this quarter (pack s.6). What has to be true: NDCF per unit supports Rs 16.48 without reserve drawdown; acquisitions are financed without leverage passing the 64-65% zone; availability returns to 99.5% as GPTL is restored.
2. **Catalysts.** FY28 DPU decision at the Q4 FY27 board meeting (call p.12; results by 30-May-2027, regulatory deadline). GPTL full operations by May 2027 (deck p.11). About Rs 2,000 cr of EnerGrid assets in FY27 (deck p.18). Shongtong COD Q4 FY29 and Luhri COD Q3 FY30 (deck p.6). Rajasthan BESS 250 MW / 500 MWh commissioned 2026-10-27 (news, pack s.8).
3. **Risks, ranked.** (a) Distribution cover: NDCF Rs 380 cr vs distribution Rs 392 cr; NDCF per unit Rs 3.99 (d). (b) Leverage into acquisitions: net debt/AUM 60.4% vs the 64-65% raise zone; EBITDA/interest 1.99x. (c) NAV Rs 138.5, sensitive to the risk-free rate (analyst cites 6.8 to 7.2%, call p.8). (d) Transmission availability 99.37% (portfolio, revenue basis) vs 99.5% target; GPTL itself 95.32% (deck p.21) until full operations by May 2027. (e) Collections: transmission 103% vs 108% py. (f) BESS competition: mgmt has stopped bidding on aggressive utility-scale BESS (call p.9, p.14).
4. **QS vs marks.** QS 8.0 (previous 8.5, as of 2026-12-01), on 2 of 6 dimensions (MGS, RSS, BOS, BRS NA); news positive 8 (previous 7), news negative 8 (previous 10). They agree there is no news-driven concern and no red mark. QS says nothing on distribution cover or the NAV fall since concall and broker scores are absent, so it does not test risks (a) and (c).
5. **Bear case not captured by marks.** Units rose 14.2% and NDCF per unit fell 8.3% (d) while DPU rose 3.0%: the payout is held by drawing reserves, not per-unit cash growth. Rs 443 cr (33.7%, d) of revenue is an accounting line without a deck explanation. In none of the sources: the unit price at the deck date, investment-manager fee terms, the capex amount.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: distribution yield on DPU and price vs NAV per unit; cross-check: EV/EBITDA (TTM) and remaining concession life. Not used: P/E, and P/B on workbook equity (profile).
- Market cap Rs 18,663 cr (screener, 2026-12-09, pack C). Implied unit price Rs 195.9 (d 18,663 / 95.26 units; unit price itself not in pack).
- Price vs NAV: 195.9 / 138.5 = 1.41x (d); NAV dated 30-Sep-26, price 2026-12-09.
- Yield on the FY27 DPU guide: 16.48 / 195.9 = 8.4% (d). Screener dividend yield 6.85% (pack C) counts only the dividend part of the distribution; the two differ and are not reconciled. 10-year G-sec yield is not in the pack, so no spread is shown.
- EV/EBITDA: not_found (no net debt in the DB for trusts). EBITDA TTM Rs 3,336 cr (screener, to 2026-09-30). Screener P/E 31.2x and P/B 2.78x are not used by the method. Concession life: not in pack.
- What the numbers ask: at about 1.4x NAV, does the price assume NAV falls no further and DPU keeps rising with acquisitions? Is a FY28 DPU above Rs 16.48 likely when NDCF per unit fell in the quarter?
- Shareholding (2026-11-20 vs 2026-08-31, pack s.1): promoter 1.11% (0.00 pp), MF 4.27% (-0.23 pp), FII 23.92% (-2.69 pp). Street counts: none (no broker report).

### Data gaps
- Pack gaps: S3 concall summary absent (screener transcript used); no broker report; S3 PPT absent (screener PPT text used).
- B: `capex_capitalisation` not_disclosed; `code_eps_ltm`, `code_net_income_ltm`, `code_pledged_pct` not_found.
- `project_wins_tbcb` holds the bid pipeline (Rs 1,24,644 cr), not wins in the quarter.
- py and pq not disclosed (company does not print them) for: DPU pq, operational EBITDA margin, net debt/AUM, cost of debt, EBITDA/interest, availability, BESS RTE, NAV pq, leverage. Where there is also no guidance, the KPI is n/d (no basis): project wins, operational EBITDA margin, cost of debt, EBITDA/interest; units outstanding is a dilution flag and not graded.
- Operational EBITDA margin 85.4% (deck p.6) does not equal 782 / 872 = 89.7% (d); printed number used, basis unclear.
- Solar CUF: B row is the Q2 FY27 column (22%); deck p.6 prints 20.9%, which is the Q2 FY26 column (B note).
- Net debt for EV/EBITDA, unit price, 10-year G-sec, concession life, investment-manager fees: not in pack.
- No `profile_may_be_stale` row in B.

## Lens: infra
**Role:** held (start weight 5.32%). **Sub-sector:** transmission (review group: networks).
**Theme fit:** Infra: passes the transmission inclusion test (power transmission utilities and InvITs). Transmission is about 76% of operating AUM (d 245,635 / 324,959, Rs mn); solar about 20%, BESS about 4% (deck p.21, p.22; profile). Operating AUM is the share base because revenue is not split by segment in the deck.
**Rule result:** HOLD because none of the EXIT or HOLD-REVIEW lines fired: no red core KPI (DPU G, leverage G, availability A, project wins n/d, capex n/d), all hard checks pass, theme fit holds, no governance event in the pack, and this is the setup quarter with no last-quarter watch items. **Call: HOLD**
**Why:** DPU is on its FY27 guide, leverage is inside its stated limits and the assets are contracted.
**Main worry:** the Rs 392 cr payout above Rs 380 cr NDCF, with NDCF per unit down 8.3% (d) on 14.2% more units.
**Next-quarter triggers (from break_signals):**
1. `ndcf_generated` (shared: no) and `dpu` (shared: yes): Q3 FY27 NDCF below distribution again with the reserve (about Rs 510 cr) falling, or FY27 DPU below Rs 16.48. Date 14-Feb-2027 (Q3 FY27 results, regulatory deadline) -> REVIEW. FY28 DPU decision at Q4 FY27 results, by 30-May-2027 (regulatory deadline).
2. `leverage` (shared: yes) and `ebitda_to_interest` (shared: no): net debt/AUM at or above 64% (mgmt's raise zone, call p.8) or EBITDA/interest below 1.99x. Date 14-Feb-2027 (regulatory deadline) -> REVIEW; net debt/AUM above the 70% cap (deck p.3) -> EXIT. Because `leverage` is shared, an EXIT here would need a D-item at the portfolio stage.
3. `availability` (shared: yes) and `collections_transmission` (shared: no): transmission availability below 99.5% after GPTL full operations are due (May 2027), or transmission collections below 100%. Date 14-Aug-2027 (Q1 FY28 results, regulatory deadline) -> REVIEW.
**Thesis:** proposed. Drivers: (1) DPU at or above Rs 16.48, KPI `dpu`; (2) NDCF covers distribution, KPI `ndcf_generated`; (3) leverage inside 64-65% with acquisitions added, KPI `leverage`; (4) availability back to 99.5% or more, KPI `availability`. Kill criteria: FY27 DPU cut below Rs 16.48; net debt/AUM above the 70% cap; transmission no longer the majority of operating AUM (76% now, d). Proposed new thesis: not needed.

### POWERGRID (`cycles/2026Q4/cards/POWERGRID.md`, `POWERGRID.json`)

Checker verdict: **pass** (0 issues; `checks/POWERGRID.json`).

# Power Grid Corporation of India Limited (POWERGRID): infra HOLD

**Thesis (one line):** Regulated transmission compounder: a Rs 2.20 lakh cr works-in-hand and a Rs 67,233 cr bidding pipeline convert into capitalisation and a growing regulated base, with high availability and fast collections protecting the cash flow (proposed, setup quarter).
**Quarter in one line:** Numbers and guidance both moved modestly up: consolidated transmission charges +4.2% YoY (d, 11,191 vs py 10,736) and PAT +8.4% YoY (d, 3,867 vs py 3,566); FY27 capex guide raised toward Rs 40,000 cr, capitalisation guide of Rs 25,000-30,000 cr kept (H1 done: Rs 9,300 cr). Reported growth was held back by Rs 354 cr regulatory impact and Rs 193 cr non-recurring items (deck p.17).

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 (cut-off 1) | 1 (1 = not on list) | 1 (1 = not under ASM) | 1 (1 = not under GSM) | 1 | none reported (blank) | 1 | 1 |

Values vs cut-off (pack s.1): % days Rs 10 lakh < 25% of day's value 100 (>= 90); Rs 10 lakh as % of average daily traded value 0.0379 (< 20); as % of least-traded day 0.0906 (< 50); liquidity overall 1 (1); promoter pledge n/a (< 39.4469); total pledged n/a (< 17.1442); MF holding 12.7626% (>= 2.5); default probability (SDP) 0.1169 (< 0.2). All pass; no dedicated review. Soft flags in the workbook fail comment (not hard checks): in_psu, quality_score got 0.8592 vs cut-off 0.98185, ltg_score got 0.55131 vs cut-off 0.638753. Context only; they do not move the call.

### KPI marks (transmission; against the company's own guidance and trend)
Marks use the company's own guidance and trend (value vs py and pq from section B). Percent changes are (d) = plain ratios of the two cited numbers.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py (section B) | Source (row period, file, page) |
|---|---|---|---|---|---|
| Capex and capitalisation (capex_capitalisation) | yes | A | Q2 FY27 capex Rs 9,099 cr; Q2 capitalisation Rs 4,023 cr; H1 capex Rs 16,864 cr; H1 capitalisation Rs 9,300 cr | py: Q2 capex 8,404 (Q2 FY26), +8.3% (d); H1 capex 15,385 (H1 FY26), +9.6% (d 16,864/15,385); Q2 capitalisation 2,205 (Q2 FY26), +82% (d 4,023/2,205); H1 capitalisation 3,888 (H1 FY26), +139% (d 9,300/3,888); pq not disclosed (Q1 capitalisation 5,277, pack s.4, so Q2 is below Q1). Guide FY27 capex 37,000-40,000, capitalisation 25,000-30,000. H1 capex = 42.2-45.6% of the capex guide (d 16,864/40,000; 16,864/37,000). H1 capitalisation = 31.0-37.2% of the guide (d 9,300/30,000; 9,300/25,000): capitalisation is well above last year on trend, but guidance is kept and back-ended into H2, so the mark stays A (not G) on the guide share | B row capex_capitalisation; ppt_Nov_2026.txt p.7 (Q2 and H1 capex, Q2 and H1 capitalisation, py values), 2026-11-03; guidance_fy27_capex / guidance_fy27_capitalisation p.7 |
| Project wins, TBCB (project_wins_tbcb) | yes | n/d | H1 FY27 annual tariff Rs 8,107 cr (9 ISTS + 2 intra-state). Status definition_changed: H1 to 31-Oct-26, not Q2 only | No basis: no guidance figure; py not disclosed (H1 FY26 wins not printed); pq and pye empty. Level facts only: bidding pipeline Rs 67,233 cr (31-Oct-26); Q1 FY27 summary says 6 of 19 bid projects won (pack s.4, a count, not a tariff, so not like-for-like with H1 tariff). Not graded | B row project_wins_tbcb, ppt p.12, p.14, 2026-11-03 |
| System availability (availability) | yes | G | 99.81% H1 FY27 | py 99.83% (H1 FY26), -0.02 pp (d); above the 99.75% incentive level; pq n/a (H1 line) | B row availability, ppt p.5, p.8, 2026-11-03 |
| DPU, InvIT (dpu) | yes | n/d | not disclosed (POWERGRID is not an InvIT) | none | B row dpu, not_disclosed |
| Leverage, net debt / EBITDA (leverage) | yes | n/d | not printed by the company | see debt_equity_split below for the company's own leverage line | B row leverage, not_disclosed |
| Transmission charges (transmission_charges) | no | G | Rs 11,191 cr | py 10,736 (Q2 FY26) +4.2% (d); pq 10,905 (Q1 FY27) +2.6% (d) | B row, ppt p.16, 2026-11-03 |
| Total income (total_income) | no | G | Rs 12,055 cr | py 11,670 +3.3% (d); pq 11,697 +3.1% (d) | B row, ppt p.16 |
| EBITDA gross margin (ebitda_gross_margin) | no | G | Rs 10,166 cr | py 9,880 +2.9% (d); pq 9,612 +5.8% (d) | B row, ppt p.16 |
| Commissioned lines (commissioned_ckm) | no | A | 981 ckm Q2 FY27 | py, pq not disclosed. H1 2,616 ckm (pack s.4) so Q1 is 1,635 (d 2,616 - 981): Q2 below Q1 | B row, ppt p.6; pack s.4 executed actions |
| Commissioned transformation (commissioned_mva) | no | G | 14,600 MVA Q2 FY27 | py, pq not disclosed. H1 25,100 (pack s.4) so Q1 is 10,500 (d 25,100 - 14,600): Q2 above Q1 | B row, ppt p.6; pack s.4 |
| Tripping per line (tripping_per_line) | no | A | 0.17 H1 FY27 | py value not printed; ppt p.8 says unchanged from H1 FY26 | B row, ppt p.8 |
| Receivable days (receivable_days) | no | G | 10.54 days Q2 FY27 | py 15.16 (Q2 FY26); pq 12.11 (Q1 FY27) | B row, ppt p.15 |
| Realisation rate (realisation_rate) | no | A | 102.1% H1 FY27 | py 102.7% (H1 FY26), -0.6 pp (d); still above 100% | B row, ppt p.15 |
| Works in hand (works_in_hand) | no | n/d | Rs 2.20 lakh cr at 30-Sep-26 (incl CWIP Rs 55,419 cr; excludes Pang-Kaithal HVDC) | No basis: py, pq, pye all not disclosed in B; no guidance. A broker, cited in the QS panel, says work-in-hand is up 45% YoY (QS BOS, pack s.5, 2026-12-01): broker view, not a company number, so not used for a grade. Concall summary (10-Nov-2026) says the orderbook strengthened | B row works_in_hand, ppt p.13 |
| Bidding pipeline (bidding_pipeline) | no | n/d | Rs 67,233 cr at 31-Oct-26 (Rs 63,086 cr under bidding + Rs 4,147 cr to be floated, profile, deck p.14) | No basis: py, pq, pye all not disclosed; no guidance. Level only, no trend. Not graded | B row bidding_pipeline, ppt p.14 |
| Debt : equity (debt_equity_split) | no | A | 59:41 at 30-Sep-26 | py 58:42 (30-Sep-25); pq not disclosed: slightly more debt-funded | B row, ppt p.19 |
| Net worth (net_worth) | no | G | Rs 1,06,748 cr | py 98,932 (30-Sep-25) +7.9% (d) | B row, ppt p.19 |
| Return on net worth, H1 not annualised (roe_h1) | no | A | 6.99% H1 FY27 | py 7.27% (H1 FY26), -0.28 pp (d): net worth grew faster than profit | B row, ppt p.19 |
| EPS H1 (eps_h1) | no | G | Rs 8.03 | py 7.74 (H1 FY26) +3.7% (d) | B row, ppt p.19 |
| CRISIL ESG (esg_crisil) | no | G | 66 (Sep-26) | pye 58 (2025-26, deck p.23) so +8 points (d 66 - 58); py / pq not disclosed (row note: p.23 chart shows a 2025-26 point, not a Sep-25 point). Concall summary also says CRISIL rose from 58 to 66. Low weight | B row esg_crisil, ppt p.23 |

**Balance sheet / cash flow (not marked individually):** gross debt Rs 1,51,207 cr at 30-Sep-26 vs Rs 1,35,923 cr a year ago, +11.2% (d, profile break signal, ppt p.19); cash Rs 14,206 cr at 30-Sep-26 (DB freeze, 2026-12-04); FY26 operating cash flow Rs 40,800 cr, FCF Rs 3,521 cr vs Rs 12,089 cr in FY25 (workbook, pack s.1).

**Profit (low weight):**
| KPI | shared? | Mark | This quarter | py / pq | Source |
|---|---|---|---|---|---|
| PAT consolidated (pat) | no | G | Rs 3,867 cr | py 3,566 +8.4% (d); pq 3,598 +7.5% (d) | B row, ppt p.16 |
| PAT H1 (pat_h1) | no | G | Rs 7,465 cr | py 7,197 (H1 FY26) +3.7% (d) | B row, ppt p.16 |
| PAT standalone (pat_standalone) | no | A | Rs 3,819 cr | py 3,555 +7.4% (d); pq 3,411 +12.0% (d). A: helped by subsidiary dividend income (Rs 345 cr per concall, pack s.4) | B row, ppt p.18 |

Screener cross-check, not marked (quarterly.csv, 2026-12-09, consolidated): operating profit Rs 9,716 cr (py 9,055; pq 9,430), OPM 82% (py 79; pq 82), other income Rs 333 cr (py 712; pq 202; cross-check only, no inference drawn; the deck figure on p.16 is used above), interest Rs 2,191 cr (py 2,148; pq 2,023), net profit Rs 3,866 cr vs deck Rs 3,867 cr (gap Rs 1 cr, flag dropped).

### Guidance and earnings quality
- **Guidance:** capex raised, capitalisation kept. Concall summary (10-Nov-2026, Plan file): "Capex guidance has been raised from ₹37,000 crore to ₹40,000 crore, while capitalization guidance is set at ₹25,000 crore to ₹30,000 crore."; the capitalisation target "remains intact" (pack s.4 Plans). Deck p.7 prints the range Rs 37,000-40,000 cr. Capex beyond FY27: "Future capex is expected to stay well above ₹40,000 crore" (concall summary, Plan file; no year given).
- **Capitalisation guide (settled in the profile):** Rs 25,000-30,000 cr for FY27, intact (deck p.7; concall Plan file). Broker context only: ICICI Securities (2026-11-04) describes the commissioning guidance as "widened"; the company's own deck number is the one used.
- **Misses in the last 4 quarters:** not determinable from the pack (no earlier guidance rows). Q1 FY27 summary: profit diluted by about Rs 560 cr of regulatory mechanics (pack s.4 Q1).
- **One-offs and quality:** Q2 growth tempered by Rs 354 cr regulatory impact plus Rs 193 cr order-timing / differential tariff recognition (deck p.17; concall Negatives). Incentive income fell to Rs 98 cr; dividends from subsidiaries rose to Rs 345 cr and from JVs to Rs 60 cr (concall executed actions). Standalone EBITDA of Rs 10,295 cr includes other income of Rs 1,851 cr, 18% (d), other income +37% YoY (profile break signal, deck p.18). Consolidated other income per the deck (p.16, consolidated P&L): Rs 239 cr in Q2 FY27 vs Rs 194 cr in Q2 FY26, +23% (Q1 FY27 Rs 200 cr); the deck figure is used over screener. A news item calls adjusted net profit +24% (pack s.8, 2026-11-05); the deck number (+8.4%) is used. The screener Mar-2026 quarter shows PBT 155 against net profit 4,546 and OPM 45%; cause not in the pack.
- **Profit vs cash:** FY26 net income Rs 15,928 cr vs operating cash flow Rs 40,800 cr (workbook; cash flow is large because of depreciation, d ratio 2.6x) but FCF only Rs 3,521 cr after capex. Q2 FY27 cash flow statement is not in the pack.
- **Net debt:** direction up. FY-end Rs 1,31,937 cr (31-Mar-26, pack C). Later figures: debt Rs 1,51,207 cr (deck p.19) less cash Rs 14,206 cr (DB, 30-Sep-26) = Rs 1,37,001 cr (d), +Rs 5,064 cr (+3.8%, d). Mixed sources; this later figure is the one used. Board approved FY27 borrowing up to Rs 45,000 cr of NCDs plus USD 800 mn ECBs (news, 2026-11-30 / 2026-12-01).
- **Receivables:** 10.54 days vs py 15.16 and pq 12.11; overdue balances above 45 days "declining significantly" (concall summary, 10-Nov-2026).

### Return since the last rebalance
0.5% (2026-09-16 to 2026-12-03); vs benchmark -6.2 pp; sub-sector -11.4 pp; stock-specific +5.1 pp (infra_tracker returns_SCTR_0005.csv, pack s.3; the two parts sum to -6.3 pp (d) against -6.2 shown, rounding). Contribution to the portfolio 0.06 pp. Stock-specific cause: no single dated cause isolated. Dated events in the window: Q2 results and interim dividend of Rs 3 per share (2026-11-02 / 11-03), six TBCB wins announced 2026-11-02 (news, pack s.8). Whether these drove the +5.1 pp was not tested, so the link is not claimed.

### The story
1. **Hypothesis.** Management, as the concall summary (10-Nov-2026, not a transcript) reports: the key execution bottleneck "has shifted away from equipment supply toward right-of-way and local clearances"; 981 ckm and 14,600 MVA commissioned in Q2. Street: ICICI Securities Buy, TP 350 (previous 360), 2026-11-04; PL Capital Buy, TP 321 (previous 317), 2026-11-03; Q1 notes: Nuvama Hold TP 283, PL Buy 331, ICICI Buy 360. 26 recommendations, buy ratio 0.692 vs 0.609 three months ago (workbook, 2026-12-02). Must be true: works in hand converts to capitalisation in H2 (needs Rs 15,700 cr more by FY27 on the low end, d 25,000 - 9,300); ROW delays and land-compensation cost stay contained; collections stay near 10-12 days.
2. **Catalysts.** Q3 FY27 results by 14-Feb-2027 (regulatory deadline): capitalisation and capex run-rate. HVDC awards "by FY28" (guidance_hvdc_awards). Bidding pipeline Rs 67,233 cr, GEC-III Rs 1.36 lakh cr and BESS Rs 50,000 cr (concall summary). Pang scheme revised to EHVAC 3.75 GW, about Rs 31,000 cr, discussed at the 44th NCT on 29-Oct-2026 (deck p.13). Data centre commissioning expected in FY2027 (deck p.22). News since: Ministry of Power allotted a 7.5 GW RE transmission scheme (est. Rs 314.28 bn) on the RTM route (2026-12-09, after the return window).
3. **Risks, ranked.** (a) Capitalisation back-ended: H1 Rs 9,300 cr vs Rs 25,000-30,000 cr; Q3 capitalisation shows it. (b) Land compensation raising project cost, quantum unknown (concall Negatives; both brokers). (c) Regulatory timing keeps reported growth low: Rs 354 cr + Rs 193 cr items. (d) Rising debt: +11.2% YoY (d), D:E 59:41 vs 58:42. (e) Competition from new entrants in intra-state bids (PL Capital, 2026-11-03).
4. **QS vs marks.** QS 7.7 (previous 7.2, 2026-09-07): MGS 8 (8), RSS 7 (8), BOS 8 (7), BRS 8 (6), NPS 8 (8), NNS 7 (6). Agrees with marks on growth, availability and collections. Slight disagreement: QS rose on broker dimensions while the marks keep capex / capitalisation at A (back-ended) and RoE H1 slipped to 6.99% from 7.27%.
5. **Bear case outside the marks.** Standalone transmission charges H1 -1% YoY (deck p.18, profile) while consolidated +4% shows growth comes from subsidiary SPVs; stake-level returns and the allowed RoE are not in the pack. ICICI cut its TP from 360 to 350 despite Buy. Not in any source: allowed RoE or tariff outlook (company gave none), net debt / EBITDA.

**Profile may be stale (storage under the Section 62 RTM route):** concall (Plan file, 10-Nov-2026) says integrated storage is now allowed under RTM, regional clearances secured and petitions filed. BESS is Rs 250 cr of works in hand (profile, deck p.13) against Rs 2.20 lakh cr; a BESS tender at Rayalaseema was floated (news 2026-11-17). Adds optionality; it does not change the thesis.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: P/B against the regulated RoE; cross-check: P/E on 5-year average EPS and dividend yield. The allowed RoE and regulated equity are not in the pack, so code computes P/B only.
- Market cap Rs 2,60,184 cr (workbook, 2026-12-02); price Rs 279.75; -13.9% from the 52-week high; 1m / 3m / 6m / 1y +5.6% / +5.8% / -1.9% / +3.6%.
- P/B 2.59 (market cap / FY26 equity, 31-Mar-26). With the deck's net worth of Rs 1,06,748 cr (30-Sep-26) it is 2.44 (d 2,60,184 / 1,06,748).
- P/E LTM 16.06; P/E on 5-year average EPS 17.01 (mean EPS FY22-26 Rs 16.45); forward P/E 1y / 2y 15.5 / 14.5; dividend yield 3.32% (screener, 2026-12-09). EV/EBITDA TTM 11.19 (not the main measure, no CWIP adjustment; CWIP Rs 55,419 cr).
- Question these numbers raise: what return on the regulated equity does 2.4-2.6x book need, given H1 return on net worth of 6.99% (not annualised) and a workbook ROE falling from 23.0% (FY22) to 16.5% (FY26)? Forward EPS growth is 5.1% (FY1) and 12.2% (FY2) (workbook); the price needs the capitalisation ramp to deliver the FY2 step.
- Shareholding 2026-11-20 vs 2026-08-31: promoter 51.34% (0.00 pp), MF 12.76% (-0.86 pp), FII 24.03% (-0.30 pp). Street counts above. Brokers' CMP was Rs 260 on 3-4 Nov; the workbook price is Rs 279.75 on 2-Dec.

### Data gaps
- DPU and net debt / EBITDA: not disclosed (rows dpu, leverage).
- No basis, so n/d: project_wins_tbcb, works_in_hand, bidding_pipeline (guidance none; py, pq, pye not disclosed or empty). py or pq not disclosed, other trend used: commissioned_ckm and commissioned_mva (pq derived as H1 less Q2, pack s.4), tripping_per_line (py value not printed; deck p.8 says unchanged), esg_crisil (pye 58 used). For debt_equity_split, net_worth: pq not disclosed. H1 lines have no pq by construction.
- Pledge: not_found (blank = none reported).
- Allowed RoE, regulated equity, dividend and net-debt plans, tariff outlook: not in the documents read.
- Prior-quarter guidance and capitalisation history (to count misses): not in the pack. Q2 cash flow statement: not in the pack.
- Share count and broker TP on the latest price: pack gives no deck broker target; ICICI and PL TPs above.
- Capex_capitalisation row holds only Q2 capex 9,099; Q2 capitalisation 4,023, H1 capex 16,864, H1 capitalisation 9,300 and the py values are read from deck p.7 (ppt_Nov_2026.txt), not from the B row.
- `project_wins_tbcb` is definition_changed: H1 to 31-Oct-26.

## Lens: infra
**Role:** held (start weight 11.55%). **Sub-sector:** transmission (review group networks).
**Theme fit:** passes the transmission inclusion test: core transmission is 92.8% of Q2 FY27 total income (d 11,191 / 12,055; deck p.16, per profile). Sub-sector inclusion_test text is not yet written in the sector file; the test applied is the revenue-share relied on.
**Rule result:** HOLD because no core KPI is R (capex_capitalisation A, availability G; project_wins_tbcb, dpu and leverage n/d for no basis or not disclosed), no hard check fails and no governance event is in the pack. **Call: HOLD**
**Why:** every graded core mark is G or A, collections and availability are strong, and the capex guide moved up (the concall summary says the orderbook strengthened, but the pack has no prior value to grade it). **Main worry:** capitalisation is back-ended (H1 Rs 9,300 cr of a Rs 25,000-30,000 cr guide) with land-compensation cost risk.
**Next-quarter triggers (from break_signals):**
1. Q3 FY27 capitalisation (capex_capitalisation, shared yes): below Rs 7,850 cr (d, 15,700 / 2, an even H2 split of the low end of the guide) without the Rs 25,000 cr guide being reiterated, or the capitalisation guide cut: REVIEW, 14-Feb-2027 (regulatory deadline).
2. Consolidated transmission charges YoY at or below zero in Q3 FY27 (transmission_charges, shared no; Q2 was +4.2% (d), standalone H1 -1%): REVIEW, 14-Feb-2027 (regulatory deadline).
3. Debt : equity at 61:39 or worse, or debt up more than the 11.2% (d) seen at 30-Sep-26 (debt_equity_split, shared no; now 59:41, py 58:42): REVIEW, 30-May-2027 (regulatory deadline for year-end FY27 results).
**Thesis:** proposed (setup quarter). Drivers: (1) capitalisation converting works in hand (capex_capitalisation); (2) order wins refilling the pipeline (project_wins_tbcb, bidding_pipeline; both ungraded this quarter, no comparator); (3) availability above the incentive level (availability 99.81% vs 99.75%); (4) collections and profit growth (receivable_days, pat). Kill criteria: capitalisation guide cut with core mark R in two quarters; availability below 99.75%; two core KPIs R; a governance event.

