"""Events resource for Dropbox Sign MCP"""

from fastmcp import FastMCP
from ..client import DropboxSignClient


def register_tools(mcp: FastMCP, client: DropboxSignClient):
    """Register events tools"""

    @mcp.tool()
    async def list_events(page: str = None):
        """List account events"""
        url = "/events"
        if page:
            url += f"?page={page}"
        return client.get(url)

    @mcp.tool()
    async def get_event_details(event_id: str):
        """Get details of a specific event"""
        return client.get(f"/events/{event_id}")

    @mcp.tool()
    async def get_webhook_events():
        """Get webhook events configuration"""
        return client.get("/webhooks")

    @mcp.tool()
    async def create_webhook(data: dict):
        """Create a webhook for events"""
        return client.post("/webhooks", data=data)

    @mcp.tool()
    async def delete_webhook(webhook_id: str):
        """Delete a webhook"""
        return client.post(f"/webhooks/{webhook_id}/delete", data={})
