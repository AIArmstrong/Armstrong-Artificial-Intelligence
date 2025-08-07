"""
AAI Knowledge Graph System - Real-time Ecosystem Visualization & Intelligence

This module provides comprehensive AAI ecosystem visualization and intelligence capabilities:
- Real-time Neo4j + Graphiti knowledge graph of all AAI components  
- Apollo-Dionysus collaborative gap analysis with visual presentation
- 3D interactive Streamlit dashboard for ecosystem exploration
- MCP server integration for direct Claude access to knowledge graph
- File system monitoring for automatic updates as AAI evolves
- Strategic decision support for development prioritization

Core Components:
- neo4j_connector: Neo4j + Graphiti integration and schema management
- aai_ingestion: Complete AAI directory scanning and knowledge graph population
- aai_visualizer: 3D Streamlit dashboard with interactive ecosystem visualization  
- gap_analyzer: Apollo-Dionysus gap analysis with heatmaps and network analysis
- real_time_updater: File system monitoring for automatic graph updates
- mcp_server: Model Context Protocol server for Claude integration
- dependency_analyzer: Module dependency mapping and visualization
- decision_support: Strategic recommendations based on ecosystem analysis

Usage:
    from tools.knowledge_graph import AAIKnowledgeGraph
    
    kg = AAIKnowledgeGraph()
    await kg.initialize()
    await kg.ingest_aai_ecosystem()
    kg.start_dashboard()
"""

__version__ = "1.0.0"
__author__ = "AAI System"

from .neo4j_connector import AAIKnowledgeGraph
from .aai_visualizer import AAIDashboard
from .gap_analyzer import ApolloGapAnalyzer, DionysusGapAnalyzer
from .real_time_updater import AAIFileSystemMonitor
from .mcp_server import AAIKnowledgeGraphMCP

__all__ = [
    "AAIKnowledgeGraph",
    "AAIDashboard", 
    "ApolloGapAnalyzer",
    "DionysusGapAnalyzer",
    "AAIFileSystemMonitor",
    "AAIKnowledgeGraphMCP"
]