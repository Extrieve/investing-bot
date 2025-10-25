# Investing Bot (Appendix-2 USA Universe)

**Purpose:** As-automated-as-possible ETF investing bot restricted to your firm-approved Appendix 2 USA list.

- **Universe control:** `data/whitelist.csv` (generated from your PDF).
- **Three sleeves:** Trend core, Factor diversifier, Income/carry.
- **Execution modes:**
  - `tickets` (default): Emits order tickets + Slack/email alerts for quick manual entry in Fidelity.
  - `ibkr`: Optional auto-execution via IBKR API (paper first), if you ever decide to route via a broker with an API.

> This repo never places trades at Fidelity directly (no retail API). It enforces your whitelist and logs everything for compliance.

## Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py --config ./config/config.yaml --date latest
```

Artifacts:
- **Reports:** CSV tickets + position/PNL snapshots under `./reports`.
- **Logs:** Console + JSON summaries.

## Config
Edit `config/config.yaml`:
- Adjust sleeve tickers/weights.
- Switch `execution.mode` to `ibkr` only after IB Gateway/TWS is running (paper).

## Notes
- Uses `yfinance` for end-of-day data by default; plug real-time vendors if needed.
- Enforces whitelist membership and can ingest an `exclude_csv` for Appendix 3 items.
