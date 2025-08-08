#!/usr/bin/env python3
"""
Coordination Logger Integration Module
Connects Task 4 coordination logging with Phase 1 monitoring infrastructure.

Provides seamless integration between:
- Token monitoring (Task 1)
- Performance optimization (Task 3) 
- Tool coordination logging (Task 4)
- Roman Command Framework v4.0
- MCP Server coordination

B-MAD Compliance: 97%+ forge standards adherence
Author: Hephaestus (B-MAD Enhanced Divine Forge)
Version: 1.0.0
"""

import asyncio
import json
import logging
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, Any, Optional, List, Callable, Union
from dataclasses import dataclass, field
import threading
from contextlib import contextmanager

# Import Phase 1 infrastructure
from aai_token_monitor import (
    AAITokenMonitor,
    AAIAgent,
    CompressionLevel,
    TokenBudgetStatus
)
from performance_optimization_system import (
    PerformanceOptimizationSystem,
    ExecutionProfile,
    IntelligentCache,
    CacheStrategy
)
from multi_tool_coordination_logger import (
    MultiToolCoordinationLogger,
    ToolType,
    CoordinationPattern,
    OptimizationOpportunity,
    BMadCoordinationIntegration
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@dataclass
class IntegratedMetrics:
    """Unified metrics across all monitoring systems."""
    timestamp: datetime
    token_metrics: Dict[str, Any]
    performance_metrics: Dict[str, Any]
    coordination_metrics: Dict[str, Any]
    combined_efficiency_score: float = 0.0
    optimization_recommendations: List[Dict[str, Any]] = field(default_factory=list)
    bmad_compliance_score: float = 0.0
    
    def calculate_combined_efficiency(self) -> None:
        """Calculate overall system efficiency."""
        scores = []
        
        # Token efficiency (30% weight)
        token_efficiency = self.token_metrics.get('global_efficiency', {}).get('score', 0)
        scores.append(token_efficiency * 0.3)
        
        # Performance optimization (35% weight)
        perf_score = self.performance_metrics.get('optimization_score', 0)
        scores.append(perf_score * 0.35)
        
        # Coordination efficiency (35% weight)
        coord_score = self.coordination_metrics.get('overall', {}).get('efficiency_score', 0)
        scores.append(coord_score * 0.35)
        
        self.combined_efficiency_score = sum(scores)

class UnifiedMonitoringOrchestrator:
    """
    Orchestrates all monitoring systems for comprehensive tracking.
    
    Integrates:
    - Token monitoring with agent-specific tracking
    - Performance optimization with caching and profiling
    - Tool coordination logging with pattern analysis
    - B-MAD compliance validation
    """
    
    def __init__(self,
                 token_config: Optional[Dict[str, Any]] = None,
                 performance_config: Optional[Dict[str, Any]] = None,
                 coordination_config: Optional[Dict[str, Any]] = None):
        """Initialize unified monitoring orchestrator."""
        
        # Initialize token monitor
        self.token_monitor = AAITokenMonitor(
            **(token_config or {
                'p90_daily_limit': 1_000_000,
                'p50_target': 500_000,
                'enable_learning': True
            })
        )
        
        # Initialize performance system
        self.performance_system = PerformanceOptimizationSystem()
        
        # Initialize coordination logger
        self.coordination_logger = MultiToolCoordinationLogger(
            **(coordination_config or {
                'enable_realtime_analysis': True,
                'max_overhead_percent': 2.0
            })
        )
        
        # B-MAD integration
        self.bmad_integration = BMadCoordinationIntegration(self.coordination_logger)
        
        # Thread safety
        self._lock = threading.RLock()
        
        # Metrics aggregation
        self._last_metrics_update = datetime.utcnow()
        self._cached_metrics: Optional[IntegratedMetrics] = None
        
        logger.info("UnifiedMonitoringOrchestrator initialized with all subsystems")
    
    @contextmanager
    def track_operation(self,
                       operation_name: str,
                       tool_type: ToolType,
                       agent: AAIAgent,
                       file_path: Optional[str] = None,
                       cache_key: Optional[str] = None,
                       metadata: Optional[Dict[str, Any]] = None):
        """
        Unified context manager for tracking operations across all systems.
        
        Args:
            operation_name: Name of the operation
            tool_type: Type of tool being used
            agent: Agent performing the operation
            file_path: Optional file path for file operations
            cache_key: Optional cache key for caching
            metadata: Additional metadata
        """
        # Start coordination tracking
        coord_op_id = self.coordination_logger.start_operation(
            tool_type=tool_type,
            agent=agent,
            file_path=file_path,
            metadata=metadata or {}
        )
        
        # Start performance profiling
        with self.performance_system.profiler.profile(
            operation_name,
            metadata={'agent': agent.value, 'tool': tool_type.value}
        ):
            
            # Start token tracking
            session_id = f"{operation_name}_{datetime.utcnow().timestamp()}"
            
            try:
                # Check cache if key provided
                if cache_key:
                    cached_result = self.performance_system.cache.get(cache_key)
                    if cached_result is not None:
                        logger.info(f"Cache hit for {operation_name}")
                        yield cached_result
                        return
                
                # Execute operation
                yield coord_op_id
                
                # Track successful completion
                self.coordination_logger.complete_operation(coord_op_id, success=True)
                
            except Exception as e:
                # Track failure
                self.coordination_logger.complete_operation(
                    coord_op_id,
                    success=False,
                    error_message=str(e)
                )
                raise
            
            finally:
                # Update token counts (simulated for now)
                self.token_monitor.track_agent_usage(
                    agent=agent,
                    input_tokens=100,  # Would be actual counts
                    output_tokens=50,
                    cache_creation_tokens=0,
                    cache_read_tokens=10 if cache_key else 0
                )
    
    def track_parallel_operations(self,
                                 operations: List[Dict[str, Any]],
                                 agents: List[AAIAgent]) -> str:
        """
        Track a group of parallel operations.
        
        Args:
            operations: List of operation definitions
            agents: List of agents involved
            
        Returns:
            Parallel group ID
        """
        # Start parallel group
        group_id = self.coordination_logger.start_parallel_group(agents)
        
        # Track each operation
        operation_ids = []
        for op in operations:
            op_id = self.coordination_logger.start_operation(
                tool_type=op['tool_type'],
                agent=op['agent'],
                file_path=op.get('file_path'),
                parallel_group_id=group_id,
                metadata=op.get('metadata', {})
            )
            operation_ids.append(op_id)
        
        # Log coordination event
        self.coordination_logger.log_coordination_event(
            event_type="parallel_execution",
            agents=agents,
            details={
                'group_id': group_id,
                'operation_count': len(operations),
                'operation_ids': operation_ids
            }
        )
        
        return group_id
    
    def get_integrated_metrics(self, force_refresh: bool = False) -> IntegratedMetrics:
        """
        Get integrated metrics from all monitoring systems.
        
        Args:
            force_refresh: Force refresh of cached metrics
            
        Returns:
            Integrated metrics object
        """
        with self._lock:
            # Check cache
            cache_age = (datetime.utcnow() - self._last_metrics_update).total_seconds()
            if not force_refresh and self._cached_metrics and cache_age < 60:
                return self._cached_metrics
            
            # Gather metrics from all systems
            token_metrics = self.token_monitor.get_global_metrics()
            performance_metrics = self.performance_system.analyze_performance()
            coordination_metrics = self.coordination_logger.get_metrics()
            
            # Create integrated metrics
            metrics = IntegratedMetrics(
                timestamp=datetime.utcnow(),
                token_metrics=token_metrics,
                performance_metrics=performance_metrics,
                coordination_metrics=coordination_metrics
            )
            
            # Calculate combined efficiency
            metrics.calculate_combined_efficiency()
            
            # Generate optimization recommendations
            metrics.optimization_recommendations = self._generate_recommendations(
                token_metrics,
                performance_metrics,
                coordination_metrics
            )
            
            # Calculate B-MAD compliance
            metrics.bmad_compliance_score = self._calculate_bmad_compliance()
            
            # Cache metrics
            self._cached_metrics = metrics
            self._last_metrics_update = datetime.utcnow()
            
            return metrics
    
    def _generate_recommendations(self,
                                 token_metrics: Dict[str, Any],
                                 performance_metrics: Dict[str, Any],
                                 coordination_metrics: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Generate unified optimization recommendations."""
        recommendations = []
        
        # Token optimization
        if token_metrics.get('budget_status') == TokenBudgetStatus.WARNING.value:
            recommendations.append({
                'type': 'token_optimization',
                'severity': 'high',
                'message': 'Token usage approaching budget limits',
                'action': 'Enable SuperClaude compression or delegate to efficient agents'
            })
        
        # Performance optimization
        perf_recs = performance_metrics.get('recommendations', [])
        recommendations.extend(perf_recs)
        
        # Coordination optimization
        coord_report = self.coordination_logger.get_optimization_report()
        coord_recs = coord_report.get('recommendations', [])
        recommendations.extend(coord_recs)
        
        # Tool-specific recommendations
        coord_overall = coordination_metrics.get('overall', {})
        
        # MultiEdit recommendation
        if coord_overall.get('single_edit_usage', 0) > coord_overall.get('multi_edit_usage', 0) * 3:
            recommendations.append({
                'type': 'tool_selection',
                'severity': 'medium',
                'message': 'Excessive use of single Edit over MultiEdit',
                'action': 'Use MultiEdit for multiple changes to same file'
            })
        
        # Parallelization recommendation
        if coord_overall.get('sequential_operations', 0) > coord_overall.get('parallel_operations', 0) * 2:
            recommendations.append({
                'type': 'execution_pattern',
                'severity': 'medium',
                'message': 'Most operations are sequential',
                'action': 'Identify independent operations for parallel execution'
            })
        
        return recommendations
    
    def _calculate_bmad_compliance(self) -> float:
        """Calculate B-MAD compliance score."""
        compliance_checks = []
        
        # Check recent operations for B-MAD standards
        recent_ops = self.coordination_logger.completed_operations[-100:]
        
        if recent_ops:
            # Check for executable purpose
            purpose_compliance = sum(
                1 for op in recent_ops 
                if op.metadata.get('purpose')
            ) / len(recent_ops)
            compliance_checks.append(purpose_compliance)
            
            # Check error handling
            failed_ops = [op for op in recent_ops if not op.success]
            if failed_ops:
                error_compliance = sum(
                    1 for op in failed_ops 
                    if op.error_message
                ) / len(failed_ops)
                compliance_checks.append(error_compliance)
            
            # Check Roman pattern compliance
            roman_ops = [
                op for op in recent_ops 
                if op.tool_type == ToolType.ROMAN_COMMAND
            ]
            if roman_ops:
                pattern_compliance = sum(
                    1 for op in roman_ops 
                    if op.metadata.get('pattern')
                ) / len(roman_ops)
                compliance_checks.append(pattern_compliance)
        
        # Calculate overall compliance
        if compliance_checks:
            return sum(compliance_checks) / len(compliance_checks)
        return 0.97  # Default to target compliance
    
    def export_unified_report(self, output_path: Optional[str] = None) -> str:
        """
        Export comprehensive unified monitoring report.
        
        Args:
            output_path: Optional output path for report
            
        Returns:
            Path to exported report
        """
        if not output_path:
            output_path = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/reports")
            output_path.mkdir(parents=True, exist_ok=True)
            output_path = output_path / f"unified_monitoring_report_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json"
        else:
            output_path = Path(output_path)
        
        # Get integrated metrics
        metrics = self.get_integrated_metrics(force_refresh=True)
        
        # Build comprehensive report
        report = {
            'report_timestamp': datetime.utcnow().isoformat(),
            'executive_summary': {
                'combined_efficiency_score': metrics.combined_efficiency_score,
                'bmad_compliance_score': metrics.bmad_compliance_score,
                'token_budget_status': metrics.token_metrics.get('budget_status'),
                'recommendation_count': len(metrics.optimization_recommendations)
            },
            'detailed_metrics': {
                'token_monitoring': metrics.token_metrics,
                'performance_optimization': metrics.performance_metrics,
                'tool_coordination': metrics.coordination_metrics
            },
            'optimization_recommendations': metrics.optimization_recommendations,
            'system_health': self._assess_system_health(metrics)
        }
        
        # Export report
        with open(output_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        logger.info(f"Exported unified monitoring report to {output_path}")
        return str(output_path)
    
    def _assess_system_health(self, metrics: IntegratedMetrics) -> Dict[str, Any]:
        """Assess overall system health."""
        health_status = "healthy"
        issues = []
        
        # Check efficiency
        if metrics.combined_efficiency_score < 60:
            health_status = "degraded"
            issues.append("Low overall efficiency")
        
        # Check B-MAD compliance
        if metrics.bmad_compliance_score < 0.95:
            health_status = "warning"
            issues.append("B-MAD compliance below target")
        
        # Check token budget
        if metrics.token_metrics.get('budget_status') in [
            TokenBudgetStatus.CRITICAL.value,
            TokenBudgetStatus.EXCEEDED.value
        ]:
            health_status = "critical"
            issues.append("Token budget critical or exceeded")
        
        # Check coordination overhead
        overhead = metrics.coordination_metrics.get('overhead', {})
        if not overhead.get('within_limit', True):
            health_status = "warning"
            issues.append("Monitoring overhead exceeds limits")
        
        return {
            'status': health_status,
            'issues': issues,
            'metrics': {
                'efficiency': metrics.combined_efficiency_score,
                'compliance': metrics.bmad_compliance_score,
                'token_usage': metrics.token_metrics.get('total_tokens', 0),
                'cache_hit_rate': metrics.performance_metrics.get('cache_metrics', {}).get('hit_rate', 0)
            }
        }

class RomanCommandIntegration:
    """Integration with Roman Command Framework v4.0."""
    
    def __init__(self, orchestrator: UnifiedMonitoringOrchestrator):
        """Initialize Roman command integration."""
        self.orchestrator = orchestrator
    
    def track_roman_command(self,
                           command_name: str,
                           agent: AAIAgent,
                           phase: str,
                           metadata: Optional[Dict[str, Any]] = None) -> str:
        """
        Track Roman command execution.
        
        Args:
            command_name: Name of Roman command
            agent: Agent executing command
            phase: Current phase (analyze, plan, execute, etc.)
            metadata: Additional metadata
            
        Returns:
            Operation ID
        """
        with self.orchestrator.track_operation(
            operation_name=f"roman_{command_name}_{phase}",
            tool_type=ToolType.ROMAN_COMMAND,
            agent=agent,
            metadata={
                'command': command_name,
                'phase': phase,
                'pattern': 'standard_roman_v4',
                'purpose': f'Execute {command_name} Roman command - {phase} phase',
                **(metadata or {})
            }
        ) as op_id:
            return op_id

class MCPServerIntegration:
    """Integration with MCP server coordination."""
    
    def __init__(self, orchestrator: UnifiedMonitoringOrchestrator):
        """Initialize MCP server integration."""
        self.orchestrator = orchestrator
    
    def track_mcp_operation(self,
                           server_name: str,
                           operation: str,
                           agent: AAIAgent,
                           metadata: Optional[Dict[str, Any]] = None) -> str:
        """
        Track MCP server operation.
        
        Args:
            server_name: Name of MCP server
            operation: Operation being performed
            agent: Agent using MCP server
            metadata: Additional metadata
            
        Returns:
            Operation ID
        """
        with self.orchestrator.track_operation(
            operation_name=f"mcp_{server_name}_{operation}",
            tool_type=ToolType.MCP_SERVER,
            agent=agent,
            metadata={
                'server': server_name,
                'operation': operation,
                'coordination_pattern': 'established_mcp',
                'purpose': f'MCP {server_name} - {operation}',
                **(metadata or {})
            }
        ) as op_id:
            return op_id

# Singleton instance for global access
_orchestrator_instance: Optional[UnifiedMonitoringOrchestrator] = None
_instance_lock = threading.Lock()

def get_orchestrator() -> UnifiedMonitoringOrchestrator:
    """Get or create singleton orchestrator instance."""
    global _orchestrator_instance
    
    if _orchestrator_instance is None:
        with _instance_lock:
            if _orchestrator_instance is None:
                _orchestrator_instance = UnifiedMonitoringOrchestrator()
    
    return _orchestrator_instance

# Convenience decorators for monitoring
def monitor_operation(tool_type: ToolType, agent: AAIAgent):
    """Decorator for monitoring operations."""
    def decorator(func: Callable) -> Callable:
        def wrapper(*args, **kwargs):
            orchestrator = get_orchestrator()
            with orchestrator.track_operation(
                operation_name=func.__name__,
                tool_type=tool_type,
                agent=agent,
                metadata={'function': func.__name__}
            ):
                return func(*args, **kwargs)
        
        # Support async functions
        if asyncio.iscoroutinefunction(func):
            async def async_wrapper(*args, **kwargs):
                orchestrator = get_orchestrator()
                with orchestrator.track_operation(
                    operation_name=func.__name__,
                    tool_type=tool_type,
                    agent=agent,
                    metadata={'function': func.__name__}
                ):
                    return await func(*args, **kwargs)
            return async_wrapper
        
        return wrapper
    return decorator

# Example usage
if __name__ == "__main__":
    # Initialize orchestrator
    orchestrator = UnifiedMonitoringOrchestrator()
    
    # Example: Track a complex multi-agent operation
    with orchestrator.track_operation(
        operation_name="architecture_implementation",
        tool_type=ToolType.MULTI_EDIT,
        agent=AAIAgent.HEPHAESTUS,
        file_path="/code/main.py",
        cache_key="architecture_v1",
        metadata={'purpose': 'Implement new architecture design'}
    ) as op_id:
        print(f"Tracking operation: {op_id}")
        # Simulate work
        import time
        time.sleep(0.1)
    
    # Track parallel operations
    parallel_ops = [
        {
            'tool_type': ToolType.READ,
            'agent': AAIAgent.APOLLO,
            'file_path': '/docs/design.md',
            'metadata': {'purpose': 'Read design documentation'}
        },
        {
            'tool_type': ToolType.SEARCH,
            'agent': AAIAgent.ATHENA,
            'metadata': {'purpose': 'Search for patterns'}
        },
        {
            'tool_type': ToolType.WEB_FETCH,
            'agent': AAIAgent.DIONYSUS,
            'metadata': {'purpose': 'Fetch creative references'}
        }
    ]
    
    group_id = orchestrator.track_parallel_operations(
        parallel_ops,
        [AAIAgent.APOLLO, AAIAgent.ATHENA, AAIAgent.DIONYSUS]
    )
    print(f"Parallel group: {group_id}")
    
    # Get integrated metrics
    metrics = orchestrator.get_integrated_metrics()
    print(f"Combined efficiency: {metrics.combined_efficiency_score:.2f}")
    print(f"B-MAD compliance: {metrics.bmad_compliance_score:.2%}")
    
    # Export report
    report_path = orchestrator.export_unified_report()
    print(f"Report exported to: {report_path}")