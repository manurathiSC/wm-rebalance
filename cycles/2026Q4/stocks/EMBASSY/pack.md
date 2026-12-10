# EMBASSY: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall_s3 (filled from screener.in transcript (raw text, no S3 summary)); broker (none this quarter)

**Embassy Office Parks REIT**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/EMBASSY/`.

- **realty** (SCTR_0010): held, start weight 6.87%; sub-sector **Office REITs** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs  cr; rank (trading universe) 239; GICS Office REITs; last results .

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
- Shareholding 2026-11-20 vs 2026-08-31: promoter 7.69% (0.00 pp), MF 33.33% (3.10 pp), FII 31.94% (-5.26 pp), pledged 7.56%
- Street:  recommendations, buy ratio  (3m ago )
- Quant percentiles: quality , STG , LTG , value , RS 1y , momentum ; bottom-quintile: quality [cutoff: 0.98185, got: nan], stg [cutoff: 1.1653, got: nan], ltg [cutoff: 0.638753, got: nan], value [cutoff: 0.49325, got: nan], rs1yr [cutoff: 0.7344, got: nan], momentum [cutoff: 0.70165, got: nan], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |

Fail comment: sdp_gt100 [cutoff: 0.2, got: nan],    liq_perc_days [cutoff: 90, got: 88.1356, r: liq_perc_days],  . All checks failing (incl. soft): sdp_gt100 [cutoff: 0.2, got: nan],    roe [cutoff: 5.52644, got: nan], sdp [cutoff: 0.2, got: nan],  net_income_1y_cagr [cutoff: -28.9608, got: nan], net_income_3y_cagr [cutoff: -9.78537, got: nan], fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y [cutoff: 74.0258, got: nan], fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan], pe [cutoff: 92.6869, got: nan], pe_dist_median [cutoff: 2.80839, got: nan],  liq_perc_days [cutoff: 90, got: 88.1356, r: liq_perc_days], quality_score [cutoff: 0.98185, got: nan], stg_score [cutoff: 1.1653, got: nan], ltg_score [cutoff: 0.638753, got: nan], value_score [cutoff: 0.49325, got: nan], rs1yr_score [cutoff: 0.7344, got: nan], momentum_score [cutoff: 0.70165, got: nan], .
Liquidity: avg Rs 32.2771 cr/day; % days 88.1356; one-mil % 0.3098; max 1.2576.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/EMBASSY/quarterly.csv` <- https://www.screener.in/company/EMBASSY/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **no workbook series** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 997.0 | 8.0 | 628.0 | 63.0 | 84.0 | 106.0 | 1530.0 | 16.14 |
| Dec 2024 | 1022.0 | 6.0 | 763.0 | 75.0 | 58.0 | 182.0 | 158.0 | 1.67 |
| Mar 2025 | 1086.0 | 11.0 | 310.0 | 29.0 | 44.0 | -295.0 | -243.0 | -2.56 |
| Jun 2025 | 1060.0 | 13.0 | 821.0 | 77.0 | 48.0 | 207.0 | 155.0 | 1.64 |
| Sep 2025 | 1124.0 | 13.0 | 868.0 | 77.0 | 64.0 | 252.0 | 232.0 | 2.45 |
| Dec 2025 | 1193.0 | 17.0 | 917.0 | 77.0 | 228.0 | 489.0 | 381.0 | 4.02 |
| Mar 2026 | 1205.0 | 11.0 | 903.0 | 75.0 | 46.0 | 185.0 | -430.0 | -4.54 |
| Jun 2026 | 1241.0 | 17.0 | 959.0 | 77.0 | 50.0 | 300.0 | 195.0 | 2.06 |
| Sep 2026 | 1303.0 | 16.0 | 980.0 | 75.0 | 68.0 | 329.0 | 831.0 | 8.77 |

## 3. Return since the last rebalance

- realty: -4.3% (2026-09-16 -> 2026-12-03); vs benchmark -20.2 pp; contribution -0.29 pp; peers (4) -3.6%; sub-sector -19.5 pp; stock-specific -0.7 pp  [source: realty_tracker\rebalance_2026Q4\data\returns_SCTR_0010.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/EMBASSY/Q2FY27/`)

Not in S3. Transcript from screener.in (Oct 2026): `stocks/EMBASSY/screener/Q2FY27/transcript_Oct_2026.txt` (read it in full; quarter check: ok: Q2 FY2027 x12, second quarter x2). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 9.0** (previous 8.0 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score found for EMBASSY

**RSS (risks from the call): NA** (previous NA)
- no concall score found for EMBASSY

**BOS (brokers' opinion): NA** (previous NA)
- no broker score for EMBASSY in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous NA)
- no broker score for EMBASSY in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 8)
- Declared highest-ever quarterly distribution of Rs 7.07 per unit (+9% YoY) alongside revenue up 16% YoY to Rs 1,303 crore and NOI up 15% YoY to Rs 1,069 crore (10/28/2026)
- Leased 1.5 msf in Q2 FY2027, including a 0.5 msf full-building pre-lease in Bengaluru at a 15% premium to market and new leases at an average +9% premium; portfolio occupancy improved to 93% by value (Mumbai 100%) (10/28/2026)
- Delivered a 0.6 msf office block at Embassy Splendid TechZone, Chennai, fully committed to a leading US GCC; maintains a 5.6 msf development pipeline in Bengaluru and Chennai (10/28/2026)
- Raised Rs 2,050 crore debt at 7.14%, including a pioneering Rs 1,000 crore first bank financing to an Indian REIT at the trust level under RBI’s new framework; inclusion in Nifty 500 and Nifty Midcap 150 (only REIT in latter) boosts visibility (10/28/2026)
- Completed acquisition of 8,048 sq ft fully leased retail space at FIFC, BKC, Mumbai for Rs 482.88 million, strengthening a flagship asset (10/06/2026)

**NNS (news negatives): 10** (previous 8)
- No articles in the window have margin ≤ −0.2; coverage is overwhelmingly positive on distributions, leasing, occupancy, and financing
- SEBI ‘fit and proper’ review concluded no disqualification; only advisory letters for a past disclosure lapse with no penalties or operational restrictions — not an enforcement action cap trigger (09/30/2026)
- No reports of defaults, fraud, raids, or bankruptcy; multiple financings (Rs 10 billion FRNs at initial 6.97% coupon) received AAA ratings and were fully subscribed (09/24/2026, 09/30/2026)
- Operating metrics improved (occupancy to 93% by value; strong GCC-led leasing), with no company-specific adverse incidents reported in the period (10/28/2026)

## 6. Broker reports (S3 `aiBrokerReport_output/EMBASSY/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/EMBASSY/Q2FY27/PPT_EMBASSY_Q2FY27_bb6d9d244def741cbaf77723.json` (54 pages; original https://www.embassyofficeparks.com/wp-content/uploads/2026/10/Earnings-Presentation-Q2-FY27_VF.pdf). Check the deck type on the cover before citing it as results.
- p2 [strategic_overview]: Embassy REIT declared its highest-ever quarterly distribution of ₹7.07 per unit while underlying operations expanded — revenue rose 16% YoY to ₹1,303 crores and NOI rose 15% YoY to ₹1,069 crores — indicating operating cash generation that supports the larger payout. Strong leasing momentum (1.5 msf in the quarter, including a 0.5 msf full-building pre-lease at a 15% premium and 0.9 msf of new leases at ~9% premium) together with an 18% YoY NAV uplift to ₹524.74 per unit point to both rent reversion and valuation gains reinforcing distribution credibility. High portfolio occupancy (93% by value
  - table 'Key highlights' (): Metric | Figure / Details :: Leasing | Leases 1.5 msf during the quarter, including a landmark 0.5 msf full-building pre-lease in Bengaluru at a 15% premium to market rents; Distribution declared | Declares record quarterly distributions of ₹670 crores or ₹7.07 per unit, up 9% YoY; Revenue & NOI | Revenue grows 16% YoY to ₹1,303 crores and Net Operating Income rises 15% YoY to ₹1,069 crores; Portfolio NAV | Portfolio Net Asset Value increases 18% YoY to ₹524.74 per unit; Acquisition | Acquires 8,048 sq. ft. of fully leased retail space at FIFC in Mumbai’s BKC
  - table 'Business Highlights (selected)' (): Highlight | Detail :: Quarter leasing mix and premiums | Leased 1.5 msf during the quarter, with GCCs driving 85% of leasing demand; new leases of 0.9 msf signed at an average 9% premium to market rents; Pre-lease at TechVillage | Pre-leased an entire 0.5 msf building at Embassy TechVillage in Bengaluru to a global engineering company at a 15% premium to current market rents; Pune leasing | Leased 0.2 msf across three Pune assets, contributing approximately 25% of new leasing during the quarter; Portfolio occupancy | Portfolio occupancy at 93% by value with Bengaluru, Chennai and Noida at 94% and Mumbai at 100%
- p3 [financial_data]: Embassy REIT's top-line expansion (Revenue from Operations +16% YoY to ₹1,303 crores) outpaced but aligned with operating profitability gains (NOI +15% YoY to ₹1,069 crores), enabling the highest-ever quarterly distributions of ₹670 crores (₹7.07/unit, +9% YoY) while NAV and GAV rose 18% and 16% YoY respectively, indicating earnings growth is translating into both cash returns and asset-value appreciation. Management supplemented this operating momentum with proactive financing — raising ₹2,050 crores at a blended 7.14% (including a ₹1,000 crore first-of-its-kind trust-level bank facility unde
  - table 'Financial Highlights' (₹ crores): Metric | Value / Details :: Grew Revenue from Operations | 16% YoY to ₹1,303 crores; Net Operating Income (NOI) | 15% YoY to ₹1,069 crores; Quarterly distributions | ₹670 crores or ₹7.07 per unit, representing 9% YoY growth; Debt raised | ₹2,050 crores at a blended interest rate of 7.14%; First-of-its-kind financing | ₹1,000 crore financing – the first bank financing to an Indian REIT at the trust level under RBI's new lending framework; Gross Asset Value (GAV) | increased 16% YoY to ~₹74,000 crores; Net Asset Value (NAV) | rose 18% YoY to ₹524.74 per unit
  - table 'Operational & Growth Highlights' (msf; sq. ft.): Activity / Metric | Detail :: Office delivery | Delivered a 0.6 msf office block at Embassy Splendid TechZone in Chennai, fully committed to a leading US GCC; Development pipeline | Current development pipeline of 5.6 msf in Bengaluru and Chennai; Hotel revenue | Hotel revenue grew 22% YoY in Q2, with a 10% increase in average daily rates (ADR); the newly opened Hilton Garden Inn at Embassy TechVillage achieved operating cash break-even within the first quarter of launch; Retail acquisition | Completed the acquisition of 8,048 sq. ft. of fully leased retail space at FIFC in Mumbai's BKC; Index inclusion | Included in the Nifty 500 and Nifty Midcap 150, becoming the only REIT in the latter
- p6 [operating_metrics]: Embassy REIT's Q2 FY27 leasing delivered concentrated, above-market demand: total lease-up was 1.5 msf with 85% driven by GCCs while new leases in Q2 achieved a 9% premium to market even as portfolio market rents rose 8% YoY to ₹106 psf (from ₹98). The mix shift into high-premium GCC tenants and a strong Pune revival (25% of new leasing share and occupancy +300 bps QoQ) signals pricing power and mark-to-market upside, supported by visible MTM potential metrics (5% / 10% shown). Together, the volume-led lease-up and accelerating premiums imply operating leverage in occupancy and rent capture, t
  - table 'Notable New Leases / Tenants (visual list)' (): Tenant :: ANSR; Crestron; Global Accounting Firm; Cloud based Tech Co.; American Insurance Co.; AARTI PHARMALABS; Global Engineering Co.
- p7 [financial_data]: Embassy REIT delivered an 18% YoY increase in NAV per unit to ₹524.74 while revenues rose 16% to ₹1,303 crs, indicating asset-value appreciation outpacing top-line growth. Operating profitability gains (NOI +15% to ₹1,069 crs; EBITDA +11% to ₹996 crs) have been only partially distributed (Distributions +9% to ₹670 crs), suggesting retained cashflow for balance-sheet actions or reinvestment. Management completed landmark trust-level financing — a ₹1k crs NCD at a floating 6.97% and total Q2 debt of ₹2k crs at a blended 7.14% (18 bps below in-place cost) — which should support lower funding cost
  - table 'Q2 FY2027 vs Q2 FY2026 - Key Financials' (₹ crs): Particulars | Q2 FY2027 | Q2 FY2026 | Growth (%) :: Revenue (₹ crs) | 1,303 | 1,124 | +16%; NOI (₹ crs) | 1,069 | 927 | +15%; EBITDA (₹ crs) | 996 | 899 | +11%; Distributions (₹ crs) | 670 | 617 | +9%
  - table 'Financing & Debt Raised' (): Metric | Value :: REIT Level NCD Subscribed by a Bank | ₹1k crs; Floating Rate Achieved on the NCD(1) | 6.97%; Total Debt Raised in Q2 | ₹2k crs; Blended Rate of Q2 Debt Raise; 18 bps Lower than In-place Cost(2) | 7.14%
- p8 [operating_metrics]: Embassy REIT's asset program demonstrates immediate and pipeline cashflow visibility: the recently delivered 0.6 msf Chennai block is 100% leased while a 0.5 msf Bangalore block is fully pre‑leased at a 15% premium to current market rents, indicating both strong pre‑leasing execution and pricing power. Together the delivered and pre‑leased blocks expand leasable area and materially de‑risk the near‑term development pipeline by converting upcoming supply into contracted income ahead of the Bangalore target delivery (Jun'27). The concentration to single large tenants (a US GCC tenant in Chennai 
  - table 'Pre-leased and Delivered Assets' (msf): Location / Asset | Total Leasable Area | Status | Occupancy % | Tenant / Note :: Delivered Fully-leased 0.6 msf Office Block in Chennai | 0.6 msf | Delivered Fully-leased | 100% | Leased for a US GCC Tenant; Total Leasable Area (Delivered in Q2); Fully Pre-leased a 0.5 msf Upcoming Office Block in Bangalore | 0.5 msf | Fully Pre-leased (Upcoming) | 100% | Pre-leased to a Global Engg. Co. at 15% Premium to Current Market Rents; Target Delivery: Jun'27
- p9 [strategic_overview]: Embassy REIT's acquisition of the FIFC retail area (8,048 sf) consolidated its ownership in BKC at a purchase price of ₹48.3 crs, which is cited as an 8.1% discount to independent valuations and therefore provides an immediate valuation cushion on the deal. The asset is 100% leased to leading F&B brands, indicating near-term rent roll contribution with low vacancy and minimal leasing execution risk. The transaction closed in October 2026 after the quarter end, so the acquired asset's financial and operational details are excluded from Q2 reporting and will affect subsequent periods.
  - table 'Key transaction metrics' (): Metric | Value :: Retail Area at FIFC, Mumbai | 8,048 sf; Leased to Leading F&B Brands | 100%; Total Purchase Consideration | ₹48.3 crs; Discount to Independent Valuations | 8.1%
- p10 [financial_data]: Embassy REIT's FY2027 guidance sets distributions at a midpoint of 27.80 per unit versus FY2026 25.28, implying roughly 10% reported growth while nearly half of the year's distributions (48%) were already delivered in H1, which front-loads cash return and reduces back-half execution risk. The NOI midpoint of 4,250 crores (FY2026: 3,760) is 13% higher and with 49% achieved in H1 it corroborates the distributable cash backdrop while leaving ~51% of expected NOI to be generated in H2. Modest portfolio expansion (completed area 43.5 msf to 44.2 msf) alongside a target occupancy lift from 90% t
- p11 [strategic_overview]: Embassy REIT is positioned to drive NOI through a mix of lease-up, development and mark-to-market upside: 4.6 msf of vacant area provides near-term lease-up potential while 5.6 msf of new developments (c. ₹600 crs of expected stabilized NOI) are ~67% pre-leased for deliveries over the next 24 months, reducing rollout leasing risk. Contracted escalations of ~5% p.a. (roughly ~15% every three years) create steady built-in rental growth, and a 14% mark-to-market opportunity on the 19% of leases expiring through FY2030 represents a concentrated reversion upside. Together with up to 12.6 msf of pot
  - table 'Our strategy banks on multiple drivers to boost NOI and generate long-term total returns for investors' (): Metric | Details :: 4.6 msf | ▸ Vacant area lease-up opportunity
▸ Occupancy expected to stabilize at pre-Covid levels of mid-90s in the next few years; 5.6 msf | ▸ New developments over the next 4 years, with around ₹600 crs of expected stabilized NOI
▸ Already pre-leased around 67%(1) of the office deliveries scheduled over the next 24 months; ~5% p.a. | ▸ Contracted escalations (~15% every 3 years); 14% | ▸ Mark to market potential on the 19% leases expiring till FY2030; Upto 12.6 msf | ▸ Potential acquisition opportunities from third-parties and Embassy Group(2)
- p13 [operating_metrics]: Embassy REIT's GCC footprint is projected to expand area faster than entity count — occupied area is forecast to reach 390 msf by FY2031 at an 11% CAGR, versus a 5% CAGR in GCC entity count, implying larger average site sizes or densification per setup. Headcount growth (2.3 mn to 3.5 mn, +8% CAGR) sits between area and entity-growth rates, consistent with expanding operations and higher employee density per GCC. The sector mix is concentrated: TMT and BFSI together drive the largest incremental counts and areas, while Retail shows the highest area CAGR (19%) despite a smaller absolute increme
  - table 'Top-line GCC metrics' (): Metric | FY2026A | FY2031F | CAGR :: GCC Entities (#) | 2,150 | 2,765 | +5% CAGR; GCC Headcount (mn) | 2.3 | 3.5 | +8% CAGR; GCC Occupied Area (msf) | 230 | 390 | +11% CAGR
  - table 'BFSI and TMT Sectors to Drive ~55% of the GCC Footprint Expansion' (): Sector(1) | Incremental GCC Count (#) | Incremental Area (msf) | Area CAGR (%) :: BFSI | 61 | 44 | 17%; TMT | 228 | 43 | 9%; Manufacturing | 106 | 27 | 11%; Retail | 41 | 12 | 19%; Healthcare | 41 | 11 | 9%; Cyclical Commodities | 28 | 6 | 10%; Others | 110 | 20 | 9%; Total | 615 | 160 | 11%
- p14 [strategic_overview]: Embassy REIT: management highlights that 80% of GCC headcount growth to FY2031 will be absorbed by existing GCCs while 120+ new GCC setups per year supply the remaining expansion, implying brownfield stock will capture the bulk of near-term leasing demand. The concentration of growth in existing sites (70–75% of GCCs expanding by FY2028) combined with a ~60% share from TMT and manufacturing suggests demand will be sector- and expansion-driven rather than purely greenfield-led, which favors assets with ready capacity and connectivity. Meanwhile the greenfield pipeline (120+ p.a., 55% ex‑North A
  - table 'Brownfield Expansion' (): GCC Headcount Expansion to be Driven by Existing GCCs (till FY2031) | GCCs Expected to Expand by FY2028 | TMT and Manufacturing Sectors' Share(1) | Expect Broader Functional Ownership from India(2) :: 80% | 70-75% | ~60% | 71%
  - table 'Greenfield Expansion' (): Expected New GCC Setups (till FY2031) | Mid-market Companies' Share | Expected New GCC Setups ex-North America | Viable G2000 Enterprises without an Indian GCC :: 120+ p.a. | 28% | 55% | 1,057
- p15 [operating_metrics]: India GCCs show a material headcount expansion despite productivity offsets: headcount rises from 2.3 mn (FY2026A) to 3.5 mn (FY2031F) because organic growth (+1.4 mn) plus net-new AI roles (+0.3 mn) more than offset productivity-led avoided demand (−0.5 mn). The share of AI-specialists is projected to increase from ~10% to ~25% (3x growth to 0.8–0.9 mn by FY2031), indicating a compositional shift that concentrates skilled hiring even as automation suppresses some role growth. With 92% of surveyed GCC leaders reporting they are beyond selective AI adoption while under <15% of productivity gain
- p17 [operating_metrics]: Embassy REIT's Q2 leasing (1.5 msf across 17 deals) was concentrated in new leasing (0.9 msf) and a 0.5 msf pre-lease in Bangalore, indicating the quarter's volume was driven by fresh demand and a single large pre-commitment. The historical stacked series shows a pronounced new-lease-up spike in FY24 (6.8 msf new vs. 1.3 msf renewals, total 8.1 msf), while renewals have been relatively steady, implying episodic large new occupancies underpinning peak years. With GCCs representing 85% of leasing and H1 FY27 at 2.8 msf (2.0 msf new, 0.7 msf renewals), the mix favors large corporate tenants and s
  - table 'Q2 Highlights (right column)' (): Metric | Value :: Total Q2 Lease-up across 17 deals(1) | 1.5 msf; Q2 New Lease-up, incl. 0.2 msf in Pune | 0.9 msf; Pre-leased in Bangalore | 0.5 msf; Share of GCCs in Total Leasing | 85%
- p18 [operating_metrics]: Embassy REIT's Q2 leasing was concentrated in GCC-driven transactions (85% of Q2 leasing) and skewed toward Engineering & Manufacturing, which accounted for 38% of the sector mix, producing a reported Q2 total lease-up of 1.5 msf that was overwhelmingly located in Bangalore (73%). The composition — new leases of 895 ('000 sf) versus renewals of 96 ('000 sf) and a substantial pre-lease of 462 ('000 sf) — indicates that growth came primarily from new demand rather than retention, with Technology and Research/Consulting adding material follow-on exposure (19% and 21% respectively). While the c.1,
  - table 'Leasing Details (New Leases, Renewals, Pre-leases)' (Area ('000 sf)): Occupier | Property | Sector | Area ('000 sf) :: New Leases |  |  | 895; ANSR | Embassy Manyata | Research Consulting & Analytics | 300; Cloud Based Tech Co. | Embassy Manyata | Technology | 139; BirchTech India Pvt Ltd. | Embassy Quadron | Technology | 108; Global Accounting Firm | Embassy TechZone | Research Consulting & Analytics | 106; Crestron | Embassy TechVillage | Engineering & Manufacturing | 62; Savista Global | Embassy Oxygen | Healthcare | 60; Sports Retailer | Embassy Manyata | Retail | 38
- p19 [operating_metrics]: Embassy REIT's portfolio shows area-weighted occupancy at 90% while value-weighted occupancy is higher at 93%, indicating that higher-value assets (the marquee top-5) are more fully leased and supporting overall income even as total completed area expanded from 38.4 msf to 44.2 msf over two years. The two-year area growth (+15% to 44.2 msf) occurred alongside a 300 bps lift in occupancy (87% → 90%), suggesting absorption broadly matched supply growth rather than diluting occupancy. Portfolio concentration is meaningful — Mumbai (10% of GAV) is 100% occupied and the top five assets (36% + 23% +
  - table 'Portfolio occupancy by city' (Occupancy (%)): City | Occupancy (%) Q2 FY27 | Occupancy (%) Q2 FY26 :: Bangalore (75% of GAV) | 94% | 95%; Mumbai (10% of GAV) | 100% | 100%; Noida (6% of GAV) | 94% | 92%; Chennai (3% of GAV) | 94% | 96%; Pune (6% of GAV) | 62% | 63%; Total Portfolio | 90% | 90%
  - table 'Occupancy for Marquee Assets (Top 5)' (): Asset | Contribution to GAV (%) | Occupancy by Area (%) :: Embassy Manyata | 36% | 91%; Embassy TechVillage | 23% | 96%; Embassy GolfLinks(3) | 7% | 100%; Embassy Oxygen | 4% | 92%; Express Towers | 4% | 100%
- p20 [operating_metrics]: Embassy REIT's Q2 new leases averaged a 9% premium to market rents, driven by higher agreed rents across four lease-ups (Manyata +10%, Quadron +11%, 247 +9%, Qubix +10%), which signals clear pricing power in its leased portfolio. Agreed rents exceed the market benchmarks consistently across assets, implying near-term rental upside and reinforcing revenue resilience from recent lease-up activity. Quadron's +11% premium stands out as the largest reversion and may indicate stronger local demand dynamics or successful leasing execution relative to the other assets.
- p21 [operating_metrics]: Embassy REIT's embedded rent-growth profile is driven primarily by contractual escalations (14% escalations shown each year) with the bulk of escalation-eligible area concentrated in FY2028–FY2030 (13.9, 11.2 and 11.0 msf), implying most deterministic NOI upside is back‑loaded into the later years. Near-term MTM opportunity from lease expiries is smaller and front‑loaded: expiries total 3.4 msf in FY2026 and 3.3 msf in FY2027 with only 0.9 msf shown as due for expiry in FY2027, indicating limited immediate market‑reset upside compared with contractual escalations. Observable renewal outcomes (
  - table 'Rent Escalations Due' (%): FY2027 | FY2028 | FY2029 | FY2030 :: 14% | 14% | 14% | 14%
  - table '% Rents Expiring(2)' (%): FY2027 | FY2028 | FY2029 | FY2030 :: 2% | 5% | 7% | 4%
- p22 [operating_metrics]: Embassy REIT's hospitality portfolio delivered revenue upside in H1 FY27 (₹273 crs vs ₹241 crs in H1 FY26) despite occupancy declining to 60% from 62%, indicating revenue growth was driven more by higher room rates than volume. RevPar and ADR rose modestly (RevPar to ₹7,722, +4%; ADR to ₹12,977, +8% YoY), but EBITDA declined (₹93 crs vs ₹106 crs), pointing to margin pressure likely from cost or mix changes despite top-line improvement. The portfolio's FY25–FY26 occupancy held at ~63% while H1 FY27 occupancy including adjustments was reported at 63% (excluding a newly launched property), unders
- ... 25 more slides not shown (budget 18 KB); read `stocks/EMBASSY/ppt/Q2FY27/PPT_EMBASSY_Q2FY27_bb6d9d244def741cbaf77723.json` for them.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-10-28 [Strong Financial Performance & Distributions; +0.95/-0.0]: Embassy REIT declared its highest-ever quarterly distribution of Rs. 7.07 per unit, marking a 9% year-on-year increase. The company reported significant financial growth with revenue up 16% YoY to Rs. 1,303 crores, Net Operating Income (NOI) up 15% YoY to Rs. 1,069 crores, and Portfolio Net Asset Value (NAV) rising 18% YoY to Rs. 524.74 per unit. Hotel revenue also grew 22% YoY with a 10% increase
- 2026-10-28 [Robust Leasing Activity & High Occupancy; +0.95/-0.0]: Embassy REIT leased 1.5 million square feet during Q2 FY2027, driven primarily by Global Capability Centers (GCCs) accounting for 85% of demand. This included a significant 0.5 msf full-building pre-lease in Bengaluru at a 15% premium to market rents, and new leases signed at an average 9% premium. Leasing activity in Pune led to a 300-basis-point improvement in occupancy, bringing the overall por
- 2026-10-28 [Strategic Growth Initiatives & Asset Development; +0.9/-0.0]: The company completed the acquisition of 8,048 sq. ft. of fully leased retail space at FIFC in Mumbai's BKC, strengthening its ownership in a flagship asset. Embassy REIT also delivered a 0.6 msf office block at Embassy Splendid TechZone in Chennai, which is fully committed to a leading US GCC, and maintains a robust development pipeline of 5.6 msf in Bengaluru and Chennai, indicating future growt
- 2026-10-28 [Successful Financing & Market Index Inclusion; +0.9/-0.0]: Embassy REIT successfully raised Rs. 2,050 crores of debt at a blended interest rate of 7.14%, including a pioneering Rs. 1,000 crore financing, which is the first bank financing to an Indian REIT at the trust level under RBI’s new lending framework. Furthermore, the REIT achieved significant market recognition by being included in the Nifty 500 and Nifty Midcap 150 indices, becoming the only REIT
- 2026-10-06 [Property Acquisition; +0.8/-0.1]: Embassy Office Parks REIT has approved the acquisition of 8,048 square feet at FIFC for 482.88 million Rupees, indicating an expansion of its asset portfolio.
- 2026-09-30 [Regulatory Scrutiny and 'Fit and Proper' Status Resolution; +0.6/-0.2]: SEBI concluded its examination of complaints regarding the 'fit and proper' status of persons associated with Embassy Office Parks REIT, specifically Jitendra Virwani and Karan Virwani. Following amendments to regulatory rules in April 2026, which no longer treat mere pendency of chargesheets as an automatic disqualification, SEBI found no grounds for disqualification. While acknowledging a past d
- 2026-09-30 [Successful Debt Financing and Market Innovation; +0.9/-0.0]: Embassy Office Parks REIT successfully raised USD 104.2 million (INR 10,000 million) through a private placement of three-year 6.97% floating-rate Non-Convertible Debentures. This landmark transaction, fully subscribed by a leading European multinational bank, represents the first financing by a scheduled commercial bank to an Indian REIT at the trust level, enabled by a new RBI framework from Jun
- 2026-09-24 [Floating-Rate Note Issuance and Fundraising; +0.75/-0.0]: Embassy Office Parks REIT successfully raised Rs 10 billion (approximately $104-105 million) through the issuance of three-year floating-rate notes. The bonds were priced at a spread of 150 basis points over the three-month Mibor-OIS, resulting in an initial coupon of 6.97%. Deutsche Bank served as an anchor investor, committing Rs 3 billion. The notes received a strong AAA rating from both Crisil
- 2026-09-22 [Embassy Office Parks REIT to Issue 3-Year Bonds; +0.4/-0.1]: Embassy Office Parks REIT plans to raise 10 billion rupees ($104.6 million) through the sale of 3-year bonds. The bonds will carry a floating coupon rate of 150 basis points over the three-month overnight index swap rate (currently 6.97%) and have received AAA ratings from Crisil and Care. Commitment bids are scheduled for September 23.
- 2026-09-17 [NCD Issuance Approval; +0.1/-0.1]: Embassy Office Parks REIT has approved the issuance of Non-Convertible Debentures (NCDs) amounting to 10 billion rupees. This indicates a corporate action to raise capital through debt instruments.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- realty: sector config not ported yet; use the KPI table in `realty_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

