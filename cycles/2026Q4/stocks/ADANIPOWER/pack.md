# ADANIPOWER: evidence pack, Q2FY27 (cycle 2026Q4; verbatim extracts, no synthesis)

**Gaps this cycle:** ppt_s3 (filled from screener.in PDF (raw text))

**Adani Power Ltd**. Built 2026-12-13 by `rebal.py packs` from frozen files in `cycles/2026Q4/stocks/ADANIPOWER/`.

- **infra** (SCTR_0005): universe; sub-sector **power_generation** (from universe.csv)

## A. Stock profile (how to judge this stock; lasting; verbatim from `config/stock_profiles/ADANIPOWER.yaml`)

Profile status: **approved** (approved 2026-12-13); valuation section status: **approved**. Use `kpis` for what to mark, `guidance` for the company's own targets, `company_leads_with` for what the company stresses, `break_signals` for the triggers, `valuation` for how to value it. A profile fact is a pointer to a document page, not a KPI value: numbers on the card come from section B.
**Values in this profile are the settled ones. Don't reopen a conflict the profile resolved.**

```yaml
ticker: ADANIPOWER
status: approved
approved_on: 2026-12-13
approved_by: manager (review sheet)
built_on: 2026-12-10
sources_used:
  - {path: "cycles/2026Q4/stocks/ADANIPOWER/screener/Q2FY27/ppt_Nov_2026.txt", kind: deck, period: "Q2 FY27 / H1 FY27 (USD basis)", doc_date: 2026-11-17}
  - {path: "cycles/2026Q4/stocks/ADANIPOWER/concall/Q2FY27/OverallSummary_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9f3.txt", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-30}
  - {path: "cycles/2026Q4/stocks/ADANIPOWER/concall/Q2FY27/Pos_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9f3.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-30}
  - {path: "cycles/2026Q4/stocks/ADANIPOWER/concall/Q2FY27/Neg_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9f3.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-30}
  - {path: "cycles/2026Q4/stocks/ADANIPOWER/concall/Q2FY27/Plan_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9f3.json", kind: concall_summary, period: "Q2 FY27", doc_date: 2026-10-30}
business_type: contracted_cash_flow
template_fit: partly_fits
template_fit_reason: "About 95% of operating capacity sells under long-term or medium-term PPAs with a two-part availability tariff, which fits contracted_cash_flow. About 5% sells short-term. Commercial coal mining (four mines, 14 MTPA), nuclear and Bhutan hydro are not in the label."
template_fit_source: "deck p.22 (95% PPA, 5% short-term); deck p.21; deck p.17 (mining)"
segments:
  - {name: "Thermal power generation, operating fleet", what_it_does: "Coal-fired IPP fleet, 18,330 MW operating incl. 40 MWp Bitta solar; India's largest private thermal IPP per deck", share: "not_in_document", base: "n/a (single business; no revenue split in pack)", source: "deck p.8, p.9, p.12 n.1"}
  - {name: "Organic thermal (within thermal power generation)", what_it_does: "10,840 MW built by APL", share: "not_in_document", base: "n/a", source: "deck p.12"}
  - {name: "Inorganic thermal (within thermal power generation)", what_it_does: "7,450 MW of acquired stressed assets, turned around (3,080 MW recent additions plus 4,370 MW earlier)", share: "not_in_document", base: "n/a", source: "deck p.13"}
  - {name: "Locked-in pipeline, organic (under development)", what_it_does: "13 projects, 23,720 MW; 14,640 MW under PPAs; 22.4 GW BTG ordered; land 100%", share: "0% of revenue today", base: "n/a", source: "deck p.8, p.18, p.21"}
  - {name: "Moxie Power Generation, 49% stake (SPV owning the 1,200 MW Mutiara plant, Tamil Nadu)", what_it_does: "APL holds 49%; the other 51% is held by the acquiring consortium", share: "not_in_document", base: "n/a", source: "deck p.13 n.1; deck p.34 n.2"}
  - {name: "Mahan Energen Ltd, subsidiary (94.43%)", what_it_does: "Subsidiary housing the Mahan plant: 1,200 MW operating (PPA tie-up 76%), acquired Mar-22 at USD 330 Mn, 3,200 MW more under development (target 4,400 MW by 2030); EBITDA USD 36 Mn in Q2 FY27 and USD 852 Mn since acquisition (column-to-plant mapping on deck p.14 inferred from 1,200 MW and the 4,400 MW target = 1,200 + 3,200, uncertain)", share: "not_in_document (no share of revenue given)", base: "USD, APL; 94.43% held", source: "deck p.8 legend; deck p.13 (Mahan 1,200 MW, PPA 76%); deck p.14"}
  - {name: "Coal mining, four mines, 14 MTPA in development", what_it_does: "Entry into commercial mining for APL's captive fuel; handles about 74 MTPA coal and 22 MTPA fly ash across logistics", share: "not_in_document", base: "n/a", source: "deck p.17; deck p.21"}
  - {name: "Adani Atomic Energy Ltd, wholly owned (nuclear)", what_it_does: "Nuclear power: target 10 GW by 2035; sites identified; draft rules out for comment, notification expected soon", share: "0% (no revenue yet in pack)", base: "n/a", source: "deck p.25; concall: Plan_ADANIPOWER_Q2FY27 (nuclear bullet)"}
  - {name: "Bhutan hydro, Wangchhu and Chamkarchhu SPVs with Druk Green Power", what_it_does: "1,340 MW combined; APL 49% and DGPC 51%; MoU for 5,000 MW; one of the two is a new 770 MW JV", share: "0% (no revenue yet in pack)", base: "n/a", source: "deck p.25; concall: Pos_ADANIPOWER_Q2FY27 (hydro bullet)"}
company_leads_with:
  - {fact: "Q2 FY27 reported PAT INR 7,019 cr, +141.5% YoY; Q2 sales volume 26.4 BU (+11.5%); Q2 PLF 70.1% (62.8% a year earlier)", period: "Q2 FY27", base: "not stated in concall", source: "concall: Pos_ADANIPOWER_Q2FY27 bullet 1"}
  - {fact: "Peak debt expected about INR 1 lakh crore by FY30 or FY31 against net debt of about INR 45,000 cr now (+122% (d) 1,00,000 / 45,000 = 2.22x); leverage could nearly double during the expansion", period: "FY30-FY31 (forecast)", base: "not stated in concall", source: "concall: Plan_ADANIPOWER_Q2FY27 (peak debt bullet)"}
  - {fact: "Fuel cost Q2 FY27 INR 10,229 cr, +41.8% YoY; H1 INR 19,769 cr, +36%; landed imported coal cost up about 50% (management estimate); pass-through lag more than six months", period: "Q2 FY27 / H1 FY27", base: "not stated in concall", source: "concall: Neg_ADANIPOWER_Q2FY27 'Rising Fuel Cost Pressure'"}
  - {fact: "Revenue reversal of Rs 19.7 bn (INR 1,970 cr) on the Haryana DISCOM alternate coal compensation claim (about 28% of Q2 reported PAT INR 7,019 cr (d) 1,970 / 7,019); reversed amount is 50% of the total claim; will be booked again only once the dispute is resolved", period: "Q2 FY27", base: "not stated in concall", source: "concall: Neg_ADANIPOWER_Q2FY27 'Uncertainty Over Disputed Revenue Recognition'; Plan_ADANIPOWER_Q2FY27 (Haryana bullet); Pos_ADANIPOWER_Q2FY27 bullet 1 (PAT)"}
  - {fact: "62% of the 24 GW upcoming thermal pipeline now under long-term PPAs; new 25-year PPA for 1,320 MW from Uttarakhand (Korba-II); 14,640 MW of PPAs against 23,720 MW locked-in", period: "Sep-26", base: "APL pipeline", source: "concall: Pos_ADANIPOWER_Q2FY27 'Rising Contracted Revenue Visibility'; deck p.18 (d) 14,640 / 23,720 = 62%"}
  - {fact: "Korba Phase-II first 660 MW unit grid-synchronised; Mahan Phase-II (1,600 MW) commercial operation targeted early FY28; organic projects on schedule", period: "Q2 FY27 (as of call)", base: "APL", source: "concall: Pos_ADANIPOWER_Q2FY27 'Expansion Pipeline Advancing on Schedule'"}
  - {fact: "Net debt broadly flat at about INR 45,000 cr while gross debt rose to about INR 61,000 cr; AA to AA+ upgrade cited", period: "Q2 FY27", base: "not stated in concall", source: "concall: OverallSummary_ADANIPOWER_Q2FY27; Pos_ADANIPOWER_Q2FY27 'Balance Sheet Strength'"}
kpis:
  - {id: sales_volume, name_in_document: "Sales volume", unit: "BU", disclosed: yes, where: "concall Pos bullet 1; OverallSummary", kind: own, latest: {value: 26.4, period: "Q2 FY27", base: "not stated", source: "concall: Pos_ADANIPOWER_Q2FY27 bullet 1"}}
  - {id: plf, name_in_document: "Plant load factor", unit: "%", disclosed: yes, where: "deck p.31 (H1); concall Pos (Q2 70.1%)", kind: own, latest: {value: 74, period: "H1 FY27", base: "APL", source: "deck p.31"}}
  - {id: plant_availability, name_in_document: "Plant availability", unit: "%", disclosed: yes, where: "deck p.31 table; deck p.15", kind: own, latest: {value: 93, period: "H1 FY27", base: "APL", source: "deck p.31"}}
  - {id: ppa_realisation, name_in_document: "PPA realisation", unit: "Rs/kWh", disclosed: yes, where: "deck p.31", kind: own, latest: {value: 6.06, period: "H1 FY27", base: "APL", source: "deck p.31"}}
  - {id: merchant_realisation, name_in_document: "Merchant realisation", unit: "Rs/kWh", disclosed: yes, where: "deck p.31", kind: own, latest: {value: 7.12, period: "H1 FY27", base: "APL", source: "deck p.31"}}
  - {id: ebitda_margin, name_in_document: "EBITDA margin", unit: "%", disclosed: yes, where: "deck p.31; deck p.15 (FY26 continuing 40%)", kind: own, latest: {value: 44, period: "H1 FY27", base: "APL, USD basis", source: "deck p.31"}}
  - {id: net_debt_usd, name_in_document: "Net debt", unit: "USD Mn", disclosed: yes, where: "deck p.8, p.24", kind: own, latest: {value: 4820, period: "Sep-26", base: "APL", source: "deck p.24"}}
  - {id: net_debt_to_ebitda, name_in_document: "Net debt to continuing EBITDA", unit: "x", disclosed: yes, where: "deck p.24; deck p.8", kind: own, latest: {value: 1.91, period: "Sep-26 TTM", base: "APL, USD basis", source: "deck p.24"}}
  - {id: operating_capacity, name_in_document: "Installed (operating) capacity", unit: "MW", disclosed: yes, where: "deck p.8, p.12; effective capacity deck p.31 (18,150 MW)", kind: own, latest: {value: 18330, period: "Sep-26", base: "APL, includes 1,200 MW Mutiara of Moxie Power Generation (APL holds 49%, deck p.34 n.2) and 40 MWp Bitta solar", source: "deck p.12; deck p.34 n.2"}}
  - {id: locked_in_ppa_cover, name_in_document: "PPA tie-ups on locked-in capacity", unit: "%", disclosed: yes, where: "deck p.18 (computed); concall Pos", kind: own, latest: {value: 62, period: "Sep-26", base: "APL pipeline", source: "deck p.18 (d) 14,640 / 23,720 = 61.7%"}}
guidance:
  - {item: "Capacity target", status: given, value: "42,050 MW target excluding 3 GW at proposal stage; 45 GW including it by FY2031-32 (deck) / by 2032 (concall)", perimeter: "APL portfolio; the 3 GW is excluded from 42,050 (deck p.19 n.2)", source: "deck p.12, p.19 n.2, p.25; concall: Plan_ADANIPOWER_Q2FY27 (45 GW bullet)"}
  - {item: "Capex funding", status: given, value: "about INR 2 trillion for the 23.7 GW ongoing projects; mostly internal accruals, debt only to bridge gaps", perimeter: "APL organic expansion", source: "deck p.25; concall: Plan_ADANIPOWER_Q2FY27 (liquidity bullet)"}
  - {item: "Korba Phase-II unit timing", status: given, value: "unit 1 COD shortly; unit 2 Q4 FY27 (Pos) or around December (Plan)", perimeter: "Korba Phase-II", source: "concall: Pos_ADANIPOWER_Q2FY27; Plan_ADANIPOWER_Q2FY27"}
  - {item: "Mahan Phase-II commercial operation", status: given, value: "early FY28", perimeter: "perimeter not stated", source: "concall: Pos_ADANIPOWER_Q2FY27; Plan_ADANIPOWER_Q2FY27"}
  - {item: "Raipur third phase", status: given, value: "1,600 MW ultra-supercritical added; site capacity to 4,570 MW; second long-term PPA with Maharashtra DISCOM", perimeter: "Raipur site", source: "concall: Plan_ADANIPOWER_Q2FY27 (Raipur bullet); deck p.14 (4,570 MW by 2031)"}
  - {item: "Peak debt", status: given, value: "about INR 1 lakh crore by FY30 or FY31", perimeter: "perimeter not stated", source: "concall: Plan_ADANIPOWER_Q2FY27 (peak debt bullet)"}
  - {item: "Finance cost", status: given, value: "largely flat despite higher market rates (qualitative)", perimeter: "perimeter not stated", source: "concall: Plan_ADANIPOWER_Q2FY27 (finance cost bullet)"}
  - {item: "Full-year outlook", status: given, value: "full-year guidance already raised versus start of year; no number given; no quarter-by-quarter guidance", perimeter: "APL", source: "concall: Plan_ADANIPOWER_Q2FY27 (guidance bullet)"}
  - {item: "Long-range EBITDA target", status: none_stated_by_company, value: null, perimeter: "APL", source: "concall: Plan_ADANIPOWER_Q2FY27 (last bullet): company declined a specific long-range EBITDA target"}
  - {item: "Bids", status: given, value: "Uttar Pradesh bids submitted; West Bengal (1,600 MW) and Rajasthan submissions in the first week of next month (subject to holiday delays)", perimeter: "state PPA bids", source: "concall: Plan_ADANIPOWER_Q2FY27 (bid bullets)"}
  - {item: "Hydro in Bhutan", status: given, value: "5,000 MW MoU; shareholders agreement signed for 1,340 MW", perimeter: "Bhutan SPVs (APL 49%)", source: "deck p.25; concall: Plan_ADANIPOWER_Q2FY27 (hydro bullet)"}
valuation:
  status: approved
  approved_on: 2026-12-13
  approved_by: manager (review sheet)
  set_by: "sonnet, step B3, 2026-12-13"
  primary: [ev_ebitda_ttm]
  cross_check: [pe_on_5y_avg_eps, ev_per_mw]
  not_used: ["pe_ltm alone (reported PAT carries one-offs: prior-period regulatory income, tax relating to earlier years, the Haryana revenue reversal)", "pb_vs_regulated_roe (private PPA producer, not an allowed-RoE business)"]
  reason: "About 95% of operating capacity sells under long-term or medium-term two-part availability tariffs and debt funds the plants, so EV against operating EBITDA is the main measure; pipeline plants under construction and non-thermal ventures are separate parts."
  follows: "differs from infra/power_generation note section 4 only in adding sotp_parts under rule 3 (large thermal capex plan, 49% stakes, pre-revenue nuclear, hydro and mining); main and cross-check follow the note's private-PPA branch"
  sotp_parts:
    - {part: "Operating thermal fleet under PPAs", method: "EV/EBITDA on continuing EBITDA, with net debt net of the share funding plants under construction", input: "continuing EBITDA TTM and net debt (valuation_inputs, deck p.24); CWIP at Sep-26 not_in_profile"}
    - {part: "Organic thermal pipeline under construction (large capex plan)", method: "capital spent at cost until commissioned", input: "not_in_profile (CWIP USD amount is on deck p.32, not yet copied into valuation_inputs; funding plan in valuation_inputs, deck p.23, p.25)"}
    - {part: "Moxie Power Generation, 49% stake (Mutiara plant)", method: "share of equity or book value of the stake; remove its MW from per-MW measures if its EBITDA is not consolidated", input: "stake (valuation_inputs, deck p.13 n.1, p.34 n.2); investment book value and consolidation treatment not_in_profile"}
    - {part: "Pre-revenue ventures: Adani Atomic Energy, Bhutan hydro SPVs (49%), commercial coal mines", method: "capital invested at cost until earning", input: "not_in_profile (amount invested or committed; deck p.25, p.17 give only capacity and targets)"}
  needs_input: ["ev_ebitda_ttm: csv uses the FY26 operating-profit fallback and net debt at 31-Mar-26; deck EBITDA is in USD, 'continuing' and Sep-26 TTM (deck p.24); basis differs, reconcile before use", "ev_ebitda_ttm: EV includes funding of plants under construction while EBITDA does not; CWIP at Sep-26 (deck p.32) needs to be in valuation_inputs", "ev_per_mw: not computed by code; operating MW is in kpis (includes Mutiara, 49% SPV); pipeline MW and CWIP treatment not set", "pe_on_5y_avg_eps: status ok, but FY22-FY26 EPS includes one-off tax and prior-period items (deck p.23 footnote, p.31)", "dividend_yield: not_found in csv", "sotp_parts: CWIP, Moxie investment book value and consolidation treatment, amount invested in nuclear, hydro and mining, share count"]
valuation_inputs:
  - {fact: "Net debt about USD 4,820 Mn (about INR 45,000 cr per concall). Own sum (d) 6,472 - 1,676 = 4,796, USD 24 Mn (0.5%) below the deck figure; the deck's net debt uses its wider cash definition (cash balances incl. bank balances, current investments, marketable securities, margin money and deposits over 12 months, deck p.23 footnote), small gap, not flagged", balance_sheet_date: "30-Sep-26", base: "consolidated (NCI line present on deck p.32)", source: "deck p.24; deck p.23 footnote; deck p.32; concall: OverallSummary_ADANIPOWER_Q2FY27"}
  - {fact: "Gross borrowings USD 6,472 Mn (d: LT 5,143 + ST 1,329), about INR 61,000 cr per concall", balance_sheet_date: "30-Sep-26", base: "consolidated", source: "deck p.32 (d); concall: OverallSummary_ADANIPOWER_Q2FY27"}
  - {fact: "Cash, deposits and current investments USD 1,676 Mn (about INR 16,000 cr (d) at 95.58)", balance_sheet_date: "30-Sep-26", base: "consolidated", source: "deck p.32; deck p.31 Q2 insights"}
  - {fact: "Continuing EBITDA TTM USD 2,526 Mn; H1 FY27 EBITDA USD 1,799 Mn", period: "Sep-26 TTM; H1 FY27", base: "APL, USD basis", source: "deck p.24; deck p.31"}
  - {fact: "Total equity USD 8,200 Mn incl. non-controlling interest USD 169 Mn ((d) 404 + 7,627 + 169 = 8,200); equity share capital USD 404 Mn; face value and share count not stated", balance_sheet_date: "30-Sep-26", base: "consolidated", source: "deck p.32"}
  - {fact: "FFO FY26 USD 2,293 Mn (EBITDA 2,653, finance cost (372), tax line +12)", period: "FY26", base: "APL, USD basis", source: "deck p.23"}
  - {fact: "Capex to fund: about USD 21 Bn over 7 years (slide title), about USD 19 Bn in the bullet beside it; ongoing 23.7 GW projects about INR 2 trillion", source: "deck p.23; deck p.25"}
  - {fact: "Gross assets USD 15 Bn at Sep-26 (incl. CWIP)", balance_sheet_date: "30-Sep-26", base: "APL", source: "deck p.8 n.2"}
  - {fact: "Stake: APL 49% of Moxie Power Generation (1,200 MW Mutiara plant)", base: "equity stake", source: "deck p.13 n.1; deck p.34 n.2"}
  - {fact: "Stake: APL 49% of Bhutan hydro SPVs (Wangchhu, Chamkarchhu), 1,340 MW combined", base: "equity stake", source: "deck p.25"}
break_signals:
  - {signal: "Fuel cost Q2 +41.8% YoY to INR 10,229 cr; merchant tariff recovery may need to rise", source: "concall: Neg_ADANIPOWER_Q2FY27 'Rising Fuel Cost Pressure'"}
  - {signal: "Revenue reversal of Rs 19.7 bn (INR 1,970 cr) pending the Haryana dispute", source: "concall: Neg_ADANIPOWER_Q2FY27 'Uncertainty Over Disputed Revenue Recognition'"}
  - {signal: "Peak debt about INR 1 lakh crore by FY30-31; leverage could nearly double", source: "concall: Plan_ADANIPOWER_Q2FY27 (peak debt bullet)"}
  - {signal: "Short-term (merchant/bilateral) share about 5% of capacity; Lanco Korba sells merchant until its PPA starts after four years", source: "deck p.22; concall: Plan_ADANIPOWER_Q2FY27 (Lanco Korba bullet)"}
  - {signal: "Plant availability FY22 95% falling to FY26 89%; H1 FY27 93% (recovering)", source: "deck p.31"}
  - {signal: "FY26 FFO USD 2,293 Mn against about USD 3.8 Bn of debt repayment over 7 years; debt maturities covered by FFO plus cash", source: "deck p.23"}
web_facts: []
flags: []
```

## B. KPI values for ADANIPOWER (`cycles/2026Q4/data/kpi/kpi_values.csv`, 43 rows; the fixed quarterly fetch)

Every number on the card must be one of these rows or a cited source. `code` rows come from files by code; `extract` rows were read from the deck / concall at the page shown. **py** = the same period a year ago, **pq** = the previous quarter, **pye** = the last financial year-end (balance-sheet and ratio lines only), each with period and page: use them for the trend mark; an empty py / pq / pye means the fetch found none, so say "not in pack" only then. A KPI with no guidance and no py, pq or pye has no basis: mark it n/d, never G or A. status: ok | not_found | not_disclosed (the company does not give it: `n/d`, not R) | definition_changed (say so) | other. `shared` = a sub-sector KPI that the sub-sector agent will compare across peers (you do not compare). Rows are not re-fetched by you; if a row looks wrong, flag it, do not overwrite it.

| kpi_id | shared | period | value | py (year ago) | pq (prev. quarter) | pye (last year-end) | unit | basis | source: page | source date | method | status | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| code_sales |  | Q2 FY27 | 19439 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Sales', Rs crore |
| code_operating_profit |  | Q2 FY27 | 8228 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Operating Profit', Rs crore |
| code_opm_pct |  | Q2 FY27 | 42 |  |  |  | % | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'OPM %', Rs crore |
| code_other_income |  | Q2 FY27 | 512 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Other Income', Rs crore |
| code_interest |  | Q2 FY27 | 760 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Interest', Rs crore |
| code_depreciation |  | Q2 FY27 | 1191 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Depreciation', Rs crore |
| code_pbt |  | Q2 FY27 | 6789 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Profit before tax', Rs crore |
| code_net_profit |  | Q2 FY27 | 7019 |  |  |  | Rs cr | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'Net Profit', Rs crore |
| code_eps_quarter |  | Q2 FY27 | 3.59 |  |  |  | Rs | consolidated | quarterly.csv | 2026-12-10 | code | ok | screener.in column 'EPS in Rs', Rs crore |
| code_eps_ltm |  | LTM | 9.45 |  |  |  | Rs | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field eps_actvalue_ltm |
| code_total_debt |  | 2026-03-31 | 54670.3 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field total_debt_outstanding_2026 (Rs) / 1e7; FY-end, not the results quarter |
| code_cash_st_investments |  | 2026-09-30 | 16921.2 |  |  |  | Rs cr | not stated | cycles/2026Q4/data/db/rebal_data_bank_valuation_2026-12-04.c | 2026-12-04 | code | ok | DB freeze field cash_and_st_investments_fi0 (Rs) / 1e7 |
| code_net_income_ltm |  | LTM | 18221.8 |  |  |  | Rs cr | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-12-02 | code | ok | stock_master.csv net_income_ltm / 1e7 |
| code_promoter_holding_pct |  | latest filing | 74.9591 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv promoter_shareholding_pct_t |
| code_pledged_pct |  | latest filing | 1.356 |  |  |  | % | workbook | cycles/2026Q4/data/workbook/stock_master.csv | 2026-11-20 | code | ok | stock_master.csv pledged_shareholding_pct_t |
| sales_volume |  | Q2 FY27 | 26.4 |  |  |  | BU | not stated | concall/Q2FY27/Pos_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9f | 2026-10-30 | extract | ok | Concall: Q2 FY27 sales volume 26.4 BU, up 11.5% YoY |
| plf |  | H1 FY27 | 74% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-17 | extract | ok | H1 FY27 column of P&L/operating metrics table; concall Q2 PLF 70.1% not used |
| plant_availability |  | H1 FY27 | 93% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-17 | extract | ok | H1 FY27 column |
| ppa_realisation |  | H1 FY27 | 6.06 |  |  |  | Rs/kWh | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-17 | extract | ok | H1 FY27 column |
| merchant_realisation |  | H1 FY27 | 7.12 |  |  |  | Rs/kWh | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-17 | extract | ok | H1 FY27 column |
| ebitda_margin |  | H1 FY27 | 44% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-17 | extract | ok | USD basis; H1 FY27 column |
| net_debt_usd |  | Sep-26 | 4,820 |  |  |  | USD Mn | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.24 | 2026-11-17 | extract | ok | Sept'26 net debt |
| net_debt_to_ebitda |  | Sep-26 TTM | 1.91x |  |  |  | x | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.24 | 2026-11-17 | extract | ok | Net debt to continuing EBITDA, Sep'26 TTM; same figure on p.8 |
| operating_capacity |  | Sep-26 | 18,330 |  |  |  | MW | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11-17 | extract | ok | Installed capacity 18,330 MW; effective capacity 18,150 MW (p.31) not used |
| locked_in_ppa_cover |  | Sep-26 | 62% |  |  |  | % | not stated | concall/Q2FY27/Pos_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9f | 2026-10-30 | extract | ok | Concall: 62% of upcoming 24 GW thermal pipeline backed by long-term PPAs; no printed % on deck p.18 |
| capacity_gw | yes | Q2 FY27 | 18,330 |  |  |  | MW | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.8 | 2026-11-17 | extract | ok | Operating MW; locked-in 23,720 MW and under construction 11,720 MW on p.8; target 42,050 MW on p.12; Q2 additions not printed |
| plant_availability_plf | yes | H1 FY27 | 93% |  |  |  | % | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.31 | 2026-11-17 | extract | definition_changed | Form asks Q2 FY27; only H1 FY27 printed; plant availability 93% shown, PLF 74% same column |
| regulated_equity | yes |  |  |  |  |  |  | not stated |  | 2026-11-17 | extract | not_disclosed | searched deck and concall; IPP with no regulated equity base printed |
| fuel_cost_passthrough | yes | Q2 FY27 | 10,229 |  |  |  | Rs crore | not stated | concall/Q2FY27/Neg_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9f | 2026-10-30 | extract | ok | Concall: Q2 fuel cost +41.8% YoY; H1 FY27 Rs 19,769 crore; pass-through lag of more than six months |
| receivable_days | yes |  |  |  |  |  |  | not stated |  | 2026-11-17 | extract | not_disclosed | searched deck and concall; no receivable days printed; GUVNL/DISCOM receipts of about Rs 6,000 crore noted in concall only |
| pat | yes | Q2 FY27 | 7,019 |  |  |  | Rs crore | not stated | concall/Q2FY27/Pos_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9f | 2026-10-30 | extract | definition_changed | Reported PAT +141.5% YoY per concall, not adjusted PAT; deck P&L is H1 FY27 in USD only |

**Company guidance rows** (the company's own targets; compare the numbers above with these)

| guidance id | guidance | for period | source: page | source date | status | note |
|---|---|---|---|---|---|---|
| guidance_capacity_target | Base Load Power Capacity Expansion to 45 GW by FY 2031-32 | FY 2031-32 | screener/Q2FY27/ppt_Nov_2026.txt: p.25 | 2026-11-17 | ok | Deck p.25; concall Plan says 45 GW by 2032 |
| guidance_capex_funding | Majority of expansion capex will be funded through internal accruals | over next 7 years | screener/Q2FY27/ppt_Nov_2026.txt: p.23 | 2026-11-17 | ok | Deck p.23; ability to fund $21 Bn capex over next 7 years |
| guidance_korba_phase_ii_unit_timing | the second unit remains targeted for Q4 FY27 | Q4 FY27 | concall/Q2FY27/Pos_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9f | 2026-10-30 | ok | First 660 MW unit grid-synchronized; Plan json also says second unit around December |
| guidance_mahan_phase_ii_commercial_operation | commercial operations targeted for early FY28 | early FY28 | concall/Q2FY27/Pos_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9f | 2026-10-30 | ok | Mahan Phase-II 1,600 MW |
| guidance_raipur_third_phase | Target capacity 4,570 MW by 2031 | by 2031 | screener/Q2FY27/ppt_Nov_2026.txt: p.14 | 2026-11-17 | ok | Deck p.14; concall Plan adds 1,600 MW third phase at Raipur |
| guidance_peak_debt | about INR1 lakh crore | FY30 or FY31 | concall/Q2FY27/Plan_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9 | 2026-10-30 | ok | Peak debt rise per concall Plan bullet |
| guidance_finance_cost | expected to stay largely flat | near-term | concall/Q2FY27/OverallSummary_ADANIPOWER_Q2FY27_6ae5631bbf0d | 2026-10-30 | ok | Near-term funding costs; Plan json says interest and financing costs largely flat |
| guidance_full_year_outlook | full-year guidance has already been raised versus the start-of-year outlook | full-year | concall/Q2FY27/Plan_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9 | 2026-10-30 | ok | No quarter-by-quarter guidance given |
| guidance_long_range_ebitda_target | declining to provide a specific long-range EBITDA target | not stated | concall/Q2FY27/Plan_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9 | 2026-10-30 | ok | Company points to signed PPAs and capacity additions instead |
| guidance_bids | West Bengal and Rajasthan submissions targeted for the first week of next month | first week of next month | concall/Q2FY27/Plan_ADANIPOWER_Q2FY27_6ae5631bbf0d3c9c42a2c9 | 2026-10-30 | ok | Uttar Pradesh bids already submitted; subject to holiday delays |
| guidance_hydro_in_bhutan | Development of 5,000 MW hydroelectric power capacity in Bhutan | not stated | screener/Q2FY27/ppt_Nov_2026.txt: p.25 | 2026-11-17 | ok | Deck p.25; shareholders agreements for 1,340 MW signed |

**Profile may be stale** (fetch agent, 2026-11-17): Nuclear subsidiary Adani Atomic Energy Ltd; printed as Targeting capacity of 10 GW by 2035 (source screener/Q2FY27/ppt_Nov_2026.txt). Say on the card whether it changes the thesis.

## C. Valuation block (computed by code, `data/valuation/valuation_metrics.csv`; method from the profile) -- status of the method: **APPROVED**

- primary: ['ev_ebitda_ttm']; cross-check: ['pe_on_5y_avg_eps', 'ev_per_mw']; not used: ['pe_ltm alone (reported PAT carries one-offs: prior-period regulatory income, tax relating to earlier years, the Haryana revenue reversal)', 'pb_vs_regulated_roe (private PPA producer, not an allowed-RoE business)']
- reason: About 95% of operating capacity sells under long-term or medium-term two-part availability tariffs and debt funds the plants, so EV against operating EBITDA is the main measure; pipeline plants under construction and non-thermal ventures are separate parts.; follows: differs from infra/power_generation note section 4 only in adding sotp_parts under rule 3 (large thermal capex plan, 49% stakes, pre-revenue nuclear, hydro and mining); main and cross-check follow the note's private-PPA branch; needs input: ["ev_ebitda_ttm: csv uses the FY26 operating-profit fallback and net debt at 31-Mar-26; deck EBITDA is in USD, 'continuing' and Sep-26 TTM (deck p.24); basis differs, reconcile before use", 'ev_ebitda_ttm: EV includes funding of plants under construction while EBITDA does not; CWIP at Sep-26 (deck p.32) needs to be in valuation_inputs', 'ev_per_mw: not computed by code; operating MW is in kpis (includes Mutiara, 49% SPV); pipeline MW and CWIP treatment not set', 'pe_on_5y_avg_eps: status ok, but FY22-FY26 EPS includes one-off tax and prior-period items (deck p.23 footnote, p.31)', 'dividend_yield: not_found in csv', 'sotp_parts: CWIP, Moxie investment book value and consolidation treatment, amount invested in nuclear, hydro and mining, share count']

| metric | value | unit | status | basis | source | date | note |
|---|---|---|---|---|---|---|---|
| mcap_cr | 388008.1 | Rs cr | ok | workbook | stock_master.csv mcap_scaled_in_cr | 2026-12-02 |  |
| net_debt_cr | 44090.7 | Rs cr | ok | DB FY-end | stock_master.csv net_debt_fy_cr (DB freeze 2026-12-04) | 2026-03-31 | debt and cash both at 2026-03-31; negative = net cash; latest cash 16921.24 Rs cr at 2026-09-30 not used |
| ebitda_ttm_cr | 15241.6 | Rs cr | ok | FY26 (fallback: no 4 consecutive quarters) | stock_master.csv operating_profit_2026 / 1e7 | 2026-03-31 |  |
| ev_cr | 432098.7 | Rs cr | ok | mcap + FY-end net debt | derived: mcap_cr + net_debt_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| ev_ebitda_ttm | 28.35 | x | ok | FY26 (fallback: no 4 consecutive quarters) | derived: ev_cr / ebitda_ttm_cr | 2026-12-02 | mcap at 2026-12-02; net debt at 2026-03-31; EBITDA FY26 |
| pe_ltm | 21.2936 | x | ok | workbook | stock_master.csv pe | 2026-12-02 |  |
| pe_on_5y_avg_eps | 31.07 | x | ok | workbook | stock_master.csv pe_on_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 6.4751 (DB freeze 2026-12-04) |
| ltm_vs_5y_avg_eps | 1.459 | x | ok | workbook | stock_master.csv ltm_vs_5y_avg_eps | 2026-12-02 | mean EPS FY22-26 = 6.4751 (DB freeze 2026-12-04) |
| pb | 5.9752 | x | ok | workbook | stock_master.csv pb_derived | 2026-12-02 | mcap / total equity FY26 (31-Mar-26) |
| dividend_yield |  | % | not_found |  |  |  | no screener page or no yield on it |

Net debt is on the date in `basis` (FY-end unless stated); a later company figure is better where the deck gives one (say which you use). Cards do not compare with peers: no industry-group median is shown.

## 1. Model workbook (input of record)

Source: `data/workbook/stock_master.csv` (workbook `summary_data_2026-12-03_mf_2_5_non_model.xlsx`, price date 2026-12-02).

Mcap Rs 388,008 cr; rank (trading universe) 20; GICS Independent Power Producers & Energy Traders; last results 2026-10-23.

| FY | Revenue | Op. profit | OPM % | Net income | EPS | ROE % (derived) | D/E | CFO | FCF |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 27,711 cr | 6,808 cr | 24.6 | 4,912 cr | 2.57 | 30.9 | 2.61 | 10,435 cr | 7,001 cr |
| 2023 | 38,079 cr | 6,213 cr | 16.3 | 10,727 cr | 5.58 | 44.2 | 1.42 | 8,431 cr | 5,187 cr |
| 2024 | 50,118 cr | 14,063 cr | 28.1 | 20,829 cr | 10.82 | 57.0 | 0.80 | 14,167 cr | 11,565 cr |
| 2025 | 56,203 cr | 17,109 cr | 30.4 | 12,939 cr | 6.75 | 26.0 | 0.70 | 21,501 cr | 9,942 cr |
| 2026 | 54,241 cr | 15,242 cr | 28.1 | 12,834 cr | 6.65 | 21.2 | 0.84 | 20,514 cr | -2,836 cr |

Rupee values as in the workbook (cr = Rs crore where converted). ROE derived = NI_Y / avg(equity_Y, equity_Y-1).

- TTM net income 18,222 cr; 1y / 3y TTM NI CAGR 51.447 / -4.014; quality comment: valid data
- Net debt Rs 44,091 cr at 31-Mar-26 (total debt 54,670 - cash 10,580, same date; DB rebal_data_bank 04-Dec-26); latest cash Rs 16,921 cr at 30-Sep-26; gross debt FY21 52,519, FY22 48,898, FY23 42,350, FY24 34,616, FY25 39,495, FY26 54,670. A later company figure (half-year balance sheet) is better where the deck gives one: say which you use.
- P/B 5.98; P/E 21.3; fwd P/E 1y / 2y 28.0 / 25.6
- Estimates: FY1 revenue growth 20.364; FY1 / FY2 EPS growth -24.013 / -16.733
- Price: close 201.20; change 1m / 3m / 6m / 1y 6.5% / -1.6% / -13.5% / 36.4%; distance from 52-week high -20.8%
- Shareholding 2026-11-20 vs 2026-08-31: promoter 74.96% (0.00 pp), MF 4.31% (0.39 pp), FII 11.03% (-0.73 pp), pledged 1.36%
- Street: 11 recommendations, buy ratio 0.909090909090909 (3m ago 0.875)
- Quant percentiles: quality 27.9001, STG 71.0863, LTG 44.1308, value 60.4106, RS 1y 80, momentum 49.2582; bottom-quintile: none

**Eligibility (hard checks; 1 = pass)**

| trading | PTT | ASM | GSM | Liquidity | Pledge | MF-SDP | All pass | PSU (1 = not) |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

**Hard-check thresholds beside this stock's values** (`config/review_triggers.yaml`; the cut-offs are the run's, from the workbook's fail comments). A failing check = dedicated review (holding: HOLD-REVIEW).

| check | this stock | threshold to pass |
|---|---|---|
| trading on the price date | 1 | 1 |
| PTT list | 1 | 1 = not on the list |
| ASM | 1 | 1 = not under ASM |
| GSM | 1 | 1 = not under GSM |
| liquidity: % of days Rs 10 lakh < 25% of the day's traded value | 100 | >= 90 |
| liquidity: Rs 10 lakh as % of average daily traded value | 0.0252 | < 20 |
| liquidity: Rs 10 lakh as % of the least-traded day | 0.0601 | < 50 |
| liquidity overall (lookback 2026-08-31 to 2026-11-30) | 1 | 1 |
| promoter pledge, % of promoter holding | 1.809 | < 39.4469 (percentile cut-off, recomputed each run) |
| total pledged, % of shares | 1.356 | < 17.1442 (same) |
| MF holding, % | 4.3147 | >= 2.5 |
| default probability (SDP) | 0.0824 | < 0.2 (cut-off shown for the all-cap check) |

Blank pledge = none reported. The flags in the eligibility table (1 = pass) are the verdict.

Fail comment:     . All checks failing (incl. soft):     fy1_eps_growth_smart_est [cutoff: -10.857, got: -24.0126], fy2_eps_growth_smart_est [cutoff: 2.37227, got: -16.733],   .
Liquidity: avg Rs 396.5958 cr/day; % days 100; one-mil % 0.0252; max 0.0601.

## 2. Quarterly P&L (screener.in, Rs crore)

Source: `stocks/ADANIPOWER/quarterly.csv` <- https://www.screener.in/company/ADANIPOWER/consolidated/ (consolidated, pulled 2026-12-10). Check vs workbook net income: **differs on 3 of 8** Dec 2024: screener 2940 vs workbook 3057.21; Jun 2025: screener 3305 vs workbook 3384.86; Mar 2026: screener 4271 vs workbook 4017.08

| Quarter | Sales | YoY Sales growth | Operating Profit | OPM % | Other Income | Profit before tax | Net Profit | EPS in Rs |
|---|---|---|---|---|---|---|---|---|
| Sep 2024 | 13339.0 | 3.0 | 5276.0 | 40.0 | 724.0 | 4134.0 | 3298.0 | 1.73 |
| Dec 2024 | 13671.0 | 5.0 | 5023.0 | 37.0 | 1162.0 | 4059.0 | 2940.0 | 1.59 |
| Mar 2025 | 14237.0 | 7.0 | 4813.0 | 34.0 | 298.0 | 3261.0 | 2599.0 | 1.37 |
| Jun 2025 | 14109.0 | -6.0 | 5685.0 | 40.0 | 465.0 | 4204.0 | 3305.0 | 1.76 |
| Sep 2025 | 13457.0 | 1.0 | 5150.0 | 38.0 | 851.0 | 3966.0 | 2906.0 | 1.53 |
| Dec 2025 | 12451.0 | -9.0 | 4238.0 | 34.0 | 543.0 | 2945.0 | 2488.0 | 1.29 |
| Mar 2026 | 14223.0 | -0.0 | 4732.0 | 33.0 | 1766.0 | 4384.0 | 4271.0 | 2.08 |
| Jun 2026 | 18902.0 | 34.0 | 7949.0 | 42.0 | 538.0 | 6418.0 | 4867.0 | 2.49 |
| Sep 2026 | 19439.0 | 44.0 | 8228.0 | 42.0 | 512.0 | 6789.0 | 7019.0 | 3.59 |

## 3. Return since the last rebalance

- infra: -2.1% (2026-09-16 -> 2026-12-03); vs benchmark -8.8 pp  [source: infra_tracker\rebalance_2026Q4\data\universe_returns_SCTR_0005.csv]

## 4. Concall Q2FY27 (S3 `aiConcall_output/ADANIPOWER/Q2FY27/`)

Call: 2026-10-30; transcript https://s3.ap-south-1.amazonaws.com/assets.tickertape.in/conCalls/87516.pdf

**Summary**

Management described the quarter as an excellent one, with profitability momentum driven by strong power demand, higher selling rates and better volume utilization despite higher fuel costs. Sales volume rose 11.5% year on year to 26.4 billion units, continuing revenue increased 28.5% to INR 17,528 crores, and reported PAT climbed 141.5% to INR 7,019 crores, while management said the margin impact from fuel was only modest because most of the portfolio sits under pass-through arrangements with a lag of more than six months. The tone was confident but disciplined, with emphasis on shifting capacity into medium-term and long-term contracts, improving revenue visibility, and funding growth through internal accruals rather than aggressive leverage. Net debt stayed broadly flat at around INR 45,000 crore even as gross debt rose to about INR 61,000 crore, helped by strong liquidity and receipts from GUVNL, and the recent AA to AA+ upgrade was presented as validation of the balance-sheet approach. Management said the thermal expansion pipeline remains on schedule, with Korba II nearing commercial operation and other projects advancing, while near-term funding costs are expected to stay largely flat.

**Positives**

- **Strong Operating Performance and Earnings Growth**: The company delivered a standout quarter and half-year performance, driven by robust power demand, higher selling rates, stronger plant availability, and healthy volume growth from the existing asset base. Q2 FY27 sales volume rose 11.5% year on year to 26.4 billion units, while plant load factor improved to 70.1% from 62.8% a year earlier. Continuing revenue increased 29.8% to INR 17,014 crore and continuing EBITDA rose to INR 6,321 crore, with H1 continuing revenue reaching INR 35,464 crore and H1 continuing EBITDA at INR 13,304 crore. Bottom-line performance strengthened sharply as reported PAT climbed 141.5% to INR 7,019 crore, reflecting both operational momentum and favorable realization trends.
- **Expansion Pipeline Advancing on Schedule**: The company made clear progress across its multi-project growth pipeline, with several major capacity additions moving toward commissioning. The first 660 MW unit at Korba Phase-II has been grid-synchronized and is expected to begin commercial operation shortly, while the second unit remains targeted for Q4 FY27. Other projects including Raipur Phase-II, Raigarh Phase-II, Mirzapur, and Anuppur are under execution, and the Mahan Phase-II project is at an advanced stage with commercial operations targeted for early FY28. Management also noted that organic expansion projects are progressing on schedule and are being supported by disciplined self-funded capital allocation, indicating execution visibility across the next phase of growth.
- **Rising Contracted Revenue Visibility**: The company continued to improve its long-term commercial visibility by securing more contracted capacity and expanding PPA coverage across the pipeline. It received a 25-year PPA for 1,320 MW from Uttarakhand Power Corporation for the upcoming Korba 2 project, and 62% of the company’s upcoming 24 GW thermal pipeline is now backed by long-term PPAs. This reduces reliance on merchant sales, improves earnings predictability, and supports future capacity monetization as new plants come online. Management also highlighted a shift of capacity into medium-term contracts, which helped secure fuller utilization and more stable profitability.
- **Balance Sheet Strength and Credit Profile Improvement**: The company strengthened its financial profile through disciplined liquidity management, stable net debt, and improved credit ratings. Finance costs declined as collections from DISCOMs and strong internal accruals supported cash generation, while net debt remained broadly stable despite higher gross debt because liquidity stayed strong. The company received an AA to AA+ upgrade, and multiple agencies cited operating track record, cash flow strength, revenue visibility, and balance sheet flexibility. Management said capex continues to be funded primarily through internal accruals, with debt used selectively to bridge funding gaps, reinforcing confidence in financial discipline and funding capacity for expansion.
- **Supportive Demand and Market Outlook**: Management described the operating environment as highly constructive and expects the favorable backdrop to continue. Peak demand reached 270 GW, exchange tariffs rose sharply, and the company said the broader power market outperformed initial assumptions, contributing to improved profitability. Looking ahead, management expects power demand to remain strong next year, supported by economic growth, supply constraints, and rising baseload needs from data centers. It also viewed government recognition that thermal capacity may need to extend beyond existing targets as supportive of the sector and consistent with the company’s aggressive expansion plans.
- **Diversification into Hydro and Dispatchable Green Energy**: Beyond core thermal growth, the company is expanding into hydro and dispatchable green energy through strategic international partnerships. It already has an MoU in Bhutan for 5,000 MW of hydro projects and has executed shareholders’ agreements for 1,340 MW, including a new 770 MW hydropower joint venture with Druk Green Power. Management framed these initiatives as part of a broader transition toward dispatchable clean power, while keeping the current focus on thermal execution and contracted baseload supply. This adds a complementary long-term growth avenue and broadens the company’s power portfolio beyond traditional thermal generation.
- **Improved Fuel Economics and Contract Structure**: Profitability benefited from a better operating mix, more favorable contracting, and improved fuel economics at certain plants. Newly acquired capacity was fully utilized this year after being underused in FY26, while medium-term PPAs replaced intermittent merchant-market exposure and enabled fuller revenue capture at better tariffs. At the Mutiara/Tuticorin plant, domestic coal usage increased to around 35% to 40% of fuel needs, reducing fuel costs and lifting margins. The company also noted that some contracts benefit from tariff pass-through linked to international coal prices, while the Bangladesh PPA provides immediate indexation to international prices, supporting economics when fuel costs rise.
- **Stable Collections and Working Capital Support**: The company benefited from strong collections and cash inflows, which helped support liquidity and keep financing costs contained. Receipts of nearly INR 6,000 crore from GUVNL and other DISCOM payments strengthened internal accruals, supported working capital, and helped finance costs remain nearly flat with a slight quarter-on-quarter reduction. This cash generation also supported conservative leverage metrics and ongoing capex funding, reinforcing the company’s ability to execute growth while maintaining financial stability. The combination of timely collections and disciplined liquidity deployment is a positive indicator for future funding flexibility.

**Negatives**

- **Rising Fuel Cost Pressure**: The company is facing a clear increase in fuel expenses, driven mainly by imported coal-based projects and higher landed imported coal costs. Total fuel cost rose 41.8% year over year to Rs. 10,229 crore in Q2 FY27 and 36% to Rs. 19,769 crore in H1 FY27, reflecting both higher generation volumes and an estimated 50% increase in landed imported coal cost. Although some of this is protected by pass-through tariff mechanisms, management indicated that tariff recovery may still need to rise in certain segments, including merchant power, and that the full effect of higher imported fuel costs will not be reflected until later periods because of a lag of more than six months. This creates near-term margin pressure and leaves part of the cost increase exposed in the interim.
- **Uncertainty Over Disputed Revenue Recognition**: The company reversed Rs. 19.7 billion of revenue linked to alternate coal compensation claims with Haryana DISCOM because the underlying domestic coal shortfall claims from 2021 onward remain unresolved. Although cash had been received, management adopted a conservative accounting stance since the counterparty has not fully accepted the claim and the matter is still under discussion. The reversal indicates that recognized earnings remain vulnerable to settlement timing and accounting uncertainty, and the income will only be booked again once the dispute is conclusively resolved. This creates ongoing risk around the timing and certainty of revenue recognition, even if the underlying claim is not necessarily abandoned.

**Plans / guidance**

- Management plans to commission the first 660 MW unit at Korba Phase-II shortly, with the second unit still scheduled for Q4 FY27, and expects the 1,600 MW Mahan Phase-II project to reach commercial operation in early FY28.
- The company is continuing execution of Raipur Phase-II, Raigarh Phase-II, Mirzapur, and Anuppur, and is adding a third phase at Raipur through a 1,600 MW ultra-supercritical plant that would take site capacity to 4,570 MW and support a second long-term PPA with Maharashtra DISCOM.
- Liquidity is expected to remain strong enough to fund brownfield and greenfield capex primarily through internal cash accruals, with only limited debt used to cover any funding gap, while leverage is kept conservative.
- Organic expansion projects are expected to continue progressing on schedule under a disciplined, self-funded capital allocation framework.
- For Lanco Korba, the company expects the PPA to commence after four years, and until then the asset will likely be sold in the medium-term market or on a merchant basis; if no medium-term PPA is secured, coal will be sourced through auctions.
- Management views the government’s openness to thermal capacity additions beyond the 2035 target of 97 GW as supportive of its aggressive expansion program and may reassess future capacity additions accordingly.
- The company expects future electricity demand to rise further, including demand from data centers requiring baseload thermal power, and believes only thermal projects can provide uninterrupted 24/7 supply.
- Bid submissions for new state tie-ups are progressing, with Uttar Pradesh bids already submitted and expected to open this month or early next month, and West Bengal and Rajasthan submissions targeted for the first week of next month.
- For the 1,600 MW West Bengal bid and the Rajasthan bid, management said submissions are slated for the first week of next month, subject to possible holiday-related delays.
- On nuclear power, draft rules and regulations have been circulated for stakeholder comments, the comment process is complete, and the company expects notification soon before moving ahead with capacity expansion.
- Management reiterates that its hydro strategy is primarily international, with Adani Power targeting 5,000 MW of hydro capacity in Bhutan; it has an MoU for 5,000 MW and a shareholders’ agreement already signed for 1,340 MW with the Bhutanese partner.
- The company intends to recognize the Haryana DISCOM alternate coal compensation claim again once the dispute is conclusively resolved and both parties are aligned, noting that the reversed amount represents 50% of the total claim received.
- Management expects Korba Unit 3, recently synchronized, to start operating in the third quarter, while the second Korba unit is expected to come online around December.
- The company is not providing quarter-by-quarter guidance, but it reaffirmed that full-year guidance has already been raised versus the start-of-year outlook.
- Management expects next year’s power market to remain strong as demand continues to grow and said the company’s capacity-expansion plans are aligned with that demand outlook.
- Korba has been assigned to the Uttarakhand PPA, but supply from that arrangement will begin only after four years, so the asset will be used for medium-term or merchant sales in the meantime.
- Improving credit quality, including the upgrade from AA to AA+, is expected to help keep interest and financing costs largely flat despite higher market rates, supported by active liquidity management.
- The company’s installed capacity target remains 45 GW by 2032, comprising 42 GW from new organic capacity additions and 3 GW from inorganic acquisitions already in the pipeline.
- Peak debt is expected to rise to about INR1 lakh crore by FY30 or FY31, implying leverage could nearly double versus current levels during the expansion cycle.
- Management is engaging with rating agencies to explain that current operations can service debt and to support a stronger credit profile.

**Delivered this quarter (executed actions)**

- The company reported a strong Q2 FY27, with power sales rising 11.5% to 26.4 billion units, plant load factor improving to 70.1% from 62.8% in Q2 FY26, continuing revenue increasing 29.8% to Rs. 17,014 crore, total continuing revenue reaching Rs. 17,528 crore, continuing EBITDA rising to Rs. 6,321 crore, reported EBITDA increasing 45.7% to Rs. 8,743 crore, and consolidated PAT surging 141.5% to Rs. 7,019 crore.
- For H1 FY27, total continuing revenue reached nearly Rs. 35,500 crore / Rs. 35,464 crore, continuing EBITDA rose to Rs. 13,300 crore / Rs. 13,304 crore, profit after tax reached nearly Rs. 12,000 crore / Rs. 11,886 crore, and sales volume increased 14.3% to 55.1 billion units, reflecting strong year-to-date operating momentum.
- Long-term and medium-term PPA sales increased 29.7% to 23.4 billion units, while PPA realizations improved 12.7% on a continuing basis; at the same time, merchant and short-term volumes fell 43% as open capacity was shifted into medium-term contracts, with short-term merchant tariffs rising 33% per unit amid strong demand.
- The company recognized one-time net prior-period revenue of Rs. 2,422 crore in Q2 FY27, mainly from revision of initial energy charges for the Gujarat PPAs, which lifted reported revenue to Rs. 19,951 crore and H1 reported revenue to Rs. 39,273 crore; the revised Gujarat tariff was fully recovered in three installments and continues to contribute to regular ongoing revenue.
- Finance costs declined 9.7% year on year to Rs. 760 crore in Q2 FY27, with H1 finance costs at Rs. 1,662 crore, supported by disciplined debt and liquidity management, strong collections, and nearly Rs. 6,000 crore of receipts from GUVNL.
- Borrowings remained tightly managed, with total debt rising to Rs. 61,860 crore as of September 30, 2026 from Rs. 53,556 crore in March 2026, while net debt stayed broadly stable at Rs. 45,846 crore versus Rs. 45,022 crore at March 31, 2026.
- The company’s credit profile improved materially, with the rating upgraded from AA to AA+ by CARE Ratings and India Ratings, which management linked to its operating track record, cash generation, market leadership, revenue visibility, liquidity buffers, and balance sheet flexibility.
- The company secured a 25-year PPA for 1,320 MW from Uttarakhand Power Corporation Limited for the upcoming Korba 2 project, with a fixed charge of INR 4.30, and stated that 62% of its upcoming 24 GW thermal pipeline is now backed by long-term PPAs.
- At Korba Phase-II, the first 660 MW unit has achieved grid synchronization, with commercial commissioning expected shortly, while the second unit remains planned for Q4 FY27; the 1,600 MW Mahan Phase-II project is at an advanced stage, with commercial operations targeted for early FY28, and Raipur Phase-II, Raigarh Phase-II, Mirzapur and Anuppur are also under execution.
- The company expanded into hydro by being declared the successful resolution applicant for GVK Energy Limited under the CIRP process, adding a 330 MW hydro asset at Alaknanda in Uttarakhand, and it signed a shareholders’ agreement with Druk Green Power for a 770 MW hydropower joint venture in Bhutan as part of a broader 5,000 MW Bhutan hydro MoU / 1,340 MW shareholders’ agreement framework.
- Operational performance improved further with PLF rising to 74.1% for H1 FY27 versus 64.8% last year, and quarterly PLF averaging 74% across the first half, supported by higher plant availability and stronger dispatches.
- The company reversed revenue of about INR 19.7 billion tied to Haryana DISCOM alternate coal compensation claims because the domestic coal shortfall dispute from 2021 onward remains unsettled, while the INR 2,422 crore Gujarat DISCOM item was fully recognized and recovered after retrospective tariff revision.
- EBITDA improvement versus FY26 was attributed to full-year utilization of newly acquired capacity, medium-term PPAs replacing intermittent merchant-market exposure, higher tariffs linked to international coal prices, and improved economics at the Mutiara/Tuticorin plant, where domestic coal usage increased to roughly 35% to 40% of fuel needs and lowered fuel costs.
- ... more in `stocks/ADANIPOWER/concall/Q2FY27/` (Plan_*, Exec_*)

**Previous quarter (Q1FY27) summary, for comparison**

Record quarterly generation powered a strong performance as the company reported all‑time generation of 31.0 billion units and continuing revenue of INR 17,936 crore, underscoring operational ramp‑up to meet extreme‑weather driven demand. Management struck an assertive tone on growth and contracting, noting dispatch of 28.8 billion units, a PLF improvement and a strategic shift to longer‑term PPAs that now cover roughly 95% of capacity while merchant exposure has fallen to about 5%; PPA tariffs rose ~8% and short‑term rates ~13%, which, together with higher capacity charges, helped lift EBITDA despite fuel costs increasing ~30% (with ~INR 2,200 crore attributable to higher volumes and indexation). Management acknowledged tension between rapid capacity expansion and near‑term finance needs—annual capex of ~INR 25,000 crore this year within a >INR 2 lakh crore program, interim external funding of ~INR 60,000 crore and net debt/EBITDA slightly above 2x with a stated 2x–3x target—while outlining near‑term commissioning plans (Korba Phase‑II this fiscal year; Mahan Phase‑II first unit in Q1 next fiscal) and steady Bangladesh collections around USD 100 million monthly.

## 5. QS by dimension (S3 `aiQSPanel_output/<T>/combined/`)

as_of 2026-12-01 (target Q2FY27); **QS 7.7** (previous 8.0 at 2026-09-07); NA: none; caps: none; sector label: Power utilities (generation)

**MGS (management narrative): 8** (previous 8)
- Secured a 25-year PPA for 1,320 MW with Uttarakhand Power Corporation for Korba 2; management said 62% of the upcoming 24 GW thermal pipeline is now backed by long-term PPAs, improving forward revenue visibility
- Korba Phase-II first 660 MW unit grid-synchronized with commercial operation expected shortly; second unit targeted for Q4 FY27, with Mahan Phase-II targeted for early FY28, indicating near-term commissioning milestones
- Q2 FY27 delivery: sales volume up 11.5% YoY to 26.4 BU, PLF up to 70.1% (from 62.8%), continuing revenue ~Rs 17,014 crore, continuing EBITDA Rs 6,321 crore, and reported PAT Rs 7,019 crore, evidencing momentum behind guidance
- Shifted open capacity into medium-term contracts: long/medium-term PPA sales up 29.7% to 23.4 BU and PPA realizations up 12.7%, reducing merchant volatility and supporting utilization
- Balance-sheet credibility supporting growth: rating upgraded from AA to AA+, net debt broadly flat (~Rs 45,846 crore) despite higher gross debt, and capex largely funded by internal accruals per management

**RSS (risks from the call): 6** (previous 7)
- Accounting reversal of ~Rs 19.7 billion tied to Haryana DISCOM alternate coal compensation claims as the 2021-onward domestic coal shortfall dispute remains unresolved, creating timing and recognition uncertainty
- Fuel cost pressure: total fuel cost up 41.8% YoY to Rs 10,229 crore in Q2 FY27 with an estimated ~50% increase in landed imported coal costs; tariff pass-through exists but with a >6-month lag, leaving interim margin exposure
- Management mitigation: majority of portfolio under pass-through arrangements and a strategic shift to medium-term/long-term contracts; margin impact described as modest though lag persists
- Liquidity and credit buffers provide risk cushioning: AA to AA+ upgrade, strong collections including nearly Rs 6,000 crore from GUVNL, and finance costs down 9.7% YoY to Rs 760 crore in Q2
- Leverage expected to rise through the expansion cycle (peak debt guided to ~INR 1 lakh crore by FY30/31), which elevates medium-term financial risk even as management asserts serviceability from internal accruals

**BOS (brokers' opinion): 8** (previous NA)
- Broker maintains a Buy with Target Price INR 259 vs CMP INR 183, indicating meaningful upside embedded in the thesis
- Specific, dated catalysts: Korba Phase II second 660 MW unit targeted for commissioning around Dec-2026 after first unit synchronization; Mahan Phase II (1.6 GW) targeted for commercial operations by early FY28
- Further PPA tie-ups cited as a key driver of EBITDA visibility, with 62% of the upcoming pipeline already tied up per numeric highlights
- ~24 GW thermal pipeline and roadmap to expand operational capacity from ~18 GW to ~42–45 GW by FY32 provide a quantified growth pathway
- Near-term operating momentum supports the case: higher PLF (~70.1%) and power sales (26.4 BUs) driving EBITDA strength per Q2FY27 update

**BRS (brokers' risks): 7** (previous NA)
- Worst risk flagged: funding/leverage during a large capex cycle — gross debt INR 618.6 bn and net debt INR 458.5 bn (Sep-2026), with free cash flow negative and reliance on debt financing, heightening interest-cost and liquidity risk
- Execution risk on thermal expansion and dependency on additional PPA tie-ups — broker explicitly states that delays or shortfalls would force downward revisions to earnings and leverage assumptions and weaken returns
- Fuel-cost pass-through timing risk: higher landed cost of imported coal is largely indexed under PPAs but with lags that can compress margins
- Earnings quality/comparability risk from one-offs and settlements: prior-period income of INR 24.2 bn and Haryana compensation reversal of INR 19.72 bn could reverse or alter reported earnings and cash flow outcomes
- Premium valuation flagged: EV/EBITDA and PB above historical bands; a miss on EBITDA delivery could trigger multiple compression
- Broker sentiment remains aligned on Buy with no governance or enforcement issues flagged, framing risks as material but manageable rather than existential

**NPS (news positives): 8** (previous 8)
- Anchor positive: 25-year Power Supply Agreement for 1,234 MW net with UPCL/Uttarakhand (articles dated 2026-11-04 and 2026-11-05) following an LoA on 2026-10-14 — secures long-term offtake and revenue visibility for a sizable block of capacity
- CRISIL upgraded Adani Power’s long-term ratings to AA+/Stable across NCDs, bank guarantees, WC lines and rupee term loans (2026-11-25) — materially strengthens credit profile and supports lower cost of capital for capex
- Capacity expansion locked in: placed up to ₹28,000 crore of equipment orders with BHEL for four new projects (each 2x800 MW) (2026-11-04) — concrete commitment to large-scale growth
- Strong reported Q2 FY27 print and beat (2026-10-23): consolidated revenue ₹194.39 bn (+39% YoY), net profit ₹69.19 bn (+142% YoY) with PLF 70.1% and 26.4 BU sales; despite one-off gains and higher fuel costs, operating momentum remained solid
- Strategic diversification: shareholders agreement for 770 MW Chamkharchhu-I hydropower JV in Bhutan under a 30-year BOOT model (APL 49% stake), construction expected from 1H 2027 (2026-10-06/07)
- Project pipeline advancing: 2,400 MW ultra-supercritical thermal project in Odisha (~₹30,181 crore) moved to public consultation/EC stage with defined environmental mitigation outlays (2026-11-10)

**NNS (news negatives): 9** (previous 9)
- Near-term price-led negatives were trading/technical: >6% intraday drop and a second down session (2026-10-08) attributed to profit booking and broader market weakness, not a company-specific setback
- Technical analysis piece (2026-10-21) flagged a short-term downtrend with supports/resistance; again market-technical tone rather than a fundamental or operational negative
- Environmental concerns noted alongside SBWL approval for a 400-kV Raipur–Tiroda line (2026-10-27): 136 hectares within a tiger corridor and 5,152 trees to be felled, with opposition mentioned; however, formal approval was granted with a ₹4.47 crore mitigation deposit — not an adverse regulatory action
- Broker commentary (2026-09-03) cited generic forward-looking risks (large capex execution, demand for untied capacity, environmental compliance), but no specific adverse event materialized within the window

## 6. Broker reports (S3 `aiBrokerReport_output/ADANIPOWER/Q2FY27/`, plus `UNKNOWN/`; Q1FY27 for target-price changes)

**PL Capital (Prabhudas Lilladher), 2026-10-26** (Q2FY27): Buy; TP 259 (previous 259); CMP 183  [`Main_ADANIPOWER_Q2FY27_6ea83136964d2d46b844c24e.json`]

Thesis: Adani Power's near-term thesis is built on improving generation economics driven by higher plant load factors and stronger sales volumes, with merchant-to-PPA revenue mix shifting to improve EBITDA as new thermal units come online. The company is executing a large thermal expansion programme while securing long-term PPAs, and it is also pursuing hydropower and potential nuclear options to diversify generation mix. Management expects internal accruals to fund a material portion of ongoing capex while bridging gaps with debt, supporting a stable leverage profile during the expansion phase. The BUY rating and INR 259 target are conditional on timely commissioning and additional PPA tie-ups sustaining the assumed EBITDA trajectory and valuation multiples.

Catalysts: Commercial commissioning of Korba Phase II units and ramp-up of newly synchronized units.; Commercial commissioning of Mahan Phase II and its subsequent contribution.; Further PPA tie-ups for the under-construction thermal pipeline improving revenue visibility.; Progress on inorganic additions and signed hydropower projects (Bhutan) that broaden the generation mix.; Sustained demand for baseload power supporting realisations and merchant volumes.

Risks: Execution risk on thermal expansion: timely commissioning of new units is required to validate revenue and EBITDA assumptions.; Regulatory uncertainty for nuclear projects: management is awaiting regulatory clarity before progressing nuclear plans.; Fuel-cost pass-through timing: imported-coal landed-cost increases face indexed pass-through under PPAs with possible time lags that can compress margins.; One-off and settlement risks: prior-period revenue recognition and pending compensation claim settlements could reverse or alter reported earnings.; Funding and leverage risk: ongoing capex funded by accruals and debt exposes the company to financing cost and availability fluctuations.

## 7. Investor presentation Q2FY27

Not in S3. PPT text from screener.in: `stocks/ADANIPOWER/screener/Q2FY27/ppt_Nov_2026.txt` (raw text; read for the KPIs below).

## 8. News themes since the last rebalance (DB `news_themes`, `news_since_2026-09-16.json`)

- 2026-12-09 [Corporate Developments: Expansion into Nuclear Energy; +0.7/-0.0]: Adani Power's wholly-owned subsidiary, Adani Atomic Energy Limited (AAEL), has incorporated a new wholly-owned subsidiary named Progressive-Odisha Atomic Energy Limited (POAEL) to undertake activities in the nuclear energy sector. This move indicates the company's strategic diversification and expansion into nuclear energy, potentially opening new avenues for growth and strengthening its energy po
- 2026-12-09 [Stake Sale by Major Investors and Impact on Share Price; +0.4/-0.4]: GQG Partners and Goldman Sachs Trust II sold significant stakes in Adani Power through block deals, with GQG offloading around 11.65 crore shares and Goldman Sachs selling 4.4 crore shares at Rs.181.12 per share. This led to a sharp decline in Adani Power's share price, which fell 5.5% on the day and touched an intraday low of Rs.180.20. Despite the recent correction, the stock remains up 26% year
- 2026-12-09 [Institutional Buying Interest Amid Stake Sales; +0.6/-0.1]: Following the block sales by GQG Partners and Goldman Sachs Trust II, institutional investors such as ICICI Prudential and SBI Funds have reportedly bought into Adani Power shares. This suggests continued confidence from domestic mutual funds and institutional investors despite recent selling pressure, indicating a balanced market perception and potential support for the stock.
- 2026-12-08 [Adani Power Share Price Volatility and Technical Outlook; +0.4/-0.3]: Following the large block deals by GQG Partners, Adani Power shares experienced notable intraday declines, falling close to key technical support levels around Rs.180. Analysts noted that the stock had been in a corrective phase since its all-time high in May 2026 but maintained a positive longer-term trend. The recent price dip is viewed by some as a potential buying opportunity for long-term inv
- 2026-12-08 [Bernstein's Bullish Outlook on Adani Power Amid Market Correction; +0.75/-0.1]: Brokerage Bernstein reaffirmed its 'Outperform' rating on Adani Power, highlighting strong fundamentals such as rising evening electricity prices expected in 2027 and robust demand from distribution companies. The firm views the recent share price correction as a buying opportunity ahead of the summer season. Bernstein emphasized Adani Power's favorable positioning to benefit from coal-based power
- 2026-12-08 [GQG Partners Large Share Selloff in Adani Power; +0.2/-0.6]: Investment firm GQG Partners sold a substantial stake in Adani Power Ltd, raising approximately Rs125 billion (US$1.35 billion) through the sale of around 694 million shares at a discount to market price. This selloff represented about 3.6% of the company's equity and was executed via multiple block and bulk deals on the NSE, involving various GQG funds. The transactions caused significant trading
- 2026-12-07 [Adani Realty's Interest in MHADA Goregaon Plot for Concrete Plant; +0.2/-0.3]: A plot of land (R-5) in Goregaon, originally intended by MHADA to fund the Patra Chawl rehabilitation project through a for-sale building, is now being considered for use by Adani Realty as a ready-mix concrete (RMC) plant site for five years. This shift may delay MHADA's plans to recover costs from the stalled Patra Chawl redevelopment, which MHADA took over after the original developer went bank
- 2026-12-05 [Adani Power Stock Recommendation; +0.7/-0.1]: Mehul Kothari of Anand Rathi recommends Adani Power as a buy under Rs. 200, with a target price of Rs. 210 and a stop-loss at Rs. 193. This recommendation is based on technical analysis amid a volatile market environment influenced by global uncertainties, RBI rate hikes, and sectoral trends. The recommendation suggests cautious optimism about Adani Power's near-term price appreciation potential.
- 2026-11-25 [CRISIL Credit Rating Upgrade; +1.0/-0.0]: CRISIL has upgraded the long-term credit ratings for Adani Power Ltd's various debt instruments and facilities. This includes Non-Convertible Debentures, Bank Guarantees, Working Capital Facilities, Proposed Long Term Bank Loan Facilities, and Rupee Term Loans. All these instruments have been upgraded to 'CRISIL AA+/Stable' from the previous 'CRISIL AA/Stable', indicating an improved credit profil
- 2026-11-10 [Adani Power's Odisha Project Development; +0.85/-0.05]: Adani Power is fast-tracking its proposed 2,400 MW Nilanchal Ultra Super Critical Thermal Power Plant (USCTPP) in Odisha, involving an investment of approximately ₹30,181 crore. The project, comprising three 800 MW coal-based units, is currently in the environmental clearance stage. It will utilize ultra-supercritical technology for enhanced efficiency, requiring 331.49 hectares of land and an ann
- 2026-11-05 [Long-term Power Supply Agreement; +0.9/-0.05]: Adani Power Ltd. has signed a 25-year power supply agreement with Uttarakhand Power Corporation. This agreement is for a thermal power project that will supply 1,234 MW of electricity, with a total generation capacity of 1,320 MW. The announcement positively impacted Adani Power's stock, which rose and continued its recent upward trend.
- 2026-11-04 [Adani Power Secures 25-Year Power Supply Agreement; +0.8/-0.1]: Adani Power Ltd. has signed a long-term Power Supply Agreement (PSA) with Uttar Pradesh Power Corporation Limited (UPCL) for a duration of 25 years. This agreement secures the supply of 1,234 MW net, providing Adani Power with long-term revenue visibility and stable off-take for a significant portion of its generation capacity.
- 2026-11-04 [Adani Power's Large-Scale Capacity Expansion; +0.6/-0.2]: Adani Power Ltd. has initiated a significant capital expenditure program by placing orders worth ₹28,000 crore with Bharat Heavy Electricals Limited (BHEL). These orders are for the supply of equipment and services for four new power projects, each comprising 2x800 MW units, indicating a substantial expansion of its power generation capacity.
- 2026-10-29 [Adani Power Q2FY27 Performance & Investment Outlook; +0.8/-0.0]: Adani Power's Q2FY27 results were reported to be in line with market expectations, demonstrating strong year-over-year growth percentage and providing strong, forward-looking guidance. Stock market experts, including Anuj Gupta, highlighted Adani Power's performance among Adani Group companies and recommended its shares as a core investment. Brokerages have also given a positive assessment to Adan
- 2026-10-27 [Environmental Clearance for Power Transmission Project; +0.5/-0.3]: The State Wildlife Board (SBWL) has granted approval for an Adani Power project to establish a 400-kV transmission line connecting Raipur to Tiroda. This involves allocating 136 hectares within a tiger corridor and necessitates the felling of 5,152 trees. Adani Power is mandated to deposit Rs. 447 lakh for environmental mitigation measures. The project is considered vital for India's electricity i
- 2026-10-23 [Q2 Financial Performance and Growth Drivers; +0.95/-0.0]: Adani Power Ltd. reported robust financial results for Q2, with consolidated revenue from operations reaching 194.39 billion rupees and consolidated net profit at 69.19 billion rupees. The company's quarterly profit doubled and surged, significantly beating street estimates. This strong performance was primarily driven by high power demand, increased tariffs, and one-off gains.
- 2026-10-21 [Adani Power's Earnings Outlook and Recent Performance; +0.7/-0.2]: Adani Power is projected to deliver strong Q2 FY2026-27 results, primarily driven by robust electricity demand. This follows an impressive Q1 FY2026-27 performance where profit surged by 47% to Rs. 4,867 crore, accompanied by a 17% increase in power sales and a plant load factor of 77.9%. However, potential challenges include seasonal moderation and rising coal costs, which could impact profit mar
- 2026-10-21 [Adani Power Stock Technicals and Investment Advice; +0.1/-0.7]: Adani Power's stock is currently in a downtrend, exhibiting lower highs and lower lows. Technical analysis identifies support at Rs.182-182.50 and resistance at Rs.198. Experts advise against fresh buying at current levels, recommending a sustained move above Rs.198 to signal an improving price structure. While the company is seen as a growth-oriented option for power-sector exposure, investors ar
- 2026-10-14 [Adani Power Secures LoA for 1,234 MW Power Supply; +0.9/-0.0]: Adani Power Ltd has received a Letter of Award (LoA) from UPCL for the ex-bus net supply of 1,234 MW of power. This indicates a new contract or agreement for power generation and supply, contributing to future revenue and capacity utilization.
- 2026-10-08 [Adani Power Stock Performance and Technical Outlook; +0.1/-0.6]: Adani Power shares experienced a significant crash of over 6% in intraday trade, marking the second consecutive session of decline. This downturn is primarily attributed to profit booking and broader stock market weakness. Despite being down 8% this month, the stock has shown a 26% year-to-date gain. Technical analysis indicates crucial support levels around Rs.182-183, Rs.177, and Rs.174. Experts
- 2026-10-07 [Hydropower Project Development in Bhutan; +0.85/-0.05]: Adani Power Ltd. has entered into a Shareholders Agreement with Bhutan's Druk Green Power Corp. Ltd. to develop the 770 MW Chamkharchhu-I hydroelectric project. This project, located in central Bhutan, will be implemented under a 49:51 equity partnership (Adani Power:DGPC) using a Build, Own, Operate and Transfer (BOOT) model with a 30-year concession. This marks the second major hydropower collab
- 2026-10-06 [Adani Power's Second Hydropower Project in Bhutan with Druk Green; +0.9/-0.0]: Adani Power Ltd. has signed a shareholders agreement with Bhutan's state-owned Druk Green Power Corp Ltd (DGPC) for the 770-MW Chamkharchhu-I hydroelectric project in central Bhutan. This marks their second major hydropower collaboration, following the 570-MW Wangchhu Hydroelectric Project, and is part of a broader 5,000-MW hydropower development partnership between the Adani Group and the Royal G
- 2026-09-27 [Adani Power: Merger of Subsidiaries; +0.6/-0.0]: Adani Power Ltd has completed the merger of 10 wholly-owned subsidiaries into the parent company as part of a group restructuring exercise. This corporate action became effective on September 25, 2026.
- 2026-09-25 [NCLT Approval for Subsidiary Merger; +0.8/-0.0]: Adani Power Ltd.'s share price saw a jump following the receipt of approval from the National Company Law Tribunal (NCLT) for the merger of 10 wholly-owned subsidiaries. This corporate restructuring move is perceived positively by the market, suggesting potential for operational efficiencies or simplified corporate structure.
- 2026-09-25 [Analyst Rating & Stock Performance; +0.95/-0.0]: Adani Power Ltd. has experienced a significant increase in its share price, rising over 30% in the last six months. This positive momentum is further reinforced by PL Capital initiating coverage with a 'buy' rating and projecting an additional 30% upside, indicating strong analyst confidence and a favorable outlook for the stock.
- ... 2 older items in the file

## 9. Manager comments (DB `company_comment`, read only)

none

## 10. Sub-sector KPIs the card marks (values: section B above; the card does not extract)

- **Capacity commissioned and pipeline** (`capacity_gw`, shared; infra / power_generation): GW operational; additions in the quarter vs the FY target; under construction. row in B: 18,330 MW (Q2 FY27, ok)
- **Plant availability / PLF** (`plant_availability_plf`, shared; infra / power_generation): PAF and PLF for thermal; above or below normative availability. row in B: 93% % (H1 FY27, definition_changed)
- **Regulated equity / RoE base** (`regulated_equity`, shared; infra / power_generation): growth in regulated equity (for regulated utilities). row in B:   (, not_disclosed)
- **Fuel and cost pass-through** (`fuel_cost_passthrough`, shared; infra / power_generation): under-recoveries, fuel cost trend, merchant realisation. row in B: 10,229 Rs crore (Q2 FY27, ok)
- **Receivables** (`receivable_days`, shared; infra / power_generation): discom dues and days; LPS scheme status. row in B:   (, not_disclosed)
- **Profit (low weight)** (`pat`, shared; infra / power_generation): adjusted PAT YoY. row in B: 7,019 Rs crore (Q2 FY27, definition_changed)


## 11. Last cycle

No thesis register or previous card yet (setup quarter for this system).

