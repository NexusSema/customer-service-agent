"""Tests for document ingestion pipeline."""

import os
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

# Set required env vars before importing
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://test.example.com"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql://test:test@localhost/test"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"


@pytest.mark.asyncio
async def test_document_ingestion_pipeline_initialization():
    """Test DocumentIngestionPipeline initialization."""
    from src.ingestion.document_loader import DocumentIngestionPipeline

    with patch("boto3.client"):
        pipeline = DocumentIngestionPipeline(chunk_size=512, chunk_overlap=50)

        assert pipeline.chunk_size == 512
        assert pipeline.chunk_overlap == 50
        assert pipeline.text_splitter is not None


@pytest.mark.asyncio
async def test_ingest_document_success():
    """Test successful document ingestion."""
    from src.ingestion.document_loader import DocumentIngestionPipeline

    # Mock document loader
    mock_doc = MagicMock()
    mock_doc.page_content = "This is a test document content."
    mock_doc.metadata = {"page": "1"}

    # Mock text splitter to return chunks
    mock_chunks = [mock_doc]

    # Mock embeddings
    mock_embedding = [0.1] * 1024
    mock_embeddings = MagicMock()
    mock_embeddings.embed_documents = AsyncMock(return_value=[mock_embedding])

    # Mock database
    mock_conn = MagicMock()
    mock_conn.execute = AsyncMock(return_value="DELETE 2")
    mock_pool = MagicMock()
    mock_pool.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.acquire.return_value.__aexit__ = AsyncMock()

    with (
        patch("boto3.client"),
        patch("src.ingestion.document_loader.get_embeddings", return_value=mock_embeddings),
        patch("src.ingestion.document_loader.get_connection_pool", new_callable=AsyncMock, return_value=mock_pool),
    ):
        pipeline = DocumentIngestionPipeline()

        # Mock the _load_document method
        pipeline._load_document = MagicMock(return_value=[mock_doc])

        # Mock the text splitter
        pipeline.text_splitter.split_documents = MagicMock(return_value=mock_chunks)

        # Create a temporary test file
        test_file = Path("test_doc.txt")
        test_file.write_text("Test content")

        try:
            result = await pipeline.ingest_document(
                file_path=test_file,
                source_document="Test Doc",
                division="retail",
                document_type="test",
                replace_existing=True,
            )

            assert result["status"] == "success"
            assert result["chunks_processed"] == 1
            assert result["chunks_inserted"] == 1
            assert result["chunks_deleted"] == 2
            assert result["source_document"] == "Test Doc"

            # Verify database calls
            assert mock_conn.execute.call_count >= 2  # DELETE + INSERT
            mock_embeddings.embed_documents.assert_called_once()

        finally:
            # Cleanup
            if test_file.exists():
                test_file.unlink()


@pytest.mark.asyncio
async def test_ingest_document_unsupported_format():
    """Test ingestion with unsupported file format raises error."""
    from src.ingestion.document_loader import DocumentIngestionPipeline

    with patch("boto3.client"):
        pipeline = DocumentIngestionPipeline()

        # Create a file with unsupported extension
        test_file = Path("test.xyz")
        test_file.write_text("Test")

        try:
            with pytest.raises(ValueError, match="Unsupported file format"):
                await pipeline.ingest_document(
                    file_path=test_file,
                    source_document="Test",
                    division="retail",
                    document_type="test",
                )
        finally:
            if test_file.exists():
                test_file.unlink()


@pytest.mark.asyncio
async def test_load_document_pdf():
    """Test loading PDF document."""
    from src.ingestion.document_loader import DocumentIngestionPipeline

    mock_loader_instance = MagicMock()
    mock_doc = MagicMock()
    mock_loader_instance.load.return_value = [mock_doc]

    with (
        patch("boto3.client"),
        patch("src.ingestion.document_loader.PyPDFLoader", return_value=mock_loader_instance),
    ):
        pipeline = DocumentIngestionPipeline()

        test_file = Path("test.pdf")
        test_file.write_text("PDF content")

        try:
            docs = pipeline._load_document(test_file)

            assert len(docs) == 1
            assert docs[0] == mock_doc
            mock_loader_instance.load.assert_called_once()

        finally:
            if test_file.exists():
                test_file.unlink()


@pytest.mark.asyncio
async def test_delete_existing_chunks():
    """Test deleting existing document chunks."""
    from src.ingestion.document_loader import DocumentIngestionPipeline

    # Mock database
    mock_conn = MagicMock()
    mock_conn.execute = AsyncMock(return_value="DELETE 5")
    mock_pool = MagicMock()
    mock_pool.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.acquire.return_value.__aexit__ = AsyncMock()

    with (
        patch("boto3.client"),
        patch("src.ingestion.document_loader.get_connection_pool", new_callable=AsyncMock, return_value=mock_pool),
    ):
        pipeline = DocumentIngestionPipeline()

        count = await pipeline._delete_existing_chunks("Test Doc")

        assert count == 5
        mock_conn.execute.assert_called_once()
        assert "DELETE FROM documents" in mock_conn.execute.call_args[0][0]


@pytest.mark.asyncio
async def test_insert_chunks():
    """Test inserting document chunks with embeddings."""
    from src.ingestion.document_loader import DocumentIngestionPipeline

    # Mock chunks
    mock_chunk = MagicMock()
    mock_chunk.page_content = "Test content"
    mock_chunk.metadata = {"page": "1"}

    # Mock embeddings
    mock_embedding = [0.1] * 1024
    mock_embeddings = MagicMock()
    mock_embeddings.embed_documents = AsyncMock(return_value=[mock_embedding])

    # Mock database
    mock_conn = MagicMock()
    mock_conn.execute = AsyncMock()
    mock_pool = MagicMock()
    mock_pool.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.acquire.return_value.__aexit__ = AsyncMock()

    with (
        patch("boto3.client"),
        patch("src.ingestion.document_loader.get_embeddings", return_value=mock_embeddings),
        patch("src.ingestion.document_loader.get_connection_pool", new_callable=AsyncMock, return_value=mock_pool),
    ):
        pipeline = DocumentIngestionPipeline()

        count = await pipeline._insert_chunks(
            chunks=[mock_chunk],
            source_document="Test Doc",
            division="retail",
            document_type="test",
            base_metadata={},
        )

        assert count == 1
        mock_embeddings.embed_documents.assert_called_once()
        mock_conn.execute.assert_called_once()
        assert "INSERT INTO documents" in mock_conn.execute.call_args[0][0]
