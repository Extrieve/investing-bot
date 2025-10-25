@echo off
REM Trading Bot - Single Run
REM Double-click this file to run the bot once

echo ========================================
echo Trading Bot - Manual Run
echo ========================================
echo.

cd /d "%~dp0"
call venv\Scripts\activate.bat

echo Running bot...
python run.py --config config/config.yaml

echo.
echo ========================================
echo Bot execution completed
echo Check reports folder for orders
echo ========================================
echo.
pause
