# G1 universe review: Infra Tracker (SCTR_0005), cycle 2026Q4

Edit `include` in `universe_proposed.csv` (yes / no), or tell Claude the changes; then sign G1 in `approvals.yaml`.

**Proposed universe: 117 names** (79 seeds, 15 holdings, 23 new from the scan). Needs your call: 0. Left out: 53.

Scan: 66 leads triaged -> excluded 2, fits_core 26, not_relevant 24, unsure 14

**Your decisions (2026-12-08):**
- InvITs are in the Infra universe when their assets fit an Infra sub-sector (roads, transmission, renewable power).
- Winding-wire / CTC makers (copper wire for transformers and motors) do NOT count as cables_wires.
- Of the 18 unsure leads, only GRASIM, ADANIENT, GMRP&UI, RITES and WAAREERTL are checked further; the rest are left out this cycle.
- Overrides applied: 17

> **⚠ Overridden hard checks (10).** These names FAIL a hard check this cycle and are candidates only because the manager overrode the block on 2026-12-09. Every later card and page repeats this line (source: `candidate_status.csv`).
>
> - **CEIGALL** (roads): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.86 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **GMRAIRPORT** (airports): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.32 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **INOXGREEN** (renewable_equipment): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.69 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **RITES** (rail_govt): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.34 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **RVNL** (rail_govt): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.35 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **SHILCTECH** (heavy_electrical): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.10 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **STARCEMENT** (cement): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.49 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **SWSOLAR** (renewable_equipment): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.84 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **TARIL** (heavy_electrical): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.12 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **TRANSRAILL** (epc): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.08 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.

## 1. Holdings

| Ticker | Sub-sector | Rank | Candidate status | Flags |
|---|---|---|---|---|
| ADANIPORTS | ports | 16 | held |  |
| APARINDS | cables_wires | 172 | held |  |
| CGPOWER | heavy_electrical | 81 | held |  |
| ENRIN | heavy_electrical | 95 | held |  |
| INDIGRID | transmission | 448 | held |  |
| JSWINFRA | ports | 142 | held |  |
| KEI | cables_wires | 253 | held |  |
| LT | epc | 9 | held |  |
| NCC | epc | 664 | held |  |
| NTPC | power_generation | 29 | held |  |
| POLYCAB | cables_wires | 101 | held |  |
| POWERGRID | transmission | 35 | held |  |
| SIEMENS | heavy_electrical | 78 | held |  |
| TECHNOE | epc | 557 | held |  |
| ULTRACEMCO | cement | 24 | held |  |

## 2. Proposed additions from the scan (26)

| Ticker | Name | Sub-sector | Rank | Include | Candidate status | Reason | Evidence | Flags |
|---|---|---|---|---|---|---|---|---|
| PRECWIRE | Precision Wires India Ltd | cables_wires (core) | 712 | no | not in universe | Single segment is copper winding wires and continuously transposed conductors, so conductors are the largest segment. |  | hard check: mf_sdp_check_all_cap; Winding wire and CTC are inputs to transformers and motors, not power cables: manager to confirm winding wires count. MF-SDP fail (mf_shareholding_gt100 0.1165 vs cutoff 2.5). |
| KSHINTL | KSH International Ltd | cables_wires (core) | 729 | no | not in universe | Makes magnet winding wires and CTC, sold to transformer, motor and power-equipment makers; wires and conductors are the whole business. |  | Winding wire, not power cable: manager to confirm scope. New listing 2025-12-23, short history. |
| RAMRAT | Ram Ratna Wires Ltd | cables_wires (core) | 865 | no | not in universe | Winding Wires and Strips is the larger segment (enamelled copper wire); copper tubes and pipes is the second segment. |  | hard check: mf_sdp_check_all_cap; Winding wire, not power cable: manager to confirm scope. Copper tubes segment is trading and manufacturing. MF-SDP fail (0.075 vs 2.5). |
| VMARCIND | V-Marc India Ltd | cables_wires (core) | 936 | yes | BLOCKED: fails promoter_pledge_flag, mf_sdp_check_all_cap (mf_shareholding_gt100 0.00 vs cut-off 2.5; promoter_pledged 43.15 vs cut-off 39.4469; pledged_shareholding 27.99 vs cut-off 17.1442) | Manufacturer of PVC/XLPE wires and cables (LT, HT, control, solar DC); wires and cables are the main product, MCBs and geysers secondary. |  | hard check: promoter_pledge_flag; mf_sdp_check_all_cap; Promoter pledge flag (promoter_pledged 43.15 vs cutoff 39.45); MF-SDP fail. Segment share not quantified. |
| UNIVCABLES | Universal Cables Ltd | cables_wires (core) | 948 | yes | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.90 vs cut-off 2.5) | Makes XLPE, EHV, MV, LV, PVC and elastomeric cables; cables are the lead product category ahead of capacitors. |  | hard check: mf_sdp_check_all_cap; MF-SDP fail (mf_shareholding_gt100 1.8987 vs cutoff 2.5). Some turnkey cable projects. |
| GRASIM | Grasim Industries Limited | cement (core) | 44 | yes | eligible | Cement (UltraTech, consolidated) is the largest segment: Q2FY27 UltraTech revenue Rs 23,295 cr of Rs 50,105 cr consolidated revenue (~46%); UltraTech EBITDA Rs 3,832 cr. |  | Holding company (cement via UltraTech, plus VSF, chemicals, paints, financial services); UltraTech is already a seed and a holding, so Grasim is a second, diluted cement exposure. |
| WAAREERTL | Waaree Renewable Technologies Ltd | epc (core) | 669 | yes | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2) | Solar EPC for third parties is the core business: management calls solar EPC the core engine; 456 MW executed in Q2FY27; EPC + BESS order book about Rs 3,300 cr. Power-sale revenue (own plants) is not disclosed and is small relative to Rs 924 cr quarterly revenue. |  | hard check: mf_sdp_check_all_cap; Also an ai_dc seed (renewable_power_for_dc). Fails MF-SDP, so blocked as a candidate until clean. Confirm EPC share from the segment note in the Q2FY27 results filing when gap-fill runs. |
| DBL | Dilip Buildcon Limited | epc (core) | 756 | yes | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.09 vs cut-off 2.5; sdp_gt100 0.27 vs cut-off 0.2) | Highway, street and bridge EPC contractor; core business is constructing state and national highways (infra, order book driven). |  | hard check: mf_sdp_check_all_cap; MF/SDP hard check fail (sdp 0.2733 vs 0.2); also runs coal MDO mining contracts |
| LCCPROJECT | LCC Projects Ltd | epc (core) | 986 | yes | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.15 vs cut-off 2.5; liq_perc_days 74.58 vs cut-off 90) | Infra EPC contractor (irrigation, water supply, metro rail, roads, railways, dams); order book is infra and water. |  | hard check: liquidity_check_pass; mf_sdp_check_all_cap; New listing 2026-09-17, little history; liquidity days 74.6% vs cutoff 90 (liquidity flag); MF/SDP hard check fail; water-heavy mix but still EPC-core |
| ATLANTAELE | Atlanta Electricals Ltd | heavy_electrical (core) | 567 | yes | eligible | Makes power, auto, generator and furnace transformers up to 220 kV and 200 MVA, sold to utilities and industry. |  | Also flagged for agent_review in cables_wires; transformer maker, so heavy_electrical is the fit. |
| KANOHAR | Kanohar Electricals Limited | heavy_electrical (core) | 648 | yes | BLOCKED: fails liquidity_check_pass (liq_perc_days 76.27 vs cut-off 90) | Makes power, traction and distribution transformers, reactors and GIS for transmission, railways and renewables, plus substation EPC. |  | hard check: liquidity_check_pass; Transformer versus EPC revenue split not disclosed. New listing 2026-09-16. |
| VEDPOWER | Vedanta Power Limited | power_generation (core) | 503 | yes | BLOCKED: fails promoter_pledge_flag (promoter_pledged 100.00 vs cut-off 39.4469; pledged_shareholding 56.47 vs cut-off 17.1442) | Owns coal-based thermal plants of 1,980 + 1,000 + 1,200 + 600 MW; a pure power producer. |  | hard check: promoter_pledge_flag; Fails promoter_pledge_flag (promoter pledged 99.9952 vs cutoff 39.4469). New listing 2026-06-15, short history. |
| RITES | RITES Ltd | rail_govt (core) | 635 | yes | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.34 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | Government transport-infrastructure company: FY26 revenue = consultancy 54%, turnkey construction 25%, rolling-stock exports 13%, locomotive leasing 7%; rail is the core client base across all four. |  | hard check: mf_sdp_check_all_cap; Consultancy also covers highways, ports and airports; the rail share of consultancy is not split out. Fails MF-SDP (MF 2.34 vs 2.5), so blocked as a candidate until clean. |
| JNPR | Juniper Green Energy Ltd | renewable_ipp (core) | 502 | yes | BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.42 vs cut-off 0.2) | Self-described renewable IPP (wind, solar, hybrid, FDRE) operating its own projects; GICS Renewable Electricity. |  | hard check: mf_sdp_check_all_cap; New listing 2026-08-06, little history. Also does in-house EPC and power trading; confirm own-plant power sales are most of revenue. Fails mf_sdp_check_all_cap (sdp_gt100 0.4194 vs 0.2). |
| SEITINVIT | Sustainable Energy Infra Trust | renewable_ipp (core) | 957 | yes | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.00 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 23.73 vs cut-off 90) | InvIT whose stated objective is to own and operate renewable power generation assets in India. |  | hard check: liquidity_check_pass; mf_sdp_check_all_cap; InvIT: numbers from IR not workbook. Rank 957; mcap blank. Fails mf_sdp_check_all_cap and liquidity (liq_perc_days 23.7 vs 90). Confirm operating GW from the latest InvIT presentation. |
| NHIT | National Highways Infra Trust | roads (core) | 252 | yes | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 1.15 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 57.63 vs cut-off 90) | InvIT whose assets are all highway projects (Abu Road, Swaroopganj, Kota-Chittorgarh, Kurnool, Belgaum). |  | hard check: liquidity_check_pass; mf_sdp_check_all_cap; InvIT: numbers from IR, not workbook. Hard checks flagged: MF shareholding 1.15 pass, liquidity days 57.6 vs 90 cutoff, SDP nan. Mcap blank. |
| IRBIT | IRB Infrastructure Trust | roads (core) | 259 | yes | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.00 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days nan vs cut-off 90; liq_one_mil nan vs cut-off 20; liq_max nan vs cut-off 50) | Private trust that owns 10+ BOT and TOT toll-road assets (6,270 to 9,789 lane km). |  | hard check: liquidity_check_pass; mf_sdp_check_all_cap; InvIT: numbers from IR. Liquidity and SDP checks return nan, so tradability is unclear. Sponsor is IRB (a roads seed member); mcap blank. Related to IRBINVIT. |
| CUBEINVIT | Cube Highways Trust | roads (core) | 368 | yes | eligible | InvIT with 27 road and highway assets (8,819 lane km); the description also says select other infrastructure sectors. |  | InvIT: numbers from IR. SDP check nan; mcap blank. |
| VERTIS | Vertis Infrastructure Trust | roads (core) | 416 | yes | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 1.63 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 74.58 vs cut-off 90) | InvIT with 27 operating road assets (toll-operate-transfer and hybrid annuity), 8,088 lane km. |  | hard check: liquidity_check_pass; mf_sdp_check_all_cap; InvIT: numbers from IR. Hard checks flagged: liquidity days 74.6 vs 90 cutoff, MF shareholding 1.63 pass, SDP nan. Mcap blank. |
| INDUSINVIT | Indus Infra Trust | roads (core) | 666 | yes | eligible | InvIT with about eight road assets, all hybrid annuity, awarded by NHAI. |  | InvIT: numbers from IR. Tagged GICS Utilities / Power Infrastructure in the packet, but the assets are roads. SDP nan; mcap blank. |
| IRBINVIT | IRB InvIT Fund | roads (core) | 681 | yes | eligible | Listed InvIT owning six toll-road assets (BOT, TOT, HAM) across seven states. |  | InvIT: numbers from IR. Same sponsor and assets as IRBIT; check the two are not double counted. SDP nan; mcap blank. |
| RIIT | Raajmarg Infra Investment Trust | roads (core) | 709 | yes | BLOCKED: fails liquidity_check_pass (sdp_gt100 nan vs cut-off 0.2; liq_perc_days 88.14 vs cut-off 90; liq_max 61.13 vs cut-off 50) | InvIT with an initial portfolio of five toll roads in Jharkhand, Andhra Pradesh, Tamil Nadu and Karnataka. |  | hard check: liquidity_check_pass; Sub-sector is roads (transport_build group), not this group. InvIT: numbers from IR. New listing 2026-03-24. Fails liquidity (liq_max 61.1 vs 50). GICS Real Estate. |
| CITIUSINVT | Citius Transnet Investment Trust | roads (core) | 720 | yes | BLOCKED: fails liquidity_check_pass (sdp_gt100 nan vs cut-off 0.2; liq_perc_days 57.63 vs cut-off 90; liq_max 244.02 vs cut-off 50) | Transport-sector InvIT investing in transport assets 'including roads'; prop tag Roads. |  | hard check: liquidity_check_pass; Sub-sector is roads (transport_build group). InvIT: numbers from IR; confirm asset mix is mostly roads. New listing 2026-04-29. Fails liquidity (liq_max 244 vs 50). |
| CEIGALL | Ceigall India Ltd | roads (core) | 743 | yes | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.86 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | EPC and HAM contractor for elevated roads, flyovers, bridges, highways and expressways; roads and highways make up most of the listed work. |  | hard check: mf_sdp_check_all_cap; Road share of order book not verified; the Q2FY27 order book split by project type would confirm. MF shareholding check fails (1.86 vs cutoff 2.5). |
| CAPINVIT | Capital Infra Trust | roads (core) | 826 | yes | eligible | InvIT focused on operational national-highway projects held through SPVs. |  | InvIT: numbers from IR. SDP nan; mcap blank. Tagged Construction & Engineering in the packet, but it holds highways. |
| PGINVIT | Powergrid Infrastructure Investment Trust | transmission (core) | 624 | yes | eligible | InvIT owning power transmission SPVs (e.g. Vizag Transmission) that earn tariff. |  | InvIT: numbers from IR not workbook. Mcap blank. GICS shows Industrial REITs; packet description line is generic. |

## 3. Needs your call (0)

| Ticker | Name | Sub-sector | Rank | What would settle it / reason | Flags |
|---|---|---|---|---|---|

## 4. Seeds left out: over the rank cap (10); kept as boundary names, re-checked each cycle

ASHOKA (1043), DREDGECORP (1170), HEIDELBERG (1102), HGINFRA (1125), JKIL (1021), KNRCON (1085), MANGLMCEM (1146), PNCINFRA (1055), PSPPROJECT (1056), RTNPOWER (1007)

## 5. Seeds in the universe with a hard-check fail or near the cap (21): stay in the universe; blocked as candidates until clean

| Ticker | Sub-sector | Rank | Candidate status | Flags |
|---|---|---|---|---|
| AFCONS | epc | 641 | BLOCKED: fails promoter_pledge_flag (promoter_pledged 100.00 vs cut-off 39.4469; pledged_shareholding 50.17 vs cut-off 17.1442) | hard check: promoter_pledge_flag |
| AHLUCONT | epc | 997 | eligible | near the cap (997) |
| CLEANMAX | renewable_ipp | 458 | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (sdp_gt100 0.25 vs cut-off 0.2; liq_perc_days 86.44 vs cut-off 90) | hard check: liquidity_check_pass; mf_sdp_check_all_cap |
| GMRAIRPORT | airports | 111 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.32 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | hard check: mf_sdp_check_all_cap |
| INOXGREEN | renewable_equipment | 872 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.69 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | hard check: mf_sdp_check_all_cap |
| IRCON | rail_govt | 587 | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.31 vs cut-off 2.5; liq_perc_days 89.83 vs cut-off 90) | hard check: liquidity_check_pass; mf_sdp_check_all_cap |
| JPPOWER | power_generation | 634 | BLOCKED: fails promoter_pledge_flag, mf_sdp_check_all_cap (mf_shareholding_gt100 0.50 vs cut-off 2.5; promoter_pledged 79.20 vs cut-off 39.4469; pledged_shareholding 19.01 vs cut-off 17.1442) | hard check: promoter_pledge_flag; mf_sdp_check_all_cap |
| JSWENERGY | power_generation | 129 | BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.27 vs cut-off 0.2) | hard check: mf_sdp_check_all_cap |
| JWL | rail_govt | 638 | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.77 vs cut-off 2.5; sdp_gt100 0.24 vs cut-off 0.2) | hard check: mf_sdp_check_all_cap |
| KPIGREEN | renewable_ipp | 774 | BLOCKED: fails promoter_pledge_flag, mf_sdp_check_all_cap (mf_shareholding_gt100 0.14 vs cut-off 2.5; sdp_gt100 0.56 vs cut-off 0.2; promoter_pledged 44.74 vs cut-off 39.4469; pledged_shareholding 22.11 vs cut-off 17.1442) | hard check: promoter_pledge_flag; mf_sdp_check_all_cap |
| NTPCGREEN | renewable_ipp | 165 | BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.22 vs cut-off 0.2) | hard check: mf_sdp_check_all_cap |
| RPOWER | power_generation | 704 | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.54 vs cut-off 2.5; sdp_gt100 0.26 vs cut-off 0.2) | hard check: mf_sdp_check_all_cap |
| RVNL | rail_govt | 245 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.35 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | hard check: mf_sdp_check_all_cap |
| SHILCTECH | heavy_electrical | 991 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.10 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | near the cap (991); hard check: mf_sdp_check_all_cap |
| SJVN | power_generation | 363 | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.92 vs cut-off 2.5; sdp_gt100 0.29 vs cut-off 0.2) | hard check: mf_sdp_check_all_cap |
| SKIPPER | epc | 767 | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 2.06 vs cut-off 2.5; liq_perc_days 88.14 vs cut-off 90) | hard check: liquidity_check_pass; mf_sdp_check_all_cap |
| STARCEMENT | cement | 723 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 2.49 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | hard check: mf_sdp_check_all_cap |
| SWSOLAR | renewable_equipment | 947 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.84 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | hard check: mf_sdp_check_all_cap |
| TARIL | heavy_electrical | 631 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.12 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | hard check: mf_sdp_check_all_cap |
| TRANSRAILL | epc | 798 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.08 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | hard check: mf_sdp_check_all_cap |
| UTLSOLAR | renewable_equipment | 627 | BLOCKED: fails liquidity_check_pass (liq_perc_days 89.83 vs cut-off 90) | hard check: liquidity_check_pass |

## 5b. Failing a hard check (36 of 117): blocked as candidates unless you override by name (10 overridden, 26 blocked)

Rule (confirmed 2026-12-08): any failed hard check blocks a candidate. Checks are re-read from each quarter's workbook, so a name that comes clean is a candidate again automatically. Overrides (`candidate_overrides` in `g1_decisions.yaml`) hold for this cycle only; the failed check stays on the card.

| Ticker | Sub-sector | Source | Status | Failed check: value vs cut-off |
|---|---|---|---|---|
| GMRAIRPORT | airports | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 2.32 vs cut-off 2.5 |
| STARCEMENT | cement | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 2.49 vs cut-off 2.5 |
| TRANSRAILL | epc | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 0.08 vs cut-off 2.5 |
| SHILCTECH | heavy_electrical | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 0.10 vs cut-off 2.5 |
| TARIL | heavy_electrical | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 1.12 vs cut-off 2.5 |
| RITES | rail_govt | lead:fits_core | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 2.34 vs cut-off 2.5 |
| RVNL | rail_govt | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 0.35 vs cut-off 2.5 |
| INOXGREEN | renewable_equipment | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 1.69 vs cut-off 2.5 |
| SWSOLAR | renewable_equipment | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 0.84 vs cut-off 2.5 |
| CEIGALL | roads | lead:fits_core | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 1.86 vs cut-off 2.5 |
| UNIVCABLES | cables_wires | lead:fits_core | blocked | mf_shareholding_gt100 1.90 vs cut-off 2.5 |
| VMARCIND | cables_wires | lead:fits_core | blocked | mf_shareholding_gt100 0.00 vs cut-off 2.5; promoter_pledged 43.15 vs cut-off 39.4469; pledged_shareholding 27.99 vs cut-off 17.1442 |
| AFCONS | epc | seed | blocked | promoter_pledged 100.00 vs cut-off 39.4469; pledged_shareholding 50.17 vs cut-off 17.1442 |
| DBL | epc | lead:fits_core | blocked | mf_shareholding_gt100 2.09 vs cut-off 2.5; sdp_gt100 0.27 vs cut-off 0.2 |
| LCCPROJECT | epc | lead:fits_core | blocked | mf_shareholding_gt100 0.15 vs cut-off 2.5; liq_perc_days 74.58 vs cut-off 90 |
| SKIPPER | epc | seed | blocked | mf_shareholding_gt100 2.06 vs cut-off 2.5; liq_perc_days 88.14 vs cut-off 90 |
| WAAREERTL | epc | lead:fits_core | blocked | mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2 |
| KANOHAR | heavy_electrical | lead:fits_core | blocked | liq_perc_days 76.27 vs cut-off 90 |
| JPPOWER | power_generation | seed | blocked | mf_shareholding_gt100 0.50 vs cut-off 2.5; promoter_pledged 79.20 vs cut-off 39.4469; pledged_shareholding 19.01 vs cut-off 17.1442 |
| JSWENERGY | power_generation | seed | blocked | sdp_gt100 0.27 vs cut-off 0.2 |
| RPOWER | power_generation | seed | blocked | mf_shareholding_gt100 0.54 vs cut-off 2.5; sdp_gt100 0.26 vs cut-off 0.2 |
| SJVN | power_generation | seed | blocked | mf_shareholding_gt100 0.92 vs cut-off 2.5; sdp_gt100 0.29 vs cut-off 0.2 |
| VEDPOWER | power_generation | lead:fits_core | blocked | promoter_pledged 100.00 vs cut-off 39.4469; pledged_shareholding 56.47 vs cut-off 17.1442 |
| IRCON | rail_govt | seed | blocked | mf_shareholding_gt100 0.31 vs cut-off 2.5; liq_perc_days 89.83 vs cut-off 90 |
| JWL | rail_govt | seed | blocked | mf_shareholding_gt100 0.77 vs cut-off 2.5; sdp_gt100 0.24 vs cut-off 0.2 |
| UTLSOLAR | renewable_equipment | seed | blocked | liq_perc_days 89.83 vs cut-off 90 |
| CLEANMAX | renewable_ipp | seed | blocked | sdp_gt100 0.25 vs cut-off 0.2; liq_perc_days 86.44 vs cut-off 90 |
| JNPR | renewable_ipp | lead:fits_core | blocked | sdp_gt100 0.42 vs cut-off 0.2 |
| KPIGREEN | renewable_ipp | seed | blocked | mf_shareholding_gt100 0.14 vs cut-off 2.5; sdp_gt100 0.56 vs cut-off 0.2; promoter_pledged 44.74 vs cut-off 39.4469; pledged_shareholding 22.11 vs cut-off 17.1442 |
| NTPCGREEN | renewable_ipp | seed | blocked | sdp_gt100 0.22 vs cut-off 0.2 |
| SEITINVIT | renewable_ipp | lead:fits_core | blocked | mf_shareholding_gt100 0.00 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 23.73 vs cut-off 90 |
| CITIUSINVT | roads | lead:fits_core | blocked | sdp_gt100 nan vs cut-off 0.2; liq_perc_days 57.63 vs cut-off 90; liq_max 244.02 vs cut-off 50 |
| IRBIT | roads | lead:fits_core | blocked | mf_shareholding_gt100 0.00 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days nan vs cut-off 90; liq_one_mil nan vs cut-off 20; liq_max nan vs cut-off 50 |
| NHIT | roads | lead:fits_core | blocked | mf_shareholding_gt100 1.15 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 57.63 vs cut-off 90 |
| RIIT | roads | lead:fits_core | blocked | sdp_gt100 nan vs cut-off 0.2; liq_perc_days 88.14 vs cut-off 90; liq_max 61.13 vs cut-off 50 |
| VERTIS | roads | lead:fits_core | blocked | mf_shareholding_gt100 1.63 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 74.58 vs cut-off 90 |

## 6. Leads rejected (26)

DHOOTTRANS (Makes auto and EV wiring harnesses; the cables_wires test excludes auto harnesses.); HFCL (Telecom equipment and optical fibre cable maker; cables are one part of Telecom Products, ); USHAMART (Steel wire rope and specialty steel maker; cable lines are small side products, core is st); TEMPSENS (Temperature sensors, heating and furnaces; thermocouple wires are a sensor accessory, not ); VISL (Integrated iron ore and steel producer; cement is a minor by-product line, not the largest); STEAMHOUSE (Sells steam and nitrogen through pipelines to industrial customers; community boilers are ); EXIDEIND (Lead-acid battery maker, mostly automotive and inverter batteries; electrical equipment hi); ALKYLAMINE (Amine specialty chemicals maker; water treatment is only a customer industry.); EUREKAFORB (Consumer water purifiers, vacuum cleaners and air purifiers; household appliance maker, no); FCL (Textile and specialty chemicals; water treatment is one of many end markets.); SHAKTIPUMP (Pump and motor manufacturer (solar, submersible pumps); wastewater pumps are one product l); MAHACOAL (Coal miner; power is a customer sector and a minor subsidiary, mining is not an Infra sub-); SARDAEN (Steel and ferro alloys maker; thermal and hydro power is captive support.); GPIL (Iron ore pellets, sponge iron and billets maker; power is for captive use.); BHARTIARTL (Telecom services operator; passive infrastructure is only one B2B line, and telecom servic); TIMKEN (Bearings maker; 'power transmission' means mechanical products, not electricity grids.); TRIVENIPT (Makes gear systems for marine/naval and industrial use; 'power transmission' is mechanical); RTNINDIA (Holding company in e-commerce, electric motorcycles and drones; power consultancy line in ); ADANIENT (Conglomerate: airports Rs 3,275 cr of Rs 11,958 cr H1FY27 EBITDA (27%); the rest is integr); EIHOTEL (Luxury hotels (Oberoi, Trident); airport catering and restaurants are incidental.); SHREEJISPG (Dry bulk shipping and logistics: stevedoring, lighterage, vessels and earthmoving equipmen); IRCTC (Catering, online ticketing, tourism and Rail Neer water; a service business on railways, n); ESCORTS (Mainly farm tractors and farm mechanisation; construction equipment and railway items are ); SKFINDUS (Bearings, seals and lubrication systems sold to 40+ industries; railways and cement are ju); STEELCAS (Steel and alloy castings for OEMs in earth moving, mining, railway, cement and others; rai); TVSSRICHAK (Two and three-wheeler and off-highway tyre maker; 'highway' is only a tyre category.)

## 7. Universe by sub-sector (if approved as proposed)

| Sub-sector | Group | Names | Held |
|---|---|---|---|
| power_generation | generation | 11 | 1 |
| renewable_ipp | generation | 7 | 0 |
| transmission | networks | 4 | 2 |
| heavy_electrical | electrical_equipment | 16 | 3 |
| renewable_equipment | renewable_equipment | 10 | 0 |
| cables_wires | cables_wires | 8 | 3 |
| epc | epc | 16 | 3 |
| roads | transport_build | 12 | 0 |
| rail_govt | transport_build | 8 | 0 |
| ports | ports_airports | 3 | 2 |
| airports | ports_airports | 1 | 0 |
| cement | cement | 14 | 1 |
| capital_goods | electrical_equipment | 5 | 0 |
| water | epc | 1 | 0 |
| telecom_towers | networks | 1 | 0 |
