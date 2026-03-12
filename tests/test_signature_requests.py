"""Tests for signature_requests resource"""

import pytest
from unittest.mock import MagicMock
from mcp_dropbox_sign.client import DropboxSignClient


def test_get_signature_requests_success(client, mock_httpx_client):
    """Test successful retrieval of signature requests"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"signature_requests": []},
        raise_for_status=MagicMock()
    )

    result = client.get("/signature_requests")
    assert "signature_requests" in result


def test_get_signature_requests_not_found(client, mock_httpx_client):
    """Test 404 error handling"""
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = Exception("404 Not Found")
    mock_httpx_client.request.return_value = mock_response

    with pytest.raises(Exception, match="404"):
        client.get("/signature_requests/nonexistent")


def test_signature_request_creation(client, mock_httpx_client):
    """Test creating a signature request"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"signature_request": {"id": "12345"}},
        raise_for_status=MagicMock()
    )

    result = client.post("/signature_requests", data={"files": []})
    assert result["signature_request"]["id"] == "12345"


def test_signature_request_update(client, mock_httpx_client):
    """Test updating a signature request"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"signature_request": {"id": "12345", "status": "sent"}},
        raise_for_status=MagicMock()
    )

    result = client.post("/signature_requests/12345/update", data={"status": "sent"})
    assert result["signature_request"]["status"] == "sent"


def test_signature_request_cancel(client, mock_httpx_client):
    """Test canceling a signature request"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"signature_request": {"id": "12345", "status": "canceled"}},
        raise_for_status=MagicMock()
    )

    result = client.post("/signature_requests/12345/cancel", data={})
    assert result["signature_request"]["status"] == "canceled"
