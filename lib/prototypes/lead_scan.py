"""Prototype of the stage-1 wide-net scan: keyword phrases per sub-sector on business descriptions.
Counts leads (rank <= 1000, not already a seed member) per portfolio. Prototype only."""
import sys, csv, re, yaml, collections
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
infra = yaml.safe_load(open(sys.argv[2], encoding="utf-8"))
aidc = yaml.safe_load(open(sys.argv[3], encoding="utf-8"))
KW = {  # draft phrase lists (would live in each sub-sector config)
 "infra": {
  "power_generation": ["thermal power", "hydro power", "hydroelectric", "power generation", "power plant", "nuclear power", "independent power producer"],
  "renewable_ipp": ["renewable energy projects", "solar power project", "wind power project", "renewable power", "hybrid power project", "green energy"],
  "transmission": ["power transmission", "transmission line", "transmission project", "substation", "infrastructure investment trust"],
  "heavy_electrical": ["transformer", "switchgear", "hvdc", "circuit breaker", "turbine", "electrical equipment", "power equipment"],
  "renewable_equipment": ["solar module", "solar cell", "wind turbine", "solar pv", "photovoltaic"],
  "cables_wires": ["cables", "wires", "conductor"],
  "epc": ["epc", "engineering, procurement and construction", "civil construction", "infrastructure projects", "construction contracts"],
  "roads": ["highway", "toll road", "road projects", "hybrid annuity", "expressway"],
  "rail_govt": ["railway", "metro rail", "rolling stock", "wagon", "coach"],
  "ports": ["port operator", "ports", "port development", "dredging", "cargo handling", "marine services"],
  "airports": ["airport"],
  "cement": ["cement", "clinker"],
  "capital_goods": ["boiler", "compressor", "gearbox", "diesel engine", "genset", "industrial machinery"],
  "water": ["water treatment", "wastewater", "desalination"],
  "telecom_towers": ["telecom tower", "passive infrastructure"]},
 "ai_dc": {
  "dc_platforms": ["data center", "data centre", "datacenter", "datacentre", "colocation", "hyperscale"],
  "power_backup": ["genset", "diesel generator", "backup power", "power backup", "ups "],
  "electrical_infra": ["transformer", "switchgear", "busway", "power distribution", "uninterruptible"],
  "cables": ["cables", "optical fibre", "optical fiber"],
  "cooling": ["air conditioning", "hvac", "chiller", "cooling", "heat exchanger", "refrigeration"],
  "connectivity": ["telecom", "optical", "network equipment", "broadband", "fibre", "fiber"],
  "compute_it": ["server", "high performance computing", "hpc", "gpu", "cloud", "artificial intelligence", "ai "],
  "construction_mep": ["mep", "pre-engineered", "epc", "electrical contracting"]},
}
seeds = {"infra": set(), "ai_dc": set()}
for k, v in infra["subsectors"].items(): seeds["infra"] |= set(v.get("include", [])) | set(v.get("held", []))
for k, v in aidc["layers"].items(): seeds["ai_dc"] |= set(v.get("include", [])) | set(v.get("held", []))
IRRELEVANT = {"Financials", "Health Care", "Consumer Staples"}   # coarse drop only (never used to include)
for pf, subs in KW.items():
    pats = {s: [re.compile(r"\b" + re.escape(p.strip()) + (r"\b" if not p.endswith(" ") else ""), re.I) for p in ps] for s, ps in subs.items()}
    leads = collections.defaultdict(list); total = set(); raw = set()
    for r in rows:
        if float(r["mcap_rank_trading_universe"]) > 1000 or r["Ticker Symbol"] in seeds[pf]: continue
        text = (r["Business Description"][:350] + " " + r["Business Description_eikon"][:350])   # principal activity only
        hits = {s: sum(1 for p in ps if p.search(text)) for s, ps in pats.items()}
        hit = {s: n for s, n in hits.items() if n}
        if not hit: continue
        raw.add(r["Ticker Symbol"])
        if r["GICS Sector"] in IRRELEVANT: continue
        best = max(hit, key=hit.get)
        # require >=2 phrase hits, or 1 hit on a distinctive sub-sector
        if sum(hit.values()) >= 2 or best in ("dc_platforms", "airports", "cement", "ports", "roads", "telecom_towers", "water"):
            leads[best].append(r["Ticker Symbol"]); total.add(r["Ticker Symbol"])
    print(f"\n=== {pf}: seeds {len(seeds[pf])} | any keyword hit {len(raw)} | leads after coarse drop + 2-hit rule {len(total)}")
    for s, ts in sorted(leads.items(), key=lambda x: -len(x[1])):
        print(f"  {s:<20} {len(ts):>3}  {' '.join(ts[:12])}{' ...' if len(ts) > 12 else ''}")

