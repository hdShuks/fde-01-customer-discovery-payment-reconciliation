# 2. Interview guide and synthesis

## Interview guide (45 minutes, semi-structured)

**Warm-up (5 min)**
- Walk me through your role and a normal day.

**Current workflow (15 min)**
- Show me the last break you closed. What did you open first?
- Which systems do you export from, and how often?
- How do you decide two entries are the same payment?
- What do you do when you cannot find the other side?

**Pain and workarounds (10 min)**
- Which break type do you dread? Why?
- What spreadsheet, macro or note do you rely on that nobody officially owns?
- When did a break turn into a client complaint or an audit finding?

**Controls (5 min)**
- Who approves a write-off or a manual adjustment? Where is that recorded?

**Future state (10 min)**
- If one thing were automated tomorrow, what should it be?
- What would you never want a machine to do without you checking?

Rules: ask for screen-shares of real artifacts, never lead with a solution, record verbatim quotes, and note every number with its source.

## Who we spoke to

9 interviews over 2 weeks: Head of Payment Ops, recon team lead, 4 analysts, Treasury manager, Compliance officer, Digital Assets product lead. Plus 2 days of shadowing the daily break queue.

## Synthesis: themes, evidence and implications

| # | Theme | Evidence (quotes are paraphrased, fictional) | Implication |
|---|---|---|---|
| T1 | Matching is a reference-string problem | "Core truncates to 16 characters, SWIFT gives us 35, and the chain gives us a hash. I match on amount and date and hope." | Normalize references; fuzzy and multi-key matching |
| T2 | FX and fee differences are the biggest single bucket | 34% of sampled breaks were amount mismatches under 0.5% | Tolerance rules by corridor and fee schedule |
| T3 | The stablecoin rail breaks the overnight model | "Chain settles at 2am Sunday. Core doesn't post until Monday." | Timing-aware matching windows; auto-clear when the late side arrives |
| T4 | Duplicates and reversals on-chain are confusing | Analysts could not tell a reversal from a second transfer without a block explorer | Pull transaction lineage from the ledger API |
| T5 | Audit trail lives in email | Compliance reviewed 40 write-offs last quarter; 6 had no recorded approver | Maker-checker in the tool; immutable log |
| T6 | Analysts want suggestions, not autopilot | "Suggest the match and show me why. I'll click accept." | Human-in-the-loop with explanations; auto-close only above a confidence threshold agreed with Compliance |
| T7 | Evidence for disputes lives in PDFs | Trade-finance breaks need invoice and bill of lading details | Document extraction (Project 2) |

## Jobs to be done

- When a break appears, **help me find the matching entry** in other systems so I do not export three files.
- When amounts differ, **tell me whether the difference is explained** by FX or fees.
- When I resolve a break, **record who did what and why** so audit is not a separate project.
- When a write-off is needed, **route it to the right approver** within policy limits.
