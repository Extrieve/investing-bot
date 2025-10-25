# Investing Bot - Complete Setup Guide

## ✅ Completed Steps
- [x] Virtual environment created
- [x] Dependencies installed
- [x] Bot tested successfully
- [x] Order tickets generated

## 🎯 Next Steps for Full Automation

### 1. Add Slack Notifications (Recommended)

Get real-time order notifications sent to your phone/desktop:

1. **Create a Slack Incoming Webhook:**
   - Go to https://api.slack.com/messaging/webhooks
   - Click "Create New App" → "From scratch"
   - Name it "Trading Bot" and select your workspace
   - Go to "Incoming Webhooks" → Enable it
   - Click "Add New Webhook to Workspace"
   - Select the channel (e.g., #trading-signals)
   - Copy the webhook URL (looks like `https://hooks.slack.com/services/...`)

2. **Add to config:**
   ```bash
   # Edit config/config.yaml
   # Update this line:
   slack_webhook: "https://hooks.slack.com/services/YOUR/WEBHOOK/URL"
   ```

3. **Test it:**
   ```bash
   python run.py --config config/config.yaml
   ```
   You should receive a Slack message with your order tickets!

### 2. Schedule Daily Runs (Automation)

#### Option A: Windows Task Scheduler (Recommended for NYC)

1. **Create a batch file** `run_bot.bat`:
   ```batch
   @echo off
   cd /d C:\Users\nicol\Github\investing-bot
   call venv\Scripts\activate.bat
   python run.py --config config/config.yaml
   pause
   ```

2. **Schedule it:**
   - Open Task Scheduler (Win + R → `taskschd.msc`)
   - Create Basic Task
   - Name: "Trading Bot Daily Run"
   - Trigger: Daily at 8:00 AM EST (before market open)
   - Action: Start a program → Select your `run_bot.bat`
   - Check "Run whether user is logged on or not"

#### Option B: Python Schedule (Simpler)

Create `scheduler.py`:
```python
import schedule
import time
import subprocess
from datetime import datetime

def run_bot():
    print(f"Running bot at {datetime.now()}")
    subprocess.run([
        "venv/Scripts/python",
        "run.py",
        "--config", "config/config.yaml"
    ])

# Run Monday at 8:00 AM EST
schedule.every().monday.at("08:00").do(run_bot)

print("Scheduler started. Press Ctrl+C to stop.")
while True:
    schedule.run_pending()
    time.sleep(60)
```

Run it in the background:
```bash
source venv/Scripts/activate
python scheduler.py
```

### 3. Customize Your Strategy

Edit `config/config.yaml` to adjust:

- **Portfolio size:** `starting_value: 100000` (change to your actual value)
- **Risk limits:**
  - `max_pos_weight: 0.15` (max 15% per position)
  - `per_trade_risk: 0.0075` (0.75% risk per trade)
- **Rebalance frequency:** `weekly` or `monthly`
- **Sleeve weights:**
  - `trend_core: 0.55` (55% growth-oriented)
  - `factors: 0.25` (25% quality/value)
  - `income: 0.20` (20% fixed income)

### 4. Execute Orders in Fidelity

When you receive the order tickets (CSV or Slack):

1. **Log into Fidelity.com**
2. **Go to Trade → Stocks/ETFs**
3. **For each order in the CSV:**
   - Symbol: Copy from CSV
   - Action: BUY
   - Quantity: Copy from CSV
   - Order Type: MARKET
   - Click "Preview Order" → "Place Order"

**Pro tip:** Use Fidelity Active Trader Pro's "Quick Trade" panel for faster entry.

### 5. Optional: Enable IBKR Auto-Execution

If you want **fully automated execution** (no manual clicking):

1. **Open an Interactive Brokers account** (supports API trading)
2. **Install TWS (Trader Workstation)** or IB Gateway
3. **Update config:**
   ```yaml
   execution:
     mode: "ibkr"  # Change from "tickets" to "ibkr"
   
   ibkr:
     host: "127.0.0.1"
     port: 7497  # Paper trading port (7496 for live)
     client_id: 7
     dry_run: true  # Keep true for testing!
   ```
4. **Start in paper mode first** to test without real money
5. **Run the bot** - orders will execute automatically

### 6. Monitor & Maintain

- **Check reports:** All orders are saved to `reports/orders-YYYYMMDD-HHMMSS.csv`
- **Review weekly:** Compare positions vs. targets
- **Update whitelist:** Edit `data/whitelist.csv` to add/remove tickers
- **Adjust risk:** Modify `config/config.yaml` as market conditions change

## 🔒 Safety Features Already Built In

- ✅ **Whitelist enforcement** - Only trades approved tickers
- ✅ **Position limits** - Max 15% per position by default
- ✅ **Risk caps** - Per-trade risk limited to 0.75%
- ✅ **Data validation** - Checks for empty/bad data before trading
- ✅ **Audit trail** - All orders timestamped and logged

## 📊 Understanding Your Orders

Your first run generated 20 positions. This represents:
- **55% Trend Core** (VOO, ITOT, SPY, USMV, IEF, TLT, GLD, SLV)
- **25% Quality/Value Factors** (VLUE, VTV, QUAL, DGRO, IJR)
- **20% Income/Bonds** (VCIT, SGOV, SHY, IEI, STIP, TIP, XYLD)

All diversified across asset classes per your appendix-2 whitelist.

## 🆘 Troubleshooting

### "No price data retrieved"
- Check internet connection
- Try upgrading yfinance: `pip install --upgrade yfinance`
- Wait a few minutes (rate limiting)

### Slack not working
- Verify webhook URL is correct
- Check channel permissions
- Test webhook: `curl -X POST -H 'Content-type: application/json' --data '{"text":"Test"}' YOUR_WEBHOOK_URL`

### Orders look wrong
- Review `config/config.yaml` settings
- Check `starting_value` matches your capital
- Verify sleeve weights sum to ~1.0

## 📧 Support & Enhancements

Want to add:
- Tax-loss harvesting?
- Rebalancing thresholds?
- Email notifications?
- Web dashboard?
- Sell/trim logic?

Just ask! The architecture is modular and ready to extend.

---

**Current Status:** ✅ Bot is working and ready for daily use!

**Your Next Action:** 
1. Set up Slack webhook (5 minutes)
2. Schedule daily runs (10 minutes)
3. Review and execute first orders in Fidelity
