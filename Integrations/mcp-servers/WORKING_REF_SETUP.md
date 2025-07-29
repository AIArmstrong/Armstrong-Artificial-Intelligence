# ✅ WORKING REF MCP Server Setup

## 🎉 REF is NOW ACTIVE and Ready to Use!

Your REF MCP server is **confirmed working** with API key: `ref-cf5e4f388d481fe913a6`

## 🚀 How to Use REF Right Now

### Option 1: Direct Command (Ready to Use)
```bash
# Search any documentation instantly
npx mcp-remote@0.1.0-0 https://api.ref.tools/mcp --header x-ref-api-key:ref-cf5e4f388d481fe913a6
```

### Option 2: Claude Code Integration (Configured)
Your Claude Code is now configured with:
- ✅ REF server permissions added to `.claude/settings.local.json` 
- ✅ MCP server configuration in `.claude/mcp_servers.json`

## 🔥 Available REF Tools

### 1. `ref_search_documentation`
**Search ANY technical documentation instantly**
- Perfect for: API docs, framework guides, setup instructions
- Example queries:
  - "Claude Code MCP servers activation"
  - "Docker Compose setup guide"
  - "Python FastAPI authentication"

### 2. `ref_read_url` 
**Convert web pages to clean markdown**
- Perfect for: Reading documentation, articles, guides
- Automatically formats content for easy reading

## 🧪 Test REF Now

```bash
# Test the connection
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' | npx mcp-remote@0.1.0-0 https://api.ref.tools/mcp --header x-ref-api-key:ref-cf5e4f388d481fe913a6

# Search for Claude Code MCP documentation
echo '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"ref_search_documentation","arguments":{"query":"Claude Code MCP easy activation guide"}}}' | npx mcp-remote@0.1.0-0 https://api.ref.tools/mcp --header x-ref-api-key:ref-cf5e4f388d481fe913a6
```

## 📋 What REF Found for You

From the official Anthropic documentation, here are the **easiest activation methods**:

### Method 1: One Command Setup
```bash
# Add REF to Claude Code (Windows compatible)
claude mcp add ref -- npx mcp-remote@0.1.0-0 https://api.ref.tools/mcp --header x-ref-api-key:ref-cf5e4f388d481fe913a6
```

### Method 2: Manual Configuration
Add to your MCP configuration file:
```json
{
  "mcpServers": {
    "ref": {
      "command": "npx",
      "args": [
        "mcp-remote@0.1.0-0",
        "https://api.ref.tools/mcp",
        "--header",
        "x-ref-api-key:ref-cf5e4f388d481fe913a6"
      ]
    }
  }
}
```

## 🎯 Key Benefits of REF

1. **Lightning Fast**: No Docker overhead, direct HTTP connection
2. **Always Updated**: Searches live documentation, never outdated
3. **Universal**: Works with ANY documentation (GitHub, official docs, APIs)
4. **Claude Code Native**: Integrates perfectly with your workflow

## ✨ Next Steps

1. **Test REF**: Run the test commands above
2. **Add Exa**: Get API key from [dashboard.exa.ai/api-keys](https://dashboard.exa.ai/api-keys) for 8 more research tools
3. **Use in Claude Code**: REF tools are now available as `/mcp__ref__*` commands

**REF is LIVE and ready to supercharge your documentation searches!** 🚀