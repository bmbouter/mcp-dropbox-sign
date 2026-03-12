"""Templates resource for Dropbox Sign MCP"""

from fastmcp import FastMCP
from ..client import DropboxSignClient


def register_tools(mcp: FastMCP, client: DropboxSignClient):
    """Register templates tools"""

    @mcp.tool()
    async def list_templates():
        """List all templates"""
        return client.get("/templates")

    @mcp.tool()
    async def get_template(template_id: str):
        """Get a specific template by ID"""
        return client.get(f"/templates/{template_id}")

    @mcp.tool()
    async def create_template(data: dict):
        """Create a new template"""
        return client.post("/templates", data=data)

    @mcp.tool()
    async def delete_template(template_id: str):
        """Delete a template"""
        return client.post(f"/templates/{template_id}/delete", data={})

    @mcp.tool()
    async def add_template_signer(template_id: str, data: dict):
        """Add a signer to a template"""
        return client.post(f"/templates/{template_id}/signers", data=data)
