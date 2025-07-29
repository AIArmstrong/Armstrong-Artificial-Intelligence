# Exa MCP Comprehensive Guide

Exa MCP Server enables AI assistants like Claude to perform real-time web searches through the Exa Search API, allowing them to access up-to-date information from the internet in a controlled manner. It is open-source, checkout [GitHub](https://github.com/exa-labs/exa-mcp-server/).

## Version Information

- **Current Version**: 2.0.1
- **Node.js Requirement**: >=18.0.0
- **Package Type**: ESM Module
- **Dependencies**: @modelcontextprotocol/sdk, axios, zod

## Architecture & Features

**Core Capabilities**:
- Web search with content extraction
- Academic paper and research search
- Twitter/X.com search capabilities
- Company and competitor research
- LinkedIn profile and company search
- GitHub repository search
- Wikipedia knowledge retrieval

## Remote Exa MCP

Connect directly to Exa's hosted MCP server (instead of running it locally).

### Remote Exa MCP URL

```
https://mcp.exa.ai/mcp?exaApiKey=your-exa-api-key
```

Get your API key from [dashboard.exa.ai/api-keys](https://dashboard.exa.ai/api-keys).

### Claude Desktop Configuration

Add this to your Claude Desktop configuration file:

```json
{
  "mcpServers": {
    "exa": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://mcp.exa.ai/mcp?exaApiKey=your-exa-api-key"
      ]
    }
  }
}
```

## Available Tools

Exa MCP includes several specialized search tools:

| Tool                    | Description                                                                                                                                                                 |
| ----------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `deep_researcher_start` | Start a smart AI researcher for complex questions. The AI will search the web, read many sources, and think deeply about your question to create a detailed research report |
| `deep_researcher_check` | Check if your research is ready and get the results. Use this after starting a research task to see if it's done and get your comprehensive report                          |
| `web_search_exa`        | Performs real-time web searches with optimized results and content extraction                                                                                               |
| `research_paper_search` | Specialized search focused on academic papers and research content                                                                                                          |
| `company_research`      | Comprehensive company research tool that crawls company websites to gather detailed information about businesses                                                            |
| `crawling`              | Extracts content from specific URLs, useful for reading articles, PDFs, or any web page when you have the exact URL                                                         |
| `competitor_finder`     | Identifies competitors of a company by searching for businesses offering similar products or services                                                                       |
| `linkedin_search`       | Search LinkedIn for companies and people using Exa AI. Simply include company names, person names, or specific LinkedIn URLs in your query                                  |
| `wikipedia_search_exa`  | Search and retrieve information from Wikipedia articles on specific topics, giving you accurate, structured knowledge from the world's largest encyclopedia                 |
| `github_search`         | Search GitHub repositories using Exa AI - performs real-time searches on GitHub.com to find relevant repositories, issues, and GitHub accounts                              |

## Usage Examples

Once configured, you can ask Claude to perform searches:

* "Find and analyze recent research papers about climate change solutions"
* "Research the company exa.ai and find information about their pricing"
* "Find competitors for a company that provides web search API services"
* "Start a deep research project on the impact of artificial intelligence on healthcare, then check when it's complete to get a comprehensive report"

## Local Installation

### Prerequisites

* [Node.js](https://nodejs.org/) v18 or higher.
* [Claude Desktop](https://claude.ai/download) installed (optional). Exa MCP also works with other MCP-compatible clients like Cursor, Windsurf, and more).
* An [Exa API key](https://dashboard.exa.ai/api-keys).

### Installation Methods

#### Method 1: Global NPM Installation (Recommended)
```bash
# Install globally for persistent use
npm install -g exa-mcp-server

# Run the server
exa-mcp-server
```

#### Method 2: NPX Direct Execution
```bash
# Run directly without installation
npx exa-mcp-server

# Run with specific tools enabled
npx exa-mcp-server --tools=web_search_exa,research_paper_search
```

#### Method 3: Smithery CLI Installation
```bash
# Install via Smithery for Claude integration
npx -y @smithery/cli install exa --client claude
```

To specify which tools to enable:

```bash
# Enable only web search
npx exa-mcp-server --tools=web_search

# Enable multiple tools
npx exa-mcp-server --tools=web_search,research_paper_search,twitter_search

# Enable deep researcher tools
npx exa-mcp-server --tools=deep_researcher_start,deep_researcher_check

# List all available tools
npx exa-mcp-server --list-tools
```

## Configuring Claude Desktop

To configure Claude Desktop to use Exa MCP:

1. **Enable Developer Mode in Claude Desktop**
   * Open Claude Desktop
   * Click on the top-left menu
   * Enable Developer Mode

2. **Open the Configuration File**

   * After enabling Developer Mode, go to Settings
   * Navigate to the Developer Option
   * Click "Edit Config" to open the configuration file

   Alternatively, you can open it directly:

   **macOS:**

   ```bash
   code ~/Library/Application\ Support/Claude/claude_desktop_config.json
   ```

   **Windows:**

   ```powershell
   code %APPDATA%\Claude\claude_desktop_config.json
   ```

3. **Add Exa MCP Configuration**

   Add the following to your configuration:

   ```json
   {
     "mcpServers": {
       "exa": {
         "command": "npx",
         "args": [
           "-y",
          "exa-mcp-server"
          ],
         "env": {
           "EXA_API_KEY": "your-api-key-here"
         }
       }
     }
   }
   ```

   Replace `your-api-key-here` with your actual Exa API key. You can get your [Exa API here](https://dashboard.exa.ai/api-keys).

4. **Enabling Specific Tools**

   To enable only specific tools:

   ```json
   {
     "mcpServers": {
       "exa": {
         "command": "npx",
         "args": [
           "-y",
           "exa-mcp-server",
           "--tools=web_search,research_paper_search"
         ],
         "env": {
           "EXA_API_KEY": "your-api-key-here"
         }
       }
     }
   }
   ```

   To enable deep researcher tools:

   ```json
   {
     "mcpServers": {
       "exa": {
         "command": "npx",
         "args": [
           "-y",
           "exa-mcp-server",
           "--tools=deep_researcher_start,deep_researcher_check"
         ],
         "env": {
           "EXA_API_KEY": "your-api-key-here"
         }
       }
     }
   }
   ```

5. **Restart Claude Desktop**
   * Completely quit Claude Desktop (not just close the window)
   * Start Claude Desktop again
   * Look for the 🔌 icon to verify the Exa server is connected

## Claude Code Configuration

For Claude Code (command-line interface), use these configurations:

### Method 1: Remote HTTP Endpoint (Recommended for WSL2/Linux)

```bash
# Add Exa using remote HTTP endpoint
claude mcp add-json exa -s project '{
  "type": "http",
  "url": "https://mcp.exa.ai/mcp?exaApiKey=your-exa-api-key"
}'
```

### Method 2: NPX Local Installation

```bash
# Add Exa using local NPX installation
claude mcp add exa -e EXA_API_KEY=your-api-key -- npx -y exa-mcp-server

# Alternative: Global installation first (recommended)
npm install -g exa-mcp-server
claude mcp add exa -e EXA_API_KEY=your-api-key -- exa-mcp-server

# Using Smithery CLI
npx -y @smithery/cli install exa --client claude
```

### Method 3: Docker Container

```bash
# Add Exa using Docker container
claude mcp add-json exa -s project '{
  "command": "docker",
  "args": [
    "run", "-i", "--rm", "--init", "--pull=always",
    "-e", "EXA_API_KEY",
    "node:18-alpine",
    "sh", "-c",
    "npm install -g exa-mcp-server && exa-mcp-server"
  ],
  "env": {
    "EXA_API_KEY": "your-exa-api-key"
  }
}'
```

## Verification and Testing

After configuration, verify Exa MCP is working:

```bash
# List all MCP servers
claude mcp list

# Get Exa server details
claude mcp get exa

# Check server status
claude mcp health
```

The output should show Exa as "✓ Connected".

## Integration with AAI Agents

### Artemis Agent Integration

Exa MCP is specifically integrated with the Artemis agent for:
- Multi-source web research coordination
- Competitive intelligence gathering
- Information synthesis and validation
- Strategic market analysis

### Usage in AAI Workflows

Exa supports the AAI research workflow:
- **RESEARCH**: Multi-source intelligence gathering
- **ANALYZE**: Cross-validated information synthesis  
- **IMPLEMENT**: Evidence-based decision making

## Troubleshooting

### Common Issues

1. **Server Not Found**
   * Ensure the npm package is correctly installed: `npm list -g exa-mcp-server`
   * Check Node.js version: `node --version` (requires >=18.0.0)
   * Verify npm link: `npm link exa-mcp-server`
   * For remote endpoint, verify URL is accessible

2. **API Key Issues**
   * Confirm your EXA_API_KEY is valid
   * Make sure there are no spaces or quotes around the API key
   * Check API key quota and permissions at [dashboard.exa.ai](https://dashboard.exa.ai/api-keys)

3. **Connection Problems**
   * Restart Claude Desktop completely (not just close window)
   * For Claude Code, restart the terminal session
   * Check internet connectivity
   * Verify MCP server process is running: `ps aux | grep exa-mcp-server`

4. **Tools Not Available**
   * Verify MCP server shows as "Connected" in `claude mcp list`
   * Check that tools are enabled with `--tools` parameter if using selective enabling
   * Ensure API key has sufficient permissions for requested tools
   * Check application logs for detailed error messages

5. **Configuration Syntax Errors**
   * Validate JSON configuration syntax
   * Ensure proper escaping of special characters in API keys
   * Verify command and args arrays are properly formatted

6. **Performance Issues**
   * Check API rate limits and quotas
   * Monitor network latency
   * Consider using selective tool enabling to reduce overhead

### WSL2/Linux Specific Issues

1. **Docker Permission Issues**
   ```bash
   sudo usermod -aG docker $USER
   newgrp docker
   ```

2. **NPX Installation Issues**
   ```bash
   npm cache clean --force
   npm install -g exa-mcp-server
   ```

3. **Environment Variable Issues**
   ```bash
   # Verify environment variable is set
   echo $EXA_API_KEY
   
   # Export in current session
   export EXA_API_KEY=your-api-key
   ```

### Performance Optimization

For best performance in WSL2/Linux environments:

1. **Use Remote HTTP Endpoint** (fastest startup)
2. **Cache NPX packages** globally for local installation
3. **Use environment variables** instead of inline API keys
4. **Enable only required tools** to reduce overhead

## Security Considerations

* **API Key Storage**: Store API keys in environment variables, not in configuration files
* **Access Control**: Limit API key permissions to required tools only
* **Network Security**: Remote endpoints use HTTPS encryption
* **Container Security**: Docker containers run with minimal privileges

## Development & Contribution

### Building from Source
```bash
# Clone repository
git clone https://github.com/exa-labs/exa-mcp-server.git
cd exa-mcp-server

# Install dependencies
npm install

# Build the project
npm run build

# Run in development mode
npm run dev
```

### Available Scripts
- `npm run build` - Build the project
- `npm run dev` - Run development server with hot reload
- `npm run prepare` - Prepare build for distribution

## Additional Resources

* [Exa MCP Server GitHub Repository](https://github.com/exa-labs/exa-mcp-server/)
* [Exa API Documentation](https://docs.exa.ai/)
* [Model Context Protocol Specification](https://modelcontextprotocol.io/)
* [Claude Code MCP Documentation](https://docs.anthropic.com/en/docs/claude-code/mcp)
* [Smithery CLI Documentation](https://smithery.ai/)
* [NPM Package](https://www.npmjs.com/package/exa-mcp-server)

## AAI Integration Notes

This documentation is part of the AAI (Armstrong Artificial Intelligence) system documentation. Exa MCP integration supports AAI's mission to transform ideas into implementation through systematic research, analysis, and execution.

**Last Updated**: 2025-07-29  
**Exa MCP Version**: 2.0.1  
**Documentation Version**: 1.1  
**Status**: Active - Production Ready

### Release Notes v1.1
- Enhanced installation methods with Smithery CLI support
- Added comprehensive troubleshooting section with diagnostic commands
- Included development and build information from GitHub repository
- Updated with latest package dependencies (v2.0.1)
- Improved configuration examples and error handling guidance