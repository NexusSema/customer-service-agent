"""LLM integration - switches between AWS Bedrock and Local Ollama."""

import json
import logging
from typing import Any, Protocol

import boto3  # type: ignore[import-untyped]

from src.config.settings import get_settings

logger = logging.getLogger(__name__)


class LLMInterface(Protocol):
    """Protocol for LLM implementations."""

    async def generate_response(
        self,
        query: str,
        retrieved_documents: list[dict[str, Any]],
        customer_id: str,
        conversation_history: list[dict[str, str]] | None = None,
        customer_context: dict[str, Any] | None = None,
    ) -> dict[str, Any]: ...


class ClaudeLLM:
    """AWS Bedrock Claude LLM for response generation."""

    def __init__(self, model_id: str = "anthropic.claude-3-sonnet-20240229-v1:0"):
        """Initialize Claude LLM.

        Args:
            model_id: Bedrock model ID for Claude
        """
        self.model_id = model_id
        self.bedrock_runtime = boto3.client("bedrock-runtime")
        logger.info(f"Initialized ClaudeLLM with model {model_id}")

    async def generate_response(
        self,
        query: str,
        retrieved_documents: list[dict[str, Any]],
        customer_id: str,
        conversation_history: list[dict[str, str]] | None = None,
        customer_context: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Generate response using Claude with retrieved documents as context.

        Args:
            query: Customer query
            retrieved_documents: Retrieved documents from RAG
            customer_id: Customer identifier
            conversation_history: Optional conversation history
            customer_context: Optional customer context from CRM for personalization

        Returns:
            Dict with response text and extracted citations

        Raises:
            Exception: If LLM call fails
        """
        try:
            # Build context from retrieved documents
            context = self._build_context(retrieved_documents)

            # Build prompt with customer context
            prompt = self._build_prompt(query, context, customer_id, conversation_history, customer_context)

            # Call Claude API
            response_text = await self._call_claude(prompt)

            # Extract citations from response
            citations = self._extract_citations(response_text, retrieved_documents)

            return {
                "response": response_text,
                "citations": citations,
            }

        except Exception as e:
            logger.error(f"Error generating response: {e}")
            raise

    def _build_context(self, retrieved_documents: list[dict[str, Any]]) -> str:
        """Build context string from retrieved documents.

        Args:
            retrieved_documents: List of retrieved document dicts

        Returns:
            Formatted context string
        """
        if not retrieved_documents:
            return "No relevant documents found."

        context_parts = []
        for i, doc in enumerate(retrieved_documents, 1):
            source_name = doc.get("source_name", "Unknown")
            section = doc.get("section", "")
            content = doc.get("content", "")

            context_parts.append(
                f"[Document {i}: {source_name}, Section {section}]\n{content}\n"
            )

        return "\n".join(context_parts)

    def _build_prompt(
        self,
        query: str,
        context: str,
        customer_id: str,
        conversation_history: list[dict[str, str]] | None = None,
        customer_context: dict[str, Any] | None = None,
    ) -> str:
        """Build prompt for Claude.

        Args:
            query: Customer query
            context: Retrieved document context
            customer_id: Customer identifier
            conversation_history: Optional conversation history
            customer_context: Optional customer context for personalization

        Returns:
            Formatted prompt string
        """
        # Build customer context section if available
        customer_info = ""
        if customer_context and not customer_context.get("degraded_mode"):
            profile = customer_context.get("profile", {})
            products = customer_context.get("products", [])

            if profile or products:
                customer_info = "\n\nCustomer Information:\n"
                if profile:
                    name = profile.get("name", "")
                    segment = profile.get("segment", "")
                    if name:
                        customer_info += f"- Name: {name}\n"
                    if segment:
                        customer_info += f"- Segment: {segment}\n"

                if products:
                    customer_info += f"- Products: {', '.join([p.get('name', '') for p in products if p.get('name')])}\n"

                customer_info += "\nUse this information to personalize your response. Reference the customer's specific products when relevant.\n"

        system_prompt = f"""You are a helpful banking customer service agent.
Your role is to answer customer questions accurately using the provided knowledge base documents.

Rules:
1. Answer questions based ONLY on the provided documents. Do not make up information.
2. When making factual claims, cite the source document using the format [Source: Document Name, Section X.Y]
3. If multiple documents are relevant, cite all of them.
4. If the documents don't contain enough information to answer the question, say so clearly.
5. Be concise, professional, and helpful.
6. Customer ID: {customer_id}{customer_info}

Retrieved Documents:
{context}
"""

        # Build conversation history if available
        history_text = ""
        if conversation_history:
            history_parts = []
            for msg in conversation_history:
                role = msg.get("role", "user")
                content = msg.get("content", "")
                history_parts.append(f"{role.capitalize()}: {content}")
            history_text = "\n".join(history_parts) + "\n\n"

        user_prompt = f"{history_text}Customer Question: {query}"

        return f"{system_prompt}\n\n{user_prompt}"

    async def _call_claude(self, prompt: str) -> str:
        """Call Claude API to generate response.

        Args:
            prompt: Full prompt including system and user messages

        Returns:
            Generated response text

        Raises:
            Exception: If API call fails
        """
        # Claude Messages API format
        body = json.dumps({
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 2000,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.7,
        })

        try:
            response = self.bedrock_runtime.invoke_model(
                modelId=self.model_id,
                body=body,
                contentType="application/json",
                accept="application/json",
            )

            response_body = json.loads(response["body"].read())
            response_text: str = response_body["content"][0]["text"]

            logger.info(f"Generated response ({len(response_text)} chars)")

            return response_text

        except Exception as e:
            logger.error(f"Error calling Claude API: {e}")
            raise

    async def classify(self, prompt: str) -> str:
        """Lightweight classification call without document context.

        Args:
            prompt: Classification prompt

        Returns:
            Classification result text
        """
        return await self._call_claude(prompt)

    def _extract_citations(
        self,
        response_text: str,
        retrieved_documents: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        """Extract citation information from response.

        Matches cited documents back to retrieved documents to build citation list.

        Args:
            response_text: Generated response with citations
            retrieved_documents: Original retrieved documents

        Returns:
            List of citation dicts with document_id, section, source_name, relevance_score
        """
        # Build citation list from all retrieved documents
        # In production, this would parse the response to find which documents were actually cited
        # For now, we return all retrieved documents as potential citations
        citations = []

        for doc in retrieved_documents:
            citation = {
                "document_id": doc.get("document_id", ""),
                "section": doc.get("section", ""),
                "source_name": doc.get("source_name", ""),
                "relevance_score": doc.get("relevance_score", 0.0),
            }
            citations.append(citation)

        return citations


# Singleton instance
_llm_instance: LLMInterface | None = None


def get_llm() -> LLMInterface:
    """Get or create the LLM singleton instance (AWS or Local).

    Returns the appropriate LLM implementation based on CS_AGENT_AI_PROVIDER:
    - "aws": AWS Bedrock Claude
    - "local": Local Ollama LLM

    Returns:
        LLM instance (ClaudeLLM or LocalLLM)
    """
    global _llm_instance
    if _llm_instance is None:
        settings = get_settings()

        if settings.ai_provider == "local":
            from src.integrations.local_llm import LocalLLM

            _llm_instance = LocalLLM(
                model_name=settings.local_llm_model,
                ollama_url=settings.ollama_url,
            )
            logger.info(f"Using Local LLM: {settings.local_llm_model}")
        else:
            _llm_instance = ClaudeLLM(model_id=settings.bedrock_model_id)
            logger.info(f"Using AWS Bedrock: {settings.bedrock_model_id}")

    return _llm_instance
