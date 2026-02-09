"""Confidence evaluator node - multi-signal confidence scoring."""

import logging

from src.agent.state import CustomerServiceState
from src.config.settings import get_settings

logger = logging.getLogger(__name__)


async def evaluate_confidence(state: CustomerServiceState) -> CustomerServiceState:
    """Evaluate confidence in the generated response (placeholder implementation).

    Args:
        state: Current agent state with response and sources

    Returns:
        Updated state with confidence score

    Note:
        This is a placeholder that uses simplified confidence calculation.
        Real implementation will use multi-signal scoring in Story 5.1.
    """
    try:
        # Placeholder: Use document relevance as confidence
        settings = get_settings()
        confidence_threshold = settings.confidence_threshold

        # Simple confidence based on document relevance score
        if state["retrieved_documents"]:
            avg_relevance = sum(doc["relevance_score"] for doc in state["retrieved_documents"]) / len(
                state["retrieved_documents"]
            )
            confidence = avg_relevance
        else:
            confidence = 0.0

        logger.info(f"Confidence evaluated: {confidence:.2f} (threshold: {confidence_threshold})")

        return {**state, "confidence": confidence}
    except Exception as e:
        logger.error(f"Error in evaluate_confidence: {e}")
        return {**state, "escalated": True, "escalation_reason": f"error:evaluate_confidence:{str(e)}"}
