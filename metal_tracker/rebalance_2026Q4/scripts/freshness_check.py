"""Freshness audit for a tracker smallcase: how old is every data section, per holding?

Reads the cockpit Postgres (read-only). Credentials: PG_PRICE_* in wm-aiReports/.env (never printed).
Usage:  python freshness_check.py [--scid SCTR_0010] [--results-cutoff 2026-10-15] [--out ../data]
A section is STALE when its date is before --results-cutoff (the date by which the results quarter
behind this rebalance was out; Q2 FY27 -> mid-Oct 2026).
"""
import argparse
import csv
import datetime as dt
from pathlib import Path

import psycopg2

ENV = Path(r"C:\Users\manur\Repos\wm-aiReports\.env")


def connect():
    env = {}
    for line in ENV.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("PG_PRICE_") and "=" in line:
            k, v = line.split("=", 1)
            env[k] = v.strip().strip('"').strip("'")
    conn = psycopg2.connect(
        host=env["PG_PRICE_HOST"], port=env["PG_PRICE_PORT"], dbname=env["PG_PRICE_DBNAME"],
        user=env["PG_PRICE_USER"], password=env["PG_PRICE_PASSWORD"],
        connect_timeout=15, options="-c statement_timeout=60000",
    )
    conn.set_session(readonly=True)
    return conn


def q(cur, sql, args=()):
    cur.execute(sql, args)
    return cur.fetchall()


def d(x):
    if x is None:
        return None
    return x.date() if isinstance(x, dt.datetime) else x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scid", default="SCTR_0008")
    ap.add_argument("--extra", default="", help="comma list of candidate tickers audited the same way as holdings")
    ap.add_argument("--results-cutoff", default="2026-10-15")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parent.parent / "data"))
    a = ap.parse_args()
    cutoff = dt.date.fromisoformat(a.results_cutoff)
    cur = connect().cursor()

    hold = q(cur, "select constituent_ticker, sid, weight, segment, last_rebalanced from smallcase_meta "
                  "where scid=%s order by weight desc", (a.scid,))
    held_set = {h[0] for h in hold}
    extra = [t for t in a.extra.split(",") if t and t not in held_set]
    hold = list(hold) + [(t, None, 0, "candidate", None) for t in extra]
    tickers = [h[0] for h in hold]
    sids = [h[1] for h in hold if h[1]]

    # ---- smallcase-level sections ----
    sc = {}
    sc["performance series (smallcase_series)"] = q(cur, "select max(daily_date) from smallcase_series where scid=%s", (a.scid,))[0][0]
    sc["drifted weights (sc_holdings_drifted_weight)"] = q(cur, "select max(as_on_date), max(close_current_date) from sc_holdings_drifted_weight where scid=%s", (a.scid,))[0]
    sc["comments (company_comment)"] = q(cur, "select max(created_at), count(*) from company_comment where scid=%s", (a.scid,))[0]
    db_dates = q(cur, "select distinct rebal_date from rebal_data_bank where rebal_date >= %s order by 1 desc", (cutoff - dt.timedelta(days=120),))
    latest_db = db_dates[0][0] if db_dates else None
    sc["fundamentals (rebal_data_bank) dates"] = [str(r[0]) for r in db_dates]
    nl = q(cur, "select distinct rebal_date from negative_list_raw_data where rebal_date >= %s order by 1 desc", (cutoff - dt.timedelta(days=120),))
    sc["negative list dates"] = [str(r[0]) for r in nl]

    # ---- per-holding sections ----
    in_db = {r[0] for r in q(cur, "select ticker from rebal_data_bank where rebal_date=%s and ticker = any(%s)", (latest_db, tickers))} if latest_db else set()
    qs = {r[0]: r[1:] for r in q(cur, "select ticker, as_of, qs from company_qs_latest where ticker = any(%s) or sid = any(%s)", (tickers, sids))}
    wb = {r[0]: r[1:] for r in q(cur, "select ticker, as_of, wb_anchor from company_wb_latest where ticker = any(%s)", (tickers,))}
    cc = {}
    for t, fy, fq, per, bt in q(cur, "select ticker, fy_year, fy_quarter, fy_period, broadcast_time from concall_data where ticker = any(%s)", (tickers,)):
        if t not in cc or (fy or 0, fq or 0) > cc[t][0]:
            cc[t] = ((fy or 0, fq or 0), per, d(bt))
    br = {r[0]: r[1:] for r in q(cur, """select ticker, max(recommendation_date), count(*),
            sum(case when period ilike 'Q2FY27' or period ilike 'Q2 FY27' then 1 else 0 end)
            from broker_report_documents where processing_status='completed' and ticker = any(%s) group by ticker""", (tickers,))}
    nw = {r[0]: r[1:] for r in q(cur, "select ticker, max(date), count(*) from news_themes where ticker = any(%s) and date >= %s group by ticker",
                                 (tickers, cutoff - dt.timedelta(days=90)))}

    def flag(x):
        x = d(x)
        return "MISSING" if x is None else ("ok" if x >= cutoff else "STALE")

    rows = []
    for t, sid, w, seg, _ in hold:
        qd = d(qs.get(t, (None,))[0]); wd = d(wb.get(t, (None,))[0])
        c = cc.get(t); b = br.get(t); n = nw.get(t)
        rows.append({
            "ticker": t, "role": "held" if t in held_set else "candidate", "weight": round(float(w), 4), "segment": seg,
            "fundamentals_in_latest_databank": "yes" if t in in_db else "NO",
            "qs_as_of": qd, "qs": qs.get(t, (None, None))[1], "qs_flag": flag(qd),
            "wb_as_of": wd, "wb_flag": flag(wd),
            "concall_latest": c[1] if c else None, "concall_date": c[2] if c else None,
            "concall_flag": flag(c[2] if c else None),
            "broker_latest_date": d(b[0]) if b else None, "broker_reports": b[1] if b else 0,
            "broker_q2fy27_reports": b[2] if b else 0, "broker_flag": flag(b[0] if b else None),
            "news_latest": d(n[0]) if n else None, "news_90d": n[1] if n else 0,
        })

    print(f"\n== {a.scid}: smallcase-level sections (results cut-off {cutoff}) ==")
    for k, v in sc.items():
        print(f"  {k}: {v}")
    print(f"  latest rebal_data_bank date used: {latest_db}\n")
    cols = ["ticker", "role", "fundamentals_in_latest_databank", "qs_as_of", "qs_flag", "wb_as_of", "wb_flag",
            "concall_latest", "concall_date", "concall_flag", "broker_latest_date", "broker_q2fy27_reports",
            "broker_reports", "broker_flag", "news_latest", "news_90d"]
    print(" | ".join(cols))
    for r in rows:
        print(" | ".join(str(r[c]) for c in cols))

    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    f = out / f"freshness_{a.scid}_{dt.date.today()}.csv"
    with f.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print(f"\nwritten: {f}")


if __name__ == "__main__":
    main()
