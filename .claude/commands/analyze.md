---
description: "Execute comprehensive code analysis with multi-agent deployment"
instruction: "AI-Intelligence/brain/instructions/analyze.md"
enhancement: "supreme"
---

# /analyze - Supreme Code Analysis

**IMPORTANT**: First check `/mnt/c/Users/Brandon/AAI/CLAUDE.md` for system-wide guidelines and standards before proceeding with this command.

## Purpose
Execute comprehensive code analysis with multi-agent deployment and Roman Command System reliability.

## Roman Command System Integration
```python
# Automatic Roman System activation for /analyze command
import sys
sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')

# Import the launcher for proper execution
from roman_command_launcher import launch_roman_command

# Get command arguments from Claude's context
import re
args = globals().get('ARGS', '')
command_string = f"/analyze {args}" if args else "/analyze"

# Execute through Roman system
result = launch_roman_command(command_string)

# Display results
if result['success']:
    print(f"🚀 Roman Analysis Completed:")
    print(f"   ✅ Success: {result['success']}")
    print(f"   🤖 Agents Deployed: {result.get('agents_spawned', 0)}")
    print(f"   🧠 Intelligence Layers: {result.get('intelligence_layers', 0)}")
    print(f"   ⚡ Token Efficiency: {result.get('tokens_used', 0)} tokens used")
    print(f"   ⏱️ Execution Time: {result.get('execution_time', 0):.2f}s")
    
    if result.get('recommendations'):
        print("   💡 Recommendations:")
        for rec in result['recommendations']:
            print(f"      {rec}")
else:
    print(f"❌ Roman Analysis Failed: {result.get('error', 'Unknown error')}")
```

## Instructions
**All execution instructions are located in**: `AI-Intelligence/brain/instructions/analyze.md`

This command now uses the Roman Command System with:
- ✅ Real OpenRouter agent deployment (not mock)
- ✅ Smart Module Loading based on command context  
- ✅ 90%+ token savings vs Task tool calls
- ✅ Sophisticated ottomator-agents from your infrastructure

## Usage
```
/analyze [target] [--focus security|performance|architecture|comprehensive]
```