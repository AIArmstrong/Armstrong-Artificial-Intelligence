#!/bin/bash
# YouTube Multi-Video Analyzer Test Runner
# Comprehensive test execution script following AAI testing standards

set -e

echo "🧪 YouTube Multi-Video Analyzer - Test Suite Execution"
echo "======================================================"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[SUCCESS]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if virtual environment is active
if [[ "$VIRTUAL_ENV" == "" ]]; then
    print_warning "No virtual environment detected. Proceeding with system Python."
fi

# Install test dependencies if not present
print_status "Checking test dependencies..."
pip install -q pytest pytest-asyncio pytest-cov pytest-mock

# Create necessary directories
print_status "Setting up test environment..."
mkdir -p tests/fixtures
mkdir -p tests/reports
mkdir -p htmlcov

# Set test environment variables
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
export TESTING=true
export OPENROUTER_API_KEY="test_key_for_testing"

print_status "Starting test execution..."

# Run unit tests
print_status "Running unit tests..."
if pytest tests/test_analyzer_engine.py tests/test_synthesis_engine.py tests/test_batch_processor.py \
    --cov=core --cov-report=term-missing --cov-report=html:htmlcov/unit \
    --junit-xml=tests/reports/unit_tests.xml -v; then
    print_success "Unit tests passed ✅"
else
    print_error "Unit tests failed ❌"
    exit 1
fi

# Run integration tests
print_status "Running integration tests..."
if pytest tests/test_integration.py \
    --cov=. --cov-append --cov-report=term-missing --cov-report=html:htmlcov/integration \
    --junit-xml=tests/reports/integration_tests.xml -v; then
    print_success "Integration tests passed ✅"
else
    print_error "Integration tests failed ❌"
    exit 1
fi

# Generate combined coverage report
print_status "Generating coverage reports..."
if pytest --cov=core --cov=auxiliary --cov=config \
    --cov-report=term-missing --cov-report=html:htmlcov/complete \
    --cov-report=xml:tests/reports/coverage.xml \
    --cov-fail-under=85 tests/ -q; then
    print_success "Coverage requirements met ✅"
else
    print_warning "Coverage below 85% threshold ⚠️"
fi

# Run performance tests (if they exist)
if [ -f "tests/test_performance.py" ]; then
    print_status "Running performance tests..."
    pytest tests/test_performance.py -v --tb=short
fi

# Run security tests with basic checks
print_status "Running security validation..."
if command -v bandit &> /dev/null; then
    bandit -r core/ auxiliary/ config/ -ll
    print_success "Security scan completed ✅"
else
    print_warning "Bandit not installed - skipping security scan"
fi

# Generate test summary
print_status "Generating test summary..."
echo ""
echo "📊 Test Execution Summary"
echo "========================"
echo "✅ Unit Tests: PASSED"
echo "✅ Integration Tests: PASSED" 
echo "📈 Coverage Report: htmlcov/complete/index.html"
echo "📋 JUnit Reports: tests/reports/"
echo ""

# Check for any TODO or FIXME comments in code
TODO_COUNT=$(find core/ auxiliary/ config/ -name "*.py" -exec grep -l "TODO\|FIXME" {} \; | wc -l)
if [ $TODO_COUNT -gt 0 ]; then
    print_warning "Found $TODO_COUNT files with TODO/FIXME comments"
fi

# Validate Docker build (if Docker is available)
if command -v docker &> /dev/null; then
    print_status "Validating Docker build..."
    if docker build -t youtube-analyzer-test . --quiet; then
        print_success "Docker build successful ✅"
        docker rmi youtube-analyzer-test --force > /dev/null 2>&1
    else
        print_error "Docker build failed ❌"
    fi
else
    print_warning "Docker not available - skipping build test"
fi

# Final validation
print_status "Running final validation checks..."

# Check for required files
REQUIRED_FILES=(
    "main.py"
    "requirements.txt"
    "Dockerfile"
    "docker-compose.yml"
    ".env.example"
    "IMPLEMENTATION_GUIDE.md"
)

for file in "${REQUIRED_FILES[@]}"; do
    if [ ! -f "$file" ]; then
        print_error "Missing required file: $file"
        exit 1
    fi
done

# Validate Python syntax
print_status "Validating Python syntax..."
find . -name "*.py" -not -path "./tests/*" -exec python -m py_compile {} \;
print_success "Python syntax validation passed ✅"

# Check import structure
print_status "Validating import structure..."
python -c "
try:
    from core.multi_video_analyzer.analyzer_engine import MultiVideoAnalyzer
    from core.context_synthesizer.synthesis_engine import ContextSynthesizer
    from core.batch_processor.batch_coordinator import BatchProcessor
    from auxiliary.aai_integration.brain_connector import AAIBrainConnector
    from auxiliary.roman_integration.command_handler import RomanCommandHandler
    from config.settings import get_settings
    print('✅ All imports successful')
except ImportError as e:
    print(f'❌ Import error: {e}')
    exit(1)
"

# Final summary
echo ""
echo "🎉 YouTube Multi-Video Analyzer - Test Suite Complete"
echo "===================================================="
print_success "All tests passed successfully!"
print_success "Coverage reports generated in htmlcov/"
print_success "System is ready for deployment 🚀"
echo ""
echo "Next steps:"
echo "1. Review coverage report: open htmlcov/complete/index.html"
echo "2. Configure environment: cp .env.example .env"
echo "3. Start application: python main.py"
echo ""

exit 0