"""Compute the discovery baseline from a reconciliation-break export.

Usage: python -m analysis.baseline data/sample_exceptions.csv
"""
from __future__ import annotations

import csv
import statistics
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass

LOADED_COST_PER_HOUR_USD = 118.0  # fully loaded analyst cost, assumption agreed with Finance
PERIOD_DAYS = 60
DAILY_PAYMENTS = 12_000


@dataclass
class Baseline:
    breaks: int
    breaks_per_day: float
    break_rate: float
    total_hours: float
    annual_hours: float
    annual_cost_usd: float
    hours_per_1k_payments: float
    median_age_days: float
    share_aged_over_5d: float
    hours_by_type: dict[str, float]
    top3_share_of_hours: float


def load(path: str) -> list[dict]:
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def compute(rows: list[dict], period_days: int = PERIOD_DAYS) -> Baseline:
    if not rows:
        raise ValueError("no rows")
    hours_by_type: dict[str, float] = defaultdict(float)
    for r in rows:
        hours_by_type[r["break_type"]] += int(r["investigation_minutes"]) / 60
    total_hours = sum(hours_by_type.values())
    ages = [int(r["age_days"]) for r in rows]
    breaks_per_day = len(rows) / period_days
    annual_hours = total_hours / period_days * 365
    top3 = sum(sorted(hours_by_type.values(), reverse=True)[:3])
    return Baseline(
        breaks=len(rows),
        breaks_per_day=round(breaks_per_day, 1),
        break_rate=round(breaks_per_day / DAILY_PAYMENTS, 5),
        total_hours=round(total_hours, 1),
        annual_hours=round(annual_hours),
        annual_cost_usd=round(annual_hours * LOADED_COST_PER_HOUR_USD),
        hours_per_1k_payments=round(total_hours / (DAILY_PAYMENTS * period_days / 1000), 3),
        median_age_days=statistics.median(ages),
        share_aged_over_5d=round(sum(a > 5 for a in ages) / len(ages), 3),
        hours_by_type={k: round(v, 1) for k, v in sorted(hours_by_type.items(), key=lambda kv: -kv[1])},
        top3_share_of_hours=round(top3 / total_hours, 3),
    )


def corridor_mix(rows: list[dict]) -> Counter:
    return Counter(r["corridor"] for r in rows)


def main(path: str) -> None:
    rows = load(path)
    b = compute(rows)
    print("Larkspur Bank (fictional) reconciliation baseline")
    print("-" * 52)
    for field in ["breaks", "breaks_per_day", "break_rate", "total_hours", "annual_hours",
                  "annual_cost_usd", "hours_per_1k_payments", "median_age_days",
                  "share_aged_over_5d", "top3_share_of_hours"]:
        print(f"{field:<26}{getattr(b, field)}")
    print("\nHours by break type:")
    for k, v in b.hours_by_type.items():
        print(f"  {k:<32}{v:>8}")
    print("\nBreaks by corridor:")
    for k, v in corridor_mix(rows).most_common():
        print(f"  {k:<32}{v:>8}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/sample_exceptions.csv")
