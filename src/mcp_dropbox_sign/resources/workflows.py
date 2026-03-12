"""Workflows resource for Dropbox Sign MCP"""

from fastmcp import FastMCP
from ..client import DropboxSignClient


def register_tools(mcp: FastMCP, client: DropboxSignClient):
    """Register workflows tools"""

    @mcp.tool()
    async def list_workflows():
        """List all workflows"""
        return client.get("/workflows")

    @mcp.tool()
    async def get_workflow(workflow_id: str):
        """Get a specific workflow"""
        return client.get(f"/workflows/{workflow_id}")

    @mcp.tool()
    async def create_workflow(data: dict):
        """Create a new workflow"""
        return client.post("/workflows", data=data)

    @mcp.tool()
    async def get_workflow_executions(workflow_id: str):
        """Get executions of a workflow"""
        return client.get(f"/workflows/{workflow_id}/executions")

    @mcp.tool()
    async def trigger_workflow(workflow_id: str, data: dict = None):
        """Trigger a workflow"""
        if data is None:
            data = {}
        return client.post(f"/workflows/{workflow_id}/trigger", data=data)
