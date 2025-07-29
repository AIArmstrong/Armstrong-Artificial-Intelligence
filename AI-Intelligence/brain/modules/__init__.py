"""
AAI Brain Modules - 6-Layer Architecture

This package contains the unified 6-layer architecture for the AAI Brain system:

EXECUTIVE LAYER:
- Roman command execution and high-level system control
- Command routing and agent coordination
- Executive decision making and oversight

INTELLIGENCE LAYER:
- Advanced AI intelligence and neural processing
- Smart module loading and execution
- Predictive analysis and risk assessment

ANALYSIS LAYER:
- Comprehensive system and code analysis
- Multi-agent analysis coordination
- Analysis result synthesis and reporting

INTEGRATION LAYER:
- External system integration and communication
- API coordination and protocol management
- Third-party service integration

ORCHESTRATION LAYER:
- Multi-agent task coordination and orchestration
- Complex workflow management
- Agent load balancing and resource allocation

FOUNDATION LAYER:
- Core system infrastructure and configuration
- Security and validation frameworks
- System integrity and monitoring

Author: Hephaestus - Master of Functional Architecture
Version: 2.0 - Unified 6-Layer System
"""

from .executive_layer import (
    RomanCommandExecutor,
    get_roman_executor,
    execute_roman_command
)

from .intelligence_layer import (
    tech_stack_expert,
    module_display_handler,
    smart_module_loading_executor
)

from .analysis_layer import (
    UnifiedAnalysisEngine,
    get_analysis_engine,
    analyze_target
)

from .integration_layer import (
    get_openrouter_client,
    claude_roman_integration
)

from .orchestration_layer import (
    MultiAgentCoordinator,
    get_multi_agent_coordinator,
    orchestrate_query
)

from .foundation_layer import (
    get_roman_config,
    get_path_config,
    get_security_manager
)

__all__ = [
    # Executive Layer
    'RomanCommandExecutor',
    'get_roman_executor', 
    'execute_roman_command',
    
    # Intelligence Layer
    'tech_stack_expert',
    'module_display_handler',
    'smart_module_loading_executor',
    
    # Analysis Layer  
    'UnifiedAnalysisEngine',
    'get_analysis_engine',
    'analyze_target',
    
    # Integration Layer
    'get_openrouter_client',
    'claude_roman_integration',
    
    # Orchestration Layer
    'MultiAgentCoordinator',
    'get_multi_agent_coordinator',
    'orchestrate_query',
    
    # Foundation Layer
    'get_roman_config',
    'get_path_config', 
    'get_security_manager'
]

# Layer structure for reference
LAYER_STRUCTURE = {
    "executive_layer": {
        "purpose": "Command processing and high-level control",
        "modules": ["roman_command_executor"]
    },
    "intelligence_layer": {
        "purpose": "Advanced AI intelligence and neural processing", 
        "modules": ["tech_stack_expert", "supreme_analyze", "supreme_improve", "supreme_prp"]
    },
    "analysis_layer": {
        "purpose": "Comprehensive system analysis",
        "modules": ["unified_analysis_engine", "enhanced_repository_analyzer"]
    },
    "integration_layer": {
        "purpose": "External system integration",
        "modules": ["openrouter", "claude_roman_integration", "anthropic_docs_integration"]
    },
    "orchestration_layer": {
        "purpose": "Multi-agent coordination", 
        "modules": ["multi_agent_coordinator"]
    },
    "foundation_layer": {
        "purpose": "Core infrastructure and configuration",
        "modules": ["roman_config", "roman_security", "validation_frameworks"]
    }
}