# US ETF Thematic Smallcases: Profiles

This overview (30-Nov-2026) covers three Windmill US ETF smallcases. Each file covers what the smallcase is about, its sub-themes and their descriptions, the current constituents with live weights, why each ETF was included, the ETFs that were considered and rejected, holdings overlap, and open flags.

| File | Smallcase | ID | ETFs | Sub-themes |
|---|---|---|---|---|
| [global_cleantech/profile.md](../../portfolios/global_cleantech/profile.md) | Global Cleantech | SCUSNM_0010 | 8 | 7 |
| [global_cyber_security_quantum_computing/profile.md](../../portfolios/global_cyber_security_quantum_computing/profile.md) | Global Cyber Security & Quantum Computing | SCUSNM_0008 | 3 | 2 |
| [global_nuclear_renaissance/profile.md](../../portfolios/global_nuclear_renaissance/profile.md) | Global Nuclear Renaissance | SCUSNM_0011 | 5 | 3 |

## Sources and precedence

| Source | What it gives | Date |
|---|---|---|
| `portfolios/<slug>/description.pdf` | The **current** client-facing description: name, overview, rationale, sub-themes, ETF roles and methodology | Nov 2026 |
| [US_ETF_Universe_2026-11-27.xlsx](../../data/universe/US_ETF_Universe_2026-11-27.xlsx), "Windmill holdings" and "ETF Universe" tabs | **Live** weights per smallcase, AUM, expense ratio, fractionability, ₹1 Cr liquidity test, delisting-risk flag | 27-Nov-2026 |
| [US Thematic ETF.xlsx](../../data/working_files/US%20Thematic%20ETF.xlsx), Nuclear / Quantum and cybersecurity / Clean Tech tabs | The selection **working file**: tiers, confirmed/maybe/excluded ETFs, reasoning, overlap matrix, top holdings. The China +1 tab is ignored. | Aug 2026 (holdings Jun–Jul 2026) |

When sources disagree, the PDF and the live weights describe what is held now. The working file describes the reasoning behind the original selection. Each profile has a "Working file vs live portfolio" section listing the differences.

## Common methodology (all three)

- **Universe:** tradable and fractionable ETFs on NYSE Arca, NASDAQ and BATS.
- **Research:** map the theme's value chain, then evaluate funds on thematic purity, index construction, holdings, geography, liquidity and implementation quality. Use holdings overlap to confirm each ETF plays a distinct role.
- **Screening:** all ETFs that pass the research criteria are selected.
- **Weighting:** equal risk contribution, so lower-volatility ETFs get larger weights.
- **Rebalance:** quarterly.

## Live snapshot (weights from the smallcase website, checked 30-Nov-2026; AUM and liquidity from the universe file, 27-Nov-2026)

| Smallcase | ETF | Sub-theme | Weight | AUM ($M) | ₹1 Cr liquidity | Delisting risk |
|---|---|---|---|---|---|---|
| Cleantech | QCLN | Diversified clean-transition core | 5.95% | 405 | Pass | N |
| Cleantech | TAN | Solar | 6.73% | 867 | Pass | N |
| Cleantech | FAN | Wind | 12.90% | 174 | Fail | N |
| Cleantech | HYDR | Hydrogen | 6.25% | 64 | Fail | Y |
| Cleantech | LIT | Battery, storage & EV | 8.25% | 933 | Pass | N |
| Cleantech | PHO | Water & Waste | 19.25% | 2,148 | Pass | N |
| Cleantech | EVX | Water & Waste | 21.79% | 99 | Fail | Y |
| Cleantech | KROP | Sustainable agri & AgriTech | 18.84% | 14 | Fail | Y |
| Cyber & Quantum | CIBR | Cybersecurity | 39.01% | 17,178 | Pass | N |
| Cyber & Quantum | BUG | Cybersecurity | 31.05% | 2,330 | Pass | N |
| Cyber & Quantum | WQTM | Quantum computing | 29.92% | 243 | Pass | N |
| Nuclear | URNM | Uranium miners & physical fuel | 16.58% | 1,454 | Pass | N |
| Nuclear | URNJ | Uranium miners & physical fuel | 14.24% | 233 | Pass | N |
| Nuclear | NUKZ | Diversified nuclear value chain | 29.87% | 523 | Pass | N |
| Nuclear | NLR | Diversified nuclear value chain | 19.65% | 2,458 | Pass | N |
| Nuclear | SMRF | Small Modular Reactors | 19.66% | 12 | Fail | Y |

## Key issues across the three

1. **Cleantech has the most implementation risk.** About 47% of its weight (EVX, KROP, HYDR) is in ETFs flagged for delisting risk, and four of eight ETFs fail ₹1 Cr liquidity. Risk-parity weighting also puts about 60% in water, waste and agri rather than clean energy.
2. **Nuclear has the most overlap.** NLR–SMRF overlap is about 50% and URNM–NLR about 44%. SMRF ($12M AUM) was excluded in the working file but is now held at about 20%.
3. **Cyber & Quantum is the cleanest.** All three ETFs are liquid and have no delisting risk. The CIBR–BUG overlap has not been measured, and BUG holdings are missing from the working file.
4. **Working-file gaps:** holdings for BUG and URNJ are missing, all holdings are from Jun–Jul 2026, and overlap figures date from 13-Jul-2026.
