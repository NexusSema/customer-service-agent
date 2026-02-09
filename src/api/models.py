"""Pydantic request/response models - API contracts."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class QueryRequest(BaseModel):
    """Request model for customer query."""

    customer_id: str = Field(..., description="Customer identifier")
    conversation_id: str | None = Field(None, description="Conversation ID for follow-up queries")
    query: str = Field(..., min_length=1, max_length=2000, description="Customer's natural language query")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "customer_id": "cust-123",
                "conversation_id": "conv-456",
                "query": "What is my account balance?",
            }
        }
    )


class Citation(BaseModel):
    """Citation model for source documents."""

    document_id: str = Field(..., description="Unique document identifier")
    section: str = Field(..., description="Section within document")
    source_name: str = Field(..., description="Human-readable source name")
    relevance_score: float = Field(..., ge=0.0, le=1.0, description="Relevance score (0-1)")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "document_id": "doc-001",
                "section": "Section 2.1",
                "source_name": "Product Catalog",
                "relevance_score": 0.92,
            }
        }
    )


class QueryResponse(BaseModel):
    """Response model for agent query results."""

    response: str = Field(..., description="Generated response text")
    sources: list[Citation] = Field(..., description="Source citations")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Response confidence score (0-1)")
    conversation_id: str = Field(..., description="Conversation identifier")
    escalated: bool = Field(..., description="Whether query was escalated to human")
    metadata: dict[str, str | float | int | bool] = Field(
        default_factory=dict, description="Additional response metadata"
    )

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "response": "Your current account balance is $1,234.56.",
                "sources": [
                    {
                        "document_id": "doc-001",
                        "section": "Section 2.1",
                        "source_name": "Account Information",
                        "relevance_score": 0.95,
                    }
                ],
                "confidence": 0.95,
                "conversation_id": "conv-789",
                "escalated": False,
                "metadata": {"intent": "account_inquiry", "response_time_ms": 1850},
            }
        }
    )


class HealthResponse(BaseModel):
    """Health check response."""

    status: str = Field(..., description="Health status")

    model_config = ConfigDict(json_schema_extra={"example": {"status": "healthy"}})


class ConversationStateResponse(BaseModel):
    """Conversation state response."""

    conversation_id: str = Field(..., description="Conversation identifier")
    state: dict[str, Any] = Field(..., description="Current conversation state")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "conversation_id": "conv-123",
                "state": {
                    "customer_id": "cust-123",
                    "conversation_id": "conv-123",
                    "query": "What are the rates?",
                    "intent": "product_inquiry",
                    "response": "Here are the current rates...",
                    "confidence": 0.92,
                    "escalated": False,
                },
            }
        }
    )
