#!/usr/bin/env python3
"""
Backstop MCP Server - Mock Implementation
A lightweight MCP server that provides access to mock Backstop CRM data.
"""

import json
import os
from typing import Any
from mcp.server import Server
from mcp.types import Tool, TextContent
import mcp.server.stdio

# Initialize the MCP server
app = Server("backstop-mcp-server")

# Path to mock data directory
MOCK_DATA_DIR = os.path.join(os.path.dirname(__file__), "mock_data")


def load_mock_data(filename: str) -> Any:
    """Load mock data from JSON file."""
    filepath = os.path.join(MOCK_DATA_DIR, filename)
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"error": f"Mock data file {filename} not found"}
    except json.JSONDecodeError:
        return {"error": f"Invalid JSON in {filename}"}


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List all available tools."""
    return [
        Tool(
            name="search_accounts",
            description="Search for accounts in Backstop CRM by name or keywords. Returns a list of matching accounts with basic information.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query (account name or keyword)"
                    },
                    "limit": {
                        "type": "number",
                        "description": "Maximum number of results to return (default: 10)",
                        "default": 10
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="get_account_details",
            description="Get detailed information about a specific account by ID. Returns comprehensive account data including contacts, activities, and relationships.",
            inputSchema={
                "type": "object",
                "properties": {
                    "account_id": {
                        "type": "string",
                        "description": "The unique identifier of the account"
                    }
                },
                "required": ["account_id"]
            }
        ),
        Tool(
            name="list_contacts",
            description="List contacts associated with an account or search across all contacts. Returns contact information including name, email, phone, and role.",
            inputSchema={
                "type": "object",
                "properties": {
                    "account_id": {
                        "type": "string",
                        "description": "Optional: Filter contacts by account ID"
                    },
                    "search": {
                        "type": "string",
                        "description": "Optional: Search contacts by name or email"
                    },
                    "limit": {
                        "type": "number",
                        "description": "Maximum number of results (default: 20)",
                        "default": 20
                    }
                }
            }
        ),
        Tool(
            name="list_activities",
            description="List activities (meetings, calls, emails) for an account or contact. Returns chronological activity history with details.",
            inputSchema={
                "type": "object",
                "properties": {
                    "account_id": {
                        "type": "string",
                        "description": "Optional: Filter by account ID"
                    },
                    "contact_id": {
                        "type": "string",
                        "description": "Optional: Filter by contact ID"
                    },
                    "activity_type": {
                        "type": "string",
                        "description": "Optional: Filter by type (meeting, call, email, note)",
                        "enum": ["meeting", "call", "email", "note"]
                    },
                    "limit": {
                        "type": "number",
                        "description": "Maximum number of results (default: 50)",
                        "default": 50
                    }
                }
            }
        ),
        Tool(
            name="list_opportunities",
            description="List investment opportunities and deals. Returns opportunity details including stage, amount, and status.",
            inputSchema={
                "type": "object",
                "properties": {
                    "account_id": {
                        "type": "string",
                        "description": "Optional: Filter by account ID"
                    },
                    "status": {
                        "type": "string",
                        "description": "Optional: Filter by status",
                        "enum": ["prospecting", "due_diligence", "negotiation", "closed_won", "closed_lost"]
                    },
                    "limit": {
                        "type": "number",
                        "description": "Maximum number of results (default: 20)",
                        "default": 20
                    }
                }
            }
        ),
        Tool(
            name="list_relationships",
            description="List relationships between accounts, contacts, and other entities. Returns relationship types and connections.",
            inputSchema={
                "type": "object",
                "properties": {
                    "account_id": {
                        "type": "string",
                        "description": "Optional: Filter by account ID"
                    },
                    "relationship_type": {
                        "type": "string",
                        "description": "Optional: Filter by relationship type",
                        "enum": ["portfolio_company", "investor", "advisor", "partner"]
                    },
                    "limit": {
                        "type": "number",
                        "description": "Maximum number of results (default: 20)",
                        "default": 20
                    }
                }
            }
        ),
        Tool(
            name="list_products_vehicles",
            description="List investment products and vehicles (funds, portfolios). Returns product details including AUM, vintage, and strategy.",
            inputSchema={
                "type": "object",
                "properties": {
                    "product_type": {
                        "type": "string",
                        "description": "Optional: Filter by product type",
                        "enum": ["fund", "portfolio", "spv", "co_investment"]
                    },
                    "status": {
                        "type": "string",
                        "description": "Optional: Filter by status",
                        "enum": ["active", "closed", "liquidated"]
                    },
                    "limit": {
                        "type": "number",
                        "description": "Maximum number of results (default: 20)",
                        "default": 20
                    }
                }
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool calls."""
    
    try:
        if name == "search_accounts":
            data = load_mock_data("accounts.json")
            query = arguments.get("query", "").lower()
            limit = arguments.get("limit", 10)
            
            # Filter accounts by query
            filtered = [
                acc for acc in data.get("accounts", [])
                if query in acc.get("name", "").lower() or 
                   query in acc.get("description", "").lower()
            ][:limit]
            
            result = {
                "total": len(filtered),
                "results": filtered
            }
            
        elif name == "get_account_details":
            account_id = arguments.get("account_id")
            data = load_mock_data("accounts.json")
            
            # Find specific account
            account = next(
                (acc for acc in data.get("accounts", []) 
                 if acc.get("id") == account_id),
                None
            )
            
            if account:
                result = account
            else:
                result = {"error": f"Account with ID {account_id} not found"}
                
        elif name == "list_contacts":
            data = load_mock_data("contacts.json")
            contacts = data.get("contacts", [])
            
            account_id = arguments.get("account_id")
            search = arguments.get("search", "").lower()
            limit = arguments.get("limit", 20)
            
            # Apply filters
            if account_id:
                contacts = [c for c in contacts if c.get("account_id") == account_id]
            if search:
                contacts = [
                    c for c in contacts 
                    if search in c.get("name", "").lower() or 
                       search in c.get("email", "").lower()
                ]
            
            result = {
                "total": len(contacts),
                "results": contacts[:limit]
            }
            
        elif name == "list_activities":
            data = load_mock_data("activities.json")
            activities = data.get("activities", [])
            
            account_id = arguments.get("account_id")
            contact_id = arguments.get("contact_id")
            activity_type = arguments.get("activity_type")
            limit = arguments.get("limit", 50)
            
            # Apply filters
            if account_id:
                activities = [a for a in activities if a.get("account_id") == account_id]
            if contact_id:
                activities = [a for a in activities if a.get("contact_id") == contact_id]
            if activity_type:
                activities = [a for a in activities if a.get("type") == activity_type]
            
            result = {
                "total": len(activities),
                "results": activities[:limit]
            }
            
        elif name == "list_opportunities":
            data = load_mock_data("opportunities.json")
            opportunities = data.get("opportunities", [])
            
            account_id = arguments.get("account_id")
            status = arguments.get("status")
            limit = arguments.get("limit", 20)
            
            # Apply filters
            if account_id:
                opportunities = [o for o in opportunities if o.get("account_id") == account_id]
            if status:
                opportunities = [o for o in opportunities if o.get("status") == status]
            
            result = {
                "total": len(opportunities),
                "results": opportunities[:limit]
            }
            
        elif name == "list_relationships":
            data = load_mock_data("relationships.json")
            relationships = data.get("relationships", [])
            
            account_id = arguments.get("account_id")
            relationship_type = arguments.get("relationship_type")
            limit = arguments.get("limit", 20)
            
            # Apply filters
            if account_id:
                relationships = [
                    r for r in relationships 
                    if r.get("from_account_id") == account_id or 
                       r.get("to_account_id") == account_id
                ]
            if relationship_type:
                relationships = [r for r in relationships if r.get("type") == relationship_type]
            
            result = {
                "total": len(relationships),
                "results": relationships[:limit]
            }
            
        elif name == "list_products_vehicles":
            data = load_mock_data("products.json")
            products = data.get("products", [])
            
            product_type = arguments.get("product_type")
            status = arguments.get("status")
            limit = arguments.get("limit", 20)
            
            # Apply filters
            if product_type:
                products = [p for p in products if p.get("type") == product_type]
            if status:
                products = [p for p in products if p.get("status") == status]
            
            result = {
                "total": len(products),
                "results": products[:limit]
            }
            
        else:
            result = {"error": f"Unknown tool: {name}"}
        
        return [TextContent(
            type="text",
            text=json.dumps(result, indent=2)
        )]
        
    except Exception as e:
        return [TextContent(
            type="text",
            text=json.dumps({"error": str(e)}, indent=2)
        )]


async def main():
    """Run the MCP server."""
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())

