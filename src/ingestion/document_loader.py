"""Document loading and ingestion pipeline."""

import logging
from pathlib import Path
from typing import Any

from langchain_community.document_loaders import (
    BSHTMLLoader,
    Docx2txtLoader,
    PyPDFLoader,
    TextLoader,
)
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.integrations.embeddings import get_embeddings
from src.storage.checkpointer import get_connection_pool

logger = logging.getLogger(__name__)

# Supported file formats
SUPPORTED_FORMATS = {".pdf", ".docx", ".html", ".htm", ".txt"}


class DocumentIngestionPipeline:
    """Pipeline for ingesting documents into the knowledge base."""

    def __init__(self, chunk_size: int = 512, chunk_overlap: int = 50):
        """Initialize document ingestion pipeline.

        Args:
            chunk_size: Number of tokens per chunk (default: 512)
            chunk_overlap: Number of overlapping tokens between chunks (default: 50)
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size * 4,  # Approximate: 1 token ≈ 4 characters
            chunk_overlap=chunk_overlap * 4,
            length_function=len,
            is_separator_regex=False,
        )
        self.embeddings = get_embeddings()
        logger.info(f"Initialized ingestion pipeline (chunk_size={chunk_size}, overlap={chunk_overlap})")

    async def ingest_document(
        self,
        file_path: str | Path,
        source_document: str,
        division: str,
        document_type: str,
        metadata: dict[str, Any] | None = None,
        replace_existing: bool = True,
    ) -> dict[str, Any]:
        """Ingest a document into the knowledge base.

        Args:
            file_path: Path to the document file
            source_document: Source document name/identifier
            division: Division/department owning the document
            document_type: Type of document (e.g., "policy", "faq", "catalog")
            metadata: Additional metadata to store with chunks
            replace_existing: If True, delete existing chunks before inserting new ones

        Returns:
            Ingestion result with statistics

        Raises:
            ValueError: If file format is not supported
            Exception: If ingestion fails
        """
        file_path = Path(file_path)

        if file_path.suffix.lower() not in SUPPORTED_FORMATS:
            raise ValueError(
                f"Unsupported file format: {file_path.suffix}. "
                f"Supported formats: {', '.join(SUPPORTED_FORMATS)}"
            )

        logger.info(f"Starting ingestion: {file_path} (source={source_document}, division={division})")

        try:
            # Load document using appropriate loader
            documents = self._load_document(file_path)

            # Split into chunks
            chunks = self.text_splitter.split_documents(documents)

            logger.info(f"Split document into {len(chunks)} chunks")

            # Replace existing chunks if requested
            if replace_existing:
                deleted_count = await self._delete_existing_chunks(source_document)
                logger.info(f"Deleted {deleted_count} existing chunks for {source_document}")

            # Generate embeddings and insert chunks
            inserted_count = await self._insert_chunks(
                chunks=chunks,
                source_document=source_document,
                division=division,
                document_type=document_type,
                base_metadata=metadata or {},
            )

            result = {
                "file_path": str(file_path),
                "source_document": source_document,
                "chunks_processed": len(chunks),
                "chunks_inserted": inserted_count,
                "chunks_deleted": deleted_count if replace_existing else 0,
                "status": "success",
            }

            logger.info(f"Ingestion complete: {inserted_count} chunks inserted")

            return result

        except Exception as e:
            logger.error(f"Error ingesting document {file_path}: {e}")
            raise

    def _load_document(self, file_path: Path) -> list[Any]:
        """Load document using appropriate loader based on file type.

        Args:
            file_path: Path to document file

        Returns:
            List of LangChain Document objects

        Raises:
            Exception: If loading fails
        """
        suffix = file_path.suffix.lower()

        loader: Any
        if suffix == ".pdf":
            loader = PyPDFLoader(str(file_path))
        elif suffix == ".docx":
            loader = Docx2txtLoader(str(file_path))
        elif suffix in {".html", ".htm"}:
            loader = BSHTMLLoader(str(file_path))
        elif suffix == ".txt":
            loader = TextLoader(str(file_path))
        else:
            raise ValueError(f"Unsupported file format: {suffix}")

        documents: list[Any] = loader.load()
        logger.info(f"Loaded {len(documents)} document(s) from {file_path}")

        return documents

    async def _delete_existing_chunks(self, source_document: str) -> int:
        """Delete existing chunks for a source document.

        Args:
            source_document: Source document identifier

        Returns:
            Number of chunks deleted
        """
        pool = await get_connection_pool()

        async with pool.acquire() as conn:
            result = await conn.execute(
                "DELETE FROM documents WHERE source_document = $1",
                source_document,
            )

            # Extract count from result string "DELETE N"
            count = int(result.split()[-1]) if result else 0
            return count

    async def _insert_chunks(
        self,
        chunks: list[Any],
        source_document: str,
        division: str,
        document_type: str,
        base_metadata: dict[str, Any],
    ) -> int:
        """Insert document chunks with embeddings into the database.

        Args:
            chunks: List of LangChain Document chunks
            source_document: Source document identifier
            division: Division/department
            document_type: Document type
            base_metadata: Base metadata to merge with chunk metadata

        Returns:
            Number of chunks inserted
        """
        pool = await get_connection_pool()
        inserted_count = 0

        # Process chunks in batches for efficiency
        batch_size = 10

        for i in range(0, len(chunks), batch_size):
            batch = chunks[i : i + batch_size]

            # Extract text from chunks
            texts = [chunk.page_content for chunk in batch]

            # Generate embeddings for batch
            embeddings = await self.embeddings.embed_documents(texts)

            # Insert each chunk with its embedding
            async with pool.acquire() as conn:
                for chunk, embedding in zip(batch, embeddings, strict=True):
                    # Merge metadata
                    chunk_metadata = {**base_metadata, **chunk.metadata}

                    # Extract section from metadata if available
                    section = chunk_metadata.get("section", chunk_metadata.get("page", ""))

                    await conn.execute(
                        """
                        INSERT INTO documents
                        (content, embedding, metadata, source_document, section, division, document_type)
                        VALUES ($1, $2::vector, $3, $4, $5, $6, $7)
                        """,
                        chunk.page_content,
                        embedding,
                        chunk_metadata,
                        source_document,
                        str(section),
                        division,
                        document_type,
                    )

                    inserted_count += 1

            logger.info(f"Inserted batch {i // batch_size + 1}: {len(batch)} chunks")

        return inserted_count


async def ingest_document_cli(
    file_path: str,
    source_document: str,
    division: str,
    document_type: str,
    chunk_size: int = 512,
    chunk_overlap: int = 50,
) -> None:
    """CLI wrapper for document ingestion.

    Args:
        file_path: Path to the document file
        source_document: Source document name/identifier
        division: Division/department owning the document
        document_type: Type of document
        chunk_size: Number of tokens per chunk (default: 512)
        chunk_overlap: Number of overlapping tokens (default: 50)
    """
    pipeline = DocumentIngestionPipeline(chunk_size=chunk_size, chunk_overlap=chunk_overlap)

    result = await pipeline.ingest_document(
        file_path=file_path,
        source_document=source_document,
        division=division,
        document_type=document_type,
        replace_existing=True,
    )

    print("\nIngestion Complete:")
    print(f"  File: {result['file_path']}")
    print(f"  Source: {result['source_document']}")
    print(f"  Chunks processed: {result['chunks_processed']}")
    print(f"  Chunks inserted: {result['chunks_inserted']}")
    if result['chunks_deleted'] > 0:
        print(f"  Previous chunks deleted: {result['chunks_deleted']}")
    print(f"  Status: {result['status']}")
