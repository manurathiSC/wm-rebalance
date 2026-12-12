# Sub-sector note: Integrated and flat steel (Metal, SCTR_0008)

Lasting note. Not this quarter's verdict. No weights, no buy or sell calls. Status: draft for manager approval (valuation method and ranking rule only). New judgements are marked **(proposed)**.
Members (holdings, approved profiles): JSWSTEEL, TATASTEEL, JINDALSTEL, SAIL. Shyam Metalics sits in this group in `metal_tracker/CLAUDE.md` (Metal KPIs table) but has its own note, `multi_metal_steel.md` (LEARN_metal_analysis.md section 1 and 5.2 treat it separately) (proposed split).

## 1. What it is and how it makes money
These firms mine or buy iron ore and coking coal, make steel in blast furnaces and sell at market prices. They cannot set the price. Profit is the spread between steel price and raw-material cost, times volume (LEARN_metal_analysis.md s.1, s.3). Costs per tonne do not fall when the price falls, so earnings swing far more than sales (s.3). Tata Steel is two businesses: India (integrated, earns well) and Europe (UK and Netherlands, near zero or loss-making) (s.5.1; TATASTEEL profile, deck p.33). SAIL is state-owned with low returns (s.5.1).

## 2. The KPIs that matter
1. **EBITDA per tonne** (ids: `ebitda_per_ton` SAIL, `adj_ebitda_per_t` JINDALSTEL, `india_ebitda_per_ton` TATASTEEL; JSWSTEEL has no id: reported and adjusted EBITDA are given, per tonne is derived). The spread in one number. Compare India only for Tata.
2. **Volume against guidance** (ids: `sales_consol` JSWSTEEL, `steel_sales` JINDALSTEL, `india_deliveries` TATASTEEL, `sales_volume` SAIL), and sales versus production.
3. **Capacity delivered against schedule** (mtpa added; Jindal Angul ramp, JSW BF-3 and Dolvi, SAIL expansion, Tata NINL) (s.5.1; CLAUDE.md Metal KPIs).
4. **Net debt / EBITDA** (ids: `nd_ebitda` JSWSTEEL, `net_debt_to_ebitda` TATASTEEL, `net_debt_ebitda_ttm` JINDALSTEL; SAIL gives gross borrowings only, `borrowings_non_indas`).
5. **Coking-coal and iron-ore cost per tonne** against realisation (SAIL id `imported_coking_coal_cost`).
Why these: marks are on spreads, volumes and cost position, not on EPS (metal_tracker/CLAUDE.md "Metal KPIs"). Mark thresholds are not settled: **depends on open rule M3**.

## 3. The cycle
- **Drivers:** steel realisation, coking-coal and ore cost, China steel exports and Indian trade remedies, new capacity coming (LEARN s.3).
- **How to read the phase:** a rising spread with full utilisation is the upswing; a squeezed spread (price flat, coal up) with new capacity arriving is the late phase. Check last-12-month EPS against the 5-year average (`ltm_vs_5y_avg_eps` in valuation_metrics.csv). Above about 1.5x means earnings are near a high **(proposed reading rule)**.
- **Current reading (sourced):** Q2 FY27 steel prices up about 20% YoY (HRC Mumbai Rs 59,669/t vs Rs 49,525) but coking coal up about 34% YoY ($269/t vs $200); both JSW and Jindal guide coal up a further $20-25/t in Q3. Source: LEARN s.3 table, Jindal Steel deck p.10, Q2 FY27. So the spread is squeezed from the cost side. Phase label itself: not set: to be read from the sub-sector workbook.

## 4. Valuation
- **Business-type default** (`config/business_types.yaml`, commodity_converter, proposed): primary EV/EBITDA; cross-check EV per tonne and P/E on 5-year average EPS; not P/E LTM alone.
- **Main method:** EV/EBITDA on mid-cycle or forward (FY28E) EBITDA, not one quarter (LEARN s.4, s.5.1). **Adjustment (proposed):** use SOTP for Tata Steel (India, Netherlands, UK), because the three earn very differently (LEARN s.5.1; brokers' SOTP).
- **Cross-check:** EV per tonne against replacement cost (only source-held replacement-cost point is Tata's NINL expansion, LEARN s.4; greenfield cost is outside our sources, verify first); P/E on 5-year average EPS; P/B against ROE for SAIL.
- **Not used:** P/E LTM alone (flatters at a spread peak; Jindal's trailing P/E is high because earnings are 0.7x its average, not because it is dear) (LEARN s.2).
- **Normal range:** current peer range (d), market cap 2-Dec-26, n=4 (SAIL, TATASTEEL, JSWSTEEL, JINDALSTEL): EV/EBITDA TTM 6.4-13.5x; P/E on 5-year average EPS 13.6-36.3x; LTM vs 5-year average EPS 0.71-1.79x; P/B 1.1-3.3x. Source: cycles/2026Q4/data/valuation/valuation_metrics.csv (EV uses Mar-26 net debt; TTM EBITDA to Sep-26). Historical range: no history yet.
- Profiles: `valuation:` is TO_BE_SET in all four; the manager sets it at S1.

## 5. Ranking and filters
- **Rank on fundamentals (proposed):** (1) EBITDA per tonne trend over two quarters; (2) volume against guidance and capacity delivery; (3) net debt / EBITDA; (4) operating cash flow after capex. Valuation (EV/EBITDA, P/E on 5-year average) is shown beside the ranking, never as a mark.
- **Filters:** liquidity check; model eligibility (which model run applies: **depends on open rule M1**); ASM/GSM and promoter pledge (**ASM treatment depends on open rule D2**); theme scope (**depends on open rule M2**: ferro-alloys, defence alloys and forgings names are undecided).
- Sub-industry mix and basket size: **depends on open rule M4**.

## 6. Red flags and traps
- Low P/E on peak earnings; high P/E on trough earnings (Jindal) (LEARN s.2, s.8).
- EV with the wrong net debt: Tata Rs 91,423 cr (Sep-26, deck) vs a broker's Rs 70,600 cr; SAIL gives gross borrowings only (LEARN s.4).
- Europe's drag hidden in a consolidated EBITDA per tonne (Tata UK EBITDA loss Rs 719 cr in Q2 FY27, deck p.33).
- Net debt rising: Tata net debt up Rs 11,279 cr since FY26 (profile break signal, deck p.22).
- One-offs in profit (Tata exceptional gain) (LEARN s.8).
- Capex plans that push debt up (SAIL plan from FY28) (LEARN s.5.1).
- Calling a stock on the commodity move alone: state how much of the return was the sector (CLAUDE.md hard rule).

## 7. Hypothesis template
"We hold [ticker] because [EBITDA per tonne / volume / capacity ramp] should [rise / hold] to [figure from deck, page] by [date], helped by [coal or realisation driver]. It is wrong if [EBITDA per tonne falls below X for two quarters, or capacity slips by 2+ quarters, or net debt / EBITDA rises above X]."

## 8. Macro to watch (publisher and series; no values here) (accepted by manager 2026-12-12)
- Domestic HRC and long-steel prices: company decks cite Mumbai HRC; independent trackers BigMint / Platts.
- Premium low-vol coking coal, Australia (as quoted in Jindal Steel's deck, p.10), and Odisha iron-ore fines.
- Ministry of Steel / JPC monthly production and consumption; worldsteel monthly production.
- DGTR / Ministry of Finance: safeguard and anti-dumping duty notifications on steel.
- China steel exports (China customs monthly).

## 9. What changed this quarter
Dec-26 is the setup quarter; this is the first note, so nothing is "changed" yet. Sourced items only:
- Tata Steel: MOSL cut its target from Rs 220 to Rs 190 on 24-Nov (LEARN s.5.1, broker table).
- Tata / APL Apollo transaction: reported revision, sale terminated, after the 23-Nov sell-off (LEARN s.5.4); Tata net debt impact not reconciled.
- JSW and Jindal guide coking coal up a further $20-25/t in Q3 (LEARN s.3).
