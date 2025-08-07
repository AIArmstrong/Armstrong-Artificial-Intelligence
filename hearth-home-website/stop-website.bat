@echo off
echo.
echo ================================================================
echo                 🛑 STOPPING HEARTH & HOME WEBSITE
echo ================================================================
echo.

REM Navigate to project directory
cd /d "%~dp0"

echo 🔨 Stopping containers...
docker-compose down

if %errorlevel% equ 0 (
    echo.
    echo ✅ Website stopped successfully
    echo.
    echo To start again, run: start-website.bat
    echo To clean up everything, run: docker-compose down -v --rmi all
    echo.
) else (
    echo.
    echo ❌ Error stopping website
    echo Please check for any error messages above
    echo.
)

echo.
pause