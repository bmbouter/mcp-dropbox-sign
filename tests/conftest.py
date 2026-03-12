"""Pytest fixtures and mocks for MCP Dropbox Sign tests"""

import sys
import os
from unittest.mock import MagicMock, patch
import pytest

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))


@pytest.fixture
def mock_httpx_client():
    """Mock httpx.Client to prevent real API calls"""
    with patch('httpx.Client') as mock_client:
        mock_instance = MagicMock()
        mock_client.return_value = mock_instance

        # Default mock response
        mock_response = MagicMock()
        mock_response.json.return_value = {}
        mock_response.raise_for_status.return_value = None
        mock_instance.request.return_value = mock_response

        yield mock_instance


@pytest.fixture
def mock_config():
    """Patch config.py to avoid ValueError on missing API key"""
    with patch.dict(os.environ, {'DROPBOX_SIGN_API_KEY': 'test-key'}):
        # Reload config to pick up patched environment
        import importlib
        import mcp_dropbox_sign.config as config_module
        importlib.reload(config_module)
        yield
        # Reload again after test (optional cleanup)
        importlib.reload(config_module)


@pytest.fixture
def client(mock_httpx_client, mock_config):
    """DropboxSignClient with mocked httpx layer"""
    from mcp_dropbox_sign.client import DropboxSignClient
    return DropboxSignClient(api_key='test-key')


@pytest.fixture
def mock_mcp():
    """Mock FastMCP instance for tool registration tests"""
    mock = MagicMock()
    mock.tool = MagicMock(return_value=lambda f: f)
    return mock
