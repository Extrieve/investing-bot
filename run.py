import argparse

import numpy as np
import pandas as pd
import yaml

from bot.adapters.data_yf import get_prices
from bot.adapters.ibkr import IBKRExec
from bot.adapters.tickets import emit_tickets
from bot.strategies.factors import equal_weights
from bot.strategies.income import ladder_weights
from bot.strategies.trend import trend_targets
from bot.utils.io import read_whitelist


def clamp_weights(weights, max_pos):
    # scale down any that exceed cap, then renorm to 1
    if not weights:
        return {}
    capped = {k:min(v, max_pos) for k,v in weights.items()}
    s = sum(capped.values())
    if s == 0:
        return {k:0.0 for k in capped}
    return {k:v/s for k,v in capped.items()}

def main(cfg_path, date="latest"):
    cfg = yaml.safe_load(open(cfg_path))
    wl = read_whitelist(cfg["compliance"]["whitelist_csv"])

    # Build target sleeves
    sleeves = cfg["sleeves"]
    all_tickers = sorted(set([t for v in sleeves.values() for t in v["tickers"]]))
    # Enforce whitelist
    allowed = [t for t in all_tickers if t in wl]

    prices = get_prices(allowed, days=cfg["data"]["lookback_days"])
    
    if prices.empty:
        print("ERROR: No price data was retrieved. Check your internet connection and try again.")
        return

    # Trend
    tr = sleeves["trend_core"]
    t_univ = [t for t in tr["tickers"] if t in prices.columns]
    t_w = trend_targets(prices, t_univ, lookbacks=tuple(tr["lookbacks"]), vol_target=tr["vol_target"])
    # Factors
    f = sleeves["factors"]
    f_univ = [t for t in f["tickers"] if t in prices.columns]
    f_w = equal_weights(f_univ)
    # Income
    inc = sleeves["income"]
    i_univ = [t for t in inc["tickers"] if t in prices.columns]
    i_w = ladder_weights(i_univ)

    # Combine with sleeve weights
    tw, fw, iw = tr["target_weight"], f["target_weight"], inc["target_weight"]
    combined = {}
    for k,v in t_w.items():
        combined[k] = combined.get(k,0)+v*tw
    for k,v in f_w.items():
        combined[k] = combined.get(k,0)+v*fw
    for k,v in i_w.items():
        combined[k] = combined.get(k,0)+v*iw

    combined = clamp_weights(combined, cfg["portfolio"]["max_pos_weight"])

    # Create synthetic current holdings (0) and target orders to reach target weights on $ starting_value
    port_val = cfg["portfolio"]["starting_value"]
    last = prices.iloc[-1]
    orders = []
    for sym, w in combined.items():
        if sym not in last or last[sym] != last[sym]:
            continue
        dollar = port_val * w
        qty = int(dollar / float(last[sym]))
        if qty <= 0:
            continue
        orders.append({"symbol": sym, "side": "BUY", "qty": qty, "type": "MKT", "reason": "init target allocation"})

    if cfg["execution"]["mode"] == "tickets":
        path = emit_tickets(orders, out_dir=cfg["tickets"]["out_dir"], slack_webhook=cfg["tickets"].get("slack_webhook",""))
        print("Tickets written to:", path)
    elif cfg["execution"]["mode"] == "ibkr":
        import asyncio
        ibc = IBKRExec(cfg["ibkr"]["host"], cfg["ibkr"]["port"], cfg["ibkr"]["client_id"], cfg["ibkr"]["dry_run"])
        async def go():
            async with ibc as ex:
                res = await ex.place_orders(orders)
                print(res)
        asyncio.get_event_loop().run_until_complete(go())

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--date", default="latest")
    args = ap.parse_args()
    main(args.config, args.date)
