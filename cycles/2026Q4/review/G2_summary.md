# G2: holdings review, cycle 2026Q4 (results quarter Q2 FY27)

Infra (SCTR_0005): 15 holdings. AI & DC (SCNM_0027): 14 holdings. 25 stocks, 29 lines (SIEMENS, KEI, TECHNOE, CGPOWER carry both lenses).
Source: `cycles/2026Q4/cards/*.json` (built 2026-12-11 / 12), banner from `stage1/<p>/candidate_status.csv`, verdict from `cycles/2026Q4/checks/*.json`.
No weights are suggested. "rule" = what the call rules say when it differs from the card's call. Triggers are the card's first trigger; each card has 3.
All numbers are from the cards (document + page there). Valuation is context only and never a reason for a call.

**Count:** Infra: 8 HOLD, 7 HOLD-REVIEW, 0 EXIT. AI & DC: 6 HOLD, 8 HOLD-REVIEW (4 of them "rule: EXIT"), 0 EXIT.
**Checks:** 25 stocks checked; all 25 pass. NTPC, POLYCAB, ULTRACEMCO and SCHNEIDER were re-fixed and re-checked on 2026-12-13 (run `wf_dcab3ebd-276`). Manager answers to the open items are in the section at the bottom.

## Infra (SCTR_0005)

| Stock | Call | Rule | Reason | Dated trigger | Banner | Check |
|---|---|---|---|---|---|---|
| ADANIPORTS | HOLD | | FY27 guide raised, leverage 1.8x, no core KPI R | Evos closes, leverage above 2.76x pro forma: 30-May-2027 | none | pass |
| APARINDS | HOLD-REVIEW | = | core KPI R: conductor volume down YoY two quarters (-9.2% Q2); H1 operating cash flow -863 cr | Q3 volume below 57,137 MT or down a third quarter: 14-Feb-2027 | none | pass |
| CGPOWER | HOLD | | orders +78%, sales +30.1%, EBITDA margin 14.2% (py 12.9%) | power-systems EBIT margin below 23.2%: 14-Feb-2027 | none | pass |
| ENRIN | HOLD | | backlog about 2.0x revenue, revenue +30.9%, margin 20.2% vs 16.7% | order backlog below 30-Sep-2026 level: 14-Feb-2027 | none | pass |
| INDIGRID | HOLD | | DPU on FY27 guide, leverage inside limits, assets contracted | Q3 NDCF below distribution, or FY27 DPU below Rs 16.48: 14-Feb-2027 | none | pass |
| JSWINFRA | HOLD-REVIEW | = | core KPI R: ports EBITDA margin 49.4% vs 53.1% YoY two quarters; H2 guide needs 50.3% | Q3 ports margin below 49.4%: 14-Feb-2027 | none | pass |
| KEI | HOLD | | H1 growth +30.9%, guidance kept, no R, net cash | Q3 EBITDA margin below about 11%: 14-Feb-2027 | none | pass |
| LT | HOLD-REVIEW | = | core KPI R: EBITDA margin down YoY two quarters (8.7% vs 10.0%); Q2 profit helped by other income | Q3 group margin below 8.7% or PPM below 7.0%: 14-Feb-2027 | none | pass |
| NCC | HOLD | | revenue and margin at or above guide; but H1 CFO Rs -100 cr and net debt +38.1% since March | net debt and cash worse again at Q3: 14-Feb-2027 | none | pass |
| NTPC | HOLD-REVIEW | = | core KPI R: capacity addition guide cut 9.5 to about 8 GW; standalone EBITDA, PAT down two quarters | guide cut again at Q3 with capacity_gw R a second quarter: 14-Feb-2027 | none | pass |
| POLYCAB | HOLD-REVIEW | = (manager, 2026-12-13) | core KPI R: EBITDA margin lower YoY two quarters (14.4% vs 15.8%); records in revenue and PAT, no guidance cut, net cash | Q3 consolidated margin below 13.8%: 14-Feb-2027 | none | pass |
| POWERGRID | HOLD | | every graded core mark G or A; capex guide raised | Q3 capitalisation below Rs 7,850 cr: 14-Feb-2027 | none | pass |
| SIEMENS | HOLD-REVIEW | = | core KPI R: EBITDA margin 11.0% vs 12.8%; orders +37.8%, backlog record | Q3 margin below 11.0%: 14-Feb-2027 | none | pass |
| TECHNOE | HOLD | | revenue +31.4%, margin +3.18 pp, debt-free; 3 of 6 core KPIs not gradable (no concall) | standalone margin below 13% in Q3: 14-Feb-2027 | none | pass |
| ULTRACEMCO | HOLD-REVIEW | = | core KPI R: EBITDA per tonne missed the Q1 guide; net debt +41.6% since March | Q3 EBITDA/t below year-ago or below Rs 974: 14-Feb-2027 | none | pass |

## AI & DC (SCNM_0027)

| Stock | Call | Rule | Reason | Dated trigger | Banner | Check |
|---|---|---|---|---|---|---|
| ANANTRAJ | HOLD | | DC medium tier, DC revenue Rs 90 cr to 115 cr QoQ, 63 MW guide kept | still 28 MW live, no dated plan for 35 MW at Q3: 14-Feb-2027 | none | pass |
| BBOX | HOLD | | record USD 1,044 mn backlog, DC share rising, guide kept; tier "high" is at the 20% edge | backlog below USD 1,044 mn or bookings guide cut: 14-Feb-2027 | none | pass |
| BHARTIARTL | HOLD | rule: EXIT if Nxtra under 5% | Nxtra quantified (200-250 MW); tier "medium" proposed, MW basis for the manager | no Nxtra MW, revenue or contracted update at Q3: 14-Feb-2027 | none | pass |
| BLUESTARCO | HOLD | | DC orders quantified, FY27 booking target raised to about Rs 4,000 cr; unitary margin 2.3% vs 6.5% target and EMP/CACS 6.9% vs 7-7.5% band are both red marks | unitary EBIT margin at or below 2.3% or 6.5% target cut: 14-Feb-2027 | none | pass |
| CGPOWER | HOLD-REVIEW | **EXIT** | tier low, no dated DC order in 2 quarters; S2 decision: HOLD-REVIEW, manager decides at G2 | named or quantified DC order at Q3: 14-Feb-2027 | none | pass |
| CUMMINSIND | HOLD-REVIEW | = | core KPI R: EBITDA margin 15.3% (-658 bps YoY); DC 30-40% of power-gen sales | Q3 margin below 15.3% despite price hikes: 14-Feb-2027 | none | pass |
| GVT&D | HOLD-REVIEW | **EXIT** | tier low, DC under 2% of backlog; every core mark G or A; US DC order is a dated path | no valued DC order and DC still under 2% at Q3: 14-Feb-2027 | none | pass |
| KEI | HOLD-REVIEW | **EXIT** | tier low, DC is a named end-market with no order, MW or share; marks sound | no named DC order or DC share at Q3: 14-Feb-2027 | none | pass |
| KRN | HOLD | | DC revenue Rs 18 cr to Rs 116 cr YoY; cash absorbed by growth, Q2 margin 15.27% (py 19.90%) | Q3 margin below 13.27%: 14-Feb-2027 | none | pass |
| NETWEB | HOLD-REVIEW | = | hard check: liquidity 88.1 days vs 90; AI revenue growing, top 10 customers 85.2% | cash conversion cycle above 110 days: 14-Feb-2027 | HOLD-REVIEW: fails liquidity_check_pass (88.14 vs 90) | pass |
| SCHNEIDER | HOLD-REVIEW | = | core KPI R: EBITDA margin 8.4% vs 13.6%; inflow and backlog +50% YoY; tier medium (borderline, proposed) | Q3 margin below 8.4% and H2 leverage statement withdrawn: 14-Feb-2027 | none | pass |
| SIEMENS | HOLD-REVIEW | = | core KPI R: EBITDA margin; DC 8-10% of SI orders (about 5% of group), tier medium proposed | Q3 call: DC share below 8% or none given: 14-Feb-2027 | none | pass |
| TDPOWERSYS | HOLD | | orders, revenue, margin beat trend and guide; DC named but unquantified, tier medium on B-grade evidence | Q3 sales below Rs 725 cr or FY27 guide Rs 2,900-3,000 cr cut: 14-Feb-2027 | none | pass |
| TECHNOE | HOLD-REVIEW | **EXIT** | tier low, no dated DC order; 24 MW live, capex Rs 658 cr, no DC revenue disclosed | no dated, valued DC order at Q3: 14-Feb-2027 | none | pass |

## Open items for the manager: answers of 2026-12-13 (items 1-6 below as put to the manager)

**Answers:** (1) keep HOLD-REVIEW for all four "rule: EXIT" lines. (2) BHARTIARTL: exception, reading recorded in the log (kept HOLD, EXIT rule not applied). (3) POLYCAB: HOLD-REVIEW (card changed). (4) re-run the four failing cards: done, all pass. (5) CUMMINSIND: hold the call and treat the margin fall as the sector's cycle as well. (6) the smaller items: OK.

### The items as put

1. **The four "rule: EXIT" lines** (CGPOWER, GVT&D, KEI, TECHNOE in AI & DC): all are theme-fit tier "low" with no dated DC order. Cards show HOLD-REVIEW per S2 decision 4 (CGPOWER). The AI & DC EXIT rule is still DRAFT; GVT&D's and KEI's cards say the two-quarter order window may not be fully covered by the pack. Keep HOLD-REVIEW for all four, or decide each?
2. **BHARTIARTL tier basis:** "medium" rests on Nxtra MW (200-250 MW, land for 400-500 MW). If the tier is set on revenue share and Nxtra is under 5%, it is low and the rule reads EXIT (so HOLD-REVIEW). Which basis?
3. **BBOX:** gross-margin grade A is a judgement call; theme-fit tier "high" sits at the 20% edge (FY26 17% would be medium).
4. **P12 (TDPOWERSYS, KRN, BBOX banners):** left open, manager has no reason. `candidate_status.csv` shows no banner for these three, so nothing prints on the cards.
5. **Four cards still failing their check** (carried here from R2 and R3, not re-run):
   - **POLYCAB (2 issues, the only one that could change a call):** EBITDA margin marked A, but it is lower YoY two quarters running (13.8% vs 14.5%, then 14.4% vs 15.8%); the 11-13% band is the W&C segment's, not consolidated. Marked R, the rule gives HOLD-REVIEW, so the card's HOLD needs a "rule: HOLD-REVIEW" line or a change of call. Also: POLYCAB is eligible in AI & DC but has no AI & DC lens.
   - **NTPC (1):** quote attributed to deck p.21 is the pack's paraphrase, not the deck's wording ("Commissioning is expected to commence from June 27 onwards"). Also, a PL Capital previous target (421 vs 450) is unreliable.
   - **ULTRACEMCO (1):** grey power cost marked G on YoY alone (382 to 337); deck p.23 prints QoQ 0.4% with no sign, so it should be A. No effect on the call.
   - **SCHNEIDER (1):** the "margins are improving sequentially" quote is on deck p.17, not p.16; also forward P/E 117.6x / 65.8x not labelled "smart estimate". No effect on the call.
6. **D-item (from R4):** power_for_dc: CUMMINSIND EBITDA margin R, the same fall across the group (KIRLOSENG -4.8 pp, TATAPOWER -2.5 pp, POWERICA -0.6 pp YoY). Hold the call, or treat it as the sector's cycle?
7. **Cards still read "valuation method proposed":** the 49 valuation blocks were approved 2026-12-12, after the cards were written. The DB timed out on 2026-12-12 so packs could not be rebuilt. Not an issue for any call (backlog L5 re-runs them).
8. **Thin evidence the manager may want to look at:** SIEMENS and TDPOWERSYS ai_dc tiers ("medium, proposed"); SIEMENS price -7.0% vs the 16-Sep comment but -0.4% / -0.6% in the returns files (unexplained); TECHNOE has no concall or broker report; KEI: MOFSL previous target conflicts (5,670 vs 6,630); ADANIPORTS Q2 deck not posted and net debt DB vs broker unresolved; ANANTRAJ demerger into Ashok Cloud needs a tier re-test later.
9. **Core-KPI R marks by label (R4):** SIEMENS, LT, SCHNEIDER, ULTRACEMCO are "mixed"; APARINDS and JSWINFRA "company-specific"; NTPC capacity_gw "cannot label".

Scorecards: `infra_tracker/rebalance_2026Q4/report/scorecards_SCTR_0005_Q2FY27.md` (15 cards), `ai_dc_theme/rebalance_2026Q4/report/scorecards_SCNM_0027_Q2FY27.md` (14 cards).

**To sign G2:** `signed_by` and `date` in `cycles/2026Q4/approvals.yaml` (slot `G2_holdings`), after the manager's answers above.
