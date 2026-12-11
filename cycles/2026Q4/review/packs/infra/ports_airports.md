# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `ports_airports`, Q2FY27 (cycle 2026Q4)

Built 2026-12-11 by `rebal.py subsector-pack` from frozen files. Sub-sectors: ports, airports. Holdings in this group: ADANIPORTS, JSWINFRA. Universe names: 4.

Benchmark Nifty 500. Returns file for context: `infra_tracker/rebalance_2026Q4/data/returns_SCTR_0005.md` (not part of this pack).

## 1. Candidate funnel for this group (stage 8, cheap rank on tier-A data; a starting point for your shortlist, not a call)

| subsector | rank_in_subsector | ticker | status | score | shortlist_default | banner |
|---|---|---|---|---|---|---|
| airports | 1 | GMRAIRPORT | override | 50.3 | True | ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.32 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09. |
| ports | 1 | GPPL | eligible | 72.6 | True |  |

## 2. Sub-sector `ports`: Ports and marine infrastructure

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `cargo_volume` (shared): Cargo volume: MMT; YoY vs the FY guide; market share
- `capacity_additions` (shared): Capacity additions: MTPA added; acquisitions
- `ebitda_margin_per_tonne` (shared): EBITDA margin / per tonne: port EBITDA margin; logistics and marine mix
- `net_debt_to_ebitda` (shared): Leverage: net debt / EBITDA

Nudge questions: Volumes are monthly. Use the latest monthly print, not just the quarter. | Group-level governance or legal news (Adani) is a separate risk from operations; keep them apart on the card.

Macro indicators listed: IPA major-port cargo monthly; India EXIM trade growth; container rates

### Sub-sector note (`config/subsector_notes/infra/ports.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Ports and marine infrastructure

Portfolio: Infra (SCTR_0005). Sub-sector id: `ports`. Cycle: 2026Q4 (setup quarter). Business type: volume_asset_owner. Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (3): ADANIPORTS, GPPL, JSWINFRA. Held in Infra: ADANIPORTS, JSWINFRA. Approved profiles: ADANIPORTS, JSWINFRA.

## 1. What it is and how it makes money
Own and run ports and terminals and earn volume x tariff, plus logistics and marine services. Source: LEARN_infra_analysis.md 3.11; profiles ADANIPORTS, JSWINFRA.

## 2. The KPIs that matter, and why
- Cargo volume (MMT) vs the FY guide and market share (config; JSW Infra `port_cargo_mt`).
- Capacity additions (MTPA) and acquisitions (config; Adani `capacity_target_mntpa`).
- EBITDA margin or per tonne, by segment (config; Adani `domestic_ebitda_margin`).
- Leverage: net debt / EBITDA (config; Adani `net_debt_to_ebitda`).

## 3. The cycle
- Drivers and phase reading: Trade growth, container rates, own capacity vs utilisation, third-party vs captive cargo, acquisitions. Phase read (proposed): expansion while volumes track the guide run-rate and new berths are on schedule; strain when utilisation is near full with no new capacity or when market share slips. Use the latest monthly print, not just the quarter (config nudge).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA (default `volume_asset_owner`).
- Cross-check: EV per unit of capacity or volume; P/E on 5-year average EPS (default). Sum of the parts for multi-segment owners (LEARN 3.11).
- What not to use, and why: P/B (book is historic cost, default).
- Adjustment from the default: Default kept.
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): 12.32x to 31.63x, median 19.25x, n=3 (ADANIPORTS, GPPL, JSWINFRA)
  - P/E on 5-year average EPS: 22.68x to 66.93x, median 45.27x, n=3 (ADANIPORTS, GPPL, JSWINFRA)
  - P/E (LTM): 14.99x to 57.51x, median 31.35x, n=3 (ADANIPORTS, GPPL, JSWINFRA)

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Cargo volume vs guide and market share; (2) EBITDA per tonne or margin; (3) Capacity on schedule vs utilisation; (4) Net debt / EBITDA.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility; keep group governance news (Adani) separate from operations on the card (config nudge).

## 6. Red flags and traps
- Growth from acquisitions while domestic growth is low.
- Captive cargo presented as market growth.
- Leverage rising after acquisitions.
- Only 3 names have values.

## 7. Hypothesis template
> [Port] grows volume [x]% against the market's [y]% at EBITDA per tonne of Rs [z]; growth needs [new capacity] on schedule because utilisation is [u]%. It breaks if monthly volumes run below the guide run-rate, market share keeps slipping, or leverage rises above [2.5x]. (LEARN 3.11 frame)

## 8. Macro to watch
- IPA major-port cargo monthly (Indian Ports Association)
- India merchandise exports and imports (Ministry of Commerce EXIM data)
- Container freight rates (Drewry WCI or equivalent; name the publisher)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- Adani Ports blended EBITDA per tonne Rs 394 to Rs 478 in two years, domestic share 27.6% (LEARN 3.11; evidence file).
- JSW Infra price rests on FY28 EBITDA of Rs 5,000 cr vs Rs 2,604 cr in FY26; third-party cargo 45% (LEARN 3.11).

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Workbook 1: members (3) and peer table of the shared KPIs (`ports/peer_table.csv`, 12 rows)

Members: ADANIPORTS (held); JSWINFRA (held); GPPL (eligible)

**capacity_additions**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPORTS | held | Q2 FY27 | 18 | million metric | not stated |  | ADANIPORTS/concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea237 | 2026-11-02 | ok | completed 18 million metric ton expansion at Paradip |
| JSWINFRA | held | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; no Q2 MTPA addition printed (operational 186 mtpa on p.7) |
| GPPL | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-05 | not_disclosed | No MTPA figure; liquid berth and NYK PDI capacity given in other units (see G06, G10); searched deck |

**cargo_volume**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPORTS | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-02 | not_disclosed | searched broker and concall; no Q2 cargo volume in MMT, concall gives trend only |
| JSWINFRA | held | Q2 FY27 | 29.4 | MT | not stated |  | JSWINFRA/screener/Q2FY27/ppt_Nov_2026.txt: p.21 | 2026-11-13 | ok | total cargo incl. overseas; India operations +8% YoY |
| GPPL | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-04 | not_disclosed | No total cargo figure in deck or transcript; segment volumes in container_teu, dry_bulk_mt, liquid_m |

**ebitda_margin_per_tonne**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPORTS | held | Q2 FY27 | 72.5% | as printed | not stated |  | ADANIPORTS/concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea237 | 2026-11-02 | ok | domestic port EBITDA margin; no per-tonne figure printed |
| JSWINFRA | held | Q2 FY27 | 49.4% | % | not stated |  | JSWINFRA/screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-11-13 | ok | ports operating EBITDA margin excl. other income; Rs 594 cr on revenue Rs 1,202 cr; no per-tonne fig |
| GPPL | eligible | Q2 FY27 | 62% | % | not stated |  | GPPL/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11-04 | ok | EBITDA margin only; per-tonne figure not printed |

**net_debt_to_ebitda**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPORTS | held | not stated | 1.8 | x | not stated |  | ADANIPORTS/concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea237 | 2026-11-02 | ok | bullet: over the past two years |
| JSWINFRA | held | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; leverage charts on p.29 end at FY26, no Q2 FY27 value |
| GPPL | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-04 | not_disclosed | No debt figure in deck or transcript; searched deck and concall |

### Workbook 2: peer quarterly P&L (`ports/peer_pnl.csv`, 24 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-09). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| ADANIPORTS | held | 9167.0 | 9705.0 | 10738.0 | 10821.0 | 11340.0 | +23.7% |
| JSWINFRA | held | 1266.0 | 1350.0 | 1522.0 | 1445.0 | 1481.0 | +17.0% |
| GPPL | eligible | 299.0 | 292.0 | 317.0 | 332.0 | 339.0 | +13.4% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| ADANIPORTS | held | 58.3 | 59.6 | 56.1 | 57.8 | 60.0 | +1.7 |
| JSWINFRA | held | 48.2 | 47.7 | 50.5 | 46.6 | 45.5 | -2.7 |
| GPPL | eligible | 59.5 | 54.8 | 70.3 | 64.5 | 62.5 | +3.0 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| ADANIPORTS | held | 3120.0 | 3043.0 | 3308.0 | 3650.0 | 3682.0 | +18.0% |
| JSWINFRA | held | 369.0 | 365.0 | 424.0 | 358.0 | 328.0 | -11.1% |
| GPPL | eligible | 161.0 | 108.0 | 142.0 | 148.0 | 153.0 | -5.0% |

### Workbook 3: valuation (`ports/valuation.csv`, 66 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPORTS | held | 427154.0 | 19.25 | 31.351 | 45.27 | 1.489 | 4.4437 | 0.39 | 51495.5 | 478649.5 | 24866.0 | 21.0603 |
| JSWINFRA | held | 82926.0 | 31.63 | 57.51 | 66.93 | 1.261 | 7.6236 | 0.26 | 4406.0 | 87332.0 | 2761.0 | 21.0603 |
| GPPL | eligible | 8254.7 | 12.32 | 14.9897 | 22.68 | 1.513 | 3.4561 | n/m out | -818.1 | 7436.6 | 603.7 | 21.0603 |
| **min** | | 8254.7 | 12.32 | 14.99 | 22.68 | 1.26 | 3.46 | 0.26 | -818.1 | 7436.6 | 603.7 | 21.06 |
| **median** | | 82926.0 | 19.25 | 31.35 | 45.27 | 1.49 | 4.44 | 0.33 | 4406.0 | 87332.0 | 2761.0 | 21.06 |
| **max** | | 427154.0 | 31.63 | 57.51 | 66.93 | 1.51 | 7.62 | 0.39 | 51495.5 | 478649.5 | 24866.0 | 21.06 |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: TTM Dec 2025..Sep 2026 / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps: workbook / stock_master.csv pe_on_5y_avg_eps / 2026-12-02; ltm_vs_5y_avg_eps: workbook / stock_master.csv ltm_vs_5y_avg_eps / 2026-12-02; pb: workbook / stock_master.csv pb_derived / 2026-12-02; dividend_yield: screener / stocks/ADANIPORTS/screener/page.html top rati / 2026-12-09; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: TTM Dec 2025..Sep 2026 / stocks/ADANIPORTS/quarterly.csv Operating Pro / 2026-09-30; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`ports/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| IPA major-port cargo monthly |  |  |  |  |  |  | to fetch |
| India EXIM trade growth |  |  |  |  |  |  | to fetch |
| container rates |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`ports/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/ports.md section 3 |  | Trade growth, container rates, own capacity vs utilisation, third-party vs captive cargo, acquisitions. Phase read (proposed): expansion while volumes track the guide run-rate and new berths are on schedule; strain when utilisation is near full with no new capacity or when market share slips. Use the latest monthly print, not just the quarter (config nudge). |
| Current reading |  | config/subsector_notes/infra/ports.md section 3 |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 60.0 % (n=3, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 58.3 % (n=3, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 17.0 % (n=3, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | -5.0 % (n=3, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`ports/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/ports/ports_workbook.xlsx` (do not read it; it is the same data).

## 3. Sub-sector `airports`: Airports

### Config (what to look at)

Mark rule (applied on the cards, not by you): {"G": "met or beat the company's own guidance, or improving YoY and QoQ", "A": "in line or mixed; helped by one-offs; guidance kept but back-ended into H2", "R": "missed or cut guidance, or worse YoY two quarters running", "note": "Marks are against the company's own guidance and trend, not peers. Profit is a low-weight mark. Valuation is context, never a mark."}

KPIs (shared = compared across peers in the peer table):

- `passenger_traffic` (shared): Passenger traffic: pax growth
- `non_aero_revenue` (shared): Non-aero revenue: growth; share
- `tariff_orders` (shared): Tariff orders: AERA orders received or pending

Nudge questions: none

Macro indicators listed: DGCA monthly domestic and international passengers

### Sub-sector note (`config/subsector_notes/infra/airports.md`; lasting; items marked proposed are not yet approved)

# Sub-sector note: Airports

Portfolio: Infra (SCTR_0005). Sub-sector id: `airports`. Cycle: 2026Q4 (setup quarter). Business type: volume_asset_owner (non-aero) with a regulated aero side (LEARN type 1). Status: proposed, for approval of the valuation method and ranking rule only.

Members: Universe (1): GMRAIRPORT. Held in Infra: none. Approved profiles: none (no member profile yet).

## 1. What it is and how it makes money
Airport operators earn aero charges set under AERA tariff orders, plus non-aero revenue (retail, real estate, parking). Aero is regulated; non-aero follows passenger volume. Source: LEARN_infra_analysis.md 3.12.

## 2. The KPIs that matter, and why
- Passenger traffic growth (config; DGCA).
- Non-aero revenue growth and share (config).
- Tariff orders: AERA orders received or pending (config).
- Net debt (LEARN 3.12).

## 3. The cycle
- Drivers and phase reading: Passenger growth, AERA control-period orders, concession terms, non-aero mix. Phase read (proposed): from traffic vs prior year and whether tariff orders are pending. Aero yield above the allowed level is clawed back in the next control period (LEARN 3.12).
- Current reading: not set: to be read from the sub-sector workbook.

## 4. Valuation
- Business-type default: see the type above (config/business_types.yaml, status proposed).
- Main method: EV/EBITDA, built as a sum of the parts (aero plus non-aero) (default `volume_asset_owner`; LEARN 3.12; proposed that the SOTP is the method).
- Cross-check: DCF at a stated cost of capital; EV per passenger (proposed).
- What not to use, and why: P/E (219x for the one name, meaningless after interest and depreciation, LEARN 3.12); P/B.
- Adjustment from the default: Method choice is large: LEARN 3.12 shows FY27E EV/EBITDA of 13.1x vs 25.2x from two brokers' methods. Always state the method (proposed).
- Normal range: current peer range (d), market cap 2-Dec-26, universe members with status ok in `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Peers include blocked and override names. Ranges are context only. Historical range: no history yet.
  - EV/EBITDA (TTM): one name only, 35.77x (GMRAIRPORT); not a range
  - P/E (LTM): one name only, 219.38x (GMRAIRPORT); not a range

## 5. Ranking and filters
- Rank on fundamentals (proposed): (1) Passenger traffic growth; (2) Non-aero revenue growth; (3) Tariff order status; (4) Net debt.
- Valuation is shown beside the ranking, never as a mark.
- Filters: Liquidity check; model eligibility (GMR Airports is an override at Dec-26). Only one name, so no ranking is possible within the sub-sector.

## 6. Red flags and traps
- Aero yield above the allowed level (claw-back).
- Method-dependent valuation.
- Single-name sub-sector.

## 7. Hypothesis template
> [Airport] grows passengers [x]% and non-aero [y]%; aero earnings follow AERA orders. It breaks if traffic slows, a tariff order cuts the allowed yield, or the claw-back is larger than modelled. (LEARN 3.12 frame)

## 8. Macro to watch
- DGCA monthly domestic and international passenger traffic
- AERA tariff orders (AERA website)

No values are given here. Add values only from a sourced print.

## 9. What changed this quarter
- Setup quarter (Dec-26).
- GMR Airports: broker FY27E EV/EBITDA 13.1x vs 25.2x depending on method (LEARN 3.12). No member profile yet.

---
Marks, wording and KPI sources follow `config/sectors/infra.yaml`. Items marked (proposed) are new judgements for the manager. No portfolio weights, buys or sells here.

### Workbook 1: members (1) and peer table of the shared KPIs (`airports/peer_table.csv`, 3 rows)

Members: GMRAIRPORT (override)

**Banners (print each, unchanged, on every line that mentions the name):**

- GMRAIRPORT: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.32 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.

**non_aero_revenue**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| GMRAIRPORT | override (banner) | Q2 FY27 | 20% | % | not stated |  | GMRAIRPORT/broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b91: p.3 | 2026-10-29 | definition_changed | DIAL only (+20% YoY, Exh 4); no consolidated non-aero revenue printed |

**passenger_traffic**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| GMRAIRPORT | override (banner) | Q2 FY27 | 1% | % | not stated |  | GMRAIRPORT/broker/Q2FY27/Main_GMRAIRPORT_Q2FY27_0c94b91: p.1 | 2026-10-29 | ok | Total yoy; LFL -3% |

**tariff_orders**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| GMRAIRPORT | override (banner) | Q2 FY27 | AERA issued a consultati |  | not stated |  | GMRAIRPORT/concall/Q2FY27/Plan_GMRAIRPORT_Q2FY27_6aecc6 | 2026-11-04 | ok | Qualitative: AERA consultation paper issued for Vizag first control period tariff order (Plan); favo |

### Workbook 2: peer quarterly P&L (`airports/peer_pnl.csv`, 8 rows)

Source: `peer_pnl.csv` (screener.in quarterly, consolidated where stated; pulled 2026-12-10). Rs crore. YoY (d) = latest vs Sep 2025, computed here.

**Revenue (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| GMRAIRPORT | override | 3670.0 | 3994.0 | 3938.0 | 3967.0 | 4100.0 | +11.7% |

**EBITDA margin (%)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | change in pp (d) |
|---|---|---|---|---|---|---|---|
| GMRAIRPORT | override | 39.4 | 42.6 | 36.7 | 36.6 | 36.1 | -3.3 |

**PAT (Rs cr)**

| ticker | status | Sep 2025 | Dec 2025 | Mar 2026 | Jun 2026 | Sep 2026 | YoY (d) |
|---|---|---|---|---|---|---|---|
| GMRAIRPORT | override | 35.0 | 174.0 | 400.0 | 148.0 | 65.0 | +85.7% |

### Workbook 3: valuation (`airports/valuation.csv`, 44 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = outside the range used for the summary rows; `n/m` = not meaningful.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GMRAIRPORT | override | 109754.7 out | 35.77 out | 219.3779 out | n/m out | n/m out | n/m out | n/m out | 35737.2 out | 145491.9 out | 4067.2 out | 21.0603 out |
| **min** | |  |  |  |  |  |  |  |  |  |  |  |
| **median** | |  |  |  |  |  |  |  |  |  |  |  |
| **max** | |  |  |  |  |  |  |  |  |  |  |  |

Basis / source / date per metric (first member row): mcap_cr: workbook / stock_master.csv mcap_scaled_in_cr / 2026-12-02; ev_ebitda_ttm: FY26 (fallback: no 4 consecutive quarter / derived: ev_cr / ebitda_ttm_cr / 2026-12-02; pe_ltm: workbook / stock_master.csv pe / 2026-12-02; pe_on_5y_avg_eps:  / stock_master.csv eps_fy22_26 / ; ltm_vs_5y_avg_eps:  / stock_master.csv eps_fy22_26 / ; pb:  /  / ; dividend_yield:  /  / ; net_debt_cr: DB FY-end / stock_master.csv net_debt_fy_cr (DB freeze 20 / 2026-03-31; ev_cr: mcap + FY-end net debt / derived: mcap_cr + net_debt_cr / 2026-12-02; ebitda_ttm_cr: FY26 (fallback: no 4 consecutive quarter / stock_master.csv operating_profit_2026 / 1e7 / 2026-03-31; pe_median: workbook / stock_master.csv pe_median / 2026-12-02

### Workbook 4: macro indicators (`airports/macro.csv`)

| indicator | value | unit | period | source | url | fetched_on | note |
|---|---|---|---|---|---|---|---|
| DGCA monthly domestic and international passengers |  |  |  |  |  |  | to fetch |

**No macro value is filled in this workbook** (rows are 'to fetch'). Do not fetch from the web; write 'macro not available' and say what the note says to watch.

### Workbook 5: cycle markers (`airports/cycle_markers.csv`)

| marker | reading | source | date | note |
|---|---|---|---|---|
| Drivers and phase reading |  | config/subsector_notes/infra/airports.md section 3 |  | Passenger growth, AERA control-period orders, concession terms, non-aero mix. Phase read (proposed): from traffic vs prior year and whether tariff orders are pending. Aero yield above the allowed level is clawed back in the next control period (LEARN 3.12). |
| Current reading |  | config/subsector_notes/infra/airports.md section 3 |  | not set: to be read from the sub-sector workbook. |
| Peer median EBITDA margin, latest quarter | 36.1 % (n=1, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median EBITDA margin, same quarter a year ago | 39.4 % (n=1, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median revenue growth YoY, latest quarter | 11.7 % (n=1, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |
| Peer median PAT growth YoY, latest quarter (members with positive PAT  | 85.7 % (n=1, Sep 2026) | peer_pnl.csv (screener.in quarterly) | 2026-12-10 | computed by code over members reporting Sep 2026 |

### Workbook 6: last quarter's view and calls (`airports/last_quarter.csv`)

| item | last_quarter_view | call | outcome | source | date | note |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  | setup quarter |

Excel copy for the manager: `cycles/2026Q4/subsectors/infra/airports/airports_workbook.xlsx` (do not read it; it is the same data).

## 4. Holding cards of this group, written in wave 1 (the only thing you read about each stock; you do not re-mark a stock)

### ADANIPORTS

Card not written yet (`cycles/2026Q4/cards/ADANIPORTS.md`). Do not mark or rank ADANIPORTS from anywhere else; say the card is missing.

### JSWINFRA

Card not written yet (`cycles/2026Q4/cards/JSWINFRA.md`). Do not mark or rank JSWINFRA from anywhere else; say the card is missing.

