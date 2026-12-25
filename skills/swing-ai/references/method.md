# How Swing AI thinks

## The idea

A strong theme rarely stays in one stock. When a sector's leader has already made a big move, attention can spread to the other good
companies in that sector. Nvidia and Micron are the example that started this.

So instead of chasing the leader, look one step behind it: sound businesses in the same sector that have not moved as much, are not
overpriced for that sector, and are not already crowded. The aim is modest, about 2 to 3% over a month.

## The questions, in order

1. **Has a leader really run?** The sector's best stock is up at least 25% over 6 months.
2. **Is the sector still working?** Its median stock is up over the last month. If only the leader rose, that is one company's story.
3. **Who is behind?** Large and mid caps that trail the leader by 10 points or more.
4. **Is it a good business?** Quality score of 50 or more: returns on equity, margins, growth, cash flow and debt, ranked against peers.
5. **Is the price fair for its sector?** P/E within 35% of the sector's median. A P/E of 50 can be normal in one sector and extreme in another.
6. **Is the crowd already there?** Euphoria score of 60 or less. It blends recent run-up, volume, RSI and distance from the 52-week high.
7. **Is it held on borrowed money?** For NSE stocks, MTF exposure should not be crowded. If leveraged holders are forced out, they all sell at once.
8. **Can it travel that far?** Its normal daily range has to make a 2.5% move in a month plausible.

If nothing passes, the answer is "nothing today". That is a useful result.

## Rules we hold ourselves to

- **Numbers come from the app, never from the AI's memory.**
- **Every answer carries its date and sources.** A price saved mid-session is not a closing price.
- **Every idea is tested, and a failed or unclear test is reported.** This idea is currently not proven: see [evidence.md](evidence.md).
- **A jump can be an illusion.** Bonuses and splits change share counts and prices without anyone buying.
- **The stop matters as much as the target.** Always show the win rate a trade needs to break even.

## What it cannot do

It does not predict prices, place trades, or know anyone's finances. Fundamentals and prices can be late or wrong at the source.
