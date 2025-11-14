#!/bin/bash

echo "═══════════════════════════════════════════════════════════"
echo "  Starting Backstop API Server with ngrok tunnel"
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

# Check if ngrok is installed
if ! command -v ngrok &> /dev/null; then
    echo "❌ ngrok is not installed!"
    echo ""
    echo "Install ngrok:"
    echo "  brew install ngrok"
    echo ""
    echo "Or download from: https://ngrok.com/download"
    echo ""
    exit 1
fi

echo "✅ Starting API server on port 5000..."
echo ""

# Start the API server in the background
python api_server.py &
API_PID=$!

# Wait for server to start
sleep 3

echo ""
echo "✅ Starting ngrok tunnel..."
echo ""

# Start ngrok
ngrok http 5000 --log=stdout &
NGROK_PID=$!

echo ""
echo "═══════════════════════════════════════════════════════════"
echo "  🎉 Both servers are running!"
echo "═══════════════════════════════════════════════════════════"
echo ""
echo "Look for the ngrok URL above (https://....ngrok-free.app)"
echo ""
echo "To stop both servers, press Ctrl+C"
echo ""
echo "Next steps:"
echo "1. Copy your ngrok HTTPS URL"
echo "2. Go to ChatGPT → Your GPT → Edit → Configure → Actions"
echo "3. Import from URL: https://YOUR-NGROK-URL/"
echo ""
echo "═══════════════════════════════════════════════════════════"

# Wait for user to press Ctrl+C
wait

# Cleanup on exit
trap "kill $API_PID $NGROK_PID 2>/dev/null" EXIT

