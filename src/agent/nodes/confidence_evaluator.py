"""Confidence evaluator node - multi-signal confidence scoring."""

import logging
from typing import Any

from src.agent.state import CustomerServiceState
from src.config.settings import get_settings

logger = logging.getLogger(__name__)

# Signal weights for confidence calculation
WEIGHTS = {
    "document_relevance": 0.4,  # Average relevance of retrieved documents
    "high_relevance_count": 0.3,  # Number of highly relevant documents
    "document_coverage": 0.2,  # Whether we have documents at all
    "query_complexity": 0.1,  # Inverse of query complexity
}


async def evaluate_confidence(state: CustomerServiceState) -> CustomerServiceState:
    """Evaluate confidence using multi-signal scoring.

    Signals considered:
    1. Document relevance: Average relevance score of retrieved documents
    2. High-relevance count: Number of documents with relevance >= 0.8
    3. Document coverage: Binary signal (have documents or not)
    4. Query complexity: Inverse of query length (shorter = more confident)

    Args:
        state: Current agent state with response and sources

    Returns:
        Updated state with confidence score
    """
    try:
        settings = get_settings()
        confidence_threshold = settings.confidence_threshold
        retrieved_documents = state.get("retrieved_documents", [])
        query = state["query"]

        # Calculate signals
        signals = _calculate_confidence_signals(query, retrieved_documents)

        # Weighted combination
        confidence = (
            signals["document_relevance"] * WEIGHTS["document_relevance"]
            + signals["high_relevance_count"] * WEIGHTS["high_relevance_count"]
            + signals["document_coverage"] * WEIGHTS["document_coverage"]
            + signals["query_complexity"] * WEIGHTS["query_complexity"]
        )

        logger.info(
            f"Confidence evaluated: {confidence:.2f} (threshold: {confidence_threshold}) "
            f"- signals: doc_rel={signals['document_relevance']:.2f}, "
            f"high_rel={signals['high_relevance_count']:.2f}, "
            f"coverage={signals['document_coverage']:.2f}, "
            f"complexity={signals['query_complexity']:.2f}"
        )

        return {**state, "confidence": confidence}
    except Exception as e:
        logger.error(f"Error in evaluate_confidence: {e}")
        return {**state, "escalated": True, "escalation_reason": f"error:evaluate_confidence:{str(e)}"}


def _calculate_confidence_signals(query: str, retrieved_documents: list[dict[str, Any]]) -> dict[str, float]:
    """Calculate individual confidence signals.

    Args:
        query: Customer query
        retrieved_documents: Retrieved documents with relevance scores

    Returns:
        Dict of signal names to normalized scores (0-1)
    """
    signals = {}

    # Signal 1: Document relevance (average of all docs)
    if retrieved_documents:
        avg_relevance = sum(doc["relevance_score"] for doc in retrieved_documents) / len(retrieved_documents)
        signals["document_relevance"] = avg_relevance
    else:
        signals["document_relevance"] = 0.0

    # Signal 2: High-relevance count (proportion of docs with relevance >= 0.8)
    if retrieved_documents:
        high_rel_docs = [doc for doc in retrieved_documents if doc["relevance_score"] >= 0.8]
        signals["high_relevance_count"] = len(high_rel_docs) / len(retrieved_documents)
    else:
        signals["high_relevance_count"] = 0.0

    # Signal 3: Document coverage (binary: do we have any docs?)
    signals["document_coverage"] = 1.0 if retrieved_documents else 0.0

    # Signal 4: Query complexity (inverse of length, normalized)
    # Shorter queries are typically more straightforward
    # Normalize by assuming queries range from 10-200 chars
    query_len = len(query)
    normalized_complexity = min(1.0, (query_len - 10) / 190)  # 0 at 10 chars, 1 at 200 chars
    signals["query_complexity"] = 1.0 - normalized_complexity  # Invert (shorter = higher confidence)

    return signals
