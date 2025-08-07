"""
Comprehensive Unit Tests for Notion Sync Engine
Following AAI testing standards with 95%+ coverage target

Tests cover state management, change detection, conflict resolution,
and bi-directional synchronization operations.

Created: 2025-08-06
Author: AAI Intelligence Framework - Hephaestus Forge Standards
"""

import pytest
import asyncio
import json
import tempfile
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import Mock, AsyncMock, patch, MagicMock
from typing import Dict, List, Any

# Import modules to test
from sync_engine import (
    SyncEngine, StateManager, ChangeDetector, ConflictResolver,
    SyncEntity, SyncMetrics, SyncStatus, SyncDirection, 
    ConflictResolution, NotionObjectType
)
from models import SyncConfiguration


class TestSyncEntity:
    """Test SyncEntity dataclass functionality."""
    
    def test_entity_creation(self):
        """Test creating a sync entity with default values."""
        entity = SyncEntity(
            entity_id="test_123",
            title="Test Entity"
        )
        
        assert entity.entity_id == "test_123"
        assert entity.title == "Test Entity"
        assert entity.sync_status == SyncStatus.PENDING
        assert entity.notion_id is None
        assert entity.aai_path is None
    
    def test_calculate_hash(self):
        """Test content hash calculation."""
        entity = SyncEntity(entity_id="test")
        content = "Test content for hashing"
        
        hash_value = entity.calculate_hash(content)
        
        assert len(hash_value) == 32  # MD5 hash length
        assert hash_value == entity.calculate_hash(content)  # Consistent
    
    def test_has_changed(self):
        """Test change detection based on hash."""
        entity = SyncEntity(
            entity_id="test",
            content_hash="abc123"
        )
        
        assert entity.has_changed("xyz789") is True
        assert entity.has_changed("abc123") is False
    
    def test_entity_with_timestamps(self):
        """Test entity with timestamp handling."""
        now = datetime.now()
        entity = SyncEntity(
            entity_id="test",
            last_modified_aai=now,
            last_modified_notion=now + timedelta(hours=1)
        )
        
        assert entity.last_modified_aai == now
        assert entity.last_modified_notion > entity.last_modified_aai


class TestSyncMetrics:
    """Test SyncMetrics functionality."""
    
    def test_metrics_initialization(self):
        """Test metrics with default values."""
        metrics = SyncMetrics()
        
        assert metrics.total_entities == 0
        assert metrics.synced_entities == 0
        assert metrics.success_rate == 0.0
        assert metrics.conflicts_detected == 0
    
    def test_calculate_success_rate(self):
        """Test success rate calculation."""
        metrics = SyncMetrics(
            total_entities=100,
            synced_entities=95
        )
        
        metrics.calculate_success_rate()
        
        assert metrics.success_rate == 95.0
    
    def test_success_rate_with_zero_entities(self):
        """Test success rate with no entities."""
        metrics = SyncMetrics()
        
        metrics.calculate_success_rate()
        
        assert metrics.success_rate == 0.0


class TestStateManager:
    """Test StateManager functionality."""
    
    @pytest.fixture
    def temp_state_file(self):
        """Create temporary state file for testing."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            temp_path = f.name
        yield temp_path
        # Cleanup
        Path(temp_path).unlink(missing_ok=True)
    
    def test_state_manager_initialization(self, temp_state_file):
        """Test state manager initialization."""
        manager = StateManager(temp_state_file)
        
        assert len(manager.sync_states) == 0
        assert isinstance(manager.metrics, SyncMetrics)
        assert manager.state_file == Path(temp_state_file)
    
    def test_save_and_load_state(self, temp_state_file):
        """Test saving and loading state persistence."""
        manager = StateManager(temp_state_file)
        
        # Add test entity
        entity = SyncEntity(
            entity_id="test_123",
            title="Test Entity",
            notion_id="notion_456",
            sync_status=SyncStatus.COMPLETED,
            last_modified_aai=datetime.now()
        )
        manager.update_entity(entity)
        
        # Save state
        manager.save_state()
        
        # Create new manager to load state
        new_manager = StateManager(temp_state_file)
        
        assert len(new_manager.sync_states) == 1
        loaded_entity = new_manager.get_entity("test_123")
        assert loaded_entity is not None
        assert loaded_entity.title == "Test Entity"
        assert loaded_entity.notion_id == "notion_456"
        assert loaded_entity.sync_status == SyncStatus.COMPLETED
    
    def test_get_entity(self, temp_state_file):
        """Test getting entity by ID."""
        manager = StateManager(temp_state_file)
        
        entity = SyncEntity(entity_id="test_123", title="Test")
        manager.update_entity(entity)
        
        retrieved = manager.get_entity("test_123")
        assert retrieved is not None
        assert retrieved.title == "Test"
        
        assert manager.get_entity("nonexistent") is None
    
    def test_remove_entity(self, temp_state_file):
        """Test removing entity."""
        manager = StateManager(temp_state_file)
        
        entity = SyncEntity(entity_id="test_123", title="Test")
        manager.update_entity(entity)
        assert len(manager.sync_states) == 1
        
        manager.remove_entity("test_123")
        assert len(manager.sync_states) == 0
        assert manager.get_entity("test_123") is None
    
    def test_get_entities_by_status(self, temp_state_file):
        """Test filtering entities by sync status."""
        manager = StateManager(temp_state_file)
        
        # Add entities with different statuses
        manager.update_entity(SyncEntity(
            entity_id="1", sync_status=SyncStatus.PENDING
        ))
        manager.update_entity(SyncEntity(
            entity_id="2", sync_status=SyncStatus.COMPLETED
        ))
        manager.update_entity(SyncEntity(
            entity_id="3", sync_status=SyncStatus.PENDING
        ))
        
        pending = manager.get_entities_by_status(SyncStatus.PENDING)
        assert len(pending) == 2
        
        completed = manager.get_entities_by_status(SyncStatus.COMPLETED)
        assert len(completed) == 1
    
    def test_update_metrics(self, temp_state_file):
        """Test updating sync metrics."""
        manager = StateManager(temp_state_file)
        
        manager.update_metrics(
            total_entities=10,
            synced_entities=8,
            conflicts_detected=2
        )
        
        assert manager.metrics.total_entities == 10
        assert manager.metrics.synced_entities == 8
        assert manager.metrics.conflicts_detected == 2
        assert manager.metrics.success_rate == 80.0


class TestChangeDetector:
    """Test ChangeDetector functionality."""
    
    @pytest.fixture
    def state_manager(self):
        """Create state manager for testing."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            manager = StateManager(f.name)
        yield manager
        Path(f.name).unlink(missing_ok=True)
    
    @pytest.fixture
    def temp_aai_file(self):
        """Create temporary AAI file for testing."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            f.write("# Test Document\n\nTest content")
            temp_path = f.name
        yield temp_path
        Path(temp_path).unlink(missing_ok=True)
    
    @pytest.mark.asyncio
    async def test_detect_aai_changes_new_file(self, state_manager, temp_aai_file):
        """Test detecting new file in AAI."""
        detector = ChangeDetector(state_manager)
        
        changes = await detector.detect_aai_changes([temp_aai_file])
        
        assert len(changes) == 1
        entity = changes[0]
        assert entity.aai_path == temp_aai_file
        assert entity.sync_status == SyncStatus.PENDING
        assert entity.title == Path(temp_aai_file).stem
    
    @pytest.mark.asyncio
    async def test_detect_aai_changes_modified_file(self, state_manager, temp_aai_file):
        """Test detecting modified file in AAI."""
        detector = ChangeDetector(state_manager)
        
        # Initial detection
        changes1 = await detector.detect_aai_changes([temp_aai_file])
        assert len(changes1) == 1
        initial_entity = changes1[0]
        initial_hash = initial_entity.content_hash
        
        # Save entity to state
        state_manager.update_entity(initial_entity)
        
        # Modify file
        with open(temp_aai_file, 'w') as f:
            f.write("# Modified Document\n\nModified content")
        
        # Detect changes again
        changes2 = await detector.detect_aai_changes([temp_aai_file])
        assert len(changes2) == 1
        modified_entity = changes2[0]
        assert modified_entity.content_hash != initial_hash
        assert modified_entity.sync_status == SyncStatus.PENDING
    
    @pytest.mark.asyncio
    async def test_detect_notion_changes(self, state_manager):
        """Test detecting changes from Notion."""
        detector = ChangeDetector(state_manager)
        
        # Mock Notion client
        mock_client = AsyncMock()
        mock_client.search.return_value = {
            "results": [
                {
                    "id": "notion_123",
                    "last_edited_time": "2025-01-01T12:00:00.000Z",
                    "properties": {
                        "Name": {
                            "type": "title",
                            "title": [{"plain_text": "Test Page"}]
                        }
                    }
                }
            ]
        }
        
        changes = await detector.detect_notion_changes(mock_client)
        
        assert len(changes) == 1
        entity = changes[0]
        assert entity.notion_id == "notion_123"
        assert entity.title == "Test Page"
        assert entity.sync_status == SyncStatus.PENDING
    
    def test_generate_entity_id(self, state_manager):
        """Test entity ID generation."""
        detector = ChangeDetector(state_manager)
        
        id1 = detector._generate_entity_id("test_string")
        id2 = detector._generate_entity_id("test_string")
        id3 = detector._generate_entity_id("different_string")
        
        assert len(id1) == 16
        assert id1 == id2  # Same input produces same ID
        assert id1 != id3  # Different input produces different ID
    
    def test_determine_entity_type(self, state_manager):
        """Test entity type determination from file path."""
        detector = ChangeDetector(state_manager)
        
        assert detector._determine_entity_type(Path("test.md")) == NotionObjectType.PAGE
        assert detector._determine_entity_type(Path("test.py")) == NotionObjectType.BLOCK
        assert detector._determine_entity_type(Path("test.json")) == NotionObjectType.BLOCK


class TestConflictResolver:
    """Test ConflictResolver functionality."""
    
    def test_conflict_resolver_initialization(self):
        """Test conflict resolver initialization."""
        resolver = ConflictResolver(ConflictResolution.AAI_WINS)
        
        assert resolver.default_strategy == ConflictResolution.AAI_WINS
        assert len(resolver.conflict_log) == 0
    
    def test_detect_conflict_no_timestamps(self):
        """Test conflict detection with missing timestamps."""
        resolver = ConflictResolver()
        
        entity = SyncEntity(entity_id="test")
        assert resolver.detect_conflict(entity) is False
        
        entity.last_modified_aai = datetime.now()
        assert resolver.detect_conflict(entity) is False
    
    def test_detect_conflict_with_timestamps(self):
        """Test conflict detection with both timestamps."""
        resolver = ConflictResolver()
        
        now = datetime.now()
        entity = SyncEntity(
            entity_id="test",
            last_modified_aai=now,
            last_modified_notion=now + timedelta(minutes=1)
        )
        
        assert resolver.detect_conflict(entity) is True
    
    def test_detect_conflict_same_time(self):
        """Test conflict detection with same timestamp."""
        resolver = ConflictResolver()
        
        now = datetime.now()
        entity = SyncEntity(
            entity_id="test",
            last_modified_aai=now,
            last_modified_notion=now + timedelta(seconds=2)
        )
        
        # Within 5 seconds, considered same change
        assert resolver.detect_conflict(entity) is False
    
    def test_resolve_conflict_last_write_wins(self):
        """Test conflict resolution with last write wins strategy."""
        resolver = ConflictResolver(ConflictResolution.LAST_WRITE_WINS)
        
        now = datetime.now()
        entity = SyncEntity(
            entity_id="test",
            last_modified_aai=now + timedelta(minutes=2),
            last_modified_notion=now
        )
        
        direction, reason = resolver.resolve_conflict(entity)
        
        assert direction == SyncDirection.AAI_TO_NOTION
        assert "AAI has more recent changes" in reason
    
    def test_resolve_conflict_aai_wins(self):
        """Test conflict resolution with AAI wins strategy."""
        resolver = ConflictResolver(ConflictResolution.AAI_WINS)
        
        entity = SyncEntity(entity_id="test")
        
        direction, reason = resolver.resolve_conflict(
            entity, strategy=ConflictResolution.AAI_WINS
        )
        
        assert direction == SyncDirection.AAI_TO_NOTION
        assert "AAI priority" in reason
    
    def test_resolve_conflict_notion_wins(self):
        """Test conflict resolution with Notion wins strategy."""
        resolver = ConflictResolver(ConflictResolution.NOTION_WINS)
        
        entity = SyncEntity(entity_id="test")
        
        direction, reason = resolver.resolve_conflict(
            entity, strategy=ConflictResolution.NOTION_WINS
        )
        
        assert direction == SyncDirection.NOTION_TO_AAI
        assert "Notion priority" in reason
    
    def test_resolve_conflict_manual(self):
        """Test conflict resolution with manual strategy."""
        resolver = ConflictResolver(ConflictResolution.MANUAL)
        
        entity = SyncEntity(entity_id="test")
        
        direction, reason = resolver.resolve_conflict(entity)
        
        assert direction is None
        assert "Manual resolution required" in reason
        assert entity.sync_status == SyncStatus.CONFLICT
        assert entity.conflict_data is not None
    
    def test_get_conflict_history(self):
        """Test getting conflict resolution history."""
        resolver = ConflictResolver()
        
        # Resolve some conflicts
        entity1 = SyncEntity(
            entity_id="test1",
            last_modified_aai=datetime.now(),
            last_modified_notion=datetime.now()
        )
        entity2 = SyncEntity(
            entity_id="test2",
            last_modified_aai=datetime.now(),
            last_modified_notion=datetime.now()
        )
        
        resolver.resolve_conflict(entity1)
        resolver.resolve_conflict(entity2)
        
        history = resolver.get_conflict_history()
        assert len(history) == 2
        
        test1_history = resolver.get_conflict_history("test1")
        assert len(test1_history) == 1
        assert test1_history[0]["entity_id"] == "test1"


class TestSyncEngine:
    """Test SyncEngine main functionality."""
    
    @pytest.fixture
    def mock_notion_client(self):
        """Create mock Notion client."""
        client = AsyncMock()
        client.close = AsyncMock()
        client.search = AsyncMock(return_value={"results": []})
        client.query_database = AsyncMock(return_value={"results": []})
        client.get_page = AsyncMock()
        client.create_page = AsyncMock(return_value={"id": "new_page_123"})
        client.update_page = AsyncMock()
        return client
    
    @pytest.fixture
    def sync_engine(self, mock_notion_client):
        """Create sync engine with mocked client."""
        config = SyncConfiguration(
            sync_interval_seconds=60,
            conflict_resolution_strategy="last_write_wins"
        )
        engine = SyncEngine(config)
        engine.notion_client = mock_notion_client
        return engine
    
    def test_sync_engine_initialization(self):
        """Test sync engine initialization."""
        config = SyncConfiguration(
            sync_interval_seconds=30,
            conflict_resolution_strategy="aai_priority"
        )
        
        engine = SyncEngine(config)
        
        assert engine.config.sync_interval_seconds == 30
        assert engine.is_syncing is False
        assert isinstance(engine.state_manager, StateManager)
        assert isinstance(engine.change_detector, ChangeDetector)
        assert isinstance(engine.conflict_resolver, ConflictResolver)
    
    @pytest.mark.asyncio
    async def test_start_stop_sync(self, sync_engine):
        """Test starting and stopping sync."""
        # Mock the sync loop to avoid infinite loop
        sync_engine._perform_sync = AsyncMock()
        
        # Start sync
        task = asyncio.create_task(sync_engine.start_sync(continuous=False))
        await asyncio.sleep(0.1)
        
        assert sync_engine.is_syncing is True
        
        # Stop sync
        await sync_engine.stop_sync()
        await task
        
        assert sync_engine.is_syncing is False
    
    @pytest.mark.asyncio
    async def test_perform_sync(self, sync_engine):
        """Test performing single sync cycle."""
        # Mock change detection
        sync_engine.change_detector.detect_aai_changes = AsyncMock(
            return_value=[
                SyncEntity(
                    entity_id="test1",
                    title="Test 1",
                    sync_status=SyncStatus.PENDING
                )
            ]
        )
        sync_engine.change_detector.detect_notion_changes = AsyncMock(
            return_value=[]
        )
        
        # Mock sync operations
        sync_engine._sync_entity = AsyncMock()
        
        await sync_engine._perform_sync()
        
        assert sync_engine.state_manager.metrics.total_entities == 1
        sync_engine._sync_entity.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_sync_entity_no_conflict(self, sync_engine):
        """Test syncing entity without conflict."""
        entity = SyncEntity(
            entity_id="test",
            aai_path="/test/path.md",
            last_modified_aai=datetime.now(),
            sync_status=SyncStatus.PENDING
        )
        
        # Mock operations
        sync_engine._sync_to_notion = AsyncMock()
        sync_engine.conflict_resolver.detect_conflict = Mock(return_value=False)
        
        await sync_engine._sync_entity(entity)
        
        sync_engine._sync_to_notion.assert_called_once_with(entity)
        assert entity.sync_status == SyncStatus.COMPLETED
    
    @pytest.mark.asyncio
    async def test_sync_entity_with_conflict(self, sync_engine):
        """Test syncing entity with conflict."""
        entity = SyncEntity(
            entity_id="test",
            last_modified_aai=datetime.now(),
            last_modified_notion=datetime.now() + timedelta(minutes=1),
            sync_status=SyncStatus.PENDING
        )
        
        # Mock conflict detection and resolution
        sync_engine.conflict_resolver.detect_conflict = Mock(return_value=True)
        sync_engine.conflict_resolver.resolve_conflict = Mock(
            return_value=(SyncDirection.NOTION_TO_AAI, "Test reason")
        )
        sync_engine._sync_to_aai = AsyncMock()
        
        await sync_engine._sync_entity(entity)
        
        sync_engine._sync_to_aai.assert_called_once_with(entity)
        assert sync_engine.state_manager.metrics.conflicts_detected == 1
        assert sync_engine.state_manager.metrics.conflicts_resolved == 1
    
    @pytest.mark.asyncio
    async def test_sync_to_notion(self, sync_engine):
        """Test syncing entity to Notion."""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.md', delete=False) as f:
            f.write("# Test Document\n\nContent")
            temp_path = f.name
        
        try:
            entity = SyncEntity(
                entity_id="test",
                title="Test Doc",
                aai_path=temp_path,
                notion_id="existing_123"
            )
            
            await sync_engine._sync_to_notion(entity)
            
            sync_engine.notion_client.update_page.assert_called_once()
            assert entity.last_modified_notion is not None
            
        finally:
            Path(temp_path).unlink(missing_ok=True)
    
    @pytest.mark.asyncio
    async def test_sync_to_aai(self, sync_engine):
        """Test syncing entity to AAI."""
        with tempfile.TemporaryDirectory() as temp_dir:
            entity = SyncEntity(
                entity_id="test",
                title="Test Doc",
                notion_id="notion_123",
                aai_path=f"{temp_dir}/test.md"
            )
            
            # Mock Notion page data
            sync_engine.notion_client.get_page.return_value = {
                "id": "notion_123",
                "properties": {
                    "Name": {
                        "type": "title",
                        "title": [{"plain_text": "Test Doc"}]
                    }
                }
            }
            
            await sync_engine._sync_to_aai(entity)
            
            # Check file was created
            assert Path(entity.aai_path).exists()
            assert entity.last_modified_aai is not None
    
    def test_merge_change_lists(self, sync_engine):
        """Test merging change lists from AAI and Notion."""
        aai_changes = [
            SyncEntity(entity_id="1", title="AAI 1"),
            SyncEntity(entity_id="2", title="AAI 2")
        ]
        
        notion_changes = [
            SyncEntity(entity_id="2", notion_id="notion_2"),  # Overlapping
            SyncEntity(entity_id="3", title="Notion 3")
        ]
        
        merged = sync_engine._merge_change_lists(aai_changes, notion_changes)
        
        assert len(merged) == 3
        
        # Check merged entity has both AAI and Notion info
        entity2 = next(e for e in merged if e.entity_id == "2")
        assert entity2.title == "AAI 2"
        assert entity2.notion_id == "notion_2"
    
    def test_get_sync_status(self, sync_engine):
        """Test getting sync engine status."""
        # Add some test entities
        sync_engine.state_manager.update_entity(
            SyncEntity(entity_id="1", sync_status=SyncStatus.PENDING)
        )
        sync_engine.state_manager.update_entity(
            SyncEntity(entity_id="2", sync_status=SyncStatus.CONFLICT)
        )
        
        status = sync_engine.get_sync_status()
        
        assert status["is_syncing"] is False
        assert status["total_entities"] == 2
        assert status["pending_sync"] == 1
        assert status["conflicts"] == 1
        assert "metrics" in status


# Integration tests
class TestSyncEngineIntegration:
    """Integration tests for complete sync scenarios."""
    
    @pytest.mark.asyncio
    async def test_full_sync_cycle(self):
        """Test complete sync cycle with real files."""
        with tempfile.TemporaryDirectory() as temp_dir:
            # Setup
            test_file = Path(temp_dir) / "test.md"
            test_file.write_text("# Integration Test\n\nTest content")
            
            config = SyncConfiguration(
                sync_interval_seconds=60,
                conflict_resolution_strategy="last_write_wins"
            )
            
            engine = SyncEngine(config)
            
            # Mock Notion client
            engine.notion_client = AsyncMock()
            engine.notion_client.search.return_value = {"results": []}
            engine.notion_client.create_page.return_value = {"id": "created_123"}
            engine.notion_client.close = AsyncMock()
            
            # Override AAI base path for testing
            engine.change_detector.aai_base_path = Path(temp_dir)
            engine.change_detector.watch_patterns = ["*.md"]
            
            # Run sync
            await engine._perform_sync()
            
            # Verify metrics
            metrics = engine.state_manager.metrics
            assert metrics.total_entities > 0
            assert metrics.last_sync_time is not None
            
            await engine.notion_client.close()
    
    @pytest.mark.asyncio
    async def test_conflict_scenario(self):
        """Test sync with conflict resolution."""
        config = SyncConfiguration(
            conflict_resolution_strategy="aai_priority"
        )
        
        engine = SyncEngine(config)
        
        # Create entity with conflict
        entity = SyncEntity(
            entity_id="conflict_test",
            title="Conflict Test",
            aai_path="/test/conflict.md",
            notion_id="notion_conflict",
            last_modified_aai=datetime.now(),
            last_modified_notion=datetime.now() + timedelta(hours=1)
        )
        
        engine.state_manager.update_entity(entity)
        
        # Mock methods
        engine._sync_to_notion = AsyncMock()
        engine._sync_to_aai = AsyncMock()
        
        # Process entity
        await engine._sync_entity(entity)
        
        # AAI priority strategy should sync to Notion
        engine._sync_to_notion.assert_called_once()
        engine._sync_to_aai.assert_not_called()


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--cov=sync_engine", "--cov-report=term-missing"])