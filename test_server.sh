#!/bin/bash
# Test script for Backstop MCP Server

echo "Starting Backstop MCP Server..."
echo "Server is running on stdio mode"
echo "Press Ctrl+C to stop"
echo ""

cd "$(dirname "$0")"
python server.py

