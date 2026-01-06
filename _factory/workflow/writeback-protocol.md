# Writeback Protocol (Avoid Context Loss)

Contract review is only reliable if findings are written back into the deal artifacts, not left in chat.

## Principle

During Step 4 (Execute) and Step 5 (Report), every iteration must update the appropriate files under the deal folder.

## What must be written back

### Step 4 (Execute)

- Clause-level findings → `02-review/issue-log.md`
- Systemic/bundle/decision risks → `02-review/risk-register.md`
- Progress tracking (stepwise) → `02-review/clause-review-progress.md`
- Missing inputs → `02-review/open-questions.md`

### Step 5 (Report)

- Recommendation + narrative → `04-output/exec-summary.md`
- Negotiation asks → `04-output/negotiation-asks.md`
- QA gate status must be reflected in the report (`_factory/workflow/qa-gates.md`)

## How to write back (recommended)

Prefer producing a patch/diff that directly updates the files, instead of “paste this somewhere” instructions.

Minimum requirements if patch is not possible:

- Provide copy-ready blocks **in English** and specify the exact target file path for each block.
- Include a short “where to insert” instruction (append vs replace, section name).

## Safety rules

- Never overwrite originals in `01-contracts/received/`.
- When appending to logs, do not delete existing rows.
- Keep issue IDs stable and link them in the progress log.
- When writing issue-log entries, include the basis line in "Suggested fix / ask" (see `ssot/templates/issue-log.md`).
