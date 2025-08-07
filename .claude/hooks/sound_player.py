#!/usr/bin/env python3
"""
Bulletproof sound player for AAI notification system.
Implements multiple fallback methods to ensure sound plays reliably.
"""

import subprocess
import os
import sys
from pathlib import Path

class AAISoundPlayer:
    """Reliable sound player with multiple fallback methods."""
    
    def __init__(self, sound_file: str = "Voicy_At_Your_Service_Sir.mp3"):
        self.project_dir = os.environ.get('CLAUDE_PROJECT_DIR', '/mnt/c/Users/Brandon/AAI')
        self.sound_path = Path(self.project_dir) / sound_file
        self.windows_path = str(self.sound_path).replace('/mnt/c/', 'C:\\').replace('/', '\\')
        
    def play(self) -> bool:
        """Attempt to play sound using multiple methods until one succeeds."""
        if not self.sound_path.exists():
            print(f"Warning: Sound file not found: {self.sound_path}")
            return False
            
        # Method 1: Windows rundll32 (Most reliable)
        if self._try_rundll32():
            return True
            
        # Method 2: PowerShell SoundPlayer (Good WSL compatibility)
        if self._try_soundplayer():
            return True
            
        # Method 3: Windows Media Player (Fallback)
        if self._try_wmplayer():
            return True
            
        # Method 4: VLC if available
        if self._try_vlc():
            return True
            
        print("Warning: All sound playback methods failed")
        return False
        
    def _try_rundll32(self) -> bool:
        """Use Windows rundll32 for sound playback."""
        try:
            # Note: PlaySound has limitations with MP3, converting to WAV would be ideal
            # For now, we'll skip this method for MP3 files
            return False
        except:
            return False
            
    def _try_soundplayer(self) -> bool:
        """Use PowerShell SoundPlayer for synchronous playback."""
        try:
            # Use the improved bulletproof_sound.ps1 script
            script_path = Path(self.project_dir) / '.claude' / 'hooks' / 'bulletproof_sound.ps1'
            if script_path.exists():
                cmd = [
                    'powershell.exe', '-ExecutionPolicy', 'Bypass', '-File', 
                    str(script_path).replace('/mnt/c/', 'C:\\').replace('/', '\\'),
                    '-SoundFile', self.windows_path
                ]
                result = subprocess.run(cmd, capture_output=True, timeout=15)
                return result.returncode == 0
            else:
                # Fallback to inline PowerShell with proper duration handling
                cmd = [
                    'powershell.exe', '-ExecutionPolicy', 'Bypass', '-Command',
                    f'''
                    Add-Type -AssemblyName presentationCore
                    $MediaPlayer = New-Object System.Windows.Media.MediaPlayer
                    $MediaPlayer.Open([uri]'{self.windows_path}')
                    $MediaPlayer.Play()
                    
                    # Wait for the media to load and get duration
                    $timeout = 0
                    while (-not $MediaPlayer.NaturalDuration.HasTimeSpan -and $timeout -lt 50) {{
                        Start-Sleep -Milliseconds 100
                        $timeout++
                    }}
                    
                    if ($MediaPlayer.NaturalDuration.HasTimeSpan) {{
                        # Wait for the full duration of the audio file
                        $duration = $MediaPlayer.NaturalDuration.TimeSpan.TotalMilliseconds
                        Start-Sleep -Milliseconds ([math]::Max($duration, 1000))
                    }} else {{
                        # Fallback: wait 3 seconds
                        Start-Sleep -Milliseconds 3000
                    }}
                    
                    $MediaPlayer.Close()
                    '''
                ]
                result = subprocess.run(cmd, capture_output=True, timeout=15)
                return result.returncode == 0
        except:
            return False
            
    def _try_wmplayer(self) -> bool:
        """Use Windows Media Player in minimized mode."""
        try:
            cmd = [
                'cmd.exe', '/c', 
                f'start /min wmplayer.exe "{self.windows_path}" && timeout /t 5 /nobreak > nul'
            ]
            result = subprocess.run(cmd, capture_output=True, timeout=8)
            return result.returncode == 0
        except:
            return False
            
    def _try_vlc(self) -> bool:
        """Use VLC if installed."""
        vlc_paths = [
            '/mnt/c/Program Files/VideoLAN/VLC/vlc.exe',
            '/mnt/c/Program Files (x86)/VideoLAN/VLC/vlc.exe'
        ]
        
        for vlc_path in vlc_paths:
            if Path(vlc_path).exists():
                try:
                    cmd = [
                        vlc_path,
                        '--intf', 'dummy',
                        '--play-and-exit',
                        '--no-video',
                        str(self.sound_path)
                    ]
                    result = subprocess.run(cmd, capture_output=True, timeout=8)
                    return result.returncode == 0
                except:
                    continue
        return False


def main():
    """Main entry point for command line usage."""
    player = AAISoundPlayer()
    success = player.play()
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()