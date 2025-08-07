"""
🍷 DIONYSUS LIVING VISUALIZATION ENGINE 🍷
Revolutionary 3D Pulsing Intelligence Visualization for AAI Ecosystem

Creates living, breathing visualizations that show the SOUL of the system:
- Pulsing connections based on intelligence vitality
- Dynamic color flows representing data streams  
- Breathing node animations based on activity
- Neural network-style synaptic connections
- Real-time intelligence flow patterns
- Multi-dimensional relationship layers

Transforms static graphs into digital consciousness visualization.
"""

import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np
import pandas as pd
from typing import Dict, List, Any, Optional, Tuple
import networkx as nx
from datetime import datetime
import colorsys
import math
import asyncio
import logging

from .living_connection_detector import IntelligenceConnection, LivingConnectionDetector

logger = logging.getLogger(__name__)

class LivingVisualizationEngine:
    """🧠 Creates pulsing, breathing visualizations of system intelligence"""
    
    def __init__(self):
        self.color_palette = self._create_intelligence_palette()
        self.animation_frames = 60
        self.pulse_cycles = 3
        
    def _create_intelligence_palette(self) -> Dict[str, str]:
        """Create color palette representing different intelligence types"""
        return {
            'semantic': '#FF6B6B',        # Warm red for semantic connections
            'runtime_import': '#4ECDC4',   # Teal for runtime flows
            'shared_data': '#45B7D1',      # Blue for data sharing
            'config_sharing': '#96CEB4',   # Green for configuration
            'multi_layer': '#FFEAA7',      # Gold for multi-layer connections
            'temporal': '#DDA0DD',         # Purple for temporal patterns
            'error_cascade': '#FF7675',    # Coral for error propagation
            'intelligence_flow': '#74B9FF' # Bright blue for intelligence
        }
    
    def create_living_network_graph(self, 
                                   connections: List[IntelligenceConnection],
                                   modules_data: List[Dict],
                                   show_pulse: bool = True,
                                   show_vitality_flow: bool = True) -> go.Figure:
        """Create revolutionary living 3D network with pulsing connections"""
        
        # Build network graph
        G = nx.DiGraph()
        
        # Add nodes with attributes
        module_lookup = {mod['name']: mod for mod in modules_data}
        for mod in modules_data:
            G.add_node(mod['name'], **mod)
        
        # Add edges with intelligence attributes
        for conn in connections:
            if conn.source_module in G.nodes() and conn.target_module in G.nodes():
                G.add_edge(
                    conn.source_module,
                    conn.target_module,
                    weight=conn.strength,
                    vitality=conn.vitality_score,
                    connection_type=conn.connection_type,
                    confidence=conn.confidence,
                    evidence=conn.evidence
                )
        
        # Generate 3D layout with intelligence clustering
        pos_3d = self._generate_intelligence_layout(G, connections)
        
        # Create the base figure
        fig = go.Figure()
        
        if show_pulse:
            # Create animated pulsing visualization
            return self._create_pulsing_animation(fig, G, pos_3d, connections)
        else:
            # Create static enhanced visualization
            return self._create_static_enhanced_viz(fig, G, pos_3d, connections)
    
    def _generate_intelligence_layout(self, 
                                    G: nx.DiGraph, 
                                    connections: List[IntelligenceConnection]) -> Dict[str, Tuple[float, float, float]]:
        """Generate 3D layout clustered by intelligence patterns"""
        
        # Analyze connection patterns to create intelligent clusters
        connection_types = {}
        node_intelligence_scores = {}
        
        for conn in connections:
            # Track primary connection type for each node
            if conn.source_module not in connection_types:
                connection_types[conn.source_module] = []
            if conn.target_module not in connection_types:
                connection_types[conn.target_module] = []
            
            connection_types[conn.source_module].append(conn.connection_type)
            connection_types[conn.target_module].append(conn.connection_type)
            
            # Calculate intelligence scores
            node_intelligence_scores[conn.source_module] = \
                node_intelligence_scores.get(conn.source_module, 0) + conn.vitality_score
            node_intelligence_scores[conn.target_module] = \
                node_intelligence_scores.get(conn.target_module, 0) + conn.vitality_score
        
        # Determine primary intelligence type for each node
        node_primary_types = {}
        for node, types in connection_types.items():
            if types:
                primary_type = max(set(types), key=types.count)
                node_primary_types[node] = primary_type
        
        # Create 3D clustered layout
        pos_3d = {}
        type_clusters = {
            'semantic': (0, 0, 20),
            'runtime_import': (30, 0, 0), 
            'shared_data': (0, 30, 0),
            'config_sharing': (-30, 0, 0),
            'multi_layer': (0, 0, -20),
            'temporal': (20, 20, 10),
            'intelligence_flow': (0, 0, 0)  # Center for intelligence flow
        }
        
        cluster_counts = {cluster: 0 for cluster in type_clusters.keys()}
        
        for node in G.nodes():
            primary_type = node_primary_types.get(node, 'intelligence_flow')
            cluster_center = type_clusters.get(primary_type, (0, 0, 0))
            cluster_counts[primary_type] += 1
            
            # Add some randomness within cluster
            angle = (cluster_counts[primary_type] / 10) * 2 * math.pi
            radius = 5 + (cluster_counts[primary_type] * 0.5)
            
            x = cluster_center[0] + radius * math.cos(angle) + np.random.uniform(-3, 3)
            y = cluster_center[1] + radius * math.sin(angle) + np.random.uniform(-3, 3)
            z = cluster_center[2] + np.random.uniform(-5, 5)
            
            # Adjust by intelligence score (higher intelligence = more central)
            intelligence = node_intelligence_scores.get(node, 0.5)
            centrality_factor = intelligence * 0.3
            x *= (1 - centrality_factor)
            y *= (1 - centrality_factor)
            z *= (1 - centrality_factor)
            
            pos_3d[node] = (x, y, z)
        
        return pos_3d
    
    def _create_pulsing_animation(self, 
                                fig: go.Figure, 
                                G: nx.DiGraph, 
                                pos_3d: Dict[str, Tuple], 
                                connections: List[IntelligenceConnection]) -> go.Figure:
        """Create animated pulsing visualization"""
        
        frames = []
        
        for frame_idx in range(self.animation_frames):
            # Calculate pulse phase
            pulse_phase = (frame_idx / self.animation_frames) * 2 * math.pi * self.pulse_cycles
            
            frame_data = []
            
            # Animate nodes with breathing effect
            node_trace = self._create_animated_nodes(G, pos_3d, pulse_phase)
            frame_data.append(node_trace)
            
            # Animate connections with flowing vitality
            connection_traces = self._create_animated_connections(G, pos_3d, connections, pulse_phase)
            frame_data.extend(connection_traces)
            
            frames.append(go.Frame(data=frame_data, name=str(frame_idx)))
        
        # Create initial frame
        initial_data = frames[0].data if frames else []
        
        fig = go.Figure(data=initial_data, frames=frames)
        
        # Add animation controls
        fig.update_layout(
            title="🧠 Living AAI Intelligence Flow - Pulsing Neural Network",
            scene=dict(
                xaxis_title="Semantic Intelligence",
                yaxis_title="Runtime Intelligence", 
                zaxis_title="Configuration Intelligence",
                camera=dict(eye=dict(x=1.5, y=1.5, z=1.5)),
                bgcolor='rgba(10,10,15,1)'  # Dark space-like background
            ),
            updatemenus=[{
                'type': 'buttons',
                'showactive': False,
                'buttons': [
                    {
                        'label': '▶️ Start Pulse',
                        'method': 'animate',
                        'args': [None, {
                            'frame': {'duration': 100, 'redraw': True},
                            'fromcurrent': True,
                            'transition': {'duration': 50}
                        }]
                    },
                    {
                        'label': '⏸️ Pause',
                        'method': 'animate',
                        'args': [[None], {
                            'frame': {'duration': 0, 'redraw': False},
                            'mode': 'immediate',
                            'transition': {'duration': 0}
                        }]
                    }
                ]
            }],
            height=800,
            showlegend=True,
            legend=dict(x=0, y=1),
            paper_bgcolor='rgba(10,10,15,1)',
            plot_bgcolor='rgba(10,10,15,1)'
        )
        
        return fig
    
    def _create_animated_nodes(self, 
                              G: nx.DiGraph, 
                              pos_3d: Dict[str, Tuple], 
                              pulse_phase: float) -> go.Scatter3d:
        """Create animated breathing nodes"""
        
        x_nodes = []
        y_nodes = []
        z_nodes = []
        sizes = []
        colors = []
        texts = []
        
        for node in G.nodes():
            if node not in pos_3d:
                continue
                
            x, y, z = pos_3d[node]
            x_nodes.append(x)
            y_nodes.append(y)
            z_nodes.append(z)
            
            # Breathing size effect
            base_size = 12
            pulse_intensity = 1 + 0.3 * math.sin(pulse_phase + hash(node) % 100)
            sizes.append(base_size * pulse_intensity)
            
            # Dynamic color based on intelligence activity
            node_data = G.nodes[node]
            node_type = node_data.get('type', 'unknown')
            
            # Pulsing color intensity
            color_intensity = 0.7 + 0.3 * math.sin(pulse_phase * 1.5 + hash(node) % 100)
            colors.append(color_intensity)
            
            # Enhanced text with intelligence metrics
            text = f"{node}<br>Type: {node_type}<br>Pulse: {color_intensity:.2f}"
            texts.append(text)
        
        return go.Scatter3d(
            x=x_nodes,
            y=y_nodes,
            z=z_nodes,
            mode='markers+text',
            marker=dict(
                size=sizes,
                color=colors,
                colorscale='Viridis',
                opacity=0.8,
                line=dict(width=2, color='white')
            ),
            text=[node.split('/')[-1] if '/' in node else node for node in G.nodes() if node in pos_3d],
            textposition="middle center",
            hovertext=texts,
            name="Intelligence Nodes"
        )
    
    def _create_animated_connections(self, 
                                   G: nx.DiGraph, 
                                   pos_3d: Dict[str, Tuple], 
                                   connections: List[IntelligenceConnection],
                                   pulse_phase: float) -> List[go.Scatter3d]:
        """Create animated flowing connections"""
        
        connection_traces = []
        
        # Group connections by type for different animation styles
        conn_by_type = {}
        for conn in connections:
            if conn.connection_type not in conn_by_type:
                conn_by_type[conn.connection_type] = []
            conn_by_type[conn.connection_type].append(conn)
        
        for conn_type, conns in conn_by_type.items():
            x_edges = []
            y_edges = []
            z_edges = []
            
            for conn in conns:
                if conn.source_module not in pos_3d or conn.target_module not in pos_3d:
                    continue
                
                source_pos = pos_3d[conn.source_module]
                target_pos = pos_3d[conn.target_module]
                
                # Create flowing connection with vitality-based animation
                flow_points = self._create_flow_path(source_pos, target_pos, conn.vitality_score, pulse_phase)
                
                for point in flow_points:
                    x_edges.append(point[0])
                    y_edges.append(point[1])
                    z_edges.append(point[2])
                
                # Add separator
                x_edges.append(None)
                y_edges.append(None)
                z_edges.append(None)
            
            # Dynamic line properties based on connection type and vitality
            line_color = self.color_palette.get(conn_type, '#FFFFFF')
            line_width = 2 + 3 * math.sin(pulse_phase)
            opacity = 0.6 + 0.3 * math.sin(pulse_phase * 0.7)
            
            connection_trace = go.Scatter3d(
                x=x_edges,
                y=y_edges,
                z=z_edges,
                mode='lines',
                line=dict(
                    color=line_color,
                    width=max(1, line_width),
                    dash='solid' if conn_type == 'multi_layer' else 'dot'
                ),
                opacity=opacity,
                name=f"{conn_type.replace('_', ' ').title()} Flow",
                hoverinfo='name'
            )
            
            connection_traces.append(connection_trace)
        
        return connection_traces
    
    def _create_flow_path(self, 
                         source: Tuple[float, float, float], 
                         target: Tuple[float, float, float],
                         vitality: float,
                         pulse_phase: float) -> List[Tuple[float, float, float]]:
        """Create flowing path between nodes with vitality animation"""
        
        # Base path points
        num_points = max(3, int(vitality * 10))
        points = []
        
        for i in range(num_points):
            t = i / (num_points - 1)
            
            # Linear interpolation with sine wave for flow effect
            x = source[0] + t * (target[0] - source[0])
            y = source[1] + t * (target[1] - source[1])
            z = source[2] + t * (target[2] - source[2])
            
            # Add flowing wave effect
            wave_amplitude = vitality * 2
            wave_offset = pulse_phase + (t * 4 * math.pi)
            
            # Perpendicular wave motion
            dx = target[0] - source[0]
            dy = target[1] - source[1]
            dz = target[2] - source[2]
            
            # Create perpendicular vector for wave
            if abs(dx) > 0.1 or abs(dy) > 0.1:
                perp_x = -dy
                perp_y = dx
                perp_z = 0
            else:
                perp_x = 1
                perp_y = 0
                perp_z = 0
            
            # Normalize perpendicular vector
            perp_length = math.sqrt(perp_x**2 + perp_y**2 + perp_z**2)
            if perp_length > 0:
                perp_x /= perp_length
                perp_y /= perp_length
                perp_z /= perp_length
            
            # Apply wave motion
            wave_intensity = math.sin(wave_offset) * wave_amplitude
            x += perp_x * wave_intensity
            y += perp_y * wave_intensity
            z += perp_z * wave_intensity * 0.5
            
            points.append((x, y, z))
        
        return points
    
    def _create_static_enhanced_viz(self, 
                                  fig: go.Figure, 
                                  G: nx.DiGraph, 
                                  pos_3d: Dict[str, Tuple], 
                                  connections: List[IntelligenceConnection]) -> go.Figure:
        """Create enhanced static visualization with intelligence features"""
        
        # Add nodes
        node_trace = self._create_enhanced_nodes(G, pos_3d, connections)
        fig.add_trace(node_trace)
        
        # Add connections grouped by type
        connection_traces = self._create_enhanced_connections(G, pos_3d, connections)
        for trace in connection_traces:
            fig.add_trace(trace)
        
        # Update layout
        fig.update_layout(
            title="🧠 AAI Living Intelligence Network",
            scene=dict(
                xaxis_title="Semantic Intelligence",
                yaxis_title="Runtime Intelligence",
                zaxis_title="Configuration Intelligence",
                camera=dict(eye=dict(x=1.5, y=1.5, z=1.5)),
                bgcolor='rgba(15,15,25,1)'
            ),
            height=800,
            showlegend=True,
            paper_bgcolor='rgba(15,15,25,1)',
            plot_bgcolor='rgba(15,15,25,1)'
        )
        
        return fig
    
    def _create_enhanced_nodes(self, 
                              G: nx.DiGraph, 
                              pos_3d: Dict[str, Tuple], 
                              connections: List[IntelligenceConnection]) -> go.Scatter3d:
        """Create enhanced nodes with intelligence metrics"""
        
        # Calculate node metrics
        node_metrics = self._calculate_node_metrics(G, connections)
        
        x_nodes = []
        y_nodes = []
        z_nodes = []
        sizes = []
        colors = []
        texts = []
        hover_texts = []
        
        for node in G.nodes():
            if node not in pos_3d:
                continue
            
            x, y, z = pos_3d[node]
            x_nodes.append(x)
            y_nodes.append(y)
            z_nodes.append(z)
            
            metrics = node_metrics.get(node, {})
            
            # Size based on connection count and intelligence
            connection_count = metrics.get('connection_count', 0)
            intelligence_score = metrics.get('intelligence_score', 0.1)
            size = 8 + (connection_count * 2) + (intelligence_score * 10)
            sizes.append(min(size, 30))
            
            # Color based on intelligence score
            colors.append(intelligence_score)
            
            # Node name for display
            display_name = node.split('/')[-1] if '/' in node else node
            if len(display_name) > 15:
                display_name = display_name[:12] + "..."
            texts.append(display_name)
            
            # Detailed hover information
            hover_text = f"""
            <b>{node}</b><br>
            Connections: {connection_count}<br>
            Intelligence Score: {intelligence_score:.3f}<br>
            Primary Type: {metrics.get('primary_connection_type', 'Unknown')}<br>
            Vitality: {metrics.get('avg_vitality', 0):.3f}
            """
            hover_texts.append(hover_text)
        
        return go.Scatter3d(
            x=x_nodes,
            y=y_nodes,
            z=z_nodes,
            mode='markers+text',
            marker=dict(
                size=sizes,
                color=colors,
                colorscale='Plasma',
                opacity=0.8,
                line=dict(width=1, color='white'),
                colorbar=dict(title="Intelligence Score")
            ),
            text=texts,
            textposition="middle center",
            hovertext=hover_texts,
            hoverinfo='text',
            name="Intelligence Nodes"
        )
    
    def _create_enhanced_connections(self, 
                                   G: nx.DiGraph, 
                                   pos_3d: Dict[str, Tuple], 
                                   connections: List[IntelligenceConnection]) -> List[go.Scatter3d]:
        """Create enhanced connection traces grouped by type"""
        
        traces = []
        
        # Group by connection type
        conn_by_type = {}
        for conn in connections:
            if conn.connection_type not in conn_by_type:
                conn_by_type[conn.connection_type] = []
            conn_by_type[conn.connection_type].append(conn)
        
        for conn_type, conns in conn_by_type.items():
            x_edges = []
            y_edges = []
            z_edges = []
            
            for conn in conns:
                if conn.source_module not in pos_3d or conn.target_module not in pos_3d:
                    continue
                
                source_pos = pos_3d[conn.source_module]
                target_pos = pos_3d[conn.target_module]
                
                x_edges.extend([source_pos[0], target_pos[0], None])
                y_edges.extend([source_pos[1], target_pos[1], None])
                z_edges.extend([source_pos[2], target_pos[2], None])
            
            # Style based on connection type
            line_color = self.color_palette.get(conn_type, '#FFFFFF')
            line_width = 3 if conn_type == 'multi_layer' else 2
            line_dash = 'solid' if conn_type in ['semantic', 'multi_layer'] else 'dot'
            
            trace = go.Scatter3d(
                x=x_edges,
                y=y_edges,
                z=z_edges,
                mode='lines',
                line=dict(
                    color=line_color,
                    width=line_width,
                    dash=line_dash
                ),
                name=f"{conn_type.replace('_', ' ').title()} ({len(conns)})",
                hoverinfo='name'
            )
            
            traces.append(trace)
        
        return traces
    
    def _calculate_node_metrics(self, 
                               G: nx.DiGraph, 
                               connections: List[IntelligenceConnection]) -> Dict[str, Dict]:
        """Calculate intelligence metrics for each node"""
        
        node_metrics = {}
        
        for node in G.nodes():
            # Count connections
            in_connections = [c for c in connections if c.target_module == node]
            out_connections = [c for c in connections if c.source_module == node]
            all_connections = in_connections + out_connections
            
            # Calculate intelligence score
            intelligence_score = sum(c.vitality_score * c.confidence for c in all_connections)
            intelligence_score = intelligence_score / len(all_connections) if all_connections else 0.1
            
            # Find primary connection type
            if all_connections:
                conn_types = [c.connection_type for c in all_connections]
                primary_type = max(set(conn_types), key=conn_types.count)
            else:
                primary_type = 'isolated'
            
            # Calculate average vitality
            avg_vitality = sum(c.vitality_score for c in all_connections) / len(all_connections) if all_connections else 0
            
            node_metrics[node] = {
                'connection_count': len(all_connections),
                'intelligence_score': min(intelligence_score, 1.0),
                'primary_connection_type': primary_type,
                'avg_vitality': avg_vitality,
                'in_connections': len(in_connections),
                'out_connections': len(out_connections)
            }
        
        return node_metrics

    def create_intelligence_dashboard(self, 
                                    connections: List[IntelligenceConnection],
                                    modules_data: List[Dict]) -> go.Figure:
        """Create comprehensive intelligence dashboard"""
        
        # Create subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Connection Types Distribution', 'Vitality Score Distribution',
                          'Intelligence Network Density', 'Top Intelligent Modules'),
            specs=[[{"type": "pie"}, {"type": "histogram"}],
                   [{"type": "scatter"}, {"type": "bar"}]]
        )
        
        if not connections:
            fig.add_annotation(
                text="No connections detected - run connection analysis first",
                xref="paper", yref="paper", x=0.5, y=0.5, showarrow=False
            )
            return fig
        
        # Connection types pie chart
        conn_types = [c.connection_type for c in connections]
        type_counts = pd.Series(conn_types).value_counts()
        
        fig.add_trace(
            go.Pie(labels=type_counts.index, values=type_counts.values,
                  name="Connection Types"),
            row=1, col=1
        )
        
        # Vitality distribution
        vitalities = [c.vitality_score for c in connections]
        fig.add_trace(
            go.Histogram(x=vitalities, nbinsx=20, name="Vitality Distribution"),
            row=1, col=2
        )
        
        # Network density over strength
        strengths = [c.strength for c in connections]
        confidences = [c.confidence for c in connections]
        
        fig.add_trace(
            go.Scatter(x=strengths, y=confidences, 
                      mode='markers',
                      marker=dict(color=vitalities, colorscale='Viridis'),
                      name="Strength vs Confidence"),
            row=2, col=1
        )
        
        # Top intelligent modules
        detector = LivingConnectionDetector()
        metrics = detector.calculate_intelligence_metrics(connections)
        
        if 'top_central_modules' in metrics and 'pagerank' in metrics['top_central_modules']:
            top_modules = metrics['top_central_modules']['pagerank'][:10]
            if top_modules:
                modules, scores = zip(*top_modules)
                fig.add_trace(
                    go.Bar(x=list(modules), y=list(scores), name="Intelligence Ranking"),
                    row=2, col=2
                )
        
        fig.update_layout(
            title_text="🧠 AAI Intelligence Dashboard",
            height=800,
            showlegend=False
        )
        
        return fig

# Export the main visualization engine
__all__ = ['LivingVisualizationEngine']