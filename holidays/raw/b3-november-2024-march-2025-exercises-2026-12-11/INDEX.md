# B3 equity-option exercises from November 2024 through March 2025

Retrieved 2026-12-11 UTC. Circular 132/2024-PRE states the exercise schedule in force from 4 November. Circular 153/2024-PRE restates it unchanged, and Circular 012/2025-PRE carries forward the principal cash exercise session from 17 February. The exact URL and checksum for each COTAHIST daily ZIP is in SERIES.tsv.

Reproduce the counts by extracting each ZIP's single fixed-width member and reading type 01 records. Keep option-market codes 070 and 080 at byte slice [24:27], then require both trade date [2:10] and expiration [202:210] to equal the indexed date. A ticker at [12:24] ends in W1 through W5 for a weekly series. The record layout is retained under holidays/raw/b3-december-30-2026-12-11/. Counts are detail records. The 14 November ZIP establishes the exercise before the 15 November closure.
