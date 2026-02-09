"""Embedding generation using AWS Bedrock Titan Embed Text v2."""

import json
import logging

import boto3  # type: ignore[import-untyped]

logger = logging.getLogger(__name__)

# Titan Embed Text v2 produces 1024-dimensional embeddings
EMBEDDING_DIMENSION = 1024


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


# Singleton instance
_embeddings_instance: TitanEmbeddings | None = None


def get_embeddings() -> TitanEmbeddings:
    """Get or create the TitanEmbeddings singleton instance.

    Returns:
        TitanEmbeddings instance
    """
    global _embeddings_instance
    if _embeddings_instance is None:
        _embeddings_instance = TitanEmbeddings()
    return _embeddings_instance
