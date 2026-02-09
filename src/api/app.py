"""FastAPI application - HTTP API server."""

import asyncio
import logging
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.kb_routes import kb_router
from src.api.routes import router
from src.api.security import SecurityHeadersMiddleware
from src.storage.checkpointer import close_connections, get_checkpointer, start_cleanup_task

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Application lifespan handler - startup and shutdown."""
    # Startup
    logger.info("Starting Customer Service Agent API...")

    # Initialize checkpointer and setup database
    try:
        checkpointer = await get_checkpointer()
        logger.info("PostgreSQL checkpointer initialized")

        # Rebuild graph with checkpointer
        from src.agent.graph import build_graph
        from src.api import routes

        routes.customer_service_graph = build_graph(checkpointer)
        logger.info("Graph compiled with checkpointer")

        # Start background cleanup task
        cleanup_task = asyncio.create_task(start_cleanup_task(interval_minutes=10, ttl_minutes=30))
        logger.info("Background cleanup task started")
    except Exception as e:
        logger.warning(f"Checkpointer initialization failed: {e}")
        logger.warning("Starting API without checkpointer (queries will fail, but health check will work)")
        # Don't fail startup - allow API to start for testing

    yield

    # Shutdown
    logger.info("Shutting down Customer Service Agent API...")
    cleanup_task.cancel()
    await close_connections()
    logger.info("Shutdown complete")


app = FastAPI(
    title="Customer Service Agent API",
    version="0.1.0",
    description="LangGraph-orchestrated conversational AI agent for banking customer inquiries",
    lifespan=lifespan,
)

# Add CORS middleware (allow all origins for development)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add security headers middleware
app.add_middleware(SecurityHeadersMiddleware)

# Include API routers
app.include_router(router)
app.include_router(kb_router)
