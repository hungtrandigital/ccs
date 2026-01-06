#!/usr/bin/env python3
"""Debug TSA extraction."""

from pathlib import Path

tsa_file = Path("clients/default/deals/20260106-102459/01-contracts/working/extract/TSA_Melia Vung Tau_03Oct2025 Eng.md")
lines = tsa_file.read_text(encoding='utf-8').splitlines()

print("Checking TSA file for potential section headings:")
for i, line in enumerate(lines[30:100], 30):
    s = line.strip()
    if not s:
        continue
    
    prev_line_empty = i > 0 and not lines[i-1].strip()
    next_line_exists = i < len(lines) - 1 and lines[i+1].strip()
    
    is_title_case = s and s[0].isupper() and not s.isupper() and len(s.split()) <= 12
    is_all_caps_short = s.isupper() and len(s) < 100 and len(s.split()) <= 10
    
    if prev_line_empty and next_line_exists and (is_title_case or is_all_caps_short):
        first_part = s[:50].lower()
        looks_like_sentence = (any(word in first_part for word in ['will', 'shall', 'must', 'may', 'can']) and len(s) > 50) or s.endswith(('.', ';', ':', ','))
        skip_text = ['clauses:', 'introduction:', 'parties:', 'dated:', 're:', 'v.v:', 'between', 'and', 'giữa', 'và', 'index:', 'mục lục:', 'attn.', 'attn ', 'gửi ']
        has_skip = any(skip in s.lower() for skip in skip_text)
        
        if not looks_like_sentence and not has_skip and len(s) >= 5 and len(s) <= 120:
            tsa_patterns = ['definitions', 'interpretation', 'purpose', 'compliance', 'mhi', 'brand', 'standards', 
                           'technical', 'advisory', 'services', 'phase', 'additional', 'charge', 'breach', 'indemnity',
                           'governing', 'law', 'dispute', 'resolution', 'nature', 'limits', 'function']
            has_pattern = any(pattern in s.lower() for pattern in tsa_patterns)
            print(f"Line {i}: {s[:70]} (title_case={is_title_case}, all_caps={is_all_caps_short}, has_pattern={has_pattern})")

