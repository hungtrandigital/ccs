# Mode: Convert (DOCX/PDF -> MD + completeness gate)

Goal: convert original contract files (`docx`, `doc`, `pdf`) into reviewable Markdown, then run completeness checks and initialize progress coverage so downstream review cannot miss clauses.

This is Step 3 in the strict workflow (`_factory/workflow/usage-guide.md`).

## Folder conventions (strict)

This repo uses fixed input/output folders inside a deal:

- Inputs (originals, unchanged): `clients/<client>/deals/<deal-id>/01-contracts/received/`
- Outputs (review snapshots): `clients/<client>/deals/<deal-id>/01-contracts/working/extract/`

Do not write converted text outside `01-contracts/working/extract/`.

### Naming (recommended)

- Keep the same base filename and switch extension to `.md`:
  - `A_MSA.docx` → `A_MSA.md`
- For bundles, keep doc prefixes (`A_`, `B_`, `C_`) so downstream review can cite `A §…`, `B §…`.

## When you need this

- Input is `docx`, `doc`, or `pdf` (especially scanned PDFs).
- You need a stable text snapshot so all reviewers cite the same clause text.

## Decision guide

Use `_factory/workflow/conversion-pipeline.md` to choose the method:

- `DOCX` → direct extraction (preferred)
- `PDF` with selectable text → direct extraction
- scanned `PDF` (image-only) → OCR pipeline
- legacy `DOC` → convert to `DOCX` first (recommended)

## Do

1. Select the input file(s) from `01-contracts/received/`.
2. Convert each source → Markdown under `01-contracts/working/extract/`.
3. Preserve section numbering and clause boundaries as much as possible.
4. Add "conversion notes" at the top of each output: source path, method, timestamp (UTC), known gaps (tables, images, low OCR confidence).
5. If the extracted Markdown is too flat for reliable tracking, optionally normalize headings:
   - `python _factory/scripts/normalize_md_headings.py --input <doc>.md`
6. Run the post-conversion completeness check and initialize progress coverage (required):
   - `python _factory/scripts/integrity_check.py --deal clients/<client>/deals/<deal-id> --update-progress`
7. If conversion quality gates fail (missing pages, unreadable numbering, low OCR, missing extracted snapshots), stop and log open questions (do not proceed to clause review).

Optional step (if extracted Markdown is too flat for reliable tracking):

- Run `python _factory/scripts/normalize_md_headings.py --input <doc>.md` before `--update-progress` so clause candidates are easier to detect.

## Output conventions

- Store extracted Markdown under the deal folder, for example:
  - `clients/<client>/deals/<deal-id>/01-contracts/working/extract/A_contract.md`
- Keep the original files unchanged in:
  - `01-contracts/received/`

## Suggested tooling (optional)

- Built-in script (best-effort, optional dependencies): `_factory/scripts/convert_to_md.py`
- External tools (if available): `pandoc`, `ocrmypdf`, `tesseract`

## Dedicated agent (recommended)

Use `_factory/_agents/converter.md` to:

- choose the conversion method per file,
- produce the exact input→output mapping,
- run (or provide) the minimal commands,
- and enforce conversion quality gates.

## Default agent responsibility

- `converter`: owns this mode end-to-end (input→output mapping + commands + quality gates).

## Next allowed modes

- `_factory/mode/knowledge.md`

Next mode: `_factory/mode/knowledge.md`
