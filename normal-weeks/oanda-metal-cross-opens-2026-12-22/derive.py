"""Rebuild findings.csv from a capture.py folder.

  python3 derive.py <capture folder> <output csv>

Needs Python 3.9 or later, no network and no key. A missing candle is a missing
observation, never a statement of closure. Times are New York starts, or
Auckland starts for the NZD break.
"""
import collections, csv, sys
from datetime import date
from zoneinfo import ZoneInfo

from extract_times import replies

NY, AKL = ZoneInfo("America/New_York"), ZoneInfo("Pacific/Auckland")
USD, NZD = ("XAU_USD", "XAG_USD"), ("XAU_NZD", "XAG_NZD")
FIRST, LAST_PAGE, CHANGE = "2021-12-14", "2023-06-05", "2024-02-11"
EARLIER, LATER = "2021-12-14 to 2024-02-08", "2024-02-11 to 2024-03-31"


def group(name):
    if name in USD + NZD or name == "XAU_XAG":
        return name
    return "8 gold crosses" if name.startswith("XAU") else "8 silver crosses"


def evenings(folder, add):
    first, early, sixteen = {}, [], collections.Counter()
    for name, day, t in replies(folder, "boundary-m1", NY):
        clock = [f"{x:%H:%M}" for x in t]
        if day >= FIRST and date.fromisoformat(day).weekday() != 4:
            first[name, day] = next((c for c in clock if c >= "17:00"), "")
        if name in USD or day < FIRST:
            continue
        if day < CHANGE:
            early += [(name, day, c) for c in clock if "16:59" <= c < "18:10"]
        elif day > CHANGE and any(c < "17:00" for c in clock):
            sixteen["16:59" in clock] += 1
    for era, inside in ((EARLIER, lambda d: d < CHANGE), (LATER, lambda d: d >= CHANGE)):
        dates = sorted({d for _, d in first if inside(d)})
        quoted = [d for d in dates if any(m for (_, day), m in first.items() if day == d)]
        add("evenings", "Sunday to Thursday", era, "all", len(dates))
        add("evenings", "Sunday to Thursday", era, "with quotes", len(quoted))
        quiet = [d for d in dates if d not in quoted]
        if quiet:
            add("evenings", "Sunday to Thursday", era, "quiet: " + " ".join(quiet), len(quiet))
        if era == EARLIER:
            add("evenings", "Sunday to Thursday", era, f"with quotes, from the last page of the earlier grid, {LAST_PAGE}", sum(d >= LAST_PAGE for d in quoted))
        crosses = {k: m for k, m in first.items() if inside(k[1]) and k[0] not in USD}
        add("evenings", "19 crosses", era, "cross evenings with a quote", sum(bool(m) for m in crosses.values()))
        silent = collections.defaultdict(list)
        for (name, day), m in crosses.items():
            if not m and day in quoted:
                silent[day].append(name)
        for day, names in sorted(silent.items()):
            add("evenings", "19 crosses", day, "no quote by 18:20: " + " ".join(sorted(names)), len(names))
        counts = collections.Counter((group(n), m) for (n, d), m in first.items() if inside(d) and m)
        for (g, minute), n in sorted(counts.items()):
            add("first minute", g, era, minute, n)
    odd = collections.defaultdict(list)
    for (name, day), m in first.items():
        if m and name not in USD and m != ("18:10" if day < CHANGE else "18:04"):
            odd[day, m].append(name)
    for (day, m), names in sorted(odd.items()):
        add("first minute exception", " ".join(sorted(names)), day, m, len(names))
    for day in ("2023-10-02", "2023-10-11", "2023-10-15"):
        add("first minute exception", "XAG_USD, for comparison", day, first["XAG_USD", day], 1)
    add("candle from 16:59 to 18:09", "19 crosses", EARLIER, " ".join(map(" ".join, early)), len(early))
    add("16:59 minute", "19 crosses", "closes 2024-02-12 to 2024-03-29", "present", sixteen[True])
    add("16:59 minute", "19 crosses", "closes 2024-02-12 to 2024-03-29", "absent though earlier minutes are present", sixteen[False])


def change(folder, add):
    opening, closing, inner = collections.defaultdict(list), collections.defaultdict(list), collections.Counter()
    for name, day, t in replies(folder, "boundary-s5", NY):
        clock = [f"{x:%H:%M:%S}" for x in t]
        late = [c for c in clock if "16:58:00" < c < "16:59:00"]
        if day < CHANGE and name not in USD:
            inner["replies"] += 1
            inner["late"] += len(late)
        if day in ("2024-02-08", "2024-02-11"):
            opening[day, group(name)].append(next(c for c in clock if c >= "17:00"))
        if day in ("2024-02-09", "2024-02-12"):
            closing[day, group(name)].append(([c for c in clock if c < "17:00"][-1], len(late)))
    span = lambda v: str(min(v)) if min(v) == max(v) else f"{min(v)} to {max(v)}"
    for (day, g), v in sorted(opening.items()):
        add("change: first five-second start", g, day, span(v), len(v))
    for (day, g), v in sorted(closing.items()):
        add("change: last five-second start before 17:00", g, day, span([x for x, _ in v]), len(v))
        add("change: instruments with a start after 16:58:00 and before 16:59:00", g, day, "starts each: " + span([n for _, n in v]), sum(n > 0 for _, n in v))
    add("sampled dates: starts after 16:58:00 and before 16:59:00", "19 crosses", "sampled dates to 2024-02-09", f"in {inner['replies']} replies", inner["late"])


def nzd(folder, add):
    periods = (("2021-12-14", "2023-10-21"), ("2023-10-24", "2024-02-10"), ("2024-02-13", "2024-03-30"))
    seen = collections.defaultdict(list)
    for name, day, t in replies(folder, "auckland-m1", AKL):
        for a, b in periods:
            if t and a <= day <= b and "NZD" in name:
                ahead = round((t[0].utcoffset() - t[0].astimezone(NY).utcoffset()).total_seconds() / 3600)
                seen[a, b, name].append(({f"{x:%H:%M}" for x in t}, ahead))
    for (a, b, name), v in sorted(seen.items()):
        period, inside = f"{a} to {b}, Auckland", ("06:59", "07:00", "07:01", "07:02")
        hours = " ".join(map(str, sorted({h for _, h in v})))
        add("NZD break", name, period, f"dates with candles; Auckland {hours} hours ahead", len(v))
        add("NZD break", name, period, "dates with a candle at 06:58", sum("06:58" in m for m, _ in v))
        add("NZD break", name, period, "dates with a candle at 06:59", sum("06:59" in m for m, _ in v))
        add("NZD break", name, period, "dates with a candle from 07:00 to 07:02", sum(bool(m & set(inside[1:])) for m, _ in v))
        add("NZD break", name, period, "dates with a candle in every minute from 06:59 to 07:02", sum(m >= set(inside) for m, _ in v))
        add("NZD break", name, period, "dates with a candle at 07:03", sum("07:03" in m for m, _ in v))
        add("NZD break", name, period, "dates with a candle at 07:04", sum("07:04" in m for m, _ in v))
    stray = collections.defaultdict(list)
    for name, day, t in replies(folder, "day-m1", NY):
        if name in NZD and day == "2024-02-12":
            stray[name] = [x for x in t if "17:00" <= f"{x:%H:%M}" and f"{x:%Y-%m-%d}" == day]
    for name, t in sorted(stray.items()):
        runs = []
        for x in t:
            if runs and (x - runs[-1][1]).total_seconds() <= 240:
                runs[-1][1] = x
            else:
                runs.append([x, x])
        shown = [r for r in runs if f"{r[0]:%H:%M}" < "18:34"]
        text = ", ".join(f"{a:%H:%M} to {b:%H:%M}" for a, b in shown[:-1]) + f", then from {shown[-1][0]:%H:%M}"
        add("stray quotes, evening", name, "2024-02-12", text, sum(f"{x:%H:%M}" < "18:05" for x in t))
    friday = collections.defaultdict(set)
    for source in ("boundary-m1", "auckland-m1"):
        for name, _, t in replies(folder, source, NY):
            for x in t:
                if name not in USD + ("NZD_USD",) and "2024-03-28 17:00" <= f"{x:%Y-%m-%d %H:%M}" < "2024-03-29 17:00":
                    friday[name].add(f"{x:%m-%d %H:%M}")
    for name, v in sorted(friday.items()):
        add("stray quotes, Good Friday session", name, "trade date 2024-03-29", ", ".join(sorted(v)), len(v))


def main(folder, output):
    with open(output, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(("finding", "instruments", "period", "result", "count"))
        for part in (evenings, change, nzd):
            part(folder, lambda *row: w.writerow(row))


if __name__ == "__main__":
    main(*sys.argv[1:])
