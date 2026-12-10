# BIRET: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (not posted); broker (none this quarter)

**Brookfield India Real Estate Trust**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/BIRET/`.

- **realty** (SCTR_0010): held, start weight 6.87%; sub-sector **Office REITs** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs  cr; rank (trading universe) 319; GICS Office REITs; last results .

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
- Shareholding 2026-11-20 vs 2026-08-31: promoter 19.37% (0.00 pp), MF 25.96% (0.54 pp), FII 10.24% (0.03 pp), pledged 17.44%
- Street:  recommendations, buy ratio  (3m ago )
- Quant percentiles: quality , STG , LTG , value , RS 1y , momentum ; bottom-quintile: quality [cutoff: 0.98185, got: nan], stg [cutoff: 1.1653, got: nan], ltg [cutoff: 0.638753, got: nan], value [cutoff: 0.49325, got: nan], rs1yr [cutoff: 0.7344, got: nan], momentum [cutoff: 0.70165, got: nan], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 1 |

Fail comment: sdp_gt100 [cutoff: 0.2, got: nan],  promoter_pledged [cutoff: 39.4469, got: 89.996], pledged_shareholding [cutoff: 17.1442, got: 17.4357],    . All checks failing (incl. soft): sdp_gt100 [cutoff: 0.2, got: nan],  sdp_smlcap [cutoff: 0.2, got: nan],  promoter_pledged [cutoff: 39.4469, got: 89.996], pledged_shareholding [cutoff: 17.1442, got: 17.4357],  roe [cutoff: 5.52644, got: nan], sdp [cutoff: 0.2, got: nan],  net_income_1y_cagr [cutoff: -28.9608, got: nan], net_income_3y_cagr [cutoff: -9.78537, got: nan], fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y [cutoff: 74.0258, got: nan], fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan], pe [cutoff: 92.6869, got: nan], pe_dist_median [cutoff: 2.80839, got: nan],  quality_score [cutoff: 0.98185, got: nan], stg_score [cutoff: 1.1653, got: nan], ltg_score [cutoff: 0.638753, got: nan], value_score [cutoff: 0.49325, got: nan], rs1yr_score [cutoff: 0.7344, got: nan], momentum_score [cutoff: 0.70165, got: nan], .
Liquidity: avg Rs 15.8281 cr/day; % days 93.2203; one-mil % 0.6318; max 2.15.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/BIRET/quarterly.csv` <- https://www.screener.in/company/BIRET/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **no workbook series** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 590.0 | 48.0 | 419.0 | 71.0 | 13.0 | 40.0 | 23.0 | 0.64 |
| Dec 2024 | 602.0 | 13.0 | 409.0 | 68.0 | 34.0 | 46.0 | 23.0 | 0.53 |
| Mar 2025 | 620.0 | 13.0 | 433.0 | 70.0 | 20.0 | 115.0 | 79.0 | 1.22 |
| Jun 2025 | 642.0 | 12.0 | 450.0 | 70.0 | 12.0 | 153.0 | 132.0 | 2.05 |
| Sep 2025 | 672.0 | 14.0 | 465.0 | 69.0 | 23.0 | 179.0 | 149.0 | 2.18 |
| Dec 2025 | 697.0 | 16.0 | 491.0 | 70.0 | 37.0 | 203.0 | 201.0 | 2.41 |
| Mar 2026 | 960.0 | 55.0 | 696.0 | 73.0 | 27.0 | 223.0 | 54.0 | 0.49 |
| Jun 2026 | 974.0 | 52.0 | 701.0 | 72.0 | 57.0 | 278.0 | 221.0 | 2.17 |
| Sep 2026 | 996.0 | 48.0 | 639.0 | 64.0 | 61.0 | 238.0 | 277.0 | 2.89 |

## 3. Return since the last rebalance

- realty: -8.2% (2026-09-16 -> 2026-12-03); vs benchmark -24.2 pp; contribution -0.56 pp; peers (4) -2.6%; sub-sector -18.5 pp; stock-specific -5.6 pp  [source: realty_tracker\rebalance_2026Q4\data\returns_SCTR_0010.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/BIRET/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (not posted). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.5** (previous 9.0 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score found for BIRET

**RSS (risks from the call): NA** (previous NA)
- no concall score found for BIRET

**BOS (brokers' opinion): NA** (previous NA)
- no broker score for BIRET in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous NA)
- no broker score for BIRET in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 8)
- Sep 23 article: Brookfield India Real Estate Trust (via Kairos Properties) acquired office units 501-503 and 601-604 in the Delphi building, Powai, for Rs 75.2 crore, lifting ownership from 80% to 86% GLA with completion targeted in Q3 FY2027 — a specific, named asset-level expansion
- The same coverage ties to a major Powai GCC development plan: Rs 9,000 crore to build ~2 million sq ft for a multinational bank with a 20-year lease, billed as Asia’s largest GCC and completing by 2029 — a credible, material long-term demand and visibility positive
- Both positive items clear the +0.2 margin filter (positivity ~0.95) and are company-specific; duplicate reporting on Sep 23 is treated as one underlying event per the rubric
- Oct 7 article on Brookfield’s logistics entry is group-level and not clearly an injection into the REIT; supportive context but not the primary driver of the score

**NNS (news negatives): 7** (previous 10)
- Oct 12 article: Morgan Stanley downgraded Brookfield India REIT from Equal-Weight to Underweight and cut the price target to Rs 330 from Rs 340 (margin −0.9), explicitly citing weak acquisition-led growth and leverage risks
- The downgrade is company-specific and could influence investor perception and cost of capital even without an operational incident
- Context in the same report notes YTD share decline of ~2.2% and contrasts with a broader ‘Buy’ median across brokers, framing this as a single-broker negative rather than a sector-wide or enforcement issue

## 6. Broker reports (S3 `aiBrokerReport_output/BIRET/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/BIRET/Q2FY27/PPT_BIRET_Q2FY27_a7e65833362596ff6954c8be.json` (38 pages; original https://files.brookfieldindiareit.in/Earnings_Presentation_6749851393.pdf). Check the deck type on the cover before citing it as results.
- p3 [operating_metrics]: Brookfield India REIT's operating portfolio (32.9 MSF) is delivering durable cashflow with high occupancy and long lease duration: a 93% committed occupancy (with ~31% YoY decline in vacancy) and a 6.9-year WALE underpin in-place rents of Rs 107 PSF (up 7%+ YoY). The combination of rent growth and high committed occupancy implies operating leverage and lower near-term vacancy risk, while a 6.9-year WALE supports rent visibility over the medium term. The portfolio is concentrated in national gateway clusters — notably 17 assets around Gurugram/Noida/New Delhi — complemented by sponsor pipeline 
- p4 [strategic_overview]: Brookfield India REIT's leasing momentum (gross leasing of 1.6 MSF plus 0.6 MSF early leasing) accompanies a rise in committed occupancy to 93% (▲3% YoY), which is translating into operating leverage as same-store NOI is up 8% YoY. That operational improvement is flowing through to distributions — DPU of Rs 5.70 per unit (▲9% YoY) with a 30% dividend share that management says represents over 2x growth YoY — supporting the stated objective of growing the dividend component. At the same time the REIT retains significant acquisition optionality (Rs 34 Billion dry powder at 32.5% LTV) and Rs 4,80
  - table 'Business Highlights (Metric / Performance)' (): Metric | Performance :: Leasing | Gross leasing of 1.6 MSF + 0.6 MSF early leasing(1); Committed occupancy at 93%, ▲3% YoY — Driven by strong leasing demand across product and tenant categories; Income and Distributions | Same store NOI ▲8% YoY — Driven by lease-up and contracted rent growth; DPU of Rs 5.70 per unit, ▲9% YoY; 30% share of dividends, representing over 2x growth YoY; Growth and Acquisitions | Dividend component in distributions slated to grow — Seven PAT generating entities to drive dividend growth; Rs 4,800 M in reserves for further upside; Robust pipeline of Sponsor assets for potential acquisitions — High-quality properties in top office markets; dry powder of Rs 34 Billion for future growth (at 3
  - table 'GRESB Ratings / Scores' (): Metric | Score / Note :: 5 Star Rating | For the fifth consecutive year; Development score | 100/100 — Global Sector Leader(2); Standing Investments score | 94.9/100 — Global Sector Leader
- p5 [operating_metrics]: Brookfield India REIT's Q2 FY2027 leasing combined 1,079,000 SF of new leasing and 525,000 SF of renewals to produce 1.6 MSF of gross leasing, with management highlighting a 16% spread. Renewals commanded a higher average rent (Rs 106 PSF) than new leasing (Rs 95 PSF), lifting the blended rent to Rs 98 PSF while new leases carried longer average terms (10.6 vs 8.1 years), which supports secured cashflow duration. SEZ properties contributed 970,000 SF of the quarter's gross leasing, indicating a meaningful concentration of activity in that portfolio segment. Together the higher renewal rents an
  - table 'Leasing Update – Current Quarter' ():  | New Leasing | Renewals | Gross Leasing :: Area (SF) | 1,079,000 | 525,000 | 1,604,000; SEZ Properties (SF) | 731,000 | 239,000 | 970,000; Average Rent (PSF) | Rs 95 | Rs 106 | Rs 98; Average Term (Yrs.) | 10.6 | 8.1 | 9.8
  - table 'Select clients / tenants (logos shown)' (): Client :: accenture; TELUS; ERGO; TCS (Tata Consultancy Services); xceedance; AON; Qualcomm; R1 RCM
- p6 [operating_metrics]: Brookfield India REIT's leasing activity remains demand-led: 1.6 MSF of gross leasing was concentrated in IT/Commercial (40%) and SEZ segments (21% processing; 39% non-processing), producing a 16% re‑leasing spread and signaling healthy tenant mix and pricing capture. Those leasing outcomes translated directly into higher utilization in Gurugram, where NPA conversions lifted G1 occupancy from 91% to 93% (+2ppt) and G2 from 81% to 84% (+3ppt), accompanying YoY occupancy improvements of ~9% and ~6% respectively — evidence the asset-level leasing is driving near-term operating leverage. The roste
- p7 [operating_metrics]: Brookfield India REIT's leasing case studies show that tenant-driven expansions materially increased committed space versus Jun-26 levels (ERGO +73% and a global investment manager +57%), indicating tenants are expanding within Brookfield campuses rather than relocating. Those expansions are paired with consistent income characteristics — both expansion case studies cite an 8% spread while delivering multi-year lease terms (ERGO 7 years; Global Investment Manager 10 years) — implying durable cash flow and limited near-term rollover risk. The separate renewal with a global financial institution
  - table 'ERGO - Select Tenant Expansions (KSF)' (KSF): Tenant | Jun-26 (KSF) | Committed - Renewal (KSF) | Committed - Expansion (KSF) | % Change | Location | Spread | Lease Term :: ERGO | 136 | 136 | 100 | 73% | Downtown Powai (SEZ) | 8% | 7 YEAR
  - table 'Global Investment Management Company - Select Tenant Expansions (KSF)' (KSF): Tenant | Jun-26 (KSF) | Committed - Existing Long-Term Lease (KSF) | Committed - Renewal (KSF) | Committed - Expansion (KSF) | % Change | Project | Spread | Lease Term :: Global Investment Management Company | 412 | 189 | 224 | 235 | 57% | Ecoworld | 8% | 10 YEAR
- p8 [financial_data]: Brookfield India REIT funded a Rs4.7 billion distribution (Rs5.70 DPU, +9% YoY) against Rs7.7 billion of net operating income, while the DPU mix shows dividends at Rs1.72 (30%) and the single largest slice at Rs2.24 (39%), implying a material portion of the payout is coming from non-dividend cash flows. The doubling of dividends YoY (2x YoY) alongside overall DPU growth suggests management is increasing cash returns formally labelled as dividends, but distributions remain substantially supported by other components of the DPU composition. With a large asset base (Rs604 billion GAV) and an NAV 
  - table 'Q2 FY2027 FINANCIAL HIGHLIGHTS' (): Metric | Value / note :: NET OPERATING INCOME(1) | Rs 7.7 Billion; DISTRIBUTIONS(2) | Rs 4.7 Billion; DPU | Rs 5.70 per unit (↑ 9% vs Q2 FY2026); GROSS ASSET VALUE | Rs 604 Billion; NET ASSET VALUE | Rs 392 / unit; RECORD DATE | November 5, 2026; PAYOUT DATE | By November 13, 2026
- p9 [financial_data]: Brookfield India REIT's dividend share has expanded materially — dividend as a percent of DPU rose to 30% in Q2 FY27 while reported at-share PAT of Rs 1,400M (Rs 1.8/unit) underpins that payout, and completion of current schemes would raise at-share PAT to Rs 1,800M (Rs 2.2/unit) supporting ~38% payout. The historical progression from 0% in Q2 FY24 to 30% in Q2 FY27 shows operating distributions are being restored alongside PAT recovery, and management highlights that reserves (Rs 4,800M / Rs 5.8 per unit) could be deployed over 2–3 years to further enhance dividend share. Together, these item
  - table 'Profit After Tax(1) (Q2 FY2027, At-Share)' ():  | Rs M | Rs / Unit | % of DPU :: Existing | 1,400 | 1.8 | ~30%; Post Schemes(2) | 1,800 | 2.2 | ~38%
- p10 [strategic_overview]: Sponsor Group's inorganic growth strategy is concentrated on large gateway-office assets, as evidenced by highlighted properties with substantial leasable area — Bluegrass, Pune (2.0 MSF), Waterstones, Mumbai (1.4 MSF) and a North Commercial portfolio consolidation (3.3 MSF). The disclosure that the Sponsor Group holds a 37.5% economic interest in Bluegrass and a 50% stake in the north portfolio implies partnership structures that scale asset exposure while limiting full balance-sheet ownership, which moderates sponsor economic exposure even as operational control or influence may rise. Absent
  - table 'Properties shown' (MSF): Asset | Size | Footnote :: BLUEGRASS, PUNE | 2.0 MSF | (1); WATERSTONES, MUMBAI | 1.4 MSF | ; CONSOLIDATION OF NORTH COMMERCIAL PORTFOLIO | 3.3 MSF | (2)
- p11 [strategic_overview]: Brookfield India REIT's 'Business Updates' slide spotlights Candor Techspace K1, Kolkata, indicating management is prioritizing asset-level leasing and operational performance rather than presenting group-level financials on this page. The large campus imagery and prominent asset caption suggest the forthcoming commentary will focus on leasing momentum, tenant mix and occupancy drivers that directly underpin distributable cash flow and valuation stability. Because no numeric metrics are shown here, investors should turn to the subsequent slides for the specific leasing figures, rental-rate tre
- p12 [operating_metrics]: Brookfield India REIT's portfolio pairs high committed occupancy (93%) with a long WALE (6.9 years) while supporting an Rs 604 B asset base and an aggregate in-place rent of Rs 107 PSF, signaling stable near-term cash flows across a 32.3 MSF operating platform. Rent is unevenly distributed — high-rent assets such as Worldmark New Delhi (Rs 236) and GBKC Floors (Rs 371) lift the portfolio average while others trade at materially lower rents, creating repricing or yield compression opportunities on renewals; several assets (for example Airtel Center) show very short WALE (0.6 yrs) despite 100% o
  - table 'Portfolio by Asset' (MSF / Rs PSF / Rs B): Asset | Economic Interest % | Operating Area (MSF) | Leased Area (MSF) | Committed Occ. % | WALE (Yrs.) | In-place Rent (Rs PSF) (1) | Dev. Potential (MSF) | Asset Value (Rs B) :: Ecoworld | 87% | 7.1 | 6.7 | 95% | 6.4 | Rs 108 | 0.1 | Rs 153 (2); Downtown Powai |  | 4.5 | 4.3 | 96% | 5.4 | 171 | - | 124; IT / Commercial | 50% | 2.9 | 2.7 | 95% | 3.6 | 189 | - | 91; SEZ | 100% | 1.6 | 1.6 | 97% | 8.4 | 140 | - | 34; G2 | 72% | 4.1 | 3.5 | 84% | 8.3 | 92 | 0.1 | 48; N2 | 100% | 4.0 | 3.7 | 92% | 8.8 | 66 | 0.8 | 51; G1 | 50% | 3.8 | 3.5 | 93% | 6.1 | 86 | 0.1 | 61; K1 | 100% (3) | 3.2 | 3.2 | 98% | 9.4 | 51 | 2.7 (4) | 39
  - table 'SEZ Properties and Non-SEZ Properties (summary)' (MSF / Rs PSF): Asset | Operating Area (MSF) | Leased Area (MSF) | Committed Occ. % | WALE (Yrs.) | In-place Rent (Rs PSF) | Dev. Potential (MSF) :: SEZ Properties | 20.0 | 18.4 | 92% | 7.9 | Rs 85 | 3.7; Processing Area | 15.6 | 14.7 | 94% | 7.1 | 85 | 3.1; Non-Processing Area (Converted / Applied) | 4.4 | 3.7 | 83% | 10.9 | 84 | 0.6; Non-SEZ Properties | 12.3 | 11.7 | 95% | 5.4 | Rs 141 | 0.9
- p13 [financial_data]: Brookfield India REIT's portfolio shows concentrated city- and asset-level exposures: Bengaluru represents 29% of at-share GAV and the single asset Ecoworld, Bengaluru also represents 29% of asset-level GAV, indicating that the city's weight is driven by one large asset. Mumbai likewise shows concentration with Mumbai at 19% of geographic GAV while Downtown Powai is 17% of assets, implying a similar single-asset dominance in that city. By contrast, Noida and Gurugram are represented by multiple named assets (N2 11% and N1 7% for Noida; G2 10% and G1 7% for Gurugram) and the asset-level "Others
- p14 [operating_metrics]: Brookfield India REIT's tenant base is visibly sector-skewed—BFSI (24%) and Technology Services (18%) are the single largest sector exposures while the Top 10 tenants together represent 29% of gross contracted rentals and 29% of leased area, indicating that a small group of tenants accounts for nearly a third of contracted income. The largest single tenant exposure is modest (Accenture at 6% of rentals) relative to the largest sector (BFSI 24%), which suggests sector concentration arises from multiple mid-sized BFSI tenants rather than a single counterparty risk. Occupier-segment data show a g
  - table 'TOP 10 TENANTS(1)' (%): Tenant Name | Industry | % Gross Contracted Rentals | % Leased Area :: Accenture | Consulting | 6% | 7%; Tata Consultancy Services | Technology Services | 5% | 6%; Bharti Airtel | Telecom | 3% | 2%; A Global Consulting Firm | Consulting | 3% | 2%; A Global Financial Institution (3) | BFSI | 3% | 2%; Capgemini | Technology Services | 3% | 4%; CoWrks | Coworking | 2% | 2%; Morgan Stanley | BFSI | 2% | 2%
  - table 'SECTOR DIVERSIFICATION OF TENANTS(1)' (%): Sector | Percentage :: BFSI | 24%; Technology Services | 18%; Consulting | 13%; Technology Products | 9%; Retail and F&B | 5%; Telecom | 5%; Industrials and Logistics | 4%; Healthcare | 3%
- p15 [operating_metrics]: Brookfield India REIT's lease expiry profile concentrates roughly 28% of contracted rentals by FY30E while management has already secured 1.2 MSF of renewal / re‑leasing commitments, which materially reduces immediate re‑leasing risk. The expiry schedule shows small near‑term expiries (H1 FY27: total 2.1; H2 FY27E: total 1.1) with larger expiries in FY28E (2.6), and rents at expiry step up from Rs 82 PSF in H1 FY27 to Rs 140 PSF in FY30E, implying most reversionary potential is back‑loaded. However, the MTM spread profile is uneven (14% in H1 FY27, falls to 8% in H2 FY27E, then peaks at 19% in
  - table 'Rent at expiry (Rs PSF) / MTM Spread %' (): H1 FY27 | H2 FY27E | FY28E | FY29E | FY30E :: Rent at expiry (Rs PSF) | 82 | 118 | 125 | 125 | 140; MTM Spread % | 14%(2) | 8% | 10% | 19% | 11%
- p16 [strategic_overview]: Brookfield India REIT's ESG recognitions show top-tier GRESB performance — Development score reached 100/100 while Standing Investments scored 94.9/100 — positioning the REIT as a global sector leader with development capabilities slightly outpacing portfolio management. Those rating strengths coexist with operational KPIs that require material ramp-up: Renewable Power was 40% in H1 FY27 versus SPTs of 80% (FY28) and 97% (FY30), and Water Recycling was 45% versus targets of 52% and 57%, implying the company must accelerate PPAs and recycling investments to meet SLB commitments. Third-party awa
- p18 [financial_data]: Brookfield India REIT's OLR and NOI growth materially outpaced revenue growth in Q2 FY2027, with OLR at Rs 7,221 (up 52.1%), Revenue from Operations at Rs 9,964 (up 48.3%) and NOI at Rs 7,672 (up 50.6%), implying operating leverage across the portfolio. A large share of the YoY uplifts is concentrated in Ecoworld and GBKC Floors' SPV — for example Rs 2,207m of the Rs 2,473m OLR increase (46.5%), Rs 2,852m of the Rs 3,245m revenue increase (42.4%) and Rs 2,181m of the Rs 2,578m NOI increase (42.8%) — signalling concentration of growth in a few assets. Comparability is constrained because the me
  - table 'Q2 FY2027 Financial Highlights (Rs Million)' (Rs Million): Metric | Q2 FY2027 | Growth vs Q2 FY2026 | KEY DRIVERS :: Operating Lease Rentals (OLR) | Rs 7,221 | 52.1% | Rs 2,473 million YoY increase: - Rs 266 million (5.6%) due to recent new leasing, renewals and escalations achieved offset by expiries - Rs 2,207 million (46.5%) from Ecoworld and GBKC Floors' SPV; Revenue from Operations | Rs 9,964 | 48.3% | Rs 3,245 million YoY increase primarily due to: - Rs 266 million (4.0%) due to increase in OLR - Rs 126 million (1.9%) due to increase in CAM revenue - Rs 2,852 million (42.4%) from Ecoworld and GBKC Floors' SPV; Net Operating Income (NOI) | Rs 7,672 | 50.6% | Rs 2,578 million YoY increase: - Rs 397 million (7.8%) primarily due to increase in OLR and CAM margin on account of improvement in occupancy and
- p19 [financial_data]: Brookfield India REIT delivered meaningful operating leverage as H1 FY2027 revenue from operations rose to Rs 19,702m while NOI expanded to Rs 15,238m, implying strong margin retention between top-line and NOI. The OLR increase to Rs 14,360m (up Rs 5,036m YoY) and CAM/Other Revenue growth to Rs 5,342m together drove most of the gains, with Ecoworld and GBKC Floors' SPV contributing large, discrete amounts (e.g., Rs 4,375m to OLR and Rs 1,244m to CAM). The pattern—large contributions from specific SPVs plus same-store leasing and inflationary occupancy effects—suggests the growth mix is a blend
  - table 'Property Income (summary)' (Rs Million):  | H1 FY2027 | H1 FY2026 | KEY DRIVERS :: Operating Lease Rentals (OLR) | Rs 14,360 | Rs 9,324(1) | • Rs 5,036 million (54.0%) YoY increase:
- Rs 661 million (7.1%) due to same store new leasing and contractual escalations partly offset by expiries
- Rs 4,375 million (46.9%) from Ecoworld and GBKC Floors’ SPV; (+) CAM / Other Revenue | 5,342 | 3,824(1,2) | • Rs 1,518 million (39.7%) YoY increase:
- Rs 274 million (7.2%) due to increase in occupancy and inflationary impact
- Rs 1,244 million (32.5%) from Ecoworld and GBKC Floors’ SPV; Revenue from Operations | Rs 19,702 | Rs 13,148 | • Rs 1,396 million YoY (45.5%) increase:; (-) CAM / Other Direct Expenses | (4,464) | (3,068)(2) | • Rs 1,396 million YoY (45.5%) increase:
- Rs 130 mil
- p20 [financial_data]: Brookfield India REIT's NDCF walkdown shows H1 FY2027 Revenue from Operations of Rs 19,702m (driven by Operating Lease Rentals and CAM/other revenue) translating into EBITDA of Rs 15,086m and Cashflow from Operations of Rs 14,833m after CAM direct expenses and operating costs. After interest outflows (Rs (4,325)m) and investing inflows, SPV-level NDCF was Rs 10,775m for H1, which after surplus cash adjustments and partner distributions produced an REIT-level NDCF of Rs 8,858m. Despite that, distributions to the REIT totaled Rs 9,728m in H1, indicating distributions were supplemented by cash fr
  - table 'NDCF | Walkdown' (Rs Million):  | Q1 FY2027 | Q2 FY2027 | H1 FY2027 :: Operating Lease Rentals (OLR) | Rs 7,140 | Rs 7,221 | Rs 14,360; CAM / Other Revenue | 2,599 | 2,743 | 5,342; Revenue from Operations | Rs 9,738 | Rs 9,964 | Rs 19,702; CAM / Other Direct Expenses | (2,173) | (2,291) | (4,464); Net Operating Income (NOI) | Rs 7,566 | Rs 7,672 | Rs 15,238; Property Management Fees | (190) | (199) | (389); Other Income (Net of Other Expense) | 110 | 127 | 237; EBITDA | Rs 7,485 | Rs 7,601 | Rs 15,086
- p21 [financial_data]: Brookfield India REIT's NDCF distributable (Rs 9,378 in H1 FY2027) is lower than the cash flows received/distributed to the REIT (Rs 9,728), with visible financing costs—interest on external debt of (Rs 904) and utilization of available cash (Rs 388)—partially offset by treasury income (Rs 166). NDCF generation improved modestly quarter-on-quarter (Rs 4,430 in Q1 to Rs 4,560 in Q2) while interest expense declined (from (Rs 494) to (Rs 409)), supporting a slight increase in NDCF per unit to Rs 5.70 in Q2 (Rs 5.60 in Q1). The alignment of NDCF per unit and distribution per unit at Rs 11.30 for H
  - table 'NDCF Walkdown' (Rs Million): Line Item | Q1 FY2027 | Q2 FY2027 | H1 FY2027 :: NDCF Distributed to REIT | Rs 4,770 | Rs 4,957 | Rs 9,728; Interest on Shareholder Debt/CCD/NCD | 1,770 | 1,654 | 3,424; Dividends | 784 | 1,444 | 2,228; Repayment of Shareholder Debt/NCD | 2,216 | 1,859 | 4,075; Cash Flows Received from SPVs /Holdco | Rs 4,770 | Rs 4,957 | Rs 9,728; Interest on External Debt (Including Other Borrowing Cost Amortization) | (494) | (409) | (904); Treasury Income (Net of REIT Expenses) | 154 | 12 | 166; NDCF Generated (REIT Level) | Rs 4,430 | Rs 4,560 | Rs 8,990
- ... 16 more slides not shown (budget 18 KB); read `stocks/BIRET/ppt/Q2FY27/PPT_BIRET_Q2FY27_a7e65833362596ff6954c8be.json` for them.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-10-12 [Morgan Stanley Downgrade & Price Target Cut; +0.0/-0.9]: Morgan Stanley has downgraded Brookfield India Real Estate Trust (BROF.NS) from an 'equal-weight' to an 'underweight' rating. Concurrently, the brokerage trimmed its price target for BROF.NS to 330 rupees from 340 rupees. This revision is primarily attributed to concerns regarding weak acquisition-led growth and leverage risks. Brookfield India REIT's shares have also seen a 2.2% decline year-to-d
- 2026-10-07 [Brookfield's Entry into Indian Logistics Sector; +0.7/-0.0]: Global asset manager Brookfield has acquired a 10.5 million sq ft portfolio from ESR India for Rs. 4,300 crore, marking its entry into India's industrial and logistics real estate sector. The acquired assets are spread across 400 acres in six metro clusters, including Grade A parks in major cities, with an operating portfolio that is 98% leased. This strategic move expands Brookfield's real estate
- 2026-09-23 [Strategic Acquisitions and Major Development in Mumbai; +0.95/-0.0]: Brookfield India Real Estate Trust, through its arm Kairos Properties, acquired four office units (501-503 and 601-604) in the Delphi building in Mumbai's Powai for Rs. 75.2 crore. This transaction increases Kairos' ownership in the Delphi building from 80% to 86% on a gross leased area basis, with completion expected in Q3 FY2027. This acquisition is part of Brookfield's broader strategic investm

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- realty: sector config not ported yet; use the KPI table in `realty_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

