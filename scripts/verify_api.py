#!/usr/bin/env python
"""Verify Dropbox Sign API connection with credentials from .env"""

import sys
import os

# Add parent to path so we can import src
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from mcp_dropbox_sign.client import DropboxSignClient

def verify_api():
    try:
        client = DropboxSignClient()
        account = client.get("/account")
        email = account.get("account", {}).get("email_address", "unknown")
        print(f"✓ API connection OK — account: {email}")
        return True
    except Exception as e:
        print(f"✗ API connection failed: {e}")
        return False
    finally:
        client.close()

if __name__ == "__main__":
    sys.exit(0 if verify_api() else 1)
