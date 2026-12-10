"""Paths, config loading, cycle inputs and the cycle status file."""
import datetime as dt
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]          # wm-rebalance/
CONFIG = ROOT / "config"
CYCLES = ROOT / "cycles"
# DB creds (PG_PRICE_*): the repo's own .env (git-ignored) if present, else the original wm-aiReports location.
ENV_FILE = next((p for p in (ROOT / ".env", Path(r"C:\Users\manur\Repos\wm-aiReports\.env")) if p.exists()), ROOT / ".env")
S3_BUCKET = "wm-sagemaker-data"
S3_PROFILE = "682914319924_WmReadOnlyPermissionSet"


def load_yaml(path):
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def portfolios():
    return load_yaml(CONFIG / "portfolios.yaml")["portfolios"]


def sector(portfolio_key):
    """The portfolio's sector config, or None if not ported yet (Metal, Realty)."""
    p = ROOT / portfolios()[portfolio_key]["sector_config"]
    return load_yaml(p) if p.exists() else None


def cycle_dir(cycle):
    return CYCLES / cycle


def load_inputs(cycle):
    p = cycle_dir(cycle) / "inputs.yaml"
    if not p.exists():
        raise SystemExit(f"{p} not found. Copy config/inputs_template.yaml there and fill it in.")
    return load_yaml(p)


def workbook_path(inputs):
    wb = Path(str(inputs["model_workbook"]))
    return wb if wb.is_absolute() else Path(str(inputs["drive_folder"])) / wb


# ---- results quarter helpers: "Q2FY27" ----
_Q = re.compile(r"^Q([1-4])FY(\d{2})$")


def parse_quarter(q):
    m = _Q.match(str(q))
    if not m:
        raise ValueError(f"results quarter must look like Q2FY27, got {q!r}")
    return int(m.group(1)), int(m.group(2))


def prev_quarter(q):
    n, fy = parse_quarter(q)
    return f"Q{n - 1}FY{fy:02d}" if n > 1 else f"Q4FY{fy - 1:02d}"


# ---- status.yaml: which stages ran, when, with what outputs ----
def status_path(cycle):
    return cycle_dir(cycle) / "status.yaml"


def read_status(cycle):
    p = status_path(cycle)
    return (load_yaml(p) or {}) if p.exists() else {}


def record_stage(cycle, stage, **info):
    st = read_status(cycle)
    st.setdefault("stages", {})[stage] = {"ran_at": dt.datetime.now().isoformat(timespec="seconds"), **info}
    status_path(cycle).parent.mkdir(parents=True, exist_ok=True)
    with open(status_path(cycle), "w", encoding="utf-8") as fh:
        yaml.safe_dump(st, fh, sort_keys=False, allow_unicode=True)


def today():
    return dt.date.today().isoformat()
