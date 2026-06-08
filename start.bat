@echo off
setlocal
set PORT=%1
if "%PORT%"=="" set PORT=8080
cd /d "%~dp0"
python serve.py --port %PORT%
if errorlevel 1 python3 serve.py --port %PORT%
pause
