"""Tests for LangGraph StateGraph execution."""

import os
from unittest.mock import AsyncMock, patch

import pytest

# Set required env vars before importing graph
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://test.example.com"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql://test:test@localhost/test"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

from src.agent.graph import customer_service_graph
from src.agent.state import CustomerServiceState
from src.storage.vector_store import DocumentResult


@pytest.mark.asyncio
async def test_graph_execution_basic():
    """Test basic graph execution with mock input."""
    # Mock similarity search to return mock documents
    mock_docs = [
        DocumentResult(
            id="doc-001",
            content="Banking product information",
            similarity=0.92,
            metadata={},
            source_document="Product Catalog",
            section="Section 1",
            division="retail",
            document_type="catalog",
        )
    ]

    # Create initial state
    initial_state: CustomerServiceState = {
        "customer_id": "cust-123",
        "conversation_id": "conv-456",
        "query": "What is my account balance?",
        "intent": "",
        "customer_context": {},
        "retrieved_documents": [],
        "response": "",
        "sources": [],
        "confidence": 0.0,
        "pii_tokens": {},
        "escalated": False,
        "escalation_reason": "",
        "audit_entry": {},
    }

    with patch("src.agent.nodes.rag_retriever.similarity_search", new_callable=AsyncMock, return_value=mock_docs):
        # Invoke graph
        result = await customer_service_graph.ainvoke(initial_state)

        # Verify all required fields are populated
        assert result["intent"] == "product_inquiry"
        assert len(result["retrieved_documents"]) > 0
        assert result["response"] != ""
        assert "placeholder" in result["response"].lower()
        assert len(result["sources"]) > 0
        assert result["confidence"] > 0


@pytest.mark.asyncio
async def test_graph_high_confidence_no_escalation():
    """Test that high confidence (0.92 from mock) does not escalate."""
    # Mock similarity search to return high-relevance documents
    mock_docs = [
        DocumentResult(
            id="doc-001",
            content="Savings account information",
            similarity=0.92,
            metadata={},
            source_document="Product Catalog",
            section="Section 1",
            division="retail",
            document_type="catalog",
        )
    ]

    initial_state: CustomerServiceState = {
        "customer_id": "cust-123",
        "conversation_id": "conv-456",
        "query": "Tell me about savings accounts",
        "intent": "",
        "customer_context": {},
        "retrieved_documents": [],
        "response": "",
        "sources": [],
        "confidence": 0.0,
        "pii_tokens": {},
        "escalated": False,
        "escalation_reason": "",
        "audit_entry": {},
    }

    with patch("src.agent.nodes.rag_retriever.similarity_search", new_callable=AsyncMock, return_value=mock_docs):
        result = await customer_service_graph.ainvoke(initial_state)

        # High confidence (0.92 from mock relevance) should not escalate
        assert result["confidence"] >= 0.70
        assert result["escalated"] is False


@pytest.mark.asyncio
async def test_graph_low_confidence_escalation():
    """Test that low confidence triggers escalation."""
    # Mock similarity search to return low-relevance documents
    mock_docs = [
        DocumentResult(
            id="doc-001",
            content="Unrelated content",
            similarity=0.60,  # Low similarity, below threshold
            metadata={},
            source_document="Misc Docs",
            section="Section 1",
            division="retail",
            document_type="other",
        )
    ]

    initial_state: CustomerServiceState = {
        "customer_id": "cust-123",
        "conversation_id": "conv-456",
        "query": "Complex query requiring human",
        "intent": "",
        "customer_context": {},
        "retrieved_documents": [],
        "response": "",
        "sources": [],
        "confidence": 0.0,
        "pii_tokens": {},
        "escalated": False,
        "escalation_reason": "",
        "audit_entry": {},
    }

    with patch("src.agent.nodes.rag_retriever.similarity_search", new_callable=AsyncMock, return_value=mock_docs):
        result = await customer_service_graph.ainvoke(initial_state)

        # Low confidence (0.60) should trigger escalation
        assert result["confidence"] < 0.70
        assert result["escalated"] is True
