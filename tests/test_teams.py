"""Tests for teams resource"""

import pytest
from unittest.mock import MagicMock
from mcp_dropbox_sign.client import DropboxSignClient


def test_get_team_info(client, mock_httpx_client):
    """Test getting team information"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"team": {"id": "team123", "name": "Acme Corp"}},
        raise_for_status=MagicMock()
    )

    result = client.get("/team")
    assert result["team"]["name"] == "Acme Corp"


def test_list_team_members(client, mock_httpx_client):
    """Test listing team members"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"team_members": [{"id": "user1", "email": "user@example.com"}]},
        raise_for_status=MagicMock()
    )

    result = client.get("/team/members")
    assert len(result["team_members"]) > 0


def test_add_team_member(client, mock_httpx_client):
    """Test adding a member to team"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"team_member": {"id": "user2", "email": "newuser@example.com"}},
        raise_for_status=MagicMock()
    )

    result = client.post("/team/members", data={"email": "newuser@example.com"})
    assert result["team_member"]["email"] == "newuser@example.com"


def test_remove_team_member(client, mock_httpx_client):
    """Test removing a member from team"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"success": True},
        raise_for_status=MagicMock()
    )

    result = client.post("/team/members/user1/delete", data={})
    assert result["success"] is True


def test_update_team_info(client, mock_httpx_client):
    """Test updating team information"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"team": {"id": "team123", "name": "New Name"}},
        raise_for_status=MagicMock()
    )

    result = client.post("/team", data={"name": "New Name"})
    assert result["team"]["name"] == "New Name"
