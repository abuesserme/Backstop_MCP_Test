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

# …repeat for get_account_details, list_contacts, etc.