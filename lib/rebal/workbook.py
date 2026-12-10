"""Stage 0b / 2a: freeze the model workbook (summary_data_<ts>_mf_2_5_non_model.xlsx) into CSVs.

Outputs in cycles/<c>/data/workbook/:
  data_dump_model.csv   every column of sheet data_dump_model, one row per stock (header row found, not assumed)
  model_values.csv      sheet model_values with its 4 band rows (col_no, passing_cases, cutoffs, band) on top
  stock_master.csv      the data contract (config/common_fields.yaml) + derived fields + review triggers, keyed by ticker
  manifest.json         file, sheet sizes, header rows, missing contract columns, as-of dates

Read with openpyxl read_only + data_only; columns looked up by header name. The workbook is never written to.
Derived (never read from the workbook):
  roe_<Y> = net_income_<Y> / avg(total_equity_<Y>, total_equity_<Y-1>) * 100   (workbook roe_<Y> is lagged a year)
  pb      = mcap_scaled_in_cr * 1e7 / latest total_equity   (equity is in rupees, mcap in crore)
From the DB freeze (dbfreeze.py, rebal_data_bank; manager 2026-12-09, docs/HANDOFF_net_debt_pe_median_2026-12-09.md):
  net_debt_fy_cr   = (total_debt_outstanding_<FY> - the cash field with the SAME date) / 1e7, dated net_debt_fy_date;
                     blank + net_debt_flag when no cash field has that date (never mixed dates); "n/m" for financials
  cash_latest_cr   = cash_and_st_investments_fi0 / 1e7 (usually 30-Sep), shown separately with its date
  eps_5y_avg       = mean(eps_2022..2026); pe_on_5y_avg_eps = close_current / eps_5y_avg;
  ltm_vs_5y_avg_eps = eps_actvalue_ltm / eps_5y_avg   (blank if any year missing or the mean <= 0)
  AE+Stdebt+Ltdebt_fi0 is a current-liabilities item, NOT debt: no longer used (was net_debt_latest_cr_derived).
  pe_median (workbook) is the GICS industry-group median P/E, NOT the stock's own history.
"""
import ast
import csv
import json
import re

from . import config

HARD_CHECKS = ["ptt_fail", "asm_flag", "gsm_flag", "liquidity_check_pass", "promoter_pledge_flag", "mf_sdp_check_all_cap"]


def _s(v):
    if v is None:
        return ""
    if hasattr(v, "isoformat"):
        return v.isoformat(sep=" ") if hasattr(v, "hour") else v.isoformat()
    return str(v)


def _dedupe(header):
    seen, out = {}, []
    for h in header:
        h = "" if h is None else str(h).strip()
        seen[h] = seen.get(h, 0) + 1
        out.append(h if seen[h] == 1 else f"{h}__{seen[h]}")
    return out


def _sheet_rows(wb, name, max_scan=15, must=("Ticker Symbol",)):
    """(pre_rows, header, data_iter): header = the row in the first max_scan rows with most cells that has all `must`."""
    ws = wb[name]
    it = ws.iter_rows(values_only=True)
    pre = []
    best = None
    for i in range(max_scan):
        try:
            r = next(it)
        except StopIteration:
            break
        pre.append(r)
        vals = [str(c).strip() for c in r if c is not None]
        if all(m in vals for m in must) and (best is None or len(vals) > best[1]):
            best = (i, len(vals))
    if best is None:
        raise SystemExit(f"sheet {name}: no header row with {must} in the first {max_scan} rows")
    hi = best[0]
    header = _dedupe(pre[hi])

    def rows():
        for r in pre[hi + 1:]:
            yield r
        yield from it
    return pre[:hi], hi + 1, header, rows()


def _expand(spec, header_set):
    """'total_revenue_2022..2026' -> the 5 names; '<holder>_x' / '<s>_x' expanded by the caller."""
    m = re.match(r"^(.*?)(\d{4})\.\.(\d{4})$", spec)
    if m:
        return [f"{m.group(1)}{y}" for y in range(int(m.group(2)), int(m.group(3)) + 1)]
    return [spec]


def contract_columns(header):
    cf = config.load_yaml(config.CONFIG / "common_fields.yaml")["model_workbook"]
    g = cf["groups"]
    hs = set(header)
    cols = []
    for grp, specs in g.items():
        if grp in ("shareholding_holders", "quant_score_names"):
            continue
        for spec in specs:
            if "<holder>" in spec:
                cols += [spec.replace("<holder>", h) for h in g["shareholding_holders"]]
            elif "<s>" in spec:
                cols += [spec.replace("<s>", s) for s in g["quant_score_names"]]
            else:
                cols += _expand(spec, hs)
    trading = [h for h in header if h.startswith("trading_on_")]
    extra = trading + ["ptt_fail_comment", "asm_gsm_comment", "liquidity_fail_comment", "promoter_pledge_fail_comment",
                       "mf_sdp_all_cap_fail_comment", "mf_sdp_check_smallcap", "scores_bottom_comment",
                       "promoter_pledged_shareholding_pct_t", "pledged_shareholding_pct_t", "raw_sdp",
                       "turnover_liq_check_lookback_start_date", "turnover_liq_check_lookback_end_date"]
    out, seen = [], set()
    for c in cols + extra:
        if c not in seen:
            seen.add(c); out.append(c)
    return [c for c in out if c in hs], [c for c in out if c not in hs], trading


def _f(v):
    try:
        x = float(v)
        return x if x == x else None
    except (TypeError, ValueError):
        return None


FINANCIAL_GROUPS = {"Banks", "Financial Services", "Insurance"}


def _cr(v, nd=2):
    x = _f(v)
    return round(x / 1e7, nd) if x is not None else ""


def derive_db(row, db):
    """Net debt (same date), cash, gross-debt trend and 5-year EPS fields from the rebal_data_bank row `db`."""
    d = {k: "" for k in ("db_snapshot", "gics_industry_group", "gross_debt_fy_cr", "cash_fy_cr", "net_debt_fy_cr", "net_debt_fy_date",
                         "cash_latest_cr", "cash_latest_date", "net_debt_flag", "gross_debt_trend_cr", "eps_fy22_26",
                         "eps_ltm_db", "eps_5y_avg", "pe_on_5y_avg_eps", "ltm_vs_5y_avg_eps")}
    if not db:
        d["net_debt_flag"] = "no rebal_data_bank row"
        return d
    d["db_snapshot"], d["gics_industry_group"] = db.get("rebal_date", ""), db.get("gics_industry_group_name", "")
    d["cash_latest_cr"], d["cash_latest_date"] = _cr(db.get("cash_and_st_investments_fi0")), db.get("cash_and_st_investments_fi0_date", "")
    d["gross_debt_trend_cr"] = json.dumps({f"FY{str(y)[2:]}": _cr(db.get(f"total_debt_outstanding_{y}"), 0) or None for y in range(2021, 2027)})
    if d["gics_industry_group"] in FINANCIAL_GROUPS:
        d["net_debt_fy_cr"], d["net_debt_flag"] = "n/m", "financial: net debt not meaningful"
    else:
        fy = next((y for y in range(2026, 2020, -1) if db.get(f"total_debt_outstanding_date_{y}")), None)
        debt = _f(db.get(f"total_debt_outstanding_{fy}")) if fy else None
        ddate = db.get(f"total_debt_outstanding_date_{fy}") if fy else ""
        if fy is None:
            d["net_debt_flag"] = "no total debt date in DB"
        elif debt is None:
            d["net_debt_fy_date"], d["net_debt_flag"] = ddate, f"total_debt_outstanding_{fy} blank in DB"
        else:
            d["gross_debt_fy_cr"], d["net_debt_fy_date"] = _cr(debt), ddate
            k = next((k for k in ("fi0", "fi-1", "fi-2") if db.get(f"cash_and_st_investments_{k}_date") == ddate
                      and _f(db.get(f"cash_and_st_investments_{k}")) is not None), None)
            if k is None:
                d["net_debt_flag"] = f"no same-date cash for {ddate}"
            else:
                cash = _f(db[f"cash_and_st_investments_{k}"])
                d["cash_fy_cr"], d["net_debt_fy_cr"] = _cr(cash), _cr(debt - cash)
                d["net_debt_flag"] = "" if fy == 2026 else f"latest total debt is FY{str(fy)[2:]}"
    eps = [_f(db.get(f"eps_{y}")) for y in range(2022, 2027)]
    d["eps_ltm_db"] = db.get("eps_actvalue_ltm", "")
    d["eps_fy22_26"] = json.dumps([round(e, 2) if e is not None else None for e in eps])
    if None not in eps and sum(eps) / 5 > 0:
        avg = sum(eps) / 5
        d["eps_5y_avg"] = round(avg, 4)
        px, ltm = _f(row.get("close_current")), _f(db.get("eps_actvalue_ltm"))
        d["pe_on_5y_avg_eps"] = round(px / avg, 2) if px is not None else ""
        d["ltm_vs_5y_avg_eps"] = round(ltm / avg, 3) if ltm is not None else ""
    return d


def derive(row):
    d = {}
    for y in range(2022, 2027):
        ni, e1, e0 = _f(row.get(f"net_income_{y}")), _f(row.get(f"total_equity_{y}")), _f(row.get(f"total_equity_{y - 1}"))
        d[f"roe_{y}_derived"] = round(ni / ((e1 + e0) / 2) * 100, 4) if None not in (ni, e1, e0) and (e1 + e0) > 0 else ""
    eq = next((_f(row.get(f"total_equity_{y}")) for y in range(2026, 2020, -1) if _f(row.get(f"total_equity_{y}")) is not None), None)
    mc = _f(row.get("mcap_scaled_in_cr"))
    d["pb_derived"] = round(mc * 1e7 / eq, 4) if mc is not None and eq and eq > 0 else ""
    q = row.get("prev_17_net_income") or ""
    try:
        lst = ast.literal_eval(q) if q.startswith("[") else None
    except (ValueError, SyntaxError):
        lst = None
    d["quarterly_net_income_last8_cr"] = json.dumps([round(_f(x) / 1e7, 2) if _f(x) is not None else None for x in lst[-8:]]) if lst else ""
    return d


def triggers(row, trading_cols):
    failed = []
    for c in trading_cols[:1] + HARD_CHECKS:
        v = _f(row.get(c))
        if v is None:
            failed.append(f"{c}=blank")
        elif v != 1:
            failed.append(c)
    sp = _f(row.get("summary_data_check_pass"))
    consistent = (sp == 1) == (not failed)
    return {"review_trigger": "; ".join(failed), "dedicated_review": "YES" if failed or sp != 1 else "",
            "summary_pass_consistent": "yes" if consistent else "NO"}


def extract(cycle, refresh=False):
    import openpyxl
    inp = config.load_inputs(cycle)
    wbp = config.workbook_path(inp)
    out = config.cycle_dir(cycle) / "data" / "workbook"
    out.mkdir(parents=True, exist_ok=True)
    mf = out / "manifest.json"
    if mf.exists() and not refresh:
        old = json.loads(mf.read_text(encoding="utf-8"))
        if abs(float(old.get("workbook_mtime") or 0) - wbp.stat().st_mtime) > 1:
            raise SystemExit(f"The workbook changed after the freeze of {old.get('pulled_on')} (file modified "
                             f"{__import__('datetime').datetime.fromtimestamp(wbp.stat().st_mtime):%Y-%m-%d %H:%M}). The frozen CSVs stay the numbers of record: "
                             "use `workbook --from-frozen` to rebuild stock_master.csv, or `workbook --refresh` to re-freeze "
                             "from the new file (only after the manager agrees).")
    wb = openpyxl.load_workbook(wbp, read_only=True, data_only=True)
    man = {"workbook": str(wbp), "workbook_mtime": wbp.stat().st_mtime, "pulled_on": config.today(), "sheets": {}}

    # data_dump_model
    _, hrow, header, rows = _sheet_rows(wb, "data_dump_model")
    ti = header.index("Ticker Symbol")
    recs = []
    with open(out / "data_dump_model.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(header)
        for r in rows:
            if len(r) <= ti or r[ti] is None:
                continue
            vals = [_s(c) for c in r] + [""] * (len(header) - len(r))
            w.writerow(vals[:len(header)])
            recs.append(dict(zip(header, vals)))
    man["sheets"]["data_dump_model"] = {"header_row": hrow, "columns": len(header), "rows": len(recs)}

    # model_values (band rows kept)
    pre, hrow_mv, hdr_mv, rows_mv = _sheet_rows(wb, "model_values", must=("ric",))
    n = blank = 0
    with open(out / "model_values.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["row_type"] + hdr_mv)
        for lab, r in zip(["col_no", "passing_cases", "cutoffs", "band"], pre[-4:]):
            w.writerow([lab] + [_s(c) for c in r][:len(hdr_mv)])
        for r in rows_mv:
            if all(c is None for c in r[:20]):
                blank += 1; continue
            n += 1; w.writerow(["data"] + [_s(c) for c in r][:len(hdr_mv)])
    man["sheets"]["model_values"] = {"header_row": hrow_mv, "columns": len(hdr_mv), "rows": n, "blank_rows_skipped": blank}

    write_master(cycle, out, header, recs, man)
    (out / "manifest.json").write_text(json.dumps(man, indent=2, default=str), encoding="utf-8")
    config.record_stage(cycle, "workbook", outputs=str(out.relative_to(config.ROOT)), rows=len(recs),
                        missing_contract_columns=len(man["stock_master"]["contract_columns_missing"]),
                        summary_pass_inconsistent=man["stock_master"]["summary_pass_inconsistent_rows"])
    return man


def write_master(cycle, out, header, recs, man):
    """stock_master.csv from the data_dump_model records + the rebal_data_bank freeze; fills man['db_freeze'] / ['stock_master']."""
    # DB freeze (rebal_data_bank) for net debt and 5-year EPS; joined on ISIN, then ticker
    from . import dbfreeze
    dbfile, dbn, dbdate = dbfreeze.freeze(cycle)
    by_isin, by_ticker, _ = dbfreeze.load(cycle)
    man["db_freeze"] = {"file": str(dbfile.relative_to(config.ROOT)), "rows": dbn, "rebal_date": str(dbdate)}

    # stock_master
    cols, missing, trading = contract_columns(header)
    lead = ["Ticker Symbol", "RIC", "ISIN", "Full Name"]
    cols = lead + [c for c in cols if c not in lead]
    der_keys = list(derive({}).keys()) + list(derive_db({}, None).keys())
    trig_keys = ["review_trigger", "dedicated_review", "summary_pass_consistent"]
    unmatched = 0
    with open(out / "stock_master.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["ticker"] + cols + der_keys + trig_keys)
        for r in recs:
            db = by_isin.get(r.get("ISIN") or "") or by_ticker.get(r["Ticker Symbol"])
            unmatched += db is None
            d, t = {**derive(r), **derive_db(r, db)}, triggers(r, trading)
            w.writerow([r["Ticker Symbol"]] + [r.get(c, "") for c in cols] + [d[k] for k in der_keys] + [t[k] for k in trig_keys])
    man["db_freeze"]["workbook_rows_without_db_row"] = unmatched
    inconsistent = sum(1 for r in recs if triggers(r, trading)["summary_pass_consistent"] == "NO")
    first = recs[0] if recs else {}
    man["stock_master"] = {"columns": len(cols) + len(der_keys) + len(trig_keys), "contract_columns_missing": missing,
                           "trading_column": trading[0] if trading else None,
                           "summary_pass_inconsistent_rows": inconsistent,
                           "as_of": {k: first.get(k) for k in ("date", "price_close_date", "date_t", "date_t_minus_1",
                                                               "turnover_liq_check_lookback_start_date",
                                                               "turnover_liq_check_lookback_end_date")}}


def rebuild_master(cycle):
    """Rebuild stock_master.csv from the FROZEN data_dump_model.csv (no workbook read); keeps the freeze manifest."""
    out = config.cycle_dir(cycle) / "data" / "workbook"
    with open(out / "data_dump_model.csv", encoding="utf-8") as fh:
        rd = csv.reader(fh)
        header = next(rd)
        recs = [dict(zip(header, r)) for r in rd]
    man = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    write_master(cycle, out, header, recs, man)
    man["stock_master"]["rebuilt_from_frozen_on"] = config.today()
    (out / "manifest.json").write_text(json.dumps(man, indent=2, default=str), encoding="utf-8")
    config.record_stage(cycle, "workbook_master_rebuild", rows=len(recs), db_freeze=man["db_freeze"])
    return man
