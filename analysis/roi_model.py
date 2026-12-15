"""ROI model for the reconciliation workbench (fictional numbers).

Usage: python -m analysis.roi_model
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Assumptions:
    annual_manual_hours: float = 6_000
    loaded_cost_per_hour: float = 118.0
    auto_match_rate: float = 0.45          # share of breaks closed without touch
    assisted_time_saving: float = 0.35     # time saved on the remaining breaks via suggestions
    volume_growth: float = 0.20            # yearly break volume growth from the stablecoin rail
    build_cost: float = 300_000            # one-off pilot + rollout
    run_cost_per_year: float = 90_000     # hosting, support, model usage


def annual_savings(a: Assumptions, year: int = 1) -> float:
    hours = a.annual_manual_hours * (1 + a.volume_growth) ** (year - 1)
    saved = hours * a.auto_match_rate + hours * (1 - a.auto_match_rate) * a.assisted_time_saving
    return saved * a.loaded_cost_per_hour - a.run_cost_per_year


def payback_months(a: Assumptions) -> float:
    monthly = annual_savings(a, 1) / 12
    if monthly <= 0:
        return float("inf")
    return round(a.build_cost / monthly, 1)


def three_year_npv(a: Assumptions, discount: float = 0.10) -> float:
    return round(sum(annual_savings(a, y) / (1 + discount) ** y for y in (1, 2, 3)) - a.build_cost)


def sensitivity(a: Assumptions) -> list[tuple[float, float, float]]:
    out = []
    for rate in (0.25, 0.35, 0.45, 0.55, 0.65):
        b = Assumptions(**{**a.__dict__, "auto_match_rate": rate})
        out.append((rate, payback_months(b), three_year_npv(b)))
    return out


def main() -> None:
    a = Assumptions()
    print(f"Year-1 net savings: ${annual_savings(a):,.0f}")
    print(f"Payback:            {payback_months(a)} months")
    print(f"3-year NPV @10%:    ${three_year_npv(a):,.0f}")
    print("\nAuto-match rate  Payback (months)  3-yr NPV")
    for rate, pb, npv in sensitivity(a):
        print(f"{rate:>14.0%}  {pb:>16}  ${npv:>11,.0f}")


if __name__ == "__main__":
    main()
