---
description: "Execute comprehensive research plans using B-MAD methodology with AAI excellence protocols"
instruction: "AI-Intelligence/brain/instructions/research.md"
enhancement: "supreme"
---

# /research - Supreme Research Orchestration

**IMPORTANT**: First check `/mnt/c/Users/Brandon/AAI/CLAUDE.md` for system-wide guidelines and standards before proceeding with this command.

## Purpose
Execute comprehensive research plans using B-MAD methodology integrated with AAI's research excellence protocols (30-100 page documentation scraping, epistemological validation, confidence scoring 70-95%).

## Instructions
**All execution instructions are located in**: `AI-Intelligence/brain/instructions/research.md`

This command uses the Roman Command System for enterprise-grade research orchestration with multi-agent coordination and quality validation.

## Roman Command System Integration
```python
# Automatic Roman System activation for /research command
import sys
sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules')

# Import the launcher for proper execution
from foundation_layer.legacy_roman_modules.roman_command_launcher import launch_roman_command

# Get command arguments from Claude's context
import re
args = globals().get('ARGS', '')
command_string = f"/research {args}" if args else "/research"

# Execute through Roman system
result = launch_roman_command(command_string)

# Display results
if result['success']:
    print(f"🔬 Roman Research Orchestration Completed:")
    print(f"   ✅ Success: {result['success']}")
    print(f"   📊 Research Depth: {result.get('pages_analyzed', 0)} pages")
    print(f"   🎯 Confidence Score: {result.get('confidence_score', 0):.1f}%")
    print(f"   🤖 Research Agents: {result.get('agents_spawned', 0)}")
    print(f"   📁 Output Directory: {result.get('output_directory', 'N/A')}")
    print(f"   ⚡ Token Efficiency: {result.get('tokens_used', 0)} tokens used")
    print(f"   ⏱️ Execution Time: {result.get('execution_time', 0):.2f}s")
    
    if result.get('existing_solutions_found'):
        print("   🔍 Existing Solutions Found:")
        for solution in result['existing_solutions_found']:
            print(f"      {solution}")
    
    if result.get('prp_integration_ready'):
        print(f"   🚀 PRP Integration: Ready for /generate-prp workflow")
        
    if result.get('recommendations'):
        print("   💡 Research Recommendations:")
        for rec in result['recommendations']:
            print(f"      {rec}")
else:
    print(f"❌ Roman Research Failed: {result.get('error', 'Unknown error')}")
    if result.get('validation_errors'):
        print("   Validation Errors:")
        for error in result['validation_errors']:
            print(f"      {error}")
```

## Usage Examples
```bash
# Basic research execution
/research "AI-powered smart home automation technologies"

# Research with specific depth requirement
/research "Market analysis for voice interfaces" --depth 75

# Interactive research objective gathering
/research --interactive

# Check existing solutions first
/research "blockchain integration patterns" --existing-check

# Research with PRP preparation
/research "cloud-native microservices architecture" --prp-ready

# Advanced research with confidence threshold
/research "quantum computing applications" --confidence-min 85
```

## Integration Points
- **With /generate-prp**: Seamless handoff for PRP generation workflow
- **AAI-SYSTEM-ALMANAC.yaml**: Automatic existing solution detection
- **Research Directory**: Structured outputs in `/Research/{{topic}}/`
- **B-MAD Templates**: YAML-based structured research methodology
- **MCP Servers**: Multi-agent coordination (Context7, REF, JINA, EXA)

## Output Structure
```
/Research/{{research_topic}}/
├── research-plan.md           # B-MAD structured research plan
├── official-documentation/    # 30-100 pages of scraped docs
├── confidence-assessments/    # 70-95% confidence scoring
├── existing-solutions/        # AAI almanac integration results
├── implementation-patterns/   # Standards and templates
└── prp-integration-ready/     # Prepared for /generate-prp
```

## Quality Assurance
- **Minimum Confidence**: 70% (configurable to 95%)
- **Research Depth**: 30-100 page documentation requirement
- **Source Authority**: Official documentation priority
- **Validation Gates**: Epistemological framework compliance
- **Integration Testing**: PRP workflow compatibility verification