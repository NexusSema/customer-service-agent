"""Knowledge base management API routes."""

import logging
from datetime import UTC, datetime

from fastapi import APIRouter, HTTPException, Header
from pydantic import BaseModel, Field

from src.storage.checkpointer import get_connection_pool

logger = logging.getLogger(__name__)

kb_router = APIRouter(prefix="/api/v1/kb", tags=["knowledge-base"])


class KnowledgeBaseResponse(BaseModel):
    """Knowledge base response model."""

    id: str = Field(..., description="Knowledge base UUID")
    name: str = Field(..., description="Knowledge base name")
    division: str = Field(..., description="Division owning this KB")
    description: str = Field(..., description="KB description")
    document_count: int = Field(..., description="Number of documents")
    created_at: str = Field(..., description="Creation timestamp")


@kb_router.get("", response_model=list[KnowledgeBaseResponse])
async def list_knowledge_bases(
    division: str | None = None,
    x_user_division: str = Header(..., description="User's division for access control"),
) -> list[KnowledgeBaseResponse]:
    """List knowledge bases accessible to the user.

    Args:
        division: Optional filter by division
        x_user_division: User's division from header (for access control)

    Returns:
        List of accessible knowledge bases
    """
    pool = await get_connection_pool()

    # Build filter - users can only see their own division's KBs
    filter_division = division or x_user_division

    if filter_division != x_user_division:
        raise HTTPException(
            status_code=403,
            detail=f"Access denied: Cannot access division '{filter_division}' knowledge bases",
        )

    async with pool.acquire() as conn:
        rows = await conn.fetch(
            """
            SELECT
                division,
                COUNT(DISTINCT id) as doc_count,
                MIN(created_at) as created_at
            FROM documents
            WHERE division = $1
            GROUP BY division
            """,
            filter_division,
        )

        kbs = [
            KnowledgeBaseResponse(
                id=f"kb-{row['division']}",
                name=f"{row['division'].title()} Knowledge Base",
                division=row["division"],
                description=f"Knowledge base for {row['division']} division",
                document_count=row["doc_count"],
                created_at=row["created_at"].isoformat(),
            )
            for row in rows
        ]

        return kbs


@kb_router.delete("/documents/{document_id}")
async def delete_document(
    document_id: str,
    x_user_division: str = Header(..., description="User's division for access control"),
) -> dict[str, str]:
    """Delete a document from the knowledge base.

    Args:
        document_id: Document UUID to delete
        x_user_division: User's division (for access control)

    Returns:
        Success message

    Raises:
        HTTPException: If document not found or access denied
    """
    pool = await get_connection_pool()

    async with pool.acquire() as conn:
        # Check document exists and division matches
        doc = await conn.fetchrow(
            "SELECT id, division, source_document FROM documents WHERE id::text = $1",
            document_id,
        )

        if not doc:
            raise HTTPException(status_code=404, detail="Document not found")

        if doc["division"] != x_user_division:
            raise HTTPException(status_code=403, detail="Access denied: Document belongs to different division")

        # Delete document
        result = await conn.execute("DELETE FROM documents WHERE id::text = $1", document_id)

        # Log audit trail
        await _log_audit(
            conn=conn,
            operation="delete_document",
            division=x_user_division,
            details={"document_id": document_id, "source_document": doc["source_document"]},
        )

        logger.info(f"Deleted document {document_id} from division {x_user_division}")

        return {"status": "success", "message": f"Document {document_id} deleted"}


async def _log_audit(conn: any, operation: str, division: str, details: dict[str, any]) -> None:
    """Log audit trail for KB operations.

    Args:
        conn: Database connection
        operation: Operation type (e.g., "delete_document", "update_document")
        division: Division performing the operation
        details: Operation details
    """
    timestamp = datetime.now(UTC)

    # Simple audit log table (would need schema migration)
    # For now, just log to application logs
    logger.info(
        f"AUDIT: operation={operation}, division={division}, "
        f"timestamp={timestamp.isoformat()}, details={details}"
    )

    # In production, insert into audit_log table:
    # await conn.execute(
    #     "INSERT INTO audit_log (operation, division, timestamp, details) VALUES ($1, $2, $3, $4)",
    #     operation, division, timestamp, details
    # )
