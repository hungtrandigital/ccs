# Severity Scale

Use this scale consistently across `issue-log`, `risk-register`, and the final summary.

## Levels

### Critical (Red)

Blocking issue that should stop sign-off until resolved.

Examples:
- Illegality / regulatory breach / missing mandatory consent
- Unlimited liability where it is unacceptable for the client's risk appetite
- Data handling terms that violate applicable law or internal policy

### Major (Amber)

Material commercial/legal risk that is typically negotiable, but must be surfaced and tracked.

Examples:
- One-sided indemnities, broad warranties, aggressive termination/renewal traps
- IP ownership ambiguity, weak confidentiality carve-outs, weak limitation of liability

### Minor (Green)

Editorial/housekeeping items; still trackable but not deliverable-blocking.

Examples:
- Typos, inconsistent defined terms, formatting and cross-reference fixes

## QA Gate Mapping

- Green: no Critical issues; Major issues are tracked with an owner and mitigation path.
- Amber: one or more Major issues require decision; deliverable can proceed with clear caveats.
- Red: any Critical issue remains open.

