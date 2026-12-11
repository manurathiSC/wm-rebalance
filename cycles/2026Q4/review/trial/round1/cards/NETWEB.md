# Netweb Technologies India Ltd (NETWEB): ai_dc HOLD-REVIEW
HOLD-REVIEW: fails liquidity_check_pass (liq_perc_days 88.14 vs cut-off 90)

**Thesis (one line):** Proposed (setup quarter): India's sovereign AI and HPC systems maker; AI Systems is 58.4% of Q2 FY27 revenue (deck p.5), so it fits the AI & DC theme as an AI-compute supplier inside data centres.
**Quarter in one line:** Numbers, not only price: record Q2 FY27, revenue Rs 13,233 Mn (+335.7% YoY, +61.4% QoQ; deck p.5, p.11), FY27 Rs 4,000 cr target reaffirmed; the weak spots are working capital (CCC 94 days, inventory 117 days), customer concentration (top 5 at 76.5%), and the liquidity hard check.

### Eligibility (model workbook, price date 2026-12-02)
| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | **0** | 1 | 1 | **0** |

Fail comment: liq_perc_days 88.1356 vs cut-off 90 (short by 1.86 pp, d 90 - 88.14). The other two liquidity tests pass: one-mil % 0.0168 (cut-off < 20), max 0.045 (cut-off < 50); average traded value Rs 595.2 cr/day (pack s.1). PSU check 1 (not PSU). Soft checks failing (show, not a trigger): value_score 0.3724 vs cut-off 0.49325; net_income_3y_cagr not available (nan) (pack s.1).

**Dedicated review (liquidity_check_pass)**
- Value vs cut-off: 88.1356 vs 90, 1.86 pp short (d). The pass cut-off is on the % of days on which Rs 10 lakh is under 25% of the day's traded value.
- New or repeat: the previous cycle's frozen extract is not in the pack; no source for new vs repeat. `config/sectors/ai_dc.yaml` already warns that Netweb fails this check (Dec-26 workbook).
- Temporary or structural: cannot say from the pack. The size of the miss is small, and the other two tests pass by a wide margin (avg Rs 595.2 cr/day), so the miss reads as a near-threshold shortfall, not a thin stock. This is my reading of the numbers.
- Independent cross-check (DB liquidity_check, not finlens): not done, outside the inputs this brief allows. Left for the coordinator.
- Suggested call: HOLD-REVIEW (the rule fires on any hard-check fail). The manager decides.

### KPI marks (compute_it; against the company's own guidance and trend)
Prior-quarter (Q1 FY27) values are from pack s.4 "Previous quarter summary" unless stated. Year-ago quarter from pack s.2 (screener.in standalone, Rs cr).

| KPI (kpi_id) | shared? | Mark | This quarter | Guidance / last quarter / year ago | Source (row period, file, page) |
|---|---|---|---|---|---|
| AI systems / GPU revenue (ai_gpu_revenue) | yes | G | Rs 7,731 Mn (58.4% of revenue) | Q1: Rs 5,105.70 Mn; (d) +51.4% QoQ (7,731 - 5,105.7 = 2,625.3 / 5,105.7); +1,068.1% YoY (deck p.5) | B row Q2 FY27, ppt_Oct_2026 p.5 (2026-10-24) |
| AI Systems revenue (ai_systems_revenue) | no | G | Rs 7,731 Mn; H1 Rs 12,836 Mn | same row as above; H1 59.9% of revenue (deck p.10) | B row Q2 FY27, p.5 |
| Order book (order_book) | yes | G | Rs 26,290 Mn at 30 Sep 2026 | Q1: Rs 25,069.35 Mn; (d) +4.9% QoQ (1,220.65 / 25,069.35); no year-ago value in pack. Rose despite record billing (concall) | B row 30 Sep 2026, p.15 |
| Gross / EBITDA margin (gross_ebitda_margin) | yes | G | operating EBITDA margin 14.9% (no gross margin printed) | Q1: within 13-14% range stated by management; OPM 15% Q1 FY27 and 15% Sep 2025 (pack s.2); management "operating EBITDA margins of around 14%" (concall exec list) | B row Q2 FY27, p.7 |
| Receivables and concentration (receivable_days_concentration) | yes | A | receivable days 62; top 5 customers 76.5% of H1 revenue | receivable days "improved" (concall); no prior number in B; top 5 was 62.2% in FY26 (see below) | B row Q2 FY27, p.20; p.13 |
| Revenue from operations (revenue_from_operations) | no | G | Rs 13,233 Mn | FY27 target Rs 4,000 cr; H1 Rs 21,430 Mn = (d) 53.6% of Rs 40,000 Mn; Q1 Rs 820 cr to Q2 Rs 1,323 cr (+61.4%); year-ago Rs 304 cr (pack s.2) | B row Q2 FY27, p.7; guidance_fy27_revenue (concall summary 2026-10-29) |
| Operating EBITDA margin (op_ebitda_margin) | no | G | 14.9%; H1 15.1% | Q1 15% (pack s.2); year-ago 15%; guided range 13-14% | B row Q2 FY27, p.7 |
| PAT (pat) | no | G | Rs 1,367 Mn; H1 Rs 2,220 Mn | FY26 PAT Rs 2,058 Mn (deck p.11); Q1 Rs 85 cr; year-ago Rs 31 cr (pack s.2) | B row Q2 FY27, p.7 |
| PAT margin (pat_margin) | no | A | 10.2% on total income | H1 10.3% (deck p.11); a news piece cites -9 bps YoY and -8 bps QoQ (pack s.5 NNS); flat, not improving | B row Q2 FY27, p.7 |
| L1 position (l1_position) | no | A | Rs 6,525 Mn | Q1: Rs 8,480.47 Mn; (d) -23.1% QoQ (1,955.47 / 8,480.47); the pack does not say how much moved into the order book | B row 30 Sep 2026, p.15 |
| Pipeline (pipeline) | no | G | Rs 111,518 Mn | Q1: Rs 104,100 Mn; (d) +7.1% QoQ (7,418 / 104,100); conversion guided ~60%, gradual | B row 30 Sep 2026, p.15 |
| Net cash / (debt) (net_cash_debt) | no | A | net cash Rs 136 Mn (net debt -136) | Mar 2026 net cash Rs 317.9 cr (DB, different basis, see Data gaps); thin net cash after a Rs 12,000 Mn QIP | B row 30 Sep 2026, p.12 |
| Total borrowings (total_borrowings) | no | A | Rs 3,213 Mn | Mar 2026 Rs 2,717 Mn; (d) +Rs 496 Mn, +18.3% | B row 30 Sep 2026, p.12 |
| Cash conversion cycle (cash_conversion_cycle) | no | A | 94 days | guided 90-110 days (inside the range); Mar 2026 84 days (deck); concall says 84 "a year earlier"; deck number used. Profile adds 73 days at Mar 2025 (deck p.20) | B row Sep 2026, p.12; guidance_working_capital_cycle |
| Inventory days (inventory_days) | no | A | 117 days | Mar 2026 86 days; (d) +31 days; management calls it intentional for the order book | B row Sep 2026, p.20 |
| Top 10 customers (top10_customer_share) | no | A | 85.2% of H1 revenue | FY26 76.4%; (d) +8.8 pp | B row H1 FY27, p.13 |
| Top 5 customers (top5_customer_share) | no | A | 76.5% of H1 revenue | FY26 62.2%; (d) +14.3 pp | B row H1 FY27, p.13 |
| Repeat customer revenue (repeat_customer_revenue) | no | G | 94.4% of H1 revenue | FY26 75.6%; rises with concentration, so it is the same fact seen twice | B row H1 FY27, p.13 |
| New customers onboarded (new_customers_onboarded) | no | A | 49 in H1 FY27 | FY26 131; FY25 147; FY24 171. Concall says 449; deck number used (see Data gaps) | B row H1 FY27, p.13 |
| ROCE annualised (roce_annualised) | no | A | 38.6% | no prior value in B; company-defined | B row Sep 2026, p.12 |
| ROE annualised (roe_annualised) | no | A | 31.4% | no prior value in B; workbook ROE (derived) for FY26 is 32.9% (pack s.1), a different definition | B row Sep 2026, p.12 |

**Balance sheet:** see net cash, borrowings, CCC and inventory rows above.
**Cash flow:** operating cash flow for H1 FY27: n/d (no row in B; the deck pages read give none). FY26 CFO Rs 171 cr vs net income Rs 206 cr (workbook, pack s.1).
**Profit (low weight):** Q2 FY27 net profit Rs 137 cr, Q1 Rs 85 cr, year-ago Rs 31 cr (pack s.2); marked G above.

Red marks: 0. Amber: 12. Green: 9 (the AI revenue figure appears twice, as the shared KPI and as the profile KPI).

### Guidance and earnings quality
- **Guidance kept.** "Management reaffirmed its FY27 revenue target of INR4,000 crores and said the second half should be judged through order-book visibility rather than simple quarter-to-quarter comparisons" (concall summary, 2026-10-29). Growth ambition 30-40% CAGR for 2-3 years (Plan file). Raised: no. Cut or withdrawn: no.
- The target implies H2 revenue of about Rs 1,857 cr, below H1's Rs 2,143 cr (d 4,000 - 2,143; deck p.11). Q2 alone was Rs 1,323 cr, (d) 71.2% of that implied H2 (1,323 / 1,857). Either the target is conservative or H2 billing is expected to fall back; management did not say which in the pack.
- Misses or cuts in the last 4 quarters: none found; the pack holds only the Q1 summary, which kept a 60% pipeline conversion guide and "no major capex expansion" (pack s.4).
- Working-capital guide: CCC 90-110 days expected to persist; actual 94 is inside it.
- One-offs and other income: other income Rs 13 cr in Q2 vs PBT Rs 183 cr (d 7.1%, pack s.2); no one-off flagged in the sources. Depreciation Rs 4 cr and interest Rs 24 cr in Q2 (pack s.2); interest is large against EBITDA of Rs 197 cr (d 12.2%, 24 / 197).
- Profit vs operating cash flow: H1 CFO not available. FY26 CFO Rs 171 cr vs net income Rs 206 cr (d CFO is 83% of NI). Equirus (via news, 2026-11-11) says the company needs to "tighten its working capital and FCF generation on a consistent basis".
- Net debt direction: net cash Rs 136 Mn at 30 Sep 2026 (deck p.12) vs net cash Rs 317.9 cr at 31 Mar 2026 (DB FY-end, pack s.C); borrowings rose to Rs 3,213 Mn from Rs 2,717 Mn while QIP money was in hand (deck p.12, p.21). The two net-cash numbers are on different dates and may not share a definition. Shown, not resolved.
- Receivables and working capital: receivable days fell to 62; inventory days rose to 117 from 86; QIP working-capital allocation Rs 9,705 Mn of which Rs 7,667 Mn used (profile break signal, deck p.21).

### Return since the last rebalance
-2.4% (2026-09-17 to 2026-12-03), vs benchmark -8.6 pp; contribution -0.17 pp; peers (4) 2.1% (pack s.3, returns_SCNM_0027.csv). Split as printed: sub-sector -4.0 pp, stock-specific -4.5 pp; a separate benchmark figure is not printed (the two parts sum to (d) -8.5 pp, matching -8.6 pp to rounding). Price on 2026-12-02: close Rs 4,227.70, 3-month -17.7%, 27.3% below the 52-week high (pack s.1).
Cause of the stock-specific part: no single cause found. Dated items that coincide: 2026-11-06 a 7% one-day and 15% seven-day fall tied by the article to a global AI/tech sell-off and valuation worries (P/E 58-70x) (news); 2026-11-11 Equirus working-capital remark; 2026-11-11 a rebound of nearly 8% on Nvidia's fall and strong Q2 (news). The results themselves (2026-10-24) were record. The sell-off link is partly sector-wide, so it is not a clean stock-specific cause.

### The story
1. **Investment hypothesis.** Management: "integrated design and engineering capabilities, in-house manufacturing and end-to-end solution deployment expertise, Netweb is well positioned" for sovereign compute (deck p.5). Street: BofA initiated Buy, TP Rs 5,000, 34.5% upside, 40% revenue CAGR FY26-FY29 (news 2026-11-11); ICICI Securities Buy TP Rs 5,990 and IIFL Capital Buy TP Rs 5,700, targets for Sep 2027 (news 2026-11-18); ICICI's Q1 report had TP Rs 5,360 (pack s.6); no Q2 broker report in S3. Workbook: 3 recommendations, buy ratio 1 (pack s.1). What has to be true: AI Systems demand (India AI mission, NSM 2.0, C-DAC RFP) keeps converting at about 60% of pipeline; margins hold around 14-15%; working capital stays inside 90-110 days.
2. **Catalysts.** Vera Rubin commercial sales "by January" (year not stated) (Plan file); Q3 FY27 results; NSM 2.0 (management aims for "potentially more than half of the program's outlay" over five years); C-DAC empanelment RFP; first bank customers (SBI, IDFC First Bank); remaining QIP proceeds, Rs 4,256 Mn unutilised (deck p.21).
3. **Risks, ranked.** (a) Customer concentration: top 5 at 76.5% (shows in top5_customer_share). (b) AI Systems dependence: 59.9% of H1 revenue (deck p.10). (c) Working capital: CCC above 110 or inventory days above 117. (d) H2 lumpiness: H2 implied below H1 (d above) and orders are lumpy. (e) Valuation sensitivity (context, see price section). (f) Liquidity hard check.
4. **QS 8.0 (previous 7.8, 2026-09-07).** MGS 8 (prev 9), RSS 8 (8), NPS 8 (8), NNS 8 (7); BOS and BRS NA (no broker score), so the composite uses 4 of 6 dimensions (pack s.5). Agree: no red marks, record delivery. Differ: QS RSS says the build is "operational, not distress-driven" and notes "no meaningful cash-flow blockage"; our marks put the balance-sheet, working-capital and concentration rows at A because borrowings rose 18.3% (d) and inventory days rose 31 (d), and top 5 rose 14.3 pp (d). QS is context, not a mark.
5. **Bear case not in the marks.** Concentration in few buyers while repeat-customer share is 94.4%, so a single delayed government or CSP order moves a quarter. Management declined size or timing for physical AI and quantum. The valuation sits well above the industry-group median (see below). Taiwan R&D subsidiary (100% owned, approved by the board; Plan file): it is a cost and capability step with no revenue number; I do not think it changes the thesis. Nothing material found in none of the sources except the net-cash gap noted under Data gaps.

### What the price assumes (context, not marks)
**valuation method: proposed (awaiting manager approval).** Primary: P/E on 5-year average EPS and order-book cover. Cross-check: EV/EBITDA TTM, receivable days, ROCE. P/B not used (profile).
- Market cap Rs 25,132.6 cr (2026-12-02). P/E LTM 68.69x vs GICS industry-group median 44.04x (a peer-group median, not Netweb's own history). P/E on 5-year average EPS 254.03x; LTM EPS Rs 63.89 vs 5-year mean EPS Rs 16.6428 (3.839x) (pack s.C, DB freeze 2026-12-04). Forward P/E 1y / 2y 58.5 / 47.5 (workbook). P/B 34.75x.
- EV/EBITDA TTM 48.37x (EV Rs 24,814.8 cr; EBITDA TTM Rs 513.0 cr for Dec 2025-Sep 2026; net debt at FY-end 31 Mar 2026, net cash Rs 317.9 cr). With the company's later net cash of Rs 136 Mn (Rs 13.6 cr, deck p.12) the figure is (d) 25,132.6 - 13.6 = 25,119.0 / 513.0 = 48.96x. I treat the deck figure as the later dated one.
- Order-book cover (not computed by code; derived here): Rs 2,629 cr / TTM revenue Rs 3,722 cr (d 805 + 774 + 820 + 1,323) = 0.71x.
- Questions the numbers raise. Does EPS keep running at about 3.8 times its 5-year average? Workbook estimates show FY1 / FY2 EPS growth of 13.0% / 39.3%; can that be met if H2 revenue is guided below H1? Does the 60% pipeline conversion persist?
- Shareholding 2026-11-20 vs 2026-08-31: promoter 64.16% (-2.82 pp), MF 6.68% (+1.21 pp), FII 9.47% (+0.20 pp); pledge not found. A QIP was raised in the period (deck p.5), but no source ties it to the promoter fall. Street: 3 recommendations, buy ratio 1.
- Dividend yield 0.07% (screener, 2026-12-09).

### Data gaps
- Gaps this cycle (pack): broker (none for Q2FY27); investor deck not in S3, filled from screener.in raw text.
- Pledge: not_found in stock_master (promoter pledge unknown).
- Capex plan, dividend, physical AI and quantum monetisation: not disclosed (guidance rows, 2026-10-29).
- Share count and market price are not in deck or concall.
- H1 FY27 operating cash flow: no row; not found.
- Conflicts shown, not resolved: new customers 49 (deck p.13, used) vs 449 (concall Pos file); CCC comparison "84 days a year earlier" (concall) vs "84 at Mar 2026" (deck p.20, used); unutilised QIP Rs 4,256 Mn (deck p.21, used) vs about Rs 403 cr (concall); net cash Rs 136 Mn (deck, used) vs Rs 14 cr (concall), a small gap, flag dropped.
- Possible row problem, not overwritten: DB `code_cash_st_investments` Rs 1,133.69 cr at 2026-09-30 vs deck free cash Rs 3,464 Mn (Rs 346.4 cr, p.12). Large gap; the deck is used. Also, unutilised QIP (Rs 4,256 Mn) is above deck free cash (Rs 3,464 Mn); the pack does not say where the rest sits.
- Net cash of Rs 317.9 cr (Mar 2026, DB) vs Rs 13.6 cr (Sep 2026, deck): the definitions may differ (deck includes leases).
- AI & DC: no number for DC revenue or MW. The tier rests on the AI Systems revenue share.
- Previous-cycle status of the liquidity fail, and the independent liquidity cross-check, are not in the pack.
- Last-cycle thesis, card, decision log: none (setup quarter).
- Profile stale item: Taiwan subsidiary, covered in the story, point 5.

## Lens: ai_dc
**Role:** held (start weight 6.89%). **Sub-sector:** compute_it (review group inside_dc).
**Theme fit:** tier **pure_play** by the theme's measure (AI/HPC compute share: AI Systems is 58.4% of Q2 revenue, Rs 7,731 Mn of Rs 13,233 Mn, deck p.5; 59.9% of H1, deck p.10). The share is AI systems, not DC revenue; no DC revenue, MW or DC order value is disclosed. Grades: concall B, PPT B, broker D, news C.
- Concall B: "global cloud service providers (CSPs), data centre operators, enterprises, and Neocloud providers are expanding GPU-intensive infrastructure" (Q2 FY27 deck p.5 text, repeated in the concall Plan file); also "AI-ready DC expansion driving sovereign private cloud demand" and supply of private cloud/HCI "to colocation operators, cloud providers and enterprises" (deck p.14). DC operators are named as customers, with no number.
- PPT B: deck p.5 and p.14 as quoted; product line "Data Centre servers" (deck p.8, p.9).
- Broker D: no Q2FY27 broker report in S3.
- News C: articles cite AI infrastructure demand and order book; none quantifies data-centre exposure.
- The tier rests on grade B evidence (not on C/D alone), so the "tier rests on grade C/D only" HOLD-REVIEW rule does not fire.
**Rule result:** HOLD-REVIEW because a hard check fails (liquidity_check_pass, 88.14 vs 90); no core KPI is red, no EXIT line fires. **Call: HOLD-REVIEW** (same as the rule).
**Why:** record delivery against guidance with no red marks; AI Systems revenue +1,068.1% YoY (deck p.5); order book up QoQ. **Main worry:** working capital and concentration (CCC 94, inventory 117, top 5 at 76.5%) in a lumpy business, plus the liquidity fail.
**Next-quarter triggers (from break_signals):**
1. Cash conversion cycle above 110 days (top of the 90-110 guide) at the Q3 FY27 results; or inventory days above 117 with borrowings above Rs 3,213 Mn -> REVIEW. KPI cash_conversion_cycle, shared: no.
2. Order book below Rs 26,290 Mn at Q3 FY27, or the Rs 4,000 cr FY27 target cut or withdrawn -> REVIEW. KPI order_book, shared: yes (if this ever rises to an EXIT / HOLD-REVIEW trigger on a sector-wide move, the portfolio stage can raise a D-item).
3. Top 10 customers above 85.2% of H1 revenue, together with receivable days above 62, at Q3 FY27 -> REVIEW. KPI receivable_days_concentration (shared: yes) with top10_customer_share (shared: no).
**Thesis:** proposed (first cycle). Drivers: (1) AI Systems revenue growth (ai_gpu_revenue); (2) order book and pipeline conversion (order_book, pipeline); (3) operating margin at 13-15% (gross_ebitda_margin); (4) CCC inside 90-110 (cash_conversion_cycle). Kill criteria: FY27 target cut or withdrawn; order book falling two quarters running; CCC above 110 with borrowings rising; AI & DC tier below medium. If broken but still on theme: a proposed new thesis would go to the manager, not applied silently.
