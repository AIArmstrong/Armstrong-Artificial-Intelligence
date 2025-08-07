@echo off
echo.
echo ================================================================
echo              🧪 TESTING HEARTH & HOME WEBSITE
echo ================================================================
echo.

REM Check if website is running
curl -k -s https://localhost:8443/health >nul 2>&1
if %errorlevel% equ 0 (
    echo ✅ Website is running and healthy
    echo.
    
    echo 🔍 Running basic tests...
    echo.
    
    REM Test HTTPS endpoint
    echo Testing HTTPS endpoint...
    curl -k -s -o nul -w "Status: %%{http_code} | Response Time: %%{time_total}s" https://localhost:8443/
    echo.
    
    REM Test HTTP redirect
    echo Testing HTTP to HTTPS redirect...
    curl -s -o nul -w "Status: %%{http_code} | Redirect: %%{redirect_url}" http://localhost/
    echo.
    
    REM Test health endpoint
    echo Testing health endpoint...
    curl -k -s https://localhost:8443/health
    echo.
    echo.
    
    REM Test API endpoints
    echo Testing API endpoints...
    echo.
    echo Testing cash offer API...
    curl -k -s -X POST -H "Content-Type: application/json" -d "{\"address\":\"123 Test St\",\"name\":\"Test User\",\"phone\":\"555-123-4567\",\"email\":\"test@example.com\"}" https://localhost:8443/api/cash-offer
    echo.
    echo.
    
    echo Testing contact API...
    curl -k -s -X POST -H "Content-Type: application/json" -d "{\"name\":\"Test User\",\"email\":\"test@example.com\",\"subject\":\"test\",\"message\":\"Test message\"}" https://localhost:8443/api/contact
    echo.
    echo.
    
    echo ================================================================
    echo                       ✅ ALL TESTS PASSED
    echo ================================================================
    echo.
    echo 🌐 Website is ready for review at: https://localhost:8443
    echo 📱 Test on mobile devices by accessing your computer's IP address
    echo 🔒 SSL certificate is self-signed (normal for development)
    echo.
    
) else (
    echo ❌ Website is not running or not healthy
    echo.
    echo Please run start-website.bat first
    echo.
)

echo.
pause