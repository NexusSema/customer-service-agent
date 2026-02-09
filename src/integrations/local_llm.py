"""Local LLM using Ollama (no API required)."""

import json
import logging
from typing import Any

import httpx

logger = logging.getLogger(__name__)


class LocalLLM:
    """Local LLM using Ollama.

    Supports models like:
    - llama3.1:8b (recommended, good balance)
    - llama3.1:70b (best quality, requires more RAM)
    - mistral:7b (faster, good for testing)
    - phi3:mini (very fast, smaller)
    """

    def __init__(
        self,
        model_name: str = "llama3.1:8b",
        ollama_url: str = "http://localhost:11434",
        timeout: float = 60.0,
    ):
        """Initialize local LLM with Ollama.

        Args:
            model_name: Ollama model name
            ollama_url: Ollama API URL
            timeout: Request timeout in seconds
        """
        self.model_name = model_name
        self.ollama_url = ollama_url
        self.timeout = timeout

        logger.info(f"Local LLM initialized: {model_name} at {ollama_url}")

    async def generate_response(
        self,
        query: str,
        retrieved_documents: list[dict[str, Any]],
        customer_id: str,
        conversation_history: list[dict[str, str]] | None = None,
        customer_context: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Generate response using local LLM with retrieved documents.

        Args:
            query: Customer query
            retrieved_documents: Retrieved documents from RAG
            customer_id: Customer identifier
            conversation_history: Optional conversation history
            customer_context: Optional customer context for personalization

        Returns:
            Dict with response text and extracted citations
        """
        try:
            # Build context from retrieved documents
            context = self._build_context(retrieved_documents)

            # Build prompt
            prompt = self._build_prompt(
                query, context, customer_id, conversation_history, customer_context
            )

            # Call Ollama API
            response_text = await self._call_ollama(prompt)

            # Extract citations from response
            citations = self._extract_citations(response_text, retrieved_documents)

            return {
                "response": response_text,
                "citations": citations,
            }

        except Exception as e:
            logger.error(f"Error generating response with local LLM: {e}")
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
        """Build prompt for local LLM.

        Args:
            query: Customer query
            context: Retrieved document context
            customer_id: Customer identifier
            conversation_history: Optional conversation history
            customer_context: Optional customer context

        Returns:
            Formatted prompt string
        """
        # Build customer context section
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

                customer_info += "\nUse this information to personalize your response.\n"

        system_prompt = f"""You are a helpful banking customer service agent.
Your role is to answer customer questions accurately using the provided knowledge base documents.

Rules:
1. Answer questions based ONLY on the provided documents. Do not make up information.
2. When making factual claims, cite the source document using [Source: Document Name].
3. If multiple documents are relevant, cite all of them.
4. If the documents don't contain enough information, say so clearly.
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

        return f"{system_prompt}\n\n{user_prompt}\n\nAssistant:"

    async def _call_ollama(self, prompt: str) -> str:
        """Call Ollama API to generate response.

        Args:
            prompt: Full prompt including system and user messages

        Returns:
            Generated response text
        """
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(
                f"{self.ollama_url}/api/generate",
                json={
                    "model": self.model_name,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "top_p": 0.9,
                        "num_predict": 512,
                    },
                },
            )
            response.raise_for_status()

            result = response.json()
            response_text: str = result.get("response", "")

            logger.info(f"Generated response with {self.model_name} ({len(response_text)} chars)")

            return response_text

    async def classify(self, prompt: str) -> str:
        """Lightweight classification call without document context.

        Args:
            prompt: Classification prompt

        Returns:
            Classification result text
        """
        return await self._call_ollama(prompt)

    def _extract_citations(
        self,
        response_text: str,
        retrieved_documents: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        """Extract citation information from response.

        Args:
            response_text: Generated response with citations
            retrieved_documents: Original retrieved documents

        Returns:
            List of citation dicts
        """
        # Return all retrieved documents as potential citations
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
_local_llm: LocalLLM | None = None


def get_local_llm(
    model_name: str = "llama3.1:8b",
    ollama_url: str = "http://localhost:11434",
) -> LocalLLM:
    """Get or create the LocalLLM singleton instance.

    Args:
        model_name: Ollama model name
        ollama_url: Ollama API URL

    Returns:
        LocalLLM instance
    """
    global _local_llm
    if _local_llm is None:
        _local_llm = LocalLLM(model_name=model_name, ollama_url=ollama_url)
    return _local_llm
