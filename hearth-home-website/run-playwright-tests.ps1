# ==============================================================================
# Playwright MCP Test Runner for Hearth & Home Website (PowerShell Edition)
# Temporal Orchestration by Chronos with Divine Precision
# ==============================================================================

param(
    [switch]$SkipServerCheck = $false,
    [switch]$KeepArtifacts = $false,
    [switch]$Headless = $false,
    [string]$Browser = "all",  # all, chromium, firefox, webkit
    [switch]$QuickTest = $false  # Run subset of tests for quick validation
)

# Divine color configuration
function Write-Divine {
    param([string]$Message, [string]$Type = "Info")
    
    switch ($Type) {
        "Chronos" { Write-Host $Message -ForegroundColor Magenta }
        "Hephaestus" { Write-Host $Message -ForegroundColor Red }
        "Geometrix" { Write-Host $Message -ForegroundColor Cyan }
        "Artemis" { Write-Host $Message -ForegroundColor Green }
        "Success" { Write-Host $Message -ForegroundColor Yellow }
        "Error" { Write-Host $Message -ForegroundColor DarkRed }
        "Warning" { Write-Host $Message -ForegroundColor DarkYellow }
        default { Write-Host $Message -ForegroundColor White }
    }
}

# Header
Clear-Host
Write-Host "=" * 80 -ForegroundColor Magenta
Write-Divine "                   PLAYWRIGHT MCP TEST ORCHESTRATION" "Chronos"
Write-Divine "              Temporal Coordinator: CHRONOS (Divine Authority)" "Chronos"
Write-Host "=" * 80 -ForegroundColor Magenta
Write-Host ""

# Check Python installation
Write-Divine "[CHRONOS] Verifying Python installation..." "Chronos"
$pythonVersion = python --version 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Divine "[ERROR] Python is not installed or not in PATH" "Error"
    Write-Divine "Please install Python 3.8+ from https://www.python.org" "Warning"
    Read-Host "Press Enter to exit"
    exit 1
}
Write-Divine "  Found: $pythonVersion" "Success"

# Check website status
if (-not $SkipServerCheck) {
    Write-Divine "[CHRONOS] Checking website status..." "Chronos"
    try {
        $response = Invoke-WebRequest -Uri "http://localhost:8080" -UseBasicParsing -TimeoutSec 2
        if ($response.StatusCode -eq 200) {
            Write-Divine "  Website is running on localhost:8080" "Success"
        }
    } catch {
        Write-Divine "  Website not detected on localhost:8080" "Warning"
        Write-Divine "  Starting website server..." "Chronos"
        
        if (Test-Path ".\start-website.bat") {
            Start-Process -FilePath ".\start-website.bat" -WindowStyle Minimized
            Write-Divine "  Waiting for server initialization..." "Info"
            Start-Sleep -Seconds 5
        } else {
            Write-Divine "  start-website.bat not found" "Error"
        }
    }
}

# Prepare test environment
Write-Divine "[CHRONOS] Preparing divine test environment..." "Chronos"

# Create directories
$directories = @("test-screenshots", "test-reports", "test-artifacts")
foreach ($dir in $directories) {
    if (-not (Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir | Out-Null
        Write-Divine "  Created: $dir" "Info"
    }
}

# Clear previous artifacts if requested
if (-not $KeepArtifacts) {
    Write-Divine "[CHRONOS] Clearing previous test artifacts..." "Chronos"
    Get-ChildItem -Path "test-screenshots" -Filter "*.png" -ErrorAction SilentlyContinue | Remove-Item -Force
    Get-ChildItem -Path "test-reports" -Filter "*.json" -ErrorAction SilentlyContinue | Remove-Item -Force
    Write-Divine "  Artifacts cleared" "Info"
}

# Display agent configuration
Write-Host ""
Write-Divine "Agent Deployment Configuration:" "Chronos"
Write-Divine "  HEPHAESTUS (Technical Testing): Confidence 0.85" "Hephaestus"
Write-Divine "  GEOMETRIX (Visual Validation): Confidence 0.80" "Geometrix"  
Write-Divine "  ARTEMIS (Best Practices): Confidence 0.70" "Artemis"
Write-Host ""

# Set environment variables for test configuration
$env:PLAYWRIGHT_HEADLESS = if ($Headless) { "true" } else { "false" }
$env:PLAYWRIGHT_BROWSERS = $Browser
$env:PLAYWRIGHT_QUICK_TEST = if ($QuickTest) { "true" } else { "false" }

Write-Host "=" * 80 -ForegroundColor Magenta
Write-Host ""

# Execute test suite
Write-Divine "[CHRONOS] Initiating divine test orchestration..." "Chronos"
Write-Host ""

$testStartTime = Get-Date
$testResult = python playwright-mcp-test-suite.py
$testExitCode = $LASTEXITCODE
$testDuration = (Get-Date) - $testStartTime

Write-Host ""
Write-Host "=" * 80 -ForegroundColor Magenta

if ($testExitCode -eq 0) {
    Write-Divine "[SUCCESS] Test execution completed successfully" "Success"
    Write-Divine "Total Duration: $($testDuration.ToString('mm\:ss'))" "Info"
    Write-Host ""
    
    # Parse and display test results
    if (Test-Path "playwright-mcp-test-report.json") {
        $report = Get-Content "playwright-mcp-test-report.json" | ConvertFrom-Json
        
        Write-Divine "Test Summary:" "Chronos"
        Write-Divine "  Total Tests: $($report.test_summary.total_tests)" "Info"
        Write-Divine "  Passed: $($report.test_summary.passed)" "Success"
        Write-Divine "  Failed: $($report.test_summary.failed)" "Error"
        Write-Divine "  Success Rate: $($report.test_summary.success_rate)" "Info"
        Write-Divine "  Divine Assessment: $($report.divine_assessment.overall_grade)" "Chronos"
        
        # Copy report to timestamped file
        $timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
        $reportPath = "test-reports\report_$timestamp.json"
        Copy-Item "playwright-mcp-test-report.json" $reportPath
        Write-Divine "  Report saved: $reportPath" "Info"
    }
} else {
    Write-Divine "[FAILURE] Test execution encountered errors" "Error"
    Write-Divine "Exit Code: $testExitCode" "Error"
    Write-Divine "Please review the error messages above" "Warning"
}

Write-Host ""
Write-Host "=" * 80 -ForegroundColor Magenta
Write-Divine "                    TEST ORCHESTRATION COMPLETE" "Chronos"
Write-Host "=" * 80 -ForegroundColor Magenta
Write-Host ""

# Offer to view artifacts
$viewScreenshots = Read-Host "Would you like to view test screenshots? (Y/N)"
if ($viewScreenshots -eq 'Y' -or $viewScreenshots -eq 'y') {
    Start-Process explorer.exe -ArgumentList "test-screenshots"
}

$viewReport = Read-Host "Would you like to open the test report? (Y/N)"
if ($viewReport -eq 'Y' -or $viewReport -eq 'y') {
    if (Test-Path "playwright-mcp-test-report.json") {
        # Format JSON for better readability
        $report = Get-Content "playwright-mcp-test-report.json" | ConvertFrom-Json
        $formattedReport = $report | ConvertTo-Json -Depth 10
        $formattedPath = "test-reports\formatted_report_$(Get-Date -Format 'yyyyMMdd_HHmmss').json"
        $formattedReport | Out-File $formattedPath
        Start-Process notepad.exe -ArgumentList $formattedPath
    }
}

Write-Host ""
Write-Divine "Divine orchestration complete. May your tests be forever passing." "Chronos"
Read-Host "Press Enter to exit"