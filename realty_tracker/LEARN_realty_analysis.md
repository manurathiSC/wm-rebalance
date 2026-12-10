# How to analyse and value Indian realty stocks

A practical guide built on the stocks in the Realty Tracker (SCTR_0010), using real numbers from the cockpit DB, the concalls and the market as of 1 Dec 2026.

**How to read this:** each section starts with the idea in one line, then explains it, then shows it on a real stock. Section 9 is a one-page checklist you can use every quarter.

---

## 1. The big idea: realty is two different businesses

> **In one line:** a developer *sells* buildings, a REIT *rents* them out, and you analyse them in completely different ways.

| | Develop-and-sell | Build-and-lease (annuity) |
|---|---|---|
| What it does | Buys land, builds flats, sells them | Owns offices / malls, collects rent every month |
| Examples in our basket | Sobha, Prestige, Godrej Properties, Brigade (mostly) | Embassy, Mindspace, BIRET, KRT, Bagmane (offices); Nexus (malls) |
| Hybrids | DLF (sells homes and owns about two-thirds of DCCDL, a large office/retail rental business), Phoenix (mostly malls, some homes) | |
| Cash flow | Lumpy: depends on launches | Steady: rent contracts |
| What drives value | How much it sells, at what price, how fast it collects | Occupancy, rent per sq ft, rent growth, cost of debt |
| What to value it on | NAV / sales-based measures (section 3) | Yield, NAV, NOI growth (section 5) |
| Behaves like | A cyclical stock | Partly like a bond |

Always ask first: **which of the two is this, and in what mix?** Most mistakes come from using a lease-business yardstick on a seller, or the other way round.

---

## 2. Developers: follow the money, not the profit

> **In one line:** a developer's profit shows up 3–5 years after the sale, so the P&L tells you about the past, while pre-sales and collections tell you about now.

### 2.1 Why the P&L lags

Indian accounting (Ind AS 115) lets a developer book revenue only when the flat is **handed over**, often 3–5 years after the buyer signs. The money moves like this:

```
Land  ->  Launch  ->  PRE-SALES (buyer signs)  ->  COLLECTIONS (instalments as building rises)
                                                         |
                                       3-5 years of construction
                                                         |
                                     HANDOVER  ->  REVENUE and PROFIT appear in the P&L
```

So this quarter's P&L reflects projects sold years ago. This quarter's **pre-sales** are what will become future revenue.

**Real example: revenue is a fraction of what was sold (FY26).**

| Company | FY26 pre-sales (Rs cr) | FY26 reported revenue (Rs cr) | Revenue as % of pre-sales |
|---|---|---|---|
| Godrej Properties | 34,171 | 5,131 | **15%** |
| DLF | 20,143 | 7,841 | 39% |
| Prestige | 30,025 | 12,685 | 42% |
| Sobha | 8,135 | 5,125 | 63% |

Godrej sold Rs 34,171 cr of homes in FY26, a record for any listed developer, yet reported revenue of only Rs 5,131 cr. A screen on "revenue growth" would badly undervalue it.

**Real example: the quarter where both moved the opposite way.** In Q3 FY26 Godrej's pre-sales were **up 55%** while its reported revenue was **down 48.6%**. Same company, same quarter: the business was booming and the P&L showed a collapse. The revenue fall was only timing.

### 2.2 The six numbers that matter for a developer

**1. Pre-sales (bookings): the main growth number.**
- Pre-sales = area sold × price per sq ft. Track both parts.
- Volume tells you about demand. Price (realisation) tells you about pricing power and mix.
- *Example, falling realisation:* Prestige's Q1 FY27 realisation fell to Rs 11,193 per sq ft from Rs 13,339 a year earlier. The question is whether that was a mix shift toward cheaper projects or real price cuts; you find out in the concall.
- *Example, high realisation:* DLF's luxury projects (The Dahlias) sell above **Rs 1 lakh per sq ft**, so a few launches move its numbers a lot.

**2. Launches: the fuel for pre-sales.** A developer can't sell what it hasn't launched, so one delayed launch makes a whole quarter look bad.
- *Example, DLF:*
  - Q1 FY27 pre-sales were only **Rs 657 cr** because the Aureva launch was deferred.
  - In Q2 FY27, Aureva launched and sold out; about Rs 1,900 cr of its Rs 1,985 cr was reported in the quarter. Pre-sales jumped to **about Rs 3,800 cr**.
  - Nothing changed in the business between the two quarters; only the timing did.
- **Rule:** judge developers on the half-year or full year against guidance, not one quarter.
- *Follow-up:* DLF's FY27 guidance is Rs 20,000 cr. H1 FY27 is about Rs 4,457 cr (657 + 3,800), only about 22% of the full year. H2 has to be very strong. That is the right question for next quarter.

**3. Collections: proof that buyers are paying, but collections arrive later than sales.** Pre-sales are promises; collections are cash in the bank.

*How the money arrives:* a buyer pays roughly 10–20% at booking, then instalments tied to **construction milestones** (foundation, each floor slab, finishing), and the rest at possession. A home sold today pays most of its price over the next 3–4 years. So:

```
Collections this quarter = small down-payments on THIS quarter's sales
                         + instalments on everything sold in the LAST 3-4 YEARS
                           (billed only when construction hits each milestone)
```

**Trap: don't divide this quarter's collections by this quarter's pre-sales.** The two numbers belong to different periods, so the ratio mostly reflects **how fast sales are growing**, not whether buyers are paying:
- **Sales growing fast → the ratio looks bad.** Godrej guides FY27 collections of Rs 24,000 cr against bookings of Rs 39,000 cr (62%). That's not weak collection; its bookings grew about 41% a year for three years, so today's cash comes from older, smaller years.
- **Sales falling → the ratio looks good,** even if buyers are paying slowly.
- **Real case, Sobha Q1 FY27:** sales were **+76%** but operating inflow only **+8.2%**. Management gave two reasons: the sales closed late in the quarter, and labour shortages in April–May delayed construction milestones, so instalments couldn't be billed yet. That is timing, not a payment problem. Check that collections step up over the **next few quarters**.

**Better way 1: compare collections with the sales that are actually paying, i.e. the last ~3 years.**

Sobha (Rs cr; quarterly figures from the company, as reproduced by Choice Equity):

| FY | Pre-sales | Collections |
|---|---|---|
| FY24 | 6,644 | 5,796 |
| FY25 | 6,277 | 6,184 |
| FY26 | 8,136 | 7,799 |

- FY26 collections ÷ **average pre-sales of FY24–FY26** (Rs 7,019 cr) = **111%**.
- Using real-estate collections only (Rs 7,067 cr, excluding Sobha's contracting and manufacturing arm) = **101%**.

**How to read it:** over a full construction cycle, buyers should pay in roughly what they signed for, so about 100% is healthy. If this stays well below 100% year after year, receivables are piling up: either construction is slow (so milestones aren't billed) or buyers are paying late.

**Set the window from the business:** use about 3–4 years for apartment-heavy developers. Use less for plotted developments, where buyers pay faster.

**Better way 2 (best): receivables from sold units, meaning what buyers still owe on homes already sold.** Most developers disclose this in their investor presentation, and brokers reproduce it. Sobha at 31 Mar 2026 (company data via Emkay):

| Item | Rs cr |
|---|---|
| Still owed by buyers on units already sold | 11,010 |
| + Sales value of unsold stock in launched projects | 12,770 |
| − Cost still to be spent to finish these projects | 14,220 |
| **= Cash surplus to come over the next 3–4 years** | **≈ 9,560** |

This is the developer's **cash runway** from projects already launched, before any new launch. Two ways to use it every quarter:
- **Collection rate** = collections in the quarter ÷ receivables owed at the start of the quarter. Watch the trend. A falling rate while construction is on schedule means buyers are delaying.
- **Surplus trend:** the surplus should grow as the company sells at good prices. It shrinks if costs overrun or prices fall.

**4. Margins: how much of each rupee sold becomes profit.**
- *Example, Prestige:* Q4 FY26 EBITDA margin was **9–10%**, against its usual 18–22%, because it expanded aggressively into Mumbai and NCR.
- *Example, Sobha:* margin was about 9.7%, with management promising 17–20% by Q4 FY27.

These are "watch items": a promise you check next quarter.

**5. Business development (land / project additions): the pipeline for future years.**
- Measured in GDV (gross development value), meaning the expected sales value of new projects added.
- *Example:* Godrej guides about **Rs 20,000 cr GDV** of additions a year.
- *Example:* Brigade added the Gunjur township (**Rs 7,200 cr GDV**) through a JDA (joint development agreement: the landowner contributes the land and takes a share, so the developer spends less cash but earns a lower margin).

**6. Unrecognised revenue (the backlog): sales already made but not yet in the P&L.**
- *Examples:* Prestige has about **Rs 70,000 cr**; Sobha about **Rs 20,553 cr**.
- This is what will flow into the P&L over the next few years, which is why P/E based on today's profit misleads (section 3.1).

### 2.3 Balance sheet: net debt and two traps

> **In one line:** net debt shows whether the company funds growth from its own cash or from borrowing; just make sure both numbers are from the same date.

- **Net debt = borrowings − cash.** A negative number means net cash.
- *Examples (company disclosures):*
  - DLF: net cash about **Rs 15,100 cr** (Q2 FY27)
  - Sobha: net cash Rs 659 cr (Q1 FY27)
  - Prestige: net debt Rs 11,900 cr, **up 9% QoQ** (Q1 FY27)
  - Brigade: net debt up to Rs 1,541 cr (Q1 FY27)

**Trap 1: mixing dates.** The cockpit DB stores **debt as of 31 Mar 2026** but **cash as of 30 Sep 2026**. Subtracting one from the other gives a number that never existed.
- *Example:* from the DB, Sobha's debt (Mar) is Rs 1,069 cr and cash (Sep) is Rs 2,564 cr, which suggests net cash of Rs 1,495 cr.
- Sobha itself reported net cash of **Rs 659 cr** at Q1 FY27.
- **Rule:** take net debt from the company's own presentation, or make sure both figures are from the same date.

**Trap 2: accounting cash flow vs management's "operating cash flow".** For developers, land is *inventory*, so buying land counts as an operating outflow.
- *Example, Godrej:*
  - **Accounting:** operating cash flow (CFO) was **−Rs 2,208 cr (FY25)** and **−Rs 1,961 cr (FY26)**.
  - **Management:** "over **Rs 15,000 cr** of operating cash flow in the last two years".
  - Both are true; they measure different things. The gap is mostly land and project-acquisition spending, which the accounting number includes.
- **Rule:** always ask "operating cash flow *before or after* land spend?" A developer with negative CFO while buying land fast is not necessarily in trouble. One with negative CFO **and** falling pre-sales is.

---

## 3. Valuing developers

> **In one line:** value a developer by what its projects will earn in cash (NAV), and use P/E only as a side note.

### 3.1 Why P/E misleads for developers

Here are the developers in our basket, plus two candidates, on three common yardsticks:

| Company | P/E (mcap ÷ last-12-month profit) | P/B (mcap ÷ book equity) | Mcap ÷ FY26 pre-sales |
|---|---|---|---|
| Prestige | 77.6x | 4.4x | 2.4x |
| Sobha | 70.7x | 2.9x | **1.7x** |
| Phoenix *(mostly malls)* | 62.8x | 7.4x | n/a |
| Godrej Properties | 43.1x | 3.0x | **1.7x** |
| DLF | 42.5x | 4.3x | **9.6x** |
| Lodha *(candidate)* | 28.0x | 5.2x | — |
| Brigade | 26.0x | 2.8x | 2.5x (residential only) |
| Oberoi *(candidate)* | 25.5x | 3.7x | — |

*Mcap, profit and equity: cockpit DB `rebal_data_bank`, 20 Nov 2026. Pre-sales: concalls / rationale file.*

Read Sobha's row. At **71x earnings** it looks very expensive. At **1.7x its annual sales** it looks cheap. Which is right?
- The **P/E** is high because today's profit is tiny: an operating margin of about 4% on revenue from old projects.
- The **sales multiple** is low because the business now sells far more than it reports.
- **The real question is margin.** If Sobha reaches the 17–20% margin it promised on today's sales, profit rises a lot and the P/E collapses. If it doesn't, the "cheap" sales multiple is a trap.

So the yardsticks are useful as **questions**, not answers.

### 3.2 The real method: NAV (net asset value)

Most broker target prices are built this way. The logic:

1. For every project: future sales − construction and approval costs − tax = the cash it will throw off.
2. Spread that cash over the years it arrives, and discount it back to today (money later is worth less).
3. Add the value of rental assets (offices, malls) and of land not yet in projects.
4. Subtract net debt.
5. Divide by the number of shares. That is NAV per share.

**A toy example (round numbers, illustration only):**

| Step | Value |
|---|---|
| Saleable area | 2 million sq ft |
| Selling price | Rs 10,000 / sq ft, so sales value = **Rs 2,000 cr** |
| Construction and approval cost | Rs 5,500 / sq ft = Rs 1,100 cr |
| Surplus before tax | Rs 900 cr |
| After 25% tax | **Rs 675 cr** |
| Cash arrives evenly over 5 years | Rs 135 cr a year |
| Value today, discounted at 12% a year | 135 × 3.605 (five-year discount factor at 12%) = **Rs 487 cr** |

Now change one thing at a time:

| What changes | Project value today | Change |
|---|---|---|
| Base case | Rs 487 cr | — |
| **Selling price −10%** (Rs 9,000 / sq ft) | Rs 379 cr | **−22%** |
| **Approvals delay everything by 2 years** | Rs 388 cr | **−20%** |

**What this teaches:**
- **Price is leveraged.** A 10% price cut wipes out 22% of the value, because costs don't fall with it. This is why realisation trends (Prestige's fall from Rs 13,339 to Rs 11,193 per sq ft) matter so much.
- **Time is value.** A 2-year delay costs about 20%. This is why approval delays hurt even when demand is fine: Prestige had **Rs 45,000 cr** of launches stuck in approvals in Q1 FY27, and Brigade's Chennai project (Morgan Heights, about Rs 650 cr GDV) had its environmental clearance revoked.

**Why good developers trade above NAV:** NAV counts only projects in hand. A developer that reliably adds new land every year (Godrej: about Rs 20,000 cr GDV a year) will create NAV that doesn't exist yet. The market pays a premium for that. The premium should be smaller for a developer whose additions are slowing.

### 3.3 The hybrid case: why DLF's sales multiple is 9.6x

DLF trades at 9.6x pre-sales while Sobha and Godrej trade at about 1.7x. DLF isn't nine times "better"; part of DLF is a **rental business**, which the sales multiple ignores. Value it separately as a sum of the parts:

- **Rental income:** DCCDL (DLF's rental arm) did **Rs 2,014 cr revenue and Rs 1,537 cr EBITDA** in Q2 FY27. Annualised EBITDA is about **Rs 6,150 cr**.
- **Value it like a REIT, using a cap rate** (the rental yield a buyer would accept):
  - At a 7% cap rate: 6,150 ÷ 0.07 ≈ **Rs 87,800 cr** for the whole business.
  - At 8%: ≈ Rs 76,900 cr.
- **DLF's share:** DLF owns about two-thirds, so roughly **Rs 51,000–58,500 cr before DCCDL's own debt**. That debt isn't in our data; take it from the company presentation.
- **What's left:** the rest of DLF's Rs 1.94 lakh cr market cap is paying for the development business, the land bank (some of it decades old) and Rs 15,100 cr of net cash.

**Lesson:** for a hybrid, value each part with its own method, then add them up. One multiple applied to the whole company will mislead.

---

## 4. Reading price performance

> **In one line:** first check how much of a stock's move was just the sector, then explain what's left.

### 4.1 Since the last rebalance (16 Sep → 30 Nov 2026)

| Stock | Price 16 Sep | Price 30 Nov | Return | vs Nifty Realty (+19.7%) |
|---|---|---|---|---|
| DLF | 623.0 | 803.3 | +28.9% | **+9.2 pts** |
| Prestige | 1,439.8 | 1,837.1 | +27.6% | **+7.9 pts** |
| Phoenix | 1,860.0 | 2,261.5 | +21.6% | +1.9 pts |
| Lodha *(candidate)* | 1,083.8 | 1,303.2 | +20.2% | +0.5 pts |
| Godrej Properties | 1,672.0 | 1,964.0 | +17.5% | −2.2 pts |
| Sobha | 1,179.4 | 1,360.0 | +15.3% | −4.4 pts |
| Oberoi *(candidate)* | 1,706.0 | 1,957.7 | +14.8% | −4.9 pts |
| **Brigade** | 628.0 | 624.0 | **−0.6%** | **−20.3 pts** |

*Prices: finlens daily closes. Nifty Realty: 822.4 → 984.75.*

Read it in three layers:

1. **Sector:** Nifty Realty was up about 20%, so most stocks rose with the tide. A +17% return in this period is *underperformance*, not a good result.
2. **Stock-specific, good:** DLF beat the index by 9 points. The Q2 FY27 call explains it: the Aureva sell-out, net cash of Rs 15,100 cr, and record rental occupancy.
3. **Stock-specific, bad:** Brigade was flat while the sector rose 20%. Our evidence from Q1 FY27:
   - revoked environmental clearance at Morgan Heights
   - net debt rising to Rs 1,541 cr
   - net sales −5% on launch slippage
   - worries about Bengaluru IT hiring, its home market

   Brigade's Q2 FY27 call (2 Nov) is in the cockpit but **not yet in finlens**. Reading it is the next step before any HOLD / EXIT view.

**Trap: the window changes the story.** On 20 Nov the cockpit showed DLF at **−8.3% over 3 months**, yet it is **+29% since our rebalance**. The cockpit's `return_data` table has **no as-of date column**, so you can't tell which window it used. Always compute returns yourself from a stated start date (the last rebalance is the natural one) to a stated end date.

### 4.2 Why developers and REITs move differently

- **Developers have high beta.** They swing harder than the market because their value is leveraged to price and time (section 3.2). In the month before the Jun 2026 rebalance, Nifty Realty fell **18%** on West Asia and interest-rate worries, while the businesses themselves were reporting records (DLF's FY26 bookings came in at Rs 20,143 cr, in line with guidance).
- **REITs move like bonds with a growth kicker.** Their prices react to interest rates more than to the property cycle (section 5).

---

## 5. REITs: valuing rent

> **In one line:** a REIT is worth the rent it will pay you, so look at the yield today, how fast the rent grows, and how safe it is.

### 5.1 The rent chain

```
Leasable area (msf)  x  OCCUPANCY  x  RENT per sq ft
          = Rental revenue  ->  minus property costs  =  NOI (net operating income)
          ->  minus interest, fees, tax  =  NDCF (cash available to distribute)
          ->  at least 90% must be paid out  =  DISTRIBUTION per unit (DPU)
```

What drives each link:

| Link | What to track | Real examples |
|---|---|---|
| Occupancy | Committed occupancy %, trend | Mindspace **94.5%** (Q3 FY26); KRT **92%** |
| Rent growth | **Re-leasing spread**: new rent vs the expiring rent | Mindspace +27.4%; KRT +25%; Embassy +17% |
| NOI growth | YoY NOI, the core growth number | Mindspace NOI **+28.7%** (Q3) and **+37.4%** (Q4 FY26); Embassy +19% |
| Debt | LTV (loan-to-value), cost of debt, share at floating rates | BIRET LTV about 25% after its QIP; KRT net debt/GAV about 18%; Embassy raised a 10-year AAA bond at 7.49%, and 42% of its debt floats (so rate cuts help it directly) |
| Growth beyond rent | Acquisitions | BIRET bought the 7.7 msf Ecoworld campus; Mindspace bought 0.8 msf in Mumbai/Pune |

**Trap: ignore REIT PAT.**
- BIRET's Q3 FY26 PAT was **up 464%**, mainly on lower interest costs plus accounting effects.
- Embassy's Q1 FY26 PAT **missed** on higher tax while NOI grew 15%.
- PAT for REITs is distorted by depreciation, deferred tax and fair-value moves. **NOI and DPU are the numbers that matter.**

### 5.2 Yield: the first valuation check

**Distribution yield = annual DPU ÷ unit price.**

| REIT | Latest quarterly DPU in our files | Annualised | Price (1 Dec 2026) | Yield |
|---|---|---|---|---|
| BIRET | Rs 5.40 (Q3 FY26) | Rs 21.60 | Rs 316.95 | **6.8%** |
| Embassy | Rs 6.50 (Q4 FY26) | Rs 26.00 | Rs 421.43 | **6.2%** |
| Nexus *(malls)* | Rs 9.2 (FY26 guidance) | Rs 9.20 | Rs 157.79 | **5.8%** |
| KRT | Rs 1.616 (Q4 FY26) | Rs 6.46 | Rs 111.22 | **5.8%** |
| Mindspace | Rs 6.64 (Q4 FY26) | Rs 26.56 | Rs 495.42 | **5.4%** |

*These DPUs are 2–3 quarters old. Refresh them with the Q1/Q2 FY27 figures before using this table in a decision.*

How to read yield:

- **Total return ≈ yield + distribution growth.**
  - Mindspace yields the least (5.4%) but has the fastest NOI growth (+37% in Q4 FY26). The market is paying up for growth.
  - BIRET yields the most (6.8%). Ask why: is the market doubting its growth, its leverage or its tenants?
- **Compare with the 10-year government bond yield on the same day.** The gap (the "spread") is your reward for property risk. When bond yields fall, REIT prices tend to rise, and the other way round.
- **Don't judge REITs on price charts alone.** Over the last year Embassy's price went from about 430 to 422 (roughly −2%), but holders also received about 6% in distributions. Its **total return was positive**.
- **NAV check:** REITs publish a NAV per unit, valued by an independent valuer every six months. Units trading below NAV are cheap if the valuation is believable; well above NAV means the market expects strong growth.

### 5.3 Phoenix: a mall company on the stock exchange

Phoenix earns mainly from mall rent. Its rent rises with **retail consumption** in its malls, because part of the rent is a share of tenants' sales.
- **Consumption growth:** +25% to Rs 4,992 cr (Q3 FY26), then **+32%** (Q1 FY27).
- **Margins:** operating margin about **51%**; EBITDA margin 58.5% in Q3 FY26.

**Valuation check, rough:**
- Enterprise value is about Rs 85,100 cr (mcap Rs 81,746 cr plus net debt Rs 3,378 cr at 31-Mar-26: total debt 5,323 − cash 1,945 on the same date, DB rebal_data_bank 4-Dec-26; recomputed 9-Dec-26).
- FY26 operating profit was about Rs 2,265 cr.
- So EV is about **38x** operating profit, an "earnings yield" of about **2.7%**.
- *Lesson kept:* the first version mixed FY-end debt with later cash. Take debt and cash on the same date, and say the date.
- Office REITs pay 5.4–6.8%.

**What that means:** Phoenix is priced for strong growth (it plans 18 msf of retail by 2030). The risk is the cost of that growth: brokers expect **negative free cash flow in FY27** (MOSL: −Rs 5.2 bn). If consumption growth slows, a 2.7% yield has little cushion.

---

## 6. Red flags: real cases from our own basket

| Red flag | Real case | What happened / what to do |
|---|---|---|
| **Promoter pledge** | Oberoi, Sep 2025 | Removed from the basket because the promoter pledge crossed our cut-off, even though bookings were strong. Governance overrides good numbers. |
| **Legal / regulatory action** | DLF | Enforcement Directorate investigation into the Shikohpur and Wazirabad land matters. Its QS score was capped at 5.9 because of the negative-news score. Track whether it escalates. |
| **Approvals and clearances** | Prestige; Brigade | Prestige: Rs 45,000 cr of launches waiting for approvals. Brigade: Morgan Heights clearance revoked. The NAV toy example shows a 2-year delay costs about 20%. |
| **Margin compression** | Prestige; Sobha | Prestige's margin fell to 9–10% (normally 18–22%). Sobha is promising 17–20% from about 9.7%. Check delivery each quarter. |
| **Leverage creep** | Prestige; Brigade | Prestige's net debt rose 9% QoQ to Rs 11,900 cr. Brigade's rose to Rs 1,541 cr. Fine if pre-sales are rising; a problem if they are falling. |
| **One-city dependence** | Brigade (Bengaluru) | Worries about local IT hiring hit the stock. |
| **REIT: floating-rate debt** | Embassy (42% floating) | Helps when rates fall, hurts when they rise. |
| **Collections not catching up** | Sobha | Q1 FY27 sales +76% but operating inflow only +8.2%. Some lag is normal (section 2.2, point 3): management blamed late-quarter sales and milestone billing delayed by labour shortages. It becomes a red flag only if collections stay flat against the **last 3 years'** sales for several quarters, or if receivables from sold units stop running down. |

---

## 7. Putting it together: how to make the hold / exit call

For each stock, answer four questions in order:

1. **Did the business deliver this quarter?**
   - Developers: pre-sales against the guidance run-rate (half-year or full year), collections, realisation, launches done, margin.
   - REITs: occupancy, re-leasing spread, NOI growth, DPU growth.
2. **Did it keep last quarter's promises?** Every quarter, write down 2–3 "watch items" per stock and check them next time. For Dec 2026:

   | Stock | Watch items |
   |---|---|
   | Sobha | margin path to 17–20%; collections catching up with sales |
   | Prestige | approvals clearing; realisation recovering; net debt |
   | DLF | H2 launches to reach Rs 20,000 cr; ED case |
   | Brigade | H2 launch cadence; environmental clearance; net debt |
   | Phoenix | capex and free cash flow |

3. **Is the price telling you something the numbers aren't?** Compute the return against Nifty Realty since the last rebalance (section 4). A big gap with no explanation in the concall means you're missing something; go and find it (for example, Brigade at −20 points).
4. **Is it still cheap enough for what it's delivering?**
   - Developers: NAV and broker targets, sales multiple, margin path.
   - REITs: yield against the bond yield, yield against growth, NAV.

**How these map to decisions:**

| Decision | When |
|---|---|
| **EXIT** | Governance or legal red flag; the thesis breaks (a core KPI missed two quarters in a row and guidance cut); or it no longer fits the theme |
| **HOLD-REVIEW** | One-quarter miss on a core KPI, or a red flag together with a big unexplained underperformance |
| **HOLD** | Delivering, even if the P&L looks bad because of Ind AS 115 timing |

---

## 8. Common traps (one list to remember)

1. **Judging developers on revenue or P/E.** Revenue lags sales by years (Godrej: 15% of sales).
2. **Judging on one quarter.** Launches are lumpy (DLF: Rs 657 cr, then about Rs 3,800 cr).
2a. **Dividing this quarter's collections by this quarter's pre-sales.** Collections come from sales made 1–4 years earlier. Compare them with the last ~3 years' average pre-sales, or with receivables from sold units (section 2.2, point 3).
3. **Mixing dates.** The DB has March debt and September cash. Net debt has to come from one date.
4. **Mixing definitions.** Management's "operating cash flow" vs accounting CFO (Godrej: +Rs 15,000 cr vs −Rs 4,169 cr over two years).
5. **Judging REITs on PAT.** Use NOI and DPU (BIRET PAT +464% means little).
6. **Judging REITs on price alone.** Add back about 6% a year in distributions.
7. **Ignoring the sector move.** +17% in a quarter where the sector made +20% is underperformance.
8. **Trusting a return without its window.** The cockpit's `return_data` has no as-of date; DLF showed "−8% 3m" in a quarter where it made +29% from our rebalance.
9. **Using one multiple for a hybrid.** DLF and Phoenix need sum-of-the-parts.
10. **Stale inputs.** Before any decision, check that every number is from the latest results quarter (Q2 FY27 for the Dec 2026 rebalance).

---

## 9. One-page quarterly checklist

**For every developer:**
- [ ] Pre-sales: value, YoY, and % of full-year guidance achieved
- [ ] Volume vs realisation per sq ft (and why realisation moved)
- [ ] Launches done vs planned; approvals pending
- [ ] Collections against the **average pre-sales of the last ~3 years** (not this quarter's), and the collection rate against receivables from sold units
- [ ] Cash runway: receivables from sold units + unsold stock − cost to complete
- [ ] Margin (reported and on new launches) against the promised path
- [ ] Business development added (GDV) and how (outright or JDA)
- [ ] Net debt / cash, **same-date figures from the company**, and the change QoQ
- [ ] Unrecognised revenue (backlog)
- [ ] Red flags: pledge, legal, clearances, one-city risk
- [ ] Last quarter's watch items: delivered or not
- [ ] Return since the last rebalance vs Nifty Realty, and the reason for any gap

**For every REIT (and the rental side of hybrids):**
- [ ] Committed occupancy and trend
- [ ] Area leased and re-leasing spread
- [ ] NOI growth YoY
- [ ] DPU growth and **current yield**, compared with the 10-year bond yield
- [ ] LTV, cost of debt, share of floating-rate debt
- [ ] Acquisitions and how they're funded
- [ ] Price vs NAV
- [ ] **Total** return (price + distributions) vs Nifty Realty

---

## 10. Glossary

| Term | Plain meaning |
|---|---|
| **Pre-sales / bookings** | Value of homes buyers signed up for this period. The best measure of current business. |
| **Collections** | Cash actually received from buyers this period, mostly instalments on homes sold in earlier years. |
| **Receivables from sold units** | What buyers still owe on homes already sold; collected as construction reaches each milestone. |
| **Construction-linked plan** | Payment schedule where instalments fall due at construction milestones, so slow construction means slow collections. |
| **Realisation** | Average selling price per sq ft. |
| **Ind AS 115** | Accounting rule: developers book revenue at handover, not at sale. |
| **GDV** | Gross development value: expected total sales from a project. |
| **JDA** | Joint development agreement: the landowner provides land for a share of revenue or area, so the developer buys less land. |
| **Unrecognised revenue** | Sales already made that haven't yet reached the P&L. |
| **NAV** | Net asset value: today's value of all projects and assets minus net debt. |
| **SOTP** | Sum of the parts: valuing each business separately and adding them up. |
| **Cap rate** | Rental income ÷ property value; the yield a buyer accepts. A lower cap rate means a higher value. |
| **NOI** | Net operating income: rent minus property operating costs. |
| **NDCF** | Net distributable cash flow: cash a REIT can pay out after interest, fees and tax. |
| **DPU** | Distribution per unit: what a REIT pays per unit held. |
| **Re-leasing spread / MTM** | How much higher (or lower) the new rent is than the expiring rent. |
| **LTV** | Loan-to-value: REIT debt ÷ asset value. Lower is safer. |
| **Committed occupancy** | Share of space leased, including signed leases that haven't started. |
| **msf** | Million square feet. |

---

### Sources and dates

| Data | Source | As of |
|---|---|---|
| Market cap, revenue, profit, equity, debt, cash, CFO | Cockpit Postgres `rebal_data_bank` | `rebal_date` 2026-11-20. Debt and CFO are FY26 (31 Mar 2026); cash is 30 Sep 2026. |
| Stock prices, Nifty Realty | finlens `get_stock_prices` / `get_index_prices` | Closes on 16 Sep and 30 Nov 2026 |
| REIT prices, 52-week data | Tickertape | 1 Dec 2026 (intraday) |
| Pre-sales, collections, margins, REIT KPIs, red flags | Concalls via finlens (Godrej Q4 FY26 and Q2 FY27; DLF Q2 FY27) and `Realty_SCTR_0010_rationale_review.csv` (company comments and broker / sector PDFs, Q1 FY26 to Q1 FY27) | As stated next to each number |
| Sobha quarterly pre-sales and collections FY24–FY26 | Choice Institutional Equities, Q4 FY26 result update (6 May 2026), from company data. Annual figures are sums of quarters and match the company's FY26 totals (Rs 8,136 cr pre-sales; Rs 7,798 cr collections) | FY24–FY26 |
| Sobha receivables, unsold stock, cost to complete | Emkay Global initiation (24 May 2026), Exhibit 26, from company data | 31 Mar 2026 |
| DCCDL cap-rate values, NAV toy example | Illustrations built from the numbers above; the cap rates are assumptions | — |
