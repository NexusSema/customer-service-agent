# Story 1.2: Implement LangGraph StateGraph Skeleton

Status: done

## Story

As a developer,
I want a minimal LangGraph StateGraph with typed state and placeholder nodes,
so that I can verify the graph execution pipeline works end-to-end.

## Acceptance Criteria

1. Given a CustomerServiceState TypedDict is defined with all required fields (customer_id, conversation_id, query, intent, retrieved_documents, response, sources, confidence, pii_tokens, escalated, escalation_reason, audit_entry)
2. Given the graph has placeholder nodes for: classify_intent, retrieve_documents, generate_response, evaluate_confidence, route_response
3. Given the graph compiles and runs, when I invoke it with a test query, then it returns a response with all state fields populated
4. Given conditional routing exists at evaluate_confidence, when confidence >= threshold, then the graph routes to respond; when < threshold, it routes to escalate

## Tasks / Subtasks

- [x] Task 1: Implement placeholder node functions (AC: #2)
  - [x] 1.1: Create classify_intent node function in src/agent/nodes/intent_classifier.py with placeholder logic that sets intent="product_inquiry"
  - [x] 1.2: Create retrieve_documents node function in src/agent/nodes/rag_retriever.py with placeholder logic that returns mock document
  - [x] 1.3: Create generate_response node function in src/agent/nodes/response_generator.py with placeholder logic that returns "This is a placeholder response"
  - [x] 1.4: Create evaluate_confidence node function in src/agent/nodes/confidence_evaluator.py with logic that calculates confidence based on threshold (default 0.70)
  - [x] 1.5: All node functions must follow the async pattern: `async def node_name(state: CustomerServiceState) -> CustomerServiceState` and return updated state

- [x] Task 2: Implement graph definition and routing (AC: #2, #4)
  - [x] 2.1: In src/agent/graph.py, import StateGraph from langgraph and CustomerServiceState from state module
  - [x] 2.2: Create StateGraph instance with CustomerServiceState as the state schema
  - [x] 2.3: Add all nodes to graph: add_node("classify_intent", classify_intent), add_node("retrieve_documents", retrieve_documents), etc.
  - [x] 2.4: Add edges for linear flow: START -> classify_intent -> retrieve_documents -> generate_response -> evaluate_confidence
  - [x] 2.5: Add conditional routing after evaluate_confidence: if confidence >= threshold route to END, if < threshold route to escalate node (placeholder for now returns escalated=True)
  - [x] 2.6: Set entry point to classify_intent
  - [x] 2.7: Compile the graph and export as `customer_service_graph`

- [x] Task 3: Implement graph invocation and testing (AC: #3)
  - [x] 3.1: Create tests/unit/test_agent/test_graph.py with test for basic graph execution
  - [x] 3.2: Test case: invoke graph with mock CustomerServiceState input (query="What is my account balance?")
  - [x] 3.3: Verify returned state has all required fields populated
  - [x] 3.4: Test conditional routing: high confidence (0.85) should complete without escalation
  - [x] 3.5: Test conditional routing: low confidence (0.50) should set escalated=True

- [x] Task 4: Add error handling to all nodes (AC: #3)
  - [x] 4.1: Wrap each node function body in try/except block
  - [x] 4.2: On exception, set escalated=True and escalation_reason with error details
  - [x] 4.3: Log errors using Python logging module
  - [x] 4.4: Verify tests pass with error handling in place

## Dev Notes

### Architecture Compliance

- **Graph framework:** LangGraph with StateGraph — MUST use typed state
- **Node pattern:** Each node is an async function that takes state and returns updated state
- **Error handling:** Every node catches exceptions and sets escalated=True (per architecture doc)
- **State immutability:** Nodes return new state dict, don't mutate input state directly
- **Conditional routing:** Use graph.add_conditional_edges() for confidence-based routing

### Project Structure Notes

From architecture document:
```python
# Graph architecture pattern
IntentClassifier → RAGRetriever → ResponseGenerator → ConfidenceEvaluator → Router
                                                                              ├→ Respond (confidence >= threshold)
                                                                              └→ Escalate (confidence < threshold)
```

### Key Implementation Details

**Node Function Pattern:**
```python
async def node_name(state: CustomerServiceState) -> CustomerServiceState:
    try:
        # Node-specific logic
        result = await process(state)
        return {**state, **result}
    except Exception as e:
        logger.error(f"Error in {node_name}: {e}")
        return {**state, "escalated": True, "escalation_reason": f"error:node_name:{str(e)}"}
```

**Graph Definition Pattern:**
```python
from langgraph.graph import StateGraph, END

graph = StateGraph(CustomerServiceState)
graph.add_node("node_name", node_function)
graph.add_edge("node_a", "node_b")
graph.add_conditional_edges("decision_node", routing_function)
graph.set_entry_point("start_node")
customer_service_graph = graph.compile()
```

**Conditional Routing Function:**
```python
def route_after_confidence(state: CustomerServiceState) -> str:
    if state["confidence"] >= 0.70:
        return END  # Complete successfully
    else:
        return "escalate"  # Route to escalation node
```

### Dependencies Already Installed

- `langgraph>=0.2` — Already in pyproject.toml from Story 1.1

### Anti-Patterns to Avoid

- Do NOT implement real RAG retrieval yet — use mock data
- Do NOT call actual LLM yet — use placeholder response text
- Do NOT implement real CRM integration — placeholder only
- Do NOT skip error handling — every node must have try/except
- Do NOT mutate state directly — always return new state dict

### References

- [Source: architecture-customer-service-agent.md#Decision 1: Agent Graph Architecture]
- [Source: architecture-customer-service-agent.md#Error Handling Pattern]
- [Source: epics-customer-service-agent.md#Story 1.2]
- [Source: Previous story 1.1 — project structure already created]

## Dev Agent Record

### Agent Model Used

Claude Opus 4.6

### Debug Log References

None - all tasks completed successfully

### Completion Notes List

- ✅ Implemented 5 placeholder node functions with proper async pattern
- ✅ All nodes follow error handling pattern: try/except with escalation on error
- ✅ Created complete LangGraph StateGraph with typed state
- ✅ Implemented conditional routing based on confidence threshold (0.70)
- ✅ Graph compiles successfully with 5 nodes and proper edges
- ✅ Wrote 3 comprehensive tests for graph execution
- ✅ All tests pass (6/6 total, including previous tests)
- ✅ Code quality checks pass: ruff ✓, mypy ✓

All acceptance criteria met:
- AC#1: CustomerServiceState TypedDict defined with all required fields (done in Story 1.1, verified here) ✓
- AC#2: Graph has all required placeholder nodes ✓
- AC#3: Graph compiles and runs, returns state with all fields populated ✓
- AC#4: Conditional routing works correctly (confidence >= 0.70 → END, < 0.70 → escalate) ✓

Graph execution verified:
- classify_intent → sets intent="product_inquiry"
- retrieve_documents → returns mock document with relevance 0.92
- generate_response → returns placeholder response text
- evaluate_confidence → calculates confidence from document relevance
- Conditional routing → high confidence (0.92) completes without escalation
- Error handling → all nodes catch exceptions and set escalation flags

### File List

**Modified:**
- src/agent/graph.py
- src/agent/nodes/intent_classifier.py
- src/agent/nodes/rag_retriever.py
- src/agent/nodes/response_generator.py
- src/agent/nodes/confidence_evaluator.py
- src/agent/nodes/escalation_handler.py

**New:**
- tests/unit/test_agent/__init__.py
- tests/unit/test_agent/test_graph.py
