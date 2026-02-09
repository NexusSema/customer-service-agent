"""Tests for PII tokenization and de-tokenization nodes."""

import os

import pytest

# Set required env vars before importing
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://test.example.com"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql://test:test@localhost/test"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

from src.agent.nodes.pii_detokenizer import detokenize_pii
from src.agent.nodes.pii_tokenizer import tokenize_pii
from src.agent.state import CustomerServiceState


@pytest.mark.asyncio
async def test_tokenize_email():
    """Test tokenization of email addresses."""
    state: CustomerServiceState = {
        "customer_id": "cust-123",
        "conversation_id": "conv-456",
        "query": "My email is john.doe@example.com",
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

    result = await tokenize_pii(state)

    assert "[EMAIL_1]" in result["query"]
    assert "john.doe@example.com" not in result["query"]
    assert result["pii_tokens"]["[EMAIL_1]"] == "john.doe@example.com"


@pytest.mark.asyncio
async def test_tokenize_phone():
    """Test tokenization of phone numbers."""
    state: CustomerServiceState = {
        "customer_id": "cust-123",
        "conversation_id": "conv-456",
        "query": "Call me at 555-123-4567",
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

    result = await tokenize_pii(state)

    assert "[PHONE_1]" in result["query"]
    assert "555-123-4567" not in result["query"]
    assert result["pii_tokens"]["[PHONE_1]"] == "555-123-4567"


@pytest.mark.asyncio
async def test_tokenize_account_number():
    """Test tokenization of account numbers."""
    state: CustomerServiceState = {
        "customer_id": "cust-123",
        "conversation_id": "conv-456",
        "query": "My account number is 123456789",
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

    result = await tokenize_pii(state)

    assert "[ACCOUNT_NUM_1]" in result["query"]
    assert "123456789" not in result["query"]
    assert result["pii_tokens"]["[ACCOUNT_NUM_1]"] == "account number is 123456789"


@pytest.mark.asyncio
async def test_tokenize_multiple_pii():
    """Test tokenization of multiple PII types."""
    state: CustomerServiceState = {
        "customer_id": "cust-123",
        "conversation_id": "conv-456",
        "query": "Email me at jane@test.com or call 555-999-8888 about account 987654321",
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

    result = await tokenize_pii(state)

    assert "[EMAIL_1]" in result["query"]
    assert "[PHONE_1]" in result["query"]
    assert "[ACCOUNT_NUM_1]" in result["query"]
    assert "jane@test.com" not in result["query"]
    assert len(result["pii_tokens"]) == 3


@pytest.mark.asyncio
async def test_detokenize_pii():
    """Test de-tokenization of PII in response."""
    state: CustomerServiceState = {
        "customer_id": "cust-123",
        "conversation_id": "conv-456",
        "query": "What's my email?",
        "intent": "",
        "customer_context": {},
        "retrieved_documents": [],
        "response": "Your email is [EMAIL_1] and phone is [PHONE_1]",
        "sources": [],
        "confidence": 0.9,
        "pii_tokens": {
            "[EMAIL_1]": "john@example.com",
            "[PHONE_1]": "555-123-4567",
        },
        "escalated": False,
        "escalation_reason": "",
        "audit_entry": {},
    }

    result = await detokenize_pii(state)

    assert "[EMAIL_1]" not in result["response"]
    assert "[PHONE_1]" not in result["response"]
    assert "john@example.com" in result["response"]
    assert "555-123-4567" in result["response"]


@pytest.mark.asyncio
async def test_detokenize_no_tokens():
    """Test de-tokenization when no PII tokens exist."""
    state: CustomerServiceState = {
        "customer_id": "cust-123",
        "conversation_id": "conv-456",
        "query": "What's my balance?",
        "intent": "",
        "customer_context": {},
        "retrieved_documents": [],
        "response": "Your balance is $1000",
        "sources": [],
        "confidence": 0.9,
        "pii_tokens": {},
        "escalated": False,
        "escalation_reason": "",
        "audit_entry": {},
    }

    result = await detokenize_pii(state)

    # Response should remain unchanged
    assert result["response"] == "Your balance is $1000"


@pytest.mark.asyncio
async def test_tokenize_customer_context_email():
    """Test tokenization of email in customer context."""
    state: CustomerServiceState = {
        "customer_id": "cust-123",
        "conversation_id": "conv-456",
        "query": "What's my email?",
        "intent": "",
        "customer_context": {
            "profile": {"email": "customer@bank.com", "name": "Test User"},
            "products": [],
            "interactions": [],
        },
        "retrieved_documents": [],
        "response": "",
        "sources": [],
        "confidence": 0.0,
        "pii_tokens": {},
        "escalated": False,
        "escalation_reason": "",
        "audit_entry": {},
    }

    result = await tokenize_pii(state)

    profile = result["customer_context"]["profile"]
    assert "[EMAIL_1]" in profile["email"]
    assert "customer@bank.com" not in profile["email"]
    assert result["pii_tokens"]["[EMAIL_1]"] == "customer@bank.com"
