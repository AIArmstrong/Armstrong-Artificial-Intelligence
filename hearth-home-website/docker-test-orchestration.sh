#!/bin/bash

# Hearth & Home Docker Testing Orchestration
# Divine coordination for production deployment validation

set -e

# Colors for divine output
CHRONOS='\033[0;35m'
HEPHAESTUS='\033[0;31m'
ARTEMIS='\033[0;32m'
ATHENA='\033[0;34m'
SUCCESS='\033[0;33m'
FAIL='\033[0;31m'
RESET='\033[0m'

echo -e "${CHRONOS}╔══════════════════════════════════════════════════════════════════════╗${RESET}"
echo -e "${CHRONOS}║           🕐 DOCKER TESTING ORCHESTRATION INITIATED 🕐              ║${RESET}"
echo -e "${CHRONOS}║                                                                      ║${RESET}"
echo -e "${CHRONOS}║              Hearth & Home Production Deployment Test               ║${RESET}"
echo -e "${CHRONOS}╚══════════════════════════════════════════════════════════════════════╝${RESET}"
echo

# Test results tracking
TESTS_PASSED=0
TESTS_FAILED=0
TEST_RESULTS=""

# Function to run a test
run_test() {
    local test_name="$1"
    local test_command="$2"
    local agent="$3"
    local agent_color="$4"
    
    echo -e "${agent_color}[${agent}] Testing: ${test_name}${RESET}"
    
    if eval "$test_command" > /dev/null 2>&1; then
        echo -e "${SUCCESS}  ✅ PASSED${RESET}"
        TESTS_PASSED=$((TESTS_PASSED + 1))
        TEST_RESULTS="${TEST_RESULTS}\n✅ ${test_name}"
    else
        echo -e "${FAIL}  ❌ FAILED${RESET}"
        TESTS_FAILED=$((TESTS_FAILED + 1))
        TEST_RESULTS="${TEST_RESULTS}\n❌ ${test_name}"
    fi
    echo
}

# Phase 1: Docker Environment Validation (Hephaestus)
echo -e "${HEPHAESTUS}━━━━━━━━━━━━━━━ HEPHAESTUS: TECHNICAL VALIDATION ━━━━━━━━━━━━━━━${RESET}"
echo

# Check Docker installation
run_test "Docker Installation" "docker --version" "Hephaestus" "$HEPHAESTUS"

# Check Docker Compose
run_test "Docker Compose" "docker-compose --version 2>/dev/null || docker compose version" "Hephaestus" "$HEPHAESTUS"

# Check Dockerfile exists
run_test "Dockerfile Presence" "[ -f Dockerfile ]" "Hephaestus" "$HEPHAESTUS"

# Check nginx configs
run_test "Nginx Configuration" "[ -f nginx.conf ] && [ -f site.conf ]" "Hephaestus" "$HEPHAESTUS"

# Build Docker image
echo -e "${HEPHAESTUS}Building Docker image...${RESET}"
if docker build -t hearth-home:latest . > /dev/null 2>&1; then
    echo -e "${SUCCESS}  ✅ Docker image built successfully${RESET}"
    TESTS_PASSED=$((TESTS_PASSED + 1))
else
    echo -e "${FAIL}  ❌ Docker build failed${RESET}"
    TESTS_FAILED=$((TESTS_FAILED + 1))
fi
echo

# Phase 2: Container Deployment (Artemis)
echo -e "${ARTEMIS}━━━━━━━━━━━━━━━ ARTEMIS: DEPLOYMENT VALIDATION ━━━━━━━━━━━━━━━${RESET}"
echo

# Stop any existing container
docker stop hearth-home-test 2>/dev/null || true
docker rm hearth-home-test 2>/dev/null || true

# Run container
echo -e "${ARTEMIS}Starting container...${RESET}"
if docker run -d --name hearth-home-test \
    -p 8080:80 \
    -p 8443:8443 \
    hearth-home:latest > /dev/null 2>&1; then
    echo -e "${SUCCESS}  ✅ Container started${RESET}"
    TESTS_PASSED=$((TESTS_PASSED + 1))
    
    # Wait for container to be ready
    echo -e "${ARTEMIS}Waiting for container to be ready...${RESET}"
    sleep 5
    
    # Test HTTP endpoint
    run_test "HTTP Endpoint (Port 80)" "curl -s -o /dev/null -w '%{http_code}' http://localhost:8080 | grep -E '(200|301|302)'" "Artemis" "$ARTEMIS"
    
    # Test HTTPS endpoint
    run_test "HTTPS Endpoint (Port 8443)" "curl -k -s -o /dev/null -w '%{http_code}' https://localhost:8443 | grep '200'" "Artemis" "$ARTEMIS"
    
    # Test health endpoint
    run_test "Health Check Endpoint" "curl -k -s https://localhost:8443/health | grep -i 'healthy'" "Artemis" "$ARTEMIS"
    
    # Check container logs
    run_test "Container Logs Clean" "! docker logs hearth-home-test 2>&1 | grep -i error" "Artemis" "$ARTEMIS"
    
else
    echo -e "${FAIL}  ❌ Container failed to start${RESET}"
    TESTS_FAILED=$((TESTS_FAILED + 1))
fi
echo

# Phase 3: Performance & Security (Athena)
echo -e "${ATHENA}━━━━━━━━━━━━━━━ ATHENA: STRATEGIC ASSESSMENT ━━━━━━━━━━━━━━━${RESET}"
echo

# Test SSL certificate
run_test "SSL Certificate Present" "docker exec hearth-home-test ls /etc/nginx/ssl/hearth-home.crt" "Athena" "$ATHENA"

# Test response times
echo -e "${ATHENA}Testing response times...${RESET}"
RESPONSE_TIME=$(curl -k -s -o /dev/null -w '%{time_total}' https://localhost:8443 2>/dev/null || echo "999")
if (( $(echo "$RESPONSE_TIME < 2" | bc -l) )); then
    echo -e "${SUCCESS}  ✅ Response time: ${RESPONSE_TIME}s (Good)${RESET}"
    TESTS_PASSED=$((TESTS_PASSED + 1))
else
    echo -e "${FAIL}  ❌ Response time: ${RESPONSE_TIME}s (Slow)${RESET}"
    TESTS_FAILED=$((TESTS_FAILED + 1))
fi
echo

# Test resource usage
echo -e "${ATHENA}Checking resource usage...${RESET}"
MEMORY_USAGE=$(docker stats hearth-home-test --no-stream --format "{{.MemUsage}}" | cut -d'/' -f1)
echo -e "${SUCCESS}  Memory usage: ${MEMORY_USAGE}${RESET}"
echo

# Test nginx configuration
run_test "Nginx Config Valid" "docker exec hearth-home-test nginx -t" "Athena" "$ATHENA"

# Test static files serving
run_test "Static Files Serving" "curl -k -s https://localhost:8443/styles/modern-hearth.css | grep -q 'fire-ember'" "Athena" "$ATHENA"

# Cleanup
echo -e "${CHRONOS}Cleaning up test container...${RESET}"
docker stop hearth-home-test > /dev/null 2>&1
docker rm hearth-home-test > /dev/null 2>&1

# Final Report
echo
echo -e "${CHRONOS}╔══════════════════════════════════════════════════════════════════════╗${RESET}"
echo -e "${CHRONOS}║                    🏆 DOCKER TESTING COMPLETE 🏆                    ║${RESET}"
echo -e "${CHRONOS}╚══════════════════════════════════════════════════════════════════════╝${RESET}"
echo

TOTAL_TESTS=$((TESTS_PASSED + TESTS_FAILED))
SUCCESS_RATE=$((TESTS_PASSED * 100 / TOTAL_TESTS))

echo -e "📊 ${CHRONOS}Testing Metrics:${RESET}"
echo -e "  • Total Tests: ${TOTAL_TESTS}"
echo -e "  • Passed: ${SUCCESS}${TESTS_PASSED}${RESET}"
echo -e "  • Failed: ${FAIL}${TESTS_FAILED}${RESET}"
echo -e "  • Success Rate: ${SUCCESS_RATE}%"
echo
echo -e "📝 ${CHRONOS}Test Results:${RESET}"
echo -e "$TEST_RESULTS"
echo

if [ $TESTS_FAILED -eq 0 ]; then
    echo -e "${SUCCESS}════════════════════════════════════════════════════════════════════════${RESET}"
    echo -e "${SUCCESS}     ✅ ALL TESTS PASSED - PRODUCTION READY FOR DEPLOYMENT!${RESET}"
    echo -e "${SUCCESS}════════════════════════════════════════════════════════════════════════${RESET}"
else
    echo -e "${FAIL}════════════════════════════════════════════════════════════════════════${RESET}"
    echo -e "${FAIL}     ⚠️  SOME TESTS FAILED - REVIEW REQUIRED${RESET}"
    echo -e "${FAIL}════════════════════════════════════════════════════════════════════════${RESET}"
fi

echo
echo -e "${CHRONOS}Docker image ready: hearth-home:latest${RESET}"
echo -e "${CHRONOS}To deploy: docker run -d -p 443:8443 -p 80:80 hearth-home:latest${RESET}"