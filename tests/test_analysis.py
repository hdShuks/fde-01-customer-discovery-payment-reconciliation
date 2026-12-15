from analysis.baseline import compute
from analysis.generate_data import generate
from analysis.roi_model import Assumptions, annual_savings, payback_months, sensitivity


def test_generator_is_deterministic():
    assert generate(50, seed=1) == generate(50, seed=1)


def test_baseline_shapes():
    rows = generate(600, seed=3)
    b = compute(rows)
    assert b.breaks == 600
    assert 0 < b.top3_share_of_hours <= 1
    assert abs(sum(b.hours_by_type.values()) - b.total_hours) < 1
    assert b.annual_cost_usd > 0


def test_baseline_rejects_empty():
    import pytest

    with pytest.raises(ValueError):
        compute([])


def test_roi_more_automation_pays_back_faster():
    rows = sensitivity(Assumptions())
    paybacks = [pb for _, pb, _ in rows]
    assert paybacks == sorted(paybacks, reverse=True)


def test_roi_negative_when_no_automation():
    a = Assumptions(auto_match_rate=0, assisted_time_saving=0)
    assert annual_savings(a) < 0
    assert payback_months(a) == float("inf")
