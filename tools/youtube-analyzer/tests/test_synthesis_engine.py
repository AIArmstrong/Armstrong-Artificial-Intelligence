"""
Test Suite for Context Synthesis Engine
Comprehensive pytest tests for cross-video context synthesis functionality
"""

import pytest
import asyncio
import json
from unittest.mock import AsyncMock, Mock, patch
from typing import List, Dict, Any

from core.context_synthesizer.synthesis_engine import (
    ContextSynthesizer, VideoInsight, CrossVideoPattern
)

class TestContextSynthesizer:
    """Test suite for ContextSynthesizer class"""
    
    @pytest.fixture
    def synthesizer(self):
        """Create synthesizer instance for testing"""
        return ContextSynthesizer()
    
    @pytest.fixture
    def sample_batch_results(self):
        """Sample batch results for testing"""
        return {
            "session_id": "test_session",
            "results": [
                {
                    "video_index": 0,
                    "video_url": "https://youtube.com/watch?v=test1",
                    "analysis": json.dumps({
                        "themes": [{"name": "business", "description": "Business strategies", "confidence": 0.9}],
                        "key_points": ["Growth strategies", "Market analysis"],
                        "confidence_score": 0.85
                    })
                },
                {
                    "video_index": 1,
                    "video_url": "https://youtube.com/watch?v=test2",
                    "analysis": json.dumps({
                        "themes": [{"name": "business", "description": "Business planning", "confidence": 0.8}],
                        "key_points": ["Strategic planning", "Business models"],
                        "confidence_score": 0.75
                    })
                },
                {
                    "video_index": 2,
                    "video_url": "https://youtube.com/watch?v=test3",
                    "analysis": json.dumps({
                        "themes": [{"name": "technology", "description": "Tech trends", "confidence": 0.7}],
                        "key_points": ["AI developments", "Tech innovation"],
                        "confidence_score": 0.8
                    })
                }
            ]
        }
    
    @pytest.fixture
    def sample_video_insights(self):
        """Sample video insights for testing"""
        return [
            VideoInsight(
                video_index=0,
                video_url="https://youtube.com/watch?v=test1",
                theme="business",
                content="Business growth strategies are essential",
                confidence=0.9,
                category="theme"
            ),
            VideoInsight(
                video_index=1,
                video_url="https://youtube.com/watch?v=test2",
                theme="business",
                content="Strategic business planning is crucial",
                confidence=0.8,
                category="theme"
            ),
            VideoInsight(
                video_index=2,
                video_url="https://youtube.com/watch?v=test3",
                theme="technology",
                content="AI technology is advancing rapidly",
                confidence=0.7,
                category="theme"
            )
        ]
    
    # Expected Use Case Tests
    @pytest.mark.asyncio
    async def test_synthesize_cross_video_context_success(self, synthesizer, sample_batch_results):
        """Test successful cross-video context synthesis"""
        
        result = await synthesizer.synthesize_cross_video_context(
            batch_results=sample_batch_results,
            session_id="test_session"
        )
        
        # Verify basic structure
        assert result is not None
        assert result["session_id"] == "test_session"
        assert "unified_insights" in result
        assert "cross_video_patterns" in result
        assert "video_relationships" in result
        assert "cross_references" in result
        assert "processing_time" in result
        
        # Verify unified insights structure
        unified = result["unified_insights"]
        assert "dominant_themes" in unified
        assert "key_agreements" in unified
        assert "overall_narrative" in unified
        assert "confidence_score" in unified
        
        # Should detect business theme across multiple videos
        themes = unified["dominant_themes"]
        business_theme = next((t for t in themes if t["theme"] == "business"), None)
        assert business_theme is not None
        assert business_theme["video_count"] >= 2
    
    @pytest.mark.asyncio
    async def test_extract_structured_insights(self, synthesizer, sample_batch_results):
        """Test structured insight extraction from video results"""
        
        insights = await synthesizer._extract_structured_insights(
            video_results=sample_batch_results["results"]
        )
        
        assert len(insights) > 0
        
        # Verify insight structure
        for insight in insights:
            assert hasattr(insight, 'video_index')
            assert hasattr(insight, 'video_url')
            assert hasattr(insight, 'theme')
            assert hasattr(insight, 'content')
            assert hasattr(insight, 'confidence')
            assert hasattr(insight, 'category')
        
        # Should extract business theme insights
        business_insights = [i for i in insights if i.theme == "business"]
        assert len(business_insights) >= 2
    
    @pytest.mark.asyncio
    async def test_detect_cross_video_patterns(self, synthesizer, sample_video_insights):
        """Test cross-video pattern detection"""
        
        patterns = await synthesizer._detect_cross_video_patterns(sample_video_insights)
        
        assert len(patterns) > 0
        
        # Should detect business pattern across videos 0 and 1
        business_pattern = next((p for p in patterns if p.theme == "business"), None)
        assert business_pattern is not None
        assert len(business_pattern.video_indices) == 2
        assert 0 in business_pattern.video_indices
        assert 1 in business_pattern.video_indices
        assert business_pattern.confidence > 0
        assert business_pattern.relationship_type in ["agreement", "contradiction", "evolution", "complement"]
    
    @pytest.mark.asyncio
    async def test_map_video_relationships(self, synthesizer, sample_video_insights):
        """Test video relationship mapping"""
        
        patterns = await synthesizer._detect_cross_video_patterns(sample_video_insights)
        relationships = await synthesizer._map_video_relationships(sample_video_insights, patterns)
        
        # Verify relationship structure
        assert "agreements" in relationships
        assert "contradictions" in relationships
        assert "evolutions" in relationships
        assert "complements" in relationships
        
        # Should find relationship between videos 0 and 1 (shared business theme)
        total_relationships = sum(len(rel_list) for rel_list in relationships.values())
        assert total_relationships > 0
    
    @pytest.mark.asyncio
    async def test_create_temporal_embeddings(self, synthesizer, sample_video_insights):
        """Test temporal embedding creation"""
        
        patterns = await synthesizer._detect_cross_video_patterns(sample_video_insights)
        embeddings = await synthesizer._create_temporal_embeddings(sample_video_insights, patterns)
        
        assert "theme_embeddings" in embeddings
        assert "video_embeddings" in embeddings
        assert "pattern_embeddings" in embeddings
        
        # Should have embeddings for business theme
        theme_embeddings = embeddings["theme_embeddings"]
        assert "business" in theme_embeddings
    
    # Edge Case Tests
    @pytest.mark.asyncio
    async def test_empty_video_results(self, synthesizer):
        """Test handling of empty video results"""
        
        empty_batch_results = {
            "session_id": "test_session",
            "results": []
        }
        
        with pytest.raises(ValueError, match="No video results to synthesize"):
            await synthesizer.synthesize_cross_video_context(
                batch_results=empty_batch_results,
                session_id="test_session"
            )
    
    @pytest.mark.asyncio
    async def test_single_video_analysis(self, synthesizer):
        """Test synthesis with only one video (edge case)"""
        
        single_video_results = {
            "session_id": "test_session",
            "results": [
                {
                    "video_index": 0,
                    "video_url": "https://youtube.com/watch?v=test1",
                    "analysis": json.dumps({
                        "themes": [{"name": "business", "description": "Business strategies", "confidence": 0.9}],
                        "key_points": ["Growth strategies"],
                        "confidence_score": 0.85
                    })
                }
            ]
        }
        
        result = await synthesizer.synthesize_cross_video_context(
            batch_results=single_video_results,
            session_id="test_session"
        )
        
        # Should complete without cross-video patterns
        assert result is not None
        assert len(result["cross_video_patterns"]) == 0  # No cross-video patterns possible
        assert result["patterns_detected"] == 0
    
    @pytest.mark.asyncio
    async def test_malformed_analysis_data(self, synthesizer):
        """Test handling of malformed analysis data"""
        
        malformed_results = {
            "session_id": "test_session",
            "results": [
                {
                    "video_index": 0,
                    "video_url": "https://youtube.com/watch?v=test1",
                    "analysis": "invalid json {"
                },
                {
                    "video_index": 1,
                    "video_url": "https://youtube.com/watch?v=test2",
                    "analysis": None
                }
            ]
        }
        
        # Should handle gracefully and extract what it can
        result = await synthesizer.synthesize_cross_video_context(
            batch_results=malformed_results,
            session_id="test_session"
        )
        
        assert result is not None
        # May have fewer insights due to malformed data
        assert result["total_insights"] >= 0
    
    @pytest.mark.asyncio
    async def test_very_large_video_batch(self, synthesizer):
        """Test synthesis with large number of videos (50+)"""
        
        large_batch_results = {
            "session_id": "test_session",
            "results": []
        }
        
        # Create 50 video results with similar themes
        for i in range(50):
            theme = "business" if i < 25 else "technology"
            large_batch_results["results"].append({
                "video_index": i,
                "video_url": f"https://youtube.com/watch?v=test{i}",
                "analysis": json.dumps({
                    "themes": [{"name": theme, "description": f"{theme} content", "confidence": 0.8}],
                    "key_points": [f"Point from video {i}"],
                    "confidence_score": 0.8
                })
            })
        
        result = await synthesizer.synthesize_cross_video_context(
            batch_results=large_batch_results,
            session_id="test_session"
        )
        
        assert result is not None
        assert result["total_insights"] > 0
        # Should detect business and technology patterns
        patterns = result["cross_video_patterns"]
        themes = [p["theme"] for p in patterns]
        assert "business" in themes
        assert "technology" in themes
    
    # Failure Scenario Tests
    @pytest.mark.asyncio
    async def test_pattern_detection_with_no_shared_themes(self, synthesizer):
        """Test pattern detection when no themes are shared"""
        
        unique_insights = [
            VideoInsight(0, "url1", "theme1", "content1", 0.8, "theme"),
            VideoInsight(1, "url2", "theme2", "content2", 0.8, "theme"),
            VideoInsight(2, "url3", "theme3", "content3", 0.8, "theme")
        ]
        
        patterns = await synthesizer._detect_cross_video_patterns(unique_insights)
        
        # Should return empty patterns since no themes are shared
        assert len(patterns) == 0
    
    @pytest.mark.asyncio
    async def test_relationship_type_determination(self, synthesizer):
        """Test different relationship type detection"""
        
        # Test contradiction detection
        contradiction_insights = [
            VideoInsight(0, "url1", "topic", "This is good however it has issues", 0.8, "theme"),
            VideoInsight(1, "url2", "topic", "This is bad but has benefits", 0.8, "theme")
        ]
        
        relationship_type = await synthesizer._determine_relationship_type(contradiction_insights)
        assert relationship_type == "contradiction"
        
        # Test agreement detection
        agreement_insights = [
            VideoInsight(0, "url1", "topic", "This is good and I agree", 0.8, "theme"),
            VideoInsight(1, "url2", "topic", "This is also good and similarly effective", 0.8, "theme")
        ]
        
        relationship_type = await synthesizer._determine_relationship_type(agreement_insights)
        assert relationship_type == "agreement"
    
    def test_theme_extraction_from_text(self, synthesizer):
        """Test theme extraction from various text types"""
        
        business_text = "The company's profit margins and market strategy"
        theme = synthesizer._extract_theme_from_text(business_text)
        assert theme == "business"
        
        tech_text = "AI and software development trends"
        theme = synthesizer._extract_theme_from_text(tech_text)
        assert theme == "technology"
        
        generic_text = "Random text without clear keywords"
        theme = synthesizer._extract_theme_from_text(generic_text)
        assert len(theme) > 0  # Should return something
    
    @pytest.mark.asyncio
    async def test_cross_reference_map_creation(self, synthesizer, sample_video_insights):
        """Test cross-reference map creation"""
        
        patterns = await synthesizer._detect_cross_video_patterns(sample_video_insights)
        video_results = [{"video_index": i} for i in range(3)]
        
        cross_references = await synthesizer._create_cross_reference_map(patterns, video_results)
        
        assert "theme_to_videos" in cross_references
        assert "video_to_themes" in cross_references
        assert "pattern_connections" in cross_references
        
        # Should map business theme to videos 0 and 1
        if "business" in cross_references["theme_to_videos"]:
            business_videos = cross_references["theme_to_videos"]["business"]
            assert 0 in business_videos
            assert 1 in business_videos
    
    @pytest.mark.asyncio
    async def test_narrative_summary_generation(self, synthesizer):
        """Test narrative summary generation"""
        
        mock_unified_insights = {
            "dominant_themes": [{"theme": "business", "video_count": 2, "score": 1.5}],
            "key_agreements": [{"theme": "strategy"}],
            "notable_contradictions": [],
            "confidence_score": 0.85
        }
        
        patterns = [
            CrossVideoPattern("p1", "business", 5, [0, 1], 0.9, "agreement", ["evidence"])
        ]
        
        narrative = await synthesizer._generate_narrative_summary(
            unified_insights=mock_unified_insights,
            patterns=patterns,
            total_videos=2
        )
        
        assert isinstance(narrative, str)
        assert len(narrative) > 0
        assert "2 videos" in narrative
        assert "business" in narrative
        assert "85%" in narrative or "0.8" in narrative  # Confidence score
    
    @pytest.mark.asyncio 
    async def test_insight_extraction_from_free_text(self, synthesizer):
        """Test insight extraction from free-form text"""
        
        test_text = """
        This video discusses business strategies for growth. 
        The speaker emphasizes market analysis and competitive positioning.
        Technology plays a crucial role in modern business operations.
        """
        
        insights = await synthesizer._extract_insights_from_text(
            text=test_text,
            video_index=0,
            video_url="https://youtube.com/test"
        )
        
        assert len(insights) > 0
        assert all(isinstance(insight, VideoInsight) for insight in insights)
        assert all(insight.video_index == 0 for insight in insights)
        
        # Should detect business-related themes
        themes = [insight.theme for insight in insights]
        assert "business" in themes or any("business" in theme for theme in themes)
    
    def test_pattern_to_dict_conversion(self, synthesizer):
        """Test conversion of CrossVideoPattern to dictionary"""
        
        pattern = CrossVideoPattern(
            pattern_id="test_pattern",
            theme="business",
            frequency=3,
            video_indices=[0, 1, 2],
            confidence=0.85,
            relationship_type="agreement",
            evidence=["evidence1", "evidence2"]
        )
        
        pattern_dict = synthesizer._pattern_to_dict(pattern)
        
        assert pattern_dict["pattern_id"] == "test_pattern"
        assert pattern_dict["theme"] == "business"
        assert pattern_dict["frequency"] == 3
        assert pattern_dict["video_indices"] == [0, 1, 2]
        assert pattern_dict["confidence"] == 0.85
        assert pattern_dict["relationship_type"] == "agreement"
        assert pattern_dict["evidence"] == ["evidence1", "evidence2"]