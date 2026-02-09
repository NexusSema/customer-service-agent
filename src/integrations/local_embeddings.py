"""Local embeddings using sentence-transformers (no API required)."""

import logging
from typing import Any

logger = logging.getLogger(__name__)


class LocalEmbeddings:
    """Local embeddings using sentence-transformers.

    Uses all-MiniLM-L6-v2 model (384 dimensions) which is:
    - Fast (runs on CPU)
    - Small model size (~80MB)
    - Good performance for semantic search

    For better quality (but slower), use:
    - all-mpnet-base-v2 (768 dimensions)
    - BAAI/bge-large-en-v1.5 (1024 dimensions)
    """

    def __init__(self, model_name: str = "all-MiniLM-L6-v2", device: str = "cpu"):
        """Initialize local embeddings model.

        Args:
            model_name: HuggingFace model name
            device: Device to run on ('cpu' or 'cuda')
        """
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError:
            raise ImportError(
                "sentence-transformers not installed. "
                "Install with: uv add sentence-transformers"
            )

        self.model_name = model_name
        self.device = device

        logger.info(f"Loading local embeddings model: {model_name} on {device}")
        self.model = SentenceTransformer(model_name, device=device)
        self.embedding_dimension = self.model.get_sentence_embedding_dimension()

        logger.info(
            f"Local embeddings ready: {model_name} "
            f"({self.embedding_dimension} dimensions)"
        )

    async def embed_query(self, text: str) -> list[float]:
        """Generate embedding for a query string.

        Args:
            text: Text to embed

        Returns:
            Embedding vector as list of floats
        """
        # sentence-transformers is synchronous, but we wrap in async for consistency
        embedding = self.model.encode(text, convert_to_tensor=False)
        return embedding.tolist()

    async def embed_documents(self, texts: list[str]) -> list[list[float]]:
        """Generate embeddings for multiple documents.

        Args:
            texts: List of texts to embed

        Returns:
            List of embedding vectors
        """
        # Batch encoding is more efficient
        embeddings = self.model.encode(
            texts,
            convert_to_tensor=False,
            show_progress_bar=len(texts) > 100,
        )
        return embeddings.tolist()

    def get_embedding_dimension(self) -> int:
        """Get the dimension of embeddings produced by this model.

        Returns:
            Embedding dimension
        """
        return self.embedding_dimension


# Singleton instance
_local_embeddings: LocalEmbeddings | None = None


def get_local_embeddings(
    model_name: str = "all-MiniLM-L6-v2",
    device: str = "cpu",
) -> LocalEmbeddings:
    """Get or create the LocalEmbeddings singleton instance.

    Args:
        model_name: HuggingFace model name
        device: Device to run on

    Returns:
        LocalEmbeddings instance
    """
    global _local_embeddings
    if _local_embeddings is None:
        _local_embeddings = LocalEmbeddings(model_name=model_name, device=device)
    return _local_embeddings
