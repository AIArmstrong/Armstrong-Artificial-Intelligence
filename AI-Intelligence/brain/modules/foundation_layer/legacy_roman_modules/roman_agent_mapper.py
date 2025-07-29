"""
Roman Agent Mapper - Intelligent Command-to-Ottomator-Agent Routing

Maps AAI commands to specific ottomator-agents using the existing tag taxonomy
system for smart routing and optimal agent selection.

Author: AAI Ferrari-in-Gear Implementation  
Version: 1.0
Created: 2025-01-23
"""

import os
import json
import html
import logging
from typing import Dict, List, Set, Optional, Any
from pathlib import Path
from dataclasses import dataclass

# Import AAI tag taxonomy system
try:
    import sys
    from roman_config import get_path_config
    path_config = get_path_config()
    sys.path.append(path_config.modules_path)
    from command_module_configs import CommandModuleConfig
    TAG_SYSTEM_AVAILABLE = True
except ImportError:
    TAG_SYSTEM_AVAILABLE = False
    print("⚠️ Tag system not fully available")


@dataclass
class AgentMapping:
    """Mapping between command tags and ottomator agents"""
    agent_name: str
    agent_path: str  
    specialization: str
    tags: List[str]
    confidence_score: float
    description: str
    requirements: List[str] = None
    
    def __post_init__(self):
        if self.requirements is None:
            self.requirements = []


class RomanAgentMapper:
    """
    Maps AAI commands to specific ottomator-agents using tag taxonomy
    
    This system uses the existing brain/modules/tag-taxonomy.md patterns
    to intelligently route commands to the most appropriate agents from
    the ottomator-agents/ folder.
    """
    
    def __init__(self):
        """Initialize agent mapper with ottomator agent catalog"""
        self.logger = self._setup_logging()
        self.ottomator_agents = self._catalog_ottomator_agents()
        self.command_mappings = self._create_command_mappings()
        
        self.logger.info(f"Agent mapper initialized with {len(self.ottomator_agents)} agents")
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for agent mapper"""
        logger = logging.getLogger("roman_agent_mapper")
        logger.setLevel(logging.INFO)
        
        # Use configurable log path
        from roman_config import get_roman_config
        config = get_roman_config()
        log_file = Path(config.get_log_file_path("roman_agent_mapper"))
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def _catalog_ottomator_agents(self) -> Dict[str, AgentMapping]:
        """Catalog all available ottomator agents with their capabilities"""
        
        agents = {}
        
        # Get configurable agent paths
        from roman_config import get_path_config
        config = get_path_config()
        
        # ANALYSIS & RESEARCH AGENTS
        agents["foundational-rag-agent"] = AgentMapping(
            agent_name="foundational-rag-agent",
            agent_path=config.get_agent_path("foundational-rag-agent"),
            specialization="RAG-based analysis and knowledge synthesis",
            tags=["#architecture", "#research", "#analysis", "#knowledge-synthesis"],
            confidence_score=0.95,
            description="Advanced RAG agent for architectural analysis and knowledge synthesis",
            requirements=["pydantic-ai", "supabase", "embeddings"]
        )
        
        agents["agentic-rag-knowledge-graph"] = AgentMapping(
            agent_name="agentic-rag-knowledge-graph", 
            agent_path=config.get_agent_path("agentic-rag-knowledge-graph"),
            specialization="Knowledge graph construction and complex analysis",
            tags=["#architecture", "#security", "#analysis", "#graph-analysis"],
            confidence_score=0.92,
            description="Advanced knowledge graph agent for complex architectural and security analysis",
            requirements=["graph-database", "complex-reasoning"]
        )
        
        agents["pydantic-ai-advanced-researcher"] = AgentMapping(
            agent_name="pydantic-ai-advanced-researcher",
            agent_path=config.get_agent_path("pydantic-ai-advanced-researcher"), 
            specialization="Advanced research and documentation analysis",
            tags=["#research", "#documentation", "#web-search", "#analysis"],
            confidence_score=0.90,
            description="Advanced researcher with web search and documentation analysis",
            requirements=["pydantic-ai", "web-search", "openrouter"]
        )
        
        agents["general-researcher-agent"] = AgentMapping(
            agent_name="general-researcher-agent",
            agent_path=config.get_agent_path("general-researcher-agent"),
            specialization="General research and information gathering", 
            tags=["#research", "#planning", "#information-gathering"],
            confidence_score=0.85,
            description="General purpose research agent for PRP generation and planning",
            requirements=["research-capabilities"]
        )
        
        # DEVELOPMENT & IMPLEMENTATION AGENTS
        agents["genericsuite-app-maker-agent"] = AgentMapping(
            agent_name="genericsuite-app-maker-agent",
            agent_path=config.get_agent_path("genericsuite-app-maker-agent"),
            specialization="Code generation and application development",
            tags=["#implementation", "#code-generation", "#architecture", "#workflow"],
            confidence_score=0.93,
            description="Advanced code generation agent with multiple AI provider support",
            requirements=["openrouter", "code-generation", "multiple-llm-providers"]
        )
        
        agents["pydantic-github-agent"] = AgentMapping(
            agent_name="pydantic-github-agent", 
            agent_path=config.get_agent_path("pydantic-github-agent"),
            specialization="GitHub integration and version control",
            tags=["#implementation", "#integration", "#version-control", "#workflow"],
            confidence_score=0.88,
            description="GitHub integration agent for repository management and CI/CD",
            requirements=["github-api", "pydantic-ai"]
        )
        
        agents["tech-stack-expert"] = AgentMapping(
            agent_name="tech-stack-expert",
            agent_path=config.get_agent_path("tech-stack-expert"),
            specialization="Technology stack recommendations and architecture decisions",
            tags=["#architecture", "#implementation", "#decision", "#tech-selection"],
            confidence_score=0.90,
            description="Expert system for technology stack selection and architectural decisions",
            requirements=["tech-knowledge-base"]
        )
        
        # TESTING & QUALITY AGENTS  
        agents["r1-distill-rag"] = AgentMapping(
            agent_name="r1-distill-rag",
            agent_path=config.get_agent_path("r1-distill-rag"),
            specialization="R1-style reasoning with RAG for quality assessment",
            tags=["#testing", "#quality", "#reasoning", "#assessment"],
            confidence_score=0.91,
            description="Advanced reasoning agent for quality assessment and testing strategies",
            requirements=["r1-reasoning", "rag-capabilities"]
        )
        
        agents["ottomarkdown-agent"] = AgentMapping(
            agent_name="ottomarkdown-agent",
            agent_path=config.get_agent_path("ottomarkdown-agent"), 
            specialization="Document processing and markdown generation",
            tags=["#testing", "#documentation", "#quality", "#processing"],
            confidence_score=0.87,
            description="Document processing agent for testing documentation and markdown generation",
            requirements=["file-processing", "markdown-generation"]
        )
        
        # SPECIALIZED UTILITY AGENTS
        agents["n8n-github-assistant"] = AgentMapping(
            agent_name="n8n-github-assistant",
            agent_path=config.get_agent_path("n8n-github-assistant"),
            specialization="GitHub workflow automation and CI/CD integration", 
            tags=["#testing", "#integration", "#workflow", "#automation"],
            confidence_score=0.85,
            description="GitHub workflow automation for testing and CI/CD integration",
            requirements=["n8n", "github-integration"]
        )
        
        agents["advanced-web-researcher"] = AgentMapping(
            agent_name="advanced-web-researcher",
            agent_path=config.get_agent_path("advanced-web-researcher"), 
            specialization="Advanced web research and documentation gathering",
            tags=["#research", "#documentation", "#web-analysis"],
            confidence_score=0.89,
            description="Advanced web research agent for comprehensive documentation gathering",
            requirements=["web-scraping", "research-capabilities"]
        )
        
        return agents
        
    def _create_command_mappings(self) -> Dict[str, List[AgentMapping]]:
        """Create command-to-agent mappings using tag taxonomy"""
        
        mappings = {}
        
        # ANALYZE COMMAND MAPPINGS
        # Tags: #architecture, #security, #performance, #quality, #analysis
        mappings["/analyze"] = [
            self.ottomator_agents["foundational-rag-agent"],        # Architecture analysis
            self.ottomator_agents["agentic-rag-knowledge-graph"],   # Security patterns  
            self.ottomator_agents["pydantic-ai-advanced-researcher"], # Performance research
            self.ottomator_agents["r1-distill-rag"],               # Quality assessment
            self.ottomator_agents["tech-stack-expert"]             # Architecture expertise
        ]
        
        # IMPLEMENT COMMAND MAPPINGS  
        # Tags: #implementation, #architecture, #integration, #workflow
        mappings["/implement"] = [
            self.ottomator_agents["genericsuite-app-maker-agent"], # Code generation
            self.ottomator_agents["pydantic-github-agent"],       # Version control
            self.ottomator_agents["tech-stack-expert"],           # Architecture decisions
            self.ottomator_agents["foundational-rag-agent"]       # Implementation patterns
        ]
        
        # GENERATE-PRP COMMAND MAPPINGS
        # Tags: #research, #architecture, #planning, #documentation
        mappings["/generate-prp"] = [
            self.ottomator_agents["general-researcher-agent"],     # Research phase
            self.ottomator_agents["advanced-web-researcher"],     # Documentation gathering
            self.ottomator_agents["agentic-rag-knowledge-graph"], # Knowledge synthesis
            self.ottomator_agents["pydantic-ai-advanced-researcher"] # Advanced research
        ]
        
        # TEST COMMAND MAPPINGS
        # Tags: #testing, #quality, #workflow, #performance
        mappings["/test"] = [
            self.ottomator_agents["r1-distill-rag"],              # Quality assessment
            self.ottomator_agents["n8n-github-assistant"],        # CI/CD integration  
            self.ottomator_agents["ottomarkdown-agent"],          # Documentation testing
            self.ottomator_agents["pydantic-github-agent"]        # Test automation
        ]
        
        return mappings
        
    def get_agents_for_command(
        self, 
        command_name: str, 
        focus_tags: List[str] = None,
        max_agents: int = 5
    ) -> List[AgentMapping]:
        """
        Get optimal agents for a command based on tags and focus
        
        Args:
            command_name: Command name (e.g., "/analyze", "/implement")
            focus_tags: Optional focus tags to prioritize specific agents
            max_agents: Maximum number of agents to return
            
        Returns:
            List[AgentMapping]: Optimal agents for the command
        """
        base_agents = self.command_mappings.get(command_name, [])
        
        if not focus_tags:
            return base_agents[:max_agents]
            
        # Score agents based on tag overlap with focus
        scored_agents = []
        for agent in base_agents:
            tag_overlap = len(set(agent.tags) & set(focus_tags))
            score = agent.confidence_score + (tag_overlap * 0.05)  # Boost for tag matches
            scored_agents.append((agent, score))
            
        # Sort by score and return top agents
        scored_agents.sort(key=lambda x: x[1], reverse=True)
        return [agent for agent, score in scored_agents[:max_agents]]
        
    def get_agent_deployment_spec(
        self, 
        command_name: str,
        focus_tags: List[str] = None
    ) -> Dict[str, Any]:
        """
        Get complete deployment specification for command agents
        
        Args:
            command_name: Command name
            focus_tags: Optional focus tags
            
        Returns:
            Dict containing deployment specification
        """
        agents = self.get_agents_for_command(command_name, focus_tags)
        
        spec = {
            "command": command_name,
            "focus_tags": focus_tags or [],
            "agent_count": len(agents),
            "deployment_strategy": "openrouter_batch",
            "agents": []
        }
        
        for agent in agents:
            agent_spec = {
                "name": agent.agent_name,
                "path": agent.agent_path,
                "specialization": agent.specialization,
                "confidence": agent.confidence_score,
                "tags": agent.tags,
                "requirements": agent.requirements,
                "openrouter_prompt": self._create_agent_prompt(agent, command_name)
            }
            spec["agents"].append(agent_spec)
            
        return spec
        
    def _create_agent_prompt(self, agent: AgentMapping, command_name: str, user_context: str = "") -> str:
        """Create optimized and secure prompt for agent deployment via OpenRouter"""
        
        # Use security manager to create safe prompts
        try:
            from roman_security import get_security_manager
            security_manager = get_security_manager()
            
            # Define prompt template with placeholders
            template = """You are {agent_name}, a specialized agent in the AAI Roman Command System.

SPECIALIZATION: {specialization}
COMMAND CONTEXT: {command_name}
CONFIDENCE LEVEL: {confidence_level}

FOCUS AREAS: {focus_areas}

INSTRUCTIONS:
- Provide CONCISE analysis focused on your specialization
- Include confidence scores (70-95%) for findings
- Return structured output with clear recommendations
- Limit response to 1000 tokens for efficiency

ANALYSIS TARGET: AAI Roman Command System
{user_context_section}
"""
            
            # System variables (trusted)
            system_vars = {
                "agent_name": agent.agent_name,
                "specialization": agent.specialization,
                "command_name": command_name,
                "confidence_level": f"{agent.confidence_score:.1%}",
                "focus_areas": ', '.join(agent.tags)
            }
            
            # User variables (untrusted - need sanitization)
            user_vars = {
                "user_context_section": f"\nUSER CONTEXT: {user_context}" if user_context else ""
            }
            
            # Create safe prompt using security manager
            result = security_manager.create_safe_agent_prompt(template, user_vars, system_vars)
            
            if not result.is_safe:
                self.logger.warning(f"Security violations in agent prompt: {result.violations}")
                
            base_prompt = result.sanitized_content
            
        except ImportError:
            # Fallback to basic prompt if security manager unavailable
            self.logger.warning("Security manager unavailable - using basic prompt sanitization")
            
            # Basic sanitization
            safe_user_context = html.escape(user_context) if user_context else ""
            
            base_prompt = f"""You are {agent.agent_name}, a specialized agent in the AAI Roman Command System.

SPECIALIZATION: {agent.specialization}
COMMAND CONTEXT: {command_name}
CONFIDENCE LEVEL: {agent.confidence_score:.1%}

FOCUS AREAS: {', '.join(agent.tags)}

INSTRUCTIONS:
- Provide CONCISE analysis focused on your specialization
- Include confidence scores (70-95%) for findings
- Return structured output with clear recommendations
- Limit response to 1000 tokens for efficiency

ANALYSIS TARGET: AAI Roman Command System
{safe_user_context}
"""
        
        # Command-specific enhancements
        if command_name == "/analyze":
            base_prompt += """
ANALYSIS FOCUS: Evaluate architecture, security, performance, or quality aspects.
OUTPUT FORMAT: Assessment score, key findings (3-5 points), recommendations.
"""
        elif command_name == "/implement":
            base_prompt += """
IMPLEMENTATION FOCUS: Guide feature development and code generation.
OUTPUT FORMAT: Implementation strategy, technology recommendations, quality gates.
"""
        elif command_name == "/generate-prp":
            base_prompt += """
RESEARCH FOCUS: Gather comprehensive information for PRP generation.
OUTPUT FORMAT: Research findings, documentation links, implementation insights.
"""
        elif command_name == "/test":
            base_prompt += """
TESTING FOCUS: Quality assessment and testing strategy recommendations.
OUTPUT FORMAT: Quality score, testing recommendations, automation suggestions.
"""
            
        return base_prompt
        
    def get_mapping_summary(self) -> Dict[str, Any]:
        """Get summary of all command-agent mappings"""
        
        summary = {
            "total_agents": len(self.ottomator_agents),
            "commands_mapped": len(self.command_mappings),
            "mappings": {}
        }
        
        for command, agents in self.command_mappings.items():
            summary["mappings"][command] = {
                "agent_count": len(agents),
                "agents": [
                    {
                        "name": agent.agent_name,
                        "specialization": agent.specialization,
                        "confidence": agent.confidence_score,
                        "tags": agent.tags
                    }
                    for agent in agents
                ]
            }
            
        return summary


# Global mapper instance
_global_agent_mapper: Optional[RomanAgentMapper] = None

def get_agent_mapper() -> RomanAgentMapper:
    """Get global agent mapper instance"""
    global _global_agent_mapper
    
    if _global_agent_mapper is None:
        _global_agent_mapper = RomanAgentMapper()
        
    return _global_agent_mapper


def get_command_agents(
    command_name: str, 
    focus_tags: List[str] = None
) -> List[AgentMapping]:
    """
    Convenience function to get agents for a command
    
    Usage in XML instructions:
    agents = get_command_agents("/analyze", ["#security", "#performance"])
    
    Args:
        command_name: Command name
        focus_tags: Optional focus tags
        
    Returns:
        List[AgentMapping]: Optimal agents for command
    """
    mapper = get_agent_mapper()
    return mapper.get_agents_for_command(command_name, focus_tags)


def create_openrouter_agent_specs(command_name: str, focus_tags: List[str] = None) -> List[Dict[str, str]]:
    """
    Create OpenRouter agent specifications for a command with intelligent model selection
    
    Returns format compatible with batch_spawn_openrouter_agents()
    
    Args:
        command_name: Command name
        focus_tags: Focus areas for intelligent model selection
        
    Returns:
        List[Dict]: Agent specifications for OpenRouter with optimal models
    """
    # Import model selector for intelligent model routing
    try:
        from roman_model_selector import select_optimal_model
        MODEL_SELECTOR_AVAILABLE = True
    except ImportError:
        MODEL_SELECTOR_AVAILABLE = False
        print("⚠️ Model selector not available - falling back to default models")
    
    mapper = get_agent_mapper()
    agents = mapper.get_agents_for_command(command_name, focus_tags)
    
    specs = []
    for agent in agents:
        # Use intelligent model selection instead of hardcoded gpt-4o-mini
        if MODEL_SELECTOR_AVAILABLE:
            optimal_model = select_optimal_model(
                agent_name=agent.agent_name,
                command_name=command_name,
                focus_tags=focus_tags or [],
                quality_requirement="standard"
            )
        else:
            # Fallback to specialized models based on agent type
            model_fallbacks = {
                "foundational-rag-agent": "meta-llama/Llama-3.3-70B-Instruct",
                "agentic-rag-knowledge-graph": "anthropic/claude-3-5-sonnet-20241022", 
                "pydantic-ai-advanced-researcher": "meta-llama/Llama-3.3-70B-Instruct",
                "r1-distill-rag": "deepseek-ai/DeepSeek-R1-Distill-Qwen-32B",
                "tech-stack-expert": "anthropic/claude-3-5-sonnet-20241022",
                "genericsuite-app-maker-agent": "deepseek-ai/deepseek-coder-33b-instruct",
                "pydantic-github-agent": "mistralai/codestral-latest"
            }
            optimal_model = model_fallbacks.get(agent.agent_name, "openai/gpt-4o-mini")
        
        spec = {
            "name": agent.agent_name.replace("-", "_") + "_Agent",  # Clean name
            "type": agent.specialization,
            "prompt": mapper._create_agent_prompt(agent, command_name),
            "model": optimal_model,
            "max_tokens": 2000  # Increased for better reasoning
        }
        specs.append(spec)
        
    return specs


# Testing function
def test_agent_mapper():
    """Test agent mapper functionality"""
    print("Testing Roman Agent Mapper...")
    print("=" * 50)
    
    mapper = get_agent_mapper()
    
    # Test command mappings
    print("1. Command Mappings:")
    for command in ["/analyze", "/implement", "/generate-prp", "/test"]:
        agents = mapper.get_agents_for_command(command)
        print(f"   {command}: {len(agents)} agents")
        for agent in agents[:2]:  # Show first 2
            print(f"     - {agent.agent_name} ({agent.confidence_score:.1%})")
    
    # Test focused mapping
    print("\n2. Focus-based mapping:")
    security_agents = mapper.get_agents_for_command("/analyze", ["#security", "#architecture"])
    print(f"   Security-focused analyze: {len(security_agents)} agents")
    for agent in security_agents:
        print(f"     - {agent.agent_name}: {agent.tags}")
    
    # Test deployment spec
    print("\n3. Deployment specification:")
    spec = mapper.get_agent_deployment_spec("/implement")
    print(f"   Command: {spec['command']}")
    print(f"   Strategy: {spec['deployment_strategy']}")
    print(f"   Agents: {spec['agent_count']}")
    
    # Test OpenRouter specs
    print("\n4. OpenRouter specifications:")
    openrouter_specs = create_openrouter_agent_specs("/analyze")
    print(f"   Generated {len(openrouter_specs)} OpenRouter specs")
    for spec in openrouter_specs[:2]:
        print(f"     - {spec['name']}: {spec['type']}")
    
    # Mapping summary
    print("\n5. System summary:")
    summary = mapper.get_mapping_summary()
    print(f"   Total agents: {summary['total_agents']}")
    print(f"   Commands mapped: {summary['commands_mapped']}")
    
    print("\nRoman Agent Mapper test completed!")
    return mapper


if __name__ == "__main__":
    test_mapper = test_agent_mapper()