"""
Batch Processing Coordinator
Manages batch processing sessions, progress tracking, and result storage

Implements intelligent queuing and session management for multi-video analysis.
"""

import asyncio
import json
import logging
import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, Optional, List
from pathlib import Path
import aiofiles

from ...config.settings import get_settings

logger = logging.getLogger(__name__)

class BatchProcessor:
    """
    Batch processing coordinator for multi-video analysis
    
    Features:
    - Session management and tracking
    - Progress monitoring and updates
    - Result storage and retrieval
    - Queue management for concurrent processing
    """
    
    def __init__(self):
        self.settings = get_settings()
        self.storage_path = Path(self.settings.storage_path)
        self.sessions = {}  # In-memory session tracking
        self.processing_queue = asyncio.Queue()
        self.active_sessions = set()
        
        # Ensure storage directories exist
        self._ensure_storage_directories()
    
    def _ensure_storage_directories(self):
        """Create necessary storage directories"""
        directories = [
            self.storage_path / "batch_results",
            self.storage_path / "context_cache", 
            self.storage_path / "video_metadata",
            self.storage_path / "analysis_cache"
        ]
        
        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
            
        logger.info("✅ Storage directories initialized")
    
    async def create_session(
        self,
        video_urls: List[str],
        analysis_type: str = "comprehensive",
        context_synthesis: bool = True,
        output_format: str = "json",
        user_prompt: Optional[str] = None
    ) -> str:
        """
        Create a new batch processing session
        
        Args:
            video_urls: List of YouTube video URLs
            analysis_type: Type of analysis to perform
            context_synthesis: Whether to perform cross-video synthesis
            output_format: Output format for results
            user_prompt: Custom user prompt
        
        Returns:
            Session ID for tracking
        """
        session_id = str(uuid.uuid4())
        
        session_data = {
            "session_id": session_id,
            "video_urls": video_urls,
            "analysis_type": analysis_type,
            "context_synthesis": context_synthesis,
            "output_format": output_format,
            "user_prompt": user_prompt,
            "status": "created",
            "progress": 0.0,
            "videos_processed": 0,
            "total_videos": len(video_urls),
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat(),
            "estimated_completion": None,
            "error_message": None,
            "results": None
        }
        
        # Store session data
        self.sessions[session_id] = session_data
        await self._save_session_to_disk(session_id, session_data)
        
        logger.info(f"📝 Created session {session_id} for {len(video_urls)} videos")
        return session_id
    
    async def get_session_status(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Get current session status and progress"""
        
        # Try in-memory first
        if session_id in self.sessions:
            return self.sessions[session_id]
        
        # Try loading from disk
        session_data = await self._load_session_from_disk(session_id)
        if session_data:
            self.sessions[session_id] = session_data
            return session_data
        
        return None
    
    async def update_session_status(
        self,
        session_id: str,
        status: str,
        progress: float,
        message: Optional[str] = None,
        videos_processed: Optional[int] = None
    ):
        """Update session status and progress"""
        
        if session_id not in self.sessions:
            logger.warning(f"⚠️ Attempting to update unknown session {session_id}")
            return
        
        session_data = self.sessions[session_id]
        session_data["status"] = status
        session_data["progress"] = progress
        session_data["updated_at"] = datetime.utcnow().isoformat()
        
        if message:
            session_data["status_message"] = message
        
        if videos_processed is not None:
            session_data["videos_processed"] = videos_processed
        
        # Calculate estimated completion time
        if progress > 0 and status == "processing":
            elapsed_time = (
                datetime.utcnow() - datetime.fromisoformat(session_data["created_at"])
            ).total_seconds()
            
            estimated_total_time = elapsed_time / progress
            estimated_completion = (
                datetime.utcnow() + timedelta(seconds=estimated_total_time - elapsed_time)
            )
            session_data["estimated_completion"] = estimated_completion.isoformat()
        
        # Save to disk
        await self._save_session_to_disk(session_id, session_data)
        
        logger.info(f"📊 Updated session {session_id}: {status} ({progress:.1%})")
    
    async def store_session_results(
        self,
        session_id: str,
        analysis_results: Dict[str, Any],
        synthesis_results: Optional[Dict[str, Any]] = None
    ):
        """Store completed analysis results"""
        
        if session_id not in self.sessions:
            logger.error(f"❌ Cannot store results for unknown session {session_id}")
            return
        
        session_data = self.sessions[session_id]
        
        # Prepare results data
        results_data = {
            "session_id": session_id,
            "analysis_results": analysis_results,
            "synthesis_results": synthesis_results,
            "completed_at": datetime.utcnow().isoformat(),
            "processing_time": analysis_results.get("processing_time", 0),
            "cost_estimate": analysis_results.get("cost_estimate", 0),
            "videos_analyzed": analysis_results.get("successful_analyses", 0),
            "total_videos": analysis_results.get("total_videos", 0)
        }
        
        # Update session data
        session_data["results"] = results_data
        session_data["status"] = "completed"
        session_data["progress"] = 1.0
        session_data["completed_at"] = results_data["completed_at"]
        
        # Save results to separate file
        results_file = self.storage_path / "batch_results" / f"{session_id}_results.json"
        await self._save_json_file(results_file, results_data)
        
        # Update session file
        await self._save_session_to_disk(session_id, session_data)
        
        logger.info(f"💾 Stored results for session {session_id}")
    
    async def get_session_results(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Retrieve session results"""
        
        # Check if results are cached in session
        session_data = await self.get_session_status(session_id)
        if not session_data:
            return None
        
        if session_data.get("results"):
            return session_data["results"]
        
        # Try loading from results file
        results_file = self.storage_path / "batch_results" / f"{session_id}_results.json"
        if results_file.exists():
            results_data = await self._load_json_file(results_file)
            return results_data
        
        return None
    
    async def cleanup_old_sessions(self, max_age_hours: int = 24):
        """Clean up old session data"""
        
        cutoff_time = datetime.utcnow() - timedelta(hours=max_age_hours)
        sessions_to_remove = []
        
        for session_id, session_data in self.sessions.items():
            created_at = datetime.fromisoformat(session_data["created_at"])
            if created_at < cutoff_time and session_data["status"] in ["completed", "failed"]:
                sessions_to_remove.append(session_id)
        
        for session_id in sessions_to_remove:
            del self.sessions[session_id]
            
            # Remove disk files
            session_file = self.storage_path / "context_cache" / f"{session_id}_session.json"
            results_file = self.storage_path / "batch_results" / f"{session_id}_results.json"
            
            for file_path in [session_file, results_file]:
                if file_path.exists():
                    file_path.unlink()
        
        if sessions_to_remove:
            logger.info(f"🧹 Cleaned up {len(sessions_to_remove)} old sessions")
    
    async def get_active_sessions(self) -> List[Dict[str, Any]]:
        """Get list of currently active sessions"""
        
        active_sessions = []
        
        for session_id, session_data in self.sessions.items():
            if session_data["status"] in ["created", "processing", "synthesizing"]:
                active_sessions.append({
                    "session_id": session_id,
                    "status": session_data["status"],
                    "progress": session_data["progress"],
                    "total_videos": session_data["total_videos"],
                    "videos_processed": session_data["videos_processed"],
                    "created_at": session_data["created_at"]
                })
        
        return active_sessions
    
    async def cancel_session(self, session_id: str) -> bool:
        """Cancel an active session"""
        
        if session_id not in self.sessions:
            return False
        
        session_data = self.sessions[session_id]
        
        if session_data["status"] in ["completed", "failed", "cancelled"]:
            return False  # Cannot cancel already finished sessions
        
        session_data["status"] = "cancelled"
        session_data["updated_at"] = datetime.utcnow().isoformat()
        session_data["error_message"] = "Session cancelled by user"
        
        await self._save_session_to_disk(session_id, session_data)
        
        # Remove from active processing
        self.active_sessions.discard(session_id)
        
        logger.info(f"🚫 Cancelled session {session_id}")
        return True
    
    async def cleanup(self):
        """Cleanup resources when shutting down"""
        
        # Cancel any active sessions
        active_session_ids = list(self.active_sessions)
        for session_id in active_session_ids:
            await self.cancel_session(session_id)
        
        logger.info("🔄 BatchProcessor cleanup completed")
    
    async def _save_session_to_disk(self, session_id: str, session_data: Dict[str, Any]):
        """Save session data to disk"""
        
        session_file = self.storage_path / "context_cache" / f"{session_id}_session.json"
        await self._save_json_file(session_file, session_data)
    
    async def _load_session_from_disk(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Load session data from disk"""
        
        session_file = self.storage_path / "context_cache" / f"{session_id}_session.json"
        
        if session_file.exists():
            return await self._load_json_file(session_file)
        
        return None
    
    async def _save_json_file(self, file_path: Path, data: Dict[str, Any]):
        """Save data to JSON file asynchronously"""
        
        try:
            async with aiofiles.open(file_path, 'w') as f:
                await f.write(json.dumps(data, indent=2, default=str))
        except Exception as e:
            logger.error(f"❌ Failed to save JSON file {file_path}: {str(e)}")
            raise
    
    async def _load_json_file(self, file_path: Path) -> Optional[Dict[str, Any]]:
        """Load data from JSON file asynchronously"""
        
        try:
            async with aiofiles.open(file_path, 'r') as f:
                content = await f.read()
                return json.loads(content)
        except Exception as e:
            logger.error(f"❌ Failed to load JSON file {file_path}: {str(e)}")
            return None