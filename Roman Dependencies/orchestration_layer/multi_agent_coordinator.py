"""
Multi-Agent Coordinator - Unified Orchestration System
Merges: mcp_orchestrator

Provides comprehensive multi-agent coordination, task delegation,
and orchestration management for the AAI system.

Author: Hephaestus - Master of Functional Architecture
Version: 2.0 - Unified Orchestration Layer
"""

import logging
import asyncio
import time
from typing import Dict, List, Any, Optional
from datetime import datetime
from dataclasses import dataclass
from enum import Enum


class OrchestrationMode(Enum):
    """Orchestration execution modes"""
    SEQUENTIAL = "sequential"
    PARALLEL = "parallel"
    HYBRID = "hybrid"
    ADAPTIVE = "adaptive"


class TaskPriority(Enum):
    """Task priority levels"""
    CRITICAL = "critical"
    HIGH = "high"
    NORMAL = "normal"
    LOW = "low"


class TaskStatus(Enum):
    """Task execution status"""
    PENDING = "pending"
    ASSIGNED = "assigned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


@dataclass
class OrchestrationTask:
    """Individual task within orchestration"""
    task_id: str
    description: str
    agent_type: str
    requirements: Dict[str, Any]
    priority: TaskPriority
    dependencies: List[str] = None
    estimated_duration: float = 0.0
    actual_duration: float = 0.0
    status: TaskStatus = TaskStatus.PENDING
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    assigned_agent: Optional[str] = None
    
    def __post_init__(self):
        if self.dependencies is None:
            self.dependencies = []


@dataclass
class OrchestrationSession:
    """Complete orchestration session"""
    session_id: str
    user_id: str
    query: str
    mode: OrchestrationMode
    tasks: List[OrchestrationTask]
    start_time: float
    end_time: Optional[float] = None
    overall_success: bool = False
    confidence_score: float = 0.0
    results: Dict[str, Any] = None
    metrics: Dict[str, Any] = None
    
    def __post_init__(self):
        if self.results is None:
            self.results = {}
        if self.metrics is None:
            self.metrics = {}


class MultiAgentCoordinator:
    """
    Unified Multi-Agent Coordination System
    
    Provides intelligent orchestration of multiple agents with:
    - Automatic task detection and delegation
    - Dependency management and execution ordering
    - Performance tracking and optimization
    - Error handling and recovery
    - Resource allocation and load balancing
    """
    
    def __init__(self):
        """Initialize multi-agent coordinator"""
        self.logger = self._setup_logging()
        
        # Session management
        self.active_sessions: Dict[str, OrchestrationSession] = {}
        self.session_history: List[OrchestrationSession] = []
        
        # Agent capabilities and availability
        self.available_agents = self._catalog_available_agents()
        self.agent_load: Dict[str, int] = {}
        
        # Orchestration configuration
        self.max_parallel_tasks = 5
        self.task_timeout = 300  # 5 minutes default
        self.retry_limit = 3
        
        # Performance metrics
        self.metrics = {
            "total_sessions": 0,
            "successful_sessions": 0,
            "total_tasks_orchestrated": 0,
            "average_session_duration": 0.0,
            "agent_utilization": {},
            "success_rates_by_task_type": {}
        }
        
        # Orchestration triggers and patterns
        self.orchestration_triggers = self._define_orchestration_triggers()
        
        self.logger.info("Multi-Agent Coordinator initialized")
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for coordinator"""
        logger = logging.getLogger("multi_agent_coordinator")
        logger.setLevel(logging.INFO)
        
        log_file = Path("C:/Users/Brandon/AAI/brain/logs/multi_agent_coordinator.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
        
    def _catalog_available_agents(self) -> Dict[str, Dict[str, Any]]:
        """Catalog available agents and their capabilities"""
        return {
            "research_agent": {
                "name": "Research Specialist",
                "capabilities": ["web_search", "documentation_analysis", "information_synthesis"],
                "specializations": ["market_research", "technical_research", "competitive_analysis"],
                "max_concurrent_tasks": 3,
                "average_task_duration": 45.0,
                "confidence_rating": 0.90
            },
            "analysis_agent": {
                "name": "Analysis Specialist",
                "capabilities": ["code_analysis", "security_audit", "performance_review"],
                "specializations": ["static_analysis", "dynamic_analysis", "vulnerability_assessment"],
                "max_concurrent_tasks": 2,
                "average_task_duration": 60.0,
                "confidence_rating": 0.95
            },
            "implementation_agent": {
                "name": "Implementation Specialist",
                "capabilities": ["code_generation", "architecture_design", "system_integration"],
                "specializations": ["backend_development", "frontend_development", "api_design"],
                "max_concurrent_tasks": 2,
                "average_task_duration": 90.0,
                "confidence_rating": 0.88
            },
            "testing_agent": {
                "name": "Testing Specialist",
                "capabilities": ["test_design", "test_execution", "quality_assurance"],
                "specializations": ["unit_testing", "integration_testing", "performance_testing"],
                "max_concurrent_tasks": 4,
                "average_task_duration": 30.0,
                "confidence_rating": 0.85
            },
            "integration_agent": {
                "name": "Integration Specialist",
                "capabilities": ["service_integration", "deployment", "monitoring"],
                "specializations": ["cloud_deployment", "ci_cd", "system_monitoring"],
                "max_concurrent_tasks": 3,
                "average_task_duration": 75.0,
                "confidence_rating": 0.82
            }
        }
        
    def _define_orchestration_triggers(self) -> Dict[str, List[str]]:
        """Define patterns that trigger orchestration"""
        return {
            "multi_step_indicators": [
                "and then", "followed by", "after that", "next step", "also need",
                "in addition", "furthermore", "meanwhile", "simultaneously"
            ],
            "external_service_keywords": [
                "slack", "github", "email", "calendar", "database", "api",
                "webhook", "notification", "integration", "sync", "deploy"
            ],
            "complexity_indicators": [
                "multiple", "several", "various", "complex", "comprehensive",
                "coordinate", "orchestrate", "manage", "automate", "optimize"
            ],
            "collaborative_keywords": [
                "collaborate", "coordinate", "combine", "merge", "integrate",
                "synchronize", "align", "consolidate", "unify"
            ]
        }

    async def should_orchestrate(self, query: str, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Determine if query requires orchestration"""
        
        if context is None:
            context = {}
            
        query_lower = query.lower()
        orchestration_score = 0.0
        triggers_found = []
        
        # Check for multi-step indicators
        multi_step_matches = sum(
            1 for indicator in self.orchestration_triggers["multi_step_indicators"]
            if indicator in query_lower
        )
        if multi_step_matches > 0:
            orchestration_score += 0.3
            triggers_found.append(f"multi_step ({multi_step_matches})")
            
        # Check for external service keywords
        service_matches = sum(
            1 for keyword in self.orchestration_triggers["external_service_keywords"]
            if keyword in query_lower
        )
        if service_matches > 0:
            orchestration_score += 0.4
            triggers_found.append(f"external_services ({service_matches})")
            
        # Check for complexity indicators
        complexity_matches = sum(
            1 for indicator in self.orchestration_triggers["complexity_indicators"]
            if indicator in query_lower
        )
        if complexity_matches > 0:
            orchestration_score += 0.2
            triggers_found.append(f"complexity ({complexity_matches})")
            
        # Check for collaborative keywords
        collab_matches = sum(
            1 for keyword in self.orchestration_triggers["collaborative_keywords"]
            if keyword in query_lower
        )
        if collab_matches > 0:
            orchestration_score += 0.1
            triggers_found.append(f"collaborative ({collab_matches})")
            
        # Check query length (longer queries may need orchestration)
        word_count = len(query.split())
        if word_count > 20:
            orchestration_score += 0.1
            triggers_found.append("long_query")
            
        # Convert to confidence score
        confidence = max(0.70, min(0.95, 0.70 + (orchestration_score * 0.15)))
        should_orchestrate = orchestration_score >= 0.3
        
        decision = {
            "should_orchestrate": should_orchestrate,
            "confidence": confidence,
            "orchestration_score": orchestration_score,
            "triggers_found": triggers_found,
            "reasoning": self._generate_orchestration_reasoning(
                should_orchestrate, triggers_found, orchestration_score
            ),
            "recommended_mode": self._recommend_orchestration_mode(query, orchestration_score)
        }
        
        self.logger.info(f"Orchestration decision: {should_orchestrate} (score: {orchestration_score:.2f})")
        return decision

    def _generate_orchestration_reasoning(
        self, 
        should_orchestrate: bool, 
        triggers: List[str], 
        score: float
    ) -> str:
        """Generate reasoning for orchestration decision"""
        
        if should_orchestrate:
            reasoning = f"Orchestration recommended (score: {score:.2f}) due to "
            if triggers:
                reasoning += f"detected patterns: {', '.join(triggers)}"
            else:
                reasoning += "task complexity indicators"
        else:
            reasoning = f"Single-agent execution suitable (score: {score:.2f})"
            if triggers:
                reasoning += f" despite some complexity indicators: {', '.join(triggers)}"
                
        return reasoning

    def _recommend_orchestration_mode(self, query: str, score: float) -> OrchestrationMode:
        """Recommend orchestration mode based on query analysis"""
        
        query_lower = query.lower()
        
        # High complexity suggests adaptive mode
        if score > 0.8:
            return OrchestrationMode.ADAPTIVE
            
        # Time-sensitive keywords suggest parallel
        if any(word in query_lower for word in ["urgent", "quickly", "asap", "immediately"]):
            return OrchestrationMode.PARALLEL
            
        # Sequential keywords suggest sequential
        if any(word in query_lower for word in ["step by step", "in order", "sequence", "workflow"]):
            return OrchestrationMode.SEQUENTIAL
            
        # Default to hybrid for moderate complexity
        return OrchestrationMode.HYBRID

    async def create_orchestration_session(
        self,
        query: str,
        user_id: str = "anonymous",
        mode: Optional[OrchestrationMode] = None,
        context: Dict[str, Any] = None
    ) -> OrchestrationSession:
        """Create new orchestration session"""
        
        session_id = f"orch_{user_id}_{int(time.time())}"
        
        if context is None:
            context = {}
            
        # Determine mode if not specified
        if mode is None:
            decision = await self.should_orchestrate(query, context)
            mode = decision["recommended_mode"]
            
        # Decompose query into tasks
        tasks = await self._decompose_query_into_tasks(query, context)
        
        session = OrchestrationSession(
            session_id=session_id,
            user_id=user_id,
            query=query,
            mode=mode,
            tasks=tasks,
            start_time=time.time()
        )
        
        self.active_sessions[session_id] = session
        self.logger.info(f"Created orchestration session: {session_id} with {len(tasks)} tasks")
        
        return session

    async def _decompose_query_into_tasks(
        self, 
        query: str, 
        context: Dict[str, Any]
    ) -> List[OrchestrationTask]:
        """Decompose complex query into manageable tasks"""
        
        tasks = []
        task_counter = 1
        
        # Analyze query for different task types
        query_lower = query.lower()
        
        # Research tasks
        if any(word in query_lower for word in ["research", "find", "search", "investigate", "analyze market"]):
            tasks.append(OrchestrationTask(
                task_id=f"research_{task_counter:03d}",
                description="Conduct research and information gathering",
                agent_type="research_agent",
                requirements={
                    "search_terms": self._extract_search_terms(query),
                    "depth": "comprehensive" if len(query.split()) > 30 else "standard"
                },
                priority=TaskPriority.HIGH,
                estimated_duration=45.0
            ))
            task_counter += 1
            
        # Analysis tasks
        if any(word in query_lower for word in ["analyze", "review", "assess", "evaluate", "audit"]):
            tasks.append(OrchestrationTask(
                task_id=f"analysis_{task_counter:03d}",
                description="Perform detailed analysis and assessment",
                agent_type="analysis_agent",
                requirements={
                    "analysis_type": self._determine_analysis_type(query),
                    "target": context.get("target_path", "system")
                },
                priority=TaskPriority.HIGH,
                dependencies=["research_001"] if tasks else [],
                estimated_duration=60.0
            ))
            task_counter += 1
            
        # Implementation tasks
        if any(word in query_lower for word in ["implement", "build", "create", "develop", "code"]):
            tasks.append(OrchestrationTask(
                task_id=f"implement_{task_counter:03d}",
                description="Implementation and development",
                agent_type="implementation_agent",
                requirements={
                    "scope": self._determine_implementation_scope(query),
                    "technologies": context.get("preferred_technologies", [])
                },
                priority=TaskPriority.NORMAL,
                dependencies=[t.task_id for t in tasks if t.agent_type in ["research_agent", "analysis_agent"]],
                estimated_duration=90.0
            ))
            task_counter += 1
            
        # Testing tasks
        if any(word in query_lower for word in ["test", "validate", "verify", "quality"]):
            tasks.append(OrchestrationTask(
                task_id=f"testing_{task_counter:03d}",
                description="Testing and quality assurance",
                agent_type="testing_agent",
                requirements={
                    "test_types": self._determine_test_types(query),
                    "coverage_requirements": context.get("test_coverage", 80)
                },
                priority=TaskPriority.NORMAL,
                dependencies=[t.task_id for t in tasks if t.agent_type == "implementation_agent"],
                estimated_duration=30.0
            ))
            task_counter += 1
            
        # Integration/Deployment tasks
        if any(word in query_lower for word in ["deploy", "integrate", "setup", "configure", "monitor"]):
            tasks.append(OrchestrationTask(
                task_id=f"integration_{task_counter:03d}",
                description="Integration and deployment",
                agent_type="integration_agent",
                requirements={
                    "deployment_target": context.get("deployment_target", "development"),
                    "monitoring_level": "standard"
                },
                priority=TaskPriority.LOW,
                dependencies=[t.task_id for t in tasks],  # Usually depends on everything
                estimated_duration=75.0
            ))
            task_counter += 1
            
        # If no specific tasks identified, create a general analysis task
        if not tasks:
            tasks.append(OrchestrationTask(
                task_id="general_001",
                description="General analysis and processing",
                agent_type="analysis_agent",
                requirements={"query": query},
                priority=TaskPriority.NORMAL,
                estimated_duration=45.0
            ))
            
        return tasks

    def _extract_search_terms(self, query: str) -> List[str]:
        """Extract search terms from query"""
        # Simple extraction - could be enhanced with NLP
        words = query.split()
        return [word.strip('.,!?') for word in words if len(word) > 3][:10]

    def _determine_analysis_type(self, query: str) -> str:
        """Determine type of analysis needed"""
        query_lower = query.lower()
        
        if "security" in query_lower:
            return "security_analysis"
        elif "performance" in query_lower:
            return "performance_analysis"
        elif "quality" in query_lower or "code" in query_lower:
            return "quality_analysis"
        elif "architecture" in query_lower:
            return "architecture_analysis"
        else:
            return "comprehensive_analysis"

    def _determine_implementation_scope(self, query: str) -> str:
        """Determine implementation scope"""
        query_lower = query.lower()
        
        if any(word in query_lower for word in ["api", "service", "backend"]):
            return "backend_service"
        elif any(word in query_lower for word in ["ui", "frontend", "interface"]):
            return "frontend_application"
        elif any(word in query_lower for word in ["database", "data", "storage"]):
            return "data_layer"
        else:
            return "full_stack"

    def _determine_test_types(self, query: str) -> List[str]:
        """Determine types of testing needed"""
        query_lower = query.lower()
        test_types = []
        
        if "unit" in query_lower:
            test_types.append("unit_testing")
        if "integration" in query_lower:
            test_types.append("integration_testing")
        if "performance" in query_lower:
            test_types.append("performance_testing")
        if "security" in query_lower:
            test_types.append("security_testing")
            
        return test_types if test_types else ["comprehensive_testing"]

    async def execute_orchestration_session(self, session_id: str) -> OrchestrationSession:
        """Execute complete orchestration session"""
        
        session = self.active_sessions.get(session_id)
        if not session:
            raise ValueError(f"Session not found: {session_id}")
            
        self.logger.info(f"Starting orchestration execution: {session_id}")
        
        try:
            # Execute tasks based on orchestration mode
            if session.mode == OrchestrationMode.SEQUENTIAL:
                await self._execute_sequential(session)
            elif session.mode == OrchestrationMode.PARALLEL:
                await self._execute_parallel(session)
            elif session.mode == OrchestrationMode.HYBRID:
                await self._execute_hybrid(session)
            else:  # ADAPTIVE
                await self._execute_adaptive(session)
                
            # Calculate session results
            session.end_time = time.time()
            session.overall_success = self._evaluate_session_success(session)
            session.confidence_score = self._calculate_session_confidence(session)
            session.results = await self._synthesize_session_results(session)
            session.metrics = self._calculate_session_metrics(session)
            
            # Update system metrics
            self._update_system_metrics(session)
            
            # Move to history
            self.session_history.append(session)
            del self.active_sessions[session_id]
            
            self.logger.info(f"Orchestration session completed: {session_id}")
            
        except Exception as e:
            session.end_time = time.time()
            self.logger.error(f"Orchestration session failed: {session_id} - {e}")
            raise
            
        return session

    async def _execute_sequential(self, session: OrchestrationSession):
        """Execute tasks sequentially respecting dependencies"""
        
        # Sort tasks by dependencies and priority
        ordered_tasks = self._order_tasks_by_dependencies(session.tasks)
        
        for task in ordered_tasks:
            # Check if dependencies are satisfied
            if not self._dependencies_satisfied(task, session.tasks):
                continue
                
            await self._execute_single_task(task, session)
            
            # If task failed and was critical, stop execution
            if task.status == TaskStatus.FAILED and task.priority in [TaskPriority.CRITICAL, TaskPriority.HIGH]:
                self.logger.warning(f"Critical task {task.task_id} failed, stopping sequential execution")
                break

    async def _execute_parallel(self, session: OrchestrationSession):
        """Execute tasks in parallel where possible"""
        
        # Group tasks by dependency level
        task_groups = self._group_tasks_by_dependency_level(session.tasks)
        
        for group in task_groups:
            # Execute each group in parallel
            await asyncio.gather(
                *[self._execute_single_task(task, session) for task in group],
                return_exceptions=True
            )

    async def _execute_hybrid(self, session: OrchestrationSession):
        """Execute tasks using hybrid approach"""
        
        # Execute high-priority tasks first in parallel
        high_priority_tasks = [t for t in session.tasks if t.priority in [TaskPriority.CRITICAL, TaskPriority.HIGH]]
        normal_tasks = [t for t in session.tasks if t.priority == TaskPriority.NORMAL]
        low_priority_tasks = [t for t in session.tasks if t.priority == TaskPriority.LOW]
        
        # Phase 1: High priority in parallel
        if high_priority_tasks:
            await asyncio.gather(
                *[self._execute_single_task(task, session) for task in high_priority_tasks],
                return_exceptions=True
            )
            
        # Phase 2: Normal tasks sequentially or in small parallel groups
        for task in normal_tasks:
            if self._dependencies_satisfied(task, session.tasks):
                await self._execute_single_task(task, session)
                
        # Phase 3: Low priority tasks in parallel
        if low_priority_tasks:
            await asyncio.gather(
                *[self._execute_single_task(task, session) for task in low_priority_tasks],
                return_exceptions=True
            )

    async def _execute_adaptive(self, session: OrchestrationSession):
        """Execute tasks using adaptive approach based on runtime conditions"""
        
        # Start with hybrid approach and adapt based on performance
        await self._execute_hybrid(session)
        
        # Analyze execution and potentially adjust remaining tasks
        # This is a simplified adaptive approach - could be much more sophisticated

    def _order_tasks_by_dependencies(self, tasks: List[OrchestrationTask]) -> List[OrchestrationTask]:
        """Order tasks respecting dependencies using topological sort"""
        
        # Create dependency graph
        task_map = {task.task_id: task for task in tasks}
        in_degree = {task.task_id: 0 for task in tasks}
        
        # Calculate in-degrees
        for task in tasks:
            for dep in task.dependencies:
                if dep in in_degree:
                    in_degree[task.task_id] += 1
                    
        # Topological sort
        queue = [task_id for task_id, degree in in_degree.items() if degree == 0]
        ordered = []
        
        while queue:
            # Sort by priority within the same dependency level
            queue.sort(key=lambda tid: task_map[tid].priority.value, reverse=True)
            current_id = queue.pop(0)
            current_task = task_map[current_id]
            ordered.append(current_task)
            
            # Reduce in-degree for dependent tasks
            for task in tasks:
                if current_id in task.dependencies:
                    in_degree[task.task_id] -= 1
                    if in_degree[task.task_id] == 0:
                        queue.append(task.task_id)
                        
        return ordered

    def _group_tasks_by_dependency_level(self, tasks: List[OrchestrationTask]) -> List[List[OrchestrationTask]]:
        """Group tasks by dependency level for parallel execution"""
        
        groups = []
        remaining_tasks = tasks.copy()
        
        while remaining_tasks:
            # Find tasks with no unmet dependencies
            current_group = []
            for task in remaining_tasks:
                if self._dependencies_satisfied(task, tasks):
                    current_group.append(task)
                    
            if not current_group:
                # Circular dependency or error - add remaining tasks to avoid infinite loop
                current_group = remaining_tasks
                
            groups.append(current_group)
            
            # Remove processed tasks
            for task in current_group:
                remaining_tasks.remove(task)
                
        return groups

    def _dependencies_satisfied(self, task: OrchestrationTask, all_tasks: List[OrchestrationTask]) -> bool:
        """Check if task dependencies are satisfied"""
        
        task_map = {t.task_id: t for t in all_tasks}
        
        for dep_id in task.dependencies:
            if dep_id in task_map:
                dep_task = task_map[dep_id]
                if dep_task.status != TaskStatus.COMPLETED:
                    return False
                    
        return True

    async def _execute_single_task(self, task: OrchestrationTask, session: OrchestrationSession):
        """Execute single orchestration task"""
        
        task.status = TaskStatus.IN_PROGRESS
        start_time = time.time()
        
        try:
            # Simulate agent assignment and execution
            agent_info = self.available_agents.get(task.agent_type, {})
            task.assigned_agent = agent_info.get("name", task.agent_type)
            
            # Mock task execution - replace with actual agent calls
            await asyncio.sleep(1)  # Simulate processing time
            
            # Simulate task results based on agent type
            if task.agent_type == "research_agent":
                task.result = {
                    "research_findings": f"Comprehensive research completed for: {task.description}",
                    "sources_found": 15,
                    "confidence": 0.90
                }
            elif task.agent_type == "analysis_agent":
                task.result = {
                    "analysis_results": f"Analysis completed: {task.description}",
                    "issues_found": 3,
                    "recommendations": 5,
                    "confidence": 0.95
                }
            elif task.agent_type == "implementation_agent":
                task.result = {
                    "implementation_status": "completed",
                    "features_implemented": 8,
                    "tests_passing": True,
                    "confidence": 0.88
                }
            elif task.agent_type == "testing_agent":
                task.result = {
                    "test_results": "all_passed",
                    "test_coverage": 85.5,
                    "issues_found": 2,
                    "confidence": 0.85
                }
            else:  # integration_agent
                task.result = {
                    "deployment_status": "successful",
                    "services_integrated": 4,
                    "monitoring_active": True,
                    "confidence": 0.82
                }
                
            task.status = TaskStatus.COMPLETED
            task.actual_duration = time.time() - start_time
            
            self.logger.info(f"Task {task.task_id} completed successfully")
            
        except Exception as e:
            task.status = TaskStatus.FAILED
            task.error = str(e)
            task.actual_duration = time.time() - start_time
            
            self.logger.error(f"Task {task.task_id} failed: {e}")

    def _evaluate_session_success(self, session: OrchestrationSession) -> bool:
        """Evaluate if orchestration session was successful"""
        
        completed_tasks = sum(1 for t in session.tasks if t.status == TaskStatus.COMPLETED)
        critical_failed = sum(1 for t in session.tasks 
                             if t.status == TaskStatus.FAILED and t.priority == TaskPriority.CRITICAL)
        
        # Session fails if any critical task failed
        if critical_failed > 0:
            return False
            
        # Session succeeds if >= 70% of tasks completed
        success_rate = completed_tasks / len(session.tasks) if session.tasks else 0
        return success_rate >= 0.7

    def _calculate_session_confidence(self, session: OrchestrationSession) -> float:
        """Calculate overall confidence score for session"""
        
        completed_tasks = [t for t in session.tasks if t.status == TaskStatus.COMPLETED and t.result]
        
        if not completed_tasks:
            return 0.0
            
        # Average confidence from successful tasks
        total_confidence = sum(t.result.get("confidence", 0.0) for t in completed_tasks)
        avg_confidence = total_confidence / len(completed_tasks)
        
        # Adjust for completion rate
        completion_rate = len(completed_tasks) / len(session.tasks)
        
        return avg_confidence * completion_rate

    async def _synthesize_session_results(self, session: OrchestrationSession) -> Dict[str, Any]:
        """Synthesize results from all session tasks"""
        
        completed_tasks = [t for t in session.tasks if t.status == TaskStatus.COMPLETED]
        failed_tasks = [t for t in session.tasks if t.status == TaskStatus.FAILED]
        
        synthesis = {
            "session_summary": {
                "total_tasks": len(session.tasks),
                "completed_tasks": len(completed_tasks),
                "failed_tasks": len(failed_tasks),
                "success_rate": len(completed_tasks) / len(session.tasks) if session.tasks else 0,
                "total_duration": session.end_time - session.start_time if session.end_time else 0
            },
            "results_by_agent_type": {},
            "key_findings": [],
            "recommendations": [],
            "errors": []
        }
        
        # Group results by agent type
        for task in completed_tasks:
            agent_type = task.agent_type
            if agent_type not in synthesis["results_by_agent_type"]:
                synthesis["results_by_agent_type"][agent_type] = []
                
            synthesis["results_by_agent_type"][agent_type].append({
                "task_id": task.task_id,
                "description": task.description,
                "result": task.result,
                "duration": task.actual_duration
            })
            
        # Collect key findings
        for task in completed_tasks:
            if task.result:
                # Extract key findings based on agent type
                if task.agent_type == "research_agent":
                    synthesis["key_findings"].append(f"Research: {task.result.get('research_findings', 'Completed')}")
                elif task.agent_type == "analysis_agent":
                    synthesis["key_findings"].append(f"Analysis: Found {task.result.get('issues_found', 0)} issues")
                    
        # Collect errors
        for task in failed_tasks:
            synthesis["errors"].append({
                "task_id": task.task_id,
                "agent_type": task.agent_type,
                "error": task.error
            })
            
        # Generate recommendations
        synthesis["recommendations"] = self._generate_session_recommendations(session, synthesis)
        
        return synthesis

    def _generate_session_recommendations(
        self, 
        session: OrchestrationSession, 
        synthesis: Dict[str, Any]
    ) -> List[str]:
        """Generate recommendations based on session results"""
        
        recommendations = []
        
        success_rate = synthesis["session_summary"]["success_rate"]
        
        if success_rate < 0.5:
            recommendations.append("Consider breaking down complex tasks into smaller, more manageable components")
            
        if synthesis["errors"]:
            recommendations.append("Review and address task execution errors to improve reliability")
            
        # Mode-specific recommendations
        if session.mode == OrchestrationMode.SEQUENTIAL and session.end_time:
            duration = session.end_time - session.start_time
            if duration > 300:  # 5 minutes
                recommendations.append("Consider parallel execution mode for better performance")
                
        return recommendations[:5]  # Limit to top 5

    def _calculate_session_metrics(self, session: OrchestrationSession) -> Dict[str, Any]:
        """Calculate detailed metrics for session"""
        
        return {
            "execution_time": (session.end_time or time.time()) - session.start_time,
            "tasks_per_minute": len(session.tasks) / ((session.end_time or time.time()) - session.start_time) * 60,
            "average_task_duration": sum(t.actual_duration for t in session.tasks) / len(session.tasks) if session.tasks else 0,
            "agent_utilization": {
                agent_type: sum(1 for t in session.tasks if t.agent_type == agent_type)
                for agent_type in self.available_agents.keys()
            },
            "mode_effectiveness": self._evaluate_mode_effectiveness(session)
        }

    def _evaluate_mode_effectiveness(self, session: OrchestrationSession) -> float:
        """Evaluate effectiveness of chosen orchestration mode"""
        
        # Simple effectiveness calculation based on success rate and timing
        success_rate = session.overall_success
        
        if session.end_time:
            planned_duration = sum(t.estimated_duration for t in session.tasks)
            actual_duration = session.end_time - session.start_time
            time_efficiency = min(1.0, planned_duration / actual_duration) if actual_duration > 0 else 0.5
        else:
            time_efficiency = 0.5
            
        return (success_rate + time_efficiency) / 2

    def _update_system_metrics(self, session: OrchestrationSession):
        """Update system-wide metrics based on session results"""
        
        self.metrics["total_sessions"] += 1
        
        if session.overall_success:
            self.metrics["successful_sessions"] += 1
            
        self.metrics["total_tasks_orchestrated"] += len(session.tasks)
        
        # Update average session duration
        if session.end_time:
            session_duration = session.end_time - session.start_time
            total_sessions = self.metrics["total_sessions"]
            current_avg = self.metrics["average_session_duration"]
            self.metrics["average_session_duration"] = (current_avg * (total_sessions - 1) + session_duration) / total_sessions

    def get_session_status(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Get status of orchestration session"""
        
        session = self.active_sessions.get(session_id)
        if not session:
            # Check history
            for hist_session in self.session_history:
                if hist_session.session_id == session_id:
                    session = hist_session
                    break
                    
        if not session:
            return None
            
        return {
            "session_id": session.session_id,
            "user_id": session.user_id,
            "query": session.query,
            "mode": session.mode.value,
            "status": "active" if session_id in self.active_sessions else "completed",
            "overall_success": session.overall_success,
            "confidence_score": session.confidence_score,
            "total_tasks": len(session.tasks),
            "completed_tasks": sum(1 for t in session.tasks if t.status == TaskStatus.COMPLETED),
            "failed_tasks": sum(1 for t in session.tasks if t.status == TaskStatus.FAILED),
            "execution_time": (session.end_time or time.time()) - session.start_time,
            "results_available": bool(session.results)
        }

    def get_coordinator_metrics(self) -> Dict[str, Any]:
        """Get coordinator performance metrics"""
        
        return {
            "system_metrics": self.metrics,
            "active_sessions": len(self.active_sessions),
            "session_history_count": len(self.session_history),
            "available_agents": len(self.available_agents),
            "orchestration_triggers": sum(len(triggers) for triggers in self.orchestration_triggers.values()),
            "configuration": {
                "max_parallel_tasks": self.max_parallel_tasks,
                "task_timeout": self.task_timeout,
                "retry_limit": self.retry_limit
            }
        }


# Global coordinator instance
_global_coordinator: Optional[MultiAgentCoordinator] = None

def get_multi_agent_coordinator() -> MultiAgentCoordinator:
    """Get global multi-agent coordinator instance"""
    global _global_coordinator
    
    if _global_coordinator is None:
        _global_coordinator = MultiAgentCoordinator()
        
    return _global_coordinator


async def orchestrate_query(
    query: str,
    user_id: str = "anonymous",
    mode: Optional[str] = None
) -> Dict[str, Any]:
    """
    Convenience function for orchestrating queries
    
    Usage in XML instructions:
    result = await orchestrate_query("Analyze security and implement improvements", "user123", "hybrid")
    """
    coordinator = get_multi_agent_coordinator()
    
    # Create and execute session
    orchestration_mode = OrchestrationMode(mode.lower()) if mode else None
    session = await coordinator.create_orchestration_session(query, user_id, orchestration_mode)
    completed_session = await coordinator.execute_orchestration_session(session.session_id)
    
    return completed_session.results or {}


# Testing function
async def test_multi_agent_coordinator():
    """Test multi-agent coordinator functionality"""
    print("Testing Multi-Agent Coordinator...")
    print("=" * 50)
    
    coordinator = get_multi_agent_coordinator()
    
    # Test coordinator metrics
    print("1. Coordinator Metrics:")
    metrics = coordinator.get_coordinator_metrics()
    print(f"   Available agents: {metrics['available_agents']}")
    print(f"   Active sessions: {metrics['active_sessions']}")
    print(f"   Orchestration triggers: {metrics['orchestration_triggers']}")
    
    # Test orchestration decision
    print("\n2. Orchestration Decision:")
    query = "Research market trends, analyze our current architecture, and implement security improvements"
    decision = await coordinator.should_orchestrate(query)
    print(f"   Should orchestrate: {decision['should_orchestrate']}")
    print(f"   Confidence: {decision['confidence']:.1%}")
    print(f"   Recommended mode: {decision['recommended_mode'].value}")
    
    # Test orchestration session
    print("\n3. Orchestration Session:")
    try:
        session = await coordinator.create_orchestration_session(query, "test_user")
        print(f"   Session ID: {session.session_id}")
        print(f"   Tasks created: {len(session.tasks)}")
        print(f"   Mode: {session.mode.value}")
        
        # Execute session
        completed_session = await coordinator.execute_orchestration_session(session.session_id)
        
        print(f"   Session completed: {completed_session.overall_success}")
        print(f"   Confidence: {completed_session.confidence_score:.1%}")
        print(f"   Results available: {bool(completed_session.results)}")
        
    except Exception as e:
        print(f"   Session failed: {e}")
    
    print("\nMulti-Agent Coordinator test completed!")
    return coordinator


if __name__ == "__main__":
    from pathlib import Path
    asyncio.run(test_multi_agent_coordinator())