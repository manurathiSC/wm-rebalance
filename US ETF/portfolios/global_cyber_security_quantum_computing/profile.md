# Global Cyber Security & Quantum Computing (SCUSNM_0008)

> **Overview (client-facing):** A barbell strategy pairing the essential defense of global cybersecurity with the disruptive upside of quantum computing.

| Field | Value |
|---|---|
| Smallcase ID | SCUSNM_0008 |
| Number of ETFs (live) | 3 |
| Number of sub-themes | 2 |
| Weighting | Equal risk contribution |
| Rebalance | Quarterly |
| Universe | Tradable and fractionable ETFs on NYSE Arca, NASDAQ, BATS |

Sources: [description.pdf](description.pdf) (current description), [US Thematic ETF.xlsx](../../data/working_files/US%20Thematic%20ETF.xlsx) tab "Quantum and cybersecurity" (selection working file, Aug 2026), [US_ETF_Universe_2026-11-27.xlsx](../../data/universe/US_ETF_Universe_2026-11-27.xlsx) (live weights, AUM, liquidity as of 27-Nov-2026).

---

## 1. What the smallcase is about

The portfolio is a **maturity barbell** with two ends:

- **Established end:** cybersecurity, a necessary and recurring spend for businesses and governments.
- **Frontier end:** quantum computing, an early-stage technology that may eventually solve some problems far faster than classical computers. It could also force a redesign of cryptography and security infrastructure, which is why it is paired with cyber.

Cybersecurity provides the foundation. Quantum adds higher-risk, long-term growth "without dominating the portfolio".

---

## 2. Sub-themes

| # | Sub-theme | What it covers (from description) | ETF(s) |
|---|---|---|---|
| 1 | Cybersecurity | Companies protecting networks, devices, identities, cloud systems, applications and data. Already a core part of business and government spending. | CIBR, BUG |
| 2 | Quantum computing | Companies developing quantum hardware, software and supporting technology. Could eventually reshape computing and how cybersecurity is built. | WQTM |

### Live weight by sub-theme (smallcase website, 30-Nov-2026)

| Sub-theme | Weight |
|---|---|
| Cybersecurity | 70.08% (CIBR 39.01 + BUG 31.05) |
| Quantum computing | 29.93% |
| **Total** | **100.01%** (rounding) |

---

## 3. Current constituents

| ETF | Name | Sub-theme | Live weight | AUM ($M) | Expense ratio | Fractionable | Passes ₹1 Cr liquidity | Delisting risk | 30D median traded value ($M) |
|---|---|---|---|---|---|---|---|---|---|
| CIBR | First Trust NASDAQ Cybersecurity ETF | Cybersecurity | 39.01% | 17,178 | 0.59% | Yes | Yes | N | 237.98 |
| BUG | Global X Cybersecurity ETF | Cybersecurity | 31.05% | 2,330 | 0.50% | Yes | Yes | N | 114.10 |
| WQTM | WisdomTree Quantum Computing Fund | Quantum computing | 29.92% | 243 | 0.45% | Yes | Yes | N | 4.95 |

Weights are taken from the smallcase website (checked 30-Nov-2026). All other columns come from the universe file dated 27-Nov-2026. All three ETFs pass the liquidity test and none has delisting risk, which makes this the cleanest of the three smallcases on implementation.

---

## 4. Why each ETF is included

The rationale is from the current description PDF. Points marked *(working file)* are extra notes from the working Excel.

### CIBR: Cybersecurity core anchor
- Targets companies meaningfully involved in cybersecurity software, network protection, identity and access management, cloud security and related infrastructure.
- Its breadth and deep liquidity justify the largest weight in the theme.
- **Trade-off:** diversified tech and industrial holdings make it less pure than a concentrated software-security fund. *(Working file:* top holdings include Cisco, Broadcom, Arista, IBM, Alphabet and Thales, alongside PANW, FTNT and CRWD. The fund targets companies with at least 50% of revenue from cybersecurity.*)*

### BUG: Cybersecurity pure-play growth sleeve
- Focuses on companies whose main business is building and running technology that prevents attacks and intrusions.
- Strips out much of the diversified hardware exposure in broader indices. This raises sensitivity to identity, endpoint, network, cloud and vulnerability-management vendors.
- **Risks:** concentration increases valuation and competitive-platform risk.
- *(Working file: BUG's cyber-revenue screen excludes Broadcom and Cisco and concentrates on Okta, PANW, Fortinet, CrowdStrike, Tenable, Qualys and Varonis. It complements CIBR by removing diversified infrastructure.)*

### WQTM: Quantum frontier sleeve
- Combines quantum pure-play developers with diversified global tech leaders: about **30% pure plays and 70% diversified** companies with quantum operations.
- This mix reduces dependence on pre-profit specialists and improves resilience, but it weakens sensitivity to a quantum breakthrough.
- The technology is still early and commercially uncertain.
- *(Working file: the 70% diversified bucket breaks down as follows.)*

| Business category | Examples in WQTM | Quantum connection |
|---|---|---|
| Cloud and computing platforms | Microsoft, Amazon, Alphabet, IBM | Cloud access to quantum computers, SDKs, hybrid classical–quantum computing |
| Semiconductors and processors | Nvidia, AMD, Intel | Control processors and hardware to run or simulate quantum systems |
| Semiconductor equipment | Applied Materials, Lam Research | Fab equipment and processes for quantum chips |
| Servers / data-centre infra | Dell, HPE | Classical infrastructure used alongside quantum machines |
| Telecommunications | Cisco, Nokia, NTT, Deutsche Telekom, SK Telecom | Quantum networking, secure comms, quantum key distribution |
| Japanese tech conglomerates | Fujitsu, NEC, Hitachi | Quantum hardware research and quantum-inspired computing |
| Photonics / specialist components | Corning and similar | Lasers, photonic interconnects and materials |

---

## 5. Methodology (from description)

1. **Universe:** all eligible tradable and fractionable ETFs on major US exchanges.
2. **Research:** combine established digital-security businesses with a measured frontier allocation to quantum. Evaluate funds on thematic purity, index construction, holdings, geography, liquidity and implementation quality. Use overlap analysis to confirm each ETF has a distinct role.
3. **Screening:** all ETFs that pass the research criteria are selected.
4. **Weighting:** equal risk contribution per ETF.
5. **Rebalance:** quarterly.

---

## 6. Working file vs live portfolio

| ETF | Working-file status (Aug 2026) | Live (Nov 2026) | Comment |
|---|---|---|---|
| CIBR | Confirmed, 70% (45% with maybes) | Held, 39.0% | Risk-parity weighting gives a much lower weight than the working-file plan |
| BUG | Listed as Confirmed (T2 pure-play growth) but **no weight assigned**. The header line says "Confirmed: CIBR, IHAK, WQTM". | Held, 31.1% | BUG replaced IHAK as the second cyber sleeve |
| IHAK | Maybe, 0% / 30% | Not held | Replaced by BUG |
| WQTM | Confirmed, 30% (25% with maybes). Liquidity was "Thin (fails ₹1 Cr)" with AUM $219M. | Held, 29.9% | Now passes ₹1 Cr liquidity with AUM $243M |

---

## 7. Holdings overlap (working file, master overlap matrix 13-Jul-2026)

| | CIBR | IHAK | WQTM |
|---|---|---|---|
| CIBR | – | 33.1% | 7.6% |
| IHAK | | – | 0.0% |
| WQTM | | | – |

**Gap:** BUG is not in the working-file overlap matrix. The CIBR–BUG overlap, which matters most for this portfolio, has not been recorded. Expect it to be material because both hold PANW, FTNT, CRWD, ZS, OKTA and CHKP.

The CIBR–WQTM overlap of 7.6% comes from shared names such as IBM, Cisco and Alphabet.

---

## 8. Open flags to carry into task 2

1. **The CIBR–BUG overlap is not measured.** The two cyber sleeves likely share many top names. The "distinct role" claim needs this number.
2. **BUG holdings are missing from the working file.** Only CIBR, IHAK and WQTM have holdings lists.
3. **Quantum purity is low.** About 70% of WQTM is mega-cap tech, semis and telecom, so the quantum sleeve behaves partly like broad large-cap tech.
4. **The weights moved a long way from the original plan,** from 70/30 cyber/quantum with CIBR alone to roughly 39/31/30 under risk parity. Quantum at about 30% sits at the edge of "without dominating".

---

## Appendix A: Top holdings of each ETF

Holdings come from the working Excel, listed in descending weight down to 80% cumulative or 25 names. **BUG is not available in the working file.** IHAK is shown for reference because it was the working-file choice.

### CIBR (as of 09-Jul-2026, source: https://stockanalysis.com/etf/cibr/holdings/)

| # | Ticker | Company | Weight | Cumulative | Business |
|---|---|---|---|---|---|
| 1 | PANW | Palo Alto Networks, Inc. | 9.10% | 9.1% | Largest pure-play network-security platform |
| 2 | FTNT | Fortinet, Inc. | 8.99% | 18.1% | FortiGate firewalls + Security Fabric |
| 3 | CRWD | CrowdStrike Holdings, Inc. | 8.22% | 26.3% | Cloud-native endpoint detection & response (Falcon) |
| 4 | CSCO | Cisco Systems, Inc. | 7.44% | 33.8% | Networking hardware + security (Duo, Splunk) |
| 5 | AVGO | Broadcom Inc. | 6.80% | 40.6% | Semis + infra software; owns Symantec/VMware |
| 6 | NET | Cloudflare, Inc. | 4.32% | 44.9% | Cloud connectivity/security (CDN, zero-trust) |
| 7 | OKTA | Okta, Inc. | 3.66% | 48.5% | Identity & access management (zero-trust SSO) |
| 8 | FFIV | F5, Inc. | 3.36% | 51.9% | Application-delivery & security controllers |
| 9 | ZS | Zscaler, Inc. | 3.02% | 54.9% | Cloud-native zero-trust security platform |
| 10 | AKAM | Akamai Technologies, Inc. | 2.96% | 57.9% | CDN + cloud security services |
| 11 | RBRK | Rubrik, Inc. | 2.81% | 60.7% | Data security & backup/recovery (cyber resilience) |
| 12 | ANET | Arista Networks, Inc. | 2.19% | 62.9% | Cloud/datacenter networking switches |
| 13 | FROG | JFrog Ltd. | 2.19% | 65.1% | DevOps software-supply-chain/artifact security |
| 14 | CHKP | Check Point Software Technologies Ltd. | 2.15% | 67.2% | Network firewalls & threat prevention |
| 15 | GEN | Gen Digital Inc. | 2.13% | 69.3% | Consumer cybersecurity (Norton, Avast) |
| 16 | DDOG | Datadog, Inc. | 2.06% | 71.4% | Cloud monitoring & security observability |
| 17 | DT | Dynatrace, Inc. | 2.01% | 73.4% | Application-performance monitoring & security |
| 18 | IBM | International Business Machines Corporation | 1.88% | 75.3% | IT services, software & security |
| 19 | NTAP | NetApp, Inc. | 1.87% | 77.2% | Data storage & management with security |
| 20 | GOOGL | Alphabet Inc. | 1.79% | 79.0% | Search/cloud; owns Mandiant/Chronicle security |
| 21 | HO | Thales S.A. | 1.76% | 80.7% | French defense electronics & cybersecurity |

### WQTM (as of 10-Jul-2026, source: https://stockanalysis.com/etf/wqtm/holdings/)

| # | Ticker | Company | Weight | Cumulative | Business |
|---|---|---|---|---|---|
| 1 | QNT | Quantinuum Inc. | 6.71% | 6.7% | Full-stack trapped-ion quantum computing |
| 2 | QBTS | D-Wave Quantum Inc. | 5.04% | 11.8% | Quantum-annealing computing |
| 3 | RGTI | Rigetti Computing, Inc. | 4.79% | 16.5% | Superconducting quantum-processor maker |
| 4 | IONQ | IonQ, Inc. | 4.16% | 20.7% | Trapped-ion quantum computing hardware |
| 5 | IBM | International Business Machines Corporation | 3.95% | 24.6% | Leading superconducting quantum program (IBM Quantum) |
| 6 | DELL | Dell Technologies Inc. | 2.84% | 27.5% | Enterprise servers/PCs (quantum-adjacent compute) |
| 7 | MSFT | Microsoft Corporation | 2.83% | 30.3% | Cloud (Azure Quantum) & software |
| 8 | 6702 | Fujitsu Limited | 2.81% | 33.1% | Japanese IT services; quantum-computing R&D |
| 9 | AMZN | Amazon.com, Inc. | 2.76% | 35.9% | Cloud (AWS Braket quantum service) |
| 10 | QUBT | Quantum Computing Inc. | 2.71% | 38.6% | Photonic quantum computing & sensing |
| 11 | GOOGL | Alphabet Inc. | 2.68% | 41.3% | Google Quantum AI (superconducting qubits) |
| 12 | NVDA | NVIDIA Corporation | 2.67% | 44.0% | AI GPUs; quantum-simulation platform (CUDA-Q) |
| 13 | AMD | Advanced Micro Devices, Inc. | 2.62% | 46.6% | CPUs/GPUs/AI accelerators |
| 14 | INTC | Intel Corporation | 2.61% | 49.2% | Semiconductors; silicon-spin quantum research |
| 15 | CSCO | Cisco Systems, Inc. | 2.43% | 51.6% | Networking hardware; quantum-networking research |
| 16 | 6701 | NEC Corporation | 2.42% | 54.0% | Japanese IT/networking; quantum-annealing research |
| 17 | INFQ | Infleqtion, Inc. | 2.39% | 56.4% | Neutral-atom quantum computing & sensing |
| 18 | 6501 | Hitachi, Ltd. | 2.28% | 58.7% | Japanese conglomerate; quantum research |
| 19 | AMAT | Applied Materials, Inc. | 2.22% | 60.9% | Semiconductor fab-equipment maker |
| 20 | 9432 | NTT, Inc. | 2.22% | 63.1% | Japanese telecom; quantum-networking research |
| 21 | XNDU | Xanadu Quantum Technologies Limited | 2.21% | 65.3% | Photonic quantum computing (Canada) |
| 22 | DTE | Deutsche Telekom AG | 2.15% | 67.5% | German telecom operator |
| 23 | 17670 | SK Telecom Co., Ltd. | 1.98% | 69.5% | Korean telecom; quantum-cryptography |
| 24 | LRCX | Lam Research Corporation | 1.90% | 71.4% | Semiconductor wafer-fab equipment |
| 25 | NOKIA | Nokia Oyj | 1.88% | 73.3% | Finnish telecom-network equipment maker |

### IHAK (as of 13-Jul-2026, source: https://stockanalysis.com/etf/ihak/holdings/)

| # | Ticker | Company | Weight | Cumulative | Business |
|---|---|---|---|---|---|
| 1 | TENB | Tenable Holdings, Inc. | 5.17% | 5.2% | Vulnerability / exposure management (Nessus) |
| 2 | VRNS | Varonis Systems, Inc. | 5.10% | 10.3% | Data security / data-access governance |
| 3 | QLYS | Qualys, Inc. | 5.07% | 15.3% | Cloud-based vulnerability management & compliance |
| 4 | PANW | Palo Alto Networks, Inc. | 4.46% | 19.8% | Largest pure-play network-security platform |
| 5 | OKTA | Okta, Inc. | 4.32% | 24.1% | Identity & access management (zero-trust SSO) |
| 6 | S | SentinelOne, Inc. | 4.27% | 28.4% | AI-driven endpoint detection & response |
| 7 | NTSK | Netskope, Inc. | 4.25% | 32.6% | Cloud security / SASE platform |
| 8 | BB | BlackBerry Limited | 4.19% | 36.8% | Cybersecurity software (Cylance) + QNX/IoT |
| 9 | CRWD | CrowdStrike Holdings, Inc. | 4.12% | 40.9% | Cloud-native endpoint detection & response (Falcon) |
| 10 | FTNT | Fortinet, Inc. | 4.08% | 45.0% | FortiGate firewalls + Security Fabric |
| 11 | ZS | Zscaler, Inc. | 3.99% | 49.0% | Cloud-native zero-trust security platform |
| 12 | ATEN | A10 Networks, Inc. | 3.64% | 52.7% | Application-delivery & DDoS security appliances |
| 13 | SAIC | Science Applications International Corporation | 3.64% | 56.3% | US government IT & defense services |
| 14 | CHKP | Check Point Software Technologies Ltd. | 3.63% | 59.9% | Network firewalls & threat prevention |
| 15 | YOU | Clear Secure, Inc. | 3.58% | 63.5% | Identity verification / biometric screening |
| 16 | 2345 | Accton Technology Corporation | 3.47% | 67.0% | Taiwanese networking/switch hardware maker |
| 17 | ALRM | Alarm.com Holdings, Inc. | 3.43% | 70.4% | Cloud smart-home/business security monitoring |
| 18 | 4704 | Trend Micro Incorporated | 3.39% | 73.8% | Japanese endpoint & cloud security software |
| 19 | CACI | CACI International Inc | 3.31% | 77.1% | US defense/intelligence IT services |
| 20 | CALX | Calix, Inc. | 3.23% | 80.3% | Broadband access platforms & software for ISPs |

