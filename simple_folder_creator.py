"""Simple and direct folder creation for Master Real Estate Hub"""
import os

base = r"C:\Users\Brandon\AAI\Master-Real-Estate-Hub"

# Create base folder
os.makedirs(base, exist_ok=True)
print(f"Created: {base}")

# Create all subdirectories
folders = [
    # 01-Active-Projects
    os.path.join(base, "01-Active-Projects"),
    os.path.join(base, "01-Active-Projects", "Wholesale-Real-Estate"),
    os.path.join(base, "01-Active-Projects", "Hearth-Home-Website"),
    os.path.join(base, "01-Active-Projects", "Satellite-Property-Analysis"),
    
    # 02-Research-Analysis
    os.path.join(base, "02-Research-Analysis"),
    os.path.join(base, "02-Research-Analysis", "Competitive-Analysis"),
    os.path.join(base, "02-Research-Analysis", "Market-Research"),
    os.path.join(base, "02-Research-Analysis", "Technology-Assessment"),
    
    # 03-Documentation-Standards
    os.path.join(base, "03-Documentation-Standards"),
    os.path.join(base, "03-Documentation-Standards", "Standards"),
    os.path.join(base, "03-Documentation-Standards", "Templates"),
    os.path.join(base, "03-Documentation-Standards", "Configuration"),
    
    # 04-N8N-Workflows
    os.path.join(base, "04-N8N-Workflows"),
    os.path.join(base, "04-N8N-Workflows", "Lead-Management"),
    os.path.join(base, "04-N8N-Workflows", "Marketing-Automation"),
    
    # 05-Testing-Infrastructure
    os.path.join(base, "05-Testing-Infrastructure"),
    os.path.join(base, "05-Testing-Infrastructure", "Playwright-Tests"),
    os.path.join(base, "05-Testing-Infrastructure", "MCP-Integration"),
    
    # 06-Archive-Legacy
    os.path.join(base, "06-Archive-Legacy"),
    os.path.join(base, "06-Archive-Legacy", "Historical-Projects"),
    os.path.join(base, "06-Archive-Legacy", "Migrated-Files"),
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)
    print(f"Created: {folder}")

print(f"\n✅ All folders created successfully!")
print(f"📁 Total: {len(folders) + 1} directories")
print(f"📍 Location: {base}")