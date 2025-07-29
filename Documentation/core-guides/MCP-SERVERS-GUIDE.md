# AAI MCP Servers Configuration Guide

This guide documents the MCP (Model Context Protocol) servers configured for the AAI project based on Anthropic's official documentation.

## Overview

MCP servers enable Claude to access external tools and data sources. AAI uses several MCP servers to enhance its capabilities:

1. **Semgrep** - Code security analysis
2. **Exa** - Advanced search capabilities
3. **Playwright** - Browser automation
4. **Ref** - Documentation reference tool
5. **Context7** - Context management

## Prerequisites

- Docker installed and running
- Node.js and npm/npx installed
- Required API keys (EXA_API_KEY, SEMGREP_APP_TOKEN)

## Quick Setup

1. **Run the setup script**:
   ```bash
   ./setup_mcp_servers.sh
   ```

2. **Set required environment variables**:
   ```bash
   export EXA_API_KEY='your-exa-api-key'
   export SEMGREP_APP_TOKEN='your-semgrep-token'
   ```

   Or create a `.env` file in the project root:
   ```
   EXA_API_KEY=your-exa-api-key
   SEMGREP_APP_TOKEN=your-semgrep-token
   ```

## Manual Configuration

### Add Semgrep Server
```bash
claude mcp add semgrep -e SEMGREP_APP_TOKEN=$SEMGREP_APP_TOKEN -- docker run -i --rm --init --pull=always -v ${PWD}:/workspace:ro -w /workspace -e SEMGREP_APP_TOKEN ghcr.io/semgrep/mcp:latest -t stdio
```

### Add Exa Server
```bash
claude mcp add exa -e EXA_API_KEY=$EXA_API_KEY -- docker run -i --rm --init --pull=always -e EXA_API_KEY node:18-alpine sh -c "npm install -g exa-mcp-server && exa-mcp-server"
```

### Add Playwright Server
```bash
claude mcp add playwright -- docker run -i --rm --init --pull=always -v ./playwright-data:/tmp/playwright-data mcr.microsoft.com/playwright/mcp:latest
```

### Add Ref Server (HTTP)
```bash
claude mcp add --transport http ref https://api.ref.tools/mcp?apiKey=ref-cf5e4f388d481fe913a6
```

### Add Context7 Server
```bash
claude mcp add context7 -- npx @upstash/context7-mcp@latest
```

## Managing MCP Servers

### List all servers
```bash
claude mcp list
```

### Get details for a specific server
```bash
claude mcp get <server-name>
```

### Remove a server
```bash
claude mcp remove <server-name>
```

### Check server status in Claude
Use the `/mcp` command within Claude Code to check server status and authenticate with remote servers.

## Configuration Scopes

MCP servers can be configured at three scope levels:

1. **Local** (default): Available only to you in the current project
2. **Project**: Shared with everyone via `.mcp.json` file
3. **User**: Available to you across all projects

To specify scope when adding servers:
```bash
claude mcp add <name> -s project <command>  # Project scope
claude mcp add <name> -s user <command>     # User scope
```

## Project Configuration File

The `.mcp.json` file in the project root contains the shared MCP server configurations. This file supports environment variable expansion:

- `${VAR}` - Expands to the value of environment variable VAR
- `${VAR:-default}` - Uses VAR if set, otherwise uses default

## Troubleshooting

### Server Connection Issues

1. **Check Docker is running**:
   ```bash
   docker ps
   ```

2. **Verify environment variables**:
   ```bash
   echo "EXA_API_KEY: ${EXA_API_KEY:+SET}"
   echo "SEMGREP_APP_TOKEN: ${SEMGREP_APP_TOKEN:+SET}"
   ```

3. **Check server logs**:
   Use the `/mcp` command in Claude Code to see detailed error messages.

### Windows-Specific Issues

On native Windows (not WSL), npx commands require the `cmd /c` wrapper:
```bash
claude mcp add my-server -- cmd /c npx -y @some/package
```

### Authentication Issues

For servers requiring OAuth authentication:
1. Use `/mcp` command in Claude Code
2. Select the server requiring authentication
3. Follow the browser authentication flow

## Security Notes

- Never commit API keys or tokens to version control
- Use environment variables for sensitive values
- Be cautious with MCP servers that access the internet (prompt injection risk)
- Only use trusted MCP servers

## Server-Specific Documentation

### Semgrep
- Provides static code analysis and security scanning
- Requires SEMGREP_APP_TOKEN for full functionality
- Runs in Docker with read-only access to workspace

### Exa
- Advanced search capabilities with 10+ specialized tools
- Requires EXA_API_KEY
- Useful for research and documentation tasks
- **📖 See [EXA-MCP-COMPREHENSIVE-GUIDE.md](EXA-MCP-COMPREHENSIVE-GUIDE.md) for complete documentation**
- **🚨 TROUBLESHOOTING**: If Exa fails, see [EXA-MCP-SUCCESS-PATTERN.md](EXA-MCP-SUCCESS-PATTERN.md) for the PROVEN fix

### Playwright
- Browser automation for testing and web scraping
- Stores data in `./playwright-data` directory
- No API key required

### Ref
- Documentation reference tool
- Pre-configured API key included
- HTTP-based server

### Context7
- Context management for conversations
- Runs via npx
- No additional configuration required

## Integration with AAI

The MCP servers integrate with AAI's research engine philosophy:
- **Semgrep**: Ensures code quality and security
- **Exa**: Enhances research capabilities
- **Playwright**: Enables automated testing and web interaction
- **Ref**: Provides quick documentation access
- **Context7**: Maintains conversation context

Use these servers to support the IDEA → RESEARCH → LEARN → PLAN → ANALYZE → EXECUTE → INNOVATE workflow.