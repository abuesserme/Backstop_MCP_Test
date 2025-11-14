#!/bin/bash

echo "═══════════════════════════════════════════════════════════"
echo "  Starting Backstop API Server for ChatGPT Plus"
echo "═══════════════════════════════════════════════════════════"
echo ""

# Navigate to script directory
cd "$(dirname "$0")"

# Check if Flask is installed
if ! python -c "import flask" 2>/dev/null; then
    echo "⚠️  Flask not found. Installing dependencies..."
    pip install flask flask-cors
    echo ""
fi

echo "📁 Working directory: $(pwd)"
echo ""
echo "🚀 Starting API Server..."
echo ""
echo "Next steps:"
echo "1. Go to https://chat.openai.com"
echo "2. Create a Custom GPT"
echo "3. Add Action with URL: http://localhost:5000/"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""
echo "═══════════════════════════════════════════════════════════"
echo ""

# Start the server
python api_server.py

