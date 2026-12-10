# GVT&D: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**GE Vernova T&D India Ltd**. Built 2026-12-09 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/GVT&D/`.

- **infra** (SCTR_0005): universe; sub-sector **heavy_electrical** (from universe.csv)
- **ai_dc** (SCNM_0027): held, start weight 6.00%; sub-sector **electrical_infra** (from universe.csv)

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 113,454 cr; rank (trading universe) 106; GICS Heavy Electrical Equipment; last results 2026-10-30.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 3,066 cr | -60 cr | -1.9 | -50 cr | -4.38 | -4.5 | 0.21 | 8 cr | -17 cr |
| 2023 | 2,773 cr | 89 cr | 3.2 | -1 cr | 0.23 | -0.1 | 0.25 | -37 cr | -54 cr |
| 2024 | 3,168 cr | 287 cr | 9.1 | 181 cr | 7.03 | 15.6 | 0.03 | 518 cr | 489 cr |
| 2025 | 4,292 cr | 780 cr | 18.2 | 608 cr | 23.76 | 40.3 | 0.02 | 904 cr | 816 cr |
| 2026 | 6,206 cr | 1,662 cr | 26.8 | 1,233 cr | 50.08 | 55.3 | 0.01 | 1,710 cr | 1,521 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 1,437 cr; 1y / 3y TTM NI CAGR 56.216 / 197.089; quality comment: valid data
- Net cash Rs 1,526 cr at 31-Mar-26 (total debt 24 - cash 1,550, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 2,463 cr at 30-Sep-26; gross debt FY21 316, FY22 226, FY23 273, FY24 42, FY25 35, FY26 24. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 42.17; P/E 79.0 vs GICS industry-group (Capital Goods) median 26.0: a peer-group median, NOT the stock's own history; fwd P/E 1y / 2y 69.8 / 54.6
- Estimates: FY1 revenue growth 32.449; FY1 / FY2 EPS growth 8.363 / 38.363
- Price: close 4,431.00; change 1m / 3m / 6m / 1y 10.2% / 2.5% / -10.8% / 53.8%; distance from 52-week high -21.6%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 51.00% (0.00 pp), MF 16.26% (1.56 pp), FII 19.16% (-3.73 pp), pledged n/a%
- Street: 18 recommendations, buy ratio 0.944444444444444 (3m ago 0.764705882352941)
- Quant percentiles: quality 91.0426, STG 85.623, LTG 94.5022, value 7.3314, RS 1y 87.9688, momentum 64.3917; bottom-quintile: value [cutoff: 0.49325, got: 0.3165], 

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Fail comment:     . All checks failing (incl. soft):      fwd_pe_2y_smart_est [cutoff: 52.8981, got: 54.6427],  value_score [cutoff: 0.49325, got: 0.3165], .
Liquidity: avg Rs 334.8498 cr/day; % days 96.6102; one-mil % 0.0299; max 0.1102.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/GVT&D/quarterly.csv` <- https://www.screener.in/company/GVT%26D/ (standalone, pulled 2026-12-09). Check vs workbook net income: **match** 

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 1108.0 | 59.0 | 205.0 | 18.0 | 4.0 | 194.0 | 145.0 | 5.65 |
| Dec 2024 | 1074.0 | 28.0 | 180.0 | 17.0 | 26.0 | 190.0 | 143.0 | 5.57 |
| Mar 2025 | 1153.0 | 26.0 | 252.0 | 22.0 | 21.0 | 256.0 | 186.0 | 7.28 |
| Jun 2025 | 1330.0 | 39.0 | 388.0 | 29.0 | 16.0 | 390.0 | 291.0 | 11.37 |
| Sep 2025 | 1538.0 | 39.0 | 396.0 | 26.0 | 19.0 | 401.0 | 299.0 | 11.7 |
| Dec 2025 | 1701.0 | 58.0 | 455.0 | 27.0 | -51.0 | 390.0 | 291.0 | 11.36 |
| Mar 2026 | 1637.0 | 42.0 | 445.0 | 27.0 | 43.0 | 469.0 | 352.0 | 13.74 |
| Jun 2026 | 1836.0 | 38.0 | 461.0 | 25.0 | 42.0 | 487.0 | 363.0 | 14.18 |
| Sep 2026 | 2027.0 | 32.0 | 550.0 | 27.0 | 50.0 | 580.0 | 431.0 | 16.85 |

## 3. Return since the last rebalance

- infra: 1.7% (2026-09-16 -> 2026-12-03); vs benchmark -5.0 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]
- ai_dc: 0.4% (2026-09-17 -> 2026-12-03); vs benchmark -5.7 pp; contribution 0.03 pp; peers (8) -1.3%; sub-sector -7.4 pp; stock-specific 1.7 pp  [source: ai_dc_theme\rebalance_2026Q4\data\returns_SCNM_0027.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/GVT&D/Q2FY27/`)

Call: 2026-11-05; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/88464.pdf

**Summary**

Management struck a confident but measured tone, saying the business delivered strong growth while keeping profitability near the top of its target range. Second-quarter order intake rose 52% year on year to INR24.4 billion and revenue increased 32% to INR20.3 billion, while the backlog stood at INR214.4 billion, or more than three years of revenue, giving the company visibility into future conversion. EBITDA reached INR5.5 billion, equal to 27.1% of revenue, and management reiterated full-year margin guidance in the mid-20s even though the recent run rate was higher, noting that mix can create quarter-to-quarter variability. Cash generation remained strong, with INR10.1 billion produced in the first half and cash and equivalents at about INR32.5 billion, supporting a net zero debt position. Management emphasized disciplined execution, broad-based demand in domestic transmission and exports, localization, and continued capacity investment, including roughly INR1,100 crores of capex. Near term, it expects domestic ordering to stay strong, hopes to close a U.S. export order in the second half, and does not expect meaningful HVDC revenue contribution this year or next, with ramp-up only from FY28 onward.

**Positives**

- **Strong order intake and backlog momentum**: The company is seeing robust demand conversion across its core transmission and grid businesses, with second-quarter order book at INR24.4 billion, up 52% year on year, and first-half intake at roughly INR35.8 billion, up 11% year on year. Backlog remains very strong at about INR214.4 billion, providing substantial multi-year revenue visibility and supporting management’s confidence in converting the book profitably over the coming years.
- **Execution strength and revenue growth**: Operational execution remains strong, with quarterly revenue rising 32% year on year to INR20.3 billion and first-half revenue increasing 35% to INR38.6 billion. The company also commissioned multiple network augmentation projects in India and overseas, including substations, GIS stations, reactors, and transformer packages, demonstrating effective project delivery and reinforcing its ability to translate orders into revenue.
- **Profitability and cash generation resilience**: Profitability improved meaningfully, with profit before tax rising to INR5.8 billion from about INR4 billion a year earlier and profit after tax reaching INR4.3 billion. EBITDA came in at INR5.5 billion, or 27.1% of revenue, at the upper end of the mid-20s guidance range, while H1 EBITDA margin was about 26.2%. The business also generated INR10.1 billion of cash in the first half, lifting cash and cash equivalents to about INR32.5 billion and leaving the company in a net zero debt position with negligible finance costs.
- **High-quality backlog and balanced customer mix**: The order book remains well diversified and de-risked, with private customers and central utilities/PSUs forming the overwhelming majority of backlog. Management also highlighted a healthy balance between domestic and export business, which helps reduce concentration risk and supports a more secure earnings profile.
- **Strength in exports and broader geographic demand**: Export momentum remains an important positive driver, with equipment and automation orders coming from North America, Europe, the Middle East, Africa, and other regions. Export orders accounted for a meaningful share of both quarterly and half-year revenue, and underlying normal export inflow was described as materially stronger than last year, supported by broader investment activity, tighter supply chains, and certification work completed over the past year.
- **HVDC and next-generation grid opportunity pipeline**: The company sees HVDC, STATCOM, energy storage, and other advanced grid solutions as key future growth areas, supported by a strong pipeline and structural grid modernization trends. Management expects at least two to three HVDC projects next year, while also pointing to meaningful future STATCOM ordering in India and a larger addressable market as transmission systems become more digitalized and renewable-integrated.
- **Localization and supply-chain improvement**: Localization has advanced materially, especially in HVDC, where transformers, valves, controls, and engineering support are largely already developed or manufactured in India. This reduces supply-chain risk, improves sourcing security, and strengthens competitiveness for future bids, while the company continues to deepen localization through capex and vendor development.
- **Strategic benefits from Trench-related synergies**: The Trench acquisition is viewed as a positive strategic catalyst because it should improve access to critical components such as bushings and coils, enhance control over the supply chain, and strengthen the company’s position in HVDC and STATCOM opportunities. Management sees these synergies as improving competitiveness and supply security in India, which could support future order wins and execution.
- **Capacity expansion and operating leverage**: The company is progressing a roughly INR10 billion capacity expansion program, with about 20% already incurred, and more than 90% of investment is being directed to existing plants. This approach supports integrated expansion, reduces capex intensity versus peers, and should help unlock operating leverage, higher absolute earnings, and strong return on equity as the backlog is executed.
- **Favorable medium-term demand outlook**: Management remains constructive on the demand environment, citing strong domestic TBCB opportunities, a growing intrastate pipeline, and increasing state preference for future 400 kV and 765 kV transmission expansion through TBCB. The company also expects data center-related demand to expand meaningfully as larger facilities require higher-voltage solutions, creating additional medium-term upside.

**Negatives**

- **Delayed or Lost Large Export and Related-Party Orders**: A set of material export opportunities has been delayed, suspended, or allowed to lapse, reducing near-term backlog conversion and weakening visibility on future revenue from large projects. An approximately INR31 billion related-party export approval for high-voltage switchgear components to the Middle East and France expired after its one-year validity ran out, with the customer order put on hold due to operational planning delays. In addition, a separate large related-party project was not booked after customer approval was withdrawn, and management also indicated that some larger opportunities, including a U.S. data center order, have been delayed or suspended. These issues show that sizable export wins remain vulnerable to customer-side timing, approval, and planning constraints.
- **Longer Project Cycles and Weaker Near-Term Order Visibility**: The domestic transmission tender cycle has lengthened materially, making it harder to forecast when the large pipeline will convert into equipment revenue. Management said TBCB project timelines have stretched from roughly 18 to 21 months to about 24 to 30 months, and equipment award decisions now typically arrive 3 to 5 months after a developer wins a project. This longer gap increases uncertainty around the conversion of the approximately INR1 lakh crores pipeline and reduces visibility on how much of it will fructify in any given year, especially for non-transformer products where timing is less predictable.
- **Execution Delays from Supply Chain and Component Bottlenecks**: Operational execution remains constrained by supply chain issues and long-lead components, which can delay deliveries even when underlying demand is strong. Management identified supply chain as the principal operating risk, citing high global demand and geopolitical disturbances that could have a severe impact on operations. For 765 kV bushings, lead times remain very long at 15 to 18 months, while transformer delivery timing is also stretched by raw-material delays and factory loading. These constraints increase the risk of shipment slippage, working-capital pressure, and missed timing on project execution.
- **Pressure on Pricing and Margin Protection**: Despite higher input costs, pricing remains only slightly firm and does not fully offset inflation, pointing to ongoing margin sensitivity. Management said overall pricing is still under slight pressure when all factors are considered, even though copper prices have risen sharply. This suggests that the company may face difficulty passing through cost increases quickly enough, particularly in competitive or delayed-order environments, which could limit margin expansion and create earnings volatility.
- **Near-Term HVDC Execution Slippage**: The HVDC opportunity set remains promising structurally, but near-term execution has been pushed out, reducing the contribution expected in the current financial year. Management said there will be no significant execution from HVDC orders in the current year, and the previously discussed related-party project was never booked because customer approval was withdrawn and the project was put on hold. This means an important growth area is not yet translating into revenue, and realization of the pipeline remains dependent on future approvals and customer action.

**Plans / guidance**

- Management plans to capitalize on India’s transmission market inflection by expanding long-distance HVDC and HVAC corridors, strengthening automation, smart substations, and predictive maintenance offerings, and supporting flexible AC transmission and storage integration for grid resilience.
- The company will continue prioritizing execution excellence on mega projects, especially HVDC, while deepening localization through manufacturing expansion in India and growing its services and software businesses, including grid automation and asset performance management.
- Management expects to keep building the services and software franchise by using predictive maintenance and software optimization to help utilities extract more value from existing assets.
- The approximately INR10 billion capacity expansion program is progressing, with around 20% already incurred, and management is evaluating uses of excess cash to optimize shareholder returns.
- A related-party export approval for approximately $151 million to a U.S. entity remains valid until May 15, 2027, and management expects to conclude the order in H2 of the fiscal year.
- Orders linked to GE Vernova’s broader $900 million program are expected to flow to the company, with related-party approval already secured for INR 1,300 crores and finalization in process.
- Management expects a strong HVDC pipeline, with 2 to 3 projects likely to come next year, and said HVDC will remain a key focus area.
- The company expects the year to be materially stronger than last year on the order side and said the Barmer project, where it has already been declared the lowest bidder, should support order booking in the current quarter.
- Some HVDC components are still sourced from external subcontractors and sub-vendors, and management plans to localize these items in the next phase.
- Trench Group synergies are expected to support GE Vernova T&D India’s HVDC and STATCOM focus by improving access to bushings, coils, and other complementary products, strengthening competitiveness, and enhancing supply-chain security.
- Management expects a sizable portion of STATCOM orders in India to begin in Q4, indicating a pickup in customer ordering activity.
- Management reaffirmed full-year EBITDA margin guidance in the mid-20s and said the company remains on track despite H1 EBITDA margin of about 26.2%.
- Localization will continue through a mix of company investment and the development of new vendors and products in India, with management having already announced about INR1,100 crores of capex and remaining open to additional investment if needed.
- Most 765 kV bushings are still imported because domestic manufacturing capacity is limited, although management expects the product to localize over time as capacity expands in India.
- The current Indian data center market is still dominated by 200 to 300 MW facilities operating largely at 220 kV, but management expects larger data centers at 400 kV and 765 kV to significantly expand the addressable market.
- Once the valve factory is commissioned, thyristor valve localization will proceed component by component with Indian manufacturers, following the gradual localization path used for GIS.
- Management expects the Barmer Power Grid HVDC order to be executed over the next 2 to 4 financial years, with no significant execution impact anticipated in the current financial year.
- Management does not see current demand pressure from AI/data center customers, but expects stronger traction from Q4 or next year as projects move from planning to execution.
- Management clarified that gross margin is around 45%, not 55% to 57%, and said meaningful HVDC revenue contribution is not expected in the current financial year or the next one, with significant contribution expected only from FY28 onward.
- Management said next-year expectations will be communicated in due course and reiterated that the company does not provide long-range guidance.

**Delivered this quarter (executed actions)**

- Second-quarter order book reached INR24.4 billion, up 52% year on year from INR16.1 billion, while Q2 revenue rose to INR20.3 billion from INR15.4 billion, representing 32% year-on-year growth.
- First-half order intake reached approximately INR35.8 billion, up 11% year on year, and first-half revenue increased 35% to INR38.6 billion, demonstrating strong execution and throughput.
- Profit before tax rose to INR5.8 billion from about INR4 billion a year earlier, while profit after tax increased to INR4.3 billion, equal to 21.3% of revenue.
- EBITDA reached INR5.5 billion, or 27.1% of revenue, and gross margin was 44.5%, with profitability landing at the high end of the company’s previously communicated mid-20s margin band.
- Cash generation reached INR10.1 billion in H1, lifting cash and cash equivalents to about INR32.5 billion at the end of September, reflecting a strengthened liquidity position.
- The company maintained a net zero debt position, keeping finance costs negligible and supporting profitability.
- Multiple network augmentation and grid infrastructure projects were commissioned during the quarter, including a 400 kV substation for NEA in Nepal, a 400 kV GIS station for GETCO at Babarzar, 765 kV reactors for PGCIL at Bidar and Resonia at Beawar, a 765 kV generator transformer for NUPPL at Ghatampur, GIS commissioning at Narela in Delhi, and export jobs in Spain and Senegal.
- The company commissioned several transmission and substation projects across India and overseas, reinforcing operational execution on high-voltage infrastructure deliveries.
- Order wins during the quarter included a major package for a 400 kV generator transformer and 420 kV GIS for a 1,500 MW pumped storage hydro project in Maharashtra, plus 800 kV and 420 kV GIS packages in Andhra Pradesh, 400 kV reactors and a 420/220 kV GIS package in Himachal Pradesh, and a 765 kV shunt reactor in Andhra Pradesh.
- Export and grid automation order momentum continued, with new equipment orders spanning GIS/AIS and automation across North America, Europe, the Middle East, and Africa.
- Backlog ended at INR214.4 billion, providing strong visibility and supporting the company’s execution profile.
- The ongoing counterparty derisking strategy kept private customers and central utilities/PSUs as the overwhelming majority of the order backlog, supporting a secure risk profile.
- Management said order intake remained steady, with revenue growth, execution pace, cash generation, and backlog quality all strong and consistent with full-year expectations.
- Recent booking strength in equipment orders, including the HVDC order, reduced the software and services share of revenue, while those businesses still grew year over year.
- Some orders tied to GE Vernova’s global procurement programs are beginning to flow, and related-party approval for INR1,300 crores was already taken, with finalization underway.
- The January 2026 approval was mainly for buy-side procurement related to the HVDC project, and that portion has already been executed; two other approved orders were linked to sell-side export opportunities, with one on hold and one active.
- Most of the HVDC value chain has already been localized in India, including transformers, thyristor valves, controls, and engineering support, with further localization progressing component by component.
- Localization in HVDC has advanced significantly, with transformers, valves, and controls now manufactured in India, though some subcontracted components still need to be localized in the next phase.
- Factory utilization is high across most plants, with utilization above 75%, indicating a busy operating environment and strong loading levels.
- More than 90% of investment is being directed to existing plants with available land, enabling integrated expansion and reducing the capex needed versus peers to achieve similar or higher volumes.
- ... more in `stocks/GVT&D/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Management framed the quarter as a strong start to FY26, with revenue rising 38% year on year to INR18.4 billion and profit before exceptional items increasing to INR4.9 billion, helped by execution on a large backlog. That backlog remained about INR209.3 billion, still more than three years of FY25-26 revenue, and management said the quality of the book remained high, with 77% from private customers, reinforcing counterparty de-risking and multiyear visibility. At the same time, order intake moderated to INR11.4 billion, including INR5.2 billion from exports, as lower TBCB realizations weighed on the quarter, though management pointed to diversification across geographies and end markets. Gross margin fell to 41.3% from a higher export mix, commodity costs and ramp-up of lower-margin HV work, but EBITDA margin stayed in the mid-20s, which management reaffirmed for FY26 and FY27. The company remained zero debt, generated INR4.3 billion in cash, and said its INR10 billion capacity plan and dividend proposal would use excess cash, with capex progressing on schedule and near-term bookings for some large opportunities shifting later in the year.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.8** (previous 6.5 at 2026-09-07); NA: none; caps: none; sector label: Capital goods — power transmission & grid equipment/EPC

**MGS (management narrative): 8** (previous 7)
- Q2 order intake up 52% YoY to INR 24.4 billion; H1 intake ~INR 35.8 billion up 11% YoY, indicating real, delivered demand conversion
- Backlog at ~INR 214.4 billion (>3 years of revenue) provides multi‑year execution visibility
- Q2 revenue grew 32% YoY to INR 20.3 billion; H1 revenue up 35% to INR 38.6 billion, evidencing execution strength
- EBITDA of INR 5.5 billion (27.1% margin) at the high end of the mid‑20s band; H1 EBITDA margin ~26.2% with guidance reiterated
- H1 cash generation of INR 10.1 billion and cash & equivalents ~INR 32.5 billion support net zero debt and capacity to invest
- Capacity expansion program of ~INR 10 billion with ~20% incurred and factory utilization >75% positions for further growth

**RSS (risks from the call): 6** (previous 6)
- Material export opportunities slipped: ~INR 31 billion related‑party export approval expired; a separate large related‑party project not booked after customer withdrew approval; U.S. data center order delayed/suspended
- Domestic TBCB project cycles lengthened to ~24–30 months with 3–5 month lag to equipment awards, reducing near‑term order visibility
- Supply chain/component bottlenecks persist: 765 kV bushing lead times 15–18 months; management cites supply chain as principal operating risk with potential severe impact from geopolitical disturbances
- Pricing remains slightly pressured despite higher input costs (e.g., copper), creating margin sensitivity
- HVDC near‑term execution pushed out: no meaningful HVDC revenue contribution this year or next; meaningful ramp only from FY28
- Mitigations are present but still developing: diversified backlog skewed to private/PSU, advanced localization of transformers/valves/controls and Trench synergies for bushings/coils, strong cash and net‑zero debt

**BOS (brokers' opinion): 8** (previous 7)
- Both brokers reiterate BUY with specific targets: PL Capital TP INR5,928 (vs CMP ~INR4,020) and Motilal Oswal TP INR5,100 (+27% potential), signalling upside conviction
- Named, corroborated catalysts: finalisation/booking of Powergrid’s Barmer–Kalamb HVDC and TBCB packages referenced by both brokers
- Explicit trigger/timing: HVDC project revenue expected to commence mainly from FY28/FY29, anchoring the medium‑term thesis
- Export/data‑centre upside with a concrete item: pending ~USD151m US related‑party data‑centre transformer order to be finalised
- Multi‑year visibility cited off a large INR214b order book and 2QFY27 inflows of INR24.4b; both notes tie upside to conversion of this backlog
- Company‑specific margin/capacity levers: INR10–11b capex and HVDC component localisation to sustain margins and lift throughput (not just sector tailwinds)

**BRS (brokers' risks): 7** (previous 6)
- Execution/clearance timing on large HVDC projects flagged as critical (e.g., Barmer–Kalamb; Mumbai and Nathadwara awaiting NCT clearances) — delays would push out revenue recognition
- Supply‑chain constraints (long lead times for high‑voltage bushings) and import dependencies could affect delivery timelines
- Margin sensitivity to mix and competition: higher competition/new entrants in HVDC and potential margin dilution from HVDC execution/product‑mix shifts
- Backlog conversion/working‑capital risks highlighted — receivables normalization could weaken cash conversion and pressure valuation
- RPT dependency risk: ~USD151m US data‑centre transformer RPT finalisation/approvals lapsed or pending, which could temper export upside if delayed
- Broker stance remains aligned at BUY with no governance or enforcement actions flagged, indicating risks are operational/manageable rather than severe

**NPS (news positives): 8** (previous 8)
- Declared L1 (preferred) bidder for a 6,000 MW, ±800 kV HVDC LCC terminal (Barmer II–South Kalamb) for Power Grid; if finalized, analysts estimate backlog could rise to ~₹280 billion (~4.2x TTM revenue) — a large, company-specific catalyst though not yet formally awarded
- Shares rallied 8–9% on the L1 announcement, indicating the market views the development as credible and material
- Strong September-quarter print: net profit ₹4.31 billion (+44% YoY) and revenue ₹20.27 billion (~+32% YoY); stock rose up to ~5% on results day
- Supportive external context: Emkay retained Buy with ₹5,300 TP; broader consensus cites 18 Buy ratings with ~₹5,244 median TP; company highlighted a robust net cash position of ~₹29.3 billion

**NNS (news negatives): 10** (previous 5)
- No articles met the negative-margin filter (margin ≤ −0.2); the coverage lacks any company-specific adverse development
- The only mildly negative datapoint (Q1 FY27 order bookings −30% YoY) appears within an otherwise positive article and is not framed as a severe or persistent issue
- No reports in the window of enforcement actions (CBI/IT/SEBI/ED), fraud/accounting allegations, defaults, or operational disruptions
- Overall news flow is dominated by positive catalysts (L1 HVDC status, strong quarterly results) and neutral result summaries, with no offsetting negative event

## 6. Broker reports (S3 `aiBrokerReport_output/GVT&D/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**PL Capital (Prabhudas Lilladher), 2026-10-31** (Q2FY27): Buy; TP 5928 (previous 5928); CMP 4020  [`Main_GVT&D_Q2FY27_847910ffc6c922ba671444c4.json`]

Thesis: GE Vernova T&D India delivered a strong quarterly performance driven by robust execution that expanded gross and EBITDA margins and produced significant order inflows, supporting multi-year revenue visibility. The company’s order intake and a large order backlog underpin near-term revenue recognition and provide visibility for several years of execution, while export traction and localisation efforts support higher-margin opportunities. Management’s capex programme and focus on localising HVDC components aim to raise capacity and reduce supply-chain sensitivity, enabling margin sustainability as volumes scale. The maintained TP and Buy rating reflect the view that continued conversion of the backlog and timely execution of large HVDC and STATCOM projects are the primary drivers of upside.

Catalysts: Pickup in STATCOM and data-centre orders in the near term; Booking and execution of the Barmer-Kalamb HVDC order; Emergence of 2–3 additional HVDC projects coming to bid/order next year; Sustained export momentum and conversion of US data‑centre related orders; Successful execution of the announced INR 10–11bn capex programme and localisation gains

Risks: Supply-chain constraints, particularly long lead times for high-voltage bushings; Potential competitive intensity in HVDC bidding that could pressure margins or wins; Delays in booking or executing large HVDC orders (e.g., Barmer-Kalamb) which would push out revenue recognition; Pending regulatory/clearance risks for specific HVDC projects (e.g., Mumbai and Nathadwara awaiting NCT clearance); Higher HVDC execution could dilute gross margins if product mix shifts unfavourably; Execution risk on large projects which would affect revenue conversion and cash flows; Dependency on timely ramp-up of localisation and supply‑chain integration following acquisitions

**Motilal Oswal, 2026-10-31** (Q2FY27): Buy; TP 5100 (previous None); CMP 4022  [`Main_GVT&D_Q2FY27_bf1d6700aaf9571392098cdd.json`]

Thesis: GE Vernova T&D India reported 2QFY27 results ahead of estimates driven by strong domestic ordering and improving margins; order inflows ramped up materially and the company reported an order book of INR214b after 2Q inflows of INR24.4b. The thesis rests on continued domestic ordering (including TBCB and Barmer HVDC wins) and export orders from parent and related entities materialising, with HVDC project revenue expected to commence mainly from FY28/FY29 and margins aided by operating leverage and pass-through clauses. Valuation support comes from a maintained BUY and an unchanged target price of INR5,100 based on an average of DCF and 58x P/E Dec'28E EPS, making the call contingent on execution of the HVDC pipeline and conversion of the current backlog.

Catalysts: Finalisation and booking of Barmer HVDC (Powergrid) and TBCB orders; USD151m US RPT for data-centre transformers being finalised; Sustained strong domestic ordering and export inflows from parent/non-parent entities; Execution ramp-up of HVDC projects leading to revenue contribution from FY28/FY29; Phased capex and localisation enabling higher execution and margin retention; L1 wins converting to orders and being booked over upcoming quarters; Operating-leverage benefits as scale increases supporting margin stabilisation at mid-20s

Risks: Lower-than-expected growth in base orders; Margin pressure from adverse mix or pricing; Higher competition and new entrants putting pricing pressure; Delays in execution ramp-up across HVDC projects; Related-party transaction (RPT) approvals or finalisations being delayed or lapsed; Supply-chain and component import dependencies affecting delivery timelines; Backlog conversion timing risk; Working-capital or receivables normalisation that weakens cash conversion

Q1FY27 reports (for TP changes): Nuvama Institutional Equities: Hold TP 4635; Motilal Oswal Financial Services: Buy TP 5100

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/GVT&D/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-17.json`)

- 2026-11-02 [Strong Q2 Earnings and Stock Rally; +0.95/-0.0]: GE Vernova T&D India reported a significant financial performance in its September quarter, with net profit surging by 44% to 4.31 billion rupees and revenue increasing by nearly 32% year-over-year. This positive financial news led to a notable rise in the company's stock, which gained as much as 5% and was up 3.4% at the time of reporting. The stock is also rated 'buy' by 18 analysts, with a medi
- 2026-10-30 [September Quarter Financial Results; +0.0/-0.0]: GE Vernova T&D India Ltd reported its financial results for the September quarter. The company's revenue from operations stood at 20.27 billion rupees, and its net profit for the quarter was 4.31 billion rupees.

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card must mark (extract from sections 2, 4, 6, 7; cite page / line)

- **Order inflow** (infra / heavy_electrical): YoY growth; large orders; export share. Source: PPT, concall
- **Order book and book-to-bill** (infra / heavy_electrical): order book / TTM revenue; growth. Source: PPT
- **Revenue execution** (infra / heavy_electrical): revenue growth vs the order book and guidance. Source: quarterly_pnl, PPT
- **EBITDA margin** (infra / heavy_electrical): vs guided band and the previous year; mix and commodity effects. Source: quarterly_pnl
- **Capacity expansion** (infra / heavy_electrical): new capacity on schedule (transformers, HVDC, etc.). Source: PPT, concall
- **Working capital** (infra / heavy_electrical): net working capital days; advances. Source: annual/half-year balance sheet
- **DC orders** (ai_dc / electrical_infra): DC share of order inflow or named DC orders. Source: concall, PPT
- **Order inflow and book** (ai_dc / electrical_infra): total; YoY. Source: PPT
- **EBITDA margin** (ai_dc / electrical_infra): vs guidance. Source: quarterly_pnl
- **Capacity** (ai_dc / electrical_infra): transformer / switchgear capacity additions on schedule. Source: PPT

## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

