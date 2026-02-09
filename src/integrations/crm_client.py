"""CRM REST API client - customer data retrieval."""

import logging
from datetime import UTC, datetime, timedelta
from typing import Any

import httpx

from src.config.settings import get_settings

logger = logging.getLogger(__name__)


class CRMClient:
    """Client for fetching customer context from CRM REST API."""

    def __init__(
        self,
        base_url: str | None = None,
        timeout_seconds: float = 2.0,
        cache_ttl_minutes: int = 5,
        max_cache_size: int = 1000,
    ):
        """Initialize CRM client.

        Args:
            base_url: CRM API base URL (defaults to settings)
            timeout_seconds: Request timeout in seconds
            cache_ttl_minutes: Cache TTL in minutes
            max_cache_size: Maximum number of cached entries
        """
        self.base_url = base_url or get_settings().crm_base_url
        self.timeout = timeout_seconds
        self.cache_ttl = timedelta(minutes=cache_ttl_minutes)
        self.max_cache_size = max_cache_size

        # In-memory LRU cache with TTL
        self._cache: dict[str, tuple[datetime, dict[str, Any]]] = {}

        logger.info(f"Initialized CRMClient with base_url={self.base_url}, timeout={self.timeout}s")

    async def get_customer_context(self, customer_id: str) -> dict[str, Any]:
        """Fetch customer context from CRM.

        Args:
            customer_id: Customer identifier

        Returns:
            Customer context dict with:
                - profile: Customer profile (name, segment, tenure)
                - products: List of product holdings
                - interactions: Recent interaction history
                - cached: Boolean indicating if data came from cache

        Raises:
            TimeoutError: If request exceeds timeout (caller should handle gracefully)
        """
        # Check cache first
        cached_data = self._get_from_cache(customer_id)
        if cached_data is not None:
            logger.info(f"Cache hit for customer {customer_id}")
            return {**cached_data, "cached": True}

        # Fetch from API
        try:
            context = await self._fetch_from_api(customer_id)
            # Store in cache
            self._put_in_cache(customer_id, context)
            logger.info(f"Fetched customer context for {customer_id} from CRM")
            return {**context, "cached": False}

        except (TimeoutError, httpx.TimeoutException) as e:
            # Re-raise TimeoutError for caller to handle
            logger.warning(f"CRM timeout for customer {customer_id}: {e}")
            raise TimeoutError(f"CRM request timed out after {self.timeout}s") from e

        except Exception as e:
            logger.error(f"Error fetching customer context for {customer_id}: {e}")
            # Return empty context on error (degraded mode)
            return self._empty_context()

    async def _fetch_from_api(self, customer_id: str) -> dict[str, Any]:
        """Fetch customer data from CRM API.

        Args:
            customer_id: Customer identifier

        Returns:
            Customer context dict
        """
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            # Fetch customer profile
            profile_response = await client.get(f"{self.base_url}/customers/{customer_id}")
            profile_response.raise_for_status()
            profile = profile_response.json()

            # Fetch product holdings
            products_response = await client.get(f"{self.base_url}/customers/{customer_id}/products")
            products_response.raise_for_status()
            products = products_response.json()

            # Fetch recent interactions
            interactions_response = await client.get(f"{self.base_url}/customers/{customer_id}/interactions?limit=5")
            interactions_response.raise_for_status()
            interactions = interactions_response.json()

            return {
                "profile": profile,
                "products": products,
                "interactions": interactions,
            }

    def _get_from_cache(self, customer_id: str) -> dict[str, Any] | None:
        """Get customer context from cache if available and not expired.

        Args:
            customer_id: Customer identifier

        Returns:
            Cached context or None if not found/expired
        """
        if customer_id not in self._cache:
            return None

        timestamp, data = self._cache[customer_id]

        # Check if expired
        if datetime.now(UTC) - timestamp > self.cache_ttl:
            # Remove expired entry
            del self._cache[customer_id]
            return None

        return data

    def _put_in_cache(self, customer_id: str, context: dict[str, Any]) -> None:
        """Store customer context in cache with timestamp.

        Args:
            customer_id: Customer identifier
            context: Customer context to cache
        """
        # Evict oldest entry if cache is full
        if len(self._cache) >= self.max_cache_size and customer_id not in self._cache:
            # Remove oldest entry (simple FIFO, not true LRU)
            oldest_key = min(self._cache.keys(), key=lambda k: self._cache[k][0])
            del self._cache[oldest_key]

        self._cache[customer_id] = (datetime.now(UTC), context)

    def _empty_context(self) -> dict[str, Any]:
        """Return empty customer context for degraded mode.

        Returns:
            Empty context dict
        """
        return {
            "profile": {},
            "products": [],
            "interactions": [],
            "cached": False,
        }


# Singleton instance
_crm_client: CRMClient | None = None


def get_crm_client() -> CRMClient:
    """Get or create the CRMClient singleton instance.

    Returns:
        CRMClient instance
    """
    global _crm_client
    if _crm_client is None:
        _crm_client = CRMClient()
    return _crm_client
