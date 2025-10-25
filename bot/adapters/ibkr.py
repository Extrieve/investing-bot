
# Optional IBKR auto-execution adapter (paper first). Requires TWS/IB Gateway running.
from ib_insync import IB, Stock, MarketOrder, LimitOrder
import asyncio

class IBKRExec:
    def __init__(self, host, port, client_id, dry_run=True):
        self.host, self.port, self.client_id = host, port, client_id
        self.dry_run = dry_run
        self.ib = IB()

    async def __aenter__(self):
        await self.ib.connectAsync(self.host, self.port, clientId=self.client_id)
        return self

    async def __aexit__(self, exc_type, exc, tb):
        self.ib.disconnect()

    async def place_orders(self, orders):
        if self.dry_run:
            return {"status":"dry_run","orders":orders}
        for o in orders:
            sym = o["symbol"]
            side = o["side"]
            qty = int(o["qty"])
            typ = o["type"].upper()
            limit = o.get("limit")
            contract = Stock(sym, "SMART", "USD")
            if typ == "MKT":
                order = MarketOrder("BUY" if side=="BUY" else "SELL", qty)
            else:
                order = LimitOrder("BUY" if side=="BUY" else "SELL", qty, float(limit))
            self.ib.placeOrder(contract, order)
        return {"status":"submitted","count":len(orders)}
