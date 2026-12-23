@echo off
setlocal
set "SCRIPT=%~dp0battery_guard.py"

if not exist "%SCRIPT%" (
    echo Could not find battery_guard.py.
    pause
    exit /b 1
)

for /f "delims=" %%P in ('where pythonw.exe 2^>nul') do (
    set "PYTHONW=%%P"
    goto found
)

:found
if not defined PYTHONW (
    echo pythonw.exe was not found. Install Python and add it to PATH.
    pause
    exit /b 1
)

set "STARTUP=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"
(
    echo @echo off
    echo start "" "%PYTHONW%" "%SCRIPT%"
) > "%STARTUP%\DellG15BatteryProtection.bat"

echo Automatic startup has been enabled.
pause
