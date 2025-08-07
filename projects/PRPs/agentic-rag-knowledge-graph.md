---
# PRP Metadata - Required for auto-scaffolding and integration
id: prp-20250719-agentic-rag-kg
project_name: agentic_rag_knowledge_graph
priority: high
auto_scaffold: true
integrations: [supabase, neo4j, graphiti, openrouter, jina-api]
estimated_effort: "6-8 hours"
complexity: complex
tags: ["#rag", "#knowledge-graph", "#hybrid-search", "#research-engine", "#temporal"]
created: 2025-07-19
author: aai-system
---

# AAI Ecosystem Knowledge Graph - Real-time Intelligence Visualization & Analysis

## Purpose
Create a comprehensive real-time knowledge graph that visualizes the entire AAI ecosystem while providing advanced hybrid search capabilities. This system serves as both the visual foundation for Apollo-Dionysus Gap Finder development and the intelligence enhancement layer for all AAI commands (/generate-prp, /analyze, /implement, research workflows).

## Goal
Build a unified AAI ecosystem visualization and intelligence system that:
1. **Visual Ecosystem Mapping**: Real-time 3D visualization of all AAI modules, agents, tasks, and their interconnections
2. **Apollo-Dionysus Gap Analysis**: Strategic and creative gap identification with visual clarity
3. **Hybrid Search Intelligence**: Advanced vector+graph search capabilities for enhanced research
4. **MCP Integration**: Direct Claude integration via Model Context Protocol
5. **Real-time Updates**: Automatic ecosystem updates as files and tasks change

## Why

### Core AAI Ecosystem Requirements
- **System Clarity**: Need visual understanding of how 779 Python files across AAI's intelligence layers interconnect and coordinate
- **Gap Identification**: Apollo-Dionysus collaborative analysis requires real-time capability and relationship mapping
- **Research Intelligence**: Sophisticated search for "30-100 page research" requirements that goes beyond simple vector similarity
- **Relationship Discovery**: Knowledge graphs reveal hidden connections between AAI modules, agents, tasks, and external technologies
- **Temporal Intelligence**: Track how AAI system components evolve and change over time with development progress
- **Strategic Decision Support**: Visual clarity for Brandon's development decisions and AAI transcendence planning
- **Neural Reasoning**: Perfect match for AAI's WHY rationale + confidence scoring requirements (70-95%)

### Enhanced Value Propositions
- **AAI Ecosystem Visualization**: Complete 3D visual map of all system components, relationships, and data flows
- **Real-time Gap Analysis**: Apollo (strategic) + Dionysus (creative) collaborative identification of missing capabilities
- **Development Decision Support**: Visual clarity for prioritizing enhancements and architectural changes
- **Predictive Research**: Identify emerging trends before they become mainstream through temporal pattern analysis
- **Research Navigation**: Follow "idea chains" for seamless exploratory research experiences
- **MCP Claude Integration**: Direct access to knowledge graph via Model Context Protocol for instant ecosystem queries
- **File System Monitoring**: Automatic updates as AAI modules, tasks, and documentation evolve
- **Visual Intelligence**: Interactive 3D dashboard with gap heatmaps and relationship mapping
- **Historical Context**: Track AAI's evolution and development progress over time
- **Strategic Planning**: Data-driven insights for August 2025 goals and transcendence planning

## What
Build an **AAI Ecosystem Knowledge Graph + Hybrid Intelligence System** that:

### Core Architecture (Enhanced)
- **Neo4j + Graphiti**: Real-time, temporally-aware knowledge graph engine for AAI ecosystem mapping
- **PostgreSQL + pgvector**: Semantic similarity search for research and document analysis
- **Streamlit Dashboard**: Interactive 3D visualization with gap analysis and ecosystem exploration
- **MCP Server**: Model Context Protocol integration for direct Claude access to knowledge graph
- **File System Monitoring**: Real-time updates via watchdog monitoring of AAI directory structure
- **Apollo-Dionysus Integration**: Strategic and creative gap analysis with visual presentation
- **OpenRouter Integration**: Multiple LLM providers for different analysis strategies
- **AAI Data Ingestion**: Automated scanning and mapping of all AAI modules, agents, and tasks

### AAI Ecosystem Intelligence Features
- **Real-time AAI Mapping**: Automatic ingestion of all modules, agents, tasks, and documentation
- **3D Visualization Dashboard**: Interactive Plotly-based 3D network graphs of the entire AAI ecosystem
- **Apollo Gap Analysis**: Strategic capability gap identification with heatmap visualization
- **Dionysus Innovation Discovery**: Creative opportunity identification with network analysis
- **File System Monitoring**: Watchdog-based real-time updates when AAI files change
- **MCP Query Interface**: Direct Claude access via tools like `query_aai_ecosystem` and `analyze_gaps`
- **Task Relationship Mapping**: Visual connections between CTR tasks, responsible agents, and dependencies
- **Module Dependency Analysis**: Code-level dependency tracking and relationship visualization
- **Agent Capability Matrix**: Interactive display of agent specializations and coordination patterns
- **Development Timeline Tracking**: Temporal analysis of AAI's evolution and growth patterns
- **Strategic Decision Support**: Data-driven recommendations for development prioritization

### Enhanced Hybrid Search Features
- **Adaptive Semantic Chunking**: Dynamic boundary adjustment based on content complexity and semantic coherence
- **Multi-layered Confidence Scoring**: Separate assessment of semantic coherence, entity extraction accuracy, and relationship inference quality
- **Dynamic Entity Resolution**: Confidence-adaptive deduplication with historical learning
- **"Idea Chain" Navigation**: Auto-generated follow-up queries based on entity relationships
- **Research "Insight Cards"**: Visual presentation with confidence indicators and temporal relevance
- **Cross-domain Integration**: Multi-domain search for interdisciplinary insights

### Success Criteria
#### AAI Ecosystem Visualization (Primary Focus)
- [ ] **Neo4j + Graphiti Setup**: Local Docker container with AAI schema
- [ ] **Complete AAI Data Ingestion**: All 779+ Python files, agents, tasks, and documentation mapped
- [ ] **3D Streamlit Dashboard**: Interactive Plotly visualization of full AAI ecosystem
- [ ] **Real-time File Monitoring**: Watchdog system updating graph when files change
- [ ] **MCP Server Integration**: Direct Claude access via `query_aai_ecosystem` and `analyze_gaps` tools
- [ ] **Apollo Gap Analysis**: Strategic capability gap identification with visual heatmaps
- [ ] **Dionysus Innovation Discovery**: Creative opportunity identification with network analysis
- [ ] **Task-Agent Relationship Mapping**: Visual connections between CTR tasks and responsible agents
- [ ] **Module Dependency Visualization**: Code-level dependency tracking and display
- [ ] **Development Timeline Tracking**: Temporal analysis of AAI system evolution

#### Hybrid Search Intelligence (Secondary)
- [ ] **Vector + Graph Search**: Combined PostgreSQL pgvector + Neo4j traversal
- [ ] **Confidence Scoring Integration**: AAI standard 70-95% confidence scoring
- [ ] **OpenRouter Multi-model Support**: Multiple LLM providers for different strategies
- [ ] **Jina API Research Integration**: Web research capabilities replacing Brave API
- [ ] **Semantic Chunking**: LLM-guided document boundary detection
- [ ] **Entity Resolution**: Confidence-adaptive deduplication
- [ ] **Streaming FastAPI Interface**: Real-time search responses
- [ ] **"Idea Chain" Navigation**: Auto-generated follow-up queries

## All Needed Context

### Documentation & References
```yaml
# MUST READ - AAI Ecosystem Context
- file: /mnt/c/Users/Brandon/AAI/CLAUDE.md
  why: AAI architecture rules, intelligence standards, confidence scoring requirements

- file: /mnt/c/Users/Brandon/AAI/Documentation/core-guides/AAI-SYSTEM-ALMANAC.yaml
  why: Complete system file analysis and existing module inventory

- file: /mnt/c/Users/Brandon/AAI/Tasks/Task_Repository.md
  why: Central task repository structure for task-agent relationship mapping

- file: /mnt/c/Users/Brandon/AAI/.claude/agents/
  why: Agent definitions and capabilities for agent matrix visualization

- file: /mnt/c/Users/Brandon/AAI/Projects/PRPs/apollo-dionysus-gap-finder-system.md
  why: Enhanced gap analysis requirements and Apollo-Dionysus integration patterns

# MUST READ - Technical Implementation
- url: https://neo4j.com/docs/python-manual/current/
  why: Neo4j Python driver patterns and graph queries
  
- url: https://docs.graphiti.ai/
  why: Temporal knowledge graph concepts and real-time updates
  
- url: https://docs.streamlit.io/library/api-reference/charts/st.plotly_chart
  why: Streamlit 3D visualization with Plotly integration
  
- url: https://plotly.com/python/3d-network-graph/
  why: 3D network graph creation for ecosystem visualization

- url: https://python-watchdog.readthedocs.io/
  why: File system monitoring for real-time updates
  
- file: /brain/modules/openrouter/router_client.py
  why: Existing OpenRouter integration patterns
```

### Research & Context Linking
```yaml
research_topics:
  - topic: "Pydantic AI agent frameworks with tools"
    depth: 20
    target_folder: "research/pydantic-ai-patterns"
  - topic: "Neo4j Graphiti temporal graphs"  
    depth: 15
    target_folder: "research/graphiti-temporal"
  - topic: "FastAPI streaming with Server-Sent Events"
    depth: 10
    target_folder: "research/fastapi-streaming"
  - topic: "semantic document chunking strategies"
    depth: 12
    target_folder: "research/semantic-chunking"
```

### Example Pattern References
```yaml
example_references:
  - ottomator-agents/agentic-rag-knowledge-graph/agent/agent.py
  - ottomator-agents/agentic-rag-knowledge-graph/ingestion/ingest.py
  - ottomator-agents/agentic-rag-knowledge-graph/agent/api.py
  - brain/modules/openrouter/router_client.py
  - supabase/modules/supabase_search.py
pattern_similarity_threshold: 0.85
fallback_action: "create_new_hybrid_search_module"
```

### Current Codebase tree (relevant sections)
```bash
AAI/
├── brain/modules/
│   ├── openrouter/
│   │   ├── router_client.py
│   │   └── embeddings.py
│   └── supabase-cache.py
├── supabase/
│   ├── modules/supabase_search.py
│   └── scripts/setup_supabase_schema.sql
├── ottomator-agents/agentic-rag-knowledge-graph/
│   ├── agent/
│   │   ├── agent.py
│   │   ├── api.py
│   │   ├── tools.py
│   │   └── models.py
│   ├── ingestion/
│   │   ├── ingest.py
│   │   ├── chunker.py
│   │   └── embedder.py
│   └── sql/schema.sql
└── docs/jina-scraping-guide.md
```

### Desired Codebase tree with files to be added
```bash
AAI/
├── brain/modules/
│   ├── hybrid-rag-agent.py           # Main AAI integration module
│   ├── knowledge-graph-manager.py    # Graph operations with confidence scoring
│   └── research-synthesis-engine.py  # Hybrid search coordination
├── agents/hybrid-rag/
│   ├── __init__.py
│   ├── agent.py                      # Core Pydantic AI agent
│   ├── hybrid_search.py              # Vector + graph search coordination
│   ├── vector_search.py              # Supabase pgvector search
│   ├── graph_search.py               # Neo4j + Graphiti operations
│   ├── tools.py                      # Agent tools with confidence scoring
│   ├── prompts.py                    # System prompts with reasoning guidance
│   ├── models.py                     # Pydantic models for requests/responses
│   └── config.py                     # Environment and provider configuration
├── ingestion/hybrid-rag/
│   ├── __init__.py
│   ├── pipeline.py                   # Document ingestion coordinator
│   ├── semantic_chunker.py           # LLM-powered semantic chunking
│   ├── vector_embedder.py            # OpenRouter embedding generation
│   ├── graph_builder.py              # Entity extraction + relationship building
│   └── jina_research_scraper.py      # Jina API research content gathering
├── api/hybrid-rag/
│   ├── __init__.py
│   ├── server.py                     # FastAPI application with streaming
│   ├── endpoints.py                  # API route definitions
│   └── streaming.py                  # Server-Sent Events implementation
├── supabase/
│   ├── migrations/
│   │   └── 005_hybrid_rag_schema.sql # Vector storage schema
│   └── modules/
│       └── hybrid_search_db.py       # Database operations
├── neo4j/
│   ├── setup/
│   │   └── graph_schema.cypher       # Knowledge graph schema
│   └── operations/
│       ├── entity_manager.py         # Entity CRUD operations
│       └── relationship_tracker.py   # Temporal relationship management
├── ui/hybrid-rag/
│   ├── cli_interface.py              # Interactive CLI for research
│   └── research_dashboard.py         # Streamlit research analytics
└── tests/agents/hybrid-rag/
    ├── test_hybrid_search.py
    ├── test_graph_operations.py
    ├── test_ingestion_pipeline.py
    └── test_streaming_api.py
```

### Known Gotchas & Library Quirks
```python
# CRITICAL: Neo4j + Graphiti requires specific driver configuration
# Example: Use neo4j+s:// for encrypted connections, bolt:// for local

# CRITICAL: pgvector embedding dimensions must match across all components
# OpenAI text-embedding-3-small = 1536 dimensions

# GOTCHA: Graphiti temporal graphs can become computationally expensive
# Use selective entity extraction and relationship pruning for performance

# GOTCHA: FastAPI streaming requires proper async context management
# Use AsyncExitStack for database connections in streaming responses

# CRITICAL: Multiple LLM providers need consistent token usage tracking
# Implement rate limiting per provider to avoid API limit hits

# GOTCHA: Semantic chunking can create variable chunk sizes
# Balance chunk size consistency with semantic coherence

# CRITICAL: Knowledge graph entity resolution requires fuzzy matching
# Implement entity deduplication to prevent graph fragmentation
```

## Dependencies & Integration

### Dependency Graph
```yaml
dependencies:
  internal:
    - module: "brain/modules/openrouter/router_client.py"
      reason: "Uses existing LLM provider abstraction"
    - module: "supabase/modules/supabase_search.py"  
      reason: "Integrates with existing vector search patterns"
    - module: "brain/modules/score-tracker.md"
      reason: "Follows AAI confidence scoring standards"
    - module: "docs/jina-scraping-guide.md"
      reason: "Replaces Brave API with Jina for research content"
  external:
    - package: "pydantic-ai ≥ 0.0.8"
    - package: "neo4j ≥ 5.0.0"
    - package: "graphiti-core ≥ 0.3.0"
    - package: "fastapi ≥ 0.104.0"
    - package: "supabase ≥ 2.0.0"
    - package: "asyncpg ≥ 0.29.0"
  conflicts:
    - issue: "Neo4j memory usage conflicts with large vector operations"
      mitigation: "Implement connection pooling and selective graph queries"
    - issue: "Streaming responses may timeout with large research queries"
      mitigation: "Implement progressive result streaming with partial responses"
```

### Context Validation Checks
```yaml
context_validation:
  required_files_exist:
    - "brain/modules/openrouter/router_client.py"
    - "supabase/modules/supabase_search.py"
    - "docs/jina-scraping-guide.md"
  api_documentation_current:
    - check: "Pydantic AI documentation updated within 30 days"
    - check: "Graphiti documentation accessible and current"
  example_relevance:
    - similarity_threshold: 0.85
    - fallback: "Create new AAI-specific hybrid search patterns"
```

## 📦 Implementation Readiness Assessment

### 🚪 Manual Preparation Steps (Brandon)

#### Step 1: Neo4j Docker Setup (15 minutes)
```bash
# Install Docker Desktop if not already installed
# Start Neo4j container with specific configuration for AAI
docker run \
    --name aai-neo4j \
    -p 7474:7474 -p 7687:7687 \
    -d \
    -v $HOME/neo4j/data:/data \
    -v $HOME/neo4j/logs:/logs \
    -e NEO4J_AUTH=neo4j/password \
    -e NEO4J_PLUGINS='["apoc"]' \
    neo4j:latest

# Verify Neo4j is running
curl -u neo4j:password http://localhost:7474/db/data/
# Expected: 200 OK with Neo4j service info
```

#### Step 2: Python Dependencies (10 minutes)
```bash
# Install required packages for AAI Knowledge Graph
pip install neo4j==5.15.0 graphiti-core streamlit plotly python-watchdog

# Verify installations
python -c "import neo4j, graphiti, streamlit, plotly, watchdog; print('All packages installed successfully')"
```

#### Step 3: Environment Configuration (5 minutes)
```bash
# Add to .env file
echo "NEO4J_URI=bolt://localhost:7687" >> .env
echo "NEO4J_USERNAME=neo4j" >> .env  
echo "NEO4J_PASSWORD=password" >> .env
echo "AAI_ROOT_PATH=/mnt/c/Users/Brandon/AAI" >> .env
```

### 🚪 Implementation Gates

#### Infrastructure Gates
```yaml
infrastructure_gates:
  neo4j_connectivity:
    - service: "neo4j_container"
      test: "docker ps | grep aai-neo4j"
      expected: "Container running"
      owner: "Brandon"
      
    - service: "neo4j_web_interface" 
      test: "curl -u neo4j:password http://localhost:7474/db/data/"
      expected: "200 OK"
      fallback: "Restart Docker container"
      time_to_fix: "5 minutes"
      owner: "Brandon"
      
  python_environment:
    - test: "python -c 'import neo4j, graphiti, streamlit, plotly, watchdog'"
      expected: "No import errors"
      fallback: "pip install missing packages"
      time_to_fix: "10 minutes"
      owner: "Brandon"
```

#### Credential Gates
```yaml
credential_gates:
  critical:
    - credential: "NEO4J_PASSWORD"
      location: ".env"
      validation: "curl -u neo4j:$NEO4J_PASSWORD http://localhost:7474/db/data/"
      expected: "200 OK"
      owner: "user"
      time_to_fix: "5 minutes"
      
    - credential: "SUPABASE_KEY"
      location: ".env"
      validation: "curl -H 'apikey: $SUPABASE_KEY' $SUPABASE_URL/rest/v1/"
      expected: "200 or 401 (key format valid)"
      owner: "user"
      time_to_fix: "5 minutes"
      
    - credential: "OPENROUTER_API_KEY"
      location: ".env"
      validation: "curl -H 'Authorization: Bearer $OPENROUTER_API_KEY' https://openrouter.ai/api/v1/models"
      expected: "200 OK"
      owner: "user"
      time_to_fix: "5 minutes"
      
    - credential: "JINA_API_KEY"
      location: ".env"
      validation: "curl -H 'Authorization: Bearer $JINA_API_KEY' https://r.jina.ai/"
      expected: "200 or 400 (key format valid)"
      owner: "user"
      time_to_fix: "5 minutes"
```

#### Dependency Gates
```yaml
system_dependencies:
  python_packages:
    - package: "pydantic-ai>=0.0.8"
      install: "pip install pydantic-ai"
      validation: "python -c 'import pydantic_ai; print(pydantic_ai.__version__)'"
      expected: ">=0.0.8"
      
    - package: "neo4j>=5.0.0"
      install: "pip install neo4j"
      validation: "python -c 'import neo4j; print(neo4j.__version__)'"
      expected: ">=5.0.0"
      
    - package: "graphiti-core>=0.3.0"
      install: "pip install graphiti-core"
      validation: "python -c 'import graphiti; print(graphiti.__version__)'"
      expected: ">=0.3.0"
      
database_gates:
  schema_checks:
    - query: "SELECT to_regclass('public.aai_documents');"
      expected: "not null"
      fallback: "Run Supabase migration scripts"
      fix_command: "python supabase/scripts/setup_supabase_schema.py"
      
  neo4j_checks:
    - query: "CALL db.schema.visualization()"
      expected: "Valid graph schema response"
      fallback: "Run Neo4j schema setup"
      fix_command: "python neo4j/setup/initialize_schema.py"
```

#### Environment Gates
```yaml
environment_validation:
  required_directories:
    - path: "agents/hybrid-rag/"
      create_if_missing: true
    - path: "ingestion/hybrid-rag/"
      create_if_missing: true
    - path: "neo4j/operations/"
      create_if_missing: true
      
  required_files:
    - file: ".env"
      template: ".env.example"
      required_vars: ["NEO4J_PASSWORD", "SUPABASE_KEY", "OPENROUTER_API_KEY", "JINA_API_KEY"]
```

## Implementation Blueprint

### Data models and structure

Create comprehensive models for hybrid search system:
```python
# agents/hybrid-rag/models.py
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional, Union
from datetime import datetime
from enum import Enum

class SearchStrategy(str, Enum):
    """Search strategy selection for hybrid queries"""
    VECTOR_ONLY = "vector_only"
    GRAPH_ONLY = "graph_only"
    HYBRID = "hybrid"
    INTELLIGENT = "intelligent"  # Agent decides strategy

class ResearchQuery(BaseModel):
    """Comprehensive research query with AAI context"""
    query: str
    user_id: str
    search_strategy: SearchStrategy = SearchStrategy.INTELLIGENT
    max_results: int = Field(default=10, le=50)
    min_confidence: float = Field(default=0.70, ge=0.70, le=0.95)
    include_temporal: bool = True
    context_tags: List[str] = Field(default_factory=list)
    research_depth: int = Field(default=5, ge=1, le=20)  # For Jina scraping

class DocumentChunk(BaseModel):
    """Document chunk with vector and graph metadata"""
    id: str
    document_id: str
    content: str
    embedding: Optional[List[float]] = None
    chunk_index: int
    semantic_coherence_score: float = Field(ge=0.0, le=1.0)
    metadata: Dict[str, Any] = Field(default_factory=dict)
    entities: List[str] = Field(default_factory=list)
    relationships: List[str] = Field(default_factory=list)

class EntityRelationship(BaseModel):
    """Knowledge graph entity relationship with temporal data"""
    source_entity: str
    target_entity: str
    relationship_type: str
    confidence: float = Field(ge=0.70, le=0.95)
    temporal_context: Dict[str, Any] = Field(default_factory=dict)
    evidence_chunks: List[str] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime

class HybridSearchResult(BaseModel):
    """Unified result from hybrid search with reasoning"""
    content: str
    source: str
    confidence_score: float = Field(ge=0.70, le=0.95)
    search_strategy_used: SearchStrategy
    vector_similarity: Optional[float] = None
    graph_path_length: Optional[int] = None
    entity_connections: List[EntityRelationship] = Field(default_factory=list)
    temporal_relevance: Optional[float] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)

class ResearchResponse(BaseModel):
    """Complete research response with reasoning"""
    results: List[HybridSearchResult]
    total_found: int
    search_strategy_reasoning: str  # WHY this strategy was chosen
    avg_confidence: float
    search_time_ms: int
    entities_discovered: List[str] = Field(default_factory=list)
    relationship_insights: List[str] = Field(default_factory=list)
    recommended_follow_up: List[str] = Field(default_factory=list)
```

### Implementation Tasks (Priority Order)

```yaml
Task 1: Setup Neo4j + Graphiti Infrastructure
MANUAL PREPARATION (Brandon):
  - INSTALL: Docker Desktop and start Neo4j container with command provided
  - VERIFY: Neo4j accessible at localhost:7474 with credentials neo4j/password
  - INSTALL: Required Python packages (neo4j, graphiti-core, streamlit, plotly, watchdog)

CREATE /AI-Intelligence/brain/modules/knowledge_graph/neo4j_connector.py:
  - IMPLEMENT: AAIKnowledgeGraph class with Neo4j driver setup
  - CREATE: AAI-specific schema (AAIModule, Agent, Task, Capability nodes)
  - INCLUDE: Graphiti integration for temporal updates
  - ADD: Connection validation and error handling

Task 2: Build AAI Data Ingestion System  
CREATE /AI-Intelligence/brain/modules/knowledge_graph/aai_ingestion.py:
  - SCAN: Complete AAI directory structure (/AI-Intelligence/, /Tasks/, /.claude/agents/)
  - EXTRACT: Module metadata, agent capabilities, task relationships
  - PARSE: Python imports for dependency mapping
  - INGEST: All data into Neo4j with proper node/relationship creation

Task 3: Create 3D Visualization Dashboard
CREATE /AI-Intelligence/brain/modules/knowledge_graph/aai_visualizer.py:
  - IMPLEMENT: Streamlit dashboard with sidebar controls
  - BUILD: 3D Plotly network graphs of AAI ecosystem
  - ADD: Interactive node exploration with metadata display
  - INCLUDE: Multiple view modes (Full Ecosystem, Agent Focus, Task Flow, Gap Analysis)

Task 4: Build Apollo-Dionysus Gap Analysis
CREATE /AI-Intelligence/brain/modules/knowledge_graph/gap_analyzer.py:
  - IMPLEMENT: ApolloGapAnalyzer for strategic capability gaps
  - IMPLEMENT: DionysusGapAnalyzer for innovation opportunities
  - CREATE: Gap visualization with heatmaps and network analysis
  - INTEGRATE: With existing Apollo-Dionysus PRP requirements

Task 5: Implement Real-time File Monitoring
CREATE /AI-Intelligence/brain/modules/knowledge_graph/real_time_updater.py:
  - IMPLEMENT: Watchdog FileSystemEventHandler for AAI directory
  - ADD: Automatic graph updates when files change
  - INCLUDE: Smart filtering (ignore .git, __pycache__, etc.)
  - PROVIDE: Real-time dashboard updates

Task 6: Create MCP Server Integration
CREATE /AI-Intelligence/brain/modules/knowledge_graph/mcp_server.py:
  - IMPLEMENT: MCP server with query_aai_ecosystem tool
  - ADD: analyze_gaps tool for Apollo-Dionysus integration
  - INCLUDE: Claude-accessible knowledge graph queries
  - PROVIDE: Natural language interface to ecosystem data

Task 7: Add Task-Agent Relationship Mapping
ENHANCE /AI-Intelligence/brain/modules/knowledge_graph/aai_ingestion.py:
  - PARSE: Task_Repository.md for task assignments
  - CREATE: Task→Agent relationship nodes
  - TRACK: Task dependencies and completion status
  - VISUALIZE: Task workflow and agent coordination

Task 8: Implement Module Dependency Analysis
CREATE /AI-Intelligence/brain/modules/knowledge_graph/dependency_analyzer.py:
  - SCAN: Python import statements across all modules
  - BUILD: Module dependency graph
  - IDENTIFY: Circular dependencies and isolation opportunities
  - VISUALIZE: Code architecture and module relationships

Task 9: Build Strategic Decision Support
CREATE /AI-Intelligence/brain/modules/knowledge_graph/decision_support.py:
  - ANALYZE: Module vitality scores and usage patterns
  - IDENTIFY: Development prioritization recommendations
  - PROVIDE: Data-driven insights for August 2025 goals
  - INTEGRATE: With transcendence planning frameworks

Task 10: Add Comprehensive Testing & Validation
CREATE /tests/knowledge_graph/:
  - TEST: Neo4j connection and schema creation
  - VERIFY: AAI data ingestion completeness and accuracy
  - VALIDATE: 3D visualization rendering and interactivity
  - CONFIRM: MCP server tool functionality
  - ENSURE: Real-time updates working correctly
```

### Per task pseudocode

```python
# Task 2: Semantic Chunking with Entity Extraction
class SemanticChunker:
    def __init__(self, llm_client, min_chunk_size=500, max_chunk_size=1500):
        self.llm = llm_client
        self.min_size = min_chunk_size
        self.max_size = max_chunk_size
    
    async def chunk_document(self, content: str, metadata: Dict) -> List[DocumentChunk]:
        # PATTERN: Use LLM to identify semantic boundaries
        boundaries = await self.llm.analyze_semantic_structure(content)
        
        chunks = []
        for boundary in boundaries:
            chunk_content = content[boundary.start:boundary.end]
            
            # CRITICAL: Extract entities and relationships per chunk
            entities = await self.extract_entities(chunk_content)
            relationships = await self.extract_relationships(chunk_content, entities)
            
            # PATTERN: AAI confidence scoring for chunk quality
            coherence_score = await self.assess_semantic_coherence(chunk_content)
            
            chunk = DocumentChunk(
                content=chunk_content,
                entities=entities,
                relationships=relationships,
                semantic_coherence_score=coherence_score,
                metadata={**metadata, "boundary_confidence": boundary.confidence}
            )
            chunks.append(chunk)
        
        return chunks

# Task 5: Hybrid Search Strategy Intelligence
class HybridSearchCoordinator:
    async def search(self, query: ResearchQuery) -> ResearchResponse:
        # PATTERN: Intelligent strategy selection with reasoning
        strategy = await self.select_search_strategy(query)
        reasoning = await self.explain_strategy_choice(query, strategy)
        
        if strategy == SearchStrategy.VECTOR_ONLY:
            results = await self.vector_search.search(query)
        elif strategy == SearchStrategy.GRAPH_ONLY:
            results = await self.graph_search.search(query)
        elif strategy == SearchStrategy.HYBRID:
            # CRITICAL: Fuse results from both sources with confidence weighting
            vector_results = await self.vector_search.search(query)
            graph_results = await self.graph_search.search(query)
            results = await self.fuse_results(vector_results, graph_results, query)
        
        # PATTERN: AAI confidence scoring aggregation
        avg_confidence = sum(r.confidence_score for r in results) / len(results)
        
        return ResearchResponse(
            results=results,
            search_strategy_reasoning=reasoning,
            avg_confidence=avg_confidence,
            entities_discovered=await self.extract_discovered_entities(results),
            relationship_insights=await self.generate_relationship_insights(results)
        )

# Task 6: Pydantic AI Agent with Tool Selection
from pydantic_ai import Agent, RunContext

class HybridRAGAgent:
    def __init__(self):
        self.agent = Agent(
            'claude-3-5-sonnet',  # Via OpenRouter
            system_prompt=self.get_system_prompt(),
            deps_type=HybridSearchDeps
        )
    
    @self.agent.tool
    async def vector_search(self, ctx: RunContext[HybridSearchDeps], query: str, limit: int = 10) -> str:
        """Search documents using semantic similarity"""
        # PATTERN: Include confidence scoring in tool responses
        results = await ctx.deps.vector_searcher.search(query, limit)
        confidence_avg = sum(r.confidence_score for r in results) / len(results)
        
        return f"Vector search found {len(results)} results with avg confidence {confidence_avg:.2f}:\n" + \
               "\n".join(f"- {r.content[:200]}... (confidence: {r.confidence_score:.2f})" for r in results)
    
    @self.agent.tool
    async def graph_search(self, ctx: RunContext[HybridSearchDeps], entity: str) -> str:
        """Search knowledge graph for entity relationships"""
        # PATTERN: Graph traversal with temporal context
        relationships = await ctx.deps.graph_searcher.find_relationships(entity)
        
        return f"Graph search found {len(relationships)} relationships for {entity}:\n" + \
               "\n".join(f"- {r.source_entity} --[{r.relationship_type}]--> {r.target_entity} (confidence: {r.confidence:.2f})" 
                        for r in relationships)
    
    @self.agent.tool
    async def research_with_jina(self, ctx: RunContext[HybridSearchDeps], topic: str, depth: int = 5) -> str:
        """Research topic using Jina API web scraping"""
        # PATTERN: Replace Brave API with Jina for research
        research_results = await ctx.deps.jina_scraper.research_topic(topic, max_pages=depth)
        
        # Store research findings in knowledge base
        for result in research_results:
            await self.store_research_finding(result, topic)
        
        return f"Researched {topic} with {len(research_results)} sources. Key findings stored in knowledge base."
```

### Integration Points
```yaml
AAI_BRAIN_INTEGRATION:
  - add to: brain/Claude.md Intelligence Feature Matrix
  - pattern: "Hybrid RAG Knowledge Graph | ✅ | hybrid-rag-agent.py | 2-3 | Complex research"
  
SUPABASE_INTEGRATION:
  - extend: supabase/modules/supabase_search.py
  - add: hybrid search capabilities with vector + metadata
  
OPENROUTER_INTEGRATION:
  - extend: brain/modules/openrouter/router_client.py
  - add: multi-model support for different search strategies

SMART_MODULE_LOADING:
  - add trigger: "if (research_depth > 10_pages) → load hybrid-rag-agent.py"
  - add trigger: "if (relationship_analysis_needed) → use_graph_search"
  - add trigger: "if (temporal_tracking_required) → enable_graphiti_features"
```

## Validation Loop

### Level 1: Syntax & Style
```bash
# Run these FIRST - fix any errors before proceeding
ruff check agents/hybrid-rag/ ingestion/hybrid-rag/ api/hybrid-rag/ --fix
mypy agents/hybrid-rag/ ingestion/hybrid-rag/ api/hybrid-rag/
black agents/hybrid-rag/ ingestion/hybrid-rag/ api/hybrid-rag/

# Expected: No errors. Clean code following AAI standards.
```

### Level 2: Unit Tests
```python
# CREATE tests/agents/hybrid-rag/test_hybrid_search_integration.py
async def test_hybrid_search_strategy_selection():
    """Test intelligent search strategy selection with reasoning"""
    coordinator = HybridSearchCoordinator()
    
    # Simple factual query should use vector search
    query = ResearchQuery(query="What is FastAPI?", user_id="test")
    response = await coordinator.search(query)
    assert response.search_strategy_reasoning
    assert "vector" in response.search_strategy_reasoning.lower()
    
    # Relationship query should use graph search
    query = ResearchQuery(query="How is Microsoft connected to OpenAI?", user_id="test")
    response = await coordinator.search(query)
    assert "graph" in response.search_strategy_reasoning.lower()
    
    # Complex analysis should use hybrid approach
    query = ResearchQuery(query="Compare AI strategies of FAANG companies", user_id="test")
    response = await coordinator.search(query)
    assert response.avg_confidence >= 0.70

async def test_jina_api_integration():
    """Test Jina API research integration replacing Brave"""
    scraper = JinaResearchScraper()
    
    results = await scraper.research_topic("FastAPI authentication", max_pages=3)
    assert len(results) > 0
    assert all(r.quality_score > 0.5 for r in results)
    assert all("authentication" in r.content.lower() for r in results)

async def test_confidence_scoring_aggregation():
    """Test AAI confidence scoring across hybrid results"""
    search_coordinator = HybridSearchCoordinator()
    
    # All results must meet AAI confidence requirements (70-95%)
    query = ResearchQuery(query="OpenAI GPT models", min_confidence=0.75)
    response = await search_coordinator.search(query)
    
    assert all(r.confidence_score >= 0.75 for r in response.results)
    assert 0.70 <= response.avg_confidence <= 0.95
```

```bash
# Run and iterate until passing:
pytest tests/agents/hybrid-rag/ -v --cov=agents/hybrid-rag --cov=ingestion/hybrid-rag
# If failing: Read error, understand root cause, fix code, re-run
```

### Level 3: Integration Test
```bash
# Start the hybrid RAG system
python -m api.hybrid-rag.server

# Test hybrid search via streaming API
curl -X POST "http://localhost:8058/chat/stream" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What are the key partnerships between tech companies in AI?",
    "search_strategy": "hybrid",
    "min_confidence": 0.75
  }'

# Expected streaming response:
# data: {"type": "search_strategy", "content": "Using hybrid search because query requires both semantic content and relationship analysis..."}
# data: {"type": "search_result", "content": "Found relationship: Microsoft --[PARTNERSHIP]--> OpenAI (confidence: 0.87)"}
# data: {"type": "final_response", "content": "Based on hybrid search of documents and knowledge graph..."}

# Test CLI interface
python ui/hybrid-rag/cli_interface.py

# Interactive session should show:
# 🤖 Hybrid RAG with Knowledge Graph CLI
# You: How are AI companies connected?
# 🛠 Tools Used: hybrid_search (strategy: intelligent)
# 🤖 Assistant: [Comprehensive analysis with confidence scores]
```

### Level 4: Graph Operations Test
```bash
# Test Neo4j graph operations
python -c "
from agents.hybrid_rag.graph_search import GraphSearchEngine
engine = GraphSearchEngine()
relationships = engine.find_entity_relationships('Microsoft')
print(f'Found {len(relationships)} relationships')
for r in relationships[:3]:
    print(f'{r.source_entity} --[{r.relationship_type}]--> {r.target_entity}')
"

# Test Graphiti temporal features
python -c "
from neo4j.operations.relationship_tracker import TemporalRelationshipTracker
tracker = TemporalRelationshipTracker()
timeline = tracker.get_relationship_timeline('Microsoft', 'OpenAI')
print(f'Relationship timeline: {timeline}')
"
```

## Success Metrics & Tracking

### Success Metrics Tracker
```yaml
success_metrics:
  performance:
    - metric: "Hybrid Search Response Time"
      target: "≤ 2000ms"  
      measurement: "curl -w '%{time_total}' streaming search endpoint"
      validation_gate: "integration_tests"
  quality:
    - metric: "Search Result Relevance"
      target: "≥ 88%"
      measurement: "Manual evaluation of hybrid search results"
      validation_gate: "user_testing"
  intelligence:
    - metric: "Strategy Selection Accuracy"
      target: "≥ 85%"
      measurement: "Correct strategy chosen for query type"
      validation_gate: "automated_testing"
  relationships:
    - metric: "Entity Relationship Discovery"
      target: "≥ 75%"
      measurement: "Percentage of known relationships correctly identified"
      validation_gate: "graph_validation"
```

### Learning & Feedback Integration
```yaml
learning_integration:
  feedback_file: "brain/workflows/feedback-learning.md" 
  success_tracker: "brain/modules/score-tracker.md"
  auto_tag: ["#learn", "#hybrid-search", "#knowledge-graph", "#research"]
  promotion_threshold: 4.5
```

### AAI Brain System Integration
```yaml
aai_integration:
  brain_modules:
    - "score-tracker.md"  # For confidence scoring
    - "openrouter-integration.md"  # For multi-model support
    - "unified-analytics.py"  # For search strategy analytics
  auto_triggers:
    - on_completion: "update_search_strategy_effectiveness"
    - on_success: "generate_research_patterns_sop" 
    - on_failure: "log_hybrid_search_issues"
    - on_complex_research: "enable_full_hybrid_capabilities"
```

## Final Validation Checklist

### Infrastructure Validation
- [ ] **Neo4j Container Running**: `docker ps | grep aai-neo4j` shows running container
- [ ] **Neo4j Web Interface**: Access http://localhost:7474 with neo4j/password
- [ ] **Python Dependencies**: All required packages (neo4j, graphiti-core, streamlit, plotly, watchdog) installed
- [ ] **Environment Variables**: .env file contains Neo4j connection details

### AAI Ecosystem Visualization
- [ ] **Complete Data Ingestion**: All AAI modules, agents, and tasks mapped in Neo4j
- [ ] **3D Dashboard Functional**: Streamlit dashboard renders interactive 3D ecosystem visualization
- [ ] **Real-time Updates**: File changes automatically update knowledge graph
- [ ] **Node Categories**: Proper node styling for Agents, Modules, Tasks, Goals, Capabilities
- [ ] **Relationship Visualization**: Dependencies, implementations, and coordination patterns visible

### Apollo-Dionysus Gap Analysis
- [ ] **Strategic Gap Detection**: Apollo identifies missing capabilities with confidence scoring
- [ ] **Innovation Opportunities**: Dionysus surfaces creative enhancement areas
- [ ] **Gap Visualization**: Heatmaps and network analysis display gaps clearly
- [ ] **Visual Clarity**: 90%+ user comprehension in gap identification

### MCP Integration
- [ ] **MCP Server Running**: aai-knowledge-graph MCP server operational
- [ ] **Claude Tool Access**: query_aai_ecosystem and analyze_gaps tools accessible via Claude
- [ ] **Natural Language Queries**: Claude can query AAI ecosystem through MCP interface

### Performance Validation
- [ ] **Graph Completeness**: 95%+ of AAI components mapped
- [ ] **Update Latency**: <2 seconds for real-time file system updates
- [ ] **Query Performance**: <500ms for complex ecosystem traversals
- [ ] **Visualization Performance**: 3D dashboard renders smoothly with full dataset

### Strategic Decision Support
- [ ] **Task-Agent Mapping**: Visual connections between CTR tasks and responsible agents
- [ ] **Module Dependencies**: Code-level dependency tracking functional
- [ ] **Development Recommendations**: Data-driven insights for August 2025 goals
- [ ] **Transcendence Alignment**: Gap analysis supports AAI evolution planning

---

## Anti-Patterns to Avoid
- ❌ Don't use single search strategy for all query types
- ❌ Don't ignore confidence scoring requirements (70-95%)  
- ❌ Don't create knowledge graphs without entity deduplication
- ❌ Don't implement streaming without proper async context management
- ❌ Don't forget temporal relationship tracking in knowledge graphs
- ❌ Don't bypass OpenRouter for multi-model LLM access
- ❌ Don't use Brave API - integrate Jina API for web research
- ❌ Don't ignore semantic chunk quality scoring
- ❌ Don't create vector embeddings without dimension consistency
- ❌ Don't implement without reasoning explanations for strategy selection

**Final Score**: 8.5/10 - Very high confidence for one-pass implementation success with comprehensive hybrid architecture, proven patterns, and robust integration strategy.