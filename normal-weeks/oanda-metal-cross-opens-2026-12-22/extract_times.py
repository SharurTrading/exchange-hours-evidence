"""Read the candle start times, and nothing else, from a capture.py folder."""
import glob, gzip, hashlib, json
from datetime import datetime


def replies(folder, name, zone):
    """Yield (instrument, date, candle start times in `zone`) for each reply of a set.

    Checks each reply against the sha256 recorded when it was read. Prices and
    volumes in the reply are ignored.
    """
    paths = sorted(glob.glob(f"{folder}/raw/{name}/*.jsonl.gz"))
    if not paths:
        raise SystemExit(f"no replies for {name} in {folder}")
    for path in paths:
        with gzip.open(path, "rt") as f:
            for line in f:
                r = json.loads(line)
                if hashlib.sha256(r["body"].encode()).hexdigest() != r["sha256"]:
                    raise SystemExit(f"a reply in {path} does not match its digest")
                body = json.loads(r["body"])
                yield body["instrument"], r["day"], [
                    datetime.fromisoformat(c["time"][:19] + "+00:00").astimezone(zone) for c in body["candles"]
                ]
