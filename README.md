# Customer Discovery: Payment Reconciliation Exceptions at Larkspur Bank

> FDE portfolio project 1 of 7. A forward-deployed discovery engagement: pick a real business problem, interview the people who live with it, map the workflow, write requirements and agree how success will be measured, before any code is written.

**Client (fictional):** Larkspur Bank, a mid-size US commercial bank (about $40B in assets) with a cross-border payments business and a new pilot that settles corporate payments in tokenized deposits and a regulated USD stablecoin.

**The problem in one line:** Payment Operations spends roughly 6,000 analyst hours a year clearing reconciliation breaks between the core ledger, the correspondent banking (SWIFT) statements and the new on-chain settlement ledger, and the backlog grows every time volume on the stablecoin rail grows.

All names, people, figures and data in this repo are fictional and synthetic. Nothing here comes from any real bank.

## Why this problem

I spent five years building payments, digital currency and stablecoin products at a global bank, first as a developer and then as a technical PM. The pattern I saw again and again is that the hard part of a new rail is not moving the money, it is proving afterwards that every ledger agrees. That makes reconciliation the problem an FDE is most likely to be handed in week one at a payments or banking client.

## What is in this repo

| Artifact | What it answers |
|---|---|
| [docs/01-problem-and-stakeholders.md](docs/01-problem-and-stakeholders.md) | What is broken, who feels it, who decides |
| [docs/02-interview-guide-and-synthesis.md](docs/02-interview-guide-and-synthesis.md) | What we asked 9 stakeholders and what we heard |
| [docs/03-workflow-maps.md](docs/03-workflow-maps.md) | Current-state and future-state workflows (Mermaid) |
| [docs/04-requirements-prd.md](docs/04-requirements-prd.md) | User stories, functional and non-functional requirements, MoSCoW |
| [docs/05-success-metrics.md](docs/05-success-metrics.md) | North-star, input and guardrail metrics with baselines and targets |
| [docs/06-pilot-plan-and-risks.md](docs/06-pilot-plan-and-risks.md) | 8-week pilot, exit criteria, risks and mitigations |
| [analysis/](analysis/) | Python that computes the baseline from exception data and models the ROI |
| [data/sample_exceptions.csv](data/sample_exceptions.csv) | 1,500 synthetic reconciliation breaks used for the baseline |

## Key findings

1. **Three break types drive about 64% of analyst hours:** amount mismatches from FX and fees, duplicate or reversed on-chain transfers, and breaks nobody can explain without emailing a counterparty.
2. **Matching is done in spreadsheets.** Analysts export three systems daily and match on reference strings that each system truncates differently.
3. **The stablecoin rail has no end-of-day cut-off,** so timing breaks that used to clear overnight now sit open across days.
4. **Compliance needs an audit trail** for every manual match and write-off, which today lives in email.

## Recommendation

Build an exception workbench with rules-plus-ML auto-matching, a reason-code taxonomy and a maker-checker approval step for write-offs. Projects 2 to 7 in this portfolio build pieces of that solution.

## Baseline and ROI (from the analysis code)

```bash
python -m analysis.baseline data/sample_exceptions.csv
python -m analysis.roi_model
pytest -q
```

On the synthetic data the baseline is about 25 breaks a day, 6,000 analyst hours and $700K a year. At a 45% auto-match rate the model shows about $365K year-one net savings, a payback of about 10 months and a 3-year NPV of about $830K.

The baseline script reports straight-through matching rate, break aging, hours by break type and the cost of manual handling. The ROI model turns target automation rates into analyst hours saved, payback period and a sensitivity table.

## How this connects to the rest of the portfolio

| # | Repo | Piece of the solution |
|---|---|---|
| 1 | this repo | Discovery and requirements |
| 2 | fde-02-trade-doc-ai-extractor | AI document processing for trade-finance evidence |
| 3 | fde-03-payments-integration-hub | Backend that connects ledger, payment rail and stablecoin ledger |
| 4 | fde-04-compliance-rag-assistant | Policy and procedure assistant for ops and compliance |
| 5 | fde-05-payment-exceptions-agent | Agent that works breaks with human approval for money movement |
| 6 | fde-06-ai-eval-harness | Evaluations for the AI components |
| 7 | fde-07-treasury-dashboard-deploy | Production deployment with Docker and CI/CD |
