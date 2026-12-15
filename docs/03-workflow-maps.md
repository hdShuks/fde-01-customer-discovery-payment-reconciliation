# 3. Workflow maps

## Current state

```mermaid
flowchart TD
    A[06:00 Batch exports from core ledger] --> D[Analyst downloads 3 files]
    B[SWIFT MT950 / camt.053 statements] --> D
    C[On-chain ledger CSV export] --> D
    D --> E[Excel VLOOKUP on amount + date]
    E -->|matched| F[Mark cleared in spreadsheet]
    E -->|no match| G[Manual search in each system]
    G --> H{Explained?}
    H -->|FX / fee diff| I[Email Treasury to confirm rate]
    H -->|timing| J[Leave open, re-check tomorrow]
    H -->|unknown| K[Email correspondent / client]
    I --> L[Adjustment request by email]
    K --> L
    L --> M[Approver replies by email]
    M --> N[Manual posting in core]
    N --> F
```

**Pain points found while shadowing:** 3 manual exports per day, matching on 2 weak keys, 4 hand-offs by email, no reason codes, and the approval evidence sits in personal inboxes.

**Measured cycle (median, synthetic):** detect 2.5h after cut-off, investigate 38 min per break, approval wait 7h, total about 1 day; the slowest 5% stay open more than 5 days.

## Future state

```mermaid
flowchart TD
    A[Core ledger API] --> D[Integration hub - Project 3]
    B[SWIFT statements] --> D
    C[Stablecoin ledger API] --> D
    D --> E[Matching engine: rules + tolerance + timing windows]
    E -->|confidence >= threshold| F[Auto-match, logged]
    E -->|below threshold| G[Exception workbench]
    G --> H[Agent suggests cause + next action - Project 5]
    H --> I[Policy assistant answers 'what is allowed' - Project 4]
    H --> J[Doc extractor reads evidence - Project 2]
    H --> K{Action moves money or writes off?}
    K -->|no| L[Analyst accepts, logged]
    K -->|yes| M[Maker-checker approval in tool]
    M --> N[Posting via API, immutable audit log]
```

**Design principles agreed with stakeholders**
1. Humans approve anything that moves money or writes off a balance.
2. Every automated decision shows its reason and is logged.
3. Confidence thresholds are owned by Compliance, not by engineering.
4. Start read-only; earn write access after the pilot.
