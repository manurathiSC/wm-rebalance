# AI & DC sub-sector note: electrical_infra (DC lens)

Base note: config/subsector_notes/infra/heavy_electrical.md

Status: draft for S1 approval. Everything not in the DC lens (what it is, KPIs, cycle, valuation, ranking, macro) is in the base note. Lasting note, no weights. Judgements marked (proposed). Scope: `config/sectors/ai_dc.yaml` layers.electrical_infra.

Members here: SIEMENS, SCHNEIDER, GVT&D, CGPOWER, TDPOWERSYS (all held); ABB, POWERINDIA, MARINE, SHILCTECH. TD Power and Marine are marginal fits to heavy_electrical; Marine has no Infra match in the Infra universe.
- MARINE: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.17 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- SHILCTECH: ⚠ OVERRIDE: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.10 vs cut-off 2.5); allowed as a candidate by the manager on 2026-12-09.
- TDPOWERSYS: held (no Dec-26 fail in candidate_status.csv). The May-26 launch override (ASM I) is still listed in ai_dc.yaml overrides_to_resolve for the manager to re-check and log.

## DC lens
**The question here is only DC exposure and its trend.** The T&D cycle is judged in Infra; do not credit the DC theme for a multiple the DC business does not explain (LEARN_ai_dc_analysis.md section 4).

**Theme fit and DC share as a KPI**
- KPI: DC share of order inflow, or named DC orders with value and date (ai_dc.yaml electrical_infra.kpis). Tier per theme_fit; a dated DC order or a share of 5% or more each half keeps the tier (proposed, LEARN section 5.3).
- What companies disclose now: Siemens says DC is about 8-10% of Smart Infrastructure order income (concall Nov-26 p.8, profile SIEMENS). GE Vernova T&D: DC below 2% of backlog (LEARN section 1). Schneider gives India DC market size (about 1.6 GW operating), not its own DC revenue (profile SCHNEIDER, deck p.5). TD Power: no DC number; management says DC is not the only demand (profile TDPOWERSYS, transcript p.4, p.8). CG Power: no DC share in the profile; the Rs 9 bn US DC order dates from Jan-26 (LEARN section 5.3) and its tier needs evidence (ai_dc.yaml nudge).

**DC-specific red flags**
- US DC export orders that are large and related-party (GE Vernova T&D USD 151 m order is pending; LEARN section 5.3).
- A DC tier built on a market figure (GW installed in India) rather than the company's own orders.
- Two quarters with neither a dated DC order nor a share figure: the tier falls and fit goes to HOLD-REVIEW even if the T&D business is fine (theme_fit rule).

**Valuation adjustment (proposed):** none to the method; use the Infra method. Show the DC-implied share of the price beside it only if a DC revenue or order figure exists (LEARN section 4). Current DC-subset peer range (d), market cap 2-Dec-26: P/E LTM 29.69x-161.55x, n=9 (ABB, CGPOWER, GVT&D, MARINE, POWERINDIA, SCHNEIDER, SHILCTECH, SIEMENS, TDPOWERSYS); EV/EBITDA TTM 18.48x-125.57x, n=8. Source `cycles/2026Q4/data/valuation/valuation_metrics.csv`. Historical: no history yet.

**Hypothesis template:** "[Company] is held here for [DC share x% / named DC orders]. Theme fit holds if a dated DC order or a DC share of at least 5% appears each half. If neither appears in two quarters, the tier falls." (LEARN section 5.3)

**Macro to add:** DC MW additions (JLL/CBRE/Colliers); transformer lead times; Schneider, Eaton, Vertiv results as global read-across (ai_dc.yaml).

**What changed this quarter:** Dec-26 setup quarter. Siemens DC 8-10% of SI orders (concall Nov-26 p.8). The T&D names moved with the sector, not with DC (LEARN section 6).
