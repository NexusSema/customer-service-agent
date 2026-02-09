"""PII tokenization node - tokenize PII before LLM processing."""

import logging
import re
from typing import Any

from src.agent.state import CustomerServiceState

logger = logging.getLogger(__name__)

# PII regex patterns
PATTERNS = {
    "email": r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
    "phone": r'\b(?:\+?1[-.]?)?\(?([0-9]{3})\)?[-.]?([0-9]{3})[-.]?([0-9]{4})\b',
    "ssn": r'\b\d{3}-\d{2}-\d{4}\b',
    "account_num": r'\b(?:account|acct)(?:\s+(?:number|num|#))?\s+(?:is\s+)?(\d{6,})\b',
    "credit_card": r'\b\d{4}[\s-]?\d{4}[\s-]?\d{4}[\s-]?\d{4}\b',
}


async def tokenize_pii(state: CustomerServiceState) -> CustomerServiceState:
    """Tokenize PII in query and customer context before LLM processing.

    Detects and replaces PII with deterministic tokens:
    - Emails: [EMAIL_1], [EMAIL_2], ...
    - Phone numbers: [PHONE_1], [PHONE_2], ...
    - SSNs: [SSN_1], [SSN_2], ...
    - Account numbers: [ACCOUNT_NUM_1], [ACCOUNT_NUM_2], ...
    - Credit cards: [CREDIT_CARD_1], [CREDIT_CARD_2], ...

    Args:
        state: Current agent state with query and customer_context

    Returns:
        Updated state with tokenized query and pii_tokens mapping
    """
    try:
        query = state["query"]
        customer_context = state.get("customer_context", {})
        pii_tokens: dict[str, str] = {}

        # Tokenize query
        tokenized_query, pii_tokens = _tokenize_text(query, pii_tokens)

        # Tokenize customer context (profile fields that might contain PII)
        tokenized_context = _tokenize_customer_context(customer_context, pii_tokens)

        logger.info(f"Tokenized {len(pii_tokens)} PII instances in query and context")

        return {
            **state,
            "query": tokenized_query,
            "customer_context": tokenized_context,
            "pii_tokens": pii_tokens,
        }

    except Exception as e:
        logger.error(f"Error in tokenize_pii: {e}")
        return {**state, "escalated": True, "escalation_reason": f"error:tokenize_pii:{str(e)}"}


def _tokenize_text(text: str, pii_tokens: dict[str, str]) -> tuple[str, dict[str, str]]:
    """Tokenize PII in text using regex patterns.

    Args:
        text: Text to tokenize
        pii_tokens: Existing PII token mapping (will be updated)

    Returns:
        Tuple of (tokenized_text, updated_pii_tokens)
    """
    tokenized = text

    for pii_type, pattern in PATTERNS.items():
        matches = list(re.finditer(pattern, tokenized, re.IGNORECASE))

        for i, match in enumerate(matches, start=1):
            original_value = match.group(0)
            token = f"[{pii_type.upper()}_{i}]"

            # Store mapping (token -> original value)
            pii_tokens[token] = original_value

            # Replace in text (only first occurrence to handle duplicates correctly)
            tokenized = tokenized.replace(original_value, token, 1)

    return tokenized, pii_tokens


def _tokenize_customer_context(
    customer_context: dict[str, Any], pii_tokens: dict[str, str]
) -> dict[str, Any]:
    """Tokenize PII in customer context.

    Args:
        customer_context: Customer context from CRM
        pii_tokens: PII token mapping (will be updated)

    Returns:
        Tokenized customer context
    """
    if not customer_context or customer_context.get("degraded_mode"):
        return customer_context

    tokenized_context = customer_context.copy()

    # Tokenize profile fields (email, phone in profile)
    profile = customer_context.get("profile", {})
    if profile:
        tokenized_profile = profile.copy()

        # Tokenize email in profile
        if "email" in tokenized_profile:
            email_text = tokenized_profile["email"]
            tokenized_email, pii_tokens = _tokenize_text(email_text, pii_tokens)
            tokenized_profile["email"] = tokenized_email

        # Tokenize phone in profile
        if "phone" in tokenized_profile:
            phone_text = tokenized_profile["phone"]
            tokenized_phone, pii_tokens = _tokenize_text(phone_text, pii_tokens)
            tokenized_profile["phone"] = tokenized_phone

        tokenized_context["profile"] = tokenized_profile

    return tokenized_context
