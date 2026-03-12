"""Signers resource for Dropbox Sign MCP"""

from fastmcp import FastMCP
from ..client import DropboxSignClient


def register_tools(mcp: FastMCP, client: DropboxSignClient):
    """Register signers tools"""

    @mcp.tool()
    async def list_signers():
        """List all signers"""
        return client.get("/signers")

    @mcp.tool()
    async def get_signer(signer_id: str):
        """Get a specific signer"""
        return client.get(f"/signers/{signer_id}")

    @mcp.tool()
    async def invite_signer(data: dict):
        """Invite a new signer"""
        return client.post("/signers", data=data)

    @mcp.tool()
    async def resend_signer_invite(signer_id: str):
        """Resend invitation to a signer"""
        return client.post(f"/signers/{signer_id}/resend", data={})

    @mcp.tool()
    async def remove_signer(signer_id: str):
        """Remove a signer"""
        return client.post(f"/signers/{signer_id}/delete", data={})
