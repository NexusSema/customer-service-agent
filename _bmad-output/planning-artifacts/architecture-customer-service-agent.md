---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8]
inputDocuments: [prd.md, ux-design-specification.md, product-brief-customer-service-agent-2026-02-09.md, requirements-spec.md, solution-architecture.md, integration-design.md]
workflowType: 'architecture'
project_name: 'Customer Service Agent'
user_name: 'Hieutran'
date: '2026-02-09'
lastStep: 8
status: 'complete'
completedAt: '2026-02-09'
---

# Architecture Decision Document — Customer Service Agent

_This document defines all architectural decisions for the Customer Service Agent, a LangGraph-orchestrated conversational AI agent for banking customer inquiries, deployed on the AI Agentic Platform._

## Requirements Overview

### Functional Requirements Summary

The Customer Service Agent must support 28 functional requirements organized into 6 capability areas:

| Capability Area | FR Count | Key Capabilities |
|----------------|----------|-----------------|
| Conversational Q&A | FR1-FR4 | Natural language queries, RAG-grounded responses, multi-turn conversations, intent classification |
| Knowledge Retrieval (RAG) | FR5-FR9 | Vector similarity search (<500ms), metadata filtering, document ingestion, KB CRUD |
| Customer Context Integration | FR10-FR12 | CRM profile retrieval, interaction history, personalized responses |
| Escalation & HITL | FR13-FR17 | Confidence-based escalation, context preservation, CSR approval queue, configurable triggers |
| Audit & Compliance | FR18-FR21 | Immutable audit trail, source citations, PII tokenization, compliance querying |
| Workflow Orchestration | FR22-FR25 | LangGraph StateGraph, supervisor routing, state recovery, graceful degradation |

### Non-Functional Requirements Summary

| Category | Key Requirements |
|----------|-----------------|
| Performance | P95 <3s end-to-end, RAG <500ms, 1,000 concurrent sessions, PII tokenization <200ms |
| Security | AES-256 at rest, TLS 1.3 in transit, PII tokenization, RBAC, tamper-evident audit |
| Reliability | 99.99% availability, graceful degradation to human, RPO <1hr / RTO <4hr, LLM failover <30s |
| Scalability | Horizontal auto-scaling, 100M embeddings capacity |
| Compliance | 7-year retention, 30-day GDPR deletion, <2% hallucination, full explainability |

### Scale & Complexity Assessment

- **Complexity:** High — regulated fintech domain, PII handling, multi-system integration
- **Scale:** 1,000 concurrent sessions, sub-3-second latency, 24/7 availability
- **Integration Complexity:** Medium — CRM (REST), CBS (CDC + REST), Orchestrator Agent, HITL Service, Audit Service
- **Data Sensitivity:** Critical — customer financial data, PII, compliance-regulated

### Technical Constraints & Dependencies

| Constraint | Source | Impact |
|-----------|--------|--------|
| LangGraph for agent orchestration | Platform ADR-001 | Agent must be implemented as LangGraph StateGraph |
| pgvector on Aurora PostgreSQL | Platform ADR-002 | Vector similarity search uses pgvector |
| AWS Bedrock (Claude) for LLM | Platform architecture | LLM calls via Bedrock SDK; Azure OpenAI as failover |
| Kafka for event streaming | Platform architecture | CBS CDC events consumed via Kafka |
| PII tokenization before LLM | NFR-07, data sovereignty | Tokenization service required in agent pipeline |
| Kubernetes deployment | Platform infrastructure | Containerized microservice deployment |

### Cross-Cutting Concerns

1. **Observability:** Every agent step traced via LangFuse/OpenTelemetry
2. **Security:** PII tokenization, mTLS, RBAC at every layer
3. **Audit:** Every decision logged with inputs, context, reasoning, output, confidence
4. **Error Handling:** All failures gracefully degrade to human routing
5. **Configuration:** Agent parameters (thresholds, KB assignments) externally configurable

## Starter Template Evaluation

### Primary Technology Domain

**Backend AI Agent Service** — Python-based LangGraph agent with FastAPI HTTP interface

### Selected Starter

**LangGraph Agent Template** with the following architectural decisions pre-made:

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Language | Python 3.12+ | LangGraph ecosystem, LangChain compatibility, AI/ML library ecosystem |
| Framework | LangGraph + FastAPI | LangGraph for agent orchestration, FastAPI for HTTP API endpoints |
| LLM Provider | AWS Bedrock (Claude) via langchain-aws | Platform-mandated; sovereign deployment; Azure OpenAI failover |
| Vector Database | pgvector on Aurora PostgreSQL | Platform ADR-002; managed service; SQL compatibility |
| State Store | PostgreSQL (shared with pgvector) | Conversation state persistence; LangGraph checkpointing |
| Testing | pytest + pytest-asyncio | Standard Python testing; async support for agent workflows |
| Code Organization | Modular graph nodes | Each agent step as a separate module; graph definition in main |
| Package Manager | uv | Fast dependency resolution; lockfile support |
| Containerization | Docker + Kubernetes | Platform-standard deployment |
| CI/CD | GitHub Actions | Platform-standard pipeline |

### Initialization Command

```bash
uv init customer-service-agent --python 3.12
```

## Core Architectural Decisions

### Critical Decisions (Must be decided before implementation)

#### Decision 1: Agent Graph Architecture

**Decision:** Multi-node LangGraph StateGraph with conditional routing

**Architecture:**
```
IntentClassifier → RAGRetriever → ResponseGenerator → ConfidenceEvaluator → Router
                                                                              ├→ Respond (confidence >= threshold)
                                                                              └→ Escalate (confidence < threshold)
```

**Typed State Schema:**
```python
class CustomerServiceState(TypedDict):
    customer_id: str
    conversation_id: str
    query: str
    intent: str
    customer_context: dict          # CRM data
    retrieved_documents: list[dict]  # RAG results
    response: str                    # Generated response
    sources: list[dict]              # Citations
    confidence: float                # Response confidence
    pii_tokens: dict                 # PII token mapping
    escalated: bool
    escalation_reason: str
    audit_entry: dict                # Complete audit record
```

**Rationale:** Typed state ensures all nodes share a consistent contract. Conditional routing at ConfidenceEvaluator enables dynamic escalation decisions. Each node is independently testable.

**Alternatives Considered:**
- Monolithic agent function — rejected: not testable, not observable
- LangChain Agent with tools — rejected: less control over routing, harder to audit

#### Decision 2: PII Tokenization Strategy

**Decision:** Pre-LLM tokenization with post-LLM de-tokenization as graph nodes

**Architecture:**
```
[Raw Query + Customer Context] → PII Tokenizer Node → [Tokenized State] → LLM Nodes → [Tokenized Response] → PII De-tokenizer Node → [Clean Response]
```

**Implementation:**
- Tokenizer node runs before any LLM call
- Replaces PII with deterministic tokens (e.g., `[CUSTOMER_NAME_1]`, `[ACCOUNT_NUM_1]`)
- Token mapping stored in state (never sent to LLM)
- De-tokenizer node runs after response generation
- Replaces tokens back with original values

**Rationale:** Graph-based approach ensures PII tokenization is always applied (can't be bypassed). Deterministic tokens maintain context for the LLM. Token mapping in state enables audit trail.

#### Decision 3: RAG Retrieval Architecture

**Decision:** Two-stage retrieval with metadata filtering

**Architecture:**
1. **Stage 1 — Vector Search:** Embed query → pgvector similarity search → top-k candidates (k=20)
2. **Stage 2 — Re-ranking + Filtering:** Metadata filter (division, document type, date) → re-rank by relevance → top-n results (n=5)

**Configuration:**
```python
RAG_CONFIG = {
    "embedding_model": "amazon.titan-embed-text-v2",
    "similarity_threshold": 0.75,
    "top_k_candidates": 20,
    "top_n_results": 5,
    "metadata_filters": ["division", "document_type", "source"],
    "chunk_size": 512,
    "chunk_overlap": 50,
}
```

**Rationale:** Two-stage approach balances recall (broad vector search) with precision (metadata filtering + re-ranking). Configurable parameters enable tuning without code changes.

#### Decision 4: Confidence Evaluation Strategy

**Decision:** Multi-signal confidence scoring

**Signals:**
1. **RAG Relevance Score:** Average similarity score of top-n retrieved documents (0-1)
2. **LLM Self-Assessment:** Prompt-based confidence on factual grounding (0-1)
3. **Topic Coverage:** Whether retrieved documents cover the query topic (binary)

**Formula:** `confidence = 0.4 * rag_relevance + 0.4 * llm_self_assessment + 0.2 * topic_coverage`

**Threshold:** Configurable, default `0.70`
- `>= 0.70`: Respond directly
- `< 0.70`: Escalate to HITL

**Rationale:** Multi-signal approach is more robust than single-signal. Weights are tunable. RAG relevance catches retrieval failures; LLM self-assessment catches generation uncertainty; topic coverage catches off-topic queries.

### Important Decisions

#### Decision 5: Conversation State Persistence

**Decision:** PostgreSQL-backed LangGraph checkpointing with TTL

**Details:**
- LangGraph's built-in PostgreSQL checkpointer for state persistence
- Conversation state survives agent restarts and node failures
- TTL-based cleanup: active conversations expire after 30 minutes of inactivity
- Completed conversations archived to audit trail, state deleted after 24 hours

**Rationale:** LangGraph's native checkpointing eliminates custom state management. PostgreSQL is already provisioned for pgvector. TTL prevents unbounded state growth.

#### Decision 6: CRM Integration Pattern

**Decision:** Synchronous REST API call as a graph node with caching

**Details:**
- CRM data fetched in a dedicated `FetchCustomerContext` graph node
- Response cached per customer_id for 5 minutes (in-memory LRU cache)
- Timeout: 2 seconds; on timeout, proceed without customer context (degraded mode)
- Data fetched: customer profile, product holdings, relationship tenure, interaction history

**Rationale:** Synchronous call is acceptable within the 3-second latency budget (CRM API P95 <200ms). Caching reduces redundant calls for multi-turn conversations. Timeout with degraded mode ensures agent availability even if CRM is slow.

#### Decision 7: Audit Trail Integration

**Decision:** Asynchronous audit logging via Kafka event

**Details:**
- Audit entry constructed in final graph node
- Published to Kafka topic `agent.audit.customer-service`
- Audit Trail Service consumes and persists
- Audit entry includes: timestamp, conversation_id, customer_id, query, intent, retrieved_documents, response, sources, confidence, escalated, approval_status

**Rationale:** Asynchronous publishing decouples audit from request path, preserving latency budget. Kafka guarantees at-least-once delivery. Audit Trail Service handles persistence, immutability, and compliance.

#### Decision 8: API Layer Design

**Decision:** FastAPI with Pydantic models and streaming support

**Details:**
- FastAPI application serving HTTP endpoints
- Pydantic models for request/response validation
- Server-Sent Events (SSE) for streaming responses
- Health check and readiness endpoints for Kubernetes
- OpenAPI spec auto-generated from Pydantic models

**Endpoints:**
```
POST /api/v1/query           — Submit query (returns full response)
POST /api/v1/query/stream    — Submit query (returns SSE stream)
POST /api/v1/conversation/{id}/message  — Continue conversation
GET  /api/v1/conversation/{id}          — Get conversation state
POST /api/v1/escalate                   — Manual escalation
GET  /health                            — Health check
GET  /ready                             — Readiness check
```

## Implementation Patterns & Consistency Rules

### Naming Conventions

| Element | Convention | Example |
|---------|-----------|---------|
| Python modules | snake_case | `intent_classifier.py`, `rag_retriever.py` |
| Graph nodes | snake_case functions | `classify_intent()`, `retrieve_documents()` |
| State keys | snake_case | `customer_id`, `retrieved_documents` |
| API endpoints | kebab-case paths | `/api/v1/query`, `/api/v1/conversation/{id}` |
| Pydantic models | PascalCase | `QueryRequest`, `QueryResponse`, `Citation` |
| Environment variables | UPPER_SNAKE_CASE | `CONFIDENCE_THRESHOLD`, `RAG_TOP_K` |
| Test files | `test_` prefix | `test_intent_classifier.py` |

### Code Organization Pattern

```
src/
  agent/
    graph.py              # StateGraph definition and compilation
    state.py              # CustomerServiceState TypedDict
    nodes/
      __init__.py
      intent_classifier.py
      pii_tokenizer.py
      rag_retriever.py
      customer_context.py
      response_generator.py
      confidence_evaluator.py
      pii_detokenizer.py
      escalation_handler.py
      audit_logger.py
    prompts/
      __init__.py
      intent_classification.py
      response_generation.py
      confidence_assessment.py
  api/
    __init__.py
    app.py                # FastAPI application
    routes.py             # API endpoint definitions
    models.py             # Pydantic request/response models
    middleware.py         # Auth, logging, error handling
  integrations/
    __init__.py
    crm_client.py         # CRM REST API client
    kafka_producer.py     # Audit event publisher
    bedrock_client.py     # LLM provider client
  config/
    __init__.py
    settings.py           # Pydantic Settings for configuration
tests/
  unit/
    test_nodes/
    test_api/
    test_integrations/
  integration/
    test_graph_execution.py
    test_crm_integration.py
  evaluation/
    golden_test_set.json
    test_accuracy.py
    test_hallucination.py
```

### Error Handling Pattern

```python
# Every graph node follows this pattern:
async def node_function(state: CustomerServiceState) -> CustomerServiceState:
    try:
        # Node-specific logic
        result = await process(state)
        return {**state, **result}
    except ExternalServiceError as e:
        # External service failures → graceful degradation
        logger.warning(f"External service error in {node_name}: {e}")
        return {**state, "escalated": True, "escalation_reason": f"service_error:{node_name}"}
    except Exception as e:
        # Unexpected errors → escalate with full context
        logger.error(f"Unexpected error in {node_name}: {e}")
        return {**state, "escalated": True, "escalation_reason": f"error:{node_name}:{str(e)}"}
```

**Rule:** No graph node ever raises an exception that terminates the graph. All errors result in escalation to human with context preserved.

### Configuration Pattern

All configurable parameters externalized via environment variables with Pydantic Settings:

```python
class AgentSettings(BaseSettings):
    # Confidence
    confidence_threshold: float = 0.70

    # RAG
    rag_top_k: int = 20
    rag_top_n: int = 5
    rag_similarity_threshold: float = 0.75

    # CRM
    crm_base_url: str
    crm_timeout_seconds: float = 2.0
    crm_cache_ttl_seconds: int = 300

    # LLM
    bedrock_model_id: str = "anthropic.claude-sonnet-4-5-20250929-v2:0"
    bedrock_region: str = "us-east-1"
    llm_max_tokens: int = 1024
    llm_temperature: float = 0.1

    # Kafka
    kafka_bootstrap_servers: str
    kafka_audit_topic: str = "agent.audit.customer-service"

    # State
    conversation_ttl_minutes: int = 30

    model_config = SettingsConfigDict(env_prefix="CS_AGENT_")
```

### Testing Pattern

| Test Type | Scope | Runner | Frequency |
|-----------|-------|--------|-----------|
| Unit tests | Individual graph nodes | pytest | Every commit |
| Integration tests | Full graph execution with mocks | pytest | Every PR |
| Golden test evaluation | 100-query accuracy test | Custom evaluation script | Weekly |
| Hallucination detection | Factual grounding verification | Custom evaluation script | Weekly |
| Load testing | P95 latency under concurrent load | Locust | Pre-release |

### Anti-Patterns (Forbidden)

| Anti-Pattern | Correct Approach |
|-------------|-----------------|
| Catching and silencing exceptions | Always escalate on error with context |
| Hardcoding configuration values | Use Pydantic Settings with env vars |
| Storing PII in logs | Log only tokenized values; never raw PII |
| Skipping audit logging | Every interaction must publish audit event |
| Direct LLM calls without tokenization | Always route through PII tokenizer node |
| Synchronous Kafka publishing | Always publish asynchronously |
| Unbounded state growth | TTL-based cleanup on all state stores |

## Project Structure & Boundaries

### Architectural Boundaries

| Boundary | Internal | External | Protocol |
|----------|----------|----------|----------|
| API boundary | FastAPI routes | Frontend clients, Orchestrator Agent | HTTP/REST, SSE |
| LLM boundary | Bedrock client | AWS Bedrock | HTTPS (Bedrock SDK) |
| CRM boundary | CRM client | CRM System | HTTPS (REST API) |
| Audit boundary | Kafka producer | Audit Trail Service | Kafka (async) |
| HITL boundary | Escalation handler | HITL Service | HTTP/REST |
| Vector DB boundary | RAG retriever | pgvector (Aurora PostgreSQL) | SQL (asyncpg) |
| State boundary | LangGraph checkpointer | PostgreSQL | SQL (asyncpg) |

### Deployment Architecture

```yaml
# Kubernetes deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: customer-service-agent
spec:
  replicas: 3  # Horizontal scaling
  strategy:
    type: RollingUpdate
    rollingUpdate:
      maxUnavailable: 0  # Zero-downtime deployment
      maxSurge: 1
  template:
    spec:
      containers:
        - name: agent
          image: customer-service-agent:latest
          resources:
            requests:
              cpu: "500m"
              memory: "1Gi"
            limits:
              cpu: "2"
              memory: "4Gi"
          livenessProbe:
            httpGet:
              path: /health
              port: 8080
          readinessProbe:
            httpGet:
              path: /ready
              port: 8080
```

### Requirements to Structure Mapping

| Requirement | Module/Component |
|------------|-----------------|
| FR1-FR4 (Q&A) | `agent/nodes/intent_classifier.py`, `agent/nodes/response_generator.py` |
| FR5-FR9 (RAG) | `agent/nodes/rag_retriever.py`, document ingestion pipeline (separate service) |
| FR10-FR12 (CRM) | `agent/nodes/customer_context.py`, `integrations/crm_client.py` |
| FR13-FR17 (HITL) | `agent/nodes/confidence_evaluator.py`, `agent/nodes/escalation_handler.py` |
| FR18-FR21 (Audit) | `agent/nodes/audit_logger.py`, `integrations/kafka_producer.py` |
| FR22-FR25 (Orchestration) | `agent/graph.py`, `agent/state.py` |
| FR26-FR28 (Admin) | `config/settings.py`, `api/routes.py` (admin endpoints) |
| NFR1-NFR4 (Performance) | Horizontal scaling, async I/O, caching |
| NFR5-NFR8 (Security) | `agent/nodes/pii_tokenizer.py`, mTLS, RBAC middleware |
| NFR9-NFR12 (Reliability) | Kubernetes deployment, error handling pattern, LLM failover |

## Architecture Validation Results

### Coherence Validation

| Check | Status | Notes |
|-------|--------|-------|
| Decision compatibility | PASS | All 8 decisions are mutually consistent |
| Pattern consistency | PASS | All patterns follow established conventions |
| Structure alignment | PASS | Project structure maps to all requirement areas |
| Technology consistency | PASS | All choices align with platform constraints |
| Boundary clarity | PASS | All integration points have clear protocols |

### Requirements Coverage

| Category | Total | Covered | Coverage |
|----------|-------|---------|----------|
| Functional Requirements | 28 | 28 | 100% |
| Non-Functional Requirements | 18 | 18 | 100% |
| Domain Requirements | 6 | 6 | 100% |
| Integration Points | 6 | 6 | 100% |

### Implementation Readiness

| Criterion | Status |
|-----------|--------|
| All critical decisions documented | YES |
| Technology choices locked | YES |
| Integration patterns defined | YES |
| Error handling strategy clear | YES |
| Testing strategy defined | YES |
| Deployment architecture specified | YES |
| Configuration management defined | YES |
| Security architecture addressed | YES |

### Gap Analysis

| Gap | Severity | Mitigation |
|-----|----------|------------|
| Document ingestion pipeline is a separate service not detailed here | Low | Part of platform RAG infrastructure; agent consumes via pgvector queries |
| LLM failover implementation details | Low | Bedrock client handles failover; detailed in platform architecture |
| Knowledge base freshness monitoring | Low | Can be added as operational monitoring; not blocking for agent implementation |

## Architecture Completion

This architecture document provides all decisions, patterns, structure, and validation needed for implementation of the Customer Service Agent. All architectural choices align with the AI Agentic Platform's standards and constraints.

**Key deliverables:**
- 8 core architectural decisions with rationale and alternatives
- Complete project structure with module-to-requirement mapping
- Implementation patterns and consistency rules with anti-patterns
- Deployment architecture for Kubernetes
- Full requirements coverage validation (100% FR + NFR coverage)
