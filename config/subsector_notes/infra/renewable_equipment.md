# Sub-sector note: Renewable equipment (wind turbines, solar modules and cells, O&M)

Portfolio: Infra (SCTR_0005). Sub-sector id: `renewable_equipment`. Cycle: 2026Q4 (setup quarter). Business type: policy_protected_manufacturer. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (10): EMMVEE, INOXGREEN, INOXWIND, PREMIERENE, SAATVIKGL, SUZLON, SWSOLAR, UTLSOLAR, VIKRAMSOLR, WAAREEENER. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Makers of wind turbines and solar modules and cells, selling into a market protected by ALMM lists and duties, plus some exports. Margin depends on module price, policy support and capacity utilisation. Source: LEARN_infra_analysis.md 3.6.

## 2. The KPIs that matter, and why
- Order book (GW or MW) and customer mix (config).
- Execution: MW delivered or commissioned vs guidance (config).
- Manufacturing capacity and backward integration on schedule (config).
- EBITDA margin vs guidance and its normalised level; how much rests on policy (config; LEARN 3.6).
- Receivables and working-capital days (config).

## 3. The cycle
- Drivers and phase reading: Domestic demand from tenders, ALMM and duty changes, US tariffs and credits, global module prices, industry capacity additions. Phase read (proposed): peak when margins sit above management's own 'normalised' level, industry capacity is rising fast and the P/E is low on earnings far above the 5-year average. Policy dependence is the first question (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA (default `policy_protected_manufacturer`).
- Cross-check: P/E on 5-year average EPS; margin with and without the protection from the deck (default).
- What not to use, and why: P/E LTM on peak margins (protection can be withdrawn); P/B (default). A low P/E here is a warning, not a bargain (LEARN 3.6).
- Adjustment from the default: Default kept.
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): 5.69x to 189.08x, median 14.61x, n=9 (EMMVEE, INOXGREEN, INOXWIND, PREMIERENE, SAATVIKGL, SUZLON, UTLSOLAR, VIKRAMSOLR, WAAREEENER)
  - P/E on 5-year average EPS: 37.05x to 217.42x, median 51.27x, n=8 (EMMVEE, INOXGREEN, PREMIERENE, SAATVIKGL, SUZLON, UTLSOLAR, VIKRAMSOLR, WAAREEENER)
  - P/E (LTM): 13.30x to 33.71x, median 22.00x, n=10 (EMMVEE, INOXGREEN, INOXWIND, PREMIERENE, SAATVIKGL, SUZLON, SWSOLAR, UTLSOLAR, VIKRAMSOLR, WAAREEENER)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Order book and execution vs guidance; (2) EBITDA margin vs normalised level; (3) Share of margin from policy (from the deck); (4) Receivable days.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; several names are recent listings with short history (5-year EPS may be missing).

## 6. Red flags and traps
- Margin that rests on a policy end date.
- Low P/E at peak earnings.
- Industry cell and module capacity growing faster than demand.
- Policy incentive counted as core margin (LEARN 3.6: Waaree, US incentive).

## 7. Hypothesis template
> [Company] earns [x]% margin against a normalised [y]%; the price already assumes normalisation (P/E on 5-year average EPS [z]x). It holds if margin stays above [y] as industry capacity grows; it breaks on a policy change or if margin falls below normalised. (LEARN 3.6 frame)

## 8. Macro to watch
- MNRE monthly capacity additions
- ALMM list changes (MNRE orders)
- Module and cell price trend (industry price trackers; name the publisher)
- US and EU trade actions on solar (USTR/USITC, EU notices)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Suzlon margin 14.8% against 18.6% a year ago, with 16.5-17% called normalised; Waaree margin down over five quarters (LEARN 3.6; evidence files; Q2 FY27).
- Sub-sector median forward P/E 11.7x, the lowest in Infra (LEARN section 2). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.
