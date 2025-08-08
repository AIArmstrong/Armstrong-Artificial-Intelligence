@echo off
echo Creating Master Real Estate Hub folder structure...
echo.

REM Execute the PowerShell script
powershell -ExecutionPolicy Bypass -File "C:\Users\Brandon\AAI\create_real_estate_hub.ps1"

echo.
echo Process complete. Press any key to exit...
pause > nul