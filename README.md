# Investing Bot (Appendix-2 USA Universe)

**Purpose:** Automated ETF investing bot restricted to your firm-approved Appendix 2 USA list.

✅ **Status:** Fully operational and tested on 2025-10-25

## 🚀 Quick Start (You Are Here!)

### Already Completed ✅
- Virtual environment created (`venv`)
- All dependencies installed
- Bot successfully tested
- First orders generated: `reports/orders-20251025-171019.csv`

### What You Can Do Right Now

#### Option 1: Run Bot Manually (Double-click)
```bash
# Just double-click:
run_bot.bat
```

#### Option 2: Run from Terminal
```bash
source venv/Scripts/activate
python run.py --config config/config.yaml
```

#### Option 3: Automated Daily Runs
```bash
# Double-click to start scheduler:
start_scheduler.bat

# Or from terminal:
source venv/Scripts/activate
python scheduler.py
```

## 📋 What This Bot Does

- **Universe control:** `data/whitelist.csv` (your Appendix 2 approved tickers)
- **Three sleeves:** 
  - 55% Trend Core (VOO, SPY, IEF, TLT, GLD, etc.)
  - 25% Factors (VLUE, VTV, QUAL, DGRO, IJR)
  - 20% Income (VCIT, SGOV, SHY, TIP, XYLD)
- **Execution modes:**
  - `tickets` ✅ (current): Generates order CSV + Slack alerts → You confirm in Fidelity
  - `ibkr` (optional): Auto-execution via Interactive Brokers API

> **Note:** This bot never trades directly in Fidelity (no retail API available). It generates actionable tickets that you confirm manually or routes to IBKR if configured.

## 🎯 Next Steps

1. **Add Slack notifications** (optional but recommended)
   - See `SETUP_GUIDE.md` for detailed instructions
   - Get order alerts on your phone instantly

2. **Review your first orders**
   - Check `reports/orders-20251025-171019.csv`
   - 20 buy orders totaling ~$100k allocation

3. **Execute in Fidelity**
   - Log into Fidelity.com
   - Enter each order from the CSV
   - Or set up Fidelity Active Trader Pro for faster entry

4. **Automate daily runs**
   - Use `start_scheduler.bat` for continuous automation
   - Bot runs Mon-Fri at 8:00 AM EST (before market open)

## 📁 Project Structure

```
investing-bot/
├── bot/
│   ├── adapters/       # Data (yfinance) & execution (IBKR)
│   ├── strategies/     # Trend, factors, income logic
│   └── utils/          # I/O helpers
├── config/
│   └── config.yaml     # All settings (sleeves, risk, execution)
├── data/
│   └── whitelist.csv   # Your Appendix-2 approved tickers
├── reports/            # Generated order tickets & logs
├── venv/               # Virtual environment (isolated packages)
├── run.py              # Main entry point
├── scheduler.py        # Automated daily scheduler
├── run_bot.bat         # Windows: single run
├── start_scheduler.bat # Windows: continuous automation
└── SETUP_GUIDE.md      # Detailed setup instructions
```

## Config
Edit `config/config.yaml`:
- Adjust sleeve tickers/weights.
- Switch `execution.mode` to `ibkr` only after IB Gateway/TWS is running (paper).

## Notes
- Uses `yfinance` for end-of-day data by default; plug real-time vendors if needed.
- Enforces whitelist membership and can ingest an `exclude_csv` for Appendix 3 items.
