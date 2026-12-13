# Sub-sector pack: Infra Tracker (SCTR_0005) / review group `ports_airports`, Q2FY27 (cycle 2026Q4)

Built 2026-12-12 by `rebal.py subsector-pack` from frozen files. Sub-sectors: ports, airports. Holdings in this group: ADANIPORTS, JSWINFRA. Universe names: 4.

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
| ADANIPORTS | held | Q2 FY27 | 18 | million metric | not stated |  | ADANIPORTS/concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea237 | 2026-11-02 | ok | completed 18 million metric ton expansion at Paradip; No year-ago or prior-quarter capacity addition |
| JSWINFRA | held | Q2 FY27 |  |  |  |  |  |  | not_disclosed | searched deck and concall; no Q2 MTPA addition printed (operational 186 mtpa on p.7) |
| GPPL | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-05 | not_disclosed | No MTPA figure; liquid berth and NYK PDI capacity given in other units (see G06, G10); searched deck |

**cargo_volume**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPORTS | held | Q2 FY27 |  | as printed | not stated |  |  | 2026-11-02 | not_disclosed | searched broker and concall; no Q2 cargo volume in MMT, concall gives trend only |
| JSWINFRA | held | Q2 FY27 | 29.4 | MT | not stated |  | JSWINFRA/screener/Q2FY27/ppt_Nov_2026.txt: p.21 | 2026-11-13 | ok | total cargo incl. overseas; India operations +8% YoY; py is Total Cargo Handled row p35; India-only  |
| GPPL | eligible | Q2 FY27 |  |  |  |  |  | 2026-11-04 | not_disclosed | No total cargo figure in deck or transcript; segment volumes in container_teu, dry_bulk_mt, liquid_m |

**ebitda_margin_per_tonne**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPORTS | held | Q2 FY27 | 72.5% | as printed | not stated |  | ADANIPORTS/concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea237 | 2026-11-02 | ok | domestic port EBITDA margin; no per-tonne figure printed; Summary gives 72.5% only; no year-ago or p |
| JSWINFRA | held | Q2 FY27 | 49.4% | % | not stated |  | JSWINFRA/screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-11-13 | ok | ports operating EBITDA margin excl. other income; Rs 594 cr on revenue Rs 1,202 cr; no per-tonne fig |
| GPPL | eligible | Q2 FY27 | 62% | % | not stated |  | GPPL/screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11-04 | ok | EBITDA margin only; per-tonne figure not printed |

**net_debt_to_ebitda**

| ticker | status | period | value | unit | basis | guidance (for) | source: page | date | row status | note |
|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPORTS | held | not stated | 1.8 | x | not stated |  | ADANIPORTS/concall/Q2FY27/Pos_ADANIPORTS_Q2FY27_6aea237 | 2026-11-02 | ok | bullet: over the past two years; No year-ago or prior-quarter leverage printed; 2.5x is a target; br |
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

### Workbook 3: valuation (`ports/valuation.csv`, 99 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: none.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ADANIPORTS | held | 427154.0 | 19.25 | 31.351 | 45.27 | 1.489 | 4.4437 | 0.39 | 51495.5 | 478649.5 | 24866.0 | 21.0603 |
| JSWINFRA | held | 82926.0 | 31.63 | 57.51 | 66.93 | 1.261 | 7.6236 | 0.26 | 4406.0 | 87332.0 | 2761.0 | 21.0603 |
| GPPL | eligible | 8254.7 | 12.32 | 14.9897 | 22.68 | 1.513 | 3.4561 | n/m out | -818.1 | 7436.6 | 603.7 | 21.0603 |
| **median (all in range)** | | 82926.0 | 19.25 | 31.35 | 45.27 | 1.49 | 4.44 | 0.33 | 4406.0 | 87332.0 | 2761.0 | 21.06 |
| **trimmed min** | | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=2) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) |
| **trimmed max** | | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=2) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) | too few peers (n=3) |
| **full min** | | 8254.7 | 12.32 | 14.99 | 22.68 | 1.26 | 3.46 | 0.26 | -818.1 | 7436.6 | 603.7 | 21.06 |
| **full max** | | 427154.0 | 31.63 | 57.51 | 66.93 | 1.51 | 7.62 | 0.39 | 51495.5 | 478649.5 | 24866.0 | 21.06 |
| **outlier tickers** | | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) | too few peers (n=0) |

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

### Workbook 3: valuation (`airports/valuation.csv`, 77 rows)

Valuation context only: never a mark and never a ranking input (show it beside the fundamentals ranking). Source `valuation.csv` (<- data/valuation/valuation_metrics.csv). `out` = kept out of every range (holding company valued in parts, or status not ok); `n/m` = not meaningful; `OUTLIER` = more than 1.5 x IQR beyond the quartiles of the range: still in the full min-max, left out of the trimmed min-max, never deleted. Ranges with fewer than 5 peers are not trimmed (`too few peers`). Holding companies shown but outside every range: GMRAIRPORT.

| ticker | status | mcap_cr | ev_ebitda_ttm | pe_ltm | pe_on_5y_avg_eps | ltm_vs_5y_avg_eps | pb | dividend_yield | net_debt_cr | ev_cr | ebitda_ttm_cr | pe_median |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GMRAIRPORT | override | 109754.7 out | 35.77 out | 219.3779 out | n/m out | n/m out | n/m out | n/m out | 35737.2 out | 145491.9 out | 4067.2 out | 21.0603 out |
| **median (all in range)** | |  |  |  |  |  |  |  |  |  |  |  |
| **trimmed min** | |  |  |  |  |  |  |  |  |  |  |  |
| **trimmed max** | |  |  |  |  |  |  |  |  |  |  |  |
| **full min** | |  |  |  |  |  |  |  |  |  |  |  |
| **full max** | |  |  |  |  |  |  |  |  |  |  |  |
| **outlier tickers** | |  |  |  |  |  |  |  |  |  |  |  |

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

### ADANIPORTS (`cycles/2026Q4/cards/ADANIPORTS.md`, `ADANIPORTS.json`)

Checker verdict: **pass** (0 issues; `checks/ADANIPORTS.json`).

# Adani Ports and Special Economic Zone Ltd (ADANIPORTS): infra HOLD

**Thesis (one line):** Largest Indian port platform: volume x tariff domestic ports at a 72.5% EBITDA margin fund capacity toward 1 bn tonnes a year by FY31, with Colombo and the pending Evos BV deal adding earnings, on a balance sheet that has to stay under the 2.5x net debt / EBITDA ceiling (proposed, setup quarter).
**Quarter in one line:** Numbers and guidance both moved up: consolidated revenue Rs 11,340 cr, +23.7% YoY (d, vs py 9,167), EBITDA Rs 6,807 cr, FY27 revenue and EBITDA guides each raised by Rs 1,000 cr; since results, the news is the debt-funded Evos BV deal (EV EUR 2.56 bn, announced 2026-11-05) and the Karanja terminal buy (completed per broker 2026-12-06), not new operating data.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 (cut-off 1) | 1 (1 = not on list) | 1 (1 = not under ASM) | 1 (1 = not under GSM) | 1 | none reported (blank) | 1 | 1 |

Values vs cut-off (pack s.1): % days Rs 10 lakh < 25% of day's value 91.5254 (>= 90); Rs 10 lakh as % of average daily traded value 0.0194 (< 20); as % of least-traded day 0.0638 (< 50); liquidity overall 1 (1); promoter pledge n/a (< 39.4469); total pledged n/a (< 17.1442); MF holding 4.9466% (>= 2.5); default probability (SDP) 0.0319 (< 0.2). All pass; no dedicated review. Workbook fail comment is blank. Average traded value Rs 516.2 cr a day.

### KPI marks (ports; against the company's own guidance and trend)
Marks use the company's own guidance and trend (value vs py, pq, pye in section B; where B has none, the Q1 FY27 summary or the printed YoY growth, each named). Percent changes are (d) = plain ratios of the cited numbers. No Q2FY27 deck is posted, so every number is from the concall summaries (which carry no page numbers; the file is cited), the screener quarterly table, or the DB / workbook. Core ports KPIs first (pack s.10):

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py / pye, from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| Cargo volume (cargo_volume) | yes | n/d | No Q2 FY27 MMT figure (row status not_disclosed) | No guidance and no py / pq / pye in B. Context only, not a mark: concall summary says domestic volume growth 'was running in double digits by October 28'; news items give monthly cargo (Oct-26 51 MMT, +27% YoY; Nov-26 50 MMT, +22%; 8M FY27 381 MMT, +17%; pack s.8, 2026-11-02 and 2026-12-02) | B row cargo_volume (not_disclosed, 2026-11-02); pack s.4; pack s.8 |
| Capacity additions (capacity_additions) | yes | A | 18 million metric tonnes (Paradip expansion completed), Q2 FY27 | Guidance: 1 bn tonnes per year by FY31, 'potentially reach the 1 billion capacity target slightly ahead of 2031 if execution remains on track' (guidance_port_capacity). py / pq not disclosed. Delivered: Paradip 18 MT. Pending: CT5 Mundra 'in the coming weeks' (not started at 2-Nov-2026). Current total capacity and the FY27 addition target are not in the pack, so progress to 1 bn cannot be sized: in line, not beating | B row capacity_additions, Pos 6aea, 2026-11-02; guidance_port_capacity |
| EBITDA margin / per tonne (domestic ports margin) (ebitda_margin_per_tonne) | yes | A | Domestic ports EBITDA margin 72.5% Q2 FY27 (no per-tonne figure printed) | pq 74% (Q1 FY27 'industry-leading 74% EBITDA margin', Q1 summary, pack s.4) so -1.5 pp (d 72.5 - 74); py not disclosed. Consolidated OPM 60% vs py 58% and pq 58% (code_opm_pct) is better. Margin guidance is 'assumption-based rather than formulaic' | B row ebitda_margin_per_tonne, Pos 6aea, 2026-11-02; pack s.4 Q1 summary; B row code_opm_pct |
| Leverage, net debt / EBITDA (net_debt_to_ebitda) | yes | G | 1.8x (reported, pre-Evos; Q2 FY27 per concall bullet and web fact 2026-10-28) | pq 1.9x (Q1 FY27, Q1 summary, pack s.4); pye 2.0x (31-Mar-2026, broker p.5); ceiling 2.5x (profile guidance, guidance_evos_leverage). Improving and well under the ceiling. Forward view is separate: pro forma 2.76x at Evos closing (row below) | B row net_debt_to_ebitda, Pos 6aea, 2026-11-02; pye broker p.5; pack s.4 Q1 summary |

Other KPIs from the stock profile:

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py / pye, from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| Consolidated revenue (also code_sales) (consolidated_revenue) | no | G | Rs 11,340 cr Q2 FY27 (up 24% per concall) | py 9,167 (Q2 FY26) +23.7% (d); pq 10,821 (Q1 FY27) +4.8% (d). FY27 guide Rs 44,000-46,000 cr (raised by Rs 1,000 cr). H1 Rs 22,161 cr (d 10,821 + 11,340) = 48.2-50.4% of the guide (d) | B rows consolidated_revenue (OverallSummary 6aea, 2026-11-02) and code_sales (quarterly.csv, 2026-12-09) |
| Consolidated EBITDA (also code_operating_profit) (consolidated_ebitda) | no | G | Rs 6,807 cr Q2 FY27, margin 60.0% (d 6,807 / 11,340) | Concall says up 23% YoY; code row py 5,340 (Q2 FY26) gives +27.5% (d): both shown, see Data gaps. pq 6,253 (Q1 FY27, screener) +8.9% (d); Q1 summary prints 6,541 for Q1 (+4.1% (d)). FY27 guide Rs 26,000-26,500 cr (raised by Rs 1,000 cr). H1 Rs 13,060 cr (d, screener) = 49.3-50.2% of the guide; Rs 13,348 cr (d, Q1 summary figure) = 50.4-51.3% | B rows consolidated_ebitda (2026-11-02), code_operating_profit (quarterly.csv, 2026-12-09); pack s.4 Q1 summary |
| Consolidated EBITDA margin (code_opm_pct) | no | G | 60% Q2 FY27 | py 58% (Q2 FY26); pq 58% (Q1 FY27) | B row code_opm_pct, quarterly.csv, 2026-12-09 |
| International ports revenue (international_revenue) | no | G | Rs 1,839 cr Q2 FY27, 16.2% of consolidated revenue (d 1,839 / 11,340) | Up 71% YoY per concall (py and pq values not printed; the printed growth is the trend basis). Colombo-led; capacity doubling 1.6 to 3.2 mn TEU is guided | B row international_revenue, Pos 6aea, 2026-11-02 |
| International ports EBITDA (international_ebitda) | no | G | Rs 878 cr Q2 FY27, margin 47.7% (d 878 / 1,839), 12.9% of consolidated EBITDA (d 878 / 6,807) | Year-ago margin 24.2% (concall), 'more than tripled' EBITDA. Guide: no entity-by-entity margin view for 1-2 more quarters; Australia 1-2% band; Haifa a drag | B row international_ebitda, Pos 6aea, 2026-11-02 |
| Domestic ports EBITDA margin (domestic_ebitda_margin) | no | A | 72.5% Q2 FY27 | pq 74% (Q1 summary, pack s.4) so -1.5 pp (d); py not disclosed. Summary says margins 'held'; the Q1 figure says it slipped a little | B row domestic_ebitda_margin, Pos 6aea, 2026-11-02; pack s.4 Q1 summary |
| Domestic ports revenue growth (domestic_revenue_growth) | no | n/d | +13% YoY Q2 FY27 | Slowest segment (consolidated +24%, logistics +21%, marine +57%, international +71%). Prior growth not printed, so the direction of growth is not testable. News (pack s.8, 2026-12-08) says domestic market-share gains slowed; context only. No basis, no grade: no guidance and py / pq / pye not disclosed in B | B row domestic_revenue_growth, Pos 6aea, 2026-11-02 |
| Logistics revenue growth (logistics_revenue_growth) | no | n/d | +21% YoY Q2 FY27 | Container volumes 'rebounded 15% sequentially' (concall Delivered list); margin guide 'around current levels'. Prior growth not printed. No basis, no grade: no guidance and py / pq / pye not disclosed in B | B row logistics_revenue_growth, Pos 6aea, 2026-11-02; pack s.4 Delivered |
| Marine revenue growth (marine_revenue_growth) | no | n/d | +57% YoY revenue; EBITDA +32% YoY (Q2 FY27) | EBITDA grew 25 pp less than revenue (d 57 - 32): margin diluted. Concall: 'Marine EBITDA margins deteriorated in July and August because vessels could not transit the Strait of Hormuz'; improving from September. Prior growth not printed. No basis, no grade: no guidance and py / pq / pye not disclosed in B | B row marine_revenue_growth, Pos 6aea and Neg 6aea, 2026-11-02 |
| Fleet (fleet_vessels) | no | n/d | 138 vessels (Q2 FY27, as stated) | py, pq, pye all 'not disclosed' in B; no guidance. No basis, no grade | B row fleet_vessels, Pos 6aea, 2026-11-02 |
| Pro forma net debt / EBITDA after Evos (pro_forma_net_debt_to_ebitda_evos) | no | A | 2.76x pro forma at closing (not yet closed) | Guide: back to the 2.5x target by end-FY27 (Plan 6aef); another bullet says 'next year' (profile flag). Above target at closing, recovery back-ended. py / pq not applicable | B row pro_forma_net_debt_to_ebitda_evos, OverallSummary 6aef, 2026-11-02; guidance_evos_leverage |
| Port capacity target (capacity_target_mntpa) | no | n/d | 1 bn tonnes per year by FY31 (target) | Forward target, no result to mark; progress is read through capacity_additions | B row capacity_target_mntpa, Pos 6aea, 2026-11-02 |

**Balance sheet and cash flow (low weight):**

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py / pye, from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| Total debt (FY-end) (code_total_debt) | no | A | Rs 63,399 cr at 31-Mar-2026 | FY25 51,454 (pack s.1) so +23.2% (d). Later dated company figure: gross debt Rs 57,717 cr at 30-Sep-2026 (web fact, freepressjournal.in 2026-10-28, context only, not a KPI value) is lower than FY-end | B row code_total_debt (DB freeze 2026-12-04); pack s.1 |
| Cash and ST investments (code_cash_st_investments) | no | A | Rs 10,927.5 cr at 30-Sep-2026 | 31-Mar-2026 Rs 11,904 cr (pack s.1) so -8.2% (d) | B row code_cash_st_investments (DB freeze 2026-12-04); pack s.1 |
| Operating cash flow FY26 (workbook) (workbook_cfo_fy26) | no | G | Rs 20,429 cr FY26 | FY25 18,533 so +10.2% (d); 1.6x FY26 net income 12,806 (d) | workbook (pack s.1), 2026-12-02 |
| Free cash flow FY26 (workbook) (workbook_fcf_fy26) | no | A | Rs 5,109 cr FY26 | FY25 10,484 so -51.3% (d): capex step-up (broker: FY26 capex 15,320 cr, FY27E 17,843 cr, broker p.5) | workbook (pack s.1), 2026-12-02; broker p.5 |

Net debt: the pack figure is Rs 51,495.5 cr at 31-Mar-2026 (debt 63,399 less cash 11,904, same date; DB freeze 2026-12-04). The later company figure is the reported 1.8x at 30-Sep-2026; web fact (freepressjournal.in, 2026-10-28, context only): gross debt Rs 57,717 cr, cash Rs 12,502 cr, which is Rs 45,215 cr net (d), lower than FY-end. Direction: down since March. The later figure is the one used for direction; the FY-end figure is the one in the valuation block.

**Profit (low weight):**

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py / pye, from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| Net profit (low weight) (code_net_profit) | no | G | Rs 3,682 cr Q2 FY27 | py 3,120 +18.0% (d); pq 3,650 +0.9% (d) | B row code_net_profit, quarterly.csv, 2026-12-09 |
| Profit before tax (code_pbt) | no | G | Rs 4,466 cr | py 3,690 +21.0% (d); pq 4,307 +3.7% (d) | B row code_pbt, quarterly.csv, 2026-12-09 |
| EPS, quarter (code_eps_quarter) | no | A | Rs 15.72 | py 14.39 +9.2% (d); pq 15.71 +0.1% (d). EPS growth is half of net profit growth (+18.0% (d)); the screener EPS series does not reconcile with net profit (see Data gaps) | B row code_eps_quarter, quarterly.csv, 2026-12-09 |
| Other income (code_other_income) | no | A | Rs 378 cr | py 837 -54.8% (d); pq 853 -55.7% (d). Share of PBT 8.5% (d 378 / 4,466) vs 22.7% a year ago (d 837 / 3,690). Screener figure (no deck posted) | B row code_other_income, quarterly.csv, 2026-12-09 |
| Depreciation (code_depreciation) | no | A | Rs 1,713 cr | py 1,264 +35.5% (d), faster than revenue +23.7% (d); pq 1,711 +0.1% (d). New assets (Colombo, NQXT) entering the base | B row code_depreciation, quarterly.csv, 2026-12-09 |
| Interest (code_interest) | no | G | Rs 1,006 cr | py 1,223 -17.7% (d); pq 1,087 -7.5% (d) | B row code_interest, quarterly.csv, 2026-12-09 |

Marks tally: R none; G on the revenue, EBITDA, international and leverage lines; A on capacity, domestic margin and growth, marine, Evos leverage, and the cost lines.

### Guidance and earnings quality
- **Guidance: raised.** Concall summary (6aea, 2026-11-02): "Management raised FY27 revenue and EBITDA guidance by INR1,000 crore each, now targeting revenue of INR44,000 crore to INR46,000 crore and EBITDA of INR26,000 crore to INR26,500 crore, and also increased FY27 capex guidance by INR3,000 crore." The prior guide was therefore Rs 43,000-45,000 cr revenue and Rs 25,000-25,500 cr EBITDA (d, less Rs 1,000 cr). Same summary: "full-year EBITDA margin guidance is assumption-based rather than formulaic" and management "warned against extrapolating quarterly results mechanically". Source disagreement on the EBITDA upper end: Rs 26,500 cr (concall summary, profile) vs Rs 27,000 cr (QS BOS, 2026-12-01; news 2026-12-08). The concall figure is used.
- **What the guide implies (d):** H1 revenue Rs 22,161 cr, +21.1% on H1 FY26 (d, 18,293). The guide needs H2 revenue of Rs 21,839-23,839 cr (d), i.e. +6.8% to +16.6% on H2 FY26 (d, 20,443). For EBITDA (screener H1 13,060), H2 needs Rs 12,940-13,440 cr (d), +9.6% to +13.8% on H2 FY26 (d, 11,806). H1 is already 48-50% of revenue and about half of EBITDA, and H2 growth needed is below the H1 run-rate, so the guide leaves room; management itself says do not extrapolate. Street is ahead of the guide: Emkay (2026-12-06) has FY27E EBITDA Rs 26,903 cr (broker p.1, 269,025 mn), 1.5% above the top of the range (d 26,903 / 26,500). Per the nudge, street ahead of guidance is a risk.
- **Misses in the last 4 quarters:** none found in the pack, which holds no earlier guidance rows. Q1 FY27 summary: capex "slightly ahead of guidance" (paraphrase, not a miss). Count of cuts: not determinable.
- **EBITDA conflict:** concall says Q2 EBITDA +23% YoY; the code row (screener py 5,340) gives +27.5% (d). Q1 FY27 EBITDA is Rs 6,541 cr in the Q1 summary and Rs 6,253 cr in screener. No deck is posted to settle it; both are shown. Q2 itself matches (6,807 in both).
- **One-offs and quality:** other income fell to Rs 378 cr from 837 (py) and 853 (pq), so profit growth is not other-income driven: PBT less other income is Rs 4,088 cr vs Rs 2,853 cr a year ago, +43.3% (d). Depreciation +35.5% (d) is above revenue growth. Interest down 17.7% (d) despite capex. Concall says Q1 container throughput was hit by manual storage and congestion (Neg 6aea); Q2 included Hormuz-related marine pressure in July-August. The concall also cautions that "some recent cargo flows linked to the Middle East crisis may not repeat" (Plan summary), which is a quality caveat on H1 volume. Net profit gap vs news: news (QS NPS, 2026-11) quotes PAT +16.5-17% YoY; screener gives +18.0% (d); no deck, screener used, gap small.
- **Profit vs cash:** FY26 operating cash flow Rs 20,429 cr = 1.6x net income Rs 12,806 cr (d), but FCF fell to Rs 5,109 cr from 10,484 (workbook). Q2 cash flow is not in the pack.
- **Net debt direction:** down since March (see the net debt note above), but Evos adds debt: financing of EUR 2.775 bn underwritten by MUFG (QS NPS, news 2026-11-26/27), with the company's pro forma 2.76x at closing against the 2.5x target. Brokers' net debt FY26 Rs 46,620 cr (d, 466,195 mn) differs from the DB Rs 51,495.5 cr; not resolved here.
- **Receivables / working capital:** not in the pack.

### Return since the last rebalance
10.9% (2026-09-16 to 2026-12-03); vs benchmark +4.2 pp; benchmark / sub-sector / stock-specific split: sub-sector 0.0 pp, stock-specific +4.2 pp (infra_tracker returns_SCTR_0005.csv, pack s.3); contribution to the portfolio 0.72 pp. Stock-specific cause: no single cause is isolated. Dated events inside the window: Q2 results and guide raise (2026-10-28; call 2026-11-02), an all-time high of Rs 1,921 intraday on 2026-11-04 with Motilal Oswal calling Q2 "steady" per the news item, and the Evos announcement on 2026-11-05 (news, pack s.8). The pack does not measure the price reaction to any of them, so no link is claimed. Workbook price context: close Rs 1,854 on 2026-12-02, 0.2% / 12.5% / 2.8% / 22.2% over 1m / 3m / 6m / 1y, 6.3% below the 52-week high.

### The story
1. **Hypothesis.** Management (concall summary, Evos call, 2026-11-02): "Management also pointed to a current ROCE of about 7% and said it could move into double digits over the next few years without incremental capex." Operating message (concall summary 6aea): domestic ports revenue +13% at a 72.5% margin, international ports "best-ever quarter", second-half supported by CT5, Colombo and Vizhinjam with "volume, revenue and cost visibility" already strong. Street: every broker in the pack is Buy: Emkay TP Rs 2,300 (previous 2,200), 2026-12-06; PL Capital TP 2,248, 2026-10-28; Motilal Oswal TP 2,130, 2026-10-23; Jefferies TP 2,180, 2026-11-20 (news); workbook shows 24 recommendations, buy ratio 1.0 (0.958 three months ago). What has to be true: CT5 starts in "the coming weeks" and fills; Colombo phase 2 doubles to 3.2 mn TEU on schedule; domestic margin holds near 72.5%; Evos closes and leverage returns to 2.5x by end-FY27.
2. **Catalysts.** CT5 Mundra start (company said "coming weeks" on 2-Nov-2026; expected before Q3 results); Q3 FY27 results by 14-Feb-2027 (regulatory deadline); Evos regulatory approvals and works-council consultation (closing date not stated); Vizhinjam Phase 2 by December 2028 (company); monthly cargo prints (Nov-26 50 MMT, +22% YoY, 2026-12-02 news); Karanja Terminal doubling 5 to 10 mntpa over about 10 years (broker, 2026-12-06).
3. **Risks, ranked.** (a) Leverage and execution on Evos: 2.76x vs 2.5x, with return "by end-FY27" in one bullet and "next year" in another; the number that shows it is reported net debt / EBITDA at year-end FY27. (b) Margin dilution: domestic 72.5% vs 74% in Q1 (d -1.5 pp) and marine EBITDA +32% vs revenue +57%. (c) Geopolitics: Haifa "stability at a depressed level rather than recovery"; Hormuz stranded 7-8 vessels in July-August. (d) Dry bulk: "Iron ore exports at Dhamra were hurt after a vessel-related incident led to an export ban". (e) Market share: news (2026-12-08) says domestic share gains slowed to 50 bp over FY24-26 from 12.8 pp in FY15-24; volume growth moderated from +27% (October) to +22% (November). (f) Group-level governance noise, kept apart from operations: SEBI settlement involving the MD and CFO (2026-09-10) and a political allegation about Mundra (2026-09-21/22) per QS.
4. **QS vs marks.** QS 5.9 (previous 7.7, 2026-09-07), capped by NNS 3 (previous 8); uncapped 7.3. By dimension: MGS 8 (8), RSS 8 (6), BOS 8 (8), BRS 8 (7), NPS 9 (9), NNS 3 (8). QS and the marks disagree: marks show no R and a raised guide, QS fell on one dimension, the governance-news cap (SEBI settlement, 2026-09-10; the settled amount about Rs 1.37 m each per QS), which our marks do not capture. They agree on operations (every QS dimension except NNS is 8 or 9).
5. **Bear case outside the marks.** (i) Debt-funded Evos at 11.7x CY25 EV/EBITDA (concall) with Evos ROCE about 7% today. (ii) Street EBITDA above the top of the guide. (iii) Capex per mntpa at Karanja Rs 2.7 bn vs Rs 1.7 bn in the Ambition 2031 roadmap (Emkay, 2026-12-06, profile break signal), and no rail link. (iv) More than 20 international M&A leads (company) point to more deals after Evos; management says it walked away from one deal that missed its return thresholds (concall Negatives). Not found in any source: Q2 cargo in MMT, current total capacity, the Evos closing date and acquisition debt.

**Profile may be stale (Karanja Terminal, KTLPL):** the fetch note says the 100% acquisition completed under IBC for about Rs 6.8 bn upfront (broker, 2026-12-06); the profile already lists KTLPL under segments and the Emkay figures. It does not change the thesis: Rs 682 cr is 0.16% of market cap (d 682.01 / 427,154) and capex of Rs 20 bn+ is spread over about 10 years; it is the 17th domestic port and adds 5 mntpa. The open points are rail connectivity and the concession extension (broker risks).

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: EV/EBITDA on TTM EBITDA; cross-checks: EV per tonne (not computed, capacity not in pack) and P/E on 5-year average EPS. Evos is shown apart and is not in the EV (not closed).
- Market cap Rs 427,154 cr (workbook, 2026-12-02); net debt Rs 51,495.5 cr (31-Mar-2026); EV Rs 478,649.5 cr (d); TTM EBITDA Rs 24,866 cr (Dec-25 to Sep-26, screener); **EV/EBITDA 19.25x**. On the later net debt (Rs 45,215 cr, web fact 2026-10-28) it is about 19.0x (d 472,369 / 24,866).
- P/E LTM 31.35x; P/E on 5-year average EPS 45.27x (mean EPS FY22-26 Rs 40.96; LTM EPS is 1.489x that mean); forward P/E 1y / 2y 28.6 / 23.5; P/B 4.44x (FY26 equity); dividend yield 0.39% (screener, 2026-12-09). Estimates in the workbook: FY1 / FY2 EPS growth 6.4% / 29.3%; FY1 revenue growth 17.5%.
- Questions the numbers raise: the Evos deal is priced at 11.7x CY25 EV/EBITDA (concall) while APSEZ itself is at 19.25x, so does the market treat the deal as accretive and the group multiple as safe even though Evos ROCE is about 7%? Why does FY1 EPS grow only 6.4% (workbook) while Q2 net profit grew 18.0% (d): is Evos interest, depreciation on Colombo, or lower other income expected to absorb it? Is a P/E of 45x on five-year average EPS asking for the 29% FY2 EPS step to arrive?
- Broker valuation (context): Emkay SOTP target Rs 2,300 on its report price of Rs 1,917 (2026-12-06); target date printed as Dec-27 on p.1 and valued on Dec-28E EBITDA on p.4 (profile flag, shown not resolved). Jefferies (news, 2026-12-08) puts the stock at about 15x one-year forward EBITDA, a different basis from the 19.25x TTM figure.
- Shareholding 2026-11-20 vs 2026-08-31: promoter 66.03% (0.00 pp), MF 4.95% (-0.29 pp), FII 15.95% (+0.37 pp); pledge none reported. Street counts above.

### Data gaps
- No Q2FY27 PPT posted (S3, screener.in): no deck segment tables, no deck check on other income, depreciation or tax; screener figures used for those lines.
- `cargo_volume` not_disclosed: core KPI marked n/d; monthly cargo is in news only (not a KPI value).
- `code_pledged_pct` not_found (blank = none reported).
- py, pq and pye "not disclosed" in B for consolidated_revenue, consolidated_ebitda, international_revenue, international_ebitda, domestic_ebitda_margin, domestic_revenue_growth, logistics_revenue_growth, marine_revenue_growth, fleet_vessels, pro_forma_net_debt_to_ebitda_evos, capacity_target_mntpa, capacity_additions, ebitda_margin_per_tonne. Trend for these comes from the printed YoY growth or the Q1 FY27 summary; for fleet_vessels and capacity_target_mntpa there was no basis (n/d). net_debt_to_ebitda has no py / pq in B; pq 1.9x comes from the Q1 summary.
- Conflicts shown, not resolved: Q2 EBITDA growth (+23% concall vs +27.5% (d) screener py); Q1 FY27 EBITDA 6,541 (Q1 summary) vs 6,253 (screener); FY27 EBITDA guide top Rs 26,500 vs 27,000 cr; FY26 net debt DB Rs 51,495.5 cr vs broker Rs 46,620 cr (d); Evos leverage target date (end-FY27 vs next year; profile flag).
- Workbook FY26 operating profit Rs 17,143 cr does not match the screener four quarters (Rs 22,641 cr (d)) or broker EBITDA (Rs 22,851 cr, p.5); the workbook OPM column is not used. Screener Q2 EPS (14.39 py) does not reconcile with net profit; EPS mark kept at A.
- Evos closing date, acquisition debt, absolute FY27 capex guide (QS BOS cites Rs 15,000-17,000 cr, 150-170bn, not in the concall file), domestic / logistics / marine segment levels, receivable days, current total capacity: not in the documents.
- Concall summary files carry no page numbers; the file name is the citation. Speakers are not identified in the summaries.

## Lens: infra
**Role:** held (start weight 6.61%). **Sub-sector:** ports (review group ports_airports).
**Theme fit:** passes the ports inclusion test on the evidence available: a port owner and operator, on the ports include list in `config/sectors/infra.yaml`, GICS Marine Ports & Services (pack s.1). The revenue share of domestic and international ports is not in the documents; international ports are 16.2% of Q2 revenue (d 1,839 / 11,340; profile, Pos 6aea). The sub-sector inclusion_test text is not written in the sector file; logistics and marine (not port assets) are the only part of the business outside the test and their levels are not in the pack.
**Rule result:** HOLD because no core KPI is R (cargo_volume n/d, capacity_additions A, ebitda_margin_per_tonne A, net_debt_to_ebitda G), no hard check fails, and no listed governance event is in the pack (the SEBI settlement of 2026-09-10 is a disclosure matter settled for about Rs 1.37 m each, not an auditor resignation, accounts order, promoter fraud or pledge invocation). **Call: HOLD**
**Why:** the guide was raised on a broad quarter, margins are 60% consolidated, and leverage is down to 1.8x with no core KPI marked R. **Main worry:** Evos takes leverage to 2.76x pro forma while the domestic margin slipped 1.5 pp (d) and group governance news is capping the QS (3 on news negatives).
**Next-quarter triggers (from break_signals):**
1. Leverage after Evos (net_debt_to_ebitda, shared yes): reported net debt / EBITDA above the 2.76x pro forma once Evos closes, or the return to 2.5x by end-FY27 dropped or moved to a later year: REVIEW, 30-May-2027 (regulatory deadline for year-end FY27 results). If this ever becomes an EXIT or HOLD-REVIEW trigger it rests on a shared KPI, so the portfolio stage can raise a D-item.
2. Domestic margin and guide (ebitda_margin_per_tonne, shared yes): Q3 FY27 domestic ports EBITDA margin below 72.5%, or the FY27 revenue guide (Rs 44,000-46,000 cr) or EBITDA guide (Rs 26,000-26,500 cr) cut: REVIEW, 14-Feb-2027 (regulatory deadline).
3. Marine margin (marine_revenue_growth, shared no): Q3 FY27 marine EBITDA growth 25 pp or more below marine revenue growth (Q2 gap 25 pp (d, 57 - 32)): REVIEW, 14-Feb-2027 (regulatory deadline).
**Thesis:** proposed (setup quarter). Drivers: (1) domestic margin and capacity delivery, CT5, Vizhinjam, Paradip (ebitda_margin_per_tonne, capacity_additions); (2) international earnings from the Colombo ramp (international_ebitda); (3) leverage path through Evos (net_debt_to_ebitda, pro_forma_net_debt_to_ebitda_evos); (4) FY27 guide delivery (consolidated_revenue, consolidated_ebitda). Kill criteria: two core KPIs R; a core KPI R for a second quarter with the related guide cut or withdrawn; leverage above 2.76x with no dated path to 2.5x; a governance event of the listed kinds.

### JSWINFRA (`cycles/2026Q4/cards/JSWINFRA.md`, `JSWINFRA.json`)

Checker verdict: **pass** (0 issues; `checks/JSWINFRA.json`).

# JSW Infrastructure Limited (JSWINFRA): infra HOLD-REVIEW

**Thesis (one line):** Volume-led port owner (186 mtpa operating, 300 mtpa roadmap by FY28) with a fast-growing rail-linked logistics arm and a net-cash balance sheet, whose operating EBITDA is guided to Rs 3,000 cr for FY27 and Rs 5,000 cr for FY28 (proposed, setup quarter).
**Quarter in one line:** Revenue +17.0% YoY (d, 1,481 vs py 1,266) and operating EBITDA +10.5% (d, 674 vs py 610) on logistics, but port EBITDA margin fell to 49.4% from 53.1%, PAT fell 11.1% (d, 328 vs py 369), Fujairah cargo went to nil, and the FY27 guides (revenue Rs 6,600 cr, EBITDA Rs 3,000 cr) now need a much stronger H2. Guidance kept (logistics margin guide raised, logistics turnover guide cut with no new figure); the price rose.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 (cut-off 1) | 1 (1 = not on list) | 1 (1 = not under ASM) | 1 (1 = not under GSM) | 1 | none reported (blank) | 1 | 1 |

Values vs cut-off (pack s.1): % days Rs 10 lakh < 25% of day's value 96.6102 (>= 90); Rs 10 lakh as % of average daily traded value 0.0908 (< 20); as % of least-traded day 0.4016 (< 50); liquidity overall 1 (1); promoter pledge n/a (< 39.4469); total pledged n/a (< 17.1442); MF holding 8.0392% (>= 2.5); default probability (SDP) 0.0532 (< 0.2). Average traded value Rs 110.07 cr/day (lookback 2026-08-31 to 2026-11-30). Fail comment is empty. All pass; no dedicated review. PSU flag 1 (not PSU).

### KPI marks (ports; against the company's own guidance and trend)
Marks use the company's own guidance and trend (section B). Percent changes and sums are (d) = plain arithmetic on the two cited numbers. Q1 FY27 and Q1 FY26 port figures are H1 minus Q2 from deck p.23. "Summary" = S3 concall summary files, 30-Oct-2026, no page numbers.

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py (section B) | Source (row period, file, page) |
|---|---|---|---|---|---|
| Cargo volume (cargo_volume) | yes | A | 29.4 MT Q2 FY27 (group, incl. overseas); India operations +8% YoY | py 28.9 (Q2 FY26) = +1.7% (d); pq not disclosed. Total cargo YoY slowed: Q1 FY27 31.1 MT vs 29.3 (d from H1 60.5/58.2 less Q2 29.4/28.9) = +6.1% (d) to +1.7% in Q2. Fujairah 0.00 vs 1.63 MT (deck p.35); India 29.4 vs 27.2 (deck p.35). H2 guide: domestic growth 8-10% YoY. Mixed, so A | B row cargo_volume, ppt p.21, p.35, 2026-11-13; guidance_h2_domestic_cargo_growth (Plan summary, no page) |
| Capacity additions (capacity_additions) | yes | n/d | not disclosed | Row status not_disclosed: no Q2 mtpa addition printed. Context only: 186 mtpa operational (deck p.7), 300 by FY28E and 400 by FY30E (deck p.13); the approved / under-construction list sums to 114.3 mtpa (deck p.13), which matches 300 - 186 = 114 (d) | B row capacity_additions not_disclosed; ppt p.7, p.13 |
| EBITDA margin / per tonne (ebitda_margin_per_tonne) | yes | R | Ports operating EBITDA margin 49.4% (Rs 594 cr on Rs 1,202 cr); no per-tonne figure printed | py 53.1% (Q2 FY26), -3.7 pp (d). Q1 FY27 49.8% (d 601/1,207) vs Q1 FY26 51.7% (d 561/1,086): worse YoY in Q1 and in Q2, two quarters running, so R. FY27 ports guide Rs 2,600 cr / Rs 5,200 cr = 50.0% (d); H1 49.6% (deck p.23), H2 needs 50.3% (d 1,405 / 2,791). Port EBITDA in rupees still rose (594 vs 585) | B row ebitda_margin_per_tonne, ppt p.23, 2026-11-13; guidance_fy27_ports_revenue_and_ebitda, ppt p.15 |
| Leverage (net_debt_to_ebitda) | yes | n/d | not disclosed for Q2 FY27 | Row not_disclosed (leverage charts on p.29 end at FY26). Context: company shows net cash Rs 1,693 cr at 30-Sep-26 (see net cash row), so net debt is below zero, not a ratio | B row net_debt_to_ebitda not_disclosed; ppt p.29, p.21 |
| Revenue (revenue_cr) | no | A | Rs 1,481 cr Q2 FY27 | py 1,266 (Q2 FY26) +17.0% (d); pq 1,445 (Q1 FY27) +2.5% (d) (screener code_sales, 2026-12-09; deck prints +17% YoY). Guide FY27 Rs 6,600 cr: H1 Rs 2,926 cr is 44.3% (d), H2 needs Rs 3,674 cr (d) = +27.9% (d) on H2 FY26 Rs 2,872 cr (d, screener Dec-25 1,350 + Mar-26 1,522). Guidance kept but back-ended into H2 | B row revenue_cr, ppt p.21, p.26, 2026-11-13; code_sales quarterly.csv; guidance_fy27_consolidated_revenue_operating, ppt p.15 |
| Operating EBITDA (operating_ebitda_cr) | no | A | Rs 674 cr Q2 FY27 | py 610 (Q2 FY26) +10.5% (d; deck prints +11%); pq 674 (Q1 FY27) flat (screener code_operating_profit). Guide FY27 Rs 3,000 cr: H1 Rs 1,348 cr is 44.9% (d), H2 needs Rs 1,652 cr (d) = +16.9% (d) on H2 FY26 Rs 1,413 cr (d, screener 644 + 769). Concall Plan says roughly Rs 2,950-3,000 cr; deck number used | B row operating_ebitda_cr, ppt p.21, p.26; code_operating_profit; guidance_fy27_consolidated_operating_ebitda, ppt p.15 |
| Net cash (net_cash_cr) | no | A | Rs 1,693 cr at 30-Sep-26 (cash and bank 8,985 less gross debt 7,292 = 1,693, d, matches deck) | Row py, pq, pye not disclosed. Trend source: Q1 FY27 summary (pack s.4) says net cash Rs 2,769 cr, so -1,076 (d) QoQ with H1 capex Rs 2,100 cr (Plan summary). Still net cash against net debt Rs 4,406 cr at 31-Mar-26 (pack C, DB FY-end): the swing follows the capital raise (see Guidance and earnings quality). Positive but falling as capex runs | B row net_cash_cr, ppt p.21, 2026-11-13; Q1 summary pack s.4 |
| RoCE (roce_pct) | no | A | 12% H1 FY27 on trailing twelve months | pye 14% (31-Mar-2026; deck p.28, chart values read in period order); py not disclosed. Down 2 pp vs year-end while net worth rose to Rs 17,587 cr from Rs 9,836 cr (+78.8%, d, deck p.26) and large capex is not yet earning | B row roce_pct, ppt p.28, 2026-11-13 |
| Port cargo (port_cargo_mt) | no | A | 29.4 MT | py 28.9 (Q2 FY26) +1.7% (d); same figure as cargo_volume | B row port_cargo_mt, ppt p.21, p.35 |
| India cargo growth (india_cargo_growth_pct) | no | A | +8% YoY Q2 FY27 (29.4 vs 27.2 MT) | H1 +10% (deck p.21); Q1 FY27 +11.2% (d: 30.9 vs 27.8 MT, from H1 60.3 / 55.0 less Q2 29.4 / 27.2); so growth slowed through the year. H2 guide 8-10%: Q2 sits at the low end | B row india_cargo_growth_pct, ppt p.21, p.22, p.35; guidance_h2_domestic_cargo_growth |
| Third-party cargo (third_party_cargo_mt) | no | A | 13.3 MT | py 13.2 (Q2 FY26) +0.8% (d; deck prints +1%): flat; third-party share 45% vs 46% in Q2 FY26 (deck p.22) | B row third_party_cargo_mt, ppt p.22 |
| JSW Group share of cargo (jsw_group_cargo_share_pct) | no | A | 55% | py 54% (Q2 FY26) +1 pp: slightly more captive. Concall summary says third-party growth waits for the Dolvi steel expansion | B row jsw_group_cargo_share_pct, ppt p.22; Neg summary |
| Logistics revenue (logistics_revenue_cr) | no | A | Rs 279 cr Q2 FY27 | py 163 (Q2 FY26) +71.2% (d; deck +72%). Guide FY27 Rs 1,400 cr: H1 Rs 517 cr is 36.9% (d), H2 needs Rs 883 cr (d) = +70.8% (d) on H1. Summary says the turnover guide was reduced (haulage charges now netted), no new figure in the pack; the deck (13-Nov, after the call) still prints 1,400. Strong YoY, back-ended guide | B row logistics_revenue_cr, ppt p.25, p.15; Plan / Overall summary |
| Logistics EBITDA margin (logistics_ebitda_margin_pct) | no | G | 28.9% (Rs 81 cr) Q2 FY27 | py 15.2% (Q2 FY26; EBITDA Rs 25 cr). FY27 margin guide raised to 28% from 24%: Q2 and H1 (29.7%, deck p.25) are above it. The lift comes partly from accounting (haulage netted), so read with care | B row logistics_ebitda_margin_pct, ppt p.25; guidance_fy27_logistics_revenue_and_ebitda |
| Rake fleet (rake_fleet) | no | G | 78 at Sep-26 quarter-end (container 25, GPWIS 19, LSFTO 34; owned 44, leased 34) | pq 42 (30-Jun-26, Overall summary); target 110 by Mar-27 (deck p.8): 32 still to add (d 110 - 78), 72 operational from Oct | B row rake_fleet, ppt p.8; guidance_rake_fleet |
| Logistics network (network_locations) | no | G | 8 terminals (Oct-26): GCT 3, ICD 3, CFS 2 | py not disclosed in B; own trend from deck p.8: 3 locations at Oct-2024, 8 at Oct-2026 (two-year view, not YoY) | B row network_locations, ppt p.8 |

**Balance sheet / cash flow (not marked individually):** net cash above; gross debt Rs 7,292 cr at 30-Sep-26 (deck p.21) vs Rs 6,899 cr at 31-Mar-26 (DB, pack s.1), +5.7% (d); cumulative capex about Rs 8,250 cr spent by Sep-26 (Rs 1,500 cr in the quarter), a further about Rs 6,000 cr committed, capex creditors about Rs 950 cr (Executed summary); FY27 capex guide Rs 5,000-6,000 cr, H1 Rs 2,100 cr, so H2 needs Rs 2,900-3,900 cr (d). FY26: operating cash flow Rs 2,022 cr, free cash flow -Rs 470 cr (workbook, pack s.1). No Q2 cash-flow statement in the pack.

**Profit (low weight):**
| KPI | shared? | Mark | This quarter | py / pq | Source |
|---|---|---|---|---|---|
| PAT (pat_cr) | no | R | Rs 328 cr | py 369 (Q2 FY26) -11.1% (d); pq 358 (Q1 FY27) -8.4% (d). Q1 FY27 358 vs Q1 FY26 390 is -8.2% (d): worse YoY two quarters running. H1 Rs 686 cr vs Rs 758 cr = -9.5% (d, deck p.26). PBT 431 vs 463 (py) and 463 (pq). EPS Rs 1.36 vs 1.72 (py) -20.9% (d), a bigger fall than PAT, consistent with the larger share count after the capital raise (share count not in pack) | B row pat_cr, ppt p.21, p.26; code_net_profit, code_pbt, code_eps_quarter (quarterly.csv, 2026-12-09) |

### Guidance and earnings quality
- **Guidance: kept, with one raise and one cut inside logistics.** Plan summary: "FY27 logistics EBITDA margin guidance was revised upward to 28% from 24% due to the accounting treatment of specialized rakes, while the overall logistics EBITDA target remains INR400 crores." Roadmap (Plan summary): "Management reaffirmed its long-term port expansion roadmap, targeting capacity growth from 186 million tonnes per annum to 300 million tonnes by FY28 and 400 million tonnes by FY30". Group EBITDA guides were reaffirmed on the Q1 call (Q1 summary, pack s.4): "they reaffirmed FY27 operating EBITDA guidance of about INR3,000 crores and FY28 guidance of about INR5,000 crores"; the deck of 13-Nov-2026 (p.15) prints the same Rs 3,000 cr and Rs 5,000 cr. The logistics turnover guide was reduced per the Overall summary, with no figure (see logistics revenue row). All dates for the call: 30-Oct-2026.
- **Misses or cuts in the last 4 quarters:** no earlier guidance rows are in the pack, so a count cannot be made. Known: the logistics turnover guide was reduced in Q2 (accounting driven, EBITDA target unchanged); port EBITDA guide per concall Plan is about Rs 2,550-2,560 cr vs the deck's Rs 2,600 cr (deck number used, gap about 2% (d), flag dropped). Q1 port EBITDA was cut by about Rs 65-70 cr by the Middle East disruption and FX (Q1 summary).
- **Back-ended H2:** revenue +27.9% (d), EBITDA +16.9% (d) vs H2 FY26 needed (marks table). Drivers management gives: rake fleet 78 to 110 by Mar-27, Jaigarh volumes improving in H2, Fujairah restart, Jatadhar berth ready March 2027. Against that: about 30-day Tuticorin shutdown in H2 (Plan summary).
- **Earnings quality, Q2 (screener, quarterly.csv, 2026-12-09, consolidated):** other income Rs 189 cr vs Rs 107 cr (py) and Rs 57 cr (pq). The deck confirms the size: total revenue H1 Rs 3,171 cr less revenue Rs 2,926 cr = Rs 245 cr (d, deck p.26) vs screener 57 + 189 = 246 (d), gap 1, flag dropped. The Overall summary says other income rose on interest from the Rs 6,400 cr of net fundraise proceeds held in mutual funds and fixed deposits until capex needs it, so it falls as the money is spent. PBT before other income is Rs 242 cr (d 431 - 189) vs Rs 356 cr (d 463 - 107), -32.0% (d). Depreciation Rs 175 cr vs Rs 149 cr (+17.4%, d). Finance cost: concall summary says Rs 108 cr vs Rs 99 cr; screener "Interest" shows Rs 257 cr (py 105, pq 102). The two do not reconcile (gap Rs 149 cr, d): screener PBT 431 = 674 + 189 - 175 - 257 (d). The deck does not print finance cost; what the extra Rs 149 cr is, is not in the pack (the summary names unrealised forex loss from rupee depreciation as a reason for lower PBT). Tax: (431 - 328) / 431 = 23.9% (d) vs (463 - 369) / 463 = 20.3% (d); the summary calls it a higher tax rate. Screener profit is above the workbook's owners' profit (Rs 328 cr vs Rs 317.92 cr), likely minority interest (pack s.2).
- **Profit vs cash:** FY26 net income Rs 1,523 cr vs operating cash flow Rs 2,022 cr, free cash flow -Rs 470 cr (workbook). TTM net income Rs 1,442 cr (workbook, 2026-12-02), 1-year TTM change -9.0% (workbook). Q2 cash flow not in pack.
- **Net debt direction:** pack C uses net debt Rs 4,406 cr at 31-Mar-26 (DB FY-end). The later company figure is used on this card: net cash Rs 1,693 cr at 30-Sep-26 (deck p.21), down from Rs 2,769 cr after Q1 (Q1 summary). The swing from FY-end is the capital raise (Q1 summary: "a completed INR7,503 crore capital raise"; Q2 summary: Rs 6,400 cr "net fundraise proceeds"; gross and net figures, not reconciled in the pack). DB cash and short-term investments Rs 7,673 cr at 30-Sep-26 vs deck cash and bank Rs 8,985 cr: different definitions, deck number used.
- **Receivables / working capital:** not disclosed in the pack (no receivable-days line for JSWINFRA).
- **One-off exposures not in profit yet:** insurance claim on the disrupted Fujairah storage stack not recognised; forensic review and the war-classification decision pending; company puts reconstruction-capex recovery ahead of loss-of-profit (Neg and Plan summaries). Not quantified in the pack.

### Return since the last rebalance
+7.6% (2026-09-16 to 2026-12-03), vs benchmark +0.9 pp, so the benchmark did +6.7% (d 7.6 - 0.9). Split (pack s.3, infra_tracker returns_SCTR_0005.csv): sub-sector +1.7 pp, stock-specific -0.8 pp (the two sum to +0.9, d). Contribution to the portfolio 0.53 pp. Stock-specific cause: no cause found. Dated events in the window: +5.14% day move reported 22-Sep-2026 (news, pack s.8); Q2 results 27-Oct-2026 with PAT -11.1% (d); two Buy notes 27 and 28-Oct-2026. The part is small and negative, and none of these is tested as its cause. Later news (Ramayapatnam award and a dredging JV, both 09-Dec-2026) falls after 03-Dec-2026.

### The story
1. **Investment hypothesis.** Management (Overall summary, 30-Oct-2026): "Management described a quarter and half-year of healthy operating progress against a volatile global backdrop"; the roadmap is 186 to 300 mtpa by FY28 and 400 mtpa by FY30, logistics fleet 110 rakes by Mar-27 (summary, speaker not identified). Street: PL Capital Buy, TP Rs 380 (previous 384 per the Q2 note; the Q1 list in the pack shows PL as Accumulate, TP 361, not reconciled), 2026-10-28, on 20x Sep'28E EV/EBITDA; Motilal Oswal Buy, TP Rs 400, 2026-10-27, on 19x FY28E EV/EBITDA; both used CMP Rs 317. Workbook: 18 recommendations, buy ratio 0.833 (unchanged from three months ago), 2026-12-02. What has to be true: FY27 EBITDA reaches about Rs 3,000 cr (H2 about Rs 1,652 cr, d), 114 mtpa of approved capacity arrives on schedule, rake fleet reaches 110, port margin recovers toward the 50% implied by the guide, Fujairah restarts.
2. **Catalysts (dated).** Fujairah: eight tanks under commissioning, operations targeted for the first week of November (Overall summary, 30-Oct-2026); no update after that is in the pack. Q3 FY27 results by 14-Feb-2027 (regulatory deadline). Rake fleet to 110 by 31-Mar-2027 (deck p.8). Slurry pipeline commissioning, Dharamtar expansion and Jatadhar berth by Mar-2027; Tuticorin Q4 FY27; Jaigarh Jun-2027; Kolkata Container Q3 FY28 (deck p.17-19). Oman bids were due mid-Nov-2026 (outcome not in pack). Keni environmental clearance: another 3-4 months from 30-Oct-2026, i.e. roughly Feb-Mar 2027 (d, Neg summary).
3. **Risks, ranked, with the number that would show it.** (a) Port margin: 49.4% Q2 and 49.6% H1; below the 50.3% H2 level the guide needs. (b) H2 back-end: revenue +27.9% and EBITDA +16.9% (d) over H2 FY26; the Q3 print shows it. (c) Fujairah: H1 EBITDA about nil, loss about Rs 16 cr, H1 cargo 0.17 MT vs 3.24 MT (deck p.35); the QS panel puts FY26 Fujairah EBITDA at about Rs 250 cr (about 9.6% of FY26 Rs 2,604 cr, d). (d) Funding and capex: FY27 capex Rs 5,000-6,000 cr, Rs 6,000 cr already committed, QS broker panel models negative free cash flow for FY27E and FY28E; net cash fell Rs 1,076 cr in a quarter (d). (e) Captive dependence: JSW Group share 55%, third-party flat at 13.3 MT. (f) Paradip iron-ore volumes (about 8 lakh tonnes stock at end-Sep, traffic refused, Neg summary). (g) Logistics accounting: haulage netting lifts margin and lowers reported revenue; PL Capital lists a change in haulage accounting as a risk.
4. **QS vs marks.** QS 7.5 (previous 8.0 at 2026-09-07): MGS 8 (8), RSS 5 (7), BOS 8 (8), BRS 7 (7), NPS 7 (9), NNS 10 (9). QS agrees with the marks on the weakness (RSS down 2 points on Fujairah, Paradip, Keni, margin and profit pressure) and on the logistics strength (MGS 8). It disagrees on tone: NNS 10 says nothing negative, while the PAT mark is R and the core margin mark is R; the news themes do not carry the profit fall (one headline calls the profit a Q2 "FY24" result, mislabelled).
5. **Bear case outside the marks; material and in no source.** (a) The market cap sits at about 31.6x EV / TTM EBITDA before any credit for capex that earns nothing yet. (b) A new Ramayapatnam Port DBFOT award on 09-Dec-2026 with a "premium of 15 billion rupees" (about Rs 1,500 cr, d; 30-year concession, Andhra Pradesh Maritime Board keeps a 12% stake; pack s.8 news): how and when the premium is paid, and whether it sits inside the Rs 30,000 cr plan, is not in any source. The Overall summary says upside such as Oman, Kolkata phase 2 and southern bids sits outside the original plan. (c) A dredging joint venture with Boskalis to buy a vessel for up to EUR 24.5 million (news, 09-Dec-2026). (d) The brokers' TPs (Rs 380 and Rs 400) are 6.6% and 12.2% above the 2-Dec price of Rs 356.50 (d), against a CMP of Rs 317 when written: much of the upside is already in the price.

**Profile may be stale (Gati Shakti Multi-Modal Cargo Terminal at Kulipalaiyam, Tamil Nadu):** the deck (13-Nov-2026, p.21) lists the LOA among the logistics wins and counts it inside the 8 facilities across 5 states; a news item of 13-Nov-2026 records a DFCCIL letter of allotment for a new cargo terminal of about 600 million rupees (d: about Rs 60 cr; whether it is the same award is not stated in either source). It adds to logistics reach and does not change the thesis. The separate 09-Dec-2026 Ramayapatnam award (bear case 5b) is new since the profile and is not part of this stale-profile note.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: EV / EBITDA TTM; cross-checks: EV per tonne (not computed: capacity is not in valuation_inputs) and P/E on 5-year average EPS. Not used: P/B as a measure (book is historic cost) and EV / EBITDA TTM as the only level (large capex under construction earns nothing in TTM EBITDA).
- Market cap Rs 82,926 cr (workbook, 2026-12-02); price Rs 356.50; -5.1% from the 52-week high; 1m / 3m / 6m / 1y +12.8% / +6.5% / +31.9% / +31.9%.
- EV / EBITDA TTM 31.63x (pack C: EV Rs 87,332 cr = market cap + FY-end net debt Rs 4,406 cr at 31-Mar-26, over TTM operating profit Rs 2,761 cr, Dec-25 to Sep-26). With the company's later dated figure, net cash Rs 1,693 cr at 30-Sep-26 (deck p.21), EV is Rs 81,233 cr (d 82,926 - 1,693) and the multiple 29.4x (d 81,233 / 2,761); this later figure is the one used in the reading below. Mixed dates: market cap 2-Dec, net cash 30-Sep.
- On the guides, same EV: 27.1x FY27E EBITDA Rs 3,000 cr (d) and 16.2x FY28E EBITDA Rs 5,000 cr (d); the FY28E guide is 66.7% above the FY27E guide (d). The brokers' targets use 19-20x FY28E / Sep'28E EBITDA.
- P/E LTM 57.51; P/E on 5-year average EPS 66.93 (mean EPS FY22-26 Rs 5.3263); forward P/E 1y / 2y 49.6 / 31.9; P/B 7.62 (market cap / FY26 equity at 31-Mar-26; the deck's net worth at 30-Sep-26 is Rs 17,587 cr after the raise, which would give a lower figure, 4.7x, d 82,926 / 17,587); dividend yield 0.26% (screener, 2026-12-09). Estimates: FY1 revenue growth 19.5%, FY1 / FY2 EPS growth 6.9% / 66.2% (workbook).
- Questions the numbers raise: at about 29x trailing EBITDA the price assumes the FY28 step to Rs 5,000 cr happens; can port margin stop falling (49.4% now, 53.1% a year ago) while the logistics mix grows? RoCE fell to 12% from 14% as the raise and capex built up; when does capex of about Rs 14,250 cr committed (cumulative spent plus ordered, Plan summary) start to earn? Logistics H1 EBITDA is Rs 153 cr, 11.3% of group H1 EBITDA (d 153 / 1,348); how much of the multiple rests on it?
- Shareholding 2026-11-20 vs 2026-08-31: promoter 74.06% (-0.08 pp), MF 8.04% (-0.69 pp), FII 12.50% (+1.26 pp); no pledge reported. Street counts above.

### Data gaps
- capacity_additions and net_debt_to_ebitda: rows not_disclosed (n/d). Capacity 183 to 186 mtpa (FY26 to Sep-26) is visible only as chart values on deck p.28, read in period order, and is not used as a mark.
- code_pledged_pct: not_found (blank = none reported).
- py / pq / pye not in section B: revenue_cr (py, pq from screener rows instead), operating_ebitda_cr (same), port_cargo_mt and cargo_volume (pq), india_cargo_growth_pct (py, pq; Q1 derived from the deck), third_party_cargo_mt, jsw_group_cargo_share_pct and logistics rows (pq), rake_fleet (py, pye), network_locations (py; Oct-2024 shown on p.8), net_cash_cr (all three; Q1 figure taken from the Q1 summary, which has no page), roce_pct (py).
- Finance cost not printed in the deck; concall summary Rs 108 cr vs screener "Interest" Rs 257 cr, unreconciled (Rs 149 cr gap, d).
- Fujairah: no update on the November restart in the pack. Oman bid outcome, Keni clearance and Paradip normalisation: no later dated facts in the pack.
- Monthly cargo prints (the sector nudge asks for the latest monthly print): none in the pack.
- ev_per_tonne not computed; sotp inputs still missing: capex spent per project. Logistics segment EBITDA is now in the deck (p.25).
- Insurance claim on the Fujairah storage stack: not quantified.
- Quarter-by-quarter guidance history (to count misses): not in the pack. Q2 cash-flow statement and receivable days: not in the pack.
- Broker TP history: PL Capital previous TP 384 in the Q2 note vs Accumulate / 361 in the Q1 list. News items 2026-10-27 label the Rs 3.18 bn quarter as "Q2 FY24" / "Q3"; the figure matches the workbook owners' profit (Rs 317.92 cr, d 3.18 bn = Rs 318 cr).
- Concall summaries carry no page numbers and the speaker is not identified.

## Lens: infra
**Role:** held (start weight 6.93%). **Sub-sector:** ports (review group ports_airports).
**Theme fit:** passes the ports inclusion test: ports are 81.2% of Q2 FY27 revenue (d 1,202 / 1,481; deck p.23, p.21) and logistics 18.8% (d 279 / 1,481; deck p.25), a rail and terminal business that connects to the ports. The sector file has no written inclusion_test for ports yet, so the revenue share is the test applied.
**Rule result:** HOLD-REVIEW because one core KPI is R (ebitda_margin_per_tonne: port margin worse YoY in Q1 and Q2 FY27, 49.4% vs 53.1% in Q2). Other core KPIs: cargo_volume A, capacity_additions n/d, net_debt_to_ebitda n/d. No hard check fails, no governance event in the pack, theme fit holds. **Call: HOLD-REVIEW**
**Why:** the revenue and logistics lines grow and the balance sheet is net cash, but the ports margin and profit are falling while the FY27 guides need a heavy H2. **Main worry:** port margin (49.4%) keeps falling while H2 needs 50.3% and PAT is down two quarters running.
**Next-quarter triggers (from break_signals):**
1. Q3 FY27 ports operating EBITDA margin below 49.4% (ebitda_margin_per_tonne, shared yes; guide implies 50.3% in H2), or the FY27 ports guide of Rs 2,600 cr cut: REVIEW, 14-Feb-2027 (regulatory deadline). If the margin mark is R again and the ports guide is cut, the rule gives EXIT.
2. Logistics H2 ramp: Q3 FY27 logistics EBITDA below Rs 124 cr (logistics_revenue_cr and logistics_ebitda_margin_pct, shared no; d 247 / 2 = 123.5, an even split of the Rs 247 cr that FY27 needs after H1 Rs 153 cr), or rake fleet below 110 at 31-Mar-2027 (rake_fleet): REVIEW, 14-Feb-2027 (regulatory deadline) for the EBITDA, 30-May-2027 (regulatory deadline) for the fleet check.
3. Q3 FY27 India cargo growth below 8% YoY (india_cargo_growth_pct, shared no; the H2 guide is 8-10%, Q2 was 8%), or third-party cargo still flat: REVIEW, 14-Feb-2027 (regulatory deadline).
**Thesis:** proposed (setup quarter). Drivers: (1) India cargo growth within the 8-10% guide (india_cargo_growth_pct, cargo_volume); (2) port margin back toward the 50% implied by the guide (ebitda_margin_per_tonne); (3) logistics ramp to Rs 400 cr EBITDA with 110 rakes (logistics_ebitda_margin_pct, rake_fleet); (4) capacity on schedule toward 300 mtpa by FY28 with net cash kept (capacity_additions, net_cash_cr). Kill criteria: port margin R again with the ports guide cut; FY27 EBITDA guide of Rs 3,000 cr cut; two core KPIs R; net cash turning to net debt while the capacity timetable slips; a governance event.

