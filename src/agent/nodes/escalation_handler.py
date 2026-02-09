"""Escalation handler node - handle HITL escalations."""

import logging
from datetime import UTC, datetime
from typing import Any

from src.agent.state import CustomerServiceState

logger = logging.getLogger(__name__)


async def escalate(state: CustomerServiceState) -> CustomerServiceState:
    """Handle escalation to human CSR with full context preservation.

    Preserves complete conversation context for seamless human handoff:
    - Customer ID and conversation ID
    - Original query and intent
    - Response draft (if generated)
    - Retrieved documents and sources
    - Confidence score and signals
    - Escalation reason and timestamp

    Args:
        state: Current agent state with low confidence or error

    Returns:
        Updated state with escalation context preserved

    Note:
        In production, this would:
        1. Publish escalation event to message queue (Kafka)
        2. Store full context in database for CSR retrieval
        3. Notify available CSRs via WebSocket/push notification
        4. Return temporary holding response to customer
    """
    try:
        # Determine escalation reason
        escalation_reason = state.get("escalation_reason")
        if not escalation_reason:
            confidence = state.get("confidence", 0.0)
            escalation_reason = f"low_confidence:{confidence:.2f}"

        # Build full escalation context
        escalation_context = _build_escalation_context(state, escalation_reason)

        # Log escalation with full context
        logger.warning(
            f"ESCALATION: reason={escalation_reason}, "
            f"customer={state['customer_id']}, "
            f"conversation={state['conversation_id']}, "
            f"confidence={state.get('confidence', 0.0):.2f}"
        )
        logger.info(f"Escalation context preserved: {len(escalation_context)} fields")

        # In production, would publish to Kafka and store in database
        # await _publish_escalation_event(escalation_context)
        # await _store_escalation_context(escalation_context)

        return {
            **state,
            "escalated": True,
            "escalation_reason": escalation_reason,
            # Store escalation context in audit_entry for retrieval
            "audit_entry": escalation_context,
        }

    except Exception as e:
        logger.error(f"Error in escalate: {e}")
        return {**state, "escalated": True, "escalation_reason": f"error:escalate:{str(e)}"}


def _build_escalation_context(state: CustomerServiceState, escalation_reason: str) -> dict[str, Any]:
    """Build comprehensive escalation context for CSR handoff.

    Args:
        state: Current agent state
        escalation_reason: Reason for escalation

    Returns:
        Dict with full conversation context
    """
    return {
        "escalation_timestamp": datetime.now(UTC).isoformat(),
        "escalation_reason": escalation_reason,
        "customer_id": state["customer_id"],
        "conversation_id": state["conversation_id"],
        "query": state["query"],
        "intent": state.get("intent", "unknown"),
        "response_draft": state.get("response", ""),  # Draft response (if any)
        "sources": state.get("sources", []),  # Retrieved sources
        "retrieved_documents": [
            {
                "id": doc.get("document_id", doc.get("id", "")),
                "content": doc.get("content", "")[:200],  # Truncate content
                "relevance": doc.get("relevance_score", 0.0),
                "source": doc.get("source_document", ""),
            }
            for doc in state.get("retrieved_documents", [])
        ],
        "confidence": state.get("confidence", 0.0),
        "customer_context": {
            "profile": state.get("customer_context", {}).get("profile", {}),
            "products": state.get("customer_context", {}).get("products", []),
        },
    }

