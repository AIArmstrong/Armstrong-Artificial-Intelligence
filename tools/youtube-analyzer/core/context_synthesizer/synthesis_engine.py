"""
Context Synthesis Engine
Advanced cross-video context synthesis with temporal embedding and relationship mapping

Implements academic research patterns for context-aware temporal embedding
and hierarchical processing from the comprehensive PRP.
"""

import asyncio
import logging
import json
import time
from typing import List, Dict, Any, Optional, Tuple
from collections import defaultdict, Counter
import re
from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass
class VideoInsight:
    """Structured video insight for analysis"""
    video_index: int
    video_url: str
    theme: str
    content: str
    confidence: float
    timestamp: Optional[str] = None
    category: Optional[str] = None

@dataclass
class CrossVideoPattern:
    """Cross-video pattern detection result"""
    pattern_id: str
    theme: str
    frequency: int
    video_indices: List[int]
    confidence: float
    relationship_type: str  # "agreement", "contradiction", "evolution", "complement"
    evidence: List[str]

class ContextSynthesizer:
    """
    Advanced context synthesis engine for multi-video analysis
    
    Features:
    - Context-aware temporal embedding
    - Cross-video pattern recognition
    - Relationship mapping and contradiction detection
    - Hierarchical insight aggregation
    """
    
    def __init__(self):
        self.pattern_cache = {}
        self.relationship_weights = {
            "agreement": 1.0,
            "contradiction": 0.8,
            "evolution": 0.9,
            "complement": 0.85
        }
        
    async def synthesize_cross_video_context(
        self,
        batch_results: Dict[str, Any],
        session_id: str
    ) -> Dict[str, Any]:
        """
        Main synthesis function - aggregates insights across all videos
        
        Args:
            batch_results: Results from MultiVideoAnalyzer
            session_id: Session ID for tracking
            
        Returns:
            Synthesized cross-video insights and relationships
        """
        start_time = time.time()
        
        try:
            logger.info(f"🧠 Starting cross-video synthesis for session {session_id}")
            
            video_results = batch_results.get("results", [])
            if not video_results:
                raise ValueError("No video results to synthesize")
            
            # Extract structured insights from all videos
            all_insights = await self._extract_structured_insights(video_results)
            logger.info(f"📊 Extracted {len(all_insights)} insights across {len(video_results)} videos")
            
            # Detect cross-video patterns
            patterns = await self._detect_cross_video_patterns(all_insights)
            logger.info(f"🔍 Detected {len(patterns)} cross-video patterns")
            
            # Create relationship mappings
            relationships = await self._map_video_relationships(all_insights, patterns)
            logger.info(f"🕸️ Mapped {len(relationships)} video relationships")
            
            # Generate temporal embeddings
            embeddings = await self._create_temporal_embeddings(all_insights, patterns)
            
            # Synthesize unified insights
            unified_insights = await self._generate_unified_insights(
                all_insights, patterns, relationships, embeddings
            )
            
            # Create cross-reference map
            cross_references = await self._create_cross_reference_map(patterns, video_results)
            
            processing_time = time.time() - start_time
            
            # Compile synthesis results
            synthesis_results = {
                "session_id": session_id,
                "synthesis_type": "cross_video_context",
                "total_insights": len(all_insights),
                "patterns_detected": len(patterns),
                "relationships_mapped": len(relationships),
                "processing_time": processing_time,
                "unified_insights": unified_insights,
                "cross_video_patterns": [self._pattern_to_dict(p) for p in patterns],
                "video_relationships": relationships,
                "cross_references": cross_references,
                "temporal_embeddings": embeddings,
                "metadata": {
                    "synthesis_algorithm": "context_aware_temporal_embedding",
                    "pattern_threshold": 0.7,
                    "relationship_confidence": 0.8,
                    "timestamp": time.time()
                }
            }
            
            logger.info(f"✅ Cross-video synthesis completed in {processing_time:.2f}s")
            return synthesis_results
            
        except Exception as e:
            logger.error(f"❌ Cross-video synthesis failed: {str(e)}")
            raise
    
    async def _extract_structured_insights(
        self,
        video_results: List[Dict[str, Any]]
    ) -> List[VideoInsight]:
        """Extract and structure insights from video analysis results"""
        
        all_insights = []
        
        for video_result in video_results:
            try:
                video_index = video_result.get("video_index", 0)
                video_url = video_result.get("video_url", "")
                analysis_content = video_result.get("analysis", "")
                
                # Parse JSON analysis if possible
                if isinstance(analysis_content, str):
                    try:
                        analysis_data = json.loads(analysis_content)
                    except json.JSONDecodeError:
                        analysis_data = {"content": analysis_content}
                else:
                    analysis_data = analysis_content
                
                # Extract key themes and insights
                insights = await self._parse_video_insights(
                    analysis_data, video_index, video_url
                )
                
                all_insights.extend(insights)
                
            except Exception as e:
                logger.warning(f"⚠️ Failed to extract insights from video {video_index}: {str(e)}")
        
        return all_insights
    
    async def _parse_video_insights(
        self,
        analysis_data: Dict[str, Any],
        video_index: int,
        video_url: str
    ) -> List[VideoInsight]:
        """Parse individual video analysis into structured insights"""
        
        insights = []
        
        # Extract main themes
        themes = analysis_data.get("themes", [])
        if isinstance(themes, list):
            for theme_data in themes:
                if isinstance(theme_data, dict):
                    insight = VideoInsight(
                        video_index=video_index,
                        video_url=video_url,
                        theme=theme_data.get("name", "unknown"),
                        content=theme_data.get("description", ""),
                        confidence=theme_data.get("confidence", 0.5),
                        category="theme"
                    )
                    insights.append(insight)
        
        # Extract key points
        key_points = analysis_data.get("key_points", [])
        if isinstance(key_points, list):
            for point in key_points:
                if isinstance(point, str):
                    insight = VideoInsight(
                        video_index=video_index,
                        video_url=video_url,
                        theme=self._extract_theme_from_text(point),
                        content=point,
                        confidence=0.7,
                        category="key_point"
                    )
                    insights.append(insight)
        
        # Extract insights from free-form content
        content = analysis_data.get("content", "")
        if isinstance(content, str) and content:
            extracted_insights = await self._extract_insights_from_text(
                content, video_index, video_url
            )
            insights.extend(extracted_insights)
        
        return insights
    
    async def _detect_cross_video_patterns(
        self,
        insights: List[VideoInsight]
    ) -> List[CrossVideoPattern]:
        """Detect patterns and themes across multiple videos"""
        
        patterns = []
        
        # Group insights by theme
        theme_groups = defaultdict(list)
        for insight in insights:
            theme_groups[insight.theme].append(insight)
        
        pattern_id = 0
        
        for theme, theme_insights in theme_groups.items():
            if len(theme_insights) < 2:  # Need at least 2 videos for cross-video pattern
                continue
                
            # Check if pattern appears across multiple videos
            video_indices = list(set(insight.video_index for insight in theme_insights))
            
            if len(video_indices) >= 2:  # Pattern appears in 2+ videos
                
                # Calculate pattern confidence
                confidence = min(1.0, len(video_indices) / len(set(i.video_index for i in insights)))
                
                # Determine relationship type
                relationship_type = await self._determine_relationship_type(theme_insights)
                
                # Extract evidence
                evidence = [insight.content for insight in theme_insights[:5]]  # Top 5 pieces of evidence
                
                pattern = CrossVideoPattern(
                    pattern_id=f"pattern_{pattern_id}",
                    theme=theme,
                    frequency=len(theme_insights),
                    video_indices=video_indices,
                    confidence=confidence,
                    relationship_type=relationship_type,
                    evidence=evidence
                )
                
                patterns.append(pattern)
                pattern_id += 1
        
        # Sort patterns by confidence and frequency
        patterns.sort(key=lambda p: (p.confidence, p.frequency), reverse=True)
        
        return patterns
    
    async def _map_video_relationships(
        self,
        insights: List[VideoInsight],
        patterns: List[CrossVideoPattern]
    ) -> Dict[str, Any]:
        """Map relationships between videos based on shared patterns"""
        
        relationships = {
            "agreements": [],
            "contradictions": [],
            "evolutions": [],
            "complements": []
        }
        
        # Get unique video pairs
        video_indices = list(set(insight.video_index for insight in insights))
        video_pairs = [(i, j) for i in video_indices for j in video_indices if i < j]
        
        for video_i, video_j in video_pairs:
            shared_patterns = [
                p for p in patterns 
                if video_i in p.video_indices and video_j in p.video_indices
            ]
            
            if shared_patterns:
                # Calculate relationship strength
                strength = sum(p.confidence * self.relationship_weights.get(p.relationship_type, 0.5) 
                             for p in shared_patterns) / len(shared_patterns)
                
                # Categorize relationship
                dominant_type = max(shared_patterns, key=lambda p: p.confidence).relationship_type
                
                relationship = {
                    "video_pair": [video_i, video_j],
                    "shared_patterns": len(shared_patterns),
                    "strength": strength,
                    "pattern_details": [
                        {
                            "theme": p.theme,
                            "type": p.relationship_type,
                            "confidence": p.confidence
                        }
                        for p in shared_patterns
                    ]
                }
                
                relationships[f"{dominant_type}s"].append(relationship)
        
        return relationships
    
    async def _create_temporal_embeddings(
        self,
        insights: List[VideoInsight],
        patterns: List[CrossVideoPattern]
    ) -> Dict[str, Any]:
        """Create context-aware temporal embeddings"""
        
        embeddings = {
            "theme_embeddings": {},
            "video_embeddings": {},
            "pattern_embeddings": {}
        }
        
        # Create theme embeddings based on co-occurrence
        theme_cooccurrence = defaultdict(lambda: defaultdict(int))
        
        for pattern in patterns:
            for i, video_idx in enumerate(pattern.video_indices):
                for j, other_video_idx in enumerate(pattern.video_indices):
                    if i != j:
                        theme_cooccurrence[pattern.theme][f"video_{other_video_idx}"] += 1
        
        embeddings["theme_embeddings"] = dict(theme_cooccurrence)
        
        # Create video embeddings based on shared themes
        video_embeddings = defaultdict(list)
        for insight in insights:
            video_embeddings[f"video_{insight.video_index}"].append({
                "theme": insight.theme,
                "confidence": insight.confidence,
                "category": insight.category
            })
        
        embeddings["video_embeddings"] = dict(video_embeddings)
        
        return embeddings
    
    async def _generate_unified_insights(
        self,
        insights: List[VideoInsight],
        patterns: List[CrossVideoPattern],
        relationships: Dict[str, Any],
        embeddings: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate unified insights from cross-video analysis"""
        
        unified_insights = {
            "dominant_themes": [],
            "key_agreements": [],
            "notable_contradictions": [],
            "evolutionary_trends": [],
            "complementary_perspectives": [],
            "overall_narrative": "",
            "confidence_score": 0.0
        }
        
        # Extract dominant themes
        theme_scores = Counter()
        for pattern in patterns:
            theme_scores[pattern.theme] += pattern.confidence * pattern.frequency
        
        unified_insights["dominant_themes"] = [
            {
                "theme": theme,
                "score": score,
                "video_count": len([p for p in patterns if p.theme == theme and len(p.video_indices) > 0]),
                "evidence_count": sum(p.frequency for p in patterns if p.theme == theme)
            }
            for theme, score in theme_scores.most_common(10)
        ]
        
        # Extract key agreements
        agreement_patterns = [p for p in patterns if p.relationship_type == "agreement"]
        unified_insights["key_agreements"] = [
            {
                "theme": p.theme,
                "video_count": len(p.video_indices),
                "confidence": p.confidence,
                "summary": p.evidence[0] if p.evidence else ""
            }
            for p in sorted(agreement_patterns, key=lambda x: x.confidence, reverse=True)[:5]
        ]
        
        # Extract contradictions
        contradiction_patterns = [p for p in patterns if p.relationship_type == "contradiction"]
        unified_insights["notable_contradictions"] = [
            {
                "theme": p.theme,
                "video_indices": p.video_indices,
                "confidence": p.confidence,
                "details": p.evidence[:2]
            }
            for p in sorted(contradiction_patterns, key=lambda x: x.confidence, reverse=True)[:3]
        ]
        
        # Calculate overall confidence
        if patterns:
            unified_insights["confidence_score"] = sum(p.confidence for p in patterns) / len(patterns)
        
        # Generate narrative summary
        unified_insights["overall_narrative"] = await self._generate_narrative_summary(
            unified_insights, patterns, len(set(i.video_index for i in insights))
        )
        
        return unified_insights
    
    async def _create_cross_reference_map(
        self,
        patterns: List[CrossVideoPattern],
        video_results: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Create cross-reference map for easy navigation"""
        
        cross_references = {
            "theme_to_videos": defaultdict(list),
            "video_to_themes": defaultdict(list),
            "pattern_connections": []
        }
        
        for pattern in patterns:
            for video_idx in pattern.video_indices:
                cross_references["theme_to_videos"][pattern.theme].append(video_idx)
                cross_references["video_to_themes"][video_idx].append(pattern.theme)
        
        # Convert defaultdicts to regular dicts
        cross_references["theme_to_videos"] = dict(cross_references["theme_to_videos"])
        cross_references["video_to_themes"] = dict(cross_references["video_to_themes"])
        
        return cross_references
    
    def _extract_theme_from_text(self, text: str) -> str:
        """Extract main theme from text content"""
        # Simple keyword-based theme extraction
        # In production, this would use more sophisticated NLP
        
        common_themes = {
            "business": ["business", "company", "profit", "revenue", "market"],
            "technology": ["technology", "software", "digital", "ai", "tech"],
            "education": ["learn", "teach", "education", "knowledge", "skill"],
            "health": ["health", "fitness", "wellness", "medical", "exercise"],
            "lifestyle": ["lifestyle", "life", "personal", "daily", "routine"]
        }
        
        text_lower = text.lower()
        
        for theme, keywords in common_themes.items():
            if any(keyword in text_lower for keyword in keywords):
                return theme
        
        # Extract first few words as theme if no match
        words = text.split()[:3]
        return " ".join(words) if words else "general"
    
    async def _extract_insights_from_text(
        self,
        text: str,
        video_index: int,
        video_url: str
    ) -> List[VideoInsight]:
        """Extract insights from free-form text content"""
        
        insights = []
        
        # Split text into sentences/paragraphs
        sentences = re.split(r'[.!?]+', text)
        
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) > 20:  # Filter out very short sentences
                theme = self._extract_theme_from_text(sentence)
                
                insight = VideoInsight(
                    video_index=video_index,
                    video_url=video_url,
                    theme=theme,
                    content=sentence,
                    confidence=0.6,  # Default confidence for extracted text
                    category="extracted"
                )
                
                insights.append(insight)
        
        return insights[:10]  # Limit to top 10 insights per video
    
    async def _determine_relationship_type(
        self,
        theme_insights: List[VideoInsight]
    ) -> str:
        """Determine the type of relationship between insights on the same theme"""
        
        # Simple heuristic - in production this would be more sophisticated
        
        # Look for contradiction indicators
        contradiction_words = ["but", "however", "although", "contrary", "opposite", "disagree"]
        agreement_words = ["also", "similarly", "likewise", "agree", "confirm", "support"]
        evolution_words = ["now", "later", "then", "next", "evolved", "changed", "updated"]
        
        content_text = " ".join(insight.content.lower() for insight in theme_insights)
        
        if any(word in content_text for word in contradiction_words):
            return "contradiction"
        elif any(word in content_text for word in evolution_words):
            return "evolution"
        elif any(word in content_text for word in agreement_words):
            return "agreement"
        else:
            return "complement"
    
    def _pattern_to_dict(self, pattern: CrossVideoPattern) -> Dict[str, Any]:
        """Convert CrossVideoPattern to dictionary"""
        return {
            "pattern_id": pattern.pattern_id,
            "theme": pattern.theme,
            "frequency": pattern.frequency,
            "video_indices": pattern.video_indices,
            "confidence": pattern.confidence,
            "relationship_type": pattern.relationship_type,
            "evidence": pattern.evidence
        }
    
    async def _generate_narrative_summary(
        self,
        unified_insights: Dict[str, Any],
        patterns: List[CrossVideoPattern],
        total_videos: int
    ) -> str:
        """Generate a narrative summary of the cross-video analysis"""
        
        dominant_themes = unified_insights.get("dominant_themes", [])
        agreements = unified_insights.get("key_agreements", [])
        contradictions = unified_insights.get("notable_contradictions", [])
        
        narrative = f"Analysis of {total_videos} videos revealed {len(patterns)} cross-video patterns. "
        
        if dominant_themes:
            top_theme = dominant_themes[0]
            narrative += f"The dominant theme '{top_theme['theme']}' appeared across {top_theme['video_count']} videos. "
        
        if agreements:
            narrative += f"Strong agreements were found on {len(agreements)} topics, "
        
        if contradictions:
            narrative += f"with {len(contradictions)} notable contradictions identified. "
        else:
            narrative += "with high consistency across all videos. "
        
        confidence = unified_insights.get("confidence_score", 0)
        narrative += f"Overall analysis confidence: {confidence:.1%}."
        
        return narrative