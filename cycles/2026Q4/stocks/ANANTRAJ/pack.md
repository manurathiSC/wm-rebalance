# ANANTRAJ: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (not posted); broker (none this quarter)

**Anant Raj Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ANANTRAJ/`.

- **ai_dc** (SCNM_0027): held, start weight 6.41%; sub-sector **dc_platforms** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 16,092 cr; rank (trading universe) 434; GICS Real Estate Development; last results 2026-10-28.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 462 cr | 59 cr | 12.8 | 55 cr | 1.69 | 2.1 | 0.49 | 423 cr | 422 cr |
| 2023 | 957 cr | 181 cr | 18.9 | 151 cr | 4.66 | 5.5 | 0.39 | -6 cr | -48 cr |
| 2024 | 1,483 cr | 316 cr | 21.3 | 266 cr | 8.12 | 8.2 | 0.17 | -26 cr | -69 cr |
| 2025 | 2,060 cr | 461 cr | 22.4 | 426 cr | 12.44 | 10.9 | 0.12 | 97 cr | 20 cr |
| 2026 | 2,512 cr | 607 cr | 24.2 | 557 cr | 15.87 | 11.2 | 0.12 | -435 cr | -638 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 600 cr; 1y / 3y TTM NI CAGR 21.551 / 43.318; quality comment: valid data
- Net cash Rs 1,546 cr at 31-Mar-26 (total debt 681 - cash 2,226, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 2,150 cr at 30-Sep-26; gross debt FY21 1,663, FY22 1,283, FY23 1,104, FY24 627, FY25 482, FY26 681. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 2.78; P/E 26.8 vs GICS industry-group (Real Estate Management & Development) median 23.6: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 22.2 / 17.3
- Estimates: FY1 revenue growth 27.277; FY1 / FY2 EPS growth 19.687 / 53.628
- Price: close 447.15; change 1m / 3m / 6m / 1y -0.0% / -23.9% / -18.4% / -22.4%; distance from 52-week high -31.1%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 57.42% (0.00 pp), MF 3.08% (0.05 pp), FII 10.96% (0.22 pp), pledged n/a%
- Street: 2 recommendations, buy ratio 1 (3m ago 1)
- Quant percentiles: quality 24.8164, STG 51.7572, LTG 92.422, value 56.305, RS 1y 16.5625, momentum 8.9021; bottom-quintile: quality [cutoff: 0.98185, got: 0.9776], rs1yr [cutoff: 0.7344, got: 0.656], momentum [cutoff: 0.70165, got: 0.5387], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):       change_3m [cutoff: -0.17797, got: -0.2393], quality_score [cutoff: 0.98185, got: 0.9776], rs1yr_score [cutoff: 0.7344, got: 0.656], momentum_score [cutoff: 0.70165, got: 0.5387], .
Liquidity: avg Rs 117.1134 cr/day; % days 100; one-mil % 0.0854; max 0.3658.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ANANTRAJ/quarterly.csv` <- https://www.screener.in/company/ANANTRAJ/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 513.0 | 54.0 | 113.0 | 22.0 | 11.0 | 114.0 | 106.0 | 3.09 |
| Dec 2024 | 535.0 | 36.0 | 134.0 | 25.0 | 9.0 | 132.0 | 110.0 | 3.23 |
| Mar 2025 | 541.0 | 22.0 | 142.0 | 26.0 | 10.0 | 141.0 | 119.0 | 3.46 |
| Jun 2025 | 592.0 | 26.0 | 151.0 | 25.0 | 10.0 | 150.0 | 126.0 | 3.67 |
| Sep 2025 | 631.0 | 23.0 | 168.0 | 27.0 | 10.0 | 164.0 | 138.0 | 4.02 |
| Dec 2025 | 642.0 | 20.0 | 170.0 | 26.0 | 19.0 | 172.0 | 144.0 | 4.01 |
| Mar 2026 | 647.0 | 20.0 | 167.0 | 26.0 | 29.0 | 175.0 | 149.0 | 4.07 |
| Jun 2026 | 631.0 | 7.0 | 183.0 | 29.0 | 19.0 | 185.0 | 149.0 | 4.16 |
| Sep 2026 | 662.0 | 5.0 | 198.0 | 30.0 | 17.0 | 188.0 | 156.0 | 4.36 |

## 3. Return since the last rebalance

- ai_dc: -24.7% (2026-09-17 -> 2026-12-03); vs benchmark -30.9 pp; contribution -1.58 pp; peers (3) 2.7%; sub-sector -3.4 pp; stock-specific -27.4 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ANANTRAJ/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (not posted). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 9.0** (previous 6.8 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score for ANANTRAJ in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous NA)
- no concall score for ANANTRAJ in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): NA** (previous 8)
- no broker score for ANANTRAJ in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous 7)
- no broker score for ANANTRAJ in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 6)
- Commissioning: Anant Raj operationalized two data center campuses totaling 28 MW — a concrete, revenue-generating capacity addition (Oct 28, 2026).
- Strategic partnership and market access: MoU signed by Anant Raj Cloud Singapore with Orange Business Services and the Government of Haryana to market Haryana-based cloud/data center services globally, tied to a 307 MW IT-load target across Manesar, Panchkula, and Rai (Oct 7, 2026).
- Data center traction quantified: DC revenue ramp from Rs 35.47 crore (Q2FY26) to Rs 90 crore (Q1FY27), ~14% of quarterly operating revenue; FY DC revenue target Rs 650 crore with potential Rs 1,200 crore at 63 MW (Sep 25, 2026).
- Corporate action intent: Company plans to carve out the data center business into a standalone entity; broker commentary cited ~16% upside on the announcement (Sep 25, 2026).
- Financial performance: September quarter consolidated net profit Rs 1.57 billion and revenue Rs 6.62 billion reported (Oct 28, 2026).
- Regulatory milestone: RERA registration received for residential project 'The Estate One', enabling project launch/sales (Oct 28, 2026).
- Deduplication note: Multiple articles repeat the same DC commissioning and RERA approval themes; these are treated as single underlying events.

**NNS (news negatives): 10** (previous 6)
- No items met the negative-margin filter (margin ≤ -0.2); all retrieved articles skew positive.
- Scan across all articles shows no enforcement/raid or fraud keywords (CBI, SEBI, ED, IT), no defaults/bankruptcy, and no regulatory penalties.
- No company-specific reports of disputes, missed milestones/guidance, market share loss, or executive departures within the window.
- Coverage is centered on capacity commissioning, strategic MoUs, revenue growth, and regulatory approvals — no genuine negative development identified.

## 6. Broker reports (S3 `aiBrokerReport_output/ANANTRAJ/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
Q1FY27 reports (for TP changes): Motilal Oswal Financial Services: Buy TP 710; Motilal Oswal Financial Services: Buy TP 710

## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/ANANTRAJ/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json` (38 pages; original https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=a2512159-2289-49d9-9269-e9ffdc3bca4d.pdf). Check the deck type on the cover before citing it as results.
- p5 [financial_data]: Anant Raj Limited's Q2 FY27 shows profitability growth materially outpacing top-line expansion — PAT rose to ₹156 Cr (+160% vs Q2FY24) while Revenue was ₹662 Cr (+99%), supported by EBITDA increasing to ₹215 Cr (+144%), signaling pronounced operating leverage. The magnitude of EBITDA and PAT expansion relative to revenue suggests margin improvement is a key driver, although the slide's footnote ('*Includes Other Income') implies some portion of net profit uplift may come from non-operating income rather than pure core-margin gains. The four-quarter progression (Revenue: 332 → 513 → 631 → 662₹ 
- p6 [financial_data]: Anant Raj Limited's H1 FY27 results show top-line scale with disproportionate profitability gains: revenue doubled versus H1 FY24 while EBITDA and PAT rose 165% and 178% respectively, indicating meaningful margin expansion and operating leverage. Revenue reached ₹1,293 Cr (from ₹648 Cr), EBITDA increased to ₹418 Cr (from ₹158 Cr) and PAT to ₹306 Cr (from ₹110 Cr), so profitability scaled faster than the top line. The EBITDA header carries an asterisk noting "Includes Other Income," which could be a contributor to the outsized EBITDA/PAT growth and should be reviewed in the detailed notes.
- p7 [financial_data]: Anant Raj Limited shows a coordinated improvement in returns and capital structure: net debt fell markedly from ₹1,626 Cr in FY21 to ₹50 Cr in FY25 while ROE expanded from 2.1% in FY22 to a peak of 10.2% in FY25 (9.6% in FY26) and ROCE rose to 9.3% by FY26. The simultaneous rise in dividend payout to 50% in FY26 alongside deleveraging indicates management is re-allocating freed cash toward shareholder returns rather than incremental leverage. The small divergence — ROE easing from 10.2% to 9.6% in FY26 while ROCE continued to climb — suggests improving capital efficiency on employed capital ev
- p8 [financial_data]: Anant Raj Limited reported H1 FY27 revenue of ₹ 1,223.20 Cr accompanied by an expanded EBITDA margin of 31.44% (up 421.14 bps YoY), indicating that top-line expansion in the half was matched by meaningful operating leverage. By comparison, Q2 revenue was ₹ 661.53 Cr (up 4.87% YoY) with a 31.72% EBITDA margin (up 395.65 bps YoY), while Data Center revenues of ₹ 115.41 Cr in Q2 and ₹ 205.41 Cr in H1 show the data-center business materially contributing to the half-year outperformance. The margin strength translated into earnings growth — H1 PBT/ PAT of ₹ 373.11 Cr and ₹ 305.68 Cr (up 18.52% and 
  - table 'Q2 FY27 Highlights' (₹ Cr): Highlights :: Revenue from Operations (including income from Data Centers) stood at ₹ 661.53 Cr, up 4.87% YoY; Revenue from Data Center, Infrastructure and Allied services stood at ₹ 115.41 Cr.; EBITDA stood at ₹ 215.37 Cr., up 21.04 % YoY.; EBITDA Margins for the quarter stood at 31.72 % up 395.65 bps YoY from 27.76 %; PBT grew by 14.20% YoY to ₹ 187.78 Cr; PAT grew by 13.25% YoY to ₹ 156.49 Cr; PAT Margins for the quarter stood at 23.05% up 148.82 bps YoY from 21.56 %; Infomerics Valuation and Rating Ltd. has upgraded rating of the Company to ‘A- Stable’ outlook.
  - table 'H1 FY27 Highlights' (₹ Cr): Highlights :: Revenue from Operations (including income from Data Centers) grew by ₹ 1,292.93 % YoY to ₹ 1,223.20 Cr.; Revenue from Data Center, Infrastructure and Allied services stood at ₹ 205.41 Cr.; EBIDTA stood at ₹ 418.11 Cr, up 23.49% YoY.; EBIDTA margins for the H1 FY26 stood at 31.44 % up 421.14 bps YoY from 27.23 %; PBT grew by 18.52 % YoY to ₹ 373.11 Cr; PAT grew by 15.75 % YoY to ₹ 305.68 Cr; PAT Margins stood at 22.99% up 174.82 bps YoY from 21.24 %; Credit Rating improved for Long Term IVR A -/Stable and Short Term IVR A2+
- p9 [strategic_overview]: Anant Raj's Real Estate pipeline shows tangible near-term supply and saleable-area expansion, with approvals and commencements across its Gurugram township (e.g., The Estate One: 5.09 acres / 352 units / 1.22 million sq. ft.; another group housing: 6.38 acres / approx. 1.20 million sq. ft.). The mix of recent commencements (Phase IV: 6.075 acres / ~5 lakh sq. ft.) and imminent approvals (Phase V: 9.11875 acres expected in Q4 FY27), together with delivered or nearly delivered assets (Birla Navya Phase I delivered; Ashok Estate: over 20 Acres / ~1.34 million sq. ft. nearing completion), implies 
  - table 'Real Estate Key Highlights' (): Item | Details :: The Estate One (RERA approval) | RERA approval for the new Group Housing , (The Estate One), spread across 5.09 acres of land in Sector 63 A, Gurugram has been received besides license and other approvals. The project, comprising 352 units, will have approximately built-up area potential of 1.22 million sq. ft. having mix of 3 BHK+SQ and 4 BHK+SQ with ultra-modern amenities and facilities. The Project is to be launched soon.; Another group housing (License pending) | License of another group housing over 6.38 acres in Sector 63 A, Gurugram, is at an advanced stage and expected to be received in Q3 of the current year. The project will have tentative saleable area of approx. 1.20 million sq. 
- p10 [operating_metrics]: Anant Raj Cloud Private Limited's infrastructure rollout has operationalized two data‑centre campuses (combined 28 MW) while targeting an aggressive long‑term aggregate IT load of 357 MW by FY 2031–32, implying a multi‑year buildout and sizeable future capex. The company has set an interim milestone of 63 MW by end‑FY 2026–27 with AI‑enabled infrastructure under the "Ashok Cloud" brand at Manesar and Panchkula, which shows a staged ramp where near‑term deployments must scale quickly to stay on the FY2031–32 pathway. Establishing Anant Raj Cloud Singapore Pte. Ltd. and signing an MoU with Orang
  - table 'Data Center & Cloud Services – Operational metrics' (MW): Metric | Value | Notes :: Operationalized data centre campuses (combined capacity) | 28 MW | two data Centre campuses operationalized; Target aggregate IT load capacity by FY 2031–32 | 357 MW | in North and South India; Expected aggregate IT load capacity by end of FY 2026–27 | 63 MW | with AI enabled Infrastructure/ Workload; Brand for additional cloud services | “Ashok Cloud” | at Manesar and Panchkula; expansion progressing as scheduled; AI enabled services commencement | current financial year | on track to commence AI enabled services; Anant Raj Cloud Singapore Pte. Ltd. | established | wholly owned subsidiary to source clients from Singapore, Southeast Asia and other global markets; Memorandum of Understanding 
- p11 [strategic_overview]: Anant Raj Limited — via its wholly owned Singapore subsidiary and a partnership with Orange Business Services — has executed an MoU with the Government of Haryana, signaling a deliberate move to convert regional data-centre capacity into a channel for international hosting demand and cross-border services. By pairing a government-backed local hosting proposition with a Singapore-based operating arm and an international network services partner, the company positions itself to increase its addressable market outside traditional real-estate operations, which implies an upcoming need for incremen
- p12 [corporate_structure]: Anant Raj Limited's strategic demerger separates its real estate & infrastructure assets from data centre and cloud operations and effects a one-for-one share distribution (eligible shareholders will receive 1 Ashok Cloud share for every 1 Anant Raj share), creating two pure-play listed entities intended to unlock independent market value. Consolidating all Data Centre & Cloud Services into Ashok Cloud centralises offerings (Data Centres, Cloud Services, AI-ready infrastructure, Sovereign Public Cloud, Co-location, DC & DR including migration and backup), which should simplify governance and i
  - table 'DEMERGER JOURNEY' (): Step | Description :: ANANT RAJ LIMITED | One integrated company; Composite Scheme of Arrangement | Approved by the Board of Directors; Consolidation of Data Centre & Cloud Services Business | Into a single entity; Strategic Demerger into Ashok Cloud Ltd. | Dedicated digital infrastructure platform
  - table 'ANANT RAJ LIMITED - REAL ESTATE & INFRASTRUCTURE' (): Offering / Activity :: Residential Townships; Luxury Housing; Commercial Developments; Hospitality; Infrastructure Development; Focused on execution excellence and sustainable growth in real estate and infrastructure
- p14 [strategic_overview]: Anant Raj Limited emphasizes a diversified operating footprint: 11.30 msf of completed residential and commercial projects sits alongside a 28 MW operational data center and cloud services, indicating a mix of traditional real-estate completions and infrastructure assets that can support recurring revenue. The company pairs scale (5 decades of experience and presence across 4 key states) with a meaningful land bank — ~320 acres of prime, debt-free land in Delhi‑NCR — which supports optionality for future development without immediate land financing needs. A completed portfolio that includes 2,
  - table 'Key highlights' (): Highlights :: 5 Decades of Excellence in Real Estate; Presence across 4 Key States of India; 28 MW Operational Data Center along with Cloud Services; Presence across ~320 Acres of Prime, Debt-Free Land in Delhi-NCR; 11.30 msf completed Residential and Commercial Projects; 2,663 Units of Affordable Housing – Completed
- p15 [strategic_overview]: Anant Raj Limited's strategic pivot from traditional real estate into data centers and cloud services accelerated materially from 2021, with a JV pedigree (Aditya Birla in 2019) and a 2024 Rs.1,100 cr. QIP that coincided with operationalising 28 MW IT load — evidence the company is directing capital into high‑capex digital infrastructure. The timeline shows this shift accompanied by continued residential and hospitality activity (Birla Navya, Anant Raj Estate Apartments, Birla Phase 4), implying management is balancing legacy development cashflows while scaling data‑center capacity. The 2020 d
  - table 'Timeline - 50 Years of Excellence: Real Estate Legacy & Proven Execution' (): Year | Event :: 1969-90 | Land Acquisition, Worked as Contractors for Govt. Projects; 1990-2010 | Developed Commercial & Hospitality Projects for Leasing; 2010 | Entered residential real estate & launched one of the largest township in Gurugram; 2012 | Forayed into low-cost housing; 2019 | JV with Aditya Birla Group; 2020 | Demerged*; 2021 | Launched Birla Navya and entered into Data Center Business | Launched Ashok Estate in Sec 63 A, Gurugram; 2022 | 
- p16 [strategic_overview]: Anant Raj Limited's business portfolio is segmented into a Residential Business and an Annuity Business, reflecting a deliberate balance between cyclical project sales (Residential Projects, Luxury Group Housing, *Affordable Housing, Plots & Villas) and recurring-income assets (Data Centers, Commercial Buildings, Hotels, IT Parks & Office Space). The residential arm's spread across luxury, affordable and plots/villas should moderate revenue volatility across housing cycles, while the annuity assets are positioned to generate steadier cashflows to fund development activity. Inclusion of Data Ce
- p18 [strategic_overview]: Anant Raj Limited's Residential Portfolio presents a mix of visible, deliverable assets and pipeline renders — five tiles are labelled 'Actual image/Actual picture' while two are explicitly 'Render image' and one lists a project location (Aashray II, Tirupati), indicating a blend of completed/in-construction projects and future developments. The presence of a named JV (Birla Navya JV) alongside both group and affordable housing tiles suggests the company is pursuing partnership routes and scale-oriented product types to diversify revenue sources. Inclusion of a 'Religious site' and standalone 
  - table 'Residential Portfolio - Projects' (): Project | Caption / note :: Ashok Estate | Actual image; Religious site | Actual image; Group Housing | Render image; The Estate Floors | Actual image; Affordable Housing Projects | Aashray II, Tirupati; Birla Navya JV | Actual picture; Plots & Villas Projects | Actual image; Next Group Housing | Render image
- p19 [pipeline_launches]: Anant Raj Estate in Sector 63A, Gurugram presents a staged portfolio — completed independent floors, sold plots across a 20.14‑acre Ashok Estate, and a luxury apartment launch in Q1 FY26 — linking completed asset conversions to an active near‑term revenue program from apartments. Ashok Estate shows fully realized development activity ("project successfully sold", infrastructure completed, possession delivered in record time) while The Estate Floors have Phase 1 completed and handed over, which together imply limited remaining build‑to‑sell exposure on those assets; by contrast The Estate Apart
  - table 'The Estate Floors (Golf Course Extension, Sector 63A, Gurugram)' (): Section | Details :: Project Highlight | 3-4 bhk luxury floors launched considering the potential demand for luxury homes; Project Status | Independent Floors
Phase 1: Completed, handed over & occupied
  - table 'Ashok Estate (Sector 63A, Gurugram)' (): Section | Details :: Project Highlight | Spread across 20.14 acres of land
Offerings include plots of various sizes; Project Status | Project successfully sold
Development of infrastructure completed
Possession delivered in record time; Expansion Outlook | Construction of dedicated club over 2 acres commenced
- p20 [strategic_overview]: Anant Raj Estate's flagship township combines concentrated near-term delivery with meaningful monetization: management cites expected cash flow of ₹1,000 Cr across phases while identified projects carry estimated revenues from ₹350 Cr (Aashray 2) to ₹2,886 Cr (another luxury group housing), implying substantial cash conversion potential as units complete. Construction is explicitly "in full swing" at The Estate Residences and Aashray 2 and Avarna's phased roll-out shows milestones (fourth phase launched March 2025; third phase completion by April 2027), indicating a clustered delivery window t
  - table 'Project summaries' (): Location | Project Name | Project Highlight | Project Status | Expansion Outlook :: Sector 63A, Gurugram | Avarna Independent Floors / Birla Navya | JV project with Birla Estate Private Ltd; 191 residential plots, planned in 4 phases with 764 luxury independent floors | Fourth phase launched in March 2025; First phase delivered and delivery of second phase commenced.; Completion of third phase by April 2027. | Expected cash flow of ₹1,000 Cr* across all phases; Sector 63A, Gurugram | The Estate Residences | High rise luxury residences with 248, 4 BHK units; Spread across 5.43 acres with saleable area of 0.99 msf. | Construction & development is in full swing; Achieved an impressive average selling price of ₹18,000/sq.ft. | Upcoming Luxury Group Housing (The Estate One) with
- p21 [pipeline_launches]: The Estate One packs 352 premium residences onto a 5.09-acre site in Sector 63A, Gurugram, and the combination of a limited land area with exclusively 3 BHK/4 BHK units signals a dense, amenity-led luxury product positioned to capture high-end demand in the Golf Course Extension Road micro-market. Securing a full suite of pre-launch approvals — Revised FAR, Green Building FAR, Zoning Plan, AAI clearance, Building Plan — plus RERA reduces execution and regulatory risk and supports an imminent market introduction. The integrated clubhouse and retail components complement the unit mix and locatio
  - table 'Project highlights' (): Attribute | Detail :: Project name | The Estate One; Status | Upcoming luxury residential development, proposed for launch shortly; Location | Sector 63A, Gurugram; within Anant Raj Estate, Golf Course Extension Road, Gurugram; Site area | 5.09 acres; Number of residences | 352 premium residences; Apartment mix | 3 BHK and 4 BHK; Staff accommodation | Dedicated staff accommodation; Positioning / amenities | Envisioned as an integrated lifestyle development with a clubhouse and retail amenities
- p23 [operating_metrics]: Anant Raj Limited’s portfolio mixes development-stage and cash-generating commercial assets: Ashok Tower (0.80 acres / 1,60,000 sq. ft.) is a development with explicit lease-rental guidance, while the Sector 44 and Panchkula assets (0.12 msf and 0.44 msf leasable) are largely operational and leased. The Sector 44 asset is LEED-certified and fully leased (built on 8,400 sq. mts.), and Panchkula already hosts a 7 MW data center with part-leased space while planning a 50 MW adjacent expansion, combining immediate rental cash flows with higher-margin data-center growth optionality. Ashok Tower's s
  - table 'Ashok Tower, Ashok Estate, Sector 63 A, Gurugram - Project Details' (): Detail :: To be developed in 0.80 acres having branded outlets and 2 Screen Multiplex; Comprises of commercial shops and offices having total space of 1,60,000 sq. ft.; To be operated on lease model; Lease rental expected: ₹.100 per sq.ft./month; Target date of completion: FY2029
  - table 'Commercial Building @ Sector 44, Gurugram - Project Details' (): Detail :: Built on a land area of 8,400 sq. mts.; Total leasable area of 0.12 msf.; LEED certified Grade A building; Fully operational & leased; Similar projects are proposed in Sector 63 A, Gurugram
- p24 [strategic_overview]: Anant Raj Limited's hotel assets combine modest current operational leasing (Anant Raj Center 1: 70,000 sq.ft; Anant Raj Center 2: 90,000 sq.ft) with a materially larger development runway (4.90 lakh sq.ft and 6.10 lakh sq.ft) and projected incremental rentals of ₹55 Cr and ₹75 Cr p.a., indicating that most near-term income upside is delivery- and approval-driven. Center 1 already has approval to increase FSI from 0.15 to 1.75 and is progressing construction, which makes its ₹55 Cr p.a. uplift more actionable; Center 2's ₹75 Cr p.a. upside remains conditional on securing the same FSI approval.
- p26 [operating_metrics]: Anant Raj Limited is targeting a step‑change in scale — a roadmap to 357 MW of data‑center IT load driven by phased expansion (21 → 50 → 107 → 357 MW) and concentrated additions of 200 MW at Rai plus 50 MW in Andhra Pradesh — all slated to be operational by 2032, implying an aggressive multi‑year buildout. The acceleration in capacity amplifies the strategic importance of non‑financial enablers highlighted on the slide (TIA Tier III certification, land availability, strategic partnerships and cloud service partnerships), meaning certification and site readiness will be key to realizing revenue
  - table 'Key Drivers Fueling Our Growth' (): Driver :: Strategic Partnerships; TIA certifications Tier III Certificate; Ready Commercial Property and Land Availability for major expansions; Partnership for development of cloud services; Advanced DC Design and Low Power Usage Efficiency; Cost advantage due to preowned facility and land; End-to-End Services Ranging from Colocation to Cloud Platform Solutions; Favourable Macro & Regulatory Factors
- ... 11 more slides not shown (budget 18 KB); read `stocks/ANANTRAJ/ppt/Q2FY27/PPT_ANANTRAJ_Q2FY27_7320cc6d8ce24af6d2d73ae6.json` for them.

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-10-28 [Q3 Financial Performance; +0.95/-0.0]: Anant Raj Ltd reported a consolidated net profit of 1.57 billion rupees and consolidated revenue from operations of 6.62 billion rupees for the September quarter.
- 2026-10-28 [Data Center Expansion and Strategic Partnership; +0.95/-0.0]: Anant Raj Ltd operationalized two data center campuses with a combined capacity of 28 MW. Additionally, its Singapore unit, in collaboration with Orange Business Services, signed a Memorandum of Understanding (MOU) with the Government of Haryana to expand the reach of Haryana-based cloud and data center services into international markets.
- 2026-10-28 [Residential Project Regulatory Approval; +0.9/-0.0]: Anant Raj Ltd received the RERA (Real Estate Regulatory Authority) registration certificate for its residential project, 'The Estate One,' indicating regulatory approval for the development.
- 2026-10-07 [Strategic Expansion in Cloud & Data Centers with International Focus; +0.95/-0.02]: Anant Raj Cloud Singapore (a subsidiary of Anant Raj Ltd) and Orange Business Services Singapore have signed an MoU with the Haryana government to promote the state as a global destination for data workloads, cloud services, and AI infrastructure. This partnership aims to facilitate hosting overseas data in Haryana and market Anant Raj's 'Ashok Cloud' and data center services internationally. This
- 2026-09-25 [Anant Raj's Ambitious Data Center Expansion & Self-Funding Strategy; +0.85/-0.0]: Anant Raj Ltd. is embarking on a substantial Rs.25,000 crore investment to expand its data center capacity to 357 MW across India by 2032. The company plans to fund this expansion primarily through internal accruals, utilizing cash generated from its real estate business and the rapidly growing data center revenues, thereby avoiding external debt or equity. This strategy makes Anant Raj an excepti
- 2026-09-25 [Rapid Data Center Revenue Growth and Business Carve-out; +0.8/-0.0]: Anant Raj's data center business is demonstrating significant revenue growth, increasing from Rs.35.47 crore in Q2FY26 to Rs.90 crore in Q1FY27, now contributing approximately 14% to the company's quarterly operating revenue. The company targets Rs.650 crore in data center revenue this fiscal year, with potential to reach Rs.1,200 crore from 63 MW capacity. This strong performance is critical for 

## 9. Manager comments (DB `company_comment`, read only)

**2026-09-15 (SCNM_0027, Manu)**

DC business contributes 14% to total revenue and 35% to the EBITDA, DC capex planned is 3000 cr funded through 1000 of available fund + 2000 of internal accruals. 
Anant Raj is priced as a data centre story while the cash to build the data centres has to come out of a residential business whose launches keep slipping. Motilal Oswal reiterated Buy twice with a SoTP target of Rs 710 against CMP of Rs 606-616, of which Rs 12,300 cr is the DC and cloud arm alone; the board has approved a composite scheme to demerge that arm into ACPL and list it separately. The forward book is RERA-cleared Group Housing 2 at about 0.90 msf and Rs 2,000-2,200 cr GDV slated for Q2 FY27, an FY27 launch pipeline of Rs 5,000-5,500 cr, and DC capex of Rs 3,000 cr across FY27-28 against Rs 1,000 cr in hand, toward 63MW by FY27. the problem : Roughly four quarters at 28MW while the headline target went up by 50MW. Getting to 63MW by March 2027 means adding 35MW in three quarters after adding about zero in four. The delay history is consistent, not one-off.
Nomura on 24 June cut its target to Rs 650 from Rs 700 and its FY26-29 EBITDA CAGR to 30-35% from 50% on what is being relied upon - cloud ramp delays and slower residential launches. Motilal flags the same risks plus FY28E FCF of -Rs 280 cr and post-demerger promoter dilution. At 37.1x against a 24.1x median and 28.5x forward, with the stock down 13.9% over a year and 38.1% year to date, the fall has not made it cheap. Hold; a GH2 launch that actually prints in Q2 changes it, a slip or a QIP to plug the capex gap makes it a candidate for reiteration.

**2026-09-15 (SCTR_0010, Manu)**

DC business contributes 14% to total revenue and 35% to the EBITDA, DC capex planned is 3000 cr funded through 1000 of available fund + 2000 of internal accruals. Anant raj looks to be betting on the data centre aggressively with real estate business is becoming the funding source for this capex. It better to relook at the firm once the demerger of the DC business concludes. 
Anant Raj is priced as a data centre story while the cash to build the data centres has to come out of a residential business whose launches keep slipping. Motilal Oswal reiterated Buy twice with a SoTP target of Rs 710 against CMP of Rs 606-616, of which Rs 12,300 cr is the DC and cloud arm alone; the board has approved a composite scheme to demerge that arm into ACPL and list it separately. The forward book is RERA-cleared Group Housing 2 at about 0.90 msf and Rs 2,000-2,200 cr GDV slated for Q2 FY27, an FY27 launch pipeline of Rs 5,000-5,500 cr, and DC capex of Rs 3,000 cr across FY27-28 against Rs 1,000 cr in hand, toward 63MW by FY27. Nomura on 24 June cut its target to Rs 650 from Rs 700 and its FY26-29 EBITDA CAGR to 30-35% from 50% on what is being relied upon - cloud ramp delays and slower residential launches. Motilal flags the same risks plus FY28E FCF of -Rs 280 cr and post-demerger promoter dilution. At 37.1x against a 24.1x median and 28.5x forward, with the stock down 13.9% over a year and 38.1% year to date, the fall has not made it cheap. Hold; a GH2 launch that actually prints in Q2 changes it, a slip or a QIP to plug the capex gap makes it a candidate for reiteration.

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **DC capacity** (ai_dc / dc_platforms): MW operational / under construction / planned; additions vs the stated plan. Source: PPT, concall
- **Contracted / pre-leased capacity** (ai_dc / dc_platforms): MW contracted or leased; named hyperscaler or enterprise customers. Source: PPT, concall, news
- **DC revenue / EBITDA** (ai_dc / dc_platforms): DC segment revenue and EBITDA where disclosed; rent per MW. Source: PPT
- **Capex and funding** (ai_dc / dc_platforms): capex per MW; funding (equity, JV, debt). Source: PPT, concall

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

