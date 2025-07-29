"""
Orchestration Layer - Multi-Agent Coordination

This layer contains modules responsible for:
- Multi-agent task coordination
- Complex workflow orchestration
- Agent load balancing and resource management
- Distributed task execution

Modules:
- multi_agent_coordinator: Unified orchestration system
"""

from .multi_agent_coordinator import (
    MultiAgentCoordinator,
    get_multi_agent_coordinator,
    orchestrate_query,
    OrchestrationMode,
    TaskPriority,
    OrchestrationSession,
    OrchestrationTask
)

__all__ = [
    'MultiAgentCoordinator',
    'get_multi_agent_coordinator',
    'orchestrate_query',
    'OrchestrationMode',
    'TaskPriority',
    'OrchestrationSession',
    'OrchestrationTask'
]