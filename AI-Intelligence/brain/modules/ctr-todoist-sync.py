#!/usr/bin/env python3
"""
CTR-Todoist Bi-Directional Sync Module

Following CLAUDE.md Section 2: Modular Architecture & Section 4: Task Management
Implements real-time bi-directional synchronization between CTR and Todoist
with conflict resolution and proper filtering.

Created: 2025-07-29
Author: AAI Intelligence Framework
"""

import json
import os
import asyncio
import hashlib
from datetime import datetime, timezone, timedelta
from typing import Dict, List, Optional, Tuple
from pathlib import Path
from dataclasses import dataclass, asdict
import re
from dotenv import load_dotenv
import pytz

# Load environment variables
load_dotenv()

# Import Todoist MCP client
try:
    from todoist_mcp_client import TodoistMCPClient
except ImportError:
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("todoist_mcp_client", Path(__file__).parent / "todoist_mcp_client.py")
    todoist_mcp_client = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(todoist_mcp_client)
    TodoistMCPClient = todoist_mcp_client.TodoistMCPClient

@dataclass
class SyncTask:
    """
    Unified task structure for CTR-Todoist synchronization.
    
    Attributes:
        id (str): Unique identifier
        title (str): Task title/name
        description (str): Full task description
        status (str): Task status (pending/in_progress/completed)
        priority (str): Priority level (low/medium/high/critical)
        created_date (str): ISO format creation date
        completed_date (Optional[str]): ISO format completion date
        due_date (Optional[str]): Due date from CTR or auto-generated
        tags (List[str]): Task tags/labels
        references (List[str]): CTR references to include in Todoist description
        assigned (Optional[str]): Assignment info from CTR
        todoist_added_tags (List[str]): Tags added by Claude Code in Todoist
        project (Optional[str]): Project/category assignment
        todoist_id (Optional[str]): Todoist task ID for mapping
        ctr_hash (str): Hash for conflict detection
        last_sync (str): Last synchronization timestamp
        was_restored (bool): Flag indicating task was restored from Todoist uncomplete
    """
    id: str
    title: str
    description: str
    status: str
    priority: str
    created_date: str
    completed_date: Optional[str] = None
    due_date: Optional[str] = None
    tags: List[str] = None
    references: List[str] = None
    assigned: Optional[str] = None
    todoist_added_tags: List[str] = None
    project: Optional[str] = None
    todoist_id: Optional[str] = None
    ctr_hash: str = ""
    last_sync: str = ""
    was_restored: bool = False
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []
        if self.references is None:
            self.references = []
        if self.todoist_added_tags is None:
            self.todoist_added_tags = []
        if not self.ctr_hash:
            self.ctr_hash = self._calculate_hash()
        if not self.last_sync:
            self.last_sync = datetime.now(timezone.utc).isoformat()
        
        # Auto-generate due date if not provided and not completed
        if not self.due_date and self.status != "completed":
            self.due_date = self._generate_due_date_from_priority()
    
    def _calculate_hash(self) -> str:
        """Calculate hash for conflict detection."""
        hash_data = f"{self.title}|{self.description}|{self.status}|{self.priority}"
        return hashlib.md5(hash_data.encode()).hexdigest()
    
    def _generate_due_date_from_priority(self) -> Optional[str]:
        """
        Generate due date based on priority level in CST timezone.
        
        Returns:
            Optional[str]: Due date string for Todoist
        """
        if self.status == "completed":
            return None
            
        # Set up CST timezone
        cst = pytz.timezone('America/Chicago')
        now = datetime.now(cst)
        
        priority_mapping = {
            "critical": now,  # Today
            "high": now + timedelta(days=1),  # Tomorrow
            "medium": now + timedelta(days=7),  # This week
            "low": None  # No due date
        }
        
        due_dt = priority_mapping.get(self.priority.lower())
        if due_dt:
            return due_dt.strftime("%b %d %Y")  # Format: "Jul 30 2025"
        return None
    
    def to_todoist_format(self, claude_code_project_id: str = None) -> Dict:
        """Convert to Todoist API format with enhanced features."""
        # Summarize description for Todoist title if description exists
        summary_title = self.title
        if self.description and len(self.description) > len(self.title):
            # Use first sentence of description as summary
            first_sentence = self.description.split('.')[0][:50]
            if first_sentence != self.title:
                summary_title = f"{self.title}: {first_sentence}..."
        
        # Enhanced description with references
        enhanced_description = self.description
        if self.references:
            enhanced_description += "\n\n**References:**\n"
            for ref in self.references:
                enhanced_description += f"- {ref}\n"
        
        # Add restoration note if applicable
        if self.was_restored:
            enhanced_description += f"\n\n*[Restored from Todoist: {datetime.now().strftime('%Y-%m-%d')}]*"
        
        # Enhanced tag processing - clean tags for Todoist compatibility
        processed_tags = []
        
        # Add original CTR tags
        for tag in self.tags:
            clean_tag = re.sub(r'[^a-zA-Z0-9_-]', '_', tag.strip())
            if clean_tag:
                processed_tags.append(clean_tag)
        
        # Add Todoist-added tags (preserved from previous sync)
        processed_tags.extend(self.todoist_added_tags)
        
        # Add system tags
        processed_tags.extend([
            f"ctr_{self.status}",
            f"priority_{self.priority}",
            "source_ctr"
        ])
        
        # Determine due date - CTR due date takes precedence
        due_string = None
        if self.status != "completed":
            if self.due_date:
                # Use existing CTR due date
                due_string = self.due_date
            else:
                # Use auto-generated due date from priority
                due_string = self._generate_due_date_from_priority()
        
        todoist_data = {
            "content": summary_title,
            "description": enhanced_description,
            "priority": self._map_priority_to_todoist(),
            "labels": processed_tags,
            "due_string": due_string
        }
        
        # Add project ID if provided
        if claude_code_project_id:
            todoist_data["projectId"] = claude_code_project_id
            
        return todoist_data
    
    def _map_priority_to_todoist(self) -> int:
        """Map CTR priority to Todoist priority (1-4, where 1 is highest)."""
        priority_map = {
            "critical": 1,
            "high": 2, 
            "medium": 3,
            "low": 4
        }
        return priority_map.get(self.priority.lower(), 3)

class CTRTodoistSync:
    """
    Bi-directional synchronization manager between CTR and Todoist.
    
    Handles real-time sync, conflict resolution, and proper task filtering
    according to CLAUDE.md specifications.
    """
    
    def __init__(self):
        self.ctr_path = Path("/mnt/c/Users/Brandon/AAI/Tasks/Task_Repository.md")
        self.sync_state_path = Path("/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules/sync_state.json")
        self.todoist_api_token = os.getenv("TODOIST_API_TOKEN")
        self.sync_state = self._load_sync_state()
        self.todoist_client = TodoistMCPClient()
        
        # Claude Code Tasks project ID (updated for clean project)
        self.claude_code_project_id = "6cVjr4G8mW3PFVp5"
        
        if not self.todoist_api_token:
            raise ValueError("TODOIST_API_TOKEN not found in environment variables")
    
    def _load_sync_state(self) -> Dict:
        """Load synchronization state from persistent storage."""
        if self.sync_state_path.exists():
            with open(self.sync_state_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {
            "last_sync": datetime.now(timezone.utc).isoformat(),
            "task_mappings": {},  # ctr_id -> todoist_id
            "todoist_added_tags": {},  # ctr_id -> [todoist_added_tags]
            "conflict_log": []
        }
    
    def _save_sync_state(self):
        """Save synchronization state to persistent storage."""
        self.sync_state_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.sync_state_path, 'w', encoding='utf-8') as f:
            json.dump(self.sync_state, f, indent=2, ensure_ascii=False)
    
    def parse_ctr_tasks(self) -> List[SyncTask]:
        """
        Parse tasks from CTR markdown file.
        
        Returns:
            List[SyncTask]: Parsed tasks from CTR
        """
        if not self.ctr_path.exists():
            return []
        
        with open(self.ctr_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        tasks = []
        # Enhanced regex pattern to match task entries with due dates and references
        task_pattern = r'- \[([ x])\] \*\*(.*?)\*\* - (.*?)(?:\n  - Assigned: \[(.*?)\])?\n  - Tags: \[(.*?)\]\n  - Priority: (.*?)\n  - Created: (.*?)(?:\n  - Completed: (.*?))?(?:\n  - Due: (.*?))?(?:\n  - Reference: (.*?))?'
        
        matches = re.findall(task_pattern, content, re.MULTILINE | re.DOTALL)
        
        for match in matches:
            status_char, title, description, assigned, tags_str, priority, created, completed, due, reference = match
            
            # Parse status
            status = "completed" if status_char == "x" else "pending"
            if "in_progress" in description.lower():
                status = "in_progress"
            
            # Parse tags
            tags = [tag.strip() for tag in tags_str.split(',') if tag.strip()]
            
            # Parse references
            references = []
            if reference:
                references.append(reference.strip())
            
            # Generate ID from title
            task_id = hashlib.md5(title.encode()).hexdigest()[:8]
            
            # Get existing sync state for this task
            existing_mapping = self.sync_state["task_mappings"].get(task_id)
            todoist_added_tags = []
            
            # Check if we have stored Todoist-added tags for this task
            if task_id in self.sync_state.get("todoist_added_tags", {}):
                todoist_added_tags = self.sync_state["todoist_added_tags"][task_id]
            
            task = SyncTask(
                id=task_id,
                title=title,
                description=description,
                status=status,
                priority=priority.lower(),
                created_date=created,
                completed_date=completed if completed else None,
                due_date=due.strip() if due else None,
                tags=tags,
                references=references,
                assigned=assigned.strip() if assigned else None,
                todoist_added_tags=todoist_added_tags,
                todoist_id=existing_mapping
            )
            
            tasks.append(task)
        
        return tasks
    
    async def fetch_todoist_tasks(self) -> List[Dict]:
        """
        Fetch tasks from Todoist using MCP server, focusing on Claude Code Tasks project.
        
        Returns:
            List[Dict]: Raw Todoist tasks
        """
        try:
            # Get all tasks but prioritize Claude Code Tasks project
            all_tasks = await self.todoist_client.get_tasks()
            claude_code_tasks = await self.todoist_client.get_tasks_by_project(self.claude_code_project_id)
            
            # Combine and deduplicate tasks
            unique_tasks = {}
            for task_list in [all_tasks, claude_code_tasks]:
                for task in task_list:
                    task_id = task.get("id")
                    if task_id:
                        unique_tasks[task_id] = task
            
            return list(unique_tasks.values())
        except Exception as e:
            print(f"Failed to fetch Todoist tasks: {str(e)}")
            return []
    
    def detect_conflicts(self, ctr_task: SyncTask, todoist_task: Dict) -> bool:
        """
        Detect conflicts between CTR and Todoist tasks.
        
        Args:
            ctr_task (SyncTask): Task from CTR
            todoist_task (Dict): Task from Todoist
            
        Returns:
            bool: True if conflict detected
        """
        # Compare last modified times and content hashes
        # Implement conflict detection logic based on timestamps and content
        return False  # Placeholder
    
    def resolve_conflict(self, ctr_task: SyncTask, todoist_task: Dict) -> SyncTask:
        """
        Resolve conflicts using merge strategy.
        
        Args:
            ctr_task (SyncTask): CTR version of task
            todoist_task (Dict): Todoist version of task
            
        Returns:
            SyncTask: Resolved task
        """
        # Implement conflict resolution strategy
        # Default: CTR takes precedence for description, Todoist for status
        resolved = ctr_task
        
        # Log conflict for review
        conflict_entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "ctr_task_id": ctr_task.id,
            "todoist_task_id": todoist_task.get("id"),
            "resolution": "ctr_precedence",
            "details": f"Conflict resolved: {ctr_task.title}"
        }
        
        self.sync_state["conflict_log"].append(conflict_entry)
        
        return resolved
    
    async def sync_ctr_to_todoist(self, tasks: List[SyncTask]):
        """
        Synchronize CTR tasks to Todoist.
        
        Args:
            tasks (List[SyncTask]): Tasks to sync from CTR
        """
        # Filter out completed tasks - user doesn't want them synced
        active_tasks = [task for task in tasks if task.status != "completed"]
        print(f"Filtering out {len(tasks) - len(active_tasks)} completed tasks")
        
        for task in active_tasks:
            # Check if task already exists in Todoist
            if task.todoist_id:
                # Update existing task
                await self._update_todoist_task(task)
            else:
                # Create new task in Todoist
                todoist_id = await self._create_todoist_task(task)
                if todoist_id:
                    self.sync_state["task_mappings"][task.id] = todoist_id
                    task.todoist_id = todoist_id
                    
                    # Store Todoist-added tags for this task
                    if task.todoist_added_tags:
                        self.sync_state["todoist_added_tags"][task.id] = task.todoist_added_tags
    
    async def sync_todoist_to_ctr(self, todoist_tasks: List[Dict]):
        """
        Synchronize Todoist tasks to CTR.
        
        Args:
            todoist_tasks (List[Dict]): Tasks from Todoist to sync
        """
        ctr_tasks = self.parse_ctr_tasks()
        ctr_task_map = {task.todoist_id: task for task in ctr_tasks if task.todoist_id}
        
        new_tasks = []
        
        for todoist_task in todoist_tasks:
            todoist_id = todoist_task.get("id")
            
            if todoist_id in ctr_task_map:
                # Update existing CTR task
                ctr_task = ctr_task_map[todoist_id]
                if self.detect_conflicts(ctr_task, todoist_task):
                    resolved_task = self.resolve_conflict(ctr_task, todoist_task)
                    self._update_ctr_task(resolved_task)
                else:
                    self._sync_todoist_changes_to_ctr(ctr_task, todoist_task)
            else:
                # Create new CTR task from Todoist
                new_ctr_task = self._convert_todoist_to_ctr(todoist_task)
                new_tasks.append(new_ctr_task)
        
        if new_tasks:
            self._add_tasks_to_ctr(new_tasks)
    
    async def _create_todoist_task(self, task: SyncTask) -> Optional[str]:
        """
        Create task in Todoist using MCP server.
        
        Args:
            task (SyncTask): Task to create
            
        Returns:
            Optional[str]: Todoist task ID if successful
        """
        try:
            task_data = task.to_todoist_format(self.claude_code_project_id)
            todoist_id = await self.todoist_client.create_task(task_data)
            return todoist_id
        except Exception as e:
            print(f"Failed to create Todoist task for {task.title}: {str(e)}")
            return None
    
    async def _update_todoist_task(self, task: SyncTask):
        """Update existing Todoist task using MCP server."""
        try:
            if task.todoist_id:
                task_data = task.to_todoist_format(self.claude_code_project_id)
                await self.todoist_client.update_task(task.todoist_id, task_data)
                
                # Handle completion status
                if task.status == "completed":
                    await self.todoist_client.complete_task(task.todoist_id)
                elif task.was_restored:
                    # Reopen task if it was restored from completed state
                    await self.todoist_client.reopen_task(task.todoist_id)
        except Exception as e:
            print(f"Failed to update Todoist task {task.todoist_id}: {str(e)}")
    
    def _convert_todoist_to_ctr(self, todoist_task: Dict) -> SyncTask:
        """
        Convert Todoist task to CTR format with enhanced tag preservation.
        
        Args:
            todoist_task (Dict): Raw Todoist task
            
        Returns:
            SyncTask: Converted task
        """
        # Extract task name from content (remove summary if present)
        content = todoist_task.get("content", "")
        description = todoist_task.get("description", "")
        
        # Clean up title if it has the summary format
        if ": " in content and content.endswith("..."):
            # Extract original title from summarized format
            title = content.split(": ")[0]
        else:
            title = content
        
        # Generate CTR ID
        task_id = hashlib.md5(title.encode()).hexdigest()[:8]
        
        # Process tags - separate CTR tags from Todoist-added tags
        raw_labels = todoist_task.get("labels", [])
        ctr_tags = []
        todoist_added_tags = []
        status = "pending"
        priority = "medium"
        
        for label in raw_labels:
            if label.startswith("ctr_"):
                # This is a CTR status tag
                if label.startswith("ctr_pending") or label.startswith("ctr_in_progress") or label.startswith("ctr_completed"):
                    status = label.replace("ctr_", "")
            elif label.startswith("priority_"):
                # This is a CTR priority tag
                priority = label.replace("priority_", "")
            elif label == "source_ctr":
                # Skip source tags
                continue
            else:
                # Check if this looks like a cleaned CTR tag or a Todoist-added tag
                if "-" in label or "_" in label:
                    # Could be either a CTR tag or Claude-added tag
                    # CTR tags typically have hyphens, Claude-added might have underscores
                    if "_" in label and not "-" in label:
                        # Likely a Claude-added tag (has underscores but no hyphens)
                        todoist_added_tags.append(label)
                    else:
                        # Likely a CTR tag - keep as-is or restore from underscore format
                        if "_" in label:
                            restored_tag = label.replace("_", "-")
                            ctr_tags.append(restored_tag)
                        else:
                            ctr_tags.append(label)
                else:
                    # Simple tag - could be either, default to Todoist-added
                    todoist_added_tags.append(label)
        
        # Combine tags: CTR tags + Todoist-added tags (for round-trip preservation)
        all_tags = ctr_tags + todoist_added_tags
        
        return SyncTask(
            id=task_id,
            title=title,
            description=description,
            status=status,
            priority=priority,
            created_date=todoist_task.get("created_at", datetime.now(timezone.utc).isoformat()),
            due_date=todoist_task.get("due", {}).get("string") if todoist_task.get("due") else None,
            todoist_id=todoist_task.get("id"),
            tags=ctr_tags,  # Only CTR tags go back to CTR
            todoist_added_tags=todoist_added_tags,  # Separate field for Todoist additions
            was_restored=todoist_task.get("is_completed", False) == False and status == "pending"
        )
    
    def _add_tasks_to_ctr(self, tasks: List[SyncTask]):
        """
        Add new tasks to CTR markdown file.
        
        Args:
            tasks (List[SyncTask]): Tasks to add
        """
        if not tasks:
            return
        
        # Read current CTR content
        with open(self.ctr_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Find insertion point (after "## Active Tasks" section)
        active_tasks_marker = "## Active Tasks"
        insertion_point = content.find(active_tasks_marker)
        
        if insertion_point == -1:
            # Add section if it doesn't exist
            content += f"\n\n{active_tasks_marker}\n"
            insertion_point = len(content) - 1
        else:
            # Find end of section header line
            insertion_point = content.find('\n', insertion_point) + 1
        
        # Format new tasks with enhanced fields
        new_task_content = ""
        for task in tasks:
            status_char = "x" if task.status == "completed" else " "
            
            # Build task content
            task_content = f"""
- [{status_char}] **{task.title}** - {task.description}"""
            
            # Add assigned if available
            if task.assigned:
                task_content += f"\n  - Assigned: [{task.assigned}]"
            else:
                task_content += f"\n  - Assigned: [Todoist Sync]"
            
            # Add tags
            task_content += f"\n  - Tags: [{', '.join(task.tags)}]"
            
            # Add Todoist Tags indicator (Option B format)
            if task.todoist_added_tags:
                task_content += f"\n  - Todoist Tags: [{', '.join(task.todoist_added_tags)}]"
            
            # Add priority, created date
            task_content += f"\n  - Priority: {task.priority.capitalize()}"
            task_content += f"\n  - Created: {task.created_date}"
            
            # Add completed date if applicable
            if task.completed_date:
                task_content += f"\n  - Completed: {task.completed_date}"
            
            # Add due date if available
            if task.due_date:
                task_content += f"\n  - Due: {task.due_date}"
            
            # Add references if available
            if task.references:
                for ref in task.references:
                    task_content += f"\n  - Reference: {ref}"
            
            # Add restoration note if applicable
            if task.was_restored:
                task_content += f"\n  - Note: Restored from Todoist completion"
            
            new_task_content += task_content + "\n"
        
        # Insert new tasks
        updated_content = content[:insertion_point] + new_task_content + content[insertion_point:]
        
        # Write back to file
        with open(self.ctr_path, 'w', encoding='utf-8') as f:
            f.write(updated_content)
    
    async def run_sync(self):
        """
        Execute complete bi-directional synchronization.
        
        This is the main sync orchestration method that handles:
        1. Fetching tasks from both systems
        2. Detecting changes and conflicts
        3. Applying synchronization in both directions
        4. Updating sync state
        """
        try:
            print(f"[{datetime.now()}] Starting CTR-Todoist sync...")
            
            # Parse CTR tasks
            ctr_tasks = self.parse_ctr_tasks()
            print(f"Found {len(ctr_tasks)} tasks in CTR")
            
            # Fetch Todoist tasks
            todoist_tasks = await self.fetch_todoist_tasks()
            print(f"Found {len(todoist_tasks)} tasks in Todoist")
            
            # Sync CTR → Todoist
            await self.sync_ctr_to_todoist(ctr_tasks)
            
            # Sync Todoist → CTR
            await self.sync_todoist_to_ctr(todoist_tasks)
            
            # Update sync state
            self.sync_state["last_sync"] = datetime.now(timezone.utc).isoformat()
            self._save_sync_state()
            
            print(f"[{datetime.now()}] Sync completed successfully")
            
        except Exception as e:
            print(f"[{datetime.now()}] Sync failed: {str(e)}")
            raise

async def main():
    """Main entry point for sync execution."""
    sync_manager = CTRTodoistSync()
    await sync_manager.run_sync()

if __name__ == "__main__":
    asyncio.run(main())