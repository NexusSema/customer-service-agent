---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments: ['requirements-spec.md', 'constraint-landscape.md', 'solution-options.md', 'tradeoff-analysis.md']
workflowType: 'technology-evaluation'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
technology_categories: 8
candidates_evaluated: 24
stack_decisions: 8
status: 'complete'
completedDate: '2026-02-08'
---

# Technology Evaluation

_AI Agentic Platform for Banking — Systematic evaluation of technology candidates across 8 decision areas for the hybrid platform approach (Option B)._

## Technology Landscape

**Current Stack Summary:** Legacy CBS (proprietary), CRM (Salesforce/Dynamics), RPA (UiPath/AA), Monitoring (Datadog + Splunk), IAM (Active Directory + OIDC), DMS (SharePoint), Transaction Monitoring (vendor AML solution)

**Decision Areas:** Agent orchestration, LLM provider, vector database, knowledge graph, embedding models, event streaming, observability, and container platform

**Selection Drivers (Priority):** Banking compliance fit > Data sovereignty > Performance (P95 <3s) > Operational maturity > Team feasibility > Cost efficiency > Ecosystem & community

---

## Candidate Technologies

### 1. Agent Orchestration

| Technology | Version | License | Maturity | Community | Notes |
|-----------|---------|---------|----------|-----------|-------|
| LangGraph | 0.2+ | MIT | Growing rapidly | Large (LangChain ecosystem) | Purpose-built for multi-agent orchestration; stateful graphs; HITL support |
| CrewAI | 0.4+ | MIT | Early | Medium | Role-based agent framework; simpler but less flexible than LangGraph |
| AutoGen | 0.3+ | MIT | Growing | Large (Microsoft) | Multi-agent conversation; strong at code generation; less structured |
| Custom Framework | N/A | Proprietary | N/A | N/A | Build from scratch; maximum control; maximum effort |

### 2. LLM Provider

| Technology | Version | License | Maturity | Community | Notes |
|-----------|---------|---------|----------|-----------|-------|
| Anthropic Claude (Sonnet/Opus) | Claude 4.5/4.6 | Commercial API | Mature | Large | Strong reasoning, long context, enterprise features, safety focus |
| OpenAI GPT-4 | GPT-4o/4-turbo | Commercial API | Mature | Very Large | Broad capability, function calling, established enterprise tier |
| AWS Bedrock (multi-model) | Managed | Commercial | Mature | Large | Multi-model access; AWS-native; data stays in AWS region |
| Azure OpenAI | GPT-4 | Commercial | Mature | Large | Azure-native; enterprise compliance; data stays in Azure region |

### 3. Vector Database

| Technology | Version | License | Maturity | Community | Notes |
|-----------|---------|---------|----------|-----------|-------|
| Qdrant | 1.8+ | Apache 2.0 | Mature | Growing | Purpose-built vector DB; excellent performance; cloud + self-hosted |
| Pgvector | 0.7+ | PostgreSQL License | Mature | Large | PostgreSQL extension; familiar ops; adequate for moderate scale |
| Pinecone | Managed | Commercial SaaS | Mature | Large | Fully managed; excellent developer experience; SaaS-only concern |
| Weaviate | 1.24+ | BSD-3 | Mature | Growing | Multi-modal; strong hybrid search; cloud + self-hosted |

### 4. Knowledge Graph

| Technology | Version | License | Maturity | Community | Notes |
|-----------|---------|---------|----------|-----------|-------|
| Neo4j | 5.x | GPL + Commercial | Very Mature | Very Large | Industry standard; Cypher query language; AuraDB managed option |
| FalkorDB | 4.x | Server Side PL | Growing | Small | Redis-based; very fast; simpler than Neo4j; emerging |
| Amazon Neptune | Managed | Commercial | Mature | Medium | AWS-native; managed; Gremlin + SPARQL; limited ecosystem |
| Apache Age (PostgreSQL) | 1.5+ | Apache 2.0 | Early | Small | Graph extension for PostgreSQL; emerging; reduces database sprawl |

### 5. Embedding Models

| Technology | Version | License | Maturity | Community | Notes |
|-----------|---------|---------|----------|-----------|-------|
| OpenAI text-embedding-3 | large/small | Commercial API | Mature | Very Large | Best-in-class quality; API-only; data handling consideration |
| Cohere Embed v3 | v3 | Commercial API | Mature | Medium | Strong multilingual; API and private deployment options |
| Sentence Transformers (HuggingFace) | Various | Apache 2.0 | Mature | Very Large | Self-hosted; no data leaves premises; lower quality than commercial |
| Voyage AI | voyage-3 | Commercial API | Growing | Small | Banking/finance-optimized models available; good quality |

### 6. Event Streaming

| Technology | Version | License | Maturity | Community | Notes |
|-----------|---------|---------|----------|-----------|-------|
| Apache Kafka (Confluent Cloud) | 3.x | Apache 2.0 + Commercial | Very Mature | Very Large | Industry standard; managed options; exactly-once semantics |
| Amazon MSK | Managed Kafka | Commercial | Mature | Large | AWS-managed Kafka; reduced ops; AWS-native integration |
| Redis Streams | 7.x | BSD-3 | Mature | Very Large | Simpler than Kafka; adequate for moderate throughput; in-memory speed |
| Apache Pulsar | 3.x | Apache 2.0 | Mature | Growing | Multi-tenancy; geo-replication; more complex than Kafka |

### 7. Observability (Agent-level)

| Technology | Version | License | Maturity | Community | Notes |
|-----------|---------|---------|----------|-----------|-------|
| LangSmith | SaaS | Commercial | Mature | Large | LangChain ecosystem native; best LangGraph integration; SaaS data concern |
| LangFuse | 2.x+ | MIT | Growing | Growing | Self-hostable; good LangChain integration; open-source |
| Arize Phoenix | 3.x | Apache 2.0 | Growing | Medium | LLM observability; self-hosted option; tracing and evaluation |
| Custom (OpenTelemetry) | OTEL SDK | Apache 2.0 | Mature | Very Large | Build custom tracing on OTEL standard; maximum control; most effort |

### 8. Container Platform

| Technology | Version | License | Maturity | Community | Notes |
|-----------|---------|---------|----------|-----------|-------|
| Amazon EKS | Managed K8s | Commercial | Very Mature | Very Large | AWS-managed K8s; strong ecosystem; sovereign region availability |
| Azure AKS | Managed K8s | Commercial | Very Mature | Very Large | Azure-managed K8s; strong compliance certifications; sovereign regions |
| Google GKE | Managed K8s | Commercial | Very Mature | Very Large | GCP-managed K8s; excellent K8s tooling; limited sovereign presence |

---

## Fitness Assessment Matrix

### Agent Orchestration

| Criterion | Weight | LangGraph | CrewAI | AutoGen | Custom |
|-----------|--------|-----------|--------|---------|--------|
| Multi-agent orchestration | 25% | 9 | 6 | 7 | 10 |
| State management & persistence | 20% | 9 | 5 | 6 | 10 |
| Human-in-the-loop support | 20% | 9 | 4 | 5 | 10 |
| Banking workflow complexity | 15% | 8 | 5 | 6 | 10 |
| Team learning curve | 10% | 7 | 8 | 7 | 3 |
| Community & ecosystem | 10% | 8 | 6 | 7 | 1 |
| **Weighted Total** | | **8.55** | **5.50** | **6.25** | **7.85** |

**Decision: LangGraph** — Best balance of capability and feasibility. Custom scores high on capability but fails on team feasibility and timeline. CrewAI is too simple for banking workflow complexity.

### LLM Provider

| Criterion | Weight | Claude | GPT-4 | AWS Bedrock | Azure OpenAI |
|-----------|--------|--------|-------|-------------|-------------|
| Reasoning quality | 25% | 9 | 9 | 8 | 9 |
| Enterprise features | 20% | 8 | 8 | 8 | 9 |
| Data sovereignty options | 20% | 7 | 6 | 9 | 9 |
| Banking domain performance | 15% | 8 | 8 | 7 | 8 |
| Cost efficiency | 10% | 7 | 7 | 7 | 7 |
| Multi-model flexibility | 10% | 6 | 6 | 9 | 7 |
| **Weighted Total** | | **7.85** | **7.55** | **8.00** | **8.40** |

**Decision: Multi-provider strategy via abstraction layer** — Primary: Claude (Sonnet 4.5 for high-volume, Opus 4.6 for complex reasoning) via AWS Bedrock for data sovereignty. Secondary: Azure OpenAI as failover. Abstraction layer enables model switching without code changes.

### Vector Database

| Criterion | Weight | Qdrant | Pgvector | Pinecone | Weaviate |
|-----------|--------|--------|----------|----------|---------|
| Query performance | 25% | 9 | 7 | 9 | 8 |
| Scalability | 20% | 9 | 6 | 9 | 8 |
| Data sovereignty (self-host) | 20% | 9 | 9 | 3 | 8 |
| Managed service option | 15% | 8 | 7 | 9 | 7 |
| Operational simplicity | 10% | 7 | 9 | 10 | 6 |
| Hybrid search capability | 10% | 7 | 5 | 7 | 9 |
| **Weighted Total** | | **8.40** | **7.00** | **7.25** | **7.65** |

**Decision: Qdrant Cloud (managed) with self-hosted fallback** — Best performance and scalability with sovereign deployment options. Qdrant Cloud for managed convenience; can self-host if sovereignty requires it.

### Knowledge Graph

| Criterion | Weight | Neo4j | FalkorDB | Neptune | Apache Age |
|-----------|--------|-------|----------|---------|-----------|
| Query capability | 30% | 9 | 7 | 7 | 6 |
| Performance | 20% | 8 | 9 | 7 | 7 |
| Managed option | 20% | 8 | 4 | 9 | 3 |
| Ecosystem & tooling | 15% | 9 | 4 | 6 | 3 |
| Cost | 15% | 5 | 8 | 6 | 9 |
| **Weighted Total** | | **7.85** | **6.45** | **7.00** | **5.40** |

**Decision: Neo4j AuraDB (managed) — Phase 2** — Best capability and ecosystem. Defer to Phase 2 to manage scope; not required for MVP agents (customer service, loan processing).

### Event Streaming

| Criterion | Weight | Confluent Cloud | Amazon MSK | Redis Streams |
|-----------|--------|----------------|------------|--------------|
| Reliability & durability | 30% | 9 | 9 | 7 |
| Managed service maturity | 25% | 9 | 8 | 7 |
| Throughput & performance | 20% | 9 | 9 | 8 |
| Operational simplicity | 15% | 8 | 7 | 9 |
| Cost | 10% | 6 | 7 | 9 |
| **Weighted Total** | | **8.55** | **8.15** | **7.60** |

**Decision: Amazon MSK (Managed Kafka)** — Kafka reliability for banking; MSK for reduced operational burden; AWS-native integration with other managed services. Confluent Cloud is slightly better but MSK is more cost-effective and sufficient.

---

## Risk Evaluation

| Technology | Risk | Probability | Impact | Mitigation |
|-----------|------|------------|--------|------------|
| LangGraph | Rapid version changes breaking existing workflows | Medium | Medium | Pin versions; maintain upgrade test suite; follow LangChain release cycle |
| LangGraph | Limited enterprise support (open-source project) | Medium | Medium | LangChain Inc. offers enterprise support; community is active; consider support contract |
| Claude/LLM API | Service outage affecting agent availability | Low | High | Multi-provider failover (Claude → Azure OpenAI); circuit breaker pattern; graceful degradation to human |
| Claude/LLM API | Price increases for API usage | Medium | Medium | Token optimization; model tiering; cost monitoring and alerting; contractual rate locks |
| Qdrant | Managed service data handling | Low | High | Verify data processing agreement; encryption at rest; sovereign deployment verification |
| Qdrant | Scale limitations at 100M+ embeddings | Low | Medium | Phase 2 concern; current estimate well below; can shard or migrate if needed |
| Amazon MSK | Kafka operational complexity despite managed | Medium | Low | MSK handles control plane; dedicated Kafka expertise in team; well-documented patterns |
| Neo4j AuraDB | Cost escalation for managed graph DB | Medium | Medium | Phase 2; evaluate cost carefully; Apache Age as budget alternative |
| LangFuse | Feature gaps vs LangSmith | Medium | Low | LangFuse rapidly closing gaps; self-hosted data control is primary driver; contribute upstream |
| Managed K8s | Cloud provider lock-in | Low | Medium | K8s is portable; avoid cloud-proprietary services where possible; terraform for infrastructure-as-code |

---

## Recommended Technology Stack

| Layer / Concern | Technology | Version | Deployment | Rationale |
|----------------|-----------|---------|------------|-----------|
| **Agent Orchestration** | LangGraph | Latest stable | Self-deployed on K8s | Best multi-agent orchestration with state management, HITL support, and conditional routing for banking workflows |
| **LLM Provider (Primary)** | Anthropic Claude via AWS Bedrock | Sonnet 4.5 (volume) / Opus 4.6 (complex) | AWS Bedrock (managed) | Strong reasoning, enterprise features, data stays in AWS region via Bedrock |
| **LLM Provider (Failover)** | Azure OpenAI GPT-4o | GPT-4o | Azure (managed) | Failover provider; data stays in Azure region; independent of AWS |
| **Vector Database** | Qdrant | Latest stable | Qdrant Cloud (managed) | Best performance + scalability; managed for reduced ops; self-hosted fallback for sovereignty |
| **Knowledge Graph** | Neo4j | 5.x | AuraDB (managed) — Phase 2 | Industry standard graph DB; entity relationships (customer-product-regulation); deferred to Phase 2 |
| **Embedding Model** | Cohere Embed v3 + Sentence Transformers | Latest | Cohere API + self-hosted backup | Cohere for quality with private deployment option; self-hosted Sentence Transformers for PII-containing documents |
| **Event Streaming** | Apache Kafka | 3.x | Amazon MSK (managed) | Banking-grade reliability; CDC from CBS; real-time agent triggers; managed for reduced ops |
| **Agent Observability** | LangFuse | Latest | Self-hosted on K8s | Full agent tracing; self-hosted for data control; LangChain/LangGraph integration; open-source |
| **Enterprise Monitoring** | Datadog + Splunk (existing) | Current | Existing deployment | Export metrics from LangFuse via OpenTelemetry; unified alerting across agent and infrastructure |
| **Container Platform** | Amazon EKS | Managed K8s | AWS (managed) | Managed K8s; sovereign region available; strong ecosystem; existing AWS relationship assumed |
| **API Gateway** | Kong / AWS API Gateway | Latest | Managed or self-hosted | Authentication, rate limiting, routing; enterprise-grade; OIDC/SAML integration |
| **Secret Management** | AWS Secrets Manager / HashiCorp Vault | Managed | Managed | Secure credential storage for LLM API keys, database credentials, integration secrets |
| **Infrastructure as Code** | Terraform | Latest | CI/CD pipeline | Multi-cloud capable; infrastructure reproducibility; DR automation |
| **CI/CD** | GitHub Actions / GitLab CI | N/A | SaaS | Pipeline for agent deployment, knowledge base updates, infrastructure changes |

## Key Dependencies & Compatibility Notes

| Dependency | Notes | Risk |
|-----------|-------|------|
| LangGraph ↔ LangChain | LangGraph is part of LangChain ecosystem; version coupling | Keep versions aligned; test upgrades together |
| LangGraph ↔ LangFuse | LangFuse provides LangGraph tracing integration | Verify integration with each LangGraph version update |
| AWS Bedrock ↔ Claude | Anthropic models available on Bedrock; version availability may lag | Monitor Bedrock model availability; direct API as fallback for latest models |
| Qdrant ↔ Embedding Model | Embedding dimension must match Qdrant collection configuration | Standardize embedding dimension (e.g., 1024 for Cohere v3); migration plan if model changes |
| MSK ↔ CBS CDC | Kafka Connect for Change Data Capture from CBS database | Validate connector availability for CBS database type; custom connector may be needed |
| EKS ↔ All K8s services | All self-hosted components (LangGraph, LangFuse, Qdrant fallback) run on EKS | K8s resource planning critical; node auto-scaling configuration; namespace isolation |
