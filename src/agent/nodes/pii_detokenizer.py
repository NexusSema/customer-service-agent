"""PII de-tokenization node - restore PII in responses."""

import logging

from src.agent.state import CustomerServiceState

logger = logging.getLogger(__name__)


async def detokenize_pii(state: CustomerServiceState) -> CustomerServiceState:
    """De-tokenize PII in generated response.

    Replaces PII tokens with original values using the pii_tokens mapping.

    Args:
        state: Current agent state with response and pii_tokens

    Returns:
        Updated state with detokenized response
    """
    try:
        response = state["response"]
        pii_tokens = state.get("pii_tokens", {})

        if not pii_tokens:
            # No PII was tokenized, return as-is
            logger.info("No PII tokens to restore")
            return state

        # De-tokenize response by replacing tokens with original values
        detokenized_response = response
        for token, original_value in pii_tokens.items():
            detokenized_response = detokenized_response.replace(token, original_value)

        tokens_restored = len([t for t in pii_tokens if t in response])
        logger.info(f"Restored {tokens_restored}/{len(pii_tokens)} PII tokens in response")

        return {
            **state,
            "response": detokenized_response,
        }

    except Exception as e:
        logger.error(f"Error in detokenize_pii: {e}")
        return {**state, "escalated": True, "escalation_reason": f"error:detokenize_pii:{str(e)}"}
