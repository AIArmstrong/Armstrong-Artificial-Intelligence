# YouTube Multi-Video Analyzer Tool

## Overview
Advanced multi-video analysis tool that processes multiple YouTube videos simultaneously to extract shared context and generate actionable content like VSL scripts, research summaries, and strategic content.

## Competitive Advantages
- **10x Context Window**: Gemini 2.5 Pro (2M tokens) vs Poppy.ai (200k tokens)
- **50% Cost Reduction**: Batch processing discounts vs subscription fees
- **Cross-Video Synthesis**: Context joining across videos (unavailable elsewhere)
- **AAI Integration**: Native brain modules and Roman command system

## Folder Structure

### `/core/` - Primary Tool Modules
- `multi_video_analyzer/` - Main analysis engine extending existing YouTubeAnalyzer
- `context_synthesizer/` - Cross-video pattern recognition and context joining
- `content_generator/` - VSL/research synthesis content generation
- `batch_processor/` - Gemini Batch Mode integration for cost optimization

### `/auxiliary/` - AAI System Integration
- `aai_integration/` - Brain modules coordination and memory systems
- `roman_integration/` - Roman command system adapter and validation
- `openrouter_bridge/` - OpenRouter + Gemini 2.5 Pro API integration
- `existing_modules/` - Links to existing AAI YouTube analyzer components

### `/templates/` - Content Generation Templates
- `vsl_scripts/` - Video Sales Letter script generation templates
- `research_synthesis/` - Multi-video research synthesis templates
- `sales_content/` - Sales and marketing content templates
- `content_generation/` - General content generation frameworks

### `/storage/` - Data Management
- `context_cache/` - Cross-video context preservation
- `batch_results/` - Batch processing results storage
- `video_metadata/` - Video information and transcript storage
- `analysis_cache/` - Individual video analysis caching

### `/config/` - Configuration Management
- Environment variables and API configurations
- Template customization settings
- Integration parameters

### `/cli/` - Command Line Interface
- Roman command system integration
- User interface and interaction handling

### `/tests/` - Test Suite
- `unit/` - Unit tests for all components
- `integration/` - Integration tests with AAI systems
- `performance/` - Batch processing performance tests
- `fixtures/` - Test data and mock responses

## Implementation Status
✅ Folder structure created
⏳ Ready for `/implement` command execution

## Next Steps
Execute implementation command:
```bash
/implement --project "youtube-multi-video-analyzer" --type "tool" --structure "tools/youtube-analyzer" --with-tests --documentation --existing-leverage
```