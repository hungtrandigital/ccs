#!/usr/bin/env python3
"""Extract PSA main sections - PSA uses text headings, not numbered."""

import re
import sys
from pathlib import Path


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def extract_psa_sections(md_text: str) -> list[str]:
    """
    Extract main sections from PSA MD file.
    PSA main sections identified by:
    1. Text headings (title case, standalone lines)
    2. References to "clause X" in text
    """
    lines = md_text.splitlines()
    candidates: list[str] = []
    
    # First, extract clause references from text to map titles to numbers
    clause_map: dict[str, str] = {}
    for i, line in enumerate(lines):
        # Find patterns like "clause 6 (Sales, Loyalty Programmes, and house account)"
        matches = re.finditer(r'clause\s+(\d+)(?:\.\d+)?\s*\(([^)]+)\)', line, re.IGNORECASE)
        for match in matches:
            clause_num = match.group(1)
            clause_title = match.group(2).strip()
            # Only keep main clauses (not subclauses like 6.2, 6.2.3)
            if '.' not in clause_num:
                # Normalize title (remove extra words)
                normalized = clause_title.split(',')[0].strip()  # Take first part before comma
                clause_map[normalized.lower()] = clause_num
    
    # Known main sections based on structure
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
    
    # Find sections in text
    found_sections: dict[str, str] = {}
    
    for i, line in enumerate(lines):
        s = line.strip()
        if not s:
            continue
        
        prev_line_empty = i > 0 and not lines[i-1].strip()
        next_line_exists = i < len(lines) - 1 and lines[i+1].strip()
        
        # Check against known main sections
        s_lower = s.lower()
        for section_name in main_sections:
            section_lower = section_name.lower()
            # Check if line matches section name
            if (section_lower in s_lower or s_lower in section_lower) and prev_line_empty:
                # Try to find clause number
                clause_num = None
                # Check clause_map
                for key, num in clause_map.items():
                    if key in section_lower or section_lower in key:
                        clause_num = num
                        break
                
                # If not found, look ahead for clause reference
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
    
    # Also look for standalone title case headings that might be main sections
    for i, line in enumerate(lines):
        s = line.strip()
        if not s:
            continue
        
        prev_line_empty = i > 0 and not lines[i-1].strip()
        next_line_exists = i < len(lines) - 1 and lines[i+1].strip()
        
        # Skip if already found
        if any(s.lower() in found.lower() or found.lower() in s.lower() for found in found_sections.keys()):
            continue
        
        # Check if it's a potential main section heading
        is_title_case = s and s[0].isupper() and not s.isupper() and len(s.split()) <= 12
        is_all_caps_short = s.isupper() and len(s) < 80 and len(s.split()) <= 6
        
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
            'third- party loyalty or promotional programmes:', 'it infrastructure',
            'pms and interfaces', 'brand it system package', 'delivery', 'pricing',
            'reservation expenses', 'authority to offset', 'accrual based accounting for fee calculation',
            'currency, place of payment and taxes', 'late-payment interest',
            'currency and place of payment', 'termination rights', 'liability for termination',
            'payments on termination', 'rights granted hereunder are in addition to any other rights',
            'fulfilment of commitments after termination', 'notice procedure'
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
        
        # If it looks like a main section heading
        if prev_line_empty and next_line_exists and (is_title_case or is_all_caps_short) and len(s) >= 10 and len(s) <= 100:
            has_english = any(c.isascii() and c.isalpha() for c in s)
            if has_english:
                # Try to find clause number
                clause_num = None
                for j in range(i, min(i + 50, len(lines))):
                    clause_match = re.search(r'clause\s+(\d+)(?:\.\d+)?\s*\([^)]*' + re.escape(s[:30]), lines[j], re.IGNORECASE)
                    if clause_match:
                        clause_num = clause_match.group(1)
                        break
                
                if clause_num:
                    candidates.append(f"{clause_num} {s}")
                else:
                    candidates.append(s)
    
    # Deduplicate and sort
    seen: set[str] = set()
    uniq: list[str] = []
    for c in candidates:
        if c not in seen:
            seen.add(c)
            uniq.append(c)
    
    # Sort by clause number if available
    def sort_key(x: str) -> tuple:
        num_match = re.match(r'^(\d+)', x)
        if num_match:
            return (0, int(num_match.group(1)), x)  # 0 for numbered
        return (1, 9999, x)  # 1 for unnumbered
    
    uniq.sort(key=sort_key)
    
    return uniq


def main(argv: list[str]) -> int:
    if len(argv) < 1:
        print("Usage: extract_psa_sections_v2.py <psa-md-file>", file=sys.stderr)
        return 1
    
    psa_file = Path(argv[0])
    if not psa_file.exists():
        print(f"File not found: {psa_file}", file=sys.stderr)
        return 1
    
    text = _read_text(psa_file)
    sections = extract_psa_sections(text)
    
    print(f"Found {len(sections)} main sections:")
    for section in sections:
        print(f"  {section}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

