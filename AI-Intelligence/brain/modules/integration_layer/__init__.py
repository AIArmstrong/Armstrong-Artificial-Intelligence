"""
Integration Layer - External System Integration and Coordination

This layer contains modules responsible for:
- External service integration and communication
- API coordination and protocol management
- Third-party system integration
- Data format transformation and mapping
- Integration monitoring and health checks

Modules:
- openrouter: OpenRouter API integration and client management
- claude_roman_integration: Claude and Roman system integration
- ai_migration_assistant: AI system migration and coordination
- anthropic_docs_integration: Anthropic documentation integration
"""

from .openrouter.router_client import get_openrouter_client
from .claude_roman_integration import *
from .ai_migration_assistant import *
from .anthropic_docs_integration import *

__all__ = [
    'get_openrouter_client',
    'claude_roman_integration',
    'ai_migration_assistant', 
    'anthropic_docs_integration'
]