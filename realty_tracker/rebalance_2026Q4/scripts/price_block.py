"""Price block for the holdings review: return since last rebalance vs Nifty Realty, contribution, drawdown.

Input: data/prices_key_points.csv (rebalance close, end closes, peak/trough since rebalance; Tickertape, cross-checked
against the cockpit DB) and rebalance weights from smallcase_meta.
Usage: python price_block.py [--end-col close_2026-12-01] [--scid SCTR_0010]
Contribution = weight at rebalance x return (informational only; we never suggest weights).
"""
import argparse
import csv
from pathlib import Path

from freshness_check import connect

DATA = Path(__file__).resolve().parent.parent / "data"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--end-col", default="close_2026-12-01")
    ap.add_argument("--alt-end-col", default="close_2026-11-30")
    ap.add_argument("--scid", default="SCTR_0010")
    ap.add_argument("--bench", default="NIFTYREALTY")
    a = ap.parse_args()
    rows = {r["ticker"]: r for r in csv.DictReader((DATA / "prices_key_points.csv").open(encoding="utf-8"))}
    reb = next(k for k in rows[a.bench] if k.startswith("rebal_close"))
    cur = connect().cursor()
    cur.execute("select constituent_ticker, weight from smallcase_meta where scid=%s", (a.scid,))
    w = {t: float(x) for t, x in cur.fetchall()}

    def ret(r, col):
        return float(r[col]) / float(r[reb]) - 1

    b, b_alt = ret(rows[a.bench], a.end_col), ret(rows[a.bench], a.alt_end_col)
    out = []
    for t, r in rows.items():
        if t == a.bench:
            continue
        rr, ra = ret(r, a.end_col), ret(r, a.alt_end_col)
        out.append({"ticker": t, "weight_at_rebal": w.get(t), "return": round(100 * rr, 2),
                    "return_alt_end": round(100 * ra, 2), "vs_bench_pp": round(100 * (rr - b), 2),
                    "contribution_pp": round(100 * rr * w.get(t, 0), 2),
                    "max_drawdown_since_rebal": round(100 * (float(r["trough_close"]) / float(r["peak_close"]) - 1), 2),
                    "dd_window": f"{r['peak_date']}->{r['trough_date']}"})
    out.sort(key=lambda x: -x["return"])
    eq = sum(x["return"] for x in out) / len(out)
    print(f"benchmark {a.bench}: {100*b:.2f}% to {a.end_col} ({100*b_alt:.2f}% to {a.alt_end_col}); "
          f"bench drawdown {100*(float(rows[a.bench]['trough_close'])/float(rows[a.bench]['peak_close'])-1):.2f}%")
    print(f"equal-weight avg of these holdings: {eq:.2f}%; weighted contribution total: {sum(x['contribution_pp'] for x in out):.2f}pp "
          f"on {100*sum(x['weight_at_rebal'] or 0 for x in out):.1f}% weight")
    for x in out:
        print(x)
    f = DATA / f"price_block_{a.end_col.replace('close_', '')}.csv"
    with f.open("w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(out[0])); wr.writeheader(); wr.writerows(out)
    print("written:", f)


if __name__ == "__main__":
    main()
