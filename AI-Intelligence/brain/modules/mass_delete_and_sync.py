#!/usr/bin/env python3
"""
Mass delete all Todoist tasks and sync active CTR tasks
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
    """Execute Todoist MCP call directly"""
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
            timeout=15
        )
        
        if process.returncode != 0:
            print(f"MCP call failed: {process.stderr}")
            return None
            
        response = json.loads(process.stdout.strip())
        
        if "error" in response:
            print(f"MCP error: {response['error']}")
            return None
            
        return response.get("result", {})
        
    except Exception as e:
        print(f"Failed to execute MCP call: {str(e)}")
        return None

def get_all_task_ids():
    """Get all task IDs from Todoist"""
    print("📋 Getting all Todoist tasks...")
    
    result = execute_todoist_mcp("todoist_get_tasks")
    if not result or "content" not in result:
        print("❌ Failed to get tasks")
        return []
    
    content_text = result["content"][0]["text"]
    
    # Extract all task IDs
    task_ids = re.findall(r'ID: ([A-Za-z0-9]+)', content_text)
    
    print(f"Found {len(task_ids)} total tasks in Todoist")
    return task_ids

def delete_tasks_batch(task_ids, batch_size=10):
    """Delete tasks in batches"""
    print(f"🗑️  Deleting {len(task_ids)} tasks in batches of {batch_size}...")
    
    deleted_count = 0
    total_batches = (len(task_ids) + batch_size - 1) // batch_size
    
    for i in range(0, len(task_ids), batch_size):
        batch = task_ids[i:i+batch_size]
        batch_num = i//batch_size + 1
        
        print(f"Batch {batch_num}/{total_batches}: Deleting {len(batch)} tasks...")
        
        for task_id in batch:
            result = execute_todoist_mcp("todoist_delete_task", {"id": task_id})
            if result is not None:
                deleted_count += 1
                print(f"  ✅ Deleted {task_id}")
            else:
                print(f"  ❌ Failed to delete {task_id}")
    
    print(f"📊 Deleted {deleted_count}/{len(task_ids)} tasks")
    return deleted_count

def create_ctr_tasks():
    """Create active CTR tasks"""
    print("📤 Creating active CTR tasks...")
    
    # Import sync module
    spec = importlib.util.spec_from_file_location('ctr_todoist_sync', 'ctr-todoist-sync.py')
    ctr_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ctr_module)
    
    # Parse CTR tasks
    sync_manager = ctr_module.CTRTodoistSync()
    ctr_tasks = sync_manager.parse_ctr_tasks()
    active_tasks = [t for t in ctr_tasks if t.status != "completed"]
    
    print(f"Found {len(active_tasks)} active CTR tasks to create")
    
    # Clear sync state for fresh mappings
    sync_manager.sync_state = {
        "last_sync": "2025-07-29",
        "task_mappings": {},
        "todoist_added_tags": {},
        "conflict_log": []
    }
    
    success_count = 0
    batch_size = 10
    total_batches = (len(active_tasks) + batch_size - 1) // batch_size
    
    for i in range(0, len(active_tasks), batch_size):
        batch = active_tasks[i:i+batch_size]
        batch_num = i//batch_size + 1
        
        print(f"\\nBatch {batch_num}/{total_batches}: Creating {len(batch)} tasks...")
        
        for j, task in enumerate(batch):
            task_num = i + j + 1
            print(f"  {task_num}/{len(active_tasks)}: {task.title[:50]}...")
            
            # Convert to Todoist format
            task_data = task.to_todoist_format("6cVj2Cxc8hh3VwGJ")
            
            # Create task
            result = execute_todoist_mcp("todoist_create_task", task_data)
            
            if result and "content" in result:
                content_text = result["content"][0]["text"]
                id_match = re.search(r"ID: ([A-Za-z0-9]+)", content_text)
                if id_match:
                    todoist_id = id_match.group(1)
                    print(f"    ✅ Created with ID: {todoist_id}")
                    success_count += 1
                    
                    # Update sync state
                    sync_manager.sync_state["task_mappings"][task.id] = todoist_id
                    if task.todoist_added_tags:
                        sync_manager.sync_state["todoist_added_tags"][task.id] = task.todoist_added_tags
                else:
                    print(f"    ❌ Created but couldn't extract ID")
            else:
                print(f"    ❌ Failed to create")
    
    # Save sync state
    sync_manager._save_sync_state()
    
    print(f"\\n🎉 Created {success_count}/{len(active_tasks)} active CTR tasks")
    return success_count

def main():
    """Main execution"""
    print("🚀 MASS DELETE AND SYNC OPERATION")
    print("=" * 60)
    
    # Step 1: Get all task IDs
    task_ids = get_all_task_ids()
    if not task_ids:
        print("No tasks found to delete")
    else:
        # Step 2: Delete all tasks
        print(f"\\n🗑️  STEP 1: Deleting all {len(task_ids)} tasks...")
        deleted_count = delete_tasks_batch(task_ids)
        print(f"✅ Deleted {deleted_count} tasks")
    
    # Step 3: Create active CTR tasks
    print("\\n📤 STEP 2: Creating active CTR tasks...")
    created_count = create_ctr_tasks()
    
    print("\\n" + "=" * 60)
    print("🎉 OPERATION COMPLETE")
    print(f"📊 Final Result:")
    print(f"   - Deleted: {deleted_count if task_ids else 0} old tasks")
    print(f"   - Created: {created_count} active CTR tasks")
    print(f"   - Todoist now contains ONLY the {created_count} active CTR tasks")

if __name__ == "__main__":
    main()