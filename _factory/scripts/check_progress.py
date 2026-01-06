#!/usr/bin/env python3
"""Check progress table for PSA and TSA sections."""

import sys
from pathlib import Path


def main(argv: list[str]) -> int:
    if len(argv) < 1:
        print("Usage: check_progress.py <deal-path>", file=sys.stderr)
        return 1
    
    deal_path = Path(argv[0])
    progress_path = deal_path / "02-review" / "clause-review-progress.md"
    
    if not progress_path.exists():
        print(f"Progress file not found: {progress_path}", file=sys.stderr)
        return 1
    
    content = progress_path.read_text(encoding='utf-8')
    lines = content.split('\n')
    
    psa_tsa = [l for l in lines if 'PSA_Melia Vu' in l or 'TSA_Melia Vu' in l]
    main_sections = [l for l in psa_tsa if 'Schedule' not in l and 'Not started' in l]
    schedules = [l for l in psa_tsa if 'Schedule' in l]
    
    print(f"Total PSA/TSA rows: {len(psa_tsa)}")
    print(f"  - Schedules: {len(schedules)}")
    print(f"  - Main sections (Not started): {len(main_sections)}")
    print("\nMain sections from PSA/TSA:")
    for l in main_sections[:20]:
        if not l.strip().startswith('|'):
            continue
        parts = [p.strip() for p in l.strip().strip('|').split('|')]
        if len(parts) >= 2:
            doc = parts[0] if len(parts) > 0 else ''
            clause = parts[1] if len(parts) > 1 else ''
            # Only show English sections (skip Vietnamese-only duplicates)
            if any(c.isascii() and c.isalpha() for c in clause):
                # Encode to ASCII-safe string for Windows console
                safe_clause = clause[:70].encode('ascii', errors='ignore').decode('ascii')
                print(f"  - {doc}: {safe_clause}")
    
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

