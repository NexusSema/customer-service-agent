---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8]
inputDocuments: ['solution-architecture.md', 'requirements-spec.md', 'constraint-landscape.md', 'tech-evaluation.md']
workflowType: 'integration-design'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
integration_points: 8
api_contracts: 6
data_flows: 5
event_schemas: 4
sequence_diagrams: 3
status: 'complete'
completedDate: '2026-02-08'
---

# Integration Design

_AI Agentic Platform for Banking — Integration landscape, API contracts, data flows, event schemas, and sequence diagrams for all external and internal integration points._

## Integration Landscape

### Integration Style
**API-First with Event-Driven Backbone** — Synchronous REST APIs for request-response interactions; asynchronous Kafka events for data feeds, triggers, and cross-service messaging. CDC (Change Data Capture) for legacy system near-real-time data access.

### Key Integration Patterns

| Pattern | Usage | Examples |
|---------|-------|---------|
| REST API (Sync) | Request-response interactions with external systems | CBS account lookup, CRM profile read/write, HITL approval submit |
| CDC via Kafka | Near-real-time data feeds from legacy systems | CBS transaction feed, CBS account updates |
| Event-Driven (Kafka) | Asynchronous triggers, cross-service messaging | New transaction event → fraud agent trigger; document upload → re-indexing |
| Batch Import | Bulk data ingestion for knowledge bases | Regulatory document bulk import, policy document batch update |
| Webhook | Real-time notifications from external systems | CRM case updates, transaction monitoring alerts |

### Governance Approach
- All integration contracts documented as OpenAPI 3.0 specifications
- Integration versioning: URL path versioning (`/v1/`, `/v2/`)
- Breaking changes require 6-month deprecation notice
- Integration testing in staging environment before production deployment
- Circuit breaker pattern on all external calls with fallback behavior defined

### Integration Points Summary

| ID | Source | Target | Pattern | Protocol | Criticality | Data Sensitivity |
|----|--------|--------|---------|----------|-------------|-----------------|
| INT-01 | Agent Platform | Core Banking System (CBS) | CDC + REST API | Kafka Connect + REST/SOAP | Mission-Critical | Highly Sensitive (PII, Financial) |
| INT-02 | Agent Platform | CRM System | REST API | REST (JSON) | High | Sensitive (PII) |
| INT-03 | Agent Platform | Loan Origination System | REST API | REST (JSON) | High | Highly Sensitive (PII, Financial) |
| INT-04 | Agent Platform | Transaction Monitoring | Batch Feed + Webhook | Kafka + REST | High | Highly Sensitive (Financial) |
| INT-05 | Agent Platform | Document Management System | REST API + File | REST + S3/SFTP | Medium | Mixed |
| INT-06 | Agent Platform | Enterprise IAM | OIDC/SAML | HTTPS | Critical | Credentials |
| INT-07 | Agent Platform | AWS Bedrock (Claude) | REST API | HTTPS (SDK) | Critical | Contains prompts (PII tokenized) |
| INT-08 | Agent Platform | Enterprise Monitoring | OpenTelemetry + Log | OTLP + Syslog | Medium | Operational |

---

## API Contracts

### INT-01: CBS Integration API

**Style:** REST API Adapter (wrapping CBS SOAP/batch)
**Base URL:** `https://agent-platform.internal/api/v1/cbs`
**Authentication:** Internal mTLS + service JWT
**Versioning:** URL path (`/v1/`)

| Method | Path | Description | Request Body | Response | Status Codes |
|--------|------|-------------|-------------|----------|-------------|
| GET | `/accounts/{accountId}` | Retrieve account details | — | `{ accountId, type, status, balance, currency, holder }` | 200, 404, 500, 503 |
| GET | `/accounts/{accountId}/transactions` | Retrieve transaction history | Query: `from`, `to`, `limit` | `{ transactions: [{ id, date, amount, type, description, balance }] }` | 200, 404, 500 |
| GET | `/customers/{customerId}` | Retrieve customer profile from CBS | — | `{ customerId, name, dob, address, products, riskRating }` | 200, 404, 500 |
| GET | `/customers/{customerId}/products` | Retrieve customer's active products | — | `{ products: [{ productId, type, status, openDate }] }` | 200, 404, 500 |

**Error Handling:** CBS SOAP faults mapped to standard HTTP error responses; circuit breaker (5 failures → open for 30s); fallback to cached data for read operations.

**SLA:** P95 <1 second (adapter + CBS response); availability aligned with CBS uptime.

### INT-02: CRM Integration API

**Style:** REST API
**Base URL:** `https://agent-platform.internal/api/v1/crm`
**Authentication:** Internal mTLS + service JWT
**Versioning:** URL path (`/v1/`)

| Method | Path | Description | Request Body | Response | Status Codes |
|--------|------|-------------|-------------|----------|-------------|
| GET | `/customers/{customerId}/profile` | Retrieve customer profile | — | `{ customerId, name, email, phone, segment, preferences, lastContact }` | 200, 404, 500 |
| GET | `/customers/{customerId}/interactions` | Retrieve interaction history | Query: `from`, `to`, `limit`, `channel` | `{ interactions: [{ id, date, channel, summary, agent, resolution }] }` | 200, 404, 500 |
| POST | `/customers/{customerId}/interactions` | Log new agent interaction | `{ channel, summary, agentId, resolution, conversationId }` | `{ interactionId, created }` | 201, 400, 500 |
| PUT | `/customers/{customerId}/notes` | Update customer notes | `{ note, author, category }` | `{ updated: true }` | 200, 400, 500 |

### INT-03: Loan Origination System API

**Style:** REST API
**Base URL:** `https://agent-platform.internal/api/v1/los`
**Authentication:** Internal mTLS + service JWT

| Method | Path | Description | Request Body | Response | Status Codes |
|--------|------|-------------|-------------|----------|-------------|
| GET | `/applications/{applicationId}` | Retrieve loan application details | — | `{ applicationId, status, applicant, loanType, amount, term, documents, decision }` | 200, 404, 500 |
| POST | `/applications` | Submit new loan application | `{ applicantId, loanType, amount, term, purpose, documents }` | `{ applicationId, status: "submitted", created }` | 201, 400, 422, 500 |
| PUT | `/applications/{applicationId}/status` | Update application status | `{ status, reason, reviewer }` | `{ updated: true }` | 200, 400, 404, 500 |
| GET | `/products/eligibility` | Check product eligibility | Query: `customerId`, `productType` | `{ eligible: bool, criteria: [...], missingDocs: [...] }` | 200, 400, 500 |
| POST | `/applications/{applicationId}/documents` | Upload application document | Multipart: file + metadata | `{ documentId, status: "received" }` | 201, 400, 413, 500 |

### INT-07: LLM Gateway API (Internal)

**Style:** REST API
**Base URL:** `https://llm-gateway.internal/api/v1`
**Authentication:** Internal mTLS + service JWT

| Method | Path | Description | Request Body | Response | Status Codes |
|--------|------|-------------|-------------|----------|-------------|
| POST | `/completions` | Generate LLM completion | `{ model, messages, temperature, maxTokens, responseFormat }` | `{ completion, model, usage: { promptTokens, completionTokens }, latencyMs }` | 200, 400, 429, 500, 503 |
| POST | `/completions/stream` | Streaming LLM completion | Same as above + `stream: true` | SSE stream of completion chunks | 200, 400, 429, 500 |
| GET | `/models` | List available models | — | `{ models: [{ id, provider, maxTokens, costPer1kTokens }] }` | 200, 500 |
| GET | `/health` | LLM provider health status | — | `{ primary: { status, latencyMs }, failover: { status, latencyMs } }` | 200, 503 |

### INT-05: Knowledge Base Management API (Internal)

**Style:** REST API
**Base URL:** `https://kb-manager.internal/api/v1`
**Authentication:** Internal mTLS + RBAC JWT

| Method | Path | Description | Request Body | Response | Status Codes |
|--------|------|-------------|-------------|----------|-------------|
| GET | `/knowledge-bases` | List knowledge bases | Query: `division`, `type` | `{ knowledgeBases: [{ id, name, division, docCount, lastIndexed }] }` | 200, 500 |
| POST | `/knowledge-bases/{kbId}/documents` | Ingest document | Multipart: file + `{ source, category, tags }` | `{ documentId, status: "processing", chunkCount }` | 201, 400, 413, 500 |
| DELETE | `/knowledge-bases/{kbId}/documents/{docId}` | Remove document (and embeddings) | — | `{ deleted: true, embeddingsRemoved: count }` | 200, 404, 500 |
| POST | `/knowledge-bases/{kbId}/search` | Semantic search | `{ query, topK, threshold, filters }` | `{ results: [{ chunk, score, source, metadata }] }` | 200, 400, 500 |

### INT-06: HITL Service API (Internal)

**Style:** REST API
**Base URL:** `https://hitl.internal/api/v1`
**Authentication:** Internal mTLS + RBAC JWT (reviewer role required)

| Method | Path | Description | Request Body | Response | Status Codes |
|--------|------|-------------|-------------|----------|-------------|
| GET | `/queues` | List approval queues for current user | — | `{ queues: [{ id, name, pendingCount, oldestItem }] }` | 200, 500 |
| GET | `/queues/{queueId}/items` | List pending approvals | Query: `status`, `limit` | `{ items: [{ id, agentId, decisionType, context, createdAt, slaDeadline }] }` | 200, 404, 500 |
| GET | `/items/{itemId}` | Get full approval item with context | — | `{ item: { id, agentDecision, ragResults, reasoning, confidence, customerContext } }` | 200, 404, 500 |
| POST | `/items/{itemId}/decision` | Submit approval decision | `{ decision: "approve|reject|modify", comments, modifiedOutput }` | `{ recorded: true, workflowResumed: true }` | 200, 400, 404, 500 |

---

## Data Flows

### Flow 1: Customer Service Agent — Inquiry Resolution

**Trigger:** Customer sends inquiry via web/mobile channel
**Source:** Customer (via API Gateway)
**Target:** Customer Service Agent → RAG → LLM → Response

| Step | Action | Component | Data |
|------|--------|-----------|------|
| 1 | Customer submits inquiry | API Gateway | `{ message, customerId, channel, sessionId }` |
| 2 | Route to Supervisor Agent | Agent Orchestrator | Intent classification → Customer Service Agent |
| 3 | Retrieve customer context | Integration Layer (CRM) | `{ profile, interactionHistory, preferences }` |
| 4 | Semantic search knowledge bases | RAG Service → Qdrant | Query: customer message → top-5 relevant chunks from product catalog, FAQ, policies |
| 5 | PII tokenization | LLM Gateway | Tokenize customer name, account numbers before LLM call |
| 6 | Generate response | LLM Gateway → Bedrock (Claude) | System prompt + customer context + RAG results + inquiry → response |
| 7 | Log decision to audit trail | Audit Trail Service | `{ agentId, input, ragResults, llmResponse, confidence, citations }` |
| 8 | De-tokenize and return response | LLM Gateway → API Gateway | Final response with source citations |
| 9 | Log interaction to CRM | Integration Layer (CRM) | `{ interaction summary, resolution, channel }` |

**Error Handling:** LLM failure → retry once → failover to Azure OpenAI → graceful degradation to human agent routing with context

### Flow 2: Loan Processing Agent — Application Assessment

**Trigger:** New loan application submitted or loan officer invokes agent
**Source:** Loan Origination System (event) or Staff (via dashboard)
**Target:** Loan Processing Agent → RAG → Compliance Check → HITL → Decision

| Step | Action | Component | Data |
|------|--------|-----------|------|
| 1 | Application received | Event Bus (Kafka) or API | `{ applicationId, applicantId, loanType, amount, term }` |
| 2 | Retrieve applicant data | Integration Layer (CBS + CRM) | Account history, credit data, customer profile |
| 3 | Retrieve lending policies | RAG Service | Lending policy documents relevant to loan type and amount |
| 4 | Assess eligibility | LLM Gateway → Claude | Applicant data + policies → eligibility assessment with criteria matching |
| 5 | Check document completeness | Loan Processing Agent | Required documents vs submitted documents → gap list |
| 6 | Compliance verification | Agent-to-Agent (Compliance) | Regulatory check: AML/KYC status, sanctions screening |
| 7 | Generate decision recommendation | LLM Gateway → Claude | Full context → approve/decline/refer recommendation with reasoning |
| 8 | HITL checkpoint (if threshold) | HITL Service | Loan amount > threshold → pause workflow → queue for human approval |
| 9 | Human reviewer approves/modifies | HITL Service | Reviewer sees full context, reasoning, recommendation → decision |
| 10 | Record final decision | Audit Trail Service | Complete decision trace: inputs, policies cited, reasoning, HITL outcome |
| 11 | Update loan application | Integration Layer (LOS) | `{ status, decision, conditions, reviewer }` |

### Flow 3: CBS CDC — Near-Real-Time Data Feed

**Trigger:** Database change in CBS (transaction, account update)
**Source:** CBS Database
**Target:** Event Bus → Agent Platform components

| Step | Action | Component | Data |
|------|--------|-----------|------|
| 1 | Database change occurs in CBS | CBS Database | Row-level change (insert/update/delete) |
| 2 | CDC captures change | Kafka Connect (Debezium) | Change event: `{ op, before, after, source, timestamp }` |
| 3 | Publish to Kafka topic | Amazon MSK | Topic: `cbs.accounts` or `cbs.transactions` |
| 4 | Integration Layer consumes | Integration Layer | Transform to canonical data model; validate; enrich |
| 5 | Update local cache | Redis (Conversation State) | Cached customer/account data refreshed |
| 6 | Trigger fraud agent (if transaction) | Event Bus → Agent Orchestrator | New transaction event → fraud detection agent trigger |
| 7 | Update knowledge graph (Phase 2) | Knowledge Graph Service | Entity relationship updates (customer-account-product) |

### Flow 4: Document Ingestion — Knowledge Base Update

**Trigger:** Knowledge Manager uploads document or scheduled regulatory feed
**Source:** Knowledge Manager (API) or DMS connector
**Target:** KB Manager → Embedding → Qdrant

| Step | Action | Component | Data |
|------|--------|-----------|------|
| 1 | Document upload received | KB Manager API | File (PDF/DOCX) + metadata (source, division, category, tags) |
| 2 | Document preprocessing | KB Manager | Text extraction, cleaning, metadata extraction |
| 3 | Chunking | KB Manager | Split document into semantic chunks (512-1024 tokens); maintain source reference |
| 4 | Embedding generation | RAG Service (Cohere API) | Batch embed all chunks → vector representations |
| 5 | Store embeddings | Qdrant (Vector DB) | Store vectors with metadata (source doc, chunk index, division, timestamp) |
| 6 | Update KB metadata | KB Manager (PostgreSQL) | Document count, last indexed timestamp, chunk count |
| 7 | Notify completion | Event Bus | `document.indexed` event for monitoring |

### Flow 5: HITL Approval — Decision Checkpoint

**Trigger:** Agent workflow reaches HITL checkpoint
**Source:** Agent Orchestrator
**Target:** HITL Service → Reviewer → Agent Orchestrator (resume)

| Step | Action | Component | Data |
|------|--------|-----------|------|
| 1 | Workflow reaches checkpoint | Agent Orchestrator (LangGraph) | Checkpoint triggered by rule (amount > threshold, risk > threshold) |
| 2 | Persist workflow state | State Manager (Redis + PostgreSQL) | Full workflow state: inputs, intermediate results, reasoning so far |
| 3 | Create approval item | HITL Service | `{ workflowId, agentId, decisionType, context, recommendation, confidence }` |
| 4 | Queue for reviewer | HITL Service | Assign to queue based on decision type and division; notify reviewer |
| 5 | Reviewer loads context | HITL Service → Reviewer UI | Full context display: customer info, RAG results, agent reasoning, recommendation |
| 6 | Reviewer decides | HITL Service | Approve / Reject / Modify with comments |
| 7 | Record decision | Audit Trail Service | HITL decision with reviewer identity, timestamp, comments |
| 8 | Resume workflow | Agent Orchestrator | Load persisted state; inject reviewer decision; continue workflow |

---

## Event Schemas

### Event 1: `transaction.created`

**Topic:** `cbs.transactions`
**Producer:** CBS via Kafka Connect (Debezium CDC)
**Consumer(s):** Integration Layer, Fraud Detection Agent trigger
**Delivery Guarantee:** At-least-once

```json
{
  "eventId": "uuid",
  "eventType": "transaction.created",
  "timestamp": "2026-02-08T10:30:00Z",
  "source": "cbs",
  "data": {
    "transactionId": "TXN-123456",
    "accountId": "ACC-789",
    "customerId": "CUST-456",
    "type": "debit|credit|transfer",
    "amount": 5000.00,
    "currency": "USD",
    "description": "Wire transfer to external account",
    "counterpartyAccount": "EXT-999",
    "channel": "online|branch|atm",
    "timestamp": "2026-02-08T10:29:55Z"
  }
}
```

### Event 2: `document.indexed`

**Topic:** `platform.kb-events`
**Producer:** Knowledge Base Manager
**Consumer(s):** Monitoring Dashboard, RAG Service (cache invalidation)
**Delivery Guarantee:** At-least-once

```json
{
  "eventId": "uuid",
  "eventType": "document.indexed",
  "timestamp": "2026-02-08T11:00:00Z",
  "source": "kb-manager",
  "data": {
    "documentId": "DOC-789",
    "knowledgeBaseId": "KB-LENDING",
    "division": "retail",
    "fileName": "lending-policy-2026-q1.pdf",
    "chunkCount": 47,
    "embeddingModel": "cohere-embed-v3",
    "processingTimeMs": 12340
  }
}
```

### Event 3: `agent.decision.completed`

**Topic:** `platform.audit-events`
**Producer:** Audit Trail Service (from all agents)
**Consumer(s):** Monitoring Dashboard, Compliance Reporting
**Delivery Guarantee:** At-least-once (idempotent consumer)

```json
{
  "eventId": "uuid",
  "eventType": "agent.decision.completed",
  "timestamp": "2026-02-08T10:31:00Z",
  "source": "agent-orchestrator",
  "data": {
    "decisionId": "DEC-456",
    "agentId": "loan-processing-agent",
    "agentVersion": "1.2.0",
    "decisionType": "loan-eligibility",
    "customerId": "CUST-456",
    "input": { "applicationId": "APP-123", "loanType": "personal", "amount": 25000 },
    "ragDocumentsUsed": ["DOC-789:chunk-12", "DOC-790:chunk-3"],
    "reasoning": "Applicant meets income criteria per lending policy section 3.2...",
    "output": { "eligible": true, "conditions": ["income verification required"] },
    "confidence": 0.92,
    "hitlRequired": true,
    "hitlDecision": "approved",
    "hitlReviewer": "reviewer-id",
    "latencyMs": 2340,
    "tokensUsed": { "prompt": 3200, "completion": 450 },
    "model": "claude-sonnet-4-5"
  }
}
```

### Event 4: `hitl.item.created`

**Topic:** `platform.hitl-events`
**Producer:** HITL Service
**Consumer(s):** Notification Service, Monitoring Dashboard
**Delivery Guarantee:** At-least-once

```json
{
  "eventId": "uuid",
  "eventType": "hitl.item.created",
  "timestamp": "2026-02-08T10:30:30Z",
  "source": "hitl-service",
  "data": {
    "itemId": "HITL-789",
    "workflowId": "WF-123",
    "queueId": "Q-LOAN-APPROVAL",
    "decisionType": "loan-eligibility",
    "agentId": "loan-processing-agent",
    "priority": "normal",
    "slaDeadlineUtc": "2026-02-08T10:45:30Z",
    "assignedRole": "loan-approver",
    "division": "retail"
  }
}
```

---

## Sequence Diagrams

### Scenario 1: Customer Service Inquiry (End-to-End)

```mermaid
sequenceDiagram
    participant C as Customer
    participant GW as API Gateway
    participant AO as Agent Orchestrator
    participant SUP as Supervisor Agent
    participant CSA as CS Agent
    participant RAG as RAG Service
    participant LLM as LLM Gateway
    participant CRM as CRM Integration
    participant AT as Audit Trail

    C->>GW: POST /agent/message {message, sessionId}
    GW->>GW: Authenticate (JWT)
    GW->>AO: Route to orchestrator
    AO->>SUP: Classify intent
    SUP->>SUP: Intent: customer_inquiry
    SUP->>CSA: Route to CS Agent
    CSA->>CRM: GET /customers/{id}/profile
    CRM-->>CSA: Customer context
    CSA->>RAG: POST /search {query, kbIds}
    RAG-->>CSA: Top-5 relevant chunks
    CSA->>LLM: POST /completions {context + query}
    LLM->>LLM: PII tokenize
    LLM-->>CSA: Response with citations
    CSA->>AT: Log decision event
    CSA-->>AO: Agent response
    AO-->>GW: Response
    GW-->>C: {response, citations, sessionId}
    CSA->>CRM: POST /interactions (async)
```

### Scenario 2: Loan Application with HITL

```mermaid
sequenceDiagram
    participant LO as Loan Officer
    participant GW as API Gateway
    participant AO as Agent Orchestrator
    participant LPA as Loan Agent
    participant RAG as RAG Service
    participant LLM as LLM Gateway
    participant CBS as CBS Integration
    participant HITL as HITL Service
    participant REV as Human Reviewer
    participant LOS as LOS Integration
    participant AT as Audit Trail

    LO->>GW: POST /agent/loan-assessment {applicationId}
    GW->>AO: Route to orchestrator
    AO->>LPA: Start loan workflow
    LPA->>CBS: GET /customers/{id} + /accounts/{id}
    CBS-->>LPA: Customer + account data
    LPA->>RAG: Search lending policies
    RAG-->>LPA: Relevant policy chunks
    LPA->>LLM: Assess eligibility (data + policies)
    LLM-->>LPA: Eligibility assessment
    LPA->>LPA: Check: amount > HITL threshold?
    LPA->>HITL: Create approval item (workflow paused)
    HITL->>REV: Notify: pending approval
    REV->>HITL: GET /items/{id} (view context)
    HITL-->>REV: Full context + recommendation
    REV->>HITL: POST /decision {approve}
    HITL->>AO: Resume workflow (approved)
    AO->>LPA: Continue with approval
    LPA->>AT: Log complete decision
    LPA->>LOS: PUT /applications/{id}/status
    LPA-->>GW: Assessment complete
    GW-->>LO: {decision, reasoning, conditions}
```

### Scenario 3: Real-Time Fraud Detection (Phase 1b)

```mermaid
sequenceDiagram
    participant CBS as CBS Database
    participant CDC as Kafka Connect
    participant MSK as Amazon MSK
    participant IL as Integration Layer
    participant AO as Agent Orchestrator
    participant FDA as Fraud Agent
    participant RAG as RAG Service
    participant LLM as LLM Gateway
    participant HITL as HITL Service
    participant AT as Audit Trail

    CBS->>CDC: Database change (new transaction)
    CDC->>MSK: Publish transaction.created
    MSK->>IL: Consume event
    IL->>IL: Transform to canonical model
    IL->>AO: Trigger fraud detection
    AO->>FDA: Analyze transaction
    FDA->>RAG: Search fraud patterns + rules
    RAG-->>FDA: Historical patterns + rules
    FDA->>LLM: Assess fraud risk (transaction + patterns)
    LLM-->>FDA: Risk assessment {score, factors}
    FDA->>FDA: Score > threshold?
    alt High Risk
        FDA->>HITL: Escalate for human review
        FDA->>AT: Log escalation
    else Low Risk
        FDA->>AT: Log clear decision
    end
```
