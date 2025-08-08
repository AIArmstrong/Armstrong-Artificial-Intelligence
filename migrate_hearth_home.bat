@echo off
echo ============================================================
echo Starting Hearth and Home Migration to Master-Real-Estate-Hub
echo ============================================================

REM Create destination directories
echo.
echo Creating destination directories...
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website" 2>nul
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\areas" 2>nul
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\situations" 2>nul
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\legal" 2>nul
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\scripts" 2>nul
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\styles" 2>nul
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\assets" 2>nul
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\02-Research-Analysis\Hearth-Home" 2>nul
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\playwright-tests" 2>nul
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\test-reports" 2>nul
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\docker-config" 2>nul
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\06-Archive-Legacy\Hearth-And-Home-Original" 2>nul
mkdir "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\06-Archive-Legacy\Hearth-And-Home-Original\website" 2>nul

echo.
echo Migrating hearth-home-website files...

REM Move HTML files
xcopy /Y "C:\Users\Brandon\AAI\hearth-home-website\*.html" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\" >nul 2>&1

REM Move areas folder
xcopy /Y /S "C:\Users\Brandon\AAI\hearth-home-website\areas\*.*" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\areas\" >nul 2>&1

REM Move situations folder
xcopy /Y /S "C:\Users\Brandon\AAI\hearth-home-website\situations\*.*" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\situations\" >nul 2>&1

REM Move legal folder
xcopy /Y /S "C:\Users\Brandon\AAI\hearth-home-website\legal\*.*" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\legal\" >nul 2>&1

REM Move scripts folder
xcopy /Y /S "C:\Users\Brandon\AAI\hearth-home-website\scripts\*.*" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\scripts\" >nul 2>&1

REM Move styles folder
xcopy /Y /S "C:\Users\Brandon\AAI\hearth-home-website\styles\*.*" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\styles\" >nul 2>&1

REM Move assets folder
xcopy /Y /S "C:\Users\Brandon\AAI\hearth-home-website\assets\*.*" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\assets\" >nul 2>&1

REM Move documentation files
xcopy /Y "C:\Users\Brandon\AAI\hearth-home-website\*.md" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\" >nul 2>&1

REM Move Docker and config files
copy /Y "C:\Users\Brandon\AAI\hearth-home-website\Dockerfile" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\" >nul 2>&1
copy /Y "C:\Users\Brandon\AAI\hearth-home-website\docker-compose.yml" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\" >nul 2>&1
copy /Y "C:\Users\Brandon\AAI\hearth-home-website\nginx.conf" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\" >nul 2>&1
copy /Y "C:\Users\Brandon\AAI\hearth-home-website\site.conf" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\" >nul 2>&1
copy /Y "C:\Users\Brandon\AAI\hearth-home-website\package.json" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\" >nul 2>&1
copy /Y "C:\Users\Brandon\AAI\hearth-home-website\*.bat" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website\" >nul 2>&1

REM Move testing files
xcopy /Y "C:\Users\Brandon\AAI\hearth-home-website\*playwright*.py" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\playwright-tests\" >nul 2>&1
xcopy /Y "C:\Users\Brandon\AAI\hearth-home-website\*test*.py" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\playwright-tests\" >nul 2>&1
xcopy /Y "C:\Users\Brandon\AAI\hearth-home-website\*divine*.py" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\playwright-tests\" >nul 2>&1
xcopy /Y "C:\Users\Brandon\AAI\hearth-home-website\execute-mcp-tests.py" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\playwright-tests\" >nul 2>&1
xcopy /Y "C:\Users\Brandon\AAI\hearth-home-website\run-playwright-tests.*" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\playwright-tests\" >nul 2>&1
xcopy /Y "C:\Users\Brandon\AAI\hearth-home-website\docker-test-orchestration.sh" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\docker-config\" >nul 2>&1
xcopy /Y "C:\Users\Brandon\AAI\hearth-home-website\*test*.html" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\playwright-tests\" >nul 2>&1

REM Move test reports
copy /Y "C:\Users\Brandon\AAI\hearth-home-website\MCP-TEST-EXECUTION-RESULTS.json" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\test-reports\" >nul 2>&1
copy /Y "C:\Users\Brandon\AAI\hearth-home-website\PLAYWRIGHT-MCP-TESTING-REPORT.md" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\test-reports\" >nul 2>&1
copy /Y "C:\Users\Brandon\AAI\hearth-home-website\playwright-mcp-integration.md" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home\test-reports\" >nul 2>&1

echo.
echo Migrating 'Hearth and Home' archive files...

REM Archive organization files
xcopy /Y "C:\Users\Brandon\AAI\Hearth and Home\*.md" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\06-Archive-Legacy\Hearth-And-Home-Original\" >nul 2>&1
xcopy /Y "C:\Users\Brandon\AAI\Hearth and Home\*.bat" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\06-Archive-Legacy\Hearth-And-Home-Original\" >nul 2>&1
xcopy /Y "C:\Users\Brandon\AAI\Hearth and Home\*.py" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\06-Archive-Legacy\Hearth-And-Home-Original\" >nul 2>&1

REM Archive website folder
xcopy /Y /S /E "C:\Users\Brandon\AAI\Hearth and Home\website\*.*" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\06-Archive-Legacy\Hearth-And-Home-Original\website\" >nul 2>&1

REM Copy PROJECT-SUMMARY.md to Research area
copy /Y "C:\Users\Brandon\AAI\Hearth and Home\PROJECT-SUMMARY.md" "C:\Users\Brandon\AAI\Master-Real-Estate-Hub\02-Research-Analysis\Hearth-Home\" >nul 2>&1

echo.
echo ============================================================
echo MIGRATION COMPLETE
echo ============================================================
echo.
echo Files have been migrated to:
echo - 01-Active-Projects\Hearth-Home-Website\ (Main website files)
echo - 02-Research-Analysis\Hearth-Home\ (Research documentation)
echo - 05-Testing-Infrastructure\Hearth-Home\ (Testing files)
echo - 06-Archive-Legacy\Hearth-And-Home-Original\ (Legacy files)
echo.
pause