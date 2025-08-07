"""
Innovate Command Parallel Execution Engine
High-Performance Concurrent Task Orchestration

Implements advanced parallel execution architecture with
resource optimization, dynamic scheduling, and real-time
performance monitoring for maximum efficiency.

Author: Athena - Master of Strategic Intelligence
Version: 1.0 - Parallel Excellence Edition
"""

import asyncio
import logging
import time
from typing import Dict, List, Any, Optional, Tuple, Set, Callable
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime
import numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
import queue
import threading
from collections import defaultdict


class ExecutionMode(Enum):
    """Task execution modes"""
    SEQUENTIAL = "sequential"
    PARALLEL = "parallel"
    BATCH = "batch"
    PIPELINE = "pipeline"
    ADAPTIVE = "adaptive"


class ResourceType(Enum):
    """System resource types"""
    CPU = "cpu"
    MEMORY = "memory"
    IO = "io"
    NETWORK = "network"
    GPU = "gpu"


@dataclass
class ExecutionSlot:
    """Parallel execution slot"""
    slot_id: str
    agent_type: str
    capacity: float = 1.0
    current_load: float = 0.0
    assigned_tasks: List[str] = field(default_factory=list)
    performance_history: List[float] = field(default_factory=list)
    last_active: float = field(default_factory=time.time)


@dataclass
class ResourceAllocation:
    """Resource allocation for task"""
    task_id: str
    cpu_cores: int = 1
    memory_mb: int = 512
    io_priority: int = 5  # 1-10
    network_bandwidth: int = 100  # Mbps
    gpu_allocation: float = 0.0  # 0-1
    estimated_duration: float = 60.0


@dataclass
class ExecutionMetrics:
    """Real-time execution metrics"""
    task_id: str
    start_time: float
    end_time: Optional[float] = None
    cpu_usage: List[float] = field(default_factory=list)
    memory_usage: List[float] = field(default_factory=list)
    io_operations: int = 0
    network_bytes: int = 0
    progress: float = 0.0
    status: str = "pending"
    error_count: int = 0


@dataclass
class ParallelExecutionPlan:
    """Optimized parallel execution plan"""
    plan_id: str
    total_tasks: int
    execution_waves: List[List[str]]  # Tasks grouped by wave
    resource_allocations: Dict[str, ResourceAllocation]
    estimated_duration: float
    parallelism_factor: float
    efficiency_score: float
    bottlenecks: List[str] = field(default_factory=list)


class InnovateParallelEngine:
    """
    Advanced Parallel Execution Engine for /innovate Command
    
    Features:
    - Dynamic resource allocation and scheduling
    - Multi-wave parallel execution optimization
    - Real-time performance monitoring
    - Adaptive execution strategies
    - Bottleneck detection and mitigation
    """
    
    def __init__(self, max_parallel_slots: int = 5):
        """Initialize parallel execution engine"""
        self.logger = self._setup_logging()
        
        # Execution configuration
        self.max_parallel_slots = max_parallel_slots
        self.execution_slots: Dict[str, ExecutionSlot] = {}
        
        # Resource management
        self.resource_pool = self._initialize_resource_pool()
        self.resource_locks = defaultdict(threading.Lock)
        
        # Execution tracking
        self.active_tasks: Dict[str, ExecutionMetrics] = {}
        self.completed_tasks: Dict[str, ExecutionMetrics] = {}
        self.execution_queue = asyncio.Queue()
        
        # Performance optimization
        self.performance_cache: Dict[str, Any] = {}
        self.optimization_history: List[ParallelExecutionPlan] = []
        
        # Executors for different workloads
        self.thread_executor = ThreadPoolExecutor(max_workers=max_parallel_slots * 2)
        self.process_executor = ProcessPoolExecutor(max_workers=max_parallel_slots)
        
        # Monitoring
        self.monitoring_active = False
        self.monitor_task = None
        
        self._initialize_execution_slots()
        
        self.logger.info(f"Parallel Engine initialized with {max_parallel_slots} slots")
    
    def _setup_logging(self) -> logging.Logger:
        """Setup parallel engine logging"""
        logger = logging.getLogger("innovate_parallel_engine")
        logger.setLevel(logging.INFO)
        
        log_file = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/logs/parallel_engine.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        
        if not logger.handlers:
            handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - [%(funcName)s] - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
    
    def _initialize_resource_pool(self) -> Dict[ResourceType, Dict[str, Any]]:
        """Initialize available resource pool"""
        return {
            ResourceType.CPU: {
                "total_cores": 8,  # Configurable
                "available_cores": 8,
                "allocation_map": {}
            },
            ResourceType.MEMORY: {
                "total_mb": 16384,  # 16GB
                "available_mb": 16384,
                "allocation_map": {}
            },
            ResourceType.IO: {
                "total_iops": 10000,
                "available_iops": 10000,
                "allocation_map": {}
            },
            ResourceType.NETWORK: {
                "total_mbps": 1000,
                "available_mbps": 1000,
                "allocation_map": {}
            },
            ResourceType.GPU: {
                "total_allocation": 1.0,
                "available_allocation": 1.0,
                "allocation_map": {}
            }
        }
    
    def _initialize_execution_slots(self):
        """Initialize parallel execution slots"""
        
        # Create specialized slots for different agent types
        slot_configurations = [
            ("slot_research_1", "research_agent", 1.0),
            ("slot_research_2", "research_agent", 1.0),
            ("slot_analysis_1", "analysis_agent", 1.5),
            ("slot_implementation_1", "implementation_agent", 2.0),
            ("slot_general_1", "general", 1.0)
        ]
        
        for slot_id, agent_type, capacity in slot_configurations[:self.max_parallel_slots]:
            self.execution_slots[slot_id] = ExecutionSlot(
                slot_id=slot_id,
                agent_type=agent_type,
                capacity=capacity
            )
    
    async def create_parallel_execution_plan(
        self,
        tasks: List[Any],  # Enhanced orchestration tasks
        dependencies: Dict[str, List[str]],
        optimization_target: str = "time"
    ) -> ParallelExecutionPlan:
        """
        Create optimized parallel execution plan
        
        Args:
            tasks: List of tasks to execute
            dependencies: Task dependency map
            optimization_target: "time", "resource", or "balanced"
            
        Returns:
            Optimized execution plan
        """
        self.logger.info(f"Creating parallel execution plan for {len(tasks)} tasks")
        
        # Analyze task characteristics
        task_analysis = await self._analyze_task_characteristics(tasks)
        
        # Build dependency graph
        dependency_graph = self._build_dependency_graph(tasks, dependencies)
        
        # Calculate execution waves
        execution_waves = self._calculate_execution_waves(
            dependency_graph, task_analysis, optimization_target
        )
        
        # Allocate resources
        resource_allocations = await self._allocate_resources_optimally(
            tasks, execution_waves, task_analysis
        )
        
        # Calculate metrics
        estimated_duration = self._estimate_total_duration(
            execution_waves, resource_allocations
        )
        
        parallelism_factor = self._calculate_parallelism_factor(
            tasks, execution_waves
        )
        
        efficiency_score = self._calculate_efficiency_score(
            execution_waves, resource_allocations, estimated_duration
        )
        
        # Identify bottlenecks
        bottlenecks = self._identify_execution_bottlenecks(
            execution_waves, resource_allocations
        )
        
        plan = ParallelExecutionPlan(
            plan_id=f"plan_{int(time.time())}",
            total_tasks=len(tasks),
            execution_waves=execution_waves,
            resource_allocations=resource_allocations,
            estimated_duration=estimated_duration,
            parallelism_factor=parallelism_factor,
            efficiency_score=efficiency_score,
            bottlenecks=bottlenecks
        )
        
        # Store plan for optimization learning
        self.optimization_history.append(plan)
        
        self.logger.info(
            f"Execution plan created: {len(execution_waves)} waves, "
            f"parallelism={parallelism_factor:.2f}, efficiency={efficiency_score:.2f}"
        )
        
        return plan
    
    async def _analyze_task_characteristics(
        self,
        tasks: List[Any]
    ) -> Dict[str, Dict[str, Any]]:
        """Analyze task characteristics for optimization"""
        
        analysis = {}
        
        for task in tasks:
            task_id = task.task_id
            
            # Analyze resource requirements
            resource_intensity = self._calculate_resource_intensity(task)
            
            # Analyze parallelization potential
            parallel_score = task.gradient_score if hasattr(task, 'gradient_score') else 0.5
            
            # Analyze estimated duration
            duration = task.estimated_duration if hasattr(task, 'estimated_duration') else 60.0
            
            # Analyze agent type affinity
            agent_affinity = self._calculate_agent_affinity(task)
            
            analysis[task_id] = {
                "resource_intensity": resource_intensity,
                "parallel_score": parallel_score,
                "estimated_duration": duration,
                "agent_affinity": agent_affinity,
                "priority": task.priority.value if hasattr(task, 'priority') else "normal",
                "complexity": len(task.requirements) if hasattr(task, 'requirements') else 1
            }
        
        return analysis
    
    def _calculate_resource_intensity(self, task: Any) -> Dict[str, float]:
        """Calculate resource intensity for task"""
        
        intensity = {
            "cpu": 0.5,
            "memory": 0.5,
            "io": 0.3,
            "network": 0.2,
            "gpu": 0.0
        }
        
        # Adjust based on task type
        if hasattr(task, 'agent_type'):
            if "analysis" in task.agent_type:
                intensity["cpu"] = 0.8
                intensity["memory"] = 0.7
            elif "implementation" in task.agent_type:
                intensity["cpu"] = 0.9
                intensity["memory"] = 0.6
                intensity["io"] = 0.5
            elif "research" in task.agent_type:
                intensity["network"] = 0.8
                intensity["memory"] = 0.5
        
        # Adjust based on requirements
        if hasattr(task, 'resource_requirements'):
            reqs = task.resource_requirements
            if reqs.get("cpu_units", 1) > 2:
                intensity["cpu"] = min(1.0, intensity["cpu"] + 0.2)
            if reqs.get("memory_mb", 512) > 1024:
                intensity["memory"] = min(1.0, intensity["memory"] + 0.2)
        
        return intensity
    
    def _calculate_agent_affinity(self, task: Any) -> Dict[str, float]:
        """Calculate agent type affinity scores"""
        
        affinity = {
            "research_agent": 0.5,
            "analysis_agent": 0.5,
            "implementation_agent": 0.5,
            "general": 0.8
        }
        
        if hasattr(task, 'agent_type'):
            # Boost affinity for matching agent type
            affinity[task.agent_type] = 1.0
            
            # Reduce affinity for incompatible types
            if task.agent_type == "research_agent":
                affinity["implementation_agent"] = 0.3
            elif task.agent_type == "implementation_agent":
                affinity["research_agent"] = 0.3
        
        return affinity
    
    def _build_dependency_graph(
        self,
        tasks: List[Any],
        dependencies: Dict[str, List[str]]
    ) -> Dict[str, Dict[str, Any]]:
        """Build task dependency graph"""
        
        graph = {}
        task_map = {task.task_id: task for task in tasks}
        
        for task in tasks:
            task_id = task.task_id
            task_deps = dependencies.get(task_id, [])
            
            # Calculate dependency depth
            depth = self._calculate_dependency_depth(task_id, dependencies)
            
            # Find dependent tasks (tasks that depend on this one)
            dependents = [
                t.task_id for t in tasks
                if task_id in dependencies.get(t.task_id, [])
            ]
            
            graph[task_id] = {
                "task": task,
                "dependencies": task_deps,
                "dependents": dependents,
                "depth": depth,
                "critical_path": False  # Updated later
            }
        
        # Mark critical path
        self._mark_critical_path(graph)
        
        return graph
    
    def _calculate_dependency_depth(
        self,
        task_id: str,
        dependencies: Dict[str, List[str]],
        visited: Optional[Set[str]] = None
    ) -> int:
        """Calculate maximum dependency depth for task"""
        
        if visited is None:
            visited = set()
        
        if task_id in visited:
            return 0  # Circular dependency
        
        visited.add(task_id)
        
        task_deps = dependencies.get(task_id, [])
        if not task_deps:
            return 0
        
        max_depth = 0
        for dep in task_deps:
            depth = self._calculate_dependency_depth(dep, dependencies, visited.copy())
            max_depth = max(max_depth, depth + 1)
        
        return max_depth
    
    def _mark_critical_path(self, graph: Dict[str, Dict[str, Any]]):
        """Mark tasks on critical path"""
        
        # Find tasks with no dependents (end tasks)
        end_tasks = [
            task_id for task_id, info in graph.items()
            if not info["dependents"]
        ]
        
        # Trace back from end tasks to find critical paths
        for end_task in end_tasks:
            self._trace_critical_path(end_task, graph)
    
    def _trace_critical_path(
        self,
        task_id: str,
        graph: Dict[str, Dict[str, Any]],
        path_duration: float = 0.0
    ):
        """Trace critical path from task"""
        
        node = graph.get(task_id)
        if not node:
            return
        
        task = node["task"]
        duration = task.estimated_duration if hasattr(task, 'estimated_duration') else 60.0
        path_duration += duration
        
        # Mark as critical if this is the longest path
        if path_duration > getattr(self, '_max_path_duration', 0):
            self._max_path_duration = path_duration
            node["critical_path"] = True
        
        # Trace dependencies
        for dep in node["dependencies"]:
            self._trace_critical_path(dep, graph, path_duration)
    
    def _calculate_execution_waves(
        self,
        dependency_graph: Dict[str, Dict[str, Any]],
        task_analysis: Dict[str, Dict[str, Any]],
        optimization_target: str
    ) -> List[List[str]]:
        """Calculate optimal execution waves"""
        
        waves = []
        remaining_tasks = set(dependency_graph.keys())
        completed_tasks = set()
        
        while remaining_tasks:
            current_wave = []
            
            # Find tasks with satisfied dependencies
            eligible_tasks = []
            for task_id in remaining_tasks:
                deps = dependency_graph[task_id]["dependencies"]
                if all(dep in completed_tasks for dep in deps):
                    eligible_tasks.append(task_id)
            
            if not eligible_tasks:
                # Handle circular dependencies
                self.logger.warning("Circular dependency detected")
                current_wave = list(remaining_tasks)
                remaining_tasks.clear()
            else:
                # Sort eligible tasks by optimization criteria
                if optimization_target == "time":
                    # Prioritize critical path and long-duration tasks
                    eligible_tasks.sort(
                        key=lambda t: (
                            dependency_graph[t]["critical_path"],
                            task_analysis[t]["estimated_duration"]
                        ),
                        reverse=True
                    )
                elif optimization_target == "resource":
                    # Prioritize by resource efficiency
                    eligible_tasks.sort(
                        key=lambda t: sum(task_analysis[t]["resource_intensity"].values()),
                        reverse=False
                    )
                else:  # balanced
                    # Balance between time and resource
                    eligible_tasks.sort(
                        key=lambda t: (
                            task_analysis[t]["parallel_score"],
                            -task_analysis[t]["estimated_duration"]
                        ),
                        reverse=True
                    )
                
                # Assign tasks to wave considering parallelism limits
                wave_capacity = self.max_parallel_slots
                wave_resources = {
                    "cpu": 0.0,
                    "memory": 0.0
                }
                
                for task_id in eligible_tasks:
                    if len(current_wave) >= wave_capacity:
                        break
                    
                    # Check resource constraints
                    task_resources = task_analysis[task_id]["resource_intensity"]
                    if (wave_resources["cpu"] + task_resources["cpu"] <= self.max_parallel_slots and
                        wave_resources["memory"] + task_resources["memory"] <= self.max_parallel_slots):
                        
                        current_wave.append(task_id)
                        wave_resources["cpu"] += task_resources["cpu"]
                        wave_resources["memory"] += task_resources["memory"]
                        remaining_tasks.remove(task_id)
                        completed_tasks.add(task_id)
            
            if current_wave:
                waves.append(current_wave)
        
        return waves
    
    async def _allocate_resources_optimally(
        self,
        tasks: List[Any],
        execution_waves: List[List[str]],
        task_analysis: Dict[str, Dict[str, Any]]
    ) -> Dict[str, ResourceAllocation]:
        """Allocate resources optimally for all tasks"""
        
        allocations = {}
        task_map = {task.task_id: task for task in tasks}
        
        for wave_idx, wave in enumerate(execution_waves):
            # Calculate available resources for this wave
            wave_resource_budget = self._calculate_wave_resource_budget(wave, task_analysis)
            
            for task_id in wave:
                task = task_map[task_id]
                analysis = task_analysis[task_id]
                
                # Calculate proportional allocation
                intensity = analysis["resource_intensity"]
                
                allocation = ResourceAllocation(
                    task_id=task_id,
                    cpu_cores=max(1, int(intensity["cpu"] * 4)),  # Up to 4 cores
                    memory_mb=max(512, int(intensity["memory"] * 4096)),  # Up to 4GB
                    io_priority=max(1, int(intensity["io"] * 10)),
                    network_bandwidth=max(10, int(intensity["network"] * 500)),
                    gpu_allocation=intensity.get("gpu", 0.0),
                    estimated_duration=analysis["estimated_duration"]
                )
                
                allocations[task_id] = allocation
        
        return allocations
    
    def _calculate_wave_resource_budget(
        self,
        wave: List[str],
        task_analysis: Dict[str, Dict[str, Any]]
    ) -> Dict[str, float]:
        """Calculate resource budget for wave"""
        
        total_intensity = {
            "cpu": 0.0,
            "memory": 0.0,
            "io": 0.0,
            "network": 0.0
        }
        
        for task_id in wave:
            intensity = task_analysis[task_id]["resource_intensity"]
            for resource, value in intensity.items():
                if resource in total_intensity:
                    total_intensity[resource] += value
        
        # Normalize to available resources
        budget = {}
        for resource, total in total_intensity.items():
            if total > 0:
                budget[resource] = min(1.0, self.max_parallel_slots / total)
            else:
                budget[resource] = 1.0
        
        return budget
    
    def _estimate_total_duration(
        self,
        execution_waves: List[List[str]],
        resource_allocations: Dict[str, ResourceAllocation]
    ) -> float:
        """Estimate total execution duration"""
        
        total_duration = 0.0
        
        for wave in execution_waves:
            # Wave duration is the max duration of tasks in the wave
            wave_duration = 0.0
            for task_id in wave:
                allocation = resource_allocations.get(task_id)
                if allocation:
                    # Adjust duration based on resource allocation
                    base_duration = allocation.estimated_duration
                    
                    # More resources = faster execution (simplified model)
                    resource_factor = (
                        (allocation.cpu_cores / 2.0) * 0.5 +
                        (allocation.memory_mb / 2048.0) * 0.3 +
                        0.2
                    )
                    resource_factor = max(0.5, min(1.0, resource_factor))
                    
                    adjusted_duration = base_duration / resource_factor
                    wave_duration = max(wave_duration, adjusted_duration)
            
            total_duration += wave_duration
        
        return total_duration
    
    def _calculate_parallelism_factor(
        self,
        tasks: List[Any],
        execution_waves: List[List[str]]
    ) -> float:
        """Calculate parallelism factor (0-1)"""
        
        if not tasks or not execution_waves:
            return 0.0
        
        # Calculate average tasks per wave
        avg_tasks_per_wave = sum(len(wave) for wave in execution_waves) / len(execution_waves)
        
        # Calculate theoretical maximum parallelism
        max_parallelism = min(len(tasks), self.max_parallel_slots)
        
        # Parallelism factor
        parallelism_factor = avg_tasks_per_wave / max_parallelism
        
        return min(1.0, parallelism_factor)
    
    def _calculate_efficiency_score(
        self,
        execution_waves: List[List[str]],
        resource_allocations: Dict[str, ResourceAllocation],
        estimated_duration: float
    ) -> float:
        """Calculate execution efficiency score"""
        
        if not execution_waves or not resource_allocations:
            return 0.0
        
        # Calculate resource utilization
        total_resource_usage = 0.0
        total_resource_capacity = 0.0
        
        for wave in execution_waves:
            wave_cpu = sum(
                resource_allocations[task_id].cpu_cores
                for task_id in wave if task_id in resource_allocations
            )
            wave_memory = sum(
                resource_allocations[task_id].memory_mb
                for task_id in wave if task_id in resource_allocations
            )
            
            # Normalize
            wave_utilization = (
                (wave_cpu / (self.max_parallel_slots * 4)) * 0.5 +
                (wave_memory / (self.max_parallel_slots * 4096)) * 0.5
            )
            
            total_resource_usage += wave_utilization
            total_resource_capacity += 1.0
        
        resource_efficiency = total_resource_usage / max(1.0, total_resource_capacity)
        
        # Calculate time efficiency
        sequential_duration = sum(
            alloc.estimated_duration for alloc in resource_allocations.values()
        )
        time_efficiency = estimated_duration / max(1.0, sequential_duration)
        
        # Combined efficiency
        efficiency_score = (resource_efficiency * 0.4 + (1 - time_efficiency) * 0.6)
        
        return min(1.0, efficiency_score)
    
    def _identify_execution_bottlenecks(
        self,
        execution_waves: List[List[str]],
        resource_allocations: Dict[str, ResourceAllocation]
    ) -> List[str]:
        """Identify execution bottlenecks"""
        
        bottlenecks = []
        
        # Check for resource bottlenecks
        for wave_idx, wave in enumerate(execution_waves):
            total_cpu = sum(
                resource_allocations[task_id].cpu_cores
                for task_id in wave if task_id in resource_allocations
            )
            total_memory = sum(
                resource_allocations[task_id].memory_mb
                for task_id in wave if task_id in resource_allocations
            )
            
            if total_cpu > self.resource_pool[ResourceType.CPU]["total_cores"]:
                bottlenecks.append(f"Wave {wave_idx}: CPU oversubscription ({total_cpu} cores)")
            
            if total_memory > self.resource_pool[ResourceType.MEMORY]["total_mb"]:
                bottlenecks.append(f"Wave {wave_idx}: Memory oversubscription ({total_memory}MB)")
        
        # Check for long-running tasks
        for task_id, allocation in resource_allocations.items():
            if allocation.estimated_duration > 300:  # >5 minutes
                bottlenecks.append(f"Task {task_id}: Long duration ({allocation.estimated_duration}s)")
        
        # Check for serialization points
        single_task_waves = [
            f"Wave {idx}: Single task serialization"
            for idx, wave in enumerate(execution_waves)
            if len(wave) == 1 and idx > 0 and idx < len(execution_waves) - 1
        ]
        bottlenecks.extend(single_task_waves)
        
        return bottlenecks[:5]  # Top 5 bottlenecks
    
    async def execute_parallel_plan(
        self,
        plan: ParallelExecutionPlan,
        task_executors: Dict[str, Callable],
        progress_callback: Optional[Callable] = None
    ) -> Dict[str, Any]:
        """
        Execute parallel plan with monitoring
        
        Args:
            plan: Execution plan to execute
            task_executors: Map of task_id to executor functions
            progress_callback: Optional progress callback
            
        Returns:
            Execution results
        """
        self.logger.info(f"Starting parallel execution of plan {plan.plan_id}")
        
        # Start monitoring
        self.monitoring_active = True
        self.monitor_task = asyncio.create_task(self._monitor_execution())
        
        results = {
            "plan_id": plan.plan_id,
            "start_time": time.time(),
            "wave_results": [],
            "task_results": {},
            "errors": [],
            "metrics": {}
        }
        
        try:
            # Execute waves
            for wave_idx, wave in enumerate(plan.execution_waves):
                self.logger.info(f"Executing wave {wave_idx + 1}/{len(plan.execution_waves)}")
                
                wave_start = time.time()
                wave_results = await self._execute_wave(
                    wave, plan.resource_allocations, task_executors
                )
                wave_duration = time.time() - wave_start
                
                results["wave_results"].append({
                    "wave_index": wave_idx,
                    "tasks": wave,
                    "duration": wave_duration,
                    "success_count": sum(1 for r in wave_results.values() if r.get("success", False))
                })
                
                # Update task results
                results["task_results"].update(wave_results)
                
                # Progress callback
                if progress_callback:
                    progress = (wave_idx + 1) / len(plan.execution_waves)
                    await progress_callback(progress, wave_results)
                
                # Check for critical failures
                critical_failures = [
                    task_id for task_id, result in wave_results.items()
                    if not result.get("success", False) and result.get("critical", False)
                ]
                
                if critical_failures:
                    self.logger.error(f"Critical failures in wave {wave_idx}: {critical_failures}")
                    results["errors"].append({
                        "wave": wave_idx,
                        "critical_failures": critical_failures
                    })
                    break
        
        finally:
            # Stop monitoring
            self.monitoring_active = False
            if self.monitor_task:
                await self.monitor_task
            
            results["end_time"] = time.time()
            results["total_duration"] = results["end_time"] - results["start_time"]
            
            # Calculate execution metrics
            results["metrics"] = self._calculate_execution_metrics(results, plan)
        
        self.logger.info(
            f"Parallel execution completed: duration={results['total_duration']:.1f}s, "
            f"success_rate={results['metrics'].get('success_rate', 0):.1%}"
        )
        
        return results
    
    async def _execute_wave(
        self,
        wave: List[str],
        resource_allocations: Dict[str, ResourceAllocation],
        task_executors: Dict[str, Callable]
    ) -> Dict[str, Any]:
        """Execute single wave of tasks"""
        
        wave_tasks = []
        
        for task_id in wave:
            if task_id not in task_executors:
                self.logger.warning(f"No executor found for task {task_id}")
                continue
            
            # Allocate resources
            allocation = resource_allocations.get(task_id)
            if allocation:
                await self._allocate_task_resources(task_id, allocation)
            
            # Create execution metrics
            metrics = ExecutionMetrics(
                task_id=task_id,
                start_time=time.time()
            )
            self.active_tasks[task_id] = metrics
            
            # Schedule task
            task_coro = self._execute_task_with_monitoring(
                task_id, task_executors[task_id], allocation, metrics
            )
            wave_tasks.append(task_coro)
        
        # Execute wave tasks concurrently
        wave_results = await asyncio.gather(*wave_tasks, return_exceptions=True)
        
        # Process results
        results = {}
        for idx, task_id in enumerate(wave):
            if idx < len(wave_results):
                result = wave_results[idx]
                if isinstance(result, Exception):
                    results[task_id] = {
                        "success": False,
                        "error": str(result),
                        "critical": True
                    }
                else:
                    results[task_id] = result
                    
                # Move to completed
                if task_id in self.active_tasks:
                    self.completed_tasks[task_id] = self.active_tasks.pop(task_id)
        
        return results
    
    async def _execute_task_with_monitoring(
        self,
        task_id: str,
        executor: Callable,
        allocation: Optional[ResourceAllocation],
        metrics: ExecutionMetrics
    ) -> Dict[str, Any]:
        """Execute task with resource monitoring"""
        
        try:
            # Update metrics
            metrics.status = "running"
            
            # Execute task (simplified - real implementation would use actual executor)
            result = await executor(task_id, allocation)
            
            # Update metrics
            metrics.end_time = time.time()
            metrics.status = "completed"
            
            return {
                "success": True,
                "result": result,
                "duration": metrics.end_time - metrics.start_time,
                "resource_usage": {
                    "cpu_avg": np.mean(metrics.cpu_usage) if metrics.cpu_usage else 0,
                    "memory_avg": np.mean(metrics.memory_usage) if metrics.memory_usage else 0
                }
            }
            
        except Exception as e:
            metrics.end_time = time.time()
            metrics.status = "failed"
            metrics.error_count += 1
            
            self.logger.error(f"Task {task_id} failed: {str(e)}")
            
            return {
                "success": False,
                "error": str(e),
                "duration": metrics.end_time - metrics.start_time,
                "critical": allocation and allocation.cpu_cores > 2  # High-resource tasks are critical
            }
        
        finally:
            # Release resources
            if allocation:
                await self._release_task_resources(task_id, allocation)
    
    async def _allocate_task_resources(
        self,
        task_id: str,
        allocation: ResourceAllocation
    ):
        """Allocate resources for task"""
        
        with self.resource_locks[ResourceType.CPU]:
            cpu_pool = self.resource_pool[ResourceType.CPU]
            if cpu_pool["available_cores"] >= allocation.cpu_cores:
                cpu_pool["available_cores"] -= allocation.cpu_cores
                cpu_pool["allocation_map"][task_id] = allocation.cpu_cores
            else:
                self.logger.warning(f"Insufficient CPU for task {task_id}")
        
        with self.resource_locks[ResourceType.MEMORY]:
            memory_pool = self.resource_pool[ResourceType.MEMORY]
            if memory_pool["available_mb"] >= allocation.memory_mb:
                memory_pool["available_mb"] -= allocation.memory_mb
                memory_pool["allocation_map"][task_id] = allocation.memory_mb
            else:
                self.logger.warning(f"Insufficient memory for task {task_id}")
    
    async def _release_task_resources(
        self,
        task_id: str,
        allocation: ResourceAllocation
    ):
        """Release resources after task completion"""
        
        with self.resource_locks[ResourceType.CPU]:
            cpu_pool = self.resource_pool[ResourceType.CPU]
            if task_id in cpu_pool["allocation_map"]:
                cpu_pool["available_cores"] += cpu_pool["allocation_map"][task_id]
                del cpu_pool["allocation_map"][task_id]
        
        with self.resource_locks[ResourceType.MEMORY]:
            memory_pool = self.resource_pool[ResourceType.MEMORY]
            if task_id in memory_pool["allocation_map"]:
                memory_pool["available_mb"] += memory_pool["allocation_map"][task_id]
                del memory_pool["allocation_map"][task_id]
    
    async def _monitor_execution(self):
        """Monitor execution metrics"""
        
        while self.monitoring_active:
            # Update metrics for active tasks
            for task_id, metrics in self.active_tasks.items():
                # Simulate resource monitoring (real implementation would use system APIs)
                metrics.cpu_usage.append(np.random.uniform(0.2, 0.8))
                metrics.memory_usage.append(np.random.uniform(0.3, 0.7))
                metrics.progress = min(
                    1.0,
                    (time.time() - metrics.start_time) / 60.0  # Assume 60s average
                )
            
            # Log resource utilization
            cpu_utilization = 1.0 - (
                self.resource_pool[ResourceType.CPU]["available_cores"] /
                self.resource_pool[ResourceType.CPU]["total_cores"]
            )
            memory_utilization = 1.0 - (
                self.resource_pool[ResourceType.MEMORY]["available_mb"] /
                self.resource_pool[ResourceType.MEMORY]["total_mb"]
            )
            
            if len(self.active_tasks) > 0:
                self.logger.debug(
                    f"Resource utilization: CPU={cpu_utilization:.1%}, "
                    f"Memory={memory_utilization:.1%}, Active tasks={len(self.active_tasks)}"
                )
            
            await asyncio.sleep(5)  # Monitor every 5 seconds
    
    def _calculate_execution_metrics(
        self,
        results: Dict[str, Any],
        plan: ParallelExecutionPlan
    ) -> Dict[str, Any]:
        """Calculate execution performance metrics"""
        
        metrics = {}
        
        # Success rate
        total_tasks = sum(len(wave["tasks"]) for wave in results["wave_results"])
        successful_tasks = sum(
            1 for result in results["task_results"].values()
            if result.get("success", False)
        )
        metrics["success_rate"] = successful_tasks / max(1, total_tasks)
        
        # Efficiency comparison
        actual_duration = results["total_duration"]
        metrics["efficiency_vs_plan"] = plan.estimated_duration / max(1.0, actual_duration)
        
        # Parallelism achievement
        avg_wave_size = np.mean([len(wave["tasks"]) for wave in results["wave_results"]])
        metrics["parallelism_achieved"] = avg_wave_size / self.max_parallel_slots
        
        # Resource utilization
        resource_samples = []
        for task_metrics in self.completed_tasks.values():
            if task_metrics.cpu_usage:
                resource_samples.extend(task_metrics.cpu_usage)
        
        metrics["avg_cpu_utilization"] = np.mean(resource_samples) if resource_samples else 0.0
        
        # Wave efficiency
        wave_efficiencies = []
        for wave_result in results["wave_results"]:
            wave_success_rate = wave_result["success_count"] / max(1, len(wave_result["tasks"]))
            wave_efficiencies.append(wave_success_rate)
        
        metrics["wave_efficiency_variance"] = np.var(wave_efficiencies) if wave_efficiencies else 0.0
        
        return metrics
    
    async def optimize_execution_strategy(
        self,
        performance_history: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Optimize execution strategy based on history"""
        
        if len(performance_history) < 3:
            return {
                "recommendations": ["Insufficient history for optimization"],
                "parameter_adjustments": {}
            }
        
        optimization = {
            "recommendations": [],
            "parameter_adjustments": {}
        }
        
        # Analyze recent performance
        recent_metrics = [h.get("metrics", {}) for h in performance_history[-10:]]
        
        # Success rate analysis
        avg_success_rate = np.mean([m.get("success_rate", 0) for m in recent_metrics])
        if avg_success_rate < 0.9:
            optimization["recommendations"].append(
                "Implement retry mechanisms for failed tasks"
            )
            optimization["parameter_adjustments"]["retry_enabled"] = True
        
        # Parallelism analysis
        avg_parallelism = np.mean([m.get("parallelism_achieved", 0) for m in recent_metrics])
        if avg_parallelism < 0.7:
            optimization["recommendations"].append(
                "Increase parallel slot allocation"
            )
            optimization["parameter_adjustments"]["suggested_slots"] = min(
                10, self.max_parallel_slots + 2
            )
        
        # Resource utilization
        avg_cpu_util = np.mean([m.get("avg_cpu_utilization", 0) for m in recent_metrics])
        if avg_cpu_util < 0.5:
            optimization["recommendations"].append(
                "Tasks are under-utilizing resources, consider task batching"
            )
            optimization["parameter_adjustments"]["enable_batching"] = True
        elif avg_cpu_util > 0.9:
            optimization["recommendations"].append(
                "High resource contention detected, implement throttling"
            )
            optimization["parameter_adjustments"]["throttle_factor"] = 0.8
        
        # Efficiency variance
        efficiency_variances = [m.get("wave_efficiency_variance", 0) for m in recent_metrics]
        if np.mean(efficiency_variances) > 0.1:
            optimization["recommendations"].append(
                "High variance in wave efficiency, improve load balancing"
            )
            optimization["parameter_adjustments"]["load_balancing_mode"] = "adaptive"
        
        return optimization
    
    def get_execution_insights(self) -> Dict[str, Any]:
        """Get insights from execution history"""
        
        insights = {
            "execution_summary": {
                "total_plans": len(self.optimization_history),
                "total_tasks_executed": len(self.completed_tasks),
                "active_tasks": len(self.active_tasks)
            },
            "performance_trends": {},
            "resource_utilization": {},
            "optimization_opportunities": []
        }
        
        if self.optimization_history:
            # Performance trends
            recent_plans = self.optimization_history[-10:]
            insights["performance_trends"] = {
                "avg_parallelism": np.mean([p.parallelism_factor for p in recent_plans]),
                "avg_efficiency": np.mean([p.efficiency_score for p in recent_plans]),
                "common_bottlenecks": self._analyze_common_bottlenecks(recent_plans)
            }
        
        # Current resource utilization
        insights["resource_utilization"] = {
            "cpu": {
                "total": self.resource_pool[ResourceType.CPU]["total_cores"],
                "available": self.resource_pool[ResourceType.CPU]["available_cores"],
                "utilization": 1.0 - (
                    self.resource_pool[ResourceType.CPU]["available_cores"] /
                    self.resource_pool[ResourceType.CPU]["total_cores"]
                )
            },
            "memory": {
                "total_mb": self.resource_pool[ResourceType.MEMORY]["total_mb"],
                "available_mb": self.resource_pool[ResourceType.MEMORY]["available_mb"],
                "utilization": 1.0 - (
                    self.resource_pool[ResourceType.MEMORY]["available_mb"] /
                    self.resource_pool[ResourceType.MEMORY]["total_mb"]
                )
            }
        }
        
        # Optimization opportunities
        if insights["performance_trends"].get("avg_parallelism", 0) < 0.7:
            insights["optimization_opportunities"].append({
                "area": "Parallelism",
                "current": f"{insights['performance_trends']['avg_parallelism']:.1%}",
                "target": "70%+",
                "recommendation": "Review task dependencies and increase parallel slots"
            })
        
        if insights["performance_trends"].get("avg_efficiency", 0) < 0.8:
            insights["optimization_opportunities"].append({
                "area": "Efficiency",
                "current": f"{insights['performance_trends']['avg_efficiency']:.1%}",
                "target": "80%+",
                "recommendation": "Optimize resource allocation and wave scheduling"
            })
        
        return insights
    
    def _analyze_common_bottlenecks(
        self,
        plans: List[ParallelExecutionPlan]
    ) -> List[str]:
        """Analyze common bottlenecks across plans"""
        
        bottleneck_counts = {}
        
        for plan in plans:
            for bottleneck in plan.bottlenecks:
                # Extract bottleneck type
                if "CPU" in bottleneck:
                    key = "CPU oversubscription"
                elif "Memory" in bottleneck:
                    key = "Memory oversubscription"
                elif "Long duration" in bottleneck:
                    key = "Long-running tasks"
                elif "serialization" in bottleneck:
                    key = "Task serialization"
                else:
                    key = "Other"
                
                bottleneck_counts[key] = bottleneck_counts.get(key, 0) + 1
        
        # Sort by frequency
        common_bottlenecks = sorted(
            bottleneck_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        return [f"{name} ({count} occurrences)" for name, count in common_bottlenecks[:3]]
    
    async def shutdown(self):
        """Gracefully shutdown parallel engine"""
        
        self.logger.info("Shutting down parallel engine")
        
        # Stop monitoring
        self.monitoring_active = False
        if self.monitor_task:
            await self.monitor_task
        
        # Wait for active tasks
        if self.active_tasks:
            self.logger.info(f"Waiting for {len(self.active_tasks)} active tasks")
            await asyncio.sleep(2)
        
        # Shutdown executors
        self.thread_executor.shutdown(wait=True)
        self.process_executor.shutdown(wait=True)
        
        self.logger.info("Parallel engine shutdown complete")


# Module interface functions
async def create_parallel_plan(
    tasks: List[Any],
    dependencies: Dict[str, List[str]],
    optimization_target: str = "balanced"
) -> ParallelExecutionPlan:
    """
    Create optimized parallel execution plan
    
    Args:
        tasks: List of tasks to execute
        dependencies: Task dependency map
        optimization_target: "time", "resource", or "balanced"
        
    Returns:
        Parallel execution plan
    """
    engine = InnovateParallelEngine()
    return await engine.create_parallel_execution_plan(
        tasks, dependencies, optimization_target
    )


async def execute_parallel_workflow(
    plan: ParallelExecutionPlan,
    task_executors: Dict[str, Callable],
    progress_callback: Optional[Callable] = None
) -> Dict[str, Any]:
    """
    Execute parallel workflow
    
    Args:
        plan: Execution plan
        task_executors: Task executor functions
        progress_callback: Progress callback
        
    Returns:
        Execution results
    """
    engine = InnovateParallelEngine()
    try:
        return await engine.execute_parallel_plan(
            plan, task_executors, progress_callback
        )
    finally:
        await engine.shutdown()


# Example usage and testing
if __name__ == "__main__":
    async def test_parallel_engine():
        """Test parallel execution engine"""
        
        print("Testing Parallel Execution Engine...")
        print("=" * 60)
        
        # Create sample tasks
        from innovate_phase2_coordinator import EnhancedOrchestrationTask
        
        tasks = [
            EnhancedOrchestrationTask(
                task_id=f"task_{i:03d}",
                description=f"Test task {i}",
                agent_type="research_agent" if i % 3 == 0 else "analysis_agent",
                requirements={"test": True},
                priority=TaskPriority.NORMAL,
                dependencies=[f"task_{i-1:03d}"] if i > 0 and i % 3 != 0 else [],
                estimated_duration=float(30 + i * 10),
                gradient_score=0.8,
                parallel_eligible=True
            )
            for i in range(6)
        ]
        
        # Create dependencies
        dependencies = {
            task.task_id: task.dependencies
            for task in tasks
        }
        
        # Test plan creation
        print("1. Creating execution plan...")
        plan = await create_parallel_plan(tasks, dependencies, "balanced")
        
        print(f"   Total waves: {len(plan.execution_waves)}")
        print(f"   Parallelism factor: {plan.parallelism_factor:.2f}")
        print(f"   Efficiency score: {plan.efficiency_score:.2f}")
        print(f"   Estimated duration: {plan.estimated_duration:.1f}s")
        
        for idx, wave in enumerate(plan.execution_waves):
            print(f"   Wave {idx + 1}: {wave}")
        
        if plan.bottlenecks:
            print("   Bottlenecks:")
            for bottleneck in plan.bottlenecks:
                print(f"     - {bottleneck}")
        
        # Test execution (mock)
        print("\n2. Testing execution (mock)...")
        
        async def mock_executor(task_id: str, allocation: Any) -> Dict[str, Any]:
            """Mock task executor"""
            await asyncio.sleep(0.5)  # Simulate work
            return {"task_id": task_id, "output": f"Result for {task_id}"}
        
        task_executors = {
            task.task_id: mock_executor
            for task in tasks
        }
        
        async def progress_handler(progress: float, results: Dict[str, Any]):
            print(f"   Progress: {progress:.1%}")
        
        results = await execute_parallel_workflow(
            plan, task_executors, progress_handler
        )
        
        print(f"\n   Execution completed:")
        print(f"   Duration: {results['total_duration']:.1f}s")
        print(f"   Success rate: {results['metrics']['success_rate']:.1%}")
        print(f"   Efficiency vs plan: {results['metrics']['efficiency_vs_plan']:.2f}")
        
        # Test insights
        print("\n3. Execution insights:")
        engine = InnovateParallelEngine()
        insights = engine.get_execution_insights()
        
        print(f"   Resource utilization:")
        print(f"     CPU: {insights['resource_utilization']['cpu']['utilization']:.1%}")
        print(f"     Memory: {insights['resource_utilization']['memory']['utilization']:.1%}")
        
        print("\nParallel engine testing complete!")
    
    # Run test
    asyncio.run(test_parallel_engine())