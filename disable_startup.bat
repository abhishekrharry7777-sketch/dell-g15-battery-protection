@echo off
set "STARTUP=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\DellG15BatteryProtection.bat"

if exist "%STARTUP%" (
    del "%STARTUP%"
    echo Automatic startup has been disabled.
) else (
    echo No startup entry was found.
)

pause
