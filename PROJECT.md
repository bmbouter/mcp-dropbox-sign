# MCP Dropbox Sign Server

## Project Setup
- **Repository**: https://github.com/bmbouter/mcp-dropbox-sign
- **Working Directory**: /home/bmbouter/claude/mcp-dropbox-sign
- **Status**: Project folder created, ready for implementation

## Dropbox Sign Credentials (READY)
- **API Key**: Available (created)
- **API App**: Created with Client ID and Client Secret
- **Auth Method**: Will use API key for requests (in Authorization header)

## MCP Server Architecture

### Framework
- **Framework**: FastMCP (modern Python MCP framework)
- **Python Version**: 3.10+
- **Main Structure**: Single entry point with resources organized by domain

### 10 Resource Areas to Implement

1. **Signature Requests** — Create, get, list, cancel, remind
2. **Templates** — List, get details, add/remove members
3. **Teams** — Get info, add/remove members, update
4. **Accounts & OAuth** — Account info, OAuth flow, API key management
5. **Events & Webhooks** — List events, webhook management, subscriptions
6. **Documents** — Get details, download, file management
7. **Users/Signers** — Manage signers, verification, access control
8. **Reports & Analytics** — Usage reports, audit logs, statistics
9. **Bulk Operations** — Batch requests, imports, bulk templates
10. **Workflows/Templates Advanced** — Advanced workflows, conditional signing, dynamic fields

### Project Structure
```
mcp-dropbox-sign/
├── src/
│   └── mcp_dropbox_sign/
│       ├── __init__.py
│       ├── server.py          # Main MCP server entry point
│       ├── client.py           # Dropbox Sign API client wrapper
│       ├── config.py           # Configuration and env vars
│       └── resources/
│           ├── __init__.py
│           ├── signature_requests.py
│           ├── templates.py
│           ├── teams.py
│           ├── accounts.py
│           ├── events.py
│           ├── documents.py
│           ├── signers.py
│           ├── reports.py
│           ├── bulk.py
│           └── workflows.py
├── tests/
│   ├── conftest.py
│   └── test_*.py
├── pyproject.toml
├── README.md
└── .gitignore
```

## Implementation Plan
1. Clone the GitHub repo into the working directory
2. Set up Python environment (venv)
3. Install FastMCP and dependencies
4. Create API client wrapper for Dropbox Sign
5. Implement resources one by one (starting with signature requests)
6. Add comprehensive error handling
7. Create test utilities for development

## Next Steps
1. Clone the repo: `git clone https://github.com/bmbouter/mcp-dropbox-sign.git .`
2. Create venv: `python -m venv venv && source venv/bin/activate`
3. Set up pyproject.toml with FastMCP dependencies
4. Begin implementing resources/signature_requests.py first
5. Create mock Dropbox Sign client for local testing
