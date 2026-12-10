"""Stage 0b (with the workbook): freeze the valuation fields of DB rebal_data_bank for one snapshot date.

Why (manager 2026-12-09, docs/HANDOFF_net_debt_pe_median_2026-12-09.md):
  net debt comes from rebal_data_bank total_debt_outstanding_<FY> less the cash field with the SAME date;
  the workbook's AE+Stdebt+Ltdebt_fi0 is a current-liabilities item, not debt.

Snapshot date: inputs.yaml `db_rebal_date`; if blank, the latest rebal_date on or before the workbook date + 7 days
(the snapshot used is recorded in the file name and in status.yaml).
Output: cycles/<c>/data/db/rebal_data_bank_valuation_<rebal_date>.csv  (values as in the DB: rupees, not crore)
Read-only session (sources.py); credentials are never printed.
"""
import csv
import datetime as dt
import re

from . import config, sources

YEARS_DEBT = range(2021, 2027)
YEARS_EPS = range(2022, 2027)
COLS = (["ticker", "ric", "isin", "full_name", "rebal_date", "gics_sector_name", "gics_industry_group_name", "mcap_scaled_in_cr",
         "total_equity_2026", "eps_actvalue_ltm"]
        + [f"eps_{y}" for y in YEARS_EPS]
        + [c for y in YEARS_DEBT for c in (f"total_debt_outstanding_{y}", f"total_debt_outstanding_date_{y}")]
        + [c for k in ("fi0", "fi-1", "fi-2") for c in (f"cash_and_st_investments_{k}", f"cash_and_st_investments_{k}_date")])


def out_dir(cycle):
    return config.cycle_dir(cycle) / "data" / "db"


def frozen_file(cycle):
    """The frozen CSV for the cycle (newest if several), or None."""
    fs = sorted(out_dir(cycle).glob("rebal_data_bank_valuation_*.csv"))
    return fs[-1] if fs else None


def _snapshot_date(cycle):
    inp = config.load_inputs(cycle)
    d = inp.get("db_rebal_date")
    if d:
        return d if isinstance(d, dt.date) else dt.date.fromisoformat(str(d))
    m = re.search(r"(\d{4}-\d{2}-\d{2})", str(inp.get("model_workbook", "")))
    upto = (dt.date.fromisoformat(m.group(1)) if m else dt.date.today()) + dt.timedelta(days=7)
    r = sources.query("select max(rebal_date) d from rebal_data_bank where rebal_date <= %s", (upto,))
    if not r or not r[0]["d"]:
        raise SystemExit(f"rebal_data_bank has no snapshot on or before {upto}")
    return r[0]["d"]


def freeze(cycle, refresh=False):
    """Pull the COLS for every row of the snapshot; returns (path, rows, snapshot_date)."""
    d = _snapshot_date(cycle)
    dest = out_dir(cycle) / f"rebal_data_bank_valuation_{d.isoformat()}.csv"
    if dest.exists() and not refresh:
        with open(dest, encoding="utf-8") as fh:
            n = sum(1 for _ in fh) - 1
        return dest, n, d
    sel = ", ".join(f'"{c}"' for c in COLS)
    rows = sources.query(f"select {sel} from rebal_data_bank where rebal_date = %s order by ticker", (d,))
    if not rows:
        raise SystemExit(f"rebal_data_bank has no rows for rebal_date {d}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with open(dest, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(COLS)
        for r in rows:
            w.writerow(["" if r[c] is None else (r[c].isoformat() if hasattr(r[c], "isoformat") else r[c]) for c in COLS])
    config.record_stage(cycle, "db_freeze", snapshot=d.isoformat(), rows=len(rows), file=str(dest.relative_to(config.ROOT)))
    return dest, len(rows), d


def load(cycle):
    """{key: row} keyed by ISIN and by ticker (ISIN preferred by the caller); ({}, None) if not frozen."""
    f = frozen_file(cycle)
    if not f:
        return {}, {}, None
    by_isin, by_ticker = {}, {}
    with open(f, encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["isin"]:
                by_isin.setdefault(r["isin"], r)
            if r["ticker"]:
                by_ticker.setdefault(r["ticker"], r)
    return by_isin, by_ticker, f
