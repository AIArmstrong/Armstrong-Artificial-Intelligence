---
description: "Deep analytical thinking with --ultrathink on provided context"
instruction: "AI-Intelligence/brain/instructions/think.md"
enhancement: "supreme"
reflex-key: "command/think/reflex_notes"
---

# /think - Deep Analytical Reasoning

**IMPORTANT**: First check `/mnt/c/Users/Brandon/AAI/CLAUDE.md` for system-wide guidelines and standards before proceeding.

## Purpose
Performs deep analytical thinking using --ultrathink capability on provided context with systematic reasoning and confidence scoring.

## Intelligence Directive
References CLAUDE.md Section 7 (AI Behavior & Decision Protocols) and Section 11 (Continuous Evolution)

## Reflex Integration
**PRE-EXECUTION**: Check feedback-learning.md for "think|reasoning|analysis" patterns and thinking blindspots

## Roman Command System Integration
```python
# Automatic Roman System activation for /think command
import sys
sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')

# Import the launcher for proper execution
from roman_command_launcher import launch_roman_command

# Get command arguments from Claude's context
import re
args = globals().get('ARGS', '')
command_string = f"/think {args}" if args else "/think"

# Execute with ultrathink flag
result = launch_roman_command(command_string, flags=['--ultrathink'])

# Display results
if result['success']:
    print(f"🧠 Deep Thinking Completed:")
    print(f"   ✅ Success: {result['success']}")
    print(f"   🎯 Confidence Score: {result.get('confidence_score', 0)}%")
    print(f"   🔍 Analysis Depth: {result.get('analysis_depth', 'standard')}")
    print(f"   ⚡ Tokens Used: {result.get('tokens_used', 0)} (~32K ultrathink)")
    print(f"   ⏱️ Reasoning Time: {result.get('execution_time', 0):.2f}s")
    
    if result.get('insights'):
        print("   💡 Key Insights:")
        for insight in result['insights']:
            print(f"      {insight}")
else:
    print(f"❌ Deep Thinking Failed: {result.get('error', 'Unknown error')}")
```

## Instructions
**All execution instructions are located in**: `AI-Intelligence/brain/instructions/think.md`

## Agent Coordination
- **Primary**: Athena for systematic reasoning and confidence scoring
- **Support**: Sequential MCP for structured analytical progression

## Usage
```
/think [context/question] [--confidence 85] [--depth extreme]
```