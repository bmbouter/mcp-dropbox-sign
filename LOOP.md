# LOOP.md — Ralph Wiggum TDD Loop Directives

This file specifies the exact steps Claude executes in each `/loop 5m` iteration.

## Pre-Loop Checklist

Before running `/loop`, verify:

- [ ] `.env` exists and contains real credentials
- [ ] `.venv` exists at `/home/bmbouter/claude/mcp-dropbox-sign/.venv`
- [ ] `python -m venv .venv && source .venv/bin/activate && pip install -e ".[dev]"` has been run
- [ ] `python scripts/verify_api.py` returned `✓ API connection OK`

## Iteration Steps (5-minute cycle)

### Step 1: Activate venv and prepare environment

```bash
cd /home/bmbouter/claude/mcp-dropbox-sign
source .venv/bin/activate
```

**Why**: All `python` invocations must run inside the activated venv.

### Step 2: Detect next unimplemented resource

Run:
```bash
git log --oneline | grep '\[resource:'
```

Cross-reference output against the Ordered Resource List below. Find the first resource without a `[resource: X]` tag. That is the **next resource to implement**.

If all 10 resources have been completed, exit the loop.

**Ordered Resource List:**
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

**State Detection Example:**
- Git log shows: `[resource: signature_requests]`, `[resource: templates]`, `[resource: teams]`
- Next resource: `accounts` (item 4)

**WIP Commits:** A WIP commit has no `[resource: X]` tag, so a partially-done resource correctly identifies as "not done".

### Step 3: Bootstrap (first iteration only)

If this is iteration #1, create these files if missing:

#### 3a: `tests/__init__.py` (empty file)
```bash
touch tests/__init__.py
```

#### 3b: `tests/conftest.py` (pytest fixtures and mocks)

Create at `/home/bmbouter/claude/mcp-dropbox-sign/tests/conftest.py`:

```python
"""Pytest fixtures and mocks for MCP Dropbox Sign tests"""

import sys
import os
from unittest.mock import MagicMock, patch
import pytest

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))


@pytest.fixture
def mock_httpx_client():
    """Mock httpx.Client to prevent real API calls"""
    with patch('httpx.Client') as mock_client:
        mock_instance = MagicMock()
        mock_client.return_value = mock_instance

        # Default mock response
        mock_response = MagicMock()
        mock_response.json.return_value = {}
        mock_response.raise_for_status.return_value = None
        mock_instance.request.return_value = mock_response

        yield mock_instance


@pytest.fixture
def mock_config():
    """Patch config.py to avoid ValueError on missing API key"""
    with patch.dict(os.environ, {'DROPBOX_SIGN_API_KEY': 'test-key'}):
        # Reload config to pick up patched environment
        import importlib
        import mcp_dropbox_sign.config as config_module
        importlib.reload(config_module)
        yield
        # Reload again after test (optional cleanup)
        importlib.reload(config_module)


@pytest.fixture
def client(mock_httpx_client, mock_config):
    """DropboxSignClient with mocked httpx layer"""
    from mcp_dropbox_sign.client import DropboxSignClient
    return DropboxSignClient(api_key='test-key')


@pytest.fixture
def mock_mcp():
    """Mock FastMCP instance for tool registration tests"""
    mock = MagicMock()
    mock.tool = MagicMock(return_value=lambda f: f)
    return mock
```

#### 3c: `src/mcp_dropbox_sign/server.py` (minimal FastMCP server)

Create at `/home/bmbouter/claude/mcp-dropbox-sign/src/mcp_dropbox_sign/server.py`:

```python
"""FastMCP server for Dropbox Sign MCP"""

from fastmcp import FastMCP
from .client import DropboxSignClient
from . import resources

mcp = FastMCP("mcp-dropbox-sign")
client = DropboxSignClient()

# Resources will be registered here as they're implemented
# from .resources import signature_requests, templates, ...
# signature_requests.register_tools(mcp, client)
# templates.register_tools(mcp, client)
# ... etc


def app():
    """Entry point for MCP server"""
    return mcp
```

Update `src/mcp_dropbox_sign/resources/__init__.py` to include new imports as resources are added each iteration.

### Step 4: Write tests FIRST (TDD)

Create `tests/test_<resource>.py` for the current resource **before writing implementation code**.

**Rules:**
- Minimum 3 tests per resource
- Aim for 5+ tests
- Each test must be named `def test_<something>()`
- Tests must use the `client` fixture from conftest.py
- Tests must mock API responses via the httpx mocking in conftest.py
- Tests should cover: success path, error handling, edge cases

**Example structure** (for `test_signature_requests.py`):

```python
"""Tests for signature_requests resource"""

import pytest
from unittest.mock import MagicMock
from mcp_dropbox_sign.client import DropboxSignClient


def test_get_signature_requests_success(client, mock_httpx_client):
    """Test successful retrieval of signature requests"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"signature_requests": []},
        raise_for_status=MagicMock()
    )

    result = client.get("/signature_requests")
    assert "signature_requests" in result


def test_get_signature_requests_not_found(client, mock_httpx_client):
    """Test 404 error handling"""
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = Exception("404 Not Found")
    mock_httpx_client.request.return_value = mock_response

    with pytest.raises(Exception, match="404"):
        client.get("/signature_requests/nonexistent")


def test_signature_request_creation(client, mock_httpx_client):
    """Test creating a signature request"""
    mock_httpx_client.request.return_value = MagicMock(
        json=lambda: {"signature_request": {"id": "12345"}},
        raise_for_status=MagicMock()
    )

    result = client.post("/signature_requests", data={"files": []})
    assert result["signature_request"]["id"] == "12345"


def test_signature_request_update(client, mock_httpx_client):
    """Test updating a signature request"""
    # Test implementation...
    pass


def test_signature_request_cancel(client, mock_httpx_client):
    """Test canceling a signature request"""
    # Test implementation...
    pass
```

### Step 5: Confirm RED (all new tests fail)

```bash
python -m pytest tests/test_<resource>.py -v
```

Expected: All new tests FAIL (because implementation doesn't exist yet).

If tests pass at this stage, something is wrong — check the test structure.

### Step 6: Implement the resource

Create `src/mcp_dropbox_sign/resources/<resource>.py` with the `register_tools(mcp, client)` function.

**Pattern:**

```python
"""<Resource> resource for Dropbox Sign MCP"""

from fastmcp import FastMCP
from ..client import DropboxSignClient


def register_tools(mcp: FastMCP, client: DropboxSignClient):
    """Register <resource> tools"""

    @mcp.tool()
    async def list_<resource>():
        """List all <resource> items"""
        return client.get("/<resource>")

    @mcp.tool()
    async def get_<resource>(resource_id: str):
        """Get a specific <resource> by ID"""
        return client.get(f"/<resource>/{resource_id}")

    @mcp.tool()
    async def create_<resource>(data: dict):
        """Create a new <resource>"""
        return client.post("/<resource>", data=data)

    # More tools...
```

### Step 7: Confirm GREEN (all tests pass)

```bash
python -m pytest tests/test_<resource>.py -v
```

Expected: All tests PASS.

### Step 8: Full suite regression check

```bash
python -m pytest tests/ -v
```

Expected: All tests in all test files pass (no regressions).

### Step 9: Run scoring

```bash
bash scripts/score.sh
```

This outputs:
- Metrics box (Resources Implemented, Tests Written, Tests Passing, Coverage %)
- Machine-readable `SCORE:` line for commit message

Example output:
```
╔════════════════════════════════════════════╗
║   MCP Dropbox Sign — TDD Scorecard        ║
╠════════════════════════════════════════════╣
║  Resources Implemented:        1 / 10     ║
║  Tests Written:                5          ║
║  Tests Passing:                5 / 5      ║
║  Coverage (src/):             85%         ║
╚════════════════════════════════════════════╝

SCORE: resources=1/10 tests=5 passing=5/5 coverage=85%
```

### Step 10: Commit with green status

```bash
bash scripts/commit.sh green <resource_name>
```

Example:
```bash
bash scripts/commit.sh green signature_requests
```

This:
- Stages all changes with `git add -A`
- Commits with message tag `[resource: signature_requests]`
- Embeds the full scorecard in the commit message body

**Commit message format:**
```
[resource: signature_requests] Implement signature_requests resource with 5 tests

╔════════════════════════════════════════════╗
║   MCP Dropbox Sign — TDD Scorecard        ║
╠════════════════════════════════════════════╣
║  Resources Implemented:        1 / 10     ║
║  Tests Written:                5          ║
║  Tests Passing:                5 / 5      ║
║  Coverage (src/):             85%         ║
╚════════════════════════════════════════════╝

SCORE: resources=1/10 tests=5 passing=5/5 coverage=85%
```

## Exit Conditions

The `/loop 5m` stops when either:

1. **All 10 resources implemented:**
   - `git log --oneline | grep '\[resource:' | wc -l` equals 10

2. **7200+ seconds elapsed since first commit:**
   - First commit found via `git log --reverse --oneline | head -1`
   - If current time - first commit time > 7200 seconds, exit

## WIP Commits

If the 5-minute iteration runs out of time mid-resource, commit work-in-progress:

```bash
bash scripts/commit.sh wip
```

This:
- Stages changes with `git add -A`
- Commits with message `WIP: <resource_name>` (no `[resource: X]` tag)
- Does NOT count toward completion

Next iteration will detect the incomplete resource and continue.

## Manual Interruption

To safely stop the loop:

- **Press Escape** — Stops current step cleanly, no auto-commit
- **Press Ctrl+C** — Stops entire loop, no auto-commit
- Check state: `git log --oneline`
- Inspect changes: `git diff`
- Manual snapshot: `bash scripts/commit.sh wip` before investigating

## State Persistence

State is stored in **git log only**. Each iteration:

1. Reads git log to detect completed resources
2. Implements the next resource (TDD cycle)
3. Commits with `[resource: X]` tag or WIP

There is no other state file or database — git log is the source of truth.
