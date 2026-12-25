# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=1.2,<3"]
# ///
"""Swing AI MCP connector: lets Claude and other AI agents ask a Swing AI server for research.

It holds no market data and no screening logic. It sends the question to SWING_API with the user's own SWING_KEY
and returns the answer unchanged. Run: uv run mcp/swing_ai_mcp.py
"""
from __future__ import annotations

import json
import os
import re
from typing import Literal
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener

try:  # mcp 2.x
    from mcp.server.mcpserver import MCPServer as Server
except ImportError:  # mcp 1.x
    from mcp.server.fastmcp import FastMCP as Server

Universe = Literal["india_large", "india_mid", "india_small", "us_mega", "us_large_x", "us_mid", "us_small"]
IndiaUniverse = Literal["india_large", "india_mid", "india_small"]
LOCAL = {"localhost", "127.0.0.1", "::1"}

server = Server("swing-ai", instructions=(
    "Swing-trading research on Indian (NSE) and US stocks. Every number must come from these tools, never from memory. "
    "Each answer holds as_of, partial_bar, sources, evidence and data: give the date, and repeat evidence.verdict when there is one. "
    "If partial_bar is true, the session had not closed. Treat US results as a watchlist: tests found no reliable edge there. "
    "Do not tell the user to buy or sell. End with: Research output, not investment advice."))


class NoRedirect(HTTPRedirectHandler):
    """A redirect could carry the user's key to another site, so none are followed."""

    def redirect_request(self, *args, **kwargs):
        return None


_open = build_opener(NoRedirect).open


def ask(path: str, **params) -> str:
    base, key = os.environ.get("SWING_API", "").strip().rstrip("/"), os.environ.get("SWING_KEY", "").strip()
    if not base:
        return "Swing AI is not connected: set SWING_API to the address of a Swing AI server."
    url = urlsplit(base)
    if url.scheme != "https" and not (url.scheme == "http" and url.hostname in LOCAL):
        return "SWING_API must start with https://, so your key is not sent in the clear."
    query = urlencode({k: v for k, v in params.items() if v is not None})
    request = Request(f"{base}/api/v1/{path}" + (f"?{query}" if query else ""),
                      headers={"Accept": "application/json", "User-Agent": "swing-ai-mcp", **({"Authorization": f"Bearer {key}"} if key else {})})
    try:
        with _open(request, timeout=300) as reply:  # the first request for a market each day is slow
            return reply.read().decode()
    except HTTPError as e:
        if 300 <= e.code < 400:
            return "The server tried to redirect. Set SWING_API to its final address."
        hint = {401: " Create or check your key in the app under Settings, API keys.",
                429: f" Wait {e.headers.get('Retry-After') or 60} seconds."}.get(e.code, "")
        try:
            body = json.loads(e.read())
            reason = body.get("error") or body.get("detail") or ""
        except (ValueError, AttributeError):
            reason = ""
        return f"Swing AI returned {e.code} for {path}. {reason}{hint}".strip()
    except (URLError, TimeoutError, OSError) as e:
        return f"Could not reach Swing AI for {path}: {getattr(e, 'reason', e)}"


def about(kind: str, ticker: str) -> str:
    t = ticker.strip().upper()
    if not re.fullmatch(r"[A-Z0-9&._-]{1,20}", t):
        return "That is not a ticker. NSE tickers end in .NS, such as TITAN.NS. US tickers are plain, such as MU."
    return ask(f"{kind}/{quote(t, safe='')}")


@server.tool()
def momentum_list() -> str:
    """The 20 strongest of the 250 most traded NSE companies, made once a month (India only). The rule that held up best in
    our tests. Always give both its yearly return and its 49% fall."""
    return ask("momentum/india")


@server.tool()
def sector_catchup(universe: Universe, mode: Literal["laggard", "co_leader"] = "laggard") -> str:
    """Sectors whose leader already ran, and the sound, fairly priced companies behind it. NOT PROVEN: an idea list."""
    return ask(f"catchup/{universe}", mode=mode)


@server.tool()
def stock(ticker: str) -> str:
    """Everything on one stock: trend, quality, P/E, crowd mood, price levels, patterns, results and headlines."""
    return about("stock", ticker)


@server.tool()
def quotes(tickers: str) -> str:
    """Last close of several stocks. Comma-separated, such as TITAN.NS,MU."""
    return ask("quotes", tickers=tickers.replace(" ", "").upper())


@server.tool()
def brief(universe: Universe) -> str:
    """The day in one market: trend, gainers, pullbacks, dips and stocks to look at."""
    return ask(f"brief/{universe}")


@server.tool()
def dips(universe: Universe) -> str:
    """Stocks that fell in the last session, best rebound odds first."""
    return ask(f"dips/{universe}")


@server.tool()
def pullbacks(universe: Universe) -> str:
    """Strong stocks near their one-year high that dropped at least 3% in three days."""
    return ask(f"scan/{universe}", only="leader_pullback")


@server.tool()
def sectors(universe: Universe) -> str:
    """Which sectors are leading, improving, weakening or lagging."""
    return ask(f"sectors/{universe}")


@server.tool()
def market_health(universe: Universe) -> str:
    """How many stocks are rising, day by day, and whether the market is in an uptrend, choppy or in a downtrend."""
    return ask(f"breadth/{universe}")


@server.tool()
def earnings(ticker: str) -> str:
    """The next results date for a stock and how it has moved after past results."""
    return about("earnings", ticker)


@server.tool()
def borrowed_money(ticker: str) -> str:
    """How much of an NSE stock is held with broker loans (MTF), and whether that is rising or falling."""
    return about("mtf/stock", ticker)


@server.tool()
def borrowed_money_ranking(universe: IndiaUniverse, order: Literal["crowded", "flushed"] = "crowded") -> str:
    """NSE stocks with the most borrowed money, or those where it was just cleared out."""
    return ask(f"mtf/crowding/{universe}", order=order)


@server.tool()
def position_size(capital: float, risk_pct: float, entry: float, stop: float) -> str:
    """How many shares fit a chosen loss, and the win rate the trade needs to break even. The server does not save these numbers."""
    return ask("size", capital=capital, risk_pct=risk_pct, entry=entry, stop=stop)


if __name__ == "__main__":
    server.run()
