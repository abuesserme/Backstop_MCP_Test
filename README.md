# Backstop MCP Connector

A lightweight connector that provides ChatGPT Plus with access to mock Backstop CRM data for testing and development purposes.

## 🚀 Quick Start for ChatGPT Plus (5 Minutes)

### 1. Install Dependencies

```bash
pip install flask flask-cors
```

### 2. Start the API Server

```bash
cd "/Volumes/Data/Work/Backstop MCP"
python api_server.py
```

Keep this terminal window open! You should see:

```
🚀 Backstop API Server Starting...
📡 Server running at: http://localhost:5000
```

### 3. Create Custom GPT

1. Go to [ChatGPT](https://chat.openai.com)
2. Click your profile → "My GPTs" → "Create a GPT"
3. In **Configure** tab, set:

   - **Name**: `Backstop CRM Assistant`
   - **Instructions**: (Copy this EXACTLY)

   ```
   You are the Backstop CRM Assistant with access to a mock CRM database through API actions.

   CRITICAL: You MUST use the available actions to fetch data. Never make up information or provide generic instructions about Backstop.

   When users ask about accounts, contacts, activities, opportunities, relationships, or products:
   1. ALWAYS call the appropriate API action
   2. Use searchAccounts for finding accounts (no query parameter returns ALL accounts)
   3. Use getAccount for specific account details by ID
   4. Use listContacts for contact information
   5. Use listActivities for meetings, calls, emails
   6. Use listOpportunities for investment deals
   7. Use listRelationships for business relationships
   8. Use listProducts for funds and investment vehicles

   For queries like "show all accounts":
   - Call searchAccounts with no query parameter (or empty string)
   - Set limit=20 to show more results

   When presenting data:
   - Format responses clearly with bullet points or tables
   - Include relevant details like names, IDs, amounts, dates
   - Summarize key insights

   NEVER provide generic Backstop usage instructions. ALWAYS use the actions to fetch real data.
   ```

4. Scroll to **Actions** section:

   - Click "Create new action"
   - Click "Import from URL"
   - Enter: `http://localhost:5000/`
   - Click "Import" (7 actions will be imported ✅)

5. Click **Save** → "Only me" → **Confirm**

### 4. Test It!

Try these queries in your new GPT:

- "Search for venture capital accounts"
- "Who is the CEO of InnovateCorp?"
- "Show me all opportunities in due diligence"
- "What's the performance of our active funds?"

✅ **That's it!** You're now using Backstop data in ChatGPT Plus.

---

## Overview

This connector enables ChatGPT to interact with mock CRM data including accounts, contacts, activities, opportunities, relationships, and investment products/vehicles. Perfect for testing the integration before connecting to the actual Backstop API.

## Features

- ✅ **7 Core Tools** for CRM data access
- ✅ **Mock JSON Data** for realistic testing
- ✅ **No API Required** - works with local data files
- ✅ **ChatGPT Plus Compatible** via MCP protocol
- ✅ **Lightweight** - minimal dependencies

## Prerequisites

- Python 3.10 or higher
- ChatGPT Plus account (with MCP support)
- Basic command line knowledge

## Installation

### 1. Clone or Download This Project

```bash
cd "/Volumes/Data/Work/Backstop MCP"
```

### 2. Install Dependencies

```bash
pip install mcp
```

Or using the requirements file:

```bash
pip install -r requirements.txt
```

### 3. Verify Installation

```bash
python server.py
```

The server should start without errors. Press `Ctrl+C` to stop.

## Configuration

### Option 1: For ChatGPT Plus (Custom GPT) - RECOMMENDED

ChatGPT Plus supports Custom GPTs with Actions. This is the easiest way to use this with ChatGPT.

**Step 1: Install Dependencies**

```bash
pip install flask flask-cors
```

**Step 2: Start the API Server**

```bash
python api_server.py
```

The server will start on `http://localhost:5000`

**Step 3: Create a Custom GPT**

1. Go to [ChatGPT](https://chat.openai.com)
2. Click your profile → "My GPTs" → "Create a GPT"
3. In the Configure tab:

   - **Name**: Backstop CRM Assistant
   - **Description**: Access Backstop CRM data for accounts, contacts, activities, opportunities, and more
   - **Instructions**:
     ```
     You are a helpful assistant that helps users access and analyze Backstop CRM data. You can search accounts, retrieve contact information, view activities, check opportunities, analyze relationships, and review investment products. Always provide clear, organized responses.
     ```

4. **Add Actions**:

   - Click "Create new action"
   - Click "Import from URL"
   - Enter: `http://localhost:5000/` (for local testing)
   - Or paste the contents of `openapi.json`
   - Click "Import"

5. **Test it**: Try queries like "Search for venture capital accounts"

**Step 4: For Public Access (Optional)**

To use with ChatGPT from anywhere, you'll need to:

- Deploy the API server to a cloud service (Heroku, AWS, Azure, etc.)
- Update the server URL in your Custom GPT Actions
- Add authentication if needed

### Option 2: For Claude Desktop (MCP Native)

Add this configuration to your MCP settings file:

**MacOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`

**Windows**: `%APPDATA%/Claude/claude_desktop_config.json`

```json
{
  "mcpServers": {
    "backstop": {
      "command": "python",
      "args": ["/Volumes/Data/Work/Backstop MCP/server.py"]
    }
  }
}
```

**Important**: Replace `/Volumes/Data/Work/Backstop MCP/server.py` with the absolute path to your server.py file.

## Available Tools

### 1. search_accounts

Search for accounts by name or keywords.

**Parameters:**

- `query` (required): Search term
- `limit` (optional): Max results (default: 10)

**Example Query:**

> "Search for accounts related to venture capital"

### 2. get_account_details

Get detailed information about a specific account.

**Parameters:**

- `account_id` (required): Account ID (e.g., "ACC001")

**Example Query:**

> "Get details for account ACC001"

### 3. list_contacts

List contacts with optional filtering.

**Parameters:**

- `account_id` (optional): Filter by account
- `search` (optional): Search by name/email
- `limit` (optional): Max results (default: 20)

**Example Query:**

> "Show me all contacts for TechVentures Partners"

### 4. list_activities

List activities (meetings, calls, emails, notes).

**Parameters:**

- `account_id` (optional): Filter by account
- `contact_id` (optional): Filter by contact
- `activity_type` (optional): meeting, call, email, or note
- `limit` (optional): Max results (default: 50)

**Example Query:**

> "Show recent meetings with account ACC002"

### 5. list_opportunities

List investment opportunities and deals.

**Parameters:**

- `account_id` (optional): Filter by account
- `status` (optional): prospecting, due_diligence, negotiation, closed_won, closed_lost
- `limit` (optional): Max results (default: 20)

**Example Query:**

> "Show all opportunities in due diligence stage"

### 6. list_relationships

List relationships between entities.

**Parameters:**

- `account_id` (optional): Filter by account
- `relationship_type` (optional): portfolio_company, investor, advisor, partner
- `limit` (optional): Max results (default: 20)

**Example Query:**

> "Show all portfolio companies"

### 7. list_products_vehicles

List investment products and funds.

**Parameters:**

- `product_type` (optional): fund, portfolio, spv, co_investment
- `status` (optional): active, closed, liquidated
- `limit` (optional): Max results (default: 20)

**Example Query:**

> "Show all active funds"

## Mock Data

The connector includes realistic mock data in the `mock_data/` directory:

- **accounts.json** - 5 sample accounts (VCs, portfolio companies, LPs)
- **contacts.json** - 7 contacts across various accounts
- **activities.json** - 7 activities (meetings, calls, emails, notes)
- **opportunities.json** - 5 opportunities at various stages
- **relationships.json** - 6 relationships between entities
- **products.json** - 5 investment products/funds

### Customizing Mock Data

You can edit any JSON file in the `mock_data/` directory to add or modify test data. The server will automatically use the updated data on the next query.

**Example**: Adding a new account to `mock_data/accounts.json`:

```json
{
  "id": "ACC006",
  "name": "Your Company Name",
  "type": "Portfolio Company",
  "description": "Company description",
  "industry": "Technology",
  "status": "active"
}
```

## Usage Examples

### Example 1: Finding a Contact

**You ask ChatGPT:**

> "Who is the CEO of InnovateCorp?"

**ChatGPT uses:**

- `search_accounts` with query "InnovateCorp"
- `list_contacts` with the account_id from results

**Result:**

> "Emily Rodriguez is the CEO & Founder of InnovateCorp. You can reach her at emily@innovatecorp.example.com or +1-617-555-0201."

### Example 2: Reviewing Recent Activities

**You ask ChatGPT:**

> "What activities have we had with TechVentures Partners recently?"

**ChatGPT uses:**

- `search_accounts` to find TechVentures
- `list_activities` filtered by that account_id

**Result:**

> "Recent activities with TechVentures Partners include:
>
> 1. Q4 Portfolio Review meeting on Nov 10 with Sarah Johnson
> 2. Due Diligence Materials Request email on Nov 8 from Michael Chen"

### Example 3: Investment Pipeline

**You ask ChatGPT:**

> "Show me all opportunities we're currently working on"

**ChatGPT uses:**

- `list_opportunities` without filters

**Result:**

> "You have 5 active opportunities:
>
> 1. InnovateCorp Series B - $15M (Due Diligence, 75% probability)
> 2. HealthTech Series C - $25M (Negotiation, 60% probability)
> 3. Fund III LP Commitment - $50M (Negotiation, 80% probability)
>    ..."

### Example 4: Portfolio Analysis

**You ask ChatGPT:**

> "Which companies are in our portfolio and how much do we own?"

**ChatGPT uses:**

- `list_relationships` with type "portfolio_company"

**Result:**

> "Your portfolio includes:
>
> 1. InnovateCorp - 18.5% ownership, board seat, led Series A
> 2. HealthTech Innovations - 12.3% ownership, co-investor in Series B"

## Testing the Integration

1. **Start the server** (if not auto-started by ChatGPT):

   ```bash
   python server.py
   ```

2. **Open ChatGPT** (with MCP support enabled)

3. **Try a test query**:

   > "Search for venture capital accounts in the CRM"

4. **Verify the response** includes data from your mock files

## Troubleshooting

### Server Won't Start

**Error**: `ModuleNotFoundError: No module named 'mcp'`

**Solution**: Install the MCP package:

```bash
pip install mcp
```

### ChatGPT Can't Find the Server

**Error**: "Could not connect to backstop server"

**Solutions**:

1. Verify the path in your config file is absolute
2. Check that Python is in your PATH
3. Restart the ChatGPT application
4. Check server logs for errors

### No Data Returned

**Error**: Empty results from queries

**Solutions**:

1. Verify mock data files exist in `mock_data/` directory
2. Check JSON files are valid (use a JSON validator)
3. Review server console for error messages

### Python Version Issues

**Error**: `SyntaxError` or compatibility issues

**Solution**: Ensure you're using Python 3.10+:

```bash
python --version
```

## Project Structure

```
Backstop MCP/
├── server.py                 # Main MCP server
├── requirements.txt          # Python dependencies
├── package.json             # Project metadata and MCP config
├── README.md                # This file
└── mock_data/               # Mock data directory
    ├── accounts.json        # Sample accounts
    ├── contacts.json        # Sample contacts
    ├── activities.json      # Sample activities
    ├── opportunities.json   # Sample opportunities
    ├── relationships.json   # Sample relationships
    └── products.json        # Sample products/funds
```

## Roadmap

### Current Version (v1.0)

- ✅ Read-only operations
- ✅ Mock data support
- ✅ 7 core tools

### Future Enhancements

- 🔄 Live Backstop API integration
- 🔄 Authentication & token management
- 🔄 Rate limiting & caching
- 🔄 Write operations (create/update)
- 🔄 Advanced search with filters
- 🔄 Real-time data synchronization

## Connecting to Real Backstop API

Once you have Backstop API access, you can modify `server.py` to connect to the live API:

1. **Add authentication**:

   ```python
   import requests

   BACKSTOP_API_URL = "https://api.backstop.com/v1"
   BACKSTOP_TOKEN = "your-api-token"

   headers = {
       "Authorization": f"Bearer {BACKSTOP_TOKEN}",
       "Content-Type": "application/json"
   }
   ```

2. **Replace mock data loading**:

   ```python
   def fetch_accounts(query):
       response = requests.get(
           f"{BACKSTOP_API_URL}/accounts",
           headers=headers,
           params={"search": query}
       )
       return response.json()
   ```

3. **Add rate limiting**:

   ```python
   from time import sleep
   import time

   last_request_time = 0
   MIN_REQUEST_INTERVAL = 0.6  # 100 req/min = 1 per 0.6s

   def rate_limit():
       global last_request_time
       elapsed = time.time() - last_request_time
       if elapsed < MIN_REQUEST_INTERVAL:
           sleep(MIN_REQUEST_INTERVAL - elapsed)
       last_request_time = time.time()
   ```

Refer to the [Backstop API Documentation](https://backstop.readme.io/reference) for complete endpoint details.

## Security Considerations

- **Never commit API tokens** to version control
- **Use environment variables** for sensitive data
- **Implement authentication** before production use
- **Add logging** for audit trails
- **Validate all inputs** to prevent injection attacks
- **Use HTTPS** for all external communications

## Support & Contribution

This is a development/testing tool. For production use:

1. Implement proper authentication
2. Add comprehensive error handling
3. Set up monitoring and logging
4. Conduct security audits
5. Add automated tests

## License

MIT License - Feel free to modify and use as needed.

## Technical Specifications

- **Protocol**: Model Context Protocol (MCP)
- **Language**: Python 3.10+
- **Dependencies**: mcp (Model Context Protocol SDK)
- **Data Format**: JSON
- **Architecture**: Stdio-based server

## Frequently Asked Questions

**Q: Can I use this with the actual Backstop API?**
A: Yes! You'll need to modify the server.py file to connect to the real API instead of loading mock data. See the "Connecting to Real Backstop API" section.

**Q: Does this work with ChatGPT web or only the desktop app?**
A: It depends on your MCP setup. The desktop app (Claude Desktop) has native MCP support. For web-based ChatGPT, you may need an MCP bridge.

**Q: How do I add more mock data?**
A: Simply edit the JSON files in the `mock_data/` directory. Add new entries following the existing format.

**Q: Can I add custom tools?**
A: Yes! Add new tool definitions in the `list_tools()` function and corresponding handlers in the `call_tool()` function.

**Q: Is this production-ready?**
A: No, this is a development/testing tool with mock data. For production, you need authentication, rate limiting, error handling, and connection to the real API.

## Contact

For questions about Backstop API integration or MCP server development, refer to:

- [Backstop API Documentation](https://backstop.readme.io/reference)
- [Model Context Protocol Specification](https://modelcontextprotocol.io/)

---

**Version**: 1.0.0  
**Last Updated**: November 2024  
**Status**: Development/Testing
