@echo off
setlocal
cd /d "%~dp0kit\WT143-LocalKit"
net session >nul 2>&1
if errorlevel 1 (
  echo Requesting administrator rights - click Yes in the UAC prompt.
  powershell -NoProfile -Command "Start-Process -FilePath '%~f0' -Verb RunAs"
  exit /b
)
echo Adding outbound-block firewall rules for this old game copy only...
".venv\Scripts\python.exe" "kit.py" firewall
if errorlevel 1 goto fail
echo.
echo Running CHECK (localhost must work, outside must be blocked with 10013)...
".venv\Scripts\python.exe" "kit.py" check
if errorlevel 1 goto fail
echo.
echo All good. Now run 2-START.cmd (do NOT run it as administrator).
pause
exit /b 0

:fail
echo.
echo Something failed - keep this window open and tell the agent the text above.
pause
exit /b 1
