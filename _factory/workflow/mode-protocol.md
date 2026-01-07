# Mode Protocol (Strict - 8 canonical modes)

This repo uses a strict, locked workflow to prevent missed clauses and to keep artifacts coherent.

Canonical modes (only these are considered "modes"):

1) `_factory/mode/intake.md`
2) `_factory/mode/init.md`
3) `_factory/mode/convert.md`
4) `_factory/mode/knowledge.md`
5) `_factory/mode/review.md`
6) `_factory/mode/crosscheck.md`
7) `_factory/mode/advise.md`
8) `_factory/mode/summary.md`

Reference: `_factory/workflow/usage-guide.md`

## Hard rules

- Every response must end with exactly one explicit handoff line:
  - `Next mode: <mode-file>` or `Next mode: DONE`
- Do not start Review until:
  - extracted Markdown exists under `01-contracts/working/extract/`, and
  - completeness check ran via Convert (`python _factory/scripts/integrity_check.py --deal ...`), and
  - `02-review/clause-review-progress.md` is created/verified in Knowledge mode (contract-type aware, via `doc-mapper`), and
  - `02-review/review-knowledge.md` exists.
- Do not produce a final recommendation without:
  - at least one issue-log entry (unless the user explicitly requests "no clause review"), and
  - a QA gate status (Green/Amber/Red).
- Never overwrite originals in `01-contracts/received/`.
- Writeback is mandatory during Convert/Review/Advise/Summary: update deal files, not chat-only.

## Allowed sequence

`intake` -> `init` -> `convert` -> `knowledge` -> `review` -> (`crosscheck` and/or `advise`) -> `summary`

## Optional scripts (not modes)

- Boost scaffold from input drop: `python _factory/scripts/boost.py`
- Integrity check (and optional progress seeding): `python _factory/scripts/integrity_check.py --deal ... [--update-progress]`
- Coverage status check: `python _factory/scripts/coverage_check.py --deal ...`
