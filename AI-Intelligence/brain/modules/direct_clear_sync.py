#!/usr/bin/env python3
"""
Direct clear and sync using subprocess calls without async timeout issues
"""
import subprocess
import json
import os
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
        # Execute MCP server
        env = os.environ.copy()
        env["TODOIST_API_TOKEN"] = os.getenv("TODOIST_API_TOKEN")
        
        process = subprocess.run(
            ["npx", "@kydycode/todoist-mcp-server-ext@latest"],
            input=json.dumps(request),
            capture_output=True,
            text=True,
            env=env,
            timeout=30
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
    print(f"Found tasks in Todoist - parsing IDs...")
    
    # Extract task IDs
    import re
    task_ids = re.findall(r'ID: ([A-Za-z0-9]+)', content_text)
    
    print(f"Found {len(task_ids)} tasks to delete")
    return task_ids

def delete_all_tasks():
    """Delete all tasks from Todoist"""
    task_ids = get_all_task_ids()
    
    if not task_ids:
        print("✅ No tasks found - Todoist is already clean")
        return True
    
    print(f"🗑️  Deleting {len(task_ids)} tasks...")
    
    deleted_count = 0
    for i, task_id in enumerate(task_ids):
        print(f"Deleting task {i+1}/{len(task_ids)}: {task_id}")
        
        result = execute_todoist_mcp("todoist_delete_task", {"id": task_id})
        if result is not None:
            deleted_count += 1
            print(f"  ✅ Deleted")
        else:
            print(f"  ❌ Failed")
    
    print(f"📊 Deleted {deleted_count}/{len(task_ids)} tasks")
    return deleted_count == len(task_ids)

def create_active_ctr_tasks():
    """Create active CTR tasks in Todoist"""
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
    
    success_count = 0
    for i, task in enumerate(active_tasks):
        print(f"Creating task {i+1}/{len(active_tasks)}: {task.title[:50]}...")
        
        # Convert to Todoist format
        task_data = task.to_todoist_format("6cVj2Cxc8hh3VwGJ")  # Claude Code Tasks project
        
        # Create task
        result = execute_todoist_mcp("todoist_create_task", task_data)
        
        if result and "content" in result:
            # Extract task ID from response
            content_text = result["content"][0]["text"]
            import re
            id_match = re.search(r"ID: ([A-Za-z0-9]+)", content_text)
            if id_match:
                todoist_id = id_match.group(1)
                print(f"  ✅ Created with ID: {todoist_id}")
                success_count += 1
                
                # Update sync state
                sync_manager.sync_state["task_mappings"][task.id] = todoist_id
            else:
                print(f"  ❌ Created but couldn't extract ID")
        else:
            print(f"  ❌ Failed to create")
    
    # Save sync state
    sync_manager._save_sync_state()
    
    print(f"🎉 Created {success_count}/{len(active_tasks)} active CTR tasks")
    return success_count

def main():
    """Main execution"""
    print("🚀 Clear Todoist and Sync Active CTR Tasks")
    print("=" * 50)
    
    # Step 1: Delete all tasks
    print("\n🗑️  STEP 1: Clearing Todoist...")
    if delete_all_tasks():
        print("✅ Todoist cleared successfully")
    else:
        print("⚠️  Some tasks may not have been deleted")
    
    # Step 2: Create active tasks
    print("\n📤 STEP 2: Creating active CTR tasks...")
    created_count = create_active_ctr_tasks()
    
    print("\n" + "=" * 50)
    print("🎉 OPERATION COMPLETE")
    print(f"📊 Result: {created_count} active CTR tasks now in clean Todoist")

if __name__ == "__main__":
    main()