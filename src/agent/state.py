"""Agent state definition - CustomerServiceState TypedDict."""

from typing import Any, TypedDict


class CustomerServiceState(TypedDict):
    """Typed state for Customer Service Agent graph.

    Attributes:
        customer_id: Unique identifier for the customer
        conversation_id: Unique identifier for the conversation session
        query: Customer's natural language query
        intent: Classified intent of the query
        customer_context: CRM data (profile, products, history)
        retrieved_documents: RAG-retrieved document chunks
        response: Generated response text
        sources: Citation objects with document references
        confidence: Response confidence score (0-1)
        pii_tokens: PII token mapping (never sent to LLM)
        escalated: Whether the interaction was escalated to human
        escalation_reason: Reason for escalation if escalated=True
        audit_entry: Complete audit record for compliance logging
    """

    customer_id: str
    conversation_id: str
    query: str
    intent: str
    customer_context: dict[str, Any]
    retrieved_documents: list[dict[str, Any]]
    response: str
    sources: list[dict[str, Any]]
    confidence: float
    pii_tokens: dict[str, str]
    escalated: bool
    escalation_reason: str
    audit_entry: dict[str, Any]
