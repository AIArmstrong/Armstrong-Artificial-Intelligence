# AAI MCP Servers Docker Setup

This directory contains Docker configurations for running multiple MCP (Model Context Protocol) servers to extend Claude's capabilities.

## 🚀 Quick Start

1. **Setup Environment:**
   ```bash
   cd mcp-servers
   cp .env.template .env
   # Edit .env with your API keys
   ```

2. **Get API Keys:**
   - **Semgrep**: Get token from [semgrep.dev](https://semgrep.dev)
   - **Exa**: Get API key from [dashboard.exa.ai/api-keys](https://dashboard.exa.ai/api-keys)

3. **Run Setup:**
   ```bash
   ./setup.sh
   ```

## 📦 Available MCP Servers

### 1. Semgrep MCP Server
- **Purpose**: Code security scanning and vulnerability detection
- **Port**: 8801
- **Requirements**: SEMGREP_APP_TOKEN
- **Capabilities**: 
  - Scan code for security issues
  - Get abstract syntax trees
  - Fetch Semgrep findings

### 2. Exa MCP Server  
- **Purpose**: Web search and research capabilities
- **Port**: 8802
- **Requirements**: EXA_API_KEY
- **Capabilities**:
  - Web search
  - Research paper search
  - Company research
  - Competitor analysis
  - LinkedIn search
  - GitHub search

### 3. Playwright MCP Server
- **Purpose**: Browser automation and web interaction
- **Port**: 8803
- **Requirements**: None (uses headless Chrome)
- **Capabilities**:
  - Navigate web pages
  - Fill forms
  - Click elements
  - Extract content
  - Take screenshots

### 4. Ref Tools MCP Server
- **Purpose**: Reference and documentation tools
- **Port**: 8804
- **Requirements**: None
- **Capabilities**:
  - Code reference lookup
  - Documentation generation
  - API reference tools

## 🔧 Configuration

### Claude Desktop Configuration

Copy the contents of `claude_desktop_config.json` to your Claude Desktop configuration:

**Windows**: `%APPDATA%\\Claude\\claude_desktop_config.json`
**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`

### Claude Code Integration

The MCP servers are automatically configured for Claude Code via the `.claude/settings.local.json` file.

## 🛠️ Management Commands

```bash
# Start all services
docker-compose up -d

# Stop all services  
docker-compose down

# Restart services
docker-compose restart

# View logs
docker-compose logs -f

# Check service status
docker-compose ps

# Health check
curl http://localhost:8800/health
```

## 🏥 Health Monitoring

- **Proxy Health**: `http://localhost:8800/health`
- **Individual Services**: `http://localhost:8800/{service}/health`
- **Service List**: `http://localhost:8800/`

## 🔍 Troubleshooting

### Common Issues

1. **Services not starting**:
   ```bash
   docker-compose logs [service-name]
   ```

2. **API key issues**:
   - Verify `.env` file has correct keys
   - Check that keys aren't expired

3. **Port conflicts**:
   - Modify ports in `docker-compose.yml` if needed

4. **Docker issues**:
   ```bash
   docker system prune
   docker-compose pull
   ```

### Service-Specific Issues

**Semgrep**: 
- Verify SEMGREP_APP_TOKEN is valid
- Check workspace volume mount

**Exa**:
- Confirm EXA_API_KEY has sufficient quota
- Check API key permissions

**Playwright**:
- Ensure sufficient disk space for browser data
- Check headless mode compatibility

## 📁 Directory Structure

```
mcp-servers/
├── docker-compose.yml      # Main orchestration
├── nginx.conf             # Proxy configuration  
├── .env.template          # Environment template
├── setup.sh              # Setup script
├── claude_desktop_config.json  # Claude Desktop config
├── ref-mcp/               # Custom Ref MCP server
│   ├── Dockerfile
│   ├── package.json
│   └── server.js
└── README.md             # This file
```

## 🔒 Security Notes

- API keys are stored in `.env` file (excluded from git)
- Docker containers run with minimal privileges
- Volume mounts are read-only where possible
- Services are isolated in Docker network

## 📚 Additional Resources

- [MCP Documentation](https://modelcontextprotocol.io/)
- [Docker Compose Guide](https://docs.docker.com/compose/)
- [Semgrep Documentation](https://semgrep.dev/docs/)
- [Exa API Documentation](https://docs.exa.ai/)
- [Playwright Documentation](https://playwright.dev/)