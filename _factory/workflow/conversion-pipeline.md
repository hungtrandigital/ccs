# Conversion Pipeline (DOC/DOCX/PDF → Markdown)

This pipeline standardizes how to turn original contract files into Markdown that is safe for clause-level review.

## Goals

- Produce a stable text snapshot for downstream agents to cite consistently.
- Preserve clause numbering and boundaries as much as possible.
- Make uncertainty explicit (OCR quality, missing pages, unreadable tables).

## Where outputs go (recommended)

- Originals (unchanged): `01-contracts/received/`
- Extracted text (for review): `01-contracts/working/extract/<doc>.md`
- Supporting evidence: `99-archive/`

## Decision tree

### 1) DOCX

Preferred:

- Extract text directly.
- Preserve headings and numbered clauses.

Options:

- Python: `python-docx` (simple), `mammoth` (often better formatting).
- Tooling: `pandoc` if installed.

### 2) PDF with selectable text

Preferred:

- Extract text directly (no OCR).

Options:

- Python: `pypdf`, `pdfplumber` (better layout but heavier).

### 3) Scanned / image-only PDF (needs OCR)

Preferred:

- OCR the PDF first, then extract text.

Options:

- `ocrmypdf` (best UX for PDFs; can deskew + embed text layer).
- `tesseract` + `pdf2image` + `pytesseract` (page-by-page).

Output requirements:

- Always include conversion notes (OCR method, confidence, pages with low quality).
- Flag sections that may be unreliable (tables, signatures, stamps, handwritten notes).

### 4) Legacy DOC

Preferred:

- Convert to DOCX using Word/LibreOffice, then run the DOCX pipeline.

Fallback:

- Use a specialized extractor only if available in the environment; otherwise treat as "conversion blocked" and request DOCX/PDF.

## Quality gates for conversion

Minimum acceptance before review:

- Headings/section numbers are present for major clause groups.
- No missing pages (or missing pages are explicitly listed).
- If OCR was used: the output contains a warning + list of suspect pages/sections.

If the conversion fails any gate:

- Do not proceed to clause-level review; log an open question and request a better source file.

Post-conversion completeness check (required by Convert):

- Run `python _factory/scripts/integrity_check.py --deal clients/<client>/deals/<deal-id> --update-progress` to confirm originals ↔ extracted snapshots and initialize progress coverage.

## Suggested command (optional)

Use the repo script:

- `python _factory/scripts/convert_to_md.py --input <path-to-file> --output <path-to-md>`

If OCR is needed:

- `python _factory/scripts/convert_to_md.py --input <path-to-file> --output <path-to-md> --ocr`
