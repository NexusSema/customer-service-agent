---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7]
inputDocuments: ['solution-architecture.md', 'integration-design.md', 'nfr-spec.md', 'constraint-landscape.md', 'architecture-review-report.md']
workflowType: 'risk-assessment'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
risks_identified: 15
risks_critical: 2
risks_high: 5
risks_medium: 5
risks_low: 3
status: 'complete'
completedDate: '2026-02-08'
---

# Risk Register

_AI Agentic Platform for Banking — Comprehensive risk identification, analysis, and mitigation strategies._

## Risk Assessment Matrix

| Probability \ Impact | Low | Medium | High | Critical |
|----------------------|-----|--------|------|----------|
| **High** | | RSK-10 | RSK-03, RSK-04 | RSK-01 |
| **Medium** | RSK-15 | RSK-08, RSK-09, RSK-11 | RSK-05, RSK-06, RSK-07 | RSK-02 |
| **Low** | RSK-14 | RSK-13 | RSK-12 | |

---

## Risk Register

### Critical Risks

| ID | Risk | Category | Probability | Impact | Risk Score | Mitigation Strategy | Owner | Status |
|----|------|----------|------------|--------|------------|---------------------|-------|--------|
| RSK-01 | **LLM hallucination in financial decisions** — Agent produces incorrect loan eligibility assessment, fraudulent transaction clearance, or non-compliant advice due to LLM confabulation | Technical / Regulatory | High | Critical | Critical | **Multi-layered defense:** (1) RAG grounding with source citations mandatory for every decision; (2) Hallucination detection pipeline comparing output to retrieved sources; (3) HITL mandatory for all consequential decisions above threshold; (4) Golden test suite regression testing weekly; (5) Confidence scoring — low confidence triggers automatic HITL regardless of threshold; (6) Agent never makes final decision on financial matters without human review in Phase 1 | CTO + CCO | Open |
| RSK-02 | **Regulatory non-compliance** — Platform fails to meet AML/BSA, PCI-DSS, SOX, or GDPR requirements, resulting in regulatory action, fines, or license impact | Regulatory | Medium | Critical | Critical | **Compliance-by-design:** (1) CCO involved from architecture phase (complete); (2) Audit Trail Service as mandatory architectural component; (3) HITL for all customer-impacting decisions; (4) Parallel-run with manual processes during transition; (5) Regulatory review at month 8 (not waiting until launch); (6) External compliance audit of platform before production; (7) Continuous compliance monitoring post-launch | CCO | Open |

### High Risks

| ID | Risk | Category | Probability | Impact | Mitigation Strategy | Owner | Status |
|----|------|----------|------------|--------|---------------------|-------|--------|
| RSK-03 | **Phase 1 timeline overrun** — 12-month deadline missed due to hiring delays, technical complexity, or integration issues | Delivery | High | High | (1) Define minimum viable Phase 1 (platform + CS Agent only; Loan Agent as fast-follow); (2) Engage vendor consultants for months 1-4; (3) Start procurement and compliance prep immediately; (4) Parallel workstreams to compress critical path; (5) Monthly timeline review with CTO | CTO | Open |
| RSK-04 | **AI talent acquisition failure** — Cannot hire 5-7 AI engineers within 3-month hiring window | Resource | High | High | (1) Engage specialist AI recruiting firm immediately; (2) Vendor consulting partnership for initial team augmentation; (3) Internal upskilling program for 3-5 existing engineers; (4) Remote hiring to expand talent pool; (5) Competitive compensation packages approved by HR | Platform Engineering Lead | Open |
| RSK-05 | **CBS integration complexity** — CBS SOAP APIs and batch processing prove more difficult to integrate than estimated; CDC implementation encounters data format issues | Technical | Medium | High | (1) CBS integration design starts in month 1 (before CBS team Q2-Q3 window); (2) CBS sandbox environment for development; (3) Fallback: batch-based integration if CDC fails; (4) Buffer time in CBS integration schedule; (5) CBS team engagement plan with clear deliverables | Data Engineering Lead | Open |
| RSK-06 | **Data sovereignty verification failure** — Managed services (Qdrant Cloud, LangSmith, cloud LLM) cannot guarantee sovereign deployment for customer data | Regulatory / Technical | Medium | High | (1) Sovereignty verification as pre-procurement gate; (2) Self-hosted fallback for every managed service; (3) PII tokenization as defense-in-depth (customer data never reaches managed service); (4) Bedrock sovereign region validated (AWS supports); (5) Legal review of all vendor data processing agreements | DPO + CTO | Open |
| RSK-07 | **Vendor lock-in** — Deep dependency on AWS ecosystem (Bedrock, EKS, MSK, RDS) creates switching cost and negotiation leverage loss | Strategic | Medium | High | (1) LLM abstraction layer supports multiple providers (Claude + Azure OpenAI); (2) Kubernetes is portable; (3) Kafka is open standard; (4) PostgreSQL is open source; (5) Avoid AWS-proprietary services where standard alternative exists; (6) Contractual exit clause review; (7) Annual vendor strategy review | CTO | Open |

### Medium Risks

| ID | Risk | Category | Probability | Impact | Mitigation Strategy | Owner | Status |
|----|------|----------|------------|--------|---------------------|-------|--------|
| RSK-08 | **LLM API cost escalation** — Token usage at scale exceeds $150K/month budget; cost optimization insufficient | Financial | Medium | Medium | (1) Model tiering (Haiku for simple, Sonnet for standard, Opus for complex); (2) Response caching for frequent queries; (3) Prompt optimization and compression; (4) Cost tracking per agent per division via LLM Gateway; (5) Budget alerts at 80%/90%/100% thresholds; (6) Monthly cost review with cost optimization sprints | Platform Engineering Lead | Open |
| RSK-09 | **Change management resistance** — Bank staff and unions resist AI automation; adoption below target | Organizational | Medium | Medium | (1) "Augmentation not replacement" messaging from day 1; (2) Union engagement early (before launch, not after); (3) Staff upskilling programs; (4) Pilot with willing teams; (5) Success stories and champion program; (6) No involuntary redundancies commitment for Phase 1 | Head of Digital Banking + HR | Open |
| RSK-10 | **LangGraph version instability** — Breaking changes in LangGraph require significant rework during development | Technical | High | Low | (1) Pin LangGraph version for Phase 1 development; (2) Maintain upgrade test suite; (3) Budget 1 sprint for LangGraph version upgrade per quarter; (4) Monitor LangChain release cycle; (5) Contribute to community for influence on roadmap | Platform Engineering Lead | Open |
| RSK-11 | **RAG retrieval quality insufficient** — RAG retrieval accuracy <90% on banking documents despite optimization | Technical | Medium | Medium | (1) Structure-aware chunking (ADR-004) for banking documents; (2) Golden test set with 100+ queries for continuous evaluation; (3) Hybrid search (vector + BM25) as Phase 1b fallback; (4) Parent-child chunking upgrade if accuracy gap; (5) Human evaluation loop for accuracy monitoring | Data Engineering Lead | Open |
| RSK-15 | **Knowledge base staleness** — Policy documents and regulatory texts not updated in knowledge base, leading to outdated agent decisions | Operational | Medium | Low | (1) Automated document re-indexing pipeline with DMS connectors; (2) Document freshness monitoring dashboard; (3) Division-level KB ownership with update SLAs; (4) Regulatory feed automation for regulatory document updates | Knowledge Manager | Open |

### Low Risks

| ID | Risk | Category | Probability | Impact | Mitigation Strategy | Owner | Status |
|----|------|----------|------------|--------|---------------------|-------|--------|
| RSK-12 | **HITL service becomes bottleneck** — Human reviewer queue grows faster than review capacity; SLA breaches impact customer experience | Operational | Low | High | (1) SLA monitoring with auto-escalation; (2) Reviewer capacity planning based on agent volume; (3) Confidence-based HITL bypass for high-confidence low-risk decisions; (4) Reviewer productivity tools (suggested actions, summary views) | Platform Engineering Lead | Open |
| RSK-13 | **Prompt injection attacks** — Malicious users craft inputs to manipulate agent behavior or extract unauthorized information | Security | Low | Medium | (1) Input sanitization layer; (2) System prompt hardening; (3) Output validation against expected format; (4) LLM guardrails (model-level safety features); (5) Penetration testing for prompt injection; (6) Monitoring for anomalous agent responses | Security Architect | Open |
| RSK-14 | **Embedding model changes require re-indexing** — Switching embedding model (e.g., Cohere v3 → v4) requires complete re-indexing of all knowledge bases | Technical | Low | Low | (1) Design for re-indexing from day 1 (automated pipeline); (2) Maintain model versioning in embedding metadata; (3) Zero-downtime re-indexing via index swap pattern; (4) Budget compute resources for quarterly re-indexing | Data Engineering Lead | Open |

---

## Risk Response Summary

| Response Type | Count | Examples |
|---------------|-------|---------|
| **Mitigate** | 12 | RSK-01 (hallucination defense layers), RSK-03 (timeline compression), RSK-08 (cost optimization) |
| **Accept** | 2 | RSK-10 (LangGraph version risk — accepted with pinning), RSK-14 (re-indexing — accepted with automation) |
| **Transfer** | 1 | RSK-02 (external compliance audit transfers verification to third party) |
| **Avoid** | 0 | None — all identified risks have active mitigation strategies |

## Risk Monitoring Plan

| Risk ID | Monitoring Method | Frequency | Early Warning Signal | Escalation Trigger |
|---------|------------------|-----------|---------------------|-------------------|
| RSK-01 | Golden test set accuracy; hallucination detection pipeline; HITL override rate | Weekly | Accuracy drop >5% from baseline; HITL override rate >20% | Accuracy <85% on any decision type |
| RSK-02 | Compliance checklist review; CCO review sessions; regulatory feedback | Monthly | Compliance gap identified in any audit area | External regulator inquiry or audit finding |
| RSK-03 | Sprint velocity; critical path milestone tracking; hiring pipeline | Bi-weekly | 2+ weeks behind critical path milestone | 4+ weeks behind; minimum viable Phase 1 activation |
| RSK-04 | Hiring pipeline metrics (applicants, interviews, offers) | Weekly | <3 qualified candidates in pipeline after 4 weeks | No hires after 8 weeks; escalate vendor augmentation |
| RSK-05 | CBS integration test results; CDC event lag; data quality metrics | Weekly (during integration phase) | CDC event lag >5 minutes; data format mismatches >5% | CBS team bandwidth unavailable in Q2; integration blocks agent development |
| RSK-08 | LLM cost dashboard; token usage per agent; cost per interaction | Daily dashboard; weekly review | Monthly cost >$120K (80% of $150K cap) | Monthly cost >$135K (90% of cap) |
