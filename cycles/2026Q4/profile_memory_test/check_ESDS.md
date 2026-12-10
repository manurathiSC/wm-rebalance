# ESDS: memory draft vs Sep-26 quarter documents

Checked 2026-12-09. Only these documents were used:
- PPT = `cycles/2026Q4/stocks/ESDS/screener/Q2FY27/ppt_Nov_2026.txt` (Q2 FY27 investor presentation, 02-Nov-2026). "p" = the `--- page N ---` marker in the txt. The printed slide number is one less.
- CC = `cycles/2026Q4/stocks/ESDS/concall/Q2FY27/Main_ESDS_Q2FY27_6aef697e5fc8280d73ce3768.json` (chunked concall of 02-Nov-2026, a JSON list). "ch N" = list index. The transcript repeats passages across neighbouring chunks, so the index given is the first one that has the text.
- SUM = `OverallSummary_ESDS_Q2FY27_6aef697e5fc8280d73ce3768.txt` in the same folder.
- SCR = `cycles/2026Q4/stocks/ESDS/screener/page.html`, "About" and "Key Points" boxes (lines 569-586).

## 1. Claims

| # | Draft claim (conf) | Verdict | What the documents say | Source |
|---|---|---|---|---|
| 1 | Data centres + managed cloud: Nashik-based; own DCs (Nashik, Mumbai, Bengaluru); eNlight cloud; govt and BFSI clients (medium) | partly | **Nashik:** confirmed. ESDS started in Nashik in 2005 as a web-hosting and managed-services provider; the Nashik DC opened in 2010. **DC list incomplete (3 of 5):** "Number of Data Centres: 5" — Nashik (2010), Airoli, Navi Mumbai (2023; Mahape servers moved there in 2024), Bengaluru (2020, with STPI), Mohali (2022, with STPI) and Noida (2025). Bengaluru and Mohali are STPI-partnership sites, an "asset-light" model, not owned: ESDS runs 3 of STPI's 6 tier-3 DCs. **eNlight is outdated:** rebranded SWARAJ Cloud from June 2026. **Clients:** the largest customer group is **Enterprise, 46.4% of H1 FY27 revenue (50.1% in Q2)**, then BFSI 27.6% and Government 26.0% (Q2: 23.4% and 26.5%). "Govt and BFSI clients" leaves out the biggest group. **"Managed cloud" lumping:** the company reports three service lines, IaaS 50.5%, Managed Services 31.2% and SaaS 18.3% of H1. | PPT p7, p9, p20, p21, p22, p25, p27, p28 |
| 2 | Listing: "I recall a DRHP around 2021 that did not go ahead; I do not know when it listed" (low) | not_in_docs | No document mentions a 2021 DRHP. The documents say ESDS **listed on 4 September 2026** on NSE and BSE (BSE scrip 544898, NSE symbol ESDS) through an IPO fresh issue of **Rs 7,200 mn**, issue date 4-Sep-2026. Rs 469.1 mn has been used and Rs 6,730.9 mn is unused (in FDs and the monitoring account). The first earnings call was 25-Sep-2026. Screener's Key Points cite a DRHP whose file name is dated 31-Mar-2025 (`ESDS_DRHP_20250331...`). | PPT p1, p6, p7, p8; CC ch 10, ch 45; SCR line 578 |
| 3 | Software: "some software / ERP products for govt" (low) | partly | SaaS is a reported service line: Rs 497.7 mn in H1 FY27 against Rs 335.6 mn (+48%), 18.3% of H1 revenue and 21.6% of Q2. Government work is one part ("G-SaaS": smart metering, e-governance, smart city, smart farming/Famrut, STPI collaboration). Most of the SaaS list is security and infrastructure tools: WAF, vulnerability scanners, VPN, DC monitoring suite, the SPOCHUB marketplace, and SWARAJ products (GPU monitoring, Bodhi AIOps, Garuda APM, WAF, Web VPN, IoT, Meet). ERP is not mentioned. | PPT p9, p12, p14, p29; CC ch 23 |

## 2. KPIs

| KPI id | Disclosed? | Company's exact name | Page | Sep-26 quarter value |
|---|---|---|---|---|
| dc_capacity (MW or racks) | no | Only "Number of Data Centres" is given; no MW or racks for the India DCs | PPT p22; CC ch 166, ch 184 | 5 data centres (same in all periods shown). Three more DCs are "up and running in next two to three months". The only MW figure is the Sharon AI cluster in Sydney: 16 MW, 8,202 GPUs, which ESDS does not own. ESDS is "acquiring data centers with ... 50-megawatt, 100-megawatt" power. |
| utilisation | partly (verbal only) | "utilizing close to 85% of our existing data centers" (CFO) | CC ch 164-171 (raw text at ch 171) | About 85%. Not in the PPT. |
| cloud_revenue_growth | yes, with a label problem | "Cloud Services & Cloud Computing", inside the IaaS split | PPT p11 | By the order of the PPT legend, cloud was Rs 220.1 mn in H1 FY26 and Rs 298.8 mn in H1 FY27 (+35.8%); Q1 FY27 Rs 139.7 mn, Q2 Rs 162.9 mn (+16.6% QoQ). An analyst on the call read it the other way: "cloud services fell 9% Q-on-Q", which matches the other series (543.9 to 493.2 = -9.3%) (CC ch 106). The H1 and quarter series also do not reconcile (H1 1,372.8 vs Q1+Q2 1,339.8). Treat the label as uncertain and confirm with the company. |
| order_book_or_contracted_revenue | partly | "Contract value" (Sharon AI) and "pipeline"; no order book for the core business | PPT p12; CC ch 87-94, ch 105-106, ch 119-125 | Sharon AI contract: **USD 1,250 mn (~Rs 118,312.5 mn)**; 8,208 NVIDIA B300 GPUs; 5 years plus a 2-year option; take-or-pay. Expected customer billing is about Rs 288 cr a month. India pipeline is Rs 3,000 cr, mostly AI IaaS, and not contracted. |
| customer_count | yes | "Total Customer Number" | PPT p20, p21, p27 | Q2 FY27 **1,709**, down from 2,216 in Q1. H1 FY27 2,545 vs 1,850. Management is moving small customers to a "virtual subsidiary" and wants to keep only 400-500 in ESDS (CC ch 106). |
| ebitda_margin | yes | "EBITDA Margin (%)" | PPT p19, p22 | Q2 FY27 **41.8%** vs 52.0% in Q2 FY26 and 41.9% in Q1. H1 41.8% vs 46.4%. Excluding Rs 23.4 mn of IPO marketing costs, Q2 EBITDA would be Rs 601.0 mn (PPT p23 note). |
| capex_plan | yes | "Objects of the issue"; "capex" (verbal) | PPT p8; CC ch 87 | IPO object: Rs 5,760 mn for "purchase and installation of cloud computing equipment and data centre infrastructure", none used yet. India: Rs 1,500 cr of capex from IPO money and customer advances. 1,150-1,200 GPUs in India by Jun-Jul 2027, with more in Aug-Sep. |
| govt_receivables (days) | partly | "Days Sales Outstanding (DSO)", company-wide only | PPT p22 | DSO 82 days in Q2 FY27 (87 in Q1, 81 in Q2 FY26). No split for government receivables. |

## 3. Missed (what the company leads with that the draft lacks)

| # | Missed item | Detail | Page |
|---|---|---|---|
| 1 | **The Sharon AI GPU deal will reshape the P&L** | ESDS signed an AI cloud agreement with an Australia-based neocloud (Sharon AI): 8,208 B300 GPUs in a 16 MW Sydney data centre, worth USD 1,250 mn. ESDS has a 5-year commitment to Sharon with the rate locked for 7 years; the deck says "5 years + option to extend 2". Pricing is $3.50 per GPU-hour against about $7 in today's market. Go-live was expected in early to mid-Dec-2026, with one month booked in Q3 FY27. Expected billing is about **Rs 288 cr a month, about 6x the company's whole Q2 revenue (Rs 138 cr)**. Expected PAT is Rs 50-60 cr a month, a 16-18% PAT margin against 26-27% domestically. ESDS's liability to Sharon is Rs 3,000 cr a year. | PPT p12; CC ch 52-66, ch 99-106, ch 175-184; SUM |
| 2 | GPUaaS / AI-factory pivot and customer advances | GPUaaS launched Nov-2025. Subsidiary SPOCHUB received an advance of **Rs 11,766.35 mn** from an overseas enterprise customer for a GPUaaS project. ESDS paid Sharon AI an advance of USD 140 mn, matched on the other side by customer advances. Other liabilities are about Rs 670 cr non-current and Rs 1,900 cr current. Management talks to the top 17-18 AI labs and has partners in the US, Korea, Taiwan and Sweden. | PPT p11, p12; CC ch 109-125 |
| 3 | India AI-factory expansion and power | India pipeline Rs 3,000 cr, mostly AI IaaS from defence PSUs, government, enterprises and banks. Rs 1,500 cr of capex. First smaller AI factory in India by Jun-Jul 2027, targeting about Rs 1,000 cr of annual revenue. Acquiring DCs with 50-100 MW of power. A stated strategy to control 1 GW of power. | CC ch 87-94, ch 119-153, ch 198-204 |
| 4 | Listing and cash | IPO and listing on 4-Sep-2026 with a Rs 7,200 mn fresh issue, Rs 6,730.9 mn unused. Cash and equivalents were Rs 16,368 mn plus other bank balances of Rs 3,420 mn at 30-Sep-2026; these include IPO FDs and customer advances, so this is not free cash. | PPT p8; CC ch 45-51 |
| 5 | Three service lines with different trends | H1 IaaS Rs 1,372.8 mn (+52%), Managed Services Rs 849.4 mn (**-10% YoY**, from Rs 946.9 mn), SaaS Rs 497.7 mn (+48%). The draft has no Managed Services line and does not see it shrinking. Management: "Managed Services and SaaS funnel is not as promising as the AI infra funnel". | PPT p9, p11, p13, p14, p20; CC ch 122, raw text at ch 128 |
| 6 | Customer pruning | Customers fell from 2,216 to 1,709 QoQ. Small customers are moving to an internal "virtual subsidiary"; ESDS keeps 400-500, possibly 250-300 later. 50-60 customers were asked to exit. On the call an analyst noted that BFSI revenue fell QoQ: its share dropped from 33.4% to 23.4%. | PPT p21; CC ch 101-111 |
| 7 | Enterprise is the largest customer segment | H1 FY27: Enterprise 46.4%, BFSI 27.6%, Government 26.0%. In H1 FY26 it was 58.4%, 12.9% and 28.7%. | PPT p20, p21, p27 |
| 8 | STPI asset-light model and community clouds | ESDS runs 3 of STPI's 6 tier-3 DCs. Community clouds as of Jun-2026: Government 104 clients, BFSI 115 banks across 1,045 branches, SAP HANA 113 organisations. MeitY STQC-empanelled. The Mudra Yojana scheme runs on its government cloud. | PPT p11, p25, p28 |
| 9 | Five DCs, including Mohali and Noida; Mahape closed | Covered under claim 1. Three more DCs are adding capacity within 2-3 months. | PPT p7, p22; CC ch 166 |
| 10 | Margin compression YoY | Q2 EBITDA margin was 41.8% vs 52.0% (-1,029 bp). Other expenses were up 182% YoY (Rs 507.8 mn vs Rs 179.9 mn). Revenue +47.5% YoY, PAT +40.7%. | PPT p19, p22, p23 |
| 11 | Retention and customer metrics the company leads with | Revenue retention rate 86.7% (H1) and 89.7% (Q2). Revenue from existing customers 80.9%. 980 employees, 91 in R&D. Patented vertical auto-scaling (US 2015, India 2022). | PPT p6, p20, p27, p29, p30 |
| 12 | Domestic revenue outlook | Management hopes domestic revenue of about Rs 500 cr will "triple or quadruple in the next one or two years". | CC ch 88-94 |
| 13 | Rebrand and AI stack | eNlight became SWARAJ Cloud in Jun-2026. SWARAJ Bodhi (AIOps) and Garuda (APM). The company calls itself "AI-enabled sovereign" cloud. Screener About: "India's enterprise cloud, GPU, data centre and AI infrastructure". | PPT p7, p12; SCR line 570 |

## 4. template_fit, valuation and listing

**When and how did ESDS list?** By IPO. It listed on NSE and BSE on **4 September 2026** with a fresh issue of Rs 7,200 mn, issue date 4-Sep-2026 (PPT p8; CC ch 10: "We became a listed company on 4th September this year"). The documents say nothing about a 2021 DRHP. Screener links a DRHP file dated 31-Mar-2025.

**template_fit (draft: platform_operator, partly_fits, "DC owner plus managed cloud / software; not a pure DC platform").** "partly_fits" is supported, but for a different reason than the draft gives.
- **Today:** ESDS is a cloud and IT-services company with a small DC footprint (5 DCs, 2 of them run with STPI) and about 50% IaaS revenue, including colocation. Managed Services (31%, shrinking) and SaaS (18%) are services businesses, not DC-platform economics.
- **From Q3 FY27:** the dominant line will be the Sharon AI GPU contract, a back-to-back lease of contracted capacity. ESDS pays Sharon about Rs 3,000 cr a year and bills its customers about Rs 288 cr a month, take-or-pay, in a Sydney DC it does not own, at a 16-18% PAT margin. That is a GPU-capacity intermediary, not a DC owner-operator.
- The template should treat ESDS as a hybrid: core India cloud, managed services and SaaS, plus contracted GPUaaS. The "DC owner" framing is the weakest part of the draft.

**valuation (draft: EV/EBITDA; EV per MW of DC capacity).**
- **EV per MW: not supportable.** No MW or rack capacity is disclosed for the India DCs. The only MW figure (16 MW) is a facility ESDS neither owns nor operates as landlord.
- **EV/EBITDA on reported numbers will mislead.** The blended margin will fall from about 42% EBITDA as the low-margin GPU pass-through revenue (about Rs 3,456 cr a year) consolidates.
- **Use instead:** a sum of the parts:
  - the core India business (about Rs 500-550 cr of revenue, about 42% EBITDA) on EV/EBITDA or P/E;
  - the Sharon contract as contracted cash flow (Rs 50-60 cr a month of PAT over 5 years), discounted for counterparty, go-live and execution risk;
  - pipeline optionality valued separately.
- Net cash must exclude customer advances and the matching prepaid-advance assets: about Rs 11,766 mn from the SPOCHUB customer, against the USD 140 mn paid to Sharon.

## 5. Score

- Claims (3): confirmed 0 / partly 2 / wrong 0 / outdated 0 / not_in_docs 1. Inside claim 1, the eNlight name is outdated and the DC list is incomplete.
- KPIs (8): disclosed yes 4 / partly 3 / no 1
- Missed items: 13
