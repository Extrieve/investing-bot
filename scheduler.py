"""
Daily Scheduler for Trading Bot
Runs the bot at specified time each day (NYC timezone)
"""
import schedule
import time
import subprocess
from datetime import datetime
from zoneinfo import ZoneInfo

def run_bot():
    """Execute the trading bot"""
    nyc_tz = ZoneInfo("America/New_York")
    now = datetime.now(nyc_tz)
    print(f"\n{'='*60}")
    print(f"Running trading bot at {now.strftime('%Y-%m-%d %H:%M:%S %Z')}")
    print(f"{'='*60}\n")
    
    try:
        result = subprocess.run([
            "venv/Scripts/python.exe",
            "run.py",
            "--config", "config/config.yaml"
        ], capture_output=True, text=True)
        
        print(result.stdout)
        if result.returncode != 0:
            print(f"ERROR: {result.stderr}")
        else:
            print(f"\n✅ Bot completed successfully at {datetime.now(nyc_tz).strftime('%H:%M:%S')}")
            
    except Exception as e:
        print(f"❌ Error running bot: {e}")

# Schedule the bot to run every weekday at 8:00 AM NYC time
# (Before market open at 9:30 AM)
schedule.every().monday.at("08:00").do(run_bot)
schedule.every().tuesday.at("08:00").do(run_bot)
schedule.every().wednesday.at("08:00").do(run_bot)
schedule.every().thursday.at("08:00").do(run_bot)
schedule.every().friday.at("08:00").do(run_bot)

if __name__ == "__main__":
    nyc_tz = ZoneInfo("America/New_York")
    print(f"""
    ╔════════════════════════════════════════════════════════╗
    ║         Trading Bot Scheduler - NYC Timezone           ║
    ╚════════════════════════════════════════════════════════╝
    
    Current time: {datetime.now(nyc_tz).strftime('%Y-%m-%d %H:%M:%S %Z')}
    
    Schedule:
    • Monday-Friday at 8:00 AM EST/EDT
    
    Next run: {schedule.next_run()}
    
    Press Ctrl+C to stop the scheduler.
    """)
    
    # Optional: Run immediately on startup for testing
    # print("Running bot immediately for testing...")
    # run_bot()
    
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute
