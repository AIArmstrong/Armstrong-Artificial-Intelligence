"""Script to move all remaining real estate files to Master-Real-Estate-Hub"""
import os
import shutil
from pathlib import Path

def move_remaining_real_estate_files():
    """Move all remaining real estate related files to appropriate hub locations"""
    
    base_aai = Path(r'C:\Users\Brandon\AAI')
    hub_base = Path(r'C:\Users\Brandon\AAI\Master-Real-Estate-Hub')
    
    moves = []
    errors = []
    
    # 1. Move Task files
    task_files = [
        ('Tasks/WHOLESALE-REAL-ESTATE-MIGRATION-COMPLETE.md', 
         '06-Archive-Legacy/Tasks/WHOLESALE-REAL-ESTATE-MIGRATION-COMPLETE.md'),
    ]
    
    # 2. Move Learning files
    learning_files = [
        ('AI-Intelligence/brain/workflows/feedback-learning/wre-migration-learning-capture.yaml',
         '06-Archive-Legacy/Learning-Files/wre-migration-learning-capture.yaml'),
    ]
    
    # 3. Move Log files
    log_files = [
        ('AI-Intelligence/brain/logs/wre-migration-analysis-aug6-2025.md',
         '06-Archive-Legacy/Migration-Logs/wre-migration-analysis-aug6-2025.md'),
    ]
    
    # 4. Move Hearth & Home synthesis
    hearth_files = [
        ('Projects/ideas/synthesis/hearth-home-website-review/phase3-integrated-assessment.md',
         '01-Active-Projects/Hearth-Home-Website/phase3-integrated-assessment.md'),
    ]
    
    # 5. Move migration scripts to archive
    script_files = [
        ('create_real_estate_hub.py', '06-Archive-Legacy/Migration-Scripts/create_real_estate_hub.py'),
        ('create_real_estate_hub.ps1', '06-Archive-Legacy/Migration-Scripts/create_real_estate_hub.ps1'),
        ('create_real_estate_hub.bat', '06-Archive-Legacy/Migration-Scripts/create_real_estate_hub.bat'),
        ('move_wholesale_files.py', '06-Archive-Legacy/Migration-Scripts/move_wholesale_files.py'),
    ]
    
    # Combine all file moves
    all_moves = task_files + learning_files + log_files + hearth_files + script_files
    
    # Process each move
    for src_rel, dst_rel in all_moves:
        src_path = base_aai / src_rel
        dst_path = hub_base / dst_rel
        
        try:
            if src_path.exists():
                # Create destination directory if needed
                dst_path.parent.mkdir(parents=True, exist_ok=True)
                
                # Move the file
                shutil.move(str(src_path), str(dst_path))
                moves.append(f"Moved: {src_rel} → {dst_rel}")
                print(f"✓ Moved: {src_rel}")
            else:
                print(f"⚠ Skipped (not found): {src_rel}")
        except Exception as e:
            errors.append(f"Error moving {src_rel}: {str(e)}")
            print(f"✗ Error: {src_rel} - {str(e)}")
    
    # Report results
    print("\n" + "="*60)
    print("CONSOLIDATION COMPLETE")
    print("="*60)
    print(f"\nSuccessfully moved: {len(moves)} files")
    
    if moves:
        print("\nMoved files:")
        for move in moves:
            print(f"  {move}")
    
    if errors:
        print(f"\nErrors encountered: {len(errors)}")
        for error in errors:
            print(f"  {error}")
    else:
        print("\n✅ All files moved successfully with no errors!")
    
    # Create summary file
    summary_path = hub_base / "CONSOLIDATION-SUMMARY.md"
    with open(summary_path, 'w') as f:
        f.write("# Real Estate Hub Consolidation Summary\n\n")
        f.write(f"**Date**: 2025-08-08\n")
        f.write(f"**Files Moved**: {len(moves)}\n")
        f.write(f"**Errors**: {len(errors)}\n\n")
        
        f.write("## Files Successfully Moved\n\n")
        for move in moves:
            f.write(f"- {move}\n")
        
        if errors:
            f.write("\n## Errors Encountered\n\n")
            for error in errors:
                f.write(f"- {error}\n")
        
        f.write("\n## Hub Structure\n\n")
        f.write("```\n")
        f.write("Master-Real-Estate-Hub/\n")
        f.write("├── 01-Active-Projects/\n")
        f.write("│   ├── Wholesale-Real-Estate/\n")
        f.write("│   ├── Hearth-Home-Website/\n")
        f.write("│   └── Satellite-Property-Analysis/\n")
        f.write("├── 02-Research-Analysis/\n")
        f.write("├── 03-Documentation-Standards/\n")
        f.write("├── 04-N8N-Workflows/\n")
        f.write("├── 05-Testing-Infrastructure/\n")
        f.write("└── 06-Archive-Legacy/\n")
        f.write("    ├── Tasks/\n")
        f.write("    ├── Learning-Files/\n")
        f.write("    ├── Migration-Logs/\n")
        f.write("    └── Migration-Scripts/\n")
        f.write("```\n")
    
    print(f"\n📄 Summary saved to: {summary_path}")
    
    return len(errors) == 0

if __name__ == "__main__":
    success = move_remaining_real_estate_files()
    exit(0 if success else 1)