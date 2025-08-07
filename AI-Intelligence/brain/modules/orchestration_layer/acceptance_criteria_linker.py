"""
Acceptance Criteria Linking System - B-MAD Enhanced Forge Traceability
======================================================================

This module provides comprehensive traceability between B-MAD story requirements
and hierarchical task acceptance criteria, ensuring complete validation coverage
and systematic excellence through disciplined linking protocols.

Forge Philosophy: Every requirement must be traceable to validated implementation.
"""

import logging
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional, Set, Tuple, Any

from pydantic import BaseModel, Field, validator

logger = logging.getLogger(__name__)


class LinkType(Enum):
    """Types of links between requirements and acceptance criteria"""
    IMPLEMENTS = "implements"  # Task directly implements requirement
    VALIDATES = "validates"    # Task validates requirement implementation
    SUPPORTS = "supports"      # Task provides supporting functionality
    TESTS = "tests"           # Task tests requirement implementation
    DOCUMENTS = "documents"    # Task documents requirement


class ValidationStatus(Enum):
    """Validation status for linked criteria"""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    BLOCKED = "blocked"
    VALIDATED = "validated"
    FAILED = "failed"
    PARTIAL = "partial"  # Some but not all criteria validated


@dataclass
class RequirementLink:
    """Link between requirement and acceptance criterion"""
    requirement_id: str
    criterion_id: str
    task_id: str
    link_type: LinkType
    strength: float = 1.0  # 0.0-1.0 strength of relationship
    created_at: datetime = field(default_factory=datetime.utcnow)
    validated_at: Optional[datetime] = None
    notes: Optional[str] = None
    
    def validate(self, notes: str = "") -> None:
        """Mark link as validated"""
        self.validated_at = datetime.utcnow()
        self.notes = notes


@dataclass 
class RequirementCoverage:
    """Coverage analysis for a single requirement"""
    requirement_id: str
    description: str
    total_criteria: int = 0
    linked_criteria: int = 0
    validated_criteria: int = 0
    implementing_tasks: List[str] = field(default_factory=list)
    validating_tasks: List[str] = field(default_factory=list)
    testing_tasks: List[str] = field(default_factory=list)
    
    @property
    def coverage_percentage(self) -> float:
        """Calculate requirement coverage percentage"""
        if self.total_criteria == 0:
            return 100.0  # No criteria = automatically covered
        return (self.linked_criteria / self.total_criteria) * 100
    
    @property
    def validation_percentage(self) -> float:
        """Calculate validation completion percentage"""
        if self.linked_criteria == 0:
            return 0.0
        return (self.validated_criteria / self.linked_criteria) * 100
    
    @property
    def is_fully_covered(self) -> bool:
        """Check if requirement is fully covered"""
        return self.coverage_percentage >= 100.0
    
    @property
    def is_fully_validated(self) -> bool:
        """Check if requirement is fully validated"""
        return self.validation_percentage >= 100.0


@dataclass
class CriterionTrace:
    """Full traceability for an acceptance criterion"""
    criterion_id: str
    description: str
    task_id: str
    linked_requirements: List[str] = field(default_factory=list)
    validation_method: str = "manual_review"
    validation_status: ValidationStatus = ValidationStatus.NOT_STARTED
    validation_evidence: List[Dict[str, Any]] = field(default_factory=list)
    upstream_dependencies: List[str] = field(default_factory=list)  # Criteria that must be validated first
    downstream_impacts: List[str] = field(default_factory=list)     # Criteria affected by this one
    
    def add_validation_evidence(self, evidence_type: str, evidence_data: Dict[str, Any]) -> None:
        """Add validation evidence for audit trail"""
        evidence = {
            "type": evidence_type,
            "timestamp": datetime.utcnow().isoformat(),
            "data": evidence_data
        }
        self.validation_evidence.append(evidence)
        
        # Update status based on evidence
        if evidence_type == "test_passed":
            self.validation_status = ValidationStatus.VALIDATED
        elif evidence_type == "test_failed":
            self.validation_status = ValidationStatus.FAILED


class AcceptanceCriteriaLinker:
    """B-MAD Enhanced Acceptance Criteria Linking System"""
    
    def __init__(self):
        self.requirement_links: List[RequirementLink] = []
        self.criterion_traces: Dict[str, CriterionTrace] = {}
        self.requirement_coverage: Dict[str, RequirementCoverage] = {}
        
        # Indexes for fast lookup
        self.req_to_criteria: Dict[str, Set[str]] = defaultdict(set)
        self.criterion_to_reqs: Dict[str, Set[str]] = defaultdict(set)
        self.task_to_criteria: Dict[str, Set[str]] = defaultdict(set)
        
    def analyze_story_requirements(self, story: Dict[str, Any]) -> Dict[str, RequirementCoverage]:
        """
        Analyze story requirements and initialize coverage tracking
        
        Args:
            story: B-MAD story dictionary
            
        Returns:
            Dictionary of requirement ID to coverage analysis
        """
        logger.info(f"Analyzing requirements for story {story.get('story_id', 'Unknown')}")
        
        # Extract functional requirements
        requirements = story.get('functional_requirements', [])
        
        for req in requirements:
            req_id = req.get('id', f"REQ-{len(self.requirement_coverage)+1}")
            
            coverage = RequirementCoverage(
                requirement_id=req_id,
                description=req.get('description', ''),
                total_criteria=len(req.get('acceptance_criteria', []))
            )
            
            self.requirement_coverage[req_id] = coverage
            
        # Extract non-functional requirements
        nfr = story.get('non_functional_requirements', {})
        for category, details in nfr.items():
            if isinstance(details, list):
                req_id = f"NFR-{category.upper()}"
                coverage = RequirementCoverage(
                    requirement_id=req_id,
                    description=f"Non-functional requirement: {category}",
                    total_criteria=len(details)
                )
                self.requirement_coverage[req_id] = coverage
                
        logger.info(f"Analyzed {len(self.requirement_coverage)} requirements")
        return self.requirement_coverage
    
    def link_criterion_to_requirement(self, criterion_id: str, task_id: str,
                                    requirement_id: str, link_type: LinkType,
                                    strength: float = 1.0) -> RequirementLink:
        """
        Create link between acceptance criterion and requirement
        
        Args:
            criterion_id: ID of acceptance criterion
            task_id: ID of task containing criterion
            requirement_id: ID of requirement being linked
            link_type: Type of relationship
            strength: Strength of link (0.0-1.0)
            
        Returns:
            Created requirement link
        """
        link = RequirementLink(
            requirement_id=requirement_id,
            criterion_id=criterion_id,
            task_id=task_id,
            link_type=link_type,
            strength=strength
        )
        
        self.requirement_links.append(link)
        
        # Update indexes
        self.req_to_criteria[requirement_id].add(criterion_id)
        self.criterion_to_reqs[criterion_id].add(requirement_id)
        self.task_to_criteria[task_id].add(criterion_id)
        
        # Update coverage tracking
        if requirement_id in self.requirement_coverage:
            coverage = self.requirement_coverage[requirement_id]
            coverage.linked_criteria += 1
            
            if link_type == LinkType.IMPLEMENTS:
                coverage.implementing_tasks.append(task_id)
            elif link_type == LinkType.VALIDATES:
                coverage.validating_tasks.append(task_id)
            elif link_type == LinkType.TESTS:
                coverage.testing_tasks.append(task_id)
                
        logger.info(f"Linked criterion {criterion_id} to requirement {requirement_id} ({link_type.value})")
        
        return link
    
    def create_criterion_trace(self, criterion_id: str, description: str,
                             task_id: str, validation_method: str = "manual_review") -> CriterionTrace:
        """
        Create full traceability record for acceptance criterion
        
        Args:
            criterion_id: Unique criterion identifier
            description: Criterion description
            task_id: Task containing this criterion
            validation_method: How criterion will be validated
            
        Returns:
            Created criterion trace
        """
        trace = CriterionTrace(
            criterion_id=criterion_id,
            description=description,
            task_id=task_id,
            validation_method=validation_method
        )
        
        self.criterion_traces[criterion_id] = trace
        
        # Link to requirements if they exist in description
        self._auto_detect_requirement_links(trace)
        
        return trace
    
    def establish_criterion_dependencies(self, criterion_id: str,
                                       upstream: List[str],
                                       downstream: List[str]) -> None:
        """
        Establish dependencies between acceptance criteria
        
        Args:
            criterion_id: Criterion to update
            upstream: Criteria that must be validated before this one
            downstream: Criteria impacted by this one
        """
        if criterion_id not in self.criterion_traces:
            logger.warning(f"Criterion {criterion_id} not found in traces")
            return
            
        trace = self.criterion_traces[criterion_id]
        trace.upstream_dependencies.extend(upstream)
        trace.downstream_impacts.extend(downstream)
        
        # Update downstream criteria to know about this upstream dependency
        for downstream_id in downstream:
            if downstream_id in self.criterion_traces:
                self.criterion_traces[downstream_id].upstream_dependencies.append(criterion_id)
                
        logger.info(f"Established dependencies for {criterion_id}: "
                   f"{len(upstream)} upstream, {len(downstream)} downstream")
    
    def validate_criterion(self, criterion_id: str, evidence_type: str,
                         evidence_data: Dict[str, Any]) -> ValidationStatus:
        """
        Validate acceptance criterion with evidence
        
        Args:
            criterion_id: Criterion to validate
            evidence_type: Type of validation evidence
            evidence_data: Supporting evidence data
            
        Returns:
            Updated validation status
        """
        if criterion_id not in self.criterion_traces:
            logger.error(f"Criterion {criterion_id} not found")
            return ValidationStatus.NOT_STARTED
            
        trace = self.criterion_traces[criterion_id]
        
        # Check upstream dependencies
        blocked_by = self._check_upstream_blocking(trace)
        if blocked_by:
            trace.validation_status = ValidationStatus.BLOCKED
            trace.add_validation_evidence(
                "blocked",
                {"blocked_by": blocked_by, "reason": "Upstream dependencies not validated"}
            )
            return ValidationStatus.BLOCKED
        
        # Add validation evidence
        trace.add_validation_evidence(evidence_type, evidence_data)
        
        # Update linked requirements
        for req_id in self.criterion_to_reqs.get(criterion_id, []):
            if req_id in self.requirement_coverage:
                if trace.validation_status == ValidationStatus.VALIDATED:
                    self.requirement_coverage[req_id].validated_criteria += 1
                    
        # Trigger downstream updates if validated
        if trace.validation_status == ValidationStatus.VALIDATED:
            self._notify_downstream_criteria(criterion_id)
            
        logger.info(f"Validated criterion {criterion_id} with status {trace.validation_status.value}")
        
        return trace.validation_status
    
    def generate_traceability_matrix(self) -> Dict[str, Any]:
        """
        Generate comprehensive requirements traceability matrix
        
        Returns:
            Traceability matrix showing all requirement-criterion-task relationships
        """
        matrix = {
            "generated_at": datetime.utcnow().isoformat(),
            "summary": {
                "total_requirements": len(self.requirement_coverage),
                "total_criteria": len(self.criterion_traces),
                "total_links": len(self.requirement_links),
                "fully_covered_requirements": 0,
                "fully_validated_requirements": 0,
                "coverage_percentage": 0.0,
                "validation_percentage": 0.0
            },
            "requirements": {},
            "validation_gaps": [],
            "coverage_gaps": []
        }
        
        # Analyze each requirement
        for req_id, coverage in self.requirement_coverage.items():
            req_data = {
                "description": coverage.description,
                "coverage_percentage": coverage.coverage_percentage,
                "validation_percentage": coverage.validation_percentage,
                "total_criteria": coverage.total_criteria,
                "linked_criteria": coverage.linked_criteria,
                "validated_criteria": coverage.validated_criteria,
                "tasks": {
                    "implementing": coverage.implementing_tasks,
                    "validating": coverage.validating_tasks,
                    "testing": coverage.testing_tasks
                },
                "criteria": []
            }
            
            # Add linked criteria details
            for criterion_id in self.req_to_criteria.get(req_id, []):
                if criterion_id in self.criterion_traces:
                    trace = self.criterion_traces[criterion_id]
                    req_data["criteria"].append({
                        "id": criterion_id,
                        "description": trace.description,
                        "task_id": trace.task_id,
                        "validation_status": trace.validation_status.value,
                        "validation_method": trace.validation_method,
                        "evidence_count": len(trace.validation_evidence)
                    })
            
            matrix["requirements"][req_id] = req_data
            
            # Track gaps
            if coverage.coverage_percentage < 100:
                matrix["coverage_gaps"].append({
                    "requirement_id": req_id,
                    "coverage": coverage.coverage_percentage,
                    "missing_criteria": coverage.total_criteria - coverage.linked_criteria
                })
                
            if coverage.linked_criteria > 0 and coverage.validation_percentage < 100:
                matrix["validation_gaps"].append({
                    "requirement_id": req_id,
                    "validation": coverage.validation_percentage,
                    "unvalidated_criteria": coverage.linked_criteria - coverage.validated_criteria
                })
            
            # Update summary
            if coverage.is_fully_covered:
                matrix["summary"]["fully_covered_requirements"] += 1
            if coverage.is_fully_validated:
                matrix["summary"]["fully_validated_requirements"] += 1
        
        # Calculate overall percentages
        if matrix["summary"]["total_requirements"] > 0:
            matrix["summary"]["coverage_percentage"] = (
                matrix["summary"]["fully_covered_requirements"] / 
                matrix["summary"]["total_requirements"] * 100
            )
            matrix["summary"]["validation_percentage"] = (
                matrix["summary"]["fully_validated_requirements"] / 
                matrix["summary"]["total_requirements"] * 100
            )
        
        return matrix
    
    def generate_validation_roadmap(self) -> List[List[str]]:
        """
        Generate optimal validation sequence considering dependencies
        
        Returns:
            List of validation waves (criteria that can be validated in parallel)
        """
        # Build dependency graph
        validated = set()
        remaining = set(self.criterion_traces.keys())
        waves = []
        
        while remaining:
            wave = []
            
            for criterion_id in remaining:
                trace = self.criterion_traces[criterion_id]
                
                # Check if all upstream dependencies are validated
                can_validate = all(
                    dep_id in validated 
                    for dep_id in trace.upstream_dependencies
                )
                
                if can_validate:
                    wave.append(criterion_id)
                    
            if not wave:
                # Circular dependency or all blocked
                logger.warning("Circular dependency detected in validation roadmap")
                break
                
            waves.append(wave)
            validated.update(wave)
            remaining -= validated
            
        return waves
    
    def get_task_validation_status(self, task_id: str) -> Dict[str, Any]:
        """
        Get validation status for all criteria in a task
        
        Args:
            task_id: Task to analyze
            
        Returns:
            Validation status summary
        """
        criteria_ids = self.task_to_criteria.get(task_id, set())
        
        status = {
            "task_id": task_id,
            "total_criteria": len(criteria_ids),
            "validated": 0,
            "in_progress": 0,
            "blocked": 0,
            "failed": 0,
            "not_started": 0,
            "criteria": []
        }
        
        for criterion_id in criteria_ids:
            if criterion_id in self.criterion_traces:
                trace = self.criterion_traces[criterion_id]
                status["criteria"].append({
                    "id": criterion_id,
                    "description": trace.description,
                    "status": trace.validation_status.value,
                    "linked_requirements": list(trace.linked_requirements)
                })
                
                # Count by status
                if trace.validation_status == ValidationStatus.VALIDATED:
                    status["validated"] += 1
                elif trace.validation_status == ValidationStatus.IN_PROGRESS:
                    status["in_progress"] += 1
                elif trace.validation_status == ValidationStatus.BLOCKED:
                    status["blocked"] += 1
                elif trace.validation_status == ValidationStatus.FAILED:
                    status["failed"] += 1
                else:
                    status["not_started"] += 1
                    
        # Calculate completion percentage
        if status["total_criteria"] > 0:
            status["completion_percentage"] = (status["validated"] / status["total_criteria"]) * 100
        else:
            status["completion_percentage"] = 0.0
            
        return status
    
    # Helper methods
    def _auto_detect_requirement_links(self, trace: CriterionTrace) -> None:
        """Auto-detect requirement IDs in criterion description"""
        import re
        
        # Pattern to match requirement IDs like REQ-001, NFR-SECURITY, etc.
        req_pattern = r'\b(REQ|NFR)-[A-Z0-9\-]+\b'
        
        matches = re.findall(req_pattern, trace.description, re.IGNORECASE)
        
        for match in matches:
            req_id = match.upper()
            if req_id in self.requirement_coverage:
                # Auto-link with IMPLEMENTS type
                self.link_criterion_to_requirement(
                    trace.criterion_id,
                    trace.task_id,
                    req_id,
                    LinkType.IMPLEMENTS,
                    strength=0.9  # Slightly lower strength for auto-detected
                )
                trace.linked_requirements.append(req_id)
    
    def _check_upstream_blocking(self, trace: CriterionTrace) -> List[str]:
        """Check which upstream dependencies are blocking validation"""
        blocking = []
        
        for dep_id in trace.upstream_dependencies:
            if dep_id in self.criterion_traces:
                dep_trace = self.criterion_traces[dep_id]
                if dep_trace.validation_status != ValidationStatus.VALIDATED:
                    blocking.append(dep_id)
                    
        return blocking
    
    def _notify_downstream_criteria(self, validated_criterion_id: str) -> None:
        """Notify downstream criteria that upstream dependency is validated"""
        if validated_criterion_id not in self.criterion_traces:
            return
            
        trace = self.criterion_traces[validated_criterion_id]
        
        for downstream_id in trace.downstream_impacts:
            if downstream_id in self.criterion_traces:
                downstream_trace = self.criterion_traces[downstream_id]
                
                # Check if this unblocks the downstream criterion
                if downstream_trace.validation_status == ValidationStatus.BLOCKED:
                    blocked_by = self._check_upstream_blocking(downstream_trace)
                    if not blocked_by:
                        # No longer blocked
                        downstream_trace.validation_status = ValidationStatus.NOT_STARTED
                        logger.info(f"Criterion {downstream_id} unblocked by validation of {validated_criterion_id}")


# Integration with HierarchicalTaskBreakdownEngine
class EnhancedTaskBreakdownIntegration:
    """Integration layer between task breakdown and acceptance criteria linking"""
    
    def __init__(self, task_engine, criteria_linker: AcceptanceCriteriaLinker):
        self.task_engine = task_engine
        self.criteria_linker = criteria_linker
        
    def process_story_with_full_traceability(self, story: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process B-MAD story with complete task breakdown and criteria linking
        
        Returns:
            Complete breakdown with traceability matrix
        """
        # Analyze requirements
        requirements = self.criteria_linker.analyze_story_requirements(story)
        
        # Decompose into tasks
        tasks = self.task_engine.decompose_story(story)
        
        # Create criterion traces and links
        for task in tasks:
            for criterion in task.acceptance_criteria:
                # Create trace
                trace = self.criteria_linker.create_criterion_trace(
                    criterion.id,
                    criterion.description,
                    task.id,
                    criterion.validation_method
                )
                
                # Auto-link to requirements based on description
                # Manual links can be added based on story structure
                
        # Generate validation roadmap
        validation_waves = self.criteria_linker.generate_validation_roadmap()
        
        # Generate traceability matrix
        matrix = self.criteria_linker.generate_traceability_matrix()
        
        return {
            "story_id": story.get("story_id"),
            "task_count": len(tasks),
            "requirement_count": len(requirements),
            "validation_waves": validation_waves,
            "traceability_matrix": matrix,
            "execution_plan": self.task_engine.generate_execution_plan(story.get("story_id"))
        }


if __name__ == "__main__":
    # Example usage
    linker = AcceptanceCriteriaLinker()
    
    # Example story requirements
    story = {
        "story_id": "AAI-STORY-001",
        "functional_requirements": [
            {
                "id": "REQ-001",
                "description": "Multi-level task hierarchies",
                "acceptance_criteria": [
                    "Support unlimited depth",
                    "Maintain relationships",
                    "Calculate aggregates"
                ]
            }
        ]
    }
    
    # Analyze requirements
    linker.analyze_story_requirements(story)
    
    # Create traces and links
    trace = linker.create_criterion_trace(
        "TASK-001-AC-1",
        "[REQ-001] Support unlimited hierarchy depth",
        "TASK-001"
    )
    
    # Generate matrix
    matrix = linker.generate_traceability_matrix()
    print(f"Traceability matrix generated with {matrix['summary']['total_requirements']} requirements")