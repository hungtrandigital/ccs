import argparse
import json
import re
import sys
from difflib import SequenceMatcher
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class MatchResult:
    received: Path
    extracted: Path | None
    reason: str | None


def _norm_name(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", value.lower())


def _is_contract_original(path: Path) -> bool:
    return path.suffix.lower() in {".docx", ".pdf", ".doc"}


def _is_extracted_md(path: Path) -> bool:
    if path.suffix.lower() != ".md":
        return False
    if path.name.upper() == "CONVERSION_PLAN.MD":
        return False
    if path.name.upper() == "README.MD":
        return False
    return True


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _strip_doc_prefix(stem: str) -> str:
    m = re.match(r"^[A-Z]_(.+)$", stem)
    return m.group(1) if m else stem


def _match_received_to_extracted(received: list[Path], extracted: list[Path]) -> list[MatchResult]:
    extracted_by_stem = {p.stem: p for p in extracted}
    extracted_by_norm = {_norm_name(p.stem): p for p in extracted}
    extracted_by_stripped_norm = {_norm_name(_strip_doc_prefix(p.stem)): p for p in extracted}

    unmatched_extracted: set[Path] = set(extracted)
    results: list[MatchResult] = []

    def _best_fuzzy_match(received_path: Path) -> tuple[Path | None, float]:
        target = _norm_name(received_path.stem)
        best: tuple[Path | None, float] = (None, 0.0)
        for ex in unmatched_extracted:
            for cand in [ex.stem, _strip_doc_prefix(ex.stem)]:
                ratio = SequenceMatcher(a=target, b=_norm_name(cand)).ratio()
                if ratio > best[1]:
                    best = (ex, ratio)
        return best

    for r in received:
        direct = extracted_by_stem.get(r.stem)
        if direct:
            if direct in unmatched_extracted:
                unmatched_extracted.remove(direct)
            results.append(MatchResult(received=r, extracted=direct, reason=None))
            continue

        norm = extracted_by_norm.get(_norm_name(r.stem)) or extracted_by_stripped_norm.get(_norm_name(r.stem))
        if norm and norm in unmatched_extracted:
            unmatched_extracted.remove(norm)
            results.append(MatchResult(received=r, extracted=norm, reason="normalized-stem-match"))
            continue

        best_ex, ratio = _best_fuzzy_match(r)
        if best_ex is not None and ratio >= 0.55:
            unmatched_extracted.remove(best_ex)
            results.append(MatchResult(received=r, extracted=best_ex, reason=f"fuzzy-match:{ratio:.2f}"))
            continue

        results.append(MatchResult(received=r, extracted=None, reason="missing-extracted-md"))

    return results


def _detect_doc_key(path: Path) -> str:
    """Detect document key from file path.
    
    For files with prefixes like PSA_, TSA_, HMA_, extract the full prefix
    and map to standard doc keys used in progress table.
    """
    stem = path.stem
    
    # Check for multi-letter prefixes (PSA_, TSA_, HMA_)
    multi_prefix_match = re.match(r"^(PSA|TSA|HMA)_", stem, re.IGNORECASE)
    if multi_prefix_match:
        prefix = multi_prefix_match.group(1).upper()
        # Map to standard doc key format used in progress table
        if prefix == "PSA":
            return "PSA_Melia Vu"
        elif prefix == "TSA":
            return "TSA_Melia Vu"
        elif prefix == "HMA":
            return "HMA_Melia Vu"
        else:
            return f"{prefix}_Melia Vu"
    
    # Fallback: single letter prefix (A_, B_, C_)
    single_prefix_match = re.match(r"^(?P<prefix>[A-Z])_", stem)
    if single_prefix_match:
        return single_prefix_match.group("prefix")
    
    # Last resort: use first 12 chars of stem
    return stem[:12] or "DOC"


def _extract_clause_candidates(md_text: str) -> list[str]:
    """
    Extract main sections (not subclauses) from markdown text.
    Returns list of section identifiers (e.g., "1", "2", "3" or section titles).
    """
    candidates: list[str] = []
    lines = md_text.splitlines()
    
    # Patterns for main sections only (not subclauses)
    main_section_patterns = [
        # Main section numbers: "1", "2", "3" (not "1.1", "2.3", etc.)
        # Ensure no dot follows the number (to exclude subclauses)
        re.compile(r"^\s*(?P<num>\d+)(?!\.)\s+(?P<title>[A-Z].{10,})", re.IGNORECASE),
        # "Section 1", "Clause 1" (not "Section 1.1")
        re.compile(
            r"^\s*(?:section|clause)\s+(?P<num>\d+)(?!\.)\b",
            re.IGNORECASE,
        ),
        # "Article 1" (not "Article 1.1")
        re.compile(r"^\s*(?:article)\s+(?P<num>\d+)(?!\.)\b", re.IGNORECASE),
        # "Schedule 1", "Schedule 2", "Schedule 9.1", etc. (schedules can have sub-numbers)
        re.compile(r"^\s*Schedule\s+(?P<num>[\d.]+)\s*[–-]", re.IGNORECASE),
    ]
    
    # Track main sections to avoid duplicates
    seen_main_nums: set[str] = set()
    seen_titles: set[str] = set()
    
    for i, line in enumerate(lines):
        s = line.strip()
        if not s:
            continue
        s_lower = s.lower()
            
        # Skip conversion notes section
        if s_lower in {"converted contract text", "conversion notes"}:
            continue
            
        # Extract main section headings (## or ###)
        if s.startswith("## "):
            title = s[3:].strip()
            # Skip if it's a conversion note or very short (likely not a section)
            if len(title) < 10:
                continue
            # Skip conversion notes and related markers
            title_lower = title.lower()
            skip_markers = [
                "converted contract text", "conversion notes", "dated", "ngày", 
                "parties", "preamble", "lời nói đầu", "[●]", "if sent", "nếu gửi",
                "with copy", "với bản sao", "multiple counterparts", "nhiều bản đối chiếu",
                "applicable law", "luật điều chỉnh", "this agreement", "hợp đồng này",
                "any dispute", "bất kỳ tranh chấp", "the venue", "địa điểm",
                "the provisions", "các quy định", "lender:", "bên cho vay:",
                "owner:", "chủ sở hữu:", "manager:", "đơn vị quản lý:"
            ]
            if any(marker in title_lower for marker in skip_markers):
                continue
            # Skip if contains placeholder markers
            if "[●]" in title or "20[●]" in title:
                continue
            # Skip if it's just a sentence fragment (starts with lowercase or common sentence starters)
            if title_lower.startswith(("if ", "nếu ", "this ", "hợp đồng ", "the ", "any ", "bất kỳ ")):
                continue
            # Extract main section number if present in title
            num_match = re.search(r"^(\d+)\s+", title)
            if num_match:
                main_num = num_match.group(1)
                if main_num not in seen_main_nums:
                    seen_main_nums.add(main_num)
                    candidates.append(main_num)
            else:
                # Only use title if it looks like a proper section heading
                # (starts with capital letter, not too long, not a sentence)
                if (title[0].isupper() and len(title) < 100 and 
                    not title.endswith((".", ";", "and", "và")) and
                    ":" not in title[:20]):  # Skip address lines like "Lender: [●]"
                    title_key = title[:120].strip()
                    if title_key and title_key not in seen_titles:
                        seen_titles.add(title_key)
                        candidates.append(title_key)
            continue
            
        if s.startswith("### "):
            title = s[4:].strip()
            if len(title) < 10:
                continue
            # Skip placeholders and non-section content
            title_lower = title.lower()
            if "[●]" in title or any(marker in title_lower for marker in [
                "dated", "ngày", "if sent", "nếu gửi", "with copy", "với bản sao",
                "lender:", "bên cho vay:", "owner:", "chủ sở hữu:", "manager:", "đơn vị quản lý:"
            ]):
                continue
            # For ### headings, only extract if it looks like a main section
            # (has a number at start or is a major section title)
            num_match = re.search(r"^(\d+)\s+", title)
            if num_match:
                main_num = num_match.group(1)
                if main_num not in seen_main_nums:
                    seen_main_nums.add(main_num)
                    candidates.append(main_num)
            continue
        
        # Match main section patterns (only whole numbers, not subclauses)
        for pat in main_section_patterns:
            m = pat.match(s)
            if m:
                num = m.group("num")
                # For schedules, use full identifier (e.g., "Schedule 1", "Schedule 9.1")
                if "Schedule" in pat.pattern:
                    schedule_id = f"Schedule {num}"
                    if schedule_id not in seen_titles:
                        seen_titles.add(schedule_id)
                        candidates.append(schedule_id)
                # For main sections, use just the number
                elif num not in seen_main_nums:
                    seen_main_nums.add(num)
                    candidates.append(num)
                break
        
        # Extract text-based section headings (for documents without numbered sections like PSA, TSA)
        # Look for lines that look like section headings:
        # - Start with capital letter
        # - Not too short or too long (15-80 chars)
        # - Not a sentence (no period, doesn't start with "The", "This", etc.)
        # - Title case or has multiple capital letters
        # - Not all caps (likely header/footer text)
        # - Contains common section words (and, or, between, etc. suggest it's a section title)
        if (not s.startswith("#") and
            len(s) >= 15 and len(s) <= 80 and 
            s[0].isupper() and 
            not s.endswith('.') and
            not s.isupper() and  # Skip all caps (likely headers)
            not s_lower.startswith(("the ", "this ", "a ", "an ", "if ", "when ", "where ", "that ", "which ",
                                     "hợp đồng ", "các ", "một ", "nếu ", "khi ", "nơi ", "rằng ", "mà ",
                                     "between", "giữa", "and", "và", "re:", "v.v:", "in ", "tại ")) and
            not any(marker in s_lower for marker in ["dated", "ngày", "[●]", "parties", "preamble", "lời nói đầu",
                                                      "hotelier", "manager", "provider", "advisor", "fiscal", "nif",
                                                      "registered address", "địa chỉ đăng ký", "signature", "chữ ký"]) and
            (s.istitle() or sum(1 for c in s[:20] if c.isupper()) >= 2)):  # Title case or multiple caps
            # Additional check: should not be a sentence fragment
            if not any(word in s_lower for word in [" will ", " shall ", " must ", " may ", " can ",
                                                     " sẽ ", " phải ", " có thể ", " được "]):
                # Check if it contains common section title words
                section_indicators = ["and", "or", "of", "for", "with", "between", "và", "hoặc", "của", "cho", "với", "giữa"]
                if any(indicator in s_lower for indicator in section_indicators) or s.istitle():
                    title_key = s[:100].strip()
                    if title_key and title_key not in seen_titles:
                        seen_titles.add(title_key)
                        candidates.append(title_key)

    # Deduplicate and filter out unwanted entries
    seen: set[str] = set()
    uniq: list[str] = []
    skip_keywords = {
        "conversion notes", "converted contract text", "[●]", "dated", "ngày",
        "if sent", "nếu gửi", "with copy", "với bản sao", "lender:", "bên cho vay:",
        "owner:", "chủ sở hữu:", "manager:", "đơn vị quản lý:", "multiple counterparts",
        "nhiều bản đối chiếu", "this agreement", "hợp đồng này", "any dispute",
        "bất kỳ tranh chấp", "the venue", "địa điểm", "the provisions", "các quy định"
    }
    for c in candidates:
        key = c.strip()
        if not key:
            continue
        # Skip if it's a conversion-related keyword or contains placeholders
        key_lower = key.lower()
        if any(skip in key_lower for skip in skip_keywords):
            continue
        # Skip if contains placeholder markers
        if "[●]" in key or "20[●]" in key:
            continue
        # Skip if it's just a sentence fragment (too long or ends with punctuation)
        if len(key) > 150 or key.endswith((".", ";", "and", "và")):
            continue
        # Skip if it looks like an address line (contains colon early)
        if ":" in key[:30]:
            continue
        if key in seen:
            continue
        seen.add(key)
        uniq.append(key)
    return uniq


def _parse_progress_keys(progress_path: Path) -> set[str]:
    if not progress_path.exists():
        return set()
    text = _read_text(progress_path)
    lines = text.splitlines()

    in_table = False
    keys: set[str] = set()
    for line in lines:
        if line.strip().startswith("| Doc | Clause / Section |"):
            in_table = True
            continue
        if not in_table:
            continue
        if not line.strip().startswith("|"):
            if keys:
                break
            continue
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if len(parts) < 2:
            continue
        if parts[0].lower() == "doc":
            continue
        if parts[0].startswith("---"):
            continue
        doc = parts[0]
        clause = parts[1]
        if not doc or not clause:
            continue
        keys.add(f"{doc}::{clause}")
    return keys


def _parse_progress_by_doc(progress_path: Path) -> dict[str, list[str]]:
    if not progress_path.exists():
        return {}
    text = _read_text(progress_path)
    lines = text.splitlines()

    in_table = False
    out: dict[str, list[str]] = {}
    for line in lines:
        if line.strip().startswith("| Doc | Clause / Section |"):
            in_table = True
            continue
        if not in_table:
            continue
        if not line.strip().startswith("|"):
            if out:
                break
            continue
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if len(parts) < 2:
            continue
        if parts[0].lower() == "doc" or parts[0].startswith("---"):
            continue
        doc = parts[0]
        clause = parts[1]
        if not doc or not clause:
            continue
        out.setdefault(doc, []).append(clause)
    return out


def _append_missing_progress_rows(progress_path: Path, missing: list[tuple[str, str]]) -> None:
    if not missing:
        return
    if not progress_path.exists():
        raise RuntimeError(f"Missing progress log: {progress_path}")
    text = _read_text(progress_path)
    lines = text.splitlines()

    out: list[str] = []
    inserted = False
    for i, line in enumerate(lines):
        out.append(line)
        if inserted:
            continue
        if line.strip().startswith("| A |") or line.strip().startswith("| B |") or line.strip().startswith("| C |"):
            # Insert after the first sample row.
            for doc, clause in missing:
                out.append(f"| {doc} | {clause} |  | Not started |  |  |  |")
            inserted = True

    if not inserted:
        # Fallback: append to end.
        out.append("")
        out.append("## Auto-added rows")
        out.append("")
        out.append("| Doc | Clause / Section | Topic | Status | Reviewed by | Linked issue IDs | Notes |")
        out.append("|---|---|---|---|---|---|---|")
        for doc, clause in missing:
            out.append(f"| {doc} | {clause} |  | Not started |  |  |  |")

    progress_path.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8", errors="replace")


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Check deal data integrity: originals vs extracted markdown, and extracted clauses vs progress coverage."
    )
    parser.add_argument(
        "--deal",
        required=True,
        help="Path to deal folder (e.g., clients/<client>/deals/<deal-id>).",
    )
    parser.add_argument(
        "--update-progress",
        action="store_true",
        help="Append missing clause candidates to 02-review/clause-review-progress.md (best-effort).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output a JSON report (still prints human summary to stderr).",
    )
    args = parser.parse_args(argv)

    deal_dir = Path(args.deal).resolve()
    received_dir = deal_dir / "01-contracts" / "received"
    extract_dir = deal_dir / "01-contracts" / "working" / "extract"
    progress_path = deal_dir / "02-review" / "clause-review-progress.md"

    if not deal_dir.exists():
        raise RuntimeError(f"Deal folder not found: {deal_dir}")

    received_files = sorted([p for p in received_dir.glob("*") if p.is_file() and _is_contract_original(p)])
    extracted_files = sorted([p for p in extract_dir.glob("*.md") if p.is_file() and _is_extracted_md(p)])

    matches = _match_received_to_extracted(received_files, extracted_files)

    md_checks: dict[str, dict] = {}
    clause_candidates_by_doc: dict[str, list[str]] = {}
    for md in extracted_files:
        text = _read_text(md)
        doc = _detect_doc_key(md)
        candidates = _extract_clause_candidates(text)
        clause_candidates_by_doc.setdefault(doc, [])
        clause_candidates_by_doc[doc].extend([c for c in candidates if c not in clause_candidates_by_doc[doc]])

        md_checks[md.name] = {
            "bytes": md.stat().st_size,
            "has_conversion_header": ("# Converted Contract Text" in text and "## Conversion notes" in text),
            "no_extractable_text_markers": text.count("[No extractable text]"),
            "clause_candidates_count": len(candidates),
        }

    progress_keys = _parse_progress_keys(progress_path)
    progress_by_doc = _parse_progress_by_doc(progress_path)
    missing_progress: list[tuple[str, str]] = []
    for doc, candidates in clause_candidates_by_doc.items():
        doc_rows = progress_by_doc.get(doc, [])
        for clause in candidates:
            if re.fullmatch(r"\d+(?:\.\d+)+", clause):
                needle = re.compile(rf"\b{re.escape(clause)}\b")
                if any(needle.search(row) for row in doc_rows):
                    continue
            key = f"{doc}::{clause}"
            if key in progress_keys:
                continue
            missing_progress.append((doc, clause))

    if args.update_progress and missing_progress:
        _append_missing_progress_rows(progress_path, missing_progress[:200])

    missing_extract = [m for m in matches if m.extracted is None]
    weak_md = [
        name
        for name, info in md_checks.items()
        if info["bytes"] < 2000 or (not info["has_conversion_header"])
    ]
    ocr_suspect = [
        name for name, info in md_checks.items() if info["no_extractable_text_markers"] > 0
    ]

    summary = {
        "deal": str(deal_dir),
        "received_count": len(received_files),
        "extracted_md_count": len(extracted_files),
        "received_to_extracted": [
            {
                "received": str(m.received.relative_to(deal_dir)),
                "extracted": str(m.extracted.relative_to(deal_dir)) if m.extracted else None,
                "note": m.reason,
            }
            for m in matches
        ],
        "md_checks": md_checks,
        "progress_path": str(progress_path.relative_to(deal_dir)),
        "progress_keys_count": len(progress_keys),
        "missing_progress_count": len(missing_progress),
        "missing_progress_sample": missing_progress[:50],
        "flags": {
            "missing_extracted_for_received": len(missing_extract),
            "weak_md_files": weak_md,
            "ocr_suspect_files": ocr_suspect,
        },
    }

    print(f"[Integrity] Deal: {deal_dir}", file=sys.stderr)
    print(f"- Originals in received/: {len(received_files)}", file=sys.stderr)
    print(f"- Extracted .md in extract/: {len(extracted_files)}", file=sys.stderr)
    if missing_extract:
        print(f"- Missing extracted .md for {len(missing_extract)} original(s):", file=sys.stderr)
        for m in missing_extract[:20]:
            print(f"  - {m.received.name}", file=sys.stderr)
    if weak_md:
        print(f"- Weak extracted .md files (small/missing header): {len(weak_md)}", file=sys.stderr)
        for n in weak_md[:20]:
            print(f"  - {n}", file=sys.stderr)
    if ocr_suspect:
        print(f"- OCR/text-extraction suspect markers in: {len(ocr_suspect)}", file=sys.stderr)
        for n in ocr_suspect[:20]:
            print(f"  - {n}", file=sys.stderr)
    print(f"- Progress rows present: {len(progress_keys)}", file=sys.stderr)
    print(f"- Missing progress rows (from MD candidates): {len(missing_progress)}", file=sys.stderr)
    if missing_progress:
        for doc, clause in missing_progress[:15]:
            print(f"  - {doc}: {clause}", file=sys.stderr)
        if args.update_progress:
            print("- Progress updated (best-effort) with missing rows.", file=sys.stderr)

    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))

    # Non-zero only if core integrity is missing extracted snapshots.
    return 2 if missing_extract else 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)
