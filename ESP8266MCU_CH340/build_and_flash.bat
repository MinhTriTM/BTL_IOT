@echo off
"C:\Program Files\Arduino CLI\arduino-cli.exe" compile --fqbn esp8266:esp8266:nodemcuv2 "%~dp0."
if %errorlevel% neq 0 exit /b %errorlevel%
echo.
set /p COM=Enter COM Port (e.g. COM3): 
"C:\Program Files\Arduino CLI\arduino-cli.exe" upload -p %COM% --fqbn esp8266:esp8266:nodemcuv2 "%~dp0."
pause
