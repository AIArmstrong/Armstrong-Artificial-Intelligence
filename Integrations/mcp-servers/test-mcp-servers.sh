#!/bin/bash
# Test MCP Servers Script

echo "🧪 Testing MCP Servers"
echo "====================="

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "❌ .env file not found. Please copy .env.template to .env and add your API keys."
    exit 1
fi

# Source environment variables
source .env

echo "🔍 Testing REF MCP Server..."
if [ -n "$REF_API_KEY" ] && [ "$REF_API_KEY" != "your_ref_api_key_here" ]; then
    echo "✅ REF API Key found, testing server..."
    
    # Test REF with Claude Code MCP documentation search
    docker run --rm -i \
        -e REF_API_KEY="$REF_API_KEY" \
        node:18-alpine sh -c "
        npm install -g ref-tools-mcp@latest >/dev/null 2>&1 && 
        echo '{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"tools/call\",\"params\":{\"name\":\"ref_search_documentation\",\"arguments\":{\"query\":\"Claude Code MCP servers setup configuration\"}}}' | 
        npx ref-tools-mcp@latest
    " | head -20
else
    echo "⚠️  REF API Key not set. Get one from https://ref.tools"
fi

echo ""
echo "🔍 Testing Exa MCP Server..."
if [ -n "$EXA_API_KEY" ] && [ "$EXA_API_KEY" != "your_exa_api_key_here" ]; then
    echo "✅ Exa API Key found, testing server..."
    
    # Test Exa with web search
    docker run --rm -i \
        -e EXA_API_KEY="$EXA_API_KEY" \
        node:18-alpine sh -c "
        npm install -g exa-mcp-server >/dev/null 2>&1 && 
        echo '{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"tools/call\",\"params\":{\"name\":\"web_search_exa\",\"arguments\":{\"query\":\"Claude Code MCP servers latest documentation 2025\"}}}' | 
        exa-mcp-server
    " | head -20
else
    echo "⚠️  Exa API Key not set. Get one from https://dashboard.exa.ai/api-keys"
fi

echo ""
echo "🎭 Testing Playwright MCP Server (no API key needed)..."
docker run --rm mcr.microsoft.com/playwright/mcp:latest --version | head -5

echo ""
echo "🔒 Testing Semgrep MCP Server..."
if [ -n "$SEMGREP_APP_TOKEN" ] && [ "$SEMGREP_APP_TOKEN" != "your_semgrep_token_here" ]; then
    echo "✅ Semgrep token found, testing server..."
    docker run --rm -i \
        -v "$(pwd):/workspace:ro" \
        -w /workspace \
        -e SEMGREP_APP_TOKEN="$SEMGREP_APP_TOKEN" \
        ghcr.io/semgrep/mcp:latest -t stdio | head -10
else
    echo "⚠️  Semgrep token not set. Get one from https://semgrep.dev"
fi

echo ""
echo "🏁 Test completed!"
echo "📝 To get API keys:"
echo "   REF: https://ref.tools (sign up and get API key)"
echo "   Exa: https://dashboard.exa.ai/api-keys"  
echo "   Semgrep: https://semgrep.dev"