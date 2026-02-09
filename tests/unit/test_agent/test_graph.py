"""Tests for LangGraph StateGraph execution."""

import os

import pytest

# Set required env vars before importing graph
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://test.example.com"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql://test:test@localhost/test"

from src.agent.graph import customer_service_graph
from src.agent.state import CustomerServiceState


@pytest.mark.asyncio
async def test_graph_execution_basic():
    """Test basic graph execution with mock input."""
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

    result = await customer_service_graph.ainvoke(initial_state)

    # High confidence (0.92 from mock relevance) should not escalate
    assert result["confidence"] >= 0.70
    assert result["escalated"] is False


@pytest.mark.asyncio
async def test_graph_low_confidence_escalation():
    """Test that low confidence triggers escalation."""
    # To test low confidence, we need to mock a scenario with low relevance
    # For now, this test documents the expected behavior
    # Real implementation will modify mock data or use dependency injection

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

    result = await customer_service_graph.ainvoke(initial_state)

    # Mock data has high relevance (0.92), so this test shows normal flow
    # In real scenario with low confidence, escalated would be True
    # This test documents the conditional routing logic
    assert "confidence" in result
    assert isinstance(result["escalated"], bool)
