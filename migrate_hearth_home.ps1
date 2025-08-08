# Hearth and Home Migration Script
# PowerShell script to migrate all files to Master-Real-Estate-Hub

Write-Host "============================================================" -ForegroundColor Cyan
Write-Host "Starting Hearth and Home Migration to Master-Real-Estate-Hub" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan

# Define paths
$BasePath = "C:\Users\Brandon\AAI"
$PrimarySource = "$BasePath\hearth-home-website"
$SecondarySource = "$BasePath\Hearth and Home"

# Destination paths
$ActiveDest = "$BasePath\Master-Real-Estate-Hub\01-Active-Projects\Hearth-Home-Website"
$ResearchDest = "$BasePath\Master-Real-Estate-Hub\02-Research-Analysis\Hearth-Home"
$TestingDest = "$BasePath\Master-Real-Estate-Hub\05-Testing-Infrastructure\Hearth-Home"
$ArchiveDest = "$BasePath\Master-Real-Estate-Hub\06-Archive-Legacy\Hearth-And-Home-Original"

# Create directories
Write-Host "`nCreating destination directories..." -ForegroundColor Yellow

$Directories = @(
    $ActiveDest,
    "$ActiveDest\areas",
    "$ActiveDest\situations",
    "$ActiveDest\legal",
    "$ActiveDest\scripts",
    "$ActiveDest\styles",
    "$ActiveDest\assets",
    $ResearchDest,
    "$TestingDest\playwright-tests",
    "$TestingDest\test-reports",
    "$TestingDest\docker-config",
    $ArchiveDest,
    "$ArchiveDest\website"
)

foreach ($Dir in $Directories) {
    if (!(Test-Path $Dir)) {
        New-Item -ItemType Directory -Path $Dir -Force | Out-Null
        Write-Host "Created: $Dir" -ForegroundColor Green
    }
}

# Migrate Primary Website Files
Write-Host "`nMigrating hearth-home-website files..." -ForegroundColor Yellow

if (Test-Path $PrimarySource) {
    # Copy HTML files
    Get-ChildItem "$PrimarySource\*.html" -ErrorAction SilentlyContinue | 
        Copy-Item -Destination $ActiveDest -Force
    Write-Host "  Copied HTML files" -ForegroundColor Green
    
    # Copy areas folder
    if (Test-Path "$PrimarySource\areas") {
        Get-ChildItem "$PrimarySource\areas\*" -ErrorAction SilentlyContinue | 
            Copy-Item -Destination "$ActiveDest\areas\" -Force -Recurse
        Write-Host "  Copied areas folder" -ForegroundColor Green
    }
    
    # Copy situations folder
    if (Test-Path "$PrimarySource\situations") {
        Get-ChildItem "$PrimarySource\situations\*" -ErrorAction SilentlyContinue | 
            Copy-Item -Destination "$ActiveDest\situations\" -Force -Recurse
        Write-Host "  Copied situations folder" -ForegroundColor Green
    }
    
    # Copy legal folder
    if (Test-Path "$PrimarySource\legal") {
        Get-ChildItem "$PrimarySource\legal\*" -ErrorAction SilentlyContinue | 
            Copy-Item -Destination "$ActiveDest\legal\" -Force -Recurse
        Write-Host "  Copied legal folder" -ForegroundColor Green
    }
    
    # Copy scripts folder
    if (Test-Path "$PrimarySource\scripts") {
        Get-ChildItem "$PrimarySource\scripts\*" -ErrorAction SilentlyContinue | 
            Copy-Item -Destination "$ActiveDest\scripts\" -Force -Recurse
        Write-Host "  Copied scripts folder" -ForegroundColor Green
    }
    
    # Copy styles folder
    if (Test-Path "$PrimarySource\styles") {
        Get-ChildItem "$PrimarySource\styles\*" -ErrorAction SilentlyContinue | 
            Copy-Item -Destination "$ActiveDest\styles\" -Force -Recurse
        Write-Host "  Copied styles folder" -ForegroundColor Green
    }
    
    # Copy assets folder
    if (Test-Path "$PrimarySource\assets") {
        Get-ChildItem "$PrimarySource\assets\*" -ErrorAction SilentlyContinue | 
            Copy-Item -Destination "$ActiveDest\assets\" -Force -Recurse
        Write-Host "  Copied assets folder" -ForegroundColor Green
    }
    
    # Copy documentation files
    Get-ChildItem "$PrimarySource\*.md" -ErrorAction SilentlyContinue | 
        Copy-Item -Destination $ActiveDest -Force
    Write-Host "  Copied documentation files" -ForegroundColor Green
    
    # Copy Docker and config files
    $ConfigFiles = @("Dockerfile", "docker-compose.yml", "nginx.conf", "site.conf", "package.json")
    foreach ($File in $ConfigFiles) {
        if (Test-Path "$PrimarySource\$File") {
            Copy-Item "$PrimarySource\$File" -Destination $ActiveDest -Force
        }
    }
    Write-Host "  Copied configuration files" -ForegroundColor Green
    
    # Copy batch files
    Get-ChildItem "$PrimarySource\*.bat" -ErrorAction SilentlyContinue | 
        Copy-Item -Destination $ActiveDest -Force
    Write-Host "  Copied batch files" -ForegroundColor Green
    
    # Copy testing files to testing infrastructure
    $TestFiles = @(
        "*playwright*.py",
        "*test*.py",
        "*divine*.py",
        "execute-mcp-tests.py",
        "run-playwright-tests.bat",
        "run-playwright-tests.ps1",
        "*test*.html"
    )
    
    foreach ($Pattern in $TestFiles) {
        Get-ChildItem "$PrimarySource\$Pattern" -ErrorAction SilentlyContinue | 
            Copy-Item -Destination "$TestingDest\playwright-tests\" -Force
    }
    Write-Host "  Copied testing files" -ForegroundColor Green
    
    # Copy Docker test orchestration
    if (Test-Path "$PrimarySource\docker-test-orchestration.sh") {
        Copy-Item "$PrimarySource\docker-test-orchestration.sh" -Destination "$TestingDest\docker-config\" -Force
    }
    
    # Copy test reports
    $TestReports = @(
        "MCP-TEST-EXECUTION-RESULTS.json",
        "PLAYWRIGHT-MCP-TESTING-REPORT.md",
        "playwright-mcp-integration.md"
    )
    
    foreach ($Report in $TestReports) {
        if (Test-Path "$PrimarySource\$Report") {
            Copy-Item "$PrimarySource\$Report" -Destination "$TestingDest\test-reports\" -Force
        }
    }
    Write-Host "  Copied test reports" -ForegroundColor Green
}

# Migrate Secondary Source Files
Write-Host "`nMigrating 'Hearth and Home' archive files..." -ForegroundColor Yellow

if (Test-Path $SecondarySource) {
    # Copy all markdown, batch, and Python files
    Get-ChildItem "$SecondarySource\*.md" -ErrorAction SilentlyContinue | 
        Copy-Item -Destination $ArchiveDest -Force
    Get-ChildItem "$SecondarySource\*.bat" -ErrorAction SilentlyContinue | 
        Copy-Item -Destination $ArchiveDest -Force
    Get-ChildItem "$SecondarySource\*.py" -ErrorAction SilentlyContinue | 
        Copy-Item -Destination $ArchiveDest -Force
    Write-Host "  Copied organization files" -ForegroundColor Green
    
    # Copy website folder recursively
    if (Test-Path "$SecondarySource\website") {
        Copy-Item "$SecondarySource\website" -Destination "$ArchiveDest\" -Force -Recurse
        Write-Host "  Copied website folder" -ForegroundColor Green
    }
    
    # Also copy PROJECT-SUMMARY.md to Research area
    if (Test-Path "$SecondarySource\PROJECT-SUMMARY.md") {
        Copy-Item "$SecondarySource\PROJECT-SUMMARY.md" -Destination $ResearchDest -Force
        Write-Host "  Copied PROJECT-SUMMARY.md to Research area" -ForegroundColor Green
    }
}

# Generate summary report
Write-Host "`n============================================================" -ForegroundColor Cyan
Write-Host "MIGRATION COMPLETE" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Cyan

Write-Host "`nFiles have been migrated to:" -ForegroundColor Yellow
Write-Host "  01-Active-Projects\Hearth-Home-Website\ (Main website files)" -ForegroundColor White
Write-Host "  02-Research-Analysis\Hearth-Home\ (Research documentation)" -ForegroundColor White
Write-Host "  05-Testing-Infrastructure\Hearth-Home\ (Testing files)" -ForegroundColor White
Write-Host "  06-Archive-Legacy\Hearth-And-Home-Original\ (Legacy files)" -ForegroundColor White

# Count migrated files
$ActiveCount = (Get-ChildItem $ActiveDest -Recurse -File | Measure-Object).Count
$TestingCount = (Get-ChildItem $TestingDest -Recurse -File -ErrorAction SilentlyContinue | Measure-Object).Count
$ArchiveCount = (Get-ChildItem $ArchiveDest -Recurse -File -ErrorAction SilentlyContinue | Measure-Object).Count
$ResearchCount = (Get-ChildItem $ResearchDest -Recurse -File -ErrorAction SilentlyContinue | Measure-Object).Count

Write-Host "`nMigration Statistics:" -ForegroundColor Yellow
Write-Host "  Active Project Files: $ActiveCount" -ForegroundColor White
Write-Host "  Testing Infrastructure Files: $TestingCount" -ForegroundColor White
Write-Host "  Archive Files: $ArchiveCount" -ForegroundColor White
Write-Host "  Research Files: $ResearchCount" -ForegroundColor White
Write-Host "  Total Files Migrated: $($ActiveCount + $TestingCount + $ArchiveCount + $ResearchCount)" -ForegroundColor Green

Write-Host "`nMigration script completed successfully!" -ForegroundColor Green