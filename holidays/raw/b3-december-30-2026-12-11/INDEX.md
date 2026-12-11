<!-- SPDX-License-Identifier: MIT-0 -->

# B3 December 30, 2026 weekly equity options

Retrieved December 11, 2026 UTC for [exchange-hours-rs #419](https://github.com/SharurTrading/exchange-hours-rs/issues/419).

| Artifact | Operator source | Scope |
| --- | --- | --- |
| COTAHIST_D09122026.ZIP | [December 9 daily data](https://bvmf.bmfbovespa.com.br/InstDados/SerHist/COTAHIST_D09122026.ZIP) | Lists December W5 options on stocks, including BEEFL332W5 and PETRX379W5, with expiration 20261230. |
| COTAHIST_D10122026.ZIP | [December 10 daily data](https://bvmf.bmfbovespa.com.br/InstDados/SerHist/COTAHIST_D10122026.ZIP) | Independently lists December W5 options on stocks, including ABEVL161W5 and ABEVX151W5, with expiration 20261230. |
| SeriesHistoricas_Layout.pdf | [B3 record layout](https://www.b3.com.br/data/files/33/67/B9/50/D84057102C784E47AC094EA8/SeriesHistoricas_Layout.pdf) | Defines fixed-width trade-date, ticker, market-type and option expiration fields. |

Record type 01 uses one-based positions 3–10 for trade date, 13–24 for
ticker, 25–27 for market type, and 203–210 for option expiration. Markets
070 and 080 are listed call and put options. These bytes identify the
December W5 exercise date. Circular 055/2026-VNC separately gives the
cash-market matching phases. The January exception in Circular
066/2026-VNC gives the separate January contract schedule.
