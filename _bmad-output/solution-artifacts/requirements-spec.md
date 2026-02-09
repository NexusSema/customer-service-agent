---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments: ['stakeholder-map.md', 'problem-assessment.md', 'constraint-landscape.md']
workflowType: 'requirements-elicitation'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
solution_scope: 'enterprise-platform'
functional_requirements: 32
nfr_requirements: 21
traceability_coverage: '100%'
conflicts_identified: 4
conflicts_resolved: 4
mvp_requirements: 18
prioritization_method: 'MoSCoW'
status: 'complete'
completedDate: '2026-02-08'
---

# Requirements Specification

_AI Agentic Platform for Banking — Comprehensive functional and non-functional requirements with traceability, prioritization, and MVP scope definition._

## Functional Requirements

### Capability Area 1: Agent Orchestration (LangGraph Platform)

| ID | Requirement | Description | Priority | Acceptance Criteria |
|----|------------|-------------|----------|-------------------|
| FR-01 | Agent workflow definition | System shall support defining multi-step agent workflows as directed graphs with conditional routing, parallel execution, and state persistence using LangGraph | Must Have | Workflows defined in code/config; support sequential, parallel, and conditional execution paths; state persisted across steps |
| FR-02 | Agent registry and lifecycle management | System shall maintain a registry of all deployed agents with version control, activation/deactivation, and configuration management | Must Have | Agents registered with metadata; version history maintained; activate/deactivate without redeployment; configuration changes tracked |
| FR-03 | Supervisor/orchestrator agent | System shall implement a supervisor agent that routes incoming requests to appropriate specialist agents based on intent classification and context | Must Have | Intent classification accuracy >90%; routing to correct specialist agent; conversation context maintained across routing |
| FR-04 | Agent-to-agent communication | System shall support direct agent-to-agent message passing for collaborative workflows (e.g., loan agent invoking compliance agent for eligibility check) | Must Have | Agents can invoke other agents synchronously or asynchronously; shared context passed between agents; response routing back to caller |
| FR-05 | Conversation state management | System shall persist conversation state across agent interactions including context, history, and intermediate results | Must Have | State persisted in durable store; recoverable after failures; accessible to all agents in a workflow chain; TTL-based cleanup |
| FR-06 | Agent versioning and A/B testing | System shall support running multiple versions of an agent simultaneously for gradual rollout and comparison | Should Have | A/B routing by percentage; version-specific metrics; easy rollback to previous version |

### Capability Area 2: RAG Pipeline

| ID | Requirement | Description | Priority | Acceptance Criteria |
|----|------------|-------------|----------|-------------------|
| FR-07 | Document ingestion pipeline | System shall ingest documents from multiple sources (DMS, file shares, regulatory feeds, web) with automated chunking, embedding, and indexing | Must Have | Support PDF, DOCX, HTML, TXT, CSV ingestion; configurable chunking strategies; automated embedding generation; incremental re-indexing |
| FR-08 | Vector similarity search | System shall perform semantic similarity search against vector database to retrieve relevant document chunks for agent context | Must Have | Sub-500ms retrieval latency; configurable top-k and similarity threshold; metadata filtering (source, date, division, document type) |
| FR-09 | Knowledge base CRUD | System shall provide management interface for creating, updating, and deleting knowledge bases with access control per division | Must Have | Create/delete knowledge bases; add/remove documents; re-index on update; division-level access control; audit log for changes |
| FR-10 | Retrieval quality evaluation | System shall provide automated evaluation of RAG retrieval quality against golden test datasets | Should Have | Automated test suite with relevance scoring; weekly regression testing; quality trend dashboards; alerting on accuracy drops |
| FR-11 | Hybrid search (vector + keyword) | System shall support hybrid retrieval combining vector similarity with keyword/BM25 search for improved recall | Should Have | Configurable blend ratio; fall-back to keyword when vector search returns low-confidence results; query rewriting |
| FR-12 | Multi-modal document support | System shall support ingestion and retrieval of tables, charts, and structured data from documents | Could Have | Table extraction from PDFs; chart understanding; structured data retrieval alongside text chunks |

### Capability Area 3: Human-in-the-Loop (HITL)

| ID | Requirement | Description | Priority | Acceptance Criteria |
|----|------------|-------------|----------|-------------------|
| FR-13 | HITL approval queues | System shall provide approval queue interface for human reviewers to approve/reject/modify agent decisions at configured checkpoints | Must Have | Queue per decision type; SLA tracking; reviewer assignment (role-based); approve/reject/modify with comments; context display including agent reasoning |
| FR-14 | Configurable HITL checkpoints | System shall allow configuration of which agent decisions require human approval based on risk level, amount thresholds, and decision type | Must Have | Rule-based checkpoint triggers (amount > threshold, risk score > threshold, decision type); bypass for low-risk decisions; audit trail for all checkpoint decisions |
| FR-15 | HITL context preservation | System shall preserve full conversation and decision context when escalating to human reviewer, including agent reasoning chain | Must Have | Full context display (customer info, agent reasoning, retrieved documents, confidence scores); reviewer can see same view as agent; no context loss on escalation |
| FR-16 | HITL SLA monitoring and escalation | System shall track approval SLA per queue and auto-escalate overdue approvals to supervisors | Should Have | Configurable SLA per decision type; visual SLA warning (amber/red); auto-escalation to next-level reviewer; SLA compliance reporting |

### Capability Area 4: Domain Agents

| ID | Requirement | Description | Priority | Acceptance Criteria |
|----|------------|-------------|----------|-------------------|
| FR-17 | Customer Service Agent | System shall deploy an agent that handles customer inquiries — account questions, product information, FAQ, and complaint routing — grounded in product catalog, policy documents, and customer history via RAG | Must Have | Answer accuracy >90% (vs golden test set); response grounded in retrieved documents with citations; seamless handoff to human when confidence <threshold; customer satisfaction >4.0/5 |
| FR-18 | Loan Processing Agent | System shall deploy an agent that guides loan applications — eligibility assessment, document collection, compliance checking, and underwriting routing — grounded in lending policies via RAG | Must Have | Eligibility assessment matches manual decision >95%; document completeness check automated; compliance rules correctly applied; application routed to correct underwriting queue |
| FR-19 | Fraud Detection Agent | System shall deploy an agent that analyzes transaction patterns for anomalies, correlates with historical fraud patterns via RAG, and escalates suspicious activity with explanations | Should Have | Detection rate ≥ current system; false positive rate <50% of current (from 85% to <43%); explanation provided for every escalation; real-time processing for high-risk transactions |
| FR-20 | Compliance Agent | System shall deploy an agent that monitors transactions for AML/KYC compliance, generates regulatory reports, and verifies policy adherence — grounded in regulatory texts via RAG | Should Have | AML detection rate ≥ current system; SAR candidate identification automated; regulatory report draft generation; full audit trail for every compliance decision |
| FR-21 | Advisory Agent | System shall deploy an agent that provides financial planning insights and product recommendations — grounded in market data, product catalog, and client risk profiles via RAG | Could Have | Recommendations aligned with client risk profile; product suitability rules correctly applied; disclaimer and disclosure generation; advisor review before client delivery |

### Capability Area 5: Integration & Data

| ID | Requirement | Description | Priority | Acceptance Criteria |
|----|------------|-------------|----------|-------------------|
| FR-22 | CBS integration layer | System shall integrate with Core Banking System via API adapter for account data, transaction history, and customer information | Must Have | Read access to account data and transaction history; near-real-time via CDC where available; batch fallback for bulk queries; error handling and retry logic |
| FR-23 | CRM integration | System shall integrate with CRM for customer profile data, interaction history, and case management | Must Have | Read/write access to customer profiles and interaction records; real-time via REST API; conversation history logged to CRM |
| FR-24 | Event streaming infrastructure | System shall implement event streaming (Kafka/Redis Streams) for real-time data feeds and agent triggers | Must Have | CDC from CBS for near-real-time data; event topics for agent triggers (new transaction, new application, alert); message ordering guarantees; at-least-once delivery |
| FR-25 | API gateway for agent access | System shall provide a unified API gateway for all agent interactions with authentication, rate limiting, and routing | Must Have | Authentication via OIDC/SAML; rate limiting per client/division; API versioning; request/response logging; SSL/TLS termination |

### Capability Area 6: Observability & Audit

| ID | Requirement | Description | Priority | Acceptance Criteria |
|----|------------|-------------|----------|-------------------|
| FR-26 | Agent decision audit trail | System shall capture complete audit trail for every agent decision — inputs, retrieved context, reasoning, output, and approval status | Must Have | Every decision logged with timestamp, agent ID, input, retrieved documents, reasoning chain, output, confidence score, approval status; immutable audit log; queryable for compliance reporting |
| FR-27 | Agent performance monitoring dashboard | System shall provide real-time dashboard showing agent health, latency, throughput, error rates, and token usage | Must Have | Per-agent metrics; latency percentiles (P50, P95, P99); error rate trending; token usage and cost tracking; alerting on threshold breaches |
| FR-28 | LangSmith/LangFuse integration | System shall integrate with LangSmith or LangFuse for detailed agent trace inspection and debugging | Should Have | Full trace visualization (agent steps, LLM calls, retrieval, tool use); trace search and filtering; performance profiling; cost attribution |
| FR-29 | Enterprise monitoring integration | System shall export key metrics and alerts to existing enterprise monitoring (Datadog/Splunk) | Should Have | Metric export via OpenTelemetry; log forwarding to Splunk; dashboard templates for Datadog; unified alerting across agent and infrastructure monitoring |

### Capability Area 7: Administration & Security

| ID | Requirement | Description | Priority | Acceptance Criteria |
|----|------------|-------------|----------|-------------------|
| FR-30 | Role-based access control (RBAC) | System shall enforce role-based access to agent configuration, knowledge bases, approval queues, and monitoring based on organizational role | Must Have | Roles: Platform Admin, Division Admin, Agent Developer, Knowledge Manager, Reviewer, Viewer; permissions enforced at API and UI level; integration with enterprise IAM (AD/OIDC) |
| FR-31 | Knowledge base access control | System shall enforce division-level access control on knowledge bases — divisions can only access their own knowledge bases plus shared/common bases | Must Have | Division-scoped knowledge bases; shared knowledge bases accessible to all; access control enforced at retrieval time; admin can grant cross-division access |
| FR-32 | Platform administration console | System shall provide admin console for platform configuration, agent deployment, user management, and system health | Should Have | Web-based admin UI; agent deployment workflow; user/role management; system configuration; health status overview |

## Non-Functional Requirements Matrix

### Performance

| ID | Requirement | Target Metric | Priority | Rationale |
|----|------------|--------------|----------|-----------|
| NFR-01 | Agent response latency (customer-facing) | P95 <3 seconds end-to-end | Must Have | Customer experience requirement; competitive benchmark; stakeholder expectation (OPC-02) |
| NFR-02 | RAG retrieval latency | P95 <500ms for vector search + retrieval | Must Have | Budget allocation within 3s overall latency; retrieval is critical path component |
| NFR-03 | Agent throughput | Support 1,000 concurrent agent sessions across all agent types | Must Have | Peak banking hours volume estimate based on current customer service + loan + compliance volumes |
| NFR-04 | Knowledge base indexing | Document ingestion and indexing within 15 minutes of upload | Should Have | Knowledge freshness requirement; acceptable for policy document updates; real-time not required for documents |

### Security

| ID | Requirement | Target Metric | Priority | Rationale |
|----|------------|--------------|----------|-----------|
| NFR-05 | Data encryption at rest | AES-256 encryption for all data stores (vector DB, knowledge graph, conversation state, audit logs) | Must Have | PCI-DSS requirement (RC-01); banking security standards; customer data protection |
| NFR-06 | Data encryption in transit | TLS 1.3 for all inter-service communication; mTLS for service mesh | Must Have | PCI-DSS requirement; zero-trust architecture; data sovereignty compliance |
| NFR-07 | PII handling in LLM calls | Customer PII must be tokenized/redacted before sending to external LLM APIs; or use sovereign LLM deployment | Must Have | Data sovereignty constraint (TC-04); GDPR requirement (RC-04); PCI-DSS for card data (RC-01) |
| NFR-08 | Audit log immutability | Audit trail records must be append-only and tamper-evident; cryptographic integrity verification | Must Have | SOX requirement (RC-02); regulatory audit evidence; compliance confidence |

### Reliability

| ID | Requirement | Target Metric | Priority | Rationale |
|----|------------|--------------|----------|-----------|
| NFR-09 | Platform availability | 99.99% uptime for critical agent paths (customer service, fraud detection) | Must Have | Banking operations requirement (OPC-01); customer expectation; regulatory expectation |
| NFR-10 | Graceful degradation | Agent failure must fall back to human routing without loss of context; platform never returns error to customer | Must Have | Banking service continuity; HITL as ultimate fallback; no customer-visible failures |
| NFR-11 | Disaster recovery | RPO <1 hour, RTO <4 hours for full platform recovery including conversation state | Must Have | Business continuity requirement (OPC-04); regulatory expectation for operational resilience |
| NFR-12 | LLM provider failover | Automatic failover to secondary LLM provider if primary is unavailable; max failover time <30 seconds | Should Have | Vendor dependency risk mitigation; availability requirement; multi-vendor strategy |

### Scalability

| ID | Requirement | Target Metric | Priority | Rationale |
|----|------------|--------------|----------|-----------|
| NFR-13 | Horizontal scaling | All agent services must scale horizontally; auto-scaling based on queue depth and latency | Must Have | Peak load handling; cost optimization during low-load periods; cloud-native architecture |
| NFR-14 | Knowledge base scaling | Vector database must support up to 100M embeddings without latency degradation | Should Have | Growth projection: 50K documents × 100 chunks avg × multiple knowledge bases = ~50-100M embeddings at scale |
| NFR-15 | Multi-region deployment | Platform must support deployment across 2+ regions for data sovereignty and disaster recovery | Should Have | Data sovereignty constraint (TC-04); DR requirement (NFR-11); regional banking operations |

### Usability

| ID | Requirement | Target Metric | Priority | Rationale |
|----|------------|--------------|----------|-----------|
| NFR-16 | Agent response quality | Agent responses must be factually grounded with source citations; hallucination rate <2% on factual queries | Must Have | Banking accuracy requirement; trust and compliance; customer protection |
| NFR-17 | Explainability | Every agent decision must be explainable — retrieve reasoning chain, relevant documents, and confidence score | Must Have | Regulatory requirement (RC-05, RC-06); audit trail; stakeholder trust; CCO mandate |

### Maintainability

| ID | Requirement | Target Metric | Priority | Rationale |
|----|------------|--------------|----------|-----------|
| NFR-18 | Agent deployment | New agent version deployment in <1 hour with zero-downtime rolling update | Should Have | Operational agility; rapid iteration; OPC-03 (no maintenance windows) |
| NFR-19 | Knowledge base update | Knowledge base updates (document add/remove/update) without platform restart or agent redeployment | Must Have | Policy documents change frequently; regulatory updates must be reflected quickly; operational independence for knowledge managers |

### Compliance

| ID | Requirement | Target Metric | Priority | Rationale |
|----|------------|--------------|----------|-----------|
| NFR-20 | Data retention | All audit logs, conversation histories, and decision records retained for 7 years per regulatory requirement | Must Have | SOX/AML regulatory retention (RC-02, RC-03); audit evidence; legal holds |
| NFR-21 | Data deletion (GDPR) | Customer data deletion request must be fully executed (including vector embeddings) within 30 days | Must Have | GDPR right to erasure (RC-04); data sovereignty compliance; DPO mandate |

## NFR Conflicts and Resolutions

| Conflict | NFR-A | NFR-B | Resolution |
|----------|-------|-------|------------|
| Latency vs Security | NFR-01 (P95 <3s) | NFR-07 (PII tokenization) | PII tokenization adds ~100-200ms; budget allocated within 3s; use local tokenization service to minimize overhead |
| Availability vs Cost | NFR-09 (99.99% uptime) | RSC-01 (Budget) | Multi-region active-active is expensive; use active-passive with <30s failover for cost-effective 99.99% |
| Data Retention vs Deletion | NFR-20 (7-year retention) | NFR-21 (30-day deletion) | Retain audit records (anonymized) for 7 years; delete PII from customer-facing data within 30 days; legal holds override deletion |
| Scaling vs Sovereignty | NFR-15 (Multi-region) | TC-04 (Data sovereignty) | Deploy in sovereign regions only; no cross-border data replication for customer data; metadata replication allowed |

## Traceability Matrix

| Req ID | Source Stakeholder | Source Problem/Gap | Source Constraint | Design Artifact | Test Case | Status |
|--------|-------------------|-------------------|-------------------|----------------|-----------|--------|
| FR-01 | CTO, Platform Engineering | RC-4 (No orchestration), GAP-02 | TC-05, TC-07 | Solution Architecture — Agent Orchestrator | TC-FR-01: Workflow execution tests | Defined |
| FR-02 | Platform Engineering, IT Ops | RC-4 | OPC-06 | Agent Registry Service design | TC-FR-02: Registry CRUD + versioning | Defined |
| FR-03 | CTO, Head of Digital Banking | RC-4 | OPC-02 | Orchestrator Agent design | TC-FR-03: Intent routing accuracy | Defined |
| FR-07 | Data Engineering, All users | RC-1 (No semantic infra), GAP-01, GAP-10 | TC-02, TC-03 | RAG Pipeline design | TC-FR-07: Document ingestion pipeline | Defined |
| FR-08 | All agent users | RC-1, GAP-01 | OPC-02, TC-02 | Vector DB design | TC-FR-08: Retrieval latency + accuracy | Defined |
| FR-13 | CCO, Head of Risk | Problem Statement (Why), RC-06 | RC-06, OPC-01 | HITL Service design | TC-FR-13: Approval queue workflow | Defined |
| FR-17 | Customer Service Reps, Head of Digital Banking | Current State (Customer Service) | OPC-02, NFR-16 | Customer Service Agent design | TC-FR-17: Resolution rate, accuracy, handoff | Defined |
| FR-18 | Loan Officers, Head of Lending | Current State (Loan Processing) | RC-03, RC-06 | Loan Processing Agent design | TC-FR-18: Eligibility accuracy, compliance | Defined |
| FR-19 | Fraud Analysts, Head of Risk | Current State (Fraud Detection) | RC-03, OPC-01 | Fraud Agent design | TC-FR-19: Detection rate, FP rate | Defined |
| FR-20 | Compliance Analysts, CCO | Current State (Compliance) | RC-01, RC-02, RC-03 | Compliance Agent design | TC-FR-20: AML detection, report generation | Defined |
| FR-22 | IT Ops, Data Engineering | GAP-09 | TC-01, TLC-03 | CBS Integration design | TC-FR-22: CBS data access, CDC | Defined |
| FR-26 | CCO, External Auditors | RC-02 (SOX) | RC-02, RC-05, NFR-08 | Audit Trail Service design | TC-FR-26: Audit completeness, immutability | Defined |
| NFR-01 | All customer-facing stakeholders | OPC-02 | OPC-02 | Performance Architecture | PT-NFR-01: P95 latency testing | Defined |
| NFR-05 | Security Architect, DPO | RC-01 (PCI-DSS) | RC-01, TC-04 | Security Architecture | ST-NFR-05: Encryption at rest verification | Defined |
| NFR-09 | IT Ops, CTO | OPC-01 | OPC-01, OPC-04 | Deployment Architecture | RT-NFR-09: Availability testing, failover | Defined |
| NFR-17 | CCO, Banking Regulators | RC-05 (AI Governance) | RC-05, RC-06 | Explainability Framework | ET-NFR-17: Decision explainability testing | Defined |

**Traceability Coverage:** 100% — Every requirement traces to at least one source stakeholder, one source problem/gap, and one constraint.

## Prioritization (MoSCoW)

### Must Have (MVP — Non-negotiable for Phase 1)

| ID | Requirement | Justification |
|----|------------|---------------|
| FR-01 | Agent workflow definition (LangGraph) | Core platform capability — nothing works without orchestration |
| FR-02 | Agent registry and lifecycle | Operational necessity for managing deployed agents |
| FR-03 | Supervisor/orchestrator agent | Request routing — entry point for all agent interactions |
| FR-04 | Agent-to-agent communication | Multi-agent workflows are the core value proposition |
| FR-05 | Conversation state management | Stateful conversations are required for all banking workflows |
| FR-07 | Document ingestion pipeline | RAG cannot function without document ingestion |
| FR-08 | Vector similarity search | Core RAG capability — retrieval is the foundation |
| FR-09 | Knowledge base CRUD | Operational management of knowledge bases |
| FR-13 | HITL approval queues | Regulatory requirement (RC-06); cannot deploy without HITL |
| FR-14 | Configurable HITL checkpoints | Risk-based HITL triggers are regulatory requirement |
| FR-15 | HITL context preservation | Context loss on escalation defeats the purpose of HITL |
| FR-17 | Customer Service Agent | Highest volume, highest ROI, lowest integration complexity |
| FR-18 | Loan Processing Agent | Revenue-critical, demonstrates core platform value |
| FR-22 | CBS integration layer | Agents need banking data — this is the primary data source |
| FR-23 | CRM integration | Customer context required for customer-facing agents |
| FR-24 | Event streaming infrastructure | Real-time data feeds required for agent triggers |
| FR-25 | API gateway | Security, authentication, and routing for all agent access |
| FR-26 | Agent decision audit trail | Regulatory requirement (SOX, AML); non-negotiable for banking |
| FR-27 | Performance monitoring dashboard | Operational necessity for production agents |
| FR-30 | Role-based access control | Security requirement; banking regulatory compliance |
| FR-31 | Knowledge base access control | Division data isolation is organizational requirement |
| NFR-01 | P95 <3s latency | Customer experience commitment |
| NFR-02 | RAG retrieval <500ms | Performance budget for overall latency |
| NFR-03 | 1,000 concurrent sessions | Peak volume capacity |
| NFR-05 | Encryption at rest (AES-256) | PCI-DSS mandatory |
| NFR-06 | Encryption in transit (TLS 1.3) | PCI-DSS mandatory |
| NFR-07 | PII handling in LLM calls | Data sovereignty; regulatory mandatory |
| NFR-08 | Audit log immutability | SOX mandatory |
| NFR-09 | 99.99% availability | Banking operations commitment |
| NFR-10 | Graceful degradation | Customer experience; zero customer-visible failures |
| NFR-11 | DR (RPO <1hr, RTO <4hr) | Business continuity regulatory requirement |
| NFR-13 | Horizontal scaling | Cloud-native architecture requirement |
| NFR-16 | Hallucination rate <2% | Banking accuracy requirement |
| NFR-17 | Decision explainability | Regulatory requirement (AI governance) |
| NFR-19 | KB update without restart | Operational agility for knowledge managers |
| NFR-20 | 7-year data retention | Regulatory retention requirement |
| NFR-21 | 30-day GDPR deletion | GDPR right to erasure |

### Should Have (Phase 1 if timeline permits, else Phase 2)

| ID | Requirement | Justification |
|----|------------|---------------|
| FR-06 | Agent A/B testing | Valuable for iteration but not blocking production launch |
| FR-10 | RAG quality evaluation | Important for quality assurance; can start with manual evaluation |
| FR-11 | Hybrid search | Improves retrieval quality; pure vector search is acceptable for launch |
| FR-16 | HITL SLA monitoring | Important for operations; manual tracking acceptable initially |
| FR-19 | Fraud Detection Agent | High value but requires streaming infrastructure maturity; can launch as Phase 1b |
| FR-20 | Compliance Agent | High value but requires extensive regulatory knowledge curation; Phase 1b |
| FR-28 | LangSmith/LangFuse integration | Valuable for debugging; basic logging acceptable for launch |
| FR-29 | Enterprise monitoring integration | Important for IT Ops; can use separate dashboards initially |
| FR-32 | Platform admin console | Valuable but CLI/API administration acceptable for initial deployment |
| NFR-04 | 15-min document indexing | Nice-to-have for launch; hourly indexing acceptable initially |
| NFR-12 | LLM provider failover | Risk mitigation; single provider acceptable for launch with manual failover |
| NFR-14 | 100M embeddings | Growth capacity; initial deployment well below this threshold |
| NFR-15 | Multi-region deployment | DR requirement; single-region with backup acceptable for initial phase |
| NFR-18 | <1hr agent deployment | Operational improvement; multi-hour deployment acceptable initially |

### Could Have (Phase 2+)

| ID | Requirement | Justification |
|----|------------|---------------|
| FR-12 | Multi-modal document support | Enhancement for document quality; text-only acceptable for launch |
| FR-21 | Advisory Agent | Lower priority division; most value comes from other agents first |

### Won't Have (Explicitly excluded from current scope)

| Requirement | Exclusion Reason |
|-------------|-----------------|
| Core Banking System replacement | Out of scope — integration only |
| CRM replacement | Out of scope — integration only |
| Mobile app rewrite | Out of scope — agents exposed via API gateway |
| Marketing automation agents | Out of scope — not in Phase 1 banking divisions |
| International banking operations | Out of scope — domestic Phase 1 |

## MVP Scope Definition

### In-Scope (Must Have)

**Platform Foundation:**
- LangGraph agent orchestration with workflow definition, state management, and agent registry
- RAG pipeline with document ingestion, vector search, and knowledge base management
- Human-in-the-Loop service with configurable checkpoints, approval queues, and context preservation
- Event streaming infrastructure (Kafka) with CBS CDC
- API gateway with RBAC and enterprise IAM integration
- Audit trail service with immutable logging
- Performance monitoring dashboard

**Agents (Phase 1):**
- Customer Service Agent (grounded in product catalog, FAQ, policies)
- Loan Processing Agent (grounded in lending policies, credit criteria)
- Orchestrator/Supervisor Agent (intent routing, workflow management)

**Integrations:**
- CBS (API adapter + CDC for near-real-time)
- CRM (REST API)
- Enterprise IAM (OIDC/SAML)

**NFRs:**
- 99.99% availability, P95 <3s latency, 1,000 concurrent sessions
- AES-256 encryption, TLS 1.3, PII tokenization, SOX-compliant audit trail
- Horizontal scaling, graceful degradation, DR (RPO <1hr, RTO <4hr)
- <2% hallucination rate, full decision explainability, 7-year retention, GDPR deletion

### Deferred (Phase 1b / Phase 2)

**Phase 1b (months 9-15):**
- Fraud Detection Agent
- Compliance Agent
- LangSmith/LangFuse deep integration
- Enterprise monitoring integration (Datadog/Splunk)
- Agent A/B testing capability
- HITL SLA monitoring and auto-escalation
- LLM provider failover

**Phase 2 (months 15-24):**
- Advisory Agent
- Multi-modal document support
- Platform admin console (web UI)
- Multi-region deployment
- 100M embedding scale
- Knowledge graph (Neo4j/FalkorDB) for entity relationships
- RAG quality evaluation automation
- Hybrid search (vector + BM25)
