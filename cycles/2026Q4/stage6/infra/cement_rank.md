# Infra / `cement`: ranking and shortlist, Q2FY27 (cycle 2026Q4)

Source: pack `cycles/2026Q4/review/packs/infra/cement.md`; (d) = derived here. No weights. Valuation is a context column, never a mark, never a rank input.

## Rule used
Note section 5, **proposed (not approved)**: (1) volume growth vs industry; (2) EBITDA per tonne vs same quarter last year; (3) cost per tonne trend; (4) net debt / EBITDA. Applied as: average of two ordinal ranks, volume YoY % (rank 1 = highest) and EBITDA margin change in pp YoY from the peer P&L (used as the year-on-year proxy because EBITDA/t prior year is printed for only 5 names). Criteria 3 and 4 cannot rank: no peer has a prior-period cost per tonne, and no peer has a like-for-like net debt/EBITDA. Industry growth is printed for UltraTech and SHREECEM only, so volume is compared peer to peer. Ties: lower average first; a single-criterion name sits below equal averages. Left out: GRASIM (holding company valued in parts, design 7a; its cement rows repeat UltraTech's). No peer is blocked.

| rank | ticker | status | vol rank | margin-chg rank | average (d) | key fundamentals | EV/EBITDA TTM | P/E on 5y avg EPS |
|---|---|---|---|---|---|---|---|---|
| 1 | INDIACEM | eligible | 4 (+16.2%) | 1 (+5.3 pp, low base 7.3%) | 2.5 | EBITDA/t 510; revenue +2.2%; net debt +25.2%; utilisation not_disclosed | n/m | n/m |
| 2 | JKCEMENT | eligible | 2 (+19%) | 4 (-1.2 pp) | 3.0 | EBITDA/t 852 standalone; net debt +35.6%; bases plant/standalone | 28.23 | 56.76 |
| 3 | ULTRACEMCO (held) | held | 5 (+12.9%) | 2 (+0.2 pp) | 3.5 | EBITDA/t 974 (+60 YoY); net debt +41.6%; util 71% | 21.62 | 55.47 |
| 4 | SHREECEM | eligible | 3 (+17.8%) | 5 (-3.3 pp) | 4.0 | EBITDA/t 912 (-15.3%); net cash | 47.47 | 53.48 |
| 5 | JSWCEMENT | eligible | 1 (+26.1%) | 8 (-4.2 pp) | 4.5 | EBITDA/t 708; volume includes GGBS | n/m | 142.7 (outlier) |
| 6 | NUVOCO | eligible | 6.5 (+9%) | 3 (-0.3 pp) | 4.75 | EBITDA/t, utilisation, realisation not_disclosed | 18.81 | 75.09 |
| 7 | RAMCOCEM | eligible | 6.5 (+9%) | 6.5 (-4.1 pp) | 6.5 | EBITDA/t 669; util 72% | 33.16 | 46.34 |
| 8 | JKLAKSHMI | eligible | 9 (+5%) | 6.5 (-4.1 pp) | 7.75 | EBITDA/t 517 (-29.4%) | 11.63 | 15.49 |
| 9 | BIRLACORPN | eligible | 8 (+7%) | 9 (-4.4 pp) | 8.5 | EBITDA/t 502 (-30%) | 8.78 | 17.76 |
| 10 | STARCEMENT | override | 11 (+2%) | 10 (-5.0 pp) | 10.5 | EBITDA/t 1,372; util, net debt not_disclosed | 12.97 | 25.95 |
| 11 | DALBHARAT | eligible | 10 (+3%) | 12 (-6.6 pp) | 11.0 | EBITDA/t 698; PAT negative | 17.64 | 26.72 |
| 12 | AMBUJACEM | eligible | n/a (level only) | 11 (-5.4 pp) | 11 (one criterion) | EBITDA/t 770 (-27.4%); debt free | 34.37 | n/m |
| 13 | ACC | eligible | n/a (no row) | 13 (-7.1 pp) | 13 (one criterion) | no KPI rows; revenue -5.3%, PAT -91.7% | 12.36 | n/m |

STARCEMENT, on every line: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.49 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. GRASIM for reference only (outside ranges): EV/EBITDA 10.39, P/E 5y 35.6 (workbook 3, 2-Dec-2026). EV per tonne (the cross-check) is not in the valuation matrix: not available. Valuation date 2026-12-02; the ranking is only as good as two criteria, and the margin proxy comes from screener.in P&L (2026-12-10), not decks.

## Weakest holding per sub-sector
- **cement: ULTRACEMCO** (the only holding in the group). Card marks: EBITDA per tonne R (Rs 974 against its own Q1 guide), net debt A (+41.6% since Mar-26), against G on volume and capacity additions. Card call HOLD-REVIEW. Within the group it ranks 3 of 13 on the fundamentals above.

## Shortlist (wave-2 cards; max 2 per sub-sector, single sub-sector group)
Funnel default: NUVOCO, GRASIM.
- **INDIACEM** (eligible), vs ULTRACEMCO: swapped in; own fundamentals rank 1 of 13 (volume +16.2%, margin +5.3 pp YoY from a low base, one of two peers with margin up). Caveats for the card: EBITDA/t only Rs 510, net debt +25.2%, capacity-addition row definition_changed.
- **JKCEMENT** (eligible), vs ULTRACEMCO: swapped in; own rank 2 of 13 (volume +19%, margin -1.2 pp, EBITDA/t Rs 852 standalone, data on most shared KPIs). Bases differ (standalone; plant-level utilisation).

Dropped:
- **GRASIM** (funnel default): holding company, not ranked (design 7a), cement rows repeat UltraTech's, so cannot rank top half in my ranking.
- **NUVOCO** (funnel default): own rank 6 of 13 (top half is 7, so the rank rule alone would keep it), swapped out because three of six shared KPIs (EBITDA/t, utilisation, realisation) are not_disclosed and net debt is a lower bound, so wave-2 marks would rest on little; the better-ranked INDIACEM and JKCEMENT have fuller data. The manager can restore it. Next in line if either drops: SHREECEM (rank 4).

## D-items
None. Only `sector-wide` labels make D-items. The one sector-wide label (net_debt, A) is not what the card's call rests on: the call and the rule result rest on ebitda_per_tonne (R), labelled mixed (one-line note in the view, section 2). Rule line, for the record: HOLD-REVIEW, "one core KPI R". The net-debt REVIEW trigger on the card is a future watch item, flagged in the view and left to the manager.
