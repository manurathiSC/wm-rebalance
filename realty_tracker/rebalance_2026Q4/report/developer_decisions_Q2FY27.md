# Developers: what to decide for the Dec-26 rebalance

Data: Q2 FY27 results (quarter to 30-Sep-2026); prices 16-Sep to 1-Dec-2026. Prepared 4-Dec-2026. Every number and its source is in [developer_scorecards_Q2FY27.md](developer_scorecards_Q2FY27.md). This page has only the calls and the decisions.

## Bottom line
**No developer needs to be exited this cycle.** 4 HOLD, 2 HOLD-REVIEW (Brigade, Sobha). Neither review name has hit its exit rule yet. Both get a hard trigger for Mar-27. **All six pass the model's eligibility hard checks** (ASM / GSM, pledge, liquidity, permitted-to-trade, MF and default probability); the checks are in the scorecards file. Brigade's only model fails are soft scores: quality 0.80 (cut-off 0.97) and STG 0.61 (cut-off 1.17).

## Your decisions (4)

| # | Decision | My suggestion | Why |
|---|---|---|---|
| **D1** | **Brigade:** keep, or replace now? | **Keep, on review** | Its exit rule needs two missed quarters plus a guidance cut. The two misses have happened (pre-sales Q1 −5%, Q2 −10%), but the 9,000 cr sales guide is still reiterated, if only "for now". **Note:** the FY27 *launch* plan was cut at Q1 (11.6 → ~9.4 msf). If you read "guidance cut" to include launches, the exit rule has already fired, and D1 becomes keep vs exit now. The Autograph launch (Rs 1,600 cr in its first weekend, 19-Nov) already covers about a quarter of the H2 gap. Adding Lodha or Horizon does **not** require dropping Brigade: the basket is 12 stocks, so up to 2 adds stays under 15. |
| **D2** | **Sobha:** keep, or replace now? | **Keep, on review** | Sales are strong (H1 = 59% of guide), but the Sep-26 thesis (margins and cash in H2) missed in Q2. One more quarter settles it. |
| **D3** | **Mar-27 exit triggers:** accept as below? | **Accept** | They decide next quarter's calls in advance, so Mar-27 becomes a check, not a debate. DLF and Phoenix had no trigger before; theirs are marked *(new)*. |
| **D4** | **New tests for collections, land and cash flow:** adopt them? | **Adopt** | They follow the LEARN method: collections against the last 3 years' sales, not this quarter's; land judged on GDV added ÷ sales and deal type; cash flow judged **after** land spend. The rule text is in `CLAUDE.md` under "Proposed rewrite". **Effect:** Godrej cash flow 🟢 → 🟡 (negative after land in H1, but bookings growing). Sobha cash flow 🔴 → 🟡 (same pattern). **No call changes.** |

## The six calls on one screen

| Stock | Call | vs Nifty Realty | Why hold | Main worry | Mar-27 trigger |
|---|---|---|---|---|---|
| DLF | **HOLD** | +11.5 pp | Net cash 15,100 cr; luxury launches sell out | H1 bookings only 22% of the 20,000 cr guide, and the guide was not restated on the Q2 call | *(new)* Guide cut, or Westpark Ph-2 sells poorly → REVIEW |
| Prestige | **HOLD** | +9.6 pp | Pre-sales back to growth (+20%); collections +26% | Net debt 0.70x equity, above our 0.5x line | Net debt rises again without the launch slate starting, or Q3 leaves H2 short of 22,200 cr → REVIEW |
| Phoenix | **HOLD** | +3.4 pp | Mall consumption +25%, rental +15% | Big Q3 cash calls (1,350 cr ISMDPL) | *(new)* Consumption growth below 15% → REVIEW |
| Godrej | **HOLD** | −1.9 pp | Record collections (+31%) and cash flow | Several small regulatory issues (Eternia, Gurugram closure) | Any one of them escalates → REVIEW |
| Sobha | **HOLD-REVIEW** | −2.3 pp | Sales well ahead of guide | Margin 11.7%; cash after land −175 cr (+163 a year ago); share of receivables collected each quarter falling (18.4% → 15.2%) | Q3 margin < 15%, or collections fall YoY → **EXIT** |
| Brigade | **HOLD-REVIEW** (weakest) | −19.0 pp | Pricing intact (realisation +11.5% like-for-like) | Operating cash down 35-43% YoY in 4 of the last 5 quarters (construction spend up, collections flat); pre-sales down in 3 of the last 4 quarters; collections fell for the first time in Q2 (−18.5%); **FY27 launch plan cut** 11.6 → ~9.4 msf, and the 9,000 cr sales guide is held only "for now"; net debt up 25% QoQ | Q3 pre-sales < 3,000 cr, a guide cut, or collections down again → **EXIT** |

## Health check (🟢 good 🟡 watch 🔴 problem)

| | Pre-sales | Collections | Pricing | Launches | Land | Debt | Cash flow | Profit | 🔴 |
|---|---|---|---|---|---|---|---|---|---|
| DLF | 🔴 | 🟡 | 🟢 | 🟡 | 🟢 | 🟢 | 🟢 | 🟡 | 1 |
| Prestige | 🟡 | 🟢 | 🟡 | 🟡 | 🟢 | 🔴 | 🟢 | 🔴 | 2 |
| Phoenix | 🟢 | 🟢 | 🟢 | 🟡 | – | 🟢 ⚠ | 🟢 | 🟢 | 0 |
| Godrej | 🟡 | 🟢 | 🟢 | 🟡 | 🟢 | 🟡 | 🟢 | 🔴 | 1 |
| Sobha | 🟢 | 🟡 | 🟢 | 🟢 | 🟡 | 🟡 | 🔴 | 🔴 | 2 |
| **Brigade** | 🔴 | 🔴 | 🟢 | 🔴 | 🟢 | 🔴 | 🔴 | 🟢 | **5** |

Profit counts least: developers book revenue on handover, so it lags sales. ⚠ Phoenix debt: the concall says net debt fell, but its presentation shows it up. If the presentation is right, this becomes 🟡. The call is unchanged either way.

## Defaults I've applied (no call changes either way; tell me if you disagree)
- **Prestige pre-sales = 🟡.** The full half-year (−24% YoY) governs, not the one good quarter (+20%). This is the stricter reading.
- **Sobha collections = 🟡**, not 🟢. Collections cover the 3-year average sales, which passes our rule, but they grew only 1.9%.
- **Prestige trigger reworded** as in the table above. The old wording ("net debt > 0.7x with no launch") is already half met, and the half not met is trivially met by one small launch.

## Open checks (data, not decisions; none can change a call this cycle)
1. Phoenix net-debt direction: concall vs presentation (DQ-15).
2. DLF rental: is "6,800 cr" a cut from the 7,300-7,500 guide, or a group-level figure? (DQ-8)
3. Prestige bought Allure Developers for 524 cr. Is it a related party?

All source conflicts are listed in [data_qa_Q2FY27.md](data_qa_Q2FY27.md).
