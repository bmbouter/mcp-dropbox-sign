"""Reports resource for Dropbox Sign MCP"""

from fastmcp import FastMCP
from ..client import DropboxSignClient


def register_tools(mcp: FastMCP, client: DropboxSignClient):
    """Register reports tools"""

    @mcp.tool()
    async def list_reports():
        """List available reports"""
        return client.get("/reports")

    @mcp.tool()
    async def get_audit_log():
        """Get audit log report"""
        return client.get("/reports/audit_log")

    @mcp.tool()
    async def get_signature_report():
        """Get signature statistics report"""
        return client.get("/reports/signatures")

    @mcp.tool()
    async def export_report(data: dict):
        """Export report in specified format"""
        return client.post("/reports/export", data=data)

    @mcp.tool()
    async def get_compliance_report():
        """Get compliance report"""
        return client.get("/reports/compliance")
