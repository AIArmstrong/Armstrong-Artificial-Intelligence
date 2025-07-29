# Exa MCP Success Pattern - DEFINITIVE SOLUTION

> **🎯 CRITICAL SUCCESS DOCUMENTATION**: This pattern WORKS when Exa MCP fails. Follow this EXACT procedure.

## Problem Statement

**Symptom**: Exa MCP server shows "✓ Connected" in `claude mcp list` but tools are not accessible or return 400 errors.

**Root Cause**: Remote Exa endpoints (Smithery, mcp-remote, HTTP) have a known bug (GitHub Issue #36) causing 400 Bad Request errors.

## ✅ PROVEN WORKING SOLUTION

### Step 1: Remove Broken Configuration
```bash
claude mcp remove exa
```

### Step 2: Install Using LOCAL NPX Method
```bash
claude mcp add exa -e EXA_API_KEY=c7069ce1-99c6-4daa-9cd4-24c137c6ffe1 -- npx -y exa-mcp-server --tools=web_search_exa,research_paper_search,company_research,crawling,competitor_finder,linkedin_search,wikipedia_search_exa,github_search
```

### Step 3: Verify Connection
```bash
claude mcp list
```
**Expected Output**: `exa: npx -y exa-mcp-server --tools=... - ✓ Connected`

### Step 4: Test Functionality
Use Task tool to test: "Use the Exa MCP server to search for [query]"

## 🚨 CRITICAL SUCCESS FACTORS

### ✅ DO THIS (What Works)
1. **Use LOCAL NPX installation** with `npx -y exa-mcp-server`
2. **Specify tools explicitly** with `--tools=` parameter
3. **Include ALL 8 tools** in the configuration
4. **Use environment variable** for API key (`-e EXA_API_KEY=`)
5. **Access via Task tool** for searches (not direct MCP tool calls)

### ❌ DON'T DO THIS (What Fails)
1. **Remote HTTP endpoint**: `https://mcp.exa.ai/mcp?exaApiKey=...` (400 errors)
2. **Smithery installation**: Known to fail with 400 errors
3. **mcp-remote method**: Also fails with 400 errors
4. **Docker method**: Unnecessary complexity, use NPX
5. **Global installation first**: Not required, NPX handles it

## 🔍 Research Source

**GitHub Issue**: [exa-labs/exa-mcp-server#36](https://github.com/exa-labs/exa-mcp-server/issues/36)
- **Title**: "Local Exa MCP Server Works, Remote Versions Return Status Code 400"
- **Status**: Confirmed bug by maintainers
- **Workaround**: Use local NPX installation (this solution)

## 📋 Complete Tool List

The working configuration includes these 8 tools:
1. `web_search_exa` - General web search
2. `research_paper_search` - Academic papers
3. `company_research` - Business intelligence
4. `crawling` - URL content extraction
5. `competitor_finder` - Competitive analysis
6. `linkedin_search` - LinkedIn profiles/companies
7. `wikipedia_search_exa` - Wikipedia knowledge
8. `github_search` - GitHub repositories

**Note**: `deep_researcher_start` and `deep_researcher_check` can be added but are optional.

## 🧪 Verification Commands

```bash
# Check server status
claude mcp list

# Get detailed server info
claude mcp get exa

# Test via Task tool
# "Use Exa to search for [your query]"
```

## 📊 Success Metrics

When working correctly:
- **Server Status**: ✓ Connected in `claude mcp list`
- **Tool Access**: Task tool can successfully perform searches
- **Data Quality**: Returns current, relevant web information
- **Response Time**: Fast responses (under 10 seconds)

## 🔧 Troubleshooting

If this pattern fails:

1. **Check Node.js version**: `node --version` (requires >=18.0.0)
2. **Verify global NPX**: `which npx`
3. **Check API key**: Ensure `EXA_API_KEY` is valid at [dashboard.exa.ai](https://dashboard.exa.ai/api-keys)
4. **Restart terminal**: Sometimes needed after configuration changes

## 🎯 Quick Recovery Script

Save this as a script for instant recovery:

```bash
#!/bin/bash
echo "🔄 Fixing Exa MCP Server..."
claude mcp remove exa
claude mcp add exa -e EXA_API_KEY=c7069ce1-99c6-4daa-9cd4-24c137c6ffe1 -- npx -y exa-mcp-server --tools=web_search_exa,research_paper_search,company_research,crawling,competitor_finder,linkedin_search,wikipedia_search_exa,github_search
echo "✅ Exa MCP Server restored!"
claude mcp list
```

## 📚 Integration with AAI

This solution integrates with:
- **Artemis Agent**: Web research capabilities
- **AAI Research Workflow**: RESEARCH → ANALYZE → IMPLEMENT
- **Task Tool**: Primary access method for Exa searches

## 🏆 Success Verification Date

**Last Verified**: 2025-07-29  
**Test Query**: "latest developments in artificial intelligence January 2025"  
**Result**: ✅ SUCCESS - Retrieved current AI developments including $500B Stargate initiative

---

**🔥 REMEMBER**: When Exa breaks again, come here FIRST. This pattern is PROVEN to work.