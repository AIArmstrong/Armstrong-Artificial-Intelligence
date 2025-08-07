#!/bin/bash
# Simple sound trigger for testing AAI notifications

echo "🔔 Triggering AAI notification sound..."
powershell.exe -ExecutionPolicy Bypass -File "C:\Users\Brandon\AAI\.claude\hooks\bulletproof_sound.ps1" -SoundFile "C:\Users\Brandon\AAI\Voicy_At_Your_Service_Sir.mp3"

if [ $? -eq 0 ]; then
    echo "✅ Sound played successfully!"
else
    echo "❌ Sound failed to play"
fi