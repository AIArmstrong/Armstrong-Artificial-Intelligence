"""
Tests for Neo4j connection and AAI Knowledge Graph functionality
"""

import pytest
import asyncio
from pathlib import Path
import sys

# Add the knowledge-graph module to path
sys.path.append(str(Path(__file__).parent.parent))

from neo4j_connector import AAIKnowledgeGraph
from config.settings import config

class TestNeo4jConnection:
    """Test Neo4j connection and basic operations"""
    
    @pytest.fixture
    async def kg(self):
        """Create knowledge graph instance for testing"""
        kg = AAIKnowledgeGraph()
        initialized = await kg.initialize()
        
        if not initialized:
            pytest.skip("Neo4j not available for testing")
        
        yield kg
        
        # Cleanup
        await kg.close()
    
    @pytest.mark.asyncio
    async def test_connection_initialization(self):
        """Test that knowledge graph initializes successfully"""
        kg = AAIKnowledgeGraph()
        
        # Test initialization
        result = await kg.initialize()
        
        if config.NEO4J_PASSWORD:  # Only test if credentials are available
            assert result is True
            assert kg.connected is True
        else:
            # Skip test if no credentials
            pytest.skip("Neo4j credentials not configured")
        
        await kg.close()
    
    @pytest.mark.asyncio
    async def test_create_aai_module_node(self, kg):
        """Test creating AAI module nodes"""
        module_data = {
            "id": "test_module_001",
            "name": "Test Module",
            "path": "test/path/module.py",
            "type": "TestModule",
            "description": "Test module for unit testing",
            "capabilities": ["testing", "validation"],
            "dependencies": ["pytest"]
        }
        
        module_id = await kg.create_aai_module_node(module_data)
        
        assert module_id == "test_module_001"
    
    @pytest.mark.asyncio
    async def test_create_agent_node(self, kg):
        """Test creating agent nodes"""
        agent_data = {
            "id": "test_agent_001",
            "name": "Test Agent",
            "type": "TestAgent",
            "specialization": "Testing",
            "capabilities": ["test_execution", "validation"],
            "config_path": "test/agents/test_agent.yaml",
            "status": "active"
        }
        
        agent_id = await kg.create_agent_node(agent_data)
        
        assert agent_id == "test_agent_001"
    
    @pytest.mark.asyncio
    async def test_create_task_node(self, kg):
        """Test creating task nodes"""
        task_data = {
            "id": "test_task_001",
            "title": "Test Task",
            "description": "Task for testing the knowledge graph",
            "status": "pending",
            "priority": "medium",
            "assigned_agent": "test_agent",
            "dependencies": [],
            "estimated_effort": "1 hour",
            "tags": ["testing", "knowledge_graph"]
        }
        
        task_id = await kg.create_task_node(task_data)
        
        assert task_id == "test_task_001"
    
    @pytest.mark.asyncio
    async def test_create_relationship(self, kg):
        """Test creating relationships between nodes"""
        # First create two nodes
        module_data = {
            "id": "test_module_rel_001",
            "name": "Module A",
            "path": "test/module_a.py",
            "type": "TestModule",
            "description": "Test module A",
            "capabilities": [],
            "dependencies": []
        }
        
        agent_data = {
            "id": "test_agent_rel_001",
            "name": "Agent A",
            "type": "TestAgent",
            "specialization": "Testing",
            "capabilities": [],
            "config_path": "test/agent_a.yaml",
            "status": "active"
        }
        
        await kg.create_aai_module_node(module_data)
        await kg.create_agent_node(agent_data)
        
        # Create relationship
        success = await kg.create_relationship(
            source_id="test_module_rel_001",
            target_id="test_agent_rel_001",
            relationship_type="COORDINATES",
            properties={"confidence": 0.85, "type": "test"}
        )
        
        assert success is True
    
    @pytest.mark.asyncio
    async def test_search_ecosystem(self, kg):
        """Test ecosystem search functionality"""
        # Create a test node first
        module_data = {
            "id": "test_search_001",
            "name": "Searchable Module",
            "path": "test/searchable.py",
            "type": "TestModule",
            "description": "Module designed for search testing",
            "capabilities": ["search", "testing"],
            "dependencies": []
        }
        
        await kg.create_aai_module_node(module_data)
        
        # Search for the module
        results = await kg.search_ecosystem("searchable", ["AAIModule"])
        
        # Should find at least one result
        assert len(results) >= 1
        
        # Check that our test module is in results
        found_module = None
        for result in results:
            if result["name"] == "Searchable Module":
                found_module = result
                break
        
        assert found_module is not None
        assert found_module["relevance_score"] > 0.0
    
    @pytest.mark.asyncio
    async def test_ecosystem_overview(self, kg):
        """Test getting ecosystem overview statistics"""
        overview = await kg.get_ecosystem_overview()
        
        # Should return dictionary with expected keys
        expected_keys = ["modules", "agents", "tasks", "relationships"]
        
        for key in expected_keys:
            assert key in overview
            assert isinstance(overview[key], int)
            assert overview[key] >= 0
    
    @pytest.mark.asyncio
    async def test_find_node_relationships(self, kg):
        """Test finding relationships for a node"""
        # Create nodes and relationship for testing
        module_data = {
            "id": "test_rel_source_001",
            "name": "Source Module",
            "path": "test/source.py",
            "type": "TestModule",
            "description": "Source module for relationship testing",
            "capabilities": [],
            "dependencies": []
        }
        
        agent_data = {
            "id": "test_rel_target_001",
            "name": "Target Agent",
            "type": "TestAgent",
            "specialization": "Testing",
            "capabilities": [],
            "config_path": "test/target.yaml",
            "status": "active"
        }
        
        await kg.create_aai_module_node(module_data)
        await kg.create_agent_node(agent_data)
        
        await kg.create_relationship(
            source_id="test_rel_source_001",
            target_id="test_rel_target_001",
            relationship_type="DEPENDS_ON",
            properties={"confidence": 0.90}
        )
        
        # Find relationships
        relationships = await kg.find_node_relationships("test_rel_source_001")
        
        assert len(relationships) >= 1
        
        # Check relationship details
        found_rel = relationships[0]
        assert found_rel["relationship_type"] == "DEPENDS_ON"
        assert found_rel["confidence"] == 0.90


if __name__ == "__main__":
    # Run tests
    pytest.main([__file__, "-v"])