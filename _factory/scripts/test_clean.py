#!/usr/bin/env python3
"""Test which clauses would be removed by clean_progress."""

import re
import sys
from pathlib import Path

# Import the skip logic
def should_skip_clause(clause: str) -> bool:
    """Check if a clause should be skipped (not a valid section)."""
    if not clause:
        return True
    
    clause_lower = clause.lower().strip()
    
    # Skip patterns for non-section content
    skip_patterns = [
        r'\[●\]',
        r'if sent',
        r'nếu gửi',
        r'with copy',
        r'với bản sao',
        r'lender:',
        r'bên cho vay:',
        r'owner:',
        r'chủ sở hữu:',
        r'manager:',
        r'đơn vị quản lý:',
        r'multiple counterparts',
        r'this agreement',
        r'hợp đồng này',
        r'any dispute',
        r'bất kỳ tranh chấp',
        r'the venue',
        r'địa điểm',
        r'the provisions',
        r'các quy định',
        r'^dated',
        r'^ngày.*tháng',
        r'^parties$',
        r'^preamble$',
        r'^lời nói đầu$',
        r'definitions/định nghĩa$',
        r'^subordination',
        r'^general:',
        r'use of funds',
        r'non-disturbance',
        r'lender acknowledges',
        r'bên cho vay xác nhận',
        r'remedy action',
        r'^to the extent',
        r'^trong phạm vi',
        r'^if lender',
        r'^nếu bên cho vay',
        r'recognition and attornment',
        r'^subject to the terms',
        r'^tùy thuộc vào các điều khoản',
        r'^attornment$',
        r'^the mhi group',
        r'^quyền và lợi ích',
        r'^lender will',
        r'^bên cho vay sẽ',
        r'^lender and manager',
        r'^bên cho vay và đơn vị',
        r'^assignment$',
        r'^confidentiality$',
        r'notice of event',
        r'^to lender:',
        r'^gửi bên cho vay:',
        r'^to manager:',
        r'^gửi đơn vị quản lý:',
        r'lender.*right to cure',
        r'^manager agrees',
        r'^đơn vị quản lý đồng ý',
        r'amendment of mortgage',
        r'^further assurances',
        r'^the parties shall',
        r'^các bên sẽ',
        r'successors and assigns',
        r'^this agreement is binding',
        r'^hợp đồng này có giá trị',
        r'amendment and waiver',
        r'^no amendment',
        r'^không sửa đổi',
        r'^severability$',
        r'^if any provision',
        r'^nếu bất kỳ điều khoản',
        r'^entire agreement$',
        r'^notices$',
        r'^any notice',
        r'^bất kỳ thông báo',
        r'^if delivered',
        # PSA/TSA specific skip patterns
        r'^draft subject',
        r'^provider services agreement$',
        r'^technical advisory services agreement$',
        r'^between\s+[A-Z]',
        r'^giữa\s+[A-Z]',
        r'^and\s+[A-Z]',
        r'^và\s+[A-Z]',
        r'^re:\s*[A-Z]',
        r'^v\.v:\s*[A-Z]',
        r'^in [A-Z]',
        r'^tại [A-Z]',
        r'^signature',
        r'^chữ ký',
        r'^attn\.',
        r'^annex [A-Z]',
        r'^phụ lục [0-9]',
    ]
    
    # Check against skip patterns
    for pattern in skip_patterns:
        if re.search(pattern, clause_lower, re.IGNORECASE):
            return True
    
    # Keep valid sections: numbers or Schedule
    if re.match(r'^\d+$', clause.strip()) or clause.strip().startswith('Schedule'):
        return False
    
    # Skip all caps (likely headers/footers)
    if clause.strip().isupper() and len(clause.strip()) > 10:
        return True
    
    # Skip if it's a Vietnamese-only heading (likely duplicate of English heading)
    # Check if it contains any ASCII letters (English)
    has_english = any(c.isascii() and c.isalpha() for c in clause)
    if not has_english and len(clause.strip()) > 5:
        return True
    
    # Skip address/attn lines
    if clause_lower.startswith(('attn.', 'attn ', 'gửi ')):
        return True
    
    # Skip if it's a sentence fragment (starts with lowercase or is a long sentence)
    if len(clause.strip()) > 80:
        return True
    
    # Skip if too short or looks like a sentence fragment
    if len(clause.strip()) < 5:
        return True
    
    # Skip if too long (likely a sentence, not a section heading)
    if len(clause.strip()) > 100:
        return True
    
    # Skip if contains slashes and is long (likely bilingual section headings from schedules, not main sections)
    if '/' in clause and len(clause.strip()) > 50:
        return True
    
    # Skip if contains too many slashes (likely bilingual text fragments)
    if clause.count('/') > 2:
        return True
    
    # Skip if ends with punctuation (likely sentence fragment)
    if clause.strip().endswith(('.', ';', 'and', 'và')):
        return True
    
    # Skip if looks like a sentence (contains common sentence patterns)
    if any(pattern in clause_lower for pattern in [
        ' will ', ' shall ', ' must ', ' may ', ' can ',
        ' sẽ ', ' phải ', ' có thể ', ' được ', ' là ',
        ' that ', ' which ', ' who ', ' where ', ' when ',
        ' rằng ', ' mà ', ' khi ', ' nơi ', ' nếu '
    ]):
        return True
    
    return False


def main():
    deal_path = Path("clients/default/deals/20260106-102459")
    progress_path = deal_path / "02-review" / "clause-review-progress.md"
    
    # Read original file from git (before cleaning)
    # Or read a backup if available
    # For now, just test with sample clauses
    
    test_clauses = [
        "Title to the Site and the Hotel",
        "Quyền sở hữu Khu đất và Khách sạn",
        "Security over the Site or the Hotel",
        "Bảo đảm đối với Khu đất hoặc Khách sạn",
        "Term, Operating Term, Handover Date, Opening Date and delays",
        "Term and Operating Term",
        "Thời hạn và Thời hạn vận hành",
        "IT services and communication systems",
        "Dịch vụ CNTT và hệ thống liên lạc",
        "Attn. Mr. Ignacio Martin",
        "Tuy nhiên, Điều kiện treo không ảnh hưởng đến hiệu lực của",
    ]
    
    print("Testing clause skip logic:")
    for clause in test_clauses:
        skip = should_skip_clause(clause)
        reason = "SKIP" if skip else "KEEP"
        print(f"  {reason}: {clause[:60]}")


if __name__ == "__main__":
    main()

