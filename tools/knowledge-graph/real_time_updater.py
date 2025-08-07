"""
Real-time AAI Ecosystem Monitoring and Updates

File system monitoring with automatic knowledge graph updates:
- Watchdog-based monitoring of AAI directory structure
- Intelligent change detection and filtering
- Automatic graph updates when files are modified
- Real-time dashboard notifications
"""

import asyncio
import os
from pathlib import Path
from typing import Dict, List, Any, Optional, Set
import logging
from datetime import datetime
import hashlib

try:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler, FileSystemEvent
except ImportError:
    logging.error("Watchdog not installed. Please install: pip install watchdog")
    raise

from .neo4j_connector import AAIKnowledgeGraph
from .aai_ingestion import AAIEcosystemIngester
from .config.settings import config

logger = logging.getLogger(__name__)

class AAIFileSystemMonitor:
    """
    Real-time file system monitoring for AAI ecosystem updates.
    
    Features:
    - Intelligent file change detection with filtering
    - Automatic knowledge graph updates for relevant changes
    - Batch processing for multiple rapid changes
    - Real-time dashboard notifications
    """
    
    def __init__(self, knowledge_graph: AAIKnowledgeGraph):
        self.kg = knowledge_graph
        self.ingester = AAIEcosystemIngester(knowledge_graph)
        self.observer = Observer()
        self.event_handler = AAIFileEventHandler(self)
        self.monitoring = False
        
        # Configuration
        self.watch_directories = config.WATCH_DIRECTORIES
        self.ignore_patterns = config.IGNORE_PATTERNS
        self.batch_delay = 2.0  # seconds to wait before processing batched events
        
        # State management
        self.pending_updates: Dict[str, FileSystemEvent] = {}
        self.last_update_hash: Dict[str, str] = {}
        self.update_queue = asyncio.Queue()
        
    async def start_monitoring(self) -> bool:
        """Start real-time file system monitoring"""
        try:
            logger.info("Starting AAI file system monitoring...")
            
            # Setup directory watchers
            aai_root = Path(config.AAI_ROOT_PATH)
            
            for watch_dir in self.watch_directories:
                watch_path = aai_root / watch_dir
                if watch_path.exists():
                    self.observer.schedule(
                        self.event_handler,
                        str(watch_path),
                        recursive=True
                    )
                    logger.info(f"Monitoring: {watch_path}")
                else:
                    logger.warning(f"Watch directory not found: {watch_path}")
            
            # Start observer
            self.observer.start()
            self.monitoring = True
            
            # Start update processor
            asyncio.create_task(self._process_update_queue())
            
            logger.info("AAI file system monitoring started successfully")
            return True
            
        except Exception as e:
            logger.error(f"Failed to start file system monitoring: {e}")
            return False
    
    async def stop_monitoring(self):
        """Stop file system monitoring"""
        if self.monitoring:
            self.observer.stop()
            self.observer.join()
            self.monitoring = False
            logger.info("AAI file system monitoring stopped")
    
    async def handle_file_event(self, event: FileSystemEvent):
        """Handle file system event with intelligent filtering"""
        try:
            # Filter out ignored files/directories
            if self._should_ignore_event(event):
                return
            
            # Determine if this is a relevant change
            if not self._is_relevant_change(event):
                return
            
            # Check for duplicate events (common with editors)
            event_hash = self._calculate_event_hash(event)
            file_path = event.src_path
            
            if file_path in self.last_update_hash:
                if self.last_update_hash[file_path] == event_hash:
                    logger.debug(f"Ignoring duplicate event for {file_path}")
                    return
            
            self.last_update_hash[file_path] = event_hash
            
            # Add to pending updates (batching)
            self.pending_updates[file_path] = event
            
            # Queue for processing after batch delay
            await self._queue_batch_update()
            
            logger.debug(f"Queued file event: {event.event_type} - {file_path}")
            
        except Exception as e:
            logger.error(f"Error handling file event: {e}")
    
    def _should_ignore_event(self, event: FileSystemEvent) -> bool:
        """Check if event should be ignored based on patterns"""
        file_path = Path(event.src_path)
        
        # Check ignore patterns
        for pattern in self.ignore_patterns:
            if file_path.match(pattern) or pattern in str(file_path):
                return True
        
        # Ignore temporary files
        if file_path.name.startswith('.') and file_path.suffix in ['.tmp', '.swp', '.bak']:
            return True
        
        # Ignore very large files (> 10MB)
        try:
            if file_path.exists() and file_path.stat().st_size > 10 * 1024 * 1024:
                return True
        except:
            pass
        
        return False
    
    def _is_relevant_change(self, event: FileSystemEvent) -> bool:
        """Determine if file change is relevant to AAI ecosystem"""
        file_path = Path(event.src_path)
        
        # Relevant file extensions
        relevant_extensions = {'.py', '.yaml', '.yml', '.md', '.json', '.toml'}
        
        if file_path.suffix.lower() in relevant_extensions:
            return True
        
        # Relevant filenames
        relevant_filenames = {'CLAUDE.md', 'Task_Repository.md', '__init__.py'}
        
        if file_path.name in relevant_filenames:
            return True
        
        # Relevant directories
        relevant_dirs = {'agents', 'brain', 'modules', 'PRPs', 'ideas', 'tasks'}
        
        for part in file_path.parts:
            if part.lower() in relevant_dirs:
                return True
        
        return False
    
    def _calculate_event_hash(self, event: FileSystemEvent) -> str:
        """Calculate hash for event deduplication"""
        try:
            file_path = Path(event.src_path)
            if file_path.exists() and file_path.is_file():
                # Use file modification time and size for hash
                stat = file_path.stat()
                hash_input = f"{event.src_path}:{stat.st_mtime}:{stat.st_size}"
            else:
                # For deleted files or directories
                hash_input = f"{event.src_path}:{event.event_type}:{datetime.now().timestamp()}"
            
            return hashlib.md5(hash_input.encode()).hexdigest()[:12]
            
        except Exception as e:
            logger.error(f"Error calculating event hash: {e}")
            return f"error_{datetime.now().timestamp()}"
    
    async def _queue_batch_update(self):
        """Queue batch update after delay"""
        await asyncio.sleep(self.batch_delay)
        
        if self.pending_updates:
            # Create batch update task
            batch_events = dict(self.pending_updates)
            self.pending_updates.clear()
            
            await self.update_queue.put(batch_events)
    
    async def _process_update_queue(self):
        """Process queued updates in batches"""
        while self.monitoring:
            try:
                # Wait for batch updates
                batch_events = await self.update_queue.get()
                
                if batch_events:
                    await self._process_batch_updates(batch_events)
                
            except Exception as e:
                logger.error(f"Error processing update queue: {e}")
                await asyncio.sleep(1)  # Prevent rapid error loops
    
    async def _process_batch_updates(self, batch_events: Dict[str, FileSystemEvent]):
        """Process a batch of file system events"""
        logger.info(f"Processing batch of {len(batch_events)} file updates...")
        
        update_stats = {
            "modules_updated": 0,
            "agents_updated": 0,
            "tasks_updated": 0,
            "files_processed": 0,
            "errors": []
        }
        
        for file_path, event in batch_events.items():
            try:
                await self._process_single_update(file_path, event, update_stats)
            except Exception as e:
                error_msg = f"Failed to process {file_path}: {e}"
                logger.error(error_msg)
                update_stats["errors"].append(error_msg)
        
        logger.info(f"Batch update complete: {update_stats}")
        
        # Notify dashboard of updates (if connected)
        await self._notify_dashboard_update(update_stats)
    
    async def _process_single_update(self, file_path: str, event: FileSystemEvent, stats: Dict):
        """Process a single file update"""
        path = Path(file_path)
        
        try:
            if event.event_type in ['created', 'modified']:
                # File was created or modified
                if path.suffix == '.py':
                    # Python module update
                    module_data = await self.ingester._analyze_python_module(path)
                    if module_data:
                        await self.kg.create_aai_module_node(module_data)
                        stats["modules_updated"] += 1
                
                elif path.suffix in ['.yaml', '.yml'] and 'agent' in str(path):
                    # Agent configuration update
                    agent_data = await self.ingester._analyze_agent_config(path)
                    if agent_data:
                        await self.kg.create_agent_node(agent_data)
                        stats["agents_updated"] += 1
                
                elif path.name == 'Task_Repository.md':
                    # Task repository update
                    await self.ingester._ingest_tasks(stats)
                
                elif path.suffix == '.md' and ('PRP' in str(path) or 'idea' in str(path)):
                    # PRP or idea update
                    if 'PRP' in str(path):
                        prp_data = await self.ingester._analyze_prp_file(path)
                        if prp_data:
                            await self.kg.create_aai_module_node(prp_data)
                    else:
                        idea_data = await self.ingester._analyze_idea_file(path)
                        if idea_data:
                            await self.kg.create_aai_module_node(idea_data)
                
                stats["files_processed"] += 1
                
            elif event.event_type == 'deleted':
                # File was deleted - would need to remove from graph
                # This is more complex and would require node identification
                logger.info(f"File deleted: {file_path} (graph cleanup not implemented)")
                
        except Exception as e:
            raise Exception(f"Error processing {file_path}: {e}")
    
    async def _notify_dashboard_update(self, update_stats: Dict):
        """Notify dashboard of updates (if connected)"""
        try:
            # This would send real-time updates to the Streamlit dashboard
            # Implementation depends on dashboard communication method
            logger.debug(f"Dashboard notification: {update_stats}")
        except Exception as e:
            logger.error(f"Failed to notify dashboard: {e}")
    
    async def get_monitoring_status(self) -> Dict[str, Any]:
        """Get current monitoring status"""
        return {
            "monitoring": self.monitoring,
            "watched_directories": len(self.watch_directories),
            "pending_updates": len(self.pending_updates),
            "queue_size": self.update_queue.qsize(),
            "last_activity": datetime.now().isoformat()
        }


class AAIFileEventHandler(FileSystemEventHandler):
    """File system event handler for AAI monitoring"""
    
    def __init__(self, monitor: AAIFileSystemMonitor):
        self.monitor = monitor
        super().__init__()
    
    def on_any_event(self, event: FileSystemEvent):
        """Handle any file system event"""
        if not event.is_directory:
            # Run async handler in event loop
            asyncio.run_coroutine_threadsafe(
                self.monitor.handle_file_event(event),
                asyncio.get_event_loop()
            )


async def start_monitoring(knowledge_graph: AAIKnowledgeGraph) -> AAIFileSystemMonitor:
    """Start file system monitoring for AAI ecosystem"""
    monitor = AAIFileSystemMonitor(knowledge_graph)
    
    success = await monitor.start_monitoring()
    if success:
        return monitor
    else:
        raise Exception("Failed to start AAI file system monitoring")