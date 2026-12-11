# B3 equity-option exercises from March through October 2025

Retrieved 2026-12-11 UTC. Circular 017/2025-VNC and Circular 040/2025-PRE retain the exercise schedule in force from 10 March. Circular 040/2025-VNC introduces the succeeding cash schedule effective 3 November. The exact URL and checksum for each of the 34 COTAHIST daily ZIPs is in SERIES.tsv.

Reproduce the counts by extracting each ZIP's single fixed-width member and reading type 01 records. Keep option-market codes 070 and 080 at byte slice [24:27], then require both the trade date at [2:10] and expiration at [202:210] to equal the indexed date. A ticker at [12:24] ends in W1 through W5 for a weekly series. The retained B3 record layout is in holidays/raw/b3-december-30-2026-12-11/. Counts refer to detail records.
