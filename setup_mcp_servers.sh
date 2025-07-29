#!/bin/bash

# MCP Server Setup Script for AAI

echo "Setting up MCP servers for AAI..."

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Check prerequisites
echo -e "${YELLOW}Checking prerequisites...${NC}"

if ! command_exists docker; then
    echo -e "${RED}Docker is not installed or not in PATH${NC}"
    exit 1
fi

if ! command_exists npx; then
    echo -e "${RED}npx is not installed or not in PATH${NC}"
    exit 1
fi

echo -e "${GREEN}Prerequisites check passed${NC}"

# Check environment variables
echo -e "\n${YELLOW}Checking environment variables...${NC}"

if [ -z "$EXA_API_KEY" ]; then
    echo -e "${YELLOW}Warning: EXA_API_KEY is not set. The exa server will not work without it.${NC}"
    echo "You can set it by running: export EXA_API_KEY='your-api-key'"
fi

if [ -z "$SEMGREP_APP_TOKEN" ]; then
    echo -e "${YELLOW}Warning: SEMGREP_APP_TOKEN is not set. The semgrep server will not work without it.${NC}"
    echo "You can set it by running: export SEMGREP_APP_TOKEN='your-token'"
fi

# Create playwright data directory
mkdir -p playwright-data

# Import servers from the .mcp.json file
echo -e "\n${YELLOW}Importing MCP servers from .mcp.json...${NC}"

# Add all servers with project scope
claude mcp add-json semgrep -s project '{"command":"docker","args":["run","-i","--rm","--init","--pull=always","-v","${PWD}:/workspace:ro","-w","/workspace","-e","SEMGREP_APP_TOKEN","ghcr.io/semgrep/mcp:latest","-t","stdio"],"env":{"SEMGREP_APP_TOKEN":"${SEMGREP_APP_TOKEN}"}}'

claude mcp add-json exa -s project '{"command":"docker","args":["run","-i","--rm","--init","--pull=always","-e","EXA_API_KEY","node:18-alpine","sh","-c","npm install -g exa-mcp-server && exa-mcp-server"],"env":{"EXA_API_KEY":"${EXA_API_KEY}"}}'

claude mcp add-json playwright -s project '{"command":"docker","args":["run","-i","--rm","--init","--pull=always","-v","${PWD}/playwright-data:/tmp/playwright-data","mcr.microsoft.com/playwright/mcp:latest"]}'

claude mcp add --transport http ref -s project https://api.ref.tools/mcp?apiKey=ref-cf5e4f388d481fe913a6

claude mcp add context7 -s project -- npx @upstash/context7-mcp@latest

echo -e "\n${GREEN}MCP servers have been configured!${NC}"
echo -e "\n${YELLOW}Testing server connections...${NC}"

# List all servers
claude mcp list

echo -e "\n${YELLOW}Setup complete!${NC}"
echo -e "\nTo use the servers that require API keys, make sure to set:"
echo "  export EXA_API_KEY='your-exa-api-key'"
echo "  export SEMGREP_APP_TOKEN='your-semgrep-token'"
echo -e "\nYou can also store these in a .env file in the project root."