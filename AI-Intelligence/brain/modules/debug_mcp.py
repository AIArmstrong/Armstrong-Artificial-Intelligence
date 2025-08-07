#!/usr/bin/env python3
"""
Debug MCP connection and task parsing
"""
import asyncio
import importlib.util
from pathlib import Path

async def debug_mcp():
    """Debug MCP connection"""
    print("🔍 Debugging MCP Connection...")
    
    # Import modules
    try:
        spec = importlib.util.spec_from_file_location('todoist_mcp_client', 'todoist_mcp_client.py')
        mcp_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mcp_module)
        
        spec2 = importlib.util.spec_from_file_location('ctr_todoist_sync', 'ctr-todoist-sync.py')
        ctr_module = importlib.util.module_from_spec(spec2)
        spec2.loader.exec_module(ctr_module)
        
        print("✅ Modules imported successfully")
    except Exception as e:
        print(f"❌ Module import failed: {str(e)}")
        return
    
    # Test CTR parsing
    try:
        sync_manager = ctr_module.CTRTodoistSync()
        ctr_tasks = sync_manager.parse_ctr_tasks()
        
        completed_tasks = [t for t in ctr_tasks if t.status == "completed"]
        active_tasks = [t for t in ctr_tasks if t.status != "completed"]
        
        print(f"✅ CTR parsing: {len(ctr_tasks)} total tasks")
        print(f"   - Active: {len(active_tasks)}")
        print(f"   - Completed: {len(completed_tasks)}")
        
        # Show first few active tasks
        print("   First 3 active tasks:")
        for i, task in enumerate(active_tasks[:3]):
            print(f"      {i+1}. {task.title} ({task.status}, {task.priority})")
            
    except Exception as e:
        print(f"❌ CTR parsing failed: {str(e)}")
        return
    
    # Test MCP client
    try:
        client = mcp_module.TodoistMCPClient()
        print("✅ MCP client created")
        
        # Test simple MCP call
        test_call = await client._execute_mcp_call("tools/call", {
            "name": "todoist_get_projects",
            "arguments": {}
        })
        print(f"✅ MCP call successful: {type(test_call)}")
        if "content" in test_call:
            print(f"   Content type: {type(test_call['content'])}")
            if test_call['content']:
                print(f"   Content preview: {str(test_call['content'])[:200]}...")
        
    except Exception as e:
        print(f"❌ MCP test failed: {str(e)}")
        return

if __name__ == "__main__":
    asyncio.run(debug_mcp())