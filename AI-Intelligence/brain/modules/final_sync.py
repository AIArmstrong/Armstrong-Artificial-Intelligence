#!/usr/bin/env python3
"""
Final sync of 89 active CTR tasks using working MCP format
"""
import importlib.util
import json
import subprocess
import os
import re
from dotenv import load_dotenv

# Load environment
load_dotenv("/mnt/c/Users/Brandon/AAI/.env")

# New project ID for clean "Claude Code Tasks" project
CLAUDE_CODE_PROJECT_ID = "6cVjr4G8mW3PFVp5"

def create_task_direct(content, description, labels=None, due_string=None, priority=4):
    """Create task using direct MCP call"""
    if labels is None:
        labels = ["source_ctr"]
    
    task_data = {
        "content": content,
        "description": description,
        "projectId": CLAUDE_CODE_PROJECT_ID,
        "labels": labels
    }
    
    if due_string:
        task_data["due_string"] = due_string
    
    if priority != 4:
        task_data["priority"] = priority
    
    request = json.dumps({
        "jsonrpc": "2.0",
        "method": "tools/call",
        "params": {
            "name": "todoist_create_task",
            "arguments": task_data
        },
        "id": 1
    })
    
    try:
        env = os.environ.copy()
        env["TODOIST_API_TOKEN"] = os.getenv("TODOIST_API_TOKEN")
        
        process = subprocess.run(
            ["npx", "-y", "@kydycode/todoist-mcp-server-ext@latest"],
            input=request,
            capture_output=True,
            text=True,
            env=env,
            timeout=8
        )
        
        if process.returncode != 0:
            return None
        
        response = json.loads(process.stdout.strip())
        
        if "error" in response:
            return None
        
        # Extract task ID from response
        result = response.get("result", {})
        if "content" in result and result["content"]:
            content_text = result["content"][0]["text"]
            id_match = re.search(r"ID: ([A-Za-z0-9]+)", content_text)
            if id_match:
                return id_match.group(1)
        
        return None
        
    except Exception as e:
        return None

def main():
    """Sync all 89 active CTR tasks"""
    print("🚀 Final Sync: 89 Active CTR Tasks → Clean Todoist")
    print("=" * 60)
    
    # Import CTR sync module
    spec = importlib.util.spec_from_file_location('ctr_todoist_sync', 'ctr-todoist-sync.py')
    ctr_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ctr_module)
    
    # Parse active tasks
    sync_manager = ctr_module.CTRTodoistSync()
    ctr_tasks = sync_manager.parse_ctr_tasks()
    active_tasks = [t for t in ctr_tasks if t.status != "completed"]
    
    print(f"📋 Found {len(active_tasks)} active CTR tasks to sync")
    print(f"🗑️  Excluded {len(ctr_tasks) - len(active_tasks)} completed tasks")
    print(f"🎯 Target: Claude Code Tasks project ({CLAUDE_CODE_PROJECT_ID})")
    
    # Clear sync state
    sync_manager.sync_state = {
        "last_sync": "2025-07-30",
        "task_mappings": {},
        "todoist_added_tags": {},
        "conflict_log": []
    }
    
    success_count = 0
    failed_count = 0
    
    print("\\n📤 Creating tasks...")
    
    for i, task in enumerate(active_tasks):
        task_num = i + 1
        print(f"[{task_num:2d}/{len(active_tasks)}] {task.title[:55]}...")
        
        # Convert CTR task to Todoist format
        todoist_format = task.to_todoist_format(CLAUDE_CODE_PROJECT_ID)
        
        # Create task
        todoist_id = create_task_direct(
            content=todoist_format["content"],
            description=todoist_format["description"],
            labels=todoist_format["labels"],
            due_string=todoist_format.get("due_string"),
            priority=todoist_format["priority"]
        )
        
        if todoist_id:
            print(f"      ✅ Created: {todoist_id}")
            success_count += 1
            
            # Update sync state
            sync_manager.sync_state["task_mappings"][task.id] = todoist_id
            if task.todoist_added_tags:
                sync_manager.sync_state["todoist_added_tags"][task.id] = task.todoist_added_tags
        else:
            print(f"      ❌ Failed")
            failed_count += 1
    
    # Save sync state
    sync_manager._save_sync_state()
    
    print("\\n" + "=" * 60)
    print("🎉 SYNC COMPLETE!")
    print(f"📊 Results:")
    print(f"   ✅ Created: {success_count} tasks")
    print(f"   ❌ Failed:  {failed_count} tasks")
    print(f"   📈 Success Rate: {(success_count/len(active_tasks)*100):.1f}%")
    print(f"\\n🎯 Your clean Todoist now contains exactly {success_count} active CTR tasks!")

if __name__ == "__main__":
    main()