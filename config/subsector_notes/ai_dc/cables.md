# AI & DC sub-sector note: cables (DC lens)

Base note: config/subsector_notes/infra/cables_wires.md

Status: draft for S1 approval. All other sections are in the base note. Lasting note, no weights. Judgements marked (proposed). Scope: `config/sectors/ai_dc.yaml` layers.cables.

Members here: KEI (held), POLYCAB, APARINDS, DIACABS.

## DC lens
**Theme fit and DC share as a KPI**
- KPI: named DC orders (value, customer, date) and the EHV/specialty cable share (ai_dc.yaml cables.kpis). Default tier is medium only with named DC orders; otherwise low (ai_dc.yaml nudge).
- Cables go into DCs but are rarely disclosed as DC revenue. KEI names DCs as a demand area with no value; Polycab says DC growth in India is "yet to pick up meaningfully" (MOSL, 19-Nov-26); APAR quantifies about Rs 1,000 cr of DC orders (LEARN_ai_dc_analysis.md section 5.6). KEI's profile template fit is "fits" as a cables company (profile KEI), with no DC figure.

**DC-specific red flags**
- A DC tier given on narrative alone, with no dated order.
- A DC order quoted at copper-inclusive value: strip copper before reading margin or growth (proposed).
- Treating a cables-cycle fall as a DC fall: KEI fell 17.8% vs peers -8.1% here and -14.1% in Infra (LEARN section 6).

**Valuation adjustment (proposed):** none. Use the Infra method (commodity_converter default: EV/EBITDA, see base note). Do not add a DC premium without a DC order figure. DC-subset peer range (d), market cap 2-Dec-26: EV/EBITDA TTM 23.58x-122.71x, n=4 (APARINDS, KEI, POLYCAB, DIACABS); P/E LTM 34.15x-76.88x, n=4. Source `valuation_metrics.csv`. Historical: no history yet.

**Hypothesis template:** "[Company]'s DC exposure is [named orders / share]. Without a DC number it is a cables-cycle holding, and its theme fit depends on a dated DC order each half." (LEARN section 5.6)

**Macro to add:** DC MW additions (JLL/CBRE/Colliers); LME copper (London Metal Exchange).

**What changed this quarter:** Dec-26 setup quarter. KEI -17.8% (cables sub-sector plus a margin miss, LEARN section 6, 17-Sep to 3-Dec).
