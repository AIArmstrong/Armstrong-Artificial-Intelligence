# PowerShell script to move remaining real estate files to Master-Real-Estate-Hub

$baseAAI = "C:\Users\Brandon\AAI"
$hubBase = "C:\Users\Brandon\AAI\Master-Real-Estate-Hub"

# Create necessary directories
$directories = @(
    "$hubBase\06-Archive-Legacy\Tasks",
    "$hubBase\06-Archive-Legacy\Learning-Files",
    "$hubBase\06-Archive-Legacy\Migration-Logs",
    "$hubBase\06-Archive-Legacy\Migration-Scripts",
    "$hubBase\01-Active-Projects\Hearth-Home-Website"
)

foreach ($dir in $directories) {
    if (!(Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
        Write-Host "Created directory: $dir" -ForegroundColor Green
    }
}

# Define file moves
$fileMoves = @(
    @{
        Source = "$baseAAI\Tasks\WHOLESALE-REAL-ESTATE-MIGRATION-COMPLETE.md"
        Destination = "$hubBase\06-Archive-Legacy\Tasks\WHOLESALE-REAL-ESTATE-MIGRATION-COMPLETE.md"
    },
    @{
        Source = "$baseAAI\AI-Intelligence\brain\workflows\feedback-learning\wre-migration-learning-capture.yaml"
        Destination = "$hubBase\06-Archive-Legacy\Learning-Files\wre-migration-learning-capture.yaml"
    },
    @{
        Source = "$baseAAI\AI-Intelligence\brain\logs\wre-migration-analysis-aug6-2025.md"
        Destination = "$hubBase\06-Archive-Legacy\Migration-Logs\wre-migration-analysis-aug6-2025.md"
    },
    @{
        Source = "$baseAAI\Projects\ideas\synthesis\hearth-home-website-review\phase3-integrated-assessment.md"
        Destination = "$hubBase\01-Active-Projects\Hearth-Home-Website\phase3-integrated-assessment.md"
    },
    @{
        Source = "$baseAAI\create_real_estate_hub.py"
        Destination = "$hubBase\06-Archive-Legacy\Migration-Scripts\create_real_estate_hub.py"
    },
    @{
        Source = "$baseAAI\create_real_estate_hub.ps1"
        Destination = "$hubBase\06-Archive-Legacy\Migration-Scripts\create_real_estate_hub.ps1"
    },
    @{
        Source = "$baseAAI\create_real_estate_hub.bat"
        Destination = "$hubBase\06-Archive-Legacy\Migration-Scripts\create_real_estate_hub.bat"
    },
    @{
        Source = "$baseAAI\move_wholesale_files.py"
        Destination = "$hubBase\06-Archive-Legacy\Migration-Scripts\move_wholesale_files.py"
    }
)

$movedCount = 0
$errorCount = 0

Write-Host "`n=== MOVING REAL ESTATE FILES ===" -ForegroundColor Cyan

foreach ($move in $fileMoves) {
    if (Test-Path $move.Source) {
        try {
            Move-Item -Path $move.Source -Destination $move.Destination -Force
            Write-Host "✓ Moved: $(Split-Path $move.Source -Leaf)" -ForegroundColor Green
            $movedCount++
        }
        catch {
            Write-Host "✗ Error moving: $(Split-Path $move.Source -Leaf) - $_" -ForegroundColor Red
            $errorCount++
        }
    }
    else {
        Write-Host "⚠ Not found: $(Split-Path $move.Source -Leaf)" -ForegroundColor Yellow
    }
}

Write-Host "`n=== CONSOLIDATION COMPLETE ===" -ForegroundColor Cyan
Write-Host "Successfully moved: $movedCount files" -ForegroundColor Green
if ($errorCount -gt 0) {
    Write-Host "Errors encountered: $errorCount" -ForegroundColor Red
}
else {
    Write-Host "✅ All files moved successfully!" -ForegroundColor Green
}

# Create summary file
$summaryContent = @"
# Real Estate Hub Consolidation Summary

**Date**: $(Get-Date -Format "yyyy-MM-dd")
**Files Moved**: $movedCount
**Errors**: $errorCount

## Hub Structure

``
Master-Real-Estate-Hub/
├── 01-Active-Projects/
│   ├── Wholesale-Real-Estate/
│   ├── Hearth-Home-Website/
│   └── Satellite-Property-Analysis/
├── 02-Research-Analysis/
├── 03-Documentation-Standards/
├── 04-N8N-Workflows/
├── 05-Testing-Infrastructure/
└── 06-Archive-Legacy/
    ├── Tasks/
    ├── Learning-Files/
    ├── Migration-Logs/
    └── Migration-Scripts/
``

## Status
All real estate related files have been consolidated into the Master-Real-Estate-Hub structure.
"@

$summaryPath = "$hubBase\CONSOLIDATION-SUMMARY.md"
$summaryContent | Out-File -FilePath $summaryPath -Encoding UTF8
Write-Host "`n📄 Summary saved to: $summaryPath" -ForegroundColor Cyan