"""FastMCP server for Dropbox Sign MCP"""

from fastmcp import FastMCP
from .client import DropboxSignClient
from .resources import signature_requests, templates, teams, accounts, events, documents, signers, reports

mcp = FastMCP("mcp-dropbox-sign")
client = DropboxSignClient()

# Register resources
signature_requests.register_tools(mcp, client)
templates.register_tools(mcp, client)
teams.register_tools(mcp, client)
accounts.register_tools(mcp, client)
events.register_tools(mcp, client)
documents.register_tools(mcp, client)
signers.register_tools(mcp, client)
reports.register_tools(mcp, client)
# More resources will be registered here...


def app():
    """Entry point for MCP server"""
    return mcp
