# Bulletproof Sound Player for AAI Notification Hook
# Multiple fallback methods with proper synchronization

param(
    [Parameter(Mandatory=$true)]
    [string]$SoundFile
)

$methods = @(
    "MediaPlayer_Sync",
    "WMP_COM", 
    "WMP_Process",
    "VLC_Process"
)

function Test-MediaPlayer-Sync {
    param([string]$file)
    try {
        Add-Type -AssemblyName presentationCore
        $MediaPlayer = New-Object System.Windows.Media.MediaPlayer
        $MediaPlayer.Open([uri]$file)
        $MediaPlayer.Play()
        
        # Wait for the media to load and get duration
        $timeout = 0
        while (-not $MediaPlayer.NaturalDuration.HasTimeSpan -and $timeout -lt 50) {
            Start-Sleep -Milliseconds 100
            $timeout++
        }
        
        if ($MediaPlayer.NaturalDuration.HasTimeSpan) {
            # Wait for the full duration of the audio file
            $duration = $MediaPlayer.NaturalDuration.TimeSpan.TotalMilliseconds
            Write-Host "Playing audio for $([math]::Round($duration/1000, 1)) seconds..."
            Start-Sleep -Milliseconds ([math]::Max($duration, 1000))  # At least 1 second minimum
        } else {
            # Fallback: wait a reasonable amount of time
            Write-Host "Could not determine duration, using fallback timing..."
            Start-Sleep -Milliseconds 3000  # 3 seconds fallback
        }
        
        $MediaPlayer.Close()
        return $true
    }
    catch {
        Write-Host "MediaPlayer method failed: $($_.Exception.Message)"
        return $false
    }
}

function Test-WMP-COM {
    param([string]$file)
    try {
        $wmp = New-Object -ComObject WMPlayer.OCX
        $wmp.URL = $file
        $wmp.controls.play()
        
        # Wait for media to start playing (state 3 = Playing)
        $timeout = 0
        while ($wmp.playState -ne 3 -and $timeout -lt 50) {
            Start-Sleep -Milliseconds 100
            $timeout++
            if ($wmp.playState -eq 0) { break }  # 0 = Undefined (error)
        }
        
        Write-Host "WMP is playing audio... waiting for completion"
        
        # Wait for playback to complete (state 1 = Stopped, state 8 = MediaEnded)
        while ($wmp.playState -ne 1 -and $wmp.playState -ne 8) {
            Start-Sleep -Milliseconds 200
            # Additional safety check: if playState becomes undefined, break
            if ($wmp.playState -eq 0) { 
                Write-Host "Playback ended unexpectedly"
                break 
            }
        }
        
        Write-Host "Audio playback completed"
        [System.Runtime.InteropServices.Marshal]::ReleaseComObject($wmp) | Out-Null
        return $true
    }
    catch {
        Write-Host "WMP COM method failed: $($_.Exception.Message)"
        return $false
    }
}

function Test-WMP-Process {
    param([string]$file)
    try {
        $process = Start-Process -FilePath "wmplayer.exe" -ArgumentList "/play", "/close", "`"$file`"" -PassThru -WindowStyle Hidden
        $process.WaitForExit(10000)  # 10 second timeout
        return $true
    }
    catch {
        Write-Host "WMP Process method failed: $($_.Exception.Message)"
        return $false
    }
}

function Test-VLC-Process {
    param([string]$file)
    try {
        $vlcPath = Get-Command "vlc.exe" -ErrorAction SilentlyContinue
        if (-not $vlcPath) {
            $vlcPaths = @(
                "${env:ProgramFiles}\VideoLAN\VLC\vlc.exe",
                "${env:ProgramFiles(x86)}\VideoLAN\VLC\vlc.exe"
            )
            $vlcPath = $vlcPaths | Where-Object { Test-Path $_ } | Select-Object -First 1
        }
        
        if ($vlcPath) {
            $process = Start-Process -FilePath $vlcPath -ArgumentList "--intf", "dummy", "--play-and-exit", "`"$file`"" -PassThru -WindowStyle Hidden
            $process.WaitForExit(10000)  # 10 second timeout
            return $true
        }
        return $false
    }
    catch {
        Write-Host "VLC method failed: $($_.Exception.Message)"
        return $false
    }
}

# Test if sound file exists
if (-not (Test-Path $SoundFile)) {
    Write-Host "ERROR: Sound file not found: $SoundFile"
    exit 1
}

Write-Host "🎵 Testing sound playback methods for: $SoundFile"

# Try each method until one succeeds
foreach ($method in $methods) {
    Write-Host "Trying method: $method"
    
    $success = switch ($method) {
        "MediaPlayer_Sync" { Test-MediaPlayer-Sync $SoundFile }
        "WMP_COM" { Test-WMP-COM $SoundFile }
        "WMP_Process" { Test-WMP-Process $SoundFile }
        "VLC_Process" { Test-VLC-Process $SoundFile }
    }
    
    if ($success) {
        Write-Host "✅ SUCCESS: Method '$method' worked!"
        exit 0
    } else {
        Write-Host "❌ FAILED: Method '$method' did not work"
    }
}

Write-Host "🚫 All methods failed. Sound may not be available."
exit 1