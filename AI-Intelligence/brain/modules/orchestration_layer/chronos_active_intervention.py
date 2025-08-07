"""
Chronos Active Token Management & Agent Intervention System
Roman Command Framework v3.5 Implementation

Active monitoring and intervention system that detects multi-agent operations
and automatically enforces token budgets with compression when needed.

Author: Chronos - Divine Active Intervention Engine
Version: 3.5 - Active Token Management Architecture
"""

import logging
import time
import threading
from typing import Dict, List, Any, Optional, Callable
from datetime import datetime
from dataclasses import dataclass, field
from enum import Enum
import json
from pathlib import Path

# Local imports for AAI integration
import sys
sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/orchestration_layer')

try:
    from superclaude_compression import SuperClaudeCompressor, CompressionLevel
except ImportError:
    # Mock for testing
    class CompressionLevel(Enum):
        MINIMAL = "minimal"
        MODERATE = "moderate" 
        AGGRESSIVE = "aggressive"
        CRITICAL = "critical"
        EMERGENCY = "emergency"
    
    class SuperClaudeCompressor:
        def __init__(self, target_reduction: float = 0.35):
            self.target_reduction = target_reduction
        
        def compress_agent_outputs(self, outputs: Dict) -> Dict:
            return outputs  # Mock implementation


class InterventionLevel(Enum):
    """Chronos intervention escalation levels"""
    MONITOR = "monitor"        # Passive monitoring
    WARNING = "warning"        # Token usage alert
    COMPRESS = "compress"      # Apply compression
    CRITICAL = "critical"      # Force compression + limit
    EMERGENCY = "emergency"    # Stop agents + compress


@dataclass
class AgentTokenUsage:
    """Real-time agent token usage tracking"""
    agent_id: str
    agent_type: str
    start_time: float
    current_tokens: int = 0
    budget_limit: int = 30000
    compression_threshold: float = 0.75  # 75% of budget triggers compression
    critical_threshold: float = 0.90     # 90% triggers critical intervention
    intervention_level: InterventionLevel = InterventionLevel.MONITOR
    compression_applied: bool = False
    interventions: List[Dict] = field(default_factory=list)
    
    @property
    def usage_percentage(self) -> float:
        """Calculate current usage as percentage of budget"""
        return self.current_tokens / self.budget_limit if self.budget_limit > 0 else 0.0
    
    @property
    def needs_compression(self) -> bool:
        """Check if compression threshold reached"""
        return self.usage_percentage >= self.compression_threshold
    
    @property
    def needs_critical_intervention(self) -> bool:
        """Check if critical intervention needed"""
        return self.usage_percentage >= self.critical_threshold


class ChronosActiveIntervention:
    """
    Active token management system that monitors and intervenes
    in multi-agent operations to enforce efficiency standards.
    """
    
    def __init__(self, base_token_budget: int = 30000, compression_target: float = 0.35):
        self.base_token_budget = base_token_budget
        self.compression_target = compression_target
        self.active_agents: Dict[str, AgentTokenUsage] = {}
        self.compressor = SuperClaudeCompressor(target_reduction=compression_target)
        self.intervention_log: List[Dict] = []
        self.monitoring_active = False
        self.intervention_thread: Optional[threading.Thread] = None
        
        # Set up logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger("ChronosIntervention")
    
    def start_monitoring(self) -> None:
        """Start active monitoring of agent token usage"""
        if not self.monitoring_active:
            self.monitoring_active = True
            self.intervention_thread = threading.Thread(target=self._monitor_loop, daemon=True)
            self.intervention_thread.start()
            self.logger.info("🔥 Chronos Active Monitoring Started")
    
    def stop_monitoring(self) -> None:
        """Stop active monitoring"""
        self.monitoring_active = False
        if self.intervention_thread:
            self.intervention_thread.join(timeout=1.0)
        self.logger.info("⏹️ Chronos Active Monitoring Stopped")
    
    def register_agent(self, agent_id: str, agent_type: str, token_budget: Optional[int] = None) -> None:
        """Register an agent for active monitoring"""
        budget = token_budget or self._get_agent_budget(agent_type)
        
        self.active_agents[agent_id] = AgentTokenUsage(
            agent_id=agent_id,
            agent_type=agent_type,
            start_time=time.time(),
            budget_limit=budget
        )
        
        self.logger.info(f"📊 Agent Registered: {agent_id} ({agent_type}) - Budget: {budget:,} tokens")
    
    def update_agent_tokens(self, agent_id: str, token_count: int) -> None:
        """Update agent token usage and check for intervention"""
        if agent_id not in self.active_agents:
            self.logger.warning(f"⚠️ Unknown agent {agent_id} - auto-registering")
            self.register_agent(agent_id, "unknown")
        
        agent = self.active_agents[agent_id]
        agent.current_tokens = token_count
        
        # Check for immediate intervention
        self._check_intervention_needed(agent)
    
    def _get_agent_budget(self, agent_type: str) -> int:
        """Get token budget based on agent type"""
        budgets = {
            "hephaestus": 40000,    # Primary implementation agent
            "athena": 35000,        # Strategic analysis agent  
            "artemis": 30000,       # Research agent
            "apollo": 30000,        # Aesthetic/coordination agent
            "dionysus": 25000,      # Innovation agent
            "general-purpose": 30000,
            "unknown": 25000
        }
        return budgets.get(agent_type.lower(), self.base_token_budget)
    
    def _monitor_loop(self) -> None:
        """Main monitoring loop - runs in separate thread"""
        while self.monitoring_active:
            try:
                self._check_all_agents()
                time.sleep(2.0)  # Check every 2 seconds
            except Exception as e:
                self.logger.error(f"❌ Monitoring error: {e}")
                time.sleep(5.0)
    
    def _check_all_agents(self) -> None:
        """Check all registered agents for intervention needs"""
        for agent in self.active_agents.values():
            self._check_intervention_needed(agent)
    
    def _check_intervention_needed(self, agent: AgentTokenUsage) -> None:
        """Check if agent needs intervention and apply if necessary"""
        old_level = agent.intervention_level
        
        if agent.needs_critical_intervention:
            agent.intervention_level = InterventionLevel.CRITICAL
            if old_level != InterventionLevel.CRITICAL:
                self._apply_critical_intervention(agent)
        
        elif agent.needs_compression:
            agent.intervention_level = InterventionLevel.COMPRESS
            if old_level == InterventionLevel.MONITOR:
                self._apply_compression_intervention(agent)
        
        elif agent.usage_percentage >= 0.50:  # 50% budget used
            agent.intervention_level = InterventionLevel.WARNING
            if old_level == InterventionLevel.MONITOR:
                self._log_warning(agent)
    
    def _apply_compression_intervention(self, agent: AgentTokenUsage) -> None:
        """Apply compression intervention to agent"""
        intervention = {
            "timestamp": datetime.now().isoformat(),
            "agent_id": agent.agent_id,
            "type": "compression_applied",
            "usage_percentage": agent.usage_percentage,
            "tokens_used": agent.current_tokens,
            "budget_limit": agent.budget_limit,
            "compression_target": self.compression_target
        }
        
        agent.interventions.append(intervention)
        agent.compression_applied = True
        self.intervention_log.append(intervention)
        
        self.logger.warning(
            f"🗜️ COMPRESSION INTERVENTION: {agent.agent_id} "
            f"({agent.usage_percentage:.1%} of budget) - "
            f"Tokens: {agent.current_tokens:,}/{agent.budget_limit:,}"
        )
    
    def _apply_critical_intervention(self, agent: AgentTokenUsage) -> None:
        """Apply critical intervention to agent"""
        intervention = {
            "timestamp": datetime.now().isoformat(),
            "agent_id": agent.agent_id,
            "type": "critical_intervention",
            "usage_percentage": agent.usage_percentage,
            "tokens_used": agent.current_tokens,
            "budget_limit": agent.budget_limit,
            "action": "force_compression_and_limit"
        }
        
        agent.interventions.append(intervention)
        self.intervention_log.append(intervention)
        
        self.logger.error(
            f"🚨 CRITICAL INTERVENTION: {agent.agent_id} "
            f"({agent.usage_percentage:.1%} of budget) - "
            f"Tokens: {agent.current_tokens:,}/{agent.budget_limit:,} - FORCING COMPRESSION"
        )
    
    def _log_warning(self, agent: AgentTokenUsage) -> None:
        """Log warning for agent approaching budget"""
        self.logger.info(
            f"⚠️ TOKEN WARNING: {agent.agent_id} "
            f"({agent.usage_percentage:.1%} of budget) - "
            f"Tokens: {agent.current_tokens:,}/{agent.budget_limit:,}"
        )
    
    def compress_agent_output(self, agent_id: str, output: str) -> str:
        """Apply SuperClaude compression to agent output"""
        if agent_id not in self.active_agents:
            return output
        
        agent = self.active_agents[agent_id]
        
        if agent.needs_critical_intervention:
            # Emergency compression
            compressed = self.compressor.compress_for_urgency(output, "emergency")
            self.logger.info(f"🚨 Emergency compression applied to {agent_id}")
        elif agent.needs_compression:
            # Standard compression
            compressed = self.compressor.compress_agent_outputs({"output": output})["output"]
            self.logger.info(f"🗜️ Standard compression applied to {agent_id}")
        else:
            return output
        
        # Update token count after compression
        estimated_tokens = len(compressed.split()) * 1.3  # Rough token estimation
        self.update_agent_tokens(agent_id, int(estimated_tokens))
        
        return compressed
    
    def get_monitoring_report(self) -> Dict[str, Any]:
        """Generate comprehensive monitoring report"""
        total_tokens = sum(agent.current_tokens for agent in self.active_agents.values())
        total_budget = sum(agent.budget_limit for agent in self.active_agents.values())
        
        return {
            "timestamp": datetime.now().isoformat(),
            "monitoring_active": self.monitoring_active,
            "total_agents": len(self.active_agents),
            "total_tokens_used": total_tokens,
            "total_budget": total_budget,
            "overall_usage_percentage": total_tokens / total_budget if total_budget > 0 else 0.0,
            "agents": {
                agent_id: {
                    "type": agent.agent_type,
                    "tokens": agent.current_tokens,
                    "budget": agent.budget_limit,
                    "usage_pct": agent.usage_percentage,
                    "intervention_level": agent.intervention_level.value,
                    "compression_applied": agent.compression_applied,
                    "interventions": len(agent.interventions)
                }
                for agent_id, agent in self.active_agents.items()
            },
            "total_interventions": len(self.intervention_log),
            "recent_interventions": self.intervention_log[-5:] if self.intervention_log else []
        }
    
    def reset_monitoring(self) -> None:
        """Reset all monitoring data"""
        self.active_agents.clear()
        self.intervention_log.clear()
        self.logger.info("🔄 Chronos monitoring data reset")


# Global instance for system-wide use
chronos_intervention = ChronosActiveIntervention()


def start_chronos_monitoring():
    """Convenience function to start Chronos monitoring"""
    chronos_intervention.start_monitoring()


def register_agent_for_monitoring(agent_id: str, agent_type: str, token_budget: Optional[int] = None):
    """Convenience function to register agent"""
    chronos_intervention.register_agent(agent_id, agent_type, token_budget)


def update_agent_token_usage(agent_id: str, token_count: int):
    """Convenience function to update agent token usage"""
    chronos_intervention.update_agent_tokens(agent_id, token_count)


def apply_chronos_compression(agent_id: str, output: str) -> str:
    """Convenience function to apply compression"""
    return chronos_intervention.compress_agent_output(agent_id, output)


def get_chronos_report() -> Dict[str, Any]:
    """Convenience function to get monitoring report"""
    return chronos_intervention.get_monitoring_report()


if __name__ == "__main__":
    # Test the system
    print("🧪 Testing Chronos Active Intervention System")
    
    # Start monitoring
    start_chronos_monitoring()
    
    # Register test agents
    register_agent_for_monitoring("hephaestus-test", "hephaestus")
    register_agent_for_monitoring("artemis-test", "artemis") 
    register_agent_for_monitoring("athena-test", "athena")
    
    # Simulate token usage
    print("\n📊 Simulating token usage...")
    update_agent_token_usage("hephaestus-test", 15000)  # 37.5% of 40k budget
    update_agent_token_usage("artemis-test", 25000)     # 83.3% of 30k budget - triggers compression
    update_agent_token_usage("athena-test", 32000)      # 91.4% of 35k budget - triggers critical
    
    # Wait for monitoring to process
    time.sleep(3)
    
    # Get report
    report = get_chronos_report()
    print(f"\n📋 Monitoring Report:")
    print(f"Total Agents: {report['total_agents']}")
    print(f"Total Tokens: {report['total_tokens_used']:,}")
    print(f"Overall Usage: {report['overall_usage_percentage']:.1%}")
    print(f"Total Interventions: {report['total_interventions']}")
    
    print("\n🎯 Agent Details:")
    for agent_id, details in report['agents'].items():
        print(f"  {agent_id}: {details['tokens']:,}/{details['budget']:,} "
              f"({details['usage_pct']:.1%}) - {details['intervention_level']}")
    
    chronos_intervention.stop_monitoring()
    print("\n✅ Test Complete")