# Memory test: results (2026-12-09)

**Question:** can a stock profile's first draft come from model memory?
**Method:**
- Six drafts were written from memory before any document was opened (`memory_drafts.yaml`).
- Three independent agents checked them against the company's own Sep-26 deck, concall and screener "About" text, using only those documents.
- One file per stock: `check_<T>.md`.

## Bottom line

Memory gets the kind of business right; outright errors were 1 claim in 36. But memory is out of date on what is changing now, and for most names that is the most important fact.
- Only 17 of 36 claims were fully right.
- 62 front-page items were missing.
- In 5 of 6 names the single biggest current fact was missing.
- Every guidance number from memory that the documents cover was wrong: 4 checked, 4 wrong.

So a memory draft is only a starting list. **The check has to read the whole deck and concall, not just confirm the draft.** Most of the value is in the missed items.

## Scores

| Stock | Claims: confirmed / partly / wrong / outdated / not in docs | KPIs disclosed: yes / partly / no | Missed items | Template fit after check | Biggest miss |
|---|---|---|---|---|---|
| GRASIM (large, well known) | 6 / 2 / 0 / 0 / 0 | 7 / 3 / 0 | 10 | does not fit (held) | Canadian pulp JV write-off Rs 825 cr; renewables subsidiary (73.76%) heading to ~10 GW; Birla Pivot Q2 revenue Rs 2,785 cr, above Chemicals |
| LT (large, well known) | 2 / 4 / 0 / 2 / 0 | 8 / 0 / 0 | 10 | partly fits (held) | Segments re-cut and history restated (Infra now 32% of revenue); international 54% of order book; Vyoma.AI data-centre arm; guidance 10-12% revenue, 7.8% core margin (draft 10-15%, 8.5%) |
| BIRLACORPN (cement mid-cap) | 4 / 1 / 1 / 0 / 0 | 4 / 4 / 1 | 9 | fits (held) | Expansion 27.6 MTPA by FY29 at ~Rs 4,800 cr (draft: ~25 MTPA by FY27); trade-heavy mix; Rs 545 cr incentives due; East is "very small" |
| CEIGALL (2024 listing) | 2 / 2 / 0 / 1 / 0 | 6 / 3 / 0 | 9 | **fits → partly fits** | Roads now 55% of the order book; transmission 21% and solar + BESS 16%, earning tariff income; order book Rs 22,681 cr (draft Rs 10-13k cr); HAM asset sales |
| KRN (2024 listing) | 3 / 1 / 0 / 2 / 0 | 4 / 3 / 0 | 11 | partly fits (held), but understated | Data centres were ~36% of Q2 revenue (Rs 116 cr of Rs 319 cr), against ~12% a year ago; six segments; Bus AC acquired; FY26 operating cash flow −Rs 114 cr |
| ESDS (2026 listing) | 0 / 2 / 0 / 0 / 1 | 4 / 3 / 1 | 13 | partly fits; **valuation method wrong** | USD 1.25 bn take-or-pay GPU contract (8,208 B300 GPUs, Sydney) billing ~6x current revenue; listed 4-Sep-2026; cloud renamed SWARAJ |
| **Total** | **17 / 12 / 1 / 5 / 1** (36) | **33 / 16 / 2** (51) | **62** | 1 template changed; 2 valuation methods need new lines | |

## What this changes in the design
1. **Profile check = a full read.** The agent reads the whole latest deck and concall (and the previous quarter's, for what changed). It writes three things:
   - each draft line marked confirmed or changed, with page;
   - a "what the company leads with" list;
   - the template-fit and valuation verdict.

   This replaces my earlier "look only at the segment table and KPI pages", which would have missed all five biggest items.
2. **Memory stays useful but small.** It gives the starting KPI list and template, and it flagged GRASIM and L&T as not plain cement or EPC. The KPI lists held up: 33 of 51 fully disclosed, only 2 not.
3. **No guidance or capacity number from memory, ever.** Guidance is fetched every quarter.
4. **Valuation needs the documents.**
   - GRASIM needs renewables and Pivot lines.
   - ESDS needs contracted cash flow rather than EV per MW.
   - CEIGALL needs its tariff assets valued separately.
   - KRN needs a working-capital check.
5. **Re-check each quarter, not only when the business changes.** Within one year, KRN, CEIGALL, ESDS and LT changed enough to alter their profile. The quarterly fetch agent should flag a "profile may be stale" item whenever the deck shows a new segment, acquisition, contract or re-cut.
6. **Deck coverage.**
   - S3 had none of the four non-held decks.
   - screener.in filled three; Birla Corp posted none, so it was checked from its concall only.
   - Expect some of the 83 names to be on concall only.

## Cost seen in the test
- About 170-180k agent tokens per 2 stocks, i.e. roughly 85-90k per stock for a full read and check on the session model.
- About 1-3 minutes per agent once running.
- The run hit the 5-hour spend limit once (the agents were resumed after it reset).
- For ~108 stocks (holdings + names that can be added), the first-quarter profile check is about 9-10M agent tokens on this model, so it should be split across sessions or run on a cheaper model.
- Later quarters touch only new names and flagged changes.
