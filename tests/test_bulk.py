"""Tests for bulk resource"""

import pytest
from unittest.mock import MagicMock
from mcp_dropbox_sign.client import DropboxSignClient


def test_list_bulk_jobs(client, mock_httpx_client):
    """Test listing bulk send jobs"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"bulk_jobs": [{"id": "job1", "status": "completed"}]},
        raise_for_status=MagicMock()
    )

    result = client.get("/bulk_send_jobs")
    assert len(result["bulk_jobs"]) > 0


def test_get_bulk_job(client, mock_httpx_client):
    """Test getting a specific bulk job"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"bulk_job": {"id": "job1", "total_requests": 100, "completed": 95}},
        raise_for_status=MagicMock()
    )

    result = client.get("/bulk_send_jobs/job1")
    assert result["bulk_job"]["id"] == "job1"


def test_create_bulk_send_job(client, mock_httpx_client):
    """Test creating a bulk send job"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"bulk_job": {"id": "new_job", "status": "pending"}},
        raise_for_status=MagicMock()
    )

    result = client.post("/bulk_send_jobs", data={"signatures": []})
    assert result["bulk_job"]["status"] == "pending"


def test_get_bulk_job_batch(client, mock_httpx_client):
    """Test getting a batch from bulk job"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"batch": {"batch_id": "batch1", "requests": []}},
        raise_for_status=MagicMock()
    )

    result = client.get("/bulk_send_jobs/job1/batches/batch1")
    assert result["batch"]["batch_id"] == "batch1"


def test_cancel_bulk_job(client, mock_httpx_client):
    """Test canceling a bulk job"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"success": True},
        raise_for_status=MagicMock()
    )

    result = client.post("/bulk_send_jobs/job1/cancel", data={})
    assert result["success"] is True
