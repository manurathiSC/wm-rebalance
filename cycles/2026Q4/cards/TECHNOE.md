# Techno Electric & Engineering Company Ltd (TECHNOE): infra HOLD | ai_dc HOLD-REVIEW (rule: EXIT, tier low by order-book share and no dated DC order value in the last 2 quarters)

**Thesis (one line):** A transmission EPC contractor (65% of the Rs 101,000 Mn order book is transmission EPC, PPT p.10) with a net-cash balance sheet, building an own-and-operate data-centre platform (Techno Digital, 24 MW live of 250 MW planned by FY32, PPT p.17) from EPC cash flows (proposed thesis, setup quarter).
**Quarter in one line:** The numbers improved (revenue +31.4% YoY, consolidated core EBITDA margin 16.38% vs 13.2%) but the margin gain sits in SPV-level smart metering, the standalone EPC margin was 13.45% vs 13.77% a year ago, contract assets grew Rs 3,380 Mn (d) in H1, and no concall or broker note was available; the infra lens price return was +0.8% (since 16-Sep-2026).

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

Value vs cut-off (pack s.1): trading 1 vs 1; PTT 1 vs 1 (1 = not listed); ASM 1 vs 1; GSM 1 vs 1; liquidity % of days Rs 10 lakh < 25% of day's value 100 vs >= 90, Rs 10 lakh as % of average daily value 0.548 vs < 20, as % of least-traded day 2.1759 vs < 50 (lookback 31-Aug to 30-Nov-2026); promoter pledge n/a vs < 39.4469 and total pledge n/a vs < 17.1442 (blank = none reported; `code_pledged_pct` not_found); MF holding 19.7996% vs >= 2.5; default probability (SDP) 0.0666 vs < 0.2. All pass, no dedicated review, no banner (held; no OVERRIDE / BLOCKED / HOLD-REVIEW line in the pack). Soft checks failing, context only (workbook fail comment): rs1yr_score 0.6206 vs cut-off 0.7344, momentum_score 0.6144 vs cut-off 0.70165 (bottom-quintile quant scores).

### KPI marks (infra: epc; ai_dc: construction_mep; against the company's own guidance and trend)
Marks rest on the Q2 FY27 investor deck (screener.in copy, 2026-11) and the screener quarterly table; the concall was not available (SSL error) and there is no broker note. The deck gives no revenue, order-inflow or group margin guidance (`guidance_revenue_order_inflow_margin_group` not_disclosed), so marks use py / pq / pye in section B and the pack's P&L table. Units: Rs Mn from the deck; 1 Rs cr = 10 Rs Mn (d) where converted. EPC and DC are marked separately (sub-sector nudge).

**A. EPC / consolidated (infra core KPIs first)**

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq (last quarter) / py (year ago), from section B | Source (row period, file, page) |
|---|---|---|---|---|---|
| Order inflow (`order_inflow`) | yes | n/d | Rs 15,284 Mn won in Q2 FY27; Rs 3,110 Mn more won after Q2; L1 on ~Rs 11,910 Mn | py not disclosed; pq not disclosed; no guidance. No basis. Context only: H1 inflow 21,950 less Q2 15,284 = 6,666 for Q1 FY27 (d), not a B row | B Q2 FY27, PPT p.6, p.10 |
| Order inflow H1 (`order_inflow_h1`) | no | n/d | Rs 21,950 Mn | py not disclosed (YoY note printed, no H1 FY26 value); pq n/a (half year) | B H1 FY27, PPT p.5 |
| Order book (`order_book`) | yes | n/d | ~Rs 101,000 Mn (~Rs 10,100 cr (d)); order book / TTM revenue = 10,100 / 3,620 = 2.79x (d; TTM sales 872 + 1,010 + 630 + 1,108 = 3,620 cr, pack s.2) | py, pq, pye not disclosed (printed only as at 30-Sep-26); no guidance. No basis. Mix: Power Grid 37%, DVC 8%, Rajasthan Rajya Vidyut Prasaran Nigam 7% (state or central utilities 52% (d)) | B as at 30-Sep-26, PPT p.10 |
| Revenue growth (`revenue_growth`) | yes | G | +31.4% YoY (Rs 11,079 Mn) | py Rs 8,434 Mn (Q2 FY26, p.7); YoY growth in the pack's quarterly table: Q4 FY26 +24%, Q1 FY27 +20%, Q2 FY27 +31% (accelerating); sales Rs 1,108 cr vs pq Rs 630 cr (Q1 FY27) = +75.9% QoQ (d); no revenue guidance | B `revenue_growth`, `revenue` Q2 FY27, PPT p.7; pack s.2 (screener.in, 2026-12-09) |
| Core EBITDA margin, consolidated (`ebitda_margin`, `core_ebitda_margin`) | yes (`ebitda_margin`) / no | G | 16.38% (core EBITDA Rs 1,814 Mn) | py 13.2% (Q2 FY26, p.7) = +3.18 pp (d); pq not printed in deck; screener OPM 16% vs 16% (Q1 FY27, rounded). Management: the gain is "consolidation of margins at SPV level especially smart metering business" (PPT p.7). No consolidated guidance | B Q2 FY27, PPT p.7 |
| Core EBITDA margin, standalone (`core_ebitda_margin_standalone`) | no | A | 13.45% | Guidance: "within the 13–14% guided band" (PPT p.9), met. py 13.77% (Q2 FY26) = -0.32 pp (d); H1 FY27 13.61% vs 14.38% = -0.77 pp (d) (PPT p.9). In the band but lower YoY: mixed | B Q2 FY27, `guidance_core_ebitda_margin_standalone`, PPT p.9 |
| Working capital (`nwc_pct_revenue`) | yes | n/d | not disclosed | status not_disclosed; no NWC % or receivable days printed (searched deck, balance sheet p.8). See Balance sheet rows below | B row empty, PPT p.8 |
| Net debt (`net_debt`) | yes | G | "debt free" (company statement; no net debt figure printed). Cash 2,657 + current investments 20,580 = 23,237 Mn at 30-Sep-26 (d) | py, pq, pye not disclosed in B. Trend from deck: 1,303 + 22,007 = 23,310 Mn at 31-Mar-26 (d), so -73 Mn (d), flat; non-current financial liabilities 9 vs 11 Mn; DB total debt Rs 72.493 cr at 31-Mar-26 | B Q2 FY27, PPT p.8, p.12; `code_total_debt`, DB freeze 04-Dec-2026 |

**B. Smart metering (EPC-linked annuity) and customer**

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py / pye | Source |
|---|---|---|---|---|---|
| AMI installation (`ami_install_pct`) | no | A | 85% portfolio-wide at 30-Oct-26 | Guidance kept: "with schedule 100% completion by end of FY27" (p.6); pye 70% (FY26 close, p.15). 15 pp done since year-end, 15 pp left (d): guidance kept but back-ended (J&K AMI 2 due Q3 FY27, Jharkhand and Tripura due Q4 FY27) | B as at 30-Oct-26, `guidance_ami_portfolio_completion`, PPT p.6, p.15 |
| Customer concentration (`customer_concentration`) | no | n/d | Power Grid 37% of order book | py, pq, pye not disclosed; no guidance. Adani Energy Solutions 12%, Resonia 8%, DVC 8%, Rajasthan Rajya Vidyut Prasaran Nigam 7%, others 28% | B as at 30-Sep-26, PPT p.10 |

**C. Data centres (ai_dc lens KPIs; marked apart from EPC)**

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py | Source |
|---|---|---|---|---|---|
| DC order inflow and book (`dc_order_inflow_book`) | yes | n/d | not disclosed. Data Centre slice of the order book printed as 3% (settled in the profile, PPT p.10); no value, no inflow | status not_disclosed; no py / pq / guidance | B row empty, PPT p.10 |
| Own DC assets, MW (`own_dc_assets_mw`; same figure as `dc_operational_mw`) | yes / no | A | 24 MW IT load live (Chennai Phase 1); also Gurgaon 0.4 MW and Mumbai 0.8 MW edge sites live; Noida Phase 0 500 kW live | py, pq, pye not disclosed. Guidance, none yet due: Noida Phase 1 (5 MW) "by end of FY27", Andhra Pradesh "H1 FY28", Kolkata "FY29", 250 MW planned by FY32. Live 24 / 250 = 9.6% of plan (d). Dated milestones not yet due, so no miss | B as at 30-Sep-26, PPT p.16, p.17 |
| Cumulative DC capex (`dc_capex_cum`) | no | n/d | ~Rs 658 Cr cumulative (Chennai ~Rs 565 Cr) | py, pq not disclosed; no capex plan or funding guidance (`guidance_capex_plan_and_funding_for_dc_and_tbcb` not_disclosed). Rs 93 Cr outside Chennai (d, 658 - 565) | B cumulative to 30-Sep-26, PPT p.18 |
| DC revenue (`dc_revenue`) | no | n/d | not disclosed | status not_disclosed (deck searched; concall not read) | B row empty |
| Execution and margin (`execution_margin`) | yes | G | 16.38% (consolidated core EBITDA; no separate EPC margin printed) | same row and comparators as `ebitda_margin`: py 13.2% (Q2 FY26); read with the standalone 13.45% (A) above | B Q2 FY27, PPT p.7 |

**D. Balance sheet, cash flow, profit (low weight)**

| Line | shared? | Mark | This quarter | Comparison | Source |
|---|---|---|---|---|---|
| Contract assets (other current assets) | no | A | Rs 20,428 Mn at 30-Sep-26 | pye Rs 17,048 Mn (31-Mar-26): +3,380 Mn (d) = +19.8% (d), equal to 19.4% (d) of H1 revenue 17,382 Mn. Management: "work executed, including margins, that will be realised as billing milestones are reached" (PPT p.8). Trade receivables 11,476 vs 12,171 Mn (-695 Mn (d)); trade payables 11,946 vs 11,894 Mn | PPT p.8 (profile break signal 1) |
| Cash flow | no | n/d | H1 FY27 operating cash flow not in pack | FY26 CFO -590 cr, FY25 +453 cr (workbook, pack s.1); no H1 FY27 figure | pack s.1 |
| Profit, PAT continued ops (`pat`) | no | G (low weight) | Rs 1,585 Mn (consolidated) | py Rs 1,040 Mn (Q2 FY26, p.7) = +52.4%; screener pq Rs 93 cr (Q1 FY27) vs Q2 Rs 158 cr (+69.9% (d)); but H1 Rs 2,518 Mn is only +17.2% (p.7), so Q1 FY27 = 2,518 - 1,585 = Rs 933 Mn (d) vs Rs 1,109 Mn (d, 2,149 - 1,040) a year ago (-15.9% (d)) | B Q2 FY27, PPT p.7; `code_net_profit` |

### Guidance and earnings quality
- **Guidance:** kept, with no group-level guide. Standalone margin: "within the 13–14% guided band" (PPT p.9). AMI: "with schedule 100% completion by end of FY27" (PPT p.6). Milestones: Noida Phase 1 by end FY27, Andhra Pradesh live by H1 FY28, Kolkata by FY29, Dhule (DPTL) closure expected Mar-27 (PPT p.14, p.17). No revenue, order-inflow, margin or capex-and-funding guidance printed (B guidance rows not_disclosed). Misses or cuts in the last 4 quarters: cannot be counted (no concall, no previous card, no guidance history in pack).
- **One-offs, other income, depreciation, tax:** other income Rs 285 Mn vs Rs 375 Mn a year ago (PPT p.7), 14.4% of PBT 1,979 Mn (d) vs 26.9% (d, 375 / 1,396); company says "Lower as capital being deployed in TBCB assets". Depreciation Rs 63 Mn vs Rs 24 Mn (PPT p.7). PBT 1,979 = 1,814 + 285 - 63 - 57 (d, ties to PPT p.7). Consolidated tax 395 on PBT 1,979 = 20.0% (d) vs 356 on 1,396 = 25.5% (d), a lower rate helped the PAT growth; company: "no deferred tax adjustments during the period" (PPT p.7). Standalone effective tax 23.2% vs 14.4% a year ago (PPT p.9), so standalone PAT was only +10.3% against PBT +22.7%. The conflict between deck and screener on other income is small and dropped (deck figure used).
- **Margin quality:** the 2.93 pp gap (d, 16.38 - 13.45) between consolidated and standalone is attributed by management to SPV smart-metering margins on higher execution (PPT p.7). It is real profit, but it is not EPC margin.
- **Profit vs cash flow:** H1 FY27 operating cash flow is not in the pack. FY26 CFO was -590 cr against net income 449 cr (workbook, pack s.1), and contract assets rose Rs 3,380 Mn in H1 FY27 (d): profit is running ahead of billing.
- **Net debt direction:** "currently debt free" (PPT p.12); cash plus current investments flat at 23,237 Mn vs 23,310 Mn (d) after QIP funds were deployed ("Decline in investments is primarily due to deployment of QIP funds", PPT p.8).
- **Working capital:** NWC % not printed. Receivables fell and contract assets rose (above).

### Return since the last rebalance
- **infra lens:** +0.8% (16-Sep-2026 to 03-Dec-2026); vs benchmark -5.9 pp; split: sub-sector -9.4 pp, stock-specific +3.6 pp (pack s.3, returns_SCTR_0005.csv).
- **ai_dc lens:** -0.7% (17-Sep-2026 to 03-Dec-2026); vs benchmark -6.8 pp; split: sub-sector -10.6 pp, stock-specific +3.8 pp (pack s.3, returns_SCNM_0027.csv).
- **Dated cause of the stock-specific part:** the Q2 FY27 results were announced on 12-Nov-2026 (news, pack s.8: net profit INR 1,584.1 million, revenue INR 11,078.7 million; workbook last results 2026-11-12) and fall inside the window; the 1-month price change to 02-Dec-2026 is +7.9%. The pack has no price move for the results day, so this is a candidate cause, not a confirmed one.

### The story
1. **Investment hypothesis.** Management (PPT p.1): "Building India's transmission and digital infrastructure, backed by proven engineering capabilities, disciplined execution and a debt-free balance sheet". Street: no broker report this quarter (pack s.6); workbook shows 2 recommendations, buy ratio 1 (3 months ago 1). What has to be true: the Rs 101,000 Mn order book converts at roughly the standalone 13-14% band; contract assets turn into billing; AMI reaches 100% on schedule; the DC build (Rs 658 Cr spent) turns into contracted rent, which the deck does not yet show.
2. **Catalysts (dated or sequenced).** Q3 FY27 results by 14-Feb-2027 (regulatory deadline): J&K AMI 2 installation due within Q3 FY27, Ishanagar (IPTL) 90% order value received in Q3 (PPT p.14). Dhule (DPTL) closure expected Mar-27. End FY27 (31-Mar-2027): AMI 100%, Noida Phase 1 (5 MW). Q4 FY27 results by 30-May-2027 (regulatory deadline): next balance sheet. H1 FY28: Andhra Pradesh DC live. Order wins: Rs 3,110 Mn won after Q2 and L1 on ~Rs 11,910 Mn awaiting award (PPT p.6, p.10). Company-quoted demand context: it cites a CEA plan of Rs 7.93 lakh crore of transmission capex over FY27-36 (PPT p.21, company-sourced).
3. **Risks, ranked, with the number that shows each.**
   (a) Contract assets: other current assets Rs 20,428 Mn, +3,380 Mn (d) in H1 FY27; next print 31-Mar-2027.
   (b) Margin quality: consolidated 16.38% vs standalone 13.45%; standalone below the 13% floor of the band would show EPC pressure.
   (c) AMI delivery: 85% vs 100% by end FY27; the J&K AMI 2 lot is due in Q3 FY27.
   (d) DC build without disclosed revenue: Rs 658 Cr capex, `dc_revenue` not disclosed, `dc_order_inflow_book` not disclosed.
   (e) Concentration: Power Grid 37% of the order book (PPT p.10).
   (f) Back-loaded industry build: the deck itself says "But the build is back-loaded" (PPT p.22).
4. **QS vs our marks.** QS 7.5 (previous 5.9 at 07-Sep-2026), computed on 2 of 6 dimensions only: NPS 5 (previous 3) and NNS 10 (previous 10); MGS, RSS, BOS, BRS are NA (no concall or broker score). The NPS rationales say the items are routine disclosures with no orders, partnerships or guidance. QS rose on news alone, so it neither confirms nor contradicts the marks (G on growth and margin; A on standalone margin, AMI and contract assets; n/d on orders). Where they differ: QS is more positive than the marks, which are held back by missing order-inflow and working-capital data.
5. **Bear case and gaps.** (i) The consolidated margin gain is SPV-level and the standalone margin slipped, so EPC margin is not improving. (ii) Contract assets absorb profit; FY26 CFO was negative. (iii) Rs 658 Cr is committed to data centres with no revenue, MW under contract or rent disclosed. (iv) No concall: nothing is known about management's tone on inflow, NWC or DC contracts. (v) Profile may be stale (edge network of 102 locations in 23 states, PPT p.17): the profile already carries this segment (edge network and cloud services, no revenue); it does not change the thesis. Not in any source: DC contracted MW and rent; TBCB monetisation proceeds; share count.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: order_book_cover and pe_on_5y_avg_eps; cross-check: ev_ebitda_ttm; not used: P/B and P/E LTM alone. A sum of the parts is required (EPC core, DC platform, TBCB assets); the DC and TBCB parts need inputs the pack does not have (contracted MW and rent; monetisation proceeds).
- Market cap Rs 10,409.4 cr (02-Dec-2026). Net debt -Rs 2,288.7 cr, i.e. net cash, at 31-Mar-2026 (FY-end, DB); the deck's later figure is cash 2,657 + current investments 20,580 = 23,237 Mn = Rs 2,323.7 cr (d) at 30-Sep-2026 with no borrowings shown, close to the FY-end figure; the computed EV below uses the FY-end figure. Net cash is 22.0% (d) of market cap.
- EV Rs 8,120.7 cr; EBITDA TTM Rs 539.0 cr (Dec-2025 to Sep-2026, screener.in); EV/EBITDA TTM 15.07x (cross-check).
- Order book cover: 2.79x TTM revenue (d, above; not computed by code, my derivation).
- P/E LTM 21.4404x; P/E on 5-year average EPS 34.97x (mean EPS FY22-26 Rs 25.5977); LTM EPS is 1.743x the 5-year average; forward P/E 1y 16.9x, 2y 15.2x; P/B 2.5041x; dividend yield 0.74% (screener, 09-Dec-2026). Price Rs 895.05; 1m +7.9%, 3m -8.3%, 6m -14.5%, 1y -25.7%; 35.3% below the 52-week high (workbook, 02-Dec-2026).
- Questions the numbers raise: the 5-year-average P/E of 34.97x against 21.4x on LTM means the price carries only part of today's earnings in its multiple, so does the market expect the FY22-26 average to hold? Rs 658 Cr of DC capex is 6.3% (d) of market cap and equals the DC investment case in the deck: how much of the 22% net cash is already earmarked for the 250 MW plan? Estimates (workbook): FY1 revenue growth 25.897% and FY1 EPS growth 18.558% (FY2 31.557%): is it consistent with the standalone margin slipping within the band?
- Shareholding (20-Nov-2026 vs 31-Aug-2026): promoter 56.92% (0.00 pp), MF 19.80% (-0.18 pp), FII 8.09% (+0.01 pp), pledge not reported. Street: 2 recommendations, buy ratio 1.

### Data gaps
- No Q2 FY27 concall (techno.co.in failed the SSL check, not downloaded); no broker report this quarter; PPT came from the screener.in PDF text.
- `order_inflow`, `order_book`, `customer_concentration`, `dc_capex_cum`: py / pq / pye not disclosed, so no basis (n/d). `order_inflow_h1`: no H1 FY26 value.
- `nwc_pct_revenue`, `dc_revenue`, `dc_order_inflow_book`: not_disclosed. `code_pledged_pct`: not_found (pledge blank = none reported).
- `net_debt`: only the statement "debt free"; no borrowings figure in the deck; share count not in deck.
- Cash dating in the pack: `code_cash_st_investments` is dated 30-Sep-2026 in section B, while pack s.1 describes net cash as cash and debt at 31-Mar-2026; the deck's own cash plus investments at 31-Mar-2026 is Rs 2,331 cr (d, 23,310 Mn). Not resolved here.
- `code_eps_ltm` 44.6194 (DB, 04-Dec-2026) differs from the sum of the last four quarterly EPS 10.25 + 9.85 + 8.02 + 13.62 = 41.74 (d, pack s.2); the workbook P/E 21.4404 matches the latter (895.05 / 41.74, d). Both shown, not resolved.
- Pack s.2 notes screener Jun-2025 profit 136 vs workbook 110.95 (not used in a mark).
- DC slice of the order book (3% or 14%): the fetch note says it cannot be paired reliably from the text; the profile settled 3%, used here.
- H1 FY27 operating cash flow, DC contracted MW and rent, TBCB proceeds: not in the pack.

## Lens: infra
**Role:** held (start weight 5.93%). **Sub-sector:** epc (review group epc).
**Theme fit:** passes the sub-sector inclusion test (EPC and construction: power T&D EPC). Transmission EPC is ~65% of the order book, with distribution 7% and FGD 7% (EPC-type work) and TBCB assets 4%, smart metering 14%, data centres 3% (PPT p.10). Revenue share by segment is not in the deck, so the order-book share is relied on. The config has no written inclusion test for epc; the sub-sector definition was used.
**Rule result:** HOLD because no core KPI is R (revenue growth G, EBITDA margin G, net debt G; order inflow, order book and working capital n/d), all hard checks pass, theme fit holds and there is no governance event. **Call: HOLD**
**Why:** revenue +31.4% YoY and consolidated margin up 3.18 pp (d) with a debt-free balance sheet and an order book at 2.79x TTM revenue (d). **Main worry:** three of the six core KPIs cannot be graded (no concall, no prior-period inflow or order book), and contract assets grew Rs 3,380 Mn (d) in H1 while the standalone margin slipped to 13.45%.
**Next-quarter triggers (from break_signals):**
1. Standalone core EBITDA margin below 13% in Q3 FY27 (guided band 13-14%; Q2 13.45%); KPI `core_ebitda_margin_standalone`, shared no; reported by 14-Feb-2027 (regulatory deadline) -> REVIEW.
2. J&K AMI 2 installation not complete within Q3 FY27 (guidance PPT p.15), or portfolio installation still below 100% at FY27 end; KPI `ami_install_pct`, shared no; Q3 FY27 results by 14-Feb-2027 and year-end by 30-May-2027 (regulatory deadlines) -> REVIEW.
3. Other current assets (contract assets) above 23,808 Mn (d, a repeat of the H1 build: 20,428 + 3,380) at 31-Mar-2027; no kpi_id row (nearest `nwc_pct_revenue`, shared yes); next balance sheet with Q4 FY27 results by 30-May-2027 (regulatory deadline) -> REVIEW.
**Thesis:** status proposed (setup quarter). Drivers: (1) order book conversion (`order_book`, `order_inflow`; Rs 101,000 Mn, Rs 15,284 Mn Q2 inflow); (2) execution at the guided margin (`core_ebitda_margin_standalone` 13.45%, `revenue_growth` +31.4%); (3) contract assets turning into billing (balance sheet, Rs 20,428 Mn); (4) AMI to 100% by end FY27 (`ami_install_pct` 85%). Kill criteria: two core KPIs R; standalone margin below 13% for two quarters running with the band cut or withdrawn; contract assets rising again with receivables rising and no billing; a governance event. Proposed new thesis: none needed.

## Lens: ai_dc
**Role:** held (start weight 8.07%). **Sub-sector:** construction_mep (layer: DC construction, MEP and structures; Techno is both EPC contractor and DC developer).
**Theme fit:** tier **low** by the written measure (DC share of order book ~3%, PPT p.10; DC revenue not disclosed), with a flag for the manager (below). Grades: concall D (no Q2 FY27 transcript read), PPT A, broker D (none this quarter), news D (news items 13-Nov, 12-Nov and 15-Oct-2026 do not mention data centres, pack s.8).
PPT quote (quarter Q2 FY27, PPT p.18): "~₹658 Cr Cumulative data centre capex across projects till date" and (p.17) "Phase 0 500 KW operational and customer onboarded". Quantified: 24 MW IT load live at Chennai Phase 1 (p.17), 250 MW planned by FY32 (p.16), DC at 3% of the order book (p.10).
**Rule result:** EXIT because the AI & DC rule says tier below medium with no dated DC order in the last 2 quarters. Tier is low by order-book share and the deck gives no dated DC order with a value (a customer onboarded at Noida Phase 0 and an Andhra Pradesh "End User MoU" are named in Q2 FY27, PPT p.6, but neither has a date or a value). **Call: HOLD-REVIEW**
**Why the call differs from the rule (one line):** MW is a named theme-fit measure in config/sectors/ai_dc.yaml but has no written tier threshold (tier definitions are in % only); 24 MW live with a customer onboarded at Noida Phase 0 and Rs 658 Cr capex are disclosed (PPT grade A); design point left to the manager. **Design point for the manager (not decided here):** (a) tier by order-book share, low, so the rule gives EXIT unless a dated DC order appears; (b) tier by owned MW and capex, which has no written threshold; (c) keep HOLD-REVIEW until Q3 FY27 shows contracted MW or DC revenue.
**Why:** a real, quantified DC platform exists (24 MW live, capex Rs 658 Cr, ~150 MW IT load under discussion with 30+ open opportunities, PPT p.18) inside a business with a net-cash balance sheet. **Main worry:** no DC revenue, contracted MW or rent is disclosed, so the theme-fit tier rests on capacity and capex rather than on revenue or orders.
**Next-quarter triggers (from break_signals):**
1. No dated DC order or contract with a value (MW or Rs) in the Q3 FY27 deck, with the tier still low, which is the EXIT condition of the rule; KPI `dc_order_inflow_book`, shared yes (an EXIT trigger on a shared KPI: portfolio stage may raise a D-item); Q3 FY27 results by 14-Feb-2027 (regulatory deadline) -> EXIT (REVIEW if the manager re-tiers).
2. Noida Phase 1 (5 MW) not live by end FY27 (guidance PPT p.17); KPI `own_dc_assets_mw`, shared yes; reported with Q4 FY27 results by 30-May-2027 (regulatory deadline) -> REVIEW.
3. Cumulative DC capex above Rs 658 Cr with still no DC revenue disclosed (profile break signal 6); KPIs `dc_capex_cum` and `dc_revenue`, shared no; Q3 FY27 deck by 14-Feb-2027 (regulatory deadline) -> REVIEW.
**Thesis:** status proposed (setup quarter). Drivers: (1) own DC capacity going live (`own_dc_assets_mw` 24 MW; Noida Phase 1 by end FY27, Andhra Pradesh by H1 FY28); (2) DC contracts and revenue becoming visible (`dc_order_inflow_book`, `dc_revenue`, both not disclosed today); (3) capital deployment funded from EPC cash (`dc_capex_cum` Rs 658 Cr, `execution_margin` 16.38% consolidated). Kill criteria: tier stays low and no dated DC order with a value for 2 consecutive quarters (the rule's EXIT line); capex keeps rising with no DC revenue or contracted MW disclosed by the Q4 FY27 results (30-May-2027, regulatory deadline); a milestone slip (Noida Phase 1, Andhra Pradesh). Proposed new thesis: none needed; the manager is asked to decide the tiering measure first.
