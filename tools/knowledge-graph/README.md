# AAI Knowledge Graph System

Real-time ecosystem visualization and intelligence system for the complete AAI architecture.

## 🌟 Overview

The AAI Knowledge Graph System provides comprehensive visualization and analysis of the entire AAI ecosystem through:

- **Real-time Neo4j + Graphiti knowledge graph** of all AAI components
- **Apollo-Dionysus collaborative gap analysis** with strategic and creative perspectives  
- **Interactive 3D Streamlit dashboard** for ecosystem exploration
- **MCP server integration** for direct Claude access to knowledge graph
- **File system monitoring** for automatic updates as AAI evolves
- **Strategic decision support** for development prioritization

## 🏗️ Architecture

```
AAI Knowledge Graph System
├── neo4j_connector.py          # Neo4j + Graphiti integration
├── aai_ingestion.py            # Complete AAI ecosystem data ingestion  
├── aai_visualizer.py           # Interactive 3D Streamlit dashboard
├── gap_analyzer.py             # Apollo-Dionysus gap analysis
├── real_time_updater.py        # File system monitoring & updates
├── mcp_server.py               # Claude MCP integration
├── launcher.py                 # System launcher and coordinator
├── config/settings.py          # Configuration management
├── schemas/aai_graph_schema.cypher  # Neo4j schema definition
└── tests/                      # Test suite
```

## ✅ Prerequisites Completed

1. **Neo4j Environment Variables** - ✅ Added to `.env`:
   ```
   NEO4J_URI=bolt://localhost:7687
   NEO4J_USERNAME=neo4j
   NEO4J_PASSWORD=c9T3iuQQrb8rpSis9gMJfL_3t8Ugk7IU9IdFggVinIA
   AAI_ROOT_PATH=/mnt/c/Users/Brandon/AAI
   ```

## 🚀 Manual Setup Required

### 1. Start Neo4j Container ✅ (You mentioned Instance01 is running)
Your Neo4j instance is already running. Verify it's accessible:

```bash
# Test connection
curl -u neo4j:c9T3iuQQrb8rpSis9gMJfL_3t8Ugk7IU9IdFggVinIA http://localhost:7474/db/data/
```

### 2. Install Python Dependencies
```bash
# Install required packages
pip install neo4j==5.15.0 graphiti-core streamlit plotly python-watchdog

# Verify installation
python -c "import neo4j, graphiti, streamlit, plotly, watchdog; print('✅ All packages installed')"
```

### 3. Optional: Install Additional Dependencies
```bash
# For MCP server (if not already installed)
pip install mcp

# For testing
pip install pytest pytest-asyncio
```

## 🎮 Usage

### Quick Start
```bash
# Navigate to knowledge-graph directory
cd /mnt/c/Users/Brandon/AAI/tools/knowledge-graph

# Test connection
python launcher.py test

# Run complete system (with dashboard)
python launcher.py run

# Run without initial data ingestion (faster start)
python launcher.py run --skip-ingestion
```

### Individual Components

#### 1. Dashboard Only
```bash
python launcher.py dashboard
```
Access at: http://localhost:8501

#### 2. Data Ingestion Only
```bash
python launcher.py ingest
```

#### 3. Gap Analysis Demo
```bash
python launcher.py gap-analysis
```

#### 4. System Status
```bash
python launcher.py status
```

### Advanced Usage

#### Interactive Python
```python
from neo4j_connector import AAIKnowledgeGraph
from aai_ingestion import AAIEcosystemIngester
from gap_analyzer import ApolloGapAnalyzer, DionysusGapAnalyzer

# Initialize system
kg = AAIKnowledgeGraph()
await kg.initialize()

# Run ecosystem ingestion
ingester = AAIEcosystemIngester(kg)
stats = await ingester.ingest_complete_ecosystem()

# Run gap analysis
apollo = ApolloGapAnalyzer(kg)
gaps = await apollo.analyze_strategic_gaps()
```

## 📊 Dashboard Features

### 🌐 Ecosystem Overview
- Real-time 3D network visualization of all AAI components
- Interactive node exploration with detailed metadata
- Health metrics and connectivity analysis
- Component statistics and relationships

### 🔍 Gap Analysis
- **Apollo Strategic Analysis**: Capability gaps, architectural weaknesses
- **Dionysus Creative Analysis**: Innovation opportunities, paradigm disruptions
- **Integrated Heatmaps**: Visual gap identification and prioritization
- **Actionable Recommendations**: Data-driven development insights

### 🤖 Agent Matrix
- Agent capability heatmaps and specialization analysis
- Coordination network visualization
- Task assignment and workload distribution
- Performance and utilization metrics

### 📋 Task Flow
- Task status distribution and timeline visualization
- Dependency mapping and workflow analysis
- Agent-task assignment matrices
- Progress tracking and bottleneck identification

### 🔎 Search & Explore
- Natural language search across entire AAI ecosystem
- Real-time results filtering and ranking
- Relationship exploration and network traversal
- Random walk and isolated node discovery

## 🤖 MCP Integration

The system provides Claude with direct knowledge graph access through MCP tools:

### Available Tools
- `query_aai_ecosystem`: Search and explore AAI components
- `analyze_gaps`: Run Apollo-Dionysus gap analysis  
- `get_ecosystem_health`: System health metrics and statistics
- `find_relationships`: Explore component relationships
- `get_development_insights`: Strategic development recommendations

### Example Claude Queries
```
# Ecosystem exploration
"What modules are related to agent coordination?"

# Gap analysis
"Run a collaborative gap analysis and show top recommendations"

# Health monitoring  
"Show me the current health status of the AAI ecosystem"

# Relationship discovery
"Find all relationships for the Apollo agent"
```

## 📈 Real-time Monitoring

The system automatically monitors AAI directory changes:

### Watched Directories
- `AI-Intelligence/` - Brain modules and intelligence layers
- `Tasks/` - Task repository and workflow definitions
- `.claude/agents/` - Agent configurations
- `Projects/` - PRPs and project ideas
- `Documentation/` - System documentation

### Update Processing
- **Intelligent Filtering**: Ignores irrelevant files (logs, cache, etc.)
- **Batch Processing**: Groups rapid changes for efficiency
- **Automatic Graph Updates**: Real-time knowledge graph synchronization
- **Dashboard Notifications**: Live updates in visualization

## 🎯 Apollo-Dionysus Gap Analysis

### Apollo Strategic Analysis
- **Capability Gaps**: Missing functionality vs requirements
- **Architectural Gaps**: Structural weaknesses and design issues
- **Integration Gaps**: Interoperability and coordination problems
- **Priority Alignment**: Strategic focus and goal alignment analysis

### Dionysus Creative Analysis  
- **Creative Combinations**: Unexpected synthesis opportunities
- **Paradigm Disruptions**: Revolutionary approach identification
- **Innovation Catalysts**: Tools that transform multiple areas
- **Emergent Opportunities**: Possibilities from system complexity

### Collaborative Synthesis
- **Integrated Recommendations**: Strategic needs + creative solutions
- **Confidence Scoring**: 70-95% confidence levels per AAI standards
- **Priority Ranking**: Data-driven development prioritization
- **Implementation Roadmaps**: Actionable enhancement plans

## 🧪 Testing

### Run Test Suite
```bash
# Install test dependencies
pip install pytest pytest-asyncio

# Run all tests
pytest tests/ -v

# Run specific test
pytest tests/test_neo4j_connection.py -v

# Run with coverage
pytest tests/ --cov=. --cov-report=html
```

### Test Coverage
- Neo4j connection and operations
- Data ingestion and parsing
- Gap analysis algorithms
- Dashboard component rendering
- MCP server functionality

## 🔧 Configuration

### Environment Variables
```bash
# Neo4j Configuration
NEO4J_URI=bolt://localhost:7687
NEO4J_USERNAME=neo4j  
NEO4J_PASSWORD=your_password
AAI_ROOT_PATH=/path/to/AAI

# API Keys (if using MCP features)
OPENROUTER_API_KEY=your_key
SUPABASE_KEY=your_key
JINA_API_KEY=your_key

# System Settings
DASHBOARD_PORT=8501
MCP_SERVER_PORT=8052
KG_MAX_WORKERS=4
KG_CONFIDENCE_THRESHOLD=0.70
```

### Advanced Configuration
Edit `config/settings.py` for detailed system customization:
- File monitoring patterns and ignore rules
- Graph analysis parameters
- Dashboard visualization settings
- MCP server configuration

## 📚 Data Model

### Node Types
- **AAIModule**: Python modules, brain components, integrations
- **Agent**: AAI agents (Apollo, Dionysus, Zeus, etc.)
- **Task**: System tasks and TODOs from Task_Repository.md
- **Goal**: Strategic objectives and transcendence targets
- **File**: File system files and documents
- **Capability**: System capabilities and skills

### Relationship Types
- **DEPENDS_ON**: Component dependencies
- **IMPLEMENTS**: Goal/capability implementation
- **COORDINATES**: Agent coordination patterns
- **ENHANCES**: Component enhancement relationships
- **CREATES**: Creation/generation relationships
- **ASSIGNED_TO**: Task-agent assignments
- **COLLABORATES_WITH**: Agent collaboration (Apollo-Dionysus)

## 🚨 Troubleshooting

### Connection Issues
```bash
# Test Neo4j connectivity
docker ps | grep neo4j
curl -u neo4j:password http://localhost:7474/db/data/

# Check environment variables
python -c "from config.settings import config; print(config.validate_config())"
```

### Import Errors
```bash
# Verify package installation
python -c "import neo4j, graphiti, streamlit, plotly, watchdog"

# Install missing packages
pip install neo4j graphiti-core streamlit plotly python-watchdog
```

### Dashboard Not Loading
```bash
# Check Streamlit installation
streamlit --version

# Run dashboard directly
streamlit run aai_visualizer.py --server.port 8501
```

### Memory Issues
- Reduce `KG_MAX_WORKERS` in configuration
- Use `--skip-ingestion` flag for faster startup
- Monitor Neo4j memory usage and adjust container limits

## 🔮 Future Enhancements

### Planned Features
- **Temporal Analysis**: Track AAI evolution over time
- **Predictive Modeling**: Forecast development needs and gaps
- **Advanced Visualizations**: VR/AR ecosystem exploration
- **AI-Powered Insights**: ML-driven pattern recognition
- **Collaboration Tools**: Multi-user ecosystem exploration
- **Integration Expansion**: Additional external system connections

### Performance Optimization
- **Incremental Updates**: Smart differential ingestion
- **Caching Layers**: Redis integration for frequent queries
- **Query Optimization**: Advanced Neo4j query tuning
- **Parallel Processing**: Multi-threaded analysis pipelines

## 📄 License

Part of the AAI (Armstrong Artificial Intelligence) system.

## 🤝 Contributing

This system is part of the larger AAI ecosystem. Enhancements should follow AAI development standards and integrate with existing brain modules and intelligence layers.

---

**Ready to explore your AAI ecosystem in real-time! 🚀**