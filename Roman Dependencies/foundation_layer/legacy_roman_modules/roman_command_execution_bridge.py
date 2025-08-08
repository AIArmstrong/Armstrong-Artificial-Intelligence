"""
Roman Command Execution Bridge - The Missing Link

This module provides the critical bridge that connects XML instruction processing
to actual Python module execution, making the Roman Command System fully operational.

Author: AAI System Integration Fix
Version: 1.0  
Created: 2025-01-23
"""

import sys
import os
import re
import json
import logging
import importlib
from typing import Dict, List, Any, Optional, Callable, Tuple
from pathlib import Path
from dataclasses import dataclass
import xml.etree.ElementTree as ET

# Add brain modules to path
sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')

# Import our working modules with correct paths
try:
    from roman_agent_mapper import get_command_agents, create_openrouter_agent_specs
    from roman_openrouter_bridge import spawn_openrouter_agent, batch_spawn_openrouter_agents
    
    # Add integration layer to path for claude roman integration
    sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/integration_layer')
    from claude_roman_integration import get_roman_integration
    MODULES_AVAILABLE = True
except ImportError as e:
    print(f"⚠️ Module import failed: {e}")
    MODULES_AVAILABLE = False


@dataclass
class ExecutionResult:
    """Result of executing an XML instruction"""
    success: bool
    result: Any = None
    error: str = ""
    execution_time: float = 0.0
    tokens_used: int = 0
    agents_spawned: int = 0


class RomanCommandExecutionBridge:
    """
    Bridge between XML instruction processing and Python module execution
    
    This class parses XML ACTION directives and converts them into actual
    function calls, making the Roman Command System execute instead of just describe.
    """
    
    def __init__(self):
        """Initialize execution bridge with available modules"""
        self.logger = self._setup_logging()
        self.modules_available = MODULES_AVAILABLE
        self.execution_context = {}
        
        # Pattern matching for XML ACTION directives
        self.action_patterns = {
            'spawn_openrouter_agent': r'spawn_openrouter_agent\s*\(\s*["\']([^"\']+)["\']\s*,\s*["\']([^"\']+)["\']\s*(?:,\s*["\']([^"\']+)["\']\s*)?\)',
            'get_command_agents': r'get_command_agents\s*\(\s*["\']([^"\']+)["\']\s*(?:,\s*\[([^\]]+)\])?\)',
            'import_module': r'Import\s+([^\s]+)',
            'deploy_agent': r'Deploy\s+([^\s]+)\s+via\s+spawn_openrouter_agent',
            'confidence_score': r'(\d+)%\s+confidence',
        }
        
        # Function registry for execution
        self.function_registry = {
            'spawn_openrouter_agent': self._execute_spawn_agent,
            'get_command_agents': self._execute_get_agents,
            'batch_spawn_openrouter_agents': self._execute_batch_spawn,
            'import_module': self._execute_import,
        }
        
        self.logger.info("Roman Command Execution Bridge initialized")
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for execution bridge"""
        logger = logging.getLogger("roman_execution_bridge")
        logger.setLevel(logging.INFO)
        
        log_file = Path("/mnt/c/Users/Brandon/AAI/brain/logs/roman_execution_bridge.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger

    def execute_xml_instruction_step(self, step_xml: str, command_context: Dict[str, Any]) -> ExecutionResult:
        """
        Execute a single XML instruction step by parsing ACTION directives
        
        Args:
            step_xml: XML content of the step
            command_context: Context from the command execution
            
        Returns:
            ExecutionResult: Result of execution
        """
        if not self.modules_available:
            return ExecutionResult(
                success=False,
                error="Required modules not available for execution"
            )
            
        try:
            # Extract ACTION directives from XML
            actions = self._extract_actions_from_xml(step_xml)
            
            if not actions:
                return ExecutionResult(
                    success=True,
                    result="No executable actions found in step"
                )
            
            # Execute each action
            results = []
            total_tokens = 0
            total_agents = 0
            
            for action in actions:
                result = self._execute_action(action, command_context)
                results.append(result)
                
                if result.success:
                    total_tokens += result.tokens_used
                    total_agents += result.agents_spawned
                else:
                    # Return first failure
                    return result
                    
            return ExecutionResult(
                success=True,
                result=results,
                tokens_used=total_tokens,
                agents_spawned=total_agents
            )
            
        except Exception as e:
            self.logger.error(f"XML instruction execution failed: {e}")
            return ExecutionResult(
                success=False,
                error=str(e)
            )

    def _extract_actions_from_xml(self, xml_content: str) -> List[Dict[str, Any]]:
        """Extract executable actions from XML content"""
        actions = []
        
        # Look for spawn_openrouter_agent calls
        spawn_pattern = self.action_patterns['spawn_openrouter_agent']
        for match in re.finditer(spawn_pattern, xml_content):
            agent_name = match.group(1)
            task_prompt = match.group(2)
            agent_type = match.group(3) if match.group(3) else "analysis"
            
            actions.append({
                'type': 'spawn_openrouter_agent',
                'agent_name': agent_name,
                'task_prompt': task_prompt,
                'agent_type': agent_type
            })
            
        # Look for get_command_agents calls
        agents_pattern = self.action_patterns['get_command_agents']
        for match in re.finditer(agents_pattern, xml_content):
            command_name = match.group(1)
            focus_tags = []
            if match.group(2):
                # Parse focus tags from match
                tags_str = match.group(2)
                focus_tags = [tag.strip().strip('"\'') for tag in tags_str.split(',')]
                
            actions.append({
                'type': 'get_command_agents',
                'command_name': command_name,
                'focus_tags': focus_tags
            })
            
        # Look for Deploy directives (convert to spawn calls)
        deploy_matches = re.finditer(r'Deploy\s+([^\s]+)\s+via\s+spawn_openrouter_agent\s+for\s+([^(]+)\s*\((\d+)%\s+confidence\)', xml_content)
        for match in deploy_matches:
            agent_name = match.group(1)
            task_description = match.group(2).strip()
            confidence = int(match.group(3))
            
            actions.append({
                'type': 'spawn_openrouter_agent',
                'agent_name': agent_name,
                'task_prompt': f"{task_description} (confidence target: {confidence}%)",
                'agent_type': "analysis"
            })
            
        # Look for Import statements
        import_matches = re.finditer(r'Import\s+([^\s]+)', xml_content)
        for match in import_matches:
            module_path = match.group(1)
            actions.append({
                'type': 'import_module',
                'module_path': module_path
            })
            
        return actions

    def _execute_action(self, action: Dict[str, Any], context: Dict[str, Any]) -> ExecutionResult:
        """Execute a single action based on its type"""
        action_type = action['type']
        
        if action_type not in self.function_registry:
            return ExecutionResult(
                success=False,
                error=f"Unknown action type: {action_type}"
            )
            
        executor = self.function_registry[action_type]
        return executor(action, context)

    def _execute_spawn_agent(self, action: Dict[str, Any], context: Dict[str, Any]) -> ExecutionResult:
        """Execute spawn_openrouter_agent action"""
        try:
            agent_name = action['agent_name']
            task_prompt = action['task_prompt']
            agent_type = action.get('agent_type', 'analysis')
            
            self.logger.info(f"Spawning agent: {agent_name} for task: {task_prompt[:50]}...")
            
            # Use the working OpenRouter bridge
            result = spawn_openrouter_agent(agent_name, task_prompt, agent_type)
            
            if result.success:
                self.logger.info(f"Agent {agent_name} completed successfully: {result.token_count} tokens")
                return ExecutionResult(
                    success=True,
                    result=result.result,
                    tokens_used=result.token_count,
                    agents_spawned=1,
                    execution_time=result.execution_time
                )
            else:
                self.logger.error(f"Agent {agent_name} failed: {result.error_message}")
                return ExecutionResult(
                    success=False,
                    error=result.error_message
                )
                
        except Exception as e:
            return ExecutionResult(
                success=False,
                error=f"Agent spawn failed: {e}"
            )

    def _execute_get_agents(self, action: Dict[str, Any], context: Dict[str, Any]) -> ExecutionResult:
        """Execute get_command_agents action"""
        try:
            command_name = action['command_name']
            focus_tags = action.get('focus_tags', [])
            
            self.logger.info(f"Getting agents for command: {command_name}, tags: {focus_tags}")
            
            # Use the working agent mapper
            agents = get_command_agents(command_name, focus_tags)
            
            agent_info = []
            for agent in agents:
                agent_info.append({
                    'name': agent.agent_name,
                    'specialization': agent.specialization,
                    'confidence': agent.confidence_score,
                    'tags': agent.tags
                })
                
            return ExecutionResult(
                success=True,
                result=agent_info
            )
            
        except Exception as e:
            return ExecutionResult(
                success=False,
                error=f"Get agents failed: {e}"
            )

    def _execute_batch_spawn(self, action: Dict[str, Any], context: Dict[str, Any]) -> ExecutionResult:
        """Execute batch_spawn_openrouter_agents action"""
        try:
            agent_specs = action.get('agent_specs', [])
            
            if not agent_specs:
                return ExecutionResult(
                    success=False,
                    error="No agent specs provided for batch spawn"
                )
                
            self.logger.info(f"Batch spawning {len(agent_specs)} agents")
            
            # Use the working batch spawn function
            results = batch_spawn_openrouter_agents(agent_specs)
            
            total_tokens = sum(r.token_count for r in results if r.success)
            successful_count = sum(1 for r in results if r.success)
            
            return ExecutionResult(
                success=successful_count > 0,
                result=[r.result for r in results if r.success],
                tokens_used=total_tokens,
                agents_spawned=successful_count
            )
            
        except Exception as e:
            return ExecutionResult(
                success=False,
                error=f"Batch spawn failed: {e}"
            )

    def _execute_import(self, action: Dict[str, Any], context: Dict[str, Any]) -> ExecutionResult:
        """Execute import_module action"""
        try:
            module_path = action['module_path']
            
            # Import the module
            if '.' in module_path:
                module = importlib.import_module(module_path)
            else:
                # Try to import from brain.modules
                try:
                    module = importlib.import_module(f'brain.modules.{module_path}')
                except ImportError:
                    module = importlib.import_module(module_path)
                    
            # Store in execution context
            module_name = module_path.split('.')[-1]
            self.execution_context[module_name] = module
            
            return ExecutionResult(
                success=True,
                result=f"Successfully imported {module_path}"
            )
            
        except Exception as e:
            return ExecutionResult(
                success=False,
                error=f"Import failed: {e}"
            )

    def execute_ottomator_deployment(self, command_name: str, focus_tags: List[str] = None) -> ExecutionResult:
        """
        Execute ottomator agent deployment for a command
        
        This method specifically handles the sophisticated agent deployment
        pattern described in the XML instructions.
        """
        try:
            self.logger.info(f"Executing ottomator deployment for {command_name}")
            
            # Get mapped agents for the command
            agents = get_command_agents(command_name, focus_tags)
            
            if not agents:
                return ExecutionResult(
                    success=False,
                    error=f"No agents mapped for command {command_name}"
                )
            
            # Create OpenRouter specs
            agent_specs = []
            for agent in agents:
                spec = {
                    "name": agent.agent_name,
                    "type": agent.specialization,
                    "prompt": f"Execute {command_name} analysis focusing on {agent.specialization}. " +
                             f"Apply your expertise in {', '.join(agent.tags)} to provide specific recommendations.",
                    "model": "openai/gpt-4o-mini",
                    "max_tokens": 1500
                }
                agent_specs.append(spec)
            
            # Batch spawn agents
            results = batch_spawn_openrouter_agents(agent_specs)
            
            # Process results
            successful_results = [r for r in results if r.success]
            total_tokens = sum(r.token_count for r in successful_results)
            
            self.logger.info(f"Ottomator deployment completed: {len(successful_results)}/{len(agents)} agents successful, {total_tokens} tokens used")
            
            return ExecutionResult(
                success=len(successful_results) > 0,
                result={
                    'agents_deployed': len(successful_results),
                    'total_agents': len(agents),
                    'results': [r.result for r in successful_results],
                    'agent_names': [agents[i].agent_name for i, r in enumerate(results) if r.success]
                },
                tokens_used=total_tokens,
                agents_spawned=len(successful_results)
            )
            
        except Exception as e:
            self.logger.error(f"Ottomator deployment failed: {e}")
            return ExecutionResult(
                success=False,
                error=str(e)
            )

    def get_execution_stats(self) -> Dict[str, Any]:
        """Get execution statistics"""
        return {
            'modules_available': self.modules_available,
            'execution_context_size': len(self.execution_context),
            'available_functions': list(self.function_registry.keys()),
            'action_patterns': len(self.action_patterns)
        }


# Global bridge instance
_global_execution_bridge: Optional[RomanCommandExecutionBridge] = None

def get_execution_bridge() -> RomanCommandExecutionBridge:
    """Get global execution bridge instance"""
    global _global_execution_bridge
    
    if _global_execution_bridge is None:
        _global_execution_bridge = RomanCommandExecutionBridge()
        
    return _global_execution_bridge


def execute_xml_step(step_xml: str, command_context: Dict[str, Any] = None) -> ExecutionResult:
    """
    Convenience function to execute XML step
    
    Usage in command processing:
    result = execute_xml_step(step_content, {'command': '/analyze', 'target': 'src/'})
    """
    bridge = get_execution_bridge()
    return bridge.execute_xml_instruction_step(step_xml, command_context or {})


def deploy_command_agents(command_name: str, focus_tags: List[str] = None) -> ExecutionResult:
    """
    Convenience function to deploy ottomator agents for a command
    
    Usage:
    result = deploy_command_agents('/analyze', ['#security', '#performance'])
    """
    bridge = get_execution_bridge()
    return bridge.execute_ottomator_deployment(command_name, focus_tags)


# Testing function
def test_execution_bridge():
    """Test the execution bridge functionality"""
    print("Testing Roman Command Execution Bridge...")
    print("=" * 50)
    
    bridge = get_execution_bridge()
    
    # Test stats
    print("1. Bridge statistics:")
    stats = bridge.get_execution_stats()
    for key, value in stats.items():
        print(f"   {key}: {value}")
    
    # Test XML action extraction
    print("\n2. Testing XML action extraction:")
    test_xml = '''
    <instructions>
        Import brain/modules/roman_agent_mapper.py
        Deploy foundational-rag-agent via spawn_openrouter_agent for architecture analysis (95% confidence)
        agents = get_command_agents("/analyze", ["#security", "#performance"])
    </instructions>
    '''
    
    actions = bridge._extract_actions_from_xml(test_xml)
    print(f"   Extracted {len(actions)} actions:")
    for action in actions:
        print(f"     - {action['type']}: {action}")
    
    # Test ottomator deployment
    print("\n3. Testing ottomator deployment:")
    result = bridge.execute_ottomator_deployment('/analyze', ['#security'])
    print(f"   Success: {result.success}")
    print(f"   Agents spawned: {result.agents_spawned}")
    print(f"   Tokens used: {result.tokens_used}")
    if result.result:
        print(f"   Results: {len(result.result.get('results', []))} agent responses")
    
    print("\nRoman Command Execution Bridge test completed!")
    return bridge


if __name__ == "__main__":
    test_bridge = test_execution_bridge()