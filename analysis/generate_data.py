"""Generate synthetic reconciliation breaks for Larkspur Bank (fictional).

Usage: python -m analysis.generate_data data/sample_exceptions.csv
"""
from __future__ import annotations

import csv
import random
import sys
from datetime import date, timedelta

BREAK_TYPES = {
    # type: (weight, mean minutes to investigate, auto-matchable share after rules)
    "fx_fee_amount_mismatch": (0.34, 32, 0.70),
    "missing_counterpart_timing": (0.22, 25, 0.80),
    "duplicate_or_reversal_onchain": (0.15, 55, 0.40),
    "reference_mismatch": (0.12, 40, 0.60),
    "partial_settlement": (0.09, 48, 0.30),
    "unknown_or_other": (0.08, 70, 0.05),
}
CORRIDORS = ["USD-EUR", "USD-SGD", "USD-GBP", "USD-INR", "USD-STABLECOIN"]


def generate(n: int = 1500, seed: int = 7) -> list[dict]:
    rng = random.Random(seed)
    types = list(BREAK_TYPES)
    weights = [BREAK_TYPES[t][0] for t in types]
    start = date(2026, 9, 1)
    rows = []
    for i in range(n):
        btype = rng.choices(types, weights)[0]
        _, mean_min, _ = BREAK_TYPES[btype]
        corridor = rng.choice(CORRIDORS)
        if btype == "missing_counterpart_timing" and rng.random() < 0.5:
            corridor = "USD-STABLECOIN"
        opened = start + timedelta(days=rng.randint(0, 59))
        age_days = max(0, int(rng.expovariate(1 / (1.6 if btype != "unknown_or_other" else 4.0))))
        rows.append(
            {
                "break_id": f"BRK-{i + 1:05d}",
                "opened_on": opened.isoformat(),
                "corridor": corridor,
                "break_type": btype,
                "amount_usd": round(rng.lognormvariate(10, 1.2), 2),
                "investigation_minutes": max(5, int(rng.gauss(mean_min, mean_min * 0.35))),
                "age_days": age_days,
                "resolved_manually": "true",
            }
        )
    return rows


def main(path: str) -> None:
    rows = generate()
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} rows to {path}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/sample_exceptions.csv")
