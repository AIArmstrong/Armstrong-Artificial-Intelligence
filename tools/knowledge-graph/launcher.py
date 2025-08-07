#!/usr/bin/env python3
"""
AAI Knowledge Graph System Launcher

Comprehensive launcher for the AAI ecosystem knowledge graph system:
- Initialize Neo4j connection and schema
- Ingest complete AAI ecosystem data
- Start 3D visualization dashboard
- Launch MCP server for Claude integration
- Begin real-time file system monitoring
"""

import asyncio
import argparse
import logging
import os
import sys
from pathlib import Path
from typing import Optional, Dict, Any
import signal

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Import AAI Knowledge Graph components with fallback imports
try:
    # Try relative imports first
    try:
        from .neo4j_connector import AAIKnowledgeGraph
        from .aai_ingestion import AAIEcosystemIngester
        from .aai_visualizer import run_dashboard
        from .config.settings import config
    except ImportError:
        # Fall back to absolute imports for direct execution
        from neo4j_connector import AAIKnowledgeGraph
        from aai_ingestion import AAIEcosystemIngester
        from aai_visualizer import run_dashboard
        from config.settings import config
    
    # These modules may not exist yet, so make them optional
    try:
        from real_time_updater import start_monitoring
    except ImportError:
        start_monitoring = None
        logger.warning("Real-time monitoring not available")
    
    try:
        from mcp_server import start_mcp_server
    except ImportError:
        start_mcp_server = None
        logger.warning("MCP server not available")
    
    try:
        from gap_analyzer import ApolloGapAnalyzer, DionysusGapAnalyzer, CollaborativeGapSynthesizer
    except ImportError:
        ApolloGapAnalyzer = DionysusGapAnalyzer = CollaborativeGapSynthesizer = None
        logger.warning("Gap analyzer not available")
        
except ImportError as e:
    logger.error(f"Failed to import core knowledge graph components: {e}")
    logger.error("Please ensure you're in the knowledge-graph directory and dependencies are installed")
    sys.exit(1)

class AAIKnowledgeGraphLauncher:
    """
    Main launcher for AAI Knowledge Graph system.
    
    Coordinates initialization and startup of all system components:
    - Knowledge graph database connection
    - AAI ecosystem data ingestion  
    - Real-time monitoring and updates
    - 3D visualization dashboard
    - MCP server for Claude integration
    """
    
    def __init__(self):
        self.kg: Optional[AAIKnowledgeGraph] = None
        self.ingester: Optional[AAIEcosystemIngester] = None
        self.monitor: Optional[Any] = None
        self.mcp_server: Optional[Any] = None
        self.running = False
        
        # Setup signal handlers
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
    
    def _signal_handler(self, signum, frame):
        """Handle shutdown signals gracefully"""
        logger.info(f"Received signal {signum}, shutting down...")
        self.running = False
        asyncio.create_task(self.shutdown())
    
    async def initialize(self, skip_ingestion: bool = False) -> bool:
        """Initialize all system components"""
        logger.info("🚀 Initializing AAI Knowledge Graph System...")
        
        try:
            # 1. Validate configuration
            config_status = config.validate_config()
            if not config_status["valid"]:
                logger.error("❌ Configuration validation failed:")
                for issue in config_status["issues"]:
                    logger.error(f"  - {issue}")
                return False
            
            logger.info("✅ Configuration validated")
            logger.info(f"Neo4j URI: {config.NEO4J_URI}")
            logger.info(f"AAI Root: {config.AAI_ROOT_PATH}")
            
            # 2. Initialize knowledge graph connection
            logger.info("🔌 Connecting to Neo4j...")
            self.kg = AAIKnowledgeGraph()
            
            connected = await self.kg.initialize()
            if not connected:
                logger.error("❌ Failed to connect to Neo4j")
                return False
            
            logger.info("✅ Neo4j connection established")
            
            # 3. Initialize ecosystem ingester
            logger.info("📊 Initializing ecosystem ingester...")
            self.ingester = AAIEcosystemIngester(self.kg)
            
            # 4. Ingest AAI ecosystem data (unless skipped)
            if not skip_ingestion:
                logger.info("🔄 Ingesting AAI ecosystem data...")
                ingestion_stats = await self.ingester.ingest_complete_ecosystem()
                
                logger.info("✅ Ecosystem ingestion complete:")
                logger.info(f"  - Modules: {ingestion_stats['modules_processed']}")
                logger.info(f"  - Agents: {ingestion_stats['agents_processed']}")
                logger.info(f"  - Tasks: {ingestion_stats['tasks_processed']}")
                logger.info(f"  - Files: {ingestion_stats['files_processed']}")
                logger.info(f"  - Relationships: {ingestion_stats['relationships_created']}")
                
                if ingestion_stats['errors']:
                    logger.warning(f"  - Errors: {len(ingestion_stats['errors'])}")
                    for error in ingestion_stats['errors'][:3]:  # Show first 3 errors
                        logger.warning(f"    {error}")
            else:
                logger.info("⏭️ Skipping ecosystem ingestion")
            
            logger.info("🎉 AAI Knowledge Graph System initialized successfully!")
            return True
            
        except Exception as e:
            logger.error(f"❌ Initialization failed: {e}")
            return False
    
    async def start_monitoring(self) -> bool:
        """Start real-time file system monitoring"""
        if start_monitoring is None:
            logger.warning("⚠️ Real-time monitoring not available")
            return True
        try:
            logger.info("👀 Starting real-time file system monitoring...")
            self.monitor = await start_monitoring(self.kg)
            logger.info("✅ File system monitoring started")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to start monitoring: {e}")
            return False
    
    async def start_mcp_server(self) -> bool:
        """Start MCP server for Claude integration"""
        if start_mcp_server is None:
            logger.warning("⚠️ MCP server not available")
            return True
        try:
            logger.info("🤖 Starting MCP server for Claude integration...")
            self.mcp_server = await start_mcp_server(self.kg)
            logger.info(f"✅ MCP server started on port {config.MCP_SERVER_PORT}")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to start MCP server: {e}")
            return False
    
    def start_dashboard(self):
        """Start 3D visualization dashboard"""
        try:
            logger.info("🌐 Starting 3D visualization dashboard...")
            logger.info(f"Dashboard will be available at: http://localhost:{config.DASHBOARD_PORT}")
            
            # Use subprocess to run streamlit properly
            import subprocess
            import sys
            
            # Set environment variables for the subprocess
            env = os.environ.copy()
            env.update({
                'NEO4J_URI': config.NEO4J_URI,
                'NEO4J_USERNAME': config.NEO4J_USERNAME, 
                'NEO4J_PASSWORD': config.NEO4J_PASSWORD,
                'AAI_ROOT_PATH': config.AAI_ROOT_PATH
            })
            
            # Run streamlit
            cmd = [
                sys.executable, '-m', 'streamlit', 'run', 
                'streamlit_app.py',
                '--server.port', str(config.DASHBOARD_PORT),
                '--server.headless', 'true'
            ]
            
            logger.info(f"Running: {' '.join(cmd)}")
            subprocess.run(cmd, env=env, cwd=Path(__file__).parent)
            
        except Exception as e:
            logger.error(f"❌ Failed to start dashboard: {e}")
    
    async def run_gap_analysis_demo(self):
        """Run a demonstration of Apollo-Dionysus gap analysis"""
        logger.info("🎭 Running Apollo-Dionysus Gap Analysis Demo...")
        
        if not all([ApolloGapAnalyzer, DionysusGapAnalyzer, CollaborativeGapSynthesizer]):
            logger.warning("⚠️ Gap analysis components not available")
            return
        
        try:
            # Initialize analyzers
            apollo = ApolloGapAnalyzer(self.kg)
            dionysus = DionysusGapAnalyzer(self.kg)
            synthesizer = CollaborativeGapSynthesizer(apollo, dionysus)
            
            # Run collaborative analysis
            synthesis = await synthesizer.synthesize_gap_analysis()
            
            # Display results
            logger.info("🏛️ Apollo Strategic Analysis:")
            apollo_conf = synthesis["apollo_gaps"].get("confidence_score", 0.0)
            logger.info(f"  - Confidence: {apollo_conf:.1%}")
            
            capability_gaps = synthesis["apollo_gaps"].get("capability_gaps", [])
            logger.info(f"  - Capability gaps found: {len(capability_gaps)}")
            
            logger.info("🍷 Dionysus Creative Analysis:")
            dionysus_score = synthesis["dionysus_innovations"].get("creativity_score", 0.0)
            logger.info(f"  - Creativity score: {dionysus_score:.1%}")
            
            creative_combos = synthesis["dionysus_innovations"].get("creative_combinations", [])
            logger.info(f"  - Innovation opportunities: {len(creative_combos)}")
            
            logger.info("🎯 Collaborative Synthesis:")
            synthesis_conf = synthesis.get("synthesis_confidence", 0.0)
            logger.info(f"  - Synthesis confidence: {synthesis_conf:.1%}")
            
            recommendations = synthesis.get("collaborative_recommendations", [])
            logger.info(f"  - Collaborative recommendations: {len(recommendations)}")
            
            logger.info("✅ Gap analysis demo complete!")
            
        except Exception as e:
            logger.error(f"❌ Gap analysis demo failed: {e}")
    
    async def run_system_status(self):
        """Display system status and health metrics"""
        logger.info("📊 AAI Ecosystem Status Report")
        logger.info("=" * 50)
        
        try:
            # Get ecosystem overview
            overview = await self.kg.get_ecosystem_overview()
            
            logger.info("🌐 Ecosystem Components:")
            logger.info(f"  - Modules: {overview.get('modules', 0)}")
            logger.info(f"  - Agents: {overview.get('agents', 0)}")
            logger.info(f"  - Tasks: {overview.get('tasks', 0)}")
            logger.info(f"  - Relationships: {overview.get('relationships', 0)}")
            logger.info(f"  - Active Tasks: {overview.get('active_tasks', 0)}")
            
            # Calculate health metrics
            total_components = overview.get('modules', 0) + overview.get('agents', 0)
            relationships = overview.get('relationships', 0)
            
            if total_components > 0:
                connectivity = relationships / total_components
                health_score = min(connectivity / 3.0, 1.0)
                
                logger.info("💚 Health Metrics:")
                logger.info(f"  - Connectivity Ratio: {connectivity:.2f}")
                logger.info(f"  - Health Score: {health_score:.1%}")
                
                if health_score >= 0.8:
                    logger.info("  - Status: ✅ Excellent")
                elif health_score >= 0.6:
                    logger.info("  - Status: ⚠️ Good")
                else:
                    logger.info("  - Status: 🔴 Needs Attention")
            
            # Agent specializations
            specializations = overview.get('agent_specializations', [])
            if specializations:
                logger.info("🤖 Agent Specializations:")
                for spec in specializations[:5]:
                    name = spec.get('specialization', 'Unknown')
                    count = spec.get('count', 0)
                    logger.info(f"  - {name}: {count} agents")
            
            # Monitoring status
            if self.monitor:
                monitor_status = await self.monitor.get_monitoring_status()
                logger.info("👀 Monitoring Status:")
                logger.info(f"  - Active: {'✅' if monitor_status['monitoring'] else '❌'}")
                logger.info(f"  - Watched Directories: {monitor_status['watched_directories']}")
                logger.info(f"  - Pending Updates: {monitor_status['pending_updates']}")
            
            logger.info("=" * 50)
            
        except Exception as e:
            logger.error(f"❌ Failed to get system status: {e}")
    
    async def shutdown(self):
        """Gracefully shutdown all components"""
        logger.info("🛑 Shutting down AAI Knowledge Graph System...")
        
        try:
            # Stop monitoring
            if self.monitor:
                await self.monitor.stop_monitoring()
                logger.info("✅ File system monitoring stopped")
            
            # Close knowledge graph connection
            if self.kg:
                await self.kg.close()
                logger.info("✅ Knowledge graph connection closed")
            
            logger.info("🎉 Shutdown complete!")
            
        except Exception as e:
            logger.error(f"❌ Error during shutdown: {e}")
    
    async def run_full_system(self, skip_ingestion: bool = False):
        """Run the complete knowledge graph system"""
        self.running = True
        
        try:
            # Initialize system
            if not await self.initialize(skip_ingestion):
                return False
            
            # Start monitoring
            await self.start_monitoring()
            
            # Start MCP server
            await self.start_mcp_server()
            
            # Show system status
            await self.run_system_status()
            
            logger.info("🎯 All systems operational!")
            logger.info("Starting dashboard... (Press Ctrl+C to stop)")
            
            # Start dashboard (blocking)
            self.start_dashboard()
            
        except KeyboardInterrupt:
            logger.info("Received interrupt signal")
        except Exception as e:
            logger.error(f"System error: {e}")
        finally:
            await self.shutdown()


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="AAI Knowledge Graph System Launcher")
    
    parser.add_argument(
        "command",
        choices=["run", "dashboard", "ingest", "gap-analysis", "status", "test"],
        help="Command to execute"
    )
    
    parser.add_argument(
        "--skip-ingestion",
        action="store_true",
        help="Skip initial ecosystem data ingestion"
    )
    
    parser.add_argument(
        "--debug",
        action="store_true",
        help="Enable debug logging"
    )
    
    args = parser.parse_args()
    
    # Configure logging level
    if args.debug:
        logging.getLogger().setLevel(logging.DEBUG)
    
    # Create launcher instance
    launcher = AAIKnowledgeGraphLauncher()
    
    try:
        if args.command == "run":
            # Run complete system
            asyncio.run(launcher.run_full_system(args.skip_ingestion))
            
        elif args.command == "dashboard":
            # Initialize and run dashboard only
            async def run_dashboard_only():
                if await launcher.initialize(skip_ingestion=True):
                    launcher.start_dashboard()
            
            asyncio.run(run_dashboard_only())
            
        elif args.command == "ingest":
            # Run ingestion only
            async def run_ingestion_only():
                if await launcher.initialize(skip_ingestion=True):
                    stats = await launcher.ingester.ingest_complete_ecosystem()
                    logger.info(f"Ingestion complete: {stats}")
                    await launcher.shutdown()
            
            asyncio.run(run_ingestion_only())
            
        elif args.command == "gap-analysis":
            # Run gap analysis demo
            async def run_gap_demo():
                if await launcher.initialize(skip_ingestion=True):
                    await launcher.run_gap_analysis_demo()
                    await launcher.shutdown()
            
            asyncio.run(run_gap_demo())
            
        elif args.command == "status":
            # Show system status
            async def show_status():
                if await launcher.initialize(skip_ingestion=True):
                    await launcher.run_system_status()
                    await launcher.shutdown()
            
            asyncio.run(show_status())
            
        elif args.command == "test":
            # Run basic connection test
            async def test_connection():
                kg = AAIKnowledgeGraph()
                connected = await kg.initialize()
                
                if connected:
                    logger.info("✅ Connection test successful!")
                    overview = await kg.get_ecosystem_overview()
                    logger.info(f"📊 Found {overview.get('modules', 0)} modules, {overview.get('agents', 0)} agents")
                else:
                    logger.error("❌ Connection test failed!")
                
                await kg.close()
            
            asyncio.run(test_connection())
    
    except KeyboardInterrupt:
        logger.info("Operation cancelled by user")
    except Exception as e:
        logger.error(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()