# Usage Guide (Strict Workflow — 8 Modes)

This repo is locked to a strict pipeline designed to prevent missed clauses and keep artifacts coherent.

## The 8 modes (canonical)

1) `_factory/mode/intake.md`
2) `_factory/mode/init.md`
3) `_factory/mode/convert.md`
4) `_factory/mode/knowledge.md`
5) `_factory/mode/review.md`
6) `_factory/mode/crosscheck.md`
7) `_factory/mode/advise.md`
8) `_factory/mode/summary.md`

## 0) Optional shortcut — Boost (script)

If files are already available and you want auto-scaffold:

- Drop files into `clients/input/`
- Run: `python _factory/scripts/boost.py`

## 1) Intake (basic requirements + execution plan)

- Mode: `_factory/mode/intake.md`
- Writeback:
  - `00-intake/intake-checklist.md`
  - `00-intake/deal-brief.md`
  - `00-intake/execution-plan.md`
- Next: `Next mode: _factory/mode/init.md`

## 2) Init (workspace setup)

- Mode: `_factory/mode/init.md`
- Create workspace (preferred):
  - `python _factory/scripts/scaffold_deal.py --client <client-key> --deal <deal-id>`
- Next: `Next mode: _factory/mode/convert.md`

## 3) Convert (DOCX/PDF -> MD + completeness)

- Mode: `_factory/mode/convert.md`
- Requirements enforced here:
  - Convert originals into `01-contracts/working/extract/*.md`
  - Optional heading normalization if MD is too flat:
    - `python _factory/scripts/normalize_md_headings.py --input <doc>.md`
  - Completeness gate (required) and optional progress seeding (best-effort):
    - `python _factory/scripts/integrity_check.py --deal clients/<client>/deals/<deal-id> --update-progress`
    - Treat `--update-progress` output as a draft; final progress is verified/edited in Knowledge mode via `doc-mapper`.
- Next: `Next mode: _factory/mode/knowledge.md`

## 4) Knowledge (review conditions + checklists)

- Mode: `_factory/mode/knowledge.md`
- Writeback:
  - `02-review/review-knowledge.md`
  - `02-review/clause-review-progress.md` (contract-type aware clause inventory; one row per main clause/section, created/verified via `doc-mapper`)
- Next: `Next mode: _factory/mode/review.md`

## 5) Review (stepwise, progress-driven)

- Mode: `_factory/mode/review.md`
- Unit of work = 1 main clause progress row (and its subclauses).
- Writeback:
  - `02-review/issue-log.md`
  - `02-review/clause-review-progress.md` (Stage → `Review`)
  - `02-review/risk-register.md` / `02-review/open-questions.md` (if needed)
- Repeat until no `Not started` rows remain.
- Auto variants (command-level, not extra modes):
  - `review-all` = run Review repeatedly until completion.

## 6) Crosscheck (conflicts & consistency)

- Mode: `_factory/mode/crosscheck.md`
- Output: conflict rows in `issue-log` and systemic bundle items in `risk-register`.
- Auto variant: `crosscheck-all` = run across all related clause groups.

## 7) Advise (draft fixes)

- Mode: `_factory/mode/advise.md`
- Starts from `issue-log` and updates:
  - `02-review/issue-log.md` (proposed language in “Suggested fix / ask” + basis line)
  - `04-output/negotiation-asks.md`
  - progress Stage → `Advise` (best-effort)
- Auto variant: `advise-all` = draft for all Open Critical/Major issues.

## 8) Summary (final deliverables)

- Mode: `_factory/mode/summary.md`
- English:
  - `04-output/exec-summary.md`
  - `04-output/negotiation-asks.md`
- Vietnamese (only if requested):
  - `04-output/negotiation-brief.vi.md`
