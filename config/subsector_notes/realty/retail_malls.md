# Realty: retail rent-owners (mall operators and the retail REIT)

Cycle 2026Q4 setup note. A lasting "how to read" guide, not this quarter's verdict. No weights, no buy/sell. Content from `realty_tracker/LEARN_realty_analysis.md` (LEARN) and `realty_tracker/CLAUDE.md` (RT) is cited; new judgement is marked **(proposed)**.

Members (holdings with approved profiles): PHOENIXLTD (listed operating company; also owns offices, hotels and some residential), NXST (Nexus Select Trust, retail REIT).

## 1. What it is and how it makes money
- Owns and runs malls. Rent is a fixed minimum plus a share of tenant sales, so income grows with retail consumption in the mall (LEARN s5.3).
- Phoenix: malls are 52% of consolidated Q2 revenue, Grade-A offices about 8%, hotels about 12%, residential sales about 8% (derived, profile template_fit, Q2 FY27). Only malls and offices fit the rent template.
- Nexus: retail malls are 90.5% of GAV, offices 5.5%, hospitality 3.6%, solar 0.3% (profile).
- Phoenix is a company paying little dividend; Nexus is a REIT that distributes at least 90% of NDCF (RT; LEARN s5.1).

## 2. The KPIs that matter, and why
1. **Consumption (tenant sales) growth.** Leads rent because rent is partly a share of sales (LEARN s5.3). Profile ids: `retail_consumption` (Phoenix), `tenant_sales` (Nexus).
2. **Retail rental income and NOI growth.** Profile ids: `retail_rental_income`, `retail_asset_ebitda` (Phoenix); `noi` (Nexus).
3. **Rent-to-sales ratio and renewal spreads.** Shows room to lift rent. Profile ids: `rent_to_consumption_ratio` (Phoenix), `rent_to_sales` (Nexus).
4. **Occupancy and how fast new malls fill up.** Leased and trading occupancy; new-mall leasing replaces "launches" in the RT mark table. Profile ids: `leased_occupancy`, `trading_occupancy` (Nexus).
5. **Capex funded versus cash flow, and for the REIT, DPU and LTV.** LEARN s5.3 flags negative free cash flow in FY27 as Phoenix's risk. Profile ids: `operating_fcf`, `net_debt` (Phoenix); `dpu`, `net_debt_reit` (Nexus).

## 3. The cycle: drivers, how to read the phase, current reading
- **Drivers:** consumer spending and footfalls; new mall supply; tenant mix; interest rates (REIT price); cost of funding growth (LEARN s5.3).
- **Reading the phase:** consumption growth YoY, rent growth against consumption growth, new malls leased up, footfalls, trading density (RT mark rules; LEARN s5.3).
- **Current reading:** not set: to be read from the sub-sector workbook.

## 4. Valuation
- **Main method:** NAV and distribution yield for the REIT (`rent_owner` default in `config/business_types.yaml`, status: proposed). For Phoenix, NAV on mall assets (cap rate on retail EBITDA) plus a separate value for offices, hotels and residential, in a sum-of-the-parts (proposed adjustment: a mixed company should not take one multiple; compare LEARN s3.3).
- **Cross-check:** EV/EBITDA (cap-rate view); P/B; net debt to value (`business_types.yaml`). LEARN s5.3 shows the EV / operating-profit yield check for Phoenix.
- **Not used and why:** P/E, because depreciation and fair-value items distort earnings (`business_types.yaml`).
- **Normal range: none built (n = 2, different structures).** `valuation_metrics.csv`: PHOENIXLTD EV/EBITDA 31.46x (TTM Dec-25 to Sep-26; EV from market cap 2-Dec-26 plus net debt Rs 3,378 cr at 31-Mar-26), P/B 7.59x (mcap / equity FY26). NXST has no net debt and no EV in the file, and its screener dividend yield of 2.96% (9-Dec-26) is a proxy that likely understates distribution, so no range or yield comparison is built from it. NXST P/B 1.90 (screener basis). No history yet.

## 5. Ranking and filters
- **Rank on fundamentals (2-4):** (1) consumption growth, (2) rental income / NOI growth, (3) occupancy and new-mall leasing, (4) balance sheet (net debt or LTV) and, for the REIT, DPU growth. Operating companies and REITs have separate mark tables in RT; rank within each type first (proposed).
- **Valuation shown beside the ranking** (EV/EBITDA, P/B, distribution yield from deck DPU), never as a mark.
- **Filters:** market-cap rank <= 1000; model eligibility checks reported for every stock (RT, 2026-12-07); liquidity (ADTV) shown. For Nexus, the REIT sleeve comparison, not Nifty Realty (RT benchmark caveat).

## 6. Red flags and traps
- Phoenix is valued at a very low earnings yield for its growth plan (about 2.7% in LEARN s5.3, as at 1-Dec-26), so little cushion if consumption growth slows.
- Capex-heavy growth: brokers expect negative FCF in FY27 (LEARN s5.3, MOSL).
- Mixing dates for net debt (LEARN s5.3 lesson).
- Reading Phoenix as a pure mall company: hotels and residential are in consolidated numbers (profile template_fit).
- Nexus "Q2FY27" investor-day deck vs the results deck: the Q2 NOI and DPU must come from filings (RT "Known data gaps"; the profile now has Q2 FY27 figures).
- Pledge flag on NXST unverified (RT, DQ-96).
- Do not compare a retail REIT's occupancy with an office REIT's: Nexus uses leased and trading occupancy (RT "Nexus (retail)").

## 7. Hypothesis template (stock card)
"[Ticker] earns rent from [malls] where consumption grew [x%] and rental income [y%], against a rent-to-sales ratio of [z%]. Occupancy is [leased / trading %]. [New malls / new area] are [leasing up on plan / behind]. It holds up if [consumption growth stays above rent growth] and [capex is funded without a rise in net debt / LTV]. It breaks if [consumption slows below x%, or leasing of new malls slips]. Valuation beside it: [EV/EBITDA or deck-DPU yield], price vs NAV [deck, page]."

## 8. Macro to watch, with sources (no values unless sourced)
- RBI repo rate (RBI MPC statements) and 10-year government bond yield (RBI / CCIL).
- Retail consumption indicators: the company's own consumption disclosure (Phoenix deck p.11-13, Nexus deck p.5-6, p.31); GST collections (GST Council / Ministry of Finance monthly). (accepted by manager 2026-12-12)
- Mall supply and retail leasing: quarterly retail reports from property consultants. (accepted by manager 2026-12-12)

## 9. What changed this quarter
Dec-26 is the setup quarter, so this lists only sourced items.
- Phoenix Q2 FY27: consumption Rs 4,685 cr (H1 Rs 9,415 cr), retail rental income Rs 605 cr, rent-to-consumption 13% (Q4 FY26 12%), net debt Rs 3,479 cr at 30-Sep-26 (profile, deck p.11-13, p.31; concall).
- Nexus Q2 FY27: tenant sales Rs 3,909 cr, NOI Rs 504 cr, DPU Rs 2.367 (H1 Rs 4.809), leased occupancy 97%, trading occupancy 94% (Sep-26) (profile, deck p.5-7, p.14, p.24-25, p.30-31).
- Phoenix price vs Nifty Realty: +21.6% against +19.7%, 16-Sep to 30-Nov-26 (LEARN s4.1).
