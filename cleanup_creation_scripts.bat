@echo off
echo Cleaning up temporary creation scripts...

del create_real_estate_hub.py 2>nul
del create_real_estate_hub.ps1 2>nul
del create_real_estate_hub.bat 2>nul
del create_folders_direct.py 2>nul
del execute_folder_creation.py 2>nul
del simple_folder_creator.py 2>nul
del run_folder_creation.py 2>nul

echo Cleanup complete!
del "%~f0"