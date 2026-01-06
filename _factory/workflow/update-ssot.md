# Workflow: Update SSOT (Current-law verification)

Goal: update `ssot/knowledge/*` with dated, citable entries when the user explicitly requests “latest/current law confirmation” or when legality/compliance depends on up-to-date sources.

This is not a canonical mode. It is a supporting workflow invoked by specialists (tax/privacy/VN-law) and `legal-book`.

## Rules

- Do not guess. If you cannot verify the effective text from reliable sources, record **Unknown** and request human verification.
- Use citation format from `ssot/knowledge/legal-sources-vn.md` (include accessed date UTC).
- Keep SSOT updates in English (per `_factory/workflow/language-policy.md`).

## Where to write

- Sources/citation conventions: `ssot/knowledge/legal-sources-vn.md`
- Topic note(s) (add dated change log entries):
  - `ssot/knowledge/tax-notes.md`
  - `ssot/knowledge/data-privacy-notes.md`
  - `ssot/knowledge/dispute-arbitration-vn.md`
  - Or create a new `ssot/knowledge/<topic>.md` if needed.

## Deal artifacts (if supporting an active deal)

- If verification impacts clause enforceability/compliance, record:
  - Clause-level: `02-review/issue-log.md` (basis line: `Basis: Legal - <instrument> Art.<...>` or `needs verification`)
  - Open verification needs: `02-review/open-questions.md`
  - Systemic decision risk: `02-review/risk-register.md`

