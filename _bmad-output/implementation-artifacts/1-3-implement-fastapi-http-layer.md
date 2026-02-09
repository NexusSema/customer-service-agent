# Story 1.3: Implement FastAPI HTTP Layer

Status: ready-for-dev

## Story

As a developer,
I want FastAPI endpoints that accept queries and return agent responses,
so that frontend clients and the Orchestrator Agent can communicate with the Customer Service Agent via HTTP.

## Acceptance Criteria

1. Given the API is running, when I POST to `/api/v1/query` with a valid QueryRequest, then I receive a QueryResponse with response text, sources, confidence, and conversation_id
2. Given the API is running, when I POST to `/api/v1/query/stream`, then I receive a Server-Sent Events stream with response tokens
3. Given Pydantic models validate requests, when I send an invalid request, then I receive a 422 error with clear validation messages
4. Given health and readiness endpoints exist at `/health` and `/ready`
5. Given OpenAPI spec is auto-generated and accessible at `/docs`

## Tasks / Subtasks

- [ ] Task 1: Define Pydantic request/response models (AC: #1, #3)
  - [ ] 1.1: Create QueryRequest model in src/api/models.py with fields: customer_id, conversation_id (optional), query
  - [ ] 1.2: Create Citation model with fields: document_id, section, source_name, relevance_score
  - [ ] 1.3: Create QueryResponse model with fields: response, sources (list[Citation]), confidence, conversation_id, escalated, metadata
  - [ ] 1.4: Add field validators to QueryRequest (query must be non-empty, 1-2000 chars)
  - [ ] 1.5: Add examples to models using Config.json_schema_extra for OpenAPI documentation

- [ ] Task 2: Implement FastAPI application setup (AC: #5)
  - [ ] 2.1: Create FastAPI app instance in src/api/app.py with title="Customer Service Agent API", version="0.1.0"
  - [ ] 2.2: Add CORS middleware for cross-origin requests (allow all origins for development)
  - [ ] 2.3: Include API router from routes module
  - [ ] 2.4: Verify OpenAPI docs auto-generated at /docs and /redoc

- [ ] Task 3: Implement query endpoint (AC: #1)
  - [ ] 3.1: Create POST /api/v1/query endpoint in src/api/routes.py
  - [ ] 3.2: Accept QueryRequest, invoke customer_service_graph with initial state
  - [ ] 3.3: Map graph output to QueryResponse (extract response, sources, confidence, escalated)
  - [ ] 3.4: Generate new conversation_id if not provided (use uuid4)
  - [ ] 3.5: Return QueryResponse with proper status code (200 for success, 500 for errors)

- [ ] Task 4: Implement streaming endpoint (AC: #2)
  - [ ] 4.1: Create POST /api/v1/query/stream endpoint returning StreamingResponse
  - [ ] 4.2: Use Server-Sent Events (SSE) format: data: {json}\n\n
  - [ ] 4.3: Stream placeholder events: {"type": "start"}, {"type": "chunk", "content": "..."}, {"type": "end"}
  - [ ] 4.4: For now, split response into words and stream each word (real streaming in future stories)

- [ ] Task 5: Implement health endpoints (AC: #4)
  - [ ] 5.1: Create GET /health endpoint returning {"status": "healthy"}
  - [ ] 5.2: Create GET /ready endpoint that checks graph is compiled, returns {"status": "ready"}
  - [ ] 5.3: Both endpoints should return 200 status code

- [ ] Task 6: Write API tests (AC: #1, #2, #3, #4, #5)
  - [ ] 6.1: Create tests/unit/test_api/test_routes.py with TestClient
  - [ ] 6.2: Test POST /api/v1/query with valid request returns 200 and proper response structure
  - [ ] 6.3: Test POST /api/v1/query with invalid request returns 422 validation error
  - [ ] 6.4: Test GET /health returns 200 and {"status": "healthy"}
  - [ ] 6.5: Test GET /ready returns 200 and {"status": "ready"}
  - [ ] 6.6: Test GET /docs returns 200 (OpenAPI docs accessible)

## Dev Notes

### Architecture Compliance

- **API Framework:** FastAPI with Pydantic models — MUST use for request/response validation
- **Endpoint pattern:** RESTful API paths: /api/v1/resource
- **Streaming:** Server-Sent Events (SSE) for streaming responses
- **OpenAPI:** Auto-generated from Pydantic models at /docs and /redoc
- **Health checks:** /health for liveness, /ready for readiness (Kubernetes probes)

### Key Endpoints from Architecture

```
POST /api/v1/query           — Submit query (returns full response)
POST /api/v1/query/stream    — Submit query (returns SSE stream)
GET  /health                 — Health check
GET  /ready                  — Readiness check
GET  /docs                   — OpenAPI documentation
```

### Pydantic Model Pattern

```python
from pydantic import BaseModel, Field

class QueryRequest(BaseModel):
    customer_id: str = Field(..., description="Customer identifier")
    conversation_id: str | None = Field(None, description="Conversation ID for follow-ups")
    query: str = Field(..., min_length=1, max_length=2000, description="Customer query")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "customer_id": "cust-123",
                "query": "What is my account balance?"
            }
        }
    )
```

### SSE Format

```
data: {"type": "start", "conversation_id": "conv-123"}\n\n
data: {"type": "chunk", "content": "This"}\n\n
data: {"type": "chunk", "content": " is"}\n\n
data: {"type": "end", "confidence": 0.92}\n\n
```

### Dependencies Already Installed

- `fastapi>=0.115` — Already in pyproject.toml from Story 1.1
- `uvicorn[standard]>=0.34` — Already installed

### Anti-Patterns to Avoid

- Do NOT implement authentication yet — that's Story 4.2
- Do NOT implement real streaming LLM yet — placeholder streaming only
- Do NOT add database persistence yet — that's Story 1.4
- Do NOT skip Pydantic validation — always validate inputs
- Do NOT forget error handling — wrap graph invocation in try/except

### References

- [Source: architecture-customer-service-agent.md#Decision 8: API Layer Design]
- [Source: architecture-customer-service-agent.md#Endpoints]
- [Source: epics-customer-service-agent.md#Story 1.3]
- [Source: Previous stories 1.1-1.2 — graph already works]

## Dev Agent Record

### Agent Model Used

### Debug Log References

### Completion Notes List

### File List
