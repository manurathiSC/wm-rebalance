# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `renewable_equipment`, Q2FY27 (cycle 2026Q4)

Built 2026-12-11 by `rebal.py subsector-pack` from frozen files. Sub-sectors: renewable_equipment. Holdings in this group: none. Universe names: 10.

Benchmark Nifty 500. Returns file for context: `infra_tracker/rebalance_2026Q4/data/returns_SCTR_0005.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| renewable_equipment | 1 | SUZLON | eligible | 57.3 | True |  |
| renewable_equipment | 2 | SAATVIKGL | eligible | 55.6 | True |  |
| renewable_equipment | 3 | EMMVEE | eligible | 51.8 | False |  |
| renewable_equipment | 4 | PREMIERENE | eligible | 49.7 | False |  |
| renewable_equipment | 5 | WAAREEENER | eligible | 47.6 | False |  |
| renewable_equipment | 6 | VIKRAMSOLR | eligible | 38.3 | False |  |
| renewable_equipment | 7 | SWSOLAR | override | 34.6 | False | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.84 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| renewable_equipment | 8 | INOXGREEN | override | 28.4 | False | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.69 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| renewable_equipment | 9 | INOXWIND | eligible | 27.5 | False |  |
| renewable_equipment |  | UTLSOLAR | blocked | 39.0 | False | BLOCKED: fails liquidity_check_pass (liq_perc_days 89.83 vs cut-off 90) |

## 2. Sub-sector `renewable_equipment`: Renewable equipment (wind turbines, solar modules/cells, O&M)

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `order_book` (shared): Order book: GW / MW order book; growth; customer mix
- `execution_mw` (shared): Execution: MW delivered/commissioned vs guidance
- `manufacturing_capacity` (shared): Manufacturing capacity: module/cell/wafer capacity and backward integration on schedule
- `ebitda_margin` (shared): EBITDA margin: vs guidance; module price pass-through
- `receivable_days` (shared): Receivables and working capital: debtor days; advances

Nudge questions: Policy dependence: ALMM lists, duties, US tariffs on exports. Is demand policy-driven or market-driven?

Macro indicators listed: MNRE capacity additions; ALMM list changes; module/cell price trend; US/EU trade actions on solar

### Sub-sector note (`config/subsector_notes/infra/renewable_equipment.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Renewable equipment (wind turbines, solar modules and cells, O&M)

Portfolio: Infra (SCTR_0005). Sub-sector id: `renewable_equipment`. Cycle: 2026Q4 (setup quarter). Business type: policy_protected_manufacturer. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (10): EMMVEE, INOXGREEN, INOXWIND, PREMIERENE, SAATVIKGL, SUZLON, SWSOLAR, UTLSOLAR, VIKRAMSOLR, WAAREEENER. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Makers of wind turbines and solar modules and cells, selling into a market protected by ALMM lists and duties, plus some exports. Margin depends on module price, policy support and capacity utilisation. Source: LEARN_infra_analysis.md 3.6.

## 2. The KPIs that matter, and why
- Order book (GW or MW) and customer mix (config).
- Execution: MW delivered or commissioned vs guidance (config).
- Manufacturing capacity and backward integration on schedule (config).
- EBITDA margin vs guidance and its normalised level; how much rests on policy (config; LEARN 3.6).
- Receivables and working-capital days (config).

## 3. The cycle
- Drivers and phase reading: Domestic demand from tenders, ALMM and duty changes, US tariffs and credits, global module prices, industry capacity additions. Phase read (proposed): peak when margins sit above management's own 'normalised' level, industry capacity is rising fast and the P/E is low on earnings far above the 5-year average. Policy dependence is the first question (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA (default `policy_protected_manufacturer`).
- Cross-check: P/E on 5-year average EPS; margin with and without the protection from the deck (default).
- What not to use, and why: P/E LTM on peak margins (protection can be withdrawn); P/B (default). A low P/E here is a warning, not a bargain (LEARN 3.6).
- Adjustment from the default: Default kept.
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): 5.69x to 189.08x, median 14.61x, n=9 (EMMVEE, INOXGREEN, INOXWIND, PREMIERENE, SAATVIKGL, SUZLON, UTLSOLAR, VIKRAMSOLR, WAAREEENER)
  - P/E on 5-year average EPS: 37.05x to 217.42x, median 51.27x, n=8 (EMMVEE, INOXGREEN, PREMIERENE, SAATVIKGL, SUZLON, UTLSOLAR, VIKRAMSOLR, WAAREEENER)
  - P/E (LTM): 13.30x to 33.71x, median 22.00x, n=10 (EMMVEE, INOXGREEN, INOXWIND, PREMIERENE, SAATVIKGL, SUZLON, SWSOLAR, UTLSOLAR, VIKRAMSOLR, WAAREEENER)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Order book and execution vs guidance; (2) EBITDA margin vs normalised level; (3) Share of margin from policy (from the deck); (4) Receivable days.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; several names are recent listings with short history (5-year EPS may be missing).

## 6. Red flags and traps
- Margin that rests on a policy end date.
- Low P/E at peak earnings.
- Industry cell and module capacity growing faster than demand.
- Policy incentive counted as core margin (LEARN 3.6: Waaree, US incentive).

## 7. Hypothesis template
> [Company] earns [x]% margin against a normalised [y]%; the price already assumes normalisation (P/E on 5-year average EPS [z]x). It holds if margin stays above [y] as industry capacity grows; it breaks on a policy change or if margin falls below normalised. (LEARN 3.6 frame)

## 8. Macro to watch
- MNRE monthly capacity additions
- ALMM list changes (MNRE orders)
- Module and cell price trend (industry price trackers; name the publisher)
- US and EU trade actions on solar (USTR/USITC, EU notices)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Suzlon margin 14.8% against 18.6% a year ago, with 16.5-17% called normalised; Waaree margin down over five quarters (LEARN 3.6; evidence files; Q2 FY27).
- Sub-sector median forward P/E 11.7x, the lowest in Infra (LEARN section 2). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Workbook 1: members (10) and peer table of the shared KPIs (`renewable_equipment/peer_table.csv`, 45 rows)

Members: EMMVEE (eligible); INOXGREEN (override); INOXWIND (eligible); PREMIERENE (eligible); SAATVIKGL (eligible); SUZLON (eligible); SWSOLAR (override); UTLSOLAR (blocked); VIKRAMSOLR (eligible); WAAREEENER (eligible)

**Banners (print each, unchanged, on every line that mentions the name):**

- INOXGREEN: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.69 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- SWSOLAR: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.84 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- UTLSOLAR: BLOCKED: fails liquidity_check_pass (liq_perc_days 89.83 vs cut-off 90)

**ebitda_margin**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| EMMVEE | eligible | Q2 FY27 | 35.3% | % | not stated |  | EMMVEE/screener/Q2FY27/ppt_Oct_2026.txt: p.6 | 2026-10-14 | ok | p.12 P&L shows 35% (rounded) |
| INOXGREEN | override (banner) | Q2 FY27 |  |  |  |  |  | 2026-11-13 | not_disclosed | No margin line in quarterly P&L (deck p.24); concall summary cites about 20% margin only if acquired |
| INOXWIND | eligible | Q2 FY27 | ~ 17% | % | consolidated |  | INOXWIND/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11-13 | ok | Incl. other income, excl. ECL and one-time; deck says Wind World O&M income not recognised this quar |
| PREMIERENE | eligible | Q2 FY27 | 28.61% | % | consolidated |  | PREMIERENE/screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-04 | ok | EBITDA margin; operational EBITDA margin 27.96% on same page |
| SAATVIKGL | eligible | Q2 FY27 | 7.7% | % | not stated |  | SAATVIKGL/screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-05 | ok | 7.7% margin in Q2 FY27 as printed |
| SUZLON | eligible | Q2 FY27 | 15.0 | % | not stated |  | SUZLON/broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374: p.1 | 2026-10-29 | ok | broker p.1 result table; concall (Pos, Neg, Highlights) prints 14.8% for Q2 FY27 |
| SWSOLAR | override (banner) | Q2 FY27 | 4.3% | % | consolidated |  | SWSOLAR/screener/Q2FY27/ppt_Oct_2026.txt: p.21 | 2026-10-15 | ok | Q2 FY27 EBITDA margin; concall guides EBITDA margin of at least 4% to 4.5% for the year (Plan summar |
| VIKRAMSOLR | eligible | Q2 FY27 | 9.4% | % | consolidated |  | VIKRAMSOLR/screener/Q2FY27/ppt_Nov_2026.txt: p.18 | 2026-11-15 | ok | EBITDA margin, consolidated P&L; guidance on margin not given as a number (G05) |
| WAAREEENER | eligible | Q2 FY27 | 17.76% | % | consolidated |  | WAAREEENER/screener/Q2FY27/ppt_Nov_2026.txt: p.13 | 2026-10-28 | ok | Same figure as op_ebitda_margin |

**execution_mw**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| EMMVEE | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; production 952 MW is not deliveries; 5.0-5.5 GW due in next 12-15 months |
| INOXGREEN | override (banner) | Q2 FY27 |  |  |  |  |  | 2026-11-13 | not_disclosed | O&M company; no MW delivered or commissioned printed for IGESL; the about 2.4 GW figure on deck p.5  |
| INOXWIND | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; company MW delivered or commissioned in Q2 not printed; ~2.4 GW operation |
| PREMIERENE | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; no MW executed figure; module and cell production MW on p.15 is not execu |
| SAATVIKGL | eligible | Q2 FY27 | 640 | MW | not stated |  | SAATVIKGL/screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-05 | ok | Module sales Q2 FY27 used as delivered MW; no guidance comparison in the deck |
| SUZLON | eligible | Q2 FY27 | 710 | MW | company |  | SUZLON/broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374: p.3 | 2026-10-29 | ok | wind turbines delivered; commissioning 454 MW (Pos file); H2 deliveries 1.5x to 1.65x of H1 (G03) |
| SWSOLAR | override (banner) | Q2 FY27 |  |  |  |  |  |  | not_disclosed | Q2 FY27 MW executed or commissioned not printed; deck p13 shows cumulative 18.3 GW commissioned, und |
| VIKRAMSOLR | eligible | Q2 FY27 | 591 | MW | not stated |  | VIKRAMSOLR/screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-15 | ok | sales volume delivered, same figure as sales_volume_mw; management expects around 1 GW next quarter  |
| WAAREEENER | eligible | Q2 FY27 | 3.0 | GW | not stated |  | WAAREEENER/screener/Q2FY27/ppt_Nov_2026.txt: p.56 | 2026-10-28 | definition_changed | Deck prints modules sold in GW, not MW executed; closest printed item |

**manufacturing_capacity**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| EMMVEE | eligible | Q2 FY27 | 10.30 | GW | not stated |  | EMMVEE/screener/Q2FY27/ppt_Oct_2026.txt: p.16 | 2026-10-14 | ok | Modules installed capacity; cells 2.94 GW on same row; 6 GW expansion on p.9 |
| INOXGREEN | override (banner) | Q2 FY27 |  |  |  |  |  | 2026-11-13 | not_disclosed | IGESL is an O&M service company; no manufacturing capacity printed; searched deck and concall |
| INOXWIND | eligible | Q2 FY27 | > 2.5 | GW | not stated |  | INOXWIND/screener/Q2FY27/ppt_Nov_2026.txt: p.19 | 2026-11-13 | ok | WTG manufacturing capacity across 5 facilities (same page also prints 4 facilities); no module or ce |
| PREMIERENE | eligible | Q2 FY27 | 10.6 | GW | consolidated |  | PREMIERENE/screener/Q2FY27/ppt_Nov_2026.txt: p.4 | 2026-11-04 | ok | cell capacity; same page: module capacity 11.1 GW, ingot-wafers 10 GW |
| SAATVIKGL | eligible | Q2 FY27 | 6.1 | GW | not stated |  | SAATVIKGL/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11-05 | ok | Module capacity live; +2.7 GW by Dec 2026 to 8.8 GW. Cell 2.4 GW Phase I under trial run; ingots and |
| SUZLON | eligible | Q2 FY27 | 4.5 | GW | not stated |  | SUZLON/concall/Q2FY27/Pos_SUZLON_Q2FY27_6aecc67bbf0d3c9 | 2026-11-04 | ok | fully operational 4.5 GW manufacturing capacity built on 3.3 MW turbines (Plan file); three smart bl |
| SWSOLAR | override (banner) | Q2 FY27 |  |  |  |  |  |  | not_disclosed | No company module, cell or wafer capacity printed; 35 GW domestic cell capacity in concall is an ind |
| VIKRAMSOLR | eligible | 30-Sep-2026 | 15.5 | GW | consolidated |  | VIKRAMSOLR/screener/Q2FY27/ppt_Nov_2026.txt: p.16 | 2026-11-15 | ok | module capacity 15.5 GW; 9 GW cell planned (Q4 FY27 per p.16) and 9 GW ingot-wafer (FY29-30) |
| WAAREEENER | eligible | Q2 FY27 | 24.2 | GW | not stated |  | WAAREEENER/screener/Q2FY27/ppt_Nov_2026.txt: p.55 | 2026-10-28 | ok | India module installed capacity; India cell installed 5.4 GW on same page |

**order_book**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| EMMVEE | eligible | Q2 FY27 | 10.4 | GW | not stated |  | EMMVEE/screener/Q2FY27/ppt_Oct_2026.txt: p.11 | 2026-10-14 | ok | Copied from order_book_mw (printed in GW) |
| INOXGREEN | override (banner) | Q2 FY27 |  |  |  |  |  | 2026-11-13 | not_disclosed | Inox Green reports no order book; parent Inox Wind order book is printed (about 3.8 GW deck p.5; net |
| INOXWIND | eligible | Oct-26 | 3.8 | GW | not stated |  | INOXWIND/screener/Q2FY27/ppt_Nov_2026.txt: p.20 | 2026-11-13 | ok | Copied from order_book_gw (same item); customer mix on p.20 |
| PREMIERENE | eligible | Q2 FY27 | 10,729 | MW | not stated |  | PREMIERENE/screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-04 | ok | same item as order_book_mw (K11); figure and page copied |
| SAATVIKGL | eligible | H1 FY27 | 6.68 | GW | not stated |  | SAATVIKGL/screener/Q2FY27/ppt_Nov_2026.txt: p.17 | 2026-11-05 | ok | Confirmed order book as on 30-Sep-26, printed as about 110% of installed module capacity |
| SUZLON | eligible | Q2 FY27 | 6,009 | MW | company |  | SUZLON/broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374: p.3 | 2026-10-29 | ok | same as profile kpi order_book_mw (30 Sep 2026); customer mix 78% PSU and C&I per p.1 |
| SWSOLAR | override (banner) | 30 Sep 2026 | 12,481 | Rs Cr | not stated |  | SWSOLAR/screener/Q2FY27/ppt_Oct_2026.txt: p.20 | 2026-10-15 | ok | UOV at 30 Sep 2026; concall Pos summary says up about 34% YoY (no page) |
| VIKRAMSOLR | eligible | Q2 FY27 | 8.2 | GW | not stated |  | VIKRAMSOLR/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11-15 | ok | same as profile kpi order_book_gw (30 Sep 2026); p.8 also prints up 4% QoQ |
| WAAREEENER | eligible | as on 26 Oct 2026 | ~59,200 | Rs cr | consolidated |  | WAAREEENER/screener/Q2FY27/ppt_Nov_2026.txt: p.6 | 2026-10-28 | ok | Copied from order_book_cr (same item) |

**receivable_days**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| EMMVEE | eligible | H1 FY27 | 8,194 | INR mn | not stated |  | EMMVEE/screener/Q2FY27/ppt_Oct_2026.txt: p.31 | 2026-10-14 | definition_changed | H1 balance sheet trade receivables amount, not debtor days |
| INOXGREEN | override (banner) | 30-Sep-26 | 222 | Rs cr | consolidated |  | INOXGREEN/screener/Q2FY27/ppt_Nov_2026.txt: p.25 | 2026-11-13 | ok | Trade receivables at 30-Sep-26 (31-Mar-26: 166); debtor days not printed for IGESL |
| INOXWIND | eligible | Q2 FY27 | 4,225 | Rs cr | consolidated |  | INOXWIND/screener/Q2FY27/ppt_Nov_2026.txt: p.29 | 2026-11-13 | definition_changed | Trade receivables at Sep-26 (Mar-26 4,250); debtor days not printed. Call target: below 150 days by  |
| PREMIERENE | eligible | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; no debtor days; net working capital days 113 (p.30, nwc_days) is a differ |
| SAATVIKGL | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall |
| SUZLON | eligible | FY26A | 111 | days | not stated |  | SUZLON/broker/Q2FY27/Main_SUZLON_Q2FY27_cb62535b74bc374: p.6 | 2026-10-29 | definition_changed | period differs: debtor days printed for FY26A only (not Q2 FY27); concall says receivable days rose  |
| SWSOLAR | override (banner) | 30 Sep 2026 | 176 | days | consolidated |  | SWSOLAR/screener/Q2FY27/ppt_Oct_2026.txt: p.23 | 2026-10-15 | ok | March 2026: 138 days |
| VIKRAMSOLR | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall; no receivable days or debtor figure printed |
| WAAREEENER | eligible | Q2 FY27 |  |  | not stated |  |  |  | not_disclosed | searched deck and concall |

### Workbook 2: peer quarterly P&L (`renewable_equipment/peer_pnl.csv`, 72 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| EMMVEE | eligible | 1131.0 | 1152.0 | 1739.0 | 1556.0 | 1576.0 | +39.3% |
| INOXGREEN | override | 82.0 | 78.0 | 69.0 | 43.0 | 89.0 | +8.5% |
| INOXWIND | eligible | 1119.0 | 1207.0 | 1244.0 | 814.0 | 1354.0 | +21.0% |
| PREMIERENE | eligible | 1837.0 | 1936.0 | 2230.0 | 2463.0 | 2632.0 | +43.3% |
| SAATVIKGL | eligible | 768.0 | 1257.0 | 1608.0 | 511.0 | 903.0 | +17.6% |
| SUZLON | eligible | 3871.0 | 4236.0 | 5493.0 | 3829.0 | 4876.0 | +26.0% |
| SWSOLAR | override | 1749.0 | 2092.0 | 1946.0 | 1590.0 | 1528.0 | -12.6% |
| VIKRAMSOLR | eligible | 1109.91 | 1105.95 | 1452.82 | 1563.09 | 1077.42 | -2.9% |
| WAAREEENER | eligible | 6066.0 | 7565.0 | 8480.0 | 7932.0 | 7518.0 | +23.9% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| EMMVEE | eligible | 35.3 | 35.9 | 32.8 | 35.2 | 35.3 | +0.0 |
| INOXGREEN | override | 6.1 | 24.4 | -4.3 | -2.3 | 40.4 | +34.3 |
| INOXWIND | eligible | 20.4 | 23.4 | 16.1 | 18.7 | 15.1 | -5.3 |
| PREMIERENE | eligible | 30.5 | 30.6 | 30.3 | 29.0 | 28.0 | -2.5 |
| SAATVIKGL | eligible | 14.1 | 12.0 | 6.7 | 6.7 | 4.9 | -9.2 |
| SUZLON | eligible | 18.6 | 17.4 | 17.5 | 15.5 | 14.8 | -3.8 |
| SWSOLAR | override | 0.2 | 3.2 | 7.5 | 5.0 | 3.7 | +3.5 |
| VIKRAMSOLR | eligible | 21.2 | 18.5 | 16.1 | 8.1 | 9.4 | -11.8 |
| WAAREEENER | eligible | 23.2 | 25.5 | 18.6 | 18.2 | 17.8 | -5.4 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| EMMVEE | eligible | 238.0 | 264.0 | 392.0 | 380.0 | 382.0 | +60.5% |
| INOXGREEN | override | 28.0 | 25.0 | 28.0 | 41.0 | 44.0 | +57.1% |
| INOXWIND | eligible | 121.0 | 127.0 | 106.0 | 64.0 | 69.0 | -43.0% |
| PREMIERENE | eligible | 353.0 | 392.0 | 457.0 | 472.0 | 462.0 | +30.9% |
| SAATVIKGL | eligible | 83.0 | 97.0 | 60.0 | 5.0 | 20.0 | -75.9% |
| SUZLON | eligible | 1279.0 | 445.0 | 1114.0 | 305.0 | 394.0 | -69.2% |
| SWSOLAR | override | -478.0 | 2.0 | 142.0 | 53.0 | 17.0 |  |
| VIKRAMSOLR | eligible | 128.49 | 98.15 | 110.42 | 19.78 | 5.93 | -95.4% |
| WAAREEENER | eligible | 878.0 | 1107.0 | 1126.0 | 892.0 | 754.0 | -14.1% |

### Workbook 3: valuation (`renewable_equipment/valuation.csv`, 143 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EMMVEE | eligible | 18865.0 | 13.1 | 13.3007 | 56.58 | 4.319 | 5.1056 | n/m out | -23.6 | 18841.4 | 1438.7 | 14.5 |
| INOXGREEN | override | 4631.2 | 189.08 | 33.7104 | 217.42 | 6.871 | 2.7114 | n/m out | -523.1 | 4108.1 | 21.7 | 26.0121 |
| INOXWIND | eligible | 9289.3 | 14.61 | 29.94 | n/m out | n/m out | 1.4554 | n/m out | 833.2 | 10122.5 | 692.8 | 26.0121 |
| PREMIERENE | eligible | 37745.6 | 20.21 | 21.3298 | 70.23 | 3.323 | 8.7623 | n/m out | 1213.9 | 38959.5 | 1927.5 | 14.5 |
| SAATVIKGL | eligible | 5266.6 | 11.18 | 23.4905 | 37.05 | 1.686 | 3.8695 | n/m out | 609.1 | 5875.7 | 525.5 | 14.5 |
| SUZLON | eligible | 50381.4 | 17.49 | 22.3025 | 43.53 | 1.889 | 5.3237 | n/m out | -1131.5 | 49249.9 | 2816.1 | 26.0121 |
| SWSOLAR | override | 3859.3 | n/m out | 18.8028 | n/m out | n/m out | 5.9396 | n/m out | -143.1 | 3716.2 | n/m out | 26.0121 |
| UTLSOLAR | blocked | 9122.6 | 21.57 | 25.0423 | 81.12 | 3.197 | 7.1642 | n/m out | 358.7 | 9481.3 | 439.6 | 26.0121 |
| VIKRAMSOLR | eligible | 5084.6 | 5.69 | 21.7029 | 38.71 | 1.779 | 1.6051 | n/m out | -611.7 | 4472.9 | 786.8 | 14.5 |
| WAAREEENER | eligible | 69962.6 | 14.17 | 18.9475 | 45.97 | 2.616 | 4.8459 | n/m out | -4271.4 | 65691.2 | 4634.6 | 14.5 |
| **min** | | 3859.3 | 5.69 | 13.3 | 37.05 | 1.69 | 1.46 |  | -4271.4 | 3716.2 | 21.7 | 14.5 |
| **median** | | 9205.95 | 14.61 | 22.0 | 51.27 | 2.91 | 4.98 |  | -83.35 | 9801.9 | 786.8 | 20.26 |
| **max** | | 69962.6 | 189.08 | 33.71 | 217.42 | 6.87 | 8.76 |  | 1213.9 | 65691.2 | 4634.6 | 26.01 |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: FY26 (fallback: no 4 consecutive quarter / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield:  /  / ; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: FY26 (fallback: no 4 consecutive quarter / stock_master.csv operating_profit_2026 / 1e7 / 2026-03-31; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`renewable_equipment/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| MNRE capacity additions |  |  |  |  |  |  | to fetch |
| ALMM list changes |  |  |  |  |  |  | to fetch |
| module/cell price trend |  |  |  |  |  |  | to fetch |
| US/EU trade actions on solar |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`renewable_equipment/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/renewable_equipment.m |  | Domestic demand from tenders, ALMM and duty changes, US tariffs and credits, global module prices, industry capacity additions. Phase read (proposed): peak when margins sit above management's own 'normalised' level, industry capacity is rising fast and the P/E is low on earnings far above the 5-year average. Policy dependence is the first question (config nudge). |
| Current reading |  | config/subsector_notes/infra/renewable_equipment.m |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 15.1 % (n=9, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 20.4 % (n=9, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 21.0 % (n=9, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | -28.5 % (n=8, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`renewable_equipment/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/renewable_equipment/renewable_equipment_workbook.xlsx` (do not read it; it is the same data).

## 3. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)

