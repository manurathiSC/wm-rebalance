# How to value infrastructure and AI-data-centre stocks: by business type

A practical guide for the Infra Tracker (SCTR_0005) and the AI & Data Center Value Chain Theme (SCNM_0027). It uses 36 real stocks with numbers from the Dec-26 rebalance: the model workbook (prices of 2 Dec 2026), Q2 FY27 company decks and calls, and broker reports dated Aug to Dec 2026.

**Who it is for:** the fund manager learning the sub-sectors, and the agents that write stock cards and sub-sector views. Agents: section 13 tells you how to use this guide when a new quarter's data arrives.

**How to read it:**
- Sections 1-3 are the method: the business types, the five questions, and the tools.
- Sections 4-12 take one business type each, with real examples.
- Section 13 is the hypothesis protocol for new data. Section 14 lists the traps in our own data, section 15 is the quarterly checklist, and section 16 is a glossary.
- Numbers marked **(d)** are our arithmetic on sourced numbers. Everything else has a source in the evidence file for that stock: `learn/2026Q4/evidence/<TICKER>.md`. Each evidence file gives the page and date for every number.
- Where we describe general valuation practice, as opposed to our data, we say so.

**Companion guides:**
- `infra_tracker/LEARN_infra_analysis.md`: the 15 Infra sub-sectors, one at a time.
- `ai_dc_theme/LEARN_ai_dc_analysis.md`: the data-centre lens. How much of a price is the DC story, DC platform economics and GPU clouds.
- `metal_tracker/LEARN_metal_analysis.md`: spreads, cycle position, EV/EBITDA and SOTP for metals. Cement and cables (section 9) borrow its ideas.

**Valuation is context, not a mark.** That is the same rule as in Metal and Realty. Marks are against the company's own guidance and trend. Valuation tells the manager how much good or bad news is already in the price.

---

## 1. The big idea: value follows how the money is earned

> **In one line:** two stocks in the same sub-sector can need different yardsticks, and two stocks in different sub-sectors can need the same one. First decide how the company earns its money; the yardstick follows.

Metal had one idea that held everything together: every company is a price-taker, so you value the spread at mid-cycle. Infra and AI-DC have no single idea:
- NTPC earns a return fixed by a regulator.
- Siemens earns whatever a supply-short market lets it charge.
- NCC earns a thin margin and waits to be paid.
- UltraTech earns a spread, like a steel maker.

So we sort every stock into one of eight business types and value it by the rules of that type.

| # | Business type | How it earns | Main yardstick | The question that decides value | Our examples |
|---|---|---|---|---|---|
| 1 | **Regulated-return asset owner** | A return on equity fixed by a regulator (CERC, AERA) on assets it owns | P/B on regulated equity vs allowed RoE; dividend / DPU yield vs the 10-year G-sec | How fast does the regulated asset base grow, and what are bond yields doing? | POWERGRID, NTPC, GMRAIRPORT; IndiGrid (InvIT) |
| 2 | **Contracted-cash-flow asset owner** | Long contracts: PPAs, tower rental agreements, toll concessions | DCF; EV/EBITDA; EV per MW; P/B only with future RoE | Are the contracts signed, and is the counterparty good for the money? | NTPC Green, Adani Green, Adani Power, Indus Towers, IRB |
| 3 | **Volume-driven asset owner** | Owns long-lived assets; earnings = volume x tariff | EV/EBITDA; EV per tonne of capacity | Will volume keep growing faster than the market? | Adani Ports, JSW Infra |
| 4 | **Order-book contractor** | Bids for projects, earns a thin margin (5-10%), gets paid late | P/E on forward earnings; order book / revenue; cash conversion | Is the order book good quality, and does profit turn into cash? | L&T, NCC, KEC, RVNL, WABAG, Techno Electric |
| 5 | **Equipment maker in a long upcycle** | Builds products against orders; margins rise when supply is short | P/E (high) and reverse P/E; ROCE | How many years of high growth is the price assuming, and is today's margin a peak? | CG Power, Siemens, Siemens Energy India, GE Vernova T&D, Schneider, TD Power, Cummins (AI-DC: Blue Star, KRN) |
| 6 | **Converter of a commodity input** | A spread or conversion margin on a commodity (limestone and fuel, copper) | EBITDA per tonne; volume growth with the commodity effect removed; EV per tonne | Is volume growing, and is today's spread normal? | UltraTech, Polycab, KEI, APAR |
| 7 | **Policy-protected manufacturer** | Makes equipment whose demand and margin are set by policy (ALMM, duties, US incentives) | P/E or EV/EBITDA on **normalised** margin | What is the margin once the protection or the shortage ends? | Suzlon, Waaree Energies |
| 8 | **Compute and systems integration** | Sells or rents computing hardware; lumpy orders, few customers, pass-through costs | P/E on multi-year average; EBITDA after realistic depreciation | Is growth repeatable, and is depreciation honest? | Netweb, Black Box, E2E Networks |
| + | **Holding company / several businesses** (an overlay on the others) | Two or more of the above in one listed company | Sum of the parts (SOTP) with a holding-company discount | What is each part worth, and is one part (often the theme part) priced richly? | L&T, NTPC, Bharti Airtel, Anant Raj, Techno Electric, IRB |

### Where each sub-sector sits

| Portfolio | Sub-sector | Type | Comment |
|---|---|---|---|
| Infra | transmission | 1 | POWERGRID's RTM assets are cost-plus. TBCB projects are contracted tariffs (type 2) won in bids. InvITs are yield vehicles. |
| Infra | power_generation | 1 or 2 | NTPC, NHPC, SJVN: regulated cost-plus (1). Adani Power, JSW Energy: long PPAs plus a merchant share (2). |
| Infra | renewable_ipp | 2 | PPA/PSA-backed. The question is signed vs awarded capacity. |
| Infra | telecom_towers | 2 | Rental contracts with telcos; counterparty risk (Vodafone Idea). |
| Infra | roads | 2, or 4 for road EPC | Toll and HAM concessions (2); road builders such as GR Infra are contractors (4). |
| Infra | airports | 1 | AERA sets aero tariffs on a regulated asset base; non-aero is volume-driven. |
| Infra | ports | 3 | Tariffs are not regulated for private ports; volume and mix drive value. |
| Infra | epc, water | 4 | |
| Infra | rail_govt | 4, or 5 for rolling-stock makers | RVNL, IRCON, NBCC are contractors. Titagarh and Jupiter Wagons are manufacturers. |
| Infra | heavy_electrical, capital_goods | 5 | |
| Infra | cables_wires, cement | 6 | |
| Infra | renewable_equipment | 7 | |
| AI-DC | electrical_infra, power_backup, cooling | 5 | The same companies as Infra. The DC lens is in the AI-DC guide. |
| AI-DC | cables | 6 | |
| AI-DC | construction_mep | 4 | |
| AI-DC | compute_it | 8 | |
| AI-DC | dc_platforms | 2 + overlay | DC leases are contracted rent. Every listed DC owner sits inside a bigger company (Anant Raj, Bharti's Nxtra, Reliance, Adani). |
| AI-DC | connectivity | overlay | Bharti is a telco with a DC arm; equipment makers (HFCL, Tejas) are type 5 or 8. |
| AI-DC | renewable_power_for_dc | 7 or 2 | Renewable-energy companies first. |

**The first question for any stock in these two portfolios:** which type is it, and if it is several, how much of its value comes from each? Everything below follows from that.

---

## 2. Five questions for every stock

> **In one line:** what earns the money, what is priced in, how much is already visible, does profit become cash, and is today's margin normal?

1. **What earns the money?** That gives the business type and the yardstick (section 1).
2. **What is priced in?** Turn the multiple into an assumption you can argue with: years of growth (reverse P/E, section 3.2), the RoE and growth behind a P/B (3.3), or the share of a DCF that is terminal value (3.5). "Expensive" and "cheap" are not answers; "the price needs 25% EPS growth for ten years" is.
3. **How much of the next 2-3 years is already visible?** This means the order book for contractors and equipment makers, regulated equity and capitalisation for utilities, signed PPAs for IPPs, tenancies for towers and contracted MW for DC platforms. Visibility only counts if it is good quality (slow-moving orders, unsigned PPAs and cancelled awards do not count).
4. **Does profit become cash?** Operating cash flow against EBITDA, and working-capital days. This splits good contractors from bad ones and decides whether growth is self-funded.
5. **Is today's margin normal?** Compare it with the company's own five-year history and with what management calls "normalised". A high P/E on peak margins is the most common expensive mistake in this universe (sections 8 and 10).

---

## 3. The toolkit

### 3.1 P/E and the cycle: compare today's earnings with their own history

The workbook gives five years of EPS (FY22-FY26) and the last twelve months. Dividing today's EPS by the five-year average shows whether a stock is being valued on unusually high earnings. Prices are as of 2 Dec 2026.

| Stock | Type | P/E (last 12 months) | Last-12-month EPS / 5-year average EPS (d) | P/E on the 5-year average EPS (d) | Reading |
|---|---|---|---|---|---|
| GE Vernova T&D | 5 | 79.0x | **3.82x** | **289x** | Margin went from negative (FY22) to about 27% (FY26). The price assumes the new margin is permanent. |
| Netweb | 8 | 68.7x | **3.84x** | 254x | One large sovereign AI order lifted earnings. |
| Waaree Energies | 7 | **18.9x** | **2.62x** | 46x | A low P/E on earnings 2.6x normal: the market expects margins to fall (the Hindalco pattern from the Metal guide). |
| KRN Heat Exchanger | 5 | 55.3x | 2.67x | 143x | Small base, fast growth. |
| TD Power | 5 | 61.9x | 2.44x | 147x | |
| Bharti Airtel | + | 43.2x | 2.24x | 84x | Tariff hikes lifted mobile earnings. |
| Suzlon | 7 | **22.3x** | **1.89x** | 44x | Same as Waaree: the market does not trust the margin. |
| CG Power | 5 | 93.5x | 1.58x | 147x | |
| Siemens Energy India | 5 | 66.6x | 1.56x | 101x | |
| L&T | 4 | 32.3x | 1.43x | 46x | |
| UltraTech | 6 | 42.8x | 1.30x | 56x | |
| POWERGRID | 1 | 16.1x | **1.04x** | 17x | Earnings barely move. That is the point of a regulated utility. |
| Siemens | 5 | 90.4x | 0.84x | 71x | The demerger of Siemens Energy India (FY26) cut the EPS base, so history is not comparable. |

*Source: workbook `stock_master.csv` (price date 2026-12-02), `eps_2022..2026`, `eps_actvalue_ltm`; table in `learn/2026Q4/data/valuation_examples_2026-12-09_v2.csv`. EPS history may not be adjusted for splits or demergers: read the shape, not the decimals.*

**What it teaches:**
- **Two stocks with the same earnings jump get opposite multiples, depending on whether the market believes the jump.** GE Vernova T&D (3.8x normal earnings) trades at 79x. Waaree (2.6x normal earnings) trades at 19x. The market treats one as a structural rise in margin and the other as temporary. Your job is to decide which side has the better evidence (sections 8 and 10).
- **For a regulated utility the ratio is close to 1.0x**, so its trailing P/E is a fair summary. For an upcycle equipment maker the trailing P/E alone hides the main question.

### 3.2 Reverse P/E: turn a multiple into years of growth

> **In one line:** a P/E of 90 is not "expensive"; it is a claim that earnings will grow fast for a long time. Work out how fast and how long, then judge the claim.

**The idea (general valuation practice).** Suppose you buy a stock at P/E₀ and want to earn your cost of equity *r* from the price alone (ignore dividends, which are small here). After *N* years the price must be P₀(1+r)ᴺ. If EPS grows at *g*, the P/E then is P/E₀ x ((1+r)/(1+g))ᴺ. Assume that once fast growth ends the stock settles at a "normal" P/E, here 20x. Then:
- the **years of growth needed** at rate *g* are N = ln(P/E₀ / 20) / ln((1+g)/(1+r));
- the **growth needed over 10 years** is g = (1+r) x (P/E₀ / 20)^(1/10) - 1.

The assumptions are ours: r = 12%, ending P/E 20x. Change them and the numbers change, but the ranking does not.

| Stock | Type | P/E (last 12 months) | **EPS growth needed for 10 years (d)** | Years needed at 20% growth (d) | Years needed at 25% growth (d) | EPS growth delivered, last 3 years (workbook) |
|---|---|---|---|---|---|---|
| Schneider Electric Infra | 5 | 161.6x | **38%** | 30 | 19 | 27% |
| CG Power | 5 | 93.5x | **31%** | 22 | 14 | 17% |
| Siemens | 5 | 90.4x | **30%** | 22 | 14 | 6% (demerger base) |
| GE Vernova T&D | 5 | 79.0x | **29%** | 20 | 12.5 | from a loss base |
| Netweb | 8 | 68.7x | 27% | 18 | 11 | 59% |
| Blue Star | 5 | 67.6x | 27% | 18 | 11 | 23% |
| Siemens Energy India | 5 | 66.6x | 26% | 17 | 11 | n/a (no 3-year history in the workbook) |
| TD Power | 5 | 61.9x | 25% | 16 | 10 | 35% |
| JSW Infra | 3 | 57.5x | 25% | 15 | 10 | 24% |
| Cummins India | 5 | 52.7x | 23% | 14 | 9 | 25% |
| UltraTech | 6 | 42.8x | 21% | 11 | 7 | 17% |
| APAR | 6 | 42.6x | 21% | 11 | 7 | 15% |
| Polycab | 6 | 36.2x | 19% | 9 | 5 | 28% |
| KEI | 6 | 34.2x | 18% | 8 | 5 | 22% |
| L&T | 4 | 32.3x | 18% | 7 | 4 | 20% |
| Adani Ports | 3 | 31.4x | 17% | 6.5 | 4 | 25% |
| POWERGRID | 1 | 16.1x | 10% | 0 | 0 | 1% |
| NCC | 4 | 11.1x | 6% | 0 | 0 | 6% |

*Source: (d) from workbook P/E; script `learn/2026Q4/scripts/valuation_examples.py`. Three-year EPS growth is the workbook field `three_year_eps_growth`.*

**How to read it:**
- **Look at the gap between growth needed and growth delivered.** Polycab, KEI, L&T and Adani Ports need less growth than they have delivered, so their prices assume the recent record continues, not that it gets better. Schneider and CG Power need far more than they delivered over three years, so their prices assume the next decade is better than the last three years.
- **A small change in growth rate is a big change in duration.** CG Power at 25% growth needs 14 years; at 20%, 22 years. This is why order-inflow misses hit these stocks hard even when profit still grows: the market quietly lowers *g* and the required duration jumps.
- **The brokers' own words say the same.** Nuvama on GE Vernova T&D: "GVTD's valuation already discounts our estimated 24% EPS CAGR over FY26–28E assuming ~26% EBITDA margin" (7-Aug-2026). YES Securities on CG Power uses 60x Sep-28E because "these multiples will sustain" through a "once-in-50 years grid build-out" (24-Oct-2026). The reverse P/E shows what has to be true for those two views to be right.

### 3.3 P/B against RoE: the utility yardstick

> **In one line:** a regulated utility is worth more than its book value only by as much as its return beats the cost of equity, adjusted for growth.

**The formula (general valuation practice).** For a business that earns a steady return on equity (RoE) and grows its book at *g*, with cost of equity *r*:

**fair P/B = (RoE - g) / (r - g)**

Run it backwards on today's P/B and you get the growth the market is paying for:

| Stock | P/B (FY26 book) | RoE FY26 (derived) | Growth the price implies at r = 11% (d) | At r = 12% (d) | What the sources say |
|---|---|---|---|---|---|
| POWERGRID | 2.59x | 16.5% | **7.5%** | 9.2% | PL models regulated equity growing **7-9% a year** (Rs 945 bn FY26 to Rs 1,186 bn FY29E). Nuvama's grid: core RoE 13.5-17% x growth 5-8% gives Rs 208-412; base case 15% RoE, 7% growth = Rs 283 (Aug-26). |
| NTPC | 1.60x | 14.0% | **6.0%** | 7.5% | Brokers value regulated equity at 1.8-2.3x book (Axis, PL, Nuvama). Nuvama puts core RoE at 19.5%; consolidated RoE is lower because it includes subsidiaries still building. |
| Indus Towers | 2.52x | 19.8% | 6.0% | 7.6% | Motilal Oswal's DCF uses 11.5% and 2% terminal growth. |
| NTPC Green | 3.65x | **2.8%** | formula breaks | | RoE is far below any cost of equity, so the whole price is a bet on future RoE once capacity is commissioned. |

*Sources: P/B and RoE from the workbook (`pb_derived`, `roe_2026_derived`); broker numbers from `evidence/POWERGRID.md`, `NTPC.md`, `INDUSTOWER.md`.*

**What it teaches:**
- **For POWERGRID the market's implied growth (7.5% at 11%) sits inside PL's 7-9% regulated-equity growth.** The stock is priced for the plan, no more. Upside needs capitalisation to beat the plan or rates to fall.
- **The cost of equity matters as much as the business.** Moving *r* from 11% to 12% moves POWERGRID's implied growth from 7.5% to 9.2%. In plain terms, a one-point rise in the rate the market demands takes roughly a fifth off fair P/B. Bond yields move utilities.
- **P/B only works where book value is the earning asset base.** It is useless for GE Vernova T&D (P/B 42x on RoE 55%) or Netweb (P/B 35x): their value is in know-how and order books, not in assets on the balance sheet.

### 3.4 EV/EBITDA, and which EBITDA

EV/EBITDA compares companies with different debt and depreciation (Metal guide section 4). In this universe the trap is the definition of EBITDA:
- **Leases (Ind AS 116).** Indus Towers reports EBITDA of Rs 45.9 bn for Q2 but Rs 35.1 bn after paying lease rent ("pre-Ind AS"). Motilal Oswal's 6.2x multiple and its DCF use the **pre-Ind AS** figure. Net debt including leases is Rs 175 bn; excluding leases it is **net cash** of Rs 34 bn. Mixing bases changes the multiple by a third.
- **A lender inside a contractor.** L&T's group EBITDA includes L&T Finance (Rs 13.9 bn in Q2), and group debt includes Rs 1,233 bn of the lender's borrowings. EV/EBITDA on the consolidated numbers means nothing; value the parts (section 12).
- **Other income.** GE Vernova T&D's Q2 PAT jumped 44% partly because other income tripled (Rs 503 mn vs Rs 186 mn). Motilal Oswal: "Due to higher other income, PAT stood at INR4.3b, surging 44% YoY, beating our estimate by 16%."
- **Construction accounting in InvITs.** IndiGrid's Q2 revenue of Rs 1,315 cr includes Rs 443 cr of service-concession accounting; operating revenue is Rs 872 cr.

**Our multiples:** EV/EBITDA on the last four quarters (screener.in, held stocks only) and EV/EBIT on FY26 for all stocks are in `learn/2026Q4/data/valuation_examples_2026-12-09_v2.csv` (v2, 9-Dec-26: EV uses net debt on one date, 31-Mar-26 debt less 31-Mar-26 cash; v1 subtracted 30-Sep cash). The workbook's `operating_profit` is **after depreciation**, so it is EBIT, not EBITDA (POWERGRID FY26 Rs 26,363 cr against screener EBITDA of about Rs 9,700 cr a quarter).

### 3.5 DCF and the terminal-value share

For long-life assets (towers, airports, transmission, DC platforms) brokers use a discounted cash flow (DCF). Two checks matter:
- **What share of the value is the terminal value** (everything after the forecast years)? Motilal Oswal's Indus Towers DCF: present value of forecast cash flows Rs 542 bn, terminal value Rs 416 bn, so **43% of EV is terminal (d)**. Anand Rathi's DCF of TD Power has about **85%** of value in the terminal value (d, evidence file). When most of the value is the terminal, the DCF is really a guess about growth and margins after the forecast period.
- **What discount rate is used?** ICICI Securities values GMR Airports on a DCF at a 10.5% cost of equity (TP 91). Emkay uses a SOTP with airport EBITDA x 25 (TP 120). Their FY27E EV/EBITDA differ: 13.1x (Emkay) vs 25.2x (ICICI). Same company, same quarter: the method choice alone moves the target by a third.

### 3.6 Yield instruments: InvITs

An InvIT pays out most of its cash. It is valued like a bond with some growth:
- **Distribution per unit (DPU).** IndiGrid paid Rs 4.12 a unit in Q2 against a guide of Rs 16.48 for FY27.
- **NAV per unit.** About Rs 138.5, down from about Rs 148.4 a year ago. Management attributes about half of the fall to the risk-free rate rising from 6.8% to 7.2%, and 25-30% to an SPV tax change.
- **Leverage.** Net debt is 60.4% of AUM against a 70% cap; it has raised equity before at 64-65%. Cost of debt is 7.46%; the hurdle for new projects is a 12-13% IRR.

**Lesson:** an InvIT's price moves with the 10-year G-sec at least as much as with operations. PAT (Rs 79 cr in Q2) is not the payout measure; net distributable cash flow (NDCF) is.

### 3.7 Sum of the parts and holding-company discounts

When one listed company holds businesses with different economics, value each with its own yardstick and add them up. Brokers usually take a **holding-company discount (20-30%)** off listed stakes, because the parent's shareholders do not control the cash. Section 12 has worked examples (L&T, NTPC, IRB, Techno Electric, Anant Raj, Bharti).

### 3.8 Per-unit yardsticks

**What it is:** EV per MW (power plants, DC platforms), EV per tonne of capacity (cement, ports), and EV per tower or per tenancy (towers). Each one compares what the market pays per unit with what a new unit costs to build (replacement cost, Metal guide section 4).
- **What our sources hold:** Techno Electric's DC platform DCF, and L&T's about USD 750 mn for 10,000 GPUs at a 30 MW site.
- **Cement:** Axis states UltraTech's EV per tonne of capacity at **USD 207 / 168 / 158 / 141** across its forecast years (21-Oct-2026). The number falls because capacity grows faster than EV. Motilal Oswal tracks one-year-forward EV per tonne alongside EV/EBITDA.
- **Ports:** Adani Ports bought Evos (European liquid storage) at **11.7x CY25 EV/EBITDA**, below the 16-18x brokers put on its own domestic ports. Buying assets cheaper than the market values your own adds value, if they earn as well.
- **DC platforms:** Anant Raj gave capex of about **INR 260 m per MW** for co-location (via Motilal Oswal, Q1 FY27). The AI-DC guide works these through.

---

## 4. Type 1: Regulated-return asset owners (POWERGRID, NTPC, GMR Airports, IndiGrid)

> **In one line:** the regulator fixes the return on each rupee of equity in service, so value = regulated equity x (allowed RoE vs cost of equity), and growth = how fast new assets enter service.

**How the money is made.** A regulated utility builds an asset (a transmission line, a power plant, an airport terminal). Once the regulator admits it, the company earns a fixed return on the equity it put in, plus recovery of costs (fuel, interest, depreciation). This is **cost-plus**. The company does not need to win customers. It needs to:
- get assets **capitalised** (in service and in the tariff) on time;
- keep **availability** above the level that earns incentives;
- collect from state distribution companies (discoms).

### What drives value, in order
1. **Growth in regulated equity**, driven by capitalisation, not capex. POWERGRID raised its FY27 capex guide to Rs 37,000-40,000 cr but **cut** its capitalisation guide to Rs 25,000-30,000 cr. H1 capitalisation was Rs 9,300 cr, 31-37% of the guide. Earnings follow capitalisation.
2. **The allowed RoE versus the cost of equity.** CERC sets RoE in five-year blocks. None of our Q2 sources states the 2024-29 number (PL labels RTM assets "RoE fixed" without giving it), so check the regulation before quoting it.
3. **Interest rates.** Utilities are long-duration assets. A higher 10-year G-sec raises the cost of equity and lowers fair P/B (section 3.3).
4. **Receivables.** POWERGRID's receivables are 10.5 days; the key risk across the sector is discom dues.

### Worked example: POWERGRID (held in Infra, 11.55%)
- **Scale:** gross fixed assets Rs 3.29 lakh cr; 1.88 lakh ckm of lines; 6.49 lakh MVA (Sep-26).
- **Visibility:** works in hand of about Rs 2.20 lakh cr (TBCB Rs 1.95 lakh cr, RTM Rs 0.25 lakh cr), about **8x FY26 capitalisation** (ICICI). H1 FY27 TBCB wins carry about Rs 8,107 cr of annual tariff.
- **Three brokers, three methods:**

| Broker | Date | Method | TP |
|---|---|---|---|
| ICICI Securities | 4-Nov-26 | 16x FY29E EPS of Rs 21.3 | 350 |
| PL Capital | 3-Nov-26 | 2.5x 1H FY29 book value (about 4% dividend yield) | 321 |
| Nuvama | 7-Aug-26 | SOTP: FY28 regulated equity x 2.1 = Rs 248; equity in CWIP x 1.0 = Rs 21; cash x 1.0 = Rs 13 | 283 |

- **Reading:** Nuvama's 2.1x on regulated equity is close to the fair P/B the formula gives for 16.5% RoE, 6% growth and an 11% cost of equity: (16.5 - 6)/(11 - 6) = **2.1x (d)**. The market pays 2.59x on reported book, which implies about **7.5% growth** (section 3.3), inside PL's 7-9%. The price is "the plan, delivered".
- **Reported growth can mislead.** Q2 operating income rose Rs 887 cr, but Rs 354 cr of regulatory effect and Rs 193 cr of non-recurring items took net growth to about Rs 340 cr. ICICI calls the regulatory part lower depreciation on mature cost-plus assets: structural, not timing.
- **Workbook:** P/E 16.1x, EV/EBITDA 11.2x (d), net debt / EBITDA 3.8x (d, using total debt Rs 1.48 lakh cr less cash Rs 16,133 cr, both at 31-Mar-26). 1-year return +3.6%.

### Worked example: NTPC (held in Infra, 7%), a regulated utility with a growth subsidiary
- **The street's method:** all four brokers use the same three-part SOTP:
  - regulated equity at **1.8-2.3x** book (Axis 1.8x Sep-28E, PL 1.8x 1H FY29E, Nuvama 2.3x FY29E);
  - capital work in progress and cash at 1x book;
  - the listed NTPC Green stake at market price less a **25% (Axis, PL) or 30% (Nuvama) holding-company discount**. PL: Rs 695 bn market cap x 89% stake, less 25% = **Rs 48 per NTPC share**.
- **Three PATs in one quarter:** reported Rs 7,351 cr, management-adjusted Rs 7,152 cr, and Axis's figure net of regulatory deferral, Rs 5,415 cr. **Always ask which PAT a P/E uses.**
- **Regulated equity can fall for accounting reasons.** Standalone regulated equity fell to Rs 92,926 cr only because coal mines moved into a subsidiary.
- **Workbook:** P/E 10.9x, P/B 1.60x, RoE 14.0%; net debt / EBITDA 4.4x (d).

### Worked example: GMR Airports, a regulated asset plus a volume business
An airport earns aero revenue (landing, parking, passenger fees), regulated by AERA on a regulated asset base. It also earns non-aero revenue (retail, F&B, real estate), which grows with passengers and is not capped.
- **Regulation works both ways.** Delhi earns more than Rs 440 per passenger in aero yield against the regulator's Rs 365; the excess is **clawed back in the next control period**. Today's earnings are partly a loan from the future.
- **The method changes the answer:** Emkay (29-Oct-26) SOTP with airport EBITDA x 25 plus land less net debt gives TP 120. ICICI (30-Oct-26) DCF at 10.5% cost of equity gives TP 91.
- **Workbook:** P/E 219x, which is meaningless (thin profit after heavy interest and depreciation). EV/EBIT 35.8x (d; net debt Rs 35,737 cr at 31-Mar-26). Value it on EV/EBITDA or DCF.
- **Source conflict:** Hyderabad tariff Rs 538/640 (management) vs Rs 426/445 (ICICI). See the evidence file.

### Worked example: IndiGrid (held in Infra, 5.32%), a yield vehicle
See section 3.6. The NAV fell about 7% in a year, half of it from a 40 bp rise in the risk-free rate. The stock returned -6.1% between 16-Sep and 3-Dec, 12.8 points behind the benchmark, while operations were steady. **When an InvIT underperforms, check the 10-year G-sec before blaming the trust.** The workbook has no row for InvITs; use trust IR documents.

### Traps for type 1
- Capex is not capitalisation; only assets in service earn.
- Reported PAT includes regulatory deferrals and true-ups; use the adjusted figure, and say which.
- Tariff over-recovery is a future claw-back (GMR Delhi).
- The workbook's net debt for these companies is wrong (section 14).

### When new data arrives, check
1. Capitalisation against the FY guide (not capex).
2. Availability against the incentive threshold; disincentives (NTPC halved to Rs 332 cr in H1).
3. New wins (TBCB annual tariff), and regulated equity growth vs 7-9%.
4. Receivable days.
5. Move in the 10-year G-sec since the last quarter.

---

## 5. Type 2: Contracted-cash-flow asset owners (NTPC Green, Adani Green, Adani Power, Indus Towers, IRB)

> **In one line:** the asset earns under a long contract, not a regulator, so value = the contracted cash flows discounted at a rate that reflects the counterparty, plus whatever uncontracted upside you can defend.

This type is broad: renewable producers, thermal producers with PPAs, tower companies and toll roads. So we use more examples. They share three questions:
1. **How much of the capacity is contracted?** Signed PPA, not just "awarded".
2. **How good is the counterparty?** Discoms, Vodafone Idea, NHAI.
3. **What does a new unit of capacity earn compared with what it costs?** EV per MW or per tower against build cost.

### Renewable producers (NTPC Green, Adani Green): paying for future RoE
| | NTPC Green | Adani Green |
|---|---|---|
| P/E (last 12 months) | 114x | 112x |
| P/B | 3.65x | 10.5x |
| RoE FY26 (derived) | **2.8%** | 10.3% |
| EPS growth needed for 10 years at 12% (d, section 3.2) | 33% | 33% |
| Net debt (31-Mar-26, same date; DB) | Rs 30,959 cr | Rs 94,706 cr |
| 1-year return | -13.6% | +21.6% |

*Workbook, price date 2-Dec-26.*

- **The point:** with RoE of 3-10% the P/B formula says these should trade **below** book. They trade at 3.7x and 10.5x because the market values the **pipeline**, not today's assets. That makes **signed vs awarded capacity** the key number (Infra config nudge: "unsigned PSAs and curtailment are the main risks").
- **Before the grid connects, the asset does not earn.** NTPC Green's temporary sales before grid connection cover O&M and interest but not depreciation. A delay in transmission connection is a delay in RoE.
- NTPC Green's operating EBITDA margin is 89% (H1 FY27). Margin is not the question; utilisation of capital is.
- **Gap:** no NTPC Green-only deck, call or broker report is in our sources. Operational GW, CUF and the PPA-signed pipeline are missing (see the evidence file). The best "valuation" we have is how NTPC's brokers value the stake (section 4).

### Thermal producer with PPAs (Adani Power)
- **The mix decides the multiple.** Merchant (spot) capacity is now 11% of volume and 15% of EBITDA, against 24% of each a year ago; 62% of the about 24 GW pipeline has long-term PPAs. Less merchant means less upside in a price spike, but safer earnings.
- **Street:** PL values it at **18x Sep-28E EV/EBITDA** (TP 259), against the stock's own two-year-forward average of **9.4x**. The broker is paying about twice the historical multiple for a contracted growth pipeline.
- **Workbook:** P/E 21.3x, EPS 1.46x its five-year average, 1-year return +36%.
- Keep Adani-group governance items apart from operations on the card (same rule as for Adani Ports).

### Towers (Indus Towers)
- **How it earns:** about 270,500 towers. Each extra tenant on an existing tower adds rent at little extra cost, so the **tenancy ratio** (1.63x) drives returns. The incremental tenancy ratio in Q2 was 2.75x; pre-tax ROCE was 25.3%.
- **Rent per tenant is falling:** Rs 41,036 a month, -1.6% YoY. Renewal discounts are being given to keep tenants.
- **Counterparty:** Motilal Oswal estimates Indus took about 73% (gross) of Vodafone Idea's tenancy additions since Q2 FY25. The key monitorables are Jio's renewals and Vi's fundraise. Vi collections are not disclosed.
- **Valuation:** DCF at 11.5%, terminal growth 2% = **6.2x Dec-28E pre-Ind AS EV/EBITDA**, TP Rs 410; terminal value 43% of EV (d). Motilal's history: 6.3x now vs a long-term average of **7.4x**. Dividend yield 4.9% / 6.8% FY27E/28E.
- **Workbook:** P/E 14.1x, P/B 2.52x, RoE 19.8%.

### Toll roads (IRB)
- **Value sits in the trusts and claims, not in the P&L.** Anand Rathi's SOTP puts about **47% of value** in IRB's 51% Private InvIT stake (DCF) and about **24% in arbitration awards**. The EPC arm is valued at 15x FY28E EPS.
- **Order book is not visibility here.** The about Rs 43,400 cr book is mostly O&M work on IRB's own InvIT roads, so book-to-bill means little.
- **Workbook:** P/B 0.99x, RoE 4.2%, 1-year return -20%.
- **Gap:** no Q2 broker report (Anand Rathi's Q1 note only).

### Traps for type 2
- Awarded is not signed.
- Pre-grid-connection revenue does not cover depreciation.
- Lease accounting doubles net debt (towers).
- Arbitration awards are cash only when paid.
- Group governance is a separate risk.

### When new data arrives, check
1. Contracted (signed) capacity vs operational vs awarded.
2. CUF / PLF / tenancy ratio.
3. Counterparty collections.
4. Net debt / EBITDA on a stated basis.
5. For towers: rent per tenant and exits.

---

## 6. Type 3: Volume-driven asset owners (Adani Ports, JSW Infra)

> **In one line:** a port owns a long-lived asset with low marginal cost, so value = volume growth x tariff x the length of the concession, and EV/EBITDA is the yardstick.

**How the money is made.** A port operator holds a 30-year-plus concession, builds berths, and earns a fee per tonne or per container handled, plus storage, marine and logistics services. Once a berth is built, extra cargo costs little to handle. That is why domestic port EBITDA margins are above 70%. Private port tariffs are not regulated the way airport tariffs are, so the value drivers are:
- **volume growth vs the market** (market share);
- **revenue and EBITDA per tonne** (cargo mix: containers earn more than coal);
- **utilisation**: a full port has to build before it can grow;
- the **capex and acquisitions** needed to keep growing.

### Worked example: Adani Ports (held in Infra, 6.61%)
- **Volume:** about 142 MMT in Q2 FY27, +15% YoY. Domestic grew +3.8% to 118.5 MMT, international +147% to 24 MMT (new terminals in Australia and Colombo). Monthly cargo for Oct and Nov-26 was 51 and 50 MMT (+27% and +22% YoY).
- **Share is slipping at home:** all-India share fell to 27.6% from 28.1%; container share to 44.4% from 45.9%. Mundra runs at 90-92% utilisation, with some terminals above 100%. **The company is capacity-constrained, not demand-constrained**, so new berths (CT-5, Colombo phase 2) decide H2 growth.
- **Per tonne:** blended EBITDA per tonne rose from **Rs 394 (Q2 FY25) to Rs 478 (Q2 FY27)**. Domestic is Rs 439; international went from Rs 273 to Rs 354 as new terminals ramped. Domestic port margin is 72.5%; international 47.7% (24.2% a year ago).
- **Guidance raised:** FY27 revenue Rs 44,000-46,000 cr and EBITDA Rs 26,000-27,000 cr, each raised by Rs 1,000 cr.
- **Balance sheet:** net debt / EBITDA 1.8x (company). It goes to about 2.76x pro forma after buying Evos, then back toward a 2.5x target. FY27 capex guide is Rs 15,000-17,000 cr, excluding international and M&A. Workbook FCF halved in FY26 (Rs 10,484 cr to Rs 5,109 cr) while CFO rose: this is the capex step-up.
- **How the street values it: a SOTP, and brokers disagree most on logistics.**

| Broker | Date | Domestic ports | International | Logistics | Marine | Basis | TP |
|---|---|---|---|---|---|---|---|
| PL Capital | 28-Oct-26 | 18x | 16x | **10x** | (in others) | Sep-28E EBITDA | 2,248 |
| Emkay | 6-Dec-26 | 16x | 12x | **20x** | 15x | Dec-28E EBITDA; Vizhinjam separately (Rs 118 a share) | 2,300 |
| Motilal Oswal | 23-Oct-26 | 17x blended | | | | FY28E EV/EBITDA | 2,130 |

- **Reading:**
  - The domestic port multiple (16-18x) carries most of the value: PL's domestic ports alone are Rs 1,920 of its Rs 2,248.
  - PL says the stock trades at **14.4x FY28E EV/EBITDA** against its 18x target, so upside needs both re-rating and delivery. Emkay notes it trades "in line with" its long-term average forward EV/EBITDA, and names multiple compression as the risk.
  - Keep group legal and governance news (the US DoJ matter, which Motilal once called a "rerating catalyst") apart from operations on the card.
- **Workbook:** P/E 31.4x; EV/EBITDA 19.2x on the last four quarters (d); return +10.9% since 16-Sep against a benchmark of +6.7%.

### Worked example: JSW Infra (held in Infra, 6.93%): paying for capacity not yet built
- **The price is for the jump.** The company guides **FY28 EBITDA of Rs 5,000 cr against Rs 2,604 cr in FY26**: capacity goes from 186 to 300 MTPA. PL values it at 20x Sep-28E EBITDA and Motilal Oswal at 19x FY28E. On today's numbers it trades at 29.4x EV/EBITDA (d, with the company's 30-Sep net cash) and 57.5x P/E, and needs 25% EPS growth for ten years (d).
- **The risk is who fills the capacity.** Third-party (non-JSW group) cargo slipped from 46% to 45% of volume, and utilisation fell to 63.2%. A captive port grows with its parent's steel and power plants; the multiple assumes it becomes a market port.
- **Balance sheet:** net cash of Rs 1,693 cr at 30-Sep-26 (deck p20), so the expansion is funded. The DB's same-date figure is net debt Rs 4,406 cr at 31-Mar-26: both are right; the Rs 7,503 cr capital raise in Q1 FY27 sits between them. This is why a later dated company figure beats the FY-end DB figure.
- **Trap:** logistics margin guidance rose from 24% to 28%, partly from an accounting change for rake haulage. The Rs 400 cr logistics EBITDA target did not change.

### Traps for type 3
- Consolidated volume growth hides weak domestic growth when acquisitions are new (Adani Ports: +15% total, +3.8% domestic).
- A full port cannot grow; utilisation above 90% means the next berth sets growth.
- Captive cargo is not market share.
- Acquisitions change leverage (Evos: 1.8x to about 2.76x).
- Group governance news is a separate risk.

### When new data arrives, check
1. The latest monthly cargo, not just the quarter.
2. Domestic market share and container share.
3. Utilisation and new capacity on schedule.
4. EBITDA per tonne by segment.
5. Third-party share (JSW Infra).
6. Net debt / EBITDA after any acquisition.

**Workbook numbers (2-Dec-26):**

| | Adani Ports | JSW Infra |
|---|---|---|
| P/E (last 12 months) | 31.4x | 57.5x |
| EV/EBITDA, last 4 quarters (d) | 19.2x | 29.4x |
| Net debt / EBITDA (d) | 2.1x | net cash at 30-Sep-26 (1.6x at 31-Mar-26, before the raise) |
| EPS growth needed for 10 years (d) | 17% | 25% |
| EPS growth, last 3 years | 25% | 24% |
| RoE FY26 | 16.2% | 14.8% |
| Return 16-Sep to 3-Dec | +10.9% | +7.6% |

---

## 7. Type 4: Order-book contractors (L&T, NCC, KEC, RVNL, WABAG, Techno Electric)

> **In one line:** a contractor's order book is a promise of revenue, not of value. Value = order book x the margin it will really earn x how fast cash comes back, all on a modest P/E.

**How the money is made.** A contractor bids for a project, wins it at a price, and spends 2-4 years building it. It earns an EBITDA margin of about 5-10%. It is paid in stages, often late, and the customer keeps back part of each bill (retention) until completion. So **working capital** decides whether profit becomes cash, and a large order book can coexist with a balance sheet that gets worse every quarter.

### The four numbers that matter
1. **Order book / trailing revenue** (years of cover), and **book-to-bill** (inflow / revenue).
2. **Quality of the book:** the share that is slow-moving or stuck, depends on one client or state, or comes from funding-starved schemes (Jal Jeevan Mission).
3. **Margin** against guidance, and what it depends on (claims, commodity clauses, legacy projects).
4. **Cash conversion:** operating cash flow vs EBITDA, net working-capital (NWC) days, receivables, unbilled revenue and retention.

### Our six side by side

| | L&T | NCC | KEC | RVNL | WABAG | Techno Electric |
|---|---|---|---|---|---|---|
| Order book / trailing revenue | 2.8x group (3.8x core contracting) | 3.5x | 1.7x | 4.4x | about 4.6-4.7x | Power Grid alone 37% of book |
| Stuck / slow-moving | "around 1%" slow-moving; Rs 40,000 cr water book slowed by state finances (news) | removed from book by policy (management) | three substations stuck, one for 1.5+ years; Rs 1,000-1,100 cr JJM "stuck in a tight corner" | only about Rs 40,000 cr of Rs 93,000 cr is work in progress (Q1 call) | Rs 23.3 bn Yanbu order still in the reported book; cancelled a second time (MOSL, 27-Nov) | no Q2 call |
| Q2 EBITDA margin vs guide | core 7.0% vs about 7.8% guide | 8.8% vs 8.5-9% guide | 5.0% (7.1% a year ago); no firm guide | bids 5-6%; nomination/management-fee 8-10% | about 14% | n/a |
| NWC | 1.7% of revenue (record low, helped by advances) | 96 days; unbilled 37% of revenue; retention 13.3% | **155 days** (138 a year ago); target raised to 125 from 110 | n/a | 101 days (company); about 240 days receivables (ICICI) | n/a |
| Cash conversion | H1 CFO ex-lender Rs 180 bn vs EBITDA Rs 120 bn | H1 standalone CFO Rs 138 cr vs EBITDA Rs 860 cr | H1 CFO outflow Rs 4 bn vs EBITDA about Rs 5.6 bn | n/a | H1 CFO Rs 225 cr vs EBITDA Rs 261 cr | FY26 CFO -Rs 590 cr |
| 5-year CFO / EBIT (workbook, d) | 0.89 | 0.58 | **0.13** | 0.66 | 0.50 | **0.01** |
| Street multiple | core 25-30x P/E (SOTP) | 11x FY28E (ICICI Direct); 15x (PL) | 11x Sep-28E (PL); 14x (MOSL) | 30x core ex-other income (PL, Sell) | 20-28x FY28E | 20x Mar-28E core + DC by DCF (Nuvama) |
| P/E (last 12 months) | 32.3x | 11.1x | 18.6x | 43.2x | 27.0x | 21.4x |
| P/B | 5.29x | 1.02x | 1.28x | 4.04x | 4.37x | 2.50x |
| 1-year return | +3% | -25% | **-57%** | -41% | +32% | -26% |

*Sources: evidence files for each ticker (Q2 FY27 decks, calls, broker notes Aug-Dec 2026); workbook columns as of 2-Dec-26. CFO / EBIT uses FY22-26 workbook totals; EBIT, not EBITDA, so ratios near 1 are good for a contractor.*

**What the table teaches:**
- **The market pays for cash conversion, not for order books.** RVNL has the biggest book cover (4.4x) and trades at 43x, but most of its book is not yet work in progress and its 3-year EPS growth is -13%: down 41% in a year. KEC has a record book and fell 57% as working capital went from 138 to 155 days and the revenue guide was cut. L&T, with a record-low NWC, holds a 25-30x core multiple.
- **P/B close to 1x (NCC 1.02x, KEC 1.28x) means the market doubts that the book earns more than its cost of capital.** For a contractor that is a judgement on cash, not on growth.
- **The multiple gap between brokers is usually an earnings gap.** KEC: PL (11x) and MOSL (14x) use similar P/E logic, but their FY28E EPS differ by 38% (Rs 29.8 vs Rs 21.6). The target depends on the margin recovery assumed.

### Worked example: L&T, the reference contractor (held in Infra 7.6%; AI-DC construction_mep)
- **Most of the value is the contractor.** The three Q2 SOTPs put 73-78% of value in the core business (Rs 3,256-3,628 a share). The rest is LTIMindtree, LTTS, L&T Finance and cash.

| Broker | Date | Core contractor | Stakes | Holdco discount | TP |
|---|---|---|---|---|---|
| ICICI Securities | 28-Oct-26 | 30x FY28E P/E (raised from 25x) | at market | none | 4,450 |
| Emkay | 28-Oct-26 | 28x 1H FY29E | P/E or P/B per stake | 20% | 4,450 |
| Motilal Oswal | 30-Nov-26 | 25x Dec-28E | at MOSL targets | 25% | 4,700 |

- **The margin is recognised late.** Early-stage mega jobs book no margin until a threshold; about 60% of the hydrocarbon book reaches it "in Q4 and beyond". Management: "You cannot take the EBITDA margin at that stage and try to extrapolate."
- **The best working capital in years is partly advances.** NWC fell to 1.7% of revenue because customers paid advances on new mega-orders. Management says it "may moderate somewhat"; Emkay models NWC rebuilding (OCF/EBITDA -8.5% in FY27E).
- **Profit grew faster than operations.** Q2 PAT +33% vs EBITDA +1%, helped by other income of Rs 23.1 bn (+67%, including a one-time gain).
- **Concentration:** the Middle East is 40% of the book.

### Worked example: KEC, how a contractor de-rates
- Q2 revenue -10% YoY; FY27 revenue guide cut to 8-10% from 12-15%; EBITDA margin 5.0% (trough, says management).
- NWC 155 days; net debt about Rs 78-80 bn including supplier credit (acceptances), "all-time high". Why: Rs 6 bn of collections spilled over, Rs 1.5 bn of strategic inventory, slow water/metro collections. Saudi contracts carry 20% retention.
- Motilal Oswal: "The current stock price has already corrected by 39% since Apr'26, while our earnings are cut by 47%/40% for FY27/28." **The price fell less than the earnings.** On that basis the stock got more expensive, not cheaper.
- Post-quarter cash of about Rs 600 cr includes Rs 200 cr from Afghanistan stuck for over 5 years: management itself calls it "more like non-operating". It will flatter H2 cash flow.

### Worked example: NCC, a guide that looks cut but is not
- H1 revenue +21% against an FY27 guide of 8-10%, kept. An analyst noted that implies "6%-9.5% kind of a de-growth for the second half". ICICI Direct cut its multiple from 12x to 11x on the "underwhelming guidance".
- Cash: unbilled revenue Rs 7,175 cr (37% of revenue) and retention money Rs 2,547 cr (13.3% of revenue, up from about 8.5% 1.5 years ago). Consolidated net debt rose from Rs 2,711 cr to Rs 3,887 cr in a year. Revenue is growing faster than the cash.
- The company's framing: cumulative CFO FY22-26 of Rs 5,169 cr against PAT of Rs 3,026 cr, with cash "weighted to the second half". Test that claim each Q4.

### Worked example: RVNL, nomination vs competitive orders
- H1 inflow: 55% nomination, 45% competitive bids, with a 7-10% bid win rate. **Margins:** competitive bids 5-6%; management-fee (nomination) work 8-10%; project consultancy about 7%.
- As RVNL shifts to competitive bids, the margin falls. The order book grows but each rupee of it is worth less.
- PL (Sell, 17-Nov-26): SOTP with 30x core earnings **excluding other income**, TP Rs 153 (CMP about Rs 190). Strip other income before applying a P/E to a cash-rich PSU.

### Worked example: WABAG, an order that disappears
- Book Rs 20,207 cr: EPC 68%, O&M 32%. The O&M part is annuity-like and deserves a higher multiple.
- The Rs 23.3 bn Yanbu desalination order (about 11-12% of the book, d) was in the reported book on 6-Nov. Motilal Oswal reported on 27-Nov that the Saudi Water Authority cancelled it for the second time. **A reported order book can include orders that no longer exist.** Check news between the results date and the rebalance.
- Receivables: 101 NWC days by the company's measure, but about 240 days of receivables (ICICI) or 452 days including contract assets (MOSL, FY26). Ask which measure, every time.

### Worked example: Techno Electric, a contractor that is also building a DC platform
- Nuvama (1-Jun-26, Q4 FY26): 20x Mar-28E core EPC earnings plus the data-centre business on DCF (Rs 237 a share), TP Rs 1,400. A contractor's P/E and a DC developer's DCF live in one stock: mark and value them separately (AI-DC guide).
- Power Grid is 37% of the order book. FY26 CFO was -Rs 590 cr. The FY27 standalone revenue guide was cut to Rs 40 bn.
- Source conflict: Chennai DC capacity is 36 MW in Nuvama vs 24 MW in the deck.

### Traps for type 4
- Order book includes cancelled, stuck or not-yet-started work.
- NWC flattered by advances.
- Margin recognition thresholds.
- Other income inside PAT.
- Post-quarter "non-operating" collections.
- Standalone vs consolidated (mining and smart-meter SPVs at NCC; finance arm at L&T).
- Net debt including acceptances vs company net debt.

### When new data arrives, check
1. Inflow vs the FY guide, and book-to-bill.
2. Any deletion or cancellation (news since results).
3. Margin vs guide, and what is legacy.
4. NWC days, unbilled revenue and retention vs last quarter.
5. CFO vs EBITDA for H1/H2.
6. Net debt trend.

**If NWC rises two quarters running while margin is flat, expect a de-rating whatever the order book says.**

---

## 8. Type 5: Equipment makers in a long upcycle (CG Power, Siemens, Siemens Energy India, GE Vernova T&D, Schneider, TD Power, Cummins)

> **In one line:** these companies are valued on how long the cycle lasts. The P/E tells you the duration the market assumes; margin history tells you whether today's margin is earned or borrowed from a shortage.

**How the money is made.** They make transformers, switchgear, HVDC systems, motors, generators and gensets against orders. When grid and industrial capex rises faster than supply (2023-26), lead times stretch, prices rise and fixed costs are spread over more volume. Margins and growth then rise together, which is why multiples get so high. The risk is the same as in metals, in slow motion: new capacity arrives, lead times shorten, and prices stop rising.

### Margin history: earned or borrowed?

| Company | Margin path | What drove it (company or broker words) | Is it peaking? |
|---|---|---|---|
| GE Vernova T&D | -1.9% (FY22) to 26.8% (FY26); 25-29% for the last six quarters | Mix, operating leverage, transformer pass-through clauses | Pricing under "slight pressure" (MD, Q2 call). Nuvama: valuation already prices "peak margins". PL models 24.1% by FY29; MOSL keeps 26-27%. |
| CG Power | Group 12-15% for 18 quarters, but Power Systems 17.6% (Q3 FY25) to **25.1%** (Q2 FY27) | "strong price realization and better operating leverage" (call) | MOSL models Power Systems fading to 22% by FY29. |
| Siemens Energy India | 16.7% (FY25) to 20.2% (FY26) underlying | volume, operating leverage and export mix; not price (management) | An analyst said transformer prices have "plateaued", with possible overcapacity by FY31-32. |
| TD Power | 11.3% (FY21) to 20.6%; gross margin flat at 33-36% | operating leverage | MD: "Pricing is not going to go up drastically"; calls about 19% sustainable. |
| Cummins India | 11.4% (FY20) to 21.4% (FY26); gross margin flat; Q2 fell to 15.3% | input costs on orders already priced | MOSL models 17.1% / 19.7% / 20.4% FY27-29. |
| Siemens (Digital Industries) | rose to "mid-teen levels", then 1.3%, 2.6%, 5.6%, 6.2% over the last four quarters | post-covid pre-ordering and pricing, then normalisation (YES) | Already went through one peak and fall. |
| Schneider Electric Infra | operating margin fell from 13-17% to 5-8% in three quarters, while orders hit a record (+51%) | only "20%-25%" of project orders carry price-variation clauses | The only broker note (Jun-26) assumed a 14.8% margin; H1 FY27 was 7.4%. |

**What it teaches:**
- **Separate gross margin from EBITDA margin.** When gross margin is flat and EBITDA margin rises (TD Power, Cummins), the gain is operating leverage. It holds as long as volume holds. When gross margin rises (GE Vernova T&D's 40.4% to 45.3%), part of the gain is price, and price is what competitors take away first.
- **Siemens Digital Industries shows how a peak ends:** pre-ordering lifts margins, supply chains normalise, and margins halve. It already happened in one segment of a held stock.
- **Schneider shows the reverse risk:** record orders at fixed prices, while input costs rise. Orders do not equal profit if 75-80% of the book has no price-variation clause.

### Visibility differs a lot within the type

| Company | Order book / trailing revenue | Note |
|---|---|---|
| GE Vernova T&D | about 3.0x | 78% private customers; DC "less than 2%" of the book; HVDC (lower margin) revenue only from FY28/29 |
| Siemens | about 2.5x (d) | concentrated: one locomotive order was about Rs 255 bn |
| Siemens Energy India | about 2x (d) | transmission 2.4 years, generation 1.4 years (d) |
| CG Power | about 1.7x (d) | Power Systems about 3 years (d); inflow lumpy: +1% YoY in Q1, +78% in Q2 |
| Schneider | about 0.9x (d) | the shortest in the group |
| TD Power | about 0.9x (d) | about 90% export inflow; visibility from customer forecasts |
| Cummins | none disclosed | "two to three months" visibility; DCs are "between 30% and 40%" of power-generation sales |

A 60x P/E on 3 years of backlog (GE Vernova T&D) is a different bet from a 52x P/E on 2-3 months of visibility (Cummins), even if the reverse P/E is similar.

### How the street values them
All brokers use **P/E two years forward**, at 43-65x:
- GE Vernova T&D: PL 65x Sep-28E, MOSL 58x Dec-28E averaged with a DCF, Nuvama 60x FY28E (Hold).
- CG Power: about 55-60x. MOSL's SOTP has Power Systems at 58x "at slight discount to MNC players", Industrial 55x, and the semiconductor plant by DCF at Rs 67 a share.
- Siemens: 45-60x Sep-28E or 1H FY29E. EPS estimates are close, so the multiple explains most of the gap between targets. YES rates it Reduce: "richly valued ... inferior returns and margins".
- Siemens Energy India: PL only, 55x Mar-28E, moved to 53x Sep-28E.
- Cummins: MOSL 45x Dec-28E; PL 43x Sep-28E, against PL's own band average since 2015 of **33.5x**. The targets assume a premium of about 10 turns over history.
- TD Power: Anand Rathi's DCF (WACC 11%), with about 85% of the value in the terminal value (d). The broker itself calls the valuation "demanding".

**Reading:** the brokers' 55-65x on FY28 earnings is the same claim as the reverse P/E (section 3.2): high growth lasting 10+ years. The P/E itself is not the debate; **the margin in the FY28 EPS** is (GE Vernova T&D: PL's 24% vs MOSL's 26-27%).

### Sub-sector valuation map (workbook, 2-Dec-26)
| Sub-sector (universe median) | P/E | 2-year forward P/E | P/B | RoE FY26 | 3-year EPS growth |
|---|---|---|---|---|---|
| Infra heavy_electrical (15 names) | 66.6x | 43.2x | 17.8x | 25.7% | 35% |
| AI-DC electrical_infra (9 names) | 90.4x | 57.0x | 19.6x | 24.7% | 45% |
| Infra capital_goods (5 names) | 48.7x | 30.9x | 5.6x | 17.0% | 21% |

### Traps for type 5
- **Demergers break comparisons.** Siemens' FY26 was 18 months long, so its FY27 YoY figures are distorted.
- **Fiscal years differ.** Siemens Energy India runs October to September, so its "Q4 FY26" is our Q2 FY27.
- **Share splits.** TD Power split 1:2 (ex 24-Aug-26); Anand Rathi's TP of Rs 1,751 is pre-split, about Rs 875 after.
- **Other income and group cash pools.** GE Vernova T&D's cash includes lending to LM Wind Power under a group cash pool.
- **Related-party export orders lapse.** GE Vernova T&D let Rs 31 bn of approvals lapse; those orders were never in the backlog.

### When new data arrives, check
1. Order inflow YoY and book-to-bill.
2. Gross margin vs EBITDA margin (price vs leverage).
3. Management's words on pricing and lead times.
4. New capacity in the industry (own and competitors').
5. Export share and US/EU trade actions.
6. The margin assumed in the street's FY28 EPS vs the latest quarter.

**One soft quarter of inflow is noise for a 3-year backlog and a signal for a 3-month one.**

---

## 9. Type 6: Converters of a commodity input (UltraTech, Polycab, KEI, APAR)

> **In one line:** like a steel maker, these earn a spread on a commodity, so value = volume growth x a normal spread. For cables, strip the copper price out of revenue before you call it growth.

These businesses buy a commodity (limestone, pet coke and coal for cement; copper and aluminium for cables) and sell a product whose price follows it with a lag. The Metal guide's tools apply directly: spread per unit, volume, cycle position. The difference from steel is that cement is regional and consolidating, and cable makers are converters with brands, so both can hold a spread better than a steel maker.

### Cement (UltraTech): value the spread per tonne, compare years, not quarters

**How the money is made.** Sell tonnes at a regional price; pay for fuel, power, freight and raw material. EBITDA per tonne is the spread.

| UltraTech, consolidated | Q2 FY27 | A year ago | Source |
|---|---|---|---|
| Volume | 38.2 MnT | 33.9 MnT (+12.9%; company says +13.8% vs industry ~10%) | deck p2 |
| Capacity / utilisation | 210.1 MTPA / 71% | 66% | deck p2 |
| Grey cement realisation | Rs 5,176/t | Rs 5,076/t (+2%) | deck p20 |
| Fuel cost | Rs 1,030/t | Rs 901/t (+14%) | deck p24 |
| Power cost | Rs 337/t | Rs 382/t (-12%) | deck p25 |
| Freight | Rs 1,136/t | flat | deck p23 |
| **Operating EBITDA per tonne** | **Rs 974** | Rs 909 (+7%) | PL p2 |
| Net debt / EBITDA | 1.26x | 0.94x at Mar-26 | PL p4 |

**EBITDA per tonne over nine quarters (PL, Exhibit 9):** Q2 FY25 640, Q3 856, Q4 1,126, Q1 FY26 1,197, Q2 909, Q3 1,007, Q4 1,253, Q1 FY27 1,214, **Q2 974**. The company targets **Rs 1,400 by Mar-28**.

**What it teaches:**
- **Q2 is always the weakest quarter** (monsoon): 640, 909, 974 in the last three Q2s against 1,126-1,253 in Q4. Compare a quarter with the same quarter last year, never with the one before.
- **Volume growth with a flat spread is the healthy kind.** UltraTech grew faster than the industry and lifted EBITDA per tonne YoY. The Infra config nudge asks exactly this: "Is volume share gained by price cuts (EBITDA/t falls) or by new capacity (EBITDA/t holds)?"
- **The street's call is a re-rating plus a spread recovery.** PL and Axis both use **18x FY28E EV/EBITDA** while the stock trades at about 14x on their FY28 numbers. The Rs 1,400 target relies on "price increases to offset cost pressures" (Axis): a cement maker cannot set price alone.
- **EV per tonne:** Axis gives USD 207 / 168 / 158 / 141 across its forecast years (section 3.8). It falls as 30 MTPA of planned additions arrive (210 to 243 MTPA by FY28E).
- **Acquisitions blur growth:** the deck restates last year to include India Cements; PL's like-for-like domestic growth is +10.7%. India Cements earns only Rs 511 a tonne against a target of about Rs 1,000 by Q4 FY28. That is the integration upside, and the risk.
- **Why the sector P/B is low:** median RoE in the cement universe is only 8.1% (14 names). UltraTech's RoCE is 12.6%. Cement is valued on EV/EBITDA and EV per tonne because returns on the heavy asset base are modest. The P/E (42.8x for UltraTech) reflects consolidation and pricing power, not high returns.

### Cables and wires (Polycab, KEI, APAR): strip out copper first

**How the money is made.** Buy copper and aluminium, add insulation and processing, sell cable at a price that passes most of the metal cost through. Two consequences:
- **Revenue growth overstates volume growth when copper rises.** Polycab's wires and cables revenue grew **47%**, but management gives volume growth only as "mid-to-high single digit". Motilal Oswal: sector-wide H1 growth was "largely led by a rally in copper and aluminum prices".
- **Margins and working capital look unusually good on rising prices** (inventory gains, customers paying faster), then revert.

| | Polycab | KEI | APAR |
|---|---|---|---|
| What it is | Wires and cables, plus consumer electricals (FMEG) | Cables (EHV, institutional, retail wires); exports | Conductors, specialty oils, cables; large US exports |
| Q2 growth and volume | W&C revenue +47%; volume "mid-to-high single digit" | Revenue +38.5%; no volume figure; 18-20% volume growth "if copper prices stay stable" | Conductor volume -9.2% while EBITDA per tonne rose to Rs 48,241 from Rs 39,363 |
| Margin vs normal | W&C margin 14.2% vs a long-term band of 11-13% | W&C margin 11.3% vs 12.0% expected: stock fell 10-11.5% on results | Oils EBITDA per kl Rs 23,262 vs Rs 6,517: "not a run rate" (management) |
| Working capital | 11 days vs a normal 45-50 | net cash Rs 413 cr ex-acceptances; brokers quote net debt Rs 3.1-3.2 bn including them | US revenue -21.5% (transcript) |
| Street method | P/E: Motilal 40x FY28E; Centrum 35x 1H FY29E. Motilal notes a de-rating from about 40-42x to about 30x | P/E: Motilal 40x FY28E, TP cut to 5,180 | **SOTP on Sep-28E P/E** (PL): conductors 43x, cables 43x, specialty oils 18x; TP 16,674; cables alone Rs 8,914 |
| DC link | n/a | DCs named as a demand area, no order value; export book Rs 991 cr, about half US | about Rs 1,000 cr of DC orders in cables (Google US, Amazon India) |

**What it teaches:**
- **The spread is the earning number, and it is above normal now.** Polycab's margin is above its own band and its working capital is a fifth of normal. Both should revert, which the street's FY28 estimates already assume in places: PL's APAR FY28E EPS (Rs 385.5) is **below** its FY27E (Rs 415.9) because it models margins normalising.
- **A miss of 0.7 points of margin moved KEI 10%.** At 34x P/E a converter is priced for its margin to stay where it is. That is the same fragility as the upcycle equipment makers, from a lower base.
- **APAR shows why one P/E per company can mislead.** PL gives oils 18x and cables 43x, so the value shifts as the mix moves toward cables.
- **The Infra cables peer group fell about 14-15% between 16-Sep and 3-Dec**, while Polycab, KEI and APAR fell 8-17% (returns file, peer return excluding the stock). Much of the cable moves were the sub-sector, not the stock.

### Traps for type 6
- Revenue growth that is mostly metal price.
- Margins and working capital flattered by rising prices.
- Seasonality in cement (Q2 low, Q4 high).
- Acquisitions inside YoY growth.
- Net debt including acceptances (supplier credit).
- Tariff refunds and forex inside EBITDA (APAR: 11.4% company, 10.4% PL reported, 9.8% excluding a Rs 42.75 cr US tariff refund).

### When new data arrives, check
1. Volume growth (not value) vs the industry.
2. Spread per unit (EBITDA per tonne, per km or per kl) vs the same quarter last year.
3. Margin vs the company's own long-run band.
4. Working-capital days vs normal.
5. Capacity additions vs plan, and utilisation.
6. LME copper and aluminium, and fuel prices, over the quarter.

**Workbook numbers (2-Dec-26):**

| | UltraTech | Polycab | KEI | APAR |
|---|---|---|---|---|
| P/E (last 12 months) | 42.8x | 36.2x | 34.2x | 42.6x |
| EV/EBITDA, last 4 quarters (d) | 21.6x | 24.4x | 23.6x | 24.2x |
| P/B / RoE FY26 | 4.92x / 11.1% | 9.53x / 24.5% | 5.41x / 14.8% | 10.87x / 19.7% |
| EPS growth needed for 10 years (d) | 21% | 19% | 18% | 21% |
| EPS growth, last 3 years | 17% | 28% | 22% | 15% |
| 5-year CFO / EBIT (d) | 1.19 | 0.78 | 0.54 | 0.47 |
| Return 16-Sep to 3-Dec | +13.4% | -8.3% | -16.7% | -8.2% |

| Sub-sector (universe median) | P/E | P/B | RoE FY26 | 3-year EPS growth |
|---|---|---|---|---|
| Cement (14 names) | 32.8x | 1.91x | **8.1%** | 13% |
| Cables & wires (7 names) | 34.2x | 7.89x | 19.7% | 22% |

**A first reading:** cement and cables trade at similar P/Es, but cement earns an 8% median RoE on a heavy asset base, while cables earn about 20% on a light one. The cement P/E is paying for capacity consolidation and pricing power, the cables P/E for volume growth. They need different evidence.

---

## 10. Type 7: Policy-protected manufacturers (Suzlon, Waaree Energies)

> **In one line:** when a policy (ALMM lists, import duties, US production incentives) keeps competitors out, margins rise. Value these on the margin that will hold **after** the protection, not on today's.

**How the money is made.** Indian wind turbine and solar module makers sell into a market shielded from Chinese supply by the Approved List of Models and Manufacturers (ALMM), duties, and, for exports, the US Inflation Reduction Act (IRA) incentives. Demand is set by government tenders and C&I captive buyers. When the protected market fills with new domestic capacity, prices fall towards the cost of the marginal producer, as in any commodity.

### The evidence that protection is fading
**Suzlon:**
- Q2 EBITDA margin fell to **14.8%** from **18.6%** a year ago; the wind turbine contribution margin fell to 21.2% from 26.9%.
- Management reset FY27 guidance to about 15% ±1% and calls 16.5-17% "normalised". It says only partial cost pass-through is possible in competitive bids, **even under ALMM**.

**Waaree Energies:**
- EBITDA margin over five quarters (company deck): 23.2%, 25.5%, 18.6%, 18.2%, 17.8%. Annual margins ranged from 12% to 22% over FY23-26.
- Management: India cell capacity goes from about 40 GW to about 60 GW in two quarters, "implying some industry price correction". Utility spreads are only 1-1.25 c/Wp.
- **Export margin is a policy:** about 7 c/Wp of Waaree's 8-9 c/Wp US EBITDA is the IRA incentive. If the incentive goes, most of the US margin goes with it.

### The market already prices normalisation
| | Suzlon | Waaree Energies |
|---|---|---|
| P/E (last 12 months) | 22.3x | 18.9x |
| Last-12-month EPS / 5-year average EPS (d) | 1.89x | **2.62x** |
| P/E on 5-year average EPS (d) | 43.5x | 46.0x |
| RoE FY26 | 40.6% | 31.0% |
| 1-year return | -32% | -23% |
| Street method | P/E on FY28: MOSL 30x FY28E; Centrum 30x Sep-28E; ICICI 32x FY28E | PL: 10x EV/EBITDA Sep-28E (implied P/E 18-19x); Anand Rathi: 11x core module business, cut from 12x to match Premier Energies |

**What it teaches:**
- **This is the Metal guide's Hindalco and Nalco pattern.** The P/E is low because earnings are at a peak the market does not believe will last. A low P/E on 2-3x normal earnings is a warning, not a bargain.
- **The street's targets still need margin recovery.** All three Suzlon targets need EBITDA margin back at about 17-18% by FY28 (14.8% in Q2), and both post-results targets were cut. Test any target against management's own "normalised" figure.
- **Base effects:** Suzlon's Q2 FY26 PAT of Rs 12,794 mn included a deferred tax credit, so PAT looks down 69% YoY while EBITDA is flat.
- **Source conflicts:** Waaree's Q1 FY27 margin is 18.2% on the company's basis but 14.4% at PL, which treats a Rs 3,493 mn tariff refund as exceptional. Always state which.

### When new data arrives, check
1. EBITDA margin vs management's "normalised" level.
2. Industry capacity additions (cells, modules, turbines).
3. Policy changes: ALMM lists, duties, US tariffs and IRA rules.
4. Order book (GW) and execution (MW delivered) vs guide.
5. Realisation per watt, if disclosed.

---

## 11. Type 8: Compute and systems integration (Netweb, Black Box, E2E Networks)

> **In one line:** orders are lumpy and few customers decide a year, so judge growth on two or three years, not one quarter, and for GPU clouds check that depreciation matches the real life of the hardware.

### Netweb: one order can make a year
- Revenue growth went from +21% YoY to +336% YoY within four quarters. The top-5 customers rose to **76.5%** of revenue from 50.3% in FY24. The company has stopped splitting strategic and organic orders.
- ICICI Securities values it at **66x one-year forward P/E**, taken from Dixon's lifetime average plus 0.5 standard deviation. Yet ICICI models FY28E revenue up only **1.4%** after FY27E +108%, once the Rs 21.8 bn IndiaAI strategic order is billed. The multiple is a growth-stock multiple on a year with no growth.
- **Pass-through:** management will not discuss gross margin quarter to quarter ("a game of different deal mix") and guides only on EBITDA of about 14%. The cash conversion cycle is 94 days, with inventory at 117 days.
- **Workbook:** P/E 68.7x; EPS is 3.8x its five-year average; 5-year CFO / EBIT 0.33 (d). It fails the model's liquidity hard check (88.1% of days traded vs a 90% cut-off, per the AI-DC config).

### Black Box: a margin turnaround, not a growth story
- Revenue was flat at Rs 5,370-6,322 cr over FY22-26, while EBITDA margin rose from 4.8% to 9.0%. FY19-20 had losses and negative net worth.
- Cash: CFO Rs 115 cr on EBITDA Rs 335 cr in H1 FY27. Contract assets doubled while receivables fell. Exceptional losses recur every year (Rs 22-66 cr).
- It is mostly services, not hardware pass-through: materials are about 2-3% of large DC order value, and hyperscale gross margin is 20-25%.
- **No broker covers it** in our sources. The DB's same-date figure (net debt Rs 70 cr at 31-Mar-26) agrees with the deck, which shows borrowings above cash; the net cash of Rs 1,166 cr quoted earlier came from the retired derived field.

### E2E Networks: depreciation is the valuation
- **The trap:** the accounting policy depreciates "Computer Equipment 6 Years", straight line (FY26 annual report p.145). Management says each hardware generation can "sustain a 6-8 year useful life" (annual report p.24). Global practice for AI GPUs is often shorter, because new generations make old ones uneconomic (general practice; verify before relying on it).
- **Why it matters:** FY26 depreciation of Rs 1,693 mn was larger than EBITDA of Rs 1,263 mn, so PAT was a loss of Rs 156 mn. In Q2 depreciation was Rs 740 mn, 43% of EBITDA. If the true economic life is 4 years instead of 6, depreciation rises by half (d, straight line) and the loss deepens.
- **The 76.6% EBITDA margin means little.** A GPU cloud's real margin is after depreciation. Value it on EBITDA minus a realistic depreciation charge, or on return on GPU capital.
- **Funding:** borrowings rose to Rs 4,504 mn from Rs 1,032 mn in six months. The "Rs 1,000 cr contract" is a binding term sheet with usage-dependent revenue, not fixed backlog. L&T owns 18.45%.
- **GPU count conflict:** the deck says "~5,100 live" and "nearly 3,000 Hopper + 1,024 Blackwell". The 3,900 figure from the Q4 FY26 call covered all capacity types.

### When new data arrives, check
1. Revenue and margin on a trailing 4-quarter or H1 basis, not one quarter.
2. Top-customer share.
3. Inventory and receivable days.
4. Order book and what is strategic or one-off.
5. For GPU clouds: GPUs live, utilisation, revenue per GPU, depreciation life, debt.

---

## 12. Holding companies and sum of the parts

> **In one line:** when a company holds businesses of different types, value each part with its own yardstick, apply a holding-company discount to stakes the parent does not fully control, and check which part the price really depends on.

| Company | Parts and how they are valued | Holdco discount | Lesson |
|---|---|---|---|
| L&T | core contractor 25-30x P/E; LTIMindtree, LTTS, L&T Finance at market or broker target; Hyderabad Metro at 1x book | 0-25% | 73-78% of value is the core; brokers differ mostly on the core multiple and the discount |
| NTPC | regulated equity 1.8-2.3x book; capital work in progress and cash at 1x; NTPC Green at market | 25-30% on NTPC Green | PL: NTPC Green adds Rs 48 per NTPC share |
| IRB | Private InvIT stake (DCF) about 47%; arbitration awards about 24%; EPC 15x FY28E | n/a | Most value is outside the P&L |
| Techno Electric | EPC 20x core earnings; DC platform DCF Rs 237 a share (Nuvama, Jun-26) | n/a | The DC part needs its own evidence (AI-DC guide) |
| Bharti Airtel | India business at 12.2x FY28E EV/EBITDA (PL, Aug-26); India wireless 10x FY28E EBITDA, "Enterprise" 7x (Axis, Aug-26); holdings after a 25% discount (PL) | 25% on holdings (PL) | **No broker gives the Nxtra DC arm its own line.** The price is a mobile-ARPU price (ARPU Rs 271 vs 264). |
| Anant Raj | Motilal Oswal (11-Aug-26) SOTP Rs 710: housing DCF at 12.4% plus a 25% premium (40% of value), commercial at an 8.0% cap rate (10%), **DC & cloud DCF Rs 341 a share (48%)** | n/a | About half the value is a DC arm that is about 17% of revenue (Rs 115 cr of Rs 662 cr in Q2) |

**A check that applies to every SOTP: take out the parts at their market value and see what the market is paying for the rest.** For NTPC, PL's Rs 48 a share for NTPC Green is about 14% of the Rs 335 share price (d). The other 86% is the regulated utility, which therefore trades at a lower multiple than the headline P/E suggests. The same idea is the main tool of the AI-DC guide: how much of the price is the DC story?

---

## 13. Using this guide when new data arrives (protocol for agents)

> **In one line:** classify, find the numbers that decide value for that type, compare them with the hypothesis on the card, then say what the price assumes and whether the new data moves it.

For every stock, each quarter:
1. **Classify.** Look up the business type (section 1). If the company has several, list the parts and roughly their share of value (section 12).
2. **Read the hypothesis on last quarter's card.** These are the "what must be true" drivers, tied to sub-sector KPIs.
3. **Pull the deciding numbers for the type** (the "When new data arrives, check" list in each section). Use the latest quarter, a trailing four quarters or H1 for lumpy businesses, and the company's own guidance.
4. **Test each driver.** Confirmed, weakened or broken, with the number and source. Use the type's typical failure modes:

| Type | The usual way the thesis breaks | Early signal |
|---|---|---|
| 1 Regulated | capitalisation slips; regulator cuts RoE; rates rise | capitalisation below guide run-rate; G-sec up |
| 2 Contracted | awarded capacity not signed; counterparty stops paying; curtailment | unsigned PPAs; rising receivables; tenancy exits |
| 3 Volume | volume share lost; group or legal event | monthly volumes below guide; rival capacity |
| 4 Contractor | cash does not follow profit; orders stall or vanish | NWC days up two quarters; guide cut; cancellations in news |
| 5 Upcycle equipment | margins peak as capacity arrives; inflow slows | pricing comments turn; gross margin down while EBITDA flat; inflow below revenue |
| 6 Converter | spread squeezed; volume bought with price cuts | EBITDA per tonne down while volume up; cable volume growth well below value growth |
| 7 Policy-protected | protection fades; capacity glut | margin below "normalised"; new capacity; policy change |
| 8 Compute | the big order ends; depreciation catches up | revenue concentration; inventory up; borrowing up |

5. **State what the price assumes** in one line, using the tool for the type: reverse-P/E growth (types 3-6 and 8), implied growth from P/B (type 1), the terminal share or signed vs awarded (type 2), or the theme share of value (AI-DC guide).
6. **Say whether the new data moves that assumption.** "Inflow +78% YoY; the reverse P/E needs 31% EPS growth for 10 years; one strong quarter does not change that" is a useful sentence. "Stock looks expensive" is not.
7. **Separate the stock from its sub-sector** before calling anything stock-specific: the return-attribution columns in the pack.

**Hard rules (same as every tracker):**
- Every number carries a source and a date.
- Valuation is context, never a mark.
- Never suggest weights.
- Flag source conflicts; do not pick one silently.

---

## 14. Traps in our own data (Dec-26)

| Field or source | The trap | What to do |
|---|---|---|
| `net_debt_latest_cr_derived` (our derivation in `lib/rebal/workbook.py`, not a vendor field) | Built from `AE+Stdebt+Ltdebt_fi0`, a current-liabilities item (always below `total_current_liabilities_fi0`; probably accrued expenses + short-term debt + current part of long-term debt). It misses long-term borrowings. POWERGRID Rs 10,793 cr vs total debt Rs 1,48,071 cr; NTPC Rs 28,236 cr vs Rs 2,71,005 cr; IRB, GMR Airports and NHPC flip from net debt to "net cash". Checked against DB `rebal_data_bank` 4-Dec-26. | Net debt = `total_debt_outstanding_2026` (date in `total_debt_outstanding_date_2026`, 31-Mar-26) less the cash field (`cash_and_st_investments_fi0/fi-1/fi-2`) whose date matches it. The DB has no total debt after 31-Mar-26; for a Sep-26 figure use the company's half-year balance sheet. Not meaningful for banks and NBFCs. |
| Workbook `pe_median` | The median P/E of the stock's **GICS industry group** (25 groups, one value each; checked against `rebal_data_bank.gics_industry_group_name` on 4-Dec-26). Not the stock's own history. `pe_median_dist` = `pe` / `pe_median` − 1. The packs labelled it "5y median" until 9-Dec-26 (fixed: they now say "GICS industry-group median, not own history"). Example: CG Power 93.5x vs 26.0x is against all of Capital Goods (defence, building products, machinery, EPC). | Use it only as "vs industry group". For own history use price over 5-year average EPS (DB `rebal_data_bank` `eps_2022..2026`; section 3.1). Do not use DB `stock_funda_data_qtr` / `_ann`: very old tables. |
| Workbook `operating_profit` | After depreciation (EBIT-like). | Use screener quarterly operating profit for EBITDA. |
| Workbook fy1/fy2 EPS growth fields | Basis unclear (FY2 often far above FY1, e.g. Schneider 12.8% vs 101.9%). | Use `eps_smart_estimate_2027/2028` directly. |
| L&T consolidated debt and EBITDA | Include L&T Finance (Rs 1,233 bn borrowings). | Value the parts. |
| Indus Towers | Ind AS 116: reported EBITDA Rs 45.9 bn vs pre-Ind AS Rs 35.1 bn; net debt with leases Rs 175 bn vs net cash Rs 34 bn without. | State the basis. |
| IndiGrid and other InvITs | No workbook row. Revenue includes service-concession accounting. | Trust IR documents; use NDCF and DPU. |
| Siemens / Siemens Energy India | 18-month FY26 (demerger); Siemens Energy India's year runs Oct-Sep. | Compare like periods. |
| TD Power | 1:2 split ex 24-Aug-26; older targets are pre-split. | Halve pre-split targets. |
| Black Box | The retired derived field showed net cash; the same-date DB figure (net debt Rs 70 cr) agrees with the deck. | Use the same-date figure or the deck. |
| NTPC | Three PATs (reported, adjusted, net of regulatory deferral). | Name the one you use. |
| Pack dates | Some call dates in packs differ from transcript headers (L&T, NTPC, CG Power). | Use the transcript header. |
| finlens broker search | Failed with an API-key error (401) on 9-Dec-26; agents read raw S3 broker files instead. | A broker report not in S3 may be missing from our view. |

---

## 15. Quarterly checklist

**For every stock:**
- [ ] Business type and, if several parts, the share of value in each
- [ ] Last-12-month EPS vs 5-year average; margin vs own 5-year history and vs "normalised"
- [ ] The type's deciding numbers (sections 4-11) against guide and trend
- [ ] Visibility: book or contracted base / revenue, and its quality
- [ ] Cash: CFO vs EBITDA, NWC days, net debt on one stated basis and date
- [ ] What the price assumes (reverse P/E, implied growth from P/B, terminal share, or theme share)
- [ ] Broker methods: multiple x metric x year, and the earnings or margin behind it
- [ ] Quality of profit: other income, one-offs, regulatory deferrals, accounting changes, demergers, splits
- [ ] News since the results date (cancellations, orders, policy)
- [ ] Return since last rebalance vs benchmark and sub-sector peers
- [ ] Eligibility flags: ASM/GSM, pledge, liquidity, PTT, MF-SDP, with fail comments

---

## 16. Glossary

| Term | Plain meaning |
|---|---|
| **Regulated equity** | The equity a regulator recognises in assets that are in service; the base on which the allowed RoE is earned |
| **Capitalisation** | Assets moving from construction into service (and into the tariff) |
| **CWIP** | Capital work in progress: money spent on assets not yet in service |
| **RTM / TBCB** | Regulated tariff mechanism (cost-plus) / tariff-based competitive bidding (fixed tariff won in an auction) |
| **PAF / PLF / CUF** | Plant availability factor / plant load factor / capacity utilisation factor (how much a plant was available or ran) |
| **PPA / PSA** | Power purchase agreement / power sale agreement (signed offtake contract) |
| **Merchant power** | Power sold on the exchange at spot prices, not under contract |
| **Tenancy ratio** | Average telecom tenants per tower |
| **InvIT, DPU, NDCF, NAV** | Infrastructure investment trust; distribution per unit; net distributable cash flow; net asset value |
| **AERA / CERC** | Airport Economic Regulatory Authority / Central Electricity Regulatory Commission |
| **HAM / BOT / TOT** | Hybrid annuity model / build-operate-transfer / toll-operate-transfer road contracts |
| **Order book, book-to-bill** | Contracted work not yet done; order inflow / revenue in the period |
| **NWC days** | Net working capital in days of revenue: cash tied up in the business |
| **Unbilled revenue, retention** | Work done but not yet invoiced; part of each bill held back by the customer until completion |
| **Nomination order** | Work given to a PSU without a competitive bid |
| **Reverse P/E** | Working backwards from a P/E to the growth and duration it assumes |
| **Justified P/B** | (RoE - g) / (r - g): the P/B that a steady return and growth deserve |
| **Terminal value** | The part of a DCF valued after the forecast years |
| **Holdco discount** | A cut applied to stakes in listed subsidiaries when valuing the parent |
| **ALMM** | Approved List of Models and Manufacturers: the government list that limits which solar modules and cells can be used in many Indian projects |
| **IRA** | US Inflation Reduction Act: production incentives that make US manufacturing profitable |
| **Pass-through** | Costs billed on to the customer at little or no margin (hardware in systems integration, energy at towers) |
| **Ind AS 116** | The lease accounting standard: moves lease rent out of EBITDA and into depreciation and interest |

---

### Sources and dates

| Data | Source | As of |
|---|---|---|
| Prices, market cap, EPS history, estimates, book equity, debt, cash, CFO | Model workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, frozen as `cycles/2026Q4/data/workbook/stock_master.csv` | price date 2026-12-02; balance sheet fi0 30-Sep-26; annual to FY26 |
| Quarterly EBITDA (held stocks) | screener.in consolidated, frozen in `cycles/2026Q4/stocks/<T>/quarterly.csv` | pulled 2026-12-09 |
| Valuation table, sub-sector medians, reverse P/E | `learn/2026Q4/data/valuation_examples_2026-12-09_v2.csv`, `subsector_medians_2026-12-09_v2.csv` (v1 files kept); script `learn/2026Q4/scripts/valuation_examples.py` | 2026-12-09 |
| KPIs, guidance, broker methods, quotes | `learn/2026Q4/evidence/<TICKER>.md` (Q2 FY27 decks and calls; broker notes from S3 `aiBrokerReport_output`; finlens), each number with page and date | Aug-Dec 2026 |
| Returns since last rebalance | `infra_tracker/rebalance_2026Q4/data/returns_SCTR_0005.csv`, `ai_dc_theme/rebalance_2026Q4/data/returns_SCNM_0027.csv` | 16/17-Sep-26 to 3-Dec-26 |

**Not from our sources (general valuation practice):**
- how reverse P/E, justified P/B, DCF, SOTP and holdco discounts work;
- the 12% cost of equity and 20x ending P/E in section 3.2 (our assumptions);
- the comment on GPU economic lives in section 11.

Treat these as method and check any range before relying on it.
