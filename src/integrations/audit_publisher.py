"""Audit event publisher for compliance and decision tracking."""

import json
import logging
from datetime import UTC, datetime
from typing import Any

logger = logging.getLogger(__name__)


class AuditPublisher:
    """Publisher for audit events to support compliance and explainability."""

    def __init__(self, enable_kafka: bool = False):
        """Initialize audit publisher.

        Args:
            enable_kafka: Enable Kafka publishing (production)
        """
        self.enable_kafka = enable_kafka
        logger.info(f"Audit publisher initialized (kafka={'enabled' if enable_kafka else 'disabled'})")

    async def publish_query_event(
        self,
        customer_id: str,
        conversation_id: str,
        query: str,
        intent: str,
    ) -> None:
        """Publish query received event.

        Args:
            customer_id: Customer identifier
            conversation_id: Conversation identifier
            query: Customer query (PII already tokenized)
            intent: Classified intent
        """
        event = {
            "event_type": "query_received",
            "timestamp": datetime.now(UTC).isoformat(),
            "customer_id": customer_id,
            "conversation_id": conversation_id,
            "query": query,
            "intent": intent,
        }
        await self._publish_event(event)

    async def publish_retrieval_event(
        self,
        conversation_id: str,
        query: str,
        documents_retrieved: int,
        avg_relevance: float,
    ) -> None:
        """Publish document retrieval event.

        Args:
            conversation_id: Conversation identifier
            query: Customer query
            documents_retrieved: Number of documents retrieved
            avg_relevance: Average relevance score
        """
        event = {
            "event_type": "documents_retrieved",
            "timestamp": datetime.now(UTC).isoformat(),
            "conversation_id": conversation_id,
            "query": query,
            "documents_retrieved": documents_retrieved,
            "avg_relevance": avg_relevance,
        }
        await self._publish_event(event)

    async def publish_response_event(
        self,
        conversation_id: str,
        response: str,
        sources: list[dict[str, Any]],
        confidence: float,
    ) -> None:
        """Publish response generated event.

        Args:
            conversation_id: Conversation identifier
            response: Generated response (PII tokenized)
            sources: Source documents cited
            confidence: Confidence score
        """
        event = {
            "event_type": "response_generated",
            "timestamp": datetime.now(UTC).isoformat(),
            "conversation_id": conversation_id,
            "response": response,
            "source_count": len(sources),
            "sources": [
                {
                    "document_id": src.get("document_id", ""),
                    "relevance": src.get("relevance_score", 0.0),
                }
                for src in sources
            ],
            "confidence": confidence,
        }
        await self._publish_event(event)

    async def publish_escalation_event(
        self,
        customer_id: str,
        conversation_id: str,
        escalation_reason: str,
        escalation_context: dict[str, Any],
    ) -> None:
        """Publish escalation event for compliance tracking.

        Args:
            customer_id: Customer identifier
            conversation_id: Conversation identifier
            escalation_reason: Reason for escalation
            escalation_context: Full escalation context
        """
        event = {
            "event_type": "escalation",
            "timestamp": datetime.now(UTC).isoformat(),
            "customer_id": customer_id,
            "conversation_id": conversation_id,
            "escalation_reason": escalation_reason,
            "context_fields": list(escalation_context.keys()),
        }
        await self._publish_event(event)

    async def publish_pii_tokenization_event(
        self,
        conversation_id: str,
        pii_types_detected: list[str],
        token_count: int,
    ) -> None:
        """Publish PII tokenization event for compliance.

        Args:
            conversation_id: Conversation identifier
            pii_types_detected: Types of PII detected
            token_count: Number of PII tokens created
        """
        event = {
            "event_type": "pii_tokenized",
            "timestamp": datetime.now(UTC).isoformat(),
            "conversation_id": conversation_id,
            "pii_types": pii_types_detected,
            "token_count": token_count,
        }
        await self._publish_event(event)

    async def _publish_event(self, event: dict[str, Any]) -> None:
        """Publish audit event.

        Args:
            event: Event payload
        """
        # Log all events locally
        logger.info(f"AUDIT: {json.dumps(event)}")

        # Publish to Kafka in production
        if self.enable_kafka:
            # In production: await self.kafka_producer.send("audit-events", event)
            pass


# Singleton instance
_audit_publisher: AuditPublisher | None = None


def get_audit_publisher() -> AuditPublisher:
    """Get or create the AuditPublisher singleton instance.

    Returns:
        AuditPublisher instance
    """
    global _audit_publisher
    if _audit_publisher is None:
        _audit_publisher = AuditPublisher()
    return _audit_publisher
