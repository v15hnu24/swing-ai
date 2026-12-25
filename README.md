# Swing AI

A skill that teaches an AI agent how to do swing-trading research on Indian (NSE) and US stocks: which questions to ask, in what order,
and how far to trust the answers. The numbers come from the Swing AI app, not from the AI.

> **Status:** the app is not publicly available yet. The skill needs the address of a running Swing AI server, so for now this
> repository is for reading the method. The app's code is private.
>
> This is the development branch. It adds the [connector for Claude and other AI apps](mcp/README.md).

## The thinking

When a sector's leader has already run, look at the good companies one step behind it. Keep only those that are fundamentally sound,
fairly priced for their sector, not in euphoria, and not held up by borrowed money. Aim for 2 to 3% over a month.

[The full method](skills/swing-ai/references/method.md) walks through the eight questions.

**It is not a proven edge.** A 12-month test pointed in opposite directions in India and the US, and neither result was reliable.
[The evidence](skills/swing-ai/references/evidence.md) shows the numbers.

## What the app offers

| Feature | What it answers |
|---|---|
| Momentum list | Which 20 of the most traded NSE stocks are strongest this month? The rule that held up best in our tests |
| Sector catch-up | The leader ran. Which good companies are behind it? |
| Stock dossier | Trend, quality, euphoria, levels, results and headlines for one stock |
| MTF exposure | How much of an NSE stock is held on broker leverage, and is it building or being flushed? |
| Dips and pullbacks | Which stocks fell today, and which strong stocks are resting? |
| Sectors and breadth | Which sectors are strong, and is the market healthy? |
| Earnings scenarios | What has this stock done around past results? |
| Position size | How many shares fit the risk, and what win rate does the trade need? |

Every answer includes its date, its sources, whether the session had closed, and an evidence verdict where a test exists.

## Use it

Copy the skill:

```bash
mkdir -p ~/.claude/skills && cp -r skills/swing-ai ~/.claude/skills/
```

Set your server address and the key you made in the app under Settings:

```bash
export SWING_API=https://your-swing-ai-server
export SWING_KEY=your-key
```

Then ask your agent:

- "Which sector leader has already run on Indian mid caps, and which good companies are behind it?"
- "How much of BEL is held on MTF?"
- "Is Titan expensive for its sector, and is the crowd already in it?"

## Connect an AI app

[`mcp/`](mcp/README.md) is a small open-source connector (MCP). It gives Claude or another AI app 13 tools that call your Swing AI account.

## Credits

Swing AI builds on ideas from many open-source projects. See [CREDITS.md](CREDITS.md).

Research output, not investment advice. MIT licence for the contents of this repository.
