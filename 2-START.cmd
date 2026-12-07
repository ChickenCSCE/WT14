@echo off
setlocal EnableExtensions
title War Thunder 1.43.7.55 - offline launcher
cd /d "%~dp0kit\WT143-LocalKit"
if errorlevel 1 (
  echo Cannot enter the kit folder.
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" (
  echo The Python environment is missing.
  pause
  exit /b 1
)
set "LOG=%~dp0last-run.log"
echo Starting the local server, then War Thunder 1.43.7.55...
echo Wait for LOCAL READY in this window, then log in with:
echo    offline-test@example.invalid
echo    test123
echo.
echo Output is also saved to D:\WT143\last-run.log
echo.
powershell -NoProfile -ExecutionPolicy Bypass -Command "& { & '.\.venv\Scripts\python.exe' 'kit.py' run 2>&1 | Tee-Object -FilePath '%LOG%' | Out-Host }"
set "RC=%ERRORLEVEL%"
echo.
echo Session ended with exit code %RC%.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0cleanup-leftovers.ps1"
pause