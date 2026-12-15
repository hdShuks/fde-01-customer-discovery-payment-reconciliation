# 5. Success metrics

Baselines come from `analysis/baseline.py` run on `data/sample_exceptions.csv`. Targets were agreed with the Head of Payment Operations and Compliance.

## North-star metric
**Analyst hours per 1,000 payments** spent on reconciliation.
- Baseline: computed by the baseline script
- Target: -50% by end of pilot quarter 2

## Input metrics (what the team can move)

| Metric | Definition | Target |
|---|---|---|
| Auto-match rate | Breaks closed without analyst touch / all breaks | 0% to 45% |
| Suggestion acceptance rate | Suggested matches accepted / suggestions shown | >= 80% |
| Median time to resolve | Detect to close, business days | 1.0 day to 0.3 days |
| Breaks aged > 5 days | Share of breaks older than 5 days | 4.5% to < 1.5% |
| Exports per analyst per day | Manual file exports | 3 to 0 |

## Guardrail metrics (must not get worse)

| Metric | Threshold |
|---|---|
| False auto-match rate (sampled weekly by QA) | < 0.5% |
| Write-offs without recorded approver | 0 |
| Audit findings on reconciliation | No increase |
| Analyst satisfaction (monthly pulse, 1 to 5) | >= baseline |

## How we will measure
- Event log from the workbench (every suggestion, accept, reject, approval)
- Weekly QA sample of 100 auto-matched items, labeled by two analysts
- Monthly readout to the steering committee
