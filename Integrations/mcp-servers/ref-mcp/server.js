const express = require('express');
const { createProxyMiddleware } = require('http-proxy-middleware');
const { spawn } = require('child_process');

const app = express();
const PORT = 8080;

// Health check endpoint
app.get('/health', (req, res) => {
  res.json({ status: 'OK', service: 'ref-mcp-server', timestamp: new Date().toISOString() });
});

// Start the ref-tools MCP server as a child process
let mcpProcess;

function startMCPServer() {
  console.log('Starting Ref Tools MCP Server...');
  
  mcpProcess = spawn('npx', ['ref-tools-mcp@latest', '--stdio'], {
    stdio: ['pipe', 'pipe', 'pipe'],
    env: {
      ...process.env,
      NODE_ENV: 'production'
    }
  });

  mcpProcess.stdout.on('data', (data) => {
    console.log(`MCP Server: ${data}`);
  });

  mcpProcess.stderr.on('data', (data) => {
    console.error(`MCP Server Error: ${data}`);
  });

  mcpProcess.on('close', (code) => {
    console.log(`MCP Server exited with code ${code}`);
    // Restart after 5 seconds if it crashes
    if (code !== 0) {
      setTimeout(startMCPServer, 5000);
    }
  });
}

// Handle MCP protocol messages
app.use(express.json());

app.post('/mcp', (req, res) => {
  if (!mcpProcess) {
    return res.status(500).json({ error: 'MCP Server not running' });
  }

  // Forward MCP messages to the stdio-based server
  const message = JSON.stringify(req.body) + '\n';
  mcpProcess.stdin.write(message);

  // This is a simplified implementation
  // In a real scenario, you'd need proper message handling
  res.json({ status: 'Message sent to MCP server' });
});

// Graceful shutdown
process.on('SIGTERM', () => {
  console.log('Shutting down...');
  if (mcpProcess) {
    mcpProcess.kill();
  }
  process.exit(0);
});

// Start the server
app.listen(PORT, () => {
  console.log(`Ref MCP Server wrapper listening on port ${PORT}`);
  startMCPServer();
});