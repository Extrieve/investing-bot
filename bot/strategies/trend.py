
import numpy as np
import pandas as pd


def moving_average(signal_series, window):
    return signal_series.rolling(window).mean()

def trend_targets(prices: pd.DataFrame, universe: list, lookbacks=(50,200), vol_target=0.12):
    # Simple uptrend: 50dma > 200dma; otherwise tilt to bonds/gold if present
    present = [t for t in universe if t in prices.columns]
    if not present:
        return {}
    
    # Check if we have enough data
    if len(prices) < lookbacks[1]:
        print(f"Warning: Not enough data for trend calculation. Need {lookbacks[1]} days, have {len(prices)}")
        return {t: 0.0 for t in present}
    
    ma_short = prices[present].rolling(lookbacks[0]).mean().iloc[-1]
    ma_long  = prices[present].rolling(lookbacks[1]).mean().iloc[-1]
    up = (ma_short > ma_long).astype(float)
    # Normalize to sum 1 over present universe (avoid zero division)
    if up.sum() == 0:
        # if nothing in uptrend, return zero weights (another sleeve will pick defensive assets)
        return {t: 0.0 for t in present}
    w = up / up.sum()
    return {t: float(w[t]) for t in present}
