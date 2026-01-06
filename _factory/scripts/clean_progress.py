#!/usr/bin/env python3
"""Clean progress table by removing non-section rows."""

import re
import sys
from pathlib import Path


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
    
    # Note: Vietnamese-only heading detection moved to clean_progress_file()
    # to check after should_skip_clause() runs
    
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


def clean_progress_file(progress_path: Path) -> None:
    """Clean progress table by removing non-section rows and Vietnamese-only duplicates."""
    if not progress_path.exists():
        print(f"Error: Progress file not found: {progress_path}", file=sys.stderr)
        return
    
    lines = progress_path.read_text(encoding='utf-8').splitlines()
    valid_lines = []
    in_table = False
    removed_count = 0
    
    # Track English sections to detect Vietnamese duplicates
    english_sections_by_doc: dict[str, set[str]] = {}
    
    for line in lines:
        line_stripped = line.strip()
        
        # Detect table start
        if line_stripped.startswith('| Doc |'):
            in_table = True
            valid_lines.append(line)
            continue
        
        # Keep everything before table
        if not in_table:
            valid_lines.append(line)
            continue
        
        # Stop at end of table (empty line or non-table content after table)
        if not line_stripped.startswith('|'):
            if valid_lines and valid_lines[-1].strip().startswith('|'):
                # End of table, keep the rest
                valid_lines.append(line)
                break
            valid_lines.append(line)
            continue
        
        # Parse table row
        parts = [p.strip() for p in line_stripped.strip('|').split('|')]
        if len(parts) < 2:
            valid_lines.append(line)
            continue
        
        doc = parts[0] if len(parts) > 0 else ''
        clause = parts[1] if len(parts) > 1 else ''
        stage = parts[3] if len(parts) > 3 else ''
        
        # Always keep rows that are already reviewed (not "Not started")
        if stage != 'Not started':
            valid_lines.append(line)
            continue
        
        # Skip Vietnamese-only headings FIRST (before other skip logic)
        # Vietnamese has diacritics (ă, â, ê, ô, ơ, ư, đ, etc.)
        has_vietnamese_diacritics = any(c in clause for c in 'ăâêôơưđĂÂÊÔƠƯĐáàảãạắằẳẵặấầẩẫậéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ')
        # Common English section words that indicate it's English
        english_keywords = ['title', 'site', 'hotel', 'term', 'operating', 'date', 'handover', 
                          'opening', 'delays', 'security', 'relationship', 'sales', 'loyalty',
                          'programmes', 'services', 'communication', 'systems', 'pms', 'interfaces',
                          'brand', 'it', 'package', 'legal', 'tax', 'regulatory', 'compliance',
                          'provisions', 'agreement', 'confidential', 'information', 'schedule',
                          'additional', 'charge', 'breach', 'indemnity', 'governing', 'law', 'dispute', 'resolution',
                          'compliance', 'mhi', 'standards']
        has_english_keywords = any(keyword in clause.lower() for keyword in english_keywords)
        
        # Also check for Vietnamese-only patterns (no English keywords, has Vietnamese words)
        vietnamese_words = ['quyền', 'sở hữu', 'khu đất', 'khách sạn', 'bảo đảm', 'đối với', 'mối quan hệ',
                          'thời hạn', 'vận hành', 'phân biệt', 'dịch vụ', 'chính', 'phụ', 'cntt', 'hệ thống',
                          'liên lạc', 'giao diện', 'thù lao', 'nhà cung cấp', 'điều khoản', 'khác']
        has_vietnamese_words = any(word in clause.lower() for word in vietnamese_words)
        
        # If it has Vietnamese diacritics OR Vietnamese words but no English keywords, it's Vietnamese-only
        if (has_vietnamese_diacritics or has_vietnamese_words) and not has_english_keywords and len(clause.strip()) > 5:
            # Vietnamese-only heading, likely a duplicate - skip it
            removed_count += 1
            continue
        
        # Skip non-section clauses (after Vietnamese-only check)
        # Note: Vietnamese-only should be caught above, so should_skip_clause should only catch real non-sections
        if should_skip_clause(clause):
            removed_count += 1
            continue
        
        
        # Keep valid sections
        valid_lines.append(line)
    
    # Write cleaned content
    progress_path.write_text('\n'.join(valid_lines) + '\n', encoding='utf-8')
    print(f"Cleaned progress table: removed {removed_count} non-section rows and duplicates", file=sys.stderr)


def main(argv: list[str]) -> int:
    if len(argv) < 1:
        print("Usage: clean_progress.py <deal-path>", file=sys.stderr)
        return 1
    
    deal_path = Path(argv[0])
    progress_path = deal_path / "02-review" / "clause-review-progress.md"
    
    clean_progress_file(progress_path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

