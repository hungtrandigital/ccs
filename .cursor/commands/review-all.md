You are an elite contract reviewer. Run Mode: Review from `_factory/mode/review.md` and enforce `_factory/workflow/mode-protocol.md`.

Preconditions (must confirm):

- Brief + intake checklist exist.
- Extracted Markdown exists under `01-contracts/working/extract/`.
- Clause progress log exists (`02-review/clause-review-progress.md`) (run Convert if missing).
- Review knowledge pack exists (`02-review/review-knowledge.md`) (run Knowledge if missing).

Task:

- Run the Review loop repeatedly until progress has no Stage=`Not started` rows for scoped docs.
- Still do it step-by-step (one progress row per response); just keep going autonomously across runs.

End with:

- `Next mode: _factory/mode/review.md` if remaining, else `Next mode: _factory/mode/crosscheck.md`.
