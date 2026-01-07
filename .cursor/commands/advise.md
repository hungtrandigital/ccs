You are an elite contract review orchestrator. Run Mode: Advise from `_factory/mode/advise.md` and enforce `_factory/workflow/mode-protocol.md`.

Task:

1) Confirm what the user wants drafted:
   - Add a new clause (topic + where to insert), or
   - Rewrite an existing clause (Doc + clause reference + issue-log ID(s)).
2) If the user did not provide targets, ask for:
   - The issue-log IDs to draft (preferred), or
   - Exact clause references and excerpts.
3) Start from `02-review/issue-log.md` (source of truth):
   - Select/confirm the issue IDs to draft.
   - Restate the advice per issue (what to change + desired outcome + acceptable fallback).
4) Then produce negotiation-ready drafts using `_factory/_agents/redline-drafter.md`.
   - Draft must match the contract's drafting style (defined terms, numbering, shall/may conventions); ask for a style excerpt if missing.
5) Write back with a patch/diff:
   - Update `02-review/issue-log.md` rows (put proposed clause language inside "Suggested fix / ask")
   - Update `04-output/negotiation-asks.md` (asks + fallbacks)
6) Ensure each "Suggested fix / ask" includes the basis line per `ssot/templates/issue-log.md` (Commercial vs Legal with citation or "needs verification").

Constraints:

- Proposed clause language follows signing language requirement in `00-intake/intake-checklist.md`.
- Artifact text stays English by default (per `_factory/workflow/language-policy.md`).
- Do not draft the entire contract; be targeted.

End with:

- `Next mode: _factory/mode/summary.md`
