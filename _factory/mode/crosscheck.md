# Mode: Crosscheck (Conflicts & consistency)

Goal: cross-check for conflicts and consistency issues across clauses and documents (bundle).

This is Step 6 in the strict workflow (`_factory/workflow/usage-guide.md`).

## Preconditions

- Review coverage is complete (or explicitly scoped): progress has no `Not started` rows for scoped docs.
- Extracted Markdown exists under `01-contracts/working/extract/`
- Issue log exists: `02-review/issue-log.md`

## Do

- Compare related clause groups:
  - precedence/conflicts, definitions, liability vs indemnity, term/termination, dispute vs notices, remedies vs caps, attachments incorporation.
- Log conflicts:
  - clause-level conflicts → new rows in `02-review/issue-log.md`
  - systemic/bundle conflicts → `02-review/risk-register.md`

## Hard rules

- Each issue-log row must include basis line in "Suggested fix / ask" per `ssot/templates/issue-log.md`.
- End with exactly one line: `Next mode: _factory/mode/advise.md`

Next mode: `_factory/mode/advise.md`

