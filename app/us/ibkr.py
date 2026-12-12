"""
Interactive Brokers connection through IB Gateway (or TWS) running on the same machine,
using the ib_async library. Your IBKR username and password are typed only into IB Gateway;
this app never sees them. It only talks to the gateway's local API port:
  IB Gateway paper 4002, live 4001  (TWS: paper 7497, live 7496)

Everything here is US stocks/ETFs only, market-on-close orders, tagged with an orderRef that
starts with "nexus-us" so the app only ever touches its own orders.
"""

import csv
import logging
import os
from datetime import date, datetime
from pathlib import Path

logger = logging.getLogger("tradeagent.ibkr")

ORDER_REF_PREFIX = "nexus-us"
DONE = {"ApiCancelled", "Cancelled", "Inactive", "Filled"}


class IBKRError(RuntimeError):
    pass


def _default_ib():
    from ib_async import IB          # imported lazily so the rest of the app runs without it
    return IB()


class IBKRClient:
    def __init__(self, host: str = "127.0.0.1", port: int = 4002, client_id: int = 17, account: str = "",
                 ib_factory=_default_ib, cache_dir: str | None = None):
        self.host, self.port, self.client_id, self.account = host, int(port), int(client_id), account
        self._factory = ib_factory
        self.ib = None
        self.cache_dir = Path(cache_dir or os.getenv("NEXUS_DATA_DIR", "data")) / "us_bars"

    # -- connection --------------------------------------------------------------------------
    async def connect(self, timeout: float = 8) -> str:
        if self.ib is not None and self.ib.isConnected():
            return self.account
        self.ib = self._factory()
        try:
            await self.ib.connectAsync(self.host, self.port, clientId=self.client_id, timeout=timeout,
                                       account=self.account or "")
        except Exception as e:  # noqa: BLE001 - shown to the user as the reason
            self.ib = None
            raise IBKRError(f"Cannot reach IB Gateway at {self.host}:{self.port} ({type(e).__name__}). "
                            "Is IB Gateway running, logged in, and is the API enabled on this port?") from e
        accounts = list(self.ib.managedAccounts() or [])
        if self.account and self.account not in accounts:
            await self.disconnect()
            raise IBKRError(f"Account {self.account} is not in this gateway login ({', '.join(accounts) or 'none'}).")
        if not self.account:
            if len(accounts) != 1:
                await self.disconnect()
                raise IBKRError("This login has several accounts; set the IBKR account id in the US settings.")
            self.account = accounts[0]
        return self.account

    async def disconnect(self):
        if self.ib is not None:
            try:
                self.ib.disconnect()
            finally:
                self.ib = None

    def _need(self):
        if self.ib is None or not self.ib.isConnected():
            raise IBKRError("Not connected to IB Gateway")
        return self.ib

    async def _contract(self, symbol: str):
        from ib_async import Stock
        ib = self._need()
        found = await ib.qualifyContractsAsync(Stock(symbol, "SMART", "USD"))
        found = [c for c in found if c is not None and getattr(c, "conId", 0)]
        if not found:
            raise IBKRError(f"IBKR does not know the US stock/ETF {symbol}")
        return found[0]

    # -- data -------------------------------------------------------------------------------
    async def daily_bars(self, symbol: str, through: date, years: int = 12) -> list[dict]:
        """
        Dividend-adjusted daily closes up to and including `through` (the last finished session),
        cached as CSV. A bar dated after `through` (a session still trading) is dropped.
        Adjusted history changes after every dividend, so it is fetched again whenever the cache is behind.
        """
        path = self.cache_dir / f"{symbol}.csv"
        cached = [r for r in read_csv(path) if r["date"] <= through.isoformat()]
        if cached and cached[-1]["date"] == through.isoformat():
            return cached
        ib = self._need()
        contract = await self._contract(symbol)
        bars = await ib.reqHistoricalDataAsync(contract, endDateTime="", durationStr=f"{years} Y",
                                               barSizeSetting="1 day", whatToShow="ADJUSTED_LAST", useRTH=True,
                                               formatDate=1)
        rows = [{"date": (b.date.isoformat() if hasattr(b.date, "isoformat") else str(b.date))[:10],
                 "close": float(b.close)} for b in bars or [] if b.close and b.close > 0]
        rows = [r for r in rows if r["date"] <= through.isoformat()]
        if not rows:
            if cached:
                return cached
            raise IBKRError(f"No price history from IBKR for {symbol}")
        write_csv(path, rows)
        return rows

    async def account_values(self) -> dict:
        ib = self._need()
        vals = await ib.accountSummaryAsync(self.account)
        out = {}
        for v in vals:
            if v.account != self.account or v.tag not in ("NetLiquidation", "TotalCashValue", "BuyingPower", "AccountType"):
                continue
            if v.tag == "AccountType":
                out["account_type"] = v.value
            elif v.currency in ("USD", "BASE", ""):
                try:
                    out[v.tag] = float(v.value)
                except ValueError:
                    pass
                out.setdefault("currency", v.currency)
        if "NetLiquidation" not in out:
            raise IBKRError("IBKR did not report the account value (NetLiquidation)")
        return {"nav": out["NetLiquidation"], "cash": out.get("TotalCashValue", 0.0),
                "account_type": out.get("account_type", ""), "currency": out.get("currency", "USD")}

    def positions(self) -> dict[str, dict]:
        ib = self._need()
        out = {}
        for p in ib.positions(self.account):
            c = p.contract
            if getattr(c, "currency", "USD") != "USD":
                continue
            out[c.symbol] = {"qty": int(round(p.position)), "avg_cost": float(p.avgCost), "sec_type": c.secType}
        return out

    # -- orders -----------------------------------------------------------------------------
    async def place_moc(self, symbol: str, side: str, qty: int, ref: str) -> dict:
        from ib_async import Order
        if side not in ("BUY", "SELL") or int(qty) <= 0:
            raise IBKRError("bad order")
        if not ref.startswith(ORDER_REF_PREFIX):
            raise IBKRError("order reference must carry the app prefix")
        ib = self._need()
        contract = await self._contract(symbol)
        order = Order(action=side, totalQuantity=int(qty), orderType="MOC", tif="DAY", orderRef=ref,
                      account=self.account, transmit=True, outsideRth=False)
        trade = ib.placeOrder(contract, order)
        return {"order_id": trade.order.orderId, "perm_id": getattr(trade.order, "permId", 0),
                "status": trade.orderStatus.status or "PendingSubmit"}

    def our_open_orders(self) -> list[dict]:
        ib = self._need()
        out = []
        for t in ib.openTrades():
            if (t.order.orderRef or "").startswith(ORDER_REF_PREFIX) and t.orderStatus.status not in DONE:
                out.append({"order_id": t.order.orderId, "symbol": t.contract.symbol, "side": t.order.action,
                            "qty": int(t.order.totalQuantity), "ref": t.order.orderRef, "status": t.orderStatus.status})
        return out

    def cancel_our_orders(self) -> int:
        ib = self._need()
        n = 0
        for t in ib.openTrades():
            if (t.order.orderRef or "").startswith(ORDER_REF_PREFIX) and t.orderStatus.status not in DONE:
                ib.cancelOrder(t.order)
                n += 1
        return n

    async def our_fills(self) -> list[dict]:
        """Today's executions of this app's orders (IBKR keeps them for the current day)."""
        ib = self._need()
        await ib.reqExecutionsAsync()
        out = []
        for f in ib.fills():
            e = f.execution
            if not (e.orderRef or "").startswith(ORDER_REF_PREFIX) or (e.acctNumber and e.acctNumber != self.account):
                continue
            cr = f.commissionReport
            out.append({"exec_id": e.execId, "order_id": e.orderId, "ref": e.orderRef, "symbol": f.contract.symbol,
                        "side": "BUY" if e.side in ("BOT", "BUY") else "SELL", "qty": int(e.shares),
                        "price": float(e.price), "commission": float(getattr(cr, "commissionAndFees", 0) or 0),
                        "time": (e.time.isoformat() if isinstance(e.time, datetime) else str(e.time))})
        return out


def read_csv(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open() as fh:
        return [{"date": r["date"], "close": float(r["close"])} for r in csv.DictReader(fh) if r.get("close")]


def write_csv(path: Path, rows: list[dict]):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["date", "close"])
        w.writeheader()
        w.writerows(rows)
    tmp.replace(path)
