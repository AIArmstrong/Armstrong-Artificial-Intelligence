---
description: "Implement features with Roman Command System validation"
instruction: "AI-Intelligence/brain/instructions/implement.md"
enhancement: "supreme"
---

# /implement - Roman Feature Implementation

**IMPORTANT**: First check `/mnt/c/Users/Brandon/AAI/CLAUDE.md` for system-wide guidelines and standards before proceeding with this command.

## Purpose
Implement features, components, and code functionality with Roman Command System validation and user approval gates.

## Roman Command System Integration
```python
# Automatic Roman System activation for /implement command
import sys
sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')

# Import the launcher for proper execution
from roman_command_launcher import launch_roman_command

# Get command arguments from Claude's context
import re
args = globals().get('ARGS', '')
command_string = f"/implement {args}" if args else "/implement"

# Execute through Roman system
result = launch_roman_command(command_string)

# Display results
if result['success']:
    print(f"🚀 Roman Implementation Completed:")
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
    print(f"❌ Roman Implementation Failed: {result.get('error', 'Unknown error')}")
```

## Instructions
**All execution instructions are located in**: `AI-Intelligence/brain/instructions/implement.md`

This command now uses the Roman Command System with:
- ✅ Real OpenRouter agent deployment (genericsuite-app-maker-agent, pydantic-github-agent, tech-stack-expert)
- ✅ Smart Module Loading based on command context  
- ✅ 90%+ token savings vs Task tool calls
- ✅ Sophisticated ottomator-agents from your infrastructure

## Usage
```
/implement [feature-description] [--type component|api|service|feature]
```