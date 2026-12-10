"""Decision register for the Q4-2026 rebalance review (task 2).

One row per (smallcase, ticker) considered. Metrics are NOT typed here: they are merged from the
universe file (27-Nov-2026) by 02_build_outputs.py. Everything here is judgement + evidence text.

action values:
  KEEP            current holding, passes checks or no better alternative
  KEEP-EXCEPTION  current holding below the $100M floor, kept because no >= $100M fund covers the sub-theme
  ADD             new ETF proposed (all pass the $100M floor)
  REPLACE         current holding to be swapped out (replacement named in `replaced_by`)
  REMOVE          current holding to be dropped, exposure covered elsewhere
  OPTIONAL        eligible, defensible, but not recommended this round
  NOT RECOMMENDED eligible on rules but rejected on purity / duplication
  DECLINED        proposed in the review, not added by team decision (30-Nov-2026); kept here as an audit trail
"""

SUBTHEMES = {
    "Global Cleantech": [
        ("Diversified clean-transition core", "existing"),
        ("Solar Energy", "existing"),
        ("Wind Energy", "existing"),
        ("Hydrogen Energy", "existing"),
        ("Battery, storage & electric-mobility supply chain", "existing"),
        ("Water & Waste Management", "existing"),
        ("Sustainable agriculture & AgriTech", "existing"),
        ("Grid & electrification infrastructure", "new - considered, not added (team: not a cleantech fit)"),
        ("Critical / transition minerals", "new - considered, not proposed"),
        ("Carbon markets", "new - considered, not proposed"),
    ],
    "Global Cyber Security & Quantum Computing": [
        ("Cybersecurity", "existing"),
        ("Quantum computing", "existing"),
        ("Defence & national-security tech", "new - considered, not proposed"),
    ],
    "Global Nuclear Renaissance": [
        ("Uranium miners & physical fuel", "existing"),
        ("Diversified nuclear value chain", "existing"),
        ("Small Modular Reactors", "existing"),
        ("AI / data-centre power demand", "new - considered, not proposed"),
    ],
}

# (smallcase, subtheme, ticker, current?, action, replaced_by, rationale, holdings_note, evidence_source)
R = []
def add(*a):
    R.append(dict(zip(["smallcase", "subtheme", "ticker", "current", "action", "replaced_by",
                       "rationale", "holdings_note", "evidence_source"], a)))

CT, CQ, NU = "Global Cleantech", "Global Cyber Security & Quantum Computing", "Global Nuclear Renaissance"
B = "wm-research/US_ETF/Baskets"
W = "web research 30-Nov-2026 (stockanalysis.com)"
X = "working file US Thematic ETF.xlsx (Jul 2026 holdings)"

# ---------------------------------------------------------------- CLEANTECH
add(CT, "Diversified clean-transition core", "QCLN", True, "KEEP", "",
    "Passes all checks. The diversified clean-energy core of the smallcase: US-listed growth tilt (power semis, EVs, "
    "fuel cells, solar).",
    "Tesla 8.8, Bloom 8.5, Monolithic Power 8.3, ON Semi 7.7, First Solar 7.0", f"{B}/cleantech.md (9-Jul)")
add(CT, "Diversified clean-transition core", "ICLN", False, "DECLINED", "",
    "Team decision (30-Nov-2026): not added because it overlaps the two existing clean-energy funds. It shares >= 23% "
    "of holdings with TAN (34% on July full books) and >= 21% with QCLN (26% in July), through the same solar and "
    "fuel-cell leaders (Nextpower, First Solar, Bloom, Enphase, Enlight). Review case for adding: largest, cheapest "
    "(0.41%) and most liquid diversified clean-energy fund, global (~148 names), #1 anchor in the July basket research.",
    "Bloom 13.9, First Solar 8.6, Nextpower 7.1, China Yangtze Power 6.3, Enphase 4.5", f"{B}/etf_constituents_to_80pct.md (7-Jul)")
add(CT, "Diversified clean-transition core", "PBW", False, "NOT RECOMMENDED", "",
    "Passes rules ($242M) but returns cluster with QCLN (redundancy cluster in July correlation study) and the "
    "equal-weight book is small-cap biofuels/RNG/eVTOL, diluting the core.",
    "OPAL Fuels 1.9, Darling 1.9, Rivian 1.9, Beta Tech 1.9, ioneer 1.8 (equal-weight)", f"{B}/cleantech.md (10-Jul)")
add(CT, "Solar Energy", "TAN", True, "KEEP", "",
    "Only solar fund in the eligible universe; deep liquidity.",
    "Nextpower 10.2, First Solar 9.4, Enlight 6.7, Enphase 6.6, SolarEdge 5.1", f"{X}")
add(CT, "Wind Energy", "FAN", True, "KEEP", "",
    "Only wind fund in the universe. Above $100M ($174M) but FAILS the 1 Cr liquidity test (30D median ~$0.38M/day) "
    "and AUM is falling (~$249M Apr-26 -> ~$174M). No closure announced. Watch.",
    "Vestas 8.8, Orsted 7.8, Nordex 7.8, EDP Renovaveis 6.8, Northland Power 5.8", f"{X}; closure check {W}")
add(CT, "Hydrogen Energy", "HYDR", True, "KEEP-EXCEPTION", "",
    "Below $100M ($64M universe / $59M web) and falling fast (~$112M in Aug-26). Fails 1 Cr. No closure announced. "
    "No >= $100M hydrogen fund exists and the sub-theme is named in the client description, so it stays as a documented "
    "exception. Exit trigger: closure notice or AUM < $50M -> remove and rely on QCLN's fuel-cell exposure "
    "(Bloom is HYDR's #1 at ~15% and 7.6% of QCLN in Nov). Overlap with the rest of the basket is < 2%, "
    "so HYDR is the most distinct fund in Cleantech.",
    "Bloom 15.7, Plug 10.5, Doosan Fuel Cell 8.8, Ceres 8.1, FuelCell 7.3", f"{X}; closure check {W}")
add(CT, "Battery, storage & electric-mobility supply chain", "LIT", True, "KEEP", "",
    "Passes all checks. Flag: Rio Tinto ~21% single-name weight.",
    "Rio Tinto 20.7, NAURA 7.7, Panasonic 6.7, TDK 6.0, Tesla 4.8", f"{X}")
add(CT, "Battery, storage & electric-mobility supply chain", "DRIV", False, "NOT RECOMMENDED", "",
    "$265M but the book is autonomous-driving tech and chips (Intel/Mobileye, Nvidia, Alphabet/Waymo), not battery or "
    "storage. Thin trading (~$0.8M/day).",
    "Intel 5.5, Nvidia 3.0, Alphabet 2.8, BlackBerry 2.7, STMicro 2.6", f"{B}/cleantech.md (10-Jul)")
add(CT, "Battery, storage & electric-mobility supply chain", "IDRV", False, "NOT RECOMMENDED", "",
    "Only just above the floor ($111M). EV-maker book (Rivian, Tesla, BYD, NIO) duplicates QCLN/LIT names.",
    "Rivian 4.8, Tesla 4.7, BYD 4.3, NIO 4.0, Li Auto 3.8", f"{B}/cleantech.md (Jul)")
add(CT, "Water & Waste Management", "PHO", True, "KEEP", "",
    "Passes all checks. US water equipment, testing and utilities.",
    "Roper 8.3, Ecolab 8.2, Ferguson 7.0, Waters 6.9, IDEXX 6.6", f"{X}")
add(CT, "Water & Waste Management", "EVX", True, "KEEP-EXCEPTION", "",
    "$98.7M, i.e. $1.3M under the floor; fails 1 Cr. It is the only waste / environmental-services fund: FIW is "
    "water-only and CGW adds waste only via Veolia (~4%). No closure announced (VanEck did a 5:1 forward split). "
    "Kept as an exception because the Waste half of the sub-theme has no >= $100M alternative. "
    "Exit trigger: closure notice or AUM < $75M.",
    "Waste Mgmt 8.1, Ecolab 8.0, Waste Connections 7.2, Republic Services 6.4, Xylem 6.0", f"{X}; closure check {W}")
add(CT, "Water & Waste Management", "FIW", False, "NOT RECOMMENDED", "",
    "$1.9B and liquid, but 7 of its top-10 names are PHO names (~30% of the fund) and it has no waste exposure. "
    "Adds cost without a distinct role.",
    "IDEXX 4.8, Veralto 4.5, Agilent 4.3, Ferguson 4.3, Roper 4.2", f"{W} (24-Nov)")
add(CT, "Water & Waste Management", "CGW", False, "OPTIONAL", "",
    "$1.05B, passes 1 Cr. Adds non-US water (UK, Brazil, Europe) and Veolia, but ~39% is regulated water utilities "
    "(bond-like). Use only if the team wants a global-water tilt next to US-only PHO.",
    "American Water 9.2, Xylem 7.2, Veralto 7.1, United Utilities 6.3, Essential Utilities 6.0", f"{W} (27-Nov)")
add(CT, "Sustainable agriculture & AgriTech", "KROP", True, "REPLACE", "MOO",
    "$13-14M AUM, fails 1 Cr (30D median ~$0.07M/day; worst-day impact ~3,180% of a 1 Cr order). Not 'absolutely "
    "necessary': MOO holds ~42% of KROP by weight (Deere, Corteva, Nutrien, Kubota, Bayer). No closure announced.",
    "Deere 13.5, Corteva 12.5, Kubota 11.1, Nutrien 10.8, Bayer 5.3", f"{X}; closure check {W}")
add(CT, "Sustainable agriculture & AgriTech", "MOO", False, "ADD", "",
    "Replacement for KROP: $1.0B, passes 1 Cr (~$11M/day). Carries KROP's core precision-ag and crop-science names. "
    "Purity trade-off: also holds animal health (Zoetis), food processors (ADM, Tyson) and fertiliser (CF, Mosaic); "
    "consider wording the sub-theme as 'Sustainable agriculture & agribusiness'.",
    "Corteva 9.1, Bayer 8.7, Deere 8.1, Nutrien 6.6, Zoetis 5.4", f"{X} (30-Jul)")
add(CT, "Grid & electrification infrastructure", "GRID", False, "DECLINED", "",
    "Team decision (30-Nov-2026): not added; grid equipment (Eaton, Schneider, ABB, Johnson Controls, Quanta) is not "
    "seen as a clean-technology fit for this smallcase. It is also 22% of Global AI - Power & Data Centre Layer "
    "(SCUSNM_0005), so adding it would have lifted Cleantech's overlap with that smallcase from ~3% to ~12%. Review "
    "case for adding: proposed new sub-theme (electrification needs transmission and switchgear whichever generation "
    "technology wins), #2 anchor in the July basket research, $9.9B.",
    "Eaton 8.5, Schneider 8.2, Johnson Controls 8.1, ABB 8.1, Quanta 7.7", f"{B}/cleantech.md (10-Jul)")
add(CT, "Grid & electrification infrastructure", "VOLT", False, "NOT RECOMMENDED", "",
    "Active fund; ~34% utilities, ~9% gas pipelines and a 2.5% private Anthropic SPV position. Not a clean grid play.",
    "Amphenol 6.5, Bel Fuse 6.4, NextEra 6.2, AEP 5.9, Quanta 5.7", f"{W} (25-Nov)")
add(CT, "Grid & electrification infrastructure", "ZAP", False, "NOT RECOMMENDED", "",
    "Top 10 are all regulated utilities (~64% of visible book); equipment only ~16%.",
    "Duke 4.4, ConEd 4.4, NextEra 4.4, Dominion 4.4, Exelon 4.4", f"{W} (25-Nov)")
add(CT, "Critical / transition minerals", "REMX", False, "OPTIONAL", "",
    "Eligible ($1.15B). Rare earths + lithium, but >= 30% China-listed and ~35% lithium (ALB, SQM, PLS, Ganfeng = "
    "LIT overlap). Also 26% of Global AI - Chip & Hardware Layer. Not proposed: mining beta, not clean technology.",
    "Albemarle 8.9, SQM 8.8, Lynas 8.0, China Northern RE 7.8, MP Materials 7.3", f"{W} (26-Nov)")
add(CT, "Critical / transition minerals", "COPX", False, "NOT RECOMMENDED", "",
    "Pure copper-miner beta; already held in two other Windmill smallcases (AI Chip & Hardware, Commodity Rotation).",
    "Hudbay 5.6, BHP 5.2, Teck 5.2, First Quantum 5.1, Southern Copper 5.0", "wm-research combined_constituents_latest.csv (27-Sep)")
add(CT, "Carbon markets", "KRBN", False, "NOT RECOMMENDED", "",
    "$128M but holds carbon futures plus cash and short-duration debt, no equities; fails 1 Cr. The working file "
    "already parked it as a separate overlay.",
    "Ultra-short bond fund 49.7, GS Finance note 26.9, carbon futures 15.6, cash 8.5", "wm-research combined_constituents_latest.csv (27-Sep)")

# ---------------------------------------------------------------- CYBER & QUANTUM
add(CQ, "Cybersecurity", "CIBR", True, "KEEP", "",
    "Core anchor; $17.2B, deepest liquidity in the three smallcases.",
    "Palo Alto 9.1, Fortinet 9.0, CrowdStrike 8.2, Cisco 7.4, Broadcom 6.8", f"{X}")
add(CQ, "Cybersecurity", "BUG", True, "KEEP", "",
    "Pure-play sleeve (>= 50% cyber revenue screen excludes Cisco/Broadcom). Passes all checks. Overlap with CIBR is "
    "47.9% (full books), just under the 50% redundancy line: keep, but treat CIBR + BUG as one risk bucket when "
    "weighting and drop BUG if the overlap crosses 50% at the next review.",
    "Okta 7.7, Fortinet 7.7, Palo Alto 7.5, CrowdStrike 6.9, Tenable 5.9", f"{B}/cyber_quantum.md (10-Jul)")
add(CQ, "Cybersecurity", "HACK", False, "NOT RECOMMENDED", "",
    "Return correlation 0.97 with CIBR (July study); also carries defence primes. Duplicates the anchor.",
    "Broadcom 6.1, Palo Alto 6.1, Cisco 5.8, Fortinet 5.3, CrowdStrike 5.2", f"{B}/cyber_quantum.md (13-Jul)")
add(CQ, "Cybersecurity", "IHAK", False, "NOT RECOMMENDED", "",
    "Correlation 0.96 with CIBR and 0.95 with BUG; replaced by BUG in the live portfolio already.",
    "Tenable 5.2, Qualys 5.1, Varonis 5.1, Okta 4.6, BlackBerry 4.4", f"{B}/cyber_quantum.md (8-Jul)")
add(CQ, "Cybersecurity", "WCBR", False, "NOT RECOMMENDED", "",
    "$254M, pure-play mid-cap security book, return correlation 0.95 with BUG. Moved from Optional after the overlap "
    "step: 70.4% of WCBR is already in BUG and 46.7% in CIBR (full books), so it adds almost nothing.",
    "Zscaler 7.2, Netskope 7.0, SentinelOne 6.3, Tenable 5.5, CrowdStrike 5.1", f"{W} (27-Nov)")
add(CQ, "Quantum computing", "WQTM", True, "KEEP", "",
    "Concentrated quantum pure-play (Quantinuum, D-Wave, Rigetti, IonQ). Now passes 1 Cr ($243M).",
    "Quantinuum 6.7, D-Wave 5.0, Rigetti 4.8, IonQ 4.2, IBM 4.0", f"{X}")
add(CQ, "Quantum computing", "QTUM", False, "DECLINED", "",
    "Team decision (30-Nov-2026): not added. QTUM tracks the BlueStar Quantum Computing & Machine Learning index and "
    "only ~23% of its 91 holdings are quantum (8.4% pure plays, 15.0% large companies with quantum programs) plus 3.2% "
    "cyber; ~73% is semiconductors (37.6%), AI/cloud software and IT services (21.2%), defence (6.9%), telecom and "
    "other. Review case for adding: $4.2B, 0.40%, ~$44M/day, broad equal-weight complement to WQTM, quantum anchor in "
    "the July basket research.",
    "Horizon Quantum 2.5, Arqit 1.8, Quantinuum 1.5, Astera Labs 1.4, Cloudflare 1.4", f"{B}/etf_constituents_to_80pct.md (9-Jul)")
add(CQ, "Defence & national-security tech", "SHLD", False, "NOT RECOMMENDED", "",
    "Tested as a new sub-theme. ~84% of top-10 weight is aerospace and weapons primes (Lockheed, RTX, GD, Northrop); "
    "only Palantir is software. Adds defence-budget exposure, not cyber.",
    "Palantir 10.7, Lockheed 10.1, RTX 9.9, General Dynamics 9.4, Northrop 8.9", f"{W} (25-Nov)")

# ---------------------------------------------------------------- NUCLEAR
add(NU, "Uranium miners & physical fuel", "URNM", True, "KEEP", "",
    "Team decision (01-Dec-2026): no change to Nuclear, URNM stays. Passes every rule ($1.5B, ~$33M/day) and carries "
    "the largest physical-uranium sleeve (Sprott Physical Uranium 19.0%). Review had proposed swapping it for URA, "
    "which holds 58.6% of URNM by weight on full books.",
    "Cameco 19.9, Sprott Physical Uranium 13.8, NexGen 12.2, Denison 5.3, Kazatomprom 4.9", f"{X}")
add(NU, "Uranium miners & physical fuel", "URNJ", True, "KEEP", "",
    "Junior-miner sleeve named in the description ('smaller developers'). Passes all checks ($233M). Overlap step: "
    "URNJ shares >= 47% with URNM (return correlation 0.97 in July), so URNJ + URNM should be weighted as one "
    "uranium-miner group.",
    "Denison 12.9, Paladin 11.6, NexGen 11.5, Energy Fuels 10.5, IsoEnergy 4.7", f"{B}/nuclear_renaissance.md (9-Jul)")
add(NU, "Uranium miners & physical fuel", "URA", False, "DECLINED", "",
    "Team decision (01-Dec-2026): not added, no change to Nuclear. Review case for adding: $3.9B, deepest liquidity "
    "in the theme (~$159M/day), broadest uranium fund (miners + physical + reactor/SMR names such as Oklo), #1 anchor "
    "in the July basket research; proposed as a replacement for URNM (58.6% overlap).",
    "Cameco 23.3, NexGen 6.3, Oklo 6.3, UEC 5.5, Sprott Physical Uranium 5.3", f"{B}/etf_constituents_to_80pct.md (14-Jul)")
add(NU, "Diversified nuclear value chain", "NLR", True, "KEEP", "",
    "Utility / operator ballast; holds the listed SMR developers (Oklo, NuScale, X-Energy, Nano Nuclear ~14%). "
    "Also 12% of Global AI - Power & Data Centre Layer.",
    "Constellation 8.6, Cameco 8.4, PSEG 7.1, BWXT 7.0, Fortum 5.4", f"{X}")
add(NU, "Diversified nuclear value chain", "NUKZ", True, "KEEP", "",
    "Passes all checks. Its index has an explicit advanced-reactor/SMR bucket (cap 30%) holding GE Vernova (BWRX-300), "
    "Rolls-Royce (UK SMR), Oklo and Terra Innovatum.",
    "Cameco 8.5, GE Vernova 4.1, Samsung C&T 3.5, Rolls-Royce 3.5, Talen 3.5", f"{X}")
add(NU, "Small Modular Reactors", "SMRF", True, "KEEP-EXCEPTION", "",
    "Team decision (01-Dec-2026): kept, no change to Nuclear. Kept by team call, not by the exception test: the review "
    "had proposed removal because AUM is $11-12M after 9 months, it fails 1 Cr (30D median ~$0.11M/day; worst-day "
    "impact ~282%), it has a ~25% non-nuclear AI/tech sleeve, and NLR already holds >= 51% of it. No closure announced. "
    "Exit trigger: closure notice or AUM below $10M.",
    "GE Vernova 4.6, BWXT 4.3, Kazatomprom 3.9, Cameco 3.9, CGN Power 3.8", f"{B}/nuclear_renaissance.md (10-Jul); closure check {W}")
add(NU, "AI / data-centre power demand", "AIPO", False, "NOT RECOMMENDED", "",
    "Tested as a new sub-theme. Only ~10% nuclear (Constellation, Cameco, Vistra, BWXT); ~42% grid equipment and "
    "~15% chips / mega-cap tech. Fits the AI Power smallcase, not Nuclear.",
    "Quanta 10.0, Eaton 8.5, GE Vernova 8.3, Vertiv 6.2, Alphabet 4.6", f"{W} (25-Nov)")
add(NU, "AI / data-centre power demand", "POWR", False, "NOT RECOMMENDED", "",
    "Broad US power supply (utilities, equipment, gas producers); nuclear ~5%; no AI exposure.",
    "NextEra 6.5, Quanta 5.9, Eaton 5.0, GE Vernova 4.9, EQT 4.8", f"{W} (27-Nov)")

# ---------------------------------------------------------------- OVERLAP STEP (30-Nov-2026, scripts/05_overlap.py)
OVERLAP_RULES = [
    ("Very high", ">= 50%", "Redundant: keep one of the two (better liquidity, breadth or sub-theme fit)."),
    ("High", "30-50%", "Keep both only if each has a distinct sub-theme role; treat as one risk bucket when weighting."),
    ("Moderate", "15-30%", "Acceptable; note the shared names."),
    ("Low", "< 15%", "Distinct exposure."),
]
OVERLAP_VERDICT = {
    CT: ["Final list (team decision 30-Nov-2026): the current 8 with MOO replacing KROP. No pair in the final list reaches "
         "30%; the highest are PHO-EVX (22%: Ecolab, Veralto, Xylem) and QCLN-TAN (>= 19%: First Solar, Nextpower, Enphase).",
         "MOO holds >= 39% of KROP (July full book 42%: Deere, Nutrien, Bayer, Kubota, Vylor), which confirms MOO as the replacement.",
         "ICLN was not added because it overlaps TAN (>= 23%, July 34%) and QCLN (>= 21%, July 26%) through the same solar and "
         "fuel-cell leaders. GRID was not added as not a cleantech fit (it is also 22% of the AI Power & Data Centre smallcase). "
         "CGW would add a third water fund overlapping PHO by >= 27% (July 34%), so it stays optional."],
    CQ: ["Final list (team decision 30-Nov-2026): no change, CIBR, BUG and WQTM. CIBR-BUG overlap is 47.9% on full books, "
         "just under the 50% line: keep both but weight them as one cyber bucket.",
         "QTUM was not added: only ~23% of it is quantum and ~73% is semiconductors, AI/cloud software, defence and telecom. "
         "Its overlap with WQTM is >= 23% (July full book 32%), mostly large-cap tech (Microsoft, NEC, NTT, Hitachi, Fujitsu).",
         "WCBR is not recommended: 70% of it is already in BUG. HACK (66% in BUG, 56% in CIBR) and IHAK (57-63% in BUG) "
         "confirm the July correlation finding."],
    NU: ["Final list (team decision 01-Dec-2026): no change, URNM, URNJ, NUKZ, NLR and SMRF. URA was not added.",
         "Two pairs need to be weighted as groups: NLR-SMRF (>= 51%: CGN Power, NexGen, BWXT, Kazatomprom, Cameco) and "
         "URNM-URNJ (>= 47%: NexGen, CGN Mining, Denison, Paladin). URNM-NLR is 39%.",
         "For reference, the review's tested alternative (URA replacing URNM, SMRF removed) had the lowest overlap "
         "(19% average between pairs against 25% for the current five)."],
}

# ---------------------------------------------------------------- $1M TURNOVER CHECK (30-Nov-2026, scripts/06_turnover_liquidity.py)
# Team rule from wm_utils .../turnover_liquidity (CollateAll): >= 90% of days liquid (day > $4M), $1M <= 20% of mean
# turnover, $1M <= 50% of the worst day. Reported here; NOT yet used to change any call (team decision).
LIQ1M_RULES = [
    ("Consistency", "≥ 90% of days", "A day is liquid when $1M is under 25% of that day's turnover (day trades more than $4M)."),
    ("Average day", "≤ 20%", "$1M as % of mean daily turnover (mean above $5M)."),
    ("Worst day", "≤ 50%", "$1M as % of the lowest-turnover day (worst day above $2M)."),
]
# what a failing fund in the proposed lists means, and whether a passing fund covers the same exposure
LIQ1M_NOTE = {
    "QCLN": "Fails on days (65%) and worst day; ~$5M/day mean. Passes the 1 Cr test, so this is new. ICLN (passes, $105M/day) "
            "covers the same clean core but was not added (team call); PBW also passes but clusters with QCLN.",
    "FAN": "~$1M/day. No wind fund passes.",
    "HYDR": "~$1.5M/day. No hydrogen fund passes; fuel-cell exposure would come only through QCLN (Bloom, Plug).",
    "PHO": "Fails on days only (55%); average-day and worst-day pass. No water fund passes (FIW 64% of days, CGW 0%).",
    "EVX": "~$0.3M/day. No waste / environmental-services fund passes.",
    "WQTM": "Fails on days only (74%); average-day and worst-day pass. It is the only quantum fund in the final list.",
    "NUKZ": "Fails on days only (79%); worst day 49.5%, just inside the line. NLR and URA pass and cover the value chain.",
}

# Relevant but blocked: tradable on Tickertape, NOT fractionable (so outside the universe rule)
BLOCKED = [
    ("PIO", "Invesco Global Water ETF", "Water & Waste", "Global water; would complement PHO"),
    ("VEGI", "iShares MSCI Global Agriculture Producers ETF", "Sustainable agriculture", "Passes 1 Cr; agri producers"),
    ("FITE", "SPDR S&P Kensho Future Security ETF", "Cybersecurity / defence tech", "Cyber + defence tech blend"),
    ("ELFY", "ALPS Electrification Infrastructure ETF", "Grid & electrification", "Alternative to GRID"),
    ("SMOG", "VanEck Low Carbon Energy ETF", "Diversified clean core", "Utility-led global clean energy"),
    ("KCCA", "KraneShares California Carbon Allowance ETF", "Carbon markets", "Futures-based"),
    ("YNOT", "Horizon Digital Frontier ETF", "Quantum (label only)", "Actually broad mega-cap tech; not quantum"),
]
