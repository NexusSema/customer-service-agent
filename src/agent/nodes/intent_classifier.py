"""Intent classification node - classify customer query intent."""

import logging

from src.agent.state import CustomerServiceState
from src.integrations.llm import get_llm

logger = logging.getLogger(__name__)


async def classify_intent(state: CustomerServiceState) -> CustomerServiceState:
    """Classify the intent of customer query using LLM.

    Uses LLM to categorize the query into one of:
    - product_inquiry: Questions about banking products/services
    - account_question: Account-specific questions (balance, transactions, etc.)
    - complaint: Customer complaints or issues
    - general_faq: General banking questions

    Args:
        state: Current agent state with customer query

    Returns:
        Updated state with classified intent
    """
    try:
        query = state["query"]

        # Build classification prompt
        prompt = _build_classification_prompt(query)

        # Call LLM for classification
        llm = get_llm()
        response_text = await llm._call_claude(prompt)

        # Parse intent from response
        intent = _parse_intent(response_text)

        logger.info(f"Intent classified: {intent} for query: {query[:50]}...")

        return {**state, "intent": intent}

    except Exception as e:
        logger.error(f"Error in classify_intent: {e}")
        return {**state, "escalated": True, "escalation_reason": f"error:classify_intent:{str(e)}"}


def _build_classification_prompt(query: str) -> str:
    """Build prompt for intent classification.

    Args:
        query: Customer query to classify

    Returns:
        Formatted prompt for LLM
    """
    return f"""Classify the following customer query into ONE of these categories:

1. product_inquiry - Questions about banking products, services, features, or offerings
2. account_question - Questions about specific account details, balances, transactions, or statements
3. complaint - Customer complaints, issues, problems, or negative feedback
4. general_faq - General banking questions, policies, procedures, or how-to questions

Customer Query: "{query}"

Respond with ONLY the category name (e.g., "product_inquiry"). Do not include any explanation or additional text.

Category:"""


def _parse_intent(response_text: str) -> str:
    """Parse intent from LLM response.

    Args:
        response_text: LLM response text

    Returns:
        Intent category (one of: product_inquiry, account_question, complaint, general_faq)
    """
    # Extract intent from response
    intent = response_text.strip().lower()

    # Valid intents
    valid_intents = {
        "product_inquiry",
        "account_question",
        "complaint",
        "general_faq",
    }

    # Check if response contains a valid intent
    for valid_intent in valid_intents:
        if valid_intent in intent:
            return valid_intent

    # Default to general_faq if no match
    logger.warning(f"Could not parse intent from response: {response_text}")
    return "general_faq"
