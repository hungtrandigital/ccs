# Mode: Knowledge (Review conditions + checklists + progress mapping)

Goal: create a per-deal knowledge pack that defines review conditions, checklists, and legal/source references used during clause review, and ensure the clause progress table matches the real contract structure (contract-type aware).

This is Step 4 in the strict workflow (`_factory/workflow/usage-guide.md`).

## Outputs (writeback)

- Create/update: `02-review/review-knowledge.md` using `ssot/templates/review-knowledge.md`.
- Create/update: `02-review/clause-review-progress.md` using `ssot/templates/clause-review-progress.md`.

## Inputs

- `00-intake/intake-checklist.md`
- `00-intake/deal-brief.md`
- `00-intake/execution-plan.md` (if present)
- Extracted Markdown snapshot(s): `01-contracts/working/extract/*.md`

## What to do

1. Run `doc-mapper` against the extracted Markdown to build a clause inventory and section map.
2. Use that map to create/fix `02-review/clause-review-progress.md`:
   - One row per main clause/section you intend to review.
   - Fill `Doc`, `Clause / Section`, and `Topic`.
   - Set `Stage` to `Not started`.
   - If Convert seeded rows via `integrity_check.py --update-progress`, treat it as a draft list only; normalize/merge/split so the progress table reflects the real structure and nothing important is missing.
3. Create/update `02-review/review-knowledge.md` (short and actionable): governing law signals, mandatory-law checks, checklist links, and which specialist agents apply.

## Hard rules

- Do not start clause review here.
- Do not trust automatic clause detection as final; contracts vary too much by type and formatting.
- End with exactly one line: `Next mode: _factory/mode/review.md`

Next mode: `_factory/mode/review.md`
