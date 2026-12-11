<!-- SPDX-License-Identifier: MIT-0 -->

# ASX cash shortened-session evidence for 2015 and 2019

Retrieved from ASX on 2026-12-11 UTC. Both files preserve the response bytes.
Times are Sydney local time.

| Document ID | Operator source | Dates and scope |
|---|---|---|
| `ASX-TRADE-XMAS-1546-2015` | [ASX participant notice 1546.15.12](https://www.asxonline.com/content/dam/asxonline/public/notices/2015/dec/asx_046229.pdf) | 2015-12-24 and 2015-12-31; scheduled Cash Markets closing auction and start of late trading states |
| `ASX-ETP-UPDATE-2019-11` | [ASX ETP Update, November 2019](https://www.asx.com.au/content/dam/asx/issuers/asx-investment-products-reports/etp-update/etp-update-november-2019.pdf) | 2019-12-24 and 2019-12-31; section 2 states the Cash Markets closing auction and start of late trading states |

The 2015 notice, dated 10 December, gives a Closing Single Price Auction
at **14:10:30 ±30 seconds** and late trading states commencing at **14:12**.
The PDF is one page. Its two Appendix A links both point to the
[separate phase timetable](https://www.asx.com.au/communications/notices/2015/1546.15.12.a.pdf).
That address and the corresponding ASX Online path returned HTTP 404 on
2026-12-11 UTC.

The 2019 issuer update gives the Cash Markets Closing Single Price Auction
at **14:10 ±30 seconds** and late trading states commencing at **14:12** on
both dates. The PDF refers to an attachment but contains no link to the
participant phase table. The 2019 auction interval in this source differs
by 30 seconds from the 2015 notice's interval.

The full Equity Securities participant timetable or an equivalent dated
operator source is still needed for both years. It must identify phase
boundaries and permitted actions in the late states, and reconcile the
2019 reported auction interval with the published 14:10 normal-trading
cutoff. The captures support the continuing research in
[exchange-hours-rs #422](https://github.com/SharurTrading/exchange-hours-rs/issues/422).

See [SHA256SUMS.txt](SHA256SUMS.txt) for both byte digests.
