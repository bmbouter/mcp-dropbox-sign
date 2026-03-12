"""Accounts resource for Dropbox Sign MCP"""

from fastmcp import FastMCP
from ..client import DropboxSignClient


def register_tools(mcp: FastMCP, client: DropboxSignClient):
    """Register accounts tools"""

    @mcp.tool()
    async def get_account_info():
        """Get account information"""
        return client.get("/account")

    @mcp.tool()
    async def update_account(data: dict):
        """Update account settings"""
        return client.post("/account", data=data)

    @mcp.tool()
    async def verify_email():
        """Request email verification"""
        return client.post("/account/verify_email", data={})

    @mcp.tool()
    async def create_oauth_token(data: dict):
        """Create OAuth token"""
        return client.post("/oauth/token", data=data)

    @mcp.tool()
    async def list_api_apps():
        """List API applications"""
        return client.get("/api_apps")
