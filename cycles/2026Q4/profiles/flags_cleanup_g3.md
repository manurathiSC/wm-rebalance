# Flags cleanup, group 3 (manager rule applied)

Totals: 81 flags; 3 kept, 78 deleted. All 15 files parse. Empty lists written as `flags: []`.

## BAGMANE (4 deleted)
- 0 offer expenses 783 vs 833: deleted (small gap, not a KPI)
- 1 GAV 416 vs 417.5 bn: deleted (<2%)
- 2 balance cost to complete 11 vs 10.3 bn: deleted (explained in the valuation_inputs line itself by the 0.8 bn pending cost)
- 3 Q1 unaudited estimates: deleted (basis note)

## BIRET (8 deleted)
- 0 revenue row text: deleted (label/text error, not a KPI)
- 1 top-10 tenant sum 31 vs 29: deleted (deck stated 29 used; rounding). Removed "(see flags on the row sum)" from top10_tenant_share base
- 2 early leasing 0.6 vs 0.7 MSF: deleted (footnote wording)
- 3 DPU composition labels: deleted (dpu KPI 5.70 unaffected)
- 4 NAV vs book: deleted (derived comparison)
- 5 per-unit PAT: deleted (derived, not a KPI)
- 6 LTV two bases: deleted (KPI uses deck p.23 26.7)
- 7 analyst contact: deleted (contact detail)

## CGPOWER (6 deleted, 1 kept)
- 0 order inflow 85 vs 78 wording: deleted (page text swap; Rs 85 bn / 78% supported by exhibit). Removed "see flags" from fact and KPI source
- 1 exhibit title 6%: deleted (stale title)
- 2 G2 qualification timing: deleted (milestone timing). Removed "(see flags)" in fact
- 3 Kavach stale deadline: deleted (timing). Removed "(see flags on timing)"
- 4 concall vs broker industrial segment: deleted (profile already uses broker numbers)
- 5 concall PBT vs EBITDA margin: deleted (label; KPI uses broker 14.2%)
- 6 RoCE: kept: RoCE: concall 25% to 27% (Pos_CGPOWER_Q2FY27, basis not stated) vs broker p.12 FY26 20.9% and FY27E 18.9%; KPI roce_company shows the concall figure. (Not swapped: broker figure is a different period/basis.)

## EMBASSY (7 deleted)
- 0 EBITDA p.7 vs p.36: deleted (~4%, both deck, no EBITDA KPI)
- 1 GAV sum 73,990 vs 73,500: deleted (<1%)
- 2 yield on cost 15 vs 18.2%: deleted (derived). Removed "(see flags)" in valuation_inputs source
- 3 Business Hub pre-lease: deleted (not a KPI)
- 4 absorption 64 vs 66 msf: deleted (~3%, market figure)
- 5 rent expiry 18 vs 19%: deleted (rounding)
- 6 refinance 2,900 vs 2,800: deleted (small)

## GVT&D (4 deleted, 1 kept)
- 0 capex: kept: Capacity expansion capex: about Rs 10 bn (concall Pos and Plan) vs about Rs 1,100 cr = Rs 11 bn (concall OverallSummary and Plan); no deck figure. (guidance row keeps "see flags")
- 1 cash lending caveat: deleted (not a number conflict)
- 2 gross margin 45 vs 55-57%: deleted (unsupported reference, no KPI)
- 3 backlog years: deleted (basis note)
- 4 date mismatch: deleted

## JINDALSTEL (7 deleted)
- 0 garbled capacity figures: deleted (printed values not used). Removed "(see flags, printed as 56.0)"
- 1 TMT volume: deleted (not used as KPI)
- 2 HRC premium: deleted
- 3 slurry pipeline capacity basis: deleted. Removed "(capacity basis differs, see flags)"
- 4 PBT bridge: deleted (residual a few cr)
- 5 sales run-rate basis: deleted
- 6 guidance wording contradiction: deleted. Removed "(see flags)" in guidance row

## JSWSTEEL (6 deleted)
- 0 ND/EBITDA 1.28x base: deleted (KPI uses deck p.37 1.28; other is a derived number). Removed "(see flags)" in valuation_inputs source
- 1 deleveraging amount: deleted
- 2 capex plan total vs concall 1.48 lakh cr: deleted (signal only, deck total used in KPIs)
- 3 capacity goal 78 vs 62 mt: deleted; guidance value changed (below)
- 4 Utkal phase naming: deleted (label)
- 5 standalone Q2 FY26 volumes: deleted
- KPI change: guidance item "India capacity goal 78 mt by 2032 (basis differs from deck, see flags)", value "78 mt", source concall Plan b5 / Pos b4 -> item "India capacity goal by FY32 (deck basis; JVs add 16 mt)", value "62 mt", source "deck p.9". (Deck p.9 says 62 mt + 16 mt JVs.)

## KRT (6 deleted)
- 0 geographic sum 101%: deleted (rounding)
- 1 avg expiries 1.4 vs 1.225: deleted (derived). Removed "; see flags" from expiries_msf_pa base
- 2 NOI CAGR: deleted (derived 12.5-14.0 vs 13-14). Removed "; see flags" from guidance row
- 3 expiry basis: deleted
- 4 date basis: deleted
- 5 missing concall: deleted

## MOIL (6 deleted)
- 0 import year label, 1 share of output 47/49/50%, 2 EBITDA margin basis, 3 Chikla status, 4 Balaghat timing (removed "(dates moved within the call, see flags)"), 5 return metric label: all deleted (labels, small gaps, milestone timing)

## NETWEB (4 deleted)
- 0 H1 EBITDA 3,230 vs 3,178: deleted (1.6%). Removed "(see flags)" in valuation_inputs fact
- 1 new customers 449 vs 49: deleted (KPI already uses deck 49; concall typo). Removed "(see flags for concall figure)"
- 2 text vs table: deleted (wording)
- 3 order book + L1 total: deleted (conditional wording, ~3%)

## NXST (2 deleted, 1 kept)
- 0 rent-to-sales target: kept: Rent-to-sales medium-term target: 13-14% (Pratik Dantara, transcript p.5) vs 12-14% (Nirzar Jain, transcript p.5); not in deck. (guidance row keeps "see flags")
- 1 Radisson yield 15%+ vs 17%: deleted; guidance value changed: "15%+ (deck) or 17% (call); see flags" -> "15%+", source "deck p.11"
- 2 layout ambiguity: deleted

## POWERGRID (4 deleted)
- 0 label conflict, 1 identical debt (no alternative number; removed "see flags" from debt fact), 2 TBCB period basis (removed "(see flags on date basis)"), 3 unmapped chart values: all deleted

## SCHNEIDER (6 deleted)
- 0 data centre figures: deleted; KPI data_centre_operating_gw changed (below)
- 1 BESS, 2 Vande Bharat, 5 GDP outlook: deleted (deck numbers; no profile value used the concall figure)
- 3 EBITDA sum 106 vs 105: deleted (rounding)
- 4 Q1 margin 4 vs 4.9%: deleted (no KPI)
- KPI change: data_centre_operating_gw value "1.5-1.7" (period "current (three sources differ)", sources deck + concall Pos + Plan) -> 1.6, period "current", source "deck p.5 (~1.6)".

## SOBHA (4 deleted)
- 0 completed area scope: deleted (no KPI uses it)
- 1 operating cash flow % change: deleted (KPI uses deck p.20 7,545)
- 2 RE revenue 18.59 vs 18,558: deleted (0.2%); removed alt_value {18590, deck p.23} from re_revenue_h1 and the "see flags" pointer in segment source note (value 18558 from deck p.24 unchanged)
- 3 contracts growth 4.5 vs 5.6%: deleted (derived from rounded table)

## TECHNOE (4 deleted)
- 0 PAT discontinued column, 1 AP DC 2 vs 1.35 MW (no KPI uses it), 2 key customer basis, 3 missing concall: all deleted

## KPI value changes
- JSWSTEEL guidance "India capacity goal": 78 mt -> 62 mt (deck p.9)
- SCHNEIDER data_centre_operating_gw: "1.5-1.7" -> 1.6 (deck p.5)
- NXST Radisson Ludhiana yield on cost: "15%+ or 17%" -> "15%+" (deck p.11)
