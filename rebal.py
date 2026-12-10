"""Launcher for the rebalance engine (lib/rebal). Run with: python -I rebal.py <command> --cycle <YYYYQn>
-I keeps Python isolated from the environment (no cwd or script folder on the path, no PYTHON* variables).
This file adds back only our own lib/ folder and the user's site-packages (boto3 needs jmespath from there).
"""
import site
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "lib"))
if site.getusersitepackages() not in sys.path:
    sys.path.append(site.getusersitepackages())

from rebal.cli import main  # noqa: E402

if __name__ == "__main__":
    main()
