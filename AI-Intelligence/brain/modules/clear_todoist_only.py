#!/usr/bin/env python3
"""
Clear all Todoist tasks only
"""
import asyncio
import importlib.util
import re
from dotenv import load_dotenv

# Load environment variables
load_dotenv("/mnt/c/Users/Brandon/AAI/.env")

async def clear_todoist():
    """Clear all Todoist tasks"""
    print("🧹 Clearing All Todoist Tasks...")
    
    # Import MCP client
    spec = importlib.util.spec_from_file_location('todoist_mcp_client', 'todoist_mcp_client.py')
    mcp_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mcp_module)
    
    client = mcp_module.TodoistMCPClient()
    
    print("📋 Getting all Todoist tasks...")
    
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
            print(f"Response preview: {content_text[:300]}...")
            
            # Extract task IDs from the text
            id_matches = re.findall(r'ID: ([A-Za-z0-9]+)', content_text)
            task_ids = id_matches
            
        print(f"Found {len(task_ids)} tasks to delete")
        
        if not task_ids:
            print("✅ No tasks found - Todoist is already empty")
            return
        
    except Exception as e:
        print(f"❌ Failed to get Todoist tasks: {str(e)}")
        return
    
    print("🗑️  Deleting tasks...")
    
    # Delete tasks in batches to avoid timeout
    deleted_count = 0
    batch_size = 10
    
    for i in range(0, len(task_ids), batch_size):
        batch = task_ids[i:i+batch_size]
        print(f"Deleting batch {i//batch_size + 1} ({len(batch)} tasks)...")
        
        for task_id in batch:
            try:
                success = await client.delete_task(task_id)
                if success:
                    deleted_count += 1
                    print(f"  ✅ Deleted {task_id}")
                else:
                    print(f"  ❌ Failed to delete {task_id}")
            except Exception as e:
                print(f"  ❌ Error deleting {task_id}: {str(e)}")
    
    print(f"🎉 Deleted {deleted_count}/{len(task_ids)} tasks from Todoist")

if __name__ == "__main__":
    asyncio.run(clear_todoist())