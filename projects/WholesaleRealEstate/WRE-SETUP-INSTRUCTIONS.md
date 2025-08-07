# WRE System Setup Instructions

## Prerequisites
- Python 3.11+
- Docker & Docker Compose
- N8N instance (local or cloud)
- AAI system access

## Installation Steps

### 1. Environment Setup
```bash
# Navigate to project directory
cd /mnt/c/Users/Brandon/AAI/Projects/WholesaleRealEstate

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration
```bash
# Copy environment template
cp .env.example .env

# Edit configuration
nano system-config/settings.local.json
```

### 3. Database Setup
```bash
# Initialize database
python scripts/init_database.py

# Run migrations
python scripts/migrate.py
```

### 4. N8N Workflow Import
```bash
# Import workflows to N8N
python scripts/import_workflows.py

# Verify workflow activation
python scripts/verify_workflows.py
```

### 5. Testing
```bash
# Run unit tests
pytest tests/unit/

# Run integration tests
pytest tests/integration/

# Full test suite
pytest --cov=implementation tests/
```

### 6. Launch System
```bash
# Start all services
docker-compose up -d

# Verify system health
python scripts/health_check.py
```

## Configuration Details

### API Keys Required
- MLS API credentials
- Twilio account (SMS/Voice)
- SendGrid API key (Email)
- Google Maps API (Property data)

### Database Configuration
- PostgreSQL 14+ recommended
- Redis for caching
- ElasticSearch for search

### N8N Configuration
- Webhook URLs for triggers
- Credential setup for integrations
- Workflow variable configuration

## Verification Checklist
- [ ] All dependencies installed
- [ ] Database connected
- [ ] N8N workflows active
- [ ] API integrations verified
- [ ] Tests passing
- [ ] Documentation accessible

## Support
Refer to main AAI documentation at `/mnt/c/Users/Brandon/AAI/CLAUDE.md`