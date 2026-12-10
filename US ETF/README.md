# US ETF smallcases

Working folder for the four Windmill US ETF smallcases managed here: Global Cleantech,
Global Cyber Security & Quantum Computing, Global Nuclear Renaissance and Global Long-Short
ETF Model. It holds their rebalances, profiles and new-ETF screens. The other live US
smallcases are not managed here.
It is organised **by portfolio**. Every skill or script that takes a theme or portfolio name
resolves it to one folder under `portfolios/` and works there.

## Layout

```
US ETF/
├── README.md                  this file
├── portfolios.json            registry: folder slug → SCID, smallcase name, theme-review id, aliases
├── portfolios/<slug>/         one folder per managed smallcase (4)
│   ├── README.md              SCID, holdings snapshot, notes
│   ├── profile.md             what it is about, sub-themes, why each ETF is held
│   ├── description.pdf        current client-facing description
│   ├── launch_<YYYY-MM-DD>/   launch upload CSV + copies of the research it rested on
│   │                          (only for smallcases launched after this repo started, e.g. long-short)
│   ├── rebalance_<YYYY>Q<n>/  one folder per rebalance: rationale, cons_<MMYY>.csv upload,
│   │                          and data/ scripts/ report/ for work done only for this smallcase
│   └── new_entrants/<date>/   new-ETF screens (hits.csv, run_info.json, decisions.csv, report.md)
├── data/                      inputs shared by every portfolio
│   ├── universe/              US_ETF_Universe_<date>.xlsx (scripts take the latest by name)
│   ├── working_files/         US Thematic ETF.xlsx (Aug-2026 selection working file)
│   ├── eodhd_prices/          shared EODHD price cache (new-entrant price checks)
│   └── templates/             Upload_stocks_template.csv
├── reviews/<name>/            work that covers several portfolios in one run
│   └── rebalance_2026Q4_thematics/   Cleantech + Cyber & Quantum + Nuclear Q4-2026 review:
│                                     scripts/ data/ report/, decision workbook, summary
└── tools/
    ├── resolve_portfolio.py   name / alias / SCID / theme id → portfolio folder
    └── new_entrants/          screen_new_entrants.py + theme_screens.json (etf-new-entrants skill)
```

## Folder names

A portfolio folder is the live smallcase name in snake_case: lowercase, and every run of
characters that is not a letter or digit (spaces, `&`, ` - `) becomes one `_`.
"Global Cyber Security & Quantum Computing" → `global_cyber_security_quantum_computing`.

| Folder | SCID | Smallcase | Theme-review id |
|---|---|---|---|
| `global_cleantech` | SCUSNM_0010 | Global Cleantech | |
| `global_cyber_security_quantum_computing` | SCUSNM_0008 | Global Cyber Security & Quantum Computing | |
| `global_long_short_etf_model` | SCUSMX_0002 | Global Long-Short ETF Model | `systematic_long_short_equity` |
| `global_nuclear_renaissance` | SCUSNM_0011 | Global Nuclear Renaissance | |

## Resolving a theme name (for skills)

```
python tools/resolve_portfolio.py "Long-Short ETF"        # → portfolios/global_long_short_etf_model
python tools/resolve_portfolio.py cleantech --json        # entry as JSON: slug, scid, name, theme_review_id, aliases, path
python tools/resolve_portfolio.py SCUSNM_0011 --path      # absolute folder path only
python tools/resolve_portfolio.py --list
```

It matches the slug, SCID, smallcase name, theme-review id and aliases, ignoring case and
punctuation, then falls back to "every query word appears in one key". If more than one
portfolio matches or none does (a smallcase not managed here), it exits 1 and lists the
options: ask the user, never guess.

## Rules

- **Taking on a smallcase:** add it to `portfolios.json` and create `portfolios/<slug>/README.md` in the same change. Use the platform name exactly for the slug.
- **Renamed smallcase:** rename the folder to the new slug and keep the old name in `aliases`.
- **Shared inputs** go in `data/`, never inside a portfolio folder. A new universe file goes in `data/universe/`.
- **One-portfolio work** goes in that portfolio's folder. A run that covers several portfolios goes in `reviews/<name>/`. Its per-portfolio outputs (rationale, upload CSV) go in each portfolio's `rebalance_<YYYY>Q<n>/`.
- Rebalance folders freeze their inputs in `data/` so the review can be reproduced (same convention as `../realty_tracker`).
- Theme-review blueprints that are not live yet (e.g. `managed_futures_trend`) have no folder here. They live in wm-research `theme_review_20261001/themes/`, and their new-entrant runs go to `tools/new_entrants/runs/`.

*Restructured 2026-12-04 from the old task-based layout (`rebalance_2026Q4/`, `universe_delta/`, `smallcase_profiles/`, `Descriptions/`).*
