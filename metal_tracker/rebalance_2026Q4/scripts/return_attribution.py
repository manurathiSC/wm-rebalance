"""Return attribution for SCTR_0008 since the last rebalance: basket vs Nifty Metal; per-stock return,
contribution (start weight x return), and split into sector (Nifty Metal) + sub-industry peer + stock residual.
Reads frozen Redash CSVs from data/ and prices from the cockpit DB (read-only)."""
import csv, datetime as dt, sys
from pathlib import Path
import psycopg2
sys.path.insert(0, str(Path(__file__).parent)); from freshness_check import connect
START, END = "2026-09-16", "2026-12-03"
D = Path(__file__).resolve().parent.parent / "data"
reb = [r for r in csv.DictReader(open(D/"redash1235_rebalances_SCTR_0008_2026-12-07.csv", encoding="utf-8")) if r["date"] == START]
idx = {r["_id.date"].replace("/", "-"): float(r["index"]) for r in csv.DictReader(open(D/"redash2396_index_SCTR_0008_2026-12-07.csv", encoding="utf-8"))}
cur = connect().cursor()
def px(t, d):
    cur.execute("select close from merged_historical_data_with_rics where ticker=%s and date<=%s order by date desc limit 1", (t, d)); r = cur.fetchone(); return float(r[0]) if r else None
cur.execute("select close from index_price_data where ticker='NIFTY METAL' and date<=%s order by date desc limit 1", (START,)); n0 = float(cur.fetchone()[0])
cur.execute("select close from index_price_data where ticker='NIFTY METAL' and date<=%s order by date desc limit 1", (END,)); n1 = float(cur.fetchone()[0])
bask = idx[END] / idx[START] - 1; nm = n1 / n0 - 1
groups = {"Integrated/flat steel": ["JSWSTEEL","TATASTEEL","JINDALSTEL","SAIL","SHYAMMETL","LLOYDSME","GPIL"],
          "Stainless": ["JSL"], "Pipes & tubes": ["APLAPOLLO","WELCORP","JINDALSAW","RATNAMANI","MAHSEAMLES","VENUSPIPES"],
          "Aluminium": ["HINDALCO","NATIONALUM","VAML"], "Mining": ["NMDC","MOIL","KIOCL","HINDCOPPER","HINDZINC","VEDL"]}
g_of = {t: g for g, ts in groups.items() for t in ts}
ret = {}
for t in {t for ts in groups.values() for t in ts} | {r["ticker"] for r in reb}:
    a, b = px(t, START), px(t, END); ret[t] = (b / a - 1) if a and b else None
missing = [t for t, v in ret.items() if v is None]
rows = []
for r in reb:
    t = r["ticker"]; w = float(r["weight"]); g = g_of.get(t)
    peers = [ret[p] for p in groups.get(g, []) if p != t and ret.get(p) is not None]
    peer = sum(peers) / len(peers) if peers else None
    rows.append(dict(ticker=t, name=r["name"][:30], weight_start=round(w*100, 2), group=g, ret_pct=round(ret[t]*100, 1),
        contribution_pp=round(w*ret[t]*100, 2), vs_nifty_metal_pp=round((ret[t]-nm)*100, 1),
        peer_ret_pct=round(peer*100, 1) if peer is not None else "", sector_pp=round(nm*100, 1),
        subindustry_pp=round((peer-nm)*100, 1) if peer is not None else "", stock_specific_pp=round((ret[t]-peer)*100, 1) if peer is not None else ""))
rows.sort(key=lambda x: -x["contribution_pp"])
f = D / f"return_attribution_SCTR_0008_{START}_to_{END}.csv"
w = csv.DictWriter(open(f, "w", newline="", encoding="utf-8"), fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(f"basket (index {idx[START]:.2f} -> {idx[END]:.2f}): {bask*100:.2f}%   Nifty Metal ({n0:.0f} -> {n1:.0f}): {nm*100:.2f}%   excess {(bask-nm)*100:.2f} pp")
print("sum of contributions (start weight x return):", round(sum(r["contribution_pp"] for r in rows), 2), "pp ; missing prices:", missing)
for r in rows: print(" | ".join(str(r[k]) for k in r))
print("group avg:", {g: round(sum(ret[p] for p in ts if ret.get(p) is not None)/len([p for p in ts if ret.get(p) is not None])*100, 1) for g, ts in groups.items()})
