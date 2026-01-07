# Language Policy

This repository separates:

1) **Artifact language** (what is written into SSOT and deal files), and  
2) **Contract clause language** (what you propose as replacement clause text).

## Artifact language (SSOT + deal deliverables)

- All SSOT and deal artifacts must be written in **English** by default:
  - `00-intake/*`
  - `02-review/*`
  - `04-output/*`
  - `ssot/*`
- Exception: only if the user explicitly requests artifacts in Vietnamese.
  - When producing bilingual artifacts, keep the English versions as the source of truth and add parallel `*.vi.md` files as needed.
  - For a Vietnamese final summary deliverable, prefer `04-output/negotiation-brief.vi.md` (produced via `_factory/mode/summary.md`).

## Contract clause language (drafted clause text)

When drafting/recommending replacement clause language (e.g., redlines), follow the signing language requirement captured in `00-intake/intake-checklist.md`:

- **EN-only**: provide clause text in English only.
- **VI-only**: provide clause text in Vietnamese only.
- **Bilingual (EN+VI)**: provide both versions, aligned clause-by-clause, and note the prevailing language rule if provided.

## Implementation rule for agents

- Any "copy-ready" content intended to paste into artifacts must be **English**.
- Any proposed clause language follows the signing language requirement.
