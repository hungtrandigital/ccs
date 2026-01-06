#!/usr/bin/env python3
"""Extract PSA sections from MD file - PSA doesn't have numbered headings."""

import re
import sys
from pathlib import Path


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def extract_psa_sections(md_text: str) -> list[str]:
    """
    Extract main sections from PSA MD file.
    PSA doesn't have numbered headings, so we need to identify sections by:
    1. Text headings (title case, standalone lines)
    2. References to "clause X" in the text
    3. Pattern matching
    """
    lines = md_text.splitlines()
    candidates: list[str] = []
    
    # Known PSA main sections based on clause references
    known_sections = {
        "Definitions and interpretation": "1",
        "Hotelier's incorporation, authority and title": "2",
        "Relationship between the parties": "3",
        "Term, Operating Term, Handover Date, Opening Date and delays": "4",
        "scope of services": "5",
        "Sales and Loyalty Programmes": "6",
        "IT services and communication systems": "7",
        "Fees and other remuneration, costs": "8",
        "Temporary closure of the Hotel": "9",
        "Early termination": "20",
        "Notices": "16",
        "Miscellaneous": "23",
    }
    
    # Track which sections we've found
    found_sections: dict[str, str] = {}
    
    # Find sections by text headings
    for i, line in enumerate(lines):
        s = line.strip()
        if not s:
            continue
        
        prev_line_empty = i > 0 and not lines[i-1].strip()
        next_line_exists = i < len(lines) - 1 and lines[i+1].strip()
        
        # Check if it's a potential section heading
        is_title_case = s and s[0].isupper() and not s.isupper() and len(s.split()) <= 15
        is_all_caps_short = s.isupper() and len(s) < 100 and len(s.split()) <= 8
        
        # Skip common non-section text
        skip_text = [
            'clauses:', 'introduction:', 'parties:', 'dated:', 're:', 'v.v:', 
            'between', 'and', 'giữa', 'và', 'index:', 'mục lục:', 'attn.', 
            'attn ', 'gửi ', 'now therefore', 'the following', 'the advisor', 
            'the hotelier', 'preamble', 'lời nói đầu', 'it is agreed', 
            'các bên đã nhất trí', 'definitions', 'interpretation', 
            'incorporation and authority', 'non-existence of undertakings',
            'title to the site and the hotel', 'security over the site or the hotel',
            'no financial liabilities', 'no hazardous materials',
            'relation to hma', 'commercial relationship of hotelier and provider',
            'independent contractors', 'risks and liabilities of the operation',
            'risks and liabilities:', "provider's indemnity:", "hotelier's indemnity:",
            'information, instructions and authorisations', 'subcontracting by the provider',
            'term and operating term', 'handover date, opening date and delays',
            'scope of services of the provider', 'distinction between core and non-core services',
            'amendment of the services and systems provided', 'service level',
            'non-competition covenant', 'contracting', 'centralized reservation system',
            'loyalty programmes', 'definitions:', 'applicable terms and conditions:',
            'special terms and conditions:', 'amendments and updates:',
            'third- party loyalty or promotional programmes:'
        ]
        
        s_lower = s.lower()
        if any(skip in s_lower for skip in skip_text):
            continue
        
        # Skip if it's a date or placeholder
        if re.match(r'^\d+[/-]\d+', s) or '[●]' in s or '20[●]' in s:
            continue
        
        # Skip if it looks like a sentence
        if s.endswith(('.', ';', ':', ',')) and len(s) > 50:
            continue
        
        # Check if it matches known sections
        for section_name, section_num in known_sections.items():
            if section_name.lower() in s_lower or s_lower in section_name.lower():
                if section_name not in found_sections:
                    found_sections[section_name] = section_num
                    candidates.append(f"{section_num} {section_name}")
                break
        
        # Also check for standalone title case headings (potential main sections)
        if prev_line_empty and next_line_exists and is_title_case and len(s) >= 10 and len(s) <= 100:
            # Check if it has English
            has_english = any(c.isascii() and c.isalpha() for c in s)
            if has_english:
                # Check if it's not already in found_sections
                if s not in found_sections:
                    # Try to infer clause number from references in text
                    clause_num = None
                    # Look ahead for clause references
                    for j in range(i, min(i + 50, len(lines))):
                        clause_match = re.search(r'clause\s+(\d+)', lines[j], re.IGNORECASE)
                        if clause_match:
                            clause_num = clause_match.group(1)
                            break
                    
                    if clause_num:
                        candidates.append(f"{clause_num} {s}")
                        found_sections[s] = clause_num
                    else:
                        # No clause number found, add without number
                        candidates.append(s)
    
    # Extract clause numbers from references in text
    clause_refs: dict[str, str] = {}
    for line in lines:
        # Find patterns like "clause 6 (Sales, Loyalty Programmes)"
        match = re.search(r'clause\s+(\d+(?:\.\d+)?)\s*\(([^)]+)\)', line, re.IGNORECASE)
        if match:
            clause_num = match.group(1)
            clause_title = match.group(2).strip()
            # Only keep main clauses (not subclauses like 6.2, 6.2.3)
            if '.' not in clause_num:
                clause_refs[clause_title] = clause_num
    
    # Add sections from clause references
    for title, num in clause_refs.items():
        key = f"{num} {title}"
        if key not in candidates:
            candidates.append(key)
    
    # Deduplicate
    seen: set[str] = set()
    uniq: list[str] = []
    for c in candidates:
        if c not in seen:
            seen.add(c)
            uniq.append(c)
    
    return uniq


def main(argv: list[str]) -> int:
    if len(argv) < 1:
        print("Usage: extract_psa_sections.py <psa-md-file>", file=sys.stderr)
        return 1
    
    psa_file = Path(argv[0])
    if not psa_file.exists():
        print(f"File not found: {psa_file}", file=sys.stderr)
        return 1
    
    text = _read_text(psa_file)
    sections = extract_psa_sections(text)
    
    for section in sections:
        print(section)
    
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

