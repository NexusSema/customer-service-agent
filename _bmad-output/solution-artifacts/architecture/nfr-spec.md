---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8]
inputDocuments: ['requirements-spec.md', 'constraint-landscape.md', 'solution-architecture.md', 'integration-design.md']
workflowType: 'nfr-specification'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
performance_requirements: 8
security_requirements: 10
reliability_requirements: 7
scalability_requirements: 6
additional_quality_requirements: 12
total_nfr: 43
status: 'complete'
completedDate: '2026-02-08'
---

# NFR Specification

_AI Agentic Platform for Banking — Detailed non-functional requirements with measurable targets, measurement methods, and architectural implications._

## NFR Overview

| Quality Attribute | Priority | Rationale |
|-------------------|----------|-----------|
| Security & Compliance | P1 — Critical | Banking regulations (PCI-DSS, SOX, AML/BSA, GDPR) are non-negotiable; CCO has veto authority |
| Reliability | P1 — Critical | Banking operations require 99.99% uptime; customer trust depends on service availability |
| Performance | P1 — Critical | Customer-facing agents must respond within 3 seconds P95; competitive benchmark |
| Explainability | P1 — Critical | Every agent decision must be auditable and explainable; regulatory requirement |
| Scalability | P2 — High | Platform must handle peak banking volumes and grow with adoption |
| Maintainability | P2 — High | Independent agent deployment, knowledge base updates without downtime |
| Operability | P2 — High | IT Ops must manage platform without deep AI expertise |
| Usability | P3 — Medium | Agent responses must be accurate, grounded, and naturally readable |
| Testability | P3 — Medium | RAG accuracy, agent behavior, and compliance must be continuously verifiable |

---

## Performance Requirements

| ID | Requirement | Metric | Target | Measurement Method | Priority |
|----|------------|--------|--------|-------------------|----------|
| PERF-01 | Customer-facing agent end-to-end latency | P95 response time | <3 seconds | OpenTelemetry end-to-end trace (request received → response sent) | Must Have |
| PERF-02 | RAG retrieval latency | P95 vector search + retrieval | <500ms | OpenTelemetry span on RAG Service retrieval operation | Must Have |
| PERF-03 | LLM inference latency | P95 first-token latency | <1.5 seconds | LLM Gateway response timing (request → first token) | Must Have |
| PERF-04 | Agent throughput | Concurrent agent sessions | 1,000 concurrent sessions | Load testing (k6/Locust) against production-equivalent environment | Must Have |
| PERF-05 | HITL queue response rendering | Time to render full approval context | <2 seconds | Browser performance metrics (page load to interactive) | Should Have |
| PERF-06 | Document ingestion throughput | Documents processed per hour | >100 documents/hour (avg 20-page PDF) | KB Manager ingestion pipeline metrics | Should Have |
| PERF-07 | CDC event processing latency | CBS change to platform availability | <30 seconds (P95) | End-to-end CDC trace (CBS commit → platform cache updated) | Must Have |
| PERF-08 | API Gateway throughput | Requests per second | >5,000 RPS sustained | Load testing at API Gateway level | Must Have |

### Performance Budget

| Pipeline Stage | Budget | Component | Optimization Strategy |
|---------------|--------|-----------|----------------------|
| API Gateway + Routing | 100ms | Kong / AWS APIGW | Connection pooling, keep-alive, CDN for static |
| Agent Orchestration (LangGraph) | 200ms | Agent Orchestrator | Efficient state serialization, minimize graph traversal |
| RAG Retrieval | 500ms | RAG Service + Qdrant | Pre-computed embeddings, optimized index, batch retrieval |
| PII Tokenization | 100ms | LLM Gateway | Local tokenization service, regex + NER, no external call |
| LLM Inference | 1,500ms | Bedrock (Claude) | Prompt optimization, response streaming, model tiering |
| Response Assembly | 100ms | Agent Orchestrator | Citation extraction, formatting, de-tokenization |
| Audit Logging | async | Audit Trail Service | Asynchronous logging, non-blocking |
| **Total Budget** | **2,500ms** (P50) / **3,000ms** (P95) | | 500ms headroom for P95 variance |

---

## Security Requirements

| ID | Requirement | Category | Target | Compliance Reference | Priority |
|----|------------|----------|--------|---------------------|----------|
| SEC-01 | Encryption at rest for all data stores | Data Protection | AES-256 for PostgreSQL, Redis, Qdrant, Kafka, S3 | PCI-DSS Req 3; GDPR Art. 32 | Must Have |
| SEC-02 | Encryption in transit for all communication | Data Protection | TLS 1.3 for all external; mTLS for all internal service-to-service | PCI-DSS Req 4; GDPR Art. 32 | Must Have |
| SEC-03 | PII tokenization before LLM API calls | Data Sovereignty | Zero customer PII (names, account numbers, SSN, DOB) in LLM prompts sent externally | GDPR Art. 5; Data Sovereignty TC-04 | Must Have |
| SEC-04 | Role-based access control | Access Control | RBAC enforced at API and data layer; minimum 6 role levels; integration with enterprise IAM | PCI-DSS Req 7; SOX | Must Have |
| SEC-05 | Audit log immutability | Audit | Append-only audit store with cryptographic hash chain; tamper detection | SOX Sec. 802; AML/BSA | Must Have |
| SEC-06 | Vulnerability management | Infrastructure | Critical vulnerabilities patched within 24 hours; high within 7 days; regular penetration testing | PCI-DSS Req 6; Banking standards | Must Have |
| SEC-07 | Secret management | Credentials | All secrets (API keys, DB passwords) in Secrets Manager; zero secrets in code or config files | PCI-DSS Req 2; Best practice | Must Have |
| SEC-08 | Network segmentation | Network | Platform components in private subnets; API Gateway only public-facing; CBS adapter in secure zone | PCI-DSS Req 1; Zero-trust | Must Have |
| SEC-09 | Data retention and deletion | Data Lifecycle | Audit data: 7-year retention; customer data: GDPR deletion within 30 days including vector embeddings | GDPR Art. 17; SOX; AML/BSA | Must Have |
| SEC-10 | Third-party vendor security assessment | Vendor Risk | All AI/cloud vendors assessed against bank's third-party risk management framework annually | RC-07; Banking regulator guidance | Must Have |

### Threat Model Summary

| Threat | Attack Vector | Impact | Mitigation |
|--------|-------------|--------|------------|
| Prompt injection | Malicious user input designed to manipulate agent behavior | Agent produces unauthorized output; data exfiltration via LLM | Input sanitization; system prompt hardening; output validation; LLM guardrails |
| Data exfiltration via LLM | Customer data leaked through LLM API calls to external provider | PII exposure; regulatory breach | PII tokenization (SEC-03); sovereign LLM deployment; no raw customer data in prompts |
| Insider threat | Privileged user abuses access to agent configuration or knowledge bases | Agent behavior manipulation; unauthorized data access | RBAC (SEC-04); audit logging (SEC-05); separation of duties; code review for agent changes |
| RAG poisoning | Malicious document uploaded to knowledge base to influence agent decisions | Agent produces incorrect decisions based on poisoned knowledge | Knowledge base access control; document validation pipeline; human review for sensitive KBs |
| DDoS on agent API | High-volume attack exhausting agent resources | Service unavailability; LLM cost escalation | Rate limiting (API Gateway); WAF; auto-scaling with cost caps; DDoS protection (AWS Shield) |

---

## Reliability Requirements

| ID | Requirement | Metric | Target | Recovery Strategy | Priority |
|----|------------|--------|--------|------------------|----------|
| REL-01 | Platform availability (critical path) | Uptime percentage | 99.99% (52 min/year max downtime) | Multi-AZ deployment; auto-failover; no single point of failure | Must Have |
| REL-02 | Graceful degradation on agent failure | Fallback behavior | 100% of agent failures fall back to human routing with context | Circuit breaker on agent services; context preservation on failure; human queue integration | Must Have |
| REL-03 | LLM provider failover | Failover time | <30 seconds from primary failure detection to failover completion | Health check polling (5s interval); circuit breaker; automatic routing to secondary provider | Should Have |
| REL-04 | Disaster recovery | RPO / RTO | RPO <1 hour; RTO <4 hours | Cross-region PostgreSQL replica; S3 cross-region for audit; Qdrant backup restore; DR runbooks | Must Have |
| REL-05 | Data durability | Data loss tolerance | Zero data loss for audit trail and HITL decisions | Synchronous replication for PostgreSQL; Kafka message durability (acks=all); immutable audit store | Must Have |
| REL-06 | Conversation state recovery | State recovery after pod restart | 100% conversation state recoverable within 5 seconds of pod restart | Redis persistence (AOF) + PostgreSQL checkpoint; LangGraph state serialization | Must Have |
| REL-07 | Knowledge base availability | KB access during re-indexing | Zero search degradation during document ingestion or re-indexing | Background re-indexing with index swap; old index serves queries until new index is ready | Should Have |

---

## Scalability Requirements

| ID | Requirement | Dimension | Current Load | Target Load | Strategy | Priority |
|----|------------|-----------|-------------|------------|----------|----------|
| SCA-01 | Agent service horizontal scaling | Compute | 100 concurrent sessions (launch) | 5,000 concurrent sessions (year 2) | K8s HPA based on queue depth and CPU; pod auto-scaling 30s response time | Must Have |
| SCA-02 | Vector database scaling | Storage + Query | 5M embeddings (launch) | 100M embeddings (year 3) | Qdrant Cloud managed scaling; sharding by knowledge base; horizontal node addition | Should Have |
| SCA-03 | Event streaming scaling | Throughput | 1,000 events/sec (launch) | 10,000 events/sec (year 2) | MSK partition scaling; consumer group parallelism; topic-level throughput tuning | Should Have |
| SCA-04 | Audit trail storage scaling | Storage | 10GB/month (launch) | 100GB/month (year 2) | Time-partitioned storage; automated archival to S3 Glacier after 1 year; compressed storage | Must Have |
| SCA-05 | LLM token budget scaling | Cost | $50K/month (launch) | $150K/month (year 2) | Model tiering (Haiku/Sonnet/Opus); caching frequent queries; prompt optimization; budget alerts | Must Have |
| SCA-06 | Multi-region deployment | Geographic | Single region (launch) | 2 regions (year 2) | Region-aware routing; data replication strategy per data classification; sovereign deployment | Should Have |

### Growth Projections

| Metric | Year 1 | Year 2 | Year 3 |
|--------|--------|--------|--------|
| Concurrent agent sessions | 100-500 | 500-2,000 | 2,000-5,000 |
| Monthly agent interactions | 100K | 500K | 2M |
| Knowledge base documents | 5K | 20K | 50K |
| Vector embeddings | 5M | 30M | 100M |
| Monthly LLM tokens | 50M | 200M | 500M |
| Monthly audit records | 100K | 500K | 2M |

---

## Additional Quality Attributes

### Maintainability

| ID | Requirement | Target | Approach |
|----|------------|--------|----------|
| MNT-01 | Agent deployment time | New agent version deployed in <1 hour with zero downtime | Blue-green deployment with canary routing; automated rollback on health check failure |
| MNT-02 | Knowledge base update without restart | Document add/remove/update without agent restart | Hot-reload of knowledge base metadata; background re-indexing; index swap pattern |
| MNT-03 | Agent configuration change | Configuration changes applied within 5 minutes without restart | Runtime configuration reload from Agent Registry; config change events via Kafka |
| MNT-04 | Code maintainability | Codebase readable and modifiable by team within 2 weeks of onboarding | Consistent code style (Python black/ruff); comprehensive test suite; architecture documentation; modular service boundaries |

### Usability

| ID | Requirement | Target | Measurement |
|----|------------|--------|-------------|
| USA-01 | Agent response accuracy | >90% factually correct responses on domain queries | Golden test set evaluation (weekly automated); human review sampling (monthly) |
| USA-02 | Hallucination rate | <2% hallucination rate on factual queries | Automated hallucination detection pipeline; response-vs-source comparison; manual audit sampling |
| USA-03 | Source citation accuracy | >95% of citations correctly reference relevant source material | Citation verification pipeline; manual spot-check of 50 decisions/week |
| USA-04 | Response readability | Natural, professional language appropriate for banking context | CSAT surveys (>4.0/5); qualitative review by domain experts during UAT |

### Operability

| ID | Requirement | Target | Tooling |
|----|------------|--------|---------|
| OPS-01 | Incident detection time | <5 minutes from anomaly to alert | Automated health checks (30s interval); anomaly detection on key metrics; PagerDuty alerting |
| OPS-02 | L1 support without AI expertise | L1 team can triage 80% of incidents using runbooks | Plain-language runbooks; agent health dashboard; automated diagnostics; clear escalation criteria |
| OPS-03 | Agent debugging capability | Root cause identification for agent failures within 30 minutes | LangFuse trace inspection; step-by-step replay; input/output comparison; RAG retrieval analysis |
| OPS-04 | Cost visibility | Real-time LLM cost tracking per agent, per division | LLM Gateway cost tracking; Grafana cost dashboards; budget alerts at 80%/90%/100% thresholds |

### Testability

| ID | Requirement | Target | Approach |
|----|------------|--------|----------|
| TST-01 | RAG retrieval accuracy regression | Automated weekly regression testing against golden dataset | CI pipeline runs 100-query golden test set; alerts on >2% accuracy drop |
| TST-02 | Agent behavior regression | Automated testing of agent workflows against expected behavior | End-to-end agent test suite with synthetic inputs and expected outputs; run on every agent deployment |
| TST-03 | Compliance rule verification | All compliance rules testable and verified before deployment | Compliance test suite with known AML/KYC scenarios; regulatory rule coverage matrix |
| TST-04 | Performance regression | Automated latency regression testing | Performance test suite (k6) runs nightly; alerts on P95 >10% degradation from baseline |
