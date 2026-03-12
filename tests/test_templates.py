"""Tests for templates resource"""

import pytest
from unittest.mock import MagicMock
from mcp_dropbox_sign.client import DropboxSignClient


def test_list_templates_success(client, mock_httpx_client):
    """Test successful retrieval of templates"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"templates": []},
        raise_for_status=MagicMock()
    )

    result = client.get("/templates")
    assert "templates" in result


def test_get_template_by_id(client, mock_httpx_client):
    """Test getting a specific template"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"template": {"id": "template123", "name": "NDA"}},
        raise_for_status=MagicMock()
    )

    result = client.get("/templates/template123")
    assert result["template"]["id"] == "template123"


def test_create_template(client, mock_httpx_client):
    """Test creating a new template"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"template": {"id": "new_template", "name": "Contract"}},
        raise_for_status=MagicMock()
    )

    result = client.post("/templates", data={"name": "Contract", "files": []})
    assert result["template"]["name"] == "Contract"


def test_delete_template(client, mock_httpx_client):
    """Test deleting a template"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"success": True},
        raise_for_status=MagicMock()
    )

    result = client.post("/templates/template123/delete", data={})
    assert result["success"] is True


def test_add_template_signer(client, mock_httpx_client):
    """Test adding a signer to a template"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"template": {"id": "template123", "signers": [{"role": "signer"}]}},
        raise_for_status=MagicMock()
    )

    result = client.post("/templates/template123/signers", data={"role": "signer"})
    assert len(result["template"]["signers"]) > 0
