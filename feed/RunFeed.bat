@echo off
rem One-click feed refresh: fetch sources -> data/feed.json -> git push
cd /d "%~dp0.."
where python >nul 2>nul
if errorlevel 1 (
  echo Python not found on PATH. Install python.org or point this line at your python.exe
  pause & exit /b 1
)
python feed\build_feed.py --push
echo.
pause
