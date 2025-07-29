"""
Integration Test Suite for YouTube Multi-Video Analyzer
End-to-end integration tests covering the complete analysis pipeline
"""

import pytest
import asyncio
import json
from unittest.mock import AsyncMock, Mock, patch
from fastapi.testclient import TestClient

from main import app
from core.multi_video_analyzer.analyzer_engine import MultiVideoAnalyzer
from core.context_synthesizer.synthesis_engine import ContextSynthesizer
from core.batch_processor.batch_coordinator import BatchProcessor
from auxiliary.roman_integration.command_handler import RomanCommandHandler

class TestIntegration:
    """Integration test suite"""
    
    @pytest.fixture
    def client(self):
        """FastAPI test client"""
        return TestClient(app)
    
    @pytest.fixture
    def sample_video_urls(self):
        """Sample video URLs for testing"""
        return [
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "https://www.youtube.com/watch?v=oHg5SJYRHA0"
        ]
    
    @pytest.fixture
    def mock_openrouter_response(self):
        """Mock OpenRouter API response"""
        return {
            "choices": [{
                "message": {
                    "content": json.dumps({
                        "themes": [{"name": "business", "description": "Business content", "confidence": 0.9}],
                        "key_points": ["Point 1", "Point 2"],
                        "speaker_perspective": "Expert analysis",
                        "confidence_score": 0.85
                    })
                }
            }],
            "usage": {"total_tokens": 200}
        }
    
    # Full Pipeline Integration Tests
    @pytest.mark.asyncio
    async def test_complete_analysis_pipeline(self, sample_video_urls, mock_openrouter_response):
        """Test complete analysis pipeline from API to results"""
        
        # Mock all external dependencies
        with patch('core.multi_video_analyzer.analyzer_engine.MultiVideoAnalyzer._make_api_request') as mock_api, \
             patch('core.multi_video_analyzer.analyzer_engine.MultiVideoAnalyzer._extract_video_metadata') as mock_metadata, \
             patch('auxiliary.aai_integration.brain_connector.AAIBrainConnector.store_analysis_context') as mock_brain:
            
            # Setup mocks
            mock_api.return_value = mock_openrouter_response
            mock_metadata.return_value = {"video_id": "test", "title": "Test Video"}
            mock_brain.return_value = None
            
            # Initialize components
            analyzer = MultiVideoAnalyzer()
            synthesizer = ContextSynthesizer()
            batch_processor = BatchProcessor()
            
            # Create session
            session_id = await batch_processor.create_session(
                video_urls=sample_video_urls,
                analysis_type="comprehensive",
                context_synthesis=True
            )
            
            # Execute analysis
            analysis_results = await analyzer.analyze_video_batch(
                video_urls=sample_video_urls,
                session_id=session_id
            )
            
            # Execute synthesis
            synthesis_results = await synthesizer.synthesize_cross_video_context(
                analysis_results, session_id
            )
            
            # Store results
            await batch_processor.store_session_results(
                session_id, analysis_results, synthesis_results
            )
            
            # Verify complete pipeline
            assert analysis_results["session_id"] == session_id
            assert analysis_results["successful_analyses"] == 2
            assert synthesis_results["session_id"] == session_id
            assert synthesis_results["patterns_detected"] >= 0
            
            # Verify stored results
            stored_results = await batch_processor.get_session_results(session_id)
            assert stored_results is not None
            assert stored_results["session_id"] == session_id
    
    @pytest.mark.asyncio
    async def test_fastapi_endpoints_integration(self, client, sample_video_urls):
        """Test FastAPI endpoints integration"""
        
        # Mock the background processing
        with patch('main.process_video_batch') as mock_process:
            mock_process.return_value = None
            
            # Test analysis endpoint
            response = client.post("/analyze", json={
                "video_urls": sample_video_urls,
                "analysis_type": "comprehensive",
                "context_synthesis": True
            })
            
            assert response.status_code == 200
            data = response.json()
            assert "session_id" in data
            assert data["status"] == "processing"
            
            session_id = data["session_id"]
            
            # Mock session status
            with patch('core.batch_processor.batch_coordinator.BatchProcessor.get_session_status') as mock_status:
                mock_status.return_value = {
                    "session_id": session_id,
                    "status": "processing",
                    "progress": 0.5,
                    "videos_processed": 1,
                    "total_videos": 2
                }
                
                # Test status endpoint
                response = client.get(f"/status/{session_id}")
                assert response.status_code == 200
                status_data = response.json()
                assert status_data["session_id"] == session_id
                assert status_data["progress"] == 0.5
    
    @pytest.mark.asyncio
    async def test_roman_command_integration(self, sample_video_urls, mock_openrouter_response):
        """Test Roman command system integration"""
        
        # Mock dependencies
        with patch('core.multi_video_analyzer.analyzer_engine.MultiVideoAnalyzer._make_api_request') as mock_api, \
             patch('core.multi_video_analyzer.analyzer_engine.MultiVideoAnalyzer._extract_video_metadata') as mock_metadata:
            
            mock_api.return_value = mock_openrouter_response
            mock_metadata.return_value = {"video_id": "test", "title": "Test Video"}
            
            # Initialize Roman handler
            roman_handler = RomanCommandHandler()
            
            # Test multi-video-analyze command
            command_data = {
                "command": "/multi-video-analyze",
                "args": sample_video_urls,
                "kwargs": {
                    "analysis_type": "comprehensive",
                    "context_synthesis": True
                },
                "user_context": {}
            }
            
            result = await roman_handler.process_command(command_data)
            
            assert result["status"] == "success"
            assert "session_id" in result["data"]
            assert result["data"]["video_count"] == 2
            assert result["roman_integration"] is True
    
    @pytest.mark.asyncio
    async def test_error_handling_across_components(self, sample_video_urls):
        """Test error handling across all components"""
        
        # Test analyzer error handling
        analyzer = MultiVideoAnalyzer()
        
        # Mock API failure
        with patch('core.multi_video_analyzer.analyzer_engine.MultiVideoAnalyzer._make_api_request') as mock_api:
            mock_api.side_effect = Exception("API connection failed")
            
            # Should handle gracefully
            connection_result = await analyzer.verify_connection()
            assert connection_result is False
    
    @pytest.mark.asyncio
    async def test_concurrent_session_processing(self, sample_video_urls, mock_openrouter_response):
        """Test concurrent processing of multiple sessions"""
        
        with patch('core.multi_video_analyzer.analyzer_engine.MultiVideoAnalyzer._make_api_request') as mock_api, \
             patch('core.multi_video_analyzer.analyzer_engine.MultiVideoAnalyzer._extract_video_metadata') as mock_metadata:
            
            mock_api.return_value = mock_openrouter_response
            mock_metadata.return_value = {"video_id": "test", "title": "Test Video"}
            
            batch_processor = BatchProcessor()
            analyzer = MultiVideoAnalyzer()
            
            # Create multiple sessions
            session_tasks = [
                batch_processor.create_session(video_urls=sample_video_urls[:1])
                for _ in range(3)
            ]
            
            session_ids = await asyncio.gather(*session_tasks)
            
            # Process all sessions concurrently
            analysis_tasks = [
                analyzer.analyze_video_batch(
                    video_urls=sample_video_urls[:1],
                    session_id=session_id
                )
                for session_id in session_ids
            ]
            
            results = await asyncio.gather(*analysis_tasks)
            
            # Verify all sessions processed successfully
            assert len(results) == 3
            for i, result in enumerate(results):
                assert result["session_id"] == session_ids[i]
                assert result["successful_analyses"] == 1
    
    # AAI Brain Integration Tests
    @pytest.mark.asyncio
    async def test_aai_brain_integration(self, sample_video_urls, mock_openrouter_response):
        """Test integration with AAI Brain system"""
        
        from auxiliary.aai_integration.brain_connector import AAIBrainConnector
        
        # Mock brain components
        with patch('auxiliary.aai_integration.brain_connector.UnifiedIntelligenceCoordinator') as mock_coordinator, \
             patch('auxiliary.aai_integration.brain_connector.WorkflowMemory') as mock_memory:
            
            mock_coordinator.return_value.coordinate_analysis = AsyncMock(return_value={"insights": "test"})
            mock_memory.return_value.store_context = AsyncMock(return_value=True)
            
            brain_connector = AAIBrainConnector()
            await brain_connector.initialize()
            
            # Test context storage
            sample_analysis = {
                "session_id": "test_session",
                "total_videos": 2,
                "successful_analyses": 2,
                "results": []
            }
            
            await brain_connector.store_analysis_context(
                "test_session", sample_analysis, None
            )
            
            # Verify brain integration calls
            mock_memory.return_value.store_context.assert_called()
            mock_coordinator.return_value.coordinate_analysis.assert_called()
    
    @pytest.mark.asyncio
    async def test_health_check_integration(self):
        """Test health check across all components"""
        
        # Mock all health checks to return True
        with patch('core.multi_video_analyzer.analyzer_engine.MultiVideoAnalyzer.health_check') as mock_analyzer, \
             patch('auxiliary.aai_integration.brain_connector.AAIBrainConnector.health_check') as mock_brain:
            
            mock_analyzer.return_value = True
            mock_brain.return_value = True
            
            # Test health endpoint
            client = TestClient(app)
            response = client.get("/health")
            
            assert response.status_code == 200
            health_data = response.json()
            assert health_data["status"] in ["healthy", "degraded"]
            assert "components" in health_data
    
    # Performance Integration Tests
    @pytest.mark.asyncio
    async def test_large_batch_performance(self, mock_openrouter_response):
        """Test performance with large video batch (10 videos)"""
        
        large_batch = [f"https://www.youtube.com/watch?v=test{i:02d}abc" for i in range(10)]
        
        with patch('core.multi_video_analyzer.analyzer_engine.MultiVideoAnalyzer._make_api_request') as mock_api, \
             patch('core.multi_video_analyzer.analyzer_engine.MultiVideoAnalyzer._extract_video_metadata') as mock_metadata:
            
            mock_api.return_value = mock_openrouter_response
            mock_metadata.return_value = {"video_id": "test", "title": "Test Video"}
            
            analyzer = MultiVideoAnalyzer()
            synthesizer = ContextSynthesizer()
            
            # Measure processing time
            import time
            start_time = time.time()
            
            analysis_results = await analyzer.analyze_video_batch(
                video_urls=large_batch,
                session_id="perf_test"
            )
            
            synthesis_results = await synthesizer.synthesize_cross_video_context(
                analysis_results, "perf_test"
            )
            
            end_time = time.time()
            total_time = end_time - start_time
            
            # Performance assertions
            assert analysis_results["successful_analyses"] == 10
            assert total_time < 60  # Should complete within 60 seconds (mocked)
            assert synthesis_results["patterns_detected"] >= 0
    
    @pytest.mark.asyncio
    async def test_memory_usage_with_multiple_sessions(self, sample_video_urls):
        """Test memory usage with multiple concurrent sessions"""
        
        import gc
        import tracemalloc
        
        tracemalloc.start()
        
        batch_processor = BatchProcessor()
        
        # Create many sessions
        session_ids = []
        for i in range(20):
            session_id = await batch_processor.create_session(
                video_urls=sample_video_urls,
                analysis_type="quick"
            )
            session_ids.append(session_id)
        
        # Measure memory
        current, peak = tracemalloc.get_traced_memory()
        
        # Cleanup sessions
        for session_id in session_ids:
            await batch_processor.cancel_session(session_id)
        
        # Force garbage collection
        gc.collect()
        
        tracemalloc.stop()
        
        # Memory should not be excessive (less than 100MB for 20 sessions)
        assert peak < 100 * 1024 * 1024  # 100MB
    
    # Data Flow Integration Tests
    @pytest.mark.asyncio
    async def test_data_consistency_across_pipeline(self, sample_video_urls, mock_openrouter_response):
        """Test data consistency throughout the analysis pipeline"""
        
        with patch('core.multi_video_analyzer.analyzer_engine.MultiVideoAnalyzer._make_api_request') as mock_api, \
             patch('core.multi_video_analyzer.analyzer_engine.MultiVideoAnalyzer._extract_video_metadata') as mock_metadata:
            
            mock_api.return_value = mock_openrouter_response
            mock_metadata.return_value = {"video_id": "consistency_test", "title": "Test Video"}
            
            # Track data flow
            session_id = "consistency_test_session"
            
            # Analysis phase
            analyzer = MultiVideoAnalyzer()
            analysis_results = await analyzer.analyze_video_batch(
                video_urls=sample_video_urls,
                session_id=session_id
            )
            
            # Synthesis phase
            synthesizer = ContextSynthesizer()
            synthesis_results = await synthesizer.synthesize_cross_video_context(
                analysis_results, session_id
            )
            
            # Storage phase
            batch_processor = BatchProcessor()
            await batch_processor.create_session(video_urls=sample_video_urls)
            await batch_processor.store_session_results(
                session_id, analysis_results, synthesis_results
            )
            
            # Verification phase
            stored_results = await batch_processor.get_session_results(session_id)
            
            # Data consistency checks
            assert analysis_results["session_id"] == session_id
            assert synthesis_results["session_id"] == session_id
            assert stored_results["session_id"] == session_id
            
            # Verify data integrity
            assert stored_results["analysis_results"]["total_videos"] == len(sample_video_urls)
            assert stored_results["synthesis_results"]["session_id"] == session_id
            
            # Verify no data corruption
            original_video_count = analysis_results["total_videos"]
            stored_video_count = stored_results["analysis_results"]["total_videos"]
            assert original_video_count == stored_video_count
    
    @pytest.mark.asyncio
    async def test_graceful_degradation(self, sample_video_urls):
        """Test graceful degradation when components fail"""
        
        # Test with AAI Brain unavailable
        with patch('auxiliary.aai_integration.brain_connector.AAIBrainConnector.initialize') as mock_init:
            mock_init.side_effect = Exception("Brain unavailable")
            
            from auxiliary.aai_integration.brain_connector import AAIBrainConnector
            brain_connector = AAIBrainConnector()
            
            # Should initialize without brain (degraded mode)
            await brain_connector.initialize()
            assert brain_connector.initialized is False
            
            # Should still allow basic operations
            health = await brain_connector.health_check()
            assert health is False  # Degraded but functional
    
    @pytest.mark.asyncio
    async def test_end_to_end_with_real_structure(self, client):
        """Test end-to-end flow with realistic request structure"""
        
        # Test with complex request
        request_data = {
            "video_urls": [
                "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
                "https://www.youtube.com/watch?v=oHg5SJYRHA0"
            ],
            "analysis_type": "comprehensive",
            "context_synthesis": True,
            "output_format": "json",
            "user_prompt": "Focus on business strategies and actionable insights"
        }
        
        # Mock the complete processing pipeline
        with patch('main.process_video_batch') as mock_process:
            mock_process.return_value = None
            
            # Submit analysis request
            response = client.post("/analyze", json=request_data)
            assert response.status_code == 200
            
            result = response.json()
            assert "session_id" in result
            assert result["status"] == "processing"
            
            # Verify request was processed with correct parameters
            mock_process.assert_called_once()
            args, kwargs = mock_process.call_args
            assert len(args[1]) == 2  # video_urls
            assert args[2] == "comprehensive"  # analysis_type
            assert args[3] is True  # context_synthesis
            assert args[4] == "Focus on business strategies and actionable insights"  # user_prompt