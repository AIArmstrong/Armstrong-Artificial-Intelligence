#!/usr/bin/env python3
"""
Streamlit App Entry Point for AAI Knowledge Graph Dashboard

This script serves as the proper entry point for the Streamlit dashboard.
Run with: streamlit run streamlit_app.py
"""

import os
import sys
from pathlib import Path

# Add current directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

# Load environment variables
try:
    from dotenv import load_dotenv
    env_path = Path(__file__).parent.parent.parent / '.env'
    if env_path.exists():
        load_dotenv(env_path)
except ImportError:
    # Fallback if python-dotenv not available
    pass

def main():
    """Main streamlit app entry point"""
    import streamlit as st
    
    st.set_page_config(
        page_title="AAI Brain Neural Network",
        page_icon="🧠",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("🧠 AAI Brain Neural Network Dashboard")
    st.markdown("*Real-time visualization of AAI's living intelligence with 1,206 neural connections*")
    
    try:
        from aai_visualizer import AAIDashboard
        from neo4j_connector import AAIKnowledgeGraph
        import asyncio
        
        # Initialize knowledge graph
        kg = AAIKnowledgeGraph()
        
        # Create event loop if none exists
        try:
            loop = asyncio.get_event_loop()
        except RuntimeError:
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
        
        # Initialize the knowledge graph connection
        connected = loop.run_until_complete(kg.initialize())
        
        if not connected:
            st.error("❌ Failed to connect to Neo4j database")
            st.error("Please ensure Neo4j is running on bolt://localhost:7687")
            st.code("""
            # Start Neo4j container:
            docker run --name aai-neo4j -p 7474:7474 -p 7687:7687 -d neo4j:latest
            """)
            return
        
        # Initialize dashboard
        dashboard = AAIDashboard(kg)
        
        # Run the dashboard
        dashboard.run_dashboard()
        
    except ImportError as e:
        st.error(f"⚠️ Enhanced Living Intelligence not available - check dependencies")
        st.error(f"🍷 Dashboard initialization failed: {e}")
        st.info("The revolutionary Living Intelligence system requires proper setup.")
        st.code("""
        # To activate Living Intelligence:
        1. Install dependencies: pip install streamlit plotly pandas numpy networkx scikit-learn
        2. Ensure Neo4j is running: docker ps | grep neo4j
        3. Restart dashboard: streamlit run streamlit_app.py
        """)
        st.markdown("🧠 The system will analyze your AAI modules directly from the filesystem if Neo4j is not available.")
        
    except Exception as e:
        st.error(f"❌ Dashboard initialization failed: {e}")
        st.error("Please ensure Neo4j is running and all dependencies are installed.")
        
        # Show system status
        st.subheader("🔧 Troubleshooting")
        st.code(f"""
        Error details: {str(e)}
        
        # To fix this issue:
        1. Ensure Neo4j is running: docker ps | grep neo4j
        2. Check environment variables are loaded
        3. Install dependencies: pip install neo4j streamlit plotly pandas scikit-learn networkx
        4. Restart dashboard: streamlit run streamlit_app.py
        """)

if __name__ == "__main__":
    main()