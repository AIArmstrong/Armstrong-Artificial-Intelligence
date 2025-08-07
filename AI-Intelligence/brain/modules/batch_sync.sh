#!/bin/bash
# Batch sync of CTR tasks to Todoist

export TODOIST_API_TOKEN="4f55fa3f4a64a664176b0e3bf71c132b876c3f3d"
PROJECT_ID="6cVjr4G8mW3PFVp5"

echo "🚀 Batch Sync: Creating CTR Tasks in Todoist"
echo "=============================================="

# Array of first 10 tasks to test
declare -a tasks=(
    "Test Athena Agent with Mathematical Reasoning|Validate Athena's core mathematical and logical reasoning capabilities with MCP integration|ctr_pending,source_ctr,agent-testing,athena,mathematical-reasoning"
    "CTR-Todoist Sync Test Task|This is a test task added to CTR to verify the bi-directional sync functionality with Todoist works correctly|ctr_pending,source_ctr,sync-test,todoist,integration-test"
    "Test Artemis Agent with Web Research|Validate Artemis's web crawling and research capabilities using Exa/Jina MCP servers|ctr_pending,source_ctr,agent-testing,artemis,web-research"
    "Configure Exa MCP Server|Add Exa configuration from .claude/mcp_servers.json to active .mcp.json|ctr_pending,source_ctr,configuration,exa,mcp-servers"
    "Configure Jina MCP Server|Set up Jina for web scraping and research capabilities|ctr_pending,source_ctr,configuration,jina,mcp-servers"
)

count=0
success=0

for task in "${tasks[@]}"; do
    count=$((count + 1))
    IFS='|' read -r title description labels <<< "$task"
    
    echo "[$count/5] Creating: $title"
    
    # Create JSON request
    json_request=$(cat <<EOF
{
    "jsonrpc": "2.0",
    "method": "tools/call",
    "params": {
        "name": "todoist_create_task",
        "arguments": {
            "content": "$title",
            "description": "$description",
            "projectId": "$PROJECT_ID",
            "labels": ["$labels"]
        }
    },
    "id": 1
}
EOF
)
    
    # Create task
    response=$(echo "$json_request" | timeout 8s npx -y @kydycode/todoist-mcp-server-ext@latest 2>/dev/null)
    
    if [[ $? -eq 0 ]] && [[ "$response" == *"Task created successfully"* ]]; then
        task_id=$(echo "$response" | grep -o 'ID: [A-Za-z0-9]*' | head -1 | cut -d' ' -f2)
        echo "    ✅ Created: $task_id"
        success=$((success + 1))
    else
        echo "    ❌ Failed"
    fi
    
    sleep 1
done

echo "=============================================="
echo "🎉 Batch Complete: $success/$count tasks created"
echo "Check your Todoist 'Claude Code Tasks' project!"