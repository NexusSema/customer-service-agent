"""Security middleware and utilities."""

import logging
import os
from collections.abc import Awaitable, Callable
from typing import Any

from fastapi import Header, HTTPException, Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger(__name__)


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """Middleware to add security headers to all responses."""

    async def dispatch(self, request: Request, call_next: Callable[[Request], Awaitable[Response]]) -> Any:
        """Add security headers to response.

        Headers added:
        - X-Content-Type-Options: nosniff (prevent MIME sniffing)
        - X-Frame-Options: DENY (prevent clickjacking)
        - X-XSS-Protection: 1; mode=block (XSS protection)
        - Strict-Transport-Security: force HTTPS (HSTS)
        - Content-Security-Policy: restrict resource loading

        Args:
            request: Incoming request
            call_next: Next middleware/route handler

        Returns:
            Response with security headers
        """
        response = await call_next(request)

        # Security headers
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"

        # HSTS: Force HTTPS for 1 year (31536000 seconds)
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"

        # CSP: Allow Swagger UI and ReDoc to work (relaxed for docs endpoints)
        path = request.url.path
        if path in ["/docs", "/redoc", "/openapi.json"]:
            # Relaxed CSP for API documentation
            csp = (
                "default-src 'self'; "
                "script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; "
                "style-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; "
                "img-src 'self' data: https://fastapi.tiangolo.com; "
                "font-src 'self' https://cdn.jsdelivr.net"
            )
        else:
            # Strict CSP for API endpoints
            csp = "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'"

        response.headers["Content-Security-Policy"] = csp

        return response


# API key validation (simple implementation)
def verify_api_key(x_api_key: str = Header(..., description="API key for authentication")) -> str:
    """Verify API key from request header.

    In production, this would:
    1. Query database for valid API keys
    2. Check expiration and rate limits
    3. Log authentication attempts

    For now, this validates against environment variable.

    Args:
        x_api_key: API key from X-API-Key header

    Returns:
        Validated API key

    Raises:
        HTTPException: If API key is invalid
    """
    # Get valid API keys from environment (comma-separated)
    valid_keys = os.getenv("CS_AGENT_API_KEYS", "").split(",")
    valid_keys = [k.strip() for k in valid_keys if k.strip()]

    # If no keys configured, allow all requests (development mode)
    if not valid_keys:
        logger.warning("No API keys configured - allowing all requests")
        return x_api_key

    if x_api_key not in valid_keys:
        logger.warning(f"Invalid API key attempt: {x_api_key[:8]}...")
        raise HTTPException(status_code=401, detail="Invalid API key")

    return x_api_key


# Division-level access control (already implemented in kb_routes, this is a helper)
def verify_division_access(user_division: str, requested_division: str) -> None:
    """Verify user has access to requested division.

    Args:
        user_division: User's division from header
        requested_division: Division being accessed

    Raises:
        HTTPException: If user doesn't have access to requested division
    """
    if user_division != requested_division:
        raise HTTPException(
            status_code=403,
            detail=f"Access denied: Cannot access division '{requested_division}'",
        )
