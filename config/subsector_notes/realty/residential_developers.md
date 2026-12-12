# Realty: residential developers (incl. hybrids with a rental arm)

Cycle 2026Q4 setup note. A lasting "how to read" guide, not this quarter's verdict. No weights, no buy/sell. Content taken from `realty_tracker/LEARN_realty_analysis.md` (LEARN) and `realty_tracker/CLAUDE.md` (RT) is cited; new judgement is marked **(proposed)**.

Members (holdings with approved profiles): DLF (hybrid), GODREJPROP, PRESTIGE, BRIGADE, SOBHA, ANANTRAJ (partly fits; see section 6).

## 1. What it is and how it makes money
- A developer gets land (outright, JDA or JV), wins approvals, launches, sells homes (pre-sales), collects instalments as construction hits milestones, and books revenue at handover under Ind AS 115, 3-5 years after the sale (LEARN s2.1).
- So P&L, EPS growth, ROE and FCF lag or mislead. Pre-sales and collections show the business now (RT, "Realty KPIs").
- Hybrids: DLF also owns about two-thirds of DCCDL, an office and retail rental business (LEARN s1, s3.3). Its rental side is valued separately (section 4).

## 2. The KPIs that matter, and why
1. **Pre-sales value, split into volume and realisation.** Judge H1 or the full year against the FY guide, never one quarter (LEARN s2.2; RT developer mark table). Profile id example: `sales_bookings` (DLF).
2. **Collections against the average pre-sales of the last ~3 FYs**, plus the collection rate on receivables from sold units. Never divide by the same period's pre-sales (LEARN s2.2 point 3; RT proposed rewrite D4, pending manager). Profile id: `collections`.
3. **Balance sheet: net debt or cash from the company deck, one date.** The DB mixes Mar debt with Sep cash (LEARN s2.3). Profile id example: `net_cash` (DLF).
4. **Business development (GDV added) and deal type** (outright / JDA / JV / revenue share) (RT D4 rewrite).
5. **Cash after land** (company OCF before land less land spend), not accounting CFO (LEARN s2.3 trap 2; RT D4). P&L is kept at low weight.

## 3. The cycle: drivers, how to read the phase, current reading
- **Drivers:** launch timing and approvals; home demand and realisation; interest rates; construction cost and labour; city micro-markets (LEARN s2.2, s3.2, s6).
- **Reading the phase:** pre-sales against guide, realisation trend, approvals stuck, net debt direction, and price against Nifty Realty since the last rebalance (LEARN s4). Developers are high-beta: Nifty Realty fell 18% in the month before the Jun-26 rebalance while businesses reported records (LEARN s4.2).
- **Current reading:** not set: to be read from the sub-sector workbook.

## 4. Valuation
- **Main method:** NAV (price vs NAV) and pre-sales. This is the `realty_developer` default in `config/business_types.yaml` (status: proposed); NAV and pre-sales come from the deck or concall, not from code. Sales-multiple questions (mcap / FY pre-sales) are used as questions, not answers (LEARN s3.1, s3.2).
- **Adjustment for this sub-sector (proposed):** for DLF, add a sum-of-the-parts for the rental arm (cap-rate on rental EBITDA, less DCCDL's own debt from the deck). One multiple on a hybrid misleads (LEARN s3.3). Cap rates in LEARN are assumptions.
- **Cross-check:** P/B; EV against pre-sales; net debt on the books (`business_types.yaml`).
- **Not used and why:** P/E, because revenue is booked on completion and earnings lag the business; EV/EBITDA, because inventory and land spend distort EBITDA (`business_types.yaml`; LEARN s3.1). In the file, Godrej TTM EBITDA is negative (not meaningful) and DLF shows 198x, so EV/EBITDA is not read across this group.
- **Normal range:** current peer range (d), market cap 2-Dec-26, `cycles/2026Q4/data/valuation/valuation_metrics.csv`, n = 6 (DLF, GODREJPROP, PRESTIGE, BRIGADE, SOBHA, ANANTRAJ). No history yet.
  - P/B: 2.78x (ANANTRAJ) to 5.01x (PRESTIGE); basis mcap / total equity FY26 (31-Mar-26).
  - Net debt, Rs cr (FY-end, 31-Mar-26, debt and cash same date): DLF -7,426 (net cash) to PRESTIGE 12,192. Company decks give later and better figures; use those on cards.
  - Shown for reference, not a cross-check range: P/E LTM 26.84x (ANANTRAJ) to 87.37x (PRESTIGE).
  - Dividend yield (screener, 9-Dec-26) is 0.11% to 1.0%; it carries no valuation weight here.

## 5. Ranking and filters
- **Rank on fundamentals (2-4):** (1) pre-sales against the FY guide (H1 share), (2) lag-aware collections and collection rate, (3) balance sheet (net debt direction, ratio to equity), (4) BD / GDV added against pre-sales. Marks follow the RT developer table, each KPI against the company's own guidance and trend, not peers.
- **Valuation is shown beside the ranking** (P/B, NAV discount or premium where the deck gives it), never as a mark.
- **Filters:** market-cap rank <= 1000 (hard cut, RT "Confirmed decisions"); model eligibility checks (trading, PTT, ASM, GSM, liquidity, pledge, MF/SDP) reported for every stock (RT, 2026-12-07); liquidity (ADTV) shown, no threshold.

## 6. Red flags and traps
- Judging on revenue or P/E: Godrej FY26 revenue was 15% of pre-sales (LEARN s2.1).
- One-quarter reads: DLF pre-sales went Rs 657 cr to about Rs 3,800 cr on one launch moving (LEARN s2.2).
- Mixing dates or definitions: Mar debt with Sep cash; management "OCF" against accounting CFO (LEARN s2.3, s8).
- Approvals and clearances: Prestige launches waiting on approvals; Brigade Morgan Heights clearance revoked (LEARN s6).
- Margin promises not delivered; leverage creep while pre-sales fall; one-city dependence (Brigade, Bengaluru) (LEARN s6).
- Promoter pledge and legal action (LEARN s6). Check whether a vendor "pledge" is a lock-in (RT, Oberoi note).
- **ANANTRAJ (proposed reading from its profile):** the profile marks `template_fit: partly_fits`. Data centres and cloud are about 17% of Q2 FY27 revenue (derived, deck p.8). Birla Navya is Birla Estates' project; Anant Raj has only joint-development receipts from it (company estimate Rs 1,000 cr across all phases, deck p.20). Do not read Birla Navya as Anant Raj pre-sales.
- **DLF:** large profit from unlisted JV stakes, so the holding overlay applies; H1 pre-sales share of the FY guide is the question for H2 (LEARN s2.2).

## 7. Hypothesis template (stock card)
"[Ticker] is a [type: pure developer / hybrid] whose [KPI 1, e.g. H1 pre-sales] is [x% of the FY guide] and [KPI 2, e.g. lag-aware collections] is [above / below its own last-FY level]. The balance sheet is [net cash / net debt falling / rising], funded by [land or collections]. It holds up if [named launches or approvals] land by [date]. It breaks if [pre-sales miss the guide for two halves / net debt rises while pre-sales fall]. Valuation beside it: P/B [x] against NAV [from deck, source + page]."

## 8. Macro to watch, with sources (no values unless sourced)
- RBI repo rate and MPC statements (RBI).
- 10-year government bond yield (RBI / CCIL daily series). (accepted by manager 2026-12-12)
- Nifty Realty index level (NSE indices), the benchmark in RT.
- Housing sales and launches by city: quarterly reports from property consultants such as Anarock, PropEquity, Knight Frank India. (proposed; publisher series to be fixed by the manager)
- RERA and state approval changes; cement and steel prices (company decks and concalls).

## 9. What changed this quarter
Dec-26 is the setup quarter, so this lists only sourced items.
- Nifty Realty 822.4 to 984.75, 16-Sep to 30-Nov-26 (LEARN s4.1, finlens closes).
- DLF: Aureva launched and sold out in Q2 FY27; H1 pre-sales about Rs 4,457 cr against FY27 guide Rs 20,000 cr (LEARN s2.2). DLF net cash Rs 15,084 cr at 30-Sep-26 (profile `net_cash`, deck p.5, p.13).
- Collections-lag and BD / cash-after-land mark rewrites are proposed and pending the manager (RT, D4, 4-Dec-26).
- Manager decision 2-Dec-26: use Godrej QS 6.5 in Dec26 (RT, "Known data gaps").
