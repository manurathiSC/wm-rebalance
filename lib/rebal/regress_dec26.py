"""Regression check: does the engine reproduce what Metal and Realty froze by hand for Dec-26?

Run: python -I rebal.py regress --cycle 2026Q4   (after init + pull)
Checks
  1 workbook  model_values.csv vs metal_tracker/.../model_values_mf_2_5_non_model_pulled-2026-12-07.csv (every shared column, every row)
  2 roe       derived roe_<Y> vs the workbook's roe_<Y+1> (the workbook is lagged one year)
  3 hard      stock_master dedicated_review vs metal_eligibility_2026-12-07.csv pass_mf2_5
  4 ppt       PPT_*.json byte-equal with metal/realty data/ppt (same S3 object)
  5 qs        QS combined score files byte-equal with realty data/qs_s3 (same as_of)
  6 concall   DB concall coverage for Q2FY27 vs what the Dec-26 text dumps found
Writes cycles/<c>/stage0/regress_dec26.md.
"""
import csv
import hashlib
import json
from pathlib import Path

from . import config

M = config.ROOT / "metal_tracker" / "rebalance_2026Q4" / "data"
R = config.ROOT / "realty_tracker" / "rebalance_2026Q4" / "data"
csv.field_size_limit(10 ** 9)


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _same(a, b):
    if a == b:
        return True
    fa, fb = _num(a), _num(b)
    if fa is not None and fb is not None:
        return abs(fa - fb) <= 1e-9 * max(1.0, abs(fa), abs(fb))
    na = {"", "None", "nan", "NaN"}
    if a in na and b in na:
        return True
    return str(a)[:10] == str(b)[:10] and len(str(a)) >= 10 and str(a)[:4].isdigit()   # dates: time part differs


def check_workbook(c):
    ours = list(csv.DictReader(open(config.cycle_dir(c) / "data/workbook/model_values.csv", encoding="utf-8")))
    ours = {r["ric"]: r for r in ours if r["row_type"] == "data"}
    frozen = list(csv.DictReader(open(M / "model_values_mf_2_5_non_model_pulled-2026-12-07.csv", encoding="utf-8")))
    cols = [k for k in frozen[0] if k in next(iter(ours.values()))]
    bad, cells, missing = {}, 0, 0
    for r in frozen:
        o = ours.get(r["ric"])
        if o is None:
            missing += 1; continue
        for k in cols:
            cells += 1
            if not _same(r[k], o[k]):
                bad.setdefault(k, []).append((r["ric"], r[k], o[k]))
    ok = not bad and not missing
    lines = [f"rows frozen {len(frozen)}, ours {len(ours)}, frozen rows not found {missing}; columns compared {len(cols)} of "
             f"{len(frozen[0])}; cells {cells:,}; mismatching columns {len(bad)}"]
    for k, v in list(bad.items())[:8]:
        lines.append(f"  {k}: {len(v)} rows, e.g. {v[0]}")
    return ok, lines


def check_roe(c):
    rows = list(csv.DictReader(open(config.cycle_dir(c) / "data/workbook/stock_master.csv", encoding="utf-8")))
    dd = {r["Ticker Symbol"]: r for r in csv.DictReader(open(config.cycle_dir(c) / "data/workbook/data_dump_model.csv", encoding="utf-8"))}
    lines, ok = [], True
    for y in (2022, 2023, 2024, 2025):
        n = hit = 0
        for r in rows:
            a, b = _num(r.get(f"roe_{y}_derived")), _num(dd[r["ticker"]].get(f"roe_{y + 1}"))
            if a is None or b is None:
                continue
            n += 1; hit += abs(a - b) < 0.05
        lines.append(f"derived roe_{y} == workbook roe_{y + 1}: {hit}/{n}")
        ok &= n > 0 and hit / n > 0.9
    return ok, lines


def check_hard(c):
    ours = {r["ticker"]: r for r in csv.DictReader(open(config.cycle_dir(c) / "data/workbook/stock_master.csv", encoding="utf-8"))}
    frozen = list(csv.DictReader(open(M / "metal_eligibility_2026-12-07.csv", encoding="utf-8")))
    n = agree = 0; diffs = []
    for r in frozen:
        o = ours.get(r["ticker"])
        if not o or r["pass_mf2_5"] == "":
            continue
        n += 1
        mine = "0" if o["dedicated_review"] else "1"
        if mine == str(int(float(r["pass_mf2_5"]))):
            agree += 1
        else:
            diffs.append((r["ticker"], r["pass_mf2_5"], o["review_trigger"]))
    return agree == n and n > 0, [f"metal eligibility pass_mf2_5 vs our trigger: {agree}/{n} agree", *map(str, diffs[:8])]


def _md5(p):
    return hashlib.md5(p.read_bytes()).hexdigest()


def check_bytes(c, pattern, frozen_dirs, ours_glob):
    stocks = config.cycle_dir(c) / "stocks"
    ours = {}
    for p in stocks.glob(ours_glob):
        ours.setdefault(p.name, p)
    n = same = 0; diffs = []
    for d in frozen_dirs:
        for f in d.glob(pattern):
            name = f.name.split("_", 1)[1] if pattern.startswith("*_score") else f.name
            o = ours.get(name if not pattern.startswith("*_score") else None)
            if pattern.startswith("*_score"):
                t = f.name.split("_score_")[0]
                cand = stocks / t / "qs" / "combined" / f"score_{f.name.split('_score_')[1]}"
                o = cand if cand.exists() else None
            if o is None:
                continue
            n += 1
            if _md5(o) == _md5(f):
                same += 1
            else:
                diffs.append(f.name)
    return (n > 0 and same == n), [f"files compared {n}, byte-equal {same}", *diffs[:8]]


def check_concall(c):
    lines = []
    for d, label in ((M / "text", "metal"), (R / "text", "realty")):
        for f in sorted(d.glob("*.md")):
            t = f.stem
            man = config.cycle_dir(c) / "stocks" / t / "manifest.json"
            if not man.exists():
                continue
            frozen_has = "## CONCALL source=" in f.read_text(encoding="utf-8", errors="ignore")
            m = json.loads(man.read_text(encoding="utf-8"))
            s = m["sections"]
            ours_has = bool(s.get("concall_Q2FY27")) or bool(s.get("db_concall_Q2FY27"))
            if frozen_has != ours_has:
                lines.append(f"{label} {t}: Dec-26 dump had concall={frozen_has}, engine has concall={ours_has}")
    return not lines, lines or ["concall coverage agrees for every stock both pulled"]


def run(c):
    out = [f"# Dec-26 regression ({config.today()})", ""]
    checks = [
        ("1 workbook extract vs Metal frozen model_values", lambda: check_workbook(c)),
        ("2 ROE fix (derived = workbook one year later)", lambda: check_roe(c)),
        ("3 hard checks vs Metal eligibility file", lambda: check_hard(c)),
        ("4 PPT JSON byte-equal", lambda: check_bytes(c, "PPT_*.json", [M / "ppt", R / "ppt"], "*/ppt/*/PPT_*.json")),
        ("5 QS score files byte-equal", lambda: check_bytes(c, "*_score_*.json", [R / "qs_s3", M / "qs_s3"], "*/qs/combined/*.json")),
        ("6 concall coverage vs Dec-26 text dumps", lambda: check_concall(c)),
    ]
    allok = True
    for name, fn in checks:
        try:
            ok, lines = fn()
        except Exception as e:                      # noqa: BLE001
            ok, lines = False, [f"error {type(e).__name__}: {e}"]
        allok &= ok
        out += [f"## {name}: {'PASS' if ok else 'CHECK'}", "", *[f"- {l}" for l in lines], ""]
    p = config.cycle_dir(c) / "stage0" / "regress_dec26.md"
    p.write_text("\n".join(out), encoding="utf-8")
    config.record_stage(c, "regress_dec26", all_pass=allok, report=str(p.relative_to(config.ROOT)))
    return "\n".join(out)
