#!/bin/bash

# Load environment variables
export NEO4J_URI="bolt://localhost:7687"
export NEO4J_USERNAME="neo4j"
export NEO4J_PASSWORD="c9T3iuQQrb8rpSis9gMJfL_3t8Ugk7IU9IdFggVinIA"
export AAI_ROOT_PATH="/mnt/c/Users/Brandon/AAI"

# Start Streamlit dashboard
echo "Starting AAI Knowledge Graph Dashboard..."
echo "Dashboard will be available at: http://localhost:8501"

streamlit run streamlit_app.py --server.port 8501 --server.headless true