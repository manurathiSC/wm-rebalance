# Code check for config/stock_profiles/*.yaml (no model calls).
# Usage: python -I lib/rebal/profile_check.py C:/Users/manur/Repos/wm-rebalance
# Writes cycles/2026Q4/profiles/profile_check.csv
import sys, re, csv, pathlib, yaml

root = pathlib.Path(sys.argv[1])
pdir = root / "config" / "stock_profiles"
TYPES = {"regulated_return", "contracted_cash_flow", "volume_asset_owner", "order_book_contractor",
         "equipment_upcycle", "commodity_converter", "policy_protected_manufacturer",
         "compute_systems_integration", "commodity_miner", "realty_developer", "rent_owner"}
REQ = ["ticker", "status", "sources_used", "business_type", "template_fit", "segments",
       "company_leads_with", "kpis", "guidance", "valuation", "valuation_inputs",
       "break_signals", "web_facts", "flags"]
SRC_SECTIONS = ["segments", "company_leads_with", "kpis", "guidance", "valuation_inputs", "break_signals"]
# valuation words outside valuation_inputs (rule 14)
BAN = re.compile(r"(\bP/E\b|\bPE\b|\bP/B\b|\bPB\b|EV/EBITDA|(?i:target price|\bTP\b|overweight|underweight|\bweight(?:ing|s)?\b|buy rating|sell rating|\bre-?rat\w*|\bmultiples?\b))")

rows = []
for f in sorted(pdir.glob("*.yaml")):
    t = f.stem
    issues = []
    try:
        d = yaml.safe_load(f.read_text(encoding="utf-8"))
    except Exception as e:
        rows.append({"ticker": t, "parse": "FAIL", "issues": str(e)[:200]})
        continue
    for k in REQ:
        if k not in d:
            issues.append(f"missing:{k}")
    if d.get("ticker") != t:
        issues.append(f"ticker_field={d.get('ticker')}")
    if d.get("business_type") not in TYPES:
        issues.append(f"bad_type={d.get('business_type')}")
    # valuation: TO_BE_SET (Haiku draft) or a block set in step B3 (agents/valuation_section.md)
    v = d.get("valuation")
    if isinstance(v, dict):
        if v.get("status") not in ("proposed", "approved"):
            issues.append(f"valuation_status={v.get('status')}")
        for k in ("primary", "not_used", "reason", "follows"):
            if not v.get(k):
                issues.append(f"valuation_missing:{k}")
        if (d.get("holding_company") is True) and not v.get("sotp_parts"):
            issues.append("valuation_holding_company_without_sotp")
    elif v != "TO_BE_SET":
        issues.append("valuation_bad_form")
    st = d.get("status")
    if st not in ("draft_haiku", "draft_haiku_web", "approved"):
        issues.append(f"status={st}")
    if isinstance(d.get("memory_draft_check"), list) and d["memory_draft_check"]:
        issues.append("has_memory_draft_check")
    nosrc = 0
    for s in SRC_SECTIONS:
        for it in d.get(s) or []:
            if not isinstance(it, dict):
                continue
            src = it.get("source") or (it.get("latest") or {}).get("source") if s == "kpis" else it.get("source")
            if s == "kpis":
                lat = it.get("latest") or {}
                if lat.get("value") is not None and not lat.get("source"):
                    nosrc += 1
            elif not src:
                nosrc += 1
    if nosrc:
        issues.append(f"no_source={nosrc}")
    clw = len(d.get("company_leads_with") or [])
    if not 5 <= clw <= 8:
        issues.append(f"leads_with={clw}")
    nfl = len(d.get("flags") or [])
    if nfl > 8:
        issues.append(f"flags={nfl}")
    wf = len(d.get("web_facts") or [])
    if wf and st not in ("draft_haiku_web", "approved"):
        issues.append(f"web_facts_without_web_status={wf}")
    # banned valuation words outside valuation_inputs and the valuation block itself
    dd = {k: v for k, v in d.items() if k not in ("valuation", "valuation_inputs", "flags")}
    hits = sorted(set(m.group(0) for m in BAN.finditer(yaml.safe_dump(dd, allow_unicode=True))))
    if hits:
        issues.append("val_words=" + "|".join(hits))
    periods = sorted(set(str(s.get("period")) for s in d.get("sources_used") or [] if isinstance(s, dict)))
    kinds = sorted(set(str(s.get("kind")) for s in d.get("sources_used") or [] if isinstance(s, dict)))
    rows.append({"ticker": t, "parse": "ok", "status": st, "type": d.get("business_type"),
                 "holdco": d.get("holding_company", ""), "fit": d.get("template_fit"),
                 "segments": len(d.get("segments") or []), "leads": clw,
                 "kpis": len(d.get("kpis") or []), "guidance": len(d.get("guidance") or []),
                 "flags": nfl, "web_facts": wf, "kinds": ";".join(kinds),
                 "periods": " ; ".join(periods)[:160], "issues": "; ".join(issues)})

out = root / "cycles" / "2026Q4" / "profiles" / "profile_check.csv"
with out.open("w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[-1].keys()) if rows[-1].get("parse") == "ok" else
                       ["ticker", "parse", "status", "type", "holdco", "fit", "segments", "leads", "kpis",
                        "guidance", "flags", "web_facts", "kinds", "periods", "issues"], extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)
print("profiles:", len(rows), "parse_fail:", sum(r["parse"] != "ok" for r in rows))
print("with issues:", sum(bool(r.get("issues")) for r in rows))
for r in rows:
    if r.get("issues"):
        print(f"  {r['ticker']}: {r['issues']}")
from collections import Counter
print("types:", dict(Counter(r.get("type") for r in rows)))
print("kpis min/median/max:", sorted(r.get("kpis", 0) for r in rows)[0],
      sorted(r.get("kpis", 0) for r in rows)[len(rows)//2], sorted(r.get("kpis", 0) for r in rows)[-1])
for t in ("SIEMENS", "ENRIN"):
    for r in rows:
        if r["ticker"] == t:
            print(t, "periods:", r.get("periods"))
print("wrote", out)

