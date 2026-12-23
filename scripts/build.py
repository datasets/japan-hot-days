#!/usr/bin/env python3
"""Fetch the Japan Meteorological Agency's yearly counts of hot days, hot nights and frost days
(average per station, 13 stations) and write data/hot-days.csv.

Source page: https://www.data.jma.go.jp/cpdinfo/extreme/extreme_p.html (small Shift-JIS CSV files, one per measure).
Standard library only. Run: python3 scripts/build.py [--archive]   (--archive also keeps the raw files in archive/)
"""
import csv
import hashlib
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://www.data.jma.go.jp/cpdinfo/extreme/csv/"
# file, column, first year JMA publishes
SERIES = [("max35up_p.csv", "days_35c_or_more", 1910), ("max30up_p.csv", "days_30c_or_more", 1910),
          ("min25up_p.csv", "nights_25c_or_more", 1929), ("min0down_p.csv", "frost_days", 1910)]


def fetch(name):
    req = urllib.request.Request(BASE + name, headers={"User-Agent": "DataHub (+https://datahub.io)"})
    for attempt in range(4):
        try:
            return urllib.request.urlopen(req, timeout=30).read()
        except OSError:
            if attempt == 3:
                raise
            time.sleep(15 * (attempt + 1))


def parse(raw, name, first):
    rows = [r for r in csv.reader(raw.decode("cp932").splitlines()) if any(c.strip() for c in r)]
    assert rows[0] == ["年", "日"], f"{name}: header changed: {rows[0]}"
    out = {}
    for year, value in rows[1:]:
        assert int(year) not in out, f"{name}: {year} appears twice"
        assert 0 <= float(value) <= 366, f"{name}: {year} = {value}"
        out[int(year)] = value.strip()
    years = sorted(out)
    assert years == list(range(first, years[-1] + 1)), f"{name}: years missing or first year is not {first}"
    assert years[-1] >= 2025, f"{name}: ends in {years[-1]}"
    return out


def main():
    data = {}
    for name, col, first in SERIES:
        raw = fetch(name)
        data[col] = parse(raw, name, first)
        if "--archive" in sys.argv:
            (ROOT / "archive" / name).write_bytes(raw)
            print(name, hashlib.sha256(raw).hexdigest())
        time.sleep(1)
    last = {max(s) for s in data.values()}
    assert len(last) == 1, f"the four files end in different years: {last}"
    cols = [c for _, c, _ in SERIES]
    with open(ROOT / "data" / "hot-days.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", *cols])
        for y in range(1910, last.pop() + 1):
            assert float(data["days_35c_or_more"][y]) <= float(data["days_30c_or_more"][y]), y
            w.writerow([y, *(data[c].get(y, "") for c in cols)])
    print(f"1910-{y}, {y - 1909} rows")


if __name__ == "__main__":
    main()
