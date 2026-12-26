Between the end of 1973 and the third quarter of 2026 output per hour in the US nonfarm business sector rose by 168%, but real hourly compensation, what workers are paid including benefits and adjusted for consumer prices, rose by only 66%. Until then the two grew almost in step: from 1947 to 1973 productivity grew 2.7% a year and real pay 2.5%. This dataset gives the Bureau of Labor Statistics' quarterly indexes of labor productivity, hourly compensation, real hourly compensation and unit labor costs for the nonfarm business sector since 1947.

## What stands out

- **Productivity has grown about 2.2% a year since 1947**: output per hour is five and a half times its 1947 level.
- **Real pay has grown about 1% a year since 1973**, half the pace of productivity over the same years.
- **Since the end of 2019 productivity has grown 2.3% a year**, faster than in the decade before the pandemic.

## Data

- `data/productivity.csv`: one row per quarter from 1947: indexes (2017 = 100) of output per hour, hourly compensation in current dollars, real hourly compensation and unit labor costs (compensation per unit of output), for the nonfarm business sector, seasonally adjusted.

The nonfarm business sector covers about three quarters of US output; it leaves out government, households, non-profit institutions and farms. Part of the gap between productivity and real pay comes from how each is measured: output is deflated by the prices of what businesses produce, pay by the consumer prices of what workers buy, and these have risen at different rates. Compensation includes benefits such as health insurance and employer pension contributions, and covers all workers, from the lowest paid to executives. BLS revises recent quarters as new data arrive.

## Source and licence

US Bureau of Labor Statistics, [Productivity and Costs](https://www.bls.gov/productivity/), series PRS85006093 (output per hour), PRS85006103 (hourly compensation), PRS85006153 (real hourly compensation) and PRS85006113 (unit labor costs), via the [BLS public data API](https://www.bls.gov/developers/). A work of the US federal government, in the public domain in the US; BLS asks to be cited. This package is also dedicated to the public domain.

## Upkeep

Updated monthly. A GitHub Actions job reads the series from the BLS API each month, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. BLS publishes new quarters about five weeks after each quarter ends and revises them a month later.
