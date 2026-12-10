"""Stage 0a: check the manager's cycles/<c>/inputs.yaml before anything runs.

Errors stop the cycle; warnings are shown at gate G0.
"""
import datetime as dt
import re
from pathlib import Path

from . import config


def _date(v):
    if isinstance(v, dt.date):
        return v
    try:
        return dt.date.fromisoformat(str(v))
    except ValueError:
        return None


def check(cycle):
    inp = config.load_inputs(cycle)
    errors, warnings = [], []
    reg = config.portfolios()

    if str(inp.get("cycle")) != cycle:
        errors.append(f"inputs.cycle is {inp.get('cycle')!r}, folder is {cycle!r}")
    if not re.match(r"^\d{4}Q[1-4]$", cycle):
        errors.append(f"cycle must look like 2027Q1, got {cycle!r}")

    # rebalance_date is optional at the start: asked at stage 10 (decision log), not used in any calculation.
    # cutoff_date is the end date of every return; blank = the workbook's price_close_date (set at the workbook stage).
    dates = {k: _date(inp.get(k)) for k in ("rebalance_date", "cutoff_date", "results_cutoff")}
    if inp.get("rebalance_date") not in (None, "") and dates["rebalance_date"] is None:
        errors.append(f"rebalance_date is not a date: {inp.get('rebalance_date')!r}")
    if dates["cutoff_date"] is None:
        if inp.get("cutoff_date") in (None, ""):
            warnings.append("cutoff_date blank: returns will end on the workbook's price date")
        else:
            errors.append(f"cutoff_date is not a date: {inp.get('cutoff_date')!r}")
    if dates["results_cutoff"] is None:
        errors.append(f"results_cutoff missing or not a date: {inp.get('results_cutoff')!r}")
    if dates["cutoff_date"] and dates["results_cutoff"] and dates["results_cutoff"] > dates["cutoff_date"]:
        errors.append("results_cutoff is after cutoff_date")
    if dates["rebalance_date"] and dates["cutoff_date"] and dates["cutoff_date"] > dates["rebalance_date"]:
        errors.append("cutoff_date is after rebalance_date")

    try:
        config.parse_quarter(inp.get("results_quarter"))
    except ValueError as e:
        errors.append(str(e))

    run = inp.get("portfolios") or []
    unknown = [p for p in run if p not in reg]
    if unknown:
        errors.append(f"unknown portfolios {unknown}; known: {list(reg)}")
    if not run:
        errors.append("portfolios: nothing to run")
    for p in run:
        if p in reg and config.sector(p) is None:
            warnings.append(f"{p}: sector config {reg[p]['sector_config']} not ported yet; universe and review stages will skip it")

    wb = config.workbook_path(inp)
    name = wb.name
    if "_mf_2_5_non_model" not in name:
        errors.append(f"model_workbook must be the mf_2_5_non_model file (decided 2026-12-08), got {name}")
    if not wb.exists():
        errors.append(f"model_workbook not found: {wb}")
    else:
        m = re.search(r"summary_data_(\d{4}-\d{2}-\d{2})", name)
        if m and dates["cutoff_date"]:
            age = (dates["cutoff_date"] - dt.date.fromisoformat(m.group(1))).days
            if age > 21 or age < -7:
                warnings.append(f"workbook dated {m.group(1)} is {age} days from cutoff_date {dates['cutoff_date']}")

    drive = Path(str(inp.get("drive_folder", "")))
    for k, f in (inp.get("other_files") or {}).items():
        if f and not (drive / f).exists():
            warnings.append(f"other_files.{k} not found: {drive / f}")

    for p, names in (inp.get("watchlist") or {}).items():
        if p not in reg:
            warnings.append(f"watchlist for unknown portfolio {p}")
        if names and not isinstance(names, list):
            errors.append(f"watchlist.{p} must be a list")

    return inp, errors, warnings
