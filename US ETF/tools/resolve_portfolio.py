"""Resolve a portfolio name, alias, SCID or theme-review id to its folder under portfolios/.

Every skill that takes a theme / portfolio name as input should call this first and work
inside the folder it returns. The registry is ../portfolios.json.

Matching, in order:
  1. exact (case, spaces and punctuation ignored) on slug, SCID, smallcase name,
     theme-review id or any alias;
  2. loose: every word of the query appears in one of those keys.
Exactly one portfolio must match, else the script exits 1 and lists the candidates.

Usage:
  python tools/resolve_portfolio.py "Long-Short ETF"          # human-readable
  python tools/resolve_portfolio.py cleantech --json          # one JSON object (for skills)
  python tools/resolve_portfolio.py SCUSNM_0011 --path        # absolute folder path only
  python tools/resolve_portfolio.py --list
In Python:
  sys.path.insert(0, str(US_ETF / "tools")); from resolve_portfolio import resolve
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

US_ETF = Path(__file__).resolve().parents[1]
REGISTRY = US_ETF / "portfolios.json"


def norm(s: str | None) -> str:
    return " ".join(re.sub(r"[^a-z0-9]+", " ", str(s or "").lower()).split())


def load() -> dict:
    reg = json.loads(REGISTRY.read_text(encoding="utf-8"))
    return {k: v for k, v in reg.items() if not k.startswith("_")}


def keys(slug: str, e: dict) -> list[str]:
    return [norm(k) for k in (slug, e["scid"], e["name"], e.get("theme_review_id"), *e.get("aliases", [])) if k]


def resolve(query: str) -> dict:
    """Return the registry entry (plus 'slug' and absolute 'path') for query; raise LookupError otherwise."""
    reg, q = load(), norm(query)
    if not q:
        raise LookupError("empty query")
    hits = [s for s, e in reg.items() if q in keys(s, e)]
    if not hits:
        words = set(q.split())
        hits = [s for s, e in reg.items() if any(words <= set(k.split()) for k in keys(s, e))]
    if len(hits) != 1:
        what = "matches several portfolios" if hits else "matches no portfolio"
        options = hits or list(reg)
        raise LookupError(f"'{query}' {what}:\n  " + "\n  ".join(f"{s}  ({reg[s]['scid']}, {reg[s]['name']})" for s in options))
    s = hits[0]
    return {"slug": s, **reg[s], "path": str(US_ETF / reg[s]["folder"])}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?")
    ap.add_argument("--json", action="store_true", help="print the entry as one JSON object")
    ap.add_argument("--path", action="store_true", help="print only the absolute folder path")
    ap.add_argument("--list", action="store_true", help="list every registered portfolio")
    a = ap.parse_args()
    if a.list:
        for s, e in load().items():
            print(f"{s:42s} {e['scid']:12s} {e['name']}" + (f"  [theme review: {e['theme_review_id']}]" if e.get("theme_review_id") else ""))
        return
    if not a.query:
        ap.error("give a portfolio name or --list")
    try:
        r = resolve(a.query)
    except LookupError as err:
        sys.exit(str(err))
    if a.path:
        print(r["path"])
    elif a.json:
        print(json.dumps(r, ensure_ascii=False))
    else:
        print(f"{r['name']} ({r['scid']}) -> {r['folder']}" + (f"  [theme review: {r['theme_review_id']}]" if r.get("theme_review_id") else ""))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
