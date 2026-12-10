# AI & DC sub-sector note: renewable_power_for_dc (DC lens)

Base note: config/subsector_notes/infra/renewable_equipment.md

Status: draft for S1 approval. All other sections are in the base note. Lasting note, no weights. Judgements marked (proposed). Scope: `config/sectors/ai_dc.yaml` layers.renewable_power_for_dc.

Mapping choice: five of the eight members (SUZLON, INOXWIND, INOXGREEN, WAAREEENER, SAATVIKGL, SWSOLAR; Infra universe subsector renewable_equipment) are equipment or EPC makers, so the base is renewable_equipment, not renewable_ipp. Exceptions: CLEANMAX is an Infra renewable_ipp name (judge on `infra/renewable_ipp.md`); WAAREERTL is listed under Infra epc. No member is held.
- INOXGREEN: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 1.69 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- SWSOLAR: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.84 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- WAAREERTL: BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.07 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2)
- CLEANMAX: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (sdp_gt100 0.25 vs cut-off 0.2; liq_perc_days 86.44 vs cut-off 90)

## DC lens
**Theme fit and DC share as a KPI**
- Default tier is low (ai_dc.yaml tier_default). KPI: named DC or C&I green-power orders or PPAs (MW, customer, date). Without them the name belongs in Infra, not here (ai_dc.yaml nudge).
- Our sources name no DC power purchase agreements for these companies this quarter (LEARN_ai_dc_analysis.md section 5.9).
- A low-tier name can be held only with a dated DC order in the last 2 quarters (theme_fit rule).

**DC-specific red flags**
- "GW DC" meaning direct-current solar capacity, not data centres. Grade D (evidence_grades rule).
- C&I captive orders counted as DC orders when the buyer is not a data centre.
- Margin normalisation and policy risk (ALMM, duties) dominate the price, not DC (LEARN section 5.9).

**Valuation adjustment (proposed):** none; use the Infra method (policy_protected_manufacturer default: EV/EBITDA, margin with and without protection). Do not give a DC premium. Peer range (d), market cap 2-Dec-26: EV/EBITDA TTM 11.18x-189.08x, n=7 (INOXGREEN, INOXWIND, SAATVIKGL, SUZLON, WAAREEENER, WAAREERTL, CLEANMAX); P/E LTM 17.80x-86.00x, n=8. Source `valuation_metrics.csv`. Historical: no history yet.

**Hypothesis template:** "[Company] has [x] MW of named DC or C&I power orders from [customers], [y]% of its order book. Theme fit holds only if a dated DC order appears in two quarters; otherwise judge it in Infra." (proposed)

**Macro to add:** C&I renewable PPAs signed by DC operators (company announcements; ai_dc.yaml).

**What changed this quarter:** Dec-26 setup quarter. No sourced DC-specific change for this layer (LEARN section 5.9).
