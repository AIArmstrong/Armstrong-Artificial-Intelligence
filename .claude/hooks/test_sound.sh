#!/bin/bash
# Test script for AAI sound notification system

echo "🎵 AAI Sound System Test"
echo "========================"

SOUND_FILE="/mnt/c/Users/Brandon/AAI/Voicy_At_Your_Service_Sir.mp3"

# Check if sound file exists
if [ ! -f "$SOUND_FILE" ]; then
    echo "❌ FATAL: Sound file not found at $SOUND_FILE"
    exit 1
fi

echo "✅ Sound file found: $SOUND_FILE"

# Test the bulletproof PowerShell script
echo ""
echo "Testing bulletproof PowerShell method..."
powershell.exe -ExecutionPolicy Bypass -File "C:\Users\Brandon\AAI\.claude\hooks\bulletproof_sound.ps1" -SoundFile "C:\Users\Brandon\AAI\Voicy_At_Your_Service_Sir.mp3"

if [ $? -eq 0 ]; then
    echo "✅ PowerShell method SUCCESS!"
else
    echo "❌ PowerShell method failed"
fi

echo ""
echo "🔧 Testing original method for comparison..."
powershell.exe -ExecutionPolicy Bypass -Command "Add-Type -AssemblyName presentationCore; \$MediaPlayer = New-Object System.Windows.Media.MediaPlayer; \$MediaPlayer.Open([uri]'C:\\Users\\Brandon\\AAI\\Voicy_At_Your_Service_Sir.mp3'); \$MediaPlayer.Play(); Start-Sleep -Seconds 3"

echo ""
echo "Test complete. If you heard sound, the system is working!"