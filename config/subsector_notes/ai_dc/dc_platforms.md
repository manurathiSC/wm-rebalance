# AI & DC sub-sector note: dc_platforms (Data-centre platforms: operators, developers, landlords)

Status: draft for S1 approval. Lasting note, not this quarter's verdict. No weights. Judgements marked (proposed) need the manager. Source for layer scope and KPIs: `config/sectors/ai_dc.yaml` layers.dc_platforms. Theme rules: same file, theme_fit.

Members: ANANTRAJ (held), ADANIENT, RELIANCE, LODHA (override banner below). Leads under review: ESDS (listed in compute_it in the universe), RAILTEL. BHARTIARTL (Nxtra) sits in connectivity.
- LODHA: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_top100 0.73 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. (candidate_status.csv)

## 1. What it is and how it makes money
- Companies that own or build data-centre capacity and rent it out (colocation, cloud). Revenue is rent per MW plus power and services, under multi-year contracts.
- In India most members are holding companies or developers where DC is one arm (Anant Raj, Reliance, Adani, Lodha). Judge the DC arm on its own numbers; the Realty Tracker judges the housing business (ai_dc.yaml nudge).
- Example: Anant Raj's DC and cloud revenue is Rs 115.41 cr, 17.4% of Q2 FY27 revenue (d), with 28 MW IT load live (deck p.8, p.10; profile ANANTRAJ, 28-Oct-26).

## 2. The KPIs that matter
From ai_dc.yaml (dc_platforms.kpis):
1. DC capacity: MW operational / under construction / planned, and additions against the stated plan.
2. Contracted or pre-leased MW, with named customers. Announced MW is not contracted MW.
3. DC revenue and EBITDA, and rent per MW, where disclosed.
4. Capex per MW and how it is funded (equity, JV, debt).
5. Theme-fit tier (theme_fit in the config): pure_play, high, medium, low, on MW or DC revenue share.
Why: price follows MW delivered on time. Dates slip (LEARN_ai_dc_analysis.md section 5.1: Anant Raj 63 MW moved from Dec-26 to end-FY27).

## 3. The cycle
- Drivers: hyperscaler and AI demand for capacity; power and land availability; state policy; funding cost.
- Reading the phase: MW contracted vs MW built vs MW planned; are pre-leasing and commissioning keeping pace with the plan (proposed).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default (`config/business_types.yaml`): rent_owner / contracted_cash_flow (NAV, distribution or EV/EBITDA on contracts). Members are mostly holding companies or developers, so the holding_company overlay applies: sum of the parts, not one group multiple.
- **Main method (proposed):** sum of the parts. Value the DC arm on contracted MW (DCF of contracted rent, or EV per contracted MW against build cost); value the rest with its own yardstick (realty: NAV, see the Realty note). Reason: group P/E mixes unlike businesses (overlay rule).
- **Cross-check (proposed):** implied DC value = market price minus value of the non-DC parts, compared with the DC business's MW and revenue (LEARN_ai_dc_analysis.md section 4).
- **Not used:** group P/E or P/E on 5-year average EPS (holding_company overlay); P/B; EV/EBITDA on group numbers as a DC measure (inventory and non-DC income distort it).
- **Normal range:** current peer range (d), market cap 2-Dec-26, group level, not DC-only: EV/EBITDA TTM 16.22x-28.46x, n=4 (ADANIENT, ANANTRAJ, LODHA, RELIANCE). P/E LTM 22.80x-62.26x, n=4. Source `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Historical range: no history yet. There is no DC-only range yet.
- Profile valuation sections for ANANTRAJ are TO_BE_SET; this note does not set them.

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) contracted plus operational MW, (2) delivery against the stated MW plan, (3) DC revenue and EBITDA where disclosed, (4) funding of the capex plan.
- Valuation (implied DC value) is shown beside the ranking, never as a mark.
- Filters: theme-fit tier (holdings must be medium or better); liquidity and model eligibility from `candidate_status.csv`; overrides shown as banners.

## 6. Red flags and traps
- Announced or planned MW counted as contracted.
- Schedule slips repeated (LEARN section 5.1: Anant Raj, Techno, L&T capacity conflicts across documents).
- Funding the build with debt or equity dilution; capex per MW rising.
- DC revenue mixed with other segments, or "DC" meaning direct current (evidence_grades rule).
- A demerger or listing story (Anant Raj's Ashok Cloud scheme, NOCs awaited, deck p.10) changing what the holder owns.

## 7. Hypothesis template
"[Company]'s DC arm has [x] MW live and [y] MW contracted; the price implies about Rs [z] a share for DC against a broker DCF of Rs [w]. The thesis holds if [target MW] is live by [date] with named tenants. It breaks on another slip, funding stress, or no contracted MW disclosed again." (LEARN_ai_dc_analysis.md section 5.1)

## 8. Macro to watch
- India DC capacity and additions in MW: JLL, CBRE, Colliers India data-centre reports (ai_dc.yaml).
- Hyperscaler India-region announcements (company press releases).
- State DC policies on land and power tariff (state government notifications).

## 9. What changed this quarter
Dec-26 is the setup quarter; this note has no prior version.
- Anant Raj DC revenue Rs 115.41 cr in Q2 FY27; 28 MW live; 63 MW target by end-FY27 (deck p.8, p.10, 28-Oct-26).
- Anant Raj fell 24.7% between 17-Sep and 3-Dec on DC plan delays (LEARN_ai_dc_analysis.md section 1, from returns_SCNM_0027.csv).
