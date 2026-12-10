"""Canonical security key so the same company matches across issuer files and stockanalysis.

Global X uses Bloomberg tickers ("CCJ US", "CCO CN"), First Trust uses local codes ("ABBN.SW"), stockanalysis uses
"TSX:NXE" / "LON:KAP" or blank. Ticker formats do not line up across sources, so the key is the normalised company name,
with an explicit alias table for names that differ between sources (checked by hand on 30-Nov-2026).
"""
import re
import unicodedata

SUFFIX = r"\b(INCORPORATED|INC|CORPORATION|CORP|COMPANY|CO|LIMITED|LTD|PLC|SA|SE|AG|NV|N V|AB|ASA|A S|AS|OYJ|SPA|S P A|BHD|" \
         r"HOLDINGS?|GROUP|THE|CLASS [A-Z]|CL [A-Z]|ORD|ORDINARY|SHS|SHARES|ADR|SPONSORED|REG|JSC|PJSC|KGAA|TBK|PT|" \
         r"CO LTD|L P|LP|NPV|UNITS?|COMMON STOCK|COM|NEW|THE)\b"

# normalised-name -> canonical key (both sides already passed through norm())
ALIAS = {
    "CAMECO": "CAMECO", "CAMECO CO": "CAMECO",
    "NATIONAL ATOMIC KAZATOMPROM": "KAZATOMPROM", "NAC KAZATOMPROM": "KAZATOMPROM", "KAZATOMPROM": "KAZATOMPROM",
    "NATL ATOMIC CO KAZATOMPROM": "KAZATOMPROM", "NATIONAL ATOMIC COMPANY KAZATOMPROM": "KAZATOMPROM",
    "SPROTT PHYSICAL URANIUM TRUST": "SPROTT PHYSICAL URANIUM TRUST", "SPROTT PHYSICAL URANIUM TR": "SPROTT PHYSICAL URANIUM TRUST",
    "SPROTT PHYSICAL URANIUM TRUST UNITS": "SPROTT PHYSICAL URANIUM TRUST",
    "YELLOW CAKE": "YELLOW CAKE",
    "ALPHABET": "ALPHABET", "META PLATFORMS": "META PLATFORMS",
    "TAIWAN SEMICONDUCTOR MANUFACTURING": "TSMC", "TAIWAN SEMICONDUCTOR MFG": "TSMC", "TSMC": "TSMC",
    "INTERNATIONAL BUSINESS MACHINES": "IBM", "IBM": "IBM",
    "CROWDSTRIKE": "CROWDSTRIKE", "PALO ALTO NETWORKS": "PALO ALTO NETWORKS",
    "CHECK POINT SOFTWARE TECHNOLOGIES": "CHECK POINT", "CHECK POINT SOFTWARE TECH": "CHECK POINT",
    "CONSTELLATION ENERGY": "CONSTELLATION ENERGY", "VISTRA": "VISTRA",
    "NEXGEN ENERGY": "NEXGEN ENERGY", "DENISON MINES": "DENISON MINES", "PALADIN ENERGY": "PALADIN ENERGY",
    "ENERGY FUELS": "ENERGY FUELS", "URANIUM ENERGY": "URANIUM ENERGY", "CENTRUS ENERGY": "CENTRUS ENERGY",
    "BWX TECHNOLOGIES": "BWX TECHNOLOGIES", "OKLO": "OKLO", "NUSCALE POWER": "NUSCALE POWER", "NANO NUCLEAR ENERGY": "NANO NUCLEAR",
    "FIRST SOLAR": "FIRST SOLAR", "ENPHASE ENERGY": "ENPHASE ENERGY", "BLOOM ENERGY": "BLOOM ENERGY",
    "VESTAS WIND SYSTEMS": "VESTAS", "VESTAS WIND SYSTEM": "VESTAS",
    "IBERDROLA": "IBERDROLA", "NEXTERA ENERGY": "NEXTERA ENERGY",
    "SAMSUNG SDI": "SAMSUNG SDI", "CONTEMPORARY AMPEREX TECHNOLOGY": "CATL", "CONTEMPORARY AMPEREX TECHN": "CATL",
    "ALBEMARLE": "ALBEMARLE", "TESLA": "TESLA", "BYD": "BYD", "BYD H": "BYD",
    "ASTRAZENECA": "ASTRAZENECA", "DEERE": "DEERE", "NUTRIEN": "NUTRIEN", "CORTEVA": "CORTEVA",
    "ZOETIS": "ZOETIS", "ARCHER DANIELS MIDLAND": "ARCHER DANIELS MIDLAND", "ARCHER-DANIELS-MIDLAND": "ARCHER DANIELS MIDLAND",
    "IONQ": "IONQ", "RIGETTI COMPUTING": "RIGETTI", "D WAVE QUANTUM": "D WAVE", "QUANTUM COMPUTING": "QUANTUM COMPUTING INC",
    "HONEYWELL INTERNATIONAL": "HONEYWELL",
    "BAYER AKTIENGESELLSCHAFT": "BAYER",
    "EDP ENERGIAS DE PORTUGAL": "EDP", "EDP": "EDP",
    "ENERGISA": "ENERGISA", "EQUATORIAL ENERGIA": "EQUATORIAL", "EQUATORIAL": "EQUATORIAL",
    "GANFENG LITHIUM L A": "GANFENG LITHIUM", "GANFENG LITHIUM": "GANFENG LITHIUM",
    "KEPCO ENGINEERING AND CONSTRUC": "KEPCO E AND C", "KEPCO ENGINEERING AND CONSTRUCTION": "KEPCO E AND C",
    "SOCIEDAD QUIMICA Y MINERA DE CHILE": "SQM",
}

# cash, currency and accrual lines: shown in the holdings table, never counted as overlap
NON_SECURITY = re.compile(r"^(CASH|OTHER PAYABLE.*|.*DOLLARS?|EURO|JAPANESE YEN|POUND STERLING|CHINESE YUAN.*|"
                          r".*CURRENCY.*|.*MONEY MARKET.*|.*TREASURY.*|NET OTHER ASSETS.*)$")


def is_security(k: str) -> bool:
    return bool(k) and not NON_SECURITY.match(k)


def norm(name: str) -> str:
    s = unicodedata.normalize("NFKD", name or "").encode("ascii", "ignore").decode()
    s = s.upper().replace("&", " AND ")
    s = re.sub(r"\bS\s*\.?\s*A\b\.?", " ", s)
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"[^A-Z0-9 ]+", " ", s)
    for _ in range(3):
        s = re.sub(SUFFIX, " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def key(name: str) -> str:
    n = norm(name)
    if n in ALIAS:
        return ALIAS[n]
    for a, k in ALIAS.items():          # prefix aliases, e.g. "CAMECO CORP COM NPV" -> CAMECO
        if len(a) >= 6 and n.startswith(a + " "):
            return k
    return n
