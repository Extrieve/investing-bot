
import time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pandas as pd
import yfinance as yf


def get_prices(tickers, days=400):
    if not tickers:
        return pd.DataFrame()
    
    # Use NYC timezone (America/New_York)
    nyc_tz = ZoneInfo("America/New_York")
    now = datetime.now(nyc_tz)
    end = now.date()
    start = end - timedelta(days=int(days*1.5))
    
    # Download tickers one by one to avoid rate limiting
    frames = []
    failed = []
    
    for i, ticker in enumerate(tickers):
        try:
            # Add small delay between requests
            if i > 0:
                time.sleep(0.5)
            
            print(f"Downloading {ticker}... ({i+1}/{len(tickers)})", end='\r')
            
            # Download single ticker
            ticker_obj = yf.Ticker(ticker)
            hist = ticker_obj.history(start=start, end=end, auto_adjust=True)
            
            if not hist.empty and 'Close' in hist.columns:
                s = hist['Close'].rename(ticker)
                frames.append(s)
            else:
                failed.append(ticker)
                
        except Exception as e:
            print(f"\nWarning: Failed to download {ticker}: {e}")
            failed.append(ticker)
            continue
    
    print()  # New line after progress
    
    if failed:
        print(f"Failed to download {len(failed)} tickers: {failed}")
    
    if not frames:
        print("No price data was successfully downloaded.")
        return pd.DataFrame()
    
    print(f"Successfully downloaded {len(frames)} out of {len(tickers)} tickers")
    prices = pd.concat(frames, axis=1).dropna(how="all")
    return prices
