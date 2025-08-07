@echo off
echo.
echo ================================================================
echo                    🏠 HEARTH & HOME WEBSITE
echo                 Professional Real Estate Platform
echo ================================================================
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Docker is not installed or not in PATH
    echo Please install Docker Desktop from https://www.docker.com/products/docker-desktop
    echo.
    pause
    exit /b 1
)

echo ✅ Docker is available
echo.

REM Navigate to project directory
cd /d "%~dp0"

echo 🔨 Building Hearth & Home website...
echo.

REM Build and start the website
docker-compose up --build -d

if %errorlevel% equ 0 (
    echo.
    echo ================================================================
    echo                    🎉 WEBSITE IS READY!
    echo ================================================================
    echo.
    echo 🌐 Website URLs:
    echo    • HTTPS (Primary): https://localhost:8443
    echo    • HTTP (Redirects): http://localhost
    echo.
    echo 📊 Management:
    echo    • Health Check: https://localhost:8443/health
    echo    • View Logs: docker-compose logs -f
    echo    • Stop Website: docker-compose down
    echo.
    echo 🔍 Testing:
    echo    • Form submissions work (demo mode)
    echo    • Mobile responsive design
    echo    • SSL certificate (self-signed for development)
    echo.
    echo ================================================================
    echo.
    echo Opening website in your default browser...
    start https://localhost:8443
    echo.
    echo Press any key to view logs, or close this window...
    pause >nul
    
    echo.
    echo 📋 Viewing container logs (Ctrl+C to exit):
    docker-compose logs -f
    
) else (
    echo.
    echo ❌ Failed to start website
    echo Please check the error messages above
    echo.
    pause
    exit /b 1
)