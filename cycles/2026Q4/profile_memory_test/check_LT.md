# LT: memory draft vs Sep-26 quarter documents

Checked 2026-12-09 against the company's own documents only:
- PPT: `cycles/2026Q4/stocks/LT/screener/Q2FY27/ppt_Oct_2026.txt` (Q2/H1 FY27 earnings call presentation, 27-Oct-2026). "p N" = the `--- page N ---` marker in the text file, not the slide number printed on the slide.
- Concall: `cycles/2026Q4/stocks/LT/concall/Q2FY27/Main_LT_Q2FY27_6aea2378bf0d3c9c423acfab.json` ("tx [i]" = index of the chunk in the JSON list) and `OverallSummary_LT_Q2FY27_*.txt`.
- Screener "About" and "Key Points": `cycles/2026Q4/stocks/LT/screener/page.html` lines 575-582. Key Points still use the old segment definitions ("Infrastructure Projects (47% in FY26 vs 51% in FY25)", including renewable energy).

Same verdict rule as for GRASIM. Where a claim has one part the documents confirm and one part they say nothing about, it is "confirmed" if the silent part is a side detail and "partly" if it is a main part of the claim. "Outdated" means the documents show the claim was true under the old structure or earlier, but has since changed.

Segment structure in the documents (PPT p12; history restated on p24, p35, p36):
- **Projects, Products & Manufacturing (PP&M)**: Infrastructure & Utilities, Energy-Conventional, Energy-Green, Manufacturing & Products.
- **Services**: Technology, Platforms & Services (TPS), Financial Services, Realty, Development Projects.
- **New business**: Green Hydrogen/Ammonia, Electrolyser Manufacturing.

Q2FY27 net revenue by segment (PPT p31; total Rs 78,750 cr):

| Segment | Revenue (Rs cr) | Share |
|---|---|---|
| Infrastructure & Utilities | 25,133 | 32% |
| Energy-Conventional | 17,285 | 22% |
| Energy-Green | 11,493 | 15% |
| Manufacturing & Products | 4,480 | 6% |
| Technology, Platforms & Services | 14,826 | 19% |
| Financial Services | 5,307 | 7% |
| Realty | 225 | 0.3% |
| Development Projects | 0 | 0% |

## 1. Claims

| # | Segment | Claim (draft) | Verdict | What the documents say | Source |
|---|---|---|---|---|---|
| 1 | Infrastructure projects | Largest segment, ~40-50% of group revenue: civil, power T&D, water, buildings & factories, transportation, minerals & metals | outdated | Now called "Infrastructure & Utilities". The sub-business list matches p12: Buildings & Factories, Transportation Infra, Heavy Civil, Water Effluent & Treatment, Power T&D, Metals & Minerals. Still the largest segment, but only **32%** of Q2 revenue (Rs 25,133 cr of Rs 78,750 cr), 32% of H1, and 35% of FY26 restated (Rs 99,404 cr of Rs 2,85,874 cr). The 40-50% figure matches the old definition (Screener: 47% FY26, 51% FY25), which still included renewables; renewables now sit in Energy-Green. Q2 EBITDA margin 5.7%. | PPT p12, p15, p31, p36; Screener page.html l.581 |
| 2 | Energy projects | Hydrocarbon onshore/offshore (Middle East heavy) + power + green energy | partly | The content is right, but the company now reports it as **two segments**: **Energy-Conventional** and **Energy-Green**. Energy-Conventional covers Hydrocarbon, CarbonLite Solutions (thermal power) and MRU, which moved in from M&P. Q2 revenue Rs 17,285 cr; order book Rs 2.87 tn (Hydrocarbon 2.13 tn, CarbonLite 0.71 tn), 65% international. Energy-Green covers Solar, onshore and offshore wind (offshore mainly Europe), with green hydrogen and electrolysers as new business. Q2 revenue Rs 11,493 cr; order book Rs 1,436 bn, 97% international. | PPT p12, p17, p18, p31, p34; tx [70], [76]-[78] |
| 3 | Hi-tech manufacturing | Defence, heavy engineering, precision engineering | partly | Now called "Manufacturing & Products": Heavy Engineering, Precision Engineering & Systems (defence) and Others. "Others" is CE & IPDD, Electronics, and Electrolyser manufacturing. MRU has moved out to Energy-Conventional. The draft's list misses Electronics Products & Systems (Rs 65 bn order book) and CE & IPDD (Rs 65 bn), about 30% of the segment's Rs 429 bn order book. Q2 revenue Rs 4,480 cr (6% of group); EBITDA margin 15.7%. | PPT p12, p19, p33; tx [83] |
| 4 | IT & technology services | LTIMindtree (~68%) and L&T Technology Services (~74%), listed | partly | Segment "Technology, Platforms & Services" = LTM + LTTS + Others (Semiconductor Design, Data Center, Digital Platforms). Q2 revenue Rs 14,826 cr (LTM Rs 117.5 bn, LTTS Rs 30.1 bn); EBITDA margin 19.5%. The stake %s (~68% and ~74%) are **not stated** anywhere in the documents, and the combined NCI line cannot separate them. The segment also now holds the data-centre / AI-compute investment (Vyoma.AI). | PPT p12, p20, p31; tx [206], [208] |
| 5 | Financial services | L&T Finance (~66%), listed | confirmed | Segment "Financial Services" = L&T Finance. The stake is derived, not stated: "PAT (Net of NCI) accruing to the group" / PAT = Rs 6.4 bn / Rs 9.8 bn = 65% in Q2, and Rs 12.4 bn / Rs 18.8 bn = 66% in H1. Book Rs 1,366 bn (+28%); retail 99%; RoA 2.60%. | PPT p21, p28 |
| 6 | Development projects | Hyderabad metro; power plant(s) | outdated | Nabha Power "Divested w.e.f 25-Jun-2026". Hyderabad Metro is "Held for Sale" and no longer consolidated; the sale to Hyderabad Metro Rail Ltd is now expected to close by 31-Dec-2026 (earlier 30-Sep). Q2 revenue nil; EBITDA -Rs 12 cr. | PPT p12, p10, p31; tx [21], [26] |
| 7 | Others/new | Realty, semiconductor design, green hydrogen, data centres | confirmed | All four appear in the documents. Realty is its own segment (Q2 revenue Rs 225 cr; order book Rs 184 bn; 71 mn sq ft target). Semiconductor design and data centres sit in TPS. Green Hydrogen/Ammonia and Electrolyser Manufacturing are "New business". p25 lists "Electronics, Semiconductor Design / Data Centers / Green Hydrogen" as future growth drivers. The draft misses electronics (EPS): BESS, EV traction motors. | PPT p12, p22, p25; tx [16]-[25], [91], [171] |
| 8 | International share | ~40-50% of the order book is international, mostly Middle East | partly | **54%** of the Rs 8,535 bn order book is international (49% a year ago). The Middle East is 40% of the total order book and 73% of the international book (Europe 13%, rest 14%). 54% is above the draft's range. Also: 58% of Q2 revenue and 63% of Q2 order inflow are international. | PPT p8, p14, p34, p9; tx [33], [37] |

## 2. KPIs

| KPI id | Disclosed? | Exact name the company uses | Page | Sep-26 quarter (Q2FY27) value |
|---|---|---|---|---|
| order_inflow | yes | "Order Inflow" | PPT p5, p6, p34 | Rs 1,477 bn (Rs 1,47,665 cr), +28% YoY, a record. PP&M Rs 1,262.6 bn (+32%). |
| order_book | yes | "Order Book" | PPT p5, p6, p14, p34 | Rs 8,535 bn, +28% YoY. Split: I&U 42% / EC 34% / EG 17% / M&P 5% / Realty 2%. Average execution period 33 months. |
| international_share_of_orders | yes | "International orders constitute 54% of the Order Book"; "% Int" column | PPT p8, p34 | Order book 54% international; Q2 order inflow 63% international |
| revenue_growth_vs_guide | yes | "Revenue"; guidance in the concall | PPT p6; tx [99], [161] | Revenue Rs 787 bn, +16% YoY (H1 +11%). FY27 guide is **10-12%**, not the draft's ~10-15%. The concall calls it group in one place and PP&M in another. |
| order_inflow_vs_guide | yes | "Order Inflow"; guidance in the concall | PPT p6; tx [96] | Q2 +28%, H1 +22% YoY. FY27 guide is **10-12%**, not the draft's ~10%. |
| core_ec_margin_vs_guide | yes | "Total (Projects, Products & Manufacturing)" EBITDA % (PP&M); there is no "core E&C" line | PPT p31; tx [52], [100] | PP&M EBITDA margin 7.0% (Q2FY26: 7.3%). FY27 guide is **7.8%** for PP&M, not the draft's ~8.5%. Group EBITDA margin 8.7% (10.0% a year ago). |
| nwc_pct_revenue | yes | "NWC% TO REVENUE" / "Net Working Capital" | PPT p5, p6; tx [54], [136] | 1.7%, a record low (10.2% at Sep-25). Guide: below 10% for FY27. |
| prospects_pipeline | yes | "addressable prospects pipeline" (PPT); PP&M prospects for the remaining 6 months (concall) | PPT p8; tx [30]-[32] | ~Rs 10 tn (concall: Rs 10.3 tn). Split: I&U 5.84 tn, EC 2.07 tn, EG 2.04 tn, M&P 0.33 tn. |

## 3. Missed

Items the documents put front and centre that the draft does not have:

| # | Missed item | Why it matters | Source |
|---|---|---|---|
| 1 | **New segment structure, with history restated**: Energy split into Conventional and Green; M&P renamed; IT renamed TPS; PP&M used as the core grouping. | The draft's segment names and shares follow the old structure. Margins and guidance are now given at PP&M level. | PPT p12, p24, p35, p36 |
| 2 | **AI data-centre build-out**: reorganised under Vyoma.AI Ltd and LTN Compute. AI factory in Chennai with 10,000+ NVIDIA B300 GPUs (~USD 750 mn); long-term deployment agreement with Together AI; commissioning Jan-2027. 30 MW now, 100+ MW in 1.5-2 years. Booked inside TPS. | A large new capital commitment; it needs its own SOTP line. The draft has only the word "data centres". | tx [12], [16], [17], [137]-[147], [206], [208] |
| 3 | **Divestments**: Nabha Power sold (25-Jun-2026); Hyderabad Metro held for sale, closing by 31-Dec-2026. | Removes the Development Projects segment the draft describes. Lowers finance cost and depreciation (p10). | PPT p12, p10; tx [21], [26] |
| 4 | **Energy-Green as a separate growth segment**: order book Rs 1,436 bn (solar 703, onshore wind 168, offshore wind 565 bn); prospects Rs 2.04 tn, up from Rs 0.93 tn; Q2 revenue +43%. | 17% of the order book; offshore wind in Europe is a new geography. | PPT p18, p14; tx [76]-[80], [32] |
| 5 | **Electronics Products & Systems and semiconductor commercialisation**: first BESS order; EV traction motors in production from Q3FY27; 40 semiconductor products including a 1,200V SiC MOSFET; chip revenue expected in 1-2 quarters. | A new business line the draft does not list. | tx [18]-[25], [143]-[149] |
| 6 | **Group cash and capital allocation**: cash and current investments Rs 974 bn (standalone Rs 455 bn), "almost Rs 1 lakh crore", to be deployed partly under Lakshya 31 (data centres, green energy). Net debt/equity 0.33. | Needed for the SOTP net-cash line and to judge the risk of the capex plan. | PPT p27, p28; tx [224]-[230] |
| 7 | **Return KPIs the company leads with**: group ROE (TTM) 16.7%; PP&M segment result / funds employed 57.3%; operating cash flow excluding FS Rs 128 bn in Q2 (+170%). | These are on the first highlights slide and are not in the draft's KPI list. | PPT p5, p6, p23, p24 |
| 8 | **Order-book quality KPIs**: domestic private-sector share 39% (30% a year ago); central and state government 30%; 7% multilateral-funded; slow-moving orders ~1%; deletions under Rs 10 cr. | The company discusses these on every call. | tx [35]-[38] |
| 9 | **CarbonLite Solutions (thermal power EPC)**: NTPC Lara 2x800 MW mega order; Rs 0.71 tn order book; margins below the recognition threshold. Also the Oman PDO 6-year framework, worth USD 6-7 bn of prospects. | Main drivers of the record order inflow and of the margin dip. | PPT p17, p33; tx [69]-[74], [165]-[170] |
| 10 | **Margin pressure points**: WET (water) projects cut I&U margin by 40-50 bps; Middle East logistics (Strait of Hormuz) could push back solar revenue. | Key risks to the 7.8% PP&M margin guide. | PPT p16; tx [117]-[122], [188]-[199] |

## 4. template_fit and valuation

- **template_fit (partly_fits)**: supported.
  - PP&M (the EPC/order-book business) is 74% of Q2 net revenue, 48% of segment EBITDA (Rs 4,104 cr of Rs 8,495 cr) and 64% of PAT (Rs 3,313 cr of Rs 5,202 cr) (PPT p31).
  - TPS (LTM, LTTS, data centres) and FS (L&T Finance) do not fit an EPC template. Together they are 26% of revenue but about half of segment EBITDA.
  - The template's margin anchor should be PP&M EBITDA (7.0% actual against a 7.8% guide), not the draft's ~8.5%.
- **Valuation (SOTP)**: supported. Value core PP&M on P/E or EV/EBITDA; listed LTM, LTTS and L&T Finance at market less a holdco discount. Add three lines:
  - Vyoma.AI / AI compute at capital invested;
  - Realty;
  - net group cash.
- Development Projects no longer needs a line once the Hyderabad Metro sale closes. The LTM and LTTS stake %s must come from the shareholding data, not from these documents.

## 5. Score

Claims: 2 confirmed / 4 partly / 0 wrong / 2 outdated / 0 not_in_docs (8 claims). KPIs: 8 yes / 0 partly / 0 no (8 KPIs; three of the draft's guidance numbers were wrong: revenue 10-12% not ~10-15%, order inflow 10-12% not ~10%, margin 7.8% PP&M not ~8.5%). Missed items: 10.
