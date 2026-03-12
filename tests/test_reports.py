"""Tests for reports resource"""

import pytest
from unittest.mock import MagicMock
from mcp_dropbox_sign.client import DropboxSignClient


def test_list_reports(client, mock_httpx_client):
    """Test listing available reports"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"reports": [{"type": "audit_log", "name": "Audit Log"}]},
        raise_for_status=MagicMock()
    )

    result = client.get("/reports")
    assert len(result["reports"]) > 0


def test_get_audit_log(client, mock_httpx_client):
    """Test getting audit log report"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"audit_log": [{"action": "signature_request_sent", "timestamp": "2024-01-01T00:00:00Z"}]},
        raise_for_status=MagicMock()
    )

    result = client.get("/reports/audit_log")
    assert len(result["audit_log"]) > 0


def test_get_signature_report(client, mock_httpx_client):
    """Test getting signature statistics report"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"statistics": {"total_requests": 42, "signed": 38, "pending": 4}},
        raise_for_status=MagicMock()
    )

    result = client.get("/reports/signatures")
    assert result["statistics"]["total_requests"] == 42


def test_export_report_csv(client, mock_httpx_client):
    """Test exporting report as CSV"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"csv_url": "https://example.com/export.csv"},
        raise_for_status=MagicMock()
    )

    result = client.post("/reports/export", data={"format": "csv"})
    assert "csv_url" in result


def test_get_compliance_report(client, mock_httpx_client):
    """Test getting compliance report"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"compliance": {"encrypted": True, "audit_trail": True}},
        raise_for_status=MagicMock()
    )

    result = client.get("/reports/compliance")
    assert result["compliance"]["encrypted"] is True
