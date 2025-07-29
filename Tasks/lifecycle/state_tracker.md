# Task Lifecycle State Tracker

Manages task progression through defined states with automation.

## Lifecycle States

1. **Created** → Initial task entry
2. **Tagged** → Auto-tagging complete
3. **Assigned** → Routed to agent
4. **In Progress** → Active work
5. **Review** → Awaiting validation
6. **Completed** → Work finished
7. **Validated** → QEV approved
8. **Archived** → Historical record

## State Transitions

```
Created → Tagged (automatic)
Tagged → Assigned (routing system)
Assigned → In Progress (agent accepts)
In Progress → Review (work complete)
Review → Completed (passes checks)
Review → In Progress (needs revision)
Completed → Validated (QEV approval)
Validated → Archived (auto-archive)
```

## Automation Rules

- **Auto-progress**: Move through states based on conditions
- **Stall detection**: Flag tasks stuck in state too long
- **Rollback capability**: Revert to previous state if needed
- **Parallel states**: Handle sub-tasks independently

## Connections

← `../routing/agent_selector.md` - Assignment updates
→ `../analytics/lifecycle_analytics.md` - State duration tracking
→ `../communication/notifications.md` - State change alerts
← `../integration/qev_validator.md` - Validation results