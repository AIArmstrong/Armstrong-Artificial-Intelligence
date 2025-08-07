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

def create_single_task(task_data):
    """Create a single task in Todoist"""
    request = {
        "jsonrpc": "2.0",
        "method": "tools/call",
        "params": {
            "name": "todoist_create_task",
            "arguments": task_data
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
            timeout=10
        )
        
        if process.returncode != 0:
            return None
        
        response = json.loads(process.stdout.strip())
        
        if "error" in response:
            return None
        
        result = response.get("result", {})
        if "content" in result and result["content"]:
            content_text = result["content"][0]["text"]
            id_match = re.search(r"ID: ([A-Za-z0-9]+)", content_text)
            if id_match:
                return id_match.group(1)
        
        return None
        
    except Exception as e:
        return None

def sync_active_tasks():
    """Sync active CTR tasks to clean Todoist"""
    print("📤 Syncing 89 Active CTR Tasks to Clean Todoist...")
    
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
    
    # Clear sync state for fresh start
    sync_manager.sync_state = {
        "last_sync": "2025-07-29",
        "task_mappings": {},
        "todoist_added_tags": {},
        "conflict_log": []
    }
    
    success_count = 0
    failed_tasks = []
    
    for i, task in enumerate(active_tasks):
        print(f"Creating task {i+1}/{len(active_tasks)}: {task.title[:60]}...")
        
        # Convert to Todoist format
        task_data = task.to_todoist_format("6cVj2Cxc8hh3VwGJ")
        
        # Create task
        todoist_id = create_single_task(task_data)
        
        if todoist_id:
            print(f"  ✅ Created with ID: {todoist_id}")
            success_count += 1
            
            # Update sync state
            sync_manager.sync_state["task_mappings"][task.id] = todoist_id
            if task.todoist_added_tags:
                sync_manager.sync_state["todoist_added_tags"][task.id] = task.todoist_added_tags
        else:
            print(f"  ❌ Failed to create")
            failed_tasks.append(task.title)
    
    # Save sync state
    sync_manager._save_sync_state()
    
    print(f"\n🎉 Sync Complete!")
    print(f"📊 Successfully created {success_count}/{len(active_tasks)} active CTR tasks")
    
    if failed_tasks:
        print(f"\n❌ Failed tasks ({len(failed_tasks)}):")
        for task_title in failed_tasks[:5]:  # Show first 5 failures
            print(f"   - {task_title}")
        if len(failed_tasks) > 5:
            print(f"   ... and {len(failed_tasks) - 5} more")
    
    return success_count

if __name__ == "__main__":
    sync_active_tasks()