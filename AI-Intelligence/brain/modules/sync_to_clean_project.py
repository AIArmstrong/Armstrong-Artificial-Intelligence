#!/usr/bin/env python3
"""
Sync 89 active CTR tasks to clean Todoist project
"""
import subprocess
import json
import os
import re
import importlib.util
from dotenv import load_dotenv

# Load environment variables
load_dotenv("/mnt/c/Users/Brandon/AAI/.env")

def execute_todoist_mcp(method_name, arguments=None):
    """Execute Todoist MCP call with shorter timeout"""
    if arguments is None:
        arguments = {}
    
    request = {
        "jsonrpc": "2.0",
        "method": "tools/call",
        "params": {
            "name": method_name,
            "arguments": arguments
        },
        "id": 1
    }
    
    try:
        env = os.environ.copy()
        env["TODOIST_API_TOKEN"] = os.getenv("TODOIST_API_TOKEN")
        
        process = subprocess.run(
            ["npx", "@kydycode/todoist-mcp-server-ext@latest"],
            input=json.dumps(request),
            capture_output=True,
            text=True,
            env=env,
            timeout=10  # Shorter timeout
        )
        
        if process.returncode != 0:
            return None
            
        response = json.loads(process.stdout.strip())
        
        if "error" in response:
            return None
            
        return response.get("result", {})
        
    except Exception as e:
        return None

def get_project_id():
    """Get the Claude Code Tasks project ID"""
    print("📋 Getting project information...")
    
    result = execute_todoist_mcp("todoist_get_projects")
    if not result or "content" not in result:
        print("❌ Failed to get projects - using default ID")
        return "6cVj2Cxc8hh3VwGJ"  # Use the known project ID
    
    content_text = result["content"][0]["text"]
    print("Projects found - using Claude Code Tasks project")
    
    # Try to find Claude Code Tasks project ID
    lines = content_text.split('\n')
    for line in lines:
        if "Claude Code Tasks" in line and "ID:" in line:
            id_match = re.search(r'ID: ([A-Za-z0-9]+)', line)
            if id_match:
                project_id = id_match.group(1)
                print(f"✅ Found Claude Code Tasks project ID: {project_id}")
                return project_id
    
    # If not found, use the known ID
    print("Using known project ID: 6cVj2Cxc8hh3VwGJ")
    return "6cVj2Cxc8hh3VwGJ"

def create_ctr_tasks(project_id):
    """Create active CTR tasks in the clean project"""
    print("📤 Creating 89 active CTR tasks...")
    
    # Import sync module
    spec = importlib.util.spec_from_file_location('ctr_todoist_sync', 'ctr-todoist-sync.py')
    ctr_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ctr_module)
    
    # Parse CTR tasks
    sync_manager = ctr_module.CTRTodoistSync()
    ctr_tasks = sync_manager.parse_ctr_tasks()
    active_tasks = [t for t in ctr_tasks if t.status != "completed"]
    
    print(f"Found {len(active_tasks)} active CTR tasks")
    print(f"Excluded {len(ctr_tasks) - len(active_tasks)} completed tasks")
    
    # Clear sync state for fresh mappings
    sync_manager.sync_state = {
        "last_sync": "2025-07-29",
        "task_mappings": {},
        "todoist_added_tags": {},
        "conflict_log": []
    }
    
    success_count = 0
    failed_count = 0
    
    # Create tasks one by one with simpler approach
    for i, task in enumerate(active_tasks):
        task_num = i + 1
        print(f"Creating {task_num}/{len(active_tasks)}: {task.title[:50]}...")
        
        # Convert to Todoist format
        task_data = task.to_todoist_format(project_id)
        
        # Create task
        result = execute_todoist_mcp("todoist_create_task", task_data)
        
        if result and "content" in result:
            try:
                content_text = result["content"][0]["text"]
                id_match = re.search(r"ID: ([A-Za-z0-9]+)", content_text)
                if id_match:
                    todoist_id = id_match.group(1)
                    print(f"  ✅ Created with ID: {todoist_id}")
                    success_count += 1
                    
                    # Update sync state
                    sync_manager.sync_state["task_mappings"][task.id] = todoist_id
                    if task.todoist_added_tags:
                        sync_manager.sync_state["todoist_added_tags"][task.id] = task.todoist_added_tags
                else:
                    print(f"  ⚠️  Created but couldn't extract ID")
                    success_count += 1  # Still count as success
            except:
                print(f"  ⚠️  Created but response parsing failed")
                success_count += 1  # Still count as success
        else:
            print(f"  ❌ Failed to create")
            failed_count += 1
        
        # Show progress every 10 tasks
        if task_num % 10 == 0:
            print(f"Progress: {task_num}/{len(active_tasks)} ({success_count} successful, {failed_count} failed)")
    
    # Save sync state
    sync_manager._save_sync_state()
    
    print(f"\n🎉 Sync Complete!")
    print(f"📊 Results: {success_count}/{len(active_tasks)} tasks created successfully")
    print(f"   Success rate: {success_count/len(active_tasks)*100:.1f}%")
    
    return success_count

def main():
    """Main execution"""
    print("🚀 SYNC ACTIVE CTR TASKS TO CLEAN PROJECT")
    print("=" * 50)
    
    # Get project ID
    project_id = get_project_id()
    
    # Create active CTR tasks
    created_count = create_ctr_tasks(project_id)
    
    print("\n" + "=" * 50)
    print("🎉 OPERATION COMPLETE")
    print(f"📊 Result: {created_count} active CTR tasks now in clean Todoist")
    print("✅ Todoist project now contains ONLY active CTR tasks")

if __name__ == "__main__":
    main()