# Infra / group `generation`: ranking, shortlist, D-items, Q2FY27 (cycle 2026Q4)

Sources: pack `cycles/2026Q4/review/packs/infra/generation.md` (2026-12-12); see `generation_view.md` for page sources. Valuation is shown beside the rank as context only, never a mark, never a rank input.

## 1. Ranking on fundamentals
Rule: note s.5 order (proposed, not approved): commissioning vs FY target, availability vs normative, regulated equity growth / contracted share, receivable days. Many of these cells are `not_disclosed` for peers, so ranks lean on what is disclosed: commissioning and pipeline, availability, then the peer P&L (revenue, margin, PAT YoY). Judgement ranks, low data; no cross-basis arithmetic. Left out: JPPOWER, JSWENERGY, RPOWER, SJVN, VEDPOWER, CLEANMAX, JNPR, KPIGREEN, NTPCGREEN, SEITINVIT (all BLOCKED, banners in view file).

### power_generation (6 ranked; top half = 3)
Main valuation method per note: P/B for regulated PSUs, EV/EBITDA for private producers; cross-check P/E on 5-year average EPS. Valuation date 2026-12-02.
| rank | ticker | basis for rank | P/B | EV/EBITDA | P/E 5y avg EPS |
|---|---|---|---|---|---|
| 1 | NHPC | 7.2 GW, Subansiri 1,250 MW commissioned, 3.7 GW guided additions; PAF 92.24%; 51 receivable days; PAT +36.0% (d), revenue +33.2% | 1.93 | 32.55 OUTLIER | 23.25 |
| 2 | ADANIPOWER | 63.9% (d) of operating capacity under construction; availability 93% (H1); revenue +44.5%, margin +4.0 pp, PAT +141.5% (reported); fuel cost +41.8% with six-month lag; receivables not disclosed | 5.98 OUTLIER | 28.35 | 31.07 |
| 3 | TATAPOWER | +539 MW Q2; availability 95% (one plant); regulated equity disclosed; revenue +26.3%, PAT +32.7%, margin -2.5 pp | 2.62 | 16.93 | 29.98 |
| 4 | TORNTPOWER | 4.5 GW under installation; PAF not found; revenue +24.5%, PAT +12.9%, margin -1.4 pp | 3.10 | 16.47 | 26.31 |
| 5 | NTPC (held, HOLD-REVIEW) | FY27 addition guide cut 9.5 to about 8 GW; coal PLF 73.53%; standalone adj PAT -15.4% (d), consolidated +40.7%; receivables not disclosed | 1.60 (out of range, holding company) | 10.35 (out) | 15.43 (out) |
| 6 | CESC | no FY guide in pack; PLF 90.4% (one plant); revenue +6.5%, PAT -2.2%, margin -1.6 pp; receivables Rs 3,178 cr, +31.5% (d) since Mar-26 | 1.34 | 9.78 | 11.98 |

NTPC vs CESC (5 vs 6) is close; NTPC ahead only because its growth and consolidated profit are stronger, while its own marks are weaker. Low confidence.

### renewable_ipp (2 ranked; top half = 1; no holding)
Main method per note: EV/EBITDA; cross-check P/B. Valuation date 2026-12-02.
| rank | ticker | basis | EV/EBITDA | P/B |
|---|---|---|---|---|
| 1 | ACMESOLAR | 87% of portfolio under signed PPAs (7.3 GW); CUF 27.8% vs 24.1%; net debt/EBITDA 3.6x (operational basis); EBITDA +63.7% (d) | 33.47 | 6.05 |
| 2 | ADANIGREEN | 20.8 GW operating; pipeline, CUF, leverage `not_disclosed`; EBITDA +41% (H1, basis differs); PAT +16.0% | 42.35 | 10.52 OUTLIER |

## 2. Weakest holding per sub-sector
- power_generation: **NTPC** (card, HOLD-REVIEW): R on capacity_gw (guide cut), R on pat (standalone adjusted PAT down two quarters), plus R on capacity_added_h1, renewable_connectivity_pct and standalone EBITDA/PAT; G on generation, coal PLF H1, disincentive.
- renewable_ipp: no holding. Candidates are measured against the group's weakest holding, NTPC.

## 3. Shortlist (max 3 per group, max 2 per sub-sector)
Funnel defaults: ADANIPOWER, NHPC (power_generation), ACMESOLAR, ADANIGREEN (renewable_ipp).
| ticker | sub-sector | status | own rank | vs_weakest | reason |
|---|---|---|---|---|---|
| NHPC | power_generation | eligible | 2 -> rank 1 of 6 (top half) | NTPC | Kept. Best disclosed commissioning and availability; PAT +36.0% vs NTPC standalone -15.4% (d). |
| ADANIPOWER | power_generation | eligible | rank 2 of 6 (top half) | NTPC | Kept. Strongest growth and margin; fuel pass-through lag and merchant share to test. |
| ACMESOLAR | renewable_ipp | eligible | rank 1 of 2 (top half) | NTPC | Kept. Only renewable name with signed-PPA share (87%), CUF and leverage disclosed; the sub-sector has no holding. |

Dropped: **ADANIGREEN** (default): rank 2 of 2, outside the top half (1); contracted pipeline, CUF and leverage `not_disclosed`. No other eligible renewable name (rest blocked). **TATAPOWER** (rank 3, eligible, not a default) is the next best, left out only because the group cap of 3 is full.

## 4. D-items
None. NTPC's R marks on shared KPIs: capacity_gw (cannot label), pat (company-specific). Only sector-wide labels make D-items.
Notes (not D-items): capacity_gw R, plant_availability_plf A and regulated_equity A are `cannot label` (peer bases or guidance missing). HOLD-REVIEW rule line "one core KPI R" rests on capacity_gw, which is unlabelled.
