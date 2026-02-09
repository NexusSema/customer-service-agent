"""API route definitions - endpoints."""

import asyncio
import logging
import uuid
from collections.abc import AsyncGenerator

from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from src.agent.graph import customer_service_graph
from src.agent.state import CustomerServiceState
from src.api.models import Citation, ConversationStateResponse, HealthResponse, QueryRequest, QueryResponse
from src.storage.checkpointer import get_conversation_state

__all__ = ["router", "customer_service_graph"]

logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/api/v1/query", response_model=QueryResponse)
async def query_agent(request: QueryRequest) -> QueryResponse:
    """Submit a query to the customer service agent.

    Args:
        request: Query request with customer_id, query, and optional conversation_id

    Returns:
        QueryResponse with agent response, sources, and confidence

    Raises:
        HTTPException: If agent execution fails
    """
    try:
        # Generate conversation_id if not provided
        conversation_id = request.conversation_id or str(uuid.uuid4())

        # Create initial state
        initial_state: CustomerServiceState = {
            "customer_id": request.customer_id,
            "conversation_id": conversation_id,
            "query": request.query,
            "intent": "",
            "customer_context": {},
            "retrieved_documents": [],
            "response": "",
            "sources": [],
            "confidence": 0.0,
            "pii_tokens": {},
            "escalated": False,
            "escalation_reason": "",
            "audit_entry": {},
        }

        # Invoke graph with checkpointing config
        config = {"configurable": {"thread_id": conversation_id}}
        result = await customer_service_graph.ainvoke(initial_state, config)

        # Map to response model
        citations = [
            Citation(
                document_id=source["document_id"],
                section=source["section"],
                source_name=source["source_name"],
                relevance_score=source["relevance_score"],
            )
            for source in result["sources"]
        ]

        return QueryResponse(
            response=result["response"],
            sources=citations,
            confidence=result["confidence"],
            conversation_id=result["conversation_id"],
            escalated=result["escalated"],
            metadata={"intent": result["intent"]},
        )
    except Exception as e:
        logger.error(f"Error processing query: {e}")
        raise HTTPException(status_code=500, detail=f"Agent execution failed: {str(e)}") from e


async def generate_sse_stream(request: QueryRequest) -> AsyncGenerator[str, None]:
    """Generate Server-Sent Events stream for query response.

    Args:
        request: Query request

    Yields:
        SSE formatted events
    """
    try:
        # Generate conversation_id
        conversation_id = request.conversation_id or str(uuid.uuid4())

        # Send start event
        yield f'data: {{"type": "start", "conversation_id": "{conversation_id}"}}\n\n'

        # Create initial state
        initial_state: CustomerServiceState = {
            "customer_id": request.customer_id,
            "conversation_id": conversation_id,
            "query": request.query,
            "intent": "",
            "customer_context": {},
            "retrieved_documents": [],
            "response": "",
            "sources": [],
            "confidence": 0.0,
            "pii_tokens": {},
            "escalated": False,
            "escalation_reason": "",
            "audit_entry": {},
        }

        # Invoke graph with checkpointing config (placeholder: stream words from response)
        config = {"configurable": {"thread_id": conversation_id}}
        result = await customer_service_graph.ainvoke(initial_state, config)

        # Stream response word by word (placeholder for real streaming)
        words = result["response"].split()
        for word in words:
            yield f'data: {{"type": "chunk", "content": "{word} "}}\n\n'
            await asyncio.sleep(0.05)  # Simulate streaming delay

        # Send end event
        confidence = result["confidence"]
        escalated = str(result["escalated"]).lower()
        yield f'data: {{"type": "end", "confidence": {confidence}, "escalated": {escalated}}}\n\n'

    except Exception as e:
        logger.error(f"Error in streaming: {e}")
        yield f'data: {{"type": "error", "message": "{str(e)}"}}\n\n'


@router.post("/api/v1/query/stream")
async def query_agent_stream(request: QueryRequest) -> StreamingResponse:
    """Submit a query and receive streaming response via Server-Sent Events.

    Args:
        request: Query request

    Returns:
        StreamingResponse with SSE events
    """
    return StreamingResponse(generate_sse_stream(request), media_type="text/event-stream")


@router.get("/api/v1/conversation/{conversation_id}", response_model=ConversationStateResponse)
async def get_conversation(conversation_id: str) -> ConversationStateResponse:
    """Retrieve the current state of a conversation.

    Args:
        conversation_id: Conversation identifier

    Returns:
        ConversationStateResponse with current state

    Raises:
        HTTPException: If conversation not found
    """
    state = await get_conversation_state(conversation_id)

    if state is None:
        raise HTTPException(status_code=404, detail=f"Conversation {conversation_id} not found")

    return ConversationStateResponse(conversation_id=conversation_id, state=state)


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Health check endpoint for liveness probe.

    Returns:
        Health status
    """
    return HealthResponse(status="healthy")


@router.get("/ready", response_model=HealthResponse)
async def readiness_check() -> HealthResponse:
    """Readiness check endpoint - verifies agent graph is ready.

    Returns:
        Readiness status
    """
    # Verify graph is compiled
    if customer_service_graph is None:
        return HealthResponse(status="not_ready")

    return HealthResponse(status="ready")
