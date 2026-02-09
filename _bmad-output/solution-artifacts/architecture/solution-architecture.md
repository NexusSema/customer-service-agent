---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7]
inputDocuments: ['requirements-spec.md', 'constraint-landscape.md', 'tech-evaluation.md', 'solution-options.md', 'tradeoff-analysis.md']
workflowType: 'solution-architecture'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
architecture_style: 'Microservices + Event-Driven + Multi-Agent'
containers: 14
components: 42
deployment_environments: 3
status: 'complete'
completedDate: '2026-02-08'
---

# Solution Architecture

_AI Agentic Platform for Banking — C4-model architecture from context through deployment with cross-cutting concerns._

## Architecture Overview

### Architecture Style
**Microservices + Event-Driven + Multi-Agent Orchestration**

The platform combines three architectural paradigms:
1. **Microservices** — Independent, deployable services for each platform capability (RAG, HITL, Audit, Monitoring)
2. **Event-Driven** — Kafka-based event streaming for real-time data feeds, agent triggers, and system integration
3. **Multi-Agent Orchestration** — LangGraph-based stateful agent graphs with supervisor routing, conditional execution, and human-in-the-loop checkpoints

### Key Design Principles

1. **Compliance by Design** — Audit trail, explainability, and HITL are architectural first-class citizens, not afterthoughts
2. **Knowledge-Grounded AI** — Every agent decision is grounded in RAG-retrieved institutional knowledge with source citations
3. **Graceful Degradation** — Agent failures always fall back to human routing; the platform never returns errors to customers
4. **Data Sovereignty** — Customer PII never leaves sovereign region; LLM calls use region-deployed models via Bedrock
5. **Observable by Default** — Every agent step is traced, measured, and auditable from day 1
6. **Separation of Concerns** — Agent logic, knowledge management, orchestration, and infrastructure are independently deployable and scalable

### Primary Quality Attributes (Priority Order)

1. **Security & Compliance** — PCI-DSS, SOX, AML/BSA, GDPR
2. **Reliability** — 99.99% availability, graceful degradation
3. **Performance** — P95 <3s end-to-end latency
4. **Explainability** — Full decision audit trail with reasoning chain
5. **Scalability** — Horizontal scaling for all agent services
6. **Maintainability** — Independent agent deployment, knowledge base updates without restart

---

## C4 Level 1 — System Context

### External Actors

| Actor | Description | Interaction |
|-------|------------|-------------|
| Banking Customers | Retail and commercial banking clients | Interact with agents via web/mobile channels through API Gateway |
| Bank Staff (CSRs, Loan Officers, etc.) | Internal users who interact with and supervise agents | Use agent dashboard, HITL approval queues, monitoring views |
| Knowledge Managers | Staff who curate and manage knowledge bases | Upload/manage policy documents, regulatory texts, product catalogs |
| Platform Administrators | Technical staff managing platform configuration | Configure agents, manage deployments, monitor platform health |
| Banking Regulators | External regulatory authorities | Receive compliance reports; audit agent decision records |
| External Auditors | Annual audit partners | Access audit trail; review decision records and compliance evidence |

### External Systems

| System | Description | Integration Pattern |
|--------|------------|-------------------|
| Core Banking System (CBS) | Account management, transactions, customer data | CDC via Kafka + REST API adapter |
| CRM System | Customer profiles, interaction history | REST API (read/write) |
| Loan Origination System | Loan applications, eligibility, decisions | REST API |
| Transaction Monitoring System | AML/KYC alerts, SAR management | Batch feed + alert API |
| Document Management System | Policy documents, regulatory texts, procedures | REST API + file connector for document ingestion |
| Enterprise IAM (AD + OIDC) | User authentication and authorization | OIDC/SAML for SSO; LDAP for role resolution |
| Enterprise Monitoring (Datadog/Splunk) | Infrastructure and application monitoring | OpenTelemetry export; log forwarding |
| LLM Provider (AWS Bedrock — Claude) | Large language model inference | REST API via Bedrock SDK |
| LLM Provider Failover (Azure OpenAI) | Failover LLM inference | REST API via Azure SDK |

### Context Diagram

```mermaid
graph TB
    subgraph "External Actors"
        CUST[Banking Customers]
        STAFF[Bank Staff]
        KM[Knowledge Managers]
        ADMIN[Platform Admins]
        REG[Regulators]
        AUD[Auditors]
    end

    subgraph "AI Agentic Platform"
        PLATFORM[AI Agentic Platform for Banking]
    end

    subgraph "External Systems"
        CBS[Core Banking System]
        CRM[CRM System]
        LOS[Loan Origination]
        TM[Transaction Monitoring]
        DMS[Document Management]
        IAM[Enterprise IAM]
        MON[Enterprise Monitoring]
        LLM_P[AWS Bedrock - Claude]
        LLM_F[Azure OpenAI - Failover]
    end

    CUST -->|"Inquiries, Applications, Transactions"| PLATFORM
    STAFF -->|"Agent supervision, HITL approvals"| PLATFORM
    KM -->|"Document upload, KB management"| PLATFORM
    ADMIN -->|"Configuration, Deployment"| PLATFORM
    PLATFORM -->|"Compliance reports"| REG
    PLATFORM -->|"Audit evidence"| AUD

    PLATFORM <-->|"CDC + API"| CBS
    PLATFORM <-->|"REST API"| CRM
    PLATFORM <-->|"REST API"| LOS
    PLATFORM <-->|"Batch + API"| TM
    PLATFORM -->|"Document ingestion"| DMS
    PLATFORM -->|"SSO/RBAC"| IAM
    PLATFORM -->|"Metrics/Logs"| MON
    PLATFORM -->|"LLM inference"| LLM_P
    PLATFORM -->|"LLM failover"| LLM_F
```

---

## C4 Level 2 — Container View

### Containers

| Container | Technology | Responsibility | Scaling Strategy |
|-----------|-----------|---------------|-----------------|
| **API Gateway** | Kong / AWS API Gateway | Authentication, rate limiting, routing, SSL termination | Horizontal (managed) |
| **Agent Orchestrator** | LangGraph on Python/K8s | Multi-agent workflow execution, state management, supervisor routing | Horizontal (pod auto-scaling by queue depth) |
| **RAG Service** | Python + LangChain on K8s | Document retrieval, embedding generation, query processing | Horizontal (pod auto-scaling by request rate) |
| **Vector Database** | Qdrant Cloud (managed) | Embedding storage, similarity search | Managed scaling (Qdrant Cloud) |
| **Knowledge Base Manager** | Python/FastAPI on K8s | Knowledge base CRUD, document ingestion pipeline, access control | Horizontal (moderate) |
| **HITL Service** | Python/FastAPI on K8s | Approval queues, checkpoint management, SLA tracking, escalation | Horizontal (pod auto-scaling by queue depth) |
| **Audit Trail Service** | Python/FastAPI on K8s + Immutable Store | Decision logging, compliance reporting, evidence generation | Horizontal (append-only workload) |
| **Agent Registry** | Python/FastAPI on K8s + PostgreSQL | Agent metadata, versioning, configuration, lifecycle management | Vertical (low throughput, high availability) |
| **LLM Gateway** | Python on K8s | LLM provider abstraction, PII tokenization, model routing, failover, cost tracking | Horizontal (pod auto-scaling by request rate) |
| **Event Bus** | Amazon MSK (Managed Kafka) | Event streaming, CDC ingestion, agent triggers, cross-service messaging | Managed scaling (MSK) |
| **Integration Layer** | Python/FastAPI on K8s | CBS adapter, CRM connector, LOS connector, TM connector | Horizontal (per-integration scaling) |
| **Monitoring Dashboard** | Grafana + LangFuse (self-hosted) | Agent performance visualization, latency tracking, cost dashboards, alert management | Vertical (read-heavy) |
| **Conversation State Store** | Redis Cluster (managed) | Active conversation state, session data, agent working memory | Managed scaling (ElastiCache) |
| **Admin Console** | React SPA + FastAPI backend | Platform configuration, agent deployment, user management (Phase 1b) | Vertical (low traffic) |

### Container Diagram

```mermaid
graph TB
    subgraph "DMZ"
        GW[API Gateway<br>Kong/AWS APIGW]
    end

    subgraph "Agent Layer"
        AO[Agent Orchestrator<br>LangGraph]
        LG[LLM Gateway<br>PII Tokenization + Routing]
        RS[RAG Service<br>LangChain + Retrieval]
    end

    subgraph "Platform Services"
        HITL[HITL Service<br>Approval Queues]
        AT[Audit Trail Service<br>Immutable Logging]
        AR[Agent Registry<br>Versioning + Config]
        KBM[KB Manager<br>Document Ingestion]
        MON[Monitoring Dashboard<br>Grafana + LangFuse]
        ADMIN[Admin Console<br>React + FastAPI]
    end

    subgraph "Data Layer"
        VDB[(Qdrant Cloud<br>Vector DB)]
        CSS[(Redis Cluster<br>Conversation State)]
        PG[(PostgreSQL<br>Agent Registry + Audit)]
        EB[Amazon MSK<br>Event Bus / Kafka]
    end

    subgraph "Integration Layer"
        IL[Integration Service<br>CBS/CRM/LOS Adapters]
    end

    subgraph "External"
        CBS[CBS]
        CRM[CRM]
        LLM[AWS Bedrock<br>Claude]
        LLM2[Azure OpenAI<br>Failover]
    end

    GW --> AO
    AO --> LG
    AO --> RS
    AO --> HITL
    AO --> AT
    AO --> AR
    AO --> CSS
    AO --> IL
    RS --> VDB
    RS --> KBM
    LG --> LLM
    LG --> LLM2
    KBM --> VDB
    IL --> CBS
    IL --> CRM
    IL <--> EB
    AT --> PG
    AR --> PG
    HITL --> CSS
    MON --> AO
    MON --> AT
```

---

## C4 Level 3 — Component Views

### Agent Orchestrator Components

| Component | Responsibility |
|-----------|---------------|
| Supervisor Agent | Intent classification, request routing to specialist agents, conversation management |
| Customer Service Agent | Customer inquiry handling, FAQ, product information, complaint routing |
| Loan Processing Agent | Eligibility assessment, document collection, compliance checking, underwriting routing |
| Fraud Detection Agent (Phase 1b) | Transaction pattern analysis, anomaly detection, explainable escalation |
| Compliance Agent (Phase 1b) | AML/KYC monitoring, regulatory report generation, policy adherence verification |
| Advisory Agent (Phase 2) | Financial planning insights, portfolio recommendations, product suitability |
| Workflow Engine | LangGraph graph execution, state transitions, conditional routing, parallel execution |
| State Manager | Conversation state persistence, checkpoint creation, state recovery after failure |
| Agent Configuration Service | Runtime agent configuration loading, feature flags, routing rules |

### RAG Service Components

| Component | Responsibility |
|-----------|---------------|
| Query Processor | Query understanding, rewriting, expansion for improved retrieval |
| Embedding Service | Text-to-embedding conversion using Cohere Embed v3; batched processing |
| Retrieval Engine | Vector similarity search against Qdrant; metadata filtering; top-k selection |
| Context Assembler | Assemble retrieved chunks into coherent context for LLM prompt; deduplication; ordering |
| Relevance Scorer | Score and rank retrieved results; filter below confidence threshold |

### LLM Gateway Components

| Component | Responsibility |
|-----------|---------------|
| PII Tokenizer | Detect and tokenize/redact PII before LLM calls; de-tokenize in responses |
| Prompt Manager | Prompt template management, variable injection, system prompt configuration |
| Model Router | Route to appropriate model (Sonnet for simple, Opus for complex) based on request classification |
| Provider Failover | Monitor primary LLM health; automatic failover to secondary; circuit breaker |
| Cost Tracker | Token counting per request; cost allocation by division/agent; budget alerting |
| Response Parser | Structured output parsing; citation extraction; confidence score extraction |

### HITL Service Components

| Component | Responsibility |
|-----------|---------------|
| Checkpoint Controller | Register HITL checkpoints in agent workflows; trigger pause on checkpoint |
| Approval Queue Manager | Create and manage approval queues per decision type; assign reviewers by role |
| Context Display Engine | Render full decision context for reviewer (inputs, RAG results, reasoning, confidence) |
| SLA Tracker | Monitor approval SLA per queue; amber/red warnings; auto-escalation |
| Decision Recorder | Record approval/rejection/modification with reviewer comments; feed to Audit Trail |

### Audit Trail Service Components

| Component | Responsibility |
|-----------|---------------|
| Event Collector | Collect decision events from all agents via structured event schema |
| Immutable Writer | Write-once, append-only storage with cryptographic integrity (hash chain) |
| Query Engine | Query audit records by agent, time range, decision type, customer, reviewer |
| Report Generator | Generate compliance reports (SOX evidence, AML activity reports, HITL summary) |
| Evidence Packager | Package audit evidence for external auditor consumption in standard format |

---

## Deployment Architecture

### Environments

| Environment | Purpose | Infrastructure | Data |
|-------------|---------|---------------|------|
| Development | Engineer workstations + shared dev cluster | Single-node K8s (minikube/kind) + local services | Synthetic data only |
| Staging | Pre-production validation, performance testing, UAT | Multi-node EKS cluster mirroring production topology | Anonymized production data |
| Production | Live banking operations | Multi-AZ EKS cluster; managed services (MSK, Qdrant, Redis, RDS) | Real customer data; full compliance controls |

### Production Deployment Topology

```mermaid
graph TB
    subgraph "AWS Region (Sovereign)"
        subgraph "AZ-1"
            EKS1[EKS Node Group 1<br>Agent Orchestrator pods<br>RAG Service pods<br>LLM Gateway pods]
            RDS1[(RDS PostgreSQL<br>Primary)]
            REDIS1[(ElastiCache Redis<br>Primary)]
        end

        subgraph "AZ-2"
            EKS2[EKS Node Group 2<br>Agent Orchestrator pods<br>RAG Service pods<br>HITL Service pods]
            RDS2[(RDS PostgreSQL<br>Standby)]
            REDIS2[(ElastiCache Redis<br>Replica)]
        end

        subgraph "AZ-3"
            EKS3[EKS Node Group 3<br>Audit Trail pods<br>KB Manager pods<br>Integration pods]
        end

        subgraph "Managed Services"
            MSK[Amazon MSK<br>3-broker Kafka cluster]
            QDRANT[Qdrant Cloud<br>Managed Vector DB]
            BEDROCK[AWS Bedrock<br>Claude Sonnet/Opus]
            ALB[Application Load Balancer]
            WAF[AWS WAF]
            SM[Secrets Manager]
        end
    end

    subgraph "DR Region"
        DR_RDS[(RDS Cross-Region Replica)]
        DR_S3[(S3 Cross-Region<br>Audit Archive)]
    end

    WAF --> ALB --> EKS1
    ALB --> EKS2
    ALB --> EKS3
    EKS1 --> MSK
    EKS2 --> MSK
    EKS3 --> MSK
    EKS1 --> QDRANT
    EKS2 --> QDRANT
    EKS1 --> BEDROCK
    EKS2 --> BEDROCK
    RDS1 --> DR_RDS
```

### Deployment Strategy

- **Agent Updates:** Blue-green deployment with canary routing (5% → 25% → 100%)
- **Platform Updates:** Rolling updates with pod disruption budgets (max 1 unavailable per service)
- **Knowledge Base Updates:** Hot-reload — no restart required; background re-indexing
- **Infrastructure Changes:** Terraform-managed; plan + apply workflow with manual approval
- **Rollback:** Automated rollback on health check failure; <5 minute rollback time

---

## Cross-Cutting Concerns

### Authentication & Authorization

- **External Users:** OIDC via enterprise IAM; JWT tokens with division and role claims
- **Service-to-Service:** mTLS via service mesh (Istio/Linkerd) + internal JWT for agent context
- **RBAC Roles:** Platform Admin, Division Admin, Agent Developer, Knowledge Manager, HITL Reviewer, Viewer
- **Knowledge Base Access:** Division-scoped; agents can only retrieve from authorized knowledge bases
- **HITL Access:** Reviewers see only queues for their division and role level

### Logging & Observability

- **Agent Tracing:** LangFuse (self-hosted) captures every agent step, LLM call, retrieval, tool use
- **Application Logs:** Structured JSON logs → Splunk via Fluentd
- **Metrics:** Prometheus metrics → Grafana dashboards; OpenTelemetry export → Datadog
- **Alerting:** PagerDuty integration for critical alerts; Slack for warnings
- **Audit Logging:** Separate audit trail service with immutable, tamper-evident storage

### Configuration Management

- **Agent Configuration:** Stored in Agent Registry (PostgreSQL); runtime-reloadable
- **Platform Configuration:** Kubernetes ConfigMaps + Secrets Manager for sensitive values
- **Knowledge Base Configuration:** Managed through KB Manager API; division-level access control
- **Feature Flags:** LaunchDarkly or custom feature flag service for gradual rollout
- **Environment Configuration:** Terraform variables per environment; no configuration in code

### Error Handling

- **Agent Errors:** Caught by workflow engine; logged to audit trail; fallback to human routing
- **LLM Errors:** Circuit breaker per provider; automatic failover; retry with exponential backoff
- **RAG Errors:** Degrade to broader search or no-context response; never block agent workflow
- **Integration Errors:** Retry with backoff; dead letter queue for persistent failures; alert on threshold
- **Customer-Visible Errors:** NEVER — all errors handled internally; worst case = human agent handoff

### Data Management

- **Customer Data:** AES-256 at rest; TLS 1.3 in transit; PII tokenized before LLM calls
- **Conversation State:** Redis with 24-hour TTL; persisted to PostgreSQL for audit
- **Embeddings:** Qdrant with sovereign deployment; support deletion for GDPR
- **Audit Records:** Immutable append-only store; 7-year retention; hash chain integrity
- **Knowledge Bases:** Division-scoped access; version-tracked documents; automated re-indexing

---

## Technology Stack Summary

| Layer | Technology | Version | Deployment |
|-------|-----------|---------|------------|
| Container Orchestration | Amazon EKS | Managed K8s | AWS sovereign region |
| Agent Orchestration | LangGraph | Latest stable | K8s pods |
| LLM (Primary) | Claude Sonnet 4.5 / Opus 4.6 | Via AWS Bedrock | Managed |
| LLM (Failover) | GPT-4o | Via Azure OpenAI | Managed |
| Vector Database | Qdrant | Latest stable | Qdrant Cloud (managed) |
| Embedding Model | Cohere Embed v3 | Latest | API + self-hosted backup |
| Event Streaming | Apache Kafka | 3.x | Amazon MSK (managed) |
| Relational Database | PostgreSQL | 15+ | Amazon RDS (managed) |
| Cache / State Store | Redis | 7.x | Amazon ElastiCache (managed) |
| Agent Observability | LangFuse | Latest | Self-hosted on K8s |
| Enterprise Monitoring | Datadog + Splunk | Existing | Existing deployment |
| API Gateway | Kong / AWS API Gateway | Latest | Managed |
| Service Mesh | Istio (lightweight) | Latest | K8s add-on |
| IaC | Terraform | Latest | CI/CD pipeline |
| CI/CD | GitHub Actions | N/A | SaaS |
| Secret Management | AWS Secrets Manager | Managed | AWS native |
