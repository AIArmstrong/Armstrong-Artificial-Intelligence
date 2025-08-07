"""
Innovate Command Phase 2 Integration Module
Complete Integration Architecture for Enhanced Workflow Orchestration

Seamlessly integrates Phase 2 enhancements with Phase 1 foundation
and prepares for Phase 3 learning optimization.

Author: Athena - Master of Strategic Intelligence
Version: 1.0 - Integration Excellence Edition
"""

import asyncio
import logging
from typing import Dict, List, Any, Optional, Tuple, Callable
from dataclasses import dataclass, field
from datetime import datetime
import json
from pathlib import Path
import numpy as np

# Import Phase 2 components
from innovate_phase2_coordinator import (
    InnovatePhase2Coordinator,
    EnhancedOrchestrationTask,
    WorkflowOptimizationMetrics,
    ValidationGateResult,
    ValidationGateType
)
from innovate_validation_gates import (
    InnovateValidationGates,
    GateValidationResult,
    ValidationIssue,
    ValidationSeverity
)
from innovate_parallel_engine import (
    InnovateParallelEngine,
    ParallelExecutionPlan,
    ExecutionMode,
    ResourceAllocation
)

# Import base components
from multi_agent_coordinator import (
    MultiAgentCoordinator,
    OrchestrationTask,
    OrchestrationSession,
    TaskStatus,
    TaskPriority
)


@dataclass
class Phase2IntegrationConfig:
    """Configuration for Phase 2 integration"""
    enable_validation_gates: bool = True
    enable_parallel_execution: bool = True
    enable_quality_assurance: bool = True
    enable_error_recovery: bool = True
    confidence_threshold: float = 0.85
    max_parallel_agents: int = 5
    optimization_mode: str = "balanced"  # time, resource, balanced
    validation_strictness: str = "standard"  # relaxed, standard, strict


@dataclass
class IntegratedWorkflowResult:
    """Complete workflow execution result"""
    workflow_id: str
    success: bool
    confidence_score: float
    total_duration: float
    phase1_results: Dict[str, Any]
    phase2_enhancements: Dict[str, Any]
    validation_results: Dict[str, GateValidationResult]
    execution_results: Dict[str, Any]
    quality_report: Dict[str, Any]
    optimization_metrics: WorkflowOptimizationMetrics
    errors: List[Dict[str, Any]] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)


class InnovatePhase2Integration:
    """
    Complete Phase 2 Integration System
    
    Orchestrates:
    - Phase 1 foundation integration
    - Enhanced agent coordination
    - 4-gate validation system
    - Parallel execution optimization
    - Quality assurance framework
    - Error handling and recovery
    - Phase 3 preparation
    """
    
    def __init__(self, config: Optional[Phase2IntegrationConfig] = None):
        """Initialize Phase 2 integration system"""
        self.config = config or Phase2IntegrationConfig()
        self.logger = self._setup_logging()
        
        # Initialize components
        self.phase2_coordinator = InnovatePhase2Coordinator()
        self.validation_gates = InnovateValidationGates()
        self.parallel_engine = InnovateParallelEngine(
            max_parallel_slots=self.config.max_parallel_agents
        )
        
        # Integration state
        self.workflow_history: List[IntegratedWorkflowResult] = []
        self.active_workflows: Dict[str, Any] = {}
        
        # Performance tracking
        self.integration_metrics = {
            "total_workflows": 0,
            "successful_workflows": 0,
            "average_confidence": 0.0,
            "average_duration": 0.0,
            "validation_pass_rate": 0.0,
            "parallel_efficiency": 0.0
        }
        
        # Phase 3 preparation
        self.learning_events: List[Dict[str, Any]] = []
        
        self.logger.info("Phase 2 Integration initialized with strategic intelligence")
    
    def _setup_logging(self) -> logging.Logger:
        """Setup integration logging"""
        logger = logging.getLogger("innovate_phase2_integration")
        logger.setLevel(logging.INFO)
        
        log_file = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/logs/phase2_integration.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
    
    async def execute_integrated_workflow(
        self,
        innovation_request: Dict[str, Any],
        phase1_tasks: List[OrchestrationTask],
        task_executors: Dict[str, Callable],
        progress_callback: Optional[Callable] = None
    ) -> IntegratedWorkflowResult:
        """
        Execute complete integrated workflow with Phase 2 enhancements
        
        Args:
            innovation_request: Original innovation request with context
            phase1_tasks: Tasks from Phase 1 foundation
            task_executors: Task executor functions
            progress_callback: Optional progress callback
            
        Returns:
            Complete workflow execution result
        """
        workflow_id = f"workflow_{int(datetime.now().timestamp())}"
        self.logger.info(f"Starting integrated workflow: {workflow_id}")
        
        # Initialize result
        result = IntegratedWorkflowResult(
            workflow_id=workflow_id,
            success=False,
            confidence_score=0.0,
            total_duration=0.0,
            phase1_results={},
            phase2_enhancements={},
            validation_results={},
            execution_results={},
            quality_report={},
            optimization_metrics=WorkflowOptimizationMetrics()
        )
        
        start_time = datetime.now().timestamp()
        
        try:
            # Store active workflow
            self.active_workflows[workflow_id] = {
                "status": "initializing",
                "start_time": start_time
            }
            
            # Phase 2.1: Enhance tasks with strategic intelligence
            enhanced_tasks, optimization_metrics = await self._enhance_workflow_tasks(
                phase1_tasks, innovation_request
            )
            result.optimization_metrics = optimization_metrics
            result.phase2_enhancements["task_enhancements"] = len(enhanced_tasks)
            
            # Phase 2.2: Create parallel execution plan
            execution_plan = await self._create_execution_plan(
                enhanced_tasks, innovation_request
            )
            result.phase2_enhancements["execution_plan"] = {
                "waves": len(execution_plan.execution_waves),
                "parallelism": execution_plan.parallelism_factor,
                "efficiency": execution_plan.efficiency_score
            }
            
            # Phase 2.3: Execute validation gates
            if self.config.enable_validation_gates:
                validation_results = await self._execute_workflow_validation(
                    enhanced_tasks, innovation_request, execution_plan
                )
                result.validation_results = validation_results
                
                # Check validation results
                validation_passed = self._check_validation_results(validation_results)
                if not validation_passed:
                    result.errors.append({
                        "phase": "validation",
                        "message": "Critical validation gates failed",
                        "details": self._get_validation_failures(validation_results)
                    })
                    
                    # Decide whether to continue
                    if self.config.validation_strictness == "strict":
                        raise ValueError("Validation failed in strict mode")
            
            # Phase 2.4: Execute parallel workflow
            if self.config.enable_parallel_execution:
                execution_results = await self._execute_parallel_workflow(
                    execution_plan, enhanced_tasks, task_executors, progress_callback
                )
                result.execution_results = execution_results
            else:
                # Fallback to sequential execution
                execution_results = await self._execute_sequential_workflow(
                    enhanced_tasks, task_executors, progress_callback
                )
                result.execution_results = execution_results
            
            # Phase 2.5: Generate quality assurance report
            if self.config.enable_quality_assurance:
                quality_report = await self._generate_quality_report(
                    result.validation_results, optimization_metrics, execution_results
                )
                result.quality_report = quality_report
                result.confidence_score = quality_report.get("overall_quality_score", 0.0)
            
            # Phase 2.6: Process results and recommendations
            result.success = self._evaluate_workflow_success(result)
            result.recommendations = await self._generate_recommendations(result)
            
            # Prepare for Phase 3
            await self._prepare_phase3_learning(workflow_id, result)
            
        except Exception as e:
            self.logger.error(f"Workflow {workflow_id} failed: {str(e)}")
            result.errors.append({
                "phase": "execution",
                "message": str(e),
                "critical": True
            })
            
            # Error recovery
            if self.config.enable_error_recovery:
                recovery_result = await self._attempt_error_recovery(
                    workflow_id, e, result
                )
                if recovery_result:
                    result = recovery_result
        
        finally:
            # Calculate final metrics
            result.total_duration = datetime.now().timestamp() - start_time
            
            # Update integration metrics
            self._update_integration_metrics(result)
            
            # Store in history
            self.workflow_history.append(result)
            
            # Remove from active
            if workflow_id in self.active_workflows:
                del self.active_workflows[workflow_id]
        
        self.logger.info(
            f"Workflow {workflow_id} completed: success={result.success}, "
            f"confidence={result.confidence_score:.2f}, duration={result.total_duration:.1f}s"
        )
        
        return result
    
    async def _enhance_workflow_tasks(
        self,
        phase1_tasks: List[OrchestrationTask],
        innovation_request: Dict[str, Any]
    ) -> Tuple[List[EnhancedOrchestrationTask], WorkflowOptimizationMetrics]:
        """Enhance Phase 1 tasks with Phase 2 intelligence"""
        
        self.logger.info(f"Enhancing {len(phase1_tasks)} tasks with strategic intelligence")
        
        # Prepare innovation context
        innovation_context = {
            "innovation_type": innovation_request.get("type", "optimization"),
            "idea_description": innovation_request.get("idea", ""),
            "research_depth": innovation_request.get("research_pages", 30),
            "aai_goals": [
                "Transform ideas into perfect implementation",
                "Achieve hyper-intelligent automation",
                "Create self-improving systems"
            ],
            "strategic_goals": innovation_request.get("goals", []),
            "constraints": innovation_request.get("constraints", {})
        }
        
        # Enhance tasks
        enhanced_tasks, metrics = await self.phase2_coordinator.enhance_orchestration_with_intelligence(
            phase1_tasks, innovation_context
        )
        
        return enhanced_tasks, metrics
    
    async def _create_execution_plan(
        self,
        enhanced_tasks: List[EnhancedOrchestrationTask],
        innovation_request: Dict[str, Any]
    ) -> ParallelExecutionPlan:
        """Create optimized parallel execution plan"""
        
        # Build dependency map
        dependencies = {}
        for task in enhanced_tasks:
            dependencies[task.task_id] = task.dependencies
        
        # Create execution plan
        plan = await self.parallel_engine.create_parallel_execution_plan(
            enhanced_tasks,
            dependencies,
            self.config.optimization_mode
        )
        
        return plan
    
    async def _execute_workflow_validation(
        self,
        enhanced_tasks: List[EnhancedOrchestrationTask],
        innovation_request: Dict[str, Any],
        execution_plan: ParallelExecutionPlan
    ) -> Dict[str, GateValidationResult]:
        """Execute validation gates for workflow"""
        
        self.logger.info("Executing 4-gate validation system")
        
        validation_results = {}
        
        # Prepare validation context
        validation_context = {
            "aai_goals": innovation_request.get("aai_goals", []),
            "innovation_type": innovation_request.get("type", "optimization"),
            "idea_description": innovation_request.get("idea", ""),
            "completed_tasks": [],
            "agent_capabilities": self._get_agent_capabilities(),
            "available_resources": self._get_available_resources(),
            "execution_plan": execution_plan
        }
        
        # Execute validation gates
        gates = ["strategic_alignment", "resource_optimization", 
                 "execution_readiness", "synthesis_quality"]
        
        for gate in gates:
            # For synthesis quality, check all tasks
            if gate == "synthesis_quality":
                synthesis_tasks = [
                    t for t in enhanced_tasks
                    if "synthesis" in t.description.lower() or
                    "final" in t.description.lower()
                ]
                
                if synthesis_tasks:
                    # Validate synthesis tasks
                    gate_results = []
                    for task in synthesis_tasks:
                        task_data = self._task_to_dict(task)
                        result = await self.validation_gates.validate_gate(
                            gate, validation_context, task_data
                        )
                        gate_results.append(result)
                    
                    # Aggregate results
                    validation_results[gate] = self._aggregate_gate_results(gate, gate_results)
                else:
                    # No synthesis tasks, skip
                    continue
            else:
                # General validation
                result = await self.validation_gates.validate_gate(
                    gate, validation_context
                )
                validation_results[gate] = result
        
        return validation_results
    
    def _get_agent_capabilities(self) -> Dict[str, set]:
        """Get available agent capabilities"""
        return {
            "research_agent": {"web_search", "documentation_analysis", "synthesis"},
            "analysis_agent": {"code_analysis", "pattern_recognition", "optimization"},
            "implementation_agent": {"code_generation", "architecture_design", "integration"},
            "synthesis_agent": {"integration", "documentation", "quality_assurance"}
        }
    
    def _get_available_resources(self) -> Dict[str, float]:
        """Get available system resources"""
        return {
            "cpu_cores": self.parallel_engine.resource_pool["cpu"]["available_cores"],
            "memory_mb": self.parallel_engine.resource_pool["memory"]["available_mb"],
            "parallel_slots": self.config.max_parallel_agents
        }
    
    def _task_to_dict(self, task: EnhancedOrchestrationTask) -> Dict[str, Any]:
        """Convert enhanced task to dictionary for validation"""
        return {
            "task_id": task.task_id,
            "description": task.description,
            "agent_type": task.agent_type,
            "dependencies": task.dependencies,
            "resource_requirements": task.resource_requirements,
            "strategic_priority": task.strategic_priority,
            "innovation_potential": task.innovation_potential,
            "confidence_weight": task.confidence_weight
        }
    
    def _aggregate_gate_results(
        self,
        gate_name: str,
        results: List[GateValidationResult]
    ) -> GateValidationResult:
        """Aggregate multiple gate results"""
        
        if not results:
            return None
        
        # Aggregate metrics
        avg_confidence = np.mean([r.confidence_score for r in results])
        all_passed = all(r.passed for r in results)
        total_issues = []
        all_recommendations = []
        
        for result in results:
            total_issues.extend(result.issues_found)
            all_recommendations.extend(result.recommendations)
        
        # Remove duplicates
        unique_recommendations = list(set(all_recommendations))
        
        # Create aggregated result
        return GateValidationResult(
            gate_name=gate_name,
            passed=all_passed,
            confidence_score=avg_confidence,
            checks_performed=sum(r.checks_performed for r in results),
            issues_found=total_issues,
            metrics={
                "avg_confidence": avg_confidence,
                "pass_rate": sum(1 for r in results if r.passed) / len(results)
            },
            recommendations=unique_recommendations[:5],
            execution_time=sum(r.execution_time for r in results),
            evidence_summary={"aggregated_results": len(results)}
        )
    
    def _check_validation_results(
        self,
        validation_results: Dict[str, GateValidationResult]
    ) -> bool:
        """Check if validation passed"""
        
        for gate_name, result in validation_results.items():
            if not result:
                continue
                
            # Critical gates must pass
            if gate_name in ["strategic_alignment", "execution_readiness"]:
                if not result.passed:
                    return False
            
            # Check for critical issues
            critical_issues = [
                issue for issue in result.issues_found
                if issue.severity == ValidationSeverity.CRITICAL
            ]
            if critical_issues:
                return False
        
        return True
    
    def _get_validation_failures(
        self,
        validation_results: Dict[str, GateValidationResult]
    ) -> List[Dict[str, Any]]:
        """Get validation failure details"""
        
        failures = []
        
        for gate_name, result in validation_results.items():
            if not result or not result.passed:
                failures.append({
                    "gate": gate_name,
                    "confidence": result.confidence_score if result else 0.0,
                    "issues": len(result.issues_found) if result else 0,
                    "critical_issues": sum(
                        1 for issue in (result.issues_found if result else [])
                        if issue.severity == ValidationSeverity.CRITICAL
                    )
                })
        
        return failures
    
    async def _execute_parallel_workflow(
        self,
        execution_plan: ParallelExecutionPlan,
        enhanced_tasks: List[EnhancedOrchestrationTask],
        task_executors: Dict[str, Callable],
        progress_callback: Optional[Callable]
    ) -> Dict[str, Any]:
        """Execute workflow using parallel engine"""
        
        self.logger.info("Executing parallel workflow")
        
        # Create task map
        task_map = {task.task_id: task for task in enhanced_tasks}
        
        # Wrap executors with enhancement
        enhanced_executors = {}
        for task_id, executor in task_executors.items():
            if task_id in task_map:
                enhanced_executors[task_id] = self._create_enhanced_executor(
                    executor, task_map[task_id]
                )
        
        # Execute plan
        results = await self.parallel_engine.execute_parallel_plan(
            execution_plan,
            enhanced_executors,
            progress_callback
        )
        
        return results
    
    def _create_enhanced_executor(
        self,
        base_executor: Callable,
        enhanced_task: EnhancedOrchestrationTask
    ) -> Callable:
        """Create enhanced executor with monitoring"""
        
        async def enhanced_executor(task_id: str, allocation: ResourceAllocation) -> Dict[str, Any]:
            """Enhanced task executor"""
            
            # Pre-execution validation
            pre_validation = {
                "task_id": task_id,
                "confidence_weight": enhanced_task.confidence_weight,
                "resource_allocation": allocation
            }
            
            try:
                # Execute base task
                result = await base_executor(task_id, allocation)
                
                # Post-execution enhancement
                result["confidence_score"] = enhanced_task.confidence_weight
                result["strategic_value"] = enhanced_task.strategic_priority
                result["innovation_score"] = enhanced_task.innovation_potential
                
                return result
                
            except Exception as e:
                # Enhanced error handling
                error_result = await self.phase2_coordinator.handle_execution_error(
                    enhanced_task, e, {"allocation": allocation}
                )
                
                return {
                    "success": False,
                    "error": str(e),
                    "error_analysis": error_result,
                    "task_metadata": pre_validation
                }
        
        return enhanced_executor
    
    async def _execute_sequential_workflow(
        self,
        enhanced_tasks: List[EnhancedOrchestrationTask],
        task_executors: Dict[str, Callable],
        progress_callback: Optional[Callable]
    ) -> Dict[str, Any]:
        """Fallback sequential execution"""
        
        self.logger.info("Executing sequential workflow (fallback)")
        
        results = {
            "task_results": {},
            "total_duration": 0.0,
            "metrics": {}
        }
        
        start_time = datetime.now().timestamp()
        
        for idx, task in enumerate(enhanced_tasks):
            if task.task_id in task_executors:
                try:
                    task_result = await task_executors[task.task_id](task.task_id, None)
                    results["task_results"][task.task_id] = task_result
                    
                    if progress_callback:
                        progress = (idx + 1) / len(enhanced_tasks)
                        await progress_callback(progress, {task.task_id: task_result})
                        
                except Exception as e:
                    results["task_results"][task.task_id] = {
                        "success": False,
                        "error": str(e)
                    }
        
        results["total_duration"] = datetime.now().timestamp() - start_time
        results["metrics"]["success_rate"] = sum(
            1 for r in results["task_results"].values()
            if r.get("success", False)
        ) / max(1, len(results["task_results"]))
        
        return results
    
    async def _generate_quality_report(
        self,
        validation_results: Dict[str, GateValidationResult],
        optimization_metrics: WorkflowOptimizationMetrics,
        execution_results: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate comprehensive quality assurance report"""
        
        # Prepare validation results for reporting
        formatted_validation = {}
        for task_id, results in validation_results.items():
            if isinstance(results, dict):
                formatted_validation[task_id] = results
            else:
                formatted_validation[task_id] = {
                    ValidationGateType.STRATEGIC_ALIGNMENT: results
                }
        
        # Generate report
        quality_report = self.phase2_coordinator.generate_quality_assurance_report(
            formatted_validation, optimization_metrics
        )
        
        # Add execution metrics
        if "metrics" in execution_results:
            quality_report["execution_performance"] = execution_results["metrics"]
        
        return quality_report
    
    def _evaluate_workflow_success(self, result: IntegratedWorkflowResult) -> bool:
        """Evaluate overall workflow success"""
        
        # Check execution success
        if "task_results" in result.execution_results:
            task_success_rate = sum(
                1 for r in result.execution_results["task_results"].values()
                if r.get("success", False)
            ) / max(1, len(result.execution_results["task_results"]))
            
            if task_success_rate < 0.7:
                return False
        
        # Check validation results
        validation_passed = self._check_validation_results(result.validation_results)
        if not validation_passed and self.config.validation_strictness != "relaxed":
            return False
        
        # Check confidence score
        if result.confidence_score < self.config.confidence_threshold:
            return False
        
        # Check critical errors
        critical_errors = [e for e in result.errors if e.get("critical", False)]
        if critical_errors:
            return False
        
        return True
    
    async def _generate_recommendations(
        self,
        result: IntegratedWorkflowResult
    ) -> List[str]:
        """Generate strategic recommendations"""
        
        recommendations = []
        
        # Validation recommendations
        for gate_name, gate_result in result.validation_results.items():
            if gate_result and not gate_result.passed:
                recommendations.extend(gate_result.recommendations[:2])
        
        # Optimization recommendations
        if result.optimization_metrics.optimization_recommendations:
            recommendations.extend(
                result.optimization_metrics.optimization_recommendations[:2]
            )
        
        # Quality recommendations
        if "strategic_recommendations" in result.quality_report:
            for rec in result.quality_report["strategic_recommendations"][:2]:
                if isinstance(rec, dict):
                    recommendations.append(rec["recommendation"])
                else:
                    recommendations.append(rec)
        
        # Execution recommendations
        if result.execution_results.get("metrics", {}).get("success_rate", 1.0) < 0.9:
            recommendations.append(
                "Implement retry mechanisms for improved task success rate"
            )
        
        # Remove duplicates and limit
        unique_recommendations = []
        seen = set()
        for rec in recommendations:
            if rec not in seen:
                unique_recommendations.append(rec)
                seen.add(rec)
        
        return unique_recommendations[:10]
    
    async def _prepare_phase3_learning(
        self,
        workflow_id: str,
        result: IntegratedWorkflowResult
    ):
        """Prepare learning events for Phase 3"""
        
        learning_event = {
            "timestamp": datetime.now().isoformat(),
            "workflow_id": workflow_id,
            "success": result.success,
            "confidence_score": result.confidence_score,
            "duration": result.total_duration,
            "optimization_metrics": {
                "efficiency_gain": result.optimization_metrics.efficiency_gain,
                "success_probability": result.optimization_metrics.success_probability,
                "innovation_score": result.optimization_metrics.innovation_score
            },
            "validation_performance": {},
            "execution_performance": result.execution_results.get("metrics", {}),
            "errors": result.errors,
            "recommendations": result.recommendations
        }
        
        # Add validation performance
        for gate_name, gate_result in result.validation_results.items():
            if gate_result:
                learning_event["validation_performance"][gate_name] = {
                    "passed": gate_result.passed,
                    "confidence": gate_result.confidence_score,
                    "issues": len(gate_result.issues_found)
                }
        
        # Store learning event
        self.learning_events.append(learning_event)
        
        # Trigger Phase 3 preparation if available
        # This would integrate with Phase 3 learning system
        self.logger.info(f"Prepared learning event for workflow {workflow_id}")
    
    async def _attempt_error_recovery(
        self,
        workflow_id: str,
        error: Exception,
        partial_result: IntegratedWorkflowResult
    ) -> Optional[IntegratedWorkflowResult]:
        """Attempt to recover from workflow error"""
        
        self.logger.info(f"Attempting error recovery for workflow {workflow_id}")
        
        # Simple recovery strategies
        recovery_strategies = []
        
        # Timeout error - retry with extended timeout
        if "timeout" in str(error).lower():
            recovery_strategies.append({
                "strategy": "extend_timeout",
                "parameters": {"timeout_multiplier": 2.0}
            })
        
        # Resource error - reduce parallelism
        elif "resource" in str(error).lower():
            recovery_strategies.append({
                "strategy": "reduce_parallelism",
                "parameters": {"max_parallel": 2}
            })
        
        # Validation error - relax validation
        elif "validation" in str(error).lower():
            recovery_strategies.append({
                "strategy": "relax_validation",
                "parameters": {"strictness": "relaxed"}
            })
        
        # Attempt recovery
        for strategy in recovery_strategies[:1]:  # Try first strategy
            try:
                self.logger.info(f"Trying recovery strategy: {strategy['strategy']}")
                
                # Apply strategy parameters
                if strategy["strategy"] == "reduce_parallelism":
                    self.config.max_parallel_agents = strategy["parameters"]["max_parallel"]
                elif strategy["strategy"] == "relax_validation":
                    self.config.validation_strictness = strategy["parameters"]["strictness"]
                
                # Return partial result with recovery note
                partial_result.errors.append({
                    "phase": "recovery",
                    "message": f"Recovered using {strategy['strategy']}",
                    "original_error": str(error)
                })
                
                return partial_result
                
            except Exception as recovery_error:
                self.logger.error(f"Recovery failed: {recovery_error}")
        
        return None
    
    def _update_integration_metrics(self, result: IntegratedWorkflowResult):
        """Update integration performance metrics"""
        
        self.integration_metrics["total_workflows"] += 1
        
        if result.success:
            self.integration_metrics["successful_workflows"] += 1
        
        # Update averages
        n = self.integration_metrics["total_workflows"]
        
        # Average confidence
        prev_avg_conf = self.integration_metrics["average_confidence"]
        self.integration_metrics["average_confidence"] = (
            (prev_avg_conf * (n - 1) + result.confidence_score) / n
        )
        
        # Average duration
        prev_avg_dur = self.integration_metrics["average_duration"]
        self.integration_metrics["average_duration"] = (
            (prev_avg_dur * (n - 1) + result.total_duration) / n
        )
        
        # Validation pass rate
        validation_passed = self._check_validation_results(result.validation_results)
        prev_pass_rate = self.integration_metrics["validation_pass_rate"]
        self.integration_metrics["validation_pass_rate"] = (
            (prev_pass_rate * (n - 1) + (1.0 if validation_passed else 0.0)) / n
        )
        
        # Parallel efficiency
        if "metrics" in result.execution_results:
            efficiency = result.execution_results["metrics"].get("efficiency_vs_plan", 0.0)
            prev_efficiency = self.integration_metrics["parallel_efficiency"]
            self.integration_metrics["parallel_efficiency"] = (
                (prev_efficiency * (n - 1) + efficiency) / n
            )
    
    async def get_integration_insights(self) -> Dict[str, Any]:
        """Get comprehensive integration insights"""
        
        insights = {
            "performance_summary": self.integration_metrics.copy(),
            "component_insights": {},
            "workflow_trends": {},
            "optimization_opportunities": [],
            "phase3_readiness": {}
        }
        
        # Component insights
        insights["component_insights"]["coordinator"] = await self.phase2_coordinator.get_performance_insights()
        insights["component_insights"]["validation"] = await self.validation_gates.get_validation_insights()
        insights["component_insights"]["parallel_engine"] = self.parallel_engine.get_execution_insights()
        
        # Workflow trends
        if len(self.workflow_history) >= 5:
            recent_workflows = self.workflow_history[-10:]
            
            insights["workflow_trends"] = {
                "success_trend": self._calculate_trend([
                    w.success for w in recent_workflows
                ]),
                "confidence_trend": self._calculate_trend([
                    w.confidence_score for w in recent_workflows
                ]),
                "duration_trend": self._calculate_trend([
                    w.total_duration for w in recent_workflows
                ])
            }
        
        # Optimization opportunities
        if self.integration_metrics["average_confidence"] < 0.85:
            insights["optimization_opportunities"].append({
                "area": "Confidence Score",
                "current": f"{self.integration_metrics['average_confidence']:.2f}",
                "target": "0.85+",
                "recommendation": "Enhance validation and quality assurance"
            })
        
        if self.integration_metrics["validation_pass_rate"] < 0.9:
            insights["optimization_opportunities"].append({
                "area": "Validation Success",
                "current": f"{self.integration_metrics['validation_pass_rate']:.1%}",
                "target": "90%+",
                "recommendation": "Review and adjust validation criteria"
            })
        
        # Phase 3 readiness
        insights["phase3_readiness"] = {
            "learning_events_captured": len(self.learning_events),
            "workflow_history_size": len(self.workflow_history),
            "data_quality": self._assess_learning_data_quality(),
            "ready_for_optimization": len(self.learning_events) >= 10
        }
        
        return insights
    
    def _calculate_trend(self, values: List[float]) -> str:
        """Calculate trend from values"""
        
        if len(values) < 3:
            return "insufficient_data"
        
        # Convert booleans to float
        numeric_values = [float(v) for v in values]
        
        # Simple trend calculation
        first_half_avg = np.mean(numeric_values[:len(numeric_values)//2])
        second_half_avg = np.mean(numeric_values[len(numeric_values)//2:])
        
        change = second_half_avg - first_half_avg
        
        if change > 0.05:
            return "improving"
        elif change < -0.05:
            return "declining"
        else:
            return "stable"
    
    def _assess_learning_data_quality(self) -> float:
        """Assess quality of learning data for Phase 3"""
        
        if not self.learning_events:
            return 0.0
        
        quality_factors = []
        
        # Completeness - all fields populated
        complete_events = sum(
            1 for event in self.learning_events
            if all(key in event for key in [
                "workflow_id", "success", "confidence_score",
                "optimization_metrics", "validation_performance"
            ])
        )
        quality_factors.append(complete_events / len(self.learning_events))
        
        # Diversity - mix of success and failure
        success_rate = sum(1 for e in self.learning_events if e["success"]) / len(self.learning_events)
        diversity_score = 1.0 - abs(success_rate - 0.5) * 2  # Best at 50/50
        quality_factors.append(diversity_score)
        
        # Recency - recent events weighted higher
        if len(self.learning_events) > 1:
            # Simple recency check
            quality_factors.append(0.8)  # Placeholder
        
        return np.mean(quality_factors)
    
    def export_phase3_learning_data(self) -> Dict[str, Any]:
        """Export learning data for Phase 3 integration"""
        
        return {
            "export_timestamp": datetime.now().isoformat(),
            "workflow_count": len(self.workflow_history),
            "learning_events": self.learning_events,
            "performance_summary": self.integration_metrics,
            "optimization_history": [
                {
                    "workflow_id": w.workflow_id,
                    "optimization_metrics": {
                        "efficiency_gain": w.optimization_metrics.efficiency_gain,
                        "success_probability": w.optimization_metrics.success_probability,
                        "innovation_score": w.optimization_metrics.innovation_score,
                        "quality_score": w.optimization_metrics.quality_score
                    }
                }
                for w in self.workflow_history
            ],
            "recommendations_effectiveness": self._analyze_recommendations_effectiveness()
        }
    
    def _analyze_recommendations_effectiveness(self) -> Dict[str, Any]:
        """Analyze effectiveness of generated recommendations"""
        
        if len(self.workflow_history) < 2:
            return {"analysis": "insufficient_data"}
        
        # Track recommendation patterns
        recommendation_patterns = {}
        recommendation_outcomes = []
        
        for i in range(1, len(self.workflow_history)):
            prev_workflow = self.workflow_history[i-1]
            curr_workflow = self.workflow_history[i]
            
            # Check if recommendations were followed
            for rec in prev_workflow.recommendations:
                key = rec[:50]  # Truncate for grouping
                if key not in recommendation_patterns:
                    recommendation_patterns[key] = {"count": 0, "improvements": 0}
                
                recommendation_patterns[key]["count"] += 1
                
                # Check for improvement
                if curr_workflow.confidence_score > prev_workflow.confidence_score:
                    recommendation_patterns[key]["improvements"] += 1
        
        # Calculate effectiveness
        effectiveness_scores = {}
        for pattern, stats in recommendation_patterns.items():
            if stats["count"] > 0:
                effectiveness_scores[pattern] = stats["improvements"] / stats["count"]
        
        return {
            "recommendation_patterns": len(recommendation_patterns),
            "avg_effectiveness": np.mean(list(effectiveness_scores.values()))
                if effectiveness_scores else 0.0,
            "top_recommendations": sorted(
                effectiveness_scores.items(),
                key=lambda x: x[1],
                reverse=True
            )[:5]
        }


# Module interface functions
async def execute_innovate_workflow_with_phase2(
    innovation_request: Dict[str, Any],
    phase1_tasks: List[OrchestrationTask],
    task_executors: Dict[str, Callable],
    config: Optional[Phase2IntegrationConfig] = None,
    progress_callback: Optional[Callable] = None
) -> IntegratedWorkflowResult:
    """
    Execute complete innovation workflow with Phase 2 enhancements
    
    Args:
        innovation_request: Innovation request details
        phase1_tasks: Tasks from Phase 1
        task_executors: Task execution functions
        config: Phase 2 configuration
        progress_callback: Progress callback
        
    Returns:
        Integrated workflow result
    """
    integrator = InnovatePhase2Integration(config)
    return await integrator.execute_integrated_workflow(
        innovation_request,
        phase1_tasks,
        task_executors,
        progress_callback
    )


async def get_phase2_insights() -> Dict[str, Any]:
    """
    Get comprehensive Phase 2 integration insights
    
    Returns:
        Integration insights and metrics
    """
    integrator = InnovatePhase2Integration()
    return await integrator.get_integration_insights()


# Example usage
if __name__ == "__main__":
    async def test_phase2_integration():
        """Test complete Phase 2 integration"""
        
        print("Testing Phase 2 Integration System...")
        print("=" * 70)
        
        # Sample innovation request
        innovation_request = {
            "idea": "Create an AI-powered research automation system",
            "type": "breakthrough",
            "goals": [
                "Automate complex research workflows",
                "Integrate multiple data sources",
                "Generate actionable insights"
            ],
            "research_pages": 50,
            "constraints": {
                "time_limit": 3600,  # 1 hour
                "resource_limit": "moderate"
            }
        }
        
        # Sample Phase 1 tasks
        from multi_agent_coordinator import OrchestrationTask, TaskPriority
        
        phase1_tasks = [
            OrchestrationTask(
                task_id="research_001",
                description="Research AI automation methodologies",
                agent_type="research_agent",
                requirements={"depth": "comprehensive"},
                priority=TaskPriority.HIGH,
                estimated_duration=120.0
            ),
            OrchestrationTask(
                task_id="analysis_001",
                description="Analyze research findings for breakthrough potential",
                agent_type="analysis_agent",
                requirements={"type": "innovation_analysis"},
                priority=TaskPriority.HIGH,
                dependencies=["research_001"],
                estimated_duration=90.0
            ),
            OrchestrationTask(
                task_id="design_001",
                description="Design system architecture",
                agent_type="implementation_agent",
                requirements={"type": "architecture"},
                priority=TaskPriority.NORMAL,
                dependencies=["analysis_001"],
                estimated_duration=150.0
            ),
            OrchestrationTask(
                task_id="synthesis_001",
                description="Synthesize final implementation plan",
                agent_type="synthesis_agent",
                requirements={"format": "comprehensive"},
                priority=TaskPriority.NORMAL,
                dependencies=["design_001"],
                estimated_duration=60.0
            )
        ]
        
        # Mock task executors
        async def mock_task_executor(task_id: str, allocation: Any) -> Dict[str, Any]:
            """Mock task executor for testing"""
            await asyncio.sleep(1)  # Simulate work
            return {
                "success": True,
                "task_id": task_id,
                "output": f"Completed {task_id}",
                "insights": ["insight1", "insight2"]
            }
        
        task_executors = {
            task.task_id: mock_task_executor
            for task in phase1_tasks
        }
        
        # Progress tracking
        async def progress_handler(progress: float, results: Dict[str, Any]):
            print(f"Progress: {progress:.1%}")
        
        # Test configuration
        config = Phase2IntegrationConfig(
            enable_validation_gates=True,
            enable_parallel_execution=True,
            enable_quality_assurance=True,
            confidence_threshold=0.80,
            max_parallel_agents=3,
            optimization_mode="balanced"
        )
        
        # Execute workflow
        print("\nExecuting integrated workflow...")
        result = await execute_innovate_workflow_with_phase2(
            innovation_request,
            phase1_tasks,
            task_executors,
            config,
            progress_handler
        )
        
        # Display results
        print(f"\nWorkflow Results:")
        print(f"  Success: {result.success}")
        print(f"  Confidence: {result.confidence_score:.2f}")
        print(f"  Duration: {result.total_duration:.1f}s")
        print(f"  Efficiency: {result.optimization_metrics.efficiency_gain:.1%}")
        print(f"  Innovation Score: {result.optimization_metrics.innovation_score:.2f}")
        
        print(f"\nValidation Results:")
        for gate, gate_result in result.validation_results.items():
            if gate_result:
                print(f"  {gate}: {'PASS' if gate_result.passed else 'FAIL'} "
                      f"(confidence: {gate_result.confidence_score:.2f})")
        
        print(f"\nQuality Report:")
        if result.quality_report:
            print(f"  Overall Quality: {result.quality_report.get('overall_quality_score', 0):.2f}")
            print(f"  Risk Level: {result.quality_report.get('risk_assessment', {}).get('risk_level', 'unknown')}")
        
        if result.recommendations:
            print(f"\nStrategic Recommendations:")
            for idx, rec in enumerate(result.recommendations[:5], 1):
                print(f"  {idx}. {rec}")
        
        # Get insights
        print("\n" + "="*70)
        print("Integration Insights:")
        insights = await get_phase2_insights()
        
        print(f"\nPerformance Summary:")
        perf = insights["performance_summary"]
        print(f"  Total Workflows: {perf['total_workflows']}")
        print(f"  Success Rate: {perf['successful_workflows']/max(1, perf['total_workflows']):.1%}")
        print(f"  Avg Confidence: {perf['average_confidence']:.2f}")
        print(f"  Avg Duration: {perf['average_duration']:.1f}s")
        
        print("\nPhase 2 Integration testing complete!")
    
    # Run test
    asyncio.run(test_phase2_integration())