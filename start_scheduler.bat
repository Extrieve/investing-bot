@echo off
REM Trading Bot - Scheduler (Runs continuously)
REM This will run the bot at scheduled times

echo ========================================
echo Trading Bot - Automated Scheduler
echo ========================================
echo.
echo This will run the bot automatically at:
echo - Monday-Friday at 8:00 AM NYC time
echo.
echo Press Ctrl+C to stop the scheduler
echo.
echo Starting in 3 seconds...
timeout /t 3 /nobreak > nul

cd /d "%~dp0"
call venv\Scripts\activate.bat

python scheduler.py

pause
