"""Embedding generation - switches between AWS Bedrock and Local sentence-transformers."""

import json
import logging
from typing import Protocol

import boto3  # type: ignore[import-untyped]

from src.config.settings import get_settings

logger = logging.getLogger(__name__)

# Titan Embed Text v2 produces 1024-dimensional embeddings
EMBEDDING_DIMENSION = 1024


class EmbeddingsInterface(Protocol):
    """Protocol for embeddings implementations."""

    async def embed_query(self, text: str) -> list[float]: ...

    async def embed_documents(self, texts: list[str]) -> list[list[float]]: ...


class TitanEmbeddings:
    """AWS Bedrock Titan Embed Text v2 embedding generator."""

    def __init__(self, model_id: str = "amazon.titan-embed-text-v2:0"):
        """Initialize Titan embeddings.

        Args:
            model_id: Bedrock model ID for Titan embeddings
        """
        self.model_id = model_id
        self.bedrock_runtime = boto3.client("bedrock-runtime")
        logger.info(f"Initialized TitanEmbeddings with model {model_id}")

    async def embed_query(self, text: str) -> list[float]:
        """Generate embedding for a query text.

        Args:
            text: Query text to embed

        Returns:
            List of floats representing the embedding vector (1024 dimensions)

        Raises:
            Exception: If embedding generation fails
        """
        try:
            # Bedrock Titan Embed Text v2 request format
            body = json.dumps({"inputText": text})

            response = self.bedrock_runtime.invoke_model(
                modelId=self.model_id,
                body=body,
                contentType="application/json",
                accept="application/json",
            )

            response_body = json.loads(response["body"].read())
            embedding: list[float] = response_body["embedding"]

            if len(embedding) != EMBEDDING_DIMENSION:
                raise ValueError(f"Expected {EMBEDDING_DIMENSION}-dim embedding, got {len(embedding)}")

            return embedding

        except Exception as e:
            logger.error(f"Error generating embedding: {e}")
            raise

    async def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """Generate embeddings for multiple documents.

        Args:
            texts: List of document texts to embed

        Returns:
            List of embedding vectors

        Raises:
            Exception: If embedding generation fails
        """
        embeddings = []
        for text in texts:
            embedding = await self.embed_query(text)
            embeddings.append(embedding)
        return embeddings


def get_embedding_dimension() -> int:
    """Get the embedding dimension for the current provider.

    Returns:
        Embedding dimension (1024 for AWS, 384 for local all-MiniLM-L6-v2)
    """
    settings = get_settings()

    if settings.ai_provider == "local":
        from src.integrations.local_embeddings import LocalEmbeddings

        # Create temporary instance to get dimension
        temp = LocalEmbeddings(model_name=settings.local_embeddings_model)
        return temp.embedding_dimension
    else:
        return EMBEDDING_DIMENSION


# Singleton instance
_embeddings_instance: EmbeddingsInterface | None = None


def get_embeddings() -> EmbeddingsInterface:
    """Get or create the Embeddings singleton instance (AWS or Local).

    Returns the appropriate embeddings implementation based on CS_AGENT_AI_PROVIDER:
    - "aws": AWS Bedrock Titan Embeddings (1024 dimensions)
    - "local": Local sentence-transformers (384 dimensions for all-MiniLM-L6-v2)

    Returns:
        Embeddings instance (TitanEmbeddings or LocalEmbeddings)
    """
    global _embeddings_instance
    if _embeddings_instance is None:
        settings = get_settings()

        if settings.ai_provider == "local":
            from src.integrations.local_embeddings import LocalEmbeddings

            _embeddings_instance = LocalEmbeddings(model_name=settings.local_embeddings_model)
            logger.info(f"Using Local Embeddings: {settings.local_embeddings_model}")
        else:
            _embeddings_instance = TitanEmbeddings()
            logger.info("Using AWS Bedrock Titan Embeddings")

    return _embeddings_instance
