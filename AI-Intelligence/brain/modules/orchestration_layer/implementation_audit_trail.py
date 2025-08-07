"""
Implementation Audit Trail System - B-MAD Enhanced Forge Record Keeping
=======================================================================

This module provides comprehensive audit trail tracking for all forge operations,
capturing every decision, change, and validation throughout the implementation
lifecycle with systematic excellence and complete transparency.

Forge Philosophy: Perfect memory enables perfect improvement.
"""

import json
import logging
from collections import defaultdict
from dataclasses import dataclass, field, asdict
from datetime import datetime, timedelta
from enum import Enum
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple, Any, Union
from uuid import uuid4

import yaml
from pydantic import BaseModel, Field, validator

logger = logging.getLogger(__name__)


class AuditEventType(Enum):
    """Types of audit events in forge operations"""
    # Development lifecycle
    STORY_CREATED = "story_created"
    STORY_APPROVED = "story_approved"
    IMPLEMENTATION_STARTED = "implementation_started"
    IMPLEMENTATION_COMPLETED = "implementation_completed"
    
    # Task operations
    TASK_CREATED = "task_created"
    TASK_ASSIGNED = "task_assigned"
    TASK_STARTED = "task_started"
    TASK_COMPLETED = "task_completed"
    TASK_BLOCKED = "task_blocked"
    TASK_UNBLOCKED = "task_unblocked"
    
    # Quality operations
    VALIDATION_PERFORMED = "validation_performed"
    TEST_EXECUTED = "test_executed"
    REVIEW_COMPLETED = "review_completed"
    QUALITY_GATE_PASSED = "quality_gate_passed"
    QUALITY_GATE_FAILED = "quality_gate_failed"
    
    # Decision tracking
    ARCHITECTURE_DECISION = "architecture_decision"
    IMPLEMENTATION_CHOICE = "implementation_choice"
    DEPENDENCY_SELECTED = "dependency_selected"
    PATTERN_APPLIED = "pattern_applied"
    
    # Change management
    REQUIREMENT_CHANGED = "requirement_changed"
    SCOPE_MODIFIED = "scope_modified"
    PRIORITY_ADJUSTED = "priority_adjusted"
    TIMELINE_UPDATED = "timeline_updated"
    
    # Integration events
    CTR_SYNC = "ctr_sync"
    MODULE_INTEGRATED = "module_integrated"
    HANDOFF_COMPLETED = "handoff_completed"
    
    # Error and recovery
    ERROR_ENCOUNTERED = "error_encountered"
    ERROR_RESOLVED = "error_resolved"
    ROLLBACK_PERFORMED = "rollback_performed"
    RETRY_ATTEMPTED = "retry_attempted"


class AuditImpact(Enum):
    """Impact levels for audit events"""
    CRITICAL = "critical"  # Major architectural or scope changes
    HIGH = "high"         # Significant implementation decisions
    MEDIUM = "medium"     # Standard development activities
    LOW = "low"          # Minor updates or information
    INFO = "info"        # Informational only


@dataclass
class AuditArtifact:
    """Artifact associated with audit event"""
    artifact_id: str
    artifact_type: str  # "code", "test", "document", "config", "data"
    path: str
    operation: str  # "created", "modified", "deleted", "validated"
    size_bytes: Optional[int] = None
    checksum: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class AuditMetrics:
    """Metrics captured at audit event time"""
    forge_compliance_score: Optional[float] = None
    test_coverage: Optional[float] = None
    code_quality_score: Optional[float] = None
    performance_metrics: Dict[str, float] = field(default_factory=dict)
    resource_usage: Dict[str, float] = field(default_factory=dict)
    custom_metrics: Dict[str, Any] = field(default_factory=dict)


@dataclass
class AuditEvent:
    """Comprehensive audit event record"""
    event_id: str = field(default_factory=lambda: uuid4().hex)
    timestamp: datetime = field(default_factory=datetime.utcnow)
    event_type: AuditEventType = AuditEventType.IMPLEMENTATION_STARTED
    
    # Context
    story_id: Optional[str] = None
    task_id: Optional[str] = None
    agent: str = "Hephaestus-Enhanced"
    session_id: Optional[str] = None
    
    # Event details
    description: str = ""
    impact: AuditImpact = AuditImpact.MEDIUM
    category: str = "development"  # development, quality, integration, decision
    
    # Technical details
    artifacts: List[AuditArtifact] = field(default_factory=list)
    metrics: AuditMetrics = field(default_factory=AuditMetrics)
    
    # Relationships
    parent_event_id: Optional[str] = None
    caused_by: List[str] = field(default_factory=list)  # Previous event IDs
    triggers: List[str] = field(default_factory=list)   # Subsequent event IDs
    
    # Additional context
    metadata: Dict[str, Any] = field(default_factory=dict)
    tags: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for serialization"""
        data = asdict(self)
        data['timestamp'] = self.timestamp.isoformat()
        data['event_type'] = self.event_type.value
        data['impact'] = self.impact.value
        return data


@dataclass
class DecisionRecord:
    """Record of architectural or implementation decision"""
    decision_id: str = field(default_factory=lambda: f"ADR-{uuid4().hex[:8]}")
    timestamp: datetime = field(default_factory=datetime.utcnow)
    title: str = ""
    context: str = ""
    decision: str = ""
    rationale: str = ""
    alternatives_considered: List[str] = field(default_factory=list)
    consequences: List[str] = field(default_factory=list)
    forge_alignment: str = ""  # How it maintains systematic excellence
    confidence_score: float = 0.0
    decision_maker: str = "Hephaestus-Enhanced"
    status: str = "proposed"  # proposed, accepted, deprecated, superseded
    superseded_by: Optional[str] = None
    
    def to_markdown(self) -> str:
        """Generate ADR markdown format"""
        md = f"# {self.decision_id}: {self.title}\n\n"
        md += f"**Date**: {self.timestamp.strftime('%Y-%m-%d')}\n"
        md += f"**Status**: {self.status}\n"
        md += f"**Decision Maker**: {self.decision_maker}\n"
        md += f"**Confidence**: {self.confidence_score:.0%}\n\n"
        
        md += f"## Context\n{self.context}\n\n"
        md += f"## Decision\n{self.decision}\n\n"
        md += f"## Rationale\n{self.rationale}\n\n"
        
        if self.alternatives_considered:
            md += "## Alternatives Considered\n"
            for alt in self.alternatives_considered:
                md += f"- {alt}\n"
            md += "\n"
            
        md += "## Consequences\n"
        for cons in self.consequences:
            md += f"- {cons}\n"
        md += "\n"
        
        md += f"## Forge Alignment\n{self.forge_alignment}\n"
        
        if self.superseded_by:
            md += f"\n**Superseded by**: {self.superseded_by}\n"
            
        return md


class ImplementationAuditTrail:
    """B-MAD Enhanced Implementation Audit Trail System"""
    
    def __init__(self, storage_path: str = "/AI-Intelligence/brain/audit-trails"):
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(parents=True, exist_ok=True)
        
        # In-memory caches
        self.events: Dict[str, AuditEvent] = {}
        self.decisions: Dict[str, DecisionRecord] = {}
        self.event_index: Dict[str, Dict[str, List[str]]] = {
            "by_story": defaultdict(list),
            "by_task": defaultdict(list),
            "by_type": defaultdict(list),
            "by_date": defaultdict(list)
        }
        
        # Session tracking
        self.current_session_id = uuid4().hex
        self.session_start = datetime.utcnow()
        
    def record_event(self, event_type: AuditEventType, description: str,
                    impact: AuditImpact = AuditImpact.MEDIUM,
                    story_id: Optional[str] = None,
                    task_id: Optional[str] = None,
                    **kwargs) -> AuditEvent:
        """
        Record new audit event
        
        Args:
            event_type: Type of event
            description: Human-readable description
            impact: Impact level
            story_id: Associated story ID
            task_id: Associated task ID
            **kwargs: Additional metadata, artifacts, metrics
            
        Returns:
            Created audit event
        """
        event = AuditEvent(
            event_type=event_type,
            description=description,
            impact=impact,
            story_id=story_id,
            task_id=task_id,
            session_id=self.current_session_id,
            agent=kwargs.get('agent', 'Hephaestus-Enhanced')
        )
        
        # Add artifacts if provided
        if 'artifacts' in kwargs:
            for artifact_data in kwargs['artifacts']:
                artifact = AuditArtifact(**artifact_data)
                event.artifacts.append(artifact)
                
        # Add metrics if provided
        if 'metrics' in kwargs:
            for key, value in kwargs['metrics'].items():
                if hasattr(event.metrics, key):
                    setattr(event.metrics, key, value)
                else:
                    event.metrics.custom_metrics[key] = value
                    
        # Add metadata
        event.metadata = kwargs.get('metadata', {})
        event.tags = kwargs.get('tags', [])
        
        # Handle relationships
        if 'parent_event' in kwargs:
            event.parent_event_id = kwargs['parent_event']
        if 'caused_by' in kwargs:
            event.caused_by = kwargs['caused_by'] if isinstance(kwargs['caused_by'], list) else [kwargs['caused_by']]
            
        # Store event
        self.events[event.event_id] = event
        
        # Update indexes
        if story_id:
            self.event_index["by_story"][story_id].append(event.event_id)
        if task_id:
            self.event_index["by_task"][task_id].append(event.event_id)
        self.event_index["by_type"][event_type.value].append(event.event_id)
        self.event_index["by_date"][event.timestamp.date().isoformat()].append(event.event_id)
        
        # Log event
        logger.info(f"Audit event recorded: {event_type.value} - {description}")
        
        # Persist if critical or high impact
        if impact in [AuditImpact.CRITICAL, AuditImpact.HIGH]:
            self._persist_event(event)
            
        return event
    
    def record_decision(self, title: str, context: str, decision: str,
                       rationale: str, confidence: float = 0.85,
                       **kwargs) -> DecisionRecord:
        """
        Record architectural or implementation decision
        
        Args:
            title: Decision title
            context: Why decision was needed
            decision: What was decided
            rationale: Why this decision
            confidence: Confidence score (0-1)
            **kwargs: Additional decision details
            
        Returns:
            Created decision record
        """
        record = DecisionRecord(
            title=title,
            context=context,
            decision=decision,
            rationale=rationale,
            confidence_score=confidence,
            decision_maker=kwargs.get('agent', 'Hephaestus-Enhanced')
        )
        
        # Add optional fields
        if 'alternatives' in kwargs:
            record.alternatives_considered = kwargs['alternatives']
        if 'consequences' in kwargs:
            record.consequences = kwargs['consequences']
        if 'forge_alignment' in kwargs:
            record.forge_alignment = kwargs['forge_alignment']
        else:
            record.forge_alignment = "Maintains systematic development excellence through disciplined decision-making"
            
        # Store decision
        self.decisions[record.decision_id] = record
        
        # Create corresponding audit event
        self.record_event(
            AuditEventType.ARCHITECTURE_DECISION,
            f"Decision recorded: {title}",
            impact=AuditImpact.HIGH,
            metadata={
                "decision_id": record.decision_id,
                "confidence": confidence
            }
        )
        
        # Persist decision
        self._persist_decision(record)
        
        logger.info(f"Decision recorded: {record.decision_id} - {title}")
        
        return record
    
    def track_quality_metrics(self, task_id: str, metrics: Dict[str, float]) -> None:
        """
        Track quality metrics for a task
        
        Args:
            task_id: Task being measured
            metrics: Quality metrics to track
        """
        event = self.record_event(
            AuditEventType.VALIDATION_PERFORMED,
            f"Quality metrics tracked for task {task_id}",
            impact=AuditImpact.MEDIUM,
            task_id=task_id,
            metrics=metrics
        )
        
        # Check quality gates
        forge_compliance = metrics.get('forge_compliance_score', 0)
        if forge_compliance >= 0.95:
            self.record_event(
                AuditEventType.QUALITY_GATE_PASSED,
                f"Forge compliance excellent: {forge_compliance:.0%}",
                impact=AuditImpact.LOW,
                task_id=task_id,
                parent_event=event.event_id
            )
        elif forge_compliance < 0.80:
            self.record_event(
                AuditEventType.QUALITY_GATE_FAILED,
                f"Forge compliance below threshold: {forge_compliance:.0%}",
                impact=AuditImpact.HIGH,
                task_id=task_id,
                parent_event=event.event_id
            )
    
    def track_artifact_operation(self, artifact_path: str, operation: str,
                               artifact_type: str = "code",
                               task_id: Optional[str] = None,
                               **metadata) -> None:
        """
        Track file/artifact operations
        
        Args:
            artifact_path: Path to artifact
            operation: Operation performed (created, modified, deleted, validated)
            artifact_type: Type of artifact
            task_id: Associated task
            **metadata: Additional metadata
        """
        artifact = AuditArtifact(
            artifact_id=uuid4().hex[:8],
            artifact_type=artifact_type,
            path=artifact_path,
            operation=operation,
            metadata=metadata
        )
        
        # Try to get file size
        try:
            path = Path(artifact_path)
            if path.exists():
                artifact.size_bytes = path.stat().st_size
        except:
            pass
            
        self.record_event(
            AuditEventType.IMPLEMENTATION_STARTED if operation == "created" else AuditEventType.IMPLEMENTATION_CHOICE,
            f"Artifact {operation}: {artifact_path}",
            impact=AuditImpact.MEDIUM,
            task_id=task_id,
            artifacts=[asdict(artifact)]
        )
    
    def generate_audit_report(self, story_id: Optional[str] = None,
                            start_date: Optional[datetime] = None,
                            end_date: Optional[datetime] = None) -> Dict[str, Any]:
        """
        Generate comprehensive audit report
        
        Args:
            story_id: Filter by story ID
            start_date: Start date filter
            end_date: End date filter
            
        Returns:
            Audit report with statistics and timeline
        """
        # Filter events
        events_to_analyze = []
        
        if story_id:
            event_ids = self.event_index["by_story"].get(story_id, [])
            events_to_analyze = [self.events[eid] for eid in event_ids]
        else:
            events_to_analyze = list(self.events.values())
            
        # Apply date filters
        if start_date:
            events_to_analyze = [e for e in events_to_analyze if e.timestamp >= start_date]
        if end_date:
            events_to_analyze = [e for e in events_to_analyze if e.timestamp <= end_date]
            
        report = {
            "generated_at": datetime.utcnow().isoformat(),
            "filter_criteria": {
                "story_id": story_id,
                "start_date": start_date.isoformat() if start_date else None,
                "end_date": end_date.isoformat() if end_date else None
            },
            "summary": {
                "total_events": len(events_to_analyze),
                "total_decisions": len([e for e in events_to_analyze if e.event_type == AuditEventType.ARCHITECTURE_DECISION]),
                "critical_events": len([e for e in events_to_analyze if e.impact == AuditImpact.CRITICAL]),
                "errors_encountered": len([e for e in events_to_analyze if e.event_type == AuditEventType.ERROR_ENCOUNTERED]),
                "quality_gates_passed": len([e for e in events_to_analyze if e.event_type == AuditEventType.QUALITY_GATE_PASSED]),
                "quality_gates_failed": len([e for e in events_to_analyze if e.event_type == AuditEventType.QUALITY_GATE_FAILED])
            },
            "timeline": [],
            "metrics_evolution": {},
            "decision_log": [],
            "quality_trend": []
        }
        
        # Build timeline
        for event in sorted(events_to_analyze, key=lambda e: e.timestamp):
            timeline_entry = {
                "timestamp": event.timestamp.isoformat(),
                "event_type": event.event_type.value,
                "description": event.description,
                "impact": event.impact.value,
                "task_id": event.task_id,
                "artifacts": len(event.artifacts)
            }
            report["timeline"].append(timeline_entry)
            
        # Track metrics evolution
        metric_series = defaultdict(list)
        for event in sorted(events_to_analyze, key=lambda e: e.timestamp):
            if event.metrics.forge_compliance_score is not None:
                metric_series["forge_compliance"].append({
                    "timestamp": event.timestamp.isoformat(),
                    "value": event.metrics.forge_compliance_score
                })
            if event.metrics.test_coverage is not None:
                metric_series["test_coverage"].append({
                    "timestamp": event.timestamp.isoformat(),
                    "value": event.metrics.test_coverage
                })
                
        report["metrics_evolution"] = dict(metric_series)
        
        # Include decisions
        for event in events_to_analyze:
            if event.event_type == AuditEventType.ARCHITECTURE_DECISION:
                decision_id = event.metadata.get("decision_id")
                if decision_id and decision_id in self.decisions:
                    decision = self.decisions[decision_id]
                    report["decision_log"].append({
                        "decision_id": decision.decision_id,
                        "title": decision.title,
                        "confidence": decision.confidence_score,
                        "timestamp": decision.timestamp.isoformat(),
                        "status": decision.status
                    })
                    
        return report
    
    def generate_implementation_summary(self, story_id: str) -> str:
        """
        Generate human-readable implementation summary
        
        Args:
            story_id: Story to summarize
            
        Returns:
            Markdown-formatted summary
        """
        events = [self.events[eid] for eid in self.event_index["by_story"].get(story_id, [])]
        
        if not events:
            return f"No implementation events found for story {story_id}"
            
        # Sort events chronologically
        events.sort(key=lambda e: e.timestamp)
        
        summary = f"# Implementation Summary: {story_id}\n\n"
        summary += f"**Session**: {self.current_session_id}\n"
        summary += f"**Duration**: {events[-1].timestamp - events[0].timestamp}\n"
        summary += f"**Total Events**: {len(events)}\n\n"
        
        # Key milestones
        summary += "## Key Milestones\n\n"
        milestones = [
            e for e in events 
            if e.impact in [AuditImpact.CRITICAL, AuditImpact.HIGH]
        ]
        
        for milestone in milestones:
            summary += f"- **{milestone.timestamp.strftime('%Y-%m-%d %H:%M')}**: "
            summary += f"{milestone.description} ({milestone.event_type.value})\n"
            
        # Decisions made
        decisions = [
            e for e in events 
            if e.event_type == AuditEventType.ARCHITECTURE_DECISION
        ]
        
        if decisions:
            summary += "\n## Decisions Made\n\n"
            for decision_event in decisions:
                decision_id = decision_event.metadata.get("decision_id")
                if decision_id and decision_id in self.decisions:
                    decision = self.decisions[decision_id]
                    summary += f"### {decision.decision_id}: {decision.title}\n"
                    summary += f"**Confidence**: {decision.confidence_score:.0%}\n"
                    summary += f"**Decision**: {decision.decision}\n\n"
                    
        # Quality metrics
        summary += "## Quality Metrics\n\n"
        latest_metrics = {}
        for event in reversed(events):
            if event.metrics.forge_compliance_score is not None:
                latest_metrics["Forge Compliance"] = f"{event.metrics.forge_compliance_score:.0%}"
            if event.metrics.test_coverage is not None:
                latest_metrics["Test Coverage"] = f"{event.metrics.test_coverage:.0%}"
            if event.metrics.code_quality_score is not None:
                latest_metrics["Code Quality"] = f"{event.metrics.code_quality_score:.0%}"
            if latest_metrics and len(latest_metrics) >= 3:
                break
                
        for metric, value in latest_metrics.items():
            summary += f"- **{metric}**: {value}\n"
            
        # Artifacts created
        all_artifacts = []
        for event in events:
            all_artifacts.extend(event.artifacts)
            
        if all_artifacts:
            summary += f"\n## Artifacts ({len(all_artifacts)} total)\n\n"
            by_type = defaultdict(list)
            for artifact in all_artifacts:
                by_type[artifact.artifact_type].append(artifact)
                
            for artifact_type, artifacts in by_type.items():
                summary += f"### {artifact_type.title()} ({len(artifacts)})\n"
                for artifact in artifacts[:5]:  # Show first 5
                    summary += f"- {artifact.path} ({artifact.operation})\n"
                if len(artifacts) > 5:
                    summary += f"- ... and {len(artifacts) - 5} more\n"
                summary += "\n"
                
        return summary
    
    def _persist_event(self, event: AuditEvent) -> None:
        """Persist event to storage"""
        event_file = self.storage_path / f"events/{event.timestamp.strftime('%Y-%m-%d')}/{event.event_id}.json"
        event_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(event_file, 'w') as f:
            json.dump(event.to_dict(), f, indent=2)
            
    def _persist_decision(self, decision: DecisionRecord) -> None:
        """Persist decision to storage"""
        decision_file = self.storage_path / f"decisions/{decision.decision_id}.md"
        decision_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(decision_file, 'w') as f:
            f.write(decision.to_markdown())
            
    def export_session_log(self) -> Path:
        """Export current session audit log"""
        session_events = [
            e for e in self.events.values() 
            if e.session_id == self.current_session_id
        ]
        
        session_file = self.storage_path / f"sessions/{self.current_session_id}.yaml"
        session_file.parent.mkdir(parents=True, exist_ok=True)
        
        session_data = {
            "session_id": self.current_session_id,
            "start_time": self.session_start.isoformat(),
            "end_time": datetime.utcnow().isoformat(),
            "event_count": len(session_events),
            "events": [e.to_dict() for e in sorted(session_events, key=lambda e: e.timestamp)]
        }
        
        with open(session_file, 'w') as f:
            yaml.dump(session_data, f, default_flow_style=False)
            
        logger.info(f"Session log exported to {session_file}")
        return session_file


# Integration with task breakdown system
class AuditedTaskExecution:
    """Wrapper for task execution with full audit trail"""
    
    def __init__(self, audit_trail: ImplementationAuditTrail):
        self.audit_trail = audit_trail
        
    def execute_task_with_audit(self, task_id: str, task_executor, **kwargs) -> Any:
        """
        Execute task with comprehensive audit trail
        
        Args:
            task_id: Task to execute
            task_executor: Function to execute task
            **kwargs: Arguments for task executor
            
        Returns:
            Task execution result
        """
        # Record start
        start_event = self.audit_trail.record_event(
            AuditEventType.TASK_STARTED,
            f"Task {task_id} execution started",
            task_id=task_id,
            metadata={"executor_args": list(kwargs.keys())}
        )
        
        start_time = datetime.utcnow()
        result = None
        error = None
        
        try:
            # Execute task
            result = task_executor(**kwargs)
            
            # Record completion
            end_time = datetime.utcnow()
            duration = (end_time - start_time).total_seconds()
            
            self.audit_trail.record_event(
                AuditEventType.TASK_COMPLETED,
                f"Task {task_id} completed successfully",
                task_id=task_id,
                parent_event=start_event.event_id,
                metadata={
                    "duration_seconds": duration,
                    "result_type": type(result).__name__
                }
            )
            
        except Exception as e:
            # Record error
            error = e
            self.audit_trail.record_event(
                AuditEventType.ERROR_ENCOUNTERED,
                f"Task {task_id} failed: {str(e)}",
                impact=AuditImpact.HIGH,
                task_id=task_id,
                parent_event=start_event.event_id,
                metadata={
                    "error_type": type(e).__name__,
                    "error_message": str(e)
                }
            )
            raise
            
        finally:
            # Always track metrics if available
            if 'metrics' in kwargs:
                self.audit_trail.track_quality_metrics(task_id, kwargs['metrics'])
                
        return result


if __name__ == "__main__":
    # Example usage
    audit_trail = ImplementationAuditTrail()
    
    # Record implementation start
    audit_trail.record_event(
        AuditEventType.IMPLEMENTATION_STARTED,
        "Beginning B-MAD task breakdown enhancement",
        impact=AuditImpact.HIGH,
        story_id="AAI-STORY-20250805-BMAD-001"
    )
    
    # Record a decision
    decision = audit_trail.record_decision(
        title="Use Hierarchical Task Model",
        context="Need to support multi-level task decomposition",
        decision="Implement recursive task structure with parent-child relationships",
        rationale="Enables accurate representation of complex stories and natural work breakdown",
        confidence=0.92,
        alternatives=[
            "Flat task list with tags",
            "Two-level structure only"
        ],
        consequences=[
            "More complex data model",
            "Better traceability",
            "Natural aggregation of metrics"
        ]
    )
    
    # Generate summary
    summary = audit_trail.generate_implementation_summary("AAI-STORY-20250805-BMAD-001")
    print(summary)