"""
MCP Server for AAI Knowledge Graph Integration

Model Context Protocol server providing Claude with direct access to:
- AAI ecosystem queries and exploration
- Apollo-Dionysus gap analysis results
- Real-time ecosystem statistics and health metrics
- Natural language interface to knowledge graph data
"""

import asyncio
import json
from typing import Dict, List, Any, Optional
import logging
from datetime import datetime

try:
    from mcp import Server, types
    from mcp.server import NotificationOptions
    from mcp.server.models import InitializationOptions
except ImportError:
    logging.error("MCP not available. Install with: pip install mcp")
    # Create mock classes for development
    class Server:
        def __init__(self, name): pass
    class types:
        class Tool: pass

from .neo4j_connector import AAIKnowledgeGraph
from .gap_analyzer import ApolloGapAnalyzer, DionysusGapAnalyzer, CollaborativeGapSynthesizer
from .config.settings import config

logger = logging.getLogger(__name__)

class AAIKnowledgeGraphMCP:
    """
    MCP Server for AAI Knowledge Graph integration with Claude.
    
    Provides tools:
    - query_aai_ecosystem: Search and explore AAI components
    - analyze_gaps: Run Apollo-Dionysus gap analysis
    - get_ecosystem_health: Get system health metrics
    - find_relationships: Explore component relationships
    - get_development_insights: Strategic development recommendations
    """
    
    def __init__(self, knowledge_graph: AAIKnowledgeGraph):
        self.kg = knowledge_graph
        self.apollo = ApolloGapAnalyzer(knowledge_graph)
        self.dionysus = DionysusGapAnalyzer(knowledge_graph)
        self.synthesizer = CollaborativeGapSynthesizer(self.apollo, self.dionysus)
        
        # Initialize MCP server
        self.server = Server(config.MCP_SERVER_NAME)
        self._register_tools()
    
    def _register_tools(self):
        """Register MCP tools for Claude integration"""
        
        @self.server.list_tools()
        async def handle_list_tools() -> list[types.Tool]:
            """List available tools for Claude"""
            return [
                types.Tool(
                    name="query_aai_ecosystem",
                    description="Search and query the AAI ecosystem knowledge graph",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "query": {
                                "type": "string",
                                "description": "Search term or natural language query"
                            },
                            "node_types": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "Filter by node types: AAIModule, Agent, Task, PRP, Idea"
                            },
                            "limit": {
                                "type": "number",
                                "description": "Maximum number of results (default: 10)"
                            }
                        },
                        "required": ["query"]
                    }
                ),
                types.Tool(
                    name="analyze_gaps",
                    description="Run Apollo-Dionysus collaborative gap analysis",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "analysis_type": {
                                "type": "string",
                                "enum": ["apollo", "dionysus", "collaborative"],
                                "description": "Type of gap analysis to run"
                            },
                            "focus_area": {
                                "type": "string",
                                "description": "Optional focus area for analysis"
                            }
                        },
                        "required": ["analysis_type"]
                    }
                ),
                types.Tool(
                    name="get_ecosystem_health",
                    description="Get AAI ecosystem health metrics and statistics",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "include_details": {
                                "type": "boolean",
                                "description": "Include detailed health breakdown"
                            }
                        }
                    }
                ),
                types.Tool(
                    name="find_relationships",
                    description="Explore relationships between AAI components",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "component_id": {
                                "type": "string",
                                "description": "ID or name of component to explore"
                            },
                            "relationship_types": {
                                "type": "array",
                                "items": {"type": "string"},
                                "description": "Filter by relationship types"
                            },
                            "depth": {
                                "type": "number",
                                "description": "Relationship traversal depth (default: 2)"
                            }
                        },
                        "required": ["component_id"]
                    }
                ),
                types.Tool(
                    name="get_development_insights",
                    description="Get strategic development insights and recommendations",
                    inputSchema={
                        "type": "object",
                        "properties": {
                            "focus_area": {
                                "type": "string",
                                "description": "Focus area: agents, modules, tasks, integration"
                            },
                            "priority_filter": {
                                "type": "string",
                                "enum": ["high", "medium", "low", "all"],
                                "description": "Priority level filter"
                            }
                        }
                    }
                )
            ]
        
        @self.server.call_tool()
        async def handle_call_tool(name: str, arguments: dict) -> list[types.TextContent]:
            """Handle tool calls from Claude"""
            try:
                if name == "query_aai_ecosystem":
                    return await self._handle_ecosystem_query(arguments)
                elif name == "analyze_gaps":
                    return await self._handle_gap_analysis(arguments)
                elif name == "get_ecosystem_health":
                    return await self._handle_ecosystem_health(arguments)
                elif name == "find_relationships":
                    return await self._handle_find_relationships(arguments)
                elif name == "get_development_insights":
                    return await self._handle_development_insights(arguments)
                else:
                    return [types.TextContent(
                        type="text",
                        text=f"Unknown tool: {name}"
                    )]
                    
            except Exception as e:
                logger.error(f"Tool call error: {e}")
                return [types.TextContent(
                    type="text",
                    text=f"Error executing {name}: {str(e)}"
                )]
    
    async def _handle_ecosystem_query(self, args: Dict[str, Any]) -> list[types.TextContent]:
        """Handle ecosystem query tool"""
        query = args.get("query", "")
        node_types = args.get("node_types", [])
        limit = args.get("limit", 10)
        
        if not query:
            return [types.TextContent(
                type="text",
                text="Error: Query parameter is required"
            )]
        
        try:
            # Search the ecosystem
            results = await self.kg.search_ecosystem(query, node_types)
            
            if not results:
                return [types.TextContent(
                    type="text",
                    text=f"No results found for query: '{query}'"
                )]
            
            # Limit results
            limited_results = results[:limit]
            
            # Format response
            response_text = f"AAI Ecosystem Query Results for '{query}':\n\n"
            response_text += f"Found {len(results)} total results (showing {len(limited_results)}):\n\n"
            
            for i, result in enumerate(limited_results, 1):
                response_text += f"{i}. **{result['name']}** ({', '.join(result['node_type'])})\n"
                response_text += f"   - Description: {result.get('description', 'N/A')[:100]}...\n"
                response_text += f"   - Relevance Score: {result['relevance_score']:.2f}\n"
                response_text += f"   - ID: {result['id']}\n\n"
            
            return [types.TextContent(type="text", text=response_text)]
            
        except Exception as e:
            return [types.TextContent(
                type="text",
                text=f"Error querying ecosystem: {str(e)}"
            )]
    
    async def _handle_gap_analysis(self, args: Dict[str, Any]) -> list[types.TextContent]:
        """Handle gap analysis tool"""
        analysis_type = args.get("analysis_type", "collaborative")
        focus_area = args.get("focus_area", "")
        
        try:
            if analysis_type == "apollo":
                # Apollo strategic analysis
                analysis = await self.apollo.analyze_strategic_gaps()
                response_text = self._format_apollo_analysis(analysis, focus_area)
                
            elif analysis_type == "dionysus":
                # Dionysus creative analysis
                analysis = await self.dionysus.analyze_innovation_opportunities()
                response_text = self._format_dionysus_analysis(analysis, focus_area)
                
            else:  # collaborative
                # Combined analysis
                synthesis = await self.synthesizer.synthesize_gap_analysis()
                response_text = self._format_collaborative_analysis(synthesis, focus_area)
            
            return [types.TextContent(type="text", text=response_text)]
            
        except Exception as e:
            return [types.TextContent(
                type="text",
                text=f"Error running gap analysis: {str(e)}"
            )]
    
    async def _handle_ecosystem_health(self, args: Dict[str, Any]) -> list[types.TextContent]:
        """Handle ecosystem health tool"""
        include_details = args.get("include_details", False)
        
        try:
            # Get ecosystem overview
            overview = await self.kg.get_ecosystem_overview()
            
            response_text = "🧠 AAI Ecosystem Health Report\n\n"
            response_text += f"📊 **Overview Statistics:**\n"
            response_text += f"- Modules: {overview.get('modules', 0)}\n"
            response_text += f"- Agents: {overview.get('agents', 0)}\n"
            response_text += f"- Tasks: {overview.get('tasks', 0)}\n"
            response_text += f"- Relationships: {overview.get('relationships', 0)}\n"
            response_text += f"- Active Tasks: {overview.get('active_tasks', 0)}\n\n"
            
            # Calculate health metrics
            total_components = overview.get('modules', 0) + overview.get('agents', 0)
            relationships = overview.get('relationships', 0)
            
            if total_components > 0:
                connectivity = relationships / total_components
                health_score = min(connectivity / 3.0, 1.0)  # Target: 3 connections per component
                
                response_text += f"💚 **Health Metrics:**\n"
                response_text += f"- Connectivity Ratio: {connectivity:.2f}\n"
                response_text += f"- Overall Health: {health_score:.1%}\n"
                
                if health_score >= 0.8:
                    response_text += "- Status: ✅ Excellent\n"
                elif health_score >= 0.6:
                    response_text += "- Status: ⚠️ Good\n"
                else:
                    response_text += "- Status: 🔴 Needs Attention\n"
            
            if include_details:
                response_text += f"\n🎯 **Agent Specializations:**\n"
                specializations = overview.get('agent_specializations', [])
                for spec in specializations[:5]:
                    response_text += f"- {spec.get('specialization', 'Unknown')}: {spec.get('count', 0)} agents\n"
            
            return [types.TextContent(type="text", text=response_text)]
            
        except Exception as e:
            return [types.TextContent(
                type="text",
                text=f"Error getting ecosystem health: {str(e)}"
            )]
    
    async def _handle_find_relationships(self, args: Dict[str, Any]) -> list[types.TextContent]:
        """Handle find relationships tool"""
        component_id = args.get("component_id", "")
        relationship_types = args.get("relationship_types", [])
        depth = args.get("depth", 2)
        
        if not component_id:
            return [types.TextContent(
                type="text",
                text="Error: component_id parameter is required"
            )]
        
        try:
            # Find relationships
            relationships = await self.kg.find_node_relationships(component_id, relationship_types)
            
            if not relationships:
                return [types.TextContent(
                    type="text",
                    text=f"No relationships found for component: {component_id}"
                )]
            
            response_text = f"🔗 Relationships for '{component_id}':\n\n"
            response_text += f"Found {len(relationships)} relationships:\n\n"
            
            for i, rel in enumerate(relationships, 1):
                response_text += f"{i}. {rel['source_name']} --[{rel['relationship_type']}]--> {rel['target_name']}\n"
                if rel.get('confidence'):
                    response_text += f"   - Confidence: {rel['confidence']:.2f}\n"
                if rel.get('created_at'):
                    response_text += f"   - Created: {rel['created_at']}\n"
                response_text += "\n"
            
            return [types.TextContent(type="text", text=response_text)]
            
        except Exception as e:
            return [types.TextContent(
                type="text",
                text=f"Error finding relationships: {str(e)}"
            )]
    
    async def _handle_development_insights(self, args: Dict[str, Any]) -> list[types.TextContent]:
        """Handle development insights tool"""
        focus_area = args.get("focus_area", "")
        priority_filter = args.get("priority_filter", "all")
        
        try:
            # Get gap analysis for insights
            apollo_gaps = await self.apollo.analyze_strategic_gaps()
            dionysus_innovations = await self.dionysus.analyze_innovation_opportunities()
            
            response_text = "🚀 AAI Development Insights\n\n"
            
            # Strategic insights from Apollo
            capability_gaps = apollo_gaps.get("capability_gaps", [])
            if capability_gaps:
                response_text += "🏛️ **Strategic Recommendations (Apollo):**\n"
                for gap in capability_gaps[:3]:
                    if priority_filter == "all" or gap.get("strategic_priority", "").lower() == priority_filter:
                        response_text += f"- **{gap['type'].replace('_', ' ').title()}**: {gap['description']}\n"
                        response_text += f"  - Action: {gap['recommended_action']}\n"
                        response_text += f"  - Priority: {gap.get('strategic_priority', 'medium').upper()}\n\n"
            
            # Innovation insights from Dionysus  
            creative_combos = dionysus_innovations.get("creative_combinations", [])
            if creative_combos:
                response_text += "🍷 **Innovation Opportunities (Dionysus):**\n"
                for combo in creative_combos[:3]:
                    response_text += f"- **{combo['type'].replace('_', ' ').title()}**: {combo['description']}\n"
                    response_text += f"  - Outcome: {combo['creative_outcome']}\n"
                    response_text += f"  - Action: {combo['recommended_action']}\n\n"
            
            # Overall confidence
            apollo_conf = apollo_gaps.get("confidence_score", 0.0)
            dionysus_conf = dionysus_innovations.get("creativity_score", 0.0)
            
            response_text += f"📊 **Analysis Confidence:**\n"
            response_text += f"- Strategic Analysis: {apollo_conf:.1%}\n"
            response_text += f"- Creative Analysis: {dionysus_conf:.1%}\n"
            
            return [types.TextContent(type="text", text=response_text)]
            
        except Exception as e:
            return [types.TextContent(
                type="text",
                text=f"Error generating development insights: {str(e)}"
            )]
    
    def _format_apollo_analysis(self, analysis: Dict[str, Any], focus_area: str = "") -> str:
        """Format Apollo strategic analysis for display"""
        response = "🏛️ Apollo Strategic Gap Analysis\n\n"
        response += f"Analysis Confidence: {analysis.get('confidence_score', 0.0):.1%}\n\n"
        
        # Capability gaps
        capability_gaps = analysis.get("capability_gaps", [])
        if capability_gaps:
            response += "**Capability Gaps:**\n"
            for gap in capability_gaps[:5]:
                response += f"- {gap['description']} (Impact: {gap['impact']})\n"
            response += "\n"
        
        # Architectural gaps
        arch_gaps = analysis.get("architectural_gaps", [])
        if arch_gaps:
            response += "**Architectural Gaps:**\n"
            for gap in arch_gaps[:3]:
                response += f"- {gap['description']} (Priority: {gap.get('strategic_priority', 'medium')})\n"
            response += "\n"
        
        return response
    
    def _format_dionysus_analysis(self, analysis: Dict[str, Any], focus_area: str = "") -> str:
        """Format Dionysus creative analysis for display"""
        response = "🍷 Dionysus Creative Innovation Analysis\n\n"
        response += f"Creativity Score: {analysis.get('creativity_score', 0.0):.1%}\n\n"
        
        # Creative combinations
        combos = analysis.get("creative_combinations", [])
        if combos:
            response += "**Creative Combinations:**\n"
            for combo in combos[:3]:
                response += f"- {combo['description']}\n"
                response += f"  → {combo['creative_outcome']}\n"
            response += "\n"
        
        # Innovation catalysts
        catalysts = analysis.get("innovation_catalysts", [])
        if catalysts:
            response += "**Innovation Catalysts:**\n"
            for catalyst in catalysts[:3]:
                response += f"- {catalyst['description']}\n"
                response += f"  → {catalyst['creative_outcome']}\n"
            response += "\n"
        
        return response
    
    def _format_collaborative_analysis(self, synthesis: Dict[str, Any], focus_area: str = "") -> str:
        """Format collaborative analysis for display"""
        response = "🎭 Apollo-Dionysus Collaborative Analysis\n\n"
        
        apollo = synthesis.get("apollo_gaps", {})
        dionysus = synthesis.get("dionysus_innovations", {})
        
        response += f"Strategic Confidence: {apollo.get('confidence_score', 0.0):.1%}\n"
        response += f"Creative Score: {dionysus.get('creativity_score', 0.0):.1%}\n"
        response += f"Synthesis Confidence: {synthesis.get('synthesis_confidence', 0.0):.1%}\n\n"
        
        # Collaborative recommendations
        recommendations = synthesis.get("collaborative_recommendations", [])
        if recommendations:
            response += "**Collaborative Recommendations:**\n"
            for rec in recommendations:
                response += f"- **{rec['title']}**: {rec['description']}\n"
                response += f"  Priority: {rec['priority']}\n\n"
        
        return response
    
    async def run_server(self, host: str = "localhost", port: int = None):
        """Run the MCP server"""
        if port is None:
            port = config.MCP_SERVER_PORT
        
        try:
            logger.info(f"Starting AAI Knowledge Graph MCP server on {host}:{port}")
            await self.server.run(host=host, port=port)
        except Exception as e:
            logger.error(f"MCP server error: {e}")
            raise


async def start_mcp_server(knowledge_graph: AAIKnowledgeGraph) -> AAIKnowledgeGraphMCP:
    """Start MCP server for AAI Knowledge Graph"""
    mcp_server = AAIKnowledgeGraphMCP(knowledge_graph)
    
    # Start server in background
    asyncio.create_task(mcp_server.run_server())
    
    logger.info("AAI Knowledge Graph MCP server started")
    return mcp_server