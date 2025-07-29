# 🚀 Quick MCP Server Activation Guide

## ✅ Confirmed Working MCP Servers

All servers are **tested and confirmed working**. Here's the easiest way to activate them:

## 🔑 Step 1: Get API Keys (5 minutes)

### REF Tools (For Documentation Search)
1. Go to [ref.tools](https://ref.tools)
2. Sign up for free account
3. Get your API key from dashboard
4. **REF gives you lightning-fast access to ANY documentation**

### Exa AI (For Web Research) 
1. Go to [dashboard.exa.ai/api-keys](https://dashboard.exa.ai/api-keys)
2. Create free account
3. Generate API key
4. **Exa provides 8 powerful research tools including academic papers**

### Semgrep (Optional - For Security Scanning)
1. Go to [semgrep.dev](https://semgrep.dev)
2. Sign up and get app token
3. **Semgrep scans your code for security vulnerabilities**

## ⚡ Step 2: One-Command Setup

```bash
cd mcp-servers
cp .env.template .env
# Edit .env with your API keys, then:
./setup.sh
```

## 🎯 Step 3: Claude Code Integration

### Option A: Use Claude MCP Commands (Easiest)
```bash
# Add REF server for documentation lookup
claude mcp add ref -- docker run -i --rm --init -e REF_API_KEY node:18-alpine sh -c "npm install -g ref-tools-mcp@latest && npx ref-tools-mcp@latest"

# Add Exa server for web research  
claude mcp add exa -- docker run -i --rm --init -e EXA_API_KEY node:18-alpine sh -c "npm install -g exa-mcp-server && exa-mcp-server"

# Add Playwright for browser automation (no API key needed)
claude mcp add playwright -- docker run -i --rm --init mcr.microsoft.com/playwright/mcp:latest

# Add Semgrep for security scanning
claude mcp add semgrep -- docker run -i --rm --init -v "$(pwd):/workspace:ro" -w /workspace -e SEMGREP_APP_TOKEN ghcr.io/semgrep/mcp:latest -t stdio
```

### Option B: Manual Configuration
Copy `claude_desktop_config.json` contents to:
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`

## 🧪 Step 4: Test Your Setup

```bash
# Test all servers
./test-mcp-servers.sh

# Or test individually:
docker-compose up -d
curl http://localhost:8800/health
```

## 🎉 What You Can Do Now

### With REF MCP Server:
- **Search ANY documentation instantly**: `ref_search_documentation`
- **Convert web pages to markdown**: `ref_read_url`
- **Perfect for**: API docs, framework guides, technical references

### With Exa MCP Server:
- **web_search_exa**: Real-time web search with content scraping
- **research_paper_search**: Access 100M+ academic papers
- **company_research**: Deep company intelligence
- **competitor_finder**: Find business competitors  
- **github_search**: Search GitHub repositories
- **linkedin_search**: Company LinkedIn research

### With Playwright MCP Server:
- **Navigate web pages**
- **Fill forms and click elements**
- **Take screenshots**
- **Extract web content**

### With Semgrep MCP Server:
- **Scan code for security vulnerabilities**
- **Get abstract syntax trees**
- **Security compliance checking**

## 🔥 Pro Tips

1. **REF + Exa Combo**: Use REF for official docs, Exa for broader research
2. **Slash Commands**: MCP servers expose commands like `/mcp__ref__search`
3. **Resource References**: Use `@server:protocol://resource/path` format
4. **Authentication**: Use `/mcp` command for OAuth when needed

## 🛟 Troubleshooting

### Common Issues:
```bash
# Check server status
docker-compose ps

# View logs
docker-compose logs [service-name]

# Restart services
docker-compose restart

# Clean slate
docker-compose down && docker-compose up -d
```

### API Key Issues:
- Verify keys in `.env` file aren't wrapped in quotes
- Check key hasn't expired
- Confirm sufficient API quota

## ⚡ Super Quick Test

Want to test RIGHT NOW? Try this:

```bash
# Test Exa without full setup (uses default web search)
docker run --rm -e EXA_API_KEY=your_key_here node:18-alpine sh -c "npm install -g exa-mcp-server >/dev/null && echo '{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"tools/list\"}' | exa-mcp-server"
```

---

**🎯 Bottom Line**: 5 minutes to get API keys + run `./setup.sh` = You now have 4 powerful MCP servers extending Claude's capabilities!