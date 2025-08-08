"""Script to move Wholesale Real Estate files to Master-Real-Estate-Hub"""
import os
import shutil
from pathlib import Path

def move_wholesale_files():
    """Move all Wholesale Real Estate files to new structure"""
    
    # Define paths
    src_base = r'C:\Users\Brandon\AAI\Projects\WholesaleRealEstate'
    dst_base = r'C:\Users\Brandon\AAI\Master-Real-Estate-Hub\01-Active-Projects\Wholesale-Real-Estate'
    n8n_copy_dst = r'C:\Users\Brandon\AAI\Master-Real-Estate-Hub\04-N8N-Workflows'
    research_copy_dst = r'C:\Users\Brandon\AAI\Master-Real-Estate-Hub\02-Research-Analysis'
    
    # Files and directories to move
    items_to_move = [
        'WRE-ACTION-PLAN-NEXT-STEPS.md',
        'WRE-INDEPENDENT-PROJECT-STRATEGY.md', 
        'WRE-SETUP-INSTRUCTIONS.md',
        'competitive-analysis',
        'design',
        'docs',
        'implementation',
        'n8n-workflows',
        'research',
        'system-config',
        'tests',
        'Tasks'
    ]
    
    moved_items = []
    copied_items = []
    errors = []
    
    # Move/copy each item
    for item in items_to_move:
        src_path = os.path.join(src_base, item)
        dst_path = os.path.join(dst_base, item)
        
        if os.path.exists(src_path):
            try:
                if os.path.isdir(src_path):
                    # Special handling for n8n-workflows and research (copy to additional locations)
                    if item == 'n8n-workflows':
                        # Copy to main destination
                        if os.path.exists(dst_path):
                            shutil.rmtree(dst_path)
                        shutil.copytree(src_path, dst_path)
                        moved_items.append(f"Copied directory: {item} to main destination")
                        
                        # Also copy to specialized folder
                        n8n_dst = os.path.join(n8n_copy_dst, 'Wholesale-Real-Estate')
                        if os.path.exists(n8n_dst):
                            shutil.rmtree(n8n_dst)
                        shutil.copytree(src_path, n8n_dst)
                        copied_items.append(f"Also copied n8n-workflows to {n8n_dst}")
                        
                        # Delete original
                        shutil.rmtree(src_path)
                        
                    elif item == 'research':
                        # Copy to main destination
                        if os.path.exists(dst_path):
                            shutil.rmtree(dst_path)
                        shutil.copytree(src_path, dst_path)
                        moved_items.append(f"Copied directory: {item} to main destination")
                        
                        # Also copy to specialized folder
                        research_dst = os.path.join(research_copy_dst, 'Wholesale-Real-Estate')
                        if os.path.exists(research_dst):
                            shutil.rmtree(research_dst)
                        shutil.copytree(src_path, research_dst)
                        copied_items.append(f"Also copied research to {research_dst}")
                        
                        # Delete original
                        shutil.rmtree(src_path)
                        
                    else:
                        # Regular move for other directories
                        if os.path.exists(dst_path):
                            shutil.rmtree(dst_path)
                        shutil.move(src_path, dst_path)
                        moved_items.append(f"Moved directory: {item}")
                else:
                    # Move file
                    shutil.move(src_path, dst_path)
                    moved_items.append(f"Moved file: {item}")
                    
            except Exception as e:
                errors.append(f"Error with {item}: {str(e)}")
        else:
            print(f"Skipping {item} - not found")
    
    # Report results
    print("\n=== MOVE OPERATION COMPLETE ===\n")
    print("Successfully moved items:")
    for item in moved_items:
        print(f"  ✓ {item}")
    
    if copied_items:
        print("\nAdditional copies created:")
        for item in copied_items:
            print(f"  ✓ {item}")
    
    if errors:
        print("\nErrors encountered:")
        for error in errors:
            print(f"  ✗ {error}")
    
    # Check if source directory is now empty (except for already moved files)
    remaining = os.listdir(src_base) if os.path.exists(src_base) else []
    remaining = [f for f in remaining if f not in ['CLAUDE-WRE.md', 'README.md']]
    
    if remaining:
        print(f"\nRemaining files in source: {remaining}")
    else:
        print("\nSource directory successfully cleared!")
    
    return len(errors) == 0

if __name__ == "__main__":
    success = move_wholesale_files()
    if success:
        print("\n✅ All files moved successfully!")
    else:
        print("\n⚠️ Some errors occurred during move operation")