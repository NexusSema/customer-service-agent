"""Intent classification node - classify customer query intent."""

import logging

from src.agent.state import CustomerServiceState

logger = logging.getLogger(__name__)


async def classify_intent(state: CustomerServiceState) -> CustomerServiceState:
    """Classify the intent of customer query (placeholder implementation).

    Args:
        state: Current agent state with customer query

    Returns:
        Updated state with classified intent

    Note:
        This is a placeholder that always returns "product_inquiry".
        Real implementation will use LLM-based classification in Story 3.1.
    """
    try:
        # Placeholder: Always classify as product_inquiry
        intent = "product_inquiry"

        logger.info(f"Intent classified: {intent} for query: {state['query'][:50]}...")

        return {**state, "intent": intent}
    except Exception as e:
        logger.error(f"Error in classify_intent: {e}")
        return {**state, "escalated": True, "escalation_reason": f"error:classify_intent:{str(e)}"}
