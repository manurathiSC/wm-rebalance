# KRT: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (not posted); broker (none this quarter)

**Knowledge Realty Trust**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/KRT/`.

- **realty** (SCTR_0010): held, start weight 6.87%; sub-sector **Office REITs** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs  cr; rank (trading universe) 209; GICS Office REITs; last results .

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 |  |  |  |  |  |  |  |  |  |
| 2023 |  |  |  |  |  |  |  |  |  |
| 2024 |  |  |  |  |  |  |  |  |  |
| 2025 |  |  |  |  |  |  |  |  |  |
| 2026 |  |  |  |  |  |  |  |  |  |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income ; 1y / 3y TTM NI CAGR  / ; quality comment: none
- Net debt: blank: not in rebal_data_bank (trusts are not covered). Trust: IR numbers: use the IR databook's net debt / LTV with its date.
- P/B ; P/E  vs GICS industry-group (group n/a) median : a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y  / 
- Estimates: FY1 revenue growth ; FY1 / FY2 EPS growth  / 
- Price: close ; change 1m / 3m / 6m / 1y % / % / % / %; distance from 52-week high %
- Shareholding 2026-11-20 vs 2026-08-31: promoter 53.52% (-25.03 pp), MF 12.07% (10.99 pp), FII 3.22% (2.23 pp), pledged n/a%
- Street:  recommendations, buy ratio  (3m ago )
- Quant percentiles: quality , STG , LTG 47.1025, value , RS 1y , momentum ; bottom-quintile: quality [cutoff: 0.98185, got: nan], stg [cutoff: 1.1653, got: nan], value [cutoff: 0.49325, got: nan], rs1yr [cutoff: 0.7344, got: nan], momentum [cutoff: 0.70165, got: nan], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |

Fail comment: sdp_gt100 [cutoff: 0.2, got: nan],    liq_perc_days [cutoff: 90, got: 89.8305, r: liq_perc_days],  . All checks failing (incl. soft): sdp_gt100 [cutoff: 0.2, got: nan],    roe [cutoff: 5.52644, got: nan], sdp [cutoff: 0.2, got: nan],  net_income_1y_cagr [cutoff: -28.9608, got: nan], net_income_3y_cagr [cutoff: -9.78537, got: nan], fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y [cutoff: 74.0258, got: nan], fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan], pe [cutoff: 92.6869, got: nan], pe_dist_median [cutoff: 2.80839, got: nan],  liq_perc_days [cutoff: 90, got: 89.8305, r: liq_perc_days], quality_score [cutoff: 0.98185, got: nan], stg_score [cutoff: 1.1653, got: nan], value_score [cutoff: 0.49325, got: nan], rs1yr_score [cutoff: 0.7344, got: nan], momentum_score [cutoff: 0.70165, got: nan], .
Liquidity: avg Rs 36.5988 cr/day; % days 89.8305; one-mil % 0.2732; max 4.5394.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/KRT/quarterly.csv` <- https://www.screener.in/company/KRT/ (standalone, pulled 2026-12-09). Check vs workbook net income: **no workbook series** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Mar 2025 | 0.0 |  | -2.0 |  | 0.0 | -2.0 | -2.0 |  |
| Jun 2025 | 0.0 |  | -1.0 |  | 0.0 | -1.0 | -1.0 |  |
| Sep 2025 | 0.0 |  | -20.0 |  | 1138.0 | 1116.0 | 1116.0 | 2.52 |
| Dec 2025 | 0.0 |  | -11.0 |  | 788.0 | 722.0 | 721.0 | 1.63 |
| Mar 2026 | 0.0 |  | -10.0 |  | 635.0 | 555.0 | 554.0 | 1.25 |
| Jun 2026 | 0.0 |  | -11.0 |  | 569.0 | 477.0 | 476.0 | 1.07 |
| Sep 2026 | 0.0 |  | -11.0 |  | 600.0 | 494.0 | 493.0 | 1.11 |

## 3. Return since the last rebalance

- realty: -1.9% (2026-09-16 -> 2026-12-03); vs benchmark -17.9 pp; contribution -0.13 pp; peers (4) -4.1%; sub-sector -20.1 pp; stock-specific 2.2 pp  [source: realty_tracker\rebalance_2026Q4\data\returns_SCTR_0010.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/KRT/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (not posted). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS NA** (previous NA at 2026-09-07); NA: mgs, rss, bos, brs, nps, nns; caps: No data available in any source (concall, broker, news) — all six dimensions NA; composite score cannot be computed.; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score found for KRT

**RSS (risks from the call): NA** (previous NA)
- no concall score found for KRT

**BOS (brokers' opinion): NA** (previous NA)
- no broker score found for KRT

**BRS (brokers' risks): NA** (previous NA)
- no broker score found for KRT

**NPS (news positives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

**NNS (news negatives): NA** (previous NA)
- news_source has no usable content for this unit — scored NA without an LLM call

## 6. Broker reports (S3 `aiBrokerReport_output/KRT/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
Q1FY27 reports (for TP changes): BOB Capital Markets: Hold TP 122

## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/KRT/Q2FY27/PPT_KRT_Q2FY27_1c266201ad8a288bc3d40685.json` (20 pages; original https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=72fa92c7-cca8-4263-9a13-97c2caf0373e.pdf). Check the deck type on the cover before citing it as results.
- p3 [strategic_overview]: Market Outlook positions demand-versus-supply dynamics as the primary driver for near-term revenue and margin outcomes, implying management will link leasing/occupancy trends directly to rent and operating leverage. By framing the section this way the company signals that weaker demand would exert simultaneous pressure on occupancy and effective rents (compressing margins), whereas constrained new supply would support pricing and margin resilience. The prominent image of Kosmo One, Chennai suggests a focus on office real estate fundamentals and indicates subsequent slides will likely present l
- p4 [operating_metrics]: India's GCC demand is anchored to a near-term absorption ramp — gross absorption rises from 37 msf in CY20 to 83 msf in CY25 and is projected at 99 msf by CY28P, indicating a multi-year recovery from the COVID trough that is driving record space requirements. The demand trajectory is supported by structural drivers: 125+ new GCC entrants per year (versus ~60 a decade ago) plus a forecasted 1–1.4 mn new jobs by 2031, which management links to a GCC headcount of 3.3–3.7 mn and an incremental 150–170 msf demand over the next five years. The combination of faster entrant growth and sizable job cre
- p6 [strategic_overview]: Knowledge Realty Trust's portfolio is heavily concentrated in top Indian metros — notably Mumbai (33%), Bengaluru (32%) and Hyderabad (31%) — which supports a large reported gross asset value of ₹69k Cr despite a smaller market cap of ₹50k Cr, indicating a material market valuation gap or potential upside. The REIT's scale (29 Grade-A assets, 46 msf across 6 cities) combined with a conservative 18% LTV suggests balance-sheet flexibility to monetize or reinvest assets, and the fact that 95% of GAV sits in best-performing markets reinforces the stability of cash flows underpinning that valuation
  - table 'Scale metrics' (): Metric | Value :: GRADE-A ASSETS | 29; CITIES | 6; TOTAL LEASABLE AREA(2) | 46 msf
  - table 'Financial strength metrics' (): Metric | Value :: GROSS ASSET VALUE(4) | ₹69k Cr; MARKET CAP(5) | ₹50k Cr; LTV | 18%
- p7 [strategic_overview]: Knowledge Realty Trust's portfolio is broadly balanced across its three core markets—Mumbai (33%), Hyderabad (31%) and Bengaluru (32%)—with the donut showing a GAV of ₹69k Cr split evenly but each market offering distinct drivers. Mumbai combines high-concentration assets (90% in Central Mumbai & BKC) with an occupancy ramp to 89–95% since Mar'26, implying near-term income growth, whereas Hyderabad's 86% concentration in HITEC City and a core market rent range of ₹120–140 (vs ₹82 in-place) point to meaningful rental reversion upside. Bengaluru, while similar in GAV share, has 58% of assets in 
- p8 [strategic_overview]: Knowledge Realty Trust's tenant mix is concentrated in higher-value occupiers — 46% GCCs and 32% front-office tenants — while traditional IT services are absent from the top 10, implying demand is skewed toward R&D, analytics and client-facing headquarters rather than legacy outsourcing. That composition aligns with management's view that AI automates routine work and increases the value of strategic roles, supporting KRT's positioning in high-quality assets that attract top-tier occupiers. The lack of traditional IT-services exposure reduces near-term vulnerability to automation-driven job sh
  - table 'Who occupies our space' (): Value | Label | Description :: 46% | GCC(1) | R&D, engineering, analytics and AI hubs of global firms; 32% | Front Office(1) | Client-facing, decision-making headquarters; Zero | Traditional IT Services companies in Top 10 tenants(2) | 
- p10 [operating_metrics]: Knowledge Realty Trust's Mumbai portfolio delivered a meaningful occupancy lift — the slide shows occupancy rising from 89% in Mar'26 to 95% in Sep'26 (an annotated +600 bps) while select assets posted outsized gains (e.g., Prima Bay +1200 bps to 100%), implying operational momentum concentrated in targeted re-leases. That momentum translated into economics on re-leasing: management highlights a 28% spread achieved on 0.6 msf re-released/renewed in H1 FY27, which supports the slide's stated 31% average future MTM upside for Mumbai. With 34% of rentals expiring through FY29, the combination of 
  - table 'SELECT MUMBAI ASSETS' (msf for sizes; bps for change; % for occupancy): Asset (size, location) | Occupancy (Mar'26) | Change | Occupancy (Sep'26) :: Prima Bay (0.8 msf, Powai) | 88% (Mar'26) | +1200 bps | 100% (Sep'26); One Unity Center (1.0 msf, Lower Parel) | 84% (Mar'26) | +1100 bps | 95% (Sep'26); One BKC (0.8 msf, BKC) | 87% (Mar'26) | +900 bps | 96% (Sep'26); One International Center (1.8 msf, Lower Parel) | 89% (Mar'26) | +700 bps | 96% (Sep'26)
  - table 'FUTURE MTM VISIBILITY' (): Metric | Value :: % Rentals expiring (till FY29) | 34%; Average Future MTM (till FY29) | 31%
- p11 [financial_data]: Knowledge Realty Trust (KRT) showed simultaneous improvement in occupancy and pricing — committed occupancy rose from 92% to 94% while in-place rent increased from ₹94 to ₹101 psf (+7%) — and NOI expanded 15% from ₹988 Cr to ₹1,140 Cr over the comparable periods. The shift from NIL to 29% fixed-rate debt marks a notable change in the capital structure's interest-rate profile and, paired with operating upsides, coincides with NAV per unit rising from 109 to 127 (+17%) and delivering 20% total unitholder returns. Together, the rent/occupancy gains and stronger NOI illustrate operating leverage t
  - table 'KRT key operating & financial metrics' (): Metric | From | To | Change / Note :: Committed Occupancy (Sep'25 - Sep'26) (by Value) | 92% | 94% | ; In-Place Rent (₹ psf) (Sep'25 - Sep'26) | 94 | 101 | +7%; NOI (₹ Cr) (Q2 FY26 - Q2 FY27) | 988 | 1,140 | +15%; Fixed Rate Debt (%) | NIL | 29% | ; Total Returns(1) |  | 20% | ; NAV (₹ p.u.) | 109 | 127 | +17%
- p12 [strategic_overview]: Sattva's Growth Outlook slide anchors future value to its campus-scale asset, Sattva Global City, Bengaluru, implying that leasing velocity and staged project deliveries will be the primary drivers translating physical scale into revenue and cash flow. The choice to present a completed campus photograph rather than financial tables suggests management is emphasizing asset quality and demand appeal; investors should therefore link occupancy and lease-up rates with near-term revenue conversion. To make the outlook actionable, watch for disclosure of leasing velocity, renewal rates and delivery t
- p13 [operating_metrics]: Knowledge Realty Trust shows a 25% realizable MTM opportunity through FY30 while expiries average 1.4 msf p.a., concentrating potential cashflow reversion in the near term. Volume expiries peak in FY29 at 1.5 msf, but the largest MTM percentage uplift occurs in FY28 (33%), signalling the biggest percentage reversion precedes the single largest expiry year. With base rentals expiring only 4%-7% per period, the sizeable MTM percentages (22%-33%) imply meaningful mark-to-market upside concentrated on a relatively small portion of the rent roll, supporting the feasibility of achieving the 25% targ
  - table 'Expiries and MTM by period' (%): Metric | H2 FY27 | FY28 | FY29 | FY30 :: Base Rentals Expiring (%) | 4% | 7% | 6% | 6%; MTM Potential (%) | 22% | 33% | 26% | 21%
- p14 [operating_metrics]: Knowledge Realty Trust's recent exits materially repriced rents across Bengaluru and Mumbai, with achieved rents exceeding previous contracted levels (e.g., Sattva 81 → 120 psf, +48%; One BKC 322 → 405 psf, +26%), implying meaningful mark-to-market upside per square foot and higher rental cashflow potential. The Bengaluru portfolio shows strong percentage uplifts (Sattva +48%, Exora +31%) anchored to leasing with corporate tenants (Leading Clinical Research Firm; Carl Zeiss, Amadeus, Ceragon), which supports a demand-driven repricing narrative rather than isolated tactical deals. In Mumbai the
  - table 'Sattva Knowledge Court | 56 ksf' (₹ psf): Metric | Value :: Previous Rent(1) (₹ psf) | 81; Rent Achieved (₹ psf) | 120; Change | 48%; Tenant | Leading Clinical Research Firm
  - table 'Exora Business Park | 152 ksf' (₹ psf): Metric | Value :: Previous Rent(1) (₹ psf) | 72; Rent Achieved (₹ psf) | 95; Change | 31%; Tenants | Carl Zeiss, Amadeus, Ceragon
- p15 [operating_metrics]: Knowledge Realty Trust's Hyderabad repricing program — covering 0.6 msf — delivered a 41% spread and about ₹43 psf of incremental rent, indicating re-leasing is driving meaningful upside to rental income. Asset-level moves are consistent and substantial: for example, Knowledge City (44 ksf) jumped from 83 to 159 psf (+92%), while Knowledge Park (42 ksf) rose from 127 to 170 psf (+33%), demonstrating the program is producing outsized uplifts in targeted assets. The combination of concentrated repricing area and fit-outs aimed at NOI-accretive adjacencies suggests the trust is extracting value t
- p16 [financial_data]: Knowledge Realty Trust projects NOI to nearly double from ₹4,048 Cr in FY2026 to ₹7,300–7,800 Cr by FY2031P, implying a 13%–14% CAGR with organic expansion (+₹2,261 Cr) supplying the larger share and inorganic additions (+₹1,000–1,500 Cr) providing the remainder. The organic growth mix is skewed toward contracted growth (₹1,300 Cr, 57%), with vacant lease-up (₹409 Cr, 18%), MTM potential (₹354 Cr, 16%) and new construction (₹198 Cr, 9%) making up the balance — a profile that supports near-term visibility while leaving upside from leasing and construction execution. Management highlights a debt
  - table 'Breakup' (₹ Cr): Breakup | Contracted Growth(1) | Vacant Lease-up | MTM Potential | New Construction(2) | Total :: Amount (₹ Cr) | 1,300 | 409 | 354 | 198 | 2,261; Contribution % | 57% | 18% | 16% | 9%
- p17 [pipeline_launches]: Knowledge Realty Trust's 32 msf Pan-India acquisition pipeline is anchored by 14.4 msf of sponsor-group assets while incremental ROFO (+ 6.7 msf) and third-party (+ 10.9 msf) additions together comprise the balance, showing the sponsor base plus sizeable external sourcing. That mix implies the sponsor portfolio provides execution stability and control, whereas the larger combined external contributions materially expand scale but raise integration and execution complexity. Management highlights visible, market-specific projects — Image Tower (Hyderabad, 1.6 msf), Sattva Texonic (Bengaluru, 1.9
  - table 'Acquisition Pipeline summary' (msf): Category | Area :: Pan-India Acquisition Pipeline | 32 msf; Sponsor Group Assets | 14.4 msf; ROFO Pipeline | + 6.7 msf; Third-Party Assets | + 10.9 msf
  - table 'Highlighted assets' (msf): Asset (Location) | Area :: Image Tower, Hyderabad | (1.6 msf); Sattva Texonic, Bengaluru | (1.9 msf); Sattva Verve, Pune | (0.7 msf); Sattva Knowledge City, Chennai | (2.7 msf)
- p18 [operating_metrics]: KRT's scale and pipeline underpin its compounding potential: as India’s largest REIT operating across 6 cities with a 32 msf acquisition pipeline, management is projecting a 13–14% NOI CAGR which implies meaningful organic and inorganic growth. The sponsorship structure — Blackstone ($1.4T AUM) alongside Sattva (80+ msf delivered, AAA CRISIL) — strengthens execution credibility and lowers execution risk for the planned acquisitions. Combined with a conservative reported LTV of 18%, the profile suggests KRT can pursue growth while keeping leverage moderate, supporting the claimed embedded 2/3rd
  - table 'India’s Largest & Most Geographically Diverse Office REIT' (): Figure | Description :: #1 | Largest Indian REIT(1); 6 cities | Most geographically diverse Indian office REIT
  - table 'Renowned Sponsors & Professional Management Team' (): Sponsor | Description :: Blackstone | World’s largest alternative asset manager; $1.4T AUM(2); SATTVA | India’s leading developer with AAA CRISIL rating; 80+ msf delivered
- p19 [other]: Knowledge Realty Trust's notes explicitly qualify the slides: rounding to the nearest decimal/integer and sourcing from CBRE, JLL, ANSR, Embark, Nasscom & Zinnov mean headline metrics should be treated as approximations and are tied to external market data. Page-level footnotes show area and timing drivers (e.g., Completed Area = 37 msf; multiple references to September 30, 2026 and November 19, 2026) and clarify that rents and re-leasing spreads are computed on gross rents including fit-out and car park rent, which raises the effective base for reported rental metrics. The disclosure that som

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

none

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- realty: sector config not ported yet; use the KPI table in `realty_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

