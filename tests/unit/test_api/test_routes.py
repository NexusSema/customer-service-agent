"""Tests for FastAPI routes."""

import os
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi.testclient import TestClient

# Set required env vars before importing app
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://test.example.com"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql://test:test@localhost/test"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

from src.api.app import app
from src.storage.vector_store import DocumentResult

client = TestClient(app)


@pytest.fixture
def mock_similarity_search():
    """Mock similarity search and LLM to return test documents and responses."""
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

    # Mock LLM response
    mock_llm_result = {
        "response": "Here is the answer based on the retrieved documents.",
        "citations": [
            {
                "document_id": "doc-001",
                "section": "Section 1",
                "source_name": "Product Catalog",
                "relevance_score": 0.92,
            }
        ],
    }

    mock_llm = MagicMock()
    mock_llm.generate_response = AsyncMock(return_value=mock_llm_result)
    mock_llm._call_claude = AsyncMock(return_value="product_inquiry")

    # Mock CRM client
    mock_crm_context = {
        "profile": {"name": "Test Customer", "segment": "Premium"},
        "products": [{"name": "Savings Account", "type": "savings"}],
        "interactions": [],
        "cached": False,
    }
    mock_crm = MagicMock()
    mock_crm.get_customer_context = AsyncMock(return_value=mock_crm_context)

    with (
        patch("src.agent.nodes.rag_retriever.similarity_search", new_callable=AsyncMock, return_value=mock_docs),
        patch("src.agent.nodes.response_generator.get_llm", return_value=mock_llm),
        patch("src.agent.nodes.intent_classifier.get_llm", return_value=mock_llm),
        patch("src.agent.nodes.customer_context.get_crm_client", return_value=mock_crm),
    ):
        yield


def test_query_endpoint_valid_request(mock_similarity_search):
    """Test POST /api/v1/query with valid request returns 200 and proper response."""
    request_data = {
        "customer_id": "cust-123",
        "query": "What is my account balance?",
    }

    response = client.post("/api/v1/query", json=request_data)

    assert response.status_code == 200
    data = response.json()

    # Verify response structure
    assert "response" in data
    assert "sources" in data
    assert "confidence" in data
    assert "conversation_id" in data
    assert "escalated" in data
    assert "metadata" in data

    # Verify data types and values
    assert isinstance(data["response"], str)
    assert len(data["response"]) > 0
    assert isinstance(data["sources"], list)
    assert len(data["sources"]) > 0
    assert isinstance(data["confidence"], float)
    assert 0.0 <= data["confidence"] <= 1.0
    assert isinstance(data["conversation_id"], str)
    assert isinstance(data["escalated"], bool)

    # Verify source structure
    source = data["sources"][0]
    assert "document_id" in source
    assert "section" in source
    assert "source_name" in source
    assert "relevance_score" in source


def test_query_endpoint_invalid_request_empty_query():
    """Test POST /api/v1/query with empty query returns 422 validation error."""
    request_data = {
        "customer_id": "cust-123",
        "query": "",  # Empty query - invalid
    }

    response = client.post("/api/v1/query", json=request_data)

    assert response.status_code == 422  # Validation error
    data = response.json()
    assert "detail" in data


def test_query_endpoint_invalid_request_missing_field():
    """Test POST /api/v1/query with missing required field returns 422."""
    request_data = {
        "query": "What is my balance?",
        # Missing customer_id - required field
    }

    response = client.post("/api/v1/query", json=request_data)

    assert response.status_code == 422
    data = response.json()
    assert "detail" in data


def test_query_endpoint_with_conversation_id(mock_similarity_search):
    """Test POST /api/v1/query with conversation_id preserves it."""
    request_data = {
        "customer_id": "cust-123",
        "conversation_id": "conv-existing-456",
        "query": "Tell me more",
    }

    response = client.post("/api/v1/query", json=request_data)

    assert response.status_code == 200
    data = response.json()
    assert data["conversation_id"] == "conv-existing-456"


def test_health_endpoint():
    """Test GET /health returns 200 and healthy status."""
    response = client.get("/health")

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"


def test_ready_endpoint():
    """Test GET /ready returns 200 and ready status."""
    response = client.get("/ready")

    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ready"


def test_openapi_docs_accessible():
    """Test GET /docs returns 200 (OpenAPI documentation accessible)."""
    response = client.get("/docs")

    assert response.status_code == 200
    # OpenAPI docs should return HTML
    assert "text/html" in response.headers.get("content-type", "")


def test_security_headers_present():
    """Test that security headers are present in responses."""
    response = client.get("/health")

    assert response.status_code == 200

    # Check security headers
    assert "X-Content-Type-Options" in response.headers
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert "X-Frame-Options" in response.headers
    assert response.headers["X-Frame-Options"] == "DENY"
    assert "X-XSS-Protection" in response.headers
    assert "Strict-Transport-Security" in response.headers
    assert "Content-Security-Policy" in response.headers


def test_streaming_endpoint(mock_similarity_search):
    """Test POST /api/v1/query/stream returns SSE stream."""
    request_data = {
        "customer_id": "cust-123",
        "query": "What are savings account rates?",
    }

    # TestClient doesn't support streaming well, so we just verify it returns 200
    # and has the right content type
    with client.stream("POST", "/api/v1/query/stream", json=request_data) as response:
        assert response.status_code == 200
        assert "text/event-stream" in response.headers.get("content-type", "")

        # Read first few events
        events = []
        for line in response.iter_lines():
            if line:
                events.append(line)
            if len(events) >= 5:  # Read first 5 events
                break

        # Verify we got SSE formatted events
        assert len(events) > 0
        # First event should be start event
        assert "data:" in events[0]
