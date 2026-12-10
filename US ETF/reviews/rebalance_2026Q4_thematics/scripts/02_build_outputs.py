"""Merge decision register (decisions.py) with universe metrics and overlap results -> Excel workbook + JSON for the page.

Run order:  01_candidate_search.py -> 04_fetch_holdings.py -> 05_overlap.py -> 06_turnover_liquidity.py
            -> 07_fractional_eligibility.py -> 02_build_outputs.py -> 03_build_report_html.py
Outputs: ../US_ETF_rebalance_review_2026Q4.xlsx, ../data/report_data.json
"""
import json
import pathlib
import sys
import warnings
warnings.filterwarnings("ignore")
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from decisions import R, SUBTHEMES, BLOCKED, OVERLAP_RULES, OVERLAP_VERDICT, LIQ1M_RULES, LIQ1M_NOTE  # noqa: E402

ROOT = HERE.parents[2]                      # .../US ETF
OUTDIR = HERE.parent                        # .../reviews/rebalance_2026Q4_thematics
UNIVERSE = ROOT / "data" / "universe" / "US_ETF_Universe_2026-11-27.xlsx"
uni = pd.read_excel(UNIVERSE, sheet_name="ETF Universe", header=1)
uni = uni.drop_duplicates("ticker").set_index("ticker")

# live weights from the smallcase website (checked 30-Nov-2026) and the sub-theme each currently sits in
LIVE = {
    "QCLN": 5.95, "TAN": 6.73, "FAN": 12.90, "HYDR": 6.25, "LIT": 8.25, "PHO": 19.25, "EVX": 21.79, "KROP": 18.84,
    "CIBR": 39.01, "BUG": 31.05, "WQTM": 29.92,
    "URNM": 16.58, "URNJ": 14.24, "NUKZ": 29.87, "NLR": 19.65, "SMRF": 19.66,
}
CURRENT_SUB = {"SMRF": "Small Modular Reactors"}  # all others: same as decision-register sub-theme

M = {  # universe column -> output name
    "name": "name", "aum_usd_m": "aum_usd_m", "delisting_risk": "delisting_risk_flag", "expense_ratio": "expense_ratio_pct",
    "tt_fraction": "fractionable", "1 Cr PASSES ALL 3": "passes_1cr", "30D median traded value": "median_traded_value_30d_usd_m",
    "1 Cr % Days Liquid": "pct_days_1cr_liquid", "1 Cr Worst-Day Impact": "worst_day_impact_pct",
    "windmill_us_smallcases": "other_windmill_smallcases",
}

rows = []
for r in R:
    u = uni.loc[r["ticker"]]
    d = dict(r)
    for k, v in M.items():
        d[v] = u[k]
    d["aum_ge_100m"] = bool(u["aum_usd_m"] >= 100)
    d["live_weight_pct"] = LIVE.get(r["ticker"])
    d["current_subtheme"] = CURRENT_SUB.get(r["ticker"], r["subtheme"]) if r["current"] else ""
    rows.append(d)
df = pd.DataFrame(rows)
df["passes_1cr"] = df["passes_1cr"].astype(bool)
df["fractionable"] = df["fractionable"].astype(bool)
df["other_windmill_smallcases"] = df["other_windmill_smallcases"].fillna("")

# sanity: every proposed ADD must clear the hard floor
bad = df[(df.action == "ADD") & (~df.aum_ge_100m)]
assert bad.empty, bad[["ticker", "aum_usd_m"]]

IN_PROPOSED = {"KEEP", "KEEP-EXCEPTION", "ADD"}
df["in_proposed"] = df.action.isin(IN_PROPOSED)

# ---------------- $1M turnover check (06_turnover_liquidity.py)
L1 = pd.read_csv(OUTDIR / "data" / "turnover_liquidity_1m.csv").set_index("ticker")
L1_MAP = {"passes_1m": "passes_1m", "fails": "fails_1m_rules", "liq_perc_days_rpt": "pct_days_1m_liquid",
          "liq_one_mil_perc_rpt": "one_mil_pct_of_mean_adv", "liq_max_rpt": "one_mil_worst_day_impact_pct",
          "mean_turnover_usd_m": "mean_turnover_66d_usd_m", "max_order_passing_usd_m": "max_order_passing_all_3_usd_m"}
for k, v in L1_MAP.items():
    df[v] = df.ticker.map(L1[k])
assert df.passes_1m.notna().all(), df[df.passes_1m.isna()].ticker.tolist()
df["passes_1m"] = df.passes_1m.astype(bool)
df["fails_1m_rules"] = df.fails_1m_rules.fillna("")
df["liq_1m_note"] = df.ticker.map(LIQ1M_NOTE).fillna("")

# ---------------- fractional eligibility, official rule (07_fractional_eligibility.py)
FR = pd.read_csv(OUTDIR / "data" / "fractional_eligibility.csv").set_index("ticker")
for c in ["fail_reasons_official", "fail_reasons_25nov"]:
    FR[c] = FR[c].fillna("")
FR_MAP = {"eligible_official": "frac_eligible_official", "fail_reasons_official": "frac_fail_official",
          "eligible_on_25nov": "frac_eligible_25nov", "fail_reasons_25nov": "frac_fail_25nov",
          "last_price": "frac_last_price", "latest_volume": "frac_latest_volume_27nov",
          "volume_25nov": "frac_volume_25nov", "avg_volume_30d": "frac_avg_volume_30d", "aum_m": "frac_aum_m_tt"}
for k, v in FR_MAP.items():
    df[v] = df.ticker.map(FR[k])
assert df.frac_eligible_25nov.notna().all()
df["frac_eligible_25nov"] = df.frac_eligible_25nov.astype(bool)


def flags(x):
    f = []
    if not x.aum_ge_100m: f.append("AUM < $100M (delisting risk)")
    if not x.passes_1cr: f.append("fails 1 Cr liquidity")
    if not x.passes_1m: f.append(f"fails $1M turnover check ({x.fails_1m_rules})")
    if not x.frac_eligible_25nov: f.append(f"fails fractional rule ({x.frac_fail_25nov})")
    return "; ".join(f)
df["flags"] = df.apply(flags, axis=1)

# ---------------- overlap results (05_overlap.py)
OV = json.loads((OUTDIR / "data" / "overlap_results.json").read_text(encoding="utf-8"))
ov_pairs = pd.read_csv(OUTDIR / "data" / "overlap_pairs.csv")
ov_scen = pd.read_csv(OUTDIR / "data" / "overlap_scenarios.csv")
ov_lt = pd.read_csv(OUTDIR / "data" / "overlap_lookthrough.csv")
ov_cross = pd.read_csv(OUTDIR / "data" / "overlap_cross_smallcase.csv")
ov_cov = pd.DataFrame(OV["coverage"])
holdings = pd.read_csv(OUTDIR / "data" / "holdings_latest.csv")


def max_pair_vs_proposed(x):
    """Largest Nov overlap of this ETF with any ETF in the final proposed list of its smallcase."""
    prop = set(OV["smallcases"][x.smallcase]["proposed"]) - {x.ticker}
    p = ov_pairs[(ov_pairs.smallcase == x.smallcase) & (((ov_pairs.a == x.ticker) & ov_pairs.b.isin(prop)) |
                                                        ((ov_pairs.b == x.ticker) & ov_pairs.a.isin(prop)))]
    if p.empty:
        return ""
    r = p.sort_values("headline").iloc[-1]
    other = r.b if r.a == x.ticker else r.a
    return f"{other} {r.headline:.1f}%" + ("" if r.basis_nov.startswith("exact") else " (floor)")


sys.path.insert(0, str(HERE))
from holding_keys import key, is_security  # noqa: E402
_h = holdings.assign(k=holdings.holding_name.map(key))
_h = _h[_h.k.map(is_security)].sort_values("weight_pct", ascending=False)
TOP_NOV = {t: "; ".join(f"{n} {w:.1f}" for n, w in zip(g.holding_name.head(5), g.weight_pct.head(5))) + f" ({g.as_of.iat[0]})"
           for t, g in _h.groupby("etf")}
df["top_holdings_nov"] = df.ticker.map(TOP_NOV).fillna("")
rest = {(sc, r["ticker"]): r["overlap_with_rest_of_basket"] for sc, v in OV["smallcases"].items() for r in v["rest"]}
df["overlap_max_vs_proposed"] = df.apply(max_pair_vs_proposed, axis=1)
df["overlap_with_rest_of_basket_pct"] = [rest.get((s, t)) for s, t in zip(df.smallcase, df.ticker)]

# ---------------- summary per smallcase
summ = []
for sc in SUBTHEMES:
    s = df[df.smallcase == sc]
    cur, prop = s[s.current], s[s.in_proposed]
    summ.append({
        "smallcase": sc,
        "etfs_now": len(cur), "etfs_proposed": len(prop),
        "add": ", ".join(s[s.action == "ADD"].ticker),
        "replace_remove": ", ".join(f"{t} -> {rb}" if rb else t for t, rb in s[s.action.isin(["REPLACE", "REMOVE"])][["ticker", "replaced_by"]].values),
        "kept_as_exception": ", ".join(s[s.action == "KEEP-EXCEPTION"].ticker),
        "proposed_below_100m": int((~prop.aum_ge_100m).sum()),
        "proposed_failing_1cr": ", ".join(prop[~prop.passes_1cr].ticker),
        "proposed_failing_1m": ", ".join(prop[~prop.passes_1m].ticker),
        "proposed_passing_1m": ", ".join(prop[prop.passes_1m].ticker),
        "current_wt_failing_1m_pct": round(cur[~cur.passes_1m].live_weight_pct.sum(), 2),
        "proposed_failing_frac": ", ".join(prop[~prop.frac_eligible_25nov].ticker),
        "proposed_passing_frac": ", ".join(prop[prop.frac_eligible_25nov].ticker),
        "current_wt_failing_frac_pct": round(cur[~cur.frac_eligible_25nov].live_weight_pct.sum(), 2),
        "current_wt_below_100m_pct": round(cur[~cur.aum_ge_100m].live_weight_pct.sum(), 2),
    })
summ = pd.DataFrame(summ)

funnel = pd.read_csv(OUTDIR / "data" / "funnel.csv")
hits = pd.read_csv(OUTDIR / "data" / "keyword_hits.csv")
blocked = pd.DataFrame(BLOCKED, columns=["ticker", "name", "would_fit", "note"])
for c in ["aum_usd_m", "1 Cr PASSES ALL 3", "30D median traded value"]:
    blocked[c] = blocked.ticker.map(uni[c])
sub_rows = [{"smallcase": sc, "subtheme": st, "status": stt,
             "proposed_etfs": ", ".join(df[(df.smallcase == sc) & (df.subtheme == st) & df.in_proposed].ticker)}
            for sc, lst in SUBTHEMES.items() for st, stt in lst]
subdf = pd.DataFrame(sub_rows)

rules = pd.DataFrame([
    ("Universe", "US_ETF_Universe_2026-11-27.xlsx, sheet 'ETF Universe' (6,244 ETFs)"),
    ("Hard filter", "Tradable on Tickertape AND fractionable"),
    ("Hard filter", "Excludes leveraged / inverse, defined-outcome / buffer, option-income wrappers"),
    ("Hard filter (proposed ETFs)", "AUM >= $100M unless absolutely necessary. In this file the delisting-risk flag = AUM < $100M exactly."),
    ("Exception test", "Allowed only if (a) no >= $100M fund covers the sub-theme AND (b) the sub-theme is named in the client description."),
    ("Report only", "1 Cr liquidity test (66 trading days: >=90% days liquid, 1 Cr < 20% of ADV, worst-day impact < 50%)"),
    ("$1M turnover check (reported)", "Team rule from wm_utils rebal_day_utils/checks/liquidity/turnover_liquidity + CollateAll, "
                                      "trade size $1M: " + "; ".join(f"{a} {b}: {c}" for a, b, c in LIQ1M_RULES)),
    ("$1M check data", "us_liquidity_check (TR.TURNOVER) unreachable 30-Nov-2026 (RDS timeout). Proxy: Yahoo Finance daily "
                       "volume x (high+low+close)/3, last 66 sessions ending 25-Nov-2026. Results unchanged with a "
                       "90-calendar-day window."),
    ("Fractional rule (official)", "wm-research/common/etf/fractional_eligibility.py (Oct-2026): last price > $10, latest volume "
                                   "> 25,000, 30d avg volume > 25,000, AUM > $50M. Inputs via common/etf/metrics.py (TT Global "
                                   "Markets viewtrade_universe + universe on Redash DS 45), run 30-Nov-2026; latest volume = "
                                   "25-Nov-2026 session (Yahoo Finance)."),
    ("Max order passing all 3", "min(20% of mean turnover, 50% of worst-day turnover, 25% of the turnover exceeded on 90% of days)"),
    ("Size", "Min 1, max 15 ETFs per smallcase"),
    ("Out of scope this round", "Weights (equal-risk-contribution)"),
    ("Overlap measure", "Sum over common securities of min(weight A, weight B), % of net assets. Cash/currency lines excluded."),
    ("Overlap bands", "; ".join(f"{a} {b}: {c}" for a, b, c in OVERLAP_RULES)),
    ("Overlap holdings (Nov)", "Issuer full books 27/30-Nov-2026: Global X (LIT HYDR KROP BUG URA), First Trust (QCLN FAN CIBR GRID), "
                               "Defiance (QTUM). Top-25 positions from stockanalysis.com 30-Nov-2026 for the rest -> overlap is a floor. "
                               "PostgreSQL us_etf_constituents unreachable (timeout); iShares/Invesco/VanEck/Sprott/WisdomTree files bot-blocked."),
    ("Overlap holdings (Jul)", "Full-book cross-check: wm-research Baskets/US_etfs_overlap_matrix_13072026_master.xlsx"),
    ("Look-through", "Current portfolio at live weights; proposed at equal weight (illustration only, not a weight proposal)"),
    ("Live weights", "Smallcase website, checked 30-Nov-2026"),
    ("Holdings evidence", "wm-research/US_ETF/Baskets (Jul-2026 research), working file US Thematic ETF.xlsx, wm-research combined_constituents_latest.csv (27-Sep), web research 30-Nov-2026 for FIW, CGW, VOLT, ZAP, POWR, AIPO, REMX, SHLD, WCBR"),
    ("Closure check", "Web search 30-Nov-2026: no liquidation/merger announced for HYDR, EVX, KROP, SMRF, FAN, URNJ"),
    ("Correlation evidence", "wm-research/US_ETF/analysis/output/correlation_findings.md (Jul-2026)"),
], columns=["item", "detail"])

# ---------------- Excel
xl = OUTDIR / "US_ETF_rebalance_review_2026Q4.xlsx"
reg_cols = ["smallcase", "subtheme", "ticker", "name", "current", "live_weight_pct", "action", "replaced_by", "in_proposed",
            "aum_usd_m", "aum_ge_100m", "delisting_risk_flag", "passes_1cr", "median_traded_value_30d_usd_m",
            "pct_days_1cr_liquid", "worst_day_impact_pct", "passes_1m", "fails_1m_rules", "mean_turnover_66d_usd_m",
            "pct_days_1m_liquid", "one_mil_pct_of_mean_adv", "one_mil_worst_day_impact_pct",
            "max_order_passing_all_3_usd_m", "liq_1m_note", "expense_ratio_pct", "fractionable",
            "frac_eligible_25nov", "frac_fail_25nov", "frac_last_price",
            "frac_volume_25nov", "frac_avg_volume_30d", "frac_aum_m_tt", "flags",
            "overlap_max_vs_proposed", "overlap_with_rest_of_basket_pct",
            "rationale", "top_holdings_nov", "holdings_note", "evidence_source", "other_windmill_smallcases"]
prop_cols = ["smallcase", "subtheme", "ticker", "name", "action", "live_weight_pct", "aum_usd_m", "passes_1cr",
             "passes_1m", "fails_1m_rules", "max_order_passing_all_3_usd_m",
             "median_traded_value_30d_usd_m", "expense_ratio_pct", "flags", "overlap_max_vs_proposed",
             "overlap_with_rest_of_basket_pct", "holdings_note"]
verdict = pd.DataFrame([(sc, i, t) for sc, lst in OVERLAP_VERDICT.items() for i, t in enumerate(lst, 1)],
                       columns=["smallcase", "#", "detail"])
health_cols = ["smallcase", "current_subtheme", "ticker", "name", "live_weight_pct", "aum_usd_m", "delisting_risk_flag",
               "passes_1cr", "median_traded_value_30d_usd_m", "pct_days_1cr_liquid", "worst_day_impact_pct",
               "passes_1m", "fails_1m_rules", "max_order_passing_all_3_usd_m",
               "expense_ratio_pct", "action", "rationale"]
# one row per ETF discussed (register + blocked list), all $1M metrics
act = df.drop_duplicates("ticker").set_index("ticker")
liq1m = L1.reset_index()
liq1m.insert(1, "in_proposed_list_of", liq1m.ticker.map(
    df[df.in_proposed].groupby("ticker").smallcase.agg(", ".join)).fillna(""))
liq1m.insert(2, "action", liq1m.ticker.map(act.action).fillna("BLOCKED (not fractionable)"))
liq1m.insert(3, "smallcase", liq1m.ticker.map(act.smallcase).fillna(""))
liq1m["passes_1cr_universe"] = liq1m.ticker.map(uni["1 Cr PASSES ALL 3"]).astype(bool)
liq1m["note"] = liq1m.ticker.map(LIQ1M_NOTE).fillna("")
liq1m = liq1m.sort_values(["passes_1m", "mean_turnover_usd_m"])
frx = FR.drop(columns=["latest_volume", "eligible_official", "fail_reasons_official"]).reset_index()
frx.insert(1, "action", frx.ticker.map(act.action).fillna("BLOCKED (not fractionable)"))
frx.insert(2, "smallcase", frx.ticker.map(act.smallcase).fillna(""))
frx.insert(3, "in_proposed_list_of", frx.ticker.map(df[df.in_proposed].groupby("ticker").smallcase.agg(", ".join)).fillna(""))
frx = frx.sort_values(["eligible_on_25nov", "avg_volume_30d"])
with pd.ExcelWriter(xl, engine="openpyxl") as w:
    summ.to_excel(w, sheet_name="Summary", index=False)
    df[df.in_proposed].sort_values(["smallcase", "subtheme"])[prop_cols].to_excel(w, sheet_name="Proposed portfolios", index=False)
    df[df.current][health_cols].to_excel(w, sheet_name="Current ETF health check", index=False)
    frx.to_excel(w, sheet_name="Fractional eligibility", index=False)
    liq1m.to_excel(w, sheet_name="$1M turnover check", index=False)
    pd.read_csv(OUTDIR / "data" / "turnover_daily_66d.csv").to_excel(w, sheet_name="Daily turnover 66D ($)", index=False)
    df[reg_cols].to_excel(w, sheet_name="Decision register", index=False)
    verdict.to_excel(w, sheet_name="Overlap verdict", index=False)
    ov_pairs[["smallcase", "a", "status_a", "b", "status_b", "overlap_nov", "ceiling_nov", "basis_nov", "overlap_jul_full",
              "band", "common_names", "top_shared"]].to_excel(w, sheet_name="Overlap pairs", index=False)
    ov_scen.to_excel(w, sheet_name="Overlap scenarios", index=False)
    ov_lt.to_excel(w, sheet_name="Look-through top names", index=False)
    ov_cross.to_excel(w, sheet_name="Overlap cross-smallcase", index=False)
    ov_cov.to_excel(w, sheet_name="Holdings coverage", index=False)
    holdings.to_excel(w, sheet_name="Holdings (raw)", index=False)
    subdf.to_excel(w, sheet_name="Sub-theme map", index=False)
    funnel.to_excel(w, sheet_name="Eligibility funnel", index=False)
    hits.to_excel(w, sheet_name="Keyword hits (all)", index=False)
    blocked.to_excel(w, sheet_name="Blocked - not fractionable", index=False)
    rules.to_excel(w, sheet_name="Rules & sources", index=False)

wb = load_workbook(xl)
HEAD = PatternFill("solid", fgColor="1F4E46")
FILL = {"ADD": "D9F2E6", "KEEP": "FFFFFF", "KEEP-EXCEPTION": "FFF2CC", "REPLACE": "F8D7DA", "REMOVE": "F8D7DA",
        "OPTIONAL": "E8EEF7", "NOT RECOMMENDED": "F2F2F2", "DECLINED": "F2F2F2"}
for ws in wb.worksheets:
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = HEAD
        c.alignment = Alignment(wrap_text=True, vertical="center")
    ws.freeze_panes = "A2"
    hdr = [c.value for c in ws[1]]
    for i, h in enumerate(hdr, 1):
        wide = h in ("rationale", "holdings_note", "evidence_source", "detail", "Objective", "flags", "replace_remove",
                     "top_shared", "top_shared_names", "etfs", "url", "liq_1m_note", "note")
        ws.column_dimensions[get_column_letter(i)].width = 70 if wide else max(10, min(34, len(str(h)) + 4))
    if "action" in hdr:
        ai = hdr.index("action") + 1
        for row in ws.iter_rows(min_row=2):
            col = FILL.get(row[ai - 1].value)
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
                if col: c.fill = PatternFill("solid", fgColor=col)
wb.save(xl)

# ---------------- JSON for the report page
def rec(x):
    return {k: (None if (isinstance(v, float) and pd.isna(v)) else (bool(v) if isinstance(v, (bool,)) else v))
            for k, v in x.items()}
out = {
    "summary": [rec(x) for x in summ.to_dict("records")],
    "register": [rec(x) for x in df[reg_cols + ["current_subtheme"]].to_dict("records")],
    "subthemes": sub_rows,
    "funnel": funnel.to_dict("records"),
    "blocked": [rec(x) for x in blocked.to_dict("records")],
    "frac": {"rows": [rec(x) for x in frx.to_dict("records")]},
    "liq1m": {"rules": LIQ1M_RULES, "rows": [rec(x) for x in liq1m.to_dict("records")],
              "window": [str(pd.read_csv(OUTDIR / "data" / "turnover_daily_66d.csv").date.iloc[i])[:10] for i in (0, -1)]},
    "overlap": {
        "rules": OVERLAP_RULES, "verdict": OVERLAP_VERDICT,
        "pairs": [rec(x) for x in ov_pairs.to_dict("records")],
        "scenarios": [rec(x) for x in ov_scen.to_dict("records")],
        "cross": [rec(x) for x in ov_cross.to_dict("records")],
        "coverage": [rec(x) for x in ov_cov.to_dict("records")],
        "smallcases": {sc: {k: v[k] for k in ("members", "rest", "lt_current", "lt_proposed", "proposed", "current")}
                       for sc, v in OV["smallcases"].items()},
    },
}
(OUTDIR / "data" / "report_data.json").write_text(json.dumps(out, default=str, indent=1), encoding="utf-8")
print(summ.to_string(index=False))
print("wrote", xl)
