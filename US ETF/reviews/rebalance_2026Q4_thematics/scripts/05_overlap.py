"""Step 5b: holdings-overlap analysis for current + proposed + optional ETFs in the three smallcases.

    python scripts/05_overlap.py          (after 04_fetch_holdings.py)

Overlap of two ETFs = sum over common securities of min(weight A, weight B), in % of net assets (0-100).
  - Nov-2026 figure: from data/holdings_latest.csv. If either fund is TOP25-only, the figure is a FLOOR
    (undisclosed tail positions can only add overlap). Cash / currency lines never count.
  - Jul-2026 figure: full-holdings master matrix (wm-research Baskets/US_etfs_overlap_matrix_13072026_master.xlsx,
    extracted by 04b_extract_july_overlap.py). Used as the full-book cross-check for TOP25 funds.
  - Headline = Nov figure. When a book is TOP25-only it is shown as a range [floor, ceiling]: the ceiling adds the
    most the undisclosed tail could add (each tail position is <= that fund's 25th-largest weight). The July figure
    is shown beside it, never mixed in (books changed since July, e.g. ICLN cut Bloom from ~14% to ~5%).
Look-through: current portfolio at live website weights; proposed portfolio at EQUAL weight (illustration only - weights
are out of scope this round). Output: data/overlap_results.json, data/overlap_pairs.csv, data/overlap_lookthrough.csv
"""
import json
import pathlib
import sys
import warnings
from itertools import combinations
warnings.filterwarnings("ignore")
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from decisions import R  # noqa: E402
from holding_keys import key, is_security  # noqa: E402

DATA = HERE.parent / "data"
LIVE = {
    "QCLN": 5.95, "TAN": 6.73, "FAN": 12.90, "HYDR": 6.25, "LIT": 8.25, "PHO": 19.25, "EVX": 21.79, "KROP": 18.84,
    "CIBR": 39.01, "BUG": 31.05, "WQTM": 29.92,
    "URNM": 16.58, "URNJ": 14.24, "NUKZ": 29.87, "NLR": 19.65, "SMRF": 19.66,
}
OTHER_WINDMILL = {  # live weights from the universe file's 'Windmill holdings' sheet (27-Nov-2026)
    "SCUSNM_0005 AI - Power & Data Centre": {"XLU": 45.2, "GRID": 22.1, "DTCR": 20.3, "NLR": 12.4},
    "SCUSNM_0002 AI - Chip & Hardware": {"SMH": 33.6, "COPX": 26.5, "REMX": 25.6, "DRAM": 14.4},
}
STATUS = {"KEEP": "Keep", "KEEP-EXCEPTION": "Keep (exception)", "ADD": "Add", "REPLACE": "Leaving", "REMOVE": "Leaving",
          "OPTIONAL": "Optional", "NOT RECOMMENDED": "Not recommended (reference)", "DECLINED": "Not added (team call)"}
PROPOSED = {"KEEP", "KEEP-EXCEPTION", "ADD"}

# ---------------- holdings -> {etf: {key: weight}}
h = pd.read_csv(DATA / "holdings_latest.csv")
h["key"] = h.holding_name.map(key)
h["is_sec"] = h.key.map(is_security)
sec = h[h.is_sec & (h.weight_pct > 0)]
W = {e: g.groupby("key").weight_pct.sum().to_dict() for e, g in sec.groupby("etf")}
# display name per security: prefer a mixed-case spelling (issuer files are often ALL CAPS), then the largest position
NAME = (sec.assign(caps=sec.holding_name.str.isupper()).sort_values(["caps", "weight_pct"], ascending=[True, False])
        .drop_duplicates("key").set_index("key").holding_name.to_dict())
cov = h.groupby("etf").agg(coverage=("coverage", "first"), source=("source", "first"), as_of=("as_of", "first"),
                           rows=("key", "size"), total_holdings=("fund_total_holdings", "max"))
cov["weight_covered"] = sec.groupby("etf").weight_pct.sum().round(1)
cov["full_book"] = (cov.coverage == "FULL") | (cov.total_holdings.fillna(999) <= 25) | (cov.weight_covered >= 99)

jul = pd.read_csv(DATA / "overlap_matrix_jul2026_full_holdings.csv").drop_duplicates("ticker").set_index("ticker")
jul = (jul.clip(lower=0) * 100).round(1)


def ov(a, b):
    A, B = W.get(a, {}), W.get(b, {})
    common = set(A) & set(B)
    contrib = sorted(((min(A[k], B[k]), k) for k in common), reverse=True)
    return min(100.0, sum(c for c, _ in contrib)), len(common), contrib


def tail(e):
    """(undisclosed weight, max weight of any undisclosed position) for a fund; (0, 0) for a full book."""
    if cov.full_book.get(e, False):
        return 0.0, 0.0
    return max(0.0, 100 - cov.weight_covered[e]), min(W[e].values())


def ceiling(a, b, floor):
    A, B = W[a], W[b]
    (ta, ma), (tb, mb) = tail(a), tail(b)
    x1 = sum(min(w, ma) for k, w in B.items() if k not in A) if ta else 0   # A's tail matching B's visible names
    x2 = sum(min(w, mb) for k, w in A.items() if k not in B) if tb else 0   # B's tail matching A's visible names
    return min(100.0, floor + min(ta, x1) + min(tb, x2) + min(ta, tb))


def pair_row(a, b):
    o, n, contrib = ov(a, b)
    exact = bool(cov.full_book.get(a, False) and cov.full_book.get(b, False))
    j = jul.loc[a, b] if (a in jul.index and b in jul.columns) else None
    ceil = o if exact else ceiling(a, b, o)
    return {"a": a, "b": b, "overlap_nov": round(o, 1), "ceiling_nov": round(ceil, 1),
            "basis_nov": "exact (both full books)" if exact else "floor (a top-25 book)",
            "overlap_jul_full": None if j is None or pd.isna(j) else float(j), "headline": round(o, 1),
            "common_names": n,
            "top_shared": "; ".join(f"{NAME.get(k, k)} {c:.1f}" for c, k in contrib[:5])}


def band(x):
    return "Very high (>=50%)" if x >= 50 else "High (30-50%)" if x >= 30 else "Moderate (15-30%)" if x >= 15 else "Low (<15%)"


def lookthrough(weights):
    """weights: {etf: % of portfolio}; returns Series key -> % of portfolio and the share of portfolio not visible."""
    tot = sum(weights.values())
    s = {}
    for e, we in weights.items():
        for k, w in W.get(e, {}).items():
            s[k] = s.get(k, 0) + we / tot * w          # % of portfolio
    s = pd.Series(s).sort_values(ascending=False)
    return s


def lt_summary(weights, label):
    s = lookthrough(weights)
    holders = {k: sorted(e for e in weights if k in W.get(e, {})) for k in s.index[:20]}
    top = [{"name": NAME.get(k, k), "weight_pct": round(v, 2), "held_by": ", ".join(holders[k]), "n_etfs": len(holders[k])}
           for k, v in s.head(15).items()]
    repeated = s[[len([e for e in weights if k in W.get(e, {})]) >= 2 for k in s.index]]
    return {"label": label, "visible_pct": round(s.sum(), 1), "distinct_names": int(len(s)),
            "top10_pct": round(s.head(10).sum(), 1), "max_name": NAME.get(s.index[0], s.index[0]),
            "max_name_pct": round(s.iloc[0], 2),
            "names_in_2plus_etfs": int(len(repeated)), "weight_in_names_held_2plus": round(repeated.sum(), 1),
            "top": top}


def port_overlap(w1, w2):
    a, b = lookthrough(w1), lookthrough(w2)
    common = a.index.intersection(b.index)
    contrib = pd.concat([a[common], b[common]], axis=1).min(axis=1).sort_values(ascending=False)
    return round(contrib.sum(), 1), "; ".join(f"{NAME.get(k, k)} {v:.1f}" for k, v in contrib.head(6).items())


reg = pd.DataFrame(R)
out = {"coverage": cov.reset_index().to_dict("records"), "smallcases": {}, "cross": []}
pairs_all, lt_rows = [], []
MATRIX_EXTRA = {"WCBR", "HACK", "IHAK"}  # rejected funds whose rejection rests on duplication -> show the evidence
for sc, g in reg.groupby("smallcase", sort=False):
    g = g[g.ticker.isin(W.keys()) & (g.action.isin(PROPOSED | {"REPLACE", "REMOVE", "OPTIONAL", "DECLINED"})
                                     | g.ticker.isin(MATRIX_EXTRA))]
    members = g[["ticker", "action", "current", "subtheme"]].to_dict("records")
    tick = [m["ticker"] for m in members]
    pairs = []
    for a, b in combinations(tick, 2):
        r = pair_row(a, b)
        r["band"] = band(r["headline"])
        r["smallcase"] = sc
        r["status_a"], r["status_b"] = STATUS[g.set_index("ticker").action[a]], STATUS[g.set_index("ticker").action[b]]
        pairs.append(r)
    pairs.sort(key=lambda r: -r["headline"])
    pairs_all += pairs
    prop = g[g.action.isin(PROPOSED)].ticker.tolist()
    cur = g[g.current].ticker.tolist()
    # each proposed ETF vs the equal-weight composite of the other proposed ETFs ("does it add anything unique?")
    rest = []
    for t in prop + g[g.action.isin(["OPTIONAL", "DECLINED"])].ticker.tolist():
        others = [x for x in prop if x != t]
        comp = lookthrough({x: 1 for x in others})
        A = W[t]
        o = sum(min(A[k], comp.get(k, 0)) for k in A)
        mx = max((pair_row(t, x)["headline"], x) for x in others)
        rest.append({"ticker": t, "status": STATUS[g.set_index("ticker").action[t]],
                     "overlap_with_rest_of_basket": round(o, 1), "max_pair_overlap": mx[0], "max_pair_with": mx[1],
                     "unique_share_floor": round(100 - o, 1) if cov.full_book[t] else None})
    cur_lt = lt_summary({t: LIVE[t] for t in cur}, "Current portfolio (live weights)")
    prop_lt = lt_summary({t: 1 for t in prop}, "Proposed portfolio (equal weight, illustrative)")
    for lab, d in [("current", cur_lt), ("proposed_eq", prop_lt)]:
        for i, x in enumerate(d["top"], 1):
            lt_rows.append({"smallcase": sc, "portfolio": d["label"], "rank": i, **x})
    out["smallcases"][sc] = {"members": members, "pairs": pairs, "rest": rest, "lt_current": cur_lt, "lt_proposed": prop_lt,
                             "proposed": prop, "current": cur}
    print(f"\n=== {sc}\n", pd.DataFrame(pairs)[["a", "b", "overlap_nov", "ceiling_nov", "overlap_jul_full", "common_names", "top_shared"]]
          .head(16).to_string(index=False))
    print(pd.DataFrame(rest).to_string(index=False))
    for d in (cur_lt, prop_lt):
        print(d["label"], {k: v for k, v in d.items() if k not in ("top", "label")})
        print("   ", "; ".join(f"{x['name']} {x['weight_pct']} [{x['held_by']}]" for x in d["top"][:8]))

# ---------------- scenario comparison: which basket gives the most distinct exposure? (all equal weight)
CT8 = ["QCLN", "TAN", "FAN", "HYDR", "LIT", "PHO", "EVX", "MOO"]     # final list, team decision 30-Nov-2026
SCEN = {  # explicit lists so the comparison does not move when the register changes
    "Global Cleantech": [
        ("Current 8 (live weights)", ["QCLN", "TAN", "FAN", "HYDR", "LIT", "PHO", "EVX", "KROP"], "live", False),
        ("Final 8: MOO replaces KROP", CT8, "eq", True),
        ("Final 8 + ICLN (not added)", CT8 + ["ICLN"], "eq", False),
        ("Final 8 + GRID (not added)", CT8 + ["GRID"], "eq", False),
        ("First-pass 10: + ICLN + GRID", CT8 + ["ICLN", "GRID"], "eq", False),
        ("Final 8 + CGW", CT8 + ["CGW"], "eq", False),
    ],
    "Global Cyber Security & Quantum Computing": [
        ("Current 3 (live weights)", ["CIBR", "BUG", "WQTM"], "live", False),
        ("Final 3: no change", ["CIBR", "BUG", "WQTM"], "eq", True),
        ("First-pass 4: + QTUM (not added)", ["CIBR", "BUG", "WQTM", "QTUM"], "eq", False),
        ("Final 3 + WCBR", ["CIBR", "BUG", "WQTM", "WCBR"], "eq", False),
    ],
    "Global Nuclear Renaissance": [
        ("Current 5 (live weights)", ["URNM", "URNJ", "NUKZ", "NLR", "SMRF"], "live", False),
        ("Final 5: no change", ["URNM", "URNJ", "NUKZ", "NLR", "SMRF"], "eq", True),
        ("First-pass proposal: URNM, URNJ, URA, NLR, NUKZ", ["URNM", "URNJ", "URA", "NLR", "NUKZ"], "eq", False),
        ("A: URA replaces URNM, SMRF removed (not adopted)", ["URA", "URNJ", "NLR", "NUKZ"], "eq", False),
        ("B: no URA (URNM, URNJ, NLR, NUKZ)", ["URNM", "URNJ", "NLR", "NUKZ"], "eq", False),
        ("C: drop URNJ (URA, URNM, NLR, NUKZ)", ["URA", "URNM", "NLR", "NUKZ"], "eq", False),
    ],
}


def scen_metrics(tick, wmode):
    w = {t: (LIVE[t] if wmode == "live" else 1) for t in tick}
    pr = [pair_row(a, b) for a, b in combinations(tick, 2)]
    mx = max(pr, key=lambda r: r["headline"]) if pr else None
    s = lt_summary(w, "")
    return {"etfs": ", ".join(tick), "n": len(tick), "weighting": "live" if wmode == "live" else "equal",
            "avg_pair_overlap": round(sum(r["headline"] for r in pr) / len(pr), 1) if pr else 0,
            "max_pair": f"{mx['a']}-{mx['b']} {mx['headline']}" if mx else "",
            "pairs_ge_30": sum(r["headline"] >= 30 for r in pr),
            "distinct_names": s["distinct_names"], "top10_pct": s["top10_pct"],
            "largest_name": f"{s['max_name']} {s['max_name_pct']}", "weight_in_names_held_2plus": s["weight_in_names_held_2plus"]}


out["scenarios"] = []
for sc, lst in SCEN.items():
    for lab, tick, wm, chosen in lst:
        out["scenarios"].append({"smallcase": sc, "scenario": lab, "chosen": chosen, **scen_metrics(tick, wm)})
    assert sorted(next(t for _, t, _, c in lst if c)) == sorted(out["smallcases"][sc]["proposed"]), f"{sc}: chosen scenario != register"
print("\n=== scenarios\n", pd.DataFrame(out["scenarios"]).drop(columns=["etfs"]).to_string(index=False))

# ---------------- cross-smallcase look-through (current at live weights; proposed at equal weight)
cur_ports = {sc: {t: LIVE[t] for t in v["current"]} for sc, v in out["smallcases"].items()}
prop_ports = {sc: {t: 1 for t in v["proposed"]} for sc, v in out["smallcases"].items()}
for sc in prop_ports:
    for other in list(prop_ports) + list(OTHER_WINDMILL):
        if other == sc or (other in prop_ports and list(prop_ports).index(other) < list(prop_ports).index(sc)):
            continue
        ow_cur = cur_ports.get(other, OTHER_WINDMILL.get(other))
        ow_prop = prop_ports.get(other, OTHER_WINDMILL.get(other))
        o_cur, _ = port_overlap(cur_ports[sc], ow_cur)
        o_prop, top = port_overlap(prop_ports[sc], ow_prop)
        out["cross"].append({"a": sc, "b": other, "overlap_current_pct": o_cur, "overlap_proposed_pct": o_prop,
                             "shared_etfs_proposed": ", ".join(sorted(set(prop_ports[sc]) & set(ow_prop))),
                             "top_shared_names": top})
print("\n=== cross-smallcase\n", pd.DataFrame(out["cross"]).to_string(index=False))
pd.DataFrame(out["scenarios"]).to_csv(DATA / "overlap_scenarios.csv", index=False)
pd.DataFrame(out["cross"]).to_csv(DATA / "overlap_cross_smallcase.csv", index=False)

pd.DataFrame(pairs_all).to_csv(DATA / "overlap_pairs.csv", index=False)
pd.DataFrame(lt_rows).to_csv(DATA / "overlap_lookthrough.csv", index=False)
(DATA / "overlap_results.json").write_text(json.dumps(out, default=str, indent=1), encoding="utf-8")
print("\ncoverage\n", cov.to_string())
