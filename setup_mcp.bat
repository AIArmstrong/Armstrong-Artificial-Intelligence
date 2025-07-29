@echo off
set CLAUDE_CODE_GIT_BASH_PATH=C:\Users\Brandon\Desktop\AI (Artificial Intelligence)\Git\usr\bin\bash.exe
set EXA_API_KEY=c7069ce1-99c6-4daa-9cd4-24c137c6ffe1
set REF_API_KEY=ref-cf5e4f388d481fe913a6

echo Adding EXA MCP server...
claude mcp add exa "docker run -i --rm --init -e EXA_API_KEY node:18-alpine sh -c 'npm install -g exa-mcp-server && exa-mcp-server'"

echo Adding REF MCP server...
claude mcp add ref "npx mcp-remote@0.1.0-0 https://api.ref.tools/mcp --header x-ref-api-key:%REF_API_KEY%"

echo Adding Context7 MCP server...
claude mcp add context7 "npx @upstash/context7-mcp@latest"

echo Checking MCP servers...
claude mcp list

pause