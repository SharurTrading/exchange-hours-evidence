"""Read-only capture of practice-service candles around OANDA metals boundaries.

GET only: /v3/instruments/<name>/candles, and once the account instrument list.
The token and account id come from the environment (OANDA_APIKEY,
OANDA_ACCOUNT_ID) and are never logged or written. Each output line holds one
reply: its request path and query, retrieval time (UTC), sha256 and exact body.
The output holds prices, and its digests can give a price away: keep it private.

  capture.py <capture folder> list
  capture.py <capture folder> <set> boundary|auckland|day M1|S5 <INSTRUMENT,...|all> <first> <last>

A file that already exists is not read again. INDEX.md lists the reads made.
"""
import gzip, json, os, sys, time, hashlib, threading, http.client
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo

HOST = "api-fxpractice.oanda.com"
HERE = os.path.dirname(os.path.abspath(__file__))
NY, AKL = ZoneInfo("America/New_York"), ZoneInfo("Pacific/Auckland")
local = threading.local()

def get(path):
    for attempt in range(6):
        try:
            c = getattr(local, "c", None)
            if c is None:
                c = local.c = http.client.HTTPSConnection(HOST, timeout=30)
            c.request("GET", path, headers={"Authorization": "Bearer " + os.environ["OANDA_APIKEY"], "Accept-Datetime-Format": "RFC3339"})
            r = c.getresponse(); body = r.read()
            if r.status == 200:
                return body
            if r.status not in (429, 500, 502, 503, 504):
                raise SystemExit(f"HTTP {r.status} on a candle read")
        except (OSError, http.client.HTTPException):
            local.c = None
        time.sleep(1 + attempt * 2)
    raise SystemExit("read failed after retries")

def z(t):
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def candles(instrument, gran, start, end):
    path = f"/v3/instruments/{instrument}/candles?price=M&granularity={gran}&from={z(start)}&to={z(end)}"
    body = get(path)
    return {"request": path, "retrieved": z(datetime.now(timezone.utc)), "sha256": hashlib.sha256(body).hexdigest(), "body": body.decode()}

def days(a, b):
    while a <= b:
        yield a
        a += timedelta(days=1)

def ny(d, h, m): return datetime(d.year, d.month, d.day, h, m, tzinfo=NY)

def windows(kind, a, b):
    for d in days(a, b):
        wd = d.weekday()
        if kind == "boundary" and wd != 5:
            yield d, (ny(d, 16, 50) if wd != 6 else ny(d, 16, 55)), ny(d, 18, 20)
        if kind == "day" and wd not in (4, 5):
            yield d, ny(d, 16, 50), ny(d + timedelta(days=1), 18, 20)
        if kind == "auckland":           # Tue-Sat 06:50-07:15 Auckland = Mon-Fri in New York
            if 1 <= wd <= 5:
                yield d, datetime(d.year, d.month, d.day, 6, 50, tzinfo=AKL), datetime(d.year, d.month, d.day, 7, 15, tzinfo=AKL)

def run(root, name, kind, gran, instruments, a, b):
    for i in instruments:
        out = f"{root}/raw/{name}/{i}_{gran}_{a}_{b}.jsonl.gz"
        if os.path.exists(out): continue
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with ThreadPoolExecutor(4) as ex:
            rows = list(ex.map(lambda w: dict(day=str(w[0]), **candles(i, gran, w[1], w[2])), windows(kind, a, b)))
        with gzip.open(out + ".tmp", "wt") as f:
            for r in rows: f.write(json.dumps(r) + "\n")
        os.replace(out + ".tmp", out)
        print(z(datetime.now(timezone.utc)), i, name, len(rows), flush=True)

if __name__ == "__main__":
    root, name, *rest = sys.argv[1:]
    if name == "list":
        body = json.loads(get(f"/v3/accounts/{os.environ['OANDA_ACCOUNT_ID']}/instruments"))
        metals = sorted(i["name"] for i in body["instruments"] if i["name"][:4] in ("XAU_", "XAG_"))
        os.makedirs(f"{root}/raw", exist_ok=True)
        with open(f"{root}/raw/instruments-metals.json", "w") as f:
            json.dump({"retrieved": z(datetime.now(timezone.utc)), "note": "names only; the account reply they were read from was not saved", "names": metals}, f, indent=1)
            f.write("\n")
        print(metals)
    else:
        kind, gran, names, first, last = rest
        if names == "all":
            with open(f"{HERE}/instruments-metals.json") as f:
                names = ",".join(json.load(f)["names"])
        run(root, name, kind, gran, names.split(","), date.fromisoformat(first), date.fromisoformat(last))
