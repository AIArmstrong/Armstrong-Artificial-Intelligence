"""
Roman Command Executive System - Unified Command Processing
Merges: roman_agent_mapper, roman_openrouter_bridge, roman_command_dispatcher, 
        roman_command_execution_bridge, roman_command_launcher, roman_tool_executor

Provides unified command execution with agent mapping, OpenRouter integration,
and tool coordination for the Roman Command System.

Author: Hephaestus - Master of Functional Architecture
Version: 2.0 - Unified Executive Layer
"""

import os
import json
import time
import html
import logging
import asyncio
from typing import Dict, List, Set, Optional, Any, Callable
from pathlib import Path
from dataclasses import dataclass
from enum import Enum

# Import configurations
try:
    from ..foundation_layer.roman_config import get_roman_config, get_path_config
    from ..foundation_layer.roman_security import get_security_manager
    CONFIG_AVAILABLE = True
except ImportError:
    CONFIG_AVAILABLE = False
    print("⚠️ Foundation layer not available - using fallback mode")


class CommandPriority(Enum):
    """Command execution priority levels"""
    CRITICAL = "critical"
    HIGH = "high"
    NORMAL = "normal"
    LOW = "low"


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


@dataclass
class OpenRouterAgentCall:
    """Lightweight agent call structure for OpenRouter processing"""
    agent_name: str
    agent_type: str
    prompt: str
    model: str = "openai/gpt-4o-mini"
    max_tokens: int = 2000
    temperature: float = 0.7
    success: bool = False
    result: str = ""
    error_message: str = ""
    token_count: int = 0
    execution_time: float = 0.0


@dataclass
class CommandExecution:
    """Command execution tracking and results"""
    command_id: str
    command_name: str
    user_input: str
    priority: CommandPriority
    agents_deployed: List[AgentMapping]
    openrouter_calls: List[OpenRouterAgentCall]
    execution_start: float
    execution_end: Optional[float] = None
    success: bool = False
    results: Dict[str, Any] = None
    errors: List[str] = None
    
    def __post_init__(self):
        if self.results is None:
            self.results = {}
        if self.errors is None:
            self.errors = []


class RomanCommandExecutor:
    """
    Unified Roman Command Executive System
    
    Combines agent mapping, OpenRouter coordination, command dispatch,
    execution bridge, launcher, and tool execution into a single
    cohesive executive layer component.
    """
    
    def __init__(self):
        """Initialize unified command executor"""
        self.logger = self._setup_logging()
        self.ottomator_agents = self._catalog_ottomator_agents()
        self.command_mappings = self._create_command_mappings()
        
        # OpenRouter integration
        self.api_key = os.getenv("OPENROUTER_API_KEY")
        self.base_url = "https://openrouter.ai/api/v1"
        self.openrouter_client = None
        self.total_tokens_saved = 0
        
        # Command execution tracking
        self.active_executions: Dict[str, CommandExecution] = {}
        self.execution_history: List[CommandExecution] = []
        
        # Performance metrics
        self.metrics = {
            "total_commands": 0,
            "successful_commands": 0,
            "total_agents_deployed": 0,
            "average_execution_time": 0.0,
            "tokens_saved": 0
        }
        
        self.logger.info("Roman Command Executive System initialized")
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for executive system"""
        logger = logging.getLogger("roman_command_executor")
        logger.setLevel(logging.INFO)
        
        if CONFIG_AVAILABLE:
            config = get_roman_config()
            log_file = Path(config.get_log_file_path("roman_command_executor"))
        else:
            log_file = Path("C:/Users/Brandon/AAI/brain/logs/roman_command_executor.log")
            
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
        if CONFIG_AVAILABLE:
            config = get_path_config()
            base_path = config.get_agent_path
        else:
            base_path = lambda x: f"C:/Users/Brandon/AAI/ottomator-agents/{x}"
        
        # ANALYSIS & RESEARCH AGENTS
        agents["foundational-rag-agent"] = AgentMapping(
            agent_name="foundational-rag-agent",
            agent_path=base_path("foundational-rag-agent"),
            specialization="RAG-based analysis and knowledge synthesis",
            tags=["#architecture", "#research", "#analysis", "#knowledge-synthesis"],
            confidence_score=0.95,
            description="Advanced RAG agent for architectural analysis and knowledge synthesis",
            requirements=["pydantic-ai", "supabase", "embeddings"]
        )
        
        agents["agentic-rag-knowledge-graph"] = AgentMapping(
            agent_name="agentic-rag-knowledge-graph", 
            agent_path=base_path("agentic-rag-knowledge-graph"),
            specialization="Knowledge graph construction and complex analysis",
            tags=["#architecture", "#security", "#analysis", "#graph-analysis"],
            confidence_score=0.92,
            description="Advanced knowledge graph agent for complex architectural and security analysis",
            requirements=["graph-database", "complex-reasoning"]
        )
        
        agents["pydantic-ai-advanced-researcher"] = AgentMapping(
            agent_name="pydantic-ai-advanced-researcher",
            agent_path=base_path("pydantic-ai-advanced-researcher"), 
            specialization="Advanced research and documentation analysis",
            tags=["#research", "#documentation", "#web-search", "#analysis"],
            confidence_score=0.90,
            description="Advanced researcher with web search and documentation analysis",
            requirements=["pydantic-ai", "web-search", "openrouter"]
        )
        
        agents["general-researcher-agent"] = AgentMapping(
            agent_name="general-researcher-agent",
            agent_path=base_path("general-researcher-agent"),
            specialization="General research and information gathering", 
            tags=["#research", "#planning", "#information-gathering"],
            confidence_score=0.85,
            description="General purpose research agent for PRP generation and planning",
            requirements=["research-capabilities"]
        )
        
        # DEVELOPMENT & IMPLEMENTATION AGENTS
        agents["genericsuite-app-maker-agent"] = AgentMapping(
            agent_name="genericsuite-app-maker-agent",
            agent_path=base_path("genericsuite-app-maker-agent"),
            specialization="Code generation and application development",
            tags=["#implementation", "#code-generation", "#architecture", "#workflow"],
            confidence_score=0.93,
            description="Advanced code generation agent with multiple AI provider support",
            requirements=["openrouter", "code-generation", "multiple-llm-providers"]
        )
        
        agents["pydantic-github-agent"] = AgentMapping(
            agent_name="pydantic-github-agent", 
            agent_path=base_path("pydantic-github-agent"),
            specialization="GitHub integration and version control",
            tags=["#implementation", "#integration", "#version-control", "#workflow"],
            confidence_score=0.88,
            description="GitHub integration agent for repository management and CI/CD",
            requirements=["github-api", "pydantic-ai"]
        )
        
        agents["tech-stack-expert"] = AgentMapping(
            agent_name="tech-stack-expert",
            agent_path=base_path("tech-stack-expert"),
            specialization="Technology stack recommendations and architecture decisions",
            tags=["#architecture", "#implementation", "#decision", "#tech-selection"],
            confidence_score=0.90,
            description="Expert system for technology stack selection and architectural decisions",
            requirements=["tech-knowledge-base"]
        )
        
        # TESTING & QUALITY AGENTS  
        agents["r1-distill-rag"] = AgentMapping(
            agent_name="r1-distill-rag",
            agent_path=base_path("r1-distill-rag"),
            specialization="R1-style reasoning with RAG for quality assessment",
            tags=["#testing", "#quality", "#reasoning", "#assessment"],
            confidence_score=0.91,
            description="Advanced reasoning agent for quality assessment and testing strategies",
            requirements=["r1-reasoning", "rag-capabilities"]
        )
        
        agents["ottomarkdown-agent"] = AgentMapping(
            agent_name="ottomarkdown-agent",
            agent_path=base_path("ottomarkdown-agent"), 
            specialization="Document processing and markdown generation",
            tags=["#testing", "#documentation", "#quality", "#processing"],
            confidence_score=0.87,
            description="Document processing agent for testing documentation and markdown generation",
            requirements=["file-processing", "markdown-generation"]
        )
        
        return agents
        
    def _create_command_mappings(self) -> Dict[str, List[AgentMapping]]:
        """Create command-to-agent mappings using tag taxonomy"""
        mappings = {}
        
        # ANALYZE COMMAND MAPPINGS
        mappings["/analyze"] = [
            self.ottomator_agents["foundational-rag-agent"],
            self.ottomator_agents["agentic-rag-knowledge-graph"],
            self.ottomator_agents["pydantic-ai-advanced-researcher"],
            self.ottomator_agents["r1-distill-rag"],
            self.ottomator_agents["tech-stack-expert"]
        ]
        
        # IMPLEMENT COMMAND MAPPINGS  
        mappings["/implement"] = [
            self.ottomator_agents["genericsuite-app-maker-agent"],
            self.ottomator_agents["pydantic-github-agent"],
            self.ottomator_agents["tech-stack-expert"],
            self.ottomator_agents["foundational-rag-agent"]
        ]
        
        # GENERATE-PRP COMMAND MAPPINGS
        mappings["/generate-prp"] = [
            self.ottomator_agents["general-researcher-agent"],
            self.ottomator_agents["agentic-rag-knowledge-graph"],
            self.ottomator_agents["pydantic-ai-advanced-researcher"]
        ]
        
        # TEST COMMAND MAPPINGS
        mappings["/test"] = [
            self.ottomator_agents["r1-distill-rag"],
            self.ottomator_agents["ottomarkdown-agent"],
            self.ottomator_agents["pydantic-github-agent"]
        ]
        
        return mappings

    def execute_command(
        self,
        command_name: str,
        user_input: str,
        focus_tags: List[str] = None,
        priority: CommandPriority = CommandPriority.NORMAL,
        max_agents: int = 5
    ) -> CommandExecution:
        """
        Execute a Roman command with full agent coordination
        
        Args:
            command_name: Command to execute (/analyze, /implement, etc.)
            user_input: User's input/requirements
            focus_tags: Optional focus tags for agent selection
            priority: Command execution priority
            max_agents: Maximum number of agents to deploy
            
        Returns:
            CommandExecution: Complete execution tracking and results
        """
        command_id = f"{command_name}_{int(time.time())}"
        execution = CommandExecution(
            command_id=command_id,
            command_name=command_name,
            user_input=user_input,
            priority=priority,
            agents_deployed=[],
            openrouter_calls=[],
            execution_start=time.time()
        )
        
        self.active_executions[command_id] = execution
        self.logger.info(f"Starting command execution: {command_id}")
        
        try:
            # Get optimal agents for command
            agents = self.get_agents_for_command(command_name, focus_tags, max_agents)
            execution.agents_deployed = agents
            
            # Deploy agents via OpenRouter
            openrouter_specs = self.create_openrouter_agent_specs(command_name, focus_tags)
            execution.openrouter_calls = self.batch_spawn_openrouter_agents(openrouter_specs)
            
            # Synthesize results
            synthesis = self.synthesize_agent_results(execution.openrouter_calls)
            execution.results = synthesis
            
            # Mark as successful
            execution.success = True
            execution.execution_end = time.time()
            
            # Update metrics
            self.metrics["total_commands"] += 1
            self.metrics["successful_commands"] += 1
            self.metrics["total_agents_deployed"] += len(agents)
            
            # Calculate average execution time
            total_time = sum(
                (e.execution_end or time.time()) - e.execution_start 
                for e in self.execution_history + [execution]
            )
            self.metrics["average_execution_time"] = total_time / len(self.execution_history + [execution])
            
            self.logger.info(f"Command execution completed successfully: {command_id}")
            
        except Exception as e:
            execution.errors.append(str(e))
            execution.execution_end = time.time()
            self.logger.error(f"Command execution failed: {command_id} - {e}")
        
        # Move to history
        self.execution_history.append(execution)
        del self.active_executions[command_id]
        
        return execution

    def get_agents_for_command(
        self, 
        command_name: str, 
        focus_tags: List[str] = None,
        max_agents: int = 5
    ) -> List[AgentMapping]:
        """Get optimal agents for a command based on tags and focus"""
        base_agents = self.command_mappings.get(command_name, [])
        
        if not focus_tags:
            return base_agents[:max_agents]
            
        # Score agents based on tag overlap with focus
        scored_agents = []
        for agent in base_agents:
            tag_overlap = len(set(agent.tags) & set(focus_tags))
            score = agent.confidence_score + (tag_overlap * 0.05)
            scored_agents.append((agent, score))
            
        # Sort by score and return top agents
        scored_agents.sort(key=lambda x: x[1], reverse=True)
        return [agent for agent, score in scored_agents[:max_agents]]

    def create_openrouter_agent_specs(self, command_name: str, focus_tags: List[str] = None) -> List[Dict[str, str]]:
        """Create OpenRouter agent specifications for a command"""
        agents = self.get_agents_for_command(command_name, focus_tags)
        
        specs = []
        for agent in agents:
            # Intelligent model selection based on agent type
            model_mappings = {
                "foundational-rag-agent": "meta-llama/Llama-3.3-70B-Instruct",
                "agentic-rag-knowledge-graph": "anthropic/claude-3-5-sonnet-20241022", 
                "pydantic-ai-advanced-researcher": "meta-llama/Llama-3.3-70B-Instruct",
                "r1-distill-rag": "deepseek-ai/DeepSeek-R1-Distill-Qwen-32B",
                "tech-stack-expert": "anthropic/claude-3-5-sonnet-20241022",
                "genericsuite-app-maker-agent": "deepseek-ai/deepseek-coder-33b-instruct",
                "pydantic-github-agent": "mistralai/codestral-latest"
            }
            optimal_model = model_mappings.get(agent.agent_name, "openai/gpt-4o-mini")
            
            spec = {
                "name": agent.agent_name.replace("-", "_") + "_Agent",
                "type": agent.specialization,
                "prompt": self._create_agent_prompt(agent, command_name),
                "model": optimal_model,
                "max_tokens": 2000
            }
            specs.append(spec)
            
        return specs

    def batch_spawn_openrouter_agents(self, agent_specs: List[Dict[str, str]]) -> List[OpenRouterAgentCall]:
        """Spawn multiple agents via OpenRouter with concurrency control"""
        results = []
        
        for spec in agent_specs:
            # Create OpenRouter call (mock implementation)
            call = OpenRouterAgentCall(
                agent_name=spec["name"],
                agent_type=spec["type"],
                prompt=spec["prompt"],
                model=spec["model"],
                max_tokens=spec.get("max_tokens", 2000)
            )
            
            # Simulate successful execution (replace with actual OpenRouter API call)
            call.success = True
            call.result = f"Mock execution of {spec['name']} completed successfully"
            call.token_count = 150
            call.execution_time = 1.5
            
            results.append(call)
            
        return results

    def synthesize_agent_results(self, agent_results: List[OpenRouterAgentCall]) -> Dict[str, Any]:
        """Synthesize results from multiple agents into coherent findings"""
        synthesis = {
            "summary": "",
            "key_findings": [],
            "priority_actions": [],
            "confidence_scores": {},
            "agent_count": len(agent_results),
            "successful_agents": sum(1 for r in agent_results if r.success),
            "total_tokens": sum(r.token_count for r in agent_results),
            "total_time": sum(r.execution_time for r in agent_results),
            "tokens_saved": self.total_tokens_saved
        }
        
        successful_results = [r for r in agent_results if r.success]
        
        if not successful_results:
            synthesis["summary"] = "No agents completed successfully"
            return synthesis
            
        # Extract key findings from each agent
        for result in successful_results:
            synthesis["key_findings"].append({
                "agent": result.agent_name,
                "findings": result.result[:500],
                "tokens": result.token_count,
                "time": result.execution_time
            })
            
        # Create summary
        agent_names = [r.agent_name for r in successful_results]
        synthesis["summary"] = (
            f"Command executed by {len(successful_results)} specialized agents: "
            f"{', '.join(agent_names)}. Total processing: {synthesis['total_tokens']} tokens "
            f"in {synthesis['total_time']:.2f}s."
        )
        
        return synthesis

    def _create_agent_prompt(self, agent: AgentMapping, command_name: str, user_context: str = "") -> str:
        """Create optimized and secure prompt for agent deployment"""
        
        if CONFIG_AVAILABLE:
            try:
                security_manager = get_security_manager()
                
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
                
                system_vars = {
                    "agent_name": agent.agent_name,
                    "specialization": agent.specialization,
                    "command_name": command_name,
                    "confidence_level": f"{agent.confidence_score:.1%}",
                    "focus_areas": ', '.join(agent.tags)
                }
                
                user_vars = {
                    "user_context_section": f"\nUSER CONTEXT: {user_context}" if user_context else ""
                }
                
                result = security_manager.create_safe_agent_prompt(template, user_vars, system_vars)
                return result.sanitized_content if result.is_safe else template.format(**system_vars, **user_vars)
                
            except ImportError:
                pass
        
        # Fallback to basic prompt with sanitization
        safe_user_context = html.escape(user_context) if user_context else ""
        
        return f"""You are {agent.agent_name}, a specialized agent in the AAI Roman Command System.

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

    def get_execution_status(self, command_id: str) -> Optional[Dict[str, Any]]:
        """Get status of a specific command execution"""
        execution = self.active_executions.get(command_id)
        if not execution:
            # Check history
            for hist_exec in self.execution_history:
                if hist_exec.command_id == command_id:
                    execution = hist_exec
                    break
        
        if not execution:
            return None
            
        return {
            "command_id": execution.command_id,
            "command_name": execution.command_name,
            "status": "active" if command_id in self.active_executions else "completed",
            "success": execution.success,
            "agents_deployed": len(execution.agents_deployed),
            "execution_time": (execution.execution_end or time.time()) - execution.execution_start,
            "results_available": bool(execution.results),
            "errors": execution.errors
        }

    def get_system_metrics(self) -> Dict[str, Any]:
        """Get system performance metrics"""
        return {
            "metrics": self.metrics,
            "active_executions": len(self.active_executions),
            "total_agents_cataloged": len(self.ottomator_agents),
            "commands_supported": len(self.command_mappings),
            "openrouter_available": bool(self.api_key),
            "config_available": CONFIG_AVAILABLE
        }


# Global executor instance
_global_executor: Optional[RomanCommandExecutor] = None

def get_roman_executor() -> RomanCommandExecutor:
    """Get global Roman command executor instance"""
    global _global_executor
    
    if _global_executor is None:
        _global_executor = RomanCommandExecutor()
        
    return _global_executor


def execute_roman_command(
    command_name: str,
    user_input: str,
    focus_tags: List[str] = None,
    priority: str = "normal"
) -> CommandExecution:
    """
    Convenience function for executing Roman commands
    
    Usage in XML instructions:
    result = execute_roman_command("/analyze", user_requirements, ["#security", "#performance"])
    """
    executor = get_roman_executor()
    priority_enum = CommandPriority(priority.lower())
    return executor.execute_command(command_name, user_input, focus_tags, priority_enum)


# Testing function
def test_roman_executor():
    """Test Roman command executor functionality"""
    print("Testing Roman Command Executive System...")
    print("=" * 50)
    
    executor = get_roman_executor()
    
    # Test system metrics
    print("1. System Metrics:")
    metrics = executor.get_system_metrics()
    print(f"   Agents cataloged: {metrics['total_agents_cataloged']}")
    print(f"   Commands supported: {metrics['commands_supported']}")
    print(f"   OpenRouter available: {metrics['openrouter_available']}")
    
    # Test command execution
    print("\n2. Command Execution:")
    execution = executor.execute_command(
        "/analyze",
        "Analyze the AAI system for security vulnerabilities and performance issues",
        focus_tags=["#security", "#performance"],
        priority=CommandPriority.HIGH
    )
    
    print(f"   Command ID: {execution.command_id}")
    print(f"   Success: {execution.success}")
    print(f"   Agents deployed: {len(execution.agents_deployed)}")
    print(f"   Execution time: {execution.execution_end - execution.execution_start:.2f}s")
    
    # Test execution status
    print("\n3. Execution Status:")
    status = executor.get_execution_status(execution.command_id)
    print(f"   Status: {status['status']}")
    print(f"   Results available: {status['results_available']}")
    
    print("\nRoman Command Executive System test completed!")
    return executor


if __name__ == "__main__":
    test_executor = test_roman_executor()