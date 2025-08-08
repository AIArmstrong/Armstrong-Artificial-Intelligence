"""Run the simple folder creation script"""
import os
import sys

# Execute the folder creation
exec(open(r'C:\Users\Brandon\AAI\simple_folder_creator.py').read())

# Verify the creation
base_path = r"C:\Users\Brandon\AAI\Master-Real-Estate-Hub"
if os.path.exists(base_path):
    print("\n✅ VERIFICATION SUCCESSFUL!")
    print(f"Master-Real-Estate-Hub exists at: {base_path}")
    
    # Check main folders
    main_folders = os.listdir(base_path)
    print(f"\n📂 Found {len(main_folders)} main folders:")
    for folder in sorted(main_folders):
        full_path = os.path.join(base_path, folder)
        if os.path.isdir(full_path):
            subfolders = os.listdir(full_path)
            print(f"  ├── {folder}/ ({len(subfolders)} subfolders)")
else:
    print("\n⚠️ Folder creation could not be verified")