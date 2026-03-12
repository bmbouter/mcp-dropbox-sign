"""Tests for signers resource"""

import pytest
from unittest.mock import MagicMock
from mcp_dropbox_sign.client import DropboxSignClient


def test_list_signers(client, mock_httpx_client):
    """Test listing signers"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"signers": [{"id": "signer1", "email": "signer@example.com"}]},
        raise_for_status=MagicMock()
    )

    result = client.get("/signers")
    assert len(result["signers"]) > 0


def test_get_signer(client, mock_httpx_client):
    """Test getting a specific signer"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"signer": {"id": "signer1", "email": "signer@example.com", "status": "pending"}},
        raise_for_status=MagicMock()
    )

    result = client.get("/signers/signer1")
    assert result["signer"]["id"] == "signer1"


def test_invite_signer(client, mock_httpx_client):
    """Test inviting a signer"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"signer": {"id": "new_signer", "email": "new@example.com", "status": "invited"}},
        raise_for_status=MagicMock()
    )

    result = client.post("/signers", data={"email": "new@example.com"})
    assert result["signer"]["status"] == "invited"


def test_resend_signer_invite(client, mock_httpx_client):
    """Test resending invitation to signer"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"success": True},
        raise_for_status=MagicMock()
    )

    result = client.post("/signers/signer1/resend", data={})
    assert result["success"] is True


def test_remove_signer(client, mock_httpx_client):
    """Test removing a signer"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"success": True},
        raise_for_status=MagicMock()
    )

    result = client.post("/signers/signer1/delete", data={})
    assert result["success"] is True
