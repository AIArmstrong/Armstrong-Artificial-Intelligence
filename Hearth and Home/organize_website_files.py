#!/usr/bin/env python3
"""
Hearth & Home Website File Organization Script
Organizes website files from hearth-home-website folder into proper directory structure
"""

import os
import shutil
from pathlib import Path
import json

# Define paths
BASE_DIR = Path(r"C:\Users\Brandon\AAI")
SOURCE_DIR = BASE_DIR / "hearth-home-website"
TARGET_DIR = BASE_DIR / "Hearth and Home"
BACKUP_DIR = TARGET_DIR / "backup-original"

# File organization mapping
ORGANIZATION_MAP = {
    "website/src/pages": [
        "index.html",
        "about.html",
        "faq.html", 
        "how-it-works.html",
        "why-choose-us.html",
        "404.html",
        "50x.html",
        "browser-test-suite.html",
        "test-complete.html"
    ],
    "website/src/pages/areas": [
        "areas/austin.html"
    ],
    "website/src/pages/situations": [
        "situations/divorce.html",
        "situations/foreclosure.html",
        "situations/inherited.html",
        "situations/relocation.html",
        "situations/repairs.html"
    ],
    "website/src/pages/legal": [
        "legal/disclaimer.html",
        "legal/privacy-policy.html",
        "legal/terms-of-service.html"
    ],
    "website/src/scripts": [
        "scripts/main.js",
        "scripts/modern-animations.js"
    ],
    "website/src/styles": [
        "styles/main.css",
        "styles/modern-hearth.css"
    ],
    "website/src/assets": [
        "assets/favicon.svg"
    ],
    "website/deployment": [
        "Dockerfile",
        "docker-compose.yml",
        "nginx.conf",
        "site.conf",
        "package.json",
        "start-website.bat",
        "stop-website.bat",
        "test-website.bat",
        "docker-test-orchestration.sh",
        "DEPLOYMENT-GUIDE.md"
    ],
    "website/testing": [
        "comprehensive-test-results.py",
        "divine-testing-orchestration.py",
        "execute-mcp-tests.py",
        "playwright-mcp-example.py",
        "playwright-mcp-test-suite.py",
        "simple-playwright-test.py",
        "run-playwright-tests.bat",
        "run-playwright-tests.ps1",
        "MCP-TEST-EXECUTION-RESULTS.json",
        "PLAYWRIGHT-MCP-TESTING-REPORT.md",
        "playwright-mcp-integration.md",
        "COMPREHENSIVE-TEST-REPORT-2025-08-07.md",
        "DIVINE-TEST-RESULTS.md",
        "VISUAL-TESTING-SUMMARY.md"
    ],
    "website/documentation": [
        "README.md",
        "REVIEW-PHASE-1-HEPHAESTUS.md",
        "REVIEW-PHASE-2-APOLLO.md",
        "REVIEW-PHASE-3-INTEGRATION.md"
    ]
}

def create_directory_structure():
    """Create the organized directory structure"""
    print("Creating directory structure...")
    
    for dir_path in ORGANIZATION_MAP.keys():
        full_path = TARGET_DIR / dir_path
        full_path.mkdir(parents=True, exist_ok=True)
        print(f"  Created: {dir_path}")
    
    # Create backup directory
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    print(f"  Created: backup-original")

def copy_files():
    """Copy files to their organized locations"""
    print("\nOrganizing files...")
    
    success_count = 0
    error_count = 0
    errors = []
    
    for target_dir, file_list in ORGANIZATION_MAP.items():
        for file_path in file_list:
            source_file = SOURCE_DIR / file_path
            target_file = TARGET_DIR / target_dir / Path(file_path).name
            
            try:
                if source_file.exists():
                    # Ensure target directory exists
                    target_file.parent.mkdir(parents=True, exist_ok=True)
                    
                    # Copy file
                    shutil.copy2(source_file, target_file)
                    print(f"  ✓ Copied: {file_path} -> {target_dir}")
                    success_count += 1
                else:
                    print(f"  ✗ Not found: {file_path}")
                    error_count += 1
                    errors.append(f"File not found: {file_path}")
            except Exception as e:
                print(f"  ✗ Error copying {file_path}: {str(e)}")
                error_count += 1
                errors.append(f"Error copying {file_path}: {str(e)}")
    
    return success_count, error_count, errors

def backup_original():
    """Create a backup of the original hearth-home-website folder"""
    print("\nCreating backup of original files...")
    
    try:
        if SOURCE_DIR.exists():
            backup_target = BACKUP_DIR / "hearth-home-website-original"
            
            if backup_target.exists():
                print("  Backup already exists, skipping...")
            else:
                shutil.copytree(SOURCE_DIR, backup_target)
                print(f"  ✓ Backup created at: {backup_target}")
        else:
            print("  ✗ Source directory not found")
    except Exception as e:
        print(f"  ✗ Error creating backup: {str(e)}")

def create_organization_report():
    """Create a report of the organization process"""
    report_path = TARGET_DIR / "website" / "ORGANIZATION-REPORT.md"
    
    report_content = """# Website Organization Report

## Directory Structure

```
Hearth and Home/
├── website/
│   ├── src/
│   │   ├── pages/         # HTML pages
│   │   │   ├── areas/      # Area-specific pages
│   │   │   ├── situations/ # Situation-specific pages
│   │   │   └── legal/      # Legal pages
│   │   ├── scripts/        # JavaScript files
│   │   ├── styles/         # CSS files
│   │   └── assets/         # Static assets
│   ├── deployment/         # Docker and deployment configs
│   ├── testing/            # Test files and suites
│   └── documentation/      # Project documentation
└── backup-original/        # Backup of original structure
```

## Organization Summary

- **Date**: Generated during organization process
- **Source**: hearth-home-website folder
- **Target**: Hearth and Home/website folder

## File Categories

### Source Code (src/)
- **Pages**: Main HTML pages including index, about, FAQ, etc.
- **Scripts**: JavaScript files for functionality
- **Styles**: CSS files for styling
- **Assets**: Images, icons, and other static files

### Deployment Files
- Docker configuration files
- Nginx configuration
- Batch scripts for starting/stopping the website
- Package.json for dependencies

### Testing Files
- Playwright test suites
- MCP integration tests
- Test reports and documentation

### Documentation
- README files
- Review phase documentation
- Testing summaries

## Next Steps

1. Review the organized structure
2. Update any hardcoded paths in HTML/JS files if needed
3. Test the website from the new location
4. Remove the original hearth-home-website folder once verified

## Notes

- All files have been preserved in their functional relationships
- The backup-original folder contains the complete original structure
- Path references in HTML files may need updating for the new structure
"""
    
    try:
        with open(report_path, 'w') as f:
            f.write(report_content)
        print(f"\n✓ Organization report created at: {report_path}")
    except Exception as e:
        print(f"\n✗ Error creating report: {str(e)}")

def main():
    """Main organization function"""
    print("=" * 60)
    print("Hearth & Home Website File Organization")
    print("=" * 60)
    
    # Check if source directory exists
    if not SOURCE_DIR.exists():
        print(f"Error: Source directory not found at {SOURCE_DIR}")
        return
    
    # Create directory structure
    create_directory_structure()
    
    # Backup original files
    backup_original()
    
    # Copy and organize files
    success, errors, error_list = copy_files()
    
    # Create organization report
    create_organization_report()
    
    # Print summary
    print("\n" + "=" * 60)
    print("Organization Complete!")
    print(f"  ✓ Files organized: {success}")
    if errors > 0:
        print(f"  ✗ Errors: {errors}")
        print("\nError Details:")
        for error in error_list:
            print(f"    - {error}")
    print("=" * 60)
    
    print("\nIMPORTANT NOTES:")
    print("1. Check the ORGANIZATION-REPORT.md for details")
    print("2. Update path references in HTML/JS files if needed")
    print("3. Test the website from the new location")
    print("4. The original files are backed up in 'backup-original' folder")

if __name__ == "__main__":
    main()