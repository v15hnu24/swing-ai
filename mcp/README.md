# Swing AI connector (MCP)

Lets Claude, or any AI app that supports MCP, ask your Swing AI account for research.

> **Status: in development.** The Swing AI app is not public yet, so this needs the address of a running server.

The connector is one small file. It has no market data and no screening rules: those stay in the app.

## Set up

1. Install [uv](https://docs.astral.sh/uv/).
2. Sign in to Swing AI and create a key under **Settings, API keys**.
3. Add this to your AI app's MCP settings, with your own path, address and key:

```json
{
  "mcpServers": {
    "swing-ai": {
      "command": "uv",
      "args": ["run", "/path/to/swing-ai/mcp/swing_ai_mcp.py"],
      "env": { "SWING_API": "https://your-swing-ai-server", "SWING_KEY": "your-key" }
    }
  }
}
```

## Tools

| Tool | What it answers |
|---|---|
| `momentum_list` | The 20 strongest of the most traded NSE stocks this month |
| `sector_catchup` | The sector leader ran. Who is behind it? |
| `stock`, `quotes` | One stock in depth, or the last close of several |
| `brief`, `dips`, `pullbacks` | What happened today, what fell, which strong stocks are resting |
| `sectors`, `market_health` | Which sectors lead, and whether the market is healthy |
| `earnings` | Next results and how the stock moved after past ones |
| `borrowed_money`, `borrowed_money_ranking` | Broker loans (MTF) behind NSE stocks |
| `position_size` | How many shares fit the loss you choose |

## Your key

The key goes only to the address in `SWING_API`, which must use HTTPS unless it is on your own computer. Redirects are refused, so
another site cannot collect it. Keep keys out of files you share. You can delete a key in the app at any time.

## Test

```bash
uv run --with pytest --with "mcp>=1.2,<3" pytest -q mcp
```

Research output, not investment advice.
