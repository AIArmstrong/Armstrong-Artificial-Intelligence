"""Execute the folder creation script"""
import sys
import os

# Add current directory to path
sys.path.insert(0, r'C:\Users\Brandon\AAI')

# Import and run the creation script
try:
    from create_folders_direct import create_master_real_estate_hub
    
    print("🚀 Starting Master Real Estate Hub folder creation...")
    base_path, created, existing = create_master_real_estate_hub()
    
    # Verify the structure was created
    if os.path.exists(base_path):
        print(f"\n✅ VERIFICATION: Master-Real-Estate-Hub exists at {base_path}")
        
        # List the main folders to confirm
        main_folders = os.listdir(base_path)
        if main_folders:
            print("\n📂 Main folders created:")
            for folder in sorted(main_folders):
                print(f"   - {folder}")
    else:
        print(f"\n⚠️ Warning: Could not verify folder creation at {base_path}")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()