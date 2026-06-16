# ROI and Risk Assessment
## AI-Powered Demand Forecasting and Inventory Optimisation
**File:** roi_risk_assessment.md
**Project:** AI Consulting and Integration Bootcamp — Module 5 Final Project
**Date:** June 2026

---

## Part 1: ROI Analysis

### Scenario Parameters

| Parameter | Value | Source |
|---|---|---|
| Annual revenue | £15M | Mid-point of £10M–£50M target segment |
| Stock base (at cost) | £6M | Assumed at 40% of revenue — standard mid-market retail |
| Inventory holding cost | £1.5M/year | 25% of stock value — includes storage, insurance, capital cost |
| Gross margin | 45% | Mid-market retail benchmark |
| Number of SKUs | 40–500 (pilot: 40) | Scales with rollout phase |
| Number of stores | 10+ (pilot: 1) | Scales with rollout phase |

---

### Cost Estimates

#### Upfront Costs (One-Time)

| Item | Low | High | Notes |
|---|---|---|---|
| Phase 0 — Data audit | £0 | £8,000 | Internal ops lead + vendor pre-sales; external consultant optional |
| Data remediation (conditional) | £0 | £60,000 | Only if audit finds < 12 months clean data; not required if data passes |
| Vendor evaluation and trials | £1,000 | £3,000 | 2–3 vendor trials; management time |
| Integration setup (API/CSV) | £500 | £5,000 | IT lead time; varies by ERP complexity |
| Change management programme | £20,000 | £40,000 | Training budget + protected time per buyer |
| Contract and legal review | £1,000 | £3,000 | Data ownership clause; GDPR review |
| AI consultant fees (if used) | £8,000 | £25,000 | Diagnostic and strategy phase only |
| **Total upfront (excl. remediation)** | **£30,500** | **£84,000** | |
| **Total upfront (incl. remediation)** | **£30,500** | **£144,000** | Only if data audit fails |

#### Ongoing Costs (Annual)

| Item | Low | High | Notes |
|---|---|---|---|
| SaaS pilot (Year 1) | £6,000 | £70,000 | £99/mo entry to £5,800/mo enterprise |
| Internal staff time (redirected) | £36,000 | £71,000 | Existing payroll — exec sponsor, champion, IT, buyers |
| Model maintenance | £5,000 | £15,000 | Retraining, drift monitoring, integration patches |
| Ongoing consultant retainer | £0 | £60,000 | Optional; advisory only |
| **Year 1 ongoing total** | **£47,000** | **£216,000** | |
| **Year 2–3 ongoing total** | **£47,000** | **£156,000** | Retainer dropped after Year 1 |

#### Full Programme Cost (Hybrid Scale — if pilot succeeds)

| Cost category | Estimate | Notes |
|---|---|---|
| Hybrid setup (one-time) | £70,560 | Data integration, middleware, internal tooling |
| Year 1 running cost | £120,485 | SaaS + internal resource + integration |
| Year 2 running cost | £120,485 | |
| Year 3 running cost | £120,485 | |
| **3-Year hybrid total** | **£432,015** | Before hidden costs |
| **3-Year realistic total** | **£700,000–£900,000** | Including internal staff time, maintenance, consultant fees |

---

### Business Value Estimate

**Gross benefit calculation (£15M revenue retailer):**

| Benefit source | Mechanism | Estimated annual value |
|---|---|---|
| Inventory reduction | 15% reduction in days-on-hand → less capital tied up | £225,000 |
| Stockout reduction | 30% fewer lost sales events → recovered revenue at 45% margin | £202,500 |
| Markdown reduction | 20% fewer overstock markdowns → margin protection | £135,000 |
| Buyer time saving | 2 hrs/day × 5 buyers × 48 weeks → redeployed to higher-value work | £87,500 |
| **Gross annual benefit** | | **£650,000** |

**Attribution-discounted benefit (CFO-defensible):**

| Scenario | Attribution | Annual benefit | Rationale |
|---|---|---|---|
| Pessimistic | 30% | £195,000 | Weak adoption, partial data, competitive market factors dominate |
| **Base case** | **60%** | **£390,000** | **Standard attribution for AI-assisted decision support** |
| Optimistic | 80% | £520,000 | Strong adoption, clean data, full rollout across all stores |

> **Note on attribution:** A 100% attribution claim — implying all inventory improvement is caused by the AI — is not defensible to a CFO. Market conditions, seasonal variation, and buyer skill all contribute. The 60% base case is the boardroom-appropriate figure.

---

### ROI Calculation

#### 12-Month ROI (SaaS Pilot)

| Item | Low | High |
|---|---|---|
| Total cost (Year 1) | £77,500 | £300,000 |
| Attributed benefit (base case 60%) | £390,000 | £390,000 |
| **Net benefit** | **£312,500** | **£90,000** |
| **ROI** | **403%** | **30%** |
| **Break-even point** | **Month 2–3** | **Month 10–11** |

#### 36-Month ROI (Full Programme)

| Item | Value |
|---|---|
| Total 3-year cost (realistic) | £800,000 |
| Total 3-year benefit (base case) | £1,170,000 |
| **Net benefit** | **£370,000** |
| **ROI** | **46%** |
| **Break-even point** | **Month 24–28** |

---

### Assumptions Table

| # | Assumption | Value | Justification |
|---|---|---|---|
| 1 | Annual revenue | £15M | Mid-point of target segment; conservative end of £10M–£50M range |
| 2 | Gross margin | 45% | Mid-market retail benchmark (McKinsey, 2024) |
| 3 | Inventory holding cost | 25% of stock value | Standard retail finance assumption; includes capital, storage, insurance |
| 4 | Stockout rate (baseline) | 8–12% of SKUs per week | Industry benchmark for spreadsheet-managed retail |
| 5 | Markdown rate (baseline) | 15–20% of revenue | Common in fashion/multi-category retail without AI forecasting |
| 6 | Buyer time on forecasting | 2 hrs/day per buyer | Estimated from operational interviews; varies by team size |
| 7 | Attribution discount | 60% (base case) | Conservative; accounts for market, seasonal, and human factors |
| 8 | Adoption rate achieved | 85% by Month 12 | Conditional on named roles + change management budget |
| 9 | Data audit outcome | Pass (12+ months clean data) | If audit fails, add £30K–£60K remediation — ROI timeline shifts |
| 10 | SaaS pricing | £500–£5,800/month | Vendor quotes: Inventory Planner ~£99/mo entry; enterprise £5.8K |
| 11 | Internal staff time cost | £36K–£71K/year | Existing payroll redirected — not new headcount |
| 12 | Model MAPE at Month 6 | < 15% | Required for full rollout gate; not guaranteed from POC alone |

---

### Break-Even Summary

| Scenario | Break-even point |
|---|---|
| Best case (low cost + high benefit) | Month 2–3 |
| Base case | Month 8–10 |
| Worst case (high cost + pessimistic benefit) | Month 18–24 |

> **CFO message:** "These numbers are estimates based on industry benchmarks. The actual ROI will be validated during the 12–18 month pilot phase, with baselines locked at Phase 0 before any AI spend is committed."

---

## Part 2: Risk Assessment Matrix

### Risk Scoring Key

| Score | Likelihood | Impact |
|---|---|---|
| 1 | Very unlikely | Negligible |
| 2 | Unlikely | Minor |
| 3 | Possible | Moderate |
| 4 | Likely | Significant |
| 5 | Very likely | Severe |

**Risk level = Likelihood × Impact**
- 1–4: Low
- 5–9: Medium
- 10–14: High
- 15–25: Critical

---

### Risk Matrix

| # | Risk | Category | Likelihood | Impact | Risk Level | Score | Mitigation |
|---|---|---|---|---|---|---|---|
| 1 | **Data quality failure** — Phase 0 audit finds less than 12 months of clean daily sales data, blocking model training | Technical | 3 | 5 | High | 15 | Mandatory Phase 0 data audit before any AI spend; conditional 3–6 month remediation phase budgeted (£30K–£60K); do not proceed to vendor selection until audit passes |
| 2 | **Low buyer adoption** — buying team resists AI recommendations, reverts to spreadsheets, tool sits unused | Operational | 4 | 4 | High | 16 | Named merchandising champion accountable for adoption; shadow mode deployment (AI advises, buyer decides); £500–£1,000 per-person training budget; 20–30 hours protected learning time; adoption gate (>70%) at Week 16 before full rollout |
| 3 | **Model accuracy below threshold** — MAPE does not reach <15% target at Month 6 checkpoint due to data sparsity or seasonal edge cases | Technical | 3 | 4 | High | 12 | MAPE gate at Month 6 — do not proceed to full rollout without passing; manual override process documented from day one; negotiate MAPE performance clause into vendor contract |
| 4 | **EU AI Act non-compliance** — system scope changes (e.g. removing human approval step) trigger High Risk reclassification without reassessment | Regulatory | 2 | 5 | High | 10 | Current design confirmed as Limited Risk; any change to human oversight architecture triggers mandatory compliance review; transparency obligations already implemented in interface |
| 5 | **GDPR breach** — buyer personal data (names on POs) processed without adequate legal basis, retention policy, or data subject rights mechanism | Regulatory | 2 | 4 | Medium | 8 | Legitimate interests basis documented; one-line UI disclosure to buyers before pilot; data subject rights mechanism (erasure, access) implemented before pilot launch; retention policy aligned to accounting obligations |
| 6 | **AI hallucination / incorrect recommendation** — Claude generates a factually incorrect alert or purchase order quantity that a buyer approves without checking | Technical / Ethical | 3 | 4 | High | 12 | Human approval required on every PO line — no autonomous purchasing; buyer training includes instruction to verify quantities against system data; confidence band surfaced alongside every forecast; override button always available |
| 7 | **Vendor lock-in** — SaaS vendor raises prices, changes API, or exits market after data dependency is established | Operational | 2 | 4 | Medium | 8 | Monthly SaaS contract only — no annual lock-in at pilot stage; data ownership clause negotiated into contract; CSV export capability confirmed before signing; shortlist of 2–3 alternative vendors maintained |
| 8 | **Infrastructure cost sticker shock** — leadership approves SaaS pilot without understanding hybrid scale costs; budget shock at Month 12 scale decision | Operational | 3 | 3 | Medium | 9 | Hybrid TCO (£393K/3yr, realistic £700K–£900K) presented alongside pilot costs from day one; CFO briefed at programme start; scale decision gate at Month 12–18 with full cost disclosure |
| 9 | **Bias in demand forecasting** — model systematically under-forecasts demand for certain SKU categories, leading to disproportionate stockout risk in specific product lines | Ethical | 2 | 3 | Medium | 6 | Per-SKU MAPE tracked and reported by category; buyer retains override authority; model performance reviewed by category at Month 6 checkpoint; bias audit added to annual model review |
| 10 | **Premature ROI decision** — leadership draws negative ROI conclusions at Week 17–20 operational review before model has completed a seasonal cycle | Operational | 4 | 3 | High | 12 | Phase 3 (Weeks 17–20) explicitly designated as operational review only, not ROI gate; ROI decision locked to Month 12–18; this constraint communicated to CEO and CFO before programme launch |

---

### Top 3 Risks — Presentation Summary

For Slide 6 of the final presentation, focus on these three:

**Risk 1 — Low buyer adoption (Score: 16 — High)**
The single biggest predictor of programme failure in AI tool deployments at this company maturity level. Mitigation: named roles, shadow mode, adoption gate at Week 16.

**Risk 2 — Data quality failure (Score: 15 — High)**
If the Phase 0 audit fails, the entire programme timeline shifts by 3–6 months. Mitigation: the audit is the first gate — no vendor spend before it passes.

**Risk 3 — Premature ROI decision (Score: 12 — High)**
Leadership pressure to evaluate ROI at 5 months is the most common cause of early programme termination before value is delivered. Mitigation: ROI gate locked to Month 12–18 by design.

> **Close with:** "These risks are manageable — and the mitigation for each is already built into the implementation plan."
