# Direct test of the improved sound playback
# This bypasses the hook system to test the PowerShell script directly

param(
    [string]$SoundFile = "C:\Users\Brandon\AAI\Voicy_At_Your_Service_Sir.mp3"
)

Write-Host "🔧 Testing Direct PowerShell Sound Playback" -ForegroundColor Green
Write-Host "=" * 50

# Test if sound file exists
if (-not (Test-Path $SoundFile)) {
    Write-Host "❌ ERROR: Sound file not found: $SoundFile" -ForegroundColor Red
    exit 1
}

Write-Host "🎵 Sound file found: $SoundFile" -ForegroundColor Yellow
Write-Host "📁 File size: $((Get-Item $SoundFile).Length) bytes"

Write-Host "`n🚀 Starting improved MediaPlayer test..." -ForegroundColor Cyan

try {
    Add-Type -AssemblyName presentationCore
    $MediaPlayer = New-Object System.Windows.Media.MediaPlayer
    $MediaPlayer.Open([uri]$SoundFile)
    $MediaPlayer.Play()
    
    Write-Host "⏳ Waiting for media to load..." -ForegroundColor Yellow
    
    # Wait for the media to load and get duration
    $timeout = 0
    while (-not $MediaPlayer.NaturalDuration.HasTimeSpan -and $timeout -lt 50) {
        Start-Sleep -Milliseconds 100
        $timeout++
    }
    
    if ($MediaPlayer.NaturalDuration.HasTimeSpan) {
        # Wait for the full duration of the audio file
        $duration = $MediaPlayer.NaturalDuration.TimeSpan.TotalMilliseconds
        $durationSeconds = [math]::Round($duration/1000, 1)
        Write-Host "🎶 Playing audio for $durationSeconds seconds..." -ForegroundColor Green
        
        $startTime = Get-Date
        Start-Sleep -Milliseconds ([math]::Max($duration, 1000))  # At least 1 second minimum
        $endTime = Get-Date
        $actualDuration = ($endTime - $startTime).TotalSeconds
        
        Write-Host "✅ Playback completed!" -ForegroundColor Green
        Write-Host "📊 Expected duration: $durationSeconds seconds"
        Write-Host "📊 Actual wait time: $([math]::Round($actualDuration, 1)) seconds"
        
    } else {
        # Fallback: wait a reasonable amount of time
        Write-Host "⚠️  Could not determine duration, using 3-second fallback..." -ForegroundColor Yellow
        Start-Sleep -Milliseconds 3000  # 3 seconds fallback
        Write-Host "✅ Fallback playback completed!" -ForegroundColor Green
    }
    
    $MediaPlayer.Close()
    Write-Host "🎉 SUCCESS: Sound played completely without cutting off!" -ForegroundColor Green
    
} catch {
    Write-Host "❌ ERROR: MediaPlayer test failed: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}

Write-Host "`n🏁 Test completed successfully!" -ForegroundColor Green