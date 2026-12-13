# Rank and shortlist: ai_dc / power_for_dc, Q2FY27 (cycle 2026Q4)

Fundamentals only; valuation is shown beside, never a mark, never moves a rank. Sources as in the view file. (d) = computed here. No weights.

## 1. power_backup
Rule: note section 5 (proposed, not approved): (1) infra and power share vs 40% gate, (2) sales growth in those end-markets, (3) operating margin trend, (4) export mix. Items (1) and (4) are `not_disclosed` for all peers, so I rank on (2) and (3) from the shared KPIs and peer P&L. TATAPOWER has all three shared KPIs `not_disclosed`; it is ranked on the P&L only and provisionally.

| rank | ticker | basis for rank | valuation beside (EV/EBITDA TTM; P/E on 5y avg EPS; 2026-12-02) |
|---|---|---|---|
| 1 | KIRLOSENG | power-gen +17% (ok); revenue +17.1%; margin -4.8 pp, level 11.0% (deck, standalone) | 24.38x; 62.48x |
| 2 | POWERICA | power-gen +14% (definition_changed); margin -0.6 pp, level 15.2%; revenue +1.9% | 19.78x; 40.31x |
| 3 | TATAPOWER (provisional, P&L only) | shared KPIs not_disclosed; revenue +26.3%, margin -2.5 pp, PAT +32.7% | 16.93x; 29.98x |
| 4 | CUMMINSIND (held) | power-gen -2%; margin -6.6 pp to 15.3%; PAT -18.5%; DC 30-40% (only ok row) | 47.88x; 72.37x |

Peers left out: none. CUMMINSIND's rank is the lowest of four, on the shared KPIs the card marks R (margin) and A (growth, DC share).
**Weakest holding: CUMMINSIND** (only holding); reason from its card marks: `ebitda_margin` R, worse YoY two quarters running (15.3% vs 21.9%; Q1 18.0% vs 21.5%), call HOLD-REVIEW.

## 2. renewable_power_for_dc (no holding)
The shared KPI `dc_green_power_orders` is `not_disclosed` for all six. Rule items (1) order book, (3) policy share, (4) receivable days are not in the pack. I rank on the P&L: sum of ordinal ranks (1 = best) across revenue YoY, margin level, margin change (pp), PAT YoY (d). Lowest sum ranks first.

| rank | ticker (banner kept) | rev YoY / margin / pp chg / PAT YoY ranks (d) | sum | EV/EBITDA; P/E on 5y avg EPS beside |
|---|---|---|---|---|
| 1 | INOXGREEN ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.69 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. | 5 / 1 / 1 / 1 | 8 | 189.08x (OUTLIER); 217.42x |
| 2 | WAAREEENER | 2 / 2 / 5 / 2 | 11 | 14.17x; 45.97x |
| 3 | SUZLON | 1 / 4 / 3 / 4 | 12 | 17.49x; 43.53x |
| 4 | INOXWIND | 3 / 3 / 4 / 3 | 13 | 14.61x; n/m |
| 5 | SAATVIKGL | 4 / 5 / 6 / 5 | 20 | 11.18x; 37.05x |
| 6 | SWSOLAR ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.84 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. | 6 / 6 / 2 / 6 | 20 | n/m; n/m |

Tie at 20: SAATVIKGL above SWSOLAR (revenue growing, PAT positive on a profit base). Caution: INOXGREEN's rank rests on a Rs 89 cr revenue quarter and a 40.4% margin (a service business, not comparable to manufacturers) and a +57.1% PAT on a small base; read it as weak evidence. Left out of the ranking: WAAREERTL (BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2)) and CLEANMAX (BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (sdp_gt100 0.25 vs cut-off 0.2; liq_perc_days 86.44 vs cut-off 90)); never shortlisted.
**Weakest holding: none, no holding in this sub-sector.** Candidates are measured against the group's weakest holding, CUMMINSIND.

## 3. Shortlist (cap: 3 per group, 2 per sub-sector)
Funnel defaults: POWERICA, KIRLOSENG, SUZLON, SAATVIKGL (4, one over the group cap).
- **KIRLOSENG** (power_backup, eligible), kept: own fundamentals rank 1 of 4; vs CUMMINSIND.
- **POWERICA** (power_backup, eligible), kept: rank 2 of 4 (top half = 2); vs CUMMINSIND.
- **SUZLON** (renewable_power_for_dc, eligible), kept: rank 3 of 6 (top half = 3); vs CUMMINSIND. Caution: its shared KPI is `not_disclosed` and the note says no DC orders are named; its PAT is -69.2% YoY.
- **SAATVIKGL** dropped: rank 5 of 6, outside the top half; also the group cap of 3 is full, so no swap is added. Not swapped for INOXGREEN (rank 1, override) or WAAREEENER (rank 2) only because of the cap; the manager can swap SUZLON for either, and INOXGREEN would carry its OVERRIDE banner on every line.

## 4. D-items
- **CUMMINSIND `ebitda_margin` R, label sector-wide** (3 of 3 peers fell: KIRLOSENG -4.8 pp, TATAPOWER -2.5 pp, POWERICA -0.6 pp; peer median 15.1% vs 20.4% a year ago). Rule fired: "one core KPI R" -> HOLD-REVIEW (card). Question: same fall across the group: hold the call, or treat as the sector's cycle? Not resolved here. (Caveat: CUMMINSIND's fall of -6.6 pp is the largest.)
No other D-item: `powergen_segment_growth` is company-specific and `dc_share_powergen_orders` is cannot label (not D-items).
