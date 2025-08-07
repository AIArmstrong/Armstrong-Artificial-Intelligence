#!/usr/bin/env python3
"""
Story File Integration Module - B-MAD Enhanced Forge Standards

This module provides bidirectional synchronization between AAI Story Files
and the CTR (Central Task Repository) system, following B-MAD methodology
and forge excellence standards.

Following CLAUDE.md Section 2: Modular Architecture & Section 4: Task Management
Implements Hephaestus Forge Standards with systematic development excellence.

Created: 2025-08-05
Author: Hephaestus - B-MAD Enhanced Divine Forge
"""

import json
import yaml
import hashlib
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, field, asdict
from enum import Enum
import re
import asyncio
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import CTR sync module
try:
    from ctr_todoist_sync import SyncTask, CTRTodoistSync
except ImportError:
    import sys
    sys.path.append(str(Path(__file__).parent.parent))
    from ctr_todoist_sync import SyncTask, CTRTodoistSync


class StoryStatus(Enum):
    """Story lifecycle states following B-MAD methodology."""
    DRAFT = "draft"
    APPROVED = "approved"
    IN_PROGRESS = "in_progress"
    DONE = "done"


@dataclass
class ForgeBlueprint:
    """
    B-MAD Enhanced blueprint for story implementation.
    
    Attributes:
        story_id: Unique story identifier
        architecture_pattern: Implementation pattern to follow
        modules: List of module definitions
        integration_points: External system integrations
        validation_gates: Quality checkpoints
        forge_compliance_score: Overall B-MAD compliance metric
    """
    story_id: str
    architecture_pattern: str
    modules: List[Dict[str, Any]] = field(default_factory=list)
    integration_points: Dict[str, Any] = field(default_factory=dict)
    validation_gates: Dict[str, List[str]] = field(default_factory=dict)
    forge_compliance_score: float = 0.0


@dataclass
class AAIStoryFile:
    """
    AAI Story File representation with B-MAD forge standards.
    
    Follows the template structure defined in aai-story-template.md
    with full CTR integration capabilities.
    """
    # Metadata
    story_id: str
    epic: str
    title: str
    status: StoryStatus
    forge_blueprint_version: str = "1.0"
    ctr_task_id: Optional[str] = None
    todoist_id: Optional[str] = None
    created_date: str = ""
    approved_date: Optional[str] = None
    started_date: Optional[str] = None
    completed_date: Optional[str] = None
    forge_compliance_score: float = 0.0
    
    # Story content
    overview: Dict[str, str] = field(default_factory=dict)
    divine_alignment: Dict[str, str] = field(default_factory=dict)
    functional_requirements: List[Dict[str, Any]] = field(default_factory=list)
    technical_architecture: ForgeBlueprint = None
    task_breakdown: List[Dict[str, Any]] = field(default_factory=list)
    implementation_context: Dict[str, Any] = field(default_factory=dict)
    dev_agent_record: Dict[str, Any] = field(default_factory=dict)
    
    def __post_init__(self):
        """Initialize computed fields and defaults."""
        if not self.created_date:
            self.created_date = datetime.now(timezone.utc).isoformat()
        
        if not self.technical_architecture:
            self.technical_architecture = ForgeBlueprint(
                story_id=self.story_id,
                architecture_pattern="domain-driven"
            )
        
        # Auto-generate CTR task ID if not provided
        if not self.ctr_task_id:
            self.ctr_task_id = self._generate_ctr_id()
    
    def _generate_ctr_id(self) -> str:
        """Generate CTR-compatible task ID from story ID."""
        return hashlib.md5(self.story_id.encode()).hexdigest()[:8]
    
    def calculate_forge_compliance(self) -> float:
        """
        Calculate B-MAD forge standards compliance score.
        
        Returns:
            float: Compliance score between 0.0 and 1.0
        """
        compliance_checks = {
            "has_acceptance_criteria": self._check_acceptance_criteria(),
            "has_error_handling": self._check_error_handling(),
            "has_task_breakdown": len(self.task_breakdown) > 0,
            "has_architecture": self.technical_architecture is not None,
            "has_divine_alignment": bool(self.divine_alignment),
            "has_dev_record": bool(self.dev_agent_record),
            "follows_naming": self._check_naming_standards(),
            "has_validation_gates": bool(self.technical_architecture.validation_gates)
        }
        
        passed_checks = sum(1 for check in compliance_checks.values() if check)
        self.forge_compliance_score = passed_checks / len(compliance_checks)
        return self.forge_compliance_score
    
    def _check_acceptance_criteria(self) -> bool:
        """Verify all requirements have acceptance criteria."""
        if not self.functional_requirements:
            return False
        
        for req in self.functional_requirements:
            if "acceptance_criteria" not in req or not req["acceptance_criteria"]:
                return False
        return True
    
    def _check_error_handling(self) -> bool:
        """Check if error handling is specified in architecture."""
        if not self.technical_architecture:
            return False
        
        for module in self.technical_architecture.modules:
            forge_standards = module.get("forge_standards", {})
            if forge_standards.get("error_handling") != "comprehensive":
                return False
        return True
    
    def _check_naming_standards(self) -> bool:
        """Verify story ID follows AAI naming convention."""
        pattern = r"^AAI-STORY-\d{8}-[A-Z]+-\d{3}$"
        return bool(re.match(pattern, self.story_id))
    
    def to_ctr_format(self) -> SyncTask:
        """
        Convert story to CTR-compatible task format.
        
        Returns:
            SyncTask: Task object ready for CTR synchronization
        """
        # Generate comprehensive description
        description_parts = [
            f"Epic: {self.epic}",
            f"Story: {self.overview.get('i_want', '')}",
            f"Value: {self.overview.get('so_that', '')}",
            f"Forge Compliance: {self.forge_compliance_score:.2%}"
        ]
        
        if self.divine_alignment:
            description_parts.append(
                f"Divine Goal: {self.divine_alignment.get('transcendence_goal', '')}"
            )
        
        description = "\n".join(description_parts)
        
        # Map story status to CTR status
        status_map = {
            StoryStatus.DRAFT: "pending",
            StoryStatus.APPROVED: "pending",
            StoryStatus.IN_PROGRESS: "in_progress",
            StoryStatus.DONE: "completed"
        }
        
        # Determine priority based on epic and compliance
        priority = self._calculate_priority()
        
        # Extract task count for progress tracking
        total_tasks = len(self.task_breakdown)
        completed_tasks = sum(
            1 for task in self.task_breakdown 
            if task.get("ctr_status") == "completed"
        )
        
        if total_tasks > 0:
            description += f"\n\nProgress: {completed_tasks}/{total_tasks} tasks"
        
        # Build comprehensive tags
        tags = [
            "story",
            f"epic-{self.epic.lower().replace(' ', '-')}",
            f"forge-v{self.forge_blueprint_version}",
            f"status-{self.status.value}"
        ]
        
        # Add architecture pattern as tag
        if self.technical_architecture:
            pattern = self.technical_architecture.architecture_pattern
            tags.append(f"arch-{pattern.lower().replace(' ', '-')}")
        
        return SyncTask(
            id=self.ctr_task_id,
            title=f"[STORY] {self.title}",
            description=description,
            status=status_map[self.status],
            priority=priority,
            created_date=self.created_date,
            completed_date=self.completed_date,
            tags=tags,
            references=[f"Story File: {self.story_id}"],
            project="AAI Stories"
        )
    
    def _calculate_priority(self) -> str:
        """Calculate story priority based on various factors."""
        # High compliance and approved/in_progress = critical/high
        if self.forge_compliance_score >= 0.95:
            if self.status in [StoryStatus.APPROVED, StoryStatus.IN_PROGRESS]:
                return "critical"
            return "high"
        elif self.forge_compliance_score >= 0.80:
            return "medium"
        else:
            return "low"
    
    def expand_to_ctr_tasks(self) -> List[SyncTask]:
        """
        Expand story into individual CTR tasks for detailed tracking.
        
        Returns:
            List[SyncTask]: Individual tasks from story breakdown
        """
        tasks = []
        
        for task_def in self.task_breakdown:
            task_id = f"{self.ctr_task_id}-{task_def.get('id', 'UNKNOWN')}"
            
            # Build task description with context
            desc_parts = [
                f"Story: {self.title}",
                f"Phase: {task_def.get('phase', 'Unknown')}",
                f"Dependencies: {', '.join(task_def.get('dependencies', []))}",
                f"Estimated Hours: {task_def.get('estimated_hours', 'TBD')}"
            ]
            
            if task_def.get("forge_standards"):
                desc_parts.append(f"Forge Standards: {task_def['forge_standards']}")
            
            if task_def.get("acceptance_criteria"):
                desc_parts.append(f"Acceptance: {task_def['acceptance_criteria']}")
            
            description = "\n".join(desc_parts)
            
            # Map task status
            task_status = task_def.get("ctr_status", "pending")
            
            task = SyncTask(
                id=hashlib.md5(task_id.encode()).hexdigest()[:8],
                title=task_def.get("description", "Unknown Task"),
                description=description,
                status=task_status,
                priority=self._calculate_priority(),
                created_date=self.created_date,
                tags=[
                    f"story-{self.story_id}",
                    f"task-{task_def.get('id', 'unknown')}",
                    f"phase-{task_def.get('phase', 'unknown').lower()}"
                ],
                references=[f"Story: {self.story_id}", f"Task: {task_def.get('id')}"]
            )
            
            tasks.append(task)
        
        return tasks


class StoryFileManager:
    """
    Manager for AAI Story Files with CTR integration.
    
    Handles story lifecycle, file persistence, and bidirectional
    synchronization with CTR/Todoist systems.
    """
    
    def __init__(self, stories_dir: str = "/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/stories"):
        self.stories_dir = Path(stories_dir)
        self.stories_dir.mkdir(parents=True, exist_ok=True)
        self.ctr_sync = CTRTodoistSync()
        
    def create_story(self, story_data: Dict[str, Any]) -> AAIStoryFile:
        """
        Create new story file following B-MAD template.
        
        Args:
            story_data: Dictionary with story information
            
        Returns:
            AAIStoryFile: Created story object
        """
        # Generate story ID if not provided
        if "story_id" not in story_data:
            timestamp = datetime.now().strftime("%Y%m%d")
            epic = story_data.get("epic", "GENERAL").upper().replace(" ", "-")
            
            # Find next available number for this epic
            existing_stories = list(self.stories_dir.glob(f"AAI-STORY-{timestamp}-{epic}-*.md"))
            next_num = len(existing_stories) + 1
            story_data["story_id"] = f"AAI-STORY-{timestamp}-{epic}-{next_num:03d}"
        
        # Create story object
        story = AAIStoryFile(
            story_id=story_data["story_id"],
            epic=story_data.get("epic", "General"),
            title=story_data.get("title", "Untitled Story"),
            status=StoryStatus.DRAFT,
            overview=story_data.get("overview", {}),
            divine_alignment=story_data.get("divine_alignment", {}),
            functional_requirements=story_data.get("functional_requirements", []),
            task_breakdown=story_data.get("task_breakdown", [])
        )
        
        # Calculate initial compliance
        story.calculate_forge_compliance()
        
        # Save to file
        self._save_story_file(story)
        
        # Create CTR task
        self._sync_story_to_ctr(story)
        
        return story
    
    def load_story(self, story_id: str) -> Optional[AAIStoryFile]:
        """
        Load story from file.
        
        Args:
            story_id: Story identifier
            
        Returns:
            AAIStoryFile: Loaded story or None if not found
        """
        story_path = self.stories_dir / f"{story_id}.md"
        if not story_path.exists():
            return None
        
        with open(story_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        # Parse YAML frontmatter and markdown content
        story_data = self._parse_story_file(content)
        
        # Reconstruct story object
        story = AAIStoryFile(**story_data)
        return story
    
    def update_story_status(self, story_id: str, new_status: StoryStatus) -> bool:
        """
        Update story status with lifecycle validation.
        
        Args:
            story_id: Story to update
            new_status: Target status
            
        Returns:
            bool: Success indicator
        """
        story = self.load_story(story_id)
        if not story:
            return False
        
        # Validate status transition
        if not self._validate_status_transition(story, new_status):
            return False
        
        # Update status and timestamps
        old_status = story.status
        story.status = new_status
        
        if new_status == StoryStatus.APPROVED:
            story.approved_date = datetime.now(timezone.utc).isoformat()
        elif new_status == StoryStatus.IN_PROGRESS:
            story.started_date = datetime.now(timezone.utc).isoformat()
        elif new_status == StoryStatus.DONE:
            story.completed_date = datetime.now(timezone.utc).isoformat()
        
        # Recalculate compliance
        story.calculate_forge_compliance()
        
        # Save and sync
        self._save_story_file(story)
        self._sync_story_to_ctr(story)
        
        # Expand tasks if moving to in_progress
        if new_status == StoryStatus.IN_PROGRESS and old_status != StoryStatus.IN_PROGRESS:
            self._expand_story_tasks(story)
        
        return True
    
    def _validate_status_transition(self, story: AAIStoryFile, new_status: StoryStatus) -> bool:
        """
        Validate story can transition to new status.
        
        Checks forge compliance and required fields.
        """
        current_status = story.status
        
        # Define valid transitions
        valid_transitions = {
            StoryStatus.DRAFT: [StoryStatus.APPROVED, StoryStatus.DRAFT],
            StoryStatus.APPROVED: [StoryStatus.IN_PROGRESS, StoryStatus.DRAFT],
            StoryStatus.IN_PROGRESS: [StoryStatus.DONE, StoryStatus.DRAFT],
            StoryStatus.DONE: [StoryStatus.IN_PROGRESS]  # Can reopen
        }
        
        if new_status not in valid_transitions.get(current_status, []):
            return False
        
        # Check specific transition requirements
        if current_status == StoryStatus.DRAFT and new_status == StoryStatus.APPROVED:
            # Must have high forge compliance
            if story.forge_compliance_score < 0.80:
                return False
            # Must have acceptance criteria
            if not story._check_acceptance_criteria():
                return False
        
        elif current_status == StoryStatus.IN_PROGRESS and new_status == StoryStatus.DONE:
            # All tasks must be complete
            incomplete_tasks = [
                task for task in story.task_breakdown
                if task.get("ctr_status") != "completed"
            ]
            if incomplete_tasks:
                return False
            # Must maintain high compliance
            if story.forge_compliance_score < 0.95:
                return False
        
        return True
    
    def _save_story_file(self, story: AAIStoryFile):
        """Save story to markdown file with YAML frontmatter."""
        file_path = self.stories_dir / f"{story.story_id}.md"
        
        # Build YAML frontmatter
        metadata = {
            "story_id": story.story_id,
            "epic": story.epic,
            "title": story.title,
            "status": story.status.value,
            "forge_blueprint_version": story.forge_blueprint_version,
            "ctr_task_id": story.ctr_task_id,
            "todoist_id": story.todoist_id,
            "created_date": story.created_date,
            "approved_date": story.approved_date,
            "started_date": story.started_date,
            "completed_date": story.completed_date,
            "forge_compliance_score": round(story.forge_compliance_score, 3)
        }
        
        # Build markdown content
        content_parts = [
            "---",
            yaml.dump(metadata, default_flow_style=False).strip(),
            "---",
            "",
            f"# {story.title}",
            "",
            "## Story Overview"
        ]
        
        if story.overview:
            content_parts.extend([
                f"**AS A** {story.overview.get('as_a', 'user')}",
                f"**I WANT** {story.overview.get('i_want', 'capability')}",
                f"**SO THAT** {story.overview.get('so_that', 'value')}",
                ""
            ])
        
        if story.divine_alignment:
            content_parts.extend([
                "### Divine Alignment",
                f"- **Transcendence Goal**: {story.divine_alignment.get('transcendence_goal', '')}",
                f"- **Intelligence Integration**: {story.divine_alignment.get('intelligence_integration', '')}",
                f"- **Forge Excellence**: {story.divine_alignment.get('forge_excellence', '')}",
                ""
            ])
        
        # Add remaining sections
        if story.functional_requirements:
            content_parts.append("## Functional Requirements\n")
            content_parts.append(yaml.dump(story.functional_requirements, default_flow_style=False))
        
        if story.technical_architecture:
            content_parts.append("\n## Technical Architecture\n")
            content_parts.append(yaml.dump(asdict(story.technical_architecture), default_flow_style=False))
        
        if story.task_breakdown:
            content_parts.append("\n## Task Breakdown\n")
            content_parts.append(yaml.dump(story.task_breakdown, default_flow_style=False))
        
        if story.dev_agent_record:
            content_parts.append("\n## Development Record\n")
            content_parts.append(yaml.dump(story.dev_agent_record, default_flow_style=False))
        
        # Write file
        with open(file_path, "w", encoding="utf-8") as f:
            f.write("\n".join(content_parts))
    
    def _parse_story_file(self, content: str) -> Dict[str, Any]:
        """Parse story file content into data dictionary."""
        # Split frontmatter and content
        parts = content.split("---", 2)
        if len(parts) < 3:
            return {}
        
        # Parse YAML frontmatter
        metadata = yaml.safe_load(parts[1])
        
        # Parse markdown sections
        # This is simplified - in production would use proper markdown parser
        story_data = metadata.copy()
        
        # Convert status string to enum
        if "status" in story_data:
            story_data["status"] = StoryStatus(story_data["status"])
        
        return story_data
    
    def _sync_story_to_ctr(self, story: AAIStoryFile):
        """Synchronize story with CTR system."""
        # Convert to CTR task
        ctr_task = story.to_ctr_format()
        
        # Update CTR directly (simplified - in production would use proper sync)
        # This would integrate with the existing CTRTodoistSync system
        asyncio.create_task(self._async_ctr_sync(ctr_task))
    
    async def _async_ctr_sync(self, task: SyncTask):
        """Async wrapper for CTR synchronization."""
        await self.ctr_sync.sync_ctr_to_todoist([task])
    
    def _expand_story_tasks(self, story: AAIStoryFile):
        """Expand story into individual CTR tasks when moving to in_progress."""
        tasks = story.expand_to_ctr_tasks()
        
        # Sync all tasks to CTR
        for task in tasks:
            asyncio.create_task(self._async_ctr_sync(task))


# Forge Standards Validation Functions
def validate_story_forge_compliance(story: AAIStoryFile) -> Dict[str, Any]:
    """
    Comprehensive forge standards validation for story files.
    
    Returns detailed compliance report with specific violations.
    """
    report = {
        "overall_score": 0.0,
        "passed_checks": [],
        "failed_checks": [],
        "warnings": [],
        "recommendations": []
    }
    
    # Run all compliance checks
    checks = {
        "naming_convention": story._check_naming_standards(),
        "acceptance_criteria": story._check_acceptance_criteria(),
        "error_handling": story._check_error_handling(),
        "task_breakdown": len(story.task_breakdown) > 0,
        "divine_alignment": bool(story.divine_alignment),
        "architecture_defined": story.technical_architecture is not None,
        "validation_gates": bool(story.technical_architecture.validation_gates) if story.technical_architecture else False,
        "dev_record_template": bool(story.dev_agent_record)
    }
    
    # Calculate score and categorize results
    for check_name, passed in checks.items():
        if passed:
            report["passed_checks"].append(check_name)
        else:
            report["failed_checks"].append(check_name)
            
            # Add specific recommendations
            if check_name == "acceptance_criteria":
                report["recommendations"].append(
                    "Add measurable acceptance criteria to all functional requirements"
                )
            elif check_name == "error_handling":
                report["recommendations"].append(
                    "Specify 'comprehensive' error handling in forge standards for all modules"
                )
    
    # Calculate overall score
    report["overall_score"] = len(report["passed_checks"]) / len(checks)
    
    # Add warnings for edge cases
    if story.status == StoryStatus.IN_PROGRESS and report["overall_score"] < 0.95:
        report["warnings"].append(
            "Story is in progress but forge compliance is below 95%"
        )
    
    return report


# Example usage and lifecycle demonstration
if __name__ == "__main__":
    # Initialize story manager
    manager = StoryFileManager()
    
    # Example: Create a new story
    story_data = {
        "epic": "FINANCIAL-TRACKING",
        "title": "Implement Real-Time Financial Goal Tracking",
        "overview": {
            "as_a": "Brandon",
            "i_want": "real-time tracking of progress toward $20K financial goal",
            "so_that": "I can make data-driven decisions about resource allocation"
        },
        "divine_alignment": {
            "transcendence_goal": "Transform financial consciousness into systematic wealth manifestation",
            "intelligence_integration": "Leverage mathematical goal parser and progress tracking modules",
            "forge_excellence": "Build with 95%+ test coverage and comprehensive error handling"
        },
        "functional_requirements": [
            {
                "id": "REQ-001",
                "description": "Track income streams with source attribution",
                "acceptance_criteria": [
                    "Income entries include source, amount, and date",
                    "Real-time calculation of progress percentage",
                    "Historical data visualization"
                ],
                "bmad_compliance": "Follows existing AAI data validation patterns"
            }
        ],
        "task_breakdown": [
            {
                "id": "TASK-001",
                "description": "Create financial tracking data model",
                "phase": "Foundation",
                "estimated_hours": 4,
                "dependencies": [],
                "ctr_status": "pending"
            },
            {
                "id": "TASK-002", 
                "description": "Implement progress calculation engine",
                "phase": "Core",
                "estimated_hours": 6,
                "dependencies": ["TASK-001"],
                "forge_standards": "Mathematical validation with 94% accuracy requirement",
                "ctr_status": "pending"
            }
        ]
    }
    
    # Create story
    story = manager.create_story(story_data)
    print(f"Created story: {story.story_id}")
    print(f"Initial forge compliance: {story.forge_compliance_score:.2%}")
    
    # Validate compliance
    validation_report = validate_story_forge_compliance(story)
    print(f"\nValidation Report:")
    print(f"Overall Score: {validation_report['overall_score']:.2%}")
    print(f"Passed Checks: {validation_report['passed_checks']}")
    print(f"Failed Checks: {validation_report['failed_checks']}")
    
    # Demonstrate status progression
    print("\n--- Story Lifecycle Demo ---")
    
    # Approve story
    if manager.update_story_status(story.story_id, StoryStatus.APPROVED):
        print("✓ Story approved")
    else:
        print("✗ Story approval failed - check compliance")
    
    # Start implementation
    if manager.update_story_status(story.story_id, StoryStatus.IN_PROGRESS):
        print("✓ Story moved to in progress")
        print("  → Individual tasks expanded to CTR")
    
    # The story would now appear in CTR with all tasks
    # Individual task progress would be tracked through normal CTR sync