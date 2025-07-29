---
description: "Execute comprehensive testing with Roman Command System"
instruction: "AI-Intelligence/brain/instructions/test.md"
enhancement: "supreme"
---

# /test - Supreme Testing Engine

**IMPORTANT**: First check `/mnt/c/Users/Brandon/AAI/CLAUDE.md` for system-wide guidelines and standards before proceeding with this command.

## Purpose
Execute comprehensive testing workflows with Roman Command System reliability and quality validation.

## Instructions
**All execution instructions are located in**: `AI-Intelligence/brain/instructions/test.md`

This command uses the Roman Command System for 99% protocol adherence with testing orchestration and quality gates.

## Roman Command System Integration
```python
# Automatic Roman System activation for /test command
import sys
sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')

# Import the launcher for proper execution
from roman_command_launcher import launch_roman_command

# Get command arguments from Claude's context
import re
args = globals().get('ARGS', '')
command_string = f"/test {args}" if args else "/test"

# Execute through Roman system
result = launch_roman_command(command_string)

# Display results
if result['success']:
    print(f"🚀 Roman Testing Completed:")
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
    print(f"❌ Roman Testing Failed: {result.get('error', 'Unknown error')}")
```

## Usage
```
/test [target] [--type unit|integration|e2e|all] [--framework pytest|jest|etc]
```