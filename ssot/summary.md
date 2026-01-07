# SSOT (Single Source of Truth)

`ssot/` contains shared reference material for the entire repository: standards (severity), policies (deliverables, governing law), canonical templates (deal brief, issue log, exec summary), and domain "knowledge notes".

## Structure

- `ssot/policies/`: Policies to keep reviews consistent.
- `ssot/standards/`: Shared standards (e.g., severity scale).
- `ssot/templates/`: Canonical templates for deal artifacts.
- `ssot/knowledge/`: Domain knowledge notes (tax, data privacy, dispute resolution, etc.).
  - **Last updated**: 2026-01-02 (see individual files for change logs)

## How to use

1. Create a new deal by copying `clients/_template/deals/_template/` to `clients/<client>/deals/<deal-id>/`.
2. During review, log clause-level items to `02-review/issue-log.md` and systemic/bundle items to `02-review/risk-register.md`.
3. For final deliverables, complete `04-output/exec-summary.md` and `04-output/negotiation-asks.md`, then run QA per `_factory/workflow/qa-gates.md`.
