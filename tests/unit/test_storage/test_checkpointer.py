"""Tests for checkpointer module."""

import os
from unittest.mock import AsyncMock, MagicMock, patch

import pytest

# Set required env vars before importing
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://test.example.com"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql://test:test@localhost/test"


@pytest.mark.asyncio
async def test_get_connection_pool_creates_pool():
    """Test that get_connection_pool creates a connection pool."""
    from src.storage import checkpointer

    # Reset global state
    checkpointer._pool = None

    with patch("asyncpg.create_pool", new_callable=AsyncMock) as mock_create_pool:
        mock_pool = MagicMock()
        mock_create_pool.return_value = mock_pool

        pool = await checkpointer.get_connection_pool()

        assert pool == mock_pool
        mock_create_pool.assert_called_once()
        # Verify pool parameters
        call_kwargs = mock_create_pool.call_args[1]
        assert "min_size" in call_kwargs
        assert "max_size" in call_kwargs


@pytest.mark.asyncio
async def test_get_connection_pool_returns_existing():
    """Test that get_connection_pool returns existing pool."""
    from src.storage import checkpointer

    mock_pool = MagicMock()
    checkpointer._pool = mock_pool

    pool = await checkpointer.get_connection_pool()

    assert pool == mock_pool


@pytest.mark.asyncio
async def test_get_checkpointer_creates_saver():
    """Test that get_checkpointer creates AsyncPostgresSaver."""
    from src.storage import checkpointer

    # Reset global state
    checkpointer._checkpointer = None

    mock_pool = MagicMock()
    mock_saver = MagicMock()
    mock_saver.setup = AsyncMock()

    with (
        patch("src.storage.checkpointer.get_connection_pool", new_callable=AsyncMock) as mock_get_pool,
        patch("src.storage.checkpointer.AsyncPostgresSaver") as mock_saver_class,
    ):
        mock_get_pool.return_value = mock_pool
        mock_saver_class.return_value = mock_saver

        saver = await checkpointer.get_checkpointer()

        assert saver == mock_saver
        mock_saver_class.assert_called_once_with(mock_pool)
        mock_saver.setup.assert_called_once()


@pytest.mark.asyncio
async def test_cleanup_expired_conversations():
    """Test TTL-based cleanup of expired conversations."""
    from src.storage import checkpointer

    mock_conn = MagicMock()
    mock_conn.execute = AsyncMock(return_value="DELETE 5")
    mock_pool = MagicMock()
    mock_pool.acquire = MagicMock()
    mock_pool.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.acquire.return_value.__aexit__ = AsyncMock()

    with patch("src.storage.checkpointer.get_connection_pool", new_callable=AsyncMock) as mock_get_pool:
        mock_get_pool.return_value = mock_pool

        count = await checkpointer.cleanup_expired_conversations(ttl_minutes=30)

        assert count == 5
        mock_conn.execute.assert_called_once()
        # Verify SQL query was called
        call_args = mock_conn.execute.call_args[0]
        assert "DELETE FROM checkpoints" in call_args[0]


@pytest.mark.asyncio
async def test_get_conversation_state_returns_state():
    """Test retrieving conversation state."""
    from src.storage import checkpointer

    mock_checkpoint = {
        "channel_values": {
            "customer_id": "cust-123",
            "conversation_id": "conv-123",
            "query": "test query",
            "intent": "product_inquiry",
        }
    }

    mock_saver = MagicMock()
    mock_saver.aget = AsyncMock(return_value=mock_checkpoint)

    with patch("src.storage.checkpointer.get_checkpointer", new_callable=AsyncMock) as mock_get_saver:
        mock_get_saver.return_value = mock_saver

        state = await checkpointer.get_conversation_state("conv-123")

        assert state is not None
        assert state["customer_id"] == "cust-123"
        assert state["conversation_id"] == "conv-123"
        mock_saver.aget.assert_called_once()


@pytest.mark.asyncio
async def test_get_conversation_state_not_found():
    """Test retrieving non-existent conversation state."""
    from src.storage import checkpointer

    mock_saver = MagicMock()
    mock_saver.aget = AsyncMock(return_value=None)

    with patch("src.storage.checkpointer.get_checkpointer", new_callable=AsyncMock) as mock_get_saver:
        mock_get_saver.return_value = mock_saver

        state = await checkpointer.get_conversation_state("nonexistent-conv")

        assert state is None


@pytest.mark.asyncio
async def test_close_connections():
    """Test closing database connections."""
    from src.storage import checkpointer

    mock_pool = MagicMock()
    mock_pool.close = AsyncMock()
    checkpointer._pool = mock_pool
    checkpointer._checkpointer = MagicMock()

    await checkpointer.close_connections()

    mock_pool.close.assert_called_once()
    assert checkpointer._pool is None
    assert checkpointer._checkpointer is None
