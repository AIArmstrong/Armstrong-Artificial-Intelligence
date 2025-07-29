"""
AAI Brain Integration Connector
Connects YouTube analyzer with AAI Brain modules and memory system

Provides seamless integration with the AAI intelligence framework.
"""

import asyncio
import json
import logging
import sys
from pathlib import Path
from typing import Dict, Any, Optional, List
from datetime import datetime

# Add AAI brain modules to path
sys.path.append('/mnt/c/Users/Brandon/AAI/AI-Intelligence/brain/modules')

try:
    from foundation_layer.unified_intelligence_coordinator import UnifiedIntelligenceCoordinator
    from memory_layer.workflow_memory import WorkflowMemory
    from intelligence_layer.decision_neural import DecisionNeural
except ImportError as e:
    logging.warning(f"⚠️ AAI Brain modules not available: {e}")
    # Create placeholder classes for development
    class UnifiedIntelligenceCoordinator:
        async def coordinate_analysis(self, *args, **kwargs): return {}
    class WorkflowMemory:
        async def store_context(self, *args, **kwargs): return True
    class DecisionNeural:
        async def analyze_decision(self, *args, **kwargs): return {}

from ...config.settings import get_settings

logger = logging.getLogger(__name__)

class AAIBrainConnector:
    """
    Connector for integrating YouTube analyzer with AAI Brain system
    
    Features:
    - Memory integration for analysis context
    - Intelligence coordination with brain modules
    - Decision neural integration for quality scoring
    - Workflow memory for session tracking
    """
    
    def __init__(self):
        self.settings = get_settings()
        self.brain_path = Path(self.settings.aai_brain_path)
        self.claude_md_path = Path(self.settings.claude_md_path)
        
        # Initialize brain components
        self.intelligence_coordinator = None
        self.workflow_memory = None
        self.decision_neural = None
        self.initialized = False
    
    async def initialize(self):
        """Initialize AAI Brain connections"""
        try:
            # Initialize brain components
            self.intelligence_coordinator = UnifiedIntelligenceCoordinator()
            self.workflow_memory = WorkflowMemory()
            self.decision_neural = DecisionNeural()
            
            # Verify brain system availability
            await self._verify_brain_system()
            
            self.initialized = True
            logger.info("✅ AAI Brain connector initialized successfully")
            
        except Exception as e:
            logger.warning(f"⚠️ AAI Brain initialization failed: {e}")
            # Continue in degraded mode
            self.initialized = False
    
    async def health_check(self) -> bool:
        """Health check for AAI Brain integration"""
        if not self.initialized:
            return False
        
        try:
            # Test basic connectivity
            await self._verify_brain_system()
            return True
        except:
            return False
    
    async def store_analysis_context(
        self,
        session_id: str,
        analysis_results: Dict[str, Any],
        synthesis_results: Optional[Dict[str, Any]] = None
    ):
        """Store analysis context in AAI Brain memory system"""
        
        if not self.initialized:
            logger.warning("⚠️ AAI Brain not initialized, skipping context storage")
            return
        
        try:
            # Prepare context data for AAI Brain
            context_data = {
                "session_id": session_id,
                "session_type": "youtube_multi_video_analysis",
                "timestamp": datetime.utcnow().isoformat(),
                "analysis_summary": self._extract_analysis_summary(analysis_results),
                "synthesis_summary": self._extract_synthesis_summary(synthesis_results) if synthesis_results else None,
                "key_insights": self._extract_key_insights(analysis_results, synthesis_results),
                "metadata": {
                    "total_videos": analysis_results.get("total_videos", 0),
                    "successful_analyses": analysis_results.get("successful_analyses", 0),
                    "processing_time": analysis_results.get("processing_time", 0),
                    "cost_estimate": analysis_results.get("cost_estimate", 0)
                }
            }
            
            # Store in workflow memory
            await self.workflow_memory.store_context(
                context_id=session_id,
                context_type="youtube_analysis",
                context_data=context_data
            )
            
            # Coordinate with intelligence system
            intelligence_insights = await self.intelligence_coordinator.coordinate_analysis(
                analysis_type="youtube_multi_video",
                data=context_data
            )
            
            # Store intelligence insights
            if intelligence_insights:
                context_data["intelligence_insights"] = intelligence_insights
                await self.workflow_memory.store_context(
                    context_id=f"{session_id}_intelligence",
                    context_type="intelligence_insights",
                    context_data=intelligence_insights
                )
            
            logger.info(f"💾 Stored analysis context in AAI Brain: {session_id}")
            
        except Exception as e:
            logger.error(f"❌ Failed to store context in AAI Brain: {e}")
    
    async def enhance_analysis_with_brain(
        self,
        video_analysis: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Enhance video analysis using AAI Brain intelligence"""
        
        if not self.initialized:
            return video_analysis
        
        try:
            # Use decision neural for quality scoring
            decision_analysis = await self.decision_neural.analyze_decision(
                decision_context="video_analysis_quality",
                decision_data=video_analysis,
                context=context
            )
            
            # Enhance analysis with brain insights
            enhanced_analysis = video_analysis.copy()
            enhanced_analysis["brain_enhancement"] = {
                "quality_score": decision_analysis.get("confidence_score", 0.0),
                "improvement_suggestions": decision_analysis.get("recommendations", []),
                "intelligence_insights": decision_analysis.get("insights", {}),
                "brain_timestamp": datetime.utcnow().isoformat()
            }
            
            return enhanced_analysis
            
        except Exception as e:
            logger.error(f"❌ Brain enhancement failed: {e}")
            return video_analysis
    
    async def get_related_context(
        self,
        themes: List[str],
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """Get related analysis context from AAI Brain memory"""
        
        if not self.initialized:
            return []
        
        try:
            # Query workflow memory for related contexts
            related_contexts = []
            
            for theme in themes[:3]:  # Limit theme searches
                contexts = await self.workflow_memory.query_context(
                    query_type="theme_based",
                    query_params={"theme": theme},
                    limit=limit
                )
                
                if contexts:
                    related_contexts.extend(contexts)
            
            # Remove duplicates and sort by relevance
            unique_contexts = self._deduplicate_contexts(related_contexts)
            return unique_contexts[:limit]
            
        except Exception as e:
            logger.error(f"❌ Failed to get related context: {e}")
            return []
    
    async def update_brain_knowledge(
        self,
        session_id: str,
        learnings: List[str],
        patterns: List[Dict[str, Any]]
    ):
        """Update AAI Brain knowledge base with new learnings"""
        
        if not self.initialized:
            return
        
        try:
            # Prepare learning data
            learning_data = {
                "session_id": session_id,
                "source": "youtube_multi_video_analyzer",
                "timestamp": datetime.utcnow().isoformat(),
                "learnings": learnings,
                "patterns": patterns,
                "domain": "video_content_analysis"
            }
            
            # Store learnings in brain system
            await self.intelligence_coordinator.update_knowledge(
                knowledge_type="analysis_patterns",
                knowledge_data=learning_data
            )
            
            logger.info(f"🧠 Updated brain knowledge from session {session_id}")
            
        except Exception as e:
            logger.error(f"❌ Failed to update brain knowledge: {e}")
    
    async def get_analysis_recommendations(
        self,
        video_metadata: List[Dict[str, Any]],
        user_context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Get analysis recommendations from AAI Brain"""
        
        if not self.initialized:
            return {"recommendations": [], "confidence": 0.0}
        
        try:
            # Prepare recommendation request
            recommendation_data = {
                "video_count": len(video_metadata),
                "video_metadata": video_metadata,
                "user_context": user_context,
                "analysis_type": "multi_video_youtube"
            }
            
            # Get recommendations from intelligence coordinator
            recommendations = await self.intelligence_coordinator.get_recommendations(
                request_type="analysis_optimization",
                request_data=recommendation_data
            )
            
            return recommendations or {"recommendations": [], "confidence": 0.0}
            
        except Exception as e:
            logger.error(f"❌ Failed to get recommendations: {e}")
            return {"recommendations": [], "confidence": 0.0}
    
    async def _verify_brain_system(self):
        """Verify AAI Brain system availability"""
        
        # Check if brain path exists
        if not self.brain_path.exists():
            raise Exception(f"AAI Brain path not found: {self.brain_path}")
        
        # Check if CLAUDE.md exists
        if not self.claude_md_path.exists():
            raise Exception(f"CLAUDE.md not found: {self.claude_md_path}")
        
        # Test component availability
        if self.intelligence_coordinator:
            await self.intelligence_coordinator.health_check()
    
    def _extract_analysis_summary(self, analysis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Extract high-level summary from analysis results"""
        
        return {
            "total_videos": analysis_results.get("total_videos", 0),
            "successful_analyses": analysis_results.get("successful_analyses", 0),
            "failed_analyses": analysis_results.get("failed_analyses", 0),
            "processing_time": analysis_results.get("processing_time", 0),
            "cost_estimate": analysis_results.get("cost_estimate", 0),
            "analysis_type": analysis_results.get("analysis_type", "unknown")
        }
    
    def _extract_synthesis_summary(self, synthesis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Extract summary from synthesis results"""
        
        unified_insights = synthesis_results.get("unified_insights", {})
        
        return {
            "total_patterns": synthesis_results.get("patterns_detected", 0),
            "relationships_mapped": synthesis_results.get("relationships_mapped", 0),
            "dominant_themes": len(unified_insights.get("dominant_themes", [])),
            "key_agreements": len(unified_insights.get("key_agreements", [])),
            "contradictions": len(unified_insights.get("notable_contradictions", [])),
            "confidence_score": unified_insights.get("confidence_score", 0.0),
            "processing_time": synthesis_results.get("processing_time", 0)
        }
    
    def _extract_key_insights(
        self,
        analysis_results: Dict[str, Any],
        synthesis_results: Optional[Dict[str, Any]] = None
    ) -> List[str]:
        """Extract key insights for brain storage"""
        
        insights = []
        
        # Extract from analysis results
        results = analysis_results.get("results", [])
        for result in results[:3]:  # Top 3 videos
            analysis = result.get("analysis", {})
            if isinstance(analysis, str):
                try:
                    analysis = json.loads(analysis)
                except:
                    continue
            
            key_points = analysis.get("key_points", [])
            insights.extend(key_points[:2])  # Top 2 points per video
        
        # Extract from synthesis results
        if synthesis_results:
            unified_insights = synthesis_results.get("unified_insights", {})
            dominant_themes = unified_insights.get("dominant_themes", [])
            
            for theme in dominant_themes[:3]:  # Top 3 themes
                insights.append(f"Theme: {theme.get('theme', 'unknown')} (score: {theme.get('score', 0)})")
        
        return insights[:10]  # Limit to top 10 insights
    
    def _deduplicate_contexts(self, contexts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicate contexts based on content similarity"""
        
        unique_contexts = []
        seen_ids = set()
        
        for context in contexts:
            context_id = context.get("context_id")
            if context_id and context_id not in seen_ids:
                unique_contexts.append(context)
                seen_ids.add(context_id)
        
        return unique_contexts