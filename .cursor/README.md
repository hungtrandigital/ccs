# Cursor configuration

This folder contains Cursor-specific project guidance ("rules") to keep work consistent with this repo's contract-review factory.

## Key references

- Mode protocol (strict ordering + gates): `_factory/workflow/mode-protocol.md`
- Full usage guide (strict pipeline): `_factory/workflow/usage-guide.md`
- Scenario router (single vs bundle, bilingual, urgent, missing attachments): `_factory/workflow/workflow-router.md`
- Conversion pipeline (DOC/DOCX/PDF → Markdown, OCR): `_factory/workflow/conversion-pipeline.md`

## Mode mapping (quick)

| User intent | Primary mode(s) | Output artifacts |
|---|---|---|
| Intake requirements + execution plan | `_factory/mode/intake.md` | `00-intake/*` |
| Init deal workspace | `_factory/mode/init.md` | Deal folder + ready-to-fill artifacts |
| Convert + completeness + progress coverage | `_factory/mode/convert.md` | `01-contracts/working/extract/*.md` + `02-review/clause-review-progress.md` |
| Review knowledge pack | `_factory/mode/knowledge.md` | `02-review/review-knowledge.md` |
| Clause-by-clause review (stepwise) | `_factory/mode/review.md` | `02-review/issue-log.md`, progress Stage updates |
| Crosscheck conflicts/consistency | `_factory/mode/crosscheck.md` | conflict issues + risk register updates |
| Draft fixes (from issue log) | `_factory/mode/advise.md` | updates `issue-log` + `negotiation-asks` |
| Final deliverables (+ optional VI) | `_factory/mode/summary.md` | `04-output/*` (+ `negotiation-brief.vi.md` on request) |

Auto aliases (command-level, still step-by-step):

- `review-all` (repeat Review until done)
- `crosscheck-all` (run Crosscheck across all related groups)
- `advise-all` (draft for all Open Critical/Major)

## Cursor command templates

Use `.cursor/commands/README.md` to create Cursor slash commands that map to these modes (copy/paste the command bodies).
