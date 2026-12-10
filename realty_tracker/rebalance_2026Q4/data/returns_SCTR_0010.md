# Performance: Realty Tracker (SCTR_0010) vs Nifty Realty

Since the last rebalance: **2026-09-16 to 2026-12-03**. Portfolio 7.81%, Nifty Realty 15.97%, **excess -8.16 pp**.

Sources: Redash 2396 daily index (`2396_index_2026-12-09.csv`), Redash 1235 weights (`1235_rebalances_2026-12-09.csv`), DB `index_price_data` (NIFTY REALTY), DB `merged_historical_data_with_rics` closes. Built 2026-12-09.

- workbook price date is 2026-12-02; returns end 2026-12-03

| Period | From | To | Portfolio % | Benchmark % | Excess pp | Note |
|---|---|---|---|---|---|---|
| since last rebalance | 2026-09-16 | 2026-12-03 | 7.81 | 15.97 | -8.16 |  |
| 3 months | 2026-09-03 | 2026-12-03 | 0.23 | 3.97 | -3.74 |  |
| 1 year | 2025-12-03 | 2026-12-03 | 0.13 | 7.81 | -7.68 |  |
| 3 years | 2023-12-04 | 2026-12-03 | 30.48 | 29.27 | 1.21 |  |
| since inception | 2019-01-02 | 2026-12-03 | 314.42 | 307.39 | 7.03 |  |

Max drawdown since the last rebalance: portfolio -6.2%, benchmark -9.9%.

Best: DLF 28.1%, PRESTIGE 23.3%, PHOENIXLTD 19.1%. Worst: BIRET -8.2%, EMBASSY -4.3%, BAGMANE -4.0%.
Top contributors: DLF +2.60 pp, PHOENIXLTD +2.25 pp, PRESTIGE +1.96 pp. Top detractors: BIRET -0.56 pp, EMBASSY -0.29 pp, BRIGADE -0.28 pp.

Check: sum of (start weight x return) = 7.46 pp vs portfolio index 7.81% (gap = dividends, corporate actions, intra-period changes). Priced from DB `mcap_based_universe` (trust units; price only, distributions not added back): BAGMANE, BIRET, EMBASSY, KRT, MINDSPACE, NXST.

## Per holding: return and attribution

Attribution = benchmark + sub-sector (equal-weight peers excluding the stock, minus benchmark) + stock-specific. Peers: holdings in the same smallcase_meta segment (no universe.csv yet for this portfolio).

| Ticker | Sub-sector | Start wt % | Return % | Contribution pp | vs bench pp | Peers (n) % | Sub-sector pp | Stock-specific pp |
|---|---|---|---|---|---|---|---|---|
| DLF | Real Estate | 9.27 | 28.1 | 2.6 | 12.1 | 12.7 (5) | -3.3 | 15.4 |
| PHOENIXLTD | Real Estate | 11.78 | 19.1 | 2.25 | 3.2 | 14.5 (5) | -1.5 | 4.7 |
| PRESTIGE | Real Estate | 8.43 | 23.3 | 1.96 | 7.3 | 13.6 (5) | -2.3 | 9.6 |
| SOBHA | Real Estate | 10.84 | 13.0 | 1.41 | -2.9 | 15.7 (5) | -0.3 | -2.7 |
| GODREJPROP | Real Estate | 9.5 | 11.1 | 1.05 | -4.9 | 16.1 (5) | 0.1 | -5.0 |
| MINDSPACE | Office REITs | 6.87 | -0.0 | -0.0 | -16.0 | -4.6 (4) | -20.6 | 4.6 |
| KRT | Office REITs | 6.87 | -1.9 | -0.13 | -17.9 | -4.1 (4) | -20.1 | 2.2 |
| NXST | Retail REITs | 6.87 | -3.9 | -0.27 | -19.9 |  (0) |  |  |
| BAGMANE | Office REITs | 6.87 | -4.0 | -0.28 | -20.0 | -3.6 (4) | -19.6 | -0.4 |
| BRIGADE | Real Estate | 8.96 | -3.1 | -0.28 | -19.1 | 18.9 (5) | 2.9 | -22.0 |
| EMBASSY | Office REITs | 6.87 | -4.3 | -0.29 | -20.2 | -3.6 (4) | -19.5 | -0.7 |
| BIRET | Office REITs | 6.87 | -8.2 | -0.56 | -24.2 | -2.6 (4) | -18.5 | -5.6 |

## Sub-sector medians over the same dates (universe)

| Sub-sector | Names priced | Median return % | vs bench pp |
|---|---|---|---|
| Real Estate | 6 | 16.1 | 0.1 |
| Retail REITs | 1 | -3.9 | -19.9 |
| Office REITs | 5 | -4.0 | -20.0 |
