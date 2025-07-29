#!/bin/bash
# MCP Servers Setup Script

set -e

echo "🚀 Setting up MCP Servers with Docker"
echo "======================================"

# Check if Docker is running
if ! docker info >/dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker Desktop."
    exit 1
fi

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "⚠️  Creating .env file from template..."
    cp .env.template .env
    echo "📝 Please edit .env file with your API keys before continuing."
    echo "   Required keys:"
    echo "   - SEMGREP_APP_TOKEN (from semgrep.dev)"
    echo "   - EXA_API_KEY (from dashboard.exa.ai/api-keys)"
    read -p "Press Enter after updating .env file..."
fi

# Source environment variables
source .env

# Validate required environment variables
echo "🔍 Validating environment variables..."
if [ -z "$SEMGREP_APP_TOKEN" ] || [ "$SEMGREP_APP_TOKEN" = "your_semgrep_token_here" ]; then
    echo "❌ SEMGREP_APP_TOKEN is not set properly"
    exit 1
fi

if [ -z "$EXA_API_KEY" ] || [ "$EXA_API_KEY" = "your_exa_api_key_here" ]; then
    echo "❌ EXA_API_KEY is not set properly"
    exit 1
fi

echo "✅ Environment variables validated"

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p playwright-data
mkdir -p exa-mcp

# Pull Docker images
echo "📥 Pulling Docker images..."
docker pull ghcr.io/semgrep/mcp:latest
docker pull mcr.microsoft.com/playwright/mcp:latest
docker pull node:18-alpine

# Build custom images
echo "🔨 Building custom Docker images..."
docker build -t ref-mcp-server ./ref-mcp/

# Start services
echo "🚀 Starting MCP servers..."
docker-compose up -d

# Wait for services to be ready
echo "⏳ Waiting for services to start..."
sleep 10

# Health check
echo "🏥 Running health checks..."
for service in semgrep exa playwright ref; do
    if curl -f "http://localhost:8800/${service}/health" >/dev/null 2>&1; then
        echo "✅ ${service} MCP server is healthy"
    else
        echo "⚠️  ${service} MCP server health check failed"
    fi
done

echo ""
echo "🎉 MCP Servers setup complete!"
echo ""
echo "📋 Available services:"
echo "   • Semgrep MCP: http://localhost:8801 (Code security scanning)"
echo "   • Exa MCP: http://localhost:8802 (Web search and research)"  
echo "   • Playwright MCP: http://localhost:8803 (Browser automation)"
echo "   • Ref MCP: http://localhost:8804 (Reference tools)"
echo "   • Proxy: http://localhost:8800 (Unified access)"
echo ""
echo "📖 Next steps:"
echo "   1. Configure Claude Desktop with MCP servers"
echo "   2. Restart Claude Desktop"
echo "   3. Test MCP functionality"
echo ""
echo "🛑 To stop services: docker-compose down"
echo "🔄 To restart services: docker-compose restart"