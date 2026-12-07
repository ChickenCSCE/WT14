@echo off
setlocal EnableExtensions
title WT143 diagnostic
set "LOG=%~dp0diag.log"
echo [diag] %date% %time%> "%LOG%"
echo --- whoami --->> "%LOG%"
whoami /user >> "%LOG%" 2>&1
whoami /groups | findstr /i "S-1-16 S-1-5-32-544 S-1-5-32-545" >> "%LOG%" 2>&1
echo --- netsh rule count --->> "%LOG%"
netsh advfirewall firewall show rule name=all 2>&1 | findstr /c:"WT143" >> "%LOG%"
echo --- netsh one rule --->> "%LOG%"
netsh advfirewall firewall show rule name="WT143 LocalKit 3593b025abe5 aces.exe" verbose >> "%LOG%" 2>&1
echo --- kit check --->> "%LOG%"
cd /d "%~dp0kit\WT143-LocalKit"
".venv\Scripts\python.exe" "kit.py" check >> "%LOG%" 2>&1
echo --- kit check exit=%ERRORLEVEL% --->> "%LOG%"
echo.
echo Diagnostic written to D:\WT143\diag.log
echo Press any key to open it.
pause >nul
start "" notepad "%LOG%"