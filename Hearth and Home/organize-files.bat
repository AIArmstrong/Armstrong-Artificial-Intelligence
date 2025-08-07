@echo off
echo Starting Hearth and Home file organization...

REM Create directory structure
echo Creating organized directory structure...
mkdir "website" 2>nul
mkdir "website\src" 2>nul
mkdir "website\src\pages" 2>nul
mkdir "website\src\scripts" 2>nul
mkdir "website\src\styles" 2>nul
mkdir "website\assets" 2>nul
mkdir "website\deployment" 2>nul
mkdir "website\testing" 2>nul
mkdir "research" 2>nul
mkdir "documentation" 2>nul
mkdir "reviews" 2>nul
mkdir "logs" 2>nul

echo.
echo Moving files to organized structure...

REM Move main website files to website directory
move "..\hearth-home-website\*.html" "website\src\pages\" 2>nul
move "..\hearth-home-website\scripts\*" "website\src\scripts\" 2>nul
move "..\hearth-home-website\styles\*" "website\src\styles\" 2>nul
move "..\hearth-home-website\assets\*" "website\assets\" 2>nul

REM Move deployment files
move "..\hearth-home-website\Dockerfile" "website\deployment\" 2>nul
move "..\hearth-home-website\docker-compose.yml" "website\deployment\" 2>nul
move "..\hearth-home-website\nginx.conf" "website\deployment\" 2>nul
move "..\hearth-home-website\site.conf" "website\deployment\" 2>nul
move "..\hearth-home-website\*.bat" "website\deployment\" 2>nul
move "..\hearth-home-website\*.sh" "website\deployment\" 2>nul

REM Move testing files
move "..\hearth-home-website\*test*.py" "website\testing\" 2>nul
move "..\hearth-home-website\*test*.html" "website\testing\" 2>nul
move "..\hearth-home-website\*TEST*.md" "website\testing\" 2>nul
move "..\hearth-home-website\*.json" "website\testing\" 2>nul

REM Move documentation
move "..\hearth-home-website\README.md" "documentation\" 2>nul
move "..\hearth-home-website\DEPLOYMENT-GUIDE.md" "documentation\" 2>nul
move "..\hearth-home-website\playwright-mcp-integration.md" "documentation\" 2>nul

REM Move reviews
move "..\hearth-home-website\REVIEW-*.md" "reviews\" 2>nul

REM Move research files
xcopy /E /I "..\Research\hearth-home-competitive-analysis" "research\competitive-analysis\" 2>nul
xcopy /E /I "..\Research\stonepropertybuyers-analysis" "research\competitor-analysis\" 2>nul
xcopy /E /I "..\Projects\ideas\synthesis\hearth-home-website-review" "reviews\synthesis\" 2>nul

REM Move situation and area pages
mkdir "website\src\pages\situations" 2>nul
mkdir "website\src\pages\areas" 2>nul
mkdir "website\src\pages\legal" 2>nul

xcopy /E /I "..\hearth-home-website\situations" "website\src\pages\situations\" 2>nul
xcopy /E /I "..\hearth-home-website\areas" "website\src\pages\areas\" 2>nul
xcopy /E /I "..\hearth-home-website\legal" "website\src\pages\legal\" 2>nul

REM Copy the achievement log
copy "..\AI-Intelligence\brain\logs\hearth-home-achievement-log-2025-08-07.md" "logs\" 2>nul

echo.
echo Organization complete!
echo.
echo Directory structure:
echo   Hearth and Home\
echo     ├── website\          (Main website files)
echo     ├── research\         (Competitive analysis)
echo     ├── documentation\    (Project docs)
echo     ├── reviews\          (Agent reviews)
echo     └── logs\             (Achievement logs)
echo.
echo Note: Original files remain in hearth-home-website folder as backup
echo Run 'cleanup-old-structure.bat' to remove originals after verification
pause