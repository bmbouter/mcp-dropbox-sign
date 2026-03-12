"""Bulk resource for Dropbox Sign MCP"""

from fastmcp import FastMCP
from ..client import DropboxSignClient


def register_tools(mcp: FastMCP, client: DropboxSignClient):
    """Register bulk tools"""

    @mcp.tool()
    async def list_bulk_jobs():
        """List all bulk send jobs"""
        return client.get("/bulk_send_jobs")

    @mcp.tool()
    async def get_bulk_job(job_id: str):
        """Get a specific bulk job"""
        return client.get(f"/bulk_send_jobs/{job_id}")

    @mcp.tool()
    async def create_bulk_job(data: dict):
        """Create a new bulk send job"""
        return client.post("/bulk_send_jobs", data=data)

    @mcp.tool()
    async def get_bulk_job_batch(job_id: str, batch_id: str):
        """Get a specific batch from a bulk job"""
        return client.get(f"/bulk_send_jobs/{job_id}/batches/{batch_id}")

    @mcp.tool()
    async def cancel_bulk_job(job_id: str):
        """Cancel a bulk job"""
        return client.post(f"/bulk_send_jobs/{job_id}/cancel", data={})
