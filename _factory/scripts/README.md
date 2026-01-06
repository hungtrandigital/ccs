# Factory scripts

Optional helper scripts used by modes. Scripts are best-effort and may require extra dependencies.

## Convert to Markdown

Script: `_factory/scripts/convert_to_md.py`

### DOCX -> MD

- `pip install python-docx`
- `python _factory/scripts/convert_to_md.py --input <file.docx> --output <out.md>`

### PDF (text) -> MD

- `pip install pypdf`
- `python _factory/scripts/convert_to_md.py --input <file.pdf> --output <out.md>`

### Scanned PDF -> MD (OCR)

- Install `ocrmypdf` and its prerequisites (including `tesseract`) on your machine.
- `pip install ocrmypdf pypdf`
- `python _factory/scripts/convert_to_md.py --input <scan.pdf> --output <out.md> --ocr`

## Notes

- Store originals in `01-contracts/received/`.
- Store extracted Markdown in `01-contracts/working/extract/`.

## Scaffold a deal workspace

Script: `_factory/scripts/scaffold_deal.py`

- `python _factory/scripts/scaffold_deal.py --client <client-key> --deal <deal-id>`

This will:

- Create `clients/<client>/` if missing
- Copy `clients/_template/summary.md` -> `clients/<client>/summary.md` (if missing)
- Copy `clients/_template/deals/_template/` -> `clients/<client>/deals/<deal-id>/`

## Boost (drop-in bootstrap)

Script: `_factory/scripts/boost.py`

- Drop files into `clients/input/`
- Run: `python _factory/scripts/boost.py`
- Or watch: `python _factory/scripts/boost.py --watch`

This will:

- Auto-scaffold a new deal workspace under `clients/<client>/deals/<deal-id>/` (best-effort inference)
- Place originals under `01-contracts/received/`
- Write `00-intake/boost-report.md`
