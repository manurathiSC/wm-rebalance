# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `cables_wires`, Q2FY27 (cycle 2026Q4)

Built 2026-12-11 by `rebal.py subsector-pack` from frozen files. Sub-sectors: cables_wires. Holdings in this group: APARINDS, KEI, POLYCAB. Universe names: 8.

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
| POLYCAB | held | Q2 FY27 | 2,924 | Rs mn | consolidated |  | POLYCAB/screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10 | ok | Q2 capex spends; H1 FY27 6,090; capacity added not printed |
| DIACABS | eligible | Q2 FY27 | 366 | Rs cr | not stated |  | DIACABS/concall/Q2FY27/Plan_DIACABS_Q2FY27_6af5351b5135 | 2026-11-07 | ok | incremental investment across six to seven projects; utilisation not disclosed |
| FINCABLES | eligible | Q2 FY27 | 8 | million km | not stated |  | FINCABLES/concall/Q2FY27/Plan_FINCABLES_Q2FY27_6afe6f92 | 2026-11-18 | definition_changed | planned fibre capacity by year-end, not a Q2 actual; preform 4M km, cabling 12-15M km; solar cable t |
| RRKABEL | eligible | FY27 | 550 to 600 | Rs cr | not stated |  | RRKABEL/concall/Q2FY27/Plan_RRKABEL_Q2FY27_6aecc67abf0d | 2026-11-04 | ok | FY27 capex plan INR 550 crores to INR 600 crores per concall plan; deck has no capex or capacity fig |

**ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | held | Q2 FY27 | 11.4% | % | consolidated |  | APARINDS/screener/Q2FY27/ppt_Nov_2026.txt: p.2 | 2026-10-29 | ok | SHARED; Q2 FY26 8.7% |
| KEI | held | Q2 FY27 | 10.62% | % | standalone |  | KEI/screener/Q2FY27/ppt_Oct_2026.txt: p.9 | 2026-10-21 | ok | Copied from K09 (EBITDA margin Q2 FY27); call guides around 11% for the year |
| POLYCAB | held | Q2 FY27 | 14.4% | % | consolidated |  | POLYCAB/screener/Q2FY27/ppt_Oct_2026.txt: p.15 | 2026-10 | ok |  |
| DIACABS | eligible | Q2 FY27 | 12.9% | % | not stated |  | DIACABS/screener/Q2FY27/ppt_Nov_2026.txt: p.2 | 2026-11-03 | ok | EBITDA Rs 133 cr; SHARED line |
| FINCABLES | eligible | Q2 FY27 | 13.6% | % | standalone |  | FINCABLES/screener/Q2FY27/ppt_Nov_2026.txt: p.10 | 2026-11-13 | ok | consolidated 13.7% on p11 |
| RRKABEL | eligible | H1 FY27 | 8.9% | % | consolidated |  | RRKABEL/screener/Q2FY27/ppt_Nov_2026.txt: p.9 | 2026-10-28 | ok | EBITDA % row of consolidated P&L (printed as Operating EBITDA on p.5) |

**mix_institutional_b2c_export**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | held | Q2 FY27 | 27.6% | % | consolidated |  | APARINDS/screener/Q2FY27/ppt_Nov_2026.txt: p.2 | 2026-10-29 | ok | export share only; institutional vs B2C split not printed |
| KEI | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-10-21 | not_disclosed | no institutional vs B2C or export share printed; dealer share 58.79% (p.4) is a different split; exp |
| POLYCAB | held | Q2 FY27 | 5.0% | % | consolidated |  | POLYCAB/screener/Q2FY27/ppt_Oct_2026.txt: p.17 | 2026-10 | ok | export share as exports_share; institutional vs B2C split not printed |
| DIACABS | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; institutional vs B2C and export share not printed (product mix on p.10 on |
| FINCABLES | eligible |  |  |  |  |  |  |  | not_disclosed | deck p5 gives business-segment mix only; no institutional, B2C or export split |
| RRKABEL | eligible | Q2 FY27 | 32% | % | consolidated |  | RRKABEL/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-10-28 | ok | Export share of Q2 FY27 revenue (deck p.8); institutional vs B2C split not printed |

**sales_volume**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | held | Q2 FY27 | -9.2% | % | not stated |  | APARINDS/screener/Q2FY27/ppt_Nov_2026.txt: p.3 | 2026-10-29 | ok | conductor (C&W) volume YoY; cable volume not printed |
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

### Workbook 3: valuation (`cables_wires/valuation.csv`, 121 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| APARINDS | held | 58629.3 | 24.19 | 42.5744 | 77.69 | 1.935 | 10.8706 | 0.38 | 87.4 | 58716.7 | 2427.0 | 26.0121 |
| KEI | held | 36058.4 | 23.58 | 34.1539 | 57.22 | 1.675 | 5.4102 | 0.12 | -1279.1 | 34779.3 | 1475.0 | 26.0121 |
| POLYCAB | held | 114404.0 | 24.41 | 36.2478 | 66.59 | 1.841 | 9.5269 | 0.61 | -49.4 | 114354.6 | 4685.0 | 26.0121 |
| DIACABS | eligible | 21270.4 | 122.71 | 76.8819 | 573.85 | 8.184 | n/m out | n/m out | 2417.4 | 23687.8 | 193.0 | 26.0121 |
| FINCABLES | eligible | 18461.3 | 29.2 | 20.2778 | 29.14 | 1.437 | 3.0335 | n/m out | -2050.3 | 16411.0 | 562.0 | 26.0121 |
| RRKABEL | eligible | 20303.6 | 30.47 | 30.2138 | 66.65 | 2.268 | 7.8867 | n/m out | 200.6 | 20504.1 | 673.0 | 26.0121 |
| UNIVCABLES | blocked | 3881.4 | 22.02 | 17.9272 | 35.35 | 1.974 | 2.0525 | n/m out | 1139.6 | 5020.9 | 228.0 | 26.0121 |
| VMARCIND | blocked | 3988.4 | 23.79 | n/m out | 110.24 | n/m out | 13.7768 | n/m out | 204.8 | 4193.2 | 176.3 | 26.0121 |
| **min** | | 3881.4 | 22.02 | 17.93 | 29.14 | 1.44 | 2.05 | 0.12 | -2050.3 | 4193.2 | 176.3 | 26.01 |
| **median** | | 20787.0 | 24.3 | 34.15 | 66.62 | 1.94 | 7.89 | 0.38 | 144.0 | 22095.95 | 617.5 | 26.01 |
| **max** | | 114404.0 | 122.71 | 76.88 | 573.85 | 8.18 | 13.78 | 0.61 | 2417.4 | 114354.6 | 4685.0 | 26.01 |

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

### APARINDS

Card not written yet (`cycles/2026Q4/cards/APARINDS.md`). Do not mark or rank APARINDS from anywhere else; say the card is missing.

### KEI

Card not written yet (`cycles/2026Q4/cards/KEI.md`). Do not mark or rank KEI from anywhere else; say the card is missing.

### POLYCAB

Card not written yet (`cycles/2026Q4/cards/POLYCAB.md`). Do not mark or rank POLYCAB from anywhere else; say the card is missing.

