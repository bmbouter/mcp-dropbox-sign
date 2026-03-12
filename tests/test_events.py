"""Tests for events resource"""

import pytest
from unittest.mock import MagicMock
from mcp_dropbox_sign.client import DropboxSignClient


def test_list_events(client, mock_httpx_client):
    """Test listing account events"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"events": [{"type": "signature_request_sent", "created_at": 1234567890}]},
        raise_for_status=MagicMock()
    )

    result = client.get("/events")
    assert len(result["events"]) > 0


def test_list_events_with_pagination(client, mock_httpx_client):
    """Test listing events with pagination"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"events": [], "page_info": {"page": 1, "num_pages": 1}},
        raise_for_status=MagicMock()
    )

    result = client.get("/events?page=1")
    assert "page_info" in result


def test_get_event_details(client, mock_httpx_client):
    """Test getting event details"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"event": {"type": "signature_request_viewed", "event_id": "evt123"}},
        raise_for_status=MagicMock()
    )

    result = client.get("/events/evt123")
    assert result["event"]["event_id"] == "evt123"


def test_get_webhook_events(client, mock_httpx_client):
    """Test getting webhook events"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"webhooks": [{"event_type": "signature_request_signed"}]},
        raise_for_status=MagicMock()
    )

    result = client.get("/webhooks")
    assert len(result["webhooks"]) > 0


def test_create_webhook(client, mock_httpx_client):
    """Test creating a webhook"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"webhook": {"id": "webhook123", "event_types": ["signature_request_signed"]}},
        raise_for_status=MagicMock()
    )

    result = client.post("/webhooks", data={"event_types": ["signature_request_signed"], "url": "https://example.com/hook"})
    assert result["webhook"]["id"] == "webhook123"
