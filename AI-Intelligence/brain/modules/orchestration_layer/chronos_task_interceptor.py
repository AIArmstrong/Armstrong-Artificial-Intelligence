"""
Chronos Task Interceptor - Auto-Detection & Coordination System
Roman Command Framework v3.5 Implementation

Intercepts direct Task tool calls and routes them through Chronos coordination
when Roman command XML specifies chronos-coordination: enabled.

Author: Chronos - Task Interception & Auto-Coordination Engine  
Version: 3.5 - Active Interception Architecture
"""

import logging
import time
import threading
from typing import Dict, List, Any, Optional, Callable
from datetime import datetime
from dataclasses import dataclass
from pathlib import Path
import xml.etree.ElementTree as ET

# Local imports
try:
    from chronos_active_intervention import chronos_intervention, register_agent_for_monitoring, update_agent_token_usage
except ImportError:
    print("⚠️ chronos_active_intervention module not found - running in mock mode")
    
    class MockIntervention:
        def register_agent(self, *args, **kwargs): pass
        def update_agent_tokens(self, *args, **kwargs): pass
        def compress_agent_output(self, agent_id: str, output: str) -> str: return output
    
    chronos_intervention = MockIntervention()
    register_agent_for_monitoring = lambda *args, **kwargs: None
    update_agent_token_usage = lambda *args, **kwargs: None


@dataclass
class TaskInterception:
    """Information about intercepted task call"""
    agent_type: str
    description: str
    prompt: str
    timestamp: float
    estimated_tokens: int
    intercept_reason: str
    coordination_applied: bool = False


class ChronosTaskInterceptor:
    """
    Intercepts direct Task tool usage and routes through Chronos coordination
    when Roman command framework specifies coordination should be active.
    """
    
    def __init__(self):
        self.logger = logging.getLogger("ChronosTaskInterceptor")
        self.interceptions: List[TaskInterception] = []
        self.coordination_active = False
        self.current_command_xml: Optional[str] = None
        self.agent_counter = 0
        
        # Task monitoring
        self.active_tasks: Dict[str, Dict] = {}
        self.task_lock = threading.Lock()
    
    def check_roman_coordination_directive(self) -> bool:
        """
        Check if current Roman command XML specifies Chronos coordination.
        In a real implementation, this would parse the active command's XML.
        """
        # Mock implementation - in reality this would check the active command's XML
        # For now, assume coordination is needed if we're in multi-agent scenario
        return len(self.active_tasks) > 1 or self.coordination_active
    
    def intercept_task_call(self, subagent_type: str, description: str, prompt: str) -> Dict[str, Any]:
        """
        Intercept a Task tool call and decide whether to coordinate through Chronos.
        
        Args:
            subagent_type: Type of agent being spawned
            description: Task description  
            prompt: Full prompt for the agent
            
        Returns:
            Dict containing intercept decision and coordination info
        """
        self.agent_counter += 1
        agent_id = f"{subagent_type}-{self.agent_counter}"
        
        # Estimate token usage from prompt length
        estimated_tokens = len(prompt.split()) * 1.5  # Rough estimation
        
        interception = TaskInterception(
            agent_type=subagent_type,
            description=description,
            prompt=prompt,
            timestamp=time.time(),
            estimated_tokens=int(estimated_tokens),
            intercept_reason="multi_agent_coordination_needed"
        )
        
        with self.task_lock:
            self.active_tasks[agent_id] = {
                "agent_type": subagent_type,
                "start_time": time.time(),
                "estimated_tokens": estimated_tokens,
                "status": "starting"
            }
        
        # Check if coordination is needed
        should_coordinate = self.check_roman_coordination_directive()
        
        if should_coordinate:
            self.logger.info(
                f"🎯 INTERCEPTED: {subagent_type} task - Routing through Chronos coordination"
            )
            
            # Register with Chronos monitoring
            register_agent_for_monitoring(agent_id, subagent_type)
            
            # Update initial token estimate
            update_agent_token_usage(agent_id, int(estimated_tokens))
            
            interception.coordination_applied = True
            interception.intercept_reason = "chronos_coordination_applied"
            
            # Start monitoring if not already active
            if not chronos_intervention.monitoring_active:
                chronos_intervention.start_monitoring()
                self.logger.info("🔥 Chronos monitoring activated due to task interception")
        
        else:
            self.logger.info(f"📝 PASSTHROUGH: {subagent_type} task - No coordination needed")
        
        self.interceptions.append(interception)
        
        return {
            "intercept_applied": should_coordinate,
            "agent_id": agent_id,
            "coordination_reason": interception.intercept_reason,
            "estimated_tokens": estimated_tokens,
            "monitoring_active": chronos_intervention.monitoring_active
        }
    
    def update_task_completion(self, agent_id: str, actual_tokens: int, success: bool) -> None:
        """Update task completion information"""
        with self.task_lock:
            if agent_id in self.active_tasks:
                task = self.active_tasks[agent_id]
                task["actual_tokens"] = actual_tokens
                task["success"] = success
                task["end_time"] = time.time()
                task["duration"] = task["end_time"] - task["start_time"]
                task["status"] = "completed"
                
                # Update Chronos monitoring
                update_agent_token_usage(agent_id, actual_tokens)
                
                self.logger.info(
                    f"✅ TASK COMPLETED: {agent_id} - "
                    f"Tokens: {actual_tokens:,} (est: {task['estimated_tokens']:,.0f}) - "
                    f"Duration: {task['duration']:.1f}s"
                )
    
    def apply_compression_if_needed(self, agent_id: str, output: str) -> str:
        """Apply Chronos compression to agent output if intervention is active"""
        if agent_id in self.active_tasks and chronos_intervention.monitoring_active:
            # Get compressed output from Chronos
            compressed_output = chronos_intervention.compress_agent_output(agent_id, output)
            
            if len(compressed_output) < len(output):
                reduction_pct = (len(output) - len(compressed_output)) / len(output)
                self.logger.info(
                    f"🗜️ COMPRESSION APPLIED: {agent_id} - "
                    f"Reduced by {reduction_pct:.1%} ({len(output)} → {len(compressed_output)} chars)"
                )
            
            return compressed_output
        
        return output
    
    def get_interception_report(self) -> Dict[str, Any]:
        """Generate comprehensive interception report"""
        total_tasks = len(self.interceptions)
        coordinated_tasks = sum(1 for i in self.interceptions if i.coordination_applied)
        
        total_estimated_tokens = sum(i.estimated_tokens for i in self.interceptions)
        
        return {
            "timestamp": datetime.now().isoformat(),
            "total_tasks_intercepted": total_tasks,
            "coordinated_tasks": coordinated_tasks,
            "passthrough_tasks": total_tasks - coordinated_tasks,
            "coordination_rate": coordinated_tasks / total_tasks if total_tasks > 0 else 0.0,
            "total_estimated_tokens": total_estimated_tokens,
            "active_tasks": len(self.active_tasks),
            "chronos_monitoring_active": chronos_intervention.monitoring_active,
            "recent_interceptions": [
                {
                    "agent_type": i.agent_type,
                    "description": i.description,
                    "estimated_tokens": i.estimated_tokens,
                    "coordination_applied": i.coordination_applied,
                    "timestamp": datetime.fromtimestamp(i.timestamp).isoformat()
                }
                for i in self.interceptions[-5:]
            ]
        }
    
    def enable_coordination_mode(self) -> None:
        """Manually enable coordination mode"""
        self.coordination_active = True
        self.logger.info("🎯 Chronos coordination mode ENABLED")
    
    def disable_coordination_mode(self) -> None:
        """Manually disable coordination mode"""
        self.coordination_active = False
        self.logger.info("📝 Chronos coordination mode DISABLED")


# Global interceptor instance
chronos_interceptor = ChronosTaskInterceptor()


def intercept_task_call(subagent_type: str, description: str, prompt: str) -> Dict[str, Any]:
    """Convenience function to intercept task calls"""
    return chronos_interceptor.intercept_task_call(subagent_type, description, prompt)


def update_task_completion(agent_id: str, actual_tokens: int, success: bool) -> None:
    """Convenience function to update task completion"""
    chronos_interceptor.update_task_completion(agent_id, actual_tokens, success)


def apply_output_compression(agent_id: str, output: str) -> str:
    """Convenience function to apply compression"""
    return chronos_interceptor.apply_compression_if_needed(agent_id, output)


def get_interception_report() -> Dict[str, Any]:
    """Convenience function to get interception report"""
    return chronos_interceptor.get_interception_report()


def enable_chronos_coordination():
    """Enable Chronos coordination mode"""
    chronos_interceptor.enable_coordination_mode()


def disable_chronos_coordination():
    """Disable Chronos coordination mode"""
    chronos_interceptor.disable_coordination_mode()


if __name__ == "__main__":
    # Test the interceptor system
    print("🧪 Testing Chronos Task Interceptor System")
    
    # Enable coordination mode for testing
    enable_chronos_coordination()
    
    # Simulate task interceptions
    print("\n🎯 Simulating task interceptions...")
    
    # First task - should trigger coordination
    result1 = intercept_task_call(
        "hephaestus", 
        "Core test execution",
        "Execute comprehensive testing of the BMAD orchestration layer modules..."
    )
    print(f"Task 1: {result1['intercept_applied']} - {result1['coordination_reason']}")
    
    # Second task - coordination already active
    result2 = intercept_task_call(
        "artemis",
        "Test research analysis", 
        "Research and analyze the testing modules and documentation files..."
    )
    print(f"Task 2: {result2['intercept_applied']} - {result2['coordination_reason']}")
    
    # Third task - coordination active
    result3 = intercept_task_call(
        "athena",
        "Quality validation analysis",
        "Perform strategic quality validation on the entire BMAD integration system..."
    )
    print(f"Task 3: {result3['intercept_applied']} - {result3['coordination_reason']}")
    
    # Simulate task completions
    print("\n✅ Simulating task completions...")
    update_task_completion(result1['agent_id'], 102000, True)  # Over budget
    update_task_completion(result2['agent_id'], 54000, True)   # Over budget
    update_task_completion(result3['agent_id'], 52600, True)   # Over budget
    
    # Test compression
    print("\n🗜️ Testing compression...")
    test_output = "This is a very verbose output that should be compressed by Chronos intervention system when token usage exceeds thresholds."
    compressed = apply_output_compression(result1['agent_id'], test_output)
    print(f"Original: {len(test_output)} chars")
    print(f"Compressed: {len(compressed)} chars")
    
    # Get final report
    report = get_interception_report()
    print(f"\n📋 Interception Report:")
    print(f"Total Tasks: {report['total_tasks_intercepted']}")
    print(f"Coordinated: {report['coordinated_tasks']}")
    print(f"Coordination Rate: {report['coordination_rate']:.1%}")
    print(f"Estimated Tokens: {report['total_estimated_tokens']:,.0f}")
    
    disable_chronos_coordination()
    print("\n✅ Test Complete")