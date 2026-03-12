"""Tests for documents resource"""

import pytest
from unittest.mock import MagicMock
from mcp_dropbox_sign.client import DropboxSignClient


def test_list_documents(client, mock_httpx_client):
    """Test listing documents"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"documents": [{"id": "doc1", "name": "contract.pdf"}]},
        raise_for_status=MagicMock()
    )

    result = client.get("/documents")
    assert len(result["documents"]) > 0


def test_get_document(client, mock_httpx_client):
    """Test getting a specific document"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"document": {"id": "doc1", "name": "contract.pdf", "pages": 5}},
        raise_for_status=MagicMock()
    )

    result = client.get("/documents/doc1")
    assert result["document"]["id"] == "doc1"


def test_download_document(client, mock_httpx_client):
    """Test downloading a document"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"file_url": "https://example.com/doc.pdf"},
        raise_for_status=MagicMock()
    )

    result = client.get("/documents/doc1/download")
    assert "file_url" in result


def test_delete_document(client, mock_httpx_client):
    """Test deleting a document"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"success": True},
        raise_for_status=MagicMock()
    )

    result = client.post("/documents/doc1/delete", data={})
    assert result["success"] is True


def test_get_document_signatures(client, mock_httpx_client):
    """Test getting signatures on a document"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"signatures": [{"signer_id": "user1", "status": "signed"}]},
        raise_for_status=MagicMock()
    )

    result = client.get("/documents/doc1/signatures")
    assert len(result["signatures"]) > 0
