# Performance: Infra Tracker (SCTR_0005) vs Nifty 500

Since the last rebalance: **2026-09-16 to 2026-12-03**. Portfolio 0.9%, Nifty 500 6.71%, **excess -5.82 pp**. Reference NIFTY INFRA: 6.09%.

Sources: Redash 2396 daily index (`2396_index_2026-12-09.csv`), Redash 1235 weights (`1235_rebalances_2026-12-09.csv`), DB `index_price_data` (NIFTY 500), DB `merged_historical_data_with_rics` closes. Built 2026-12-09.

- inputs.last_rebalance 2026-09-17 differs from Redash 1235 latest 2026-09-16; 1235 used
- workbook price date is 2026-12-02; returns end 2026-12-03

| Period | From | To | Portfolio % | Benchmark % | Excess pp | Note |
|---|---|---|---|---|---|---|
| since last rebalance | 2026-09-16 | 2026-12-03 | 0.9 | 6.71 | -5.82 |  |
| 3 months | 2026-09-03 | 2026-12-03 | -3.34 | 3.4 | -6.74 |  |
| 1 year | 2025-12-03 | 2026-12-03 | 8.87 | 1.39 | 7.48 |  |
| 3 years | 2023-12-04 | 2026-12-03 | 36.24 | 30.35 | 5.9 |  |
| since inception | 2019-01-02 | 2026-12-03 | 222.09 | 164.15 | 57.94 |  |

Max drawdown since the last rebalance: portfolio -11.3%, benchmark -6.6%.

Best: ULTRACEMCO 13.4%, ENRIN 13.1%, ADANIPORTS 10.9%. Worst: KEI -16.7%, POLYCAB -8.3%, APARINDS -8.2%.
Top contributors: ULTRACEMCO +1.19 pp, ADANIPORTS +0.72 pp, LT +0.62 pp. Top detractors: KEI -1.00 pp, APARINDS -0.78 pp, POLYCAB -0.53 pp.

Check: sum of (start weight x return) = 0.20 pp vs portfolio index 0.9% (gap = dividends, corporate actions, intra-period changes). Priced from DB `mcap_based_universe` (trust units; price only, distributions not added back): INDIGRID.

## Per holding: return and attribution

Attribution = benchmark + sub-sector (equal-weight peers excluding the stock, minus benchmark) + stock-specific. Peers: infra_tracker/universe.csv (approved sub-sectors).

| Ticker | Sub-sector | Start wt % | Return % | Contribution pp | vs bench pp | Peers (n) % | Sub-sector pp | Stock-specific pp |
|---|---|---|---|---|---|---|---|---|
| ULTRACEMCO | cement | 8.92 | 13.4 | 1.19 | 6.7 | 0.4 (13) | -6.3 | 13.0 |
| ADANIPORTS | ports | 6.61 | 10.9 | 0.72 | 4.2 | 6.7 (2) | 0.0 | 4.2 |
| LT | epc | 7.6 | 8.2 | 0.62 | 1.5 | -3.3 (14) | -10.0 | 11.4 |
| JSWINFRA | ports | 6.93 | 7.6 | 0.53 | 0.9 | 8.4 (2) | 1.7 | -0.8 |
| ENRIN | heavy_electrical | 3.0 | 13.1 | 0.39 | 6.4 | 2.0 (15) | -4.7 | 11.1 |
| POWERGRID | transmission | 11.55 | 0.5 | 0.06 | -6.2 | -4.7 (3) | -11.4 | 5.1 |
| TECHNOE | epc | 5.93 | 0.8 | 0.05 | -5.9 | -2.7 (14) | -9.4 | 3.6 |
| SIEMENS | heavy_electrical | 3.0 | -0.4 | -0.01 | -7.1 | 2.9 (15) | -3.8 | -3.2 |
| NTPC | power_generation | 7.0 | -0.8 | -0.06 | -7.5 | -6.7 (10) | -13.5 | 6.0 |
| CGPOWER | heavy_electrical | 5.65 | -3.5 | -0.2 | -10.2 | 3.1 (15) | -3.6 | -6.6 |
| INDIGRID | transmission | 5.32 | -6.1 | -0.32 | -12.8 | -2.5 (3) | -9.2 | -3.6 |
| NCC | epc | 6.54 | -7.0 | -0.46 | -13.7 | -2.2 (14) | -8.9 | -4.8 |
| POLYCAB | cables_wires | 6.46 | -8.3 | -0.53 | -15.0 | -15.3 (7) | -22.0 | 7.0 |
| APARINDS | cables_wires | 9.5 | -8.2 | -0.78 | -14.9 | -15.3 (7) | -22.0 | 7.1 |
| KEI | cables_wires | 5.99 | -16.7 | -1.0 | -23.4 | -14.1 (7) | -20.8 | -2.6 |

## Sub-sector medians over the same dates (universe)

| Sub-sector | Names priced | Median return % | vs bench pp |
|---|---|---|---|
| airports | 1 | 8.4 | 1.7 |
| ports | 3 | 7.6 | 0.9 |
| heavy_electrical | 16 | 0.7 | -6.0 |
| telecom_towers | 1 | 0.0 | -6.7 |
| cement | 14 | -0.5 | -7.2 |
| roads | 11 | -1.2 | -8.0 |
| renewable_ipp | 7 | -2.0 | -8.8 |
| transmission | 4 | -3.0 | -9.7 |
| epc | 15 | -3.2 | -9.9 |
| rail_govt | 8 | -6.4 | -13.1 |
| power_generation | 11 | -9.4 | -16.1 |
| water | 1 | -11.9 | -18.6 |
| capital_goods | 5 | -12.1 | -18.8 |
| cables_wires | 8 | -13.7 | -20.4 |
| renewable_equipment | 10 | -15.2 | -21.9 |
