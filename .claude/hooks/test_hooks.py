#!/usr/bin/env python3
"""
Hook Testing Script
Tests all AAI hooks with proper input/output according to Anthropic documentation
"""

import json
import sys
import subprocess
import tempfile
import os
from pathlib import Path

def test_claude_md_checker():
    """Test the claude_md_checker.py hook"""
    print("Testing claude_md_checker.py...")
    
    # Test PreToolUse hook
    test_input = {
        "session_id": "test123",
        "transcript_path": "/tmp/test.jsonl",
        "cwd": "C:/Users/Brandon/AAI",
        "hook_event_name": "PreToolUse",
        "tool_name": "Glob",
        "tool_input": {
            "pattern": "**/*.py"
        }
    }
    
    try:
        result = subprocess.run([
            "python3", 
            "/mnt/c/Users/Brandon/AAI/.claude/hooks/claude_md_checker.py"
        ], 
        input=json.dumps(test_input), 
        text=True, 
        capture_output=True, 
        timeout=30
        )
        
        print(f"Exit code: {result.returncode}")
        print(f"Stdout: {result.stdout}")
        print(f"Stderr: {result.stderr}")
        
        if result.returncode == 0:
            print("✅ claude_md_checker.py test PASSED")
        else:
            print("❌ claude_md_checker.py test FAILED")
        
    except Exception as e:
        print(f"❌ claude_md_checker.py test ERROR: {e}")

def test_almanac_auto_updater():
    """Test the almanac_auto_updater.py hook"""
    print("\nTesting almanac_auto_updater.py...")
    
    # Create a temporary test file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write("# Test file for almanac updater\ndef test_function():\n    pass\n")
        temp_file_path = f.name
    
    try:
        # Test PostToolUse hook
        test_input = {
            "session_id": "test123",
            "transcript_path": "/tmp/test.jsonl",
            "cwd": "C:/Users/Brandon/AAI",
            "hook_event_name": "PostToolUse",
            "tool_name": "Write",
            "tool_input": {
                "file_path": temp_file_path,
                "content": "# Test file content"
            },
            "tool_response": {
                "filePath": temp_file_path,
                "success": True
            }
        }
        
        result = subprocess.run([
            "python3", 
            "/mnt/c/Users/Brandon/AAI/.claude/hooks/almanac_auto_updater.py"
        ], 
        input=json.dumps(test_input), 
        text=True, 
        capture_output=True, 
        timeout=30
        )
        
        print(f"Exit code: {result.returncode}")
        print(f"Stdout: {result.stdout}")
        print(f"Stderr: {result.stderr}")
        
        if result.returncode == 0:
            print("✅ almanac_auto_updater.py test PASSED")
        else:
            print("❌ almanac_auto_updater.py test FAILED")
            
    except Exception as e:
        print(f"❌ almanac_auto_updater.py test ERROR: {e}")
    finally:
        # Clean up temp file
        try:
            os.unlink(temp_file_path)
        except:
            pass

def test_json_output_format():
    """Test proper JSON output format"""
    print("\nTesting JSON output format...")
    
    # Test JSON output from claude_md_checker for multi-file operation
    test_input = {
        "session_id": "test123",
        "transcript_path": "/tmp/test.jsonl",
        "cwd": "C:/Users/Brandon/AAI",
        "hook_event_name": "PreToolUse",
        "tool_name": "Glob",
        "tool_input": {
            "pattern": "**/*.py"
        }
    }
    
    try:
        result = subprocess.run([
            "python3", 
            "/mnt/c/Users/Brandon/AAI/.claude/hooks/claude_md_checker.py"
        ], 
        input=json.dumps(test_input), 
        text=True, 
        capture_output=True, 
        timeout=30
        )
        
        if result.stdout:
            try:
                output_json = json.loads(result.stdout)
                print(f"JSON output: {json.dumps(output_json, indent=2)}")
                
                # Validate structure according to Anthropic docs
                if "hookSpecificOutput" in output_json:
                    hook_output = output_json["hookSpecificOutput"]
                    if (hook_output.get("hookEventName") == "PreToolUse" and
                        "permissionDecision" in hook_output and
                        "permissionDecisionReason" in hook_output):
                        print("✅ JSON output format test PASSED")
                    else:
                        print("❌ JSON output format test FAILED - Invalid structure")
                else:
                    print("❌ JSON output format test FAILED - Missing hookSpecificOutput")
                    
            except json.JSONDecodeError:
                print("❌ JSON output format test FAILED - Invalid JSON")
        else:
            print("⚠️ No JSON output to test")
            
    except Exception as e:
        print(f"❌ JSON output format test ERROR: {e}")

def main():
    """Run all hook tests"""
    print("=== AAI Hook Testing Suite ===")
    print("Testing hooks according to Anthropic Claude Code documentation\n")
    
    test_claude_md_checker()
    test_almanac_auto_updater()
    test_json_output_format()
    
    print("\n=== Test Suite Complete ===")

if __name__ == "__main__":
    main()