---
stepsCompleted: [1, 2, 3, 4, 5]
inputDocuments: ['stakeholder-map.md', 'problem-assessment.md']
workflowType: 'constraint-landscape'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
solution_scope: 'enterprise-platform'
technical_constraints: 8
organizational_constraints: 6
regulatory_constraints: 7
operational_constraints: 6
financial_constraints: 5
timeline_constraints: 4
total_constraints: 36
systems_mapped: 9
gaps_identified: 12
status: 'complete'
completedDate: '2026-02-08'
---

# Constraint Landscape

_AI Agentic Platform for Banking — Comprehensive constraint analysis across technical, organizational, regulatory, operational, and financial dimensions, with current technology landscape mapping and gap analysis._

## Constraint Registry

### Technical Constraints (TC)

| ID | Constraint | Category | Impact | Severity | Mitigation Approach |
|----|-----------|----------|--------|----------|-------------------|
| TC-01 | Legacy CBS uses SOAP APIs and batch-dominant processing; real-time data access limited | Systems Integration | Agent workflows requiring real-time account data must work within CBS batch cycles or use change-data-capture | High | Implement CDC (Change Data Capture) via Kafka for near-real-time CBS data; build API adapter layer for SOAP-to-REST translation |
| TC-02 | No existing vector database or embedding infrastructure | Platform | RAG pipeline requires greenfield vector DB deployment and embedding pipeline build | Critical | Deploy Qdrant/Pgvector as part of platform foundation; design embedding pipeline as a core platform service |
| TC-03 | Data format heterogeneity across 7+ vendor systems (JSON, XML, SOAP, CSV, proprietary) | Data | Integration layer must handle format translation; data quality varies by source | High | Build standardized integration contracts with canonical data models; implement data quality validation at ingestion |
| TC-04 | Customer data must remain in-region (data sovereignty) | Infrastructure | LLM API calls cannot send customer PII to external endpoints outside sovereign region | Critical | Use region-deployed LLM instances (Anthropic/Azure sovereign regions) or implement PII redaction before LLM calls; vector DB must be in-region |
| TC-05 | No existing Kubernetes or container orchestration platform | Infrastructure | LangGraph deployment requires containerized runtime; no existing container platform to leverage | High | Deploy Kubernetes cluster (EKS/AKS/GKE) as platform foundation; or use managed container services |
| TC-06 | Network segmentation between banking zones (DMZ, internal, secure) | Networking | Agent components must operate across network zones; CBS sits in secure zone with limited access | Medium | Design components to respect zone boundaries; API gateway in DMZ, agent runtime in internal, CBS adapter in secure zone |
| TC-07 | Limited internal AI/ML engineering skills | Skills | Team has strong Java/enterprise skills but limited Python/AI/LLM experience | High | Hire 3-5 AI engineers; upskill existing team; leverage vendor professional services for initial build; establish AI center of excellence |
| TC-08 | Existing monitoring stack (Datadog/Splunk) must be integrated, not replaced | Tooling | Agent observability (LangSmith/LangFuse) must feed into existing enterprise monitoring | Medium | Implement observability adapter pattern — LangSmith/LangFuse for agent-specific tracing, export metrics to Datadog/Splunk for enterprise view |

### Organizational Constraints (OC)

| ID | Constraint | Category | Impact | Severity | Mitigation Approach |
|----|-----------|----------|--------|----------|-------------------|
| OC-01 | Divisional autonomy — each division controls its own processes and data | Structure | Central platform must respect division boundaries while enabling cross-division knowledge sharing | High | Federated governance model — central platform team owns infrastructure, divisions own their agent configurations and knowledge bases |
| OC-02 | Change capacity limited — 2 major initiatives per division per year | Change Management | Platform rollout cannot consume all change capacity; divisions have competing priorities | High | Phased rollout — 1 division at a time; start with most willing division (likely Digital Banking); minimize change burden per division |
| OC-03 | Union considerations for automation affecting staff roles | Labor Relations | Automation perceived as job threat; union may resist if not engaged early | High | Engage union leadership early; frame as "augmentation not replacement"; commit to upskilling and redeployment; no involuntary redundancies in Phase 1 |
| OC-04 | Technology Governance Board requires architecture review approval before production deployment | Governance | Architecture must pass formal review before any production deployment; adds 4-8 weeks to timeline | Medium | Engage Governance Board early with architecture preview; iterate on feedback before formal submission; use ADRs as pre-approval artifacts |
| OC-05 | Vendor procurement cycle is 3-6 months for new technology vendors | Procurement | New vendor contracts (LLM provider, vector DB) require procurement process | High | Start procurement process immediately for known vendors; use existing cloud provider agreements where possible; evaluate open-source alternatives |
| OC-06 | Executive steering committee meets monthly — decisions between meetings require ad-hoc escalation | Decision-making | Monthly cadence may slow critical decisions; CTO can make interim decisions but prefers committee alignment | Medium | Align decision gates with committee schedule; establish interim decision authority for CTO on technical decisions; use async approvals for non-blocking decisions |

### Regulatory Constraints (RC)

| ID | Constraint | Category | Impact | Severity | Mitigation Approach |
|----|-----------|----------|--------|----------|-------------------|
| RC-01 | PCI-DSS: Card data must be encrypted at rest and in transit; restricted access; annual audit | Data Security | Vector DB must not store raw card data; LLM prompts must not include card numbers; strict access controls on agent components handling payment data | Critical | Implement PCI-DSS-compliant data handling — tokenize card data before agent processing; separate PCI scope from non-PCI agent components; annual PCI audit for platform |
| RC-02 | SOX: Financial controls must be documented, tested, and auditable | Financial Controls | Every agent decision affecting financial records must have complete audit trail with control evidence | High | Audit Trail service captures every agent decision with inputs, outputs, reasoning, and approver; SOX control matrix maps agent workflows to controls |
| RC-03 | AML/BSA: Transaction monitoring for suspicious activity; SAR filing requirements | Compliance | Compliance agent must meet or exceed current AML detection rates; cannot reduce monitoring coverage | Critical | Compliance agent validated against historical SAR cases; parallel-run with existing monitoring during transition; regulatory approval before decommissioning manual process |
| RC-04 | GDPR: Customer data subject rights (access, deletion, portability); lawful basis for processing; data minimization | Data Privacy | Vector DB embeddings of customer data must support deletion requests; LLM processing must have lawful basis; data retention policies must be enforced | High | Implement embedding deletion capability in vector DB; document lawful basis for each agent processing activity; automated data retention enforcement; DPIA for platform |
| RC-05 | Local central bank AI governance guidelines (emerging regulation) | AI Governance | Bank must demonstrate responsible AI practices; model explainability required for customer-facing decisions | High | Implement explainability framework for all agent decisions; bias testing for agent outputs; model governance documentation; proactive engagement with regulator on AI framework |
| RC-06 | Right to human review for automated decisions affecting customers (GDPR Art. 22) | Customer Rights | Customers must be able to request human review of any agent-made decision; HITL cannot be optional for consequential decisions | Critical | Human-in-the-Loop service is mandatory for consequential decisions (loan approval/denial, fraud blocks, account actions); customer opt-out from automated processing honored |
| RC-07 | Third-party risk management for cloud/AI vendors | Vendor Management | LLM providers and cloud infrastructure must meet bank's third-party risk management standards | Medium | Conduct vendor risk assessments for all AI/cloud vendors; contractual requirements for security, availability, data handling; annual vendor audits |

### Operational Constraints (OPC)

| ID | Constraint | Category | Impact | Severity | Mitigation Approach |
|----|-----------|----------|--------|----------|-------------------|
| OPC-01 | 99.99% uptime requirement for customer-facing banking services | Availability | Platform must achieve 99.99% availability for critical agent paths; maximum 52 minutes downtime per year | Critical | Multi-region deployment with active-active failover; circuit breakers for LLM API failures; graceful degradation to human agents; zero-downtime deployments |
| OPC-02 | <3 second P95 latency for customer-facing agent responses | Performance | Agent orchestration + RAG retrieval + LLM inference must complete within 3-second budget | High | Optimize RAG retrieval (<500ms); use cached embeddings; LLM streaming responses; pre-compute common queries; latency budget allocation across pipeline stages |
| OPC-03 | 24/7 operations — no maintenance windows for critical services | Operations | Platform updates and maintenance must be performed without service interruption | High | Blue-green deployments; canary releases for agent updates; rolling updates for infrastructure; separate agent versioning from platform versioning |
| OPC-04 | Disaster recovery with RPO <1 hour and RTO <4 hours | Business Continuity | Full platform state (conversation history, pending approvals, knowledge bases) must be recoverable | High | Cross-region replication for all stateful components (vector DB, knowledge graph, conversation state); automated DR runbooks; quarterly DR testing |
| OPC-05 | L1/L2 support must be able to triage agent issues without AI expertise | Support Model | Operational support team needs clear runbooks and observability without requiring LLM/AI knowledge | Medium | Build agent-specific monitoring dashboards; automated health checks with plain-language alerts; tiered runbooks (L1: restart/escalate, L2: investigate/configure, L3: AI engineering) |
| OPC-06 | Existing change management process requires 2-week lead time for production changes | Change Control | Agent configuration changes, knowledge base updates, and model updates must go through change control | Medium | Classify changes by risk tier — Tier 1 (knowledge base updates): streamlined approval, Tier 2 (agent config): standard change, Tier 3 (model/platform update): full change process |

### Financial Constraints (RSC)

| ID | Constraint | Category | Impact | Severity | Mitigation Approach |
|----|-----------|----------|--------|----------|-------------------|
| RSC-01 | Total platform budget: $8-12M over 24 months (CapEx + OpEx) | Budget | Must deliver core platform + 3 agents within budget; phases prioritized by ROI | High | Phase 1 (months 1-12): Platform + Customer Service + Loan agents ($5-7M); Phase 2 (months 13-24): Fraud + Compliance + Advisory agents ($3-5M) |
| RSC-02 | LLM API costs projected at $50K-150K/month at scale | Operating Cost | Token usage across 6 agents with high-volume customer service could drive significant API costs | High | Token optimization strategies — caching frequent queries, prompt compression, model tiering (Haiku for simple, Sonnet/Opus for complex); cost allocation per division |
| RSC-03 | ROI must be demonstrable within 12 months of Phase 1 launch | Financial Justification | Board expects measurable returns — FTE savings, fraud reduction, or revenue impact — within first year | High | Start with highest-ROI agents (customer service for volume, loan processing for revenue); establish measurement framework before launch; monthly ROI tracking |
| RSC-04 | CapEx/OpEx ratio preference: 60/40 (capitalize development, operate infrastructure) | Accounting | Architecture decisions must consider CapEx/OpEx classification; cloud consumption is OpEx, custom development can be CapEx | Medium | Maximize custom platform development (CapEx) in Phase 1; use cloud managed services judiciously (OpEx); work with finance on AI-specific capitalization rules |
| RSC-05 | Headcount constraint: maximum 15 new hires across 24 months | Staffing | Platform team size limited; must balance build vs buy vs augment decisions | High | Core team of 10-12 (AI engineers, platform engineers, data engineers); supplement with vendor professional services for peak periods; upskill 5-8 existing staff |

### Timeline Constraints (TLC)

| ID | Constraint | Category | Impact | Severity | Mitigation Approach |
|----|-----------|----------|--------|----------|-------------------|
| TLC-01 | Board-mandated Phase 1 delivery: 12 months from project approval | Hard Deadline | Platform + first 2 agents must be in production within 12 months | High | Aggressive but achievable — platform foundation (months 1-4), first agent pilot (months 5-8), production rollout (months 9-12); de-risk with parallel workstreams |
| TLC-02 | Regulatory compliance review adds 4-8 weeks before production | Gate | CCO and regulatory review cannot be bypassed; must be factored into timeline | High | Start regulatory review artifacts from month 1; engage CCO in architecture design; submit for review by month 8 to have approval by month 10 |
| TLC-03 | CBS integration dependency — CBS team has limited bandwidth (Q2-Q3 availability) | Resource | CBS team can support integration work only during Q2-Q3; must align platform integration schedule | Medium | Prioritize CBS integration design in Q1; execute integration during Q2-Q3 CBS team availability window; use CBS sandbox for development before integration window |
| TLC-04 | Vendor procurement must start immediately — 3-6 month lead time | Procurement | LLM provider and vector DB contracts must be in place before development can begin at scale | High | Initiate procurement for LLM provider and vector DB vendor in month 1; use open-source alternatives for development environment; production vendor contracts needed by month 4 |

## Current Technology Landscape

### Systems Inventory

| System | Category | Technology | Version/Age | Integration Pattern | Data Sensitivity | Criticality |
|--------|----------|-----------|-------------|--------------------|-----------------| ------------|
| Core Banking System (CBS) | Core Business | Proprietary (vendor) | 10+ years | SOAP APIs, batch files, CDC possible | Highly sensitive (PII, financial) | Mission-critical |
| CRM | Core Business | Salesforce/Dynamics | 5 years | REST API, webhooks | Sensitive (PII) | High |
| Loan Origination System | Core Business | Proprietary (vendor) | 7 years | REST API, batch processing | Highly sensitive (PII, financial) | High |
| Transaction Monitoring | Compliance | Vendor AML solution | 5 years | Batch feeds, alert APIs | Highly sensitive (financial) | Mission-critical |
| Document Management | Data | SharePoint/vendor DMS | 8 years | REST API, file share | Mixed (policies public, customer docs sensitive) | Medium |
| RPA Platform | Automation | UiPath/Automation Anywhere | 4 years | Screen scraping, API bots | Process-dependent | Medium |
| Existing Chatbot | Customer | Vendor chatbot platform | 3 years | REST API, webhook | Low-moderate (no financial data) | Medium |
| Monitoring/Observability | Infrastructure | Datadog + Splunk | 3 years | APIs, agents, log forwarders | Operational data | High |
| Identity & Access | Security | Active Directory + SAML/OIDC | Enterprise-wide | SAML 2.0, OIDC, LDAP | Credentials, access policies | Mission-critical |

### Integration Point Mapping

| Source System | Target System | Integration Pattern | Data Types | Frequency | Reliability | Pain Points |
|--------------|--------------|--------------------|-----------|-----------| -----------|-------------|
| CBS | CRM | Batch file transfer (nightly) | Customer data, account summaries | Daily batch | Medium — occasional sync failures | Data 24h stale; sync failures cause data inconsistency |
| CBS | Loan Origination | REST API + batch | Account data, credit data | Real-time (limited) + daily batch | Medium | Slow API responses; batch dependency for complex queries |
| CBS | Transaction Monitoring | Batch feed | Transaction records | Every 4 hours | High | 4-hour lag creates detection delay; format changes break feeds |
| CBS | RPA Bots | Screen scraping + API | Account operations | Real-time (fragile) | Low — screen changes break bots | Highest maintenance cost; frequent breakage on CBS UI changes |
| CRM | Chatbot | REST API | Customer context, FAQ | Real-time | Medium | Limited customer context available to chatbot; incomplete profile data |
| Document Management | Manual access | File share, web UI | Policy documents, procedures | On-demand (manual) | N/A | No programmatic semantic search; manual document discovery |
| Transaction Monitoring | Compliance team | Alert dashboard, email | Alerts, SAR candidates | Real-time alerts | High | 85%+ false positive rate; alert fatigue |

### Data Store Mapping

| Data Store | System of Record | Data Types | Volume | Privacy Classification | Retention Policy |
|-----------|-----------------|-----------|--------|----------------------|-----------------|
| CBS Database | CBS | Customer accounts, transactions, balances | 50M+ accounts, 1B+ transactions/year | Highly sensitive — PCI, PII | 7 years (regulatory) |
| CRM Database | CRM | Customer profiles, interaction history, preferences | 10M+ customer records | Sensitive — PII | 5 years |
| Document Repository | DMS | Policy documents, regulatory texts, procedures | 50K+ documents, growing 10%/year | Mixed — policies public, customer docs sensitive | Varies by document type |
| Transaction Monitoring DB | TM System | Alert history, SAR records, investigation notes | 10M+ alerts/year | Highly sensitive — regulatory | 7 years (regulatory) |
| Loan Data | Loan Origination | Applications, decisions, documents, credit data | 500K+ applications/year | Highly sensitive — PII, financial | 10 years (regulatory) |

### As-Is Context Diagram

```mermaid
graph TB
    subgraph "External"
        CUST[Banking Customers]
        REG[Banking Regulators]
        VENDOR[Technology Vendors]
    end

    subgraph "DMZ"
        CHAT[Existing Chatbot]
        WEB[Web/Mobile Banking]
    end

    subgraph "Internal Zone"
        CRM[CRM System]
        RPA[RPA Platform]
        DMS[Document Management]
        MON[Monitoring - Datadog/Splunk]
    end

    subgraph "Secure Zone"
        CBS[Core Banking System]
        LOS[Loan Origination]
        TM[Transaction Monitoring]
        IAM[Identity & Access Management]
    end

    CUST --> WEB
    CUST --> CHAT
    WEB --> CBS
    CHAT --> CRM
    CBS -- "Batch (nightly)" --> CRM
    CBS -- "Batch (4hr)" --> TM
    CBS -- "API + Batch" --> LOS
    RPA -- "Screen scrape" --> CBS
    TM -- "Alerts" --> MON
    REG -- "Submissions" --> TM
    DMS -- "Manual access" --> CRM
    IAM --> CBS
    IAM --> CRM
    IAM --> LOS
```

## Gap Analysis

### Capability Gaps

| ID | Gap Description | Current State | Required State | Severity | Related Constraints | Resolution Approach |
|----|----------------|--------------|---------------|----------|--------------------|--------------------|
| GAP-01 | No semantic knowledge retrieval infrastructure | No vector DB, no embeddings, no semantic search | RAG pipeline with vector DB, embedding service, retrieval API | Critical | TC-02, RSC-01 | Build — Deploy Qdrant/Pgvector + build embedding pipeline as core platform service |
| GAP-02 | No multi-agent orchestration framework | No LangGraph, no agent runtime, no workflow state management | LangGraph-based agent orchestrator with state persistence and conditional routing | Critical | TC-05, TC-07, RSC-05 | Build — Deploy LangGraph on Kubernetes with custom agent framework |
| GAP-03 | No LLM integration or AI reasoning capability | No LLM APIs, no prompt engineering, no AI inference pipeline | LLM integration layer with prompt management, response parsing, streaming | Critical | TC-04, RSC-02, RC-05 | Build — LLM abstraction layer supporting multiple providers with region-aware routing |
| GAP-04 | No human-in-the-loop workflow service | Binary automation — full auto or full manual | Configurable HITL checkpoints with context preservation, approval queues, SLA tracking | High | RC-06, OPC-01 | Build — Custom HITL service integrated with LangGraph checkpoint mechanism |
| GAP-05 | No agent-level observability and audit trail | System-level monitoring only (Datadog/Splunk) | Agent decision tracing, token usage, latency per step, audit evidence generation | High | RC-02, TC-08, OPC-05 | Build — LangSmith/LangFuse for agent tracing + audit trail service + Datadog export adapter |
| GAP-06 | No real-time event streaming infrastructure | Batch processing dominant (CBS 4hr, CRM nightly) | Event streaming for real-time agent triggers and data freshness | High | TC-01, OPC-02 | Build — Deploy Kafka/Redis Streams; implement CDC for CBS; event-driven integration patterns |
| GAP-07 | No knowledge graph for entity relationships | Entities (customer-product-regulation) scattered across systems with no relationship modeling | Knowledge graph connecting customers, products, regulations, policies for relationship queries | Medium | TC-03 | Build — Deploy Neo4j/FalkorDB; build entity extraction and relationship mapping pipelines |
| GAP-08 | No container orchestration platform | VM-based deployment, no Kubernetes | Kubernetes cluster for LangGraph, agent services, RAG pipeline components | High | TC-05, OPC-01, OPC-03 | Build — Deploy managed Kubernetes (EKS/AKS/GKE); establish platform engineering practices |

### Integration Gaps

| ID | Gap Description | Current State | Required State | Severity | Resolution Approach |
|----|----------------|--------------|---------------|----------|-------------------|
| GAP-09 | CBS real-time data access | SOAP API (slow) + batch files (4hr lag) | Near-real-time account/transaction data for agent workflows | High | Implement CDC via Kafka; build CBS API adapter with caching; accept eventual consistency for non-critical data |
| GAP-10 | Unified document ingestion for RAG | Manual document access via file share/web UI | Automated document ingestion, chunking, embedding for RAG knowledge bases | Critical | Build document ingestion pipeline — connectors for DMS, regulatory feeds; automated chunking + embedding; scheduled re-indexing |
| GAP-11 | Cross-system identity and context aggregation | Separate identities across CBS, CRM, LOS; no unified customer view for agent context | Unified customer context aggregation for agent workflows | High | Build customer context service — aggregates identity and context from CBS + CRM + LOS; caches for agent performance |

### Capacity Gaps

| ID | Gap Description | Current State | Required State | Severity | Resolution Approach |
|----|----------------|--------------|---------------|----------|-------------------|
| GAP-12 | AI/ML engineering team capacity | 0 AI engineers; limited Python/AI skills | 10-12 person platform team with AI, data, and platform engineering expertise | Critical | Hire 5-7 AI/platform engineers; upskill 3-5 existing engineers; supplement with vendor PS for initial 6 months |

## Dependency Matrix

| Gap | Depends On | Blocks | Priority Order |
|-----|-----------|--------|---------------|
| GAP-08 (Kubernetes) | Vendor procurement (TLC-04) | GAP-02, GAP-04, GAP-05 | 1st — Foundation |
| GAP-12 (Team) | Hiring process (RSC-05) | All gaps | 1st — Parallel with infrastructure |
| GAP-01 (Vector DB) | GAP-08, vendor procurement | GAP-10, GAP-03 | 2nd — Core infrastructure |
| GAP-06 (Event Streaming) | GAP-08 | GAP-09 | 2nd — Parallel with vector DB |
| GAP-03 (LLM Integration) | GAP-01, vendor procurement (TLC-04) | GAP-02, GAP-04 | 3rd — After vector DB |
| GAP-02 (Agent Orchestration) | GAP-03, GAP-08 | GAP-04, GAP-05 | 4th — After LLM integration |
| GAP-10 (Document Ingestion) | GAP-01 | Agent knowledge bases | 4th — Parallel with orchestration |
| GAP-09 (CBS Real-time) | GAP-06, CBS team (TLC-03) | Agent data freshness | 4th — During CBS team availability |
| GAP-04 (HITL) | GAP-02 | Production deployment | 5th — After orchestration |
| GAP-05 (Observability) | GAP-02, TC-08 | Production readiness | 5th — Parallel with HITL |
| GAP-11 (Context Aggregation) | GAP-09, GAP-06 | Customer-facing agents | 5th — After CBS integration |
| GAP-07 (Knowledge Graph) | GAP-01 | Enhanced relationship queries | 6th — Phase 2 consideration |

## Key Findings

### Critical Path
The critical dependency chain is: **Kubernetes (GAP-08) → Vector DB (GAP-01) → LLM Integration (GAP-03) → Agent Orchestration (GAP-02) → HITL (GAP-04) → Production Readiness**. This chain must be executed in sequence and defines the minimum timeline.

### Most Constrained Areas
1. **Data sovereignty (TC-04 + RC-04)** — The intersection of customer data residency requirements with cloud LLM API usage is the single most architecturally constraining factor. Every design decision must be validated against this constraint.
2. **Team capacity (GAP-12 + RSC-05)** — 15-person headcount limit across 24 months with 0 existing AI expertise is the tightest resource constraint. Vendor augmentation and aggressive upskilling are essential.
3. **CBS integration window (TLC-03)** — CBS team availability limited to Q2-Q3 creates a hard scheduling constraint for all CBS-dependent agent workflows.

### Quick Wins
1. **Document ingestion pipeline** — Can start immediately once vector DB is deployed; doesn't require CBS integration
2. **Customer service agent** — Least dependent on CBS real-time data; can work with CRM API + document RAG
3. **Observability adapter** — Can be built incrementally alongside agent development

### Constraint Interactions
- **RC-06 (Right to human review) + OPC-01 (99.99% uptime):** HITL service is both a regulatory requirement AND a reliability dependency — if HITL is down, agents cannot make consequential decisions, creating a availability single point of failure. HITL must be designed with same availability as core banking.
- **RSC-02 (LLM costs) + OPC-02 (3s latency):** Cost optimization (model tiering, caching) and latency optimization are aligned — smaller models for simple queries are both cheaper AND faster. But complex queries requiring Opus-tier models may face both cost AND latency tension.
- **TC-04 (Data sovereignty) + RSC-02 (LLM costs):** Region-deployed LLM instances typically cost more than shared cloud endpoints; sovereign deployment constrains cost optimization options.
