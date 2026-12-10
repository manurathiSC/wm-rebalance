# Performance: AI & Data Center Value Chain Theme (SCNM_0027) vs Nifty 500

Since the last rebalance: **2026-09-17 to 2026-12-03**. Portfolio -3.17%, Nifty 500 6.14%, **excess -9.31 pp**.

Sources: Redash 2396 daily index (`2396_index_2026-12-09.csv`), Redash 1235 weights (`1235_rebalances_2026-12-09.csv`), DB `index_price_data` (NIFTY 500), DB `merged_historical_data_with_rics` closes. Built 2026-12-09.

- workbook price date is 2026-12-02; returns end 2026-12-03

| Period | From | To | Portfolio % | Benchmark % | Excess pp | Note |
|---|---|---|---|---|---|---|
| since last rebalance | 2026-09-17 | 2026-12-03 | -3.17 | 6.14 | -9.31 |  |
| 3 months | 2026-09-03 | 2026-12-03 | -6.68 | 3.4 | -10.09 |  |
| 1 year |  | 2026-12-03 |  |  |  | before the portfolio index starts (2026-06-08) |
| 3 years |  | 2026-12-03 |  |  |  | before the portfolio index starts (2026-06-08) |
| since inception | 2026-06-08 | 2026-12-03 | -1.87 | 8.63 | -10.5 |  |

Max drawdown since the last rebalance: portfolio -13.1%, benchmark -6.6%.

Best: BBOX 23.7%, BLUESTARCO 13.3%, BHARTIARTL 11.6%. Worst: ANANTRAJ -24.7%, KRN -24.6%, KEI -17.8%.
Top contributors: BBOX +1.78 pp, BHARTIARTL +1.16 pp, BLUESTARCO +0.80 pp. Top detractors: ANANTRAJ -1.58 pp, KRN -1.50 pp, KEI -1.45 pp.

Check: sum of (start weight x return) = -3.29 pp vs portfolio index -3.17% (gap = dividends, corporate actions, intra-period changes).

## Per holding: return and attribution

Attribution = benchmark + sub-sector (equal-weight peers excluding the stock, minus benchmark) + stock-specific. Peers: ai_dc_theme/universe.csv (approved sub-sectors).

| Ticker | Sub-sector | Start wt % | Return % | Contribution pp | vs bench pp | Peers (n) % | Sub-sector pp | Stock-specific pp |
|---|---|---|---|---|---|---|---|---|
| BBOX | compute_it | 7.49 | 23.7 | 1.78 | 17.6 | -4.4 (4) | -10.6 | 28.1 |
| BHARTIARTL | connectivity | 10.0 | 11.6 | 1.16 | 5.4 | -12.4 (5) | -18.5 | 24.0 |
| BLUESTARCO | cooling | 6.0 | 13.3 | 0.8 | 7.1 | -9.1 (2) | -15.2 | 22.3 |
| GVT&D | electrical_infra | 6.0 | 0.4 | 0.03 | -5.7 | -1.3 (8) | -7.4 | 1.7 |
| SIEMENS | electrical_infra | 7.0 | -0.6 | -0.04 | -6.7 | -1.2 (8) | -7.3 | 0.6 |
| TECHNOE | construction_mep | 8.07 | -0.7 | -0.06 | -6.8 | -4.5 (3) | -10.6 | 3.8 |
| NETWEB | compute_it | 6.89 | -2.4 | -0.17 | -8.6 | 2.1 (4) | -4.0 | -4.5 |
| TDPOWERSYS | electrical_infra | 6.01 | -6.1 | -0.37 | -12.2 | -0.5 (8) | -6.6 | -5.6 |
| SCHNEIDER | electrical_infra | 7.18 | -6.2 | -0.45 | -12.4 | -0.4 (8) | -6.6 | -5.8 |
| CGPOWER | electrical_infra | 7.44 | -6.3 | -0.47 | -12.5 | -0.4 (8) | -6.6 | -5.9 |
| CUMMINSIND | power_backup | 7.3 | -13.4 | -0.97 | -19.5 | -12.5 (3) | -18.7 | -0.8 |
| KEI | cables | 8.12 | -17.8 | -1.45 | -24.0 | -8.1 (3) | -14.3 | -9.7 |
| KRN | cooling | 6.09 | -24.6 | -1.5 | -30.7 | 9.8 (2) | 3.7 | -34.4 |
| ANANTRAJ | dc_platforms | 6.41 | -24.7 | -1.58 | -30.9 | 2.7 (3) | -3.4 | -27.4 |

## Sub-sector medians over the same dates (universe)

| Sub-sector | Names priced | Median return % | vs bench pp |
|---|---|---|---|
| cooling | 3 | 6.4 | 0.3 |
| construction_mep | 4 | 3.2 | -2.9 |
| electrical_infra | 9 | -0.6 | -6.7 |
| dc_platforms | 4 | -1.9 | -8.1 |
| compute_it | 5 | -2.4 | -8.6 |
| renewable_power_for_dc | 8 | -7.6 | -13.7 |
| cables | 4 | -10.6 | -16.7 |
| connectivity | 6 | -11.1 | -17.2 |
| power_backup | 4 | -13.0 | -19.2 |
