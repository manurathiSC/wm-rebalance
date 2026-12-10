# Sub-sector note: Renewable power producers (IPPs)

Portfolio: Infra (SCTR_0005). Sub-sector id: `renewable_ipp`. Cycle: 2026Q4 (setup quarter). Business type: contracted_cash_flow. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (7): ACMESOLAR, ADANIGREEN, CLEANMAX, JNPR, KPIGREEN, NTPCGREEN, SEITINVIT. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Build solar, wind and hybrid plants and sell the power under about 25-year PPAs, mostly won in SECI or NTPC auctions, or to commercial and industrial buyers. Revenue is capacity x CUF x tariff. Source: LEARN_infra_analysis.md section 3.3.

## 2. The KPIs that matter, and why
- Operational capacity and additions: GW operating vs the FY guide (config).
- Contracted pipeline: GW with PPA/PSA signed vs awarded but unsigned (config; LEARN 3.3: an auction win is not a contract until signed).
- CUF vs prior year, weather-adjusted where disclosed (config).
- Leverage: net debt / EBITDA and refinancing (config); the price depends on funding the pipeline.
- Grid connection timing: before connection, sales may not cover depreciation (LEARN 3.3, NTPC Green).

## 3. The cycle
- Drivers and phase reading: Tender volumes, PPA signing, module and equipment prices, grid connection and transmission readiness, curtailment, interest rates. Phase read (proposed): build phase while capacity under construction is large and earnings are below the cost of capital; mature phase when operating GW earn RoE above the cost of equity. Unsigned PSAs and curtailment are the main risks; check both every quarter (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA (business-type default `contracted_cash_flow`: distribution yield, EV/EBITDA; yield does not apply here, as these are growth companies that do not distribute much cash).
- Cross-check: NAV or DCF of the contracts; remaining PPA life (default). P/B against RoE as a sanity check: RoE below cost of equity means the price is a bet on pipeline RoE (LEARN 3.3).
- What not to use, and why: P/E, because depreciation and early-stage interest distort earnings (default); LEARN 3.3 shows P/E of about 112-114x for the two largest names, which needs about 33% EPS growth for ten years (d).
- Adjustment from the default: Default kept; distribution yield dropped from the primary since these names do not distribute (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): 12.60x to 72.92x, median 33.47x, n=5 (ACMESOLAR, ADANIGREEN, CLEANMAX, KPIGREEN, NTPCGREEN)
  - P/B: 1.99x to 10.52x, median 3.81x, n=6 (ACMESOLAR, ADANIGREEN, CLEANMAX, JNPR, KPIGREEN, NTPCGREEN)
  - P/E (LTM): 14.02x to 113.95x, median 86.00x, n=5 (ACMESOLAR, ADANIGREEN, CLEANMAX, KPIGREEN, NTPCGREEN)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Signed-PPA share of the pipeline (not awarded); (2) Operational GW added vs the FY guide; (3) CUF vs prior year; (4) Net debt / EBITDA.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility (most names here are `blocked` in `candidate_status.csv`); a deck or call must exist for the pipeline facts.

## 6. Red flags and traps
- Awarded capacity counted as contracted.
- Curtailment and unsigned PSAs.
- No NTPC Green deck, call or broker report in our sources at the time of LEARN (3.3), so operating GW, CUF and signed pipeline were missing.
- Low P/E can come from one-time gains; check EBITDA.

## 7. Hypothesis template
> [IPP] adds [X GW] a year with [Y]% of the pipeline under signed PPAs; the price needs about [z]% EPS growth for ten years. It breaks if signed capacity lags awards, curtailment rises, or grid connection slips. (LEARN 3.3 frame)

## 8. Macro to watch
- MNRE monthly renewable capacity additions (MNRE physical progress report)
- SECI and NTPC tenders awarded vs PPAs signed (SECI/NTPC tender portals)
- Solar module prices (industry price trackers; name the publisher when used)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Gap: no NTPC Green deck, call or broker report in the sources used for LEARN (section 3.3, 9-Dec-26). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
