"""Tests for accounts resource"""

import pytest
from unittest.mock import MagicMock
from mcp_dropbox_sign.client import DropboxSignClient


def test_get_account_info(client, mock_httpx_client):
    """Test getting account information"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"account": {"account_id": "acc123", "email": "user@example.com"}},
        raise_for_status=MagicMock()
    )

    result = client.get("/account")
    assert result["account"]["email"] == "user@example.com"


def test_update_account(client, mock_httpx_client):
    """Test updating account settings"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"account": {"account_id": "acc123", "callback_url": "https://example.com/webhook"}},
        raise_for_status=MagicMock()
    )

    result = client.post("/account", data={"callback_url": "https://example.com/webhook"})
    assert result["account"]["callback_url"] == "https://example.com/webhook"


def test_get_account_verify_email(client, mock_httpx_client):
    """Test requesting email verification"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"success": True},
        raise_for_status=MagicMock()
    )

    result = client.post("/account/verify_email", data={})
    assert result["success"] is True


def test_create_oauth_token(client, mock_httpx_client):
    """Test creating OAuth token"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"oauth": {"access_token": "token123", "expires_in": 3600}},
        raise_for_status=MagicMock()
    )

    result = client.post("/oauth/token", data={"grant_type": "client_credentials"})
    assert result["oauth"]["access_token"] == "token123"


def test_list_api_apps(client, mock_httpx_client):
    """Test listing API applications"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"api_apps": [{"client_id": "app1", "name": "My App"}]},
        raise_for_status=MagicMock()
    )

    result = client.get("/api_apps")
    assert len(result["api_apps"]) > 0
