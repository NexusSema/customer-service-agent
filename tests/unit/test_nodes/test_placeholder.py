"""Placeholder test to verify project structure."""


def test_import_agent_state():
    """Test that agent state module can be imported."""
    from src.agent.state import CustomerServiceState

    # Verify the state class exists and has expected attributes
    assert CustomerServiceState is not None
    assert "customer_id" in CustomerServiceState.__annotations__
    assert "conversation_id" in CustomerServiceState.__annotations__
    assert "query" in CustomerServiceState.__annotations__
