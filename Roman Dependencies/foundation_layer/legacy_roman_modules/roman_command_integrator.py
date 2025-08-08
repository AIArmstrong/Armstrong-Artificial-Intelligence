"""
Roman Command Integrator - The Final Integration Layer

This module provides the ultimate integration that makes Claude commands automatically
execute the Roman Command System with full agent deployment and intelligence activation.

Author: AAI Final Integration Fix
Version: 1.0
Created: 2025-01-23
"""

import sys
import os
import json
import logging
import time
from typing import Dict, List, Any, Optional, Tuple
from pathlib import Path
from dataclasses import dataclass, field

# Add brain modules to path
sys.path.append('/mnt/c/Users/Brandon/AAI/brain/modules')

# Import our execution components with correct paths
try:
    from roman_command_execution_bridge import get_execution_bridge, deploy_command_agents, execute_xml_step
    from roman_agent_mapper import get_command_agents
    from roman_openrouter_bridge import get_openrouter_bridge
    
    # Add intelligence layer to path for smart module loader
    sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/intelligence_layer')
    from smart_module_loading_executor import get_smart_loading_executor, auto_load_intelligence_for_command
    
    INTEGRATION_READY = True
except ImportError as e:
    print(f"⚠️ Integration modules not fully available: {e}")
    INTEGRATION_READY = False


@dataclass
class CommandExecutionResult:
    """Complete result of Roman command execution"""
    success: bool
    command: str
    intelligence_loaded: Dict[str, Any] = field(default_factory=dict)
    agents_deployed: Dict[str, Any] = field(default_factory=dict)  
    xml_steps_executed: List[Dict[str, Any]] = field(default_factory=list)
    total_tokens_used: int = 0
    total_agents_spawned: int = 0
    execution_time: float = 0.0
    error: str = ""
    recommendations: List[str] = field(default_factory=list)


class RomanCommandIntegrator:
    """
    Final integration layer that makes Roman commands fully operational
    
    This class orchestrates:
    1. Smart Module Loading based on command context
    2. XML instruction parsing and execution  
    3. Ottomator agent deployment via OpenRouter
    4. Result synthesis and presentation
    """
    
    def __init__(self):
        """Initialize the Roman command integrator"""
        self.logger = self._setup_logging()
        self.integration_ready = INTEGRATION_READY
        self.execution_stats = {
            'commands_processed': 0,
            'total_agents_spawned': 0,
            'total_tokens_saved': 0,
            'success_rate': 0.0
        }
        
        if self.integration_ready:
            self.execution_bridge = get_execution_bridge()
            self.smart_loading = get_smart_loading_executor()
            self.openrouter_bridge = get_openrouter_bridge()
            self.logger.info("Roman Command Integrator fully initialized")
        else:
            self.logger.warning("Roman Command Integrator initialized in limited mode")
    
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for command integrator"""
        logger = logging.getLogger("roman_command_integrator")
        logger.setLevel(logging.INFO)
        
        log_file = Path("/mnt/c/Users/Brandon/AAI/brain/logs/roman_command_integrator.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger

    def execute_roman_command(self, command: str, target: str = "", focus_tags: List[str] = None) -> CommandExecutionResult:
        """
        Execute a Roman command with full intelligence and agent deployment
        
        Args:
            command: Command name (e.g., "/analyze", "/implement")
            target: Target for the command (file, directory, description)
            focus_tags: Optional focus tags for agent selection
            
        Returns:
            CommandExecutionResult: Complete execution results
        """
        if not self.integration_ready:
            return CommandExecutionResult(
                success=False,
                command=command,
                error="Integration modules not available"
            )
            
        start_time = time.time()
        command_context = f"{command} {target}".strip()
        
        self.logger.info(f"Executing Roman command: {command_context}")
        
        result = CommandExecutionResult(
            success=False,
            command=command_context
        )
        
        try:
            # Phase 1: Smart Module Loading
            self.logger.info("Phase 1: Loading intelligence modules")
            intelligence_result = self.smart_loading.analyze_and_load_modules(command_context, {
                'command': command,
                'target': target,
                'focus_tags': focus_tags or []
            })
            result.intelligence_loaded = intelligence_result
            
            # Phase 2: Agent Deployment
            self.logger.info("Phase 2: Deploying ottomator agents")
            agents_result = self.execution_bridge.execute_ottomator_deployment(command, focus_tags)
            result.agents_deployed = {
                'success': agents_result.success,
                'agents_spawned': agents_result.agents_spawned,
                'tokens_used': agents_result.tokens_used,
                'results': agents_result.result if agents_result.success else None,
                'error': agents_result.error if not agents_result.success else None
            }
            
            # Phase 3: XML Instruction Execution (if available)
            xml_file = Path(f"/mnt/c/Users/Brandon/AAI/brain/instructions{command.replace('/', '')}.md")
            if xml_file.exists():
                self.logger.info("Phase 3: Executing XML instructions")
                xml_result = self._execute_xml_instructions(xml_file, command_context, target)
                result.xml_steps_executed = xml_result
                
            # Calculate totals
            result.total_tokens_used = result.agents_deployed.get('tokens_used', 0)
            result.total_agents_spawned = result.agents_deployed.get('agents_spawned', 0)
            result.execution_time = time.time() - start_time
            
            # Generate recommendations
            result.recommendations = self._generate_recommendations(result)
            
            # Determine overall success
            intelligence_success = len(result.intelligence_loaded.get('loading_results', {})) > 0
            agents_success = result.agents_deployed.get('success', False)
            
            result.success = intelligence_success or agents_success
            
            # Update stats
            self._update_execution_stats(result)
            
            self.logger.info(f"Roman command execution completed: {result.success}, "
                           f"{result.total_agents_spawned} agents, {result.total_tokens_used} tokens, "
                           f"{result.execution_time:.2f}s")
            
        except Exception as e:
            result.error = str(e)
            result.execution_time = time.time() - start_time
            self.logger.error(f"Roman command execution failed: {e}")
            
        return result

    def _execute_xml_instructions(self, xml_file: Path, command_context: str, target: str) -> List[Dict[str, Any]]:
        """Execute XML instructions from instruction file"""
        try:
            xml_content = xml_file.read_text()
            
            # Extract instruction steps (simplified - would need full XML parsing)
            steps = []
            
            # Look for ottomator agent deployment sections
            if 'ottomator' in xml_content.lower() and 'spawn_openrouter_agent' in xml_content:
                step_result = execute_xml_step(xml_content, {
                    'command': command_context,
                    'target': target
                })
                
                steps.append({
                    'step_name': 'ottomator_agent_deployment',
                    'success': step_result.success,
                    'result': step_result.result,
                    'tokens_used': step_result.tokens_used,
                    'agents_spawned': step_result.agents_spawned,
                    'error': step_result.error if not step_result.success else None
                })
                
            return steps
            
        except Exception as e:
            self.logger.error(f"XML instruction execution failed: {e}")
            return []

    def _generate_recommendations(self, result: CommandExecutionResult) -> List[str]:
        """Generate recommendations based on execution results"""
        recommendations = []
        
        if result.success:
            if result.total_agents_spawned > 0:
                recommendations.append(f"✅ Successfully deployed {result.total_agents_spawned} specialized agents")
                
            if result.total_tokens_used > 0:
                token_savings = max(0, (result.total_agents_spawned * 2000) - result.total_tokens_used)
                if token_savings > 0:
                    recommendations.append(f"🎯 Achieved {token_savings} token savings vs traditional Task calls")
                    
            intelligence_layers = len(result.intelligence_loaded.get('required_layers', []))
            if intelligence_layers > 0:
                recommendations.append(f"🧠 Activated {intelligence_layers} intelligence layers")
                
        else:
            if result.agents_deployed.get('error'):
                recommendations.append(f"⚠️ Agent deployment failed: {result.agents_deployed['error']}")
                
            if not result.intelligence_loaded.get('required_layers'):
                recommendations.append("⚠️ No intelligence layers were activated")
                
            recommendations.append("💡 Try running the command again or check system logs")
            
        return recommendations

    def _update_execution_stats(self, result: CommandExecutionResult):
        """Update execution statistics"""
        self.execution_stats['commands_processed'] += 1
        self.execution_stats['total_agents_spawned'] += result.total_agents_spawned
        
        if result.total_agents_spawned > 0:
            estimated_task_tokens = result.total_agents_spawned * 2000
            actual_tokens = result.total_tokens_used
            self.execution_stats['total_tokens_saved'] += max(0, estimated_task_tokens - actual_tokens)
            
        # Calculate success rate
        if self.execution_stats['commands_processed'] > 0:
            success_count = self.execution_stats.get('successful_commands', 0)
            if result.success:
                success_count += 1
                self.execution_stats['successful_commands'] = success_count
            self.execution_stats['success_rate'] = success_count / self.execution_stats['commands_processed']

    def get_system_status(self) -> Dict[str, Any]:
        """Get current system status and capabilities"""
        status = {
            'integration_ready': self.integration_ready,
            'execution_stats': self.execution_stats,
            'capabilities': {
                'smart_module_loading': self.integration_ready,
                'agent_deployment': self.integration_ready,
                'xml_execution': self.integration_ready,
                'openrouter_integration': self.integration_ready
            }
        }
        
        if self.integration_ready:
            # Get OpenRouter status
            openrouter_stats = self.openrouter_bridge.get_usage_stats()
            status['openrouter_status'] = openrouter_stats
            
            # Get current intelligence level
            intelligence_summary = self.smart_loading.get_active_intelligence_summary()
            status['current_intelligence'] = intelligence_summary
            
        return status

    def analyze_command_for_optimization(self, command: str, target: str = "") -> Dict[str, Any]:
        """
        Analyze a command to show what would happen without executing
        
        Useful for debugging and optimization.
        """
        if not self.integration_ready:
            return {'error': 'Integration modules not available'}
            
        command_context = f"{command} {target}".strip()
        
        # Simulate smart module loading
        intelligence_result = self.smart_loading.analyze_and_load_modules(command_context, {
            'command': command,
            'target': target,
            'simulate': True
        })
        
        # Get mapped agents
        mapped_agents = get_command_agents(command)
        agent_info = []
        for agent in mapped_agents:
            agent_info.append({
                'name': agent.agent_name,
                'specialization': agent.specialization,
                'confidence': agent.confidence_score,
                'tags': agent.tags
            })
            
        return {
            'command': command_context,
            'intelligence_analysis': intelligence_result,
            'mapped_agents': agent_info,
            'estimated_tokens': len(mapped_agents) * 1000,  # Conservative estimate
            'estimated_savings': len(mapped_agents) * 1000,  # vs 2000 per Task call
            'execution_ready': len(mapped_agents) > 0
        }


# Global integrator instance
_global_roman_integrator: Optional[RomanCommandIntegrator] = None

def get_roman_integrator() -> RomanCommandIntegrator:
    """Get global Roman command integrator instance"""
    global _global_roman_integrator
    
    if _global_roman_integrator is None:
        _global_roman_integrator = RomanCommandIntegrator()
        
    return _global_roman_integrator


def execute_roman_command_full(command: str, target: str = "", focus_tags: List[str] = None) -> CommandExecutionResult:
    """
    Convenience function for full Roman command execution
    
    Usage:
    result = execute_roman_command_full("/analyze", "src/", ["#security", "#performance"])
    """
    integrator = get_roman_integrator()
    return integrator.execute_roman_command(command, target, focus_tags)


def get_roman_system_status() -> Dict[str, Any]:
    """Get complete Roman system status"""
    integrator = get_roman_integrator()
    return integrator.get_system_status()


# Testing function
def test_roman_integration():
    """Test complete Roman integration"""
    print("Testing Roman Command Integration...")
    print("=" * 50)
    
    integrator = get_roman_integrator()
    
    # Test system status
    print("1. System status:")
    status = integrator.get_system_status()
    for key, value in status.items():
        if isinstance(value, dict):
            print(f"   {key}:")
            for k, v in value.items():
                print(f"     {k}: {v}")
        else:
            print(f"   {key}: {value}")
    
    # Test command analysis
    print("\n2. Command analysis:")
    analysis = integrator.analyze_command_for_optimization("/analyze", "security issues")
    print(f"   Command: {analysis['command']}")
    print(f"   Mapped agents: {len(analysis['mapped_agents'])}")
    print(f"   Estimated tokens: {analysis['estimated_tokens']}")
    print(f"   Execution ready: {analysis['execution_ready']}")
    
    # Test actual execution
    print("\n3. Testing actual execution:")
    result = integrator.execute_roman_command("/analyze", "test security", ["#security"])
    print(f"   Success: {result.success}")
    print(f"   Agents spawned: {result.total_agents_spawned}")
    print(f"   Tokens used: {result.total_tokens_used}")
    print(f"   Execution time: {result.execution_time:.2f}s")
    print(f"   Intelligence layers: {len(result.intelligence_loaded.get('required_layers', []))}")
    print(f"   Recommendations: {len(result.recommendations)}")
    
    if result.recommendations:
        print("   Recommendations:")
        for rec in result.recommendations:
            print(f"     {rec}")
    
    print("\nRoman Command Integration test completed!")
    return integrator


if __name__ == "__main__":
    test_integrator = test_roman_integration()