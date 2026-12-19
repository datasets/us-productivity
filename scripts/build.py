"""Build quarterly US labor productivity, hourly compensation and unit labor costs for the nonfarm business sector
since 1947 from the Bureau of Labor Statistics Productivity and Costs program, via the public BLS API (v1, no key):
https://api.bls.gov/publicAPI/v1/timeseries/data/  (series PRS85006093, PRS85006103, PRS85006113, PRS85006153;
indexes, 2017 = 100). Writes data/productivity.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import time
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
API = "https://api.bls.gov/publicAPI/v1/timeseries/data/"
SERIES = {"PRS85006093": "output_per_hour", "PRS85006103": "hourly_compensation",
          "PRS85006153": "real_hourly_compensation", "PRS85006113": "unit_labor_costs"}


def fetch(start, end):
    body = json.dumps({"seriesid": list(SERIES), "startyear": str(start), "endyear": str(end)}).encode()
    req = urllib.request.Request(API, data=body, headers={"User-Agent": UA, "Content-Type": "application/json"})
    d = json.loads(urllib.request.urlopen(req, timeout=120).read())
    assert d["status"] == "REQUEST_SUCCEEDED", (d["status"], d.get("message"))
    return d["Results"]["series"]


def main():
    vals = {}
    for start in range(1947, date.today().year + 1, 10):  # the keyless API returns at most 10 years per request
        for s in fetch(start, start + 9):
            col = SERIES[s["seriesID"]]
            for o in s["data"]:
                assert o["period"] in ("Q01", "Q02", "Q03", "Q04"), o
                vals.setdefault(f"{o['year']}-Q{o['period'][-1]}", {})[col] = o["value"]
        time.sleep(1)
    quarters = sorted(vals)
    assert quarters[0] == "1947-Q1" and len(quarters) > 310, (quarters[0], len(quarters))
    cols = list(SERIES.values())
    with open(ROOT / "data" / "productivity.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["quarter"] + cols)
        for q in quarters:
            w.writerow([q] + [vals[q].get(c, "") for c in cols])
    print(f"{len(quarters)} quarters, {quarters[0]} to {quarters[-1]}")


if __name__ == "__main__":
    main()
