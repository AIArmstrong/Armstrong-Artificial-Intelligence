#!/usr/bin/env python3
"""
Sync only the 89 active CTR tasks to Todoist
"""
import asyncio
import importlib.util
from dotenv import load_dotenv

# Load environment variables
load_dotenv("/mnt/c/Users/Brandon/AAI/.env")

async def sync_active_tasks():
    """Sync only active CTR tasks"""
    print("📤 Syncing 89 Active CTR Tasks to Todoist...")
    
    # Import modules
    spec = importlib.util.spec_from_file_location('ctr_todoist_sync', 'ctr-todoist-sync.py')
    ctr_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ctr_module)
    
    # Create sync manager and clear previous state
    sync_manager = ctr_module.CTRTodoistSync()
    
    # Clear sync state for fresh start
    sync_manager.sync_state = {
        "last_sync": "2025-07-29",
        "task_mappings": {},
        "todoist_added_tags": {},
        "conflict_log": []
    }
    
    # Parse CTR tasks and filter to active only
    ctr_tasks = sync_manager.parse_ctr_tasks()
    active_tasks = [t for t in ctr_tasks if t.status != "completed"]
    
    print(f"Found {len(active_tasks)} active CTR tasks")
    print(f"Excluded {len(ctr_tasks) - len(active_tasks)} completed tasks")
    
    # Create tasks in batches to avoid timeouts
    success_count = 0
    batch_size = 5
    
    for i in range(0, len(active_tasks), batch_size):
        batch = active_tasks[i:i+batch_size]
        batch_num = i//batch_size + 1
        total_batches = (len(active_tasks) + batch_size - 1) // batch_size
        
        print(f"\n📦 Processing batch {batch_num}/{total_batches} ({len(batch)} tasks)...")
        
        for j, task in enumerate(batch):
            try:
                print(f"  Creating {i+j+1}/{len(active_tasks)}: {task.title[:50]}...")
                todoist_id = await sync_manager._create_todoist_task(task)
                if todoist_id:
                    print(f"    ✅ Created with ID: {todoist_id}")
                    success_count += 1
                    
                    # Update sync state
                    sync_manager.sync_state["task_mappings"][task.id] = todoist_id
                    if task.todoist_added_tags:
                        sync_manager.sync_state["todoist_added_tags"][task.id] = task.todoist_added_tags
                else:
                    print(f"    ❌ Failed to create")
            except Exception as e:
                print(f"    ❌ Error: {str(e)}")
        
        # Short pause between batches
        await asyncio.sleep(1)
    
    # Save sync state
    sync_manager._save_sync_state()
    
    print(f"\n🎉 Sync Complete!")
    print(f"📊 Successfully created {success_count}/{len(active_tasks)} active CTR tasks in Todoist")
    print(f"💾 Sync state saved with {len(sync_manager.sync_state['task_mappings'])} task mappings")

if __name__ == "__main__":
    asyncio.run(sync_active_tasks())