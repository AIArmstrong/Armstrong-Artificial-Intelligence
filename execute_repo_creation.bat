@echo off
REM Chronos Temporal Orchestrator - Direct Windows Execution
REM This batch file bypasses all environment issues

echo ============================================================
echo CHRONOS AUTOMATED REPOSITORY CREATION
echo ============================================================
echo.

cd /d C:\Users\Brandon\AAI\Repo-Seed

echo [PHASE 1] Initializing Git repository...
git init

echo [PHASE 2] Configuring Git...
git config user.name "Brandon"
git config user.email "brandon@example.com"

echo [PHASE 3] Adding files...
git add .

echo [PHASE 4] Creating commit...
git commit -m "Initial commit: Repo-Seed template structure - Chronos Orchestrated"

echo [PHASE 5] Creating GitHub repository and pushing...
gh repo create AI-Armstrong/Repo-Seed --public --source=. --remote=origin --push

echo.
echo ============================================================
echo REPOSITORY CREATION COMPLETE
echo URL: https://github.com/AI-Armstrong/Repo-Seed
echo ============================================================
echo.

git remote -v
git log --oneline -1