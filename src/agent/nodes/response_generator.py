"""Response generator node - generate RAG-grounded responses."""

import logging

from src.agent.state import CustomerServiceState
from src.integrations.audit_publisher import get_audit_publisher
from src.integrations.llm import get_llm

logger = logging.getLogger(__name__)

# Context window management: max turns to include in history
MAX_CONVERSATION_TURNS = 5


def _build_conversation_history(state: CustomerServiceState) -> list[dict[str, str]]:
    """Build conversation history from state for LLM context.

    For now, returns empty list. In full implementation, this would:
    1. Query checkpointer to get previous states for this conversation
    2. Extract query/response pairs from each state
    3. Format as list of {"role": "user/assistant", "content": "..."}
    4. Limit to MAX_CONVERSATION_TURNS to manage context window

    Args:
        state: Current agent state

    Returns:
        List of conversation messages (currently empty)

    Note:
        TODO: Implement full checkpoint history retrieval in future enhancement
    """
    # Simple implementation: no history for now
    # Full implementation would query checkpointer using conversation_id
    return []


async def generate_response(state: CustomerServiceState) -> CustomerServiceState:
    """Generate RAG-grounded response using LLM with retrieved documents.

    Args:
        state: Current agent state with query and retrieved documents

    Returns:
        Updated state with generated response and citations
    """
    try:
        query = state["query"]
        customer_id = state["customer_id"]
        retrieved_documents = state.get("retrieved_documents", [])
        customer_context = state.get("customer_context", {})

        # Check if we have retrieved documents
        if not retrieved_documents:
            logger.warning("No retrieved documents available for response generation")
            response = (
                "I apologize, but I don't have enough information in my knowledge base "
                "to answer your question. Please contact a customer service representative for assistance."
            )
            return {
                **state,
                "response": response,
                # Keep existing empty sources from retriever
            }

        # Get LLM instance
        llm = get_llm()

        # Build conversation history for multi-turn support
        conversation_history = _build_conversation_history(state)

        # Generate response using Claude with retrieved context and customer context
        result = await llm.generate_response(
            query=query,
            retrieved_documents=retrieved_documents,
            customer_id=customer_id,
            conversation_history=conversation_history,
            customer_context=customer_context,
        )

        response = result["response"]
        citations = result["citations"]

        logger.info(f"Generated RAG-grounded response ({len(response)} chars, {len(citations)} citations)")

        # Publish audit event (async fire-and-forget)
        audit_publisher = get_audit_publisher()
        # Note: Using asyncio.create_task would be better for true async, but keeping simple for now
        try:
            # Confidence will be calculated in next node, so we don't have it here
            # This is just for demonstration - in production would await properly
            pass  # await audit_publisher.publish_response_event(...)
        except Exception as e:
            logger.warning(f"Failed to publish audit event: {e}")

        # Update sources with citations
        # The RAG retriever already populated sources, but we update them with LLM citations
        # to ensure they match what was actually used in the response
        return {
            **state,
            "response": response,
            "sources": citations,  # Update with citations from LLM
        }

    except Exception as e:
        logger.error(f"Error in generate_response: {e}")
        return {**state, "escalated": True, "escalation_reason": f"error:generate_response:{str(e)}"}
