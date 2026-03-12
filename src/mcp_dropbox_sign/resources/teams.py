"""Teams resource for Dropbox Sign MCP"""

from fastmcp import FastMCP
from ..client import DropboxSignClient


def register_tools(mcp: FastMCP, client: DropboxSignClient):
    """Register teams tools"""

    @mcp.tool()
    async def get_team_info():
        """Get team information"""
        return client.get("/team")

    @mcp.tool()
    async def list_team_members():
        """List all team members"""
        return client.get("/team/members")

    @mcp.tool()
    async def add_team_member(data: dict):
        """Add a member to the team"""
        return client.post("/team/members", data=data)

    @mcp.tool()
    async def remove_team_member(user_id: str):
        """Remove a member from the team"""
        return client.post(f"/team/members/{user_id}/delete", data={})

    @mcp.tool()
    async def update_team_info(data: dict):
        """Update team information"""
        return client.post("/team", data=data)
