"""
Test Suite for MultiVideoAnalyzer Engine
Comprehensive pytest tests covering expected use, edge cases, and failure scenarios
"""

import pytest
import asyncio
import json
from unittest.mock import AsyncMock, Mock, patch
from typing import List, Dict, Any

from core.multi_video_analyzer.analyzer_engine import MultiVideoAnalyzer
from config.settings import get_settings

class TestMultiVideoAnalyzer:
    """Test suite for MultiVideoAnalyzer class"""
    
    @pytest.fixture
    async def analyzer(self):
        """Create analyzer instance for testing"""
        analyzer = MultiVideoAnalyzer()
        # Mock the session to avoid actual HTTP requests
        analyzer.session = AsyncMock()
        return analyzer
    
    @pytest.fixture
    def sample_video_urls(self):
        """Sample YouTube video URLs for testing"""
        return [
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "https://www.youtube.com/watch?v=oHg5SJYRHA0",
            "https://youtu.be/9bZkp7q19f0"
        ]
    
    @pytest.fixture
    def mock_api_response(self):
        """Mock API response for testing"""
        return {
            "choices": [{
                "message": {
                    "content": json.dumps({
                        "themes": [{"name": "test_theme", "description": "test description", "confidence": 0.9}],
                        "key_points": ["point1", "point2"],
                        "confidence_score": 0.85
                    })
                }
            }],
            "usage": {"total_tokens": 150}
        }
    
    # Expected Use Case Tests
    @pytest.mark.asyncio
    async def test_analyze_video_batch_success(self, analyzer, sample_video_urls, mock_api_response):
        """Test successful batch video analysis"""
        
        # Mock API request
        analyzer._make_api_request = AsyncMock(return_value=mock_api_response)
        analyzer._extract_video_metadata = AsyncMock(return_value={
            "video_id": "test_id",
            "title": "Test Video",
            "duration": "5:00"
        })
        
        # Execute test
        result = await analyzer.analyze_video_batch(
            video_urls=sample_video_urls,
            analysis_type="comprehensive",
            session_id="test_session"
        )
        
        # Assertions
        assert result is not None
        assert result["session_id"] == "test_session"
        assert result["total_videos"] == 3
        assert result["successful_analyses"] == 3
        assert result["failed_analyses"] == 0
        assert len(result["results"]) == 3
        
        # Verify each result has required fields
        for video_result in result["results"]:
            assert "video_url" in video_result
            assert "video_index" in video_result
            assert "analysis" in video_result
            assert "metadata" in video_result
            assert "timestamp" in video_result
    
    @pytest.mark.asyncio
    async def test_verify_connection_success(self, analyzer):
        """Test successful API connection verification"""
        
        # Mock successful auth response
        analyzer._make_api_request = AsyncMock(return_value={
            "data": {"label": "test_api_key"}
        })
        
        result = await analyzer.verify_connection()
        
        assert result is True
        analyzer._make_api_request.assert_called_once_with(
            endpoint="/auth/key",
            method="GET"
        )
    
    @pytest.mark.asyncio
    async def test_single_video_analysis(self, analyzer, mock_api_response):
        """Test single video analysis functionality"""
        
        # Mock dependencies
        analyzer._make_analysis_request = AsyncMock(return_value={
            "content": json.dumps({"themes": [], "key_points": []}),
            "usage": {"total_tokens": 100},
            "processing_time": 2.5
        })
        analyzer._extract_video_metadata = AsyncMock(return_value={
            "video_id": "test_id",
            "title": "Test Video"
        })
        
        result = await analyzer._analyze_single_video(
            video_url="https://www.youtube.com/watch?v=test",
            analysis_prompt="Test prompt",
            video_index=0,
            session_id="test_session"
        )
        
        assert result["video_url"] == "https://www.youtube.com/watch?v=test"
        assert result["video_index"] == 0
        assert result["session_id"] == "test_session"
        assert "analysis" in result
        assert "processing_time" in result
    
    # Edge Case Tests
    @pytest.mark.asyncio
    async def test_empty_video_urls_list(self, analyzer):
        """Test handling of empty video URLs list"""
        
        result = await analyzer.analyze_video_batch(
            video_urls=[],
            analysis_type="comprehensive"
        )
        
        assert result["total_videos"] == 0
        assert result["successful_analyses"] == 0
        assert result["results"] == []
    
    @pytest.mark.asyncio
    async def test_invalid_youtube_urls(self, analyzer):
        """Test filtering of invalid YouTube URLs"""
        
        invalid_urls = [
            "https://www.google.com",
            "not_a_url",
            "https://www.youtube.com/invalid",
            "https://www.youtube.com/watch?v=validvideo123"
        ]
        
        # Mock successful analysis for valid URL
        analyzer._make_api_request = AsyncMock(return_value={
            "choices": [{"message": {"content": "{}"}}],
            "usage": {"total_tokens": 50}
        })
        analyzer._extract_video_metadata = AsyncMock(return_value={})
        
        result = await analyzer.analyze_video_batch(video_urls=invalid_urls)
        
        # Should only process the one valid URL
        assert result["total_videos"] == 1
        assert len(result["results"]) == 1
    
    @pytest.mark.asyncio
    async def test_large_batch_processing(self, analyzer):
        """Test processing of large video batch (25 videos)"""
        
        # Create 25 valid URLs
        large_batch = [f"https://www.youtube.com/watch?v=test{i:02d}abc" for i in range(25)]
        
        # Mock successful responses
        analyzer._make_api_request = AsyncMock(return_value={
            "choices": [{"message": {"content": "{\"themes\": []}"}}],
            "usage": {"total_tokens": 100}
        })
        analyzer._extract_video_metadata = AsyncMock(return_value={})
        
        result = await analyzer.analyze_video_batch(video_urls=large_batch)
        
        assert result["total_videos"] == 25
        assert result["successful_analyses"] == 25
        assert len(result["results"]) == 25
    
    @pytest.mark.asyncio
    async def test_mixed_youtube_url_formats(self, analyzer):
        """Test handling of different YouTube URL formats"""
        
        mixed_urls = [
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
            "https://youtube.com/watch?v=oHg5SJYRHA0",
            "https://youtu.be/9bZkp7q19f0"
        ]
        
        valid_urls = analyzer._validate_youtube_urls(mixed_urls)
        
        assert len(valid_urls) == 3
        assert all("youtube" in url or "youtu.be" in url for url in valid_urls)
    
    # Failure Scenario Tests
    @pytest.mark.asyncio
    async def test_api_connection_failure(self, analyzer):
        """Test handling of API connection failures"""
        
        # Mock connection failure
        analyzer._make_api_request = AsyncMock(side_effect=Exception("Connection failed"))
        
        result = await analyzer.verify_connection()
        
        assert result is False
    
    @pytest.mark.asyncio
    async def test_partial_batch_failure(self, analyzer, sample_video_urls):
        """Test handling when some videos fail analysis"""
        
        # Mock mixed success/failure responses
        def mock_single_video_analysis(video_url, *args, **kwargs):
            if "dQw4w9WgXcQ" in video_url:
                raise Exception("Analysis failed for this video")
            else:
                return {
                    "video_url": video_url,
                    "video_index": 0,
                    "analysis": "{}",
                    "metadata": {},
                    "timestamp": 123456789
                }
        
        analyzer._analyze_single_video = AsyncMock(side_effect=mock_single_video_analysis)
        
        result = await analyzer.analyze_video_batch(video_urls=sample_video_urls)
        
        assert result["total_videos"] == 3
        assert result["successful_analyses"] == 2
        assert result["failed_analyses"] == 1
        assert len(result["failures"]) == 1
    
    @pytest.mark.asyncio
    async def test_invalid_api_response(self, analyzer, sample_video_urls):
        """Test handling of invalid API responses"""
        
        # Mock invalid API response (missing choices)
        analyzer._make_api_request = AsyncMock(return_value={
            "invalid": "response"
        })
        analyzer._extract_video_metadata = AsyncMock(return_value={})
        
        with pytest.raises(Exception):
            await analyzer._analyze_single_video(
                video_url=sample_video_urls[0],
                analysis_prompt="test",
                video_index=0
            )
    
    @pytest.mark.asyncio
    async def test_timeout_handling(self, analyzer, sample_video_urls):
        """Test handling of request timeouts"""
        
        # Mock timeout exception
        analyzer._make_api_request = AsyncMock(side_effect=asyncio.TimeoutError("Request timeout"))
        analyzer._extract_video_metadata = AsyncMock(return_value={})
        
        with pytest.raises(asyncio.TimeoutError):
            await analyzer._analyze_single_video(
                video_url=sample_video_urls[0],
                analysis_prompt="test",
                video_index=0
            )
    
    @pytest.mark.asyncio
    async def test_malformed_json_in_analysis(self, analyzer):
        """Test handling of malformed JSON in analysis response"""
        
        # Mock response with malformed JSON
        analyzer._make_api_request = AsyncMock(return_value={
            "choices": [{"message": {"content": "invalid json {"}}],
            "usage": {"total_tokens": 50}
        })
        analyzer._extract_video_metadata = AsyncMock(return_value={})
        
        result = await analyzer._analyze_single_video(
            video_url="https://www.youtube.com/watch?v=test",
            analysis_prompt="test",
            video_index=0
        )
        
        # Should still return result with raw content
        assert result is not None
        assert "analysis" in result
    
    # Integration Tests
    @pytest.mark.asyncio
    async def test_cost_calculation(self, analyzer):
        """Test cost calculation functionality"""
        
        mock_results = [
            {"tokens_used": 100},
            {"tokens_used": 150},
            {"tokens_used": 75}
        ]
        
        cost = analyzer._calculate_cost_estimate(mock_results)
        
        # Should calculate based on total tokens (325) and cost per 1K
        expected_cost = (325 / 1000) * 0.0125
        assert abs(cost - expected_cost) < 0.001
    
    def test_url_validation_edge_cases(self, analyzer):
        """Test URL validation with various edge cases"""
        
        edge_case_urls = [
            "https://www.youtube.com/watch?v=",  # Empty video ID
            "https://www.youtube.com/watch?v=toolongid123456789",  # Too long ID
            "https://youtu.be/",  # Empty short URL
            "https://www.youtube.com/watch?v=short12",  # Too short ID
            "https://www.youtube.com/watch?v=dQw4w9WgXcQ&feature=share",  # With extra params
            "https://m.youtube.com/watch?v=dQw4w9WgXcQ"  # Mobile URL
        ]
        
        valid_urls = analyzer._validate_youtube_urls(edge_case_urls)
        
        # Should only accept URLs with proper 11-character video IDs
        assert len(valid_urls) == 2  # Last two should be valid
    
    @pytest.mark.asyncio
    async def test_cleanup_resources(self, analyzer):
        """Test proper cleanup of resources"""
        
        # Mock session
        mock_session = AsyncMock()
        analyzer.session = mock_session
        
        await analyzer.cleanup()
        
        mock_session.close.assert_called_once()
        assert analyzer.session is None
    
    def test_prompt_generation(self, analyzer):
        """Test analysis prompt generation"""
        
        # Test different analysis types
        comprehensive_prompt = analyzer._generate_analysis_prompt("comprehensive")
        quick_prompt = analyzer._generate_analysis_prompt("quick")
        vsl_prompt = analyzer._generate_analysis_prompt("vsl_focused")
        
        assert len(comprehensive_prompt) > len(quick_prompt)
        assert "VSL" in vsl_prompt or "Video Sales Letter" in vsl_prompt
        
        # Test with user prompt
        custom_prompt = analyzer._generate_analysis_prompt("comprehensive", "Custom instructions")
        assert "Custom instructions" in custom_prompt