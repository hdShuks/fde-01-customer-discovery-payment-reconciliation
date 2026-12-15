# 4. Requirements (PRD)

## Goal
Cut manual reconciliation effort by at least 50% within two quarters of rollout, without increasing operational risk.

## Personas
- **Priya, recon analyst:** clears 60 to 80 breaks a day.
- **Marcus, recon team lead:** owns the backlog and staffing.
- **Elena, compliance officer:** reviews write-offs and audit evidence.

## User stories

| ID | As a... | I want to... | So that... | Priority |
|---|---|---|---|---|
| US1 | analyst | see each break with candidate matches from all three ledgers | I stop exporting files | Must |
| US2 | analyst | see why a candidate was suggested (keys matched, amount difference, FX rate used) | I can trust or reject it quickly | Must |
| US3 | analyst | accept, reject or split a match with one click and a reason code | the outcome is recorded | Must |
| US4 | team lead | see backlog by age, corridor and break type | I can staff the queue | Must |
| US5 | compliance | require a second approver for write-offs above a limit | maker-checker is enforced | Must |
| US6 | compliance | export an immutable audit log per break | audit evidence is complete | Must |
| US7 | analyst | have timing breaks auto-clear when the late side posts | I do not re-check them daily | Should |
| US8 | analyst | ask "what is the write-off limit for this corridor?" in plain English | I do not search the policy wiki | Should |
| US9 | analyst | have evidence documents read and summarized | I skip manual PDF reading | Could |
| US10 | treasury | see suspense balance by currency intraday | I can fund accurately | Could |
| - | - | fully autonomous write-offs | - | Won't (this phase) |

## Functional requirements
- FR1 Ingest the three ledgers via API or file drop at least every 15 minutes.
- FR2 Normalize references (case, punctuation, truncation) and match on multiple keys.
- FR3 Apply amount tolerances per corridor and fee schedule; FX tolerance configurable.
- FR4 Matching windows aware of weekend and holiday calendars per rail.
- FR5 Reason-code taxonomy (12 codes) mandatory on manual resolution.
- FR6 Role-based access: analyst, approver, auditor, admin.
- FR7 Approval workflow with configurable limits by role and currency.

## Non-functional requirements
- NFR1 Availability 99.5% during ops hours; RPO 15 min.
- NFR2 Match run for 50k items completes under 2 minutes.
- NFR3 All data stays in the bank's cloud tenancy; no client data sent to third-party model APIs without an approved data processing agreement.
- NFR4 Every write is idempotent and logged with actor, time, before and after.
- NFR5 PII masked in logs and in any LLM prompt.

## Open questions
- Which correspondent banks can provide camt.053 instead of MT950?
- Can the stablecoin ledger expose transaction lineage (reversal links) via API?
- What confidence threshold will Compliance accept for auto-match? (Proposed: 0.97 precision on a labeled sample.)
