"""Pull the latest AI QS panel scores from S3 for every holding of a tracker smallcase.

Source: s3://wm-sagemaker-data/aiQSPanel_output/{TICKER}/combined/score_<as_of>.json
(written by the QS panel; newer than the cockpit views company_qs_latest, which can lag).
WB is not used this cycle (data missing upstream, manager's call 2026-12-02).

Usage:  python fetch_qs_s3.py [--scid SCTR_0010] [--tickers A,B] [--profile 682914319924_WmReadOnlyPermissionSet]
        [--results-period Q2FY27] [--out ../data]
Writes: data/qs_s3/<TICKER>_score_<as_of>.json (latest and previous) and data/qs_<scid>_<today>.csv
Needs an AWS SSO session for the profile (aws sso login --profile <profile>) and, for --scid,
the cockpit Postgres (via freshness_check.connect).
"""
import argparse
import csv
import datetime as dt
import json
from pathlib import Path

import boto3

BUCKET = "wm-sagemaker-data"
PREFIX = "aiQSPanel_output/{t}/combined/"
DIMS = ["mgs", "rss", "bos", "brs", "nps", "nns"]


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def holdings(scid):
    from freshness_check import connect  # same folder
    cur = connect().cursor()
    cur.execute("select constituent_ticker from smallcase_meta where scid=%s order by weight desc", (scid,))
    return [r[0] for r in cur.fetchall()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scid", default="SCTR_0010")
    ap.add_argument("--tickers", help="comma list; overrides --scid (use for new candidates)")
    ap.add_argument("--profile", default="682914319924_WmReadOnlyPermissionSet")
    ap.add_argument("--results-period", default="Q2FY27")
    ap.add_argument("--out", default=str(Path(__file__).resolve().parent.parent / "data"))
    a = ap.parse_args()

    tickers = a.tickers.split(",") if a.tickers else holdings(a.scid)
    s3 = boto3.Session(profile_name=a.profile).client("s3")
    out = Path(a.out); raw = out / "qs_s3"; raw.mkdir(parents=True, exist_ok=True)

    rows = []
    for t in tickers:
        resp = s3.list_objects_v2(Bucket=BUCKET, Prefix=PREFIX.format(t=t))
        keys = sorted(o["Key"] for o in resp.get("Contents", []) if o["Key"].endswith(".json"))
        if not keys:
            rows.append({"ticker": t, "flag": "MISSING in S3"}); continue
        docs = []
        for k in keys[-2:]:  # previous + latest
            body = s3.get_object(Bucket=BUCKET, Key=k)["Body"].read()
            (raw / f"{t}_{Path(k).name}").write_bytes(body)
            docs.append(json.loads(body.decode("utf-8")))
        cur, prev = docs[-1], (docs[0] if len(docs) == 2 else None)
        src = cur.get("sources", {})
        cc, br, nw = src.get("concall", {}), src.get("broker", {}), src.get("news", {})
        flags = []
        if cur.get("target_period") != a.results_period:
            flags.append(f"target_period {cur.get('target_period')} != {a.results_period}")
        for name, s in (("concall", cc), ("broker", br)):
            if not s.get("found"):
                flags.append(f"no {name}")
            elif s.get("period") != a.results_period:
                flags.append(f"{name} period {s.get('period')}")
        if cur.get("na_dimensions"):
            flags.append("NA dims " + "/".join(cur["na_dimensions"]))
        if cur.get("caps_applied"):
            flags.append("caps " + "/".join(map(str, cur["caps_applied"])))
        row = {
            "ticker": t, "as_of": cur.get("as_of"), "target_period": cur.get("target_period"),
            "qs": cur.get("qs"), "qs_weighted": cur.get("qs_weighted"),
            **{d: cur.get(d) for d in DIMS},
            "worst_dim": (cur.get("worst_dimension") or {}).get("code"),
            "prev_as_of": prev.get("as_of") if prev else None,
            "prev_qs": prev.get("qs") if prev else None,
            "qs_change": round(num(cur.get("qs")) - num(prev.get("qs")), 2)
                         if prev and num(cur.get("qs")) is not None and num(prev.get("qs")) is not None else None,
            "concall_period": cc.get("period"), "concall_date": (cc.get("anchor_date") or "")[:10],
            "broker_period": br.get("period"), "broker_date": (br.get("anchor_date") or "")[:10],
            "broker_reports": (br.get("source") or {}).get("report_count"),
            "news_date": (nw.get("anchor_date") or "")[:10],
            "max_age_days": (cur.get("vintage") or {}).get("max_age_days"),
            "flag": "; ".join(flags) or "ok",
        }
        rows.append(row)

    cols = ["ticker", "as_of", "target_period", "qs", "prev_as_of", "prev_qs", "qs_change", *DIMS, "worst_dim",
            "concall_period", "concall_date", "broker_period", "broker_date", "broker_reports", "news_date",
            "max_age_days", "qs_weighted", "flag"]
    print(" | ".join(cols))
    for r in rows:
        print(" | ".join(str(r.get(c, "")) for c in cols))
    f = out / f"qs_{a.scid if not a.tickers else 'custom'}_{dt.date.today()}.csv"
    with f.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    print(f"\nwritten: {f}")


if __name__ == "__main__":
    main()
