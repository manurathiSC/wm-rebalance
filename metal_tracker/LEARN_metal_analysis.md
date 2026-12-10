# How to analyse and value Indian metal stocks

A practical guide built on the 12 stocks in the Metal Tracker (SCTR_0008), using real numbers from the cockpit DB, the Q2 FY27 company documents and the broker reports we hold, as of 4 Dec 2026.

**How to read this:** each section starts with the idea in one line, then explains it, then shows it on a real stock. Section 9 is a one-page checklist for every quarter. Numbers marked **(d)** are my arithmetic on sourced numbers; everything else has a source in the table at the end. Where I describe general valuation practice (as opposed to our data) I say so.

---

## 1. The big idea: metals are price-takers, and the sub-sectors are different businesses

> **In one line:** a metal company cannot set its price, so its profit is a small gap between a price it does not control and a cost it only partly controls, and you value the gap, not the revenue.

Steel, aluminium, iron ore and manganese are sold at prices set by global or national markets. A producer's job is to be low on the **cost curve** (so it still earns when prices fall) and to run its plants full. That makes profit swing far more than sales do.

The 12 holdings are five different kinds of business, and each is valued a little differently:

| Sub-sector | Holdings | What it really is | What drives value | Main yardstick |
|---|---|---|---|---|
| **Integrated / flat steel** | JSW Steel, Tata Steel, Jindal Steel, SAIL | Mine ore and coal, make steel in blast furnaces, sell at market prices | Spread (price minus coal and ore cost) x volume, and how much new capacity is coming | EV/EBITDA on mid-cycle EBITDA; sum-of-the-parts; EV per tonne vs replacement cost |
| **Multi-metal, mostly long steel** | Shyam Metalics | Pellets, sponge iron, ferro-alloys, carbon and stainless steel, aluminium foil, captive power | Volume growth, mix and capex returns | EV/EBITDA and P/E, with ROCE |
| **Stainless** | Jindal Stainless | Converts nickel and ferrochrome into stainless steel, priced per tonne of product | Value-added mix, EBITDA per tonne, nickel pass-through, Chinese imports | EV/EBITDA, P/E |
| **Pipes and tubes** | APL Apollo, Welspun Corp | APL: buys steel coil and converts it into branded structural tubes (a spread business). Welspun: large-diameter line pipe made to order for oil, gas and water projects | APL: volume growth and EBITDA per tonne. Welspun: order book and project execution | APL: P/E and EV/EBITDA with ROCE. Welspun: sum-of-the-parts and order-book cover |
| **Aluminium** | Hindalco, National Aluminium (Nalco) | Bauxite to alumina to aluminium. Hindalco also has copper and Novelis (rolled aluminium in the US, Europe and Asia) | LME aluminium price, alumina price, power and coal cost, cost-curve position | EV/EBITDA, sum-of-the-parts for Hindalco, P/B |
| **Mining** | NMDC (iron ore), MOIL (manganese) | Dig and sell ore; the government takes a royalty on every tonne | Volume sold, realisation per tonne, royalty regime, reserve life | EV/EBITDA, dividend yield, P/B |

**The first question for any metal stock:** which of these is it, and how much of its profit comes from the price rather than from what the company does? The rest of this guide follows from that.

---

## 2. Why P/E misleads in a cycle

> **In one line:** a low P/E on peak earnings is a warning, not a bargain, and a high P/E on trough earnings can be cheap.

P/E is price divided by one year's earnings per share (EPS). In a cyclical business that one year may be unusually good or unusually bad. The cockpit DB gives us each company's EPS for five years, so we can see where "now" sits.

| EPS (Rs) | FY22 | FY23 | FY24 | FY25 | FY26 | Last 12 months | FY27E | FY28E |
|---|---|---|---|---|---|---|---|---|
| JSW Steel | 88.0 | 15.1 | 34.8 | 16.1 | 29.8 | **65.7** | 72.7 | 78.7 |
| Tata Steel | 33.3 | 7.2 | 0.0 | 3.1 | 9.7 | **12.1** | 14.2 | 16.3 |
| Jindal Steel | 84.2 | 40.5 | 58.6 | 35.6 | 40.0 | **36.7** | 55.2 | 84.3 |
| SAIL | 30.3 | 4.7 | 8.7 | 6.3 | 9.6 | **14.9** | 19.1 | 17.5 |
| Shyam Metalics | 68.9 | 33.6 | 39.7 | 32.6 | 38.3 | **49.1** | 67.5 | 81.0 |
| Jindal Stainless | 37.8 | 25.7 | 32.0 | 30.5 | 39.2 | **40.4** | 40.8 | 49.2 |
| APL Apollo | 22.3 | 23.2 | 26.3 | 26.7 | 43.5 | **47.0** | 53.4 | 64.1 |
| Welspun Corp | 17.0 | 5.3 | 40.6 | 49.1 | 61.1 | **69.0** | 86.1 | 111.7 |
| Hindalco | 64.3 | 46.1 | 47.2 | 75.6 | 81.7 | **125.8** | 122.0 | 108.3 |
| Nalco | 17.1 | 8.3 | 9.2 | 28.9 | 31.6 | **39.0** | 38.4 | 37.7 |
| NMDC | 10.7 | 5.4 | 6.6 | 7.4 | 8.5 | **8.5** | 9.3 | 9.6 |
| MOIL | 16.0 | 12.3 | 14.4 | 18.8 | 13.2 | **14.5** | 18.4 | 23.7 |

*Source: cockpit DB `rebal_data_bank`, `rebal_date` 2026-12-04 (`eps_2022`..`eps_2026`, `eps_actvalue_ltm`, `eps_smart_estimate_2027/2028`). Share splits and bonuses may not be adjusted in every year, and Shyam's early years pre-date its 2023 listing: read the shape, not the decimals.*

Now compare today's earnings with each company's own five-year average, and see what that does to P/E (price 4-Dec-26):

| | Price (Rs) | P/E on last-12-month EPS | Last-12-month EPS vs its 5-year average (d) | P/E on the 5-year average EPS (d) | P/E on FY28E EPS |
|---|---|---|---|---|---|
| Hindalco | 914 | **7.3x** | **2.0x** | **14.5x** | 8.4x |
| Nalco | 300 | **7.7x** | **2.05x** | **15.8x** | 7.9x |
| Welspun Corp | 2,337 | 33.9x | **2.0x** | 67.5x | 20.9x |
| JSW Steel | 1,312 | 20.0x | **1.8x** | 35.7x | 16.7x |
| APL Apollo | 1,595 | 33.9x | 1.7x | 56.2x | 24.9x |
| SAIL | 159 | 10.7x | 1.25x | 13.3x | 9.1x |
| JSL | 709 | 17.5x | 1.2x | 21.5x | 14.4x |
| Shyam Metalics | 1,340 | 27.3x | 1.15x | 31.4x | 16.5x |
| Tata Steel | 162 | 13.3x | 1.1x | 15.2x | 9.9x |
| NMDC | 67 | 7.9x | 1.1x | 8.7x | 7.0x |
| MOIL | 228 | 15.7x | 1.0x | 15.3x | 9.7x |
| Jindal Steel | 1,101 | 30.0x | **0.7x** | 21.3x | 13.1x |

**What this table teaches:**
- **Hindalco and Nalco look like the cheapest stocks in the basket (P/E about 7.5x), but they are earning about twice their five-year average.** On average earnings they are at 14.5x and 15.8x. Analysts expect their EPS to be flat to lower from here (Hindalco FY28E Rs 108 vs Rs 126 now), while steel EPS is expected to rise. Aluminium is being valued near the top of its cycle and the market is not paying a high multiple for it.
- **Jindal Steel is the opposite:** last-12-month EPS is 30% below its five-year average (the Angul plant is ramping, and FY22 was a boom year), so its 30x trailing P/E overstates the price. Analysts expect EPS to more than double by FY28 (Rs 84).
- **Welspun's** trailing EPS includes a one-off Rs 548 cr gain from selling part of its EPIC stake in H1 FY27 (about Rs 21 a share (d)); without it the trailing P/E is nearer 48x (d).
- **A P/E tells you almost nothing without the cycle position next to it.** That is the first reason metal analysts use EV/EBITDA on a "mid-cycle" figure.

---

## 3. Operating leverage: why a small price move is a big profit move

> **In one line:** costs per tonne do not fall when the price falls, so a 10% price change can move EBITDA by half or more.

Take this quarter's numbers (Q2 FY27) and ask: if the selling price were 10% higher and cost per tonne did not change, how much more would the company earn per tonne?

| | Revenue per tonne (Rs) (d) | EBITDA per tonne (Rs) | 10% price move, as % of EBITDA per tonne (d) |
|---|---|---|---|
| JSW Steel | 73,038 | 13,326 | **55%** |
| Tata Steel (consolidated) | 82,621 | 13,462 | **61%** |
| Jindal Steel | 70,185 | 10,529 | **67%** |
| SAIL | 61,088 | 8,771 | **70%** |

*Sources: evidence files: JSW DECK p.33, p.25; Tata PRES p.20; Jindal DECK p.19-20; SAIL DECK p.20. EBITDA per tonne for JSW and SAIL is my derivation (company does not state it).*

This is an upper bound: coking coal and ore prices usually move with steel prices, which cushions some of it. But the direction is the point: **a steel maker's earnings are a leveraged bet on the spread.** It is also why the same company can look cheap and expensive within a year.

**Aluminium works the same way, and we can size it.** A 10% rise in LME aluminium (about $323 a tonne on this quarter's average of $3,227) is worth roughly:
- **Hindalco India upstream:** 345 kt a quarter x $323 = about $111m, or about Rs 1,036 cr a quarter at Rs 93 to the dollar (d), against upstream EBITDA of Rs 7,009 cr, so about **15%** of EBITDA (before hedging; 29% of H2 volume is hedged at $3,000).
- **Nalco:** 121 kt x $323 = about $39m, about Rs 363 cr a quarter (d), against EBITDA of Rs 2,411 cr (ex other income, d), so about **15%**. Nalco does no hedging; its metal price resets to LME every three days.

**Mining has a built-in shock absorber: royalty.** NMDC paid Rs 2,830 cr of royalty and levies on Rs 6,638 cr of revenue in Q2, 42.6% of revenue. If royalty rises in step with price, a 10% price rise adds about Rs 664 cr of revenue but Rs 283 cr of extra royalty, leaving about Rs 381 cr, or about **20%** of EBITDA (d, assumes royalty moves one-for-one with price). So iron ore earnings swing less than steel's for the same price change.

**Pipes are different again.** APL Apollo buys steel coil and sells tubes; when coil prices move, it passes them on. What it earns is a conversion margin (Rs 5,999 a tonne), so the steel price is not the lever. The levers are volume, product mix and inventory gains or losses when prices move.

### Where is the cycle now?

| Price | Q2 FY27 | Q1 FY27 | Q2 FY26 (or other base) | Source |
|---|---|---|---|---|
| Coking coal, Australia premium low-vol ($/t) | 269 | 261 | 200 (+34% YoY) | Jindal Steel deck p.10 |
| Iron ore fines, Odisha (Rs/t) | 5,042 | 5,354 | 5,335 (-6% YoY) | Jindal Steel deck p.10 |
| HRC, Mumbai (Rs/t) | 59,669 | 58,627 | 49,525 (+20% YoY) | Jindal Steel deck p.10 |
| LME aluminium ($/t) | 3,227 | 3,576 | FY26 average 2,772; Oct-26 3,061; Q3 to date 3,071 | Hindalco deck p.17; Nalco deck p.8 |
| Alumina ($/t) | 379 (Nalco, realised) | n/d | index ~350 now, ~400 expected next year | Systematix; Hindalco call p.10-11 |
| LME nickel ($/t) | 16,573 | 18,131 | 15,015 | JSL deck p.16 |
| Ferrochrome (Rs/t) | 120,215 | 119,677 | 106,265 | JSL deck p.16 |
| SAIL net sales realisation (Rs/t) | 55,500 average | n/d | October: long 58,700, flat 61,700 | SAIL call p.8 |
| NMDC average realisation (Rs/t) | 5,488 | 5,548 | FY22 high 7,443 | NMDC deck p.5, p.8 |

**Reading it:** steel selling prices are up about 20% on a year ago but coking coal is up about 34%, so the **spread is being squeezed from the cost side** (JSW and Jindal Steel both guide coal up another $20-25 a tonne in Q3). Aluminium prices are well above last year's average but have been falling since Q1. Iron ore is down on a year ago and NMDC's realisation is still about 26% below its FY22 high (d). This is why a stock can show record profit and still fall.

---

## 4. The toolkit: six yardsticks, and when each one works

> **In one line:** no single multiple works for every metal stock; pick the one that fits what the company actually earns.

**1. EV/EBITDA (the workhorse).** Enterprise value (market cap plus net debt) divided by EBITDA. It ignores how much debt a company uses and how fast it depreciates, so you can compare a debt-heavy steel maker with a debt-free miner. Use it on **mid-cycle or forward EBITDA**, not on one peak quarter. This is what almost every broker in our files uses (section 6).

**2. EV per tonne vs replacement cost.** What the market pays per tonne of annual output, compared with what it would cost to build a tonne of new capacity. If the market pays much less than it costs to build, new entrants have no incentive to add capacity and the stock has a floor. If it pays far more, the market is already pricing growth. Our data has one real replacement-cost point: Tata Steel's **NINL expansion, 4.8 mtpa for Rs 33,873 cr, about Rs 70,600 a tonne or about $760 a tonne at Rs 93 (d)** (Sep-26 rationale text; brownfield, so below a greenfield plant).

**3. P/B against ROE.** Price over book value. It matters for asset-heavy companies and is useful at the trough when earnings are tiny. A stock deserves a higher P/B only if its through-the-cycle return on equity (ROE) is higher. P/B alone says nothing.

**4. P/E on normalised earnings.** Use average or mid-cycle EPS, not the last twelve months (section 2).

**5. Free cash flow and dividend yield.** Cash after capex. Matters most for miners (NMDC and MOIL pay dividends) and for companies in the middle of a big capex programme (JSW, Tata, SAIL), where profit and cash diverge.

**6. Sum-of-the-parts (SOTP).** Value each business separately with its own multiple and add them up. Needed whenever one company holds businesses with different economics: Tata Steel (India, Netherlands, UK), Hindalco (India aluminium and copper, Novelis), Welspun (US line pipe, India, associates).

### How to get EV right (the traps in our own data)

EV = market cap + net debt, and "net debt" is where mistakes hide:

| Company | The trap |
|---|---|
| **Tata Steel** | Company net debt Rs 91,423 cr (consolidated, Sep-26), including leases; one broker's SOTP deducts Rs 706,000 mn (about Rs 70,600 cr), a different date and basis. Always check which net debt a target price uses. |
| **Hindalco** | One consolidated number (Rs 80,435 cr) mixes India (net cash about Rs 9,000 cr) with Novelis (about 4.7x leverage, according to Nuvama). Value them separately. |
| **NMDC** | Net cash looks large (Rs 8,158 cr, d) but Rs 4,264 cr of receivables from RINL and NMDC Steel were discounted with recourse and are booked as borrowings. The real exposure is the Rs 10,000 cr-plus of receivables from two state-linked steel makers. |
| **SAIL** | The company does not give net debt; only gross borrowings (Rs 20,583 cr). Using gross debt overstates EV. |
| **Nalco** | Cash is quoted as a "fund base" (about Rs 12,000 cr); borrowings are not stated. Net cash is roughly 22% of market cap (d), a big part of the value. |
| **Jindal Stainless** | Net debt of Rs 3,121 cr covers only bank and FI loans, and sits above the company's own Rs 2,500-2,800 cr guidance (unexplained). |
| **Welspun** | Net cash Rs 3,887 cr is real, but H1 operating cash flow leaned on a Rs 2,708 cr rise in other current liabilities (nature not stated). |

### Our twelve on the yardsticks

Prices and market caps: 4 Dec 2026. **EV/EBITDA uses H1 FY27 EBITDA x 2 (a run-rate, not a normalised figure) and Sep-26 net debt.** P/B uses FY26 (Mar-26) book equity, which includes minorities, so it understates P/B for groups with large minorities.

| | Market cap (Rs cr) | EV (Rs cr) | EV/EBITDA, run-rate (d) | P/E, last 12 months | P/E, FY28E | P/B (FY26 book, d) | EPS / book value per share (d) | EV per tonne sold, annualised (d) |
|---|---|---|---|---|---|---|---|---|
| JSW Steel | 318,324 | 362,806 | 9.4x | 20.0x | 16.7x | 3.2x | 16% | $1,423 |
| Tata Steel | 202,108 | 293,531 | 7.3x | 13.3x | 9.9x | 2.0x | 15% | $1,039 |
| Jindal Steel | 111,773 | 126,559 | 12.2x | 30.0x | 13.1x | 2.2x | 7% | $1,476 |
| SAIL | 65,758 | 86,341* | 4.8x* | 10.7x | 9.1x | 1.1x | 10% | $498* |
| Shyam Metalics | 37,426 | 37,618 | 11.8x | 27.3x | 16.5x | 3.3x | 12% | n/a (multi-metal) |
| Jindal Stainless | 58,470 | 61,591 | 11.1x | 17.5x | 14.4x | 2.9x | 17% | $2,660 (not comparable: stainless) |
| APL Apollo | 44,084 | 42,456 | 21.5x | 33.9x | 24.9x | 8.3x | 25% | $1,336 |
| Welspun Corp | 61,575 | 57,688 | 20.3x | 33.9x | 20.9x | 6.7x | 20% | n/a |
| Hindalco | 202,931 | 283,366 | 4.9x | 7.3x | 8.4x | 1.5x | 20% | n/a |
| Nalco | 55,273 | 43,273 | 4.2x | 7.7x | 7.9x | 2.6x | 33% | n/a |
| NMDC | 59,081 | 50,923 | 5.8x | 7.9x | 7.0x | 1.7x | 22% | n/a |
| MOIL | 4,611 | 3,833 | 7.8x | 15.7x | 9.7x | 1.7x | 11% | n/a |

*\* SAIL uses gross borrowings (net debt not disclosed), so EV and EV/EBITDA are overstated. Sources: market cap, EPS, equity: cockpit DB 4-Dec-26; EBITDA and net debt: company Q2 FY27 documents (see `data/valuation_table_2026-12-08.csv` and the evidence files); EBITDA is ex other income where the company gives it (so Welspun, APL, Nalco, NMDC, MOIL, Shyam are like-for-like; JSW, Tata, Jindal Steel, SAIL, JSL, Hindalco are as reported).*

**Reading it by group:**
- **Pipes carry the highest multiples (APL 21.5x EV/EBITDA, Welspun 20.3x) and aluminium and mining the lowest (4-6x).** That gap is not an accident: see the sub-sector sections below.
- **Steel sits between (SAIL 4.8x, Tata 7.3x, JSW 9.4x, Jindal Steel 12.2x).** Jindal Steel is dearest on this run-rate because its plant is still ramping: the market is paying for next year's EBITDA, not this quarter's.
- **EV per tonne:** Tata Steel's $1,039 spreads its EV over all sales, including about 6.7 mt a year of European sales (Q2 Netherlands 1.30 mt plus UK 0.38 mt, x 4, d) that earn little, and is the lowest of the private steel makers; SAIL's $498 belongs to a state-owned company with low returns (EPS/book 10%), and uses gross debt.

---

## 5. How each sub-sector is valued

### 5.1 Integrated and flat steel (JSW, Tata, Jindal Steel, SAIL)

> **In one line:** value steel on mid-cycle EBITDA per tonne x volume x a multiple, then check it against what it costs to build the capacity.

**The method (what our brokers actually do):**
1. Forecast EBITDA a year or two out (FY28E): volume x EBITDA per tonne.
2. Apply an EV/EBITDA multiple, using a different multiple for each part (SOTP).
3. Subtract net debt, divide by shares: that is the target price.

**What the street uses in our files:**

| Stock | Broker and basis | Multiple | Target price |
|---|---|---|---|
| Tata Steel | MOSL SOTP: India EV Rs 3,307b, Europe Rs 164b, other subsidiaries Rs 30b; net debt Rs 706b deducted | India about 8.5x, Europe about 5.0x EV/EBITDA | Rs 220 (cut to Rs 190 on 24-Nov) |
| Tata Steel | ICICI Securities | 7x FY28E EV/EBITDA | Rs 235 |
| Tata Steel | Axis Direct | one-year forward EV/EBITDA, 7.0x / 6.0x / 6.0x across the parts | Rs 210, later Rs 190, Rs 180 |
| JSW Steel | MOSL, SOTP | trades at 6.9x FY28E EV/EBITDA at its price then | Rs 1,460-1,470 |
| Jindal Steel | MOSL | 8.0x FY28E EV/EBITDA (EBITDA Rs 175b, EV Rs 1,402b, net debt Rs 129b) | Rs 1,270 |
| Jindal Steel | ICICI Securities | 7.0x FY28E | Rs 1,225 |
| Jindal Steel | Systematix, SOTP | 9.0x to Sep-28 | Rs 1,286 |
| SAIL | Axis Direct (Hold) | 6.5x FY28E EV/EBITDA | Rs 172 |

**What one multiple turn is worth (d):**
- **Tata Steel:** India EBITDA implied by MOSL is about Rs 389b (3,307 / 8.5). One turn on India's multiple is Rs 389b, about **Rs 31 a share, 14% of the target price**.
- **Jindal Steel:** MOSL's FY28E EBITDA is Rs 175b. One turn is about **Rs 175 a share, 14% of the target price**. Brokers' multiples range from 7x to 9x on this stock, so the same earnings give targets from Rs 1,225 to Rs 1,286 once their EBITDA estimates differ.
- **Jindal Steel's targets lean on earnings growth, not the multiple:** MOSL's FY28E EBITDA of Rs 175b is **1.7x** the current run-rate of Rs 103b (H1 FY27 x 2, d). If the Angul ramp stalls, the target falls much more than a 1x multiple cut would.

**Replacement-cost check:** at $1,039 a tonne of annual sales, Tata Steel trades well above the $760 a tonne of its NINL expansion (brownfield) and below what a greenfield plant would cost (general market practice puts greenfield integrated steel in India well above $1,000 a tonne; **this is outside our sources, so verify before using**).

**Specific points for each:**
- **JSW Steel:** best balance sheet of the four (net debt/EBITDA 1.28x). The market pays 20x trailing earnings because EPS is expected to keep growing as BF-3 and Dolvi ramp. The risk: EBITDA per tonne fell 11% QoQ and coking coal is guided up about $25 a tonne.
- **Tata Steel:** two businesses. India earns Rs 17,790 EBITDA a tonne; Europe (Netherlands and UK) is near zero to negative. Value them separately: the brokers put Europe at about 5x EBITDA, and Europe's contribution to value is small (about Rs 164b of Rs 3,501b, 5%). The deal with APL Apollo adds a one-off cash outflow (Axis estimates about Rs 26,442 cr gross at the original size).
- **Jindal Steel:** a capacity-ramp story. Debt/EBITDA is back near the 1.5x target; EBITDA per tonne (Rs 10,529) is the lowest of the private steel makers, which is why it needs the ramp to justify 12x.
- **SAIL:** state-owned, return on equity about 10%, P/B 1.1x. The market values it at book because it earns little more than its cost of capital. The upside case is the planned capacity expansion (20 to 35 mtpa), but that is funded by a Rs 1.2 lakh cr capex plan over FY27-31 that will push debt up from FY28.

### 5.2 Multi-metal group (Shyam Metalics)

> **In one line:** value each segment on its own economics, and check that growth capex earns its cost of capital.

Shyam earns different EBITDA per tonne in each business (Q2: pellets and sponge about Rs 3,478, carbon steel Rs 7,446, stainless Rs 10,058, ferro-alloys Rs 20,090, aluminium foil Rs 48,578). The blended figure (Rs 5,313) moves with mix, not just price, so it cannot be compared with a steel-only company. It trades at 11.8x EV/EBITDA and 27x trailing earnings, a premium to the steel names, because:
- volume is growing 20-26% a year and the company guides to keep doing that;
- the balance sheet is almost debt-free (net debt Rs 192 cr), so growth is self-funded;
- the mix is moving toward higher-value products (the company targets more than 75% value-added within about two years).

**Two cautions.** (1) Q2 profit was lifted by a change from written-down-value to straight-line depreciation (Rs 110 cr this quarter vs Rs 265 cr last), which explains Rs 155 cr of the Rs 189 cr rise in pre-tax profit; compare profit at constant depreciation. (2) It has no broker reports in our DB; only one UBS price-target raise (to Rs 1,550) in the news.

### 5.3 Stainless (Jindal Stainless)

> **In one line:** compare stainless on EBITDA per tonne and mix, never on EV per tonne against carbon steel.

Stainless sells at about Rs 194,000 a tonne against Rs 60,000-85,000 for carbon steel, so any "per tonne" comparison with carbon steel is meaningless (EV per tonne $2,660 vs about $1,000-1,500 for steel). Use:
- **EBITDA per tonne (Rs 21,600)**: the main profit measure. The company guides FY27 to Rs 20,000-22,000.
- **Nickel pass-through:** nickel is the main cost and its price moves a lot (from $18,131 to $16,573 a tonne this quarter). Falling nickel creates temporary inventory losses and rising nickel creates gains; management says Q2 cost was higher because nickel bought in Q1 flowed through with a lag. Judge EBITDA per tonne over two quarters, not one.
- **Imports:** Chinese stainless is the main threat (the quality-control order is suspended to 28 Mar 2027 and the anti-dumping decision is pending).

It trades at 11.1x EV/EBITDA and 17.5x trailing P/E, with net debt at 0.55x EBITDA. There is no broker valuation in our files for the quarter.

### 5.4 Pipes and tubes (APL Apollo, Welspun Corp)

> **In one line:** these two are valued like growth industrials, not like steel makers, but for different reasons.

**APL Apollo (structural tubes).** A spread business with a strong brand: it earns about Rs 6,000 a tonne regardless of the steel price, needs almost no working capital (zero days), has net cash, and returns about 40% on capital (annualised H1 ROCE 39.7%). That earns it a high multiple (21.5x run-rate EV/EBITDA, 34x trailing P/E, 8.3x book). **What the street uses:** Axis Direct 20x FY28E EV/EBITDA (TP Rs 2,100 after the deal revision); Centrum 25x September-2028E P/E (TP Rs 1,875).

The high multiple depends on volume growth and unit economics holding, which is exactly what is in question: the company withdrew its company-wide FY27 volume guidance (first-half volume +3.6%).

**What did Tata Steel agree to pay?** Using trailing earnings of Rs 47.0 a share (d):
- Rs 2,100 a share (promoter stake) is **44.7x** trailing earnings.
- Rs 2,301.40 a share (open offer) is **49.0x**.
- The stock today (Rs 1,595) is **33.9x**, or 24.9x FY28E.

So Tata is paying a large premium to where the market trades the stock. The original deal also had APL Apollo buying Tata's tubes and coated business at 24.8x EV/EBITDA, against APL's own 21.5x (d): a higher multiple than APL itself trades on. That is what the market sold on 23-Nov, and why the reported revision (sale terminated) is positive for the stock.

**Welspun Corp (line pipe).** It makes large-diameter pipe to order, so value rests on the **order book** (about Rs 50,000 cr, roughly two and a half years of the Rs 20,000 cr FY27 revenue guide (d)) and on whether it executes at the margins already locked in (management says US order margins are locked in through FY29). It is valued by **SOTP**: Systematix values the US line-pipe business and a PAT-based multiple for the East Pipes business, plus other holdings, with a holding-company discount. Trailing multiples (33.9x P/E; 20.3x EV/EBITDA) look high because the earnings from the order book have not arrived yet: **FY28E EPS (Rs 111.7) is 62% above trailing (d)**. If execution slips, the multiples are too high; if it delivers, they compress quickly.

**Two flags specific to pipes:** (1) both are on or near ASM listings, which can mean restricted trading; (2) Welspun's company EBITDA includes other income, APL's does not, so compare them only on a like-for-like basis (the table in section 4 does).

### 5.5 Aluminium (Hindalco, Nalco)

> **In one line:** aluminium is valued on where the company sits on the cost curve and what LME aluminium is doing, with SOTP where the company owns several businesses.

Aluminium prices are set on the London Metal Exchange (LME). Everyone sells at the same price, so the winners are the producers with the lowest cost: cheap captive power and coal, own bauxite and alumina. Cost, not price, decides who survives a downturn.

**Hindalco** is three businesses: India aluminium and copper, and Novelis. The street values it by **SOTP**. MOSL's SOTP applies **7.0x EV/EBITDA** to India (FY28E aluminium volume 1,377 kt) and values Novelis on FY28E shipments of 3,904 kt at USD 532 a tonne of EBITDA, giving a group target EV of Rs 287,778 cr and a Rs 1,170 target price. ICICI Securities uses 6.5x FY28E. **The stock trades near its own history:** MOSL's charts show EV/EBITDA at about 5.7x against a historical high of 7.3x, and P/B 1.4x against a high of 1.9x (Oct-26). MOSL's conclusion: further upside must come from earnings delivery, not a re-rating.
- Risks: India aluminium cost is guided up another 5% in Q3; net debt (Rs 80,435 cr) has reached its guided peak; Novelis leverage is about 4.7x; Bay Minette (a new US plant) is still to deliver.

**Nalco** is a pure play: alumina (sold to others) plus aluminium. It has roughly Rs 12,000 cr of cash against a Rs 55,273 cr market cap (22%, d) and no debt, which makes the multiple low (4.2x run-rate EV/EBITDA, 7.7x P/E). **What the street uses:** Systematix 6.5x September-2028E EV/EBITDA (TP Rs 385); Axis Direct 6.0x FY28E, cut from 7.0x (TP Rs 355, cut from Rs 420). Nalco is the clearest case of a **stock valued on the LME price**: 10% on LME is about 15% of EBITDA (section 3), and earnings are 2x their five-year average. Its sticking points are cost inflation (operating expenses +16% QoQ) and a refinery expansion (the 5th stream, 1 mtpa) that is 3-5 months from full output.

### 5.6 Mining (NMDC, MOIL)

> **In one line:** miners are valued on what each tonne earns after royalty, how many years of reserves are left, and the dividends they pay.

Unlike steel makers, miners do not process much: they dig ore and sell it. Value rests on:
- **Realisation per tonne after royalty** (the government takes about 43% of NMDC's revenue as royalty and levies);
- **Volume actually sold**, not produced: NMDC produced 19% more than a year ago but sold 2% less, which builds inventory (up 61% since March, d);
- **Reserve life and mine access**, where environmental clearances decide how fast output can grow;
- **Dividend yield and balance-sheet cash**, which anchor the valuation when earnings are flat.

**NMDC** trades at 5.8x run-rate EV/EBITDA, 7.9x trailing P/E and 1.7x book, with EPS only 10% above its five-year average, so it is **not on a cyclical peak** the way aluminium is. **What the street uses:** MOSL 5.5x EV/EBITDA (TP Rs 85); the other two brokers' multiples are not in our excerpts. The discount to aluminium names is not about cheapness: it reflects state ownership, the pending legal claims (Rs 16,189 cr Karnataka contingent liability, plus Chhattisgarh demands), receivable concentration, and no management guidance (no Q2 concall). Value rests on whether sales catch production.

**MOIL** is a small-cap with cash of about Rs 778 cr against a Rs 4,611 cr market cap (17%, d) and no debt. It trades at 7.8x run-rate EV/EBITDA and 15.7x trailing P/E; Systematix uses 8x September-2028E EV/EBITDA (TP Rs 307). Its price depends on **manganese ore price notices** (the company raised grade prices 5% on 1-Oct and cut them 5% on 1-Dec) and on expansion approvals (environmental-clearance capacity of 33.29 lakh tonnes). With no concall and thin disclosure, its multiple should carry a discount for uncertainty.

---

## 6. What the street's methods tell you about each stock

| Stock | How brokers value it | What it means for you |
|---|---|---|
| JSW Steel | SOTP; 6.9x FY28E EV/EBITDA at the time | Growth is in the multiple: if EBITDA per tonne does not recover, it re-rates down |
| Tata Steel | SOTP: India about 8.5x, Europe about 5x; also 7x | Two businesses, one of which is not earning; watch Europe's drag |
| Jindal Steel | 7-9x FY28E EV/EBITDA | Everything depends on FY28E EBITDA being 1.7x today's run-rate |
| SAIL | 6.5x FY28E (Hold) | Valued as a low-return state steel maker; expansion funded by debt |
| Shyam | No report; UBS TP via news only | Valuation rests on growth narrative with no independent check |
| JSL | No report this quarter | Valued on EBITDA per tonne and mix |
| APL Apollo | 20x EV/EBITDA, 25x P/E | Premium multiple is hostage to volume growth |
| Welspun | SOTP with US line-pipe and East Pipes | Order-book execution is the whole case |
| Hindalco | SOTP: India 7.0x plus Novelis; 6.5x | Near historical multiples; upside only from earnings |
| Nalco | 6.0-6.5x FY28E EV/EBITDA | A leveraged bet on LME with lots of cash underneath |
| NMDC | 5.5x EV/EBITDA | Not cyclical-peak; sales conversion is the question |
| MOIL | 8x Sep-28E EV/EBITDA | Small, cash-rich, thin disclosure |

**A broker's target price is only as good as its earnings estimate.** Look at the FY28E EBITDA behind it before the multiple.

---

## 7. How valuation fits into the hold / exit call

> **In one line:** our review marks fundamentals; valuation tells you how much bad news is already in the price.

The marks in `report/metal_decisions_Q2FY27.md` do not include valuation; the manager decides, and valuation is context. A simple way to read the two together:

| Marks | Valuation (vs own history and peers) | Reading |
|---|---|---|
| Good | Cheap | The easy hold (Hindalco and Nalco look like this on trailing numbers, but section 2 shows it is peak earnings, so look again) |
| Good | Expensive | Hold if growth is being delivered (APL Apollo, Welspun: the market is already paying for growth) |
| Weak | Cheap | A value trap until the problem is fixed (check NMDC and SAIL: cheap, but sales or volume guidance is the weak point) |
| Weak | Expensive | The exit candidate: the price assumes the problem goes away |

**Three questions to ask of any cheap metal stock:** (1) Are earnings above or below their own five-year average (section 2)? (2) Is the cheapness a net-cash balance sheet or a cash-hungry capex plan? (3) Are the analysts forecasting EPS up or down from here?

**Open decision for the manager:** do you want the valuation table in section 4 added to each scorecard as a context block (not a mark)? I suggest yes, with the five-year-average P/E beside the trailing one. It would add no mark, so it changes no call.

---

## 8. Common traps (one list to remember)

1. **A low P/E at peak earnings.** Hindalco and Nalco: P/E 7-8x on earnings twice their average.
2. **One quarter's EBITDA times four.** Our run-rate table is a context tool, not a valuation.
3. **EBITDA that includes other income.** Welspun and NMDC both report EBITDA with other income inside; NMDC's growth is +2% with it and -3% without.
4. **One-offs inside profit.** Welspun's EPIC gain, Tata's Rs 349 cr exceptional gain, Hindalco's copper gains, Shyam's depreciation change.
5. **Mixing net-debt dates and definitions.** Tata Steel's Rs 91,423 cr vs a broker's Rs 70,600 cr; Hindalco's group vs India vs Novelis.
6. **Comparing per-tonne figures across metals.** Stainless EBITDA per tonne against carbon steel; Shyam's blended figure against a pure steel maker.
7. **Comparing with different cost bases.** Gross debt for SAIL against net debt for others.
8. **Judging on price alone.** APL Apollo fell 26% on a transaction, not on the commodity; Nalco fell 15% with a P/E of 7.7x.
9. **Ignoring the sector move.** The basket was -3.8% while Nifty Metal fell 7.2%.
10. **Believing a target price without its EBITDA estimate.** Look at what FY28E EBITDA it assumes.
11. **Trusting aggregated DB fields blindly.** EPS history and equity can be unadjusted for splits or include minorities.
12. **Stale inputs.** Check every number is from the latest results quarter (Q2 FY27 for the Dec 2026 rebalance).

---

## 9. One-page quarterly checklist

**For every metal stock:**
- [ ] **Which sub-sector is it?** Which valuation yardstick fits (section 4)?
- [ ] **The cycle position:** last-12-month EPS vs five-year average; this quarter's price and cost drivers (section 3 table)
- [ ] **Spread:** EBITDA per tonne (or margin, or realisation) vs last quarter and last year
- [ ] **Volume against guidance;** sales vs production (inventory build)
- [ ] **Net debt on one date, one definition,** and net debt/EBITDA; contingent liabilities and receivable concentration
- [ ] **EV/EBITDA on run-rate and forward,** P/E on trailing, normalised and forward, P/B with ROE
- [ ] **Broker multiples and the EBITDA behind them;** what one turn of the multiple is worth
- [ ] **Quality of the profit:** other income, one-offs, accounting changes
- [ ] **Capex and cash:** operating cash flow after capex; capex plan vs cash generation
- [ ] **Last quarter's watch items:** delivered or not
- [ ] **Return since the last rebalance vs Nifty Metal,** and the reason for any gap
- [ ] **Eligibility flags:** ASM/GSM, pledge, liquidity, PTT, MF-SDP, with fail comments

**By sub-sector, the one extra check:**
- **Integrated steel:** coking-coal and ore cost per tonne vs the realisation; new capacity vs schedule
- **Stainless:** nickel pass-through over two quarters; import and anti-dumping status
- **Pipes:** APL: EBITDA per tonne and volume growth; Welspun: order book, execution and margin lock
- **Aluminium:** LME, alumina, cost per tonne and power/coal; hedging; Novelis leverage
- **Mining:** sales vs production; realisation after royalty; reserve and clearance pipeline

---

## 10. Glossary

| Term | Plain meaning |
|---|---|
| **EBITDA** | Earnings before interest, tax, depreciation and amortisation: operating profit before the cost of debt and of the plant |
| **EV (enterprise value)** | Market cap plus net debt: what it costs to buy the whole business |
| **EV/EBITDA** | EV divided by EBITDA; the standard cross-company multiple |
| **Mid-cycle EBITDA** | EBITDA you would expect in a normal year, not at a peak or a trough |
| **Run-rate** | A recent period annualised (here, H1 FY27 x 2); it assumes the current spread continues |
| **SOTP** | Sum of the parts: value each business with its own multiple, then add them up |
| **Cost curve** | All producers ranked from cheapest to dearest per tonne; the price tends to settle near the dearest producer needed to meet demand |
| **Spread** | Selling price minus raw-material cost; a steel maker's real margin |
| **Operating leverage** | How much profit swings for a given change in price because costs do not move with it |
| **Replacement cost** | What it would cost to build a tonne of new capacity |
| **EV per tonne** | Enterprise value divided by annual tonnes; compared with replacement cost |
| **ROCE / ROE** | Return on capital employed or on equity: profit relative to money invested |
| **P/B** | Price to book value (market cap over equity) |
| **LME** | London Metal Exchange: sets the benchmark price for aluminium, nickel and copper |
| **HRC** | Hot-rolled coil: the benchmark flat-steel product |
| **NSR** | Net sales realisation: average price per tonne after discounts |
| **Royalty** | The share of ore revenue paid to the government; a large cost for miners |
| **VAP** | Value-added products: higher-margin steel (coated, special grades) |
| **Brownfield / greenfield** | Expansion at an existing site, or a plant built from scratch |
| **Order book** | Contracted but not yet delivered work (Welspun) |
| **ASM / GSM** | Additional / Graded Surveillance Measure: exchange restrictions on trading in a stock |

---

### Sources and dates

| Data | Source | As of |
|---|---|---|
| Prices, market cap, EPS history, estimates, book equity | Cockpit Postgres `rebal_data_bank` and `merged_historical_data_with_rics`; `data/valuation_inputs*_2026-12-04_pulled-2026-12-08.csv` | 2026-12-04 (equity at FY26, 31-Mar-26) |
| EBITDA, net debt, volumes, EBITDA per tonne | Company Q2 FY27 documents, via `rebalance_2026Q4/data/evidence/<TICKER>_evidence_Q2FY27.md` | Q2 FY27 (30-Sep-26) |
| Commodity prices | Jindal Steel, Hindalco, Nalco, JSL, SAIL and NMDC Q2 FY27 decks and calls (pages above) | Q2 FY27 |
| Broker methods, multiples and targets | Broker reports in `rebalance_2026Q4/data/text/<TICKER>.md` (MOSL, ICICI Securities, Axis Direct, Systematix, Centrum, Nuvama) | 21-Sep to 2-Dec-2026 |
| Valuation table | `rebalance_2026Q4/data/valuation_table_2026-12-08.csv`, script `scripts/valuation_table.py` | 2026-12-08 |
| Return since rebalance, marks, calls | `rebalance_2026Q4/report/` (decisions, scorecards, return attribution) | 2026-12-07 |

**Not from our sources (general valuation practice):** how EV/EBITDA, SOTP, replacement cost, P/B-ROE and cost-curve valuation work; the greenfield steel cost comment in section 5.1. Treat those as method, and verify any range before relying on it.
