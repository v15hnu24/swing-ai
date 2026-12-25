# Evidence

## Sector catch-up: NOT PROVEN

Question: inside a working sector, do stocks that trail the leader do better than the others over the next 21 sessions?

Replay of 25 Dec 2026, 12 months. A "hit" is a close at least 2.5% above the next session's close within 21 sessions.
Sector leaders are excluded. The interval is a 95% block bootstrap, because overlapping windows are not independent.

| Universe | Mode | Stock-days | Hit rate | Others | Difference, 95% interval | Mean return |
|---|---|---|---|---|---|---|
| india_mid | laggard | 9,094 | 59.1% | 67.8% | -3.5 pts [-18.7, +7.8] | -0.9% |
| india_mid | co_leader | 1,348 | 66.9% | 58.2% | +6.1 pts [-1.5, +10.8] | +0.2% |
| us_mid | laggard | 48,793 | 67.8% | 61.0% | +3.0 pts [-2.1, +11.2] | -0.2% |
| us_mid | co_leader | 5,202 | 60.7% | 68.5% | -2.9 pts [-11.0, +4.0] | -0.4% |

The difference is averaged by date, so it is not simply one hit rate minus the other.

- Every interval includes zero, and the two markets point in opposite directions.
- A year holds only about 9 or 10 non-overlapping 21-session windows. That is very little data.
- A stock can touch +2.5% and still finish lower. Mean returns were close to zero or negative, before costs.
- Quality, P/E, euphoria and MTF filters were **not** tested. We have no point-in-time fundamentals, and using today's would leak the future.
- The universes are today's index members, so companies that dropped out are missing. That flatters every hit rate.

## Broker leverage (MTF): NOT APPLIED

Over 12 months of `india_mid`, the most leveraged fifth of stocks touched +2% within 5 sessions 54.8% of the time, against 63.0% for the
least leveraged. Inside the dip setup the order reversed, on small samples. MTF is shown as context and does not change any score.
The catch-up screen excludes crowded names as a preference, not because a replay supports it.

## Chart patterns, 2012 to 2026

Tested on 25 Dec 2026: about 39 patterns, first on 2012-2019, then confirmed on 2020-2026, against the average stock on the same days.
India uses every NSE stock that traded, including companies that later failed. US results use today's index members, which flatters them.

- **What held up in India:** strong stocks that stay strong, including strong stocks on a pullback, held 1 to 3 months. The gain was roughly
  0.2 to 1.8 points per trade after costs.
- **What did not:** double bottoms, head and shoulders, cup with handle, flags, triangles, golden crosses and candlestick signals.
- **Next-day prediction:** using only what was known on day N, next-day direction was right 54.6% of the time in India, where always saying
  "down" from open to close scored 55.5%, and 50.8% in the US. Neither covers trading costs.
- **Portfolio reality:** a 20-stock momentum rule returned about 23% a year before tax with a 49% fall on the way. Choosing the best strategy
  known at the time, year by year, returned 15.7%, the same as a midcap index fund.
- **US:** no reliable edge. Treat US output as a watchlist.
