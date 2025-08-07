"""
Configuration management for AAI Knowledge Graph System
"""

import os
from typing import Optional, Dict, Any
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables
load_dotenv()

class AAIKnowledgeGraphConfig:
    """Configuration settings for AAI Knowledge Graph system"""
    
    # Neo4j Configuration
    NEO4J_URI: str = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    NEO4J_USERNAME: str = os.getenv("NEO4J_USERNAME", "neo4j")  
    NEO4J_PASSWORD: str = os.getenv("NEO4J_PASSWORD", "")
    
    # AAI System Paths
    AAI_ROOT_PATH: str = os.getenv("AAI_ROOT_PATH", "/mnt/c/Users/Brandon/AAI")
    
    # API Keys
    OPENROUTER_API_KEY: str = os.getenv("OPENROUTER_API_KEY", "")
    SUPABASE_KEY: str = os.getenv("SUPABASE_KEY", "")
    JINA_API_KEY: str = os.getenv("JINA_API_KEY", "")
    
    # Knowledge Graph Settings
    MAX_INGESTION_WORKERS: int = int(os.getenv("KG_MAX_WORKERS", "4"))
    UPDATE_BATCH_SIZE: int = int(os.getenv("KG_BATCH_SIZE", "100"))
    CONFIDENCE_THRESHOLD: float = float(os.getenv("KG_CONFIDENCE_THRESHOLD", "0.70"))
    
    # Visualization Settings
    DASHBOARD_PORT: int = int(os.getenv("DASHBOARD_PORT", "8501"))
    ENABLE_3D_VISUALIZATION: bool = os.getenv("ENABLE_3D_VIZ", "true").lower() == "true"
    
    # File System Monitoring
    WATCH_DIRECTORIES: list = [
        "AI-Intelligence/",
        "Tasks/", 
        ".claude/agents/",
        "Projects/",
        "Documentation/"
    ]
    
    IGNORE_PATTERNS: list = [
        "*.pyc",
        "__pycache__",
        ".git",
        "node_modules",
        ".env",
        "*.log"
    ]
    
    # MCP Server Settings
    MCP_SERVER_PORT: int = int(os.getenv("MCP_SERVER_PORT", "8052"))
    MCP_SERVER_NAME: str = "aai-knowledge-graph"
    
    # Gap Analysis Configuration  
    APOLLO_ANALYSIS_DEPTH: int = int(os.getenv("APOLLO_DEPTH", "5"))
    DIONYSUS_CREATIVITY_FACTOR: float = float(os.getenv("DIONYSUS_CREATIVITY", "0.8"))
    
    @classmethod
    def validate_config(cls) -> Dict[str, Any]:
        """Validate configuration and return status"""
        issues = []
        
        # Check required environment variables
        if not cls.NEO4J_PASSWORD:
            issues.append("NEO4J_PASSWORD not set in environment")
            
        if not cls.OPENROUTER_API_KEY:
            issues.append("OPENROUTER_API_KEY not set in environment")
            
        # Check paths
        aai_path = Path(cls.AAI_ROOT_PATH)
        if not aai_path.exists():
            issues.append(f"AAI_ROOT_PATH does not exist: {cls.AAI_ROOT_PATH}")
            
        return {
            "valid": len(issues) == 0,
            "issues": issues,
            "config": {
                "neo4j_uri": cls.NEO4J_URI,
                "aai_root": cls.AAI_ROOT_PATH,
                "has_openrouter_key": bool(cls.OPENROUTER_API_KEY),
                "has_neo4j_password": bool(cls.NEO4J_PASSWORD),
                "dashboard_port": cls.DASHBOARD_PORT,
                "mcp_server_port": cls.MCP_SERVER_PORT
            }
        }
    
    @classmethod
    def get_neo4j_config(cls) -> Dict[str, str]:
        """Get Neo4j connection configuration"""
        return {
            "uri": cls.NEO4J_URI,
            "username": cls.NEO4J_USERNAME,
            "password": cls.NEO4J_PASSWORD
        }
    
    @classmethod
    def get_aai_paths(cls) -> Dict[str, str]:
        """Get all AAI system paths for ingestion"""
        base_path = Path(cls.AAI_ROOT_PATH)
        
        return {
            "root": str(base_path),
            "brain_modules": str(base_path / "AI-Intelligence/brain/modules"),
            "agents": str(base_path / ".claude/agents"),
            "tasks": str(base_path / "Tasks"),
            "projects": str(base_path / "Projects"),
            "documentation": str(base_path / "Documentation"),
            "prps": str(base_path / "Projects/PRPs"),
            "ideas": str(base_path / "Projects/ideas")
        }

# Global configuration instance
config = AAIKnowledgeGraphConfig()