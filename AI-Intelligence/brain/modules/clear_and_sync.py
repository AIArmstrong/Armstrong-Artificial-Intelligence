#!/usr/bin/env python3
"""
Clear all Todoist tasks and sync only active CTR tasks
"""
import asyncio
import importlib.util
import re

async def clear_and_sync():
    """Clear Todoist and sync active CTR tasks"""
    print("🧹 Clearing Todoist and Syncing Active CTR Tasks...")
    
    # Import modules
    spec = importlib.util.spec_from_file_location('ctr_todoist_sync', 'ctr-todoist-sync.py')
    ctr_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ctr_module)
    
    spec2 = importlib.util.spec_from_file_location('todoist_mcp_client', 'todoist_mcp_client.py')
    mcp_module = importlib.util.module_from_spec(spec2)
    spec2.loader.exec_module(mcp_module)
    
    # Create clients
    sync_manager = ctr_module.CTRTodoistSync()
    client = mcp_module.TodoistMCPClient()
    
    print("📋 Step 1: Getting all Todoist tasks...")
    
    # Get all tasks from Todoist
    try:
        result = await client._execute_mcp_call("tools/call", {
            "name": "todoist_get_tasks",
            "arguments": {}
        })
        
        # Parse task IDs from the text response
        task_ids = []
        if "content" in result and result["content"]:
            content_text = result["content"][0]["text"]
            # Extract task IDs from the text
            id_matches = re.findall(r'ID: ([A-Za-z0-9]+)', content_text)
            task_ids = id_matches
            
        print(f"Found {len(task_ids)} tasks in Todoist to delete")
        
    except Exception as e:
        print(f"Failed to get Todoist tasks: {str(e)}")
        return
    
    print("🗑️  Step 2: Deleting all Todoist tasks...")
    
    # Delete all existing tasks
    deleted_count = 0
    for task_id in task_ids:
        try:
            success = await client.delete_task(task_id)
            if success:
                deleted_count += 1
                print(f"  ✅ Deleted task {task_id}")
            else:
                print(f"  ❌ Failed to delete task {task_id}")
        except Exception as e:
            print(f"  ❌ Error deleting task {task_id}: {str(e)}")
    
    print(f"📊 Deleted {deleted_count}/{len(task_ids)} tasks")
    
    print("📤 Step 3: Syncing active CTR tasks...")
    
    # Parse CTR tasks and filter to active only
    ctr_tasks = sync_manager.parse_ctr_tasks()
    active_tasks = [t for t in ctr_tasks if t.status != "completed"]
    
    print(f"Found {len(active_tasks)} active CTR tasks to sync")
    
    # Create tasks in Todoist
    success_count = 0
    for i, task in enumerate(active_tasks):
        try:
            print(f"Creating task {i+1}/{len(active_tasks)}: {task.title}")
            todoist_id = await sync_manager._create_todoist_task(task)
            if todoist_id:
                print(f"  ✅ Created with ID: {todoist_id}")
                success_count += 1
                
                # Update sync state
                sync_manager.sync_state["task_mappings"][task.id] = todoist_id
                if task.todoist_added_tags:
                    sync_manager.sync_state["todoist_added_tags"][task.id] = task.todoist_added_tags
            else:
                print(f"  ❌ Failed to create")
        except Exception as e:
            print(f"  ❌ Error creating task: {str(e)}")
    
    # Save sync state
    sync_manager._save_sync_state()
    
    print(f"\n🎉 Complete! Successfully synced {success_count}/{len(active_tasks)} active CTR tasks to clean Todoist")
    print(f"📊 Final count: {success_count} tasks in Todoist (all from active CTR)")

if __name__ == "__main__":
    asyncio.run(clear_and_sync())