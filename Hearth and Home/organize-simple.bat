@echo off
echo ========================================
echo Hearth and Home Website Organization
echo ========================================
echo.

REM Set paths
set SOURCE=C:\Users\Brandon\AAI\hearth-home-website
set TARGET=C:\Users\Brandon\AAI\Hearth and Home\website

echo Creating directory structure...

REM Create main directories
mkdir "%TARGET%\src\pages" 2>nul
mkdir "%TARGET%\src\pages\areas" 2>nul
mkdir "%TARGET%\src\pages\situations" 2>nul
mkdir "%TARGET%\src\pages\legal" 2>nul
mkdir "%TARGET%\src\scripts" 2>nul
mkdir "%TARGET%\src\styles" 2>nul
mkdir "%TARGET%\src\assets" 2>nul
mkdir "%TARGET%\deployment" 2>nul
mkdir "%TARGET%\testing" 2>nul
mkdir "%TARGET%\documentation" 2>nul
mkdir "%TARGET%\backup-original" 2>nul

echo.
echo Copying HTML pages...

REM Copy main HTML pages
copy "%SOURCE%\index.html" "%TARGET%\src\pages\" >nul 2>&1
copy "%SOURCE%\about.html" "%TARGET%\src\pages\" >nul 2>&1
copy "%SOURCE%\faq.html" "%TARGET%\src\pages\" >nul 2>&1
copy "%SOURCE%\how-it-works.html" "%TARGET%\src\pages\" >nul 2>&1
copy "%SOURCE%\why-choose-us.html" "%TARGET%\src\pages\" >nul 2>&1
copy "%SOURCE%\404.html" "%TARGET%\src\pages\" >nul 2>&1
copy "%SOURCE%\50x.html" "%TARGET%\src\pages\" >nul 2>&1
copy "%SOURCE%\browser-test-suite.html" "%TARGET%\src\pages\" >nul 2>&1
copy "%SOURCE%\test-complete.html" "%TARGET%\src\pages\" >nul 2>&1

echo Copying area pages...

REM Copy area pages
copy "%SOURCE%\areas\austin.html" "%TARGET%\src\pages\areas\" >nul 2>&1

echo Copying situation pages...

REM Copy situation pages
copy "%SOURCE%\situations\*.html" "%TARGET%\src\pages\situations\" >nul 2>&1

echo Copying legal pages...

REM Copy legal pages
copy "%SOURCE%\legal\*.html" "%TARGET%\src\pages\legal\" >nul 2>&1

echo Copying scripts...

REM Copy scripts
copy "%SOURCE%\scripts\*.js" "%TARGET%\src\scripts\" >nul 2>&1

echo Copying styles...

REM Copy styles
copy "%SOURCE%\styles\*.css" "%TARGET%\src\styles\" >nul 2>&1

echo Copying assets...

REM Copy assets
copy "%SOURCE%\assets\favicon.svg" "%TARGET%\src\assets\" >nul 2>&1

echo Copying deployment files...

REM Copy deployment files
copy "%SOURCE%\Dockerfile" "%TARGET%\deployment\" >nul 2>&1
copy "%SOURCE%\docker-compose.yml" "%TARGET%\deployment\" >nul 2>&1
copy "%SOURCE%\nginx.conf" "%TARGET%\deployment\" >nul 2>&1
copy "%SOURCE%\site.conf" "%TARGET%\deployment\" >nul 2>&1
copy "%SOURCE%\package.json" "%TARGET%\deployment\" >nul 2>&1
copy "%SOURCE%\*.bat" "%TARGET%\deployment\" >nul 2>&1
copy "%SOURCE%\*.sh" "%TARGET%\deployment\" >nul 2>&1
copy "%SOURCE%\DEPLOYMENT-GUIDE.md" "%TARGET%\deployment\" >nul 2>&1

echo Copying testing files...

REM Copy testing files
copy "%SOURCE%\*test*.py" "%TARGET%\testing\" >nul 2>&1
copy "%SOURCE%\*TEST*.md" "%TARGET%\testing\" >nul 2>&1
copy "%SOURCE%\*Test*.json" "%TARGET%\testing\" >nul 2>&1
copy "%SOURCE%\playwright*.py" "%TARGET%\testing\" >nul 2>&1
copy "%SOURCE%\divine*.py" "%TARGET%\testing\" >nul 2>&1
copy "%SOURCE%\execute*.py" "%TARGET%\testing\" >nul 2>&1
copy "%SOURCE%\run-playwright*.bat" "%TARGET%\testing\" >nul 2>&1
copy "%SOURCE%\run-playwright*.ps1" "%TARGET%\testing\" >nul 2>&1

echo Copying documentation...

REM Copy documentation
copy "%SOURCE%\README.md" "%TARGET%\documentation\" >nul 2>&1
copy "%SOURCE%\REVIEW*.md" "%TARGET%\documentation\" >nul 2>&1
copy "%SOURCE%\*REPORT*.md" "%TARGET%\documentation\" >nul 2>&1
copy "%SOURCE%\*SUMMARY*.md" "%TARGET%\documentation\" >nul 2>&1

echo.
echo ========================================
echo Organization Complete!
echo ========================================
echo.
echo Files have been organized into:
echo %TARGET%
echo.
echo IMPORTANT NEXT STEPS:
echo 1. Update path references in HTML files
echo 2. Test the website from new location
echo 3. Verify all links work properly
echo 4. Original files remain in: %SOURCE%
echo.
pause