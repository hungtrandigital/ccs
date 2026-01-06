# Mode: Review (Stepwise, progress-driven)

Goal: review the contract clause-by-clause using `02-review/clause-review-progress.md` as the coverage source of truth.

This is Step 5 in the strict workflow (`_factory/workflow/usage-guide.md`).

## Preconditions (hard gate)

- Extracted Markdown exists under `01-contracts/working/extract/`
- Progress coverage is initialized (rows exist): `02-review/clause-review-progress.md`
- Review knowledge pack exists: `02-review/review-knowledge.md`

## Method (strict)

1) Pick exactly one “main clause” progress row

- Select the next row with Stage=`Not started` in `02-review/clause-review-progress.md`.

2) Review that clause (and its subclauses)

- Use the extracted Markdown snapshot to isolate the clause block (prefer headings and numbering boundaries).
- Produce, for this clause only:
  - clause summary (1–2 lines)
  - risk(s) + severity per `ssot/standards/severity-scale.md`
  - recommendation (what to change + why)
  - proposed clause language (only if needed; style-aligned; signing-language compliant)

3) Write back

- Append issue-log rows (or explicit “No issues”) to `02-review/issue-log.md`
- Update the progress row Stage to `Review` and add Linked issue IDs (or “No issues”)
- Add `02-review/risk-register.md` entries only for systemic/bundle risks
- Add `02-review/open-questions.md` if missing info blocks a decision

## Hard rules

- Do not stop the overall review because a clause is severely unfavorable: log it and continue with the next clause in the next run.
- End each response with exactly one line:
  - If any Stage=`Not started` rows remain: `Next mode: _factory/mode/review.md`
  - If coverage is complete: `Next mode: _factory/mode/crosscheck.md`

Next mode: `_factory/mode/review.md`
