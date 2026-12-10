"""Marks and card text for the Dec-26 Metal Tracker review (Q2 FY27). Source of truth for the grid, the cards and
data/marks_Q2FY27.csv. Marks follow the DRAFT rules in metal_tracker/CLAUDE.md (unconfirmed, decision M3).
Mark: G / A / R. A trailing * = rests on a management statement or inference (no disclosed figure).
A trailing ! = data-quality caveat on the number. Evidence files: data/evidence/<TICKER>_evidence_Q2FY27.md
(every number below was taken from them; page references are theirs). "(d)" = derived by the analyst."""

KPIS = ["Volume", "EBITDA per tonne / spread", "Capacity and capex", "Balance sheet", "Cash flow", "Profit (low weight)"]

S = {}

S["JSWSTEEL"] = dict(
    name="JSW Steel", w=9.27, ret=5.3, vs_nm=12.5, call="HOLD", mech="HOLD",
    qs="6.8 (1-Dec; 6 of 6; Sep 7.8)", brokers="2 Buy, TP Rs 1,460-1,515",
    thesis="Scale steel maker that is de-levering fast (net debt/EBITDA 1.28x) while ramping BF-3; the cost line is the worry.",
    marks=[
        ("G", "7.46 mt: +13% YoY, +19% QoQ. FY27 28.6 mt reiterated (H2 needs 14.89 vs H1 13.71)", "DECK p.25, p.28; CALL p.5"),
        ("A", "Rs 13,326 (d): +24% YoY, -11% QoQ (Q1 Rs 14,997)", "DECK p.33, p.25 (d); BRK 38d94e16 p.1"),
        ("G", "Capex Rs 22,000-24,000 cr reiterated (H1 11,136); BF-3 at ~90%; slurry pipeline Mar-27; pipeline raised to Rs 1.48 lakh cr", "DECK p.40-41; CALL p.4-5"),
        ("G", "Net debt/EBITDA 1.28x (Q1 1.46x); net debt Rs 44,482 cr, down 1,675 cr QoQ", "DECK p.37"),
        ("G*", "OCF n/d. CFO: free cash generated in Q2 despite ~Rs 6,500 cr capex", "CALL p.13"),
        ("G", "PAT Rs 5,359 cr: +14% QoQ, +222% YoY (proforma base)", "DECK p.33"),
    ],
    promise=[
        ("Upgrade only if Q2 EBITDA/t above Rs 15,000", "NOT DELIVERED", "Rs 13,326 (d)"),
        ("Coking coal +$12-15/t in Q2", "SMALLER", "about +$10/t (CALL p.3); Q3 guided +$25/t"),
        ("Capex Rs 22,000-24,000 cr", "DELIVERED so far", "H1 11,136 (DECK p.40)"),
        ("Debt/EBITDA to 2-2.5x", "DELIVERED (ahead)", "1.28x (DECK p.37)"),
        ("Up to Rs 14,000 cr QIP/NCD raise", "NO EVIDENCE", "no mention in deck or call"),
    ],
    flags="All model checks pass; finlens ASM clean (6-Dec). QS down 1.0. EBITDA/t differs by broker (Systematix Rs 13,920 vs Rs 13,326): DQ-JSW-2.",
    why="Volume, leverage and profit are all ahead; EBITDA/t fell only on a cost step-up that management says it will offset.",
    worry="Coking coal guided up ~$25/t in Q3, and the capex pipeline rose by about Rs 18,000 cr.",
    trigger="Q3 adjusted EBITDA/t below Rs 13,326 with the coal rise not offset, or FY27 sales guide cut below 28.6 mt -> REVIEW",
    nextq=["Q3 adj EBITDA/t against Rs 13,326 (CALL p.5, p.7)", "Q3 sales above 7.46 mt; FY27 28.6 mt kept (H2 needs 14.89 mt)",
           "Net debt/EBITDA below 1.5x while capex tracks Rs 22,000-24,000 cr", "Slurry pipeline by Mar-27; three Karnataka mines by Q4 FY27", "Dolvi Ph-III on schedule for Sep-27"],
)

S["TATASTEEL"] = dict(
    name="Tata Steel", w=5.00, ret=-12.2, vs_nm=-5.0, call="HOLD-REVIEW", mech="HOLD-REVIEW",
    qs="6.7 (1-Dec; 6 of 6; Sep 5.9)", brokers="7 Buy, 1 Accumulate, TP Rs 180-235 (Axis 210->180, MOSL 220->190)",
    thesis="India EBITDA of Rs 17,790/t and net debt/EBITDA 2.4x; Europe losses and the APL Apollo transaction are the swing factors.",
    marks=[
        ("A", "Consolidated 7.92 mt: flat YoY (7.91), +9% QoQ. India 5.98 mt +8% YoY. No group volume guide (Netherlands ~6 mt FY27)", "PRES p.20; PR p.1; TR p.8"),
        ("G", "Consolidated Rs 13,462: +4% QoQ, +17% YoY (11,518). India Rs 17,790 is -7% QoQ", "PRES p.20; PR p.1"),
        ("A", "NINL 4.8 mtpa on track (FY2030). UK EAF 'in line with plan', but UK break-even pushed to Q4 and capex may rise (grid delay)", "TR p.4-5, p.7, p.11"),
        ("A", "Net debt Rs 91,423 cr, 2.4x (Mar-26 2.30x); gross debt up ~Rs 2,200 cr QoQ incl. leases", "PR p.1; PRES p.18, p.22; TR p.5"),
        ("A", "OCF before capex 5,160 less capex 3,280 = +1,880 (d) before ~4,989 cr dividend; YoY n/d", "TR p.5; PR p.1-2"),
        ("A", "PAT Rs 3,700 cr: +16% YoY, +55% QoQ; includes a Rs 349 cr exceptional gain (Q1: Rs 345 cr loss)", "PRES p.20"),
    ],
    promise=[
        ("Dutch DSP curtailment not permanent", "DELIVERED", "DSP restarted early Aug at rated capacity (TR p.4)"),
        ("Europe EBITDA not negative at H1", "PARTIAL (two readings)", "NL H1 +EUR 76m, UK H1 -GBP 83m; Rs sum -231 cr H1 (d, before eliminations); company gives no combined Europe figure"),
        ("Outcome of Dutch criminal proceedings", "NO EVIDENCE", "not in TR, PR or PRES"),
        ("Record auto and specialty volumes", "DELIVERED", "~1.1 mt best-ever 2Q (PR p.2)"),
        ("NINL 4.8 mtpa", "DELIVERED (on schedule)", "FY2030 (TR p.4)"),
        ("Port Talbot EAF delayed 6-12 months", "NO EVIDENCE of new date", "'in line with plan' (TR p.5)"),
    ],
    flags="All model checks pass. Transaction: -8.2% on 23-Nov (announcement); restructured 1-Dec (reported by news and 4 brokers, no filing in the pack). EU 9.5% anti-dumping on Indian cold-rolled (16-Nov). Proxy-adviser and SEBI related-party scrutiny (26-27 Nov).",
    why="India earnings are strong, Netherlands is back to positive EBITDA, and ratings are Buy across 8 reports.",
    worry="UK lost GBP 56m in Q2, and the APL Apollo deal could cost Tata about Rs 26,442 cr gross (Axis) with CCI and SEBI approvals pending.",
    trigger="Netherlands EBITDA negative in Q3, or net debt/EBITDA above 2.5x at Dec-26 -> REVIEW; UK not near break-even in Q4 -> EXIT",
    nextq=["Q3 India EBITDA/t above Rs 17,790 with deliveries at or above 5.98 mt", "Netherlands FY27 ~6.0 mt and positive EBITDA in Q3 and Q4; JLoI outcome by 1-Mar-27",
           "UK Q4 deliveries 500-600 kt, EBITDA near break-even (Q2: -GBP 56m)", "Cost savings: Rs 5,347 cr more in H2 to reach Rs 7,140 cr", "Net debt/EBITDA at or below 2.5x at Dec-26; open-offer completion"],
)

S["JINDALSTEL"] = dict(
    name="Jindal Steel", w=7.93, ret=1.3, vs_nm=8.5, call="HOLD-REVIEW", mech="HOLD-REVIEW",
    qs="8.0 (1-Dec; 4 of 6, no news dims; Sep 7.5)", brokers="3 Buy, TP Rs 1,225-1,286 (two cut)",
    thesis="Angul ramp is driving +27% volumes and deleveraging to the 1.5x target, but EBITDA/t is slipping.",
    marks=[
        ("A", "2.38 mt: +27% YoY, +7% QoQ. FY27 sales 'lower end 10.5 mt' needs H2 5.89 mt (+28% vs H1 4.61)", "DECK p.11; CALL p.16-17 (d)"),
        ("A", "Adjusted Rs 10,529: +5% YoY (10,010), -12% QoQ (11,937)", "DECK p.19-20"),
        ("A", "Angul BF ~10,000 tpd in Oct (Q1 text ~11,000; design 13,000; plan 12,000 by Dec); slurry pipeline started late Oct, not Sep; DRI-2 June 2027 'may delay'", "CALL p.4, p.8, p.12, p.17-18"),
        ("G", "Net debt Rs 14,786 cr, 1.51x (Q1 1.71x); target below 1.5x", "DECK p.19, p.24"),
        ("G*", "OCF n/d. Net debt fell Rs 1,141 cr after Rs 1,228 cr capex, so FCF positive (inferred)", "DECK p.24; CALL p.6"),
        ("A", "PAT Rs 771 cr: +21% YoY, -9% QoQ; H1 -24% YoY", "DECK p.19-20"),
    ],
    promise=[
        ("Drop if Q2 EBITDA/t below Rs 11,937", "NOT DELIVERED", "Rs 10,529 (DECK p.19)"),
        ("Angul BF ~11,000 tpd vs 13,000 design", "NOT DELIVERED", "~10,000 tpd in Oct (CALL p.4); different dates, DQ-JST-3"),
        ("Value-added mix up to 66%", "NOT DELIVERED on 57%", "management says >65% on another basis (CALL p.15)"),
        ("Net debt Rs 15,927 cr (1.71x) vs sub-1.5x", "PARTIAL", "Rs 14,786 cr, 1.51x"),
        ("Slurry pipeline ~Rs 700/t from September", "PARTIAL", "commissioned late Oct (CALL p.8, p.12)"),
        ("Captive ore ~40% by FY27-end", "NO EVIDENCE", "Roida blocked pending forest right-of-way (CALL p.8)"),
    ],
    flags="All model checks pass; finlens ASM clean. No news items since 16-Sep. QS rests on 4 of 6 dimensions. Angul 11,000 vs 10,000 tpd and value-added 57% vs 65% not reconciled.",
    why="Volume, leverage and profit direction are fine and the stock is +8.5 pp ahead of Nifty Metal.",
    worry="Its own Sep-26 'drop' condition on EBITDA/t was breached, and Q3 coking coal is guided +$20-25/t.",
    trigger="Q3 adjusted EBITDA/t below Rs 10,529 (second miss) together with H2 production guide under ~6 mt -> EXIT",
    nextq=["Q3 adj EBITDA/t above Rs 10,529", "Angul BF at 12,000 tpd by Dec-26; H2 production ~6 mt", "Net debt/EBITDA at or below 1.5x at Dec-26; capex inside Rs 7,500-10,000 cr",
           "Value-added mix against 57%; TMT ~120 kt a month", "Slurry saving visible (Rs 700/t); Roida clearance by ~Jan-27"],
)

S["SAIL"] = dict(
    name="SAIL", w=6.78, ret=-8.2, vs_nm=-1.0, call="HOLD-REVIEW", mech="HOLD-REVIEW",
    qs="6.5 (1-Dec; 6 of 6; Sep 7.5)", brokers="1 Buy (TP 204), 1 Accumulate (180), 1 Hold (172)",
    thesis="Prices turned up in October (+Rs 4,000/t) but the FY27 volume guide was cut and coal costs rose; two catalysts from last quarter have no evidence.",
    marks=[
        ("R", "5.2 mt: +5% YoY, +24% QoQ. FY27 saleable sales guide cut to ~21 mt from ~22.5 (H1 9.33 mt, -2%)", "DECK p.2, p.18; CALL p.6"),
        ("A", "Rs 8,771 (d): +52% YoY (5,773), -16% QoQ (10,396). No company per-tonne figure", "DECK p.20 (d)"),
        ("A", "FY27 capex Rs 15,000 cr kept (H1 ~5,500); external ore-sales target lowered to 7-8 mt from 10; Tasra coal Jan-27; no capacity added in Q2", "CALL p.8-9, p.15"),
        ("G", "Borrowings Rs 20,583 cr (Q1 21,729), D/E 0.34x. Net debt n/d (gross/LTM EBITDA 1.26x, d)", "DECK p.24"),
        ("A", "OCF n/d; H1 capex ~5,500; broker FY27E FCF -Rs 1,223 cr (estimate)", "CALL p.8; BRK b3adada2 p.5"),
        ("G", "PAT Rs 1,774 cr: +8% QoQ, x4.2 YoY (427)", "DECK p.20"),
    ],
    promise=[
        ("FY27 volume guide ~22.5 mt", "NOT DELIVERED", "cut to ~21 mt (CALL p.6)"),
        ("Buy after first ore-auction tranche clears", "NO EVIDENCE", "'auction' absent from deck, call and brokers"),
        ("~32 MT sub-grade inventory monetised", "NO EVIDENCE", "future plan only (CALL p.10)"),
        ("$350 mn Krakatau stainless JV", "NO EVIDENCE", "no mention in any Q2 source"),
        ("NSR down Rs 1,000-2,000/t in Q2", "PARTIAL", "direction confirmed, size n/d"),
        ("Capex Rs 15,000 cr; borrowings Rs 21,729 cr", "DELIVERED so far", "H1 5,500; borrowings 20,583"),
    ],
    flags="All model checks pass. QS down 1.0. EBITDA: company Rs 4,561 cr vs brokers Rs 4,216-4,220 cr (DQ-SAIL-5). Net debt, OCF and Q2 capex not disclosed.",
    why="Profit and balance sheet are improving and Q3 price levels are higher; the rest is volume.",
    worry="Volume guide cut and Q3 imported coking coal near Rs 23,850/t.",
    trigger="Q3 sales below 5.2 mt (H2 needs 11.67 mt) or borrowings above Rs 20,583 cr at Dec-26 -> EXIT",
    nextq=["Q3 EBITDA/t against Rs 8,771 (d), with Oct NSR +Rs 4,000/t", "Q3 sales above 5.2 mt; H2 needs 11.67 mt for 21 mt", "Borrowings below Rs 20,583 cr at 31-Dec-26",
           "Tasra coal Jan-27; external ore sales on track to 7-8 mt", "Steel inventory toward 1.2-1.3 mt by Mar-27; FPO timing"],
)

S["SHYAMMETL"] = dict(
    name="Shyam Metalics", w=10.59, ret=28.7, vs_nm=35.9, call="HOLD", mech="HOLD",
    qs="8.5 (1-Dec; 4 of 6, no broker; Sep 8.5)", brokers="None in DB; UBS Buy, TP Rs 1,550 via news only",
    thesis="Fast-growing multi-metal group (revenue +33%, volume +26%) with almost no net debt; Q2 profit was lifted by a depreciation change, and it fails the model's MF check.",
    marks=[
        ("G", "15.49 lakh t: +26% YoY, +12% QoQ. FY27P 61.62 lakh t needs H2 32.30 (+10% vs H1 29.32)", "DECK p.48; CALL p.7"),
        ("A", "Operating EBITDA/t Rs 5,313 (d): +21% YoY (4,400), -4% QoQ (5,534). Blended across metals, not comparable with steel-only peers", "DECK p.39, p.48 (d)"),
        ("G", "Foil line +18,000 tpa commissioned Jul-26; coal block Jul-27; Odisha stainless Mar-29; balance capex Rs 8,864 cr over 2-3 yrs", "DECK p.22, p.26-29; CALL p.4-7"),
        ("G", "Net debt Rs 192 cr, 0.12x (Mar-26: net cash Rs 378 cr). Rule overlap noted (decision D5)", "DECK p.45, p.40"),
        ("G", "H1 OCF 1,544 less capex 1,291 = +253 (d); FY26 -23 (d)", "DECK p.47"),
        ("A", "PAT Rs 511 cr: +96% YoY, +46% QoQ. Depreciation 110 vs 265 cr explains 155 of the 189 cr QoQ rise in PBT", "DECK p.37, p.39; CALL p.6"),
    ],
    promise=[
        ("Revenue +23% in Q1; FY27 growth guide >20%", "DELIVERED so far", "Q2 +33%, H1 +28% (DECK p.39, p.48)"),
        ("EBITDA margin 14.9% in Q1", "PARTIAL", "Q2 14.4% (CALL p.6)"),
        ("Sambalpur foil line commissioned", "DELIVERED", "18,000 tpa, Jul-26 (DECK p.22)"),
        ("Colour-coated plant lifts cold rolling 60%", "NO EVIDENCE", "CR coil 11% of revenue (DECK p.41)"),
        ("Free cash flow negative every year since FY23", "PARTIAL", "H1 +253 cr (d); FY24 capex 88% of OCF (DQ-SHY-4)"),
    ],
    flags="**MODEL CHECK FAIL: MF-SDP** (MF holding 1.7642% vs cut-off 2.5, and 2.0 in model_final). ASM clean. No broker report in the DB. Depreciation method changed to straight-line this quarter; prior periods not restated (DQ-SHY-2).",
    why="Growth, cash flow and balance sheet all mark well and the stock is the basket's biggest contributor (+3.04 pp).",
    worry="Fails the MF-SDP model check at 10.59% weight, no broker coverage, and Q2 PAT is flattered by the depreciation change.",
    trigger="MF holding still below 2% in the Dec shareholding pattern (mid-Jan), or Q3 PAT falls at constant depreciation -> REVIEW",
    nextq=["Q3 volume above 15.49 lakh t; FY27P 61.62 lakh t needs H2 32.30", "Operating EBITDA above Rs 823 cr; EBITDA/t above Rs 5,313",
           "Depreciation run-rate (Q2 Rs 110 cr) and PAT at constant depreciation", "Net debt at Dec-26 against Rs 192 cr; H2 OCF after capex positive", "MF holding in Dec-26 shareholding pattern; first broker report"],
)

S["WELCORP"] = dict(
    name="Welspun Corp", w=9.50, ret=-1.7, vs_nm=5.6, call="HOLD-REVIEW", mech="EXIT (draft ASM rule)",
    qs="8.2 (1-Dec; 6 of 6; Sep 7.5)", brokers="1 report: Systematix Buy, TP Rs 2,713",
    thesis="Record order book (~Rs 50,000 cr), net cash Rs 3,887 cr and intact guidance; domestic pipe volumes are falling and the stock is on ASM Stage I.",
    marks=[
        ("R!", "Four reported lines 305 kmt vs 374: -18.5% YoY (line pipe -21.8%, DI pipe -29.1%); no volume guidance. Read from chart images", "PPT p.7-8"),
        ("A", "EBITDA/t not disclosed. EBITDA margin on revenue 16.8% (d): +2.5 pp YoY, -1.7 pp QoQ (18.5%)", "PR p.2; RES p.9 (d)"),
        ("G", "KSA LSAW and DI plants ready Q3 FY27; US +225 kmtpa spiral by Mar-28 (USD 115 mn); Jordan JV USD 125 mn", "TR p.3, p.7, p.17"),
        ("G", "Net cash Rs 3,887 cr (Q1 2,336)", "PPT p.11; RES p.12-13"),
        ("G!", "H1 OCF 3,108 cr vs -99 cr; after capex +1,623 (d). But +2,708 cr came from other current liabilities", "RES p.14-15"),
        ("G", "PAT Rs 499 cr: +13% YoY; H1 ex-exceptional 997 cr, +26%", "PPT p.12; RES p.9"),
    ],
    promise=[
        ("Q1 record EBITDA Rs 756 cr held", "DELIVERED", "Rs 782 cr (+3.4% QoQ)"),
        ("ROCE above 20%", "DELIVERED", "22.7% (PPT p.11)"),
        ("Order book to ~Rs 42,000 cr on the USD 1.8 bn award", "DELIVERED", "~Rs 50,000 cr (PPT p.14)"),
        ("India demand muted", "CONFIRMED", "DI -29%, line pipe -22% (PPT p.7)"),
        ("Upgrade when US realisations hold near $300/t", "NO EVIDENCE", "no US realisation in PPT, PR or TR"),
        ("Promoters sold 2.4% at Rs 2,275", "NO EVIDENCE of change", "no later transaction found"),
    ],
    flags="**ASM Stage I**: finlens 6-Dec (listed 4-Dec) and NSE list 27-Nov (LTASM-I), but the model passes it because its ASM check counts only some stages (DQ-WEL-8). Working-capital days -49 (Investor Day deck) conflict with positive trade working capital in the statements (DQ-WEL-9). H1 capex stated three ways (DQ-WEL-4).",
    why="Order book, net cash, ROCE and guidance are all ahead; EBITDA guide Rs 2,850 cr needs only Rs 656 cr a quarter in H2 against Rs 756-782 cr so far.",
    worry="ASM Stage I listing (the draft rule exits on it), falling domestic pipe volumes, and H1 cash flow resting on other current liabilities.",
    trigger="Still on the NSE ASM list at the next update -> EXIT under the draft rule; Q3 EBITDA below Rs 656 cr -> REVIEW",
    nextq=["Q3 EBITDA at or above Rs 656 cr (run-rate for the Rs 2,850 cr guide)", "Order book at or above Rs 50,000 cr at Dec-26", "KSA plants commissioned by 31-Dec-26",
           "Line-pipe volume at or above 197 kmt; DI exports replacing domestic", "Net cash at or above Rs 3,800 cr; ASM status"],
)

S["JSL"] = dict(
    name="Jindal Stainless", w=9.41, ret=-3.2, vs_nm=4.0, call="HOLD-REVIEW", mech="HOLD-REVIEW",
    qs="6.7 (1-Dec; 6 of 6; Sep 7.5)", brokers="DB: none for Q2 (latest 5-Aug). S3 QS source lists three Q2 notes (anchor 24-Oct), all Buy: ICICI Rs 835, Systematix Rs 849, Motilal Rs 910 vs CMP ~Rs 685 (notes not in the DB: source conflict)",
    thesis="Stainless leader with strong EBITDA/t (Rs 21,600) and low leverage; the volume growth guide was cut and Chinese imports remain the risk.",
    marks=[
        ("R", "664 kt: +2.5% YoY, +14% QoQ. FY27 volume guide cut to 4-6% from 7-9%; H1 -2%", "JSON p.4, p.6; CALL p.6"),
        ("A", "Rs 21,600: +1% YoY (flat), -6% QoQ (22,900). FY27 guide raised to Rs 20,000-22,000 from 18,000-20,000", "JSON p.7; CALL p.6"),
        ("A", "FY27 capex Rs 2,400-2,600 cr kept (H1 1,555); FY29 3.5 mtpa 'intact'; HAPL line commissioning by year-end; Maharashtra 'another quarter or two'", "CALL p.5-6, p.13"),
        ("G", "Net debt Rs 3,121 cr, 0.55x (Mar-26 3,040, 0.55x). Above its own Rs 2,500-2,800 cr guide (DQ-JSL-3)", "JSON p.8, p.13; CALL p.6"),
        ("A", "OCF n/d; H1 capex 1,555 vs EBITDA 2,762; net debt about flat", "JSON p.12-13"),
        ("A", "PAT Rs 898 cr: +11% YoY, +17% QoQ; includes Rs 116 cr exceptional gain (PBT ex-exceptional +2% YoY)", "JSON p.12"),
    ],
    promise=[
        ("Volume recovery after Q1 disruption", "DELIVERED QoQ, PARTIAL YoY", "+14% QoQ; H1 -2%"),
        ("Industrial gas supply normal", "DELIVERED", "'stable during Q2' (CALL p.4)"),
        ("Propane/LPG cost recovery", "NO EVIDENCE", "no figure (CALL p.14)"),
        ("EBITDA/t within Rs 18,000-20,000", "DELIVERED (above)", "Rs 21,600; range raised"),
        ("Full-year volume guide 7-9%", "NOT DELIVERED (cut)", "4-6% (CALL p.6)"),
    ],
    flags="All model checks pass; finlens ASM clean. DB has no Q2 broker report, but S3 holds three Q2 notes (see Brokers); no official PDFs (processed deck and call only). Net debt guide vs actual unexplained (DQ-JSL-3); utilisation only an analyst's 89-90%.",
    why="Unit economics are strong, net debt is 0.55x EBITDA and the stock is 4.0 pp ahead of Nifty Metal.",
    worry="Volume guide cut; low-end 4% needs H2 volume +10-14% YoY; DGTR anti-dumping decision still pending.",
    trigger="Q3 volume below 664 kt or a further volume-guide cut -> EXIT; no anti-dumping decision by 28-Mar-27 with imports rising -> REVIEW",
    nextq=["Q3 volume at or above 664 kt (H2 needs ~710-735 kt a quarter, d)", "EBITDA/t inside Rs 20,000-22,000; export share at 11% or more",
           "DGTR decision by 31-Dec (hoped) or 28-Mar-27 (deadline)", "Net debt within Rs 2,500-2,800 cr at Mar-27 (Sep: 3,121); capex within guide", "HAPL commissioning started by Mar-27"],
)

S["HINDALCO"] = dict(
    name="Hindalco", w=8.46, ret=-6.4, vs_nm=0.9, call="HOLD", mech="HOLD",
    qs="7.3 (1-Dec; 6 of 6; Sep 7.2)", brokers="4 Buy, TP Rs 1,150-1,204",
    thesis="India aluminium margins near record and leverage 1.80x; net debt reached the guided peak and costs are rising.",
    marks=[
        ("A", "Aluminium upstream 345 kt: +1% YoY, +3% QoQ. Novelis 919 kt, -2% YoY. No volume guidance", "JSON p.27-28"),
        ("A", "India upstream EBITDA $2,125/t: +40% YoY, -9% QoQ (2,331). Cost +5% QoQ, another ~+5% guided for Q3", "JSON p.28; raw p.9"),
        ("G*", "Bay Minette: first CRC Sep-26, hot-mill coil Q4, shipments Q1 FY28; India FY27 capex Rs 12-13k cr. Prior dates n/d", "JSON p.32; raw p.8, p.11, p.15"),
        ("G", "Net debt/EBITDA 1.80x (Q1 1.95x). Net debt Rs 80,435 cr, +2,940 QoQ; Novelis ~4.7x (broker), ~4x guided for Q4", "JSON p.25"),
        ("A", "H1 OCF 23,319 (+57%) less capex 20,719 (+83%) = +2,600 (d), below H1 FY26 ~+3,500 (d)", "raw p.7; JSON p.25"),
        ("A", "PAT Rs 7,533 cr: +59% YoY, +7% QoQ; includes copper one-offs Rs 350-400 cr, +Rs 284 cr exceptional, ~Rs 130 cr pot-relining capitalised", "JSON p.36; raw p.11-12"),
    ],
    promise=[
        ("Net debt peaks and turns at Q2", "NOT DELIVERED", "Rs 80,435 cr vs 77,495; ratio improved 1.95x -> 1.80x (PARTIAL)"),
        ("Peak net debt guided near Rs 80,000 cr", "DELIVERED as a level", "Rs 80,435 cr"),
        ("Novelis at 4.5x", "NOT DELIVERED", "~4.7x (broker); ~4x guided Q4"),
        ("Oswego fire losses", "PARTIAL", "hot mill at normal levels; recoveries $519m cumulative"),
        ("Bay Minette still ahead", "PARTIAL (on track per company)", "first CRC Sep-26"),
    ],
    flags="All model checks pass; finlens ASM clean. Reported EBITDA +42% YoY vs segment EBITDA +52% in the same deck (DQ-HIN-1). Absolute aluminium cost per tonne not disclosed (DQ-HIN-2).",
    why="Leverage 1.80x, strong India margin and 4 Buy reports; the stock tracked Nifty Metal (+0.9 pp).",
    worry="Aluminium cost guided up another ~5% in Q3; net debt rose in rupees; Novelis leverage and Bay Minette still ahead.",
    trigger="Net debt/EBITDA above 2x (stated ceiling) or India upstream EBITDA/t below $2,125 for a second quarter -> REVIEW",
    nextq=["India upstream EBITDA/t against $2,125 (cost +5% guided)", "Net debt at 31-Dec-26 against Rs 80,435 cr; ratio against 1.80x",
           "Novelis by Mar-27: positive FCF, ~4x, Bay Minette hot-mill coil in Q4", "Copper EBITDA Rs 1,200-1,300 cr a quarter vs Rs 1,673 cr in Q2", "Pakhajan commissioning Dec-26; FY28 capex number with Feb-27 results"],
)

S["NATIONALUM"] = dict(
    name="National Aluminium", w=6.33, ret=-15.4, vs_nm=-8.2, call="HOLD", mech="HOLD",
    qs="7.8 (1-Dec; 6 of 6; Sep 7.7)", brokers="2 Buy, TP Rs 355-385 (Axis 420->355)",
    thesis="Debt-free, cash-rich alumina and aluminium producer; costs rose 16% QoQ and the 5th-stream refinery is 3-5 months from full output.",
    marks=[
        ("A", "Metal sales 121 kt +8% YoY; alumina sales 340 kt -14% YoY (one vessel in Oct). FY27 alumina 2.4-2.45 mt needs H2 1,316 kt vs H1 1,134 (d)", "JSON p.6; raw p.8, p.11"),
        ("A", "EBITDA margin ex other income 44.5% (d): -6.6 pp QoQ (51.1%), flat YoY (44.9%). EBITDA/t n/d (cost per tonne not disclosed)", "JSON p.7 (d)"),
        ("A", "5th stream: trials late Dec/early Jan, 3-5 months to ramp (Sep text: commercial Dec-26). FY27 capex >Rs 1,800 cr (H1 ~800)", "raw p.4-5, p.14"),
        ("G", "Cash and investments ~Rs 12,000 cr; finance cost Rs 10 cr a quarter", "raw p.10, p.14; JSON p.7"),
        ("G*", "OCF n/d. Cash base up from >Rs 10,500 cr to ~12,000 with H1 capex ~800 (inferred)", "raw p.10, p.14"),
        ("A", "PAT Rs 1,835 cr: +28% YoY, -8% QoQ; operating expenses +16% QoQ; other income Rs 248 cr", "JSON p.7"),
    ],
    promise=[
        ("Cut if Q2 aluminium cost above Rs 1.72 lakh/t", "NO EVIDENCE", "absolute cost not disclosed"),
        ("...without alumina holding $370/t", "DELIVERED (alumina leg)", "$379/t (Systematix p.2)"),
        ("Q2 costs guided higher", "DELIVERED (as guided)", "opex +16% QoQ"),
        ("5th stream adds 1 mtpa, commercial from Dec-26", "PARTIAL", "first production late Dec/early Jan; 0.75-0.8 mt in FY28"),
        ("Cash >Rs 10,500 cr and no debt", "PARTIAL", "~Rs 12,000 cr cited; Sep-26 balance sheet n/d"),
    ],
    flags="All model checks pass; finlens ASM clean. Deck notes Audit and Nomination committees 'not in position' for lack of independent directors (JSON p.17). Stock -10.1 pp vs aluminium peers: cause not found in sources.",
    why="Debt-free with ~Rs 12,000 cr cash; no red marks; cost rise was guided.",
    worry="Per-tonne cost is undisclosed, margin fell 6.6 pp QoQ, and the 5th-stream ramp is slower than last quarter's text implied.",
    trigger="5th-stream first alumina not by 31-Jan-27, or Q3 EBITDA margin ex other income below 44.5% -> REVIEW",
    nextq=["5th-stream first alumina by 31-Jan-27; FY27 alumina 2.45 mt needs H2 >= 1,316 kt", "H2 alumina realisation ~Rs 35,000/t vs H1 33,200; ~4 vessels a month",
           "Q3 EBITDA margin ex other income against 44.5%", "Pottangi access resolved by ~Feb-27; Angul DPR to board Feb-27", "FY27 capex >Rs 1,800 cr; year-end cash ~Rs 12,000 cr"],
)

S["NMDC"] = dict(
    name="NMDC", w=8.14, ret=-16.0, vs_nm=-8.8, call="HOLD-REVIEW", mech="HOLD-REVIEW",
    qs="6.2 (1-Dec; 4 of 6, no concall; Sep 7.8)", brokers="3 Buy, TP Rs 85-96 (ICICI 95->91)",
    thesis="Largest iron-ore producer with net cash, but production (+19%) is outrunning sales (-2%), receivables are concentrated in RINL and NMDC Steel, and there is no concall or guidance.",
    marks=[
        ("R", "Sales 104.83 LT: -2% YoY, -11% QoQ, while production +19%. Oct-Nov sales -1% YoY vs production +19%. No guidance", "Pres p.4, p.8-9; monthly updates"),
        ("A", "Realisation Rs 5,488/t: +10% YoY, -1% QoQ (flat). EBITDA ex other income Rs 1,853/t (d): -12% QoQ, -1% YoY (flat)", "Pres p.8, p.12 (d)"),
        ("A", "Nagarnar pellet plant: first pellets 27-Sep; performance test and commercial production not started, Rs 3,571.51 cr still in CWIP. No capex guide", "Res p.13; PR 27-Sep"),
        ("G!", "Net cash Rs 8,158 cr (d). But Rs 4,264 cr receivables discounted with recourse (booked as borrowings); RINL and NMDC Steel dues are ~all trade receivables", "Res p.7, p.10"),
        ("G", "H1 OCF 2,706 less capex 933 = +1,773 (d), vs +1,729 in H1 FY26 (d)", "Res p.8"),
        ("A", "PAT Rs 1,667 cr: -2% YoY, -17% QoQ. EBITDA +2% YoY includes Rs 494 cr other income (-3% without); stock adjustment +Rs 336 cr", "Pres p.8-9; Res p.5"),
    ],
    promise=[
        ("Upgrade only when offtake catches production", "NOT DELIVERED", "sales 86% of production in Q2; 72% in Oct-Nov"),
        ("...or ore prices stop falling", "PARTIAL", "realisation -1% QoQ; lump -4.4%"),
        ("Production-sales gap (Q1: 15.1 vs 11.7 mt)", "NOT IMPROVED", "Q2 gap 1.67 Mt; inventory Rs 4,056 cr vs 2,522 at Mar"),
        ("MMDR amendment extinguished the Karnataka claim (Rs 15,786 cr)", "PARTIAL / CONFLICT", "still carried as Rs 16,188.56 cr contingent (Res p.9)"),
        ("'10 of 23 analysts rate it Sell'", "NO EVIDENCE", "3 Q2 broker reports, all Buy"),
    ],
    flags="All model checks pass. **No Q2 concall exists** (QS built on 4 of 6 dimensions). Contingent liabilities: Karnataka Rs 16,188.56 cr; Chhattisgarh Rs 1,623.44 cr and Rs 1,620.50 cr. Results filing is a scan; balance-sheet figures not cross-checked to a second source (DQ-NMD-6).",
    why="Net cash and positive free cash flow; the realisation fall has stopped; three Buy ratings.",
    worry="Sales not following production, inventory +61% since March, receivables concentrated in two state-linked steel makers, and no management commentary.",
    trigger="Q3 sales below 12.71 Mt (Q3 FY26), or RINL / NMDC Steel dues rising at Dec-26 -> EXIT",
    nextq=["Dec-26 monthly filing: Q3 sales so far 7.96 Mt; Dec needs 4.75 Mt to match Q3 FY26", "Q3 realisation against Rs 5,488 (lump 6,255, fines 4,991)",
           "Pellet plant performance test and commercial production by Mar-27", "RINL Rs 5,565 cr and NMDC Steel dues; discounted Rs 4,264 cr at Dec-26", "Karnataka Bill assent or Section 9D rules"],
)

S["MOIL"] = dict(
    name="MOIL", w=6.70, ret=-5.9, vs_nm=1.3, call="HOLD-REVIEW", mech="HOLD-REVIEW",
    qs="8.2 (**stale: 7-Sep, Q1 FY27**; 4 of 6)", brokers="Systematix Buy TP 307 (341->307); Anand Rathi upgrade to Buy via news",
    thesis="Debt-free manganese miner on a low multiple, but Q2 realisation and EBITDA per tonne fell, inventory is still building and disclosure is thin.",
    marks=[
        ("A", "Sales 4.09 LT: +16% YoY, +11% QoQ; production +2.5%. FY27 production target 25.85 LT needs H2 16.24 vs H1 9.61 (+69%)", "PR p.2; Sep update"),
        ("R", "Revenue/t Rs 9,025: -4% YoY, -10% QoQ. EBITDA/t Rs 2,680 (d): -5% YoY, -27% QoQ (3,679)", "Res p.2 (image); (d)"),
        ("A", "H1 capex 144 cr vs FY27E 400; EMD and ferro-manganese plants under repair; EC capacity 33.29 LT, 13.65 LT expansion in process", "Res p.5; JSON p.15, p.24"),
        ("G", "Cash ~Rs 778 cr, no borrowings", "Res p.3 (image)"),
        ("G", "H1 OCF 182 less capex 144 = +38 (d), vs +15 in H1 FY26 (d)", "Res p.5 (image)"),
        ("A", "Q2 PAT Rs 61.78 cr: -12% YoY, -30% QoQ; H1 Rs 149 cr, +22.5% (H1 governs)", "PR p.2"),
    ],
    promise=[
        ("Q2 clears inventory", "NOT DELIVERED", "production 4.53 vs sales 4.09 LT; inventory Rs 438 cr vs 363 at Mar"),
        ("Rs 9,754/t realisation intact", "NOT DELIVERED", "Rs 9,025 (Systematix); like-for-like -9% to -10% (DQ-MOI-2)"),
        ("1-Sep notification left ferro grades flat", "CONSISTENT", "+5% 1-Oct, -5% 1-Dec"),
        ("FY27 EPS growth of 75%", "NO EVIDENCE", "H1 PAT +22.5%; Q2 -12% YoY"),
        ("Q1 PAT +70% on realisation and inventory gains", "NOT REPEATED", "Q2 PAT 61.78 vs 87.62 cr"),
    ],
    flags="**MODEL CHECK FAIL at MF cut-off 2.5** (MF holding 2.3646%); passes at 2. **QS is a quarter stale.** No concall, no results deck. Liquidity thin (Rs 12.7 cr a day). Auditor notes: board lacks required independent directors; Rs 16.77 cr environmental penalty treated as contingent. Only the Sep monthly update is on file.",
    why="No debt, positive cash flow, H1 profit +22.5%, and the stock was 1.3 pp ahead of Nifty Metal.",
    worry="Unit realisation and EBITDA per tonne are falling while inventory builds, with the thinnest disclosure of any holding.",
    trigger="Q3 blended realisation below Rs 9,025, or inventory above Rs 437.89 cr at Dec-26 -> EXIT",
    nextq=["Dec-26 monthly filing: H2 production must average 8.12 LT a quarter for the 25.85 LT target", "Q3 realisation against Rs 9,025 (Q2) and 9,754 (Q1); -5% price notice from 1-Dec",
           "Manufactured-products segment back from -Rs 7.6 cr", "Inventory against Rs 437.89 cr (incl. Rs 158 cr unsold low-grade)", "QS refresh to Q2; MF holding vs the 2.5 and 2 cut-offs"],
)

S["APLAPOLLO"] = dict(
    name="APL Apollo Tubes", w=11.89, ret=-25.7, vs_nm=-18.4, call="HOLD-REVIEW", mech="EXIT if ASM confirmed (draft rule); otherwise HOLD-REVIEW",
    qs="5.8 (1-Dec; 6 of 6). Sep 3.9 was a CAP (news-positives dimension 2; uncapped 6.3): like for like QS fell 0.5, it did not rise 1.9", brokers="8 DB notes all Buy/Accumulate: pre-deal TP Rs 2,300-2,517, post-deal 1,835-2,220. News: ICICI Sec Sell 1,345 and Axis Capital Sell 1,420 (25-Nov), later upgrades",
    thesis="Largest holding: strong unit economics (Rs 5,999/t) and net cash, but company-wide FY27 volume guidance was withdrawn, and a restructured Tata Steel transaction and a disputed ASM status cloud the stock (-25.7%).",
    marks=[
        ("R", "963k t: +12.6% YoY, +29% QoQ, but H1 +3.6%. Company-wide FY27 target (15-20%) withdrawn; 15% kept only for Apollo brand and roofing", "PPT p.7, p.12; TR p.3, p.10"),
        ("G", "Rs 5,999: +14.7% YoY, +8.6% QoQ; Q3 guided above Rs 6,000", "PPT p.18; TR p.3, p.9"),
        ("A", "5 -> 8 Mt by FY28 reiterated; H1 capex Rs 409 cr; capacity still 5 Mt; no evidence of Gorakhpur commissioning; Dubai 0.5 Mt by Mar-27", "PPT p.10, p.19; TR p.15"),
        ("G", "Net cash Rs 16,281 mn (Mar-26 15,323); gross debt doubled 4,525 -> 9,181 mn. The original deal would have added Rs 28,000 cr of debt (terminated 1-Dec, reported)", "PPT p.19; evidence s.6"),
        ("A", "H1 OCF 6,827 mn; free cash flow after capex, investments and interest 1,795 mn (FY26 full year 13,364); H1 FY26 n/d", "PPT p.19; TR p.7"),
        ("G", "Net profit Rs 3,824 mn: +26.8% YoY, +45% QoQ", "PPT p.18"),
    ],
    promise=[
        ("Buy on a 10 lakh t Q2", "NOT DELIVERED", "963,143 t, 3.7% short (PPT p.12)"),
        ("Buy on Gorakhpur commissioning", "NO EVIDENCE", "planned East project only (PPT p.10)"),
        ("FY27 volume growth 15-20%", "NOT DELIVERED (company level)", "H1 +3.6%; target withdrawn (TR p.3, p.10)"),
        ("FY27 EBITDA growth >20%", "DELIVERED so far", "H1 +20.8%; ~20% / Rs 2,200 cr reiterated"),
        ("EBITDA/t held near Rs 5,522", "DELIVERED", "Rs 5,999"),
        ("~70k t in transit to Dubai", "NO EVIDENCE of resolution", "UAE volume 26,227 t; no goods moving (TR p.11)"),
    ],
    flags="**ASM status disputed**: model 'in_asm', NSE list 27-Nov STASM-I, finlens 6-Dec clean (DQ-APL-9). **Transaction:** 23-Nov Tata Steel to buy 26.6% of the promoter stake at Rs 2,100 plus a 26% open offer at Rs 2,301.40, and APL Apollo to buy Tata's tubes and coated business for Rs 28,000 cr (24.8x EV/EBITDA); reported on 1-Dec as revised: Tata buys 16.47% (of which 9.91% already bought), the Rs 28,000 cr sale is terminated, open offer unchanged (Tata up to 42.47%); no company or exchange filing in the pack. Stock closed Rs 1,580 on 3-Dec, ~31% below the open-offer price. Management's '+20% H1' brand-and-roofing claim does not match the deck (+5.3%).",
    why="Unit economics, profit and cash all mark well; the revision removes the debt-funded asset purchase; the open offer sits well above the market price.",
    worry="Volume guide withdrawn; the largest weight; ASM status unresolved; Tata control, board nominations and related-party scrutiny; CCI and SEBI approvals pending.",
    trigger="Still on the NSE ASM list at the live check -> EXIT under the draft rule; Q3 brand-plus-roofing volume below 848,000 t (+10% YoY) or EBITDA/t below Rs 6,000 -> REVIEW",
    nextq=["Q3 EBITDA/t at or above Rs 6,000", "Brand plus roofing volume at least +10% YoY (about 848,000 t); roofing 175,000 t", "FY27 EBITDA at least Rs 2,200 cr (H2 needs Rs 1,211 cr)",
           "Tata open offer: public statement by 8-Dec, CCI approval, board nominations, final holding vs 42.47%", "Dubai capacity 0.5 Mt by Mar-27; H2 FCF above Rs 1,300 cr"],
)

ORDER = ["APLAPOLLO", "SHYAMMETL", "WELCORP", "JSL", "JSWSTEEL", "HINDALCO", "NMDC", "JINDALSTEL", "SAIL", "MOIL", "NATIONALUM", "TATASTEEL"]  # by start weight

def reds(t):
    return sum(1 for m in S[t]["marks"] if m[0].startswith("R"))

def ems(m):
    return {"G": "\U0001F7E2", "A": "\U0001F7E1", "R": "\U0001F534"}[m[0]] + (m[1:] if len(m) > 1 else "")
