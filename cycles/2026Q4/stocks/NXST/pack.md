# NXST: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** concall (not posted); broker (none this quarter)

**Nexus Select Trust**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/NXST/`.

- **realty** (SCTR_0010): held, start weight 6.87%; sub-sector **Retail REITs** (from smallcase_meta segment)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs  cr; rank (trading universe) 337; GICS Retail REITs; last results .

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
- Shareholding 2026-11-20 vs 2026-08-31: promoter 21.59% (-0.71 pp), MF 17.37% (0.89 pp), FII 10.68% (-0.38 pp), pledged 21.57%
- Street:  recommendations, buy ratio  (3m ago )
- Quant percentiles: quality , STG , LTG 17.5334, value , RS 1y , momentum ; bottom-quintile: quality [cutoff: 0.98185, got: nan], stg [cutoff: 1.1653, got: nan], ltg [cutoff: 0.638753, got: 0.608489], value [cutoff: 0.49325, got: nan], rs1yr [cutoff: 0.7344, got: nan], momentum [cutoff: 0.70165, got: nan], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 1 |

Fail comment: sdp_gt100 [cutoff: 0.2, got: nan],  promoter_pledged [cutoff: 39.4469, got: 99.9164], pledged_shareholding [cutoff: 17.1442, got: 21.5722],    . All checks failing (incl. soft): sdp_gt100 [cutoff: 0.2, got: nan],  sdp_smlcap [cutoff: 0.2, got: nan],  promoter_pledged [cutoff: 39.4469, got: 99.9164], pledged_shareholding [cutoff: 17.1442, got: 21.5722],  roe [cutoff: 5.52644, got: nan], sdp [cutoff: 0.2, got: nan],  net_income_1y_cagr [cutoff: -28.9608, got: nan], net_income_3y_cagr [cutoff: -9.78537, got: nan], fy1_eps_growth_smart_est [cutoff: -10.857, got: nan], fy2_eps_growth_smart_est [cutoff: 2.37227, got: nan],  fwd_pe_1y [cutoff: 74.0258, got: nan], fwd_pe_1y_smart_est [cutoff: 73.0106, got: nan], fwd_pe_2y_smart_est [cutoff: 52.8981, got: nan], pe [cutoff: 92.6869, got: nan], pe_dist_median [cutoff: 2.80839, got: nan],  quality_score [cutoff: 0.98185, got: nan], stg_score [cutoff: 1.1653, got: nan], ltg_score [cutoff: 0.638753, got: 0.608489], value_score [cutoff: 0.49325, got: nan], rs1yr_score [cutoff: 0.7344, got: nan], momentum_score [cutoff: 0.70165, got: nan], .
Liquidity: avg Rs 8.4373 cr/day; % days 93.2203; one-mil % 1.1852; max 6.3542.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/NXST/quarterly.csv` <- https://www.screener.in/company/NXST/consolidated/ (consolidated, pulled 2026-12-09). Check vs workbook net income: **no workbook series** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 557.0 | 3.0 | 378.0 | 68.0 | 21.0 | 159.0 | 110.0 | 0.73 |
| Dec 2024 | 594.0 | 4.0 | 405.0 | 68.0 | 39.0 | 193.0 | 119.0 | 0.78 |
| Mar 2025 | 580.0 | 7.0 | 398.0 | 69.0 | 35.0 | 181.0 | 114.0 | 0.75 |
| Jun 2025 | 614.0 | 11.0 | 421.0 | 69.0 | 26.0 | 180.0 | 120.0 | 0.79 |
| Sep 2025 | 631.0 | 13.0 | 428.0 | 68.0 | 21.0 | 172.0 | 132.0 | 0.87 |
| Dec 2025 | 671.0 | 13.0 | 451.0 | 67.0 | 23.0 | 204.0 | 139.0 | 0.92 |
| Mar 2026 | 652.0 | 12.0 | 428.0 | 66.0 | 23.0 | 187.0 | 12.0 | 0.08 |
| Jun 2026 | 681.0 | 11.0 | 469.0 | 69.0 | 25.0 | 227.0 | 157.0 | 1.03 |
| Sep 2026 | 670.0 | 6.0 | 457.0 | 68.0 | 29.0 | 217.0 | 273.0 | 1.81 |

## 3. Return since the last rebalance

- realty: -3.9% (2026-09-16 -> 2026-12-03); vs benchmark -19.9 pp; contribution -0.27 pp; peers (0) %; sub-sector  pp; stock-specific  pp  [source: realty_tracker\rebalance_2026Q4\data\returns_SCTR_0010.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/NXST/Q2FY27/`)

No Q2FY27 concall in S3 or on screener.in (not posted). 

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 9.0** (previous 9.0 at 2026-09-07); NA: mgs, rss, bos, brs; caps: Excluded from composite (NA — source absent): MGS, RSS, BOS, BRS — qs_weighted averaged over 2 of 6 dimensions; sector label: Unknown

**MGS (management narrative): NA** (previous NA)
- no concall score for NXST in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**RSS (risks from the call): NA** (previous NA)
- no concall score for NXST in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BOS (brokers' opinion): NA** (previous NA)
- no broker score for NXST in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**BRS (brokers' risks): NA** (previous NA)
- no broker score for NXST in Q2FY27 anchored at or before 2026-12-01 (1 in another quarter)

**NPS (news positives): 8** (previous 8)
- Anchor item: Acquisition of the under-construction Galaxy Complex in Guwahati (~Rs 1,600 crore) adding a 0.5 msf Nexus Galaxy Mall and a 164-key Hyatt Regency Hotel, marking entry into Northeast India and positioned as accretive to NOI/DPU with a plan to nearly double leasable area to 18–20 msf by FY30 (items dated 2026-09-09 and 2026-09-11)
- Strategic Kolkata expansion via acquisition of Diamond Plaza Mall for Rs 355 crore, a fully tenanted Grade-A asset in a low-vacancy (1.3% in H1 2026) market with expected 10–20% rent appreciation over 3–5 years, taking the portfolio to 20 malls across 15 cities (items dated 2026-11-24)
- Strong operating and distribution outlook: Q1FY27 total NOI up 11% YoY to Rs 510 crore, retail NOI Rs 460 crore, consumption +17% YoY, 96% occupancy; FY27 NOI guidance Rs 2,050–2,070 crore and DPU of Rs 9.8–10 (+9% vs FY26) (item dated 2026-09-11)
- Successful financing: accepted bids for Rs 6 billion floating-rate bonds at 162 bps over 3M OIS/Mibor with AAA ratings from ICRA and Crisil and Deutsche Bank anchoring Rs 1.8 billion, supporting growth initiatives (items dated 2026-11-23 and 2026-11-30)

**NNS (news negatives): 10** (previous 10)
- No articles in the window report enforcement actions (SEBI/ED/CBI/IT), fraud/accounting issues, defaults, or bankruptcy involving Nexus Select Trust
- No company-specific adverse events such as customer disputes, accidents, missed guidance, or executive exits are reported; the leadership news is an MD & CEO designate appointment (neutral-to-positive) dated 2026-10-12
- A broker commentary noting potential risks (reliance on top malls, macro consumption slowdown) is analytical and not a realized negative event; it also does not meet the negative-margin threshold (item dated 2026-09-11)
- Overall coverage is dominated by accretive acquisitions and successful funding, with neutral quarterly disclosures and no negative developments specific to the company in this period

## 6. Broker reports (S3 `aiBrokerReport_output/NXST/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

No Q2FY27 broker report in S3.
## 7. Investor presentation Q2FY27

Source: S3 `aiPPT_output/NXST/Q2FY27/PPT_NXST_Q2FY27_957725ac265303931b30ceee.json` (15 pages; original https://www.bseindia.com/stockinfo/AnnPdfOpen.aspx?Pname=1e340398-f69d-4db5-8fa8-fc5bafe7db45.pdf). Check the deck type on the cover before citing it as results.
- p3 [operating_metrics]: India retail is facing material Grade‑A supply tightness: 10-12M sf of demand versus only 5-6M sf of new Grade‑A supply through 2028 (roughly ~2X), which should create acute leasing competition and support rents/occupancy. This supply imbalance coincides with strong underlying demand — organized consumption growing at a 15% CAGR with the share of organized consumption rising from 10% (FY24) to 12% (FY28F) — and a meaningful influx of international concepts (25+ new foreign brands entered India in 2025), amplifying demand at premium malls. Growth is geographically broadening as well: Tier‑II su
- p4 [operating_metrics]: Nexus Select Trust's retail platform pairs very high occupancy with material tenant sales — 97% leased occupancy alongside INR 14k Cr+ annual tenant sales across 22 malls — signalling strong rent capture and consumer engagement per mall. The portfolio's scale (~11M sf completed and 1.2M sf in retail development) combined with ~1100 brands across 3200+ stores provides diversified tenant exposure and a visible pipeline to grow gross leasable area. Low reported leverage (18% LTV) together with 14 Cr+ annual footfall supports the balance-sheet capacity to fund development and suggests operational 
  - table 'Key metrics' (): Metric | Value | Context :: Malls | 22 Malls | Across 17 cities(1); Brands | ~1100 Brands | Across 3200+ stores; Completed Retail Area | ~11M sf | ; Retail Development | 1.2M sf | ; Leased Occupancy | 97% | ; Annual Tenant Sales | INR 14k Cr+ | ; LTV | 18% | ; Annual Footfall | 14 Cr+ | 
  - table 'Map legend' (): Symbol | Meaning :: Blue dot | Completed Assets; Gold star | Development Partnerships
- p5 [operating_metrics]: Nexus Select Trust's 12% Retail NOI CAGR combined with a 2.2M sf platform footprint and INR 365 Cr of stabilised NOI addition shows the portfolio is converting scale into incremental cash flow, which helps explain the 2X return to IPO investors versus a 1.3x Nifty 50 benchmark. Robust demand metrics — 10% consumption CAGR together with a 20%+ re-leasing spread on 5M sf — and a 24% IRR imply leasing-driven rent resets and high redeployment returns rather than purely valuation expansion. Together these data point to a business model where operational outperformance (consumption and re-leasing sp
  - table 'Key performance metrics' (): Value | Metric :: 12% | Retail NOI CAGR; 10% | Consumption CAGR; 2.2M sf | Area across 6 assets; 20%+ | Re-leasing spread on 5M sf area; 24% | IRR; INR 365 Cr | Stabilised NOI addition
- p6 [strategic_overview]: Nexus Select Trust's relationships with ~1100 brands position the portfolio as the primary gateway for international retailers entering India, shown by multiple "first-in-country" and "first-in-city" flagship openings (Foot Locker, Nespresso, YSL, NARS, Apple, Lego). The mix of fashion, beauty, technology and specialty flagship tenants suggests category diversification that should support footfall and leasing resilience, while the ability to secure inaugural stores implies negotiating leverage for premium positioning or longer-term commitments. That said, a concentration of headline "first" la
  - table 'Showcase tenant brands (as pictured)' (): Brand | Store type :: Foot Locker | First-in-country store; Nespresso | First-in-country store; YSL | First-in-country store; NARS | First-in-country store; Apple | First-in-city store; Lego | First-in-city store
- p7 [strategic_overview]: Nexus Select Trust's curation of premium, high‑growth retail categories — Jewellery; Watches And Eyewear; Designer Fashion; Beauty; F&B; and Fast Fashion / D2C — signals a strategic tilt toward tenant mixes that should increase spend-per-visitor and underpin rental growth rather than competing on volume-driven, low-margin retail. Concentrating on experience-led (F&B, Beauty) and aspirational (Designer Fashion, Watches, Jewellery) tenants implies longer dwell times and stronger cross-shopping, supporting higher occupancy quality and leasing reversion opportunities across the portfolio. While th
- p8 [strategic_overview]: Nexus Select Trust is deliberately combining digital customer capture (NexusOne app) with immersive, on-ground activations (Nexus AI‑Verse Diwali campaign, large-scale Durga Puja events and anamorphic cuboids) to convert first‑party data into demand-generation and differentiated mall experiences. By pairing customer data with targeted festival campaigns and convenience-focused amenities (Nexus Elante Lounge), management is prioritising footfall quality and tenant mix premiumisation rather than pure GLA expansion, which should support higher spend per visitor if execution sustains. The presenta
- p9 [operating_metrics]: Nexus Shantiniketan's post-acquisition performance shows that a modest occupancy uplift (800bps) combined with a much larger increase in spend per visitor (+2.7X) delivered almost equivalent NOI expansion (+2.6X), indicating management translated higher consumption into cashflow. The divergence between the relatively small occupancy gain and outsized consumption growth implies per-customer spending and tenant mix drove the majority of margin improvement rather than pure footfall recovery. If replicated across assets, the near-parity of consumption and NOI multipliers signals tangible operating
  - table 'Performance since acquisition (2021)' (): Occupancy ramp-up | Consumption growth | NOI growth :: 800bps | +2.7X | +2.6X
- p10 [financial_data]: Nexus Select Trust targets a doubling of portfolio NOI from INR 1,930 Cr in FY26 to INR 3,800 Cr by FY30E, with the shortfall explicitly sourced from +745 INR Cr of incremental organic NOI and +1,125 INR Cr from future acquisitions. The planned FY30E outcome therefore depends more on acquisitions than on organic growth alone, since the acquisitions contribution (+1,125) exceeds the organic uplift (+745). Management qualifies these figures as estimates and notes the acquisitions contribution includes stabilised NOI from announced assets (Diamond Plaza, Nexus Runwal Gardens Mall, Galaxy Complex)
- p11 [strategic_overview]: Nexus Select Trust's presentation of embedded levers suggests NOI growth can come from reversion and operational levers rather than relying solely on new asset additions: a large contracted base provides income stability while material mark-to-market (MTM) opportunity (~50% gross rentals expiring by FY30) creates a concentrated re-letting/upside event. The coexistence of contracted growth ("embedded in every contract") with concentrated expiries implies predictable near-term cashflows and a clear pathway for NOI upside if market rents improve. Retail-specific drivers — turnover-linked rent mec
- p12 [strategic_overview]: Nexus Select Trust is prioritizing inorganic expansion by targeting entry into 10 new cities while leveraging a footprint of 15 existing markets, signaling a strategy that pairs selective new-market penetration with density in current markets. The company quantifies the plan with 6 pipeline assets totaling ~4M sf which underpin an aggressive 35-mall target by 2030, implying meaningful near-term asset additions rather than incremental refurbishments. Management intends to deepen presence where completed assets already exist, pursue creative deal structures (e.g., forward purchase) and expand in
  - table 'Pipeline targets' (): Pipeline assets | Area | Malls Target by 2030 :: 6 | ~4M sf | 35
- p13 [strategic_overview]: Nexus Select Trust's growth thesis is driven by a structural 2x demand-to-supply imbalance which, paired with a 90%+ retail focus and 88%+ turnover-linked leases, implies stronger rent capture and visibility versus a commodity retail exposure. Its pan-India scale — 22 malls across 17 cities and relationships with ~1,100 brands — provides tenant diversification and operational leverage that should help underwrite leasing and occupancy execution, while experienced leadership reduces execution risk. However, roughly ~50% of gross rentals expiring by FY30 creates a concentrated near-term re-pricin
  - table 'Why Nexus Is Positioned For Growth - Key Points' (): No | Theme | Detail :: 01 | Favorable Demand-Supply | 2X Demand vs Supply; 02 | Play On Organized Retail | 90%+ Retail focused platform with 88%+ turnover-linked leases; 03 | Pan-India Platform | India's largest retail platform with 22 malls across 17 cities; 04 | Power of Platform | Highly experienced leadership team with deep tenant relationships across 1,100 brands; 05 | Near Term Re-pricing | ~50% of gross rentals expiring by FY30; 06 | Acquisition-Driven Growth | Targeting 35 malls by 2030, 6 malls in pipeline (Fortress balance sheet with $1B debt headroom)

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-11-30 [Bond Issuance and Funding; +0.6/-0.1]: Nexus Select Trust, a real estate investment trust (REIT), successfully accepted bids for 6 billion rupees ($64.52 million) worth of bonds. These bonds have a maturity period of three years and one month and will pay a coupon rate of 162 basis points above the three-month overnight index swap, payable quarterly. The issuance received a strong AAA rating from both Crisil and Icra, indicating high c
- 2026-11-24 [Strategic Acquisition of Diamond Plaza Mall in Kolkata; +1.0/-0.0]: Nexus Select Trust, backed by Blackstone, has acquired Diamond Plaza Mall in North Kolkata for Rs. 355 crore. This strategic acquisition expands the REIT's presence in eastern India, complementing its existing management of South City Mall in Kolkata. The Grade A retail asset, spanning 3.96 lakh sq ft, is located in a dense catchment area with limited competition and historically low vacancy rates
- 2026-11-23 [Fundraising through Floating-Rate Bonds; +0.3/-0.0]: Nexus Select Trust, India's first listed retail REIT, is planning to raise up to Rs6 billion (approximately $65 million) through the issuance of long three-year floating-rate bonds. These bonds will mature in three years and one month (due December 19, 2029) and will pay a coupon of 162 basis points over the three-month Mibor Overnight Index Swap (OIS), implying an indicative yield of 7.66%. Deuts
- 2026-11-03 [Q3 FY24 Financial Performance; +0.0/-0.0]: Nexus Select Trust announced its consolidated financial results for the September quarter. The company reported a consolidated revenue from operations of 6.7 billion rupees and a consolidated profit of 2.73 billion rupees for the period.
- 2026-10-12 [New Managing Director & CEO Designate Appointed; +0.2/-0.0]: Nexus Select Trust has announced the appointment of Siddharth Nawal as its Managing Director & Chief Executive Officer Designate.
- 2026-10-12 [Approval for Fund Raising via Debentures and Commercial Papers; +0.7/-0.1]: Nexus Select Trust has approved raising funds up to 7.50 billion rupees through Non-Convertible Debentures and up to 2.20 billion rupees via Commercial Papers. This indicates the company's intent to secure capital for its operations or future growth initiatives.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- realty: sector config not ported yet; use the KPI table in `realty_tracker/CLAUDE.md`.

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

