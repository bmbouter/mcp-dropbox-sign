"""Configuration for MCP Dropbox Sign Server"""

import os
from dotenv import load_dotenv

load_dotenv()

# Dropbox Sign API Configuration
DROPBOX_SIGN_API_KEY = os.getenv("DROPBOX_SIGN_API_KEY")
DROPBOX_SIGN_CLIENT_ID = os.getenv("DROPBOX_SIGN_CLIENT_ID")
DROPBOX_SIGN_CLIENT_SECRET = os.getenv("DROPBOX_SIGN_CLIENT_SECRET")
DROPBOX_SIGN_BASE_URL = os.getenv("DROPBOX_SIGN_BASE_URL", "https://api.hellosign.com/v3")

# Validation
if not DROPBOX_SIGN_API_KEY:
    raise ValueError("DROPBOX_SIGN_API_KEY environment variable is not set")
