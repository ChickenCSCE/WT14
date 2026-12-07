@echo off
setlocal EnableExtensions
cd /d "%~dp0"
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0ensure-chinese.ps1"
echo.
call "%~dp02-START.cmd"
