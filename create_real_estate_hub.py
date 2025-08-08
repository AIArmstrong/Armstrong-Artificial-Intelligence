import os
import json
from pathlib import Path

def create_real_estate_hub_structure():
    """Create the Master Real Estate Hub folder structure"""
    
    # Base directory
    base_path = Path(r"C:\Users\Brandon\AAI\Master-Real-Estate-Hub")
    
    # Define the complete folder structure
    folder_structure = {
        "01-Active-Projects": [
            "Wholesale-Real-Estate",
            "Hearth-Home-Website", 
            "Satellite-Property-Analysis"
        ],
        "02-Research-Analysis": [
            "Competitive-Analysis",
            "Market-Research",
            "Technology-Assessment"
        ],
        "03-Documentation-Standards": [
            "Standards",
            "Templates",
            "Configuration"
        ],
        "04-N8N-Workflows": [
            "Lead-Management",
            "Marketing-Automation"
        ],
        "05-Testing-Infrastructure": [
            "Playwright-Tests",
            "MCP-Integration"
        ],
        "06-Archive-Legacy": [
            "Historical-Projects",
            "Migrated-Files"
        ]
    }
    
    # Create base directory
    base_path.mkdir(exist_ok=True)
    print(f"✓ Created base directory: {base_path}")
    
    # Create all subdirectories
    created_dirs = []
    for main_folder, subfolders in folder_structure.items():
        main_path = base_path / main_folder
        main_path.mkdir(exist_ok=True)
        created_dirs.append(str(main_path))
        print(f"✓ Created main folder: {main_folder}")
        
        for subfolder in subfolders:
            sub_path = main_path / subfolder
            sub_path.mkdir(exist_ok=True)
            created_dirs.append(str(sub_path))
            print(f"  ✓ Created subfolder: {subfolder}")
    
    # Create a README file in the root directory
    readme_content = """# Master Real Estate Hub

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
"""
    
    readme_path = base_path / "README.md"
    readme_path.write_text(readme_content)
    print(f"\n✓ Created README.md in {base_path}")
    
    # Create a structure manifest file
    manifest = {
        "created": "2025-08-08",
        "base_path": str(base_path),
        "structure": folder_structure,
        "total_directories": len(created_dirs) + 1,
        "directories": created_dirs
    }
    
    manifest_path = base_path / "structure_manifest.json"
    with open(manifest_path, 'w') as f:
        json.dump(manifest, f, indent=2)
    print(f"✓ Created structure manifest: {manifest_path}")
    
    return base_path, created_dirs

if __name__ == "__main__":
    print("Creating Master Real Estate Hub folder structure...")
    print("=" * 60)
    
    try:
        base_path, created_dirs = create_real_estate_hub_structure()
        print("\n" + "=" * 60)
        print(f"✅ SUCCESS: Created {len(created_dirs) + 1} directories")
        print(f"📁 Location: {base_path}")
        print("\nFolder structure created successfully!")
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        print("Please check permissions and try again.")