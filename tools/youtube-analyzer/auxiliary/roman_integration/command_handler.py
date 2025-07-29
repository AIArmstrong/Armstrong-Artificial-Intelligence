"""
Roman Command System Integration Handler
Handles integration with AAI Roman command system for seamless operation

Provides command parsing, validation, and execution integration.
"""

import asyncio
import logging
import json
from typing import Dict, Any, Optional, List
from datetime import datetime

from ...config.settings import get_settings
from ...core.multi_video_analyzer.analyzer_engine import MultiVideoAnalyzer
from ...core.context_synthesizer.synthesis_engine import ContextSynthesizer
from ...core.batch_processor.batch_coordinator import BatchProcessor
from ..aai_integration.brain_connector import AAIBrainConnector

logger = logging.getLogger(__name__)

class RomanCommandHandler:
    """
    Roman Command System integration handler
    
    Features:
    - Command parsing and validation
    - Multi-video analysis execution
    - Progress reporting to Roman system
    - Result formatting for Roman responses
    - Integration with AAI Brain modules
    """
    
    def __init__(self):
        self.settings = get_settings()
        self.analyzer = MultiVideoAnalyzer()
        self.synthesizer = ContextSynthesizer()
        self.batch_processor = BatchProcessor()
        self.brain_connector = AAIBrainConnector()
        
        # Roman command mappings
        self.command_mappings = {
            "/multi-video-analyze": self.handle_multi_video_analyze,
            "/video-insights": self.handle_video_insights,
            "/context-map": self.handle_context_map,
            "/cost-report": self.handle_cost_report,
            "/youtube-batch": self.handle_youtube_batch
        }
    
    async def process_command(self, command_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process Roman command request
        
        Args:
            command_data: Command data from Roman system
            
        Returns:
            Formatted response for Roman system
        """
        try:
            command = command_data.get("command", "")
            args = command_data.get("args", [])
            kwargs = command_data.get("kwargs", {})
            user_context = command_data.get("user_context", {})
            
            logger.info(f"🏛️ Processing Roman command: {command}")
            
            # Validate command
            if command not in self.command_mappings:
                return self._create_error_response(
                    f"Unknown command: {command}",
                    "COMMAND_NOT_FOUND"
                )
            
            # Execute command
            handler = self.command_mappings[command]
            result = await handler(args, kwargs, user_context)
            
            # Format response for Roman system
            return self._create_success_response(result, command)
            
        except Exception as e:
            logger.error(f"❌ Roman command processing failed: {str(e)}")
            return self._create_error_response(str(e), "PROCESSING_ERROR")
    
    async def handle_multi_video_analyze(
        self,
        args: List[str],
        kwargs: Dict[str, Any],
        user_context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Handle /multi-video-analyze command"""
        
        # Parse video URLs from args
        video_urls = []
        for arg in args:
            if "youtube.com" in arg or "youtu.be" in arg:
                video_urls.append(arg)
        
        if not video_urls:
            raise ValueError("No valid YouTube URLs provided")
        
        # Extract parameters
        analysis_type = kwargs.get("analysis_type", "comprehensive")
        context_synthesis = kwargs.get("context_synthesis", True)
        output_format = kwargs.get("output_format", "json")
        user_prompt = kwargs.get("user_prompt")
        
        # Create batch session
        session_id = await self.batch_processor.create_session(
            video_urls=video_urls,
            analysis_type=analysis_type,
            context_synthesis=context_synthesis,
            output_format=output_format,
            user_prompt=user_prompt
        )
        
        # Start analysis (non-blocking)
        asyncio.create_task(self._execute_analysis_task(
            session_id, video_urls, analysis_type, context_synthesis, user_prompt
        ))
        
        return {
            "session_id": session_id,
            "status": "processing",
            "video_count": len(video_urls),
            "analysis_type": analysis_type,
            "message": f"Started analysis of {len(video_urls)} videos",
            "estimated_time": f"{len(video_urls) * 30} seconds"
        }
    
    async def handle_video_insights(
        self,
        args: List[str],
        kwargs: Dict[str, Any],
        user_context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Handle /video-insights command"""
        
        session_id = args[0] if args else kwargs.get("session_id")
        
        if not session_id:
            raise ValueError("Session ID required")
        
        # Get session results
        results = await self.batch_processor.get_session_results(session_id)
        
        if not results:
            # Check if still processing
            status = await self.batch_processor.get_session_status(session_id)
            if status:
                return {
                    "session_id": session_id,
                    "status": status["status"],
                    "progress": status["progress"],
                    "message": f"Analysis {status['status']} - {status['progress']:.1%} complete"
                }
            else:
                raise ValueError(f"Session {session_id} not found")
        
        # Format insights for Roman display
        return self._format_insights_for_roman(results)
    
    async def handle_context_map(
        self,
        args: List[str],
        kwargs: Dict[str, Any],
        user_context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Handle /context-map command"""
        
        session_id = args[0] if args else kwargs.get("session_id")
        
        if not session_id:
            raise ValueError("Session ID required")
        
        results = await self.batch_processor.get_session_results(session_id)
        
        if not results:
            raise ValueError(f"No results found for session {session_id}")
        
        synthesis_results = results.get("synthesis_results")
        
        if not synthesis_results:
            raise ValueError("No context synthesis results available")
        
        # Create context map visualization
        return self._create_context_map(synthesis_results)
    
    async def handle_cost_report(
        self,
        args: List[str],
        kwargs: Dict[str, Any],
        user_context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Handle /cost-report command"""
        
        timeframe = args[0] if args else kwargs.get("timeframe", "today")
        
        # Get active sessions for cost calculation
        active_sessions = await self.batch_processor.get_active_sessions()
        
        # Calculate cost estimates
        total_cost = 0.0
        session_count = 0
        video_count = 0
        
        for session in active_sessions:
            session_results = await self.batch_processor.get_session_results(
                session["session_id"]
            )
            
            if session_results:
                cost = session_results.get("analysis_results", {}).get("cost_estimate", 0)
                total_cost += cost
                session_count += 1
                video_count += session_results.get("videos_analyzed", 0)
        
        return {
            "timeframe": timeframe,
            "total_cost": total_cost,
            "session_count": session_count,
            "videos_analyzed": video_count,
            "average_cost_per_video": total_cost / max(video_count, 1),
            "cost_breakdown": {
                "api_calls": total_cost * 0.95,  # Assume 95% API costs
                "processing": total_cost * 0.05   # Assume 5% processing costs
            }
        }
    
    async def handle_youtube_batch(
        self,
        args: List[str],
        kwargs: Dict[str, Any],
        user_context: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Handle /youtube-batch command (alias for multi-video-analyze)"""
        
        return await self.handle_multi_video_analyze(args, kwargs, user_context)
    
    async def _execute_analysis_task(
        self,
        session_id: str,
        video_urls: List[str],
        analysis_type: str,
        context_synthesis: bool,
        user_prompt: Optional[str]
    ):
        """Execute analysis task in background"""
        
        try:
            # Update status to processing
            await self.batch_processor.update_session_status(
                session_id, "processing", 0.1, "Starting video analysis"
            )
            
            # Perform video analysis
            analysis_results = await self.analyzer.analyze_video_batch(
                video_urls=video_urls,
                analysis_type=analysis_type,
                user_prompt=user_prompt,
                session_id=session_id
            )
            
            # Update progress
            await self.batch_processor.update_session_status(
                session_id, "synthesizing", 0.8, "Performing context synthesis"
            )
            
            # Perform context synthesis if enabled
            synthesis_results = None
            if context_synthesis:
                synthesis_results = await self.synthesizer.synthesize_cross_video_context(
                    analysis_results, session_id
                )
            
            # Store results
            await self.batch_processor.store_session_results(
                session_id, analysis_results, synthesis_results
            )
            
            # Integrate with AAI Brain
            await self.brain_connector.store_analysis_context(
                session_id, analysis_results, synthesis_results
            )
            
            # Mark as completed
            await self.batch_processor.update_session_status(
                session_id, "completed", 1.0, "Analysis completed successfully"
            )
            
            logger.info(f"✅ Roman command analysis completed: {session_id}")
            
        except Exception as e:
            logger.error(f"❌ Roman command analysis failed: {e}")
            await self.batch_processor.update_session_status(
                session_id, "failed", 0.0, f"Analysis failed: {str(e)}"
            )
    
    def _format_insights_for_roman(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Format analysis results for Roman system display"""
        
        analysis_results = results.get("analysis_results", {})
        synthesis_results = results.get("synthesis_results")
        
        # Extract key insights
        video_insights = []
        for result in analysis_results.get("results", []):
            analysis = result.get("analysis", {})
            if isinstance(analysis, str):
                try:
                    analysis = json.loads(analysis)
                except:
                    analysis = {"content": analysis}
            
            video_insights.append({
                "video_url": result.get("video_url", ""),
                "video_index": result.get("video_index", 0),
                "key_points": analysis.get("key_points", []),
                "main_themes": analysis.get("themes", []),
                "confidence": analysis.get("confidence_score", 0.0)
            })
        
        # Format cross-video insights
        cross_video_insights = {}
        if synthesis_results:
            unified_insights = synthesis_results.get("unified_insights", {})
            cross_video_insights = {
                "dominant_themes": unified_insights.get("dominant_themes", []),
                "key_agreements": unified_insights.get("key_agreements", []),
                "contradictions": unified_insights.get("notable_contradictions", []),
                "overall_narrative": unified_insights.get("overall_narrative", ""),
                "confidence_score": unified_insights.get("confidence_score", 0.0)
            }
        
        return {
            "session_id": results["session_id"],
            "videos_analyzed": results["videos_analyzed"],
            "processing_time": results["processing_time"],
            "cost_estimate": results["cost_estimate"],
            "video_insights": video_insights,
            "cross_video_insights": cross_video_insights,
            "completed_at": results["completed_at"]
        }
    
    def _create_context_map(self, synthesis_results: Dict[str, Any]) -> Dict[str, Any]:
        """Create context map visualization data"""
        
        patterns = synthesis_results.get("cross_video_patterns", [])
        relationships = synthesis_results.get("video_relationships", {})
        cross_references = synthesis_results.get("cross_references", {})
        
        # Create nodes (videos and themes)
        nodes = []
        edges = []
        
        # Add video nodes
        video_indices = set()
        for pattern in patterns:
            video_indices.update(pattern.get("video_indices", []))
        
        for video_idx in video_indices:
            nodes.append({
                "id": f"video_{video_idx}",
                "type": "video",
                "label": f"Video {video_idx}",
                "size": 10
            })
        
        # Add theme nodes and edges
        for pattern in patterns:
            theme_id = f"theme_{pattern['pattern_id']}"
            nodes.append({
                "id": theme_id,
                "type": "theme",
                "label": pattern["theme"],
                "size": pattern["confidence"] * 20,
                "color": self._get_relationship_color(pattern["relationship_type"])
            })
            
            # Connect theme to videos
            for video_idx in pattern.get("video_indices", []):
                edges.append({
                    "source": f"video_{video_idx}",
                    "target": theme_id,
                    "weight": pattern["confidence"],
                    "type": pattern["relationship_type"]
                })
        
        return {
            "nodes": nodes,
            "edges": edges,
            "metadata": {
                "total_patterns": len(patterns),
                "total_relationships": len(edges),
                "relationship_types": list(set(p["relationship_type"] for p in patterns))
            }
        }
    
    def _get_relationship_color(self, relationship_type: str) -> str:
        """Get color for relationship type"""
        colors = {
            "agreement": "#4CAF50",      # Green
            "contradiction": "#F44336",  # Red
            "evolution": "#FF9800",      # Orange
            "complement": "#2196F3"      # Blue
        }
        return colors.get(relationship_type, "#9E9E9E")  # Grey default
    
    def _create_success_response(
        self,
        result: Dict[str, Any],
        command: str
    ) -> Dict[str, Any]:
        """Create successful Roman command response"""
        
        return {
            "status": "success",
            "command": command,
            "timestamp": datetime.utcnow().isoformat(),
            "data": result,
            "roman_integration": True,
            "system": "youtube_multi_video_analyzer"
        }
    
    def _create_error_response(
        self,
        error_message: str,
        error_code: str
    ) -> Dict[str, Any]:
        """Create error Roman command response"""
        
        return {
            "status": "error",
            "error_code": error_code,
            "error_message": error_message,
            "timestamp": datetime.utcnow().isoformat(),
            "roman_integration": True,
            "system": "youtube_multi_video_analyzer"
        }