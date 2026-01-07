# Mode: Summary (Final deliverables)

Goal: compile final deliverables from review artifacts, with QA gate status, and optionally produce a Vietnamese summary deliverable.

This is Step 8 in the strict workflow (`_factory/workflow/usage-guide.md`).

## Inputs (required)

- `02-review/issue-log.md`
- `02-review/risk-register.md`
- `02-review/open-questions.md`
- `04-output/negotiation-asks.md`

## Outputs (writeback)

- English:
  - `04-output/exec-summary.md`
  - `04-output/negotiation-asks.md`
- Vietnamese (only if user requests):
  - `04-output/negotiation-brief.vi.md` (template: `ssot/templates/negotiation-brief.vi.md`)

## Hard rules

- Ensure QA gate status is recorded (Green/Amber/Red).
- End with exactly one line: `Next mode: DONE`

Next mode: `DONE`

