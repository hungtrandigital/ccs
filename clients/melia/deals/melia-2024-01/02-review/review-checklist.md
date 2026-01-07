# Contract Review Checklist

Use this checklist during Step 4 (Execute) to minimize missed issues and ensure outcomes are complete.

## 0) Preconditions

- Intake checklist exists: `00-intake/intake-checklist.md`
- Deal brief exists: `00-intake/deal-brief.md`
- If originals are `doc/docx/pdf`, an extracted Markdown snapshot exists under `01-contracts/working/extract/`
- Traceability scheme confirmed (single vs bundle; doc prefixes; issue IDs)

## 1) Logging rules (must follow)

- Clause-level findings go to `02-review/issue-log.md` (one row per clause-level issue).
- Systemic/bundle/decision risks go to `02-review/risk-register.md`.
- Missing information goes to `02-review/open-questions.md` and becomes a risk-register item if it blocks sign-off.
- Every "top ask" in `04-output/negotiation-asks.md` must reference at least one issue-log entry.

## 2) Clause-by-clause coverage (baseline)

Tick each section and log issues with clause references.

- Spelling/grammar and ambiguity (editorial vs meaning-changing)
- Parties, scope, definitions
- Term, renewal, termination/suspension
- Deliverables, acceptance criteria, change control
- Fees/payment, invoicing, taxes, audit/usage measurement
- Confidentiality, publicity
- IP, licensing, work product, open source
- Warranties, indemnities
- Limitation of liability (cap, carve-outs), exclusions, consequential damages
- Compliance (anti-corruption, sanctions, regulatory), export controls (if relevant)
- Data/privacy/security (roles, subprocessors, breach notice, cross-border transfers)
- SLA/ops (metrics, remedies, reporting, escalation)
- Dispute resolution, governing law, venue/arbitration, notices
- Assignment, subcontracting, force majeure, amendments, order of precedence

## 3) Bundle cross-check (only if multiple docs / must sign together)

- Order of precedence / conflict resolution across docs
- Definitions alignment across docs (Services/Deliverables/Fees/Confidential Info/Personal Data)
- Term + termination alignment (what survives; what happens if one doc terminates)
- Liability/indemnity alignment (cap scope, mutuality, carve-outs)
- Incorporation by reference: which schedules/attachments are binding and present
- Inconsistent dispute mechanisms across docs

Log bundle/systemic conflicts into `02-review/risk-register.md` and reference related issue IDs.

## 3b) Cross-clause conflict checks (single or bundle)

- Definitions used consistently (capitalization and scope)
- Precedence/priority is clear (and consistent with attachments/SOW/SLA)
- Liability/indemnity/warranty carve-outs are consistent (no hidden overrides)
- Term/termination and survival are consistent
- Remedies vs caps are consistent (SLA credits vs LoL)

## 4) Outcomes checklist (deliverable completeness)

- Issue log populated (severity + why + fix for each entry)
- Risk register populated (owner/decision path for systemic risks)
- Negotiation asks prioritized (P1/P2/P3) with fallbacks where needed
- Exec summary provides a clear recommendation (sign / sign with conditions / do not sign yet)
- QA gate status recorded (Green/Amber/Red): `_factory/workflow/qa-gates.md`

