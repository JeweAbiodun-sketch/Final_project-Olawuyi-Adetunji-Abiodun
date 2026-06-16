# EU AI Act Compliance Documentation
## AI-Powered Demand Forecasting and Inventory Optimisation
**File:** eu_ai_act_compliance.md
**Project:** AI Consulting and Integration Bootcamp — Module 5 Final Project
**Date:** June 2026

---

## 1. System Description

**System name:** Cleo AI Demand Forecasting and Inventory Optimisation System

**What it does:** Analyses historical retail sales data to generate weekly SKU-level demand forecasts, inventory status classifications, replenishment alerts, and draft purchase orders. A large language model (Claude) interprets the forecast outputs and produces plain-English buyer briefs and purchase order narratives. All outputs are presented to a human buyer for review and approval before any action is taken.

**Who uses it:** Buying and merchandising teams at a mid-market retail business (51–250 employees, 10+ stores).

**What it does not do:** Make autonomous purchasing decisions; process customer personal data; evaluate employee performance; operate in any safety-critical, public authority, or essential services context.

---

## 2. Risk Classification

**Classification: Limited Risk**

---

## 3. Classification Reasoning — Step by Step

The EU AI Act applies a tiered risk framework. Classification requires working through each tier in order and stopping at the first that applies.

---

### Step 1 — Unacceptable Risk (Article 5)

Unacceptable risk AI systems are prohibited outright. The prohibited categories are:

- AI used for social scoring by public authorities
- Real-time biometric identification in publicly accessible spaces
- AI that exploits psychological vulnerabilities or unconscious behaviours to distort decision-making
- AI used to infer sensitive attributes (race, political opinion, religion, sexual orientation) from biometric data
- AI used to create or expand facial recognition databases through untargeted scraping
- AI used by law enforcement to predict criminal behaviour based on profiling
- AI used for emotion recognition in workplace or educational settings
- AI used to manipulate individuals through subliminal techniques

**Assessment:** None of these categories apply. The system analyses product sales and stock data. It does not interact with members of the public, does not process biometric data, does not operate in a law enforcement or public authority context, and does not manipulate human behaviour.

**Result: Unacceptable Risk does not apply.**

---

### Step 2 — High Risk (Annex III)

High-risk AI systems include those used in the following domains:

1. Critical infrastructure (energy, water, transport)
2. Educational and vocational training institutions
3. Employment — recruitment, task allocation, performance monitoring, promotion, termination
4. Access to essential private and public services (credit scoring, insurance, benefits)
5. Law enforcement
6. Migration and border management
7. Administration of justice and democratic processes
8. Safety components of products covered by EU harmonisation legislation

**Assessment:** None of the eight High Risk domains apply.

The system operates in a commercial retail inventory context. It does not make decisions about people. It makes recommendations about stock quantities and product replenishment. Critically:

- **No employment decisions are made or recommended.** The system does not evaluate, rank, or influence decisions about any employee. Buyer adoption rates are tracked as a programme KPI but are not used to assess individual performance.
- **No access to essential services is affected.** Purchase order recommendations have no bearing on credit, insurance, benefits, or any public service.
- **No safety-critical function is performed.** A delayed or incorrect purchase order recommendation results in a business inconvenience (stockout or overstock), not a safety risk.
- **Human approval is mandatory for every output.** No purchase order is submitted to a supplier without explicit buyer approval. The AI system is advisory — the buyer is the decision-maker.

**The human-in-the-loop architecture is material to this assessment.** An AI system that autonomously placed orders without human review would warrant a more careful High Risk analysis. This system does not do that.

**Result: High Risk does not apply.**

---

### Step 3 — Limited Risk (Articles 50–52)

Limited Risk applies to AI systems that interact directly with humans in ways that could create ambiguity about whether they are dealing with a human or an AI. This tier covers:

- Chatbots and conversational AI interacting with natural persons
- AI-generated synthetic content (deepfakes, AI-generated images and video)
- Emotion recognition systems
- Biometric categorisation systems

The primary obligation at this tier is **transparency**: users must be informed when they are interacting with an AI system.

**Assessment:** The system does not impersonate a human. It does not generate synthetic media. However, the Claude reasoning layer generates natural-language text — buyer briefs, alert explanations, and purchase order rationale — that is displayed directly to buyers in the interface. This constitutes AI-generated content presented to a human user in a decision-support context.

This meets the threshold for a transparency obligation: buyers must be informed that the alerts, reasoning text, and purchase order narratives are generated by an AI system, not authored by a human analyst.

**The current POC interface already satisfies this obligation:**
- The interface is labelled "Cleo AI — Demand Forecasting"
- A "POC" badge is displayed in the header
- A "Human in the loop" disclosure bar is shown below every AI output, explicitly stating that all recommendations require buyer review before action

**Result: Limited Risk applies. Transparency obligation confirmed and implemented.**

---

### Step 4 — Minimal Risk (default)

All AI systems not captured by the above tiers are Minimal Risk. No specific obligations apply beyond general good practice.

**Assessment:** The underlying forecasting model (Ridge regression) and inventory optimisation calculations would, in isolation, sit at Minimal Risk. The Claude reasoning layer elevates the system to Limited Risk as established in Step 3.

---

### Classification Summary Table

| Tier | Applies? | Reason |
|---|---|---|
| Unacceptable Risk | No | No prohibited use case; no biometric, social scoring, or manipulation function |
| High Risk | No | No Annex III domain; no people-affecting decisions; mandatory human approval on all outputs |
| **Limited Risk** | **Yes** | AI-generated natural language displayed to buyers triggers transparency obligation |
| Minimal Risk | Partial | Base forecasting model qualifies; LLM reasoning layer elevates to Limited Risk |

**Final classification: Limited Risk**

---

## 4. Mandatory Requirements — Limited Risk

### 4.1 Transparency and Information Obligations (Article 50)

**Obligation:** Users interacting with an AI system must be informed that they are doing so, unless this is obvious from context.

**How this system addresses it:**

| Requirement | Implementation status |
|---|---|
| Interface identifies outputs as AI-generated | ✅ Implemented — "Cleo AI" branding; all output sections labelled |
| Users informed they are interacting with AI | ✅ Implemented — "Human in the loop" disclosure bar on every analysis |
| AI does not represent itself as human | ✅ Confirmed — no conversational persona; outputs are clearly labelled recommendations |
| Buyers informed that approval is required | ✅ Implemented — Approve / Override buttons; no autonomous action possible |

### 4.2 Human Oversight Mechanisms

**Obligation:** For systems in advisory roles, human oversight must be genuine — not a rubber-stamp.

**How this system addresses it:**

- Every purchase order line requires explicit buyer approval before submission
- Buyers can override individual lines or reject the entire PO draft
- The system operates in shadow mode during the pilot (AI advises, buyer decides independently)
- Buyer override rates are tracked as a KPI — high override rates trigger model review, not buyer pressure
- No automated supplier communication is possible without buyer action

### 4.3 Accuracy and Robustness

**Obligation:** AI systems should perform consistently and not produce outputs that create undue risk.

**How this system addresses it:**

- MAPE (forecast accuracy) is tracked per SKU and reported weekly
- A <15% MAPE gate must be passed at Month 6 before full rollout
- Confidence bands (±1 RMSE) are displayed alongside forecasts
- Manual override is always available — buyers are not required to follow AI recommendations
- Model drift monitoring is included in the production architecture (Year 2+)

### 4.4 Data and Data Governance

**Obligation:** Training data should be relevant, representative, and free from errors that could produce discriminatory or harmful outputs.

**How this system addresses it:**

- Phase 0 data audit validates data quality before model training begins
- The audit gate requires 12+ months of clean daily SKU-level sales data
- Data cleaning pipeline removes duplicates, invalid records, and returns before training
- Zero-sale days are filled (not dropped) to prevent the model from treating data gaps as zero demand
- No personal data is used in model training — all inputs are product and transaction level

### 4.5 Cybersecurity

**Obligation:** AI systems should be resilient against attempts to alter outputs or exploit vulnerabilities.

**Current state (POC):** Local deployment only; API key managed via environment variable.

**Production requirements (pre-pilot):**

| Control | Requirement |
|---|---|
| API key management | Secrets manager (AWS Secrets Manager or equivalent); never in source code |
| Authentication | Role-based access control; buyer login required |
| Audit logging | Every AI recommendation and buyer decision logged with timestamp and user ID |
| Data in transit | TLS encryption on all API calls |
| Prompt injection | Input validation on CSV upload; Claude system prompt hardened against injection |

---

## 5. Conformity Assessment Summary

**System name:** Cleo AI Demand Forecasting and Inventory Optimisation System
**Risk classification:** Limited Risk
**Assessment date:** June 2026
**Prepared by:** AI Consultant — Module 5 Final Project

### 5.1 What the System Does

The system ingests daily retail sales and inventory data, trains a per-SKU demand forecasting model (Ridge regression with Fourier seasonality decomposition), and generates weekly replenishment recommendations. A large language model (Claude, claude-sonnet-4-6) interprets the forecast outputs and produces natural-language buyer alerts, weekly briefs, and draft purchase orders. All outputs are displayed in a buyer-facing web interface. No action is taken without explicit human approval.

### 5.2 Risk Class and Basis for Classification

The system is classified as **Limited Risk** under the EU AI Act. It does not fall under High Risk (Annex III) because it operates in a commercial retail context, makes no decisions about people, and requires mandatory human approval on all outputs. It is elevated from Minimal Risk to Limited Risk because the LLM reasoning layer generates natural-language content displayed to human users, triggering the transparency obligation under Article 50.

### 5.3 Applicable Obligations and How the Design Addresses Them

| Obligation | Article | Status |
|---|---|---|
| Inform users they are interacting with AI | Art. 50(1) | ✅ Met — interface labelling and disclosure bar |
| Do not represent AI as human | Art. 50(1) | ✅ Met — no human persona; outputs clearly labelled |
| Human oversight on all decisions | Art. 50 / design | ✅ Met — mandatory buyer approval on all PO lines |
| Accuracy monitoring | Art. 50 / good practice | ✅ Met — MAPE tracking; <15% gate at Month 6 |
| Data quality governance | Art. 50 / good practice | ✅ Met — Phase 0 audit; cleaning pipeline |
| Cybersecurity (production) | Art. 50 / good practice | ⚠️ Partial — production controls required before pilot |

### 5.4 Gaps and Resolution Plan

| Gap | Required action | Timeline |
|---|---|---|
| Production authentication (role-based access) | Implement before pilot launch | Phase 1–2 |
| Audit logging (recommendation + approval trail) | Implement before pilot launch | Phase 1–2 |
| API key secrets management | Replace env variable with secrets manager | Phase 1 |
| Prompt injection hardening | Input validation on CSV upload; system prompt review | Phase 1 |
| Formal classification reassessment | Required if human approval step is removed or employment data is added | On scope change |

**Conclusion:** This system can be deployed compliantly under the EU AI Act as a Limited Risk system. The transparency obligations are already implemented. The four production security controls listed above are standard commercial IT requirements and do not represent compliance blockers — they are pre-pilot engineering tasks.

---

## 6. Technical Documentation Outline

The following table of contents represents the full technical documentation package that would be required for a production deployment. The POC addresses items marked ✅. Items marked ⚠️ are required before pilot launch.

| Section | Document | POC status |
|---|---|---|
| 1 | System description and intended purpose | ✅ This document, Section 1 |
| 2 | System architecture diagram | ✅ poc_documentation.md, Section 8 |
| 3 | AI model specification (algorithm, training approach, validation method) | ✅ poc_documentation.md, Section 2 |
| 4 | Training data specification and quality assessment | ✅ Phase 0 data audit process documented in implementation_plan.md |
| 5 | Performance metrics and accuracy benchmarks | ✅ MAPE tracking; <15% gate; roi_risk_assessment.md |
| 6 | Human oversight mechanisms | ✅ This document, Section 4.2 |
| 7 | Transparency measures | ✅ This document, Section 4.1 |
| 8 | Known limitations and failure modes | ✅ poc_documentation.md, Section 5 |
| 9 | Cybersecurity controls | ⚠️ Pre-pilot engineering task |
| 10 | Authentication and access control specification | ⚠️ Pre-pilot engineering task |
| 11 | Audit log specification | ⚠️ Pre-pilot engineering task |
| 12 | Incident response and model failure procedure | ⚠️ Pre-pilot engineering task |
| 13 | Data retention and deletion policy | ⚠️ See gdpr_documentation.md |
| 14 | Third-party provider agreements (Anthropic, SaaS vendor) | ⚠️ Pre-pilot legal task |
| 15 | Change management and reclassification procedure | ⚠️ Triggered on any scope change to system |
| 16 | Post-market monitoring plan (MAPE drift, adoption, override rates) | ⚠️ Pre-full-rollout task |

---

## 7. Why This Is Not High Risk — Prepared Answer for Panel Q&A

**Expected question:** "How did you classify your system under the EU AI Act? Walk me through the reasoning."

**Answer:**

"I worked through the four tiers in order. Unacceptable Risk was eliminated immediately — the system doesn't touch biometrics, social scoring, or any prohibited use case. For High Risk I went through all eight Annex III domains. The system operates in commercial retail — not infrastructure, employment, essential services, or law enforcement. No domain matched.

The key factor for High Risk is whether the system makes decisions with legal or similarly significant effects on individuals. This system makes recommendations about stock quantities. The buyer makes every decision. No purchase order is submitted without explicit human approval — that's not just a design choice, it's enforced by the interface.

That puts us at Limited Risk, because Claude generates natural-language output visible to buyers, which triggers the Article 50 transparency obligation. That obligation is already met — the interface clearly identifies all outputs as AI-generated.

If a future version removed the human approval step, or if we added buyer performance scoring, we would need to reassess."
