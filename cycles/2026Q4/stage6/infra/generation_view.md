# Infra / review group `generation`: sub-sector view, Q2FY27 (cycle 2026Q4)

Source: pack `cycles/2026Q4/review/packs/infra/generation.md` (built 2026-12-12). Workbook price date 2026-12-02; peer P&L screener.in pulled 2026-12-10. (d) = computed here. Holding with a card: NTPC. NTPC card checker verdict is **fail** (1 issue, `checks/NTPC.json`); the card is used as written, marks not changed. Banner on NTPC card: HOLD-REVIEW. Macro for both sub-sectors: not available (workbook rows are "to fetch"; no fetch done).

Blocked names (not ranked, not shortlisted; banners unchanged):
- JPPOWER: BLOCKED: fails promoter_pledge_flag, mf_sdp_check_all_cap (mf_shareholding_gt100 0.50 vs cut-off 2.5; promoter_pledged 79.20 vs cut-off 39.4469; pledged_shareholding 19.01 vs cut-off 17.1442)
- JSWENERGY: BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.27 vs cut-off 0.2)
- RPOWER: BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.54 vs cut-off 2.5; sdp_gt100 0.26 vs cut-off 0.2)
- SJVN: BLOCKED: fails mf_sdp_check_all_cap (mf_shareholding_gt100 0.92 vs cut-off 2.5; sdp_gt100 0.29 vs cut-off 0.2)
- VEDPOWER: BLOCKED: fails promoter_pledge_flag (promoter_pledged 100.00 vs cut-off 39.4469; pledged_shareholding 56.47 vs cut-off 17.1442)
- CLEANMAX: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (sdp_gt100 0.25 vs cut-off 0.2; liq_perc_days 86.44 vs cut-off 90)
- JNPR: BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.42 vs cut-off 0.2)
- KPIGREEN: BLOCKED: fails promoter_pledge_flag, mf_sdp_check_all_cap (mf_shareholding_gt100 0.14 vs cut-off 2.5; sdp_gt100 0.56 vs cut-off 0.2; promoter_pledged 44.74 vs cut-off 39.4469; pledged_shareholding 22.11 vs cut-off 17.1442)
- NTPCGREEN: BLOCKED: fails mf_sdp_check_all_cap (sdp_gt100 0.22 vs cut-off 0.2)
- SEITINVIT: BLOCKED: fails liquidity_check_pass, mf_sdp_check_all_cap (mf_shareholding_gt100 0.00 vs cut-off 2.5; sdp_gt100 nan vs cut-off 0.2; liq_perc_days 23.73 vs cut-off 90)

---
## A. power_generation

### 1. Peer table (shared KPIs; Q2 FY27 unless stated; source = pack workbook 1, file: page, date)

**capacity_gw** (units and bases differ: MW group vs GWp vs GW; no ranking across them). No company guidance in any peer row except NTPC (card) and NHPC (note).
| ticker | value | basis | source | note |
|---|---|---|---|---|
| NTPC (held) | 91,506 MW | group | NTPC ppt p.4, 2026-11 | Q2 add 602 MW; under construction 36,899 MW (p.20); FY27 guide cut 9.5 to about 8 GW (card) |
| ADANIPOWER | 18,330 MW | not stated | ppt p.8, 2026-11-17 | under construction 11,720 MW (p.8) = 63.9% of operating (d) |
| CESC | 1.8 GWp | not stated | ppt p.9, 2026-11-05 | 3.1 GWp under implementation |
| NHPC | 7.2 GW | not stated | broker Main_NHPC p.4, 2026-11-10 | Subansiri 1,250 MW commissioned; 3.7 GW additions guided (row note, cut off in pack) |
| TATAPOWER | 17.4 GW | not stated | ppt p.6, 2026-11-11 | 539 MW added Q2 (p.15); 9.5 GW under construction = 54.6% of operating (d) |
| TORNTPOWER | ~6.8 GWp | not stated | ppt p.10, 2026-11-04 | under installation ~4.5 GW (p.15) = 66.2% (d) |

**plant_availability_plf** (PAF vs PLF mixed; not comparable one-to-one)
| ticker | value | period / basis | source |
|---|---|---|---|
| NTPC | 73.53% coal PLF | Q2 FY27, standalone | ppt p.8, 2026-11 (PAF not mapped) |
| ADANIPOWER | 93% availability (PLF 74%) | H1 FY27, `definition_changed` | ppt p.31, 2026-11-17 |
| CESC | 90.4% PLF | Q2, Budge Budge 750 MW only | ppt p.15, 2026-11-05 |
| NHPC | 92.24% PAF | Q2, consolidated | broker p.1, 2026-11-10 |
| TATAPOWER | 95% availability (PLF 78%) | Q2, Maithon plant only | ppt p.45, 2026-11-11 |
| TORNTPOWER | not_found | | ppt p.19-20 |

**regulated_equity**: NTPC Rs 92,926 cr (standalone, ppt p.17, 2026-11, column order inferred); TATAPOWER Rs 15,465 cr (30-Sep-26, ppt p.53, 2026-11-11); ADANIPOWER, CESC, NHPC, TORNTPOWER `not_disclosed`. Only one peer value: no comparison.

**fuel_cost_passthrough**: NTPC Rs 26/kWh (Ratnagiri LNG estimate, concall 2026-11-06); ADANIPOWER Rs 10,229 cr fuel cost, +41.8% YoY, pass-through lag over six months (concall 2026-10-30); TORNTPOWER merchant realisation about INR 24/unit on ~530 MU (concall 2026-11-09); CESC, NHPC, TATAPOWER `not_disclosed`. Different measures: no comparison.

**receivable_days**: NHPC 51 days (concall 2026-11-13, debtor turnover); CESC trade receivables Rs 3,178 cr (Sep-26; 2,416 at Mar-26 = +31.5% (d); no days); NTPC, ADANIPOWER, TATAPOWER, TORNTPOWER `not_disclosed`.

**pat** (bases differ)
| ticker | value | basis | source |
|---|---|---|---|
| NTPC | Rs 4,519 cr, vs py 5,341 = -15.4% (d) | standalone adjusted | ppt p.11, 2026-11 |
| ADANIPOWER | Rs 7,019 cr, +141.5% | reported, `definition_changed` | concall 2026-10-30 |
| CESC | -2% (438 vs 448) | consolidated reported | ppt p.6, 2026-11-05 |
| NHPC | +65% | standalone adjusted | broker p.2, 2026-11-10 |
| TATAPOWER | +22% (1,521 vs 1,245) | consolidated, before exceptional | ppt p.39, 2026-11-11 |
| TORNTPOWER | Rs 838 cr vs 742 = +12.9% (d) | consolidated reported | ppt p.18, 2026-11-04 |

### Peer P&L, Sep 2026 quarter (pack workbook 2, screener.in consolidated, pulled 2026-12-10)
| ticker | revenue Rs cr | revenue YoY (d) | EBITDA margin % | change pp YoY (d) | PAT Rs cr | PAT YoY (d) |
|---|---|---|---|---|---|---|
| NTPC | 54,270 | +21.2% | 28.8 | +0.2 | 7,351 | +40.7% |
| ADANIPOWER | 19,439 | +44.5% | 42.3 | +4.0 | 7,019 | +141.5% |
| CESC | 5,607 | +6.5% | 18.5 | -1.6 | 438 | -2.2% |
| NHPC | 4,483 | +33.2% | 64.2 | +4.0 | 1,658 | +36.0% |
| TATAPOWER | 19,636 | +26.3% | 18.7 | -2.5 | 1,652 | +32.7% |
| TORNTPOWER | 9,802 | +24.5% | 17.7 | -1.4 | 838 | +12.9% |

NHPC's margin swings with hydro seasonality (9.5% in Dec 2025, 22.6% Mar 2026, 61.8% Jun 2026): a one-quarter YoY comparison only.

### 2. Labels on NTPC's R and A marks of shared KPIs
- **capacity_gw (R): cannot label.** The R rests on NTPC's own guidance cut (9.5 to about 8 GW). Peer rows carry no guidance, and bases differ (MW group, GW, GWp). Peers show no commissioning slippage in the pack (TATAPOWER +539 MW in Q2; NHPC Subansiri 1,250 MW commissioned) but without peer targets this is not a like-for-like test.
- **plant_availability_plf (A): cannot label.** NTPC row is coal PLF 73.53% (pq 76.71, py 66.01 from card); peers print PAF or single-plant PLF (90.4 to 95%) without QoQ or YoY, so the direction cannot be compared.
- **regulated_equity (A): cannot label.** Only TATAPOWER discloses a value (no prior period), others `not_disclosed`.
- **pat (R): company-specific.** NTPC standalone adjusted PAT -15.4% (d) YoY, down two quarters (card). Of 5 peers, 1 fell (CESC -2.2%, small, consolidated) and 4 rose (NHPC +65%, TATAPOWER +22%, TORNTPOWER +12.9% (d), ADANIPOWER reported +141.5%). Caveat: NTPC consolidated net profit also rose +40.7% (d), so the fall is a standalone-basis fall; peers are mostly consolidated, so the basis is not like-for-like.

Mixed / cannot-label cases are notes, not D-items (S2 rule). No sector-wide label, so no D-item.

### 3. Cycle call: power_generation
Note s.3 (proposed phases): expansion when commissioning meets the FY target and availability is above normative; stress when commissioning slips. Reading: **earnings strengthening, commissioning mixed** (not a clean expansion). Numbers: peer median revenue growth +25.4%, PAT growth +34.4% (n=6, Sep 2026, pack cycle markers, 2026-12-10); peer median EBITDA margin 23.8% vs 24.9% a year ago (-1.1 pp, d); peers print availability of 90 to 95% (single-plant or H1 for some). Against that, NTPC cut its FY27 addition guide. What would change the reading: another commissioning cut (NTPC Q3 by 14-Feb-2027), falling availability or rising receivables (NHPC 51 days is the only days figure). Macro (Grid-India/CEA demand, thermal PLF, coal stock days, IEX prices): not available.

### 4. What the sub-sector did
Revenue and profit rose across the group in the Sep 2026 quarter (median revenue +25.4%, PAT +34.4%), led by ADANIPOWER (+44.5% revenue, margin +4.0 pp) and NHPC; CESC alone saw profit slip (-2.2%). Margins were flat to lower for four of six (median -1.1 pp). NTPC's consolidated figures moved with the group (+21.2% sales, +40.7% profit), but its standalone adjusted PAT fell and its capacity guide was cut, which is stock-specific rather than a sector pattern in this pack. No sub-sector return is stated (not in the pack).

### 5. Questions for the manager
1. NTPC's capacity cut came from late renewable connectivity: is that a stock issue or a wider renewable-dispensation issue? Peer guidance is not in the pack to test it.
2. Standalone adjusted PAT -15.4% (d) against consolidated +40.7% (d): which basis should the call lean on? The card names three Q2 consolidated profit versions.
3. Receivable days are `not_disclosed` for NTPC and 4 of 5 peers: accept a gap on a note-ranked KPI, or ask for a screener.in gap-fill?
4. Is growth durable? Pack cannot split ADANIPOWER's +141.5% (reported PAT, fuel pass-through lag over six months) into new capacity versus merchant and one-offs.

---
## B. renewable_ipp (no holding)

### 1. Peer table (eligible names only; others blocked, banners above)
| KPI | ACMESOLAR | ADANIGREEN |
|---|---|---|
| capacity_gw | 2,990 MW operational, portfolio basis (ppt p.26, 2026-10-28); 1,920 MW partially commissioned, 3,460 MW under construction | 20.8 GW operational (concall Plan, 2026-10-26); FY target 4.5 to 5 GW reiterated |
| contracted_pipeline_gw | 7.3 GW PPAs signed, 87% of portfolio (ppt p.5, 2026-10-28) | `not_disclosed` (no GW split) |
| cuf | 27.8% (py Q2 FY26 24.1%, +3.7 pp (d); ppt p.10) | `not_disclosed` (dip qualitative) |
| net_debt_to_ebitda | 3.6x, operational projects basis (ppt p.16) | `not_disclosed` (4.5x only as FY29 future level) |
| ebitda | Rs 874 cr vs 534 = +63.7% (d), consolidated (ppt p.33) | +41% YoY, H1 FY27 (not Q2), `definition_changed` (concall summary) |

Peer P&L Sep 2026 (screener.in, 2026-12-10): ACMESOLAR revenue Rs 887 cr (+89.5% d), EBITDA margin 84.9% (-0.6 pp), PAT Rs 269 cr (+133.9% d). ADANIGREEN revenue Rs 4,258 cr (+41.6% d), margin 89.2% (+2.7 pp), PAT Rs 747 cr (+16.0% d; Dec 2025 PAT was Rs 5 cr).

### 2. Labels
No holding, no card: no marks to label.

### 3. Cycle call
Note s.3 (proposed): build phase while capacity under construction is large and earnings are below the cost of capital. Reading: **build phase** (n=2 only). Numbers: ACMESOLAR under construction 3,460 MW vs 2,990 MW operating (d, 1.16x); peer median revenue growth +65.5%, PAT +75.0% (n=2, Sep 2026); median EBITDA margin 87.1% vs 86.0% a year ago (+1.1 pp, d). It would change if signed PPAs lag awards or curtailment rises: the pack has no figure for either at ADANIGREEN. Macro (MNRE additions, SECI/NTPC awards vs PPAs, module prices): not available.

### 4. What the sub-sector did
Both eligible names grew revenue fast (+89.5% and +41.6% d) with margins near 85 to 89%. With only two names and four of seven universe names blocked or without data, the peer table cannot separate a sector move from a company move.

### 5. Questions for the manager
1. Four of seven renewable names are blocked on the MF-SDP check (NTPCGREEN at sdp_gt100 0.22 vs 0.2): leave the sub-sector with two eligible names?
2. ADANIGREEN has CUF, leverage and PPA split `not_disclosed`: fetch from screener.in?
3. No holding here; should candidates be measured against NTPC (group's weakest holding) for the comparison?
