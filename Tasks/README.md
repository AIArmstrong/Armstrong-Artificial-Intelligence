# Central Task Repository (CTR)

A modular task management system for AAI that tracks, logs, and intelligently routes all tasks.

## Structure

- **core/** - Base task models and repository logic
- **routing/** - Intelligent task assignment and agent selection
- **visualization/** - Visual dashboards and graphs
- **intelligence/** - AI-powered prioritization and prediction
- **analytics/** - Historical analysis and insights
- **integration/** - Module connections (NME, CEI, QEV, ANE)
- **lifecycle/** - Task state management and automation
- **knowledge/** - Task-linked documentation and learning
- **communication/** - Notifications and collaboration

## Workflow

1. Task enters system → `core/task_entry.md`
2. Auto-tagged → `intelligence/auto_tagging.md`
3. Routed to agent → `routing/agent_selector.md`
4. Tracked through lifecycle → `lifecycle/state_tracker.md`
5. Analyzed for insights → `analytics/performance_metrics.md`