"""Tests for workflows resource"""

import pytest
from unittest.mock import MagicMock
from mcp_dropbox_sign.client import DropboxSignClient


def test_list_workflows(client, mock_httpx_client):
    """Test listing workflows"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"workflows": [{"id": "wf1", "name": "Approval Process"}]},
        raise_for_status=MagicMock()
    )

    result = client.get("/workflows")
    assert len(result["workflows"]) > 0


def test_get_workflow(client, mock_httpx_client):
    """Test getting a specific workflow"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"workflow": {"id": "wf1", "name": "Approval Process", "steps": 3}},
        raise_for_status=MagicMock()
    )

    result = client.get("/workflows/wf1")
    assert result["workflow"]["id"] == "wf1"


def test_create_workflow(client, mock_httpx_client):
    """Test creating a workflow"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"workflow": {"id": "new_wf", "name": "New Workflow"}},
        raise_for_status=MagicMock()
    )

    result = client.post("/workflows", data={"name": "New Workflow"})
    assert result["workflow"]["name"] == "New Workflow"


def test_get_workflow_executions(client, mock_httpx_client):
    """Test getting workflow executions"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"executions": [{"id": "exec1", "status": "completed"}]},
        raise_for_status=MagicMock()
    )

    result = client.get("/workflows/wf1/executions")
    assert len(result["executions"]) > 0


def test_trigger_workflow(client, mock_httpx_client):
    """Test triggering a workflow"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"execution": {"id": "exec_new", "status": "pending"}},
        raise_for_status=MagicMock()
    )

    result = client.post("/workflows/wf1/trigger", data={})
    assert result["execution"]["status"] == "pending"
