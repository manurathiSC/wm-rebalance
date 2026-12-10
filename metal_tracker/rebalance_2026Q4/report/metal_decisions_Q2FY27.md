# Metal Tracker: what to decide for the Dec-26 rebalance

Data: Q2 FY27 results (quarter to 30-Sep-2026); prices 16-Sep to 3-Dec-2026 (index series ends 3-Dec); **narrative (call positives and negatives, QS evidence, street view) added 2026-12-08: see "What the narrative adds" below and each card**; model flags from `summary_data_2026-12-03_mf_2_5_non_model.xlsx` (model date 20-Nov, trading flag 2-Dec) with `model_final` beside it. Prepared 2026-12-07. Numbers and sources are in [metal_scorecards_Q2FY27.md](metal_scorecards_Q2FY27.md); source conflicts are in [data_qa_Q2FY27.md](data_qa_Q2FY27.md). **The mark rules are drafts you have not confirmed (decision D5).** This page covers the 12 holdings only; the candidate review is the next step.

## Bottom line
**No holding has hit the draft exit rule on fundamentals.** 4 HOLD, 8 HOLD-REVIEW. The basket is 3.4 pp ahead of Nifty Metal (-3.84% vs -7.23%), but one stock, APL Apollo (-25.7%), cost 3.05 pp; Shyam Metalics (+28.7%) added 3.04 pp.
**The one thing that could force an exit is the ASM rule.** Welspun Corp is on ASM Stage I (finlens 6-Dec, NSE list 27-Nov) and APL Apollo's status is disputed between sources. Together they were 21.4% of the basket at the last rebalance. The draft rule exits on any ASM listing; I suggest otherwise (D2). **Check both on NSE live first.**

## Your decisions (5)

| # | Decision | My suggestion | Why |
|---|---|---|---|
| **D1** | **APL Apollo** (largest holding, 11.89%): keep on review, or act now? | **Keep on review** | Unit economics hold (EBITDA/t Rs 5,999, +15% YoY; net cash Rs 1,628 cr; profit +27%). The 1-Dec revision (reported by news and four brokers, no filing in the pack) removes the Rs 28,000 cr debt-funded asset purchase, and the stock closed at Rs 1,580 on 3-Dec, ~31% below the Rs 2,301.40 open-offer price. Against that: company-wide FY27 volume guidance was withdrawn (H1 +3.6% vs 15-20%), Tata could reach 42.47%, and CCI and SEBI approvals are pending. If ASM is confirmed, see D2. |
| **D2** | **ASM rule:** is an ASM listing an automatic exit for a tracker holding (draft rule), or a flag? | **A flag at Stage I; exit at Stage II or higher, or any GSM** | Welspun's fundamentals are strong (order book ~Rs 50,000 cr, net cash Rs 3,887 cr, guidance intact) and Stage I is the lowest stage. The model passes Welspun because its ASM check counts only some stages, so the model and the exchange list disagree. If you keep the draft rule, Welspun is an EXIT and APL Apollo is one if its ASM listing is confirmed. |
| **D3** | **Tata Steel:** is last quarter's 'cut if Europe EBITDA is still negative at H1' met? | **Treat as met on the combined view, keep on review, move the exit test to Q4** | The company gives no combined Europe figure. Netherlands H1 is +EUR 76m and UK H1 is -GBP 83m; a rupee sum I derived (before eliminations) is -Rs 231 cr for H1 but +Rs 71 cr for Q2. Netherlands restarted in August. The UK is guided to break-even only in Q4. |
| **D4** | **Model MF-SDP check:** does it apply to current holdings, and at which MF cut-off (2 or 2.5)? | **Show it, do not move calls on it** | Shyam Metalics fails at both cut-offs (MF holding 1.76%). MOIL fails at 2.5 (2.36%) and passes at 2. The draft action rule does not list a model-check failure as an exit trigger. |
| **D5** | **Mark rules and defaults:** adopt the draft table, the defaults below, and the next-quarter triggers in the table? | **Adopt, with two edits** (see below) | The rules are untested on Metal; Realty's changed three times in a week. Edits: (a) the balance-sheet row overlaps ('below 2x, or falling' vs 'rising from below 2x'; it matters for Shyam at 0.12x); (b) say how to mark a KPI when the prior-quarter comparison was not recorded (Hindalco's Bay Minette, Nalco's 5th stream). |

## The 12 calls on one screen

Sorted by start weight. 'vs NM' = stock return minus Nifty Metal (-7.2%). Triggers are suggestions, built from each stock's own guidance.

| Stock | Call | Start wt | Return | vs NM | Why hold | Main worry | Next-quarter trigger |
|---|---|---|---|---|---|---|---|
| APL Apollo Tubes | **HOLD-REVIEW** | 11.89% | -25.7% | -18.4 pp | Unit economics, profit and cash all mark well; the revision removes the debt-funded asset purchase; the open offer sits well above the market price. | Volume guide withdrawn; the largest weight; ASM status unresolved; Tata control, board nominations and related-party scrutiny; CCI and SEBI approvals pending. | Still on the NSE ASM list at the live check -> EXIT under the draft rule; Q3 brand-plus-roofing volume below 848,000 t (+10% YoY) or EBITDA/t below Rs 6,000 -> REVIEW |
| Shyam Metalics | **HOLD** | 10.59% | +28.7% | +35.9 pp | Growth, cash flow and balance sheet all mark well and the stock is the basket's biggest contributor (+3.04 pp). | Fails the MF-SDP model check at 10.59% weight, no broker coverage, and Q2 PAT is flattered by the depreciation change. | MF holding still below 2% in the Dec shareholding pattern (mid-Jan), or Q3 PAT falls at constant depreciation -> REVIEW |
| Welspun Corp | **HOLD-REVIEW** | 9.50% | -1.7% | +5.6 pp | Order book, net cash, ROCE and guidance are all ahead; EBITDA guide Rs 2,850 cr needs only Rs 656 cr a quarter in H2 against Rs 756-782 cr so far. | ASM Stage I listing (the draft rule exits on it), falling domestic pipe volumes, and H1 cash flow resting on other current liabilities. | Still on the NSE ASM list at the next update -> EXIT under the draft rule; Q3 EBITDA below Rs 656 cr -> REVIEW |
| Jindal Stainless | **HOLD-REVIEW** | 9.41% | -3.2% | +4.0 pp | Unit economics are strong, net debt is 0.55x EBITDA and the stock is 4.0 pp ahead of Nifty Metal. | Volume guide cut; low-end 4% needs H2 volume +10-14% YoY; DGTR anti-dumping decision still pending. | Q3 volume below 664 kt or a further volume-guide cut -> EXIT; no anti-dumping decision by 28-Mar-27 with imports rising -> REVIEW |
| JSW Steel | **HOLD** | 9.27% | +5.3% | +12.5 pp | Volume, leverage and profit are all ahead; EBITDA/t fell only on a cost step-up that management says it will offset. | Coking coal guided up ~$25/t in Q3, and the capex pipeline rose by about Rs 18,000 cr. | Q3 adjusted EBITDA/t below Rs 13,326 with the coal rise not offset, or FY27 sales guide cut below 28.6 mt -> REVIEW |
| Hindalco | **HOLD** | 8.46% | -6.4% | +0.9 pp | Leverage 1.80x, strong India margin and 4 Buy reports; the stock tracked Nifty Metal (+0.9 pp). | Aluminium cost guided up another ~5% in Q3; net debt rose in rupees; Novelis leverage and Bay Minette still ahead. | Net debt/EBITDA above 2x (stated ceiling) or India upstream EBITDA/t below $2,125 for a second quarter -> REVIEW |
| NMDC | **HOLD-REVIEW** | 8.14% | -16.0% | -8.8 pp | Net cash and positive free cash flow; the realisation fall has stopped; three Buy ratings. | Sales not following production, inventory +61% since March, receivables concentrated in two state-linked steel makers, and no management commentary. | Q3 sales below 12.71 Mt (Q3 FY26), or RINL / NMDC Steel dues rising at Dec-26 -> EXIT |
| Jindal Steel | **HOLD-REVIEW** | 7.93% | +1.3% | +8.5 pp | Volume, leverage and profit direction are fine and the stock is +8.5 pp ahead of Nifty Metal. | Its own Sep-26 'drop' condition on EBITDA/t was breached, and Q3 coking coal is guided +$20-25/t. | Q3 adjusted EBITDA/t below Rs 10,529 (second miss) together with H2 production guide under ~6 mt -> EXIT |
| SAIL | **HOLD-REVIEW** | 6.78% | -8.2% | -1.0 pp | Profit and balance sheet are improving and Q3 price levels are higher; the rest is volume. | Volume guide cut and Q3 imported coking coal near Rs 23,850/t. | Q3 sales below 5.2 mt (H2 needs 11.67 mt) or borrowings above Rs 20,583 cr at Dec-26 -> EXIT |
| MOIL | **HOLD-REVIEW** | 6.70% | -5.9% | +1.3 pp | No debt, positive cash flow, H1 profit +22.5%, and the stock was 1.3 pp ahead of Nifty Metal. | Unit realisation and EBITDA per tonne are falling while inventory builds, with the thinnest disclosure of any holding. | Q3 blended realisation below Rs 9,025, or inventory above Rs 437.89 cr at Dec-26 -> EXIT |
| National Aluminium | **HOLD** | 6.33% | -15.4% | -8.2 pp | Debt-free with ~Rs 12,000 cr cash; no red marks; cost rise was guided. | Per-tonne cost is undisclosed, margin fell 6.6 pp QoQ, and the 5th-stream ramp is slower than last quarter's text implied. | 5th-stream first alumina not by 31-Jan-27, or Q3 EBITDA margin ex other income below 44.5% -> REVIEW |
| Tata Steel | **HOLD-REVIEW** | 5.00% | -12.2% | -5.0 pp | India earnings are strong, Netherlands is back to positive EBITDA, and ratings are Buy across 8 reports. | UK lost GBP 56m in Q2, and the APL Apollo deal could cost Tata about Rs 26,442 cr gross (Axis) with CCI and SEBI approvals pending. | Netherlands EBITDA negative in Q3, or net debt/EBITDA above 2.5x at Dec-26 -> REVIEW; UK not near break-even in Q4 -> EXIT |

**Weakest holding on the marks:** MOIL, then NMDC. Six holdings have one 🔴 each, but MOIL's is on unit economics (realisation and EBITDA per tonne), and it also has a stale QS, no concall, no results deck and the thinnest liquidity. NMDC's is on volume, with no concall and the receivables concentration. I would use MOIL as the reference for the candidate head-to-heads. **Largest single risk:** APL Apollo (weight, event, ASM dispute).

## Health check (🟢 good, 🟡 watch, 🔴 problem; `*` = rests on a statement or inference, `!` = data caveat)

| | Volume | EBITDA/t | Capex | Balance sheet | Cash flow | Profit | 🔴 |
|---|---|---|---|---|---|---|---|
| APL Apollo Tubes | 🔴 | 🟢 | 🟡 | 🟢 | 🟡 | 🟢 | **1** |
| Shyam Metalics | 🟢 | 🟡 | 🟢 | 🟢 | 🟢 | 🟡 | **0** |
| Welspun Corp | 🔴! | 🟡 | 🟢 | 🟢 | 🟢! | 🟢 | **1** |
| Jindal Stainless | 🔴 | 🟡 | 🟡 | 🟢 | 🟡 | 🟡 | **1** |
| JSW Steel | 🟢 | 🟡 | 🟢 | 🟢 | 🟢* | 🟢 | **0** |
| Hindalco | 🟡 | 🟡 | 🟢* | 🟢 | 🟡 | 🟡 | **0** |
| NMDC | 🔴 | 🟡 | 🟡 | 🟢! | 🟢 | 🟡 | **1** |
| Jindal Steel | 🟡 | 🟡 | 🟡 | 🟢 | 🟢* | 🟡 | **0** |
| SAIL | 🔴 | 🟡 | 🟡 | 🟢 | 🟡 | 🟢 | **1** |
| MOIL | 🟡 | 🔴 | 🟡 | 🟢 | 🟢 | 🟡 | **1** |
| National Aluminium | 🟡 | 🟡 | 🟡 | 🟢 | 🟢* | 🟡 | **0** |
| Tata Steel | 🟡 | 🟢 | 🟡 | 🟡 | 🟡 | 🟡 | **0** |

Profit counts least: these are cyclical earnings, and several are flattered by one-offs (Tata Steel, Hindalco, JSL, Shyam Metalics).

## Defaults I applied (none changes a call; tell me if you disagree)
- **Flat band:** changes within ±1% (or ±0.5 pp for margins) count as flat, so rounding does not flip a mark (JSL EBITDA/t YoY +1%; Nalco margin YoY -0.4 pp; NMDC realisation QoQ -1%).
- **H1 governs when Q2 and H1 disagree** (MOIL profit: Q2 -12%, H1 +22.5%; APL Apollo volume: Q2 +12.6%, H1 +3.6%).
- **Where a company gives no EBITDA per tonne,** I used a proxy and say so: Welspun and Nalco use EBITDA margin; NMDC and MOIL use EBITDA per tonne computed from reported EBITDA (ex other income) and volume; Shyam uses a blended figure that is not comparable with steel-only peers.
- **Tata Steel** is marked on consolidated EBITDA/t (up on both comparisons); India EBITDA/t is down 7% QoQ.
- **Q1 comparisons** come from last quarter's rationale text where the Q1 filing is not in the pack.
- **Last quarter's explicit conditions** (for example Jindal Steel's 'drop if Q2 EBITDA/t is below Rs 11,937') count as a one-quarter miss and put the stock on review.

## What the narrative adds (2026-12-08)

The call summaries, QS dimension evidence and broker theses were read after the first version of this pack. **They change no mark and no call.** They add these points the cards did not show (full blocks in each card):

- **APL Apollo:** QS 3.9 -> 5.8 is not a rise: September's score was capped (uncapped 6.3), so like for like QS fell 0.5. QS's deal dimensions describe the original 23-Nov deal, not the 1-Dec revision. Post-restructuring broker targets (Rs 1,875 Centrum; Rs 2,100 Axis Direct) are anchored on a raised multiple and on Tata's own price, not independent value.
- **Jindal Steel:** management's structural offset to the Q3 coal rise (coal-gas syngas switch, 105,000 Nm3/h gasifiers by June, slurry pipeline) is not on the card. QS 8.0 (up) disagrees with our review; QS covers 4 of 6 dimensions and its broker-risk range includes the Rs 187bn net debt we discarded.
- **JSW Steel:** the EU 9.5% anti-dumping duty and the Chinese import surge (QS news-negatives 6 -> 4) are on no card; Systematix net debt (about Rs 514bn) conflicts with the deck's Rs 44,482 cr.
- **Tata Steel:** the broker range Rs 180-235 mixes pre-deal and post-deal notes (post-deal Rs 180-190); the deal's cost is in no mark.
- **SAIL:** imported coking coal Rs 22,930/t (Q2), guided about Rs 23,850/t for Q3, is the call's main margin message; Q2 volume (+24% QoQ) was helped by a 0.56 mt inventory drawdown.
- **JSL:** the card said 'no Q2 broker'. The DB has none, but S3 holds three Q2 notes (all Buy, Rs 835-910 vs ~Rs 685): a source conflict, now logged.
- **Welspun:** no valuation line on the card (only Systematix, Rs 2,713); QS says nothing about the ASM Stage I listing that drives the draft exit rule.
- **Hindalco:** trades near its own history (about 5.7x EV/EBITDA vs a 7.3x high); brokers say upside must come from earnings, not a re-rating.
- **Nalco:** management says alumina is oversupplied by about 1.6 mt and export prices are unlikely above $350/t, which bears on the 5th-stream payoff and the Rs 35,000/t H2 guide.
- **NMDC:** the street's premise is that the Q2 shortfall is monsoon timing; the filings show post-monsoon sales still at 72% of production.
- **Shyam:** other broker views (Goldman Buy Rs 1,120; UBS-news median Rs 1,195.50) are below the price of about Rs 1,341; QS credits the +96% profit without the depreciation change.
- **MOIL:** QS's broker score rests on a Q1 note with a target of Rs 360, above both current brokers (Rs 280-307); QS is stale and does not test our marks.
- **WB is not used.** The DB's WB is dated 2026-09-09 for every name and S3 was not checked (login expired); whether WB was run for Metal this cycle is a question for you.

## Open data checks (data, not decisions)
1. **ASM status** of APL Apollo and Welspun on NSE live (sources disagree; DQ-APL-9, DQ-WEL-8). Also confirm what the model's `ptt/asm/gsm` columns mean (1 = pass assumed).
2. **APL Apollo / Tata Steel 1-Dec revision:** no company or exchange filing in the pack. Reported consistently by news and four brokers; two uses of '9.91%' are not reconciled (DQ-APL-7).
3. **No Q2 concall** for NMDC or MOIL; **no results deck** for MOIL; **no official PDFs** for JSL, and its Q2 broker notes are in S3 but not in the DB; **no broker report** for Shyam Metalics.
4. **MOIL QS** is a quarter stale (Sep). NMDC and Shyam QS rest on 4 of 6 dimensions.
5. **No commodity context table** (LME, HRC, coking coal, iron ore): no price source yet, so the commodity share of each return is estimated only from Nifty Metal and peers.
6. **No daily price file** is frozen, so day-level price causes are 'not found in sources' (APL Apollo's 23-Nov fall is explained by the transaction; Shyam's +28.7% is not explained by any source).
7. **Which model run is the cut-off?** Neither model file is dated 4-Dec (mf_2_5: 20-Nov; model_final: 2-Dec).

## Not in this pack
The candidate review (14 names pass the model; scope pending for 7), the commodity context table, the HTML report and the rationale CSV in the `trackerSC` format. Next steps are in `PLAN.md`.

---
Changelog: 2026-12-07 first version.
