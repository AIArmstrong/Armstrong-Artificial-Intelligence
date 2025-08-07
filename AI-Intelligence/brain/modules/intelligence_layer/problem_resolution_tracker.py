#!/usr/bin/env python3
"""
Mathematical Problem Resolution Tracker
Provides quantitative assessment of problem resolution progress with component weighting,
progress calculation, and forecasting capabilities.
"""

import json
import yaml
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from pathlib import Path
from dataclasses import dataclass, asdict
import math

@dataclass
class ProblemComponent:
    """Individual problem component with tracking data."""
    component_id: str
    name: str
    weight: float
    current_status: float  # 0.0 to 1.0
    target_status: float   # 0.0 to 1.0
    last_updated: str
    evidence: List[str]
    blockers: List[str]
    completion_criteria: List[str]

@dataclass
class ResolutionForecast:
    """Forecast data for problem resolution."""
    current_completion: float
    target_completion: float
    estimated_completion_date: str
    confidence_interval: Tuple[float, float]
    velocity: float  # Progress per day
    remaining_effort: float

class ProblemResolutionTracker:
    """
    Mathematical problem resolution tracking with component weighting and forecasting.
    
    Features:
    - Component-based problem decomposition with weighted importance
    - Progress calculation with confidence intervals
    - Velocity tracking and completion forecasting  
    - Evidence-based completion validation
    - Integration with Roman validation system
    """
    
    def __init__(self, config_path: Optional[str] = None):
        """Initialize the problem resolution tracker."""
        self.config = self._load_config(config_path) 
        self.problems: Dict[str, Dict] = {}
        
        # Default task management problem components from session context
        self._initialize_task_management_problem()
    
    def _load_config(self, config_path: Optional[str] = None) -> Dict:
        """Load configuration for problem tracking."""
        default_config = {
            "confidence_threshold": 0.70,
            "velocity_window_days": 7,
            "forecast_horizon_days": 30,
            "min_component_weight": 0.05,
            "validation_evidence_required": 2,
            "progress_update_frequency": "daily"
        }
        
        if config_path and Path(config_path).exists():
            with open(config_path, 'r') as f:
                user_config = yaml.safe_load(f)
                default_config.update(user_config)
        
        return default_config
    
    def _initialize_task_management_problem(self):
        """Initialize the task management problem from session context."""
        task_mgmt_components = [
            ProblemComponent(
                component_id="session_memory",
                name="Cross-session memory preservation",
                weight=0.20,
                current_status=0.30,
                target_status=0.85,
                last_updated=datetime.now().isoformat(),
                evidence=["Roman v3.0 conversation-state.json integration"],
                blockers=["Context signature integration needed"],
                completion_criteria=[
                    "Context signatures track session continuity",
                    "Historical patterns automatically applied",
                    "Session gaps detected and documented"
                ]
            ),
            ProblemComponent(
                component_id="gap_detection",
                name="Automated session gap detection",
                weight=0.25,
                current_status=0.10,
                target_status=0.80,
                last_updated=datetime.now().isoformat(),
                evidence=["Gap identified in previous session summary"],
                blockers=["Need /log analyze-session implementation"],
                completion_criteria=[
                    "Automatic gap detection on session start",
                    "Missing context identification",
                    "Background task generation from gaps"
                ]
            ),
            ProblemComponent(
                component_id="background_processing",
                name="Background task processing capability",
                weight=0.15,
                current_status=0.20,
                target_status=0.70,
                last_updated=datetime.now().isoformat(),
                evidence=["CTR system integration planned"],
                blockers=["CTR system architecture needs design"],
                completion_criteria=[
                    "Tasks queue automatically from identified issues",
                    "Background processing doesn't interrupt workflow",
                    "User can review and approve background work"
                ]
            ),
            ProblemComponent(
                component_id="task_completion_verification",
                name="Systematic task completion verification",
                weight=0.25,
                current_status=0.75,
                target_status=0.95,
                last_updated=datetime.now().isoformat(),
                evidence=[
                    "YAML learning system captures completion patterns",
                    "Problem echo tracking identifies verification failures",
                    "Roman validation gates prevent false completion"
                ],
                blockers=["Need automated file system verification"],
                completion_criteria=[
                    "100% accuracy in task completion detection",
                    "Zero false positives in task status",
                    "Automatic evidence collection for completion"
                ]
            ),
            ProblemComponent(
                component_id="workflow_continuity",
                name="Seamless workflow continuation",
                weight=0.15,
                current_status=0.60,
                target_status=0.90,
                last_updated=datetime.now().isoformat(),
                evidence=[
                    "Roman v3.0 Creative Determinism maintains workflow context",
                    "YAML learning system provides pattern continuity"
                ],
                blockers=["Integration between systems needs optimization"],
                completion_criteria=[
                    "Context preserved across all interactions",
                    "Minimal workflow interruption for documentation",
                    "Automatic workflow adaptation based on patterns"
                ]
            )
        ]
        
        self.problems["task_management"] = {
            "problem_id": "task_management",
            "name": "Task Management System Enhancement",
            "created": datetime.now().isoformat(),
            "target_completion": "2025-08-15T00:00:00Z",
            "components": {comp.component_id: asdict(comp) for comp in task_mgmt_components},
            "history": [],
            "current_phase": "implementation"
        }
    
    def calculate_problem_progress(self, problem_id: str) -> Dict:
        """Calculate comprehensive progress metrics for a problem."""
        if problem_id not in self.problems:
            raise ValueError(f"Problem {problem_id} not found")
        
        problem = self.problems[problem_id]
        components = problem["components"]
        
        # Calculate weighted progress
        total_weighted_current = 0.0
        total_weighted_target = 0.0
        total_weight = 0.0
        
        component_progress = {}
        
        for comp_id, comp_data in components.items():
            weight = comp_data["weight"]
            current = comp_data["current_status"]
            target = comp_data["target_status"]
            
            total_weighted_current += current * weight
            total_weighted_target += target * weight
            total_weight += weight
            
            # Individual component progress
            component_progress[comp_id] = {
                "progress_to_target": current / target if target > 0 else 1.0,
                "absolute_progress": current,
                "remaining_effort": max(0, target - current),
                "weight_contribution": weight,
                "status": self._categorize_component_status(current, target)
            }
        
        # Overall progress calculations
        current_completion = total_weighted_current / total_weight if total_weight > 0 else 0.0
        target_completion = total_weighted_target / total_weight if total_weight > 0 else 1.0
        overall_progress = current_completion / target_completion if target_completion > 0 else 1.0
        
        # Progress improvement since last calculation
        progress_delta = self._calculate_progress_delta(problem_id, current_completion)
        
        # Completion forecast
        forecast = self._generate_completion_forecast(problem_id, current_completion, target_completion)
        
        return {
            "problem_id": problem_id,
            "timestamp": datetime.now().isoformat(),
            "overall_metrics": {
                "current_completion_percentage": current_completion * 100,
                "target_completion_percentage": target_completion * 100,
                "progress_to_target_percentage": overall_progress * 100,
                "progress_delta": progress_delta,
                "remaining_effort": max(0, target_completion - current_completion)
            },
            "component_breakdown": component_progress,
            "forecast": asdict(forecast),
            "confidence_score": self._calculate_confidence_score(components),
            "status_summary": self._generate_status_summary(component_progress)
        }
    
    def _categorize_component_status(self, current: float, target: float) -> str:
        """Categorize component status based on progress."""
        if target == 0:
            return "not_applicable"
        
        progress_ratio = current / target
        
        if progress_ratio >= 0.95:
            return "completed"
        elif progress_ratio >= 0.75:
            return "nearly_complete"
        elif progress_ratio >= 0.50:
            return "in_progress"
        elif progress_ratio >= 0.25:
            return "started"
        else:
            return "blocked_or_minimal"
    
    def _calculate_progress_delta(self, problem_id: str, current_completion: float) -> float:
        """Calculate progress change since last measurement."""
        problem = self.problems[problem_id]
        history = problem.get("history", [])
        
        if not history:
            return 0.0
        
        # Get most recent historical completion
        last_completion = history[-1].get("overall_metrics", {}).get("current_completion_percentage", 0) / 100
        return current_completion - last_completion
    
    def _generate_completion_forecast(self, 
                                    problem_id: str, 
                                    current_completion: float,
                                    target_completion: float) -> ResolutionForecast:
        """Generate completion forecast based on historical velocity."""
        problem = self.problems[problem_id]
        history = problem.get("history", [])
        
        # Calculate velocity from recent history
        velocity = self._calculate_velocity(history)
        
        # Estimate completion date
        remaining_progress = target_completion - current_completion
        if velocity > 0:
            days_to_completion = remaining_progress / velocity
            estimated_completion = datetime.now() + timedelta(days=days_to_completion)
        else:
            # Use target date if no velocity data
            target_date = problem.get("target_completion", datetime.now().isoformat())
            estimated_completion = datetime.fromisoformat(target_date.replace('Z', '+00:00')).replace(tzinfo=None)
        
        # Calculate confidence interval
        confidence_lower = max(0.0, current_completion + (remaining_progress * 0.7))
        confidence_upper = min(1.0, current_completion + (remaining_progress * 1.3))
        
        return ResolutionForecast(
            current_completion=current_completion,
            target_completion=target_completion,
            estimated_completion_date=estimated_completion.isoformat(),
            confidence_interval=(confidence_lower, confidence_upper),
            velocity=velocity,
            remaining_effort=remaining_progress
        )
    
    def _calculate_velocity(self, history: List[Dict]) -> float:
        """Calculate progress velocity from historical data."""
        if len(history) < 2:
            return 0.05  # Default conservative velocity
        
        # Use recent history for velocity calculation
        window_days = self.config["velocity_window_days"]
        recent_history = history[-min(len(history), window_days):]
        
        if len(recent_history) < 2:
            return 0.05
        
        # Calculate average daily progress
        first_entry = recent_history[0]
        last_entry = recent_history[-1]
        
        first_completion = first_entry.get("overall_metrics", {}).get("current_completion_percentage", 0) / 100
        last_completion = last_entry.get("overall_metrics", {}).get("current_completion_percentage", 0) / 100
        
        first_date = datetime.fromisoformat(first_entry["timestamp"])
        last_date = datetime.fromisoformat(last_entry["timestamp"])
        
        days_elapsed = (last_date - first_date).days
        if days_elapsed > 0:
            velocity = (last_completion - first_completion) / days_elapsed
            return max(0.01, velocity)  # Minimum positive velocity
        
        return 0.05
    
    def _calculate_confidence_score(self, components: Dict) -> float:
        """Calculate confidence score based on component evidence and blockers."""
        total_confidence = 0.0
        total_weight = 0.0
        
        for comp_data in components.values():
            weight = comp_data["weight"]
            evidence_count = len(comp_data.get("evidence", []))
            blocker_count = len(comp_data.get("blockers", []))
            
            # Evidence-based confidence
            evidence_confidence = min(1.0, evidence_count / self.config["validation_evidence_required"])
            
            # Blocker penalty
            blocker_penalty = max(0.0, 1.0 - (blocker_count * 0.2))
            
            component_confidence = evidence_confidence * blocker_penalty
            
            total_confidence += component_confidence * weight
            total_weight += weight
        
        return total_confidence / total_weight if total_weight > 0 else 0.5
    
    def _generate_status_summary(self, component_progress: Dict) -> Dict:
        """Generate human-readable status summary."""
        status_counts = {}
        high_priority_issues = []
        
        for comp_id, progress in component_progress.items():
            status = progress["status"]
            status_counts[status] = status_counts.get(status, 0) + 1
            
            # Identify high-priority issues
            if status in ["blocked_or_minimal", "started"] and progress["weight_contribution"] > 0.15:
                high_priority_issues.append(comp_id)
        
        return {
            "status_distribution": status_counts,
            "high_priority_components": high_priority_issues,
            "overall_health": self._assess_overall_health(status_counts),
            "next_actions": self._suggest_next_actions(component_progress)
        }
    
    def _assess_overall_health(self, status_counts: Dict) -> str:
        """Assess overall problem resolution health."""
        total_components = sum(status_counts.values())
        
        if total_components == 0:
            return "unknown"
        
        completed_ratio = status_counts.get("completed", 0) / total_components
        blocked_ratio = status_counts.get("blocked_or_minimal", 0) / total_components
        
        if completed_ratio >= 0.8:
            return "excellent"
        elif completed_ratio >= 0.6 and blocked_ratio <= 0.2:
            return "good"
        elif completed_ratio >= 0.4 and blocked_ratio <= 0.3:
            return "fair"
        elif blocked_ratio >= 0.5:
            return "critical"
        else:
            return "needs_attention"
    
    def _suggest_next_actions(self, component_progress: Dict) -> List[str]:
        """Suggest next actions based on component progress."""
        suggestions = []
        
        # Find highest-weight blocked components
        blocked_components = [
            (comp_id, progress) for comp_id, progress in component_progress.items()
            if progress["status"] in ["blocked_or_minimal", "started"]
        ]
        
        # Sort by weight contribution
        blocked_components.sort(key=lambda x: x[1]["weight_contribution"], reverse=True)
        
        for comp_id, progress in blocked_components[:3]:  # Top 3 blockers
            suggestions.append(f"Focus on {comp_id} (weight: {progress['weight_contribution']:.2f})")
        
        # Add general suggestions based on overall progress
        if len(blocked_components) > len(component_progress) * 0.5:
            suggestions.append("Consider breaking down blocked components into smaller tasks")
        
        return suggestions
    
    def update_component_progress(self, 
                                problem_id: str,
                                component_id: str,
                                new_status: float,
                                evidence: Optional[List[str]] = None,
                                blockers: Optional[List[str]] = None) -> None:
        """Update progress for a specific component."""
        if problem_id not in self.problems:
            raise ValueError(f"Problem {problem_id} not found")
        
        if component_id not in self.problems[problem_id]["components"]:
            raise ValueError(f"Component {component_id} not found in problem {problem_id}")
        
        component = self.problems[problem_id]["components"][component_id]
        
        # Update component data
        component["current_status"] = max(0.0, min(1.0, new_status))
        component["last_updated"] = datetime.now().isoformat()
        
        if evidence:
            component["evidence"] = evidence
        
        if blockers is not None:
            component["blockers"] = blockers
        
        # Record progress snapshot
        progress_snapshot = self.calculate_problem_progress(problem_id)
        self.problems[problem_id]["history"].append(progress_snapshot)
    
    def export_progress_report(self, problem_id: str, output_path: str) -> None:
        """Export comprehensive progress report."""
        if problem_id not in self.problems:
            raise ValueError(f"Problem {problem_id} not found")
        
        progress = self.calculate_problem_progress(problem_id)
        problem_data = self.problems[problem_id]
        
        report = {
            "report_metadata": {
                "generated": datetime.now().isoformat(),
                "problem_id": problem_id,
                "tracker_version": "1.0"
            },
            "problem_overview": {
                "name": problem_data["name"],
                "created": problem_data["created"],
                "target_completion": problem_data["target_completion"],
                "current_phase": problem_data["current_phase"]
            },
            "progress_analysis": progress,
            "component_details": problem_data["components"],
            "historical_progress": problem_data["history"][-10:]  # Last 10 snapshots
        }
        
        with open(output_path, 'w') as f:
            yaml.dump(report, f, default_flow_style=False)
    
    def get_dashboard_data(self, problem_id: str) -> Dict:
        """Get formatted data for dashboard display."""
        progress = self.calculate_problem_progress(problem_id)
        
        return {
            "title": self.problems[problem_id]["name"],
            "current_completion": f"{progress['overall_metrics']['current_completion_percentage']:.1f}%",
            "target_completion": f"{progress['overall_metrics']['target_completion_percentage']:.1f}%",
            "progress_to_target": f"{progress['overall_metrics']['progress_to_target_percentage']:.1f}%",
            "estimated_completion": progress['forecast']['estimated_completion_date'][:10],  # Date only
            "confidence": f"{progress['confidence_score']:.2f}",
            "status": progress['status_summary']['overall_health'],
            "next_actions": progress['status_summary']['next_actions'][:2],  # Top 2 actions
            "component_summary": {
                comp_id: {
                    "status": comp_data["status"],
                    "progress": f"{comp_data['absolute_progress']*100:.0f}%"
                }
                for comp_id, comp_data in progress['component_breakdown'].items()
            }
        }


def main():
    """Example usage of the Problem Resolution Tracker."""
    
    # Initialize tracker
    tracker = ProblemResolutionTracker()
    
    # Calculate current progress
    progress = tracker.calculate_problem_progress("task_management")
    
    print("Task Management Problem Resolution Progress:")
    print(f"Current Completion: {progress['overall_metrics']['current_completion_percentage']:.1f}%")
    print(f"Target Completion: {progress['overall_metrics']['target_completion_percentage']:.1f}%")
    print(f"Progress to Target: {progress['overall_metrics']['progress_to_target_percentage']:.1f}%")
    print(f"Estimated Completion: {progress['forecast']['estimated_completion_date'][:10]}")
    print(f"Confidence Score: {progress['confidence_score']:.2f}")
    
    print("\nComponent Breakdown:")
    for comp_id, comp_data in progress['component_breakdown'].items():
        print(f"  {comp_id}: {comp_data['status']} ({comp_data['absolute_progress']*100:.0f}%)")
    
    # Update a component
    tracker.update_component_progress(
        "task_management",
        "session_memory", 
        0.45,  # Improved from 0.30
        evidence=["YAML learning system implemented", "Context signature generator created"],
        blockers=["Need integration with log command"]
    )
    
    print("\nAfter update:")
    updated_progress = tracker.calculate_problem_progress("task_management")
    print(f"New Completion: {updated_progress['overall_metrics']['current_completion_percentage']:.1f}%")


if __name__ == "__main__":
    main()