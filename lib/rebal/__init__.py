"""Shared engine for the India quarterly rebalance (Metal, Realty, Infra, AI & DC).

Design: REBALANCE_SYSTEM.md. Run through the launcher at the repo root:
    python -I rebal.py <command> --cycle 2026Q4 [...]
Every stage writes under cycles/<cycle>/ and records itself in cycles/<cycle>/status.yaml.
"""
