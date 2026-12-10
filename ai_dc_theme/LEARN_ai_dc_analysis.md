# How to judge AI & Data Center stocks: the theme lens

A practical guide for the AI & Data Center Value Chain Theme (SCNM_0027), built on its 14 holdings and 47-name universe in the Dec-26 rebalance. It uses the model workbook (prices of 2 Dec 2026), Q2 FY27 company decks and calls, and broker notes from Aug-Dec 2026.

**How to read this:**
- This portfolio is a **theme across business types.** A transformer maker, a genset maker, a cooling contractor, a GPU cloud and a realty developer all sit in it.
- First value each stock by its business type with `../learn/LEARN_valuation_by_business_type.md` (the "shared guide"). Then apply the three questions this guide adds:
  1. **How big is the DC business today, on evidence?** Section 3.
  2. **How much of the share price depends on DC?** Section 4.
  3. **What are the DC-specific numbers for its layer?** Section 5.
- Numbers marked **(d)** are our arithmetic. Every other number is sourced in `../learn/2026Q4/evidence/<TICKER>.md` or `../learn/2026Q4/evidence/_DC_EXPOSURE.md`. Both give page and date.
- **Valuation is context, never a mark.** Theme-fit tiers follow `config/sectors/ai_dc.yaml`. Any tier suggested here is a reading of the evidence for the manager to confirm, not a decision.

---

## 1. The big idea: a theme stock carries two prices

> **In one line:** every stock here has a price for its main business and a price for its DC story. The job is to tell them apart, and to check that the DC part of the price matches the DC part of the business.

Most holdings are not data-centre companies:
- GE Vernova T&D sells mostly to Indian utilities. DC is "less than 2%" of its backlog.
- Bharti Airtel's price follows mobile ARPU.
- Cummins sells gensets to all industries. DC is 30-40% of power generation sales, about 12-16% of total sales (d).

So a DC news flow can move a price far more than the DC business moves earnings. The reverse also happens. Anant Raj's DC arm is about 17% of revenue but about half of its broker valuation. When the DC plan slips, the stock falls like a pure play (-24.7% between 17-Sep and 3-Dec).

**Two mistakes to avoid:**
- **Paying a DC premium for a company whose DC share is tiny.** The theme-fit rule exists for this.
- **Ignoring the DC part of a big company where it is real but unpriced.** Nxtra inside Bharti is the example: no broker values it separately.

---

## 2. Size the pie: India data-centre numbers in our sources

> **In one line:** India has about 1.5-1.8 GW of DC capacity and forecasts of 6-10 GW by 2029-30. Each MW needs about Rs 25 cr of building and M&E, and far more if it is filled with GPUs.

| Figure | Value | Source and date |
|---|---|---|
| Operational capacity | about 1.5-1.8 GW. Top-7 markets 1,789 MW (Cushman & Wakefield, H1 2026). Managements say "1.6-1.7 GW" (Polycab) and "~1.5 GW" (Motilal Oswal in a GE Vernova T&D note) | Techno Electric deck p23; Polycab call p12, 15-Oct-26; MOSL 31-Oct-26 |
| Additions | Savills: 258 MW IT added in H1 2026 (+59% YoY), 278 MW absorbed (+31%). C&W top-7: 178 MW added | Techno deck p23 |
| Pipeline | to 2030: 3,860 MW, of which 509 MW under construction (C&W) | Techno deck p23 |
| Forecasts | JLL 6 GW (2029); Savills 6 GW+ (2030); Wood Mackenzie 12 GW (2030); some views as low as about 4 GW | Techno deck p23 |
| Investment pledges | USD 173 bn since 2021 (CBRE); USD 38 bn committed in H1 2026: pledges, not deployed | Techno deck p23 |
| DC MEP orders this year | "perhaps around Rs 10,000 cr to Rs 12,500 cr worth of orders may get finalized" (Blue Star management, India DC segment) | Blue Star call p9, 30-Oct-26 |
| Typical size | "mostly like a 200, 300-megawatt data centers ... mostly operating at about 220 kV" | GE Vernova T&D call p10, 30-Oct-26 |
| Nxtra share | 200-250 MW, about 12% market share | ICICI Direct on Bharti, 9-Nov-26 |

**Cost per MW: the building is cheap, the chips are not.**

| What | Our number | Per MW (d) |
|---|---|---|
| Co-location shell and M&E (Anant Raj, via Motilal Oswal, Q1 FY27) | about INR 260 m per MW | **about Rs 26 cr** |
| Techno Electric, Chennai campus (24 MW), capex to date | Rs 565 cr | **about Rs 23.5 cr** (if the whole 24 MW is built) |
| Anant Raj, Andhra Pradesh: 50 MW IT load | "approx. direct investment of Rs 4,500 Cr" | about Rs 90 cr (scope not stated; may include cloud) |
| Anant Raj cloud layer | about INR 1 bn more per MW, earning about INR 1.5 bn a year per MW (via MOSL) | about Rs 100 cr extra |
| L&T: 10,000 GPUs in a 30 MW site | about USD 750 mn (call p12) | about Rs 6,975 cr at Rs 93/USD, **about Rs 230 cr per MW** (d) |

**What it teaches:**
- **A DC building is a real-estate and electrical project; a GPU cloud is a technology bet.** Compute costs about ten times the building per MW, and it wears out in years, not decades (E2E, section 5.2).
- **The suppliers' market is roughly the building.** A rough cross-check, all (d):
  - Savills' H1 run-rate is about 500 MW a year.
  - At about Rs 25 cr per MW, that is about Rs 12,500 cr a year of building and M&E spend.
  - Blue Star's estimate of Rs 10,000-12,500 cr of MEP orders this year is in the same range.
  - So the MEP, electrical, cooling and cable names share a pie of roughly that size, plus exports.
  - Treat this as an order of magnitude only: the two numbers do not measure exactly the same thing.
- **Gaps:** no source states rent per kW per month or an India-wide capex-per-MW benchmark. Bharti's CFO declined to give capex per MW.

---

## 3. How big is DC in each holding? Evidence and tier

> **In one line:** grade the evidence first (A = a DC number, B = named only, C = inferred, D = nothing). Then put the number on a company basis before reading it against the tier rule.

The tier rule (`config/sectors/ai_dc.yaml`):

| Tier | DC/AI share of revenue or orders |
|---|---|
| pure play | above 50% |
| high | 20-50% |
| medium | 5-20% |
| low | below 5%, or narrative only |

Holdings must be medium or better. A low-tier name can be held only with a dated DC order in the last two quarters.

| Holding | Layer | Grade (Q2 FY27) | Best DC number | Company-level share (d where marked) | What the evidence supports |
|---|---|---|---|---|---|
| Netweb | compute_it | A | AI systems 59.9% of H1 FY27 revenue | about 60% (AI, not all DC) | pure play (AI compute) |
| KRN | cooling | A | DC revenue Rs 116 cr in Q2 (Rs 18 cr a year ago); H1 Rs 180 cr vs Rs 38 cr | about 36% of Q2 revenue | high |
| Black Box | compute_it | A | DC 20% of Q2 revenue (17% in FY26), about 30% expected in FY27; DC bookings above USD 250 m in H1 | 20% | high (at the floor) |
| Anant Raj | dc_platforms | A | DC, infrastructure and allied revenue Rs 115.41 cr of Rs 661.53 cr in Q2; 28 MW live | about 17% of revenue (d), but about 48% of the broker SOTP | high, as the main growth asset |
| Cummins | power_backup | A | DC "between 30% and 40%" of power-generation sales | about 12-16% of total sales (d) | medium |
| Blue Star | cooling | A | about Rs 2,000 cr of the Rs 5,000 cr projects order book is DC; DC revenue about Rs 2,000 cr in FY27, to Rs 4,000 cr in 3 years | about 14% of FY27E revenue (d, against Emkay's Rs 14,226 cr) | medium |
| Siemens | electrical_infra | A | DC "8 to 10%" of Smart Infrastructure order income | a segment share; group share lower (not stated) | low to medium |
| Techno Electric | construction_mep | A | DC 3% of the EPC order book; own platform: Chennai 24 MW, Noida 10 MW, Kolkata 12 MW; "250 MW planned by FY32" | EPC 3%; the platform is separate | medium, on the platform's MW |
| Bharti Airtel | connectivity | A | Nxtra 200-250 MW, plan towards 1 GW; land for 400-500 MW | small against group revenue | low on share; the config says to tier large names on MW |
| GE Vernova T&D | electrical_infra | A | DC "less than 2%" of backlog; a USD 151 m US DC transformer order pending (related party), not booked | below 2% | **low**: the rule needs a dated DC order in the last two quarters, and the US order is pending, not booked |
| CG Power | electrical_infra | B | named, no Q2 number; a Rs 9 bn US hyperscale DC transformer order in Jan-26 (YES Securities) | not stated | needs a number; the Jan-26 order is outside the last two quarters |
| Schneider | electrical_infra | B | DC named, no Q2 number (May-26 work had 12-15% of backlog, not restated) | not stated | needs a number |
| TD Power | electrical_infra | B | "a certain proportion is going to data centers"; sells through OEMs | not stated | needs a number |
| KEI | cables | B | DC named as a demand area, no value | not stated | needs a number |

*Source: `learn/2026Q4/evidence/_DC_EXPOSURE.md` (verbatim quotes, files and pages) and each stock's evidence file. Shares of a segment (Siemens, Cummins) are not shares of the company.*

**What the table teaches:**
- **Five of the 14 holdings have no Q2 DC number that supports a tier at medium or above:** GE Vernova T&D, CG Power, Schneider, TD Power and KEI. Most are electrical names that the Infra Tracker also holds for the T&D cycle. **This is a theme-fit question for the manager,** not a mark. The rule says a tier falling two steps triggers HOLD-REVIEW on fit.
- **Some May-26 grades do not hold up on a re-read.** The May-26 regex grading gave "A" to Siemens, KEI, L&T and Bharti on excerpts that were not about DC numbers. L&T's excerpt was about L&T Finance; Bharti's was about Airtel Africa. Grade from quotes, every quarter.
- **Watch what a share is a share of.** Siemens' "8-10%" is of Smart Infrastructure orders. Cummins' "30-40%" is of power generation. Both look large until you put them on a company basis.

---

## 4. How much of the share price is the DC story?

> **In one line:** value the non-DC business the way you would without the theme, subtract it from the price, and what is left is what the market pays for DC. Then ask whether the DC business can earn that.

**The method (our approach, using general SOTP practice):**
1. Value the non-DC parts with their own yardstick: a broker SOTP, or a peer multiple for a business with no DC exposure.
2. **Implied DC value = market price - value of the non-DC parts.**
3. Compare the implied DC value with:
   - the DC business's size (MW, revenue, orders);
   - what a broker's DCF says the DC part is worth.
4. Read the result. If the market pays a lot more than the DC business can justify, the theme is richly priced. If it pays less, either the market doubts the DC plan or the DC part is unpriced optionality.

### Worked example: Anant Raj (held, 6.41%)
- **Motilal Oswal's SOTP** (11-Aug-26, Q1 FY27; there is no Q2 broker report): Rs 710 a share in total.

| Part | Method | Value | Share of value |
|---|---|---|---|
| Housing | DCF at 12.4%, plus a 25% premium | about Rs 284 (d) | 40% |
| Commercial | 8.0% cap rate, 4% terminal growth | about Rs 71 (d) | 10% |
| **DC and cloud** | DCF | **Rs 341** (INR 123 bn) | **48%** |

- **Price on 2-Dec-26:** Rs 447.
- **Non-DC parts at Motilal's values:** about Rs 369 (d: 710 - 341).
- **Implied DC value: about Rs 78 a share (d)**, about 17% of the price and about **23% of Motilal's DC value**.
- **Sensitivity:**
  - If the market gives housing no 25% premium, housing is about Rs 227, non-DC about Rs 312, and the implied DC value about Rs 135 (d). That is still under 40% of Motilal's DCF.
  - If the market values housing lower still (the Realty Tracker's own question), the implied DC value rises.
- **Reading:**
  - Motilal's Rs 341 assumes the plan: 28 MW live, 63 MW by end-FY27, 357 MW by FY32, about 71% DC EBITDA margin, and a 1-year payback for cloud against about 3 years for co-location.
  - The market pays roughly a quarter of that. The plan's timing has slipped: the 63 MW target moved from Dec-26 (May-26 prior work) to end-FY27.
  - The cost of the 357 MW plan is Rs 10,000 cr in prior work and Rs 25,000 cr in news (25-Sep-26).
  - **The stock fell 24.7% this quarter while its DC peers rose 2.7%.** The market is pricing delay and funding risk, not rejecting DC.
- **What would close the gap:** contracted MW (none disclosed), named tenants, and the 63 MW delivered on the new date.

### Worked example: Bharti Airtel (held, 10%), DC as unpriced optionality
- **No broker values Nxtra separately:**
  - PL: India business at 12.2x FY28E EV/EBITDA; holdings after a 25% discount.
  - Axis: India wireless at 10x; the only place DC can sit is "Enterprise" at 7x.
  - ICICI: SOTP Rs 2,400, parts not shown.
- **The price is a mobile-ARPU price.** ARPU was Rs 271 against Rs 264 the quarter before, partly one extra day. The stock rose 11.6% this quarter while its connectivity peers fell 12.4%: a telecom move, not a DC one.
- **Reading:**
  - The DC case rests on Nxtra growing from 200-250 MW (about 12% share) towards 1 GW, with land for 400-500 MW (Rs 2,900 cr purchase).
  - The CFO would not give capex per MW.
  - As a theme holding, Bharti gives DC exposure the market does not charge for. But the share price will follow ARPU, not Nxtra.
  - Tier it on MW (config note). Expect its return to track telecom.

### Worked example: Blue Star (held, 6%), a broker who does not pay a DC premium
- Emkay (1-Nov-26) values the projects segment (EMP & CAC), which holds all the DC growth, at **45x Sep-28E PAT**. It values room ACs at **60x**, even with room-AC margins at 2.3%.
- DC is about 40% of the projects order book (Rs 2,000 cr of Rs 5,000 cr) and about 14% of FY27E revenue (d).
- Management thinks DC work earns a 10-12% EBIT margin against 7-7.5% for the segment. It has not reported that yet and says it will indicate it in Q4.
- PL (30-Oct-26): "market expectations for margin normalisation and data-centre revenue delivery are already priced in."
- **Reading:** at the segment level, DC is not getting a premium multiple. The upside case is the DC margin being proven (Q4 FY27) and the revenue doubling to Rs 4,000 cr in 3 years.

### The electrical names: is there a DC premium?
- The AI-DC electrical_infra universe (9 names) trades at a median **P/E of 90.4x**, against **66.6x** for the 15 names in Infra's heavy_electrical. The forward P/Es are 57.0x vs 43.2x.
- But the electrical holdings with a Q2 DC number show small shares: GE Vernova T&D below 2% of backlog; Siemens 8-10% of one segment.
- **Reading:** the higher multiples of the AI-DC subset are mostly the T&D cycle and the names' quality (higher RoE), not measured DC revenue.
- A card should not credit the DC theme for a multiple the DC business does not explain. The reverse P/E of these names (26-31% EPS growth for ten years, shared guide section 3.2) has to be earned mainly from grid capex.

---

## 5. Layer by layer

Each layer: what matters, how to value it, a real example, and a hypothesis template. KPIs are in `config/sectors/ai_dc.yaml`.

### 5.1 DC platforms (Anant Raj held; Nxtra inside Bharti, L&T's Vyoma.AI, Techno Digital, Reliance and Adani JVs)
**Business type:** 2 (contracted rent), usually inside a holding company.

**What matters:**
- **MW, in four buckets:** contracted/leased, operational, under construction, planned. Only contracted and operational deserve full value (config nudge: "Announced MW is not contracted MW").
- **Rent or EBITDA per MW.** Not found in our sources this quarter.
- **Capex per MW** (section 2) and how it is funded (equity, JV, debt).
- **Co-location vs cloud.** Cloud earns more per MW (about INR 1.5 bn a year at Anant Raj, via MOSL) but needs about INR 1 bn more capex per MW on top of the about INR 260 m shell, and is exposed to technology change.

**How to value it:**
- A DCF of contracted rent, or EV per MW against build cost.
- Inside a holding company, by SOTP (section 4).

**Dates slip; track them:**
- Anant Raj's 63 MW moved from Dec-26 to end-FY27.
- Techno's 250 MW moved from "by 2030" to "by FY32".
- L&T's capacity is 32 MW in May-26 documents and 30 MW in the Q2 call.

**Hypothesis template:** "[Company]'s DC arm has [x] MW live and [y] MW contracted; the price implies about Rs [z] a share for DC (section 4) against a broker DCF of Rs [w]. The thesis holds if [target MW] is live by [date] with named tenants. It breaks on another slip, funding stress, or no contracted MW disclosed again."

### 5.2 Compute, AI infrastructure and systems integration (Netweb, Black Box held; E2E, LTTS, ESDS)
**Business type:** 8 (shared guide section 11).

**What matters:**
- AI systems revenue on H1 or trailing four quarters.
- Customer concentration: Netweb's top 5 are 76.5% of revenue.
- Order book, with strategic/sovereign orders separated (Netweb no longer splits them).
- Inventory and receivable days: Netweb's cash conversion cycle is 94 days, with 117 days of inventory.
- **For GPU clouds, depreciation life.** E2E depreciates GPUs over 6 years and management claims a 6-8 year life. FY26 depreciation of Rs 1,693 mn exceeded EBITDA of Rs 1,263 mn.

**Real examples:**
- **Netweb (P/E 68.7x).** ICICI Securities uses 66x one-year forward, yet models FY28E revenue +1.4% after FY27E +108%: the IndiaAI order ends.
- **Black Box (P/E 64.2x).** DC is 20% of revenue and rising; services-heavy (materials about 2-3% of large DC orders); CFO only Rs 115 cr on EBITDA Rs 335 cr in H1; no broker coverage.
- **E2E (not held).** A GPU cloud whose 76.6% EBITDA margin disappears after depreciation.

**Hypothesis template:** "[Company]'s AI revenue is [x]% of sales, with the top 5 customers at [y]%. The price (~[z]% EPS growth for ten years) needs the next large order before the current one is billed out. It breaks if trailing revenue falls once [named order] completes, inventory rises, or borrowing funds working capital."

### 5.3 Electrical infrastructure (Siemens, Schneider, GE Vernova T&D, CG Power, TD Power held; ABB, Hitachi Energy, Shilchar)
**Business type:** 5. The same companies are in Infra's heavy_electrical, valued on the T&D cycle (Infra guide section 3.4).

**What matters here:** only the DC exposure and its trend (config nudge).
- DC share of order inflow, or named DC orders with values.
- US DC export orders, which can be large and related-party: GE Vernova T&D's USD 151 m order is pending; CG Power's Rs 9 bn order dates from Jan-26.

**How to value:** as type 5. Do not add a DC premium the DC share cannot explain (section 4).

**Hypothesis template:** "[Company] is held here for [DC share x% / named DC orders]. Theme fit holds if a dated DC order or a DC share of at least 5% appears each half. If neither appears in two quarters, the tier falls; flag HOLD-REVIEW on fit even if the T&D business is fine."

### 5.4 Power supply and backup (Cummins held; Kirloskar Oil Engines, Tata Power, Powerica)
**Business type:** 5.

**What matters:**
- DC share of power generation (30-40% at Cummins, "every quarter it changes").
- Power generation growth excluding DC.
- HHP genset competition: Mirae notes "better availability of powergen nodes from peers".
- CPCB-IV transition effects.

**The trap Macquarie raised on the Cummins call:** at 30% DC, power generation excluding DC grows mid-teens; at 40%, "the situation drastically changes to negative growth in ex-data center". So the DC share decides whether the rest of the business is growing. Management declined to narrow the range.

**Valuation:** P/E 52.7x, needing about 23% EPS growth for ten years (d). Brokers use 43-45x two years forward, about 10 turns above PL's band average since 2015.

**Hypothesis template:** "[Company]'s DC share is [x-y]% of power generation; the price needs ~[z]% growth. It holds if DC orders keep growing and power generation ex-DC grows; it breaks if DC growth is all that keeps power generation flat."

### 5.5 Cooling and thermal management (Blue Star, KRN held; Voltas)
**Business type:** 5. The projects business has contractor traits (type 4).

**What matters:**
- **Isolate the DC part:** the projects and commercial segment, not room ACs. Room-AC seasonality dominates Blue Star's and Voltas' results (config nudge).
- DC orders and revenue, and the DC margin once it is reported.
- Capability: Blue Star says of liquid cooling, "as of now, we don't have the technology".

**Real examples:**
- **Blue Star** (section 4). Its PEIS segment's 23.7% EBIT margin came from a warranty write-back, which is a one-off.
- **KRN:**
  - DC revenue rose to Rs 116 cr from Rs 18 cr a year earlier, about 36% of revenue. This is a spoken figure from the call, not a reported segment.
  - Copper and aluminium are passed through, so margins fall when metal prices rise: EBITDA margin fell to 15.27% from 19.9%.
  - Daikin, about 20% of revenue, gets a fixed absolute margin.
  - FY26 CFO was -Rs 113.8 cr against EBITDA of Rs 112.5 cr.
  - The only broker note (Dolat, 15-May-26) is a DCF equal to 32x FY28E EPS.
  - The stock fell 24.6% this quarter while its cooling peer rose 9.8%.

**Hypothesis template:** "[Company]'s DC business is Rs [x] cr ([y]% of revenue), in the [projects/product] segment, at an estimated [m]% margin. It holds if DC revenue grows to [target] and the segment margin moves toward [m]. It breaks if DC execution slips (projects billing 'sluggish'), or if cash conversion stays negative while revenue grows."

### 5.6 Cables (KEI held; Polycab, APAR, Diamond Power)
**Business type:** 6.

**What matters:** named DC orders with values. Cables go into DCs but are rarely disclosed as DC revenue (config nudge: default tier medium only with named DC orders).
- KEI names DCs as a demand area, with no value.
- Polycab says DC growth in India "is yet to pick up meaningfully" (MOSL, 19-Nov-26).
- APAR (not held here) quantifies about Rs 1,000 cr of DC orders (Google in the US, Amazon in India). It is the clearest DC cable exposure in our sources.

**Valuation:** as type 6. Strip copper out first. This quarter the cable moves were a sub-sector move: KEI -17.8% against peers -8.1% here, and peers -14.1% in Infra.

**Hypothesis template:** "[Company]'s DC exposure is [named orders / share]. Without a DC number it is a cables-cycle holding, and its theme fit depends on a dated DC order each half."

### 5.7 Connectivity (Bharti held; Tata Communications, HFCL, STL, Tejas, RailTel)
**What matters:**
- **For telcos:** DC capacity (Nxtra MW), not group revenue. The price follows ARPU.
- **For equipment makers:** order book and the optical or DC share. Global hyperscaler capex is the read-across.

Bharti is in section 4.

### 5.8 DC construction, MEP and structures (Techno Electric held; L&T, Power Mech, KEC)
**Business type:** 4, plus a DC platform for Techno Electric and L&T.

**What matters:** DC-related orders in the book, which are small so far:
- Techno: DC 3% of the EPC backlog.
- L&T: DC sits inside "Others" with semiconductor design (Rs 0.7 bn in Q2).

**Mark the contractor and the platform separately** (config nudge). Techno Electric:
- Nuvama values EPC at 20x core earnings and the DC platform by DCF at Rs 237 a share (Jun-26).
- The Chennai campus is 24 MW in the deck and 36 MW in Nuvama: a source conflict.
- No Q2 call and no Q2 broker report.

**Hypothesis template:** "[Company]'s DC exposure is [x]% of the book plus [y] MW of its own platform. It holds if DC orders grow as a share of inflow and the platform meets its MW dates. It breaks if the EPC business's cash conversion weakens (Techno FY26 CFO -Rs 590 cr)."

### 5.9 Renewable power for DCs (none held; Waaree, Suzlon, Inox Wind and others)
**Business type:** 7 (or 2 for green-power producers).

The config default tier is **low**: "These are renewable-energy companies first. Unless they name DC customers, they belong in Infra, not here." Our sources name no DC power purchase agreements for these companies this quarter. Their valuation story is margin normalisation (shared guide section 10).

---

## 6. What this quarter taught (17-Sep-26 to 3-Dec-26)

The portfolio returned -3.2% against a benchmark of +6.1%.

| Holding | Return | Layer peers' return (ex stock) | Reading |
|---|---|---|---|
| Black Box | +23.7% | -4.4% | stock-specific: DC share rising, US hyperscaler order |
| Blue Star | +13.3% | -9.1% | stock-specific; the DC order book is quantified |
| Bharti Airtel | +11.6% | -12.4% | telecom (ARPU), not DC |
| GE Vernova T&D | +0.4% | -1.3% | the T&D cycle |
| Siemens | -0.6% | -1.2% | |
| Techno Electric | -0.7% | -4.5% | |
| Netweb | -2.4% | +2.1% | |
| TD Power | -6.1% | -0.5% | |
| Schneider | -6.2% | -0.4% | |
| CG Power | -6.3% | -0.4% | |
| Cummins | -13.4% | -12.5% | the layer moved (power backup) |
| KEI | -17.8% | -8.1% | cables sub-sector plus a margin miss |
| KRN | -24.6% | +9.8% | stock-specific: margin fell on metal pass-through; cash negative |
| Anant Raj | -24.7% | +2.7% | stock-specific: DC plan delays (section 4) |

*Source: `rebalance_2026Q4/data/returns_SCNM_0027.csv`.*

**The lesson:** the two worst holdings (Anant Raj, KRN) fell on **stock-specific** DC issues: execution timing, margin and cash. The best (Black Box, Blue Star) rose where DC was **quantified and growing**. The market is rewarding DC evidence, not DC narrative.

---

## 7. Checklist for an AI & DC card

For each holding and shortlisted candidate:

1. **Business type and main-business valuation** (shared guide). Example: "type 5; P/E 79x; needs 29% EPS growth for ten years from the T&D cycle".
2. **DC evidence grade and number**, quoted with source and page, and put on a company basis (section 3). Check it is about data centres, not direct current or solar "GW DC".
3. **Tier against the rule,** and the change since last quarter. A two-tier fall means HOLD-REVIEW on fit.
4. **How much of the price is DC** (section 4), where a SOTP or peer multiple allows it. Otherwise say the DC share is too small to price separately.
5. **The layer's DC numbers** (section 5): MW contracted and live, DC orders, DC margin, GPU depreciation, DC share of a segment.
6. **Dates against the plan:** what moved since last quarter.
7. **Return split into benchmark, layer and stock,** and whether the stock-specific part is a DC event.
8. **Eligibility flags** with fail comments. Netweb fails the liquidity hard check (88.1% of days traded vs 90%); KRN's intraday liquidity was an override at launch.

---

### Sources and dates

| Data | Source | As of |
|---|---|---|
| Holdings, weights, returns, layer peers | `rebalance_2026Q4/data/returns_SCNM_0027.csv` | 17-Sep-26 to 3-Dec-26 |
| Layers, tiers, evidence grades | `config/sectors/ai_dc.yaml`; `universe.csv` | approved 8/9-Dec-26 |
| DC exposure quotes, India DC market figures, May-26 comparison | `../learn/2026Q4/evidence/_DC_EXPOSURE.md` | Q2 FY27 (calls and decks Oct-Nov 2026) |
| Stock evidence and broker methods | `../learn/2026Q4/evidence/<TICKER>.md` | Aug-Dec 2026 |
| Multiples and medians | `../learn/2026Q4/data/valuation_examples_2026-12-09_v2.csv`, `subsector_medians_2026-12-09_v2.csv` (v2: net debt on one date; v1 kept) (workbook price date 2-Dec-26) | 9-Dec-26 |
| Prior work | `history/PRIOR_WORK_DataCentre.md`, `history/May26_launch/` | May-Sep 2026 |

**Not from our sources (our method):**
- the "implied DC value" subtraction in section 4;
- the market-size cross-check in section 2, which is an order of magnitude only.
