"""Tests for LLM integration."""

import json
import os
from unittest.mock import MagicMock, patch

import pytest

# Set required env vars before importing
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://test.example.com"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql://test:test@localhost/test"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"


@pytest.mark.asyncio
async def test_claude_llm_initialization():
    """Test ClaudeLLM initialization."""
    from src.integrations.llm import ClaudeLLM

    with patch("boto3.client") as mock_boto_client:
        mock_client = MagicMock()
        mock_boto_client.return_value = mock_client

        llm = ClaudeLLM(model_id="anthropic.claude-3-sonnet-20240229-v1:0")

        assert llm.model_id == "anthropic.claude-3-sonnet-20240229-v1:0"
        assert llm.bedrock_runtime == mock_client
        mock_boto_client.assert_called_once_with("bedrock-runtime")


@pytest.mark.asyncio
async def test_generate_response_success():
    """Test successful response generation."""
    from src.integrations.llm import ClaudeLLM

    mock_response_text = "Here is the answer based on the documents. [Source: Product Catalog, Section 1.1]"
    mock_response = {"body": MagicMock()}
    mock_response["body"].read.return_value = json.dumps({
        "content": [{"text": mock_response_text}]
    }).encode()

    retrieved_docs = [
        {
            "document_id": "doc-001",
            "content": "Test content",
            "source_name": "Product Catalog",
            "section": "1.1",
            "relevance_score": 0.92,
        }
    ]

    with patch("boto3.client") as mock_boto_client:
        mock_client = MagicMock()
        mock_client.invoke_model.return_value = mock_response
        mock_boto_client.return_value = mock_client

        llm = ClaudeLLM()
        result = await llm.generate_response(
            query="What are the rates?",
            retrieved_documents=retrieved_docs,
            customer_id="cust-123",
        )

        assert "response" in result
        assert "citations" in result
        assert result["response"] == mock_response_text
        assert len(result["citations"]) == 1
        assert result["citations"][0]["document_id"] == "doc-001"
        mock_client.invoke_model.assert_called_once()


@pytest.mark.asyncio
async def test_build_context():
    """Test building context from retrieved documents."""
    from src.integrations.llm import ClaudeLLM

    retrieved_docs = [
        {
            "source_name": "Product Catalog",
            "section": "1.1",
            "content": "Savings account rates are 2.5% APY",
        },
        {
            "source_name": "FAQ",
            "section": "3.2",
            "content": "Checking accounts have no monthly fees",
        },
    ]

    with patch("boto3.client"):
        llm = ClaudeLLM()
        context = llm._build_context(retrieved_docs)

        assert "Product Catalog" in context
        assert "Section 1.1" in context
        assert "Savings account rates" in context
        assert "FAQ" in context
        assert "Section 3.2" in context


@pytest.mark.asyncio
async def test_build_context_empty():
    """Test building context with no documents."""
    from src.integrations.llm import ClaudeLLM

    with patch("boto3.client"):
        llm = ClaudeLLM()
        context = llm._build_context([])

        assert "No relevant documents found" in context


@pytest.mark.asyncio
async def test_build_prompt():
    """Test building prompt for Claude."""
    from src.integrations.llm import ClaudeLLM

    with patch("boto3.client"):
        llm = ClaudeLLM()
        prompt = llm._build_prompt(
            query="What are the rates?",
            context="Some context here",
            customer_id="cust-123",
        )

        assert "customer service agent" in prompt.lower()
        assert "What are the rates?" in prompt
        assert "Some context here" in prompt
        assert "cust-123" in prompt


@pytest.mark.asyncio
async def test_extract_citations():
    """Test extracting citations from response."""
    from src.integrations.llm import ClaudeLLM

    retrieved_docs = [
        {
            "document_id": "doc-001",
            "source_name": "Product Catalog",
            "section": "1.1",
            "relevance_score": 0.92,
        },
        {
            "document_id": "doc-002",
            "source_name": "FAQ",
            "section": "2.3",
            "relevance_score": 0.88,
        },
    ]

    with patch("boto3.client"):
        llm = ClaudeLLM()
        citations = llm._extract_citations(
            response_text="Some response [Source: Product Catalog]",
            retrieved_documents=retrieved_docs,
        )

        assert len(citations) == 2
        assert citations[0]["document_id"] == "doc-001"
        assert citations[0]["source_name"] == "Product Catalog"
        assert citations[1]["document_id"] == "doc-002"


@pytest.mark.asyncio
async def test_get_llm_singleton():
    """Test get_llm returns singleton instance."""
    from src.integrations import llm

    # Reset singleton
    llm._llm_instance = None

    with patch("boto3.client"):
        instance1 = llm.get_llm()
        instance2 = llm.get_llm()

        assert instance1 is instance2
