# 1. Problem statement and stakeholders

## Problem statement

Larkspur Bank processes about 12,000 cross-border and stablecoin-settled payments a day for 2,100 corporate clients. Every payment must agree across three ledgers:

1. **Core banking ledger** (system of record for client accounts)
2. **Correspondent bank statements** (SWIFT MT940/MT950 and camt.053)
3. **On-chain settlement ledger** for the tokenized deposit and USD stablecoin pilot

On an average day about 25 payments (0.2%) create a reconciliation break that needs an analyst, and each one takes 20 to 70 minutes to investigate. Payment Operations clears them by hand. The median break is closed in about a day, but about 5% stay open beyond 5 days, which triggers regulatory reporting and client complaints.

**Impact today (synthetic baseline, see `analysis/`):**
- About 6,000 analyst hours a year on manual matching
- About $700K a year in fully loaded analyst cost, plus funding cost of suspense balances
- Every 10% growth in stablecoin volume adds about 6% to break volume

**Problem we are solving:** reduce the time and effort to detect, explain and resolve breaks, while keeping a complete audit trail and human control over any write-off or money movement.

**Out of scope for this engagement:** changing the core banking platform, changing correspondent agreements, smart-contract changes to the stablecoin.

## Stakeholder map

| Stakeholder | Role | Cares about | Influence | Interest |
|---|---|---|---|---|
| Head of Payment Operations (economic buyer) | Owns the P&L for ops | Cost per payment, headcount, audit findings | High | High |
| Recon team lead | Runs the daily break queue | Backlog size, staff burnout | Medium | High |
| Recon analysts (x4 interviewed) | Clear breaks every day | Fewer exports, fewer manual lookups | Low | High |
| Treasury | Funds nostro and stablecoin float | Suspense balances, intraday liquidity | Medium | Medium |
| Compliance and Operational Risk | Second line | Audit trail, maker-checker, write-off limits | High (veto) | Medium |
| Digital Assets product lead | Owns the stablecoin pilot | Pilot scaling without ops pain | High | High |
| Enterprise Architecture / InfoSec | Platform and data controls | Data residency, access control, vendor risk | High (veto) | Low |

## Decision process

- **Sponsor:** Head of Payment Operations
- **Must approve:** Compliance (controls), InfoSec (data access), Architecture (integration pattern)
- **Success defined with:** Recon team lead and Treasury
- **Budget cycle:** pilot funded from the Digital Assets program; scale-up needs a business case (see `analysis/roi_model.py`)
