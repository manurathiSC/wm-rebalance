# DC Theme Portfolio — Scoring Rules

> Single source of truth for all scoring logic in the DC Theme Portfolio Report.
> Any changes to scores in `generate_dc_report.py` or `generate_dc_html.py` must be reflected here first.

---

## 1. Whole Business Score (WB Score) — 0 to 100

A quantitative composite scoring the attractiveness of a company as a **whole business** (not just its DC angle). Cross-sector comparability is achieved through factor percentile ranks.

### Formula

```
WB Score = Quant Sub-Score (max 45)
           + News Sentiment (max 10)
           + Broker Consensus (max 25)
           + MF Accumulation (max 20)
           − Penalty (0 or −10)
```

Total clamped to [0, 100].

---

### 1a. Quant Sub-Score (0–45)

Factor percentile ranks from the Windmill Postgres DB (`scores_*_clean_scores` tables, latest rebal date).
Percentile ranks are cross-universe (all ~550 stocks in the DB), so a 70th-percentile rank means the stock beats 70% of all tracked stocks on that factor.

| Factor | Weight | Max Sub-Score | Source |
|--------|--------|---------------|--------|
| Momentum | ×15 | 15 | `scores_momentum_clean_scores` |
| STG (Short-Term Growth) | ×12 | 12 | `scores_short_term_growth_clean_scores` |
| Quality | ×10 | 10 | `scores_quality_clean_scores` |
| Value | ×8 | 8 | `scores_value_clean_scores` |

**Calculation:** `sub = percentile_rank (0.0–1.0) × weight`

**Rationale for weights:** Momentum > STG reflects that price-verified growth is more signal-rich than estimated growth alone. Quality > Value reflects preference for structural business quality over near-term cheapness in a thematic portfolio.

**Why Quant = 45pts max:** Quant data covers all tickers with no gaps. It anchors the score. The remaining 55pts reward additional institutional conviction signals (news, brokers, MFs).

---

### 1b. News Sentiment Sub-Score (0–10)

From news themes retrieved in the past ~3 months (`news-themes` S3 Vector index).

```
avg_pos = mean(positive_score) across all news themes for the ticker
avg_neg = mean(negative_score) across all news themes for the ticker
news_sub = max(0, min(10, (avg_pos − avg_neg + 1) / 2 × 10))
```

**Interpretation:**
- If `avg_pos = avg_neg` → `news_sub = 5` (neutral baseline)
- If `avg_pos = 1, avg_neg = 0` → `news_sub = 10` (max positive)
- If `avg_pos = 0, avg_neg = 1` → `news_sub = 0` (max negative)
- Linear interpolation between these endpoints

**No news data:** Default to `avg_pos = avg_neg = 0.5` → `news_sub = 5`

---

### 1c. Broker Consensus Sub-Score (0–25)

From `rebal_data_bank.buy_ratio` (Windmill DB). No analyst count weighting — each ticker gets the same max contribution.

```
broker_sub = buy_ratio (0.0–1.0) × 25
```

**Interpretation:**
- `buy_ratio = 1.0` (all analysts say Buy) → 25 pts
- `buy_ratio = 0.6` (60% Buy) → 15 pts
- `buy_ratio = 0` (no buys) → 0 pts

**No analyst data:** `buy_ratio = 0` → `broker_sub = 0`

---

### 1d. MF Accumulation Sub-Score (0–20)

Measures whether institutional investors (mutual funds) are adding or reducing positions. Uses `delta_buy` from `rebal_data_bank` (change in MF buy ratio vs 3 months ago, stored as 0.0–1.0 decimal).

```
delta_buy_pp = delta_buy × 100     # convert to percentage points
mf_sub = max(0, min(20, (delta_buy_pp + 2) / 4 × 20))
```

**Inflection points:**
- `delta_buy_pp = −2pp` → `mf_sub = 0` (steady distribution = 0)
- `delta_buy_pp = 0pp` → `mf_sub = 10` (flat = neutral = 50%)
- `delta_buy_pp = +2pp` → `mf_sub = 20` (max accumulation = full points)
- Scores below −2pp or above +2pp are clamped

**Rationale:** +2pp MF accumulation in 3 months is a strong institutional signal. The formula gives full credit at that inflection and zero at −2pp distribution, with smooth linear interpolation.

---

### 1e. Penalty (0 or −10)

```
penalty = −10 if (debt_to_equity_2024 > 2.0 AND roce_2024 < 10%) else 0
```

Applied for companies with high financial leverage combined with poor capital efficiency — a combination that signals structural distress.

---

### 1f. WB Score Interpretation

| WB Range | Signal |
|----------|--------|
| 70–100 | Strong — high conviction across multiple dimensions |
| 55–70 | Positive — majority signals aligned |
| 40–55 | Mixed — some strength but notable gaps |
| Below 40 | Weak — limited institutional/quant support |

---

## 2. DC Conviction Score (DCS) — 0 to 10

Scores the strength of evidence that a company has a **meaningful data centre business or exposure**.

### Formula (4-source version)

```
DCS = DC Fit Tier Score
     + Best Source Grade Score
     + Breadth Bonus
     (capped at 10)
```

---

### 2a. DC Fit Tier (from universe classification)

| DC Fit | Score |
|--------|-------|
| Pure Play | 4 |
| High | 3 |
| Medium | 2 |
| Low | 1 |

---

### 2b. Best Source Grade Score

From the per-source DC assessment (see Section 3). Takes the best grade across all 4 sources.

| Grade | Score |
|-------|-------|
| A — Quantified | 3 |
| B — Mentioned | 2 |
| C — Inferred | 1 |
| D — Not found | 0 |

---

### 2c. Breadth Bonus

Rewards corroboration across multiple independent sources.

```
sources_with_B_or_better = count of sources (Concall / PPT / News / Broker) with grade A or B
breadth_bonus = 2 if sources_with_B_or_better ≥ 3
              = 1 if sources_with_B_or_better == 2
              = 0 otherwise
```

---

### 2d. DCS Interpretation

| DCS | Signal |
|-----|--------|
| 9–10 | Very high — quantified DC revenue/capacity, multi-source corroboration |
| 7–8 | High — DC explicitly discussed, 2+ sources aligned |
| 5–6 | Medium — DC mentioned, limited specificity or single source |
| 3–4 | Low — only thematic fit, no direct evidence |
| 1–2 | Very low — DC angle is inferential only |

---

## 3. Per-Source DC Assessment — A/B/C/D per source

Each data source is independently assessed for evidence of DC exposure. Four sources: **Concall**, **PPT**, **News**, **Broker**.

### Grade Definitions

| Grade | Meaning | Criteria |
|-------|---------|----------|
| A | Quantified | DC revenue, capacity (MW/rack), order book, or % share cited with specific numbers |
| B | Mentioned | DC discussed by name in management commentary, slides, news themes, or broker thesis — no specific numbers |
| C | Inferred | No direct DC mention; DC exposure is inferred from the company's classification in the theme universe |
| D | Not found | No DC data in this source, and company classification does not strongly suggest DC |

### Detection Patterns

**DC Keywords** (case-insensitive match): `data centre`, `data center`, `dc`, `hyperscale`, `colocation`, `ai infrastructure`, `gpu cloud`, `data hall`, `colo`, `ai campus`

**Quantification Patterns** (regex): `\d+\s*mw`, `₹\s*[\d,]+\s*cr`, `\d+%.*data cent`, `data cent.*\d+%`, `\d+\s*rack`

### Per-Source Logic

**Concall Grade:** Check concall positive/negative themes + summary text for DC keywords and quantification patterns.

**PPT Grade:** Check DC extraction results (dc_data.ppt and dc_data.search) plus any DC keywords in all PPT slide texts.

**News Grade:** Check whether any news theme's `theme_name` or `theme_details` contains DC keywords; check for quantification in news text.

**Broker Grade:** Check `investment_hypothesis` text for DC keywords and quantification; also check `catalysts` and `risk_factors` text.

### Fallback Rule (C grade)

If overall grade would be D but the company's DC Fit classification is `Pure Play` or `High`, upgrade to C — the thematic classification itself implies DC exposure even if no indexed source confirms it.

---

## 4. Portfolio Tier Assignment

Based on WB Score and DC Conviction Score:

| Condition | Tier |
|-----------|------|
| ASM or GSM flag | EXCLUDE (regardless of scores) |
| WB ≥ 65 AND DC ≥ 5 | Tier 1 — High Conviction |
| WB ≥ 50 AND DC ≥ 3 | Tier 2 — Medium Conviction |
| WB ≥ 40 | Tier 3 — Watch |
| All others | Tier 3 — Watch |

Quality factor refinement:
- Quality percentile ≥ 70% AND WB ≥ 55 → upgrade Watch → Tier 2
- Quality percentile < 25% AND WB < 45 → downgrade Tier 1 → Tier 2

---

## 5. LLM Qualitative Signal Panel

Four dimensions scored by Claude as a qualitative judge using cached concall, news, and broker data. **These scores are informational only — not fed into WB Score or DC Score.**

Scores are saved to `scripts/eval/results/llm_scores.json`.

### Dimensions

| Code | Full Name | Source Data | What It Measures |
|------|-----------|-------------|-----------------|
| MNQ | Management Narrative Quality | Concall positive themes | How specific, quantified, and forward-looking management's growth narrative is |
| RTS | Risk Transparency & Severity | Concall negative themes | How clearly and specifically management discloses business risks |
| BCS | Broker Catalyst Specificity | Broker catalysts + risk factors | How concrete and actionable broker research is for this stock |
| NNQ | News Narrative Quality | News themes | Quality and relevance of public news coverage |

Scores are **cross-industry** (not sector-relative). All 47 stocks are scored on the same absolute rubric so that a score of 7 means the same whether the company is a telecom or a solar EPC.

---

### 5a. MNQ — Management Narrative Quality (1–10)

Evaluates the quality of management's forward-looking narrative from concall **positive themes**.

| Score | Criteria |
|-------|----------|
| 9–10 | 3+ specific positive themes with concrete numbers (order book size, revenue target, margin guidance, capacity additions); management clearly articulates growth levers with quantification; strategic direction is unambiguous |
| 7–8 | 2+ themes with some specificity; growth drivers named with partial quantification (e.g., "margins expected to improve by 100-150bps"); clear business momentum |
| 5–6 | Narrative present but mostly qualitative; growth levers mentioned without numbers; positive but generic ("strong demand environment", "robust pipeline") |
| 3–4 | Very generic or limited themes; management focuses on current state rather than forward trajectory; 1 weak theme or all themes are descriptive rather than forward-looking |
| 1–2 | No concall data available; or concall retrieved but no positive themes; or all themes are trivially brief |

---

### 5b. RTS — Risk Transparency & Severity (1–10)

Evaluates how clearly and specifically management discloses risks from concall **negative themes**. Higher score = management is transparent about real and significant risks.

| Score | Criteria |
|-------|----------|
| 9–10 | 3+ negative themes with specific risk names (e.g., "margin pressure from imported raw material costs", "execution delay on Project X"); at least one risk quantified (e.g., "100bps headwind"); management provides mitigation plans |
| 7–8 | 2+ specific risk themes; risks named concretely if not fully quantified; shows genuine self-awareness about challenges |
| 5–6 | Some risks disclosed but vague; analyst Q&A reveals concerns management glossed over; risk transparency is partial |
| 3–4 | Minimal risk disclosure; only standard boilerplate risks; management seems to be managing message rather than informing investors |
| 1–2 | No concall data; or zero negative themes retrieved; or all negative themes are trivially minor |

---

### 5c. BCS — Broker Catalyst Specificity (1–10)

Evaluates how concrete and actionable broker research is for this stock from **broker catalysts and risk factors**.

| Score | Criteria |
|-------|----------|
| 9–10 | 3+ specific, named catalysts (e.g., "order book from NTPC Phase 3", "Nxtra DC capacity going live Q3FY27") with clear trigger conditions; risk factors equally specific; strong investment thesis |
| 7–8 | 2–3 concrete catalysts with reasonable specificity; adequate risk list; thesis is differentiated and not generic |
| 5–6 | Some catalysts present but generic ("revenue growth", "margin expansion" without specific triggers); basic risk framework |
| 3–4 | 1 vague catalyst or only generic framework; coverage is shallow; investment thesis not clearly differentiated |
| 1–2 | No broker data available in index |

---

### 5d. NNQ — News Narrative Quality (1–10)

Evaluates the quality and substance of public news coverage from **news themes** (past 3 months).

| Score | Criteria |
|-------|----------|
| 9–10 | 4+ distinct news themes with substantive, company-specific content; themes cover different aspects of the business (orders, financials, strategy, DC angle); strong consistent signal |
| 7–8 | 3+ themes with meaningful content; good coverage of recent developments; themes are specific rather than generic |
| 5–6 | 2–3 themes with moderate specificity; some coverage gaps; mixed or unclear signal |
| 3–4 | 1–2 themes or themes are generic/superficial; limited insight into actual business developments |
| 1–2 | No news data; or single irrelevant news theme |

---

### 5e. LLM Score Display

Shown as a separate **QUALITATIVE SIGNALS** panel in both markdown and HTML reports.

Format:
```
MNQ: X/10  [Management Narrative Quality] — [1 line rationale]
RTS: X/10  [Risk Transparency & Severity]  — [1 line rationale]
BCS: X/10  [Broker Catalyst Specificity]   — [1 line rationale]
NNQ: X/10  [News Narrative Quality]        — [1 line rationale]
```

**Important:** LLM scores are subjective quality assessments. They are not inputs to WB or DC scores, and should not be used mechanically. They are intended to help analysts quickly identify where qualitative research is strong vs. where it is shallow.

---

### 5f. Combined QS Score — 0 to 10

Aggregates MNQ, RTS, BCS, NNQ into a single composite qualitative signal score. **Informational only — not fed into WB or DC scores.**

Each component is **directionally adjusted** before weighting: RTS is inverted (severe risks penalise QS), BCS is adjusted by the broker's risk-to-catalyst ratio, and NNQ is blended with news sentiment direction.

#### Formula

```
QS Raw = MNQ × 3.0
       + BCS_adj × 2.5          (BCS reduced by up to 3pts when broker is risk-heavy)
       + NNQ_adj × 2.0          (NNQ blended 60% coverage quality + 40% sentiment direction)
       + (10 − RTS) × 1.5       (RTS inverted: high severity = penalty)
QS Score = round(QS Raw / 9, 1)   (range 0–10; max raw = 90)
```

#### Component Adjustments

**MNQ (Mgmt Narrative Quality) — positive, unchanged**
- Weight ×3.0 (max 30)
- Management's forward-looking narrative is the most direct signal of business momentum; high score is unambiguously good

**BCS_adj (Broker Catalyst vs Risk Balance) — adjusted for risk-factor load**
- Weight ×2.5 (max 25 on raw BCS; adjustment reduces effective sub-score)
- `risk_ratio = risk_factor_count / (catalyst_count + risk_factor_count)`
- `BCS_deduction = risk_ratio × 3` → up to −3 pts when broker lists only risk factors
- `BCS_adj = max(1, BCS − BCS_deduction)`
- **Why:** A broker who lists 10 risk factors for every 1 catalyst is signalling a high-risk thesis. The raw BCS score (which measures research quality, not net signal) is penalised to reflect this risk imbalance.

**NNQ_adj (News Quality × Sentiment Direction) — blended with sentiment**
- Weight ×2.0 (max 20 on adjusted score)
- `news_dir = (avg_pos − avg_neg + 1) / 2 × 10` — same formula as the WB News sub-score (0–10, neutral = 5)
- `NNQ_adj = NNQ × 0.6 + news_dir × 0.4`
- **Why:** High-quality news coverage that is predominantly negative is still informative, but it is a negative signal for the investment case. The 60/40 blend preserves coverage quality at 60% weight while letting sentiment direction shift the score meaningfully. Strongly negative news (news_dir ≈ 2) on good coverage (NNQ = 8) yields NNQ_adj ≈ 5.6 — a moderate score reflecting the mixed picture.

**RTS Inverted (Risk Severity → Penalty) — inverted**
- Weight ×1.5 (max 15 on inverted score)
- `rts_contribution = (10 − RTS) × 1.5`
- High RTS (9–10): severe, quantified risks disclosed → low contribution (0–1.5)
- Low RTS (1–2): trivial or no risks → high contribution (12–13.5)
- **Why:** The RTS score measures how severe and specific the disclosed risks are. A company with "margin pressure of 100bps, execution delay on Project X" is in a materially worse investment position than one with no disclosed risks — even though management transparency is good. The inversion ensures QS reflects the investment signal, not the governance quality signal.

#### Defaults for missing data

| Situation | Default | Effect |
|-----------|---------|--------|
| No concall data | MNQ = 5, RTS = 5 | RTS_inv contribution = (10−5)×1.5 = 7.5 (neutral) |
| No broker data | BCS = 5, cat=0, risk=0 | No BCS adjustment; BCS_adj = 5 |
| No news data | NNQ = 5, avg_pos = avg_neg = 0.5 | news_dir = 5; NNQ_adj = 5×0.6 + 5×0.4 = 5 |

All defaults produce a neutral QS ≈ 5.6 — not a strong signal either way.

#### QS Score Interpretation

| QS Range | Signal |
|----------|--------|
| 8–10 | Strong qualitative picture — good management narrative, broker conviction > risks, positive news sentiment |
| 6–7.9 | Positive net signal — mostly aligned qualitative dimensions with manageable negatives |
| 4–5.9 | Mixed — some qualitative gaps, meaningful risk factors, or negative news direction |
| Below 4 | Weak — severe risks dominate, risk-heavy broker coverage, or negative news on limited coverage |

---

## 6. Surveillance Rules

All tickers on ASM (Additional Surveillance Measure) or GSM (Graded Surveillance Measure) lists are **unconditionally excluded** from portfolio construction regardless of WB Score, DC Score, or any other signal.

As of the last data pull (2026-04-30):

| Ticker | Surveillance | Stage | Exclusion Reason |
|--------|-------------|-------|-----------------|
| HFCL | ASM | Stage I | Active surveillance |
| STLTECH | ASM | Stage IV | Active surveillance |
| TDPOWERSYS | ASM | Stage I | Active surveillance |
| BBOX | ASM | Stage I | Active surveillance |
| AEROFLEX | ASM | Stage I | Active surveillance |

WB and DC scores are still computed and displayed for these tickers for reference, but they are excluded from all ranking tables and portfolio tier assignments.

---

## 7. Data Sources and Priority

| Source | Tool | Index / Table | Freshness |
|--------|------|---------------|-----------|
| Factor scores (Q/M/V/STG) | `get_factor_scores` | `scores_*_clean_scores` (Postgres) | Rebal date 2026-05-22 |
| Fundamentals (rev, margins, ROE, consensus) | `get_fundamentals` | `rebal_data_bank` (Postgres) | Rebal date 2026-04-30 |
| Technicals (RSI, 52wk, CAGR) | `get_stock_technicals` | `technicals` (Postgres) | Rebal date 2026-05-22 |
| Liquidity | `get_liquidity_profile` | `liquidity_check` (Postgres) | Rebal date 2026-05-22 |
| Surveillance | `get_surveillance_status` | `nse_asm_list`, `nse_gsm_list` | Latest |
| Concall (themes, summary) | `get_earnings_data` | `concall-themes`, `concall-summaries` (S3 Vector) | Q3FY26 / Q4FY26 |
| Presentations | `get_presentation_data` | `ppt-summaries` (S3 Vector) | Latest available |
| News | `get_news_data` | `news-themes` (S3 Vector) | Past 90 days from 2026-04-30 |
| Broker reports | `get_broker_data` | S3 Vector | Latest available |
| MF holdings | `get_mf_holdings` | S3 Vector | Latest available |
| DC extraction | `get_presentation_data` + `search_across_sources` | PPT + cross-index | As above |

---

## 8. Changelog

| Date | Change |
|------|--------|
| 2026-05-26 | Initial WB score defined: Quant(45) + News(10) + Broker(25) + MF(20) − Penalty |
| 2026-05-26 | News formula changed to `(avg_pos − avg_neg + 1)/2 × 10` for symmetric neutral baseline |
| 2026-05-26 | WB factor weights set: Momentum(15) > STG(12) > Quality(10) > Value(8) |
| 2026-05-26 | MF accumulation inflection moved from 5pp to 2pp threshold |
| 2026-05-27 | DC Assessment extended to 4 independent per-source grades |
| 2026-05-27 | DC Conviction Score updated to use best-grade + breadth bonus formula |
| 2026-05-27 | LLM Qualitative Signal Panel (MNQ, RTS, BCS, NNQ) added as informational layer |
| 2026-05-27 | Combined QS Score added: MNQ×3 + BCS_adj×2.5 + NNQ_adj×2 + (10−RTS)×1.5 ÷ 9, range 0–10 |
| 2026-05-27 | RTS inverted in QS: high risk severity penalises QS (was: positive contribution) |
| 2026-05-27 | BCS adjusted by broker risk_ratio (up to −3pts when risk-heavy) |
| 2026-05-27 | NNQ blended 60% quality + 40% sentiment direction from news avg_pos/avg_neg |
