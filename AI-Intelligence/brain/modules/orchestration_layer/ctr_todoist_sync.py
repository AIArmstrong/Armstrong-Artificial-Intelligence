"""
Mock CTR Todoist Sync Module for Testing
========================================

This is a simplified mock of the CTR sync module to enable testing
of the BMAD orchestration layer modules.
"""

from dataclasses import dataclass
from typing import List, Optional
from datetime import datetime

@dataclass
class SyncTask:
    """Task object for CTR synchronization"""
    id: str
    title: str
    description: str = ""
    status: str = "pending"
    priority: str = "medium"
    created_date: str = ""
    completed_date: Optional[str] = None
    tags: List[str] = None
    references: List[str] = None
    project: str = "AAI"
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []
        if self.references is None:
            self.references = []
        if not self.created_date:
            self.created_date = datetime.utcnow().isoformat()

class CTRTodoistSync:
    """Mock CTR Todoist synchronization class"""
    
    def __init__(self):
        self.tasks = []
        
    async def sync_ctr_to_todoist(self, tasks: List[SyncTask]):
        """Mock sync method"""
        self.tasks.extend(tasks)
        return True