"""Tests for vector store."""

import os
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

# Set required env vars before importing
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://test.example.com"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql://test:test@localhost/test"


@pytest.mark.asyncio
async def test_similarity_search_with_results():
    """Test similarity search returns matching documents."""
    from src.storage.vector_store import similarity_search

    # Mock database rows
    mock_rows = [
        {
            "id": "doc-001",
            "content": "Banking product information",
            "similarity": 0.92,
            "metadata": {"category": "products"},
            "source_document": "Product Catalog",
            "section": "Section 1",
            "division": "retail",
            "document_type": "catalog",
        },
        {
            "id": "doc-002",
            "content": "Account rates and fees",
            "similarity": 0.88,
            "metadata": {},
            "source_document": "Rate Sheet",
            "section": "Section 2",
            "division": "retail",
            "document_type": "rates",
        },
    ]

    mock_embedding = [0.1] * 1024

    # Mock embeddings
    mock_embeddings = MagicMock()
    mock_embeddings.embed_query = AsyncMock(return_value=mock_embedding)

    # Mock database connection
    mock_conn = MagicMock()
    mock_conn.fetch = AsyncMock(return_value=mock_rows)
    mock_pool = MagicMock()
    mock_pool.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.acquire.return_value.__aexit__ = AsyncMock()

    with (
        patch("src.storage.vector_store.get_embeddings", return_value=mock_embeddings),
        patch("src.storage.vector_store.get_connection_pool", new_callable=AsyncMock, return_value=mock_pool),
    ):
        results = await similarity_search(query="test query", top_k=20, top_n=5, similarity_threshold=0.75)

        assert len(results) == 2
        assert results[0].id == "doc-001"
        assert results[0].similarity == 0.92
        assert results[0].content == "Banking product information"
        assert results[1].id == "doc-002"
        mock_embeddings.embed_query.assert_called_once_with("test query")
        mock_conn.fetch.assert_called_once()


@pytest.mark.asyncio
async def test_similarity_search_no_results():
    """Test similarity search with no matching documents."""
    from src.storage.vector_store import similarity_search

    mock_embedding = [0.1] * 1024

    # Mock embeddings
    mock_embeddings = MagicMock()
    mock_embeddings.embed_query = AsyncMock(return_value=mock_embedding)

    # Mock database connection with no results
    mock_conn = MagicMock()
    mock_conn.fetch = AsyncMock(return_value=[])
    mock_pool = MagicMock()
    mock_pool.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.acquire.return_value.__aexit__ = AsyncMock()

    with (
        patch("src.storage.vector_store.get_embeddings", return_value=mock_embeddings),
        patch("src.storage.vector_store.get_connection_pool", new_callable=AsyncMock, return_value=mock_pool),
    ):
        results = await similarity_search(query="test query")

        assert len(results) == 0


@pytest.mark.asyncio
async def test_similarity_search_with_filters():
    """Test similarity search with metadata filters."""
    from src.storage.vector_store import similarity_search

    mock_rows = [
        {
            "id": "doc-001",
            "content": "Content",
            "similarity": 0.92,
            "metadata": {},
            "source_document": "Doc",
            "section": "Sec",
            "division": "retail",
            "document_type": "catalog",
        }
    ]

    mock_embedding = [0.1] * 1024

    # Mock embeddings
    mock_embeddings = MagicMock()
    mock_embeddings.embed_query = AsyncMock(return_value=mock_embedding)

    # Mock database connection
    mock_conn = MagicMock()
    mock_conn.fetch = AsyncMock(return_value=mock_rows)
    mock_pool = MagicMock()
    mock_pool.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.acquire.return_value.__aexit__ = AsyncMock()

    with (
        patch("src.storage.vector_store.get_embeddings", return_value=mock_embeddings),
        patch("src.storage.vector_store.get_connection_pool", new_callable=AsyncMock, return_value=mock_pool),
    ):
        results = await similarity_search(
            query="test query", division_filter="retail", document_type_filter="catalog"
        )

        assert len(results) == 1
        # Verify filters were passed to SQL query
        call_args = mock_conn.fetch.call_args[0]
        assert "AND division = $4" in call_args[0]
        assert "AND document_type = $5" in call_args[0]


@pytest.mark.asyncio
async def test_rerank_documents():
    """Test document re-ranking (placeholder implementation)."""
    from src.storage.vector_store import DocumentResult, rerank_documents

    candidates = [
        DocumentResult("1", "Content 1", 0.85, {}, "Doc 1", "Sec", "div", "type"),
        DocumentResult("2", "Content 2", 0.92, {}, "Doc 2", "Sec", "div", "type"),
        DocumentResult("3", "Content 3", 0.78, {}, "Doc 3", "Sec", "div", "type"),
    ]

    reranked = rerank_documents(candidates, "query", top_n=2)

    assert len(reranked) == 2
    # Should be sorted by similarity descending
    assert reranked[0].similarity == 0.92
    assert reranked[1].similarity == 0.85


@pytest.mark.asyncio
async def test_insert_document():
    """Test document insertion with embedding generation."""
    from src.storage.vector_store import insert_document

    mock_embedding = [0.1] * 1024
    mock_doc_id = "generated-uuid-123"

    # Mock embeddings
    mock_embeddings = MagicMock()
    mock_embeddings.embed_query = AsyncMock(return_value=mock_embedding)

    # Mock database connection
    mock_conn = MagicMock()
    mock_conn.fetchrow = AsyncMock(return_value={"id": mock_doc_id})
    mock_pool = MagicMock()
    mock_pool.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.acquire.return_value.__aexit__ = AsyncMock()

    with (
        patch("src.storage.vector_store.get_embeddings", return_value=mock_embeddings),
        patch("src.storage.vector_store.get_connection_pool", new_callable=AsyncMock, return_value=mock_pool),
    ):
        doc_id = await insert_document(
            content="Test content",
            source_document="Test Doc",
            division="retail",
            document_type="catalog",
            section="Section 1",
            metadata={"key": "value"},
        )

        assert doc_id == mock_doc_id
        mock_embeddings.embed_query.assert_called_once_with("Test content")
        mock_conn.fetchrow.assert_called_once()
