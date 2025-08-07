"""
Neo4j + Graphiti Integration for AAI Knowledge Graph System

Provides core graph database operations with temporal intelligence using Graphiti.
Handles AAI ecosystem schema creation, data management, and real-time updates.
"""

import asyncio
from typing import Dict, List, Any, Optional, Tuple
from datetime import datetime
import logging
from pathlib import Path

try:
    from neo4j import GraphDatabase, Driver
    HAS_NEO4J = True
except ImportError as e:
    logging.error(f"Neo4j not installed: {e}")
    HAS_NEO4J = False

# Graphiti is optional for now
try:
    from graphiti import Graphiti
    HAS_GRAPHITI = True
except ImportError:
    logging.warning("Graphiti not available - running without temporal features")
    HAS_GRAPHITI = False
    Graphiti = None

try:
    from .config.settings import config
except ImportError:
    try:
        from config.settings import config
    except ImportError:
        # Fallback if config module doesn't exist
        import os
        
        class FallbackConfig:
            NEO4J_URI = os.getenv('NEO4J_URI', 'bolt://localhost:7687')
            NEO4J_USERNAME = os.getenv('NEO4J_USERNAME', 'neo4j')
            NEO4J_PASSWORD = os.getenv('NEO4J_PASSWORD', '')
            AAI_ROOT_PATH = os.getenv('AAI_ROOT_PATH', '/mnt/c/Users/Brandon/AAI')
            DASHBOARD_PORT = int(os.getenv('DASHBOARD_PORT', '8501'))
            MCP_SERVER_PORT = int(os.getenv('MCP_SERVER_PORT', '8502'))
            
            def get_neo4j_config(self):
                return {
                    'uri': self.NEO4J_URI,
                    'username': self.NEO4J_USERNAME,
                    'password': self.NEO4J_PASSWORD
                }
            
            def get_aai_paths(self):
                return {
                    'root': self.AAI_ROOT_PATH,
                    'brain_modules': f"{self.AAI_ROOT_PATH}/AI-Intelligence/brain/modules",
                    'agents': f"{self.AAI_ROOT_PATH}/.claude/agents",
                    'tasks': f"{self.AAI_ROOT_PATH}/Tasks",
                    'projects': f"{self.AAI_ROOT_PATH}/Projects"
                }
        
        config = FallbackConfig()

logger = logging.getLogger(__name__)

class AAIKnowledgeGraph:
    """
    Core knowledge graph management with Neo4j + Graphiti integration.
    
    Manages AAI ecosystem representation with temporal intelligence:
    - Nodes: AAIModule, Agent, Task, Goal, Capability, File
    - Relationships: DEPENDS_ON, IMPLEMENTS, COORDINATES, ENHANCES, CREATES
    - Temporal tracking: Component evolution and relationship changes over time
    """
    
    def __init__(self):
        self.driver: Optional[Driver] = None
        self.graphiti: Optional[Graphiti] = None
        self.connected = False
        
    async def initialize(self) -> bool:
        """Initialize Neo4j connection and Graphiti temporal engine"""
        try:
            # Initialize Neo4j driver
            neo4j_config = config.get_neo4j_config()
            self.driver = GraphDatabase.driver(
                neo4j_config["uri"],
                auth=(neo4j_config["username"], neo4j_config["password"])
            )
            
            # Test connection
            with self.driver.session() as session:
                result = session.run("RETURN 1 as test")
                test_value = result.single()["test"]
                if test_value != 1:
                    raise Exception("Neo4j connection test failed")
            
            # Initialize Graphiti for temporal intelligence (if available)
            if HAS_GRAPHITI:
                self.graphiti = Graphiti(
                    neo4j_uri=neo4j_config["uri"],
                    neo4j_user=neo4j_config["username"], 
                    neo4j_password=neo4j_config["password"]
                )
            else:
                self.graphiti = None
                logger.warning("Graphiti not available - temporal features disabled")
            
            # Create AAI-specific schema
            await self._create_aai_schema()
            
            self.connected = True
            logger.info("AAI Knowledge Graph initialized successfully")
            return True
            
        except Exception as e:
            logger.error(f"Failed to initialize knowledge graph: {e}")
            return False
    
    async def _create_aai_schema(self):
        """Create AAI-specific graph schema with constraints and indexes"""
        schema_queries = [
            # Create constraints for unique identifiers
            "CREATE CONSTRAINT aai_module_id IF NOT EXISTS FOR (m:AAIModule) REQUIRE m.id IS UNIQUE",
            "CREATE CONSTRAINT agent_id IF NOT EXISTS FOR (a:Agent) REQUIRE a.id IS UNIQUE", 
            "CREATE CONSTRAINT task_id IF NOT EXISTS FOR (t:Task) REQUIRE t.id IS UNIQUE",
            "CREATE CONSTRAINT file_path IF NOT EXISTS FOR (f:File) REQUIRE f.path IS UNIQUE",
            
            # Create indexes for performance
            "CREATE INDEX aai_module_name IF NOT EXISTS FOR (m:AAIModule) ON (m.name)",
            "CREATE INDEX agent_type IF NOT EXISTS FOR (a:Agent) ON (a.type)",
            "CREATE INDEX task_status IF NOT EXISTS FOR (t:Task) ON (t.status)",
            "CREATE INDEX file_type IF NOT EXISTS FOR (f:File) ON (f.type)",
            
            # Create temporal indexes for Graphiti integration
            "CREATE INDEX temporal_created IF NOT EXISTS FOR (n) ON (n.created_at)",
            "CREATE INDEX temporal_updated IF NOT EXISTS FOR (n) ON (n.updated_at)"
        ]
        
        with self.driver.session() as session:
            for query in schema_queries:
                try:
                    session.run(query)
                    logger.info(f"Schema query executed: {query[:50]}...")
                except Exception as e:
                    logger.warning(f"Schema query failed (may already exist): {e}")
    
    async def create_aai_module_node(self, module_data: Dict[str, Any]) -> str:
        """Create or update AAI module node with temporal tracking"""
        query = """
        MERGE (m:AAIModule {id: $id})
        SET m.name = $name,
            m.path = $path,
            m.type = $type,
            m.description = $description,
            m.capabilities = $capabilities,
            m.dependencies = $dependencies,
            m.updated_at = datetime(),
            m.created_at = COALESCE(m.created_at, datetime())
        RETURN m.id as module_id
        """
        
        with self.driver.session() as session:
            result = session.run(query, **module_data)
            module_id = result.single()["module_id"]
            
            # Add to Graphiti for temporal intelligence
            if self.graphiti:
                await self.graphiti.add_entity(
                    name=module_data["name"],
                    entity_type="AAIModule",
                    metadata=module_data
                )
            
            return module_id
    
    async def create_agent_node(self, agent_data: Dict[str, Any]) -> str:
        """Create or update Agent node with capabilities"""
        query = """
        MERGE (a:Agent {id: $id})
        SET a.name = $name,
            a.type = $type,
            a.specialization = $specialization,
            a.capabilities = $capabilities,
            a.config_path = $config_path,
            a.status = $status,
            a.updated_at = datetime(),
            a.created_at = COALESCE(a.created_at, datetime())
        RETURN a.id as agent_id
        """
        
        with self.driver.session() as session:
            result = session.run(query, **agent_data)
            agent_id = result.single()["agent_id"]
            
            # Add to Graphiti temporal tracking
            if self.graphiti:
                await self.graphiti.add_entity(
                    name=agent_data["name"],
                    entity_type="Agent", 
                    metadata=agent_data
                )
            
            return agent_id
    
    async def create_task_node(self, task_data: Dict[str, Any]) -> str:
        """Create or update Task node with status tracking"""
        query = """
        MERGE (t:Task {id: $id})
        SET t.title = $title,
            t.description = $description,
            t.status = $status,
            t.priority = $priority,
            t.assigned_agent = $assigned_agent,
            t.dependencies = $dependencies,
            t.estimated_effort = $estimated_effort,
            t.tags = $tags,
            t.updated_at = datetime(),
            t.created_at = COALESCE(t.created_at, datetime())
        RETURN t.id as task_id
        """
        
        with self.driver.session() as session:
            result = session.run(query, **task_data)
            task_id = result.single()["task_id"]
            
            # Temporal tracking with Graphiti
            if self.graphiti:
                await self.graphiti.add_entity(
                    name=task_data["title"],
                    entity_type="Task",
                    metadata=task_data
                )
            
            return task_id
    
    async def create_relationship(self, source_id: str, target_id: str, 
                                relationship_type: str, properties: Dict[str, Any] = None) -> bool:
        """Create relationship between nodes with temporal tracking"""
        properties = properties or {}
        properties.update({
            "created_at": datetime.now().isoformat(),
            "confidence": properties.get("confidence", 0.85)
        })
        
        query = """
        MATCH (source {id: $source_id})
        MATCH (target {id: $target_id})
        MERGE (source)-[r:%s]->(target)
        SET r += $properties
        RETURN r
        """ % relationship_type
        
        try:
            with self.driver.session() as session:
                result = session.run(query, 
                                   source_id=source_id, 
                                   target_id=target_id,
                                   properties=properties)
                
                # Add relationship to Graphiti temporal system
                if self.graphiti:
                    await self.graphiti.add_relationship(
                        source_entity=source_id,
                        target_entity=target_id,
                        relationship_name=relationship_type,
                        metadata=properties
                    )
                
                return result.single() is not None
                
        except Exception as e:
            logger.error(f"Failed to create relationship: {e}")
            return False
    
    async def find_node_relationships(self, node_id: str, relationship_types: List[str] = None) -> List[Dict]:
        """Find all relationships for a node with confidence scores"""
        rel_filter = ""
        if relationship_types:
            rel_types = "|".join(relationship_types)
            rel_filter = f":{rel_types}"
        
        query = f"""
        MATCH (source {{id: $node_id}})-[r{rel_filter}]->(target)
        RETURN source.name as source_name, 
               type(r) as relationship_type,
               target.name as target_name,
               r.confidence as confidence,
               r.created_at as created_at
        UNION
        MATCH (source)-[r{rel_filter}]->(target {{id: $node_id}})
        RETURN source.name as source_name,
               type(r) as relationship_type, 
               target.name as target_name,
               r.confidence as confidence,
               r.created_at as created_at
        """
        
        with self.driver.session() as session:
            result = session.run(query, node_id=node_id)
            return [dict(record) for record in result]
    
    async def get_ecosystem_overview(self) -> Dict[str, Any]:
        """Get comprehensive AAI ecosystem statistics"""
        queries = {
            "modules": "MATCH (m:AAIModule) RETURN count(m) as count",
            "agents": "MATCH (a:Agent) RETURN count(a) as count", 
            "tasks": "MATCH (t:Task) RETURN count(t) as count",
            "relationships": "MATCH ()-[r]->() RETURN count(r) as count",
            "active_tasks": "MATCH (t:Task) WHERE t.status IN ['pending', 'in_progress'] RETURN count(t) as count",
            "agent_specializations": """
                MATCH (a:Agent) 
                RETURN a.specialization as specialization, count(a) as count 
                ORDER BY count DESC
            """
        }
        
        overview = {}
        with self.driver.session() as session:
            for key, query in queries.items():
                if key == "agent_specializations":
                    result = session.run(query)
                    overview[key] = [dict(record) for record in result]
                else:
                    result = session.run(query)
                    overview[key] = result.single()["count"]
        
        return overview
    
    async def search_ecosystem(self, search_term: str, node_types: List[str] = None) -> List[Dict]:
        """Search across AAI ecosystem with relevance scoring"""
        node_filter = ""
        if node_types:
            node_labels = "|".join(node_types)
            node_filter = f":{node_labels}"
        
        query = f"""
        MATCH (n{node_filter})
        WHERE toLower(n.name) CONTAINS toLower($search_term)
           OR toLower(n.description) CONTAINS toLower($search_term)
           OR any(cap IN n.capabilities WHERE toLower(cap) CONTAINS toLower($search_term))
        RETURN labels(n) as node_type,
               n.name as name,
               n.description as description,
               n.id as id,
               CASE 
                 WHEN toLower(n.name) = toLower($search_term) THEN 1.0
                 WHEN toLower(n.name) CONTAINS toLower($search_term) THEN 0.8
                 ELSE 0.6
               END as relevance_score
        ORDER BY relevance_score DESC
        LIMIT 20
        """
        
        with self.driver.session() as session:
            result = session.run(query, search_term=search_term)
            return [dict(record) for record in result]
    
    async def get_gap_analysis_data(self) -> Dict[str, Any]:
        """Get data for Apollo-Dionysus gap analysis"""
        queries = {
            "isolated_modules": """
                MATCH (m:AAIModule)
                WHERE NOT (m)-[:DEPENDS_ON|:IMPLEMENTS|:COORDINATES]->()
                  AND NOT ()-[:DEPENDS_ON|:IMPLEMENTS|:COORDINATES]->(m)
                RETURN m.name as name, m.type as type, m.path as path
            """,
            "overloaded_agents": """
                MATCH (a:Agent)<-[:ASSIGNED_TO]-(t:Task)
                WITH a, count(t) as task_count
                WHERE task_count > 5
                RETURN a.name as agent_name, a.specialization, task_count
                ORDER BY task_count DESC
            """,
            "missing_dependencies": """
                MATCH (m:AAIModule)
                WHERE size(m.dependencies) > 0
                UNWIND m.dependencies as dep
                OPTIONAL MATCH (dep_module:AAIModule {name: dep})
                WITH m, dep, dep_module
                WHERE dep_module IS NULL
                RETURN m.name as module_name, collect(dep) as missing_deps
            """,
            "capability_gaps": """
                MATCH (t:Task)
                WHERE t.status = 'blocked'
                RETURN t.title as blocked_task, 
                       t.description as description,
                       t.assigned_agent as agent
            """
        }
        
        gap_data = {}
        with self.driver.session() as session:
            for key, query in queries.items():
                result = session.run(query)
                gap_data[key] = [dict(record) for record in result]
        
        return gap_data
    
    async def close(self):
        """Close database connections"""
        if self.driver:
            self.driver.close()
        if self.graphiti:
            await self.graphiti.close()
        self.connected = False
        logger.info("AAI Knowledge Graph connections closed")