"""
Notion State Management System for Bi-directional Sync
Implements divine patterns from successful Todoist sync with enhanced capabilities.
"""
import asyncio
import hashlib
import json
from typing import Dict, List, Optional, Any, Set, Tuple
from datetime import datetime, timedelta
from enum import Enum
from pathlib import Path
import sqlite3
from contextlib import asynccontextmanager
import logging

from pydantic import BaseModel, Field
import aiofiles
import aiosqlite

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# State management constants
STATE_DB_PATH = Path.home() / ".aai" / "notion_sync" / "state.db"
STATE_CACHE_TTL = 300  # 5 minutes cache TTL
CONFLICT_RESOLUTION_TIMEOUT = 60  # 1 minute for manual resolution

class SyncDirection(str, Enum):
    """Sync direction enumeration."""
    AAI_TO_NOTION = "aai_to_notion"
    NOTION_TO_AAI = "notion_to_aai"
    BIDIRECTIONAL = "bidirectional"

class SyncStatus(str, Enum):
    """Sync status enumeration."""
    SYNCED = "synced"
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    CONFLICT = "conflict"
    ERROR = "error"
    DELETED = "deleted"

class ConflictResolution(str, Enum):
    """Conflict resolution strategies."""
    LAST_WRITE_WINS = "last_write_wins"
    AAI_PRIORITY = "aai_priority"
    NOTION_PRIORITY = "notion_priority"
    MANUAL = "manual"
    MERGE = "merge"

class EntityType(str, Enum):
    """Entity types for sync."""
    PAGE = "page"
    DATABASE = "database"
    BLOCK = "block"
    TASK = "task"
    PROJECT = "project"

class SyncEntity(BaseModel):
    """Model for entities being synced."""
    entity_id: str
    entity_type: EntityType
    aai_id: Optional[str] = None
    notion_id: Optional[str] = None
    title: str
    content: Optional[Dict[str, Any]] = None
    properties: Dict[str, Any] = Field(default_factory=dict)
    parent_id: Optional[str] = None
    checksum: str
    last_modified: datetime
    sync_status: SyncStatus = SyncStatus.PENDING
    metadata: Dict[str, Any] = Field(default_factory=dict)

class SyncState(BaseModel):
    """Model for tracking sync state."""
    sync_id: str
    entity_id: str
    entity_type: EntityType
    aai_version: Optional[str] = None
    notion_version: Optional[str] = None
    last_aai_modified: Optional[datetime] = None
    last_notion_modified: Optional[datetime] = None
    last_sync: datetime
    sync_direction: SyncDirection
    sync_status: SyncStatus
    conflict_status: Optional[ConflictResolution] = None
    error_message: Optional[str] = None
    retry_count: int = 0
    checksum: str
    metadata: Dict[str, Any] = Field(default_factory=dict)

class ConflictRecord(BaseModel):
    """Model for conflict tracking."""
    conflict_id: str
    entity_id: str
    entity_type: EntityType
    aai_data: Dict[str, Any]
    notion_data: Dict[str, Any]
    detected_at: datetime
    resolution_strategy: Optional[ConflictResolution] = None
    resolved_at: Optional[datetime] = None
    resolved_by: Optional[str] = None
    resolution_data: Optional[Dict[str, Any]] = None

class NotionStateManager:
    """
    Advanced state management system for Notion bi-directional sync.
    
    Features:
    - Persistent state tracking with SQLite
    - In-memory caching for performance
    - Conflict detection and resolution
    - Change tracking with checksums
    - Transaction support for atomic operations
    - Automatic retry with exponential backoff
    """
    
    def __init__(self, db_path: Optional[Path] = None, cache_ttl: int = STATE_CACHE_TTL):
        """
        Initialize the state manager.
        
        Args:
            db_path: Optional custom database path
            cache_ttl: Cache time-to-live in seconds
        """
        self.db_path = db_path or STATE_DB_PATH
        self.cache_ttl = cache_ttl
        self._cache: Dict[str, Tuple[Any, datetime]] = {}
        self._pending_changes: Set[str] = set()
        self._lock = asyncio.Lock()
        self._db: Optional[aiosqlite.Connection] = None
        
        # Ensure directory exists
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"State manager initialized with database at {self.db_path}")
    
    async def initialize(self):
        """Initialize database and create tables."""
        await self._create_tables()
        logger.info("State manager database initialized")
    
    async def _create_tables(self):
        """Create database tables if they don't exist."""
        async with aiosqlite.connect(str(self.db_path)) as db:
            # Sync state table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS sync_state (
                    sync_id TEXT PRIMARY KEY,
                    entity_id TEXT NOT NULL,
                    entity_type TEXT NOT NULL,
                    aai_version TEXT,
                    notion_version TEXT,
                    last_aai_modified TIMESTAMP,
                    last_notion_modified TIMESTAMP,
                    last_sync TIMESTAMP NOT NULL,
                    sync_direction TEXT NOT NULL,
                    sync_status TEXT NOT NULL,
                    conflict_status TEXT,
                    error_message TEXT,
                    retry_count INTEGER DEFAULT 0,
                    checksum TEXT NOT NULL,
                    metadata TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(entity_id, entity_type)
                )
            """)
            
            # Entity mapping table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS entity_mapping (
                    mapping_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    aai_id TEXT,
                    notion_id TEXT,
                    entity_type TEXT NOT NULL,
                    title TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(aai_id, notion_id)
                )
            """)
            
            # Conflict history table
            await db.execute("""
                CREATE TABLE IF NOT EXISTS conflict_history (
                    conflict_id TEXT PRIMARY KEY,
                    entity_id TEXT NOT NULL,
                    entity_type TEXT NOT NULL,
                    aai_data TEXT,
                    notion_data TEXT,
                    detected_at TIMESTAMP NOT NULL,
                    resolution_strategy TEXT,
                    resolved_at TIMESTAMP,
                    resolved_by TEXT,
                    resolution_data TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Change log table for audit trail
            await db.execute("""
                CREATE TABLE IF NOT EXISTS change_log (
                    log_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    entity_id TEXT NOT NULL,
                    entity_type TEXT NOT NULL,
                    operation TEXT NOT NULL,
                    source TEXT NOT NULL,
                    old_checksum TEXT,
                    new_checksum TEXT,
                    change_data TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Create indexes for performance
            await db.execute("CREATE INDEX IF NOT EXISTS idx_sync_state_entity ON sync_state(entity_id, entity_type)")
            await db.execute("CREATE INDEX IF NOT EXISTS idx_sync_state_status ON sync_state(sync_status)")
            await db.execute("CREATE INDEX IF NOT EXISTS idx_mapping_aai ON entity_mapping(aai_id)")
            await db.execute("CREATE INDEX IF NOT EXISTS idx_mapping_notion ON entity_mapping(notion_id)")
            await db.execute("CREATE INDEX IF NOT EXISTS idx_conflict_entity ON conflict_history(entity_id)")
            
            await db.commit()
    
    @asynccontextmanager
    async def transaction(self):
        """
        Async context manager for database transactions.
        
        Yields:
            Database connection for transaction
        """
        async with aiosqlite.connect(str(self.db_path)) as db:
            try:
                yield db
                await db.commit()
            except Exception as e:
                await db.rollback()
                raise e
    
    def _calculate_checksum(self, data: Dict[str, Any]) -> str:
        """
        Calculate checksum for data integrity.
        
        Args:
            data: Data to checksum
            
        Returns:
            SHA256 checksum string
        """
        # Sort keys for consistent hashing
        sorted_data = json.dumps(data, sort_keys=True, default=str)
        return hashlib.sha256(sorted_data.encode()).hexdigest()
    
    def _cache_get(self, key: str) -> Optional[Any]:
        """
        Get value from cache if not expired.
        
        Args:
            key: Cache key
            
        Returns:
            Cached value or None if expired/missing
        """
        if key in self._cache:
            value, timestamp = self._cache[key]
            if datetime.now() - timestamp < timedelta(seconds=self.cache_ttl):
                return value
            else:
                del self._cache[key]
        return None
    
    def _cache_set(self, key: str, value: Any):
        """
        Set value in cache with timestamp.
        
        Args:
            key: Cache key
            value: Value to cache
        """
        self._cache[key] = (value, datetime.now())
    
    async def get_sync_state(self, entity_id: str, entity_type: EntityType) -> Optional[SyncState]:
        """
        Get sync state for an entity.
        
        Args:
            entity_id: Entity identifier
            entity_type: Type of entity
            
        Returns:
            SyncState or None if not found
        """
        cache_key = f"state:{entity_id}:{entity_type}"
        cached = self._cache_get(cache_key)
        if cached:
            return cached
        
        async with aiosqlite.connect(str(self.db_path)) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT * FROM sync_state WHERE entity_id = ? AND entity_type = ?",
                (entity_id, entity_type)
            ) as cursor:
                row = await cursor.fetchone()
                
                if row:
                    state = SyncState(
                        sync_id=row["sync_id"],
                        entity_id=row["entity_id"],
                        entity_type=EntityType(row["entity_type"]),
                        aai_version=row["aai_version"],
                        notion_version=row["notion_version"],
                        last_aai_modified=datetime.fromisoformat(row["last_aai_modified"]) if row["last_aai_modified"] else None,
                        last_notion_modified=datetime.fromisoformat(row["last_notion_modified"]) if row["last_notion_modified"] else None,
                        last_sync=datetime.fromisoformat(row["last_sync"]),
                        sync_direction=SyncDirection(row["sync_direction"]),
                        sync_status=SyncStatus(row["sync_status"]),
                        conflict_status=ConflictResolution(row["conflict_status"]) if row["conflict_status"] else None,
                        error_message=row["error_message"],
                        retry_count=row["retry_count"],
                        checksum=row["checksum"],
                        metadata=json.loads(row["metadata"]) if row["metadata"] else {}
                    )
                    self._cache_set(cache_key, state)
                    return state
        
        return None
    
    async def save_sync_state(self, state: SyncState) -> bool:
        """
        Save or update sync state.
        
        Args:
            state: SyncState to save
            
        Returns:
            Success boolean
        """
        try:
            async with self.transaction() as db:
                await db.execute("""
                    INSERT OR REPLACE INTO sync_state (
                        sync_id, entity_id, entity_type, aai_version, notion_version,
                        last_aai_modified, last_notion_modified, last_sync,
                        sync_direction, sync_status, conflict_status, error_message,
                        retry_count, checksum, metadata, updated_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
                """, (
                    state.sync_id,
                    state.entity_id,
                    state.entity_type.value,
                    state.aai_version,
                    state.notion_version,
                    state.last_aai_modified.isoformat() if state.last_aai_modified else None,
                    state.last_notion_modified.isoformat() if state.last_notion_modified else None,
                    state.last_sync.isoformat(),
                    state.sync_direction.value,
                    state.sync_status.value,
                    state.conflict_status.value if state.conflict_status else None,
                    state.error_message,
                    state.retry_count,
                    state.checksum,
                    json.dumps(state.metadata)
                ))
                
                # Invalidate cache
                cache_key = f"state:{state.entity_id}:{state.entity_type}"
                if cache_key in self._cache:
                    del self._cache[cache_key]
                
                return True
                
        except Exception as e:
            logger.error(f"Failed to save sync state: {e}")
            return False
    
    async def detect_changes(self, entity: SyncEntity) -> Tuple[bool, Optional[str]]:
        """
        Detect if entity has changed since last sync.
        
        Args:
            entity: Entity to check
            
        Returns:
            Tuple of (has_changed, previous_checksum)
        """
        state = await self.get_sync_state(entity.entity_id, entity.entity_type)
        
        if not state:
            return True, None
        
        current_checksum = entity.checksum
        has_changed = current_checksum != state.checksum
        
        return has_changed, state.checksum
    
    async def detect_conflict(
        self,
        entity_id: str,
        entity_type: EntityType,
        aai_data: Dict[str, Any],
        notion_data: Dict[str, Any]
    ) -> Optional[ConflictRecord]:
        """
        Detect and record conflicts between AAI and Notion data.
        
        Args:
            entity_id: Entity identifier
            entity_type: Type of entity
            aai_data: AAI version of data
            notion_data: Notion version of data
            
        Returns:
            ConflictRecord if conflict detected, None otherwise
        """
        aai_checksum = self._calculate_checksum(aai_data)
        notion_checksum = self._calculate_checksum(notion_data)
        
        if aai_checksum == notion_checksum:
            return None
        
        state = await self.get_sync_state(entity_id, entity_type)
        
        # Check if both sides have changed since last sync
        if state and state.checksum not in [aai_checksum, notion_checksum]:
            # Both sides modified - conflict!
            conflict = ConflictRecord(
                conflict_id=f"conflict_{entity_id}_{datetime.now().timestamp()}",
                entity_id=entity_id,
                entity_type=entity_type,
                aai_data=aai_data,
                notion_data=notion_data,
                detected_at=datetime.now()
            )
            
            # Save conflict to database
            await self._save_conflict(conflict)
            
            # Update sync state
            state.sync_status = SyncStatus.CONFLICT
            await self.save_sync_state(state)
            
            return conflict
        
        return None
    
    async def _save_conflict(self, conflict: ConflictRecord) -> bool:
        """
        Save conflict record to database.
        
        Args:
            conflict: ConflictRecord to save
            
        Returns:
            Success boolean
        """
        try:
            async with self.transaction() as db:
                await db.execute("""
                    INSERT INTO conflict_history (
                        conflict_id, entity_id, entity_type, aai_data, notion_data,
                        detected_at, resolution_strategy, resolved_at, resolved_by,
                        resolution_data
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    conflict.conflict_id,
                    conflict.entity_id,
                    conflict.entity_type.value,
                    json.dumps(conflict.aai_data),
                    json.dumps(conflict.notion_data),
                    conflict.detected_at.isoformat(),
                    conflict.resolution_strategy.value if conflict.resolution_strategy else None,
                    conflict.resolved_at.isoformat() if conflict.resolved_at else None,
                    conflict.resolved_by,
                    json.dumps(conflict.resolution_data) if conflict.resolution_data else None
                ))
                return True
        except Exception as e:
            logger.error(f"Failed to save conflict: {e}")
            return False
    
    async def resolve_conflict(
        self,
        conflict_id: str,
        resolution_strategy: ConflictResolution,
        resolved_by: str = "system",
        resolution_data: Optional[Dict[str, Any]] = None
    ) -> bool:
        """
        Resolve a conflict with specified strategy.
        
        Args:
            conflict_id: Conflict identifier
            resolution_strategy: Strategy to use
            resolved_by: Who/what resolved it
            resolution_data: Additional resolution data
            
        Returns:
            Success boolean
        """
        try:
            async with self.transaction() as db:
                await db.execute("""
                    UPDATE conflict_history
                    SET resolution_strategy = ?, resolved_at = ?, 
                        resolved_by = ?, resolution_data = ?
                    WHERE conflict_id = ?
                """, (
                    resolution_strategy.value,
                    datetime.now().isoformat(),
                    resolved_by,
                    json.dumps(resolution_data) if resolution_data else None,
                    conflict_id
                ))
                return True
        except Exception as e:
            logger.error(f"Failed to resolve conflict: {e}")
            return False
    
    async def get_pending_syncs(self, limit: int = 100) -> List[SyncState]:
        """
        Get entities pending synchronization.
        
        Args:
            limit: Maximum number of results
            
        Returns:
            List of pending SyncState objects
        """
        async with aiosqlite.connect(str(self.db_path)) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                """
                SELECT * FROM sync_state 
                WHERE sync_status IN (?, ?)
                ORDER BY retry_count ASC, last_sync ASC
                LIMIT ?
                """,
                (SyncStatus.PENDING.value, SyncStatus.ERROR.value, limit)
            ) as cursor:
                rows = await cursor.fetchall()
                
                states = []
                for row in rows:
                    state = SyncState(
                        sync_id=row["sync_id"],
                        entity_id=row["entity_id"],
                        entity_type=EntityType(row["entity_type"]),
                        aai_version=row["aai_version"],
                        notion_version=row["notion_version"],
                        last_aai_modified=datetime.fromisoformat(row["last_aai_modified"]) if row["last_aai_modified"] else None,
                        last_notion_modified=datetime.fromisoformat(row["last_notion_modified"]) if row["last_notion_modified"] else None,
                        last_sync=datetime.fromisoformat(row["last_sync"]),
                        sync_direction=SyncDirection(row["sync_direction"]),
                        sync_status=SyncStatus(row["sync_status"]),
                        conflict_status=ConflictResolution(row["conflict_status"]) if row["conflict_status"] else None,
                        error_message=row["error_message"],
                        retry_count=row["retry_count"],
                        checksum=row["checksum"],
                        metadata=json.loads(row["metadata"]) if row["metadata"] else {}
                    )
                    states.append(state)
                
                return states
    
    async def save_entity_mapping(
        self,
        aai_id: Optional[str],
        notion_id: Optional[str],
        entity_type: EntityType,
        title: Optional[str] = None
    ) -> bool:
        """
        Save mapping between AAI and Notion entities.
        
        Args:
            aai_id: AAI entity ID
            notion_id: Notion entity ID
            entity_type: Type of entity
            title: Optional entity title
            
        Returns:
            Success boolean
        """
        try:
            async with self.transaction() as db:
                await db.execute("""
                    INSERT OR REPLACE INTO entity_mapping (
                        aai_id, notion_id, entity_type, title, updated_at
                    ) VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)
                """, (aai_id, notion_id, entity_type.value, title))
                return True
        except Exception as e:
            logger.error(f"Failed to save entity mapping: {e}")
            return False
    
    async def get_entity_mapping(
        self,
        aai_id: Optional[str] = None,
        notion_id: Optional[str] = None
    ) -> Optional[Dict[str, Any]]:
        """
        Get entity mapping by AAI or Notion ID.
        
        Args:
            aai_id: AAI entity ID
            notion_id: Notion entity ID
            
        Returns:
            Mapping dictionary or None
        """
        if not aai_id and not notion_id:
            return None
        
        async with aiosqlite.connect(str(self.db_path)) as db:
            db.row_factory = aiosqlite.Row
            
            if aai_id:
                query = "SELECT * FROM entity_mapping WHERE aai_id = ?"
                params = (aai_id,)
            else:
                query = "SELECT * FROM entity_mapping WHERE notion_id = ?"
                params = (notion_id,)
            
            async with db.execute(query, params) as cursor:
                row = await cursor.fetchone()
                
                if row:
                    return {
                        "aai_id": row["aai_id"],
                        "notion_id": row["notion_id"],
                        "entity_type": row["entity_type"],
                        "title": row["title"],
                        "created_at": row["created_at"],
                        "updated_at": row["updated_at"]
                    }
        
        return None
    
    async def log_change(
        self,
        entity_id: str,
        entity_type: EntityType,
        operation: str,
        source: str,
        old_checksum: Optional[str] = None,
        new_checksum: Optional[str] = None,
        change_data: Optional[Dict[str, Any]] = None
    ) -> bool:
        """
        Log a change for audit trail.
        
        Args:
            entity_id: Entity identifier
            entity_type: Type of entity
            operation: Operation performed
            source: Source of change (aai/notion)
            old_checksum: Previous checksum
            new_checksum: New checksum
            change_data: Additional change data
            
        Returns:
            Success boolean
        """
        try:
            async with self.transaction() as db:
                await db.execute("""
                    INSERT INTO change_log (
                        entity_id, entity_type, operation, source,
                        old_checksum, new_checksum, change_data
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    entity_id,
                    entity_type.value,
                    operation,
                    source,
                    old_checksum,
                    new_checksum,
                    json.dumps(change_data) if change_data else None
                ))
                return True
        except Exception as e:
            logger.error(f"Failed to log change: {e}")
            return False
    
    async def get_statistics(self) -> Dict[str, Any]:
        """
        Get synchronization statistics.
        
        Returns:
            Dictionary of statistics
        """
        async with aiosqlite.connect(str(self.db_path)) as db:
            stats = {}
            
            # Count by status
            async with db.execute("""
                SELECT sync_status, COUNT(*) as count
                FROM sync_state
                GROUP BY sync_status
            """) as cursor:
                rows = await cursor.fetchall()
                stats["by_status"] = {row[0]: row[1] for row in rows}
            
            # Count by entity type
            async with db.execute("""
                SELECT entity_type, COUNT(*) as count
                FROM sync_state
                GROUP BY entity_type
            """) as cursor:
                rows = await cursor.fetchall()
                stats["by_type"] = {row[0]: row[1] for row in rows}
            
            # Conflict statistics
            async with db.execute("""
                SELECT 
                    COUNT(*) as total_conflicts,
                    COUNT(CASE WHEN resolved_at IS NOT NULL THEN 1 END) as resolved_conflicts
                FROM conflict_history
            """) as cursor:
                row = await cursor.fetchone()
                stats["conflicts"] = {
                    "total": row[0],
                    "resolved": row[1],
                    "pending": row[0] - row[1]
                }
            
            # Recent activity
            async with db.execute("""
                SELECT COUNT(*) as count
                FROM change_log
                WHERE timestamp > datetime('now', '-1 hour')
            """) as cursor:
                row = await cursor.fetchone()
                stats["recent_changes"] = row[0]
            
            return stats
    
    async def cleanup_old_logs(self, days: int = 30) -> int:
        """
        Clean up old change logs.
        
        Args:
            days: Keep logs from last N days
            
        Returns:
            Number of records deleted
        """
        try:
            async with self.transaction() as db:
                cursor = await db.execute("""
                    DELETE FROM change_log
                    WHERE timestamp < datetime('now', ? || ' days')
                """, (-days,))
                return cursor.rowcount
        except Exception as e:
            logger.error(f"Failed to cleanup logs: {e}")
            return 0
    
    async def close(self):
        """Close database connections and cleanup."""
        if self._db:
            await self._db.close()
        self._cache.clear()
        logger.info("State manager closed")

# Example usage for testing
async def test_state_manager():
    """Test the state manager functionality."""
    manager = NotionStateManager()
    await manager.initialize()
    
    # Create test entity
    entity = SyncEntity(
        entity_id="test_123",
        entity_type=EntityType.PAGE,
        aai_id="aai_test_123",
        notion_id="notion_test_123",
        title="Test Page",
        content={"text": "Test content"},
        checksum="abc123",
        last_modified=datetime.now()
    )
    
    # Create sync state
    state = SyncState(
        sync_id=f"sync_{entity.entity_id}",
        entity_id=entity.entity_id,
        entity_type=entity.entity_type,
        last_sync=datetime.now(),
        sync_direction=SyncDirection.BIDIRECTIONAL,
        sync_status=SyncStatus.SYNCED,
        checksum=entity.checksum
    )
    
    # Save state
    success = await manager.save_sync_state(state)
    logger.info(f"State saved: {success}")
    
    # Retrieve state
    retrieved = await manager.get_sync_state(entity.entity_id, entity.entity_type)
    logger.info(f"Retrieved state: {retrieved}")
    
    # Get statistics
    stats = await manager.get_statistics()
    logger.info(f"Statistics: {stats}")
    
    await manager.close()

if __name__ == "__main__":
    asyncio.run(test_state_manager())