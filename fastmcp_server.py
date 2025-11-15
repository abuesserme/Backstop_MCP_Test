# fastmcp_server.py
from fastmcp import FastMCP
import json, os

MOCK_DATA_DIR = os.path.join(os.path.dirname(__file__), "mock_data")

def load_mock_data(filename: str):
    with open(os.path.join(MOCK_DATA_DIR, filename), "r") as f:
        return json.load(f)

mcp = FastMCP("Backstop MCP")

@mcp.tool
def search_accounts(query: str, limit: int = 10) -> dict:
    data = load_mock_data("accounts.json")
    accounts = data.get("accounts", [])
    query_l = query.lower()
    filtered = [
        acc for acc in accounts
        if query_l in acc.get("name", "").lower()
        or query_l in acc.get("description", "").lower()
    ][:limit]
    return {"total": len(filtered), "results": filtered}

@mcp.tool
def get_account_details(account_id: str) -> dict:
    """Get detailed information about a specific account by ID."""
    data = load_mock_data("accounts.json")
    account = next(
        (acc for acc in data.get("accounts", []) if acc.get("id") == account_id),
        None,
    )
    if account:
        return account
    return {"error": f"Account with ID {account_id} not found"}


@mcp.tool
def list_contacts(
    account_id: str | None = None,
    search: str | None = None,
    limit: int = 20,
) -> dict:
    """List contacts with optional filtering by account or search string."""
    data = load_mock_data("contacts.json")
    contacts = data.get("contacts", [])

    if account_id:
        contacts = [c for c in contacts if c.get("account_id") == account_id]

    if search:
        search_l = search.lower()
        contacts = [
            c
            for c in contacts
            if search_l in c.get("name", "").lower()
            or search_l in c.get("email", "").lower()
        ]

    return {"total": len(contacts), "results": contacts[:limit]}
