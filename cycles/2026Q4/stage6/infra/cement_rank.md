# Infra (SCTR_0005) / cement: ranking, weakest holding, shortlist, D-items. Q2FY27, cycle 2026Q4

Inputs: `cement_view.md` (same folder) and the pack `cycles/2026Q4/review/packs/infra/cement.md`. (d) = computed here. No weights are suggested.

## 1. Ranking on fundamentals, sub-sector cement

Rule: the note's section 5 rule, **proposed, not approved** ((1) volume growth vs industry; (2) EBITDA per tonne vs same quarter last year; (3) cost per tonne trend; (4) net debt / EBITDA). Used here:
- Criterion 1: Q2FY27 YoY volume growth as printed (bases differ: JKCEMENT grey+white, SHREECEM and INDIACEM domestic, JSWCEMENT total, the override name cement+clinker).
- Criterion 2: EBITDA margin change YoY in pp (peer P&L, pack workbook 2), used for every name because a year-ago EBITDA/t is printed for only 6 names. It is a proxy for EBITDA/t, not the same item.
- Criteria 3 and 4 are not used: cost per tonne has no prior period on peer rows, and net debt / EBITDA has mixed bases and missing comparators (see the view). Net debt direction is shown in the view, not scored.
- Method: rank on 1 and on 2 (ties share the average rank); order by the sum, lowest first. Indicative only, bases differ; no rank is claimed across a gap of 1 to 2 places.
Left out: GRASIM (holding company, kept out of rankings as the pack marks it; its cement rows repeat UltraTech's); ACC (no KPI rows yet, profile pending a rebuild; P&L only: margin -7.1 pp, revenue -5.3% YoY); AMBUJACEM is ranked last on criterion 1 because only a volume level (16.5 MnT) is in the pack, no growth rate (no data, not a judgement). No peer is blocked. STARCEMENT ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.49 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. is ranked (override names are included in the peer ranges).

Valuation sits beside the rank, as context only (never a mark, never moves a rank). Main method EV/EBITDA (TTM) with cross-check P/E on 5-year average EPS (note section 4; EV per tonne not computed, capacity not in valuation inputs). Source: pack workbook 3, market cap 2026-12-02. n/m = not meaningful.

| fundamentals rank | ticker | vol YoY (rank) | margin pp YoY (rank) | sum | EV/EBITDA TTM | P/E on 5y avg EPS | status |
|---|---|---|---|---|---|---|---|
| 1 | INDIACEM | +16.2% (4) | +5.3 (1) | 5 | n/m | n/m | eligible |
| 2 | JKCEMENT | +19% (2) | -1.2 (4) | 6 | 28.23x | 56.76x | eligible |
| 3 | ULTRACEMCO (held) | +12.9% (5) | +0.2 (2) | 7 | 21.62x | 55.47x | held |
| 4 | SHREECEM | +17.8% (3) | -3.3 (5) | 8 | 47.47x | 53.48x | eligible |
| 5 | JSWCEMENT | +26.1% (1) | -4.2 (8) | 9 | n/m | 142.70x | eligible |
| 6 | NUVOCO | +9% (6.5) | -0.3 (3) | 9.5 | 18.81x | 75.09x | eligible |
| 7 | RAMCOCEM | +9% (6.5) | -4.1 (6.5) | 13 | 33.16x | 46.34x | eligible |
| 8 | JKLAKSHMI | +5% (9) | -4.1 (6.5) | 15.5 | 11.63x | 15.49x | eligible |
| 9 | BIRLACORPN | +7% (8) | -4.4 (9) | 17 | 8.78x | 17.76x | eligible |
| 10 | STARCEMENT ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.49 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. | +2% (11) | -5.0 (10) | 21 | 12.97x | 25.95x | override |
| 11 | DALBHARAT | +3% (10) | -6.6 (12) | 22 | 17.64x | 26.72x | eligible |
| 12 | AMBUJACEM | no growth rate (12) | -5.4 (11) | 23 | 34.37x | n/m | eligible |
| not ranked | GRASIM (holding co.) | +12.9% | +0.2 | n/a | 10.39x (out of range) | 35.60x (out of range) | eligible |
| not ranked | ACC (no KPI rows) | n/a | -7.1 | n/a | 12.36x | n/m | eligible |

Peer ranges used as context (pack, n as shown there): EV/EBITDA 8.78x to 47.47x, median 18.81x (n=11); P/E on 5-year average EPS 15.49x to 142.70x, median 49.91x (n=10). GRASIM is outside both ranges.
Caution: INDIACEM's top rank comes from a low base (margin 7.3% a year ago, 12.6% now) and its net debt rose 25.2% (d) since Mar-26; JSWCEMENT's volume includes new grinding capacity; ranks 1 to 3 are within 2 sum points.

## 2. Weakest holding per sub-sector
- cement: **ULTRACEMCO** (the only holding). From the card marks (not price): no R mark; core marks G 2, A 4. The weakest lines are A marks on EBITDA per tonne (Rs 974 against a Q1 guide that implied about Rs 1,060 or more), net debt (+41.6% since Mar-26) and realisation and cost per tonne (fuel +12% QoQ). The card's checker verdict in the pack is fail (3 issues): not resolved here.

## 3. Shortlist for wave-2 cards (max 3 per group, max 2 per sub-sector; one sub-sector, so max 2)
Funnel default: NUVOCO, GRASIM. Both are measured against ULTRACEMCO (the weakest holding).

| ticker | sub-sector | status | vs weakest | reason |
|---|---|---|---|---|
| NUVOCO | cement | eligible (kept from funnel default) | ULTRACEMCO | Funnel rank 1 (score 60.5). Fundamentals rank 6: volume +9%, margin about flat YoY (-0.3 pp, vs the group median -2.8 pp); EBITDA/t, utilisation and realisation are not_disclosed, so its card must read the deck. |
| JKCEMENT | cement | eligible (swapped in for GRASIM) | ULTRACEMCO | Funnel rank 6. Fundamentals rank 2: volume +19% vs UltraTech +12.9% and EBITDA per tonne Rs 852 (standalone) in a group where margin fell. Different bases (grey+white, standalone), so the card must test it. |

Dropped from the funnel default: GRASIM: a holding company valued in parts, kept out of rankings (design 7a), and its cement rows are the same figures as UltraTech's (974 Rs/t, +12.9%, 5,176 Rs/t, 4.6 mtpa), so it is not an independent peer.
Not shortlisted: STARCEMENT ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.49 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. was not a default and ranks 10th; no blocked name is in the group.

## 4. D-items
None. The card's call is HOLD because no core KPI is R. The only KPI labelled sector-wide is net_debt (A); the card's net-debt trigger is a REVIEW trigger (not EXIT or HOLD-REVIEW) and the card itself says no EXIT trigger rests on a shared KPI. Flagged for the manager in view question 1: the net-debt rise is the group's pattern, so the REVIEW trigger on net debt (card trigger 2) would fire on sector-wide movement. Labels `mixed` (ebitda_per_tonne) and `cannot label` (capacity_utilisation, realisation_cost_per_tonne) are also not triggers or the basis of the HOLD, so they are not listed as D-items.
