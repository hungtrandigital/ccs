# Mode: Advise (Draft fixes)

Goal: advise on adding clauses or rewriting specific contract language in a negotiation-ready way, with traceability back to the issue log.

This is Step 7 in the strict workflow (`_factory/workflow/usage-guide.md`). It starts from the issue log and produces negotiation-ready drafts.

## Preconditions

- A brief exists (Clarify gate): `00-intake/deal-brief.md`
- Execution plan exists: `00-intake/execution-plan.md`
- Intake checklist exists (for signing language rule): `00-intake/intake-checklist.md`
- Issue log exists with target entries: `02-review/issue-log.md` (source of truth)
- If drafting needs exact clause text, use extracted Markdown under `01-contracts/working/extract/`

## What to draft

Draft only what is needed:

- Add a missing clause (e.g., data breach notice, limitation of liability carve-out, termination assistance), or
- Rewrite wording for a specific clause that was flagged.

Do not rewrite the entire contract.

## How to work (recommended)

1. Start from `02-review/issue-log.md` (source of truth)
   - Select the target issue IDs (or create a new issue-log row first if the ask is not logged yet).
   - Restate the "advice" in 1–3 bullets per issue: what to change, what outcome to achieve, and what trade-off is acceptable.
2. Then draft the clause text
   - Use `_factory/_agents/redline-drafter.md` to produce the negotiation-ready rewrite (matching the contract style).
3. Write back (patch/diff)
   - Update the chosen issue-log rows with the proposed language inside "Suggested fix / ask".
   - Update `04-output/negotiation-asks.md` with the corresponding ask + fallback.
   - Set the relevant progress row Stage to `Advise` when the draft is completed (best-effort mapping by Doc + clause ref).

## Core agent

Use `_factory/_agents/redline-drafter.md` for the clause rewrite format and negotiation positioning.

## Writeback (hard requirement)

Do not leave drafts only in chat. Write back with a patch/diff to:

- `02-review/issue-log.md` (update the relevant rows' "Suggested fix / ask" to include proposed clause language)
- `04-output/negotiation-asks.md` (add/update asks + fallbacks)
- Optionally, if tracked-change files exist: place them under `03-comments/commented/` (do not overwrite originals)

## Output requirements

For each drafted clause:

- Identify Doc + exact clause/section reference.
- Quote the minimum excerpt needed to anchor the change.
- Provide "Proposed edit" in the signing language requirement (EN-only / VI-only / Bilingual) per `00-intake/intake-checklist.md`.
- Match the existing contract drafting style (defined terms, numbering, shall/may conventions). If style is unclear, request a short excerpt from definitions + a nearby clause before drafting.
- Include negotiation positioning: Ask + Fallback + trade-offs.
- Ensure issue-log updates include the basis line per `ssot/templates/issue-log.md`:
  - `Basis: Commercial`, or
  - `Basis: Legal - <instrument> Art.<...>` (or `Basis: Legal (needs verification)` + add an open question).

## Next allowed modes

- `_factory/mode/summary.md`

Next mode: `_factory/mode/summary.md`
