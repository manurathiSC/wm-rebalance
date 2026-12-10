# GRASIM: memory draft vs Sep-26 quarter documents

Checked 2026-12-09 against the company's own documents only:
- PPT: `cycles/2026Q4/stocks/GRASIM/screener/Q2FY27/ppt_Nov_2026.txt` (Q2FY27 earnings presentation, 13-Nov-2026). "p N" = the `--- page N ---` marker in the text file, not the slide number printed on the slide.
- Concall: `cycles/2026Q4/stocks/GRASIM/concall/Q2FY27/Main_GRASIM_Q2FY27_6afd1e12513529a3b5cec656.json` ("tx [i]" = index of the chunk in the JSON list) and `OverallSummary_GRASIM_Q2FY27_*.txt`.
- Screener "About": `cycles/2026Q4/stocks/GRASIM/screener/page.html` line 575. It cites a CARE rating note from Feb-2021 and is stale (it lists VSF, caustic, specialty chemicals, RGWP, fertiliser, textiles).

Verdict rule used: where a claim has one part the documents confirm and one part they say nothing about, it is "confirmed" if the silent part is a side detail (such as a launch year or a world rank) and "partly" if the silent part is a main part of the claim.

## 1. Claims

| # | Segment | Claim (draft) | Verdict | What the documents say | Source |
|---|---|---|---|---|---|
| 1 | UltraTech Cement (subsidiary) | Grasim owns ~55-60%; consolidated revenue dominated by it | confirmed | Stake 56.11% (subsidiary). Q2FY27 cement revenue was Rs 23,295 cr out of consolidated Rs 50,105 cr (46%). Cement EBITDA was Rs 3,832 cr against consolidated EBITDA of Rs 6,513 cr (~59%). It is the largest single block, but under half of revenue. Building Materials (cement + paints + B2B) is Rs 27,378 cr (55%). | PPT p42 (group structure); p9, p26, p31, p37 |
| 2 | Aditya Birla Capital (subsidiary) | Grasim owns ~50-55%; lending, insurance, AMC | confirmed | Stake 52.99%. Businesses: NBFC, housing finance, life and health insurance, broking, AMC, wellness, plus the D2C platform ABCD. Q2 revenue (Ind AS) Rs 13,990 cr (+32% YoY), 28% of consolidated revenue. Lending book Rs 2,33,930 cr; AUM Rs 12,33,906 cr. | PPT p42, p33, p9; tx [145] |
| 3 | VSF (Birla Cellulose) + VFY | One of the world's largest VSF makers; largest standalone segment | confirmed (world rank not in docs) | The company now calls the segment "Cellulosic Fibres": Cellulosic Staple Fibre (CSF) plus Cellulosic Fashion Yarn (CFY). Q2 revenue Rs 5,344 cr (+29% YoY), about 40-42% of standalone segment revenue (standalone total Rs 12,747 cr), so it is the largest standalone segment. EBITDA Rs 522 cr. CSF volume 224 KT; CFY 11.6 KT. The documents give no world ranking. | PPT p18, p17, p9, p38 |
| 4 | Chemicals | Caustic soda (chlor-alkali, among India's largest), chlorine derivatives, epoxy | confirmed | "Market leadership position in Chlor-Alkali", with caustic capacity of 1,531 KTPA (about 1.5 MTPA). Chlorine derivatives 1,112 KTPA. "Largest producer of Specialty Chemicals (Epoxy Polymers and Curing Agents) in India", 246 KTPA. Q2 revenue mix: chlor-alkali 47%, chlorine derivatives 25%, specialty 28%. Revenue Rs 2,759 cr; EBITDA Rs 326 cr (-11% YoY). | PPT p20, p21, p22, p23; tx [136] |
| 5 | Paints (Birla Opus) | Launched 2024, ~Rs 10,000 cr capex, aim No. 2, loss-making in build-out | confirmed | Capex plan "unchanged at roughly Rs 10,000 crores". "Built out over the past two years." Aim: "India's second-largest decorative paints company and ... a Rs 10,000 crore brand by exit of FY28". Expects to "turn profitable once revenue reaches the Rs 10,000 crore level", so it is still loss-making now. Today it is "#3 largest player" by market share (internal estimate) and "2nd largest" by installed capacity. Q2 revenue Rs 1,337 cr (+35% YoY). | PPT p28, p27; tx [32], [90], [164]-[168], [280] |
| 6 | Birla Pivot | B2B e-commerce for building materials, launched ~2023 | confirmed (launch year not in docs) | "E-commerce Platform for Building Materials". Its categories now also cover non-ferrous metals, chemicals and polymers. Q2 revenue Rs 2,785 cr (+66% YoY); annualised run-rate above Rs 11,000 cr; FY27 target above Rs 12,000 cr; break-even expected in H2FY27. Q2 revenue was larger than Chemicals revenue (Rs 2,759 cr). | PPT p29, p30, p9; tx [116]-[121] |
| 7 | Textiles | Linen and wool (Jaya Shree), small | partly | Textiles Q2 revenue Rs 729 cr (+24% YoY), "led by improved performance of linen business". It sits in "Other Businesses" (with Renewables and Insulators: revenue Rs 1,158 cr, EBITDA Rs 284 cr). The PPT lists "Linen Textiles" and "Premium Cotton Fabrics". Wool and Jaya Shree are not mentioned. It is small (about 5-6% of standalone revenue). | PPT p35, p4, p34 |
| 8 | Other stakes | Vodafone Idea and Hindalco minority stakes; renewables | partly | Vodafone Idea and Hindalco are not named anywhere: "Other Investments" of Rs 16,095 cr (standalone) are unnamed. Renewables is a 73.76% subsidiary (Aditya Birla Renewables), not a minor stake. It has 2.2 GWp installed (49% of it with group companies), and Q2 revenue was Rs 250 cr. With the Sprng acquisition (CCI-approved, closing CY2026), operational plus under-construction capacity rises to ~10 GW, with a 20 GW target. Other holdings the documents do name: overseas pulp/CSF JVs (AV Group NB 45%, AGAB Domsjo 33.3%, AV Terrace Bay 40%, Birla Jingwei 26.6%), Aditya Birla Power Composites 51% (JV), Bhubaneshwari Coal Mining 26%, Birla Advanced Knits 50%. | PPT p42, p41, p35; tx [148]-[151] |

## 2. KPIs

| KPI id | Disclosed? | Exact name the company uses | Page | Sep-26 quarter (Q2FY27) value |
|---|---|---|---|---|
| vsf_volume | yes | "CSF Sales Volume (KT)"; also "CFY Sales Volume (KT)" | PPT p17 | CSF 224 KT (+7% YoY); CFY 11.6 KT. Mix: 80% domestic / 20% export; specialty fibres 26%. |
| vsf_realisation_or_spread | partly | No Grasim realisation is given. The PPT shows "Global Prices Trend ($/kg)", International CSF (CCF). The concall gives a "VSF margin" per kg. | PPT p16; tx [281] | International CSF $1.85/kg (+23% YoY). VSF margin about Rs 22/kg (concall). |
| caustic_volume | yes | "Caustic Soda Sales (KT)" | PPT p22 | 317 KT |
| caustic_ecu_realisation | yes | "Grasim – ECU (₹/ton)" | PPT p22 | Rs 33,587/t (CFR SEA caustic $390/t, a five-year low) |
| chemicals_ebitda | yes | Chemicals "EBITDA (₹ crore)" | PPT p23 | Rs 326 cr (revenue Rs 2,759 cr) |
| paints_revenue_and_loss | partly | Paints "Revenue". No paints EBITDA or loss is disclosed. The concall says only that it turns profitable at Rs 10,000 cr revenue and that margins are hurt by crude-linked raw materials. | PPT p28, p9; tx [280], [275] | Revenue Rs 1,337 cr (+35% YoY; volume +20%); loss not quantified |
| paints_network | yes | "first-time billed dealers", "towns", "branded paints store network", "depots" | PPT p28; tx [45]-[50] | 60,000+ dealers (concall: 61,000+, of which 44,000+ billed in the quarter) across 12,600+ towns; 1,760+ franchise stores; ~150 depots; PaintCraft in 7,700+ pin codes |
| pivot_revenue | yes | B2B E-commerce "Revenue"; "annualized revenue run-rate (ARR)" | PPT p30, p9 | Rs 2,785 cr (+66% YoY); ARR above Rs 11,000 cr; FY27 aim above Rs 12,000 cr (Rs 120 bn) |
| standalone_net_debt_and_capex | yes | "Net Debt / (Surplus)" (standalone column); "Standalone Capex Plan" | PPT p41, p39 | Standalone net debt Rs 7,316 cr (Mar-26: Rs 6,879 cr). FY27 capex plan Rs 3,157 cr; Rs 1,022 cr spent in H1FY27. |
| listed_stake_value | partly | Stake %s in "Grasim Group Structure"; book value of investments in the balance sheet. No market value is given (the draft expected code to compute it). | PPT p42, p41 | UltraTech 56.11% (book Rs 2,636 cr); AB Capital 52.99% (book Rs 21,727 cr); AB Renewables 73.76% (book Rs 1,536 cr) |

## 3. Missed

Items the documents put front and centre that the draft does not have:

| # | Missed item | Why it matters | Source |
|---|---|---|---|
| 1 | **Pulp JV write-off: AV Group NB (Canada, 45%)**. Exceptional charge of Rs 825 cr standalone and Rs 767 cr consolidated. The Nackawic pulp mill is idle from Oct-26. Grasim pays its 45% share of a Rs 625 cr contribution to wind it up. The mill supplied ~20% of Grasim's pulp. | Biggest one-off of the quarter; turned consolidated owner's PAT negative (-Rs 234 cr). Also a fibre raw-material security point. | PPT p10, p37, p38, p42; tx [123]-[125], [238]-[248] |
| 2 | **Renewables subsidiary (73.76%) and the Sprng acquisition**: 2.2 GWp now, ~10 GW operational plus under construction after Sprng, 20 GW target. | This is a capital-heavy subsidiary that needs its own SOTP line. The draft treats it as a minor "other stake". | PPT p35, p42; tx [148]-[151] |
| 3 | **Company's own segment structure**: Cellulosic Fibres / Chemicals / Building Materials (Cement + Paints + B2B E-commerce) / Financial Services / Other Businesses (Textiles, Renewables, Insulators). | The draft's segment list does not match how the company reports. | PPT p3, p9 |
| 4 | **UltraTech dividend in standalone results**: dividend income Rs 4,017 cr in Q2, so standalone EBITDA was Rs 4,615 cr against Rs 598 cr in operations. | Holdco cash flow; matters for the SOTP holdco discount and for standalone net debt. | PPT p10, p38; tx [129]-[130] |
| 5 | **Birla Pivot has become a major standalone line**: Q2 revenue Rs 2,785 cr, larger than Chemicals; break-even guided for H2FY27. | The draft lists it with no scale. It needs its own valuation line (for example EV/sales), which the draft's valuation method leaves out. | PPT p9, p30 |
| 6 | **Insulators business**: Q2 revenue Rs 158 cr, EBITDA Rs 20 cr; Aditya Birla Power Composites 51% JV. | A business in Other Businesses that the draft does not list. | PPT p35, p42 |
| 7 | **Lyocell / specialty fibre expansion**: Phase 1 55K TPA (Rs 420 cr spent), Phase 2 110K TPA; total 165K TPA. Specialty share of CSF is 26%. | The main growth capex in fibres; the specialty-share KPI is missing from the draft. | PPT p15, p17; tx [133]-[134] |
| 8 | **Chlorine integration KPI and new chlorine-derivative plants**: CPVC 50K TPA (commissioned Aug-26), ECH 50K TPA (Oct-26); integration 64% now, ~67% target at FY27 exit; renewable power share for caustic aimed at 45% by FY27 exit. | A KPI the company leads with in Chemicals. | PPT p20, p21; tx [137] |
| 9 | **Consolidated leverage KPI**: net debt (excluding financial services) Rs 45,756 cr, up from Rs 36,915 cr in Mar-26; net debt / TTM EBITDA 1.59x. | The company puts this on its financial-position slide; the draft has only standalone net debt. | PPT p12 |
| 10 | **Paints KPIs the company leads with**: revenue market share (aim double-digit in H2FY27; not gained in Q2), premium share 63%, volume growth 20%, price gap of 2-4% to the market leader, 50% FY27 revenue growth guide. | The draft's paints KPIs are only revenue and network. | PPT p28; tx [44], [57], [160], [224], [297] |

## 4. template_fit and valuation

- **template_fit (does_not_fit)**: supported. Cement is 46% of consolidated revenue but is held through a 56% listed subsidiary. Financial services is a further 28%. Standalone (fibres, chemicals, paints, B2B, textiles) is only 24% of consolidated revenue (PPT p5). A cement P/E template would misprice it.
- **Valuation (SOTP)**: supported in shape. The listed stakes (UltraTech 56.11%, ABCL 52.99%) are the core, and paints at capital invested (Rs 10,000 cr plan) fits. But the method is incomplete:
  - it needs separate lines for Aditya Birla Renewables (73.76%, ~10 GW after Sprng) and Birla Pivot (Rs 11,000 cr+ run-rate, near break-even);
  - it needs to subtract the Canadian pulp JV liability;
  - the Vodafone Idea and Hindalco lines are not supported by the documents.

## 5. Score

Claims: 6 confirmed / 2 partly / 0 wrong / 0 outdated / 0 not_in_docs (8 claims). KPIs: 7 yes / 3 partly / 0 no (10 KPIs). Missed items: 10.
