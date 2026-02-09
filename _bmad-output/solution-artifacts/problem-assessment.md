---
stepsCompleted: [1, 2, 3, 4, 5]
inputDocuments: ['stakeholder-map.md']
workflowType: 'problem-assessment'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
solution_scope: 'enterprise-platform'
root_causes: 4
opportunities: 6
impact_areas: 9
success_metrics: 12
status: 'complete'
completedDate: '2026-02-08'
---

# Problem Assessment

_AI Agentic Platform for Banking — Structured problem analysis covering problem framing, root cause analysis, opportunity identification, and business impact quantification._

## Problem Statement

_A clear, concise articulation of the core problem to be solved._

- **Who** is affected: All banking divisions — Retail (customer service, lending), Commercial, Compliance, Risk Management, Operations — plus 5,000+ staff members and millions of banking customers
- **What** is the problem: Fragmented, rule-based automation and siloed knowledge systems cannot handle nuanced, multi-step banking decisions that require reasoning across multiple data sources. Current chatbots and RPA scripts fail on complex workflows requiring contextual understanding.
- **Where** does it manifest: Across all banking channels and divisions — contact centers, branch offices, loan processing departments, fraud monitoring operations, compliance departments, and advisory services
- **When** does it occur: Continuously — every customer interaction, loan application, transaction monitoring cycle, and compliance review encounters the limitations of current automation
- **Why** does it matter: Causes delayed customer service (minutes vs seconds), slow loan processing (days vs hours), missed fraud patterns (hours vs real-time), compliance gaps (manual review bottlenecks), and competitive disadvantage against digitally-native financial institutions

## Current State

_Description of how things work today, including processes, systems, and pain points._

### Current Process

Banking operations follow siloed, manual-heavy workflows where staff switch between 5-10 disconnected systems per task:

1. **Customer Service:** Reps manually search FAQs, policy documents, and product catalogs to answer customer inquiries. Average 12-minute handling time. Chatbot resolves only 30% of inquiries, rest escalate to human agents with no context preservation.

2. **Loan Processing:** Loan officers manually verify eligibility against scattered policy documents across multiple systems. Document collection is manual with frequent back-and-forth. Processing takes 5-7 business days for standard loans.

3. **Fraud Detection:** Analysts manually correlate transaction patterns across multiple monitoring tools. Rule-based alerts generate 85%+ false positives. Detection response time is 4-8 hours from alert to action.

4. **Compliance Monitoring:** Analysts manually review transactions against regulatory checklists. AML/KYC checks are largely manual with rule-based pre-screening. Audit evidence is assembled manually from disparate sources.

5. **Advisory Services:** Financial advisors manually research market data, product offerings, and client profiles across disconnected systems. No unified view of client context.

### Current Systems

| System | Role | Limitations | Pain Points |
|--------|------|------------|-------------|
| Core Banking System (CBS) | Account management, transactions, ledger | SOAP/REST APIs, batch processing dominant, rigid data models, legacy technology | Slow integration, limited real-time capability, legacy data formats, high change cost |
| CRM | Customer relationship management, interaction history | Disconnected from operational workflows, incomplete customer context | Customer context not available during service interactions, duplicate data entry |
| RPA Bots | Task automation for repetitive processes | Rule-based only, brittle to process changes, no reasoning capability | High maintenance cost (~30% of implementation cost annually), frequent breakage, cannot handle exceptions |
| Existing Chatbot | Customer self-service, FAQ responses | Keyword-based matching, no contextual understanding, limited to scripted flows | Low resolution rate (<30%), high escalation to human, poor customer satisfaction |
| Document Management System | Policy and regulatory document storage | No semantic search, manual document discovery, version management issues | Staff cannot quickly find relevant policy; outdated documents cause compliance risk |
| Transaction Monitoring System | AML/KYC compliance, suspicious activity detection | Rule-based threshold alerts, static rules, no contextual analysis | 85%+ false positive rate, compliance analysts overwhelmed with triage |
| Loan Origination System | Loan application processing, eligibility checks | Manual data entry, limited automation, disconnected from policy documents | 5-7 day processing, frequent document re-requests, eligibility errors |

### Quantified Impact

| Impact Dimension | Current Measurement | Industry Benchmark | Gap |
|-----------------|--------------------|--------------------|-----|
| Customer service average handling time | 12 minutes | 4 minutes | 3x above benchmark |
| Customer service first-contact resolution | 30% | 65% | -35 percentage points |
| Loan processing time (standard) | 5-7 business days | 1-2 business days | 3-5x slower |
| Fraud detection response time | 4-8 hours | <30 seconds (AI-driven) | 480-960x slower |
| Compliance false positive rate | 85%+ | 40-60% (AI-assisted) | 25-45 percentage points higher |
| Staff time on manual research/lookup | 40% of productive hours | 10-15% (AI-assisted) | 25-30 percentage points wasted |
| Net Promoter Score (NPS) | -5 | +20 (industry average) | -25 points below average |
| Annual fraud losses (estimated) | $15-20M | $5-10M (with AI detection) | $10-15M preventable losses |

## Desired State

_Vision of the future state after the problem is addressed._

### Target Outcomes

| Outcome | Description | Measurable Target |
|---------|------------|-------------------|
| Intelligent Customer Service | AI agents handle customer inquiries with contextual understanding, grounded in product catalog, policies, and customer history via RAG | First-contact resolution >70%, Average handling time <4 min, CSAT >4.5/5 |
| Accelerated Loan Processing | AI agent guides loan applications end-to-end — eligibility assessment, document collection, compliance checks, underwriting routing | Standard loan processing <1 day, Document completeness >95% at submission |
| Real-time Fraud Detection | AI agent analyzes transaction patterns in real-time with explainable escalations and historical pattern correlation via RAG | Detection response <30 seconds, False positive reduction >50%, Explainability score >90% |
| Automated Compliance Monitoring | AI agent monitors transactions for AML/KYC with regulatory-grounded decisions, auto-generates audit evidence | Compliance coverage >99%, False positive reduction >60%, Audit-ready evidence auto-generated |
| Knowledge-Grounded Advisory | AI agent provides financial planning insights backed by RAG over market data, product offerings, and client risk profiles | Advisory accuracy >95%, Client engagement +30%, AUM growth contribution tracked |
| Unified Agent Platform | Single LangGraph-orchestrated platform serving all divisions with shared infrastructure, centralized observability, and human-in-the-loop checkpoints | Platform availability 99.99%, Agent deployment time <1 day, Cross-division knowledge sharing enabled |

## Gap Analysis

| Dimension | Current State | Desired State | Gap | Priority |
|-----------|--------------|--------------|-----|----------|
| Decision Intelligence | Rule-based keyword matching, deterministic automation | Contextual reasoning across multiple knowledge sources using LLMs | No reasoning capability; cannot chain multi-step decisions | Critical |
| Knowledge Access | Siloed documents across systems, manual search, no semantic capability | RAG-powered semantic search across all knowledge bases with vector similarity | No unified knowledge retrieval; no embedding/vector search infrastructure | Critical |
| Workflow Orchestration | Sequential manual handoffs, context lost between steps | LangGraph-orchestrated multi-agent workflows with parallel execution and state persistence | No agent orchestration framework; no stateful workflow management | Critical |
| Compliance Automation | Manual review against regulatory checklists, rule-based pre-screening | AI-driven compliance with regulatory-grounded reasoning and auto-generated audit trail | No automated reasoning over regulations; no explainability framework; high false positive rate | High |
| Real-time Processing | Batch processing dominant, delayed alerts (hours) | Real-time event processing and agent response (seconds) | Streaming infrastructure gap; batch-to-real-time migration needed | High |
| Human-in-the-Loop | Binary: full automation or full manual (no middle ground) | Intelligent escalation with context preservation at configurable decision checkpoints | No checkpoint mechanism; context lost on escalation; no approval queue | High |
| Observability & Audit | Basic system monitoring; manual audit evidence assembly | Agent-level tracing, decision auditing, token usage monitoring, performance dashboards | No agent-specific observability; no decision audit trail; no cost tracking | Medium |
| Integration Architecture | Point-to-point integrations, fragile connectors, SOAP/REST heterogeneity | API-first integration layer with event-driven architecture and standardized contracts | Legacy integration patterns; format heterogeneity; no event infrastructure | Medium |

## Root Cause Analysis

### 5-Whys Analysis

1. **Why** are banking operations slow, error-prone, and unable to handle complex decisions?
   → Because staff must manually search across 5-10 disconnected systems to assemble the information needed for each decision

2. **Why** must staff manually search across disconnected systems?
   → Because there is no unified knowledge retrieval system that surfaces relevant information contextually based on the specific situation

3. **Why** is there no unified knowledge retrieval system?
   → Because knowledge exists in heterogeneous formats (PDFs, databases, spreadsheets, legacy system records) across siloed systems with no semantic search capability

4. **Why** hasn't this knowledge been unified with modern search capability?
   → Because existing automation stack (RPA bots, keyword chatbots, rule-based monitoring) is built on deterministic rules and cannot perform semantic understanding, contextual reasoning, or multi-source synthesis

5. **Why** is the automation stack limited to deterministic rules?
   → Because the technology infrastructure predates modern AI capabilities (LLMs, RAG, agent orchestration frameworks like LangGraph) and the organization has not yet adopted AI-native architecture patterns

### Contributing Factors

| Factor | Category | Evidence | Severity |
|--------|----------|----------|----------|
| Legacy CBS with batch-dominant architecture | Technical | SOAP APIs, overnight batch processing, rigid data models | High |
| No embedding/vector search infrastructure | Technical | No vector DB deployed, no embedding pipelines, no semantic search | Critical |
| Division-siloed data governance | Organizational | Each division owns its data independently; no cross-division sharing agreements | High |
| Rule-based automation mindset | Cultural | 15+ years of RPA investment; "automate the rule" paradigm ingrained | Medium |
| Regulatory caution toward AI | Regulatory | No precedent for AI-driven decisions in this institution; CCO requires explainability proof | High |
| Vendor landscape fragmentation | Technical | 7+ distinct vendor systems with no unified integration layer | Medium |

### Root Causes

1. **RC-1: Absence of semantic knowledge infrastructure** — No vector database, no embedding pipelines, no unified knowledge graph connecting policy-regulation-product-customer entities. Knowledge remains trapped in document silos without semantic retrieval capability.

2. **RC-2: Rule-based automation paradigm** — Entire automation stack (RPA bots, chatbots, transaction monitoring) is built on deterministic rules that cannot handle nuance, context, or multi-step reasoning. This is a fundamental architectural limitation, not a configuration problem.

3. **RC-3: Siloed organizational data architecture** — Each division maintains its own knowledge stores, data models, and access patterns with no cross-divisional retrieval capability. A customer inquiry touching lending, compliance, and product information requires manual synthesis across division boundaries.

4. **RC-4: No multi-agent orchestration capability** — Complex banking workflows requiring collaboration between domain specialists (lending expertise + compliance verification + fraud screening + customer context) have no coordination mechanism beyond manual handoff. No framework exists for stateful, multi-step agent workflows with human-in-the-loop checkpoints.

## Opportunity Analysis

_Opportunities that solving this problem unlocks beyond the immediate fix._

| Opportunity | Description | Strategic Value | Feasibility |
|------------|------------|----------------|-------------|
| Operational Efficiency Transformation | 60-80% reduction in manual processing across customer service, lending, compliance, and fraud operations through AI agent automation | High — Estimated $15-25M annual FTE savings across 5,000+ staff through reallocation to high-value work | High — Proven LLM+RAG patterns exist for knowledge-grounded automation in enterprise settings |
| Compliance-as-Code | Encode regulatory requirements (AML/BSA, PCI-DSS, GDPR) as agent behaviors with RAG over regulatory texts; auto-generate audit evidence; eliminate manual compliance review bottleneck | High — Zero audit findings target achievable; regulatory confidence; 60%+ compliance analyst time reclaimed | Medium — Requires extensive regulatory knowledge curation, ongoing validation, and regulator education |
| Real-time Fraud Prevention | Shift from batch-based detection (4-8 hours) to real-time AI-driven detection (<30 seconds) with explainable decisions and historical pattern correlation via RAG | Critical — Estimated $5-10M annual fraud loss reduction; reduced customer friction from false positives | Medium — Requires streaming infrastructure + real-time agent orchestration + knowledge graph integration |
| Customer Experience Leadership | AI-native banking experience — contextual, personalized, immediate across all channels with seamless human handoff when needed | High — NPS improvement from -5 to +20; customer retention improvement; competitive differentiation against digital-native banks | High — Customer service agent is the most proven LLM use case; high user appetite for better self-service |
| Knowledge Democratization | Make institutional knowledge accessible to all staff via natural language queries through RAG — break knowledge silos across divisions | Medium — Accelerates new staff onboarding (weeks → days), reduces single-expert dependency, improves decision quality across the board | High — Core RAG capability serves this directly; low marginal cost once infrastructure exists |
| Platform Economy for Banking AI | Reusable agentic platform infrastructure — build the LangGraph orchestration, RAG pipeline, and agent framework once; deploy specialized agents for any banking workflow at marginal cost | High — Reduces marginal cost of new AI automation from months of development to days of agent configuration; creates compounding returns on platform investment | Medium — Requires upfront platform architecture investment; ROI compounds as more agents are deployed |

### Strategic Alignment

| Organizational Priority | Alignment | Contributing Opportunities |
|------------------------|-----------|---------------------------|
| CTO: Digital transformation and technology modernization | Direct — Platform replaces legacy automation with AI-native architecture | Platform Economy, Operational Efficiency, Knowledge Democratization |
| CCO: Regulatory confidence and audit readiness | Direct — Compliance-as-Code automates regulatory adherence with full audit trail | Compliance-as-Code, Real-time Fraud Prevention |
| Head of Digital Banking: Customer experience and digital adoption | Direct — AI-native customer service with contextual understanding | Customer Experience Leadership, Operational Efficiency |
| Head of Risk: Fraud prevention and operational risk reduction | Direct — Real-time AI fraud detection with explainable decisions | Real-time Fraud Prevention, Compliance-as-Code |
| Board: Competitive positioning and shareholder value | Indirect — First-mover advantage in AI-native banking; operational efficiency drives margins | Platform Economy, All opportunities contribute |

### Business Value Assessment

| Dimension | Estimated Annual Impact | Confidence Level | Time to Realize |
|-----------|------------------------|------------------|-----------------|
| Revenue Acceleration | $5-10M (faster loan processing, improved cross-sell via advisory agent, reduced customer churn) | Medium | 12-18 months post-launch |
| Cost Reduction | $15-25M (FTE reallocation: customer service 40%, compliance 30%, loan processing 20%, fraud 10%) | High | 6-12 months post-launch per division |
| Risk Reduction | $5-10M (fraud loss prevention) + compliance fine avoidance (unquantified but significant given regulatory environment) | Medium | 6-12 months post-launch |
| Strategic Value | Not directly quantifiable — competitive moat as first-mover in AI-native banking platform in region; reusable platform accelerates all future AI initiatives | High confidence in value; low confidence in precise quantification | 18-36 months for full platform effect |

**Total Estimated Annual Value:** $25-45M (quantifiable) + strategic intangibles

### Scope Boundaries

**In-Scope (Platform + Phase 1 Agents):**
- LangGraph orchestration platform and agent framework
- RAG pipeline infrastructure (embedding, vector DB, retrieval)
- Knowledge Graph for entity relationships
- Customer Service Agent
- Loan Processing Agent
- Fraud Detection Agent
- Compliance Agent
- Advisory Agent
- Orchestrator Agent (LangGraph supervisor)
- Human-in-the-Loop service
- Audit Trail service
- Agent Monitoring Dashboard
- CBS, CRM, and payment gateway integrations (API layer)
- Observability (LangSmith/LangFuse integration)

**Out-of-Scope (Phase 1):**
- Core Banking System replacement or major CBS re-architecture
- CRM replacement
- Payment gateway rebuild
- Branch hardware/network infrastructure upgrades
- Mobile banking app rewrite
- Marketing automation
- Treasury and capital markets automation
- International banking operations (Phase 1 = domestic)

## Impact Assessment

| Impact Area | Description | Affected Stakeholders | Magnitude |
|------------|------------|----------------------|-----------|
| Financial — Revenue Acceleration | Faster loan processing drives revenue; advisory agent improves AUM growth; reduced customer churn from better service | CTO, Head of Digital Banking, Loan Officers, Financial Advisors, Board | $5-10M annual revenue uplift |
| Financial — Cost Reduction | FTE reallocation through agent automation across all divisions; reduced RPA maintenance costs | CTO, CFO, Division Heads, Branch Managers, HR | $15-25M annual savings |
| Financial — Loss Prevention | Real-time AI fraud detection reduces fraud losses; compliance automation reduces regulatory fine risk | Head of Risk, Fraud Analysts, CCO, Board | $5-10M annual fraud loss reduction + fine avoidance |
| Operational — Processing Speed | Loan processing from days to hours; customer service from minutes to seconds; fraud detection from hours to real-time | Loan Officers, Customer Service Reps, Fraud Analysts, Banking Customers | 70-90% reduction in processing time across workflows |
| Operational — Quality & Accuracy | RAG-grounded decisions reduce errors; compliance coverage increases; consistent policy application | Compliance Analysts, Fraud Analysts, Loan Officers, Quality Assurance | Error rate reduction >50%; compliance coverage from ~80% to >99% |
| Customer — Satisfaction & Retention | Faster, more accurate, contextual service across all channels; reduced wait times; better self-service | Banking Customers, Head of Digital Banking, Branch Managers | NPS improvement from -5 to +20; customer retention improvement |
| Regulatory — Compliance Confidence | Automated audit trail for every agent decision; explainable AI; continuous monitoring; regulatory-grounded reasoning | CCO, DPO, External Auditors, Banking Regulators | Zero audit findings on automated decisions (target); 100% audit trail coverage |
| Strategic — Competitive Position | First-mover in AI-native banking platform; attracts talent; positions bank as innovation leader | CTO, Board, Head of Digital Banking, HR | Market differentiation; employer brand enhancement |
| Organizational — Staff Empowerment | Staff augmented with AI tools; shift from routine tasks to high-value judgment work; upskilling pathway | All user groups, HR, Training & L&D, Union Liaison | Staff satisfaction improvement; reduced turnover; new skills development |

## Success Metrics & KPIs

### Primary Metrics

| Metric | Baseline | Target | Measurement Method | Frequency | Owner |
|--------|----------|--------|-------------------|-----------|-------|
| Customer Service First-Contact Resolution | 30% | >70% | Agent interaction logs + escalation tracking | Weekly | Head of Digital Banking |
| Average Handling Time (Customer Service) | 12 minutes | <4 minutes | Agent interaction duration metrics | Weekly | Contact Center Manager |
| Loan Processing Time (Standard) | 5-7 business days | <1 business day | Loan origination system timestamps (submission to decision) | Weekly | Head of Lending Operations |
| Fraud Detection Response Time | 4-8 hours | <30 seconds | Transaction monitoring timestamps (alert to action) | Real-time dashboard | Fraud Operations Lead |
| Compliance False Positive Rate | 85%+ | <35% | Transaction monitoring alert analysis (flagged vs confirmed) | Monthly | Senior Compliance Analyst |
| Net Promoter Score (NPS) | -5 | +20 | Customer NPS surveys (statistically valid sample) | Quarterly | Head of Digital Banking |

### Platform Metrics

| Metric | Baseline | Target | Measurement Method | Frequency | Owner |
|--------|----------|--------|-------------------|-----------|-------|
| Platform Availability | N/A (new) | 99.99% | Infrastructure monitoring (uptime/downtime tracking) | Real-time | IT Operations Lead |
| Agent Response Latency (P95) | N/A (new) | <3 seconds | Agent performance monitoring (LangSmith/LangFuse) | Real-time | Platform Engineering Lead |
| RAG Retrieval Accuracy | N/A (new) | >95% relevance score | RAG evaluation pipeline (automated test suite against golden dataset) | Weekly | Data Engineering Lead |
| Audit Trail Completeness | Manual (partial coverage) | 100% automated | Audit service coverage metrics (decisions traced / total decisions) | Monthly | CCO |

### Efficiency Metrics

| Metric | Baseline | Target | Measurement Method | Frequency | Owner |
|--------|----------|--------|-------------------|-----------|-------|
| Staff Time on Manual Research | 40% of productive hours | <10% of productive hours | Time tracking surveys + agent usage analytics | Quarterly | Division Heads |
| Human-in-the-Loop Approval Time | N/A (new) | <15 minutes for standard decisions | HITL service queue metrics (approval request to resolution) | Daily | Platform Engineering Lead |

### Leading Indicators (Early Signals)

- Agent interaction volume growth week-over-week (adoption signal)
- RAG retrieval accuracy trend (quality signal)
- Staff training completion rates per division (readiness signal)
- Integration test success rates (technical stability signal)
- Agent escalation rate trend — decreasing indicates improving autonomy

### Lagging Indicators (Final Outcomes)

- Annual FTE savings realized (finance-verified)
- Annual fraud loss reduction (risk-verified)
- NPS quarterly trend (externally benchmarked)
- Regulatory audit outcomes (annual audit cycle)
- Customer retention rate year-over-year
