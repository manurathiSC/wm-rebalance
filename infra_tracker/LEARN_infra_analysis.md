# How to judge Infra Tracker stocks, sub-sector by sub-sector

A practical guide for the Infra Tracker (SCTR_0005), built on its 15 holdings and the 117-name universe approved on 9 Dec 2026. Real numbers come from the Dec-26 rebalance: the model workbook (prices of 2 Dec 2026), Q2 FY27 decks and calls, and broker notes from Aug-Dec 2026.

**How to read this:**
- **The method lives elsewhere.** The business types, the five questions, reverse P/E, P/B against RoE and the traps are in `../learn/LEARN_valuation_by_business_type.md` (the "shared guide"). This file applies them one Infra sub-sector at a time.
- **Read the shared guide first.** Sections 1-3 are enough.
- **For each sub-sector** this file says what the business is, which type it is, the few numbers that decide value, a real example, how the street values it, and a hypothesis template that an agent can fill in each quarter.
- **Numbers marked (d)** are our arithmetic. Every other number is sourced in `../learn/2026Q4/evidence/<TICKER>.md` or the workbook.
- **Valuation is context, never a mark.** Marks follow `config/sectors/infra.yaml`.

---

## 1. The portfolio at a glance

> **In one line:** the Infra Tracker holds five different kinds of business, and each needs a different yardstick. A single P/E column across the basket says almost nothing.

### Holdings, 16-Sep-26 to 3-Dec-26

| Holding | Weight at start | Sub-sector | Business type (shared guide) | P/E, last 12 months | Return | Sub-sector peers' return (ex stock) |
|---|---|---|---|---|---|---|
| POWERGRID | 11.55% | transmission | 1 regulated | 16.1x | +0.5% | -4.7% |
| APAR | 9.50% | cables_wires | 6 converter | 42.6x | -8.2% | -15.3% |
| UltraTech | 8.92% | cement | 6 converter | 42.8x | +13.4% | +0.4% |
| L&T | 7.60% | epc | 4 contractor + SOTP | 32.3x | +8.2% | -3.3% |
| NTPC | 7.00% | power_generation | 1 regulated + SOTP | 10.9x | -0.8% | -6.7% |
| JSW Infra | 6.93% | ports | 3 volume | 57.5x | +7.6% | +8.4% |
| Adani Ports | 6.61% | ports | 3 volume | 31.4x | +10.9% | +6.7% |
| NCC | 6.54% | epc | 4 contractor | 11.1x | -7.0% | -2.2% |
| Polycab | 6.46% | cables_wires | 6 converter | 36.2x | -8.3% | -15.3% |
| KEI | 5.99% | cables_wires | 6 converter | 34.2x | -16.7% | -14.1% |
| Techno Electric | 5.93% | epc | 4 contractor + DC platform | 21.4x | +0.8% | -2.7% |
| CG Power | 5.65% | heavy_electrical | 5 upcycle | 93.5x | -3.5% | +3.1% |
| IndiGrid | 5.32% | transmission | 1 yield (InvIT) | n/a | -6.1% | -2.5% |
| Siemens | 3.00% | heavy_electrical | 5 upcycle | 90.4x | -0.4% | +2.9% |
| Siemens Energy India | 3.00% | heavy_electrical | 5 upcycle | 66.6x | +13.1% | +2.0% |

*Sources: `rebalance_2026Q4/data/returns_SCTR_0005.csv` (portfolio +0.9% vs benchmark +6.7%); P/E from workbook `stock_master.csv`, price date 2-Dec-26.*

**What the table teaches:**
- **Cables were the quarter's story, and it was a sub-sector move.** The three cable holdings (21.95% of the basket) fell 8-17% while their peers fell 14-15%. Polycab and APAR actually beat their peers. Under the attribution rule they lost to the sub-sector, not to their own news.
- **Heavy electrical is the reverse.** Peers rose 2-3% while CG Power fell 3.5%, which makes CG Power's gap stock-specific. The shared guide (section 8) gives the likely reason: lumpy inflow (+1% YoY in Q1) at a P/E that needs about 31% EPS growth for ten years.
- **The regulated utilities held up as defensives.** POWERGRID, at +0.5%, beat its peers by 5 points.

### Coverage
- Holdings cover 7 of 12 core sub-sectors.
- **None held:** renewable_ipp, renewable_equipment, roads, rail_govt, airports (config note, 8-Dec-26).
- The candidate pages should say, for each empty sub-sector, whether it is empty by choice (valuation or quality) or by oversight. Sections 3.3, 3.6, 3.9, 3.10 and 3.12 give the yardstick for each.

---

## 2. The valuation map of the Infra universe

> **In one line:** sub-sector medians differ by a factor of four. Compare a stock with its own sub-sector and its own history, never with the basket average.

| Sub-sector | Names with data | Median P/E | Median P/E 2 years forward | Median P/B | Median RoE FY26 | Median EPS growth, 3 years | Type |
|---|---|---|---|---|---|---|---|
| renewable_ipp | 5 | 86.0x | 32.5x | 3.81x | **6.5%** | 45% | 2 |
| heavy_electrical | 15 | 66.6x | 43.2x | **17.83x** | 25.7% | 35% | 5 |
| capital_goods | 5 | 48.7x | 30.9x | 5.57x | 17.0% | 21% | 5 |
| rail_govt | 8 | 34.6x | 24.3x | 3.69x | 8.3% | **-1%** | 4 |
| cables_wires | 7 | 34.2x | 27.4x | 7.89x | 19.7% | 22% | 6 |
| cement | 14 | 32.8x | 26.0x | 1.91x | **8.1%** | 13% | 6 |
| ports | 3 | 31.4x | 23.5x | 4.44x | 16.2% | 24% | 3 |
| transmission | 2 | 29.9x | 21.7x | 4.49x | 13.1% | 9% | 1 |
| water | 1 | 27.0x | 19.5x | 4.37x | 15.7% | 23% | 4 |
| renewable_equipment | 10 | 22.0x | **11.7x** | 4.98x | 33.7% | 227% | 7 |
| power_generation | 9 | 21.3x | 16.5x | 1.93x | 9.3% | 6% | 1/2 |
| epc | 15 | 18.8x | 15.2x | 3.00x | 15.6% | 33% | 4 |
| roads | 3 | 18.4x | 14.1x | 0.99x | 10.1% | 7% | 2/4 |
| telecom_towers | 1 | 14.1x | 12.5x | 2.52x | 19.8% | 47% | 2 |
| airports | 1 | 219x | 83.7x | n/a | n/a | n/a | 1 |

*Source: `learn/2026Q4/data/subsector_medians_2026-12-09.csv` (workbook, price date 2-Dec-26). Medians exclude names with no data or negative P/E. Small groups (1-3 names) are examples, not medians. InvITs have no workbook row.*

**Four readings:**
1. **P/B against RoE separates "paying for returns" from "paying for growth".**
   - Heavy electrical: P/B 17.8x on RoE 25.7%. The market pays for high returns that it expects to keep growing.
   - Renewable IPPs: P/B 3.8x on RoE 6.5%. The market pays for future RoE on capacity not yet earning.
   - Cement: P/B 1.9x on RoE 8.1%. The market pays roughly book for a low-return, consolidating industry.
2. **Renewable equipment has the lowest forward P/E (11.7x) and the highest past growth (227%).** That is the policy-protected peak (shared guide section 10): the market expects margins to fall.
3. **Rail PSUs trade at 34.6x with negative three-year EPS growth.** The multiple reflects budget headlines, not delivered earnings (section 3.10).
4. **EPC trades at 18.8x with 33% EPS growth.** Contractors are cheap on P/E for a reason: cash conversion (shared guide section 7).

---

## 3. The sub-sectors

Each sub-sector follows the same layout: what it is, the type, the numbers that decide value, a real example, the street's method, and a hypothesis template. The KPI list for each is in `config/sectors/infra.yaml`; this section explains why those KPIs matter for value.

### 3.1 Transmission (POWERGRID, IndiGrid held; Adani Energy Solutions, PowerGrid InvIT)
**Type:** 1, regulated return; InvITs are yield vehicles.

**What it is.** Building and running high-voltage lines and substations. Old assets earn a cost-plus return (RTM). New ones are won in tariff auctions (TBCB) and earn a fixed annual tariff for 35 years.

**The numbers that decide value:**
- **Capitalisation** against the FY guide, not capex. POWERGRID H1 FY27: Rs 9,300 cr against a guide cut to Rs 25,000-30,000 cr.
- **Works in hand**, and the annual tariff on new TBCB wins: about Rs 2.20 lakh cr; H1 wins about Rs 8,107 cr of annual tariff.
- **Availability** above the incentive threshold: above 99%.
- **For InvITs:** DPU vs guide (IndiGrid Rs 4.12 vs Rs 16.48 for FY27), net debt / AUM vs the 70% cap (60.4%), and NAV against the risk-free rate.

**Real example.** POWERGRID's P/B of 2.59x and RoE of 16.5% imply about **7.5% growth** in book at an 11% cost of equity (d). PL models regulated equity growing 7-9% a year. The price is "the plan, delivered" (shared guide section 3.3).

**How the street values it:**
- POWERGRID: ICICI 16x FY29E EPS (TP 350); PL 2.5x 1H FY29 book (TP 321); Nuvama SOTP with regulated equity at 2.1x (TP 283).
- InvITs: on DPU yield and NAV.

**Hypothesis template:** "POWERGRID earns a fixed RoE on a regulated base growing ~[7-9]% a year. The thesis holds if capitalisation reaches [Rs 25,000-30,000 cr] for FY27 and new TBCB wins keep works in hand near [Rs 2.2 lakh cr]. It breaks if capitalisation runs below guide for two quarters, or if the 10-year G-sec rises sharply (lower fair P/B)."

**Red flags:**
- capex rising while the capitalisation guide is cut (it happened in Q2);
- InvIT NAV falling on rates;
- right-of-way delays, now the main execution bottleneck (management).

**Macro to watch:** CEA ckm and MVA added; TBCB awards; the 10-year G-sec.

### 3.2 Power generation (NTPC held; Adani Power, JSW Energy, Tata Power, NHPC, SJVN, Torrent Power, CESC)
**Type:** 1 for cost-plus PSUs (NTPC, NHPC, SJVN); 2 for PPA-led private producers (Adani Power, JSW Energy). Tata Power and Torrent Power are hybrids (generation, distribution, renewables).

**What it is.** Thermal, hydro and nuclear generation. Regulated plants recover fuel and fixed costs and earn RoE on equity. Private producers sell under long PPAs plus some merchant (spot) power.

**The numbers that decide value:**
- Capacity commissioned against the FY target (NTPC's FY27 guide was cut to about 8 GW).
- PAF/PLF against normative availability. NTPC's disincentives halved to Rs 332 cr in H1.
- Regulated equity growth.
- Merchant share, for private producers. Adani Power: 11% of volume and 15% of EBITDA, against 24% of each a year ago.
- Discom receivables.

**Real example: NTPC.**
- All four brokers use a three-part SOTP:
  - regulated equity at 1.8-2.3x book;
  - CWIP and cash at 1x;
  - NTPC Green at market price less a 25-30% holdco discount (PL: Rs 48 per NTPC share).
- NTPC Green is therefore about 14% of the share price (d).
- At P/B 1.60x and RoE 14.0% the price implies about 6% growth (d).
- Q2 PAT has three versions: Rs 7,351 cr reported, Rs 7,152 cr adjusted, Rs 5,415 cr net of regulatory deferral. Always name the one used.

**Real example: Adani Power, as a contrast.**
- PL values it at 18x Sep-28E EV/EBITDA against its own two-year-forward average of 9.4x.
- The premium pays for a contracted growth pipeline: 62% of about 24 GW has long-term PPAs.
- P/E 21.3x; EPS is 1.46x its five-year average.

**Hypothesis template:** "[Company] grows regulated equity by commissioning [X GW] a year at [PAF]; value = regulated equity x [1.8-2.3]x + stake in [subsidiary] less [25-30]%. Breaks if commissioning slips against the FY target, disincentives rise, or the subsidiary's market value falls (it is [x]% of the price)."

**Red flags:**
- renewable pivots inside utilities with unsigned PPAs (config nudge);
- growth from merchant prices rather than capacity (not durable).

**Macro to watch:** peak and energy demand YoY (Grid-India/CEA); all-India thermal PLF; coal stock days; IEX prices.

### 3.3 Renewable IPPs (none held; NTPC Green, Adani Green, ACME Solar, CleanMax, KPI Green)
**Type:** 2, contracted cash flow.

**What it is.** Building solar, wind and hybrid plants and selling the power under 25-year PPAs, usually won in SECI/NTPC auctions, or to C&I buyers.

**The numbers that decide value:**
- **Signed vs awarded capacity:** an auction win is not a contract until the PPA/PSA is signed.
- Operational GW against the FY addition guide.
- CUF, weather-adjusted.
- Grid connection timing: before connection, NTPC Green's temporary sales cover O&M and interest but not depreciation.
- Net debt / EBITDA.

**Real example.** NTPC Green (P/E 114x, P/B 3.65x, RoE 2.8%) and Adani Green (P/E 112x, P/B 10.5x, RoE 10.3%) both need about **33% EPS growth for ten years** (d).
- With RoE below the cost of equity, the P/B formula says they should trade below book. The whole price is a bet on future RoE from the pipeline.
- **Gap:** no NTPC Green deck, call or broker report is in our sources. Operational GW, CUF and the signed pipeline are missing. A candidate card would need these first.

**Hypothesis template:** "[IPP] adds [X GW] a year with [Y%] of the pipeline under signed PPAs; the price needs ~[33]% EPS growth for ten years. Breaks if signed capacity lags awards, curtailment rises, or grid connection slips."

**Why none is held (a question for the candidate page):** the yardstick says these trade on a pipeline we cannot yet verify from our sources.

**Macro to watch:** MNRE monthly additions; SECI/NTPC tenders awarded vs PPAs signed; module prices.

### 3.4 Heavy electrical and T&D equipment (CG Power, Siemens, Siemens Energy India held; GE Vernova T&D, ABB, Hitachi Energy, Schneider, BHEL, TD Power, Voltamp, Transformers & Rectifiers)
**Type:** 5, equipment maker in a long upcycle.

**What it is.** Transformers, switchgear, HVDC, motors and turbines for utilities, industry and data centres.

**The numbers that decide value:**
- **Order inflow** YoY and book-to-bill.
- **Order book / revenue** (years of cover).
- **Gross margin vs EBITDA margin.** A rising gross margin means price; a rising EBITDA margin on a flat gross margin means operating leverage.
- Management's words on **pricing and lead times**.
- **Capacity** added in the industry.

**Real examples (shared guide section 8 has the detail):**

| | CG Power | Siemens | Siemens Energy India | GE Vernova T&D (AI-DC holding) |
|---|---|---|---|---|
| P/E (last 12 months) | 93.5x | 90.4x | 66.6x | 79.0x |
| EPS growth needed for 10 years (d) | 31% | 30% | 26% | 29% |
| Order book / revenue | about 1.7x (d) | about 2.5x (d) | about 2x (d) | about 3.0x |
| Margin story | Power Systems 17.6% to 25.1% on "strong price realization" | Digital Industries margins already peaked and fell to 1-6% | 16.7% to 20.2% on volume and mix, not price | -1.9% (FY22) to 26.8% (FY26) |
| Street | about 55-60x two years forward; MOSL SOTP (Power Systems 58x, Industrial 55x, semiconductor DCF Rs 67) | 45-60x Sep-28E / 1H FY29E; YES Reduce | PL 53x Sep-28E | PL 65x, MOSL 58x + DCF, Nuvama 60x (Hold) |

**What it teaches for Infra:**
- The sub-sector median P/E (66.6x) already prices about 26% EPS growth for ten years (d).
- The cycle is real: grid capex, HVDC and transformer lead times of 15-18 months for 765 kV bushings.
- But there are signs the price part of the margin is peaking:
  - "slight pressure" on pricing (GE Vernova T&D MD);
  - transformer prices "plateaued" and possible overcapacity by FY31-32 (analyst on the Siemens Energy India call);
  - MOSL models CG Power's Power Systems margin fading from 25% to 22% by FY29.

**Hypothesis template:** "[Company]'s price needs ~[x]% EPS growth for ten years. Thesis: order inflow keeps book-to-bill above [1.0-1.2] and EBITDA margin holds near [y]%. Breaks if gross margin falls while EBITDA margin is flat (price fading), if inflow falls below revenue for two quarters, or if management talks of pricing pressure or new competitor capacity."

**Traps:**
- Siemens' 18-month FY26, after the demerger.
- Siemens Energy India's Oct-Sep year.
- TD Power's 1:2 split (pre-split targets).
- Related-party export orders that lapse (GE Vernova T&D: Rs 31 bn).

**Macro to watch:** aggregate sub-sector order inflow; CEA transmission capex plan; transformer lead times; copper and CRGO steel prices.

### 3.5 Capital goods with infra end-markets (adjacent ring; Cummins India, Thermax, Kirloskar Oil Engines, Elecon, Powerica)
**Type:** 5.

**What it is.** Gensets, engines, boilers and gears. These are included only if at least 40% of revenue comes from power, infra or construction end-markets (config rule).

**Real example: Cummins India (held in AI-DC).**
- Data centres are "between 30% and 40%" of power-generation sales.
- No order book is disclosed; visibility is "two to three months".
- Margin rose from 11.4% (FY20) to 21.4% (FY26) with a flat gross margin (operating leverage), then fell to 15.3% in Q2 on input costs in orders already priced.
- The street pays 43-45x two years forward against PL's own band average of 33.5x since 2015.
- P/E 52.7x needs about 23% EPS growth for ten years (d).

**Hypothesis template:** "[Company]'s infra/power share is [x]% (gate: >= 40%). Value depends on [end-market] demand and margin holding near [y]%. Breaks if margin stays below [y] for two quarters or the end-market share drops."

**Trap:** CPCB-IV emission-norm pre-buying inflates genset demand for a period. Separate it from underlying demand (config nudge; no source in our files quantified it this quarter).

### 3.6 Renewable equipment (none held; Suzlon, Waaree Energies, Premier Energies, Inox Wind, Vikram Solar)
**Type:** 7, policy-protected manufacturer.

**What it is.** Wind turbines and solar modules and cells, sold into a market shielded by ALMM lists and duties, plus US exports helped by IRA incentives.

**The numbers that decide value:**
- EBITDA margin against management's "normalised" level.
- Industry capacity additions: India cell capacity goes from about 40 GW to about 60 GW in two quarters (Waaree).
- Policy changes: ALMM, duties, US tariffs and IRA rules.
- Order book (GW) and execution (MW).

**Real examples (shared guide section 10):**
- Suzlon's margin fell to 14.8% from 18.6%; management calls 16.5-17% "normalised".
- Waaree's margin went 23.2%, 25.5%, 18.6%, 18.2%, 17.8% over five quarters. About 7 of its 8-9 c/Wp US EBITDA is the IRA incentive.
- Both trade at low P/E (22.3x and 18.9x) on earnings 1.9-2.6x their five-year average. The sub-sector's forward P/E (11.7x) is the lowest in Infra.

**Hypothesis template:** "[Company] earns [x]% margin against a normalised [y]%; the price already assumes normalisation (P/E on five-year average EPS [z]x). Thesis holds if margin stays above [y] as industry capacity grows; breaks on a policy change or if margin falls below normalised."

**Why none is held:** a low P/E here is a warning, not a bargain (the Metal guide's Hindalco pattern).

### 3.7 Cables, wires and conductors (Polycab, KEI, APAR held; RR Kabel, Finolex Cables, Diamond Power)
**Type:** 6, converter.

**The numbers that decide value:**
- **Volume growth, not value.** Polycab's wires and cables revenue grew 47% on "mid-to-high single digit" volume.
- Margin against the company's own band. Polycab: 14.2% vs 11-13%.
- Working-capital days against normal. Polycab: 11 days vs 45-50.
- Institutional vs retail and export mix, and new entrants' pricing (config nudge).

**What happened this quarter:**
- The peer group fell about 14-15% between 16-Sep and 3-Dec.
- KEI fell 10-11.5% on results day because its wires and cables margin came in 0.7 points below expectations (11.3% vs 12.0%), even with revenue +38.5%.
- APAR's PL valuation is a SOTP: conductors and cables at 43x, specialty oils at 18x. PL's FY28E EPS is below FY27E because PL models margins normalising.

**Hypothesis template:** "[Company] grows cable volume at [x]% (ex-metal) with margin at [y]% against a normal band of [a-b]%. The price (~[18-21]% EPS growth for ten years) assumes the margin stays near today's level. Breaks if volume growth falls below [x] once copper stabilises, or margin returns to the band without volume making up for it."

**Red flags:**
- revenue growth mostly from copper;
- working capital far below normal (it will revert);
- acceptances counted as net cash (KEI: net cash Rs 413 cr excluding Rs 727 cr of acceptances).

**Macro to watch:** LME copper and aluminium; power and real-estate capex; competitive entry (UltraTech's Ultravolt wires business launched 3-Sep-26).

### 3.8 EPC and construction (L&T, NCC, Techno Electric held; KEC, KPIL, Afcons, Power Mech, PSP, Ahluwalia)
**Type:** 4, order-book contractor. L&T and Techno Electric are also SOTP cases.

**The numbers that decide value:** order book / revenue and its quality; inflow vs guide; margin vs guide; NWC days, unbilled revenue and retention; CFO vs EBITDA; net debt trend.

**The holdings side by side (shared guide section 7 has the detail):**

| | L&T | NCC | Techno Electric |
|---|---|---|---|
| Book / trailing revenue | 2.8x group, 3.8x core | 3.5x | Power Grid alone 37% of book |
| Book quality | slow-moving "around 1%"; Middle East 40% | slow-moving removed by policy; JJM water about Rs 5,412 cr | DC 3% of EPC backlog |
| Margin vs guide | core 7.0% vs about 7.8% | 8.8% vs 8.5-9% | n/a (no Q2 call) |
| Cash | NWC 1.7% of revenue (advances); H1 CFO ex-lender Rs 180 bn vs EBITDA Rs 120 bn | H1 standalone CFO Rs 138 cr vs EBITDA Rs 860 cr; unbilled 37% of revenue; retention 13.3% | FY26 CFO -Rs 590 cr; FY27 guide cut to Rs 40 bn |
| Street | SOTP, core 25-30x | 11-15x FY28E | 20x core + DC by DCF (Nuvama, Jun-26) |
| P/E / P/B | 32.3x / 5.29x | 11.1x / 1.02x | 21.4x / 2.50x |

**The lesson from KEC (not held, the same sub-sector):** working capital went from 138 to 155 days, the revenue guide was cut to 8-10% from 12-15%, and the stock is down 57% in a year. MOSL: the stock "corrected by 39% since Apr'26, while our earnings are cut by 47%/40% for FY27/28". The price fell less than the earnings.

**Hypothesis template:** "[Contractor] has [x] years of book with [y]% slow-moving or funding-dependent; margin [m]% against guide [g]%; NWC [d] days. The thesis holds if inflow meets guide and NWC does not rise. Breaks if NWC rises two quarters running, the revenue guide is cut, or orders are cancelled (check news after the results date)."

**Red flags:**
- retention and unbilled revenue rising faster than revenue (NCC);
- one client above 30% of the book (Techno: Power Grid 37%);
- state-funded water schemes (JJM).

**Macro to watch:** Union capex YTD vs budget (CGA monthly); state capex; bottom-up order inflow of the sub-sector.

### 3.9 Roads and highways (none held; IRB, GR Infra, and road InvITs)
**Type:** 2 for toll and HAM owners and InvITs; 4 for road builders.

**What it is.** Toll concessions (BOT, TOT), hybrid annuity projects (HAM: the government pays 40% during construction and annuities after) and road EPC.

**The numbers that decide value:**
- Toll collection growth (traffic x toll rates indexed to WPI).
- HAM vs EPC mix.
- Equity still to invest in HAM/BOT.
- NHAI awarding, which is lumpy.

**Real example: IRB.**
- Anand Rathi's SOTP puts about 47% of value in the 51% Private InvIT stake and about 24% in arbitration awards; the EPC arm is at 15x FY28E.
- The about Rs 43,400 cr order book is mostly O&M on its own InvIT roads, so book-to-bill means little.
- P/B 0.99x, RoE 4.2%, 1-year return -20%.

**Cap note:** most road EPC names are above the rank-1000 cap (PNC, Ashoka, KNR, HG Infra), so inside the cap this sub-sector is mainly IRB, GR Infra and InvITs.

**Hypothesis template:** "[Developer] value sits in [InvIT stake / toll portfolio / claims]; toll growth [x]% and claims collected [y]. Breaks if toll growth slows below WPI-linked increases or claims are not paid."

### 3.10 Railways and government construction PSUs (none held; RVNL, IRCON, NBCC, Titagarh, Jupiter Wagons, Texmaco, BEML, RITES)
**Type:** 4 for project PSUs; 5 for rolling-stock makers.

**What it is.** Rail and government construction, much of it awarded by nomination, plus wagon and coach makers.

**The numbers that decide value:**
- **Nomination vs competitive share**, which sets the margin. RVNL: competitive bids 5-6%, management-fee (nomination) work 8-10%.
- Order book that is actually in progress. RVNL: only about Rs 40,000 cr of the Rs 93,000 cr book is work in progress (Q1 call).
- EPS growth against the multiple.

**Real example: RVNL.**
- P/E 43.2x, needing about 21% EPS growth for ten years (d), against three-year EPS growth of -13%.
- 1-year return -41%. PL (Sell): 30x core earnings excluding other income, TP Rs 153.
- The sub-sector median shows the same mismatch: P/E 34.6x on -1% three-year EPS growth.

**Hypothesis template:** "[PSU]'s multiple rests on [budget allocation / order wins], not on delivered EPS. Holds only if the competitive-bid share does not rise faster than margin can absorb and the book turns into revenue at [x]% a year."

**Why none is held:** the yardstick (EPS growth against the multiple) does not support these prices.

### 3.11 Ports (Adani Ports, JSW Infra held; Gujarat Pipavav)
**Type:** 3, volume-driven asset owner.

**The numbers that decide value:** the latest monthly cargo; domestic and container market share; utilisation and new berths; EBITDA per tonne by segment; third-party share (JSW Infra); net debt / EBITDA after acquisitions.

**Real examples (shared guide section 6):**
- **Adani Ports.** Blended EBITDA per tonne rose from Rs 394 to Rs 478 in two years. Domestic share slipped to 27.6% and Mundra runs at 90-92% utilisation. Brokers' SOTPs value domestic ports at 16-18x EV/EBITDA and differ most on logistics (PL 10x, Emkay 20x).
- **JSW Infra.** The price pays for FY28 EBITDA of Rs 5,000 cr against Rs 2,604 cr in FY26 (capacity 186 to 300 MTPA). Third-party cargo slipped to 45%.

**Hypothesis template:** "[Port] grows volume [x]% against the market's [y]%, at EBITDA per tonne of Rs [z]; growth needs [new capacity] on schedule because utilisation is [u]%. Breaks if monthly volumes run below the guide run-rate, market share keeps slipping, or leverage rises above [2.5x] after acquisitions."

**Red flags:**
- consolidated growth driven by new acquisitions while domestic growth is low;
- captive cargo presented as market growth.

**Macro to watch:** IPA major-port cargo monthly; EXIM trade; container rates.

### 3.12 Airports (none held; GMR Airports)
**Type:** 1 for aero (AERA-regulated); non-aero is volume-driven.

**The numbers that decide value:**
- Passenger traffic.
- Aero yield against the regulator's allowed level. Delhi earns more than Rs 440 per passenger against AERA's Rs 365; the excess is clawed back in the next control period.
- Non-aero revenue share.
- Pending tariff orders.
- Net debt.

**Real example.**
- GMR Airports: P/E 219x, which is meaningless after interest and depreciation.
- Emkay values it on a SOTP with airport EBITDA x 25 (TP 120); ICICI on a DCF at 10.5% (TP 91).
- FY27E EV/EBITDA differs between them: 13.1x vs 25.2x. The method decides the answer.

**Hypothesis template:** "[Airport] grows passengers [x]% and non-aero [y]%; aero earnings follow AERA orders. Breaks if traffic slows, a tariff order cuts the allowed yield, or the claw-back is larger than modelled."

### 3.13 Cement (UltraTech held; Ambuja, Shree, JK Cement, Dalmia, ACC, Ramco and others)
**Type:** 6, converter.

**The numbers that decide value:**
- Volume growth against the industry (UltraTech +12.9% vs about 10%).
- **EBITDA per tonne, same quarter last year** (Q2 is seasonally weakest).
- Realisation and fuel, power and freight costs per tonne.
- Capacity additions and utilisation.
- Net debt through the capex cycle.

**Real example: UltraTech** (shared guide section 9).
- EBITDA per tonne was Rs 974 in Q2 FY27 against Rs 909 a year ago. Nine-quarter range: 640-1,253. Target Rs 1,400 by Mar-28.
- Brokers use 18x FY28E EV/EBITDA against about 14x where it trades. Axis gives EV per tonne of USD 207 falling to 141 as capacity grows.
- Net debt / EBITDA rose to 1.26x on capex and acquisitions.
- The sub-sector median RoE is only 8.1% (P/B 1.91x): cement earns modest returns on a heavy asset base.

**Hypothesis template:** "[Cement maker] grows volume [x]% against the industry's [y]% while holding EBITDA per tonne at Rs [z] (same quarter last year); value assumes [EBITDA/t target] and an EV/EBITDA of [m]x. Breaks if volume share is bought with lower EBITDA per tonne, or fuel costs rise without price increases."

**Red flags:**
- quarter-on-quarter comparisons;
- acquisitions inside YoY growth (India Cements at Rs 511 a tonne);
- new businesses (Ultravolt wires) blurring cement EBITDA per tonne.

**Macro to watch:** core-sector cement production; price channel checks; pet coke and coal prices.

### 3.14 Water (adjacent; WABAG)
**Type:** 4.

**What it is.** Water and wastewater EPC plus O&M (the O&M part is annuity-like).

**Real example: WABAG.**
- Order book Rs 20,207 cr, 68% EPC and 32% O&M.
- The Rs 23.3 bn Yanbu desalination order was still in the reported book after Motilal Oswal reported (27-Nov) that the customer had cancelled it for the second time.
- Receivables are 101 NWC days by the company's measure but about 240 days (ICICI), or 452 days including contract assets (MOSL, FY26).
- P/E 27.0x; brokers use 20-28x FY28E.

**Hypothesis template:** as for EPC, plus "O&M share [x]% supports a higher multiple; breaks on cancellations or if receivables keep rising".

### 3.15 Telecom towers (adjacent; Indus Towers)
**Type:** 2.

**The numbers that decide value:**
- Tenancy ratio (1.63x) and net tenancy additions.
- Rent per tenant (Rs 41,036 a month, -1.6% YoY).
- Exits.
- Collections from Vodafone Idea.
- Pre-Ind AS EBITDA.

**Real example.** Motilal Oswal's DCF at 11.5% and 2% terminal growth equals 6.2x Dec-28E pre-Ind AS EV/EBITDA, against a long-term average of 7.4x. Terminal value is 43% of EV (d). P/E 14.1x.

**Hypothesis template:** "[Towerco] adds tenancies at [x] a quarter with rent per tenant [stable/falling]; value is a DCF of contracted rent. Breaks if a telco's renewals come with large discounts or collections fall."

---

## 4. Hypothesis checklist for an Infra card

For each holding and shortlisted candidate:

1. **Sub-sector and type.** Use the table in section 1. For SOTP cases (L&T, NTPC, Techno Electric), name the parts.
2. **The two or three numbers that decide value** for that sub-sector (section 3), against the company's own guide and the same quarter last year.
3. **What the price assumes,** in one line:
   - reverse-P/E growth (types 3-6);
   - implied growth from P/B (type 1);
   - signed vs awarded capacity (type 2);
   - the holdco share (SOTP).
4. **Return since last rebalance, split into benchmark, sub-sector and stock.** Use the pack's attribution columns. Cables this quarter were a sub-sector move; CG Power's lag was stock-specific.
5. **What would break the thesis next quarter,** taken from the sub-sector's template above.
6. **Eligibility flags** with fail comments.

---

### Sources and dates

| Data | Source | As of |
|---|---|---|
| Holdings, weights, returns, peer returns | `rebalance_2026Q4/data/returns_SCTR_0005.csv` (Redash 1235 / 2396 frozen in `cycles/2026Q4/data/redash/`) | 16-Sep-26 to 3-Dec-26 |
| Universe and sub-sectors | `universe.csv`; `config/sectors/infra.yaml` | approved 8/9-Dec-26 |
| Multiples, medians, reverse P/E | `../learn/2026Q4/data/valuation_examples_2026-12-09_v2.csv`, `subsector_medians_2026-12-09_v2.csv` (v2: net debt on one date; v1 kept) (workbook price date 2-Dec-26) | 9-Dec-26 |
| KPIs, broker methods, quotes | `../learn/2026Q4/evidence/<TICKER>.md` | Q2 FY27; broker notes Aug-Dec 2026 |
| Method | `../learn/LEARN_valuation_by_business_type.md` | 9-Dec-26 |
