# AAI Development Container
FROM python:3.12-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    curl \
    wget \
    vim \
    htop \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Docker CLI
RUN curl -fsSL https://get.docker.com | sh

# Set working directory
WORKDIR /workspace

# Copy requirements if exists
COPY requirements.txt* ./

# Install Python dependencies
RUN pip install --upgrade pip && \
    if [ -f requirements.txt ]; then pip install -r requirements.txt; fi

# Install common development packages
RUN pip install \
    pytest \
    black \
    ruff \
    ipython \
    jupyter \
    requests \
    python-dotenv \
    pydantic

# Create non-root user
RUN useradd -m -s /bin/bash developer && \
    usermod -aG docker developer

USER developer

# Set up Git (will be overridden by user config)
RUN git config --global user.name "AAI Developer" && \
    git config --global user.email "developer@aai.local"

# Default command
CMD ["bash"]