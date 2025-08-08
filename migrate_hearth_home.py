#!/usr/bin/env python3
"""
Migrate Hearth and Home website files to Master-Real-Estate-Hub structure
"""

import os
import shutil
from pathlib import Path
import json

# Define source and destination paths
BASE_PATH = Path("C:/Users/Brandon/AAI")
PRIMARY_SOURCE = BASE_PATH / "hearth-home-website"
SECONDARY_SOURCE = BASE_PATH / "Hearth and Home"

# Destination paths
ACTIVE_DEST = BASE_PATH / "Master-Real-Estate-Hub/01-Active-Projects/Hearth-Home-Website"
RESEARCH_DEST = BASE_PATH / "Master-Real-Estate-Hub/02-Research-Analysis/Hearth-Home"
TESTING_DEST = BASE_PATH / "Master-Real-Estate-Hub/05-Testing-Infrastructure/Hearth-Home"
ARCHIVE_DEST = BASE_PATH / "Master-Real-Estate-Hub/06-Archive-Legacy/Hearth-And-Home-Original"

# Create necessary directories
def create_directories():
    """Create all necessary destination directories"""
    directories = [
        ACTIVE_DEST,
        RESEARCH_DEST,
        TESTING_DEST,
        ARCHIVE_DEST,
        ACTIVE_DEST / "areas",
        ACTIVE_DEST / "situations",
        ACTIVE_DEST / "legal",
        ACTIVE_DEST / "scripts",
        ACTIVE_DEST / "styles",
        ACTIVE_DEST / "assets",
        TESTING_DEST / "playwright-tests",
        TESTING_DEST / "docker-config",
        TESTING_DEST / "test-reports"
    ]
    
    for dir_path in directories:
        dir_path.mkdir(parents=True, exist_ok=True)
        print(f"Created directory: {dir_path}")

def migrate_primary_website():
    """Migrate files from hearth-home-website/"""
    migration_log = []
    
    if not PRIMARY_SOURCE.exists():
        print(f"Source directory not found: {PRIMARY_SOURCE}")
        return migration_log
    
    # Move HTML files
    html_files = list(PRIMARY_SOURCE.glob("*.html"))
    for file in html_files:
        dest = ACTIVE_DEST / file.name
        shutil.copy2(file, dest)
        migration_log.append(f"Moved {file.name} to Active Projects")
        print(f"Copied: {file.name}")
    
    # Move areas folder
    areas_source = PRIMARY_SOURCE / "areas"
    if areas_source.exists():
        for file in areas_source.glob("*.html"):
            dest = ACTIVE_DEST / "areas" / file.name
            shutil.copy2(file, dest)
            migration_log.append(f"Moved areas/{file.name}")
    
    # Move situations folder
    situations_source = PRIMARY_SOURCE / "situations"
    if situations_source.exists():
        for file in situations_source.glob("*.html"):
            dest = ACTIVE_DEST / "situations" / file.name
            shutil.copy2(file, dest)
            migration_log.append(f"Moved situations/{file.name}")
    
    # Move legal folder
    legal_source = PRIMARY_SOURCE / "legal"
    if legal_source.exists():
        for file in legal_source.glob("*.html"):
            dest = ACTIVE_DEST / "legal" / file.name
            shutil.copy2(file, dest)
            migration_log.append(f"Moved legal/{file.name}")
    
    # Move scripts folder
    scripts_source = PRIMARY_SOURCE / "scripts"
    if scripts_source.exists():
        for file in scripts_source.glob("*.js"):
            dest = ACTIVE_DEST / "scripts" / file.name
            shutil.copy2(file, dest)
            migration_log.append(f"Moved scripts/{file.name}")
    
    # Move styles folder
    styles_source = PRIMARY_SOURCE / "styles"
    if styles_source.exists():
        for file in styles_source.glob("*.css"):
            dest = ACTIVE_DEST / "styles" / file.name
            shutil.copy2(file, dest)
            migration_log.append(f"Moved styles/{file.name}")
    
    # Move assets folder
    assets_source = PRIMARY_SOURCE / "assets"
    if assets_source.exists():
        for file in assets_source.iterdir():
            if file.is_file():
                dest = ACTIVE_DEST / "assets" / file.name
                shutil.copy2(file, dest)
                migration_log.append(f"Moved assets/{file.name}")
    
    # Move documentation files
    doc_files = [
        "README.md",
        "DEPLOYMENT-GUIDE.md",
        "COMPREHENSIVE-TEST-REPORT-2025-08-07.md",
        "DIVINE-TEST-RESULTS.md",
        "VISUAL-TESTING-SUMMARY.md",
        "REVIEW-PHASE-1-HEPHAESTUS.md",
        "REVIEW-PHASE-2-APOLLO.md",
        "REVIEW-PHASE-3-INTEGRATION.md"
    ]
    
    for doc in doc_files:
        source_file = PRIMARY_SOURCE / doc
        if source_file.exists():
            dest = ACTIVE_DEST / doc
            shutil.copy2(source_file, dest)
            migration_log.append(f"Moved documentation: {doc}")
    
    # Move Docker and config files
    config_files = [
        "Dockerfile",
        "docker-compose.yml",
        "nginx.conf",
        "site.conf",
        "package.json",
        "start-website.bat",
        "stop-website.bat"
    ]
    
    for config in config_files:
        source_file = PRIMARY_SOURCE / config
        if source_file.exists():
            dest = ACTIVE_DEST / config
            shutil.copy2(source_file, dest)
            migration_log.append(f"Moved config: {config}")
    
    # Move testing files to testing infrastructure
    test_files = [
        "playwright-mcp-test-suite.py",
        "simple-playwright-test.py",
        "playwright-mcp-example.py",
        "execute-mcp-tests.py",
        "divine-testing-orchestration.py",
        "comprehensive-test-results.py",
        "run-playwright-tests.bat",
        "run-playwright-tests.ps1",
        "test-website.bat",
        "docker-test-orchestration.sh",
        "browser-test-suite.html",
        "test-complete.html"
    ]
    
    for test_file in test_files:
        source_file = PRIMARY_SOURCE / test_file
        if source_file.exists():
            dest = TESTING_DEST / "playwright-tests" / test_file
            shutil.copy2(source_file, dest)
            migration_log.append(f"Moved to Testing: {test_file}")
    
    # Move test reports to testing infrastructure
    test_reports = [
        "MCP-TEST-EXECUTION-RESULTS.json",
        "PLAYWRIGHT-MCP-TESTING-REPORT.md",
        "playwright-mcp-integration.md"
    ]
    
    for report in test_reports:
        source_file = PRIMARY_SOURCE / report
        if source_file.exists():
            dest = TESTING_DEST / "test-reports" / report
            shutil.copy2(source_file, dest)
            migration_log.append(f"Moved test report: {report}")
    
    return migration_log

def migrate_secondary_source():
    """Migrate files from 'Hearth and Home' folder to archive"""
    migration_log = []
    
    if not SECONDARY_SOURCE.exists():
        print(f"Source directory not found: {SECONDARY_SOURCE}")
        return migration_log
    
    # Archive all organization guides and scripts
    org_files = [
        "MANUAL-ORGANIZATION-GUIDE.md",
        "ORGANIZATION-PROGRESS.md",
        "PROJECT-SUMMARY.md",
        "README.md",
        "organize-files.bat",
        "organize-simple.bat",
        "organize_website_files.py"
    ]
    
    for org_file in org_files:
        source_file = SECONDARY_SOURCE / org_file
        if source_file.exists():
            dest = ARCHIVE_DEST / org_file
            shutil.copy2(source_file, dest)
            migration_log.append(f"Archived: {org_file}")
    
    # Archive the website folder
    website_source = SECONDARY_SOURCE / "website"
    if website_source.exists():
        website_dest = ARCHIVE_DEST / "website"
        website_dest.mkdir(parents=True, exist_ok=True)
        
        # Copy website files recursively
        for root, dirs, files in os.walk(website_source):
            root_path = Path(root)
            rel_path = root_path.relative_to(website_source)
            dest_dir = website_dest / rel_path
            dest_dir.mkdir(parents=True, exist_ok=True)
            
            for file in files:
                source_file = root_path / file
                dest_file = dest_dir / file
                shutil.copy2(source_file, dest_file)
                migration_log.append(f"Archived website file: {rel_path / file}")
    
    # Also copy PROJECT-SUMMARY.md to Research area
    project_summary = SECONDARY_SOURCE / "PROJECT-SUMMARY.md"
    if project_summary.exists():
        research_dest = RESEARCH_DEST / "PROJECT-SUMMARY.md"
        shutil.copy2(project_summary, research_dest)
        migration_log.append("Copied PROJECT-SUMMARY.md to Research area")
    
    return migration_log

def generate_migration_report(primary_log, secondary_log):
    """Generate a comprehensive migration report"""
    report = {
        "migration_date": "2025-08-08",
        "total_files_moved": len(primary_log) + len(secondary_log),
        "primary_source_files": len(primary_log),
        "secondary_source_files": len(secondary_log),
        "destinations": {
            "active_projects": str(ACTIVE_DEST),
            "research_analysis": str(RESEARCH_DEST),
            "testing_infrastructure": str(TESTING_DEST),
            "archive_legacy": str(ARCHIVE_DEST)
        },
        "primary_migration": primary_log,
        "secondary_migration": secondary_log
    }
    
    # Save JSON report
    report_path = BASE_PATH / "Master-Real-Estate-Hub" / "HEARTH-HOME-MIGRATION-REPORT.json"
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    # Generate markdown summary
    summary = f"""# Hearth and Home Migration Report

## Migration Summary
- **Date**: {report['migration_date']}
- **Total Files Moved**: {report['total_files_moved']}
- **Primary Source Files**: {report['primary_source_files']}
- **Secondary Source Files**: {report['secondary_source_files']}

## Destination Structure

### 01-Active-Projects/Hearth-Home-Website/
- All HTML pages (main, areas, situations, legal)
- Scripts and styles
- Assets and configuration files
- Documentation and deployment guides

### 02-Research-Analysis/Hearth-Home/
- Project summaries and research documentation

### 05-Testing-Infrastructure/Hearth-Home/
- Playwright test suites
- MCP test configurations
- Test reports and results

### 06-Archive-Legacy/Hearth-And-Home-Original/
- Original organization scripts
- Legacy website structure
- Historical project documentation

## Migration Complete
All Hearth and Home website files have been successfully migrated to the Master-Real-Estate-Hub structure.
"""
    
    summary_path = BASE_PATH / "Master-Real-Estate-Hub" / "HEARTH-HOME-MIGRATION-SUMMARY.md"
    with open(summary_path, 'w') as f:
        f.write(summary)
    
    return report, summary

def main():
    """Execute the migration"""
    print("=" * 60)
    print("Starting Hearth and Home Migration to Master-Real-Estate-Hub")
    print("=" * 60)
    
    # Create directories
    print("\n1. Creating destination directories...")
    create_directories()
    
    # Migrate primary website
    print("\n2. Migrating hearth-home-website files...")
    primary_log = migrate_primary_website()
    print(f"   Migrated {len(primary_log)} files from primary source")
    
    # Migrate secondary source
    print("\n3. Migrating 'Hearth and Home' archive files...")
    secondary_log = migrate_secondary_source()
    print(f"   Migrated {len(secondary_log)} files from secondary source")
    
    # Generate report
    print("\n4. Generating migration report...")
    report, summary = generate_migration_report(primary_log, secondary_log)
    
    print("\n" + "=" * 60)
    print("MIGRATION COMPLETE")
    print("=" * 60)
    print(summary)
    
    return report

if __name__ == "__main__":
    report = main()