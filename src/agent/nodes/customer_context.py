"""Customer context node - fetch CRM data for personalization."""

import logging

from src.agent.state import CustomerServiceState
from src.integrations.crm_client import get_crm_client

logger = logging.getLogger(__name__)


async def fetch_customer_context(state: CustomerServiceState) -> CustomerServiceState:
    """Fetch customer context from CRM for personalization.

    Args:
        state: Current agent state with customer_id

    Returns:
        Updated state with customer_context populated

    Note:
        - If CRM times out (>2s), proceeds with empty context (degraded mode)
        - Cache hit rate logged for monitoring
        - Customer context includes profile, products, and interaction history
    """
    try:
        customer_id = state["customer_id"]

        # Fetch customer context from CRM (with cache)
        crm_client = get_crm_client()
        customer_context = await crm_client.get_customer_context(customer_id)

        # Log cache performance
        if customer_context.get("cached"):
            logger.info(f"Customer context retrieved from cache for {customer_id}")
        else:
            logger.info(f"Customer context fetched from CRM for {customer_id}")

        # Extract relevant fields for logging
        profile = customer_context.get("profile", {})
        products = customer_context.get("products", [])
        logger.info(
            f"Customer context: segment={profile.get('segment', 'unknown')}, "
            f"products={len(products)}"
        )

        return {**state, "customer_context": customer_context}

    except TimeoutError as e:
        # CRM timeout - proceed with degraded mode
        logger.warning(f"CRM timeout for customer {state['customer_id']}: {e}")
        logger.info("Proceeding with degraded mode (no customer context)")

        # Return empty context
        empty_context = {
            "profile": {},
            "products": [],
            "interactions": [],
            "degraded_mode": True,
        }
        return {**state, "customer_context": empty_context}

    except Exception as e:
        # Unexpected error - log and escalate
        logger.error(f"Error fetching customer context: {e}")
        return {
            **state,
            "escalated": True,
            "escalation_reason": f"error:customer_context:{str(e)}",
        }
