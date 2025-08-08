# PowerShell script to create Master Real Estate Hub folder structure

$basePath = "C:\Users\Brandon\AAI\Master-Real-Estate-Hub"

# Define the folder structure
$folders = @(
    "01-Active-Projects\Wholesale-Real-Estate",
    "01-Active-Projects\Hearth-Home-Website",
    "01-Active-Projects\Satellite-Property-Analysis",
    "02-Research-Analysis\Competitive-Analysis",
    "02-Research-Analysis\Market-Research",
    "02-Research-Analysis\Technology-Assessment",
    "03-Documentation-Standards\Standards",
    "03-Documentation-Standards\Templates",
    "03-Documentation-Standards\Configuration",
    "04-N8N-Workflows\Lead-Management",
    "04-N8N-Workflows\Marketing-Automation",
    "05-Testing-Infrastructure\Playwright-Tests",
    "05-Testing-Infrastructure\MCP-Integration",
    "06-Archive-Legacy\Historical-Projects",
    "06-Archive-Legacy\Migrated-Files"
)

Write-Host "Creating Master Real Estate Hub folder structure..." -ForegroundColor Green
Write-Host ("=" * 60) -ForegroundColor Blue

# Create base directory
if (!(Test-Path $basePath)) {
    New-Item -ItemType Directory -Path $basePath -Force | Out-Null
    Write-Host "✓ Created base directory: $basePath" -ForegroundColor Green
} else {
    Write-Host "✓ Base directory already exists: $basePath" -ForegroundColor Yellow
}

# Create all subdirectories
$createdCount = 0
foreach ($folder in $folders) {
    $fullPath = Join-Path $basePath $folder
    if (!(Test-Path $fullPath)) {
        New-Item -ItemType Directory -Path $fullPath -Force | Out-Null
        Write-Host "✓ Created: $folder" -ForegroundColor Green
        $createdCount++
    } else {
        Write-Host "→ Already exists: $folder" -ForegroundColor Yellow
    }
}

# Create README.md
$readmeContent = @"
# Master Real Estate Hub

## Directory Structure

### 01-Active-Projects
Current real estate projects in active development:
- **Wholesale-Real-Estate**: Main wholesale real estate system
- **Hearth-Home-Website**: Hearth and Home website project
- **Satellite-Property-Analysis**: Property analysis using satellite imagery

### 02-Research-Analysis
Research and analysis documentation:
- **Competitive-Analysis**: Competitor research and analysis
- **Market-Research**: Market trends and opportunities
- **Technology-Assessment**: Technology stack evaluations

### 03-Documentation-Standards
Project documentation and standards:
- **Standards**: Coding and documentation standards
- **Templates**: Reusable templates for documents and code
- **Configuration**: Configuration files and settings

### 04-N8N-Workflows
N8N workflow automation:
- **Lead-Management**: Lead generation and management workflows
- **Marketing-Automation**: Automated marketing campaigns

### 05-Testing-Infrastructure
Testing frameworks and infrastructure:
- **Playwright-Tests**: End-to-end testing with Playwright
- **MCP-Integration**: MCP server integration tests

### 06-Archive-Legacy
Archived and legacy files:
- **Historical-Projects**: Completed or deprecated projects
- **Migrated-Files**: Files migrated from other locations

---

Created: 2025-08-08
Purpose: Centralized organization for all real estate-related projects and resources
"@

$readmePath = Join-Path $basePath "README.md"
$readmeContent | Out-File -FilePath $readmePath -Encoding UTF8
Write-Host "`n✓ Created README.md" -ForegroundColor Green

# Create structure manifest
$manifest = @{
    created = "2025-08-08"
    base_path = $basePath
    folders = $folders
    total_directories = $folders.Count + 1
}

$manifestPath = Join-Path $basePath "structure_manifest.json"
$manifest | ConvertTo-Json -Depth 10 | Out-File -FilePath $manifestPath -Encoding UTF8
Write-Host "✓ Created structure manifest" -ForegroundColor Green

Write-Host ("`n" + "=" * 60) -ForegroundColor Blue
Write-Host "✅ SUCCESS: Master Real Estate Hub created!" -ForegroundColor Green
Write-Host "📁 Location: $basePath" -ForegroundColor Cyan
Write-Host "📊 Total directories created: $($folders.Count + 1)" -ForegroundColor Cyan