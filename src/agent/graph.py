"""Agent graph definition - StateGraph compilation and routing."""

from typing import TYPE_CHECKING, Any

from langgraph.graph import END, StateGraph

from src.agent.nodes.confidence_evaluator import evaluate_confidence
from src.agent.nodes.customer_context import fetch_customer_context
from src.agent.nodes.escalation_handler import escalate
from src.agent.nodes.intent_classifier import classify_intent
from src.agent.nodes.pii_detokenizer import detokenize_pii
from src.agent.nodes.pii_tokenizer import tokenize_pii
from src.agent.nodes.rag_retriever import retrieve_documents
from src.agent.nodes.response_generator import generate_response
from src.agent.state import CustomerServiceState
from src.config.escalation_config import get_escalation_config

if TYPE_CHECKING:
    from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver


def route_after_confidence(state: CustomerServiceState) -> str:
    """Route based on escalation rules and confidence score.

    Uses configurable escalation triggers including:
    - Confidence threshold
    - Auto-escalate intents (complaints, legal issues)
    - Escalation keywords (fraud, lawsuit, etc.)
    - VIP customer segments

    Args:
        state: Current agent state with confidence score

    Returns:
        Next node name: END if no escalation needed, "escalate" if triggered
    """
    escalation_config = get_escalation_config()

    # Check all escalation rules
    should_escalate, reason = escalation_config.should_escalate(
        confidence=state["confidence"],
        intent=state.get("intent", ""),
        query=state["query"],
        customer_context=state.get("customer_context", {}),
    )

    if should_escalate:
        # Store escalation reason in state for escalation handler
        state["escalation_reason"] = reason
        return "escalate"
    else:
        return END


def build_graph(checkpointer: "AsyncPostgresSaver | None" = None) -> Any:
    """Build and compile the customer service StateGraph.

    Args:
        checkpointer: Optional AsyncPostgresSaver for conversation persistence

    Returns:
        Compiled StateGraph
    """
    # Create StateGraph with typed state
    graph = StateGraph(CustomerServiceState)

    # Add nodes
    graph.add_node("classify_intent", classify_intent)
    graph.add_node("fetch_customer_context", fetch_customer_context)
    graph.add_node("tokenize_pii", tokenize_pii)
    graph.add_node("retrieve_documents", retrieve_documents)
    graph.add_node("generate_response", generate_response)
    graph.add_node("detokenize_pii", detokenize_pii)
    graph.add_node("evaluate_confidence", evaluate_confidence)
    graph.add_node("escalate", escalate)

    # Add linear flow edges
    graph.add_edge("classify_intent", "fetch_customer_context")
    graph.add_edge("fetch_customer_context", "tokenize_pii")
    graph.add_edge("tokenize_pii", "retrieve_documents")
    graph.add_edge("retrieve_documents", "generate_response")
    graph.add_edge("generate_response", "detokenize_pii")
    graph.add_edge("detokenize_pii", "evaluate_confidence")

    # Add conditional routing after confidence evaluation
    graph.add_conditional_edges("evaluate_confidence", route_after_confidence, {"escalate": "escalate", END: END})

    # Escalate node goes to END
    graph.add_edge("escalate", END)

    # Set entry point
    graph.set_entry_point("classify_intent")

    # Compile with optional checkpointer
    return graph.compile(checkpointer=checkpointer)


# Create default graph without checkpointer (for testing and basic usage)
customer_service_graph = build_graph()
