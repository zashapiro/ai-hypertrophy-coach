"""Auto-refresh Google OAuth token for the workspace MCP server."""
import json
import sys
from pathlib import Path

TOKEN_DIR = Path.home() / ".google_workspace_mcp"


def find_token_file():
    """Find the first token file in any subdirectory."""
    if not TOKEN_DIR.exists():
        return None
    for subdir in TOKEN_DIR.iterdir():
        if subdir.is_dir():
            for f in subdir.glob("*.json"):
                if "@" in f.stem:  # Token files are named email@domain.json
                    return f
    return None


def refresh():
    token_file = find_token_file()
    if not token_file:
        return

    try:
        from google.oauth2.credentials import Credentials
        from google.auth.transport.requests import Request
    except ImportError:
        print("google-auth not installed. Run: pip install google-auth", file=sys.stderr)
        return

    with open(token_file) as f:
        data = json.load(f)

    creds = Credentials(
        token=data.get("token"),
        refresh_token=data.get("refresh_token"),
        token_uri=data.get("token_uri"),
        client_id=data.get("client_id"),
        client_secret=data.get("client_secret"),
        scopes=data.get("scopes"),
    )

    if not creds.refresh_token:
        print("No refresh token found", file=sys.stderr)
        return

    try:
        creds.refresh(Request())
        data["token"] = creds.token
        data["refresh_token"] = creds.refresh_token
        data["expiry"] = creds.expiry.isoformat() if creds.expiry else None
        with open(token_file, "w") as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        print(f"Token refresh failed: {e}", file=sys.stderr)


if __name__ == "__main__":
    refresh()
