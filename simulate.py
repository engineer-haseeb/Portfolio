"""A deterministic single-server workload experiment. Python 3.9+, stdlib only."""
import csv
from pathlib import Path
from statistics import mean

TRACE = [2] * 12 + [7] * 16 + [2] * 12 + [8] * 10 + [1] * 30


def simulate(arrivals, capacity=4, limit=None):
    """Admit before service. A limit caps the pre-service population."""
    if type(capacity) is not int or capacity < 1:
        raise ValueError("capacity must be a positive integer")
    if limit is not None and (type(limit) is not int or limit < 0):
        raise ValueError("limit must be a nonnegative integer or None")
    backlog = 0
    rows = []
    for slot, offered in enumerate(arrivals, 1):
        if type(offered) is not int or offered < 0:
            raise ValueError("arrivals must be nonnegative integers")
        accepted = offered if limit is None else min(offered, max(0, limit - backlog))
        served = min(capacity, backlog + accepted)
        backlog += accepted - served
        rows.append(dict(slot=slot, offered=offered, accepted=accepted,
                         rejected=offered - accepted, served=served, backlog=backlog))
    return rows


def summary(rows):
    queue = [r["backlog"] for r in rows]
    return (sum(r["served"] for r in rows), sum(r["rejected"] for r in rows),
            max(queue, default=0), int(mean(queue)*100+0.5)/100 if queue else 0)


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    for name, limit in [("unrestricted", None), ("bounded", 16)]:
        rows = simulate(TRACE, limit=limit)
        with (root / (name + ".csv")).open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        print(name, "served, rejected, peak, mean:", summary(rows))
