"""Dropbox Sign API Client Wrapper"""

import base64
import httpx
from typing import Any, Dict, Optional
from .config import DROPBOX_SIGN_BASE_URL, require_api_key


class DropboxSignClient:
    """Client for Dropbox Sign API"""

    def __init__(self, api_key: Optional[str] = None, base_url: str = DROPBOX_SIGN_BASE_URL):
        self.api_key = api_key
        self.base_url = base_url
        self.client = httpx.Client(timeout=30.0)

    def _get_auth_header(self) -> str:
        """Generate Basic Auth header from API key"""
        credentials = f"{require_api_key(self.api_key)}:"
        encoded = base64.b64encode(credentials.encode()).decode()
        return f"Basic {encoded}"

    def _request(
        self,
        method: str,
        endpoint: str,
        **kwargs
    ) -> Dict[str, Any]:
        """Make authenticated request to Dropbox Sign API"""
        url = f"{self.base_url}{endpoint}"
        headers = kwargs.pop("headers", {})
        headers["Authorization"] = self._get_auth_header()

        response = self.client.request(method, url, headers=headers, **kwargs)
        response.raise_for_status()
        return response.json()

    def get(self, endpoint: str, **kwargs) -> Dict[str, Any]:
        """GET request"""
        return self._request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs) -> Dict[str, Any]:
        """POST request"""
        return self._request("POST", endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs) -> Dict[str, Any]:
        """PUT request"""
        return self._request("PUT", endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs) -> Dict[str, Any]:
        """DELETE request"""
        return self._request("DELETE", endpoint, **kwargs)

    def close(self):
        """Close the HTTP client"""
        self.client.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()
