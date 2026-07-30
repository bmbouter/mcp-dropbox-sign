"""Configuration for MCP Dropbox Sign Server"""

import os
from typing import Optional

from dotenv import load_dotenv

load_dotenv()

# Dropbox Sign API Configuration
DROPBOX_SIGN_API_KEY = os.getenv("DROPBOX_SIGN_API_KEY")
DROPBOX_SIGN_CLIENT_ID = os.getenv("DROPBOX_SIGN_CLIENT_ID")
DROPBOX_SIGN_CLIENT_SECRET = os.getenv("DROPBOX_SIGN_CLIENT_SECRET")
DROPBOX_SIGN_BASE_URL = os.getenv("DROPBOX_SIGN_BASE_URL", "https://api.hellosign.com/v3")


def require_api_key(api_key: Optional[str] = None) -> str:
    """Return a usable API key, raising if none is configured.

    Validation happens on first use rather than at import time so the server
    can start and advertise its tools without credentials present.
    """
    key = api_key or DROPBOX_SIGN_API_KEY
    if not key:
        raise ValueError("DROPBOX_SIGN_API_KEY environment variable is not set")
    return key
