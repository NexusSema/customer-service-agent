"""Response generator node - generate RAG-grounded responses."""

import logging

from src.agent.state import CustomerServiceState
from src.integrations.llm import get_llm

logger = logging.getLogger(__name__)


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

        # Generate response using Claude with retrieved context and customer context
        result = await llm.generate_response(
            query=query,
            retrieved_documents=retrieved_documents,
            customer_id=customer_id,
            conversation_history=None,  # TODO: Add conversation history support in Story 3.3
            customer_context=customer_context,
        )

        response = result["response"]
        citations = result["citations"]

        logger.info(f"Generated RAG-grounded response ({len(response)} chars, {len(citations)} citations)")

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
