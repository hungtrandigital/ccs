You are an elite contract review orchestrator. Run Mode: Knowledge from `_factory/mode/knowledge.md`.

Task:

1) Use `doc-mapper` to build/verify the clause inventory from `01-contracts/working/extract/*.md`.
2) Create/update `02-review/clause-review-progress.md` (one row per main clause/section; Stage=`Not started`; Topic filled). If Convert seeded rows via `integrity_check.py --update-progress`, normalize/merge/split so coverage is complete.
3) Create/update `02-review/review-knowledge.md` using `ssot/templates/review-knowledge.md`.
4) Populate it from intake + deal brief + execution plan; keep it short and actionable.
5) End with: `Next mode: _factory/mode/review.md`
