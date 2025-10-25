
import json, os, csv
from pathlib import Path
import pandas as pd

def read_whitelist(path: str) -> set:
    df = pd.read_csv(path)
    # Expect a column "Ticker"
    tickers = set(df["Ticker"].str.upper().str.strip())
    return tickers

def write_csv(path: str, rows, header):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    import csv
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
