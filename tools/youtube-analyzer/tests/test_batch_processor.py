"""
Test Suite for Batch Processing Coordinator  
Comprehensive pytest tests for session management and batch processing
"""

import pytest
import asyncio
import json
import tempfile
import shutil
from pathlib import Path
from unittest.mock import AsyncMock, Mock, patch
from datetime import datetime, timedelta

from core.batch_processor.batch_coordinator import BatchProcessor

class TestBatchProcessor:
    """Test suite for BatchProcessor class"""
    
    @pytest.fixture
    async def batch_processor(self):
        """Create batch processor with temporary storage"""
        # Create temporary directory for testing
        temp_dir = tempfile.mkdtemp()
        
        # Mock settings to use temp directory
        with patch('core.batch_processor.batch_coordinator.get_settings') as mock_settings:
            mock_settings.return_value.storage_path = temp_dir
            
            processor = BatchProcessor()
            yield processor
            
            # Cleanup
            await processor.cleanup()
            shutil.rmtree(temp_dir, ignore_errors=True)
    
    @pytest.fixture
    def sample_video_urls(self):
        """Sample video URLs for testing"""
        return [
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "https://www.youtube.com/watch?v=oHg5SJYRHA0",
            "https://youtu.be/9bZkp7q19f0"
        ]
    
    @pytest.fixture
    def sample_analysis_results(self):
        """Sample analysis results for testing"""
        return {
            "session_id": "test_session",
            "total_videos": 3,
            "successful_analyses": 3,
            "failed_analyses": 0,
            "processing_time": 45.5,
            "cost_estimate": 0.25,
            "results": [
                {"video_index": 0, "analysis": "analysis1"},
                {"video_index": 1, "analysis": "analysis2"},
                {"video_index": 2, "analysis": "analysis3"}
            ]
        }
    
    @pytest.fixture
    def sample_synthesis_results(self):
        """Sample synthesis results for testing"""
        return {
            "session_id": "test_session",
            "patterns_detected": 5,
            "unified_insights": {"themes": ["business", "technology"]},
            "processing_time": 15.2
        }
    
    # Expected Use Case Tests
    @pytest.mark.asyncio
    async def test_create_session_success(self, batch_processor, sample_video_urls):
        """Test successful session creation"""
        
        session_id = await batch_processor.create_session(
            video_urls=sample_video_urls,
            analysis_type="comprehensive",
            context_synthesis=True,
            output_format="json",
            user_prompt="Custom prompt"
        )
        
        assert session_id is not None
        assert len(session_id) > 0
        
        # Verify session exists in memory
        assert session_id in batch_processor.sessions
        
        # Verify session data
        session_data = batch_processor.sessions[session_id]
        assert session_data["session_id"] == session_id
        assert session_data["video_urls"] == sample_video_urls
        assert session_data["analysis_type"] == "comprehensive"
        assert session_data["context_synthesis"] is True
        assert session_data["output_format"] == "json"
        assert session_data["user_prompt"] == "Custom prompt"
        assert session_data["status"] == "created"
        assert session_data["progress"] == 0.0
        assert session_data["total_videos"] == 3
    
    @pytest.mark.asyncio
    async def test_get_session_status(self, batch_processor, sample_video_urls):
        """Test session status retrieval"""
        
        # Create session
        session_id = await batch_processor.create_session(
            video_urls=sample_video_urls,
            analysis_type="quick"
        )
        
        # Get status
        status = await batch_processor.get_session_status(session_id)
        
        assert status is not None
        assert status["session_id"] == session_id
        assert status["status"] == "created"
        assert status["progress"] == 0.0
        assert status["total_videos"] == 3
        assert status["videos_processed"] == 0
        assert "created_at" in status
        assert "updated_at" in status
    
    @pytest.mark.asyncio
    async def test_update_session_status(self, batch_processor, sample_video_urls):
        """Test session status updates"""
        
        # Create session
        session_id = await batch_processor.create_session(video_urls=sample_video_urls)
        
        # Update status
        await batch_processor.update_session_status(
            session_id=session_id,
            status="processing",
            progress=0.5,
            message="Processing videos",
            videos_processed=1
        )
        
        # Verify update
        status = await batch_processor.get_session_status(session_id)
        assert status["status"] == "processing"
        assert status["progress"] == 0.5
        assert status["status_message"] == "Processing videos"
        assert status["videos_processed"] == 1
        assert "estimated_completion" in status
    
    @pytest.mark.asyncio
    async def test_store_and_retrieve_results(self, batch_processor, sample_video_urls, 
                                            sample_analysis_results, sample_synthesis_results):
        """Test storing and retrieving session results"""
        
        # Create session
        session_id = await batch_processor.create_session(video_urls=sample_video_urls)
        
        # Store results
        await batch_processor.store_session_results(
            session_id=session_id,
            analysis_results=sample_analysis_results,
            synthesis_results=sample_synthesis_results
        )
        
        # Retrieve results
        results = await batch_processor.get_session_results(session_id)
        
        assert results is not None
        assert results["session_id"] == session_id
        assert results["analysis_results"] == sample_analysis_results
        assert results["synthesis_results"] == sample_synthesis_results
        assert "completed_at" in results
        assert results["processing_time"] == 45.5
        assert results["cost_estimate"] == 0.25
        assert results["videos_analyzed"] == 3
        
        # Verify session status updated to completed
        status = await batch_processor.get_session_status(session_id)
        assert status["status"] == "completed"
        assert status["progress"] == 1.0
    
    @pytest.mark.asyncio
    async def test_get_active_sessions(self, batch_processor, sample_video_urls):
        """Test retrieving active sessions"""
        
        # Create multiple sessions
        session1 = await batch_processor.create_session(video_urls=sample_video_urls[:2])
        session2 = await batch_processor.create_session(video_urls=sample_video_urls)
        
        # Update one to processing
        await batch_processor.update_session_status(session1, "processing", 0.3)
        
        # Get active sessions
        active = await batch_processor.get_active_sessions()
        
        assert len(active) == 2
        session_ids = [s["session_id"] for s in active]
        assert session1 in session_ids
        assert session2 in session_ids
        
        # Verify session data
        processing_session = next(s for s in active if s["session_id"] == session1)
        assert processing_session["status"] == "processing"
        assert processing_session["progress"] == 0.3
    
    # Edge Case Tests
    @pytest.mark.asyncio
    async def test_empty_video_urls_list(self, batch_processor):
        """Test session creation with empty video URLs"""
        
        session_id = await batch_processor.create_session(video_urls=[])
        
        session_data = batch_processor.sessions[session_id]
        assert session_data["total_videos"] == 0
        assert session_data["video_urls"] == []
    
    @pytest.mark.asyncio
    async def test_single_video_session(self, batch_processor):
        """Test session with single video"""
        
        single_url = ["https://www.youtube.com/watch?v=dQw4w9WgXcQ"]
        session_id = await batch_processor.create_session(video_urls=single_url)
        
        session_data = batch_processor.sessions[session_id]
        assert session_data["total_videos"] == 1
        assert len(session_data["video_urls"]) == 1
    
    @pytest.mark.asyncio
    async def test_large_video_batch(self, batch_processor):
        """Test session with large number of videos (50)"""
        
        large_batch = [f"https://www.youtube.com/watch?v=test{i:02d}abc" for i in range(50)]
        session_id = await batch_processor.create_session(video_urls=large_batch)
        
        session_data = batch_processor.sessions[session_id]
        assert session_data["total_videos"] == 50
        assert len(session_data["video_urls"]) == 50
    
    @pytest.mark.asyncio
    async def test_session_not_found(self, batch_processor):
        """Test getting status/results for non-existent session"""
        
        # Try to get status for non-existent session
        status = await batch_processor.get_session_status("nonexistent_session")
        assert status is None
        
        # Try to get results for non-existent session
        results = await batch_processor.get_session_results("nonexistent_session")
        assert results is None
    
    @pytest.mark.asyncio
    async def test_cancel_active_session(self, batch_processor, sample_video_urls):
        """Test cancelling an active session"""
        
        # Create and start processing session
        session_id = await batch_processor.create_session(video_urls=sample_video_urls)
        await batch_processor.update_session_status(session_id, "processing", 0.3)
        
        # Cancel session
        result = await batch_processor.cancel_session(session_id)
        assert result is True
        
        # Verify session is cancelled
        status = await batch_processor.get_session_status(session_id)
        assert status["status"] == "cancelled"
        assert "cancelled by user" in status["error_message"]
    
    @pytest.mark.asyncio
    async def test_cancel_completed_session(self, batch_processor, sample_video_urls, sample_analysis_results):
        """Test attempting to cancel completed session"""
        
        # Create and complete session
        session_id = await batch_processor.create_session(video_urls=sample_video_urls)
        await batch_processor.store_session_results(session_id, sample_analysis_results)
        
        # Try to cancel completed session
        result = await batch_processor.cancel_session(session_id)
        assert result is False  # Cannot cancel completed session
    
    # Failure Scenario Tests
    @pytest.mark.asyncio
    async def test_update_unknown_session(self, batch_processor):
        """Test updating status of unknown session"""
        
        # Should handle gracefully without raising exception
        await batch_processor.update_session_status(
            session_id="unknown_session",
            status="processing",
            progress=0.5
        )
        
        # Session should not be created
        assert "unknown_session" not in batch_processor.sessions
    
    @pytest.mark.asyncio
    async def test_store_results_unknown_session(self, batch_processor, sample_analysis_results):
        """Test storing results for unknown session"""
        
        # Should handle gracefully without raising exception
        await batch_processor.store_session_results(
            session_id="unknown_session",
            analysis_results=sample_analysis_results
        )
        
        # Results should not be stored
        results = await batch_processor.get_session_results("unknown_session")
        assert results is None
    
    @pytest.mark.asyncio
    async def test_disk_io_error_handling(self, batch_processor, sample_video_urls):
        """Test handling of disk I/O errors"""
        
        # Create session
        session_id = await batch_processor.create_session(video_urls=sample_video_urls)
        
        # Mock file operations to raise exception
        with patch('aiofiles.open', side_effect=PermissionError("Disk full")):
            # Should handle gracefully
            await batch_processor.update_session_status(session_id, "processing", 0.5)
            
            # Session should still exist in memory
            assert session_id in batch_processor.sessions
    
    @pytest.mark.asyncio
    async def test_cleanup_old_sessions(self, batch_processor, sample_video_urls):
        """Test cleanup of old sessions"""
        
        # Create sessions with old timestamps
        session1 = await batch_processor.create_session(video_urls=sample_video_urls)
        session2 = await batch_processor.create_session(video_urls=sample_video_urls)
        
        # Manually set old created_at timestamp
        old_time = (datetime.utcnow() - timedelta(hours=25)).isoformat()
        batch_processor.sessions[session1]["created_at"] = old_time
        batch_processor.sessions[session1]["status"] = "completed"
        
        # Run cleanup
        await batch_processor.cleanup_old_sessions(max_age_hours=24)
        
        # Old completed session should be removed
        assert session1 not in batch_processor.sessions
        # Recent session should remain
        assert session2 in batch_processor.sessions
    
    @pytest.mark.asyncio
    async def test_concurrent_session_operations(self, batch_processor, sample_video_urls):
        """Test concurrent session operations"""
        
        # Create multiple sessions concurrently
        session_tasks = [
            batch_processor.create_session(video_urls=sample_video_urls)
            for _ in range(5)
        ]
        
        session_ids = await asyncio.gather(*session_tasks)
        
        # All sessions should be created successfully
        assert len(session_ids) == 5
        assert len(set(session_ids)) == 5  # All unique
        
        # Update all sessions concurrently
        update_tasks = [
            batch_processor.update_session_status(sid, "processing", 0.5)
            for sid in session_ids
        ]
        
        await asyncio.gather(*update_tasks)
        
        # Verify all updates
        for session_id in session_ids:
            status = await batch_processor.get_session_status(session_id)
            assert status["status"] == "processing"
            assert status["progress"] == 0.5
    
    @pytest.mark.asyncio
    async def test_progress_calculation_with_time_estimation(self, batch_processor, sample_video_urls):
        """Test progress calculation and time estimation"""
        
        # Create session
        session_id = await batch_processor.create_session(video_urls=sample_video_urls)
        
        # Simulate progress updates over time
        await asyncio.sleep(0.1)  # Small delay to ensure time difference
        await batch_processor.update_session_status(session_id, "processing", 0.3)
        
        status = await batch_processor.get_session_status(session_id)
        
        # Should have estimated completion time
        assert "estimated_completion" in status
        assert status["estimated_completion"] is not None
        
        # Estimate should be in the future
        estimated = datetime.fromisoformat(status["estimated_completion"])
        assert estimated > datetime.utcnow()
    
    @pytest.mark.asyncio
    async def test_file_persistence_and_recovery(self, batch_processor, sample_video_urls):
        """Test session persistence to disk and recovery"""
        
        # Create session
        session_id = await batch_processor.create_session(video_urls=sample_video_urls)
        await batch_processor.update_session_status(session_id, "processing", 0.7)
        
        # Clear in-memory sessions (simulate restart)
        batch_processor.sessions.clear()
        
        # Try to get session status (should load from disk)
        status = await batch_processor.get_session_status(session_id)
        
        assert status is not None
        assert status["session_id"] == session_id
        assert status["status"] == "processing"
        assert status["progress"] == 0.7
        
        # Session should be back in memory
        assert session_id in batch_processor.sessions
    
    @pytest.mark.asyncio
    async def test_json_serialization_with_special_data(self, batch_processor, sample_video_urls):
        """Test JSON serialization with datetime and other special objects"""
        
        session_id = await batch_processor.create_session(video_urls=sample_video_urls)
        
        # Store results with datetime objects
        complex_results = {
            "session_id": session_id,
            "timestamp": datetime.utcnow(),
            "processing_time": 30.5,
            "results": [{"datetime_field": datetime.utcnow()}]
        }
        
        # Should handle datetime serialization
        await batch_processor.store_session_results(session_id, complex_results)
        
        # Should be able to retrieve
        results = await batch_processor.get_session_results(session_id)
        assert results is not None
        assert results["session_id"] == session_id