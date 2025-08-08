"""Batch move directories for Wholesale Real Estate project"""
import os
import shutil
from pathlib import Path

def batch_move_directories():
    """Move all WRE directories to new location"""
    
    src_base = r'C:\Users\Brandon\AAI\Projects\WholesaleRealEstate'
    dst_base = r'C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Wholesale-Real-Estate'
    
    # Directories to move
    directories = [
        'competitive-analysis',
        'design', 
        'docs',
        'implementation',
        'system-config',
        'tests',
        'Tasks'
    ]
    
    # Special handling for n8n-workflows and research (copy to multiple locations)
    n8n_src = os.path.join(src_base, 'n8n-workflows')
    n8n_dst1 = os.path.join(dst_base, 'n8n-workflows')
    n8n_dst2 = r'C:\Users\Brandon\AAI\Master-Real-Estate-Hub\04-N8N-Workflows\Wholesale-Real-Estate'
    
    research_src = os.path.join(src_base, 'research')
    research_dst1 = os.path.join(dst_base, 'research')
    research_dst2 = r'C:\Users\Brandon\AAI\Master-Real-Estate-Hub\02-Research-Analysis\Wholesale-Real-Estate'
    
    results = []
    
    # Move regular directories
    for dir_name in directories:
        src = os.path.join(src_base, dir_name)
        dst = os.path.join(dst_base, dir_name)
        
        if os.path.exists(src):
            try:
                if os.path.exists(dst):
                    shutil.rmtree(dst)
                shutil.copytree(src, dst)
                shutil.rmtree(src)  # Remove source after successful copy
                results.append(f"✓ Moved {dir_name}")
            except Exception as e:
                results.append(f"✗ Error moving {dir_name}: {e}")
        else:
            results.append(f"- {dir_name} not found in source")
    
    # Handle n8n-workflows (copy to two places)
    if os.path.exists(n8n_src):
        try:
            # Copy to main destination
            if os.path.exists(n8n_dst1):
                shutil.rmtree(n8n_dst1)
            shutil.copytree(n8n_src, n8n_dst1)
            
            # Copy to N8N workflows folder
            if os.path.exists(n8n_dst2):
                shutil.rmtree(n8n_dst2)
            shutil.copytree(n8n_src, n8n_dst2)
            
            # Remove source
            shutil.rmtree(n8n_src)
            results.append(f"✓ Moved n8n-workflows to 2 locations")
        except Exception as e:
            results.append(f"✗ Error with n8n-workflows: {e}")
    
    # Handle research (copy to two places)
    if os.path.exists(research_src):
        try:
            # Copy to main destination
            if os.path.exists(research_dst1):
                shutil.rmtree(research_dst1)
            shutil.copytree(research_src, research_dst1)
            
            # Copy to Research Analysis folder
            if os.path.exists(research_dst2):
                shutil.rmtree(research_dst2)
            shutil.copytree(research_src, research_dst2)
            
            # Remove source
            shutil.rmtree(research_src)
            results.append(f"✓ Moved research to 2 locations")
        except Exception as e:
            results.append(f"✗ Error with research: {e}")
    
    # Move WRE-SETUP-INSTRUCTIONS.md file
    setup_src = os.path.join(src_base, 'WRE-SETUP-INSTRUCTIONS.md')
    setup_dst = os.path.join(dst_base, 'WRE-SETUP-INSTRUCTIONS.md')
    if os.path.exists(setup_src):
        try:
            shutil.move(setup_src, setup_dst)
            results.append(f"✓ Moved WRE-SETUP-INSTRUCTIONS.md")
        except Exception as e:
            results.append(f"✗ Error moving WRE-SETUP-INSTRUCTIONS.md: {e}")
    
    # Print results
    print("\n=== BATCH MOVE OPERATION RESULTS ===\n")
    for result in results:
        print(result)
    
    # Check remaining files in source
    if os.path.exists(src_base):
        remaining = os.listdir(src_base)
        if remaining:
            print(f"\nRemaining in source: {remaining}")
        else:
            print("\n✅ Source directory is now empty!")
            # Optionally remove empty source directory
            try:
                os.rmdir(src_base)
                print("✅ Removed empty source directory")
            except:
                pass

if __name__ == "__main__":
    batch_move_directories()