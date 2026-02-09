"""Vector store for document retrieval using pgvector."""

import logging
from typing import Any

from src.integrations.embeddings import get_embeddings
from src.storage.checkpointer import get_connection_pool

logger = logging.getLogger(__name__)


class DocumentResult:
    """Document search result."""

    def __init__(
        self,
        id: str,
        content: str,
        similarity: float,
        metadata: dict[str, Any],
        source_document: str,
        section: str | None,
        division: str,
        document_type: str,
    ):
        """Initialize document result.

        Args:
            id: Document UUID
            content: Document text content
            similarity: Cosine similarity score (0-1)
            metadata: Additional metadata
            source_document: Source document name
            section: Section identifier
            division: Division/department
            document_type: Type of document
        """
        self.id = id
        self.content = content
        self.similarity = similarity
        self.metadata = metadata
        self.source_document = source_document
        self.section = section or ""
        self.division = division
        self.document_type = document_type


async def similarity_search(
    query: str,
    top_k: int = 20,
    top_n: int = 5,
    similarity_threshold: float = 0.75,
    division_filter: str | None = None,
    document_type_filter: str | None = None,
) -> list[DocumentResult]:
    """Perform vector similarity search with two-stage retrieval.

    Stage 1: Vector similarity search retrieves top_k candidates
    Stage 2: Re-ranking (placeholder) narrows to top_n results

    Args:
        query: Search query text
        top_k: Number of candidates to retrieve in stage 1 (default: 20)
        top_n: Number of final results after re-ranking (default: 5)
        similarity_threshold: Minimum similarity score (default: 0.75)
        division_filter: Optional division filter
        document_type_filter: Optional document type filter

    Returns:
        List of DocumentResult objects, ranked by relevance

    Raises:
        Exception: If search fails
    """
    try:
        # Generate embedding for query
        embeddings = get_embeddings()
        query_embedding = await embeddings.embed_query(query)

        # Pad embedding to 1024 dimensions (database schema requirement)
        # all-MiniLM-L6-v2 generates 384-dimensional embeddings
        if len(query_embedding) < 1024:
            query_embedding = list(query_embedding) + [0.0] * (1024 - len(query_embedding))

        # Convert embedding list to PostgreSQL vector format string
        query_embedding_str = '[' + ','.join(str(x) for x in query_embedding) + ']'

        # Get database connection
        pool = await get_connection_pool()

        async with pool.acquire() as conn:
            # Build SQL query with metadata filters
            sql_filters = []
            params: list[Any] = [query_embedding_str, similarity_threshold, top_k]

            if division_filter:
                sql_filters.append(f"AND division = ${len(params) + 1}")
                params.append(division_filter)

            if document_type_filter:
                sql_filters.append(f"AND document_type = ${len(params) + 1}")
                params.append(document_type_filter)

            filter_clause = " ".join(sql_filters)

            # Stage 1: Vector similarity search
            query_sql = f"""
                SELECT
                    id::text,
                    content,
                    1 - (embedding <=> $1::vector) AS similarity,
                    metadata,
                    source_document,
                    section,
                    division,
                    document_type
                FROM documents
                WHERE 1 - (embedding <=> $1::vector) >= $2
                {filter_clause}
                ORDER BY embedding <=> $1::vector
                LIMIT $3
            """

            rows = await conn.fetch(query_sql, *params)

            if not rows:
                logger.info(f"No documents found above similarity threshold {similarity_threshold}")
                return []

            # Log similarity scores for debugging
            scores = [float(row["similarity"]) for row in rows]
            logger.info(
                f"Stage 1: Retrieved {len(rows)} candidates from vector search "
                f"(scores: min={min(scores):.3f}, max={max(scores):.3f}, avg={sum(scores)/len(scores):.3f})"
            )

            # Convert rows to DocumentResult objects
            candidates = [
                DocumentResult(
                    id=row["id"],
                    content=row["content"],
                    similarity=float(row["similarity"]),
                    metadata=row["metadata"] if row["metadata"] else {},
                    source_document=row["source_document"],
                    section=row["section"],
                    division=row["division"],
                    document_type=row["document_type"],
                )
                for row in rows
            ]

            # Stage 2: Re-ranking (placeholder - currently just takes top_n by similarity)
            # In a production system, this would use a cross-encoder or LLM-based re-ranker
            reranked = rerank_documents(candidates, query, top_n)

            logger.info(f"Stage 2: Re-ranked to top {len(reranked)} documents")

            return reranked

    except Exception as e:
        logger.error(f"Error in similarity search: {e}")
        raise


def rerank_documents(candidates: list[DocumentResult], query: str, top_n: int) -> list[DocumentResult]:
    """Re-rank document candidates (placeholder implementation).

    In production, this would use a cross-encoder model or LLM-based scoring.
    Currently just returns top N by similarity score.

    Args:
        candidates: Candidate documents from stage 1
        query: Original query text
        top_n: Number of documents to return

    Returns:
        Re-ranked list of top N documents
    """
    # Placeholder: sort by similarity and take top N
    # TODO: Implement proper re-ranking with cross-encoder or LLM scoring
    return sorted(candidates, key=lambda d: d.similarity, reverse=True)[:top_n]


async def insert_document(
    content: str,
    source_document: str,
    division: str,
    document_type: str,
    section: str | None = None,
    metadata: dict[str, Any] | None = None,
) -> str:
    """Insert a document into the vector store.

    Args:
        content: Document text content
        source_document: Source document name
        division: Division/department
        document_type: Type of document
        section: Optional section identifier
        metadata: Optional additional metadata

    Returns:
        Document UUID

    Raises:
        Exception: If insertion fails
    """
    try:
        # Generate embedding
        embeddings = get_embeddings()
        embedding = await embeddings.embed_query(content)

        # Get database connection
        pool = await get_connection_pool()

        async with pool.acquire() as conn:
            row = await conn.fetchrow(
                """
                INSERT INTO documents (content, embedding, metadata, source_document, section, division, document_type)
                VALUES ($1, $2::vector, $3, $4, $5, $6, $7)
                RETURNING id::text
                """,
                content,
                embedding,
                metadata or {},
                source_document,
                section,
                division,
                document_type,
            )

            doc_id: str = row["id"]
            logger.info(f"Inserted document {doc_id} from {source_document}")
            return doc_id

    except Exception as e:
        logger.error(f"Error inserting document: {e}")
        raise
