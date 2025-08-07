@echo off
REM ==============================================================================
REM Playwright MCP Test Runner for Hearth & Home Website
REM Temporal Orchestration by Chronos
REM ==============================================================================

echo.
echo ========================================================================
echo                   PLAYWRIGHT MCP TEST ORCHESTRATION
echo              Temporal Coordinator: CHRONOS (Divine Authority)
echo ========================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

REM Check if website is running
echo [CHRONOS] Checking website status...
curl -s -o nul -w "%%{http_code}" http://localhost:8080 | findstr /C:"200" >nul
if %errorlevel% neq 0 (
    echo [WARNING] Website not running on localhost:8080
    echo.
    echo Starting website server...
    call start-website.bat
    echo Waiting for server to initialize...
    timeout /t 5 /nobreak >nul
)

REM Create test directories if they don't exist
echo [CHRONOS] Preparing test environment...
if not exist "test-screenshots" mkdir test-screenshots
if not exist "test-reports" mkdir test-reports

REM Clear previous test artifacts (optional)
echo [CHRONOS] Clearing previous test artifacts...
if exist "test-screenshots\*.png" del /q "test-screenshots\*.png" 2>nul

REM Run the Playwright MCP test suite
echo.
echo [CHRONOS] Initiating divine test orchestration...
echo.
echo Agent Deployment:
echo   - HEPHAESTUS (Technical): Confidence 0.85
echo   - GEOMETRIX (Visual): Confidence 0.80
echo   - ARTEMIS (Research): Confidence 0.70
echo.
echo ========================================================================
echo.

REM Execute Python test suite
python playwright-mcp-test-suite.py

REM Check test execution result
if %errorlevel% equ 0 (
    echo.
    echo ========================================================================
    echo [SUCCESS] Test execution completed successfully
    echo.
    
    REM Display report location
    echo Test artifacts generated:
    echo   - Report: playwright-mcp-test-report.json
    echo   - Screenshots: test-screenshots\
    echo.
    
    REM Optionally open the report
    echo Opening test report...
    if exist "playwright-mcp-test-report.json" (
        type playwright-mcp-test-report.json | python -m json.tool > test-reports\formatted-report.json
        echo Formatted report saved to: test-reports\formatted-report.json
    )
) else (
    echo.
    echo ========================================================================
    echo [FAILURE] Test execution encountered errors
    echo Please review the error messages above
    echo.
)

echo.
echo ========================================================================
echo                    TEST ORCHESTRATION COMPLETE
echo ========================================================================
echo.

REM Prompt to view results
choice /C YN /M "Would you like to view the test screenshots"
if %errorlevel% equ 1 (
    explorer test-screenshots
)

echo.
pause