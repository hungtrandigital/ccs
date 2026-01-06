#!/usr/bin/env python3
"""Rebuild progress table from scratch with all sections from MD files."""

import re
import sys
from pathlib import Path


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def _detect_doc_key(path: Path) -> str:
    """Detect document key from file path."""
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


def _extract_tsa_sections_manual() -> list[str]:
    """Manual list of known TSA sections."""
    return [
        "Definitions and interpretation",
        "Purpose",
        "Compliance with MHI and Brand Standards",
        "Technical advisory services",
        "Nature and limits of the hotel technical advisory function",
        "Additional Charge",
        "Breach / Indemnity",
        "Governing law and Dispute resolution"
    ]


def _extract_psa_sections_special(md_text: str) -> list[str]:
    """
    Special extraction for PSA - doesn't have numbered headings.
    Extract based on text headings and clause references.
    """
    lines = md_text.splitlines()
    candidates: list[str] = []
    
    # Extract clause references from text
    clause_map: dict[str, str] = {}
    for line in lines:
        matches = re.finditer(r'clause\s+(\d+)(?:\.\d+)?\s*\(([^)]+)\)', line, re.IGNORECASE)
        for match in matches:
            clause_num = match.group(1)
            clause_title = match.group(2).strip()
            if '.' not in clause_num:  # Only main clauses
                normalized = clause_title.split(',')[0].strip()
                clause_map[normalized.lower()] = clause_num
    
    # Known main sections (based on structure analysis)
    main_sections = [
        "Definitions and interpretation",
        "Hotelier's incorporation, authority and title", 
        "Relationship between the parties",
        "Term, Operating Term, Handover Date, Opening Date and delays",
        "scope of services",
        "Sales and Loyalty Programmes",
        "IT services and communication systems",
        "Fees and other remuneration, costs",
        "Temporary closure of the Hotel",
        "Force majeure",
        "Early termination",
        "Special Provisions",
        "Miscellaneous"
    ]
    
    # Also check for variations
    section_variations = {
        "scope of services": ["scope of services", "Scope of services of the Provider"],
        "Hotelier's incorporation, authority and title": ["Hotelier's incorporation, authority and title", "Hotelier incorporation"],
        "Relationship between the parties": ["Relationship between the parties", "Relationship between parties"],
    }
    
    found_sections: dict[str, str] = {}
    
    for i, line in enumerate(lines):
        s = line.strip()
        if not s:
            continue
        
        prev_line_empty = i > 0 and not lines[i-1].strip()
        s_lower = s.lower()
        
        # Check against known main sections
        for section_name in main_sections:
            section_lower = section_name.lower()
            # Check variations
            check_names = [section_name]
            if section_name == "scope of services":
                check_names.extend(["Scope of services of the Provider"])
            elif section_name == "Hotelier's incorporation, authority and title":
                check_names.extend(["Hotelier incorporation", "Hotelier's incorporation"])
            
            # Check if line matches section name or any variation
            matches = False
            for check_name in check_names:
                check_lower = check_name.lower()
                # More flexible matching - check if key words match
                if prev_line_empty:
                    # Exact match or substring match
                    if check_lower in s_lower or s_lower in check_lower:
                        matches = True
                        break
                    # Check if key words from section name appear in line
                    key_words = [w for w in check_lower.split() if len(w) > 4]
                    if key_words and all(word in s_lower for word in key_words[:2]):  # At least first 2 key words
                        matches = True
                        break
            
            if matches:
                clause_num = None
                # Check clause_map
                for key, num in clause_map.items():
                    if key in section_lower or section_lower in key:
                        clause_num = num
                        break
                
                # Look ahead for clause reference
                if not clause_num:
                    for j in range(i, min(i + 100, len(lines))):
                        clause_match = re.search(r'clause\s+(\d+)(?:\.\d+)?\s*\([^)]*' + re.escape(section_name[:20]), lines[j], re.IGNORECASE)
                        if clause_match:
                            clause_num = clause_match.group(1)
                            break
                
                if section_name not in found_sections:
                    if clause_num:
                        found_sections[section_name] = clause_num
                        candidates.append(f"{clause_num} {section_name}")
                    else:
                        found_sections[section_name] = ""
                        candidates.append(section_name)
                break
    
    # Also extract Schedule sections for PSA
    for i, line in enumerate(lines):
        s = line.strip()
        if not s:
            continue
        
        # Check for Schedule sections (format: "Schedule 1.1 – Title" or "Schedule 2 – Title")
        schedule_match = re.match(r"^Schedule\s+([\d.]+)\s*[–-]\s*([^\t/]+)", s, re.IGNORECASE)
        if schedule_match:
            schedule_num = schedule_match.group(1)
            title_part = schedule_match.group(2).strip()
            # Remove trailing page numbers or other metadata
            title_part = re.sub(r'\s+\d+$', '', title_part).strip()
            # Skip if too short
            if len(title_part) > 5:
                # Extract English part only (before /)
                if "/" in title_part:
                    english_part = title_part.split("/", 1)[0].strip()
                    if len(english_part) > 5:
                        candidates.append(f"Schedule {schedule_num} – {english_part}")
                else:
                    candidates.append(f"Schedule {schedule_num} – {title_part}")
    
    # Deduplicate
    seen: set[str] = set()
    uniq: list[str] = []
    for c in candidates:
        if c not in seen:
            seen.add(c)
            uniq.append(c)
    
    return uniq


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
    
    seen_titles: set[str] = set()
    
    for i, line in enumerate(lines):
        s = line.strip()
        if not s:
            continue
        s_lower = s.lower()
            
        # Skip conversion notes section
        if s_lower in {"converted contract text", "conversion notes"}:
            continue
        
        # Check if previous line was empty or very short (likely a section heading)
        prev_line_empty = i > 0 and not lines[i-1].strip()
        next_line_exists = i < len(lines) - 1 and lines[i+1].strip()
        # Check if next line is not empty and doesn't start with capital (likely body text)
        next_line_is_body = next_line_exists and lines[i+1].strip() and not lines[i+1].strip()[0].isupper()
        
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
                # Only add if it's a main section (not subclause like "1.1", "2.3")
                if "." not in main_num:
                    # Extract title part (remove Vietnamese if present, keep English)
                    title_part = title[len(main_num):].strip()
                    # Remove Vietnamese part if present (after /)
                    if "/" in title_part:
                        parts = title_part.split("/", 1)
                        english_part = parts[0].strip()
                        # Only keep if English part is meaningful
                        if len(english_part) > 5:
                            candidates.append(f"{main_num} {english_part}")
                        else:
                            candidates.append(main_num)
                    else:
                        # No slash, use full title
                        if len(title_part) > 5:
                            candidates.append(f"{main_num} {title_part}")
                        else:
                            candidates.append(main_num)
            else:
                # Text-based section heading
                # Skip Vietnamese-only headings (check if it has English)
                has_english = any(c.isascii() and c.isalpha() for c in title)
                if has_english:
                    # Only add English headings (skip Vietnamese-only duplicates)
                    candidates.append(title)
        
        # Check for Schedule sections (format: "Schedule 1 – Title" or "Schedule 1 – Title/Title")
        # Also handle "Schedule 1.1" format
        schedule_match = re.match(r"^Schedule\s+([\d.]+)\s*[–-]\s*([^\t/]+)", s, re.IGNORECASE)
        if schedule_match:
            schedule_num = schedule_match.group(1)
            title_part = schedule_match.group(2).strip()
            # Remove trailing page numbers or other metadata (numbers at end)
            title_part = re.sub(r'\s+\d+$', '', title_part).strip()
            # Skip if too short or looks like metadata
            if len(title_part) > 5 and not title_part.lower().startswith(('page', 'p.', 'p ')):
                # Extract English part only (before /)
                if "/" in title_part:
                    english_part = title_part.split("/", 1)[0].strip()
                    if len(english_part) > 5:
                        candidates.append(f"Schedule {schedule_num} – {english_part}")
                else:
                    candidates.append(f"Schedule {schedule_num} – {title_part}")
        
        # Check for numbered sections in text (format: "1\tTitle/Title\tpage" or "1 Title/Title")
        # Pattern: number at start of line (main section only, no dots), followed by tab or space, then title
        # This is typically from INDEX section
        numbered_section_match = re.match(r"^(\d+)(?!\.)\s+([^\t/]+)", s)
        if numbered_section_match:
            num = numbered_section_match.group(1)
            title_part = numbered_section_match.group(2).strip()
            # Skip if it's a Schedule (already handled above)
            if title_part.lower().startswith("schedule"):
                pass  # Already handled
            else:
                # Remove trailing page numbers or other metadata (numbers at end)
                title_part = re.sub(r'\s+\d+$', '', title_part).strip()
                # Skip if too short or looks like metadata
                if len(title_part) > 10 and not title_part.lower().startswith(('page', 'p.', 'p ')):
                    # Extract English part only (before /)
                    if "/" in title_part:
                        english_part = title_part.split("/", 1)[0].strip()
                        if len(english_part) > 10:
                            candidates.append(f"{num} {english_part}")
                    else:
                        candidates.append(f"{num} {title_part}")
        
        # Also check for numbered sections using patterns (fallback)
        for pattern in main_section_patterns:
            match = pattern.search(s)
            if match:
                num = match.group("num")
                if num and "." not in num:  # Only main sections
                    # Try to extract title if available
                    title_match = re.search(rf"{re.escape(num)}\s+([A-Z][^\t/]+)", s)
                    if title_match:
                        title_part = title_match.group(1).strip()
                        title_part = re.sub(r'\s+\d+$', '', title_part).strip()
                        if len(title_part) > 10:
                            candidates.append(f"{num} {title_part}")
                    else:
                        candidates.append(num)
                break
        
        # Check for text-based section headings (all caps or title case, standalone lines)
        # Common patterns: "Definitions and interpretation", "Purpose", "Compliance with MHI and Brand Standards"
        if prev_line_empty and next_line_exists:
            # Check if it's a potential section heading (title case or all caps, reasonable length)
            is_title_case = s and s[0].isupper() and not s.isupper() and len(s.split()) <= 15
            is_all_caps_short = s.isupper() and len(s) < 120 and len(s.split()) <= 12
            # Skip common non-section text
            skip_text = ['clauses:', 'introduction:', 'parties:', 'dated:', 're:', 'v.v:', 'between', 'and', 'giữa', 'và', 'index:', 'mục lục:', 'attn.', 'attn ', 'gửi ', 'now therefore', 'the following', 'the advisor', 'the hotelier']
            if any(skip in s_lower for skip in skip_text):
                continue
            # Skip if it's a date or placeholder
            if re.match(r'^\d+[/-]\d+', s) or '[●]' in s or '20[●]' in s:
                continue
            # Skip if it looks like a sentence (starts with "The", "A", "An" and is long, or has "will"/"shall" early)
            first_words = s.split()[:2]
            starts_with_article = first_words and first_words[0].lower() in ['the', 'a', 'an'] and len(s) > 50
            first_part = s[:30].lower()
            has_verb_early = any(word in first_part for word in ['will', 'shall', 'must', 'may', 'can']) and len(s) > 40
            looks_like_sentence = (starts_with_article or has_verb_early) or s.endswith(('.', ';', ':', ','))
            # If it looks like a section heading, add it
            if (is_title_case or is_all_caps_short) and not looks_like_sentence and len(s) >= 3 and len(s) <= 150:
                # Check if it has English (skip Vietnamese-only)
                has_english = any(c.isascii() and c.isalpha() for c in s)
                if has_english:
                    # Additional check: common TSA section patterns or standalone title case (short headings)
                    tsa_patterns = ['definitions', 'interpretation', 'purpose', 'compliance', 'mhi', 'brand', 'standards', 
                                   'technical', 'advisory', 'services', 'phase', 'additional', 'charge', 'breach', 'indemnity',
                                   'governing', 'law', 'dispute', 'resolution', 'nature', 'limits', 'function', 'hotel']
                    # Accept if it matches TSA patterns OR is a short title case heading (likely a section)
                    if any(pattern in s_lower for pattern in tsa_patterns) or (is_title_case and len(s.split()) <= 10 and len(s) <= 100):
                        candidates.append(s)
    
    # Deduplicate and filter
    seen: set[str] = set()
    uniq: list[str] = []
    # Track which numbers have titles (to remove bare numbers)
    numbers_with_titles: set[str] = set()
    
    skip_keywords = {
        "converted contract text", "conversion notes", "dated", "ngày", "parties",
        "preamble", "lời nói đầu", "[●]", "if sent", "nếu gửi", "with copy",
        "với bản sao", "multiple counterparts", "nhiều bản đối chiếu", "this agreement",
        "hợp đồng này", "any dispute", "bất kỳ tranh chấp", "the venue", "địa điểm",
        "the provisions", "các quy định"
    }
    
    # First pass: collect all candidates and track numbers with titles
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
        # Skip Vietnamese-only headings (no English letters)
        if not re.match(r"^\d+", key):  # Not a number
            has_english = any(c.isascii() and c.isalpha() for c in key)
            if not has_english and len(key) > 5:
                continue
        
        # Track numbers that have titles
        num_match = re.match(r"^(\d+)\s+", key)
        if num_match:
            numbers_with_titles.add(num_match.group(1))
    
    # Second pass: add to uniq, but skip bare numbers if they have titles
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
        # Skip Vietnamese-only headings (no English letters)
        if not re.match(r"^\d+", key) and not key.lower().startswith("schedule"):  # Not a number and not a Schedule
            has_english = any(c.isascii() and c.isalpha() for c in key)
            if not has_english and len(key) > 5:
                continue
            # Skip sections without numbers (unless it's a Schedule or TSA section)
            # TSA sections don't have numbers, so we keep them
            if not key.lower().startswith("schedule"):
                # For TSA, we have manual list, so skip others
                continue  # Only keep numbered sections, Schedules, or TSA sections
        
        # Skip bare numbers if they have titles
        if re.match(r"^\d+$", key):  # Just a number
            if key in numbers_with_titles:
                continue  # Skip bare number if we have a version with title
        
        if key in seen:
            continue
        seen.add(key)
        uniq.append(key)
    return uniq


def rebuild_progress_table(deal_path: Path) -> None:
    """Rebuild progress table from scratch with all sections from MD files."""
    extract_dir = deal_path / "01-contracts" / "working" / "extract"
    progress_path = deal_path / "02-review" / "clause-review-progress.md"
    
    if not extract_dir.exists():
        raise RuntimeError(f"Extract directory not found: {extract_dir}")
    
    # Find all MD files
    md_files = sorted([p for p in extract_dir.glob("*.md") if p.is_file()])
    if not md_files:
        raise RuntimeError(f"No MD files found in: {extract_dir}")
    
    # Extract sections from each MD file
    all_sections: dict[str, list[str]] = {}
    for md_file in md_files:
        text = _read_text(md_file)
        doc_key = _detect_doc_key(md_file)
        
        # Special handling for PSA (doesn't have numbered headings)
        if doc_key == "PSA_Melia Vu":
            candidates = _extract_psa_sections_special(text)
            print(f"Using special PSA extraction: {len(candidates)} sections", file=sys.stderr)
        # Special handling for TSA (no numbered headings)
        elif doc_key == "TSA_Melia Vu":
            candidates = _extract_clause_candidates(text)
            if not candidates:
                candidates = _extract_tsa_sections_manual()
                print(f"Using manual TSA sections: {len(candidates)} sections", file=sys.stderr)
        else:
            # Standard extraction for HMA and others
            candidates = _extract_clause_candidates(text)
        
        all_sections.setdefault(doc_key, []).extend(candidates)
        print(f"Extracted {len(candidates)} sections from {md_file.name} → {doc_key}", file=sys.stderr)
    
    # Create new progress table
    header = """# Clause Review Progress Log

Use this log to force step-by-step clause review (one clause at a time) and to prevent "global skim" mistakes.

## How to use

- Create one row per clause/section you intend to review.
- Mark stage as you go: `Not started` → `Review` → `Advise` (or `Skipped` with reason).
- Every reviewed clause should result in either:
  - a row (or "no issue") in `02-review/issue-log.md`, or
  - a note explaining why no issues were logged.
- Recommended loop: run stepwise review repeatedly; each run reviews the next `Not started` row until coverage is complete.

## Progress table

| Doc | Clause / Section | Topic | Stage | Reviewed by | Linked issue IDs | Notes |
|---|---|---|---|---|---|---|
"""
    
    rows: list[str] = []
    for doc_key in sorted(all_sections.keys()):
        sections = set(all_sections[doc_key])
        
        # Separate main sections and schedules
        main_sections: list[str] = []
        schedules: list[str] = []
        other_sections: list[str] = []
        
        for section in sections:
            if section.lower().startswith("schedule"):
                schedules.append(section)
            elif re.match(r'^\d+', section):  # Starts with number
                main_sections.append(section)
            else:
                other_sections.append(section)
        
        # Sort main sections by number
        def sort_main_section(x: str) -> tuple:
            num_match = re.match(r'^(\d+)', x)
            if num_match:
                num = int(num_match.group(1))
                return (0, num, x)  # 0 for main sections
            return (0, 9999, x)
        
        main_sections.sort(key=sort_main_section)
        
        # Sort schedules by number (handle Schedule 1.1, Schedule 2, etc.)
        def sort_schedule(x: str) -> tuple:
            # Extract schedule number (e.g., "Schedule 1.1" -> (1, 1), "Schedule 2" -> (2, 0))
            match = re.search(r'Schedule\s+([\d.]+)', x, re.IGNORECASE)
            if match:
                num_str = match.group(1)
                if '.' in num_str:
                    parts = num_str.split('.')
                    return (1, int(parts[0]), int(parts[1]), x)  # 1 for schedules, then main num, sub num
                else:
                    return (1, int(num_str), 0, x)  # 1 for schedules, then main num, 0 for no sub
            return (1, 9999, 0, x)
        
        schedules.sort(key=sort_schedule)
        
        # Sort other sections alphabetically
        other_sections.sort()
        
        # Combine: main sections first, then schedules, then other sections
        for section in main_sections:
            rows.append(f"| {doc_key} | {section} |  | Not started |  |  |  |")
        for section in schedules:
            rows.append(f"| {doc_key} | {section} |  | Not started |  |  |  |")
        for section in other_sections:
            rows.append(f"| {doc_key} | {section} |  | Not started |  |  |  |")
    
    # Write new progress file
    content = header + "\n".join(rows) + "\n"
    progress_path.write_text(content, encoding="utf-8")
    print(f"Rebuilt progress table: {len(rows)} rows from {len(all_sections)} documents", file=sys.stderr)


def main(argv: list[str]) -> int:
    if len(argv) < 1:
        print("Usage: rebuild_progress.py <deal-path>", file=sys.stderr)
        return 1
    
    deal_path = Path(argv[0]).resolve()
    if not deal_path.exists():
        raise RuntimeError(f"Deal folder not found: {deal_path}")
    
    rebuild_progress_table(deal_path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

