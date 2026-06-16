# Use Case Definition
## AI-Powered Demand Forecasting and Inventory Optimisation
**File:** use_case_definition.md
**Project:** AI Consulting and Integration Bootcamp — Module 5 Final Project
**Date:** June 2026

---

## 1. Business Problem Statement

Mid-market retailers operating 10+ physical locations face a structural inventory management problem: buying decisions are made by small teams using spreadsheet-based forecasting methods that cannot account for seasonal variation, SKU-level demand patterns, or supplier lead time complexity at scale.

The result is a dual failure mode — overstock and stockout — that simultaneously destroys margin and loses sales. Overstock ties up working capital in slow-moving product that eventually requires markdown to clear. Stockout loses revenue at the point of sale and erodes customer trust. Both are predictable and preventable with the right data and forecasting capability.

For a £15M revenue retailer with a £6M stock base, inventory holding costs run approximately £1.5M annually. Industry benchmarks suggest 15–30% of that cost is attributable to forecastable demand variability that current manual methods fail to capture.

**The problem this AI solution solves:** Replace or augment spreadsheet-based buying with AI-generated demand forecasts and replenishment recommendations that reduce overstock, reduce stockout frequency, and improve gross margin — delivered through a buyer-facing interface that keeps humans in control of every purchasing decision.

**Who is affected:** The buying and merchandising team (daily), the CEO and CFO (weekly reporting), suppliers (order volume and timing), and ultimately customers (product availability).

---

## 2. Company Profile

| Attribute | Detail |
|---|---|
| **Company name** | Cleo (fictionalised mid-market retailer) |
| **Sector** | Retail — multi-category (Clothing, Electronics, Beauty, Homeware) |
| **Size** | SME — 51 to 250 employees |
| **Store footprint** | 10+ physical locations plus online presence |
| **Annual revenue** | £10M–£50M (modelled at £15M for ROI purposes) |
| **Stock base** | ~£6M at cost |
| **Current state** | Manual spreadsheet-based demand forecasting; no existing AI tooling; POS and ERP data available but not connected to forecasting workflow |
| **AI maturity** | Early stage — data exists, workforce readiness is low (3/10), leadership is cautious but open |

---

## 3. Proposed AI Solution

**In one sentence:** An AI-powered demand forecasting system that analyses historical POS and ERP data, predicts SKU-level demand for the next 4–12 weeks, and generates weekly replenishment alerts and draft purchase orders for buyer review and approval.

**What the AI is doing:**

The system combines a trained forecasting model (Ridge regression with Fourier-series seasonality decomposition) with a large language model reasoning layer (Claude) to produce two types of output:

- **Quantitative outputs:** Weekly demand forecasts per SKU, reorder point calculations, suggested order quantities, days-to-stockout estimates
- **Qualitative outputs:** Plain-English buyer briefs explaining alert rationale, overstock margin-protection recommendations, and forecast confidence summaries

**Type of AI system:** Hybrid — predictive forecasting model (supervised machine learning) combined with generative AI reasoning layer (large language model) for natural language explanation and alert generation.

**How it solves the problem:**

| Problem | AI solution |
|---|---|
| Buyers cannot track seasonal patterns across hundreds of SKUs manually | Forecasting model learns per-SKU seasonal curves from 12–24 months of history |
| Stockout risk is invisible until it happens | Days-to-stockout calculated daily; alert generated when stock falls within lead time |
| Overstock is identified too late to avoid markdown | Overstock flag triggered when stock cover exceeds 12 weeks of forecast demand |
| Buying decisions lack confidence intervals | Forecast confidence band (±1 RMSE) surfaced alongside every recommendation |
| PO generation is manual and time-consuming | Draft purchase orders auto-generated with SKU, quantity, unit cost, and urgency rating |

**End-to-end workflow:**

```
POS / ERP data → Data pipeline (clean, validate) → Forecasting model (Ridge + Fourier)
→ Inventory optimisation (reorder point, order qty, status classification)
→ Claude reasoning layer (alerts, buyer brief, PO draft)
→ Buyer interface (review, approve, override)
→ Approved PO → Supplier
```

---

## 4. Key Stakeholders

| Stakeholder | Role | Relationship to system |
|---|---|---|
| **Cleo (CEO)** | Executive sponsor; programme decision-maker | Approves investment; receives weekly dashboard; accountable for ROI |
| **CFO** | Financial oversight | Reviews ROI model; approves budget at each phase gate; evaluates scale decision at Month 12–18 |
| **Board** | Governance and strategic oversight | Receives high-level programme updates; approves capital allocation for hybrid infrastructure if pilot succeeds |
| **Buying / merchandising team** | Primary end users | Reviews AI alerts daily; approves or overrides draft purchase orders; accountable for adoption target (>85%) |
| **Merchandising champion** | Internal programme owner | Day-to-day owner of the tool within the buying team; named role required before pilot launch |
| **IT lead** | Integration owner | Connects vendor to ERP/POS via API or CSV; maintains data pipeline; resolves integration failures |
| **Executive sponsor (CEO or COO)** | Escalation point | Removes blockers; maintains programme momentum; accountable for change management budget |
| **Suppliers** | Downstream recipients of approved POs | Receive purchase orders generated (and approved) by the system; benefit from more consistent order patterns and earlier lead time signals |
| **Store pilot lead** | Operational contact | Coordinates data flow and buyer feedback from the pilot location |
| **Customers** | Indirect beneficiaries | Experience improved product availability; reduced stockout frequency |

---

## 5. Success Criteria

| Metric | Target | Measurement point |
|---|---|---|
| **Forecast accuracy (MAPE)** | < 15% mean absolute percentage error | Month 6 accuracy checkpoint |
| **Tool adoption rate** | > 85% active buyer usage | Month 12 full rollout review |
| **Stockout rate reduction** | ≥ 30% reduction vs baseline | Month 12–18 ROI gate |
| **Overstock / markdown rate reduction** | ≥ 20% reduction vs baseline | Month 12–18 ROI gate |
| **Inventory days-on-hand reduction** | ≥ 15% reduction vs baseline | Month 12–18 ROI gate |
| **Gross margin improvement** | +2–4 percentage points vs baseline | Month 12–18 ROI gate |

**Baseline locking requirement:** All metrics above must be measured and locked before go-live. Without documented baselines, ROI attribution is opinion, not evidence.

**Minimum viable success (pilot phase):** MAPE < 15% at Month 6 checkpoint AND adoption > 70% at Week 16 review. Both must pass to proceed to full rollout.

---

## 6. Out-of-Scope Boundaries

The following are explicitly outside the scope of this solution:

| Out of scope | Reason |
|---|---|
| **Customer personalisation engine** | Requires a unified customer data platform; best sequenced after demand forecasting is stable — natural second use case |
| **Dynamic pricing** | Higher regulatory sensitivity; requires separate compliance review |
| **Fully autonomous purchasing** | All purchase orders require human buyer approval before submission — this is a design constraint, not a limitation |
| **Real-time inventory tracking** | System operates on daily data snapshots from ERP/POS; real-time IoT integration is a Phase 4+ consideration |
| **Supplier performance management** | Out of scope for this system; supplier data (lead times, MOQs) is input only |
| **Multi-currency or international operations** | Solution is scoped for UK retail operations only |
| **Warehouse management or logistics optimisation** | Downstream of purchasing; separate system domain |
| **HR or workforce scheduling** | No employment decisions are made or recommended by this system |

---

## 7. Assumptions and Dependencies

| Assumption | Dependency |
|---|---|
| Minimum 12 months of clean daily SKU-level sales data exists | Phase 0 data audit must confirm before any AI spend |
| POS and ERP systems can export data via API or CSV | IT lead to confirm in Phase 0 |
| Executive sponsor, merchandising champion, and store pilot lead are named before Phase 2 | Change management requirement — not optional |
| Vendor SaaS tools (Inventory Planner, Relex Lite, or equivalent) are available at pilot scale | Vendor evaluation in Phase 1 |
| GDPR compliance obligations are met before personal data (buyer names) is processed | See gdpr_documentation.md |
