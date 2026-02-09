"""RAG retriever node - vector similarity search and document retrieval."""

import logging

from src.agent.state import CustomerServiceState
from src.storage.vector_store import similarity_search

logger = logging.getLogger(__name__)


async def retrieve_documents(state: CustomerServiceState) -> CustomerServiceState:
    """Retrieve relevant documents using vector similarity search.

    Performs two-stage retrieval:
    - Stage 1: Vector similarity search retrieves top-k=20 candidates
    - Stage 2: Re-ranking narrows to top-n=5 results

    Args:
        state: Current agent state with query and intent

    Returns:
        Updated state with retrieved documents and sources
    """
    try:
        query = state["query"]
        intent = state.get("intent", "")

        # Perform vector similarity search with two-stage retrieval
        # top_k=20 candidates, re-ranked to top_n=5, similarity threshold 0.3 (lowered for debugging)
        results = await similarity_search(
            query=query, top_k=20, top_n=5, similarity_threshold=0.3
        )

        if not results:
            logger.warning(f"No documents found above similarity threshold for query: {query}")
            # Return empty results - will trigger low confidence and potential escalation
            return {**state, "retrieved_documents": [], "sources": []}

        # Convert DocumentResult objects to state format
        retrieved_documents = [
            {
                "document_id": doc.id,
                "content": doc.content,
                "relevance_score": doc.similarity,
                "source_name": doc.source_document,
                "section": doc.section,
                "division": doc.division,
                "document_type": doc.document_type,
                "metadata": doc.metadata,
            }
            for doc in results
        ]

        sources = [
            {
                "document_id": doc.id,
                "section": doc.section,
                "source_name": doc.source_document,
                "relevance_score": doc.similarity,
            }
            for doc in results
        ]

        logger.info(
            f"Retrieved {len(results)} documents for query (intent={intent}, "
            f"avg_similarity={sum(d.similarity for d in results) / len(results):.3f})"
        )

        return {**state, "retrieved_documents": retrieved_documents, "sources": sources}

    except Exception as e:
        logger.error(f"Error in retrieve_documents: {e}")
        return {**state, "escalated": True, "escalation_reason": f"error:retrieve_documents:{str(e)}"}
