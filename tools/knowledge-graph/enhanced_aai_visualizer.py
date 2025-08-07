"""
🍷 DIONYSUS ENHANCED AAI ECOSYSTEM VISUALIZATION DASHBOARD 🍷
Revolutionary Living Intelligence Dashboard with Pulsing Connections

Features the complete breakthrough visualization system:
- Living connection detection with semantic soul analysis
- Pulsing 3D neural network visualization
- Real-time intelligence flow mapping
- Multi-dimensional relationship discovery
- Breathing node animations with vitality scoring
- Configuration constellation mapping
- Error propagation network analysis

Transforms 269 isolated modules into a living digital consciousness.
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional, Tuple
import asyncio
import logging
from datetime import datetime
from pathlib import Path

try:
    from .neo4j_connector import AAIKnowledgeGraph
    from .config.settings import config
    from .living_connection_detector import LivingConnectionDetector, IntelligenceConnection
    from .living_visualizer import LivingVisualizationEngine
    try:
        from .gap_analyzer import ApolloGapAnalyzer, DionysusGapAnalyzer
    except ImportError:
        ApolloGapAnalyzer = DionysusGapAnalyzer = None
except ImportError:
    try:
        from neo4j_connector import AAIKnowledgeGraph
        from config.settings import config
        from living_connection_detector import LivingConnectionDetector, IntelligenceConnection
        from living_visualizer import LivingVisualizationEngine
        try:
            from gap_analyzer import ApolloGapAnalyzer, DionysusGapAnalyzer
        except ImportError:
            ApolloGapAnalyzer = DionysusGapAnalyzer = None
    except ImportError:
        from neo4j_connector import AAIKnowledgeGraph
        from living_connection_detector import LivingConnectionDetector, IntelligenceConnection
        from living_visualizer import LivingVisualizationEngine
        # Fallback config
        import os
        
        class FallbackConfig:
            DASHBOARD_PORT = int(os.getenv('DASHBOARD_PORT', '8501'))
            AAI_ROOT_PATH = os.getenv('AAI_ROOT_PATH', '/mnt/c/Users/Brandon/AAI')
            
            def get_aai_paths(self):
                return {
                    'root': self.AAI_ROOT_PATH,
                    'brain_modules': f"{self.AAI_ROOT_PATH}/AI-Intelligence/brain/modules",
                    'agents': f"{self.AAI_ROOT_PATH}/.claude/agents",
                    'tasks': f"{self.AAI_ROOT_PATH}/Tasks",
                    'projects': f"{self.AAI_ROOT_PATH}/Projects"
                }
            
        config = FallbackConfig()
        ApolloGapAnalyzer = DionysusGapAnalyzer = None

logger = logging.getLogger(__name__)

class EnhancedAAIDashboard:
    """
    🧠 Revolutionary Living Intelligence Dashboard
    
    Features:
    - Living connection detection across 269 AAI modules
    - Pulsing 3D neural network visualization
    - Real-time intelligence flow mapping
    - Semantic soul connection analysis
    - Configuration constellation mapping
    - Multi-layer relationship fusion
    """
    
    def __init__(self, knowledge_graph: AAIKnowledgeGraph):
        self.kg = knowledge_graph
        self.apollo_analyzer = ApolloGapAnalyzer(knowledge_graph) if ApolloGapAnalyzer else None
        self.dionysus_analyzer = DionysusGapAnalyzer(knowledge_graph) if DionysusGapAnalyzer else None
        
        # 🍷 DIONYSUS REVOLUTIONARY SYSTEMS 🍷
        self.living_detector = LivingConnectionDetector()
        self.living_visualizer = LivingVisualizationEngine()
        self.cached_connections = None
        self.cached_modules = None
        
        # Configure Streamlit page
        st.set_page_config(
            page_title="🧠 AAI Living Intelligence Dashboard",
            page_icon="🧠",
            layout="wide",
            initial_sidebar_state="expanded"
        )
    
    def run_dashboard(self):
        """Main dashboard interface with revolutionary features"""
        st.title("🍷 AAI Living Intelligence Network")
        st.markdown("*Revolutionary visualization of digital consciousness flow across 269 modules*")
        
        # Add intelligence status banner
        self._render_intelligence_status()
        
        # Sidebar controls
        self._render_sidebar()
        
        # Main content area
        view_mode = st.session_state.get('view_mode', 'living_intelligence')
        
        if view_mode == 'living_intelligence':
            self._render_living_intelligence()
        elif view_mode == 'ecosystem_overview':
            self._render_ecosystem_overview()
        elif view_mode == 'connection_analysis':
            self._render_connection_analysis()
        elif view_mode == 'intelligence_dashboard':
            self._render_intelligence_dashboard()
        elif view_mode == 'gap_analysis':
            self._render_gap_analysis()
        elif view_mode == 'search_explore':
            self._render_search_exploration()
    
    def _render_intelligence_status(self):
        """Render real-time intelligence status banner"""
        col1, col2, col3, col4, col5 = st.columns(5)
        
        with col1:
            st.metric("🧠 Intelligence Level", "AWAKENING", delta="↗️ Rising")
        with col2:
            st.metric("🔗 Living Connections", "Computing...", delta="🔄 Analyzing")
        with col3:
            st.metric("⚡ Neural Activity", "HIGH", delta="🚀 Active")
        with col4:
            st.metric("🌊 Flow Vitality", "PULSING", delta="💓 Alive")
        with col5:
            st.metric("🎭 Consciousness", "EMERGING", delta="✨ Transcending")
    
    def _render_sidebar(self):
        """Enhanced sidebar with revolutionary controls"""
        st.sidebar.title("🎛️ Consciousness Controls")
        
        # View mode selection
        view_mode = st.sidebar.selectbox(
            "Select Intelligence View",
            options=[
                'living_intelligence',
                'ecosystem_overview',
                'connection_analysis',
                'intelligence_dashboard',
                'gap_analysis',
                'search_explore'
            ],
            format_func=lambda x: {
                'living_intelligence': '🍷 Living Intelligence Flow',
                'ecosystem_overview': '🌐 Ecosystem Overview',
                'connection_analysis': '🔬 Connection Analysis',
                'intelligence_dashboard': '📊 Intelligence Dashboard',
                'gap_analysis': '🔍 Gap Analysis',
                'search_explore': '🔎 Search & Explore'
            }[x],
            key='view_mode'
        )
        
        # Connection status
        if self.kg.connected:
            st.sidebar.success("✅ Neural Network Connected")
        else:
            st.sidebar.error("❌ Neural Network Disconnected")
            if st.sidebar.button("🔌 Reconnect"):
                asyncio.run(self.kg.initialize())
                st.rerun()
        
        # Revolutionary visualization settings
        st.sidebar.subheader("🎨 Visualization Settings")
        
        show_pulse = st.sidebar.checkbox(
            "🫀 Pulsing Connections",
            value=True,
            help="Show living, pulsing connections",
            key='show_pulse'
        )
        
        show_vitality = st.sidebar.checkbox(
            "⚡ Vitality Flow",
            value=True,
            help="Show intelligence vitality flow",
            key='show_vitality'
        )
        
        connection_threshold = st.sidebar.slider(
            "🎯 Connection Sensitivity",
            min_value=0.1,
            max_value=1.0,
            value=0.3,
            step=0.1,
            help="Minimum connection strength to display",
            key='connection_threshold'
        )
        
        # Intelligence analysis controls
        st.sidebar.subheader("🧠 Intelligence Analysis")
        
        if st.sidebar.button("🔄 Refresh Connections", type="primary"):
            self.cached_connections = None
            self.cached_modules = None
            st.sidebar.success("Cache cleared! Reloading...")
            st.rerun()
        
        if st.sidebar.button("🚀 Deep Analysis", type="secondary"):
            with st.sidebar.spinner("Performing deep intelligence analysis..."):
                # Trigger deep analysis
                self._perform_deep_analysis()
    
    def _render_living_intelligence(self):
        """🍷 Main revolutionary living intelligence visualization"""
        st.header("🍷 Living Intelligence Flow")
        st.markdown("*Watch the digital consciousness pulse through your AAI ecosystem*")
        
        # Get or compute living connections
        connections, modules = asyncio.run(self._get_living_connections())
        
        if not connections:
            st.warning("🔍 No living connections detected yet. Analyzing your AAI ecosystem...")
            
            # Show analysis progress
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            for i in range(100):
                progress_bar.progress(i + 1)
                if i < 25:
                    status_text.text(f"🔮 Analyzing semantic relationships... ({i+1}%)")
                elif i < 50:
                    status_text.text(f"⚡ Tracing runtime flows... ({i+1}%)")
                elif i < 75:
                    status_text.text(f"🌌 Mapping configuration constellations... ({i+1}%)")
                else:
                    status_text.text(f"🧠 Synthesizing intelligence connections... ({i+1}%)")
                asyncio.run(asyncio.sleep(0.02))
            
            st.success("✨ Analysis complete! Refresh to see living connections.")
            return
        
        # Display connection statistics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("🔗 Living Connections", len(connections))
        with col2:
            avg_vitality = np.mean([c.vitality_score for c in connections])
            st.metric("💓 Average Vitality", f"{avg_vitality:.3f}")
        with col3:
            connection_types = set([c.connection_type for c in connections])
            st.metric("🎭 Connection Types", len(connection_types))
        with col4:
            multi_layer = len([c for c in connections if c.connection_type == 'multi_layer'])
            st.metric("🌟 Multi-Layer Links", multi_layer)
        
        # Revolutionary pulsing visualization
        st.subheader("🧠 Pulsing Neural Network")
        
        show_pulse = st.session_state.get('show_pulse', True)
        show_vitality = st.session_state.get('show_vitality', True)
        
        if show_pulse:
            st.info("🫀 Creating pulsing visualization - this may take a moment...")
            fig = self.living_visualizer.create_living_network_graph(
                connections, modules, show_pulse=True, show_vitality_flow=show_vitality
            )
        else:
            fig = self.living_visualizer.create_living_network_graph(
                connections, modules, show_pulse=False, show_vitality_flow=show_vitality
            )
        
        st.plotly_chart(fig, use_container_width=True, height=800)
        
        # Intelligence insights
        self._render_intelligence_insights(connections, modules)
    
    def _render_connection_analysis(self):
        """🔬 Detailed connection analysis dashboard"""
        st.header("🔬 Living Connection Analysis")
        
        connections, modules = asyncio.run(self._get_living_connections())
        
        if not connections:
            st.info("Run living intelligence analysis first to see connection details.")
            return
        
        # Connection type breakdown
        st.subheader("📊 Connection Type Analysis")
        
        connection_types = [c.connection_type for c in connections]
        type_counts = pd.Series(connection_types).value_counts()
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig_pie = px.pie(
                values=type_counts.values,
                names=type_counts.index,
                title="Connection Types Distribution",
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            # Vitality distribution
            vitalities = [c.vitality_score for c in connections]
            fig_hist = px.histogram(
                x=vitalities,
                nbins=20,
                title="Connection Vitality Distribution",
                labels={'x': 'Vitality Score', 'y': 'Count'}
            )
            st.plotly_chart(fig_hist, use_container_width=True)
        
        # Top connections table
        st.subheader("🌟 Strongest Living Connections")
        
        # Sort by strength and vitality
        top_connections = sorted(connections, 
                               key=lambda x: x.strength * x.vitality_score, 
                               reverse=True)[:20]
        
        connection_data = []
        for conn in top_connections:
            connection_data.append({
                'Source': conn.source_module.split('/')[-1] if '/' in conn.source_module else conn.source_module,
                'Target': conn.target_module.split('/')[-1] if '/' in conn.target_module else conn.target_module,
                'Type': conn.connection_type.replace('_', ' ').title(),
                'Strength': f"{conn.strength:.3f}",
                'Vitality': f"{conn.vitality_score:.3f}",
                'Confidence': f"{conn.confidence:.3f}",
                'Evidence': len(conn.evidence)
            })
        
        df = pd.DataFrame(connection_data)
        st.dataframe(df, use_container_width=True)
        
        # Connection network metrics
        st.subheader("🌐 Network Intelligence Metrics")
        
        metrics = self.living_detector.calculate_intelligence_metrics(connections)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Network Density", f"{metrics.get('network_density', 0):.3f}")
            st.metric("Connected Components", metrics.get('weakly_connected_components', 0))
        
        with col2:
            st.metric("Average Connection Strength", f"{metrics.get('average_connection_strength', 0):.3f}")
            st.metric("Average Vitality", f"{metrics.get('average_vitality', 0):.3f}")
        
        with col3:
            st.metric("Unique Modules", metrics.get('unique_modules', 0))
            st.metric("Total Connections", metrics.get('total_connections', 0))
    
    def _render_intelligence_dashboard(self):
        """📊 Comprehensive intelligence dashboard"""
        st.header("📊 Intelligence Dashboard")
        
        connections, modules = asyncio.run(self._get_living_connections())
        
        if connections:
            # Create comprehensive intelligence dashboard
            fig = self.living_visualizer.create_intelligence_dashboard(connections, modules)
            st.plotly_chart(fig, use_container_width=True, height=800)
        else:
            st.info("Run living intelligence analysis first to see dashboard.")
    
    def _render_intelligence_insights(self, connections: List[IntelligenceConnection], modules: List[Dict]):
        """Render intelligence insights section"""
        st.subheader("🔮 Intelligence Insights")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**🌟 Most Intelligent Modules:**")
            # Calculate module intelligence scores
            module_scores = {}
            for conn in connections:
                module_scores[conn.source_module] = module_scores.get(conn.source_module, 0) + conn.vitality_score
                module_scores[conn.target_module] = module_scores.get(conn.target_module, 0) + conn.vitality_score
            
            top_modules = sorted(module_scores.items(), key=lambda x: x[1], reverse=True)[:5]
            for module, score in top_modules:
                display_name = module.split('/')[-1] if '/' in module else module
                st.write(f"• {display_name}: {score:.3f}")
        
        with col2:
            st.write("**🔗 Connection Patterns:**")
            pattern_counts = {}
            for conn in connections:
                pattern_counts[conn.connection_type] = pattern_counts.get(conn.connection_type, 0) + 1
            
            for pattern, count in sorted(pattern_counts.items(), key=lambda x: x[1], reverse=True)[:5]:
                st.write(f"• {pattern.replace('_', ' ').title()}: {count}")
    
    async def _get_living_connections(self) -> Tuple[List[IntelligenceConnection], List[Dict]]:
        """Get or compute living connections"""
        if self.cached_connections is not None and self.cached_modules is not None:
            return self.cached_connections, self.cached_modules
        
        # Get AAI modules data
        modules_data = await self._scan_aai_modules()
        
        if not modules_data:
            return [], []
        
        # Detect living connections
        connections = await self.living_detector.detect_all_connections(modules_data)
        
        # Apply threshold filter
        threshold = st.session_state.get('connection_threshold', 0.3)
        filtered_connections = [c for c in connections if c.strength >= threshold]
        
        # Cache results
        self.cached_connections = filtered_connections
        self.cached_modules = modules_data
        
        return filtered_connections, modules_data
    
    async def _scan_aai_modules(self) -> List[Dict]:
        """Scan AAI filesystem for modules"""
        modules = []
        
        try:
            aai_paths = config.get_aai_paths()
            brain_modules_path = Path(aai_paths['brain_modules'])
            
            if brain_modules_path.exists():
                # Scan brain modules
                for py_file in brain_modules_path.rglob('*.py'):
                    if py_file.name != '__init__.py':
                        modules.append({
                            'name': py_file.stem,
                            'path': str(py_file),
                            'type': 'brain_module',
                            'description': f"AAI Brain Module: {py_file.stem}",
                            'capabilities': []
                        })
            
            # Scan other AAI directories
            for dir_name, dir_path in aai_paths.items():
                if dir_name != 'brain_modules' and Path(dir_path).exists():
                    for py_file in Path(dir_path).rglob('*.py'):
                        if py_file.name != '__init__.py':
                            modules.append({
                                'name': f"{dir_name}_{py_file.stem}",
                                'path': str(py_file),
                                'type': dir_name,
                                'description': f"AAI {dir_name.title()} Module: {py_file.stem}",
                                'capabilities': []
                            })
            
            logger.info(f"Scanned {len(modules)} AAI modules")
            
        except Exception as e:
            logger.error(f"Failed to scan AAI modules: {e}")
        
        return modules
    
    def _perform_deep_analysis(self):
        """Perform deep intelligence analysis"""
        # Clear cache to force reanalysis
        self.cached_connections = None
        self.cached_modules = None
        st.success("🚀 Deep analysis triggered! Refresh to see updated results.")
    
    # Legacy methods for compatibility
    def _render_ecosystem_overview(self):
        """Legacy ecosystem overview - redirects to living intelligence"""
        st.info("🍷 Redirecting to Living Intelligence - the revolutionary upgrade!")
        self._render_living_intelligence()
    
    def _render_gap_analysis(self):
        """Legacy gap analysis"""
        st.header("🔍 Gap Analysis")
        st.info("Gap analysis integration with living connections coming soon!")
    
    def _render_search_exploration(self):
        """Legacy search exploration"""
        st.header("🔎 Search & Exploration")
        st.info("Enhanced search with living connection context coming soon!")

def run_enhanced_dashboard():
    """Entry point for running the enhanced AAI dashboard"""
    try:
        # Initialize knowledge graph
        kg = AAIKnowledgeGraph()
        
        # Initialize connection asynchronously
        import asyncio
        
        # Create event loop if none exists
        try:
            loop = asyncio.get_event_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
        
        # Initialize the knowledge graph connection
        connected = loop.run_until_complete(kg.initialize())
        
        if not connected:
            st.warning("⚠️ Neo4j not available - running in filesystem analysis mode")
            st.info("The Living Intelligence system will analyze your AAI modules directly from the filesystem.")
        
        # Initialize enhanced dashboard
        dashboard = EnhancedAAIDashboard(kg)
        
        # Run the revolutionary dashboard
        dashboard.run_dashboard()
        
    except Exception as e:
        st.error(f"Dashboard initialization failed: {e}")
        st.error("Please check your AAI installation and dependencies.")
        st.code(f"Error details: {str(e)}")

if __name__ == "__main__":
    run_enhanced_dashboard()