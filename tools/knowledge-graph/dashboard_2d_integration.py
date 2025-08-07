"""
Integration code to add 2D visualizations to the main AAI dashboard
"""

import asyncio
import streamlit as st
from apollo_2d_visualizations import Apollo2DVisualizations

def integrate_2d_visualizations(dashboard_instance):
    """
    Add the 2D visualization renderer method to the AAIDashboard instance
    """
    
    def _render_2d_visualizations(self):
        """Render 2D visualization interface"""
        st.header("🎨 Apollo's 2D Intelligence Visualizations")
        st.markdown("*Complementing 3D scatter plots with divine 2D perspectives*")
        
        # Get network data
        network_data = asyncio.run(self._get_network_graph_data())
        
        if not network_data:
            st.error("Failed to load network data. Check Knowledge Graph connection.")
            return
        
        # Initialize 2D visualizations
        apollo_2d = Apollo2DVisualizations(self.kg)
        
        # Render 2D visualization interface
        apollo_2d.render_2d_visualizations(network_data)
        
        # Add comparison section
        st.subheader("🔄 2D vs 3D Visualization Comparison")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **🎨 2D Visualizations Excel At:**
            - **Precise Dependencies** - Exact numerical relationships
            - **Hierarchical Structure** - Clear parent-child organization  
            - **Flow Analysis** - Quantified data streams
            - **Matrix Comparisons** - Side-by-side analysis
            - **Timeline Evolution** - Temporal development patterns
            - **Resource Allocation** - Proportional sizing and containment
            """)
        
        with col2:
            st.markdown("""
            **🌐 3D Visualizations Excel At:**
            - **Spatial Relationships** - Natural clustering patterns
            - **Network Topology** - Overall system structure
            - **Multiple Dimensions** - Complex multi-factor positioning
            - **Aesthetic Beauty** - Visually stunning perspectives
            - **Interactive Exploration** - 3D navigation and discovery
            - **Pattern Recognition** - Emergent structural insights
            """)
        
        st.info("💡 **Pro Tip**: Use 2D visualizations for precise analysis and decision-making, 3D visualizations for exploration and pattern discovery!")
    
    # Add the method to the dashboard instance
    import types
    dashboard_instance._render_2d_visualizations = types.MethodType(_render_2d_visualizations, dashboard_instance)
    
    return dashboard_instance