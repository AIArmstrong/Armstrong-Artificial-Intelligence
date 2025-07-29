#!/usr/bin/env python3
"""
Claude.md Multi-File Operation Hook
Checks if operations involve 3+ files and reminds to reference CLAUDE.md
"""

import json
import sys
import os
from pathlib import Path

def main():
    try:
        # Read hook input from stdin
        input_data = json.load(sys.stdin)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON input: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception:
        # If no stdin input, exit gracefully
        sys.exit(0)
    
    hook_event_name = input_data.get("hook_event_name", "")
    tool_name = input_data.get("tool_name", "")
    tool_input = input_data.get("tool_input", {})
    
    # Always remind to check CLAUDE.md before any operation
    claude_md_reminder = """
🔥 REMINDER: Always check C:\\Users\\Brandon\\AAI\\CLAUDE.md before performing ANY tasks!

The CLAUDE.md file contains:
- System protocols and behavior guidelines
- Windows command requirements
- Module creation protocols
- Research excellence standards
- File organization architecture

🎯 Key reminders:
- Use Windows-based commands when utilizing tools
- Check existing modules before creating new ones
- Follow the 1000-line rule and modular architecture
- Research first, implement second
"""
    
    # Check for file operations
    file_count = 0
    files_involved = []
    
    # Count files based on tool type
    if tool_name in ["Read", "Write", "Edit", "MultiEdit"]:
        if "file_path" in tool_input:
            files_involved.append(tool_input["file_path"])
            file_count = 1
        elif "edits" in tool_input:  # MultiEdit
            file_count = 1
            files_involved.append(tool_input.get("file_path", ""))
    elif tool_name == "Glob":
        # For Glob, we can't predict file count but assume it might be multi-file
        pattern = tool_input.get("pattern", "")
        if "*" in pattern and not pattern.endswith(".md"):
            file_count = 3  # Assume multi-file for glob patterns
    
    # Check session for recent file operations (simple heuristic)
    session_id = input_data.get("session_id", "")
    transcript_path = input_data.get("transcript_path", "")
    
    # If we can access transcript, count recent file operations
    if transcript_path and os.path.exists(transcript_path):
        try:
            with open(transcript_path, 'r', encoding='utf-8') as f:
                # Count recent file operations in last few lines
                lines = f.readlines()
                recent_file_ops = 0
                for line in lines[-10:]:  # Check last 10 operations
                    if any(tool in line for tool in ["Read", "Write", "Edit", "Glob"]):
                        recent_file_ops += 1
                
                if recent_file_ops >= 3:
                    file_count = recent_file_ops
        except:
            pass
    
    # Debug logging
    with open("/tmp/claude_hook_debug.log", "a") as f:
        f.write(f"Hook triggered: {hook_event_name} - Tool: {tool_name}\n")
    
    # Always show reminder for PreToolUse events
    if hook_event_name == "PreToolUse":
        claude_md_path = Path(input_data.get("cwd", "")) / "CLAUDE.md"
        
        # Check for multi-file operations
        if file_count >= 3 or tool_name == "Glob":
            reminder = f"""
🎯 MULTI-FILE OPERATION DETECTED ({file_count}+ files)

📋 MANDATORY PRE-TASK PROTOCOL:
Always read and reference CLAUDE.md file to understand current system capabilities, triggers, and protocols. This file is the definitive guide for all AAI operations and must be consulted before task execution.

File location: {claude_md_path}

This reminder is triggered for operations involving 3+ files to ensure adherence to AAI system protocols.
"""
            
            # Use JSON output for PreToolUse
            output = {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "ask",
                    "permissionDecisionReason": reminder
                }
            }
            print(json.dumps(output))
            sys.exit(0)
        else:
            # Just show the general reminder to stderr
            print(claude_md_reminder, file=sys.stderr)
    elif hook_event_name == "UserPromptSubmit":
        # For UserPromptSubmit, output context to stdout
        print(claude_md_reminder)
    
    sys.exit(0)

if __name__ == "__main__":
    main()