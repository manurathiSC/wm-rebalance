"""Find ETFs that are new to the universe and may belong in a given portfolio.

Old universe = the 5,210 ETFs screened in the 2026-10 theme review (v6 category scores).
New universe = latest <US ETF>/data/universe/US_ETF_Universe_<date>.xlsx (sheet 'ETF Universe', header row 2).
New entrant  = ticker in the new file and not in the old one.

For one portfolio (resolved by name, alias, scid, theme id or portfolio slug through
theme_screens.json and <US ETF>/portfolios.json), the script lists new entrants that match
its search, and marks:
  - tickers the theme review already decided (members / screened / State Street considered),
  - tickers decided in an earlier run of this script (decisions.csv in the run folders),
  - broker flags from the latest etfData_*.csv next to tt_fraction / tt_tradable,
  - suspect AUM (the ETN placeholder value repeated across many products).
Run folder: <US ETF>/portfolios/<slug>/new_entrants/<date>/ when the registry entry names a
live portfolio ("portfolio": slug), else tools/new_entrants/runs/<date>_<theme_id>/ (theme
review blueprints that are not live yet). Read-only except for that folder.

Usage:
  python screen_new_entrants.py --list
  python screen_new_entrants.py "Long-Short ETF" [--universe PATH] [--out-dir DIR] [--objectives]
  python screen_new_entrants.py "Long-Short ETF" --regex-extra "covered call"   # one-off widening
  python screen_new_entrants.py --price-check T1,T2                         # EODHD first date, since-launch return
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import sys
import warnings
from datetime import date
from pathlib import Path

warnings.filterwarnings("ignore")
import pandas as pd  # noqa: E402

HERE = Path(__file__).resolve().parent
US_ETF = HERE.parents[1]
UNIVERSE_DIR = US_ETF / "data" / "universe"
PRICE_CACHE = US_ETF / "data" / "eodhd_prices"
PORTFOLIOS = json.loads((US_ETF / "portfolios.json").read_text(encoding="utf-8"))
REPOS = Path.home() / "Repos"
SE = REPOS / "wm-research/US_ETF/selection_engine"
RUNS = SE / "category_selection/artifacts/runs"
THEMES = RUNS / "theme_review_20261001/themes"
OLD_UNIVERSE = RUNS / "category_selection_20260907_v6_category_only_scoring/category_scores/all_etf_category_scores.csv"
BROKER_GLOB = str(RUNS / "theme_review_20261001/etfData*.csv")
REGISTRY = HERE / "theme_screens.json"
SHELF_COLS = ["primary_shelf", "primary_subshelf", "original_shelf", "original_subshelf", "etf_type"]
KEEP = ["ticker", "name", "aum_usd_m", "aum_suspect", "expense_ratio", "tt_tradable", "tt_fraction",
        "broker_tradable", "broker_fractional", "db_status", "delisting_risk", "avg_liq_in_millions",
        "30D median traded value", "1 Cr PASSES ALL 3", "primary_shelf", "primary_subshelf",
        "themes_tag", "windmill_us_smallcases", "match", "prior_decision", "Objective"]


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def load_registry() -> dict:
    return {k: v for k, v in json.loads(REGISTRY.read_text(encoding="utf-8")).items() if not k.startswith("_")}


def load_cfg(tid: str, e: dict) -> dict:
    """Theme review config, or a stub built from the registry entry for portfolios outside the theme review."""
    if e.get("theme_config"):
        return json.loads((THEMES / e["theme_config"]).read_text(encoding="utf-8"))
    return {"name": e.get("name", tid), "source_portfolios": [],
            "members": [{"ticker": t, "subsection": "current holding"} for t in e.get("members", [])]}


def entry_keys(tid: str, e: dict) -> list[str]:
    cfg = load_cfg(tid, e)
    p = PORTFOLIOS.get(e.get("portfolio") or "", {})
    return [tid, cfg.get("name", ""), *cfg.get("source_portfolios", []), *e.get("aliases", []),
            e.get("portfolio") or "", p.get("scid", ""), p.get("name", ""), *p.get("aliases", [])]


def run_root(tid: str, e: dict) -> Path:
    """Where this portfolio's runs live (see module docstring)."""
    return US_ETF / "portfolios" / e["portfolio"] / "new_entrants" if e.get("portfolio") else HERE / "runs"


def resolve(name: str, reg: dict) -> str:
    q = norm(name)
    for tid, e in reg.items():
        if any(norm(k) == q for k in entry_keys(tid, e)):
            return tid
    for tid, e in reg.items():  # loose: every query word appears in an alias
        if any(set(q.split()) <= set(norm(k).split()) for k in entry_keys(tid, e)):
            return tid
    sys.exit(f"'{name}' is not in {REGISTRY.name}. Theme configs available:\n  "
             + "\n  ".join(sorted(p.stem for p in THEMES.glob("*.json") if not p.stem.endswith(("_research", "_fees"))))
             + "\nAdd an entry for it (see the skill) and rerun.")


def latest_universe() -> Path:
    files = sorted(UNIVERSE_DIR.glob("US_ETF_Universe_*.xlsx"))
    if not files:
        sys.exit(f"no US_ETF_Universe_*.xlsx in {UNIVERSE_DIR}")
    return files[-1]


def broker_flags() -> tuple[pd.DataFrame, str]:
    path = sorted(glob.glob(BROKER_GLOB))[-1]
    b = pd.read_csv(path, usecols=["ticker", "type", "flags_tradable", "flags_fractionOrderAllowed"], low_memory=False)
    b = b[b.type.eq("etf")].drop_duplicates("ticker").set_index("ticker")
    return b.rename(columns={"flags_tradable": "broker_tradable", "flags_fractionOrderAllowed": "broker_fractional"})[
        ["broker_tradable", "broker_fractional"]], Path(path).name


def prior_decisions(tid: str, e: dict, cfg: dict) -> dict[str, str]:
    out = {}
    for m in cfg.get("members", []):
        out[m["ticker"]] = f"theme review member ({m.get('subsection', '')})"
    for s in cfg.get("screened", []):
        out[s["ticker"]] = "theme review screened"
    for s in cfg.get("state_street", {}).get("considered", []):
        out[s["ticker"]] = "theme review State Street considered"
    # ticker changes: an old screened reason may name the new ticker (MARB -> "ticker now NTRL")
    for s in cfg.get("screened", []):
        for t in re.findall(r"\b[A-Z]{2,5}\b", s.get("reason", "")):
            out.setdefault(t, f"named in theme review screened row {s['ticker']} (ticker change?)")
    runs = glob.glob(str(HERE / "runs" / f"*_{tid}" / "decisions.csv"))  # pre-portfolio-folder runs
    if e.get("portfolio"):
        runs += glob.glob(str(run_root(tid, e) / "*" / "decisions.csv"))
    for f in sorted(runs, key=lambda p: Path(p).parent.name):
        d = pd.read_csv(f)
        for r in d.itertuples():
            out[r.ticker] = f"{Path(f).parent.name}: {r.decision}"
    return out


def price_check(tickers: list[str]) -> None:
    sys.path.insert(0, str(REPOS / "wm-research"))
    from common.data_sources.eodhd import fetch_prices
    for t in tickers:
        try:
            df = fetch_prices(t, cache_dir=str(PRICE_CACHE), column=None, force=True)
            px = df["adjusted_close"].dropna()
            adv = (df["close"] * df["volume"]).tail(30).median() / 1e6
            yrs = (px.index[-1] - px.index[0]).days / 365.25
            tr = px.iloc[-1] / px.iloc[0] - 1
            print(f"{t:6s} first {px.index[0].date()}  last {px.index[-1].date()} {df['close'].iloc[-1]:.2f}  "
                  f"since launch {tr * 100:+.1f}% over {yrs:.1f}y  30d median traded ${adv:.2f}m/day")
        except Exception as e:  # noqa: BLE001
            print(f"{t:6s} EODHD failed: {e}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("portfolio", nargs="?")
    ap.add_argument("--list", action="store_true", help="list registered portfolios and their aliases")
    ap.add_argument("--universe", help="new universe xlsx (default: latest US_ETF_Universe_*.xlsx)")
    ap.add_argument("--regex-extra", help="extra regex OR-ed in for this run only")
    ap.add_argument("--objectives", action="store_true", help="print each open hit's objective")
    ap.add_argument("--out-dir", help="write hits.csv here (default: portfolios/<slug>/new_entrants/<date>)")
    ap.add_argument("--price-check", help="comma-separated tickers: EODHD first date and since-launch return")
    a = ap.parse_args()

    if a.price_check:
        return price_check([t.strip().upper() for t in a.price_check.split(",")])
    reg = load_registry()
    if a.list:
        for tid, e in reg.items():
            print(f"{tid} -> {run_root(tid, e).relative_to(US_ETF)}: {', '.join(e['aliases'])}")
        return
    if not a.portfolio:
        ap.error("give a portfolio name, --list or --price-check")

    tid = resolve(a.portfolio, reg)
    e = reg[tid]
    cfg = load_cfg(tid, e)
    uni_path = Path(a.universe) if a.universe else latest_universe()
    new = pd.read_excel(uni_path, sheet_name="ETF Universe", header=1)
    old = set(pd.read_csv(OLD_UNIVERSE, usecols=["ticker"]).ticker)
    ent = new[~new.ticker.isin(old)].copy()

    placeholder = new.aum_usd_m.value_counts()
    placeholder = set(placeholder[placeholder >= 10].index)  # one AUM value shared by 10+ products = filler
    ent["aum_suspect"] = ent.aum_usd_m.isin(placeholder)

    hard = ent.primary_shelf.isin(e.get("hard_exclude_shelf", []))
    pool = ent[~hard]
    text = pool.name.fillna("") + " || " + pool.Objective.fillna("") + " || " + pool.themes_tag.fillna("")
    shelf = pool[SHELF_COLS].fillna("").astype(str).agg(" | ".join, axis=1)
    rx = e["regex"] + (f"|{a.regex_extra}" if a.regex_extra else "")
    m_text = text.str.contains(rx, case=False, regex=True)
    m_name = pool.name.fillna("").str.contains(e["name_regex"], case=False, regex=True)
    m_shelf = shelf.str.contains(e["shelf_regex"], case=False, regex=True)
    hits = pool[m_text | m_name | m_shelf].copy()
    hits["match"] = [",".join(k for k, v in (("text", m_text[i]), ("name", m_name[i]), ("shelf", m_shelf[i])) if v)
                     for i in hits.index]

    flags, bfile = broker_flags()
    hits = hits.join(flags, on="ticker")
    prior = prior_decisions(tid, e, cfg)
    hits["prior_decision"] = hits.ticker.map(prior).fillna("")
    hits = hits.sort_values("aum_usd_m", ascending=False, na_position="last")[KEEP]

    open_ = hits[hits.prior_decision.eq("")]
    print(f"Portfolio: {cfg['name']} ({tid})  |  theme members: {', '.join(m['ticker'] for m in cfg['members'])}")
    print(f"Old universe {len(old):,} ETFs (v6)  |  new universe {len(new):,} ETFs ({uni_path.name})  |  new entrants {len(ent):,}")
    print(f"Hard-excluded shelves {e.get('hard_exclude_shelf')}: {int(hard.sum())}  |  searched {len(pool):,}  |  "
          f"hits {len(hits)} (text {int(m_text.sum())}, name {int(m_name.sum())}, shelf {int(m_shelf.sum())})  |  "
          f"already decided {len(hits) - len(open_)}  |  open {len(open_)}")
    print(f"Broker flags from {bfile} (blank = not in that file: a new listing). tt_* = universe file.\n")
    yn = lambda v: "?" if pd.isna(v) else ("Y" if v in (1, True, "true", "True") else "N")  # noqa: E731
    for r in hits.itertuples():
        aum = "—" if pd.isna(r.aum_usd_m) else f"${r.aum_usd_m:,.0f}m" + ("*" if r.aum_suspect else "")
        liq = "—" if pd.isna(r.avg_liq_in_millions) else f"${r.avg_liq_in_millions:.2f}m"
        fee = "—" if pd.isna(r.expense_ratio) else f"{r.expense_ratio}"
        print(f"{r.ticker:6s} {str(r.name)[:50]:50s} | {str(r.primary_shelf)[:14]:14s} {str(r.primary_subshelf)[:18]:18s} "
              f"| {aum:>9s} | liq {liq:>7s}/d | fee {fee:>6s} | TT trad {yn(r.tt_tradable)} frac {yn(r.tt_fraction)} "
              f"| broker trad {yn(r.broker_tradable)} frac {yn(r.broker_fractional)} | {r.match}"
              + (f" | DECIDED: {r.prior_decision}" if r.prior_decision else ""))
        if a.objectives and not r.prior_decision:
            print(f"       {str(r.Objective)[:900]}")
    print("\n* AUM shared by 10+ products in the universe file: placeholder, check the issuer page.")

    day = f"{date.today():%Y-%m-%d}"
    out = Path(a.out_dir) if a.out_dir else run_root(tid, e) / (day if e.get("portfolio") else f"{day}_{tid}")
    out.mkdir(parents=True, exist_ok=True)
    hits.to_csv(out / "hits.csv", index=False, encoding="utf-8-sig")
    (out / "run_info.json").write_text(json.dumps({
        "portfolio_query": a.portfolio, "theme_id": tid, "universe": uni_path.name, "old_universe": OLD_UNIVERSE.name,
        "n_old": len(old), "n_new": len(new), "n_new_entrants": len(ent), "n_hard_excluded": int(hard.sum()),
        "n_hits": len(hits), "n_open": len(open_), "regex": rx, "name_regex": e["name_regex"],
        "shelf_regex": e["shelf_regex"], "broker_file": bfile}, indent=2), encoding="utf-8")
    print(f"wrote {out / 'hits.csv'}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
