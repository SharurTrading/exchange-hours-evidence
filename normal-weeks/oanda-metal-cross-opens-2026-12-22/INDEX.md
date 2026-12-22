# OANDA gold and silver cross opens, read 2026-12-22 UTC

Midpoint candles from OANDA's practice price service for every gold and silver
instrument it lists: `XAU/USD`, `XAG/USD` and the 19 crosses. They answer one
question: on which opening day did the crosses leave the `18:10 - 16:58` New
York grid that OANDA's page printed for them from 2021-12-14 to 2023-06-05?

**Answer:** opening day Sunday **2024-02-11**, the day the USD pairs changed.

## Files

| File | What it holds |
|---|---|
| `findings.csv` | Every count and result used on this page |
| `capture.py` | Reads the candles into a private folder |
| `extract_times.py` | Takes only the candle start times from that folder |
| `derive.py` | Writes `findings.csv` from those times |
| `instruments-metals.json` | The 21 instrument names |
| `SHA256SUMS.txt` | The digest of each file above and of this page |

A candle's time is the start of its bucket and it exists only if the price
updated in that bucket. All reads used `api-fxpractice.oanda.com`, on
2026-12-22 between 09:10 and 09:35 UTC.

## The candle data is retained privately

The feed was read as bytes, and the raw replies are retained privately under
OANDA's terms, as they were for the earlier readings cited as `MARKET-DATA`.
Two of the licences OANDA publishes for its price service are quoted here, as read
on 2026-12-22 UTC. Which one binds the account used is not stated here.

- [OANDA Australia Pty Ltd, 9 March 2023](https://docs.oanda.com/08e6cd7a-75bb-4afc-8d64-1b761e2def1b/OAU_API_LICENSE_AGREEMENT_-_8_March23.pdf),
  2(i): the licensee will `not transmit, publish, disseminate, duplicate,
  display, disclose, offer or otherwise provide, in any form whatsoever, the
  OANDA Rates or Prices to any third party`;
- [OANDA Europe Limited, December 2021](https://www.oanda.com/assets/documents/1068/OANDA_Europe_Ltd_API_Locence_Agreeement.pdf),
  4.3(d): `You must not: [...] disclose, in any form whatsoever, the FXTrade
  Rates to any other person`.

Nothing supplied by OANDA is reproduced here beyond the instrument names and the
findings below. The private files are:

| Private file | Replies | What it covers | sha256 |
|---|---:|---|---|
| `boundary-m1.jsonl.gz` | 15,330 | One-minute, 16:50 to 18:20 New York (from 16:55 on Sundays), every date but Saturdays, 21 instruments | `4f0b6c20fa07c91ff6e3fa579661786898f74e7cc9da0090392a16cc6322aa64` |
| `boundary-s5.jsonl.gz` | 651 | Five-second, the same hours and instruments, 2024-02-05..16 and four sample weeks | `e46c5499168044c9cd07ba4443361629528dcdc63ee9c3c0bf26e77f052a04b3` |
| `auckland-m1.jsonl.gz` | 2,436 | One-minute, 06:50 to 07:15 Auckland, Tuesday to Saturday, three NZD instruments and `XAU_EUR` | `d7b91f9c82d4b9f7407effdd49d3e674541e4562e8bb3630f2473847627c0095` |
| `auckland-s5.jsonl.gz` | 30 | Five-second, the same hours, 2024-02-05..17, the three NZD instruments; not used for a finding | `9ff5b4f9faf19b1d82bfea13c64dc227e050403be383d9b0374c56892fccca73` |
| `day-m1.jsonl.gz` | 24 | One-minute, whole sessions opened 2024-02-07..14 | `a3d98c81a1a50fe4a9eb83d4eed3e21279d76b19b18740dff57f90b10fa6fdfe` |

Each is the files `capture.py` wrote for one set, joined in name order. No
digest of a single reply is given, because where a reply holds one candle its
price could be guessed from the digest.

## Repeating the readings

Anyone with an OANDA practice key can repeat them. Put the key in `OANDA_APIKEY`
and run this from the folder that holds the scripts. It makes about 18,000 small
requests, four at a time, and writes about 9 MB of prices to the folder in `out`,
which must stay private:

```bash
out=/path/to/a/private/folder
python3 capture.py "$out" boundary-m1 boundary M1 all 2021-12-01 2024-03-31
python3 capture.py "$out" boundary-s5 boundary S5 all 2024-02-05 2024-02-16
python3 capture.py "$out" boundary-s5 boundary S5 all 2021-12-13 2021-12-17
python3 capture.py "$out" boundary-s5 boundary S5 all 2022-06-06 2022-06-10
python3 capture.py "$out" boundary-s5 boundary S5 all 2023-06-05 2023-06-09
python3 capture.py "$out" boundary-s5 boundary S5 all 2023-10-30 2023-11-03
python3 capture.py "$out" auckland-m1 auckland M1 XAU_NZD,XAG_NZD,NZD_USD,XAU_EUR 2021-12-01 2024-03-31
python3 capture.py "$out" day-m1 day M1 XAU_NZD,XAG_NZD,NZD_USD,XAU_EUR 2024-02-07 2024-02-14
python3 derive.py "$out" "$out/findings.csv"
```

The result matches `findings.csv` as long as OANDA still serves the same
history. Run on the private replies, `derive.py` writes exactly this file. A
reader without a key has to take the findings as reported.

`capture.py` is not byte for byte the script that ran. The first version, used
for the instrument names and `boundary-m1`, took the key from a file named in
the environment. The whole-day window was added before `day-m1` was read. The
output folder argument, the `all` shorthand and the help text came afterwards.
The hours requested and the way replies are saved never changed.

## What the readings show

**The crosses' earlier open, 2021-12-14 to 2024-02-08.** There were 563 Sunday
to Thursday evenings and 555 had quotes. The other eight are quiet for the USD
pairs too: 2021-12-23, 2022-04-14, 2022-08-28, 2022-12-25, 2023-01-01,
2023-04-06, 2023-12-24 and 2023-12-31. Across the 19 crosses that is 10,535
instrument evenings with a quote. It is ten short of 555 times 19 because ten
crosses have no candle by 18:20 on Sunday 2022-06-26: the AUD, EUR, GBP, JPY and
NZD crosses of both metals. Of the 10,535:

- 10,504 begin in the 18:10 minute;
- 30 begin at 18:12 to 18:14. All are silver, `XAU/XAG` included, on
  2023-10-02, 2023-10-11 and 2023-10-15, when `XAG/USD` was as late;
- one begins earlier: `XAU/XAG` at 18:09 on 2023-10-25. The next evening it
  began at 18:10 again.

`XAU/USD` has an 18:03 candle on 553 of those evenings, so prices were
updating while the crosses were still silent.

**The change.** Five-second starts around the weekend, New York time:

| Instruments | Thu 02-08 open | Fri 02-09 last | Sun 02-11 open | Mon 02-12 last | Mon 02-12, after 16:58:00 and before 16:59:00 |
|---|---|---|---|---|---|
| 17 crosses, all but NZD | 18:10:00 | 16:58:00 or earlier | 18:04:55 | 16:59:00 or 16:59:05 | 3 to 11 |
| `XAU_NZD` | 18:10:00 | 16:57:55 | 18:07:40 | 16:59:45 | 9 |
| `XAG_NZD` | 18:10:00 | 16:57:50 | 18:10:40 | 16:59:45 | 7 |
| `XAU_USD`, `XAG_USD` | 18:03:00 | 16:58:00, 16:57:15 | 18:04:55 | 16:59:00 | 10, 2 |

The earlier grid is closed from 16:58 and until 18:10. All 19 crosses quoted
after 16:58:00 on Monday 2024-02-12, and 18 of them before 18:10 on Sunday
2024-02-11. In the sampled weeks before the change no cross has a five-second
start after 16:58:00 and before 16:59:00. The session opened on Sunday
2024-02-11 is therefore on the later grid, and no session opens between it and
the one opened on Thursday 2024-02-08.

**The close moved with the open.** Before the change no cross has a one-minute
candle starting from 16:59 to 18:08. The last one before 17:00 starts at 16:58
or earlier, and in the sampled weeks its only five-second start in that minute
is 16:58:00 itself. From 2024-02-12 the 16:59 minute is usually present.

**The NZD break** (`XAU/NZD`, `XAG/NZD`), Auckland time:

- 2021-12-14 to 2023-10-21: no quote from 06:59 to 07:02, in all three clock
  differences between Auckland and New York. The break follows Auckland. The page's
  `12:58; 13:03` New York is right only when Auckland is 18 hours ahead;
- 2023-10-24 to 2024-02-10: both crosses quoted through the break on all 78
  dates with candles, while `NZD/USD` kept it;
- from 2024-02-13: the break is back, with the last start at 06:59 and the
  first at 07:04.

**Stray quotes from the NZD crosses.** On the evening of Monday 2024-02-12 both
quoted inside the daily break: `XAU/NZD` from 17:01 to 17:38, 17:46 to 17:50 and
18:00 to 18:04, `XAG/NZD` from 18:00 to 18:04. Both then went silent until
18:33. No other evening read has an NZD cross inside that break.

They also have a few candles in a session OANDA's page prints as closed, Good
Friday, trade date 2024-03-29: `XAU/NZD` at 18:04, 18:05, 18:06, 18:11 and 18:13
on Thursday 2024-03-28 and at 14:04 on Friday, `XAG/NZD` at 18:04 and 14:04. No
other cross has one in the hours read. OANDA published nothing about either date's
strays that is held here.

## What they do not show

- A midpoint candle is a price update, not proof that an order could trade.
  The minute values of both grids come from OANDA's page; the candles only say
  which printed grid a session followed.
- The crosses' earlier grid lies wholly inside the later one, so no single
  quote can prove the earlier grid. Up to 2024-02-08 it rests on the page to
  2023-06-05 and, after that, on 177 quoted evenings in a row with the same first
  minute (`XAU/XAG` once a minute early, silver late on three). The later grid
  is proved by quotes.
- Nothing explains why the NZD crosses lost their break in October 2023, or
  why they quoted on 2024-02-12 and Good Friday 2024. No session time should be
  drawn from any of these.
- Candles before 2021-12-14 were read, but no page held here prints the crosses
  before that date.
- This is the practice service. That the live service matches was not checked.
