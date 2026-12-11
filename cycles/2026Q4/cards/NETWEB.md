# Netweb Technologies India Ltd (NETWEB): ai_dc HOLD-REVIEW
HOLD-REVIEW (pack header, status held): fails liquidity_check_pass (liq_perc_days 88.14 vs cut-off 90).

**Thesis (one line):** India's high-end compute maker (AI GPU systems 58.4% of Q2 FY27 revenue, plus HPC and private cloud) that rides sovereign-AI and DC compute demand; proposed (first cycle).
**Quarter in one line:** The numbers moved, not only the price: record Q2 FY27 revenue Rs 13,233 Mn (+335.7% YoY, +61.4% QoQ) with the operating EBITDA margin flat at 14.9% (py 15.0%, pq 14.7%), FY27 Rs 4,000 cr target reaffirmed, while working capital, inventory and customer concentration all worsened (CCC 94 days, top 10 customers 85.2%).

### Eligibility (model workbook, price date 02-Dec-2026)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | **0** | 1 | 1 | **0** |

Fail comment (pack s.1): liq_perc_days 88.1356 vs cut-off >= 90 (short by 1.86 pp, d: 90 - 88.1356). Other checks: Rs 10 lakh as % of average daily traded value 0.0168 vs < 20; as % of least-traded day 0.045 vs < 50; liquidity overall 0 vs 1; MF holding 6.6807% vs >= 2.5; SDP 0.036 vs < 0.2; pledge n/a vs < 39.4469 (promoter) and < 17.1442 (total), blank = none reported.

**Dedicated review (liquidity)**
- Which / how far: liq_perc_days 88.1356 vs >= 90; 1.86 pp short. Lookback 31-Aug-2026 to 30-Nov-2026 (pack s.1).
- New or repeat: repeat. `config/sectors/ai_dc.yaml` coverage note (08-Dec-2026) lists Netweb among May-26 model hard-check fails; this is the Dec-26 workbook's same check. No earlier card or frozen extract exists to confirm the May-26 value.
- Temporary or structural: the two size tests pass by a wide margin (average traded value Rs 595.2 cr/day; Rs 10 lakh is 0.0168% of it vs < 20 cut-off; 0.045% of the least-traded day vs < 50). Only the share-of-days test fails, narrowly. Reads as a marginal, possibly temporary fail after a quarter of heavy price swings; the pack gives no earlier-quarter value to prove it.
- Independent cross-check: not done (DB liquidity_check is not in the pack). Gap.
- Suggested call: HOLD-REVIEW (equals the rule result); manager decides.

### KPI marks (compute_it; against the company's own guidance and trend)
Shared? = the pack marks the KPI as shared. Q1 FY27 comparators marked "pack s.4" come from the previous-quarter summary or P&L split in the pack, not from section B rows (those cells say "not disclosed").
| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / pq / py (section B) | Source |
|---|---|---|---|---|---|
| AI systems / GPU revenue (ai_gpu_revenue) | yes | G | Rs 7,731 Mn (58.4% of revenue, d 7,731 / 13,233) | py / pq not disclosed in B. Deck gives +1,068.1% YoY (profile, deck p.5). Q1 FY27 Rs 5,105 Mn (d: H1 12,836 - Q2 7,731; pack s.4 says 5,105.70 Mn), so +51.4% QoQ (d). No guidance | Q2 FY27, deck p.5 / p.10, 24-Oct-2026 |
| Order book (order_book) | yes | G | Rs 26,290 Mn at 30-Sep-2026 | pq 25,069.35 Mn (30-Jun-2026, pack s.4), +4.9% (d: +1,220.65). py not disclosed. Order book + L1: 32,815 Mn (d 26,290 + 6,525) vs 33,549.82 Mn at Jun-26 (d 25,069.35 + 8,480.47) | deck p.15, 24-Oct-2026 |
| Gross / EBITDA margin (gross_ebitda_margin) | yes | A | 14.9% (operating EBITDA margin; no gross margin printed) | py 15.0% (Q2 FY26), pq 14.7% (Q1 FY27); management "around 14%" (pack s.4, Neg/Pos files). Flat both ways | deck p.7 / p.11, 24-Oct-2026 |
| Receivables and concentration (receivable_days_concentration) | yes | A | Receivable days 62 (Sep 2026). Top 5 customers 76.5% of H1 FY27 revenue | py / pq not disclosed. Receivable days improved, but top 5 share 76.5% vs 62.2% FY26 | deck p.20, p.13 |
| Revenue from operations (revenue_from_operations) | no | G | Rs 13,233 Mn | py 3,037 (Q2 FY26; p.11); pq 8,197 (Q1 FY27; p.11). FY27 target Rs 4,000 cr: H1 Rs 21,430 Mn (deck p.11), so H2 needs Rs 18,570 Mn (d 40,000 - 21,430), below H1 | Q2 FY27, deck p.7 / p.11 |
| Operating EBITDA margin (op_ebitda_margin) | no | A | 14.9% | py 15.0%; pq 14.7% (p.11) | deck p.7 / p.11 |
| AI systems revenue (ai_systems_revenue) | no | G | Rs 7,731 Mn | as ai_gpu_revenue above | deck p.5 |
| L1 position (l1_position) | no | A | Rs 6,525 Mn | pq 8,480.47 Mn (pack s.4), down 1,955.47 Mn (d), -23.1% (d). py not disclosed | deck p.15 |
| Pipeline (pipeline) | no | G | Rs 111,518 Mn | pq 104,100 Mn (pack s.4), +7,418 Mn (d), +7.1% (d). Conversion guidance about 60%, gradual | deck p.15; guidance_pipeline_conversion |
| Top 10 customer share (top10_customer_share) | no | A | 85.2% of H1 FY27 revenue from operations | FY26 76.4% (row note), up 8.8 pp (d). py (H1 FY26) not disclosed | deck p.13 |
| Top 5 customer share (top5_customer_share) | no | A | 76.5% | FY26 62.2%, up 14.3 pp (d) | deck p.13 |
| Repeat customer revenue (repeat_customer_revenue) | no | A | 94.4% | FY26 75.6%. Higher repeat share is also a concentration signal | deck p.13 |
| New customers onboarded (new_customers_onboarded) | no | A | 49 in H1 FY27 (deck figure used) | FY26 131 (profile, deck p.13). Concall Pos file says 449: conflict, deck number used | deck p.13 |
| ROCE annualised (roce_annualised) | no | n/d | 38.6% (Sep 2026, company-defined) | no py / pq in B (only Mar-25, Mar-26, Sep-26 printed; Mar values not in B). Not marked | deck p.12 |
| ROE annualised (roe_annualised) | no | A | 31.4% (Sep 2026) | workbook derived ROE FY26 32.9% (pack s.1); slightly lower, on a post-QIP equity base | deck p.12 |
| PAT margin (pat_margin) | no | A | 10.2% on total income | py 10.3%; pq 10.3% (p.11) | deck p.7 / p.11 |
| Cash conversion cycle (cash_conversion_cycle) | no | A | 94 days (Sep 2026) | Guidance 90 to 110 days (Neg file; within range). Mar-26 84 (row note), +10 days (d). Concall summary says 84 "a year earlier"; deck prints it as Mar-26 | deck p.12 / p.20; guidance_working_capital_cycle |
| Inventory days (inventory_days) | no | A | 117 days | Mar-26 86 (row note), +31 days (d). Management: intentional build for order book | deck p.20 |
| Balance sheet: net cash / debt (net_cash_debt) | no | A | Net cash Rs 136 Mn (bracket = net cash) at 30-Sep-2026 | Mar-26 not in B. Pack s.1 FY-end net cash Rs 318 cr (Mar-26, DB) is on a different basis, see Data gaps | deck p.12 |
| Balance sheet: total borrowings (total_borrowings) | no | A | Rs 3,213 Mn | Mar-26 2,717 (row note), +496 Mn (d), +18.3% (d) | deck p.12 |
| Cash flow | no | n/d | No quarterly or H1 cash flow row in B or the pack | FY26 CFO 171 cr, FCF 160 cr vs net income 206 cr (pack s.1); CFO / NI 83% (d 171 / 206) | pack s.1 workbook |
| Profit (low weight): net profit (code_net_profit) | no | G | Rs 137 cr (screener standalone; deck PAT Rs 1,367 Mn) | py 31 (Q2 FY26); pq 85 (Q1 FY27). PAT (pat row): py 314, pq 853 Mn | quarterly.csv 09-Dec-2026; deck p.11 |

### Guidance and earnings quality
- **Guidance kept.** "INR4,000 crores" for FY27, reaffirmed (concall 29-Oct-2026, OverallSummary, guidance_fy27_revenue); second half "should be assessed primarily through the order book rather than simple quarter-to-quarter comparisons" (Plan file). H1 is Rs 2,143 cr (deck p.11), so H2 needs about Rs 1,857 cr (d 4,000 - 2,143), below H1. The target looks back-ended only in the sense of lumpiness, not in the arithmetic. Growth ambition 30% to 40% CAGR for 2 to 3 years kept. Working-capital guide 90 to 110 days kept. Vera Rubin commercial sales "by January" (year not stated).
- **Misses in the last 4 quarters:** no earlier card or guidance history in the pack; none found.
- **One-offs and other income:** other income Rs 13 cr vs 1 (py) and 8 (pq) (quarterly.csv); against PBT of 183 that is 7.1% (d 13 / 183). Interest Rs 24 cr vs 12 (pq) and 1 (py): borrowings are rising. Depreciation 4 cr (3 pq). No tax or one-off item flagged in the pack. OPM 15% (screener, rounded).
- **Profit vs cash:** no H1 cash flow in the pack. Inventory days rose from 86 to 117 and the CCC from 84 to 94, so a rapid profit rise (H1 PAT Rs 2,220 Mn vs FY26 PAT Rs 2,058 Mn, deck p.11) is not yet matched by cash; Equirus (via news 11-Nov-2026) says the company needs to "tighten its working capital and FCF generation on a consistent basis".
- **Net debt direction:** net cash Rs 136 Mn at 30-Sep-2026 (deck p.12, later dated figure used) after a Rs 12,000 Mn QIP; Rs 4,256 Mn of the proceeds is unutilised (deck p.21), while borrowings rose 18.3% since Mar-26. The cash cushion is the QIP, not operations.
- **Receivables:** 62 days, improved (deck p.20); management says no bad-debt or collection stress (Pos file, speaker not identified in the summary).

### Return since the last rebalance
-2.4% (17-Sep-2026 to 03-Dec-2026), vs benchmark -8.6 pp (so the benchmark is about +6.2%, d -2.4 + 8.6). Split (pack s.3): sub-sector -4.0 pp, stock-specific -4.5 pp (the parts sum to -8.5 pp, rounding). Contribution -0.17 pp. Cause of the stock-specific part: no single company-specific cause found. News 06-Nov-2026 reports a 7% one-day and 15% seven-day fall, attributed to a global AI / tech sell-off and valuation worries (P/E 58 to 70x), so it is partly sector-driven; 11-Nov-2026 reports an 8% rebound on a day Nvidia fell 5.5%. The results (24-Oct-2026) were record, so the price did not follow the numbers. Price 3m change -17.7%, distance from 52-week high -27.3% (pack s.1).

### The story
1. **Investment hypothesis.** Management: "reaffirmed a full-year revenue target of INR4,000 crores" and expects a "30% to 40% CAGR over the next two to three years" (Plan file, 29-Oct-2026); it aims "to capture potentially more than half of the program's outlay" of NSM 2.0 over five years. Street: BofA initiated Buy, TP Rs 5,000 (news 11-Nov-2026, 34.5% upside then); ICICI Securities Buy TP Rs 5,990 and IIFL Capital Buy TP Rs 5,700, both for Sep 2027 (news 18-Nov-2026); ICICI's Q1 FY27 TP was Rs 5,360 (pack s.6), so it was raised. Workbook: 3 recommendations, buy ratio 1. What has to be true: AI-system orders keep converting (about 60%), margin stays near 14 to 15%, and inventory turns into billing so that the CCC stays within 90 to 110 days.
2. **Catalysts.** Vera Rubin commercial sales from January (year not stated; assume Jan-2027, Plan file); Q3 FY27 results by 14-Feb-2027 (regulatory deadline, no company date in the pack); deployment of the Rs 4,256 Mn unutilised QIP money; NSM 2.0 and C-DAC India AI GPU empanelment (initial target 10,000 GPUs, no date given); BFSI wins (SBI, IDFC First Bank named as customers).
3. **Risks, ranked.** (a) Concentration: top 10 = 85.2%, top 5 = 76.5% of H1 revenue (FY26 76.4% / 62.2%). (b) Working capital: CCC 94 days, inventory 117 days, borrowings Rs 3,213 Mn; a CCC above 110 would break guidance. (c) AI-systems dependence 58.4% of Q2 revenue, with GPU supply and the Nvidia cycle outside the company's control. (d) Order-book lumpiness: L1 fell to Rs 6,525 Mn from Rs 8,480.47 Mn. (e) A 1.86 pp liquidity shortfall on the hard check.
4. **QS vs our marks.** QS 8.0 (previous 7.8, as of 01-Dec-2026); MGS 8 (9), RSS 8 (8), NPS 8 (8), NNS 8 (7); BOS and BRS NA (no broker score). Agree on growth and visibility. Disagree on emphasis: RSS 8 treats the inventory build as "operational, not distress-driven", while our marks call CCC, inventory and concentration A rather than G; QS does not weigh the concentration jump.
5. **Bear case and gaps in sources.** The H2 target (Rs 1,857 cr) is below H1, so the stock already prices a record H1 that may be the peak of a lumpy order cycle; one customer group is 76.5% of revenue; the profile mentions no capex plan and no dividend. The promoter holding fell 2.82 pp to 64.16% (see below); the pack gives no cause. Nothing found in any source on the January Vera Rubin timing risk beyond management's statement.

**Profile may be stale (Taiwan subsidiary):** the Board approved a 100% owned Taiwan R&D subsidiary (Plan file). It is R&D only, with no revenue line or size in the pack, so it does not change the thesis; it adds hardware design capacity and some cost.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: pe_on_5y_avg_eps and order_book_cover; cross-check: ev_ebitda_ttm, receivable_days, roce. Profile note: pe_on_5y_avg_eps is very wide for this stock and is a weak anchor; the manager is to confirm it stays primary.
- Pack s.C (02-Dec-2026): mcap Rs 25,132.6 cr; P/E LTM 68.69x; P/E on 5-year average EPS 254.03x (mean EPS FY22-26 16.64); LTM EPS 63.89 = 3.84x the 5-year mean EPS; EV/EBITDA TTM 48.37x (Rs 24,814.8 cr EV; EBITDA TTM Rs 513 cr; net cash Rs 317.9 cr at 31-Mar-2026); P/B 34.75x; dividend yield 0.07%. Forward P/E 58.5x (1y) / 47.5x (2y).
- Using the later deck net cash (Rs 136 Mn = Rs 13.6 cr at 30-Sep-2026, deck p.12) instead: EV Rs 25,119.0 cr (d 25,132.6 - 13.6), EV/EBITDA 48.96x (d 25,119.0 / 513.0).
- Order-book cover (computed by hand, code has not): Rs 26,290 Mn is 1.23x H1 revenue (d 26,290 / 21,430) and 0.66x the FY27 target (d 26,290 / 40,000); with L1, 0.82x (d 32,815 / 40,000).
- Questions the numbers raise: the price at 68.7x LTM earnings assumes the H1 profit level (H1 PAT already above FY26) repeats and grows; does the order book plus L1 (Rs 32,815 Mn) support H2 revenue of Rs 18,570 Mn, and what happens to the multiple if H2 profit is flat on H1? The workbook shows FY1 EPS growth of 13.0% and FY2 of 39.3%, FY1 revenue growth 106.6% (basis not stated); the guided target implies 83.1% growth over FY26 revenue Rs 2,184 cr (d 4,000 / 2,184 - 1), so the street revenue growth may sit above management's guide: a risk if so.
- Shareholding 20-Nov-2026 vs 31-Aug-2026: promoter 64.16% (-2.82 pp), MF 6.68% (+1.21 pp), FII 9.47% (+0.20 pp); pledge not reported. The promoter fall is consistent with QIP dilution, but the pack has no share count to confirm it. Street: 3 recommendations, buy ratio 1.

### Data gaps
- Broker: no Q2 FY27 broker report in S3 (BOS / BRS NA); broker views above are from news.
- Investor deck is not in S3; the screener.in PPT text (ppt_Oct_2026.txt) was used and is dated 24-Oct-2026. Segment label mapping for HPC vs private cloud H1 shares (17.4% / 17.7%) is not recoverable (profile).
- py and pq not disclosed in B for ai_systems_revenue, order_book, l1_position, pipeline, borrowings, CCC, inventory days, ROCE, ROE, customer shares; Q1 FY27 figures used are from the pack s.4 summary. ROCE is left n/d for no comparator.
- Cash flow: no H1 FY27 cash flow in the pack.
- New customers: deck p.13 says 49 in H1; concall Pos file says 449. Deck number used.
- Net cash: deck p.12 Rs 136 Mn (net cash); DB freeze cash and short-term investments Rs 1,133.69 cr at 30-Sep-2026 (code_cash_st_investments), against deck free cash Rs 3,464 Mn; the difference is not reconciled in the pack (QIP proceeds held may explain). Deck number used. Not marked as a conflict.
- Pledge: not_found (blank = none reported).
- Capex plan and dividend: not disclosed (searched deck and concall). Physical AI and quantum monetisation: not given.
- Liquidity cross-check (DB liquidity_check) not in the pack. No earlier card, thesis register or decision log exists (setup quarter).

## Lens: ai_dc
**Role:** held (start weight 6.89%). **Sub-sector:** compute_it (review group inside_dc).
**Theme fit:** tier proposed pure_play on the measure "DC/AI share of revenue": AI Systems is 58.4% of Q2 FY27 revenue (d 7,731 / 13,233; deck p.5) and 59.9% of H1 (d 12,836 / 21,430; deck p.10). Caveat for the manager: the share is for AI systems, not a DC-labelled figure; the only DC-labelled line, "data centre servers, HPS, software services, spares and others", is about 5.0% of H1 revenue (d 100 - 59.9 - 17.4 - 17.7; deck p.10). On a strict DC-labelled view the tier would be medium (5 to 20%) at best. Grades: concall B, PPT B, broker D, news C. Quote (concall Plan file, Q2 FY27, bullet 2, no page number in the json): "Global cloud providers, CSPs, data center operators, and enterprises are expected to continue expanding GPU-intensive infrastructure for AI training and inference, with India emerging as a key destination." This names DC operators as customers without a number (B). PPT: deck p.10 names data centre servers and HPS, with a bundled share (B). Broker: no Q2 report (D). News: "India's expanding AI infrastructure requirements" (11-Nov-2026), AI infrastructure, no DC passage (C). The theme-fit tier does not rest on C / D evidence only.
**Rule result:** HOLD-REVIEW because "any hard check fails" (liquidity_check_pass: liq_perc_days 88.1356 vs cut-off 90). No core KPI is R (core KPIs: ai_gpu_revenue G, order_book G, gross_ebitda_margin A, receivable_days_concentration A). **Call: HOLD-REVIEW** (equals the rule).
**Why:** AI-system revenue and order book are growing and guidance is kept, but the hard check fails and the margin of safety on cash, inventory and concentration is thin.
**Main worry:** Customer concentration (top 10 = 85.2%) plus a CCC of 94 days with borrowings up 18.3%, on a stock at 68.7x LTM earnings.
**Next-quarter triggers (from break_signals):**
1. Cash conversion cycle above 110 days (top of the 90 to 110 guide, from 94), `cash_conversion_cycle`, shared no, in Q3 FY27 deck, by 14-Feb-2027 (regulatory deadline) -> REVIEW.
2. Order book (`order_book`, shared yes) below Rs 26,290 Mn at 31-Dec-2026, or the FY27 Rs 4,000 cr revenue target (`guidance_fy27_revenue`) cut or H2 shortfall flagged; Q3 results by 14-Feb-2027 (regulatory deadline) -> REVIEW. Shared, so a D-item is not needed for a REVIEW.
3. Top 10 customer share (`top10_customer_share`, shared no) above 85.2% for FY27, or FY27 revenue below Rs 4,000 cr; FY27 results by 30-May-2027 (regulatory deadline) -> REVIEW.
**Thesis:** proposed. Drivers: (1) AI systems revenue and share (ai_gpu_revenue); (2) order book plus L1 converting at about 60% (order_book, pipeline); (3) operating EBITDA margin around 14 to 15% (gross_ebitda_margin); (4) working capital inside 90 to 110 days (cash_conversion_cycle). Kill criteria: FY27 revenue target cut together with an order book below Rs 26,290 Mn; CCC above 110 days for two quarters; operating EBITDA margin below 13% (lower end of the 13% to 14% range management quoted in Q1, pack s.4). No new thesis needed.
