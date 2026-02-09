"""PostgreSQL-backed LangGraph checkpointer with TTL cleanup."""

import asyncio
import logging
from datetime import UTC, datetime, timedelta
from typing import Any

import asyncpg  # type: ignore[import-untyped]
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver

from src.config.settings import get_settings

logger = logging.getLogger(__name__)

# Global connection pool and checkpointer instance
_pool: asyncpg.Pool | None = None
_checkpointer: AsyncPostgresSaver | None = None
_conn_context = None


async def get_connection_pool() -> asyncpg.Pool:
    """Get or create the asyncpg connection pool.

    Returns:
        Connection pool instance
    """
    global _pool
    if _pool is None:
        settings = get_settings()
        _pool = await asyncpg.create_pool(
            settings.database_url,
            min_size=2,
            max_size=10,
            command_timeout=60,
        )
        logger.info("PostgreSQL connection pool created")
    return _pool


async def get_checkpointer() -> AsyncPostgresSaver:
    """Get or create the LangGraph PostgreSQL checkpointer.

    Returns:
        AsyncPostgresSaver instance
    """
    global _checkpointer, _conn_context
    if _checkpointer is None:
        settings = get_settings()
        # Create and enter the context manager, keep it open
        _conn_context = AsyncPostgresSaver.from_conn_string(settings.database_url)
        _checkpointer = await _conn_context.__aenter__()
        await _checkpointer.setup()
        logger.info("LangGraph PostgreSQL checkpointer initialized")
    return _checkpointer


async def cleanup_expired_conversations(ttl_minutes: int = 30) -> int:
    """Clean up expired conversation checkpoints.

    Deletes checkpoints older than TTL threshold.

    Args:
        ttl_minutes: Time-to-live in minutes (default: 30)

    Returns:
        Number of conversations cleaned up
    """
    pool = await get_connection_pool()
    cutoff_time = datetime.now(UTC) - timedelta(minutes=ttl_minutes)

    async with pool.acquire() as conn:
        # Delete old checkpoints from LangGraph checkpoint table
        result = await conn.execute(
            """
            DELETE FROM checkpoints
            WHERE checkpoint->>'ts' < $1
            """,
            cutoff_time.isoformat(),
        )

        # Extract count from result string "DELETE N"
        count = int(result.split()[-1]) if result else 0
        if count > 0:
            logger.info(f"Cleaned up {count} expired conversations (older than {ttl_minutes} minutes)")
        return count


async def start_cleanup_task(interval_minutes: int = 10, ttl_minutes: int = 30) -> None:
    """Start background task to periodically clean up expired conversations.

    Args:
        interval_minutes: How often to run cleanup (default: 10)
        ttl_minutes: TTL threshold for cleanup (default: 30)
    """
    logger.info(f"Starting conversation cleanup task (interval={interval_minutes}m, TTL={ttl_minutes}m)")

    while True:
        try:
            await asyncio.sleep(interval_minutes * 60)
            await cleanup_expired_conversations(ttl_minutes)
        except Exception as e:
            logger.error(f"Error in cleanup task: {e}")
            # Continue running even if cleanup fails


async def get_conversation_state(conversation_id: str) -> dict[str, Any] | None:
    """Retrieve the current state of a conversation.

    Args:
        conversation_id: Conversation identifier

    Returns:
        Conversation state dict or None if not found
    """
    checkpointer = await get_checkpointer()

    try:
        # Get latest checkpoint for this conversation
        config = {"configurable": {"thread_id": conversation_id}}
        checkpoint = await checkpointer.aget(config)  # type: ignore[arg-type]

        if checkpoint is None:
            return None

        # Extract state from checkpoint
        return dict(checkpoint["channel_values"])
    except Exception as e:
        logger.error(f"Error retrieving conversation state for {conversation_id}: {e}")
        return None


async def close_connections() -> None:
    """Close database connections on shutdown."""
    global _pool, _checkpointer, _conn_context
    if _conn_context is not None:
        try:
            await _conn_context.__aexit__(None, None, None)
        except Exception as e:
            logger.error(f"Error closing checkpointer context: {e}")
        _conn_context = None
        _checkpointer = None
    if _pool is not None:
        await _pool.close()
        _pool = None
        logger.info("PostgreSQL connection pool closed")
