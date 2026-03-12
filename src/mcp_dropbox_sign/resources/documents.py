"""Documents resource for Dropbox Sign MCP"""

from fastmcp import FastMCP
from ..client import DropboxSignClient


def register_tools(mcp: FastMCP, client: DropboxSignClient):
    """Register documents tools"""

    @mcp.tool()
    async def list_documents():
        """List all documents"""
        return client.get("/documents")

    @mcp.tool()
    async def get_document(document_id: str):
        """Get a specific document"""
        return client.get(f"/documents/{document_id}")

    @mcp.tool()
    async def download_document(document_id: str):
        """Download a document"""
        return client.get(f"/documents/{document_id}/download")

    @mcp.tool()
    async def delete_document(document_id: str):
        """Delete a document"""
        return client.post(f"/documents/{document_id}/delete", data={})

    @mcp.tool()
    async def get_document_signatures(document_id: str):
        """Get signatures on a document"""
        return client.get(f"/documents/{document_id}/signatures")
