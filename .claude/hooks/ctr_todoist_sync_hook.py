#!/usr/bin/env python3
"""
CTR-Todoist Real-Time Sync Hook

Following CLAUDE.md Section 16: Auto-Update System
Triggers bi-directional sync whenever CTR or related files are modified.

Created: 2025-07-29
Author: AAI Intelligence Framework
"""

import sys
import json
import asyncio
import subprocess
from pathlib import Path
from datetime import datetime

def should_trigger_sync(file_path: str) -> bool:
    """
    Determine if file change should trigger sync.
    
    Args:
        file_path (str): Path to modified file
        
    Returns:
        bool: True if sync should be triggered
    """
    sync_triggers = [
        "/Tasks/Task_Repository.md",
        "/Tasks/",
        "todo",
        "task"
    ]
    
    file_path_lower = file_path.lower()
    
    return any(trigger in file_path_lower for trigger in sync_triggers)

async def trigger_sync():
    """Execute CTR-Todoist synchronization."""
    try:
        sync_module_path = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/ctr-todoist-sync.py")
        
        if not sync_module_path.exists():
            print(f"[CTR-Todoist Hook] Sync module not found: {sync_module_path}")
            return
        
        print(f"[{datetime.now()}] Triggering CTR-Todoist sync...")
        
        # Execute sync module
        result = subprocess.run([
            sys.executable, 
            str(sync_module_path)
        ], capture_output=True, text=True, timeout=30)
        
        if result.returncode == 0:
            print(f"[{datetime.now()}] CTR-Todoist sync completed successfully")
        else:
            print(f"[{datetime.now()}] CTR-Todoist sync failed:")
            print(f"STDOUT: {result.stdout}")
            print(f"STDERR: {result.stderr}")
            
    except subprocess.TimeoutExpired:
        print(f"[{datetime.now()}] CTR-Todoist sync timed out after 30 seconds")
    except Exception as e:
        print(f"[{datetime.now()}] CTR-Todoist sync error: {str(e)}")

def main():
    """
    Hook entry point.
    
    Expected arguments:
    - sys.argv[1]: Event type (write, edit, etc.)
    - sys.argv[2]: File path that was modified
    """
    if len(sys.argv) < 3:
        return
    
    event_type = sys.argv[1]
    file_path = sys.argv[2]
    
    # Only trigger on write/edit events
    if event_type not in ['write', 'edit', 'multiedit']:
        return
    
    # Check if this file change should trigger sync
    if not should_trigger_sync(file_path):
        return
    
    print(f"[CTR-Todoist Hook] File change detected: {file_path}")
    print(f"[CTR-Todoist Hook] Event type: {event_type}")
    
    # Run sync asynchronously
    asyncio.run(trigger_sync())

if __name__ == "__main__":
    main()