# Performance: Metal Tracker (SCTR_0008) vs Nifty Metal

Since the last rebalance: **2026-09-16 to 2026-12-03**. Portfolio -3.84%, Nifty Metal -7.23%, **excess 3.39 pp**.

Sources: Redash 2396 daily index (`2396_index_2026-12-09.csv`), Redash 1235 weights (`1235_rebalances_2026-12-09.csv`), DB `index_price_data` (NIFTY METAL), DB `merged_historical_data_with_rics` closes. Built 2026-12-09.

- workbook price date is 2026-12-02; returns end 2026-12-03

| Period | From | To | Portfolio % | Benchmark % | Excess pp | Note |
|---|---|---|---|---|---|---|
| since last rebalance | 2026-09-16 | 2026-12-03 | -3.84 | -7.23 | 3.39 |  |
| 3 months | 2026-09-03 | 2026-12-03 | -8.15 | -10.28 | 2.13 |  |
| 1 year | 2025-12-03 | 2026-12-03 | 21.96 | 14.99 | 6.97 |  |
| 3 years | 2023-12-04 | 2026-12-03 | 52.59 | 64.11 | -11.52 |  |
| since inception | 2019-01-02 | 2026-12-03 | 276.46 | 290.3 | -13.84 |  |

Max drawdown since the last rebalance: portfolio -12.0%, benchmark -13.8%.

Best: SHYAMMETL 28.7%, JSWSTEEL 5.3%, JINDALSTEL 1.3%. Worst: APLAPOLLO -25.7%, NMDC -16.0%, NATIONALUM -15.4%.
Top contributors: SHYAMMETL +3.04 pp, JSWSTEEL +0.49 pp, JINDALSTEL +0.10 pp. Top detractors: APLAPOLLO -3.05 pp, NMDC -1.30 pp, NATIONALUM -0.97 pp.

Check: sum of (start weight x return) = -4.26 pp vs portfolio index -3.84% (gap = dividends, corporate actions, intra-period changes).

## Per holding: return and attribution

Attribution = benchmark + sub-sector (equal-weight peers excluding the stock, minus benchmark) + stock-specific. Peers: holdings in the same smallcase_meta segment (no universe.csv yet for this portfolio).

| Ticker | Sub-sector | Start wt % | Return % | Contribution pp | vs bench pp | Peers (n) % | Sub-sector pp | Stock-specific pp |
|---|---|---|---|---|---|---|---|---|
| SHYAMMETL | Iron and Steel | 10.59 | 28.7 | 3.04 | 35.9 | -5.5 (6) | 1.7 | 34.2 |
| JSWSTEEL | Iron and Steel | 9.27 | 5.3 | 0.49 | 12.5 | -1.6 (6) | 5.6 | 6.9 |
| JINDALSTEL | Iron and Steel | 7.93 | 1.3 | 0.1 | 8.5 | -0.9 (6) | 6.3 | 2.2 |
| WELCORP | Steel Tubes and Pipes | 9.5 | -1.7 | -0.16 | 5.6 | -25.7 (1) | -18.4 | 24.0 |
| JSL | Iron and Steel | 9.41 | -3.2 | -0.31 | 4.0 | -0.2 (6) | 7.0 | -3.1 |
| MOIL | Manganese | 6.7 | -5.9 | -0.4 | 1.3 |  (0) |  |  |
| HINDALCO | Aluminium | 8.46 | -6.4 | -0.54 | 0.9 | -15.4 (1) | -8.2 | 9.0 |
| SAIL | Iron and Steel | 6.78 | -8.2 | -0.55 | -1.0 | 0.6 (6) | 7.9 | -8.8 |
| TATASTEEL | Iron and Steel | 5.0 | -12.2 | -0.61 | -5.0 | 1.3 (6) | 8.5 | -13.5 |
| NATIONALUM | Aluminium | 6.33 | -15.4 | -0.97 | -8.2 | -6.4 (1) | 0.9 | -9.0 |
| NMDC | Iron and Steel | 8.14 | -16.0 | -1.3 | -8.8 | 1.9 (6) | 9.2 | -17.9 |
| APLAPOLLO | Steel Tubes and Pipes | 11.89 | -25.7 | -3.05 | -18.4 | -1.7 (1) | 5.6 | -24.0 |

## Sub-sector medians over the same dates (universe)

| Sub-sector | Names priced | Median return % | vs bench pp |
|---|---|---|---|
| Iron and Steel | 7 | -3.2 | 4.0 |
| Manganese | 1 | -5.9 | 1.3 |
| Aluminium | 2 | -10.9 | -3.6 |
| Steel Tubes and Pipes | 2 | -13.7 | -6.4 |
