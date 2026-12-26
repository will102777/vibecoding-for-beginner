@echo off
setlocal
pushd "%~dp0" || exit /b 1
python -B skills/vibecoding-for-beginner/scripts/dashboard.py STATUS.json --snapshot STATUS-memory.json --live
if errorlevel 1 pause
popd
endlocal
