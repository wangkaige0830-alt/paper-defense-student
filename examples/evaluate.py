"""Fictional current implementation. No historical run is asserted."""


def coverage(rows):
    return sum(r["lower"] < r["observed"] < r["upper"] for r in rows) / len(rows)
