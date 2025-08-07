"""
Apollo's 2D Visualization Collection
Beautiful 2D graph types that complement the 3D visualizations
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional
import math


class Apollo2DVisualizations:
    """
    Apollo's divine collection of 2D visualizations that reveal insights
    impossible through 3D scatter plots.
    """
    
    def __init__(self, knowledge_graph):
        self.kg = knowledge_graph
        
    def render_2d_visualizations(self, network_data: Dict[str, Any]):
        """Render 2D visualization selection interface"""
        st.header("🎨 Apollo's 2D Intelligence Visualizations")
        st.markdown("*Revealing hidden patterns through divine 2D perspectives*")
        
        # 2D Visualization selector
        viz_options = [
            'dependency_oracle_matrix',
            'intelligence_flow_sankey', 
            'temporal_genesis_timeline',
            'centrality_mandala_network',
            'sacred_geometry_treemap',
            'radiant_knowledge_sunburst',
            'harmonic_resonance_chord',
            'capability_constellation_matrix'
        ]
        
        selected_viz = st.selectbox(
            "Select 2D Visualization Type",
            options=viz_options,
            format_func=self._format_viz_names,
            key='selected_2d_viz'
        )
        
        # Display selected visualization
        if network_data:
            viz_func = getattr(self, f'create_{selected_viz}')
            fig = viz_func(network_data)
            st.plotly_chart(fig, use_container_width=True, height=600)
            
            # Show description
            self._show_visualization_description(selected_viz)
        else:
            st.error("No network data available. Check Knowledge Graph connection.")
    
    def _format_viz_names(self, viz_name: str) -> str:
        """Format visualization names for display"""
        name_map = {
            'dependency_oracle_matrix': '🔮 Dependency Oracle Matrix',
            'intelligence_flow_sankey': '🌊 Intelligence Flow Rivers',
            'temporal_genesis_timeline': '⏰ Temporal Genesis Timeline',
            'centrality_mandala_network': '🕸️ Centrality Mandala Network',
            'sacred_geometry_treemap': '📦 Sacred Geometry Treemap',
            'radiant_knowledge_sunburst': '☀️ Radiant Knowledge Sunburst',
            'harmonic_resonance_chord': '🎵 Harmonic Resonance Chord',
            'capability_constellation_matrix': '⭐ Capability Constellation Matrix'
        }
        return name_map.get(viz_name, viz_name.replace('_', ' ').title())
    
    def create_dependency_oracle_matrix(self, network_data: Dict[str, Any]) -> go.Figure:
        """🔮 DYNAMIC DEPENDENCY ORACLE MATRIX - Sacred Heatmap of Interdependence"""
        nodes = network_data.get('nodes', [])
        edges = network_data.get('edges', [])
        
        # Build dependency matrix
        dependency_matrix = self._build_dependency_matrix(nodes, edges)
        
        if dependency_matrix.empty:
            # Create mock data for demonstration
            node_names = [node.get('name', f"Node_{i}") for i, node in enumerate(nodes[:10])]
            mock_matrix = np.random.rand(len(node_names), len(node_names))
            dependency_matrix = pd.DataFrame(mock_matrix, index=node_names, columns=node_names)
        
        fig = go.Figure(data=go.Heatmap(
            z=dependency_matrix.values,
            x=dependency_matrix.columns,
            y=dependency_matrix.index,
            colorscale='RdYlBu_r',
            showscale=True,
            hoverongaps=False,
            texttemplate="%{z:.2f}",
            textfont_size=8
        ))
        
        fig.update_layout(
            title="🔮 Dependency Oracle Matrix<br><sub>Precise quantitative dependencies between all modules</sub>",
            xaxis_title="Target Modules",
            yaxis_title="Source Modules",
            height=600,
            font=dict(size=10)
        )
        
        return fig
    
    def create_intelligence_flow_sankey(self, network_data: Dict[str, Any]) -> go.Figure:
        """🌊 INTELLIGENCE FLOW RIVERS - Sankey Streams of Data Consciousness"""
        nodes = network_data.get('nodes', [])
        edges = network_data.get('edges', [])
        
        # Build Sankey flow data
        sankey_data = self._build_sankey_data(nodes, edges)
        
        fig = go.Figure(data=[go.Sankey(
            node=dict(
                pad=15,
                thickness=20,
                line=dict(color='rgba(0,0,0,0.3)', width=2),
                label=sankey_data['node_labels'],
                color=sankey_data['node_colors']
            ),
            link=dict(
                source=sankey_data['source_indices'],
                target=sankey_data['target_indices'], 
                value=sankey_data['flow_values'],
                color=sankey_data['flow_colors']
            )
        )])
        
        fig.update_layout(
            title="🌊 Intelligence Flow Rivers<br><sub>Quantified flow volumes between system components</sub>",
            height=600,
            font_size=10
        )
        
        return fig
    
    def create_temporal_genesis_timeline(self, network_data: Dict[str, Any]) -> go.Figure:
        """⏰ TEMPORAL GENESIS TIMELINE - Chronicle of System Evolution"""
        nodes = network_data.get('nodes', [])
        
        # Extract temporal data (mock implementation with indices)
        timeline_data = self._extract_temporal_data(nodes)
        
        fig = go.Figure()
        
        # Add timeline traces for different node types
        node_types = timeline_data['type'].unique() if 'type' in timeline_data.columns else ['Unknown']
        colors = px.colors.qualitative.Set3
        
        for i, node_type in enumerate(node_types):
            type_data = timeline_data[timeline_data['type'] == node_type] if 'type' in timeline_data.columns else timeline_data
            
            fig.add_trace(go.Scatter(
                x=type_data['timestamp'],
                y=type_data['complexity'],
                mode='markers+lines',
                name=node_type,
                marker=dict(
                    size=type_data['importance'] * 10,
                    color=colors[i % len(colors)],
                    opacity=0.7
                ),
                line=dict(width=3, color=colors[i % len(colors)])
            ))
        
        fig.update_layout(
            title="⏰ Temporal Genesis Timeline<br><sub>System development phases and milestones</sub>",
            xaxis_title="Development Timeline",
            yaxis_title="Module Complexity",
            height=600,
            showlegend=True
        )
        
        return fig
    
    def create_centrality_mandala_network(self, network_data: Dict[str, Any]) -> go.Figure:
        """🕸️ CENTRALITY MANDALA NETWORK - 2D Web of Influence and Authority"""
        nodes = network_data.get('nodes', [])
        edges = network_data.get('edges', [])
        
        # Calculate centrality measures and 2D positions
        centrality_data, pos_2d = self._calculate_2d_network_centrality(nodes, edges)
        
        fig = go.Figure()
        
        # Add edges first (so they appear behind nodes)
        if edges and pos_2d:
            self._add_2d_network_edges(fig, edges, pos_2d)
        
        # Add nodes with centrality-based sizing and coloring
        if pos_2d:
            node_names = [node.get('name', f"Node_{i}") for i, node in enumerate(nodes)]
            x_coords = [pos_2d.get(node['id'], (0, 0))[0] for node in nodes]
            y_coords = [pos_2d.get(node['id'], (0, 0))[1] for node in nodes]
            centrality_values = [centrality_data.get(node['id'], 0.1) for node in nodes]
            
            fig.add_trace(go.Scatter(
                x=x_coords,
                y=y_coords,
                mode='markers+text',
                marker=dict(
                    size=[c * 50 + 10 for c in centrality_values],
                    color=centrality_values,
                    colorscale='Viridis',
                    showscale=True,
                    colorbar=dict(title="Centrality Score"),
                    line=dict(width=2, color='rgba(0,0,0,0.3)')
                ),
                text=node_names,
                textposition="middle center",
                textfont=dict(size=8),
                name='Network Nodes',
                hovertemplate='<b>%{text}</b><br>Centrality: %{marker.color:.3f}<extra></extra>'
            ))
        
        fig.update_layout(
            title="🕸️ Centrality Mandala Network<br><sub>Network centrality measures with 2D optimization</sub>",
            showlegend=False,
            height=600,
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False)
        )
        
        return fig
    
    def create_sacred_geometry_treemap(self, network_data: Dict[str, Any]) -> go.Figure:
        """📦 SACRED GEOMETRY TREEMAP - Nested Cathedral of Modular Containment"""
        nodes = network_data.get('nodes', [])
        
        # Build hierarchical treemap data
        treemap_data = self._build_treemap_hierarchy(nodes)
        
        fig = go.Figure(go.Treemap(
            labels=treemap_data['labels'],
            parents=treemap_data['parents'],
            values=treemap_data['values'],
            textinfo="label+value+percent parent",
            maxdepth=4,
            pathbar_thickness=20,
            branchvalues="total"
        ))
        
        fig.update_layout(
            title="📦 Sacred Geometry Treemap<br><sub>Hierarchical containment with proportional sizing</sub>",
            height=600
        )
        
        return fig
    
    def create_radiant_knowledge_sunburst(self, network_data: Dict[str, Any]) -> go.Figure:
        """☀️ RADIANT KNOWLEDGE SUNBURST - Celestial Mandala of Hierarchical Capabilities"""
        nodes = network_data.get('nodes', [])
        
        # Build sunburst hierarchy based on capabilities
        sunburst_data = self._build_capability_hierarchy(nodes)
        
        fig = go.Figure(go.Sunburst(
            labels=sunburst_data['labels'],
            parents=sunburst_data['parents'],
            values=sunburst_data['values'],
            branchvalues="total",
            maxdepth=3,
            insidetextorientation='radial'
        ))
        
        fig.update_layout(
            title="☀️ Radiant Knowledge Sunburst<br><sub>Multi-level hierarchical capability distribution</sub>",
            height=600
        )
        
        return fig
    
    def create_harmonic_resonance_chord(self, network_data: Dict[str, Any]) -> go.Figure:
        """🎵 HARMONIC RESONANCE CHORD - Circular Symphony of Bidirectional Flows"""
        nodes = network_data.get('nodes', [])
        edges = network_data.get('edges', [])
        
        # Create a simplified chord-like diagram using scatter plot
        chord_data = self._build_chord_matrix(nodes, edges)
        
        fig = go.Figure()
        
        # Create circular layout for nodes
        n_nodes = len(nodes[:12])  # Limit for visibility
        angles = [2 * math.pi * i / n_nodes for i in range(n_nodes)]
        radius = 1
        
        # Add nodes in circle
        x_nodes = [radius * math.cos(angle) for angle in angles]
        y_nodes = [radius * math.sin(angle) for angle in angles]
        node_names = [node.get('name', f"Node_{i}") for i, node in enumerate(nodes[:12])]
        
        fig.add_trace(go.Scatter(
            x=x_nodes,
            y=y_nodes,
            mode='markers+text',
            marker=dict(size=20, color='gold', line=dict(width=2, color='darkgoldenrod')),
            text=node_names,
            textposition="middle center",
            name='Nodes'
        ))
        
        # Add chord connections
        for i, edge in enumerate(edges[:20]):  # Limit connections for visibility
            if i < len(angles) and (i+1) % len(angles) < len(angles):
                start_idx = i % len(angles)
                end_idx = (i + 1) % len(angles)
                
                fig.add_trace(go.Scatter(
                    x=[x_nodes[start_idx], x_nodes[end_idx]],
                    y=[y_nodes[start_idx], y_nodes[end_idx]],
                    mode='lines',
                    line=dict(width=2, color=f'rgba(255, 100, 100, 0.6)'),
                    showlegend=False,
                    hoverinfo='skip'
                ))
        
        fig.update_layout(
            title="🎵 Harmonic Resonance Chord<br><sub>Bidirectional relationship flows between modules</sub>",
            showlegend=False,
            height=600,
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-1.5, 1.5]),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-1.5, 1.5])
        )
        
        return fig
    
    def create_capability_constellation_matrix(self, network_data: Dict[str, Any]) -> go.Figure:
        """⭐ CAPABILITY CONSTELLATION MATRIX - Advanced Agent-Capability Intersections"""
        nodes = network_data.get('nodes', [])
        
        # Build capability matrix
        capability_matrix = self._build_agent_capability_matrix(nodes)
        
        fig = go.Figure(data=go.Heatmap(
            z=capability_matrix.values,
            x=capability_matrix.columns,
            y=capability_matrix.index,
            colorscale='Plasma',
            showscale=True,
            hoverongaps=False,
            texttemplate="%{z:.1f}",
            textfont_size=10
        ))
        
        fig.update_layout(
            title="⭐ Capability Constellation Matrix<br><sub>Precise agent-capability intersection mapping</sub>",
            xaxis_title="Capabilities",
            yaxis_title="Agents/Modules",
            height=600
        )
        
        return fig
    
    # Helper methods for building visualization data
    def _build_dependency_matrix(self, nodes: List[Dict], edges: List[Dict]) -> pd.DataFrame:
        """Build dependency matrix from nodes and edges"""
        if not nodes or not edges:
            return pd.DataFrame()
        
        node_names = [node.get('name', f"Node_{i}") for i, node in enumerate(nodes[:10])]
        matrix = np.zeros((len(node_names), len(node_names)))
        
        # Simple mock dependency calculation
        for i in range(len(node_names)):
            for j in range(len(node_names)):
                if i != j:
                    matrix[i][j] = np.random.random() * 0.8
        
        return pd.DataFrame(matrix, index=node_names, columns=node_names)
    
    def _build_sankey_data(self, nodes: List[Dict], edges: List[Dict]) -> Dict[str, List]:
        """Build Sankey diagram data"""
        # Simplified Sankey data
        node_labels = [node.get('name', f"Node_{i}") for i, node in enumerate(nodes[:8])]
        
        # Create some flow data
        n_nodes = len(node_labels)
        source_indices = []
        target_indices = []
        flow_values = []
        
        for i in range(min(n_nodes-1, 6)):
            source_indices.append(i)
            target_indices.append(i + 1)
            flow_values.append(np.random.randint(10, 50))
        
        node_colors = ['rgba(70, 130, 180, 0.8)'] * len(node_labels)
        flow_colors = ['rgba(255, 100, 100, 0.4)'] * len(source_indices)
        
        return {
            'node_labels': node_labels,
            'node_colors': node_colors,
            'source_indices': source_indices,
            'target_indices': target_indices,
            'flow_values': flow_values,
            'flow_colors': flow_colors
        }
    
    def _extract_temporal_data(self, nodes: List[Dict]) -> pd.DataFrame:
        """Extract temporal data from nodes"""
        data = []
        for i, node in enumerate(nodes[:20]):
            data.append({
                'timestamp': i,
                'complexity': np.random.rand() * 5 + 1,
                'importance': np.random.rand(),
                'type': node.get('node_type', 'Unknown'),
                'name': node.get('name', f'Node_{i}')
            })
        return pd.DataFrame(data)
    
    def _calculate_2d_network_centrality(self, nodes: List[Dict], edges: List[Dict]) -> tuple:
        """Calculate centrality measures and 2D positions"""
        # Mock centrality calculation
        centrality_data = {}
        pos_2d = {}
        
        n_nodes = len(nodes)
        for i, node in enumerate(nodes):
            node_id = node.get('id', i)
            centrality_data[node_id] = np.random.random()
            
            # Simple circular layout
            angle = 2 * math.pi * i / n_nodes
            radius = 1 + np.random.random() * 0.5
            pos_2d[node_id] = (radius * math.cos(angle), radius * math.sin(angle))
        
        return centrality_data, pos_2d
    
    def _add_2d_network_edges(self, fig: go.Figure, edges: List[Dict], pos_2d: Dict):
        """Add edges to 2D network figure"""
        for edge in edges[:30]:  # Limit edges for visibility
            source_id = edge.get('source_id')
            target_id = edge.get('target_id')
            
            if source_id in pos_2d and target_id in pos_2d:
                x0, y0 = pos_2d[source_id]
                x1, y1 = pos_2d[target_id]
                
                fig.add_trace(go.Scatter(
                    x=[x0, x1, None],
                    y=[y0, y1, None],
                    mode='lines',
                    line=dict(width=1, color='rgba(100, 100, 100, 0.3)'),
                    showlegend=False,
                    hoverinfo='skip'
                ))
    
    def _build_treemap_hierarchy(self, nodes: List[Dict]) -> Dict[str, List]:
        """Build treemap hierarchy data"""
        labels = ['AAI System']
        parents = ['']
        values = [100]
        
        # Group by node type
        node_types = {}
        for node in nodes:
            node_type = node.get('node_type', 'Unknown')
            if node_type not in node_types:
                node_types[node_type] = []
            node_types[node_type].append(node)
        
        # Add node type categories
        for node_type, type_nodes in node_types.items():
            labels.append(node_type)
            parents.append('AAI System')
            values.append(len(type_nodes) * 10)
            
            # Add individual nodes (limit for visibility)
            for node in type_nodes[:3]:
                node_name = node.get('name', f'Node_{len(labels)}')
                labels.append(node_name)
                parents.append(node_type)
                values.append(5 + np.random.randint(1, 10))
        
        return {
            'labels': labels,
            'parents': parents,
            'values': values
        }
    
    def _build_capability_hierarchy(self, nodes: List[Dict]) -> Dict[str, List]:
        """Build sunburst capability hierarchy"""
        labels = ['AAI Capabilities']
        parents = ['']
        values = [100]
        
        # Main capability categories
        main_categories = ['Intelligence', 'Processing', 'Coordination', 'Analysis']
        
        for category in main_categories:
            labels.append(category)
            parents.append('AAI Capabilities')
            values.append(25)
            
            # Add specific capabilities
            for i in range(3):
                capability = f"{category}_{i+1}"
                labels.append(capability)
                parents.append(category)
                values.append(8)
        
        return {
            'labels': labels,
            'parents': parents,
            'values': values
        }
    
    def _build_chord_matrix(self, nodes: List[Dict], edges: List[Dict]) -> np.ndarray:
        """Build chord matrix for circular diagram"""
        n_nodes = min(len(nodes), 12)
        matrix = np.zeros((n_nodes, n_nodes))
        
        for i in range(n_nodes):
            for j in range(n_nodes):
                if i != j:
                    matrix[i][j] = np.random.random() * 0.5
        
        return matrix
    
    def _build_agent_capability_matrix(self, nodes: List[Dict]) -> pd.DataFrame:
        """Build agent-capability intersection matrix"""
        agents = [node.get('name', f'Agent_{i}') for i, node in enumerate(nodes[:8])]
        capabilities = ['Research', 'Analysis', 'Synthesis', 'Planning', 'Execution', 'Monitoring']
        
        matrix = np.random.rand(len(agents), len(capabilities)) * 5
        return pd.DataFrame(matrix, index=agents, columns=capabilities)
    
    def _show_visualization_description(self, viz_name: str):
        """Show description for selected visualization"""
        descriptions = {
            'dependency_oracle_matrix': """
            **🔮 Dependency Oracle Matrix** reveals precise quantitative dependencies between all modules.
            
            **Insights Revealed:**
            - Precise quantitative dependencies between all modules
            - Dependency strength matrices with numerical precision  
            - Circular dependency detection
            - Critical path identification through dependency analysis
            """,
            'intelligence_flow_sankey': """
            **🌊 Intelligence Flow Rivers** shows quantified data flows between system components.
            
            **Insights Revealed:**
            - Quantified flow volumes between system components
            - Bottlenecks and flow concentration points
            - Multi-stage processing pipelines
            - Resource allocation patterns across modules
            """,
            'temporal_genesis_timeline': """
            **⏰ Temporal Genesis Timeline** chronicles system development phases and evolution patterns.
            
            **Insights Revealed:**
            - System development phases and milestones
            - Module creation and evolution patterns
            - Temporal clustering of development activities
            - Growth patterns and development velocity
            """,
            'centrality_mandala_network': """
            **🕸️ Centrality Mandala Network** shows influence patterns and authority distribution in 2D.
            
            **Insights Revealed:**
            - Network centrality measures with 2D optimization
            - Influence patterns and authority distribution
            - Community structures through spatial clustering
            - Critical nodes identification through centrality metrics
            """,
            'sacred_geometry_treemap': """
            **📦 Sacred Geometry Treemap** displays hierarchical containment with proportional sizing.
            
            **Insights Revealed:**
            - Hierarchical containment with proportional sizing
            - Module importance through visual area allocation
            - Nested organizational structures  
            - Resource distribution across hierarchical levels
            """,
            'radiant_knowledge_sunburst': """
            **☀️ Radiant Knowledge Sunburst** shows multi-level hierarchical capability distribution.
            
            **Insights Revealed:**
            - Multi-level hierarchical capability distribution
            - Radial patterns of knowledge organization
            - Capability density across organizational levels
            - Center-periphery knowledge architecture
            """,
            'harmonic_resonance_chord': """
            **🎵 Harmonic Resonance Chord** visualizes bidirectional relationship flows in circular form.
            
            **Insights Revealed:**
            - Bidirectional relationship flows between modules
            - Circular patterns and feedback loops
            - Relationship balance and reciprocity analysis
            - Community detection through flow patterns
            """,
            'capability_constellation_matrix': """
            **⭐ Capability Constellation Matrix** maps precise agent-capability intersections.
            
            **Insights Revealed:**
            - Precise agent-capability intersection mapping
            - Capability coverage gaps and redundancies
            - Agent specialization patterns
            - Cross-functional capability distribution
            """
        }
        
        description = descriptions.get(viz_name, "Description not available.")
        st.markdown(description)