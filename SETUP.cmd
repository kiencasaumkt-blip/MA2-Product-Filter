@echo off
setlocal
cd /d "%~dp0"
set "PY=python"
where py.exe >nul 2>&1
if not errorlevel 1 set "PY=py -3"
%PY% -B -X utf8 verify.py
if errorlevel 1 exit /b 1
%PY% -B -X utf8 selftest.py
if errorlevel 1 exit /b 1
echo READY - offline engine only. Follow MUSE.md for live capability checks.
exit /b 0
