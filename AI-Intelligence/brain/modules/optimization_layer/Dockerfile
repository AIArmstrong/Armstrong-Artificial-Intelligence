# Dockerfile for Phase 3 Optimization Systems
# B-MAD Enhanced Production Deployment

FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    make \
    libffi-dev \
    libssl-dev \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p /app/logs /app/cache /app/context /app/learning

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV AAI_LOG_LEVEL=INFO
ENV AAI_CACHE_DIR=/app/cache
ENV AAI_CONTEXT_DIR=/app/context
ENV AAI_LEARNING_DIR=/app/learning

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "from production_deployment_framework import ProductionDeploymentFramework; framework = ProductionDeploymentFramework(); print(framework.get_health_endpoint())"

# Run tests by default (can be overridden)
CMD ["python", "-m", "pytest", "tests/", "-v", "--tb=short"]