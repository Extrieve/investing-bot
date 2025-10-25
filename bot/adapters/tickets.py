
import json, csv, os, time, requests
from pathlib import Path

def emit_tickets(orders, out_dir="./reports", slack_webhook=""):
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    ts = time.strftime("%Y%m%d-%H%M%S")
    path = Path(out_dir) / f"orders-{ts}.csv"
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["symbol","side","qty","type","limit","reason"])
        for o in orders:
            w.writerow([o["symbol"], o["side"], o["qty"], o["type"], o.get("limit",""), o.get("reason","")])
    # Slack (optional)
    if slack_webhook:
        text = "Order tickets generated:\n" + "\n".join([f'{o["side"]} {o["qty"]} {o["symbol"]} {o["type"]}' for o in orders])
        try:
            requests.post(slack_webhook, json={"text": text}, timeout=5)
        except Exception:
            pass
    return str(path)
