---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments: ['solution-architecture.md', 'integration-design.md', 'nfr-spec.md', 'adr/*.md', 'tech-evaluation.md', 'poc-plan.md', 'constraint-landscape.md']
workflowType: 'technical-deepdive'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
target_audience: 'Technical Leadership and Implementation Team'
presentation_goal: 'Technical alignment and implementation readiness'
status: 'complete'
completedDate: '2026-02-08'
---

# Technical Deep-Dive: AI Agentic Platform for Banking

_Architecture walkthrough, integration patterns, NFR evidence, and technology rationale for the engineering team._

---

## 1. Technical Context

### Architecture Drivers

The architecture is shaped by 6 primary drivers — 3 from regulatory constraints and 3 from technical requirements:

| Driver | Source | Architecture Impact |
|--------|--------|-------------------|
| **HITL mandatory for consequential decisions** | GDPR Art. 22, CCO mandate (RC-06) | HITL Service as critical-path component; LangGraph checkpoint integration; approval queue with SLA tracking |
| **Immutable audit trail for all AI decisions** | SOX compliance, AML/BSA (RC-01, RC-04) | Dedicated Audit Trail Service; synchronous audit writes on decision critical path; append-only storage |
| **PII must never reach external LLM APIs** | Data sovereignty, PCI-DSS (TC-04) | PII Tokenization Service in LLM Gateway; deterministic token replacement; de-tokenization on response |
| **P95 < 3s end-to-end response latency** | Customer experience (NFR-01) | Performance budget with per-component allocation; model tiering; response caching |
| **99.99% availability** | Banking operations SLA (NFR-09) | Multi-AZ deployment; managed services; graceful degradation to human agents |
| **Horizontal scaling to 5,000 concurrent sessions (Y2)** | Growth projection (NFR-13) | Stateless services; HPA auto-scaling; managed service scaling; event-driven decoupling |

### Design Constraints

| Constraint | ID | Impact on Architecture |
|-----------|-----|----------------------|
| AWS sovereign region deployment | TC-04 | All services in sovereign AWS region; Bedrock for LLM (sovereign); Qdrant Cloud with sovereign option |
| CBS SOAP APIs with batch processing | TC-01 | Anti-corruption layer for CBS; CDC via Kafka Connect for near-real-time data |
| 12-month Phase 1 timeline | TLC-01 | Managed services over self-hosted; buy vs build favoring buy for non-differentiating components |
| 12-15 headcount constraint | OC-01 | Lean team → managed infrastructure; vendor augmentation months 1-4 |
| Existing monitoring (Datadog + Splunk) | TC-06 | Platform monitoring exports to existing enterprise stack; LangFuse for AI-specific observability |

### Design Philosophy

**Microservices + Event-Driven + Multi-Agent Orchestration**

```
Architecture Style:
├── Microservices (domain-aligned services with independent deployment)
├── Event-Driven (Kafka backbone for async communication, CDC, triggers)
└── Multi-Agent (LangGraph orchestration with supervisor pattern)

Design Principles:
1. Compliance by Design — Regulatory controls are architectural components
2. Knowledge-Grounded AI — Every response grounded in retrieved documents
3. Graceful Degradation — AI failure → seamless human handoff
4. Data Sovereignty — PII tokenized before external API calls
5. Observable by Default — Every decision traceable end-to-end
6. Separation of Concerns — Banking logic / platform logic / infrastructure
```

---

## 2. Architecture Walkthrough

### C4 Context View

```mermaid
C4Context
    title AI Agentic Platform - System Context

    Person(customer, "Bank Customer", "Web, mobile, branch")
    Person(staff, "Bank Staff", "Loan officers, CS reps, compliance analysts")
    Person(reviewer, "HITL Reviewer", "Approves consequential AI decisions")
    Person(admin, "Platform Admin", "Manages agents, KB, configuration")

    System(platform, "AI Agentic Platform", "Multi-agent orchestration with RAG, HITL, audit trail")

    System_Ext(cbs, "Core Banking System", "Accounts, transactions, customer master")
    System_Ext(crm, "CRM System", "Customer interactions, cases, profiles")
    System_Ext(los, "Loan Origination System", "Applications, decisions, documents")
    System_Ext(txmon, "Transaction Monitoring", "AML screening, fraud alerts")
    System_Ext(dms, "Document Management", "Policies, regulations, product docs")
    System_Ext(bedrock, "AWS Bedrock", "Claude LLM API (sovereign)")
    System_Ext(idp, "Identity Provider", "OIDC authentication, RBAC")
    System_Ext(monitoring, "Enterprise Monitoring", "Datadog + Splunk")

    Rel(customer, platform, "Requests via channels")
    Rel(staff, platform, "Uses for assisted decisions")
    Rel(reviewer, platform, "Reviews and approves AI decisions")
    Rel(admin, platform, "Configures agents and KB")
    Rel(platform, cbs, "Account/transaction data", "REST/SOAP + CDC")
    Rel(platform, crm, "Customer profiles", "REST")
    Rel(platform, los, "Loan applications", "REST")
    Rel(platform, txmon, "Transaction feeds", "Kafka + REST")
    Rel(platform, dms, "Document ingestion", "Batch + REST")
    Rel(platform, bedrock, "LLM inference", "REST (tokenized)")
    Rel(platform, idp, "Authentication", "OIDC")
    Rel(platform, monitoring, "Metrics + logs export", "API")
```

### C4 Container View — 14 Containers

| # | Container | Technology | Responsibility | Scaling |
|---|-----------|-----------|---------------|---------|
| 1 | **API Gateway** | Kong / AWS ALB | Auth, rate limiting, routing, TLS termination | HPA (CPU) |
| 2 | **Agent Orchestrator** | Python + LangGraph on K8s | Agent lifecycle, workflow execution, state management | HPA (concurrent sessions) |
| 3 | **RAG Service** | Python + FastAPI on K8s | Query processing, embedding, retrieval, relevance scoring | HPA (query rate) |
| 4 | **Vector Database** | Qdrant Cloud (managed) | Embedding storage, similarity search, metadata filtering | Managed auto-scaling |
| 5 | **KB Manager** | Python + FastAPI on K8s | Document ingestion, chunking, indexing, KB CRUD | HPA (ingestion rate) |
| 6 | **HITL Service** | Python + FastAPI on K8s | Approval queues, reviewer assignment, SLA tracking | HPA (queue depth) |
| 7 | **Audit Trail Service** | Python + FastAPI on K8s | Immutable event recording, compliance reporting, SOX queries | HPA (event rate) |
| 8 | **Agent Registry** | Python + FastAPI on K8s | Agent definitions, versioning, configuration, A/B routing | Single replica (low traffic) |
| 9 | **LLM Gateway** | Python + FastAPI on K8s | PII tokenization, model routing, cost tracking, response caching | HPA (LLM request rate) |
| 10 | **Event Bus** | Amazon MSK (Kafka) | Async messaging, CDC ingestion, event routing | Managed (partition scaling) |
| 11 | **Integration Layer** | Python + FastAPI on K8s | CBS adapter, CRM connector, LOS connector, anti-corruption layer | HPA (integration call rate) |
| 12 | **Monitoring Stack** | LangFuse + Grafana + Prometheus | AI trace visualization, dashboards, alerting | Static (monitoring infra) |
| 13 | **Conversation State** | Redis (ElastiCache) + PostgreSQL (RDS) | Session state (Redis), persistent state (PostgreSQL), checkpoints | Managed scaling |
| 14 | **Admin Console** | React SPA + API | Agent management, KB management, dashboard, configuration | Static (admin traffic) |

### C4 Component View — Key Containers

#### Agent Orchestrator (9 Components)

```
Agent Orchestrator
├── Supervisor Agent — Request classification, agent routing, multi-agent coordination
├── Agent Runtime — LangGraph execution engine, state machine management
├── State Manager — Graph state serialization, checkpoint persistence (Redis + PostgreSQL)
├── Workflow Engine — Graph definition loading, edge condition evaluation
├── Agent Communication Bus — Inter-agent messaging, context passing
├── Prompt Manager — System prompt versioning, A/B testing, prompt templates
├── Confidence Scorer — Decision confidence estimation, HITL routing threshold
├── Fallback Handler — Graceful degradation to human agent on failure
└── Metrics Emitter — Execution traces to LangFuse, metrics to Prometheus
```

#### LLM Gateway (6 Components)

```
LLM Gateway
├── PII Tokenizer — Regex + NER-based PII detection, deterministic token replacement
├── PII De-tokenizer — Response post-processing, token-to-original restoration
├── Model Router — Request-based routing (Haiku/Sonnet/Opus), failover logic
├── Cost Tracker — Per-agent, per-division token usage tracking, budget alerts
├── Response Cache — Semantic similarity caching for frequent queries
└── Rate Limiter — Per-model, per-agent rate limiting to prevent cost overrun
```

#### RAG Service (5 Components)

```
RAG Service
├── Query Processor — Query expansion, embedding generation (Cohere)
├── Retrieval Engine — Qdrant search (top-k + metadata filter), hybrid search
├── Relevance Scorer — Retrieved chunk scoring, threshold filtering, re-ranking
├── Context Assembler — Chunk ordering, context window management, citation tracking
└── Evaluation Engine — Retrieval accuracy measurement against golden test set
```

#### HITL Service (5 Components)

```
HITL Service
├── Queue Manager — Priority queues per decision type, reviewer assignment
├── Context Display API — Decision context serialization for reviewer UI
├── Checkpoint Integrator — LangGraph checkpoint read/write for workflow pause/resume
├── SLA Monitor — Approval time tracking, escalation triggers, auto-reassignment
└── Decision Recorder — Approval/rejection with reviewer rationale → Audit Trail
```

### Architecture Decision Records Summary

| ADR | Decision | Key Rationale | Alternatives Rejected |
|-----|----------|--------------|----------------------|
| **ADR-001** | LangGraph for agent orchestration | Native HITL checkpoints; stateful workflow management; Python ecosystem | CrewAI (no HITL), AutoGen (research-focused), Custom (time risk) |
| **ADR-002** | Qdrant Cloud for vector database | Best retrieval performance; GDPR deletion support; managed + self-hosted fallback | Pinecone (no self-hosted), Weaviate (lower benchmark), pgvector (limited features) |
| **ADR-003** | LangGraph native checkpoints + custom approval service for HITL | Cleanest state preservation; single orchestration paradigm; custom banking UX | Temporal (two orchestrators), SQS polling (too simple for SLA tracking) |
| **ADR-004** | Semantic/structure-aware chunking for RAG | Banking documents too structured for fixed-size; section-aware preserves regulatory clauses | Fixed-size (breaks clauses), Parent-child (Phase 2 complexity) |

---

## 3. Integration Architecture

### Integration Landscape

**8 integration points** using 5 integration patterns:

| Pattern | Usage | Examples |
|---------|-------|---------|
| REST API (sync) | Request-response with external systems | CBS account lookup, CRM read/write, HITL submit |
| CDC via Kafka Connect | Near-real-time data feeds from legacy systems | CBS transactions, CBS account updates |
| Event-Driven (Kafka) | Async triggers, cross-service messaging | Transaction → fraud agent; document upload → re-indexing |
| Batch Import | Bulk knowledge base ingestion | Regulatory documents, policy updates |
| Webhook | Real-time external notifications | CRM case updates, monitoring alerts |

### Integration Points

| ID | Source → Target | Pattern | Protocol | Criticality | Data Sensitivity |
|----|----------------|---------|----------|-------------|-----------------|
| INT-01 | Platform → CBS | CDC + REST/SOAP | Kafka Connect + REST | Mission-Critical | Highly Sensitive |
| INT-02 | Platform → CRM | REST API | REST (JSON) | High | Sensitive (PII) |
| INT-03 | Platform → LOS | REST API | REST (JSON) | High | Highly Sensitive |
| INT-04 | Platform → Tx Monitoring | Batch + Webhook | Kafka + REST | High | Highly Sensitive |
| INT-05 | Platform → DMS | Batch + REST | REST (JSON) | Medium | Internal |
| INT-06 | Platform → Bedrock | REST API | REST (HTTPS) | Mission-Critical | Tokenized only |
| INT-07 | Platform → IdP | OIDC | HTTPS | Mission-Critical | Auth tokens |
| INT-08 | Platform → Enterprise Monitoring | Push API | REST + StatsD | Medium | Operational |

### CBS Integration Pattern (Most Complex)

```
CBS Integration (Anti-Corruption Layer)
┌──────────────────┐
│ Agent Platform    │
│  (REST client)   │◄─── Clean Domain Model (JSON)
└────────┬─────────┘
         │
┌────────▼─────────┐
│ CBS Adapter       │◄─── Translates SOAP ↔ REST, maps legacy fields
│ (Anti-Corruption) │
└────────┬─────────┘
         │
    ┌────┴────┐
    │         │
┌───▼──┐ ┌───▼──────────┐
│ SOAP │ │ Kafka Connect │
│ API  │ │ (Debezium CDC)│
└──────┘ └──────────────┘
    │         │
┌───▼─────────▼──┐
│ Core Banking    │
│ System (CBS)    │
└────────────────┘

Pattern: Anti-corruption layer translates between CBS legacy model
(COBOL-era field names, SOAP XML) and platform domain model (JSON).
CDC via Debezium provides near-real-time transaction/account feeds.
Fallback: batch extract if CDC proves infeasible with CBS database.
```

### Event Schema Standard

All events follow the `{domain}.{entity}.{action}` naming convention with CloudEvents envelope:

```json
{
  "specversion": "1.0",
  "type": "platform.agent.decision.completed",
  "source": "/agents/loan-processing",
  "id": "uuid-v4",
  "time": "2026-02-08T10:30:00Z",
  "datacontenttype": "application/json",
  "data": {
    "agentId": "loan-processing-agent",
    "sessionId": "session-uuid",
    "decisionType": "loan-eligibility",
    "outcome": "approved",
    "confidence": 0.92,
    "hitlRequired": true,
    "sourceDocuments": ["lending-policy-v3.2", "credit-scoring-guide-v1.1"],
    "auditEventId": "audit-uuid"
  }
}
```

Key Kafka topics:
- `cbs.transactions.created` — CDC from CBS (transaction events)
- `cbs.accounts.updated` — CDC from CBS (account changes)
- `platform.agent.decision.completed` — Agent decision events
- `platform.audit-events` — Immutable audit event stream
- `platform.hitl.items.created` — HITL approval requests
- `platform.documents.indexed` — KB indexing completion events

### Sequence Diagram: Loan Processing with HITL

```mermaid
sequenceDiagram
    participant Staff as Loan Officer
    participant API as API Gateway
    participant Sup as Supervisor Agent
    participant Loan as Loan Agent
    participant RAG as RAG Service
    participant LLM as LLM Gateway
    participant CBS as CBS Adapter
    participant HITL as HITL Service
    participant Audit as Audit Trail
    participant Rev as HITL Reviewer

    Staff->>API: POST /v1/agents/loan/assess {applicationId}
    API->>Sup: Route to loan agent
    Sup->>Loan: Execute loan assessment workflow

    Loan->>CBS: GET /v1/cbs/accounts/{customerId}
    CBS-->>Loan: Account data (balances, history)

    Loan->>RAG: POST /v1/rag/query {query: "lending eligibility criteria"}
    RAG-->>Loan: Retrieved policy chunks + citations

    Loan->>LLM: POST /v1/llm/complete {context + tokenized data}
    Note over LLM: PII tokenized before Bedrock call
    LLM-->>Loan: Assessment recommendation + confidence

    Loan->>Audit: POST /v1/audit/events {decision, rationale, sources}
    Audit-->>Loan: auditEventId

    alt Confidence > threshold AND amount < HITL limit
        Loan-->>Staff: Auto-approved (with audit reference)
    else Requires HITL
        Loan->>HITL: POST /v1/hitl/items {decision context, recommendation}
        HITL-->>Staff: Queued for review (ETA based on SLA)

        Rev->>HITL: GET /v1/hitl/items/{id} (review context)
        Rev->>HITL: POST /v1/hitl/items/{id}/decision {approved, rationale}
        HITL->>Audit: POST /v1/audit/events {reviewer decision}
        HITL->>Loan: Resume workflow (checkpoint)
        Loan-->>Staff: Final decision (with audit trail)
    end
```

---

## 4. NFR Strategy & Evidence

### Performance Architecture

**Performance Budget (P50 / P95 targets):**

| Component | P50 Budget | P95 Budget | Mechanism |
|-----------|-----------|-----------|-----------|
| API Gateway (auth + routing) | 50ms | 100ms | Kong with JWT validation caching |
| Agent Orchestrator (routing) | 100ms | 200ms | In-memory agent registry; warm state |
| RAG Pipeline (embed + search + score) | 300ms | 500ms | Cohere embed <100ms; Qdrant HNSW <50ms; scoring <50ms |
| PII Tokenization | 50ms | 100ms | Local regex + NER; no network call |
| LLM Inference (Bedrock) | 1,200ms | 1,500ms | Sonnet default; streaming for long responses |
| Context Assembly + Response | 50ms | 100ms | Pre-compiled templates; citation formatting |
| **Total** | **1,750ms** | **2,500ms** | **Target: P50 <2.5s, P95 <3.0s** |

**Caching Strategy:**
- Response cache: Semantic similarity matching for repeated queries (Redis, 15-min TTL)
- Embedding cache: Frequently queried terms pre-embedded (Redis, 1-hour TTL)
- CBS data cache: Customer profile cached per session (Redis, session TTL)
- RAG result cache: Query+filter hash → cached retrieval results (Redis, 5-min TTL)

**Model Tiering (Cost + Latency Optimization):**

| Tier | Model | Use Case | Avg Latency | Cost per 1K tokens |
|------|-------|----------|-------------|-------------------|
| Simple | Claude Haiku | Intent classification, entity extraction | 200ms | $0.00025 |
| Standard | Claude Sonnet | Customer service, document summarization | 800ms | $0.003 |
| Complex | Claude Opus | Loan assessment, regulatory interpretation | 2,000ms | $0.015 |

### Security Architecture

**Defense-in-Depth Layers:**

```
Layer 1: Network
├── WAF + DDoS protection (AWS Shield)
├── VPC with private subnets for all services
├── Network policies (K8s NetworkPolicy) — namespace isolation
└── mTLS between all internal services

Layer 2: Authentication & Authorization
├── OIDC via enterprise IdP (external users)
├── mTLS + service mesh (internal services)
├── RBAC with 4 roles: Admin, Reviewer, Operator, Viewer
└── API key + JWT for programmatic access

Layer 3: Data Protection
├── AES-256 encryption at rest (RDS, S3, Qdrant, MSK)
├── TLS 1.3 in transit (all connections)
├── PII Tokenization — deterministic replacement before LLM calls
├── Column-level encryption for sensitive fields (SSN, account numbers)
└── Data classification: Public, Internal, Sensitive, Highly Sensitive

Layer 4: Application Security
├── Input sanitization (prompt injection defense)
├── Output validation (format + content guardrails)
├── System prompt hardening (instruction hierarchy)
├── LLM guardrails (model-level safety features)
└── Rate limiting per user, per agent, per API key

Layer 5: Audit & Monitoring
├── Immutable audit trail (append-only, hash-chained)
├── Real-time anomaly detection on agent behavior
├── Failed auth attempt monitoring + auto-lockout
└── PII leak detection in logs and responses
```

**Threat Model (Top 5):**

| Threat | Attack Vector | Mitigation | Residual Risk |
|--------|-------------|------------|---------------|
| Prompt injection | Malicious user input manipulates agent behavior | Input sanitization + system prompt hardening + output validation | Low |
| Data exfiltration via LLM | Crafted queries extract training data or other customer data | PII tokenization + output guardrails + session isolation | Low |
| Insider threat | Privileged user abuses access | RBAC + audit trail + separation of duties + access reviews | Medium |
| RAG poisoning | Malicious document injected into knowledge base | Document approval workflow + content validation + author tracking | Low |
| DDoS on agent endpoints | Volumetric attack overwhelms agent capacity | WAF + rate limiting + auto-scaling + circuit breakers | Low |

### Reliability Architecture

| Mechanism | Target | Implementation |
|-----------|--------|---------------|
| **Multi-AZ deployment** | 99.99% availability | EKS nodes across 3 AZs; RDS Multi-AZ; ElastiCache Multi-AZ; MSK multi-AZ |
| **Graceful degradation** | Zero customer-facing errors | Agent failure → automatic handoff to human agent with full context |
| **Circuit breakers** | Cascading failure prevention | Resilience4j on all external calls (CBS, CRM, LOS, Bedrock) |
| **LLM failover** | LLM provider resilience | Claude (Bedrock) primary → Azure OpenAI (GPT-4) failover |
| **Health checks** | Fast failure detection | Liveness + readiness probes on all K8s pods; 10s intervals |
| **DR strategy** | RPO <1hr, RTO <4hr | Cross-region RDS replica; S3 audit archive; Terraform for infra rebuild |

### Scalability Architecture

| Dimension | Current Target | Y2 Target | Scaling Mechanism |
|-----------|---------------|-----------|-------------------|
| Concurrent sessions | 1,000 | 5,000 | HPA on Agent Orchestrator (CPU + custom metric: active sessions) |
| RAG queries/sec | 100 | 500 | HPA on RAG Service; Qdrant managed scaling |
| LLM requests/sec | 50 | 200 | LLM Gateway HPA; model tiering; response caching |
| Kafka throughput | 10K events/sec | 50K events/sec | MSK partition scaling; consumer group scaling |
| Knowledge base size | 100K documents | 500K documents | Qdrant collection sharding; embedding pipeline HPA |
| Audit events/day | 500K | 2.5M | Audit Trail HPA; PostgreSQL partitioning by date |

---

## 5. Technology Stack Rationale

### Selection Summary with Decision Rationale

| Category | Selected | Score | Runner-Up | Why Selected Over Runner-Up |
|----------|----------|-------|-----------|---------------------------|
| Agent Orchestration | **LangGraph** | 8.55 | CrewAI (7.10) | Native HITL checkpoints; stateful graphs; banking-grade state management |
| LLM Provider | **Claude via Bedrock** | 7.85 | Azure OpenAI (7.45) | Sovereign Bedrock deployment; superior reasoning; Claude kept as failover |
| Vector DB | **Qdrant Cloud** | 8.40 | Pinecone (7.90) | Self-hosted fallback for sovereignty; GDPR point deletion; better filtering |
| Embeddings | **Cohere Embed v3** | 8.00 | OpenAI Ada-002 (7.50) | Multilingual banking domain performance; private deployment option |
| Event Streaming | **Amazon MSK** | 8.15 | Confluent (8.30) | AWS-native integration; simpler ops; banking-grade Kafka without vendor complexity |
| Observability | **LangFuse** (self-hosted) | 7.80 | LangSmith (8.00) | Full data control; no SaaS data concerns; LangGraph integration |
| Container Platform | **Amazon EKS** | 8.50 | Self-managed K8s (7.00) | Managed control plane; sovereign region; 12-month timeline demands managed |
| IaC | **Terraform** | 8.40 | Pulumi (7.80) | Mature AWS provider; team familiarity; multi-cloud capability |

### Technology Risk Assessment

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| LangGraph breaking changes | High | Low | Pin version; upgrade test suite; budget 1 sprint/quarter for upgrades |
| Bedrock model deprecation | Low | High | Multi-provider abstraction layer; Azure OpenAI failover tested monthly |
| Qdrant Cloud outage | Low | High | Self-hosted fallback ready; tested quarterly; data replicated |
| Cohere embedding model change | Low | Low | Automated re-indexing pipeline; zero-downtime index swap |
| MSK operational issues | Low | Medium | AWS-managed; multi-AZ; dead letter queues for failed events |

---

## 6. Open Questions & Implementation Considerations

### Open Technical Questions

| # | Question | Impact | When to Resolve |
|---|---------|--------|----------------|
| 1 | CBS database type for Debezium CDC — Oracle? DB2? | Determines CDC connector configuration | Month 1 (CBS team engagement) |
| 2 | Optimal Qdrant HNSW parameters for banking embedding distribution | Affects retrieval accuracy and latency | PoC (Month 2-4) |
| 3 | Claude context window usage patterns for multi-step loan assessment | Affects prompt engineering and cost | PoC (Month 2-4) |
| 4 | PII tokenization precision for banking-specific entities (IBAN, SWIFT) | Affects PII protection completeness | Sprint 3 (LLM Gateway build) |
| 5 | LangGraph checkpoint storage size at scale (10K concurrent sessions) | Affects Redis/PostgreSQL capacity planning | Sprint 4 (Agent Framework) |

### Implementation Priorities (Sprint 1-3)

| Sprint | Focus | Critical Deliverables |
|--------|-------|-----------------------|
| **Sprint 1** | Platform Foundation | EKS cluster; LangGraph "hello world" agent; PostgreSQL + Redis; CI/CD pipeline |
| **Sprint 2** | RAG Pipeline Core | Document ingestion; Cohere embedding integration; Qdrant collection; basic retrieval API |
| **Sprint 3** | LLM Gateway | Bedrock integration; PII tokenization service; model routing; cost tracking |

### Key Implementation Patterns

1. **Agent as LangGraph StateGraph** — Every agent defined as `StateGraph` with typed state, node functions, edge conditions. Nodes are pure functions; state transitions are declarative.

2. **RAG Retrieval Pipeline** — Query → Embedding (Cohere) → Qdrant Search (top-k + metadata filter) → Relevance Scoring → Context Assembly → LLM Prompt. Never skip relevance scoring.

3. **HITL Checkpoint** — Use `interrupt_before`/`interrupt_after` on consequential decision nodes. Full graph state serialized to PostgreSQL. Approval service deserializes and presents context to reviewer.

4. **Audit-First** — Every decision node emits audit event BEFORE returning. Audit write is synchronous on critical path. Never fire-and-forget.

5. **PII Tokenization** — ALL data to Bedrock passes through tokenizer. Deterministic tokens (`[CUST_NAME_1]`) enable response de-tokenization. Non-negotiable security control.

6. **Graceful Degradation** — Every agent defines fallback behavior. On any failure, workflow routes to human agent with full context. Customer never sees an error.

### Estimated Presentation Duration

- Architecture overview (sections 1-2): 30 minutes
- Integration deep-dive (section 3): 20 minutes
- NFR evidence (section 4): 20 minutes
- Technology rationale + Q&A (sections 5-6): 20 minutes
- **Total: ~90 minutes**

---

_Source artifacts: Solution Architecture (14 containers, 42 components, C4 views), Integration Design (8 points, 6 API contracts, 4 event schemas, 3 sequence diagrams), NFR Specification (43 NFRs), 4 ADRs, Technology Evaluation (8 categories, 24 candidates), PoC Plan (5 hypotheses, 6-week validation)._
