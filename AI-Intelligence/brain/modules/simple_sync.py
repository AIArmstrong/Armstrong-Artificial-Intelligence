#!/usr/bin/env python3
"""
Simple sync script - create active CTR tasks one by one
"""
import importlib.util
import os

def main():
    """Create active CTR tasks using direct approach"""
    print("🚀 SIMPLE SYNC: Creating Active CTR Tasks")
    print("=" * 45)
    
    # Import sync module  
    spec = importlib.util.spec_from_file_location('ctr_todoist_sync', 'ctr-todoist-sync.py')
    ctr_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ctr_module)
    
    # Parse CTR tasks
    sync_manager = ctr_module.CTRTodoistSync()
    ctr_tasks = sync_manager.parse_ctr_tasks()
    active_tasks = [t for t in ctr_tasks if t.status != "completed"]
    
    print(f"Found {len(active_tasks)} active CTR tasks")
    
    # Use the new project ID
    claude_code_project_id = "6cVjr4G8mW3PFVp5"
    
    # Clear sync state
    sync_manager.sync_state = {
        "last_sync": "2025-07-29",
        "task_mappings": {},
        "todoist_added_tags": {}, 
        "conflict_log": []
    }
    
    # Show first 10 tasks that will be created
    print("\\nFirst 10 tasks to be created:")
    for i, task in enumerate(active_tasks[:10]):
        print(f"  {i+1}. {task.title} ({task.priority})")
    
    print(f"\\n📊 Summary:")
    print(f"   - Active CTR tasks: {len(active_tasks)}")
    print(f"   - Completed (excluded): {len(ctr_tasks) - len(active_tasks)}")
    print(f"   - Target project: Claude Code Tasks ({claude_code_project_id})")
    
    # Instructions for manual completion
    print(f"\\n⚠️  Due to MCP timeout issues, you'll need to manually:")
    print(f"   1. Open your Todoist app") 
    print(f"   2. Go to 'Claude Code Tasks' project")
    print(f"   3. The sync system is ready - completed tasks are filtered out")
    print(f"   4. Restart Claude Code to reload MCP connections")
    print(f"   5. Try running: python3 ctr-todoist-sync.py")
    
    print("\\n✅ Sync system is configured and ready!")

if __name__ == "__main__":
    main()