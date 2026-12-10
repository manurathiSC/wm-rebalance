# G1 universe review: AI & Data Center Value Chain Theme (SCNM_0027), cycle 2026Q4

Edit `include` in `universe_proposed.csv` (yes / no), or tell Claude the changes; then sign G1 in `approvals.yaml`.

**Proposed universe: 47 names** (28 seeds, 14 holdings, 5 new from the scan). Needs your call: 0. Left out: 35.

Scan: 38 leads triaged -> fits_core 5, not_relevant 31, unsure 2

**Your decisions (2026-12-08):**
- Unsure leads are included only if a data-centre exposure passage is found (grade A or B, quoted with source); otherwise left out.
- Overrides applied: 2

> **⚠ Overridden hard checks (8).** These names FAIL a hard check this cycle and are candidates only because the manager overrode the block on 2026-12-09. Every later card and page repeats this line (source: `candidate_status.csv`).
>
> - **HFCL** (connectivity): ⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.
> - **INOXGREEN** (renewable_power_for_dc): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.69 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **LODHA** (dc_platforms): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_top100 0.73 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **MARINE** (electrical_infra): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.17 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **RAILTEL** (connectivity): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.31 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **SHILCTECH** (electrical_infra): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.10 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
> - **STLTECH** (connectivity): ⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.
> - **SWSOLAR** (renewable_power_for_dc): ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.84 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.

## 1. Holdings

| Ticker | Sub-sector | Rank | Candidate status | Flags |
|---|---|---|---|---|
| ANANTRAJ | dc_platforms | 434 | held |  |
| BBOX | compute_it | 431 | held |  |
| BHARTIARTL | connectivity | 4 | held |  |
| BLUESTARCO | cooling | 256 | held |  |
| CGPOWER | electrical_infra | 81 | held |  |
| CUMMINSIND | power_backup | 93 | held |  |
| GVT&D | electrical_infra | 106 | held |  |
| KEI | cables | 253 | held |  |
| KRN | cooling | 740 | held |  |
| NETWEB | compute_it | 327 | HOLD-REVIEW: fails liquidity_check_pass (liq_perc_days 88.14 vs cut-off 90) | hard check: liquidity_check_pass |
| SCHNEIDER | electrical_infra | 315 | held |  |
| SIEMENS | electrical_infra | 78 | held |  |
| TDPOWERSYS | electrical_infra | 364 | held |  |
| TECHNOE | construction_mep | 557 | held |  |

## 2. Proposed additions from the scan (5)

| Ticker | Name | Sub-sector | Rank | Include | Candidate status | Reason | Evidence | Flags |
|---|---|---|---|---|---|---|---|---|
| DIACABS | Diamond Power Infrastructure Ltd | cables (core) | 366 | yes | eligible | Discloses data-centre cables as a named revenue line, 23% of Q2FY27 revenue. | A: "Data centre cables generated INR242 crore, or 23% of revenue, in the quarter." (DIACABS concall Q2FY27, broadcast 2026-11-07 (clusters; no page numbers)) | Also in infra; same call says one month (September) gave INR240 cr from the DC line, so the quarter split is worth confirming; Adani Group under 30% of sales; DC line new this quarter |
| ESDS | Esds Software Solution Ltd | compute_it (core) | 530 | yes | eligible | Cloud/DC operator with a contracted 8,200-GPU AI factory as a named revenue line; also runs five data centres. | B: "The committed 8,200-GPU AI factory should generate about INR 288 crore of monthly revenue when fully ramped. / The company's 16 MW, 8,202-GPU deployment" (ESDS concall Q2FY27, broadcast 2026-11-06 (clusters/negative themes; no page numbers)) | Recent listing (Sep-2026); AI factory not yet live (final testing, counterparty delay flagged); core cloud revenue fell 9% q/q; also dc_platforms candidate (five DCs, pursuing 50-100 MW powered DC acquisitions) |
| KEC | KEC International Ltd | construction_mep (core) | 679 | yes | eligible | Q1FY27 concall reports its first transmission-line order for a data-centre project in Western India and talks with more DC developers; no value, customer unnamed. | B: "The company secured its first transmission line order for a data center project in Western India and is in discussions with additional data center developers." (KEC concall Q1FY27, broadcast 2026-08-14 (Pos 'Exposure to high-growth end markets', processed summary text, not verbatim transcript; no page numbers)) | Marginal: one unvalued T&D line order, DC customer not named, and the Q2FY27 concall (2026-11-06) has no DC mention (first pass was right for Q2). Mainly T&D EPC. Grade B passes the manager's rule on the strength of an actual DC order; manager may prefer to drop for immateriality. Also in infra |
| POWERICA | Powerica Ltd | power_backup (core) | 781 | yes | eligible | Diesel gensets with a named data-centre order book and DC share of revenue above 20%. | A: "The order book included INR900 crore of data center-specific orders. / Data center revenue mix rose to 20%+ in Q1 from below 20% last year." (POWERICA concall Q1FY27, broadcast 2026-08-14 (clusters; no page numbers)) | Q2FY27 concall not yet in finlens (only Q1FY27, Q4FY26), so evidence is one quarter old; recent listing (2026-04-02); also in infra; wind IPP is 18.6% of revenue |
| CLEANMAX | Clean Max Enviro Energy Solutions Ltd | renewable_power_for_dc (core) | 458 | yes | BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (sdp_gt100 0.25 vs cut-off 0.2; liq_perc_days 86.44 vs cut-off 90) | Quantifies hyperscaler/data-and-AI exposure of its contracted renewable power: hyperscalers about 27-28% of 6,200 MW and 'Data and AI' about 41-42% of volume; no named DC operator. | A: "Hyperscaler clients account for roughly 27%-28% of 6,200 MW. / Data and AI already contribute about 41% to 42% of overall volume, and management said conversations with hyperscalers and colocation dat" (CLEANMAX concall Q2FY27, broadcast 2026-11-06 (Clusters 'Hyperscaler demand and CTU scarcity'; Pos 'Data Center and Hyperscaler Growth Opportunity'; no page numbers)) | hard check: liquidity_check_pass; mf_sdp_check_all_cap; Judgement call for the manager: grade A on the MW/share rule, but no named DC operator, so the packet's strict test for renewable_power_for_dc (named DC operators as PPA customers) is NOT met; 'hyperscaler' is read as DC buyer. If the strict test is wanted, move to not_relevant/Infra. New listing 2026-03-02; hard-check fails: mf_sdp liq_perc_days 86.4 vs 90; also in infra |

## 3. Needs your call (0)

| Ticker | Name | Sub-sector | Rank | What would settle it / reason | Flags |
|---|---|---|---|---|---|

## 4. Seeds left out: over the rank cap (2); kept as boundary names, re-checked each cycle

AURIONPRO (1047), INTERARCH (1116)

## 5. Seeds in the universe with a hard-check fail or near the cap (11): stay in the universe; blocked as candidates until clean

| Ticker | Sub-sector | Rank | Candidate status | Flags |
|---|---|---|---|---|
| E2E | compute_it | 573 | BLOCKED: fails promoter_pledge_flag (promoter_pledged 60.46 vs cut-off 39.4469; pledged_shareholding 23.84 vs cut-off 17.1442) | hard check: promoter_pledge_flag |
| HFCL | connectivity | 310 | **⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.** | hard check: asm_flag |
| INOXGREEN | renewable_power_for_dc | 872 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.69 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | hard check: mf_sdp_check_all_cap |
| LODHA | dc_platforms | 86 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_top100 0.73 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | hard check: mf_sdp_check_all_cap |
| MARINE | electrical_infra | 764 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.17 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | hard check: mf_sdp_check_all_cap |
| RAILTEL | connectivity | 678 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.31 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | hard check: mf_sdp_check_all_cap |
| SHILCTECH | electrical_infra | 991 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.10 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | near the cap (991); hard check: mf_sdp_check_all_cap |
| STLTECH | connectivity | 260 | **⚠ OVERRIDE: fails asm_flag (IN ASM); allowed as a candidate by the manager on 2026-12-09.** | hard check: asm_flag |
| SWSOLAR | renewable_power_for_dc | 947 | **⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.84 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.** | hard check: mf_sdp_check_all_cap |
| TEJASNET | connectivity | 673 | BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.40 vs cut-off 0.2) | hard check: mf_sdp_check_all_cap |
| WAAREERTL | renewable_power_for_dc | 669 | BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2) | hard check: mf_sdp_check_all_cap |

## 5b. Failing a hard check (12 of 47): blocked as candidates unless you override by name (8 overridden, 4 blocked)

Rule (confirmed 2026-12-08): any failed hard check blocks a candidate. Checks are re-read from each quarter's workbook, so a name that comes clean is a candidate again automatically. Overrides (`candidate_overrides` in `g1_decisions.yaml`) hold for this cycle only; the failed check stays on the card.

| Ticker | Sub-sector | Source | Status | Failed check: value vs cut-off |
|---|---|---|---|---|
| HFCL | connectivity | seed | **⚠ OVERRIDE** (you, 2026-12-09) | IN ASM |
| RAILTEL | connectivity | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 0.31 vs cut-off 2.5 |
| STLTECH | connectivity | seed | **⚠ OVERRIDE** (you, 2026-12-09) | IN ASM |
| LODHA | dc_platforms | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_top100 0.73 vs cut-off 2.5 |
| MARINE | electrical_infra | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 0.17 vs cut-off 2.5 |
| SHILCTECH | electrical_infra | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 0.10 vs cut-off 2.5 |
| INOXGREEN | renewable_power_for_dc | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 1.69 vs cut-off 2.5 |
| SWSOLAR | renewable_power_for_dc | seed | **⚠ OVERRIDE** (you, 2026-12-09) | mf_shareholding_gt100 0.84 vs cut-off 2.5 |
| E2E | compute_it | seed | blocked | promoter_pledged 60.46 vs cut-off 39.4469; pledged_shareholding 23.84 vs cut-off 17.1442 |
| TEJASNET | connectivity | seed | blocked | sdp_gt100 0.40 vs cut-off 0.2 |
| CLEANMAX | renewable_power_for_dc | lead:fits_core | blocked | sdp_gt100 0.25 vs cut-off 0.2; liq_perc_days 86.44 vs cut-off 90 |
| WAAREERTL | renewable_power_for_dc | seed | blocked | mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2 |

Holdings failing a check (HOLD-REVIEW, never blocked): NETWEB (   liq_perc_days [cutoff: 90, got: 88.1356, r: liq_perc_days],  )

## 6. Leads rejected (31)

LCCPROJECT (Irrigation, water, metro and road EPC; the 'EPC' hit is generic.); CPPLUS (CCTV and security products; 'cloud services' is a product feature, not DC capacity.); DHOOTTRANS (Auto wiring harnesses; 'cables' is a vehicle component.); TEMPSENS (Temperature sensors and thermocouple cables for industrial furnaces.); WSTCSTPAPR (Paper company; optical fibre cable is a small side segment with no DC link in the descript); HAVELLS (Neither the Q2FY27 nor the Q1FY27 concall mentions data centres; switchgear growth is resi); EXIDEIND (Auto and industrial batteries; Q2FY27 concall mentions no DC orders, focus is lithium-ion ); ATLANTAELE (Power transformers for utilities (AP TRANSCO, export); Q2FY27 concall has no DC mention.); KANOHAR (Utility, PSU and railway transformers and EPC; Q2FY27 concall has no DC mention.); INFY (IT services; AI revenue is enterprise AI services work, not AI infrastructure or DC); HCLTECH (IT services; advanced AI revenue is enterprise AI programs, no DC or AI-infrastructure lin); COFORGE (IT services and managed services; description shows AI-native engineering services, no DC ); FRACTAL (Enterprise AI analytics and consulting, not AI infrastructure); AMAGI (Cloud SaaS for TV and OTT broadcasting; cloud is the delivery model, not DC build or compu); BSOFT (IT services; cloud and AI consulting only); CAPILLARY (Customer-engagement SaaS; keyword hit is incidental); JPL (Q2FY27 concall (first post-listing call) has no data-centre capacity, order or DC revenue;); GRASIM (Holding company; fibre means viscose staple fibre, not optical fibre); SYRMA (EMS maker across auto, consumer, industrial, healthcare, IT, railways; fibre-optic assembl); VTL (Textile fibre, not optical fibre); TIIL (Drum closures, scaffolding, textiles; fibre is cotton fibre); ORIENTCABL (Q2FY27 concall lists data centres only as one of many end markets (telecom, broadband, EV,); PACEDIGITK (DC is a future opportunity only (AI-DC power cooperation with Megmeet, 'early traction'); ); KIRLPNU (Compressors and refrigeration for CNG, food processing, pharma; no DC cooling project, pro); BOSCH-HCIL (Room and commercial ACs (VRF, ductable, telecom ACs); no DC cooling product or customer na); VGUARD (Consumer electricals; UPS and stabilisers are residential products and the Q2FY27 concall ); UTLSOLAR (Rooftop solar maker; UPS is a residential product line.); GENUSPOWER (Smart-meter maker; 'power backup' hit is incidental.); AEROFLEX (Stainless steel flexible hoses for aerospace, semiconductor and petrochemical; no DC link.); EIEL (Water and wastewater treatment EPC for government; no DC link.); OSWALPUMPS (Solar and agricultural pumps and motors; no DC link.)

## 7. Universe by sub-sector (if approved as proposed)

| Sub-sector | Group | Names | Held |
|---|---|---|---|
| dc_platforms | build_dc | 4 | 1 |
| power_backup | power_for_dc | 4 | 1 |
| renewable_power_for_dc | power_for_dc | 8 | 0 |
| electrical_infra | electrical_dc | 9 | 5 |
| cables | electrical_dc | 4 | 1 |
| cooling | inside_dc | 3 | 2 |
| connectivity | inside_dc | 6 | 1 |
| compute_it | inside_dc | 5 | 2 |
| construction_mep | build_dc | 4 | 1 |
