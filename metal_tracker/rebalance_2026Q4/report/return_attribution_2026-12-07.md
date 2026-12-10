# Metal Tracker, Dec-26: return since the last rebalance (16-Sep to 3-Dec-2026)

Prepared 2026-12-07. Data: Redash 2396 (index, ends 3-Dec) and 1235 (weights at 2026-09-16), cockpit DB prices (`merged_historical_data_with_rics`, `index_price_data`), all frozen in `../data/`. Script: `../scripts/return_attribution.py`. Table: `../data/return_attribution_SCTR_0008_2026-09-16_to_2026-12-03.csv`.

## Bottom line
- **Basket -3.84%** (index 391.48 -> 376.46) against **Nifty Metal -7.23%** (12,741 -> 11,820): the basket is **+3.4 pp ahead** of its benchmark.
- **One stock explains the loss: APL Apollo (-25.7%) cost 3.05 pp of the 4.26 pp that the start weights imply.** The other 11 holdings together added -1.21 pp.
- **APL Apollo fell 21.2% on 23-Nov and a further 11.1% on 25-Nov**, the day it and Tata Steel announced a transaction (below). Tata Steel fell 8.4% the same day. Both are held. This is an event, not a commodity move, and it changes the APL Apollo thesis.
- **Shyam Metalics (+28.7%, +3.04 pp)** is the only large gain and the reason the basket beat Nifty Metal. Its rise is spread over the quarter (largest single day +5.3% on 1-Dec); the driver is not yet explained.
- The tape is mixed, not a one-way commodity fall: integrated steel names were the strongest group (average -1.2%) and aluminium and mining were close to the index (-8.6%, -8.4%).

## Per-stock table (sorted by contribution)
Contribution = start weight x price return (a buy-and-hold approximation). Split: **sector** = Nifty Metal (-7.2 pp for every stock); **sub-industry** = the peer-group average return (ex the stock) minus Nifty Metal; **stock-specific** = stock return minus peer average. The three add up to the stock's return.

| Stock | Start wt % | Return % | Contrib. pp | vs Nifty Metal pp | Sub-industry pp | Stock-specific pp | Peer group |
|---|---|---|---|---|---|---|---|
| SHYAMMETL | 10.59 | +28.7 | +3.04 | +35.9 | +1.0 | **+34.9** | integrated steel |
| JSWSTEEL | 9.27 | +5.3 | +0.49 | +12.5 | +4.9 | +7.6 | integrated steel |
| JINDALSTEL | 7.93 | +1.3 | +0.10 | +8.5 | +5.6 | +2.9 | integrated steel |
| WELCORP | 9.50 | -1.7 | -0.16 | +5.6 | -12.4 | **+18.0** | pipes |
| JSL | 9.41 | -3.2 | -0.31 | +4.0 | n/a | n/a | stainless (no peer held) |
| MOIL | 6.70 | -5.9 | -0.40 | +1.3 | -1.7 | +3.0 | mining |
| HINDALCO | 8.46 | -6.4 | -0.54 | +0.9 | -2.5 | +3.4 | aluminium |
| SAIL | 6.78 | -8.2 | -0.55 | -1.0 | +7.1 | -8.1 | integrated steel |
| TATASTEEL | 5.00 | -12.2 | -0.61 | -5.0 | +7.8 | **-12.8** | integrated steel |
| NATIONALUM | 6.33 | -15.4 | -0.97 | -8.2 | +2.0 | -10.1 | aluminium |
| NMDC | 8.14 | -16.0 | -1.30 | -8.8 | +0.3 | -9.1 | mining |
| APLAPOLLO | 11.89 | -25.7 | **-3.05** | -18.4 | -7.6 | **-10.8** | pipes |

**Peer groups (proxy, my labels, to be confirmed in decision M2/M4):** integrated steel = JSWSTEEL, TATASTEEL, JINDALSTEL, SAIL, SHYAMMETL, LLOYDSME, GPIL; pipes = APLAPOLLO, WELCORP, JINDALSAW, RATNAMANI, MAHSEAMLES, VENUSPIPES; aluminium = HINDALCO, NATIONALUM, VAML; mining = NMDC, MOIL, KIOCL, HINDCOPPER, HINDZINC, VEDL. Peer averages are equal-weighted. The pipes group is dragged down by APL Apollo itself being in it for every other pipe name, so the Welspun stock-specific figure (+18.0) is overstated by that.

## Reading the table
- **Sector beta is not the story.** Nifty Metal's -7.2% explains less than half of the weakest names' losses (APL Apollo, NMDC and NATIONALUM fell by about 2x the index or more; Tata Steel by 1.7x).
- **Stock-specific outliers to explain in the scorecards:** Shyam +35 pp (why?), Tata Steel -13 pp and APL Apollo -11 pp (the deal), NATIONALUM -10 pp and NMDC -9 pp (check Q2 delivery and the QS fall for NMDC, -1.6).
- **Weakest-holding candidate on price alone:** APL Apollo. Tata Steel is at the lowest weight (5.00%).

## The APL Apollo / Tata Steel transaction (23-Nov-2026)
Sources: Tata Steel deck `TATASTEEL_Dec_2026.pdf` (doc_id a3193320ef60a9fc2bba4626, pages 3-4) and APL Apollo deck `APLAPOLLO_Nov_2026.pdf` (doc_id 38d13979c3b959bfcba55a29, pages 4-11). The figures below are read from slide summaries in the processed JSON and agree across the two decks; verify against the PDFs before quoting them in the rationale.
- Tata Steel buys a **26.6% promoter stake** in APL Apollo at **Rs 2,100 a share (Rs 15,510 cr)** and makes an **open offer for 26% at Rs 2,301.40 (Rs 16,756 cr)**.
- **APL Apollo buys Tata Steel's downstream business** (1.7 mtpa tubes + 0.8 mtpa surface-coated coil) for **Rs 28,000 cr**, shown as 24.8x FY27P EV/EBITDA on Rs 13,989 cr projected revenue.
- Capacity ambition: 5.0 mtpa today to **15.5 mtpa by 2035** (about 9 tubes + 6.5 colour-coated), including 5 mtpa of asset-light contract manufacturing (SG Spectra). Targets Rs 7,000-8,000 EBITDA a tonne (now Rs 5,500-6,000) and Rs 10,000 cr EBITDA.
- **Market reaction:** APLAPOLLO closed at Rs 2,125 on 16-Sep and Rs 2,105 on 20-Nov, then Rs 1,659 on 23-Nov (-21.2%), and Rs 1,580 on 3-Dec (-11.1% on 25-Nov). That is about 31% below the Rs 2,301 open-offer price and 25% below the Rs 2,100 price Tata Steel pays the promoters, so the market is not treating the offer as a floor (the open offer covers only 26% of the shares). Tata Steel closed at Rs 177.8 on 20-Nov and Rs 162.9 on 23-Nov (-8.4%). Funding mix and dilution are not stated in the summaries; read the call transcript.
- **Why it matters for this review:** the stock the basket holds at its largest weight is about to become a Tata-controlled company with a much larger, more leveraged balance sheet. Scope (pipes in or out) and the HOLD / EXIT rule need the manager's view; the scorecard will mark it on the new facts, not on Q2 alone.

## Limits and caveats
- Contributions sum to **-4.26 pp**, not the index's -3.84%: start weights from the 16-Sep rebalance file and close prices differ slightly from what the portfolio actually bought. Treat contributions as +/- 0.5 pp.
- End date is 3-Dec (index series lag). Prices to 4-Dec exist (Nifty Metal 4-Dec is available); I will move the window to the final cut-off once the manager fixes it.
- **No commodity context table yet.** LME aluminium / zinc / copper / nickel, domestic HRC, coking coal, iron ore and China steel exports are not in any source I have pulled. I will take them from the company decks and concalls (each states its own realisation and cost drivers) unless you point me at a price source.
- Peer groups are labels I assigned; the sub-industry column moves if they change.
