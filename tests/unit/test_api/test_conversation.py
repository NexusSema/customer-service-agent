"""Tests for conversation state persistence."""

import os
from unittest.mock import AsyncMock, patch

import pytest
from fastapi.testclient import TestClient

# Set required env vars before importing app
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://test.example.com"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql://test:test@localhost/test"

from src.api.app import app

client = TestClient(app)


@pytest.mark.asyncio
async def test_conversation_state_get_endpoint():
    """Test GET /api/v1/conversation/{id} returns conversation state."""
    # Mock get_conversation_state to return test data
    mock_state = {
        "customer_id": "cust-123",
        "conversation_id": "conv-test-123",
        "query": "What are the rates?",
        "intent": "product_inquiry",
        "response": "Here are the current rates...",
        "confidence": 0.92,
        "escalated": False,
    }

    with patch("src.api.routes.get_conversation_state", new_callable=AsyncMock) as mock_get:
        mock_get.return_value = mock_state

        response = client.get("/api/v1/conversation/conv-test-123")

        assert response.status_code == 200
        data = response.json()
        assert data["conversation_id"] == "conv-test-123"
        assert data["state"] == mock_state
        mock_get.assert_called_once_with("conv-test-123")


@pytest.mark.asyncio
async def test_conversation_state_not_found():
    """Test GET /api/v1/conversation/{id} returns 404 when conversation not found."""
    with patch("src.api.routes.get_conversation_state", new_callable=AsyncMock) as mock_get:
        mock_get.return_value = None

        response = client.get("/api/v1/conversation/nonexistent-conv")

        assert response.status_code == 404
        data = response.json()
        assert "not found" in data["detail"].lower()


@pytest.mark.asyncio
async def test_multi_turn_conversation_preserves_id():
    """Test that follow-up queries use the same conversation_id."""
    conversation_id = "conv-multi-turn-123"

    # First message
    request_data_1 = {
        "customer_id": "cust-123",
        "conversation_id": conversation_id,
        "query": "What are savings account rates?",
    }

    response_1 = client.post("/api/v1/query", json=request_data_1)
    assert response_1.status_code == 200
    data_1 = response_1.json()
    assert data_1["conversation_id"] == conversation_id

    # Follow-up message with same conversation_id
    request_data_2 = {
        "customer_id": "cust-123",
        "conversation_id": conversation_id,
        "query": "What about checking accounts?",
    }

    response_2 = client.post("/api/v1/query", json=request_data_2)
    assert response_2.status_code == 200
    data_2 = response_2.json()
    assert data_2["conversation_id"] == conversation_id


@pytest.mark.asyncio
async def test_new_conversation_generates_id():
    """Test that new conversations without conversation_id get one generated."""
    request_data = {
        "customer_id": "cust-123",
        "query": "What are the rates?",
        # No conversation_id provided
    }

    response = client.post("/api/v1/query", json=request_data)
    assert response.status_code == 200
    data = response.json()

    # Should have generated a conversation_id
    assert "conversation_id" in data
    assert len(data["conversation_id"]) > 0
    # Should be a UUID format
    assert "-" in data["conversation_id"]
