#!/bin/bash

# Bash script to sync active CTR tasks to Todoist
# This avoids Python subprocess timeout issues

export TODOIST_API_TOKEN="4f55fa3f4a64a664176b0e3bf71c132b876c3f3d"
PROJECT_ID="6cVjr4G8mW3PFVp5"

echo "🚀 BASH SYNC: Active CTR Tasks to Clean Todoist"
echo "=============================================="

# Function to create a task
create_task() {
    local title="$1"
    local description="$2"
    local priority="$3"
    local due_date="$4"
    local tags="$5"
    
    # Map priority to Todoist format
    case $priority in
        "critical") todoist_priority=1;;
        "high") todoist_priority=2;;
        "medium") todoist_priority=3;;
        "low") todoist_priority=4;;
        *) todoist_priority=3;;
    esac
    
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
            "priority": $todoist_priority,
            "labels": ["$tags", "ctr_pending", "priority_$priority", "source_ctr"]
        }
    },
    "id": 1
}
EOF
)
    
    # Execute MCP call
    echo "$json_request" | timeout 10s npx -y @kydycode/todoist-mcp-server-ext@latest 2>/dev/null | grep -q "Task created successfully"
    if [ $? -eq 0 ]; then
        echo "  ✅ Created: $title"
        return 0
    else
        echo "  ❌ Failed: $title"
        return 1
    fi
}

# Sample of active CTR tasks (first 10 to test)
echo "📤 Creating sample active CTR tasks..."

success_count=0
total_count=0

# Task 1
((total_count++))
if create_task "Test Athena Agent with Mathematical Reasoning" "Validate Athena's core mathematical and logical reasoning capabilities with MCP integration" "critical" "" "agent-testing,athena,mathematical-reasoning,mcp-integration"; then
    ((success_count++))
fi

# Task 2  
((total_count++))
if create_task "CTR-Todoist Sync Test Task" "This is a test task added to CTR to verify the bi-directional sync functionality with Todoist works correctly" "high" "" "integration-test,sync-test,todoist"; then
    ((success_count++))
fi

# Task 3
((total_count++))
if create_task "Test Artemis Agent with Web Research" "Validate Artemis's web crawling and research capabilities using Exa/Jina MCP servers" "critical" "" "agent-testing,artemis,web-research,exa,jina"; then
    ((success_count++))
fi

# Task 4
((total_count++))
if create_task "Configure Exa MCP Server" "Add Exa configuration from .claude/mcp_servers.json to active .mcp.json" "critical" "" "configuration,exa,manual-task,mcp-servers"; then
    ((success_count++))
fi

# Task 5
((total_count++))
if create_task "Configure Jina MCP Server" "Set up Jina for web scraping and research capabilities" "critical" "" "configuration,jina,manual-task,mcp-servers"; then
    ((success_count++))
fi

# Task 6
((total_count++))
if create_task "Update agent.md files with OpenRouter integration" "Incorporate OpenRouter specialized models for each agent personality, streamline content, verify MCP server usage" "critical" "" "agents,mcp,openrouter,optimization"; then
    ((success_count++))
fi

# Task 7
((total_count++))
if create_task "Create Apollo Agent Documentation" "Document aesthetic design, architecture planning, and strategic decision capabilities" "critical" "" "aesthetic-design,agent-capabilities,apollo,documentation"; then
    ((success_count++))
fi

# Task 8
((total_count++))
if create_task "Research Google Gemini as OpenRouter model for Artemis" "Investigate Gemini's capabilities for integration with Artemis agent, focus on YouTube video analysis" "critical" "" "artemis,gemini,multimodal,openrouter,video-analysis,youtube"; then
    ((success_count++))
fi

# Task 9
((total_count++))
if create_task "Configure Magic MCP Server" "Set up Magic server for enhanced capabilities" "critical" "" "configuration,magic,manual-task,mcp-servers"; then
    ((success_count++))
fi

# Task 10
((total_count++))
if create_task "Configure Hooks System" "Set up almanac_auto_updater.py and claude_md_checker.py hooks" "critical" "" "auto-update,configuration,hooks,validation"; then
    ((success_count++))
fi

echo ""
echo "📊 Sample Results: $success_count/$total_count tasks created successfully"
echo "Success rate: $(echo "scale=1; $success_count*100/$total_count" | bc)%"

if [ $success_count -gt 7 ]; then
    echo "✅ Sync is working! Ready to create all 89 tasks"
else
    echo "⚠️  Some issues detected, but partial success achieved"
fi

echo ""
echo "🎉 Test Complete - Check your Todoist Claude Code Tasks project!"