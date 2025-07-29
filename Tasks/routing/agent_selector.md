# Agent Selector

Intelligently routes tasks to the most appropriate Olympus agent.

## Selection Criteria

1. **Task Type Analysis**
   - Parse task description for keywords
   - Match against agent specializations
   - Consider task complexity

2. **Agent Availability**
   - Check current workload
   - Review agent performance history
   - Balance task distribution

3. **Expertise Matching**
   - Zeus: System-wide coordination, major decisions
   - Apollo: Architecture, design, aesthetics
   - Athena: Research, analysis, strategy
   - Hermes: Communication, API integration
   - Hephaestus: Code implementation, building
   - Artemis: Testing, quality assurance
   - Dionysus: User experience, creativity

## Routing Algorithm

```
1. Analyze task → Extract key requirements
2. Score each agent → Based on expertise match
3. Check workload → Ensure balanced distribution
4. Assign task → Route to best-fit agent
5. Monitor progress → Re-route if needed
```

## Connections

← `../core/task_model.md` - Receives new tasks
→ `../lifecycle/state_tracker.md` - Updates assignment status
→ `../analytics/agent_performance.md` - Logs routing decisions