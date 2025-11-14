#!/usr/bin/env python3
"""
Backstop API Server - REST API wrapper for ChatGPT Custom GPT
Exposes the mock Backstop data via HTTP endpoints that ChatGPT can access.
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.middleware.proxy_fix import ProxyFix
import json
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for ChatGPT access

# Fix for ngrok/proxy to properly detect HTTPS
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Path to mock data directory
MOCK_DATA_DIR = os.path.join(os.path.dirname(__file__), "mock_data")


def load_mock_data(filename: str):
    """Load mock data from JSON file."""
    filepath = os.path.join(MOCK_DATA_DIR, filename)
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"error": f"Mock data file {filename} not found"}
    except json.JSONDecodeError:
        return {"error": f"Invalid JSON in {filename}"}


@app.route('/')
def home():
    """API documentation endpoint - serves OpenAPI spec."""
    # Get the base URL from the request (works with ngrok)
    base_url = request.url_root.rstrip('/')
    
    # Force HTTPS if accessed through ngrok or if X-Forwarded-Proto header is present
    if 'ngrok' in request.host or request.headers.get('X-Forwarded-Proto') == 'https':
        base_url = base_url.replace('http://', 'https://')
    
    # Load the OpenAPI template
    openapi_path = os.path.join(os.path.dirname(__file__), "openapi.json")
    try:
        with open(openapi_path, 'r') as f:
            openapi_spec = json.load(f)
        
        # Update the server URL to match the current request
        openapi_spec["servers"] = [
            {
                "url": base_url,
                "description": "API Server"
            }
        ]
        
        return jsonify(openapi_spec)
    except FileNotFoundError:
        # Fallback to simple documentation
        return jsonify({
            "name": "Backstop CRM API (Mock)",
            "version": "1.0.0",
            "description": "Mock Backstop CRM API for ChatGPT integration",
            "endpoints": {
                "GET /accounts": "Search accounts (query param: q, limit)",
                "GET /accounts/<id>": "Get account details",
                "GET /contacts": "List contacts (query params: account_id, search, limit)",
                "GET /activities": "List activities (query params: account_id, contact_id, type, limit)",
                "GET /opportunities": "List opportunities (query params: account_id, status, limit)",
                "GET /relationships": "List relationships (query params: account_id, type, limit)",
                "GET /products": "List products/vehicles (query params: type, status, limit)"
            },
            "base_url": base_url
        })


@app.route('/accounts', methods=['GET'])
def search_accounts():
    """Search for accounts."""
    query = request.args.get('q', '').lower()
    limit = int(request.args.get('limit', 10))
    
    data = load_mock_data("accounts.json")
    accounts = data.get("accounts", [])
    
    if query:
        accounts = [
            acc for acc in accounts
            if query in acc.get("name", "").lower() or 
               query in acc.get("description", "").lower()
        ]
    
    return jsonify({
        "total": len(accounts),
        "results": accounts[:limit]
    })


@app.route('/accounts/<account_id>', methods=['GET'])
def get_account(account_id):
    """Get specific account details."""
    data = load_mock_data("accounts.json")
    account = next(
        (acc for acc in data.get("accounts", []) if acc.get("id") == account_id),
        None
    )
    
    if account:
        return jsonify(account)
    else:
        return jsonify({"error": f"Account {account_id} not found"}), 404


@app.route('/contacts', methods=['GET'])
def list_contacts():
    """List contacts with optional filtering."""
    account_id = request.args.get('account_id')
    search = request.args.get('search', '').lower()
    limit = int(request.args.get('limit', 20))
    
    data = load_mock_data("contacts.json")
    contacts = data.get("contacts", [])
    
    if account_id:
        contacts = [c for c in contacts if c.get("account_id") == account_id]
    if search:
        contacts = [
            c for c in contacts 
            if search in c.get("name", "").lower() or 
               search in c.get("email", "").lower()
        ]
    
    return jsonify({
        "total": len(contacts),
        "results": contacts[:limit]
    })


@app.route('/activities', methods=['GET'])
def list_activities():
    """List activities with optional filtering."""
    account_id = request.args.get('account_id')
    contact_id = request.args.get('contact_id')
    activity_type = request.args.get('type')
    limit = int(request.args.get('limit', 50))
    
    data = load_mock_data("activities.json")
    activities = data.get("activities", [])
    
    if account_id:
        activities = [a for a in activities if a.get("account_id") == account_id]
    if contact_id:
        activities = [a for a in activities if a.get("contact_id") == contact_id]
    if activity_type:
        activities = [a for a in activities if a.get("type") == activity_type]
    
    return jsonify({
        "total": len(activities),
        "results": activities[:limit]
    })


@app.route('/opportunities', methods=['GET'])
def list_opportunities():
    """List opportunities with optional filtering."""
    account_id = request.args.get('account_id')
    status = request.args.get('status')
    limit = int(request.args.get('limit', 20))
    
    data = load_mock_data("opportunities.json")
    opportunities = data.get("opportunities", [])
    
    if account_id:
        opportunities = [o for o in opportunities if o.get("account_id") == account_id]
    if status:
        opportunities = [o for o in opportunities if o.get("status") == status]
    
    return jsonify({
        "total": len(opportunities),
        "results": opportunities[:limit]
    })


@app.route('/relationships', methods=['GET'])
def list_relationships():
    """List relationships with optional filtering."""
    account_id = request.args.get('account_id')
    relationship_type = request.args.get('type')
    limit = int(request.args.get('limit', 20))
    
    data = load_mock_data("relationships.json")
    relationships = data.get("relationships", [])
    
    if account_id:
        relationships = [
            r for r in relationships 
            if r.get("from_account_id") == account_id or 
               r.get("to_account_id") == account_id
        ]
    if relationship_type:
        relationships = [r for r in relationships if r.get("type") == relationship_type]
    
    return jsonify({
        "total": len(relationships),
        "results": relationships[:limit]
    })


@app.route('/products', methods=['GET'])
def list_products():
    """List products/vehicles with optional filtering."""
    product_type = request.args.get('type')
    status = request.args.get('status')
    limit = int(request.args.get('limit', 20))
    
    data = load_mock_data("products.json")
    products = data.get("products", [])
    
    if product_type:
        products = [p for p in products if p.get("type") == product_type]
    if status:
        products = [p for p in products if p.get("status") == status]
    
    return jsonify({
        "total": len(products),
        "results": products[:limit]
    })


if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Backstop API Server Starting...")
    print("=" * 60)
    print(f"📡 Server running at: http://localhost:5000")
    print(f"📚 API Documentation: http://localhost:5000/")
    print(f"🔗 Use this URL in ChatGPT Custom GPT")
    print("=" * 60)
    print("\nPress Ctrl+C to stop the server\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)

