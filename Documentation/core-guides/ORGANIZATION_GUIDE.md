# 🗂️ AAI Project Organization Guide

## 📋 Overview
The AAI project has been reorganized into 7 clean, logical categories with regal capitalization for maximum clarity and efficiency.

## 🏗️ New Structure

### **`AI-Intelligence/`** - Core AI Brain & Functionality
- `agents/` - All AI agent implementations
- `brain/` - Central intelligence system with modules, configs, and workflows
- `core/` - Core framework components
- `enhancements/` - System enhancement layers
- `migration-supreme-modules/` - Supreme intelligence modules

### **`Projects/`** - All Projects & Development
- `PRPs/` - Project Request Proposals (23 active PRPs)
- `ideas/` - Idea registry and lifecycle tracking
- `projects/` - Active project implementations

### **`Documentation/`** - Comprehensive Documentation
- `dashboards/` - System status and monitoring dashboards
- `docs/` - Core documentation files
- `examples/` - Code examples and patterns
- `templates/` - Project and feature templates
- `generated/` - Auto-generated documentation
- `official/` - Official library documentation
- `patterns/` - Design patterns and anti-patterns
- `sops/` - Standard Operating Procedures

### **`Research/`** - Research & Testing
- `research/` - Research notes and experiments
- `tests/` - All test files and reports
- `vector_store/` - Vector database implementations

### **`Integrations/`** - External Tool Integrations
- `integrations/` - General integrations
- `mcp-servers/` - Model Context Protocol servers

### **`Infrastructure/`** - Backend Infrastructure & DevOps
- `Dockerfile` - Docker container configuration
- `docker-compose.yml` - Multi-container orchestration
- `fixes/` - Critical system fixes
- `scripts/` - Utility and maintenance scripts
- `supabase/` - Database infrastructure

### **`Archive/`** - Archived Content
- `zz_archive-original-seed-template/` - Original project template

## 🎯 Benefits of New Organization

1. **Cleaner Explorer** - Only 7 main folders + essential root files
2. **Logical Grouping** - Related items are together
3. **Easy Navigation** - Clear category names
4. **Scalable Structure** - Easy to add new projects/features
5. **Reduced Clutter** - Archives and legacy items separated

## ⚠️ Notes

### Folders with Permission Issues (Still at Root)
- `ottomator-agents/` - Large agent collection (permission locked)
- `superclaude-base/` - SuperClaude base system (permission locked)  
- `superclaude-v3/` - SuperClaude v3 system (permission locked)

**Note**: Copies were removed as requested. These originals remain due to Windows file permissions and can be manually moved/deleted when permissions allow.

## 🚀 Next Steps

1. Update any hardcoded paths in scripts/configs
2. Remove permission-locked folders when possible
3. Update `.gitignore` if needed
4. Consider creating category-specific README files

---
*Organization completed: 2025-07-25*