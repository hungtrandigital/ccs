#!/usr/bin/env python3
"""Show PSA/TSA rows in progress table."""

import sys
from pathlib import Path


def main():
    deal_path = Path("clients/default/deals/20260106-102459")
    progress_path = deal_path / "02-review" / "clause-review-progress.md"
    
    lines = progress_path.read_text(encoding='utf-8').splitlines()
    psa_tsa = [l for l in lines if 'PSA_Melia Vu' in l or 'TSA_Melia Vu' in l]
    
    print(f"Total PSA/TSA rows: {len(psa_tsa)}")
    print("\nPSA/TSA rows:")
    for i, l in enumerate(psa_tsa, 1):
        parts = [p.strip() for p in l.strip().strip('|').split('|')]
        if len(parts) >= 2:
            clause = parts[1] if len(parts) > 1 else ''
            stage = parts[3] if len(parts) > 3 else ''
            print(f"{i:2d}. [{stage:12s}] {clause[:70]}")


if __name__ == "__main__":
    main()

