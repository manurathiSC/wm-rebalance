# Global Long-Short ETF Model (SCUSMX_0002): launch, 04-Nov-2026

Launched at 20% in each of five ETFs. The upload file is dated 03-Nov-2026.

| ETF | Weight | Segment |
|---|---|---|
| CLSE | 20% | Systematic Long-Short |
| FTLS | 20% | Systematic Long-Short |
| ORR | 20% | Discretionary Long-Short |
| MKTN | 20% | Market Neutral |
| FLSP | 20% | Market Neutral |

## Research behind the launch

The selection comes from the wm-research theme review, theme 04 "Long–Short & Market-Neutral Equity" (`systematic_long_short_equity`, built 05-Oct-2026). It picked CLSE, ORR, MKTN and FLSP, with FTLS as the alternate to CLSE and FFLS as the alternate to ORR. The live basket also holds **FTLS beside CLSE**. Nothing found so far records why. See open item 3 in [../rebalance_2026Q4/review_log.md](../rebalance_2026Q4/review_log.md).

The theme review also put FLSP in its own subsection ("Multi-Asset Style Premia"), because much of its risk sits in bond, commodity and currency trades. The smallcase files it under Market Neutral.

## Files

These are copies, saved here on 04-Dec-2026. The originals stay where they are. `tools/new_entrants/screen_new_entrants.py` and the theme review page read the wm-research copies, so **edit the theme there, not here**.

| File | What it holds | Copied from |
|---|---|---|
| [cons_1126.csv](cons_1126.csv) | Launch upload: ticker, weight, segment | Drive `Investment Research_N/Smallcases/USE smallcases/Global Long-short ETF/03112026.csv` |
| [../icon.png](../icon.png) | Smallcase icon | Drive same folder, `Long-Short Basket.png` |
| [research/systematic_long_short_equity.json](research/systematic_long_short_equity.json) | The selection: hypothesis, subsections, 13 members, 51 ETFs screened out with reasons, picks, alternates, fractional basket, State Street check | wm-research `theme_review_20261001/themes/` |
| [research/systematic_long_short_equity_research.json](research/systematic_long_short_equity_research.json) | Issuer research for each member: net and gross exposure, how the shorts are built, sources | same |
| [research/systematic_long_short_equity_fees.json](research/systematic_long_short_equity_fees.json) | Total expenses, including dividends and borrowing on shorts | same |
| [research/systematic_long_short_equity_returns.csv](research/systematic_long_short_equity_returns.csv) | CAGR, drawdown, Sharpe for each member (sheet and audit-corrected) | wm-research `theme_review_20261001/data/` |
| [research/systematic_long_short_equity_matrices.json](research/systematic_long_short_equity_matrices.json) | Return correlations and shared holdings between members | same |
| [research/broker_flags_20261013_long_short.csv](research/broker_flags_20261013_long_short.csv) | Broker flags (tradable, fractional) on 13-Oct-2026 for the 64 tickers the theme review decided on. 63 rows: MARB is missing because it is now NTRL. | Rows cut from wm-research `theme_review_20261001/etfData_20261013.csv` |

**Known stale point:** the 13-Oct broker flags show only CLSE as fractional. Redash showed all five holdings as fractional and tradable on 03-Dec-2026, so the theme review's fractional-only recommendation (CLSE alone) no longer holds.

## Left in wm-research (shared by all themes)

- Theme review page: `theme_review_20261001/index.html`
- Rules and research template: `theme_review_20261001/THEME_REVIEW_RULES.md` and `RESEARCH_BRIEF_TEMPLATE.md`
- Earlier blueprint: `theme_portfolio_blueprints_20260928/theme_portfolio_blueprints.json` (portfolio `systematic-long-short-equity`)
- Early CLSE deep dive (Aug 2026, background only): `US_ETF/selection_engine/artifacts/research_pilots/CLSE_dossier.md`
