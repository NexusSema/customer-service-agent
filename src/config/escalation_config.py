"""Escalation configuration and rules."""

import logging
from typing import Any

logger = logging.getLogger(__name__)


class EscalationConfig:
    """Configuration for escalation triggers and rules."""

    def __init__(
        self,
        confidence_threshold: float = 0.70,
        auto_escalate_intents: list[str] | None = None,
        escalation_keywords: list[str] | None = None,
        vip_segments: list[str] | None = None,
    ):
        """Initialize escalation configuration.

        Args:
            confidence_threshold: Confidence below which to escalate
            auto_escalate_intents: Intent types that always escalate
            escalation_keywords: Keywords that trigger escalation
            vip_segments: Customer segments that get priority escalation
        """
        self.confidence_threshold = confidence_threshold

        # Auto-escalate intents (e.g., complaints, legal issues)
        self.auto_escalate_intents = auto_escalate_intents or ["complaint", "legal_issue", "fraud_report"]

        # Keywords that trigger immediate escalation
        self.escalation_keywords = escalation_keywords or [
            "fraud",
            "lawsuit",
            "lawyer",
            "attorney",
            "dispute",
            "complaint",
            "unacceptable",
            "manager",
            "supervisor",
        ]

        # VIP customer segments
        self.vip_segments = vip_segments or ["premium", "platinum", "private_banking"]

    def should_escalate(
        self,
        confidence: float,
        intent: str,
        query: str,
        customer_context: dict[str, Any],
    ) -> tuple[bool, str]:
        """Determine if request should escalate based on configured rules.

        Args:
            confidence: Confidence score
            intent: Classified intent
            query: Customer query
            customer_context: Customer context from CRM

        Returns:
            Tuple of (should_escalate, reason)
        """
        # Rule 1: Low confidence
        if confidence < self.confidence_threshold:
            return True, f"low_confidence:{confidence:.2f}"

        # Rule 2: Auto-escalate intents
        if intent in self.auto_escalate_intents:
            return True, f"auto_escalate_intent:{intent}"

        # Rule 3: Escalation keywords
        query_lower = query.lower()
        for keyword in self.escalation_keywords:
            if keyword in query_lower:
                return True, f"escalation_keyword:{keyword}"

        # Rule 4: VIP customers (priority handling)
        customer_segment = customer_context.get("profile", {}).get("segment", "")
        if customer_segment in self.vip_segments and confidence < 0.85:
            # VIP customers with moderate-low confidence get escalated
            return True, f"vip_customer:{customer_segment},confidence:{confidence:.2f}"

        # No escalation needed
        return False, ""


# Singleton instance
_escalation_config: EscalationConfig | None = None


def get_escalation_config() -> EscalationConfig:
    """Get or create the EscalationConfig singleton instance.

    Returns:
        EscalationConfig instance
    """
    global _escalation_config
    if _escalation_config is None:
        _escalation_config = EscalationConfig()
    return _escalation_config
