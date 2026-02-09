"""Tests for knowledge base management routes."""

import os
from datetime import UTC, datetime
from unittest.mock import AsyncMock, MagicMock, patch

import pytest
from fastapi.testclient import TestClient

# Set required env vars before importing app
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://test.example.com"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql://test:test@localhost/test"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"

from src.api.app import app

client = TestClient(app)


def test_list_knowledge_bases_success():
    """Test listing knowledge bases for user's division."""
    mock_rows = [
        {
            "division": "retail",
            "doc_count": 10,
            "created_at": datetime.now(UTC),
        }
    ]

    mock_conn = MagicMock()
    mock_conn.fetch = AsyncMock(return_value=mock_rows)
    mock_pool = MagicMock()
    mock_pool.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.acquire.return_value.__aexit__ = AsyncMock()

    with patch("src.api.kb_routes.get_connection_pool", new_callable=AsyncMock, return_value=mock_pool):
        response = client.get("/api/v1/kb", headers={"X-User-Division": "retail"})

        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["division"] == "retail"
        assert data[0]["document_count"] == 10


def test_list_knowledge_bases_access_denied():
    """Test that users cannot access other divisions' KBs."""
    with patch("src.api.kb_routes.get_connection_pool", new_callable=AsyncMock):
        response = client.get(
            "/api/v1/kb?division=corporate",
            headers={"X-User-Division": "retail"},
        )

        assert response.status_code == 403
        assert "Access denied" in response.json()["detail"]


def test_delete_document_success():
    """Test successful document deletion."""
    mock_doc = {
        "id": "doc-123",
        "division": "retail",
        "source_document": "Test Doc",
    }

    mock_conn = MagicMock()
    mock_conn.fetchrow = AsyncMock(return_value=mock_doc)
    mock_conn.execute = AsyncMock(return_value="DELETE 1")
    mock_pool = MagicMock()
    mock_pool.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.acquire.return_value.__aexit__ = AsyncMock()

    with patch("src.api.kb_routes.get_connection_pool", new_callable=AsyncMock, return_value=mock_pool):
        response = client.delete(
            "/api/v1/kb/documents/doc-123",
            headers={"X-User-Division": "retail"},
        )

        assert response.status_code == 200
        assert response.json()["status"] == "success"
        mock_conn.execute.assert_called_once()


def test_delete_document_not_found():
    """Test deleting non-existent document."""
    mock_conn = MagicMock()
    mock_conn.fetchrow = AsyncMock(return_value=None)
    mock_pool = MagicMock()
    mock_pool.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.acquire.return_value.__aexit__ = AsyncMock()

    with patch("src.api.kb_routes.get_connection_pool", new_callable=AsyncMock, return_value=mock_pool):
        response = client.delete(
            "/api/v1/kb/documents/nonexistent",
            headers={"X-User-Division": "retail"},
        )

        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()


def test_delete_document_access_denied():
    """Test that users cannot delete documents from other divisions."""
    mock_doc = {
        "id": "doc-123",
        "division": "corporate",
        "source_document": "Corp Doc",
    }

    mock_conn = MagicMock()
    mock_conn.fetchrow = AsyncMock(return_value=mock_doc)
    mock_conn.execute = AsyncMock()
    mock_pool = MagicMock()
    mock_pool.acquire.return_value.__aenter__ = AsyncMock(return_value=mock_conn)
    mock_pool.acquire.return_value.__aexit__ = AsyncMock()

    with patch("src.api.kb_routes.get_connection_pool", new_callable=AsyncMock, return_value=mock_pool):
        response = client.delete(
            "/api/v1/kb/documents/doc-123",
            headers={"X-User-Division": "retail"},
        )

        assert response.status_code == 403
        assert "Access denied" in response.json()["detail"]
