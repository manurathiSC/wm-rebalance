# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `cables_wires`, Q2FY27 (cycle 2026Q4)

Built 2026-12-12 by `rebal.py subsector-pack` from frozen files. Sub-sectors: cables_wires. Holdings in this group: APARINDS, KEI, POLYCAB. Universe names: 8.

Benchmark Nifty 500. Returns file for context: `infra_tracker/rebalance_2026Q4/data/returns_SCTR_0005.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| cables_wires | 1 | FINCABLES | eligible | 63.8 | True |  |
| cables_wires | 2 | RRKABEL | eligible | 63.4 | True |  |
| cables_wires | 3 | DIACABS | eligible | 56.6 | False |  |
| cables_wires |  | VMARCIND | blocked | 56.8 | False | BLOCKED: fails promoter_pledge_flag, mf_sdp_check_all_cap (mf_shareholding_gt100 0.00 vs cut-off 2.5; promoter_pledged 43.15 vs cut-off 39.4469; pledged_shareho |
| cables_wires |  | UNIVCABLES | blocked | 49.7 | False | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.90 vs cut-off 2.5) |

## 2. Sub-sector `cables_wires`: Cables, wires and conductors

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `sales_volume` (shared): C&W volume growth: volume growth (not just value; copper inflates value)
- `mix_institutional_b2c_export` (shared): Mix: institutional vs B2C; export share
- `ebitda_margin` (shared): EBITDA margin: vs guided band
- `capacity_capex` (shared): Capacity and capex: capacity added on schedule; utilisation
- `working_capital_days` (shared): Working capital: debtor and inventory days

Nudge questions: Strip the copper price effect out of revenue growth before marking. | New entrants (e.g. large conglomerates entering C&W): check pricing commentary.

Macro indicators listed: LME copper and aluminium; power and real-estate capex (end demand); competitive entry news

### Sub-sector note (`config/subsector_notes/infra/cables_wires.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Cables, wires and conductors

Portfolio: Infra (SCTR_0005). Sub-sector id: `cables_wires`. Cycle: 2026Q4 (setup quarter). Business type: commodity_converter. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (8): APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES, VMARCIND. Held in Infra: APARINDS, KEI, POLYCAB. Approved profiles: APARINDS, KEI, POLYCAB.

## 1. What it is and how it makes money
Convert copper and aluminium into power cables, building wires, conductors and specialty products, and sell to utilities, industry and retail. Money is the margin over the metal, so volume and mix matter more than revenue. Source: LEARN_infra_analysis.md 3.7.

## 2. The KPIs that matter, and why
- C&W volume growth, not value (config; copper inflates value) (profile ids vary: Polycab `wc_revenue_growth`, APAR `conductor_volume`).
- Mix: institutional vs retail, export share (config; `exports_share`, `export_mix`).
- EBITDA margin vs the company's own band (config; `ebitda_margin`).
- Capacity and capex on schedule, utilisation (config).
- Working-capital days vs normal (config; Polycab `working_capital_days_closing`).

## 3. The cycle
- Drivers and phase reading: Power and real-estate capex, utility orders, copper and aluminium prices, channel inventory, new entrants. Phase read (proposed): strong while volume grows in double digits excluding metal and margin sits in or above the band; a late sign is working capital far below normal (it reverts) or margin returning to the band without volume making up. Strip the copper effect from revenue growth before marking (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA (default `commodity_converter`).
- Cross-check: EV per tonne or per unit of capacity; P/E on 5-year average EPS (default). EV per tonne is rarely disclosed for cables, so P/E on 5-year average EPS is the usual cross-check (proposed).
- What not to use, and why: P/E LTM alone (flatters at a margin peak) (default).
- Adjustment from the default: Default kept; EV per tonne replaced by ex-metal volume growth read next to the multiple (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): 22.02x to 122.71x, median 24.30x, n=8 (APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES, VMARCIND)
  - P/E on 5-year average EPS: 29.14x to 573.85x, median 66.62x, n=8 (APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES, VMARCIND)
  - LTM EPS vs 5-year average EPS: 1.44x to 8.18x, median 1.94x, n=7 (APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES)
  - P/E (LTM): 17.93x to 76.88x, median 34.15x, n=7 (APARINDS, DIACABS, FINCABLES, KEI, POLYCAB, RRKABEL, UNIVCABLES)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Volume growth ex-metal; (2) EBITDA margin vs own band; (3) Working-capital days vs normal; (4) Capacity added on schedule.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; the config excludes consumer electricals (Havells, V-Guard), EMS and electrodes.

## 6. Red flags and traps
- Revenue growth mostly from copper.
- Working capital far below normal.
- Acceptances counted as net cash (LEARN 3.7: KEI).
- New large-group entrants cutting prices.
- The EV/EBITDA maximum in the range is likely a distorted EBITDA base; read the median.

## 7. Hypothesis template
> [Company] grows cable volume at [x]% (ex-metal) with margin at [y]% against a normal band of [a-b]%. The price assumes margin near today's level. It breaks if volume growth falls below [x] once copper stabilises, or margin returns to the band without volume making up. (LEARN 3.7 frame)

## 8. Macro to watch
- LME copper and aluminium prices
- Power and real-estate capex (CGA monthly capex; RERA launches)
- Competitive entry news (company announcements)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Peer group fell about 14-15% between 16-Sep and 3-Dec-26; KEI fell 10-11.5% on results day on a wires and cables margin of 11.3% vs 12.0% expected (LEARN 3.7; returns_SCTR_0005.csv).
- UltraTech launched an Ultravolt wires business on 3-Sep-26 (LEARN 3.7).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Workbook 1: members (8) and peer table of the shared KPIs (`cables_wires/peer_table.csv`, 30 rows)

Members: APARINDS (held); KEI (held); POLYCAB (held); DIACABS (eligible); FINCABLES (eligible); RRKABEL (eligible); UNIVCABLES (blocked); VMARCIND (blocked)

**Banners (print each, unchanged, on every line that mentions the name):**

- UNIVCABLES: BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.90 vs cut-off 2.5)
- VMARCIND: BLOCKED: fails promoter_pledge_flag, mf_sdp_check_all_cap (mf_shareholding_gt100 0.00 vs cut-off 2.5; promoter_pledged 43.15 vs cut-off 39.4469; pledged_shareholding 27.99 vs cut-off 17.1442)

**capacity_capex**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-29 | not_disclosed | searched deck and concall; no Q2 capacity or utilisation figure; H1 capex is on K16 |
| KEI | held | H1 FY27 | 402 | Rs Cr | not stated |  | KEI/concall/Q2FY27/OverallSummary_KEI_Q2FY27_6ae411a461 | 2026-10-29 | definition_changed | Sanand capex, printed for H1 FY27 not Q2 FY27; Phase 2 commercial production by end-March 2027 (Plan |
| POLYCAB | held | Q2 FY27 | 2,924 | Rs mn | consolidated |  | POLYCAB/screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10 | ok | Q2 capex spends; H1 FY27 6,090; capacity added not printed; Capex Spends row |
| DIACABS | eligible | Q2 FY27 | 366 | Rs cr | not stated |  | DIACABS/concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b5135 | 2026-11-07 | ok | incremental investment across six to seven projects; utilisation not disclosed |
| FINCABLES | eligible | Q2 FY27 | 8 | million km | not stated |  | FINCABLES/concall/Q2FY27/Plan_FINCABLES_Q2FY27_6afe6f92 | 2026-11-18 | definition_changed | planned fibre capacity by year-end, not a Q2 actual; preform 4M km, cabling 12-15M km; solar cable t |
| RRKABEL | eligible | FY27 | 550 to 600 | Rs cr | not stated |  | RRKABEL/concall/Q2FY27/Plan_RRKABEL_Q2FY27_6aecc67abf0d | 2026-11-04 | ok | FY27 capex plan INR 550 crores to INR 600 crores per concall plan; deck has no capex or capacity fig |

**ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | held | Q2 FY27 | 11.4% | % | consolidated |  | APARINDS/screener/Q2FY27/ppt_Nov_2026.txt: p.2 | 2026-10-29 | ok | SHARED; Q2 FY26 8.7%; EBITDA Margin row of consolidated highlights |
| KEI | held | Q2 FY27 | 10.62% | % | standalone |  | KEI/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-21 | ok | Copied from K09 (EBITDA margin Q2 FY27); call guides around 11% for the year; Same standalone EBITDA |
| POLYCAB | held | Q2 FY27 | 14.4% | % | consolidated |  | POLYCAB/screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10 | ok | Consolidated P&L, EBITDA row % |
| DIACABS | eligible | Q2 FY27 | 12.9% | % | not stated |  | DIACABS/screener/Q2FY27/ppt_Nov_2026.txt: p.2 | 2026-11-03 | ok | EBITDA Rs 133 cr; SHARED line |
| FINCABLES | eligible | Q2 FY27 | 13.6% | % | standalone |  | FINCABLES/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11-13 | ok | consolidated 13.7% on p11 |
| RRKABEL | eligible | H1 FY27 | 8.9% | % | consolidated |  | RRKABEL/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-10-28 | ok | EBITDA % row of consolidated P&L (printed as Operating EBITDA on p.5) |

**mix_institutional_b2c_export**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | held | Q2 FY27 | 27.6% | % | consolidated |  | APARINDS/screener/Q2FY27/ppt_Nov_2026.txt: p.2 | 2026-10-29 | ok | export share only; institutional vs B2C split not printed; Same printed export mix line as export_mi |
| KEI | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-21 | not_disclosed | no institutional vs B2C or export share printed; dealer share 58.79% (p.4) is a different split; exp |
| POLYCAB | held | Q2 FY27 | 5.0% | % | consolidated |  | POLYCAB/screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10 | ok | export share as exports_share; institutional vs B2C split not printed; Current 5.0% is the Exports C |
| DIACABS | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; institutional vs B2C and export share not printed (product mix on p.10 on |
| FINCABLES | eligible |  |  |  |  |  |  |  | not_disclosed | deck p5 gives business-segment mix only; no institutional, B2C or export split |
| RRKABEL | eligible | Q2 FY27 | 32% | % | consolidated |  | RRKABEL/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-28 | ok | Export share of Q2 FY27 revenue (deck p.8); institutional vs B2C split not printed |

**sales_volume**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | held | Q2 FY27 | -9.2% | % | not stated |  | APARINDS/screener/Q2FY27/ppt_Nov_2026.txt: p.3 | 2026-10-29 | ok | conductor (C&W) volume YoY; cable volume not printed; Year-ago and Q1 FY27 YoY volume change not pri |
| KEI | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-21 | not_disclosed | searched deck and concall: only value growth printed (domestic W&C +45.76%, p.4); Q2 volume growth n |
| POLYCAB | held | Q2 FY27 |  |  |  |  |  | 2026-10-19 | not_disclosed | concall (Pos json) says volumes grew mid- to high-single digits; no number printed |
| DIACABS | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; volume growth not printed as a number (concall says growth is partly real |
| FINCABLES | eligible |  |  |  |  |  |  |  | not_disclosed | searched deck and concall; no volume growth figure printed |
| RRKABEL | eligible | Q2 FY27 | high single digits | as printed | not stated |  | RRKABEL/concall/Q2FY27/OverallSummary_RRKABEL_Q2FY27_6a | 2026-11-04 | ok | Concall summary: overall volumes grew in high single digits; wires double digits, cables single digi |

**working_capital_days**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-29 | not_disclosed | searched deck and concall; balance sheet gives amounts, not days |
| KEI | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-21 | not_disclosed | searched deck and concall: no days printed; balance sheet p.10 gives inventories 285.07 and trade re |
| POLYCAB | held | Q2 FY27 | 33 | days | consolidated |  | POLYCAB/screener/Q2FY27/ppt_Oct_2026.txt: p.18 | 2026-10 | ok | receivable (debtor) days; inventory days 86 in same block; same block question as working_capital_da |
| DIACABS | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no debtor or inventory days printed |
| FINCABLES | eligible | Q2 FY27 |  | days |  |  | FINCABLES/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-11-13 | not_found | searched deck p9; inventory, receivable and payable day figures are not labelled clearly in the pack |
| RRKABEL | eligible | Sep-26 | 46 | days | not stated |  | RRKABEL/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-28 | ok | Working capital days chart, Sep-26 value; concall summary also says 46 days |

### Workbook 2: peer quarterly P&L (`cables_wires/peer_pnl.csv`, 48 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-09). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| APARINDS | held | 5715.0 | 5480.0 | 6603.0 | 6591.0 | 6931.0 | +21.3% |
| KEI | held | 2726.0 | 2955.0 | 3476.0 | 3185.0 | 3776.0 | +38.5% |
| POLYCAB | held | 6477.0 | 7636.0 | 8864.0 | 8210.0 | 9899.0 | +52.8% |
| DIACABS | eligible | 438.0 | 474.0 | 696.0 | 690.0 | 1032.0 | +135.6% |
| FINCABLES | eligible | 1376.0 | 1599.0 | 1951.0 | 2013.0 | 2269.0 | +64.9% |
| RRKABEL | eligible | 2164.0 | 2536.0 | 2964.0 | 3168.0 | 3284.0 | +51.8% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| APARINDS | held | 8.1 | 8.2 | 7.5 | 11.5 | 10.4 | +2.3 |
| KEI | held | 9.9 | 10.8 | 11.0 | 12.4 | 10.0 | +0.1 |
| POLYCAB | held | 15.8 | 12.7 | 13.1 | 13.8 | 14.4 | -1.4 |
| DIACABS | eligible | 10.5 | 14.6 | 11.2 | 11.2 | 11.1 | +0.6 |
| FINCABLES | eligible | 10.5 | 9.9 | 9.2 | 12.1 | 13.7 | +3.2 |
| RRKABEL | eligible | 8.1 | 8.0 | 8.8 | 8.9 | 8.6 | +0.5 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| APARINDS | held | 252.0 | 209.0 | 253.0 | 467.0 | 447.0 | +77.4% |
| KEI | held | 204.0 | 235.0 | 284.0 | 274.0 | 262.0 | +28.4% |
| POLYCAB | held | 693.0 | 630.0 | 786.0 | 797.0 | 990.0 | +42.9% |
| DIACABS | eligible | 24.0 | 50.0 | 57.0 | 58.0 | 108.0 | +350.0% |
| FINCABLES | eligible | 163.0 | 164.0 | 224.0 | 249.0 | 273.0 | +67.5% |
| RRKABEL | eligible | 116.0 | 118.0 | 168.0 | 205.0 | 181.0 | +56.0% |

### Workbook 3: valuation (`cables_wires/valuation.csv`, 154 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | held | 58629.3 | 24.19 | 42.5744 | 77.69 | 1.935 | 10.8706 | 0.38 | 87.4 | 58716.7 | 2427.0 | 26.0121 |
| KEI | held | 36058.4 | 23.58 | 34.1539 | 57.22 | 1.675 | 5.4102 | 0.12 | -1279.1 | 34779.3 | 1475.0 | 26.0121 |
| POLYCAB | held | 114404.0 OUTLIER | 24.41 | 36.2478 | 66.59 | 1.841 | 9.5269 | 0.61 | -49.4 | 114354.6 OUTLIER | 4685.0 OUTLIER | 26.0121 |
| DIACABS | eligible | 21270.4 | 122.71 OUTLIER | 76.8819 OUTLIER | 573.85 OUTLIER | 8.184 OUTLIER | n/m out | n/m out | 2417.4 OUTLIER | 23687.8 | 193.0 | 26.0121 |
| FINCABLES | eligible | 18461.3 | 29.2 | 20.2778 | 29.14 | 1.437 | 3.0335 | n/m out | -2050.3 OUTLIER | 16411.0 | 562.0 | 26.0121 |
| RRKABEL | eligible | 20303.6 | 30.47 | 30.2138 | 66.65 | 2.268 | 7.8867 | n/m out | 200.6 | 20504.1 | 673.0 | 26.0121 |
| UNIVCABLES | blocked | 3881.4 | 22.02 | 17.9272 | 35.35 | 1.974 | 2.0525 | n/m out | 1139.6 | 5020.9 | 228.0 | 26.0121 |
| VMARCIND | blocked | 3988.4 | 23.79 | n/m out | 110.24 | n/m out | 13.7768 | n/m out | 204.8 | 4193.2 | 176.3 | 26.0121 |
| **median (all in range)** | | 20787.0 | 24.3 | 34.15 | 66.62 | 1.94 | 7.89 | 0.38 | 144.0 | 22095.95 | 617.5 | 26.01 |
| **trimmed min** | | 3881.4 | 22.02 | 17.93 | 29.14 | 1.44 | 2.05 | too few peers (n=3) | -1279.1 | 4193.2 | 176.3 | 26.01 |
| **trimmed max** | | 58629.3 | 30.47 | 42.57 | 110.24 | 2.27 | 13.78 | too few peers (n=3) | 1139.6 | 58716.7 | 2427.0 | 26.01 |
| **full min** | | 3881.4 | 22.02 | 17.93 | 29.14 | 1.44 | 2.05 | 0.12 | -2050.3 | 4193.2 | 176.3 | 26.01 |
| **full max** | | 114404.0 | 122.71 | 76.88 | 573.85 | 8.18 | 13.78 | 0.61 | 2417.4 | 114354.6 | 4685.0 | 26.01 |
| **outlier tickers** | | POLYCAB | DIACABS | DIACABS | DIACABS | DIACABS | none | too few peers (n=0) | DIACABS FINCABLES | POLYCAB | POLYCAB | none |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: TTM Dec 2025..Sep 2026 / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield: screener / stocks/APARINDS/screener/page.html top ratios / 2026-12-09; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: TTM Dec 2025..Sep 2026 / stocks/APARINDS/quarterly.csv Operating Profi / 2026-09-30; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`cables_wires/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| LME copper and aluminium |  |  |  |  |  |  | to fetch |
| power and real-estate capex (end demand) |  |  |  |  |  |  | to fetch |
| competitive entry news |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`cables_wires/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/cables_wires.md secti |  | Power and real-estate capex, utility orders, copper and aluminium prices, channel inventory, new entrants. Phase read (proposed): strong while volume grows in double digits excluding metal and margin sits in or above the band; a late sign is working capital far below normal (it reverts) or margin returning to the band without volume making up. Strip the copper effect from revenue growth before mar |
| Current reading |  | config/subsector_notes/infra/cables_wires.md secti |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 10.8 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 10.2 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 52.3 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 61.8 % (n=6, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`cables_wires/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/cables_wires/cables_wires_workbook.xlsx` (do not read it; it is the same data).

## 3. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)

### APARINDS (`cycles/2026Q4/cards/APARINDS.md`, `APARINDS.json`)

Checker verdict: **pass** (0 issues; `checks/APARINDS.json`).

# APAR Industries (APARINDS): infra HOLD-REVIEW

**Thesis (one line):** A metal-converter group (conductors, cables, specialty oil) whose record order book (Rs 12,025 cr) is meant to turn into volume and margin as the transmission, reconductoring and data-centre cable orders are delivered; the Q2 profit jump leans on a record oil margin that management says is not a new normal (proposed thesis, setup quarter).
**Quarter in one line:** Value and profit rose (revenue +21.3%, PAT +77.8% YoY) but conductor volume fell 9.2% YoY for a second quarter, H1 operating cash flow was -863 cr, and the group margin rise came mostly from the oil division; guidance was kept, none was cut, and the price fell 8.2% in the infra window.

Sources used on this card: `PPT` = deck `screener/Q2FY27/ppt_Nov_2026.txt` (29-Oct-2026, page numbers as in the pack); `CALL` = transcript chunks in `concall/Q2FY27/Main_APARINDS_Q2FY27_6aecc67cbf0d3c9c4245387f.json` (call of 29-Oct-2026, page = transcript page); `Pos / Neg / Plan / OverallSummary` = concall summary files of 04-Nov-2026 (no page numbers); `pack s.N` = section N of `pack.md`; `B` = section B of the pack (`kpi_values.csv`).

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Value vs cut-off (pack s.1): trading 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1; liquidity: % of days Rs 10 lakh < 25% of the day's value 93.2203 vs >= 90, Rs 10 lakh as % of average daily value 0.0423 vs < 20, as % of least-traded day 0.1292 vs < 50 (lookback 31-Aug to 30-Nov-2026); promoter pledge n/a vs < 39.4469 and total pledged n/a vs < 17.1442 (blank = none reported; `code_pledged_pct` is not_found in B, flag shows 1); MF holding 20.9773% vs >= 2.5; default probability (SDP) 0.0379 vs < 0.2. PSU flag 1 (not PSU). All hard checks pass, so no dedicated review. No banner (held; candidate_status.csv shows `held`, no OVERRIDE / BLOCKED / HOLD-REVIEW line).
Soft checks failing (workbook fail comment, context only, not a hard check): `change_1m` got -0.107 vs cut-off -0.03469; `change_3m` got -0.1953 vs cut-off -0.17797.

### KPI marks (infra / cables_wires; against the company's own guidance and trend)
Mark rule (`mark_rule_default`): G = met or beat own guidance, or improving YoY and QoQ; A = in line or mixed, helped by one-offs, guidance kept but back-ended; R = missed or cut guidance, or worse YoY two quarters running. Profit is low weight. Where B shows "not disclosed" for py or pq I name the other source used for the trend.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| C&W volume growth (`sales_volume`) | yes | R | -9.2% YoY (conductor volume, 57,137 MT) | py / pq not printed in this row; same series as `conductor_volume`: py 62,937 MT (Q2 FY26), pq 53,279 MT (Q1 FY27). Q1 FY27 YoY: H1 FY26 120,069 less Q2 FY26 62,937 = 57,132 MT (d); 53,279 / 57,132 - 1 = -6.7% (d). Down YoY two quarters running. Guidance (OverallSummary, 04-Nov-2026): "management expects the recent volume decline to bottom out next quarter, with Q3 and Q4 likely stronger as project completion activity seasonally picks up." (not yet tested); CALL p.23: "we expect the second half from conductors volume to be stronger than the first half". Cable volume not printed | B `sales_volume` Q2 FY27, PPT p.3, 29-Oct-2026; OverallSummary, 04-Nov-2026 |
| Mix: export share (`mix_institutional_b2c_export`) | yes | A | export mix 27.6% | py 34.7% (Q2 FY26); pq 27.5% (Q1 FY27); pye not disclosed. Down 7.1 pp YoY (d) but flat QoQ; management ties it to about Rs 800 cr of DDP goods in transit (CALL p.2). Institutional vs B2C split not printed. No guidance | B Q2 FY27, PPT p.2; CALL p.2 |
| EBITDA margin (`ebitda_margin`) | yes | A | 11.4% (post open-period forex) | py 8.7% (Q2 FY26); pq 12.4% (Q1 FY27); up 2.7 pp YoY, down 1.0 pp QoQ (PPT p.2). Mixed trend; oil division is 38.0% (d, 299 / 787) of Q2 EBITDA and management says the oil margin is not a new normal. No group band; cable band is marked separately | B Q2 FY27, PPT p.2, p.4; CALL p.17 |
| Capacity and capex (`capacity_capex`) | yes | n/d | not disclosed in B | status not_disclosed (no capacity or utilisation figure in the fetch); no basis in B, so not graded. See Data gaps: the call transcript does give utilisation (CALL p.15-16) | B row empty, 29-Oct-2026 |
| Working capital (`working_capital_days`) | yes | n/d | not disclosed in B | status not_disclosed (balance sheet gives amounts, not days); no basis in B, so not graded. Amounts are read under Balance sheet below and in Guidance and earnings quality | B row empty, 29-Oct-2026 |
| Revenue (`revenue_consolidated`) | no | G | Rs 6,931 cr, +21.3% YoY, +5.2% QoQ | py 5,715 (Q2 FY26); pq 6,591 (Q1 FY27). Price-led: conductor revenue +21.1% on volume -9.2% (revenue per MT +33.4% (d), (3,753 / 57,137) / (3,100 / 62,937) - 1) | B Q2 FY27, PPT p.2, p.3 |
| Revenue H1 (`revenue_consolidated_h1`) | no | G | Rs 13,522 cr, +25.0% | py 10,820 (H1 FY26); pq not printed | B H1 FY27, PPT p.2 |
| EBITDA post forex (`ebitda_post_forex`) | no | A | Rs 787 cr | py 499 (Q2 FY26); pq 814 (Q1 FY27): +57.8% YoY, -3.3% QoQ (PPT p.2). Oil added +194 cr (d, 299 - 105) of the +288 cr (d, 787 - 499) YoY rise, 67.4% (d) | B Q2 FY27, PPT p.2, p.4 |
| Pending order book (`order_book`) | no | G | Rs 12,025 cr | B py / pq "not disclosed"; deck: "up 67.2% v/s H1 FY26" (PPT p.3); Q1 FY27 backlog about Rs 10,190 cr (pack s.4, previous-quarter summary), so +18.0% QoQ (d, 12,025 / 10,190 - 1). Export share of order book 51.0% (PPT p.3) | B 30-Sep-26, PPT p.3; pack s.4 |
| New orders (`new_orders_q2`) | no | G | Rs 4,775 cr | B py / pq "not disclosed"; deck: "up 123.1% v/s Q2 FY26" (PPT p.3) | B Q2 FY27, PPT p.3 |
| Conductor volume (`conductor_volume`) | no | R | 57,137 MT | py 62,937 (Q2 FY26): -9.2%; pq 53,279 (Q1 FY27): +7.2% QoQ; H1 -8.0% (110,416 vs 120,069). Deck reason: "Lower volumes are mainly because of sales clearances and lower demand due to increased metal prices and freights rates" (PPT p.3). Same fact as `sales_volume` | B Q2 FY27, PPT p.3 |
| Oil volume (`oil_volume`) | no | R | 128,590 KL | py 160,651 (Q2 FY26): -20.0%; pq 129,085 (Q1 FY27): -0.4%. Q1 FY27 YoY: 310,148 - 160,651 = 149,497 KL (d); 129,085 / 149,497 - 1 = -13.7% (d), so down two quarters running. Deliberate: sales limited to stronger payers (CALL p.17; Neg summary). Oil growth guidance 5-7% is for the segment (revenue +35.6%) | B Q2 FY27, PPT p.4 |
| Oil EBITDA per KL (`oil_ebitda_per_kl`) | no | A | Rs 23,262 per KL | py 6,517 (Q2 FY26); pq 25,482 (Q1 FY27): up 3.6x YoY, down 8.7% QoQ (d, 23,262 / 25,482 - 1). Management: "There is a some amount of gain that has happened in Q2." (Kushal Desai, CALL p.17) | B Q2 FY27, PPT p.4 |
| Export mix, consolidated (`export_mix`) | no | A | 27.6% | py 34.7%; pq 27.5%; pye not disclosed. Same row as the mix line above | B Q2 FY27, PPT p.2 |
| Premium mix, conductor (`premium_mix_conductor`) | no | A | 39.4% | py 45.3% (Q2 FY26); pq not disclosed in B (Q1 FY27 premium products 50.3% of sales, pack s.4 previous-quarter summary); H1 44.1% (PPT p.3). Down YoY and QoQ, but a one-quarter YoY basis only, so not R | B Q2 FY27, PPT p.3; pack s.4 |
| Cable pending orders (`cable_pending_orders`) | no | G | Rs 3,012 cr | py 1,653 (year ago): +82.2% (d, 3,012 / 1,653 - 1); guidance (Plan summary, paraphrase, no quotation): order book rising to nearly INR 30 billion, i.e. about Rs 3,000 cr: met | B 30-Sep-26, PPT p.5; Plan summary 04-Nov-2026 |
| Cable EBITDA margin (`cable_ebitda_margin`) | no | G | 11.0% | py 10.2% (Q2 FY26); pq 10.6% (Q1 FY27): up YoY and QoQ. Guidance: "continues to guide cable EBITDA margins toward 11% to 12%" (and 10-12% in a later Plan sentence): at the low end of the first band, inside the second. H1 10.8% | B Q2 FY27, PPT p.5; guidance_cable_ebitda_margin 04-Nov-2026 |
| Operating cash flow H1 (`cfo_h1`) | no | R | Rs -863 cr | py +169 (H1 FY26): swing of -1,032 cr (d). Working-capital movement: receivables -447, inventories -901, payables -771 = -2,119 cr (d) | B H1 FY27, PPT p.10 |
| Capex H1 (`capex_h1`) | no | A | Rs -505 cr (outflow) | py -407 (H1 FY26): +24.1% (d, 505 / 407 - 1). Guidance: about Rs 1,500 cr over 12-15 months, about Rs 500 cr spent, "timing may slip by a quarter" (guidance_domestic_capex); CFO: "we are looking at the capex of around INR1,500 crores" (Ramesh Iyer, CALL p.11) | B H1 FY27, PPT p.10; B guidance row 04-Nov-2026 |
| Net profit, low weight (`pat`) | no | A | Rs 447 cr | py 252 (Q2 FY26); pq 467 (Q1 FY27): +77.8% YoY, -4.3% QoQ (PPT p.2). Other income Rs 61 cr is 10.2% (d, 61 / 597) of PBT | B Q2 FY27, PPT p.2, p.7 |
| DC orders (`dc_ehv_cable_demand`) | yes | n/d | Rs 1,000 cr ("nearly INR 1,000 crores") | ai_dc KPI, listed in pack s.10 only for the ai_dc lens; not marked in this infra lens. No py or pq in B (Q2 FY27 only): no basis | B Q2 FY27, Pos summary 04-Nov-2026 |

Balance sheet (deck p.9, 30-Sep-26 vs 31-Mar-26, no B rows; amounts in Rs cr): inventories 5,055 vs 4,153 (+21.7% (d)); trade receivables 5,245 vs 5,334 (-1.7% (d)); trade payables 78 + 5,577 = 5,655 vs 67 + 6,789 = 6,856 (-17.5% (d)); inventories + receivables - payables = 4,645 vs 2,631 (d), up 2,014 (d). Borrowings 615 + 273 = 888 vs 433 + 408 = 841 (d). Marked in the break-signal context, not as a core mark (no days row).

### Guidance and earnings quality
- **Guidance:** kept, not raised or cut. No full-year FY27 revenue or EBITDA guidance is given (B `guidance_full_year_fy27_revenue_or_ebitda`: not_disclosed). Stated items: cable growth "about 25% year-on-year" (cable revenue Q2 +22.1%, H1 +25.7%, PPT p.5; more than Rs 440 cr of cables in transit to be booked in Q3, CALL p.6); cable margin 11-12% (Q2 11.0%); conductor volumes to bottom out next quarter, with the second half stronger: "we expect the second half from conductors volume to be stronger than the first half" (Kushal Desai, CALL p.23); oil growth 5-7% (revenue +35.6% but volume -20.0%); domestic capex about Rs 1,500 cr over 12-15 months. Misses or cuts in the last 4 quarters: cannot be counted, the pack holds no earlier guidance record (setup quarter); the Q1 FY27 summary (pack s.4) lists no numeric target to test.
- **Timing, not only demand?** Management: "we had approximately INR800 crores of conductors and cables, which are in transit and have been sold to customers on a DDP basis" (Kushal Desai, CALL p.2), to be recognised in Q3. The deck gives a second reason for the volume fall: "sales clearances and lower demand due to increased metal prices and freights rates" (PPT p.3). The transit goods explain the export and US lines (US revenue -29.7% YoY, PPT p.2); they do not by themselves explain a conductor volume that is down two quarters.
- **Oil is the margin story:** H1 oil EBITDA Rs 628 cr is 39.2% (d, 628 / 1,602) of H1 EBITDA (PPT p.6); conductors plus cables are 961 cr, 60.0% (d). Conductor division margin fell to 7.3% from 8.0% (py) and 8.5% (pq) (PPT p.3). Management on oil: "There is a some amount of gain that has happened in Q2." (CALL p.17) and the Neg summary says the current margin is not a stable new normal.
- **One-offs and lines below EBITDA (deck figures, PPT p.7):** other income Rs 61 cr vs 27 (py) and 34 (pq), 10.2% of PBT (d); open-period forex adjustment Rs 26 cr in H1 (PPT p.6); depreciation 47 vs 40; finance cost 138 vs 108 (+28.1%) despite the QIP; tax 150 on PBT 597 = 25.1% (d) vs 89 on 341 = 26.1% (d). Deck figures are used over the screener lines (screener other income py 23 vs deck 27: gap small, flag dropped).
- **Profit vs cash:** H1 PAT 915 vs operating cash flow -863: gap 1,778 cr (d). Receivables -447, inventories -901, payables -771 (PPT p.10). CFO on payables: "So we have deployed the QIP money working capital. So we have resorted to cash purchases of raw materials" (Ramesh Iyer, CFO, CALL p.11); an analyst (Umesh Raut) put payable days at about 109 in Mar-26 and about 81 now (analyst's figures, not management's). Management says debtors and inventory days are controlled: "we've been keeping an extremely strong control on both debtors as well as inventory" (Kushal Desai, CALL p.9), and that inventory value rose with metal prices (aluminium up 35-40%, copper up 50%, base oils up 100%, same answer).
- **Net debt direction:** company's later dated figure used (PPT p.9, 30-Sep-26): borrowings 888 (d) less cash 1,171, bank balances 100 and current investments 275 (= 1,546) gives net cash Rs 658 cr (d), excluding leases of Rs 125 cr. At 31-Mar-26 the same deck lines give net debt Rs 65 cr (d, 841 - 776). The Rs 2,472 cr net QIP proceeds (PPT p.10) are inside the Sep figure: without them it would be net debt of Rs 1,814 cr (d, 658 - 2,472), so the underlying direction in H1 was towards more debt. The pack's FY-end figure is 87.4 cr (DB, 31-Mar-26, includes leases). Supplier acceptances were "around INR3,500 crores" at Sep-26 (Ramesh Iyer, CALL p.11, answering an analyst); the pack does not show where they sit in the balance sheet, so the net cash above is not adjusted for them.
- **Equity raise:** Rs 2,500 cr QIP; equity share capital 40 to 42 cr (PPT p.9); rating raised one notch from AA negative to AA (Pos summary).

### Return since the last rebalance
Infra window 16-Sep-2026 to 03-Dec-2026: -8.2%, which is -14.9 pp vs the benchmark; contribution -0.78 pp (pack s.3, `returns_SCTR_0005.csv`). Split of the -14.9 pp: sub-sector -22.0 pp vs the benchmark, stock-specific +7.1 pp vs the sub-sector (d, -22.0 + 7.1 = -14.9); the benchmark itself returned +6.7% (d, -8.2 + 14.9). Stock-specific cause: dated candidates only. Results day 29-Oct-2026, share price +2.6% on the print (news theme, pack s.8); PL Capital raised its target to Rs 16,674 from Rs 14,720 on 30-Oct-2026 (pack s.6). The pack gives no way to size these against the +7.1 pp, so the cause is partly found, not quantified. Workbook price moves to 02-Dec-2026: 1m -10.7%, 3m -19.5%, 1y +52.9%, 27.3% below the 52-week high. The sub-sector part is not explained here.

### The story
1. **Investment hypothesis.** Management: "the business trends remain strong" and conductor volumes in the second half "to be stronger than the first half" (Kushal Desai, CALL p.23). Street: PL Capital, 30-Oct-2026, Accumulate, target Rs 16,674 (previous 14,720), price Rs 15,846 then; sum-of-the-parts at 43x conductors, 43x cables, 18x specialty oil, assuming premiumisation and order execution continue (pack s.6). Nuvama Institutional Equities had Hold, target Rs 15,800, in a Q1 FY27 report (date not in the pack). The target is 19.1% (d, 16,674 / 14,001 - 1) above the 02-Dec-2026 close of Rs 14,001. What has to be true: (a) conductor volume turns up in Q3 and Q4 as clearances and in-transit goods are recognised; (b) premium mix recovers from 39.4%; (c) cable growth about 25% with margin 10-12% holds, helped by the data-centre orders; (d) the oil margin gives back only part of its gain; (e) the inventory and receivable build converts back to cash.
2. **Catalysts.** About Rs 800 cr of DDP conductor and cable goods and more than Rs 440 cr of cables recognised in Q3 FY27 (CALL p.2, p.6), visible in the Q3 FY27 results, regulatory deadline 14-Feb-2027; Google-linked US data-centre order above Rs 500 cr to be executed by around March 2027 (guidance_google_related_us_data_centre_order); conductor volumes stronger in H2 FY27; domestic capex about Rs 1,500 cr over 12-15 months from the Q2 call; board enabling resolution of 29-Oct-2026 for up to USD 100 mn in PSPL (Singapore, not committed); 70% stake in Hebei Jinghuan Cable for about CNY 24.85 mn (USD 3.73 mn), news 30-Oct and 04-Nov-2026 (pack s.8).
3. **Risks, ranked.** (1) Volume: conductor -9.2% YoY, H1 -8.0% (PPT p.3); shows in Q3 FY27 MT vs 57,137. (2) Cash conversion: H1 CFO -863 vs +169; inventories +21.7% (d). (3) Oil margin fade: oil EBITDA per KL 23,262 vs 6,517 a year ago, oil 38.0% (d) of Q2 EBITDA; management says not a new normal. (4) Premium mix 39.4% vs 45.3% a year ago. (5) Input cost and freight inflation (Neg summary), with some customers unable to carry the metal prices (Kushal Desai, CALL p.9). (6) US and export lines: US revenue -29.7% YoY, cable US revenue -53.8% (PPT p.2, p.5). (7) TBCB delay penalties and a 36-month execution window (Neg summary).
4. **QS vs our marks.** QS 7.5 at 01-Dec-2026, previous 8.0 (07-Sep-2026): MGS 8 (8), RSS 7 (6), BOS 7 (7), BRS 6 (8), NPS 8 (9), NNS 9 (10) (pack s.5). Agree: QS carries a broker risk on cash conversion (forecast FY27E free cash flow negative at Rs 8,553 mn) and on margins not being normal, in line with our R on operating cash flow and A on margin; the RSS rise from 6 to 7 notes the underlying volume softness (~8% H1). Disagree: QS is firm on management narrative and the order book and does not weigh the conductor volume fall or the premium mix drop as heavily as the R on volume does; the QS fall is led by the broker-risk dimension (8 to 6), the news dimensions are near their top.
5. **Bear case the marks do not capture.** The group margin and profit rest on an oil spread management calls non-recurring, while the broker target values oil at 18x; conductor volume is down in a quarter when order awards and clearances are delayed, and management itself cites "lower demand due to increased metal prices"; it is not clear from the pack whether the 57,137 MT row is dispatch or recognised-sale volume (management says dispatch and sales data "looks very different", CALL p.23). The street target assumes premiumisation while premium mix fell. The tax department "investigation visit" of 26-Nov-2026 (news; company says no impact on financials or operations) is the only governance item; it is not a rule trigger. Material in none of the sources: why the share fell 19.5% in 3 months after a results beat (no cause found beyond the sub-sector part of the return split); and promoter holding fell 2.34 pp to 55.42% between 31-Aug and 20-Nov-2026, which fits the QIP dilution (share capital 40 to 42 cr) but the pack does not confirm it.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: EV/EBITDA on trailing twelve months; cross-checks: P/E on 5-year average EPS and ex-metal volume growth (not computed; needs input). Not used: P/E LTM alone and EV per tonne. The profile asks the manager to confirm one group multiple or a split by division, because oil is a large part of EBITDA at a different margin.
Numbers (pack section C): market cap Rs 58,629 cr (02-Dec-2026); net debt Rs 87.4 cr at 31-Mar-2026 (FY-end, DB); TTM EBITDA Rs 2,427 cr (Dec-2025 to Sep-2026, screener operating profit: 452 + 496 + 758 + 721); EV Rs 58,717 cr; **EV/EBITDA TTM 24.19x**. With the deck's later net cash of Rs 658 cr (30-Sep-26) EV is Rs 57,971 cr (d, 58,629.3 - 658) and the multiple 23.9x (d, 57,971 / 2,427). The screener EBITDA is a different perimeter from the deck's post-forex EBITDA (Q2 721 vs 787; Q1 758 vs 814), so the multiple would be lower on deck figures; not recomputed as a settled figure. P/E (LTM) 42.6x; P/E on 5-year average EPS 77.69x (LTM EPS is 1.935x the FY22-26 average of 180.21); forward P/E 1y / 2y 33.8x / 34.1x; P/B 10.87x; dividend yield 0.38% (screener, 09-Dec-2026). Broker sum-of-parts: 43x / 43x / 18x for conductors / cables / oil, and a P/E of 38.1x on FY27E (pack s.5, PL Capital).
What the numbers ask: the last two quarters are 60.9% (d, 1,479 / 2,427) of TTM EBITDA and carry the record oil margin; what multiple does the price put on EBITDA if oil returns to a year-ago per-KL level (6,517 vs 23,262 in Q2) and volume recovers only partly? Is the market paying for the Rs 12,025 cr order book converting at a margin near the 11.4% of Q2, or at the 8.7% of a year ago? Estimates in the workbook: FY1 revenue growth 27.059 and FY1 / FY2 EPS growth 18.826 / 17.576 (as printed). Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 55.42% (-2.34 pp), MF 20.98% (-0.39 pp), FII 12.55% (+1.80 pp); pledge n/a. Street: 8 recommendations, buy ratio 0.75 (0.625 three months ago).

### Data gaps
- `code_pledged_pct`: not_found (blank = none reported by the workbook).
- `capacity_capex`: B status not_disclosed ("no Q2 capacity or utilisation figure"). The transcript does carry utilisation: cable "overall capacity utilization is in excess of 90% -plus" (Kushal Desai, CALL p.15) and "Conductor business utilization, it should be about 80%." (CALL p.16); the Q1 FY27 summary gave about 80-90% (pack s.4). The row looks incomplete; I left it and marked n/d (no prior value to grade against). No capacity-added-on-schedule figure found.
- `working_capital_days`: not_disclosed; days not printed by the company. Payable days (109 to 81) are an analyst's figures in a question (CALL p.11). Amounts used instead (PPT p.9).
- `sales_volume`: py / pq "not disclosed" in B and cable volume not printed; the mark rests on `conductor_volume` (py and pq filled).
- `order_book`, `new_orders_q2`, `premium_mix_conductor` (pq): "not disclosed" in B; trend taken from the deck's printed growth lines (PPT p.3) and the Q1 FY27 summary (pack s.4, no page).
- Profile `break_signals` first line says payables "partly offset" the inventory and receivable build; deck p.10 shows payables movement -771 (an outflow). Wording only; no profile number changed.
- Full-year FY27 revenue or EBITDA guidance: not given. No earlier-quarter guidance record in the pack, so misses in the last 4 quarters cannot be counted. No thesis register or previous card (setup quarter).
- Valuation inputs still open (profile `needs_input`): ex-metal volume growth not computed; oil-division margin mix awaits the manager; net debt in code is FY-end (31-Mar-26), the deck gives 30-Sep-26.
- Nuvama Q1 FY27 broker note: date not in the pack. No manager comments (`company_comment`: none). `web_facts`: none.

## Lens: infra
**Role:** held (start weight 9.5%). **Sub-sector:** cables_wires (review group cables_wires).
**Theme fit:** passes the sub-sector inclusion test: APARINDS is a seed `include` member of cables_wires in `config/sectors/infra.yaml` (no written inclusion_test questions exist for this sub-sector in config); conductors and cables are 75.6% (d, (3,753 + 1,875) / 7,447) of Q2 FY27 division revenue, oil 24.4% (PPT p.3-p.5; division revenues not eliminated for inter-segment). Note: in H1 EBITDA terms conductors and cables are 60.0% (d) and oil 39.2% (d) (PPT p.6).
**Rule result:** HOLD-REVIEW because one core KPI is R (C&W volume growth `sales_volume`: down YoY two quarters running, -9.2% in Q2 and about -6.7% (d) in Q1). No hard check fails; the other core KPIs are A (mix, EBITDA margin) or n/d (capacity and capex, working capital days), so the "two core KPIs R" EXIT line does not fire; guidance on volumes is not yet cut. **Call: HOLD-REVIEW**
**Why:** Value, profit, order book (+18.0% QoQ (d)) and cable lines are strong, but the core volume KPI is R for a second quarter and H1 operating cash flow is -863 cr, so the manager should look before the Q3 print tests the "bottom out and recover" guidance.
**Main worry:** the profit jump rests on a record oil margin that management says is not a new normal while conductor volume falls and cash conversion is negative.
**Next-quarter triggers (1-3, from break_signals):**
1. Conductor volume (`sales_volume` / `conductor_volume`, shared yes): Q3 FY27 volume below 57,137 MT (no sequential improvement) or still down YoY -> REVIEW; if it is down YoY a third quarter AND the "second half stronger" volume guidance is cut or withdrawn -> EXIT (rule line). Q3 FY27 results, regulatory deadline 14-Feb-2027.
2. DDP catch-up (`export_mix`, shared yes; also `mix_institutional_b2c_export`): export mix at or below Q2's 27.6% in Q3 FY27 despite about Rs 800 cr of DDP goods and more than Rs 440 cr of cables due to be booked -> REVIEW (the timing explanation fails). Q3 FY27 results, regulatory deadline 14-Feb-2027.
3. Cash conversion (`cfo_h1`, shared no): FY27 operating cash flow still negative, or inventories above Rs 5,055 cr (30-Sep-26) at the year-end balance sheet -> REVIEW. FY27 results, regulatory deadline 30-May-2027.
**Thesis:** status proposed (setup quarter). Drivers: (1) conductor volume recovers in H2 (`conductor_volume`, `sales_volume`); (2) the Rs 12,025 cr order book converts to revenue (`order_book`, `new_orders_q2`); (3) cable growth about 25% at a 10-12% margin with the Rs 3,012 cr cable book (`cable_pending_orders`, `cable_ebitda_margin`); (4) working capital turns back to cash (`cfo_h1`). Kill criteria: conductor volume down YoY a third quarter with the H2-recovery guidance cut or withdrawn; EBITDA margin back to about the year-ago 8.7% (`ebitda_margin`) without volume making up; FY27 operating cash flow still negative with receivables rising. Proposed new thesis: none needed, the thesis is not broken.

### KEI (`cycles/2026Q4/cards/KEI.md`, `KEI.json`)

Checker verdict: **pass** (0 issues; `checks/KEI.json`).

# KEI Industries Ltd (KEI): infra HOLD | ai_dc HOLD-REVIEW (rule: EXIT, DC tier low and no dated DC order found)

**Thesis (one line):** A wire and cable converter (96.35% of Q2 FY27 revenue, deck p.4) growing faster than its own guidance on dealer-led domestic demand and EHV cables, funding the Sanand ramp from internal cash; the case rests on margin returning to the 11% to 12% band as Sanand fills (proposed, setup quarter).
**Quarter in one line:** Numbers up, guidance kept, margin soft: revenue Rs 3,777 Cr, +38.5% YoY (py 2,727, Q2 FY26; deck p.9), but EBITDA margin 10.62% vs 11.43% a year ago and 13.04% last quarter (deck p.9); no guidance was cut or raised.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 (cut-off 1) | 1 (1 = not on list) | 1 (1 = not under ASM) | 1 (1 = not under GSM) | 1 | none reported (blank) | 1 | 1 |

Values vs cut-off (pack s.1): % of days Rs 10 lakh < 25% of the day's traded value 96.6102 (>= 90); Rs 10 lakh as % of average daily traded value 0.0413 (< 20); as % of the least-traded day 0.1522 (< 50); liquidity overall 1 (1); promoter pledge n/a (< 39.4469); total pledged n/a (< 17.1442); MF holding 22.9952% (>= 2.5); default probability (SDP) 0.0322 (< 0.2); PSU check 1 (not PSU). All hard checks pass; no dedicated review. Fail comment is blank. Soft flags only (not hard checks, context): change_3m got -0.2951 vs cut-off -0.17797; change_6m got -0.2781 vs -0.21094; 52wk_dist got -0.3609 vs -0.3603; momentum_score got 0.5017 vs 0.70165 (pack s.1). Average traded value Rs 241.9 cr/day (pack s.1).

### KPI marks (cables_wires / cables; against the company's own guidance and trend)
Marks use the company's own guidance and trend (py, pq, pye from section B). Differences and percent changes marked (d) are plain ratios or differences of the cited numbers. No peer comparison. Core KPIs (pack s.10) first, then the profile KPIs, balance sheet, profit (low weight). Zero R marks.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py, from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| C&W volume growth (sales_volume) | yes | n/d | not disclosed | No number printed; only value growth (domestic W&C +45.76%, deck p.4). Forward guide: volume growth 18% to 20% "if copper stable" is a forward statement, not a quarter figure; no py / pq. No basis | B row sales_volume, Q2 FY27, not_disclosed; deck p.4 |
| Mix (mix_institutional_b2c_export) | yes | n/d | not disclosed | No institutional vs B2C or export share row. Context only (d): export W&C 455 / revenue 3,777 = 12.0% vs py 425 / 2,727 = 15.6%; dealer share is a different split (see dealer_share). No basis for a graded mark on the row | B row mix_institutional_b2c_export, not_disclosed; deck p.4, p.9 |
| EBITDA margin (ebitda_margin) | yes | A | 10.62% (EBITDA Rs 401 Cr) | Guided about 11% for FY27, band 11% to 12% intact over FY27 and FY28 (guidance_ebitda_margin). py 11.43% (Q2 FY26), -0.81 pp (d); pq 13.04% (Q1 FY27), -2.42 pp (d). H1 FY27 11.73% vs 11.46% (H1 FY26). Below the guided level in the quarter, above it for the half, guidance kept: mixed | B row ebitda_margin, Q2 FY27, ppt_Oct_2026.txt p.9, 2026-10-21 |
| Capacity and capex (capacity_capex) | yes | A | Sanand capex Rs 402 Cr in H1 FY27 (not a Q2 figure: definition_changed) | Guidance: Phase 2 EHV and HT commercial production by end-Mar-27, about Rs 200 Cr more in H2, about Rs 600 Cr a year. No py / pq. H1 FY27 utilisation 77% cable, 64% house wire, 91% SS wire, 43% communication cable; management: Sanand "is taking time to ramp up" (paraphrase; call p.3). Spend on plan, ramp back-ended | B row capacity_capex, H1 FY27, OverallSummary_KEI_Q2FY27 (no page), 2026-10-29; Main_KEI_Q2FY27 p.3 |
| Working capital (working_capital_days) | yes | n/d | not disclosed | No days printed in the deck or call. Guide: inventory to return to about 90 days of COGS by Mar-27 (Plan_KEI bullet 8), against Neg_KEI: holding days stay elevated through Mar-27 (both shown, not resolved). No py / pq / pye; no basis | B row working_capital_days, not_disclosed; Plan_KEI, Neg_KEI 2026-10-29 |
| DC orders / EHV cable demand (dc_ehv_cable_demand; ai_dc) | yes | A | EHV sale Rs 217 Cr (5.7% of revenue (d) 217 / 3,777) | py 172 (Q2 FY26), +26.2% (deck p.4); H1 403 vs 298 (d +35.2%; deck p.5, concall summary). pq not disclosed. No named DC order value anywhere | B row dc_ehv_cable_demand, Q2 FY27, deck p.4, 2026-10-21 |
| Revenue (revenue) | no | G | Rs 3,777 Cr | py 2,727, +38.5%; pq 3,185 (Q1 FY27), +18.6% (d 3,777 / 3,185). Guide: more than 25% for FY27; H1 FY27 6,962 vs 5,317 (+30.9%, B revenue_h1) | B rows revenue, revenue_h1, deck p.9 |
| W&C sale incl. export (wc_sale) | no | G | Rs 3,639 Cr | py 2,609 (Q2 FY26), +39.5% (d 3,639 / 2,609); pq 3,092 (Q1 FY27), +17.7% (d) | B row wc_sale, deck p.4 |
| W&C share of revenue (wc_share_revenue) | no | G | 96.35% | py 95.68% (Q2 FY26), +0.67 pp (d); pq not disclosed. Descriptive line, low weight | B row, deck p.4 |
| Dealer and distributor share (dealer_share) | no | G | 58.79% of W&C sale | Guide: 55% to 60%, no plan to cut retail mix (inside the range); py 54.12%, +4.67 pp (d) | B row, deck p.4; Plan_KEI bullet 10 |
| Active dealers (active_dealers) | no | G | 2,146 at 30-Sep-26 | No py / pq. Plan summary (pack s.4) describes the dealer network as around 2,100 (paraphrase, not a verbatim quote); 2,146 is just above it | B row, deck p.4 |
| Export W&C (export_wc_q2) | no | A | Rs 455 Cr | py 425, +7.3% (d 455 / 425 -1); pq 308, +47.7% (d). Guide: exports to grow "substantially" (no number). H1 export W&C Rs 763 Cr vs Rs 757 Cr (H1 FY26), +0.9% (d 763 / 757 -1; deck p.5) | B row, deck p.4, p.5 |
| Pending orders (pending_orders) | no | G | Rs 5,185 Cr (Oct-26) | No py / pq in B. Trend from the Q1 pending-order figure Rs 4,292 Cr (manager comment 2026-09-16, pack s.9), +20.8% (d 5,185 / 4,292); definitions may differ | B row, deck p.8; pack s.9 |
| Export order book (export_order_book) | no | G | Rs 991 Cr (about half US) | No py / pq in B. Q1 pending exports Rs 822 Cr (manager comment 2026-09-16), +20.6% (d 991 / 822) | B row, Plan_KEI 2026-10-29; pack s.9 |
| Sanand capex H1 (sanand_capex_h1) | no | G | Rs 402 Cr | Guide about Rs 200 Cr in H2: 402 + 200 = 602 (d), in line with about Rs 600 Cr a year. No py | B row, OverallSummary_KEI 2026-10-29 |
| Sanand monthly billing (sanand_billing) | no | G | about Rs 200 Cr per month (Oct-26) | Guide Rs 150 to 200 Cr per month this quarter (top of range); Rs 250 to 300 Cr per month in Q3 FY27 still to be shown | B row, Plan_KEI bullet 14 |
| Metal capacity (metal_capacity) | no | n/d | 183,000 MTPA | No guidance, py, pq or pye; no basis | B row, Plan_KEI bullet 4 |
| EBITDA (ebitda_q2) | no | A | Rs 401 Cr | py 312, +28.5% (d); pq 415, -3.4% (d): up YoY, down QoQ | B row, deck p.9 |
| EBITDA margin H1 (ebitda_margin_h1) | no | G | 11.73% | py 11.46%, +0.27 pp (d); guide about 11% for FY27 | B row, deck p.3, p.9 |
| Net debt / (cash) (net_debt_cash) | no | A | net cash Rs 413 Cr, 30-Sep-26 | pye net cash Rs 1,327 Cr (31-Mar-2026, deck p.8): net cash down Rs 914 Cr (d); still net cash, "debt-free" (paraphrase, call) | B row, deck p.8 |
| Gross debt (gross_debt) | no | A | Rs 285 Cr (TL+WC 85, channel finance 200) | pye 186 (31-Mar-2026), +99 (d) | B row, deck p.8 |
| Cash and bank (cash_bank) | no | A | Rs 698 Cr (incl. unutilised QIP Rs 168.91 Cr) | pye 1,513 (31-Mar-2026), -815 (d) | B row, deck p.8 |
| Total debt / (cash) incl. acceptances (total_debt_cash) | no | A | Rs 314 Cr (acceptances 727) | pye (592) (31-Mar-2026): from net cash to net debt on this broader measure, +906 (d) | B row, deck p.8 |
| Promoter holding (promoter_holding) | no | G | 35.00% (30-Sep-26) | No py in B; workbook shareholding 2026-11-20 vs 2026-08-31: promoter 35.00% (0.00 pp), pledge n/a (pack s.1) | B row, deck p.12; pack s.1 |
| PAT (pat_q2), low weight | no | A | Rs 262 Cr | py 204, +28.4% (d); pq 274, -4.4% (d) | B row, deck p.9 |
| PAT margin (pat_margin_q2), low weight | no | A | 6.95% | py 7.46%, -0.51 pp (d); pq 8.61%, -1.66 pp (d); one quarter lower, so not R | B row, deck p.9 |
| Finance cost H1 (finance_cost_h1), low weight | no | A | Rs 34.92 Cr | py 28.66 (H1 FY26), +21.8% (d); management expects lower interest cost (Plan_KEI bullet 12): moving the other way | B row, deck p.8 |

### Guidance and earnings quality
- **Guidance kept.** Management: "we are hopeful to grow in the current year by more than 25% and in next 3 to 4 years by 20% CAGR" (Main_KEI_Q2FY27, p.3, call 2026-10-29; speaker not identified). EBITDA margin guided about 11% for FY27 within an 11% to 12% band (Plan_KEI bullet 6). H1 growth 30.9% (deck p.3) is ahead of the more-than-25% guide. Misses or cuts in the last four quarters: none found in the pack (only the Q1 FY27 summary, pack s.4, and the manager comment of 2026-09-16, which says the forward band was raised to 11% to 12% from sub-11% at Q1).
- **One-offs and other income.** Consolidated other income Rs 25 Cr vs py Rs 42 Cr and pq Rs 20 Cr (code_other_income, screener.in, pack s.2). The deck EBITDA (Rs 401 Cr, p.9) is used, not screener Operating Profit (Rs 377 Cr); the 24 Cr gap (d) is about the other income line, so the deck figure is kept without further work. Depreciation Rs 31 Cr vs py Rs 20 Cr, +55% (d) as Sanand is capitalised (code_depreciation). Interest Rs 17 Cr vs py Rs 14 Cr. EPC loss: Nuvama reports -Rs 89 mn in the quarter vs a Rs 41 mn estimate (broker, 2026-10-21); management expects EBIT losses of Rs 5 to 7 Cr for one to two more quarters.
- **Profit vs cash.** FY26 net income Rs 918 cr vs operating cash flow Rs 840 cr and free cash flow -Rs 414 cr; FY25 operating cash flow -Rs 32 cr, free cash flow -Rs 730 cr (workbook, pack s.1). H1 FY27 cash flow is not in the pack.
- **Net debt direction.** Company dated figure used: net cash Rs 413 Cr at 30-Sep-26 vs Rs 1,327 Cr at 31-Mar-26 (deck p.8). The pack valuation block uses the older DB FY-end net cash Rs 1,279.1 cr (2026-03-31); the gap to the deck figure at the same date is small, flag dropped, deck used.
- **Working capital.** Inventory rose with the Sanand stock-up and copper valuation effects (call summary, pack s.4); Nuvama puts working capital at 108 days, +16 days (broker, 2026-10-21, via QS BRS). Two management statements on inventory differ (Plan: about 90 days of COGS by Mar-27; Neg: elevated through Mar-27); both shown.

### Return since the last rebalance
- infra lens: -16.7% (2026-09-16 to 2026-12-03); vs benchmark -23.4 pp; contribution -1.0 pp; split: sub-sector -20.8 pp, stock-specific -2.6 pp (pack s.3).
- ai_dc lens: -17.8% (2026-09-17 to 2026-12-03); vs benchmark -24.0 pp; contribution -1.45 pp; split: sub-sector -14.3 pp, stock-specific -9.7 pp (pack s.3).
- Dated cause of the stock-specific part: results reaction on 2026-10-22, when the stock fell 10% to 11.5% to a nine-month low on margins below expectations (news 2026-10-22, pack s.5 NNS, s.8); Motilal Oswal cut its target to Rs 5,180 on 2026-10-22 (pack s.6). The two lenses have different windows and splits; the weak link between the two is not stretched.

### The story
1. **Investment hypothesis.** Management: more than 25% growth this year, 20% CAGR over 3 to 4 years, margin toward 11% to 12% as Sanand fills (Main_KEI p.3; Plan_KEI bullets 5, 6). Street, all Buy after Q2: Nuvama TP 5,580 (2026-10-21), PL Capital TP 5,961 (2026-10-22), Motilal Oswal TP 5,180 (2026-10-22); the Q2 report lists previous TP 5,670 while the Q1 list shows 6,630 (both shown, not resolved). Workbook street count: 23 recommendations, buy ratio 0.826 (3 months ago 0.458). What has to be true: Sanand Phase 2 starts by end-Mar-27; billing reaches Rs 250 to 300 Cr a month in Q3 FY27; EBITDA margin reaches 11% or more; inventory comes down to about 90 days of COGS.
2. **Catalysts.** Q3 FY27 results (by 14-Feb-2027, regulatory deadline; billing against the Rs 250 to 300 Cr a month guide); Sanand Phase 2 commercial production by 31-Mar-2027 (company guide); Q4 FY27 results (by 30-May-2027, regulatory deadline; inventory days); export order book of Rs 991 Cr converting within 3 to 4 months (call).
3. **Risks, ranked.** (1) Margin: 10.62% in Q2 vs guided about 11%, with brokers flagging C&W margin of 11.3% against a 12.0% estimate (Nuvama). Number to watch: Q3 EBITDA margin. (2) Sanand ramp: utilisation 77% cable and 43% communication cable in H1 (call p.3). Number: monthly billing. (3) Working capital and cash: net cash down Rs 914 Cr in six months (d); inventory. Number: inventory days, net cash. (4) New competition: UltraTech began commercial production at a Gujarat wires and cables plant on 2026-09-01 (manager comment 2026-09-16) and news of 2026-10-22 names UltraTech's brand as a retail competitor; Jefferies cut its target on 2026-09-11 on competition concerns (QS NNS). Number: dealer share, margin. (5) Exports: H1 export W&C Rs 763 Cr vs Rs 757 Cr, +0.9% (d; deck p.5); for reference the concall summary (pack s.4) gives total exports incl. EPC and SS wire as Rs 834 Cr vs Rs 846 Cr, a different basis; about half of the Rs 991 Cr order book is from the US.
4. **QS vs our marks.** QS 7.2 (previous 7.5, 2026-09-07): MGS 8 (8), RSS 8 (8), BOS 8 (9), BRS 7 (7), NPS 7 (8), NNS 5 (5). Agree: QS and the marks both read a strong top line with a soft margin; no R mark and a lower QS. Slight disagreement: QS broker-opinion fell by one point on the TP cut while our margin mark is A, not R, because guidance is kept.
5. **Bear case not in the marks.** (a) Full-year operating margin sat at 9.3% to 9.7% every year FY22 to FY26 (workbook, pack s.1) while guidance is 11% to 12%; one quarter at 12.43% (Q1 FY27, call summary) is the exception. (b) Free cash flow was negative in FY25 and FY26 (workbook). (c) The manager's comment of 2026-09-16 set the add condition as a full quarter of operating margin above 11% and free cash flow turning positive; Q2 EBITDA margin is 10.62% (deck p.9) and H1 cash flow is not in the pack. (d) Material and in no source: why Q2 margin fell 2.4 pp in one quarter beyond the stated competition and EPC points; the concall summary (pack s.4) describes the half-year margin as a better reflection of the business (paraphrase of the summary, not a transcript quote).

### What the price assumes (context, not marks)
**Valuation method: proposed (awaiting manager approval).** Primary EV/EBITDA (TTM); cross-checks P/E on 5-year average EPS and ex-metal volume growth (the volume-growth input is not computed; see Data gaps). Not used: P/E LTM alone, EV per tonne.
- Pack section C (price date 2026-12-02): market cap Rs 36,058.4 cr; EBITDA TTM Rs 1,475.0 cr (screener Operating Profit, Dec 2025 to Sep 2026); EV Rs 34,779.3 cr on FY-end net cash; **EV/EBITDA 23.58x**. With the company's later net cash of Rs 413 Cr (deck p.8, 30-Sep-26): EV (d) 36,058.4 - 413 = 35,645.4; EV/EBITDA (d) 35,645.4 / 1,475.0 = 24.17x.
- P/E LTM 34.15x; P/E on the 5-year average EPS 57.22x (mean EPS FY22-26 65.8873); LTM EPS is 1.675x the 5-year average (ltm_vs_5y_avg_eps); P/B 5.41x; dividend yield 0.12%; forward P/E 1-year / 2-year 31.3x / 27.4x (workbook). Estimates: FY1 revenue growth 24.45%, FY1 / FY2 EPS growth 9.18% / 24.78%.
- Questions the numbers raise: at about 24x EBITDA, does the price need the margin to move to the 11% to 12% band and revenue to grow about 20% a year for several years? The estimates show FY1 EPS growth of only 9.18% against revenue growth of 24.45%; how much of the margin recovery is in that? Close Rs 3,770, -29.5% over 3 months, -36.1% from the 52-week high (workbook).
- Shareholding (2026-11-20 vs 2026-08-31): promoter 35.00% (0.00 pp), MF 23.00% (+0.48 pp), FII 26.14% (-1.18 pp), pledge n/a. Street: 23 recommendations, buy ratio 0.826 (3 months ago 0.458).

### Data gaps
- sales_volume, mix_institutional_b2c_export and working_capital_days: status not_disclosed; no volume growth, no mix split, no days printed; marked n/d. Deck p.10 balance-sheet labels are scrambled in extraction (profile note), so inventory and receivable days could not be derived.
- code_pledged_pct: not_found (no pledge reported); pledge rows in the workbook read n/a.
- No py / pq in B for gross debt, cash, net debt (pye only), pending orders, export order book, active dealers, promoter holding, Sanand billing, metal capacity; two order-book marks lean on the Q1 figures in the manager comment (definitions may differ).
- No consolidated P&L or balance sheet in the deck (deck p.11 is headed Consolidated but carries standalone figures). Screener rows are consolidated; deck rows are standalone; deck used where both exist.
- ex_metal_volume_growth (valuation cross-check) is not computed; Sanand EHV revenue and EBITDA contribution not in the pack (capex only); FY27 H1 cash flow not in the pack.
- No named DC order or DC revenue in any source; no DC passage in the deck (ppt_Oct_2026.txt searched).
- Motilal Oswal previous target: Rs 5,670 (Q2 report) vs Rs 6,630 (Q1 list); not resolved.
- B rows are unchanged; none overwritten. `capacity_capex` row is `definition_changed` (H1 not Q2 figure), marked with that stated.

## Lens: infra
**Role:** held (start weight 5.99%). **Sub-sector:** cables_wires (review group cables_wires).
**Theme fit:** Passes the sub-sector inclusion test: wires and cables are 96.35% of Q2 FY27 revenue (deck p.4, ppt_Oct_2026.txt, 2026-10-21); KEI is on the sub-sector include list and held list (config/sectors/infra.yaml).
**Rule result:** HOLD because no core KPI is R (EBITDA margin A, capacity and capex A; volume, mix and working capital n/d), all hard checks pass, theme fit holds and no governance event is in the pack. **Call: HOLD**
**Why:** Growth above guidance (H1 +30.9%), guidance kept, no R marks, net cash. **Main worry:** EBITDA margin 10.62% against the guided about 11% with a new competitor and a Sanand ramp that is slower than hoped.
**Next-quarter triggers:**
1. EBITDA margin (ebitda_margin, shared yes): Q3 FY27 below about 11% (the guided level; Q2 was 10.62%) -> REVIEW; date 14-Feb-2027 (regulatory deadline, Q3 FY27 results).
2. Sanand Phase 2 EHV and HT commercial production (capacity_capex, shared yes): not started by 31-Mar-2027, or Q3 monthly billing (sanand_billing, shared no) below the Rs 250 to 300 Cr a month guide -> REVIEW; dates 14-Feb-2027 (billing, Q3 results) and 31-Mar-2027 (production start, company guide).
3. Inventory (working_capital_days, shared yes): balance-sheet inventory not back to about 90 days of COGS by Mar-27, or the FY27 growth guide (more than 25%) cut -> REVIEW; date 30-May-2027 (regulatory deadline, Q4 / FY27 results). EXIT if two core KPIs turn R at the same print.
**Thesis:** proposed (first cycle). Drivers: (1) domestic and dealer-led revenue growth above 25% (revenue, wc_sale, dealer_share); (2) EBITDA margin moving to 11% to 12% (ebitda_margin); (3) Sanand Phase 2 on time with billing at Rs 250 to 300 Cr a month (capacity_capex, sanand_billing); (4) inventory back to about 90 days of COGS (working_capital_days). Kill criteria: EBITDA margin below the guided about 11% in both Q3 and Q4 FY27; Sanand Phase 2 not producing commercially after the end-Mar-27 date; FY27 growth guide cut below 25%; net cash turning to net debt on the deck's own figure without a matching capacity gain.

### POLYCAB (`cycles/2026Q4/cards/POLYCAB.md`, `POLYCAB.json`)

Checker verdict: **fail** (2 issues; `checks/POLYCAB.json`).

# Polycab India Limited (POLYCAB): infra HOLD

**Thesis (one line):** Largest organised cables and wires maker (about 30-31% of the organised market, Motilal Oswal, 2026-11-19) whose volume growth, margin above its own 11-13% long-term band, FMEG turnaround and net-cash balance sheet carry the earnings; the watch points are copper-led revenue, a working-capital cycle helped by letters of credit, and the Asier Metals insolvency matter (proposed, setup quarter).
**Quarter in one line:** Numbers up, guidance kept: revenue Rs 98,989 mn, +52.8% YoY (d, vs py 64,772) and PAT Rs 9,900 mn, +42.9% YoY (d, vs py 6,930), but EBITDA margin 14.4% is below the year-ago 15.8% (deck p.15) and W&C volume growth was only mid- to high-single digit (concall summary); no guidance was cut, none was raised.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 (cut-off 1) | 1 (1 = not on list) | 1 (1 = not under ASM) | 1 (1 = not under GSM) | 1 | none reported (blank) | 1 | 1 |

Values vs cut-off (pack s.1): % of days Rs 10 lakh < 25% of the day's traded value 100 (>= 90); Rs 10 lakh as % of average daily traded value 0.0271 (< 20); as % of the least-traded day 0.0895 (< 50); liquidity overall 1 (1); promoter pledge n/a (< 39.4469); total pledged n/a (< 17.1442); MF holding 5.2062% (>= 2.5); default probability (SDP) 0.0165 (< 0.2); PSU check 1 (not PSU). All hard checks pass; no dedicated review. Fail comment is blank. Soft flag only (not a hard check, context): momentum_score got 0.6136 vs cut-off 0.70165 (bottom quintile; quant percentile 17.06, pack s.1). Average traded value Rs 369.3 cr/day (pack s.1).
Event to watch under liquidity: NSE is to exclude Polycab from the F&O segment effective 30-Dec-2026 after the NCLT admission (news, 2026-10-13, pack s.5 NNS). Not a failed check today; see trigger 3.

### KPI marks (cables_wires; against the company's own guidance and trend)
Marks use the company's own guidance and trend (py, pq, pye from section B). Percent changes and differences are (d), plain ratios or differences of the two cited numbers. No peer comparison. Core KPIs (pack s.10) first.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py, from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| C&W volume growth (sales_volume) | yes | n/d | not disclosed: no number printed | No guidance number, no py / pq / pye in B. Context only: concall summary says "volumes expanded in the mid- to high-single digits" (pack s.4 Positives, concall summary, 2026-10-19); Q1 summary said "low to mid-single digits" (pack s.4 Q1). Both are words, not a row, so no grade. Volume "should be evaluated over a 10- to 12-month horizon" (Plan summary, pack s.4) | B row sales_volume, Q2 FY27, not_disclosed, concall 2026-10-19 |
| Mix: exports share (mix_institutional_b2c_export) | yes | A | 5.0% exports share of revenue | py 6.5% (Q2 FY26), -1.5 pp (d); pq 3.3% (Q1 FY27), +1.7 pp (d). Exports revenue 4,931 mn vs 4,202 mn in Q2 FY26, +17.3% (d), and 2,671 mn in Q1, +84.6% (d); share fell YoY because total revenue grew 53%. Institutional vs B2C split not printed | B row, ppt_Oct_2026.txt p.17, 2026-10; deck p.17 (export revenue line) |
| EBITDA margin (ebitda_margin) | yes | A | 14.4% (EBITDA Rs 14,225 mn) | py 15.8% (Q2 FY26), -1.4 pp (d); pq 13.8% (Q1 FY27), +0.6 pp (d). H1 14.1% vs 15.2%. Guided band: W&C margin to normalise "within an 11% to 13% range" over the longer term, above it near term (that band is the W&C segment, not the consolidated margin). Two readings point different ways: against the guided band the margin is above it (G); on trend it is lower YoY two quarters running, Q1 FY27 13.8% vs 14.5% (d, 1,136/8,210 vs 858/5,906, pack s.2) and Q2 (R). EBITDA in rupees is +39% YoY (deck p.4). Mixed, so A | B row, ppt p.15, 2026-10; guidance_w_c_margin, concall 2026-10-19 |
| Capacity and capex (capacity_capex) | yes | A | Q2 capex Rs 2,924 mn | py 3,347 (Q2 FY26), -12.6% (d); pq 3,166 (Q1 FY27), -7.6% (d). Capacity added and utilisation not printed. EHV plant: "The EHV plant is now expected to be commissioned in FY28" (guidance_ehv_plant_commissioning); the earlier date is not in the pack, so a slip cannot be measured. Total FY27 capex not guided | B row, ppt p.17; guidance rows, concall 2026-10-19 |
| Working capital: debtor and inventory days (working_capital_days) | yes | A | receivable days 33 (closing) | pq 35 (Q1 FY27), pye 40 (FY26): improving. Inventory days 86 vs 83 (Q1 FY27) and 78 (FY26), +8 days vs year-end (d): rising. py not disclosed. Debtors better, inventory worse, so A | B row, ppt p.18, 2026-10; deck p.18 (inventory days) |

Other KPIs from the profile (not in the core list):

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py, from section B | Source |
|---|---|---|---|---|---|
| Revenue, quarter (revenue_quarter) | no | G | Rs 98,989 mn | py 64,772 (Q2 FY26), +52.8% (d); pq 82,097 (Q1 FY27), +20.6% (d). No revenue guidance ("will not guide"). Headline value, not copper-adjusted: volumes were mid- to high-single digit, so most of the growth is price, mix and non-W&C segments | B row, ppt p.15 |
| Revenue, H1 (revenue_h1) | no | G | Rs 181,086 mn | py 123,832 (H1 FY26), +46.2% (d); pq n/a (H1 line) | B row, ppt p.15 |
| EBITDA margin, H1 (ebitda_margin_h1) | no | A | 14.1% | py 15.2% (H1 FY26), -1.1 pp (d); same reading as the quarter | B row, ppt p.15 |
| W&C revenue growth (wc_revenue_growth) | no | A | +47% YoY | py, pq not disclosed. Guidance: W&C at 1.5x market growth, "roughly 12% to 13%" at 7.8% market growth (pack s.4 concall summary, 2026-10-19), judged over 10-12 months. Value growth is far above it, but volume growth (mid- to high-single digit, words only) is below 12-13%; so A | B row, ppt p.7; guidance_wires_and_cables_growth |
| FMEG revenue (fmeg_revenue) | no | G | Rs 9,931 mn, 10.0% of Q2 revenue (d, 9,931/98,989) | py, pq not in B. Trend source: deck p.9 "revenue more than doubling YoY"; Q1 FMEG was +71% YoY (pack s.4 Q1 summary). Guidance 1.5x-2x industry growth: industry growth not in pack, so trend only | B row, ppt p.9; deck p.9 |
| FMEG EBIT margin (fmeg_ebit_margin) | no | G | 10.1% (record) | py, pq not printed. Guidance: FMEG EBITDA margin aspiration 8%-10% by FY30; EBIT already 10.1%, and EBITDA is at least EBIT. Seventh consecutive profitable quarter (concall summary) | B row, ppt p.9 |
| Exports share (exports_share) | no | A | 5.0% | py 6.5%, pq 3.3%; same row as the mix line above | B row, ppt p.17 |
| Net cash (net_cash) | no | G | Rs 45,199 mn at 30-Sep-26 | py 29,416 (Q2 FY26), +53.7% (d); pq 39,900 (Q1 FY27), +13.3% (d). Definition includes investments of Rs 40,131 mn against cash of Rs 5,733 mn (deck p.16, p.19 note 10); acceptances are not counted as debt (see Earnings quality) | B row, ppt p.17 |
| Net working capital, closing (working_capital_days_closing) | no | A | 11 days | pq 15, pye 25 (FY26): better. Guidance runs the other way: cycle "trending back toward the long-term operating range of 45 to 50 days". Payable days 108 vs 93 (FY26) (deck p.18). Improvement rests on payable days, so A | B row, ppt p.18 |
| Net working capital, average (working_capital_days_average) | no | A | -2 days | pq 3, pye 12 (FY26); same reading as closing | B row, ppt p.18 |
| Capex, H1 (capex_h1) | no | A | Rs 6,090 mn | py 7,486 (H1 FY26), -18.6% (d); same reading as capacity_capex | B row, ppt p.17 |
| Operating cash flow, quarter (operating_cash_flow_quarter) | no | G | Rs 8,522 mn | py 7,217 (Q2 FY26), +18.1% (d); pq 8,186, +4.1% (d). H1 is weaker, see Earnings quality | B row, ppt p.17 |

**Balance sheet / cash flow:** covered by the net cash, working-capital and operating-cash-flow rows above. Deck balance sheet at 30-Sep-26 vs 30-Sep-25: inventories 69,634 vs 54,182 mn, +28.5% (d); trade receivables 34,593 vs 28,146, +22.9% (d); acceptances 65,560 vs 29,779, +120.2% (d); trade payables 19,667 vs 15,749, +24.9% (d) (deck p.16).

**Profit (low weight):**
| KPI | shared? | Mark | This quarter | py / pq | Source |
|---|---|---|---|---|---|
| PAT (pat_quarter) | no | G | Rs 9,900 mn | py 6,930, +42.9% (d); pq 7,967, +24.3% (d) | B row, ppt p.15 |
| PAT margin (pat_margin) | no | A | 10.0% | py 10.7%, -0.7 pp (d); pq 9.7%, +0.3 pp (d) | B row, ppt p.15 |

Screener cross-check, not marked (quarterly.csv, 2026-12-09, consolidated, Rs cr): sales 9,899, operating profit 1,422, other income 88, interest 94, depreciation 111, net profit 990. They match the deck (Rs mn / 10); deck figures are used. Screener EPS Rs 64.86 vs py 45.54 (+42.4%, d); LTM EPS Rs 209.91 (DB freeze, 2026-12-04).

### Guidance and earnings quality
- **Guidance: kept; nothing raised or cut.** Management will not guide revenue: "Management will not guide specifically on revenue growth because quarterly revenue run rates can be affected by copper-price movements and base effects" (Plan summary, pack s.4). Kept: the company "reiterated a long-term benchmark of growing wires and cables at 1.5x market growth" (guidance row, Plan summary, 2026-10-19); W&C margin "within an 11% to 13% range" over the longer term, above it near term; FY30: "keeping FY30 guidance intact despite near-term variability" (OverallSummary, 2026-10-19); working capital back toward 45-50 days; EHV plant FY28. These are summaries of the call, not transcript pages, and no speaker is named.
- **Misses in the last 4 quarters:** not determinable; the pack holds no earlier guidance rows. Neither the Q1 nor the Q2 summary reports a miss or a cut.
- **Other income:** deck Rs 884 mn in Q2 vs py 454 (+94.7%, d) and pq 1,049; of which gain on redemption of investments Rs 666 mn vs py 232 and pq 737 (deck p.15, p.18). Other income is 6.8% of PBT of Rs 13,062 mn (d, 884/13,062), the redemption gain 5.1% (d); year ago 4.9% and 2.5% (d, 454/9,210; 232/9,210). PBT without other income: Rs 12,178 mn vs Rs 8,756 mn, +39.1% (d), so the profit growth is not other-income driven.
- **Finance cost:** Rs 936 mn vs py 484, +93.4% (d); interest on LC, VBD and leases Rs 783 mn vs py 302, +159% (d) (deck p.15, p.18), in a quarter that reports net cash. Depreciation Rs 1,110 mn vs 968, +14.7% (d). Tax 24.2% of PBT vs 24.8% a year ago (d, 3,162/13,062; 2,280/9,210): no tax effect.
- **Profit vs operating cash flow:** Q2 OCF 8,522 vs PAT 9,900 mn, 0.86x (d). H1 OCF 16,708 vs py 17,905, -6.7% (d), while H1 PAT is 17,867 vs 12,927, +38.2% (d): OCF/PAT 0.94x vs 1.39x a year ago (d) (deck p.15, p.17). Profit is growing faster than cash from operations.
- **Net debt:** direction is more net cash. Used here: the company's later figure, net cash Rs 45,199 mn at 30-Sep-26 (deck p.17). Pack section C uses FY-end net debt of Rs -49.4 cr, i.e. net cash of Rs 49 cr at 31-Mar-26 (DB freeze, 2026-12-04; DB total debt Rs 4,501 cr). The two do not agree in definition or size: the deck counts investments and shows borrowings of Rs 1,116 mn at Sep-26 (260 + 856, deck p.16, d) against the DB's Rs 4,501 cr at Mar-26. The difference is not explained in the pack; both are shown, neither is resolved.
- **Receivables / working capital:** debtor days 33 vs 35 (pq) and 40 (FY26); inventory days 86 vs 83 and 78; payable days (including acceptances) 108 vs 103 and 93 (deck p.18). Acceptances are Rs 65,560 mn vs Rs 51,408 mn at Jun-26 (+27.5%, d) and 29,779 a year ago (deck p.16). Management said of the Q1 level that it was "helped by temporary payable days from letters of credit and should normalize toward the long-term 45 to 50 day range" (Q1 summary, pack s.4). Arithmetic only: net cash 45,199 less acceptances 65,560 is Rs -20,361 mn (d); the company presents acceptances inside payables, not debt, and this card does not recast them.

### Return since the last rebalance
-8.3% (2026-09-16 to 2026-12-03); vs benchmark -15.0 pp (infra tracker returns_SCTR_0005.csv, pack s.3). Split: sub-sector -22.0 pp, stock-specific +7.0 pp (the two sum to -15.0 pp, d). Contribution to the portfolio -0.53 pp. The stock fell less than the sub-sector, so the stock-specific part is positive. Stock-specific cause: no cause found. Dated events in the window, none tested for a link: NSE F&O exclusion news with a >5% fall in the shares (2026-10-13); Q2 results, record revenue and PAT (2026-10-15); MSCI deferred the index deletion (2026-10-28) (news, pack s.5, s.8). Broker CMP was Rs 8,207 on 15-Oct and Rs 7,542 on 19-Nov; workbook close Rs 7,591 on 02-Dec, -7.5% from 15-Oct (d).

### The story
1. **Investment hypothesis.** Management (OverallSummary, 2026-10-19): "Polycab said it delivered its strongest first half ever, with record quarterly and half-year revenue and profitability". Street: Motilal Oswal Buy, TP 10,000, CMP 7,542, 2026-11-19 (earlier 10,600 on 2026-10-15; Q1 TP 11,900); Centrum Buy, TP 9,990, 2026-10-15; Q1 notes: SBICAP Buy 9,802, Nuvama Buy 10,510, PL Capital Buy 10,764 (pack s.6). JM Financial moved from buy to add on 2026-09-02 (news, pack s.5 NNS). Workbook: 30 recommendations, buy ratio 0.867 vs 0.719 three months ago (2026-12-02). TP 10,000 is +31.7% over the Rs 7,591 close (d). What has to be true: W&C volumes keep growing at mid- to high-single digit or better while margin stays at or above the 11-13% band; FMEG keeps its double-digit EBIT margin as it scales; copper stays stable enough that inventory losses stay small; the letters-of-credit funding of working capital holds. Street vs management: Motilal values at 40x FY28E EPS and Centrum at 35x H1FY29E EPS; management gives no revenue guide, so the street carries the forward numbers.
2. **Catalysts.** Sequenced: NSE F&O exclusion takes effect 30-Dec-2026; Q3 FY27 results by 14-Feb-2027 (regulatory deadline; margin, volume, working capital); NCLAT order on the Asier Metals matter (no date: "not providing any timing commitment for the final order", Plan summary, 2026-10-19); EHV plant commissioning in FY28, start could slip April-May FY28 (Motilal says 1QFY28); export pickup on the order book and shipping delays of 10 to 12 days easing; data-centre products in development, no named order or value (concall summary).
3. **Risks, ranked.** (a) Copper: news says copper is up about 60% YoY with about 140 bps EBITDA margin contraction and inventory losses on a copper fall of 11-12% (news, 2026-10-16, 2026-11-20); the number to watch is EBITDA margin vs 13.8%. (b) Working-capital reliance on acceptances of Rs 65,560 mn; number: acceptances and payable days (108). (c) Competition: Aditya Birla's Ultravolt with a Rs 1,800 cr investment (news, 2026-10-13) and UltraTech named by two brokers; number: W&C EBIT margin 14.2% vs the 11-13% band. (d) Legal and exchange: Asier Metals, a Rs 2.79 cr claim (news, 2026-10-20), NCLAT stay in place; F&O exclusion 30-Dec-2026. (e) Exports: share 5.0% vs 6.5% a year ago, U.S. policy change flagged as a risk (concall Negatives). (f) Rates: repo raised 25 bps to 5.5% (concall Negatives).
4. **QS vs our marks.** QS 7.2 (previous 7.5, as_of 2026-12-01): MGS 8 (8), RSS 8 (7), BOS 8 (8), BRS 7 (7), NPS 8 (8), NNS 4 (7). Agree on operations: no R marks, records in revenue, PAT and FMEG. QS fell because of the news dimension (F&O exclusion, Ultravolt, margin pressure); marks do not carry the F&O exclusion or the competition news, so QS is the more cautious of the two on events.
5. **Bear case outside the marks.** Headline growth is price-led (volume mid- to high-single digit vs revenue +53%) and margin is lower YoY for two straight quarters; cash conversion fell (H1 OCF/PAT 0.94x vs 1.39x, d); finance cost on LC-funded purchases nearly doubled; net cash leans on Rs 40,131 mn of investments and the Rs 666 mn redemption gain; the brokers' own risk list names inventory losses, a price war in wires, and working-capital normalisation. Not in any source: W&C segment revenue and EBITDA in rupees, EPC revenue share, the institutional vs B2C split, the cause of the stock-specific return.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: EV/EBITDA on trailing twelve months; cross-checks: P/E on 5-year average EPS and ex-metal volume growth (not computed, needs input). FMEG and EPC are proposed as separate parts; their EBITDA and revenue share are not in the profile.
- Market cap Rs 114,404 cr (workbook, 2026-12-02); close Rs 7,591; -25.0% from the 52-week high; 1m / 3m / 6m / 1y -2.5% / -14.7% / -20.7% / +1.6%.
- EV/EBITDA TTM 24.41x (EV Rs 114,354.6 cr = market cap less FY-end net cash of Rs 49.4 cr; TTM EBITDA Rs 4,685 cr, Dec 2025 to Sep 2026; pack s.C). With the deck's later net cash of Rs 4,520 cr (d, 45,199 mn / 10, 30-Sep-26) EV is Rs 109,884 cr and the multiple 23.46x (d, 109,884/4,685). Both shown; the FY-end figure is the code value.
- P/E LTM 36.25; forward P/E 1y / 2y 32.4 / 28.5; P/E on 5-year average EPS 66.59 (mean EPS FY22-26 Rs 113.99; LTM EPS is 1.84x that); P/B 9.53 (on FY26 equity, 31-Mar-26); dividend yield 0.61% (screener, 2026-12-09).
- Question these numbers raise: TTM EBITDA margin is 13.5% (d, 4,685/34,609, sum of the last four quarterly sales, pack s.2); does 24x EBITDA need margin to stay near 14% while copper-led revenue growth fades, and does the 2-year forward P/E of 28.5 need EPS growth of 26.9% in FY2 after 11.7% in FY1 (workbook estimates)? Does the price also need the FMEG margin to hold above 10% as it scales?
- Shareholding 2026-11-20 vs 2026-08-31: promoter 61.44% (-0.03 pp), MF 5.21% (+0.44 pp), FII 18.06% (-0.94 pp); pledge none reported. Street: 30 recommendations, buy ratio 0.867 (3m ago 0.719).

### Data gaps
- sales_volume: not_disclosed (no volume figure printed; only words in the concall summary). So no grade.
- wc_revenue_growth, fmeg_revenue, fmeg_ebit_margin: py and pq not disclosed in the rows; trend taken from deck and concall wording where used (FMEG), as stated in the table.
- Institutional vs B2C split, capacity added, utilisation, total FY27 capex, EHV capex amount and the earlier EHV date: not printed or not in the pack.
- W&C segment revenue and EBITDA in rupees, EPC revenue share and margin, FMEG segment EBITDA: not in the documents (profile needs_input).
- ex_metal_volume_growth: not computed by code. Share count: not in pack.
- Pledge: not_found (blank = none reported).
- Net cash: deck (investments included) and DB (FY-end, Mar-26) differ and are not reconciled; borrowings Rs 1,116 mn (deck, Sep-26) vs total debt Rs 4,501 cr (DB, Mar-26).
- Guidance history for the last 4 quarters (to count misses): not in the pack. No previous card or thesis register (setup quarter). No profile_may_be_stale row in section B.
- dc_ehv_cable_demand (AI & DC KPI, not marked on this card): not_disclosed.
- No ai_dc lens is written: this card was assigned the infra lens only. stage1/ai_dc/candidate_status.csv lists POLYCAB as eligible in AI & DC (SCNM_0027, cables), so an ai_dc candidate lens (DC evidence grade with a verbatim quote, head-to-head vs the weakest cables holding) is still open for the manager to ask for.

## Lens: infra
**Role:** held (start weight 6.46%). **Sub-sector:** cables_wires (review group cables_wires).
**Theme fit:** passes the cables_wires inclusion test as a cables and wires maker: W&C is 84% of revenue (news, 2026-10-16, pack s.8; the profile records the W&C share as not in the documents, so this is a news figure, not a deck figure); FMEG 10.0% (d, deck p.9 / p.4). The sector file has no written inclusion_test for this sub-sector yet; the test applied is the revenue share relied on.
**Rule result:** HOLD because no core KPI is R (volume n/d; mix, EBITDA margin, capacity and capex, working capital all A), no hard check fails and no governance event of the listed kinds is in the pack (the Asier Metals insolvency admission was stayed by NCLAT; it is not an auditor, accounts, fraud or pledge event). **Call: HOLD**
**Why:** revenue and PAT at records, no guidance cut, FMEG margin above its FY30 aspiration, net cash up Rs 15,783 mn YoY (d, 45,199 - 29,416). **Main worry:** margin lower YoY for two quarters while growth is copper-led, with working capital resting on letters of credit and the F&O exclusion due 30-Dec-2026.
**Next-quarter triggers (from break_signals):**
1. EBITDA margin (ebitda_margin, shared yes; break signals on PAT margin 10.0% vs 10.7%): Q3 FY27 consolidated margin below 13.8% (the Q1 FY27 level, lowest of FY27 so far) -> REVIEW, 14-Feb-2027 (regulatory deadline). Shared KPI: the portfolio stage may raise a D-item if a sector-wide copper effect is behind it.
2. Working capital (working_capital_days, shared yes; break signals on acceptances and payable days): inventory days above 86 and acceptances above Rs 65,560 mn at 31-Dec-2026 -> REVIEW, 14-Feb-2027 (regulatory deadline).
3. Asier Metals / IBC and F&O exclusion (event, no KPI id, shared no): NCLAT lifts its stay or CIRP restarts, or the liquidity hard check fails after the F&O exclusion takes effect on 30-Dec-2026 (news, 2026-10-13) at the next workbook run -> REVIEW, 30-Dec-2026.
**Thesis:** proposed (setup quarter). Drivers: (1) W&C volume growth at or above the 1.5x-market benchmark over 10-12 months (sales_volume, wc_revenue_growth); (2) margin at or above the 11-13% band (ebitda_margin); (3) FMEG EBIT margin staying double-digit as revenue scales (fmeg_ebit_margin); (4) cash conversion and working capital staying healthy (operating_cash_flow_quarter, working_capital_days). Kill criteria: two core KPIs R; a core KPI R a second quarter running with margin guidance cut; W&C no longer the majority of revenue; CIRP restarted against the company or another governance event.

