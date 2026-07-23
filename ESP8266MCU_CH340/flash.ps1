# PowerShell 7 Build & Flash Script for ESP8266 CH340
$cli = "C:\Program Files\Arduino CLI\arduino-cli.exe"

Write-Host "=== ESP8266 CH340 FIRMWARE FLASH TOOL ===" -ForegroundColor Green
Write-Host "[1/2] Compiling ESP8266MCU_CH340.ino..." -ForegroundColor Cyan

& $cli compile --fqbn esp8266:esp8266:nodemcuv2 $PSScriptRoot

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n[2/2] Connected Serial Devices:" -ForegroundColor Cyan
    & $cli board list

    $port = Read-Host "`nEnter COM Port (e.g. COM3, COM4)"
    if (-not $port) { $port = "COM3" }

    Write-Host "`nUploading Firmware to $port..." -ForegroundColor Yellow
    & $cli upload -p $port --fqbn esp8266:esp8266:nodemcuv2 $PSScriptRoot

    if ($LASTEXITCODE -eq 0) {
        Write-Host "`n🟢 SUCCESS! ESP8266 FLASHED SUCCESSFULLY!" -ForegroundColor Green
    } else {
        Write-Host "`n🔴 FLASH FAILED! Check USB Connection." -ForegroundColor Red
    }
} else {
    Write-Host "`n🔴 Compilation Failed!" -ForegroundColor Red
}
