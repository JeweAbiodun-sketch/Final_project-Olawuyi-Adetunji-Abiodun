# Strategic Deployment and Commercialisation Plan
## AI-Powered Demand Forecasting and Inventory Optimisation
**File:** strategic_plan.md
**Project:** AI Consulting and Integration Bootcamp — Module 5 Final Project
**Date:** June 2026

---

## 1. Deployment Phases

### Phase 1 — POC (Current State)
**Duration:** Weeks 1–6
**Status:** Complete

| Element | Detail |
|---|---|
| Scope | 40 synthetic SKUs; single store simulation; local deployment |
| Infrastructure | Python notebook + Node.js Express server + HTML buyer interface |
| AI capability | Ridge + Fourier forecasting model; Claude reasoning layer |
| Human oversight | Buyer approval required on every PO line |
| Data source | Synthetic POS data; `generate_poc_csv.py` export |
| Cost | £0 (development time only) |

**What the POC proves:**
- End-to-end workflow is technically viable
- Claude produces actionable, specific buyer guidance from structured inventory data
- Human-in-the-loop architecture works as designed
- Buyer interface is usable without technical knowledge

**What the POC does not prove:**
- Forecast accuracy on real data
- Buyer adoption at scale
- ROI realisation

---

### Phase 2 — Pilot (Limited Rollout and Validation)
**Duration:** Weeks 7–32 (approximately 6 months)
**Budget:** £19,000–£83,000

| Element | Detail |
|---|---|
| Scope | 1 product category; 1 pilot store; real POS/ERP data |
| Infrastructure | SaaS vendor (Inventory Planner or equivalent); monthly contract; no lock-in |
| Data requirement | 12+ months clean daily SKU-level sales data (Phase 0 audit gate) |
| Named roles | Executive sponsor · Merchandising champion · Store pilot lead |
| Deployment mode | Shadow mode weeks 1–4 (AI advises, buyer decides independently); active mode from week 5 |
| Change management | £500–£1,000 per buyer; 20–30 hours protected learning time |

**Phase 2 milestones:**

| Milestone | Timing | Gate |
|---|---|---|
| Data audit complete | Week 2 | Pass / remediate / pause — no vendor spend before this |
| Vendor selected and free trial running | Week 6 | Monthly SaaS contract signed; MAPE clause negotiated |
| Shadow mode complete | Week 10 | Adoption rate tracked; buyer feedback documented |
| Operational review | Week 17–20 | Tool in active use? Data pipeline healthy? Adoption >70%? |
| First accuracy checkpoint | Month 6 | MAPE <15%? Stockout rate trending down? Proceed to Phase 3? |

---

### Phase 3 — Full Deployment
**Duration:** Months 7–12
**Budget:** £2,000–£5,000/month (ongoing SaaS)

| Element | Detail |
|---|---|
| Scope | All SKUs; all stores; integrated with buying calendar |
| Infrastructure | SaaS layer expanded to full SKU range; connected to OTB process |
| Targets | MAPE <12%; adoption >85%; stockout rate down 30% vs baseline |
| Reporting | Weekly AI forecast accuracy dashboard; monthly KPI review with CEO |

**Phase 3 milestones:**

| Milestone | Timing | Gate |
|---|---|---|
| Full SKU rollout complete | Month 9 | All categories live |
| Supplier integration (PO submission) | Month 10 | Approved POs trigger supplier notification |
| Adoption target achieved | Month 12 | >85% active buyer usage |
| ROI and scale decision | Month 12–18 | Compare actuals vs baselines; SaaS → hybrid decision |

---

### Phase 4 — Scale and Expansion (Optional)
**Duration:** Months 13–24 (conditional on positive ROI gate)
**Budget:** £70,560 setup + £120,485/year (hybrid model)

| Element | Detail |
|---|---|
| Infrastructure | Hybrid operating model: SaaS layer + data integration middleware + internal tooling |
| Expansion scope | Additional use cases: customer personalisation engine; dynamic pricing |
| Multi-store | Extend to all 10+ locations with store-level forecasting |
| Commercial option | Package AI consulting methodology as a service offering to other mid-market retailers |

---

## 2. Timeline

```
WEEK    1    2    3    4    5    6    7    8    9   10   11   12
        ├────┼────┼────┼────┼────┼────┼────┼────┼────┼────┼────┤
Ph 0    [DATA AUDIT──────]
Ph 1                   [VENDOR SELECTION────────]
Ph 2                                  [SHADOW MODE─────────────

MONTH   3         4         5         6         7         8
        ├─────────┼─────────┼─────────┼─────────┼─────────┤
Ph 2    ─────────────────────────────]
                            [OPERATIONAL REVIEW──]
                                      [ACCURACY CHECKPOINT]
Ph 3                                             [FULL ROLLOUT──

MONTH   9        10        11        12       13-18
        ├────────┼─────────┼─────────┼─────────┼──────────────]
Ph 3    ──────────────────────────────────────]
                                     [ROI & SCALE DECISION]
Ph 4                                           [HYBRID SCALE──▶
```

**Key decision gates:**

| Gate | Timing | Decision |
|---|---|---|
| Data audit | Week 2 | Proceed / remediate / pause |
| Operational health | Week 17–20 | Continue / fix blockers / stop |
| Accuracy checkpoint | Month 6 | Proceed to full rollout / extend pilot / stop |
| ROI and scale | Month 12–18 | Maintain SaaS / upgrade to hybrid / exit |

---

## 3. Go-to-Market Strategy

### Target Buyers

**Primary target:** CEOs and COOs of mid-market UK retailers
- Revenue: £10M–£50M
- Employees: 51–250
- Stores: 5–20 physical locations
- Current state: spreadsheet-based buying; no existing AI forecasting tool
- Pain point: margin pressure from overstock and stockout; no confidence in current demand visibility

**Secondary target:** Heads of buying and merchandising at the same profile
- Day-to-day users of the tool
- Influence the CEO purchase decision
- Need to see adoption evidence and ease of use before endorsing

**Tertiary target:** CFOs and finance directors
- Control the budget
- Need a defensible ROI model with attribution discounts
- Respond to break-even clarity and downside protection (pilot-first, no lock-in)

### Sales Channel

**Phase 2–3 (pilot and early commercial):** Direct sales — AI consultant engages CEO directly through:
- Referrals from existing retail networks
- Industry events (Retail Technology Show, IRX)
- LinkedIn outreach targeting retail CEOs at the defined company profile
- The AI diagnostic tool (`ai_diagnostic_tool.html`) as a lead generation instrument — CEO runs the diagnostic, receives a tailored readiness report, books a follow-up call

**Phase 4 (scale):** Partner channel — resell or white-label through:
- ERP and POS vendors (integration partnership)
- Retail consultancies looking to add AI capability
- Managed service providers serving mid-market retail

### Pricing Model

| Phase | Model | Price point | Rationale |
|---|---|---|---|
| Diagnostic | Free | £0 | Lead generation; demonstrates methodology |
| Phase 0 — Audit and strategy | Fixed fee | £8,000–£25,000 | Scoped engagement; low risk for client |
| Phase 1–2 — Implementation oversight | Project fee | £15,000–£40,000 | Covers vendor selection, integration, change management setup |
| Phase 2–3 — Advisory retainer | Monthly retainer | £2,000–£5,000/month | Ongoing accuracy review, adoption coaching, escalation support |
| Phase 4 — Full programme management | Fixed + retainer | £60,000–£120,000 | 18-month engagement covering all phases |
| SaaS tool (passed through) | At-cost + margin | Vendor price + 10–15% | Inventory Planner ~£99/mo entry; enterprise £5,800/mo |

### Key Differentiator vs Existing Alternatives

| Alternative | Weakness | This solution's advantage |
|---|---|---|
| Spreadsheet forecasting | No seasonality decomposition; manual; error-prone at scale | Automated per-SKU seasonal forecasting; buyer time saved |
| Enterprise demand planning (SAP IBP, Blue Yonder) | £500K+ implementation; 12–18 month deployment; requires dedicated team | SaaS-first entry at £99/mo; 6-week pilot; no lock-in |
| Generic AI tools (ChatGPT, Copilot) | No inventory integration; no structured PO output; no audit trail | Purpose-built for retail buying; structured PO draft; human approval workflow |
| Off-the-shelf SaaS (Inventory Planner alone) | Tool without methodology; no change management; no compliance framework | Consultant-led implementation; adoption coaching; compliance documentation included |

**Single differentiating statement:** "The only AI demand forecasting programme designed specifically for mid-market retail that starts at pilot scale, includes change management, and comes with full EU AI Act and GDPR compliance documentation from day one."

---

## 4. Stakeholder Communication Plan

### What each stakeholder group needs to know and when

| Stakeholder | What they need to know | Medium | Frequency | Owner |
|---|---|---|---|---|
| **CEO (Cleo)** | Programme status; adoption rate; ROI trajectory; escalation decisions | Weekly dashboard + monthly steering meeting | Weekly (dashboard); monthly (meeting) | Merchandising champion |
| **CFO** | Budget spend vs plan; ROI forecast vs actuals; scale decision inputs | Monthly financial report | Monthly | Executive sponsor |
| **Board** | Strategic progress; phase gate outcomes; capital allocation request (hybrid scale) | Board pack insert | At phase gates (Month 6, Month 12–18) | CEO |
| **Buying team** | How to use the tool; what to do when AI is wrong; adoption target and why it matters | Training sessions + weekly team stand-up | Training: Weeks 5–8; stand-up: weekly | Merchandising champion |
| **IT lead** | Integration requirements; pipeline health; incident escalation | Technical briefing + weekly pipeline report | Briefing: Week 3; report: weekly | Executive sponsor |
| **Suppliers** | More consistent order patterns expected; earlier lead time signals; PO format may change | Supplier communication letter | Once, before Phase 3 go-live | Buying team |
| **Store pilot lead** | What data is needed; how to flag anomalies; what changes in the buying workflow | Onboarding session | Week 6 (before pilot launch) | Merchandising champion |

### Communication principles

1. **No surprises for the CFO.** Hybrid scale costs (£393K/3yr, realistic £700K–£900K) are disclosed at programme start — not revealed at Month 12 as a shock.
2. **Adoption data is shared, not hidden.** If adoption is below 70% at Week 16, the merchandising champion raises it immediately — not at the Month 6 checkpoint.
3. **Phase 3 is not the ROI gate.** This must be communicated clearly to CEO and CFO at programme start. Premature ROI conclusions at Month 5 are the most common cause of early programme termination.
4. **Suppliers are told, not surprised.** PO format changes and order pattern improvements are communicated before Phase 3 go-live.

---

## 5. KPIs Per Phase

### Phase 1 — POC

| KPI | Target | Measurement |
|---|---|---|
| POC running end to end | Yes | Demo recording completed |
| EU AI Act classification documented | Yes | eu_ai_act_compliance.md complete |
| GDPR pre-pilot actions identified | Yes | gdpr_documentation.md complete |
| Presentation ready | Yes | Week 9 Day 5 |

### Phase 2 — Pilot

| KPI | Target | Measurement point |
|---|---|---|
| Data audit outcome | Pass (12+ months clean data) | Week 2 |
| Tool adoption rate | >70% active usage | Week 16 |
| Forecast accuracy (MAPE) | <15% | Month 6 |
| Stockout rate vs baseline | Trending down | Month 6 |
| Pipeline health | Zero unresolved failures | Weekly |
| Buyer override rate | Tracked (no target — diagnostic only) | Weekly |

### Phase 3 — Full Deployment

| KPI | Target | Measurement point |
|---|---|---|
| Forecast accuracy (MAPE) | <12% | Month 12 |
| Tool adoption rate | >85% active usage | Month 12 |
| Stockout rate reduction | ≥30% vs baseline | Month 12–18 |
| Markdown rate reduction | ≥20% vs baseline | Month 12–18 |
| Inventory days-on-hand reduction | ≥15% vs baseline | Month 12–18 |
| Gross margin improvement | +2–4 percentage points | Month 12–18 |
| Attributed annual benefit (base case) | ≥£390,000 | Month 12–18 ROI gate |

### Phase 4 — Scale

| KPI | Target | Measurement point |
|---|---|---|
| Second use case live (personalisation) | Scoped and in pilot | Month 18 |
| Multi-store coverage | All 10+ stores | Month 18 |
| Hybrid infrastructure ROI | Positive at base case | Month 24–28 |
| Commercial pipeline (if external) | 2–3 new retail clients in pipeline | Month 24 |

---

## 6. Commercialisation Model

**Model type: AI consulting service with SaaS pass-through**

This solution is commercialised as a **consulting-led service**, not a standalone software product. The rationale:

| Factor | Reasoning |
|---|---|
| **Market readiness** | Mid-market retailers at this AI maturity level (3/10) need methodology and change management as much as technology. A tool alone will not be adopted. |
| **Differentiation** | The compliance framework, phased implementation methodology, and change management playbook are the differentiators — not the forecasting algorithm, which is replicable. |
| **Revenue model** | Consulting fees (fixed + retainer) provide predictable revenue. SaaS pass-through adds margin. Full programme management (£60K–£120K) is the anchor engagement. |
| **Scalability path** | Once the methodology is proven across 3–5 clients, it can be productised: a standardised diagnostic tool, a compliance documentation package, and a SaaS integration playbook — sold as a lower-cost self-serve tier. |
| **Competitive moat** | Trust, track record, and compliance expertise are harder to replicate than a forecasting model. Building the consulting reputation first creates the foundation for a product business later. |

**Commercialisation stages:**

| Stage | Model | Revenue type |
|---|---|---|
| Now (POC) | Internal project / bootcamp submission | Non-commercial |
| Month 1–12 | Consulting engagements — 1–3 clients | Project fees + retainer |
| Month 12–24 | Consulting at scale — 4–8 clients | Project fees + retainer + SaaS margin |
| Month 24+ | Productisation — diagnostic tool + compliance pack as self-serve | SaaS subscription + consulting upsell |

**Pricing summary (repeatable engagement):**

| Engagement component | Price |
|---|---|
| AI readiness diagnostic | Free (lead generation) |
| Phase 0–1 audit and vendor selection | £8,000–£25,000 |
| Phase 2 pilot implementation | £15,000–£40,000 |
| Advisory retainer (12 months) | £24,000–£60,000/year |
| **Total per client (Year 1)** | **£47,000–£125,000** |

At 3 clients in Year 1, annual consulting revenue: £141,000–£375,000.
