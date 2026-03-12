"""Signature Requests resource for Dropbox Sign MCP"""

from fastmcp import FastMCP
from ..client import DropboxSignClient


def register_tools(mcp: FastMCP, client: DropboxSignClient):
    """Register signature_requests tools"""

    @mcp.tool()
    async def list_signature_requests():
        """List all signature requests"""
        return client.get("/signature_requests")

    @mcp.tool()
    async def get_signature_request(signature_request_id: str):
        """Get a specific signature request by ID"""
        return client.get(f"/signature_requests/{signature_request_id}")

    @mcp.tool()
    async def create_signature_request(data: dict):
        """Create a new signature request"""
        return client.post("/signature_requests", data=data)

    @mcp.tool()
    async def update_signature_request(signature_request_id: str, data: dict):
        """Update a signature request"""
        return client.post(f"/signature_requests/{signature_request_id}/update", data=data)

    @mcp.tool()
    async def cancel_signature_request(signature_request_id: str):
        """Cancel a signature request"""
        return client.post(f"/signature_requests/{signature_request_id}/cancel", data={})
