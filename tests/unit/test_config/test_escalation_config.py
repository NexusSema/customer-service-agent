"""Tests for escalation configuration."""

import os

import pytest

# Set required env vars before importing
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://test.example.com"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql://test:test@localhost/test"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

from src.config.escalation_config import EscalationConfig


def test_low_confidence_triggers_escalation():
    """Test that low confidence triggers escalation."""
    config = EscalationConfig(confidence_threshold=0.70)

    should_escalate, reason = config.should_escalate(
        confidence=0.65,
        intent="general_faq",
        query="What is my balance?",
        customer_context={},
    )

    assert should_escalate is True
    assert "low_confidence" in reason
    assert "0.65" in reason


def test_high_confidence_no_escalation():
    """Test that high confidence does not trigger escalation."""
    config = EscalationConfig(confidence_threshold=0.70)

    should_escalate, reason = config.should_escalate(
        confidence=0.85,
        intent="general_faq",
        query="What is my balance?",
        customer_context={},
    )

    assert should_escalate is False
    assert reason == ""


def test_complaint_intent_auto_escalates():
    """Test that complaint intent automatically escalates."""
    config = EscalationConfig()

    should_escalate, reason = config.should_escalate(
        confidence=0.95,  # High confidence, but still escalates
        intent="complaint",
        query="I'm very unhappy with the service",
        customer_context={},
    )

    assert should_escalate is True
    assert "auto_escalate_intent" in reason
    assert "complaint" in reason


def test_escalation_keyword_triggers():
    """Test that escalation keywords trigger escalation."""
    config = EscalationConfig()

    should_escalate, reason = config.should_escalate(
        confidence=0.90,
        intent="account_question",
        query="I want to speak to a manager about fraud",
        customer_context={},
    )

    assert should_escalate is True
    assert "escalation_keyword" in reason
    assert "fraud" in reason or "manager" in reason


def test_vip_customer_low_confidence_escalates():
    """Test that VIP customers with moderate-low confidence escalate."""
    config = EscalationConfig()

    customer_context = {
        "profile": {"segment": "premium", "name": "VIP Customer"},
        "products": [],
    }

    should_escalate, reason = config.should_escalate(
        confidence=0.80,  # Below VIP threshold (0.85)
        intent="product_inquiry",
        query="Tell me about investment products",
        customer_context=customer_context,
    )

    assert should_escalate is True
    assert "vip_customer" in reason
    assert "premium" in reason


def test_vip_customer_high_confidence_no_escalation():
    """Test that VIP customers with high confidence don't escalate."""
    config = EscalationConfig()

    customer_context = {
        "profile": {"segment": "premium", "name": "VIP Customer"},
        "products": [],
    }

    should_escalate, reason = config.should_escalate(
        confidence=0.90,  # Above VIP threshold
        intent="product_inquiry",
        query="What are savings account rates?",
        customer_context=customer_context,
    )

    assert should_escalate is False
    assert reason == ""


def test_custom_escalation_keywords():
    """Test custom escalation keywords."""
    config = EscalationConfig(escalation_keywords=["urgent", "emergency"])

    should_escalate, reason = config.should_escalate(
        confidence=0.95,
        intent="general_faq",
        query="This is urgent, I need help now",
        customer_context={},
    )

    assert should_escalate is True
    assert "escalation_keyword" in reason
    assert "urgent" in reason


def test_multiple_triggers_first_wins():
    """Test that when multiple triggers match, first one is returned."""
    config = EscalationConfig()

    should_escalate, reason = config.should_escalate(
        confidence=0.50,  # Low confidence
        intent="complaint",  # Auto-escalate intent
        query="I want to file a lawsuit for fraud",  # Multiple keywords
        customer_context={},
    )

    assert should_escalate is True
    # Should return the first matching trigger (low confidence)
    assert "low_confidence" in reason
