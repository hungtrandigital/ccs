# Workflow Router (Rule-based)

Use this document to choose a workflow and agent routing based on the situation. The goal is to reliably produce:

- Clause-level traceability in `issue-log`
- Systemic/bundle decisions in `risk-register`
- A clear final recommendation in `exec-summary` + `negotiation-asks`

## Inputs (signals to capture)

- `documents_count`: 1 / many
- `bundle_required`: yes/no (counterparty requires signing multiple docs together)
- `languages`: [en], [vi], [en, vi]
- `deliverable_type`: comment-only / memo
- `deadline_urgency`: low / medium / high
- `contract_types`: MSA / NDA / SOW / DPA / Lease / Procurement / unknown
- `attachments_present`: yes/no/unknown (SOW/SLA/DPA/Order Form/etc)
- `needs_redline`: yes/no/unknown
- `domain_focus`: pricing/tax, data/privacy, SLA/ops, dispute/arbitration, IP, etc.

## Base workflow (always)

1. Create a deal folder from `clients/_template/deals/_template/` (place it under `clients/<client>/deals/<deal-id>/`) and record a brief in `00-intake/deal-brief.md`.
2. Populate clause-level findings in `02-review/issue-log.md` (every issue must have clause ref + severity + suggested fix).
3. Populate systemic risks/decisions in `02-review/risk-register.md`.
4. Produce `04-output/exec-summary.md` + `04-output/negotiation-asks.md`.
5. Run QA gatekeeper checks per `_factory/workflow/qa-gates.md`.

## Scenario routing

### A) Single document (documents_count = 1)

- Run: doc mapper → legal risk reviewer → (optional specialists) → QA gatekeeper → build deliverables.
- Specialists:
  - pricing/tax → `commercial-pricing`, `tax-vn`
  - data/DPA/security → `data-privacy`
  - SLA/acceptance/change control → `operational-sla`
  - dispute/forum/enforcement → `dispute-arbitration`
  - bilingual terminology/translation → `terminologist`, `translation-qa`
  - spelling/clarity (stepwise default) → `proofreader`
  - VN mandatory-law screening (when VN signals apply) → `vn-law-compliance`
  - verify "illegal" flags + update SSOT (on request or when needed) → `legal-book`
  - cross-clause consistency/conflicts → `clause-conflict-checker`

### B) Bundle / multi-document (documents_count > 1 OR bundle_required = yes)

Treat as one deal with multiple documents.

- Naming/traceability:
  - Prefix each document: `A_`, `B_`, `C_` in `01-contracts/received/`
  - Issue IDs: `A-001`, `B-001`, `C-001` (or use a "Doc" column if you prefer).
- Add a bundle cross-check step before final recommendation:
  - Order of precedence / conflict clause (which document governs)
  - Definitions alignment across docs (Services/Deliverables/Fees/Confidential Info/Personal Data)
  - Term + termination alignment (what survives, what happens if one doc terminates)
  - Liability/indemnity alignment (cap scope, carve-outs, mutuality)
  - Attachments/incorporation by reference (what is included, what is missing)
- Logging:
  - Clause-level issues still go into `issue-log` with doc+clause references.
  - Bundle/systemic items go into `risk-register` with links to the relevant issue IDs.

### C) Bilingual or translation risk (languages include both en+vi, or bilingual unknown)

- Add: `terminologist` + `translation-qa` early (before deep legal review) to prevent chasing mismatched scope/pricing.

### D) Deadline is urgent (deadline_urgency = high)

- Two-pass approach:
  1) "Critical/Major sweep" + top asks + open questions (fast)
  2) Full clause-level logging only for high-impact sections (then expand if time permits)
- Still keep traceability: every top ask must tie to at least one issue-log entry.

### E) Missing attachments (attachments_present = no/unknown)

- Create "open questions" entries and treat as risk-register items if they block sign-off.
- Recommendation should be conditional until attachments are reviewed.

### F) Needs redlines (needs_redline = yes)

- Add: `redline-drafter` after legal risk review has identified the target clauses.

### G) Enforce step-by-step review (default)

- Use `_factory/mode/review.md` (default; stepwise by design).
- Maintain `02-review/clause-review-progress.md` and review exactly one main clause row (and subclauses) per iteration.
- Do not produce a global recommendation until progress coverage is complete (or scope is explicitly limited).
