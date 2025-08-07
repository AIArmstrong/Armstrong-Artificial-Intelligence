"""
Notion Sync Engine - Wave 2 Implementation
Bi-directional synchronization with comprehensive state management

Following AAI standards and leveraging patterns from CTR-Todoist sync.
Implements robust sync state tracking, conflict detection, and change monitoring.

Created: 2025-08-06
Author: AAI Intelligence Framework - Hephaestus Forge Standards
"""

import json
import hashlib
import asyncio
import logging
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Any, Tuple, Union
from dataclasses import dataclass, field, asdict
from pathlib import Path
from enum import Enum
import os
from dotenv import load_dotenv

# Local imports
from api_client import NotionAPIClient, NotionAPIError
from models import (
    Page, Database, SyncState, SyncOperation, 
    SyncConfiguration, NotionObjectType
)

# Load environment variables
load_dotenv()

# Configure logging with AAI standards
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class SyncDirection(Enum):
    """Synchronization direction enumeration."""
    AAI_TO_NOTION = "aai_to_notion"
    NOTION_TO_AAI = "notion_to_aai"
    BIDIRECTIONAL = "bidirectional"


class ConflictResolution(Enum):
    """Conflict resolution strategies."""
    AAI_WINS = "aai_wins"
    NOTION_WINS = "notion_wins"
    LAST_WRITE_WINS = "last_write_wins"
    MANUAL = "manual"
    MERGE = "merge"


class SyncStatus(Enum):
    """Synchronization status states."""
    IDLE = "idle"
    SYNCING = "syncing"
    CONFLICT = "conflict"
    ERROR = "error"
    COMPLETED = "completed"
    PENDING = "pending"


@dataclass
class SyncEntity:
    """
    Unified entity for synchronization between AAI and Notion.
    
    Attributes:
        entity_id: Unique identifier for the entity
        notion_id: Notion page/database ID
        aai_path: Local file system path in AAI
        entity_type: Type of entity (page, database, block)
        title: Entity title/name
        content_hash: Hash of content for change detection
        metadata: Additional metadata for sync
        last_modified_aai: Last modification time in AAI
        last_modified_notion: Last modification time in Notion
        sync_status: Current sync status
        conflict_data: Conflict information if any
    """
    entity_id: str
    notion_id: Optional[str] = None
    aai_path: Optional[str] = None
    entity_type: NotionObjectType = NotionObjectType.PAGE
    title: str = ""
    content_hash: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)
    last_modified_aai: Optional[datetime] = None
    last_modified_notion: Optional[datetime] = None
    sync_status: SyncStatus = SyncStatus.PENDING
    conflict_data: Optional[Dict[str, Any]] = None
    
    def calculate_hash(self, content: str) -> str:
        """
        Calculate content hash for change detection.
        
        Args:
            content: Content to hash
            
        Returns:
            MD5 hash of content
        """
        return hashlib.md5(content.encode()).hexdigest()
    
    def has_changed(self, new_hash: str) -> bool:
        """
        Check if content has changed.
        
        Args:
            new_hash: New content hash to compare
            
        Returns:
            True if content has changed
        """
        return self.content_hash != new_hash


@dataclass
class SyncMetrics:
    """Metrics for sync operation monitoring."""
    total_entities: int = 0
    synced_entities: int = 0
    conflicts_detected: int = 0
    conflicts_resolved: int = 0
    errors_encountered: int = 0
    sync_duration: float = 0.0
    last_sync_time: Optional[datetime] = None
    success_rate: float = 0.0
    
    def calculate_success_rate(self):
        """Calculate synchronization success rate."""
        if self.total_entities > 0:
            self.success_rate = (self.synced_entities / self.total_entities) * 100
        return self.success_rate


class StateManager:
    """
    Manages synchronization state persistence and tracking.
    
    Implements robust state management similar to Todoist sync patterns
    with hash-based change detection and conflict tracking.
    """
    
    def __init__(self, state_file_path: str = None):
        """
        Initialize state manager.
        
        Args:
            state_file_path: Path to state persistence file
        """
        self.state_file = Path(state_file_path or 
            "/mnt/c/Users/Brandon/AAI/Implementation-Projects/Notion-Integration/sync_state.json")
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        
        self.sync_states: Dict[str, SyncEntity] = {}
        self.operation_history: List[SyncOperation] = []
        self.metrics = SyncMetrics()
        
        self._load_state()
        logger.info(f"State manager initialized with {len(self.sync_states)} entities")
    
    def _load_state(self):
        """Load synchronization state from persistent storage."""
        if self.state_file.exists():
            try:
                with open(self.state_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    
                # Load sync states
                for entity_id, entity_data in data.get("sync_states", {}).items():
                    # Convert datetime strings back to datetime objects
                    if entity_data.get("last_modified_aai"):
                        entity_data["last_modified_aai"] = datetime.fromisoformat(
                            entity_data["last_modified_aai"]
                        )
                    if entity_data.get("last_modified_notion"):
                        entity_data["last_modified_notion"] = datetime.fromisoformat(
                            entity_data["last_modified_notion"]
                        )
                    
                    # Convert sync_status string to enum
                    if entity_data.get("sync_status"):
                        entity_data["sync_status"] = SyncStatus(entity_data["sync_status"])
                    
                    # Convert entity_type string to enum
                    if entity_data.get("entity_type"):
                        entity_data["entity_type"] = NotionObjectType(entity_data["entity_type"])
                    
                    self.sync_states[entity_id] = SyncEntity(**entity_data)
                
                # Load metrics
                metrics_data = data.get("metrics", {})
                if metrics_data.get("last_sync_time"):
                    metrics_data["last_sync_time"] = datetime.fromisoformat(
                        metrics_data["last_sync_time"]
                    )
                self.metrics = SyncMetrics(**metrics_data)
                
                logger.info(f"Loaded state with {len(self.sync_states)} entities")
                
            except Exception as e:
                logger.error(f"Failed to load state: {e}")
                self.sync_states = {}
                self.metrics = SyncMetrics()
    
    def save_state(self):
        """Save synchronization state to persistent storage."""
        try:
            # Prepare data for JSON serialization
            state_data = {}
            for entity_id, entity in self.sync_states.items():
                entity_dict = asdict(entity)
                
                # Convert datetime objects to ISO strings
                if entity_dict.get("last_modified_aai"):
                    entity_dict["last_modified_aai"] = entity_dict["last_modified_aai"].isoformat()
                if entity_dict.get("last_modified_notion"):
                    entity_dict["last_modified_notion"] = entity_dict["last_modified_notion"].isoformat()
                
                # Convert enums to strings
                if entity_dict.get("sync_status"):
                    entity_dict["sync_status"] = entity_dict["sync_status"].value
                if entity_dict.get("entity_type"):
                    entity_dict["entity_type"] = entity_dict["entity_type"].value
                
                state_data[entity_id] = entity_dict
            
            # Prepare metrics for serialization
            metrics_dict = asdict(self.metrics)
            if metrics_dict.get("last_sync_time"):
                metrics_dict["last_sync_time"] = metrics_dict["last_sync_time"].isoformat()
            
            # Save to file
            with open(self.state_file, 'w', encoding='utf-8') as f:
                json.dump({
                    "sync_states": state_data,
                    "metrics": metrics_dict,
                    "last_save": datetime.now().isoformat()
                }, f, indent=2, ensure_ascii=False)
            
            logger.debug(f"State saved with {len(self.sync_states)} entities")
            
        except Exception as e:
            logger.error(f"Failed to save state: {e}")
    
    def get_entity(self, entity_id: str) -> Optional[SyncEntity]:
        """
        Get sync entity by ID.
        
        Args:
            entity_id: Entity identifier
            
        Returns:
            SyncEntity if found, None otherwise
        """
        return self.sync_states.get(entity_id)
    
    def update_entity(self, entity: SyncEntity):
        """
        Update or add sync entity.
        
        Args:
            entity: SyncEntity to update/add
        """
        self.sync_states[entity.entity_id] = entity
        self.save_state()
    
    def remove_entity(self, entity_id: str):
        """
        Remove sync entity.
        
        Args:
            entity_id: Entity identifier to remove
        """
        if entity_id in self.sync_states:
            del self.sync_states[entity_id]
            self.save_state()
    
    def get_entities_by_status(self, status: SyncStatus) -> List[SyncEntity]:
        """
        Get all entities with specific sync status.
        
        Args:
            status: Sync status to filter by
            
        Returns:
            List of entities with matching status
        """
        return [
            entity for entity in self.sync_states.values()
            if entity.sync_status == status
        ]
    
    def record_operation(self, operation: SyncOperation):
        """
        Record sync operation for audit trail.
        
        Args:
            operation: Sync operation to record
        """
        self.operation_history.append(operation)
        
        # Keep only last 1000 operations to prevent memory bloat
        if len(self.operation_history) > 1000:
            self.operation_history = self.operation_history[-1000:]
    
    def update_metrics(self, **kwargs):
        """
        Update sync metrics.
        
        Args:
            **kwargs: Metric fields to update
        """
        for key, value in kwargs.items():
            if hasattr(self.metrics, key):
                setattr(self.metrics, key, value)
        
        self.metrics.calculate_success_rate()
        self.save_state()


class ChangeDetector:
    """
    Monitors and detects changes in both AAI file system and Notion.
    
    Implements efficient change detection using hash-based comparison
    and timestamp tracking.
    """
    
    def __init__(self, state_manager: StateManager):
        """
        Initialize change detector.
        
        Args:
            state_manager: State manager instance
        """
        self.state_manager = state_manager
        self.aai_base_path = Path("/mnt/c/Users/Brandon/AAI")
        self.watch_patterns = [
            "**/*.md",
            "**/*.py",
            "**/*.yaml",
            "**/*.json"
        ]
        logger.info("Change detector initialized")
    
    async def detect_aai_changes(self, paths: List[str] = None) -> List[SyncEntity]:
        """
        Detect changes in AAI file system.
        
        Args:
            paths: Specific paths to check, or None for all watched paths
            
        Returns:
            List of changed entities
        """
        changed_entities = []
        
        # If no specific paths, scan all watched patterns
        if not paths:
            paths = []
            for pattern in self.watch_patterns:
                paths.extend(self.aai_base_path.glob(pattern))
        else:
            paths = [Path(p) for p in paths]
        
        for path in paths:
            if not path.exists():
                continue
            
            # Generate entity ID from path
            entity_id = self._generate_entity_id(str(path))
            
            # Get file content and calculate hash
            try:
                with open(path, 'r', encoding='utf-8') as f:
                    content = f.read()
                content_hash = hashlib.md5(content.encode()).hexdigest()
                
                # Get file modification time
                last_modified = datetime.fromtimestamp(path.stat().st_mtime)
                
                # Check if entity exists in state
                existing_entity = self.state_manager.get_entity(entity_id)
                
                if existing_entity:
                    # Check for changes
                    if existing_entity.has_changed(content_hash):
                        existing_entity.content_hash = content_hash
                        existing_entity.last_modified_aai = last_modified
                        existing_entity.sync_status = SyncStatus.PENDING
                        changed_entities.append(existing_entity)
                        logger.debug(f"Change detected in AAI: {path}")
                else:
                    # New entity
                    new_entity = SyncEntity(
                        entity_id=entity_id,
                        aai_path=str(path),
                        entity_type=self._determine_entity_type(path),
                        title=path.stem,
                        content_hash=content_hash,
                        last_modified_aai=last_modified,
                        sync_status=SyncStatus.PENDING
                    )
                    changed_entities.append(new_entity)
                    logger.debug(f"New entity detected in AAI: {path}")
                    
            except Exception as e:
                logger.error(f"Error processing file {path}: {e}")
        
        return changed_entities
    
    async def detect_notion_changes(self, notion_client: NotionAPIClient,
                                   database_ids: List[str] = None) -> List[SyncEntity]:
        """
        Detect changes in Notion databases/pages.
        
        Args:
            notion_client: Notion API client instance
            database_ids: Specific database IDs to check
            
        Returns:
            List of changed entities
        """
        changed_entities = []
        
        try:
            # Query Notion for recent changes
            if database_ids:
                for db_id in database_ids:
                    pages = await notion_client.query_database(db_id)
                    changed_entities.extend(
                        await self._process_notion_pages(pages.get("results", []))
                    )
            else:
                # Search all accessible pages
                pages = await notion_client.search(filter_type="page")
                changed_entities.extend(
                    await self._process_notion_pages(pages.get("results", []))
                )
            
        except NotionAPIError as e:
            logger.error(f"Failed to detect Notion changes: {e}")
        
        return changed_entities
    
    async def _process_notion_pages(self, pages: List[Dict]) -> List[SyncEntity]:
        """
        Process Notion pages for change detection.
        
        Args:
            pages: List of Notion page objects
            
        Returns:
            List of changed entities
        """
        changed_entities = []
        
        for page_data in pages:
            notion_id = page_data.get("id")
            if not notion_id:
                continue
            
            # Generate entity ID
            entity_id = self._generate_entity_id(f"notion_{notion_id}")
            
            # Calculate content hash from page properties
            content_hash = self._calculate_notion_hash(page_data)
            
            # Parse last edited time
            last_edited = page_data.get("last_edited_time")
            if last_edited:
                last_modified = datetime.fromisoformat(last_edited.replace("Z", "+00:00"))
            else:
                last_modified = datetime.now()
            
            # Check existing entity
            existing_entity = self.state_manager.get_entity(entity_id)
            
            if existing_entity:
                # Check for changes
                if existing_entity.has_changed(content_hash):
                    existing_entity.content_hash = content_hash
                    existing_entity.last_modified_notion = last_modified
                    existing_entity.sync_status = SyncStatus.PENDING
                    changed_entities.append(existing_entity)
                    logger.debug(f"Change detected in Notion: {notion_id}")
            else:
                # Extract title from properties
                title = self._extract_notion_title(page_data)
                
                # New entity from Notion
                new_entity = SyncEntity(
                    entity_id=entity_id,
                    notion_id=notion_id,
                    entity_type=NotionObjectType.PAGE,
                    title=title,
                    content_hash=content_hash,
                    last_modified_notion=last_modified,
                    sync_status=SyncStatus.PENDING,
                    metadata={"source": "notion"}
                )
                changed_entities.append(new_entity)
                logger.debug(f"New entity detected in Notion: {notion_id}")
        
        return changed_entities
    
    def _generate_entity_id(self, identifier: str) -> str:
        """Generate unique entity ID from identifier."""
        return hashlib.md5(identifier.encode()).hexdigest()[:16]
    
    def _determine_entity_type(self, path: Path) -> NotionObjectType:
        """Determine entity type from file path."""
        if path.suffix == ".md":
            return NotionObjectType.PAGE
        return NotionObjectType.BLOCK
    
    def _calculate_notion_hash(self, page_data: Dict) -> str:
        """Calculate hash from Notion page data."""
        # Hash relevant properties for change detection
        properties_str = json.dumps(page_data.get("properties", {}), sort_keys=True)
        return hashlib.md5(properties_str.encode()).hexdigest()
    
    def _extract_notion_title(self, page_data: Dict) -> str:
        """Extract title from Notion page properties."""
        properties = page_data.get("properties", {})
        
        # Look for title property
        for prop_name, prop_value in properties.items():
            if prop_value.get("type") == "title":
                title_array = prop_value.get("title", [])
                if title_array and len(title_array) > 0:
                    return title_array[0].get("plain_text", "Untitled")
        
        return "Untitled"


class ConflictResolver:
    """
    Handles conflict detection and resolution between AAI and Notion.
    
    Implements multiple resolution strategies including timestamp-based,
    user preference, and merge strategies.
    """
    
    def __init__(self, default_strategy: ConflictResolution = ConflictResolution.LAST_WRITE_WINS):
        """
        Initialize conflict resolver.
        
        Args:
            default_strategy: Default conflict resolution strategy
        """
        self.default_strategy = default_strategy
        self.conflict_log: List[Dict[str, Any]] = []
        logger.info(f"Conflict resolver initialized with {default_strategy.value} strategy")
    
    def detect_conflict(self, entity: SyncEntity) -> bool:
        """
        Detect if entity has a conflict.
        
        Args:
            entity: Sync entity to check
            
        Returns:
            True if conflict detected
        """
        if not entity.last_modified_aai or not entity.last_modified_notion:
            return False
        
        # Check if both sides have been modified since last sync
        time_diff = abs((entity.last_modified_aai - entity.last_modified_notion).total_seconds())
        
        # If modifications are within 5 seconds, consider it the same change
        if time_diff < 5:
            return False
        
        # Conflict if both sides modified
        return True
    
    def resolve_conflict(self, entity: SyncEntity, 
                        aai_content: Optional[str] = None,
                        notion_content: Optional[Dict] = None,
                        strategy: Optional[ConflictResolution] = None) -> Tuple[bool, str]:
        """
        Resolve conflict for an entity.
        
        Args:
            entity: Sync entity with conflict
            aai_content: Content from AAI side
            notion_content: Content from Notion side
            strategy: Resolution strategy to use (or default)
            
        Returns:
            Tuple of (resolution_direction, resolution_reason)
        """
        strategy = strategy or self.default_strategy
        
        # Log conflict
        conflict_entry = {
            "entity_id": entity.entity_id,
            "timestamp": datetime.now().isoformat(),
            "strategy": strategy.value,
            "aai_modified": entity.last_modified_aai.isoformat() if entity.last_modified_aai else None,
            "notion_modified": entity.last_modified_notion.isoformat() if entity.last_modified_notion else None
        }
        
        resolution_direction = None
        resolution_reason = ""
        
        if strategy == ConflictResolution.LAST_WRITE_WINS:
            # Compare timestamps
            if entity.last_modified_aai and entity.last_modified_notion:
                if entity.last_modified_aai > entity.last_modified_notion:
                    resolution_direction = SyncDirection.AAI_TO_NOTION
                    resolution_reason = "AAI has more recent changes"
                else:
                    resolution_direction = SyncDirection.NOTION_TO_AAI
                    resolution_reason = "Notion has more recent changes"
                    
        elif strategy == ConflictResolution.AAI_WINS:
            resolution_direction = SyncDirection.AAI_TO_NOTION
            resolution_reason = "AAI priority strategy"
            
        elif strategy == ConflictResolution.NOTION_WINS:
            resolution_direction = SyncDirection.NOTION_TO_AAI
            resolution_reason = "Notion priority strategy"
            
        elif strategy == ConflictResolution.MERGE:
            # Implement merge strategy (simplified for now)
            resolution_direction = SyncDirection.BIDIRECTIONAL
            resolution_reason = "Content merged from both sources"
            
        elif strategy == ConflictResolution.MANUAL:
            # Mark for manual resolution
            entity.sync_status = SyncStatus.CONFLICT
            entity.conflict_data = {
                "detected_at": datetime.now().isoformat(),
                "requires_manual_resolution": True
            }
            resolution_reason = "Manual resolution required"
        
        # Update conflict log
        conflict_entry["resolution"] = resolution_direction.value if resolution_direction else "manual"
        conflict_entry["reason"] = resolution_reason
        self.conflict_log.append(conflict_entry)
        
        # Keep only last 100 conflicts in memory
        if len(self.conflict_log) > 100:
            self.conflict_log = self.conflict_log[-100:]
        
        logger.info(f"Conflict resolved for {entity.entity_id}: {resolution_reason}")
        
        return (resolution_direction, resolution_reason)
    
    def get_conflict_history(self, entity_id: Optional[str] = None) -> List[Dict]:
        """
        Get conflict resolution history.
        
        Args:
            entity_id: Optional entity ID to filter by
            
        Returns:
            List of conflict log entries
        """
        if entity_id:
            return [c for c in self.conflict_log if c["entity_id"] == entity_id]
        return self.conflict_log


class SyncEngine:
    """
    Main synchronization engine orchestrating bi-directional sync.
    
    Coordinates state management, change detection, conflict resolution,
    and sync operations between AAI and Notion.
    """
    
    def __init__(self, config: Optional[SyncConfiguration] = None):
        """
        Initialize sync engine.
        
        Args:
            config: Sync configuration or None for defaults
        """
        self.config = config or SyncConfiguration()
        
        # Initialize components
        self.state_manager = StateManager()
        self.change_detector = ChangeDetector(self.state_manager)
        self.conflict_resolver = ConflictResolver(
            ConflictResolution(self.config.conflict_resolution_strategy)
        )
        
        # Initialize Notion client
        self.notion_client = NotionAPIClient()
        
        # Sync state
        self.is_syncing = False
        self.sync_task: Optional[asyncio.Task] = None
        
        logger.info("Sync engine initialized with bi-directional synchronization")
    
    async def start_sync(self, continuous: bool = False):
        """
        Start synchronization process.
        
        Args:
            continuous: If True, run continuous sync loop
        """
        if self.is_syncing:
            logger.warning("Sync already in progress")
            return
        
        self.is_syncing = True
        
        try:
            if continuous:
                await self._continuous_sync_loop()
            else:
                await self._perform_sync()
        finally:
            self.is_syncing = False
    
    async def stop_sync(self):
        """Stop synchronization process."""
        self.is_syncing = False
        
        if self.sync_task and not self.sync_task.done():
            self.sync_task.cancel()
            try:
                await self.sync_task
            except asyncio.CancelledError:
                pass
        
        logger.info("Sync engine stopped")
    
    async def _continuous_sync_loop(self):
        """Run continuous synchronization loop."""
        logger.info(f"Starting continuous sync with {self.config.sync_interval_seconds}s interval")
        
        while self.is_syncing:
            try:
                await self._perform_sync()
                await asyncio.sleep(self.config.sync_interval_seconds)
            except Exception as e:
                logger.error(f"Sync error: {e}")
                await asyncio.sleep(30)  # Wait before retry
    
    async def _perform_sync(self):
        """Perform single synchronization cycle."""
        start_time = datetime.now()
        logger.info("Starting synchronization cycle")
        
        try:
            # Update metrics
            self.state_manager.update_metrics(
                sync_duration=0,
                total_entities=0,
                synced_entities=0,
                conflicts_detected=0,
                conflicts_resolved=0,
                errors_encountered=0
            )
            
            # Detect changes in both systems
            aai_changes = await self.change_detector.detect_aai_changes()
            notion_changes = await self.change_detector.detect_notion_changes(self.notion_client)
            
            all_changes = self._merge_change_lists(aai_changes, notion_changes)
            
            self.state_manager.update_metrics(total_entities=len(all_changes))
            
            # Process each changed entity
            for entity in all_changes:
                try:
                    await self._sync_entity(entity)
                    self.state_manager.update_metrics(
                        synced_entities=self.state_manager.metrics.synced_entities + 1
                    )
                except Exception as e:
                    logger.error(f"Failed to sync entity {entity.entity_id}: {e}")
                    self.state_manager.update_metrics(
                        errors_encountered=self.state_manager.metrics.errors_encountered + 1
                    )
            
            # Calculate final metrics
            duration = (datetime.now() - start_time).total_seconds()
            self.state_manager.update_metrics(
                sync_duration=duration,
                last_sync_time=datetime.now()
            )
            
            logger.info(f"Sync completed in {duration:.2f}s - "
                       f"Success rate: {self.state_manager.metrics.success_rate:.1f}%")
            
        except Exception as e:
            logger.error(f"Sync cycle failed: {e}")
            raise
    
    async def _sync_entity(self, entity: SyncEntity):
        """
        Synchronize a single entity.
        
        Args:
            entity: Entity to synchronize
        """
        # Check for conflicts
        if self.conflict_resolver.detect_conflict(entity):
            self.state_manager.update_metrics(
                conflicts_detected=self.state_manager.metrics.conflicts_detected + 1
            )
            
            # Resolve conflict
            direction, reason = self.conflict_resolver.resolve_conflict(entity)
            
            if direction:
                self.state_manager.update_metrics(
                    conflicts_resolved=self.state_manager.metrics.conflicts_resolved + 1
                )
                
                # Apply resolution
                if direction == SyncDirection.AAI_TO_NOTION:
                    await self._sync_to_notion(entity)
                elif direction == SyncDirection.NOTION_TO_AAI:
                    await self._sync_to_aai(entity)
                elif direction == SyncDirection.BIDIRECTIONAL:
                    # Merge operation (simplified)
                    await self._merge_entity(entity)
        else:
            # No conflict, sync based on modification times
            if entity.last_modified_aai and (not entity.last_modified_notion or 
                entity.last_modified_aai > entity.last_modified_notion):
                await self._sync_to_notion(entity)
            elif entity.last_modified_notion:
                await self._sync_to_aai(entity)
        
        # Update entity status
        entity.sync_status = SyncStatus.COMPLETED
        self.state_manager.update_entity(entity)
    
    async def _sync_to_notion(self, entity: SyncEntity):
        """
        Sync entity from AAI to Notion.
        
        Args:
            entity: Entity to sync
        """
        if not entity.aai_path:
            logger.warning(f"No AAI path for entity {entity.entity_id}")
            return
        
        # Read AAI content
        aai_path = Path(entity.aai_path)
        if not aai_path.exists():
            logger.warning(f"AAI file not found: {entity.aai_path}")
            return
        
        with open(aai_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Create or update Notion page
        if entity.notion_id:
            # Update existing page
            await self._update_notion_page(entity.notion_id, entity.title, content)
        else:
            # Create new page
            notion_id = await self._create_notion_page(entity.title, content)
            entity.notion_id = notion_id
        
        entity.last_modified_notion = datetime.now()
        logger.debug(f"Synced to Notion: {entity.entity_id}")
    
    async def _sync_to_aai(self, entity: SyncEntity):
        """
        Sync entity from Notion to AAI.
        
        Args:
            entity: Entity to sync
        """
        if not entity.notion_id:
            logger.warning(f"No Notion ID for entity {entity.entity_id}")
            return
        
        # Fetch Notion page content
        page_data = await self.notion_client.get_page(entity.notion_id)
        
        # Convert to markdown (simplified)
        content = self._notion_to_markdown(page_data)
        
        # Determine AAI path if not set
        if not entity.aai_path:
            entity.aai_path = str(
                Path("/mnt/c/Users/Brandon/AAI/Implementation-Projects/Notion-Integration/synced") /
                f"{entity.title}.md"
            )
        
        # Write to AAI
        aai_path = Path(entity.aai_path)
        aai_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(aai_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        entity.last_modified_aai = datetime.now()
        logger.debug(f"Synced to AAI: {entity.entity_id}")
    
    async def _merge_entity(self, entity: SyncEntity):
        """
        Merge entity changes from both sides.
        
        Args:
            entity: Entity to merge
        """
        # Simplified merge - in production, implement sophisticated merge logic
        logger.info(f"Merge operation for {entity.entity_id} - using AAI as primary")
        await self._sync_to_notion(entity)
    
    async def _create_notion_page(self, title: str, content: str) -> str:
        """
        Create new Notion page.
        
        Args:
            title: Page title
            content: Page content
            
        Returns:
            Created page ID
        """
        # Create page with content
        page_data = await self.notion_client.create_page(
            parent={"type": "workspace", "workspace": True},
            properties={
                "title": {
                    "title": [{"text": {"content": title}}]
                }
            },
            children=self._markdown_to_notion_blocks(content)
        )
        
        return page_data.get("id")
    
    async def _update_notion_page(self, page_id: str, title: str, content: str):
        """
        Update existing Notion page.
        
        Args:
            page_id: Notion page ID
            title: Updated title
            content: Updated content
        """
        # Update page properties
        await self.notion_client.update_page(
            page_id,
            properties={
                "title": {
                    "title": [{"text": {"content": title}}]
                }
            }
        )
        
        # Update page content (would need to handle blocks properly)
        # For now, this is simplified
        logger.debug(f"Updated Notion page: {page_id}")
    
    def _merge_change_lists(self, aai_changes: List[SyncEntity], 
                           notion_changes: List[SyncEntity]) -> List[SyncEntity]:
        """
        Merge change lists from AAI and Notion.
        
        Args:
            aai_changes: Changes from AAI
            notion_changes: Changes from Notion
            
        Returns:
            Merged list of unique changes
        """
        merged = {}
        
        # Add AAI changes
        for entity in aai_changes:
            merged[entity.entity_id] = entity
        
        # Merge Notion changes
        for entity in notion_changes:
            if entity.entity_id in merged:
                # Merge timestamps
                existing = merged[entity.entity_id]
                if entity.last_modified_notion:
                    existing.last_modified_notion = entity.last_modified_notion
                if entity.notion_id:
                    existing.notion_id = entity.notion_id
            else:
                merged[entity.entity_id] = entity
        
        return list(merged.values())
    
    def _notion_to_markdown(self, page_data: Dict) -> str:
        """
        Convert Notion page to markdown.
        
        Args:
            page_data: Notion page data
            
        Returns:
            Markdown content
        """
        # Simplified conversion - in production, implement full conversion
        title = self.change_detector._extract_notion_title(page_data)
        
        markdown = f"# {title}\n\n"
        markdown += f"*Synced from Notion on {datetime.now().isoformat()}*\n\n"
        
        # Add properties as metadata
        properties = page_data.get("properties", {})
        if properties:
            markdown += "## Metadata\n\n"
            for prop_name, prop_value in properties.items():
                if prop_name != "title":
                    markdown += f"- **{prop_name}**: {prop_value}\n"
        
        return markdown
    
    def _markdown_to_notion_blocks(self, markdown: str) -> List[Dict]:
        """
        Convert markdown to Notion blocks.
        
        Args:
            markdown: Markdown content
            
        Returns:
            List of Notion block objects
        """
        # Simplified conversion - in production, implement full conversion
        blocks = []
        
        lines = markdown.split('\n')
        for line in lines:
            if line.strip():
                blocks.append({
                    "object": "block",
                    "type": "paragraph",
                    "paragraph": {
                        "rich_text": [{
                            "type": "text",
                            "text": {"content": line}
                        }]
                    }
                })
        
        return blocks
    
    def get_sync_status(self) -> Dict[str, Any]:
        """
        Get current sync engine status.
        
        Returns:
            Status dictionary
        """
        metrics = self.state_manager.metrics
        
        return {
            "is_syncing": self.is_syncing,
            "total_entities": len(self.state_manager.sync_states),
            "pending_sync": len(self.state_manager.get_entities_by_status(SyncStatus.PENDING)),
            "conflicts": len(self.state_manager.get_entities_by_status(SyncStatus.CONFLICT)),
            "metrics": {
                "success_rate": f"{metrics.success_rate:.1f}%",
                "last_sync": metrics.last_sync_time.isoformat() if metrics.last_sync_time else None,
                "sync_duration": f"{metrics.sync_duration:.2f}s",
                "conflicts_resolved": metrics.conflicts_resolved,
                "errors": metrics.errors_encountered
            }
        }


async def main():
    """Main entry point for testing sync engine."""
    # Initialize sync engine
    config = SyncConfiguration(
        sync_interval_seconds=60,
        conflict_resolution_strategy="last_write_wins",
        sync_direction="bidirectional"
    )
    
    engine = SyncEngine(config)
    
    try:
        # Run single sync
        logger.info("Starting single sync cycle...")
        await engine.start_sync(continuous=False)
        
        # Display status
        status = engine.get_sync_status()
        logger.info(f"Sync status: {json.dumps(status, indent=2)}")
        
    except Exception as e:
        logger.error(f"Sync failed: {e}")
    finally:
        await engine.notion_client.close()


if __name__ == "__main__":
    asyncio.run(main())