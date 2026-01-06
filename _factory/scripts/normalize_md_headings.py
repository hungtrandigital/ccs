import argparse
import re
import sys
from pathlib import Path


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", errors="strict")


def _looks_like_heading(line: str) -> bool:
    s = line.strip()
    return s.startswith("#")


def normalize_md(text: str) -> str:
    out: list[str] = []
    in_code = False

    # Best-effort: promote numbered clause lines to headings.
    # Examples:
    #   "1. DEFINITIONS" -> "## 1. DEFINITIONS"
    #   "2.1 Term"       -> "### 2.1 Term"
    #   "3.2.4 ..."      -> "#### 3.2.4 ..."
    clause_pat = re.compile(r"^\s*(?P<num>\d+(?:\.\d+)*)\s*[\.\)]?\s+(?P<title>.+)$")

    for raw in text.splitlines():
        line = raw.rstrip("\n")

        if line.strip().startswith("```"):
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            out.append(line)
            continue

        if _looks_like_heading(line):
            out.append(line)
            continue

        m = clause_pat.match(line)
        if m:
            num = m.group("num")
            title = m.group("title").strip()
            depth = num.count(".") + 2  # 1 -> ##, 1.1 -> ###, etc.
            if depth > 6:
                depth = 6
            hashes = "#" * depth
            out.append(f"{hashes} {num} {title}")
            continue

        out.append(line)

    return "\n".join(out).rstrip() + "\n"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Best-effort Markdown normalizer: promote numbered clauses to #/##/### headings to aid tracking."
    )
    parser.add_argument("--input", required=True, help="Path to extracted Markdown under 01-contracts/working/extract/.")
    parser.add_argument(
        "--output",
        help="Output path. Default: write alongside input with suffix .norm.md",
    )
    parser.add_argument(
        "--in-place",
        action="store_true",
        help="Overwrite the input file (recommended only for extracted snapshots, never originals).",
    )
    args = parser.parse_args(argv)

    input_path = Path(args.input).expanduser().resolve()
    if not input_path.exists():
        raise RuntimeError(f"Input file not found: {input_path}")
    if input_path.suffix.lower() != ".md":
        raise RuntimeError(f"Input must be a .md file: {input_path}")

    original = _read_text(input_path)
    normalized = normalize_md(original)

    if args.in_place:
        _write_text(input_path, normalized)
        print(f"Updated in place: {input_path}")
        return 0

    output_path = (
        Path(args.output).expanduser().resolve()
        if args.output
        else input_path.with_name(f"{input_path.stem}.norm.md")
    )
    _write_text(output_path, normalized)
    print(f"Wrote normalized Markdown: {output_path}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)

