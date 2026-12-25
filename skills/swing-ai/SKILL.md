---
name: swing-ai
description: Swing-trading research for Indian (NSE) and US stocks from a Swing AI server. Finds fundamentally sound large and mid caps trailing a sector leader that already ran, at a P/E near their sector's, without crowd euphoria or crowded broker leverage (MTF). Also covers single-stock dossiers, dips, pullbacks, sectors, breadth, earnings and position sizing. Use when the user names a stock, asks what to look at, asks who is next in a sector, or asks how leveraged an NSE stock is.
---

# Swing AI

All numbers come from the server. Never supply a price, return, ratio, probability or headline from memory.
If a call fails, say which one and what it returned. If a field is null, say it is unavailable.

Read [references/method.md](references/method.md) before explaining why a stock passed a screen, and
[references/evidence.md](references/evidence.md) before saying how well a screen works.

## Connect

If the `swing-ai` MCP tools are available, use them instead of the commands below. They return the same answers.

`SWING_API` is the address of a Swing AI server. If it is not set, ask the user for it; do not answer from memory or other sources instead.
`SWING_KEY` is the user's own key, made in the app under Settings, API keys. On a 401, ask the user to create or check it. On a 429, wait the number of seconds given.

```bash
curl -s "${SWING_API:?set SWING_API to your Swing AI server address}/api/v1/catchup/india_mid" -H "Authorization: Bearer ${SWING_KEY:-}"
```

The first request for a universe can take a minute or more. Allow 300 seconds. Parameters are listed at `/openapi.json` on the same server.

## Choose the endpoint

| The user asks | Path under `/api/v1/` |
|---|---|
| Strongest stocks, a monthly list, what did best in tests (India only) | `momentum/india` |
| Last close of several stocks | `quotes?tickers=TITAN.NS,MU` |
| Who is next in a sector, good stocks that have not run | `catchup/{universe}` (`?mode=laggard` or `co_leader`) |
| About one stock | `stock/{ticker}` |
| How leveraged a stock is | `mtf/stock/{ticker}` (NSE only) |
| Which stocks are crowded, or have been flushed | `mtf/crowding/{india universe}?order=crowded` or `flushed` |
| Total leverage in the Indian market | `mtf/book` |
| What to look at today | `brief/{universe}` |
| Stocks that fell | `dips/{universe}` |
| Strong stocks on a pullback | `scan/{universe}?only=leader_pullback` |
| Strong sectors, market health | `sectors/{universe}`, `breadth/{universe}` |
| Results | `earnings/{ticker}` |
| How many shares | `size?capital=&risk_pct=&entry=&stop=` |

Universes: `india_large`, `india_mid`, `india_small`, `us_mega`, `us_large_x`, `us_mid`, `us_small`. NSE tickers end in `.NS`.

## Read the envelope first

Every response is `{as_of, partial_bar, sources, evidence, data}`.

- `partial_bar: true` means the session had not closed when prices were saved. Say so, and do not call them closing prices.
- `evidence.verdict` says how far to trust a screen. Repeat it. `NOT PROVEN` means an idea list, not a signal.
- `mtf_state: "corp. action?"` means a bonus or split probably changed the share count. Tell the user to verify it.

## Answer

For the momentum list, always give both numbers from its evidence: the yearly return and the 49% fall.

1. What the data shows, in one line.
2. Three to five numbers from the response, with the `as_of` date.
3. The evidence verdict and the biggest risk.
4. For a catch-up result, also name the sector leader, the stock's P/E against its sector's, its euphoria and its MTF state.

Describe what passed a screen. Do not tell the user to buy or sell, and do not tailor advice to their finances. If a trade is sized,
report `breakeven_win_rate`; do not compare it with a hit rate measured without a stop. End with: "Research output, not investment advice."
