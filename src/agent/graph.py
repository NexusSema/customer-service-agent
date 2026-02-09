"""Agent graph definition - StateGraph compilation and routing."""

from langgraph.graph import END, StateGraph

from src.agent.nodes.confidence_evaluator import evaluate_confidence
from src.agent.nodes.escalation_handler import escalate
from src.agent.nodes.intent_classifier import classify_intent
from src.agent.nodes.rag_retriever import retrieve_documents
from src.agent.nodes.response_generator import generate_response
from src.agent.state import CustomerServiceState
from src.config.settings import get_settings


def route_after_confidence(state: CustomerServiceState) -> str:
    """Route based on confidence score.

    Args:
        state: Current agent state with confidence score

    Returns:
        Next node name: END if confidence >= threshold, "escalate" if below threshold
    """
    settings = get_settings()
    threshold = settings.confidence_threshold

    if state["confidence"] >= threshold:
        return END
    else:
        return "escalate"


# Create StateGraph with typed state
graph = StateGraph(CustomerServiceState)

# Add nodes
graph.add_node("classify_intent", classify_intent)
graph.add_node("retrieve_documents", retrieve_documents)
graph.add_node("generate_response", generate_response)
graph.add_node("evaluate_confidence", evaluate_confidence)
graph.add_node("escalate", escalate)

# Add linear flow edges
graph.add_edge("classify_intent", "retrieve_documents")
graph.add_edge("retrieve_documents", "generate_response")
graph.add_edge("generate_response", "evaluate_confidence")

# Add conditional routing after confidence evaluation
graph.add_conditional_edges("evaluate_confidence", route_after_confidence, {"escalate": "escalate", END: END})

# Escalate node goes to END
graph.add_edge("escalate", END)

# Set entry point
graph.set_entry_point("classify_intent")

# Compile the graph
customer_service_graph = graph.compile()
