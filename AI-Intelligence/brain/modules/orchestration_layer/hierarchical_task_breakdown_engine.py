"""
Hierarchical Task Breakdown Engine - B-MAD Enhanced Forge Blueprint Refinement
==============================================================================

This module amplifies Hephaestus's systematic excellence through enhanced B-MAD task
decomposition capabilities with multi-level hierarchies, acceptance criteria linking,
and comprehensive implementation audit trails.

Forge Enhancement Philosophy: Transform flat task lists into disciplined hierarchical
blueprints with complete traceability and quality validation at every level.
"""

import logging
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple, Any
from uuid import uuid4

import yaml
from pydantic import BaseModel, Field, validator

# Configure logging
logger = logging.getLogger(__name__)


class TaskStatus(Enum):
    """Enhanced task status with forge validation states"""
    PENDING = "pending"
    ANALYZING = "analyzing"  # New: Requirements analysis phase
    VALIDATED = "validated"  # New: Forge standards validated
    IN_PROGRESS = "in_progress"
    BLOCKED = "blocked"
    TESTING = "testing"  # New: Quality validation phase
    COMPLETED = "completed"
    FAILED = "failed"


class TaskPriority(Enum):
    """Task priority levels for execution sequencing"""
    CRITICAL = 5  # Blocker for other tasks
    HIGH = 4
    MEDIUM = 3
    LOW = 2
    NICE_TO_HAVE = 1


class ComplianceLevel(Enum):
    """Forge compliance scoring levels"""
    EXEMPLARY = "exemplary"  # 95%+ compliance
    EXCELLENT = "excellent"  # 90-94% compliance
    GOOD = "good"  # 85-89% compliance
    ACCEPTABLE = "acceptable"  # 80-84% compliance
    NEEDS_IMPROVEMENT = "needs_improvement"  # <80% compliance


@dataclass
class AcceptanceCriterion:
    """Individual acceptance criterion with validation state"""
    id: str
    description: str
    validation_method: str  # How to validate (test, manual review, automated check)
    validated: bool = False
    validation_notes: Optional[str] = None
    validated_at: Optional[datetime] = None
    validated_by: Optional[str] = None
    
    def validate(self, notes: str, agent: str = "Hephaestus-Enhanced") -> None:
        """Mark criterion as validated with audit trail"""
        self.validated = True
        self.validation_notes = notes
        self.validated_at = datetime.utcnow()
        self.validated_by = agent
        logger.info(f"Validated criterion {self.id}: {notes}")


@dataclass
class TaskDependency:
    """Task dependency with validation and handoff protocol"""
    dependent_task_id: str
    dependency_type: str  # "blocks", "requires_output", "parallel_safe"
    handoff_protocol: Optional[str] = None
    validation_criteria: List[str] = field(default_factory=list)
    
    def is_satisfied(self, completed_tasks: Set[str]) -> bool:
        """Check if dependency is satisfied"""
        return self.dependent_task_id in completed_tasks


@dataclass
class QualityMetrics:
    """Quality metrics for individual task execution"""
    forge_compliance_score: float = 0.0
    test_coverage: float = 0.0
    code_complexity: float = 0.0
    documentation_completeness: float = 0.0
    mast_security_score: float = 0.0
    performance_benchmark: Dict[str, float] = field(default_factory=dict)
    
    def calculate_overall_quality(self) -> float:
        """Calculate weighted overall quality score"""
        weights = {
            "forge_compliance": 0.35,
            "test_coverage": 0.20,
            "documentation": 0.15,
            "security": 0.20,
            "performance": 0.10
        }
        
        scores = {
            "forge_compliance": self.forge_compliance_score,
            "test_coverage": self.test_coverage,
            "documentation": self.documentation_completeness,
            "security": self.mast_security_score,
            "performance": min(self.performance_benchmark.values()) if self.performance_benchmark else 1.0
        }
        
        return sum(weights[k] * scores[k] for k in weights)


@dataclass
class ImplementationAuditEntry:
    """Single audit trail entry for task implementation"""
    timestamp: datetime
    event_type: str  # "decision", "change", "error", "validation", "handoff"
    description: str
    agent: str
    impact: str  # "high", "medium", "low"
    artifacts: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class HierarchicalTask:
    """Enhanced task with full B-MAD hierarchical support"""
    id: str
    title: str
    description: str
    level: int  # Hierarchy level (0 = root, 1 = main task, 2+ = subtasks)
    parent_id: Optional[str] = None
    
    # Enhanced task metadata
    status: TaskStatus = TaskStatus.PENDING
    priority: TaskPriority = TaskPriority.MEDIUM
    assigned_agent: Optional[str] = None
    estimated_hours: float = 0.0
    actual_hours: float = 0.0
    
    # B-MAD specific fields
    acceptance_criteria: List[AcceptanceCriterion] = field(default_factory=list)
    dependencies: List[TaskDependency] = field(default_factory=list)
    subtasks: List['HierarchicalTask'] = field(default_factory=list)
    
    # Quality and audit
    quality_metrics: QualityMetrics = field(default_factory=QualityMetrics)
    audit_trail: List[ImplementationAuditEntry] = field(default_factory=list)
    
    # Forge standards
    forge_standards: List[str] = field(default_factory=list)
    aai_modules: List[str] = field(default_factory=list)
    
    # Timestamps
    created_at: datetime = field(default_factory=datetime.utcnow)
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    def add_audit_entry(self, event_type: str, description: str, 
                       agent: str = "Hephaestus-Enhanced",
                       impact: str = "medium", **kwargs) -> None:
        """Add entry to implementation audit trail"""
        entry = ImplementationAuditEntry(
            timestamp=datetime.utcnow(),
            event_type=event_type,
            description=description,
            agent=agent,
            impact=impact,
            artifacts=kwargs.get("artifacts", []),
            metadata=kwargs.get("metadata", {})
        )
        self.audit_trail.append(entry)
        logger.info(f"Audit entry added to task {self.id}: {event_type} - {description}")
    
    def validate_acceptance_criteria(self) -> float:
        """Calculate percentage of validated acceptance criteria"""
        if not self.acceptance_criteria:
            return 1.0  # No criteria = automatically valid
        validated = sum(1 for c in self.acceptance_criteria if c.validated)
        return validated / len(self.acceptance_criteria)
    
    def can_start(self, completed_tasks: Set[str]) -> Tuple[bool, List[str]]:
        """Check if task can start based on dependencies"""
        blocking_deps = []
        for dep in self.dependencies:
            if dep.dependency_type == "blocks" and not dep.is_satisfied(completed_tasks):
                blocking_deps.append(dep.dependent_task_id)
        return len(blocking_deps) == 0, blocking_deps
    
    def to_ctr_format(self) -> Dict[str, Any]:
        """Convert to CTR-compatible format"""
        return {
            "id": self.id,
            "title": f"**{self.title}**",
            "description": self.description,
            "status": self.status.value,
            "priority": self.priority.value,
            "assigned": self.assigned_agent,
            "created": self.created_at.strftime("%Y-%m-%d"),
            "tags": self.forge_standards + self.aai_modules,
            "acceptance_criteria": [
                f"{'✓' if ac.validated else '○'} {ac.description}"
                for ac in self.acceptance_criteria
            ],
            "quality_score": self.quality_metrics.calculate_overall_quality(),
            "subtask_count": len(self.subtasks),
            "completion_percentage": self.validate_acceptance_criteria() * 100
        }


class HierarchicalTaskBreakdownEngine:
    """B-MAD Enhanced Task Breakdown Engine with Forge Blueprint Refinement"""
    
    def __init__(self, ctr_path: str = "/Tasks/Task_Repository.md"):
        self.ctr_path = Path(ctr_path)
        self.task_registry: Dict[str, HierarchicalTask] = {}
        self.story_tasks: Dict[str, List[str]] = {}  # story_id -> task_ids mapping
        
    def decompose_story(self, story: Dict[str, Any]) -> List[HierarchicalTask]:
        """
        Decompose B-MAD story into hierarchical task structure with full traceability
        
        Args:
            story: B-MAD story dictionary with requirements and technical architecture
            
        Returns:
            List of hierarchical tasks with acceptance criteria linked
        """
        logger.info(f"Decomposing story: {story.get('story_id', 'Unknown')}")
        
        # Create root story task
        root_task = self._create_root_task(story)
        all_tasks = [root_task]
        
        # Phase-based decomposition
        phases = self._identify_phases(story)
        
        for phase_idx, phase in enumerate(phases):
            phase_task = self._create_phase_task(phase, phase_idx, root_task.id)
            root_task.subtasks.append(phase_task)
            all_tasks.append(phase_task)
            
            # Decompose phase into specific tasks
            phase_tasks = self._decompose_phase(phase, phase_task, story)
            all_tasks.extend(phase_tasks)
        
        # Link acceptance criteria across hierarchy
        self._link_acceptance_criteria(all_tasks, story)
        
        # Establish task dependencies
        self._establish_dependencies(all_tasks, story)
        
        # Apply forge standards validation
        self._apply_forge_standards(all_tasks, story)
        
        # Register tasks for tracking
        for task in all_tasks:
            self.task_registry[task.id] = task
            
        # Map to story
        self.story_tasks[story.get('story_id', 'Unknown')] = [t.id for t in all_tasks]
        
        # Add audit entry for decomposition
        root_task.add_audit_entry(
            "decomposition",
            f"Story decomposed into {len(all_tasks)} hierarchical tasks",
            impact="high",
            metadata={"task_count": len(all_tasks), "phase_count": len(phases)}
        )
        
        return all_tasks
    
    def _create_root_task(self, story: Dict[str, Any]) -> HierarchicalTask:
        """Create root task representing entire story"""
        return HierarchicalTask(
            id=f"TASK-{story.get('story_id', uuid4().hex[:8])}-ROOT",
            title=story.get('title', 'Untitled Story'),
            description=self._extract_story_overview(story),
            level=0,
            priority=TaskPriority.HIGH,
            forge_standards=["story_lifecycle_management", "ctr_integration"],
            aai_modules=self._extract_aai_modules(story)
        )
    
    def _identify_phases(self, story: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Identify implementation phases from story structure"""
        phases = []
        
        # Extract from task breakdown if present
        if 'task_breakdown' in story:
            for phase_name, tasks in story['task_breakdown'].items():
                phases.append({
                    'name': phase_name,
                    'tasks': tasks,
                    'type': 'explicit'
                })
        
        # Otherwise, infer standard phases
        if not phases:
            phases = [
                {'name': 'Foundation', 'type': 'inferred'},
                {'name': 'Core Implementation', 'type': 'inferred'},
                {'name': 'Integration & Validation', 'type': 'inferred'}
            ]
            
        return phases
    
    def _create_phase_task(self, phase: Dict[str, Any], idx: int, 
                          parent_id: str) -> HierarchicalTask:
        """Create task for implementation phase"""
        phase_id = f"{parent_id}-PHASE-{idx+1}"
        
        task = HierarchicalTask(
            id=phase_id,
            title=f"Phase {idx+1}: {phase['name']}",
            description=f"Implementation phase for {phase['name']}",
            level=1,
            parent_id=parent_id,
            priority=TaskPriority(4 - idx) if idx < 3 else TaskPriority.MEDIUM
        )
        
        # Add phase-specific audit entry
        task.add_audit_entry(
            "phase_creation",
            f"Phase '{phase['name']}' created as {'explicit' if phase.get('type') == 'explicit' else 'inferred'} phase",
            impact="medium"
        )
        
        return task
    
    def _decompose_phase(self, phase: Dict[str, Any], phase_task: HierarchicalTask,
                        story: Dict[str, Any]) -> List[HierarchicalTask]:
        """Decompose phase into specific implementation tasks"""
        tasks = []
        
        # If phase has explicit tasks, use them
        if 'tasks' in phase and phase['tasks']:
            for task_idx, task_def in enumerate(phase['tasks']):
                task = self._create_task_from_definition(
                    task_def, task_idx, phase_task.id, level=2
                )
                phase_task.subtasks.append(task)
                tasks.append(task)
                
                # Further decompose if needed
                if self._needs_decomposition(task_def):
                    subtasks = self._create_subtasks(task_def, task)
                    tasks.extend(subtasks)
        else:
            # Generate tasks based on phase type
            generated_tasks = self._generate_phase_tasks(phase, phase_task, story)
            tasks.extend(generated_tasks)
            
        return tasks
    
    def _create_task_from_definition(self, task_def: Dict[str, Any], idx: int,
                                   parent_id: str, level: int) -> HierarchicalTask:
        """Create task from B-MAD task definition"""
        task_id = task_def.get('id', f"{parent_id}-{idx+1}")
        
        task = HierarchicalTask(
            id=task_id,
            title=task_def.get('description', f"Task {idx+1}"),
            description=task_def.get('details', task_def.get('description', '')),
            level=level,
            parent_id=parent_id,
            estimated_hours=task_def.get('estimated_hours', 0.0),
            priority=self._determine_priority(task_def),
            forge_standards=task_def.get('forge_standards', []),
            assigned_agent=task_def.get('assigned_agent')
        )
        
        # Add acceptance criteria
        if 'acceptance_criteria' in task_def:
            for ac in task_def['acceptance_criteria']:
                criterion = AcceptanceCriterion(
                    id=f"{task_id}-AC-{len(task.acceptance_criteria)+1}",
                    description=ac,
                    validation_method=self._determine_validation_method(ac)
                )
                task.acceptance_criteria.append(criterion)
        
        # Add audit entry for task creation
        task.add_audit_entry(
            "task_creation",
            f"Task created from B-MAD definition with {len(task.acceptance_criteria)} acceptance criteria",
            metadata={"source": "explicit_definition", "level": level}
        )
        
        return task
    
    def _needs_decomposition(self, task_def: Dict[str, Any]) -> bool:
        """Determine if task needs further decomposition"""
        indicators = [
            task_def.get('estimated_hours', 0) > 8,
            'subtasks' in task_def,
            'complex' in task_def.get('tags', []),
            len(task_def.get('acceptance_criteria', [])) > 5
        ]
        return any(indicators)
    
    def _create_subtasks(self, task_def: Dict[str, Any], 
                        parent_task: HierarchicalTask) -> List[HierarchicalTask]:
        """Create subtasks for complex task"""
        subtasks = []
        
        if 'subtasks' in task_def:
            # Use explicit subtasks
            for idx, subtask_def in enumerate(task_def['subtasks']):
                subtask = self._create_task_from_definition(
                    subtask_def, idx, parent_task.id, parent_task.level + 1
                )
                parent_task.subtasks.append(subtask)
                subtasks.append(subtask)
        else:
            # Generate logical subtasks based on complexity
            generated = self._generate_subtasks(task_def, parent_task)
            subtasks.extend(generated)
            
        return subtasks
    
    def _generate_subtasks(self, task_def: Dict[str, Any],
                          parent_task: HierarchicalTask) -> List[HierarchicalTask]:
        """Generate subtasks based on task complexity and forge standards"""
        subtasks = []
        
        # Standard subtask patterns based on forge standards
        if any('test' in std for std in parent_task.forge_standards):
            test_task = HierarchicalTask(
                id=f"{parent_task.id}-TEST",
                title=f"Test {parent_task.title}",
                description="Create comprehensive test suite with edge cases",
                level=parent_task.level + 1,
                parent_id=parent_task.id,
                forge_standards=["test_coverage", "edge_case_validation"],
                estimated_hours=parent_task.estimated_hours * 0.3
            )
            parent_task.subtasks.append(test_task)
            subtasks.append(test_task)
            
        if any('doc' in std for std in parent_task.forge_standards):
            doc_task = HierarchicalTask(
                id=f"{parent_task.id}-DOC",
                title=f"Document {parent_task.title}",
                description="Create comprehensive documentation with examples",
                level=parent_task.level + 1,
                parent_id=parent_task.id,
                forge_standards=["documentation_completeness"],
                estimated_hours=parent_task.estimated_hours * 0.2
            )
            parent_task.subtasks.append(doc_task)
            subtasks.append(doc_task)
            
        return subtasks
    
    def _link_acceptance_criteria(self, tasks: List[HierarchicalTask],
                                 story: Dict[str, Any]) -> None:
        """Link acceptance criteria from requirements to specific tasks"""
        # Extract all functional requirements
        requirements = story.get('functional_requirements', [])
        
        for req in requirements:
            req_id = req.get('id', 'REQ-UNKNOWN')
            req_criteria = req.get('acceptance_criteria', [])
            
            # Find tasks that implement this requirement
            implementing_tasks = self._find_implementing_tasks(req_id, tasks)
            
            # Distribute acceptance criteria
            for criterion in req_criteria:
                # Find most specific task for criterion
                target_task = self._find_best_task_for_criterion(
                    criterion, implementing_tasks
                )
                
                if target_task:
                    ac = AcceptanceCriterion(
                        id=f"{target_task.id}-{req_id}-AC",
                        description=f"[{req_id}] {criterion}",
                        validation_method=self._determine_validation_method(criterion)
                    )
                    target_task.acceptance_criteria.append(ac)
                    
                    # Add audit entry
                    target_task.add_audit_entry(
                        "criteria_linked",
                        f"Linked acceptance criterion from {req_id}",
                        impact="low",
                        metadata={"requirement_id": req_id}
                    )
    
    def _establish_dependencies(self, tasks: List[HierarchicalTask],
                               story: Dict[str, Any]) -> None:
        """Establish task dependencies based on hierarchy and explicit definitions"""
        # Parent-child dependencies
        for task in tasks:
            if task.parent_id:
                parent = next((t for t in tasks if t.id == task.parent_id), None)
                if parent:
                    # Parent blocks child
                    dependency = TaskDependency(
                        dependent_task_id=task.parent_id,
                        dependency_type="blocks",
                        handoff_protocol="Parent task must reach 'validated' status",
                        validation_criteria=["Parent validation complete"]
                    )
                    task.dependencies.append(dependency)
        
        # Phase sequential dependencies
        phase_tasks = [t for t in tasks if t.level == 1]
        for i in range(len(phase_tasks) - 1):
            current_phase = phase_tasks[i]
            next_phase = phase_tasks[i + 1]
            
            dependency = TaskDependency(
                dependent_task_id=current_phase.id,
                dependency_type="blocks",
                handoff_protocol="All phase tasks must be completed",
                validation_criteria=[
                    "All subtasks completed",
                    "Phase validation passed",
                    "Handoff documentation created"
                ]
            )
            next_phase.dependencies.append(dependency)
            
        # Explicit dependencies from story
        task_deps = story.get('task_dependencies', {})
        for task_id, deps in task_deps.items():
            task = next((t for t in tasks if t.id == task_id), None)
            if task:
                for dep in deps:
                    dependency = TaskDependency(
                        dependent_task_id=dep['depends_on'],
                        dependency_type=dep.get('type', 'blocks'),
                        handoff_protocol=dep.get('handoff_protocol'),
                        validation_criteria=dep.get('validation_criteria', [])
                    )
                    task.dependencies.append(dependency)
    
    def _apply_forge_standards(self, tasks: List[HierarchicalTask],
                              story: Dict[str, Any]) -> None:
        """Apply forge standards and quality gates to all tasks"""
        forge_config = story.get('forge_blueprint', {})
        
        for task in tasks:
            # Apply module-specific standards
            if task.aai_modules:
                for module in task.aai_modules:
                    standards = self._get_module_standards(module)
                    task.forge_standards.extend(standards)
            
            # Apply validation gates based on task type
            if task.level == 0:  # Root task
                task.forge_standards.extend([
                    "story_lifecycle_compliance",
                    "ctr_bidirectional_sync",
                    "comprehensive_documentation"
                ])
            elif task.level == 1:  # Phase task
                task.forge_standards.extend([
                    "phase_validation_gates",
                    "handoff_protocol_compliance"
                ])
            else:  # Implementation task
                task.forge_standards.extend([
                    "executable_purpose",
                    "error_handling",
                    "type_hints_required"
                ])
            
            # Set initial quality metrics targets
            task.quality_metrics.forge_compliance_score = 0.80  # Target
            task.quality_metrics.test_coverage = 0.80  # Target
            task.quality_metrics.documentation_completeness = 0.90  # Target
            
    def generate_execution_plan(self, story_id: str) -> List[List[HierarchicalTask]]:
        """
        Generate optimal execution plan with parallel task identification
        
        Returns:
            List of task waves that can be executed in parallel
        """
        if story_id not in self.story_tasks:
            raise ValueError(f"Story {story_id} not found in task registry")
            
        task_ids = self.story_tasks[story_id]
        tasks = [self.task_registry[tid] for tid in task_ids]
        
        # Topological sort with parallelization
        waves = []
        completed = set()
        remaining = set(task_ids)
        
        while remaining:
            wave = []
            for task_id in remaining:
                task = self.task_registry[task_id]
                can_start, blocking = task.can_start(completed)
                
                if can_start:
                    wave.append(task)
                    
            if not wave:
                # Circular dependency or all blocked
                logger.error("Cannot create execution plan - circular dependencies detected")
                break
                
            waves.append(wave)
            completed.update(t.id for t in wave)
            remaining -= completed
            
        # Add audit entry for plan generation
        root_task = next(t for t in tasks if t.level == 0)
        root_task.add_audit_entry(
            "execution_plan",
            f"Generated execution plan with {len(waves)} waves",
            impact="high",
            metadata={"wave_count": len(waves), "total_tasks": len(tasks)}
        )
        
        return waves
    
    def update_task_progress(self, task_id: str, updates: Dict[str, Any]) -> None:
        """Update task progress with full audit trail"""
        if task_id not in self.task_registry:
            raise ValueError(f"Task {task_id} not found")
            
        task = self.task_registry[task_id]
        
        # Status update
        if 'status' in updates:
            old_status = task.status
            task.status = TaskStatus(updates['status'])
            
            if task.status == TaskStatus.IN_PROGRESS and not task.started_at:
                task.started_at = datetime.utcnow()
            elif task.status == TaskStatus.COMPLETED:
                task.completed_at = datetime.utcnow()
                task.actual_hours = updates.get('actual_hours', task.estimated_hours)
                
            task.add_audit_entry(
                "status_change",
                f"Status changed from {old_status.value} to {task.status.value}",
                impact="medium",
                metadata={"old_status": old_status.value, "new_status": task.status.value}
            )
        
        # Quality metrics update
        if 'quality_metrics' in updates:
            metrics = updates['quality_metrics']
            for key, value in metrics.items():
                if hasattr(task.quality_metrics, key):
                    setattr(task.quality_metrics, key, value)
                    
            task.add_audit_entry(
                "quality_update",
                f"Quality metrics updated: {list(metrics.keys())}",
                impact="low",
                metadata=metrics
            )
        
        # Acceptance criteria validation
        if 'validated_criteria' in updates:
            for criterion_id, validation_info in updates['validated_criteria'].items():
                criterion = next(
                    (c for c in task.acceptance_criteria if c.id == criterion_id),
                    None
                )
                if criterion:
                    criterion.validate(
                        validation_info['notes'],
                        validation_info.get('agent', 'Hephaestus-Enhanced')
                    )
        
        # Sync to CTR
        self._sync_to_ctr(task)
    
    def _sync_to_ctr(self, task: HierarchicalTask) -> None:
        """Sync task updates to CTR system"""
        # This would integrate with existing CTR sync infrastructure
        ctr_data = task.to_ctr_format()
        
        # Add audit entry
        task.add_audit_entry(
            "ctr_sync",
            f"Task synchronized to CTR with {task.validate_acceptance_criteria():.0%} completion",
            impact="low",
            metadata={"ctr_format": ctr_data}
        )
        
        logger.info(f"Task {task.id} synced to CTR")
    
    def generate_implementation_report(self, story_id: str) -> Dict[str, Any]:
        """Generate comprehensive implementation audit report"""
        if story_id not in self.story_tasks:
            raise ValueError(f"Story {story_id} not found")
            
        task_ids = self.story_tasks[story_id]
        tasks = [self.task_registry[tid] for tid in task_ids]
        
        report = {
            "story_id": story_id,
            "total_tasks": len(tasks),
            "task_breakdown": {
                "by_level": {},
                "by_status": {},
                "by_priority": {}
            },
            "quality_metrics": {
                "average_forge_compliance": 0.0,
                "average_test_coverage": 0.0,
                "average_quality_score": 0.0
            },
            "acceptance_criteria": {
                "total": 0,
                "validated": 0,
                "percentage": 0.0
            },
            "audit_summary": {
                "total_events": 0,
                "by_type": {},
                "high_impact_events": []
            },
            "execution_efficiency": {
                "estimated_hours": 0.0,
                "actual_hours": 0.0,
                "efficiency_ratio": 0.0
            }
        }
        
        # Analyze tasks
        for task in tasks:
            # Task breakdown
            level_key = f"level_{task.level}"
            report["task_breakdown"]["by_level"][level_key] = \
                report["task_breakdown"]["by_level"].get(level_key, 0) + 1
                
            report["task_breakdown"]["by_status"][task.status.value] = \
                report["task_breakdown"]["by_status"].get(task.status.value, 0) + 1
                
            report["task_breakdown"]["by_priority"][task.priority.name] = \
                report["task_breakdown"]["by_priority"].get(task.priority.name, 0) + 1
            
            # Quality metrics
            if task.status in [TaskStatus.COMPLETED, TaskStatus.TESTING]:
                report["quality_metrics"]["average_forge_compliance"] += \
                    task.quality_metrics.forge_compliance_score
                report["quality_metrics"]["average_test_coverage"] += \
                    task.quality_metrics.test_coverage
                report["quality_metrics"]["average_quality_score"] += \
                    task.quality_metrics.calculate_overall_quality()
            
            # Acceptance criteria
            report["acceptance_criteria"]["total"] += len(task.acceptance_criteria)
            report["acceptance_criteria"]["validated"] += \
                sum(1 for c in task.acceptance_criteria if c.validated)
            
            # Audit trail
            report["audit_summary"]["total_events"] += len(task.audit_trail)
            for entry in task.audit_trail:
                report["audit_summary"]["by_type"][entry.event_type] = \
                    report["audit_summary"]["by_type"].get(entry.event_type, 0) + 1
                    
                if entry.impact == "high":
                    report["audit_summary"]["high_impact_events"].append({
                        "task_id": task.id,
                        "timestamp": entry.timestamp.isoformat(),
                        "event": entry.event_type,
                        "description": entry.description
                    })
            
            # Execution efficiency
            report["execution_efficiency"]["estimated_hours"] += task.estimated_hours
            if task.actual_hours > 0:
                report["execution_efficiency"]["actual_hours"] += task.actual_hours
        
        # Calculate averages
        completed_count = len([t for t in tasks if t.status in [TaskStatus.COMPLETED, TaskStatus.TESTING]])
        if completed_count > 0:
            for key in ["average_forge_compliance", "average_test_coverage", "average_quality_score"]:
                report["quality_metrics"][key] /= completed_count
        
        if report["acceptance_criteria"]["total"] > 0:
            report["acceptance_criteria"]["percentage"] = \
                report["acceptance_criteria"]["validated"] / report["acceptance_criteria"]["total"]
        
        if report["execution_efficiency"]["actual_hours"] > 0:
            report["execution_efficiency"]["efficiency_ratio"] = \
                report["execution_efficiency"]["estimated_hours"] / report["execution_efficiency"]["actual_hours"]
        
        return report
    
    # Helper methods
    def _extract_story_overview(self, story: Dict[str, Any]) -> str:
        """Extract story overview from B-MAD format"""
        overview = story.get('story_overview', {})
        return f"AS A {overview.get('as_a', 'user')} " \
               f"I WANT {overview.get('i_want', 'capability')} " \
               f"SO THAT {overview.get('so_that', 'value')}"
    
    def _extract_aai_modules(self, story: Dict[str, Any]) -> List[str]:
        """Extract AAI modules from story technical architecture"""
        modules = []
        arch = story.get('technical_architecture', {})
        
        if 'integration_points' in arch:
            for module_info in arch['integration_points'].get('aai_modules', []):
                modules.append(module_info.get('module', ''))
                
        return [m for m in modules if m]
    
    def _determine_priority(self, task_def: Dict[str, Any]) -> TaskPriority:
        """Determine task priority from definition"""
        priority_map = {
            'critical': TaskPriority.CRITICAL,
            'high': TaskPriority.HIGH,
            'medium': TaskPriority.MEDIUM,
            'low': TaskPriority.LOW,
            'nice-to-have': TaskPriority.NICE_TO_HAVE
        }
        return priority_map.get(
            task_def.get('priority', 'medium').lower(),
            TaskPriority.MEDIUM
        )
    
    def _determine_validation_method(self, criterion: str) -> str:
        """Determine validation method based on criterion text"""
        if any(word in criterion.lower() for word in ['test', 'verify', 'validate']):
            return "automated_test"
        elif any(word in criterion.lower() for word in ['review', 'approve', 'inspect']):
            return "manual_review"
        elif any(word in criterion.lower() for word in ['measure', 'metric', 'score']):
            return "automated_check"
        else:
            return "manual_review"
    
    def _find_implementing_tasks(self, req_id: str,
                                tasks: List[HierarchicalTask]) -> List[HierarchicalTask]:
        """Find tasks that implement a specific requirement"""
        implementing = []
        
        for task in tasks:
            # Check if task description or forge standards reference the requirement
            if (req_id in task.description or 
                any(req_id in std for std in task.forge_standards) or
                req_id in task.title):
                implementing.append(task)
                
        return implementing
    
    def _find_best_task_for_criterion(self, criterion: str,
                                     tasks: List[HierarchicalTask]) -> Optional[HierarchicalTask]:
        """Find most specific task for acceptance criterion"""
        # Prefer leaf tasks (no subtasks) at deepest level
        leaf_tasks = [t for t in tasks if not t.subtasks]
        
        if leaf_tasks:
            # Return deepest level task
            return max(leaf_tasks, key=lambda t: t.level)
        elif tasks:
            # Return any task if no leaves
            return tasks[0]
        else:
            return None
    
    def _get_module_standards(self, module: str) -> List[str]:
        """Get forge standards for specific AAI module"""
        module_standards = {
            'ctr-todoist-sync': ['bidirectional_sync', 'conflict_resolution'],
            'roman-command-framework-v4': ['token_efficiency', 'command_patterns'],
            'mast-llm-judge': ['security_validation', 'vulnerability_assessment'],
            'comprehensive-documentation': ['pattern_adherence', 'strategic_alignment']
        }
        return module_standards.get(module, ['standard_compliance'])
    
    def _generate_phase_tasks(self, phase: Dict[str, Any], phase_task: HierarchicalTask,
                             story: Dict[str, Any]) -> List[HierarchicalTask]:
        """Generate tasks for phase without explicit definitions"""
        tasks = []
        
        # Standard task patterns by phase name
        phase_patterns = {
            'Foundation': [
                ('Design Architecture', 'Design and document technical architecture', 4),
                ('Setup Development Environment', 'Configure tools and dependencies', 2),
                ('Create Base Modules', 'Implement foundational code structures', 6)
            ],
            'Core Implementation': [
                ('Implement Core Logic', 'Build main functionality', 8),
                ('Add Error Handling', 'Comprehensive error handling and logging', 4),
                ('Create Unit Tests', 'Test coverage for core components', 6)
            ],
            'Integration & Validation': [
                ('Integration Testing', 'Test component interactions', 4),
                ('Performance Validation', 'Benchmark and optimize', 3),
                ('Documentation Completion', 'Finalize all documentation', 3)
            ]
        }
        
        patterns = phase_patterns.get(phase['name'], [])
        
        for idx, (title, desc, hours) in enumerate(patterns):
            task = HierarchicalTask(
                id=f"{phase_task.id}-{idx+1}",
                title=title,
                description=desc,
                level=2,
                parent_id=phase_task.id,
                estimated_hours=hours,
                priority=TaskPriority.MEDIUM
            )
            
            # Add standard acceptance criteria
            task.acceptance_criteria.append(
                AcceptanceCriterion(
                    id=f"{task.id}-AC-1",
                    description=f"{title} completed successfully",
                    validation_method="manual_review"
                )
            )
            
            phase_task.subtasks.append(task)
            tasks.append(task)
            
        return tasks


# Example usage and integration point
if __name__ == "__main__":
    # This would be called by Hephaestus during forge operations
    engine = HierarchicalTaskBreakdownEngine()
    
    # Example B-MAD story
    example_story = {
        "story_id": "AAI-STORY-20250805-EXAMPLE-001",
        "title": "Enhanced Task Breakdown System",
        "story_overview": {
            "as_a": "Hephaestus Forge Master",
            "i_want": "hierarchical task decomposition with audit trails",
            "so_that": "systematic development achieves transcendent excellence"
        },
        "functional_requirements": [
            {
                "id": "REQ-001",
                "description": "Multi-level task hierarchies",
                "acceptance_criteria": [
                    "Support unlimited hierarchy depth",
                    "Maintain parent-child relationships",
                    "Enable task aggregation metrics"
                ]
            }
        ],
        "technical_architecture": {
            "integration_points": {
                "aai_modules": [
                    {"module": "ctr-todoist-sync"},
                    {"module": "mast-llm-judge"}
                ]
            }
        }
    }
    
    # Decompose story
    tasks = engine.decompose_story(example_story)
    
    # Generate execution plan
    execution_waves = engine.generate_execution_plan(example_story["story_id"])
    
    # Generate report
    report = engine.generate_implementation_report(example_story["story_id"])
    
    print(f"Story decomposed into {len(tasks)} tasks across {len(execution_waves)} execution waves")
    print(f"Overall quality score: {report['quality_metrics']['average_quality_score']:.2%}")