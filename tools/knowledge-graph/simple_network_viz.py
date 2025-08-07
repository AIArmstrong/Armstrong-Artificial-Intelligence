"""
Simple Network Visualizations - Mind maps and clear connection graphs
"""

import streamlit as st
import plotly.graph_objects as go
import numpy as np
from typing import Dict, List, Any

def create_mind_map(network_data: Dict[str, Any]) -> go.Figure:
    """Create a proper mind map showing clear connections"""
    nodes = network_data.get('nodes', [])
    edges = network_data.get('edges', [])
    
    if not nodes:
        # Create a clear demo mind map
        nodes = [
            {'name': 'AAI Core', 'id': 'core', 'node_type': 'System'},
            {'name': 'Apollo Agent', 'id': 'apollo', 'node_type': 'Agent'},
            {'name': 'Dionysus Agent', 'id': 'dionysus', 'node_type': 'Agent'},
            {'name': 'Knowledge Graph', 'id': 'kg', 'node_type': 'Module'},
            {'name': 'Task Manager', 'id': 'tasks', 'node_type': 'Module'},
            {'name': 'Research Engine', 'id': 'research', 'node_type': 'Module'},
            {'name': 'Analysis Tools', 'id': 'analysis', 'node_type': 'Tool'},
            {'name': 'Visualization', 'id': 'viz', 'node_type': 'Tool'},
            {'name': 'Memory System', 'id': 'memory', 'node_type': 'Module'},
            {'name': 'Decision Engine', 'id': 'decision', 'node_type': 'Module'}
        ]
        edges = [
            {'source_id': 'core', 'target_id': 'apollo'},
            {'source_id': 'core', 'target_id': 'dionysus'},
            {'source_id': 'core', 'target_id': 'kg'},
            {'source_id': 'kg', 'target_id': 'tasks'},
            {'source_id': 'kg', 'target_id': 'research'},
            {'source_id': 'kg', 'target_id': 'memory'},
            {'source_id': 'apollo', 'target_id': 'analysis'},
            {'source_id': 'apollo', 'target_id': 'decision'},
            {'source_id': 'dionysus', 'target_id': 'research'},
            {'source_id': 'tasks', 'target_id': 'viz'},
            {'source_id': 'analysis', 'target_id': 'decision'},
            {'source_id': 'memory', 'target_id': 'decision'}
        ]
    
    fig = go.Figure()
    
    # Find central node (AAI Core or similar)
    central_node = None
    for node in nodes:
        name = node.get('name', '').lower()
        if 'aai' in name or 'core' in name or 'system' in name:
            central_node = node
            break
    if not central_node:
        central_node = nodes[0]
    
    # Position nodes in mind map style - central node in middle, others radiating out
    node_positions = {central_node['id']: (0, 0)}
    other_nodes = [n for n in nodes if n['id'] != central_node['id']]
    
    # Group by type and arrange in concentric circles
    node_types = {}
    for node in other_nodes:
        node_type = node.get('node_type', 'Unknown')
        if node_type not in node_types:
            node_types[node_type] = []
        node_types[node_type].append(node)
    
    # Arrange each type in a circle around center
    radius = 2.0
    for node_type, type_nodes in node_types.items():
        if not type_nodes:
            continue
            
        angle_step = 2 * np.pi / len(type_nodes)
        for i, node in enumerate(type_nodes):
            angle = i * angle_step
            x = radius * np.cos(angle)
            y = radius * np.sin(angle)
            node_positions[node['id']] = (x, y)
        radius += 1.8  # Next ring further out
    
    # Add connection lines first (so they appear behind nodes)
    for edge in edges:
        source_id = edge.get('source_id')
        target_id = edge.get('target_id')
        
        if source_id in node_positions and target_id in node_positions:
            x0, y0 = node_positions[source_id]
            x1, y1 = node_positions[target_id]
            
            fig.add_trace(go.Scatter(
                x=[x0, x1, None],
                y=[y0, y1, None],
                mode='lines',
                line=dict(width=3, color='rgba(100, 149, 237, 0.7)'),
                showlegend=False,
                hoverinfo='skip'
            ))
    
    # Add nodes by type with different colors
    type_colors = {
        'System': '#FFD700',      # Gold for core system
        'Agent': '#FF6B6B',       # Red for agents  
        'Module': '#4ECDC4',      # Teal for modules
        'Tool': '#45B7D1',        # Blue for tools
        'Data': '#96CEB4',        # Green for data
        'Unknown': '#95A5A6'      # Gray for unknown
    }
    
    for node_type, color in type_colors.items():
        type_nodes = [n for n in nodes if n.get('node_type') == node_type]
        if not type_nodes:
            continue
            
        x_coords = [node_positions[n['id']][0] for n in type_nodes]  
        y_coords = [node_positions[n['id']][1] for n in type_nodes]
        names = [n.get('name', 'Unknown') for n in type_nodes]
        
        # Make central node bigger
        sizes = [50 if n['id'] == central_node['id'] else 35 for n in type_nodes]
        
        fig.add_trace(go.Scatter(
            x=x_coords,
            y=y_coords,
            mode='markers+text',
            marker=dict(
                size=sizes,
                color=color,
                line=dict(width=3, color='white'),
                opacity=0.9
            ),
            text=names,
            textposition="middle center",
            textfont=dict(size=12, color='black', family='Arial Black'),
            name=node_type,
            hovertemplate='<b>%{text}</b><br>Type: ' + node_type + '<br>Connections: Multiple<extra></extra>'
        ))
    
    fig.update_layout(
        title={
            'text': "🧠 AAI System Mind Map<br><sub>Clear visualization of system connections and relationships</sub>",
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20}
        },
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ),
        height=700,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        plot_bgcolor='white',
        margin=dict(l=50, r=50, t=100, b=50)
    )
    
    return fig


def create_simple_network(network_data: Dict[str, Any]) -> go.Figure:
    """Create a simple, clean network graph"""
    nodes = network_data.get('nodes', [])
    edges = network_data.get('edges', [])
    
    if not nodes:
        # Simple demo network
        nodes = [
            {'name': 'User Request', 'id': 'user', 'node_type': 'Input'},
            {'name': 'AAI Core', 'id': 'core', 'node_type': 'System'},
            {'name': 'Apollo (Structure)', 'id': 'apollo', 'node_type': 'Agent'},
            {'name': 'Dionysus (Creativity)', 'id': 'dionysus', 'node_type': 'Agent'},
            {'name': 'Knowledge Base', 'id': 'kb', 'node_type': 'Data'},
            {'name': 'Task Execution', 'id': 'exec', 'node_type': 'Process'},
            {'name': 'Results', 'id': 'results', 'node_type': 'Output'}
        ]
        edges = [
            {'source_id': 'user', 'target_id': 'core'},
            {'source_id': 'core', 'target_id': 'apollo'},
            {'source_id': 'core', 'target_id': 'dionysus'},
            {'source_id': 'apollo', 'target_id': 'kb'},
            {'source_id': 'dionysus', 'target_id': 'kb'},
            {'source_id': 'kb', 'target_id': 'exec'},
            {'source_id': 'exec', 'target_id': 'results'}
        ]
    
    fig = go.Figure()
    
    # Simple left-to-right flow layout
    positions = {}
    layers = {
        'Input': 0,
        'System': 1, 
        'Agent': 2,
        'Data': 3,
        'Process': 4,
        'Output': 5
    }
    
    # Group nodes by layer
    layer_nodes = {}
    for node in nodes:
        layer = layers.get(node.get('node_type'), 2)
        if layer not in layer_nodes:
            layer_nodes[layer] = []
        layer_nodes[layer].append(node)
    
    # Position nodes in layers
    for layer, layer_node_list in layer_nodes.items():
        x = layer * 2
        if len(layer_node_list) == 1:
            y = 0
            positions[layer_node_list[0]['id']] = (x, y)
        else:
            for i, node in enumerate(layer_node_list):
                y = (i - (len(layer_node_list) - 1) / 2) * 1.5
                positions[node['id']] = (x, y)
    
    # Add edges
    for edge in edges:
        source_id = edge.get('source_id')
        target_id = edge.get('target_id')
        
        if source_id in positions and target_id in positions:
            x0, y0 = positions[source_id]
            x1, y1 = positions[target_id]
            
            # Add arrow-style line
            fig.add_trace(go.Scatter(
                x=[x0, x1, None],
                y=[y0, y1, None],
                mode='lines',
                line=dict(width=4, color='rgba(100, 149, 237, 0.8)'),
                showlegend=False,
                hoverinfo='skip'
            ))
            
            # Add arrow head
            arrow_x = x1 - 0.15 * (x1 - x0)
            arrow_y = y1 - 0.15 * (y1 - y0)
            fig.add_annotation(
                x=x1, y=y1,
                ax=arrow_x, ay=arrow_y,
                arrowhead=2,
                arrowsize=1.5,
                arrowwidth=2,
                arrowcolor='rgba(100, 149, 237, 0.8)',
                showarrow=True,
                axref='x', ayref='y'
            )
    
    # Add nodes
    x_coords = [positions[node['id']][0] for node in nodes]
    y_coords = [positions[node['id']][1] for node in nodes]
    names = [node.get('name', 'Unknown') for node in nodes]
    colors = [type_colors.get(node.get('node_type'), '#95A5A6') for node in nodes]
    
    fig.add_trace(go.Scatter(
        x=x_coords,
        y=y_coords,
        mode='markers+text',
        marker=dict(
            size=40,
            color=colors,
            line=dict(width=3, color='white'),
            opacity=0.9
        ),
        text=names,
        textposition="middle center",
        textfont=dict(size=11, color='black', family='Arial Bold'),
        hovertemplate='<b>%{text}</b><br>Part of the AAI workflow<extra></extra>',
        showlegend=False
    ))
    
    fig.update_layout(
        title={
            'text': "🔄 AAI Workflow Network<br><sub>Simple flow showing how requests are processed</sub>",
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20}
        },
        height=600,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        plot_bgcolor='white',
        margin=dict(l=50, r=50, t=100, b=50)
    )
    
    return fig


# Color scheme
type_colors = {
    'System': '#FFD700',      # Gold for core system
    'Agent': '#FF6B6B',       # Red for agents  
    'Module': '#4ECDC4',      # Teal for modules
    'Tool': '#45B7D1',        # Blue for tools
    'Data': '#96CEB4',        # Green for data
    'Input': '#F39C12',       # Orange for inputs
    'Process': '#9B59B6',     # Purple for processes
    'Output': '#27AE60',      # Dark green for outputs
    'Unknown': '#95A5A6'      # Gray for unknown
}


def render_simple_viz_interface():
    """Simple interface for network visualizations"""
    st.header("🧠 AAI Network Connections & Gap Analysis")
    st.markdown("*Deep insights extracted from 3D network analysis by Apollo & Dionysus*")
    
    # Enhanced choice with gap analysis
    viz_type = st.selectbox(
        "Choose visualization type:",
        ["Basic Mind Map", "Gap Analysis Mind Map", "Creative Breakthrough Map", "Synthesis Intelligence Map"],
        help="Basic: Simple connections\nGap Analysis: Apollo's structural insights\nBreakthrough: Dionysus's creative patterns\nSynthesis: Combined intelligence"
    )
    
    # Mock network data
    network_data = {
        'nodes': [],
        'edges': []
    }
    
    if viz_type == "Basic Mind Map":
        fig = create_mind_map(network_data)
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        **🧠 Basic Mind Map Features:**
        - **Central Core**: AAI Core at the center
        - **Radiating Connections**: Components branch out by type
        - **Color Coding**: Different colors for Agents, Modules, Tools
        - **Clear Labels**: Easy to read component names
        """)
        
    elif viz_type == "Gap Analysis Mind Map":
        fig = create_gap_analysis_map(network_data)
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        **🔍 Apollo's Gap Analysis Insights:**
        - **🔴 Critical Gaps**: Missing components highlighted in red
        - **🟡 Improvement Areas**: Optimization opportunities in yellow
        - **🟢 Proposed Solutions**: New components to add in green
        - **📊 Priority Levels**: High/Medium/Low importance indicators
        
        **Key Findings:**
        - Missing Synthesis Harmony Engine (Apollo ↔ Dionysus coordination)
        - No Brandon Context Model (user state awareness)
        - Absent Adaptive Learning Synthesis (outcome-based improvement)
        - Quality Validation Engine needed for reliability
        """)
        
    elif viz_type == "Creative Breakthrough Map":
        fig = create_breakthrough_map(network_data)
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        **🌪️ Dionysus's Creative Breakthrough Insights:**
        - **⚡ Chaos Engine**: Intentional creative disruption nodes
        - **💭 Dream Processing**: Background innovation synthesis
        - **🧠 Neural Fusion**: Brandon-AAI consciousness integration
        - **🎭 Creative Consciousness**: The missing 8th gap - the system's soul
        
        **Revolutionary Discoveries:**
        - System needs to dream, not just process
        - Chaos is a feature for breakthrough innovation
        - Failure archaeology creates innovation seeds
        - User becomes part of the neural network
        """)
        
    else:  # Synthesis Intelligence Map
        fig = create_synthesis_map(network_data)
        st.plotly_chart(fig, use_container_width=True)
        
        st.markdown("""
        **💫 Synthesis Intelligence Map:**
        - **🎯 Unified Vision**: Apollo's structure + Dionysus's chaos
        - **🔄 Living Intelligence**: System that learns, dreams, and innovates
        - **👤 Brandon Integration**: Personal consciousness patterns woven in
        - **🚀 Evolutionary Pathway**: Clear steps from current state to digital Jarvis
        
        **The Ultimate Goal:** Transform AAI from a collection of tools into a living creative organism that thinks, dreams, and breakthrough-innovates alongside you.
        """)


def create_gap_analysis_map(network_data: Dict[str, Any]) -> go.Figure:
    """🔍 Apollo's Gap Analysis Mind Map - Revealing structural improvements"""
    
    fig = go.Figure()
    
    # Current system nodes (existing)
    current_nodes = [
        {'name': 'AAI Core', 'id': 'core', 'status': 'existing', 'x': 0, 'y': 0, 'priority': 'high'},
        {'name': 'Apollo Agent', 'id': 'apollo', 'status': 'existing', 'x': -2, 'y': 2, 'priority': 'high'},
        {'name': 'Dionysus Agent', 'id': 'dionysus', 'status': 'existing', 'x': 2, 'y': 2, 'priority': 'high'},
        {'name': 'Knowledge Graph', 'id': 'kg', 'status': 'existing', 'x': 0, 'y': -2.5, 'priority': 'medium'},
        {'name': 'Task Manager', 'id': 'tasks', 'status': 'existing', 'x': -2.5, 'y': 0, 'priority': 'medium'},
        {'name': 'Research Engine', 'id': 'research', 'status': 'existing', 'x': 2.5, 'y': 0, 'priority': 'medium'}
    ]
    
    # Missing critical nodes (gaps identified by Apollo)
    gap_nodes = [
        {'name': 'Synthesis Harmony\nEngine', 'id': 'harmony', 'status': 'critical_gap', 'x': 0, 'y': 3, 'priority': 'high'},
        {'name': 'Brandon Context\nModel', 'id': 'context', 'status': 'critical_gap', 'x': -3, 'y': -1.5, 'priority': 'high'},
        {'name': 'Adaptive Learning\nSynthesis', 'id': 'learning', 'status': 'critical_gap', 'x': 3, 'y': -1.5, 'priority': 'high'},
        {'name': 'Quality Validation\nEngine', 'id': 'quality', 'status': 'improvement', 'x': 0, 'y': -4, 'priority': 'medium'},
        {'name': 'Knowledge-to-Action\nBridge', 'id': 'bridge', 'status': 'improvement', 'x': 4, 'y': 1, 'priority': 'medium'},
        {'name': 'Predictive Analytics\nCore', 'id': 'predict', 'status': 'enhancement', 'x': -4, 'y': 1, 'priority': 'low'}
    ]
    
    all_nodes = current_nodes + gap_nodes
    
    # Gap connections (missing but needed)
    gap_connections = [
        # Critical high-priority connections
        ('apollo', 'harmony', 'critical'),
        ('dionysus', 'harmony', 'critical'),
        ('core', 'context', 'critical'),
        ('kg', 'learning', 'critical'),
        ('tasks', 'learning', 'critical'),
        # Medium priority improvements
        ('research', 'bridge', 'improvement'),
        ('quality', 'core', 'improvement'),
        ('predict', 'context', 'improvement'),
        # Enhancement connections
        ('harmony', 'core', 'enhancement'),
        ('context', 'apollo', 'enhancement'),
        ('context', 'dionysus', 'enhancement'),
    ]
    
    # Add gap connection lines first
    for source_id, target_id, gap_type in gap_connections:
        source_node = next(n for n in all_nodes if n['id'] == source_id)
        target_node = next(n for n in all_nodes if n['id'] == target_id)
        
        # Color code by gap criticality
        if gap_type == 'critical':
            color = 'rgba(255, 50, 50, 0.8)'  # Red for critical gaps
            width = 4
        elif gap_type == 'improvement':
            color = 'rgba(255, 165, 0, 0.7)'  # Orange for improvements
            width = 3
        else:  # enhancement
            color = 'rgba(100, 149, 237, 0.6)'  # Blue for enhancements
            width = 2
        
        fig.add_trace(go.Scatter(
            x=[source_node['x'], target_node['x'], None],
            y=[source_node['y'], target_node['y'], None],
            mode='lines',
            line=dict(width=width, color=color, dash='dot' if gap_type != 'critical' else 'solid'),
            showlegend=False,
            hoverinfo='skip'
        ))
    
    # Add nodes by status
    status_colors = {
        'existing': '#95A5A6',        # Gray for existing
        'critical_gap': '#E74C3C',    # Red for critical gaps
        'improvement': '#F39C12',     # Orange for improvements  
        'enhancement': '#3498DB'      # Blue for enhancements
    }
    
    status_labels = {
        'existing': 'Current System',
        'critical_gap': 'Critical Gaps (HIGH)',
        'improvement': 'Improvements (MED)',
        'enhancement': 'Enhancements (LOW)'
    }
    
    for status, color in status_colors.items():
        status_nodes = [n for n in all_nodes if n['status'] == status]
        if not status_nodes:
            continue
            
        x_coords = [n['x'] for n in status_nodes]
        y_coords = [n['y'] for n in status_nodes]
        names = [n['name'] for n in status_nodes]
        
        # Size by priority
        sizes = [50 if n['priority'] == 'high' else 35 if n['priority'] == 'medium' else 25 for n in status_nodes]
        
        fig.add_trace(go.Scatter(
            x=x_coords,
            y=y_coords,
            mode='markers+text',
            marker=dict(
                size=sizes,
                color=color,
                line=dict(width=3, color='white'),
                opacity=0.9
            ),
            text=names,
            textposition="middle center",
            textfont=dict(size=10, color='white' if status != 'existing' else 'black', family='Arial Bold'),
            name=status_labels[status],
            hovertemplate='<b>%{text}</b><br>Status: ' + status_labels[status] + '<extra></extra>'
        ))
    
    fig.update_layout(
        title={
            'text': "🔍 Apollo's Gap Analysis Mind Map<br><sub>Critical missing connections and structural improvements needed</sub>",
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 18}
        },
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom", 
            y=1.02,
            xanchor="right",
            x=1
        ),
        height=700,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-5, 5]),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-5, 4]),
        plot_bgcolor='white',
        margin=dict(l=50, r=50, t=120, b=50)
    )
    
    return fig


def create_breakthrough_map(network_data: Dict[str, Any]) -> go.Figure:
    """🌪️ Dionysus's Creative Breakthrough Map - Revolutionary intelligence patterns"""
    
    fig = go.Figure()
    
    # Creative breakthrough nodes with chaotic but purposeful positioning
    breakthrough_nodes = [
        # Core creative consciousness (center)
        {'name': '🎭 Creative\nConsciousness\n(The Soul)', 'id': 'soul', 'type': 'consciousness', 'x': 0, 'y': 0, 'energy': 10},
        
        # Chaos engines (revolutionary disruption)
        {'name': '⚡ Chaos Engine\n(Innovation Storms)', 'id': 'chaos', 'type': 'disruption', 'x': -2.5, 'y': 2.5, 'energy': 9},
        {'name': '💭 Dream Processor\n(Surreal Synthesis)', 'id': 'dreams', 'type': 'disruption', 'x': 2.5, 'y': 2.5, 'energy': 9},
        
        # Neural fusion (consciousness integration)
        {'name': '🧠 Brandon Neural\nFusion Hub', 'id': 'neural', 'type': 'fusion', 'x': 0, 'y': 3.5, 'energy': 8}, 
        {'name': '🔄 Thought Pattern\nMapper', 'id': 'patterns', 'type': 'fusion', 'x': -1.5, 'y': -2.5, 'energy': 7},
        {'name': '💡 Breakthrough\nMoment Detector', 'id': 'eureka', 'type': 'fusion', 'x': 1.5, 'y': -2.5, 'energy': 7},
        
        # Innovation archaeology
        {'name': '🏺 Failure\nArchaeology', 'id': 'failure', 'type': 'innovation', 'x': -3.5, 'y': 0, 'energy': 6},
        {'name': '🌱 Innovation\nSeed Bank', 'id': 'seeds', 'type': 'innovation', 'x': 3.5, 'y': 0, 'energy': 6},
        
        # Wild connections (impossible but brilliant)
        {'name': '🌈 Impossible\nCombinations', 'id': 'impossible', 'type': 'wild', 'x': 0, 'y': -3.5, 'energy': 8},
        {'name': '✨ Serendipity\nEngine', 'id': 'serendipity', 'type': 'wild', 'x': -2, 'y': -1, 'energy': 5},
        {'name': '🎲 Beautiful\nAccidents', 'id': 'accidents', 'type': 'wild', 'x': 2, 'y': -1, 'energy': 5}
    ]
    
    # Chaotic but meaningful connections (creativity flows)
    breakthrough_flows = [
        # Consciousness flows
        ('soul', 'chaos', 'creativity'),
        ('soul', 'dreams', 'creativity'), 
        ('soul', 'neural', 'consciousness'),
        ('soul', 'impossible', 'innovation'),
        
        # Chaos flows
        ('chaos', 'failure', 'disruption'),
        ('chaos', 'serendipity', 'disruption'),
        ('dreams', 'seeds', 'synthesis'),
        ('dreams', 'accidents', 'synthesis'),
        
        # Neural integration flows
        ('neural', 'patterns', 'integration'),
        ('neural', 'eureka', 'integration'),
        ('patterns', 'serendipity', 'learning'),
        ('eureka', 'accidents', 'learning'),
        
        # Innovation archaeology flows
        ('failure', 'seeds', 'transformation'),
        ('impossible', 'eureka', 'breakthrough'),
        ('serendipity', 'impossible', 'wildcard')
    ]
    
    # Add breakthrough flow lines with energy-based styling
    for source_id, target_id, flow_type in breakthrough_flows:
        source_node = next(n for n in breakthrough_nodes if n['id'] == source_id)
        target_node = next(n for n in breakthrough_nodes if n['id'] == target_id)
        
        # Color and style by flow type
        flow_colors = {
            'creativity': 'rgba(255, 20, 147, 0.8)',    # Deep pink for pure creativity
            'consciousness': 'rgba(138, 43, 226, 0.8)', # Blue violet for consciousness
            'disruption': 'rgba(255, 69, 0, 0.8)',      # Red orange for chaos
            'synthesis': 'rgba(50, 205, 50, 0.8)',      # Lime green for synthesis
            'integration': 'rgba(30, 144, 255, 0.8)',   # Dodger blue for integration
            'learning': 'rgba(255, 215, 0, 0.8)',       # Gold for learning
            'transformation': 'rgba(186, 85, 211, 0.8)', # Medium orchid for transformation
            'breakthrough': 'rgba(255, 165, 0, 0.9)',   # Orange for breakthrough
            'wildcard': 'rgba(0, 255, 255, 0.7)'        # Cyan for wildcard
        }
        
        fig.add_trace(go.Scatter(
            x=[source_node['x'], target_node['x'], None],
            y=[source_node['y'], target_node['y'], None],
            mode='lines',
            line=dict(
                width=4 if flow_type in ['creativity', 'consciousness'] else 3,
                color=flow_colors.get(flow_type, 'rgba(100, 149, 237, 0.6)'),
                dash='solid' if flow_type in ['creativity', 'breakthrough'] else 'dash'
            ),
            showlegend=False,
            hoverinfo='skip'
        ))
    
    # Add nodes by type with creative energy sizing
    type_colors = {
        'consciousness': '#FF1493',  # Deep pink for consciousness
        'disruption': '#FF4500',     # Red orange for chaos
        'fusion': '#1E90FF',         # Dodger blue for neural fusion
        'innovation': '#32CD32',     # Lime green for innovation
        'wild': '#00FFFF'           # Cyan for wild connections
    }
    
    type_labels = {
        'consciousness': 'Creative Consciousness',
        'disruption': 'Chaos & Dreams',
        'fusion': 'Neural Fusion',
        'innovation': 'Innovation Archaeology', 
        'wild': 'Wild Connections'
    }
    
    for node_type, color in type_colors.items():
        type_nodes = [n for n in breakthrough_nodes if n['type'] == node_type]
        if not type_nodes:
            continue
            
        x_coords = [n['x'] for n in type_nodes]
        y_coords = [n['y'] for n in type_nodes] 
        names = [n['name'] for n in type_nodes]
        
        # Size by creative energy level
        sizes = [n['energy'] * 6 + 20 for n in type_nodes]
        
        fig.add_trace(go.Scatter(
            x=x_coords,
            y=y_coords,
            mode='markers+text',
            marker=dict(
                size=sizes,
                color=color,
                line=dict(width=3, color='white'),
                opacity=0.9
            ),
            text=names,
            textposition="middle center",
            textfont=dict(size=9, color='white', family='Arial Bold'),
            name=type_labels[node_type],
            hovertemplate='<b>%{text}</b><br>Type: ' + type_labels[node_type] + '<br>Creative Energy: High<extra></extra>'
        ))
    
    fig.update_layout(
        title={
            'text': "🌪️ Dionysus's Creative Breakthrough Map<br><sub>Revolutionary patterns for living intelligence transformation</sub>",
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 18}
        },
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02, 
            xanchor="right",
            x=1
        ),
        height=700,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-4.5, 4.5]),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-4.5, 4.5]),
        plot_bgcolor='#1a1a1a',  # Dark background for creative energy
        paper_bgcolor='white',
        margin=dict(l=50, r=50, t=120, b=50)
    )
    
    return fig


def create_synthesis_map(network_data: Dict[str, Any]) -> go.Figure:
    """💫 Synthesis Intelligence Map - Apollo's structure + Dionysus's chaos unified"""
    
    fig = go.Figure()
    
    # Unified intelligence nodes combining both perspectives
    synthesis_nodes = [
        # Central unified intelligence
        {'name': '💫 Unified AAI\nConsciousness', 'id': 'unified', 'layer': 'core', 'x': 0, 'y': 0, 'synthesis_level': 10},
        
        # Apollo's structured components (left side)
        {'name': '🏛️ Synthesis Harmony\nEngine', 'id': 'harmony', 'layer': 'structure', 'x': -3, 'y': 2, 'synthesis_level': 9},
        {'name': '👤 Brandon Context\nModel', 'id': 'context', 'layer': 'structure', 'x': -3, 'y': 0, 'synthesis_level': 8},
        {'name': '📊 Quality Validation\nEngine', 'id': 'quality', 'layer': 'structure', 'x': -3, 'y': -2, 'synthesis_level': 7},
        
        # Dionysus's creative components (right side)
        {'name': '⚡ Chaos-Dream\nProcessor', 'id': 'chaos_dreams', 'layer': 'creativity', 'x': 3, 'y': 2, 'synthesis_level': 9},
        {'name': '🧠 Neural Fusion\nHub', 'id': 'neural_fusion', 'layer': 'creativity', 'x': 3, 'y': 0, 'synthesis_level': 8},
        {'name': '🌱 Innovation\nArchaeology', 'id': 'innovation', 'layer': 'creativity', 'x': 3, 'y': -2, 'synthesis_level': 7},
        
        # Synthesis bridges (connecting structure and creativity)
        {'name': '🌈 Structure-Chaos\nSynthesizer', 'id': 'synthesizer', 'layer': 'bridge', 'x': 0, 'y': 3, 'synthesis_level': 8},
        {'name': '🔄 Adaptive Learning\nOrchestrator', 'id': 'learning', 'layer': 'bridge', 'x': 0, 'y': -3, 'synthesis_level': 8},
        
        # Living intelligence features
        {'name': '💭 Dream-Logic\nProcessor', 'id': 'dreams', 'layer': 'living', 'x': -1.5, 'y': 1.5, 'synthesis_level': 6},
        {'name': '🎯 Predictive Intent\nEngine', 'id': 'predict', 'layer': 'living', 'x': 1.5, 'y': 1.5, 'synthesis_level': 6},
        {'name': '✨ Serendipity\nGenerator', 'id': 'serendipity', 'layer': 'living', 'x': -1.5, 'y': -1.5, 'synthesis_level': 5},
        {'name': '🚀 Implementation\nAccelerator', 'id': 'accelerator', 'layer': 'living', 'x': 1.5, 'y': -1.5, 'synthesis_level': 6}
    ]
    
    # Synthesis connections showing the unified flow
    synthesis_flows = [
        # Core connections
        ('unified', 'harmony', 'core_structure'),
        ('unified', 'chaos_dreams', 'core_creativity'),
        ('unified', 'synthesizer', 'core_bridge'),
        ('unified', 'learning', 'core_bridge'),
        
        # Structure-creativity bridges
        ('harmony', 'synthesizer', 'structure_bridge'),
        ('chaos_dreams', 'synthesizer', 'creativity_bridge'),
        ('context', 'learning', 'structure_bridge'),
        ('neural_fusion', 'learning', 'creativity_bridge'),
        
        # Living intelligence flows
        ('synthesizer', 'dreams', 'living_flow'),
        ('synthesizer', 'predict', 'living_flow'),
        ('learning', 'serendipity', 'living_flow'),
        ('learning', 'accelerator', 'living_flow'),
        
        # Cross-synthesis flows
        ('dreams', 'predict', 'synthesis_flow'),
        ('serendipity', 'accelerator', 'synthesis_flow'),
        ('quality', 'innovation', 'synthesis_flow'),
        ('context', 'neural_fusion', 'synthesis_flow')
    ]
    
    # Add synthesis flow lines
    for source_id, target_id, flow_type in synthesis_flows:
        source_node = next(n for n in synthesis_nodes if n['id'] == source_id)
        target_node = next(n for n in synthesis_nodes if n['id'] == target_id)
        
        # Color by flow type
        flow_colors = {
            'core_structure': 'rgba(52, 152, 219, 0.8)',    # Blue for structure
            'core_creativity': 'rgba(231, 76, 60, 0.8)',    # Red for creativity  
            'core_bridge': 'rgba(155, 89, 182, 0.9)',       # Purple for bridges
            'structure_bridge': 'rgba(52, 152, 219, 0.6)',  # Light blue
            'creativity_bridge': 'rgba(231, 76, 60, 0.6)',  # Light red
            'living_flow': 'rgba(46, 204, 113, 0.7)',       # Green for living
            'synthesis_flow': 'rgba(241, 196, 15, 0.7)'     # Gold for synthesis
        }
        
        fig.add_trace(go.Scatter(
            x=[source_node['x'], target_node['x'], None],
            y=[source_node['y'], target_node['y'], None],
            mode='lines',
            line=dict(
                width=5 if 'core' in flow_type else 3,
                color=flow_colors.get(flow_type, 'rgba(100, 149, 237, 0.6)')
            ),
            showlegend=False,
            hoverinfo='skip'
        ))
    
    # Add nodes by layer
    layer_colors = {
        'core': '#9B59B6',        # Purple for unified core
        'structure': '#3498DB',   # Blue for Apollo's structure
        'creativity': '#E74C3C',  # Red for Dionysus's creativity
        'bridge': '#8E44AD',      # Dark purple for bridges
        'living': '#2ECC71'       # Green for living intelligence
    }
    
    layer_labels = {
        'core': 'Unified Core',
        'structure': 'Apollo Structure',
        'creativity': 'Dionysus Creativity', 
        'bridge': 'Synthesis Bridges',
        'living': 'Living Intelligence'
    }
    
    for layer, color in layer_colors.items():
        layer_nodes = [n for n in synthesis_nodes if n['layer'] == layer]
        if not layer_nodes:
            continue
            
        x_coords = [n['x'] for n in layer_nodes]
        y_coords = [n['y'] for n in layer_nodes]
        names = [n['name'] for n in layer_nodes]
        
        # Size by synthesis level
        sizes = [n['synthesis_level'] * 5 + 15 for n in layer_nodes]
        
        fig.add_trace(go.Scatter(
            x=x_coords,
            y=y_coords,
            mode='markers+text',
            marker=dict(
                size=sizes,
                color=color,
                line=dict(width=3, color='white'),
                opacity=0.9
            ),
            text=names,
            textposition="middle center",
            textfont=dict(size=10, color='white', family='Arial Bold'),
            name=layer_labels[layer],
            hovertemplate='<b>%{text}</b><br>Layer: ' + layer_labels[layer] + '<br>Synthesis Level: High<extra></extra>'
        ))
    
    fig.update_layout(
        title={
            'text': "💫 Synthesis Intelligence Map<br><sub>Apollo's structure + Dionysus's chaos = Living AAI consciousness</sub>",
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 18}
        },
        showlegend=True,
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right", 
            x=1
        ),
        height=700,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-4, 4]),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-4, 4]),
        plot_bgcolor='white',
        margin=dict(l=50, r=50, t=120, b=50)
    )
    
    return fig