#!/bin/bash

# Load environment variables from .env file
if [ -f .env ]; then
    export $(cat .env | grep -v '^#' | xargs)
    echo "Environment variables loaded from .env"
else
    echo "No .env file found"
    exit 1
fi

# Check MCP servers
echo "Checking MCP server connections..."
claude mcp list