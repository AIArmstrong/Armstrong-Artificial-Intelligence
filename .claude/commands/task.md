---
description: "Central Task Repository Display - Shows tasks from /Tasks/TASK_REPOSITORY.md with color-coded priority counts"
instruction: "AI-Intelligence/brain/instructions/task.md"
enhancement: "hephaestus"
---

# /task - Central Task Repository Display

**IMPORTANT**: First check `/mnt/c/Users/Brandon/AAI/CLAUDE.md` for system-wide guidelines and standards before proceeding with this command.

Display all outstanding tasks from the Central Task Repository with color-coded priority counts and full task listings.

**Action**: Read `/Tasks/TASK_REPOSITORY.md` and display:

1. **Task Summary**: Priority counts (🔴 High, 🟡 Medium, 🟢 Low)
2. **High Priority Tasks**: All tasks under `### 🔴 High Priority` section
3. **Medium Priority Tasks**: All tasks under `### 🟡 Medium Priority` section  
4. **Low Priority Tasks**: All tasks under `### 🟢 Low Priority` section
5. **Completed Count**: Count of `- [x]` completed tasks

**Format**: 
- Show task title in bold from `**Task Title**` pattern
- Include brief description after the dash
- Display assigned teams and tags when present
- Provide priority counts in summary box

**Example Output**:
```
## 📈 Task Summary
🔴 High Priority:    5 tasks
🟡 Medium Priority:  6 tasks  
🟢 Low Priority:     1 task
📋 Total Active:     12 tasks

### 🔴 High Priority Tasks
- **Fix task management system fragmentation**
- **Update agent.md files with OpenRouter integration**
- **Update Claude.md with preaction hooks**
```

## Integration Points

### 1. Central Task Repository
- Primary source: `/Tasks/TASK_REPOSITORY.md`
- Color-coded priorities: 🔴 High, 🟡 Medium, 🟢 Low
- Single source of truth for all AAI tasks

### 2. Task Routing
- Tasks auto-route to Olympus agents based on tags
- Agent selector at `/Tasks/agent_selector.md` handles routing
- Task model at `/Tasks/task_model.md` defines structure

### 3. Session Startup Hook
- Configured in `.claude/settings.local.json`
- Auto-displays task summary on Claude Code startup
- Shows priority counts for quick status check

## Error Handling

- Gracefully handles missing CTR file
- Provides clear error messages
- Suggests corrective actions
- Falls back to safe defaults