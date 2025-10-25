
import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

def get_prices(tickers, days=400):
    if not tickers:
        return pd.DataFrame()
    end = datetime.utcnow().date()
    start = end - timedelta(days=int(days*1.5))
    data = yf.download(tickers, start=start, end=end, group_by='ticker', auto_adjust=True, progress=False)
    # Return close price wide-frame
    frames = []
    for t in tickers:
        try:
            s = data[t]['Close'].rename(t)
            frames.append(s)
        except Exception:
            pass
    if not frames:
        return pd.DataFrame()
    prices = pd.concat(frames, axis=1).dropna(how="all")
    return prices
