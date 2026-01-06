import argparse
import datetime as _dt
import os
import sys
from pathlib import Path


def _now_iso() -> str:
    return _dt.datetime.now(_dt.timezone.utc).isoformat()


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", errors="strict")


def _try_import(name: str):
    try:
        return __import__(name)
    except Exception:
        return None


def _extract_docx(input_path: Path) -> tuple[str, list[str]]:
    notes: list[str] = []
    docx = _try_import("docx")
    if docx is None:
        raise RuntimeError(
            "Missing dependency `python-docx`. Install with: pip install python-docx"
        )

    document = docx.Document(str(input_path))
    lines: list[str] = []

    for para in document.paragraphs:
        text = (para.text or "").rstrip()
        if not text:
            continue
        style = getattr(para, "style", None)
        style_name = getattr(style, "name", "") if style else ""
        if isinstance(style_name, str) and style_name.lower().startswith("heading"):
            lines.append(f"## {text}")
        else:
            lines.append(text)

    if not lines:
        notes.append("No paragraph text extracted; content may be in tables/images.")

    return "\n\n".join(lines) + "\n", notes


def _extract_pdf_text(input_path: Path) -> tuple[str, list[str]]:
    notes: list[str] = []
    pypdf = _try_import("pypdf")
    if pypdf is None:
        raise RuntimeError("Missing dependency `pypdf`. Install with: pip install pypdf")

    reader = pypdf.PdfReader(str(input_path))
    pages_text: list[str] = []

    for i, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
        except Exception as exc:
            notes.append(f"Failed to extract text from page {i}: {exc}")
            text = ""
        text = text.strip()
        if text:
            pages_text.append(f"<!-- Page {i} -->\n\n{text}\n")
        else:
            pages_text.append(f"<!-- Page {i} -->\n\n[No extractable text]\n")

    joined = "\n\n".join(pages_text).rstrip() + "\n"
    return joined, notes


def _needs_ocr(extracted_text: str) -> bool:
    stripped = extracted_text.replace("[No extractable text]", "").strip()
    return len(stripped) < 2000


def _run_ocrmypdf(input_path: Path, output_pdf_path: Path) -> None:
    import subprocess

    cmd = [
        "ocrmypdf",
        "--skip-text",
        "--deskew",
        "--rotate-pages",
        str(input_path),
        str(output_pdf_path),
    ]
    subprocess.run(cmd, check=True)


def _ocr_pdf(input_path: Path) -> tuple[Path, list[str]]:
    notes: list[str] = []
    output_pdf = input_path.with_suffix(".ocr.pdf")
    try:
        _run_ocrmypdf(input_path, output_pdf)
        notes.append("OCR: ran `ocrmypdf` to create a searchable PDF text layer.")
        return output_pdf, notes
    except FileNotFoundError:
        raise RuntimeError(
            "OCR requested but `ocrmypdf` was not found on PATH. "
            "Install it (and tesseract) or provide a text-based PDF/DOCX."
        )


def convert_to_md(input_path: Path, output_path: Path, ocr: bool) -> None:
    ext = input_path.suffix.lower()
    conversion_notes: list[str] = []

    if ext == ".docx":
        body, notes = _extract_docx(input_path)
        conversion_notes.extend(notes)
        method = "DOCX direct extraction (python-docx)"
    elif ext == ".pdf":
        body, notes = _extract_pdf_text(input_path)
        conversion_notes.extend(notes)
        method = "PDF text extraction (pypdf)"
        if ocr and _needs_ocr(body):
            ocr_pdf, ocr_notes = _ocr_pdf(input_path)
            conversion_notes.extend(ocr_notes)
            body, notes = _extract_pdf_text(ocr_pdf)
            conversion_notes.extend(notes)
            method = "PDF OCR + text extraction (ocrmypdf → pypdf)"
    elif ext == ".doc":
        raise RuntimeError(
            "Legacy .doc is not supported by this script. "
            "Convert to .docx first (recommended) or export to PDF with selectable text."
        )
    else:
        raise RuntimeError(f"Unsupported input extension: {ext}")

    header_lines = [
        "# Converted Contract Text",
        "",
        "## Conversion notes",
        f"- Source: `{input_path}`",
        f"- Output: `{output_path}`",
        f"- Method: {method}",
        f"- Timestamp (UTC): {_now_iso()}",
    ]
    for note in conversion_notes:
        header_lines.append(f"- Note: {note}")
    header = "\n".join(header_lines).rstrip() + "\n\n---\n\n"

    _write_text(output_path, header + body)


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Best-effort converter for DOCX/PDF to Markdown for clause review."
    )
    parser.add_argument("--input", required=True, help="Path to input file (.docx/.pdf).")
    parser.add_argument("--output", required=True, help="Path to output .md file.")
    parser.add_argument(
        "--ocr",
        action="store_true",
        help="If PDF has little/no extractable text, try OCR via `ocrmypdf`.",
    )
    args = parser.parse_args(argv)

    input_path = Path(args.input).expanduser().resolve()
    output_path = Path(args.output).expanduser().resolve()

    if not input_path.exists():
        raise RuntimeError(f"Input file not found: {input_path}")

    convert_to_md(input_path=input_path, output_path=output_path, ocr=bool(args.ocr))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)

