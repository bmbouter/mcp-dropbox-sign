# mcp-dropbox-sign Project Context

This file provides context and instructions for all Claude sessions working on this project.

## Overview

**mcp-dropbox-sign** is a Model Context Protocol (MCP) server providing access to the Dropbox Sign API via 10 resource areas using FastMCP. The development uses a Ralph Wiggum autonomous TDD loop with `/loop 5m` for rapid iteration.

## Project Structure

```
mcp-dropbox-sign/
├── .env                                # Credentials (NOT committed; user provides)
├── .env.example                        # Template for .env
├── .venv/                              # Virtual environment (NOT committed)
├── src/mcp_dropbox_sign/
│   ├── __init__.py
│   ├── config.py                       # Load API credentials from .env
│   ├── client.py                       # DropboxSignClient (httpx-based)
│   └── resources/
│       ├── __init__.py                 # Wires up all resources
│       ├── signature_requests.py       # Resource 1
│       ├── templates.py                # Resource 2
│       ├── teams.py                    # Resource 3
│       ├── accounts.py                 # Resource 4
│       ├── events.py                   # Resource 5
│       ├── documents.py                # Resource 6
│       ├── signers.py                  # Resource 7
│       ├── reports.py                  # Resource 8
│       ├── bulk.py                     # Resource 9
│       └── workflows.py                # Resource 10
├── tests/
│   ├── __init__.py                     # Empty; marks tests as package
│   ├── conftest.py                     # Pytest fixtures; mocks httpx layer
│   ├── test_signature_requests.py      # Resource 1 tests
│   ├── test_templates.py               # Resource 2 tests
│   └── ...                             # More test files
├── scripts/
│   ├── verify_api.py                   # One-shot credential check (manual)
│   ├── score.sh                        # Bash scorecard (runs each iteration)
│   └── commit.sh                       # Smart commit (runs each iteration)
├── CLAUDE.md                           # This file (project context)
├── LOOP.md                             # Loop-specific directives
├── pyproject.toml                      # Project metadata
└── README.md
```

## Environment Setup

### 1. Create `.env` File

Copy `.env.example` to `.env` and fill in real credentials:

```bash
cp .env.example .env
# Edit .env with your API key, client ID, and client secret
# Get these from https://app.hellosign.com/api/account/credentials
```

Do NOT commit `.env` — it's in `.gitignore`.

### 2. Create Virtual Environment

```bash
cd /home/bmbouter/claude/mcp-dropbox-sign
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

The `.venv` directory is in `.gitignore`.

### 3. Verify API Connection (Manual Pre-Flight Check)

```bash
source .venv/bin/activate
python scripts/verify_api.py
```

Expected output: `✓ API connection OK — account: <email>`

This script is run **once manually before starting the loop**. It is NOT part of the automated loop.

## API Client Usage

All tests and resource code use `DropboxSignClient` from `src/mcp_dropbox_sign/client.py`:

```python
from mcp_dropbox_sign.client import DropboxSignClient

# In production code:
client = DropboxSignClient()  # Reads API key from config.py
result = client.get("/account")
result = client.post("/signature_requests", data={...})
client.close()

# In tests (conftest.py patches httpx.Client):
# See conftest.py for mocking strategy — tests never call real API
```

## FastMCP Resource Pattern

Each resource module implements:

```python
from fastmcp import FastMCP
from ..client import DropboxSignClient

def register_tools(mcp: FastMCP, client: DropboxSignClient):
    """Register tools for this resource area"""

    @mcp.tool()
    async def get_signature_requests():
        """Describe what this tool does"""
        return client.get("/signature_requests")

    # More tools...
```

The main `server.py` wires up all resources:

```python
from fastmcp import FastMCP
from .client import DropboxSignClient
from .resources import signature_requests, templates, teams, ...

mcp = FastMCP("mcp-dropbox-sign")
client = DropboxSignClient()

signature_requests.register_tools(mcp, client)
templates.register_tools(mcp, client)
# ... etc
```

## Test Commands

### Run all tests
```bash
source .venv/bin/activate
python -m pytest tests/ -v
```

### Run specific test file
```bash
python -m pytest tests/test_signature_requests.py -v
```

### Run with coverage
```bash
python -m pytest tests/ --cov=src/mcp_dropbox_sign --cov-report=term
```

### Run only passing tests (to verify green status)
```bash
python -m pytest tests/ -q
```

## TDD Workflow (Loop Iteration)

Each `/loop 5m` iteration follows these steps (see LOOP.md for details):

1. **Detect next resource** — Read git log for completed `[resource: X]` tags
2. **Bootstrap** (first iteration only) — Create conftest.py, server.py, tests/__init__.py
3. **Write tests FIRST** — Create `tests/test_<resource>.py` with 3+ tests
4. **Confirm RED** — Run pytest, verify all new tests fail before implementation
5. **Implement resource** — Create `src/mcp_dropbox_sign/resources/<resource>.py`
6. **Confirm GREEN** — All tests pass
7. **No regressions** — Full suite passes
8. **Score** — Run `bash scripts/score.sh`
9. **Commit** — Run `bash scripts/commit.sh green <resource_name>`

## How to Interrupt the Loop Safely

When running `/loop`, you can interrupt at any time:

- **Escape key** — Stops current action cleanly; work-in-progress is NOT committed
- **Ctrl+C** — Stops entire `/loop` process; in-progress work is NOT committed
- **Check state** — Run `git log --oneline` to see what was committed
- **Inspect changes** — Run `git diff` to see uncommitted work
- **Manual snapshot** — Run `bash scripts/commit.sh wip` to snapshot before inspecting

## Key Files

- `config.py` — Loads API key from `.env`; raises ValueError if missing (conftest.py patches this)
- `client.py` — DropboxSignClient; all tests mock at httpx layer via conftest.py
- `resources/__init__.py` — Updated each iteration to import and wire up new resource
- `pyproject.toml` — Defines pytest, pytest-cov, pytest-asyncio in dev extras
- `scripts/score.sh` — Measures: Resources Implemented, Tests Written, Tests Passing, Coverage %
- `scripts/commit.sh` — Commits with `[resource: X]` tag for green commits (state detection)

## Ordered Resource List

1. signature_requests
2. templates
3. teams
4. accounts
5. events
6. documents
7. signers
8. reports
9. bulk
10. workflows

## Loop Exit Conditions

The `/loop 5m` process stops when either:
- All 10 resources have a green commit tag in git log, OR
- Elapsed time since first commit > 7200 seconds (2 hours)

## Additional Notes

- Tests mock at the **httpx layer** in conftest.py — real API is never called
- conftest.py also patches `config.py` to avoid ValueError on missing API key during tests
- Each green commit embeds the full scorecard in the message body
- WIP commits have no `[resource: X]` tag and don't count as complete
- Git log is the source of truth for detecting completed resources
