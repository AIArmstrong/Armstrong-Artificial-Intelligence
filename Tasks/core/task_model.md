# Task Model

Core structure for all tasks in CTR.

## Base Task Properties

```
- id: unique identifier
- title: task name
- description: detailed explanation
- status: pending|assigned|in_progress|completed|validated
- priority: critical|high|medium|low
- tags: dynamic array
- agent_assigned: which Olympus agent handles this
- dependencies: linked task IDs
- created_at: timestamp
- updated_at: timestamp
- emotional_context: CEI data
```

## Task Entry Points

- Manual creation
- Auto-generated from system events
- Imported from external sources
- Sub-task spawning from parent tasks

## Connections

→ `../routing/agent_selector.md` - For agent assignment
→ `../intelligence/auto_tagging.md` - For tag generation
→ `../lifecycle/state_tracker.md` - For status updates