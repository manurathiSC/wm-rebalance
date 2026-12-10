# Infra lead triage, second pass: resolve_infra (cycle 2026Q4, results quarter Q2FY27)

Segment split could not be fully settled for any of the 5 leads. finlens `get_presentation_data` fails with a 401 (embedding key); `get_source_data` ppt returned not_available for Q2FY27 and Q1FY27 for all five. Only concall summaries (Q2FY27; none for GMRP&UI) and annual fundamentals were reachable. `search_across_sources` was not tried (known to fail).

| Ticker | Name | Rank | Verdict | Sub-sector | Reason | Number relied on (source) | What settles it |
|---|---|---|---|---|---|---|---|
| GRASIM | Grasim Industries | 44 | unsure | cement | No cement revenue or EBITDA figure found; cannot show it is the largest segment. | Consolidated revenue Rs 50,105 cr, Birla Opus Rs 1,337 cr; cement share not disclosed (concall Q2FY27) | Q2FY27 results release segment note (cement vs fibres vs chemicals vs financial services) |
| ADANIENT | Adani Enterprises | 25 | unsure | ports_airports | Airports are 27.4% of H1 EBITDA, not a majority; other segments not split out. | Airports H1FY27 EBITDA Rs 3,275 cr / total Rs 11,958 cr = 27.4% (concall Q2FY27) | Q2FY27 investor presentation segment EBITDA table (IRM, new energy, airports, roads, data centre) |
| GMRP&UI | GMR Power and Urban Infra | 719 | unsure | none | No Q2FY27 or Q1FY27 concall or PPT in finlens; segment split not found. | FY26 revenue Rs 7,332 cr, operating profit Rs 1,919 cr (fundamentals); no segment split | Q2FY27 results release segment note (power, smart meter, roads, EPC) |
| RITES | RITES Ltd | 635 | unsure | rail_govt | Consultancy / turnkey / leasing / export shares not found; MF holding check fails (2.34 vs 2.5). | EBITDA margin 22%, PAT margin 17% (concall Q2FY27); FY26 revenue Rs 2,415 cr; no segment revenue | Q2FY27 results release segment revenue and client mix |
| WAAREERTL | Waaree Renewable Technologies | 669 | unsure (lean epc) | epc | Management calls solar EPC the core engine; EPC+BESS order book Rs 3,300 cr; power-sale revenue not disclosed. | 456 MW executed in Q2FY27; order book about Rs 3,300 cr (concall Q2FY27); FY26 revenue Rs 3,331 cr | Q2FY27 results release segment note (EPC contracts vs power sale) |

not_relevant / excluded: none.
