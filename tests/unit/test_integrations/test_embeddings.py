"""Tests for embedding generation."""

import json
import os
from unittest.mock import MagicMock, patch

import pytest

# Set required env vars before importing
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://test.example.com"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql://test:test@localhost/test"


@pytest.mark.asyncio
async def test_titan_embeddings_initialization():
    """Test TitanEmbeddings initialization."""
    from src.integrations.embeddings import TitanEmbeddings

    with patch("boto3.client") as mock_boto_client:
        mock_client = MagicMock()
        mock_boto_client.return_value = mock_client

        embeddings = TitanEmbeddings(model_id="amazon.titan-embed-text-v2:0")

        assert embeddings.model_id == "amazon.titan-embed-text-v2:0"
        assert embeddings.bedrock_runtime == mock_client
        mock_boto_client.assert_called_once_with("bedrock-runtime")


@pytest.mark.asyncio
async def test_embed_query_success():
    """Test successful query embedding generation."""
    from src.integrations.embeddings import EMBEDDING_DIMENSION, TitanEmbeddings

    mock_embedding = [0.1] * EMBEDDING_DIMENSION

    mock_response = {"body": MagicMock()}
    mock_response["body"].read.return_value = json.dumps({"embedding": mock_embedding}).encode()

    with patch("boto3.client") as mock_boto_client:
        mock_client = MagicMock()
        mock_client.invoke_model.return_value = mock_response
        mock_boto_client.return_value = mock_client

        embeddings = TitanEmbeddings()
        result = await embeddings.embed_query("test query")

        assert len(result) == EMBEDDING_DIMENSION
        assert result == mock_embedding
        mock_client.invoke_model.assert_called_once()


@pytest.mark.asyncio
async def test_embed_query_wrong_dimension():
    """Test embedding with wrong dimension raises error."""
    from src.integrations.embeddings import TitanEmbeddings

    wrong_embedding = [0.1] * 512  # Wrong dimension

    mock_response = {"body": MagicMock()}
    mock_response["body"].read.return_value = json.dumps({"embedding": wrong_embedding}).encode()

    with patch("boto3.client") as mock_boto_client:
        mock_client = MagicMock()
        mock_client.invoke_model.return_value = mock_response
        mock_boto_client.return_value = mock_client

        embeddings = TitanEmbeddings()

        with pytest.raises(ValueError, match="Expected 1024-dim embedding"):
            await embeddings.embed_query("test query")


@pytest.mark.asyncio
async def test_embed_documents():
    """Test embedding multiple documents."""
    from src.integrations.embeddings import EMBEDDING_DIMENSION, TitanEmbeddings

    mock_embedding = [0.1] * EMBEDDING_DIMENSION

    mock_response = {"body": MagicMock()}
    mock_response["body"].read.return_value = json.dumps({"embedding": mock_embedding}).encode()

    with patch("boto3.client") as mock_boto_client:
        mock_client = MagicMock()
        mock_client.invoke_model.return_value = mock_response
        mock_boto_client.return_value = mock_client

        embeddings = TitanEmbeddings()
        texts = ["doc 1", "doc 2", "doc 3"]
        results = await embeddings.embed_documents(texts)

        assert len(results) == 3
        assert all(len(emb) == EMBEDDING_DIMENSION for emb in results)
        assert mock_client.invoke_model.call_count == 3


@pytest.mark.asyncio
async def test_get_embeddings_singleton():
    """Test get_embeddings returns singleton instance."""
    from src.integrations import embeddings

    # Reset singleton
    embeddings._embeddings_instance = None

    with patch("boto3.client"):
        instance1 = embeddings.get_embeddings()
        instance2 = embeddings.get_embeddings()

        assert instance1 is instance2
