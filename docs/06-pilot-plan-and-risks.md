# 6. Pilot plan and risks

## Scope
Two corridors (USD to EUR, USD to SGD) and the USD stablecoin rail. Read-only for weeks 1 to 4, suggestions with human accept for weeks 5 to 8.

## Plan

| Week | Milestone | Exit check |
|---|---|---|
| 1 | Data access approved, ledgers connected (read-only) | All three feeds land every 15 minutes |
| 2 | Matching rules v1 on historical data | Backtest precision >= 0.97 on 2,000 labeled breaks |
| 3 | Workbench UI with suggestions (shadow mode) | Analysts review in parallel with spreadsheet |
| 4 | Reason codes and audit log | Compliance signs off on the log format |
| 5 | Suggestions live, human accept | Acceptance rate tracked daily |
| 6 | Maker-checker for write-offs | Zero write-offs without approver |
| 7 | Timing auto-clear for stablecoin rail | Aged > 5 days drops below 2.5% |
| 8 | Readout and scale decision | North-star down >= 30% vs baseline |

## Risks and mitigations

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Data access approvals take longer than planned | High | High | Start InfoSec review in week 0; use synthetic data to build in parallel |
| Wrong auto-match moves a client balance | Low | High | Auto-match only clears, never posts; posting always needs approval |
| Analysts do not trust suggestions | Medium | Medium | Show reasons; co-design sessions; measure acceptance |
| Stablecoin ledger API lacks lineage | Medium | Medium | Fall back to transaction hash plus amount plus time window |
| Model or vendor risk review blocks LLM features | Medium | Medium | LLM features are optional; rules engine delivers the core value alone |
